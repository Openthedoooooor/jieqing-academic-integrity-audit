from pathlib import Path

src = Path(r"d:\coding\论文审查\reports\method_M13_regression_closure\verify_m13_zero_fp_v2.py").read_text(encoding="utf-8")

# Replace directory & filenames
src = src.replace("method_M13_regression_closure", "method_M17_elite_clinical_firewall")
src = src.replace("m13_raw_candidates.json", "m17_raw_candidates.json")
src = src.replace("m13_denominators.json", "m17_denominators.json")
src = src.replace("live_status_map_m13.json", "live_status_map_m17.json")
src = src.replace("m13_raw_table_dump.txt", "m17_raw_table_dump.txt")
src = src.replace("m13_verified_audit_v2.json", "m17_verified_audit.json")
src = src.replace("Method Wave M13", "Method Wave M17")
src = src.replace("STRICT v2 0%-FP ADVERSARIAL VERIFICATION SUMMARY", "M17 STRICT 8-FILTER 0%-FP ADVERSARIAL VERIFICATION SUMMARY")

# Add 8th FP filter helper right after is_non_or_table
filter8_helper = '''
# Filter 8 (NEW IN M17): Reject C4 P-flip whenever table headers, P column header,
# caption, or footnotes indicate multiple-testing adjusted P-values (FDR / BH / Bonferroni / q-value / Holm / etc.)
ADJ_P_RE = re.compile(
    r"\\b(fdr|benjamini[\\s\\-]?hochberg|bonferroni|holm|hochberg|sidak|tukey|dunnett|q[\\s\\-]?value|q[\\s\\-]?val|"
    r"false\\s+discovery\\s+rate|adjusted\\s+p[\\s\\-]?val(?:ue)?|p[\\s\\-]?adj(?:usted)?|adj\\.?\\s*p\\b|"
    r"corrected\\s+p[\\s\\-]?val(?:ue)?|multiple[\\s\\-]?testing|multiple\\s+comparisons?\\s+(?:correction|adjustment)|"
    r"family[\\s\\-]?wise\\s+error|fwer|bh[\\s\\-]?adjusted|bh[\\s\\-]?corrected)\\b",
    re.I,
)

def is_adjusted_p_table(p_hdr, p_top_hdr, hdrs_txt, cap, foot):
    # Check exact P-column header first, then full table header/caption/foot
    if ADJ_P_RE.search(f"{p_hdr} {p_top_hdr} {hdrs_txt}"):
        return True
    # Also check caption/foot
    if ADJ_P_RE.search(f"{cap} {foot}"):
        return True
    return False
'''

src = src.replace("META_ROW_RE =", filter8_helper + "\nMETA_ROW_RE =")

# Add counter fdr_adj_p_fp inside loop
src = src.replace("wald_z_fp = 0", "wald_z_fp = 0\n        fdr_adj_p_fp = 0")

# Grab fuller caption/foot from f as well as raw_meta
src = src.replace(
    'cap = tmeta["caption"]',
    'cap = tmeta["caption"] or f.get("table_caption", "")',
)
src = src.replace(
    'foot = tmeta["foot"]',
    'foot = tmeta["foot"] or f.get("table_foot", "")',
)

# Compute is_adj_p right after wald_is_z
src = src.replace(
    "wald_is_z = is_wald_z_header(hdrs_txt)",
    'wald_is_z = is_wald_z_header(hdrs_txt)\n            is_adj_p = is_adjusted_p_table(f.get("p_hdr", ""), f.get("p_top_hdr", ""), hdrs_txt, cap, foot)',
)

# Apply Filter 8 inside clean_issues loop right after RERI filter
f8_check = '''                # Filter 8 (M17): FDR / Benjamini-Hochberg / Bonferroni / q-value adjusted P alongside unadjusted 95% CI
                if is_adj_p and ck in ("C4_ci_p_flip", "C4_wald_p_flip", "C4_z_p_flip"):
                    fdr_adj_p_fp += 1
                    continue

'''
src = src.replace(
    "# CI of B filter",
    f8_check + "                # CI of B filter",
)

