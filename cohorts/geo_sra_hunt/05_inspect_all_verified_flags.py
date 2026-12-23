#!/usr/bin/env python3
"""Inspect GSE260684 (matrix #60) in full forensic detail + print all 8 flagged matrices and all L2 BioProject/GEO details."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

BASE = Path(r"d:\coding\论文审查\cohorts\geo_sra_hunt")
w1 = json.loads((BASE / "wave1_matrix_forensics.json").read_text(encoding="utf-8"))
s4c = json.loads((BASE / "stage4c_sra_and_embargo_verification.json").read_text(encoding="utf-8"))
s4d = json.loads((BASE / "stage4d_bioproject_verdicts.json").read_text(encoding="utf-8"))
s4e = json.loads((BASE / "stage4e_umbrella_check.json").read_text(encoding="utf-8"))

print("=== ALL 8 FLAGGED MATRICES (out of 60) ===")
for m in w1["matrix_audits"]:
    if m.get("flags"):
        p0 = m["papers"][0] if m.get("papers") else {}
        print(f"\n* {m['gse']} | {m['filename']} | {m['load_meta']['n_genes']}g x {m['load_meta']['n_samples']}s | {m['scale_info']['scale']} | flags={m['flags']}")
        print(f"  Paper: PMID={p0.get('pmid')} DOI={p0.get('doi')} {p0.get('journal')} ({p0.get('pub_year')}) grants={p0.get('jieqing_grants')} PI={p0.get('pi_last_author')}")
        print(f"  Title: {p0.get('title')}")
        if m["pairwise_audit"]["near_duplicate_pairs"]:
            print(f"  Near dup pairs: {m['pairwise_audit']['near_duplicate_pairs'][:6]}")
        if m["excel_date_genes"]["corrupted_count"] > 0:
            print(f"  Excel date genes ({m['excel_date_genes']['corrupted_count']}): {m['excel_date_genes']['unique_corrupted_symbols'][:15]}")
        if m.get("raw_count_non_int_flag"):
            print(f"  Raw count non-int: frac_int={m['scale_info']['frac_integer_nonzero']}, cols={m['load_meta']['sample_cols']}")

print("\n=== ALL CANDIDATE L2 GEO EMBARGOES ===")
for g in s4c["geo_embargo_flags_enriched"]:
    p0 = g["papers"][0]
    print(f"\n* {g['accession']} | {g['issue']} | age={g['paper_age_months']}mo | private_until={g.get('private_until')}")
    print(f"  PMID={p0['pmid']} DOI={p0['doi']} {p0['journal']} ({p0['pub_date']}) grants={p0['jieqing_grants']} PI={p0['pi_last_author']}")
    print(f"  Title: {p0['title']}")
    print(f"  All authors: {[a['name'] for a in g.get('full_authors',[])]}")

print("\n=== ALL CANDIDATE L2 BIOPROJECTS (AFTER UMBRELLA CHECK) ===")
e_map = {r["accession"]: r for r in s4e}
for r in s4d:
    acc = r["accession"]
    if acc not in e_map:
        continue
    eu = e_map[acc]
    if eu.get("elink_counts", {}).get("sra", 0) > 0 or eu.get("ena_xml_status") == 200 or acc == "PRJEB89768":
        continue
    print(f"\n* {acc} | {r['verdict']} | age={r['paper_age_months']}mo | bp_summary={r.get('bp_summary')}")
    print(f"  PMID={r['pmid']} DOI={r['doi']} {r['journal']} ({r['pub_date']}) grants={r['jieqing_grants']} PI={r['pi_last_author']}")
    print(f"  Title: {r['title']}")
    print(f"  Context ({r['source']}): {r['context']}")
    print(f"  Authors: {[a['name'] for a in r.get('full_authors',[])]}")
