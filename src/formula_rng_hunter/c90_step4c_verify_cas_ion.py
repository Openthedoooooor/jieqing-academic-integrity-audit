#!/usr/bin/env python3
"""
Cluster C90 Step 4c: Cell-by-cell & Raw-OOXML Verification of ALL Hub-B1 (CAS ION / CEBSIT Shanghai) Candidates.
"""
import json
import re
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c90_sweep_results.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}

WB_MAP = {}
for w in S3["workbooks"]:
    WB_MAP[(w["pmid"], w["file"])] = Path(w["path"])

def find_wb(pmid, substr):
    for (pm, fn), p in WB_MAP.items():
        if pm == pmid and substr in fn:
            return p
    return None

def show_rows(path, sheet_name, row_nums, col_start=1, col_end=18, label=""):
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    sn_use = sheet_name if sheet_name in wb.sheetnames else next((s for s in wb.sheetnames if s.strip() == sheet_name.strip()), None)
    if not sn_use:
        print(f"    [WARN] sheet {sheet_name!r} not in {wb.sheetnames}")
        wb.close()
        return
    ws = wb[sn_use]
    mx = max(row_nums)
    wanted = set(row_nums)
    print(f"  -- {label or (path.name + ' :: ' + sn_use)} (cols {col_start}..{col_end}) --")
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=mx, min_col=col_start, max_col=col_end, values_only=True), 1):
        if r_idx in wanted:
            vals = [round(v, 5) if isinstance(v, float) else (str(v)[:26] if v is not None else "") for v in row]
            while vals and vals[-1] == "":
                vals.pop()
            print(f"    R{r_idx:3d}: {vals}")
    wb.close()

def show_cols(path, sheet_name, col_indices, row_start=1, row_end=25, label=""):
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    sn_use = sheet_name if sheet_name in wb.sheetnames else next((s for s in wb.sheetnames if s.strip() == sheet_name.strip()), None)
    if not sn_use:
        print(f"    [WARN] sheet {sheet_name!r} not in {wb.sheetnames}")
        wb.close()
        return
    ws = wb[sn_use]
    mx_c = max(col_indices)
    print(f"  -- {label or (path.name + ' :: ' + sn_use)} (rows {row_start}..{row_end}, cols {col_indices}) --")
    for r_idx, row in enumerate(ws.iter_rows(min_row=row_start, max_row=row_end, min_col=1, max_col=mx_c, values_only=True), row_start):
        picked = []
        for ci in col_indices:
            v = row[ci - 1] if ci - 1 < len(row) else None
            picked.append(round(v, 5) if isinstance(v, float) else (str(v)[:26] if v is not None else ""))
        if any(x != "" for x in picked):
            print(f"    R{r_idx:3d}: {picked}")
    wb.close()

def dump_formulas(path, sheet_name, max_show=25):
    wb = openpyxl.load_workbook(path, data_only=False, read_only=True)
    sn_use = sheet_name if sheet_name in wb.sheetnames else next((s for s in wb.sheetnames if s.strip() == sheet_name.strip()), None)
    if not sn_use:
        wb.close()
        return
    ws = wb[sn_use]
    cnt = 0
    print(f"  -- FORMULAS in {path.name}::{sn_use} --")
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=150, max_col=30, values_only=False), 1):
        for c in row:
            if isinstance(c.value, str) and c.value.startswith("="):
                if cnt < max_show:
                    print(f"    {c.coordinate}: {c.value}")
                cnt += 1
    print(f"    (total formulas in sheet = {cnt})")
    wb.close()

def xml_search(pmid, pat):
    p = PMAP.get(pmid, {})
    xp = XML_DIR / f"{p.get('pmcid','')}.xml"
    if not xp.exists():
        return []
    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore")))
    return [txt[max(0, m.start()-80):m.end()+240] for m in list(re.finditer(pat, txt, re.I))[:3]]

