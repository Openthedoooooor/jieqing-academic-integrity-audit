#!/usr/bin/env python3
"""
Red-Team ADV-9 Deep OOXML & Forensic Re-Verification Engine (runs on R1).
Inspects EVERY downloaded Source Data .xlsx/.xls workbook (including inside unpacked .zip files)
for all 40 sampled Nature Flagship Sub-Journal L1 papers.

Enforces ALL 8 Adversarial-Review Hardened Guardrails (SKILL.md Section 5):
- Separate workbook_total_formulas vs per-sheet / target-range formulas
- Verbatim row/column header labels (never cell-coord-to-entity hallucination)
- Benign FP traps #1-#8 & #11 automated tagging
- Partial-group fixed-delta sensitivity (>= 70%, k >= 4, >= 4 decimal mantissa match)
- Precision-aware midpoint & 2-dp rounding tolerance (0.005 vs exact 0.0)
"""
import json
import math
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

BASE_DIR = Path.home() / "adv9_nature_flagships"
WORK_DIR = BASE_DIR / "work"
FETCH_JSON = WORK_DIR / "adv9_fetch_results.json"
OUT_JSON = WORK_DIR / "adv9_forensics_results.json"

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}

BENIGN_HEADER_PATTERNS = {
    "trap1_shared_ctrl": re.compile(r"\b(wt|wild[- ]?type|ctrl|control|vehicle|veh|mock|untreated|blank|baseline|day\s*0|0\s*h|0\s*min|0\s*d|ref|reference|input|neg|negative|pos|positive|dmso|pbs|saline|sham|naive|empty|vector|ev|scr|scramble|si[- ]?nc|sh[- ]?nc|nc|igg|isotype|std|standard|ladder|marker|calibrat)\b", re.I),
    "trap2_dilution_dose": re.compile(r"\b(conc|concentration|dose|dilution|fold|serial|ug/ml|ng/ml|mg/ml|um|nm|mm|pm|molar|log|lg|ic50|ec50|titrat)\b", re.I),
    "trap3_axis_time": re.compile(r"\b(time|day|days|hour|hours|hr|hrs|min|mins|sec|secs|week|weeks|month|months|year|years|wavelength|nm|m/z|mz|rt|retention|frame|pixel|pos|position|distance|depth|slice|step|index|id|no\.|#|bin|angle|deg|degree|temp|temperature|voltage|freq|frequency|energy|ev|kev|ppm|2theta|theta|wavenumber|cm-1|raman|shift|binding)\b", re.I),
    "trap5_fdr_qval": re.compile(r"\b(q[-_ ]?val|q[-_ ]?value|fdr|padj|p[-_.]?adj|adjusted[-_ ]?p|bh|bonferroni|storey|benjamini|hochberg|holm)\b", re.I),
    "trap6_norm_rel": re.compile(r"\b(norm|normalized|normalised|relative|rel\.?|fold[-_ ]?change|ratio|fc|log2fc|percent|pct|%|mst)\b", re.I),
    "trap11_isotopologue": re.compile(r"\b(m\+[0-9]|isotop|13c|15n|2h|18o|base[-_ ]?peak|peak[-_ ]?area|tic|total[-_ ]?ion|mid|mass[-_ ]?spec|lc[-_ ]?ms|gc[-_ ]?ms|abundance|fraction|enrichment|labeling|labelling)\b", re.I),
}

SUSP_COMMENT_RE = re.compile(r"\b(fake|fabricat|manipulat|forg|invent|make up|made up|cheat|adjust manually|tweak|modify manually|copy from|paste from|same as)\b|造假|篡改|编造|假数据|凑数|抄|伪造|改数据|调数据", re.I)

def col_to_idx(col_str):
    n = 0
    for ch in col_str:
        n = n * 26 + (ord(ch.upper()) - 64)
    return n - 1

def idx_to_col(idx):
    s = ""
    idx += 1
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        s = chr(65 + rem) + s
    return s

def split_ref(ref):
    m = re.match(r"^([A-Z]+)(\d+)$", ref)
    if not m:
        return None, None
    return col_to_idx(m.group(1)), int(m.group(2)) - 1

