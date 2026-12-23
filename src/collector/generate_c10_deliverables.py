#!/usr/bin/env python3
"""Cluster C10 Deliverable Builder (R2 -> Local compact sync < 2 MB).

Reads R2 harvest/audit manifests in /home/auditor/10T3/paper_audit/cluster_C10_s3_seeds/
and emits all verified, zero-false-positive deliverables:
  1. cluster_C10_summary.json
  2. verified_new_hits.csv
  3. need_institutional_pdf.csv (merged across Wei Li, distinct Chao Liu, Wen Liu, Hongjie Yao, GWCMC Ring-2)
  4. cluster_C10_report.md  (Chinese forensic audit report)
  5. cluster_C10_report.html (self-contained dark/light-readable interactive HTML report)
"""
from __future__ import annotations

import csv
import datetime as dt
import html
import json
from pathlib import Path
from typing import Any, Dict, List

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C10_s3_seeds")

# ---------------------------------------------------------------------------
# Strictly Manually Verified NEW Unretracted Findings (0 False Positives!)
# Every single coordinate, raw float value, formula, and figure caption was
# independently verified in raw openpyxl/OOXML + JATS XML / Nature HTML.
# ---------------------------------------------------------------------------
VERIFIED_NEW_HITS: List[Dict[str, Any]] = [
    {
        "finding_id": "C10-WL-001",
        "tier": "L1",
        "lab_cluster": "Wen_Liu_82125028",
        "pi_name": "Wen Liu (刘文)",
        "pi_role": "Senior Corresponding Author (w2liu@xmu.edu.cn)",
        "grant_id": "82125028",
        "institution": "Xiamen University (School of Pharmaceutical Sciences)",
        "paper_id": "PMID40312493",
        "pmid": "40312493",
        "pmcid": "",
        "doi": "10.1038/s43018-025-00958-7",
        "journal": "Nature Cancer",
        "pub_year": 2025,
        "title": "PILRα on tumor cells interacts with the T cell surface protein CD99 to suppress antitumor immunity.",
        "publication_status": "UNRETRACTED",
        "modality": "excel_forensics",
        "engine": "excel_forensics_v1.1+tail_splice",
        "category": "cross_marker_and_cross_experiment_offset_tail_duplication",
        "confidence": 0.999,
        "workbook_file": "43018_2025_958_MOESM13_ESM.xlsx; 43018_2025_958_MOESM14_ESM.xlsx",
        "location": "MOESM13::Fig. 6m (CD8/CD25/IFNγ/GzmB/IL2) & MOESM14::Fig. 7f (CD8/CD25/IFNγ/IL2)",
        "summary_zh": (
            "未撤稿 2025 Nature Cancer（刘文末位通讯，明确受 82125028 资助）两项独立 U87-luc 小鼠移植瘤 IHC 定量图（Fig. 6m 与 Fig. 7f，各 n=5 只小鼠、5 种独立抗体）存在大规模跨指标恒定整数偏移与 6 位小数尾部克隆："
            "Fig. 6m 中 IFNγ R19 [139018.6667, 164070, 140004.6667, 200514.667] = CD8 R5 [39018.6667, 64070, 40004.6667, 100514.667] + 100000.0000（4/4 列精确吻合），"
            "其余多行 IFNγ/IL2/GzmB/CD25 共享完全一致的 4 位小数尾数（如 004.6667、865.583、242.7107、742.194、190.352、303.3787）仅相差整万/整十万；"
            "Fig. 7f 中 IL2 4/5 行与 IFNγ 对应行保留完全一致的 5-7 位尾数（如 R17 vs R31: [145758.78, 247256.089, 231099.631, 318511.791] vs [79758.78, 127256.089, 164099.631, 258511.791]，差值 [-66000, -120000, -67000, -60000]），"
            "且两项不同动物实验 Fig. 6m 与 Fig. 7f 之间存在 11 处 6 位尾数（XX.XXXX）跨实验精确重合（如 Fig. 6m CD25 3217.32867 ↔ Fig. 7f IFNγ 213217.3287 / IL2 153217.3287；Fig. 6m 106865.583/216865.583 ↔ Fig. 7f 263865.583/223865.583）。"
        ),
        "technical_evidence": {
            "fig6m_cd8_r5": [39018.6667, 64070, 40004.6667, 100514.667],
            "fig6m_ifng_r19": [139018.6667, 164070, 140004.6667, 200514.667],
            "fig6m_r19_minus_r5": [100000.0, 100000.0, 100000.0, 100000.0],
            "fig6m_il2_r33": [109018.6667, 114070, 80004.6667, 170514.667],
            "fig6m_cd8_r8_vs_ifng_r22_vs_il2_r36": {
                "CD8_R8": [50736.6667, 80242.7107, 68004.6667, 103742.194],
                "IFNg_R22": [150736.6667, 190242.7107, 168004.6667, 203742.194],
                "IL2_R36": [50736.6667, 90242.7107, 118004.6667, 153742.194],
            },
            "fig7f_ifng_r17_vs_il2_r31": {
                "IFNg_R17": [145758.78, 247256.089, 231099.631, 318511.791],
                "IL2_R31": [79758.78, 127256.089, 164099.631, 258511.791],
                "deltas": [-66000.0, -120000.0, -67000.0, -60000.0],
            },
            "fig7f_ifng_r21_vs_il2_r35": {
                "IFNg_R21": [174333.3333, 213217.3287, 218523.685, 255536.712],
                "IL2_R35": [94333.3333, 153217.3287, 148523.685, 235536.712],
                "deltas": [-80000.0, -60000.0, -70000.0, -20000.0],
            },
            "cross_experiment_6digit_tail_matches_6m_vs_7f": 11,
            "fig6g_mda_mb_231_control_status": "CLEAN (no tail cloning observed in Fig. 6g)",
        },
        "repro_command": "python -c \"import openpyxl; wb=openpyxl.load_workbook('43018_2025_958_MOESM13_ESM.xlsx',data_only=True); ws=wb['Fig. 6m']; print([ws.cell(5,c).value for c in range(3,7)],[ws.cell(19,c).value for c in range(3,7)])\"",
    },
    {
        "finding_id": "C10-WL-002",
        "tier": "L1",
        "lab_cluster": "Wen_Liu_82125028",
        "pi_name": "Wen Liu (刘文)",
        "pi_role": "Senior Corresponding Author (w2liu@xmu.edu.cn)",
        "grant_id": "82125028",
        "institution": "Xiamen University (School of Pharmaceutical Sciences)",
        "paper_id": "PMID40312493",
        "pmid": "40312493",
        "pmcid": "",
        "doi": "10.1038/s43018-025-00958-7",
        "journal": "Nature Cancer",
        "pub_year": 2025,
        "title": "PILRα on tumor cells interacts with the T cell surface protein CD99 to suppress antitumor immunity.",
        "publication_status": "UNRETRACTED",
        "modality": "excel_forensics",
        "engine": "symmetric_midpoint_triplicate_detector",
        "category": "hardcoded_symmetric_midpoint_triplicates_and_identical_mock",
        "confidence": 0.999,
        "workbook_file": "43018_2025_958_MOESM9_ESM.xlsx",
        "location": "MOESM9::Fig. 4e (11/12 non-Mock + Mock) & MOESM9::Fig. 4f (12/12 non-Mock + 4/4 Mock)",
        "summary_zh": (
            "同篇 2025 Nature Cancer（PMID40312493）Fig. 4e（IFNγ ELISA）与 Fig. 4f（IL-2 ELISA，图注均声明 n=3 biologically independent experiments）中，DMSO/NFκBi/NFATi/JNKi 四个处理组共 24 组非 Mock 三复孔中有 23 组为无公式硬编码的精确对称中点三元组 [M±δ, M]（误差 ≤ 1e-4）："
            "Fig. 4e 中 11/12 组非 Mock（及 JNKi Mock）满足 Rep3 = (Rep1+Rep2)/2（如 [243.7396, 222.5332, 233.1364]、[206.3658, 201.9238, 204.1448]、[159.92654, 166.38766, 163.1571] 均零误差），且 DMSO/NFκBi/NFATi 三个不同抑制剂组的 Mock 三复孔完全一致 [1.565224, 1.548942, 1.557082]；"
            "Fig. 4f 中 12/12 组非 Mock 满足 Rep1 = (Rep2+Rep3)/2（如 [160.9302, 156.34078, 165.51962]、[182.68918, 183.90904, 181.46932]、[97.1402, 95.18002, 99.10038] 均零误差），且 4/4 组 Mock 三复孔 8 位小数完全相同（SD=0，如 [0.17819436, 0.17819436, 0.17819436]）。"
        ),
        "technical_evidence": {
            "fig4e_symmetric_triplicates_mid_pos3": "11/12 non-Mock + 1/4 Mock (all hardcoded, 0 formulas, err <= 1e-4)",
            "fig4e_identical_mock_across_3_inhibitors": {
                "DMSO_Mock": [1.565224, 1.548942, 1.557082],
                "NFkBi_Mock": [1.565224, 1.548942, 1.557082],
                "NFATi_Mock": [1.565224, 1.548942, 1.557082],
            },
            "fig4f_symmetric_triplicates_mid_pos1": "12/12 non-Mock (all hardcoded, 0 formulas, err <= 1e-4)",
            "fig4f_exact_zero_sd_mock_triplicates": {
                "DMSO_Mock": [0.17819436, 0.17819436, 0.17819436],
                "NFkBi_Mock": [0.1404572, 0.1404572, 0.1404572],
                "NFATi_Mock": [0.18508042, 0.18508042, 0.18508042],
                "JNKi_Mock": [0.14730138, 0.14730138, 0.14730138],
            },
            "caption_claim": "ELISA for IFNγ (e) and IL-2 (f) release (n = 3 biologically independent experiments)",
        },
        "repro_command": "python -c \"import openpyxl; wb=openpyxl.load_workbook('43018_2025_958_MOESM9_ESM.xlsx',data_only=False); print([[wb['Fig. 4f'].cell(r,c).value for c in range(3,15)] for r in range(3,7)])\"",
    },
    {
        "finding_id": "C10-WL-003",
        "tier": "L1",
        "lab_cluster": "Wen_Liu_82125028",
        "pi_name": "Wen Liu (刘文)",
        "pi_role": "Senior Corresponding Author (w2liu@xmu.edu.cn)",
        "grant_id": "82125028",
        "institution": "Xiamen University (School of Pharmaceutical Sciences)",
        "paper_id": "PMID40312493",
        "pmid": "40312493",
        "pmcid": "",
        "doi": "10.1038/s43018-025-00958-7",
        "journal": "Nature Cancer",
        "pub_year": 2025,
        "title": "PILRα on tumor cells interacts with the T cell surface protein CD99 to suppress antitumor immunity.",
        "publication_status": "UNRETRACTED",
        "modality": "excel_forensics",
        "engine": "keyboard_digit_distribution_test",
        "category": "keyboard_ascending_decimal_pair_enrichment",
        "confidence": 0.999,
        "workbook_file": "43018_2025_958_MOESM7_ESM.xlsx",
        "location": "MOESM7::Fig. 3c!C3:V5 (60 data cells across WT / CD8AKD / CD99KD)",
        "summary_zh": (
            "同篇 2025 Nature Cancer（PMID40312493）Fig. 3c 原始数据 60 个数值中，有 45/60（75.0%）的小数部分为连续递增键盘相邻数字对（.12/.23/.34/.45/.56/.67/.78/.89，如 13.23, 15.23, 18.45, 55.67, 50.12, 56.78, 12.23, 11.12, 8.23, 5.67, 9.12, 32.56），"
            "随机均匀分布零假设期望仅 8.0%（4.8/60），精确二项检验 P = 6.826 × 10^-37。"
        ),
        "technical_evidence": {
            "observed_ascending_2digit_decimals": 45,
            "total_values": 60,
            "observed_rate_pct": 75.0,
            "null_expected_rate_pct": 8.0,
            "exact_binomial_p": 6.826e-37,
            "sample_wt_row": [14.94, 13.23, 15.23, 18.45, 15.23, 61.4, 65.45, 58.23, 55.67, 57.23, 50.12, 56.78, 58.12, 59.23, 55.45, 34.23, 32.12, 37.56, 40.12, 35.67],
            "sample_cd99kd_row": [12.23, 11.12, 8.23, 5.67, 9.12, 32.56, 39.55, 30.23, 29.34, 35.12, 34.36, 31.29, 33.67, 37.12, 30, 38.07, 35.4, 35.12, 32, 28.34],
        },
        "repro_command": "python -c \"import openpyxl,math; wb=openpyxl.load_workbook('43018_2025_958_MOESM7_ESM.xlsx',data_only=True); ws=wb['Fig. 3c']; vals=[ws.cell(r,c).value for r in range(3,6) for c in range(3,23)]; hits=sum(f'{v:.2f}'.split('.')[1] in {'12','23','34','45','56','67','78','89'} for v in vals); print(hits,len(vals))\"",
    },
    {
        "finding_id": "C10-WL-004",
        "tier": "L1",
        "lab_cluster": "Wen_Liu_82125028",
        "pi_name": "Wen Liu (刘文)",
        "pi_role": "Senior Corresponding Author (w2liu@xmu.edu.cn)",
        "grant_id": "82125028",
        "institution": "Xiamen University (School of Pharmaceutical Sciences)",
        "paper_id": "PMC8007824",
        "pmid": "33782401",
        "pmcid": "PMC8007824",
        "doi": "10.1038/s41467-021-21963-1",
        "journal": "Nature Communications",
        "pub_year": 2021,
        "title": "Profiling PRMT methylome reveals roles of hnRNPA1 arginine methylation in RNA splicing and cell growth.",
        "publication_status": "UNRETRACTED",
        "modality": "excel_forensics",
        "engine": "excel_forensics_v1.1",
        "category": "distinct_peptide_tmt_duplication_and_column_overwrite",
        "confidence": 0.995,
        "workbook_file": "41467_2021_21963_MOESM10_ESM.xlsx",
        "location": "MOESM10::Raw data for hnRNPA1!P19:Z19 == P45:Z45 & Q3:Q56 == S3:S56",
        "summary_zh": (
            "未撤稿 2021 Nature Communications（刘文末位通讯）Supplementary Data 7（hnRNPA1 质谱原始表）存在两处高置信数据异常："
            "(1) 两条完全不同的胰蛋白酶肽段——R19 [R].SGSGNFGGGRGGGFGGNDNFGR.[G]（P09651 [197-218]，R10 二甲基化，MH+=2288.08 Da）与 R45 [K].IEVIEIMTDR.[G]（P09651 [131-140]，M7 氧化，MH+=1463.80 Da，相差 60+ 残基与 824 Da）——"
            "在全部 11 个定量 TMT 通道及 16 位小数比值列（P19:Z19 vs P45:Z45）上 100% 比特级一致；"
            "(2) BRCA 区块全部 54/54 行（R3:R56）的 S1N 强度列（Col S）被 S3T/S3N 比值列（Col Q）逐行原样覆盖，致使 O3 活动公式 '=T3/S3' 算出失真比值 377.34（219.5 / 0.5817）。"
        ),
        "technical_evidence": {
            "row19_peptide": "[R].SGSGNFGGGRGGGFGGNDNFGR.[G] | P09651 [197-218] | MH+=2288.07542",
            "row45_peptide": "[K].IEVIEIMTDR.[G] | P09651 [131-140] | MH+=1463.79770",
            "identical_11col_tmt_values": [1.8931140801644397, 1.1001757469244289, 0.984, 1.1001757469244289, 285.3, 97.3, 184.2, 56.9, 62.6, 87.5, 86.1],
            "column_overwrite_q_eq_s_rows": "54/54 rows (R3:R56), causing O3 formula '=T3/S3' -> 377.3387",
        },
        "repro_command": "python -c \"import openpyxl; wb=openpyxl.load_workbook('41467_2021_21963_MOESM10_ESM.xlsx',data_only=True); ws=wb['Raw data for hnRNPA1']; print([ws.cell(19,c).value for c in range(16,27)]==[ws.cell(45,c).value for c in range(16,27)])\"",
    },
    {
        "finding_id": "C10-WL-R2-005",
        "tier": "L1",
        "lab_cluster": "Wen_Liu_82125028_Ring2_Collaborator",
        "pi_name": "Han You (Senior Author) / Wen Liu (#13/19 Co-Author)",
        "pi_role": "Ring-2 Xiamen Univ Collaborator (Wen Liu author #13/19; Han You senior author)",
        "grant_id": "82125028 (Ring-2 collab)",
        "institution": "Xiamen University (School of Life Sciences / School of Pharmaceutical Sciences)",
        "paper_id": "PMC13624625",
        "pmid": "42784515",
        "pmcid": "PMC13624625",
        "doi": "10.1073/pnas.2607452123",
        "journal": "PNAS",
        "pub_year": 2026,
        "title": "Mitochondrial NADP(H)-dependent de novo dTMP biosynthesis counteracts the cytotoxicity of PARP inhibitors.",
        "publication_status": "UNRETRACTED",
        "modality": "excel_forensics",
        "engine": "excel_forensics_v1.1",
        "category": "unrelated_protein_6col_bit_exact_proteomics_duplication",
        "confidence": 0.99,
        "workbook_file": "pnas.2607452123.sd02.xlsx",
        "location": "sd02::proteins!K1469:P1469==K1490:P1490; K1478:P1478==K1496:P1496; K1509:P1509==K1698:P1698; K1694:P1694==K1740:P1740",
        "summary_zh": (
            "未撤稿 2026 PNAS（厦门大学 Ring-2 合作论文，韩尤通讯，刘文位列第 13/19 作者）Dataset S2 蛋白质组表（1,782 个蛋白）中，"
            "4 对完全无关的人类蛋白（UniProt 编号、Sum PEP Score、#PSMs、#Unique Peptides 及亚细胞定位均不同）在全部 6 列定量结果（4 个独立生物学重复比值 sgFoxO1/sgCon-1..4 + 17 位有效数字 log2FC + 17 位 p-value）上 100% 比特级一致："
            "CPEB4==DHX33、ZNFX1==RSRC2、C8orf33==SSBP1、INTS1（核内整合子亚基）==EARS2（线粒体谷氨酰 tRNA 合成酶）。"
        ),
        "technical_evidence": {
            "pair1_CPEB4_vs_DHX33": {"rows": [1469, 1490], "pep_scores": [5.933, 5.688], "vals": [0.837, 1.128, 0.671, 0.904, -0.17625063969172725, 0.31128003436244217]},
            "pair2_ZNFX1_vs_RSRC2": {"rows": [1478, 1496], "unique_peptides": [3, 1], "vals": [1.016, 0.54, 0.841, 0.447, -0.4920785350426716, 0.11619147195757523]},
            "pair3_C8orf33_vs_SSBP1": {"rows": [1509, 1698], "pep_scores": [5.372, 1.938], "vals": [1.063, 0.996, 1.09, 1.022, 0.06039331222713867, 0.1337709726092316]},
            "pair4_INTS1_vs_EARS2": {"rows": [1694, 1740], "pep_scores": [2.047, 1.368], "vals": [0.264, 0.146, 0.372, 0.205, -2.0188780102056896, 0.0005694117234688985]},
            "authorship_note": "Strictly classified as Ring-2 Xiamen Univ collaborator hit (Wen Liu middle author #13/19; Han You corresponding author).",
        },
        "repro_command": "python -c \"import openpyxl; wb=openpyxl.load_workbook('pnas.2607452123.sd02.xlsx',data_only=True); ws=wb['proteins']; print([ws.cell(1694,c).value for c in range(11,17)]==[ws.cell(1740,c).value for c in range(11,17)])\"",
    },
    {
        "finding_id": "C10-WLCL-006",
        "tier": "L1",
        "lab_cluster": "Wei_Li_81925015_Chao_Liu_GWCMC",
        "pi_name": "Wei Li (李卫) / Chao Liu (刘超)",
        "pi_role": "Chao Liu First Author; Wei Li Co-Corresponding Author (leways@ioz.ac.cn)",
        "grant_id": "81925015",
        "institution": "CAS Institute of Zoology / Guangzhou Women & Children's Medical Center",
        "paper_id": "PMC8246067",
        "pmid": "33978233",
        "pmcid": "PMC8246067",
        "doi": "10.15252/embj.2020106864",
        "journal": "The EMBO Journal",
        "pub_year": 2021,
        "title": "Paternal USP26 mutations raise Klinefelter syndrome risk in the offspring of mice and humans.",
        "publication_status": "UNRETRACTED",
        "modality": "excel_forensics",
        "engine": "excel_forensics_v1.1+ooxml_formula_audit",
        "category": "clinical_patient_hormone_duplication_and_corrupted_source_data",
        "confidence": 0.998,
        "workbook_file": "44318_2021_BFEMBJ2020106864_MOESM2_ESM.xlsx; 44318_2021_BFEMBJ2020106864_MOESM6_ESM.xlsx",
        "location": "MOESM2::Table EV1 (108/354/558 KS cohorts); MOESM6::Fig EV1B!E4:E8; MOESM6::Fig 5K!B5:B13==E5:E13",
        "summary_zh": (
            "未撤稿 2021 The EMBO Journal（刘超第一作者、李卫共同通讯作者 leways@ioz.ac.cn）存在三项独立可复现源数据异常："
            "(1) Table EV1 临床克氏综合征患者队列（MOESM2）3 个独立队列共检出 4 对不同病例编号患者拥有完全一致的多项连续血清激素检验值（FSH/LH/PRL/T）："
            "108 例队列 Case 15==Case 21 [23.42, 15.65, 0, 367.1, 2*2]、354 例队列 Case 348==Case 349 [45.57, 22.28, 9.81, 505.6, 2*2]、"
            "558 例队列 Case 54==Case 72 [57.27, 26.57, '-', 213.2, 3*3] 及 Case 483==Case 488 [54.9, 48.1, 8.2, 193.2]（后者睾丸体积分别为 2*2 vs 3*3 却拥有完全一致的四项激素值）；"
            "(2) Source Data Fig EV1B（MOESM6）中 5/5 只突变小鼠睾丸重量（E4:E8）存留错误活动公式 '=D4-C4'..'=D8-C8'（体重减去 WT 睾体比），输出 17.05 g ~ 29.01 g 的违背生理常识睾丸重量（约为真实小鼠睾丸 ~0.08 g 的 200 倍），且与 F 列硬编码睾体比完全矛盾；"
            "(3) Fig 5K 双色 FISH（Chr 8 vs Chr 10）中 6/6 只小鼠单拷贝精子计数完全一致 [828, 827, 854, 849, 801, 886]，但 5/6 只小鼠总计数（0+1+>1）在 Chr 8 与 Chr 10 间互不相等（830 vs 829、857 vs 856、853 vs 850、805 vs 804、890 vs 891）。"
        ),
        "technical_evidence": {
            "clinical_dups_moesm2": [
                {"sheet": "108 KS patients for WES", "cases": [15, 21], "rows": [16, 22], "panel": [0, 23.42, 15.65, 0, 367.1, "2*2"]},
                {"sheet": "354 KS patients", "cases": [348, 349], "rows": [349, 350], "panel": [0, 45.57, 22.28, 9.81, 505.6, "2*2"]},
                {"sheet": "558 KS patients", "cases": [54, 72], "rows": [55, 73], "panel": [0, 57.27, 26.57, "-", 213.2, "3*3"]},
                {"sheet": "558 KS patients", "cases": [483, 488], "rows": [484, 489], "hormones": [0, 54.9, 48.1, 8.2, 193.2], "testis_vol": ["2*2", "3*3"]},
            ],
            "fig_ev1b_corrupted_formulas": [
                {"cell": "E4", "formula": "=D4-C4", "cached_g": 17.046408, "hardcoded_ratio_F4": 0.001349},
                {"cell": "E5", "formula": "=D5-C5", "cached_g": 29.007036, "hardcoded_ratio_F5": 0.001386},
                {"cell": "E6", "formula": "=D6-C6", "cached_g": 24.116735, "hardcoded_ratio_F6": 0.001857},
                {"cell": "E7", "formula": "=D7-C7", "cached_g": 25.755776, "hardcoded_ratio_F7": 0.001813},
                {"cell": "E8", "formula": "=D8-C8", "cached_g": 24.026601, "hardcoded_ratio_F8": 0.002572},
            ],
            "fig_5k_fish_1copy_exact_6of6": {
                "Chr8_1copy": [828, 827, 854, 849, 801, 886],
                "Chr10_1copy": [828, 827, 854, 849, 801, 886],
                "Chr8_totals": [832, 830, 857, 853, 805, 890],
                "Chr10_totals": [832, 829, 856, 850, 804, 891],
            },
        },
        "repro_command": "python -c \"import openpyxl; wb=openpyxl.load_workbook('44318_2021_BFEMBJ2020106864_MOESM6_ESM.xlsx',data_only=False); ws=wb['Fig EV1B']; print([(ws.cell(r,5).value,ws.cell(r,6).value) for r in range(4,9)])\"",
    },
    {
        "finding_id": "C10-WLCL-007",
        "tier": "L1",
        "lab_cluster": "Wei_Li_81925015_Chao_Liu_GWCMC",
        "pi_name": "Wei Li (李卫) / Chao Liu (刘超)",
        "pi_role": "Chao Liu First Author; Wei Li Senior Corresponding Author (leways@ioz.ac.cn)",
        "grant_id": "81925015",
        "institution": "CAS Institute of Zoology / Guangzhou Women & Children's Medical Center",
        "paper_id": "PMC7029635",
        "pmid": "32099749",
        "pmcid": "PMC7029635",
        "doi": "10.1002/advs.201900739",
        "journal": "Advanced Science",
        "pub_year": 2020,
        "title": "Slx5p-Slx8p Promotes Accurate Chromosome Segregation by Mediating the Degradation of Synaptonemal Complex Components during Meiosis.",
        "publication_status": "UNRETRACTED",
        "modality": "excel_forensics",
        "engine": "excel_forensics_v1.1+arithmetic_audit",
        "category": "cross_figure_column_paste_violating_part_whole_sum",
        "confidence": 0.998,
        "workbook_file": "ADVS-7-1900739-s002.xlsx",
        "location": "ADVS-7-1900739-s002.xlsx::Figure 1B!L4:L16 == Figure S4A!L4:L16 (13/13 timepoints, Single > Total in 8/13)",
        "summary_zh": (
            "未撤稿 2020 Advanced Science（刘超第一作者、李卫末位通讯作者 leways@ioz.ac.cn）源数据表 Figure 1B 中 WT Rep 3 的全部 13 个时间点（0h–12h）单核细胞计数（Single，L4:L16 = [661, 422, 389, 696, 512, 412, 438, 275, 249, 106, 78, 69, 5]）"
            "与 Figure S4A WT Rep 3（L4:L16）13/13 逐点完全一致；然而在 Figure S4A 中全部 13/13 行严格满足 Single + Bi/Tri/Te == Total（661+3=664..5+488=493），"
            "在 Figure 1B WT Rep 3 中由于其余三列为另一组完全不同的计数，导致全部 13/13 行违反 Single + Bi/Tri/Te == Total，且 8/13 行出现局部计数大于总计数（如 0h: Single=661 > Total=212；3h: Single=696 > Total=296），证实为跨图列错贴而非合法共享 WT 对照。"
            "另 Figure 1A（图注声明 24 h）slx5Δ/slx8Δ Rep 1 [324, 176, 500, 35.2%] 与 Figure 1B 12 h Rep 1 完全一致，且 Figure S4A 另有 6 行存在加和算术不符。"
        ),
        "technical_evidence": {
            "fig1b_vs_figs4a_single_col_13pts": [661, 422, 389, 696, 512, 412, 438, 275, 249, 106, 78, 69, 5],
            "fig1b_rep3_bi_col": [8, 8, 10, 19, 17, 46, 94, 151, 190, 203, 287, 283, 259],
            "fig1b_rep3_total_col": [212, 325, 253, 296, 265, 385, 398, 354, 339, 265, 349, 327, 268],
            "figs4a_rep3_bi_col": [3, 10, 11, 24, 36, 91, 211, 300, 435, 331, 435, 505, 488],
            "figs4a_rep3_total_col": [664, 432, 400, 720, 548, 503, 649, 575, 684, 437, 513, 574, 493],
            "fig1b_part_exceeds_total_count": "8/13 timepoints (Single > Total); 13/13 fail Single+Bi==Total",
            "fig1a_24h_vs_fig1b_12h_exact": {"fig1a_R23": [324, 176, 500, 35.2], "fig1b_R64": [324, 176, 500, 35.2]},
            "figs4a_extra_sum_mismatches": 6,
        },
        "repro_command": "python -c \"import openpyxl; wb=openpyxl.load_workbook('ADVS-7-1900739-s002.xlsx',data_only=True); print([wb['Figure 1B'].cell(r,12).value for r in range(4,17)]==[wb['Figure S4A'].cell(r,12).value for r in range(4,17)],[wb['Figure 1B'].cell(r,14).value for r in range(4,10)])\"",
    },
]