def header(pmid, note=""):
    p = PMAP.get(pmid, {})
    aus = [a["full_name"] for a in p.get("authors", [])]
    print(f"\n========================================================================")
    print(f"PMID {pmid} | {p.get('year','')} {p.get('journal_iso','')} | DOI={p.get('doi','')} | {note}")
    print(f"Title: {p.get('title','')}")
    print(f"Authors ({len(aus)}): first={aus[0] if aus else ''} ... last={aus[-1] if aus else ''}")

print("#################### HUB B1 (CAS ION / CEBSIT SHANGHAI) CANDIDATES ####################")

# 1. PMID 41339550 (2026 Nature, Zhen Liu) - ITGA5 == TP63 + ED Fig 1m==1n + ED Fig 2e/2f!
header("41339550", "CAS ION - 2026 Nature (Zhen Liu): ITGA5 == TP63 + ED1m==1n + ED2e/2f")
wbp = find_wb("41339550", "MOESM38")
if wbp:
    show_rows(wbp, "Extended Data Fig. 2j", list(range(1, 15)), 1, 12, "MOESM38::ED Fig 2j (ITGA5 vs TP63!)")
    dump_formulas(wbp, "Extended Data Fig. 2j", 20)
    show_rows(wbp, "Extended Data Fig. 2e", list(range(1, 16)), 1, 12, "MOESM38::ED Fig 2e C==D, G==H")
    show_rows(wbp, "Extended Data Fig. 2f", list(range(1, 16)), 1, 10, "MOESM38::ED Fig 2f B==C")
wbp = find_wb("41339550", "MOESM37")
if wbp:
    show_cols(wbp, "Extended Data Fig. 1m", [1, 2, 3, 4, 5], 1, 18, "MOESM37::ED Fig 1m D3:D14")
    show_cols(wbp, "Extended Data Fig. 1n", [1, 8, 9, 10], 1, 32, "MOESM37::ED Fig 1n I19:I30")
wbp = find_wb("41339550", "MOESM41")
if wbp:
    show_cols(wbp, "Extended Data Fig. 12g", [1, 12, 13, 14, 15, 16, 17], 1, 14, "MOESM41::ED Fig 12g")

# 2. PMID 40664653 (2025 Nat Commun, Zhen Liu) - LIVE f_offset H72-12 + 3-way Fig 1G & 2L!
header("40664653", "CAS ION - 2025 Nat Commun (Zhen Liu): LIVE =H72-12 + Fig 1G/2L/S9")
wbp = find_wb("40664653", "MOESM6")
if wbp:
    show_rows(wbp, "Fig. 4E", [1, 2, 68, 69, 70, 71, 72, 73, 79, 80, 81], 1, 13, "Fig. 4E H vs K")
    dump_formulas(wbp, "Fig. 4E", 20)
    show_rows(wbp, "Fig. 5B", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 18, 26, "Fig. 5B U vs X")
    dump_formulas(wbp, "Fig. 5B", 15)
    show_cols(wbp, "Fig. 1G", [1, 2, 3, 4, 5, 6, 13, 14, 15, 22, 23, 24], 1, 20, "Fig. 1G 3-way exact")
    show_cols(wbp, "Fig. 2L", [1, 4, 5, 12, 13, 20, 21], 1, 16, "Fig. 2L 3-way exact")
    show_rows(wbp, "Supp Fig. 9", [1, 2, 16, 17, 18, 19, 34, 35, 36, 37], 1, 12, "Supp Fig. 9 R18==R36")

# 3. PMID 41285817 (2025 Nat Commun, Liping Wang) - Statcheck + Fig 2 R55:57 == R61:63!
header("41285817", "CAS ION - 2025 Nat Commun (Liping Wang): Statcheck + Fig 2 R55:57==R61:63")
for hit in xml_search("41285817", r"Bonferroni|Holm|rank 4|2\.90"):
    print("  XML:", hit)
wbp = find_wb("41285817", "MOESM4")
if wbp:
    show_rows(wbp, "Fig 2", list(range(48, 66)), 1, 12, "MOESM4::Fig 2 R48:R65")