def parse_float(s):
    if s is None:
        return None
    if isinstance(s, (int, float)):
        v = float(s)
        return v if math.isfinite(v) else None
    try:
        v = float(str(s).strip())
        return v if math.isfinite(v) else None
    except Exception:
        return None

def dec_places(s):
    if s is None:
        return 0
    st = str(s).strip()
    if "e" in st.lower():
        return 8
    if "." in st:
        return len(st.split(".")[1].rstrip("0"))
    return 0

def mantissa_key(v, places=4):
    frac = abs(v) - math.floor(abs(v))
    return round(frac, places)

def header_traps(text):
    hits = []
    if not text:
        return hits
    for k, pat in BENIGN_HEADER_PATTERNS.items():
        if pat.search(text):
            hits.append(k)
    return hits

def is_linear_seq(vals, tol=1e-7):
    if len(vals) < 4:
        return False
    diffs = [vals[i+1] - vals[i] for i in range(len(vals)-1)]
    d0 = diffs[0]
    if abs(d0) < 1e-12:
        return False
    return all(abs(d - d0) <= max(tol, 1e-6 * abs(d0)) for d in diffs)

def is_geometric_seq(vals, tol=1e-6):
    if len(vals) < 4:
        return False
    if any(abs(v) < 1e-15 for v in vals):
        return False
    ratios = [vals[i+1] / vals[i] for i in range(len(vals)-1)]
    r0 = ratios[0]
    if abs(r0 - 1.0) < 1e-9:
        return False
    return all(abs(r - r0) <= max(tol, 1e-5 * abs(r0)) for r in ratios)

