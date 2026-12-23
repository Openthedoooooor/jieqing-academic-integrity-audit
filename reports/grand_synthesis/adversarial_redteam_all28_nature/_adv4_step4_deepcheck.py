#!/usr/bin/env python3
import math, sys
from pathlib import Path

BASE = Path.home() / "adv4_nature28"
DL = BASE / "downloads"
sys.path.insert(0, str(BASE))
from _adv4_step3_surgical import load_wb, find_file, dump_range, col_to_idx

# 1. #01: Test -log2(val) quantization in MOESM38::Extended Data Fig. 2j!
print("=== #01 (41339550) qPCR 2^-ddCt QUANTIZATION CHECK ===")
p1 = find_file(DL / "01_41339550", "MOESM38")
wb1, _ = load_wb(p1)
sn1 = [k for k in wb1 if "2j" in k.lower()][0]
c1 = wb1[sn1]["cells"]
for r in range(3, 14):
    lab = c1.get((1, r), (None,None,None,None))[3]
    vals = [c1.get((ci, r), (None,None,None,None))[1] for ci in range(2, 8)]
    l2s = [round(-math.log2(v), 6) if v and v > 0 else None for v in vals]
    print(f"  R{r:2d} {str(lab):8s} | -log2={l2s}")

# 2. #16: Check legacy .xls for Figure 4a using xlrd if available
print("\n=== #16 (38961290) LEGACY .XLS CHECK ===")
try:
    import xlrd
    for xp in sorted((DL / "16_38961290").glob("*.xls")):
        bk = xlrd.open_workbook(str(xp), on_demand=True)
        names = bk.sheet_names()
        hits = [n for n in names if "4a" in n.lower() or "4 a" in n.lower() or n.strip().lower() == "a"]
        if hits or "4" in xp.name:
            # check if sheet contains PDO or Cisplatin
            for n in names:
                sh = bk.sheet_by_name(n)
                txt = " ".join(str(sh.cell_value(r, c)) for r in range(min(5, sh.nrows)) for c in range(min(10, sh.ncols)))
                if any(w in txt.lower() for w in ("pdo", "cisplatin", "stiripentol")):
                    print(f"  HIT {xp.name} [{n}] rows={sh.nrows} cols={sh.ncols}")
                    if sh.nrows >= 22 and sh.ncols >= 9:
                        diffs = []
                        for dr in range(7):
                            row_d = []
                            for dc in range(7):
                                v1 = sh.cell_value(3+dr, 2+dc)
                                v2 = sh.cell_value(15+dr, 2+dc)
                                if isinstance(v1, (int, float)) and isinstance(v2, (int, float)):
                                    row_d.append(round(v2 - v1, 6))
                            diffs.append(row_d)
                        print("    PDO5-PDO4 deltas (first 3 rows):", diffs[:3])
        bk.release_resources()
except Exception as e:
    print("  xlrd err:", e)

# 3. #17: Check Fig.1e formulas and G3:G10 clones
print("\n=== #17 (38866052) Fig.1e FORMULA & CLONE CHECK ===")
p17 = find_file(DL / "17_38866052", "MOESM3")
wb17, _ = load_wb(p17)
c17 = wb17["Fig.1e"]["cells"]
f_cells = [(col, row, val[2]) for (col, row), val in c17.items() if val[2]]
print(f"  Fig.1e total formulas={len(f_cells)}, sample={f_cells[:5]}")
print("  Fig.1e HDRs:", dump_range(c17, "A", "K", 1, 3))
print("  Fig.1e G3:G10:", [c17.get((7, r), (None,))[0] for r in range(3, 11)])
# Find which column matches G3:G10
for col in range(1, 15):
    vals = [c17.get((col, r), (None,))[0] for r in range(3, 15)]
    gset = {c17.get((7, r), (None,))[0] for r in range(3, 11) if c17.get((7, r), (None,))[0] is not None}
    if col != 7:
        ov = sum(1 for v in vals if v in gset and v is not None)
        if ov >= 4:
            print(f"  MATCH Col {col} ({c17.get((col,2),(None,))[3]}): {ov}/8 values match G3:G10")

# 4. #18: Check ED Fig 3d exact rows 15, 16, 17, 24
print("\n=== #18 (39322678) ED Fig. 3d OFFSET CHECK ===")
p18 = find_file(DL / "18_39322678", "MOESM18")
wb18, _ = load_wb(p18)
c18 = wb18["Extended Data Fig. 3d"]["cells"]
for r in (15, 16, 17, 24):
    print(f"  R{r}:", dump_range(c18, "A", "J", r, r)[0])

# 5. #22: Check ED Fig 7a midpoints
print("\n=== #22 (35922508) ED Fig. 7a MIDPOINT CHECK ===")
p22 = find_file(DL / "22_35922508", "MOESM16")
wb22, _ = load_wb(p22)
s22 = [k for k in wb22 if "7a" in k.lower()][0]
c22 = wb22[s22]["cells"]
print(f"  {p22.name} [{s22}] sh_f={wb22[s22]['formula_count']}")
for row in dump_range(c22, "A", "H", 1, 7):
    print(" ", row)
# Check M4=(M1+M2)/2 etc. in cols B..G
for cbase in (2, 8, 14, 20):
    v = [c22.get((cbase + i, 2), (None,))[1] for i in range(6)]
    if all(x is not None for x in v):
        m4 = (v[0]+v[1])/2; m5 = (v[1]+v[2])/2; m6 = (v[0]+v[2])/2
        print(f"  Group col {cbase} R2: real={v[:3]} synth={v[3:]} | diffs={[round(v[3]-m4,6), round(v[4]-m5,6), round(v[5]-m6,6)]}")

# 6. #24: Check Exp#1/#2/#3 exact values in 4.c
print("\n=== #24 (33597749) Fig. 4c CHECK ===")
p24 = find_file(DL / "24_33597749", "MOESM17")
wb24, _ = load_wb(p24)
c24 = wb24["4.c"]["cells"]
print("  Exp#1 (C18:E18, C19:E19, C20:E20):")
for r in (17,18,19,20):
    print(f"    R{r}:", [c24.get((ci, r), (None,))[0] for ci in range(3, 6)])
print("  Exp#2 (G17:I20):")
for r in (17,18,19,20):
    print(f"    R{r}:", [c24.get((ci, r), (None,))[0] for ci in range(7, 10)])
print("  Exp#3 (J17:L20):")
for r in (17,18,19,20):
    print(f"    R{r}:", [c24.get((ci, r), (None,))[0] for ci in range(10, 13)])
