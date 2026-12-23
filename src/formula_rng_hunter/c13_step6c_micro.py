#!/usr/bin/env python3
"""Micro verification of 42722888 exact column alignment + 41781710 all MOESM12 headers."""
import json
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")

print("=== A. 42722888 MOESM6 f Proteinuria EXACT COLUMN-ALIGNED VALUES ===")
p6 = OUT_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7/41591_2026_4572_MOESM6_ESM.xlsx"
wb6 = openpyxl.load_workbook(p6, data_only=True, read_only=True)
ws6 = wb6["f Proteinuria"]
rows6 = [list(r) for r in ws6.iter_rows(min_row=1, max_row=45, max_col=14, values_only=True)]
wb6.close()

for title_r, hdr_r, start_r, end_r in [("24h Urine Protein", 3, 4, 14), ("UPCR", 16, 17, 27), ("eGFR", 29, 30, 43)]:
    print(f"\n  [{title_r}]:")
    hdr = rows6[hdr_r]
    for r in range(start_r, end_r):
        row = rows6[r]
        if row and row[0]:
            pairs = [f"{hdr[c]}={row[c]}" for c in range(1, min(len(hdr), len(row))) if row[c] is not None]
            print(f"    {str(row[0]):4s}: " + ", ".join(pairs))

print("\n=== B. 42722888 MOESM4 ST13-Kidney Biomarkers P1..P12 ALL ROWS ===")
p4 = OUT_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7/41591_2026_4572_MOESM4_ESM.xlsx"
wb4 = openpyxl.load_workbook(p4, data_only=True, read_only=True)
ws4 = wb4["ST13-Kidney Biomarkers"]
rows4 = [list(r) for r in ws4.iter_rows(min_row=1, max_row=100, max_col=20, values_only=True)]
wb4.close()
hdr4 = rows4[0]
print("  ST13 header cols:", [(i, v) for i, v in enumerate(hdr4) if v is not None])
cur_p = ""
for ri, row in enumerate(rows4[1:], 2):
    if row[0] and str(row[0]).startswith("P") and len(str(row[0])) <= 3:
        cur_p = str(row[0])
    elif row[0] in ("24h protein", "UPCR", "eGFR"):
        pairs = [f"{hdr4[c]}={row[c]}" for c in range(4, min(len(hdr4), len(row))) if row[c] is not None]
        print(f"    {cur_p:3s} {str(row[0]):11s}: " + ", ".join(pairs))

print("\n=== C. 41781710 MOESM12 ALL SHEET HEADERS & ROW COUNTS ===")
p417 = OUT_DIR / "ring3_xlsx/41781710_10.1038_s41590-026-02456-z/41590_2026_2456_MOESM12_ESM.xlsx"
wb12 = openpyxl.load_workbook(p417, data_only=True, read_only=True)
for sn in wb12.sheetnames:
    ws = wb12[sn]
    rws = [list(r) for r in ws.iter_rows(min_row=1, max_row=12, max_col=8, values_only=True)]
    hdrs = [r for r in rws[:3] if any(x is not None for x in r)]
    print(f"  Sheet '{sn}': headers={hdrs}")
wb12.close()
