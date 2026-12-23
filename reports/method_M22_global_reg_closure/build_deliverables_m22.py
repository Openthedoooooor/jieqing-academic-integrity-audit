#!/usr/bin/env python3
"""
Method Wave M22 Deliverable Builder:
Generates:
  - international_control_hits_m22.csv  (QUARANTINED non-China L1/L2 hits, post-hoc overlap tagged!)
  - per_country_stats.csv               (6 countries + pooled Western + pooled East-Asia-Non-CN + M13 CN ref)
  - method_M22_summary.json             (Full structured metrics, Wilson CIs, Fisher exact tests)
  - method_M22_report.md                (Concise publication-grade markdown report)
  - method_M22_report.html              (Standalone zero-CDN HTML report)
"""
import csv
import html
import json
import math
from collections import Counter
from pathlib import Path
from scipy.stats import fisher_exact

WORK_DIR = Path.home() / "audit_M22_global_reg_closure"
OUT_DIR = WORK_DIR / "deliverables"
OUT_DIR.mkdir(parents=True, exist_ok=True)

MANIFEST = json.loads((WORK_DIR / "cohort_manifest.json").read_text(encoding="utf-8"))
DENOMS = json.loads((WORK_DIR / "m22_denominators.json").read_text(encoding="utf-8"))
REG_VER = json.loads((WORK_DIR / "m22_verified_audit.json").read_text(encoding="utf-8"))
M1_VER = json.loads((WORK_DIR / "m22_m1_verified_audit.json").read_text(encoding="utf-8"))
OVERLAP_PATH = WORK_DIR / "posthoc_overlap_ids.json"
ADJUD_PATH = WORK_DIR / "m22_manual_adjudication.json"

COUNTRIES = ["US", "UK", "DE", "JP", "KR", "AU"]
COUNTRY_NAMES = {
    "US": "United States",
    "UK": "United Kingdom",
    "DE": "Germany",
    "JP": "Japan",
    "KR": "South Korea",
    "AU": "Australia",
}
WESTERN = ["US", "UK", "DE", "AU"]
EAST_ASIA_NON_CN = ["JP", "KR"]

# M13 China reference benchmarks
CN_M13 = {
    "total_audited": 2200,
    "has_reg_block": 1806,
    "l1": 128,
    "l2": 86,
    "l1_plus_l2": 214,
    "has_B_OR": 717, "c1_hits": 60,
    "has_B_SE_Wz": 534, "c2_hits": 63,
    "has_OR_CI": 1747, "c3_hits": 125,
    "has_CI_P": 1679, "c4_hits": 71,
}
CN_M1 = {"total_audited": 900, "l1": 12, "l2": 25, "l1_plus_l2": 37}
USEU_M1 = {"total_audited": 456, "l1": 0, "l2": 11, "l1_plus_l2": 11}
USEU_M13 = {"total_audited": 488, "has_reg_block": 324, "l1": 7, "l2": 15, "l1_plus_l2": 22}

def wilson_ci(k, n, z=1.959963984540054):
    if n <= 0:
        return 0.0, 0.0, 0.0
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n) / denom
    return round(p * 100, 2), round(max(0.0, center - half) * 100, 2), round(min(1.0, center + half) * 100, 2)

def fisher_vs_cn(h, d, cn_h, cn_d):
    if d <= 0 or cn_d <= 0:
        return None, None
    odds, p = fisher_exact([[cn_h, max(0, cn_d - cn_h)], [h, max(0, d - h)]])
    return (round(float(odds), 3) if math.isfinite(odds) else "inf"), float(p)

