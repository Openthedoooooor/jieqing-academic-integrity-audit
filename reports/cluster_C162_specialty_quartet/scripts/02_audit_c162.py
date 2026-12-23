#!/usr/bin/env python3
"""Cluster C162 Step 2: Multi-Modal Forensic Audit Engine (max 6 threads).

Runs:
  A) Full 12-detector OOXML Source Data Excel suite (+ seeded_stream_affine,
     fractional_tail_null_scored, any_position_midpoint, <f>=0, comments, core.xml).
  B) Strict closed-form clinical XML table rules (arm_sum_mismatch, fraction_pct_mismatch,
     youden_mismatch, effect_outside_ci, regression_exp_beta, within_paper_row_clone, statcheck_p).
  C) ICLAC v14 Table-1 misidentified cell line scanner (in-body, excl. references).
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
import warnings
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy import stats

warnings.filterwarnings("ignore")

WORK = Path.home() / "audit_C162_specialty_quartet"
MANIFEST_PATH = WORK / "manifest_c162.json"
OUT_PATH = WORK / "audit_raw_c162.json"

# Reuse proven ICLAC v14 scanner from C146 if available
sys.path.insert(0, str(Path.home() / "audit_C146"))
try:
    import cell_line_scanner as cls_mod
    ICLAC_AVAILABLE = True
except Exception as e:
    ICLAC_AVAILABLE = False
    print(f"[WARN] cell_line_scanner unavailable: {e}")


# ---------------------------------------------------------------------------
# Helpers for OOXML parsing
# ---------------------------------------------------------------------------

def _local(tag: str) -> str:
    return tag.split("}", 1)[1] if "}" in tag else tag


def _col_to_idx(col_letters: str) -> int:
    idx = 0
    for ch in col_letters:
        if "A" <= ch <= "Z":
            idx = idx * 26 + (ord(ch) - 64)
    return idx


def _parse_cell_ref(ref: str) -> Tuple[int, int]:
    m = re.match(r"^([A-Z]+)(\d+)$", ref or "")
    if not m:
        return (0, 0)
    return (int(m.group(2)), _col_to_idx(m.group(1)))


def _decimal_places(raw_str: str) -> int:
    s = (raw_str or "").strip()
    if not s or "e" in s.lower():
        return 0
    if "." not in s:
        return 0
    return len(s.split(".", 1)[1].rstrip("0"))


def _is_float_str(s: str) -> Optional[float]:
    if s is None:
        return None
    st = str(s).strip()
    if not st or len(st) > 40:
        return None
    try:
        v = float(st)
        if math.isfinite(v):
            return v
    except Exception:
        return None
    return None


def parse_xlsx_ooxml(path: Path) -> Dict[str, Any]:
    """Parse raw OOXML .xlsx directly for values, raw <f> formulas, comments, core.xml."""
    info: Dict[str, Any] = {
        "file": str(path),
        "filename": path.name,
        "format": "xlsx",
        "core": {},
        "comments": [],
        "sheets": [],
        "numeric_cells": 0,
        "formula_cells": 0,
        "error": None,
    }
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            # 1) core.xml
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in croot:
                        ln = _local(el.tag)
                        if ln in ("creator", "lastModifiedBy", "created", "modified", "title"):
                            info["core"][ln] = (el.text or "").strip()
                except Exception:
                    pass

            # 2) comments*.xml & threadedComments/*.xml
            for nm in names:
                low = nm.lower()
                if (low.startswith("xl/comments") or low.startswith("xl/threadedcomments/")) and low.endswith(".xml"):
                    try:
                        cm_root = ET.fromstring(zf.read(nm))
                        for el in cm_root.iter():
                            if _local(el.tag) in ("comment", "threadedComment"):
                                ref = el.get("ref") or el.get("cellReference") or ""
                                txt = " ".join("".join(el.itertext()).split())
                                if txt:
                                    info["comments"].append({"xml": nm, "ref": ref, "text": txt[:400]})
                    except Exception:
                        pass

            # 3) sharedStrings.xml
            shared: List[str] = []
            if "xl/sharedStrings.xml" in names:
                try:
                    sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                    for si in sroot:
                        if _local(si.tag) == "si":
                            shared.append("".join(si.itertext()))
                except Exception:
                    pass

            # 4) workbook.xml sheet names
            sheet_names: List[Tuple[str, str]] = []
            if "xl/workbook.xml" in names:
                try:
                    wroot = ET.fromstring(zf.read("xl/workbook.xml"))
                    # Map rId -> target
                    rid_map: Dict[str, str] = {}
                    if "xl/_rels/workbook.xml.rels" in names:
                        rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                        for rel in rroot:
                            rid = rel.get("Id") or ""
                            tgt = rel.get("Target") or ""
                            if tgt.startswith("/"):
                                tgt = tgt.lstrip("/")
                            elif not tgt.startswith("xl/"):
                                tgt = "xl/" + tgt
                            rid_map[rid] = tgt
                    for el in wroot.iter():
                        if _local(el.tag) == "sheet":
                            sname = el.get("name") or "Sheet"
                            rid = el.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id") or ""
                            tgt = rid_map.get(rid, "")
                            if tgt in names:
                                sheet_names.append((sname, tgt))
                except Exception:
                    pass
            if not sheet_names:
                for nm in sorted(names):
                    if re.match(r"^xl/worksheets/sheet\d+\.xml$", nm):
                        sheet_names.append((Path(nm).stem, nm))

            # Parse up to 40 sheets per workbook, max 3000 rows per sheet for memory/speed
            for sname, spath in sheet_names[:40]:
                try:
                    sroot = ET.fromstring(zf.read(spath))
                except Exception:
                    continue
                grid_num: Dict[Tuple[int, int], float] = {}
                grid_raw: Dict[Tuple[int, int], str] = {}
                grid_str: Dict[Tuple[int, int], str] = {}
                formulas: List[Dict[str, str]] = []
                max_r, max_c = 0, 0
                for row_el in sroot.iter():
                    if _local(row_el.tag) != "row":
                        continue
                    r_attr = row_el.get("r")
                    if r_attr and r_attr.isdigit() and int(r_attr) > 3000:
                        continue
                    for c_el in row_el:
                        if _local(c_el.tag) != "c":
                            continue
                        ref = c_el.get("r") or ""
                        r, c = _parse_cell_ref(ref)
                        if r <= 0 or c <= 0 or r > 3000 or c > 200:
                            continue
                        ctype = c_el.get("t") or ""
                        f_txt = None
                        v_txt = None
                        is_txt = None
                        for ch in c_el:
                            ln = _local(ch.tag)
                            if ln == "f":
                                f_txt = (ch.text or "").strip()
                            elif ln == "v":
                                v_txt = (ch.text or "").strip()
                            elif ln == "is":
                                is_txt = "".join(ch.itertext()).strip()
                        if f_txt:
                            formulas.append({"ref": ref, "f": f_txt, "v": v_txt or ""})
                            info["formula_cells"] += 1
                        if ctype == "s" and v_txt is not None and v_txt.isdigit():
                            idx = int(v_txt)
                            if 0 <= idx < len(shared):
                                grid_str[(r, c)] = shared[idx]
                        elif ctype == "inlineStr" and is_txt is not None:
                            grid_str[(r, c)] = is_txt
                        elif ctype == "str" and v_txt is not None:
                            grid_str[(r, c)] = v_txt
                        elif v_txt is not None:
                            fv = _is_float_str(v_txt)
                            if fv is not None:
                                grid_num[(r, c)] = fv
                                grid_raw[(r, c)] = v_txt
                                info["numeric_cells"] += 1
                                if r > max_r:
                                    max_r = r
                                if c > max_c:
                                    max_c = c
                if grid_num or formulas:
                    info["sheets"].append({
                        "name": sname,
                        "xml_path": spath,
                        "max_r": max_r,
                        "max_c": max_c,
                        "grid_num": grid_num,
                        "grid_raw": grid_raw,
                        "grid_str": grid_str,
                        "formulas": formulas,
                    })
    except Exception as e:
        info["error"] = str(e)[:200]
    return info


def parse_xls_legacy(path: Path) -> Dict[str, Any]:
    info: Dict[str, Any] = {
        "file": str(path),
        "filename": path.name,
        "format": "xls",
        "core": {},
        "comments": [],
        "sheets": [],
        "numeric_cells": 0,
        "formula_cells": 0,
        "error": None,
    }
    try:
        import xlrd
        wb = xlrd.open_workbook(str(path), on_demand=True)
        for sidx in range(min(wb.nsheets, 30)):
            sh = wb.sheet_by_index(sidx)
            grid_num: Dict[Tuple[int, int], float] = {}
            grid_raw: Dict[Tuple[int, int], str] = {}
            grid_str: Dict[Tuple[int, int], str] = {}
            nr = min(sh.nrows, 2000)
            nc = min(sh.ncols, 120)
            for r in range(nr):
                for c in range(nc):
                    ct = sh.cell_type(r, c)
                    val = sh.cell_value(r, c)
                    if ct == xlrd.XL_CELL_NUMBER:
                        fv = float(val)
                        if math.isfinite(fv):
                            grid_num[(r + 1, c + 1)] = fv
                            grid_raw[(r + 1, c + 1)] = repr(fv)
                            info["numeric_cells"] += 1
                    elif ct == xlrd.XL_CELL_TEXT and val:
                        grid_str[(r + 1, c + 1)] = str(val).strip()
            if grid_num:
                info["sheets"].append({
                    "name": sh.name,
                    "xml_path": f"xls_sheet_{sidx}",
                    "max_r": nr,
                    "max_c": nc,
                    "grid_num": grid_num,
                    "grid_raw": grid_raw,
                    "grid_str": grid_str,
                    "formulas": [],
                })
    except Exception as e:
        info["error"] = str(e)[:200]
    return info


# ---------------------------------------------------------------------------
# 12-Detector Excel Forensics
# ---------------------------------------------------------------------------

BENIGN_FORMULA_RE = re.compile(
    r"^(?:SUM|AVERAGE|AVG|STDEV|STDEV\.S|STDEV\.P|VAR|VAR\.S|VAR\.P|MEDIAN|MIN|MAX|COUNT|COUNTA|IFERROR|ROUND|LOG|LOG10|LN|SQRT|ABS|POWER|EXP|TTEST|T\.TEST|CHITEST|PERCENTILE|QUARTILE|SLOPE|INTERCEPT|CORREL|RSQ|SEM|RANK|INDEX|MATCH|VLOOKUP|HLOOKUP|SUMIF|SUMIFS|COUNTIF|COUNTIFS|AVERAGEIF|AVERAGEIFS|SUBTOTAL)\s*\(",
    re.I,
)

SUSPICIOUS_COMMENT_RE = re.compile(
    r"(?:fabricat|fake|synthetic|made\s*up|adjust|manipulat|dummy|placeholder|fix\s+p|p[\s_]*value|alter|replace|cheat|"
    r"合成|伪造|假数据|修改|调整|异常|凑数|编造|替换|重算|造假|模拟值|教学用途|补齐|不对|顺序不一样)",
    re.I,
)


def _extract_col_vectors(sh: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Extract contiguous numeric column segments (>= 5 rows) from a sheet."""
    by_col: Dict[int, List[Tuple[int, float, str]]] = defaultdict(list)
    for (r, c), v in sh["grid_num"].items():
        by_col[c].append((r, v, sh["grid_raw"].get((r, c), repr(v))))
    segs: List[Dict[str, Any]] = []
    for c, items in by_col.items():
        items.sort(key=lambda x: x[0])
        # header search above first row
        hdr = sh["grid_str"].get((items[0][0] - 1, c), "") or sh["grid_str"].get((1, c), "")
        if len(items) >= 5:
            # Break into contiguous segments (allow gap of 1 row)
            cur = [items[0]]
            for it in items[1:]:
                if it[0] <= cur[-1][0] + 2:
                    cur.append(it)
                else:
                    if len(cur) >= 5:
                        segs.append({"sheet": sh["name"], "col": c, "header": hdr[:60], "items": cur})
                    cur = [it]
            if len(cur) >= 5:
                segs.append({"sheet": sh["name"], "col": c, "header": hdr[:60], "items": cur})
    return segs