# 4. PMID 40877834 (2025 BMC Biol, Fuqiang Xu) - ENE-type R5(#3)==R20(#18) (17/17!) + I3:M3==I19:M19!
header("40877834", "CAS ION - 2025 BMC Biol (Fuqiang Xu): ENE-type R5(#3)==R20(#18) 17/17!")
wbp = find_wb("40877834", "MOESM2")
if wbp:
    show_rows(wbp, "ENE-type", list(range(1, 25)), 1, 20, "MOESM2::ENE-type R1:R24")
    dump_formulas(wbp, "ENE-type", 20)

# 5. PMID 40835610 (2025 Nat Commun, Jiu-Lin Du) - Fig5 5-way exact!
header("40835610", "CAS ION - 2025 Nat Commun (Jiu-Lin Du): Fig5 5-way exact")
wbp = find_wb("40835610", "MOESM18")
if wbp:
    show_cols(wbp, "Fig5", [1, 18, 19, 20, 21, 22, 26, 27, 28, 29, 30, 31, 32, 35, 36, 37, 38], 1, 12, "Fig5 5-way columns")

# 6. PMID 41365899 (2025 Nat Commun, Jiu-Lin Du) - Fig. 4 C3:C6 == C11:C14
header("41365899", "CAS ION - 2025 Nat Commun (Jiu-Lin Du): Fig. 4 C3:C6 == C11:C14")
wbp = find_wb("41365899", "MOESM9")
if wbp:
    show_cols(wbp, "Fig. 4", [1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14], 1, 18, "Fig. 4 DMSO / NP-EGTA")

# 7. PMID 41981336 (2026 Nat Neurosci, Min-Hua Luo) - Fig2 I==M (61-val) & Fig3 M vs O (61-val)!
header("41981336", "CAS ION - 2026 Nat Neurosci (Min-Hua Luo): Fig2 I==M (61-val) & Fig3 M vs O")
wbp = find_wb("41981336", "MOESM2")
if wbp:
    show_cols(wbp, "Fig2", [1, 8, 9, 10, 12, 13, 14], 1, 16, "Fig2 I4:I64 == M4:M64")
    show_cols(wbp, "Fig3", [1, 12, 13, 14, 15, 16], 1, 36, "Fig3 M28:M88 vs O4:O64")

# 8. PMID 42271064 (2026 Nature, Yu Mu) - panel f (10s bias) == panel g (-1 bias)
header("42271064", "CAS ION - 2026 Nature (Yu Mu): panel f == panel g")
wbp = find_wb("42271064", "MOESM8")
if wbp:
    show_rows(wbp, "panel f", list(range(1, 10)), 1, 8, "MOESM8::panel f")
    show_rows(wbp, "panel g", list(range(1, 10)), 1, 8, "MOESM8::panel g")

# 9. PMID 42660953 (2026 Nat Commun, Haishan Yao) - Fig 4 +43 offset, Fig 3 C12==C21==C30, Supp 9 R250==R251
header("42660953", "CAS ION - 2026 Nat Commun (Haishan Yao): Fig 4, Fig 3, Supp 9")
wbp = find_wb("42660953", "MOESM4")
if wbp:
    show_rows(wbp, "Figure 4", [1, 2, 162, 163, 164, 165, 167, 168, 205, 206, 207, 208, 210, 211], 1, 10, "Fig 4 R165.. vs R208..")
    show_cols(wbp, "Figure 3", [1, 12, 14, 16, 18, 21, 30], 1, 14, "Fig 3 C12/14/16/18/21/30")
    show_rows(wbp, "Supplement 9", [1, 2, 248, 249, 250, 251, 252], 1, 10, "Supp 9 R250==R251")

