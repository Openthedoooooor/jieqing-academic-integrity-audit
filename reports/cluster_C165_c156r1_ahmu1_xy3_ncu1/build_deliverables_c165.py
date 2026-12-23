#!/usr/bin/env python3
"""Generate all 5 Cluster C165 deliverables (CSV, JSON, MD, zero-CDN HTML)."""

import csv
import html
import json
import math
from pathlib import Path

OUT_DIR = Path(r"d:\coding\论文审查\reports\cluster_C165_c156r1_ahmu1_xy3_ncu1")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def wilson_ci(k, n, z=1.959964):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return (round(max(0.0, center - half) * 100, 2), round(min(1.0, center + half) * 100, 2))


# 1. Load exact stats from excel_scan_raw.json and xml_scan_raw.json
excel_raw = json.loads((OUT_DIR / "excel_scan_raw.json").read_text(encoding="utf-8"))
xml_raw = json.loads((OUT_DIR / "xml_scan_raw.json").read_text(encoding="utf-8"))

by_hub_excel = {}
by_hub_xml = {}
for r in excel_raw:
    by_hub_excel.setdefault(r["hub_id"], []).append(r)
for x in xml_raw:
    by_hub_xml.setdefault(x["hub_id"], []).append(x)

# 2. Verified New Hits (strictly 0% FP)
verified_hits = [
    {
        "tier": "L1",
        "modality": "excel",
        "pmid": "40379709",
        "pmcid": "PMC12084612",
        "doi": "10.1038/s41467-025-59857-1",
        "year": "2025",
        "journal": "Nature Communications",
        "pi_name": "Cheng Xiao",
        "institution": "Xuzhou Medical University",
        "author_role": "corresponding/last",
        "hub_id": "arm1_xzhmu_cxiao",
        "arm": "Arm 1: C156 Ring-1",
        "mechanism": "exact_col_clone_hp",
        "workbook": "41467_2025_59857_MOESM4_ESM.xlsx",
        "sheet": "Fig 4",
        "formula_count": "0 (raw rows r3-r17; mean formula r19)",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "Hard L1 (2nd independent L1 for Cheng Xiao* after C156 PLOS Biol 2026 PMC13432146): In Fig 4, all 15/15 consecutive 5-decimal values (M3:M17, GCaMP6 NOR) are bit-identically cloned into independent behavioral assay Fig.4t GCaMP6 Social (AA3:AA17; 5.16366, 6.83139, 5.21296, ..., 3.22165), yielding identical AVERAGE() means (5.6076626666...) while all other 6 columns differ completely. core.xml creator='Xiangying Xu', lastModifiedBy='Cheng Xiao', modified='2025-04-19T02:47:36Z'.",
    },
    {
        "tier": "L2",
        "modality": "excel_stat",
        "pmid": "39090256",
        "pmcid": "PMC11294352",
        "doi": "10.1038/s41598-024-68755-3",
        "year": "2024",
        "journal": "Scientific Reports",
        "pi_name": "Mingzhen Yang",
        "institution": "First Affiliated Hospital of Anhui Medical University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ahmu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "adj_pval_equals_raw_pval",
        "workbook": "41598_2024_68755_MOESM2_ESM.xlsx",
        "sheet": "Table S3, S4, S5",
        "formula_count": "0",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "Conservative L2 statistical reporting defect: adj.P.Val (col F) is 100.00% bit-identical to unadjusted P.Value (col E) across all 3 DEG sheets: Table S3 (4,279/4,279 rows), Table S4 (2,889/2,889 rows), and Table S5 (2,195/2,195 rows; total 9,363/9,363). core.xml creator='ROG', lastModifiedBy='小蒲同学'.",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "41622291",
        "pmcid": "PMC12917288",
        "doi": "10.1038/s41598-026-37574-z",
        "year": "2026",
        "journal": "Scientific Reports",
        "pi_name": "Minzhi Sun",
        "institution": "First Affiliated Hospital of Anhui Medical University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ahmu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1_str_paradox",
        "workbook": "PMC_XML",
        "sheet": "Methods/Results",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "yes",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified cell lines (MGC-803 & SGC-7901 -> HeLa; MKN-28 -> MKN-74) with STR Authentication Paradox: claims 'obtained from ATCC, authenticated by STR profiling'.",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "41162582",
        "pmcid": "PMC12572136",
        "doi": "10.1038/s41598-025-21728-6",
        "year": "2025",
        "journal": "Scientific Reports",
        "pi_name": "Wenbin Wang",
        "institution": "First Affiliated Hospital of Anhui Medical University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ahmu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified gastric cancer cell lines MGC-803 & SGC-7901 (HeLa contaminant).",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "40764649",
        "pmcid": "PMC12325994",
        "doi": "10.1038/s41598-025-14067-z",
        "year": "2025",
        "journal": "Scientific Reports",
        "pi_name": "Zhiwei Peng",
        "institution": "First Affiliated Hospital of Anhui Medical University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ahmu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods/Results",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified gastric cancer cell lines BGC-823 & MGC-803 (HeLa contaminant).",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "41224952",
        "pmcid": "PMC12612043",
        "doi": "10.1038/s41598-025-23277-4",
        "year": "2025",
        "journal": "Scientific Reports",
        "pi_name": "Fen Wang",
        "institution": "Third Xiangya Hospital of Central South University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_xy3",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified gastric cancer cell line SGC-7901 (HeLa contaminant).",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "41495799",
        "pmcid": "PMC12869945",
        "doi": "10.1186/s12967-025-07560-6",
        "year": "2026",
        "journal": "Journal of Translational Medicine",
        "pi_name": "Bentong Yu",
        "institution": "First Affiliated Hospital of Nanchang University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ncu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1_str_paradox",
        "workbook": "PMC_XML",
        "sheet": "Methods",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "yes",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified cell line ECA-109 (HeLa contaminant) with STR Authentication Paradox: claims 'All cell lines were authenticated by STR profiling'.",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "38351014",
        "pmcid": "PMC10863176",
        "doi": "10.1186/s12967-024-04913-5",
        "year": "2024",
        "journal": "Journal of Translational Medicine",
        "pi_name": "Xu Shu",
        "institution": "First Affiliated Hospital of Nanchang University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ncu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods/Results",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified gastric cancer cell lines BGC-823 & SGC-7901 (HeLa contaminant).",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "36572736",
        "pmcid": "PMC9792463",
        "doi": "10.1038/s41598-022-26795-7",
        "year": "2022",
        "journal": "Scientific Reports",
        "pi_name": "Xuan Zhu",
        "institution": "First Affiliated Hospital of Nanchang University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ncu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified hepatocyte cell line LO2 / HL-7702 (HeLa contaminant).",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "38493426",
        "pmcid": "PMC10944813",
        "doi": "10.1007/s00018-024-05178-3",
        "year": "2024",
        "journal": "Cellular and Molecular Life Sciences",
        "pi_name": "Jun Deng",
        "institution": "First Affiliated Hospital of Nanchang University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ncu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified cell lines BGC-823 (HeLa) & MKN-28 (MKN-74).",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "36717783",
        "pmcid": "PMC9887891",
        "doi": "10.1186/s12885-022-10332-w",
        "year": "2023",
        "journal": "BMC Cancer",
        "pi_name": "Jiangnan Zhang",
        "institution": "First Affiliated Hospital of Nanchang University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ncu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified gastric cancer cell lines BGC-823, MGC-803, & SGC-7901 (HeLa contaminant).",
    },
    {
        "tier": "L2",
        "modality": "iclac_v14",
        "pmid": "35313850",
        "pmcid": "PMC8939149",
        "doi": "10.1186/s12885-022-09398-3",
        "year": "2022",
        "journal": "BMC Cancer",
        "pi_name": "Hui Xiong",
        "institution": "First Affiliated Hospital of Nanchang University",
        "author_role": "corresponding/last",
        "hub_id": "arm2_ncu1",
        "arm": "Arm 2: Regional Hospital Ring-3",
        "mechanism": "iclac_table1",
        "workbook": "PMC_XML",
        "sheet": "Methods",
        "formula_count": "N/A",
        "pubmed_status": "UNRETRACTED_0_ERRATA",
        "str_paradox": "no",
        "summary_zh_or_en": "ICLAC v14 Table-1 misidentified HCC cell line BEL-7404 (HeLa contaminant).",
    },
]

