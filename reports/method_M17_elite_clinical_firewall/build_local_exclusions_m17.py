#!/usr/bin/env python3
import csv
import json
import re
from pathlib import Path

ROOT = Path(r"d:\coding\论文审查")
OUT_DIR = ROOT / "reports" / "method_M17_elite_clinical_firewall"
OUT_DIR.mkdir(parents=True, exist_ok=True)

ex_pmids, ex_pmcids, ex_dois = set(), set(), set()

def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:\s*", "", d)
    return d.strip()

def add_item(pmid="", pmcid="", doi=""):
    p = str(pmid or "").strip()
    if p and re.fullmatch(r"\d+", p):
        ex_pmids.add(p)
    c = str(pmcid or "").strip().upper()
    if c.startswith("PMC") and len(c) > 3:
        ex_pmcids.add(c)
    d = norm_doi(doi)
    if d and "/" in d:
        ex_dois.add(d)

def load_csv(path, tag):
    if not path.exists():
        print(f"[SKIP] {tag}: {path} not found")
        return 0
    n = 0
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.DictReader(f)
        for row in reader:
            low = {(k or "").strip().lower(): v for k, v in row.items()}
            pmid = low.get("pmid") or low.get("pubmed_id") or ""
            pmcid = low.get("pmcid") or low.get("pmc_id") or ""
            doi = low.get("doi") or ""
            if not pmcid:
                for val in low.values():
                    if isinstance(val, str):
                        m = re.search(r"\bPMC\d{5,}\b", val, re.I)
                        if m:
                            pmcid = m.group(0)
                            break
            add_item(pmid, pmcid, doi)
            n += 1
    print(f"[{tag}] {n} rows -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")
    return n

# 1. Previous local exclusion JSON from M13
m13_ex = ROOT / "reports" / "method_M13_regression_closure" / "exclusions_local_m13.json"
if m13_ex.exists():
    d = json.loads(m13_ex.read_text(encoding="utf-8"))
    for x in d.get("pmids", []): add_item(pmid=x)
    for x in d.get("pmcids", []): add_item(pmcid=x)
    for x in d.get("dois", []): add_item(doi=x)
    print(f"[exclusions_local_m13.json] -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

# 2. Master & audit.science
load_csv(ROOT / "ledger" / "macro_analysis" / "live_unique_l1_papers_master.csv", "master_l1")
load_csv(ROOT / "data" / "external" / "audit_science" / "findings_all_dedup.csv", "audit_science")

# 3. M1, M2, M6, M8, M9, M11, M12, M13 verified/control/per_paper CSVs & JSONs
wave_dirs = [
    "method_M1_closedform_clinical_cn_vs_useu",
    "method_M2_aimed_f1_youden_audit",
    "method_M6_meta_mr_epidemiology",
    "method_M8_crosspaper_stat_collision",
    "method_M9_provincial_hosp_closedform",
    "method_M11_tcm_clinical_netpharm",
    "method_M12_5specialties_rct",
    "method_M13_regression_closure",
]
for wd in wave_dirs:
    pdir = ROOT / "reports" / wd
    if not pdir.exists():
        continue
    for csv_f in pdir.glob("*.csv"):
        if "per_hub" in csv_f.name:
            continue
        load_csv(csv_f, f"{wd}/{csv_f.name}")

# 4. M13 per_paper JSON (all 2,688 audited M13 papers!)
m13_pp = ROOT / "reports" / "method_M13_regression_closure" / "m13_per_paper.json"
if m13_pp.exists():
    obj = json.loads(m13_pp.read_text(encoding="utf-8"))
    if isinstance(obj, list):
        for r in obj:
            add_item(r.get("pmid"), r.get("pmcid"), r.get("doi"))
    elif isinstance(obj, dict):
        for k, r in obj.items():
            if isinstance(r, dict):
                add_item(r.get("pmid"), r.get("pmcid") or k, r.get("doi"))
    print(f"[m13_per_paper.json] -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

out = {
    "pmids": sorted(ex_pmids),
    "pmcids": sorted(ex_pmcids),
    "dois": sorted(ex_dois),
}
out_path = OUT_DIR / "exclusions_local_m17.json"
out_path.write_text(json.dumps(out), encoding="utf-8")
print(f"SAVED {out_path}: pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")
