#!/usr/bin/env python3
"""Micro verification of final 4 edge cases: 41083534 Fig 4J/7F, 42067625 hidden row 14 + authors, 37198164 Data 3a vs 3c, 34413521 Ning Wu position."""
import json
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
META = {str(p["pmid"]): p for plist in S1["lab_papers"].values() for p in plist}

print("=== 1. LAB 1 PMID 41083534 (Qiubai Li) MOESM4 Figure 4J & Figure 7F ===")
p410 = next((XLSX_ROOT / "Lab1_QiubaiLi_AnbinHuang").glob("41083534*/41467_2025_64149_MOESM4_ESM.xlsx"))
wb = openpyxl.load_workbook(p410, data_only=True, read_only=True)
for sn, r1, r2, c1, c2 in [("Figure 4J", 1, 20, 1, 14), ("Figure 7F", 1, 15, 1, 22)]:
    ws = wb[sn]
    print(f"  [{sn}]:")
    for ri, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True), r1):
        if any(x is not None for x in row):
            print(f"    R{ri:2d}: {[round(x, 5) if isinstance(x, float) else x for x in row]}")
wb.close()

print("\n=== 2. LAB 4 PMID 42067625 (Bi-Feng Liu) AUTHORS & HIDDEN ROW 14 OF Fig. 5o-p ===")
m420 = META["42067625"]
for idx, a in enumerate(m420["authors"], 1):
    if idx <= 3 or idx >= len(m420["authors"]) - 3 or "bi-feng" in a["full_name"].lower() or "bifeng" in a["full_name"].lower():
        print(f"  Author #{idx}/{len(m420['authors'])}: {a['full_name']} | {a['affs'][:1]}")
p420_7 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("42067625*/41564_2026_2351_MOESM7_ESM.xlsx"))
wb = openpyxl.load_workbook(p420_7, data_only=True, read_only=True)
ws = wb["Fig. 5o-p"]
for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=22, max_col=10, values_only=True), 1):
    if any(x is not None for x in row):
        print(f"  Fig.5o-p R{ri:2d}: {list(row)}")
wb.close()

print("\n=== 3. LAB 4 PMID 37198164 (Yu Xue) MOESM6 Data 3a RAW mRNA for fabp vs sea & CG15465 vs rg ===")
p371_6 = next((XLSX_ROOT / "Lab4_BiFengLiu_PengChen_YuXue").glob("37198164*/41467_2023_38414_MOESM6_ESM.xlsx"))
wb = openpyxl.load_workbook(p371_6, data_only=True, read_only=True)
ws = wb["Supplementary Data 3a"]
targets = {"fabp", "sea", "CG15465", "rg", "CG9279", "l(3)76BDr", "CG14683", "pug"}
for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=20000, max_col=15, values_only=True), 1):
    if ri <= 5 or (row[0] and str(row[0]).strip() in targets):
        print(f"  Data 3a R{ri:5d}: {[round(x, 4) if isinstance(x, float) else x for x in row[:12]]}")
wb.close()

print("\n=== 4. LAB 3 PMID 34413521 NING WU EXACT POSITION ===")
m344 = META["34413521"]
for idx, a in enumerate(m344["authors"], 1):
    if idx <= 3 or idx >= len(m344["authors"]) - 3 or "ning wu" in a["full_name"].lower():
        print(f"  Author #{idx}/{len(m344['authors'])}: {a['full_name']} | {a['affs'][:1]}")
