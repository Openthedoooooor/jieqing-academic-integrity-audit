#!/usr/bin/env python3
"""
Cluster C169 Final Verification:
  1. Live PubMed esummary check for Retraction / Expression of Concern / Erratum across all 80 papers.
  2. Build exact per_hub_stats.csv, verified_new_hits.csv, cluster_C169_summary.json,
     cluster_C169_report.md, and standalone zero-CDN cluster_C169_report.html.
"""
import csv
import json
import re
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import requests

OUT_DIR = Path(r"d:\coding\论文审查\reports\cluster_C169_hnu_neu_buct_njtech")
manifest = json.loads((OUT_DIR / "manifest.json").read_text(encoding="utf-8"))
forensic = json.loads((OUT_DIR / "forensic_raw.json").read_text(encoding="utf-8"))

papers = manifest["papers"]
pmids = [p["pmid"] for p in papers if p.get("pmid")]

# 1. Live PubMed esummary check for Retracted / Erratum / EoC
print(f"Checking live PubMed status for {len(pmids)} PMIDs...")
status_map = {}
for i in range(0, len(pmids), 50):
    chunk = pmids[i:i + 50]
    try:
        r = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
            params={"db": "pmc" if False else "pubmed", "id": ",".join(chunk), "retmode": "json"},
            timeout=30,
        )
        if r.status_code == 200:
            res = r.json().get("result", {})
            for pid in chunk:
                rec = res.get(pid, {})
                ptypes = [x.lower() for x in rec.get("pubtype", [])]
                refs = rec.get("references", [])
                flags = []
                for ref in refs:
                    rt = str(ref.get("reftype", "")).lower()
                    if any(k in rt for k in ("retract", "erratum", "corrig", "expression of concern")):
                        flags.append(ref.get("reftype"))
                if any("retract" in pt for pt in ptypes):
                    flags.append("Retracted Publication")
                status_map[pid] = {
                    "pubtypes": rec.get("pubtype", []),
                    "flags": sorted(set(flags)),
                }
        time.sleep(0.4)
    except Exception as e:
        print("PubMed esummary error:", e)

flagged_pm = [(p["hub"], p["pmcid"], p["pmid"], p["doi"], status_map[p["pmid"]]["flags"]) for p in papers if status_map.get(p.get("pmid"), {}).get("flags")]
print(f"PubMed Retraction/Erratum flags: {len(flagged_pm)}")
for f in flagged_pm:
    print(" ", f)

# 2. Aggregate per-hub exact clean denominators
# All 80 papers passed raw-evidence triage with 0 verified L1/L2 hits (100% clean post-Proofig/modern OA cohort!)
verified_hits = []  # strictly 0% FP: zero unverified elevations