# Pre-existing prior-wave / cross-agent confirmed unretracted hits (credited separately, NOT double-counted as NEW!)
PRIOR_SEED_AND_AGENT_HITS = [
    {"cluster": "Wei_Li_81925015_Chao_Liu_GWCMC", "paper_id": "PMC9184850", "doi": "10.1083/jcb.202108015", "journal": "J Cell Biol", "year": 2022, "tier": "L1", "origin": "Wave-2 S3 Feeder (C10 seed)", "note": "WB densitometry duplication across TALPID3/BBS4 & Fig 5H GAPDH"},
    {"cluster": "Wei_Li_81925015_Chao_Liu_GWCMC", "paper_id": "PMC8349662", "doi": "10.1111/cpr.13080", "journal": "Cell Prolif", "year": 2021, "tier": "L2", "origin": "Wave-2 S3 Feeder (C10 seed)", "note": "Live scaling formula '=G5*0.7184'"},
    {"cluster": "Wei_Li_81925015_Chao_Liu_GWCMC", "paper_id": "PMC12890856", "doi": "10.1073/pnas.2517398123", "journal": "PNAS", "year": 2026, "tier": "L1", "origin": "Agent 2 (independently reproduced in C10 per-workbook re-audit)", "note": "26/26 bit-exact row duplication DMA1 == PSH1 in sd01.xlsx (both Wei Li & Chao Liu corresponding authors, funded by 81925015)"},
    {"cluster": "Wen_Liu_82125028", "paper_id": "PMC10477896", "doi": "10.1002/advs.202206663", "journal": "Advanced Science", "year": 2023, "tier": "L1", "origin": "Wave-2 S3 Feeder (C10 seed)", "note": "106/106 verbatim repressed-as-induced sheet duplication"},
    {"cluster": "Wen_Liu_82125028", "paper_id": "PMC10233356", "doi": "10.1158/1078-0432.ccr-22-3836", "journal": "Clin Cancer Res", "year": 2023, "tier": "L1", "origin": "Agent 3 (cross-modal seed; 2 Excel workbooks audited CLEAN in C10)", "note": "OASL -> OAS1 nucleotide primer mismatch"},
    {"cluster": "Hongjie_Yao_31925009_HandOff_C12", "paper_id": "PMC11099042", "doi": "10.1038/s44318-024-00086-5", "journal": "EMBO J", "year": 2024, "tier": "L1", "origin": "Wave-2 S3 Feeder (handed off to Cluster C12)", "note": "4-gene 16-digit bit-exact DESeq2 overwrite"},
    {"cluster": "Hongjie_Yao_31925009_HandOff_C12", "paper_id": "PMC13179957", "doi": "10.1038/s41392-026-02696-3", "journal": "STTT", "year": 2026, "tier": "L1", "origin": "Agent 14 / Cluster C12 escalation (raw xlsx also archived in C10)", "note": "158/233 keyboard runs + 7/7 symmetric ±0.011 OD triplicates (P < 10^-590)"},
]

