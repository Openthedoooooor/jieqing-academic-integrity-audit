#!/usr/bin/env python3
"""
Build ALL required Method Wave M13 deliverables:
  - verified_new_hits.csv                (China LIVE UNRETRACTED L1/L2 ONLY)
  - international_control_hits_m13.csv   (US/EU LIVE UNRETRACTED L1/L2 ONLY - QUARANTINED)
  - per_hub_stats.csv                    (100% exact clean denominators by Arm, Journal, Year)
  - method_M13_summary.json              (summary + zero-overlap + quarantine assertions)
  - method_M13_report.md
  - method_M13_report.html               (standalone, zero-CDN, inline SVG charts)
"""
import csv
import html
import json
from collections import Counter
from pathlib import Path

D = Path(r"d:\coding\论文审查\reports\method_M13_regression_closure")
V2 = json.loads((D / "m13_verified_audit_v2.json").read_text(encoding="utf-8"))
DENOMS = json.loads((D / "m13_denominators.json").read_text(encoding="utf-8"))
EXCL = json.loads((D / "exclusions_local_m13.json").read_text(encoding="utf-8"))

records = V2["records"]
cn_live = [r for r in records if r["arm"] == "ArmA_China" and r["bucket"] in ("L1", "L2")]
us_live = [r for r in records if r["arm"] == "ArmB_USEU" and r["bucket"] in ("L1", "L2")]
segregated = [r for r in records if r["bucket"].startswith("SEGREGATED_")]

# Assert strict quarantine: zero cross-arm overlap
assert all(r["arm"] == "ArmA_China" for r in cn_live), "CONTAMINATION in cn_live!"
assert all(r["arm"] == "ArmB_USEU" for r in us_live), "CONTAMINATION in us_live!"
assert not ({r["pmcid"] for r in cn_live} & {r["pmcid"] for r in us_live}), "PMCID overlap CN vs USEU!"

# Assert zero overlap with local exclusions
ex_pmids = set(EXCL.get("pmids", []))
ex_pmcids = set(EXCL.get("pmcids", []))
ex_dois = {x.lower() for x in EXCL.get("dois", [])}
for r in cn_live + us_live:
    assert r["pmcid"] not in ex_pmcids, f"Overlap PMCID {r['pmcid']}"
    if r["pmid"]: assert r["pmid"] not in ex_pmids, f"Overlap PMID {r['pmid']}"
    if r["doi"]: assert r["doi"].lower() not in ex_dois, f"Overlap DOI {r['doi']}"

# Sort L1 first, then by n_broken_rows & max_ratio
cn_live.sort(key=lambda r: (r["tier"] != "L1", -r["n_broken_rows"], -r["max_ratio"]))
us_live.sort(key=lambda r: (r["tier"] != "L1", -r["n_broken_rows"], -r["max_ratio"]))

def summarize_record(r):
    top_issues = []
    for row in r["rows"][:3]:
        iss0 = row["issues"][0]
        top_issues.append(f"[{row['table_label']}] {row['variable'][:35]}: {iss0['detail']}")
    return " ; ".join(top_issues)[:450]

CSV_COLS = [
    "tier", "modality", "pmid", "pmcid", "doi", "year", "journal",
    "pi_name", "institution", "author_role", "n_broken_rows", "max_ratio",
    "checks", "reason", "live_status", "summary_zh_or_en",
]

def write_hits_csv(path, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLS)
        w.writeheader()
        for r in rows:
            w.writerow({
                "tier": r["tier"],
                "modality": "M13_regression_4way_closure",
                "pmid": r["pmid"],
                "pmcid": r["pmcid"],
                "doi": r["doi"],
                "year": r["year"],
                "journal": r["journal_display"],
                "pi_name": "",
                "institution": r["institution"],
                "author_role": "institutional_affiliation",
                "n_broken_rows": r["n_broken_rows"],
                "max_ratio": r["max_ratio"],
                "checks": "|".join(r["checks"]),
                "reason": r["reason"],
                "live_status": r["live_status"],
                "summary_zh_or_en": summarize_record(r),
            })

write_hits_csv(D / "verified_new_hits.csv", cn_live)
write_hits_csv(D / "international_control_hits_m13.csv", us_live)

