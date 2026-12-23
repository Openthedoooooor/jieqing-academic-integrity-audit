#!/usr/bin/env python3
"""
Cluster C158 Supplement Harvester:
1. Tops up C158_B3_CSUBasic_Ring3 from 13 -> 20 distinct primary-last PIs (2022-2026 OA, EXCL. Xiangya!).
2. Specifically searches Zhiming Lu* (SDFMU) & Qingxun Hu* (SHU) for ANY Springer/Nature/PMC Excel-bearing papers
   (not capped by the first 30 general OA papers).
3. Merges seamlessly into ~/audit_C158/meta/manifest.json.
"""
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path.home() / "audit_C158/scripts"))
import importlib
h = importlib.import_module("01_harvest_c158")

MANIFEST_PATH = h.META_DIR / "manifest.json"
manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

# 1. Check Zhiming Lu* specifically for Nature/Springer/PLOS/eLife/BMC Excel-bearing papers
lu_existing = {p["pmid"] for p in manifest.get("C158_A1_SDFMU_ZhimingLu", [])}
lu_q = (
    '("Lu Zhiming"[Author] OR "Zhiming Lu"[Author]) '
    'AND ("Shandong"[Affiliation] OR "SDFMU"[Affiliation] OR "Provincial Hospital"[Affiliation]) '
    'AND ("Nature communications"[Journal] OR "Communications biology"[Journal] '
    'OR "Scientific reports"[Journal] OR "Cell death & disease"[Journal] '
    'OR "Cell reports"[Journal] OR "PLoS biology"[Journal] OR "eLife"[Journal] '
    'OR "Science advances"[Journal] OR "Signal transduction and targeted therapy"[Journal] '
    'OR "Oncogene"[Journal] OR "Journal of experimental medicine"[Journal] '
    'OR "Journal of clinical investigation"[Journal] OR "Nature aging"[Journal] '
    'OR "Nature metabolism"[Journal] OR "Molecular cancer"[Journal])'
)
lu_ids = h.esearch_pmids(lu_q, retmax=50)
print(f"Zhiming Lu targeted Excel-journal query -> {len(lu_ids)} PMIDs", flush=True)
lu_recs = h.efetch_pubmed_records(lu_ids)
new_lu = []
for rec in lu_recs:
    if rec["pmid"] in lu_existing or h.is_excluded(rec):
        continue
    role, au = h.match_author_role(rec, "Lu", ["Zhiming", "Zhi-Ming", "Zhi Ming"], ["shandong", "sdfmu", "provincial hospital", "jinan", "sdu.edu.cn"])
    if not role:
        continue
    rec["author_role"] = role
    rec["matched_author"] = f"{au['fore']} {au['last']}"
    rec["matched_aff"] = " | ".join(au["affs"])[:400]
    rec["hub_id"] = "C158_A1_SDFMU_ZhimingLu"
    new_lu.append(rec)

if new_lu:
    print(f"Fetching {len(new_lu)} additional targeted Zhiming Lu papers...", flush=True)
    with ThreadPoolExecutor(max_workers=4) as ex:
        for res in as_completed([ex.submit(h.fetch_article_artifacts, r) for r in new_lu]):
            r = res.result()
            manifest["C158_A1_SDFMU_ZhimingLu"].append(r)
            print(f"  [LU+] {r['pmid']} {r['pmcid']} {r['journal'][:25]} ({r['pub_year']}) role={r['author_role']} xml={r['has_xml']} xls={r['n_excel']}", flush=True)

# 2. Also check Qingxun Hu* with Nature/Springer/SciRep/Cell/eLife
hu_existing = {p["pmid"] for p in manifest.get("C158_A2_SHU_QingxunHu", [])}
hu_q = '("Qingxun Hu"[Author] OR "Hu Qingxun"[Author]) AND ("2019"[PDAT]:"2026"[PDAT])'
hu_ids = h.esearch_pmids(hu_q, retmax=50)
print(f"Qingxun Hu broad 2019-2026 query -> {len(hu_ids)} PMIDs", flush=True)
hu_recs = h.efetch_pubmed_records(hu_ids)
new_hu = []
for rec in hu_recs:
    if rec["pmid"] in hu_existing or h.is_excluded(rec):
        continue
    role, au = h.match_author_role(rec, "Hu", ["Qingxun", "Qing-Xun", "Qing Xun"], ["shanghai university", "shu.edu.cn", "baoshan", "shanghai"])
    if not role:
        continue
    if not rec["pmcid"] and not rec["doi"].startswith("10.1038/"):
        continue
    rec["author_role"] = role
    rec["matched_author"] = f"{au['fore']} {au['last']}"
    rec["matched_aff"] = " | ".join(au["affs"])[:400]
    rec["hub_id"] = "C158_A2_SHU_QingxunHu"
    new_hu.append(rec)