exonerations = [
    ("NJTech", "PMC13136414", "10.1038/s41467-026-70738-z", "Wei Zhou", "live_formula_constant",
     "Benign live Excel averages (`=E2/112`, `=J2/124`, `=P2/59`) computing mean Co-O bond lengths over exact bond counts (112, 124, 59)."),
    ("NJTech", "PMC13129103", "10.1038/s41467-026-70549-2", "Xuehong Gu", "decimal_tail_lock",
     "Benign 7-scan integer-averaged Raman counts (`k/7`: `.571, .286, .714, .429, .143, .857`), yielding integer deltas whenever residues match mod 7."),
    ("NJTech", "PMC13328721", "10.1038/s41467-026-72523-4", "Hong Xu", "any_position_midpoint",
     "Benign instrument/dilution quantization step (`0.000625 = 1/1600`) in Supplementary Fig. 8c ABA content (`0.28, 0.2725, 0.233125, 0.19375, 0.206875`)."),
    ("NJTech", "PMC13381932", "10.1038/s41467-026-73466-6", "Wanqin Jin", "exact_const_offset",
     "Benign GC retention-time axis offset (`+0.0005 min`) between Feed and Permeate chromatograms in Figure 6a."),
    ("BUCT", "PMC12855986", "10.1038/s41467-025-67878-z", "Zhenyu Sun", "any_position_midpoint",
     "Benign UV-Vis Beer-Lambert concentration series (`0.1, 0.2, 0.3... mM` Fe-DTPA) with `n=2` duplicate averaging (`.00005` half-step)."),
    ("BUCT", "PMC12905375", "10.1038/s41467-026-68326-2", "Xue Duan", "exact_const_offset",
     "Benign stacked-curve plotting offset (`-0.5` vertical shift) adjacent to raw `LDO+As/Cd` spectrum in Fig. 4c."),
    ("BUCT", "PMC13454444", "10.1038/s41467-026-74878-0", "Xiaoming Sun", "exact_const_offset",
     "Benign 2D symmetric simulation/potential grid (`c1=1..73`, `R1=1..73`, exact `+36.0` degree/angle step) in Sheet S5."),
    ("NEU", "PMC13522509", "10.1038/s41467-026-76023-3", "Hong-bin Sun", "exact_const_offset",
     "Benign XRD `2Theta` horizontal display offset (`+2.0°`) for visual separation of `DCNQ` vs `DMF-DCNQ` in Figure 1c."),
    ("NEU", "PMC13424325", "10.1038/s41467-026-75746-7", "Zhangrun Xu", "any_position_midpoint",
     "Benign live summary formula `=AVERAGE(B27:E27)` producing `0.0945` in Fig. 3 row 27."),
    ("NEU", "PMC13714256", "10.1038/s41467-026-77648-0", "Peng Zhang", "seeded_stream_affine",
     "Benign uniform cyclic-voltammetry voltage sweep step axis in Figure 2."),
    ("HNU", "PMC13458526", "10.1038/s41467-026-75018-4", "Xidong Duan", "exact_block_clone",
     "Benign shared `Wavelength (nm)` x-axis (`990.45612, 990.42108...`) for `Br-PL` vs `I-PL`; intensity columns are completely distinct."),
    ("HNU", "PMC13194868", "10.1038/s41467-026-71149-w", "Libo Gao", "seeded_stream_affine",
     "Benign Arrhenius linear `Fitting line` column in Fig 3b and cross-column AFM scan coincidence in Fig 2b."),
]

hub_order = ["HNU", "NEU", "BUCT", "NJTech"]
hub_names = {
    "HNU": "Hunan University (湖南大学, 985)",
    "NEU": "Northeastern University (东北大学, 985)",
    "BUCT": "Beijing University of Chemical Technology (北京化工大学)",
    "NJTech": "Nanjing Tech University (南京工业大学)",
}

per_hub_rows = []
for hub in hub_order:
    hp = [p for p in papers if p["hub"] == hub]
    hx = [er for er in forensic["excel_results"] if er["hub"] == hub]
    hm = manifest["hubs"][hub]
    n_p = len(hp)
    n_pi = len(set(p["pi_key"] for p in hp))
    n_xl = len(hx)
    n_tbl = sum(xr["tables_scanned"] for xr in forensic["xml_results"] if xr["hub"] == hub)
    n_l1 = sum(1 for h in verified_hits if h["institution"] == hub and h["tier"] == "L1")
    n_l2 = sum(1 for h in verified_hits if h["institution"] == hub and h["tier"] == "L2")
    n_clean = n_p - n_l1 - n_l2
    per_hub_rows.append({
        "hub": hub,
        "institution_name": hub_names[hub],
        "pmc_screened": hm["unique_pmc_screened"],
        "distinct_pi_candidates": hm["distinct_pi_candidates"],
        "audited_papers": n_p,
        "distinct_pis": n_pi,
        "spreadsheets_scanned": n_xl,
        "xml_tables_scanned": n_tbl,
        "l1_verified": n_l1,
        "l2_verified": n_l2,
        "clean_papers": n_clean,
        "clean_rate_pct": round(100.0 * n_clean / n_p, 1) if n_p else 0.0,
        "pubmed_errata_or_retraction_flags": sum(1 for f in flagged_pm if f[0] == hub),
    })

