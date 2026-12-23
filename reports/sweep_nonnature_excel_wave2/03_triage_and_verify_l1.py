#!/usr/bin/env python3
"""Stage 3: Ultra-Rigorous Triage of ALL Raw L1 Candidates across 159 Untouched Non-Nature Flagship Papers.

Ranks and categorizes EVERY `ef_l1`, `rng_l1`, `ratio`, `tail01`, `seq6`, `sym_trip` finding
so we can perform 100% manual cell-by-cell verification with ZERO false positives!
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List

RES_DIR = Path("/home/auditor/10T3/paper_audit/sweep_nonnature_excel_wave2/results")


def main() -> None:
    raw = json.loads((RES_DIR / "wave2_raw_audit.json").read_text(encoding="utf-8"))
    papers = raw["papers"]
    print("=== WAVE-2 RAW AUDIT SUMMARY ===")
    print(json.dumps(raw["summary"], indent=2, ensure_ascii=False))

    # 1. Breakdown of ALL rng_l1_findings by detector / rule / title
    rng_types = Counter()
    rng_by_paper = []
    for p in papers:
        if not p["rng_l1_findings"]:
            continue
        by_det = defaultdict(list)
        for f in p["rng_l1_findings"]:
            det = f.get("detector") or f.get("rule_id") or f.get("category") or f.get("title", "?")[:40]
            rng_types[det] += 1
            by_det[det].append(f)
        rng_by_paper.append((p, by_det))

    print("\n=== ALL rng_l1_findings BY DETECTOR ===")
    for k, v in rng_types.most_common(30):
        print(f"  {v:5d} | {k}")

    print(f"\n=== PAPERS WITH rng_l1_findings ({len(rng_by_paper)}) ===")
    for p, by_det in sorted(rng_by_paper, key=lambda x: -sum(len(v) for v in x[1].values())):
        dets_s = {k: len(v) for k, v in by_det.items()}
        print(f"  {p['pmcid']} | {p['journal'][:30]:30s} ({p['pub_year']}) | grants={p['nsfc_jieqing_grants']} | PI={p['last_author']} | {dets_s}")
        for dk, flist in by_det.items():
            f0 = flist[0]
            ev = str(f0.get("evidence") or f0.get("summary") or f0.get("details") or "")[:200]
            print(f"      [{dk}] file={f0.get('file')} sheet={f0.get('sheet')} loc={f0.get('location') or f0.get('cell_range')} :: {ev}")

    # 2. Breakdown of ALL ef_l1_findings by category (Tier 1 exact, Tier 2 constant offset, Tier 3 linear, formula mismatch, etc.)
    ef_cats = Counter()
    tier2_offset_papers = []
    tier3_linear_papers = []
    formula_mismatch_papers = []
    tier1_high_prec_papers = []

    for p in papers:
        t2, t3, fm, t1_hi = [], [], [], []
        for f in p["ef_l1_findings"]:
            cat = f.get("category", "?")
            ef_cats[cat] += 1
            ev = f.get("evidence", {}) if isinstance(f.get("evidence"), dict) else {}
            if "tier2" in cat or "offset" in cat:
                t2.append(f)
            elif "tier3" in cat or "linear" in cat:
                t3.append(f)
            elif "formula" in cat or "cached" in cat:
                fm.append(f)
            elif "tier1" in cat or "exact" in cat:
                # Filter for high-signal Tier-1 exact duplicates: decimal values (not integers/0/1/100), length >= 4, distinct headers!
                vals = ev.get("values_a") or ev.get("sample_values") or []
                ha = str(ev.get("header_a") or "").strip().lower()
                hb = str(ev.get("header_b") or "").strip().lower()
                sa = str(ev.get("sheet_a") or "")
                sb = str(ev.get("sheet_b") or "")
                # Check if values have non-trivial decimals (>=2 dec places)
                dec_vals = [x for x in vals if isinstance(x, (int, float)) and abs(x - round(x)) > 1e-4]
                if len(dec_vals) >= 3 and (ha != hb or sa != sb):
                    t1_hi.append(f)
        if t2:
            tier2_offset_papers.append((p, t2))
        if t3:
            tier3_linear_papers.append((p, t3))
        if fm:
            formula_mismatch_papers.append((p, fm))
        if t1_hi:
            tier1_high_prec_papers.append((p, t1_hi))

    print("\n=== ALL ef_l1_findings BY CATEGORY ===")
    for k, v in ef_cats.most_common(25):
        print(f"  {v:5d} | {k}")

    print(f"\n=== TIER-2 CONSTANT-OFFSET PAPERS ({len(tier2_offset_papers)}) ===")
    for p, hits in tier2_offset_papers:
        print(f"  * {p['pmcid']} | {p['journal'][:32]} ({p['pub_year']}) | grants={p['nsfc_jieqing_grants']} | PI={p['last_author']} | n={len(hits)}")
        for h in hits[:4]:
            print(f"      {h.get('category')} | {h.get('location')} | {str(h.get('summary',''))[:180]}")

    print(f"\n=== FORMULA / CACHED-VALUE MISMATCH PAPERS ({len(formula_mismatch_papers)}) ===")
    for p, hits in formula_mismatch_papers:
        print(f"  * {p['pmcid']} | {p['journal'][:32]} ({p['pub_year']}) | grants={p['nsfc_jieqing_grants']} | PI={p['last_author']} | n={len(hits)}")
        for h in hits[:4]:
            print(f"      {h.get('category')} | {h.get('location')} | {str(h.get('summary',''))[:180]}")

    print(f"\n=== TIER-3 LINEAR-SCALED PAPERS ({len(tier3_linear_papers)}) ===")
    for p, hits in tier3_linear_papers[:25]:
        print(f"  * {p['pmcid']} | {p['journal'][:32]} ({p['pub_year']}) | grants={p['nsfc_jieqing_grants']} | PI={p['last_author']} | n={len(hits)}")
        for h in hits[:3]:
            print(f"      {h.get('category')} | {h.get('location')} | {str(h.get('summary',''))[:180]}")

    print(f"\n=== HIGH-SIGNAL TIER-1 EXACT DECIMAL DUPLICATES ({len(tier1_high_prec_papers)}) ===")
    for p, hits in sorted(tier1_high_prec_papers, key=lambda x: (x[0]["journal_tier"], -len(x[1])))[:35]:
        print(f"  * {p['pmcid']} (T{p['journal_tier']}) | {p['journal'][:32]} ({p['pub_year']}) | grants={p['nsfc_jieqing_grants']} | PI={p['last_author']} | n={len(hits)}")
        for h in hits[:3]:
            print(f"      {h.get('location')} | {str(h.get('summary',''))[:190]}")

    # 3. ALL SEQ6 / SYM_TRIP / RATIO / TAIL01 hits
    print("\n=== ALL SEQ6 / SYM_TRIP / RATIO / TAIL01 HITS ===")
    for key in ("ratio_hits", "tail01_hits", "sym_trip_hits", "seq6_hits"):
        ps = [p for p in papers if p[key]]
        print(f"  [{key}] papers={len(ps)}, total={sum(len(p[key]) for p in ps)}")
        for p in ps[:25]:
            for h in p[key][:2]:
                print(f"    {p['pmcid']} ({p['journal'][:24]}, {p['pub_year']}) | {h}")


if __name__ == "__main__":
    main()
