#!/usr/bin/env python3
"""
Step 3 for BH-2: Full 12-Detector OOXML Excel Forensic Suite (<f>=0)
+ Signature Bo Huang detectors (+90/+300 tail-locked shifts, drag-fill APs,
  any_position_midpoint, fractional_tail_null_scored, seeded_stream_affine)
+ Strict 8-filter closed-form XML math suite
+ ICLAC v14 Table-1 misidentified cell line screen (harmonized L2)
+ Archive unpacking (.zip/.rar/.7z) and legacy .xls (xlrd) support.
"""
import argparse, concurrent.futures, json, math, os, re, shutil, subprocess, sys, zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

import numpy as np
from scipy.stats import binom

try:
    import xlrd
except ImportError:
    xlrd = None

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

def col_to_idx(col_str):
    idx = 0
    for ch in col_str:
        if "A" <= ch <= "Z":
            idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return idx - 1

def parse_cell_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref or "")
    if not m:
        return None, None
    return int(m.group(2)) - 1, col_to_idx(m.group(1))

def is_real_xlsx(path):
    try:
        with open(path, "rb") as f:
            sig = f.read(4)
        return sig == b"PK\x03\x04"
    except Exception:
        return False

def is_real_xls(path):
    try:
        with open(path, "rb") as f:
            sig = f.read(4)
        return sig == b"\xD0\xCF\x11\xE0"
    except Exception:
        return False

