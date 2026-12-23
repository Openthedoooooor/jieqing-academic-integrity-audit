#!/usr/bin/env python3
import json
import os

BASE = os.path.expanduser("~/audit_C160")
os.makedirs(BASE, exist_ok=True)

pmids, pmcids, dois = set(), set(), set()

def add_val(kind, val):
    if val is None:
        return
    s = str(val).strip()
    if not s:
        return
    if kind == "pmid" and s.isdigit():
        pmids.add(s)
    elif kind == "pmcid" and s.upper().startswith("PMC"):
        pmcids.add(s.upper())
    elif kind == "doi" and "10." in s:
        dois.add(s.lower().rstrip("."))

def add_obj(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            kl = k.lower()
            if isinstance(v, (list, set)):
                if "pmid" in kl:
                    for x in v: add_val("pmid", x)
                elif "pmcid" in kl:
                    for x in v: add_val("pmcid", x)
                elif "doi" in kl:
                    for x in v: add_val("doi", x)
                else:
                    for x in v:
                        if isinstance(x, dict):
                            add_obj(x)
            elif isinstance(v, str):
                if "pmid" in kl: add_val("pmid", v)
                elif "pmcid" in kl: add_val("pmcid", v)
                elif "doi" in kl: add_val("doi", v)
            elif isinstance(v, dict):
                add_obj(v)
    elif isinstance(obj, list):
        for x in obj:
            if isinstance(x, dict):
                add_obj(x)

paths = [
    os.path.join(BASE, "_local_excl.json"),
    os.path.expanduser("~/audit_C159/c159_exclusion.json"),
    os.path.expanduser("~/audit_C158/c158_exclusion.json"),
    os.path.expanduser("~/audit_C142/excluded_ids.json"),
    os.path.expanduser("~/audit_C141/exclusion_set.json"),
    "/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu/c131_exclusions.json",
    "/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu/harvest_manifest.json",
    os.path.expanduser("~/audit_C142/01_manifest.json"),
]

for p in paths:
    if os.path.exists(p):
        try:
            with open(p, encoding="utf-8", errors="ignore") as f:
                data = json.load(f)
            add_obj(data)
            print(f"Loaded {os.path.basename(p)} -> pmids={len(pmids)} pmcids={len(pmcids)} dois={len(dois)}")
        except Exception as e:
            print(f"Skip {p}: {e}")

# Known C131, C142, C128, R1-W6 seed IDs explicitly forced
explicit_pmids = [
    "36471170","38263463","35292781","32286295","31844113",
    "36418325","39865095","42800805","30054483","31320813",
    "30616627","31165722","40820810"
]
explicit_pmcids = [
    "PMC10907288","PMC8924000","PMC7156451","PMC6915745",
    "PMC11176302","PMC10781958","PMC11880562","PMC13376423",
    "PMC13043700","PMC6323742","PMC6485172","PMC6549185",
    "PMC6704151","PMC12951142"
]
explicit_dois = [
    "10.1038/s41590-022-01365-1","10.1038/s41590-023-01738-0",
    "10.1038/s41556-022-00857-4","10.1038/s41467-020-15636-8",
    "10.1038/s41467-019-13700-6","10.1038/s41467-024-49511-7",
    "10.1038/s41467-024-44753-x","10.1186/s13046-018-1003-0",
    "10.1038/s41419-019-1631-0","10.3324/haematol.2025.287676"
]
for x in explicit_pmids: add_val("pmid", x)
for x in explicit_pmcids: add_val("pmcid", x)
for x in explicit_dois: add_val("doi", x)

out = {"pmids": sorted(pmids), "pmcids": sorted(pmcids), "dois": sorted(dois)}
out_path = os.path.join(BASE, "c160_exclusion.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f)
print(f"SAVED {out_path}: {len(pmids)} pmids, {len(pmcids)} pmcids, {len(dois)} dois")
