#!/usr/bin/env python3
import math, os, openpyxl, numpy as np
W3 = os.path.expanduser("~/adv8_work/wave3")
def fn(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) else None

# 1. W3-L1-03 MOESM5 F.2b/F.2c/F.2d & MOESM9 F.4b
print("=== W3-L1-03 ===")
w5 = openpyxl.load_workbook(f"{W3}/s41590-020-0699-0/41590_2020_699_MOESM5_ESM.xlsx", data_only=True)["Sheet1"]
print("F.2b VSV (R15) / F.2c VSV (R24) cols C..H:")
r15 = [fn(w5.cell(15, c).value) for c in range(3, 9)]
r24 = [fn(w5.cell(24, c).value) for c in range(3, 9)]
print("  F.2b R15:", r15)
print("  F.2c R24:", r24)
print("  F.2b/F.2c:", [round(a/b, 5) for a,b in zip(r15, r24)])
# Find F.2b/F.2c exact ratios across all rows 12..17 vs 21..26
for r_b in range(12, 18):
    lbl = w5.cell(r_b, 2).value
    vb = [fn(w5.cell(r_b, c).value) for c in range(3, 9)]
    vc = [fn(w5.cell(r_b+9, c).value) for c in range(3, 9)]
    if all(x is not None and x != 0 for x in vb+vc):
        print(f"  {lbl}: F2b/F2c = {[round(a/b, 5) for a,b in zip(vb, vc)]}")
for r_b in range(12, 18):
    lbl = w5.cell(r_b, 2).value
    vb = [fn(w5.cell(r_b, c).value) for c in range(3, 9)]
    vd = [fn(w5.cell(r_b+18, c).value) for c in range(3, 9)]
    if all(x is not None and x != 0 for x in vb+vd):
        print(f"  {lbl}: F2d/F2b = {[round(d/b, 5) for b,d in zip(vb, vd)]}")
w9 = openpyxl.load_workbook(f"{W3}/s41590-020-0699-0/41590_2020_699_MOESM9_ESM.xlsx", data_only=True)["Sheet1"]
print("F.4b Rep2/Rep1 and Rep3/Rep1:")
for r in range(8, 12):
    lbl = w9.cell(r, 2).value
    for grp, cs in [("DMSO", [3,4,5]), ("RSL3", [6,7,8])]:
        v = [fn(w9.cell(r, c).value) for c in cs]
        print(f"  {lbl} {grp}: {v} | r2/r1={v[1]/v[0]:.6f}, r3/r1={v[2]/v[0]:.6f}")

# 2. W3-L1-04 MOESM4 supp fig 4 & 12
print("\n=== W3-L1-04 ===")
wb4 = openpyxl.load_workbook(f"{W3}/s41467-022-32505-8/41467_2022_32505_MOESM4_ESM.xlsx", data_only=True)
ws4 = wb4["supplementary  figure 4"]
print("supp fig 4 rows (max_row=%d):" % ws4.max_row)
for r in range(1, ws4.max_row+1):
    rv = [ws4.cell(r, c).value for c in range(1, 10)]
    if any(x is not None for x in rv):
        print(f"  R{r:02d}: {rv}")
ws12 = wb4["supplementary  figure 12"]
print("supp fig 12 sample rows (max_row=%d):" % ws12.max_row)
for r in range(1, min(ws12.max_row+1, 25)):
    rv = [ws12.cell(r, c).value for c in range(1, 10)]
    if any(x is not None for x in rv):
        print(f"  R{r:02d}: {rv}")

# 3. W3-L1-10 MOESM3 ExFig.7j
print("\n=== W3-L1-10 ===")
wb10 = openpyxl.load_workbook(f"{W3}/s43018-026-01284-2/43018_2026_1284_MOESM3_ESM.xlsx", data_only=True)
ws7 = wb10["Extended Data Fig.7"]
for r in range(1, ws7.max_row+1):
    rv = [ws7.cell(r, c).value for c in range(1, 14)]
    if any(isinstance(x, str) and "7j" in x.lower() for x in rv):
        print(f"Found 7j at row {r}:")
        for rr in range(r, min(r+22, ws7.max_row+1)):
            row_v = [ws7.cell(rr, c).value for c in range(1, 12)]
            if any(x is not None for x in row_v):
                print(f"  R{rr:03d}: {row_v}")
        break

# 4. W3-L1-12 MOESM4 Fig 5c
print("\n=== W3-L1-12 ===")
wb12 = openpyxl.load_workbook(f"{W3}/s41467-020-20723-x/41467_2020_20723_MOESM4_ESM.xlsx", data_only=True)
ws5 = wb12["Figure 5"]
for r in range(1, ws5.max_row+1):
    rv = [ws5.cell(r, c).value for c in range(1, 13)]
    if any(x is not None for x in rv):
        if r >= 25 and r <= 55:
            print(f"  R{r:02d}: {rv}")
