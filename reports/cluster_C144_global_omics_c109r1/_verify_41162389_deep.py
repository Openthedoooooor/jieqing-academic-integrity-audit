import json
import openpyxl
import requests

# 1. Check PubMed metadata, author list & retraction status
r = requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=41162389&retmode=json", timeout=15)
if r.status_code == 200:
    doc = r.json().get("result", {}).get("41162389", {})
    print("TITLE:", doc.get("title"))
    print("JOURNAL:", doc.get("fulljournalname"), doc.get("pubdate"))
    print("PUBTYPE:", doc.get("pubtype"))
    authors = doc.get("authors", [])
    print(f"AUTHORS ({len(authors)}):", [a.get("name") for a in authors[-8:]])
    for i, a in enumerate(authors):
        if any(k in a.get("name", "").lower() for k in ("cheng", "du ")):
            print(f"  MATCHED AUTHOR pos={i+1}/{len(authors)}: {a}")

# 2. Check EuropePMC metadata (affiliations, errata)
ep = requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41162389&format=json&resultType=core", timeout=15).json()
res = ep.get("resultList", {}).get("result", [{}])[0]
print("EPMC_HAS_CORRECTION:", res.get("commentCorrectionList"))
for a in res.get("authorList", {}).get("author", []):
    fn = a.get("fullName", "")
    if any(k in fn.lower() for k in ("cheng", "du")):
        print("  EPMC AUTHOR:", fn, a.get("authorAffiliationDetailsList"))

# 3. Inspect Supplementary Data 32 & 33 & Fig6c raw formulas + values
wbp3 = "/home/auditor/audit_C144/c109_r1_nature_sd/C109_R1_ZJCH_ChengDu/41162389/41467_2025_64571_MOESM3_ESM.xlsx"
wb = openpyxl.load_workbook(wbp3, data_only=False, read_only=True)
for sn in ["Supplementary Data 32", "Supplementary Data 33"]:
    if sn in wb.sheetnames:
        ws = wb[sn]
        rows = list(ws.iter_rows(values_only=True))
        print(f"\n=== {sn} (rows={len(rows)}) ===")
        print("HDR:", rows[0][:25])
        matches = []
        for i, row in enumerate(rows[1:], start=2):
            if len(row) > 20 and row[18] is not None and row[18] == row[20]:
                matches.append((i, row[0], row[1], row[18], row[20]))
        print(f"c19 ({rows[0][18] if len(rows[0])>18 else '?'}) == c21 ({rows[0][20] if len(rows[0])>20 else '?'}): {len(matches)} rows")
        for m in matches[:10]:
            print(" ", m)
wb.close()
