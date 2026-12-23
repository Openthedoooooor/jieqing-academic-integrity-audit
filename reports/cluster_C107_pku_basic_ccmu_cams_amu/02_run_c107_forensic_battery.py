#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cluster C107 Phase 2: Ultra-Fast Direct-OOXML & Comment-Leak Forensic Battery on R2 (Zero-Timeout, Multi-Core)
Upgrades over C78:
  1. Scans ALL xl/comments*.xml, xl/threadedComments/*.xml, xl/notes*.xml, AND legacy .xls cell_note_map
     across EVERY workbook (saving ALL English & Chinese comments into top-level `all_workbook_comments` + `flagged_workbooks`!)
  2. Dedicated Single-2DP Numpad-Tail Spike Detector (`NUMPAD_2DP_SPIKE`, p < 1e-8, excluding rational thirds/quarters/sixths)
  3. Direct single-pass OOXML zipfile + C-ET.iterparse + ZIP magic auto-detection for renamed .xls
  4. All 10 numerical/structural/XML/live-omics engines (0 timeouts, 0 FP gate ready)
"""

import concurrent.futures
import json
import math
import os
import re
import signal
import time
import urllib.error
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

ROOT = Path("/home/auditor/10T3/paper_audit/cluster_C107_pku_basic_ccmu_cams_amu")
MANIFEST_JSON = ROOT / "harvest_manifest.json"
OUT_JSON = ROOT / "forensic_battery_results.json"

PER_WORKBOOK_TIMEOUT = 45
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
RATIONAL_2DP_GUARD = {"00", "25", "50", "75", "33", "67", "17", "83", "14", "29", "43", "57", "71", "86", "11", "22", "44", "56", "66", "78", "89", "05", "15", "35", "45", "55", "65", "85", "95", "10", "20", "30", "40", "60", "70", "80", "90"}

ICLAC_T1_PATTERNS = [
    ("SGC-7901", re.compile(r"\bSGC[-\s]?7901\b", re.I)),
    ("BGC-823", re.compile(r"\bBGC[-\s]?823\b", re.I)),
    ("MGC-803", re.compile(r"\bMGC[-\s]?803\b", re.I)),
    ("BEL-7402", re.compile(r"\bBEL[-\s]?7402\b", re.I)),
    ("BEL-7404", re.compile(r"\bBEL[-\s]?7404\b", re.I)),
    ("SMMC-7721", re.compile(r"\bSMMC[-\s]?7721\b", re.I)),
    ("HL-7702/L-02", re.compile(r"\b(?:HL[-\s]?7702|L[-\s]?02|LO2)\b")),
    ("QGY-7701/7703", re.compile(r"\bQGY[-\s]?770[13]\b", re.I)),
    ("QSG-7701", re.compile(r"\bQSG[-\s]?7701\b", re.I)),
    ("ECV304", re.compile(r"\bECV[-\s]?304\b", re.I)),
    ("HBL-100", re.compile(r"\bHBL[-\s]?100\b", re.I)),
    ("Chang liver", re.compile(r"\bChang\s+liver\b", re.I)),
    ("HEp-2", re.compile(r"\bHEp[-\s]?2\b")),
    ("Int-407", re.compile(r"\bInt[-\s]?407\b", re.I)),
    ("CNE-1/CNE-2", re.compile(r"\bCNE[-\s]?[12]\b")),
    ("HONE-1/HNE-1", re.compile(r"\bHO?NE[-\s]?1\b")),
    ("MDA-MB-435", re.compile(r"\bMDA[-\s]?MB[-\s]?435\b", re.I)),
    ("WISH", re.compile(r"\bWISH\s+cell", re.I)),
]


def is_float_num(v):
    if isinstance(v, bool) or v is None:
        return False
    if isinstance(v, (int, float)):
        return math.isfinite(float(v))
    return False


def decimal_places(x: float) -> int:
    s = f"{round(x, 8):.8f}".rstrip("0").rstrip(".")
    if "." not in s:
        return 0
    return len(s.split(".")[1])


def is_rational_lattice_81_162(x: float) -> bool:
    for scale in (1.0, 10.0, 100.0):
        xs = x * scale
        for denom in (81, 162, 27, 99, 999, 7, 13, 37, 111):
            if abs(xs * denom - round(xs * denom)) < 1e-4:
                return True
    return False


def is_monotonic_regular_grid(vals):
    n = len(vals)
    if n < 4:
        return True
    diffs = [vals[i + 1] - vals[i] for i in range(n - 1)]
    if all(abs(d) < 1e-12 for d in diffs):
        return True
    d0 = diffs[0]
    if abs(d0) > 1e-12 and all(abs(d - d0) <= max(1e-6, 1e-4 * abs(d0)) for d in diffs):
        return True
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
    meta = {
        "total_formulas": 0, "formula_sheets": {}, "formula_coords_by_sheet_idx": {},
        "rand_formulas": [], "hidden_sheets": [], "comments": [], "formula_col_overrides": [],
    }
    sheets_out = []
    with zipfile.ZipFile(fpath, "r") as zf:
        names = set(zf.namelist())
        rid_to_target = {}
        if "xl/_rels/workbook.xml.rels" in names:
            try:
                rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                for rel in rroot.iter():
                    if rel.tag.endswith("Relationship"):
                        rid = rel.attrib.get("Id", "")
                        tgt = rel.attrib.get("Target", "").lstrip("/").replace("../", "")
                        if tgt and not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        rid_to_target[rid] = tgt
            except Exception:
                pass

        sheet_entries = []
        if "xl/workbook.xml" in names:
            try:
                wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                for sh in wb_root.iter():
                    if sh.tag.endswith("sheet"):
                        nm = sh.attrib.get("name", "")
                        st = sh.attrib.get("state", "visible")
                        if st and st.lower() != "visible":
                            meta["hidden_sheets"].append({"sheet": nm, "state": st})
                        rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "r:id"), "")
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

        # MANDATORY ALL-COMMENT / THREADED-COMMENT / NOTES XML SCAN
        for nm in sorted(names):
            nl = nm.lower()
            if ("comment" in nl or "notes" in nl) and nl.endswith(".xml"):
                try:
                    raw_b = zf.read(nm)
                    croot = ET.fromstring(raw_b)
                    got_any = False
                    for el in croot.iter():
                        tl = el.tag.lower()
                        if tl.endswith("comment") or tl.endswith("threadedcomment") or tl.endswith("note"):
                            ref = el.attrib.get("ref", "")
                            txt = " ".join("".join(el.itertext()).split()).strip()
                            if txt:
                                got_any = True
                                has_zh = bool(re.search(r"[\u4e00-\u9fff]", txt))
                                meta["comments"].append({"file": nm, "ref": ref, "has_zh": has_zh, "text": txt[:350]})
                    if not got_any:
                        plain = " ".join(re.sub(r"<[^>]+>", " ", raw_b.decode("utf-8", errors="ignore")).split()).strip()
                        if plain:
                            has_zh = bool(re.search(r"[\u4e00-\u9fff]", plain))
                            meta["comments"].append({"file": nm, "ref": "", "has_zh": has_zh, "text": plain[:350]})
                except Exception:
                    pass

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

        for s_name, wsf in sheet_entries[:80]:
            f_refs = set()
            col_formulas = defaultdict(list)
            col_hardcoded = defaultdict(list)
            num_cells = {}
            str_cells = {}
            max_r, max_c = 0, 0
            cur_row, cur_col = 0, 0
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
                        else:
                            if tag.endswith("}c") or tag == "c":
                                ref = elem.attrib.get("r", "")
                                mref = CELL_REF_RE.match(ref) if ref else None
                                if mref:
                                    col_l = mref.group(1)
                                    c_idx = col_letter_to_idx(col_l)
                                    r_idx = int(mref.group(2))
                                else:
                                    cur_col += 1
                                    c_idx, r_idx = cur_col, cur_row
                                    col_l = col_letter(c_idx)
                                    ref = f"{col_l}{r_idx}"

                                if r_idx <= MAX_ROWS_PER_SHEET and c_idx <= MAX_COLS_PER_SHEET:
                                    ctype = elem.attrib.get("t", "")
                                    f_el = v_el = is_el = None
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
                                        if v_el is not None and v_el.text and ctype not in ("s", "str", "b", "e", "inlineStr"):
                                            try:
                                                fv = float(v_el.text)
                                                if math.isfinite(fv):
                                                    num_cells[(r_idx, c_idx)] = fv
                                                    max_r = max(max_r, r_idx)
                                                    max_c = max(max_c, c_idx)
                                            except Exception:
                                                pass
                                    elif ctype in ("", "n"):
                                        if v_el is not None and v_el.text:
                                            try:
                                                fv = float(v_el.text)
                                                if math.isfinite(fv):
                                                    num_cells[(r_idx, c_idx)] = fv
                                                    col_hardcoded[col_l].append((r_idx, v_el.text))
                                                    max_r = max(max_r, r_idx)
                                                    max_c = max(max_c, c_idx)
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
            # Extract legacy BIFF8 cell notes/comments!
            if getattr(sh, "cell_note_map", None):
                for (nr_i, nc_i), note_obj in sh.cell_note_map.items():
                    ntxt = " ".join(str(getattr(note_obj, "text", "")).split()).strip()
                    if ntxt:
                        has_zh = bool(re.search(r"[\u4e00-\u9fff]", ntxt))
                        meta["comments"].append({"file": f"BIFF8::{sname}", "ref": f"{col_letter(nc_i+1)}{nr_i+1}", "has_zh": has_zh, "text": ntxt[:350]})
            num_cells, str_cells = {}, {}
            nr = min(sh.nrows, MAX_ROWS_PER_SHEET)
            nc = min(sh.ncols, MAX_COLS_PER_SHEET)
            max_r, max_c = 0, 0
            for r in range(nr):
                for c in range(nc):
                    ct = sh.cell_type(r, c)
                    cv = sh.cell_value(r, c)
                    if ct == xlrd.XL_CELL_NUMBER and is_float_num(cv):
                        num_cells[(r + 1, c + 1)] = float(cv)
                        max_r = max(max_r, r + 1)
                        max_c = max(max_c, c + 1)
                    elif ct == xlrd.XL_CELL_TEXT and cv.strip() and (r < 5 or c < 3):
                        str_cells[(r + 1, c + 1)] = cv.strip()[:80]
            if num_cells:
                sheets_out.append((sname, max_r, max_c, num_cells, str_cells))
            wb.unload_sheet(sname)
    finally:
        wb.release_resources()
    return meta, sheets_out


def audit_single_workbook(task):
    lab_id, sub_label, pmid, doi, pmcid, pub_year, journal, fpath_str = task
    fpath = Path(fpath_str)
    out = {
        "lab_id": lab_id, "sub_label": sub_label, "pmid": pmid, "doi": doi, "pmcid": pmcid,
        "pub_year": pub_year, "journal": journal, "filename": fpath.name,
        "size_bytes": fpath.stat().st_size if fpath.exists() else 0,
        "error": "", "sheets_count": 0, "numeric_cells": 0, "total_formulas": 0,
        "hidden_sheets": [], "comments": [], "rand_formulas": [], "formula_col_overrides": [],
        "exact_dups": [], "near_exact_dups": [], "offset_or_taillock": [],
        "affine_collinear": [], "seq6_keyboard": [], "sym_triplicates": [],
        "patient_row_dups": [], "fourgrams": [],
    }
    try:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.alarm(PER_WORKBOOK_TIMEOUT)
        magic = fpath.open("rb").read(4)
        if magic == b"PK\x03\x04":
            raw_meta, sheets = parse_ooxml_single_pass(fpath)
        elif magic == b"\xd0\xcf\x11\xe0":
            raw_meta, sheets = load_xls_matrices(fpath)
        else:
            out["error"] = f"NON_EXCEL_MAGIC:{magic!r}"
            return out

        out["total_formulas"] = raw_meta["total_formulas"]
        out["hidden_sheets"] = raw_meta["hidden_sheets"][:10]
        out["comments"] = raw_meta["comments"][:25]
        out["rand_formulas"] = raw_meta["rand_formulas"][:10]
        out["formula_col_overrides"] = raw_meta["formula_col_overrides"][:10]
        f_coords_map = raw_meta["formula_coords_by_sheet_idx"]
        out["sheets_count"] = len(sheets)

        all_vectors = []
        fg_set = set()

        for sname, max_r, max_c, num_cells, str_cells in sheets:
            out["numeric_cells"] += len(num_cells)
            f_coords = f_coords_map.get(sname, set())
            zf_cells = {(r, c): v for (r, c), v in num_cells.items() if f"{col_letter(c)}{r}" not in f_coords}

            # 4A. SEQ6, KB_DEC2, and NUMPAD_2DP_SPIKE
            seq6_hits, kb2_hits, dec2_total = [], 0, 0
            dec2_counts = Counter()
            for (r, c), v in zf_cells.items():
                if v == int(v):
                    continue
                dp = decimal_places(v)
                if dp == 2:
                    dec2_total += 1
                    d2 = f"{abs(v):.2f}".split(".")[1]
                    dec2_counts[d2] += 1
                    if d2 in KB_DEC2_SET:
                        kb2_hits += 1
                if dp >= 6 and not is_rational_lattice_81_162(v):
                    digits = re.sub(r"[^0-9]", "", f"{abs(v):.10f}".rstrip("0"))
                    for pat in SEQ6_PATS:
                        if pat in digits:
                            seq6_hits.append({"ref": f"{col_letter(c)}{r}", "val": v, "pat": pat})
                            break
            if len(seq6_hits) >= 2:
                out["seq6_keyboard"].append({"sheet": sname, "kind": "SEQ6_KEYBOARD_RUN", "count": len(seq6_hits), "samples": seq6_hits[:8]})
            if dec2_total >= 25 and kb2_hits >= 12:
                p_kb = float(stats.binomtest(kb2_hits, dec2_total, 0.16, alternative="greater").pvalue)
                if p_kb < 1e-6:
                    out["seq6_keyboard"].append({"sheet": sname, "kind": "KB_ASCENDING_DEC2", "hits": kb2_hits, "total_dec2": dec2_total, "binom_p": float(f"{p_kb:.2e}"), "top5": dec2_counts.most_common(5)})
            if dec2_total >= 40:
                for d2, cnt in dec2_counts.most_common(3):
                    if d2 in RATIONAL_2DP_GUARD or cnt < 10:
                        continue
                    if cnt / dec2_total >= 0.06:
                        p_sp = float(stats.binomtest(cnt, dec2_total, 0.01, alternative="greater").pvalue)
                        if p_sp < 1e-8:
                            out["seq6_keyboard"].append({"sheet": sname, "kind": "NUMPAD_2DP_SPIKE", "ending": f".{d2}", "count": cnt, "total_dec2": dec2_total, "binom_p": float(f"{p_sp:.2e}"), "top5": dec2_counts.most_common(5)})
                            break

            # 5. SYM_TRIPLICATES [M-d, M, M+d]
            by_row = defaultdict(list)
            by_col = defaultdict(list)
            for (r, c), v in zf_cells.items():
                by_row[r].append((c, v))
                by_col[c].append((r, v))
            sym_groups = []
            for r, cv_list in by_row.items():
                if len(cv_list) < 3 or len(cv_list) > 36:
                    continue
                cv_list.sort()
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
                out["sym_triplicates"].append({"sheet": sname, "count": len(sym_groups), "samples": sym_groups[:8]})

            # 6. Clinical row dup
            if max_c >= 6 and len(by_row) >= 10:
                row_sig_map = defaultdict(list)
                for r, cv_list in by_row.items():
                    if len(cv_list) < 6:
                        continue
                    cv_list.sort()
                    if sum(1 for _, v in cv_list if v != int(v)) < 3:
                        continue
                    sig = tuple((c, round(v, 5)) for c, v in cv_list[:20])
                    row_sig_map[sig].append(r)
                dup_row_pairs = [(rs, len(sig)) for sig, rs in row_sig_map.items() if len(rs) >= 2]
                if dup_row_pairs:
                    out["patient_row_dups"].append({"sheet": sname, "dup_groups": len(dup_row_pairs), "samples": [{"rows": rs[:6], "n_matching_cols": nc} for rs, nc in dup_row_pairs[:6]]})

            # Column & Row vectors
            sheet_col_vecs = []
            for c, rv_list in by_col.items():
                if len(rv_list) < 5 or len(rv_list) > 500:
                    continue
                rv_list.sort()
                blocks, cur = [], [rv_list[0]]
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
                    if len(set(round(v, 6) for v in vals)) < 4 or is_monotonic_regular_grid(vals):
                        continue
                    if sum(1 for v in vals if v != int(v)) < 4:
                        continue
                    hdr = str_cells.get((1, c), "") or str_cells.get((2, c), "") or str_cells.get((blk[0][0] - 1, c), "")
                    coord = f"{col_letter(c)}{blk[0][0]}:{col_letter(c)}{blk[-1][0]}"
                    vec = (sname, "COL", coord, hdr, vals, [r for r, _ in blk])
                    sheet_col_vecs.append(vec)
                    all_vectors.append(vec)
                    if len(fg_set) < 300:
                        hp = [round(v, 6) for v in vals if decimal_places(v) >= 4]
                        for k in range(0, min(len(hp) - 3, 12)):
                            t4 = tuple(hp[k : k + 4])
                            if len(set(t4)) == 4 and t4 not in fg_set:
                                fg_set.add(t4)
                                out["fourgrams"].append([list(t4), sname, coord])

            sheet_row_vecs = []
            if len(by_row) <= 250:
                for r, cv_list in by_row.items():
                    if len(cv_list) < 5 or len(cv_list) > 40:
                        continue
                    cv_list.sort()
                    vals = [v for _, v in cv_list]
                    if len(set(round(v, 6) for v in vals)) < 4 or is_monotonic_regular_grid(vals):
                        continue
                    if sum(1 for v in vals if v != int(v)) < 4:
                        continue
                    hdr = str_cells.get((r, 1), "") or str_cells.get((r, 2), "")
                    coord = f"{col_letter(cv_list[0][0])}{r}:{col_letter(cv_list[-1][0])}{r}"
                    sheet_row_vecs.append((sname, "ROW", coord, hdr, vals, [c for c, _ in cv_list]))

            for vec_group in (sheet_col_vecs[:60], sheet_row_vecs[:60]):
                nv = len(vec_group)
                for i in range(nv):
                    s1, o1, c1, h1, v1, _ = vec_group[i]
                    for j in range(i + 1, nv):
                        s2, o2, c2, h2, v2, _ = vec_group[j]
                        if len(v1) != len(v2) or len(v1) < 5:
                            continue
                        L = len(v1)
                        a = np.array(v1, dtype=float)
                        b = np.array(v2, dtype=float)
                        diffs = b - a
                        if float(np.max(np.abs(diffs))) < 1e-7:
                            out["exact_dups"].append({"scope": "within_sheet", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1, "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "sample_a": v1[:5]})
                            continue
                        exact_eq_idx = [k for k in range(L) if abs(diffs[k]) < 1e-7]
                        n_eq = len(exact_eq_idx)
                        if L >= 5 and 1 <= (L - n_eq) <= 2 and n_eq >= max(4, int(0.78 * L)):
                            hp_eq = sum(1 for k in exact_eq_idx if decimal_places(v1[k]) >= 3 and v1[k] != 0)
                            if hp_eq >= 4:
                                out["near_exact_dups"].append({"scope": "within_sheet", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1, "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "n_identical": n_eq, "n_edited": L - n_eq, "sample_a": v1[:5], "sample_b": v2[:5]})
                                continue
                        med_d = float(np.median(diffs))
                        if abs(med_d) > 1e-5 and float(np.max(np.abs(diffs - med_d))) < 1e-6:
                            if sum(1 for x in v1 if decimal_places(x) >= 3) >= 4:
                                out["offset_or_taillock"].append({"kind": "CONSTANT_OFFSET", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1, "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "offset": round(med_d, 6), "sample_a": v1[:4], "sample_b": v2[:4]})
                                continue
                        tail_m, tenth_m, hp_p = 0, 0, 0
                        for x, y in zip(v1, v2):
                            dpx, dpy = decimal_places(x), decimal_places(y)
                            if dpx >= 3 and dpy >= 3:
                                hp_p += 1
                                dxy = y - x
                                if abs(dxy) > 1e-5:
                                    if abs(dxy - round(dxy)) < 1e-5:
                                        tail_m += 1
                                    elif dpx >= 4 and dpy >= 4 and abs(dxy * 10 - round(dxy * 10)) < 1e-5:
                                        tenth_m += 1
                        if hp_p >= 5 and (tail_m >= 5 or (tail_m + tenth_m) >= 6) and (tail_m + tenth_m) >= 0.7 * hp_p:
                            out["offset_or_taillock"].append({"kind": "DECIMAL_TAIL_LOCK_EDIT", "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1, "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "int_tail_matches": tail_m, "tenth_tail_matches": tenth_m, "sample_a": v1[:4], "sample_b": v2[:4]})
                            continue
                        if L >= 5 and np.std(a) > 1e-9 and np.std(b) > 1e-9:
                            r_val = float(np.corrcoef(a, b)[0, 1])
                            if abs(r_val) >= 0.999995:
                                slope, intercept = np.polyfit(a, b, 1)
                                max_res = float(np.max(np.abs(b - (slope * a + intercept))))
                                if max_res < 1e-4 * float(np.std(b)) and abs(slope) > 1e-5 and abs(slope - 1.0) > 1e-4:
                                    if sum(1 for x in v1 if decimal_places(x) >= 2) >= 4:
                                        kind = "CONSTANT_RATIO_B_EQ_kA" if abs(intercept) < 1e-5 * float(np.std(b)) else "AFFINE_1D_COLLINEAR"
                                        out["affine_collinear"].append({"kind": kind, "orient": o1, "sheet_a": s1, "coord_a": c1, "hdr_a": h1, "sheet_b": s2, "coord_b": c2, "hdr_b": h2, "n": L, "r": round(r_val, 8), "slope": round(float(slope), 7), "intercept": round(float(intercept), 6), "max_err": float(f"{max_res:.2e}"), "sample_a": v1[:4], "sample_b": v2[:4]})

        by_ex, by_df = defaultdict(list), defaultdict(list)
        for vec in all_vectors[:300]:
            if len(vec[4]) < 6:
                continue
            by_ex[tuple(round(x, 5) for x in vec[4][:10])].append(vec)
            if sum(1 for x in vec[4][:8] if decimal_places(x) >= 3) >= 4:
                by_df[tuple(round(vec[4][k + 1] - vec[4][k], 5) for k in range(min(len(vec[4]) - 1, 7)))].append(vec)
        for vlist in by_ex.values():
            if len({v[0] for v in vlist}) >= 2:
                v0, v1 = vlist[0], next(x for x in vlist[1:] if x[0] != vlist[0][0])
                out["exact_dups"].append({"scope": "cross_sheet", "orient": "COL", "sheet_a": v0[0], "coord_a": v0[2], "hdr_a": v0[3], "sheet_b": v1[0], "coord_b": v1[2], "hdr_b": v1[3], "n": min(len(v0[4]), len(v1[4])), "sample_a": v0[4][:5]})
        for vlist in by_df.values():
            if len(vlist) < 2:
                continue
            v0 = vlist[0]
            for vx in vlist[1:]:
                if vx[0] != v0[0] and abs(vx[4][0] - v0[4][0]) > 1e-5:
                    out["offset_or_taillock"].append({"kind": "CROSS_SHEET_CONSTANT_OFFSET", "orient": "COL", "sheet_a": v0[0], "coord_a": v0[2], "hdr_a": v0[3], "sheet_b": vx[0], "coord_b": vx[2], "hdr_b": vx[3], "n": min(len(v0[4]), len(vx[4])), "offset": round(vx[4][0] - v0[4][0], 6), "sample_a": v0[4][:4], "sample_b": vx[4][:4]})
                    break

        for k in ("exact_dups", "near_exact_dups", "offset_or_taillock", "affine_collinear", "seq6_keyboard", "sym_triplicates", "patient_row_dups"):
            out[k] = out[k][:15]
    except WorkbookTimeout:
        out["error"] = "TIMEOUT_45S"
    except Exception as e:
        out["error"] = f"{type(e).__name__}:{str(e)[:120]}"
    finally:
        signal.alarm(0)
    return out


T_STAT_RE = re.compile(r"\bt\s*(?:\(\s*(\d+(?:\.\d+)?)\s*\)|(\d+(?:\.\d+)?))\s*=\s*(-?\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+(?:[eE][\-+]?\d+)?|10\s*[\-−]\s*\d+)")
F_STAT_RE = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*[,;]\s*[pP]\s*([<>=≤≥])\s*(0?\.\d+(?:[eE][\-+]?\d+)?|10\s*[\-−]\s*\d+)")


def parse_rep_p(s):
    s = s.replace("−", "-").replace(" ", "")
    return 10.0 ** (-int(s[3:])) if s.startswith("10-") else float(s)


def run_xml_audits(manifest):
    stat_hits, iclac_hits = [], []
    acc_map = defaultdict(list)
    xml_scanned, total_tests = 0, 0
    acc_re = re.compile(r"\b(GSE\d{5,7}|PRJNA\d{5,8}|PRJEB\d{4,7}|MTBLS\d{3,6}|PXD\d{6})\b")

    for m in manifest:
        xp = m.get("xml_path")
        if not xp or not os.path.exists(xp):
            continue
        xml_scanned += 1
        try:
            raw = Path(xp).read_text(encoding="utf-8", errors="ignore")
            body_raw = re.split(r"<ref-list\b|<back\b", raw, maxsplit=1, flags=re.I)[0]
            txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_raw))
        except Exception:
            continue

        found_lines = []
        for cname, pat in ICLAC_T1_PATTERNS:
            mh = pat.search(txt)
            if mh:
                s0 = max(0, mh.start() - 60)
                s1 = min(len(txt), mh.end() + 80)
                found_lines.append({"cell_line": cname, "snippet": txt[s0:s1]})
        if found_lines:
            iclac_hits.append({
                "lab_id": m["lab_id"], "sub_label": m.get("sub_label", ""), "pmid": m["pmid"],
                "pmcid": m["pmcid"], "doi": m["doi"], "pub_year": m["pub_year"], "journal": m["journal"],
                "matches": found_lines,
            })

        if m.get("pub_year") and m["pub_year"] <= 2025:
            for acc in sorted(set(acc_re.findall(txt))):
                acc_map[acc].append({
                    "lab_id": m["lab_id"], "sub_label": m.get("sub_label", ""), "pmid": m["pmid"],
                    "pmcid": m["pmcid"], "doi": m["doi"], "pub_year": m["pub_year"], "journal": m["journal"],
                })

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
            rep_sig = (op in ("<", "≤") and rp <= 0.05) or (op == "=" and rp < 0.05)
            rep_ns = (op in (">", "≥") and rp >= 0.05) or (op == "=" and rp >= 0.05)
            if (rep_sig and comp_p >= 0.055) or (rep_ns and comp_p <= 0.045):
                stat_hits.append({"lab_id": m["lab_id"], "pmid": m["pmid"], "doi": m["doi"], "pub_year": m["pub_year"], "journal": m["journal"], "stat_type": "t", "reported": mt.group(0), "recomputed_p": round(comp_p, 6), "context": txt[max(0, mt.start()-70):mt.end()+70]})

        for mf in F_STAT_RE.finditer(txt):
            df1, df2, fval, op = float(mf.group(1)), float(mf.group(2)), float(mf.group(3)), mf.group(4)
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
                stat_hits.append({"lab_id": m["lab_id"], "pmid": m["pmid"], "doi": m["doi"], "pub_year": m["pub_year"], "journal": m["journal"], "stat_type": "F", "reported": mf.group(0), "recomputed_p": round(comp_p, 6), "context": txt[max(0, mf.start()-70):mf.end()+70]})

    return xml_scanned, total_tests, stat_hits, iclac_hits, acc_map


def check_live_omics(acc_map):
    anomalies, checked = [], 0
    items = sorted(acc_map.items())[:250]

    def probe_one(acc):
        ua = {"User-Agent": "ClusterC107Audit/1.0"}
        try:
            if acc.startswith("GSE"):
                url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&view=brief&form=text"
                body = urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=12).read(65536).decode("utf-8", errors="ignore")
                if "is currently private" in body.lower() or "scheduled to be released" in body.lower():
                    m_rel = re.search(r"released on ([A-Za-z]+ \d+, \d{4})", body)
                    return ("PRIVATE_EMBARGO", m_rel.group(1) if m_rel else "private")
                if "could not find" in body.lower() or "!series_title" not in body.lower():
                    return ("NOT_FOUND", "geo_not_found")
                return ("PUBLIC_OK", "")
            elif acc.startswith("MTBLS"):
                url = f"https://www.ebi.ac.uk:443/metabolights/ws/studies/{acc}"
                try:
                    with urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=12) as resp:
                        return ("PUBLIC_OK", f"http_{resp.getcode()}")
                except urllib.error.HTTPError as e:
                    if e.code in (401, 403): return ("PRIVATE_401_LOCKED", f"http_{e.code}")
                    if e.code == 404: return ("NOT_FOUND_404", "http_404")
                    return ("HTTP_ERR", f"http_{e.code}")
            elif acc.startswith("PXD"):
                url = f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}"
                try:
                    with urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=12) as resp:
                        return ("PUBLIC_OK", f"http_{resp.getcode()}")
                except urllib.error.HTTPError as e:
                    if e.code == 404:
                        try:
                            pxc = urllib.request.urlopen(urllib.request.Request(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=XML", headers=ua), timeout=12).read().decode("utf-8", errors="ignore")
                            if "DatasetSummary" in pxc or "RepositorySupport" in pxc:
                                return ("PUBLIC_OK", "proteomexchange_central")
                        except Exception:
                            pass
                        return ("NOT_FOUND_OR_PRIVATE_404", "http_404")
                    return ("HTTP_ERR", f"http_{e.code}")
            elif acc.startswith(("PRJNA", "PRJEB")):
                url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term={acc}[PRJA]&retmode=json"
                d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=12).read().decode("utf-8", errors="ignore"))
                return ("PUBLIC_OK", "") if int(d.get("esearchresult", {}).get("count", "0")) > 0 else ("NOT_FOUND_OR_PRIVATE", "esearch_count_0")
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
    manifest = json.load(open(MANIFEST_JSON, encoding="utf-8"))["manifest"]
    tasks = [
        (m["lab_id"], m.get("sub_label", ""), m["pmid"], m["doi"], m["pmcid"], m["pub_year"], m["journal"], xf["path"] if isinstance(xf, dict) else xf)
        for m in manifest for xf in m.get("xlsx_files", [])
    ]
    print(f"=== C107 PHASE 2A: DIRECT-OOXML + COMMENTS BATTERY ({len(tasks)} workbooks) ===", flush=True)
    wb_results, timeouts, done = [], 0, 0
    with concurrent.futures.ProcessPoolExecutor(max_workers=12) as ex:
        fut_map = {ex.submit(audit_single_workbook, t): t for t in tasks}
        for fut in concurrent.futures.as_completed(fut_map):
            t = fut_map[fut]
            done += 1
            try:
                res = fut.result(timeout=PER_WORKBOOK_TIMEOUT + 15)
                if str(res.get("error", "")).startswith("TIMEOUT"):
                    timeouts += 1
                wb_results.append(res)
            except concurrent.futures.TimeoutError:
                timeouts += 1
                wb_results.append({"lab_id": t[0], "pmid": t[2], "doi": t[3], "filename": Path(t[7]).name, "error": "TIMEOUT"})
            except Exception as e:
                wb_results.append({"lab_id": t[0], "pmid": t[2], "doi": t[3], "filename": Path(t[7]).name, "error": str(e)[:100]})
            if done % 50 == 0 or done == len(tasks):
                print(f"  progress: {done}/{len(tasks)} ({round(time.time()-t0,1)}s, timeouts={timeouts})", flush=True)

    print("=== C107 PHASE 2B: CROSS-PAPER 4-GRAM CHECK ===", flush=True)
    fg_index = defaultdict(list)
    for r in wb_results:
        for fg in r.get("fourgrams", []):
            fg_index[(r["lab_id"], tuple(fg[0]))].append((r["pmid"], r["doi"], r["filename"], fg[1], fg[2]))
    cross_paper_hits, seen_cp = [], set()
    for (lid, t4), locs in fg_index.items():
        pmids_set = sorted({x[0] for x in locs})
        if len(pmids_set) >= 2 and (lid, pmids_set[0], pmids_set[1]) not in seen_cp:
            seen_cp.add((lid, pmids_set[0], pmids_set[1]))
            l0 = next(x for x in locs if x[0] == pmids_set[0])
            l1 = next(x for x in locs if x[0] == pmids_set[1])
            cross_paper_hits.append({"lab_id": lid, "pmid_a": l0[0], "doi_a": l0[1], "loc_a": f"{l0[2]}::{l0[3]}!{l0[4]}", "pmid_b": l1[0], "doi_b": l1[1], "loc_b": f"{l1[2]}::{l1[3]}!{l1[4]}", "sample_4gram": list(t4)})
    for r in wb_results:
        r.pop("fourgrams", None)

    print("=== C107 PHASE 2C: OA XML STATCHECK, ICLAC TABLE-1 & LIVE OMICS ===", flush=True)
    xml_scanned, total_tests, stat_hits, iclac_hits, acc_map = run_xml_audits(manifest)
    acc_checked, omics_anomalies = check_live_omics(acc_map)

    all_comments = [
        {"lab_id": r["lab_id"], "sub_label": r.get("sub_label", ""), "pmid": r["pmid"], "doi": r["doi"], "filename": r["filename"], "comments": r["comments"]}
        for r in wb_results if r.get("comments")
    ]
    flagged_wbs = [
        r for r in wb_results
        if any(r.get(k) for k in ("exact_dups", "near_exact_dups", "offset_or_taillock", "affine_collinear", "seq6_keyboard", "sym_triplicates", "patient_row_dups", "rand_formulas", "formula_col_overrides", "comments"))
    ]
    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_sec": round(time.time() - t0, 1),
        "workbooks_total": len(wb_results),
        "workbooks_timeouts": timeouts,
        "workbooks_errors": sum(1 for r in wb_results if r.get("error")),
        "total_numeric_cells": sum(r.get("numeric_cells", 0) for r in wb_results),
        "total_formulas": sum(r.get("total_formulas", 0) for r in wb_results),
        "workbooks_with_comments": len(all_comments),
        "all_workbook_comments": all_comments,
        "flagged_workbooks_count": len(flagged_wbs),
        "flagged_papers_count": len({(r["lab_id"], r["pmid"]) for r in flagged_wbs}),
        "cross_paper_4gram_pairs": cross_paper_hits,
        "xml_scanned": xml_scanned,
        "statcheck_tests": total_tests,
        "statcheck_decision_flips": stat_hits,
        "iclac_t1_candidates": iclac_hits,
        "omics_accessions_found": len(acc_map),
        "omics_accessions_checked": acc_checked,
        "omics_anomalies": omics_anomalies,
        "flagged_workbooks": flagged_wbs,
        "all_workbooks_meta": [
            {k: r.get(k) for k in ("lab_id", "sub_label", "pmid", "doi", "pmcid", "pub_year", "journal", "filename", "sheets_count", "numeric_cells", "total_formulas", "error")}
            for r in wb_results
        ],
    }
    json.dump(out, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"\n[SUCCESS] C107 Phase 2 complete in {round(time.time()-t0,1)}s!", flush=True)
    print(f"  WBs={len(wb_results)}, Timeouts={timeouts}, Errors={out['workbooks_errors']}, WBsWithComments={len(all_comments)}, FlaggedWBs={len(flagged_wbs)}, FlaggedPapers={out['flagged_papers_count']}", flush=True)
    print(f"  CrossPaper4Gram={len(cross_paper_hits)}, XMLs={xml_scanned}, StatFlips={len(stat_hits)}, ICLAC_Cand={len(iclac_hits)}, OmicsChecked={acc_checked}, OmicsAnom={len(omics_anomalies)}", flush=True)


if __name__ == "__main__":
    main()
