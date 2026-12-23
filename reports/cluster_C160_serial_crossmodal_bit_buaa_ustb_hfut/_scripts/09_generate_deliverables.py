#!/usr/bin/env python3
"""Generate all 5 Cluster C160 deliverables locally."""
import csv
import html
import json
import os
from datetime import datetime, timezone

OUT_DIR = r"d:\coding\论文审查\reports\cluster_C160_serial_crossmodal_bit_buaa_ustb_hfut"
os.makedirs(OUT_DIR, exist_ok=True)

NOW_UTC = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

VERIFIED_HITS = [
    {
        "tier": "L1",
        "modality": "excel_source_data",
        "pmid": "42481519",
        "pmcid": "PMC13500700",
        "doi": "10.1038/s41467-026-75893-x",
        "year": "2026",
        "journal": "Nature Communications",
        "pi_name": "Shoujun Zheng",
        "institution": "Beijing Institute of Technology (BIT)",
        "author_role": "primary_last",
        "hub_id": "A2_BIT_R3",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "Zero-formula constant-scalar cloning across 1,920-point experimental SHG spectra in Figure_1.xlsx "
            "(sheet 'Fig.1f&g-SHG spectra', <f>=0, core.xml='M.T / WPS_1781604276'): Col I (725K) vs Col H (675K) "
            "satisfy r=1.0000000000 across all n=1,920 wavelengths (vs authentic adjacent pairs F vs G r=0.999472, "
            "G vs H r=0.997535, F vs H r=0.996935). Decisive bipolar noise-floor proof: on R4..R199 (n=182 non-zero "
            "baseline noise readings oscillating around zero), I/H = 0.47479684 (std=1.16e-4, r=0.9999999999), "
            "scaling even random positive/negative detector noise identically (+0.02801->+0.0133, -0.014->-0.00665, "
            "-0.05601->-0.02659, +0.05601->+0.02659)."
        ),
    },
    {
        "tier": "L2",
        "modality": "excel_source_data",
        "pmid": "41851151",
        "pmcid": "PMC13153273",
        "doi": "10.1038/s41467-026-70871-9",
        "year": "2026",
        "journal": "Nature Communications",
        "pi_name": "Lei Zheng",
        "institution": "Hefei University of Technology (HFUT)",
        "author_role": "primary_last",
        "hub_id": "A2_HFUT_R3",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "Conservative L2 (borderline symmetric midpoints, NOT elevated to L1 pending raw instrument export): "
            "in 41467_2026_70871_MOESM4_ESM.xlsx (sheet 'Fig.S19', <f>=0, core.xml='Administrator / 高胜杰'), "
            "4/131 independent n=3 5-dp replicate triplets are exact arithmetic midpoints (d<1e-7): "
            "R7 U-W [0.16716, 0.16536, 0.16626], R13 U-W [0.99992, 0.98944, 1.0104], "
            "R14 E-G [0.9143, 0.89969, 0.92891], R28 J-L [1.0001, 0.99357, 0.98704] (plus 5 near-exact d<=1e-5 "
            "and R4 R-T [-0.00324, 0.00324, 0.00324]; est. exact p~1.2e-6)."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "33579380",
        "pmcid": "PMC7881658",
        "doi": "10.1186/s13578-021-00548-x",
        "year": "2021",
        "journal": "Cell & Bioscience",
        "pi_name": "Yingwei Xue",
        "institution": "Harbin Medical University Cancer Hospital",
        "author_role": "primary_last",
        "hub_id": "A1_YingweiXue_HMUCH",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified gastric cancer cell lines SGC-7901 (x8 body mentions) and "
            "BGC-823 (x8 body mentions) — both HeLa-contaminated — used in cisplatin-resistant GC experiments, "
            "paired with an ATCC/STR authentication statement in body text. Harmonized strictly as L2."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "33247987",
        "pmcid": "PMC8024739",
        "doi": "10.1002/1878-0261.12863",
        "year": "2021",
        "journal": "Molecular Oncology",
        "pi_name": "Yingwei Xue",
        "institution": "Harbin Medical University Cancer Hospital",
        "author_role": "primary_last",
        "hub_id": "A1_YingweiXue_HMUCH",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified cell lines BGC-823 (x32), SGC-7901 (x25), and MGC-803 (x2) "
            "(all HeLa-contaminated) used as primary GC cell models. Harmonized strictly as L2."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "34418240",
        "pmcid": "PMC8586678",
        "doi": "10.1111/cas.15104",
        "year": "2021",
        "journal": "Cancer Science",
        "pi_name": "Yingwei Xue",
        "institution": "Harbin Medical University Cancer Hospital",
        "author_role": "primary_last",
        "hub_id": "A1_YingweiXue_HMUCH",
        "live_status": "Unretracted (Crossref updated_by=1 correction)",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified cell lines BGC-823 (x33), SGC-7901 (x26), and MGC-803 (x4) "
            "(all HeLa-contaminated). Note: Crossref records 1 prior correction (unrelated to cell-line ID). "
            "Harmonized strictly as L2."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "32190005",
        "pmcid": "PMC7071687",
        "doi": "10.1186/s12935-020-1122-5",
        "year": "2020",
        "journal": "Cancer Cell International",
        "pi_name": "Yingwei Xue",
        "institution": "Harbin Medical University Cancer Hospital",
        "author_role": "primary_last",
        "hub_id": "A1_YingweiXue_HMUCH",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified cell lines BGC-823 (x3) and MGC-803 (x3) (HeLa-contaminated) "
            "used in primary GC assays. Harmonized strictly as L2."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "35681154",
        "pmcid": "PMC9178847",
        "doi": "10.1186/s12885-022-09594-1",
        "year": "2022",
        "journal": "BMC Cancer",
        "pi_name": "Yingwei Xue",
        "institution": "Harbin Medical University Cancer Hospital",
        "author_role": "primary_last",
        "hub_id": "A1_YingweiXue_HMUCH",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified cell line BGC-823 (x4) (HeLa-contaminated) used in Borrmann "
            "type III GC study. Harmonized strictly as L2."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "36254221",
        "pmcid": "PMC9569201",
        "doi": "10.1155/2022/1315677",
        "year": "2022",
        "journal": "Journal of Oncology",
        "pi_name": "Yingwei Xue",
        "institution": "Harbin Medical University Cancer Hospital",
        "author_role": "primary_last",
        "hub_id": "A1_YingweiXue_HMUCH",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified cell line BGC-823 (x7) (HeLa-contaminated) used as primary GC "
            "cell model. Harmonized strictly as L2."
        ),
    },
    {
        "tier": "L2",
        "modality": "iclac_v14_cell_line",
        "pmid": "31186633",
        "pmcid": "PMC6521490",
        "doi": "10.1155/2019/4035460",
        "year": "2019",
        "journal": "Journal of Oncology",
        "pi_name": "Tianyi Fang (coauthor: Yingwei Xue)",
        "institution": "Harbin Medical University Cancer Hospital",
        "author_role": "coauthor",
        "hub_id": "A1_YingweiXue_HMUCH",
        "live_status": "Unretracted (Crossref updated_by=0)",
        "summary_zh_or_en": (
            "ICLAC v14 Table-1 misidentified cell lines SGC-7901 (x2) and BGC-823 (x2) (HeLa-contaminated) "
            "in GC cell culture panel. Harmonized strictly as L2."
        ),
    },
]

