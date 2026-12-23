import openpyxl, os, math
wb = openpyxl.load_workbook(os.path.expanduser("~/adv8_work/wave3/s43018-026-01284-2/43018_2026_1284_MOESM3_ESM.xlsx"), data_only=True)
ws = wb["Extended Data Fig.7"]
print("max_row:", ws.max_row, "max_col:", ws.max_column)
for r in range(1, ws.max_row+1):
    rv = [ws.cell(r, c).value for c in range(1, ws.max_column+1)]
    if any(isinstance(x, str) and ("7j" in x.lower() or "polysome" in x.lower() or "repeat" in x.lower() or "fraction" in x.lower()) for x in rv):
        print(f"HIT R{r:03d}:", rv[:12])
# Print rows 155..max_row
for r in range(max(1, ws.max_row-30), ws.max_row+1):
    rv = [ws.cell(r, c).value for c in range(1, 14)]
    if any(x is not None for x in rv):
        print(f"R{r:03d}:", rv)
