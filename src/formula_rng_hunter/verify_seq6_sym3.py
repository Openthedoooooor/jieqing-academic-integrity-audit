#!/usr/bin/env python3
"""Raw-cell verification of SEQ6-1 (Nature Microbiology 2020, p=9.61e-15) and top F6 SYM3 candidates."""
import openpyxl
import pandas as pd

print("=== 1. SEQ6-1: 41564_2020_700_MOESM22_ESM.xlsx (Nature Microbiology 2020) Sheet3 ===")
fp1 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41564-020-0700-6/41564_2020_700_MOESM22_ESM.xlsx"
wb1 = openpyxl.load_workbook(fp1, data_only=False)
print("  Sheets:", [(s.title, s.sheet_state) for s in wb1.worksheets])
print("  docProps:", wb1.properties.creator, "|", wb1.properties.lastModifiedBy, "|", wb1.properties.created, "|", wb1.properties.modified)
ws1 = wb1["Sheet3"]
print(f"  Sheet3 dims: {ws1.max_row}x{ws1.max_column}")
for r in range(1, min(ws1.max_row + 1, 55)):
    vals = [ws1.cell(r, c).value for c in range(1, min(ws1.max_column + 1, 14))]
    if any(v is not None for v in vals):
        print(f"  R{r:2d}: {vals}")

print("\n=== 2. SYM3-22: 41467_2025_64212_MOESM4_ESM.xlsx Fig. 3G ===")
fp2 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41467-025-64212-5/41467_2025_64212_MOESM4_ESM.xlsx"
df2 = pd.read_excel(fp2, sheet_name="Fig. 3G", nrows=10)
print(df2.iloc[:8, :8].to_string())

print("\n=== 3. SYM3-23: 43587_2025_1028_MOESM14_ESM.xlsx Fig. 7f rows 82..95 ===")
fp3 = "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl/43587_2025_1028_MOESM14_ESM.xlsx"
wb3 = openpyxl.load_workbook(fp3, data_only=True)
ws3 = wb3["Fig. 7f"]
print("  Row 1..3:")
for r in (1, 2, 3):
    print(f"  R{r}: {[ws3.cell(r, c).value for c in range(1, 10)]}")
print("  Row 82..95:")
for r in range(82, min(ws3.max_row + 1, 96)):
    print(f"  R{r}: {[ws3.cell(r, c).value for c in range(1, 10)]}")

print("\n=== 4. SYM3-18: 41556_2025_1610_MOESM19_ESM.xlsx Extended Data Figure 6 ===")
fp4 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41556-025-01610-3/41556_2025_1610_MOESM19_ESM.xlsx"
df4 = pd.read_excel(fp4, sheet_name="Extended Data Figure 6", nrows=35)
print(df4.iloc[20:34, :7].to_string())

print("\n=== 5. SYM3-16: 41467_2026_80360_MOESM4_ESM.xlsx Supplementary Figure 23 ===")
fp5 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/xlsx/10.1038_s41467-026-80360-8/41467_2026_80360_MOESM4_ESM.xlsx"
df5 = pd.read_excel(fp5, sheet_name="Supplementary Figure 23", nrows=10)
print("  Cols 36..42:", list(df5.columns)[36:43])
print(df5.iloc[:6, 36:43].to_string())
