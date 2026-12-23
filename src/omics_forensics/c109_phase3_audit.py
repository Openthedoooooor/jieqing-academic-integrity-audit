#!/usr/bin/env python3
"""
Cluster C82 Phase 3: Full v1.2+ Excel Forensics (XLSX + XLS) + Cross-Paper Block Dedup
+ Biomedical Subscript-Aware Statcheck Audit on R2 (16 CPU workers).

Integrates:
  - Core `excel_forensics.py` (vertical 3-tier exact/offset/linear, hidden sheets/rows/cols, formula-cache mismatch, hardcoded overrides)
  - Horizontal exact + constant-offset (cross-sheet & cross-workbook)
  - Decimal-tail integer-shift (`tail_lock_hits`)
  - `SEQ6` cyclic 6-digit keyboard runs (`excel_formula_rng_hunter.detect_seq6_keyboard_runs`)
  - `SYM_TRIP` [M+-d, M] symmetric triplicates (`detect_symmetric_triplicate_offsets`) + Synthetic Midpoint `C == (A+B)/2`
  - `.12/.23/.34` adjacent-digit keyboard decimal binomial detector (p < 1e-6)
  - Constant-ratio scaling (`B = k*A`), Copy+Uniform-Jitter, Raw OOXML <f> RNG/offset/scale/affine formulas & Comments & docProps
  - Legacy `.xls` audit via `xlrd`
  - Within-PI & Cross-PI cross-paper high-precision numerical block deduplication
  - Biomedical subscript-aware `statcheck` (`strikeA_full_cohort_statcheck._scan_xml_worker`) on all harvested JATS XMLs
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import re
import signal
import sys
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np
from openpyxl.utils import get_column_letter
from scipy.stats import binomtest

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/sweep_biomed_statcheck_w2")

import excel_forensics as ef  # noqa: E402
from excel_forensics import _parse_xlsx_xml, is_benign_sequence, is_non_monotonic  # noqa: E402
import excel_formula_rng_hunter as efh  # noqa: E402
import strikeA_full_cohort_statcheck as scw2  # noqa: E402

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C109_metabolights_w3_rct_lifeomics_r1")
HARVEST_JSON = BASE / "c109_phase2_harvest_manifest.json"
_AI_SUSP_COMMENT_RE = re.compile(
    r"(?:chatgpt|openai|gpt-?[345]|claude|deepseek|qwen|kimi|doubao|wenxin|copilot|gemini|llm|ai生成|提示词|润色|"
    r"改一下|调小|调大|修改数据|修改数值|改数据|造假|编造|凑数|调p值|p值显著|不够显著|替换一下|手动改|"
    r"fabricat|faked|manipulat|make\s+signif|adjust\s+p|tweak\s+val|generated\s+by\s+ai|as\s+an\s+ai)",
    re.I,
)

_RNG_FORMULA_RE = re.compile(
    r"\b(?:RAND|RANDBETWEEN|RANDARRAY|NORM\.INV|NORMINV|NORM\.S\.INV|NORMSINV|LOGNORM\.INV|T\.INV)\s*\(",
    re.I,
)
_OFFSET_FORMULA_RE = re.compile(r"^=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([+-])\s*(\d+(?:\.\d+)?)\s*$")
_SCALE_FORMULA_RE = re.compile(r"^=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([*/])\s*(\d+(?:\.\d+)?)\s*$")
_AFFINE_FORMULA_RE = re.compile(r"^=?\s*(?:[A-Za-z0-9_'\s]+!)?\$?[A-Z]{1,3}\$?\d+\s*([*/])\s*(\d+(?:\.\d+)?)\s*([+-])\s*(\d+(?:\.\d+)?)\s*$")
_BENIGN_FACTORS = {1e-6, 1e-4, 1e-3, 0.01, 0.1, 0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 10.0, 12.0, 24.0, 60.0, 100.0, 1000.0, 3600.0, 1e4, 1e5, 1e6}
_OMICS_HDR_RE = re.compile(
    r"(p[\._-]?val|padj|fdr|q[\._-]?val|log2?fc|fold.?change|overlap|pathway|patient.?id|sample.?id|"
    r"fpr|tpr|auc|depth|ref_count|alt_count|peptide|unique|coverage|count|score|rank|start|end|pos|chr|"
    r"1000g|gnomad|log10|dose|conc|time|day|week|hour|min|sec|ev$|wavelength|2theta|m/z|net_benefit)",
    re.I,
)
_ADJ_2DIG = {
    "01", "12", "23", "34", "45", "56", "67", "78", "89",
    "98", "87", "76", "65", "54", "43", "32", "21", "10",
}


def _decimal_places(s: str) -> int:
    s = (s or "").strip()
    if "e" in s.lower():
        return 4
    if "." not in s:
        return 0
    return len(s.split(".", 1)[1].rstrip("0"))


def _read_docprops(p: Path) -> Dict[str, str]:
    meta: Dict[str, str] = {}
    try:
        with zipfile.ZipFile(p, "r") as zf:
            if "docProps/core.xml" in zf.namelist():
                cr = ET.fromstring(zf.read("docProps/core.xml"))
                for el in cr:
                    tag = el.tag.split("}")[-1]
                    if el.text and el.text.strip():
                        meta[tag] = el.text.strip()
    except Exception:
        pass
    return meta


def _detect_keyboard_decimals_sheet(raw_nums: List[Tuple[str, str, float]], wb_name: str, sname: str) -> List[Dict[str, Any]]:
    """Detect .12/.23/.34 adjacent-digit 2-decimal keyboard patterns on non-formula continuous floats."""
    cand_cells: List[Tuple[str, str, float, str]] = []
    seen_vals: List[float] = []
    for cref, raw_s, fv in raw_nums:
        s = raw_s.strip()
        if "." not in s or "e" in s.lower():
            continue
        frac = s.split(".", 1)[1]
        if len(frac) not in (2, 3):
            continue
        # Only exact 2-digit or 3-digit non-zero-ending fractional strings
        f2 = frac[:2]
        if len(f2) != 2 or not f2.isdigit():
            continue
        cand_cells.append((cref, s, fv, f2))
        seen_vals.append(fv)

    if len(cand_cells) < 20:
        return []
    # Reject monotonic axes / uniform step grids
    arr = np.asarray(seen_vals, dtype=np.float64)
    if len(set(np.round(arr, 4))) < 12:
        return []
    # Check if >70% consecutive diffs are constant (e.g., 0.12, 0.24, 0.36... or 1.01, 2.01...)
    diffs = np.round(np.diff(arr), 4)
    if len(diffs) > 0:
        top_d_cnt = Counter(diffs).most_common(1)[0][1]
        if top_d_cnt / len(diffs) > 0.45:
            return []

    adj_hits = [c for c in cand_cells if c[3] in _ADJ_2DIG]
    n = len(cand_cells)
    k = len(adj_hits)
    frac_adj = k / n
    if frac_adj < 0.45:
        return []
    pval = float(binomtest(k, n, 0.18, alternative="greater").pvalue)
    if pval >= 1e-6:
        return []
    return [
        {
            "tier": "L1" if pval < 1e-12 else "L2",
            "category": "excel_keyboard_adjacent_decimals",
            "file": wb_name,
            "sheet": sname,
            "adj_count": k,
            "total_2_3dp_cells": n,
            "adj_fraction": round(frac_adj, 4),
            "binomial_p": pval,
            "sample_cells": [f"{c[0]}={c[1]}" for c in adj_hits[:12]],
        }
    ]


def _parse_xls_legacy(xls_path: Path) -> Optional[Dict[str, Any]]:
    """Parse legacy .xls binary file via xlrd into the same lightweight workbook dict used by v1.2 extensions."""
    try:
        import xlrd
        book = xlrd.open_workbook(str(xls_path), formatting_info=False)
    except Exception:
        return None

    class _Cell:
        __slots__ = ("row", "col", "coord", "float_value", "raw_value_str", "text_value", "formula")
        def __init__(self, row: int, col: int, fv: Optional[float], raw_s: str, txt: str):
            self.row = row
            self.col = col
            self.coord = f"{get_column_letter(col)}{row}"
            self.float_value = fv
            self.raw_value_str = raw_s
            self.text_value = txt
            self.formula = None

    sheets = []
    for sh in book.sheets()[:30]:
        if sh.nrows > 3000 or sh.ncols > 150:
            max_r, max_c = min(sh.nrows, 1000), min(sh.ncols, 80)
        else:
            max_r, max_c = sh.nrows, sh.ncols
        cells = {}
        for r in range(max_r):
            for c in range(max_c):
                val = sh.cell_value(r, c)
                ct = sh.cell_type(r, c)
                if ct == xlrd.XL_CELL_NUMBER and math.isfinite(float(val)):
                    fv = float(val)
                    raw_s = repr(fv)
                    cells[(r + 1, c + 1)] = _Cell(r + 1, c + 1, fv, raw_s, "")
                elif ct == xlrd.XL_CELL_TEXT and str(val).strip():
                    cells[(r + 1, c + 1)] = _Cell(r + 1, c + 1, None, "", str(val).strip())
        sheets.append({"name": sh.name, "cells": cells, "state": "visible"})
    return {"file_name": xls_path.name, "file_path": str(xls_path), "sheets": sheets, "is_legacy_xls": True}


def _scan_extensions(wbs: List[Dict[str, Any]], pmid: str, pi_id: str) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """Run all v1.2+ forensic detectors + return cross-paper vector fingerprints."""
    rng_hits: List[Dict[str, Any]] = []
    off_formula_hits: List[Dict[str, Any]] = []
    scale_affine_formula_hits: List[Dict[str, Any]] = []
    comment_hits: List[Dict[str, Any]] = []
    ai_comment_hits: List[Dict[str, Any]] = []
    tail_lock_hits: List[Dict[str, Any]] = []
    midpoint_hits: List[Dict[str, Any]] = []
    sym_trip_hits: List[Dict[str, Any]] = []
    seq6_hits: List[Dict[str, Any]] = []
    kbd_dec_hits: List[Dict[str, Any]] = []
    horiz_hits: List[Dict[str, Any]] = []
    ratio_hits: List[Dict[str, Any]] = []
    jitter_hits: List[Dict[str, Any]] = []
    docprops_map: Dict[str, Dict[str, str]] = {}

    all_vert_segs: List[Dict[str, Any]] = []
    all_horiz_segs: List[Dict[str, Any]] = []
    cross_paper_fps: List[Dict[str, Any]] = []

    for wb in wbs:
        wb_name = wb["file_name"]
        p = Path(wb["file_path"])
        if not wb.get("is_legacy_xls"):
            docprops_map[wb_name] = _read_docprops(p)
            # Comments & AI/Suspicious-Note scan (xl/comments*.xml & xl/threadedComments/*.xml)
            try:
                with zipfile.ZipFile(p, "r") as zf:
                    for zn in zf.namelist():
                        zl = zn.lower()
                        if "comments" in zl and zl.endswith(".xml"):
                            try:
                                croot = ET.fromstring(zf.read(zn))
                                for elem in croot.iter():
                                    tag = elem.tag.split("}")[-1].lower()
                                    if tag in ("comment", "threadedcomment"):
                                        ref = elem.attrib.get("ref", "")
                                        txt = " ".join("".join(elem.itertext()).split())
                                        if txt:
                                            if _AI_SUSP_COMMENT_RE.search(txt):
                                                ai_comment_hits.append({"tier": "L1", "file": wb_name, "xml_part": zn, "ref": ref, "text": txt[:400]})
                                            if len(comment_hits) < 30:
                                                comment_hits.append({"file": wb_name, "xml_part": zn, "ref": ref, "text": txt[:250]})
                            except Exception:
                                pass
            except Exception:
                pass

        for sheet in wb["sheets"]:
            sname = sheet["name"]
            cells = sheet["cells"]

            # Collect raw non-formula nums & num_cols for SEQ6, SYM_TRIP, and keyboard decimals
            s_raw_nums: List[Tuple[str, str, float]] = []
            s_num_cols: Dict[int, Dict[int, float]] = defaultdict(dict)
            s_headers: Dict[int, str] = {}
            off_by_col: Dict[int, List[Tuple[str, str, str, str]]] = defaultdict(list)

            for rec in cells.values():
                if rec.text_value and rec.row <= 5 and rec.col not in s_headers:
                    s_headers[rec.col] = rec.text_value.strip()
                if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                    s_num_cols[rec.col][rec.row] = rec.float_value
                    if not rec.formula:
                        s_raw_nums.append((rec.coord, rec.raw_value_str or repr(rec.float_value), rec.float_value))
                if rec.formula:
                    ft = rec.formula.strip()
                    if _RNG_FORMULA_RE.search(ft):
                        rng_hits.append({"tier": "L1", "file": wb_name, "sheet": sname, "coord": rec.coord, "formula": ft, "val": rec.raw_value_str})
                    mo = _OFFSET_FORMULA_RE.match(ft)
                    if mo:
                        off_by_col[rec.col].append((rec.coord, ft, mo.group(1), mo.group(2)))
                    ms = _SCALE_FORMULA_RE.match(ft)
                    if ms and len(scale_affine_formula_hits) < 30:
                        fval = float(ms.group(2))
                        if fval != 0.0 and fval not in _BENIGN_FACTORS:
                            scale_affine_formula_hits.append({"kind": "scale", "file": wb_name, "sheet": sname, "coord": rec.coord, "formula": ft, "val": rec.raw_value_str})
                    ma = _AFFINE_FORMULA_RE.match(ft)
                    if ma and len(scale_affine_formula_hits) < 30:
                        scale_affine_formula_hits.append({"kind": "affine", "file": wb_name, "sheet": sname, "coord": rec.coord, "formula": ft, "val": rec.raw_value_str})

            for ci, items in off_by_col.items():
                if len(items) >= 4:
                    (sgn, val), cnt = Counter((s, v) for _, _, s, v in items).most_common(1)[0]
                    if cnt >= 4 and float(val) != 0.0:
                        off_formula_hits.append({"tier": "L2", "file": wb_name, "sheet": sname, "col": get_column_letter(ci), "count": cnt, "offset": f"{sgn}{val}", "samples": [f"{c}:{fm}" for c, fm, _, _ in items[:5]]})

            # SEQ6 (Detector F5)
            for f in efh.detect_seq6_keyboard_runs(s_raw_nums, wb_name, sname):
                seq6_hits.append(asdict(f))

            # SYM_TRIP (Detector F6 — skip huge >500-row / >100-col omics tables)
            max_col_len = max((len(v) for v in s_num_cols.values()), default=0)
            if 2 <= len(s_num_cols) <= 100 and max_col_len <= 500:
                for f in efh.detect_symmetric_triplicate_offsets(s_num_cols, s_headers, wb_name, sname):
                    sym_trip_hits.append(asdict(f))

            # .12/.23/.34 adjacent keyboard decimals
            kbd_dec_hits.extend(_detect_keyboard_decimals_sheet(s_raw_nums, wb_name, sname))

            # Group by col & row for vertical/horizontal segments
            by_col: Dict[int, List[Any]] = defaultdict(list)
            by_row: Dict[int, List[Any]] = defaultdict(list)
            for rec in cells.values():
                by_col[rec.col].append(rec)
                by_row[rec.row].append(rec)

            sheet_vert: List[Dict[str, Any]] = []
            for c_idx, crecs in sorted(by_col.items()):
                crecs.sort(key=lambda r: r.row)
                rmap = {r.row: r for r in crecs}
                cur_r, cur_v, cur_s, cur_f = [], [], [], []
                prev_r = -10

                def _flush_v():
                    if 4 <= len(cur_v) <= 600:
                        hdr = " | ".join(
                            rmap[hr].text_value.strip()
                            for hr in range(max(1, cur_r[0] - 4), cur_r[0])
                            if hr in rmap and rmap[hr].text_value
                        )
                        seg = {
                            "file": wb_name,
                            "sheet": sname,
                            "col_idx": c_idx,
                            "col": get_column_letter(c_idx),
                            "header": hdr,
                            "rows": list(cur_r),
                            "vals": np.asarray(cur_v, dtype=np.float64),
                            "raws": list(cur_s),
                            "any_formula": any(cur_f),
                        }
                        all_vert_segs.append(seg)
                        sheet_vert.append(seg)
                    cur_r.clear(); cur_v.clear(); cur_s.clear(); cur_f.clear()

                for rec in crecs:
                    if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                        if cur_r and rec.row > prev_r + 1:
                            _flush_v()
                        cur_r.append(rec.row); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value)); cur_f.append(rec.formula is not None)
                        prev_r = rec.row
                    else:
                        if cur_r:
                            _flush_v()
                        prev_r = rec.row
                _flush_v()

            if len(by_row) <= 1000:
                for r_idx, rrecs in sorted(by_row.items()):
                    rrecs.sort(key=lambda r: r.col)
                    cmap = {r.col: r for r in rrecs}
                    cur_c, cur_v, cur_s, cur_f = [], [], [], []
                    prev_c = -10

                    def _flush_h():
                        if 4 <= len(cur_v) <= 200:
                            lbl = " | ".join(
                                cmap[hc].text_value.strip()
                                for hc in range(max(1, cur_c[0] - 3), cur_c[0])
                                if hc in cmap and cmap[hc].text_value
                            )
                            all_horiz_segs.append(
                                {
                                    "file": wb_name,
                                    "sheet": sname,
                                    "row": r_idx,
                                    "label": lbl,
                                    "cols": list(cur_c),
                                    "vals": np.asarray(cur_v, dtype=np.float64),
                                    "raws": list(cur_s),
                                    "any_formula": any(cur_f),
                                }
                            )
                        cur_c.clear(); cur_v.clear(); cur_s.clear(); cur_f.clear()

                    for rec in rrecs:
                        if rec.float_value is not None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e100:
                            if cur_c and rec.col > prev_c + 1:
                                _flush_h()
                            cur_c.append(rec.col); cur_v.append(rec.float_value); cur_s.append(rec.raw_value_str or repr(rec.float_value)); cur_f.append(rec.formula is not None)
                            prev_c = rec.col
                        else:
                            if cur_c:
                                _flush_h()
                            prev_c = rec.col
                    _flush_h()

            # Within-sheet Tail-Lock & Synthetic Midpoint
            clean_sv = [s for s in sheet_vert if (not s["any_formula"]) and (not _OMICS_HDR_RE.search(s["header"])) and len(s["vals"]) >= 4]
            by_span: Dict[Tuple[int, int], List[Dict[str, Any]]] = defaultdict(list)
            for s in clean_sv[:80]:
                by_span[(s["rows"][0], s["rows"][-1])].append(s)

            for (r0, r1), grp in by_span.items():
                if len(grp) < 2:
                    continue
                grp.sort(key=lambda x: x["col_idx"])
                for i in range(len(grp)):
                    s1 = grp[i]
                    v1, raws1 = s1["vals"], s1["raws"]
                    for j in range(i + 1, min(len(grp), i + 6)):
                        s2 = grp[j]
                        if len(tail_lock_hits) >= 25:
                            break
                        v2, raws2 = s2["vals"], s2["raws"]
                        if len(v1) != len(v2):
                            continue
                        matched_rows, deltas_tl = [], []
                        for k in range(len(v1)):
                            if _decimal_places(raws1[k]) >= 4 and _decimal_places(raws2[k]) >= 4:
                                d = v2[k] - v1[k]
                                if abs(d) >= 0.5 and abs(d - round(d)) <= 1e-5:
                                    matched_rows.append(s1["rows"][k])
                                    deltas_tl.append(int(round(d)))
                        if len(matched_rows) >= 3 and len(set(deltas_tl)) >= 2:
                            tail_lock_hits.append(
                                {
                                    "tier": "L1",
                                    "category": "excel_tail_lock_integer_offset",
                                    "file": wb_name,
                                    "sheet": sname,
                                    "range_a": f"{s1['col']}{r0}:{s1['col']}{r1}",
                                    "range_b": f"{s2['col']}{r0}:{s2['col']}{r1}",
                                    "header_a": s1["header"],
                                    "header_b": s2["header"],
                                    "matched_count": len(matched_rows),
                                    "integer_deltas": deltas_tl[:8],
                                    "vals_a": raws1[:8],
                                    "vals_b": raws2[:8],
                                }
                            )

                if len(grp) >= 3:
                    for i in range(len(grp)):
                        for j in range(i + 1, min(len(grp), i + 5)):
                            for k in range(j + 1, min(len(grp), i + 6)):
                                sa, sb, sc = grp[i], grp[j], grp[k]
                                va, vb, vc = sa["vals"], sb["vals"], sc["vals"]
                                if not (len(va) == len(vb) == len(vc) >= 4):
                                    continue
                                for mid_s, x_s, y_s in ((sc, sa, sb), (sb, sa, sc), (sa, sb, sc)):
                                    if len(midpoint_hits) >= 25:
                                        break
                                    vm, vx, vy = mid_s["vals"], x_s["vals"], y_s["vals"]
                                    good = 0
                                    for idx_r in range(len(vm)):
                                        if abs(vx[idx_r] - vy[idx_r]) > 1e-3 and _decimal_places(mid_s["raws"][idx_r]) >= 3:
                                            if abs(vm[idx_r] - 0.5 * (vx[idx_r] + vy[idx_r])) <= 5e-5 * max(1.0, abs(vm[idx_r])):
                                                good += 1
                                    if good >= 4 and not re.search(r"\b(mean|avg|average|mid)\b", mid_s["header"], re.I):
                                        midpoint_hits.append(
                                            {
                                                "tier": "L1",
                                                "category": "excel_synthetic_midpoint_replicate",
                                                "file": wb_name,
                                                "sheet": sname,
                                                "midpoint_col": f"{mid_s['col']}{r0}:{mid_s['col']}{r1}",
                                                "midpoint_header": mid_s["header"],
                                                "src_cols": f"{x_s['col']}+{y_s['col']}",
                                                "exact_rows": good,
                                                "total_rows": len(vm),
                                                "vals_mid": mid_s["raws"][:6],
                                                "vals_x": x_s["raws"][:6],
                                                "vals_y": y_s["raws"][:6],
                                            }
                                        )

    # Horizontal row-wise exact & constant-offset detector
    h_exact_b: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    h_diff_b: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    for si, seg in enumerate(all_horiz_segs[:2500]):
        vals = seg["vals"]
        if len(vals) < 4 or is_benign_sequence(vals, seg["raws"], seg["label"])[0]:
            continue
        diffs = np.diff(vals)
        for i in range(len(vals) - 3):
            w = vals[i : i + 4]
            if float(np.ptp(w)) <= 1e-6:
                continue
            h_exact_b[tuple(int(round(x * 1e5)) for x in w)].append((si, i))
            dw = diffs[i : i + 3]
            if float(np.std(dw)) > 1e-5:
                h_diff_b[tuple(int(round(d * 1e3)) for d in dw)].append((si, i))

    seen_h = set()
    for mode, buckets in (("horizontal_exact", h_exact_b), ("horizontal_offset", h_diff_b)):
        for hits in buckets.values():
            if len(hits) < 2 or len(hits) > 60 or len(horiz_hits) >= 120:
                continue
            for a_i in range(len(hits)):
                s1, i1 = hits[a_i]
                for b_i in range(a_i + 1, len(hits)):
                    s2, i2 = hits[b_i]
                    if s1 == s2:
                        continue
                    kp = (min(s1, s2), max(s1, s2), mode)
                    if kp in seen_h:
                        continue
                    seg1, seg2 = all_horiz_segs[s1], all_horiz_segs[s2]
                    v1, v2 = seg1["vals"], seg2["vals"]
                    a_s, b_s, a_e, b_e = i1, i2, i1 + 4, i2 + 4
                    if mode == "horizontal_exact":
                        if float(np.max(np.abs(v1[a_s:a_e] - v2[b_s:b_e]))) > 1e-6:
                            continue
                        while a_s > 0 and b_s > 0 and abs(v1[a_s - 1] - v2[b_s - 1]) <= 1e-6:
                            a_s -= 1; b_s -= 1
                        while a_e < len(v1) and b_e < len(v2) and abs(v1[a_e] - v2[b_e]) <= 1e-6:
                            a_e += 1; b_e += 1
                        off_val = 0.0
                    else:
                        if float(np.max(np.abs(np.diff(v1[a_s:a_e]) - np.diff(v2[b_s:b_e])))) > 1e-6:
                            continue
                        off_val = float(np.median(v2[b_s:b_e] - v1[a_s:a_e]))
                        if abs(off_val) <= 1e-5:
                            continue
                        while a_s > 0 and b_s > 0 and abs((v2[b_s - 1] - v1[a_s - 1]) - off_val) <= 1e-6:
                            a_s -= 1; b_s -= 1
                        while a_e < len(v1) and b_e < len(v2) and abs((v2[b_e] - v1[a_e]) - off_val) <= 1e-6:
                            a_e += 1; b_e += 1
                    run1, run2 = v1[a_s:a_e], v2[b_s:b_e]
                    dp2_cnt = sum(1 for r in seg1["raws"][a_s:a_e] if _decimal_places(r) >= 2)
                    if len(run1) < 5 and not (mode == "horizontal_exact" and len(run1) == 4 and dp2_cnt >= 3):
                        continue
                    if is_benign_sequence(run1, seg1["raws"][a_s:a_e], seg1["label"])[0] or is_benign_sequence(run2, seg2["raws"][b_s:b_e], seg2["label"])[0]:
                        continue
                    if mode == "horizontal_offset":
                        sd_d = float(np.std(np.diff(run1)))
                        if sd_d <= 1e-5 or float(np.max(np.abs(np.diff(run1) - np.diff(run2)))) > min(1e-6, 1e-4 * sd_d):
                            continue
                    seen_h.add(kp)
                    r1_str = f"{seg1['file']}::{seg1['sheet']}!{get_column_letter(seg1['cols'][a_s])}{seg1['row']}:{get_column_letter(seg1['cols'][a_e-1])}{seg1['row']}"
                    r2_str = f"{seg2['file']}::{seg2['sheet']}!{get_column_letter(seg2['cols'][b_s])}{seg2['row']}:{get_column_letter(seg2['cols'][b_e-1])}{seg2['row']}"
                    horiz_hits.append(
                        {
                            "tier": "L1",
                            "category": f"excel_{mode}_duplicate",
                            "length": len(run1),
                            "offset": round(off_val, 6),
                            "range_a": r1_str,
                            "label_a": seg1["label"],
                            "range_b": r2_str,
                            "label_b": seg2["label"],
                            "vals_a": seg1["raws"][a_s:a_e][:8],
                            "vals_b": seg2["raws"][b_s:b_e][:8],
                        }
                    )

    # Constant-Ratio & Copy+Uniform-Jitter across vertical segments + collect Cross-Paper Fingerprints
    clean_v = [s for s in all_vert_segs[:350] if (not s["any_formula"]) and (not _OMICS_HDR_RE.search(s["header"])) and (not is_benign_sequence(s["vals"], s["raws"], s["header"])[0])]
    for i in range(len(clean_v)):
        s1 = clean_v[i]
        v1 = s1["vals"]
        # Collect high-precision cross-paper fingerprint
        if 5 <= len(v1) <= 120 and is_non_monotonic(v1) and len(set(np.round(v1, 5))) >= 4:
            dp2 = sum(1 for r in s1["raws"] if _decimal_places(r) >= 2)
            if dp2 >= 4 and len(cross_paper_fps) < 200:
                cross_paper_fps.append(
                    {
                        "pi_id": pi_id,
                        "pmid": pmid,
                        "loc": f"{s1['file']}::{s1['sheet']}!{s1['col']}{s1['rows'][0]}:{s1['col']}{s1['rows'][-1]}",
                        "hdr": s1["header"][:60],
                        "vals": [round(float(x), 6) for x in v1[:60]],
                    }
                )

        for j in range(i + 1, len(clean_v)):
            s2 = clean_v[j]
            if s1["header"] and s2["header"] and s1["header"].lower() == s2["header"].lower():
                continue
            v2 = s2["vals"]
            L = min(len(v1), len(v2))
            if L < 4:
                continue
            a, b = v1[:L], v2[:L]
            if float(np.max(np.abs(a - b))) <= 1e-6:
                continue
            if L >= 4 and bool(np.all(np.abs(a) > 1e-6)) and len(ratio_hits) < 30:
                rats = b / a
                med_k = float(np.median(rats))
                if abs(med_k - 1.0) > 1e-3 and 0.01 < abs(med_k) < 100.0:
                    if not any(abs(abs(med_k) - u) < 1e-3 for u in (0.01, 0.1, 2.0, 10.0, 30.0, 1/30.0, 60.0, 100.0)):
                        if float(np.max(np.abs(rats - med_k))) <= 1e-5 * abs(med_k) and is_non_monotonic(a):
                            ratio_hits.append({"tier": "L1", "length": L, "ratio_k": round(med_k, 6), "range_a": f"{s1['file']}::{s1['sheet']}!{s1['col']}{s1['rows'][0]}:{s1['col']}{s1['rows'][L-1]}", "header_a": s1["header"], "range_b": f"{s2['file']}::{s2['sheet']}!{s2['col']}{s2['rows'][0]}:{s2['col']}{s2['rows'][L-1]}", "header_b": s2["header"], "vals_a": s1["raws"][:6], "vals_b": s2["raws"][:6]})
            if L >= 6 and is_non_monotonic(a) and is_non_monotonic(b) and len(jitter_hits) < 30:
                std_a, std_b = float(np.std(a)), float(np.std(b))
                if std_a <= 1e-6 or std_b <= 1e-6:
                    continue
                r_ab = float(np.corrcoef(a, b)[0, 1])
                if r_ab <= 0.998:
                    continue
                deltas = b - a
                med_off = float(np.median(deltas))
                max_res = float(np.max(np.abs(deltas - med_off)))
                if max_res <= 1e-5 or max_res > 0.08 * std_a:
                    continue
                slope = float(np.polyfit(a, b, 1)[0])
                if not (0.95 <= slope <= 1.05):
                    continue
                loo_min = 1.0
                for dk in range(min(L, 10)):
                    sa_d, sb_d = np.delete(a, dk), np.delete(b, dk)
                    if float(np.std(sa_d)) > 1e-9 and float(np.std(sb_d)) > 1e-9:
                        loo_min = min(loo_min, float(np.corrcoef(sa_d, sb_d)[0, 1]))
                if loo_min < 0.995:
                    continue
                jitter_hits.append({"tier": "L2", "length": L, "pearson_r": round(r_ab, 6), "loo_min_r": round(loo_min, 6), "slope": round(slope, 5), "median_offset": round(med_off, 6), "max_jitter": round(max_res, 6), "range_a": f"{s1['file']}::{s1['sheet']}!{s1['col']}{s1['rows'][0]}:{s1['col']}{s1['rows'][L-1]}", "header_a": s1["header"], "range_b": f"{s2['file']}::{s2['sheet']}!{s2['col']}{s2['rows'][0]}:{s2['col']}{s2['rows'][L-1]}", "header_b": s2["header"], "vals_a": s1["raws"][:6], "vals_b": s2["raws"][:6], "deltas": [round(float(x), 5) for x in deltas[:6]]})

    # Also add horizontal non-monotonic high-precision fingerprints for cross-paper dedup
    for seg in all_horiz_segs[:400]:
        v1 = seg["vals"]
        if (not seg["any_formula"]) and 5 <= len(v1) <= 80 and is_non_monotonic(v1) and len(set(np.round(v1, 5))) >= 4:
            if not is_benign_sequence(v1, seg["raws"], seg["label"])[0]:
                dp2 = sum(1 for r in seg["raws"] if _decimal_places(r) >= 2)
                if dp2 >= 4 and len(cross_paper_fps) < 300:
                    cross_paper_fps.append(
                        {
                            "pi_id": pi_id,
                            "pmid": pmid,
                            "loc": f"{seg['file']}::{seg['sheet']}!R{seg['row']}C{seg['cols'][0]}:C{seg['cols'][-1]}",
                            "hdr": seg["label"][:60],
                            "vals": [round(float(x), 6) for x in v1[:60]],
                        }
                    )

    return (
        {
            "rng_formula_hits": rng_hits,
            "offset_formula_hits": off_formula_hits,
            "scale_affine_formula_hits": scale_affine_formula_hits,
            "comment_hits": comment_hits,
            "ai_comment_hits": ai_comment_hits,
            "tail_lock_hits": tail_lock_hits,
            "midpoint_hits": midpoint_hits,
            "sym_trip_hits": sym_trip_hits,
            "seq6_hits": seq6_hits,
            "kbd_dec_hits": kbd_dec_hits,
            "horizontal_hits": horiz_hits,
            "constant_ratio_hits": ratio_hits,
            "copy_jitter_hits": jitter_hits,
            "docprops": docprops_map,
        },
        cross_paper_fps,
    )



_ICLAC_PATTERNS = [
    ("L-02/LO2/HL-7702 (HeLa)", re.compile(r"\b(?:L-?02|LO2|HL-?7702)\b")),
    ("SMMC-7721 (HeLa)", re.compile(r"\bSMMC-?7721\b", re.I)),
    ("BEL-7402 (HeLa)", re.compile(r"\bBEL-?7402\b", re.I)),
    ("BEL-7404 (HeLa)", re.compile(r"\bBEL-?7404\b", re.I)),
    ("QGY-7701/7703/QSG-7701 (HeLa)", re.compile(r"\b(?:QGY-?770[13]|QSG-?7701)\b", re.I)),
    ("BGC-823 (HeLa)", re.compile(r"\bBGC-?823\b", re.I)),
    ("MGC-803 (HeLa)", re.compile(r"\bMGC-?803\b", re.I)),
    ("SGC-7901 (HeLa)", re.compile(r"\bSGC-?7901\b", re.I)),
    ("MKN-28 (MKN-74)", re.compile(r"\bMKN-?28\b", re.I)),
    ("ECV-304 (T24)", re.compile(r"\bECV-?304\b", re.I)),
    ("Chang liver (HeLa)", re.compile(r"\bChang\s+liver\b", re.I)),
    ("INT-407 (HeLa)", re.compile(r"\bINT-?407\b", re.I)),
    ("MDA-MB-435 (M14 melanoma)", re.compile(r"\bMDA-MB-435\b", re.I)),
]

def _scan_iclac_xml(xml_path: str) -> List[Dict[str, Any]]:
    hits = []
    try:
        txt = Path(xml_path).read_text(encoding="utf-8", errors="ignore")
        ref_i = txt.lower().find("<ref-list")
        body = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt[:ref_i] if ref_i > 0 else txt))
        for label, pat in _ICLAC_PATTERNS:
            m = pat.search(body)
            if m:
                ctx = body[max(0, m.start()-120):m.end()+140]
                if re.search(r"\b(?:cell|line|culture|hepatocyt|gastric|carcinoma|ATCC|DMEM|RPMI|obtained from|purchased from)\b", ctx, re.I):
                    if not re.search(r"\b(?:misidentif|contaminat|ICLAC)\b", ctx, re.I):
                        hits.append({"tier": "L2", "cell_line": label, "match": m.group(0), "context": ctx})
    except Exception:
        pass
    return hits


def audit_one_paper(paper: Dict[str, Any]) -> Dict[str, Any]:
    pmid = str(paper["pmid"])
    pi_id = paper["hub"]
    t0 = time.monotonic()

    # 1. Excel audit (SHA-256 deduped; handle both .xlsx and legacy .xls)
    xlsx_entries = paper.get("xlsx_files") or []
    usable_xlsx: List[str] = []
    usable_xls: List[Path] = []
    skipped: List[Dict[str, str]] = []
    seen_sha: Set[str] = set()

    for ent in xlsx_entries:
        p = Path(ent["path"])
        if not p.exists():
            continue
        raw_b = p.read_bytes()
        h = hashlib.sha256(raw_b).hexdigest()
        if h in seen_sha:
            skipped.append({"file": p.name, "reason": "dup_sha256"})
            continue
        seen_sha.add(h)
        if raw_b.startswith(b"PK"):
            try:
                with zipfile.ZipFile(p, "r") as zf:
                    sizes = [i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename]
                    if max(sizes, default=0) > 8 * 1024 * 1024 or sum(sizes) > 18 * 1024 * 1024:
                        skipped.append({"file": p.name, "reason": "massive_omics_sheet_xml"})
                        continue
                usable_xlsx.append(str(p))
            except Exception as exc:
                skipped.append({"file": p.name, "reason": f"bad_zip:{exc}"})
        elif raw_b.startswith(b"\xd0\xcf\x11\xe0"):
            if len(raw_b) <= 15 * 1024 * 1024:
                usable_xls.append(p)
            else:
                skipped.append({"file": p.name, "reason": "massive_xls"})

    core_findings: List[Dict[str, Any]] = []
    xlsx_wbs: List[Dict[str, Any]] = []
    wbs: List[Dict[str, Any]] = []
    for fp in usable_xlsx:
        try:
            wb = _parse_xlsx_xml(Path(fp))
            if wb:
                xlsx_wbs.append(wb)
                wbs.append(wb)
        except Exception as exc:
            skipped.append({"file": Path(fp).name, "reason": f"parse_err:{exc}"})
    for xp in usable_xls:
        wb_xls = _parse_xls_legacy(xp)
        if wb_xls:
            wbs.append(wb_xls)
        else:
            skipped.append({"file": xp.name, "reason": "xlrd_err"})

    # Run core excel_forensics.py (single-parse!) on all .xlsx workbooks
    if xlsx_wbs:
        class _CoreTimeout(Exception):
            pass
        def _alarm_hdlr(signum, frame):
            raise _CoreTimeout("core_ef_timeout_45s")
        old_h = signal.signal(signal.SIGALRM, _alarm_hdlr)
        signal.alarm(45)
        try:
            counter = [0]
            f_objs = []
            for wb in xlsx_wbs:
                f_objs.extend(ef._audit_workbook_structure(wb, None, counter))
            all_segs = ef._extract_numeric_segments(xlsx_wbs)
            # Cap segment length <= 250 for fast zero-timeout 3-tier duplicate matching
            col_segs = [s for s in all_segs if s.orientation == "col" and len(s.values) <= 250]
            row_segs = [s for s in all_segs if s.orientation == "row" and len(s.values) <= 250]
            if len(col_segs) > 500:
                col_segs_filt = [s for s in col_segs if len(s.values) <= 400 and not _OMICS_HDR_RE.search(s.header or "")]
                if len(col_segs_filt) > 500:
                    by_wb: Dict[str, List[Any]] = defaultdict(list)
                    for s in col_segs_filt:
                        by_wb[s.workbook_name].append(s)
                    for wb_segs in by_wb.values():
                        if 2 <= len(wb_segs) <= 350:
                            f_objs.extend(ef._detect_3tier_duplicates(wb_segs, counter))
                    col_segs = col_segs_filt[:500]
                else:
                    col_segs = col_segs_filt
            if 2 <= len(col_segs) <= 500:
                f_objs.extend(ef._detect_3tier_duplicates(col_segs, counter))
            if 2 <= len(row_segs) <= 500:
                f_objs.extend(ef._detect_3tier_duplicates(row_segs, counter))
            core_findings = [f.to_dict() for f in f_objs]
        except Exception as exc:
            skipped.append({"file": "core_ef", "reason": str(exc)})
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_h)

    ext_res, cross_fps = _scan_extensions(wbs, pmid, pi_id) if wbs else ({}, [])

    # 2. Biomedical Subscript-Aware Statcheck on JATS XML
    stat_res: Optional[Dict[str, Any]] = None
    xml_path = paper.get("xml_path")
    if xml_path and Path(xml_path).exists():
        try:
            stat_res = scw2._scan_xml_worker(
                (paper.get("pmcid") or pmid, xml_path, {"pmid": pmid, "doi": paper.get("doi", ""), "pi_id": pi_id})
            )
        except Exception as exc:
            stat_res = {"error": str(exc), "parsed_total": 0, "inconsistencies": []}

    # Compact alert count summary
    n_ext_alerts = 0
    if ext_res:
        for k in (
            "rng_formula_hits", "offset_formula_hits", "scale_affine_formula_hits",
            "ai_comment_hits", "tail_lock_hits", "midpoint_hits", "sym_trip_hits", "seq6_hits",
            "kbd_dec_hits", "horizontal_hits", "constant_ratio_hits", "copy_jitter_hits",
        ):
            n_ext_alerts += len(ext_res.get(k) or [])

    return {
        "pi_id": pi_id,
        "pi_name": paper["pi_name"],
        "hub": pi_id, "pi_role": paper.get("pi_role", ""), "archives_unpacked": paper.get("archives_unpacked", 0), "lockout_accessions": paper.get("lockout_accessions", []),
        "pmid": pmid,
        "pmcid": paper.get("pmcid", ""),
        "doi": paper.get("doi", ""),
        "pub_year": paper.get("pub_year"),
        "journal": paper.get("journal", ""),
        "title": paper.get("title", ""),
        
        "previously_flagged_tag": paper.get("previously_flagged_tag", ""),
        "is_retracted_pubmed": paper.get("is_retracted_pubmed", False),
        "is_erratum_pubmed": paper.get("is_erratum_pubmed", False),
        "workbooks_parsed": len(wbs),
        "xlsx_parsed": len(usable_xlsx),
        "xls_parsed": len(usable_xls),
        "skipped_files": skipped,
        "core_findings": core_findings,
        "ext_findings": ext_res,
        "n_core_alerts": len(core_findings),
        "n_ext_alerts": n_ext_alerts,
        "statcheck": stat_res, "iclac_hits": _scan_iclac_xml(xml_path) if (xml_path and Path(xml_path).exists()) else [],
        "cross_paper_fps": cross_fps,
        "elapsed_sec": round(time.monotonic() - t0, 2),
    }


def detect_cross_paper_duplicates(all_fps: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Detect identical or constant-offset >=5-element high-precision experimental vectors across DIFFERENT papers."""
    exact_buckets: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    diff_buckets: Dict[Tuple[int, ...], List[Tuple[int, int]]] = defaultdict(list)
    for idx, fp in enumerate(all_fps):
        vals = fp["vals"]
        if len(vals) < 5:
            continue
        diffs = [vals[k + 1] - vals[k] for k in range(len(vals) - 1)]
        for i in range(len(vals) - 4):
            w = vals[i : i + 5]
            if max(w) - min(w) <= 1e-4 or len(set(round(x, 4) for x in w)) < 4:
                continue
            exact_buckets[tuple(int(round(x * 1e4)) for x in w)].append((idx, i))
            dw = diffs[i : i + 4]
            if float(np.std(dw)) > 1e-4:
                diff_buckets[tuple(int(round(d * 1e3)) for d in dw)].append((idx, i))

    hits: List[Dict[str, Any]] = []
    seen_pairs = set()
    for mode, buckets in (("cross_paper_exact", exact_buckets), ("cross_paper_offset", diff_buckets)):
        for items in buckets.values():
            if len(items) < 2 or len(items) > 30:
                continue
            for a in range(len(items)):
                i1, o1 = items[a]
                f1 = all_fps[i1]
                for b in range(a + 1, len(items)):
                    i2, o2 = items[b]
                    f2 = all_fps[i2]
                    if f1["pmid"] == f2["pmid"]:
                        continue
                    pk = (min(f1["pmid"], f2["pmid"]), max(f1["pmid"], f2["pmid"]), f1["loc"], f2["loc"], mode)
                    if pk in seen_pairs:
                        continue
                    v1 = np.asarray(f1["vals"][o1 : o1 + 5], dtype=np.float64)
                    v2 = np.asarray(f2["vals"][o2 : o2 + 5], dtype=np.float64)
                    if mode == "cross_paper_exact":
                        if float(np.max(np.abs(v1 - v2))) > 1e-5:
                            continue
                        off = 0.0
                    else:
                        if float(np.max(np.abs(np.diff(v1) - np.diff(v2)))) > 1e-4:
                            continue
                        off = float(np.median(v2 - v1))
                        if abs(off) <= 1e-4:
                            continue
                    seen_pairs.add(pk)
                    hits.append(
                        {
                            "mode": mode,
                            "same_pi": f1["pi_id"] == f2["pi_id"],
                            "pi_a": f1["pi_id"],
                            "pmid_a": f1["pmid"],
                            "loc_a": f1["loc"],
                            "hdr_a": f1["hdr"],
                            "pi_b": f2["pi_id"],
                            "pmid_b": f2["pmid"],
                            "loc_b": f2["loc"],
                            "hdr_b": f2["hdr"],
                            "offset": round(off, 6),
                            "vals_a": [round(float(x), 6) for x in v1],
                            "vals_b": [round(float(x), 6) for x in v2],
                        }
                    )
    return hits


