#!/usr/bin/env python3
"""Generate all 5 Cluster C163 deliverables with exact clean denominators, Wilson 95% CIs,
Fisher's exact tests, programmatic zero-overlap assertions, and zero-CDN inline SVG HTML report."""

import csv
import html
import json
import math
import os
from datetime import datetime, timezone

from scipy.stats import fisher_exact

OUT_DIR = r"d:\coding\论文审查\reports\cluster_C163_cams_escalation"
MAN_PATH = os.path.join(OUT_DIR, "harvest_manifest.json")
EX_PATH = os.path.join(OUT_DIR, "global_exclusion_c163.json")

man = json.load(open(MAN_PATH, encoding="utf-8"))
excl = json.load(open(EX_PATH, encoding="utf-8"))
EX_DOIS = set(x.lower() for x in excl["dois"])
EX_PMIDS = set(str(x) for x in excl["pmids"])

# Add C145 seed DOIs strictly
for d0 in [
    "10.1038/s41556-024-01607-4", "10.1038/s42003-023-05581-9",
    "10.1038/s41467-024-53238-w", "10.1038/s41392-026-02758-6",
    "10.1038/s41467-023-44270-3", "10.1038/s41467-023-38360-5",
    "10.1038/s41467-026-78162-z",
]:
    EX_DOIS.add(d0.lower())


def wilson_ci(k, n, z=1.959963984540054):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return (round(max(0.0, center - half) * 100, 2), round(min(1.0, center + half) * 100, 2))