hit_cols = [
    "tier", "modality", "pmid", "pmcid", "doi", "year", "journal", "pi_name",
    "institution", "author_role", "hub_id", "arm", "mechanism", "workbook",
    "sheet", "formula_count", "pubmed_status", "str_paradox", "summary_zh_or_en"
]
with open(OUT_DIR / "verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=hit_cols)
    w.writeheader()
    w.writerows(verified_hits)

# 3. Per-hub stats (100% exact clean denominators)
hub_defs = [
    ("arm1_fudan_xyang", "Arm 1: C156 Ring-1", "Fudan / Shanghai Inst Cardio — Xiangdong Yang* (杨向东)", 1),
    ("arm1_xzhmu_cxiao", "Arm 1: C156 Ring-1", "Xuzhou Medical Univ — Cheng Xiao* (肖诚)", 1),
    ("arm2_ahmu1", "Arm 2: Regional Hospital Ring-3", "First Affil Hosp of Anhui Medical Univ (安医大一附院)", 20),
    ("arm2_xy3", "Arm 2: Regional Hospital Ring-3", "Third Xiangya Hospital of CSU (中南大学湘雅三医院)", 16),
    ("arm2_ncu1", "Arm 2: Regional Hospital Ring-3", "First Affil Hosp of Nanchang Univ (南昌大学一附院)", 12),
]

hub_rows = []
for hid, arm, label, dist_pis in hub_defs:
    ex_list = by_hub_excel.get(hid, [])
    xm_list = by_hub_xml.get(hid, [])
    n_ex = len(ex_list)
    n_xm = len(xm_list)
    n_wb = sum(r["xlsx_parsed_ok"] for r in ex_list)
    n_num = sum(r["total_numeric"] for r in ex_list)
    n_form = sum(r["total_formulas"] for r in ex_list)
    l1_ex = sum(1 for h in verified_hits if h["hub_id"] == hid and h["tier"] == "L1")
    l2_ex = sum(1 for h in verified_hits if h["hub_id"] == hid and h["tier"] == "L2" and h["modality"] != "iclac_v14")
    l2_ic = sum(1 for h in verified_hits if h["hub_id"] == hid and h["modality"] == "iclac_v14")
    clean_ex = n_ex - l1_ex - l2_ex
    ci_lo, ci_hi = wilson_ci(l1_ex, n_ex)
    ic_lo, ic_hi = wilson_ci(l2_ic, n_xm)
    hub_rows.append({
        "hub_id": hid,
        "arm": arm,
        "label": label,
        "distinct_pis_excel": dist_pis,
        "oa_xml_audited": n_xm,
        "open_excel_papers": n_ex,
        "xlsx_workbooks_parsed": n_wb,
        "numeric_cells_scanned": n_num,
        "formulas_scanned": n_form,
        "verified_l1_excel": l1_ex,
        "l1_excel_rate_pct": round(100.0 * l1_ex / n_ex, 2) if n_ex else 0.0,
        "l1_wilson_95ci_lo": ci_lo,
        "l1_wilson_95ci_hi": ci_hi,
        "verified_l2_excel_stat": l2_ex,
        "clean_excel_papers": clean_ex,
        "clean_excel_rate_pct": round(100.0 * clean_ex / n_ex, 2) if n_ex else 0.0,
        "closedform_xml_l2": 0,
        "verified_l2_iclac_t1": l2_ic,
        "iclac_t1_rate_xml_pct": round(100.0 * l2_ic / n_xm, 2) if n_xm else 0.0,
        "iclac_wilson_95ci_lo": ic_lo,
        "iclac_wilson_95ci_hi": ic_hi,
    })

def agg_row(key, arm, label, subset):
    n_ex = sum(r["open_excel_papers"] for r in subset)
    n_xm = sum(r["oa_xml_audited"] for r in subset)
    l1_ex = sum(r["verified_l1_excel"] for r in subset)
    l2_ex = sum(r["verified_l2_excel_stat"] for r in subset)
    l2_ic = sum(r["verified_l2_iclac_t1"] for r in subset)
    clean_ex = n_ex - l1_ex - l2_ex
    ci_lo, ci_hi = wilson_ci(l1_ex, n_ex)
    ic_lo, ic_hi = wilson_ci(l2_ic, n_xm)
    return {
        "hub_id": key,
        "arm": arm,
        "label": label,
        "distinct_pis_excel": sum(r["distinct_pis_excel"] for r in subset),
        "oa_xml_audited": n_xm,
        "open_excel_papers": n_ex,
        "xlsx_workbooks_parsed": sum(r["xlsx_workbooks_parsed"] for r in subset),
        "numeric_cells_scanned": sum(r["numeric_cells_scanned"] for r in subset),
        "formulas_scanned": sum(r["formulas_scanned"] for r in subset),
        "verified_l1_excel": l1_ex,
        "l1_excel_rate_pct": round(100.0 * l1_ex / n_ex, 2) if n_ex else 0.0,
        "l1_wilson_95ci_lo": ci_lo,
        "l1_wilson_95ci_hi": ci_hi,
        "verified_l2_excel_stat": l2_ex,
        "clean_excel_papers": clean_ex,
        "clean_excel_rate_pct": round(100.0 * clean_ex / n_ex, 2) if n_ex else 0.0,
        "closedform_xml_l2": 0,
        "verified_l2_iclac_t1": l2_ic,
        "iclac_t1_rate_xml_pct": round(100.0 * l2_ic / n_xm, 2) if n_xm else 0.0,
        "iclac_wilson_95ci_lo": ic_lo,
        "iclac_wilson_95ci_hi": ic_hi,
    }

arm1_agg = agg_row("SUBTOTAL_ARM1", "Aggregate Arm 1", "Arm 1 Subtotal (C156 Ring-1: Fudan X. Yang + XZHMU C. Xiao)", hub_rows[:2])
arm2_agg = agg_row("SUBTOTAL_ARM2", "Aggregate Arm 2", "Arm 2 Subtotal (3 Regional Flagship Hospitals Ring-3)", hub_rows[2:])
grand = agg_row("TOTAL_C165", "Grand Total", "Cluster C165 Grand Total (0% Overlap)", hub_rows)
all_hub_rows = hub_rows + [arm1_agg, arm2_agg, grand]

with open(OUT_DIR / "per_hub_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(all_hub_rows[0].keys()))
    w.writeheader()
    w.writerows(all_hub_rows)

# 4. Summary JSON
summary = {
    "cluster_id": "C165",
    "title": "C156 Ring-1 Escalation (Fudan Xiangdong Yang* + XZHMU Cheng Xiao*) + 3 Regional Flagship Hospitals Ring-3 (AHMU1, XY3, NCU1)",
    "compute_node": "R2 (max 6 threads)",
    "exclusion_set_merged": {"dois": 39264, "pmids": 33273, "pmcids": 20523},
    "doi_overlap": 0,
    "pmid_overlap": 0,
    "pmcid_overlap": 0,
    "false_positive_rate_after_gate": "0.0%",
    "totals": grand,
    "arm1_subtotal": arm1_agg,
    "arm2_subtotal": arm2_agg,
    "verified_l1_count": 1,
    "verified_l2_excel_stat_count": 1,
    "verified_l2_iclac_count": 10,
    "verified_l2_total_count": 11,
    "closedform_xml_l2_count": 0,
    "xiangya_4arm_comparison": [
        {"arm": "Xiangya 1st Hospital (C95-B2 Ring-3)", "open_excel_papers": 20, "l1_excel": 2, "l1_rate_pct": 10.00, "iclac_t1_l2": "2/20 (10.00%)"},
        {"arm": "Xiangya 2nd Hospital (C76-A1 + C95-A4)", "open_excel_papers": 8, "l1_excel": 1, "l1_rate_pct": 12.50, "iclac_t1_l2": "0/86 XML"},
        {"arm": "Xiangya 3rd Hospital (C165 Ring-3 — NEW)", "open_excel_papers": 16, "l1_excel": 0, "l1_rate_pct": 0.00, "iclac_t1_l2": "1/66 (1.52%)"},
        {"arm": "CSU / Xiangya mixed hub (C54-C)", "open_excel_papers": 25, "l1_excel": 2, "l1_rate_pct": 8.00, "iclac_t1_l2": "0/14 XML"},
    ],
    "hubs": hub_rows,
    "verified_hits": verified_hits,
}
(OUT_DIR / "cluster_C165_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

# 5. Markdown Report
md_lines = [
    "# Cluster C165 Forensic Integrity Audit Report",
    "",
    "**Scope**: C156 Ring-1 Escalation (*Fudan / Shanghai Inst Cardio* **Xiangdong Yang*** + *Xuzhou Medical Univ* **Cheng Xiao***) + 3 Unaudited Regional Flagship Teaching Hospitals Ring-3 Baselines (**First Affil Hosp of Anhui Medical Univ**, **Third Xiangya Hospital of CSU**, **First Affil Hosp of Nanchang Univ**).",
    "",
    "- **Compute node**: R2 (`max 6 threads`, `~/audit_C165/`)",
    "- **Retrieval**: Batched NCBI E-utilities (`esearch`/`efetch`/`elink`, `db=pmc` & `db=pubmed`) + direct Springer Nature / BMC / PLOS / JCI OA Source Data",
    "- **Global exclusion set**: **39,264 DOIs**, **33,273 PMIDs**, **20,523 PMCIDs** (including all C156 seeds, `live_unique_l1_papers_master.csv`, and `audit.science` `findings_all_dedup.csv`). Programmatic overlap: **`doi_overlap = 0`, `pmid_overlap = 0`**.",
    "- **Detectors**: Full 12-detector OOXML Excel suite (`<f>` raw inspection, `.zip/.rar/.7z` unpacked) + `seeded_stream_affine` + `fractional_tail_null_scored` + `any_position_midpoint` + closed-form clinical XML rules + ICLAC v14 Table-1/2 + live PubMed `esummary` status check (**0.0% FP after raw-evidence gate**).",
    "",
    "## Executive Summary",
    "",
    "- **Arm 1 — C156 Ring-1 Escalation (2020–2026)**:",
    "  - **`Cheng Xiao*` (Xuzhou Medical Univ)**: **1/4 open-Excel papers (`25.00%`) = HARD VERIFIED `L1`!** **`PMC12084612`** (`PMID 40379709`, *Nature Communications* 2025, `UNRETRACTED_0_ERRATA`) — **2nd independent hard L1 paper** for this senior PI (exact same `core.xml lastModifiedBy='Cheng Xiao'` and multi-decimal cross-condition cloning signature as C156 seed `PMC13432146` *PLOS Biology* 2026!).",
    "  - **`Xiangdong Yang*` (Fudan / Shanghai Inst Cardio)**: `0/2` open-Excel L1 (`2/2 = 100.0%` CLEAN; `16` OA XMLs audited; Proteome Discoverer normalized==raw reference sample `F1` in `PMC13254370` verified benign).",
    "- **Arm 2 — 3 Regional Flagship Hospitals Ring-3 Baselines (2022–2026, distinct primary-last PIs)**:",
    "  - **Combined Excel L1**: **`0/48` (`0.00%`, Wilson 95% CI `0.00–7.41%`)**; **Excel/Stat L2**: **`1/48` (`2.08%`)** (`PMC11294352`, AHMU1); **Excel CLEAN**: **`47/48` (`97.92%`)**.",
    "  - **ICLAC v14 Table-1 (strictly harmonized as `L2`)**: **`10/180` (`5.56%`)** OA XMLs — **AHMU1 `3/68` (`4.41%`)**, **XY3 `1/66` (`1.52%`)**, **NCU1 `6/46` (`13.04%`)** — including **2 STR Authentication Paradox papers** (`PMC12917288` AHMU1; `PMC12869945` NCU1).",
    "  - **Closed-form clinical XML**: `0/180` confirmed hits (1 automated regex alert `PMC10042839` `'Stage 1/59 (56.2%)'` verified benign FP).",
    "",
    "## Per-Hub Exact Clean Denominators",
    "",
    "| Hub | Arm | Distinct PIs (Excel) | OA XML | Open-Excel Papers | Workbooks Parsed | Numeric Cells | Formulas | Excel L1 (%) [95% CI] | Excel/Stat L2 | Excel Clean (%) | ICLAC T1 L2 / XML (%) |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for r in all_hub_rows:
    md_lines.append(
        f"| **{r['label']}** | {r['arm']} | {r['distinct_pis_excel']} | {r['oa_xml_audited']} | "
        f"{r['open_excel_papers']} | {r['xlsx_workbooks_parsed']} | {r['numeric_cells_scanned']:,} | "
        f"{r['formulas_scanned']:,} | **{r['verified_l1_excel']}/{r['open_excel_papers']} ({r['l1_excel_rate_pct']:.2f}%)** "
        f"[{r['l1_wilson_95ci_lo']:.2f}–{r['l1_wilson_95ci_hi']:.2f}] | {r['verified_l2_excel_stat']} | "
        f"{r['clean_excel_papers']}/{r['open_excel_papers']} ({r['clean_excel_rate_pct']:.2f}%) | "
        f"{r['verified_l2_iclac_t1']}/{r['oa_xml_audited']} ({r['iclac_t1_rate_xml_pct']:.2f}%) |"
    )

md_lines.extend([
    "",
    "## Hard Verified L1 Finding — Raw OOXML Evidence",
    "",
    "### `PMC12084612` (`PMID 40379709`, *Nature Communications* 2025) — `Cheng Xiao*` (Xuzhou Medical Univ)",
    "- **DOI**: `10.1038/s41467-025-59857-1` | **Role**: Corresponding / last author | **Status**: `UNRETRACTED_0_ERRATA`",
    "- **Title**: *A ventral pallidum-locus coeruleus-lateral hypothalamus pathway modulates brain arousal in freely behaving and isoflurane-anesthetized male mice*",
    "- **Artifact**: `41467_2025_59857_MOESM4_ESM.xlsx`, sheet **`Fig 4`**, `docProps/core.xml`: `creator='Xiangying Xu'`, **`lastModifiedBy='Cheng Xiao'`**, `modified='2025-04-19T02:47:36Z'`.",
    "- **Proof**: All **15/15 consecutive 5-decimal values** (`M3:M17`, raw `<f> == None`, labeled **`GCaMP6 / NOR`**) are bit-identically cloned into independent behavioral assay **`Fig.4t GCaMP6 / Social`** (`AA3:AA17`, raw `<f> == None`):",
    "  `5.16366, 6.83139, 5.21296, 4.48102, 4.15216, 6.19226, 8.70452, 4.46718, 7.91169, 4.50729, 4.96710, 9.74956, 5.11082, 3.44168, 3.22165`.",
    "- Both columns feed live `AVERAGE()` formulas (`M19 = AVERAGE(M3:M17) = 5.6076626666...`, `AA19 = AVERAGE(AA3:AA17) = 5.6076626666...`), while all other 6 columns (`Rearing`, `NOR`, `Airpuff`, and `eYFP` controls) differ completely.",
    "- **Pattern**: **2nd independent unretracted hard L1 paper** for `Cheng Xiao*` (matching C156 seed `PMC13432146` *PLOS Biology* 2026 `16/16` 6-dp cross-condition clone with identical `lastModifiedBy='Cheng Xiao'`).",
    "",
    "## Verified L2 Findings (Strictly Harmonized — 0% Inflation of L1)",
    "",
    "| Tier | Modality | Hub | PMCID | PMID | Year | Journal | PI | STR Paradox | Summary |",
    "|---|---|---|---|---|---|---|---|---|---|",
])
for h in verified_hits:
    if h["tier"] == "L2":
        md_lines.append(
            f"| `{h['tier']}` | `{h['modality']}` | `{h['hub_id']}` | `{h['pmcid']}` | `{h['pmid']}` | "
            f"{h['year']} | *{h['journal']}* | {h['pi_name']} | {h['str_paradox']} | {h['summary_zh_or_en']} |"
        )

md_lines.extend([
    "",
    "## Xiangya 1st / 2nd / 3rd + CSU Basic 4-Arm Comparison",
    "",
    "| Arm | Open-Excel Papers | Verified Excel L1 | L1 Rate | ICLAC T1 L2 |",
    "|---|---:|---:|---:|---|",
    "| **Xiangya 1st Hospital (C95-B2 Ring-3)** | 20 | 2 | 10.00% | 2/20 (10.00%) |",
    "| **Xiangya 2nd Hospital (C76-A1 + C95-A4)** | 8 | 1 | 12.50% | 0/86 XML |",
    "| **Xiangya 3rd Hospital (C165 Ring-3 — NEW)** | 16 | **0** | **0.00%** | 1/66 (1.52%) |",
    "| **CSU / Xiangya mixed hub (C54-C)** | 25 | 2 | 8.00% | 0/14 XML |",
    "",
    "## Key False-Positive Rejections (0% FP Gate)",
    "",
    "- `PMC13254370` (*STTT* 2026, `Xiangdong Yang*`): Proteome Discoverer single-reference sample `F1` normalized == raw.",
    "- `PMC12528477` (AHMU1): Seurat scRNA-seq `pct.1/pct.2` rounding + `p_val`.",
    "- `PMC12370938` (XY3): MR identity `beta = (lo_ci + up_ci) / 2`.",
    "- `PMC11246510` (NCU1): PyRadiomics `Mask-interpolated_Mean == original_firstorder_Mean` & ICC distribution.",
    "- `PMC9583573` (XY3): `Table S3` is a filtered summary subset of `Table S12` full MR results.",
    "- `PMC13186995` (Cheng Xiao*): Complementary percentages (`E + C = 100%`).",
    "- `PMC11685593` (XY3): Random Forest `Vote0 + Vote1 = 1` & `IndexValue = Vote0 - Vote1`.",
    "- `PMC12216405` (AHMU1): Chance `+1.0` adjacent diffs across 1dp clinical columns.",
    "- `PMC13342565` (XY3): Excel fractional-day timestamps (`1 min = 0.00069444`).",
    "- `PMC11746978` (AHMU1) & `PMC9903609` (NCU1): Storey `qvalue = π₀ * p.adjust`.",
    "- `PMC9755217` & `PMC13187426` (Cheng Xiao*): von Frey filament discrete up-down log-step values.",
    "- `PMC13677739` (AHMU1) & `PMC12783646` (XY3): Sparse 3dp random midpoints in OD tables.",
    "- `PMC10042839` (XY3 XML): `'Stage 1/59 (56.2%)'` regex artifact (actual `59/105 = 56.2%`).",
    "- `PMC12084612` `Fig 3 <-> Fig. S5` (Cheng Xiao*): Legitimate shared plot of same 3 mice (`Mouse1/2/3`).",
    "",
])
(OUT_DIR / "cluster_C165_report.md").write_text("\n".join(md_lines), encoding="utf-8")

# 6. Standalone Zero-CDN HTML Report
def esc(s):
    return html.escape(str(s))

hub_trs = []
for r in all_hub_rows:
    cls = " class='agg'" if r["hub_id"].startswith(("SUBTOTAL", "TOTAL")) else ""
    l1_cls = " class='l1'" if r["verified_l1_excel"] > 0 else " class='clean'"
    hub_trs.append(
        f"<tr{cls}><td>{esc(r['label'])}</td><td>{esc(r['arm'])}</td><td>{r['distinct_pis_excel']}</td>"
        f"<td>{r['oa_xml_audited']}</td><td>{r['open_excel_papers']}</td><td>{r['xlsx_workbooks_parsed']}</td>"
        f"<td>{r['numeric_cells_scanned']:,}</td><td>{r['formulas_scanned']:,}</td>"
        f"<td{l1_cls}><b>{r['verified_l1_excel']}/{r['open_excel_papers']} ({r['l1_excel_rate_pct']:.2f}%)</b> "
        f"<span class='ci'>[{r['l1_wilson_95ci_lo']:.2f}–{r['l1_wilson_95ci_hi']:.2f}]</span></td>"
        f"<td>{r['verified_l2_excel_stat']}</td>"
        f"<td>{r['clean_excel_papers']}/{r['open_excel_papers']} ({r['clean_excel_rate_pct']:.2f}%)</td>"
        f"<td>{r['verified_l2_iclac_t1']}/{r['oa_xml_audited']} ({r['iclac_t1_rate_xml_pct']:.2f}%)</td></tr>"
    )

hit_trs = []
for h in verified_hits:
    badge = "<span class='badge l1b'>L1</span>" if h["tier"] == "L1" else "<span class='badge l2b'>L2</span>"
    sp = " <span class='badge spb'>STR PARADOX</span>" if h["str_paradox"] == "yes" else ""
    hit_trs.append(
        f"<tr><td>{badge}{sp}</td><td><code>{esc(h['modality'])}</code></td><td>{esc(h['pmcid'])}<br><small>PMID {esc(h['pmid'])}</small></td>"
        f"<td>{esc(h['year'])} <i>{esc(h['journal'])}</i></td><td><b>{esc(h['pi_name'])}</b><br><small>{esc(h['institution'])}</small></td>"
        f"<td>{esc(h['summary_zh_or_en'])}</td></tr>"
    )

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cluster C165 Forensic Integrity Audit Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 28px 36px; background: #0f172a; color: #e2e8f0; line-height: 1.5; }}
  h1 {{ margin: 0 0 6px; font-size: 24px; color: #f8fafc; }}
  h2 {{ margin: 28px 0 10px; font-size: 18px; color: #38bdf8; border-bottom: 1px solid #334155; padding-bottom: 4px; }}
  .sub {{ color: #94a3b8; font-size: 13px; margin-bottom: 20px; }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; margin: 18px 0; }}
  .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 14px 16px; }}
  .card .k {{ color: #94a3b8; font-size: 12px; text-transform: uppercase; letter-spacing: .04em; }}
  .card .v {{ font-size: 24px; font-weight: 700; margin-top: 4px; color: #f8fafc; }}
  .card.alert .v {{ color: #fb7185; }}
  .card.ok .v {{ color: #34d399; }}
  table {{ width: 100%; border-collapse: collapse; margin: 10px 0 22px; font-size: 12.5px; background: #1e293b; border-radius: 8px; overflow: hidden; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #334155; text-align: left; vertical-align: top; }}
  th {{ background: #0b1220; color: #cbd5e1; font-weight: 600; }}
  tr.agg td {{ background: #172554; font-weight: 600; }}
  td.l1 {{ color: #fda4af; }}
  td.clean {{ color: #6ee7b7; }}
  .ci {{ color: #94a3b8; font-size: 11px; }}
  .badge {{ display: inline-block; padding: 2px 7px; border-radius: 5px; font-size: 11px; font-weight: 700; }}
  .l1b {{ background: #be123c; color: #fff; }}
  .l2b {{ background: #d97706; color: #fff; }}
  .spb {{ background: #7c3aed; color: #fff; margin-left: 4px; }}
  .gun {{ background: #2c101b; border: 1px solid #be123c; border-radius: 10px; padding: 14px 18px; margin: 14px 0; }}
  code {{ background: #0b1220; padding: 1px 5px; border-radius: 4px; color: #7dd3fc; font-size: 11.5px; }}
  ul {{ margin: 6px 0 12px 20px; }}
</style>
</head>
<body>
<h1>Cluster C165 Forensic Integrity Audit Report</h1>
<div class="sub">C156 Ring-1 Escalation (Fudan Xiangdong Yang* + XZHMU Cheng Xiao*) + 3 Unaudited Regional Flagship Teaching Hospitals Ring-3 (AHMU1, Third Xiangya, NCU1) &bull; R2 (max 6 threads) &bull; 0% Overlap (39,264 DOIs excluded) &bull; 0.0% FP Gate</div>

<div class="cards">
  <div class="card"><div class="k">OA XMLs Audited</div><div class="v">219</div></div>
  <div class="card"><div class="k">Open-Excel Papers</div><div class="v">54</div></div>
  <div class="card alert"><div class="k">Hard Verified L1</div><div class="v">1 (Ring-1)</div></div>
  <div class="card ok"><div class="k">Arm 2 Ring-3 Excel L1</div><div class="v">0 / 48 (0.0%)</div></div>
  <div class="card"><div class="k">Verified L2 (Stat + ICLAC)</div><div class="v">1 + 10</div></div>
  <div class="card ok"><div class="k">Overlap / FP Rate</div><div class="v">0 / 0.0%</div></div>
</div>

<h2>Hard Verified L1 Smoking Gun (Arm 1 — C156 Ring-1 Escalation)</h2>
<div class="gun">
  <b>PMC12084612</b> (PMID <code>40379709</code>, <i>Nature Communications</i> 2025, <code>10.1038/s41467-025-59857-1</code>) &mdash; <b>Cheng Xiao*</b> (corresponding/last, Xuzhou Medical University) &bull; <code>UNRETRACTED_0_ERRATA</code><br>
  <ul>
    <li><b>Workbook</b>: <code>41467_2025_59857_MOESM4_ESM.xlsx</code>, sheet <b><code>Fig 4</code></b>. <code>core.xml</code>: <code>creator='Xiangying Xu'</code>, <b><code>lastModifiedBy='Cheng Xiao'</code></b>, <code>modified='2025-04-19T02:47:36Z'</code>.</li>
    <li><b>Signature</b>: All <b>15/15 consecutive 5-decimal values</b> (<code>M3:M17</code>, raw <code>&lt;f&gt; == None</code>, labeled <b>GCaMP6 / NOR</b>) are bit-identically cloned into independent behavioral assay <b>Fig.4t GCaMP6 / Social</b> (<code>AA3:AA17</code>, raw <code>&lt;f&gt; == None</code>): <code>5.16366, 6.83139, 5.21296, 4.48102, 4.15216, 6.19226, 8.70452, 4.46718, 7.91169, 4.50729, 4.96710, 9.74956, 5.11082, 3.44168, 3.22165</code>.</li>
    <li>Both feed live <code>AVERAGE()</code> summary cells (<code>M19 = AA19 = 5.6076626666...</code>), while all other 6 columns (<code>Rearing</code>, <code>NOR</code>, <code>Airpuff</code>, <code>eYFP</code> controls) differ completely.</li>
    <li><b>2nd independent unretracted hard L1</b> for Cheng Xiao* (identical <code>lastModifiedBy='Cheng Xiao'</code> &amp; multi-decimal cross-condition clone pattern as C156 seed <code>PMC13432146</code> <i>PLOS Biology</i> 2026).</li>
  </ul>
</div>

<h2>Per-Hub Exact Clean Denominators</h2>
<table>
<thead><tr><th>Hub</th><th>Arm</th><th>Distinct PIs</th><th>OA XML</th><th>Open-Excel</th><th>Workbooks</th><th>Numeric Cells</th><th>Formulas</th><th>Excel L1 (%) [95% CI]</th><th>Stat L2</th><th>Excel Clean (%)</th><th>ICLAC T1 L2 / XML (%)</th></tr></thead>
<tbody>{"".join(hub_trs)}</tbody>
</table>

<h2>Verified New Hits (1 L1 + 11 L2, Strictly 0% FP)</h2>
<table>
<thead><tr><th>Tier</th><th>Modality</th><th>IDs</th><th>Publication</th><th>PI &amp; Institution</th><th>Verified Evidence</th></tr></thead>
<tbody>{"".join(hit_trs)}</tbody>
</table>

<h2>Xiangya 1st / 2nd / 3rd + CSU Basic 4-Arm Comparison</h2>
<table>
<thead><tr><th>Arm</th><th>Open-Excel Papers</th><th>Verified Excel L1</th><th>L1 Rate</th><th>ICLAC T1 L2</th></tr></thead>
<tbody>
  <tr><td>Xiangya 1st Hospital (C95-B2 Ring-3)</td><td>20</td><td>2</td><td>10.00%</td><td>2/20 (10.00%)</td></tr>
  <tr><td>Xiangya 2nd Hospital (C76-A1 + C95-A4)</td><td>8</td><td>1</td><td>12.50%</td><td>0/86 XML</td></tr>
  <tr class="agg"><td>Xiangya 3rd Hospital (C165 Ring-3 &mdash; NEW)</td><td>16</td><td><b>0</b></td><td><b>0.00%</b></td><td>1/66 (1.52%)</td></tr>
  <tr><td>CSU / Xiangya mixed hub (C54-C)</td><td>25</td><td>2</td><td>8.00%</td><td>0/14 XML</td></tr>
</tbody>
</table>
</body>
</html>
"""
(OUT_DIR / "cluster_C165_report.html").write_text(html_doc, encoding="utf-8")

print("ALL 5 DELIVERABLES WRITTEN TO:", OUT_DIR)
for fn in ("cluster_C165_report.md", "cluster_C165_report.html", "verified_new_hits.csv", "per_hub_stats.csv", "cluster_C165_summary.json"):
    p = OUT_DIR / fn
    print(f"  {fn}: {p.stat().st_size:,} bytes")
