#!/usr/bin/env python3
import os, math, xlrd
from collections import Counter

fp = os.path.expanduser("~/audit_BH2_mentors_tongji/xlsx/xuetao_cao/38346956/41467_2024_45539_MOESM4_ESM.xls")
wb = xlrd.open_workbook(fp)
by_sh = Counter()
samples = []
three_dp_mid = 0
three_dp_tri = 0
for sh in wb.sheets():
    for r in range(sh.nrows):
        vals = []
        for c in range(sh.ncols):
            cell = sh.cell(r, c)
            if cell.ctype == xlrd.XL_CELL_NUMBER and math.isfinite(cell.value):
                vals.append((c, float(cell.value)))
        for i in range(len(vals)-2):
            p0,v0 = vals[i]; p1,v1 = vals[i+1]; p2,v2 = vals[i+2]
            if p1 != p0+1 or p2 != p1+1: continue
            if v0 == v1 or v1 == v2 or v0 == v2: continue
            sv = sorted([v0,v1,v2])
            if sv[2]-sv[0] < 0.005 or sv[2]-sv[0] > 50: continue
            is_mid = abs((sv[1]-sv[0]) - (sv[2]-sv[1])) <= 1e-9
            def dp3(x):
                s = f"{x:.6f}".rstrip("0")
                return "." in s and len(s.split(".")[1]) >= 3
            if dp3(v0) or dp3(v1) or dp3(v2):
                three_dp_tri += 1
                if is_mid: three_dp_mid += 1
            if is_mid:
                by_sh[sh.name] += 1
                if (dp3(v0) and dp3(v1)) or len(samples) < 12:
                    lbl = str(sh.cell_value(r, 0))[:20] if sh.ncols > 0 else ""
                    if len(samples) < 20:
                        samples.append((sh.name, r+1, lbl, [round(v0,4), round(v1,4), round(v2,4)], round(sv[1]-sv[0], 4)))
print("Midpoints by sheet:", dict(by_sh))
print(f"Any-3dp triplets midpoints: {three_dp_mid}/{three_dp_tri}")
for s in samples[:16]:
    print(" ", s)
