#!/usr/bin/env python3
"""3-second micro-check: PMC10801921 Fig 3h Col R + PMC10786390 Fig 3E Col E vs Col I."""
from pathlib import Path
import numpy as np
import openpyxl

XLSX = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2/xlsx")

# 1. PMC10801921 Fig 3h cols O..W
wb = openpyxl.load_workbook(XLSX / "PMC10801921/pnas.2319335121.sd02.xlsx", data_only=True)
ws = wb["Fig 3h"]
print("=== PMC10801921 Fig 3h cols O..W ===")
for r in range(1, 36):
    vals = [ws.cell(r, c).value for c in range(15, 24)]
    if any(v is not None for v in vals):
        print(f"R{r:2d}: " + " | ".join(f"{openpyxl.utils.get_column_letter(15+i)}={v}" for i, v in enumerate(vals) if v is not None))
# Also check rows 42..65 cols Q..W for ANOVA of that panel!
print("--- Fig 3h stats cols Q..W ---")
for r in range(42, 65):
    vals = [ws.cell(r, c).value for c in range(17, 24)]
    if any(v is not None for v in vals):
        print(f"R{r:2d}: " + " | ".join("" if v is None else str(v)[:30] for v in vals))
# Compute exact mean of Col Q & Col R with vs without duplicates!
colQ = [float(ws.cell(r, 17).value) for r in range(6, 40) if isinstance(ws.cell(r, 17).value, (int, float))]
colR = [float(ws.cell(r, 18).value) for r in range(6, 40) if isinstance(ws.cell(r, 18).value, (int, float))]
print(f"Col Q (n={len(colQ)}): mean={np.mean(colQ):.6f}")
print(f"Col R ALL (n={len(colR)}): mean={np.mean(colR):.6f} | Q-R={np.mean(colQ)-np.mean(colR):.4f}")
# Find exact duplicate rows in Col R
seen = {}
dups_r = []
for r in range(6, 40):
    v = ws.cell(r, 18).value
    if isinstance(v, (int, float)):
        rv = round(float(v), 6)
        if rv in seen:
            dups_r.append((seen[rv], r, rv))
        else:
            seen[rv] = r
print(f"Col R dups ({len(dups_r)}): {dups_r}")
wb.close()

# 2. PMC10786390 Fig 3E rows 21..32 + full Col E vs Col I comparison!
wb2 = openpyxl.load_workbook(XLSX / "PMC10786390/pbio.3002433.s032.xlsx", data_only=True)
ws2 = wb2["Figure 3"]
print("\n=== PMC10786390 Figure 3E rows 21..32 ===")
for r in range(21, 33):
    vals = [ws2.cell(r, c).value for c in range(1, 14)]
    if any(v is not None for v in vals):
        print(f"R{r:2d}: " + " | ".join("" if v is None else str(v)[:18] for v in vals))
# Compare ALL pairs of columns B..M across rows 28..end!
n_rows = 0
eq_ei = 0
for r in range(28, ws2.max_row + 1):
    ve = ws2.cell(r, 5).value
    vi = ws2.cell(r, 9).value
    if isinstance(ve, (int, float)) and isinstance(vi, (int, float)):
        n_rows += 1
        if abs(ve - vi) < 1e-9:
            eq_ei += 1
print(f"Col E vs Col I across rows 28..{ws2.max_row}: {eq_ei}/{n_rows} EXACT EQUAL cells!")
wb2.close()
