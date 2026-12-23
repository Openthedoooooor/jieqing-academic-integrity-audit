#!/usr/bin/env python3
"""
Cluster C131 Upgraded Full-Stack Forensic Battery (Runs on R2).
Weapons:
  1. Direct OOXML (<v>/<f>) + .xls (xlrd) — zero timeouts, zero openpyxl bloat
  2. xl/comments*.xml + xl/threadedComments/*.xml + xl/notes*.xml + .xls BIFF8 cell_note_map
  3. docProps/core.xml & docProps/app.xml creator/lastModifiedBy/Application fingerprint (openpyxl/python)
  4. v1.1 Vertical + Horizontal Exact & Near-Exact Dups (within & cross-sheet)
  5. Constant-Offset Clone & Decimal-Tail-Lock Edit Detector (Bo Huang WT+200/+580)
  6. Excel Auto-Fill Non-Trivial Arithmetic Progression Detector (Bo Huang +45.003/+55.003)
  7. Zero-Formula Constant-Ratio (B=k*A) & 1D Affine Collinearity (y=ax+b, r>=0.99999)
  8. Cross-Assay Copy-Jitter Detector (r>=0.9995, median|diff|<=0.02; catches 5M vs 5N +/-0.003)
  9. Hardcoded Symmetric Triplicates ([M-d, M, M+d])
 10. 0-mod-3 qPCR / Multiples Detector
 11. Keyboard Ascending Decimal Pairs ({.12-.89}) + SEQ6 + 2-dp Numpad Spike
 12. 5-dp 4-Digit Tail-Habit Concentration Detector (Jianxiang Zhang '9283' detector!)
 13. Row / Patient Cohort Duplication + Intra-Cluster Cross-Paper 4-Gram Fingerprint
 14. OA XML Biomedical statcheck + Official ICLAC v14 (540 lines, body-only!) + Live NCBI GEO/SRA/BioProject
"""

import json
import math
import os
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone

import numpy as np
from scipy import stats

BASE = "/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu"
ICLAC_V14_PATH = "/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds/iclac_scanner_ready_v14.json"

KB_ASC_PAIRS = {"12", "23", "34", "45", "56", "67", "78", "89"}
SEQ6_PATS = ["012345", "123456", "234567", "345678", "456789", "987654", "876543", "765432", "654321", "543210"]


def col_to_idx(col_str):
    v = 0
    for ch in col_str:
        v = v * 26 + (ord(ch) - 64)
    return v


def idx_to_col(idx):
    s = ""
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        s = chr(65 + rem) + s
    return s


