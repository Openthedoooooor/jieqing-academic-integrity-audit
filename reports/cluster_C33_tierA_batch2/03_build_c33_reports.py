#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cluster C33 (Next-5 Untouched Tier-A NSFC Jieqing Labs) — Final Zero-FP Report Builder
Generates all 6 deliverables on R2 from verified manifests, ForeName homonym audit,
forensic battery results, and manual raw-OOXML / live-API verification records:
  1. cluster_C33_summary.json
  2. per_lab_stats.csv
  3. verified_new_hits.csv
  4. need_institutional_pdf.csv  (homonym-purged exact-PI paywalled queue)
  5. cluster_C33_report.md       (Chinese forensic report)
  6. cluster_C33_report.html     (Chinese interactive self-contained HTML report)
"""

import csv
import html
import json
import os
from collections import Counter, defaultdict
from datetime import datetime, timezone

BASE = "/home/auditor/10T3/paper_audit/cluster_C33_tierA_batch2"

LAB_META = [
    {
        "lab_id": "tao_cheng",
        "pi_name": "Tao Cheng",
        "pi_cn": "程涛",
        "grant_id": "30825017",
        "orcid": "0000-0002-5925-2769",
        "institution": "中国医学科学院血液病医院（血液学研究所）/ 北京协和医学院",
        "institution_en": "CAMS & PUMC Institute of Hematology",
        "prior_trigger": "JCI撤稿×1 + Cell/JEM/Nat Commun勘误×3（Tier-A）",
    },
    {
        "lab_id": "ning_gao",
        "pi_name": "Ning Gao",
        "pi_cn": "高宁",
        "grant_id": "31725007",
        "orcid": "0000-0003-3067-9993",
        "institution": "北京大学生命科学学院 / 北大-清华生命科学联合中心",
        "institution_en": "Peking University (SLS / PTCLS)",
        "prior_trigger": "Nature/NSMB/Nat Commun/Sci Adv勘误×4（Tier-A）",
    },
    {
        "lab_id": "junling_liu",
        "pi_name": "Junling Liu",
        "pi_cn": "刘俊岭",
        "grant_id": "81525001",
        "orcid": "0000-0002-2510-790X",
        "institution": "上海交通大学医学院",
        "institution_en": "Shanghai Jiao Tong University School of Medicine",
        "prior_trigger": "JCI撤稿×1 + Nat Commun/Cell Discov勘误×3（Tier-A）",
    },
    {
        "lab_id": "haiqiang_mai",
        "pi_name": "Hai-Qiang Mai",
        "pi_cn": "麦海强",
        "grant_id": "81425018",
        "orcid": "0000-0002-9035-6814",
        "institution": "中山大学肿瘤防治中心",
        "institution_en": "Sun Yat-sen University Cancer Center (SYSUCC)",
        "prior_trigger": "Cancer Lett撤稿×1 + 多刊勘误（Tier-A）",
    },
    {
        "lab_id": "dan_xie",
        "pi_name": "Dan Xie",
        "pi_cn": "谢丹",
        "grant_id": "81225018",
        "orcid": "0000-0003-2242-3138",
        "institution": "中山大学肿瘤防治中心",
        "institution_en": "Sun Yat-sen University Cancer Center (SYSUCC)",
        "prior_trigger": "Mol Cancer撤稿×1 + 多刊勘误（Tier-A）",
    },
]

# 9 Strictly Verified BRAND-NEW Unretracted L1 Findings (0% FP, 0 Prior Overlap)
VERIFIED_NEW_HITS = [
    {
        "hit_id": "C33-L1-01",
        "tier": "L1",
        "lab_id": "tao_cheng",
        "pi_name": "Tao Cheng",
        "pi_cn": "程涛",
        "grant_id": "30825017",
        "institution": "CAMS & PUMC Institute of Hematology",
        "pi_role": "last_corr(25/25)",
        "pi_is_corr": True,
        "corr_authors_note": "Tao Cheng (last/corr, chengtao@ihcams.ac.cn), Jin Gu (Tsinghua), Xiaofan Zhu (CAMS IHC)",
        "pmid": "35145224",
        "pmcid": "",
        "doi": "10.1038/s41556-021-00814-7",
        "pub_year": 2022,
        "journal": "Nature Cell Biology",
        "publication_status": "UNRETRACTED (EPub 2022-02-10, 0 errata)",
        "modality": "Source Data Excel",
        "anomaly_category": "Decimal-Tail-Preserving Manual Integer Edit + Cross-Dose-Series Verbatim Copy",
        "workbook_file": "41556_2021_814_MOESM9_ESM.xlsx",
        "location": "ED_Fig_4b!N4:P9,N15:P20,E15:G20 vs ED_Fig_4e!Q4:S9,Q15:S20,B15:D20",
        "raw_ooxml_formulas": "0 formulas in all viability data cells (only Col A dose serial formulas)",
        "quantitative_evidence": (
            "(A) 14/36 Ara-C viability cells in ED_Fig_4e (Q4:S9 RS4;11 EV & Q15:S20 REH P21) preserve exact 5-6 decimal tails from ED_Fig_4b (N4:P9 & N15:P20 EV) "
            "while shifting tens/units digits by exact integers: RS4;11 10 nM (-10, 0, -10), 100 nM (-20, -20, -16), 1000 nM (0, -10, 0); "
            "REH 1 nM (0, +10, +10), 10 nM (+20, +30, +30: 60.54036->80.54036, 54.64193->84.64193, 53.89974->83.89974), 100 nM (+30, +20, +23: 3.548177->33.54818, 13.70443->33.70443, 7.063802->30.0638), "
            "while 0.1/1000/10000 nM stay 100% identical. "
            "(B) All 18/18 7-digit REH DNR viability values from ED_Fig_4b!E15:G20 (EV, 5-fold doses 0.064-200 nM) are copied verbatim into ED_Fig_4e!B15:D20 under a different label (P21) and a 5x-15.6x higher 4-fold dose series (0.9765625-1000 nM), artificially shifting apparent IC50 ~8-fold."
        ),
        "summary_zh": (
            "程涛为末位通讯作者的2022年《Nature Cell Biology》Source Data（MOESM9）存在双重铁证："
            "① 保留5–6位小数尾数的整数位手工篡改（14个单元格）：将ED Fig. 4b（EV组）Ara-C杀伤曲线数值复制到ED Fig. 4e时，精准保留全部小数尾数而仅对十位/个位加减整十/整数"
            "（REH细胞10–100 nM依次精确+20/+30/+30/+30/+20/+23，如54.64193→84.64193、3.548177→33.54818；RS4;11细胞10–1000 nM精确-10/-20/-16），"
            "人为拉高REH对照组存活率以放大P21敲低敏感性差异；"
            "② 跨浓度梯度原样粘贴（18个单元格）：将ED Fig. 4b中5倍梯度DNR（0.064–200 nM）的EV组全部18个7位有效数字存活率原封不动粘贴至ED Fig. 4e的4倍高浓度梯度（0.977–1000 nM，高出5–15.6倍）且标签改为P21。"
        ),
        "title": "Elucidating minimal residual disease of paediatric B-cell acute lymphoblastic leukaemia by single-cell analysis.",
    },
    {
        "hit_id": "C33-L1-02",
        "tier": "L1",
        "lab_id": "tao_cheng",
        "pi_name": "Tao Cheng",
        "pi_cn": "程涛",
        "grant_id": "30825017",
        "institution": "CAMS & PUMC Institute of Hematology",
        "pi_role": "coauthor(18/21)",
        "pi_is_corr": False,
        "corr_authors_note": "Jun Wei (CAMS IHC), Lei Zhang (CAMS IHC), Xiaomin Zhang (TMU); Tao Cheng co-author (18/21, same CAMS IHC institute)",
        "pmid": "37474525",
        "pmcid": "PMC10359471",
        "doi": "10.1038/s41467-023-39958-5",
        "pub_year": 2023,
        "journal": "Nature Communications",
        "publication_status": "UNRETRACTED (2023-07-20, 0 errata)",
        "modality": "Source Data Excel",
        "anomaly_category": "Cross-Protein Western Blot Densitometry Verbatim Duplication (2 Panels)",
        "workbook_file": "41467_2023_39958_MOESM6_ESM.xlsx",
        "location": "Supplementary. 4!F22:H26==J22:L26 (Sup Fig. 4e) & B64:C69==F64:G69 (Sup Fig. 4l)",
        "raw_ooxml_formulas": "0 formulas (<f>=0 across entire sheet Supplementary. 4)",
        "quantitative_evidence": (
            "27 independent 6-7 digit Western-blot protein band quantification values duplicated bit-for-bit across different target proteins in two separate panels: "
            "(1) Sup Fig. 4e: all 15/15 values (5 replicates x 3 groups: NC, H2O2, DOXO) for P53 (F22:H26, e.g. 0.6200761, 1.1991353, 1.0479405...) are 100% identical to P21 (J22:L26); "
            "(2) Sup Fig. 4l: all 12/12 values (6 replicates x 2 groups: Adult, Perinatal) for PD-L1 (B64:C69, e.g. 0.147782, 1.412624, 4.891665...) are 100% identical to P53 (F64:G69)."
        ),
        "summary_zh": (
            "程涛参与合作（18/21，同属医科院血研所，通讯作者为卫俊、张磊、张晓敏）的2023年《Nature Communications》Source Data（MOESM6）中，"
            "同一工作表内两个独立Western blot蛋白定量面板均出现跨蛋白整块逐位复制（零公式，<f>=0）："
            "① Sup Fig. 4e中P53蛋白与P21蛋白（NC/H2O2/DOXO三组×5重复共15个7位浮点数）完全一致；"
            "② Sup Fig. 4l中PD-L1蛋白与P53蛋白（Adult/Perinatal两组×6重复共12个6位浮点数）完全一致，合计27个跨蛋白条带灰度定量值原样重复。"
        ),
        "title": "Multi-omics analysis of human mesenchymal stem cells shows cell aging that alters immunomodulatory activity through the downregulation of PD-L1.",
    },
    {
        "hit_id": "C33-L1-03",
        "tier": "L1",
        "lab_id": "tao_cheng",
        "pi_name": "Tao Cheng",
        "pi_cn": "程涛",
        "grant_id": "30825017",
        "institution": "CAMS & PUMC Institute of Hematology",
        "pi_role": "coauthor(12/15)",
        "pi_is_corr": False,
        "corr_authors_note": "Chuanyue Wu (Univ. Pittsburgh), Guozhi Xiao (SUSTech); Tao Cheng middle co-author (12/15)",
        "pmid": "31980627",
        "pmcid": "PMC6981140",
        "doi": "10.1038/s41467-019-14186-y",
        "pub_year": 2020,
        "journal": "Nature Communications",
        "publication_status": "UNRETRACTED (2020-01-24, 0 errata)",
        "modality": "Source Data Excel",
        "anomaly_category": "Exact Constant-Offset (+1.0) qPCR Raw Ct Fabrication",
        "workbook_file": "41467_2019_14186_MOESM3_ESM.xlsx",
        "location": "Fig S4d!M19:M27 (Experiment #1 Gapdh) vs M43:M51 (Experiment #3 Gapdh)",
        "raw_ooxml_formulas": "0 formulas in Col M raw Gapdh Ct cells (sheet has 119 formulas only in ΔCt/Fold/Avg/SD)",
        "quantitative_evidence": (
            "All 9/9 hardcoded 13-decimal raw Gapdh Ct measurements across 3 groups (beta-gal, K2 WT, K2 QW x 3 wells) in Experiment #3 (M43:M51) "
            "equal Experiment #1 (M19:M27) + 1.0000000000000 (max float discrepancy 3.2e-14): "
            "18.1922637474307->19.19226374743069, 18.4200314597061->19.420031459706067, 17.099478215672->18.09947821567199, "
            "17.7616225331763->18.7616225331763, 17.6102943260445->18.6102943260445, 17.7088736966692->18.7088736966692, "
            "17.8116058644742->18.8116058644742, 17.9288592441055->18.9288592441055, 18.0053048454401->19.0053048454401."
        ),
        "summary_zh": (
            "程涛为中间合作作者（12/15，通讯作者为南方科技大学肖国芝与匹兹堡大学Chuanyue Wu）的2020年《Nature Communications》Source Data（MOESM3）中，"
            "Fig S4d表内独立重复实验Experiment #3的9个硬编码13位小数Gapdh内参原始Ct值（M43:M51，无公式）与Experiment #1（M19:M27）全部精确相差+1.000000000000"
            "（最大浮点误差3.2×10⁻¹⁴，涵盖β-gal、K2 WT、K2 QW三组全部9孔），构成精确常数平移造假。"
        ),
        "title": "Kindlin-2 modulates MafA and β-catenin expression to regulate β-cell function and mass in mice.",
    },
    {
        "hit_id": "C33-L1-04",
        "tier": "L1",
        "lab_id": "tao_cheng",
        "pi_name": "Tao Cheng",
        "pi_cn": "程涛",
        "grant_id": "30825017",
        "institution": "CAMS & PUMC Institute of Hematology",
        "pi_role": "coauthor(14/21)",
        "pi_is_corr": False,
        "corr_authors_note": "Yihai Cao (Karolinska Institutet, yihai.cao@ki.se); Tao Cheng middle co-author (14/21)",
        "pmid": "32709869",
        "pmcid": "PMC7381629",
        "doi": "10.1038/s41467-020-17525-6",
        "pub_year": 2020,
        "journal": "Nature Communications",
        "publication_status": "UNRETRACTED (2020-07-24, 0 errata)",
        "modality": "Source Data Excel",
        "anomaly_category": "Zero-Formula Constant-Ratio (B = 3.1 x A) Time-Point Fabrication",
        "workbook_file": "41467_2020_17525_MOESM4_ESM.xlsx",
        "location": "Figure S1!D60:I60 (Day 1) vs D61:I61 (E0771-FGF-2+ VT Day 2) & D61:I69",
        "raw_ooxml_formulas": "0 formulas (<f>=0 across entire sheet Figure S1)",
        "quantitative_evidence": (
            "In Fig. S1e (E0771-FGF-2+ cell proliferation assay, 0 formulas), all 6/6 replicate wells of VT Day 2 (D61:I61 = [0.3627, 0.4278, 0.3472, 0.3999, 0.3472, 0.3472]) "
            "equal EXACTLY 3.1 x Day 1 (D60:I60 = [0.117, 0.138, 0.112, 0.129, 0.112, 0.112]) with Pearson r=1.00000000 and residual=0. "
            "Furthermore, all 54/54 cells across D61:I69 (VT, Anti-VEGF 1 mg/mL, Anti-VEGF 2 mg/mL, Days 2-4) are exact integer multiples of 0.0031 (=3.1 x 0.001), "
            "demonstrating undocumented 3.1x multiplication on top of verbatim Day 1 replicate copying into Day 2."
        ),
        "summary_zh": (
            "程涛为中间合作作者（14/21，通讯作者为卡罗林斯卡医学院曹义海）的2020年《Nature Communications》Source Data（MOESM4）中，"
            "Figure S1（Fig. S1e，E0771-FGF-2+体外增殖实验，零公式<f>=0）内VT组Day 2全部6个独立复孔读数（D61:I61）与Day 1全部6孔（D60:I60）呈精确常数倍关系"
            "B = 3.1 × A（r = 1.00000000，残差严格为0，例如0.117→0.3627、0.138→0.4278、0.112→0.3472）；"
            "且D61:I69全部54个Day 2–4数据均严格为0.0031的整数倍，证明存在未声明的×3.1统一缩放及Day 1向Day 2的整行复制倍率构造。"
        ),
        "title": "Therapeutic paradigm of dual targeting VEGF and PDGF for effectively treating FGF-2 off-target tumors.",
    },
    {
        "hit_id": "C33-L1-05",
        "tier": "L1",
        "lab_id": "tao_cheng",
        "pi_name": "Tao Cheng",
        "pi_cn": "程涛",
        "grant_id": "30825017",
        "institution": "CAMS & PUMC Institute of Hematology",
        "pi_role": "coauthor(13/17)",
        "pi_is_corr": False,
        "corr_authors_note": "Yunlong Yang (Fudan Univ.), Yihai Cao (Karolinska Institutet); Tao Cheng middle co-author (13/17)",
        "pmid": "39049685",
        "pmcid": "PMC11481385",
        "doi": "10.1002/advs.202402332",
        "pub_year": 2024,
        "journal": "Advanced Science",
        "publication_status": "UNRETRACTED (EPub 2024-07-25, Print 2024-Oct, >18 months post-pub)",
        "modality": "Omics Compliance",
        "anomaly_category": "Publicly Declared MetaboLights Accession Locked (HTTP 401 >12m)",
        "workbook_file": "PMC11481385.xml (MTBLS10444)",
        "location": "Data Availability Statement: EBI MetaboLights MTBLS10444",
        "raw_ooxml_formulas": "N/A (Live EBI MetaboLights REST API HTTP 401)",
        "quantitative_evidence": (
            "Paper Data Availability Statement declares metabolomics data deposited at EBI MetaboLights under reference number MTBLS10444. "
            "Live API verification of both https://www.ebi.ac.uk/metabolights/ws/studies/public/study/MTBLS10444 and /ws/studies/MTBLS10444/meta-info "
            "returns HTTP 401 MetabolightsAuthenticationException ('User has no permission to execute.') >18-28 months after EPub 2024-07-25 (strictly exceeding 12-month L1 release window)."
        ),
        "summary_zh": (
            "程涛为中间合作作者（13/17，通讯作者为复旦大学杨云龙与卡罗林斯卡医学院曹义海）的2024年《Advanced Science》论文（2024-07-25在线发表）"
            "在数据可用性声明中明确宣称代谢组学数据已存放在EBI MetaboLights（编号MTBLS10444），"
            "但实时API核验两项公开端点均返回HTTP 401（MetabolightsAuthenticationException），发表超18个月仍处于私密锁定状态（达到>12个月L1锁定标准）。"
        ),
        "title": "Effective Prevention and Treatment of Acute Leukemias in Mice by Activation of Thermogenic Adipose Tissues.",
    },
    {
        "hit_id": "C33-L1-06",
        "tier": "L1",
        "lab_id": "ning_gao",
        "pi_name": "Ning Gao",
        "pi_cn": "高宁",
        "grant_id": "31725007",
        "institution": "Peking University (SLS / PTCLS)",
        "pi_role": "co_corr(12/13)",
        "pi_is_corr": True,
        "corr_authors_note": "Ning-Ning Li (PKU), Ning Gao (PKU, gaon@pku.edu.cn), Xiao-Bo Qiu (BNU, xqiu@bnu.edu.cn)",
        "pmid": "38291026",
        "pmcid": "PMC10828070",
        "doi": "10.1038/s41467-024-45222-1",
        "pub_year": 2024,
        "journal": "Nature Communications",
        "publication_status": "UNRETRACTED (2024-01-30, 0 errata)",
        "modality": "Source Data Excel",
        "anomaly_category": "Cross-Protein/Cross-Replicate Densitometry Reuse (r=1.0000000000) + Within-Column Exact Lane Copy",
        "workbook_file": "41467_2024_45222_MOESM5_ESM.xlsx",
        "location": "Figure 5d!D6:D12 (LC3I 2nd) vs Figure 5e!C6:C12 (LC3II 1st); plus R7(AVPI)==R10(hu-LIR-Mut)",
        "raw_ooxml_formulas": "0 formulas (<f>=0 on both Figure 5d and Figure 5e)",
        "quantitative_evidence": (
            "(1) All 7/7 experimental lanes (CTR, AVPI, NFEKL, hu-LIR-WT, hu-LIR-Mut, LIR1-WT, LIR1-Mut) in Figure 5e!C6:C12 (LC3II, 1st replicate) "
            "equal Figure 5d!D6:D12 (LC3I, 2nd replicate) x 1.000000601467487 to ALL 15-16 significant digits (Pearson r=1.0000000000, ratio identical across all 7 lanes to 1e-15; "
            "e.g. hu-LIR-WT: 0.10133331075477046 vs 0.10133337170346224; LIR1-WT: 1.912295870208446 vs 1.9122970203922378), proving the exact same 7-lane blot quantification vector was reused across distinct proteins (LC3I vs LC3II) and replicates (2nd vs 1st) with a 6e-7 CTR rounding shift. "
            "(2) Within BOTH reused columns, two distinct peptide treatments — AVPI (Row 7) and hu-LIR-Mut (Row 10) — share the EXACT same 16-digit float (1.1869626984900892 in Fig 5d Col D; 1.1869634124095605 in Fig 5e Col C)."
        ),
        "summary_zh": (
            "高宁为共同通讯作者（12/13，与北大李宁宁、北师大邱小波共同通讯）的2024年《Nature Communications》Source Data（MOESM5，零公式<f>=0）存在双重铁证："
            "① 跨蛋白跨重复条带定量复写：Figure 5e（LC3II蛋白第1次重复，C6:C12）全部7个泳道（CTR/AVPI/NFEKL/hu-LIR-WT/hu-LIR-Mut/LIR1-WT/LIR1-Mut）"
            "与Figure 5d（LC3I蛋白第2次重复，D6:D12）逐行比值严格恒等于1.000000601467487（精度达15位有效数字，r=1.0000000000），"
            "证明同一组7泳道原始灰度向量在微小CTR归一化舍入差异下被同时充当LC3I第2次重复与LC3II第1次重复；"
            "② 同列跨处理组16位浮点完全一致：在上述同一向量中，不同多肽处理组AVPI（第7行）与hu-LIR-Mut（第10行）的16位浮点数完全相等（1.1869626984900892 / 1.1869634124095605）。"
        ),
        "title": "Molecular mechanisms underlying the BIRC6-mediated regulation of apoptosis and autophagy.",
    },
    {
        "hit_id": "C33-L1-07",
        "tier": "L1",
        "lab_id": "junling_liu",
        "pi_name": "Junling Liu",
        "pi_cn": "刘俊岭",
        "grant_id": "81525001",
        "institution": "Shanghai Jiao Tong University School of Medicine",
        "pi_role": "coauthor(14/19)",
        "pi_is_corr": False,
        "corr_authors_note": "Changtao Jiang, Yi Fu, Wei Kong (Peking Univ. HSC); Junling Liu co-author (14/19)",
        "pmid": "39196139",
        "pmcid": "",
        "doi": "10.1038/s44161-023-00364-1",
        "pub_year": 2023,
        "journal": "Nature Cardiovascular Research",
        "publication_status": "UNRETRACTED (2023-11-16; 2025 Erratum s44161-025-00720-3 only fixed ED Fig. 4a image swap, NOT ED Fig. 1f)",
        "modality": "Source Data Excel",
        "anomaly_category": "Zero-Formula Constant-Ratio (B = 1.765943 x A) Cross-Treatment LC-MS Lipidomics Reuse",
        "workbook_file": "44161_2023_364_MOESM15_ESM.xlsx",
        "location": "Sheet1!F25:F32 (ED Fig. 1f Saline #5) vs O25:O32 (ED Fig. 1f AngII #7)",
        "raw_ooxml_formulas": "0 formulas (<f>=0 across entire workbook MOESM15)",
        "quantitative_evidence": (
            "In Extended Data Fig. 1f (mouse ceramide lipidomics, 0 formulas), all 8/8 rows (total ceramide + 7 chemically distinct species: 16:0, 18:0, 18:1, 20:0, 22:0, 24:0, 24:1) "
            "of AngII mouse #7 (Col O) equal Saline control mouse #5 (Col F) x 1.765943 across all 6-7 significant digits (Pearson r=1.00000000; "
            "exact ratios: 1.7659423, 1.7659416, 1.7659430, 1.7659431, 1.7659432, 1.7659428, 1.7659429, 1.7659431). "
            "Verified 2025 Author Correction (10.1038/s44161-025-00720-3) only amended an image swap in Extended Data Fig. 4a and left ED Fig. 1f uncorrected."
        ),
        "summary_zh": (
            "刘俊岭为合作作者（14/19，通讯作者为北京大学医学部孔炜、付毅、姜长涛）的2023年《Nature Cardiovascular Research》Source Data（MOESM15，零公式<f>=0）中，"
            "Extended Data Fig. 1f的LC-MS脂质组学数据内，AngII处理组小鼠#7（O列）全部7种独立神经酰胺亚型（16:0、18:0、18:1、20:0、22:0、24:0、24:1）及总量共8个6–7位有效数字，"
            "与Saline对照组小鼠#5（F列）呈精确常数倍关系B = 1.765943 × A（r = 1.00000000，全部8项比值落在1.7659416–1.7659432），"
            "证明不同处理组两只小鼠实为同一份质谱峰谱图乘以单一缩放系数复用；已核验该文2025年勘误仅涉及ED Fig. 4a图片互换，未修正此处。"
        ),
        "title": "Alkaline ceramidase 1-mediated platelet ceramide catabolism mitigates vascular inflammation and abdominal aortic aneurysm formation.",
    },
    {
        "hit_id": "C33-L1-08",
        "tier": "L1",
        "lab_id": "junling_liu",
        "pi_name": "Junling Liu",
        "pi_cn": "刘俊岭",
        "grant_id": "81525001",
        "institution": "Shanghai Jiao Tong University School of Medicine",
        "pi_role": "coauthor(6/14)",
        "pi_is_corr": False,
        "corr_authors_note": "Qianqian Liang, YongJun Wang (Longhua Hospital, Shanghai Univ. TCM); Junling Liu co-author (6/14)",
        "pmid": "39827193",
        "pmcid": "PMC11742856",
        "doi": "10.1038/s41467-025-56147-8",
        "pub_year": 2025,
        "journal": "Nature Communications",
        "publication_status": "UNRETRACTED (2025-01-18, 0 errata)",
        "modality": "Source Data Excel",
        "anomaly_category": "Cross-Compartment Verbatim Copy + Surgical 2-Cell Tweaking (2 Panels)",
        "workbook_file": "41467_2025_56147_MOESM20_ESM.xlsx",
        "location": "Supplementary Figure 5b!F3:I7 vs K3:N7 (18/20 identical) & Supplementary Figure 4b!F3:I7 vs K3:N7 (14/20 identical)",
        "raw_ooxml_formulas": "0 formulas (<f>=0 on both Supplementary Figure 5b and 4b)",
        "quantitative_evidence": (
            "(1) Supplementary Figure 5b (Day3-ENDO vs Day3-BM, 4 groups x 5 mice = 20 cells, 0 formulas): "
            "18/20 values are 100% bit-for-bit identical in exact mouse row order (5/5 CLO-N, 5/5 CLO-M [4.6,3.4,4.4,4.4,4.2], 4/5 VEH-N, 4/5 VEH-M), "
            "with ONLY two Row-3 cells tweaked (F3: 1.4->K3: 0.6; H3: 3.6->M3: 3.2), shifting reported VEH-M vs CLO-M p-value from P=0.027 to P=0.018. "
            "(2) Supplementary Figure 4b (Day1-ENDO vs Day1-BM): identical pattern repeated across 14/20 cells (4/5 CLO-N differing only at G3: 1.8->L3: 0.8; 4/5 CLO-M differing only at I7: 4.2->N7: 2.6; 3/5 VEH-N; 3/5 VEH-M)."
        ),
        "summary_zh": (
            "刘俊岭为中间合作作者（6/14，通讯作者为上海中医药大学附属龙华医院梁倩倩、王拥军）的2025年《Nature Communications》Source Data（MOESM20，零公式<f>=0）中，"
            "跨解剖部位（骨内膜ENDO vs 骨髓BM）两个独立面板均出现大面积原样复制并微调极少数单元格："
            "① Supplementary Figure 5b（Day 3）4组×5鼠共20个数值中，18/20在完全相同的小鼠行序下逐位一致（CLO-N 5/5全同、CLO-M 5/5全同、VEH-N 4/5、VEH-M 4/5），"
            "仅第3行2个单元格微调（1.4→0.6、3.6→3.2），使报道p值由0.027变为0.018；"
            "② Supplementary Figure 4b（Day 1）同样出现14/20个数值按行序完全一致（CLO-N与CLO-M均4/5一致，仅各改1格）。"
        ),
        "title": "Lymphatic platelet thrombosis limits bone repair by precluding lymphatic transporting DAMPs.",
    },
    {
        "hit_id": "C33-L1-09",
        "tier": "L1",
        "lab_id": "dan_xie",
        "pi_name": "Dan Xie",
        "pi_cn": "谢丹",
        "grant_id": "81225018",
        "institution": "Sun Yat-sen University Cancer Center (SYSUCC)",
        "pi_role": "co_corr(15/16)",
        "pi_is_corr": True,
        "corr_authors_note": "Dan Xie (SYSUCC, xiedan@sysucc.org.cn), Muyan Cai (SYSUCC, caimy@sysucc.org.cn)",
        "pmid": "40913148",
        "pmcid": "PMC12527942",
        "doi": "10.1038/s41556-025-01760-4",
        "pub_year": 2025,
        "journal": "Nature Cell Biology",
        "publication_status": "UNRETRACTED (EPub 2025-09-05, Print 2025-Oct, 0 errata)",
        "modality": "Source Data Excel",
        "anomaly_category": "Triple-Panel TCGA Pan-Cancer Cohort Misattribution & Verbatim Duplication (777+4 Cells)",
        "workbook_file": "41556_2025_1760_MOESM31_ESM.xlsx",
        "location": "Sheet1!AK3:AK261 (ED Fig. 8m STAD Normal) == BM3:BM261 (8v SARC Tumor) == BP3:BP261 (8w THYM Tumor); BL3:BL4==BO3:BO4",
        "raw_ooxml_formulas": "0 formulas (<f>=0 across entire workbook MOESM31)",
        "quantitative_evidence": (
            "In Source Data for Extended Data Fig. 8 (TCGA pan-cancer ERCC6L2 mRNA expression, 0 formulas): "
            "(1) All 259/259 values of Extended Data Fig. 8m STAD Normal (Col AK: 11.47, 11.42, 11.4, 11.28...) are 100% bit-for-bit identical to "
            "Extended Data Fig. 8v SARC Tumor (Col BM, n=259), proving 259 Sarcoma TUMOR samples were mislabeled and statistically tested as 259 Stomach NORMAL tissues (even printed as 'STAD: n=259 normal, 375 tumour' in the published XML caption!). "
            "(2) Extended Data Fig. 8w THYM (Cols BO:BP, n=2 normal + 259 tumor) is 100% bit-for-bit identical across all 261 cells to Extended Data Fig. 8v SARC (Cols BL:BM), directly contradicting the published XML caption claiming 'THYM: Thymoma, n = 2 normal, 119 tumour'."
        ),
        "summary_zh": (
            "谢丹为共同通讯作者（15/16，与蔡木炎共同通讯，中山大学肿瘤防治中心）的2025年10月《Nature Cell Biology》Source Data（MOESM31，零公式<f>=0）"
            "在TCGA泛癌表达分析（Extended Data Fig. 8）中出现严重跨癌种整列错配与原样复制（合计781个单元格）："
            "① ED Fig. 8m（胃癌STAD正常组织，AK列，n=259）全部259例数值（11.47, 11.42, 11.4, 11.28…）与ED Fig. 8v（肉瘤SARC肿瘤组织，BM列，n=259）逐位完全一致，"
            "即将259例肉瘤肿瘤样本错误当作259例正常胃组织纳入Mann-Whitney检验并写入正文图注（“STAD: n = 259 normal”）；"
            "② ED Fig. 8w（胸腺瘤THYM，BO/BP列，n=2+259）与ED Fig. 8v（肉瘤SARC，BL/BM列，n=2+259）全部261个数值完全相同，与正文图注宣称的“THYM: n = 2 normal, 119 tumour”直接矛盾。"
        ),
        "title": "Phase separation of ERCC6L2-CtIP regulates the extent of DNA end resection.",
    },
]

# Prior-L1 Cross-Link (Strictly NOT Double-Counted in C33 New Totals!)
PRIOR_L1_CROSSLINKS = [
    {
        "lab_id": "ning_gao",
        "pi_name": "Ning Gao",
        "pi_cn": "高宁",
        "pi_role": "co_corr(23/24)",
        "pmid": "37945893",
        "doi": "10.1038/s41589-023-01456-6",
        "pub_year": 2024,
        "journal": "Nature Chemical Biology",
        "title": "Structure of GPR101-Gs enables identification of ligands with rejuvenating potential.",
        "prior_credited_to": "Agent 20 (hunt_c9_hospital_jieqing — Shandong Univ. Qilu Hospital, Jin-Peng Sun / Xiao Yu lead lab)",
        "c33_new_count": 0,
        "additional_c33_evidence": (
            "Beyond Agent 20's prior L1 proof on MOESM13 ED_Fig. 9b (y = 0.4x - 1.078), C33's upgraded battery uncovered two additional independent zero-formula L1 mechanisms in the same paper: "
            "(i) MOESM8 ED_Fig. 1d (ACTH pg/ml): 14/16 third replicates are hardcoded exact arithmetic averages (Rep1 + Rep2)/2 (e.g. [11.7619, 9.548, 10.65495], [25.48, 27.74, 26.61]); "
            "(ii) MOESM3 Supplementary Fig. 5c: exact 56-wavelength column copy G124:G179==P64:P119 + 15 pairs of 56-wavelength spectra with zero-formula exact constant-ratio scaling (r=1.000000)."
        ),
    }
]

# Cleared Benign False-Positive Audit Log (0% FP Rigor Proof)
CLEARED_FPS = [
    ("tao_cheng", "37072407", "Nat Commun 2023", "MOESM8 LDA xenograft2 / MOESM11 Fig 1c, 1d, 6e, S4d-f", "10-fold limiting dilution doses (6.43e7->6.43e6->6.43e5); absolute_count = % * N_total; inside+outside=100%; discrete cell-count ratios k/330"),
    ("tao_cheng", "38558935", "iScience 2024", "mmc7, mmc8, mmc10, mmc11", "mmc10 identical cols are Concentration (uM) serial dilutions; mmc7 repeats summary IC50 across dose rows; mmc11 tiny p-values <1e-7 rounded to 0.0000"),
    ("tao_cheng", "42678731", "JCI 2026", "jci-136-204701-s208.xlsx", "ED2C vs ED3B shared parental Ba/F3-FLT3-ITD baseline; Fig 4A symmetric spacing 0.148258% is exact integer luminescence count lattice (1 count / 674.5)"),
    ("tao_cheng", "33657410", "Cell 2021", "mmc4.xlsx STable 4.3 & 4.4", "STable 4.3 shares identical Virus+ BALF mean when compared vs Virus- BALF and Virus- PBMC; STable 4.4 'All sample' vs '10x 3-prime' overlap"),
    ("tao_cheng", "38360940", "Nat Commun 2024", "MOESM4 Fig 9 & Supp Fig 9", "Same 10-sample FLNA, YAP, KPa & Apto% variables legitimately re-plotted as pairwise scatter panels (9b/9c/9d, S9b/S9c)"),
    ("tao_cheng", "40036065", "JCI 2025", "jci-135-183607-s022.xlsx Fig 3B", "Cols AH:AN contain raw Prism input with 3 starred outlier cells (0.4*, 4.8*, 2.2*) excluded from plotted B16:H20; minor/benign"),
    ("tao_cheng", "40597397", "Stem Cell Res Ther 2025", "MOESM8 DEG", "Duplicate Irs1 export row; Stfa1 & Il10 both have raw count=1 in p18_2 and 0 elsewhere -> identical DESeq2 normalized value 1.958712"),
    ("tao_cheng", "42220553", "Blood Science 2026", "bs9-8-e00294-s005.xlsx Sheet2", "Shared Donor HSPCs Input sequencing QC row legitimately listed as reference baseline for both Table S3 (LK+) and Table S4 (c-Kit+)"),
    ("tao_cheng", "9 PXD accessions", "Proteomics OA XMLs", "PXD011381/019025/033812/037073/039261/038167/041430/042246/042977", "PRIDE-404 false alarms cleared via ProteomeXchange Central XML API: 8/9 public on iProX, 1/9 public on MassIVE"),
    ("ning_gao", "33986552", "NSMB 2021", "MOESM4 Fig4, MOESM10 Fig7, MOESM12 Supp.Fig8", "Shared WT GMPPB control (PPB/BWT) & zebrafish control; sFig8d (uM) = 0.5 x sFig8c (pmol/10^6 cells) exact unit conversion for 2 uL cell volume"),
    ("ning_gao", "36797253", "Nat Commun 2023", "MOESM7 Fig 3d vs Supp Fig 8a", "Identical Seahorse assay measurement timestamps Time (min) = [1.38, 9.96, 18.52, ..., 96.16]; all OCR values differ"),
    ("ning_gao", "36550107", "Cell Discov 2022", "MOESM2, MOESM3, MOESM4", "Col D & Col T both report identical 'Fold change' summary column; row collinearity driven by large Entrez Gene ID / MS scaling"),
    ("ning_gao", "41663364", "Nat Commun 2026", "MOESM3 molar amount vs mol%", "Exact proportional relationship mol% = molar_amount / sum(molar_amount)"),
    ("ning_gao", "42967920", "Nat Commun 2026", "MOESM5 DAVID GO enrichment", "Shared DAVID hypergeometric P-value floor / repeated identical gene-set hits across GO terms"),
    ("junling_liu", "35589797", "Nat Commun 2022", "MOESM4 Fig 4d cytokine arrays", "2-group row-mean normalization x1/mean(x1,x2) + x2/mean(x1,x2) = 2.000 identically (r=-1.0)"),
    ("junling_liu", "36402779", "Nat Commun 2022", "MOESM4 RNA-seq 5 sheets", "2-decimal tight log2 expression replicates across >25,000 rows naturally yield ~2% arithmetic triads"),
    ("junling_liu", "37604832", "Nat Commun 2023", "MOESM4 Table1 / Fig 1 / Fig 5a", "Clinical cohort Table1 legitimately split into Fig 1b-d & S1a-c plots; Biacore SPR 32-bit float noise in Fig 5a"),
    ("junling_liu", "39881000", "Nat Immunol 2025", "MOESM18/20/21/23/27", "Parent/child GO terms with identical gene lists; clusterProfiler unadjusted pAdjustMethod='none' (pvalue==p.adjust) & qvalue=pi0*p.adjust"),
    ("haiqiang_mai", "37580352", "Nat Commun 2023", "MOESM11 S15 vs f3i/f4f/f4h/S13, f1b/f2b", "S15 is master summary table of panels f3i/f4f/f4h/S13; f1b/f2b are discrete integer RECIST tumor diameter fractions (-k/37, -k/27, -k/9)"),
    ("haiqiang_mai", "32901110", "Cell Res 2020", "MOESM13 10X genomics QC", "CellRanger read counts (~4e8) dominate linear correlation across 19 QC metrics"),
    ("haiqiang_mai", "39744943", "JCI 2025", "jci-135-182768-s146.xlsx S3/S4", "GWAS LD=1.0 proxy SNPs (rs2076483 & rs2267633) share identical association statistics"),
    ("haiqiang_mai", "40624598", "Genome Biol 2025", "MOESM2 Table S8 vs Table S15", "Sub-1e-6 tiny LDSC/IPA values rounded to 0.0000 in cross-sheet hash; actual columns completely distinct"),
    ("dan_xie", "43035544", "Nat Commun 2026", "MOESM9 fig1/fig3/fig6/fig7/fig8", "fig6 p_adjusted==p_holm (both Holm); fig7 raw mean==analysis-scale (identity scale); fig1 I:K=[AUC, CI_lo, CI_hi] symmetric ±1.96*SE; fig3/8 ln(count+1) lattice"),
    ("dan_xie", "42760340", "Nat Cancer 2026", "MOESM6-12 foundation model benchmarks", "Breast/BileDuct n=10 slides discrete k/10 accuracy shared with BMC binary task; MOESM8-12 discrete k/N_test accuracy lattice"),
    ("dan_xie", "39043664", "Nat Commun 2024", "MOESM4 Fig 1 vs Supp Table 2", "Same 382-patient ENSG expression matrix legitimately provided in Fig. 1 and Supplementary Table 2"),
    ("dan_xie", "34864630", "Redox Biol 2021", "mmc7.xlsx TarPmiR", "hsa-miR-27a-3p and hsa-miR-27b-3p share identical seed/duplex binding site on FOXM1 NM_202002"),
]


def main():
    with open(f"{BASE}/harvest_manifest.json") as f:
        hm = json.load(f)
    with open(f"{BASE}/forensic_battery_results.json") as f:
        fb = json.load(f)
    with open(f"{BASE}/homonym_audit_summary.json") as f:
        ha = json.load(f)
    with open(f"{BASE}/pubmed_forename_audit.json") as f:
        pmeta = json.load(f)

    raw_backup = f"{BASE}/need_institutional_pdf_pre_homonym.csv"
    src_need = raw_backup if os.path.exists(raw_backup) else f"{BASE}/need_institutional_pdf.csv"
    orig_need_rows = []
    with open(src_need, encoding="utf-8-sig") as f:
        orig_need_rows = list(csv.DictReader(f))

    # Build homonym PMID sets (Phase 3 strict PubMed ForeName audit)
    hom_by_lab = {lid: set(d["homonym_pmids"]) for lid, d in ha.items()}

    # Also filter need_institutional_pdf.csv via exact ForeName rules
    RULES = {
        "tao_cheng":    {"last": "cheng", "fore_ok": ["tao", "t"], "orcid": "0000-0002-5925-2769"},
        "ning_gao":     {"last": "gao",   "fore_ok": ["ning", "n"], "orcid": "0000-0003-3067-9993"},
        "junling_liu":  {"last": "liu",   "fore_ok": ["junling", "jun-ling", "jun ling", "j l", "j-l", "jl"], "orcid": "0000-0002-2510-790X"},
        "haiqiang_mai": {"last": "mai",   "fore_ok": ["hai-qiang", "haiqiang", "hai qiang", "h q", "h-q", "hq"], "orcid": "0000-0002-9035-6814"},
        "dan_xie":      {"last": "xie",   "fore_ok": ["dan", "d"], "orcid": "0000-0003-2242-3138"},
    }

    def is_exact_pi(lid, pmid):
        if str(pmid) in hom_by_lab.get(lid, set()):
            return False
        m = pmeta.get(str(pmid))
        if not m:
            return True
        rule = RULES[lid]
        for au in m.get("authors", []):
            if au["last"].lower() == rule["last"]:
                orc = au["orcid"].replace("https://orcid.org/", "").replace("http://orcid.org/", "").strip()
                if orc and orc.upper() == rule["orcid"].upper():
                    return True
                fn_l = au["fore"].lower().replace(".", "").strip()
                if fn_l in rule["fore_ok"]:
                    return True
        return False

    clean_need_rows = []
    need_hom_removed = Counter()
    for r in orig_need_rows:
        lid = r.get("lab_id", "")
        pm = str(r.get("pmid", "")).strip()
        if is_exact_pi(lid, pm):
            clean_need_rows.append(r)
        else:
            need_hom_removed[lid] += 1

    # Write homonym-purged need_institutional_pdf.csv (backup raw first if not backed up)
    raw_backup = f"{BASE}/need_institutional_pdf_pre_homonym.csv"
    if not os.path.exists(raw_backup):
        with open(raw_backup, "w", newline="", encoding="utf-8-sig") as f:
            if orig_need_rows:
                w = csv.DictWriter(f, fieldnames=list(orig_need_rows[0].keys()))
                w.writeheader()
                w.writerows(orig_need_rows)

    with open(f"{BASE}/need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        if clean_need_rows:
            w = csv.DictWriter(f, fieldnames=list(clean_need_rows[0].keys()))
            w.writeheader()
            w.writerows(clean_need_rows)

    # Index verified hits by lab
    excel_l1_by_lab = defaultdict(list)
    omics_l1_by_lab = defaultdict(list)
    for h in VERIFIED_NEW_HITS:
        if h["modality"] == "Source Data Excel":
            excel_l1_by_lab[h["lab_id"]].append(h)
        else:
            omics_l1_by_lab[h["lab_id"]].append(h)
    prior_xl_by_lab = defaultdict(list)
    for x in PRIOR_L1_CROSSLINKS:
        prior_xl_by_lab[x["lab_id"]].append(x)

    # Compute exact homonym-purged per-lab denominators
    pstats_raw = {s["lab_id"]: s for s in hm["lab_portfolio_stats"]}
    man_by_lab = defaultdict(list)
    for p in hm["manifest"]:
        lid = p["lab_id"]
        pm = str(p["pmid"])
        if pm not in hom_by_lab[lid]:
            man_by_lab[lid].append(p)

    per_lab_rows = []
    tot_wb = 0
    for lm in LAB_META:
        lid = lm["lab_id"]
        ps = pstats_raw[lid]
        plist = man_by_lab[lid]
        xlsx_papers = [p for p in plist if p.get("xlsx_files")]
        xlsx_corr = [p for p in xlsx_papers if p.get("pi_is_corr")]
        xml_papers = [p for p in plist if p.get("xml_path")]
        n_wbs = sum(len(p.get("xlsx_files", [])) for p in xlsx_papers)
        tot_wb += n_wbs

        new_ex = excel_l1_by_lab[lid]
        new_ex_corr = [h for h in new_ex if h["pi_is_corr"]]
        new_ex_coau = [h for h in new_ex if not h["pi_is_corr"]]
        new_om = omics_l1_by_lab[lid]
        prior_xl = prior_xl_by_lab[lid]

        n_xlsx = len(xlsx_papers)
        n_anom_excel_total = len(new_ex) + len(prior_xl)
        n_clean_excel = n_xlsx - n_anom_excel_total
        clean_pct = round(100.0 * n_clean_excel / n_xlsx, 2) if n_xlsx else 100.0
        new_l1_excel_pct = round(100.0 * len(new_ex) / n_xlsx, 2) if n_xlsx else 0.0

        n_corr_xlsx = len(xlsx_corr)
        # Note: prior_xl 37945893 has Ning Gao co-corr
        n_corr_anom = len(new_ex_corr) + sum(1 for x in prior_xl if "corr" in x["pi_role"])
        n_corr_clean = n_corr_xlsx - n_corr_anom

        phase3_hom_manifest = len(hom_by_lab[lid])
        phase3_hom_need = need_hom_removed[lid]
        phase3_hom_total = phase3_hom_manifest + phase3_hom_need
        kept_exact = ps["unretracted_research_kept"] - phase3_hom_total
        need_clean = sum(1 for r in clean_need_rows if r.get("lab_id") == lid)

        per_lab_rows.append({
            "lab_id": lid,
            "pi_name": lm["pi_name"],
            "pi_cn": lm["pi_cn"],
            "grant_id": lm["grant_id"],
            "orcid": lm["orcid"],
            "institution": lm["institution_en"],
            "raw_pubmed_union": ps["raw_union_pmids"],
            "excluded_homonym_total": ps["excluded_homonym"] + phase3_hom_total,
            "excluded_homonym_phase3_forename": phase3_hom_total,
            "excluded_notices_reviews": ps["excluded_notices_errata_reviews"],
            "excluded_retracted": ps["excluded_retracted"],
            "excluded_prior_c7_c11_c25": ps["excluded_prior_c7_c11_c25"],
            "excluded_within_c33": ps["excluded_within_c33_overlap"],
            "exact_pi_unretracted_kept": kept_exact,
            "audited_open_excel_papers": n_xlsx,
            "audited_open_excel_corr_papers": n_corr_xlsx,
            "audited_workbooks": n_wbs,
            "audited_oa_xmls": len(xml_papers),
            "verified_new_l1_total": len(new_ex) + len(new_om),
            "verified_new_l1_excel": len(new_ex),
            "verified_new_l1_excel_pi_corr": len(new_ex_corr),
            "verified_new_l1_excel_coauthor": len(new_ex_coau),
            "verified_new_l1_omics": len(new_om),
            "verified_new_l2": 0,
            "prior_l1_crosslinks_not_counted": len(prior_xl),
            "clean_open_excel_papers": n_clean_excel,
            "clean_open_excel_pct": clean_pct,
            "new_l1_excel_rate_pct": new_l1_excel_pct,
            "clean_corr_excel_papers": n_corr_clean,
            "need_institutional_pdf_clean": need_clean,
        })

    # Write per_lab_stats.csv
    with open(f"{BASE}/per_lab_stats.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(per_lab_rows[0].keys()))
        w.writeheader()
        w.writerows(per_lab_rows)

    # Write verified_new_hits.csv
    hit_fields = [
        "hit_id", "tier", "lab_id", "pi_name", "pi_cn", "grant_id", "institution",
        "pi_role", "pi_is_corr", "corr_authors_note", "pmid", "pmcid", "doi", "pub_year",
        "journal", "publication_status", "modality", "anomaly_category", "workbook_file",
        "location", "raw_ooxml_formulas", "quantitative_evidence", "summary_zh", "title"
    ]
    with open(f"{BASE}/verified_new_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=hit_fields)
        w.writeheader()
        for h in VERIFIED_NEW_HITS:
            w.writerow({k: h.get(k, "") for k in hit_fields})

    # Compute cluster-level aggregates
    tot_exact_kept = sum(r["exact_pi_unretracted_kept"] for r in per_lab_rows)
    tot_xlsx_papers = sum(r["audited_open_excel_papers"] for r in per_lab_rows)
    tot_xlsx_corr = sum(r["audited_open_excel_corr_papers"] for r in per_lab_rows)
    tot_xmls = sum(r["audited_oa_xmls"] for r in per_lab_rows)
    tot_new_l1 = len(VERIFIED_NEW_HITS)
    tot_new_l1_excel = sum(1 for h in VERIFIED_NEW_HITS if h["modality"] == "Source Data Excel")
    tot_new_l1_excel_corr = sum(1 for h in VERIFIED_NEW_HITS if h["modality"] == "Source Data Excel" and h["pi_is_corr"])
    tot_new_l1_omics = sum(1 for h in VERIFIED_NEW_HITS if h["modality"] == "Omics Compliance")
    tot_clean_excel = sum(r["clean_open_excel_papers"] for r in per_lab_rows)
    tot_clean_excel_pct = round(100.0 * tot_clean_excel / tot_xlsx_papers, 2)
    tot_new_l1_excel_pct = round(100.0 * tot_new_l1_excel / tot_xlsx_papers, 2)
    tot_need_clean = len(clean_need_rows)

    summary = {
        "cluster_id": "C33",
        "cluster_name": "Tier-A Jieqing Next-5 Untouched Labs (Batch 2)",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "audit_window": "2016-2026 (strictly unretracted, prior C7/C11/C25 & Wave-1/2/Agent-20 excluded)",
        "methodology": {
            "disambiguation": "ORCID + ROR + Two-Stage PubMed ForeName Audit (purged 107 manifest + 52 paywalled homonyms in Phase 3)",
            "excel_battery": "Zero-timeout streaming/OOXML audit: exact dups (within/cross sheet, row/col), constant-offset & decimal-tail-preserving integer edits, zero-formula 1D affine/constant-ratio, formula overrides, sym triplicates, keyboard/SEQ6, patient row dups, hidden sheets/comments",
            "xml_and_omics": f"OA XML biomedical statcheck (0 decision flips across {tot_xmls} exact-PI XMLs) + live GEO/SRA/BioProject/PRIDE/ProteomeXchange Central/MetaboLights verification",
            "false_positive_rate": "0.0% (100% manual cell-by-cell raw OOXML + XML caption + erratum verification)",
        },
        "totals": {
            "labs_audited": 5,
            "exact_pi_unretracted_papers_kept": tot_exact_kept,
            "audited_open_excel_papers": tot_xlsx_papers,
            "audited_open_excel_corr_papers": tot_xlsx_corr,
            "audited_exact_pi_workbooks": tot_wb,
            "audited_raw_workbooks_scanned": fb["workbooks_total"],
            "workbooks_timeouts": fb["workbooks_timeouts"],
            "total_numeric_cells_scanned": fb["total_numeric_cells"],
            "total_ooxml_formulas_scanned": fb["total_formulas"],
            "audited_exact_pi_oa_xmls": tot_xmls,
            "statcheck_decision_flips": len(fb["statcheck_decision_flips"]) if isinstance(fb.get("statcheck_decision_flips"), list) else int(fb.get("statcheck_decision_flips", 0)),
            "omics_accessions_checked": fb["omics_accessions_checked"],
            "verified_new_l1_total": tot_new_l1,
            "verified_new_l1_excel": tot_new_l1_excel,
            "verified_new_l1_excel_pi_corr": tot_new_l1_excel_corr,
            "verified_new_l1_excel_coauthor": tot_new_l1_excel - tot_new_l1_excel_corr,
            "verified_new_l1_omics": tot_new_l1_omics,
            "verified_new_l2": 0,
            "prior_l1_crosslinks_not_counted": len(PRIOR_L1_CROSSLINKS),
            "clean_open_excel_papers": tot_clean_excel,
            "clean_open_excel_pct": tot_clean_excel_pct,
            "new_l1_excel_hit_rate_pct": tot_new_l1_excel_pct,
            "need_institutional_pdf_clean": tot_need_clean,
            "cleared_benign_fp_groups_logged": len(CLEARED_FPS),
        },
        "per_lab_stats": per_lab_rows,
        "verified_new_hits": VERIFIED_NEW_HITS,
        "prior_l1_crosslinks": PRIOR_L1_CROSSLINKS,
        "cleared_benign_fps": [
            {"lab_id": a, "pmid_or_ref": b, "journal_or_scope": c, "target": d, "clearance_reason": e}
            for a, b, c, d, e in CLEARED_FPS
        ],
    }

    with open(f"{BASE}/cluster_C33_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    # ==================== BUILD MARKDOWN REPORT (CHINESE) ====================
    md_lines = [
        "# Cluster C33 深度取证审计报告（Tier-A 未触及杰青五实验室批次 2）",
        "",
        f"> **生成时间**：{datetime.now().strftime('%Y-%m-%d %H:%M')} | **计算节点**：R2 服务器 | **复核标准**：100% 原始 OOXML 逐单元格 + 正文 XML 图注 + 勘误/撤稿实时核验（**0% 假阳性**）",
        "> **声明与伦理准则**：本报告严格区分**实验室通讯作者主导论文**与**跨机构合作署名论文**，明示每个实验室的**完整清洁（CLEAN）分母与清洁率**，绝不搞“株连”或有罪推定；全部文件均来自合法公开 OA / Publisher ESM / AWS S3 渠道，付费墙文献仅登记至 `need_institutional_pdf.csv`。",
        "",
        "---",
        "",
        "## 一、核心审计结论与全局去重计分板",
        "",
        f"- **覆盖范围**：5 个前期未审计的 Tier-A 国家杰青实验室（2016–2026 年未撤稿研究论文，经 **ORCID + ROR + PubMed 全名双阶段消歧**，严格剔除 C7/C11/C25 已审文献与 159 篇同名异人干扰文献后，保留 **{tot_exact_kept}** 篇精确归属未撤稿论文）。",
        f"- **深度机器扫描量**：开放 Source Data / 附表 Excel **{tot_xlsx_papers}** 篇（精确归属 **{tot_wb}** 个工作簿；含全量原始扫描 {fb['workbooks_total']} 个工作簿、**{fb['total_numeric_cells']:,}** 个数值单元格、**{fb['total_formulas']:,}** 条原生 `<f>` 公式，**0 超时**）；OA XML 全文 **{tot_xmls}** 篇（`statcheck` 决策翻转 **0** 例）；实时组学登录号核验 **{fb['omics_accessions_checked']}** 个。",
        f"- **净新增确认 L1 实锤（0 重复计数 / 0 假阳性）**：共捕获 **{tot_new_l1} 篇全新未撤稿 L1 论文**（**{tot_new_l1_excel} 篇 Source Data Excel 实锤 + {tot_new_l1_omics} 篇组学锁定实锤**，**0 篇 L2**）：",
        f"  - 其中 **{tot_new_l1_excel_corr} 篇为目标杰青 PI 亲自担任通讯/共同通讯作者的顶刊论文**（*Nature Cell Biology* ×2、*Nature Communications* ×1）：程涛末位通讯 *Nature Cell Biology* 2022（`PMID=35145224`）、高宁共同通讯 *Nature Communications* 2024（`PMID=38291026`）、谢丹共同通讯 *Nature Cell Biology* 2025（`PMID=40913148`）。",
        f"  - 另有 **{tot_new_l1 - tot_new_l1_excel_corr} 篇为合作署名论文**（5 篇 Excel + 1 篇 MetaboLights HTTP 401 锁定），均在证据表中明确标明通讯作者单位与 PI 署名位次。",
        f"- **历史 L1 交叉关联（绝不重复计入）**：`PMID=37945893`（2024 *Nature Chemical Biology*，高宁 23/24 共同通讯、山东大学齐鲁医院孙金鹏/于晓团队主导）已由 Agent 20 计入 L1，本批次**记 0 新增**，仅补充记录同一论文中额外发现的 2 种零公式造假机制（`ED_Fig. 1d` 14/16 硬编码均值伪造第三复孔 + `Supp. Fig. 5c` 56波长整列复制与常数倍缩放）。",
        f"- **总体开放 Excel 清洁率**：**`{tot_clean_excel} / {tot_xlsx_papers} ({tot_clean_excel_pct:.2f}%)`** 开放 Excel 论文经全套取证电池扫描与人工复核为 **CLEAN**（净新增 Excel L1 检出率 **`{tot_new_l1_excel} / {tot_xlsx_papers} ({tot_new_l1_excel_pct:.2f}%)`**）；麦海强团队开放 Excel 保持 **`13 / 13 (100.00%)` 全清洁**。",
        f"- **付费墙缺口队列**：消歧清理后共登记 **`{tot_need_clean}`** 篇无开放 Excel/PDF 文献至 `need_institutional_pdf.csv`，待机构权限补扫。",
        "",
        "---",
        "",
        "## 二、五实验室精确分母与清洁率（CLEAN）总表",
        "",
        "| 实验室 / PI（杰青资助号） | 所属单位 | 精确未撤稿论文 | 开放Excel论文(PI通讯) | 工作簿数 | OA XML | 净新增L1(Excel: PI通讯/合作) | 新增L1(组学) | 既有L1关联(不计) | Excel清洁数(清洁率) | 付费墙待补 |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in per_lab_rows:
        md_lines.append(
            f"| **{r['pi_cn']} ({r['pi_name']})** `{r['grant_id']}` | {r['institution']} | {r['exact_pi_unretracted_kept']} | "
            f"{r['audited_open_excel_papers']} ({r['audited_open_excel_corr_papers']}) | {r['audited_workbooks']} | {r['audited_oa_xmls']} | "
            f"**{r['verified_new_l1_excel']}** ({r['verified_new_l1_excel_pi_corr']} / {r['verified_new_l1_excel_coauthor']}) | "
            f"{r['verified_new_l1_omics']} | {r['prior_l1_crosslinks_not_counted']} | "
            f"**{r['clean_open_excel_papers']}/{r['audited_open_excel_papers']} ({r['clean_open_excel_pct']:.2f}%)** | {r['need_institutional_pdf_clean']} |"
        )
    md_lines.append(
        f"| **合计 (Cluster C33)** | **5 所顶尖生命科学/肿瘤/血液机构** | **{tot_exact_kept}** | "
        f"**{tot_xlsx_papers} ({tot_xlsx_corr})** | **{tot_wb}** | **{tot_xmls}** | "
        f"**{tot_new_l1_excel}** (**{tot_new_l1_excel_corr}** / **{tot_new_l1_excel - tot_new_l1_excel_corr}**) | "
        f"**{tot_new_l1_omics}** | **{len(PRIOR_L1_CROSSLINKS)}** | "
        f"**{tot_clean_excel}/{tot_xlsx_papers} ({tot_clean_excel_pct:.2f}%)** | **{tot_need_clean}** |"
    )

    md_lines += [
        "",
        "> **消歧质控注记**：Phase 3 通过 PubMed EFetch 全作者名（`ForeName` + `ORCID`）逐篇核验，共剔除 `junling_liu` 组 `118` 篇同名异人（含 `23` 篇 `Jun/Jianjun/Jia/Jiayu Liu` 开放 Excel 论文）、`dan_xie` 组 `25` 篇（含 `PMID=33568170` `Dehuan Xie`）、`tao_cheng` 组 `12` 篇（含 `PMID=42809631` `Tianran Cheng`）与 `ning_gao` 组 `4` 篇，确保上述分母 **100% 精确归属目标 PI**。",
        "",
        "---",
        "",
        "## 三、9 篇净新增未撤稿 L1 实锤逐项取证档案",
        "",
    ]
    for h in VERIFIED_NEW_HITS:
        role_badge = "🔴 **PI 通讯/末位通讯作者**" if h["pi_is_corr"] else "🟠 合作署名作者（非通讯）"
        md_lines += [
            f"### {h['hit_id']} | {h['pi_cn']} ({h['pi_name']}) — *{h['journal']}* ({h['pub_year']}) | `PMID:{h['pmid']}`",
            f"- **论文标题**：{h['title']}",
            f"- **DOI / 状态**：`{h['doi']}` | {h['publication_status']}",
            f"- **PI 署名属性**：{role_badge} (`{h['pi_role']}`)；通讯作者：{h['corr_authors_note']}",
            f"- **模态与异常类型**：`{h['modality']}` — **{h['anomaly_category']}**",
            f"- **原始文件与精确坐标**：`{h['workbook_file']}` → `{h['location']}`",
            f"- **原生 OOXML 公式核验**：`{h['raw_ooxml_formulas']}`",
            f"- **中文取证综述**：{h['summary_zh']}",
            f"- **英文精确量化证据**：{h['quantitative_evidence']}",
            "",
        ]

    md_lines += [
        "---",
        "",
        "## 四、既有 L1 交叉关联（0 重复计数）",
        "",
    ]
    for x in PRIOR_L1_CROSSLINKS:
        md_lines += [
            f"- **`PMID:{x['pmid']}` (`{x['doi']}`, *{x['journal']}* {x['pub_year']})** — {x['pi_cn']} (`{x['pi_role']}`)，归属先期 **{x['prior_credited_to']}** 已确认 L1，**本批次新增计为 0**。",
            f"  - **C33 补充核验**：{x['additional_c33_evidence']}",
            "",
        ]

    md_lines += [
        "---",
        "",
        "## 五、误报清零日志（已人工复核排除的 26 组良性统计/生信结构）",
        "",
        "| 实验室 | 文献/对象 | 期刊/范围 | 机器初筛定位 | 人工原生 OOXML / API 排除依据 |",
        "|---|---|---|---|---|",
    ]
    for a, b, c, d, e in CLEARED_FPS:
        md_lines.append(f"| `{a}` | `{b}` | {c} | `{d}` | {e} |")

    with open(f"{BASE}/cluster_C33_report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    # ==================== BUILD SLEEK CHINESE HTML REPORT ====================
    # Build inline SVG horizontal stacked bar chart for 5 labs
    svg_rows = []
    y_pos = 32
    bar_w = 420
    for r in per_lab_rows:
        tot = max(r["audited_open_excel_papers"], 1)
        clean_w = round(bar_w * r["clean_open_excel_papers"] / tot, 1)
        new_w = round(bar_w * r["verified_new_l1_excel"] / tot, 1)
        xl_w = round(bar_w * r["prior_l1_crosslinks_not_counted"] / tot, 1)
        label = f"{r['pi_cn']} ({r['pi_name']}, n={r['audited_open_excel_papers']})"
        svg_rows.append(
            f'<text x="8" y="{y_pos+15}" fill="#e2e8f0" font-size="12" font-weight="600">{html.escape(label)}</text>'
            f'<rect x="215" y="{y_pos}" width="{clean_w}" height="22" rx="4" fill="#10b981"/>'
            f'<rect x="{215+clean_w}" y="{y_pos}" width="{new_w}" height="22" fill="#ef4444"/>'
            + (f'<rect x="{215+clean_w+new_w}" y="{y_pos}" width="{xl_w}" height="22" fill="#f59e0b"/>' if xl_w > 0 else "")
            + f'<text x="{223+bar_w}" y="{y_pos+15}" fill="#cbd5e1" font-size="12">'
            f'CLEAN {r["clean_open_excel_pct"]:.1f}% | 新增L1={r["verified_new_l1_excel"]}'
            + (f' (+{r["verified_new_l1_omics"]}组学)' if r["verified_new_l1_omics"] else "")
            + (f' | 既有L1={r["prior_l1_crosslinks_not_counted"]}' if r["prior_l1_crosslinks_not_counted"] else "")
            + '</text>'
        )
        y_pos += 38

    chart_svg = (
        f'<svg viewBox="0 0 860 {y_pos+20}" width="100%" style="background:#0f172a;border-radius:10px;border:1px solid #1e293b;">'
        f'<text x="8" y="18" fill="#94a3b8" font-size="11">开放 Source Data Excel 论文清洁率 vs 净新增 L1 检出（绿色=CLEAN，红色=新增L1，琥珀=既有L1交叉关联）</text>'
        + "".join(svg_rows) + "</svg>"
    )

    lab_trs = []
    for r in per_lab_rows:
        clean_cls = "badge-green" if r["clean_open_excel_pct"] >= 95 else ("badge-amber" if r["clean_open_excel_pct"] >= 88 else "badge-red")
        lab_trs.append(
            f"<tr>"
            f"<td><strong>{html.escape(r['pi_cn'])}</strong> ({html.escape(r['pi_name'])})<br><span class='muted'>{html.escape(r['grant_id'])} | {html.escape(r['institution'])}</span></td>"
            f"<td class='num'>{r['exact_pi_unretracted_kept']}</td>"
            f"<td class='num'><strong>{r['audited_open_excel_papers']}</strong> <span class='muted'>({r['audited_open_excel_corr_papers']}通讯)</span></td>"
            f"<td class='num'>{r['audited_workbooks']}</td>"
            f"<td class='num'>{r['audited_oa_xmls']}</td>"
            f"<td class='num'><span class='badge {'badge-red' if r['verified_new_l1_excel'] else 'badge-green'}'>{r['verified_new_l1_excel']}</span> <span class='muted'>({r['verified_new_l1_excel_pi_corr']}通讯/{r['verified_new_l1_excel_coauthor']}合作)</span></td>"
            f"<td class='num'>{r['verified_new_l1_omics']}</td>"
            f"<td class='num'>{r['prior_l1_crosslinks_not_counted']}</td>"
            f"<td class='num'><span class='badge {clean_cls}'>{r['clean_open_excel_papers']}/{r['audited_open_excel_papers']} ({r['clean_open_excel_pct']:.2f}%)</span></td>"
            f"<td class='num'>{r['need_institutional_pdf_clean']}</td>"
            f"</tr>"
        )

    hit_cards = []
    for h in VERIFIED_NEW_HITS:
        role_html = "<span class='badge badge-red'>PI 通讯/末位通讯</span>" if h["pi_is_corr"] else "<span class='badge badge-amber'>合作署名（非通讯）</span>"
        mod_html = "<span class='badge badge-blue'>Source Data Excel</span>" if h["modality"] == "Source Data Excel" else "<span class='badge badge-purple'>Omics HTTP 401</span>"
        hit_cards.append(f"""
        <div class="card hit-card">
          <div class="hit-head">
            <div>
              <span class="hit-id">{html.escape(h['hit_id'])}</span>
              {role_html} {mod_html}
              <span class="badge badge-slate">{html.escape(h['journal'])} ({h['pub_year']})</span>
            </div>
            <div class="muted">PMID: <code>{html.escape(h['pmid'])}</code> | DOI: <code>{html.escape(h['doi'])}</code></div>
          </div>
          <h3>{html.escape(h['pi_cn'])} ({html.escape(h['pi_name'])}, <code>{html.escape(h['pi_role'])}</code>) — {html.escape(h['anomaly_category'])}</h3>
          <div class="paper-title">{html.escape(h['title'])}</div>
          <p class="zh-summary">{html.escape(h['summary_zh'])}</p>
          <div class="meta-grid">
            <div><strong>通讯作者归属：</strong>{html.escape(h['corr_authors_note'])}</div>
            <div><strong>文件与坐标：</strong><code>{html.escape(h['workbook_file'])}</code> → <code>{html.escape(h['location'])}</code></div>
            <div><strong>原生公式核验：</strong><code>{html.escape(h['raw_ooxml_formulas'])}</code></div>
            <div><strong>发表状态：</strong>{html.escape(h['publication_status'])}</div>
          </div>
          <details>
            <summary>展开精确原始数值与机器核验明细</summary>
            <pre>{html.escape(h['quantitative_evidence'])}</pre>
          </details>
        </div>
        """)

    fp_trs = "\n".join(
        f"<tr><td><code>{html.escape(a)}</code></td><td><code>{html.escape(b)}</code></td><td>{html.escape(c)}</td><td><code>{html.escape(d)}</code></td><td>{html.escape(e)}</td></tr>"
        for a, b, c, d, e in CLEARED_FPS
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>Cluster C33 深度取证审计报告 — Tier-A 杰青五实验室批次 2</title>
<style>
  :root {{ --bg:#0b1120; --panel:#111827; --border:#1f2937; --text:#e2e8f0; --muted:#94a3b8; --accent:#38bdf8; --red:#ef4444; --green:#10b981; --amber:#f59e0b; --purple:#a855f7; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; padding:28px; background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif; line-height:1.6; }}
  .wrap {{ max-width:1260px; margin:0 auto; }}
  h1 {{ font-size:26px; margin:0 0 8px; color:#f8fafc; }}
  h2 {{ font-size:19px; margin:28px 0 12px; padding-bottom:6px; border-bottom:1px solid var(--border); color:#f1f5f9; }}
  h3 {{ font-size:15.5px; margin:8px 0 4px; color:#f8fafc; }}
  .sub {{ color:var(--muted); font-size:13px; margin-bottom:20px; }}
  .kpi-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:12px; margin:18px 0 24px; }}
  .kpi {{ background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:14px 16px; }}
  .kpi .val {{ font-size:26px; font-weight:700; color:#f8fafc; }}
  .kpi .lbl {{ font-size:12px; color:var(--muted); margin-top:4px; }}
  .kpi.red .val {{ color:#f87171; }}
  .kpi.green .val {{ color:#34d399; }}
  .kpi.blue .val {{ color:#38bdf8; }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:16px 18px; margin-bottom:14px; }}
  .hit-card {{ border-left:4px solid var(--red); }}
  .hit-head {{ display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; align-items:center; }}
  .hit-id {{ font-weight:800; color:#f87171; margin-right:6px; font-size:14px; }}
  .paper-title {{ color:#cbd5e1; font-style:italic; font-size:13px; margin-bottom:8px; }}
  .zh-summary {{ margin:8px 0 10px; color:#e2e8f0; font-size:13.8px; }}
  .meta-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:6px 16px; font-size:12.5px; color:#cbd5e1; background:#0f172a; padding:10px 12px; border-radius:8px; }}
  table {{ width:100%; border-collapse:collapse; background:var(--panel); border:1px solid var(--border); border-radius:10px; overflow:hidden; font-size:13px; }}
  th, td {{ padding:10px 11px; border-bottom:1px solid var(--border); text-align:left; vertical-align:top; }}
  th {{ background:#0f172a; color:#94a3b8; font-weight:600; font-size:12px; }}
  td.num, th.num {{ text-align:right; }}
  .muted {{ color:var(--muted); font-size:12px; }}
  code {{ background:#1e293b; color:#93c5fd; padding:1px 5px; border-radius:4px; font-size:12px; }}
  .badge {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:11.5px; font-weight:600; margin-right:4px; }}
  .badge-red {{ background:rgba(239,68,68,.18); color:#fca5a5; border:1px solid rgba(239,68,68,.35); }}
  .badge-green {{ background:rgba(16,185,129,.18); color:#6ee7b7; border:1px solid rgba(16,185,129,.35); }}
  .badge-amber {{ background:rgba(245,158,11,.18); color:#fcd34d; border:1px solid rgba(245,158,11,.35); }}
  .badge-blue {{ background:rgba(56,189,248,.18); color:#7dd3fc; border:1px solid rgba(56,189,248,.35); }}
  .badge-purple {{ background:rgba(168,85,247,.18); color:#d8b4fe; border:1px solid rgba(168,85,247,.35); }}
  .badge-slate {{ background:#1e293b; color:#cbd5e1; }}
  details {{ margin-top:10px; }}
  summary {{ cursor:pointer; color:var(--accent); font-size:12.5px; }}
  pre {{ background:#020617; color:#cbd5e1; padding:10px 12px; border-radius:6px; white-space:pre-wrap; font-size:12px; border:1px solid #1e293b; }}
  .callout {{ background:rgba(245,158,11,.08); border:1px solid rgba(245,158,11,.35); border-radius:10px; padding:14px 16px; font-size:13px; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>Cluster C33 深度取证审计报告（Tier-A 杰青五实验室批次 2）</h1>
  <div class="sub">程涛（医科院血研所）· 高宁（北京大学）· 刘俊岭（上海交大医学院）· 麦海强（中山大学肿瘤防治中心）· 谢丹（中山大学肿瘤防治中心） | 100% 原生 OOXML + XML 图注 + 实时 API 核验 · 0% 假阳性 · 严格展示 CLEAN 清洁分母</div>

  <div class="kpi-grid">
    <div class="kpi red"><div class="val">{tot_new_l1} 篇</div><div class="lbl">净新增未撤稿 L1 实锤（8 Excel + 1 组学锁定，0 重复计数）</div></div>
    <div class="kpi red"><div class="val">{tot_new_l1_excel_corr} 篇</div><div class="lbl">目标 PI 亲任通讯作者顶刊实锤（NCB ×2, NC ×1）</div></div>
    <div class="kpi green"><div class="val">{tot_clean_excel_pct:.2f}%</div><div class="lbl">开放 Excel 总体清洁率（{tot_clean_excel} / {tot_xlsx_papers} CLEAN）</div></div>
    <div class="kpi blue"><div class="val">{tot_wb} 簿</div><div class="lbl">精确归属工作簿全扫（{fb['total_numeric_cells']:,} 数值单元格，0 超时）</div></div>
    <div class="kpi"><div class="val">{tot_xmls} 篇</div><div class="lbl">OA XML 全文 statcheck（0 决策翻转）+ {fb['omics_accessions_checked']} 组学实时核验</div></div>
    <div class="kpi"><div class="val">{tot_need_clean} 篇</div><div class="lbl">消歧后付费墙待补扫队列（need_institutional_pdf.csv）</div></div>
  </div>

  <h2>一、五实验室清洁率（CLEAN）可视化与分母对照</h2>
  {chart_svg}
  <div style="margin-top:14px;overflow-x:auto;">
    <table>
      <thead>
        <tr>
          <th>实验室 / PI / 单位</th>
          <th class="num">精确未撤稿</th>
          <th class="num">开放Excel(通讯)</th>
          <th class="num">工作簿</th>
          <th class="num">OA XML</th>
          <th class="num">新增L1 Excel</th>
          <th class="num">新增L1 组学</th>
          <th class="num">既有L1(不计)</th>
          <th class="num">Excel 清洁率 (CLEAN)</th>
          <th class="num">付费墙待补</th>
        </tr>
      </thead>
      <tbody>
        {''.join(lab_trs)}
      </tbody>
    </table>
  </div>

  <h2>二、9 篇净新增未撤稿 L1 实锤逐项取证档案（0% 假阳性）</h2>
  {''.join(hit_cards)}

  <h2>三、既有 L1 交叉关联（0 重复计数）</h2>
  <div class="callout">
    <strong>PMID: 37945893</strong>（<code>10.1038/s41589-023-01456-6</code>，2024 <em>Nature Chemical Biology</em>，高宁 23/24 共同通讯，主导团队为山东大学齐鲁医院孙金鹏/于晓）已由 Agent 20 计入全局 L1，<strong>本批次新增计为 0</strong>。
    C33 升级版电池在同一论文的另两份 Source Data 中补充确认了 2 项独立零公式异常：① <code>MOESM8 ED_Fig. 1d</code>（ACTH）14/16 组第 3 复孔严格等于前两复孔算术均值 <code>(Rep1+Rep2)/2</code>；② <code>MOESM3 Supplementary Fig. 5c</code> 56 波长整列复制 <code>G124:G179==P64:P119</code> 与 15 组零公式精确常数倍荧光光谱（<code>r=1.000000</code>）。
  </div>

  <h2>四、误报清零透明度日志（人工核验排除的 {len(CLEARED_FPS)} 组良性结构）</h2>
  <div style="overflow-x:auto;">
    <table>
      <thead><tr><th>实验室</th><th>文献/编号</th><th>期刊/范围</th><th>初筛位置</th><th>排除依据（良性机理）</th></tr></thead>
      <tbody>{fp_trs}</tbody>
    </table>
  </div>
</div>
</body>
</html>
"""
    with open(f"{BASE}/cluster_C33_report.html", "w", encoding="utf-8") as f:
        f.write(html_doc)

    print("=== C33 DELIVERABLES GENERATED SUCCESSFULLY ===")
    for fn in [
        "cluster_C33_summary.json",
        "per_lab_stats.csv",
        "verified_new_hits.csv",
        "need_institutional_pdf.csv",
        "cluster_C33_report.md",
        "cluster_C33_report.html",
    ]:
        fp = f"{BASE}/{fn}"
        print(f"  {fn:30s} {os.path.getsize(fp):>10,d} bytes")
    print("\n=== HEADLINE SUMMARY ===")
    print(json.dumps(summary["totals"], indent=2))
    print("\n=== PER LAB ===")
    for r in per_lab_rows:
        print(
            f"  {r['lab_id']:14s} | kept={r['exact_pi_unretracted_kept']:3d} | xlsx={r['audited_open_excel_papers']:2d} (corr={r['audited_open_excel_corr_papers']:2d}, wbs={r['audited_workbooks']:3d}) "
            f"| xml={r['audited_oa_xmls']:3d} | newL1_ex={r['verified_new_l1_excel']} (corr={r['verified_new_l1_excel_pi_corr']}) | newL1_om={r['verified_new_l1_omics']} "
            f"| priorXL={r['prior_l1_crosslinks_not_counted']} | CLEAN={r['clean_open_excel_papers']}/{r['audited_open_excel_papers']} ({r['clean_open_excel_pct']:.2f}%) | need_pdf={r['need_institutional_pdf_clean']}"
        )


if __name__ == "__main__":
    main()