# 10. PMID 38649683 (2024 Nat Commun, Cirong Liu) - Supp Data 8 Fig S7 & MOESM6 Fig 6
header("38649683", "CAS ION - 2024 Nat Commun (Cirong Liu): Fig S7 & Fig 6")
wbp = find_wb("38649683", "Supplementary_Data_8")
if wbp:
    show_rows(wbp, "Figure S7", list(range(1, 12)), 1, 18, "SuppData8::Fig S7 R4 vs R8")
    show_rows(wbp, "Figure 6", list(range(1, 11)), 1, 10, "SuppData8::Fig 6 R4 vs R8")
wbp = find_wb("38649683", "MOESM6")
if wbp:
    show_rows(wbp, "Figure 6", list(range(1, 13)), 1, 12, "MOESM6::Fig 6 R3 vs R10")

# 11. PMID 40180984 (2025 Nat Commun) - Fig 7 60 live =E3*22 formulas
header("40180984", "CAS ION - 2025 Nat Commun: Fig 7 =E3*22 formulas")
wbp = find_wb("40180984", "MOESM4")
if wbp:
    show_rows(wbp, "Fig 7", list(range(1, 10)), 1, 16, "MOESM4::Fig 7 values")
    dump_formulas(wbp, "Fig 7", 15)

# 12. Haibo Zhou trio (37679556, 39779911, 42271086) - Prism ANOVA table vs Fig.1g!AK==AP & ED6b B==H!
header("37679556", "CAS ION - 2023 Nat Metab (Haibo Zhou): Fig.4h M==O + Fig.1g AK==AP")
wbp = find_wb("37679556", "MOESM11")
if wbp:
    show_rows(wbp, "Fig.4h", list(range(1, 21)), 11, 20, "MOESM11::Fig.4h cols K..T (Prism stats?)")
wbp = find_wb("37679556", "MOESM7")
if wbp:
    show_cols(wbp, "Fig.1g", [1, 36, 37, 38, 41, 42, 43], 1, 20, "MOESM7::Fig.1g AK vs AP")

header("39779911", "CAS ION - 2025 Nat Aging (Haibo Zhou): ED Fig.6b B==H + Fig 1a==1b")
wbp = find_wb("39779911", "MOESM19")
if wbp:
    show_cols(wbp, "Extended Data Fig. 6b", [1, 2, 3, 7, 8, 9], 1, 32, "MOESM19::ED Fig.6b B vs H")
wbp = find_wb("39779911", "MOESM11")
if wbp:
    show_rows(wbp, "Figure 3b", list(range(1, 25)), 15, 22, "MOESM11::Fig 3b P vs R (Prism stats?)")

header("42271086", "CAS ION - 2026 Nat Genet (Haibo Zhou): ED Fig 1 & Fig 1")
wbp = find_wb("42271086", "MOESM12")
if wbp:
    show_rows(wbp, "ED Fig. 1", [1, 2, 30, 31, 32, 33, 39, 40, 41, 86, 87, 89, 91], 9, 18, "MOESM12::ED Fig 1")
wbp = find_wb("42271086", "MOESM6")
if wbp:
    show_rows(wbp, "Figure 1", [79, 80, 81, 82, 83, 119, 120, 121, 122, 123], 8, 16, "MOESM6::Fig 1 R81:83==R121:123")

# 13. PMID 40114026 (2025 Nat Metab, Zhe Zhang) - fig2b vs fig2c (-0.05), fig2q, fig4c, rows 2:4!
header("40114026", "CAS ION - 2025 Nat Metab (Zhe Zhang): fig2b/2c, fig2q, fig4c, sym trip")
wbp = find_wb("40114026", "MOESM4")
if wbp:
    show_rows(wbp, "fig3h", [1, 2, 3, 4, 5], 1, 10, "MOESM4::fig3h rows 2:4 (mean±sem?)")
wbp = find_wb("40114026", "MOESM3")
if wbp:
    show_cols(wbp, "fig2b", [1, 2, 3], 1, 25, "MOESM3::fig2b B6:23")
    show_cols(wbp, "fig2c", [1, 2, 3], 1, 25, "MOESM3::fig2c B7:24")
    show_rows(wbp, "fig2q", [1, 2, 3, 4, 5, 6, 7, 8], 5, 11, "MOESM3::fig2q F..K")
    show_rows(wbp, "fig2q", [1, 2, 3, 4, 5, 6, 7, 8], 19, 25, "MOESM3::fig2q S..Y")
