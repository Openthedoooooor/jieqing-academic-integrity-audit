import json, xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

WORK = Path.home() / "audit_C162_specialty_quartet"
m = json.loads((WORK / "manifest_c162.json").read_text(encoding="utf-8"))
pm = {p["pmcid"]: p for h in m["hubs"] for p in h["papers"]}

print("=== PMC12808304 FULL FIGURE 3 SHEET ===")
p = pm["PMC12808304"]
fp = [Path(f) for f in p["downloaded_files"] if "MOESM7" in f][0]
wb = openpyxl.load_workbook(str(fp), data_only=True, read_only=True)
ws = wb["Figure 3"]
for r_i, row in enumerate(ws.iter_rows(min_row=1, max_row=45, max_col=12, values_only=True), 1):
    if any(v is not None for v in row):
        print(f"R{r_i:02d}:", ["" if v is None else str(v)[:18] for v in row])
wb.close()

print("\n=== PMC12808304 FIGURE 3 CAPTION ===")
root = ET.fromstring(Path(p["xml_path"]).read_text(encoding="utf-8", errors="replace"))
for fig in root.findall(".//fig"):
    lbl = "".join((fig.find("label") if fig.find("label") is not None else ET.Element("x")).itertext()).strip()
    if "3" in lbl:
        cap = " ".join("".join((fig.find("caption") if fig.find("caption") is not None else ET.Element("x")).itertext()).split())
        print(lbl, ":", cap[:1000])

print("\n=== PMC10938697 MOESM5 vs MOESM12 CHECK ===")
p109 = pm["PMC10938697"]
print("Files:", [Path(f).name for f in p109["downloaded_files"]])
for fn in ["12916_2024_3334_MOESM5_ESM.xlsx", "12916_2024_3334_MOESM12_ESM.xlsx"]:
    fp2 = [Path(f) for f in p109["downloaded_files"] if Path(f).name == fn]
    if fp2:
        wb2 = openpyxl.load_workbook(str(fp2[0]), data_only=True, read_only=True)
        print(fn, "sheets:", wb2.sheetnames[:8])
        wb2.close()

print("\n=== PMC13376765 Fig 1L-1O FULL ===")
p133 = pm["PMC13376765"]
fp3 = [Path(f) for f in p133["downloaded_files"] if "MOESM3" in f][0]
wb3 = openpyxl.load_workbook(str(fp3), data_only=True, read_only=True)
ws3 = wb3["Fig 1L-1O"]
for r_i, row in enumerate(ws3.iter_rows(min_row=1, max_row=28, max_col=10, values_only=True), 1):
    if any(v is not None for v in row):
        print(f"R{r_i:02d}:", ["" if v is None else str(v)[:18] for v in row])
wb3.close()