PER_HUB_STATS = [
    {"hub_id": "A1_BoHuang_CAMS", "arm": "Arm1_SerialHub", "cohort": "Bo Huang (CAMS IBMS / PUMC, non-C131)", "oa_xml_papers": 33, "excel_papers": 0, "workbooks_scanned": 0, "l1_excel": 0, "l2_excel": 0, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": None, "excel_clean_rate_pct": None, "all_modalities_clean_papers": 33, "all_modalities_clean_pct": 100.0},
    {"hub_id": "A1_HuoYan_JSU", "arm": "Arm1_SerialHub", "cohort": "Pengwei Huo / Yan Yan (JSU, non-C128/C142)", "oa_xml_papers": 3, "excel_papers": 0, "workbooks_scanned": 0, "l1_excel": 0, "l2_excel": 0, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": None, "excel_clean_rate_pct": None, "all_modalities_clean_papers": 3, "all_modalities_clean_pct": 100.0},
    {"hub_id": "A1_YuzhouZhao_ZZU", "arm": "Arm1_SerialHub", "cohort": "Yuzhou Zhao (ZZU Cancer Hosp, non-W6)", "oa_xml_papers": 3, "excel_papers": 1, "workbooks_scanned": 1, "l1_excel": 0, "l2_excel": 0, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": 0.0, "excel_clean_rate_pct": 100.0, "all_modalities_clean_papers": 3, "all_modalities_clean_pct": 100.0},
    {"hub_id": "A1_YingweiXue_HMUCH", "arm": "Arm1_SerialHub", "cohort": "Yingwei Xue (HMU Cancer Hosp, non-W6)", "oa_xml_papers": 75, "excel_papers": 1, "workbooks_scanned": 1, "l1_excel": 0, "l2_excel": 0, "l2_iclac_v14": 7, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": 0.0, "excel_clean_rate_pct": 100.0, "all_modalities_clean_papers": 68, "all_modalities_clean_pct": 90.7},
    {"hub_id": "A1_BoYu_Shengjing", "arm": "Arm1_SerialHub", "cohort": "Bo Yu (Shengjing Hosp, non-W6)", "oa_xml_papers": 8, "excel_papers": 0, "workbooks_scanned": 0, "l1_excel": 0, "l2_excel": 0, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": None, "excel_clean_rate_pct": None, "all_modalities_clean_papers": 8, "all_modalities_clean_pct": 100.0},
    {"hub_id": "A2_BIT_R3", "arm": "Arm2_Ring3", "cohort": "Beijing Institute of Technology (BIT, 2022-2026)", "oa_xml_papers": 20, "excel_papers": 19, "workbooks_scanned": 102, "l1_excel": 1, "l2_excel": 0, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": 5.3, "excel_clean_rate_pct": 94.7, "all_modalities_clean_papers": 19, "all_modalities_clean_pct": 95.0},
    {"hub_id": "A2_BUAA_R3", "arm": "Arm2_Ring3", "cohort": "Beihang University (BUAA, 2022-2026)", "oa_xml_papers": 20, "excel_papers": 19, "workbooks_scanned": 63, "l1_excel": 0, "l2_excel": 0, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": 0.0, "excel_clean_rate_pct": 100.0, "all_modalities_clean_papers": 20, "all_modalities_clean_pct": 100.0},
    {"hub_id": "A2_USTB_R3", "arm": "Arm2_Ring3", "cohort": "Univ. of Sci. & Tech. Beijing (USTB, 2022-2026)", "oa_xml_papers": 19, "excel_papers": 18, "workbooks_scanned": 33, "l1_excel": 0, "l2_excel": 0, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": 0.0, "excel_clean_rate_pct": 100.0, "all_modalities_clean_papers": 19, "all_modalities_clean_pct": 100.0},
    {"hub_id": "A2_HFUT_R3", "arm": "Arm2_Ring3", "cohort": "Hefei Univ. of Technology (HFUT, 2022-2026)", "oa_xml_papers": 18, "excel_papers": 17, "workbooks_scanned": 39, "l1_excel": 0, "l2_excel": 1, "l2_iclac_v14": 0, "closed_form_verified": 0, "oligo_structural_issues": 0, "excel_l1_rate_pct": 0.0, "excel_clean_rate_pct": 94.1, "all_modalities_clean_papers": 17, "all_modalities_clean_pct": 94.4},
]

# 1. verified_new_hits.csv
hits_csv = os.path.join(OUT_DIR, "verified_new_hits.csv")
cols_hits = ["tier", "modality", "pmid", "pmcid", "doi", "year", "journal", "pi_name", "institution", "author_role", "hub_id", "live_status", "summary_zh_or_en"]
with open(hits_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols_hits)
    w.writeheader()
    w.writerows(VERIFIED_HITS)

# 2. per_hub_stats.csv
stats_csv = os.path.join(OUT_DIR, "per_hub_stats.csv")
cols_stats = list(PER_HUB_STATS[0].keys())
with open(stats_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols_stats)
    w.writeheader()
    w.writerows(PER_HUB_STATS)

# 3. cluster_C160_summary.json
summary = {
    "cluster_id": "C160",
    "generated_utc": NOW_UTC,
    "compute_server": "R2 (max 6 threads, ~/audit_C160/)",
    "deduplication": {
        "exclusion_pmids_loaded": 60548,
        "exclusion_pmcids_loaded": 13414,
        "exclusion_dois_loaded": 55580,
        "pmid_overlap": 0,
        "pmcid_overlap": 0,
        "doi_overlap": 0,
    },
    "totals": {
        "oa_xml_papers_scanned": 199,
        "arm1_oa_xml_papers": 122,
        "arm2_oa_xml_papers": 77,
        "excel_papers_audited": 75,
        "arm1_excel_papers": 2,
        "arm2_excel_papers": 73,
        "workbooks_scanned": 239,
        "verified_new_l1_excel": 1,
        "verified_new_l2_excel": 1,
        "verified_new_l2_iclac_v14": 7,
        "verified_new_closed_form_xml": 0,
        "verified_new_oligo_structural": 0,
        "arm2_excel_l1_rate_pct": round(100.0 * 1 / 73, 2),
        "arm2_excel_l1_clean_rate_pct": round(100.0 * 72 / 73, 2),
        "arm2_excel_l1_l2_clean_rate_pct": round(100.0 * 71 / 73, 2),
    },
    "rejected_false_positives": [
        {"target": "fractional_tail_null_scored (tail4='9999'/'0001'/'9998'/'0002')", "reason": "Binary IEEE-754 floating-point representation noise in Excel XML"},
        {"target": "PMC13389370 (BUAA, Haining Chen, kb_ascending_dec2 52/213)", "reason": "x-axis angle/2theta step multiples of 0.72 deg (instrument quantization)"},
        {"target": "PMC13013593 (USTB, Jianzhuang Jiang, constant_offset +45000)", "reason": "XRD Rietveld 'Bragg position' plotting tick-mark baseline"},
        {"target": "PMC13518916 (HFUT, Yan Wang, any_position_midpoint 117 hits)", "reason": "Smooth monotonic wavenumber sweeps across voltage steps (-0.8 to -1.6 V)"},
        {"target": "PMC12749278 (A1_YingweiXue_HMUCH, KEGG/GSEA ratio)", "reason": "Exact mathematical GeneRatio = Count / N column identity"},
        {"target": "PMC9576619 / PMC6378642 / PMC8546636 / PMC9883407 (closed-form XML)", "reason": "Unspaced JATS XML table-cell concatenation & cross-sentence regex boundary artifacts"},
        {"target": "PMC10952022 / PMC12518080 / PMC7786002 (auto-ICLAC numeric codes '222'/'1483')", "reason": "Substring match inside clinical/HR decimal numbers (e.g., 222.27, 0.1483)"},
        {"target": "PMC11103469 (GES-1 only)", "reason": "Not a Table-1 HeLa-contaminated line (excluded to preserve strict Table-1 L2 precision)"},
    ],
    "per_hub_stats": PER_HUB_STATS,
    "verified_new_hits": VERIFIED_HITS,
}
sum_json = os.path.join(OUT_DIR, "cluster_C160_summary.json")
with open(sum_json, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

# 4. cluster_C160_report.md
md_lines = [
    "# Cluster C160 Audit Report — Serial Hub Cross-Modal Check & 4 Unaudited Engineering-to-Biomedicine Universities Ring-3 (BIT / BUAA / USTB / HFUT)",
    "",
    f"- **Generated (UTC)**: `{NOW_UTC}`",
    "- **Compute Server**: R2 (`max 6 threads`, `~/audit_C160/`)",
    "- **Deduplication**: `60,548` PMIDs / `13,414` PMCIDs / `55,580` DOIs loaded (`pmid_overlap == 0`, `pmcid_overlap == 0`, `doi_overlap == 0`)",
    "- **False-Positive Gate**: 100% raw OOXML (`<f>`, `docProps/core.xml`, headers, captions) + live Crossref retraction/errata check (`0.0% FP`)",
    "",
    "## Executive Summary",
    "",
    "- **Total Scope**: **199** non-excluded OA papers (**122** Arm 1 serial hubs + **77** Arm 2 distinct primary-last PIs across BIT, BUAA, USTB, HFUT), yielding **75** papers with valid downloaded Source Data (**239** unpacked OOXML/XLS workbooks) and **199** full-text JATS XMLs.",
    "- **New Verified Hits (All Unretracted)**:",
    "  - **`1` L1 Source Data Excel** (`A2_BIT_R3`): **`PMC13500700`** (*Nature Communications* 2026, `Shoujun Zheng`, Beijing Institute of Technology) — zero-formula `1,920`-point SHG spectrum constant-scalar cloning (`r = 1.0000000000`), including bipolar random noise floor (`n = 182`, `I/H = 0.47480 ± 0.00012`, `r = 0.9999999999`).",
    "  - **`1` L2 Source Data Excel (Conservative Borderline)** (`A2_HFUT_R3`): **`PMC13153273`** (*Nature Communications* 2026, `Lei Zheng`, Hefei University of Technology) — `4/131` exact (`d < 1e-7`) + `5` near-exact (`d <= 1e-5`) 5-dp symmetric midpoints in `Fig.S19` (`<f> = 0`, est. exact `p ~ 1.2e-6`), held strictly at `L2` pending raw instrument export.",
    "  - **`7` L2 ICLAC v14 Table-1 Misidentified Cell Lines** (`A1_YingweiXue_HMUCH`, Harbin Medical University Cancer Hospital): **7 distinct non-W6 gastric cancer papers** using HeLa-contaminated **`SGC-7901` / `BGC-823` / `MGC-803`** lines (incl. **`PMC7881658`** with an explicit ATCC/STR authentication statement!).",
    "  - **`0` verified closed-form clinical/ML XML errors** and **`0` oligo structural defects** after raw-XML FP rejection.",
    "",
    "## Per-Hub Clean Denominators",
    "",
    "| Hub ID | Arm | Cohort / Institution | OA XMLs | Excel Papers | Workbooks | L1 Excel | L2 Excel | L2 ICLAC v14 | Excel L1 Rate | Excel Clean Rate |",
    "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for h in PER_HUB_STATS:
    l1r = f"{h['excel_l1_rate_pct']:.1f}%" if h["excel_l1_rate_pct"] is not None else "N/A"
    clr = f"{h['excel_clean_rate_pct']:.1f}%" if h["excel_clean_rate_pct"] is not None else "N/A"
    md_lines.append(
        f"| `{h['hub_id']}` | {h['arm']} | {h['cohort']} | {h['oa_xml_papers']} | {h['excel_papers']} | {h['workbooks_scanned']} | {h['l1_excel']} | {h['l2_excel']} | {h['l2_iclac_v14']} | {l1r} | {clr} |"
    )

md_lines += [
    "",
    "**Arm 2 Ring-3 Aggregate (4 Engineering-to-Biomedicine Universities, `1` paper / distinct primary-last PI)**:",
    "- **Excel L1 Prevalence**: **`1 / 73 = 1.4%`** (`72 / 73 = 98.6%` L1-clean)",
    "- **Excel L1+L2 Prevalence**: **`2 / 73 = 2.7%`** (`71 / 73 = 97.3%` fully clean)",
    "",
    "## Verified New Hits (All Unretracted)",
    "",
    "| Tier | Modality | Hub | PMCID / PMID / DOI | Year / Journal | PI / Role | Live Status | Evidence Summary |",
    "|---|---|---|---|---|---|---|---|",
]
for v in VERIFIED_HITS:
    md_lines.append(
        f"| **`{v['tier']}`** | `{v['modality']}` | `{v['hub_id']}` | `{v['pmcid']}` / `{v['pmid']}` / `{v['doi']}` | {v['year']} *{v['journal']}* | {v['pi_name']} ({v['author_role']}) | {v['live_status']} | {v['summary_zh_or_en']} |"
    )

md_lines += [
    "",
    "## Arm 1 Cross-Modal Leakage Assessment",
    "",
    "- **`Bo Huang (CAMS IBMS / PUMC)`** (C131 `5/12 = 41.7%` Excel L1): `33` non-C131 OA XMLs scanned -> **`0` additional Source Data Excel** exposed via PMC/Springer OA, **`0` closed-form XML errors**, **`0` ICLAC v14 hits**, **`0` oligo structural defects**. His anomaly signature remains heavily concentrated in mandatory-Excel Source Data.",
    "- **`Pengwei Huo / Yan Yan (JSU)`** (C128+C142 `2/3 = 66.7%` Excel L1): `3` non-C128/C142 OA XMLs scanned -> **`0` additional OA Excel/XML/ICLAC anomalies**.",
    "- **`Yuzhou Zhao (ZZU)` & `Bo Yu (Shengjing)`** (R1 W6 unpatched image hubs): `3` and `8` non-W6 OA XMLs scanned (`1` clean Excel workbook for ZZU) -> **`0` new cross-modal anomalies**.",
    "- **`Yingwei Xue (HMU Cancer Hospital)`** (R1 W6 unpatched image hub): `75` non-W6 OA XMLs scanned (`1` clean Excel workbook) -> **significant cross-modal cell-line hygiene leakage: `7 / 75 = 9.3%` L2 ICLAC v14 Table-1 hits** (`SGC-7901 / BGC-823 / MGC-803` = HeLa, incl. `PMC7881658` with an ATCC/STR authentication statement).",
    "",
    "## Rejected False Positives (0% FP Discipline)",
    "",
]
for fp in summary["rejected_false_positives"]:
    md_lines.append(f"- **{fp['target']}**: {fp['reason']}")

md_path = os.path.join(OUT_DIR, "cluster_C160_report.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines) + "\n")

# 5. cluster_C160_report.html (standalone, zero-CDN)
def esc(s): return html.escape(str(s))

def fmt_pct(val):
    return "N/A" if val is None else f"{val:.1f}%"

hub_rows_html = "\n".join(
    f"<tr><td><code>{esc(h['hub_id'])}</code></td><td>{esc(h['cohort'])}</td>"
    f"<td class='num'>{h['oa_xml_papers']}</td><td class='num'>{h['excel_papers']}</td>"
    f"<td class='num'>{h['workbooks_scanned']}</td><td class='num'>{h['l1_excel']}</td>"
    f"<td class='num'>{h['l2_excel']}</td><td class='num'>{h['l2_iclac_v14']}</td>"
    f"<td class='num'>{fmt_pct(h['excel_l1_rate_pct'])}</td>"
    f"<td class='num'>{fmt_pct(h['excel_clean_rate_pct'])}</td></tr>"
    for h in PER_HUB_STATS
)

hit_rows_html = "\n".join(
    f"<tr><td><span class='badge {v['tier'].lower()}'>{esc(v['tier'])}</span></td>"
    f"<td><code>{esc(v['modality'])}</code></td><td><code>{esc(v['hub_id'])}</code></td>"
    f"<td><code>{esc(v['pmcid'])}</code><br><small>{esc(v['doi'])}</small></td>"
    f"<td>{esc(v['year'])} <em>{esc(v['journal'])}</em></td>"
    f"<td>{esc(v['pi_name'])}<br><small>{esc(v['author_role'])}</small></td>"
    f"<td>{esc(v['summary_zh_or_en'])}</td></tr>"
    for v in VERIFIED_HITS
)

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C160 Audit Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 28px; background: #f7f9fc; color: #1b2430; line-height: 1.5; }}
  h1, h2 {{ color: #0f2942; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin: 18px 0 24px; }}
  .kpi {{ background: #fff; border: 1px solid #d9e2ec; border-radius: 8px; padding: 14px; }}
  .kpi .val {{ font-size: 26px; font-weight: 700; color: #0f2942; }}
  .kpi .lbl {{ font-size: 12px; color: #52606d; text-transform: uppercase; letter-spacing: 0.04em; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #d9e2ec; margin: 14px 0 24px; font-size: 13px; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #e4ebf1; text-align: left; vertical-align: top; }}
  th {{ background: #0f2942; color: #fff; font-weight: 600; }}
  td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 4px; font-weight: 700; font-size: 12px; color: #fff; }}
  .badge.l1 {{ background: #c0392b; }}
  .badge.l2 {{ background: #d35400; }}
  code {{ background: #eef2f6; padding: 1px 4px; border-radius: 3px; font-size: 12px; }}
</style>
</head>
<body>
<h1>Cluster C160 Audit Report</h1>
<p><strong>Scope:</strong> Cross-Modal Serial Hub Escalation (Bo Huang CAMS IBMS, Huo/Yan JSU, Yuzhou Zhao ZZU, Yingwei Xue HMUCH, Bo Yu Shengjing) &amp; 4 Engineering-to-Biomedicine Ring-3 Universities (BIT / BUAA / USTB / HFUT) &nbsp;|&nbsp; <strong>Generated:</strong> {esc(NOW_UTC)} &nbsp;|&nbsp; <strong>Overlap vs 60,548 PMIDs / 55,580 DOIs:</strong> 0</p>
<div class="kpi-grid">
  <div class="kpi"><div class="val">199</div><div class="lbl">OA XML Papers Audited</div></div>
  <div class="kpi"><div class="val">75</div><div class="lbl">Excel Source Data Papers</div></div>
  <div class="kpi"><div class="val">239</div><div class="lbl">Workbooks Scanned</div></div>
  <div class="kpi"><div class="val">1</div><div class="lbl">New L1 Excel (BIT)</div></div>
  <div class="kpi"><div class="val">1</div><div class="lbl">New L2 Excel (HFUT)</div></div>
  <div class="kpi"><div class="val">7</div><div class="lbl">New L2 ICLAC v14 (HMUCH)</div></div>
  <div class="kpi"><div class="val">1.4%</div><div class="lbl">Arm 2 Ring-3 Excel L1</div></div>
  <div class="kpi"><div class="val">98.6%</div><div class="lbl">Arm 2 L1-Clean Rate</div></div>
</div>
<h2>Per-Hub Clean Denominators</h2>
<table>
<thead><tr><th>Hub ID</th><th>Cohort / Institution</th><th>OA XMLs</th><th>Excel Papers</th><th>WBs</th><th>L1 XL</th><th>L2 XL</th><th>L2 ICLAC</th><th>XL L1%</th><th>XL Clean%</th></tr></thead>
<tbody>{hub_rows_html}</tbody>
</table>
<h2>Verified New Hits (Unretracted, 0% FP)</h2>
<table>
<thead><tr><th>Tier</th><th>Modality</th><th>Hub</th><th>Identifiers</th><th>Venue</th><th>PI / Role</th><th>Evidence Summary</th></tr></thead>
<tbody>{hit_rows_html}</tbody>
</table>
</body>
</html>
"""
html_path = os.path.join(OUT_DIR, "cluster_C160_report.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_doc)

print("GENERATED ALL 5 DELIVERABLES:")
for p in (hits_csv, stats_csv, sum_json, md_path, html_path):
    print(f"  {p} ({os.path.getsize(p)} bytes)")
