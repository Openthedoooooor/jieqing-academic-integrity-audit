#!/usr/bin/env python3
"""
Team C37 Step 4A: Dump structured triage of EVERY candidate finding across all 26 NEW C37 papers (144 workbooks) + 7 GEO matrices
so we can perform 100% manual cell-by-cell raw XML/openpyxl verification with ZERO false positives!
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_sweep_results.json").read_text(encoding="utf-8"))

META = {}
for lab, plist in S1["lab_papers"].items():
    for p in plist:
        META[str(p["pmid"])] = p

print("=== 1. CROSS-PAPER EXACT FLOAT BLOCK MATCHES ===")
for cm in S3.get("cross_paper_matches", []):
    print(" ", cm)

print("\n=== 2. GEO SEQUENCING_RNG_DETECTOR AUDIT (7 MATRICES) ===")
for g in S3.get("geo_audit", []):
    fs = g.get("findings", [])
    print(f"  {g['file']} ({g.get('size_kb',0)} KB): findings={len(fs)} err={g.get('err','')}")
    for f in fs[:5]:
        print(f"    [{f.get('severity')}] {f.get('detector')} @ {f.get('location')}: {f.get('summary','')[:160]}")

print("\n=== 3. ALL FRH_L1, FRH_L2, AND C37-D1..D4 FINDINGS BY LAB & PMID ===")
by_paper = defaultdict(list)
for r in S3["records"]:
    by_paper[(r["lab"], r["pmid"])].append(r)

for (lab, pmid), recs in sorted(by_paper.items()):
    m = META.get(pmid, {})
    frh_l1 = [(r["file"], f) for r in recs for f in r.get("frh_l1", [])]
    frh_l2 = [(r["file"], f) for r in recs for f in r.get("frh_l2", [])]
    c37_all = []
    for r in recs:
        c = r.get("c37", {})
        for k in ("d1_mean_sem_lock", "d2_rounded_affine", "d3_permuted_shift", "d4_clinical_arith_lockstep"):
            for item in c.get(k, []):
                c37_all.append((r["file"], k, item))
    ve_all = [(r["file"], h) for r in recs for h in r.get("ve_hits", [])]
    ve_cats = Counter(h.get("category", h.get("type", "?")) for _, h in ve_all)

    if not (frh_l1 or frh_l2 or c37_all or ve_all):
        print(f"\n  [ZERO-SIGNAL CLEAN] {lab} | PMID={pmid} ({m.get('year')} {m.get('journal_iso')}) PIs={m.get('matched_pi')} | {len(recs)} xlsx")
        continue

    print(f"\n==================================================================")
    print(f"  {lab} | PMID={pmid} ({m.get('year')} {m.get('journal_iso')}) DOI={m.get('doi')} | PIs={m.get('matched_pi')} | {len(recs)} xlsx")
    print(f"  Title: {m.get('title','')[:110]}")
    print(f"  FRH_L1={len(frh_l1)} | FRH_L2={len(frh_l2)} | C37={len(c37_all)} | VE={len(ve_all)} {dict(ve_cats)}")

    # Print FRH_L1 grouped by detector!
    if frh_l1:
        det_cnt = Counter(f.get("detector") for _, f in frh_l1)
        print(f"  [FRH_L1 detectors]: {dict(det_cnt)}")
        seen_det = Counter()
        for fn, f in frh_l1:
            d = f.get("detector")
            seen_det[d] += 1
            if seen_det[d] <= 5:
                print(f"    L1 {fn} :: {d} @ {f.get('sheet','')} {f.get('location','')}: {f.get('summary','')[:180]}")

    if frh_l2:
        det_cnt = Counter(f.get("detector") for _, f in frh_l2)
        print(f"  [FRH_L2 detectors]: {dict(det_cnt)}")
        seen_det = Counter()
        for fn, f in frh_l2:
            d = f.get("detector")
            seen_det[d] += 1
            if seen_det[d] <= 4:
                print(f"    L2 {fn} :: {d} @ {f.get('sheet','')} {f.get('location','')}: {f.get('summary','')[:180]}")

    if c37_all:
        c_cnt = Counter(k for _, k, _ in c37_all)
        print(f"  [C37 detectors]: {dict(c_cnt)}")
        seen_c = Counter()
        for fn, k, item in c37_all:
            seen_c[k] += 1
            if seen_c[k] <= 5:
                print(f"    C37 {fn} :: {k}: {str(item)[:200]}")

    # Print top non-trivial VE hits (Tier 1/2/3/cache, ignoring tiny 3-cell duplicates)
    interesting_ve = []
    for fn, h in ve_all:
        cat = str(h.get("category", "")).lower()
        t = str(h.get("title", h.get("summary", "")))
        if "tier1" in cat or "tier2" in cat or "tier3" in cat or "cache" in cat or "override" in cat or "hidden" in cat:
            interesting_ve.append((fn, cat, t))
    if interesting_ve:
        print(f"  [VE top samples ({len(interesting_ve)} total)]:")
        for fn, cat, t in interesting_ve[:8]:
            print(f"    VE {fn} :: {cat} | {t[:160]}")
