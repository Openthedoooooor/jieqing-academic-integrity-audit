"""
Step 5 Forensic Candidate Triage & Raw-Cell / Curve Inspection Tool for Cluster C8.
Reads audit_results/c8_raw_forensic_candidates.json and generates structured, high-signal
dossiers for EVERY candidate paper & anomaly so we can manually inspect raw XML/openpyxl
cells, headers, formulas, and manuscript text before admitting ANY finding to verified_new_hits.csv.
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs")
DATA = json.load(open(OUT / "audit_results" / "c8_raw_forensic_candidates.json", encoding="utf-8"))

print("=== OVERALL LAB SUMMARY ===")
for lid, st in DATA["summary_by_lab"].items():
    print(f"\n[{lid}]")
    for k, v in st.items():
        print(f"  {k}: {v}")

print("\n=== CROSS-PAPER EXCEL CANDIDATES ===")
for lid, hits in DATA["cross_paper_excel"].items():
    print(f"\n[{lid}] total cross-paper Excel candidates = {len(hits)}")
    # Group by (paper_a, paper_b)
    by_pair = defaultdict(list)
    for h in hits:
        by_pair[(h["paper_a"], h["doi_a"], h["paper_b"], h["doi_b"])].append(h)
    for (pa, da, pb, db), lst in sorted(by_pair.items(), key=lambda kv: -len(kv[1]))[:25]:
        print(f"  PAIR {pa} ({da}) <-> {pb} ({db}) | n_matches={len(lst)}")
        for ex in lst[:3]:
            print(f"    type={ex['match_type']} len={ex['length']} off={ex.get('offset', 0)} | A={ex['loc_a']} ({ex['header_a']}) | B={ex['loc_b']} ({ex['header_b']})")
            print(f"      valsA={ex['vals_a'][:6]} | valsB={ex['vals_b'][:6]}")

print("\n=== PER-PAPER CANDIDATE BREAKDOWN ===")
for pr in DATA["paper_results"]:
    n_ex = len(pr["excel_l1_l2"])
    n_rng = len(pr["ooxml_rng"])
    n_com = len(pr["ooxml_comments"])
    n_rat = len(pr["ratio_hits"])
    n_jit = len(pr["jitter_hits"])
    n_vec = len(pr["vector_l1_l2"])
    n_sc = len(pr["statcheck_l1_l2"])
    if (n_ex + n_rng + n_com + n_rat + n_jit + n_vec + n_sc) == 0:
        continue
    cats_ex = Counter(f["category"] for f in pr["excel_l1_l2"])
    cats_vec = Counter(f["category"] for f in pr["vector_l1_l2"])
    print(f"\n[{pr['lab_id']}] {pr['paper_key']} ({pr['pub_year']}) DOI={pr['doi']} erratum={pr['has_erratum']} | {pr['journal']}")
    print(f"  title: {pr['title'][:110]}")
    print(f"  xlsx={len(pr['xlsx_audited'])} pdf={len(pr['pdf_audited'])} | ex={n_ex} {dict(cats_ex)} | rng={n_rng} com={n_com} rat={n_rat} jit={n_jit} | vec={n_vec} {dict(cats_vec)} | sc={n_sc}")
    # Show RNG & comments immediately (always high-priority!)
    for x in pr["ooxml_rng"][:5]:
        print(f"    [RNG] {x}")
    for x in pr["ooxml_comments"][:5]:
        print(f"    [COMMENT] {x}")
    # Show ratio & jitter top examples
    for x in pr["ratio_hits"][:3]:
        print(f"    [RATIO] n={x['n']} k={x['ratio_k']} | {x['loc_a']} ({x['header_a']}) vs {x['loc_b']} ({x['header_b']}) | A={x['vals_a'][:5]} B={x['vals_b'][:5]}")
    for x in pr["jitter_hits"][:3]:
        print(f"    [JITTER] n={x['n']} r={x['pearson_r']} shift={x['mean_shift']} maxjit={x['max_jitter']} | {x['loc_a']} ({x['header_a']}) vs {x['loc_b']} ({x['header_b']}) | deltas={x['deltas'][:6]}")
    # Show statcheck hits
    for x in pr["statcheck_l1_l2"][:5]:
        print(f"    [STATCHECK] dec_err={x.get('decision_error')} raw={x.get('raw_match')} rep={x.get('p_reported')} recomp={x.get('p_recomputed'):.5f} | ctx={x.get('context','')[:100]}")
    # Show vector L1/L2 hits
    for f in pr["vector_l1_l2"][:6]:
        print(f"    [VECTOR {f['tier']}] {f['category']} | {f['title']} | plot={f.get('evidence_plot')}")
    # Show top Excel L1/L2 hits prioritized by: formula_mismatch, hidden_sheet, Tier-2 offset, Tier-3 linear, then Tier-1 exact
    prio = sorted(
        pr["excel_l1_l2"],
        key=lambda f: (
            0 if "formula" in f["category"] else
            1 if "offset" in f["category"] else
            2 if "linear" in f["category"] else
            3 if "hidden" in f["category"] else 4,
            0 if f["tier"] == "L1" else 1,
        )
    )
    shown = 0
    seen_c = Counter()
    for f in prio:
        c = f["category"]
        if seen_c[c] >= 4:
            continue
        seen_c[c] += 1
        shown += 1
        print(f"    [EXCEL {f['tier']}] {c} | {f['title']}")
        m = f.get("metrics", {})
        loc = f.get("location", {})
        print(f"       loc={str(loc)[:220]}")
        if shown >= 12:
            break
