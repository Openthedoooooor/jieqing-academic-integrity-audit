#!/usr/bin/env python3
"""
Cluster C90 Step 0: Collect ALL prior audited PMIDs & DOIs from local reports (C1-C89)
so C90 guarantees formal pmid_overlap = 0, doi_overlap = 0 against EVERY prior cluster.
"""
import json
import re
from pathlib import Path

REPORTS_DIR = Path(r"d:\coding\论文审查\reports")
OUT_FILE = Path(r"d:\coding\论文审查\src\formula_rng_hunter\c90_local_prior_ids.json")

pmids, dois = set(), set()
files_scanned = 0

for p in sorted(REPORTS_DIR.rglob("*")):
    if not p.is_file():
        continue
    if "cluster_C90" in str(p):
        continue
    nl = p.name.lower()
    if "need_institutional" in nl or p.stat().st_size > 20_000_000:
        continue
    if p.suffix.lower() not in (".json", ".csv", ".md", ".txt"):
        continue
    files_scanned += 1
    txt = p.read_text(encoding="utf-8", errors="ignore")
    for m in re.findall(r'(?:"pmid"\s*:\s*"?|PMID[\s:=#`]*|\bpmid\s*=\s*)(\d{7,8})\b', txt, re.I):
        pmids.add(m)
    # Also catch CSV pmid columns
    if p.suffix.lower() == ".csv":
        for m in re.findall(r'(?:^|,)(\d{7,8})(?:,|$)', txt, re.M):
            pmids.add(m)
    for m in re.findall(r"10\.\d{4,9}/[^\s\"\'<>,;\]\)\|]+", txt):
        d = m.rstrip(".,;:)`'\"*").lower()
        if len(d) > 8:
            dois.add(d)

# Force-include all C73 & C59 trigger seeds
for pm in ("31974378", "34081703", "32312989", "38278946", "36806755", "37485370", "40054457", "37081014", "39068220", "39737995"):
    pmids.add(pm)
for d in (
    "10.1038/s41467-020-14332-x", "10.1371/journal.pgen.1009607", "10.1038/s41467-020-15564-7",
    "10.1038/s42255-023-00962-0", "10.1038/s43856-023-00258-0", "10.1016/j.isci.2023.107159",
    "10.1016/j.xcrm.2025.101997",
):
    dois.add(d)

OUT_FILE.write_text(json.dumps({"files_scanned": files_scanned, "pmids": sorted(pmids), "dois": sorted(dois)}, indent=2), encoding="utf-8")
print(f"C90 Step 0 DONE: scanned {files_scanned} local report files -> {len(pmids)} unique PMIDs, {len(dois)} unique DOIs.")
