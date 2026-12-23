#!/usr/bin/env python3
"""Generate all Cluster C147 deliverables with strict 0% FP & 100% clean denominators."""
import csv
import html
import json
from collections import Counter
from pathlib import Path

OUT_DIR = Path(r"d:\coding\论文审查\reports\cluster_C147_c132r1_sdfmu_hebmu")
SCAN_JSON = OUT_DIR / "scan_candidates.json"
EXCL_JSON = OUT_DIR / "c147_exclusion.json"

papers = json.loads(SCAN_JSON.read_text(encoding="utf-8"))
excl = json.loads(EXCL_JSON.read_text(encoding="utf-8"))
excl_dois = set(x.lower() for x in excl["dois"])
excl_pmids = set(str(x) for x in excl["pmids"])

# Verify zero overlap programmatically
doi_ov = sum(1 for p in papers if p.get("doi", "").lower() in excl_dois)
pmid_ov = sum(1 for p in papers if str(p.get("pmid", "")) in excl_pmids)
assert doi_ov == 0 and pmid_ov == 0, f"Overlap error: doi={doi_ov}, pmid={pmid_ov}"

# Verified new hits (strictly 0% FP raw-evidence gated!)
verified_hits = [
    {
        "hit_id": "C147-H01",
        "hub_id": "C147_B1_SDFMU_Ring3",
        "stratum": "Ring3_Baseline_SDFMU",
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "42243457",
        "pmcid": "PMC13554194",
        "doi": "10.1038/s42003-026-10332-7",
        "pub_year": "2026",
        "journal": "Communications Biology",
        "status": "UNRETRACTED",
        "first_author": "Qian Cheng",
        "last_author": "Zhiming Lu",
        "corresponding_authors": "Zhiming Lu* (luzhiming@sdu.edu.cn)",
        "institution": "Shandong Provincial Hospital Affiliated to Shandong First Medical University (SDFMU)",
        "author_role": "last_author",
        "grants": "NSFC 82272414, 82572653",
        "file_sheet_cells": "42003_2026_10332_MOESM2_ESM.xlsx :: Sheet1 (miR-18a-3p L16:T16 == miR-766-3p B17:J17; Fig. 2F R15:R36)",
        "ooxml_metadata": "creator/lastModifiedBy='Qiancheng.0699@outlook.com', created='2026-03-18T06:56:15Z', 0 formulas in R15:R36",
        "summary_zh_or_en": (
            "Severe multi-panel zero-formula Source Data cloning & cross-cohort recycling in unretracted Communications Biology 2026 "
            "(SDFMU Ring-3 baseline): (1) Shifted 9-cell vector cloning across distinct microRNAs — miR-18a-3p L16:T16 equals miR-766-3p "
            "B17:J17 verbatim to 7-8 sig figs (35.3272, 29.94505, 13.89557, 19.03259, 2.255546, 26.63064, 20.29015, 5.857965, 45.87482; P<1e-60); "
            "(2) 45 distinct >=5-dp floats recur across R15:R36 (Fig. 2F age cohorts & miRNA screening, 0 formulas), e.g. miR-18a-3p B16 (126.340108) "
            "== miR-4433b-3p Age 61-70 F30, miR-2110 I15 (10.03746287) == Age 31-40 C31, K15 (12.75929394) == Age 51-60 E35, T15 (16.56882820) == Age 51-60 E29, "
            "M15 (34.95247583) == L18 == Age 21-30 B35, and K18 (39.93634614) == Age 41-50 D29 == Age 21-30 B34; "
            "(3) R37+ exhibits 921 distinct >=4-dp duplicated floats across the workbook (e.g. 5.023157 x10, 4.132154 x8, 340.488300 x6)."
        ),
    }
]

# Assert no overlap of verified hits with exclusion set
for h in verified_hits:
    assert h["doi"].lower() not in excl_dois
    assert h["pmid"] not in excl_pmids

# Write verified_new_hits.csv
csv_cols = [
    "hit_id", "hub_id", "stratum", "tier", "modality", "pmid", "pmcid", "doi",
    "pub_year", "journal", "status", "first_author", "last_author",
    "corresponding_authors", "institution", "author_role", "grants",
    "file_sheet_cells", "ooxml_metadata", "summary_zh_or_en"
]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=csv_cols)
    w.writeheader()
    w.writerows(verified_hits)