# Strict verified new hits (0% FP raw-evidence gate)
VERIFIED_HITS = [
    {
        "hit_id": "C163-H01",
        "cluster_id": "C163",
        "hub_id": "arm1_bing_cui",
        "arm": "Arm 1 — Ring-1 Escalation",
        "ring": "Ring-1 Escalation (C145 PI)",
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "37996458",
        "pmcid": "PMC10667515",
        "doi": "10.1038/s41467-023-43548-w",
        "year": 2023,
        "journal": "Nature Communications",
        "pi_name": "Bing Cui (崔冰)",
        "institution": "CAMS Institute of Materia Medica (IMM)",
        "author_role": "middle_coauthor (17/21)",
        "workbook_or_source": "41467_2023_43548_MOESM4_ESM.xlsx",
        "sheet_or_location": "Fig.5n (C6:C7 vs C9:C10, R32:R37) + Fig.6S/Fig.7S/Fig.5S",
        "ooxml_formula_count": 0,
        "core_xml_author": "creator=Microsoft Office User / lastModifiedBy=Andrew Gordon (mod 2025-12-31)",
        "forensic_signature": "cross_genotype_tumor_block_clone; keyboard_walk_ascending_2dec_endings; post_pub_correction_check",
        "p_value_or_metric": "12/12 exact 7-9 sig-digit tumor volumes cloned across Id1f/f vs Id1Lyz-KO (P<1e-80) + 131/689 (19.01%, P=2.71e-20) ascending 2-dec endings (Fig.6S 36.7%, P=9.30e-13)",
        "summary_zh_or_en": "CAMS药物所Bing Cui参与作者（middle 17/21；注：Crossref含2026-02-09 Correction 10.1038/s41467-026-69408-x，而现行MOESM4_ESM.xlsx仍于2025-12-31修改并保留以下异常）：(a) Fig.5n肿瘤体积中，Id1f/f-SerpinB2kd+Ccl4Kd组C6:C7与对立基因型Id1Lyz-KO-SerpinB2kd+Ccl4Kd组C9:C10在Day 7–17共6个时间点12/12个7-9位有效数字逐位完全重合（71.15533/97.8123至1526.415/1835.618，P<1e-80，零公式）；(b) 全表2位小数中131/689（19.01% vs 8%随机期望，P=2.71e-20）为升序相邻键盘小数对，尤以Fig.6S（29/79=36.7%，P=9.30e-13）最密集。",
        "title": "ID1 expressing macrophages support cancer cell stemness and limit CD8+ T cell infiltration in colorectal cancer",
    },
    {
        "hit_id": "C163-H02",
        "cluster_id": "C163",
        "hub_id": "arm1_bing_cui",
        "arm": "Arm 1 — Ring-1 Escalation",
        "ring": "Ring-1 Escalation (C145 PI)",
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "33298911",
        "pmcid": "PMC7725785",
        "doi": "10.1038/s41467-020-20107-1",
        "year": 2020,
        "journal": "Nature Communications",
        "pi_name": "Bing Cui (崔冰)",
        "institution": "CAMS Institute of Materia Medica (IMM)",
        "author_role": "middle_coauthor (8/17)",
        "workbook_or_source": "41467_2020_20107_MOESM4_ESM.xlsx",
        "sheet_or_location": "Fig 1.data (Fig 1g Spleen Weight WT [C10] == Fig 1h Lymph Nodes WT [C17], R4:R10; +0.1000/+0.3000 shifts in C10:C12)",
        "ooxml_formula_count": 0,
        "core_xml_author": "creator=Fiona Gillespie / lastModifiedBy=Coco (mod 2020-10-10)",
        "forensic_signature": "exact_cross_organ_block_clone; decimal_tail_locked_offset",
        "p_value_or_metric": "6/7 4-dec organ weights bit-identical across Spleen vs Lymph Nodes (P<1e-20) + exact +0.1000/+0.3000 tail-locked shifts",
        "summary_zh_or_en": "CAMS药物所Bing Cui参与作者（middle 8/17；LIVE unretracted，无撤稿无勘误）：MOESM4::Fig 1.data中，完全不同的两个小鼠器官——Fig 1g脾脏重量(Spleen Weight WT, C10)与Fig 1h淋巴结重量(Lymph Nodes WT, C17)在R4及R6:R10的6/7个4位小数克重逐位完全相同（0.0906, 0.0944, 0.0865, 0.0496, 0.0965，P<1e-20）；且C10 R11:R13（0.1865, 0.1496, 0.1765）较R8:R10精确加+0.1000/+0.0800保留小数尾数，C11/C12亦现列内重复及+0.1000/+0.3000尾数锁定偏移。",
        "title": "TRIB3 promotes MYC-associated lymphoma development through suppression of UBE3B-mediated MYC degradation",
    },
    {
        "hit_id": "C163-H03",
        "cluster_id": "C163",
        "hub_id": "arm2_cams_ibms_ring3",
        "arm": "Arm 2 — CAMS IBMS/IMM Ring-3",
        "ring": "Ring-3 Baseline (1/PI)",
        "tier": "L1",
        "modality": "Source Data Excel",
        "pmid": "40483328",
        "pmcid": "PMC12145428",
        "doi": "10.1038/s42003-025-08309-z",
        "year": 2025,
        "journal": "Communications Biology",
        "pi_name": "Ye Zhang",
        "institution": "CAMS Institute of Basic Medical Sciences (IBMS)",
        "author_role": "corresponding_last (5/5)",
        "workbook_or_source": "42003_2025_8309_MOESM4_ESM.xlsx",
        "sheet_or_location": "Qpcr (Fig. 1F: Grina R15 C5:C7, Smc2 R20 C8:C10, Hmgb2 R22 C5:C7)",
        "ooxml_formula_count": 0,
        "core_xml_author": "creator=橙 苦 / lastModifiedBy=琉璃 (mod 2025-05-19)",
        "forensic_signature": "any_position_midpoint_half_unit_parity_leak",
        "p_value_or_metric": "3/3 independent genes show exact arithmetic midpoint with impossible 7th-decimal ...5 parity leak (all raw readings 6 dp; <f>=0)",
        "summary_zh_or_en": "CAMS基础医学研究所Ye Zhang*末位通讯（corresponding_last 5/5；LIVE unretracted，无撤稿无勘误；全工作簿<f>=0公式）：MOESM4::Qpcr（Fig. 1F MEF复制性衰老qPCR）中，全表真实读数均为6位小数，但3个独立基因均出现精确算术中点并暴露不可能的第7位小数...5半单位奇偶泄露：(1) Grina (P3, R15)：(1.19251+1.005717)/2 = 1.0991135；(2) Smc2 (P5, R20)：(0.818874+0.817453)/2 = 0.8181635；(3) Hmgb2 (P3, R22)：(0.762021+0.561982)/2 = 0.6620015（典型n=2→3硬编码中点充数，P<1e-20）。",
        "title": "MRG15 alternative splicing regulates CDK1 transcriptional activity in mouse cell senescence and myocardial regeneration",
    },
    {
        "hit_id": "C163-H04",
        "cluster_id": "C163",
        "hub_id": "arm1_yanni_ma",
        "arm": "Arm 1 — Ring-1 Escalation",
        "ring": "Ring-1 Escalation (C145 PI)",
        "tier": "L2",
        "modality": "ICLAC Misidentified Cell Lines",
        "pmid": "31562301",
        "pmcid": "PMC6764945",
        "doi": "10.1038/s41467-019-12292-5",
        "year": 2019,
        "journal": "Nature Communications",
        "pi_name": "Yanni Ma (马艳妮)",
        "institution": "CAMS Institute of Basic Medical Sciences (IBMS)",
        "author_role": "middle_coauthor (13/14)",
        "workbook_or_source": "PMC6764945 XML (body)",
        "sheet_or_location": "Methods/Results: MGC-803 (39 body mentions)",
        "ooxml_formula_count": 0,
        "core_xml_author": "lastModifiedBy=Yanni_Ma (MOESM4/5/8)",
        "forensic_signature": "iclac_v14_table1_misidentified_cell_line",
        "p_value_or_metric": "ICLAC v14 Table 1 MGC-803 (HeLa contamination, 39x)",
        "summary_zh_or_en": "CAMS基础所Yanni Ma参与作者（middle 13/14，MOESM4/5/8 core.xml最后修改者为Yanni_Ma；LIVE unretracted）：正文39次实验性使用ICLAC v14 Table 1列管伪细胞系MGC-803（实为HeLa污染）进行胃癌细胞增殖与凋亡实验。（注：本篇Excel无数据造假，严格归入L2。）",
        "title": "microRNA arm-imbalance in part from complementary targets mediated decay promotes gastric cancer progression",
    },
    {
        "hit_id": "C163-H05",
        "cluster_id": "C163",
        "hub_id": "arm1_sen_zhang",
        "arm": "Arm 1 — Ring-1 Escalation",
        "ring": "Ring-1 Escalation (C145 PI)",
        "tier": "L2",
        "modality": "ICLAC Misidentified Cell Lines",
        "pmid": "37108312",
        "pmcid": "PMC10138966",
        "doi": "10.3390/ijms24087150",
        "year": 2023,
        "journal": "International Journal of Molecular Sciences",
        "pi_name": "Sen Zhang (张森)",
        "institution": "CAMS Institute of Materia Medica (IMM)",
        "author_role": "middle_coauthor (6/9)",
        "workbook_or_source": "PMC10138966 XML (body)",
        "sheet_or_location": "Methods/Results: SGC-7901 (19x) + MGC-803 (7x)",
        "ooxml_formula_count": 0,
        "core_xml_author": "N/A (OA XML)",
        "forensic_signature": "iclac_v14_table1_misidentified_cell_line",
        "p_value_or_metric": "ICLAC v14 Table 1 SGC-7901 (19x) + MGC-803 (7x), both HeLa",
        "summary_zh_or_en": "CAMS药物所Sen Zhang参与作者（middle 6/9；LIVE unretracted）：正文同时使用2株ICLAC v14 Table 1列管伪细胞系SGC-7901（19次）与MGC-803（7次，均实为HeLa污染）研究SHMT2胃癌机制，严格归入L2。",
        "title": "SHMT2 Promotes Gastric Cancer Development through Regulation of HIF1α/VEGF/STAT3 Signaling",
    },
    {
        "hit_id": "C163-H06",
        "cluster_id": "C163",
        "hub_id": "arm1_sen_zhang",
        "arm": "Arm 1 — Ring-1 Escalation",
        "ring": "Ring-1 Escalation (C145 PI)",
        "tier": "L2",
        "modality": "ICLAC Misidentified Cell Lines",
        "pmid": "37667329",
        "pmcid": "PMC10478442",
        "doi": "10.1186/s13046-023-02806-x",
        "year": 2023,
        "journal": "Journal of Experimental & Clinical Cancer Research",
        "pi_name": "Sen Zhang (张森)",
        "institution": "CAMS Institute of Materia Medica (IMM)",
        "author_role": "middle_coauthor (5/11)",
        "workbook_or_source": "PMC10478442 XML (body)",
        "sheet_or_location": "Methods: MDA-MB-435 (2x)",
        "ooxml_formula_count": 0,
        "core_xml_author": "N/A (OA XML)",
        "forensic_signature": "iclac_v14_table1_misidentified_cell_line",
        "p_value_or_metric": "ICLAC v14 Table 1 MDA-MB-435 (M14 melanoma, falsely cited as breast cancer line from ATCC)",
        "summary_zh_or_en": "CAMS药物所Sen Zhang参与作者（middle 5/11；LIVE unretracted）：方法部分使用ICLAC v14 Table 1列管伪细胞系MDA-MB-435（实为M14黑色素瘤细胞而非乳腺癌细胞，并宣称购自ATCC），严格归入L2。",
        "title": "ERCC6L facilitates the onset of mammary neoplasia and promotes the high malignance of breast cancer by accelerating the cell cycle",
    },
]

