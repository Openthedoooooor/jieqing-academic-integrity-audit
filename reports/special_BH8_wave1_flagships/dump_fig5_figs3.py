# -*- coding: utf-8 -*-
import openpyxl

p1 = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s1.xlsx"
wb1 = openpyxl.load_workbook(p1, data_only=False)
ws = wb1["Fig5"]

print("=== COMPLETE DUMP: adr4458_data_file_s1.xlsx :: Fig5 (Fig. 5E ECAR & OCR) ===")
for r in range(1, 37):
    t = ws.cell(r, 3).value
    label = ws.cell(r, 2).value
    if label:
        print(f"\n--- R{r:02d} LABEL={label!r} ---")
    if not isinstance(t, (int, float)):
        continue
    line = f"R{r:02d} t={t:8.4f} | "
    for gname, c0 in (("Ctrl", 4), ("MP", 7), ("Succ", 10), ("SMP", 13)):
        a, b, c = ws.cell(r, c0).value, ws.cell(r, c0+1).value, ws.cell(r, c0+2).value
        if all(isinstance(x, (int, float)) for x in (a, b, c)):
            diff = c - 0.5 * (a + b)
            line += f"{gname}:({a:.5f},{b:.5f},{c:.5f}) d={diff:+.5f} | "
    f_val = ws.cell(r, 6).value
    m_val = ws.cell(r, 13).value
    if isinstance(f_val, (int, float)) and isinstance(m_val, (int, float)):
        line += f"M-F={m_val - f_val:+.5f}"
    print(line)
wb1.close()

p2 = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s2.xlsx"
wb2 = openpyxl.load_workbook(p2, data_only=False)
ws2 = wb2["FigS3"]
print("\n=== adr4458_data_file_s2.xlsx :: FigS3 (all rows with exact midpoint or nearby context) ===")
for r in range(1, ws2.max_row + 1):
    vals = [ws2.cell(r, c).value for c in range(1, 12)]
    # check if C:E or D:F is exact midpoint
    hit = ""
    for g, c0 in (("C:E", 2), ("D:F", 3)):
        a, b, c = vals[c0], vals[c0+1], vals[c0+2]
        if all(isinstance(x, (int, float)) for x in (a, b, c)) and not (a == b == c):
            s = sorted([a, b, c])
            err = abs(s[1] - 0.5*(s[0]+s[2]))
            if err < 0.001:
                hit += f" [MID {g} err={err:.6f}]"
    if hit or any(isinstance(v, str) and ("Fig" in v or "ECAR" in v or "OCR" in v or "Ctrl" in v or "MP" in v or "Succ" in v or "SMP" in v) for v in vals):
        print(f"R{r:03d}: {vals[:8]}{hit}")
wb2.close()

p3 = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.abq6024_data_files_s1_and_s2\scitranslmed.abq6024_data_file_s1.xlsx"
wb3 = openpyxl.load_workbook(p3, data_only=False)
ws3 = wb3["Fig. 6"]
print("\n=== abq6024_data_file_s1.xlsx :: Fig. 6 (midpoint check) ===")
for r in range(1, ws3.max_row + 1):
    vals = [ws3.cell(r, c).value for c in range(1, min(19, ws3.max_column + 1))]
    hit = ""
    for c0 in range(len(vals) - 2):
        a, b, c = vals[c0], vals[c0+1], vals[c0+2]
        if all(isinstance(x, (int, float)) for x in (a, b, c)) and not (a == b == c):
            s = sorted([a, b, c])
            err = abs(s[1] - 0.5*(s[0]+s[2]))
            if err < 0.001 and max(abs(x-round(x)) for x in s) > 1e-4:
                hit += f" [MID c{c0+1}:c{c0+3} vals={a,b,c} err={err:.6f}]"
    if hit:
        print(f"R{r:02d}:{hit}")
wb3.close()
