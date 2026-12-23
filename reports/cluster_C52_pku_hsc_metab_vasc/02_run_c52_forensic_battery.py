#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cluster C52 Phase 2: Full Upgraded Forensic Battery on R2 (Zero-Timeout, Multi-Core)
Covers:
  1. Excel v1.1 Vertical + Horizontal Exact Block Duplication (within & cross-sheet)
  2. Constant-Offset Shift (B-A=c) & Decimal-Tail-Preserving Hand-Edit Detector
  3. Zero-Formula Constant-Ratio (B=k*A) & 1D Affine Collinearity (y=ax+b, |r|>=0.999995)
  4. F5_SEQ6 Keyboard-Mashing (with k/81 & k/162 rational lattice FP guard) + .12/.23 Keyboard Decimals
  5. F6_SYM_TRIPLICATE_OFFSET Hardcoded Symmetric Midpoints [M-d, M, M+d]
  6. Clinical Patient Cohort Multi-Feature Row Duplication
  7. OOXML Raw Forensics: Formula counts, Chinese/author comments, hidden sheets, RAND(), hardcoded formula-col overrides
  8. Intra-Lab Cross-Paper 4-Gram Exact High-Precision Float Fingerprinting
  9. OA XML Biomedical Statcheck (exact scipy.stats p-value decision flips)
  10. Live GEO/SRA/BioProject/MetaboLights/PRIDE Compliance Audit (>12m post-pub lockouts)
