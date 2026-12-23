#!/usr/bin/env python3
import json, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
# 1) PMC13193390 check
f = list((BASE / "xlsx_part2").rglob("pbio.3003797.s012.xlsx"))[0]
wb = openpyxl.load_workbook(f, data_only=True, read_only=True)
ws = wb["Fig 1"]
print("=== PMC13193390 Fig 1 ===")
for r_i, row in enumerate(ws.iter_rows(values_only=True), 1):
    if r_i <= 14:
        g = lambda i: row[i] if i < len(row) else None
        print(f"R{r_i:02d}: C10={g(9)} C11={g(10)} | C13={g(12)} C14={g(13)} | C25={g(24)} C26={g(25)} | C28={g(27)} C29={g(28)}")
wb.close()
url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC13193390&retmode=xml"
xml = urllib.request.urlopen(url, timeout=25).read().decode("utf-8", "replace")
root = ET.fromstring(xml)
print("TITLE:", " ".join("".join(root.find(".//article-title").itertext()).split()))
print("DOI:", root.findtext(".//article-meta/article-id[@pub-id-type='doi']"))
print("PMID:", root.findtext(".//article-meta/article-id[@pub-id-type='pmid']"))
print("CORRESP:", [" ".join("".join(c.itertext()).split()) for c in root.findall(".//corresp")])
for fig in root.findall(".//fig"):
    lbl = "".join(fig.find("label").itertext()) if fig.find("label") is not None else ""
    if "1" in lbl and len(lbl) < 10:
        print("CAP", lbl, ":", " ".join("".join(fig.find("caption").itertext()).split())[:1200])

# 2) Exact manifest & directory denominators
print("\n=== EXACT DENOMINATORS ===")
p1_all = json.loads((BASE / "metadata" / "part1_c41_papers.json").read_text())
p1_man = json.loads((BASE / "metadata" / "part1_harvest_manifest.json").read_text())
p2_man = json.loads((BASE / "metadata" / "part2_harvest_manifest.json").read_text())
print("part1_c41_papers type:", type(p1_all).__name__, list(p1_all.keys()) if isinstance(p1_all, dict) else len(p1_all))
print("part1_harvest_manifest type:", type(p1_man).__name__, list(p1_man.keys()) if isinstance(p1_man, dict) else len(p1_man))
print("part2_harvest_manifest type:", type(p2_man).__name__, list(p2_man.keys()) if isinstance(p2_man, dict) else len(p2_man))
# Count actual dirs & xlsx files on disk!
for lab_dir in sorted((BASE / "xlsx_part1").iterdir()):
    if lab_dir.is_dir():
        pdirs = [d for d in lab_dir.iterdir() if d.is_dir()]
        xlsxs = [x for d in pdirs for x in d.rglob("*") if x.is_file() and x.suffix.lower() in (".xlsx", ".xls")]
        print(f"  xlsx_part1/{lab_dir.name}: {len(pdirs)} papers, {len(xlsxs)} workbooks")
for j_dir in sorted((BASE / "xlsx_part2").iterdir()):
    if j_dir.is_dir():
        pdirs = [d for d in j_dir.iterdir() if d.is_dir()]
        xlsxs = [x for d in pdirs for x in d.rglob("*") if x.is_file() and x.suffix.lower() in (".xlsx", ".xls")]
        print(f"  xlsx_part2/{j_dir.name}: {len(pdirs)} papers, {len(xlsxs)} workbooks")
for lab_dir in sorted((BASE / "pmc_xml_part1").iterdir()):
    if lab_dir.is_dir():
        xmls = list(lab_dir.glob("*.xml"))
        print(f"  pmc_xml_part1/{lab_dir.name}: {len(xmls)} XMLs")
need_pdf = (BASE / "results" / "need_institutional_pdf.csv").read_text(encoding="utf-8").splitlines()
print(f"  need_institutional_pdf.csv: {len(need_pdf)-1} rows (header: {need_pdf[0]})")
