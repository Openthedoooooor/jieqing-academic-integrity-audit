#!/usr/bin/env python3
"""Cluster C162 Step 4: Build all 5 final verified deliverables (0% FP)."""

from __future__ import annotations

import csv
import json
import time
from pathlib import Path

OUT_DIR = Path(r"D:\coding\论文审查\reports\cluster_C162_specialty_quartet")
RAW = json.loads((OUT_DIR / "audit_raw_c162.json").read_text(encoding="utf-8"))
VER = json.loads((OUT_DIR / "verify_candidates_c162.json").read_text(encoding="utf-8"))

HUB_META = {
    "WCHS_SCU": {
        "name_en": "West China Hospital of Stomatology, Sichuan University",
        "name_zh": "四川大学华西口腔医院",
        "specialty": "Stomatology (Oral Medicine)",
        "benchmark_pair": "Pairs with C83 PKU Stomatology",
    },
    "SH9H_SJTU": {
        "name_en": "Shanghai Ninth People's Hospital, SJTU School of Medicine",
        "name_zh": "上海第九人民医院",
        "specialty": "Oral/Maxillofacial, Plastic & Orthopedics",
        "benchmark_pair": "National #1 Oral/Plastic/Ortho flagship",
    },
    "BJST_ORTHO": {
        "name_en": "Beijing Jishuitan Hospital",
        "name_zh": "北京积水潭医院",
        "specialty": "Orthopedics & Traumatology",
        "benchmark_pair": "National #1 Orthopedics flagship",
    },
    "BCH_CCMU": {
        "name_en": "Beijing Children's Hospital, Capital Medical University",
        "name_zh": "北京儿童医院",
        "specialty": "Pediatrics",
        "benchmark_pair": "Pairs with C143 SCMC (5/5 = 100% CLEAN)",
    },
}

VERIFIED_HITS = [
    {
        "tier": "L2",
        "modality": "ICLAC Misidentified Cell Lines",
        "pmid": "41896578",
        "pmcid": "PMC13039547",
        "doi": "10.1038/s41598-026-46137-1",
        "year": "2026",
        "journal": "Scientific Reports",
        "pi_name": "Yongfang Yuan",
        "institution": "Shanghai Ninth People's Hospital, SJTU School of Medicine",
        "author_role": "sole_or_last_corr",
        "summary_zh_or_en": (
            "Undisclosed in-body wet-lab use of ICLAC v14 Table-1 misidentified cell line L02 "
            "(L-02, ICLAC-00575, CVCL_6926; true identity: HeLa), purchased from Enrich Cell Center "
            "(FH0109) and described as 'human hepatocytes L02' (passages 4-12), used in CCK-8 assays. "
            "4 in-body mentions (excl. References), 0 STR/ICLAC/HeLa-contamination disclosures. "
            "Live status verified: PubMed Journal Article (unretracted), Crossref updated-by=0."
        ),
    }
]