# Record fp_reasons["fdr_bonferroni_adjusted_p_fp"]
src = src.replace(
    'elif wald_z_fp: fp_reasons["wald_z_corrected_fp"] += 1',
    'elif fdr_adj_p_fp: fp_reasons["fdr_bonferroni_adjusted_p_fp"] += 1\n            elif wald_z_fp: fp_reasons["wald_z_corrected_fp"] += 1',
)

# Preserve venue_tier in verified_records
src = src.replace(
    '"journal_display": f0["journal_display"],',
    '"journal_display": f0["journal_display"],\n            "venue_tier": f0.get("venue_tier", "Elite_IF10_90"),',
)

# Also add Firewall comparison (M17 vs M13 mid-tier) and Elite-only (excl BMJ Open) tests
firewall_block = '''
    # --- M17 ELITE vs M13 MID-TIER FIREWALL TESTS ---
    dt = DENOMS.get("by_tier", {})
    cn_elite_reg = dt.get("ArmA_China|Elite_IF10_90", {}).get("has_reg_block", 0)
    us_elite_reg = dt.get("ArmB_USEU|Elite_IF10_90", {}).get("has_reg_block", 0)
    cn_bmjo_reg = dt.get("ArmA_China|BMJ_Open_Control", {}).get("has_reg_block", 0)
    us_bmjo_reg = dt.get("ArmB_USEU|BMJ_Open_Control", {}).get("has_reg_block", 0)

    def count_hits_tier(arm, tier_set, vtier):
        return sum(1 for r in verified_records if r["arm"] == arm and r["bucket"] in tier_set and r.get("venue_tier") == vtier)

    # M13 Mid-Tier benchmarks (exact from method_M13_summary.json)
    m13_cn_l1, m13_cn_reg = 128, 1806
    m13_us_l1, m13_us_reg = 7, 324
    m13_cn_l12, m13_us_l12 = 214, 22

    firewall_tests = []
    def add_fw(label, a_h, a_d, b_h, b_d):
        if a_d <= 0 or b_d <= 0:
            return
        odds, p = fisher_exact([[a_h, max(0, a_d - a_h)], [b_h, max(0, b_d - b_h)]])
        ra = a_h / a_d * 100
        rb = b_h / b_d * 100
        print(f"  {label:56s}: {a_h:3d}/{a_d:4d} ({ra:5.2f}%) vs {b_h:3d}/{b_d:4d} ({rb:5.2f}%) | OR={odds:5.2f} | p={p:.4g}")
        firewall_tests.append({
            "metric": label, "a_hits": a_h, "a_denom": a_d, "a_pct": round(ra, 2),
            "b_hits": b_h, "b_denom": b_d, "b_pct": round(rb, 2),
            "odds_ratio": round(float(odds), 3) if math.isfinite(odds) else None,
            "fisher_p": float(p),
        })

    print("\\n=== SUBGROUP & M17 ELITE vs M13 MID-TIER FIREWALL FISHER TESTS ===")
    ha_el_l1 = count_hits_tier("ArmA_China", {"L1"}, "Elite_IF10_90")
    hb_el_l1 = count_hits_tier("ArmB_USEU", {"L1"}, "Elite_IF10_90")
    ha_el_l12 = count_hits_tier("ArmA_China", {"L1", "L2"}, "Elite_IF10_90")
    hb_el_l12 = count_hits_tier("ArmB_USEU", {"L1", "L2"}, "Elite_IF10_90")
    ha_bo_l1 = count_hits_tier("ArmA_China", {"L1"}, "BMJ_Open_Control")
    hb_bo_l1 = count_hits_tier("ArmB_USEU", {"L1"}, "BMJ_Open_Control")
    ha_bo_l12 = count_hits_tier("ArmA_China", {"L1", "L2"}, "BMJ_Open_Control")
    hb_bo_l12 = count_hits_tier("ArmB_USEU", {"L1", "L2"}, "BMJ_Open_Control")
    ha_all_l1 = count_hits("ArmA_China", {"L1"})
    hb_all_l1 = count_hits("ArmB_USEU", {"L1"})
    ha_all_l12 = count_hits("ArmA_China", {"L1", "L2"})
    hb_all_l12 = count_hits("ArmB_USEU", {"L1", "L2"})

    add_fw("Elite IF10-90 ONLY L1 (CN vs US/EU)", ha_el_l1, cn_elite_reg, hb_el_l1, us_elite_reg)
    add_fw("Elite IF10-90 ONLY L1+L2 (CN vs US/EU)", ha_el_l12, cn_elite_reg, hb_el_l12, us_elite_reg)
    add_fw("BMJ Open Control L1 (CN vs US/EU)", ha_bo_l1, cn_bmjo_reg, hb_bo_l1, us_bmjo_reg)
    add_fw("BMJ Open Control L1+L2 (CN vs US/EU)", ha_bo_l12, cn_bmjo_reg, hb_bo_l12, us_bmjo_reg)
    add_fw("FIREWALL CN L1: Elite IF10-90 vs M13 Mid-Tier", ha_el_l1, cn_elite_reg, m13_cn_l1, m13_cn_reg)
    add_fw("FIREWALL CN L1+L2: Elite IF10-90 vs M13 Mid-Tier", ha_el_l12, cn_elite_reg, m13_cn_l12, m13_cn_reg)
    add_fw("FIREWALL CN L1: M17 All vs M13 Mid-Tier", ha_all_l1, da["has_reg_block"], m13_cn_l1, m13_cn_reg)
    add_fw("FIREWALL CN L1+L2: M17 All vs M13 Mid-Tier", ha_all_l12, da["has_reg_block"], m13_cn_l12, m13_cn_reg)
    add_fw("FIREWALL US/EU L1: Elite IF10-90 vs M13 Mid-Tier", hb_el_l1, us_elite_reg, m13_us_l1, m13_us_reg)
    add_fw("FIREWALL US/EU L1+L2: Elite IF10-90 vs M13 Mid-Tier", hb_el_l12, us_elite_reg, m13_us_l12, m13_us_reg)
    add_fw("FIREWALL Combined L1: Elite IF10-90 vs M13 Mid-Tier", ha_el_l1 + hb_el_l1, cn_elite_reg + us_elite_reg, m13_cn_l1 + m13_us_l1, m13_cn_reg + m13_us_reg)
    add_fw("FIREWALL Combined L1+L2: Elite IF10-90 vs M13 Mid-Tier", ha_el_l12 + hb_el_l12, cn_elite_reg + us_elite_reg, m13_cn_l12 + m13_us_l12, m13_cn_reg + m13_us_reg)

    out_obj = {
        "fp_filtered": dict(fp_reasons),
        "bucket_counts": {f"{k[0]}|{k[1]}": v for k, v in sorted(bc.items())},
        "fisher_tests": fisher_results,
        "firewall_tests": firewall_tests,
        "records": verified_records,
    }'''

