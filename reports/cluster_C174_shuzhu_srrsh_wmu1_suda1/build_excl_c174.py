#!/usr/bin/env python3
import json, os, re

OUT = os.path.expanduser("~/audit_C174_shuzhu_srrsh_wmu1_suda1/exclusion_c174.json")
dois, pmids, pmcids = set(), set(), set()

def norm_doi(x):
    if not x: return ""
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", str(x).strip().lower()).strip()

def norm_pmid(x):
    if not x: return ""
    v = re.sub(r"\.0$", "", str(x).strip())
    return v if v.isdigit() else ""

def norm_pmc(x):
    if not x: return ""
    v = str(x).strip().upper()
    return v if v.startswith("PMC") else (f"PMC{v}" if v.isdigit() else "")

def ingest(path):
    if not os.path.exists(path):
        print(f"MISSING: {path}")
        return
    try:
        d = json.load(open(path, encoding="utf-8", errors="ignore"))
    except Exception as e:
        print(f"ERR {path}: {e}")
        return
    before = (len(dois), len(pmids), len(pmcids))
    if isinstance(d, dict):
        for k, v in d.items():
            kl = k.lower()
            if isinstance(v, list):
                if "doi" in kl:
                    for x in v:
                        nx = norm_doi(x)
                        if nx: dois.add(nx)
                elif "pmid" in kl:
                    for x in v:
                        nx = norm_pmid(x)
                        if nx: pmids.add(nx)
                elif "pmc" in kl:
                    for x in v:
                        nx = norm_pmc(x)
                        if nx: pmcids.add(nx)
                elif "paper" in kl or "record" in kl or "item" in kl or "hit" in kl:
                    for item in v:
                        if isinstance(item, dict):
                            nd = norm_doi(item.get("doi"))
                            np = norm_pmid(item.get("pmid"))
                            nc = norm_pmc(item.get("pmcid") or item.get("pmc"))
                            if nd: dois.add(nd)
                            if np: pmids.add(np)
                            if nc: pmcids.add(nc)
    elif isinstance(d, list):
        for item in d:
            if isinstance(item, dict):
                nd = norm_doi(item.get("doi"))
                np = norm_pmid(item.get("pmid"))
                nc = norm_pmc(item.get("pmcid") or item.get("pmc"))
                if nd: dois.add(nd)
                if np: pmids.add(np)
                if nc: pmcids.add(nc)
    print(f"Ingested {os.path.basename(path)}: +{len(dois)-before[0]} DOIs, +{len(pmids)-before[1]} PMIDs, +{len(pmcids)-before[2]} PMCIDs")

sources = [
    os.path.expanduser("~/audit_C174_shuzhu_srrsh_wmu1_suda1/local_excl_seed.json"),
    os.path.expanduser("~/audit_C163_cams_escalation/global_exclusion_c163.json"),
    os.path.expanduser("~/audit_C150_nature_flagship_subs/exclusion_set.json"),
    os.path.expanduser("~/audit_C150_nature_flagship_subs/manifest.json"),
]
for s in sources:
    ingest(s)

# Explicit C150 seed exclusion
dois.add("10.1038/s41564-026-02411-6")
pmids.add("42477069")

out = {"dois": sorted(dois), "pmids": sorted(pmids), "pmcids": sorted(pmcids)}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f)
print(f"SAVED {OUT}: DOIs={len(dois)}, PMIDs={len(pmids)}, PMCIDs={len(pmcids)}")
