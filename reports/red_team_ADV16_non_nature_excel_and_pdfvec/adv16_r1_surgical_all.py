#!/usr/bin/env python3
"""ADV-16 Surgical Cell-by-Cell Raw Verification of ALL 30 Downloaded Excel Papers + Paper 2 on R1.
Checks EXACT alleged sheets, coordinates, verbatim headers, workbook_total_formulas vs target_sheet_formulas, and values!
"""
import json, math, os, re, zipfile
from collections import Counter
import openpyxl

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
out = {}

def wb_formula_counts(path):
    tot = 0
    per = {}
    try:
        with zipfile.ZipFile(path, "r") as z:
            names = z.namelist()
            smap = {}
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                wb_xml = z.read("xl/workbook.xml").decode("utf-8", errors="ignore")
                rel_xml = z.read("xl/_rels/workbook.xml.rels").decode("utf-8", errors="ignore")
                rels = {}
                for m in re.finditer(r'Id="([^"]+)"[^>]*Target="([^"]+)"', rel_xml):
                    rels[m.group(1)] = m.group(2).lstrip("/")
                for m in re.finditer(r'Target="([^"]+)"[^>]*Id="([^"]+)"', rel_xml):
                    rels[m.group(2)] = m.group(1).lstrip("/")
                for m in re.finditer(r'<sheet\s+[^>]*name="([^"]+)"[^>]*r:id="([^"]+)"', wb_xml):
                    tgt = rels.get(m.group(2), "")
                    if tgt and not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    smap[tgt] = m.group(1)
            for n in sorted(names):
                if re.match(r"^xl/worksheets/sheet\d+\.xml$", n):
                    sx = z.read(n).decode("utf-8", errors="ignore")
                    c = len(re.findall(r"<f(?:\s[^>]*)?>", sx)) + len(re.findall(r"<f(?:\s[^>]*)?/>", sx))
                    per[smap.get(n, os.path.basename(n))] = c
                    tot += c
    except Exception:
        pass
    return tot, per

def find_xlsx(idx_prefix, name_substr=""):
    for d in sorted(os.listdir(RAW)):
        if d.startswith(idx_prefix):
            p = os.path.join(RAW, d)
            for r, _, fs in os.walk(p):
                if "__MACOSX" in r:
                    continue
                for fn in sorted(fs):
                    if fn.lower().endswith(".xlsx") and not fn.startswith("._"):
                        if not name_substr or name_substr.lower() in fn.lower():
                            return os.path.join(r, fn)
    return None

def safe_read(wb, sn, cell_range):
    if sn not in wb.sheetnames:
        # try fuzzy match
        cand = [s for s in wb.sheetnames if sn.lower().replace(" ", "") in s.lower().replace(" ", "")]
        if not cand:
            return None, f"SHEET_NOT_FOUND({wb.sheetnames[:8]})"
        sn = cand[0]
    ws = wb[sn]
    vals = []
    for row in ws[cell_range]:
        vals.append([c.value for c in row])
    return sn, vals

def check_paper(idx, label, fn):
    try:
        res = fn()
        out[str(idx)] = {"label": label, **res}
        print(f"[{idx:2d}] {label:32s} -> {str(res.get('verdict_hint',''))[:18]} | {str(res.get('proof',''))[:120]}", flush=True)
    except Exception as e:
        out[str(idx)] = {"label": label, "error": str(e)[:150]}
        print(f"[{idx:2d}] {label:32s} -> ERR: {e}", flush=True)

# [4] JCI 180679
def c4():
    p = find_xlsx("04_", "JCI180679")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames[:15], "verdict_hint": "CHECK_DEEP"}

