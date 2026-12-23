#!/usr/bin/env python3
"""
Cluster C90 Step 4b: Cell-by-cell & Raw-OOXML Verification of ALL Hub-A and Hub-B2 (AHMU) Candidates.
"""
import json
import re
import subprocess
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl
import numpy as np
from scipy import stats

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

def load_sheet_grid(path, sheet_name, max_r=300, max_c=60):
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    if sheet_name not in wb.sheetnames:
        # case/space fuzzy match
        for sn in wb.sheetnames:
            if sn.strip() == sheet_name.strip():
                sheet_name = sn
                break
    ws = wb[sheet_name]
    rows = []
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=max_r, max_col=max_c, values_only=True), 1):
        rows.append((r_idx, list(row)))
    wb.close()
    return rows

def show_rows(path, sheet_name, row_nums, col_start=1, col_end=15, label=""):
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    sn_use = sheet_name
    if sn_use not in wb.sheetnames:
        for sn in wb.sheetnames:
            if sn.strip() == sheet_name.strip():
                sn_use = sn
                break
    if sn_use not in wb.sheetnames:
        print(f"    [WARN] sheet {sheet_name!r} not in {wb.sheetnames}")
        wb.close()
        return
    ws = wb[sn_use]
    mx = max(row_nums)
    wanted = set(row_nums)
    print(f"  -- {label or (path.name + ' :: ' + sn_use)} (cols {col_start}..{col_end}) --")
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=mx, min_col=col_start, max_col=col_end, values_only=True), 1):
        if r_idx in wanted:
            vals = [round(v, 5) if isinstance(v, float) else (str(v)[:28] if v is not None else "") for v in row]
            while vals and vals[-1] == "":
                vals.pop()
            print(f"    R{r_idx:3d}: {vals}")
    wb.close()

def show_cols(path, sheet_name, col_indices, row_start=1, row_end=25, label=""):
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    sn_use = sheet_name
    if sn_use not in wb.sheetnames:
        for sn in wb.sheetnames:
            if sn.strip() == sheet_name.strip():
                sn_use = sn
                break
    if sn_use not in wb.sheetnames:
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
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=200, max_col=30, values_only=False), 1):
        for c in row:
            if isinstance(c.value, str) and c.value.startswith("="):
                if cnt < max_show:
                    print(f"    {c.coordinate}: {c.value}")
                cnt += 1
    print(f"    (total formulas in sheet = {cnt})")
    wb.close()

def xml_caption_search(pmid, pattern):
    p = PMAP.get(pmid, {})
    pmcid = p.get("pmcid", "")
    xp = XML_DIR / f"{pmcid}.xml"
    if not xp.exists():
        return []
    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore")))
    out = []
    for m in re.finditer(pattern, txt, re.I):
        out.append(txt[max(0, m.start() - 40) : m.end() + 220])
        if len(out) >= 3:
            break
    return out

def header(pmid, note=""):
    p = PMAP.get(pmid, {})
    aus = [a["full_name"] for a in p.get("authors", [])]
    last = aus[-1] if aus else ""
    first = aus[0] if aus else ""
    print(f"\n========================================================================")
    print(f"PMID {pmid} | {p.get('year','')} {p.get('journal_iso','')} | DOI={p.get('doi','')} | {note}")
    print(f"Title: {p.get('title','')}")
    print(f"Authors ({len(aus)}): first={first} ... last={last}")

# ==============================================================================
# PART 1: HUB A CANDIDATES
# ==============================================================================
print("\n#################### PART 1: HUB A CANDIDATES ####################")

# 1. A1a USTC Li Bai: PMID 38332012
header("38332012", "A1a USTC Li Bai (14 xlsx unpacked from zip)")
for fn_sub, sh, cols, r1, r2 in [
    ("Fig.1_source_data", "v", [1, 2, 3, 4], 1, 8),
    ("Fig.1_source_data", "v", [1, 2, 3, 4], 108, 120),
    ("Fig.1_source_data", "v", [1, 2, 3, 4], 148, 160),
    ("Fig.3_source_data", "j", [1, 2, 3], 1, 10),
    ("Fig.3_source_data", "j", [1, 2, 3], 68, 108),
    ("Fig.3_source_data", "j", [1, 2, 3], 155, 205),
    ("Fig.6_source_data", "g", [1, 2, 3], 1, 60),
    ("Fig.8_source_data", "q", [1, 2, 3, 4, 5], 1, 12),
]:
    wbp = find_wb("38332012", fn_sub)
    if wbp:
        show_cols(wbp, sh, cols, r1, r2)