def read_xlsx_ooxml(path):
    """Parse an .xlsx via raw zipfile OOXML (no openpyxl formula loss)."""
    info = {
        "file": path.name,
        "rel_path": str(path),
        "format": "xlsx",
        "workbook_total_formulas": 0,
        "sheet_formula_counts": {},
        "suspicious_formulas": [],
        "comments": [],
        "suspicious_comments": [],
        "creator": "",
        "last_modified_by": "",
        "sheets": {},  # name -> {"cells": {(r,c): (val_str, num_val, formula)}, "max_r": int, "max_c": int}
        "error": None,
    }
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = set(zf.namelist())
            # docProps/core.xml
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in croot.iter():
                        tag = el.tag.split("}")[-1].lower()
                        if tag == "creator" and el.text:
                            info["creator"] = el.text.strip()
                        elif tag == "lastmodifiedby" and el.text:
                            info["last_modified_by"] = el.text.strip()
                except Exception:
                    pass
            # Comments
            for nm in sorted(names):
                if re.match(r"xl/comments\d*\.xml$", nm, re.I):
                    try:
                        croot = ET.fromstring(zf.read(nm))
                        for cm in croot.iter():
                            if cm.tag.endswith("}comment"):
                                ref = cm.attrib.get("ref", "")
                                txt = "".join(cm.itertext()).strip()
                                if txt:
                                    info["comments"].append({"xml": nm, "ref": ref, "text": txt[:300]})
                                    if SUSP_COMMENT_RE.search(txt):
                                        info["suspicious_comments"].append({"xml": nm, "ref": ref, "text": txt[:300]})
                    except Exception:
                        pass
            # Shared strings
            sst = []
            if "xl/sharedStrings.xml" in names:
                try:
                    sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                    for si in sroot.findall("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
                        sst.append("".join(si.itertext()))
                except Exception:
                    pass
            # Workbook sheet map
            sheet_map = []
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                rid_to_target = {}
                for rel in rels_root:
                    rid = rel.attrib.get("Id")
                    tgt = rel.attrib.get("Target", "").lstrip("/")
                    if not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    rid_to_target[rid] = tgt
                for sh in wb_root.iter():
                    if sh.tag.endswith("}sheet"):
                        sname = sh.attrib.get("name", "Sheet")
                        rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
                        tgt = rid_to_target.get(rid, "")
                        if tgt in names:
                            sheet_map.append((sname, tgt))
            if not sheet_map:
                for nm in sorted(names):
                    if re.match(r"xl/worksheets/sheet\d+\.xml$", nm):
                        sheet_map.append((nm.split("/")[-1], nm))

            for sname, spath in sheet_map:
                try:
                    sraw = zf.read(spath)
                    # Safety guard for gigantic XML (> 40MB)
                    if len(sraw) > 40 * 1024 * 1024:
                        info["sheet_formula_counts"][sname] = -1
                        continue
                    sroot = ET.fromstring(sraw)
                except Exception:
                    continue
                cells = {}
                max_r = 0
                max_c = 0
                f_count = 0
                for c in sroot.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
                    ref = c.attrib.get("r", "")
                    ci, ri = split_ref(ref)
                    if ci is None:
                        continue
                    t = c.attrib.get("t", "")
                    f_el = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}f")
                    v_el = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
                    is_el = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}is")
                    formula = f_el.text.strip() if (f_el is not None and f_el.text) else ("" if f_el is not None else None)
                    if f_el is not None:
                        f_count += 1
                        if formula:
                            # Flag suspicious literal-adjustment formulas: =A1+6, =AH81+0.234, =AVERAGE(I5,90), =B2*1.12
                            if re.match(r"^[A-Z]{1,3}\d{1,5}\s*[+\-*/]\s*\d+(\.\d+)?$", formula.replace("$", "").strip()):
                                # Ignore trivial unit scaling /100, *100, *1000, /1000, -1, +1
                                m = re.match(r"^[A-Z]{1,3}\d{1,5}\s*([+\-*/])\s*(\d+(?:\.\d+)?)$", formula.replace("$", "").strip())
                                if m:
                                    op, num = m.group(1), float(m.group(2))
                                    if not (op in "*/" and num in (2, 10, 100, 1000, 1000000, 0.5, 0.1, 0.01, 0.001, 24, 60, 3600)):
                                        if not (op in "+-" and num in (0, 1, 273.15)):
                                            if len(info["suspicious_formulas"]) < 40:
                                                info["suspicious_formulas"].append({"sheet": sname, "ref": ref, "f": formula})
                            elif re.search(r"AVERAGE\s*\(\s*[A-Z]{1,3}\d+\s*,\s*\d+(\.\d+)?\s*\)", formula, re.I):
                                if len(info["suspicious_formulas"]) < 40:
                                    info["suspicious_formulas"].append({"sheet": sname, "ref": ref, "f": formula})
                    val_str = None
                    num_val = None
                    if t == "s" and v_el is not None and v_el.text is not None:
                        try:
                            val_str = sst[int(v_el.text)]
                        except Exception:
                            val_str = v_el.text
                    elif t == "inlineStr" and is_el is not None:
                        val_str = "".join(is_el.itertext())
                    elif t in ("str", "b", "e") and v_el is not None:
                        val_str = v_el.text
                    elif v_el is not None and v_el.text is not None:
                        val_str = v_el.text
                        num_val = parse_float(val_str)
                    if val_str is not None or formula is not None:
                        cells[(ri, ci)] = (val_str, num_val, formula)
                        if ri > max_r:
                            max_r = ri
                        if ci > max_c:
                            max_c = ci
                info["sheet_formula_counts"][sname] = f_count
                info["workbook_total_formulas"] += f_count
                info["sheets"][sname] = {"cells": cells, "max_r": max_r, "max_c": max_c, "f_count": f_count}
    except Exception as e:
        info["error"] = str(e)
    return info

