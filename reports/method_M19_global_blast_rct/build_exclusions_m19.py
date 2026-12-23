#!/usr/bin/env python3
"""Build global zero-overlap exclusion set for Method Wave M19."""
import csv
import glob
import json
import os
import re

ROOT = r"d:\coding\论文审查"
OUT_LOCAL = r"d:\coding\论文审查\reports\method_M19_global_blast_rct\global_exclusion_m19.json"
os.makedirs(os.path.dirname(OUT_LOCAL), exist_ok=True)

dois = set()
pmids = set()
pmcids = set()
sources = {}

def norm_doi(s):
    if not s:
        return ""
    s = str(s).strip().lower()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s)
    s = re.sub(r"^doi:\s*", "", s)
    return s.strip()

def norm_pmid(s):
    if not s:
        return ""
    m = re.search(r"\b(\d{5,9})\b", str(s))
    return m.group(1) if m else ""

def norm_pmcid(s):
    if not s:
        return ""
    m = re.search(r"(PMC\d{5,9})", str(s), re.I)
    return m.group(1).upper() if m else ""

def add_from_text(val, key_hint=""):
    if not val:
        return 0
    s = str(val)
    n = 0
    for m in re.findall(r"10\.\d{4,9}/[^\s\"',;<>()\]}]+", s):
        d = norm_doi(m.rstrip("."))
        if d:
            dois.add(d); n += 1
    for m in re.findall(r"PMC\d{5,9}", s, re.I):
        pmcids.add(m.upper()); n += 1
    if "pmid" in key_hint.lower():
        p = norm_pmid(s)
        if p:
            pmids.add(p); n += 1
    return n

def ingest_csv(path, tag):
    c_before = (len(dois), len(pmids), len(pmcids))
    rows = 0
    try:
        with open(path, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows += 1
                for k, v in row.items():
                    if not k or not v:
                        continue
                    kl = k.lower()
                    if "doi" in kl:
                        d = norm_doi(v)
                        if d and d.startswith("10."):
                            dois.add(d)
                    elif "pmcid" in kl or "pmc_id" in kl:
                        p = norm_pmcid(v)
                        if p:
                            pmcids.add(p)
                    elif "pmid" in kl:
                        p = norm_pmid(v)
                        if p:
                            pmids.add(p)
                    else:
                        add_from_text(v, k)
    except Exception as e:
        print(f"WARN {path}: {e}")
    sources[tag] = {
        "rows": rows,
        "added_doi": len(dois) - c_before[0],
        "added_pmid": len(pmids) - c_before[1],
        "added_pmcid": len(pmcids) - c_before[2],
    }

def ingest_json_ids(path, tag):
    c_before = (len(dois), len(pmids), len(pmcids))
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        print(f"WARN {path}: {e}")
        return
    def walk(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                kl = str(k).lower()
                if isinstance(v, list) and any(x in kl for x in ("doi", "pmid", "pmcid")):
                    for item in v:
                        if isinstance(item, str):
                            if "doi" in kl:
                                d = norm_doi(item)
                                if d: dois.add(d)
                            elif "pmcid" in kl or "pmc" in kl:
                                p = norm_pmcid(item)
                                if p: pmcids.add(p)
                            elif "pmid" in kl:
                                p = norm_pmid(item)
                                if p: pmids.add(p)
                elif isinstance(v, str):
                    if "doi" in kl:
                        d = norm_doi(v)
                        if d and d.startswith("10."): dois.add(d)
                    elif "pmcid" in kl:
                        p = norm_pmcid(v)
                        if p: pmcids.add(p)
                    elif "pmid" in kl:
                        p = norm_pmid(v)
                        if p: pmids.add(p)
                    else:
                        add_from_text(v, k)
                else:
                    walk(v)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)
    walk(data)
    sources[tag] = {
        "added_doi": len(dois) - c_before[0],
        "added_pmid": len(pmids) - c_before[1],
        "added_pmcid": len(pmcids) - c_before[2],
    }

# 1. live_unique_l1_papers_master.csv
ingest_csv(os.path.join(ROOT, "ledger", "macro_analysis", "live_unique_l1_papers_master.csv"), "live_unique_l1_papers_master.csv")

# 2. audit.science findings_all_dedup.csv
ingest_csv(os.path.join(ROOT, "data", "external", "audit_science", "findings_all_dedup.csv"), "findings_all_dedup.csv")

# 3. M10 manifest & global_exclusion_m10.json
ingest_json_ids(os.path.join(ROOT, "reports", "method_M10_blast_esm_w7", "global_exclusion_m10.json"), "global_exclusion_m10.json")
ingest_json_ids(os.path.join(ROOT, "reports", "method_M10_blast_esm_w7", "manifest_m10.json"), "manifest_m10.json")

# 4. ALL sweep_seq_* directories
for d in sorted(glob.glob(os.path.join(ROOT, "reports", "sweep_seq_*"))):
    b = os.path.basename(d)
    for fp in sorted(glob.glob(os.path.join(d, "*.csv"))):
        ingest_csv(fp, f"{b}/{os.path.basename(fp)}")
    for fp in sorted(glob.glob(os.path.join(d, "*.json"))):
        ingest_json_ids(fp, f"{b}/{os.path.basename(fp)}")

out = {
    "dois": sorted(dois),
    "pmids": sorted(pmids),
    "pmcids": sorted(pmcids),
    "counts": {
        "dois": len(dois),
        "pmids": len(pmids),
        "pmcids": len(pmcids),
    },
    "sources": sources,
}
with open(OUT_LOCAL, "w", encoding="utf-8") as f:
    json.dump(out, f)

print(f"Saved {OUT_LOCAL}: DOIs={len(dois)}, PMIDs={len(pmids)}, PMCIDs={len(pmcids)}")