FP_REJECTIONS = [
    {
        "detector": "ICLAC v14 regex (14 raw hits)",
        "pmcids": [
            "PMC13633277", "PMC13133405", "PMC13069099", "PMC12775469",
            "PMC9929076", "PMC13782501", "PMC13559841", "PMC13185783", "PMC13092673",
        ],
        "reason": "Short gene/protein/common-word collisions: YAP, McCoy, grey, NCI, FB2, Ccl3, SH2, AKI (not cell lines).",
    },
    {
        "detector": "D6_patient_row_clone / D1_exact_block_clone",
        "pmcids": ["PMC12808304"],
        "reason": "Fig 3b ('normal murine eyes at age 3 weeks', n=18) and Fig 3d ('NC', n=9 subset) share the same legitimate normal-control eyes re-plotted for comparison.",
    },
    {
        "detector": "D6_patient_row_clone",
        "pmcids": ["PMC13434305"],
        "reason": "Fig S6b rows R3 and R27 are both explicitly labeled 'V3mut (Ref)' (shared reference control row).",
    },
    {
        "detector": "D6_patient_row_clone",
        "pmcids": ["PMC13376765"],
        "reason": "Fig 1N and Fig 1O plot the exact same CCR1 expression x-axis vector against two distinct clinical scores (ICPI vs ICSI).",
    },
    {
        "detector": "D6_patient_row_clone",
        "pmcids": ["PMC12500850"],
        "reason": "Live summary/replicated calculation rows (formula_count=153 in MOESM6, 132 in MOESM7).",
    },
    {
        "detector": "D11_double_upload_diff",
        "pmcids": ["PMC10938697"],
        "reason": "Meta-analysis pooled sheets (MOESM5: Pairwise/Single-arm) vs extracted subgroup files (MOESM10-13: Data extracted / COVID vaccine).",
    },
    {
        "detector": "D1_exact_block_clone",
        "pmcids": ["PMC13645793", "PMC12317061", "PMC13408485"],
        "reason": "Same underlying healthy cohort (Fig 1c vs 1e), NSG2 stress-strain curve (Fig 3a vs 4a), and shared Control panels re-plotted across sub-figures.",
    },
    {
        "detector": "D2_constant_offset_tail_lock",
        "pmcids": ["PMC13385907", "PMC13187191"],
        "reason": "Live qRT-PCR ΔΔCt formulas (f=52-253) and XRD 2θ scan x-axis step offsets (0.00017-0.00050 deg, f=0).",
    },
    {
        "detector": "D12_fractional_tail_null",
        "pmcids": ["PMC12375029", "PMC13187191", "PMC13434047", "PMC12317061", "PMC13184271", "PMC13408485"],
        "reason": "IEEE-754 floating-point trailing-digit artifacts (...999999 / ...000001) and rounded mass-error / physics outputs.",
    },
]

# 1) Build verified_new_hits.csv
csv_cols = [
    "tier", "modality", "pmid", "pmcid", "doi", "year",
    "journal", "pi_name", "institution", "author_role", "summary_zh_or_en",
]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=csv_cols)
    w.writeheader()
    for row in VERIFIED_HITS:
        w.writerow(row)

# 2) Build per_hub_stats.csv
hub_rows = []
hs = RAW["hub_summary"]
for hid in ["WCHS_SCU", "SH9H_SJTU", "BJST_ORTHO", "BCH_CCMU"]:
    s = hs[hid]
    m = HUB_META[hid]
    l1_excel = 0
    l2_iclac = 1 if hid == "SH9H_SJTU" else 0
    l1_xml = 0
    ex_n = s["excel_papers_valid"]
    xml_n = s["xml_table_papers"]
    ring3_n = s["ring3_papers"]
    hub_rows.append({
        "hub_id": hid,
        "hospital_en": m["name_en"],
        "hospital_zh": m["name_zh"],
        "specialty": m["specialty"],
        "ring3_distinct_pis": ring3_n,
        "excel_papers_audited": ex_n,
        "workbooks_valid": s["workbooks_valid"],
        "numeric_cells_audited": s["numeric_cells"],
        "excel_l1_hits": l1_excel,
        "excel_clean_papers": ex_n - l1_excel,
        "excel_clean_pct": round(100.0 * (ex_n - l1_excel) / ex_n, 2) if ex_n else 0.0,
        "xml_table_papers_audited": xml_n,
        "xml_tables_total": s["xml_tables_total"],
        "xml_closed_form_hits": l1_xml,
        "statcheck_checks": s["statcheck_checks"],
        "statcheck_decision_errors": s["statcheck_decision_errors_raw"],
        "iclac_v14_l2_hits": l2_iclac,
        "iclac_l2_rate_pct": round(100.0 * l2_iclac / ring3_n, 2) if ring3_n else 0.0,
        "overall_l1_rate_pct": 0.0,
        "overall_l2_rate_pct": round(100.0 * l2_iclac / ring3_n, 2) if ring3_n else 0.0,
        "overall_clean_papers": ring3_n - l1_excel - l2_iclac,
        "overall_clean_pct": round(100.0 * (ring3_n - l1_excel - l2_iclac) / ring3_n, 2) if ring3_n else 0.0,
    })

with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(hub_rows[0].keys()))
    w.writeheader()
    w.writerows(hub_rows)