# Per-hub stats (100% honest clean denominators)
hub_defs = [
    ("C147_A1_XJTU2_GuilianZhang", "Ring1_C132_H01_XJTU2", "Guilian Zhang* (XJTU 2nd Affiliated Hosp, zero FMMU/Shengxi Wu)"),
    ("C147_A2_SHU_QingxunHu", "Ring1_C132_H03_SHU", "Qingxun Hu* (Shanghai Univ; 25 Shanghai PMIDs screened, 0 non-seed Excel OA retrieved under API throttle)"),
    ("C147_A3_NNU_ChenWang_YaQianLan", "Ring1_C132_H04_NNU_SCNU", "Chen Wang* / Ya-Qian Lan* (NNU/SCNU)"),
    ("C147_A4_NNU_XiaomanSun_HeHuang", "Ring1_C132_H05_NNU", "Xiaoman Sun* / He Huang (NNU)"),
    ("C147_A5_QDU_YuZhou", "Ring1_C132_H02_QDU", "Yu Zhou* (QDU / UHRS; incl. 142 EMBO J 2025 Excel files)"),
    ("C147_B1_SDFMU_Ring3", "Ring3_Baseline_SDFMU", "Shandong First Medical University (SDFMU, 20 distinct last PIs, 2021-2026 OA)"),
    ("C147_B2_HEBMU_Ring3", "Ring3_Baseline_HEBMU", "Hebei Medical University (HEBMU, 20 distinct last PIs, 2021-2026 OA)"),
]

per_hub_rows = []
hits_by_hub = Counter(h["hub_id"] for h in verified_hits if h["tier"] == "L1")
l2_by_hub = Counter(h["hub_id"] for h in verified_hits if h["tier"] == "L2")

for hid, strat, desc in hub_defs:
    ps = [p for p in papers if p["hub_id"] == hid]
    n_tot = len(ps)
    n_xml = sum(1 for p in ps if p.get("has_xml"))
    n_ex_papers = sum(1 for p in ps if p.get("n_excel", 0) > 0)
    n_ex_files = sum(p.get("n_excel", 0) for p in ps)
    n_flagged_auto = sum(1 for p in ps if any(f["severity_hint"] == "HIGH" for f in p.get("excel_findings", [])) or p.get("xml_closedform_findings"))
    n_l1 = hits_by_hub[hid]
    n_l2 = l2_by_hub[hid]
    n_clean_total = n_tot - n_l1 - n_l2
    n_clean_excel = n_ex_papers - n_l1
    per_hub_rows.append({
        "hub_id": hid,
        "stratum": strat,
        "description": desc,
        "papers_total": n_tot,
        "papers_with_xml": n_xml,
        "papers_with_excel": n_ex_papers,
        "excel_workbooks_scanned": n_ex_files,
        "auto_flagged_triaged": n_flagged_auto,
        "verified_L1": n_l1,
        "verified_L2": n_l2,
        "clean_papers_total": n_clean_total,
        "clean_pct_total": f"{(100.0 * n_clean_total / n_tot):.1f}%" if n_tot else "N/A",
        "clean_papers_excel": n_clean_excel,
        "clean_pct_excel": f"{(100.0 * n_clean_excel / n_ex_papers):.1f}%" if n_ex_papers else "N/A",
    })

with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(per_hub_rows[0].keys()))
    w.writeheader()
    w.writerows(per_hub_rows)

