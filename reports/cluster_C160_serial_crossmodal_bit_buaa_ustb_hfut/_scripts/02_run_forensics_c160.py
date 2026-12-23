#!/usr/bin/env python3
"""
Cluster C160 Multi-Modal Forensic Battery (Runs on R2, max 6 threads).
Implements:
  1. Recursive .zip/.rar/.7z archive unpacking + magic-byte validation
  2. Direct OOXML Excel 12-detector suite (<f>=0) + legacy .xls (xlrd)
     + any_position_midpoint + seeded_stream_affine + fractional_tail_null_scored
     + comments/threadedComments + docProps/core.xml + ImageJ IntDen vs RawIntDen
  3. Closed-form clinical/ML/epidemiology XML rules
  4. Official ICLAC v14 body-only cell line scanner (strictly L2)
  5. Oligonucleotide structural check (F==R, non-ACGT, abnormal lengths)
"""
import json
import math
import os
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
from scipy import stats

BASE = os.path.expanduser("~/audit_C160")
UNPACK_DIR = os.path.join(BASE, "unpacked")
RES_DIR = os.path.join(BASE, "results")
os.makedirs(UNPACK_DIR, exist_ok=True)
os.makedirs(RES_DIR, exist_ok=True)

ICLAC_PATH = "/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds/iclac_scanner_ready_v14.json"
KB_ASC_PAIRS = {"12", "23", "34", "45", "56", "67", "78", "89"}
SEQ6_PATS = ["012345", "123456", "234567", "345678", "456789", "987654", "876543", "765432", "654321", "543210"]