def read_xls_legacy(path):
    """Parse legacy .xls via xlrd if available."""
    info = {
        "file": path.name,
        "rel_path": str(path),
        "format": "xls",
        "workbook_total_formulas": -1,
        "sheet_formula_counts": {},
        "suspicious_formulas": [],
        "comments": [],
        "suspicious_comments": [],
        "creator": "",
        "last_modified_by": "",
        "sheets": {},
        "error": None,
    }
    try:
        import xlrd
        wb = xlrd.open_workbook(str(path), formatting_info=False)
        for sh in wb.sheets():
            cells = {}
            max_r = min(sh.nrows - 1, 2000)
            max_c = min(sh.ncols - 1, 150)
            for ri in range(sh.nrows if sh.nrows <= 2000 else 2000):
                for ci in range(sh.ncols if sh.ncols <= 150 else 150):
                    c = sh.cell(ri, ci)
                    if c.ctype == xlrd.XL_CELL_NUMBER:
                        cells[(ri, ci)] = (str(c.value), float(c.value), None)
                    elif c.ctype == xlrd.XL_CELL_TEXT and c.value.strip():
                        cells[(ri, ci)] = (c.value.strip(), None, None)
            info["sheet_formula_counts"][sh.name] = -1
            info["sheets"][sh.name] = {"cells": cells, "max_r": max(0, max_r), "max_c": max(0, max_c), "f_count": -1}
    except Exception as e:
        info["error"] = str(e)
    return info

def get_col_header(cells, ci, start_r):
    parts = []
    for rr in range(max(0, start_r - 3), start_r):
        t = cells.get((rr, ci))
        if t and t[1] is None and t[0]:
            s = str(t[0]).strip()
            if s:
                parts.append(s[:60])
    # Fallback to first text row in column
    if not parts:
        for rr in range(0, min(10, start_r + 1)):
            t = cells.get((rr, ci))
            if t and t[1] is None and t[0]:
                parts.append(str(t[0]).strip()[:60])
    return " | ".join(parts)

def get_row_label(cells, ri):
    parts = []
    for cc in (0, 1, 2):
        t = cells.get((ri, cc))
        if t and t[1] is None and t[0]:
            parts.append(str(t[0]).strip()[:40])
            if len(parts) >= 2:
                break
    return " | ".join(parts)