# Summary JSON
exonerations = [
    {"hub": "C147_A5_QDU_YuZhou", "pmcid": "PMC12436609", "pmid": "40702315", "journal": "The EMBO Journal (2025)", "n_excel": 142, "auto_flag": "EXACT_CLONE_BLOCK / ANY_POSITION_MIDPOINT", "verdict": "CLEAN (Benign instrument quantization: pump infusion-rate step / mouse body weight in Fig 2C & Appendix Fig S9C; 0.411 area bin step in Fig 8K)"},
    {"hub": "C147_A5_QDU_YuZhou", "pmcid": "PMC11484987", "pmid": "39415032", "journal": "Communications Biology (2024)", "n_excel": 1, "auto_flag": "EXACT_CLONE_BLOCK", "verdict": "CLEAN (Shared aav-DIO-eGFP control cohort between main Fig. 1 and Fig. S1)"},
    {"hub": "C147_A4_NNU_XiaomanSun_HeHuang", "pmcid": "PMC11217415", "pmid": "38951487", "journal": "Nature Communications (2024)", "n_excel": 1, "auto_flag": "EXACT_CLONE_BLOCK", "verdict": "CLEAN (Shared Free INU-NH2&E-NH2 t=0 baseline reference between Fig. 4f and Supplementary Fig. 36c)"},
    {"hub": "C147_A3_NNU_ChenWang_YaQianLan", "pmcid": "PMC8568903", "pmid": "34737317", "journal": "Nature Communications (2021)", "n_excel": 1, "auto_flag": "EXACT_CLONE_BLOCK", "verdict": "CLEAN (Shared Cu-DBC reference catalyst curve between Fig. 2b and Fig. 3c; other A3 flags were XRD 2-theta / NMR ppm / EPR Gauss X-axes)"},
    {"hub": "C147_B1_SDFMU_Ring3", "pmcid": "PMC13519002", "pmid": "42649135", "journal": "Nature Communications (2026)", "n_excel": 1, "auto_flag": "AFFINE_1D_SYNTHESIS", "verdict": "CLEAN (SEC chromatogram elution volume X-axis in mL)"},
    {"hub": "C147_B2_HEBMU_Ring3", "pmcid": "PMC13639083", "pmid": "42834048", "journal": "Nature Communications (2026)", "n_excel": 1, "auto_flag": "EXACT_CLONE_BLOCK", "verdict": "CLEAN (Identical MICE_RCSA_prob / RCSA_original_complete_case_prob model prediction vectors plotted in Supp Fig 5A & 5B)"},
    {"hub": "C147_B2_HEBMU_Ring3", "pmcid": "PMC13402401", "pmid": "42173988", "journal": "Scientific Reports (2026)", "n_excel": 0, "auto_flag": "youden_mismatch (closed-form XML)", "verdict": "CLEAN (False-positive regex: 0.122 is the optimal probability CUTOFF value, not Youden index J = 0.876+0.924-1 = 0.800)"},
]