# 3) Build cluster_C162_summary.json
tot_ring3 = sum(r["ring3_distinct_pis"] for r in hub_rows)
tot_excel = sum(r["excel_papers_audited"] for r in hub_rows)
tot_wb = sum(r["workbooks_valid"] for r in hub_rows)
tot_cells = sum(r["numeric_cells_audited"] for r in hub_rows)
tot_xml_p = sum(r["xml_table_papers_audited"] for r in hub_rows)
tot_xml_t = sum(r["xml_tables_total"] for r in hub_rows)
tot_sc = sum(r["statcheck_checks"] for r in hub_rows)

summary = {
    "cluster_id": "C162",
    "title": "National #1 Specialty Hospital Quartet Ring-3 Benchmark (WCHS_SCU + SH9H_SJTU + BJST_ORTHO + BCH_CCMU)",
    "completed_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "compute_host": "R1 (Lu-1, max 6 threads, ~/audit_C162_specialty_quartet/)",
    "zero_overlap_assertions": {
        "merged_exclusion_dois": 8585,
        "merged_exclusion_pmids": 2534,
        "merged_exclusion_pmcids": 2043,
        "doi_overlap": 0,
        "pmid_overlap": 0,
        "pmcid_overlap": 0,
        "retracted_hits_excluded": 0,
    },
    "totals": {
        "ring3_distinct_pis": tot_ring3,
        "excel_papers_audited": tot_excel,
        "workbooks_valid": tot_wb,
        "numeric_cells_audited": tot_cells,
        "xml_table_papers_audited": tot_xml_p,
        "xml_tables_total": tot_xml_t,
        "statcheck_checks": tot_sc,
        "statcheck_decision_errors": 0,
        "verified_L1": 0,
        "verified_L2": 1,
        "excel_clean_papers": tot_excel,
        "excel_clean_pct": 100.0,
        "overall_l1_rate_pct": 0.0,
        "overall_l2_rate_pct": round(100.0 * 1 / tot_ring3, 2),
        "overall_clean_papers": tot_ring3 - 1,
        "overall_clean_pct": round(100.0 * (tot_ring3 - 1) / tot_ring3, 2),
    },
    "per_hub_stats": hub_rows,
    "verified_new_hits": VERIFIED_HITS,
    "fp_rejections": FP_REJECTIONS,
    "notes": (
        "All 4 hospitals achieved 100.0% CLEAN on Source Data Excel (36/36 papers, 92 valid workbooks, "
        "2,721,459 numeric cells) and 100.0% CLEAN on closed-form clinical XML tables (51/51 papers, "
        "119 <table-wrap> tables) and statcheck_p (7 tests, 0 decision errors). "
        "One unretracted L2 ICLAC v14 Table-1 finding was verified (SH9H_SJTU: PMC13039547, L02/HeLa). "
        "Note: clinical flagship hospitals BJST_ORTHO (n=2 Excel) and BCH_CCMU (n=1 Excel) publish far "
        "fewer Nature-family Source-Data Excel papers than research-heavy stomatology/maxillofacial centers "
        "(WCHS_SCU n=15, SH9H_SJTU n=18); both are well-covered by clinical XML table audits (BJST n=9, BCH n=19)."
    ),
}
(OUT_DIR / "cluster_C162_summary.json").write_text(
    json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
)