# 2. A1b AHMU Hua Wang: PMID 42067188 (Live BioProject Lockout double-check!)
header("42067188", "A1b AHMU Hua Wang - LIVE BIOPROJECT PRJNA1438973 CHECK")
p4206 = PMAP.get("42067188", {})
print("  PubMed pub_date / epub:", p4206.get("pub_date"), p4206.get("year"), p4206.get("pmcid"))
for url_label, url in [
    ("NCBI BioProject HTML", "https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1438973"),
    ("NCBI BioProject esearch", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term=PRJNA1438973&retmode=json"),
    ("NCBI SRA esearch", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term=PRJNA1438973&retmode=json"),
    ("EBI ENA API", "https://www.ebi.ac.uk/ena/portal/api/search?result=study&query=study_accession=%22PRJNA1438973%22&format=json"),
]:
    r = subprocess.run(["curl", "-sSL", "--max-time", "12", url], capture_output=True, text=True)
    body = re.sub(r"\s+", " ", r.stdout)[:260]
    print(f"  [{url_label}] rc={r.returncode} len={len(r.stdout)} -> {body}")
# Check PMC XML metadata for exact received/accepted/published dates & corresponding authors
xp = XML_DIR / f"{p4206.get('pmcid','')}.xml"
if xp.exists():
    xtxt = xp.read_text(encoding="utf-8", errors="ignore")
    for m in re.finditer(r"<pub-date[^>]*>.*?</pub-date>|<date[^>]*>.*?</date>|<corresp[^>]*>.*?</corresp>", xtxt, re.S):
        print("  XML:", re.sub(r"\s+", " ", m.group(0))[:220])

# 3. A1b AHMU Hua Wang: PMID 40045031 (2025 Nat Immunol)
header("40045031", "A1b AHMU Hua Wang - Nat Immunol 2025")
wbp = find_wb("40045031", "MOESM6")
if wbp:
    show_rows(wbp, "4i", [1, 2, 110, 111, 112, 115, 116, 117], 1, 10, "MOESM6::4i Ddx18 vs Hspd1")
wbp = find_wb("40045031", "MOESM14")
if wbp:
    show_rows(wbp, "4a", [1, 2, 3, 6, 10, 15, 27, 34, 39, 45, 49], 1, 10, "MOESM14::4a 4 pairs")
    show_rows(wbp, "4d", [1, 2, 8, 9, 10, 11], 1, 15, "MOESM14::4d 4-Hydroxyproline")
wbp = find_wb("40045031", "MOESM9")
if wbp:
    show_cols(wbp, "7g", [1, 2, 3, 4], 1, 15, "MOESM9::7g top")
    show_cols(wbp, "7g", [1, 2, 3, 4], 36, 46, "MOESM9::7g mid")
    show_cols(wbp, "7h", [1, 2, 3, 4], 1, 15, "MOESM9::7h top")
wbp = find_wb("40045031", "MOESM15")
if wbp:
    show_cols(wbp, "5d", [1, 2, 3, 4], 1, 10, "MOESM15::5d")
    show_cols(wbp, "5e", [1, 2, 3, 4], 1, 10, "MOESM15::5e")

# 4. A1b AHMU Hua Wang: PMID 41547848 (2026 Nat Commun)
header("41547848", "A1b AHMU Hua Wang - Nat Commun 2026")
wbp = find_wb("41547848", "MOESM12")
if wbp:
    show_cols(wbp, "Fig.3e", [1, 2, 3, 11, 12, 13], 1, 16, "Fig.3e B vs L")
    show_cols(wbp, "Supplementary Figure 7b", [1, 33, 34, 35, 36], 1, 15, "Supp Fig 7b cols 33-36")
    show_cols(wbp, "Supplementary Figure 7c", [1, 33, 34, 35, 36], 1, 15, "Supp Fig 7c cols 33-36")
    show_cols(wbp, "Fig.2b", [1, 2, 3], 1, 10, "Fig.2b")
    show_cols(wbp, "Supplementary Figure 4b", [1, 2, 3], 1, 10, "Supp Fig 4b")

# 5. A1b AHMU Hua Wang: PMID 35477382 (2022 BMC Microbiol) - likely microbiome taxonomy hierarchy!
header("35477382", "A1b AHMU Hua Wang - BMC Microbiol 2022")
wbp = find_wb("35477382", "MOESM5")
if wbp:
    show_rows(wbp, "Supplementary Table 6", [1, 2, 25, 45, 50, 81, 89, 159], 1, 10, "Supp Table 6 taxonomy")

# 6. A2b HUST Chenhui Wang: PMID 34404805 (2021 Nat Commun)
header("34404805", "A2b HUST Chenhui Wang - Nat Commun 2021")
wbp = find_wb("34404805", "MOESM4")
if wbp:
    show_cols(wbp, "Figure 2d", [1, 2, 3, 7, 8, 9], 1, 14, "Fig 2d B vs H")
    show_rows(wbp, "Figure 1d", [1, 2, 3, 4, 5, 6, 7], 1, 14, "Fig 1d serial dilution?")

# 7. A3 PKU Liangyi Chen (WITHOUT TaoXu/HuishengLiu)
header("38693121", "A3 PKU Liangyi Chen - Nat Commun 2024 Pingping Li")
wbp = find_wb("38693121", "MOESM4")
if wbp:
    show_rows(wbp, "Fig6o", [1, 2, 16, 17, 18, 36, 37, 38], 1, 12, "Fig6o R17 vs R37")
    show_cols(wbp, "Fig3c", [1, 12, 13, 14, 15, 16, 17], 1, 12, "Fig3c C13:C16")
    show_cols(wbp, "Fig4c", [1, 9, 10, 11, 12, 13, 14], 1, 12, "Fig4c C10:C13")
    show_rows(wbp, "Fig3i", [1, 2, 3, 4, 5, 6, 7], 1, 12, "Fig3i sym trip")
    show_rows(wbp, "Fig6f", [1, 2, 40, 41, 42, 43, 44], 1, 10, "Fig6f sym trip")

header("38514666", "A3 PKU Liangyi Chen - Nat Commun 2024 Pingping Li")
wbp = find_wb("38514666", "MOESM8")
if wbp:
    show_cols(wbp, "Figure 1b", [1, 2, 3, 4], 1, 12, "Fig 1b")
    show_cols(wbp, "Figure 1j", [1, 2, 3, 4], 1, 12, "Fig 1j")

header("39003281", "A3 PKU Liangyi Chen - Nat Commun 2024 Kieffer")
wbp = find_wb("39003281", "MOESM7")
if wbp:
    show_rows(wbp, "Suppl Fig. 3b-3d", [1, 2, 16, 17, 18, 19, 33, 34, 35, 36], 1, 10, "Supp Fig 3b-3d ISL1")

header("39672898", "A3 PKU Liangyi Chen - Nat Commun 2024 Kai Lei")
wbp = find_wb("39672898", "MOESM10")
if wbp:
    show_rows(wbp, "ratio of nuclear mitochondrial", [1, 2, 3, 4, 5, 6, 7, 8], 1, 10, "MOESM10 D7=D4-7")
    dump_formulas(wbp, "ratio of nuclear mitochondrial")
wbp = find_wb("39672898", "MOESM12")
if wbp:
    show_rows(wbp, "raw data_NEG", [1, 17, 19, 27, 135], 1, 10, "MOESM12 isomers NEG")
    show_rows(wbp, "raw data_POS", [1, 134, 136], 1, 10, "MOESM12 isomers POS")

header("41387403", "A3 PKU Liangyi Chen - Nat Commun 2025 Zhixing Chen")
wbp = find_wb("41387403", "Fig5")
if wbp:
    show_cols(wbp, "Figure 5c", [1, 2, 3, 4, 5], 1, 8, "Fig 5c head")
    show_cols(wbp, "Figure 5c", [1, 2, 3, 4, 5], 190, 200, "Fig 5c R190:200")
    show_cols(wbp, "Figure 5d", [1, 2, 3, 4, 5], 1, 8, "Fig 5d head")
    show_cols(wbp, "Figure 5d", [1, 2, 3, 4, 5], 190, 200, "Fig 5d R190:200")

header("33658493", "A3 PKU Liangyi Chen - Nat Commun 2021 Pingyong Xu")
wbp = find_wb("33658493", "fig1f-bleach")
if wbp:
    show_rows(wbp, "c2-40%", [1, 2, 3, 4, 5], 1, 10, "HIDDEN c2-40%")
    show_rows(wbp, "Sheet1", [1, 2, 3, 4, 5], 1, 10, "HIDDEN Sheet1")
wbp = find_wb("33658493", "405phchr-phuji")
if wbp:
    show_cols(wbp, "Sheet2", [1, 2, 3, 4, 5], 1, 12, "405phchr-phuji Sheet2")
    show_cols(wbp, "Sheet3", [1, 2, 3], 1, 15, "405phchr-phuji Sheet3")

header("32989318", "A3 PKU Liangyi Chen - Nat Methods 2020 Yulong Li")
wbp = find_wb("32989318", "MOESM4")
if wbp:
    show_rows(wbp, "fig3h", [1, 2, 3, 4, 5, 6, 7, 8], 1, 10, "MOESM4::fig3h wake vs ACh3.0 wake")
wbp = find_wb("32989318", "MOESM7")
if wbp:
    show_cols(wbp, "extended data fig4b", [1, 2, 3, 4, 5, 6], 1, 22, "MOESM7::ed fig4b")

header("32123336", "A3 PKU Liangyi Chen - Nat Cell Biol 2020 Aibin He")
wbp = find_wb("32123336", "MOESM21")
if wbp:
    show_cols(wbp, "SourceData_Fig.3d", [1, 2, 3, 4], 1, 8, "Fig.3d head")
    show_cols(wbp, "SourceData_Fig.3d", [1, 2, 3, 4], 242, 250, "Fig.3d R242:250")
    show_cols(wbp, "SourceData_Fig.3d", [1, 2, 3, 4], 297, 305, "Fig.3d R297:305")
wbp = find_wb("32123336", "MOESM23")
if wbp:
    show_cols(wbp, "SourceData_Fig.5a", [1, 2, 3], 1, 8, "Fig.5a head")
    show_cols(wbp, "SourceData_Fig.5a", [1, 2, 3], 136, 146, "Fig.5a R136:146")
    show_cols(wbp, "SourceData_Fig.5a", [1, 2, 3], 253, 263, "Fig.5a R253:263")

# ==============================================================================
# PART 2: HUB B2 (AHMU HEFEI RING-3) CANDIDATES
# ==============================================================================
print("\n#################### PART 2: HUB B2 (AHMU HEFEI) CANDIDATES ####################")

# 1. PMID 42893998 (2026 Nat Commun, Xuesheng Liu) - DOUBLE MODALITY!
header("42893998", "B2 AHMU Ring-3 - DOUBLE MODALITY (Statcheck + 38 Excel Clones!)")
wbp = find_wb("42893998", "MOESM4")
if wbp:
    wb_tmp = openpyxl.load_workbook(wbp, data_only=True, read_only=True)
    print("  Sheets:", wb_tmp.sheetnames)
    wb_tmp.close()
    # Inspect Figure 1 for Statcheck recomputation (i, j)
    show_rows(wbp, "Figure 1", list(range(1, 55)), 1, 14, "Figure 1 (for EPM i / OFT j statcheck!)")
    # Inspect ALL exact-clone sheets!
    show_rows(wbp, "Figure 2", [1, 2, 62, 63, 64, 65, 66, 72, 78, 84, 88, 89, 90, 91, 92, 98, 104, 110], 1, 14, "Figure 2 clones")
    show_rows(wbp, "Figure 4", [1, 2, 26, 27, 28, 29, 30, 98, 99, 100, 101, 112, 113, 114, 115], 1, 14, "Figure 4 clones")
    show_rows(wbp, "Figure 6", [1, 2, 32, 33, 34, 35, 41, 46, 47, 48, 49, 55], 1, 14, "Figure 6 clones")
    show_rows(wbp, "Figure 8", [1, 2, 32, 33, 34, 35, 41, 46, 47, 48, 49, 55], 1, 14, "Figure 8 clones")
    show_rows(wbp, "Figure S6", [1, 2, 16, 17, 18, 19, 25, 42, 43, 44, 45, 51], 1, 14, "Figure S6 clones")
    show_cols(wbp, "Figure S3", [1, 2, 3, 4, 5], 1, 14, "Figure S3")
    show_cols(wbp, "Figure S14", [1, 2, 3, 4, 5], 1, 14, "Figure S14")
    for cap in xml_caption_search("42893998", r"open-arm time|Fig\. 2|Fig\. 4|Fig\. 6|Fig\. 8"):
        print("  XML_CAP:", cap[:240])

# 2. PMID 38461326 (2024 Commun Biol, Qiu Zhang)
header("38461326", "B2 AHMU Ring-3 - Commun Biol 2024 Qiu Zhang")
wbp = find_wb("38461326", "MOESM4")
if wbp:
    show_rows(wbp, "Fig. 1", [1, 16, 17, 18, 19, 20, 21, 22, 23], 1, 10, "Fig. 1 E19:H23")
    show_rows(wbp, " Fig. 4", [1, 13, 14, 15, 16, 17, 18, 19, 20], 1, 10, "Fig. 4 C16:F20")

# 3. PMID 39762312 (2025 Nat Commun, Ying Jiang)
header("39762312", "B2 AHMU Ring-3 - Nat Commun 2025 Ying Jiang")
wbp = find_wb("39762312", "MOESM10")
if wbp:
    show_cols(wbp, "Fig.6 graphs", [1, 2, 3, 4, 5], 1, 12, "Fig.6 graphs top")
    show_cols(wbp, "Fig.6 graphs", [1, 2, 3, 4, 5], 112, 125, "Fig.6 graphs R112:125")
    show_cols(wbp, "Fig. 1 graphs ", [22, 23, 24, 26, 27, 28], 1, 30, "Fig. 1 graphs W vs AA")

# 4. PMID 40301361 (2025 Nat Commun, Yan Liu)
header("40301361", "B2 AHMU Ring-3 - Nat Commun 2025 Yan Liu")
wbp = find_wb("40301361", "MOESM6")
if wbp:
    show_cols(wbp, "Fig.4g", [1, 2, 3, 4, 11, 12, 13], 1, 12, "Fig.4g")
    show_cols(wbp, "Supplementary Fig.5c", [1, 2, 3, 7, 8, 9], 1, 12, "Supp Fig.5c")
    show_cols(wbp, "Fig.4j", [1, 2, 3, 4, 5, 8, 9, 10], 1, 12, "Fig.4j C5 vs C9")
    show_cols(wbp, "Supplementary Fig.1b,c", [1, 10, 11, 12], 1, 12, "Supp Fig 1b,c C11")
    show_cols(wbp, "Supplementary Fig.4h", [1, 2, 3, 4], 1, 12, "Supp Fig 4h C3")

# 5. PMID 40595466 (2025 Nat Commun, Gangqiao Zhou)
header("40595466", "B2 AHMU Ring-3 - Nat Commun 2025 Gangqiao Zhou")
wbp = find_wb("40595466", "MOESM17")
if wbp:
    show_rows(wbp, "Fig.4f", [1, 2, 3, 6, 7, 8, 9, 39, 40, 41, 42, 43], 1, 13, "Fig.4f R7:8 vs R41:42")
    show_rows(wbp, "Fig.4s", [1, 2, 3, 19, 20, 21, 22, 23, 24, 25, 36, 37, 38, 39, 40, 41, 42], 1, 13, "Fig.4s R20:25 vs R37:42")

# 6. PMID 41107227 (2025 Nat Commun, Yu Wang)
header("41107227", "B2 AHMU Ring-3 - Nat Commun 2025 Yu Wang")
wbp = find_wb("41107227", "MOESM9")
if wbp:
    show_rows(wbp, "Figure 5", [49, 50, 51, 52, 53, 54, 55, 56], 1, 11, "Figure 5 F52:55")
    show_rows(wbp, "Figure 7", [45, 46, 47, 48, 49, 50, 51, 66, 67, 68, 69, 70, 71, 72], 1, 10, "Figure 7 D48:51 & G69:72")
    show_rows(wbp, "Figure 2", [1, 2, 5, 8, 11], 1, 10, "Figure 2 dCA3")
    show_rows(wbp, "SFigure 2", [1, 2, 3, 11, 19, 27], 1, 10, "SFigure 2 dCA3")

# 7. PMID 41436871 (2025 Commun Biol, Jiajie Tu)
header("41436871", "B2 AHMU Ring-3 - Commun Biol 2025 Jiajie Tu")
wbp = find_wb("41436871", "MOESM3")
if wbp:
    show_rows(wbp, "Figure S6", [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47], 1, 16, "Figure S6 D:H vs K:O")

# 8. PMID 42218253 (2026 Cell Death Differ, Ning Li)
header("42218253", "B2 AHMU Ring-3 - Cell Death Differ 2026 Ning Li")
wbp = find_wb("42218253", "MOESM3")
if wbp:
    show_rows(wbp, "Fig.1C", list(range(1, 18)), 1, 14, "Fig.1C D6:14 == H3:11")

# 9. PMID 42464346 (2026 J Exp Clin Cancer Res, Hao Gu)
header("42464346", "B2 AHMU Ring-3 - JECCR 2026 Hao Gu (Hardcoded in Formula Col + 80-val!)")
wbp = find_wb("42464346", "MOESM12")
if wbp:
    show_rows(wbp, "FIG4H", list(range(1, 22)), 1, 10, "MOESM12::FIG4H values")
    dump_formulas(wbp, "FIG4H", 30)
wbp = find_wb("42464346", "MOESM7")
if wbp:
    show_rows(wbp, "proteinGroups", [1, 2, 13, 14, 15, 16, 17, 25, 39, 40], 1, 11, "MOESM7::proteinGroups G vs H")
wbp = find_wb("42464346", "MOESM4")
if wbp:
    show_rows(wbp, "Sheet1", [1, 2, 3, 4, 5, 35, 36, 37, 38, 39, 70, 71], 1, 12, "MOESM4::Sheet1 H,I,J")

# 10. PMID 42711296 (2026 Nat Commun, Zongwei Li)
header("42711296", "B2 AHMU Ring-3 - Nat Commun 2026 Zongwei Li")
wbp = find_wb("42711296", "MOESM4")
if wbp:
    show_rows(wbp, "B1-9", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1, 14, "MOESM4::B1-9 J vs K")
wbp = find_wb("42711296", "MOESM5")
if wbp:
    show_rows(wbp, "IRF4-GFP", [1, 2, 3, 4, 5, 18, 19, 20, 21], 1, 14, "MOESM5::IRF4-GFP J vs K")
wbp = find_wb("42711296", "MOESM8")
if wbp:
    show_rows(wbp, "Fig.4", [1, 2, 10, 11, 12, 13, 14], 1, 10, "MOESM8::Fig.4 R13")
    show_rows(wbp, "Supplementary Fig. 6", [1, 2, 3, 4, 5, 6, 19, 20, 21, 22, 23, 24], 1, 10, "MOESM8::Supp Fig 6")
    show_rows(wbp, "Fig.6_replicates", [20, 21, 22, 23, 24, 25, 26, 27], 1, 10, "MOESM8::Fig.6_replicates")

# 11. Quick batch clearance checks for remaining B2 AHMU papers
for pm, sub, sh, rnums, cend, note in [
    ("38615060", "MOESM7", "Total", [1, 2, 3, 22, 36, 57], 10, "metabolomics POS IDs?"),
    ("38871792", "MOESM4", "Figure S7", [110, 111, 112, 113, 114, 115, 129, 130, 147, 148], 6, "Fig S7 repeated x-axis?"),
    ("39521900", "MOESM3", "213", [1, 84, 85, 86, 113, 117, 118, 126], 11, "213 H,I"),
    ("39730868", "MOESM3", "Figure6", [1, 2, 3, 4], 12, "Fig6 R2 vs R3"),
    ("41951812", "MOESM2", "Fig1", [1, 2, 3, 4], 25, "Fig1 vs Fig4 months"),
    ("41951812", "MOESM2", "Fig2", [1, 2, 3, 4, 5, 6, 7], 6, "Fig2 C2:C7"),
    ("41951812", "MOESM2", "Fig4", [1, 2, 3, 10, 11, 12, 13, 14, 15, 16], 12, "Fig4 C11:C16"),
    ("42026124", "MOESM3", "Extended Data Figure 5A", [1, 2, 3, 4, 5], 8, "ED Fig 5A"),
    ("42381062", "MOESM1", "Fig.7d", [1, 2, 3, 4, 5, 6], 8, "Fig.7d C3:6 vs E2:5"),
    ("42381062", "MOESM1", "Fig.2a", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 6, "Fig.2a B"),
    ("42381062", "MOESM1", "Fig.3a", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 14, "Fig.3a E,I,M"),
    ("42399815", "MOESM9", "merge", [1, 26, 39, 45, 178, 180, 192, 197], 14, "proteomics peptides?"),
]:
    header(pm, f"B2 Quick Check - {note}")
    wbp = find_wb(pm, sub)
    if wbp:
        show_rows(wbp, sh, rnums, 1, cend)

print("\n=== STEP 4B DONE ===")
