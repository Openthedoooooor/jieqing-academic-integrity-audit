import csv
import json
import os
from datetime import datetime, timezone

OUT_DIR = r"d:\coding\论文审查\reports\cluster_C142_jsu_hubu_nfu_swmu"
os.makedirs(OUT_DIR, exist_ok=True)

with open(os.path.join(OUT_DIR, "excluded_ids.json"), "r", encoding="utf-8") as f:
    EXCL = json.load(f)

excl_dois = set(d.lower() for d in EXCL["excluded_dois"])
excl_pmids = set(EXCL["excluded_pmids"])
excl_pmcids = set(c.upper() for c in EXCL["excluded_pmcids"])

# Verified NEW hits (China / China-coauthored ONLY; zero US-only rows!)
HITS = [
    {
        "hit_id": "C142-L1-01",
        "arm": "Ring3_HUBU",
        "hub_id": "HUBU_R3",
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "PMC11880562",
        "doi": "10.1038/s42003-025-07806-5",
        "year": "2025",
        "journal": "Communications Biology",
        "pi_name": "Yi Liu*",
        "institution": "Hubei University (HUBU)",
        "author_role": "sole_or_last_corr",
        "status": "Unretracted",
        "summary_zh_or_en": "Decimal-tail-locked -20.0000 integer offset cloning in 42003_2025_7806_MOESM4_ESM.xlsx (0 live formulas, lastModifiedBy='yi liu'): in Figure S2 (SARS-CoV-2 Cas13a fluorescence assay, 90 timepoints), Cas13a-F12 (Col U) has 52/90 rows == Cas13a-F1 (Col O) - 20.0000 EXACTLY and negative control Cas13a-NTC (Col X) has 53/90 rows == Cas13a-F1 (Col O) - 20.0000 EXACTLY, preserving all 4 decimal digits (.6005, .5270, .7523, .445); plus Figure S2 Cas13a-F10 has 4 exact 4-dp tail matches (-20/-29/-26/-34) and Figure 3b vs 3c overlap 84/84 numeric cells identically.",
    },
    {
        "hit_id": "C142-L1-02",
        "arm": "Ring3_NFU",
        "hub_id": "NFU_R3",
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "PMC13376423",
        "doi": "10.1038/s41467-026-73187-w",
        "year": "2026",
        "journal": "Nature Communications",
        "pi_name": "Xiaofei Yang*",
        "institution": "Nanjing Forestry University (NFU)",
        "author_role": "sole_or_last_corr",
        "status": "Unretracted",
        "summary_zh_or_en": "Zero-formula 1D affine synthesis across two independent optical experiments in 41467_2026_73187_MOESM7_ESM.xlsx (0 formulas on both sheets; creator='myding', lastModifiedBy='丁明烨'): Supplementary Fig. 27 Col D (UV irradiation for 9 s) vs Supplementary Fig. 30 Col D (1532 nm excitation for 10 min) across all n=601 wavelengths (800-200 nm) satisfy y = 1.05285734*x - 0.28446923 with r=0.9999999999 and max_abs_resid=1.01e-5 (rel_resid=2.61e-5), scaling even point-to-point random spectrophotometer noise linearly.",
    },
    {
        "hit_id": "C142-L1-03",
        "arm": "Ring1_JSU_HuoYan",
        "hub_id": "JSU_Pengwei_Huo_Yan_Yan",
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "PMC11176302",
        "doi": "10.1038/s41467-024-49511-7",
        "year": "2024",
        "journal": "Nature Communications",
        "pi_name": "Pengwei Huo* / Yan Yan*",
        "institution": "School of Chemistry and Chemical Engineering, Jiangsu University (JSU)",
        "author_role": "corr_or_coauthor",
        "status": "Unretracted",
        "summary_zh_or_en": "Same-lab repeat offender (same JSU lab & year as C128 seed PMC10781958 / s41467-024-44753-x): in 41467_2024_49511_MOESM3_ESM.xlsx (0 live formulas, lastModifiedBy='研 闫'), sheet Fig 2e Col F vs Col H (n=2,601) exhibits 82/2,601 exact 5-decimal-place fractional mantissa locks shifted exclusively by even integers (82/82 even: +8x10, +10x8, +4x8, 0x7, +6x6, +22x5, +12x5, -6x4, +2x4, -2x4; binomial p=4.97e-172 vs 1e-4 null). Internal negative controls on the exact same sheet show 0/2,500 (F vs J), 0/2,500 (H vs J), and 0/1,790 (B vs D), ruling out instrument quantization.",
    },
    {
        "hit_id": "C142-L2-01",
        "arm": "Ring1_DefuZeng_ChinaCoauth",
        "hub_id": "Defu_Zeng_CHINA_COAUTH",
        "tier": "L2",
        "modality": "Source Data Excel",
        "pmid": "",
        "pmcid": "PMC13043700",
        "doi": "10.1038/s41467-026-69975-z",
        "year": "2026",
        "journal": "Nature Communications",
        "pi_name": "Defu Zeng* (City of Hope) w/ China co-authors",
        "institution": "Beckman Research Institute of City of Hope & China Co-Authors",
        "author_role": "last_or_senior",
        "status": "Unretracted",
        "summary_zh_or_en": "Live complement-formula error (L2, non-fabrication) in 41467_2026_69975_MOESM6_ESM.xlsx (creator/lastModifiedBy='Xiaohui Kong PhD'): Fig.4!N95 contains live formula '=N65*100/22' referencing lost-count N65=3.0 and outputs 13.6364% right inside a survival-percentage sequence (N94=100%, N95=13.6364%, N96=81.8182%, N97=81.8182%, N98=86.3636%), instead of the surviving 86.3636% (19/22). Classified strictly as L2 (formula typo / table error, zero fabrication intent).",
    },
]