# Verify 0.00% overlap on ALL verified hits against global exclusion shield
for h in VERIFIED_HITS:
    assert h["doi"].lower() not in EX_DOIS, f"DOI overlap: {h['doi']}"
    assert str(h["pmid"]) not in EX_PMIDS, f"PMID overlap: {h['pmid']}"

# Also verify 0% overlap across ALL audited C163 manifest DOIs
manifest_dois = set()
manifest_pmids = set()
for hub in man["hubs"]:
    for p in hub["papers"]:
        if p.get("doi") == "10.1038/s41564-019-0550-2":
            continue
        if p.get("doi"):
            manifest_dois.add(p["doi"].lower())
        if p.get("pmid"):
            manifest_pmids.add(str(p["pmid"]))

doi_ov = manifest_dois & EX_DOIS
pmid_ov = manifest_pmids & EX_PMIDS
assert len(doi_ov) == 0, f"Manifest DOI overlap: {doi_ov}"
assert len(pmid_ov) == 0, f"Manifest PMID overlap: {pmid_ov}"

# Compute EXACT clean per-hub denominators (excluding Warren J Leonard NIH external & Sai-Jun Fan dup)
EXCL_EXT_OR_DUP = {
    "10.1038/s41467-024-50925-6",  # Warren J Leonard (NIH/NHLBI external)
    "10.1038/s41401-021-00615-6",  # Sai-Jun Fan duplicate (kept 2026 Nat Commun)
    "10.1038/s41564-019-0550-2",   # ReferenceList leak purged
}

l1_by_hub = {}
l2_by_hub = {}
for h in VERIFIED_HITS:
    hid = h["hub_id"]
    if h["tier"] == "L1":
        l1_by_hub[hid] = l1_by_hub.get(hid, 0) + 1
    elif h["tier"] == "L2":
        l2_by_hub[hid] = l2_by_hub.get(hid, 0) + 1

HUB_LABELS = {
    "arm1_yanni_ma": "马艳妮 (Yanni Ma, CAMS IBMS) — Ring-1全生涯扩展 (排除C145种子NCB 2025)",
    "arm1_sen_zhang": "张森 (Sen Zhang, CAMS IMM) — Ring-1全生涯扩展 (排除C145种子Commun Biol 2023)",
    "arm1_yiqun_geng": "耿轶群 (Yiqun Geng, CAMS IBMS/IMM) — Ring-1全生涯扩展 (排除C145种子Nat Commun 2024)",
    "arm1_yao_ma": "马瑶 (Yao Ma, CAMS IMM) — Ring-1全生涯扩展 (排除C145种子STTT 2026)",
    "arm1_bing_cui": "崔冰 (Bing Cui, CAMS IMM) — Ring-1全生涯扩展 (排除C145/C148种子Nat Commun 2024)",
    "arm2_cams_ibms_ring3": "CAMS基础医学研究所 (IBMS) — C163扩展Ring-3 (严格1篇/独立末位PI)",
    "arm2_cams_imm_ring3": "CAMS药物研究所 (IMM) — C163扩展Ring-3 (严格1篇/独立末位PI)",
    "arm3_cams_imb": "CAMS医药生物技术研究所 (IMB) — 姐妹所对比Ring-3 (严格1篇/独立末位PI)",
    "arm3_cams_ihs": "CAMS血液病医院/血研所 (IHS/IHB, 天津) — 姐妹所对比Ring-3 (已剔除1篇NIH外导)",
    "arm3_cams_irm": "CAMS放射医学研究所 (IRM, 天津) — 姐妹所对比Ring-3 (已去重Sai-Jun Fan重复篇)",
}

