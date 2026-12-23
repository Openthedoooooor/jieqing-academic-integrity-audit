import openpyxl, zipfile, re

p = r"d:\coding\论文审查\data\bohuang_campus_downloads\38099490_10.1172_jci170753\JCI170753.sdval.xlsx"
wb_f = openpyxl.load_workbook(p, data_only=False)
print("Sheets:", wb_f.sheetnames)
for sn in ["Figure 5", "Supplementary Figure 5", "Figure 2"]:
    ws = wb_f[sn]
    print(f"\n=== SHEET: {sn} (rows={ws.max_row}, cols={ws.max_column}) ===")
    for r in range(1, min(11, ws.max_row + 1)):
        vals = [ws.cell(r, c).value for c in range(1, min(12, ws.max_column + 1))]
        if any(v is not None for v in vals):
            print(f"  R{r}: {vals}")

print("\n=== Check kb_walks exact raw values ===")
for sn, r, c in [("Figure 2", 17, 14), ("Supplementary Figure 3", 4, 7), ("Supplementary Figure 7", 28, 9)]:
    ws = wb_f[sn]
    print(f"  {sn} R{r}C{c}: {repr(ws.cell(r, c).value)} | row_hdr={ws.cell(r,1).value} | col_hdr={ws.cell(1,c).value}")

print("\n=== Check tail .4201984 in Supp Fig 7 ===")
ws7 = wb_f["Supplementary Figure 7"]
for r in range(1, ws7.max_row + 1):
    for c in range(1, ws7.max_column + 1):
        v = ws7.cell(r, c).value
        if isinstance(v, (int, float)) and "420198" in f"{v:.10f}":
            print(f"  R{r}C{c}: {repr(v)} row={ws7.cell(r,1).value}")

print("\n=== Raw XML formulas ===")
with zipfile.ZipFile(p) as zf:
    for nm in zf.namelist():
        if "worksheets/sheet" in nm and nm.endswith(".xml"):
            txt = zf.read(nm).decode("utf-8", "ignore")
            fs = re.findall(r'<f[^>]*>(.*?)</f>', txt, re.S)
            if fs:
                print(f"  {nm}: {len(fs)} formulas, sample={fs[:8]}")
