import re
from pathlib import Path
import numpy as np, openpyxl, xlrd, requests, fitz

BASE = Path.home() / "audit_C153_materials_chem_w2"
DATA = BASE / "data"
EV = BASE / "evidence"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0"}

# 1) 10.1038/s41557-026-02283-7 (Nature Chemistry, USTC Shu-Hong Yu) — FigS25
print("=== 1) 10.1038/s41557-026-02283-7 FigS25 ===")
p = DATA / "10.1038_s41557-026-02283-7/41557_2026_2283_MOESM2_ESM.xlsx"
wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
ws = wb["FigS25"]
r1 = list(ws.iter_rows(min_row=1, max_row=2, values_only=True))
for ci in range(len(r1[0])):
    h1 = str(r1[0][ci] or "").strip()
    h2 = str(r1[1][ci] or "").strip() if len(r1) > 1 and ci < len(r1[1]) else ""
    if h1 or h2:
        if any(k in (h1+h2).lower() for k in ["2 nm", "5 nm", "10 nm", "tht", "0.3", "0.4", "1.2", "1.4"]):
            print(f"  C{ci+1:02d}: {h1[:50]} | {h2[:25]}")
# Sample actual values in C15, C69, C17, C70, C24, C79
print("  Row 5..7 sample compare (C15,C69 | C17,C70 | C24,C79):")
for ri, row in enumerate(ws.iter_rows(min_row=5, max_row=8, values_only=True), 5):
    print(f"    r{ri}: {row[14]} vs {row[68]} | {row[16]} vs {row[69]} | {row[23]} vs {row[78]}")
# Check block headers around C1-C30 vs C55-C85!
print("  Row 1 non-empty across sheet:")
for ci, v in enumerate(r1[0]):
    if v is not None and str(v).strip():
        if ci < 3 or ci in (14, 15, 25, 26, 27, 40, 41, 42, 54, 55, 67, 68, 69, 75, 76, 77, 78):
            print(f"    C{ci+1}: {str(v)[:60]}")
wb.close()

# Fetch Crossref for 2283-7
cr = requests.get("https://api.crossref.org/works/10.1038/s41557-026-02283-7", headers=HEADERS, timeout=20).json()["message"]
print("  Published:", cr.get("published-online", cr.get("issued")))
print("  Updated-by:", cr.get("updated-by"))
auths = cr.get("author", [])
print("  First 3:", [f"{a.get('given','')} {a.get('family','')}" for a in auths[:3]])
print("  Last 3:", [f"{a.get('given','')} {a.get('family','')}" for a in auths[-3:]])

# Check SI PDF for Fig S25
si_p = DATA / "10.1038_s41557-026-02283-7/MOESM1_ESM.pdf"
if si_p.exists():
    doc = fitz.open(str(si_p))
    print(f"  SI PDF pages: {len(doc)}")
    for i in range(len(doc)):
        t = doc[i].get_text()
        if re.search(r"(Supplementary\s+Fig(ure|\.)?\s*25\b|Fig\.\s*S25\b)", t, re.I):
            print(f"  Found Fig S25 on SI p.{i+1}")
            doc[i].get_pixmap(dpi=180).save(str(EV / f"evidence_2283_FigS25_p{i+1}.jpg"), jpg_quality=85)
            break
    doc.close()

# 2) 10.1038/s41929-026-01624-6 (Nature Catalysis) — Supplementary_Fig7
print("\n=== 2) 10.1038/s41929-026-01624-6 Supplementary_Fig7 ===")
p2 = DATA / "10.1038_s41929-026-01624-6/41929_2026_1624_MOESM4_ESM.xls"
wb2 = xlrd.open_workbook(str(p2))
ws2 = wb2.sheet_by_name("Supplementary_Fig7")
for r in range(min(8, ws2.nrows)):
    vals = [str(ws2.cell_value(r,c))[:16] for c in range(min(10, ws2.ncols))]
    print(f"  r{r+1:02d}: " + " | ".join(vals))
cr2 = requests.get("https://api.crossref.org/works/10.1038/s41929-026-01624-6", headers=HEADERS, timeout=20).json()["message"]
print("  Published:", cr2.get("published-online", cr2.get("issued")))
print("  Updated-by:", cr2.get("updated-by"))
auths2 = cr2.get("author", [])
print("  Last 3:", [f"{a.get('given','')} {a.get('family','')}" for a in auths2[-3:]])
# Find SI PDF URL
html2 = requests.get("https://www.nature.com/articles/s41929-026-01624-6", headers=HEADERS, timeout=20).text
si_links2 = [lk.replace("&amp;", "&") for lk in re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+MOESM1_ESM\.pdf', html2)]
if si_links2:
    si_p2 = DATA / "10.1038_s41929-026-01624-6/MOESM1_ESM.pdf"
    if not si_p2.exists():
        si_p2.write_bytes(requests.get(si_links2[0], headers=HEADERS, timeout=45).content)
    doc = fitz.open(str(si_p2))
    for i in range(len(doc)):
        t = doc[i].get_text()
        if re.search(r"(Supplementary\s+Fig(ure|\.)?\s*7\b|Fig\.\s*S7\b)", t, re.I):
            print(f"  Found Fig S7 on SI p.{i+1}")
            doc[i].get_pixmap(dpi=180).save(str(EV / f"evidence_1624_FigS7_p{i+1}.jpg"), jpg_quality=85)
            break
    doc.close()
