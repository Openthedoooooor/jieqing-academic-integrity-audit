#!/usr/bin/env python3
"""
Cluster C166 Deep Zero-FP Raw-Evidence Verifier.
Inspects exact cell values, column headers, raw OOXML <f> formulas, and JATS XML context
for every non-trivial candidate so ZERO false positives survive.
"""
import json
import os
import re
import openpyxl
import xml.etree.ElementTree as ET
import zipfile

BASE = os.path.expanduser("~/audit_C166")
DL = os.path.join(BASE, "downloads")

def show_sheet_slice(wb_path, sheet_name, r1, r2, c1, c2, label=""):
    print(f"  >> {label} [{os.path.basename(wb_path)} :: {sheet_name}] R{r1}:{r2} C{c1}:{c2}")
    wb_v = openpyxl.load_workbook(wb_path, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(wb_path, data_only=False, read_only=True)
    ws_v = wb_v[sheet_name]
    ws_f = wb_f[sheet_name]
    v_rows = list(ws_v.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    f_rows = list(ws_f.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    for i, (vr, fr) in enumerate(zip(v_rows, f_rows)):
        rn = r1 + i
        has_f = any(isinstance(x, str) and x.startswith("=") for x in fr)
        vals = [repr(x) if not isinstance(x, float) else f"{x:.10g}" for x in vr]
        line = f"     R{rn:03d}: " + " | ".join(vals)
        if has_f:
            fvals = [x if (isinstance(x, str) and x.startswith("=")) else "." for x in fr]
            line += f"   [FORMULAS: {fvals}]"
        print(line)
    wb_v.close()
    wb_f.close()

def find_wb(hub, pmcid, substr):
    root = os.path.join(DL, hub, pmcid)
    for dp, _, fns in os.walk(root):
        for fn in fns:
            if substr in fn and fn.endswith((".xlsx", ".xls")):
                return os.path.join(dp, fn)
    return None

def check_xml_context(hub, pmcid, pattern, window=220):
    xmlp = os.path.join(DL, hub, pmcid, f"{pmcid}.xml")
    if not os.path.exists(xmlp):
        print(f"  [NO XML] {xmlp}")
        return
    txt = open(xmlp, encoding="utf-8", errors="ignore").read()
    # strip tags
    clean = re.sub(r"<[^>]+>", " ", txt)
    clean = re.sub(r"\s+", " ", clean)
    hits = list(re.finditer(pattern, clean, re.I))
    print(f"  >> XML [{pmcid}] pattern='{pattern}' hits={len(hits)}")
    for m in hits[:4]:
        s = max(0, m.start() - window)
        e = min(len(clean), m.end() + window)
        print(f"     ...{clean[s:e]}...")

print("==========================================================")
print("1. A1 GUO-QIANG CHEN — PMC11618697 (Nat Commun 2024)")
print("==========================================================")
wb = find_wb("C166_A1_HNMU_GuoQiangChen", "PMC11618697", "MOESM4")
if wb:
    show_sheet_slice(wb, "Flavopiridol", 37, 60, 1, 8, "Flavopiridol tail_lock")
    # Print actual tail-locked pairs
    wbv = openpyxl.load_workbook(wb, data_only=True, read_only=True)
    ws = wbv["Flavopiridol"]
    tl = []
    for rn, row in enumerate(ws.iter_rows(min_row=40, max_row=300, min_col=5, max_col=6, values_only=True), start=40):
        a, b = row
        if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a != b:
            fa = f"{a:.6f}".split(".")[1]
            fb = f"{b:.6f}".split(".")[1]
            if fa == fb and fa != "000000" and len(fa.rstrip("0")) >= 3:
                tl.append((rn, a, b, b - a))
    wbv.close()
    print(f"  >> Tail-locked rows in Flavopiridol E:F (n={len(tl)}):")
    for t in tl[:15]:
        print(f"     R{t[0]}: E={t[1]} | F={t[2]} | diff={t[3]:.6f}")

print("\n==========================================================")
print("2. A1 GUO-QIANG CHEN — PMC8438024 (Nat Commun 2021)")
print("==========================================================")
wb = find_wb("C166_A1_HNMU_GuoQiangChen", "PMC8438024", "MOESM4")
if wb:
    show_sheet_slice(wb, "lncRNA HOIP+HOIL-1L vs Control", 1, 4, 1, 22, "Headers")
    show_sheet_slice(wb, "lncRNA HOIP+HOIL-1L vs Control", 205, 214, 7, 10, "H206:213")
    show_sheet_slice(wb, "lncRNA HOIP+HOIL-1L vs Control", 205, 214, 19, 21, "T206:213")

print("\n==========================================================")
print("3. A1 GUO-QIANG CHEN — PMC9120038 (Nat Commun 2022)")
print("==========================================================")
wb = find_wb("C166_A1_HNMU_GuoQiangChen", "PMC9120038", "MOESM4")
if wb:
    show_sheet_slice(wb, "Figure 4d cytokine arrays", 1, 21, 1, 8, "Fig 4d cytokine arrays")

print("\n==========================================================")
print("4. A1 GUO-QIANG CHEN — PMC9941488 (Nat Commun 2023, middle)")
print("==========================================================")
wb = find_wb("C166_A1_HNMU_GuoQiangChen", "PMC9941488", "MOESM4")
if wb:
    show_sheet_slice(wb, "Fig4ab", 1, 3, 1, 12, "Fig4ab headers")
    show_sheet_slice(wb, "Fig4ab", 86, 93, 1, 10, "Fig4ab R86:93")
    show_sheet_slice(wb, "Fig5cd", 1, 3, 1, 12, "Fig5cd headers")
    show_sheet_slice(wb, "Fig5cd", 34, 41, 1, 10, "Fig5cd R34:41")

print("\n==========================================================")
print("5. A3 TING-HUA WANG — PMC11862179 (Cell Death Dis 2025)")
print("==========================================================")
wb = find_wb("C166_A3_ZMU_TingHuaWang", "PMC11862179", "MOESM3")
if wb:
    show_sheet_slice(wb, "Fig S3", 1, 14, 1, 16, "Fig S3")
    show_sheet_slice(wb, "Fig 1D", 1, 12, 1, 8, "Fig 1D")
    show_sheet_slice(wb, "Fig 2M and 6B", 1, 22, 1, 8, "Fig 2M and 6B")

print("\n==========================================================")
print("6. A3 TING-HUA WANG — PMC12717210 (Nat Commun 2025)")
print("==========================================================")
wb3 = find_wb("C166_A3_ZMU_TingHuaWang", "PMC12717210", "MOESM3")
if wb3:
    show_sheet_slice(wb3, "Supplementary Data 13", 1, 15, 1, 14, "SD13 header+rows")
    show_sheet_slice(wb3, "Supplementary Data 13", 16, 46, 1, 14, "SD13 R16:46")
    show_sheet_slice(wb3, "Supplementary Data 10", 1, 8, 28, 32, "SD10 R1:8 AC:AE")
wb6 = find_wb("C166_A3_ZMU_TingHuaWang", "PMC12717210", "MOESM6")
if wb6:
    show_sheet_slice(wb6, "Figure 1e", 1, 10, 1, 8, "Fig 1e")
    show_sheet_slice(wb6, "Figure 3b", 1, 10, 1, 8, "Fig 3b")
    show_sheet_slice(wb6, "Figure 1g", 1, 10, 1, 5, "Fig 1g")

print("\n==========================================================")
print("7. A3 TING-HUA WANG — PMC13561736 (Transl Androl Urol 2026)")
print("==========================================================")
wb = find_wb("C166_A3_ZMU_TingHuaWang", "PMC13561736", "tau-2026-0289-1")
if wb:
    show_sheet_slice(wb, "Table S9", 1, 25, 1, 9, "Table S9 R1:25")
    show_sheet_slice(wb, "Table S9", 34, 48, 1, 9, "Table S9 R34:48")

print("\n==========================================================")
print("8. B2 JSPHCM — PMC12901055 (Commun Biol 2026, Xiqiao Zhou*)")
print("==========================================================")
wb = find_wb("C166_B2_JSPHCM", "PMC12901055", "MOESM3")
if wb:
    show_sheet_slice(wb, "Fig. 1A", 1, 12, 1, 14, "Fig. 1A")
    show_sheet_slice(wb, "Fig. 1C", 1, 12, 1, 8, "Fig. 1C")
    show_sheet_slice(wb, "Fig. 1E", 1, 18, 1, 8, "Fig. 1E")
    show_sheet_slice(wb, "Fig. 2I", 1, 24, 1, 8, "Fig. 2I")
    show_sheet_slice(wb, "Fig. 2K", 1, 12, 1, 8, "Fig. 2K")
    show_sheet_slice(wb, "Fig. 6D", 1, 12, 1, 8, "Fig. 6D")
    show_sheet_slice(wb, "Fig. 2J", 1, 12, 1, 8, "Fig. 2J")
    show_sheet_slice(wb, "Fig. 6C", 1, 12, 1, 8, "Fig. 6C")

print("\n==========================================================")
print("9. ICLAC CONTEXT CHECK (ALL 5)")
print("==========================================================")
check_xml_context("C166_A1_HNMU_GuoQiangChen", "PMC6312026", r"ACC[- ]?2|ACC[- ]?M")
check_xml_context("C166_A1_HNMU_GuoQiangChen", "PMC6602569", r"CNE[- ]?[12]|HNE[- ]?1|5-8F|6-10B|SUNE")
check_xml_context("C166_A1_HNMU_GuoQiangChen", "PMC9170693", r"SMMC[- ]?7721|STR profiling|authenticat")
check_xml_context("C166_A3_ZMU_TingHuaWang", "PMC6862396", r"L[- ]?02|LO2")
check_xml_context("C166_A3_ZMU_TingHuaWang", "PMC8213468", r"ECV[- ]?304|STR|authenticat")

print("\n==========================================================")
print("10. XML-STAT RAW TABLE CHECK (PMC9052469, PMC9125846, PMC13041019, PMC11700163)")
print("==========================================================")
def dump_table1(hub, pmcid):
    xmlp = os.path.join(DL, hub, pmcid, f"{pmcid}.xml")
    if not os.path.exists(xmlp):
        return
    txt = open(xmlp, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<table-wrap[^>]*>.*?</table-wrap>", txt, re.S)
    if not m:
        return
    blk = re.sub(r"<[^>]+>", " | ", m.group(0))
    blk = re.sub(r"(\s*\|\s*)+", " | ", blk)
    print(f"  >> {pmcid} Table 1 (first 900 chars):")
    print("     " + blk[:900])

dump_table1("C166_A3_ZMU_TingHuaWang", "PMC9052469")
dump_table1("C166_A3_ZMU_TingHuaWang", "PMC9125846")
dump_table1("C166_B1_GDPHCM", "PMC13041019")
dump_table1("C166_B2_JSPHCM", "PMC11700163")