wbp = find_wb("40114026", "MOESM5")
if wbp:
    show_cols(wbp, "fig4c", [1, 2, 3, 4], 76, 110, "MOESM5::fig4c C79:C115")

# 14. Quick batch verification for remaining CAS ION papers
for pm, sub, sh, rnums, cstart, cend, note in [
    ("37217724", "MOESM7", "6F", [1, 2, 3, 4, 5, 6, 17, 18, 182, 183], 1, 8, "6F Tukey diff/lwr/upr?"),
    ("37217724", "MOESM2", "Supplementary Table 4", [1, 2, 7, 8, 24, 25, 51, 52], 1, 16, "Supp Table 4"),
    ("37460718", "MOESM15", "SourceData_ED_Fig_6f", [1, 2, 7, 19, 30, 80, 110, 180], 1, 12, "ED Fig 6f clonal entropy?"),
    ("37739988", "MOESM4", "Figure4b_top", [1, 2, 3, 4, 5], 1, 16, "Fig4b top"),
    ("37739988", "MOESM4", "Figure4b_bottom", [1, 2, 3, 4, 5], 13, 22, "Fig4b bottom"),
    ("39379535", "MOESM5", "Sheet1", [1, 2, 12, 13, 14, 15, 16, 17, 26, 27], 1, 10, "Sheet1 D14:27 == F14:27"),
    ("39578627", "MOESM19", "Ext.DataFig3", [1, 2, 3, 4, 5, 15, 16, 17, 27, 28, 29], 20, 26, "EDFig3 V,X"),
    ("39578627", "MOESM22", "Extended Data Figure 7c", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1, 8, "EDFig7c"),
    ("40413308", "MOESM5", "Figure S7c", [1, 2, 3, 4, 5, 6], 1, 12, "Fig S7c vs S8f"),
    ("40413308", "MOESM5", "Figure S8f", [1, 2, 3, 4, 5, 6], 1, 6, "Fig S8f"),
    ("42362886", "MOESM14", "ED Fig 6g", [1, 2, 3, 4, 5, 6], 1, 6, "ED Fig 6g"),
    ("42362886", "MOESM14", "ED Fig 6n", [1, 2, 3, 4, 5, 6], 1, 10, "ED Fig 6n summary of 6g/j/m?"),
    ("42669737", "MOESM6", "Fig.5c", [1, 2, 3, 4, 22, 30], 1, 10, "Fig.5c vs 5d"),
    ("42669737", "MOESM6", "Fig.5d", [1, 2, 3, 4, 22, 30], 1, 10, "Fig.5d"),
    ("41034497", "MOESM9", "ED_Figure_4d", [1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], 1, 8, "ED Fig 4d"),
    ("41034497", "MOESM9", "ED_Figure_4e", [1, 2, 4, 5, 6, 7, 8, 16, 17, 18, 19], 1, 8, "ED Fig 4e"),
    ("41839854", "MOESM12", "LayerNumber", [1, 27, 28, 29, 30, 31, 32, 33, 48, 49, 50, 51, 52, 53, 54], 1, 6, "LayerNumber"),
    ("41390822", "MOESM4", "Fig1", [1, 2, 3, 4, 5], 11, 15, "Fig1 global FC"),
    ("41390822", "MOESM4", "Supplementary Fig3", [1, 2, 3, 4, 5], 1, 5, "Supp Fig3 global FC"),
    ("39875500", "MOESM4", "Fig1.h", [1, 2, 3, 11, 12, 13, 21, 22], 1, 5, "Fig1.h"),
]:
    header(pm, f"B1 Quick Check - {note}")
    wbp = find_wb(pm, sub)
    if wbp:
        show_rows(wbp, sh, rnums, cstart, cend)

print("\n=== STEP 4C DONE ===")
