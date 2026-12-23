#!/usr/bin/env python3
"""Deep forensic verification of PMC12823430 (Nature Aging 2025), 41586_2022_4782, 41587_2022_1419, and 41586_2020_2223 hidden sheet."""
import json
import numpy as np
import openpyxl
import pandas as pd

print("=== 1. DEEP AUDIT OF PMC12823430 (Nature Aging 2025, 10.1038/s43587-025-01028-4) ===")
for fn in (
    "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl/43587_2025_1028_MOESM15_ESM.xlsx",
    "/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl/43587_2025_1028_MOESM16_ESM.xlsx",
):
    print(f"\n--- FILE: {fn.split('/')[-1]} ---")
    wb = openpyxl.load_workbook(fn, data_only=False)
    print("  docProps creator/lastModifiedBy:", wb.properties.creator, "|", wb.properties.lastModifiedBy, "| created:", wb.properties.created, "| mod:", wb.properties.modified)
    for sh in wb.sheetnames:
        ws = wb[sh]
        # Count formulas
        n_f = sum(1 for row in ws.iter_rows(values_only=True) for v in row if isinstance(v, str) and v.startswith("="))
        # Scan all pairs of horizontal numeric rows with >= 6 overlap for exact constant offset
        rows_data = []
        for r in range(1, ws.max_row + 1):
            vals = {}
            lbl = ""
            for c in range(1, ws.max_column + 1):
                v = ws.cell(r, c).value
                if c <= 2 and isinstance(v, str) and v.strip():
                    lbl = v.strip()
                elif isinstance(v, (int, float)) and not isinstance(v, bool):
                    if c > 1:  # skip col A month/index
                        vals[c] = float(v)
            if len(vals) >= 6:
                rows_data.append((r, lbl or str(ws.cell(r, 1).value), vals))
        hits = []
        for i in range(len(rows_data)):
            for j in range(i + 1, len(rows_data)):
                r1, l1, d1 = rows_data[i]
                r2, l2, d2 = rows_data[j]
                common = sorted(set(d1.keys()) & set(d2.keys()))
                if len(common) < 6:
                    continue
                a = np.array([d1[c] for c in common])
                b = np.array([d2[c] for c in common])
                if np.std(a) < 1e-6:
                    continue
                diffs = np.round(b - a, 4)
                # Find modal difference count
                vals_u, counts_u = np.unique(diffs, return_counts=True)
                top_idx = int(np.argmax(counts_u))
                mode_diff = float(vals_u[top_idx])
                mode_cnt = int(counts_u[top_idx])
                if mode_cnt >= max(7, int(0.65 * len(common))):
                    hits.append((r1, l1, r2, l2, mode_diff, mode_cnt, len(common), a[:9].tolist(), b[:9].tolist()))
        print(f"  Sheet '{sh}': formulas={n_f}, numeric_rows={len(rows_data)}, constant-offset row pairs={len(hits)}")
        for h in hits[:8]:
            print(f"    Row {h[0]}({h[1]}) vs Row {h[2]}({h[3]}): offset={h[4]:+.2f} EXACT in {h[5]}/{h[6]} mice | a={h[7][:6]} | b={h[8][:6]}")

print("\n=== 2. 41586_2022_4782_MOESM7_ESM.xlsx (Nature 2022) MC 12 vs MC 15 ===")
fp2 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41586-022-04782-2/41586_2022_4782_MOESM7_ESM.xlsx"
df2 = pd.read_excel(fp2, sheet_name="5d")
mc_cols = [c for c in df2.columns if "MC" in str(c)]
print("  MC cols:", mc_cols[:20])
for c1, c2 in [("MC 12", "MC 15")]:
    if c1 in df2.columns and c2 in df2.columns:
        eq = (df2[c1] == df2[c2]).sum()
        print(f"  {c1} vs {c2}: exact equal={eq}/{len(df2)} | {c1}[:8]={df2[c1].head(8).round(6).tolist()} | {c2}[:8]={df2[c2].head(8).round(6).tolist()}")
# Check ALL exact column pairs in all sheets of 41586_2022_4782_MOESM7_ESM.xlsx!
xl2 = pd.ExcelFile(fp2)
for sh in xl2.sheet_names:
    d = xl2.parse(sh)
    num_c = [c for c in d.columns if pd.api.types.is_numeric_dtype(d[c]) and d[c].notna().sum() >= 30]
    for i in range(len(num_c)):
        for j in range(i + 1, len(num_c)):
            a, b = d[num_c[i]].to_numpy(), d[num_c[j]].to_numpy()
            m = np.isfinite(a) & np.isfinite(b)
            if np.sum(m) >= 30 and np.std(a[m]) > 1e-6 and np.allclose(a[m], b[m], atol=1e-9):
                print(f"  EXACT COL CLONE in sheet '{sh}': {num_c[i]} == {num_c[j]} (n={int(np.sum(m))}, first4={a[m][:4].round(6).tolist()})")

print("\n=== 3. 41587_2022_1419_MOESM9_ESM.xlsx sheet1 Col_I vs Col_R ===")
fp3 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41587-022-01419-7/41587_2022_1419_MOESM9_ESM.xlsx"
df3 = pd.read_excel(fp3, sheet_name="sheet1", nrows=20)
print("  COLS:", list(df3.columns)[:20])
print(df3.iloc[:10, [0, 8, 17]].to_string())

print("\n=== 4. 41586_2020_2223_MOESM7_ESM.xlsx HIDDEN SHEET 'Extended' FORMULAS ===")
fp4 = "/home/auditor/10T3/paper_audit/cohort_sourcedata/wave2/xlsx/10.1038_s41586-020-2223-y/41586_2020_2223_MOESM7_ESM.xlsx"
wb4 = openpyxl.load_workbook(fp4, data_only=False)
ws4 = wb4["Extended"]
forms4 = []
for row in ws4.iter_rows():
    for c in row:
        if isinstance(c.value, str) and c.value.startswith("="):
            forms4.append((c.coordinate, c.value))
print(f"  Hidden sheet 'Extended': {len(forms4)} formulas; first 10:", forms4[:10])
