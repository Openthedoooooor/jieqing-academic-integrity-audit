#!/usr/bin/env python3
"""Inspect the 3 Arm 2 Yan Wang papers with raw OOXML Excel findings."""
import json
from collections import Counter, defaultdict
from pathlib import Path

base = Path.home() / "audit_M25_esm_blast_w9" / "arm2_yanwang"
cands = json.loads((base / "yanwang_excel_candidates.json").read_text(encoding="utf-8"))
manifest = {m["pmcid"]: m for m in json.loads((base / "manifest_yanwang.json").read_text(encoding="utf-8"))}

by_pmc = defaultdict(list)
for c in cands:
    by_pmc[c["pmcid"]].append(c)

for pmc, items in sorted(by_pmc.items()):
    m = manifest.get(pmc, {})
    print(f"\n=== {pmc} | PMID={m.get('pmid')} | {m.get('year')} | {m.get('journal')} | role={m.get('author_role')} ===")
    print(f"Title: {m.get('title','')[:140]}")
    print(f"DOI: {m.get('doi')}")
    print(f"Inst: {m.get('institution','')[:140]}")
    print(f"Total raw flags: {len(items)} | {dict(Counter(x['detector'] for x in items))}")
    wbs = Counter(x["wb"] for x in items)
    print(f"Workbooks: {dict(wbs)}")
    # Print 2 examples per detector
    seen_det = Counter()
    for x in items:
        d = x["detector"]
        if seen_det[d] < 2:
            print(f"  [{d}] {x['wb']} | {x['sheet']} | {x['detail'][:160]}")
            seen_det[d] += 1
