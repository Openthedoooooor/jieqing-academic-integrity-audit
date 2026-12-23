#!/usr/bin/env python3
"""Cluster C45 Candidate Triage Script: prints EVERY non-trivial Excel, statcheck, ICLAC,
and missing-GEO/BioProject lead across all 6 pools for strict manual cell-by-cell verification."""
import json
from collections import defaultdict
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C45_ibp_pku_tierA")


def main():
    p1 = json.loads((BASE / "c45_phase1_portfolio.json").read_text())
    p2 = json.loads((BASE / "c45_phase2_audit_complete.json").read_text())
    prs = p2["paper_results"]

    print("=== 1. PER-LAB AUDIT COVERAGE ===")
    for lab in p1["lab_portfolios"].keys():
        lrs = [r for r in prs if r["lab_id"] == lab]
        n_x = sum(1 for r in lrs if r["xlsx_audited"])
        n_xf = sum(len(r["xlsx_audited"]) for r in lrs)
        n_xml = sum(1 for r in lrs if r["xml_audited"])
        print(f"  {lab:32s} | papers={len(lrs):3d} | xlsx_papers={n_x:2d} ({n_xf:3d} files) | xml={n_xml:3d}")

    print("\n=== 2. HIGH-SIGNAL v1.3 EXTENSIONS (RNG, COMMENTS, HIDDEN, TAIL-LOCK, MOD1-KEYBOARD, MIDPOINT-CV, SEQ6, HORIZ) ===")
    for r in prs:
        v = r.get("v13_extensions")
        if not v:
            continue
        interesting = []
        for k in ("rng_formulas", "hidden_sheets", "comments", "seq6_hits", "taillock_01_hits", "mod1_keyboard_hits", "midpoint_cv_hits", "horiz_exact_offset", "cross_wb_exact_blocks"):
            arr = v.get(k) or []
            if arr:
                interesting.append((k, arr))
        if interesting:
            print(f"\n  [{r['lab_id'][:14]}] PMID {r['pmid']} ({r['pub_year']} {r['journal']}) | {r['first_author']} / {r['last_author']} | Err={r['has_erratum']}")
            for k, arr in interesting:
                print(f"    {k} (n={len(arr)}):")
                for item in arr[:5]:
                    print("     ", item)

    print("\n=== 3. CORE EXCEL FINDINGS (TIER 2 OFFSET, TIER 3 LINEAR, TIER 1 >=2DP, FORMULA OVERRIDE) ===")
    for r in prs:
        cfs = r.get("core_findings_top") or []
        good = []
        for cf in cfs:
            cat = cf.get("category", "")
            m = cf.get("metrics") or {}
            if cat in ("excel_tier2_offset_duplicate", "excel_tier3_linear_duplicate", "excel_formula_override", "excel_formula_cache_mismatch", "excel_hidden_sheet"):
                good.append(cf)
            elif cat == "excel_tier1_exact_duplicate":
                # Keep >=2 decimal places or length >= 8
                if m.get("max_decimal_places", 0) >= 2 or m.get("length", 0) >= 8:
                    good.append(cf)
        if good:
            print(f"\n  [{r['lab_id'][:14]}] PMID {r['pmid']} ({r['pub_year']} {r['journal']}) | {r['first_author']} / {r['last_author']} (total_core={r['core_findings_count']})")
            for cf in good[:8]:
                print(f"    [{cf.get('tier')}] {cf.get('category')}: {cf.get('title')} | ev={str(cf.get('evidence'))[:180]}")

    print("\n=== 4. STATCHECK DECISION ERRORS & HIGH-INCONSISTENCY XMLs ===")
    for r in prs:
        xf = r.get("xml_forensics")
        if not xf:
            continue
        if xf.get("statcheck_decision_errors_count", 0) > 0 or xf.get("statcheck_inconsistent_count", 0) >= 4:
            print(f"  [{r['lab_id'][:14]}] PMID {r['pmid']} ({r['pub_year']} {r['journal']}) | total={xf['statcheck_total']} incons={xf['statcheck_inconsistent_count']} DEC_ERR={xf['statcheck_decision_errors_count']}")
            for d in xf.get("statcheck_decision_errors", []):
                print("    DEC_ERR:", d.get("raw_match"), "recomp_p=", d.get("p_recomputed"), "| ctx=", str(d.get("context"))[:140])

    print("\n=== 5. ICLAC MISIDENTIFIED CELL LINE HITS (BODY TEXT ONLY) ===")
    for r in prs:
        xf = r.get("xml_forensics")
        if xf and xf.get("iclac_hits"):
            print(f"  [{r['lab_id'][:14]}] PMID {r['pmid']} ({r['pub_year']} {r['journal']}) | {r['first_author']} / {r['last_author']}")
            for ih in xf["iclac_hits"]:
                print(f"    ICLAC: {ih['line']} | ...{ih['context']}...")

    print("\n=== 6. MISSING / PRIVATE GEO OR BIOPROJECT ACCESSIONS ===")
    gse_st = p2.get("gse_live_status", {})
    prj_st = p2.get("prjna_live_status", {})
    bad_gse = {k for k, v in gse_st.items() if v != "LIVE"}
    bad_prj = {k for k, v in prj_st.items() if v != "LIVE"}
    print(f"  GEO: {len(gse_st)-len(bad_gse)}/{len(gse_st)} LIVE (not_found={len(bad_gse)})")
    print(f"  BioProject: {len(prj_st)-len(bad_prj)}/{len(prj_st)} LIVE (not_found={len(bad_prj)})")
    for r in prs:
        xf = r.get("xml_forensics") or {}
        bg = [g for g in xf.get("gse_ids", []) if g in bad_gse]
        bp = [p for p in xf.get("prjna_ids", []) if p in bad_prj]
        if bg or bp:
            print(f"    [{r['lab_id'][:14]}] PMID {r['pmid']} ({r['pub_year']} {r['journal']}): missing_GSE={bg} missing_PRJNA={bp}")


if __name__ == "__main__":
    main()