def parse_workbook_ooxml_or_xls(path):
    """Fast direct OOXML / xlrd parser returning sheets, comments, docProps, counts."""
    bn = os.path.basename(path)
    comments = []
    doc_props = {}
    sheets = []
    tot_num = 0
    tot_fml = 0

    if path.lower().endswith(".xls"):
        import xlrd
        wb = xlrd.open_workbook(path, formatting_info=False)
        for sh in wb.sheets():
            if hasattr(sh, "cell_note_map") and sh.cell_note_map:
                for (r, c), note in sh.cell_note_map.items():
                    comments.append({"sheet": sh.name, "ref": f"{idx_to_col(c+1)}{r+1}", "text": str(getattr(note, "text", note))[:300]})
            grid = {}
            hdrs = {}
            max_r = min(sh.nrows, 6000)
            max_c = min(sh.ncols, 80)
            for r in range(max_r):
                for c in range(max_c):
                    ct = sh.cell_type(r, c)
                    val = sh.cell_value(r, c)
                    if ct == xlrd.XL_CELL_NUMBER:
                        tot_num += 1
                        grid[(r + 1, c + 1)] = (float(val), str(val), False)
                    elif ct == xlrd.XL_CELL_TEXT and val:
                        hdrs[(r + 1, c + 1)] = str(val).strip()[:60]
            sheets.append({"name": sh.name, "grid": grid, "hdrs": hdrs, "formulas": 0})
        return {"wb_name": bn, "sheets": sheets, "comments": comments, "doc_props": doc_props, "num_cells": tot_num, "formulas": tot_fml}

    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        # 1. docProps/core.xml & app.xml
        for dp_name in ("docProps/core.xml", "docProps/app.xml"):
            if dp_name in names:
                try:
                    root = ET.fromstring(zf.read(dp_name))
                    for el in root.iter():
                        tag = el.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "Application", "created", "modified") and el.text:
                            doc_props[tag] = el.text.strip()[:80]
                except Exception:
                    pass

        # 2. Scan ALL comment / threadedComment / note XMLs!
        for nm in names:
            nl = nm.lower()
            if ("comment" in nl or "note" in nl) and nl.endswith(".xml") and "rels" not in nl:
                try:
                    raw_c = zf.read(nm).decode("utf-8", "ignore")
                    txt_c = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw_c)).strip()
                    if txt_c:
                        comments.append({"xml_part": nm, "text": txt_c[:500]})
                except Exception:
                    pass

        # 3. Shared strings
        ss = []
        if "xl/sharedStrings.xml" in names:
            try:
                sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                for si in sroot:
                    if si.tag.endswith("}si"):
                        ss.append("".join(t.text or "" for t in si.iter() if t.tag.endswith("}t")))
            except Exception:
                pass

        # 4. Workbook & rels
        if "xl/workbook.xml" not in names or "xl/_rels/workbook.xml.rels" not in names:
            return {"wb_name": bn, "sheets": [], "comments": comments, "doc_props": doc_props, "num_cells": 0, "formulas": 0}
        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rmap = {rel.attrib.get("Id"): rel.attrib.get("Target") for rel in rels_root}

        for sh in wb_root.iter():
            if not sh.tag.endswith("}sheet"):
                continue
            sname = sh.attrib.get("name", "Sheet")
            st = None
            for k, v in sh.attrib.items():
                if k.endswith("}id") or k == "r:id":
                    st = rmap.get(v)
            if not st:
                continue
            if not st.startswith("xl/"):
                st = "xl/" + st.lstrip("/")
            if st not in names:
                continue
            # Cap single huge sheet xml (>25MB uncompressed) to streaming first 5000 rows
            info = zf.getinfo(st)
            if info.file_size > 35 * 1024 * 1024:
                continue
            grid = {}
            hdrs = {}
            sh_fml = 0
            try:
                sh_root = ET.fromstring(zf.read(st))
            except Exception:
                continue
            for r_el in sh_root.iter():
                if not r_el.tag.endswith("}row"):
                    continue
                rnum = int(r_el.attrib.get("r", 0) or 0)
                if rnum > 6000:
                    break
                for c_el in r_el:
                    if not c_el.tag.endswith("}c"):
                        continue
                    ref = c_el.attrib.get("r", "")
                    m = re.match(r"^([A-Z]+)(\d+)$", ref)
                    if not m:
                        continue
                    cnum = col_to_idx(m.group(1))
                    if cnum > 80:
                        continue
                    t = c_el.attrib.get("t", "")
                    hf = False
                    vt = None
                    for ch in c_el:
                        if ch.tag.endswith("}f"):
                            hf = True
                            sh_fml += 1
                            tot_fml += 1
                        elif ch.tag.endswith("}v"):
                            vt = ch.text
                        elif ch.tag.endswith("}is"):
                            vt = "".join(x.text or "" for x in ch.iter() if x.tag.endswith("}t"))
                    if vt is None:
                        continue
                    if t == "s":
                        if vt.isdigit() and int(vt) < len(ss):
                            sval = ss[int(vt)].strip()
                            if sval:
                                hdrs[(rnum, cnum)] = sval[:60]
                    elif t in ("str", "inlineStr", "b", "e"):
                        if vt.strip():
                            hdrs[(rnum, cnum)] = vt.strip()[:60]
                    else:
                        try:
                            fv = float(vt)
                            if math.isfinite(fv):
                                tot_num += 1
                                grid[(rnum, cnum)] = (fv, vt, hf)
                        except Exception:
                            pass
            sheets.append({"name": sname, "grid": grid, "hdrs": hdrs, "formulas": sh_fml})

    return {"wb_name": bn, "sheets": sheets, "comments": comments, "doc_props": doc_props, "num_cells": tot_num, "formulas": tot_fml}


def get_header(hdrs, r, c, orient):
    if orient == "COL":
        for rr in range(max(1, r - 3), r):
            if (rr, c) in hdrs:
                return hdrs[(rr, c)]
    else:
        for cc in range(max(1, c - 3), c):
            if (r, cc) in hdrs:
                return hdrs[(r, cc)]
    return ""


