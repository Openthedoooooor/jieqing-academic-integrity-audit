#!/usr/bin/env python3
import csv
import json
import re
from pathlib import Path

OUT_DIR = Path.home() / "audit_M17_elite_clinical_firewall"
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
    if isinstance(obj, dict):
        if any(k in obj for k in ("pmid", "pmcid", "doi", "PMCID", "PMID", "DOI")):
            add_item(
                obj.get("pmid") or obj.get("PMID") or "",
                obj.get("pmcid") or obj.get("PMCID") or "",
                obj.get("doi") or obj.get("DOI") or "",
            )
        for v in obj.values():
            if isinstance(v, (dict, list)):
                walk_records(v)
    elif isinstance(obj, list):
        for v in obj:
            walk_records(v)

# 1. JSON exclusion sets (local M17 + remote M13 + M11 + M8)
for tag, p in [
    ("local_m17", OUT_DIR / "exclusions_local_m17.json"),
    ("full_m13", Path.home() / "audit_M13_regression_closure" / "exclusions_full_m13.json"),
    ("full_m11", Path.home() / "audit_M11_tcm_clinical_netpharm" / "exclusions_full_m11.json"),
    ("m8_excl", Path.home() / "audit_M8_crosspaper_stat_collision" / "exclude_ids.json"),
]:
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        for x in d.get("pmids", []): add_item(pmid=x)
        for x in d.get("pmcids", []): add_item(pmcid=x)
        for x in d.get("dois", []): add_item(doi=x)
        print(f"[{tag}] -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

# 2. Manifest JSONs from M1, M9, M11, M13
for tag, p in [
    ("M1", Path.home() / "audit_M1_closedform_clinical" / "cohort_manifest.json"),
    ("M9", Path.home() / "audit_M9_provincial_hosp_closedform" / "cohort_manifest.json"),
    ("M11", Path.home() / "audit_M11_tcm_clinical_netpharm" / "cohort_manifest.json"),
    ("M13", Path.home() / "audit_M13_regression_closure" / "cohort_manifest.json"),
]:
    if p.exists():
        walk_records(json.loads(p.read_text(encoding="utf-8")))
        print(f"[{tag}] -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

# 3. CSV manifests from M2, M6, M8
for tag, p in [
    ("M2", Path.home() / "audit_M2_aimed_f1_youden" / "scanned_papers_v2.csv"),
    ("M6", Path.home() / "audit_M6_meta_mr_epi" / "manifest_m6.csv"),
    ("M8", Path.home() / "audit_M8_crosspaper_stat_collision" / "manifest_m8.csv"),
]:
    if p.exists():
        with open(p, "r", encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                low = {(k or "").lower(): v for k, v in row.items()}
                add_item(low.get("pmid"), low.get("pmcid"), low.get("doi"))
        print(f"[{tag}] -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

# 4. XML directories from M12 & M13
for tag, xdir in [
    ("M12_xmls", Path.home() / "audit_M12_5specialties_rct" / "xmls"),
    ("M13_xmls", Path.home() / "audit_M13_regression_closure" / "xmls"),
]:
    if xdir.exists():
        n = 0
        for f in xdir.glob("*.xml"):
            m = re.search(r"PMC\d+", f.stem.upper())
            if m:
                add_item(pmcid=m.group(0))
                n += 1
        print(f"[{tag}] {n} files -> pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")

out = {
    "pmids": sorted(ex_pmids),
    "pmcids": sorted(ex_pmcids),
    "dois": sorted(ex_dois),
}
(OUT_DIR / "exclusions_full_m17.json").write_text(json.dumps(out), encoding="utf-8")
print(f"SAVED exclusions_full_m17.json: pmids={len(ex_pmids)} pmcids={len(ex_pmcids)} dois={len(ex_dois)}")