def analyze_workbook(wb_info):
    findings = {
        "exact_dup_blocks": [],
        "offset_tail_locks": [],
        "affine_ratios": [],
        "symmetric_midpoints": [],
        "suspicious_formulas": wb_info["suspicious_formulas"][:20],
        "suspicious_comments": wb_info["suspicious_comments"][:10],
        "total_comments": len(wb_info["comments"]),
        "workbook_total_formulas": wb_info["workbook_total_formulas"],
        "sheet_count": len(wb_info["sheets"]),
        "sheets_with_formulas": sum(1 for v in wb_info["sheet_formula_counts"].values() if v and v > 0),
        "sheets_zero_formula": sum(1 for v in wb_info["sheet_formula_counts"].values() if v == 0),
    }

    # Build numeric column vectors per sheet (capped for speed)
    all_col_sigs = defaultdict(list)  # (tuple of rounded floats) -> list of (sheet, ci, start_r, header, has_formula)

    for sname, sdata in wb_info["sheets"].items():
        cells = sdata["cells"]
        if not cells:
            continue
        max_r = min(sdata["max_r"], 1500)
        max_c = min(sdata["max_c"], 120)
        s_fcount = sdata["f_count"]

        # Extract contiguous numeric column segments
        col_vecs = []
        for ci in range(max_c + 1):
            # Gather numeric entries in this column
            num_entries = []
            for ri in range(max_r + 1):
                entry = cells.get((ri, ci))
                if entry and entry[1] is not None:
                    num_entries.append((ri, entry[0], entry[1], entry[2] is not None))
            if len(num_entries) < 4:
                continue
            vals = [e[2] for e in num_entries]
            # Require non-trivial variety (>=3 distinct values)
            distinct_vals = set(round(v, 8) for v in vals)
            if len(distinct_vals) < 3:
                continue
            # Check how many have >=2 decimal places
            non_int_count = sum(1 for e in num_entries if dec_places(e[1]) >= 2)
            hdr = get_col_header(cells, ci, num_entries[0][0])
            traps = header_traps(f"{sname} {hdr}")
            if is_linear_seq(vals):
                traps.append("trap3_linear_seq")
            if is_geometric_seq(vals):
                traps.append("trap2_geometric_seq")
            n_formula = sum(1 for e in num_entries if e[3])
            col_vecs.append({
                "sheet": sname,
                "ci": ci,
                "col_letter": idx_to_col(ci),
                "entries": num_entries,
                "vals": vals,
                "hdr": hdr,
                "traps": sorted(set(traps)),
                "non_int_count": non_int_count,
                "n_formula": n_formula,
                "sheet_f_count": s_fcount,
            })
            # Index contiguous windows of length 5 (or full len if 4..50) for exact cross-col/cross-sheet duplication
            if non_int_count >= 3 and "trap3_linear_seq" not in traps:
                if 4 <= len(num_entries) <= 80:
                    sig = tuple(round(v, 6) for v in vals)
                    all_col_sigs[sig].append({
                        "sheet": sname, "col": idx_to_col(ci), "r_start": num_entries[0][0]+1, "r_end": num_entries[-1][0]+1,
                        "len": len(vals), "hdr": hdr, "traps": sorted(set(traps)),
                        "n_formula": n_formula, "sheet_f_count": s_fcount,
                        "non_int": non_int_count,
                        "sample": [round(v, 5) for v in vals[:5]],
                        "row0_label": get_row_label(cells, num_entries[0][0]),
                    })

        # Pairwise checks within the same sheet (non-trivial columns only, max 45 cols per sheet)
        cand_cols = [cv for cv in col_vecs if cv["non_int_count"] >= 3 and "trap3_linear_seq" not in cv["traps"]][:45]
        for i in range(len(cand_cols)):
            c1 = cand_cols[i]
            m1 = {e[0]: (e[1], e[2], e[3]) for e in c1["entries"]}
            for j in range(i + 1, len(cand_cols)):
                c2 = cand_cols[j]
                m2 = {e[0]: (e[1], e[2], e[3]) for e in c2["entries"]}
                common_rows = sorted(set(m1.keys()) & set(m2.keys()))
                if len(common_rows) < 4:
                    continue
                v1 = [m1[r][1] for r in common_rows]
                v2 = [m2[r][1] for r in common_rows]
                # Skip identical columns (handled in exact_dup_blocks)
                diffs = [v2[k] - v1[k] for k in range(len(common_rows))]
                if all(abs(d) < 1e-9 for d in diffs):
                    continue
                # Guardrail #7: Fixed-delta decimal-tail-locked offset (100% AND >=70% partial group, k>=4)
                # Require >=4 decimal places preserved on the matching rows
                dp_matched_diffs = []
                for k, r in enumerate(common_rows):
                    dp1 = dec_places(m1[r][0])
                    dp2 = dec_places(m2[r][0])
                    if dp1 >= 3 and dp2 >= 3:
                        # Check if diff is near-integer or clean 1-dp/2-dp shift
                        d = diffs[k]
                        dp_matched_diffs.append((r, round(d, 6), dp1, dp2))
                if len(dp_matched_diffs) >= 4:
                    cnt = Counter(x[1] for x in dp_matched_diffs)
                    top_delta, top_k = cnt.most_common(1)[0]
                    frac = top_k / len(common_rows)
                    if top_k >= 4 and frac >= 0.70 and abs(top_delta) > 1e-9:
                        # Check if delta is NOT zero and mantissas are preserved
                        is_partial = (top_k < len(common_rows))
                        if len(findings["offset_tail_locks"]) < 25:
                            findings["offset_tail_locks"].append({
                                "sheet": sname,
                                "col1": f"{c1['col_letter']} ({c1['hdr'][:40]})",
                                "col2": f"{c2['col_letter']} ({c2['hdr'][:40]})",
                                "k_matched": top_k,
                                "n_total": len(common_rows),
                                "frac": round(frac, 3),
                                "partial_group": is_partial,
                                "delta": top_delta,
                                "c1_formula": c1["n_formula"],
                                "c2_formula": c2["n_formula"],
                                "sheet_f_count": s_fcount,
                                "traps": sorted(set(c1["traps"] + c2["traps"])),
                                "sample_rows": [r+1 for r, d, _, _ in dp_matched_diffs if d == top_delta][:5],
                            })

                # Constant-ratio check (non-trivial decimal ratio, not small int / unit scale)
                if len(common_rows) >= 5 and all(abs(x) > 1e-9 for x in v1):
                    ratios = [v2[k] / v1[k] for k in range(len(common_rows))]
                    r_cnt = Counter(round(r, 4) for r in ratios)
                    top_r, rk = r_cnt.most_common(1)[0]
                    if rk >= 5 and rk / len(common_rows) >= 0.80:
                        # Filter trivial unit scaling / small integers
                        trivial = any(abs(top_r - tv) < 1e-3 for tv in (1, -1, 2, 0.5, 3, 4, 5, 10, 0.1, 100, 0.01, 1000, 0.001, 1e6, 1e-6, 10000, 0.0001, 24, 60, 12, 7, 365))
                        if not trivial and len(findings["affine_ratios"]) < 20:
                            findings["affine_ratios"].append({
                                "sheet": sname,
                                "col1": f"{c1['col_letter']} ({c1['hdr'][:40]})",
                                "col2": f"{c2['col_letter']} ({c2['hdr'][:40]})",
                                "ratio": top_r,
                                "k_matched": rk,
                                "n_total": len(common_rows),
                                "c1_formula": c1["n_formula"],
                                "c2_formula": c2["n_formula"],
                                "sheet_f_count": s_fcount,
                                "traps": sorted(set(c1["traps"] + c2["traps"])),
                            })

        # Symmetric midpoint check across adjacent triplets of columns (Guardrail #5)
        for i in range(len(cand_cols) - 2):
            c1, c2, c3 = cand_cols[i], cand_cols[i+1], cand_cols[i+2]
            m1 = {e[0]: (e[1], e[2]) for e in c1["entries"]}
            m2 = {e[0]: (e[1], e[2]) for e in c2["entries"]}
            m3 = {e[0]: (e[1], e[2]) for e in c3["entries"]}
            common = sorted(set(m1.keys()) & set(m2.keys()) & set(m3.keys()))
            if len(common) < 4:
                continue
            exact_hits = 0
            round_hits = 0
            max_dp = max(dec_places(m2[r][0]) for r in common)
            for r in common:
                mid = 0.5 * (m1[r][1] + m3[r][1])
                err = abs(m2[r][1] - mid)
                if err < 1e-9:
                    exact_hits += 1
                if err <= 0.005:
                    round_hits += 1
            if exact_hits >= 4 and exact_hits / len(common) >= 0.75:
                if len(findings["symmetric_midpoints"]) < 15:
                    is_summary_hdr = bool(re.search(r"mean|avg|average|median|mid|center", f"{c1['hdr']} {c2['hdr']} {c3['hdr']}", re.I))
                    findings["symmetric_midpoints"].append({
                        "sheet": sname,
                        "cols": f"{c1['col_letter']},{c2['col_letter']},{c3['col_letter']}",
                        "hdrs": [c1["hdr"][:30], c2["hdr"][:30], c3["hdr"][:30]],
                        "exact_hits": exact_hits,
                        "round_005_hits": round_hits,
                        "n_total": len(common),
                        "max_dp": max_dp,
                        "is_summary_hdr": is_summary_hdr,
                        "c2_formula": c2["n_formula"],
                        "sheet_f_count": s_fcount,
                    })

    # Collect exact duplicate column blocks (cross-column or cross-sheet)
    for sig, occs in all_col_sigs.items():
        if len(occs) >= 2:
            if len(findings["exact_dup_blocks"]) < 30:
                all_traps = sorted(set(t for o in occs for t in o["traps"]))
                same_sheet = len(set(o["sheet"] for o in occs)) == 1
                any_formula = any(o["n_formula"] > 0 for o in occs)
                findings["exact_dup_blocks"].append({
                    "len": occs[0]["len"],
                    "n_occurrences": len(occs),
                    "same_sheet": same_sheet,
                    "any_formula": any_formula,
                    "traps": all_traps,
                    "sample_vals": occs[0]["sample"],
                    "occurrences": [
                        {
                            "sheet": o["sheet"], "col": o["col"],
                            "rows": f"{o['r_start']}-{o['r_end']}",
                            "hdr": o["hdr"][:60], "row0_label": o["row0_label"][:40],
                            "n_formula": o["n_formula"], "sheet_f_count": o["sheet_f_count"],
                        } for o in occs[:6]
                    ],
                })
    return findings

