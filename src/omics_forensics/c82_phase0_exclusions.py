#!/usr/bin/env python3
"""
Phase 0 (R2): Build Master C1-C81 + Wave-1/2/3 Exclusion Registry for Cluster C82.
Merges local_exclusions.json with all audited PMIDs/DOIs/accessions across R2 cluster_C* and sweep_* dirs
(strictly avoiding raw corpus indexes like cohort_jieqing/jieqing_papers.jsonl, while keeping all audited manifests & hits).
"""
import csv, json, os, re, glob

ROOT = "/home/auditor/10T3/paper_audit"
OUT_DIR = f"{ROOT}/cluster_C82_lifeomics_zju_omics_w2"
re_doi = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")
re_pmid_kv = re.compile(r'pmid["\'\s:=,]+(\d{7,8})', re.I)

local_path = f"{OUT_DIR}/local_exclusions.json"
loc = json.load(open(local_path)) if os.path.exists(local_path) else {"local_pmids": [], "local_dois": []}
pmids = set(loc["local_pmids"])
dois = set(loc["local_dois"])
r2_dirs_scanned = []

# Scan all cluster_C* (except C82) and sweep_* / hunt dirs (top-level summaries/manifests/CSVs/JSONs only, skip downloads/)
for name in sorted(os.listdir(ROOT)):
    if name == "cluster_C82_lifeomics_zju_omics_w2":
        continue
    if not (name.startswith("cluster_C") or name.startswith("sweep_") or "hunt" in name.lower()):
        continue
    dpath = os.path.join(ROOT, name)
    if not os.path.isdir(dpath):
        continue
    r2_dirs_scanned.append(name)
    for fn in os.listdir(dpath):
        if not fn.endswith((".json", ".csv", ".md", ".tsv")):
            continue
        fn_l = fn.lower()
        # Skip recursive prior-exclusion dumps built by other clusters (avoid transitive over-exclusion of unaudited metadata!)
        if "exclus" in fn_l or fn_l.startswith("prior_") or "all_other_meta" in fn_l or "jieqing_papers" in fn_l:
            continue
        fp = os.path.join(dpath, fn)
        if not os.path.isfile(fp) or os.path.getsize(fp) > 40_000_000:
            continue
        try:
            txt = open(fp, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for m in re_doi.findall(txt):
            d = m.rstrip('.,;)]}"\'>`').lower()
            if len(d) > 8:
                dois.add(d)
        for m in re_pmid_kv.findall(txt):
            pmids.add(m)
        if fn.endswith(".csv"):
            try:
                reader = csv.DictReader(txt.splitlines())
                if reader.fieldnames:
                    pcols = [c for c in reader.fieldnames if c and "pmid" in c.lower()]
                    dcols = [c for c in reader.fieldnames if c and "doi" in c.lower()]
                    if pcols or dcols:
                        for row in reader:
                            for c in pcols:
                                v = (row.get(c) or "").strip()
                                if v.isdigit() and 7 <= len(v) <= 8:
                                    pmids.add(v)
                            for c in dcols:
                                v = (row.get(c) or "").strip().lower()
                                if v.startswith("10."):
                                    dois.add(v.rstrip('.,;)]}"\'>`'))
            except Exception:
                pass
        # Also check downloaded xlsx/xml folders named by PMID (7-8 digits) inside cluster_C*
    for sub in ("downloads", "excel", "xlsx", "xml", "papers"):
        sp = os.path.join(dpath, sub)
        if os.path.isdir(sp):
            for dirpath, dirnames, filenames in os.walk(sp):
                for dn in dirnames:
                    if dn.isdigit() and 7 <= len(dn) <= 8:
                        pmids.add(dn)
                for fn in filenames:
                    m = re.match(r"^(\d{7,8})(?:[_.-]|$)", fn)
                    if m:
                        pmids.add(m.group(1))

# Ensure explicit exclusions for C27 seeds & flagged papers
for p in ["39039255", "37410725", "40448601", "42557327", "38178181"]:
    pmids.add(p)
for d in ["10.1038/s41589-024-01683-5", "10.1371/journal.pbio.3002197"]:
    dois.add(d)

# Also check if any prior cluster covered Lifeomics PIs (for clean Ring-3 exclusion)
reg = {
    "n_r2_dirs_scanned": len(r2_dirs_scanned),
    "r2_dirs_scanned": r2_dirs_scanned,
    "n_excluded_pmids": len(pmids),
    "n_excluded_dois": len(dois),
    "excluded_pmids": sorted(pmids),
    "excluded_dois": sorted(dois),
}
with open(f"{OUT_DIR}/c82_exclusion_registry.json", "w") as f:
    json.dump(reg, f)
print(f"BUILT c82_exclusion_registry.json: dirs={len(r2_dirs_scanned)}, pmids={len(pmids)}, dois={len(dois)}")
