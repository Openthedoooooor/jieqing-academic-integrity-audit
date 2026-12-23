#!/usr/bin/env python3
import csv, json, os, html
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\cluster_C174_shuzhu_srrsh_wmu1_suda1")
OUT.mkdir(parents=True, exist_ok=True)

# 1. verified_new_hits.csv (0 new L1/L2 hits — strict 0% FP)
hits_csv = OUT / "verified_new_hits.csv"
with open(hits_csv, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["tier","modality","pmid","pmcid","doi","year","journal","pi_name","institution","author_role","summary_zh_or_en"])

# 2. per_hub_stats.csv (exact clean denominators)
hub_rows = [
    {
        "hub_id": "SHU_ZHU_R1",
        "arm": "Arm 1 (C150 Ring-1 Escalation)",
        "target_label": "Shu Zhu / Shu Jeffrey Zhu (朱书, ZJU SRRSH / USTC)",
        "era": "2018-2026",
        "papers_total": 18,
        "distinct_pis": 1,
        "papers_with_excel": 3,
        "excel_workbooks_scanned": 19,
        "papers_with_pmc_xml": 16,
        "verified_l1": 0,
        "verified_l2": 0,
        "info_l3_typos": 0,
        "clean_papers": 18,
        "clean_pct": 100.0,
        "notes": "Seed paper 10.1038/s41564-026-02411-6 (PMID 42477069, CV=7.40e-10 exact 0.3703599495x ratio) excluded. Only 3/18 non-seed OA papers deposit Excel Source Data (17 workbooks from Nat Biomed Eng 2022 10.1038/s41551-022-00903-4).",
    },
    {
        "hub_id": "SRRSH",
        "arm": "Arm 2 (Ring-3 Teaching Hospital)",
        "target_label": "Sir Run Run Shaw Hospital, Zhejiang University (浙大邵逸夫医院, excl. Shu Zhu & Hongchuan Jin)",
        "era": "2021-2026",
        "papers_total": 20,
        "distinct_pis": 20,
        "papers_with_excel": 17,
        "excel_workbooks_scanned": 43,
        "papers_with_pmc_xml": 19,
        "verified_l1": 0,
        "verified_l2": 0,
        "info_l3_typos": 0,
        "clean_papers": 20,
        "clean_pct": 100.0,
        "notes": "1 paper per distinct primary-last PI. Automated alerts in 41963334 (DESeq2 norm), 41730886 (log2(e)=1.4427 + shared PCoA patients), and 42754708 (CFU inoculum CI norm) all verified benign.",
    },
    {
        "hub_id": "WMU1",
        "arm": "Arm 2 (Ring-3 Teaching Hospital)",
        "target_label": "First Affiliated Hospital of Wenzhou Medical University (温州医科大学附属第一医院)",
        "era": "2021-2026",
        "papers_total": 20,
        "distinct_pis": 20,
        "papers_with_excel": 13,
        "excel_workbooks_scanned": 50,
        "papers_with_pmc_xml": 20,
        "verified_l1": 0,
        "verified_l2": 0,
        "info_l3_typos": 1,
        "clean_papers": 20,
        "clean_pct": 100.0,
        "notes": "1 paper per distinct primary-last PI. 1 benign L3 single-cell typo noted: 10.1038/s41467-026-71232-2 Fig.4 G14=1.19 (adjacent t=50s=11.2878, t=60s=11.3975). 39994201 (OS vs RFS same cohort), 38438584 (CHB re-stratification), 41253784 (distinct S1/S4/S6 tables) verified benign.",
    },
    {
        "hub_id": "SUDA1",
        "arm": "Arm 2 (Ring-3 Teaching Hospital)",
        "target_label": "First Affiliated Hospital of Soochow University (苏州大学附属第一医院)",
        "era": "2021-2026",
        "papers_total": 20,
        "distinct_pis": 20,
        "papers_with_excel": 12,
        "excel_workbooks_scanned": 20,
        "papers_with_pmc_xml": 20,
        "verified_l1": 0,
        "verified_l2": 0,
        "info_l3_typos": 0,
        "clean_papers": 20,
        "clean_pct": 100.0,
        "notes": "1 paper per distinct primary-last PI. 0 ICLAC v14 hits, 0 closed-form XML alerts, 0 Excel anomalies after 0%-FP verification.",
    },
]