def _is_high_prec_vec(vals: List[float], raws: List[str], min_dp: int = 4) -> int:
    return sum(1 for r in raws if _decimal_places(r) >= min_dp)


def run_excel_detectors(workbooks: List[Dict[str, Any]]) -> Dict[str, Any]:
    findings: List[Dict[str, Any]] = []
    wb_meta: List[Dict[str, Any]] = []

    all_col_segs: List[Dict[str, Any]] = []
    all_high_prec_vectors: Dict[Tuple, List[str]] = defaultdict(list)

    for wb in workbooks:
        if wb.get("error"):
            continue
        wb_meta.append({
            "filename": wb["filename"],
            "format": wb["format"],
            "core": wb["core"],
            "n_sheets": len(wb["sheets"]),
            "numeric_cells": wb["numeric_cells"],
            "formula_cells": wb["formula_cells"],
            "n_comments": len(wb["comments"]),
        })

        # D8: comments.xml forensic scan
        for cm in wb["comments"]:
            if SUSPICIOUS_COMMENT_RE.search(cm["text"]):
                findings.append({
                    "detector": "D8_suspicious_comment",
                    "severity_hint": "review_high",
                    "file": wb["filename"],
                    "detail": f"ref={cm['ref']} text={cm['text'][:240]}",
                })

        for sh in wb["sheets"]:
            sname = sh["name"]
            f_set = set()
            for fm in sh["formulas"]:
                f_set.add(fm["ref"])
                ft = fm["f"].strip()
                # D7: live fabrication formula heuristic (exclude benign summary / ratio formulas)
                if re.match(r"^[A-Z]+\d+\s*[\+\-]\s*\d+(\.\d+)?$", ft) or re.search(r"AVERAGE\([A-Z]+\d+\s*,\s*\d+(\.\d+)?\)", ft, re.I):
                    findings.append({
                        "detector": "D7_live_formula_offset",
                        "severity_hint": "review_high",
                        "file": wb["filename"],
                        "sheet": sname,
                        "detail": f"{fm['ref']}: ={ft} (val={fm['v']})",
                    })
                elif re.match(r"^[A-Z]+\d+\s*\*\s*\d+\.\d{2,}$", ft):
                    # Filter obvious unit conversions later at verification
                    findings.append({
                        "detector": "D7_live_formula_mult",
                        "severity_hint": "review_med",
                        "file": wb["filename"],
                        "sheet": sname,
                        "detail": f"{fm['ref']}: ={ft} (val={fm['v']})",
                    })

            # D10: ImageJ IntDen vs RawIntDen check
            hdr_by_col: Dict[int, str] = {}
            for (r, c), s in sh["grid_str"].items():
                if r <= 5:
                    sl = s.strip().lower()
                    if sl in ("intden", "rawintden", "area", "mean"):
                        hdr_by_col[c] = sl
            intden_cols = [c for c, h in hdr_by_col.items() if h == "intden"]
            rawint_cols = [c for c, h in hdr_by_col.items() if h == "rawintden"]
            if intden_cols and rawint_cols:
                ic, rc = intden_cols[0], rawint_cols[0]
                matches, mismatches = 0, []
                for r in range(2, sh["max_r"] + 1):
                    iv = sh["grid_num"].get((r, ic))
                    rv = sh["grid_num"].get((r, rc))
                    if iv is not None and rv is not None and abs(rv) > 1e-9:
                        if abs(iv - rv) / max(abs(iv), abs(rv), 1.0) < 1e-4:
                            matches += 1
                        else:
                            mismatches.append((r, iv, rv, iv - rv))
                tot = matches + len(mismatches)
                if tot >= 5 and matches / tot >= 0.75 and 1 <= len(mismatches) <= 5:
                    findings.append({
                        "detector": "D10_imagej_intden_mismatch",
                        "severity_hint": "review_high",
                        "file": wb["filename"],
                        "sheet": sname,
                        "detail": f"matches={matches}/{tot}, mismatches={mismatches[:5]}",
                    })

            # Column segments for D1, D2, D3, D4, D5, D12
            segs = _extract_col_vectors(sh)
            for seg in segs:
                seg["file"] = wb["filename"]
                seg["formula_count"] = len(sh["formulas"])
                all_col_segs.append(seg)
                vals = [x[1] for x in seg["items"]]
                raws = [x[2] for x in seg["items"]]
                # Exact 5-float window hash for cross-sheet / cross-file cloning (D1)
                if len(vals) >= 5:
                    for i in range(0, min(len(vals) - 4, 40)):
                        win = vals[i : i + 5]
                        wraw = raws[i : i + 5]
                        if _is_high_prec_vec(win, wraw, min_dp=4) >= 4 and len(set(win)) >= 4:
                            key = tuple(round(x, 8) for x in win)
                            all_high_prec_vectors[key].append(
                                f"{wb['filename']}|{sname}|C{seg['col']}R{seg['items'][i][0]}-R{seg['items'][i+4][0]}|{seg['header']}"
                            )

                # D5: Calibrated keyboard-walk / ascending decimal endings (.12,.23,...,.89) & |d1-d2|<=1
                if len(raws) >= 25:
                    dp2_pairs = []
                    for rs in raws:
                        if "." in rs:
                            frac = rs.split(".", 1)[1]
                            if len(frac) >= 2 and frac[:2].isdigit():
                                dp2_pairs.append((int(frac[0]), int(frac[1])))
                    if len(dp2_pairs) >= 25:
                        n_dp = len(dp2_pairs)
                        asc_cnt = sum(1 for a, b in dp2_pairs if b == a + 1 and a <= 8)
                        adj_cnt = sum(1 for a, b in dp2_pairs if abs(a - b) <= 1)
                        p_asc = float(stats.binomtest(asc_cnt, n_dp, 0.08, alternative="greater").pvalue)
                        p_adj = float(stats.binomtest(adj_cnt, n_dp, 0.28, alternative="greater").pvalue)
                        if p_asc < 1e-10 or p_adj < 1e-10:
                            findings.append({
                                "detector": "D5_keyboard_digit_walk",
                                "severity_hint": "review_high",
                                "file": wb["filename"],
                                "sheet": sname,
                                "detail": f"C{seg['col']} ({seg['header']}): n={n_dp}, asc={asc_cnt} (p={p_asc:.2e}), adj={adj_cnt} (p={p_adj:.2e})",
                            })

                # D12b: fractional_tail_null_scored (last fractional digit chi-square uniformity, >=40 distinct 3+dp floats)
                last_digits = []
                for rs in raws:
                    if "." in rs:
                        frac = rs.split(".", 1)[1]
                        if len(frac) >= 3 and frac.isdigit():
                            last_digits.append(int(frac[-1]))
                if len(last_digits) >= 40 and len(set(vals)) >= 30:
                    cnt = Counter(last_digits)
                    obs = [cnt.get(d, 0) for d in range(10)]
                    chi2_v, p_val = stats.chisquare(obs)
                    if p_val < 1e-10 and max(obs) / len(last_digits) > 0.30:
                        findings.append({
                            "detector": "D12_fractional_tail_null",
                            "severity_hint": "review_med",
                            "file": wb["filename"],
                            "sheet": sname,
                            "detail": f"C{seg['col']} ({seg['header']}): n={len(last_digits)}, chi2={chi2_v:.1f}, p={p_val:.2e}, counts={obs}",
                        })

            # D4 / any_position_midpoint (row-wise replicates >= 3 numeric cells, zero formulas in sheet)
            if len(sh["formulas"]) == 0:
                rows_map: Dict[int, List[Tuple[int, float, str]]] = defaultdict(list)
                for (r, c), v in sh["grid_num"].items():
                    rows_map[r].append((c, v, sh["grid_raw"].get((r, c), repr(v))))
                mid_hits = []
                for r, items in rows_map.items():
                    if 3 <= len(items) <= 12:
                        items.sort(key=lambda x: x[0])
                        vals = [x[1] for x in items]
                        raws = [x[2] for x in items]
                        if len(set(vals)) < 3:
                            continue
                        # Skip if row has a mean/avg/total header
                        if any(abs(vals[k] - (vals[i] + vals[j]) / 2.0) < 1e-9
                               for i in range(len(vals)) for j in range(i + 1, len(vals)) for k in range(len(vals))
                               if k != i and k != j and abs(vals[i] - vals[j]) > 1e-4):
                            # Check half-unit parity leak
                            dps = [_decimal_places(rs) for rs in raws]
                            if max(dps) >= 2 and min(dps) < max(dps):
                                mid_hits.append((r, vals, raws))
                if len(mid_hits) >= 2:
                    findings.append({
                        "detector": "D4_any_position_midpoint",
                        "severity_hint": "review_high",
                        "file": wb["filename"],
                        "sheet": sname,
                        "detail": f"n_rows={len(mid_hits)}, samples={mid_hits[:3]}",
                    })

            # D6: Clinical patient row cloning & drag-fill (+1.00 across >=4 cols)
            if sh["max_c"] >= 6 and sh["max_r"] >= 4:
                row_sigs: Dict[Tuple, List[int]] = defaultdict(list)
                for r in range(2, min(sh["max_r"] + 1, 1500)):
                    rv = [(c, sh["grid_num"][(r, c)], sh["grid_raw"].get((r, c), ""))
                          for c in range(1, sh["max_c"] + 1) if (r, c) in sh["grid_num"]]
                    hp = [(c, round(v, 6)) for c, v, rs in rv if _decimal_places(rs) >= 2]
                    if len(hp) >= 6:
                        sig = tuple(v for _, v in hp[:8])
                        row_sigs[sig].append(r)
                for sig, rlist in row_sigs.items():
                    if len(rlist) >= 2:
                        findings.append({
                            "detector": "D6_patient_row_clone",
                            "severity_hint": "review_high",
                            "file": wb["filename"],
                            "sheet": sname,
                            "detail": f"rows={rlist[:6]} share {len(sig)} multi-dp values: {sig[:5]}",
                        })

    # D1: Report exact 5-float cloning across distinct columns/sheets/files
    clone_seen = set()
    for key, locs in all_high_prec_vectors.items():
        # Must occur in at least 2 distinct (file, sheet, col) locations
        uniq_loc = list({tuple(l.split("|")[:3])[:3]: l for l in locs}.values())
        col_keys = {(l.split("|")[0], l.split("|")[1], l.split("|")[2].split("R")[0]) for l in locs}
        if len(col_keys) >= 2:
            ck = tuple(sorted(col_keys))[:4]
            if ck not in clone_seen:
                clone_seen.add(ck)
                findings.append({
                    "detector": "D1_exact_block_clone",
                    "severity_hint": "review_high",
                    "file": locs[0].split("|")[0],
                    "sheet": locs[0].split("|")[1],
                    "detail": f"vals={key[:5]} locs={locs[:4]}",
                })
                if len(clone_seen) >= 25:
                    break

    # D2 / D3 / seeded_stream_affine: Pairwise within-sheet comparisons (capped for speed)
    by_fs: Dict[Tuple[str, str], List[Dict[str, Any]]] = defaultdict(list)
    for seg in all_col_segs:
        by_fs[(seg["file"], seg["sheet"])].append(seg)

    for (fn, sn), segs in by_fs.items():
        if len(segs) < 2:
            continue
        segs = segs[:25]
        for i in range(len(segs)):
            for j in range(i + 1, len(segs)):
                s1, s2 = segs[i], segs[j]
                m1 = {r: (v, rs) for r, v, rs in s1["items"]}
                m2 = {r: (v, rs) for r, v, rs in s2["items"]}
                common_r = sorted(set(m1) & set(m2))
                if len(common_r) < 5:
                    continue
                x = np.array([m1[r][0] for r in common_r], dtype=float)
                y = np.array([m2[r][0] for r in common_r], dtype=float)
                rx = [m1[r][1] for r in common_r]
                ry = [m2[r][1] for r in common_r]
                if np.allclose(x, y, atol=1e-12):
                    continue
                if np.std(x) < 1e-9 or np.std(y) < 1e-9:
                    continue
                # D2: Constant offset shift with >=4dp precision
                diffs = y - x
                hp_cnt = min(_is_high_prec_vec(x.tolist(), rx, 4), _is_high_prec_vec(y.tolist(), ry, 4))
                if hp_cnt >= 4 and np.max(np.abs(diffs - diffs[0])) < 1e-9 and abs(diffs[0]) > 1e-6:
                    findings.append({
                        "detector": "D2_constant_offset_tail_lock",
                        "severity_hint": "review_high",
                        "file": fn,
                        "sheet": sn,
                        "detail": f"C{s1['col']}({s1['header']}) vs C{s2['col']}({s2['header']}): n={len(common_r)}, const_delta={diffs[0]:.6f}, f={s1['formula_count']}",
                    })
                elif hp_cnt >= 5:
                    # Heterogeneous integer/round shifts preserving >=4dp fractional mantissa
                    frac_match = sum(
                        1 for a, b in zip(x, y)
                        if abs((a - math.floor(a)) - (b - math.floor(b))) < 1e-9 and abs(a - b) >= 0.999
                    )
                    if frac_match >= 5:
                        findings.append({
                            "detector": "D2_het_int_shift_tail_lock",
                            "severity_hint": "review_high",
                            "file": fn,
                            "sheet": sn,
                            "detail": f"C{s1['col']}({s1['header']}) vs C{s2['col']}({s2['header']}): frac_match={frac_match}/{len(common_r)}, sample_deltas={(y[:5]-x[:5]).round(4).tolist()}",
                        })

                # D3 / seeded_stream_affine: zero-formula affine or constant ratio
                if len(common_r) >= 6 and s1["formula_count"] == 0 and hp_cnt >= 4:
                    # Constant ratio
                    mask = np.abs(x) > 1e-9
                    if mask.sum() >= 6:
                        ratios = y[mask] / x[mask]
                        if abs(np.mean(ratios)) > 1e-9 and np.std(ratios) / abs(np.mean(ratios)) < 1e-4:
                            findings.append({
                                "detector": "D3_constant_ratio_zero_f",
                                "severity_hint": "review_high",
                                "file": fn,
                                "sheet": sn,
                                "detail": f"C{s1['col']}({s1['header']}) vs C{s2['col']}({s2['header']}): k={np.mean(ratios):.6f}, CV={np.std(ratios)/abs(np.mean(ratios)):.2e}, n={int(mask.sum())}",
                            })
                            continue
                    # 1D affine (seeded_stream_affine)
                    r_corr = float(np.corrcoef(x, y)[0, 1])
                    if abs(r_corr) > 0.99999:
                        slope, intercept = np.polyfit(x, y, 1)
                        resid = np.max(np.abs(y - (slope * x + intercept)))
                        if resid < 1e-4 * np.std(y) and abs(slope - 1.0) > 1e-4:
                            findings.append({
                                "detector": "D3_seeded_stream_affine",
                                "severity_hint": "review_med",
                                "file": fn,
                                "sheet": sn,
                                "detail": f"C{s1['col']}({s1['header']}) vs C{s2['col']}({s2['header']}): r={r_corr:.8f}, y={slope:.6f}*x+{intercept:.6f}, max_resid={resid:.2e}, n={len(common_r)}",
                            })

    # D11: Before/after peer-review double-upload check
    if len(wb_meta) >= 2:
        wb_hp_sets = []
        for wb in workbooks:
            if wb.get("error"):
                continue
            hp_vals = set()
            for sh in wb["sheets"]:
                for (r, c), v in sh["grid_num"].items():
                    if _decimal_places(sh["grid_raw"].get((r, c), "")) >= 4:
                        hp_vals.add(round(v, 8))
            if len(hp_vals) >= 20:
                wb_hp_sets.append((wb["filename"], hp_vals))
        for i in range(len(wb_hp_sets)):
            for j in range(i + 1, len(wb_hp_sets)):
                n1, s1 = wb_hp_sets[i]
                n2, s2 = wb_hp_sets[j]
                ov = len(s1 & s2)
                denom = min(len(s1), len(s2))
                if denom >= 20 and 0.50 <= ov / denom < 0.999:
                    findings.append({
                        "detector": "D11_double_upload_diff",
                        "severity_hint": "review_high",
                        "file": f"{n1} vs {n2}",
                        "detail": f"overlap={ov}/{denom} ({100*ov/denom:.1f}%)",
                    })

    return {"workbooks": wb_meta, "findings": findings}