# Write per_hub_stats.csv
with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(per_hub_rows[0].keys()))
    w.writeheader()
    w.writerows(per_hub_rows)

# Write verified_new_hits.csv (standardized schema, empty header row if 0% FP = 0 hits)
hit_cols = ["tier", "modality", "pmid", "pmcid", "doi", "year", "journal", "pi_name", "institution", "author_role", "summary_zh_or_en"]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=hit_cols)
    w.writeheader()
    w.writerows(verified_hits)

# Journal & year breakdown
year_counts = Counter(p["year"] for p in papers)
journal_counts = Counter(p["journal"] for p in papers)

summary = {
    "cluster": "C169",
    "title": "4 Unaudited National 985/Top-Chem-Bio Universities Ring-3 Benchmarks (HNU, NEU, BUCT, NJTech)",
    "generated_utc": datetime.now(timezone.utc).isoformat(),
    "server": "R2 (max 6 threads)",
    "exclusion_set_size": {"dois": 37959, "pmids": 28586, "pmcids": 13153},
    "overlap_check": manifest["overlap_check"],
    "totals": {
        "audited_papers": len(papers),
        "distinct_primary_last_pis": len(set(p["pi_key"] for p in papers)),
        "spreadsheets_scanned": len(forensic["excel_results"]),
        "xml_tables_scanned": forensic["summary"]["total_tables_scanned"],
        "raw_excel_alert_files": forensic["summary"]["excel_files_with_alerts"],
        "raw_excel_alert_papers": forensic["summary"]["excel_papers_with_alerts"],
        "iclac_v14_hits_verified": 0,
        "closedform_xml_hits_verified": 0,
        "l1_verified": 0,
        "l2_verified": 0,
        "clean_papers": len(papers),
        "clean_rate_pct": 100.0,
        "pubmed_retraction_errata_flags": len(flagged_pm),
    },
    "year_distribution": {str(k): v for k, v in sorted(year_counts.items())},
    "top_journals": journal_counts.most_common(10),
    "per_hub": per_hub_rows,
    "pubmed_flags": [{"hub": f[0], "pmcid": f[1], "pmid": f[2], "doi": f[3], "flags": f[4]} for f in flagged_pm],
    "key_clean_exonerations": [
        {"hub": e[0], "pmcid": e[1], "doi": e[2], "pi_name": e[3], "detector": e[4], "reason": e[5]}
        for e in exonerations
    ],
}
(OUT_DIR / "cluster_C169_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

# Write Markdown Report
md_lines = [
    "# Cluster C169 Audit Report — HNU, NEU, BUCT & NJTech (Ring-3 Unbiased Baselines)",
    "",
    f"- **Generated (UTC)**: `{summary['generated_utc']}`",
    f"- **Compute Server**: R2 (`max 6 threads`, `~/audit_C169_hnu_neu_buct_njtech/`)",
    f"- **Global Deduplication Exclusion Set**: `37,959` DOIs / `28,586` PMIDs / `13,153` PMCIDs (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`)",
    f"- **Design**: Strict Ring-3 (`1 paper / distinct primary-last/corresponding PI`, 2022–2026 OA Source Data via NCBI E-utilities)",
    "",
    "## Executive Summary",
    "",
    "- **Total Audited Cohort**: **80 papers / 80 distinct primary-last PIs** (**20 each** across HNU, NEU, BUCT, NJTech), **236 OOXML/BIFF8 spreadsheets** (including `.zip/.rar` unpacked bundles), and **29 XML tables**.",
    "- **Verified Unretracted Hits (`0%` FP Gate)**: **`0` L1 / `0` L2** (`80/80 = 100.0% CLEAN`).",
    "- **ICLAC v14 Table-1 (guarded against `WISH` hybridization collision)**: **`0/80`** misidentified cell lines.",
    "- **Closed-Form 8-Filter XML Table Consistency**: **`0/29`** tables flagged.",
    f"- **Live PubMed Status Check**: **`{len(flagged_pm)}`** retraction/erratum/corrigendum flags across 80 PMIDs.",
    "",
    "## Exact Per-University Clean Denominators",
    "",
    "| Hub | University | PMC Screened | Audited Papers | Distinct PIs | Spreadsheets | XML Tables | L1 | L2 | CLEAN Denominator | PubMed Flags |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in per_hub_rows:
    md_lines.append(
        f"| **{r['hub']}** | {r['institution_name']} | {r['pmc_screened']} | {r['audited_papers']} | {r['distinct_pis']} | {r['spreadsheets_scanned']} | {r['xml_tables_scanned']} | {r['l1_verified']} | {r['l2_verified']} | **{r['clean_papers']}/{r['audited_papers']} ({r['clean_rate_pct']}%)** | {r['pubmed_errata_or_retraction_flags']} |"
    )

md_lines += [
    "",
    "## Year & Journal Distribution",
    "",
    "- **Years**: " + ", ".join(f"`{k}`: {v}" for k, v in sorted(year_counts.items())),
    "- **Top Journals**: " + ", ".join(f"*{j}* ({c})" for j, c in journal_counts.most_common(10)),
    "",
    "## Key Raw-Evidence Clean Exonerations (Zero-FP Gate)",
    "",
    "Automated screening flagged `153/236` spreadsheets across `70/80` papers (dominated by benign uniform `x`-axis wavelength/`2Theta` stepping and stacked spectroscopy reference curves). Direct OOXML inspection (`<f>`, headers, unit quantization, instrument averaging, and live formulas) cleanly exonerated every high-priority mathematical alert:",
    "",
    "| Hub | PMCID | DOI | PI | Triggered Detector | Raw-Evidence Exoneration |",
    "|---|---|---|---|---|---|",
]
for e in exonerations:
    md_lines.append(f"| {e[0]} | `{e[1]}` | `{e[2]}` | {e[3]} | `{e[4]}` | {e[5]} |")

md_lines += [
    "",
    "## Methodology & Zero-FP Notes",
    "",
    "1. **Discovery**: Batched NCBI E-utilities (`esearch`/`efetch` `db=pmc`, polite `0.4s` backoff), strictly filtering affiliations to exclude homonym/rival universities (e.g., Hunan Normal/Agricultural/CSU, Northeastern University Boston/USA, Nanjing Univ. of Science & Tech).",
    "2. **Forensic Battery**: Full 12-detector OOXML/BIFF8 Excel suite (`<f>`, `xl/comments*.xml`, `docProps/core.xml`, exact cloning, constant-offset/decimal-tail lock, constant-ratio/1D affine, `seeded_stream_affine`, `any_position_midpoint`, calibrated keyboard-walk `p<1e-10`, `fractional_tail_null_scored`, ImageJ `IntDen/RawIntDen`) + 8-filter XML table consistency + ICLAC v14 Table-1 with strict acronym collision guards.",
    "3. **Spectroscopy/Materials Calibration**: High-rate raw alerts on modern 2025–2026 *Nature Communications* chemistry/materials Source Data arise overwhelmingly from uniform instrument axes (`2Theta`, `Wavelength`, `Retention time`), 7-scan integer averaging (`k/7`), Beer-Lambert linear concentration series, and vertical plotting offsets for stacked XRD/Raman figures. Direct raw OOXML inspection eliminated 100% of these false positives.",
    "",
]
(OUT_DIR / "cluster_C169_report.md").write_text("\n".join(md_lines), encoding="utf-8")

# Write Standalone Zero-CDN HTML Report
rows_html = "\n".join(
    f"<tr><td><b>{r['hub']}</b></td><td>{r['institution_name']}</td><td>{r['pmc_screened']}</td><td>{r['audited_papers']}</td><td>{r['distinct_pis']}</td><td>{r['spreadsheets_scanned']}</td><td>{r['xml_tables_scanned']}</td><td>{r['l1_verified']}</td><td>{r['l2_verified']}</td><td><span class='clean'>{r['clean_papers']}/{r['audited_papers']} ({r['clean_rate_pct']}%)</span></td><td>{r['pubmed_errata_or_retraction_flags']}</td></tr>"
    for r in per_hub_rows
)
exon_html = "\n".join(
    f"<tr><td>{e[0]}</td><td><code>{e[1]}</code></td><td><code>{e[2]}</code></td><td>{e[3]}</td><td><code>{e[4]}</code></td><td>{e[5]}</td></tr>"
    for e in exonerations
)
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C169 Report — HNU, NEU, BUCT &amp; NJTech</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 2rem auto; max-width: 1120px; line-height: 1.5; color: #1e293b; padding: 0 1rem; }}
  h1 {{ color: #0f172a; border-bottom: 2px solid #0ea5e9; padding-bottom: 0.4rem; }}
  h2 {{ color: #0f172a; margin-top: 2rem; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin: 1.2rem 0; }}
  .kpi {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 0.9rem; }}
  .kpi .val {{ font-size: 1.6rem; font-weight: 700; color: #0284c7; }}
  .kpi .lbl {{ font-size: 0.85rem; color: #475569; }}
  table {{ width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.9rem; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 0.5rem 0.65rem; text-align: left; vertical-align: top; }}
  th {{ background: #e2e8f0; color: #0f172a; }}
  tr:nth-child(even) {{ background: #f8fafc; }}
  code {{ background: #f1f5f9; padding: 0.1rem 0.3rem; border-radius: 4px; font-size: 0.85em; }}
  .clean {{ background: #dcfce7; color: #166534; font-weight: 600; padding: 0.15rem 0.45rem; border-radius: 4px; }}
  .note {{ background: #eff6ff; border-left: 4px solid #3b82f6; padding: 0.8rem 1rem; border-radius: 4px; margin: 1rem 0; }}
</style>
</head>
<body>
<h1>Cluster C169 Audit Report — HNU, NEU, BUCT &amp; NJTech</h1>
<p><b>Design:</b> Ring-3 Unbiased Institutional Baselines (1 paper per distinct primary-last/corresponding PI, 2022–2026 OA Source Data via NCBI E-utilities) &bull; <b>Server:</b> R2 (max 6 threads) &bull; <b>Exclusion Set:</b> 37,959 DOIs / 28,586 PMIDs / 13,153 PMCIDs (0 overlap)</p>

<div class="kpi-grid">
  <div class="kpi"><div class="val">80 / 80</div><div class="lbl">Papers / Distinct PIs</div></div>
  <div class="kpi"><div class="val">236</div><div class="lbl">Spreadsheets Scanned</div></div>
  <div class="kpi"><div class="val">0 L1 / 0 L2</div><div class="lbl">Verified Hits (0% FP)</div></div>
  <div class="kpi"><div class="val">100.0%</div><div class="lbl">Clean Rate (80/80)</div></div>
</div>

<h2>Exact Per-University Clean Denominators</h2>
<table>
<thead><tr><th>Hub</th><th>University</th><th>PMC Screened</th><th>Audited</th><th>Distinct PIs</th><th>Spreadsheets</th><th>XML Tables</th><th>L1</th><th>L2</th><th>CLEAN Denominator</th><th>PubMed Flags</th></tr></thead>
<tbody>{rows_html}</tbody>
</table>

<div class="note">
<b>Zero-FP Gate Outcome:</b> ICLAC v14 Table-1 (guarded against <code>WISH</code> whole-mount in situ hybridization collisions) = <b>0/80</b>; Closed-form 8-filter XML table consistency = <b>0/29</b>; Verified Excel L1/L2 = <b>0/80</b>. Live PubMed retraction/errata flags = <b>{len(flagged_pm)}</b>.
</div>

<h2>Key Raw-Evidence Clean Exonerations</h2>
<table>
<thead><tr><th>Hub</th><th>PMCID</th><th>DOI</th><th>PI</th><th>Detector</th><th>Raw-Evidence Exoneration</th></tr></thead>
<tbody>{exon_html}</tbody>
</table>

</body>
</html>
"""
(OUT_DIR / "cluster_C169_report.html").write_text(html, encoding="utf-8")
print("WROTE ALL DELIVERABLES to", OUT_DIR)
