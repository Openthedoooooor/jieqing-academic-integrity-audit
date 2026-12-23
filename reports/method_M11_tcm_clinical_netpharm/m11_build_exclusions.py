#!/usr/bin/env python3
import csv
import json
import re
from pathlib import Path

OUT_DIR = Path.home() / "audit_M11_tcm_clinical_netpharm"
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

def walk_records(obj):
    n = 0
    if isinstance(obj, dict):
        if any(k in obj for k in ("pmid", "pmcid", "doi", "PMCID", "PMID", "DOI")):
            add_item(
                obj.get("pmid") or obj.get("PMID") or "",
                obj.get("pmcid") or obj.get("PMCID") or "",
                obj.get("doi") or obj.get("DOI") or "",
            )
            n += 1
        for v in obj.values():
            if isinstance(v, (dict, list)):
                n += walk_records(v)
    elif isinstance(obj, list):
        for v in obj:
            n += walk_records(v)
    return n

# 1. Local exclusions uploaded
local_p = OUT_DIR / "exclusions_local_m11.json"
if local_p.exists():
    d = json.loads(local_p.read_text(encoding="utf-8"))
    for p in d.get("pmids", []): add_item(pmid=p)
    for c in d.get("pmcids", []): add_item(pmcid=c)
    for x in d.get("dois", []): add_item(doi=x)
    print(f"[local] -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

# 2. M1 cohort_manifest.json
for tag, p in [
    ("M1", Path.home() / "audit_M1_closedform_clinical" / "cohort_manifest.json"),
    ("M9", Path.home() / "audit_M9_provincial_hosp_closedform" / "cohort_manifest.json"),
]:
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        keys = list(d.keys())[:5] if isinstance(d, dict) else f"list({len(d)})"
        n = walk_records(d)
        print(f"[{tag} manifest] keys={keys} walked={n} -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

# 3. M2 scanned_papers_v2.csv
m2_p = Path.home() / "audit_M2_aimed_f1_youden" / "scanned_papers_v2.csv"
if m2_p.exists():
    n = 0
    with open(m2_p, "r", encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            n += 1
            low = {k.lower(): v for k, v in row.items() if k}
            add_item(low.get("pmid"), low.get("pmcid"), low.get("doi"))
    print(f"[M2 scanned] {n} rows -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

# 4. M6 manifest_m6.csv
m6_p = Path.home() / "audit_M6_meta_mr_epi" / "manifest_m6.csv"
if m6_p.exists():
    n = 0
    with open(m6_p, "r", encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            n += 1
            low = {k.lower(): v for k, v in row.items() if k}
            add_item(low.get("pmid"), low.get("pmcid"), low.get("doi"))
    print(f"[M6 manifest] {n} rows -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

out = {
    "pmids": sorted(ex_pmids),
    "pmcids": sorted(ex_pmcids),
    "dois": sorted(ex_dois),
}
(OUT_DIR / "exclusions_full_m11.json").write_text(json.dumps(out), encoding="utf-8")
print(f"SAVED exclusions_full_m11.json: pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")
