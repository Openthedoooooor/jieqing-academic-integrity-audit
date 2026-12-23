#!/usr/bin/env python3
"""
Cluster C73 Step 4e: Final surgical check on every remaining detail:
  1. 31974378: inspect sup fig11a (16+16), scan all 108 sheets, read Fig 4l/4o/S11a captions
  2. 34081703: scan ALL 7 sheets of pgen.1009607.s010.xlsx, read Fig 2D text (n=5, ROI=262)
  3. 32312989: scan ALL 16 sheets for within-group clones, read Fig 6d/6e/7 text
  4. 36806755: full duplicate-row analysis of 606 MARCH trial rows + check ordering & reported N
  5. 37485370: quantify mmc5.xlsx Dataset S3 P:R vs Q:S column-shift bug + date-mangled genes
  6. 41760645: read full Fig 3 & Supp Fig 3 context in PMC13171891.xml
  7. Fetch exact titles/abstracts of all 10 PubMed Erratum notices across the 3 hubs.
"""
import datetime
import json
import math
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C73_hust_qkwang_chem_gzlab_taoxu")
S1 = json.loads((OUT_DIR / "step1_c73_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c73_harvest_manifest.json").read_text(encoding="utf-8"))
XML_DIR = OUT_DIR / "pmc_xml_cache"
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}


def get_files(pmid):
    return [Path(x) for x in S2["final_disk_by_pmid"].get(pmid, {}).get("files", [])]


def get_clean_xml(pmid):
    pmcid = PMAP.get(pmid, {}).get("pmcid", "")
    xp = XML_DIR / f"{pmcid}.xml"
    if not xp.exists():
        return ""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore")))


print("==================== 1. 31974378 (sup fig11a + legends) ====================")
f319 = get_files("31974378")[0]
wb = openpyxl.load_workbook(f319, data_only=True, read_only=True)
ws = wb["sup fig11a"]
print("sup fig11a ALL rows:")
for ri, r in enumerate(ws.iter_rows(values_only=True), 1):
    if any(v is not None for v in r):
        print(f"  R{ri:2d}: {list(r[:8])}")
# Also inspect ALL 108 sheets for exact row constant-offsets (>=5 cols, delta != 0) or >=8-val exact non-zero col dup
print("Scanning all 108 sheets of 31974378 for other row shifts or col clones:")
for sn in wb.sheetnames:
    m = [list(r[:20]) for r in wb[sn].iter_rows(values_only=True)]
    # row shifts
    rvecs = []
    for ri, r in enumerate(m, 1):
        nums = [float(x) for x in r if isinstance(x, (int, float)) and not isinstance(x, bool)]
        if len(nums) >= 5 and len(set(nums)) >= 4:
            rvecs.append((ri, nums))
    for i in range(len(rvecs)):
        for j in range(i + 1, len(rvecs)):
            if len(rvecs[i][1]) == len(rvecs[j][1]):
                ds = [round(b - a, 4) for a, b in zip(rvecs[i][1], rvecs[j][1])]
                if len(set(ds)) == 1 and abs(ds[0]) > 1e-6:
                    print(f"  [ROW-SHIFT] {sn} R{rvecs[i][0]} vs R{rvecs[j][0]}: delta={ds[0]} (n={len(ds)})")
wb.close()
t319 = get_clean_xml("31974378")
for kw in ("Fig. 4", "4l", "4o", "Supplementary Fig. 11"):
    for m in re.finditer(re.escape(kw), t319):
        print(f"  XML[{kw}]: {t319[max(0,m.start()-60):m.end()+260]}")
        break