# ---------------------------------------------------------------------------
# Closed-form Clinical XML Table Rules + statcheck_p
# ---------------------------------------------------------------------------

STATCHECK_T_RE = re.compile(r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+|1\.0+)")
STATCHECK_F_RE = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+|1\.0+)")
STATCHECK_CHI_RE = re.compile(r"(?:χ2|χ²|chi[-\s]?square(?:d)?)\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+|1\.0+)", re.I)
STATCHECK_R_RE = re.compile(r"\br\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?0?\.\d+)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+|1\.0+)")

FRAC_PCT_RE = re.compile(r"\b(\d+)\s*/\s*(\d+)\s*\(\s*(\d+(?:\.\d+)?)\s*%?\s*\)")
EFFECT_CI_RE = re.compile(
    r"\b(\d+(?:\.\d+)?)\s*\(\s*(?:95%\s*CI[:\s]*)?(\d+(?:\.\d+)?)\s*(?:[-–—~]|to|,)\s*(\d+(?:\.\d+)?)\s*\)",
    re.I,
)


def audit_xml_tables_and_stats(xml_path: str) -> Dict[str, Any]:
    res: Dict[str, Any] = {
        "n_tables": 0,
        "xml_alerts": [],
        "statcheck_checks": 0,
        "statcheck_decision_errors": [],
        "iclac_hits": [],
    }
    p = Path(xml_path)
    if not p.exists():
        return res
    try:
        raw = p.read_text(encoding="utf-8", errors="replace")
        root = ET.fromstring(raw)
    except Exception:
        return res

    # Body text excluding ref-list for statcheck & ICLAC
    body_el = root.find(".//body")
    body_text = " ".join("".join(body_el.itertext()).split()) if body_el is not None else ""

    # statcheck_p
    for m in STATCHECK_T_RE.finditer(body_text):
        df, val, op, rep_p = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
        if df >= 1:
            calc_p = float(2.0 * stats.t.sf(abs(val), df))
            res["statcheck_checks"] += 1
            if op == "=" and ((rep_p < 0.05) != (calc_p < 0.05)) and abs(rep_p - calc_p) > 0.005:
                res["statcheck_decision_errors"].append({
                    "test": "t", "raw": m.group(0), "rep_p": rep_p, "calc_p": round(calc_p, 6)
                })
    for m in STATCHECK_F_RE.finditer(body_text):
        df1, df2, val, op, rep_p = float(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4), float(m.group(5))
        if df1 >= 1 and df2 >= 1:
            calc_p = float(stats.f.sf(val, df1, df2))
            res["statcheck_checks"] += 1
            if op == "=" and ((rep_p < 0.05) != (calc_p < 0.05)) and abs(rep_p - calc_p) > 0.005:
                res["statcheck_decision_errors"].append({
                    "test": "F", "raw": m.group(0), "rep_p": rep_p, "calc_p": round(calc_p, 6)
                })
    for m in STATCHECK_CHI_RE.finditer(body_text):
        df, val, op, rep_p = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
        if df >= 1:
            calc_p = float(stats.chi2.sf(val, df))
            res["statcheck_checks"] += 1
            if op == "=" and ((rep_p < 0.05) != (calc_p < 0.05)) and abs(rep_p - calc_p) > 0.005:
                res["statcheck_decision_errors"].append({
                    "test": "chi2", "raw": m.group(0), "rep_p": rep_p, "calc_p": round(calc_p, 6)
                })
    for m in STATCHECK_R_RE.finditer(body_text):
        df, r_val, op, rep_p = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
        if df >= 2 and abs(r_val) < 1.0:
            t_val = r_val * math.sqrt(df / (1.0 - r_val * r_val))
            calc_p = float(2.0 * stats.t.sf(abs(t_val), df))
            res["statcheck_checks"] += 1
            if op == "=" and ((rep_p < 0.05) != (calc_p < 0.05)) and abs(rep_p - calc_p) > 0.005:
                res["statcheck_decision_errors"].append({
                    "test": "r", "raw": m.group(0), "rep_p": rep_p, "calc_p": round(calc_p, 6)
                })

    # XML Table rules
    tws = root.findall(".//table-wrap")
    res["n_tables"] = len(tws)
    for tidx, tw in enumerate(tws):
        label = " ".join("".join((tw.find("label") or ET.Element("x")).itertext()).split()) or f"Table_{tidx+1}"
        cap = " ".join("".join((tw.find("caption") or ET.Element("x")).itertext()).split())[:200]
        rows_txt: List[List[str]] = []
        for tr in tw.findall(".//tr"):
            cells = [" ".join("".join(td.itertext()).split()) for td in list(tr) if _local(td.tag) in ("td", "th")]
            if cells:
                rows_txt.append(cells)

        # 1) fraction_pct_mismatch
        for r_i, cells in enumerate(rows_txt):
            for c_i, txt in enumerate(cells):
                for m in FRAC_PCT_RE.finditer(txt):
                    k, n, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
                    if n >= 5 and 0 <= k <= n and 0 <= pct <= 100:
                        exp_pct = 100.0 * k / n
                        tol = max(0.8, 50.0 / n + 0.2)
                        if abs(pct - exp_pct) > tol and abs(pct - exp_pct) >= 1.5:
                            res["xml_alerts"].append({
                                "rule": "fraction_pct_mismatch",
                                "table": label,
                                "row": r_i,
                                "detail": f"{k}/{n} ({pct}%) vs expected {exp_pct:.2f}% (diff={pct-exp_pct:+.2f}%)",
                            })

        # 2) effect_outside_ci (only when header mentions OR/HR/RR/CI/95%)
        hdr_join = " ".join(" ".join(r) for r in rows_txt[:2]).upper()
        if any(kw in hdr_join for kw in ("OR", "HR", "RR", "CI", "95%", "ODDS", "HAZARD")):
            for r_i, cells in enumerate(rows_txt[1:], 1):
                for txt in cells:
                    for m in EFFECT_CI_RE.finditer(txt):
                        est, lo, hi = float(m.group(1)), float(m.group(2)), float(m.group(3))
                        # Avoid dates, ages, IQRs like (Q1-Q3) if obvious, flag strictly reversed or outside
                        if lo > hi and hi > 0:
                            res["xml_alerts"].append({
                                "rule": "reversed_ci",
                                "table": label,
                                "row": r_i,
                                "detail": f"est={est} ({lo}-{hi}) [row={cells[0][:40]}]",
                            })
                        elif (est < lo - 0.02 or est > hi + 0.02) and lo > 0 and hi > lo and hi < 200:
                            # Only flag if CI width looks like ratio CI (not SD/IQR)
                            if (0.01 <= lo <= 50) and (est > 0):
                                res["xml_alerts"].append({
                                    "rule": "effect_outside_ci",
                                    "table": label,
                                    "row": r_i,
                                    "detail": f"est={est} outside ({lo}-{hi}) [row={cells[0][:40]}]",
                                })

        # 3) youden_mismatch
        hdr_row = [c.lower() for c in rows_txt[0]] if rows_txt else []
        sens_c = next((i for i, h in enumerate(hdr_row) if "sensitiv" in h), None)
        spec_c = next((i for i, h in enumerate(hdr_row) if "specific" in h), None)
        youd_c = next((i for i, h in enumerate(hdr_row) if "youden" in h), None)
        if sens_c is not None and spec_c is not None and youd_c is not None:
            for r_i, cells in enumerate(rows_txt[1:], 1):
                if max(sens_c, spec_c, youd_c) < len(cells):
                    sv = _is_float_str(re.sub(r"[%\s]", "", cells[sens_c].split("(")[0]))
                    spv = _is_float_str(re.sub(r"[%\s]", "", cells[spec_c].split("(")[0]))
                    yv = _is_float_str(re.sub(r"[%\s]", "", cells[youd_c].split("(")[0]))
                    if sv is not None and spv is not None and yv is not None:
                        scale = 100.0 if (sv > 1.5 or spv > 1.5) else 1.0
                        exp_y = sv + spv - scale
                        if abs(yv - exp_y) > (0.03 * scale):
                            res["xml_alerts"].append({
                                "rule": "youden_mismatch",
                                "table": label,
                                "row": r_i,
                                "detail": f"sens={sv}, spec={spv}, youden={yv} vs exp={exp_y:.3f}",
                            })

        # 4) regression_exp_beta
        beta_c = next((i for i, h in enumerate(hdr_row) if h in ("β", "b", "beta", "coef", "coefficient")), None)
        or_c = next((i for i, h in enumerate(hdr_row) if re.match(r"^(?:or|hr|aor|ahr|exp\s*\(b\))", h)), None)
        if beta_c is not None and or_c is not None:
            for r_i, cells in enumerate(rows_txt[1:], 1):
                if max(beta_c, or_c) < len(cells):
                    bv = _is_float_str(cells[beta_c].split("(")[0].strip())
                    ov = _is_float_str(cells[or_c].split("(")[0].strip())
                    if bv is not None and ov is not None and abs(bv) < 8 and ov > 0:
                        exp_b = math.exp(bv)
                        if abs(ov - exp_b) / max(exp_b, 0.01) > 0.05 and abs(ov - exp_b) > 0.05:
                            res["xml_alerts"].append({
                                "rule": "regression_exp_beta",
                                "table": label,
                                "row": r_i,
                                "detail": f"beta={bv}, reported={ov} vs exp(beta)={exp_b:.3f}",
                            })

        # 5) within_paper_row_clone
        row_num_sigs: Dict[Tuple, List[str]] = defaultdict(list)
        for r_i, cells in enumerate(rows_txt[1:], 1):
            if len(cells) < 5:
                continue
            nums = []
            for c in cells[1:]:
                m = re.match(r"^-?\d+\.\d{2,}", c.strip())
                if m:
                    nums.append(m.group(0))
            if len(nums) >= 5 and len(set(nums)) >= 4:
                row_num_sigs[tuple(nums[:6])].append(cells[0][:40])
        for sig, names in row_num_sigs.items():
            if len(names) >= 2 and len(set(names)) >= 2:
                res["xml_alerts"].append({
                    "rule": "within_paper_row_clone",
                    "table": label,
                    "row": -1,
                    "detail": f"rows={names[:4]} share {sig}",
                })

        # 6) arm_sum_mismatch (check rows labeled Total with n=...)
        if len(rows_txt) >= 4:
            # Find integer-count total row if present in first column
            tot_rows = [i for i, r in enumerate(rows_txt) if r and re.match(r"^(?:total|all\s+patients|overall)\b", r[0].strip(), re.I)]
            for tr_i in tot_rows:
                if tr_i < 2:
                    continue
                for c_i in range(1, min(len(rows_txt[tr_i]), 5)):
                    mt = re.match(r"^(\d+)$", rows_txt[tr_i][c_i].strip())
                    if not mt:
                        continue
                    tval = int(mt.group(1))
                    if tval < 10:
                        continue
                    # Sum integer rows above up to previous non-numeric header
                    above = []
                    for k in range(tr_i - 1, 0, -1):
                        if c_i < len(rows_txt[k]):
                            mc = re.match(r"^(\d+)(?:\s*\(|$)", rows_txt[k][c_i].strip())
                            if mc:
                                above.append(int(mc.group(1)))
                            else:
                                break
                    if len(above) >= 2:
                        s_ab = sum(above)
                        if s_ab != tval and abs(s_ab - tval) >= 2 and abs(s_ab - tval) / tval <= 0.5:
                            res["xml_alerts"].append({
                                "rule": "arm_sum_mismatch",
                                "table": label,
                                "row": tr_i,
                                "detail": f"col={c_i} sum={s_ab} ({above}) vs total={tval}",
                            })

    # ICLAC v14 Table-1 scan (strictly body text, excl. references)
    if ICLAC_AVAILABLE and body_text:
        try:
            scanner = cls_mod.ICLACScanner() if hasattr(cls_mod, "ICLACScanner") else None
            if scanner is not None:
                hits = scanner.scan_text(body_text)
                for h in hits:
                    hd = h if isinstance(h, dict) else (h.__dict__ if hasattr(h, "__dict__") else {"raw": str(h)})
                    res["iclac_hits"].append(hd)
        except Exception as e:
            res["iclac_error"] = str(e)[:120]

    return res