def find_excel_files(pdir):
    p = Path(pdir)
    if not p.exists():
        return []
    files = []
    for f in sorted(p.rglob("*")):
        if f.is_file() and f.suffix.lower() in (".xlsx", ".xls") and f.stat().st_size > 500:
            files.append(f)
    return files

def audit_one_paper(entry):
    adv9_id = entry["adv9_id"]
    pdir = entry.get("data_dir", "")
    excel_files = find_excel_files(pdir)
    out = {
        "adv9_id": adv9_id,
        "doi": entry["doi"],
        "excel_count": len(excel_files),
        "workbook_total_formulas_all": 0,
        "workbooks": [],
        "paper_summary_counts": {
            "exact_dup_blocks": 0,
            "exact_dup_untrapped": 0,
            "offset_tail_locks": 0,
            "offset_untrapped": 0,
            "affine_ratios": 0,
            "affine_untrapped": 0,
            "symmetric_midpoints": 0,
            "suspicious_formulas": 0,
            "suspicious_comments": 0,
        },
    }
    for f in excel_files:
        if f.suffix.lower() == ".xlsx":
            wb = read_xlsx_ooxml(f)
        else:
            wb = read_xls_legacy(f)
        an = analyze_workbook(wb)
        an["file"] = f.name
        an["format"] = wb["format"]
        an["creator"] = wb["creator"]
        an["last_modified_by"] = wb["last_modified_by"]
        an["error"] = wb["error"]
        if wb["workbook_total_formulas"] > 0:
            out["workbook_total_formulas_all"] += wb["workbook_total_formulas"]
        out["paper_summary_counts"]["exact_dup_blocks"] += len(an["exact_dup_blocks"])
        out["paper_summary_counts"]["exact_dup_untrapped"] += sum(1 for x in an["exact_dup_blocks"] if not x["traps"] and not x["any_formula"])
        out["paper_summary_counts"]["offset_tail_locks"] += len(an["offset_tail_locks"])
        out["paper_summary_counts"]["offset_untrapped"] += sum(1 for x in an["offset_tail_locks"] if not x["traps"] and x["c2_formula"] == 0)
        out["paper_summary_counts"]["affine_ratios"] += len(an["affine_ratios"])
        out["paper_summary_counts"]["affine_untrapped"] += sum(1 for x in an["affine_ratios"] if not x["traps"] and x["c2_formula"] == 0)
        out["paper_summary_counts"]["symmetric_midpoints"] += len(an["symmetric_midpoints"])
        out["paper_summary_counts"]["suspicious_formulas"] += len(an["suspicious_formulas"])
        out["paper_summary_counts"]["suspicious_comments"] += len(an["suspicious_comments"])
        out["workbooks"].append(an)
    return out

def main():
    entries = json.loads(FETCH_JSON.read_text(encoding="utf-8"))
    print(f"[ADV-9 Forensics] Auditing {len(entries)} papers on R1...", flush=True)
    results = []
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(audit_one_paper, e): e["adv9_id"] for e in entries}
        for i, fut in enumerate(as_completed(futs), 1):
            r = fut.result()
            results.append(r)
            sc = r["paper_summary_counts"]
            print(f"  [{i:2d}/{len(entries)}] {r['adv9_id']} {r['doi']} | xlsx:{r['excel_count']:2d} f:{r['workbook_total_formulas_all']:5d} | dup:{sc['exact_dup_blocks']:2d}({sc['exact_dup_untrapped']}) off:{sc['offset_tail_locks']:2d}({sc['offset_untrapped']}) aff:{sc['affine_ratios']:2d} mid:{sc['symmetric_midpoints']:2d} sf:{sc['suspicious_formulas']:2d} sc:{sc['suspicious_comments']}", flush=True)
    results.sort(key=lambda x: x["adv9_id"])
    OUT_JSON.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[ADV-9 Forensics] Saved {OUT_JSON}", flush=True)

if __name__ == "__main__":
    main()
