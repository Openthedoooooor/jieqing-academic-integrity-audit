# -*- coding: utf-8 -*-
import zipfile, re, os
import xml.etree.ElementTree as ET
import openpyxl

p1 = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s1.xlsx"
with zipfile.ZipFile(p1, "r") as zf:
    wb = zf.read("xl/workbook.xml").decode("utf-8")
    root = ET.fromstring(wb)
    print("=== WORKBOOK SHEETS ===")
    for sh in root.iter():
        if sh.tag.endswith("}sheet"):
            print(" ", sh.attrib)
    for i in range(1, 13):
        sn = f"xl/worksheets/sheet{i}.xml"
        if sn in zf.namelist():
            txt = zf.read(sn).decode("utf-8", errors="ignore")
            fc = len(re.findall(r"<f[\s>/]", txt))
            has_27 = "27.4801" in txt
            has_37 = "37.4801" in txt
            print(f"  {sn}: bytes={len(txt)} formulas={fc} has_27.4801={has_27} has_37.4801={has_37}")
            if has_27:
                for m in re.finditer(r'<c r="([DEFGHIJKLMNO](?:3|4|5|6|7|10|13|17|20|31|32|33|34))"[^>]*>(.*?)</c>', txt):
                    print(f"    RAW {m.group(1)}: {m.group(2)}")

# Also check Fig5A PCA data & FigS7A PCA data for ANY duplicate rows
print("\n=== DUPLICATE ROW CHECK: Fig5A PCA data (s1) ===")
wb1 = openpyxl.load_workbook(p1, data_only=True)
ws5a = wb1["Fig5A PCA data"]
seen = {}
dups = 0
for r in range(2, ws5a.max_row + 1):
    vals = [ws5a.cell(r, c).value for c in range(3, ws5a.max_column + 1)]
    if all(isinstance(v, (int, float)) for v in vals[:4]):
        key = tuple(round(v, 4) for v in vals[:6])
        if key in seen:
            dups += 1
            print(f"  DUP R{seen[key]} ({ws5a.cell(seen[key],2).value!r}) == R{r} ({ws5a.cell(r,2).value!r}) | {vals[:4]}")
        else:
            seen[key] = r
print(f"  Total duplicate rows in Fig5A PCA data: {dups}")
wb1.close()

# Check exact count of midpoint hits in Fig5E
wb1 = openpyxl.load_workbook(p1, data_only=True)
ws5 = wb1["Fig5"]
stats = {"Ctrl": [0, 0], "MP": [0, 0], "Succ": [0, 0], "SMP": [0, 0]} # [exact, total]
for r in list(range(3, 18)) + list(range(20, 35)):
    for gname, c0 in (("Ctrl", 4), ("MP", 7), ("Succ", 10), ("SMP", 13)):
        a, b, c = ws5.cell(r, c0).value, ws5.cell(r, c0+1).value, ws5.cell(r, c0+2).value
        if all(isinstance(x, (int, float)) for x in (a, b, c)):
            stats[gname][1] += 1
            d = c - 0.5 * (a + b)
            if abs(d) < 0.0001:
                stats[gname][0] += 1
print("\n=== Fig. 5E EXACT MIDPOINT SUMMARY (rep3 == (rep1+rep2)/2 within ±0.0001) ===")
for g, (ex, tot) in stats.items():
    print(f"  {g:4s}: {ex}/{tot}")
print(f"  TOTAL: {sum(v[0] for v in stats.values())}/{sum(v[1] for v in stats.values())}")
wb1.close()
