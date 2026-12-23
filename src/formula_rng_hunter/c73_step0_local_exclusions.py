#!/usr/bin/env python3
"""Collect ALL audited PMIDs and DOIs from local d:\\coding\\论文审查\\reports (C1-C72) for strict 0% overlap in C73."""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\coding\论文审查\reports")
pmids, dois = set(), set()
scanned_files = 0

for p in ROOT.rglob("*"):
    if not p.is_file():
        continue
    if "cluster_C73" in str(p):
        continue
    if p.suffix.lower() not in (".json", ".csv", ".md"):
        continue
    # Skip unaudited paywall-only logs so we don't accidentally block unaudited open papers
    if "need_institutional" in p.name.lower():
        continue
    scanned_files += 1
    txt = p.read_text(encoding="utf-8", errors="ignore")
    for m in re.findall(r'(?:"pmid"\s*:\s*"?|PMID[\s:=#]*)(\d{7,8})\b', txt, re.I):
        pmids.add(m)
    for m in re.findall(r"10\.\d{4,9}/[^\s\"\'<>,;\]\)]+", txt):
        d = m.rstrip(".,;:)`'\"").lower()
        if len(d) > 8:
            dois.add(d)
    if p.suffix.lower() == ".csv":
        for m in re.findall(r"(?:^|,)(\d{7,8})(?:,|$)", txt, re.M):
            pmids.add(m)
    if p.suffix.lower() == ".json":
        try:
            obj = json.loads(txt)
            def walk(o):
                if isinstance(o, dict):
                    for k, v in o.items():
                        kl = k.lower()
                        if kl in ("pmid", "original_pmid") and str(v).isdigit() and 7 <= len(str(v)) <= 8:
                            pmids.add(str(v))
                        elif kl in ("pmids", "hit_pmids", "clean_pmids", "audited_pmids") and isinstance(v, list):
                            for x in v:
                                if str(x).isdigit() and 7 <= len(str(x)) <= 8:
                                    pmids.add(str(x))
                        elif kl in ("doi", "original_doi_norm") and isinstance(v, str) and v.startswith("10."):
                            dois.add(v.strip().lower())
                        else:
                            walk(v)
                elif isinstance(o, list):
                    for x in o:
                        walk(x)
            walk(obj)
        except Exception:
            pass

# Also force-include the 3 C59 trigger PMIDs & DOIs explicitly
for pm in ("37081014", "39068220", "39737995"):
    pmids.add(pm)
for d in ("10.1038/s41467-023-37809-x", "10.1038/s41467-024-50611-7", "10.1038/s41467-024-55099-9"):
    dois.add(d)

out = Path(r"d:\coding\论文审查\src\formula_rng_hunter\c73_local_prior_ids.json")
out.write_text(json.dumps({
    "scanned_local_files": scanned_files,
    "pmids": sorted(pmids),
    "dois": sorted(dois),
}, indent=2), encoding="utf-8")
print(f"Scanned {scanned_files} local report files -> {len(pmids)} unique prior PMIDs, {len(dois)} unique prior DOIs.")