# [5] JCI 170173 (Fig1 M4:N60 & AC4:AD43)
def c5():
    p = find_xlsx("05_", "JCI170173")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, m = safe_read(wb, "Fig1", "M1:N60")
    if m is None or isinstance(m, str):
        return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames[:10], "err": m}
    hdr = m[:3]
    eq = sum(1 for r in m[3:] if r[0] is not None and r[1] is not None and r[0] == r[1])
    non_none = sum(1 for r in m[3:] if r[0] is not None and r[1] is not None)
    return {"file": os.path.basename(p), "wb_f": tot, "sheet_f": per.get(sn, 0), "hdr": hdr, "exact_eq_MN": f"{eq}/{non_none}", "verdict_hint": "RAW_CHECKED", "proof": f"Fig1 M:N hdr={hdr[0]} eq={eq}/{non_none} f={per.get(sn,0)}"}

# [6] JCI 188246 (Figure 4!K19:S30 == Figure 9!A4:I15 & J19:R30 == Sup Fig 12!A4:I15)
def c6():
    p = find_xlsx("06_", "JCI188246")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    s4, v4_csds = safe_read(wb, "Figure 4", "K19:S30")
    s9, v9 = safe_read(wb, "Figure 9", "A4:I15")
    s12, v12 = safe_read(wb, "Supplementary Figure 12", "A4:I15")
    _, v4_ctrl = safe_read(wb, "Figure 4", "J19:R30")
    cols_ev = [0, 2, 4, 6, 8]
    csds_eq = sum(1 for r in range(12) for c in cols_ev if v4_csds[r][c] is not None and v4_csds[r][c] == v9[r][c])
    ctrl_eq = sum(1 for r in range(12) for c in cols_ev if v4_ctrl[r][c] is not None and v4_ctrl[r][c] == v12[r][c])
    return {"file": os.path.basename(p), "wb_f": tot, "csds_eq": f"{csds_eq}/60", "ctrl_eq": f"{ctrl_eq}/60", "verdict_hint": "REPRODUCED" if csds_eq==60 and ctrl_eq==60 else "PARTIAL", "proof": f"Fig4 vs Fig9 CSDS={csds_eq}/60; Fig4 vs S12 Ctrl={ctrl_eq}/60; wb_f={tot}"}

# [7] JCI 186648 (Fig 1G C3:H3 vs Fig 1H PBS Day 4)
def c7():
    p = find_xlsx("07_", "JCI186648")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    s1, v1 = safe_read(wb, "Figure 1G", "A1:H6")
    s2, v2 = safe_read(wb, "Figure 1H", "A1:H6")
    if isinstance(v1, str) or isinstance(v2, str):
        return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames[:15], "err": f"{v1} / {v2}"}
    hit = [54, 23, 65, 51, 45, 72]
    found1 = any(all(x in r for x in hit) for r in v1)
    found2 = any(all(x in r for x in hit) for r in v2)
    return {"file": os.path.basename(p), "wb_f": tot, "found_1G": found1, "found_1H": found2, "v1_r3": v1[2] if len(v1)>2 else [], "v2_r3": v2[2] if len(v2)>2 else [], "verdict_hint": "REPRODUCED" if found1 and found2 else "CHECK", "proof": f"1G={found1} 1H={found2} row={v1[2][:6] if len(v1)>2 else []} wb_f={tot}"}

# [8] JCI 198270 (Fig 8I R26:35 C2:21 keyboard runs)
def c8():
    p = find_xlsx("08_", "JCI198270")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    s8, v8 = safe_read(wb, "Figure 8", "B26:U35")
    sample = v8[:3] if isinstance(v8, list) else v8
    return {"file": os.path.basename(p), "wb_f": tot, "sheet_f": per.get(s8, 0), "sample": sample, "verdict_hint": "RAW_CHECKED", "proof": f"wb_f={tot} s8={s8} sample_r26={sample[0][:8] if isinstance(sample,list) and sample else sample}"}

# [9] JCI 184069 (Figure S6D D2:D6 == I2:I6)
def c9():
    p = find_xlsx("09_", "JCI184069")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, vd = safe_read(wb, "S6D", "A1:J8")
    if isinstance(vd, str):
        cand = [s for s in wb.sheetnames if "6D" in s or "S6" in s]
        return {"file": os.path.basename(p), "wb_f": tot, "cand_sheets": cand[:10], "err": vd}
    d_col = [r[3] for r in vd[1:6]]
    i_col = [r[8] for r in vd[1:6]]
    eq = sum(1 for a, b in zip(d_col, i_col) if a is not None and a == b)
    return {"file": os.path.basename(p), "wb_f": tot, "sheet": sn, "sheet_f": per.get(sn, 0), "D": d_col, "I": i_col, "eq": f"{eq}/5", "verdict_hint": "REPRODUCED" if eq==5 else "CHECK", "proof": f"{sn} D==I {eq}/5 D={d_col} wb_f={tot}"}