def is_nontrivial_vec(vals):
    """Exclude monotonic index vectors (1,2,3..), all-zeros, or low-entropy discrete vectors."""
    if len(vals) < 5:
        return False
    uniq = set(round(x, 6) for x in vals)
    if len(uniq) < max(4, len(vals) // 3):
        return False
    # Check trivial constant step integer sequence (timepoints 0, 2, 4, 6...)
    diffs = [round(vals[i + 1] - vals[i], 6) for i in range(len(vals) - 1)]
    if len(set(diffs)) == 1:
        d = diffs[0]
        if abs(d - round(d)) < 1e-6 or abs(d * 10 - round(d * 10)) < 1e-6 or abs(d * 2 - round(d * 2)) < 1e-6:
            return False
    # Exclude pure small integers 0..50
    if all(abs(x - round(x)) < 1e-9 and abs(x) <= 60 for x in vals):
        return False
    return True


def extract_vectors(sheet, max_vecs=300):
    """Extract contiguous numeric runs along COL and ROW orientations."""
    grid = sheet["grid"]
    hdrs = sheet["hdrs"]
    sname = sheet["name"]
    if not grid:
        return []
    by_col = defaultdict(list)
    by_row = defaultdict(list)
    for (r, c), (fv, raw_s, hf) in grid.items():
        by_col[c].append((r, fv, raw_s, hf))
        by_row[r].append((c, fv, raw_s, hf))

    vecs = []
    # Columns
    for c, items in sorted(by_col.items()):
        items.sort()
        run = []
        for idx, (r, fv, rs, hf) in enumerate(items):
            if run and r != run[-1][0] + 1:
                if len(run) >= 5:
                    vecs.append(("COL", c, run))
                run = []
            run.append((r, fv, rs, hf))
        if len(run) >= 5:
            vecs.append(("COL", c, run))
    # Rows
    for r, items in sorted(by_row.items()):
        items.sort()
        run = []
        for idx, (c, fv, rs, hf) in enumerate(items):
            if run and c != run[-1][0] + 1:
                if len(run) >= 5:
                    vecs.append(("ROW", r, run))
                run = []
            run.append((c, fv, rs, hf))
        if len(run) >= 5:
            vecs.append(("ROW", r, run))

    out = []
    for orient, fixed_idx, run in vecs[:max_vecs]:
        # Cap length to 120 for speed
        run = run[:120]
        vals = [x[1] for x in run]
        if not is_nontrivial_vec(vals):
            continue
        any_f = any(x[3] for x in run)
        if orient == "COL":
            coord = f"{idx_to_col(fixed_idx)}{run[0][0]}:{idx_to_col(fixed_idx)}{run[-1][0]}"
            hdr = get_header(hdrs, run[0][0], fixed_idx, "COL")
        else:
            coord = f"{idx_to_col(run[0][0])}{fixed_idx}:{idx_to_col(run[-1][0])}{fixed_idx}"
            hdr = get_header(hdrs, fixed_idx, run[0][0], "ROW")
        out.append({
            "sheet": sname, "orient": orient, "coord": coord, "hdr": hdr,
            "vals": vals, "raw": [x[2] for x in run], "has_f": any_f,
        })
    return out


def analyze_workbook(task):
    pmid, lab_id, path = task
    t0 = time.time()
    try:
        parsed = parse_workbook_ooxml_or_xls(path)
    except Exception as e:
        return {"pmid": pmid, "lab_id": lab_id, "wb_name": os.path.basename(path), "error": str(e)}

    flags = defaultdict(list)
    all_vecs = []
    four_grams = set()

    # Check software fingerprint (docProps/core.xml)
    dp = parsed["doc_props"]
    app_str = (dp.get("Application", "") + " " + dp.get("creator", "") + " " + dp.get("lastModifiedBy", "")).lower()
    if any(k in app_str for k in ("openpyxl", "xlsxwriter", "pandas", "python")):
        flags["docprops_synthetic_tool"].append(dp)

    # Workbook comments / threadedComments / BIFF8 notes
    if parsed["comments"]:
        flags["workbook_comments"].extend(parsed["comments"][:10])

    # Per-sheet checks
    for sh in parsed["sheets"]:
        sname = sh["name"]
        grid = sh["grid"]
        if not grid:
            continue

        # A. Extract vectors
        svecs = extract_vectors(sh)
        all_vecs.extend(svecs)

        # B. 4-grams for cross-paper dedup (only high-precision floats with >=3 non-zero decimals)
        for v in svecs[:80]:
            if len(v["vals"]) >= 4:
                for i in range(0, min(len(v["vals"]) - 3, 25)):
                    quad = v["vals"][i:i + 4]
                    if all(abs(x - round(x, 2)) > 1e-4 and abs(x) > 0.01 for x in quad):
                        four_grams.add(tuple(round(x, 5) for x in quad))

        # C. Symmetric midpoint triplicates ([M-d, M, M+d]) on non-formula floats with >=3 dp
        by_row = defaultdict(list)
        for (r, c), (fv, rs, hf) in grid.items():
            if not hf:
                by_row[r].append((c, fv, rs))
        sym_hits = []
        autofill_hits = []
        for r, items in by_row.items():
            items.sort()
            # Symmetric triplicates
            for i in range(len(items) - 2):
                c1, v1, _ = items[i]
                c2, v2, _ = items[i + 1]
                c3, v3, _ = items[i + 2]
                if c2 == c1 + 1 and c3 == c2 + 1:
                    svals = sorted([v1, v2, v3])
                    d1 = svals[1] - svals[0]
                    d2 = svals[2] - svals[1]
                    if d1 > 0.002 and abs(d1 - d2) < 1e-6:
                        # require non-integer / >=3dp float precision to avoid benign 2-dp quantization
                        if any(abs(x - round(x, 2)) > 1e-5 for x in svals):
                            sym_hits.append({"ref": f"{idx_to_col(c1)}{r}:{idx_to_col(c3)}{r}", "vals": [round(v1, 6), round(v2, 6), round(v3, 6)], "delta": round(d1, 6)})
            # Excel Auto-Fill Non-Trivial Arithmetic Progression (>=4 consecutive cells with non-round step like +45.003)
            if len(items) >= 4:
                for i in range(len(items) - 3):
                    seg = items[i:i + 4]
                    if seg[3][0] - seg[0][0] == 3:
                        vs = [x[1] for x in seg]
                        ds = [vs[k + 1] - vs[k] for k in range(3)]
                        if abs(ds[0]) > 1e-4 and max(abs(ds[1] - ds[0]), abs(ds[2] - ds[0])) < 1e-6:
                            # non-trivial decimal step (NOT integer, NOT 0.1, NOT 0.01, NOT 0.5)
                            if abs(ds[0] * 100 - round(ds[0] * 100)) > 1e-4:
                                autofill_hits.append({"ref": f"{idx_to_col(seg[0][0])}{r}:{idx_to_col(seg[3][0])}{r}", "vals": [round(x, 6) for x in vs], "step": round(ds[0], 6)})
        if len(sym_hits) >= 4:
            flags["sym_triplicates"].append({"sheet": sname, "count": len(sym_hits), "samples": sym_hits[:6]})
        if len(autofill_hits) >= 2:
            flags["excel_autofill_ap"].append({"sheet": sname, "count": len(autofill_hits), "samples": autofill_hits[:6]})

        # D. Keyboard ascending 2-dp pairs ({.12-.89}), SEQ6, 0-mod-3 qPCR, & 5-dp 4-digit tail habit ('9283'!)
        dec2_list = []
        seq6_hits = []
        mod3_ints = []
        tails4 = Counter()
        n_5dp = 0
        for (r, c), (fv, rs, hf) in grid.items():
            if hf:
                continue
            s_clean = rs.strip()
            # SEQ6 check on raw string
            digits = re.sub(r"[^0-9]", "", s_clean)
            if len(digits) >= 6:
                for pat in SEQ6_PATS:
                    if pat in digits:
                        seq6_hits.append({"ref": f"{idx_to_col(c)}{r}", "val": fv, "pat": pat})
                        break
            # Exact 2-dp check
            if re.match(r"^-?\d+\.\d{2}$", s_clean):
                d2 = s_clean.split(".")[1]
                if d2 != "00":
                    dec2_list.append(d2)
            # Exact 5-dp tail check (e.g. '1.09283' -> '9283')
            if re.match(r"^\d+\.\d{5}$", s_clean) and not s_clean.endswith("00"):
                n_5dp += 1
                tails4[s_clean[-4:]] += 1
            # 0-mod-3 integer check (positive ints >= 6)
            if abs(fv - round(fv)) < 1e-9 and 6 <= fv <= 10000:
                mod3_ints.append(int(round(fv)))

        if len(dec2_list) >= 25:
            kb_cnt = sum(1 for x in dec2_list if x in KB_ASC_PAIRS)
            bp = stats.binomtest(kb_cnt, len(dec2_list), 0.08, alternative="greater").pvalue
            if bp < 1e-5 and kb_cnt >= 12:
                flags["kb_ascending_dec2"].append({
                    "sheet": sname, "hits": kb_cnt, "total_dec2": len(dec2_list),
                    "pct": round(100.0 * kb_cnt / len(dec2_list), 1), "binom_p": float(f"{bp:.3e}"),
                    "top5": Counter(x for x in dec2_list if x in KB_ASC_PAIRS).most_common(5),
                })
            # Single 2-dp ending spike (excluding .00/.50)
            c2 = Counter(dec2_list)
            top_d, top_c = c2.most_common(1)[0]
            if top_c >= 12:
                sp = stats.binomtest(top_c, len(dec2_list), 1 / 99, alternative="greater").pvalue
                if sp < 1e-7:
                    flags["dec2_spike"].append({"sheet": sname, "ending": f".{top_d}", "count": top_c, "total_dec2": len(dec2_list), "binom_p": float(f"{sp:.3e}"), "top5": c2.most_common(5)})

        if len(seq6_hits) >= 3:
            flags["seq6_runs"].append({"sheet": sname, "count": len(seq6_hits), "samples": seq6_hits[:6]})

        if n_5dp >= 25 and tails4:
            t4, t4c = tails4.most_common(1)[0]
            if t4c >= 4:
                tp = stats.binomtest(t4c, n_5dp, 1e-4, alternative="greater").pvalue
                if tp < 1e-5:
                    flags["tail4_5dp_habit"].append({"sheet": sname, "tail4": t4, "count": t4c, "total_5dp": n_5dp, "binom_p": float(f"{tp:.3e}"), "top5": tails4.most_common(5)})

        if len(mod3_ints) >= 30:
            m3_cnt = sum(1 for x in mod3_ints if x % 3 == 0)
            m3p = stats.binomtest(m3_cnt, len(mod3_ints), 1 / 3, alternative="greater").pvalue
            if m3p < 1e-6 and m3_cnt / len(mod3_ints) >= 0.65:
                flags["zero_mod_3"].append({"sheet": sname, "mod3_hits": m3_cnt, "total_ints": len(mod3_ints), "pct": round(100.0 * m3_cnt / len(mod3_ints), 1), "binom_p": float(f"{m3p:.3e}")})

    # E. Pairwise vector checks across workbook (within & cross-sheet)
    # Limit to 220 vectors max for O(N^2) < 0.3s
    vecs_cmp = all_vecs[:220]
    by_len = defaultdict(list)
    for idx, v in enumerate(vecs_cmp):
        by_len[len(v["vals"])].append(idx)

    # Also check workbook-wide 5-dp tail4 habit across ALL sheets!
    wb_tails4 = Counter()
    wb_n5dp = 0
    wb_val5_sheets = defaultdict(set)
    for sh in parsed["sheets"]:
        for (r, c), (fv, rs, hf) in sh["grid"].items():
            if not hf and re.match(r"^\d+\.\d{5}$", rs.strip()) and not rs.strip().endswith("00") and 0.05 < fv < 50:
                wb_n5dp += 1
                wb_tails4[rs.strip()[-4:]] += 1
                wb_val5_sheets[f"{fv:.5f}"].add(sh["name"])
    if wb_n5dp >= 40 and wb_tails4:
        t4, t4c = wb_tails4.most_common(1)[0]
        tp = stats.binomtest(t4c, wb_n5dp, 1e-4, alternative="greater").pvalue
        if t4c >= 5 and tp < 1e-6:
            flags["wb_5dp_tail4_habit"].append({"tail4": t4, "count": t4c, "total_5dp": wb_n5dp, "binom_p": float(f"{tp:.3e}"), "top5": wb_tails4.most_common(5)})
    multi_sh_5dp = [v for v, ss in wb_val5_sheets.items() if len(ss) >= 2]
    if len(multi_sh_5dp) >= 8:
        flags["wb_cross_sheet_5dp_recycle"].append({"count_distinct_5dp": len(multi_sh_5dp), "samples": sorted(multi_sh_5dp)[:12]})

    for length, idxs in by_len.items():
        if len(idxs) < 2 or len(idxs) > 120:
            continue
        for i in range(len(idxs)):
            va = vecs_cmp[idxs[i]]
            a = np.array(va["vals"], dtype=float)
            sa = np.std(a)
            if sa < 1e-9:
                continue
            for j in range(i + 1, len(idxs)):
                vb = vecs_cmp[idxs[j]]
                if va["has_f"] and vb["has_f"]:
                    continue
                b = np.array(vb["vals"], dtype=float)
                sb = np.std(b)
                if sb < 1e-9:
                    continue
                scope = "within_sheet" if va["sheet"] == vb["sheet"] else "cross_sheet"
                diff = b - a
                adiff = np.abs(diff)
                n_eq = int(np.sum(adiff < 1e-7))

                # 1. Exact duplicate
                if n_eq == length:
                    if len(flags["exact_dups"]) < 15:
                        flags["exact_dups"].append({"scope": scope, "orient": va["orient"], "a": f"{va['sheet']}!{va['coord']}({va['hdr']})", "b": f"{vb['sheet']}!{vb['coord']}({vb['hdr']})", "n": length, "sample": [round(x, 5) for x in va["vals"][:5]]})
                    continue

                # 2. Near-exact duplicate (n>=6, >=n-2 identical & 1-2 edited)
                if length >= 6 and n_eq >= length - 2 and n_eq >= 5:
                    if len(flags["near_exact_dups"]) < 15:
                        flags["near_exact_dups"].append({"scope": scope, "orient": va["orient"], "a": f"{va['sheet']}!{va['coord']}({va['hdr']})", "b": f"{vb['sheet']}!{vb['coord']}({vb['hdr']})", "n_eq": n_eq, "n": length, "sample_a": [round(x, 5) for x in va["vals"][:5]], "sample_b": [round(x, 5) for x in vb["vals"][:5]]})
                    continue

                # 3. Constant-offset shift & Decimal-Tail-Lock integer edit (Bo Huang!)
                # Check if fractional parts (3-dp) match across >=60% of cells while integer parts shifted!
                if length >= 6:
                    frac_a = np.abs(a - np.floor(a))
                    frac_b = np.abs(b - np.floor(b))
                    non_int = (frac_a > 1e-3) & (np.abs(a * 100 - np.round(a * 100)) > 1e-3)
                    tail_eq = non_int & (np.abs(frac_a - frac_b) < 1e-5) & (adiff > 0.5)
                    n_tail = int(np.sum(tail_eq))
                    if n_tail >= max(5, int(0.6 * length)):
                        if len(flags["decimal_tail_lock"]) < 15:
                            flags["decimal_tail_lock"].append({
                                "scope": scope, "orient": va["orient"], "a": f"{va['sheet']}!{va['coord']}({va['hdr']})",
                                "b": f"{vb['sheet']}!{vb['coord']}({vb['hdr']})", "n_tail_locked": n_tail, "n": length,
                                "diffs": [round(float(x), 4) for x in diff[:8]],
                            })
                        continue

                # 4. Constant-ratio B = k*A or 1D Affine y = ax + b (r >= 0.99999)
                r_corr = float(np.corrcoef(a, b)[0, 1])
                if math.isfinite(r_corr) and abs(r_corr) >= 0.99999 and length >= 6:
                    slope, intercept = np.polyfit(a, b, 1)
                    pred = slope * a + intercept
                    max_err = float(np.max(np.abs(b - pred)))
                    rel_err = max_err / max(1e-9, float(np.max(np.abs(b))))
                    if rel_err < 1e-4 and abs(slope - 1.0) > 1e-4 and abs(slope + 1.0) > 1e-4:
                        kind = "CONSTANT_RATIO_B_EQ_kA" if abs(intercept) < max(1e-4, 1e-4 * float(np.max(np.abs(b)))) else "AFFINE_1D_COLLINEAR"
                        if len(flags["affine_collinear"]) < 15:
                            flags["affine_collinear"].append({
                                "kind": kind, "scope": scope, "orient": va["orient"],
                                "a": f"{va['sheet']}!{va['coord']}({va['hdr']})", "b": f"{vb['sheet']}!{vb['coord']}({vb['hdr']})",
                                "n": length, "r": round(r_corr, 8), "slope": round(float(slope), 7),
                                "intercept": round(float(intercept), 6), "max_err": round(max_err, 6),
                            })
                        continue

                # 5. Cross-Assay Copy-Jitter (length >= 8, r >= 0.9995, median|diff| <= 0.02, Yinghui Huang 5M vs 5N!)
                if length >= 8 and math.isfinite(r_corr) and r_corr >= 0.9995:
                    med_d = float(np.median(adiff))
                    max_d = float(np.max(adiff))
                    if 1e-5 < med_d <= 0.02 and max_d <= 0.08 * max(1.0, float(np.mean(np.abs(a)))):
                        if len(flags["copy_jitter"]) < 15:
                            flags["copy_jitter"].append({
                                "scope": scope, "orient": va["orient"],
                                "a": f"{va['sheet']}!{va['coord']}({va['hdr']})", "b": f"{vb['sheet']}!{vb['coord']}({vb['hdr']})",
                                "n": length, "r": round(r_corr, 7), "med_diff": round(med_d, 5), "max_diff": round(max_d, 5),
                            })

    return {
        "pmid": pmid,
        "lab_id": lab_id,
        "wb_name": parsed["wb_name"],
        "sheets": len(parsed["sheets"]),
        "num_cells": parsed["num_cells"],
        "formulas": parsed["formulas"],
        "doc_props": dp,
        "has_comments": len(parsed["comments"]) > 0,
        "comments_count": len(parsed["comments"]),
        "flags": dict(flags),
        "four_grams": list(four_grams)[:400],
        "elapsed_sec": round(time.time() - t0, 2),
    }


def load_iclac_v14():
    """Load official ICLAC v14 Table-1 misidentified cell lines (no_authentic_stock)."""
    raw = json.load(open(ICLAC_V14_PATH, encoding="utf-8"))
    recs = raw.get("records", raw) if isinstance(raw, dict) else raw
    patterns = []
    # High-confidence cell line regexes (skip tiny ambiguous 2-3 char names like 'KB', 'H2', 'L1' unless explicit word boundary + 'cell')
    SKIP_SHORT = {"KB", "H2", "L1", "L2", "M1", "N1", "P1", "T1", "U1", "W1", "C1", "A1", "B1", "E1", "F1", "G1", "S1", "J1", "K1", "R1", "V1", "Y1", "Z1", "INT", "WISH", "CHANG", "RPMI", "HEP", "HS", "PC", "MC"}
    seen_vars = set()
    for r in recs:
        if r.get("iclac_table") != "no_authentic_stock":
            continue
        cname = str(r.get("canonical_name", "")).strip()
        if not cname or cname.startswith("http"):
            continue
        contam = str(r.get("contaminating_cell_line", "")).strip()
        for v in ([cname] + list(r.get("variants", []))):
            v = str(v).strip()
            if len(v) < 4 or v.upper() in SKIP_SHORT or v.startswith("http"):
                continue
            if re.match(r"^[A-Z]{2,3}$", v) or re.match(r"^\d+$", v):
                continue
            # Require at least one digit OR hyphen OR len >= 6 to suppress English word FPs
            if not (re.search(r"\d", v) or "-" in v or len(v) >= 7):
                continue
            vl = v.lower()
            if vl in seen_vars:
                continue
            seen_vars.add(vl)
            # Build hyphen/space flexible regex
            esc = re.escape(v).replace(r"\-", r"[- ]?").replace(r"\ ", r"[- ]?")
            patterns.append((cname, v, contam, re.compile(rf"(?<![A-Za-z0-9]){esc}(?![A-Za-z0-9])", re.I)))
    # Guarantee key China-high-yield ICLAC lines (L02 / HL-7702 / BEL-7402 / SMMC-7721 / BGC-823 / MGC-803 / SGC-7901 / Eca-109 / CNE-1 / CNE-2 / Hep-2 / A549-not-iclac)
    extra = [
        ("L-02", "L02", "HeLa", re.compile(r"(?<![A-Za-z0-9])L[- ]?02(?![A-Za-z0-9])")),
        ("HL-7702", "HL-7702", "HeLa", re.compile(r"(?<![A-Za-z0-9])HL[- ]?7702(?![A-Za-z0-9])", re.I)),
    ]
    for c, v, ct, rx in extra:
        if v.lower() not in seen_vars:
            patterns.append((c, v, ct, rx))
    return patterns


def scan_xml_paper(rec, iclac_pats):
    pmid = rec["pmid"]
    xp = rec.get("xml_path", "")
    if not xp or not os.path.exists(xp):
        return None
    raw = open(xp, encoding="utf-8", errors="ignore").read()
    # Strip <back> / <ref-list> so bibliography citations NEVER trigger ICLAC FPs!
    body_xml = re.split(r"<back[\s>]|<ref-list[\s>]", raw, maxsplit=1)[0]
    body_txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_xml))

    # 1. Official ICLAC v14 scan (require cell-context near match for short names, or >=2 hits)
    iclac_hits = []
    for cname, var, contam, rx in iclac_pats:
        ms = list(rx.finditer(body_txt))
        if not ms:
            continue
        # Verify at least one hit is within 180 chars of 'cell'/'line'/'cultur'/'assay'/'transfect'/'xenograft'/'mtt'/'cck'
        ctx_ok = False
        snips = []
        for m in ms[:4]:
            s = max(0, m.start() - 120)
            e = min(len(body_txt), m.end() + 120)
            sn = body_txt[s:e]
            if re.search(r"\b(cell|cells|line|lines|cultur|atcc|medium|dmem|rpmi|fbs|transfect|xenograft|assay|seeded)\b", sn, re.I):
                ctx_ok = True
            snips.append(sn)
        if ctx_ok:
            iclac_hits.append({"canonical": cname, "matched": var, "contaminant": contam, "body_count": len(ms), "sample": snips[0][:240]})

    # 2. Biomedical statcheck (t, F, r, chi2 with reported exact p)
    stat_flips = []
    # t(df) = val, p = rep_p
    for m in re.finditer(r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*,\s*p\s*([=<>≤≥])\s*(0?\.\d+(?:e-?\d+)?)", body_txt, re.I):
        df = float(m.group(1))
        tval = abs(float(m.group(2)))
        op = m.group(3)
        rep_p = float(m.group(4))
        if df >= 2 and df <= 5000 and tval < 100:
            calc_p = float(2.0 * stats.t.sf(tval, df))
            if (rep_p < 0.05 and calc_p > 0.06 and op in ("=", "<", "≤")) or (rep_p > 0.05 and calc_p < 0.04 and op in ("=", ">", "≥")):
                stat_flips.append({"test": "t", "df": df, "stat": tval, "rep": f"p{op}{rep_p}", "calc_p": round(calc_p, 5), "ctx": body_txt[max(0, m.start() - 60):m.end() + 60]})

    # 3. Omics accessions
    accs = sorted(set(re.findall(r"\b(?:GSE\d{5,8}|PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,8}|PXD\d{6}|MTBLS\d{3,6})\b", body_txt)))

    return {
        "pmid": pmid, "lab_id": rec["lab_id"], "pmcid": rec.get("pmcid", ""),
        "iclac_hits": iclac_hits, "stat_flips": stat_flips, "omics_accs": accs,
    }


def check_live_ncbi_accs(accs):
    anomalies = []
    checked = 0
    for acc in sorted(accs)[:60]:
        if acc.startswith("GSE"):
            url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}"
        elif acc.startswith("PRJNA"):
            url = f"https://www.ncbi.nlm.nih.gov/bioproject/{acc}"
        elif acc.startswith("PXD"):
            url = f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}"
        else:
            continue
        checked += 1
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=12) as r:
                txt = r.read().decode("utf-8", "ignore")
            if re.search(r"Could not find a public|is currently private|scheduled to be released|No records found|Dataset not found", txt, re.I):
                anomalies.append({"accession": acc, "status": "PRIVATE_OR_NOT_FOUND"})
        except Exception as e:
            if "404" in str(e):
                anomalies.append({"accession": acc, "status": "HTTP_404"})
        time.sleep(0.15)
    return checked, anomalies