def main() -> None:
    t0 = time.time()
    man = json.loads(HARVEST_JSON.read_text(encoding="utf-8"))
    papers = [p for p in man["papers"] if p.get("xlsx_files") or p.get("xml_path")]
    print(f"=== C109 Phase 3 Audit: {len(papers)} OA papers ({man['papers_with_xlsx']} w/ Excel, {man['papers_with_xml']} w/ XML) ===")

    results: List[Dict[str, Any]] = []
    all_fps: List[Dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=24) as ex:
        futs = [ex.submit(audit_one_paper, p) for p in papers]
        done = 0
        for fut in as_completed(futs):
            done += 1
            r = fut.result()
            all_fps.extend(r.pop("cross_paper_fps", []))
            results.append(r)
            if done % 20 == 0 or done == len(papers):
                print(f"  audited {done}/{len(papers)} papers (last: {r['pi_id']} PMID={r['pmid']} wb={r['workbooks_parsed']} {r['elapsed_sec']}s)...")

    results.sort(key=lambda x: (x["pi_id"], -(x["pub_year"] or 0), x["pmid"]))

    print(f"Running cross-paper numerical block deduplication across {len(all_fps)} fingerprints...")
    xp_hits = detect_cross_paper_duplicates(all_fps)
    print(f"  Cross-paper hits found: {len(xp_hits)}")

    # Print candidate alerts summary for immediate manual triage
    n_wb_parsed = sum(r["workbooks_parsed"] for r in results)
    n_excel_papers = sum(1 for r in results if r["workbooks_parsed"] > 0)
    n_xml_scanned = sum(1 for r in results if r["statcheck"] is not None)
    n_stat_tests = sum((r["statcheck"] or {}).get("parsed_total", 0) for r in results)
    stat_incons = []
    for r in results:
        for inc in ((r["statcheck"] or {}).get("inconsistencies") or []):
            stat_incons.append({"pi_id": r["pi_id"], "pmid": r["pmid"], "pmcid": r["pmcid"], "doi": r["doi"], "journal": r["journal"], "pub_year": r["pub_year"], **inc})

    print(f"\n=== PHASE 3 SUMMARY ({round(time.time()-t0, 1)}s) ===")
    print(f"  Excel papers parsed: {n_excel_papers} ({n_wb_parsed} workbooks)")
    print(f"  XML papers scanned:  {n_xml_scanned} ({n_stat_tests} statistical tests parsed, {len(stat_incons)} raw inconsistencies)")
    print(f"  Cross-paper hits:    {len(xp_hits)}")

    print("\n--- CANDIDATE EXCEL ALERTS (FOR MANUAL VERIFICATION) ---")
    for r in results:
        if r["n_core_alerts"] or r["n_ext_alerts"]:
            ext = r["ext_findings"] or {}
            cats = []
            if r["n_core_alerts"]:
                c_types = Counter(f.get("anomaly_category") or f.get("category") or f.get("type") for f in r["core_findings"])
                cats.append(f"CORE:{dict(c_types)}")
            for k in ("rng_formula_hits", "offset_formula_hits", "scale_affine_formula_hits", "ai_comment_hits", "tail_lock_hits", "midpoint_hits", "sym_trip_hits", "seq6_hits", "kbd_dec_hits", "horizontal_hits", "constant_ratio_hits", "copy_jitter_hits"):
                if ext.get(k):
                    cats.append(f"{k}={len(ext[k])}")
            print(f"  {r['pi_id']} | PMID={r['pmid']} | {r['pub_year']} {r['journal'][:35]} | wb={r['workbooks_parsed']} | {' ; '.join(cats)}")

    print("\n--- CANDIDATE STATCHECK INCONSISTENCIES (DECISION FLIPS / GROSS) ---")
    for inc in stat_incons:
        if inc.get("decision_error") or inc.get("tier") in ("L1", "L2"):
            print(f"  {inc['pi_id']} | PMID={inc['pmid']} | {inc['journal'][:30]} | dec_err={inc.get('decision_error')} | tier={inc.get('tier')} | {inc.get('raw_match')} -> p_calc={inc.get('computed_p')}")

    out_obj = {
        "generated_at_utc": dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_sec": round(time.time() - t0, 2),
        "excel_papers_parsed": n_excel_papers,
        "workbooks_parsed": n_wb_parsed,
        "xml_papers_scanned": n_xml_scanned,
        "statcheck_tests_parsed": n_stat_tests,
        "statcheck_raw_inconsistencies": len(stat_incons),
        "cross_paper_hits": xp_hits,
        "paper_results": results,
    }
    out_path = BASE / "c109_phase3_audit_raw.json"
    out_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved -> {out_path}")


if __name__ == "__main__":
    main()