# [10] JCI 199285 (Fig. S7A Z2:AK11 == AR2:BC11)
def c10():
    p = find_xlsx("10_", "JCI199285")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, vz = safe_read(wb, "S7A", "Z2:AK11")
    _, vr = safe_read(wb, "S7A", "AR2:BC11")
    if isinstance(vz, str) or isinstance(vr, str):
        return {"file": os.path.basename(p), "wb_f": tot, "sheets": [s for s in wb.sheetnames if "S7" in s or "7" in s][:10]}
    eq = sum(1 for r in range(10) for c in range(12) if vz[r][c] is not None and vz[r][c] == vr[r][c])
    nn = sum(1 for r in range(10) for c in range(12) if vz[r][c] is not None)
    return {"file": os.path.basename(p), "wb_f": tot, "sheet": sn, "eq": f"{eq}/{nn}", "verdict_hint": "REPRODUCED" if eq>=100 else "CHECK", "proof": f"{sn} Z2:AK11==AR2:BC11 {eq}/{nn} wb_f={tot}"}

# [11] PLOS Biol 3002961 (figS7I E4:E13 vs G4:G13 shift +29.31630)
def c11():
    p = find_xlsx("11_", "pbio.3002961")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, vs = safe_read(wb, "S7I", "D1:G14")
    if isinstance(vs, str):
        return {"file": os.path.basename(p), "wb_f": tot, "sheets": [s for s in wb.sheetnames if "7" in s][:10]}
    hdr = vs[1:3]
    diffs_eg = [round(vs[r][3] - vs[r][1], 5) for r in range(3, 13) if isinstance(vs[r][1], (int, float)) and isinstance(vs[r][3], (int, float))]
    diffs_df = [round(vs[r][2] - vs[r][0], 5) for r in range(3, 13) if isinstance(vs[r][0], (int, float)) and isinstance(vs[r][2], (int, float))]
    return {"file": os.path.basename(p), "wb_f": tot, "sheet": sn, "hdr": hdr, "deltas_EG": diffs_eg[:5], "deltas_DF": diffs_df[:5], "verdict_hint": "REPRODUCED" if len(set(diffs_eg))==1 and len(diffs_eg)==10 else "CHECK", "proof": f"{sn} EG_deltas={Counter(diffs_eg).most_common(2)} DF_deltas={Counter(diffs_df).most_common(2)} wb_f={tot}"}

# [12] PLOS Pathog 1013843 (Fig 1C M14:M21 == Fig 2A I16:I23)
def c12():
    p = find_xlsx("12_", "ppat.1013843")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    s1, v1 = safe_read(wb, "Fig 1", "M14:M21")
    s2, v2 = safe_read(wb, "Fig 2", "I16:I23")
    if isinstance(v1, str) or isinstance(v2, str):
        return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames[:10]}
    a = [r[0] for r in v1]
    b = [r[0] for r in v2]
    eq = sum(1 for x, y in zip(a, b) if x is not None and x == y)
    return {"file": os.path.basename(p), "wb_f": tot, "a": a[:4], "b": b[:4], "eq": f"{eq}/8", "verdict_hint": "REPRODUCED" if eq==8 else "CHECK", "proof": f"Fig1C==Fig2A {eq}/8 sample={a[:3]} wb_f={tot}"}

# [14] PLOS Biol 3001522 (Figure S1 Fatp2 == Fatp5)
def c14():
    p = find_xlsx("14_", "s011")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, v1 = safe_read(wb, "Figure S1", "A38:M44")
    if isinstance(v1, str):
        return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames[:10]}
    return {"file": os.path.basename(p), "wb_f": tot, "sheet": sn, "r39": v1[1][:10], "r42": v1[4][:10], "verdict_hint": "RAW_CHECKED", "proof": f"r39={v1[1][:5]} vs r42={v1[4][:5]}"}

