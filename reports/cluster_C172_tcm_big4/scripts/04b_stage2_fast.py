#!/usr/bin/env python3
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl
import xlrd

BASE = Path(".")

p1 = next(BASE.rglob("41467_2026_72044_MOESM4_ESM.xlsx"))
with zipfile.ZipFile(p1) as zf:
    core = zf.read("docProps/core.xml").decode("utf-8", "ignore")
    print("CORE:", re.sub(r"\s+", " ", core))
    print("COMMENTS:", [n for n in zf.namelist() if "comment" in n.lower()])
    print("F_COUNT:", sum(zf.read(n).count(b"<f") for n in zf.namelist() if n.startswith("xl/worksheets/sheet")))

wb = openpyxl.load_workbook(p1, data_only=True, read_only=True)
ws3 = wb["Figure 3"]
print("FIG3_BP_BY:")
for i, r in enumerate(ws3.iter_rows(min_row=1, max_row=10, min_col=68, max_col=78, values_only=True), 1):
    print(f"  R{i}:", list(r))
wb.close()

xp1 = next(BASE.rglob("PMC13314964.xml"))
t1 = re.sub(r"\s+", " ", "".join(ET.parse(xp1).getroot().itertext()))
for m in re.finditer(r"Fig\.?\s*3[a-z,–-]*\s*[^.]{0,120}(?:TNF|IgG|3j).{0,220}", t1):
    print("CAP_TNF:", m.group(0)[:320])
for m in re.finditer(r"Figure\s*3[^.]{0,80}(?:j|TNF).{0,220}", t1):
    print("FIG3_TXT:", m.group(0)[:320])

p2 = next(BASE.rglob("13020_2026_1350_MOESM5_ESM.xlsx"))
wb2 = openpyxl.load_workbook(p2, data_only=True, read_only=True)
print("PMC12958734 Table S7.:")
for i, r in enumerate(wb2["Table S7."].iter_rows(min_row=1, max_row=6, max_col=8, values_only=True), 1):
    print(f"  R{i}:", list(r))
wb2.close()

p3 = next(BASE.rglob("12943_2026_2661_MOESM2_ESM.xls"))
bk3 = xlrd.open_workbook(p3, on_demand=True)
for sn in ["S3-Results", "S5-Hypoxia", "S5-Oncogenic", "S5-Metabolism"]:
    sh = bk3.sheet_by_name(sn)
    print(f"PMC13339562 [{sn}] ({sh.nrows}x{sh.ncols}):", sh.row_values(0)[:6], "|", sh.row_values(1)[:6])
    bk3.unload_sheet(sn)

xp4 = next(BASE.rglob("PMC12866375.xml"))
t4 = re.sub(r"\s+", " ", "".join(ET.parse(xp4).getroot().itertext()))
for m in re.finditer(r".{0,140}\bL[- ]?02\b.{0,140}", t4, re.I):
    print("PMC12866375 L02:", m.group(0))