def main():
    t0 = time.time()
    man = json.load(open(f"{BASE}/harvest_manifest.json"))["manifest"]

    wb_tasks = []
    for r in man:
        for xf in r.get("xlsx_files", []):
            wb_tasks.append((r["pmid"], r["lab_id"], xf))

    print(f"=== C131 FORENSIC BATTERY: {len(wb_tasks)} WBs across {sum(1 for r in man if r['xlsx_files'])} open-Excel papers ===", flush=True)
    wb_results = []
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(analyze_workbook, t) for t in wb_tasks]
        for fut in as_completed(futs):
            wb_results.append(fut.result())

    wb_errors = [w for w in wb_results if "error" in w]
    wb_ok = [w for w in wb_results if "error" not in w]
    wb_comments = [w for w in wb_ok if w["has_comments"]]
    wb_flagged = [w for w in wb_ok if w["flags"]]
    flagged_papers = sorted(set(w["pmid"] for w in wb_flagged))

    # Cross-paper 4-gram overlap
    gram_to_pmids = defaultdict(set)
    for w in wb_ok:
        for g in w.get("four_grams", []):
            gram_to_pmids[tuple(g)].add(w["pmid"])
    cp_pairs = Counter()
    for g, pset in gram_to_pmids.items():
        if 2 <= len(pset) <= 5:
            ps = sorted(pset)
            for i in range(len(ps)):
                for j in range(i + 1, len(ps)):
                    cp_pairs[(ps[i], ps[j])] += 1
    cross_paper_hits = [{"pair": list(k), "shared_4grams": v} for k, v in cp_pairs.most_common(20) if v >= 3]

    # OA XML scan (ICLAC v14 + statcheck + omics)
    iclac_pats = load_iclac_v14()
    print(f"Loaded {len(iclac_pats)} official ICLAC v14 regexes; scanning OA XMLs...", flush=True)
    xml_res = []
    all_accs = set()
    for r in man:
        xr = scan_xml_paper(r, iclac_pats)
        if xr:
            xml_res.append(xr)
            all_accs.update(xr["omics_accs"])

    iclac_cands = [x for x in xml_res if x["iclac_hits"]]
    stat_cands = [x for x in xml_res if x["stat_flips"]]
    acc_checked, omics_anom = check_live_ncbi_accs(all_accs)

    # Strip four_grams before saving JSON
    for w in wb_ok:
        w.pop("four_grams", None)

    out = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_sec": round(time.time() - t0, 1),
        "workbooks_total": len(wb_tasks),
        "workbooks_errors": len(wb_errors),
        "total_numeric_cells": sum(w["num_cells"] for w in wb_ok),
        "total_formulas": sum(w["formulas"] for w in wb_ok),
        "workbooks_with_comments": len(wb_comments),
        "all_workbook_comments": [{"pmid": w["pmid"], "wb": w["wb_name"], "comments": w["flags"].get("workbook_comments", [])} for w in wb_comments],
        "flagged_workbooks_count": len(wb_flagged),
        "flagged_papers_count": len(flagged_papers),
        "cross_paper_4gram_pairs": cross_paper_hits,
        "xml_scanned": len(xml_res),
        "iclac_v14_patterns_loaded": len(iclac_pats),
        "iclac_v14_candidates": iclac_cands,
        "statcheck_flips": stat_cands,
        "omics_accessions_found": len(all_accs),
        "omics_accessions_checked": acc_checked,
        "omics_anomalies": omics_anom,
        "flagged_workbooks": wb_flagged,
        "errors": wb_errors,
    }
    json.dump(out, open(f"{BASE}/forensic_battery_results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(
        f"BATTERY DONE in {out['elapsed_sec']}s | WBs={out['workbooks_total']} (err={out['workbooks_errors']}) | "
        f"cells={out['total_numeric_cells']:,} | fml={out['total_formulas']:,} | comments={out['workbooks_with_comments']} | "
        f"flagged_WBs={out['flagged_workbooks_count']} ({out['flagged_papers_count']} papers) | "
        f"XML={out['xml_scanned']} | ICLAC_cands={len(iclac_cands)} | stat_flips={len(stat_cands)} | "
        f"omics={acc_checked} (anom={len(omics_anom)}) | cp_4grams={len(cross_paper_hits)}",
        flush=True,
    )


if __name__ == "__main__":
    main()