if new_hu:
    print(f"Fetching {len(new_hu)} additional Qingxun Hu papers...", flush=True)
    with ThreadPoolExecutor(max_workers=4) as ex:
        for res in as_completed([ex.submit(h.fetch_article_artifacts, r) for r in new_hu]):
            r = res.result()
            manifest["C158_A2_SHU_QingxunHu"].append(r)
            print(f"  [HU+] {r['pmid']} {r['pmcid']} {r['journal'][:25]} ({r['pub_year']}) role={r['author_role']} xml={r['has_xml']} xls={r['n_excel']}", flush=True)

# 3. Top up C158_B3_CSUBasic_Ring3 to 20 distinct primary-last PIs (strictly EXCL. Xiangya!)
csu = manifest.get("C158_B3_CSUBasic_Ring3", [])
csu_pmids = {p["pmid"] for p in csu}
seen_pi = {re.sub(r"\s+", " ", p["last_author"].lower().strip()) for p in csu}
need = 20 - len(csu)
if need > 0:
    print(f"\nTopping up C158_B3_CSUBasic_Ring3: have {len(csu)}, need {need} more distinct PIs...", flush=True)
    csu_queries = [
        f'("Central South University"[Affiliation] AND ("School of Basic Medical"[Affiliation] OR "School of Life Sciences"[Affiliation] OR "College of Life Sciences"[Affiliation] OR "Center for Medical Genetics"[Affiliation] OR "Department of Physiology"[Affiliation] OR "Department of Biochemistry"[Affiliation] OR "Department of Immunology"[Affiliation] OR "Department of Cell Biology"[Affiliation] OR "Department of Pharmacology"[Affiliation] OR "Institute of Molecular"[Affiliation])) NOT ("Xiangya"[Affiliation]) AND ("2022"[PDAT]:"2026"[PDAT]) AND {h.OA_EXCEL_JOURNALS}',
        f'("Central South University"[Affiliation] AND ("Basic Medical"[Affiliation] OR "Life Sciences"[Affiliation] OR "Medical Genetics"[Affiliation])) NOT ("Xiangya"[Affiliation]) AND ("2021"[PDAT]:"2026"[PDAT]) AND ("Nature communications"[Journal] OR "Communications biology"[Journal] OR "Scientific reports"[Journal] OR "Cell death & disease"[Journal] OR "PLoS biology"[Journal] OR "eLife"[Journal])',
    ]
    all_ids = []
    for q in csu_queries:
        ids = h.esearch_pmids(q, retmax=100)
        print(f"  CSU top-up query -> {len(ids)} PMIDs", flush=True)
        all_ids.extend(ids)
    recs = h.efetch_pubmed_records(all_ids)
    add_csu = []
    for rec in recs:
        if len(add_csu) >= need:
            break
        if rec["pmid"] in csu_pmids or h.is_excluded(rec):
            continue
        if not rec["pmcid"] and not rec["doi"].startswith("10.1038/"):
            continue
        la = rec["last_aff"].lower()
        if "central south university" not in la:
            continue
        if "xiangya" in la or "affiliated hospital" in la:
            continue
        if not any(k in la for k in ("life sci", "basic med", "medical genetics", "physiology", "biochem", "immunol", "cell bio", "pharmacol", "biological", "biology", "neurobiology", "microbiology", "anatomy")):
            continue
        pi_key = re.sub(r"\s+", " ", rec["last_author"].lower().strip())
        if not pi_key or pi_key in seen_pi:
            continue
        seen_pi.add(pi_key)
        csu_pmids.add(rec["pmid"])
        rec["author_role"] = "last_author"
        rec["hub_id"] = "C158_B3_CSUBasic_Ring3"
        add_csu.append(rec)
    print(f"  Selected {len(add_csu)} new distinct CSU Basic PIs", flush=True)
    if add_csu:
        with ThreadPoolExecutor(max_workers=4) as ex:
            for res in as_completed([ex.submit(h.fetch_article_artifacts, r) for r in add_csu]):
                r = res.result()
                csu.append(r)
                print(f"  [CSU+] {r['pmid']} {r['pmcid']} PI='{r['last_author']}' {r['journal'][:22]} ({r['pub_year']}) xml={r['has_xml']} xls={r['n_excel']}", flush=True)
    manifest["C158_B3_CSUBasic_Ring3"] = csu

MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
print("\n=== UPDATED MANIFEST SUMMARY ===", flush=True)
for hub, plist in manifest.items():
    n_xml = sum(1 for p in plist if p.get("has_xml"))
    n_xp = sum(1 for p in plist if p.get("n_excel", 0) > 0)
    n_xf = sum(p.get("n_excel", 0) for p in plist)
    print(f"  {hub}: total={len(plist)}, xml={n_xml}, excel_papers={n_xp}, excel_files={n_xf}", flush=True)
