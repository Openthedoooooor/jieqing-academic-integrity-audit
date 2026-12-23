#!/usr/bin/env python3
"""
Cluster C59 Step 4B (Part 5): Complete Attribution, Provenance & Final L1 vs L2 Confirmation
Checks:
1. Full author + affiliation + corresp + grant XML for: 34225711, 39737995, 37081014, 39068220, 39266583, 41286451, 39528818, 41484054, 37704614.
2. PMID 39266583: Check ALL sheets of 41467_2024_52418_MOESM4_ESM.xlsx (especially Fig. 6c vs 6d, Fig. 2d vs Supp Fig. 6a, and docProps) + check Nature/PMC caption for Fig 6c & 6d!
3. PMID 41286451: Check Nature HTML / PubMed abstract / MOESM5 all sheets to verify whether Fig4i and Fig4j are Sx vesicle vs PM vesicle from one shared table!
4. Check if ANY of our confirmed L1 papers have existing retractions/errata/PubPeer clues in RW DB or PubMed!
"""
import json
import re
import sqlite3
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S1 = json.loads((BASE / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((BASE / "step3_c59_sweep_results.json").read_text(encoding="utf-8"))
META = {str(p["pmid"]): p for plist in S1["hub_papers"].values() for p in plist}
BY_PMID = defaultdict(list)
for r in S3["records"]:
    BY_PMID[str(r["pmid"])].append(r)

TARGET_PMIDS = ["34225711", "39737995", "37081014", "39068220", "39266583", "41286451", "39528818", "41484054", "37704614"]

print("=== 1. FULL AUTHOR & AFFILIATION METADATA FROM STEP 1 & PMC XML ===")
for pmid in TARGET_PMIDS:
    m = META.get(pmid, {})
    print(f"\n--- PMID={pmid} | {m.get('year')} {m.get('journal_iso')} | DOI={m.get('doi')} | PMCID={m.get('pmcid')} ---")
    print(f"  Title: {m.get('title')}")
    print(f"  Hub/Sublab: {m.get('sublab')} | Errata={m.get('errata_pmids')} | Grants={m.get('grants')}")
    auths = m.get("authors", [])
    print(f"  Total authors: {len(auths)}")
    for idx, a in enumerate(auths, 1):
        if idx <= 3 or idx >= len(auths) - 2 or any(k in a.get("full_name", "") for k in ("Cong Ma", "Kang Ning", "Xin Liu", "Zheng Liu", "Huisheng Liu", "Qing K Wang", "Zhiqiang Luo", "Luoying Zhang", "Yuan-Di Zhao", "Jin-Xuan Fan", "Lu Gan")):
            aff_str = " ; ".join(a.get("affs", []))[:180]
            print(f"    #{idx:02d} {a.get('full_name'):22s} | {aff_str}")
    for rec in BY_PMID[pmid]:
        if rec.get("docprops"):
            print(f"  File={rec['file']} docProps={rec['docprops']}")

print("\n=== 2. DEEP CHECK OF PMID 39266583 (Zhiqiang Luo, Nat Commun 2024): Fig 6c vs 6d & Fig 2d vs S6a ===")
fp392 = Path(BY_PMID["39266583"][0]["path"])
wb = openpyxl.load_workbook(fp392, data_only=True, read_only=True)
for sh in ["Fig. 6a", "Fig. 6b", "Fig. 6c", "Fig. 6d", "Fig. 6e", "Fig. 6f", "Fig. 2d", "Supplementary Fig. 6a"]:
    if sh in wb.sheetnames:
        ws = wb[sh]
        rows = list(ws.iter_rows(min_row=1, max_row=10, min_col=1, max_col=10, values_only=True))
        print(f"  Sheet {sh!r}:")
        for ri, row in enumerate(rows, 1):
            non_empty = [(openpyxl.utils.get_column_letter(ci), v) for ci, v in enumerate(row, 1) if v is not None]
            if non_empty:
                print(f"    R{ri:02d}: " + " | ".join(f"{k}={v}" for k, v in non_empty[:8]))
wb.close()

# Fetch PMC XML or Nature caption for 39266583 and 41286451
print("\n=== 3. FETCH FIGURE CAPTIONS & CORRESP FOR 39266583, 39737995, 39068220, 34225711, 41286451 ===")
def fetch_url(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 PaperAudit/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="ignore")

for pmid, doi in [
    ("39266583", "10.1038/s41467-024-52418-y"),
    ("39737995", "10.1038/s41467-024-55099-9"),
    ("39068220", "10.1038/s41467-024-50611-7"),
    ("41286451", "10.1038/s41593-025-02140-9"),
    ("37081014", "10.1038/s41467-023-37809-x"),
]:
    try:
        html = fetch_url(f"https://www.nature.com/articles/{doi.split('/')[-1]}")
        # Extract corresponding authors
        corr = re.findall(r'id="corresp-c\d+"[^>]*>.*?</li>', html, re.S)
        corr_clean = [re.sub(r"<[^>]+>", " ", c).strip() for c in corr]
        print(f"\n  Nature HTML PMID={pmid} ({doi}):")
        print(f"    Corresponding authors: {corr_clean[:5]}")
        if pmid == "39266583":
            m6 = re.search(r"Fig\.\s*6[^<]{0,2000}", re.sub(r"<[^>]+>", " ", html))
            if m6:
                print("    Fig 6 caption:", re.sub(r"\s+", " ", m6.group(0))[:550])
            # Also check if article has any correction notice
            if "Author Correction" in html or "Retraction Note" in html or "Editor's Note" in html:
                print("    NOTICE FOUND IN NATURE HTML!")
        if pmid == "41286451":
            m4 = re.search(r"Fig\.\s*4[^<]{0,2500}", re.sub(r"<[^>]+>", " ", html))
            if m4:
                print("    Fig 4 caption:", re.sub(r"\s+", " ", m4.group(0))[:650])
        if pmid in ("37081014", "39068220", "39737995"):
            if "Author Correction" in html or "Retraction Note" in html or "Editor's Note" in html:
                print("    NOTICE FOUND IN NATURE HTML!")
            else:
                print("    Status: UNRETRACTED (no correction/retraction banner on Nature page)")
    except Exception as e:
        print(f"  Nature HTML err for {pmid}: {e}")

# Check 41286451 MOESM5 all sheets
fp412 = [Path(r["path"]) for r in BY_PMID["41286451"] if "MOESM5" in r["file"]][0]
wb = openpyxl.load_workbook(fp412, data_only=True)
print(f"\n=== 4. PMID 41286451 MOESM5 ALL SHEETS: {wb.sheetnames} ===")
for sh in wb.sheetnames:
    ws = wb[sh]
    print(f"  {sh:15s}: {ws.max_row}x{ws.max_column} | R1={[ws.cell(1,c).value for c in range(1,6) if ws.cell(1,c).value is not None]}")
wb.close()
