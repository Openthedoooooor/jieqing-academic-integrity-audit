from pathlib import Path

src = Path(r"d:\coding\论文审查\reports\method_M13_regression_closure\m13_scan.py").read_text(encoding="utf-8")
src = src.replace("audit_M13_regression_closure", "audit_M17_elite_clinical_firewall")
src = src.replace("m13_raw_candidates.json", "m17_raw_candidates.json")
src = src.replace("m13_denominators.json", "m17_denominators.json")
src = src.replace("m13_per_paper.json", "m17_per_paper.json")
src = src.replace("Method Wave M13", "Method Wave M17")

# Expand for Poisson / IRR / RR / PR regression tables
src = src.replace(
    r'r"\b(a?or|a?hr|rr|irr|odds\s*ratio|hazard\s*ratio)\b"',
    r'r"\b(a?or|a?hr|a?rr|a?irr|a?pr|odds\s*ratio|hazard\s*ratio|rate\s*ratio|incidence\s*rate\s*ratio|risk\s*ratio|relative\s*risk|prevalence\s*ratio)\b"',
)
src = src.replace(
    r'r"\bexp\s*\(\s*[bβ]\s*\)|\b(a?or|a?hr|odds\s*ratio|hazard\s*ratio)\b"',
    r'r"\bexp\s*\(\s*[bβ]\s*\)|\b(a?or|a?hr|a?rr|a?irr|a?pr|odds\s*ratio|hazard\s*ratio|rate\s*ratio|incidence\s*rate\s*ratio|risk\s*ratio|relative\s*risk|prevalence\s*ratio)\b"',
)
src = src.replace(
    r'r"^p$|^p[\s\-]?value$|^sig\.?$|^pr\s*\(\s*>\s*\|z\|\s*\)$|\bp[\s\-]?val\b|^p\s*\("',
    r'r"^p$|^p[\s\-]?value$|^q[\s\-]?value$|^fdr$|^adj\.?\s*p|^p[\s\-]?adj|^corrected\s*p|^sig\.?$|^pr\s*\(\s*>\s*\|z\|\s*\)$|\bp[\s\-]?val\b|^p\s*\("',
)
src = src.replace(
    r'r"(logistic\s+regression|cox\s+(?:proportional\s+hazards?|regression)|"',
    r'r"(logistic\s+regression|cox\s+(?:proportional\s+hazards?|regression)|poisson\s+regression|modified\s+poisson|log[\s\-]?binomial|negative\s+binomial|"',
)

# Capture fuller caption/foot & P column headers for 8th FP filter (FDR/Bonferroni/q-value)
src = src.replace('"table_caption": caption[:220],', '"table_caption": caption[:600],')
src = src.replace('"table_foot": foot[:200],', '"table_foot": foot[:600],')
src = src.replace(
    '"journal_display": meta["journal_display"],',
    '"journal_display": meta["journal_display"],\n                        "venue_tier": meta.get("venue_tier", "Elite_IF10_90"),',
)
src = src.replace(
    '"journal_key": jkey,\n        "year": year,',
    '"journal_key": jkey,\n        "journal_display": meta.get("journal_display", jkey),\n        "venue_tier": meta.get("venue_tier", "Elite_IF10_90"),\n        "year": year,',
)
src = src.replace(
    '"block_roles": b_cols,',
    '"block_roles": b_cols,\n                        "p_hdr": (low_hdr[b_cols["P"]] if "P" in b_cols and b_cols["P"] < len(low_hdr) else ""),\n                        "p_top_hdr": (top_hdr[b_cols["P"]] if "P" in b_cols and b_cols["P"] < len(top_hdr) else ""),',
)

# Add venue_tier denominator aggregation
src = src.replace("denom_by_year = {}", "denom_by_year = {}\n    denom_by_tier = {}")
src = src.replace(
    '''(denom_by_year, f"{p['arm']}|{p['year']}"),''',
    '''(denom_by_year, f"{p['arm']}|{p['year']}"),\n            (denom_by_tier, f"{p['arm']}|{p.get('venue_tier','Elite_IF10_90')}"),''',
)
src = src.replace(
    '"by_year": denom_by_year,',
    '"by_year": denom_by_year,\n        "by_tier": denom_by_tier,',
)

out_path = Path(r"d:\coding\论文审查\reports\method_M17_elite_clinical_firewall\m17_scan.py")
out_path.write_text(src, encoding="utf-8")
print(f"Wrote {out_path} ({len(src.splitlines())} lines)")