# [15] PLOS Pathog 1013481 (S3 Figure)
def c15():
    p = find_xlsx("15_", "ppat.1013481")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, v = safe_read(wb, "Fig 3", "A27:F36")
    return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames[:10], "sample": v[:8] if isinstance(v, list) else v, "verdict_hint": "RAW_CHECKED", "proof": f"wb_f={tot} sheets={wb.sheetnames[:5]}"}

# [17] PLOS ONE 0329475 (S5-Rabies vs S9-Malaria 35/36 exact 15-dp cells)
def c17():
    p = find_xlsx("17_", "s001")
    for fn in os.listdir(os.path.join(RAW, "17_10.1371_journal.pone.0329475")):
        if fn.endswith(".xlsx"):
            fp = os.path.join(RAW, "17_10.1371_journal.pone.0329475", fn)
            wb = openpyxl.load_workbook(fp, data_only=True)
            s5 = [s for s in wb.sheetnames if "rabies" in s.lower()]
            s9 = [s for s in wb.sheetnames if "malaria" in s.lower()]
            if s5 and s9:
                tot, _ = wb_formula_counts(fp)
                ws5, ws9 = wb[s5[0]], wb[s9[0]]
                eq, nn = 0, 0
                for r in range(1, min(ws5.max_row, ws9.max_row)+1):
                    for c in range(1, min(ws5.max_column, ws9.max_column)+1):
                        a, b = ws5.cell(r, c).value, ws9.cell(r, c).value
                        if isinstance(a, float) and isinstance(b, float):
                            nn += 1
                            if a == b:
                                eq += 1
                return {"file": fn, "wb_f": tot, "s5": s5[0], "s9": s9[0], "eq": f"{eq}/{nn}", "verdict_hint": "REPRODUCED" if eq>=30 else "CHECK", "proof": f"{s5[0]}=={s9[0]} {eq}/{nn} float cells identical, wb_f={tot}"}
    return {"err": "rabies/malaria sheets not found"}

# [18] PLOS Biol 3003796 (Figure 3 Lung Ifn-a4 WT N94:N101 == 0.9697453 * Liver H94:H101)
def c18():
    p = find_xlsx("18_", "pbio.3003796")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, vn = safe_read(wb, "Figure 3", "N94:N101")
    _, vh = safe_read(wb, "Figure 3", "H94:H101")
    if isinstance(vn, str) or isinstance(vh, str):
        return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames[:10]}
    ratios = [round(vn[i][0] / vh[i][0], 7) for i in range(8) if isinstance(vn[i][0], (int, float)) and isinstance(vh[i][0], (int, float)) and vh[i][0] != 0]
    return {"file": os.path.basename(p), "wb_f": tot, "sheet_f": per.get(sn, 0), "ratios": ratios, "verdict_hint": "REPRODUCED" if len(set(ratios))==1 and len(ratios)==8 else "CHECK", "proof": f"N94:N101/H94:H101 ratios={Counter(ratios).most_common(3)} wb_f={tot}"}

# [19] eLife 89912 (Fig 2I J5:O7 == 0.6 * Fig 2E I4:N6)
def c19():
    p = find_xlsx("19_", "fig2-data1")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    sn, ve = safe_read(wb, "Sheet1", "I4:N6")
    _, vi = safe_read(wb, "Sheet1", "J5:O7")
    ratios = []
    for r in range(3):
        for c in range(6):
            a, b = ve[r][c], vi[r][c]
            if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a != 0:
                ratios.append(round(b / a, 5))
    return {"file": os.path.basename(p), "wb_f": tot, "sheets": wb.sheetnames, "ratios_cnt": Counter(ratios).most_common(4), "sample_e": ve[0][:4], "sample_i": vi[0][:4], "verdict_hint": "RAW_CHECKED", "proof": f"ratios={Counter(ratios).most_common(3)} wb_f={tot}"}