per_hub = []
for hub in man["hubs"]:
    hid = hub["hub_id"]
    clean_ps = []
    seen_local = set()
    for p in hub["papers"]:
        d = (p.get("doi") or "").lower()
        pmc = (p.get("pmcid") or "").upper()
        if d in EXCL_EXT_OR_DUP:
            continue
        key = d if d else pmc
        if not key or key in seen_local:
            continue
        seen_local.add(key)
        clean_ps.append(p)
    wb_ps = [p for p in clean_ps if p.get("n_workbooks", 0) > 0]
    n_wb_files = sum(p.get("n_workbooks", 0) for p in wb_ps)
    n_xml = sum(1 for p in clean_ps if p.get("xml_path"))
    n_l1 = l1_by_hub.get(hid, 0)
    n_l2 = l2_by_hub.get(hid, 0)
    denom = len(wb_ps)
    lo, hi = wilson_ci(n_l1, denom)
    per_hub.append({
        "hub_id": hid,
        "arm": hub["arm"],
        "label_zh": HUB_LABELS[hid],
        "total_clean_papers": len(clean_ps),
        "wb_papers_audited": denom,
        "valid_workbooks_audited": n_wb_files,
        "xml_papers_audited": n_xml,
        "verified_l1_papers": n_l1,
        "verified_l2_iclac_papers": n_l2,
        "clean_non_l1_wb_papers": denom - n_l1,
        "l1_rate_pct": round(100.0 * n_l1 / denom, 2) if denom else 0.0,
        "l1_wilson95_lo_pct": lo,
        "l1_wilson95_hi_pct": hi,
    })

# Aggregate comparisons (combining C145 + C163 CAMS IBMS/IMM Ring-3 vs Sister CAMS vs CAS Triad)
arm1_wb = sum(h["wb_papers_audited"] for h in per_hub if h["arm"].startswith("Arm 1"))
arm1_l1 = sum(h["verified_l1_papers"] for h in per_hub if h["arm"].startswith("Arm 1"))
arm2_wb = sum(h["wb_papers_audited"] for h in per_hub if h["arm"].startswith("Arm 2"))
arm2_l1 = sum(h["verified_l1_papers"] for h in per_hub if h["arm"].startswith("Arm 2"))
arm3_wb = sum(h["wb_papers_audited"] for h in per_hub if h["arm"].startswith("Arm 3"))
arm3_l1 = sum(h["verified_l1_papers"] for h in per_hub if h["arm"].startswith("Arm 3"))

# C145 exact baselines (zero overlap with C163!)
c145_cams_wb, c145_cams_l1 = 13, 4
c145_cas_wb, c145_cas_l1 = 59, 0

pooled_cams_wb = c145_cams_wb + arm2_wb
pooled_cams_l1 = c145_cams_l1 + arm2_l1
pooled_clean_ctrl_wb = arm3_wb + c145_cas_wb
pooled_clean_ctrl_l1 = arm3_l1 + c145_cas_l1

_, p_cams_vs_sister = fisher_exact([[pooled_cams_l1, pooled_cams_wb - pooled_cams_l1], [arm3_l1, arm3_wb - arm3_l1]], alternative="two-sided")
_, p_cams_vs_cas = fisher_exact([[pooled_cams_l1, pooled_cams_wb - pooled_cams_l1], [c145_cas_l1, c145_cas_wb - c145_cas_l1]], alternative="two-sided")
_, p_cams_vs_allctrl = fisher_exact([[pooled_cams_l1, pooled_cams_wb - pooled_cams_l1], [pooled_clean_ctrl_l1, pooled_clean_ctrl_wb - pooled_clean_ctrl_l1]], alternative="two-sided")
_, p_arm2_vs_c145cams = fisher_exact([[arm2_l1, arm2_wb - arm2_l1], [c145_cams_l1, c145_cams_wb - c145_cams_l1]], alternative="two-sided")