"""

import concurrent.futures
import json
import math
import os
import re
import signal
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

try:
    import xlrd
except Exception:
    xlrd = None

ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C52_pku_hsc_metab_vasc")
MANIFEST_JSON = ROOT / "harvest_manifest.json"
OUT_JSON = ROOT / "forensic_battery_results.json"

PER_WORKBOOK_TIMEOUT = 45  # seconds, OS-level SIGALRM zero-timeout guarantee
MAX_ROWS_PER_SHEET = 4000
MAX_COLS_PER_SHEET = 120


class WorkbookTimeout(Exception):
    pass


def _alarm_handler(signum, frame):
    raise WorkbookTimeout("SIGALRM_45S")

SEQ6_PATS = [
    "012345", "123456", "234567", "345678", "456789",
    "987654", "876543", "765432", "654321", "543210",
]
KB_DEC2_SET = {"12", "23", "34", "45", "56", "67", "78", "89", "98", "87", "76", "65", "54", "43", "32", "21"}


def is_float_num(v):
    if isinstance(v, bool) or v is None:
        return False
    if isinstance(v, (int, float)):
        return math.isfinite(float(v))
    return False


def decimal_places(x: float) -> int:
    s = f"{x:.10f}".rstrip("0").rstrip(".")
    if "." not in s:
        return 0
    return len(s.split(".")[1])


def is_rational_lattice_81_162(x: float) -> bool:
    """Guard against benign integer/81 or integer/162 rational fractions producing 012345679/987654321."""
    for denom in (81, 162, 27, 99, 999, 7, 13, 37, 111):
        if abs(x * denom - round(x * denom)) < 1e-5:
            return True
    return False


def is_monotonic_regular_grid(vals):
    """Filter out benign x-axes, time bins, wavelength grids, cryo-EM FSC/resolution grids, standard curves."""
    n = len(vals)
    if n < 4:
        return True
    diffs = [vals[i + 1] - vals[i] for i in range(n - 1)]
    if all(abs(d) < 1e-12 for d in diffs):
        return True
    # Uniform arithmetic progression (x-axis / time / resolution bin)
    d0 = diffs[0]
    if abs(d0) > 1e-12 and all(abs(d - d0) <= max(1e-6, 1e-4 * abs(d0)) for d in diffs):
        return True
    # Strictly geometric progression (serial dilution / log standard curve)
    if all(v > 0 for v in vals):
        ratios = [vals[i + 1] / vals[i] for i in range(n - 1)]
        r0 = ratios[0]
        if abs(r0 - 1.0) > 1e-6 and all(abs(r - r0) <= 1e-4 * abs(r0) for r in ratios):
            return True
    return False


def col_letter_to_idx(letters: str) -> int:
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n


def col_letter(idx_1based: int) -> str:
    res = ""
    n = idx_1based
    while n > 0:
        n, rem = divmod(n - 1, 26)
        res = chr(65 + rem) + res
    return res


CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")


def parse_ooxml_single_pass(fpath: Path):
    """Ultra-fast direct OOXML single-pass parser: extracts BOTH raw XML metadata AND numeric/header matrices
    at C-extension speed (< 20 MB RAM, stops cleanly at row > MAX_ROWS_PER_SHEET)."""
    meta = {
        "total_formulas": 0,
        "formula_sheets": {},
        "formula_coords_by_sheet_idx": {},
        "rand_formulas": [],
        "hidden_sheets": [],
        "comments": [],
        "formula_col_overrides": [],
    }
    sheets_out = []
    with zipfile.ZipFile(fpath, "r") as zf:
        names = set(zf.namelist())
        # 1. Resolve exact sheet name -> worksheet xml path via workbook.xml + workbook.xml.rels
        rid_to_target = {}
        if "xl/_rels/workbook.xml.rels" in names:
            try:
                rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                for rel in rroot.iter():
                    if rel.tag.endswith("Relationship"):
                        rid = rel.attrib.get("Id", "")
                        tgt = rel.attrib.get("Target", "").lstrip("/")
                        if tgt and not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        rid_to_target[rid] = tgt
            except Exception:
                pass

        sheet_entries = []  # list of (sheet_name, ws_xml_path)
        if "xl/workbook.xml" in names:
            try:
                wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                for sh in wb_root.iter():
                    if sh.tag.endswith("sheet"):
                        nm = sh.attrib.get("name", "")
                        st = sh.attrib.get("state", "visible")
                        if st and st.lower() != "visible":
                            meta["hidden_sheets"].append({"sheet": nm, "state": st})
                        rid = ""
                        for k, v in sh.attrib.items():
                            if k.endswith("}id") or k == "r:id":
                                rid = v
                                break
                        tgt = rid_to_target.get(rid, "")
                        if tgt in names:
                            sheet_entries.append((nm, tgt))
            except Exception:
                pass

        if not sheet_entries:
            ws_files = sorted(
                [nm for nm in names if re.match(r"xl/worksheets/sheet\d+\.xml$", nm, re.I)],
                key=lambda s: int(re.search(r"sheet(\d+)\.xml", s, re.I).group(1)),
            )
            sheet_entries = [(wsf, wsf) for wsf in ws_files]

        # 2. Comments / Threaded Comments
        for nm in names:
            if re.match(r"xl/(?:comments\d*|threadedComments/threadedComment\d*)\.xml$", nm, re.I):
                try:
                    croot = ET.fromstring(zf.read(nm))
                    for el in croot.iter():
                        if el.tag.endswith("comment") or el.tag.endswith("threadedComment"):
                            ref = el.attrib.get("ref", "")
                            txt = " ".join("".join(el.itertext()).split()).strip()
                            if txt:
                                has_zh = bool(re.search(r"[\u4e00-\u9fff]", txt))
                                meta["comments"].append({"file": nm, "ref": ref, "has_zh": has_zh, "text": txt[:260]})
                except Exception:
                    pass

        # 3. Load sharedStrings cleanly (cap at 500k strings or 40 MB uncompressed XML)
        shared_strings = []
        if "xl/sharedStrings.xml" in names:
            ss_info = zf.getinfo("xl/sharedStrings.xml")
            if ss_info.file_size <= 40 * 1024 * 1024:
                try:
                    with zf.open("xl/sharedStrings.xml") as ss_stream:
                        for event, elem in ET.iterparse(ss_stream, events=("end",)):
                            if elem.tag.endswith("}si") or elem.tag == "si":
                                shared_strings.append("".join(elem.itertext()).strip()[:80])
                                elem.clear()
                                if len(shared_strings) >= 400000:
                                    break
                except Exception:
                    pass

        # 4. Single-pass stream parse each worksheet (up to 80 sheets, stop immediately at row > MAX_ROWS_PER_SHEET!)
        for s_name, wsf in sheet_entries[:80]:
            f_refs = set()
            col_formulas = defaultdict(list)
            col_hardcoded = defaultdict(list)
            num_cells = {}
            str_cells = {}
            max_r, max_c = 0, 0
            cur_row = 0
            cur_col = 0
            try:
                with zf.open(wsf) as ws_stream:
                    for event, elem in ET.iterparse(ws_stream, events=("start", "end")):
                        tag = elem.tag
                        if event == "start":
                            if tag.endswith("}row") or tag == "row":
                                r_attr = elem.attrib.get("r")
                                cur_row = int(r_attr) if r_attr else (cur_row + 1)
                                cur_col = 0
                                if cur_row > MAX_ROWS_PER_SHEET:
                                    break
                        else:  # end
                            if tag.endswith("}c") or tag == "c":
                                ref = elem.attrib.get("r", "")
                                if ref:
                                    mref = CELL_REF_RE.match(ref)
                                    if mref:
                                        col_l = mref.group(1)
                                        c_idx = col_letter_to_idx(col_l)
                                        r_idx = int(mref.group(2))
                                    else:
                                        cur_col += 1
                                        c_idx = cur_col
                                        r_idx = cur_row
                                        col_l = col_letter(c_idx)
                                        ref = f"{col_l}{r_idx}"
                                else:
                                    cur_col += 1
                                    c_idx = cur_col
                                    r_idx = cur_row
                                    col_l = col_letter(c_idx)
                                    ref = f"{col_l}{r_idx}"

                                if r_idx <= MAX_ROWS_PER_SHEET and c_idx <= MAX_COLS_PER_SHEET:
                                    ctype = elem.attrib.get("t", "")
                                    f_el = None
                                    v_el = None
                                    is_el = None
                                    for ch in elem:
                                        ctag = ch.tag
                                        if ctag.endswith("}f") or ctag == "f":
                                            f_el = ch
                                        elif ctag.endswith("}v") or ctag == "v":
                                            v_el = ch
                                        elif ctag.endswith("}is") or ctag == "is":
                                            is_el = ch

                                    if f_el is not None:
                                        f_refs.add(ref)
                                        ft = (f_el.text or "").strip()
                                        if ft and re.search(r"\bRAND(?:BETWEEN)?\s*\(", ft, re.I):
                                            meta["rand_formulas"].append({"sheet": s_name, "ref": ref, "formula": ft[:100]})
                                        col_formulas[col_l].append((r_idx, ft))
                                        # Still store cached numeric value for completeness if needed (filtered out of zf_cells anyway)
                                        if v_el is not None and v_el.text and ctype not in ("s", "str", "b", "e", "inlineStr"):
                                            try:
                                                fv = float(v_el.text)
                                                if math.isfinite(fv):
                                                    num_cells[(r_idx, c_idx)] = fv
                                                    if r_idx > max_r:
                                                        max_r = r_idx
                                                    if c_idx > max_c:
                                                        max_c = c_idx
                                            except Exception:
                                                pass
                                    elif ctype in ("", "n"):
                                        if v_el is not None and v_el.text:
                                            try:
                                                fv = float(v_el.text)
                                                if math.isfinite(fv):
                                                    num_cells[(r_idx, c_idx)] = fv
                                                    col_hardcoded[col_l].append((r_idx, v_el.text))
                                                    if r_idx > max_r:
                                                        max_r = r_idx
                                                    if c_idx > max_c:
                                                        max_c = c_idx
                                            except Exception:
                                                pass
                                    elif (r_idx <= 5 or c_idx <= 3):
                                        if ctype == "s" and v_el is not None and v_el.text:
                                            try:
                                                sidx = int(v_el.text)
                                                if 0 <= sidx < len(shared_strings) and shared_strings[sidx]:
                                                    str_cells[(r_idx, c_idx)] = shared_strings[sidx]
                                            except Exception:
                                                pass
                                        elif ctype == "inlineStr" and is_el is not None:
                                            stxt = "".join(is_el.itertext()).strip()[:80]
                                            if stxt:
                                                str_cells[(r_idx, c_idx)] = stxt
                                        elif ctype == "str" and v_el is not None and v_el.text:
                                            stxt = v_el.text.strip()[:80]
                                            if stxt:
                                                str_cells[(r_idx, c_idx)] = stxt
                                elem.clear()
                            elif tag.endswith("}row") or tag == "row":
                                elem.clear()
            except WorkbookTimeout:
                raise
            except Exception:
                pass

            meta["formula_sheets"][s_name] = len(f_refs)
            meta["total_formulas"] += len(f_refs)
            meta["formula_coords_by_sheet_idx"][s_name] = f_refs

            for col_l, flist in col_formulas.items():
                if len(flist) < 12:
                    continue
                f_rows = sorted(r for r, _ in flist)
                r_min, r_max = f_rows[0], f_rows[-1]
                hc_inside = [(r, v) for r, v in col_hardcoded.get(col_l, []) if r_min < r < r_max]
                if 1 <= len(hc_inside) <= 2:
                    meta["formula_col_overrides"].append({
                        "sheet": s_name, "col": col_l, "n_formula_rows": len(flist),
                        "overrides": hc_inside[:4],
                    })

            if num_cells:
                sheets_out.append((s_name, max_r, max_c, num_cells, str_cells))
    return meta, sheets_out


def load_xls_matrices(fpath: Path):
    """Fallback loader for legacy binary .xls workbooks via xlrd."""
    meta = {
        "total_formulas": 0, "formula_sheets": {}, "formula_coords_by_sheet_idx": {},
        "rand_formulas": [], "hidden_sheets": [], "comments": [], "formula_col_overrides": [],
    }
    sheets_out = []
    if xlrd is None:
        return meta, sheets_out
    wb = xlrd.open_workbook(str(fpath), on_demand=True)
    try:
        for sname in wb.sheet_names()[:80]:
            sh = wb.sheet_by_name(sname)
            num_cells = {}
            str_cells = {}
            nr = min(sh.nrows, MAX_ROWS_PER_SHEET)
            nc = min(sh.ncols, MAX_COLS_PER_SHEET)
            max_r, max_c = 0, 0
            for r in range(nr):
                for c in range(nc):
                    ct = sh.cell_type(r, c)
                    cv = sh.cell_value(r, c)
                    if ct == xlrd.XL_CELL_NUMBER and is_float_num(cv):
                        num_cells[(r + 1, c + 1)] = float(cv)
                        if r + 1 > max_r:
                            max_r = r + 1
                        if c + 1 > max_c:
                            max_c = c + 1
                    elif ct == xlrd.XL_CELL_TEXT and cv.strip() and (r < 5 or c < 3):
                        str_cells[(r + 1, c + 1)] = cv.strip()[:80]
            if num_cells:
                sheets_out.append((sname, max_r, max_c, num_cells, str_cells))
            wb.unload_sheet(sname)
    finally:
        wb.release_resources()
    return meta, sheets_out


def audit_single_workbook(task):
    """Run all 7 Excel forensic detectors on one workbook; returns structured findings + 4-gram fingerprints."""
    lab_id, pmid, doi, pmcid, pub_year, journal, fpath_str = task
    fpath = Path(fpath_str)
    out = {
        "lab_id": lab_id, "pmid": pmid, "doi": doi, "pmcid": pmcid,
        "pub_year": pub_year, "journal": journal, "filename": fpath.name,
        "size_bytes": fpath.stat().st_size if fpath.exists() else 0,
        "error": "",
        "sheets_count": 0,
        "numeric_cells": 0,
        "total_formulas": 0,
        "hidden_sheets": [],
        "comments": [],
        "rand_formulas": [],
        "formula_col_overrides": [],
        "exact_dups": [],
        "near_exact_dups": [],
        "offset_or_taillock": [],
        "affine_collinear": [],
        "seq6_keyboard": [],
        "sym_triplicates": [],
        "patient_row_dups": [],
        "fourgrams": [],  # list of (hash_tuple, sheet, coord) capped at 400 per workbook
    }
    try:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.alarm(PER_WORKBOOK_TIMEOUT)
        suf = fpath.suffix.lower()
        if suf in (".xlsx", ".xlsm"):
            raw_meta, sheets = parse_ooxml_single_pass(fpath)
        elif suf == ".xls":
            raw_meta, sheets = load_xls_matrices(fpath)
        else:
            raw_meta = {
                "total_formulas": 0, "formula_sheets": {}, "formula_coords_by_sheet_idx": {},
                "rand_formulas": [], "hidden_sheets": [], "comments": [], "formula_col_overrides": [],
            }
            sheets = []
        out["total_formulas"] = raw_meta["total_formulas"]
        out["hidden_sheets"] = raw_meta["hidden_sheets"][:10]
        out["comments"] = [c for c in raw_meta["comments"] if c["has_zh"] or len(c["text"]) > 8][:15]
        out["rand_formulas"] = raw_meta["rand_formulas"][:10]
        out["formula_col_overrides"] = raw_meta["formula_col_overrides"][:10]
        f_coords_map = raw_meta["formula_coords_by_sheet_idx"]
        out["sheets_count"] = len(sheets)

        # Collect zero-formula column & row vectors for cross-sheet & within-sheet comparisons
        # Vector item: (sheet, orient, label_coord, hdr, vals_list, rows_or_cols_list)
        all_vectors = []
        fg_set = set()

        for sname, max_r, max_c, num_cells, str_cells in sheets:
            out["numeric_cells"] += len(num_cells)
            f_coords = f_coords_map.get(sname, set())

            # Filter out formula cells cleanly
            zf_cells = {}
            for (r, c), v in num_cells.items():
                ref = f"{col_letter(c)}{r}"
                if ref not in f_coords:
                    zf_cells[(r, c)] = v

            # --- DETECTOR 4A: F5_SEQ6 Keyboard-Mashing + .12/.23 Keyboard Decimals ---
            seq6_hits = []
            kb2_hits = 0
            dec2_total = 0
            for (r, c), v in zf_cells.items():
                if v == int(v):
                    continue
                dp = decimal_places(v)
                if dp == 2:
                    dec2_total += 1
                    frac2 = f"{abs(v):.2f}".split(".")[1]
                    if frac2 in KB_DEC2_SET:
                        kb2_hits += 1
                if dp >= 6 and not is_rational_lattice_81_162(v):
                    digits = re.sub(r"[^0-9]", "", f"{abs(v):.12f}".rstrip("0"))
                    for pat in SEQ6_PATS:
                        if pat in digits:
                            seq6_hits.append({"ref": f"{col_letter(c)}{r}", "val": v, "pat": pat})
                            break
            if len(seq6_hits) >= 2:
                out["seq6_keyboard"].append({
                    "sheet": sname, "kind": "SEQ6_KEYBOARD_RUN", "count": len(seq6_hits),
                    "samples": seq6_hits[:8],
                })
            if dec2_total >= 25 and kb2_hits >= 12:
                # Expected rate of 16 pairs out of 100 is 0.16
                p_kb = float(stats.binomtest(kb2_hits, dec2_total, 0.16, alternative="greater").pvalue)
                if p_kb < 1e-6:
                    out["seq6_keyboard"].append({
                        "sheet": sname, "kind": "KB_ASCENDING_DEC2", "hits": kb2_hits,
                        "total_dec2": dec2_total, "binom_p": float(f"{p_kb:.2e}"),
                    })

            # --- DETECTOR 5: F6_SYM_TRIPLICATE_OFFSET [M-d, M, M+d] ---
            # Check both row-wise contiguous triplicates and col-wise contiguous triplicates
            sym_groups = []
            # Group by row
            by_row = defaultdict(list)
            by_col = defaultdict(list)
            for (r, c), v in zf_cells.items():
                by_row[r].append((c, v))
                by_col[c].append((r, v))
            for r, cv_list in by_row.items():
                if len(cv_list) < 3 or len(cv_list) > 36:
                    continue
                cv_list.sort()
                # Check non-overlapping blocks of 3 contiguous columns
                i = 0
                while i + 2 < len(cv_list):
                    c1, v1 = cv_list[i]
                    c2, v2 = cv_list[i + 1]
                    c3, v3 = cv_list[i + 2]
                    if c2 == c1 + 1 and c3 == c2 + 1:
                        sv = sorted([v1, v2, v3])
                        d1, d2 = sv[1] - sv[0], sv[2] - sv[1]
                        if d1 > 1e-3 and abs(d1 - d2) < 1e-7 and any(decimal_places(x) >= 2 for x in sv):
                            sym_groups.append({"ref": f"{col_letter(c1)}{r}:{col_letter(c3)}{r}", "vals": [v1, v2, v3], "delta": round(d1, 6)})
                            i += 3
                            continue
                    i += 1
            if len(sym_groups) >= 4:
                out["sym_triplicates"].append({
                    "sheet": sname, "count": len(sym_groups), "samples": sym_groups[:8],
                })

            # --- DETECTOR 6: Clinical Patient Cohort Multi-Feature Row Duplication ---
            if max_c >= 6 and len(by_row) >= 10:
                row_sig_map = defaultdict(list)
                for r, cv_list in by_row.items():
                    if len(cv_list) < 6:
                        continue
                    cv_list.sort()
                    non_int = sum(1 for _, v in cv_list if v != int(v))
                    if non_int < 3:
                        continue
                    sig = tuple((c, round(v, 5)) for c, v in cv_list[:20])
                    row_sig_map[sig].append(r)
                dup_row_pairs = [(rs, len(sig)) for sig, rs in row_sig_map.items() if len(rs) >= 2]
                if dup_row_pairs:
                    out["patient_row_dups"].append({
                        "sheet": sname,
                        "dup_groups": len(dup_row_pairs),
                        "samples": [{"rows": rs[:6], "n_matching_cols": nc} for rs, nc in dup_row_pairs[:6]],
                    })

            # --- Extract Column & Row Numeric Vectors (for Exact Dup, Offset/TailLock, 1D Affine, Cross-Paper 4-grams) ---
            sheet_col_vecs = []
            for c, rv_list in by_col.items():
                if len(rv_list) < 5 or len(rv_list) > 500:
                    continue
                rv_list.sort()
                # Split into contiguous blocks (gap <= 2 rows)
                blocks = []
                cur = [rv_list[0]]
                for item in rv_list[1:]:
                    if item[0] - cur[-1][0] <= 2:
                        cur.append(item)
                    else:
                        if len(cur) >= 5:
                            blocks.append(cur)
                        cur = [item]
                if len(cur) >= 5:
                    blocks.append(cur)
                for blk in blocks:
                    vals = [v for _, v in blk]
                    if len(set(round(v, 6) for v in vals)) < 4:
                        continue
                    if is_monotonic_regular_grid(vals):
                        continue
                    non_int = sum(1 for v in vals if v != int(v))
                    if non_int < 4:
                        continue
                    hdr = str_cells.get((1, c), "") or str_cells.get((2, c), "") or str_cells.get((blk[0][0] - 1, c), "")
                    coord = f"{col_letter(c)}{blk[0][0]}:{col_letter(c)}{blk[-1][0]}"
                    vec = (sname, "COL", coord, hdr, vals, [r for r, _ in blk])
                    sheet_col_vecs.append(vec)
                    all_vectors.append(vec)
                    # Harvest high-precision 4-grams for cross-paper matching
                    if len(fg_set) < 300:
                        hp = [round(v, 6) for v in vals if decimal_places(v) >= 4]
                        for k in range(0, min(len(hp) - 3, 12)):
                            t4 = tuple(hp[k:k + 4])
                            if len(set(t4)) == 4 and t4 not in fg_set:
                                fg_set.add(t4)
                                out["fourgrams"].append([list(t4), sname, coord])

            # Horizontal Row Vectors (cap to avoid huge omics tables: only check rows with 5..40 cols)
            sheet_row_vecs = []
            if len(by_row) <= 250:
                for r, cv_list in by_row.items():
                    if len(cv_list) < 5 or len(cv_list) > 40:
                        continue
                    cv_list.sort()
                    vals = [v for _, v in cv_list]
                    if len(set(round(v, 6) for v in vals)) < 4 or is_monotonic_regular_grid(vals):
                        continue
                    non_int = sum(1 for v in vals if v != int(v))
                    if non_int < 4:
                        continue
                    hdr = str_cells.get((r, 1), "") or str_cells.get((r, 2), "")
                    coord = f"{col_letter(cv_list[0][0])}{r}:{col_letter(cv_list[-1][0])}{r}"
                    sheet_row_vecs.append((sname, "ROW", coord, hdr, vals, [c for c, _ in cv_list]))

            # Pairwise within-sheet checks on BOTH column vectors and row vectors (cap pairs to keep ultra-fast!)
            for vec_group in (sheet_col_vecs[:60], sheet_row_vecs[:60]):
                nv = len(vec_group)
                for i in range(nv):
                    s1, o1, c1, h1, v1, idx1 = vec_group[i]
                    for j in range(i + 1, nv):
                        s2, o2, c2, h2, v2, idx2 = vec_group[j]
                        L = min(len(v1), len(v2))
                        if L < 5:
                            continue
                        # Align either by exact same length or prefix
                        if len(v1) != len(v2):
                            continue
                        a = np.array(v1, dtype=float)
                        b = np.array(v2, dtype=float)
                        # 1. Exact duplicate
                        diffs = b - a
                        max_abs_diff = float(np.max(np.abs(diffs)))
                        if max_abs_diff < 1e-7:
                            out["exact_dups"].append({
                                "scope": "within_sheet", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1,
                                "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "sample_a": v1[:5],
                            })
                            continue
                        # 1B. Near-exact duplicate (surgical 1-2 cell edit on >=5 rows, >=80% exact float match, >=4 high-prec matches)
                        exact_eq_idx = [k for k in range(L) if abs(diffs[k]) < 1e-7]
                        n_eq = len(exact_eq_idx)
                        if L >= 5 and 1 <= (L - n_eq) <= 2 and n_eq >= max(4, int(0.78 * L)):
                            hp_eq = sum(1 for k in exact_eq_idx if decimal_places(v1[k]) >= 3 and v1[k] != 0)
                            if hp_eq >= 4:
                                out["near_exact_dups"].append({
                                    "scope": "within_sheet", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1,
                                    "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "n_identical": n_eq,
                                    "n_edited": L - n_eq, "sample_a": v1[:5], "sample_b": v2[:5],
                                })
                                continue
                        # 2. Constant-offset shift (B - A == const != 0)
                        med_d = float(np.median(diffs))
                        if abs(med_d) > 1e-5 and float(np.max(np.abs(diffs - med_d))) < 1e-6:
                            hp_cnt = sum(1 for x in v1 if decimal_places(x) >= 3)
                            if hp_cnt >= 4:
                                out["offset_or_taillock"].append({
                                    "kind": "CONSTANT_OFFSET", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1,
                                    "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "offset": round(med_d, 6),
                                    "sample_a": v1[:4], "sample_b": v2[:4],
                                })
                                continue
                        # 3. Decimal-tail-preserving integer / 0.1-multiple manual edits (on >=3-dec floats)
                        tail_matches = 0
                        tenth_matches = 0
                        hp_pairs = 0
                        for x, y in zip(v1, v2):
                            if decimal_places(x) >= 3 and decimal_places(y) >= 3:
                                hp_pairs += 1
                                dxy = y - x
                                if abs(dxy) > 1e-5:
                                    if abs(dxy - round(dxy)) < 1e-5:
                                        tail_matches += 1
                                    elif decimal_places(x) >= 4 and abs(dxy * 10 - round(dxy * 10)) < 1e-5:
                                        tenth_matches += 1
                        if hp_pairs >= 5 and (tail_matches >= 5 or (tail_matches + tenth_matches) >= 6):
                            if (tail_matches + tenth_matches) >= 0.7 * hp_pairs:
                                out["offset_or_taillock"].append({
                                    "kind": "DECIMAL_TAIL_LOCK_EDIT", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1,
                                    "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L,
                                    "int_tail_matches": tail_matches, "tenth_tail_matches": tenth_matches,
                                    "sample_a": v1[:4], "sample_b": v2[:4],
                                })
                                continue
                        # 4. Zero-Formula Constant-Ratio (B=k*A) & 1D Affine Collinearity (y = ax + b, |r| >= 0.999995)
                        if L >= 5 and np.std(a) > 1e-9 and np.std(b) > 1e-9:
                            r_val = float(np.corrcoef(a, b)[0, 1])
                            if abs(r_val) >= 0.999995:
                                slope, intercept = np.polyfit(a, b, 1)
                                pred = slope * a + intercept
                                max_res = float(np.max(np.abs(b - pred)))
                                if max_res < 1e-4 * float(np.std(b)) and abs(slope) > 1e-5 and abs(slope - 1.0) > 1e-4:
                                    hp_cnt = sum(1 for x in v1 if decimal_places(x) >= 2)
                                    if hp_cnt >= 4:
                                        kind = "CONSTANT_RATIO_B_EQ_kA" if abs(intercept) < 1e-5 * float(np.std(b)) else "AFFINE_1D_COLLINEAR"
                                        out["affine_collinear"].append({
                                            "kind": kind, "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1,
                                            "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L,
                                            "r": round(r_val, 8), "slope": round(float(slope), 7),
                                            "intercept": round(float(intercept), 6), "max_err": float(f"{max_res:.2e}"),
                                            "sample_a": v1[:4], "sample_b": v2[:4],
                                        })

        # Cross-sheet exact & constant-offset check across all column vectors (fast hash-indexed!)
        by_exact_hash = defaultdict(list)
        by_diff_hash = defaultdict(list)
        for vec in all_vectors[:300]:
            s1, o1, c1, h1, v1, _ = vec
            if len(v1) < 6:
                continue
            sig_ex = tuple(round(x, 5) for x in v1[:10])
            by_exact_hash[sig_ex].append(vec)
            # Offset-invariant signature: consecutive differences!
            if sum(1 for x in v1[:8] if decimal_places(x) >= 3) >= 4:
                sig_df = tuple(round(v1[k + 1] - v1[k], 5) for k in range(min(len(v1) - 1, 7)))
                by_diff_hash[sig_df].append(vec)

        for sig, vlist in by_exact_hash.items():
            if len(vlist) < 2:
                continue
            sheets_seen = {v[0] for v in vlist}
            if len(sheets_seen) >= 2:
                v0, v1 = vlist[0], next(x for x in vlist[1:] if x[0] != vlist[0][0])
                out["exact_dups"].append({
                    "scope": "cross_sheet", "orient": "COL", "sheet_a": v0[0], "coord_a": v0[2], "hdr_a": v0[3],
                    "sheet_b": v1[0], "coord_b": v1[2], "hdr_b": v1[3], "n": min(len(v0[4]), len(v1[4])),
                    "sample_a": v0[4][:5],
                })
        for sig, vlist in by_diff_hash.items():
            if len(vlist) < 2:
                continue
            v0 = vlist[0]
            for vx in vlist[1:]:
                if vx[0] == v0[0]:
                    continue
                off = vx[4][0] - v0[4][0]
                if abs(off) > 1e-5:
                    out["offset_or_taillock"].append({
                        "kind": "CROSS_SHEET_CONSTANT_OFFSET", "orient": "COL",
                        "sheet_a": v0[0], "coord_a": v0[2], "hdr_a": v0[3],
                        "sheet_b": vx[0], "coord_b": vx[2], "hdr_b": vx[3],
                        "n": min(len(v0[4]), len(vx[4])), "offset": round(off, 6),
                        "sample_a": v0[4][:4], "sample_b": vx[4][:4],
                    })
                    break

        # Cap per-workbook hit lists so JSON stays compact
        for k in ("exact_dups", "near_exact_dups", "offset_or_taillock", "affine_collinear", "seq6_keyboard", "sym_triplicates", "patient_row_dups"):
            out[k] = out[k][:15]
    except WorkbookTimeout:
        out["error"] = "TIMEOUT_45S"
    except Exception as e:
        out["error"] = f"{type(e).__name__}:{str(e)[:120]}"
    finally:
        signal.alarm(0)
    return out


# ---------------------------------------------------------------------------
# Detector H: OA XML Biomedical Statcheck
# ---------------------------------------------------------------------------
T_STAT_RE = re.compile(r"\bt\s*(?:\(\s*(\d+(?:\.\d+)?)\s*\)|(\d+(?:\.\d+)?))\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+(?:[eE][\-+]?\d+)?|10\s*[\-−]\s*\d+)")
F_STAT_RE = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+(?:[eE][\-+]?\d+)?|10\s*[\-−]\s*\d+)")


def parse_rep_p(s):
    s = s.replace("−", "-").replace(" ", "")
    if s.startswith("10-"):
        return 10.0 ** (-int(s[3:]))
    return float(s)


def run_xml_statcheck_and_omics_extract(manifest):
    stat_hits = []
    acc_map = defaultdict(list)  # accession -> list of paper metadata
    xml_scanned = 0
    total_tests = 0

    acc_re = re.compile(r"\b(GSE\d{5,7}|PRJNA\d{5,8}|PRJEB\d{4,7}|MTBLS\d{3,6}|PXD\d{6})\b")

    for m in manifest:
        xp = m.get("xml_path")
        if not xp or not os.path.exists(xp) or m.get("live_retracted"):
            continue
        xml_scanned += 1
        try:
            raw = Path(xp).read_text(encoding="utf-8", errors="ignore")
            # Strip tags cleanly preserving spaces
            txt = re.sub(r"<[^>]+>", " ", raw)
            txt = re.sub(r"\s+", " ", txt)
        except Exception:
            continue

        # Extract accessions for papers published <= 2025 (likely >12m old by late 2026)
        if m.get("pub_year") and m["pub_year"] <= 2025:
            for acc in sorted(set(acc_re.findall(txt))):
                acc_map[acc].append({
                    "lab_id": m["lab_id"], "pi_name": m.get("pi_name", m.get("group_label", m["lab_id"])), "pmid": m["pmid"],
                    "pmcid": m["pmcid"], "doi": m["doi"], "pub_year": m["pub_year"], "journal": m["journal"],
                })

        # Statcheck: t-tests
        for mt in T_STAT_RE.finditer(txt):
            df = float(mt.group(1) or mt.group(2))
            tval = abs(float(mt.group(3)))
            op = mt.group(4)
            try:
                rp = parse_rep_p(mt.group(5))
            except Exception:
                continue
            if df < 2 or df > 50000 or rp > 1.0 or rp < 0:
                continue
            total_tests += 1
            comp_p = float(2.0 * stats.t.sf(tval, df))
            # Check decision error at alpha=0.05
            rep_sig = (op in ("<", "≤") and rp <= 0.05) or (op == "=" and rp < 0.05)
            rep_ns = (op in (">", "≥") and rp >= 0.05) or (op == "=" and rp >= 0.05)
            if (rep_sig and comp_p >= 0.055) or (rep_ns and comp_p <= 0.045):
                s0 = max(0, mt.start() - 70)
                s1 = min(len(txt), mt.end() + 70)
                stat_hits.append({
                    "lab_id": m["lab_id"], "pmid": m["pmid"], "pmcid": m["pmcid"], "doi": m["doi"],
                    "pub_year": m["pub_year"], "journal": m["journal"], "stat_type": "t",
                    "reported": mt.group(0), "recomputed_p": round(comp_p, 6),
                    "decision_flip": True, "context": txt[s0:s1],
                })

        # Statcheck: F-tests
        for mf in F_STAT_RE.finditer(txt):
            df1, df2 = float(mf.group(1)), float(mf.group(2))
            fval = float(mf.group(3))
            op = mf.group(4)
            try:
                rp = parse_rep_p(mf.group(5))
            except Exception:
                continue
            if df1 < 1 or df2 < 2 or df2 > 50000 or rp > 1.0 or rp < 0:
                continue
            total_tests += 1
            comp_p = float(stats.f.sf(fval, df1, df2))
            rep_sig = (op in ("<", "≤") and rp <= 0.05) or (op == "=" and rp < 0.05)
            rep_ns = (op in (">", "≥") and rp >= 0.05) or (op == "=" and rp >= 0.05)
            if (rep_sig and comp_p >= 0.055) or (rep_ns and comp_p <= 0.045):
                s0 = max(0, mf.start() - 70)
                s1 = min(len(txt), mf.end() + 70)
                stat_hits.append({
                    "lab_id": m["lab_id"], "pmid": m["pmid"], "pmcid": m["pmcid"], "doi": m["doi"],
                    "pub_year": m["pub_year"], "journal": m["journal"], "stat_type": "F",
                    "reported": mf.group(0), "recomputed_p": round(comp_p, 6),
                    "decision_flip": True, "context": txt[s0:s1],
                })

    return xml_scanned, total_tests, stat_hits, acc_map


def check_live_omics_accessions(acc_map):
    """Probe live GEO/BioProject/MetaboLights/PRIDE status for papers published <= 2025."""
    anomalies = []
    checked = 0
    # Cap to <= 200 unique accessions to keep polite & fast
    items = sorted(acc_map.items())[:220]

    def probe_one(acc):
        ua = {"User-Agent": "ClusterC52Audit/1.0"}
        try:
            if acc.startswith("GSE"):
                url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&view=brief&form=text"
                req = urllib.request.Request(url, headers=ua)
                with urllib.request.urlopen(req, timeout=12) as resp:
                    body = resp.read(65536).decode("utf-8", errors="ignore")
                if "is currently private" in body.lower() or "scheduled to be released" in body.lower():
                    m_rel = re.search(r"released on ([A-Za-z]+ \d+, \d{4})", body)
                    return ("PRIVATE_EMBARGO", m_rel.group(1) if m_rel else "private")
                if "could not find" in body.lower() or "!series_title" not in body.lower():
                    return ("NOT_FOUND", "geo_not_found")
                return ("PUBLIC_OK", "")
            elif acc.startswith("MTBLS"):
                url = f"https://www.ebi.ac.uk:443/metabolights/ws/studies/{acc}"
                req = urllib.request.Request(url, headers=ua)
                try:
                    with urllib.request.urlopen(req, timeout=12) as resp:
                        return ("PUBLIC_OK", f"http_{resp.getcode()}")
                except urllib.error.HTTPError as e:
                    if e.code in (401, 403):
                        return ("PRIVATE_401_LOCKED", f"http_{e.code}")
                    if e.code == 404:
                        return ("NOT_FOUND_404", "http_404")
                    return ("HTTP_ERR", f"http_{e.code}")
            elif acc.startswith("PXD"):
                url = f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}"
                req = urllib.request.Request(url, headers=ua)
                try:
                    with urllib.request.urlopen(req, timeout=12) as resp:
                        return ("PUBLIC_OK", f"http_{resp.getcode()}")
                except urllib.error.HTTPError as e:
                    if e.code == 404:
                        try:
                            pxc_u = f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=XML"
                            with urllib.request.urlopen(urllib.request.Request(pxc_u, headers=ua), timeout=12) as pr:
                                ptxt = pr.read().decode("utf-8", errors="ignore")
                            if "DatasetSummary" in ptxt or "RepositorySupport" in ptxt:
                                return ("PUBLIC_OK", "proteomexchange_central")
                        except Exception:
                            pass
                        return ("NOT_FOUND_OR_PRIVATE_404", "http_404")
                    return ("HTTP_ERR", f"http_{e.code}")
            elif acc.startswith(("PRJNA", "PRJEB")):
                url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term={acc}[PRJA]&retmode=json"
                req = urllib.request.Request(url, headers=ua)
                with urllib.request.urlopen(req, timeout=12) as resp:
                    d = json.loads(resp.read().decode("utf-8", errors="ignore"))
                cnt = int(d.get("esearchresult", {}).get("count", "0"))
                return ("PUBLIC_OK", "") if cnt > 0 else ("NOT_FOUND_OR_PRIVATE", "esearch_count_0")
        except Exception as e:
            return ("PROBE_ERR", str(e)[:60])
        return ("SKIP", "")

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(probe_one, acc): (acc, papers) for acc, papers in items}
        for fut in concurrent.futures.as_completed(futs):
            acc, papers = futs[fut]
            status, detail = fut.result()
            checked += 1
            if status in ("PRIVATE_EMBARGO", "PRIVATE_401_LOCKED", "NOT_FOUND", "NOT_FOUND_404", "NOT_FOUND_OR_PRIVATE_404", "NOT_FOUND_OR_PRIVATE"):
                anomalies.append({"accession": acc, "status": status, "detail": detail, "papers": papers})
    return checked, anomalies


def main():
    t0 = time.time()
    mdata = json.load(open(MANIFEST_JSON, encoding="utf-8"))
    manifest = mdata["manifest"]

    tasks = []
    for m in manifest:
        if m.get("live_retracted"):
            continue
        for xf in m.get("xlsx_files", []):
            tasks.append((
                m["lab_id"], m["pmid"], m["doi"], m["pmcid"], m["pub_year"], m["journal"], xf["path"]
            ))

    print(f"=== PHASE 2A: EXCEL FORENSIC BATTERY ({len(tasks)} workbooks) ===", flush=True)
    wb_results = []
    timeouts = 0
    done_cnt = 0
    with concurrent.futures.ProcessPoolExecutor(max_workers=12) as ex:
        fut_map = {ex.submit(audit_single_workbook, t): t for t in tasks}
        for fut in concurrent.futures.as_completed(fut_map):
            t = fut_map[fut]
            done_cnt += 1
            try:
                res = fut.result(timeout=PER_WORKBOOK_TIMEOUT + 15)
                if str(res.get("error", "")).startswith("TIMEOUT"):
                    timeouts += 1
                wb_results.append(res)
            except concurrent.futures.TimeoutError:
                timeouts += 1
                wb_results.append({"lab_id": t[0], "pmid": t[1], "doi": t[2], "filename": Path(t[6]).name, "error": "TIMEOUT"})
            except Exception as e:
                wb_results.append({"lab_id": t[0], "pmid": t[1], "doi": t[2], "filename": Path(t[6]).name, "error": str(e)[:100]})
            if done_cnt % 50 == 0 or done_cnt == len(tasks):
                print(f"  progress: {done_cnt}/{len(tasks)} workbooks ({round(time.time()-t0, 1)}s, timeouts={timeouts})", flush=True)

    # Intra-lab cross-paper 4-gram check
    print("=== PHASE 2B: INTRA-LAB CROSS-PAPER 4-GRAM CHECK ===")
    cross_paper_hits = []
    fg_index = defaultdict(list)  # (lab_id, tuple4) -> list of (pmid, doi, filename, sheet, coord)
    for r in wb_results:
        for fg in r.get("fourgrams", []):
            t4 = tuple(fg[0])
            scope_key = "RING1_NETWORK" if r["lab_id"] != "pku_hsc_ring3_baseline" else "RING3_BASELINE"
            fg_index[(scope_key, t4)].append((r["pmid"], r["doi"], r["filename"], fg[1], fg[2], r["lab_id"]))
    seen_cp_pairs = set()
    for (lid, t4), locs in fg_index.items():
        pmids_set = {x[0] for x in locs}
        if len(pmids_set) >= 2:
            # Count shared 4-grams per paper pair
            p_list = sorted(pmids_set)
            pk = (lid, p_list[0], p_list[1])
            if pk not in seen_cp_pairs:
                seen_cp_pairs.add(pk)
                l0 = next(x for x in locs if x[0] == p_list[0])
                l1 = next(x for x in locs if x[0] == p_list[1])
                cross_paper_hits.append({
                    "lab_id": lid, "pmid_a": l0[0], "doi_a": l0[1], "loc_a": f"{l0[2]}::{l0[3]}!{l0[4]}",
                    "pmid_b": l1[0], "doi_b": l1[1], "loc_b": f"{l1[2]}::{l1[3]}!{l1[4]}",
                    "sample_4gram": list(t4),
                })

    # Strip raw fourgrams before saving JSON
    for r in wb_results:
        r.pop("fourgrams", None)

    print("=== PHASE 2C: OA XML BIOMED STATCHECK & LIVE OMICS COMPLIANCE ===")
    xml_scanned, total_tests, stat_hits, acc_map = run_xml_statcheck_and_omics_extract(manifest)
    acc_checked, omics_anomalies = check_live_omics_accessions(acc_map)

    # Summarize candidates per lab
    flagged_wbs = [
        r for r in wb_results
        if any(r.get(k) for k in ("exact_dups", "near_exact_dups", "offset_or_taillock", "affine_collinear", "seq6_keyboard", "sym_triplicates", "patient_row_dups", "rand_formulas", "formula_col_overrides"))
        or any(c.get("has_zh") for c in r.get("comments", []))
    ]

    summary_out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "workbooks_total": len(wb_results),
        "workbooks_timeouts": timeouts,
        "workbooks_errors": sum(1 for r in wb_results if r.get("error")),
        "total_numeric_cells": sum(r.get("numeric_cells", 0) for r in wb_results),
        "total_formulas": sum(r.get("total_formulas", 0) for r in wb_results),
        "flagged_workbooks_count": len(flagged_wbs),
        "flagged_papers_count": len({(r["lab_id"], r["pmid"]) for r in flagged_wbs}),
        "cross_paper_4gram_pairs": cross_paper_hits,
        "xml_scanned": xml_scanned,
        "statcheck_tests": total_tests,
        "statcheck_decision_flips": stat_hits,
        "omics_accessions_found": len(acc_map),
        "omics_accessions_checked": acc_checked,
        "omics_anomalies": omics_anomalies,
        "flagged_workbooks": flagged_wbs,
        "all_workbooks_meta": [
            {k: r.get(k) for k in ("lab_id", "pmid", "doi", "pmcid", "pub_year", "journal", "filename", "sheets_count", "numeric_cells", "total_formulas", "error")}
            for r in wb_results
        ],
    }

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(summary_out, f, ensure_ascii=False, indent=2)

    print(f"\n[SUCCESS] Phase 2 complete in {round(time.time()-t0, 1)}s!")
    print(f"  Workbooks={len(wb_results)}, Timeouts={timeouts}, FlaggedWBs={len(flagged_wbs)}, FlaggedPapers={summary_out['flagged_papers_count']}")
    print(f"  CrossPaper4Gram={len(cross_paper_hits)}, XMLs={xml_scanned}, StatTests={total_tests}, StatFlips={len(stat_hits)}, OmicsChecked={acc_checked}, OmicsAnom={len(omics_anomalies)}")
    for r in flagged_wbs:
        tags = []
        for k in ("exact_dups", "near_exact_dups", "offset_or_taillock", "affine_collinear", "seq6_keyboard", "sym_triplicates", "patient_row_dups", "rand_formulas", "formula_col_overrides"):
            if r.get(k):
                tags.append(f"{k}={len(r[k])}")
        zh_c = sum(1 for c in r.get("comments", []) if c.get("has_zh"))
        if zh_c:
            tags.append(f"zh_comments={zh_c}")
        print(f"  CAND [{r['lab_id']:12s}] PMID={r['pmid']} ({r['pub_year']} {r['journal'][:24]}) {r['filename'][:38]} | {', '.join(tags)}")


if __name__ == "__main__":
    main()