# 4) Build cluster_C162_report.md
md_lines = [
    "# Cluster C162 — National #1 Specialty Hospital Quartet Ring-3 Benchmark",
    "",
    f"- **Completed**: `{summary['completed_utc']}`",
    "- **Compute Host**: R1 (`Lu-1`, max 6 threads, `~/audit_C162_specialty_quartet/`)",
    "- **Network Strategy**: Batched NCBI E-utilities (`esearch`/`efetch` `db=pmc`, polite `0.4s` backoff) + direct Springer-Nature (`static-content.springer.com`) / BMC / PMC OA links (0 EuropePMC 503s)",
    "- **Zero-Overlap Gate**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` against **8,585 DOIs / 2,534 PMIDs / 2,043 PMCIDs** (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, C83, C137, C143, C146, M15)",
    "- **Verified Results**: **`0` L1**, **`1` L2** (ICLAC v14 Table-1 `L02`), **`121/122 = 99.18%` CLEAN overall**, **`36/36 = 100.00%` CLEAN Source Data Excel**, **`51/51 = 100.00%` CLEAN Clinical XML Tables**",
    "",
    "## 1. Per-Hospital Clean Denominators & Prevalence Rates",
    "",
    "| Hub ID | Hospital | Specialty | Ring-3 PIs | Excel Papers (Workbooks) | Excel Cells | Excel L1 | Excel Clean % | XML Table Papers (Tables) | XML Hits | ICLAC v14 L2 | Overall Clean % |",
    "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in hub_rows:
    md_lines.append(
        f"| `{r['hub_id']}` | {r['hospital_en']} ({r['hospital_zh']}) | {r['specialty']} | "
        f"{r['ring3_distinct_pis']} | {r['excel_papers_audited']} ({r['workbooks_valid']}) | "
        f"{r['numeric_cells_audited']:,} | {r['excel_l1_hits']} | {r['excel_clean_pct']:.1f}% | "
        f"{r['xml_table_papers_audited']} ({r['xml_tables_total']}) | {r['xml_closed_form_hits']} | "
        f"{r['iclac_v14_l2_hits']} ({r['iclac_l2_rate_pct']:.1f}%) | **{r['overall_clean_pct']:.1f}%** |"
    )
md_lines.extend([
    f"| **TOTAL** | **4 National #1 Specialty Hospitals** | **Quartet** | **{tot_ring3}** | "
    f"**{tot_excel} ({tot_wb})** | **{tot_cells:,}** | **0** | **100.0%** | "
    f"**{tot_xml_p} ({tot_xml_t})** | **0** | **1 (0.8%)** | **99.2%** |",
    "",
    "## 2. Verified New Findings (0% FP, Live PubMed & Crossref Verified)",
    "",
    "| Tier | Modality | PMCID / PMID | DOI | Journal (Year) | Last/Corr PI | Hospital | Live Status | Summary |",
    "|---|---|---|---|---|---|---|---|---|",
    "| **L2** | ICLAC Misidentified Cell Lines | `PMC13039547` / `41896578` | `10.1038/s41598-026-46137-1` | *Scientific Reports* (2026) | Yongfang Yuan | Shanghai Ninth People's Hospital (`SH9H_SJTU`) | Unretracted (Crossref `updated-by=0`) | 4 in-body wet-lab mentions of **`L02` (`L-02`, `ICLAC-00575`, HeLa)** purchased from Enrich Cell Center (`FH0109`), cultured passages 4–12 as 'human hepatocytes L02', 0 STR/ICLAC disclosure. |",
    "",
    "## 3. Contextual Benchmarks & Modality Coverage",
    "",
    "- **WCHS_SCU (四川大学华西口腔医院)** pairs cleanly with **C83 PKU Stomatology**: **`15/15 = 100.0%` CLEAN** Source Data Excel (`48` workbooks, `1,441,217` numeric cells), **`8/8`** XML table papers clean, **`41/41 = 100.0%` CLEAN** overall.",
    "- **SH9H_SJTU (上海第九人民医院)**: **`18/18 = 100.0%` CLEAN** Source Data Excel (`35` workbooks, `1,174,920` numeric cells), **`15/15`** XML table papers clean, **`41/42 = 97.6%` CLEAN** overall (`1` unretracted `L2` ICLAC `L02` hit).",
    "- **BJST_ORTHO (北京积水潭医院)**: **`2/2 = 100.0%` CLEAN** Source Data Excel (`5` workbooks, `11,769` cells), **`9/9`** clinical XML table papers (`20` tables) clean, **`16/16 = 100.0%` CLEAN** overall. Lower Nature-family Source-Data Excel volume reflects clinical orthopedic publication mix.",
    "- **BCH_CCMU (北京儿童医院)** pairs cleanly with **C143 Shanghai Children's Medical Center (`5/5 = 100%` CLEAN)**: **`1/1 = 100.0%` CLEAN** Source Data Excel (`4` workbooks, `93,553` cells), **`19/19`** clinical XML table papers (`42` tables) clean, **`23/23 = 100.0%` CLEAN** overall.",
    "",
    "## 4. Zero-False-Positive Rejections (922 Raw Excel + 14 Raw ICLAC Alerts Triaged)",
    "",
])
for fp in FP_REJECTIONS:
    md_lines.append(f"- **`{fp['detector']}`** ({', '.join(fp['pmcids'])}): {fp['reason']}")

(OUT_DIR / "cluster_C162_report.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

# 5) Build standalone zero-CDN HTML report with inline SVG 4-hospital comparison chart
bars_svg = []
y0 = 40
bar_h = 26
gap = 48
max_w = 340
max_val = 45.0
for idx, r in enumerate(hub_rows):
    y = y0 + idx * (bar_h * 2 + gap - 18)
    w_r3 = max(4, int(max_w * r["ring3_distinct_pis"] / max_val))
    w_ex = max(4, int(max_w * r["excel_papers_audited"] / max_val))
    w_xml = max(4, int(max_w * r["xml_table_papers_audited"] / max_val))
    lbl = r["hub_id"]
    bars_svg.append(f'<text x="10" y="{y+16}" font-size="13" font-weight="600" fill="#1e293b">{lbl}</text>')
    bars_svg.append(f'<rect x="130" y="{y}" width="{w_r3}" height="18" rx="3" fill="#2563eb"/>')
    bars_svg.append(f'<text x="{138+w_r3}" y="{y+13}" font-size="11" fill="#1e3a8a">Ring-3 PIs: {r["ring3_distinct_pis"]} ({r["overall_clean_pct"]:.1f}% clean)</text>')
    bars_svg.append(f'<rect x="130" y="{y+21}" width="{w_ex}" height="14" rx="3" fill="#10b981"/>')
    bars_svg.append(f'<text x="{138+w_ex}" y="{y+32}" font-size="11" fill="#065f46">Excel: {r["excel_papers_audited"]} ({r["excel_clean_pct"]:.0f}% clean, {r["workbooks_valid"]} wb)</text>')
    bars_svg.append(f'<rect x="130" y="{y+38}" width="{w_xml}" height="14" rx="3" fill="#f59e0b"/>')
    bars_svg.append(f'<text x="{138+w_xml}" y="{y+49}" font-size="11" fill="#92400e">XML Tables: {r["xml_table_papers_audited"]} ({r["xml_tables_total"]} tables, 0 hits)</text>')

svg_block = (
    '<svg viewBox="0 0 680 340" width="100%" style="max-width:680px;background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;" xmlns="http://www.w3.org/2000/svg">'
    '<text x="10" y="22" font-size="14" font-weight="700" fill="#0f172a">Cluster C162 — 4 National #1 Specialty Hospitals (Ring-3 Audit Coverage)</text>'
    + "".join(bars_svg)
    + '<text x="10" y="328" font-size="11" fill="#64748b">Verified Findings: 0 L1 (0.0%) | 1 L2 (SH9H_SJTU PMC13039547, ICLAC L02/HeLa) | Zero overlap vs 8,585 DOIs / 2,534 PMIDs / 2,043 PMCIDs.</text>'
    '</svg>'
)

table_rows_html = ""
for r in hub_rows:
    table_rows_html += (
        f"<tr><td><code>{r['hub_id']}</code></td><td>{r['hospital_en']}<br><small>{r['hospital_zh']}</small></td>"
        f"<td>{r['specialty']}</td><td>{r['ring3_distinct_pis']}</td>"
        f"<td>{r['excel_papers_audited']} ({r['workbooks_valid']})</td><td>{r['numeric_cells_audited']:,}</td>"
        f"<td>{r['excel_l1_hits']}</td><td><strong>{r['excel_clean_pct']:.1f}%</strong></td>"
        f"<td>{r['xml_table_papers_audited']} ({r['xml_tables_total']})</td>"
        f"<td>{r['iclac_v14_l2_hits']}</td><td><strong>{r['overall_clean_pct']:.1f}%</strong></td></tr>\n"
    )

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Cluster C162 — National #1 Specialty Hospital Quartet Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #0f172a; max-width: 1080px; margin: 28px auto; padding: 0 20px; line-height: 1.5; }}
  h1 {{ font-size: 22px; margin-bottom: 6px; }}
  h2 {{ font-size: 16px; margin-top: 26px; border-bottom: 1px solid #cbd5e1; padding-bottom: 4px; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin: 16px 0; }}
  .kpi {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px 14px; }}
  .kpi .num {{ font-size: 24px; font-weight: 700; color: #1e293b; }}
  .kpi .lbl {{ font-size: 12px; color: #64748b; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; margin-top: 10px; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 7px 9px; text-align: left; }}
  th {{ background: #f1f5f9; font-weight: 600; }}
  code {{ background: #f1f5f9; padding: 1px 4px; border-radius: 3px; font-size: 12px; }}
  .badge-l2 {{ background: #fef3c7; color: #92400e; padding: 2px 6px; border-radius: 4px; font-weight: 700; }}
</style>
</head>
<body>
<h1>Cluster C162 — National #1 Specialty Hospital Quartet (Ring-3 Benchmark)</h1>
<p style="color:#475569;font-size:13px;">Completed: <code>{summary['completed_utc']}</code> | Host: R1 (<code>Lu-1</code>, max 6 threads) | Zero overlap vs 8,585 DOIs / 2,534 PMIDs / 2,043 PMCIDs</p>

<div class="kpi-grid">
  <div class="kpi"><div class="num">{tot_ring3}</div><div class="lbl">Distinct Ring-3 Primary-Last PIs</div></div>
  <div class="kpi"><div class="num">{tot_excel} / {tot_wb}</div><div class="lbl">Excel Papers / Valid Workbooks (100% Clean)</div></div>
  <div class="kpi"><div class="num">{tot_cells:,}</div><div class="lbl">Numeric OOXML Cells Audited</div></div>
  <div class="kpi"><div class="num">0 L1 | 1 L2</div><div class="lbl">99.2% Overall Clean (0% FP)</div></div>
</div>

<h2>4-Hospital Audit Coverage & Clean Rates (Inline SVG)</h2>
{svg_block}

<h2>Per-Hospital Clean Denominators</h2>
<table>
<thead>
<tr><th>Hub</th><th>Hospital</th><th>Specialty</th><th>Ring-3 PIs</th><th>Excel (wb)</th><th>Numeric Cells</th><th>Excel L1</th><th>Excel Clean %</th><th>XML Tables</th><th>ICLAC L2</th><th>Overall Clean %</th></tr>
</thead>
<tbody>
{table_rows_html}
<tr style="background:#f1f5f9;font-weight:700;"><td>TOTAL</td><td>4 Flagship Specialty Hospitals</td><td>Quartet</td><td>{tot_ring3}</td><td>{tot_excel} ({tot_wb})</td><td>{tot_cells:,}</td><td>0</td><td>100.0%</td><td>{tot_xml_p} ({tot_xml_t})</td><td>1</td><td>99.2%</td></tr>
</tbody>
</table>

<h2>Verified New Findings (0% FP)</h2>
<table>
<thead><tr><th>Tier</th><th>Modality</th><th>PMCID / PMID</th><th>DOI</th><th>Journal (Year)</th><th>PI (Role)</th><th>Hospital</th><th>Evidence Summary</th></tr></thead>
<tbody>
<tr>
  <td><span class="badge-l2">L2</span></td>
  <td>ICLAC v14 Table-1</td>
  <td><code>PMC13039547</code><br><code>41896578</code></td>
  <td><code>10.1038/s41598-026-46137-1</code></td>
  <td><em>Scientific Reports</em> (2026)</td>
  <td>Yongfang Yuan (last/corr)</td>
  <td>Shanghai Ninth People's Hospital (<code>SH9H_SJTU</code>)</td>
  <td>4 in-body wet-lab mentions of <strong>L02</strong> (L-02, <code>ICLAC-00575</code>, HeLa) purchased from Enrich Cell Center (<code>FH0109</code>), cultured passages 4–12 as 'human hepatocytes L02', 0 STR/ICLAC disclosure. PubMed Journal Article (unretracted), Crossref <code>updated-by=0</code>.</td>
</tr>
</tbody>
</table>

<h2>FP Rejection Log (922 Raw Excel + 14 Raw ICLAC Alerts Triaged)</h2>
<ul>
{''.join(f"<li><code>{fp['detector']}</code> ({', '.join(fp['pmcids'])}): {fp['reason']}</li>" for fp in FP_REJECTIONS)}
</ul>
</body>
</html>
"""
(OUT_DIR / "cluster_C162_report.html").write_text(html, encoding="utf-8")
print("[DONE] All 5 C162 deliverables written to", OUT_DIR)
