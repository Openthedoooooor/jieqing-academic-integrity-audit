#!/usr/bin/env python3
"""2-second exact verification of Lab 1 PMID 41083534 (authors, docProps, Figure 7F full raw floats & formulas)."""
import json, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
m = next(p for p in S1["lab_papers"]["Lab1_QiubaiLi_AnbinHuang"] if p["pmid"] == "41083534")
print("PMID 41083534:", m["year"], m["journal_iso"], m["doi"], "|", m["title"])
for i, a in enumerate(m["authors"], 1):
    if i <= 3 or i >= len(m["authors"]) - 3 or "qiubai" in a["full_name"].lower():
        print(f"  Author #{i}/{len(m['authors'])}: {a['full_name']} | {a['affs'][:2]}")

fp = next((XLSX_ROOT / "Lab1_QiubaiLi_AnbinHuang").glob("41083534*/41467_2025_64149_MOESM4_ESM.xlsx"))
with zipfile.ZipFile(fp, "r") as zf:
    if "docProps/core.xml" in zf.namelist():
        dp = {el.tag.split("}")[-1]: el.text for el in ET.fromstring(zf.read("docProps/core.xml")).iter() if el.text}
        print("docProps:", dp)
wb = openpyxl.load_workbook(fp, data_only=False, read_only=True)
ws = wb["Figure 7F"]
print("Figure 7F FULL RAW VALUES (K..S = P-pep mice 1..9):")
for ri, row in enumerate(ws.iter_rows(min_row=4, max_row=12, min_col=1, max_col=19, values_only=True), 4):
    print(f"  R{ri:2d} day={row[0]} | N(M4)={row[13]} O(M5)={row[14]} P(M6)={row[15]} Q(M7)={row[16]} R(M8)={row[17]} S(M9)={row[18]}")
wb.close()