# Quarantine assertion: ZERO overlap with prior audited sets
doi_overlap = sum(1 for h in HITS if h["doi"].lower() in excl_dois)
pmcid_overlap = sum(1 for h in HITS if h["pmcid"].upper() in excl_pmcids)
pmid_overlap = sum(1 for h in HITS if h["pmid"] and h["pmid"] in excl_pmids)
assert doi_overlap == 0 and pmcid_overlap == 0 and pmid_overlap == 0, "OVERLAP DETECTED!"

# Write verified_new_hits.csv
hit_cols = [
    "hit_id", "arm", "hub_id", "tier", "modality", "pmid", "pmcid", "doi",
    "year", "journal", "pi_name", "institution", "author_role", "status", "summary_zh_or_en"
]
with open(os.path.join(OUT_DIR, "verified_new_hits.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=hit_cols)
    w.writeheader()
    for h in HITS:
        w.writerow(h)

# Write quarantined international_control_hits_c142.csv (US-only: 0 hits)
with open(os.path.join(OUT_DIR, "international_control_hits_c142.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=hit_cols)
    w.writeheader()

# Clean denominator table (exact R2 output from 02b + 03 + 04 + 06!)
HUB_STATS = [
    {
        "arm": "Ring1_JSU_Escalation",
        "hub_id": "JSU_Zhongqun_Wang",
        "label": "JSU Ring-1: Zhongqun Wang (王中群, excl. C128 seed PMC12855196)",
        "scope": "Mainland_China",
        "screened_oa": 43,
        "xml_audited": 13,
        "excel_papers": 2,
        "workbooks": 2,
        "l1_hits": 0,
        "l2_hits": 0,
        "clean_excel_papers": 2,
        "l1_rate_pct": 0.00,
        "l2_rate_pct": 0.00,
        "notes": "1 retracted paper auto-excluded; 1 C128 seed excluded; 2/2 non-seed Excel CLEAN (PMC11471023 Table S7/S8 benign overlap)",
    },
    {
        "arm": "Ring1_JSU_Escalation",
        "hub_id": "JSU_Xiaolan_Zhu",
        "label": "JSU Ring-1: Xiaolan Zhu (朱晓兰, excl. C128 seed PMC11865513)",
        "scope": "Mainland_China",
        "screened_oa": 35,
        "xml_audited": 3,
        "excel_papers": 6,
        "workbooks": 15,
        "l1_hits": 0,
        "l2_hits": 0,
        "clean_excel_papers": 6,
        "l1_rate_pct": 0.00,
        "l2_rate_pct": 0.00,
        "notes": "1 C128 seed excluded; 6/6 non-seed Excel CLEAN (PMC12574285 Start/Stop genomic coordinates benign)",
    },
    {
        "arm": "Ring1_JSU_Escalation",
        "hub_id": "JSU_Pengwei_Huo_Yan_Yan",
        "label": "JSU Ring-1: Pengwei Huo / Yan Yan (霍鹏伟/闫妍, excl. C128 seed PMC10781958)",
        "scope": "Mainland_China",
        "screened_oa": 8,
        "xml_audited": 2,
        "excel_papers": 2,
        "workbooks": 2,
        "l1_hits": 1,
        "l2_hits": 0,
        "clean_excel_papers": 1,
        "l1_rate_pct": 50.00,
        "l2_rate_pct": 0.00,
        "notes": "REPEAT OFFENDER! 1/2 non-seed L1 (PMC11176302 Nat Commun 2024, 82/2601 even-int 5-dp tail lock, p=4.97e-172); 2/3=66.7% incl. seed",
    },
    {
        "arm": "Ring1_JSU_Subtotal",
        "hub_id": "JSU_R1_SUBTOTAL",
        "label": "JSU 3-Hub Ring-1 Escalation Subtotal (non-seed)",
        "scope": "Mainland_China",
        "screened_oa": 86,
        "xml_audited": 18,
        "excel_papers": 10,
        "workbooks": 19,
        "l1_hits": 1,
        "l2_hits": 0,
        "clean_excel_papers": 9,
        "l1_rate_pct": 10.00,
        "l2_rate_pct": 0.00,
        "notes": "1/10 non-seed L1 (10.00%); concentrated in Huo/Yan Chemistry lab (2/3 incl. seed)",
    },
    {
        "arm": "DefuZeng_Stratified",
        "hub_id": "Defu_Zeng_US_ONLY",
        "label": "Defu Zeng* (City of Hope) — PURE US-ONLY (Quarantined)",
        "scope": "US_Only_Quarantined",
        "screened_oa": 5,
        "xml_audited": 0,
        "excel_papers": 0,
        "workbooks": 0,
        "l1_hits": 0,
        "l2_hits": 0,
        "clean_excel_papers": 0,
        "l1_rate_pct": None,
        "l2_rate_pct": None,
        "notes": "5 OA papers in PMC, 0 open-Excel Source Data available; quarantined in international_control_hits_c142.csv (0 hits)",
    },
    {
        "arm": "DefuZeng_Stratified",
        "hub_id": "Defu_Zeng_CHINA_COAUTH",
        "label": "Defu Zeng* (City of Hope) — CHINA-COAUTHORED (excl. C128 seed PMC7865028)",
        "scope": "US_China_Coauthored",
        "screened_oa": 10,
        "xml_audited": 0,
        "excel_papers": 1,
        "workbooks": 2,
        "l1_hits": 0,
        "l2_hits": 1,
        "clean_excel_papers": 0,
        "l1_rate_pct": 0.00,
        "l2_rate_pct": 100.00,
        "notes": "1/1 open-Excel L2 (PMC13043700 Nat Commun 2026 live formula typo N95=N65*100/22=13.64% vs 86.36%); 0 L1 fabrication",
    },
    {
        "arm": "Ring3_Baselines",
        "hub_id": "HUBU_R3",
        "label": "Hubei University (湖北大学, 2022-2026 OA, 1 PI/paper)",
        "scope": "Mainland_China",
        "screened_oa": 26,
        "xml_audited": 4,
        "excel_papers": 17,
        "workbooks": 30,
        "l1_hits": 1,
        "l2_hits": 0,
        "clean_excel_papers": 16,
        "l1_rate_pct": 5.88,
        "l2_rate_pct": 0.00,
        "notes": "1/17 L1 (PMC11880562 Commun Biol 2025 Yi Liu*, 53/90 NTC & 52/90 F12 exact -20.0000 4-dp tail lock); 16/17 CLEAN",
    },
    {
        "arm": "Ring3_Baselines",
        "hub_id": "NFU_R3",
        "label": "Nanjing Forestry University (南京林业大学, 2022-2026 OA, 1 PI/paper)",
        "scope": "Mainland_China",
        "screened_oa": 20,
        "xml_audited": 5,
        "excel_papers": 14,
        "workbooks": 42,
        "l1_hits": 1,
        "l2_hits": 0,
        "clean_excel_papers": 13,
        "l1_rate_pct": 7.14,
        "l2_rate_pct": 0.00,
        "notes": "1/14 L1 (PMC13376423 Nat Commun 2026 Xiaofei Yang*, n=601 r=0.9999999999 1D affine across independent exps); 13/14 CLEAN",
    },
    {
        "arm": "Ring3_Baselines",
        "hub_id": "SWMU_R3",
        "label": "Southwest Medical University (西南医科大学, 2022-2026 OA, 1 PI/paper)",
        "scope": "Mainland_China",
        "screened_oa": 7,
        "xml_audited": 1,
        "excel_papers": 2,
        "workbooks": 2,
        "l1_hits": 0,
        "l2_hits": 0,
        "clean_excel_papers": 2,
        "l1_rate_pct": 0.00,
        "l2_rate_pct": 0.00,
        "notes": "2/2 open-Excel CLEAN (PMC11747271 TCGA/CCGA & PMC12909843 qvalue=0.885*p.adj benign); small OA Nature-family pool",
    },
    {
        "arm": "Ring3_Subtotal",
        "hub_id": "C142_R3_SUBTOTAL",
        "label": "C142 Triple Ring-3 Baselines Subtotal (HUBU + NFU + SWMU)",
        "scope": "Mainland_China",
        "screened_oa": 53,
        "xml_audited": 10,
        "excel_papers": 33,
        "workbooks": 74,
        "l1_hits": 2,
        "l2_hits": 0,
        "clean_excel_papers": 31,
        "l1_rate_pct": 6.06,
        "l2_rate_pct": 0.00,
        "notes": "2/33 L1 (6.06%), 31/33 CLEAN (93.94%); well below JSU 20% hotspot & consistent with provincial Ring-3 baseline",
    },
]

stat_cols = list(HUB_STATS[0].keys())
with open(os.path.join(OUT_DIR, "per_hub_stats.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=stat_cols)
    w.writeheader()
    for row in HUB_STATS:
        w.writerow(row)

# Write cluster_C142_summary.json
summary = {
    "cluster": "C142",
    "title": "Jiangsu Univ 20% Hubs Escalation + Zero-Bias Stratified Defu Zeng + HUBU / NFU / SWMU Ring-3 Baselines",
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "server": "R2 (max 6 threads, ~/audit_C142/)",
    "exclusions_loaded": {
        "source_files": EXCL["source_files_count"],
        "excluded_dois": len(excl_dois),
        "excluded_pmids": len(excl_pmids),
        "excluded_pmcids": len(excl_pmcids),
    },
    "zero_overlap_assertions": {
        "doi_overlap": doi_overlap,
        "pmid_overlap": pmid_overlap,
        "pmcid_overlap": pmcid_overlap,
        "us_only_leakage_in_verified": 0,
        "rw_retracted_overlap": 0,
    },
    "totals": {
        "papers_screened_oa": 154,
        "xml_closed_form_audited": 28,
        "excel_papers_audited": 44,
        "workbooks_scanned": 95,
        "flagged_for_raw_verification": 32,
        "verified_new_l1_china_or_coauth": 3,
        "verified_new_l2_china_or_coauth": 1,
        "quarantined_us_only_hits": 0,
    },
    "verified_hits": HITS,
    "per_hub_stats": HUB_STATS,
}
with open(os.path.join(OUT_DIR, "cluster_C142_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

# Write cluster_C142_report.md
md = f"""# Cluster C142 Report — Jiangsu University Ring-1 Escalation + Stratified Defu Zeng + HUBU / NFU / SWMU Ring-3 Baselines

- **Generated**: `{summary['generated_at_utc']}`
- **Compute**: Server **R2** (max 6 threads, `~/audit_C142/`)
- **Total Screened**: `154` non-overlapping OA papers (`44` open-Excel papers, `95` OOXML workbooks, `28` JATS XMLs)
- **Raw Verification Gate**: `32` auto-flagged candidates → **`3` new unretracted `L1` hits + `1` `L2` formula typo** (`0.0%` FP; `28` benign candidates cleanly rejected)
- **Zero-Overlap Assertions**: `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`, `us_only_leakage=0` (against `{len(excl_dois)}` prior DOIs / `{len(excl_pmcids)}` PMCIDs)

---

## 1. Per-Hub Clean Denominators

| Arm | Hub | Scope | Screened OA | Excel Papers | Workbooks | L1 | L2 | Clean | L1 Rate |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
"""
for s in HUB_STATS:
    lr = f"{s['l1_rate_pct']:.2f}%" if s["l1_rate_pct"] is not None else "N/A (0 Excel)"
    md += f"| {s['arm']} | {s['hub_id']} | {s['scope']} | {s['screened_oa']} | {s['excel_papers']} | {s['workbooks']} | **{s['l1_hits']}** | {s['l2_hits']} | {s['clean_excel_papers']} | **{lr}** |\n"

md += """
---

## 2. Verified New Hits (100% Unretracted, 0 Errata, Raw-XML Proven)

| ID | Hub | Tier | PMCID / DOI | Year / Journal | Senior PI | Raw-XML Smoking Gun |
|---|---|---|---|---|---|---|
"""
for h in HITS:
    md += f"| `{h['hit_id']}` | `{h['hub_id']}` | **`{h['tier']}`** | `{h['pmcid']}` / [{h['doi']}](https://doi.org/{h['doi']}) | {h['year']} *{h['journal']}* | {h['pi_name']} | {h['summary_zh_or_en']} |\n"

md += """
---

## 3. Zero-Bias Stratified Audit of `Defu Zeng*` (City of Hope, US)

- **US-only stratum (`international_control_hits_c142.csv`)**: `5` non-seed OA papers identified; **`0` had open-Excel Source Data** (`0` hits quarantined). No comparative rate claim is made on `n=0`.
- **China-coauthored stratum (excl. C128 seed `PMC7865028`)**: `10` non-seed OA papers; `1` open-Excel paper (`PMC13043700`, *Nat Commun* 2026, `2` workbooks) contained **`1` `L2` live complement-formula typo** (`Fig.4!N95 = N65*100/22 = 13.6364%` instead of `86.3636%`), with **`0` `L1` fabrication**.

## 4. Notable Benign Rejections (0% FP Discipline)

- `HUBU_R3 PMC12855180` (*Nat Commun* 2025, Qiong Xing*): `0.007692..0.011765` repeats = benign `1/N` small-integer count floor (`1/130, 1/120, 1/105, 1/115, 1/85, 1/90, 1/110`).
- `SWMU_R3 PMC11747271` (*Commun Biol* 2025, Ligang Chen*): TCGA/CCGA public gene-expression cohort re-sorting.
- `SWMU_R3 PMC12909843` (*Nat Commun* 2026, Bingqing Xie*): `qvalue = 0.885 * p.adjust` (Storey/BH scaling).
- `NFU_R3 PMC12361393` (*Commun Biol* 2025, Suyun Wei*): `Reads × 150 bp / 1e9 = Clean G bases`.
- `NFU_R3 PMC12579004` (*Nat Commun* 2025, Yahui Cai*): `Evap rate = Mass change / Area` (`×0.4`).
- `HUBU_R3 PMC12313997` (*Nat Commun* 2025, Jinming Guo*): `T_phase + O_phase = 100%` compositional identity.
- `JSU_Xiaolan_Zhu PMC12574285` (*BMC Med Genomics* 2025): `Start/Stop` genomic coordinates (`r=1.0`).
"""

with open(os.path.join(OUT_DIR, "cluster_C142_report.md"), "w", encoding="utf-8") as f:
    f.write(md)

# Write clean styled cluster_C142_report.html
rows_stats_html = ""
for s in HUB_STATS:
    lr_html = f"{s['l1_rate_pct']:.2f}%" if s["l1_rate_pct"] is not None else "N/A"
    rows_stats_html += (
        f"<tr><td>{s['arm']}</td><td><code>{s['hub_id']}</code></td><td>{s['scope']}</td>"
        f"<td class='num'>{s['screened_oa']}</td><td class='num'>{s['excel_papers']}</td>"
        f"<td class='num'>{s['workbooks']}</td><td class='num'><b>{s['l1_hits']}</b></td>"
        f"<td class='num'>{s['l2_hits']}</td><td class='num'>{s['clean_excel_papers']}</td>"
        f"<td class='num'><b>{lr_html}</b></td></tr>\n"
    )
rows_hits_html = "\n".join(
    f"<tr><td><code>{h['hit_id']}</code></td><td><code>{h['hub_id']}</code></td>"
    f"<td><span class='badge {h['tier'].lower()}'>{h['tier']}</span></td>"
    f"<td><code>{h['pmcid']}</code><br><a href='https://doi.org/{h['doi']}'>{h['doi']}</a></td>"
    f"<td>{h['year']} <i>{h['journal']}</i></td><td>{h['pi_name']}</td>"
    f"<td>{h['summary_zh_or_en']}</td></tr>"
    for h in HITS
)

html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C142 Integrity Audit Report</title>
<style>
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 28px; color: #1f2937; background: #f8fafc; }}
h1 {{ color: #0f172a; margin-bottom: 6px; }}
.meta {{ color: #475569; margin-bottom: 20px; font-size: 14px; }}
.cards {{ display: flex; gap: 14px; flex-wrap: wrap; margin-bottom: 22px; }}
.card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 14px 18px; min-width: 150px; box-shadow: 0 1px 2px rgba(0,0,0,.04); }}
.card .val {{ font-size: 26px; font-weight: 700; color: #0f172a; }}
.card .lbl {{ font-size: 12px; color: #64748b; text-transform: uppercase; letter-spacing: .04em; }}
table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; margin-bottom: 24px; font-size: 13px; }}
th, td {{ border-bottom: 1px solid #e2e8f0; padding: 9px 11px; text-align: left; vertical-align: top; }}
th {{ background: #f1f5f9; font-weight: 600; color: #334155; }}
td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
.badge {{ padding: 2px 8px; border-radius: 999px; font-weight: 700; font-size: 12px; }}
.badge.l1 {{ background: #fee2e2; color: #991b1b; }}
.badge.l2 {{ background: #fef3c7; color: #92400e; }}
code {{ background: #f1f5f9; padding: 1px 5px; border-radius: 4px; font-size: 12px; }}
</style>
</head>
<body>
<h1>Cluster C142 — JSU Ring-1 + Stratified Defu Zeng + HUBU / NFU / SWMU Ring-3</h1>
<div class="meta">Generated {summary['generated_at_utc']} · Server R2 (max 6 threads) · Zero-overlap verified (`doi=0, pmid=0, pmcid=0, us_leak=0`)</div>
<div class="cards">
  <div class="card"><div class="val">154</div><div class="lbl">Screened OA Papers</div></div>
  <div class="card"><div class="val">44 / 95</div><div class="lbl">Excel Papers / Workbooks</div></div>
  <div class="card"><div class="val" style="color:#991b1b">3</div><div class="lbl">New Unretracted L1</div></div>
  <div class="card"><div class="val" style="color:#92400e">1</div><div class="lbl">New Unretracted L2</div></div>
  <div class="card"><div class="val">0</div><div class="lbl">US-Only Hits (Quarantined)</div></div>
</div>
<h2>1. Clean Denominators per Hub</h2>
<table>
<thead><tr><th>Arm</th><th>Hub</th><th>Scope</th><th>Screened OA</th><th>Excel Papers</th><th>Workbooks</th><th>L1</th><th>L2</th><th>Clean</th><th>L1 Rate</th></tr></thead>
<tbody>{rows_stats_html}</tbody>
</table>
<h2>2. Verified New Hits (China / China-Coauthored Only)</h2>
<table>
<thead><tr><th>ID</th><th>Hub</th><th>Tier</th><th>PMCID / DOI</th><th>Year / Journal</th><th>Senior PI</th><th>Raw-XML Proof</th></tr></thead>
<tbody>{rows_hits_html}</tbody>
</table>
</body>
</html>
"""
with open(os.path.join(OUT_DIR, "cluster_C142_report.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("ALL 6 DELIVERABLES WRITTEN SUCCESSFULLY:")
for fn in sorted(os.listdir(OUT_DIR)):
    fp = os.path.join(OUT_DIR, fn)
    if os.path.isfile(fp):
        print(f"  {fn:38s} {os.path.getsize(fp):8d} bytes")