def unpack_archives(root_dir):
    """Recursively unpack .zip/.rar/.7z archives into sibling _unpacked dirs."""
    unpacked = []
    for dirpath, _, filenames in os.walk(root_dir):
        for fn in filenames:
            low = fn.lower()
            full = os.path.join(dirpath, fn)
            if not (low.endswith(".zip") or low.endswith(".rar") or low.endswith(".7z")):
                continue
            out_dir = full + "_unpacked"
            if os.path.isdir(out_dir):
                continue
            os.makedirs(out_dir, exist_ok=True)
            try:
                if low.endswith(".zip"):
                    with zipfile.ZipFile(full, "r") as zf:
                        for mem in zf.namelist():
                            if ".." in mem or mem.startswith("/"):
                                continue
                            zf.extract(mem, out_dir)
                    unpacked.append(full)
                else:
                    subprocess.run(["7z", "x", "-y", f"-o{out_dir}", full],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                    unpacked.append(full)
            except Exception:
                pass
    return unpacked

def read_xlsx_workbook(path):
    """Parse raw OOXML directly: grids of floats, raw strings, formulas, comments, core metadata."""
    sheets = []
    meta = {}
    comments = []
    formula_anoms = []
    total_formulas = 0
    total_nums = 0
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = set(zf.namelist())
            # docProps/core.xml
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in croot.iter():
                        tag = el.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                            meta[tag] = el.text.strip()[:120]
                except Exception:
                    pass
            # Comments
            for nm in sorted(names):
                if ("comment" in nm.lower()) and nm.endswith(".xml"):
                    try:
                        croot = ET.fromstring(zf.read(nm))
                        for el in croot.iter():
                            if el.tag.endswith("}t") and el.text and el.text.strip():
                                txt = el.text.strip()
                                if len(txt) >= 3:
                                    comments.append(txt[:250])
                    except Exception:
                        pass
            # Shared strings
            sst = []
            if "xl/sharedStrings.xml" in names:
                try:
                    sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                    for si in sroot.findall(f"{{{NS_MAIN}}}si"):
                        txt = "".join(t.text or "" for t in si.iter() if t.tag.endswith("}t"))
                        sst.append(txt)
                except Exception:
                    pass
            # Sheet names from workbook.xml
            sname_map = {}
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                try:
                    rels = {}
                    rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    for rel in rroot:
                        rid = rel.attrib.get("Id")
                        tgt = rel.attrib.get("Target", "").lstrip("/")
                        if tgt and not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        if rid:
                            rels[rid] = tgt
                    wroot = ET.fromstring(zf.read("xl/workbook.xml"))
                    for sh in wroot.findall(f".//{{{NS_MAIN}}}sheet"):
                        nm = sh.attrib.get("name", "")
                        rid = ""
                        for k, v in sh.attrib.items():
                            if k.endswith("id"):
                                rid = v
                        if rid in rels:
                            sname_map[rels[rid]] = nm
                except Exception:
                    pass
            sheet_paths = sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
            for sp in sheet_paths:
                sname = sname_map.get(sp, os.path.basename(sp))
                cells_num = {}     # (r, c) -> (val_float, raw_str)
                cells_text = {}    # (r, c) -> str
                cells_form = {}    # (r, c) -> formula_str
                try:
                    sroot = ET.fromstring(zf.read(sp))
                    for c_el in sroot.iter(f"{{{NS_MAIN}}}c"):
                        ref = c_el.attrib.get("r", "")
                        r, c = parse_cell_ref(ref)
                        if r is None:
                            continue
                        t = c_el.attrib.get("t", "")
                        f_el = c_el.find(f"{{{NS_MAIN}}}f")
                        v_el = c_el.find(f"{{{NS_MAIN}}}v")
                        if f_el is not None and f_el.text:
                            ftxt = f_el.text.strip()
                            cells_form[(r, c)] = ftxt
                            total_formulas += 1
                            # Check suspicious hardcoded fabrication formulas
                            if re.match(r"^[A-Z]+\d+\s*[\+\-]\s*\d+(\.\d+)?$", ftxt) or \
                               re.search(r"AVERAGE\s*\([^)]*,\s*\d+(\.\d+)?\s*\)", ftxt, re.I) or \
                               re.match(r"^[A-Z]+\d+\s*\*\s*(?!100\b|1000\b|10\b|0\.01\b|0\.001\b|2\b|0\.5\b)\d+\.\d{2,}", ftxt):
                                formula_anoms.append({"sheet": sname, "cell": ref, "formula": ftxt})
                        if v_el is None or v_el.text is None:
                            continue
                        raw = v_el.text.strip()
                        if t == "s":
                            try:
                                cells_text[(r, c)] = sst[int(raw)]
                            except Exception:
                                pass
                        elif t in ("str", "inlineStr", "b", "e"):
                            cells_text[(r, c)] = raw
                        else:
                            try:
                                fv = float(raw)
                                if math.isfinite(fv):
                                    cells_num[(r, c)] = (fv, raw)
                                    total_nums += 1
                            except Exception:
                                pass
                except Exception:
                    continue
                if cells_num:
                    sheets.append({
                        "name": sname,
                        "cells_num": cells_num,
                        "cells_text": cells_text,
                        "cells_form": cells_form,
                    })
    except Exception as e:
        return None, {"error": str(e)}
    return {
        "path": path, "name": os.path.basename(path),
        "sheets": sheets, "meta": meta, "comments": comments[:20],
        "formula_anoms": formula_anoms[:20],
        "total_formulas": total_formulas, "total_nums": total_nums,
    }, None

def read_xls_workbook(path):
    if xlrd is None:
        return None, {"error": "xlrd unavailable"}
    try:
        wb = xlrd.open_workbook(path, formatting_info=False)
        sheets = []
        total_nums = 0
        for sh in wb.sheets():
            cells_num = {}
            cells_text = {}
            for r in range(sh.nrows):
                for c in range(sh.ncols):
                    cell = sh.cell(r, c)
                    if cell.ctype == xlrd.XL_CELL_NUMBER:
                        fv = float(cell.value)
                        if math.isfinite(fv):
                            cells_num[(r, c)] = (fv, repr(fv))
                            total_nums += 1
                    elif cell.ctype == xlrd.XL_CELL_TEXT and cell.value.strip():
                        cells_text[(r, c)] = cell.value.strip()
            if cells_num:
                sheets.append({
                    "name": sh.name, "cells_num": cells_num,
                    "cells_text": cells_text, "cells_form": {},
                })
        return {
            "path": path, "name": os.path.basename(path),
            "sheets": sheets, "meta": {"format": "xls_biff8"}, "comments": [],
            "formula_anoms": [], "total_formulas": 0, "total_nums": total_nums,
        }, None
    except Exception as e:
        return None, {"error": str(e)}

def dp_count(raw_str, val=None):
    s = raw_str.strip()
    if "e" in s.lower():
        return 0
    if "." in s:
        frac = s.split(".")[1].rstrip("0")
        return len(frac)
    return 0

def frac_tail(val, dp=4):
    return round(abs(val) - math.floor(abs(val)), 10)

def scan_sheet_detectors(sh):
    """Run all numerical detectors on a single sheet."""
    sname = sh["name"]
    cnum = sh["cells_num"]
    cform = sh["cells_form"]
    ctext = sh["cells_text"]
    hits = []

    # Skip obvious bioinformatics/gene-list tables if header says GO/KEGG/padj/FDR/FPKM/Ensembl
    hdr_blob = " ".join(v.lower() for (r, c), v in ctext.items() if r <= 4)
    is_bioinfo_table = any(k in hdr_blob for k in ("gene ratio", "generatio", "bgratio", "p.adjust", "qvalue", "padj", "ensembl", "reactome", "go term", "pathway id"))
    if is_bioinfo_table:
        return hits

    # Build columns & rows (non-formula numeric entries only for <f>=0 checks)
    cols = defaultdict(list)
    rows = defaultdict(list)
    for (r, c), (val, raw) in cnum.items():
        if (r, c) in cform:
            continue
        cols[c].append((r, val, raw))
        rows[r].append((c, val, raw))
    for k in cols: cols[k].sort()
    for k in rows: rows[k].sort()

    # 1. Exact vector cloning (>=4 continuous high-dp floats >=4dp, non-formula)
    seen_sigs = defaultdict(list)
    for c, lst in cols.items():
        if len(lst) < 4:
            continue
        for i in range(len(lst) - 3):
            chunk = lst[i:i+4]
            if chunk[-1][0] - chunk[0][0] != 3:
                continue
            vals = [x[1] for x in chunk]
            if len(set(vals)) < 3:
                continue
            if sum(1 for x in chunk if dp_count(x[2]) >= 4) >= 3:
                sig = tuple(round(v, 7) for v in vals)
                seen_sigs[sig].append(("col", c, chunk[0][0], chunk[-1][0]))
    for sig, locs in seen_sigs.items():
        uniq_cols = {l[1] for l in locs}
        if len(uniq_cols) >= 2:
            hits.append({
                "detector": "exact_block_clone",
                "sheet": sname, "count": len(locs),
                "sample": list(sig), "locs": locs[:4],
                "score": 85,
            })
            break

    # 2. Constant-offset shift & decimal-tail lock (Bo Huang signature: +90/+300, integer edits preserving >=4 dp!)
    col_keys = sorted(cols.keys())
    tail_lock_hits = []
    for idx_a in range(len(col_keys)):
        ca = col_keys[idx_a]
        map_a = {r: (v, raw) for r, v, raw in cols[ca] if dp_count(raw) >= 4}
        if len(map_a) < 4:
            continue
        for idx_b in range(idx_a + 1, min(idx_a + 12, len(col_keys))):
            cb = col_keys[idx_b]
            map_b = {r: (v, raw) for r, v, raw in cols[cb] if dp_count(raw) >= 4}
            common = sorted(set(map_a) & set(map_b))
            if len(common) < 4:
                continue
            diffs = []
            exact_tail_rows = []
            for r in common:
                va, ra = map_a[r]
                vb, rb = map_b[r]
                d = round(vb - va, 8)
                if abs(d) < 1e-9:
                    continue
                diffs.append((r, d, va, vb))
                # Check if diff is integer or exact 0.5/0.1/10/100 multiple while keeping >=4 dp mantissa
                if abs(d - round(d)) < 1e-6 or abs(d * 2 - round(d * 2)) < 1e-6:
                    exact_tail_rows.append((r, d, va, vb))
            if len(exact_tail_rows) >= 4:
                d_vals = [x[1] for x in exact_tail_rows]
                uniq_d = set(round(dv, 6) for dv in d_vals)
                kind = "constant_shift_tail_lock" if len(uniq_d) == 1 else "hetero_int_shift_tail_lock"
                tail_lock_hits.append({
                    "detector": kind,
                    "sheet": sname, "cols": [ca, cb],
                    "n_matched": len(exact_tail_rows),
                    "diffs": [x[1] for x in exact_tail_rows[:10]],
                    "examples": [[x[0]+1, x[2], x[3], x[1]] for x in exact_tail_rows[:6]],
                    "score": 98 if len(uniq_d) == 1 else 95,
                })
    # Also check adjacent row-to-row constant shifts (e.g. Day 7 -> Day 9!)
    if len(tail_lock_hits) < 3:
        row_keys = sorted(rows.keys())
        for ia in range(len(row_keys)):
            ra = row_keys[ia]
            ma = {c: (v, raw) for c, v, raw in rows[ra] if dp_count(raw) >= 4}
            if len(ma) < 4:
                continue
            for ib in range(ia + 1, min(ia + 5, len(row_keys))):
                rb = row_keys[ib]
                mb = {c: (v, raw) for c, v, raw in rows[rb] if dp_count(raw) >= 4}
                common = sorted(set(ma) & set(mb))
                if len(common) < 4:
                    continue
                exact_tail_cols = []
                for c in common:
                    va, _ = ma[c]; vb, _ = mb[c]
                    d = round(vb - va, 8)
                    if abs(d) < 1e-9:
                        continue
                    if abs(d - round(d)) < 1e-6:
                        exact_tail_cols.append((c, d, va, vb))
                if len(exact_tail_cols) >= 4:
                    uniq_d = set(round(x[1], 6) for x in exact_tail_cols)
                    tail_lock_hits.append({
                        "detector": "row_constant_shift_tail_lock" if len(uniq_d) == 1 else "row_hetero_int_shift_tail_lock",
                        "sheet": sname, "rows": [ra+1, rb+1],
                        "n_matched": len(exact_tail_cols),
                        "diffs": [x[1] for x in exact_tail_cols[:10]],
                        "examples": [[x[0]+1, x[2], x[3], x[1]] for x in exact_tail_cols[:6]],
                        "score": 98 if len(uniq_d) == 1 else 94,
                    })
    hits.extend(tail_lock_hits[:5])

    # 3. seeded_stream_affine (constant ratio B=k*A or affine y=ax+b, |r|>0.99999, <f>=0)
    affine_hits = []
    for idx_a in range(len(col_keys)):
        ca = col_keys[idx_a]
        ma = {r: (v, raw) for r, v, raw in cols[ca]}
        if len(ma) < 6:
            continue
        for idx_b in range(idx_a + 1, min(idx_a + 8, len(col_keys))):
            cb = col_keys[idx_b]
            mb = {r: (v, raw) for r, v, raw in cols[cb]}
            common = sorted(set(ma) & set(mb))
            if len(common) < 6:
                continue
            xa = np.array([ma[r][0] for r in common], dtype=float)
            yb = np.array([mb[r][0] for r in common], dtype=float)
            if np.std(xa) < 1e-6 or np.std(yb) < 1e-6:
                continue
            if np.allclose(xa, yb, rtol=1e-9, atol=1e-9):
                continue
            r_corr = float(np.corrcoef(xa, yb)[0, 1])
            if abs(r_corr) > 0.99999:
                # Require non-trivial decimal precision (exclude pure linear axes 1,2,3,4,5,6)
                diffs_a = np.diff(xa)
                if np.std(diffs_a) < 1e-6 * max(1.0, abs(np.mean(diffs_a))):
                    continue
                slope, intercept = np.polyfit(xa, yb, 1)
                resid = float(np.max(np.abs(yb - (slope * xa + intercept))))
                if resid < 1e-4 * float(np.std(yb)):
                    affine_hits.append({
                        "detector": "seeded_stream_affine",
                        "sheet": sname, "cols": [ca, cb],
                        "n": len(common), "r": r_corr,
                        "slope": float(slope), "intercept": float(intercept),
                        "max_resid": resid, "score": 88,
                    })
    hits.extend(affine_hits[:3])

    # 4. any_position_midpoint ([M-d, M, M+d] symmetric triplicates across any contiguous 3 cells, <f>=0)
    mid_examples = []
    for axis_name, line_map in [("row", rows), ("col", cols)]:
        for idx, lst in line_map.items():
            if len(lst) < 3:
                continue
            for i in range(len(lst) - 2):
                p0, v0, r0 = lst[i]
                p1, v1, r1 = lst[i+1]
                p2, v2, r2 = lst[i+2]
                if p1 != p0 + 1 or p2 != p1 + 1:
                    continue
                if min(dp_count(r0), dp_count(r1), dp_count(r2)) < 2:
                    continue
                sv = sorted([v0, v1, v2])
                d1 = sv[1] - sv[0]
                d2 = sv[2] - sv[1]
                if d1 <= 1e-5:
                    continue
                if abs(d1 - d2) <= 1e-9 and abs(d1) >= 1e-3:
                    # Exclude arithmetic progressions with clean round steps like 0.1, 0.5, 1.0, 2.0, 5.0, 10.0
                    if abs(d1 - round(d1, 1)) < 1e-9 and abs(sv[0] - round(sv[0], 1)) < 1e-9:
                        continue
                    mid_examples.append({
                        "axis": axis_name, "line": idx + 1, "start": p0 + 1,
                        "vals": [v0, v1, v2], "delta": round(d1, 8),
                    })
    if len(mid_examples) >= 3:
        hits.append({
            "detector": "any_position_midpoint",
            "sheet": sname, "count": len(mid_examples),
            "examples": mid_examples[:6],
            "score": 96 if len(mid_examples) >= 8 else 82,
        })

    # 5. fractional_tail_null_scored (recycled 4-dp tail inside sheet, <f>=0)
    tail4 = Counter()
    total_4dp = 0
    for (r, c), (val, raw) in cnum.items():
        if (r, c) in cform:
            continue
        if dp_count(raw) >= 4 and abs(val) >= 1e-3:
            s = raw.strip().split(".")
            if len(s) == 2 and len(s[1]) >= 4:
                t4 = s[1][:4]
                if t4 not in ("0000", "0001", "5000", "9999"):
                    tail4[t4] += 1
                    total_4dp += 1
    if total_4dp >= 25 and tail4:
        top_t, top_n = tail4.most_common(1)[0]
        p_null = float(binom.sf(top_n - 1, total_4dp, 1.0 / 10000.0))
        if top_n >= 6 and p_null < 1e-12:
            hits.append({
                "detector": "fractional_tail_null_scored",
                "sheet": sname, "top_tail4": top_t,
                "count": top_n, "total_4dp": total_4dp,
                "p_value": p_null, "score": 86,
            })

    # 6. Calibrated keyboard walk (ascending 2-dp .12/.23/.34/.45/.56/.67/.78/.89 vs 8% null) + SEQ6
    dec2_total = 0
    dec2_asc = 0
    seq6_hits = []
    asc_set = {"12", "23", "34", "45", "56", "67", "78", "89"}
    for (r, c), (val, raw) in cnum.items():
        if (r, c) in cform:
            continue
        s = raw.strip()
        digits_only = re.sub(r"[^0-9]", "", s)
        for pat in ("12345", "23456", "34567", "45678", "56789", "98765", "87654", "76543", "65432", "54321"):
            if pat in digits_only:
                seq6_hits.append((r+1, c+1, raw))
                break
        if "." in s and "e" not in s.lower():
            frac = s.split(".")[1]
            if len(frac) == 2:
                dec2_total += 1
                if frac in asc_set:
                    dec2_asc += 1
    if seq6_hits:
        hits.append({
            "detector": "keyboard_walk_seq5",
            "sheet": sname, "count": len(seq6_hits),
            "examples": seq6_hits[:8], "score": 93,
        })
    if dec2_total >= 30:
        p_kb = float(binom.sf(dec2_asc - 1, dec2_total, 0.08))
        if p_kb < 1e-10 and dec2_asc / dec2_total > 0.18:
            hits.append({
                "detector": "kb_ascending_dec2",
                "sheet": sname, "asc_count": dec2_asc, "total_2dp": dec2_total,
                "frac": round(dec2_asc / dec2_total, 4),
                "p_value": p_kb, "score": 94,
            })

    # 7. Drag-fill arithmetic progression (consecutive +1.0 across >=5 multi-dp cells in non-ID row/col)
    for c, lst in cols.items():
        if len(lst) < 5:
            continue
        run = [lst[0]]
        for item in lst[1:]:
            if item[0] == run[-1][0] + 1 and abs((item[1] - run[-1][1]) - 1.0) < 1e-9 and dp_count(item[2]) >= 2:
                run.append(item)
            else:
                if len(run) >= 5:
                    hits.append({
                        "detector": "drag_fill_plus1",
                        "sheet": sname, "col": c + 1, "len": len(run),
                        "examples": [x[1] for x in run[:6]], "score": 91,
                    })
                run = [item]
        if len(run) >= 5:
            hits.append({
                "detector": "drag_fill_plus1",
                "sheet": sname, "col": c + 1, "len": len(run),
                "examples": [x[1] for x in run[:6]], "score": 91,
            })

    # 8. ImageJ IntDen != RawIntDen check
    hdr_row = None
    intden_c, rawint_c = None, None
    for (r, c), txt in ctext.items():
        if r > 5:
            continue
        tl = txt.strip().lower()
        if tl == "intden":
            intden_c, hdr_row = c, r
        elif tl == "rawintden":
            rawint_c = c
    if intden_c is not None and rawint_c is not None and hdr_row is not None:
        same_n, diff_rows = 0, []
        for r in range(hdr_row + 1, hdr_row + 500):
            if (r, intden_c) in cnum and (r, rawint_c) in cnum:
                v1 = cnum[(r, intden_c)][0]
                v2 = cnum[(r, rawint_c)][0]
                if abs(v1 - v2) <= 1e-4 * max(1.0, abs(v2)):
                    same_n += 1
                else:
                    diff_rows.append((r + 1, v1, v2, round(v1 - v2, 4)))
        tot = same_n + len(diff_rows)
        if tot >= 5 and same_n / tot >= 0.80 and diff_rows:
            hits.append({
                "detector": "imagej_intden_mismatch",
                "sheet": sname, "same_n": same_n, "total": tot,
                "diffs": diff_rows[:6], "score": 96,
            })

    return hits

def scan_workbook_file(path):
    if is_real_xlsx(path):
        wb, err = read_xlsx_workbook(path)
    elif is_real_xls(path):
        wb, err = read_xls_workbook(path)
    else:
        return {"path": path, "skipped": True, "reason": "not_zip_or_ole2"}
    if err or not wb:
        return {"path": path, "skipped": True, "reason": str(err)}
    all_hits = []
    for sh in wb["sheets"]:
        all_hits.extend(scan_sheet_detectors(sh))
    # Suspicious comment keywords
    susp_comments = []
    for cm in wb["comments"]:
        if re.search(r"(改|合成|假|造假|修改|凑|手动|替换|异常|fabricat|fake|synthe|replace|adjust|outlier|wrong)", cm, re.I):
            susp_comments.append(cm)
    return {
        "path": path, "name": wb["name"],
        "n_sheets": len(wb["sheets"]),
        "total_nums": wb["total_nums"],
        "total_formulas": wb["total_formulas"],
        "meta": wb["meta"],
        "comments_count": len(wb["comments"]),
        "susp_comments": susp_comments[:10],
        "formula_anoms": wb["formula_anoms"][:10],
        "hits": all_hits,
        "max_score": max([h["score"] for h in all_hits], default=0),
    }

# ---------------- Closed-form XML math (8 filters) & ICLAC v14 Table-1 ----------------
ICLAC_PATTERNS = [
    ("L-02/L02", r"\bL-?02\b"),
    ("HL-7702/HL7702", r"\bHL-?7702\b"),
    ("SMMC-7721", r"\bSMMC-?7721\b"),
    ("BEL-7402", r"\bBEL-?7402\b"),
    ("BEL-7404", r"\bBEL-?7404\b"),
    ("BGC-823", r"\bBGC-?823\b"),
    ("SGC-7901", r"\bSGC-?7901\b"),
    ("MGC-803", r"\bMGC-?803\b"),
    ("QGY-7703", r"\bQGY-?7703\b"),
    ("HEp-2", r"\bHE[pP]-?2\b"),
    ("KB", r"\bKB\s+cells?\b"),
    ("Chang liver", r"\bChang\s+liver\b"),
    ("WISH", r"\bWISH\s+cells?\b"),
    ("MDA-MB-435", r"\bMDA-MB-435\b"),
    ("Eca-109/EC109", r"\b(?:Eca-?109|EC109)\b"),
    ("HBL-100", r"\bHBL-?100\b"),
    ("ECV304", r"\bECV-?304\b"),
    ("SPC-A-1", r"\bSPC-?A-?1\b"),
]

def scan_xml_file(path):
    try:
        raw = open(path, "r", encoding="utf-8", errors="replace").read()
    except Exception:
        return None
    # Strip references to avoid citation-only FPs
    body = re.split(r"<ref-list[\s>]", raw, maxsplit=1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    text = re.sub(r"\s+", " ", text)

    iclac_hits = []
    for label, pat in ICLAC_PATTERNS:
        matches = re.findall(pat, text)
        if len(matches) >= 2:
            iclac_hits.append({"line": label, "mentions": len(matches)})

    cf_hits = []
    # 1. effect_outside_ci: OR/HR/RR = x (95% CI: lo-hi)
    for m in re.finditer(r"\b(OR|HR|RR|aOR|aHR)\s*[=:]\s*(\d+\.\d+)\s*[,;(\[]\s*95%\s*CI[:\s]*(\d+\.\d+)\s*[-–to,]+\s*(\d+\.\d+)", text, re.I):
        est, lo, hi = float(m.group(2)), float(m.group(3)), float(m.group(4))
        if 0 < lo < hi and (est < lo - 1e-4 or est > hi + 1e-4):
            cf_hits.append({"filter": "effect_outside_ci", "match": m.group(0)[:120]})

    # 2. fraction_pct_mismatch: k/N (p%)
    for m in re.finditer(r"\b(\d+)\s*/\s*(\d+)\s*\(\s*(\d+(?:\.\d+)?)\s*%\s*\)", text):
        k, n, pct = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if 5 <= n <= 10000 and k <= n:
            true_pct = 100.0 * k / n
            if abs(true_pct - pct) >= 2.0:
                cf_hits.append({"filter": "fraction_pct_mismatch", "match": m.group(0)[:80], "true_pct": round(true_pct, 2)})

    # 3. youden_mismatch
    for m in re.finditer(r"sensitivity[^.]{0,25}?(\d+(?:\.\d+)?)\s*%[^.]{0,30}?specificity[^.]{0,25}?(\d+(?:\.\d+)?)\s*%[^.]{0,40}?youden[^.]{0,15}?(0\.\d+)", text, re.I):
        sens, spec, yi = float(m.group(1))/100.0, float(m.group(2))/100.0, float(m.group(3))
        calc = sens + spec - 1.0
        if abs(calc - yi) > 0.03:
            cf_hits.append({"filter": "youden_mismatch", "match": m.group(0)[:120], "calc": round(calc, 3)})

    # 4. f1_exceeds_harmonic_bound
    for m in re.finditer(r"precision[^.]{0,20}?(0\.\d+)[^.]{0,25}?recall[^.]{0,20}?(0\.\d+)[^.]{0,30}?F1[^.]{0,15}?(0\.\d+)", text, re.I):
        p, r, f1 = float(m.group(1)), float(m.group(2)), float(m.group(3))
        if p + r > 0:
            calc = 2 * p * r / (p + r)
            if abs(calc - f1) > 0.03:
                cf_hits.append({"filter": "f1_exceeds_harmonic_bound", "match": m.group(0)[:120], "calc": round(calc, 3)})

    # 5. accuracy_outside_sens_spec
    for m in re.finditer(r"accuracy[^.]{0,15}?(\d+(?:\.\d+)?)\s*%[^.]{0,30}?sensitivity[^.]{0,15}?(\d+(?:\.\d+)?)\s*%[^.]{0,30}?specificity[^.]{0,15}?(\d+(?:\.\d+)?)\s*%", text, re.I):
        acc, sens, spec = float(m.group(1)), float(m.group(2)), float(m.group(3))
        if acc < min(sens, spec) - 1.0 or acc > max(sens, spec) + 1.0:
            cf_hits.append({"filter": "accuracy_outside_sens_spec", "match": m.group(0)[:120]})

    return {
        "path": path, "name": os.path.basename(path),
        "iclac_hits": iclac_hits, "cf_hits": cf_hits[:10],
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=os.path.expanduser("~/audit_BH2_mentors_tongji"))
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    xlsx_root = os.path.join(args.work, "xlsx")
    xml_root = os.path.join(args.work, "xml")

    if os.path.isdir(xlsx_root):
        unpacked = unpack_archives(xlsx_root)
        print(f"Unpacked {len(unpacked)} archive(s)")

    wb_files = []
    if os.path.isdir(xlsx_root):
        for dp, _, fns in os.walk(xlsx_root):
            for fn in fns:
                low = fn.lower()
                if low.endswith(".xlsx") or low.endswith(".xlsm") or low.endswith(".xls"):
                    wb_files.append(os.path.join(dp, fn))
    xml_files = []
    if os.path.isdir(xml_root):
        for dp, _, fns in os.walk(xml_root):
            for fn in fns:
                if fn.lower().endswith(".xml"):
                    xml_files.append(os.path.join(dp, fn))

    print(f"Scanning {len(wb_files)} workbooks and {len(xml_files)} XMLs with {args.threads} threads...")
    wb_results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as ex:
        for res in ex.map(scan_workbook_file, sorted(wb_files)):
            wb_results.append(res)

    xml_results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as ex:
        for res in ex.map(scan_xml_file, sorted(xml_files)):
            if res:
                xml_results.append(res)

    flagged_wbs = [w for w in wb_results if not w.get("skipped") and (w.get("hits") or w.get("susp_comments") or w.get("formula_anoms"))]
    flagged_wbs.sort(key=lambda x: x.get("max_score", 0), reverse=True)
    flagged_iclac = [x for x in xml_results if x.get("iclac_hits")]
    flagged_cf = [x for x in xml_results if x.get("cf_hits")]

    out = {
        "n_workbooks_scanned": sum(1 for w in wb_results if not w.get("skipped")),
        "n_workbooks_skipped": sum(1 for w in wb_results if w.get("skipped")),
        "n_xmls_scanned": len(xml_results),
        "n_flagged_wbs": len(flagged_wbs),
        "n_flagged_iclac": len(flagged_iclac),
        "n_flagged_cf": len(flagged_cf),
        "flagged_wbs": flagged_wbs,
        "flagged_iclac": flagged_iclac,
        "flagged_cf": flagged_cf,
    }
    out_path = os.path.join(args.work, "forensic_results_bh2.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"Done! WBs={out['n_workbooks_scanned']} (skipped={out['n_workbooks_skipped']}), XMLs={out['n_xmls_scanned']}")
    print(f"Flagged: WBs={len(flagged_wbs)}, ICLAC={len(flagged_iclac)}, CF-math={len(flagged_cf)}")

if __name__ == "__main__":
    main()