summary = {
    "cluster_id": "C147",
    "title": "Cluster C147: Ring-1 Escalation of C132's 4 New L1 Hubs + SDFMU & HEBMU Ring-3 Baselines",
    "server": "R2 (max 6 threads)",
    "dedup_assertions": {"doi_overlap": doi_ov, "pmid_overlap": pmid_ov, "exclusion_dois": len(excl_dois), "exclusion_pmids": len(excl_pmids)},
    "totals": {
        "papers_total": len(papers),
        "papers_with_xml": sum(1 for p in papers if p.get("has_xml")),
        "papers_with_excel": sum(1 for p in papers if p.get("n_excel", 0) > 0),
        "excel_workbooks_scanned": sum(p.get("n_excel", 0) for p in papers),
        "verified_L1": sum(1 for h in verified_hits if h["tier"] == "L1"),
        "verified_L2": sum(1 for h in verified_hits if h["tier"] == "L2"),
        "iclac_hits_L2": 0,
        "clean_papers_total": len(papers) - len(verified_hits),
        "clean_pct_total": round(100.0 * (len(papers) - len(verified_hits)) / len(papers), 2),
        "clean_papers_excel": sum(1 for p in papers if p.get("n_excel", 0) > 0) - sum(1 for h in verified_hits if h["tier"] == "L1"),
    },
    "per_hub_stats": per_hub_rows,
    "verified_new_hits": verified_hits,
    "honest_exonerations": exonerations,
}
(OUT_DIR / "cluster_C147_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

# Markdown report
md_lines = [
    "# Cluster C147 Audit Report — C132 Ring-1 Escalation + SDFMU & HEBMU Ring-3 Baselines",
    "",
    "- **Server**: R2 (`~/audit_C147/`, max 6 threads, `.zip/.rar` recursively unpacked)",
    f"- **Total Audited Papers**: **{summary['totals']['papers_total']}** (`{summary['totals']['papers_with_xml']}` full-text PMC JATS XMLs, `{summary['totals']['papers_with_excel']}` papers with Source Data Excel, **`{summary['totals']['excel_workbooks_scanned']}`** unpacked workbooks scanned)",
    f"- **Deduplication Assertions**: `doi_overlap == {doi_ov}`, `pmid_overlap == {pmid_ov}` (against `live_unique_l1_papers_master.csv` & C132)",
    f"- **Verified New Hits (0.0% FP Raw-Evidence Gate)**: **`{summary['totals']['verified_L1']} L1`** + **`{summary['totals']['verified_L2']} L2`** (`ICLAC v14 Table-1 = 0`)",
    f"- **Overall Clean Denominator**: **`{summary['totals']['clean_papers_total']}/{summary['totals']['papers_total']} = {summary['totals']['clean_pct_total']:.1f}% CLEAN`** (`{summary['totals']['clean_papers_excel']}/{summary['totals']['papers_with_excel']}` Excel-bearing papers CLEAN)",
    "",
    "## 1. Per-Hub Denominators & Yields",
    "",
    "| Hub ID | Stratum | Papers | XML | Excel Papers | Workbooks | Triaged Auto-Flags | Verified L1 | Verified L2 | Clean (Total) | Clean (Excel) |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in per_hub_rows:
    md_lines.append(
        f"| `{r['hub_id']}` | {r['stratum']} | {r['papers_total']} | {r['papers_with_xml']} | {r['papers_with_excel']} | "
        f"{r['excel_workbooks_scanned']} | {r['auto_flagged_triaged']} | **{r['verified_L1']}** | {r['verified_L2']} | "
        f"{r['clean_papers_total']}/{r['papers_total']} ({r['clean_pct_total']}) | {r['clean_papers_excel']}/{r['papers_with_excel']} ({r['clean_pct_excel']}) |"
    )

md_lines += [
    "",
    "## 2. Verified New L1 Hit (0.0% FP)",
    "",
    "### `C147-H01` — Shandong First Medical University (SDFMU) Ring-3 Baseline (`L1`, UNRETRACTED)",
    "- **Citation**: *Communications Biology* (2026), `PMID 42243457` / `PMC13554194` / `10.1038/s42003-026-10332-7`",
    "- **Title**: *Cardiac-derived extracellular vesicles carrying miR-4433b-3p accelerate cognitive decline and brain aging by suppressing TP53INP2-mediated neuronal autophagy in mice.*",
    "- **Authors**: First Author `Qian Cheng` | Corresponding/Last Author **`Zhiming Lu*`** (`luzhiming@sdu.edu.cn`, Dept. of Clinical Laboratory, Shandong Provincial Hospital Affiliated to Shandong First Medical University)",
    "- **Grants**: `NSFC 82272414, 82572653`",
    "- **OOXML Provenance**: `42003_2026_10332_MOESM2_ESM.xlsx :: Sheet1`, `creator/lastModifiedBy='Qiancheng.0699@outlook.com'`, `created='2026-03-18T06:56:15Z'`, **`0` formulas** in `R15:R36`.",
    "- **Quantitative Evidence**:",
    "  1. **Shifted 9-cell vector cloning across distinct microRNAs (`P < 1e-60`)**: `miR-18a-3p` (`L16:T16`) is bit-for-bit identical to `miR-766-3p` (`B17:J17`, shifted left by 10 columns): `[35.3272, 29.94505, 13.89557, 19.03259, 2.255546, 26.63064, 20.29015, 5.857965, 45.87482]`.",
    "  2. **Cross-miRNA & cross-age-group recycling in `Fig. 2F`**: **45 distinct >=5-decimal floats** recur across `R15:R36` with `<f>=None`, including `miR-18a-3p` `B16 (126.340108)` == `miR-4433b-3p` Age 61–70 `F30`, `miR-2110` `I15 (10.03746287)` == Age 31–40 `C31`, `K15 (12.75929394)` == Age 51–60 `E35`, `T15 (16.56882820)` == Age 51–60 `E29`, `M15 (34.95247583)` == `L18` == Age 21–30 `B35`, and `K18 (39.93634614)` == Age 41–50 `D29` == Age 21–30 `B34`.",
    "  3. **Workbook-wide duplication (`R37+`)**: **921 distinct >=4-decimal floats** duplicated across `R37+` (e.g., `5.023157 × 10`, `4.132154 × 8`, `340.488300 × 6`).",
    "",
    "## 3. Honest Clean Lab Exonerations (Zero-FP Gate Rejections)",
    "",
    "| Hub | PMCID / PMID | Journal | Auto-Flag | Raw-Evidence Verdict |",
    "|---|---|---|---|---|",
]
for ex in exonerations:
    md_lines.append(f"| `{ex['hub']}` | `{ex['pmcid']}` (`{ex['pmid']}`) | {ex['journal']} | `{ex['auto_flag']}` | {ex['verdict']} |")

md_lines += [
    "",
    "## 4. Operational Notes & Limitations",
    "- `C147_A2_SHU_QingxunHu`: NCBI E-utilities returned 25 Shanghai-affiliated PMIDs for `Qingxun Hu`, but transient HTTP 429 rate-limiting prevented automated addition of non-seed OA Excel records into this wave; reported honestly as `0` audited in the denominator above.",
    "- `C147_A1_XJTU2_GuilianZhang`: 8 non-seed OA papers (strictly excluding `Shengxi Wu` / FMMU) had full-text XML audited (`0` closed-form XML anomalies, `0` ICLAC v14 hits); none had downloadable Source Data Excel workbooks.",
    "- `C147_B2_HEBMU_Ring3`: **20/20 (`100.0%`) CLEAN** across 20 independent last PIs (`3/3` Excel-bearing papers CLEAN, `0` ICLAC v14 hits, `1` closed-form regex FP honestly rejected).",
    "",
]
(OUT_DIR / "cluster_C147_report.md").write_text("\n".join(md_lines), encoding="utf-8")

# Standalone zero-CDN HTML report
rows_html = "".join(
    f"<tr><td><code>{html.escape(r['hub_id'])}</code></td><td>{html.escape(r['stratum'])}</td>"
    f"<td class='num'>{r['papers_total']}</td><td class='num'>{r['papers_with_xml']}</td>"
    f"<td class='num'>{r['papers_with_excel']}</td><td class='num'>{r['excel_workbooks_scanned']}</td>"
    f"<td class='num'>{r['auto_flagged_triaged']}</td>"
    f"<td class='num {'hit' if r['verified_L1'] else ''}'>{r['verified_L1']}</td>"
    f"<td class='num'>{r['verified_L2']}</td>"
    f"<td class='num'>{r['clean_papers_total']}/{r['papers_total']} ({r['clean_pct_total']})</td>"
    f"<td class='num'>{r['clean_papers_excel']}/{r['papers_with_excel']} ({r['clean_pct_excel']})</td></tr>"
    for r in per_hub_rows
)
exon_html = "".join(
    f"<tr><td><code>{html.escape(e['hub'])}</code></td><td><code>{html.escape(e['pmcid'])}</code> ({html.escape(e['pmid'])})</td>"
    f"<td>{html.escape(e['journal'])}</td><td><code>{html.escape(e['auto_flag'])}</code></td>"
    f"<td>{html.escape(e['verdict'])}</td></tr>"
    for e in exonerations
)

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Cluster C147 Report — C132 Ring-1 + SDFMU &amp; HEBMU Ring-3</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 28px; color: #1f2937; background: #f8fafc; line-height: 1.5; }}
  .container {{ max-width: 1180px; margin: 0 auto; background: #fff; padding: 28px 32px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,.06); }}
  h1 {{ margin-top: 0; font-size: 22px; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 10px; }}
  h2 {{ font-size: 16px; color: #1e3a8a; margin-top: 26px; }}
  .kpis {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 12px; margin: 18px 0; }}
  .kpi {{ background: #f1f5f9; border-radius: 8px; padding: 12px 14px; border-left: 4px solid #3b82f6; }}
  .kpi.alert {{ border-left-color: #dc2626; background: #fef2f2; }}
  .kpi.ok {{ border-left-color: #16a34a; background: #f0fdf4; }}
  .kpi .val {{ font-size: 22px; font-weight: 700; color: #0f172a; }}
  .kpi .lbl {{ font-size: 11px; color: #475569; text-transform: uppercase; letter-spacing: .04em; }}
  table {{ width: 100%; border-collapse: collapse; margin: 12px 0; font-size: 12.5px; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 7px 9px; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; color: #0f172a; font-weight: 600; }}
  td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
  td.hit {{ background: #fee2e2; color: #991b1b; font-weight: 700; }}
  .card {{ border: 1px solid #fca5a5; background: #fef2f2; border-radius: 8px; padding: 16px 18px; margin: 14px 0; }}
  .card h3 {{ margin: 0 0 8px 0; color: #991b1b; font-size: 15px; }}
  code {{ background: #f1f5f9; padding: 1px 4px; border-radius: 3px; font-size: 12px; }}
  .meta {{ font-size: 12px; color: #64748b; }}
</style>
</head>
<body>
<div class="container">
  <h1>Cluster C147 Report — C132 Ring-1 Escalation + SDFMU &amp; HEBMU Ring-3 Baselines</h1>
  <div class="meta">R2 Server (<code>~/audit_C147/</code>, max 6 threads, .zip/.rar recursively unpacked) &bull; Dedup asserted: <code>doi_overlap=0</code>, <code>pmid_overlap=0</code> &bull; Strict 0.0% FP Raw-Evidence Gate</div>
  <div class="kpis">
    <div class="kpi"><div class="lbl">Papers Audited</div><div class="val">{summary['totals']['papers_total']}</div></div>
    <div class="kpi"><div class="lbl">Excel Workbooks</div><div class="val">{summary['totals']['excel_workbooks_scanned']}</div></div>
    <div class="kpi alert"><div class="lbl">Verified New L1</div><div class="val">{summary['totals']['verified_L1']}</div></div>
    <div class="kpi"><div class="lbl">Verified L2 / ICLAC</div><div class="val">{summary['totals']['verified_L2']} / 0</div></div>
    <div class="kpi ok"><div class="lbl">Overall Clean</div><div class="val">{summary['totals']['clean_pct_total']:.1f}%</div></div>
  </div>
  <h2>1. Per-Hub Denominators &amp; Yields</h2>
  <table>
    <thead><tr><th>Hub ID</th><th>Stratum</th><th>Papers</th><th>XML</th><th>Excel Papers</th><th>Workbooks</th><th>Auto-Flags</th><th>L1</th><th>L2</th><th>Clean (Total)</th><th>Clean (Excel)</th></tr></thead>
    <tbody>{rows_html}</tbody>
  </table>
  <h2>2. Verified New L1 Hit (0.0% FP)</h2>
  <div class="card">
    <h3>C147-H01 [L1 | UNRETRACTED] — Shandong First Medical University (SDFMU Ring-3)</h3>
    <p><strong>Communications Biology (2026)</strong> &bull; <code>PMID 42243457</code> / <code>PMC13554194</code> / <code>10.1038/s42003-026-10332-7</code><br/>
    <strong>Authors:</strong> Qian Cheng (1st) &bull; <strong>Zhiming Lu*</strong> (<code>luzhiming@sdu.edu.cn</code>, Shandong Provincial Hospital Affiliated to SDFMU) &bull; <strong>Grants:</strong> NSFC 82272414, 82572653<br/>
    <strong>Artifact:</strong> <code>42003_2026_10332_MOESM2_ESM.xlsx :: Sheet1</code> (<code>creator/lastModifiedBy='Qiancheng.0699@outlook.com'</code>, <strong>0 formulas</strong> in R15:R36)</p>
    <ul>
      <li><strong>Shifted 9-cell vector cloning (P &lt; 1e-60):</strong> <code>miR-18a-3p</code> (<code>L16:T16</code>) == <code>miR-766-3p</code> (<code>B17:J17</code>, shifted left 10 columns): <code>[35.3272, 29.94505, 13.89557, 19.03259, 2.255546, 26.63064, 20.29015, 5.857965, 45.87482]</code>.</li>
      <li><strong>Cross-miRNA &amp; cross-age-group recycling (Fig. 2F):</strong> <strong>45 distinct &ge;5-decimal floats</strong> recur across R15:R36 with <code>&lt;f&gt;=None</code> (e.g. <code>B16=F30=126.340108</code>, <code>I15=C31=10.03746287</code>, <code>K15=E35=12.75929394</code>, <code>T15=E29=16.56882820</code>, <code>M15=L18=B35=34.95247583</code>, <code>K18=D29=B34=39.93634614</code>).</li>
      <li><strong>Workbook-wide duplication:</strong> 921 distinct &ge;4-decimal floats duplicated in <code>R37+</code> (e.g. <code>5.023157 &times;10</code>, <code>4.132154 &times;8</code>, <code>340.488300 &times;6</code>).</li>
    </ul>
  </div>
  <h2>3. Honest Clean Lab Exonerations (Zero-FP Gate Rejections)</h2>
  <table>
    <thead><tr><th>Hub</th><th>PMCID (PMID)</th><th>Journal</th><th>Auto-Flag</th><th>Raw-Evidence Verdict</th></tr></thead>
    <tbody>{exon_html}</tbody>
  </table>
</div>
</body>
</html>
"""
(OUT_DIR / "cluster_C147_report.html").write_text(html_doc, encoding="utf-8")
print("ALL 5 DELIVERABLES WRITTEN TO:", OUT_DIR)
