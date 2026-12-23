# -*- coding: utf-8 -*-
import openpyxl

p1 = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s1.xlsx"
wb1 = openpyxl.load_workbook(p1, data_only=False)
ws = wb1["Fig5"]
print("=== adr4458_data_file_s1.xlsx :: Fig5 (rows 1..25, cols A..P) ===")
for r in range(1, 26):
    vals = [ws.cell(r, c).value for c in range(1, 17)]
    if any(v is not None for v in vals):
        print(f"R{r:02d}:", vals)

print("\n=== adr4458_data_file_s1.xlsx :: Fig5 (F3:F20 vs M3:M20 exact diff) ===")
for r in range(1, 22):
    vf = ws.cell(r, 6).value
    vm = ws.cell(r, 13).value
    diff = None
    if isinstance(vf, (int, float)) and isinstance(vm, (int, float)):
        diff = round(vm - vf, 8)
    print(f"R{r:02d}: A={ws.cell(r,1).value!r} | B={ws.cell(r,2).value!r} | F={vf!r} | M={vm!r} | M-F={diff}")

print("\n=== adr4458_data_file_s1.xlsx :: Fig5 (rows 75..92, cols Q..Y) ===")
for r in range(75, min(93, ws.max_row+1)):
    vals = [ws.cell(r, c).value for c in range(17, min(26, ws.max_column+1))]
    if any(v is not None for v in vals):
        print(f"R{r:02d}:", vals)
wb1.close()

p2 = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s2.xlsx"
wb2 = openpyxl.load_workbook(p2, data_only=False)
ws2 = wb2["FigS7A PCA data"]
print("\n=== adr4458_data_file_s2.xlsx :: FigS7A PCA data ===")
print("R01:", [ws2.cell(1, c).value for c in range(1, ws2.max_column+1)])
print("R02:", [ws2.cell(2, c).value for c in range(1, ws2.max_column+1)])
print("R03:", [ws2.cell(3, c).value for c in range(1, ws2.max_column+1)])
print("R26:", [ws2.cell(26, c).value for c in range(1, ws2.max_column+1)])

# Check ALL duplicate numeric rows in FigS7A PCA data
seen = {}
for r in range(2, ws2.max_row+1):
    row_vals = [ws2.cell(r, c).value for c in range(3, 9)]
    if all(isinstance(x, (int, float)) for x in row_vals):
        key = tuple(round(x, 6) for x in row_vals)
        if key in seen:
            print(f"  DUP ROW: R{seen[key]} ({ws2.cell(seen[key],1).value!r}, {ws2.cell(seen[key],2).value!r}) == R{r} ({ws2.cell(r,1).value!r}, {ws2.cell(r,2).value!r})")
        else:
            seen[key] = r

ws6 = wb2["FigS6"]
print("\n=== adr4458_data_file_s2.xlsx :: FigS6 (P1:Q8, D54:E60, AB1:AC10) ===")
for r in range(1, 10):
    print(f"R{r:02d} O..R:", [ws6.cell(r, c).value for c in range(15, 19)], "| AA..AC:", [ws6.cell(r, c).value for c in range(27, 30)])
for r in range(52, 61):
    print(f"R{r:02d} A..F:", [ws6.cell(r, c).value for c in range(1, 7)])
wb2.close()