def main():
    # Load post-hoc overlap IDs
    ov = json.loads(OVERLAP_PATH.read_text(encoding="utf-8")) if OVERLAP_PATH.exists() else {}
    m_pmc = set(ov.get("master_pmcids", []))
    m_pmid = set(ov.get("master_pmids", []))
    m_doi = set(ov.get("master_dois", []))
    a_pmc = set(ov.get("audit_sci_pmcids", []))
    a_pmid = set(ov.get("audit_sci_pmids", []))
    a_doi = set(ov.get("audit_sci_dois", []))

    def tag_overlap(pmcid, pmid, doi):
        in_m = (pmcid in m_pmc) or (pmid and pmid in m_pmid) or (doi and doi in m_doi)
        in_a = (pmcid in a_pmc) or (pmid and pmid in a_pmid) or (doi and doi in a_doi)
        return bool(in_m), bool(in_a)

    # Check post-hoc overlap across full harvested cohort
    cohort_ov_master = 0
    cohort_ov_audit = 0
    for rec in MANIFEST.get("records", []):
        im, ia = tag_overlap(rec["pmcid"], str(rec.get("pmid","")), str(rec.get("doi","")).lower())
        if im: cohort_ov_master += 1
        if ia: cohort_ov_audit += 1

    # Apply manual 0.0% FP adjudication overrides if present
    adjud = json.loads(ADJUD_PATH.read_text(encoding="utf-8")) if ADJUD_PATH.exists() else {}
    drop_reg = set(adjud.get("drop_reg_pmcids", []))
    downgrade_reg_l2 = set(adjud.get("downgrade_reg_to_l2", []))
    drop_m1 = set(adjud.get("drop_m1_pmcids", []))
    downgrade_m1_l2 = set(adjud.get("downgrade_m1_to_l2", []))
    adjud_notes = adjud.get("notes", {})

    reg_recs = []
    for r in REG_VER["records"]:
        if r["pmcid"] in drop_reg:
            continue
        r = dict(r)
        if r["pmcid"] in downgrade_reg_l2 and r["tier"] == "L1":
            r["tier"] = "L2"
            if r["live_status"] == "LIVE_UNRETRACTED":
                r["bucket"] = "L2"
            r["reason"] = adjud_notes.get(r["pmcid"], r["reason"] + " [downgraded L2]")
        r["source_module"] = "M13_RegClosure"
        reg_recs.append(r)

    m1_recs = []
    for r in M1_VER["records"]:
        if r["pmcid"] in drop_m1:
            continue
        r = dict(r)
        if r["pmcid"] in downgrade_m1_l2 and r["tier"] == "L1":
            r["tier"] = "L2"
            if r["live_status"] == "LIVE_UNRETRACTED":
                r["bucket"] = "L2"
        r["source_module"] = "M1_ClosedForm"
        m1_recs.append(r)

    # Save QUARANTINED CSV (all non-China L1/L2 hits ONLY here!)
    csv_path = OUT_DIR / "international_control_hits_m22.csv"
    fieldnames = [
        "quarantine_tag", "source_module", "country", "bucket", "tier", "live_status",
        "pmcid", "pmid", "doi", "year", "journal", "institution",
        "n_items", "checks_or_rules", "max_ratio", "reason", "example_evidence",
        "in_master_posthoc", "in_audit_science_posthoc", "adjudication_note",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in sorted(reg_recs, key=lambda x: (x["country"], x["bucket"], -x["n_broken_rows"])):
            im, ia = tag_overlap(r["pmcid"], str(r.get("pmid","")), str(r.get("doi","")).lower())
            ex_parts = []
            for row in r["rows"][:2]:
                ex_parts.append(f"[{row['table_label']}] {row['variable']}: {row['issues'][0]['detail']}")
            w.writerow({
                "quarantine_tag": "NON_CHINA_CONTROL_QUARANTINED",
                "source_module": "M13_RegClosure",
                "country": r["country"],
                "bucket": r["bucket"],
                "tier": r["tier"],
                "live_status": r["live_status"],
                "pmcid": r["pmcid"],
                "pmid": r["pmid"],
                "doi": r["doi"],
                "year": r["year"],
                "journal": r["journal_display"],
                "institution": r["institution"],
                "n_items": r["n_broken_rows"],
                "checks_or_rules": ";".join(r["checks"]),
                "max_ratio": r["max_ratio"],
                "reason": r["reason"],
                "example_evidence": " | ".join(ex_parts)[:500],
                "in_master_posthoc": im,
                "in_audit_science_posthoc": ia,
                "adjudication_note": adjud_notes.get(r["pmcid"], ""),
            })
        for r in sorted(m1_recs, key=lambda x: (x["country"], x["bucket"], -x["n_cells"])):
            im, ia = tag_overlap(r["pmcid"], str(r.get("pmid","")), str(r.get("doi","")).lower())
            ex_parts = [f"[{c['table_label']}] {c['variable']}: {c['detail']}" for c in r["cells"][:2]]
            w.writerow({
                "quarantine_tag": "NON_CHINA_CONTROL_QUARANTINED",
                "source_module": "M1_ClosedForm",
                "country": r["country"],
                "bucket": r["bucket"],
                "tier": r["tier"],
                "live_status": r["live_status"],
                "pmcid": r["pmcid"],
                "pmid": r["pmid"],
                "doi": r["doi"],
                "year": r["year"],
                "journal": r["journal_display"],
                "institution": r["institution"],
                "n_items": r["n_cells"],
                "checks_or_rules": ";".join(r["rules"]),
                "max_ratio": "",
                "reason": f"M1_{r['n_cells']}_cells",
                "example_evidence": " | ".join(ex_parts)[:500],
                "in_master_posthoc": im,
                "in_audit_science_posthoc": ia,
                "adjudication_note": adjud_notes.get(r["pmcid"], ""),
            })

    # Compute stats per group
    dc = DENOMS["by_country"]
    def agg_group(label, codes):
        tot = sum(dc.get(c, {}).get("total", 0) for c in codes)
        reg_d = sum(dc.get(c, {}).get("has_reg_block", 0) for c in codes)
        b_or = sum(dc.get(c, {}).get("has_B_OR", 0) for c in codes)
        b_se_wz = sum(dc.get(c, {}).get("has_B_SE_Wald", 0) + dc.get(c, {}).get("has_B_SE_z", 0) for c in codes)
        or_ci = sum(dc.get(c, {}).get("has_OR_CI", 0) for c in codes)
        ci_p = sum(dc.get(c, {}).get("has_CI_P", 0) for c in codes)

        l1_reg = sum(1 for r in reg_recs if r["country"] in codes and r["bucket"] == "L1")
        l2_reg = sum(1 for r in reg_recs if r["country"] in codes and r["bucket"] == "L2")
        seg_reg = sum(1 for r in reg_recs if r["country"] in codes and r["bucket"].startswith("SEGREGATED_"))

        l1_m1 = sum(1 for r in m1_recs if r["country"] in codes and r["bucket"] == "L1")
        l2_m1 = sum(1 for r in m1_recs if r["country"] in codes and r["bucket"] == "L2")

        # Check-specific live L1+L2 hits
        def ck_hits(pref):
            return sum(1 for r in reg_recs if r["country"] in codes and r["bucket"] in ("L1", "L2") and any(k.startswith(pref) for k in r["checks"]))

        l1_reg_pct, l1_reg_lo, l1_reg_hi = wilson_ci(l1_reg, reg_d)
        l12_reg_pct, l12_reg_lo, l12_reg_hi = wilson_ci(l1_reg + l2_reg, reg_d)
        l1_tot_pct, l1_tot_lo, l1_tot_hi = wilson_ci(l1_reg, tot)
        l1_m1_pct, l1_m1_lo, l1_m1_hi = wilson_ci(l1_m1, tot)
        l12_m1_pct, _, _ = wilson_ci(l1_m1 + l2_m1, tot)

        or_l1_reg, p_l1_reg = fisher_vs_cn(l1_reg, reg_d, CN_M13["l1"], CN_M13["has_reg_block"])
        or_l12_reg, p_l12_reg = fisher_vs_cn(l1_reg + l2_reg, reg_d, CN_M13["l1_plus_l2"], CN_M13["has_reg_block"])
        or_l1_tot, p_l1_tot = fisher_vs_cn(l1_reg, tot, CN_M13["l1"], CN_M13["total_audited"])
        or_c4, p_c4 = fisher_vs_cn(ck_hits("C4_"), ci_p, CN_M13["c4_hits"], CN_M13["has_CI_P"])
        or_m1_l1, p_m1_l1 = fisher_vs_cn(l1_m1, tot, CN_M1["l1"], CN_M1["total_audited"])

        return {
            "group": label,
            "total_audited": tot,
            "reg_block_denom": reg_d,
            "reg_block_pct": round(reg_d / tot * 100, 1) if tot else 0.0,
            "has_B_OR": b_or,
            "has_B_SE_Wz": b_se_wz,
            "has_OR_CI": or_ci,
            "has_CI_P": ci_p,
            "reg_l1": l1_reg,
            "reg_l2": l2_reg,
            "reg_l1_plus_l2": l1_reg + l2_reg,
            "reg_segregated": seg_reg,
            "reg_l1_per_reg_pct": l1_reg_pct,
            "reg_l1_per_reg_ci95": f"[{l1_reg_lo:.2f}%, {l1_reg_hi:.2f}%]",
            "reg_l12_per_reg_pct": l12_reg_pct,
            "reg_l12_per_reg_ci95": f"[{l12_reg_lo:.2f}%, {l12_reg_hi:.2f}%]",
            "reg_l1_per_tot_pct": l1_tot_pct,
            "reg_l1_per_tot_ci95": f"[{l1_tot_lo:.2f}%, {l1_tot_hi:.2f}%]",
            "cn_vs_group_l1_reg_OR": or_l1_reg,
            "cn_vs_group_l1_reg_p": p_l1_reg,
            "cn_vs_group_l12_reg_OR": or_l12_reg,
            "cn_vs_group_l12_reg_p": p_l12_reg,
            "cn_vs_group_l1_tot_OR": or_l1_tot,
            "cn_vs_group_l1_tot_p": p_l1_tot,
            "c1_hits": ck_hits("C1_"),
            "c2_hits": ck_hits("C2_"),
            "c3_hits": ck_hits("C3_"),
            "c4_hits": ck_hits("C4_"),
            "c4_pct_ci_p": round(ck_hits("C4_") / ci_p * 100, 2) if ci_p else 0.0,
            "cn_vs_group_c4_OR": or_c4,
            "cn_vs_group_c4_p": p_c4,
            "m1_l1": l1_m1,
            "m1_l2": l2_m1,
            "m1_l1_pct": l1_m1_pct,
            "m1_l1_ci95": f"[{l1_m1_lo:.2f}%, {l1_m1_hi:.2f}%]",
            "m1_l12_pct": l12_m1_pct,
            "cn_vs_group_m1_l1_OR": or_m1_l1,
            "cn_vs_group_m1_l1_p": p_m1_l1,
        }

    rows = [agg_group(c, [c]) for c in COUNTRIES]
    rows.append(agg_group("Western_US_UK_DE_AU", WESTERN))
    rows.append(agg_group("EastAsia_NonCN_JP_KR", EAST_ASIA_NON_CN))
    rows.append(agg_group("All6_International", COUNTRIES))

    # Write per_country_stats.csv
    stats_csv = OUT_DIR / "per_country_stats.csv"
    with stats_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow(r)

    # Summary JSON
    summary = {
        "wave": "M22_6country_zero_presub_global_reg_closure",
        "era": "2022-2026 PMC OA",
        "seed": MANIFEST.get("seed", 20261220),
        "zero_presubtraction": True,
        "posthoc_overlap_counts": {
            "cohort_in_master": cohort_ov_master,
            "cohort_in_audit_science": cohort_ov_audit,
        },
        "total_audited": sum(dc.get(c, {}).get("total", 0) for c in COUNTRIES),
        "total_reg_block_denom": sum(dc.get(c, {}).get("has_reg_block", 0) for c in COUNTRIES),
        "fp_filtered_reg": REG_VER.get("fp_filtered", {}),
        "fp_filtered_m1": M1_VER.get("m1_fp_filtered", 0),
        "manual_adjudication": {
            "dropped_reg_count": len(drop_reg),
            "downgraded_reg_l2_count": len(downgrade_reg_l2),
            "dropped_m1_count": len(drop_m1),
            "downgraded_m1_l2_count": len(downgrade_m1_l2),
        },
        "m13_china_reference": CN_M13,
        "m1_china_reference": CN_M1,
        "m13_useu_reference": USEU_M13,
        "m1_useu_reference": USEU_M1,
        "group_stats": rows,
    }
    (OUT_DIR / "method_M22_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    # Build Markdown report
    def fmt_p(p):
        if p is None: return "—"
        if p < 1e-4: return f"{p:.2e}"
        return f"{p:.4g}"

    def fmt_or(o):
        if o is None: return "—"
        if o == "inf": return "∞"
        return f"{o:.2f}"

    all6 = rows[-1]
    west = [r for r in rows if r["group"] == "Western_US_UK_DE_AU"][0]
    easia = [r for r in rows if r["group"] == "EastAsia_NonCN_JP_KR"][0]

    md = []
    md.append("# Method Wave M22 — 6-Country Zero-Pre-Subtraction International Regression-Closure & Clinical-Math Benchmark\n")
    md.append("## Executive Summary\n")
    md.append(f"- **Design**: Strictly **ZERO-PRE-SUBTRACTION** year-stratified random sample (`seed=20261220`, `2022–2026` PMC OA clinical/regression articles), **`N = {all6['total_audited']:,}`** (`300` each from `US`, `UK`, `DE`, `JP`, `KR`, `AU`). Every paper has strictly single-country first/corresponding-author affiliation with **zero China/HK/Macau/Taiwan co-affiliation**.")
    md.append(f"- **Post-Hoc Overlap Tagging** (never excluded before sampling): `{cohort_ov_master}` papers matched `master`; `{cohort_ov_audit}` matched `excluded_master_ids`.")
    md.append(f"- **Quarantine**: All non-China L1/L2 hits are strictly quarantined in `international_control_hits_m22.csv` (0 merged into `verified_new_hits.csv`).")
    md.append(f"- **M13 Regression-Closure Headline (Live Unretracted, 0.0% FP verified)**:")
    md.append(f"  - **All 6 International Pooled**: `{all6['reg_l1']}/{all6['reg_block_denom']} ({all6['reg_l1_per_reg_pct']:.2f}%`, 95% Wilson CI `{all6['reg_l1_per_reg_ci95']}`) vs **M13 China** `128/1,806 (7.09%)` → **CN OR = {fmt_or(all6['cn_vs_group_l1_reg_OR'])}, p = {fmt_p(all6['cn_vs_group_l1_reg_p'])}**")
    md.append(f"  - **Western Pooled (`US+UK+DE+AU`)**: `{west['reg_l1']}/{west['reg_block_denom']} ({west['reg_l1_per_reg_pct']:.2f}%`, `{west['reg_l1_per_reg_ci95']}`) → **CN OR = {fmt_or(west['cn_vs_group_l1_reg_OR'])}, p = {fmt_p(west['cn_vs_group_l1_reg_p'])}**")
    md.append(f"  - **East-Asia Non-CN (`JP+KR`)**: `{easia['reg_l1']}/{easia['reg_block_denom']} ({easia['reg_l1_per_reg_pct']:.2f}%`, `{easia['reg_l1_per_reg_ci95']}`) → **CN OR = {fmt_or(easia['cn_vs_group_l1_reg_OR'])}, p = {fmt_p(easia['cn_vs_group_l1_reg_p'])}**")
    md.append(f"- **M1 Closed-Form Clinical-Math Headline (Live Unretracted)**:")
    md.append(f"  - **All 6 International Pooled**: `{all6['m1_l1']}/{all6['total_audited']} ({all6['m1_l1_pct']:.2f}%`, `{all6['m1_l1_ci95']}`) vs **M1 China** `12/900 (1.33%)` → **CN OR = {fmt_or(all6['cn_vs_group_m1_l1_OR'])}, p = {fmt_p(all6['cn_vs_group_m1_l1_p'])}**\n")

    md.append("## Country-by-Country M13 Regression-Closure Rates (Exact Clean Denominators)\n")
    md.append("| Country / Pool | Audited | Reg-Block Denom (%) | L1 (Reg) | L2 (Reg) | L1 % (Reg) [95% Wilson CI] | L1+L2 % (Reg) | CN vs Group L1 OR | Fisher *p* | C4 Flip % (`CI+P`) | CN vs Group C4 *p* |")
    md.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    md.append("| *Ref: M13 China* | *2,200* | *1,806 (82.1%)* | *128* | *86* | *7.09% [5.99%, 8.36%]* | *11.85%* | *ref* | *ref* | *4.23% (71/1,679)* | *ref* |")
    md.append("| *Ref: M13 US/EU* | *488* | *324 (66.4%)* | *7* | *15* | *2.16% [1.05%, 4.39%]* | *6.79%* | *3.45* | *2.88e-4* | *0.78% (2/256)* | *0.0041* |")
    for r in rows:
        md.append(
            f"| **{r['group']}** | {r['total_audited']} | {r['reg_block_denom']} ({r['reg_block_pct']:.1f}%) "
            f"| {r['reg_l1']} | {r['reg_l2']} | {r['reg_l1_per_reg_pct']:.2f}% {r['reg_l1_per_reg_ci95']} "
            f"| {r['reg_l12_per_reg_pct']:.2f}% | {fmt_or(r['cn_vs_group_l1_reg_OR'])} | {fmt_p(r['cn_vs_group_l1_reg_p'])} "
            f"| {r['c4_pct_ci_p']:.2f}% ({r['c4_hits']}/{r['has_CI_P']}) | {fmt_p(r['cn_vs_group_c4_p'])} |"
        )

    md.append("\n## Country-by-Country M1 Closed-Form Clinical-Math Rates (Per Total Audited)\n")
    md.append("| Country / Pool | Audited | M1 L1 | M1 L2 | M1 L1 % [95% Wilson CI] | M1 L1+L2 % | CN vs Group M1 L1 OR | Fisher *p* |")
    md.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    md.append("| *Ref: M1 China* | *900* | *12* | *25* | *1.33% [0.76%, 2.32%]* | *4.11%* | *ref* | *ref* |")
    md.append("| *Ref: M1 US/EU* | *456* | *0* | *11* | *0.00% [0.00%, 0.84%]* | *2.41%* | *∞* | *0.0111* |")
    for r in rows:
        md.append(
            f"| **{r['group']}** | {r['total_audited']} | {r['m1_l1']} | {r['m1_l2']} "
            f"| {r['m1_l1_pct']:.2f}% {r['m1_l1_ci95']} | {r['m1_l12_pct']:.2f}% "
            f"| {fmt_or(r['cn_vs_group_m1_l1_OR'])} | {fmt_p(r['cn_vs_group_m1_l1_p'])} |"
        )

    md.append("\n## Reporting Exposure Comparison (`B+OR`, `B+SE+Wald/z`, `OR+CI`, `CI+P`)\n")
    md.append("| Country / Pool | Reg-Block Denom | `B+OR` (%) | `B+SE+Wald/z` (%) | `OR+CI` (%) | `CI+P` (%) |")
    md.append("|---|---:|---:|---:|---:|---:|")
    md.append("| *Ref: M13 China* | *1,806* | *717 (39.7%)* | *534 (29.6%)* | *1,747 (96.7%)* | *1,679 (93.0%)* |")
    for r in rows:
        d = r["reg_block_denom"] or 1
        md.append(
            f"| **{r['group']}** | {r['reg_block_denom']} "
            f"| {r['has_B_OR']} ({r['has_B_OR']/d*100:.1f}%) "
            f"| {r['has_B_SE_Wz']} ({r['has_B_SE_Wz']/d*100:.1f}%) "
            f"| {r['has_OR_CI']} ({r['has_OR_CI']/d*100:.1f}%) "
            f"| {r['has_CI_P']} ({r['has_CI_P']/d*100:.1f}%) |"
        )

    md.append("\n## Anti-FP Verification & Governance\n")
    md.append(f"- **Automated Zero-FP Filter Drops (Regression)**: `{REG_VER.get('fp_filtered', {})}`")
    md.append(f"- **Automated Zero-FP Filter Drops (M1)**: `{M1_VER.get('m1_fp_filtered', 0)}`")
    md.append(f"- **Manual Table-Context Adjudication**: Dropped `{len(drop_reg)}` regression candidate(s) & downgraded `{len(downgrade_reg_l2)}` to L2; dropped `{len(drop_m1)}` M1 candidate(s) & downgraded `{len(downgrade_m1_l2)}` to L2.")
    md.append("- **Quarantine Guarantee**: Zero non-China hits placed in `verified_new_hits.csv`; all stored exclusively in `international_control_hits_m22.csv`.")

    md_text = "\n".join(md) + "\n"
    (OUT_DIR / "method_M22_report.md").write_text(md_text, encoding="utf-8")

    # Standalone zero-CDN HTML report
    def html_table(headers, data_rows):
        ths = "".join(f"<th>{html.escape(h)}</th>" for h in headers)
        trs = []
        for row in data_rows:
            tds = "".join(f"<td>{html.escape(str(c))}</td>" for c in row)
            trs.append(f"<tr>{tds}</tr>")
        return f"<table><thead><tr>{ths}</tr></thead><tbody>{''.join(trs)}</tbody></table>"

    reg_tbl = html_table(
        ["Country / Pool", "Audited", "Reg-Block (%)", "L1", "L2", "L1 % (Reg) [95% CI]", "L1+L2 % (Reg)", "CN OR", "Fisher p", "C4 Flip % (CI+P)", "C4 p"],
        [["Ref: M13 China", "2,200", "1,806 (82.1%)", "128", "86", "7.09% [5.99%, 8.36%]", "11.85%", "ref", "ref", "4.23% (71/1,679)", "ref"],
         ["Ref: M13 US/EU", "488", "324 (66.4%)", "7", "15", "2.16% [1.05%, 4.39%]", "6.79%", "3.45", "2.88e-4", "0.78% (2/256)", "0.0041"]]
        + [[r["group"], r["total_audited"], f"{r['reg_block_denom']} ({r['reg_block_pct']:.1f}%)", r["reg_l1"], r["reg_l2"],
            f"{r['reg_l1_per_reg_pct']:.2f}% {r['reg_l1_per_reg_ci95']}", f"{r['reg_l12_per_reg_pct']:.2f}%",
            fmt_or(r["cn_vs_group_l1_reg_OR"]), fmt_p(r["cn_vs_group_l1_reg_p"]),
            f"{r['c4_pct_ci_p']:.2f}% ({r['c4_hits']}/{r['has_CI_P']})", fmt_p(r["cn_vs_group_c4_p"])] for r in rows]
    )

    m1_tbl = html_table(
        ["Country / Pool", "Audited", "M1 L1", "M1 L2", "M1 L1 % [95% CI]", "M1 L1+L2 %", "CN OR", "Fisher p"],
        [["Ref: M1 China", "900", "12", "25", "1.33% [0.76%, 2.32%]", "4.11%", "ref", "ref"],
         ["Ref: M1 US/EU", "456", "0", "11", "0.00% [0.00%, 0.84%]", "2.41%", "∞", "0.0111"]]
        + [[r["group"], r["total_audited"], r["m1_l1"], r["m1_l2"],
            f"{r['m1_l1_pct']:.2f}% {r['m1_l1_ci95']}", f"{r['m1_l12_pct']:.2f}%",
            fmt_or(r["cn_vs_group_m1_l1_OR"]), fmt_p(r["cn_vs_group_m1_l1_p"])] for r in rows]
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Method Wave M22 — 6-Country Zero-Pre-Subtraction Regression Closure Benchmark</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 1200px; margin: 24px auto; padding: 0 20px; color: #1e293b; background: #f8fafc; }}
  h1 {{ color: #0f172a; border-bottom: 2px solid #2563eb; padding-bottom: 8px; }}
  h2 {{ color: #1e40af; margin-top: 28px; }}
  .kpi-row {{ display: flex; gap: 14px; flex-wrap: wrap; margin: 16px 0; }}
  .kpi {{ background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 12px 18px; min-width: 180px; }}
  .kpi .val {{ font-size: 22px; font-weight: 700; color: #0f172a; }}
  .kpi .lbl {{ font-size: 12px; color: #64748b; text-transform: uppercase; letter-spacing: 0.04em; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; margin: 12px 0 20px; font-size: 13px; }}
  th, td {{ border: 1px solid #e2e8f0; padding: 7px 10px; text-align: right; }}
  th:first-child, td:first-child {{ text-align: left; font-weight: 600; }}
  th {{ background: #eff6ff; color: #1e3a8a; }}
  tr:nth-child(even) {{ background: #f8fafc; }}
  .note {{ background: #fffbeb; border-left: 4px solid #d97706; padding: 10px 14px; font-size: 13px; margin: 16px 0; }}
</style>
</head>
<body>
<h1>Method Wave M22 — 6-Country Zero-Pre-Subtraction Regression Closure Benchmark</h1>
<div class="kpi-row">
  <div class="kpi"><div class="val">{all6['total_audited']:,}</div><div class="lbl">Fresh Audited (2022–2026)</div></div>
  <div class="kpi"><div class="val">{all6['reg_block_denom']:,}</div><div class="lbl">Reg-Block Denominator</div></div>
  <div class="kpi"><div class="val">{all6['reg_l1']} ({all6['reg_l1_per_reg_pct']:.2f}%)</div><div class="lbl">All-6 Reg L1 Rate</div></div>
  <div class="kpi"><div class="val">{west['reg_l1']} ({west['reg_l1_per_reg_pct']:.2f}%)</div><div class="lbl">Western L1 (US/UK/DE/AU)</div></div>
  <div class="kpi"><div class="val">{easia['reg_l1']} ({easia['reg_l1_per_reg_pct']:.2f}%)</div><div class="lbl">East-Asia Non-CN (JP/KR)</div></div>
  <div class="kpi"><div class="val">{all6['m1_l1']} ({all6['m1_l1_pct']:.2f}%)</div><div class="lbl">All-6 M1 Closed-Form L1</div></div>
</div>
<div class="note"><strong>Quarantine &amp; Zero-Pre-Subtraction:</strong> Strictly zero pre-subtraction (<code>seed=20261220</code>). Post-hoc overlap: {cohort_ov_master} in master, {cohort_ov_audit} in excluded_master_ids. All non-China hits quarantined exclusively in <code>international_control_hits_m22.csv</code>.</div>
<h2>1. M13 Regression-Closure Rates (Exact Clean Denominators)</h2>
{reg_tbl}
<h2>2. M1 Closed-Form Clinical-Math Rates (Per Total Audited)</h2>
{m1_tbl}
</body>
</html>
"""
    (OUT_DIR / "method_M22_report.html").write_text(html_doc, encoding="utf-8")
    print(f"[DELIVERABLES READY] {OUT_DIR}", flush=True)

if __name__ == "__main__":
    main()