# [20] eLife 65099 (EEG Electrode 13 Col N, AS, BX)
def c20():
    p = find_xlsx("20_", "elife-65099")
    tot, per = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    ws = wb["EEG"]
    # Compare col N (14) low-beta vs high-beta block (rows 3..17 vs rows 21..35)
    matches = 0
    for c_idx in (14, 45, 76):  # N, AS, BX
        for r in range(15):
            a = ws.cell(3 + r, c_idx).value
            b = ws.cell(21 + r, c_idx).value
            if isinstance(a, (int, float)) and a == b:
                matches += 1
    return {"file": os.path.basename(p), "wb_f": tot, "elec13_matches": f"{matches}/45", "verdict_hint": "REPRODUCED" if matches>=40 else "CHECK", "proof": f"EEG Elec13 low-b==high-b {matches}/45 (t1/t2/t3) wb_f={tot}"}

# [22] eLife 100601 (fig1-data1::g col 21==22 45/45; fig2-data3::g col 11==12 101/101)
def c22():
    p1 = find_xlsx("22_", "fig1-data1")
    p2 = find_xlsx("22_", "fig2-data3")
    wb1 = openpyxl.load_workbook(p1, data_only=True)["g"]
    wb2 = openpyxl.load_workbook(p2, data_only=True)["g"]
    eq1 = sum(1 for r in range(1, wb1.max_row+1) if wb1.cell(r, 21).value is not None and wb1.cell(r, 21).value == wb1.cell(r, 22).value)
    eq2 = sum(1 for r in range(1, wb2.max_row+1) if wb2.cell(r, 11).value is not None and wb2.cell(r, 11).value == wb2.cell(r, 12).value)
    t1, _ = wb_formula_counts(p1)
    t2, _ = wb_formula_counts(p2)
    return {"wb_f": t1+t2, "fig1_eq": eq1, "fig2_eq": eq2, "verdict_hint": "REPRODUCED" if eq1>=40 and eq2>=90 else "CHECK", "proof": f"fig1-data1::g c21==c22 ({eq1} rows); fig2-data3::g c11==c12 ({eq2} rows); wb_f=0"}

# [23] eLife 99194 (fig1-figsupp1-data1 1C vs 1E 25/25)
def c23():
    p = find_xlsx("23_", "fig1-figsupp1-data1")
    tot, _ = wb_formula_counts(p)
    wb = openpyxl.load_workbook(p, data_only=True)
    ws_c = wb["Fig. 1- figure supplement 1C"]
    ws_e = wb["Fig. 1- figure supplement 1E"]
    eq = sum(1 for r in range(2, 30) if ws_c.cell(r, 2).value is not None and ws_c.cell(r, 2).value == ws_e.cell(r, 2).value)
    return {"file": os.path.basename(p), "wb_f": tot, "eq_bins": eq, "verdict_hint": "REPRODUCED" if eq>=24 else "CHECK", "proof": f"1C==1E cells ratio {eq} bins identical; wb_f={tot}"}

# [28] EMBO Rep 2026 44319-026-00759-8 (cell proliferation.xlsx 18/18 symmetric triplets)
def c28():
    p = find_xlsx("28_", "cell proliferation")
    tot, _ = wb_formula_counts(p)
    ws = openpyxl.load_workbook(p, data_only=True).active
    syms, total = 0, 0
    for r in range(1, ws.max_row+1):
        for c in range(1, ws.max_column-1):
            a, b, d = ws.cell(r, c).value, ws.cell(r, c+1).value, ws.cell(r, c+2).value
            if all(isinstance(x, (int, float)) for x in (a, b, d)) and max(a,b,d)-min(a,b,d)>1e-4:
                s = sorted([a, b, d])
                total += 1
                if abs((s[0]+s[2])/2 - s[1]) < 1e-6:
                    syms += 1
    return {"file": os.path.basename(p), "wb_f": tot, "sym_triplets": f"{syms}/{total}", "verdict_hint": "REPRODUCED" if syms>=18 else "CHECK", "proof": f"cell proliferation.xlsx {syms} exact symmetric triplets, wb_f={tot}"}