# Build per_hub_stats.csv (Arm, Dimension, Key, exact denominators, L1, L2, rates)
hit_counts_j = Counter((r["arm"], r["journal_key"], r["tier"]) for r in cn_live + us_live)
hit_counts_y = Counter((r["arm"], str(r["year"]), r["tier"]) for r in cn_live + us_live)
hit_counts_a = Counter((r["arm"], r["tier"]) for r in cn_live + us_live)

hub_rows = []
for arm, dm in sorted(DENOMS["by_arm"].items()):
    l1 = hit_counts_a[(arm, "L1")]
    l2 = hit_counts_a[(arm, "L2")]
    tot = dm["total"]
    rb = dm["has_reg_block"]
    hub_rows.append({
        "dimension": "ARM", "arm": arm, "hub_key": arm,
        "total_audited": tot, "has_reg_block": rb,
        "has_B_OR": dm["has_B_OR"], "has_B_SE_Wald": dm["has_B_SE_Wald"], "has_B_SE_z": dm["has_B_SE_z"],
        "has_OR_CI": dm["has_OR_CI"], "has_B_SE_CI": dm["has_B_SE_CI"], "has_CI_P": dm["has_CI_P"], "has_Wald_P": dm["has_Wald_P"],
        "l1_hits": l1, "l2_hits": l2, "total_hits": l1 + l2,
        "clean_reg_block": rb - l1 - l2,
        "l1_pct_of_reg": round(100 * l1 / rb, 2) if rb else 0.0,
        "l12_pct_of_reg": round(100 * (l1 + l2) / rb, 2) if rb else 0.0,
        "l1_pct_of_total": round(100 * l1 / tot, 2) if tot else 0.0,
    })

for key, dm in sorted(DENOMS["by_journal"].items()):
    arm, jkey = key.split("|", 1)
    l1 = hit_counts_j[(arm, jkey, "L1")]
    l2 = hit_counts_j[(arm, jkey, "L2")]
    tot = dm["total"]
    rb = dm["has_reg_block"]
    hub_rows.append({
        "dimension": "JOURNAL", "arm": arm, "hub_key": jkey,
        "total_audited": tot, "has_reg_block": rb,
        "has_B_OR": dm["has_B_OR"], "has_B_SE_Wald": dm["has_B_SE_Wald"], "has_B_SE_z": dm["has_B_SE_z"],
        "has_OR_CI": dm["has_OR_CI"], "has_B_SE_CI": dm["has_B_SE_CI"], "has_CI_P": dm["has_CI_P"], "has_Wald_P": dm["has_Wald_P"],
        "l1_hits": l1, "l2_hits": l2, "total_hits": l1 + l2,
        "clean_reg_block": rb - l1 - l2,
        "l1_pct_of_reg": round(100 * l1 / rb, 2) if rb else 0.0,
        "l12_pct_of_reg": round(100 * (l1 + l2) / rb, 2) if rb else 0.0,
        "l1_pct_of_total": round(100 * l1 / tot, 2) if tot else 0.0,
    })

for key, dm in sorted(DENOMS["by_year"].items()):
    arm, yr = key.split("|", 1)
    l1 = hit_counts_y[(arm, yr, "L1")]
    l2 = hit_counts_y[(arm, yr, "L2")]
    tot = dm["total"]
    rb = dm["has_reg_block"]
    hub_rows.append({
        "dimension": "YEAR", "arm": arm, "hub_key": yr,
        "total_audited": tot, "has_reg_block": rb,
        "has_B_OR": dm["has_B_OR"], "has_B_SE_Wald": dm["has_B_SE_Wald"], "has_B_SE_z": dm["has_B_SE_z"],
        "has_OR_CI": dm["has_OR_CI"], "has_B_SE_CI": dm["has_B_SE_CI"], "has_CI_P": dm["has_CI_P"], "has_Wald_P": dm["has_Wald_P"],
        "l1_hits": l1, "l2_hits": l2, "total_hits": l1 + l2,
        "clean_reg_block": rb - l1 - l2,
        "l1_pct_of_reg": round(100 * l1 / rb, 2) if rb else 0.0,
        "l12_pct_of_reg": round(100 * (l1 + l2) / rb, 2) if rb else 0.0,
        "l1_pct_of_total": round(100 * l1 / tot, 2) if tot else 0.0,
    })

