#!/usr/bin/env python3
"""Export exact clean per-journal, channel, and assay denominators for M20."""
import json
from collections import Counter
from pathlib import Path

BASE = Path.home() / "audit_M20_esm_blast_w8"
manifest = json.loads((BASE / "manifest_m20.json").read_text(encoding="utf-8"))
rows = [json.loads(l) for l in (BASE / "results" / "extracted_oligos_m20.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]

pmap = {m["pmcid"]: m for m in manifest}
SKIP_ASSAYS = {"ChIP", "cloning", "genomic_other", "mutagenesis", "bisulfite"}

by_j = {}
for m in manifest:
    j = m.get("journal_key", "other")
    by_j.setdefault(j, {
        "papers_scanned": 0,
        "papers_with_oligos": set(),
        "units_extracted": 0,
        "oligos_extracted": 0,
        "oligos_testable_blasted": 0,
        "units_testable_blasted": 0,
    })
    by_j[j]["papers_scanned"] += 1

channels = Counter()
assays = Counter()
all_papers_with_oligos = set()
total_oligos = 0
total_testable_units = 0

for r in rows:
    pmc = r.get("pmcid", "")
    j = pmap.get(pmc, {}).get("journal_key", "other")
    assay = r.get("assay", "qPCR")
    ch = r.get("source_channel", "?")
    channels[ch] += 1
    assays[assay] += 1
    all_papers_with_oligos.add(pmc)
    n_oligos = sum(1 for k in ("fwd_seq", "rev_seq", "target_seq") if r.get(k))
    total_oligos += n_oligos
    testable = assay not in SKIP_ASSAYS
    if testable:
        total_testable_units += 1
    if j in by_j:
        by_j[j]["papers_with_oligos"].add(pmc)
        by_j[j]["units_extracted"] += 1
        by_j[j]["oligos_extracted"] += n_oligos
        if testable:
            by_j[j]["units_testable_blasted"] += 1
            by_j[j]["oligos_testable_blasted"] += n_oligos

out = {
    "papers_scanned": len(manifest),
    "papers_with_oligos": len(all_papers_with_oligos),
    "total_units_extracted": len(rows),
    "total_oligos_extracted": total_oligos,
    "total_testable_units": total_testable_units,
    "units_by_channel": dict(channels),
    "units_by_assay": dict(assays),
    "by_journal": {
        j: {
            "papers_scanned": v["papers_scanned"],
            "papers_with_oligos": len(v["papers_with_oligos"]),
            "units_extracted": v["units_extracted"],
            "oligos_extracted": v["oligos_extracted"],
            "units_testable_blasted": v["units_testable_blasted"],
            "oligos_testable_blasted": v["oligos_testable_blasted"],
        }
        for j, v in sorted(by_j.items())
    },
}
(BASE / "results" / "denominators_m20.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print(json.dumps(out, indent=2))