src = src.replace(
    '''    out_obj = {
        "fp_filtered": dict(fp_reasons),
        "bucket_counts": {f"{k[0]}|{k[1]}": v for k, v in sorted(bc.items())},
        "fisher_tests": fisher_results,
        "records": verified_records,
    }''',
    firewall_block,
)

# Also print ALL remaining CN L1s and US/EU L1s for manual inspection (elite journals should be small & clean!)
src = src.replace(
    '    # Dump ALL remaining US/EU L1s to verify 0% FP',
    '''    cn_l1 = [r for r in verified_records if r["arm"] == "ArmA_China" and r["bucket"] == "L1"]
    print(f"\\n=== REMAINING CHINA L1 COUNT: {len(cn_l1)} ===")
    for r in cn_l1:
        print(f"  {r['pmcid']} | {r['journal_key']} ({r.get('venue_tier','')}) | rows={r['n_broken_rows']} | {r['reason']} | ex={r['rows'][0]['raw_cells']} -> {r['rows'][0]['issues'][0]['detail']}")

    # Dump ALL remaining US/EU L1s to verify 0% FP''',
)

out_path = Path(r"d:\coding\论文审查\reports\method_M17_elite_clinical_firewall\verify_m17_zero_fp.py")
out_path.write_text(src, encoding="utf-8")
print(f"Wrote {out_path} ({len(src.splitlines())} lines)")