stats_csv = OUT / "per_hub_stats.csv"
with open(stats_csv, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(hub_rows[0].keys()))
    w.writeheader()
    w.writerows(hub_rows)

# 3. cluster_C174_summary.json
rejected_fps = [
    {"hub":"SRRSH","pmid":"42754708","doi":"10.1038/s41564-026-02483-4","detector":"constant_ratio_zero_f","raw_signal":"Fig. 5B: k=1.7699e-6 (1/565000), k=2.0833e-6 (1/480000), k=1.1771 (565000/480000)","verdict":"BENIGN (Competitive Index normalized to inoculum CFU-Kan=565000, CFU-Chl=480000 in row 2)"},
    {"hub":"SRRSH","pmid":"41963334","doi":"10.1038/s41467-026-71563-0","detector":"constant_ratio_zero_f","raw_signal":"Table S10: 6 cols x 850-868 rows with k=0.303..0.377, CV=1.4e-10","verdict":"BENIGN (DESeq2/edgeR library-size normalization of raw RNA-seq read counts)"},
    {"hub":"SRRSH","pmid":"41730886","doi":"10.1038/s41467-026-69705-5","detector":"constant_ratio_zero_f + exact_block_clone","raw_signal":"FigS3A: k=1.44269504; Fig2D vs Fig2E PCoA coords","verdict":"BENIGN (k=1/ln(2)=log2(e) unit conversion; identical patients T20170001+ colored by Stage vs Tumor side)"},
    {"hub":"WMU1","pmid":"43145064","doi":"10.1038/s41467-026-78868-0","detector":"constant_ratio_zero_f","raw_signal":"Supp Fig 9f: k=300.0, CV=4.2e-17","verdict":"BENIGN (exact unit/scaling factor 300x)"},
    {"hub":"WMU1","pmid":"39994201","doi":"10.1038/s41467-025-57184-z","detector":"exact_block_clone","raw_signal":"Fig 4i vs Fig 4j follow-up times","verdict":"BENIGN (same clinical cohort: OS vs RFS follow-up in months=days/30)"},
    {"hub":"WMU1","pmid":"38438584","doi":"10.1038/s42003-024-05971-7","detector":"exact_block_clone","raw_signal":"Fig.S6b vs Fig.6a CHB values","verdict":"BENIGN (same CHB cohort re-stratified by fibrosis stage and HAI inflammation grade)"},
    {"hub":"WMU1","pmid":"41253784","doi":"10.1038/s41392-025-02489-0","detector":"double_upload","raw_signal":"MOESM2/MOESM5/MOESM7 60-64% overlap","verdict":"BENIGN (distinct supplementary tables S1a-e, S4, S6 sharing cohort gene/sample annotations)"},
    {"hub":"SHU_ZHU_R1","pmid":"35798834","doi":"10.1038/s41551-022-00903-4","detector":"exact_block_clone","raw_signal":"MOESM14 Sheet1 PC1/PC2 coords","verdict":"BENIGN (PCoA scatter coordinates grouped/re-listed on same sheet)"},
]

summary = {
    "cluster": "C174",
    "compute_host": "R2 (~/audit_C174_shuzhu_srrsh_wmu1_suda1/, max 6 workers)",
    "exclusion_set_size": {"dois": 40634, "pmids": 34596, "pmcids": 15129},
    "doi_overlap": 0,
    "pmid_overlap": 0,
    "totals": {
        "papers_total": 78,
        "distinct_pis_ring3": 60,
        "papers_with_excel": 45,
        "excel_workbooks_scanned": 132,
        "papers_with_pmc_xml": 75,
        "verified_new_l1": 0,
        "verified_new_l2": 0,
        "info_l3_typos": 1,
        "clean_papers": 78,
        "clean_pct": 100.0,
    },
    "seed_excluded": {
        "doi": "10.1038/s41564-026-02411-6",
        "pmid": "42477069",
        "journal": "Nature Microbiology (2026)",
        "pi": "Shu Jeffrey Zhu",
        "origin_cluster": "C150",
        "finding": "L1 exact 0.3703599495x ratio across 6/6 replicates (CV=7.40e-10) + 10-digit cross-gene float match",
    },
    "informational_l3_notes": [
        {
            "hub": "WMU1",
            "pmid": "41904174",
            "doi": "10.1038/s41467-026-71232-2",
            "journal": "Nat Commun (2026)",
            "pi": "Bozhi Ye",
            "file": "41467_2026_71232_MOESM4_ESM.xlsx",
            "sheet": "Fig.4",
            "cell": "G14",
            "detail": "OCR time-series trace (GPX4oe+H/R): t=50s is 11.2878, t=55s drops to 1.19, t=60s returns to 11.3975 (sibling replicates H=9.67-9.86, I=12.82-12.92). Likely dropped leading digit typo (e.g. 11.19->1.19), NOT fabrication."
        }
    ],
    "hubs": hub_rows,
    "rejected_benign_fps": rejected_fps,
}