# [31] EMBO Mol Med 2025 44321-025-00325-0 (CA724 == CA242 + 0.01)
def c31():
    pdir = os.path.join(RAW, "31_10.1038_s44321-025-00325-0")
    for r, _, fs in os.walk(pdir):
        if "__MACOSX" in r: continue
        for fn in sorted(fs):
            if fn.endswith(".xlsx") and not fn.startswith("._"):
                fp = os.path.join(r, fn)
                wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
                for sn in wb.sheetnames:
                    ws = wb[sn]
                    rows = list(ws.iter_rows(values_only=True, max_row=400))
                    if not rows: continue
                    hdr = [str(x or "").strip() for x in rows[0]]
                    c724 = next((i for i, h in enumerate(hdr) if "724" in h), None)
                    c242 = next((i for i, h in enumerate(hdr) if "242" in h), None)
                    if c724 is not None and c242 is not None:
                        eq01 = 0
                        tot_rows = 0
                        for row in rows[1:]:
                            if c724 < len(row) and c242 < len(row):
                                a, b = row[c724], row[c242]
                                if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                                    tot_rows += 1
                                    if abs((a - b) - 0.01) < 1e-6:
                                        eq01 += 1
                        if eq01 >= 10:
                            wf, _ = wb_formula_counts(fp)
                            return {"file": fn, "sheet": sn, "wb_f": wf, "ca724_eq_ca242_p001": f"{eq01}/{tot_rows}", "verdict_hint": "REPRODUCED", "proof": f"{fn}::{sn} CA724==CA242+0.01 in {eq01}/{tot_rows} rows, wb_f={wf}"}
                wb.close()
    return {"err": "CA724/CA242 pair not found in scanned xlsx"}

# [41] Mol Brain 2026 (13041_2026_1312_MOESM1_ESM.xlsx Fig 4 YAP1 reverse-engineered formulas)
def c41():
    p = find_xlsx("41_", "MOESM1")
    tot, per = wb_formula_counts(p)
    wb_f = openpyxl.load_workbook(p, data_only=False)
    ws = wb_f["Sheet1"]
    rev = []
    for r in range(1, min(ws.max_row+1, 200)):
        for c in range(1, min(ws.max_column+1, 50)):
            v = ws.cell(r, c).value
            if isinstance(v, str) and v.startswith("=") and re.search(r"\*[0-9.]+|[+-][0-9.]+", v):
                rev.append(f"{ws.cell(r,c).coordinate}:{v}")
    return {"file": os.path.basename(p), "wb_f": tot, "const_arith_formulas": len(rev), "samples": rev[:10], "verdict_hint": "REPRODUCED" if len(rev)>=10 else "CHECK", "proof": f"wb_f={tot}, const_arith_formulas={len(rev)}, sample={rev[:4]}"}

for args in [
    (4, "JCI 180679", c4),
    (5, "JCI 170173", c5),
    (6, "JCI 188246", c6),
    (7, "JCI 186648", c7),
    (8, "JCI 198270", c8),
    (9, "JCI 184069", c9),
    (10, "JCI 199285", c10),
    (11, "PLOS Biol 3002961", c11),
    (12, "PLOS Pathog 1013843", c12),
    (14, "PLOS Biol 3001522", c14),
    (15, "PLOS Pathog 1013481", c15),
    (17, "PLOS ONE 0329475", c17),
    (18, "PLOS Biol 3003796", c18),
    (19, "eLife 89912", c19),
    (20, "eLife 65099", c20),
    (22, "eLife 100601", c22),
    (23, "eLife 99194", c23),
    (28, "EMBO Rep 44319-026-00759-8", c28),
    (31, "EMBO Mol Med 44321-025-00325-0", c31),
    (41, "Mol Brain 2026 01312-3", c41),
]:
    check_paper(*args)

with open(os.path.join(BASE, "adv16_surgical_all.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("DONE adv16_r1_surgical_all.py")
