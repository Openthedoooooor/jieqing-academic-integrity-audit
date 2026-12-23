#!/usr/bin/env python3
"""Quick 2-target verification for 41467_2026_78104 SuppFig17 cols 13..45 and 43018_2025_1058 sheet 3c hidden rows."""
import openpyxl
import pandas as pd

fp1 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41467-026-78104-9/41467_2026_78104_MOESM5_ESM.xlsx"
df1 = pd.read_excel(fp1, sheet_name="Supplementary Fig. 17", nrows=6)
print("=== 41467_2026_78104 SuppFig17 top headers across all 46 cols ===")
for i, c in enumerate(df1.columns):
    v0 = df1.iloc[0, i]
    v1 = df1.iloc[1, i]
    v2 = df1.iloc[2, i]
    if not str(c).startswith("Unnamed") or pd.notna(v0) or i in (1,3,5,8,10,12,15,21,26,32,37,43):
        print(f"  col {i:2d}: hdr={c!r} | r0={v0!r} | r1={v1!r} | r2={v2!r}")

fp2 = "/home/auditor/10T3/paper_audit/formula_rng_hunter/harvested_jieqing_supp/10.1038_s43018-025-01058-2/43018_2025_1058_MOESM7_ESM.xlsx"
wb2 = openpyxl.load_workbook(fp2, data_only=True)
ws2 = wb2["3c"]
print("\n=== 43018_2025_1058 sheet 3c first 16 rows (showing hidden state) ===")
for r in range(1, 17):
    hid = ws2.row_dimensions[r].hidden
    vals = [ws2.cell(r, c).value for c in range(1, 8)]
    print(f"  row {r:2d} (hidden={hid}): {vals}")
