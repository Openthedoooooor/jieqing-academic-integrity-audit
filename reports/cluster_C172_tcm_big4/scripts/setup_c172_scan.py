#!/usr/bin/env python3
"""Verify zero overlap in cohorts_C172.json and adapt 02_scan_base.py -> 02_scan_c172.py."""
import json
import os
import re

BASE = os.path.expanduser("~/audit_C172_tcm_big4")

cohorts = json.load(open(os.path.join(BASE, "cohorts_C172.json"), encoding="utf-8"))
excl = json.load(open(os.path.join(BASE, "exclusion_set_C172_local.json"), encoding="utf-8"))
ex_dois = set(x.lower().strip() for x in excl.get("dois", []))
ex_pmids = set(str(x).strip() for x in excl.get("pmids", []))
ex_pmcs = set(x.upper().strip() for x in excl.get("pmcids", []))

gdphcm_re = re.compile(r"guangdong\s+provincial\s+hospital\s+of\s+(?:traditional\s+)?chinese\s+med|second\s+affiliated\s+hospital\s+of\s+guangzhou\s+univ|gdphcm", re.I)
jsphcm_re = re.compile(r"jiangsu\s+provinc(?:e|ial)\s+hospital\s+of\s+(?:traditional\s+)?chinese\s+med|first\s+affiliated\s+hospital\s+of\s+nanjing\s+univ(?:ersity)?\s+of\s+chinese\s+med|jsphcm", re.I)

doi_ov = pmid_ov = pmc_ov = gdphcm_leak = jsphcm_leak = total_papers = 0
seen_pmcs = set()
dup_within_c172 = 0

for hub_id, info in cohorts["hubs"].items():
    for p in info["papers"]:
        total_papers += 1
        d = (p.get("doi") or "").lower().strip()
        pm = str(p.get("pmid") or "").strip()
        pc = (p.get("pmcid") or "").upper().strip()
        if d and d in ex_dois:
            doi_ov += 1
        if pm and pm in ex_pmids:
            pmid_ov += 1
        if pc and pc in ex_pmcs:
            pmc_ov += 1
        if pc in seen_pmcs:
            dup_within_c172 += 1
        seen_pmcs.add(pc)
        last_aff = (p.get("last_author") or {}).get("aff", "")
        if hub_id == "C172_GZUCM" and gdphcm_re.search(last_aff):
            gdphcm_leak += 1
        if hub_id == "C172_NJUCM" and jsphcm_re.search(last_aff):
            jsphcm_leak += 1

assertions = {
    "total_papers": total_papers,
    "doi_overlap": doi_ov,
    "pmid_overlap": pmid_ov,
    "pmc_overlap": pmc_ov,
    "dup_within_c172": dup_within_c172,
    "gdphcm_leak_in_GZUCM": gdphcm_leak,
    "jsphcm_leak_in_NJUCM": jsphcm_leak,
}
print("ASSERTIONS:", json.dumps(assertions))
assert doi_ov == 0 and pmid_ov == 0 and pmc_ov == 0 and dup_within_c172 == 0 and gdphcm_leak == 0 and jsphcm_leak == 0
with open(os.path.join(BASE, "zero_overlap_assertions.json"), "w", encoding="utf-8") as f:
    json.dump(assertions, f, indent=2)

# Adapt 02_scan_base.py -> 02_scan_c172.py
src = open(os.path.join(BASE, "02_scan_base.py"), encoding="utf-8").read()
src = src.replace('WORK_DIR = os.path.expanduser("~/audit_C166")', 'WORK_DIR = os.path.expanduser("~/audit_C172_tcm_big4")')
src = src.replace('cohorts_C166.json', 'cohorts_C172.json')
src = src.replace('C166 SCAN', 'C172 SCAN')
# Remove WISH from strict ICLAC list inside base scanner too (per C172 FP rule)
src = re.sub(r'\s*\(re\.compile\(r"\\bWISH\\b.*?\),\s*"WISH",\s*".*?"\),', '', src)
# Guard KB against KB-R\d+
src = src.replace(
    'r"\\bKB\\b(?=\\s+(?:cells?|cell\\s+line))"',
    'r"\\bKB\\b(?!\\s*[-–]\\s*R\\d+)(?=\\s+(?:cells?|cell\\s+line))"',
)

out_path = os.path.join(BASE, "02_scan_c172.py")
open(out_path, "w", encoding="utf-8").write(src)
print(f"Wrote {out_path} ({len(src)} chars) OK")