print("\n==================== 2. 34081703 (all 7 sheets + Fig 2D text) ====================")
f340 = get_files("34081703")[0]
wb = openpyxl.load_workbook(f340, data_only=True, read_only=True)
for sn in wb.sheetnames:
    m = [list(r[:25]) for r in wb[sn].iter_rows(values_only=True)]
    # check 8-value sliding window duplicates inside each sheet
    seen = {}
    hits = 0
    for ci in range(min(25, max((len(r) for r in m), default=0))):
        col = [(ri + 1, m[ri][ci]) for ri in range(len(m)) if ci < len(m[ri]) and isinstance(m[ri][ci], (int, float)) and not isinstance(m[ri][ci], bool)]
        for k in range(0, len(col) - 7):
            seg = tuple(round(float(x[1]), 4) for x in col[k : k + 8])
            if len(set(seg)) >= 5:
                if seg in seen and (seen[seg][0] != ci or abs(seen[seg][1] - col[k][0]) >= 8):
                    hits += 1
                    if hits <= 5:
                        print(f"  [8-WIN DUP] {sn} C{seen[seg][0]+1}R{seen[seg][1]} == C{ci+1}R{col[k][0]}: {seg[:5]}")
                else:
                    seen[seg] = (ci, col[k][0])
    print(f"  Sheet '{sn}': total 8-win dup hits = {hits}")
wb.close()
t340 = get_clean_xml("34081703")
for m in re.finditer(r"Fig 2D|262|snx-3\(tm1595\)", t340):
    print(f"  XML340: {t340[max(0,m.start()-80):m.end()+200]}")
    if m.start() > 15000:
        break

print("\n==================== 3. 32312989 (all 16 sheets + Fig 6D/E text) ====================")
f323 = get_files("32312989")[0]
wb = openpyxl.load_workbook(f323, data_only=True, read_only=True)
ws7 = wb["Figure 7"]
rows7 = [list(r) for r in ws7.iter_rows(values_only=True)]
print("Figure 7 R44..R48 cols 21..32:")
for ri in (43, 44, 45, 46, 47, 49, 50, 51, 52, 53):
    print(f"  R{ri+1}: {rows7[ri][21:33]}")
# Check exact column clones across all other sheets of 32312989
for sn in wb.sheetnames:
    if sn == "Figure 7":
        continue
    m = [list(r[:30]) for r in wb[sn].iter_rows(values_only=True)]
    col_sigs = defaultdict(list)
    for ci in range(min(30, max((len(r) for r in m), default=0))):
        vals = [round(float(r[ci]), 5) for r in m if ci < len(r) and isinstance(r[ci], (int, float)) and not isinstance(r[ci], bool)]
        if len(vals) >= 6 and len(set(vals)) >= 5 and any(abs(x - round(x)) > 1e-4 for x in vals):
            col_sigs[tuple(vals)].append(ci + 1)
    for tup, cols in col_sigs.items():
        if len(cols) >= 2:
            print(f"  [OTHER SHEET COL CLONE] {sn} cols={cols} len={len(tup)} vals={tup[:5]}")
wb.close()
t323 = get_clean_xml("32312989")
for m in re.finditer(r"rs3127214|rs1738074", t323):
    print(f"  XML323: {t323[max(0,m.start()-80):m.end()+240]}")

print("\n==================== 4. 36806755 (MARCH trial 606 rows analysis) ====================")
f368 = get_files("36806755")[0]
wb = openpyxl.load_workbook(f368, data_only=True, read_only=True)
rows368 = [list(r[:13]) for r in wb["Sheet1"].iter_rows(values_only=True)]
wb.close()
full_map = defaultdict(list)
for ri, r in enumerate(rows368[2:], 3):
    full_map[tuple(r)].append(ri)
dups_all = [(ris, tup) for tup, ris in full_map.items() if len(ris) >= 2]
adj_dups = [(ris, tup) for ris, tup in dups_all if any(b - a == 1 for a, b in zip(ris, ris[1:]))]
print(f"  Total data rows: {len(rows368)-2} | Unique rows: {len(full_map)} | Duplicate groups: {len(dups_all)} (adjacent={len(adj_dups)})")
for ris, tup in sorted(adj_dups):
    print(f"    ADJ Rows {ris}: {tup}")
print("  Inspect rows 100..107 and 510..517:")
for ri in list(range(100, 108)) + list(range(510, 518)):
    print(f"    R{ri:3d}: {rows368[ri-1]}")
t368 = get_clean_xml("36806755")
for m in re.finditer(r"MARCH|606|605|604|602|59\d|participants|patients were included", t368):
    print(f"  XML368: {t368[max(0,m.start()-60):m.end()+140]}")
    if m.start() > 25000:
        break