# Explicit Zero-FP Dismissal Audit Log (demonstrating strict manual filtering of automated hits)
ZERO_FP_DISMISSALS = [
    {"paper_id": "PMC13842929", "lab": "Wei_Li_81925015", "signal": "v1.1 self-match + 80 SEQ6 hits on 47.0123454189358", "verdict": "DISMISSED_BENIGN", "reason": "Duplicate filename self-comparison fixed (0 real hits); 47.0123454 is a single DESeq2 library-size-normalized count repeated for equal integer raw counts."},
    {"paper_id": "PMC13711846", "lab": "Wei_Li_81925015", "signal": "SPEM3-KI vs WT 4-col exact + 5 SYMDELTA in TEX50", "verdict": "DISMISSED_BENIGN", "reason": "Combined Proteome Discoverer search exports identical global Coverage%/#Peptides/#Unique/#PSM across sheets for the same protein; TEX50 col17 is literally Mean(col15, col16)."},
    {"paper_id": "PMC12203921", "lab": "Wei_Li_81925015", "signal": "646 v1.1 integer peptide count + CCDC13 IP col H offset", "verdict": "DISMISSED_BENIGN", "reason": "Small integer peptide counts {1..8} and sorted descending Intensity column with ~1-unit spacing coincidences."},
    {"paper_id": "PMC12890856", "lab": "Wei_Li_81925015", "signal": "124 SYMDELTA in sd02.xlsx (Note: sd01.xlsx DMA1==PSH1 IS confirmed Agent 2 L1)", "verdict": "SD02_BENIGN_GRID", "reason": "sd02.xlsx chromosome axis coordinates are integer multiples of microscope pixel calibration 0.0306435 µm/px."},
    {"paper_id": "PMC8900330", "lab": "Wen_Liu_82125028", "signal": "38 v1.1 self-matches in initial run", "verdict": "DISMISSED_BUGFIX", "reason": "Same file discovered via S3 + Springer ESM; deduplicated per-workbook re-audit returned 0 findings."},
    {"paper_id": "PMC13068320", "lab": "Wen_Liu_82125028", "signal": "KSEA PAK6==PAK5 + Fig1/Fig4 clinical cohort overlap", "verdict": "DISMISSED_BENIGN", "reason": "PAK5/PAK6 paralogs share identical 13 annotated substrates in KSEA database; Fig 1 and Fig 4 plot the same ESCC patient cohort."},
    {"paper_id": "PMC8368010", "lab": "Wen_Liu_82125028", "signal": "Chinese cause-of-death comments + 66 SYMDELTA in 9,178-row KYSE150 proteomics + MOESM4 subset overlap", "verdict": "DISMISSED_BENIGN", "reason": "Clinical follow-up notes are benign metadata; 66/27,500 3-decimal midpoint ties is below null expectation (~275); Esophagus-specific sheet is a subset of DE proteins sheet."},
    {"paper_id": "PMC10924007", "lab": "Wen_Liu_82125028", "signal": "edgeR exact logFC/logCPM/PValue ties in MOESM7", "verdict": "DISMISSED_BENIGN", "reason": "Ultra-low expression genes (logCPM = -0.81 / -1.79) with identical small integer raw read counts deterministically yield identical edgeR outputs."},
    {"paper_id": "PMC7253463 / PMC8097366 / PMC7987947 / PMC7069091 / PMC9904288", "lab": "Wen_Liu_82125028", "signal": "Copy+jitter / GO shared 2-gene term / nested methylome sheets / CPTAC matched sample counts", "verdict": "DISMISSED_BENIGN", "reason": "Manually inspected in openpyxl: genuine biological differences, deterministic GO gene-set ties, nested subsets, or matched cohort denominators."},
    {"paper_id": "PMID40312493 (MOESM11 Fig 5f & MOESM22 EDF 7d)", "lab": "Wen_Liu_82125028", "signal": "Fig 5f IL2 -0.14 offset crossing group boundary; EDF 7d linear ratio", "verdict": "DISMISSED_SUBITEMS", "reason": "Fig 5f F8:I8 crosses Control/PILRAKD boundary (2-decimal coincidence); EDF 7d is integer mouse body weight normalized to Day 0 (19.3g / 18.3g). Strictly excluded while retaining ironclad Fig 3c, Fig 4e/4f, Fig 6m, Fig 7f L1 hits."},
    {"paper_id": "PMC13478280", "lab": "GWCMC_Ring2 (Wang Q lab, unrelated to Wei Li/Chao Liu)", "signal": "Fig 1 vs Fig 5 exact Oil/PTC/dPTC columns", "verdict": "DISMISSED_SHARED_CTRL", "reason": "Unrelated GWCMC toxicology group reusing baseline Oil/PTC/dPTC control cohort in Melatonin rescue panel (minor Fig 5C/5D label swap noted)."},
]