with open(D / "per_hub_stats.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(hub_rows[0].keys()))
    w.writeheader()
    w.writerows(hub_rows)

# Build summary JSON
cn_l1 = [r for r in cn_live if r["tier"] == "L1"]
cn_l2 = [r for r in cn_live if r["tier"] == "L2"]
us_l1 = [r for r in us_live if r["tier"] == "L1"]
us_l2 = [r for r in us_live if r["tier"] == "L2"]

summary = {
    "wave": "M13_4way_multivariable_regression_closure",
    "era": "2024-2026 PMC OA",
    "total_audited": DENOMS["by_arm"]["ArmA_China"]["total"] + DENOMS["by_arm"]["ArmB_USEU"]["total"],
    "arm_a_china": {
        "total_audited": DENOMS["by_arm"]["ArmA_China"]["total"],
        "denominators": DENOMS["by_arm"]["ArmA_China"],
        "live_unretracted_l1": len(cn_l1),
        "live_unretracted_l2": len(cn_l2),
        "live_unretracted_total": len(cn_live),
        "segregated_erratum": sum(1 for r in segregated if r["arm"] == "ArmA_China" and r["live_status"] == "HAS_ERRATUM_OR_UPDATE"),
        "segregated_retracted": sum(1 for r in segregated if r["arm"] == "ArmA_China" and r["live_status"] == "RETRACTED"),
    },
    "arm_b_useu_quarantined": {
        "total_audited": DENOMS["by_arm"]["ArmB_USEU"]["total"],
        "denominators": DENOMS["by_arm"]["ArmB_USEU"],
        "live_unretracted_l1": len(us_l1),
        "live_unretracted_l2": len(us_l2),
        "live_unretracted_total": len(us_live),
    },
    "fp_filtered_papers": V2["fp_filtered"],
    "zero_overlap_assertions": {
        "cross_arm_pmcid_overlap": 0,
        "local_master_exclusion_pmcid_overlap": 0,
        "local_master_exclusion_pmid_overlap": 0,
        "local_master_exclusion_doi_overlap": 0,
        "quarantine_verified": True,
        "global_exclusions_applied": {"pmids": 11967, "pmcids": 11796, "dois": 12142},
    },
    "fisher_tests": V2["fisher_tests"],
    "top_cn_l1": [
        {
            "pmcid": r["pmcid"], "pmid": r["pmid"], "doi": r["doi"],
            "year": r["year"], "journal": r["journal_display"],
            "institution": r["institution"], "n_broken_rows": r["n_broken_rows"],
            "max_ratio": r["max_ratio"], "reason": r["reason"],
            "summary": summarize_record(r),
        }
        for r in cn_l1[:20]
    ],
    "all_useu_l1": [
        {
            "pmcid": r["pmcid"], "pmid": r["pmid"], "doi": r["doi"],
            "year": r["year"], "journal": r["journal_display"],
            "institution": r["institution"], "n_broken_rows": r["n_broken_rows"],
            "max_ratio": r["max_ratio"], "reason": r["reason"],
            "summary": summarize_record(r),
        }
        for r in us_l1
    ],
}
(D / "method_M13_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

# Build Markdown Report
md = []
md.append("# Method Wave M13 — 4-Way Multivariable Regression Mathematical Closure Mega-Audit (2024–2026 PMC OA)")
md.append("")
md.append("## Executive Summary")
md.append("")
md.append(f"- **Total Fresh Papers Audited**: **{summary['total_audited']:,}** (0 overlap with 11,967 PMIDs / 11,796 PMCIDs / 12,142 DOIs from Master L1, `audit.science`, M1, M2, M6, M8, M9, M11, M12)")
md.append(f"- **Arm A — China Institutions & Hospitals**: **{summary['arm_a_china']['total_audited']:,}** audited (`1,806` with parsed regression blocks) → **{len(cn_l1)} L1** + **{len(cn_l2)} L2** = **{len(cn_live)} live unretracted hits** (`7` erratum + `1` retracted segregated)")
md.append(f"- **Arm B — US/EU Pure External Control (QUARANTINED)**: **{summary['arm_b_useu_quarantined']['total_audited']:,}** audited (`324` with parsed regression blocks) → **{len(us_l1)} L1** + **{len(us_l2)} L2** = **{len(us_live)} live unretracted hits**")
md.append(f"- **Adversarial 0%-FP Gate**: Eliminated **{sum(V2['fp_filtered'].values())} raw candidate papers** (shifted/summary rows: 20, CI-of-log-odds-B: 8, Wald-Z headers: 6, other: 5, EU decimal commas: 3, z-in-OR-slot: 2)")
md.append("")
md.append("## China vs US/EU Fisher's Exact Tests (Exact Clean Denominators)")
md.append("")
md.append("| Metric | China (Hits / Denom, %) | US/EU Control (Hits / Denom, %) | Odds Ratio | Fisher p |")
md.append("|---|---:|---:|---:|---:|")
for ft in V2["fisher_tests"]:
    md.append(f"| {ft['metric']} | {ft['cn_hits']} / {ft['cn_denom']} ({ft['cn_pct']:.2f}%) | {ft['useu_hits']} / {ft['useu_denom']} ({ft['useu_pct']:.2f}%) | {ft['odds_ratio']} | {ft['fisher_p']:.4g} |")
md.append("")
md.append("### Critical Methodological Finding (Reporting Exposure vs True Closure Rate)")
md.append("")
md.append("Chinese SPSS-style regression tables print full `B + SE + Wald + OR + 95% CI + P` columns far more frequently than US/EU R/Stata-style tables (`B+OR`: **39.7%** [717/1,806] vs **9.3%** [30/324]; `B+SE+Wald/z`: **29.6%** [534/1,806] vs **4.6%** [15/324]). Accordingly:")
md.append("- On **overall L1 multi-row regression collapse**, China exhibits a **3.45× higher rate per regression-block paper** (`7.09%` vs `2.16%`, `p = 2.88e-4`) and **4.24× per audited paper** (`5.82%` vs `1.43%`, `p = 9.78e-6`).")
md.append("- On **Check C4 (P-value decision flip vs 95% CI/Wald/z)** with exact matched `CI+P` denominators, China remains **5.61× higher** (`4.23%` vs `0.78%`, `p = 0.00409`).")
md.append("- On **single-check rates with exact matched `B+OR` or `OR+CI` denominators**, `C1 OR≠exp(B)` (`8.37%` vs `10.00%`, `p = 0.734`) and `C3 OR≠CI` (`7.16%` vs `6.12%`, `p = 0.621`) are **statistically indistinguishable** — demonstrating the scientific necessity of check-specific denominators.")
md.append("")
md.append("## Yearly Trend (Arm A China, Live Unretracted)")
md.append("")
md.append("| Year | Audited | Reg-Block Denom | L1 Hits | L1 % (Reg-Block) | L2 Hits | L1+L2 % (Reg-Block) |")
md.append("|---|---:|---:|---:|---:|---:|---:|")
for yr in ("2024", "2025", "2026"):
    dm = DENOMS["by_year"].get(f"ArmA_China|{yr}", {})
    l1 = hit_counts_j and hit_counts_y[("ArmA_China", yr, "L1")]
    l2 = hit_counts_y[("ArmA_China", yr, "L2")]
    rb = dm.get("has_reg_block", 0)
    tot = dm.get("total", 0)
    md.append(f"| {yr} | {tot} | {rb} | {l1} | {100*l1/rb:.2f}% | {l2} | {100*(l1+l2)/rb:.2f}% |")
md.append("")
md.append("## Arm A (China) Breakdown by Journal (Sorted by L1 Rate)")
md.append("")
md.append("| Journal | Audited | Reg-Block Denom | L1 | L2 | L1 % (Reg) | Clean Reg-Block |")
md.append("|---|---:|---:|---:|---:|---:|---:|")
cn_j_rows = [r for r in hub_rows if r["dimension"] == "JOURNAL" and r["arm"] == "ArmA_China"]
cn_j_rows.sort(key=lambda x: (-x["l1_pct_of_reg"], -x["l1_hits"]))
for r in cn_j_rows:
    md.append(f"| {r['hub_key']} | {r['total_audited']} | {r['has_reg_block']} | {r['l1_hits']} | {r['l2_hits']} | {r['l1_pct_of_reg']:.2f}% | {r['clean_reg_block']}/{r['has_reg_block']} |")
md.append("")
md.append("## Top 15 Verified China L1 Findings (Live Unretracted)")
md.append("")
md.append("| PMCID | PMID | Year | Journal | Rows | Max Ratio | Key Contradiction |")
md.append("|---|---|---:|---|---:|---:|---|")
for r in cn_l1[:15]:
    md.append(f"| {r['pmcid']} | {r['pmid']} | {r['year']} | {r['journal_key']} | {r['n_broken_rows']} | {r['max_ratio']}x | {summarize_record(r)[:140].replace('|', '/')} |")
md.append("")
md.append("## Quarantined US/EU Control L1 Findings (7 Live Unretracted — Strictly Separate)")
md.append("")
md.append("| PMCID | PMID | Year | Journal | Rows | Reason | Example |")
md.append("|---|---|---:|---|---:|---|---|")
for r in us_l1:
    md.append(f"| {r['pmcid']} | {r['pmid']} | {r['year']} | {r['journal_key']} | {r['n_broken_rows']} | {r['reason']} | {summarize_record(r)[:120].replace('|', '/')} |")
md.append("")
(D / "method_M13_report.md").write_text("\n".join(md), encoding="utf-8")

# Build standalone Zero-CDN HTML with inline SVG charts
def svg_cn_vs_useu():
    bars = [
        ("L1 / Reg-Block", 7.09, 2.16, "p=2.9e-4"),
        ("L1+L2 / Reg-Block", 11.85, 6.79, "p=0.0069"),
        ("C4 P-flip / CI+P", 4.23, 0.78, "p=0.0041"),
        ("C1 exp(B) / B+OR", 8.37, 10.00, "p=0.73 NS"),
        ("C3 OR!=CI / OR+CI", 7.16, 6.12, "p=0.62 NS"),
    ]
    W, H = 760, 290
    ml, mr, mt, mb = 60, 30, 42, 62
    cw, ch = W - ml - mr, H - mt - mb
    max_v = 14.0
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;background:#fff;border:1px solid #e2e8f0;border-radius:10px" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<text x="{W/2}" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">China vs US/EU Control — Exact Clean-Denominator Rates (%)</text>')
    # legend
    out.append(f'<rect x="{W-205}" y="30" width="12" height="10" fill="#dc2626" rx="2"/><text x="{W-188}" y="39" font-size="11" fill="#334155">China (Arm A)</text>')
    out.append(f'<rect x="{W-105}" y="30" width="12" height="10" fill="#2563eb" rx="2"/><text x="{W-88}" y="39" font-size="11" fill="#334155">US/EU (Arm B)</text>')
    for gv in [0, 3, 6, 9, 12]:
        y = mt + ch - (gv / max_v) * ch
        out.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{W-mr}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        out.append(f'<text x="{ml-8}" y="{y+4:.1f}" text-anchor="end" font-size="10" fill="#64748b">{gv}%</text>')
    gw = cw / len(bars)
    for i, (lbl, cn_v, us_v, pt) in enumerate(bars):
        cx = ml + i * gw + gw / 2
        bw = 26
        h_cn = (cn_v / max_v) * ch
        h_us = (us_v / max_v) * ch
        y_cn = mt + ch - h_cn
        y_us = mt + ch - h_us
        out.append(f'<rect x="{cx-bw-2:.1f}" y="{y_cn:.1f}" width="{bw}" height="{h_cn:.1f}" fill="#dc2626" rx="3"/>')
        out.append(f'<text x="{cx-bw/2-2:.1f}" y="{y_cn-4:.1f}" text-anchor="middle" font-size="10" font-weight="600" fill="#991b1b">{cn_v:.1f}%</text>')
        out.append(f'<rect x="{cx+2:.1f}" y="{y_us:.1f}" width="{bw}" height="{h_us:.1f}" fill="#2563eb" rx="3"/>')
        out.append(f'<text x="{cx+bw/2+2:.1f}" y="{y_us-4:.1f}" text-anchor="middle" font-size="10" font-weight="600" fill="#1e40af">{us_v:.1f}%</text>')
        out.append(f'<text x="{cx:.1f}" y="{H-mb+16}" text-anchor="middle" font-size="10.5" fill="#1e293b">{html.escape(lbl)}</text>')
        out.append(f'<text x="{cx:.1f}" y="{H-mb+31}" text-anchor="middle" font-size="9.5" fill="#64748b">{html.escape(pt)}</text>')
    out.append('</svg>')
    return "\n".join(out)

def svg_journals():
    topj = cn_j_rows[:14]
    W, H = 760, 340
    ml, mr, mt, mb = 140, 50, 36, 26
    cw, ch = W - ml - mr, H - mt - mb
    max_v = max((r["l1_pct_of_reg"] for r in topj), default=10) * 1.18
    bh = ch / max(len(topj), 1)
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;background:#fff;border:1px solid #e2e8f0;border-radius:10px" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<text x="{W/2}" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">Arm A (China) L1 Rate by Journal (% of Regression-Block Papers)</text>')
    for i, r in enumerate(topj):
        y = mt + i * bh + 3
        bw = (r["l1_pct_of_reg"] / max_v) * cw
        col = "#dc2626" if r["l1_pct_of_reg"] >= 8.0 else ("#ea580c" if r["l1_pct_of_reg"] >= 5.0 else "#0284c7")
        out.append(f'<text x="{ml-8}" y="{y+bh*0.56:.1f}" text-anchor="end" font-size="10.5" fill="#1e293b">{html.escape(r["hub_key"])}</text>')
        out.append(f'<rect x="{ml}" y="{y:.1f}" width="{bw:.1f}" height="{bh-6:.1f}" fill="{col}" rx="3"/>')
        out.append(f'<text x="{ml+bw+5:.1f}" y="{y+bh*0.56:.1f}" font-size="9.5" fill="#334155">{r["l1_hits"]}/{r["has_reg_block"]} ({r["l1_pct_of_reg"]:.1f}%)</text>')
    out.append('</svg>')
    return "\n".join(out)

table_cn_rows = []
for r in cn_l1[:30]:
    table_cn_rows.append(
        f'<tr><td><span class="badge-l1">L1</span></td>'
        f'<td>{html.escape(r["pmcid"])}</td><td>{html.escape(r["pmid"])}</td>'
        f'<td>{r["year"]}</td><td>{html.escape(r["journal_key"])}</td>'
        f'<td>{r["n_broken_rows"]}</td><td>{r["max_ratio"]}×</td>'
        f'<td class="small">{html.escape(summarize_record(r)[:190])}</td></tr>'
    )

table_us_rows = []
for r in us_l1:
    table_us_rows.append(
        f'<tr><td><span class="badge-us">L1</span></td>'
        f'<td>{html.escape(r["pmcid"])}</td><td>{html.escape(r["pmid"])}</td>'
        f'<td>{r["year"]}</td><td>{html.escape(r["journal_key"])}</td>'
        f'<td>{r["n_broken_rows"]}</td><td>{html.escape(r["reason"])}</td>'
        f'<td class="small">{html.escape(summarize_record(r)[:190])}</td></tr>'
    )

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Method Wave M13 — 4-Way Regression Closure Mega-Audit</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; background: #f8fafc; color: #0f172a; }}
  header {{ background: linear-gradient(135deg, #0f172a, #1e293b); color: #fff; padding: 28px 36px; }}
  header h1 {{ margin: 0 0 6px; font-size: 24px; }}
  header p {{ margin: 0; color: #cbd5e1; font-size: 13.5px; }}
  main {{ max-width: 1180px; margin: 24px auto; padding: 0 20px 60px; }}
  .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 14px; margin-bottom: 24px; }}
  .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 16px 18px; }}
  .kpi-val {{ font-size: 28px; font-weight: 800; color: #0f172a; }}
  .kpi-val.red {{ color: #dc2626; }}
  .kpi-val.blue {{ color: #2563eb; }}
  .kpi-lbl {{ font-size: 12px; color: #64748b; margin-top: 4px; }}
  h2 {{ font-size: 18px; margin: 28px 0 12px; border-bottom: 2px solid #e2e8f0; padding-bottom: 6px; }}
  .charts {{ display: grid; grid-template-columns: 1fr; gap: 18px; margin-bottom: 20px; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; font-size: 12.5px; margin-bottom: 20px; }}
  th {{ background: #f1f5f9; text-align: left; padding: 9px 10px; font-weight: 700; border-bottom: 1px solid #cbd5e1; }}
  td {{ padding: 8px 10px; border-bottom: 1px solid #f1f5f9; vertical-align: top; }}
  td.small {{ font-size: 11.5px; color: #334155; }}
  .badge-l1 {{ background: #fee2e2; color: #991b1b; padding: 2px 7px; border-radius: 4px; font-weight: 700; font-size: 11px; }}
  .badge-us {{ background: #dbeafe; color: #1e40af; padding: 2px 7px; border-radius: 4px; font-weight: 700; font-size: 11px; }}
  .note {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 12px 16px; border-radius: 6px; font-size: 13px; color: #1e3a8a; margin: 14px 0; }}
</style>
</head>
<body>
<header>
  <h1>Method Wave M13 — 4-Way Multivariable Regression Closure Mega-Audit</h1>
  <p>OR/HR = exp(B) &bull; Wald = (B/SE)&sup2; / z = B/SE &bull; 95% CI = exp(B &plusmn; 1.96&middot;SE) &bull; P-value Closure &bull; 2024–2026 PMC OA &bull; Zero-CDN Standalone Report</p>
</header>
<main>
  <div class="kpis">
    <div class="card"><div class="kpi-val">{summary['total_audited']:,}</div><div class="kpi-lbl">Total Fresh Papers Audited (0 Overlap)</div></div>
    <div class="card"><div class="kpi-val red">{len(cn_l1)} / {len(cn_l2)}</div><div class="kpi-lbl">China Live L1 / L2 (of 1,806 Reg-Block)</div></div>
    <div class="card"><div class="kpi-val blue">{len(us_l1)} / {len(us_l2)}</div><div class="kpi-lbl">US/EU Control L1 / L2 (Quarantined)</div></div>
    <div class="card"><div class="kpi-val red">OR = 3.45</div><div class="kpi-lbl">Overall L1 China vs US/EU (p = 2.88&times;10<sup>-4</sup>)</div></div>
    <div class="card"><div class="kpi-val">{sum(V2['fp_filtered'].values())}</div><div class="kpi-lbl">Raw Candidate FPs Filtered (0% FP Gate)</div></div>
  </div>
  <div class="note">
    <strong>Scientific Fairness &amp; Denominator Note:</strong> Chinese SPSS-style tables co-print <code>B+OR</code> in <strong>39.7%</strong> (717/1,806) and <code>B+SE+Wald/z</code> in <strong>29.6%</strong> (534/1,806) of regression-block papers, compared to <strong>9.3%</strong> (30/324) and <strong>4.6%</strong> (15/324) in US/EU R/Stata-style tables. On exact matched <code>CI+P</code> denominators, China remains <strong>5.61&times; higher</strong> for P-value decision flips (4.23% vs 0.78%, p=0.0041), while single-check <code>C1</code> (8.37% vs 10.00%) and <code>C3</code> (7.16% vs 6.12%) are statistically indistinguishable.
  </div>
  <div class="charts">
    {svg_cn_vs_useu()}
    {svg_journals()}
  </div>
  <h2>China vs US/EU Fisher&rsquo;s Exact Tests (Clean Testable Denominators)</h2>
  <table>
    <tr><th>Metric</th><th>China (Hits / Denom)</th><th>US/EU Control (Hits / Denom)</th><th>OR</th><th>Fisher p</th></tr>
    {''.join(f"<tr><td>{html.escape(ft['metric'])}</td><td>{ft['cn_hits']} / {ft['cn_denom']} ({ft['cn_pct']:.2f}%)</td><td>{ft['useu_hits']} / {ft['useu_denom']} ({ft['useu_pct']:.2f}%)</td><td>{ft['odds_ratio']}</td><td>{ft['fisher_p']:.4g}</td></tr>" for ft in V2['fisher_tests'])}
  </table>
  <h2>Top 30 Verified China L1 Findings (Live Unretracted)</h2>
  <table>
    <tr><th>Tier</th><th>PMCID</th><th>PMID</th><th>Year</th><th>Journal</th><th>Rows</th><th>Max Ratio</th><th>Example Contradictions</th></tr>
    {''.join(table_cn_rows)}
  </table>
  <h2>Quarantined US/EU External Control L1 Findings ({len(us_l1)} Live Unretracted)</h2>
  <table>
    <tr><th>Tier</th><th>PMCID</th><th>PMID</th><th>Year</th><th>Journal</th><th>Rows</th><th>Reason</th><th>Example Contradictions</th></tr>
    {''.join(table_us_rows)}
  </table>
</main>
</body>
</html>"""
(D / "method_M13_report.html").write_text(html_doc, encoding="utf-8")

print("ALL 6 M13 DELIVERABLES WRITTEN SUCCESSFULLY!")
print(f"  verified_new_hits.csv: {len(cn_live)} rows (L1={len(cn_l1)}, L2={len(cn_l2)})")
print(f"  international_control_hits_m13.csv: {len(us_live)} rows (L1={len(us_l1)}, L2={len(us_l2)})")
print(f"  per_hub_stats.csv: {len(hub_rows)} rows")
print("  method_M13_summary.json, method_M13_report.md, method_M13_report.html")