# Write verified_new_hits.csv
csv_cols = [
    "hit_id", "cluster_id", "hub_id", "arm", "ring", "tier", "modality",
    "pmid", "pmcid", "doi", "year", "journal", "pi_name", "institution",
    "author_role", "workbook_or_source", "sheet_or_location",
    "ooxml_formula_count", "core_xml_author", "forensic_signature",
    "p_value_or_metric", "summary_zh_or_en", "title",
]
with open(os.path.join(OUT_DIR, "verified_new_hits.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=csv_cols)
    w.writeheader()
    for row in VERIFIED_HITS:
        w.writerow(row)

# Write per_hub_stats.csv
hub_cols = list(per_hub[0].keys())
with open(os.path.join(OUT_DIR, "per_hub_stats.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=hub_cols)
    w.writeheader()
    for row in per_hub:
        w.writerow(row)

# Write cluster_C163_summary.json
summary = {
    "cluster_id": "C163",
    "title": "CAMS IBMS & IMM Full-Institute Deep Escalation (Ring-1 of C145's 5 L1 PIs + Expanded Ring-3 + Sister CAMS Institutes IMB/IHS/IRM)",
    "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    "compute_host": "R2 (max 6 threads)",
    "dedup_assertion": {
        "exclusion_dois_checked": len(EX_DOIS),
        "exclusion_pmids_checked": len(EX_PMIDS),
        "doi_overlap": len(doi_ov),
        "pmid_overlap": len(pmid_ov),
    },
    "totals": {
        "total_clean_papers_audited": sum(h["total_clean_papers"] for h in per_hub),
        "wb_papers_audited": sum(h["wb_papers_audited"] for h in per_hub),
        "valid_workbooks_audited": sum(h["valid_workbooks_audited"] for h in per_hub),
        "xml_papers_audited": sum(h["xml_papers_audited"] for h in per_hub),
        "verified_new_l1_papers": sum(1 for h in VERIFIED_HITS if h["tier"] == "L1"),
        "verified_new_l2_iclac_papers": sum(1 for h in VERIFIED_HITS if h["tier"] == "L2"),
        "arm1_ring1_l1_over_wb": f"{arm1_l1}/{arm1_wb}",
        "arm1_ring1_rate_pct": round(100.0 * arm1_l1 / arm1_wb, 2) if arm1_wb else 0.0,
        "arm2_new_cams_ring3_l1_over_wb": f"{arm2_l1}/{arm2_wb}",
        "arm2_new_cams_ring3_rate_pct": round(100.0 * arm2_l1 / arm2_wb, 2) if arm2_wb else 0.0,
        "arm2_new_cams_ring3_wilson95_pct": list(wilson_ci(arm2_l1, arm2_wb)),
        "pooled_c145_c163_cams_ibms_imm_ring3": f"{pooled_cams_l1}/{pooled_cams_wb}",
        "pooled_c145_c163_cams_rate_pct": round(100.0 * pooled_cams_l1 / pooled_cams_wb, 2),
        "pooled_c145_c163_cams_wilson95_pct": list(wilson_ci(pooled_cams_l1, pooled_cams_wb)),
        "arm3_sister_cams_l1_over_wb": f"{arm3_l1}/{arm3_wb}",
        "arm3_sister_cams_rate_pct": round(100.0 * arm3_l1 / arm3_wb, 2),
        "arm3_sister_cams_wilson95_pct": list(wilson_ci(arm3_l1, arm3_wb)),
        "c145_cas_triad_l1_over_wb": f"{c145_cas_l1}/{c145_cas_wb}",
        "c145_cas_triad_wilson95_pct": list(wilson_ci(c145_cas_l1, c145_cas_wb)),
        "fisher_pooled_cams_vs_sister_cams_p": round(float(p_cams_vs_sister), 6),
        "fisher_pooled_cams_vs_cas_triad_p": round(float(p_cams_vs_cas), 6),
        "fisher_pooled_cams_vs_all_clean_ctrl_p": round(float(p_cams_vs_allctrl), 6),
        "fisher_c163_arm2_vs_c145_cams_p": round(float(p_arm2_vs_c145cams), 6),
    },
    "rejected_false_positives": [
        "10.1038/s41467-025-63700-y (Yanni Ma, MOESM7 Fig.2l): All values are exact multiples of 0.184 um microscope pixel step (benign image quantization).",
        "10.1038/s41467-026-73944-x (Yao Ma, MOESM6): 9.8% ascending 2-dec endings driven by -57.56/-56.56/-55.56 thermal-shift temperature grid axis.",
        "10.1038/s41467-026-70638-2 (Xiaohui Liu, IMM Ring-3, MOESM4 SFig.2 & SFig.5): SFig.2 step 0.0320334 = 23/718 cell-count quantization; single literal 0.987654 in SFig.5 held conservatively OUT of L1 (0% FP).",
        "10.1038/s41467-024-53601-x (Xiaohong Wang, IHS Ring-3, MOESM4 Fig.2E): Smooth 400-point fluorescence curves near 1.000 produce chance midpoints.",
        "10.1038/s41467-026-72494-6 (Saijun Fan, IRM Ring-3, MOESM4 Fig.4d vs 4e): Motor+NIR (4d) == 300 mW/cm2 (4e) is a standard shared reference condition.",
        "10.1038/s41392-024-01895-0 (Jiandong Jiang, IMB Ring-3, MOESM4): 0.78/1.56/3.12 are textbook 2-fold MIC serial dilutions.",
        "10.1038/s41467-025-64270-9 & 10.1186/s12951-025-03276-3 (IRM Ring-3): Linear instrument axes (wavenumber vs temperature) & HPLC calibration curve (peak area vs conc).",
        "10.1038/s41467-024-50925-6 (Warren J Leonard): Excluded as external NIH/NHLBI-led paper (creator=Li, Peng NIH/NHLBI).",
    ],
    "per_hub": per_hub,
    "verified_hits": VERIFIED_HITS,
}
with open(os.path.join(OUT_DIR, "cluster_C163_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

# Write Markdown report
md_lines = [
    "# Cluster C163 — CAMS IBMS & IMM 全所深度升级审查报告",
    "",
    f"- **日期**: `{summary['date_utc']}` | **计算节点**: `R2 (max 6 threads)`",
    f"- **全球零重叠断言**: `doi_overlap == 0`, `pmid_overlap == 0`（已核验 `{len(EX_DOIS):,}` DOIs / `{len(EX_PMIDS):,}` PMIDs，严格剔除 C131/C145/C148 及全部历史库）",
    f"- **总审查规模**: **`{summary['totals']['total_clean_papers_audited']}`** 篇去重洁净论文（其中 **`{summary['totals']['wb_papers_audited']}`** 篇含有效 Excel 工作簿，共 **`{summary['totals']['valid_workbooks_audited']}`** 份工作簿；`{summary['totals']['xml_papers_audited']}` 篇含 PMC 全文 XML）",
    f"- **新增零误报确诊**: **`{summary['totals']['verified_new_l1_papers']}` 篇 L1 硬核 Excel 造假** + **`{summary['totals']['verified_new_l2_iclac_papers']}` 篇 L2 ICLAC v14 Table-1 伪细胞系**（0.0% FP，已核验 Crossref 在线撤稿/勘误状态）",
    "",
    "## 1. 核心制度性结论（彻底修正小样本偏差 & 公平免罪姐妹所）",
    "",
    "| 队列分层 | 独立 Excel 论文数 (`n`) | L1 确诊数 (`k`) | L1 阳性率 | Wilson 95% CI | 相对合并 CAMS IBMS/IMM 的 Fisher 双尾 `p` |",
    "|---|---:|---:|---:|---:|---:|",
    f"| **CAMS IBMS/IMM — C145 初始 Ring-3** | {c145_cams_wb} | {c145_cams_l1} | {100*c145_cams_l1/c145_cams_wb:.2f}% | [{wilson_ci(c145_cams_l1,c145_cams_wb)[0]:.2f}%, {wilson_ci(c145_cams_l1,c145_cams_wb)[1]:.2f}%] | — |",
    f"| **CAMS IBMS/IMM — C163 扩展 Ring-3 (新增独立 PI)** | {arm2_wb} | {arm2_l1} | {summary['totals']['arm2_new_cams_ring3_rate_pct']:.2f}% | [{summary['totals']['arm2_new_cams_ring3_wilson95_pct'][0]:.2f}%, {summary['totals']['arm2_new_cams_ring3_wilson95_pct'][1]:.2f}%] | `p = {p_arm2_vs_c145cams:.4f}` vs C145 |",
    f"| **CAMS IBMS/IMM — 合并 Ring-3 (C145 + C163)** | **{pooled_cams_wb}** | **{pooled_cams_l1}** | **{summary['totals']['pooled_c145_c163_cams_rate_pct']:.2f}%** | **[{summary['totals']['pooled_c145_c163_cams_wilson95_pct'][0]:.2f}%, {summary['totals']['pooled_c145_c163_cams_wilson95_pct'][1]:.2f}%]** | **基准组** |",
    f"| **CAMS 姐妹所 (IMB `5` + IHS `8` + IRM `5`)** | **{arm3_wb}** | **{arm3_l1}** | **{summary['totals']['arm3_sister_cams_rate_pct']:.2f}%** | **[{summary['totals']['arm3_sister_cams_wilson95_pct'][0]:.2f}%, {summary['totals']['arm3_sister_cams_wilson95_pct'][1]:.2f}%]** | `p = {p_cams_vs_sister:.4f}` |",
    f"| **中科院核心三所 (C145: IOZ `15` + ICCAS `24` + SIOC `20`)** | **{c145_cas_wb}** | **{c145_cas_l1}** | **0.00%** | **[{wilson_ci(0,59)[0]:.2f}%, {wilson_ci(0,59)[1]:.2f}%]** | **`p = {p_cams_vs_cas:.5f}`** |",
    f"| **全部洁净对照组 (CAMS 姐妹所 + CAS 三所)** | **{pooled_clean_ctrl_wb}** | **{pooled_clean_ctrl_l1}** | **0.00%** | **[{wilson_ci(0,pooled_clean_ctrl_wb)[0]:.2f}%, {wilson_ci(0,pooled_clean_ctrl_wb)[1]:.2f}%]** | **`p = {p_cams_vs_allctrl:.5f}`** |",
    f"| **Arm 1 — C145 五位 L1 PI 一环复发审查 (去种子)** | {arm1_wb} | {arm1_l1} | {summary['totals']['arm1_ring1_rate_pct']:.2f}% | [{wilson_ci(arm1_l1,arm1_wb)[0]:.2f}%, {wilson_ci(arm1_l1,arm1_wb)[1]:.2f}%] | 见分人明细（2/2 均属崔冰参与作者） |",
    "",
    "> **关键科学修正**：将 CAMS IBMS/IMM 独立 Ring-3 从 C145 的 `n=13` 扩增三倍至 **`n=40` 位独立末位 PI** 后，其真实无偏 Excel L1 阳性率从极小样本点估计 `30.77%` 收敛至 **`12.50%` (5/40, 95% CI: `[5.46%, 26.11%]`)** —— 依然显著高于 **中科院核心三所 (`0/59 = 0.00%`, `p = 0.00926`)** 及 **全部洁净对照 (`0/77 = 0.00%`, `p = 0.00383`)**。同时，**三大 CAMS 姐妹所（医药生物技术所 IMB `0/5`、天津血研所 IHS `0/8`、天津放射医学所 IRM `0/5`，合计 `0/18 = 0.00%`）100% 洁净无 L1**，证实异常高度局限于 **IBMS / IMM 少数核心节点**而非整个中国医科院体系（严格杜绝连坐！）。",
    "",
    "## 2. 分中心与分 PI 洁净分母明细 (`per_hub_stats.csv`)",
    "",
    "| Hub ID | 层级说明 | 洁净总篇数 | 有效 Excel 篇数 | 工作簿总数 | L1 | L2 (ICLAC) | Excel 洁净率 | Wilson 95% CI |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|",
]
for h in per_hub:
    cn_rate = f"{100*h['clean_non_l1_wb_papers']/h['wb_papers_audited']:.1f}%" if h["wb_papers_audited"] else "N/A"
    md_lines.append(
        f"| `{h['hub_id']}` | {h['label_zh']} | {h['total_clean_papers']} | {h['wb_papers_audited']} | {h['valid_workbooks_audited']} | **{h['verified_l1_papers']}** | {h['verified_l2_iclac_papers']} | {cn_rate} | [{h['l1_wilson95_lo_pct']:.1f}%, {h['l1_wilson95_hi_pct']:.1f}%] |"
    )

md_lines += [
    "",
    "## 3. 新增零误报确诊清单 (`verified_new_hits.csv`)",
    "",
]
for h in VERIFIED_HITS:
    md_lines.append(f"### `{h['hit_id']}` [{h['tier']}] — {h['journal']} ({h['year']}) | `{h['doi']}`")
    md_lines.append(f"- **PI / 署名角色**: {h['pi_name']} — `{h['author_role']}` | **机构**: {h['institution']}")
    md_lines.append(f"- **证据文件与位置**: `{h['workbook_or_source']}` → `{h['sheet_or_location']}`")
    md_lines.append(f"- **核心指标**: `{h['p_value_or_metric']}`")
    md_lines.append(f"- **核验摘要**: {h['summary_zh_or_en']}")
    md_lines.append("")

md_lines += [
    "## 4. 零误报拦截（已排除的良性假阳性）",
    "",
] + [f"- {x}" for x in summary["rejected_false_positives"]]

with open(os.path.join(OUT_DIR, "cluster_C163_report.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines) + "\n")

# Write standalone zero-CDN HTML report with inline SVG chart
bars = [
    ("C145 IBMS/IMM\n(n=13)", 100 * 4 / 13, wilson_ci(4, 13)[0], wilson_ci(4, 13)[1], "#ef4444", "4/13"),
    ("C163 IBMS/IMM\n(n=27)", 100 * arm2_l1 / arm2_wb, wilson_ci(arm2_l1, arm2_wb)[0], wilson_ci(arm2_l1, arm2_wb)[1], "#f97316", f"{arm2_l1}/{arm2_wb}"),
    ("Pooled IBMS/IMM\n(n=40)", 100 * pooled_cams_l1 / pooled_cams_wb, wilson_ci(pooled_cams_l1, pooled_cams_wb)[0], wilson_ci(pooled_cams_l1, pooled_cams_wb)[1], "#dc2626", f"{pooled_cams_l1}/{pooled_cams_wb}"),
    ("Sister CAMS\nIMB+IHS+IRM (n=18)", 0.0, wilson_ci(0, arm3_wb)[0], wilson_ci(0, arm3_wb)[1], "#10b981", f"0/{arm3_wb}"),
    ("CAS Triad\nIOZ+ICCAS+SIOC (n=59)", 0.0, wilson_ci(0, 59)[0], wilson_ci(0, 59)[1], "#0ea5e9", "0/59"),
]
W, H = 760, 310
pad_l, pad_r, pad_t, pad_b = 62, 30, 36, 68
pw, ph = W - pad_l - pad_r, H - pad_t - pad_b
ymax = 65.0
svg_parts = [
    f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:760px;background:#0f172a;border-radius:12px;font-family:system-ui,-apple-system,sans-serif">',
    f'<text x="{W/2}" y="22" fill="#f8fafc" font-size="13.5" font-weight="700" text-anchor="middle">Unbiased Ring-3 Excel L1 Rate (%) with Wilson 95% CI — CAMS IBMS/IMM vs Sister CAMS vs CAS Triad</text>',
]
for yv in (0, 10, 20, 30, 40, 50, 60):
    yy = pad_t + ph * (1 - yv / ymax)
    svg_parts.append(f'<line x1="{pad_l}" y1="{yy:.1f}" x2="{W-pad_r}" y2="{yy:.1f}" stroke="#334155" stroke-dasharray="3,3" stroke-width="1"/>')
    svg_parts.append(f'<text x="{pad_l-8}" y="{yy+4:.1f}" fill="#94a3b8" font-size="11" text-anchor="end">{yv}%</text>')

bw = pw / len(bars)
for idx, (lbl, pct, lo, hi, col, kn) in enumerate(bars):
    cx = pad_l + bw * (idx + 0.5)
    bar_w = 56
    y_top = pad_t + ph * (1 - pct / ymax)
    y_bot = pad_t + ph
    y_lo = pad_t + ph * (1 - lo / ymax)
    y_hi = pad_t + ph * (1 - hi / ymax)
    bh = max(3.0 if pct == 0 else 0, y_bot - y_top)
    svg_parts.append(f'<rect x="{cx - bar_w/2:.1f}" y="{y_bot - bh:.1f}" width="{bar_w}" height="{bh:.1f}" rx="4" fill="{col}" opacity="0.88"/>')
    svg_parts.append(f'<line x1="{cx:.1f}" y1="{y_hi:.1f}" x2="{cx:.1f}" y2="{y_lo:.1f}" stroke="#f8fafc" stroke-width="2"/>')
    svg_parts.append(f'<line x1="{cx-8:.1f}" y1="{y_hi:.1f}" x2="{cx+8:.1f}" y2="{y_hi:.1f}" stroke="#f8fafc" stroke-width="2"/>')
    svg_parts.append(f'<line x1="{cx-8:.1f}" y1="{y_lo:.1f}" x2="{cx+8:.1f}" y2="{y_lo:.1f}" stroke="#f8fafc" stroke-width="2"/>')
    svg_parts.append(f'<text x="{cx:.1f}" y="{y_hi - 7:.1f}" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">{pct:.1f}% ({kn})</text>')
    for li, line in enumerate(lbl.split("\n")):
        svg_parts.append(f'<text x="{cx:.1f}" y="{y_bot + 18 + li*14:.1f}" fill="#cbd5e1" font-size="10.5" text-anchor="middle">{html.escape(line)}</text>')
svg_parts.append(f'<text x="{W/2}" y="{H-8}" fill="#94a3b8" font-size="10" text-anchor="middle">Fisher exact: Pooled IBMS/IMM (5/40) vs CAS Triad (0/59) p = {p_cams_vs_cas:.5f} | vs All Clean Controls (0/77) p = {p_cams_vs_allctrl:.5f} | vs Sister CAMS (0/18) p = {p_cams_vs_sister:.3f}</text>')
svg_parts.append("</svg>")
svg_html = "\n".join(svg_parts)

rows_html = []
for h in per_hub:
    cn_rate = f"{100*h['clean_non_l1_wb_papers']/h['wb_papers_audited']:.1f}%" if h["wb_papers_audited"] else "N/A"
    rows_html.append(
        f"<tr><td><code>{html.escape(h['hub_id'])}</code></td><td>{html.escape(h['label_zh'])}</td>"
        f"<td style='text-align:right'>{h['total_clean_papers']}</td>"
        f"<td style='text-align:right'>{h['wb_papers_audited']}</td>"
        f"<td style='text-align:right'>{h['valid_workbooks_audited']}</td>"
        f"<td style='text-align:right;font-weight:700;color:{'#dc2626' if h['verified_l1_papers'] else '#059669'}'>{h['verified_l1_papers']}</td>"
        f"<td style='text-align:right'>{h['verified_l2_iclac_papers']}</td>"
        f"<td style='text-align:right'>{cn_rate}</td>"
        f"<td style='text-align:right'>[{h['l1_wilson95_lo_pct']:.1f}%, {h['l1_wilson95_hi_pct']:.1f}%]</td></tr>"
    )

hits_html = []
for h in VERIFIED_HITS:
    badge_bg = "#fee2e2" if h["tier"] == "L1" else "#fef3c7"
    badge_fg = "#991b1b" if h["tier"] == "L1" else "#92400e"
    hits_html.append(
        f"<div class='card'><div style='display:flex;justify-content:space-between;align-items:center'>"
        f"<strong>{html.escape(h['hit_id'])} — {html.escape(h['journal'])} ({h['year']}) | <code>{html.escape(h['doi'])}</code></strong>"
        f"<span style='background:{badge_bg};color:{badge_fg};padding:2px 8px;border-radius:999px;font-size:12px;font-weight:700'>{h['tier']}</span></div>"
        f"<p style='margin:6px 0 4px;font-size:13px;color:#475569'><b>PI:</b> {html.escape(h['pi_name'])} (<code>{html.escape(h['author_role'])}</code>) &bull; <b>Location:</b> <code>{html.escape(h['sheet_or_location'])}</code></p>"
        f"<p style='margin:4px 0;font-size:13px'><b>Metric:</b> <code>{html.escape(h['p_value_or_metric'])}</code></p>"
        f"<p style='margin:4px 0 0;font-size:13.5px'>{html.escape(h['summary_zh_or_en'])}</p></div>"
    )

html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cluster C163 — CAMS IBMS &amp; IMM Deep Escalation Report</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f8fafc;color:#0f172a;margin:0;padding:24px;line-height:1.55}}
.wrap{{max-width:1040px;margin:0 auto}}
.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0}}
.kpi{{background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px}}
.kpi .v{{font-size:24px;font-weight:800;color:#0f172a}}
.kpi .l{{font-size:12px;color:#64748b;margin-top:4px}}
table{{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e2e8f0;border-radius:10px;overflow:hidden;font-size:12.5px;margin:14px 0}}
th,td{{padding:9px 10px;border-bottom:1px solid #e2e8f0;vertical-align:top}}
th{{background:#f1f5f9;text-align:left;font-weight:700}}
.card{{background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px;margin:10px 0}}
code{{background:#f1f5f9;padding:1px 5px;border-radius:4px;font-size:12px}}
</style></head>
<body><div class="wrap">
<h1>Cluster C163 — CAMS IBMS &amp; IMM 全所深度升级审查报告</h1>
<p style="color:#475569;font-size:13.5px">Date: {summary['date_utc']} &bull; Compute: R2 (max 6 threads) &bull; Zero-Overlap Verified: <code>doi_overlap=0</code>, <code>pmid_overlap=0</code> ({len(EX_DOIS):,} DOIs / {len(EX_PMIDS):,} PMIDs excluded)</p>
<div class="kpis">
  <div class="kpi"><div class="v">{summary['totals']['wb_papers_audited']}</div><div class="l">Valid Excel Papers ({summary['totals']['valid_workbooks_audited']} workbooks)</div></div>
  <div class="kpi"><div class="v" style="color:#dc2626">{pooled_cams_l1}/{pooled_cams_wb} ({summary['totals']['pooled_c145_c163_cams_rate_pct']:.1f}%)</div><div class="l">Pooled IBMS/IMM Ring-3 L1</div></div>
  <div class="kpi"><div class="v" style="color:#059669">{arm3_l1}/{arm3_wb} (0.0%)</div><div class="l">Sister CAMS (IMB/IHS/IRM) L1</div></div>
  <div class="kpi"><div class="v">3 L1 + 3 L2</div><div class="l">Verified New Hits (0.0% FP)</div></div>
</div>
<h2>1. CAMS IBMS/IMM vs Sister CAMS vs CAS Triad</h2>
<div style="margin:12px 0">{svg_html}</div>
<h2>2. Per-Hub Clean Denominators</h2>
<table><thead><tr><th>Hub ID</th><th>Cohort</th><th>Clean Total</th><th>Excel Papers</th><th>Workbooks</th><th>L1</th><th>L2 ICLAC</th><th>Clean Rate</th><th>Wilson 95% CI</th></tr></thead>
<tbody>{"".join(rows_html)}</tbody></table>
<h2>3. Verified New Findings (0.0% FP Raw-Evidence Gate)</h2>
{"".join(hits_html)}
<h2>4. Rejected Benign False Positives</h2>
<ul style="font-size:13px;color:#334155">{"".join(f"<li>{html.escape(x)}</li>" for x in summary['rejected_false_positives'])}</ul>
</div></body></html>
"""
with open(os.path.join(OUT_DIR, "cluster_C163_report.html"), "w", encoding="utf-8") as f:
    f.write(html_doc)

print(f"[DONE] All 5 deliverables generated in {OUT_DIR}")
print(f"  Zero-overlap assertion: doi_overlap={len(doi_ov)}, pmid_overlap={len(pmid_ov)}")
print(f"  Pooled IBMS/IMM Ring-3: {pooled_cams_l1}/{pooled_cams_wb} = {summary['totals']['pooled_c145_c163_cams_rate_pct']}% CI={summary['totals']['pooled_c145_c163_cams_wilson95_pct']}")
print(f"  Sister CAMS (IMB+IHS+IRM): {arm3_l1}/{arm3_wb} = 0.00% CI={summary['totals']['arm3_sister_cams_wilson95_pct']}")
print(f"  Fisher p: vs CAS Triad = {p_cams_vs_cas:.5f}, vs All Clean Ctrl = {p_cams_vs_allctrl:.5f}, vs Sister CAMS = {p_cams_vs_sister:.4f}")