def audit_paper(paper: Dict[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {
        "hub_id": paper["hub_id"],
        "pmcid": paper["pmcid"],
        "pmid": paper["pmid"],
        "doi": paper["doi"],
        "year": paper["year"],
        "journal": paper["journal"],
        "title": paper["title"],
        "last_author": paper["last_author"],
        "last_author_affil": paper["last_author_affil"][:220],
        "excel_source": paper["excel_source"],
        "n_workbooks_valid": 0,
        "numeric_cells": 0,
        "formula_cells": 0,
        "excel_findings": [],
        "workbook_meta": [],
        "xml_audit": {},
    }
    excel_files = [
        Path(f) for f in paper.get("downloaded_files", [])
        if f.lower().endswith((".xlsx", ".xls")) and Path(f).exists()
    ]
    wbs = []
    for ef in excel_files:
        wb = parse_xlsx_ooxml(ef) if ef.suffix.lower() == ".xlsx" else parse_xls_legacy(ef)
        if not wb.get("error") and wb.get("numeric_cells", 0) > 0:
            wbs.append(wb)
            out["n_workbooks_valid"] += 1
            out["numeric_cells"] += wb["numeric_cells"]
            out["formula_cells"] += wb["formula_cells"]
    if wbs:
        ex_res = run_excel_detectors(wbs)
        out["excel_findings"] = ex_res["findings"]
        out["workbook_meta"] = ex_res["workbooks"]

    if paper.get("xml_path"):
        out["xml_audit"] = audit_xml_tables_and_stats(paper["xml_path"])
    return out


def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    all_papers = []
    for h in manifest["hubs"]:
        all_papers.extend(h["papers"])
    print(f"[AUDIT] Auditing {len(all_papers)} Ring-3 papers across 4 hubs (max 6 threads)...")

    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(audit_paper, p): p["pmcid"] for p in all_papers}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                results.append(fut.result())
            except Exception as e:
                print(f"[ERR] {futs[fut]}: {e}")
            if i % 20 == 0 or i == len(all_papers):
                print(f"  progress: {i}/{len(all_papers)}")

    # Summarize per hub
    hub_summary = {}
    for h in manifest["hubs"]:
        hid = h["hub_id"]
        sub = [r for r in results if r["hub_id"] == hid]
        ex_papers = [r for r in sub if r["n_workbooks_valid"] > 0]
        xml_tbl_papers = [r for r in sub if r["xml_audit"].get("n_tables", 0) > 0]
        hub_summary[hid] = {
            "ring3_papers": len(sub),
            "excel_papers_valid": len(ex_papers),
            "workbooks_valid": sum(r["n_workbooks_valid"] for r in ex_papers),
            "numeric_cells": sum(r["numeric_cells"] for r in ex_papers),
            "excel_findings_raw": sum(len(r["excel_findings"]) for r in ex_papers),
            "xml_table_papers": len(xml_tbl_papers),
            "xml_tables_total": sum(r["xml_audit"].get("n_tables", 0) for r in sub),
            "xml_alerts_raw": sum(len(r["xml_audit"].get("xml_alerts", [])) for r in sub),
            "statcheck_checks": sum(r["xml_audit"].get("statcheck_checks", 0) for r in sub),
            "statcheck_decision_errors_raw": sum(len(r["xml_audit"].get("statcheck_decision_errors", [])) for r in sub),
            "iclac_hits_raw": sum(len(r["xml_audit"].get("iclac_hits", [])) for r in sub),
        }

    OUT_PATH.write_text(json.dumps({
        "cluster_id": "C162",
        "iclac_available": ICLAC_AVAILABLE,
        "hub_summary": hub_summary,
        "results": results,
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[DONE] Saved {OUT_PATH}")
    print(json.dumps(hub_summary, indent=2))


if __name__ == "__main__":
    main()