print("\n==================== 5. 37485370 (mmc5 Dataset S3 P:R bug & date-mangled genes) ====================")
f374_5 = [f for f in get_files("37485370") if f.name == "mmc5.xlsx"][0]
wb_f = openpyxl.load_workbook(f374_5, data_only=False, read_only=True)
wb_v = openpyxl.load_workbook(f374_5, data_only=True, read_only=True)
ws_f, ws_v = wb_f["Dataset S3"], wb_v["Dataset S3"]
tot_rows, pr_bug_rows, tag_flips, thresh_05_rows, date_genes = 0, 0, 0, 0, []
for ri, (rf, rv) in enumerate(zip(ws_f.iter_rows(values_only=True), ws_v.iter_rows(values_only=True)), 1):
    if ri == 1:
        continue
    tot_rows += 1
    gs = rv[1]
    if isinstance(gs, (datetime.datetime, datetime.date)):
        date_genes.append((ri, str(gs)[:10], str(rv[19])[:55]))
    fe = str(rf[4] or "")
    fc = str(rf[2] or "")
    if "LOG(0.5,2)" in fc:
        thresh_05_rows += 1
    if re.search(r"AVERAGE\(P\d+:R\d+\)", fe, re.I):
        pr_bug_rows += 1
        # Compute true HBSS+OA_vs_Control using Q:S (indices 16,17,18) vs K:M (10,11,12)
        try:
            ctrl = sum(float(rv[k]) for k in (10, 11, 12)) / 3.0
            oa = sum(float(rv[k]) for k in (13, 14, 15)) / 3.0
            hbss = sum(float(rv[k]) for k in (16, 17, 18)) / 3.0
            if ctrl > 0 and oa > 0 and hbss > 0:
                d_val = math.log2(oa / ctrl)
                e_true = math.log2(hbss / ctrl)
                old_tag = str(rv[2] or "").strip().lower()
                new_tag = "y" if (d_val > math.log2(1.5) or e_true > math.log2(1.5)) else "n"
                if old_tag in ("y", "n") and old_tag != new_tag:
                    tag_flips += 1
        except Exception:
            pass
wb_f.close()
wb_v.close()
print(f"  mmc5 Dataset S3: total_proteins={tot_rows}, P:R_bug_formula_rows={pr_bug_rows}, tag_y_n_flips_if_corrected={tag_flips}, LOG(0.5,2)_typo_rows={thresh_05_rows}")
print(f"  Excel date-mangled gene symbols ({len(date_genes)}): {date_genes[:10]}")

print("\n==================== 6. 41760645 (Fig 3 vs Supp Fig 3 text) ====================")
t417 = get_clean_xml("41760645")
for m in re.finditer(r"Supplementary Fig\.\s*3", t417):
    print(f"  XML417[S3]: {t417[max(0,m.start()-180):m.end()+220]}")

print("\n==================== 7. HISTORICAL ERRATA NOTICES (10 Erratum PMIDs) ====================")
err_pmids = []
for hk, hs in S1["hub_summary"].items():
    for ep in hs["errata_papers"]:
        for epm in ep["errata_in"]:
            if epm:
                err_pmids.append((hk, ep["pmid"], ep["year"], ep["journal"], ep["sublab"], epm))
ids_only = sorted(set(x[5] for x in err_pmids))
url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
data = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids_only), "retmode": "xml"}).encode("utf-8")
with urllib.request.urlopen(urllib.request.Request(url, data=data, headers={"User-Agent": "C73/1.0"}), timeout=30) as r:
    root = ET.fromstring(r.read())
err_info = {}
for art in root.findall(".//PubmedArticle"):
    pm = art.findtext(".//MedlineCitation/PMID")
    ti = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
    ab = " ".join("".join(a.itertext()).strip() for a in art.findall(".//Abstract/AbstractText"))
    yr = art.findtext(".//Journal/JournalIssue/PubDate/Year") or ""
    err_info[pm] = (yr, ti, ab[:240])
for hk, orig_pm, yr, j, sub, epm in err_pmids:
    ey, eti, eab = err_info.get(epm, ("", "", ""))
    print(f"  [{hk[:12]}] Orig={orig_pm} ({yr} {j}, {sub}) -> Erratum={epm} ({ey}): {eti[:100]} | {eab[:140]}")