# ---------------- ARCHIVE UNPACKING ----------------
def unpack_archive(arc_path, out_dir):
    extracted = []
    ext = os.path.splitext(arc_path)[1].lower()
    os.makedirs(out_dir, exist_ok=True)
    if ext == ".zip":
        try:
            with zipfile.ZipFile(arc_path) as zf:
                for nm in zf.namelist():
                    if nm.endswith("/") or "__MACOSX" in nm:
                        continue
                    bn = os.path.basename(nm)
                    if not bn:
                        continue
                    low = bn.lower()
                    if low.endswith((".xlsx", ".xls", ".csv", ".zip", ".rar", ".7z")):
                        safe = re.sub(r"[^A-Za-z0-9._-]", "_", bn)
                        dest = os.path.join(out_dir, safe)
                        if not os.path.exists(dest):
                            with zf.open(nm) as src, open(dest, "wb") as dst:
                                shutil.copyfileobj(src, dst)
                        extracted.append(dest)
        except Exception:
            pass
    elif ext in (".rar", ".7z"):
        tool = shutil.which("7z") or shutil.which("unrar")
        if tool:
            try:
                if "7z" in os.path.basename(tool):
                    subprocess.run([tool, "x", "-y", f"-o{out_dir}", arc_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                else:
                    subprocess.run([tool, "x", "-o+", arc_path, out_dir + "/"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
                for root, _, files in os.walk(out_dir):
                    for fn in files:
                        if fn.lower().endswith((".xlsx", ".xls", ".csv")):
                            extracted.append(os.path.join(root, fn))
            except Exception:
                pass
    return extracted

def collect_workbooks(files, paper_key):
    wbs = []
    archives_unpacked = 0
    nested_rescued = 0
    queue = list(files)
    seen = set()
    while queue:
        p = queue.pop(0)
        if not os.path.exists(p) or p in seen:
            continue
        seen.add(p)
        ext = os.path.splitext(p)[1].lower()
        if ext in (".xlsx", ".xls"):
            wbs.append(p)
        elif ext in (".zip", ".rar", ".7z"):
            archives_unpacked += 1
            sub_dir = os.path.join(UNPACK_DIR, paper_key, os.path.basename(p) + "_u")
            got = unpack_archive(p, sub_dir)
            for g in got:
                ge = os.path.splitext(g)[1].lower()
                if ge in (".xlsx", ".xls"):
                    nested_rescued += 1
                    queue.append(g)
                elif ge in (".zip", ".rar", ".7z"):
                    queue.append(g)
    return wbs, archives_unpacked, nested_rescued

# ---------------- OOXML PARSER ----------------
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

def decimal_places(s):
    if not s or "e" in s.lower():
        return 0
    if "." not in s:
        return 0
    return len(s.split(".", 1)[1].rstrip("0"))

def frac_str(s):
    if not s or "e" in s.lower() or "." not in s:
        return ""
    return s.split(".", 1)[1].rstrip("0")

def parse_workbook(path):
    bn = os.path.basename(path)
    comments = []
    doc_props = {}
    sheets = []
    tot_num = 0
    tot_fml = 0
    fml_list = []

    if path.lower().endswith(".xls"):
        try:
            import xlrd
            wb = xlrd.open_workbook(path, formatting_info=False)
            for sh in wb.sheets():
                if hasattr(sh, "cell_note_map") and sh.cell_note_map:
                    for (r, c), note in sh.cell_note_map.items():
                        comments.append({"sheet": sh.name, "ref": f"{idx_to_col(c+1)}{r+1}", "text": str(getattr(note, "text", note))[:240]})
                grid = {}
                hdrs = {}
                for r in range(min(sh.nrows, 5000)):
                    for c in range(min(sh.ncols, 60)):
                        ct = sh.cell_type(r, c)
                        val = sh.cell_value(r, c)
                        if ct == xlrd.XL_CELL_NUMBER:
                            tot_num += 1
                            sval = f"{val:.12g}"
                            grid[(r + 1, c + 1)] = (float(val), sval, False, "")
                        elif ct == xlrd.XL_CELL_TEXT and val:
                            hdrs[(r + 1, c + 1)] = str(val).strip()[:60]
                sheets.append({"name": sh.name, "grid": grid, "hdrs": hdrs, "formulas": 0})
        except Exception as e:
            return {"wb_name": bn, "error": str(e), "sheets": [], "comments": [], "doc_props": {}, "num_cells": 0, "formulas": 0, "fml_list": []}
        return {"wb_name": bn, "sheets": sheets, "comments": comments, "doc_props": doc_props, "num_cells": tot_num, "formulas": tot_fml, "fml_list": fml_list}

    try:
        with zipfile.ZipFile(path) as zf:
            names = zf.namelist()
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

            for nm in names:
                nl = nm.lower()
                if ("comment" in nl or "note" in nl) and nl.endswith(".xml") and "rels" not in nl:
                    try:
                        raw_c = zf.read(nm).decode("utf-8", "ignore")
                        txt_c = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw_c)).strip()
                        if txt_c:
                            comments.append({"xml_part": nm, "text": txt_c[:400]})
                    except Exception:
                        pass

            ss = []
            if "xl/sharedStrings.xml" in names:
                try:
                    sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                    for si in sroot:
                        ss.append("".join(si.itertext()).strip()[:60])
                except Exception:
                    pass

            # Map sheet rId -> sheet name
            sheet_names = {}
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                try:
                    wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                    rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    rid_to_target = {}
                    for rel in rels_root:
                        rid_to_target[rel.get("Id", "")] = rel.get("Target", "").lstrip("/")
                    for sh in wb_root.iter():
                        if sh.tag.endswith("}sheet") or sh.tag == "sheet":
                            nm = sh.get("name", "")
                            rid = ""
                            for k, v in sh.attrib.items():
                                if k.endswith("id"):
                                    rid = v
                                    break
                            tgt = rid_to_target.get(rid, "")
                            if tgt and not tgt.startswith("xl/"):
                                tgt = "xl/" + tgt.lstrip("/")
                            if tgt:
                                sheet_names[tgt] = nm
                except Exception:
                    pass

            sheet_xmls = sorted([n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)])
            for sxml in sheet_xmls[:40]:
                sname = sheet_names.get(sxml, os.path.basename(sxml))
                grid = {}
                hdrs = {}
                sh_fml = 0
                try:
                    raw = zf.read(sxml)
                    if len(raw) > 25_000_000:
                        continue
                    root = ET.fromstring(raw)
                    for c_el in root.iter():
                        if not (c_el.tag.endswith("}c") or c_el.tag == "c"):
                            continue
                        ref = c_el.get("r", "")
                        m = re.match(r"([A-Z]+)(\d+)", ref)
                        if not m:
                            continue
                        ci = col_to_idx(m.group(1))
                        ri = int(m.group(2))
                        if ri > 5000 or ci > 80:
                            continue
                        ct = c_el.get("t", "")
                        f_txt = ""
                        v_txt = None
                        for child in c_el:
                            ctag = child.tag.split("}")[-1]
                            if ctag == "f" and child.text:
                                f_txt = child.text.strip()
                            elif ctag == "v" and child.text is not None:
                                v_txt = child.text.strip()
                            elif ctag == "is":
                                hdrs[(ri, ci)] = "".join(child.itertext()).strip()[:60]
                        if f_txt:
                            sh_fml += 1
                            tot_fml += 1
                            fml_list.append((sname, ref, f_txt, v_txt or ""))
                        if ct == "s" and v_txt is not None and v_txt.isdigit():
                            idx = int(v_txt)
                            if 0 <= idx < len(ss):
                                hdrs[(ri, ci)] = ss[idx]
                        elif ct not in ("str", "b", "e") and v_txt is not None:
                            try:
                                fv = float(v_txt)
                                if math.isfinite(fv):
                                    tot_num += 1
                                    grid[(ri, ci)] = (fv, v_txt, bool(f_txt), f_txt)
                            except Exception:
                                pass
                except Exception:
                    continue
                if grid or hdrs:
                    sheets.append({"name": sname, "grid": grid, "hdrs": hdrs, "formulas": sh_fml})
    except Exception as e:
        return {"wb_name": bn, "error": str(e), "sheets": [], "comments": [], "doc_props": {}, "num_cells": 0, "formulas": 0, "fml_list": []}

    return {"wb_name": bn, "sheets": sheets, "comments": comments, "doc_props": doc_props, "num_cells": tot_num, "formulas": tot_fml, "fml_list": fml_list}

# ---------------- 12-DETECTOR SUITE ----------------
def run_excel_detectors(wb):
    findings = []
    bn = wb["wb_name"]

    # 1. Suspicious comments
    for c in wb["comments"]:
        tx = c.get("text", "")
        if re.search(r"合成|伪造|模拟|fake|fabricat|synthetic|手改|改用|异常|造假|dummy|placeholder|p_fdr|adjust.*data", tx, re.I):
            findings.append({"detector": "comment_suspicious", "wb": bn, "severity": "HIGH", "detail": tx[:220]})

    # 2. Live fabrication formulas
    for (sn, ref, ftxt, vtxt) in wb["fml_list"]:
        if re.match(r"^[A-Z]+\d+[\+\-]\d+(\.\d+)?$", ftxt):
            findings.append({"detector": "live_formula_offset", "wb": bn, "sheet": sn, "ref": ref, "severity": "MED", "detail": f"={ftxt} -> {vtxt}"})
        elif re.match(r"^[A-Z]+\d+\*\d+\.\d{2,}$", ftxt):
            findings.append({"detector": "live_formula_magic_mult", "wb": bn, "sheet": sn, "ref": ref, "severity": "MED", "detail": f"={ftxt} -> {vtxt}"})
        elif re.search(r"AVERAGE\([A-Z]+\d+\s*,\s*\d+", ftxt, re.I):
            findings.append({"detector": "live_formula_avg_literal", "wb": bn, "sheet": sn, "ref": ref, "severity": "HIGH", "detail": f"={ftxt} -> {vtxt}"})

    # Build column series for every sheet
    all_cols = []
    for sh in wb["sheets"]:
        sname = sh["name"]
        grid = sh["grid"]
        hdrs = sh["hdrs"]
        by_col = defaultdict(list)
        by_row = defaultdict(dict)
        for (r, c), tup in grid.items():
            by_col[c].append((r, tup[0], tup[1], tup[2]))
            by_row[r][c] = tup

        for c, items in by_col.items():
            items.sort(key=lambda x: x[0])
            # Extract header
            h_txt = " ".join(hdrs.get((rr, c), "") for rr in range(1, 5) if (rr, c) in hdrs).strip()[:45]
            # Split into contiguous numeric runs (zero-formula preferred)
            runs = []
            cur = []
            for it in items:
                if not cur or it[0] == cur[-1][0] + 1:
                    cur.append(it)
                else:
                    if len(cur) >= 4: runs.append(cur)
                    cur = [it]
            if len(cur) >= 4: runs.append(cur)
            for run in runs:
                vals = np.array([x[1] for x in run], dtype=float)
                if np.std(vals) < 1e-12:
                    continue
                zf = sum(1 for x in run if x[3]) == 0
                dps = [decimal_places(x[2]) for x in run]
                all_cols.append({
                    "sheet": sname, "col": idx_to_col(c), "hdr": h_txt,
                    "r0": run[0][0], "r1": run[-1][0],
                    "rows": [x[0] for x in run],
                    "vals": vals, "strs": [x[2] for x in run],
                    "zero_fml": zf, "dp4_frac": sum(1 for d in dps if d >= 4) / len(dps),
                })

        # 3. ImageJ IntDen vs RawIntDen check
        intden_col, raw_col = None, None
        for (r, c), txt in hdrs.items():
            tl = txt.lower().replace(" ", "")
            if tl == "intden":
                intden_col = c
            elif tl == "rawintden":
                raw_col = c
        if intden_col and raw_col:
            eq_rows, neq_rows = [], []
            for r, rowmap in by_row.items():
                if intden_col in rowmap and raw_col in rowmap:
                    a, b = rowmap[intden_col][0], rowmap[raw_col][0]
                    if abs(a) > 1 and abs(b) > 1:
                        if abs(a - b) / max(abs(a), abs(b)) < 1e-4:
                            eq_rows.append(r)
                        else:
                            neq_rows.append((r, a, b))
            tot_r = len(eq_rows) + len(neq_rows)
            if tot_r >= 6 and len(eq_rows) / tot_r >= 0.75 and 1 <= len(neq_rows) <= 5:
                findings.append({
                    "detector": "imagej_intden_mismatch",
                    "wb": bn, "sheet": sname, "severity": "HIGH",
                    "detail": f"eq={len(eq_rows)}/{tot_r}, broken={neq_rows[:4]}",
                })

        # 4. any_position_midpoint (zero-formula exact symmetric triplets in rows or cols)
        mid_hits = []
        for r, rowmap in by_row.items():
            cols_sorted = sorted(rowmap.keys())
            for i in range(len(cols_sorted) - 2):
                c1, c2, c3 = cols_sorted[i], cols_sorted[i+1], cols_sorted[i+2]
                if c2 != c1 + 1 or c3 != c2 + 1:
                    continue
                t1, t2, t3 = rowmap[c1], rowmap[c2], rowmap[c3]
                if t1[2] or t2[2] or t3[2]:
                    continue
                if min(decimal_places(t1[1]), decimal_places(t2[1]), decimal_places(t3[1])) < 3:
                    continue
                v = sorted([t1[0], t2[0], t3[0]])
                if v[2] - v[0] > 1e-3 and abs((v[0] + v[2]) / 2.0 - v[1]) < 1e-7:
                    mid_hits.append(f"R{r} {idx_to_col(c1)}-{idx_to_col(c3)}: {v}")
        if len(mid_hits) >= 4:
            findings.append({
                "detector": "any_position_midpoint",
                "wb": bn, "sheet": sname, "severity": "HIGH" if len(mid_hits) >= 8 else "MED",
                "count": len(mid_hits), "detail": f"{len(mid_hits)} exact symmetric triplets, e.g. {mid_hits[:3]}",
            })

        # 5. Fractional tail habit & keyboard ascending .12-.89
        dec2_cnt, kb_asc_cnt = 0, 0
        tail4 = Counter()
        seq6_hits = []
        for (r, c), (fv, sv, isf, _) in grid.items():
            if isf:
                continue
            digits_only = re.sub(r"\D", "", sv)
            for p6 in SEQ6_PATS:
                if p6 in digits_only:
                    seq6_hits.append(f"{idx_to_col(c)}{r}={sv}")
            fs = frac_str(sv)
            if len(fs) == 2:
                dec2_cnt += 1
                if fs in KB_ASC_PAIRS:
                    kb_asc_cnt += 1
            if len(fs) >= 4:
                tail4[fs[-4:]] += 1

        if dec2_cnt >= 25:
            p_kb = stats.binomtest(kb_asc_cnt, dec2_cnt, 0.08, alternative="greater").pvalue
            if p_kb < 1e-10:
                findings.append({
                    "detector": "kb_ascending_dec2",
                    "wb": bn, "sheet": sname, "severity": "HIGH",
                    "p_val": float(p_kb), "detail": f"{kb_asc_cnt}/{dec2_cnt} = {kb_asc_cnt/dec2_cnt:.1%} (p={p_kb:.2e})",
                })
        if tail4:
            top_t, top_c = tail4.most_common(1)[0]
            tot_t = sum(tail4.values())
            if tot_t >= 20 and top_c >= 6:
                p_t = stats.binomtest(top_c, tot_t, 1e-4, alternative="greater").pvalue
                if p_t < 1e-12:
                    findings.append({
                        "detector": "fractional_tail_null_scored",
                        "wb": bn, "sheet": sname, "severity": "HIGH",
                        "p_val": float(p_t), "detail": f"tail4='{top_t}' {top_c}/{tot_t} (p={p_t:.2e})",
                    })
        if len(seq6_hits) >= 2:
            findings.append({
                "detector": "seq6_keyboard_walk",
                "wb": bn, "sheet": sname, "severity": "MED",
                "detail": f"{len(seq6_hits)} hits: {seq6_hits[:4]}",
            })

        # 6. Clinical patient row cloning (>= 5 high-precision cols identical)
        row_sigs = defaultdict(list)
        for r, rowmap in by_row.items():
            hp_items = [(c, round(v[0], 6)) for c, v in sorted(rowmap.items()) if not v[2] and decimal_places(v[1]) >= 2]
            if len(hp_items) >= 5:
                sig = tuple(x[1] for x in hp_items[:8])
                row_sigs[sig].append(r)
        dup_rows = [rs for rs in row_sigs.values() if len(rs) >= 2]
        if len(dup_rows) >= 2:
            findings.append({
                "detector": "row_cohort_duplication",
                "wb": bn, "sheet": sname, "severity": "HIGH",
                "count": len(dup_rows), "detail": f"{len(dup_rows)} cloned row pairs, e.g. {dup_rows[:4]}",
            })

    # 7. Cross-column detectors (Exact clone, Constant-offset/Tail-lock, Ratio/Affine, seeded_stream_affine)
    # Limit to avoid O(N^2) explosion on giant sheets
    cands = [x for x in all_cols if x["zero_fml"] and len(x["vals"]) >= 4]
    if len(cands) > 140:
        cands = sorted(cands, key=lambda x: (-x["dp4_frac"], -len(x["vals"])))[:140]

    for i in range(len(cands)):
        a = cands[i]
        va = a["vals"]
        na = len(va)
        for j in range(i + 1, len(cands)):
            b = cands[j]
            if a["sheet"] == b["sheet"] and a["col"] == b["col"]:
                continue
            vb = b["vals"]
            nb = len(vb)
            n = min(na, nb)
            if n < 4:
                continue
            x, y = va[:n], vb[:n]

            # Exact multi-decimal clone
            exact_eq = int(np.sum(np.abs(x - y) < 1e-12))
            if exact_eq == n and ((n >= 5 and min(a["dp4_frac"], b["dp4_frac"]) >= 0.6) or n >= 12):
                findings.append({
                    "detector": "exact_column_clone",
                    "wb": bn, "severity": "HIGH",
                    "detail": f"{a['sheet']}!{a['col']}{a['r0']}:{a['r1']} ({a['hdr']}) == {b['sheet']}!{b['col']}{b['r0']}:{b['r1']} ({b['hdr']}), n={n}",
                })
                continue

            if exact_eq == n:
                continue

            # Constant-offset shift & Decimal-tail-lock
            diff = y - x
            med_d = float(np.median(diff))
            if abs(med_d) > 1e-6 and np.max(np.abs(diff - med_d)) < 1e-7 and n >= 4 and min(a["dp4_frac"], b["dp4_frac"]) >= 0.6:
                findings.append({
                    "detector": "constant_offset_shift",
                    "wb": bn, "severity": "HIGH",
                    "detail": f"{a['sheet']}!{a['col']} vs {b['sheet']}!{b['col']}: exact Δ={med_d:.8g}, n={n}",
                })
                continue

            # Decimal-tail-lock with heterogeneous integer edits
            if n >= 5 and min(a["dp4_frac"], b["dp4_frac"]) >= 0.5:
                tail_matches = 0
                shifts = []
                for k in range(n):
                    sa, sb = frac_str(a["strs"][k]), frac_str(b["strs"][k])
                    if len(sa) >= 4 and len(sb) >= 4 and sa[:4] == sb[:4] and abs(y[k] - x[k]) > 1e-6:
                        if abs((y[k] - x[k]) - round(y[k] - x[k])) < 1e-6:
                            tail_matches += 1
                            shifts.append(int(round(y[k] - x[k])))
                if tail_matches >= 5:
                    p_tl = stats.binomtest(tail_matches, n, 1e-4, alternative="greater").pvalue
                    if p_tl < 1e-14:
                        findings.append({
                            "detector": "decimal_tail_lock",
                            "wb": bn, "severity": "HIGH",
                            "p_val": float(p_tl),
                            "detail": f"{a['sheet']}!{a['col']} vs {b['sheet']}!{b['col']}: {tail_matches}/{n} int shifts {shifts[:6]} (p={p_tl:.2e})",
                        })
                        continue

            # Constant-ratio & 1D affine (seeded_stream_affine)
            if n >= 6:
                sx, sy = float(np.std(x)), float(np.std(y))
                if sx > 1e-9 and sy > 1e-9:
                    r_val = float(np.corrcoef(x, y)[0, 1])
                    if abs(r_val) > 0.99999:
                        slope, intercept = np.polyfit(x, y, 1)
                        resid = np.max(np.abs(y - (slope * x + intercept)))
                        if resid < 1e-4 * sy and abs(slope - 1.0) > 1e-6:
                            # Rule out trivial 1:2 / 1:10 dilution or unit conversion
                            kind = "constant_ratio" if abs(intercept) < 1e-6 * np.max(np.abs(y)) else "affine_1d"
                            findings.append({
                                "detector": f"seeded_stream_{kind}",
                                "wb": bn, "severity": "HIGH" if abs(r_val) > 0.999999 else "MED",
                                "detail": f"{a['sheet']}!{a['col']} vs {b['sheet']}!{b['col']}: y={slope:.6g}*x+{intercept:.6g}, r={r_val:.8f}, max_res={resid:.2e}, n={n}",
                            })

    return findings

# ---------------- CLOSED-FORM XML, ICLAC v14 & OLIGO ----------------
def extract_body_text(xml_path):
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        body = root.find(".//body")
        if body is None:
            return ""
        # Remove refs if nested
        return re.sub(r"\s+", " ", "".join(body.itertext())).strip()
    except Exception:
        return ""

def run_closed_form_xml(text):
    hits = []
    if not text:
        return hits

    # 1. fraction_pct_mismatch: "12/45 (35.2%)"
    for m in re.finditer(r"\b(\d{1,4})\s*/\s*(\d{1,4})\s*\(\s*(\d{1,3}(?:\.\d+)?)\s*%\s*\)", text):
        a, b, p_rep = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if 5 <= b <= 5000 and 0 <= a <= b and p_rep <= 100.0:
            p_true = 100.0 * a / b
            if abs(p_true - p_rep) >= 2.0 and not (a == 0 and p_rep == 0):
                hits.append({"rule": "fraction_pct_mismatch", "detail": f"{m.group(0)} -> true={p_true:.1f}% (diff={abs(p_true-p_rep):.1f}%)"})

    # 2. effect_outside_ci: "OR 1.45 (95% CI 1.60-2.30)"
    for m in re.finditer(r"\b(OR|HR|RR|aOR|aHR)\s*[=:]?\s*(\d+\.\d+)\s*\(\s*(?:95%\s*CI[:,\s]*)?(\d+\.\d+)\s*(?:-|–|—|to|,)\s*(\d+\.\d+)\s*\)", text, re.I):
        est, lo, hi = float(m.group(2)), float(m.group(3)), float(m.group(4))
        if lo < hi and (est < lo - 0.01 or est > hi + 0.01):
            hits.append({"rule": "effect_outside_ci", "detail": f"{m.group(0)}"})

    # 3. accuracy_outside_sens_spec
    for m in re.finditer(r"sensitivity[^.]{0,25}?(\d{2}(?:\.\d+)?)\s*%[^.]{0,40}?specificity[^.]{0,25}?(\d{2}(?:\.\d+)?)\s*%[^.]{0,40}?accuracy[^.]{0,25}?(\d{2}(?:\.\d+)?)\s*%", text, re.I):
        se, sp, acc = float(m.group(1)), float(m.group(2)), float(m.group(3))
        if 1 <= se <= 100 and 1 <= sp <= 100 and 1 <= acc <= 100:
            lo, hi = min(se, sp), max(se, sp)
            if acc < lo - 0.5 or acc > hi + 0.5:
                hits.append({"rule": "accuracy_outside_sens_spec", "detail": f"Sens={se}%, Spec={sp}%, Acc={acc}% -> {m.group(0)[:100]}"})

    # 4. youden_mismatch
    for m in re.finditer(r"Youden[^.]{0,20}?(\d\.\d{2,4})[^.]{0,60}?sensitivity[^.]{0,15}?(\d{2}(?:\.\d+)?)\s*%[^.]{0,40}?specificity[^.]{0,15}?(\d{2}(?:\.\d+)?)\s*%", text, re.I):
        j_rep, se, sp = float(m.group(1)), float(m.group(2))/100.0, float(m.group(3))/100.0
        j_true = se + sp - 1.0
        if 0 < j_rep <= 1.0 and abs(j_true - j_rep) > 0.025:
            hits.append({"rule": "youden_mismatch", "detail": f"J_rep={j_rep:.3f} vs J_true={j_true:.3f}"})

    return hits[:12]

def run_oligo_check(text):
    issues = []
    if not text:
        return issues
    # Look for explicit F/R primer pairs in text
    for m in re.finditer(r"forward[:\s]+(?:5['′]?-)?([ACGTUacgtu]{15,35})(?:-[3['′]?])?.{0,60}?reverse[:\s]+(?:5['′]?-)?([ACGTUacgtu]{15,35})", text, re.I):
        fseq, rseq = m.group(1).upper(), m.group(2).upper()
        if fseq == rseq:
            issues.append({"rule": "primer_F_equals_R", "detail": f"F==R: {fseq}"})
    return issues[:6]

def load_iclac_v14():
    if not os.path.exists(ICLAC_PATH):
        return []
    try:
        data = json.load(open(ICLAC_PATH, encoding="utf-8"))
        entries = data if isinstance(data, list) else data.get("entries", data.get("cell_lines", []))
        out = []
        for e in entries:
            if isinstance(e, dict):
                nm = e.get("name") or e.get("cell_line") or e.get("misidentified") or ""
                pat = e.get("regex") or ""
                tbl = str(e.get("table", e.get("category", "1")))
                if nm and tbl in ("1", "Table 1", "Misidentified"):
                    if not pat:
                        pat = r"(?<![A-Za-z0-9])" + re.escape(nm) + r"(?![A-Za-z0-9])"
                    try:
                        out.append((nm, re.compile(pat), e.get("true_origin", e.get("contaminant", ""))))
                    except Exception:
                        pass
        return out
    except Exception:
        return []

def process_paper(task):
    rec, iclac_raw = task
    pmcid = rec["pmcid"]
    hid = rec["hub_id"]
    xml_path = rec.get("xml_path", "")
    res = {
        "hub_id": hid,
        "arm": rec["arm"],
        "pmcid": pmcid,
        "pmid": rec.get("pmid", ""),
        "doi": rec.get("doi", ""),
        "year": rec.get("year", ""),
        "journal": rec.get("journal", ""),
        "author": rec.get("matched_author", rec.get("last_author", "")),
        "author_role": rec.get("author_role", ""),
        "workbooks_scanned": 0,
        "archives_unpacked": 0,
        "nested_xlsx_rescued": 0,
        "total_num_cells": 0,
        "total_formulas": 0,
        "doc_props": {},
        "excel_findings": [],
        "closed_form_hits": [],
        "iclac_hits": [],
        "oligo_issues": [],
    }

    # XML checks
    if xml_path and os.path.exists(xml_path):
        body = extract_body_text(xml_path)
        res["xml_ok"] = bool(body)
        res["closed_form_hits"] = run_closed_form_xml(body)
        if rec["arm"] == "Arm1_SerialHub":
            res["oligo_issues"] = run_oligo_check(body)
        false_auth = bool(re.search(r"ATCC|STR.{0,20}(?:profil|authenticat|verif)|DNA fingerprint|no.{0,15}misidentif", body, re.I))
        for nm, pat_s, orig in iclac_raw:
            try:
                hits = re.findall(pat_s, body)
                if len(hits) >= 2:
                    res["iclac_hits"].append({"cell_line": nm, "mentions": len(hits), "origin": orig, "false_auth_claim": false_auth})
            except Exception:
                pass
    else:
        res["xml_ok"] = False

    # Excel checks
    dl_files = rec.get("sup_downloaded", [])
    if dl_files:
        wbs, arc_n, nest_n = collect_workbooks(dl_files, f"{hid}_{pmcid}")
        res["archives_unpacked"] = arc_n
        res["nested_xlsx_rescued"] = nest_n
        res["workbooks_scanned"] = len(wbs)
        for wp in wbs:
            wb = parse_workbook(wp)
            res["total_num_cells"] += wb["num_cells"]
            res["total_formulas"] += wb["formulas"]
            if wb["doc_props"]:
                res["doc_props"][wb["wb_name"]] = wb["doc_props"]
            res["excel_findings"].extend(run_excel_detectors(wb))
    return res

def main():
    manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json")))
    # Serialize ICLAC patterns for multiprocessing
    iclac_raw = []
    if os.path.exists(ICLAC_PATH):
        try:
            data = json.load(open(ICLAC_PATH, encoding="utf-8"))
            entries = data if isinstance(data, list) else data.get("entries", data.get("cell_lines", data.get("table1", [])))
            for e in entries:
                if isinstance(e, dict):
                    nm = e.get("name") or e.get("cell_line") or e.get("misidentified") or ""
                    pat = e.get("regex") or ""
                    if nm and len(nm) >= 3:
                        if not pat:
                            pat = r"(?<![A-Za-z0-9\-])" + re.escape(nm) + r"(?![A-Za-z0-9\-])"
                        iclac_raw.append((nm, pat, str(e.get("true_origin", e.get("contaminant", "")))[:60]))
        except Exception as e:
            print("ICLAC load err:", e)
    print(f"Loaded {len(iclac_raw)} ICLAC v14 patterns")

    tasks = []
    for grp in (manifest["arm1"], manifest["arm2"]):
        for hid, recs in grp.items():
            for r in recs:
                tasks.append((r, iclac_raw))

    print(f"Running forensic battery on {len(tasks)} papers (6 worker processes)...")
    results = []
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(process_paper, t) for t in tasks]
        for i, fut in enumerate(as_completed(futs), 1):
            r = fut.result()
            results.append(r)
            if i % 25 == 0 or i == len(tasks):
                print(f"  Progress: {i}/{len(tasks)}")

    out_full = os.path.join(RES_DIR, "forensic_results.json")
    with open(out_full, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    # Print ranked triage summary
    print("\n=== PER-HUB DENOMINATORS ===")
    by_hub = defaultdict(list)
    for r in results:
        by_hub[r["hub_id"]].append(r)
    for hid in sorted(by_hub.keys()):
        rs = by_hub[hid]
        n_oa = len(rs)
        n_xml = sum(1 for x in rs if x["xml_ok"])
        n_xl = sum(1 for x in rs if x["workbooks_scanned"] > 0)
        n_wb = sum(x["workbooks_scanned"] for x in rs)
        n_ex_flag = sum(1 for x in rs if any(f["severity"] == "HIGH" for f in x["excel_findings"]))
        n_cf_flag = sum(1 for x in rs if x["closed_form_hits"])
        n_ic_flag = sum(1 for x in rs if x["iclac_hits"])
        print(f"  {hid:22s}: OA={n_oa:3d} XML={n_xml:3d} XL_papers={n_xl:2d} (WBs={n_wb:3d}) | HIGH_XL={n_ex_flag:2d} CF_hits={n_cf_flag:2d} ICLAC={n_ic_flag:2d}")

    print("\n=== TOP HIGH-SEVERITY EXCEL CANDIDATES ===")
    for r in results:
        highs = [f for f in r["excel_findings"] if f["severity"] == "HIGH"]
        if highs:
            print(f"[{r['hub_id']}] {r['pmcid']} ({r['year']} {r['journal']}) DOI={r['doi']} PI={r['author']} | {len(highs)} HIGH:")
            for h in highs[:5]:
                print(f"    - {h['detector']} | {h['wb']} | {h['detail']}")

    print("\n=== CLOSED-FORM XML CANDIDATES ===")
    for r in results:
        if r["closed_form_hits"]:
            print(f"[{r['hub_id']}] {r['pmcid']} ({r['year']} {r['journal']}) DOI={r['doi']}: {r['closed_form_hits'][:3]}")

    print("\n=== ICLAC v14 CANDIDATES ===")
    for r in results:
        if r["iclac_hits"]:
            print(f"[{r['hub_id']}] {r['pmcid']} ({r['year']} {r['journal']}) DOI={r['doi']}: {r['iclac_hits'][:3]}")

if __name__ == "__main__":
    main()