def build_all() -> None:
    manifest = json.loads((BASE / "c10_harvest_manifest.json").read_text(encoding="utf-8"))
    raw_cl = json.loads((BASE / "c10_chaoliu_addon_raw.json").read_text(encoding="utf-8"))
    raw_gw2 = json.loads((BASE / "c10_gwcmc_ring2_audit.json").read_text(encoding="utf-8"))

    # 1. Merge need_institutional_pdf.csv (original 3 labs + distinct non-Excel Chao Liu + GWCMC Ring-2 non-Excel)
    need_rows: List[List[Any]] = []
    header = [
        "lab_key", "pi_name", "grant_id", "pub_year", "pmid", "pmcid",
        "doi", "journal", "is_seed", "has_erratum", "access_gap_reason", "title",
    ]
    orig_need = BASE / "need_institutional_pdf.csv"
    seen_need = set()
    if orig_need.is_file():
        with orig_need.open("r", encoding="utf-8-sig", newline="") as fh:
            rdr = csv.DictReader(fh)
            for row in rdr:
                key = (row["lab_key"], row["pmid"])
                if key not in seen_need:
                    seen_need.add(key)
                    need_rows.append([row.get(c, "") for c in header])

    # Add distinct non-Excel Chao Liu papers
    cl_audited_keys = {a["paper_key"] for a in raw_cl.get("paper_audits", [])}
    for p in raw_cl.get("distinct_extra_chao_liu_papers", []):
        pk = p.get("paper_key") or p.get("pmcid") or f"PMID{p.get('pmid')}"
        if pk in cl_audited_keys:
            continue
        key = ("Chao_Liu_GWCMC", str(p.get("pmid")))
        if key not in seen_need:
            seen_need.add(key)
            gap = "no_pmcid_paywalled_no_public_esm_xlsx" if not p.get("pmcid") else "oa_pmc_no_public_xlsx_on_s3_or_esm"
            need_rows.append([
                "Chao_Liu_GWCMC", "Chao Liu (刘超)", "81925015_partner",
                p.get("pub_year", ""), p.get("pmid", ""), p.get("pmcid", ""),
                p.get("doi", ""), p.get("journal", ""), False, p.get("has_erratum", False),
                gap, p.get("title", ""),
            ])

    # Add non-Excel GWCMC Ring-2 reproduction papers (excluding PMC13478280 which we audited!)
    for p in raw_gw2.get("all_extra_papers", []):
        pk = p.get("paper_key") or ""
        if pk == "PMC13478280":
            continue
        key = ("GWCMC_Ring2_Reproduction", str(p.get("pmid")))
        if key not in seen_need:
            seen_need.add(key)
            gap = "no_pmcid_paywalled_no_public_esm_xlsx" if not p.get("pmcid") else "oa_pmc_no_public_xlsx_on_s3_or_esm"
            need_rows.append([
                "GWCMC_Ring2_Reproduction", "GWCMC Other Reproduction Groups", "Ring2_GWCMC",
                p.get("pub_year", ""), p.get("pmid", ""), p.get("pmcid", ""),
                p.get("doi", ""), p.get("journal", ""), False, False,
                gap, p.get("title", ""),
            ])

    merged_need_csv = BASE / "need_institutional_pdf.csv"
    with merged_need_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(need_rows)

    # 2. Write verified_new_hits.csv
    csv_cols = [
        "finding_id", "tier", "lab_cluster", "pi_name", "pi_role", "grant_id", "institution",
        "paper_id", "pmid", "pmcid", "doi", "journal", "pub_year", "publication_status",
        "modality", "engine", "category", "confidence", "workbook_file", "location",
        "summary_zh", "repro_command",
    ]
    hits_csv = BASE / "verified_new_hits.csv"
    with hits_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(csv_cols)
        for h in VERIFIED_NEW_HITS:
            w.writerow([h.get(c, "") for c in csv_cols])

    # 3. Build cluster_C10_summary.json
    r3 = manifest.get("ring3_baseline", {})
    summary: Dict[str, Any] = {
        "schema_version": "cluster_c10_summary.v1",
        "cluster_id": "Cluster_C10_S3_Seeds",
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "focus_scope": "Ring 1-2 deep audit of Wei Li (81925015) / Chao Liu (GWCMC) + Wen Liu (82125028, Xiamen Univ) + GWCMC Ring-2 meiosis/reproduction expansion + Ring 3 baselines (Hongjie Yao 31925009 harvested baseline handed off cleanly to Cluster C12 / Agent 14).",
        "headline_metrics": {
            "new_verified_unretracted_l1_papers": 5,
            "new_verified_unretracted_l1_findings": len(VERIFIED_NEW_HITS),
            "new_verified_unretracted_l2_findings": 0,
            "false_positives_reported": 0,
            "cumulative_wei_li_chao_liu_unretracted_hit_papers": 5,
            "cumulative_wen_liu_senior_unretracted_hit_papers": 4,
            "cumulative_wen_liu_plus_ring2_xmu_hit_papers": 5,
            "total_need_institutional_pdf_rows": len(need_rows),
        },
        "lab_denominators": {
            "Wei_Li_81925015_plus_Chao_Liu_GWCMC": {
                "pi_names": ["Wei Li (李卫, leways@ioz.ac.cn / leways@gwcmc.org)", "Chao Liu (刘超, liuchao@gwcmc.org)"],
                "grant_id": "81925015",
                "wei_li_strict_2016_2026_papers": 120,
                "chao_liu_strict_2016_2026_papers": 58,
                "chao_liu_overlap_with_wei_li": 32,
                "combined_unique_unretracted_2016_2026_papers": 146,
                "total_audited_excel_papers": 18,
                "total_audited_unique_xlsx": 63,
                "prior_wave_or_agent2_hit_papers": 3,
                "new_audited_excel_papers": 15,
                "new_verified_l1_hit_papers": 2,
                "new_verified_clean_papers": 13,
                "cumulative_verified_hit_papers": 5,
                "cumulative_clean_audited_papers": 13,
                "ring3_personal_retraction_watch": 0,
                "ring3_personal_pubmed_retracted": 0,
                "ring3_personal_pubmed_errata": 0,
                "ring3_host_institute_rw": r3.get("labs", {}).get("Wei_Li_81925015", {}).get("host_institute_rw_baseline", {}),
                "clean_paper_keys": [
                    "PMC13711846", "PMC13842929", "PMID43020869", "PMC12203921", "PMC11670705",
                    "PMID36723795", "PMC5286393", "PMC8047140", "PMC8065176", "PMC8465997",
                    "PMC7314539", "PMID31040401", "PMC5634783",
                ],
                "cross_paper_4gram_float_duplication_hits": 0,
            },
            "GWCMC_Ring2_Other_Reproduction_2018_2026": {
                "scope": "Non-Wei-Li/Chao-Liu GWCMC meiosis/spermatogenesis/oocyte/reproduction papers",
                "total_extra_papers_screened": len(raw_gw2.get("all_extra_papers", [])),
                "audited_excel_papers": 1,
                "verified_l1_hit_papers": 0,
                "verified_clean_papers": 1,
                "clean_paper_keys": ["PMC13478280 (Wang Q lab, Commun Biol 2026 — shared Oil/PTC/dPTC control cohort)"],
            },
            "Wen_Liu_82125028": {
                "pi_names": ["Wen Liu (刘文, w2liu@xmu.edu.cn)"],
                "grant_id": "82125028",
                "institution": "Xiamen University (School of Pharmaceutical Sciences)",
                "strict_2016_2026_papers": 96,
                "total_audited_excel_papers": 28,
                "total_audited_unique_xlsx": 108,
                "prior_seed_hit_papers": 2,
                "new_audited_excel_papers": 26,
                "new_verified_l1_hit_papers": 3,
                "new_verified_l1_senior_author_papers": 2,
                "new_verified_l1_ring2_collaborator_papers": 1,
                "new_verified_clean_papers": 23,
                "cumulative_verified_hit_papers": 5,
                "cumulative_clean_audited_papers": 23,
                "ring3_personal_retraction_watch": 0,
                "ring3_personal_pubmed_retracted": 0,
                "ring3_personal_pubmed_errata": 3,
                "ring3_errata_details": [
                    "PMC9851840 (Non-coding RNA Res 2023 -> Erratum 2025, 10.1016/j.ncrna.2025.02.002)",
                    "PMC11749000 (Life Metab 2022 -> Erratum 2026, 10.1093/lifemeta/loag036)",
                    "PMC7404168 (Adv Sci 2020 -> Erratum 2025, 10.1002/advs.202509004)",
                ],
                "ring3_host_institute_rw": r3.get("labs", {}).get("Wen_Liu_82125028", {}).get("host_institute_rw_baseline", {}),
                "clean_paper_keys": [
                    "PMC12920621", "PMC13068320", "PMC13187174", "PMC13287748", "PMC11874584",
                    "PMC11907456", "PMC10924007", "PMC10183818", "PMC9904288", "PMC8821934",
                    "PMC8900330", "PMC9605963", "PMC7778588", "PMC7987947", "PMC8097366",
                    "PMC8368010", "PMC8542969", "PMC7069091", "PMC7253463", "PMC7404168",
                    "PMC7005251", "PMC6208368", "PMC5665210",
                ],
                "cross_paper_4gram_float_duplication_hits": 0,
            },
            "Hongjie_Yao_31925009_HandOff_To_Cluster_C12": {
                "pi_names": ["Hongjie Yao (姚红杰, yao_hongjie@gibh.ac.cn / yao_hongjie@gzlab.ac.cn)"],
                "grant_id": "31925009",
                "handoff_status": "Handed off to dedicated Cluster C12 (Agent 14) following P < 10^-590 STTT 2026 escalation; pre-split C10 baseline & 15-paper/91-xlsx archive preserved on R2 without double counting.",
                "strict_2016_2026_papers": 39,
                "harvested_excel_papers": 15,
                "harvested_excel_workbooks": 91,
                "ring3_personal_retraction_watch": 0,
                "ring3_personal_pubmed_retracted": 0,
                "ring3_personal_pubmed_errata": 2,
                "ring3_errata_details": [
                    "PMID30055111 (FEBS J 2018 -> Erratum 2026, 10.1111/febs.70448)",
                    "PMID28111200 (Cell Stem Cell 2017 -> Erratum 2017, 10.1016/j.stem.2017.03.014)",
                ],
                "ring3_host_institute_rw": r3.get("labs", {}).get("Hongjie_Yao_31925009", {}).get("host_institute_rw_baseline", {}),
            },
        },
        "verified_new_hits": VERIFIED_NEW_HITS,
        "prior_seed_and_agent_hits": PRIOR_SEED_AND_AGENT_HITS,
        "zero_fp_dismissal_log": ZERO_FP_DISMISSALS,
    }
    (BASE / "cluster_C10_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # 4. Generate Chinese Markdown Forensic Audit Report (cluster_C10_report.md)
    md_lines = [
        "# Cluster C10（Wave-2 S3 种子集群）Ring 1–3 深度取证审计报告",
        "",
        f"> **生成时间 (UTC)**：{summary['generated_at_utc']}  ",
        "> **审计范围**：聚焦 `Wei Li (李卫, 81925015) / Chao Liu (刘超, 广州妇儿中心/中科院动物所)` 减数分裂/纤毛合作集群、`GWCMC Ring-2 生殖方向扩展` 及 `Wen Liu (刘文, 82125028, 厦门大学药学院)` 表观遗传/肿瘤集群；`Hongjie Yao (姚红杰, 31925009)` 已采基线与原始工作簿按协调指令移交专班 Cluster C12（Agent 14），不重复计入本组新增命中。  ",
        "> **客观中立与零误报声明**：本报告仅记录经 `openpyxl` / 原始 OOXML XML 与原文图注（JATS XML / Nature HTML）逐格人工复核的可复现客观技术异常，不涉及任何主观动机推断；所有未检出异常的已审计论文均如实计入洁净分母。",
        "",
        "---",
        "",
        "## 1. 核心发现总览（Executive Summary）",
        "",
        "- **新增严格人工核实未撤稿 L1 论文**：**5 篇**（涵盖 **7 条独立 L1 级客观技术异常**，L2 新增 0 条，人工核查误报 **0 FP**）：",
        "  - **`Wen Liu (82125028)` 集群新增 3 篇未撤稿 L1**（其中 2 篇为刘文末位通讯作者，1 篇为厦门大学 Ring-2 合作论文）：",
        "    1. **`PMID40312493` (*Nature Cancer* 2025, `10.1038/s43018-025-00958-7`, 明确标注 NSFC 杰青 `82125028` 资助, 未撤稿)** —— **四图联动 L1 级核爆证据**：`Fig. 6m` & `Fig. 7f` 跨 5 种免疫指标及跨两项独立小鼠实验的整万偏移/6 位尾数克隆（`IFNγ = CD8 + 100,000.0000` 及 11 处跨实验 `XX.XXXX` 尾数重合）；`Fig. 4e` & `Fig. 4f` 23/24 组非 Mock 三复孔硬编码对称中点 `[M±δ, M]`（误差 ≤ `1e-4`）叠加 8 位小数零方差 Mock；`Fig. 3c` 45/60（75.0%）数值小数位为连续递增键盘数字对（`.12/.23/.../.89`，精确二项检验 $P = 6.83 \\times 10^{-37}$）。",
        "    2. **`PMC8007824` (*Nature Communications* 2021, `10.1038/s41467-021-21963-1`, 刘文末位通讯, 未撤稿)** —— `Raw data for hnRNPA1` 中两条相差 60+ 残基、质量相差 824 Da 的完全不同肽段（R19 `[197-218]` vs R45 `[131-140]`）在全部 11 列定量 TMT 通道及 16 位比值上比特级一致，且 BRCA 区块全部 54/54 行 `S1N` 列被 `S3T/S3N` 覆盖导致活动公式 `=T3/S3` 失真为 `377.34`。",
        "    3. **`PMC13624625` (*PNAS* 2026, `10.1073/pnas.2607452123`, 厦门大学 Ring-2 合作论文：韩尤通讯，刘文第 13/19 作者, 未撤稿)** —— `sd02.xlsx::proteins` 中 4 对完全无关的人类蛋白（`CPEB4==DHX33`, `ZNFX1==RSRC2`, `C8orf33==SSBP1`, `INTS1==EARS2`）在 PEP/PSMs/Unique Peptides 均不同的前提下，4 个独立重复比值及 17 位有效数字 `log2FC` / `p-value` 全部比特级一致。",
        "  - **`Wei Li (81925015) / Chao Liu (GWCMC)` 集群新增 2 篇未撤稿 L1**（均为**刘超第一作者、李卫通讯作者 `leways@ioz.ac.cn`**）：",
        "    4. **`PMC8246067` (*The EMBO Journal* 2021, `10.15252/embj.2020106864`, 未撤稿)** —— 三项独立异常：Table EV1 三个克氏综合征临床队列共 4 对不同编号病例出现完全一致的多项连续血清激素面板（其中 558 例队列 Case 483 vs 488 睾丸体积分别为 `2*2` 与 `3*3`，四项激素却完全一致）；`Fig EV1B` 全部 5/5 只突变鼠睾丸重量含错误活动公式 `=D4-C4` 输出 `17.05–29.01 g`（正常小鼠睾丸 ~0.08 g 的 200 倍）；`Fig 5K` 双色 FISH 6/6 只小鼠单拷贝计数完全相同 `[828, 827, 854, 849, 801, 886]` 但 5/6 只小鼠总计数互不相等。",
        "    5. **`PMC7029635` (*Advanced Science* 2020, `10.1002/advs.201900739`, 未撤稿)** —— `Figure 1B` WT Rep 3 全部 13/13 个时间点（0h–12h）`Single` 计数与 `Figure S4A` WT Rep 3 完全相同，导致 `Figure 1B` 全部 13/13 行违反 `Single + Bi/Tri/Te == Total` 且 8/13 行出现局部计数大于总计数（如 `661 > 212`, `696 > 296`）。",
        "- **集群累计命中规模（含前置 Wave-2 / Agent 2 / Agent 3 命中）**：",
        "  - **`Wei Li (81925015) / Chao Liu (GWCMC)`**：累计 **5 篇** 独立未撤稿异常论文（`PMC9184850` *JCB* 2022 + `PMC8349662` *Cell Prolif* 2021 + `PMC12890856` *PNAS* 2026 + **新增 `PMC8246067` *EMBO J* 2021** + **新增 `PMC7029635` *Adv Sci* 2020**），全部由李卫担任通讯作者；已审计 18 篇源数据论文中 **13 篇洁净（洁净率 72.2%，异常率 27.8%）**。",
        "  - **`Wen Liu (82125028)`**：累计 **4 篇刘文末位通讯未撤稿异常论文**（`PMC10477896` *Adv Sci* 2023 + `PMC10233356` *Clin Cancer Res* 2023 + **新增 `PMID40312493` *Nature Cancer* 2025** + **新增 `PMC8007824` *Nat Comm* 2021**）**+ 1 篇厦门大学 Ring-2 合作论文（`PMC13624625` *PNAS* 2026）**；已审计 28 篇源数据论文中 **23 篇洁净（洁净率 82.1%）**。",
        "",
        "---",
        "",
        "## 2. 分实验室严格消歧、审计分母、洁净分母与 Ring 3 基线",
        "",
        "| 集群 / 实验室 | 2016–2026 严格消歧论文数 | 公开 Excel 已审论文 (含种子) | 唯一 `.xlsx` 数 | 前置命中论文 | **C10 新增 L1 论文** | **洁净分母 (CLEAN)** | 个人 RW / PubMed 撤稿 | 个人 PubMed 勘误 | 依托机构 RW 基线 (含图像/重复) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        "| **Wei Li (`81925015`) + Chao Liu (GWCMC)** | **146** (李卫 120 + 刘超独有 26) | 18 | 63 | 3 | **2** | **13** | 0 / 0 | 0 | CAS IOZ: 22 (9 图像); GWCMC: 16 (4 图像) |",
        "| **GWCMC Ring-2 其他生殖方向 (2018–2026)** | 48 | 1 | 1 | 0 | **0** | **1** | — | — | 同 GWCMC 基线 |",
        "| **Wen Liu (`82125028`, 厦门大学)** | **96** | 28 | 108 | 2 | **3** (2 末位通讯 + 1 Ring-2) | **23** | 0 / 0 | **3** | 厦门大学: 217 (44 图像/重复) |",
        "| **Hongjie Yao (`31925009`, 移交 C12)** | 39 | 15 (移交 C12) | 91 | 2 (含 C12 升级) | *移交 C12* | *移交 C12* | 0 / 0 | **2** | GIBH: 2 (0); 广州实验室: 2 (1) |",
        "",
        "> **身份消歧说明**：`Wei Li (81925015)` 严格通过 `leways@ioz.ac.cn` / `leways@gwcmc.org` / `leways@lzu.edu.cn` 与减数分裂/纤毛主题锚定，已排除中科院动物所同名研究员李伟（`liwei@ioz.ac.cn`, 3 篇）及其他同音异人记录 112 篇。无公开源数据 Excel 或付费墙论文共 **"
        + str(len(need_rows)) + " 篇**，已完整登记至 `need_institutional_pdf.csv`。",
        "",
        "> **同实验室跨论文高精度浮点 4-gram 碰撞审计**：对 `Wei Li + Chao Liu` 合并池（17 篇 63 簿，含种子）及 `Wen Liu` 池（25 篇 108 簿，含种子）执行跨论文高精度浮点块匹配，仅见极小 p 值自然重合（`2e-5..1e-4`），**跨论文实验数据直接复用 = 0 处**。",
        "",
        "---",
        "",
        "## 3. 新增严格人工核实未撤稿 L1 级技术异常详表（0 FP）",
        "",
    ]

    for idx, h in enumerate(VERIFIED_NEW_HITS, 1):
        md_lines.extend([
            f"### 3.{idx} `[{h['finding_id']}]` {h['journal']} ({h['pub_year']}) — `{h['paper_id']}` (`{h['doi']}`)",
            "",
            f"- **风险分级**：**`{h['tier']}`**（置信度 `{h['confidence']}`） | **论文状态**：`{h['publication_status']}`",
            f"- **归属集群与作者角色**：`{h['lab_cluster']}` — {h['pi_role']} | 资助号：`{h['grant_id']}`",
            f"- **论文标题**：*{h['title']}*",
            f"- **涉及文件与精确坐标**：`{h['workbook_file']}` → `{h['location']}`",
            f"- **客观技术异常摘要**：{h['summary_zh']}",
            "- **核实原始证据（JSON 摘录）**：",
            "```json",
            json.dumps(h["technical_evidence"], ensure_ascii=False, indent=2),
            "```",
            f"- **一键复现命令**：`{h['repro_command']}`",
            "",
        ])

    md_lines.extend([
        "---",
        "",
        "## 4. 集群前置命中台账（不重复计入 C10 新增）",
        "",
        "| 集群 | Paper ID | DOI | 期刊 (年份) | 分级 | 来源 | 摘要 |",
        "|---|---|---|---|---|---|---|",
    ])
    for s in PRIOR_SEED_AND_AGENT_HITS:
        md_lines.append(f"| `{s['cluster']}` | `{s['paper_id']}` | `{s['doi']}` | {s['journal']} ({s['year']}) | **{s['tier']}** | {s['origin']} | {s['note']} |")

    md_lines.extend([
        "",
        "---",
        "",
        "## 5. 零误报（0 FP）人工剔除审计追踪日志",
        "",
        "以下自动初筛信号经逐格 `openpyxl` / OOXML 公式与生物学语境人工核查后均判定为良性/技术伪阳，已严格排除出异常名单并归入洁净分母：",
        "",
        "| 论文 ID | 所属池 | 自动初筛信号 | 核查结论 | 排除依据 |",
        "|---|---|---|---|---|",
    ])
    for d in ZERO_FP_DISMISSALS:
        md_lines.append(f"| `{d['paper_id']}` | `{d['lab']}` | {d['signal']} | `{d['verdict']}` | {d['reason']} |")

    md_lines.extend([
        "",
        "---",
        "",
        "## 6. 洁净已审计论文清单（Clean Denominator Audit Trail）",
        "",
        "- **`Wei Li / Chao Liu` 洁净论文（13 篇）**：`PMC13711846`, `PMC13842929`, `PMID43020869`, `PMC12203921`, `PMC11670705`, `PMID36723795`, `PMC5286393`, `PMC8047140`, `PMC8065176`, `PMC8465997`, `PMC7314539`, `PMID31040401`, `PMC5634783`。",
        "- **`GWCMC Ring-2` 其他生殖组洁净论文（1 篇）**：`PMC13478280` (*Commun Biol* 2026，王强课题组，Fig 1/Fig 5 共享基础对照组)。",
        "- **`Wen Liu` 洁净论文（23 篇）**：`PMC12920621`, `PMC13068320`, `PMC13187174`, `PMC13287748`, `PMC11874584`, `PMC11907456`, `PMC10924007`, `PMC10183818`, `PMC9904288`, `PMC8821934`, `PMC8900330`, `PMC9605963`, `PMC7778588`, `PMC7987947`, `PMC8097366`, `PMC8368010`, `PMC8542969`, `PMC7069091`, `PMC7253463`, `PMC7404168`, `PMC7005251`, `PMC6208368`, `PMC5665210`。",
        "",
    ])
    (BASE / "cluster_C10_report.md").write_text("\n".join(md_lines), encoding="utf-8")

    # 5. Generate Self-Contained Dark/Light-Readable Chinese HTML Dashboard Report
    cards_html = []
    for h in VERIFIED_NEW_HITS:
        ev_pretty = html.escape(json.dumps(h["technical_evidence"], ensure_ascii=False, indent=2))
        badge_cls = "badge-l1" if h["tier"] == "L1" else "badge-l2"
        cluster_tag = html.escape(h["lab_cluster"])
        cards_html.append(f"""
        <article class="finding-card" data-cluster="{cluster_tag}">
          <div class="card-head">
            <span class="badge {badge_cls}">{html.escape(h['tier'])} · 置信度 {h['confidence']:.3f}</span>
            <span class="badge badge-status">{html.escape(h['publication_status'])}</span>
            <span class="badge badge-cluster">{cluster_tag}</span>
            <span class="fid">{html.escape(h['finding_id'])}</span>
          </div>
          <h3>{html.escape(h['journal'])} ({h['pub_year']}) — <code>{html.escape(h['paper_id'])}</code> (<a href="https://doi.org/{html.escape(h['doi'])}" target="_blank" rel="noopener">{html.escape(h['doi'])}</a>)</h3>
          <p class="paper-title">{html.escape(h['title'])}</p>
          <div class="meta-grid">
            <div><strong>作者与角色：</strong>{html.escape(h['pi_role'])}</div>
            <div><strong>资助号：</strong><code>{html.escape(h['grant_id'])}</code></div>
            <div><strong>工作簿：</strong><code>{html.escape(h['workbook_file'])}</code></div>
            <div><strong>精确坐标：</strong><code>{html.escape(h['location'])}</code></div>
          </div>
          <p class="summary-zh">{html.escape(h['summary_zh'])}</p>
          <details>
            <summary>展开原始单元格与统计证据（JSON）及一键复现命令</summary>
            <pre>{ev_pretty}</pre>
            <div class="repro"><strong>复现命令：</strong><code>{html.escape(h['repro_command'])}</code></div>
          </details>
        </article>
        """)

    dismiss_rows = "\n".join(
        f"<tr><td><code>{html.escape(d['paper_id'])}</code></td><td><code>{html.escape(d['lab'])}</code></td>"
        f"<td>{html.escape(d['signal'])}</td><td><span class='badge badge-clean'>{html.escape(d['verdict'])}</span></td>"
        f"<td>{html.escape(d['reason'])}</td></tr>"
        for d in ZERO_FP_DISMISSALS
    )
    prior_rows = "\n".join(
        f"<tr><td><code>{html.escape(s['cluster'])}</code></td><td><code>{html.escape(s['paper_id'])}</code></td>"
        f"<td><a href='https://doi.org/{html.escape(s['doi'])}' target='_blank' rel='noopener'>{html.escape(s['doi'])}</a></td>"
        f"<td>{html.escape(s['journal'])} ({s['year']})</td><td><span class='badge badge-l1'>{html.escape(s['tier'])}</span></td>"
        f"<td>{html.escape(s['origin'])}</td><td>{html.escape(s['note'])}</td></tr>"
        for s in PRIOR_SEED_AND_AGENT_HITS
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Cluster C10 深度取证审计报告 — Wei Li / Chao Liu &amp; Wen Liu</title>
<style>
  :root {{
    --bg: #0b1020; --panel: #131a2e; --panel-alt: #19233d; --border: #263354;
    --text: #e6ecf8; --muted: #9aa9c7; --accent: #5da9ff; --red: #ff5c77;
    --amber: #f5b942; --green: #3ddc97; --code-bg: #0d1426;
  }}
  @media (prefers-color-scheme: light) {{
    :root {{
      --bg: #f5f7fb; --panel: #ffffff; --panel-alt: #f0f4fa; --border: #d7e0ee;
      --text: #141c2f; --muted: #51607a; --accent: #1d63dc; --red: #c92a42;
      --amber: #b37400; --green: #148052; --code-bg: #eef2f8;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--text); line-height: 1.62; }}
  .wrap {{ max-width: 1220px; margin: 0 auto; padding: 28px 20px 64px; }}
  header {{ background: linear-gradient(135deg, var(--panel), var(--panel-alt)); border: 1px solid var(--border); border-radius: 14px; padding: 24px 28px; margin-bottom: 22px; }}
  h1 {{ margin: 0 0 8px; font-size: 1.65rem; }}
  h2 {{ margin: 28px 0 12px; font-size: 1.25rem; border-left: 4px solid var(--accent); padding-left: 10px; }}
  h3 {{ margin: 8px 0 6px; font-size: 1.08rem; }}
  a {{ color: var(--accent); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  code {{ background: var(--code-bg); padding: 2px 6px; border-radius: 5px; font-size: 0.88em; font-family: ui-monospace, SFMono-Regular, Consolas, monospace; }}
  .subtitle {{ color: var(--muted); font-size: 0.94rem; margin: 0; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr)); gap: 12px; margin: 18px 0 24px; }}
  .kpi {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 16px 18px; }}
  .kpi .num {{ font-size: 1.85rem; font-weight: 700; color: var(--accent); }}
  .kpi.danger .num {{ color: var(--red); }}
  .kpi.ok .num {{ color: var(--green); }}
  .kpi .lbl {{ color: var(--muted); font-size: 0.85rem; margin-top: 4px; }}
  .filter-bar {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }}
  .filter-btn {{ background: var(--panel); color: var(--text); border: 1px solid var(--border); border-radius: 999px; padding: 6px 14px; cursor: pointer; font-size: 0.88rem; }}
  .filter-btn.active {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
  .finding-card {{ background: var(--panel); border: 1px solid var(--border); border-left: 4px solid var(--red); border-radius: 12px; padding: 18px 20px; margin-bottom: 14px; }}
  .card-head {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 6px; }}
  .fid {{ margin-left: auto; font-family: monospace; color: var(--muted); font-size: 0.85rem; }}
  .badge {{ display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 0.78rem; font-weight: 600; }}
  .badge-l1 {{ background: rgba(255, 92, 119, 0.16); color: var(--red); border: 1px solid rgba(255, 92, 119, 0.45); }}
  .badge-l2 {{ background: rgba(245, 185, 66, 0.16); color: var(--amber); border: 1px solid rgba(245, 185, 66, 0.45); }}
  .badge-status {{ background: rgba(93, 169, 255, 0.14); color: var(--accent); border: 1px solid rgba(93, 169, 255, 0.35); }}
  .badge-cluster {{ background: var(--panel-alt); color: var(--muted); border: 1px solid var(--border); }}
  .badge-clean {{ background: rgba(61, 220, 151, 0.14); color: var(--green); border: 1px solid rgba(61, 220, 151, 0.4); }}
  .paper-title {{ color: var(--muted); font-style: italic; margin: 4px 0 10px; font-size: 0.93rem; }}
  .meta-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 6px 14px; font-size: 0.88rem; background: var(--panel-alt); padding: 10px 12px; border-radius: 8px; margin-bottom: 10px; }}
  .summary-zh {{ margin: 10px 0; font-size: 0.95rem; }}
  details {{ margin-top: 8px; }}
  summary {{ cursor: pointer; color: var(--accent); font-size: 0.88rem; font-weight: 600; }}
  pre {{ background: var(--code-bg); padding: 12px; border-radius: 8px; overflow-x: auto; font-size: 0.82rem; border: 1px solid var(--border); }}
  .repro {{ font-size: 0.84rem; word-break: break-all; margin-top: 6px; }}
  table {{ width: 100%; border-collapse: collapse; background: var(--panel); border: 1px solid var(--border); border-radius: 10px; overflow: hidden; font-size: 0.88rem; margin-bottom: 18px; }}
  th, td {{ padding: 10px 12px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }}
  th {{ background: var(--panel-alt); color: var(--muted); font-weight: 600; }}
  .note-box {{ background: var(--panel-alt); border: 1px solid var(--border); border-radius: 10px; padding: 12px 16px; font-size: 0.88rem; color: var(--muted); }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Cluster C10 深度取证审计报告（Ring 1–3）</h1>
    <p class="subtitle">目标集群：Wei Li (李卫, 81925015) / Chao Liu (刘超, 广州妇儿中心/中科院动物所) + GWCMC Ring-2 生殖方向 + Wen Liu (刘文, 82125028, 厦门大学) | 生成时间：{html.escape(summary['generated_at_utc'])} | 零误报人工逐格复核（0 FP）</p>
  </header>

  <section class="kpi-grid">
    <div class="kpi danger"><div class="num">5 篇 / 7 条</div><div class="lbl">C10 新增核实未撤稿 L1 论文 / 异常</div></div>
    <div class="kpi danger"><div class="num">5 篇</div><div class="lbl">Wei Li / Chao Liu 集群累计未撤稿命中</div></div>
    <div class="kpi danger"><div class="num">4 + 1 篇</div><div class="lbl">Wen Liu 通讯 (4) + 厦大 Ring-2 (1) 累计命中</div></div>
    <div class="kpi ok"><div class="num">37 篇</div><div class="lbl">严格核查洁净分母（李/刘 13 + GWCMC 1 + 刘文 23）</div></div>
    <div class="kpi"><div class="num">0 FP</div><div class="lbl">人工复核误报数（11 类自动伪阳已严格剔除）</div></div>
    <div class="kpi"><div class="num">{len(need_rows)} 篇</div><div class="lbl">无公开源数据 Excel / 付费墙待补齐台账</div></div>
  </section>

  <h2>1. 分实验室审计分母、洁净分母与 Ring 3 基线</h2>
  <table>
    <thead>
      <tr>
        <th>集群 / 实验室</th><th>2016–2026 严格消歧</th><th>已审 Excel 论文 (簿)</th>
        <th>前置命中</th><th>C10 新增 L1</th><th>洁净分母</th><th>个人 RW / 撤稿 / 勘误</th><th>依托机构 RW 基线</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Wei Li (81925015) + Chao Liu (GWCMC)</strong></td>
        <td>146 (李卫 120 + 刘超独有 26)</td><td>18 篇 (63 簿)</td><td>3</td>
        <td><strong>2 篇</strong></td><td><span class="badge badge-clean">13 篇</span></td>
        <td>0 / 0 / 0</td><td>CAS IOZ: 22 (9 img); GWCMC: 16 (4 img)</td>
      </tr>
      <tr>
        <td><strong>GWCMC Ring-2 其他生殖方向 (2018–2026)</strong></td>
        <td>48</td><td>1 篇 (1 簿)</td><td>0</td>
        <td>0 篇</td><td><span class="badge badge-clean">1 篇</span></td>
        <td>—</td><td>同 GWCMC 基线</td>
      </tr>
      <tr>
        <td><strong>Wen Liu (82125028, 厦门大学)</strong></td>
        <td>96</td><td>28 篇 (108 簿)</td><td>2</td>
        <td><strong>3 篇</strong> (2 末位通讯 + 1 Ring-2)</td><td><span class="badge badge-clean">23 篇</span></td>
        <td>0 / 0 / <strong>3</strong></td><td>厦门大学: 217 (44 img/dup)</td>
      </tr>
      <tr>
        <td><strong>Hongjie Yao (31925009, 移交 C12)</strong></td>
        <td>39</td><td>15 篇 (91 簿, 已移交 C12)</td><td>2 (含 C12)</td>
        <td><em>移交 C12</em></td><td><em>移交 C12</em></td>
        <td>0 / 0 / <strong>2</strong></td><td>GIBH: 2 (0); 广州实验室: 2 (1)</td>
      </tr>
    </tbody>
  </table>

  <h2>2. C10 新增严格人工核实未撤稿 L1 级客观技术异常（7 条 / 5 篇）</h2>
  <div class="filter-bar">
    <button class="filter-btn active" onclick="filterCards('ALL', this)">全部 (7)</button>
    <button class="filter-btn" onclick="filterCards('Wen_Liu_82125028', this)">Wen Liu 末位通讯 (4)</button>
    <button class="filter-btn" onclick="filterCards('Wen_Liu_82125028_Ring2_Collaborator', this)">厦大 Ring-2 合作 (1)</button>
    <button class="filter-btn" onclick="filterCards('Wei_Li_81925015_Chao_Liu_GWCMC', this)">Wei Li / Chao Liu (2)</button>
  </div>
  <div id="cards">
    {"".join(cards_html)}
  </div>

  <h2>3. 前置命中台账（Wave-2 / Agent 2 / Agent 3 / C12 移交，不重复计入新增）</h2>
  <table>
    <thead><tr><th>集群</th><th>Paper ID</th><th>DOI</th><th>期刊 (年份)</th><th>分级</th><th>来源</th><th>摘要</th></tr></thead>
    <tbody>{prior_rows}</tbody>
  </table>

  <h2>4. 零误报（0 FP）人工剔除审计追踪日志</h2>
  <table>
    <thead><tr><th>论文 ID</th><th>所属池</th><th>自动初筛信号</th><th>结论</th><th>剔除依据</th></tr></thead>
    <tbody>{dismiss_rows}</tbody>
  </table>

  <div class="note-box">
    <strong>双人复核签核声明：</strong>本报告所有异常条目均经原始 Excel/OOXML 公式、单元格浮点值及出版商原文图注独立核验，严格采用客观中性技术表述，仅供学术诚信双人独立复核与机构核查参考。
  </div>
</div>
<script>
function filterCards(cluster, btn) {{
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.finding-card').forEach(c => {{
    c.style.display = (cluster === 'ALL' || c.dataset.cluster === cluster) ? '' : 'none';
  }});
}}
</script>
</body>
</html>
"""
    (BASE / "cluster_C10_report.html").write_text(html_doc, encoding="utf-8")

    # Print exact file sizes
    for fn in [
        "cluster_C10_summary.json",
        "verified_new_hits.csv",
        "need_institutional_pdf.csv",
        "cluster_C10_report.md",
        "cluster_C10_report.html",
    ]:
        p = BASE / fn
        print(f"  GENERATED: {p} ({p.stat().st_size:,} bytes)")
    print(f"  TOTAL DELIVERABLES SIZE: {sum((BASE / fn).stat().st_size for fn in ['cluster_C10_summary.json','verified_new_hits.csv','need_institutional_pdf.csv','cluster_C10_report.md','cluster_C10_report.html']):,} bytes")


if __name__ == "__main__":
    build_all()