with open(OUT / "cluster_C174_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

# 4. cluster_C174_report.md
md = """# Cluster C174 — Forensic Integrity Audit Report
**C150 Ring-1 Escalation (`Shu Zhu / Shu Jeffrey Zhu`, ZJU SRRSH / USTC) + 3 Yangtze River Delta Flagship Teaching Hospitals Ring-3 (`SRRSH`, `WMU1`, `SUDA1`)**

## Executive Summary
- **Zero-Overlap Verification**: Global exclusion set of **40,634 DOIs / 34,596 PMIDs / 15,129 PMCIDs** (merging C150 incl. seed `10.1038/s41564-026-02411-6` / `42477069`, C91, C92, C121, C163, `live_unique_l1_papers_master.csv`, and `findings_all_dedup.csv`). Programmatic assertions verified **`doi_overlap == 0`**, **`pmid_overlap == 0`**.
- **Cohort Scale**: **78 clean papers**, **45 Excel-bearing papers**, **132 Source Data `.xlsx/.xls` workbooks** (recursively unpacked), and **75 full-text PMC JATS XMLs**, audited on R2 (`max 6 workers`).
- **Headline Finding (0.0% FP)**:
  - **New Verified `L1`: `0`**
  - **New Verified `L2`: `0`**
  - **Informational `L3` typo: `1`** (`WMU1` `10.1038/s41467-026-71232-2` `Fig.4 G14=1.19` in OCR time-series between `11.2878` and `11.3975`).
  - **Arm 1 (`SHU_ZHU_R1`)**: **`18/18` (`100.0%`) CLEAN** across all accessible non-seed 2018–2026 OA artifacts (`19` Excel workbooks across `3/18` papers; `16` PMC XMLs). The C150 *Nature Microbiology* 2026 L1 (`10.1038/s41564-026-02411-6`, `CV=7.40e-10`) remains an **isolated single-paper finding** within publicly available Source Data; caveat that `15/18` non-seed Shu Zhu papers do not deposit public Excel Source Data.
  - **Arm 2 (`SRRSH`, `WMU1`, `SUDA1`)**: **`60/60` (`100.0%`) CLEAN** across `60` distinct primary-last PIs (`42/60 = 70.0%` Excel-bearing, `113` Excel workbooks, `59` PMC XMLs).

## Exact Clean Denominators per Hub

| Hub | Arm | Era | Papers | Distinct PIs | Excel Papers | Workbooks | PMC XMLs | New L1 | New L2 | L3 Typos | Clean % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SHU_ZHU_R1` | Arm 1 (Ring-1) | 2018–2026 | 18 | 1 | 3 | 19 | 16 | **0** | **0** | 0 | **100.0%** |
| `SRRSH` *(excl. Shu Zhu & Hongchuan Jin)* | Arm 2 (Ring-3) | 2021–2026 | 20 | 20 | 17 | 43 | 19 | **0** | **0** | 0 | **100.0%** |
| `WMU1` | Arm 2 (Ring-3) | 2021–2026 | 20 | 20 | 13 | 50 | 20 | **0** | **0** | 1 | **100.0%** |
| `SUDA1` | Arm 2 (Ring-3) | 2021–2026 | 20 | 20 | 12 | 20 | 20 | **0** | **0** | 0 | **100.0%** |
| **TOTAL** | **C174** | **2018–2026** | **78** | **61** | **45** | **132** | **75** | **0** | **0** | **1** | **100.0%** |

## Key Arm 1 Finding: `Shu Zhu / Shu Jeffrey Zhu` (`SHU_ZHU_R1`)
- **Seed excluded**: *Nature Microbiology* 2026 (`10.1038/s41564-026-02411-6`, `PMID 42477069`) — `6/6` exact `0.3703599495×` ratio (`CV = 7.40e-10`) + 10-digit cross-gene float match (`core.xml` `creator='涂。'`, `lastModifiedBy='有云轨的古洛邑'`).
- **Non-seed Excel workbooks audited (19 total)**:
  - `10.1038/s41551-022-00903-4` (*Nat Biomed Eng* 2022, last/senior): **17 Excel workbooks** (`MOESM3..MOESM19`), all passed zero-formula constant-ratio (`n>=4, CV<1e-6`), exact clone, affine, offset, midpoint, and keyboard-walk checks. (`MOESM14` repeated `PC1`/`PC2` values confirmed as grouped scatter-plot re-listings.)
  - `10.1038/s41467-021-25803-0` (*Nat Commun* 2021, middle): `1` workbook (`creator='Hao Song'`), CLEAN.
  - `10.1186/s12967-024-05922-0` (*J Transl Med* 2024, middle): `1` workbook (`creator='zhangziyi'`), CLEAN.
- **Coverage limitation**: `15/18` non-seed Shu Zhu papers (incl. *Cell* 2021, *Cell Host Microbe* 2025, *PNAS* 2024, *Sci Adv* 2021/2023) have full-text XML audited (`0` closed-form, `0` ICLAC v14) but do not deposit public Source Data Excel files.

## Zero-FP Rejection Log (Automated Alerts Verified Benign)
| Hub | PMID / DOI | Trigger | Raw-Evidence Verdict |
|---|---|---|---|
| `SRRSH` | `42754708` / `10.1038/s41564-026-02483-4` | `constant_ratio_zero_f` | **BENIGN**: Competitive Index normalized to inoculum `CFU-Kan=565000` (`F2`) and `CFU-Chl=480000` (`J2`). |
| `SRRSH` | `41963334` / `10.1038/s41467-026-71563-0` | `constant_ratio_zero_f` | **BENIGN**: `Table S10` DESeq2/edgeR library-size normalization across 850–868 raw integer gene counts. |
| `SRRSH` | `41730886` / `10.1038/s41467-026-69705-5` | `constant_ratio_zero_f` + `exact_block_clone` | **BENIGN**: `k = 1.44269504 = 1/ln(2) = log2(e)`; `Fig2D` vs `Fig2E` plot identical patient IDs colored by Stage vs Tumor side. |
| `WMU1` | `43145064` / `10.1038/s41467-026-78868-0` | `constant_ratio_zero_f` | **BENIGN**: Exact `300.0×` unit/scaling conversion (`CV=4.2e-17`). |
| `WMU1` | `39994201` / `10.1038/s41467-025-57184-z` | `exact_block_clone` | **BENIGN**: Same cohort plotting Overall Survival (`Fig 4i`) vs Event-Free Survival (`Fig 4j`). |
| `WMU1` | `38438584` / `10.1038/s42003-024-05971-7` | `exact_block_clone` | **BENIGN**: Same CHB cohort re-stratified by fibrosis stage & HAI inflammation grade. |
| `WMU1` | `41253784` / `10.1038/s41392-025-02489-0` | `double_upload` | **BENIGN**: Distinct supplementary tables (`S1a–e`, `S4`, `S6`) sharing cohort annotations. |
| `SHU_ZHU_R1` | `35798834` / `10.1038/s41551-022-00903-4` | `exact_block_clone` | **BENIGN**: `MOESM14` `PC1`/`PC2` PCoA coordinates grouped on the same sheet. |

## Informational `L3` Observation (Not Counted as `L1`/`L2`)
- **`WMU1` — `10.1038/s41467-026-71232-2` (`PMID 41904174`, *Nat Commun* 2026, Bozhi Ye)**: In `41467_2026_71232_MOESM4_ESM.xlsx` sheet `Fig.4`, cell `G14` (`GPX4oe+H/R`, `t=55s`) reads **`1.19`**, flanked by `G13=11.2878` (`t=50s`) and `G15=11.3975` (`t=60s`), while sibling replicates remain steady (`H14=9.8607`, `I14=12.8182`). Consistent with a single dropped leading digit typo (e.g., `11.19 -> 1.19`).

## Methods
- **Harvester**: Batched NCBI E-utilities (`esearch`/`efetch`, polite `0.4s` backoff) + direct Springer-Nature (`static-content.springer.com`) OA Source Data retrieval + recursive `.zip` unpacking.
- **Excel Suite**: Full 12-detector OOXML/BIFF8 scanner (`<f>` raw XML inspection, `xl/comments*.xml`, `docProps/core.xml`, exact cloning, constant-offset, `fractional_tail_null_scored`, constant-ratio & 1D affine / `seeded_stream_affine`, `any_position_midpoint` + parity leak, calibrated keyboard-walk `p < 1e-10`, live fab formulas, ImageJ `IntDen/RawIntDen`, double-upload diff) plus second-pass strict C150-style constant-ratio sweep (`n>=4, CV<1e-6, <f>==0`).
- **XML Suite**: Strict closed-form clinical/ML checks (`youden_mismatch`, `f1_exceeds_harmonic_bound`, `accuracy_outside_sens_spec`, `fraction_pct_mismatch`, `effect_outside_ci`) + ICLAC v14 Table-1 body-only scanner (`no_authentic_stock`, `>=2` mentions).
"""
(OUT / "cluster_C174_report.md").write_text(md, encoding="utf-8")

# 5. cluster_C174_report.html (standalone, zero-CDN)
rows_html = "\n".join(
    f"<tr><td><code>{html.escape(r['hub_id'])}</code></td>"
    f"<td>{html.escape(r['arm'])}</td>"
    f"<td>{html.escape(r['era'])}</td>"
    f"<td class='num'>{r['papers_total']}</td>"
    f"<td class='num'>{r['distinct_pis']}</td>"
    f"<td class='num'>{r['papers_with_excel']}</td>"
    f"<td class='num'>{r['excel_workbooks_scanned']}</td>"
    f"<td class='num'>{r['papers_with_pmc_xml']}</td>"
    f"<td class='num ok'>{r['verified_l1']}</td>"
    f"<td class='num ok'>{r['verified_l2']}</td>"
    f"<td class='num'>{r['info_l3_typos']}</td>"
    f"<td class='num ok'><b>{r['clean_pct']:.1f}%</b></td></tr>"
    for r in hub_rows
)
fp_html = "\n".join(
    f"<tr><td><code>{html.escape(fp['hub'])}</code></td>"
    f"<td><code>{html.escape(fp['pmid'])}</code><br><small>{html.escape(fp['doi'])}</small></td>"
    f"<td><code>{html.escape(fp['detector'])}</code></td>"
    f"<td>{html.escape(fp['verdict'])}</td></tr>"
    for fp in rejected_fps
)
doc_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Cluster C174 — Forensic Integrity Audit Report</title>
<style>
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;max-width:1100px;margin:28px auto;padding:0 20px;color:#1e293b;line-height:1.55;background:#f8fafc}}
h1{{font-size:1.65rem;margin-bottom:4px;color:#0f172a}}
h2{{font-size:1.2rem;margin-top:28px;border-bottom:2px solid #e2e8f0;padding-bottom:4px;color:#0f172a}}
.sub{{color:#475569;margin-top:0;font-size:0.95rem}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0}}
.card{{background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px 16px;box-shadow:0 1px 2px rgba(0,0,0,.04)}}
.card .k{{font-size:0.8rem;color:#64748b;text-transform:uppercase;letter-spacing:.03em}}
.card .v{{font-size:1.5rem;font-weight:700;color:#0f172a;margin-top:2px}}
.card .v.ok{{color:#15803d}}
table{{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e2e8f0;border-radius:8px;overflow:hidden;margin:12px 0;font-size:0.9rem}}
th,td{{padding:9px 10px;border-bottom:1px solid #e2e8f0;text-align:left;vertical-align:top}}
th{{background:#f1f5f9;color:#334155;font-weight:600}}
td.num,th.num{{text-align:right}}
.ok{{color:#15803d}}
.callout{{background:#eff6ff;border-left:4px solid #2563eb;padding:12px 16px;border-radius:6px;margin:16px 0}}
code{{background:#f1f5f9;padding:1px 5px;border-radius:4px;font-size:0.85em}}
footer{{margin-top:32px;font-size:0.82rem;color:#64748b;border-top:1px solid #e2e8f0;padding-top:12px}}
</style></head><body>
<h1>Cluster C174 — Scientific Data Integrity Audit Report</h1>
<p class="sub">C150 Ring-1 Escalation (<code>Shu Zhu / Shu Jeffrey Zhu</code>, ZJU SRRSH / USTC) + 3 Yangtze River Delta Flagship Teaching Hospitals Ring-3 (<code>SRRSH</code>, <code>WMU1</code>, <code>SUDA1</code>)</p>
<div class="cards">
  <div class="card"><div class="k">Clean Papers</div><div class="v ok">78 / 78</div></div>
  <div class="card"><div class="k">Excel Workbooks</div><div class="v">132</div></div>
  <div class="card"><div class="k">New L1 / L2 Hits</div><div class="v ok">0 / 0</div></div>
  <div class="card"><div class="k">Overlap (DOI/PMID)</div><div class="v ok">0 / 0</div></div>
</div>
<div class="callout">
<b>Key Takeaway (0.0% FP):</b> Across <b>78 zero-overlap papers</b> (<b>45</b> Excel-bearing, <b>132</b> OOXML/BIFF8 workbooks, <b>75</b> full-text PMC XMLs) excluded against <b>40,634 DOIs / 34,596 PMIDs / 15,129 PMCIDs</b>, Cluster C174 found <b>0 new L1</b> and <b>0 new L2</b> violations (1 informational <code>L3</code> single-cell typo in <code>WMU1 10.1038/s41467-026-71232-2 Fig.4 G14=1.19</code>). The C150 Shu Zhu <i>Nature Microbiology</i> 2026 L1 (<code>10.1038/s41564-026-02411-6</code>, <code>CV=7.40e-10</code>) remains an <b>isolated single-paper finding</b> within publicly available non-seed Source Data (3/18 non-seed Shu Zhu papers deposit Excel Source Data).
</div>
<h2>Exact Clean Denominators per Hub</h2>
<table><thead><tr><th>Hub</th><th>Arm</th><th>Era</th><th class="num">Papers</th><th class="num">Distinct PIs</th><th class="num">Excel Papers</th><th class="num">Workbooks</th><th class="num">XMLs</th><th class="num">L1</th><th class="num">L2</th><th class="num">L3</th><th class="num">Clean %</th></tr></thead>
<tbody>{rows_html}
<tr style="background:#f8fafc;font-weight:700"><td colspan="3">TOTAL (C174)</td><td class="num">78</td><td class="num">61</td><td class="num">45</td><td class="num">132</td><td class="num">75</td><td class="num ok">0</td><td class="num ok">0</td><td class="num">1</td><td class="num ok">100.0%</td></tr>
</tbody></table>
<h2>Zero-FP Raw-Evidence Rejection Log</h2>
<table><thead><tr><th>Hub</th><th>PMID / DOI</th><th>Detector Trigger</th><th>Raw-Evidence Verdict</th></tr></thead>
<tbody>{fp_html}</tbody></table>
<h2>Informational L3 Note</h2>
<p><code>WMU1</code> — <code>10.1038/s41467-026-71232-2</code> (PMID <code>41904174</code>, <i>Nat Commun</i> 2026, Bozhi Ye): In <code>41467_2026_71232_MOESM4_ESM.xlsx</code> sheet <code>Fig.4</code>, cell <code>G14</code> (<code>GPX4oe+H/R</code>, <code>t=55s</code>) reads <b><code>1.19</code></b> between <code>G13=11.2878</code> (<code>t=50s</code>) and <code>G15=11.3975</code> (<code>t=60s</code>), while sibling replicates remain steady. Consistent with a benign dropped-digit typo; excluded from L1/L2 counts.</p>
<footer>Generated standalone (zero-CDN) for Cluster C174 on R2 (<code>~/audit_C174_shuzhu_srrsh_wmu1_suda1/</code>). Seed paper <code>10.1038/s41564-026-02411-6</code> (PMID <code>42477069</code>) strictly excluded.</footer>
</body></html>"""
(OUT / "cluster_C174_report.html").write_text(doc_html, encoding="utf-8")

print("ALL 5 DELIVERABLES WRITTEN TO:", OUT)
for fn in ("verified_new_hits.csv", "per_hub_stats.csv", "cluster_C174_summary.json", "cluster_C174_report.md", "cluster_C174_report.html"):
    p = OUT / fn
    print(f"  {fn}: {p.stat().st_size} bytes")
