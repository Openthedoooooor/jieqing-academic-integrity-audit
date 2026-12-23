#!/usr/bin/env python3
"""
Team C59 Step 4A: Structured Triage of ALL Candidates Across Hub A, Hub B, and Hub C (48 papers / 151 workbooks)
for 100% Manual Cell-by-Cell Raw-XML Verification (Zero False Positives!).
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S1 = json.loads((OUT_DIR / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c59_sweep_results.json").read_text(encoding="utf-8"))

META = {str(p["pmid"]): p for plist in S1["hub_papers"].values() for p in plist}

print("=== 1. CROSS-PAPER MATCHES, STATCHECK, GEO ===")
print("  Cross-paper matches:", len(S3.get("cross_paper_matches", [])))
for cm in S3.get("cross_paper_matches", [])[:10]:
    print("   ", cm)
print("  Statcheck:", S3.get("statcheck", {}))
print("  GEO audit:", S3.get("geo_audit", []))

print("\n=== 2. PER-HUB & PER-PAPER TRIAGE ===")
by_paper = defaultdict(list)
for r in S3["records"]:
    by_paper[(r["hub"], r["pmid"])].append(r)

for (hub, pmid), recs in sorted(by_paper.items()):
    m = META.get(pmid, {})
    frh_l1 = [(r["file"], f) for r in recs for f in r.get("frh_l1", [])]
    frh_l2 = [(r["file"], f) for r in recs for f in r.get("frh_l2", [])]
    c59_all = [(r["file"], k, it) for r in recs for k in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d4_clinical_arith_lockstep") for it in r.get("c59", {}).get(k, [])]
    ve_all = [(r["file"], h) for r in recs for h in r.get("ve_hits", [])]
    ve_cats = Counter(h.get("category", "?") for _, h in ve_all)

    # Check if any interesting non-trivial hits exist
    if not (frh_l1 or frh_l2 or c59_all or ve_all):
        print(f"  [ZERO-SIGNAL CLEAN] {hub:34s} | PMID={pmid} ({m.get('year')} {m.get('journal_iso')}) [{m.get('sublab','')}] | {len(recs)} xlsx")
        continue

    print(f"\n==================================================================")
    print(f"  {hub} | PMID={pmid} ({m.get('year')} {m.get('journal_iso')}) DOI={m.get('doi')} | Sublab={m.get('sublab')} | {len(recs)} xlsx")
    print(f"  Title: {m.get('title','')[:115]}")
    print(f"  FRH_L1={len(frh_l1)} | FRH_L2={len(frh_l2)} | C59={len(c59_all)} | VE={len(ve_all)} {dict(ve_cats)}")
    if frh_l1:
        print(f"  [FRH_L1]: {dict(Counter(f.get('detector') for _, f in frh_l1))}")
        sc = Counter()
        for fn, f in frh_l1:
            d = f.get("detector"); sc[d] += 1
            if sc[d] <= 5:
                print(f"    L1 {fn} :: {d} @ {f.get('sheet','')} {f.get('location','')}: {f.get('summary','')[:180]}")
    if frh_l2:
        print(f"  [FRH_L2]: {dict(Counter(f.get('detector') for _, f in frh_l2))}")
        sc = Counter()
        for fn, f in frh_l2:
            d = f.get("detector"); sc[d] += 1
            if sc[d] <= 3:
                print(f"    L2 {fn} :: {d} @ {f.get('sheet','')} {f.get('location','')}: {f.get('summary','')[:180]}")
    if c59_all:
        print(f"  [C59]: {dict(Counter(k for _, k, _ in c59_all))}")
        sc = Counter()
        for fn, k, it in c59_all:
            sc[k] += 1
            if sc[k] <= 4:
                print(f"    C59 {fn} :: {k}: {str(it)[:190]}")
    if ve_all:
        print(f"  [VE top samples ({len(ve_all)} total)]:")
        for fn, h in ve_all[:8]:
            print(f"    VE {fn} :: {h.get('category','')} | {str(h.get('title', h.get('summary','')))[:165]}")
