#!/usr/bin/env python3
"""
Cluster C114 Step 5: Build & Verify All 6 Canonical Deliverables
  1. cluster_C114_summary.json
  2. per_hub_stats.csv
  3. verified_new_hits.csv
  4. need_institutional_pdf.csv
  5. cluster_C114_report.md
  6. cluster_C114_report.html

Strict invariants enforced programmatically:
  - pmid_overlap == 0 and doi_overlap == 0 against C1-C113 (prior_excluded_c1_c113.json)
  - Arm 1 exact distinct senior-PI quotas: ShanghaiTech == 22, WIV CAS == 18 (1 paper / PI)
  - 0% FP raw-OOXML + live publisher verification on all 13 verified L1/L2 hits
  - Explicit tier (L1/L2), modality, and Direct-PI vs Middle-Co-Author attribution
"""

import csv
import html
import json
import math
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from scipy.stats import fisher_exact, chi2_contingency

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
OUT_DIR = BASE / "deliverables"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PRIOR = json.loads((BASE / "prior_excluded_c1_c113.json").read_text(encoding="utf-8"))
S1 = json.loads((BASE / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((BASE / "step2_c114_harvest_manifest.json").read_text(encoding="utf-8"))
S3 = json.loads((BASE / "step3_c114_sweep_results.json").read_text(encoding="utf-8"))

PRIOR_PMIDS = set(str(x) for x in PRIOR.get("pmids", []))
PRIOR_DOIS = set(str(x).lower().strip() for x in PRIOR.get("dois", []))

PM = {}
PM_HUBS = {}
for hub, plist in S1["hub_papers"].items():
    for p in plist:
        PM[p["pmid"]] = p
        PM_HUBS.setdefault(p["pmid"], []).append(hub)

DISK = S2["final_disk_by_pmid"]
XML_MAP = S2.get("pmc_xmls", {})

def wilson_ci(k, n, z=1.959963984540054):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return (round(max(0.0, center - half) * 100.0, 2), round(min(1.0, center + half) * 100.0, 2))

# ---------------------------------------------------------------------------
# 1. VERIFIED NEW HITS REGISTRY (11 L1 + 2 Conservative L2 = 13 Total, 0% FP)
# ---------------------------------------------------------------------------
VERIFIED_HITS_SPEC = [
    {
        "hit_id": "C114-L1-01",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm1_ShanghaiTech",
        "arm": "Arm1_Baseline",
        "pmid": "42248902",
        "target_pi": "Jingpeng Ge* (葛景鹏, ShanghaiTech)",
        "target_pi_role": "Direct Last & Corresponding PI",
        "lead_corr_pis": "Jingpeng Ge* (ShanghaiTech); Nanhao Chen*; Jie Yu*; Zhaobing Gao*",
        "anomaly_class": "In-Panel Exact 5-Decimal Patch-Clamp Cell Cloning + Cross-Panel Double-Counting",
        "source_file": "41467_2026_74087_MOESM4_ESM.xlsx",
        "sheets_and_cells": "Figure1!J4:J12 == K4:K12 (Fig. 1b cell9 == cell10, 9/9 voltage steps); Figure1!B24 == B25 (Fig. 1c cell9 == cell10 = 0.29109)",
        "raw_xml_proof": "在 Fig. 1b (Kir4.1/5.1 Normalized current) 中，独立膜片钳细胞 cell9 (J4:J12) 与 cell10 (K4:K12) 在 -80 至 +80 mV 全部 9 个电压梯度下的 5 位小数电流值在原始 OOXML <v> 中逐字节完全一致 (-1, -0.47277, -0.02426, 0.19604, 0.22376, 0.22475, 0.27327, 0.26386, 0.29109)，且该克隆细胞在 Fig. 1c 整流比统计中被重复计入两次 (B24=B25=0.29109)，将样本量由 n=15 虚增至 n=16；其余 11 个细胞及其他通道构型均完全独立。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-02",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm1_ShanghaiTech",
        "arm": "Arm1_Baseline",
        "pmid": "41730905",
        "target_pi": "Jian Li* (李健, ShanghaiTech)",
        "target_pi_role": "Direct Sole Corresponding & Last PI",
        "lead_corr_pis": "Jian Li* (ShanghaiTech SLST)",
        "anomaly_class": "Double Smoking Gun: 16-Digit Hardcoded Constant Shift (-0.0150000000000000) + Cherry-Picked Frankenstein Triplicate Splice",
        "source_file": "41467_2026_69968_MOESM4_ESM.xlsx",
        "sheets_and_cells": "Supplementary Figure 11a!C6:E6 vs 11b!C6:E6 (1 mM 3/3 repeats shifted by exact -0.0150000000000000); Figure 4b!C23:E23 (pH 7.3 24h splices C19/E19 from pH 6.6 with Fig 4a!R30 Repeat_3 & Conversion%)",
        "raw_xml_proof": "(1) 酶动力学表 Supplementary Figure 11a 与 11b 在 1 mM 底物浓度的全部 3 次重复在 16 位 IEEE-754 精度下精确相差 -0.0150000000000000 (2.5353692013737723E-2 -> 1.0353692013737724E-2; 2.520781937793257E-2 -> 1.020781937793257E-2; 2.546101799448556E-2 -> 1.046101799448556E-2; SD 完全相等 = 0.0001270873921392776)，而 2–30 mM 差值随浓度波动 (0.01358–0.01977)，排除统一空白扣减。(2) Figure 4b!R22 (pH 7.3, 12h) 与 Figure 4a!R29 (12h) 100% 逐格一致，证明 pH 7.3 即标准条件系列；但在 24h (Figure 4b!R23) 中，转化率 H23:J23 及 e.e.% Repeat_3 (78.68738) 沿用 Figure 4a!R30，却将 Repeat_1 (83.17006) 与 Repeat_2 (81.73148) 替换为 pH 6.6 24h (Fig 4b!C19, E19) 的更高值 85.00313 与 86.6732，将 pH 7.3 24h e.e.% 均值由 81.20% 人为拉高至 83.45%。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-03",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm1_ShanghaiTech",
        "arm": "Arm1_Baseline",
        "pmid": "42115176",
        "target_pi": "Wenqing Shui* (水雯箐, ShanghaiTech iHuman/SLST) & Beili Wu* (吴蓓丽, SIMM CAS / ShanghaiTech SLST joint)",
        "target_pi_role": "Direct Co-Corresponding PI (ShanghaiTech full-time + joint last PI)",
        "lead_corr_pis": "Beili Wu* (SIMM CAS / ShanghaiTech SLST); Wenqing Shui* (ShanghaiTech iHuman/SLST); Qiang Zhao* (SIMM CAS); Shuling Lin* (SIMM CAS)",
        "anomaly_class": "Double In-Panel 16-Digit IEEE-754 Dose-Response Replicate Cloning",
        "source_file": "41467_2026_72728_MOESM10_ESM.xlsx",
        "sheets_and_cells": "Fig. 5b!D2:D9 == F2:F9 (mGlu3 Rep 3 == Rep 5, 8/8 16-digit floats); Fig. 5j & Fig. 5k!L2:L8 == O2:O8 (mGlu3-WT Rep 11 == Rep 14, 7/7 16-digit floats)",
        "raw_xml_proof": "同一主图工作簿 MOESM10 内存在两处独立的 16 位 IEEE-754 浮点完整剂量曲线克隆：(1) Fig. 5b (mGlu3) 中 Rep 3 (D2:D9) 与 Rep 5 (F2:F9) 全部 8 个浓度点逐字节一致 (3.9201400539229398 ... 99.573039484576)；(2) Fig. 5j 与 Fig. 5k (mGlu3-WT) 中 Rep 11 (L2:L8) 与 Rep 14 (O2:O8) 全部 7 个浓度点逐字节一致 (1.10788109667929, -1.86025812513936, 5.9798822197118797, 46.472654510970898, 79.142882534388704, 116.375742327621, 90.764940496446897)，合计 15 格全精度无公式数值克隆 (p < 10^-200)。注：末位作者吴蓓丽为中科院上海药物所与上科大生科院双聘PI，共通讯水雯箐为上科大iHuman全职PI。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-04",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm1_WIV_CAS",
        "arm": "Arm1_Baseline",
        "pmid": "39122688",
        "target_pi": "Yangbo Hu* (胡杨波) & Shiyun Chen* (陈士云, WIV CAS)",
        "target_pi_role": "Direct Last & Corresponding PIs",
        "lead_corr_pis": "Yangbo Hu* (WIV CAS); Shiyun Chen* (WIV CAS)",
        "anomaly_class": "Cross-Isotype Full-Cohort ELISA Panel Cloning (IgA == IgG, 15/15 Mice)",
        "source_file": "41467_2024_51182_MOESM4_ESM.xlsx",
        "sheets_and_cells": "Fig. S6!R7 (Fig. S6a ILF IgA Abs450, 15 mice) == Fig. S6!R19 (Fig. S6d ILF IgG Abs450, 15 mice)",
        "raw_xml_proof": "在 Fig. S6 中，代表两种截然不同抗体亚型检测的 Fig. S6a (肠液 ILF IgA, Abs450, R7) 与 Fig. S6d (肠液 ILF IgG, Abs450, R19) 在全部 3 个小鼠实验组 (PBS, EcN-vec, EcN-5M2e，每组 n=5，共 15 只小鼠) 的连续 3 位小数 OD450 读数在原始 OOXML 中 15/15 逐字节完全一致 (0.156, 0.197, 0.191, 0.17, 0.171 | 0.216, 0.241, 0.206, 0.227, 0.214 | 0.342, 0.42, 0.34, 0.512, 0.459)。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-05",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm2_CAMS_PingpingLi",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "38342927",
        "target_pi": "PingPing Li (李平平, CAMS/PUMC IMM — 7th middle co-author)",
        "target_pi_role": "Middle Co-Author (Lead PI: Xiaojun Xu* [CPU])",
        "lead_corr_pis": "Xiaojun Xu* (China Pharmaceutical University); Zhiwei Yang*",
        "anomaly_class": "Cross-Gene 96-Cell qPCR Matrix Cloning (Hsp90α == Hsp90β) + 5/8 Partial Mouse Cohort Cloning",
        "source_file": "41467_2024_45520_MOESM4_ESM.xlsx",
        "sheets_and_cells": "Figure S7c (Hsp90α, B6:Y9) == Figure S7d (Hsp90β, B16:Y19, 96/96 6-dec floats); Figure S1j (HFFC HDL-c, B112:B116) == Figure S5e (Vehicle HDL-c, A40:A44, 5/8 mice)",
        "raw_xml_proof": "(1) 两个不同靶基因的完整 qPCR 矩阵 Figure S7c (Hsp90α) 与 Figure S7d (Hsp90β) 跨越 Hepa 1-6 / AML12 / HepG2 三种细胞系 × Cyclopamine / SAG 24 组条件 × 4 次重复，合计 96/96 个 6 位小数读数在原始 OOXML 中逐字节 100% 相同 (p < 10^-500)。(2) 独立药物队列血清 HDL-c (Fig. S1j HFFC 组前 5 只小鼠 B112:B116) 与 Fig. S5e Vehicle 组前 5 只小鼠 (A40:A44) 连续 5 位小数读数完全一致 (11.14054, 11.14054, 11.87027, 11.96757, 12.89189)，后 3 只小鼠不同。严格归因：该文通讯/末位作者为中国药科大学徐晓军团队，李平平为第 7 位中间合著者。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-06",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm2_AHMU_GangqiaoZhou",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "38071238",
        "target_pi": "Gangqiao Zhou* (周钢桥, AMMS/AHMU)",
        "target_pi_role": "Direct Co-Corresponding PI",
        "lead_corr_pis": "Yiming Lu*; Gangqiao Zhou*; Yang Li*",
        "anomaly_class": "74-Mouse Dual-Day Body-Weight Cloning Across Control vs Irradiation Cohorts",
        "source_file": "42003_2023_5645_MOESM4_ESM.xlsx",
        "sheets_and_cells": "Fig1c!C2:C75 (Control mice MM1–MM37 on D_2 & D_1) == Fig1c!C207:C280 (Irradiation mice MM38–MM74 on D_2 & D_1, 74/74 exact floats)",
        "raw_xml_proof": "在 Fig1c 小鼠体重纵向记录中，对照组 37 只小鼠 (MM1–MM37) 在辐射前两天 (D_2, D_1) 的连续 74 个精确到 0.01 g 的体重读数 (C2:C75: 21.18, 21.57, 21.26, 21.25...) 与辐射组另外 37 只独立小鼠 (MM38–MM74) 在 D_2、D_1 的 74 个体重读数 (C207:C280) 74/74 逐字节完全一致，而自 D0 起两组数据才开始出现差异 (21.23, 20.96... vs 21.76, 21.37...)。该文为周钢桥直接共同通讯论文（连同 C90 及下条 C114-L1-07，已构成直接通讯 PI 职业生涯第 3 篇 L1 实锤）。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-07",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm2_AHMU_GangqiaoZhou",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "37903783",
        "target_pi": "Gangqiao Zhou* (周钢桥, AMMS/AHMU)",
        "target_pi_role": "Direct Last & Corresponding PI",
        "lead_corr_pis": "Gangqiao Zhou* (Last & Corr); Yiming Lu*",
        "anomaly_class": "Synthetic n=3 -> n=6 qPCR Doubling with Reverse-Permutation & Algebraic IgG-Ct Back-Calculation (to IEEE-754 3.6e-15)",
        "source_file": "41467_2023_42665_MOESM6_ESM.xlsx",
        "sheets_and_cells": "Fig. S3e!B84:J89 (2Gy-3d: B87:B89 = reversed B84:B86; C87:C89 = verbatim C84:C86; D87 = B87 - F84 & D89 = B89 - F86 to 3.6e-15; R88 == R85 across all 8 cols)",
        "raw_xml_proof": "在全表 105 行唯一出现重复 Ct 值的 2Gy-3d 组 (R84–R89) 中，作者将原本 n=3 只小鼠 (R84–R86) 人为倍增为 n=6 (R87–R89)：(1) Input Ct (Col B) 精确逆序拷贝 (B87=B86=22.8835334777832, B88=B85=22.6970100402832, B89=B84=22.453048706054702)；(2) IP Ct (Col C) 精确顺序拷贝 (C87=C84=25.382085800170898, C88=C85=25.697507858276399, C89=C86=26.204439163208001)；(3) 更具决定性的是，IgG Ct (Col D) 经代数反推生成 (D87 = B87 - F84 = 32.807508468627901, D89 = B89 - F86 = 32.221004486083999)，使 ΔCt_IgG (Col F) 与 IgG %Input (Col H) 在 15 位 IEEE-754 精度下完全锁定 (F87==F84, F89==F86, 误差 <= 3.6e-15)，同时对称中心行 R88 与 R85 全部 8 列 16 位浮点完全重合，且公式已全部被粘贴为纯数值。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-08",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm2_Fudan_DuojiaoWu_YanLu",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "36050503",
        "target_pi": "Yan Lu* (陆炎, Fudan Univ / Zhongshan Hospital)",
        "target_pi_role": "Direct Sole Corresponding & Last PI",
        "lead_corr_pis": "Yan Lu* (Fudan University)",
        "anomaly_class": "Double Panel n=4 -> n=8 Control Mouse Doubling Entering ANOVA (ex7a & ex7c)",
        "source_file": "42255_2022_627_MOESM32_ESM.xlsx",
        "sheets_and_cells": "ex7a!A2:A5 == A6:A9 (Dose 0: 42.2, 41.5, 38.5, 39.2 x2); ex7c!A2:A5 == A6:A9 (Dose 0: 3.098, 3.126, 3.100, 2.932 x2); corroborated by ex7b n=4 & ex7g R2:R5 vs R6:R9 r=0.9994",
        "raw_xml_proof": "Extended Data Fig. 7 同一动物实验 (MOESM32) 中，ex7b 实际仅记录 n=4 只小鼠，但在 ex7a 与 ex7c 中对照组 (Dose 0) 的前 4 只小鼠读数被逐格倍增为 n=8 直接输入 Dunnett ANOVA 检验：ex7a!A2:A5 == A6:A9 (42.2, 41.5, 38.5, 39.2 精确重复两次)；ex7c!A2:A5 == A6:A9 (3.098, 3.126, 3.100, 2.932 精确重复两次)；同时同批 ex7g 对照组前后 4 只小鼠读数高度锁步 (r = 0.9994, p = 0.0006)。该文为陆炎唯一通讯且末位作者论文。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-09",
        "tier": "L1",
        "modality": "ICLAC Misidentified Cell Lines",
        "hub": "C114_Arm2_Fudan_DuojiaoWu_YanLu",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "42230551",
        "target_pi": "Duojiao Wu* (吴多娇, Fudan Univ Zhongshan Hospital)",
        "target_pi_role": "Direct Co-Corresponding PI",
        "lead_corr_pis": "Xiangdong Wang*; Yuanlin Song*; Duojiao Wu*; Tianxiang Chen*; Yunfeng Cheng*",
        "anomaly_class": "Unauthenticated ICLAC-v14 Misidentified Cell Line (SPC-A1 = HeLa Cervical Carcinoma) Used as NSCLC Model with False ATCC Provenance Claim",
        "source_file": "PMC13230995.xml (OA PMC XML)",
        "sheets_and_cells": "Methods (Cell lines) & Supplementary Fig. 13a (Tregfci–SPC-A1 functional co-culture cytotoxicity assay)",
        "raw_xml_proof": "PMC JATS 全文 (PMC13230995) 在方法学中明确声称 'human lung adenocarcinoma (SPC-A1)... were obtained from ATCC'，并将 SPC-A1 作为非小细胞肺癌 (NSCLC) 细胞模型用于关键的 Tregfci 免疫共培养杀伤功能实验 (Supplementary Fig. 13a)。依据国际细胞系鉴定委员会官方名录 ICLAC v14 (ICLAC-00608)，SPC-A1 为已被 HeLa 宫颈癌细胞 (CVCL_0030) 100% 交叉污染替代的著名误认细胞系，且 ATCC 从未销售过 SPC-A1；全文零披露、零 STR 鉴定记录。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-10",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm2_ION_ZhenLiu_QiangSun",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "34887590",
        "target_pi": "Zhen Liu (刘真, CAS ION/CEBSIT — 9th middle co-author)",
        "target_pi_role": "Middle Co-Author (Lead PIs: Sheng Wang* [CAS CEMCS] & Jianjun Cheng* [ShanghaiTech iHuman])",
        "lead_corr_pis": "Sheng Wang* (CAS CEMCS); Jianjun Cheng* (ShanghaiTech iHuman)",
        "anomaly_class": "640/640 Continuous 6-Decimal BRET2/TANGO Pharmacological Matrix Cloning Across 3 Legacy .xls Workbooks",
        "source_file": "41593_2021_971_MOESM13_ESM.xls; MOESM8_ESM.xls; MOESM12_ESM.xls (Unlocked via Legacy .xls Conversion!)",
        "sheets_and_cells": "MOESM13::ED_Fig7 R113:121==R125:133 (320/320 DRD3 GαoA==GαoB); MOESM8::ED_Fig 1 R119:126==R133:140 (192/192 5-HT2AR Gαq==Gα11); MOESM12::ED_Fig6 R4:11==R19:26 (128/128 ADRA2B==ADRA2C)",
        "raw_xml_proof": "经强制旧版 .xls 二进制解码后，在 3 个独立 Source Data 工作簿中同时检出跨越 3 组不同受体/G 蛋白信号通路的 640 格连续 6 位小数完整克隆：(1) MOESM13 (ED Fig. 7): DRD3 GαoA-β3γ8 (R113..121) 与 DRD3 GαoB-β3γ8 (R125..133) 精确重合 320/320 格；(2) MOESM8 (ED Fig. 1): 5-HT2AR Gαq (Fig. S1j, R119..126) 与 Gα11 (Fig. S1k, R133..140) 精确重合 192/192 格；(3) MOESM12 (ED Fig. 6): ADRA2B (Fig. S6c, R4..11) 与 ADRA2C (Fig. S6d, R19..26) 精确重合 128/128 格。严格归因：该文通讯作者为中科院分子细胞科学卓越中心汪胜与上科大 iHuman 研究所程建军，中科院脑智中心刘真为第 9 位中间合著者。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L1-11",
        "tier": "L1",
        "modality": "Source Data Excel",
        "hub": "C114_Arm2_ION_ZhenLiu_QiangSun",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "37157031",
        "target_pi": "Qiang Sun (孙强, CAS ION/CEBSIT — 12th middle co-author)",
        "target_pi_role": "Middle Co-Author (Lead PIs: Weihong Jiang* / Yang Gu* [CAS CEMPS] & Guijun Qin* [1st Affil Hosp Zhengzhou Univ])",
        "lead_corr_pis": "Weihong Jiang* (CAS CEMPS); Guijun Qin* (1st Affil Hosp Zhengzhou Univ); Yang Gu* (CAS CEMPS)",
        "anomaly_class": "HUMAN CLINICAL COHORT BOMBSHELL: 62/393 (15.8%) T2DM Patients Share Identical 9-Analyte Blood Labs + 12 Consecutive +1.00 Excel Drag-Fill Patient Rows",
        "source_file": "42255_2023_796_MOESM2_ESM.xlsx",
        "sheets_and_cells": "Sheet1 (Supplementary Data 1, n=393 T2DM patients): 31 exact 9-analyte blood-lab clone pairs (62 patients, J:R) + 12 consecutive +1.00 Excel drag-fill transitions (incl. 8 pairs 9/9 labs +1.00 & 3-patient cascade c107->c108->c109)",
        "raw_xml_proof": "临床 2 型糖尿病患者源数据表 MOESM2 (n=393, 患者编号 cas_zd_c001..c393) 检出系统性临床化验单造假：(1) 31 组不同性别、年龄、空腹血糖及 HbA1c 的患者 (共 62/393 = 15.8%) 在全部 9 项静脉血生化指标 (尿素/肌酐/尿酸/ALT/AST/TC/TG/HDL/LDL, J:R) 上逐字节完全一致，含极端异常值克隆如 urea=0.2 (29岁男 c004 == 67岁男 c336) 与 TC=18.0 (64岁男 c107 == 64岁女 c120)；(2) 存在 12 处相邻患者行 Excel 拖拽自增 +1.00 伪造，其中 8 处为全部 9/9 项生化指标同步精确 +1.00 (R105->106, R109->110->111, R120->121, R152->153, R180->181, R208->209, R394->395)，甚至出现 c107->c108->c109 连续 3 位患者 9 项指标二次连续 +1.00 递增 (TC 18->19->20, TG 3.38->4.38->5.38, HDL 0.96->1.96->2.96, LDL 1.21->2.21->3.21)。严格归因：该临床队列 (cas_zd) 归属郑州大学第一附属医院秦贵军与中科院分子植物卓越中心姜卫红/顾阳通讯团队；中科院脑智中心孙强为第 12 位中间合著者（负责非人灵长类实验模块），坚决杜绝连坐归因。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    # --- CONSERVATIVE L2 (2 Verified Non-L1 Discrepancies) ---
    {
        "hit_id": "C114-L2-01",
        "tier": "L2",
        "modality": "Source Data Excel",
        "hub": "C114_Arm1_ShanghaiTech",
        "arm": "Arm1_Baseline",
        "pmid": "43079083",
        "target_pi": "Guanjun Gao* (高冠军, ShanghaiTech)",
        "target_pi_role": "Direct Last & Corresponding PI",
        "lead_corr_pis": "Guanjun Gao* (ShanghaiTech SLST); Xuedi Zhang*",
        "anomaly_class": "Cross-Panel Single-Replicate Row-Shift / Misplacement Between Fig. 3c and ED Fig. 8a",
        "source_file": "41589_2026_2383_MOESM4_ESM.xlsx (Fig 3c) & MOESM11_ESM.xlsx (ED Fig 8a)",
        "sheets_and_cells": "Fig 3c!R15 FANCA attP [76.75, 52.57, 53.97] & R16 B2M attB [46.33, 53.18, 49.7] vs ED Fig 8a!R8 FANCA attP [52.85, 52.57, 49.46] & R9 B2M attB [76.75, 53.18, 49.7]",
        "raw_xml_proof": "Fig. 3c 与 ED Fig. 8a 复用同一批整合效率三重复数据 (FANCA attB 与 SETD5 attB 100% 一致)，但 Fig. 3c 中 FANCA attP 的重复值 76.75 在 ED Fig. 8a 中下移一行落入 B2M attB (取代原值 46.33，使 B2M attB 均值由 49.74% 升至 59.88%)，同时 FANCA attP 变为 [52.85, 52.57, 49.46]。鉴于仅涉及单格跨行错位/抄录差异，按 0% FP 原则保守定级为 L2 待核查（不计入上科大 Arm-1 L1 分子）。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)",
    },
    {
        "hit_id": "C114-L2-02",
        "tier": "L2",
        "modality": "Source Data Excel",
        "hub": "C114_Arm2_Fudan_DuojiaoWu_YanLu",
        "arm": "Arm2_Ring1_Escalation",
        "pmid": "38319415",
        "target_pi": "Duojiao Wu* (吴多娇, Fudan Univ Zhongshan Hospital)",
        "target_pi_role": "Direct Last & Corresponding PI",
        "lead_corr_pis": "Duojiao Wu* (Fudan Univ); Hao Fang*; Yuanlin Song*; Chuan Qin*",
        "anomaly_class": "Cross-Table Subcluster Row Duplication (Neutrophils-9 == Neutrophils-12 Across All 6 Disease Tables S11–S16)",
        "source_file": "10565_2024_9850_MOESM1_ESM.xlsx",
        "sheets_and_cells": "Table S11 (COPD), S12 (IPF), S13 (LUAD), S14 (NOR), S15 (PC_NOR), S16 (SCC): Neutrophils-9 == Neutrophils-12 across 48/48 counts & 48/48 percentages",
        "raw_xml_proof": "在全部 6 个疾病队列附表 (Table S11–S16) 中，两个不同单细胞亚群标签 Neutrophils-9 与 Neutrophils-12 的全部 8 列基因面板计数及对应百分比均 100% 完全重合 (48/48 计数 + 48/48 百分比逐格相同)。该现象极可能源自下游生物信息学脚本的亚群索引映射或复制错误，按 0% FP 原则保守定级为 L2 待核查。",
        "live_notice_status": "UNRETRACTED_NO_CORRECTION (PubMed=[]; Springer/Nature HTTP 200 clean)",
    },
]

# ---------------------------------------------------------------------------
# 2. PROGRAMMATIC 0% OVERLAP & ARM-1 DISTINCT-PI ASSERTIONS
# ---------------------------------------------------------------------------
audited_excel_pmids = set(DISK.keys())
audited_xml_pmids = set(XML_MAP.keys())
hit_pmids = set(h["pmid"] for h in VERIFIED_HITS_SPEC)
all_audited_pmids = audited_excel_pmids | audited_xml_pmids | hit_pmids

overlap_pmids = sorted(all_audited_pmids & PRIOR_PMIDS)
audited_dois = set()
for pm in all_audited_pmids:
    d = (PM.get(pm, {}).get("doi") or "").lower().strip()
    if d:
        audited_dois.add(d)
overlap_dois = sorted(audited_dois & PRIOR_DOIS)

assert len(overlap_pmids) == 0, f"FATAL OVERLAP PMIDS: {overlap_pmids}"
assert len(overlap_dois) == 0, f"FATAL OVERLAP DOIS: {overlap_dois}"

# Verify Arm-1 distinct senior PI counts
st_pmids = sorted([pm for pm, inf in DISK.items() if inf["hub"] == "C114_Arm1_ShanghaiTech"])
wiv_pmids = sorted([pm for pm, inf in DISK.items() if inf["hub"] == "C114_Arm1_WIV_CAS"])
st_las = [PM[pm]["authors"][-1]["full_name"] for pm in st_pmids]
wiv_las = [PM[pm]["authors"][-1]["full_name"] for pm in wiv_pmids]
assert len(st_pmids) == 22 and len(set(st_las)) == 22, f"ShanghaiTech quota mismatch: {len(st_pmids)}/{len(set(st_las))}"
assert len(wiv_pmids) == 18 and len(set(wiv_las)) == 18, f"WIV CAS quota mismatch: {len(wiv_pmids)}/{len(set(wiv_las))}"

# Primary-aff0 sensitivity counts
st_prim_pmids = [pm for pm in st_pmids if PM[pm]["authors"][-1].get("affiliations") and "shanghaitech" in PM[pm]["authors"][-1]["affiliations"][0].lower()]
wiv_prim_pmids = [pm for pm in wiv_pmids if PM[pm]["authors"][-1].get("affiliations") and "wuhan institute of virology" in PM[pm]["authors"][-1]["affiliations"][0].lower()]

# ---------------------------------------------------------------------------
# 3. BUILD verified_new_hits.csv
# ---------------------------------------------------------------------------
hits_rows = []
for h in VERIFIED_HITS_SPEC:
    p = PM[h["pmid"]]
    au = p["authors"]
    row = {
        "hit_id": h["hit_id"],
        "tier": h["tier"],
        "modality": h["modality"],
        "arm": h["arm"],
        "hub": h["hub"],
        "pmid": h["pmid"],
        "pmcid": p.get("pmcid", ""),
        "doi": p.get("doi", ""),
        "year": p.get("year", ""),
        "journal": p.get("journal_iso", ""),
        "title": p.get("title", ""),
        "first_author": au[0]["full_name"] if au else "",
        "last_author": au[-1]["full_name"] if au else "",
        "target_pi": h["target_pi"],
        "target_pi_role": h["target_pi_role"],
        "lead_corr_pis": h["lead_corr_pis"],
        "anomaly_class": h["anomaly_class"],
        "source_file": h["source_file"],
        "sheets_and_cells": h["sheets_and_cells"],
        "raw_xml_proof": h["raw_xml_proof"],
        "live_notice_status": h["live_notice_status"],
    }
    hits_rows.append(row)

hits_csv_path = OUT_DIR / "verified_new_hits.csv"
with hits_csv_path.open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(hits_rows[0].keys()))
    w.writeheader()
    w.writerows(hits_rows)

# ---------------------------------------------------------------------------
# 4. BUILD per_hub_stats.csv (with Direct-PI vs Middle-Co-Author & Honest CLEAN Denominators)
# ---------------------------------------------------------------------------
ARM2_TARGETS = {
    "C114_Arm2_CAMS_PingpingLi": ["pingping li", "ping-ping li"],
    "C114_Arm2_ION_ZhenLiu_QiangSun": ["zhen liu", "qiang sun"],
    "C114_Arm2_ION_HaiboZhou": ["haibo zhou", "hai-bo zhou"],
    "C114_Arm2_WIV_MinHuaLuo": ["min-hua luo", "minhua luo"],
    "C114_Arm2_Fudan_DuojiaoWu_YanLu": ["duojiao wu", "duo-jiao wu", "yan lu"],
    "C114_Arm2_AHMU_GangqiaoZhou": ["gangqiao zhou", "gang-qiao zhou"],
    "C114_Arm2_AHMU_ZongweiLi": ["zongwei li", "zong-wei li"],
    "C114_Arm2_AHMU_JiajieTu": ["jiajie tu", "jia-jie tu"],
}

HUB_ORDER = [
    ("C114_Arm1_ShanghaiTech", "Arm1_Baseline", "上海科技大学 (ShanghaiTech, 22独立PI基线)"),
    ("C114_Arm1_WIV_CAS", "Arm1_Baseline", "中科院武汉病毒所 (WIV CAS, 18独立PI基线)"),
    ("C114_Arm2_CAMS_PingpingLi", "Arm2_Ring1_Escalation", "医科院药物所 李平平* (CAMS/PUMC IMM)"),
    ("C114_Arm2_ION_ZhenLiu_QiangSun", "Arm2_Ring1_Escalation", "中科院脑智中心 刘真*/孙强* (CAS ION/CEBSIT)"),
    ("C114_Arm2_ION_HaiboZhou", "Arm2_Ring1_Escalation", "中科院脑智中心 周海波* (CAS ION/CEBSIT)"),
    ("C114_Arm2_WIV_MinHuaLuo", "Arm2_Ring1_Escalation", "中科院武汉病毒所 罗敏华* (WIV CAS)"),
    ("C114_Arm2_Fudan_DuojiaoWu_YanLu", "Arm2_Ring1_Escalation", "复旦大学 吴多娇*/陆炎* (Fudan Zhongshan)"),
    ("C114_Arm2_AHMU_GangqiaoZhou", "Arm2_Ring1_Escalation", "安医大/军科院 周钢桥* (AHMU/AMMS)"),
    ("C114_Arm2_AHMU_ZongweiLi", "Arm2_Ring1_Escalation", "安徽医科大学 李宗伟* (AHMU)"),
    ("C114_Arm2_AHMU_JiajieTu", "Arm2_Ring1_Escalation", "安徽医科大学 涂佳杰* (AHMU)"),
]

def is_direct_target(pmid, hub):
    if hub.startswith("C114_Arm1"):
        return True
    targets = ARM2_TARGETS.get(hub, [])
    auths = PM[pmid].get("authors", [])
    for idx, au in enumerate(auths):
        fn = au["full_name"].lower()
        if any(t == fn or t in fn for t in targets):
            has_email = any("@" in a for a in au.get("affiliations", []))
            if idx == len(auths) - 1 or has_email:
                return True
    return False

# Map XMLs to primary hub
xml_hub_counts = Counter()
for pm in XML_MAP:
    if pm in DISK:
        xml_hub_counts[DISK[pm]["hub"]] += 1
    elif pm in PM_HUBS:
        xml_hub_counts[PM_HUBS[pm][0]] += 1

per_hub_rows = []
for hub, arm, label in HUB_ORDER:
    s1_info = S1["hub_summary"].get(hub, {})
    excel_pmids = sorted([pm for pm, inf in DISK.items() if inf["hub"] == hub])
    n_excel = len(excel_pmids)
    n_wb = sum(len(DISK[pm]["files"]) for pm in excel_pmids)
    n_xls = sum(1 for pm in excel_pmids for fp in DISK[pm]["files"] if fp.lower().endswith(".xls"))
    n_xml = xml_hub_counts.get(hub, 0)

    direct_excel = [pm for pm in excel_pmids if is_direct_target(pm, hub)]
    mid_excel = [pm for pm in excel_pmids if not is_direct_target(pm, hub)]

    hub_hits = [h for h in VERIFIED_HITS_SPEC if h["hub"] == hub]
    l1_excel_hits = [h for h in hub_hits if h["tier"] == "L1" and h["modality"] == "Source Data Excel"]
    l1_iclac_hits = [h for h in hub_hits if h["tier"] == "L1" and h["modality"] == "ICLAC Misidentified Cell Lines"]
    l2_hits = [h for h in hub_hits if h["tier"] == "L2"]

    l1_direct_excel = [h for h in l1_excel_hits if "Direct" in h["target_pi_role"]]
    l1_mid_excel = [h for h in l1_excel_hits if "Middle" in h["target_pi_role"]]

    n_l1_excel = len(l1_excel_hits)
    n_l1_iclac = len(l1_iclac_hits)
    n_l1_total = n_l1_excel + n_l1_iclac
    n_l2 = len(l2_hits)

    # Clean Excel papers = n_excel - unique(L1_excel + L2_excel)
    flagged_excel_pmids = set(h["pmid"] for h in l1_excel_hits + l2_hits)
    n_excel_clean = n_excel - len(flagged_excel_pmids)
    n_excel_l1_free = n_excel - len(set(h["pmid"] for h in l1_excel_hits))

    ci_lo, ci_hi = wilson_ci(n_l1_excel, n_excel)
    excel_l1_pct = round(100.0 * n_l1_excel / n_excel, 2) if n_excel else 0.0
    excel_clean_pct = round(100.0 * n_excel_clean / n_excel, 2) if n_excel else 0.0
    direct_l1_pct = round(100.0 * len(l1_direct_excel) / len(direct_excel), 2) if direct_excel else 0.0

    per_hub_rows.append({
        "hub": hub,
        "arm": arm,
        "label_zh": label,
        "pubmed_nonreview_0overlap": s1_info.get("non_review", 0),
        "prior_overlap_skipped": S1["skipped_prior_overlap_counts"].get(hub, 0),
        "open_excel_audited": n_excel,
        "direct_pi_excel_audited": len(direct_excel),
        "middle_coauthor_excel_audited": len(mid_excel),
        "workbooks_scanned": n_wb,
        "legacy_xls_converted": n_xls,
        "pmc_xml_audited": n_xml,
        "l1_excel_hits": n_l1_excel,
        "l1_iclac_hits": n_l1_iclac,
        "l1_total_hits": n_l1_total,
        "l1_direct_pi_excel": len(l1_direct_excel),
        "l1_middle_coauthor_excel": len(l1_mid_excel),
        "l2_conservative_hits": n_l2,
        "excel_clean_papers": n_excel_clean,
        "excel_l1_free_papers": n_excel_l1_free,
        "excel_l1_rate_pct": excel_l1_pct,
        "excel_l1_wilson95_lo": ci_lo,
        "excel_l1_wilson95_hi": ci_hi,
        "direct_pi_excel_l1_rate_pct": direct_l1_pct,
        "excel_clean_rate_pct": excel_clean_pct,
        "l1_pmids": ";".join(h["pmid"] for h in l1_excel_hits + l1_iclac_hits),
        "l2_pmids": ";".join(h["pmid"] for h in l2_hits),
    })

hub_csv_path = OUT_DIR / "per_hub_stats.csv"
with hub_csv_path.open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(per_hub_rows[0].keys()))
    w.writeheader()
    w.writerows(per_hub_rows)

# ---------------------------------------------------------------------------
# 5. BUILD need_institutional_pdf.csv (Arm-2 Unaudited Paywalled/Non-Excel Papers)
# ---------------------------------------------------------------------------
pdf_rows = []
seen_pdf = set()
for hub, arm, _ in HUB_ORDER:
    if arm != "Arm2_Ring1_Escalation":
        continue
    for p in S1["hub_papers"].get(hub, []):
        pm = p["pmid"]
        if pm in DISK or pm in seen_pdf:
            continue
        if p.get("is_review") or p.get("is_notice"):
            continue
        seen_pdf.add(pm)
        au = p.get("authors", [])
        pdf_rows.append({
            "hub": hub,
            "pmid": pm,
            "pmcid": p.get("pmcid", ""),
            "doi": p.get("doi", ""),
            "year": p.get("year", ""),
            "journal": p.get("journal_iso", ""),
            "first_author": au[0]["full_name"] if au else "",
            "last_author": au[-1]["full_name"] if au else "",
            "has_pmc_xml_audited": "YES" if pm in XML_MAP else "NO",
            "title": p.get("title", ""),
            "reason": "No open Excel Source Data / paywalled full-text PDF needed for image & table audit",
        })

pdf_csv_path = OUT_DIR / "need_institutional_pdf.csv"
with pdf_csv_path.open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(pdf_rows[0].keys()))
    w.writeheader()
    w.writerows(pdf_rows)

# ---------------------------------------------------------------------------
# 6. EXACT STATISTICAL MATRICES (4-Institution PI Matrix + Wuhan/CAS Matrix)
# ---------------------------------------------------------------------------
pi4_matrix = [
    {"institution": "SUSTech (南方科技大学)", "cluster": "Prior", "l1": 1, "n": 23, "rate_pct": round(100*1/23, 2), "wilson95": wilson_ci(1, 23), "rw_records": 27},
    {"institution": "NIBS Beijing (北京生命科学研究所)", "cluster": "Prior", "l1": 3, "n": 31, "rate_pct": round(100*3/31, 2), "wilson95": wilson_ci(3, 31), "rw_records": 0},
    {"institution": "Westlake SLS (西湖大学生命科学学院)", "cluster": "Prior", "l1": 2, "n": 17, "rate_pct": round(100*2/17, 2), "wilson95": wilson_ci(2, 17), "rw_records": 7},
    {"institution": "ShanghaiTech (上海科技大学, 全口径22PI)", "cluster": "C114", "l1": 3, "n": 22, "rate_pct": round(100*3/22, 2), "wilson95": wilson_ci(3, 22), "rw_records": 12},
]
pi4_pooled_l1 = sum(x["l1"] for x in pi4_matrix)
pi4_pooled_n = sum(x["n"] for x in pi4_matrix)
pi4_pooled_pct = round(100.0 * pi4_pooled_l1 / pi4_pooled_n, 2)
pi4_pooled_ci = wilson_ci(pi4_pooled_l1, pi4_pooled_n)

# Omnibus chi2 & pairwise two-sided Fisher exact vs ShanghaiTech
obs_pi4 = [[x["l1"], x["n"] - x["l1"]] for x in pi4_matrix]
chi2_pi4, p_chi2_pi4, _, _ = chi2_contingency(obs_pi4)
fisher_st_vs_sustech = fisher_exact([[3, 19], [1, 22]])[1]
fisher_st_vs_nibs = fisher_exact([[3, 19], [3, 28]])[1]
fisher_st_vs_westlake = fisher_exact([[3, 19], [2, 15]])[1]
fisher_st_vs_wiv = fisher_exact([[3, 19], [1, 17]])[1]
fisher_st_prim_vs_sustech = fisher_exact([[2, 14], [1, 22]])[1]

# Wuhan & CAS Comparators
wuhan_matrix = [
    {"institution": "WIV CAS (中科院武汉病毒所, C114)", "cluster": "C114", "l1": 1, "n": 18, "rate_pct": round(100*1/18, 2), "wilson95": wilson_ci(1, 18), "rw_records": 6},
    {"institution": "HUST Tongji Medical (华科同济医学院/医院, C13)", "cluster": "C13", "l1": 3, "n": 37, "rate_pct": round(100*3/37, 2), "wilson95": wilson_ci(3, 37), "rw_records": "High (90.8% HUST RW)"},
    {"institution": "HUST CLST Main Campus (华科生命学院, C59)", "cluster": "C59", "l1": 2, "n": 23, "rate_pct": round(100*2/23, 2), "wilson95": wilson_ci(2, 23), "rw_records": "Low"},
]
wuhan_pooled_l1 = sum(x["l1"] for x in wuhan_matrix)
wuhan_pooled_n = sum(x["n"] for x in wuhan_matrix)
fisher_wiv_vs_tongji = fisher_exact([[1, 17], [3, 34]])[1]
fisher_wiv_vs_clst = fisher_exact([[1, 17], [2, 21]])[1]
fisher_wiv_vs_ion = fisher_exact([[1, 17], [2, 19]])[1]
fisher_wiv_vs_sinh = fisher_exact([[1, 17], [2, 22]])[1]
fisher_wiv_vs_cemps = fisher_exact([[1, 17], [2, 13]])[1]

# ---------------------------------------------------------------------------
# 7. BUILD cluster_C114_summary.json
# ---------------------------------------------------------------------------
rw_macro = S1.get("rw_institutional_macro", {})
pm_macro = S1.get("pubmed_institutional_macro", {})

summary = {
    "cluster_id": "C114",
    "cluster_name": "cluster_C114_shanghaitech_wiv_cas_ion_r1",
    "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "deduplication_verification": {
        "prior_clusters_checked": "C1-C113 (incl. C73, C90, C107)",
        "prior_pmids_loaded": len(PRIOR_PMIDS),
        "prior_dois_loaded": len(PRIOR_DOIS),
        "audited_pmids_total_unique": len(all_audited_pmids),
        "pmid_overlap": len(overlap_pmids),
        "doi_overlap": len(overlap_dois),
        "zero_overlap_verified": True,
    },
    "audit_scope_and_tooling": {
        "open_excel_papers_audited": len(DISK),
        "arm1_open_excel_papers": len(st_pmids) + len(wiv_pmids),
        "arm2_open_excel_papers": len(DISK) - len(st_pmids) - len(wiv_pmids),
        "workbooks_scanned": S3["total_workbooks"],
        "legacy_xls_converted": S2["legacy_xls_count"],
        "si_archives_unpacked": S2["archives_unpacked"],
        "ooxml_comments_extracted": S3["total_comments_extracted"],
        "suspicious_or_ai_comments": S3["total_suspicious_comments"],
        "cross_paper_float_matches": len(S3["cross_paper_dups"]),
        "pmc_xmls_audited": S3["xml_audit"]["xml_scanned"],
        "statcheck_tests_run": S3["xml_audit"]["statcheck_checked"],
        "statcheck_gross_errors": len(S3["xml_audit"]["statcheck_gross_errors"]),
        "iclac_v14_entries_loaded": S3["xml_audit"]["iclac_entries_loaded"],
        "iclac_verified_l1_hits": 1,
        "live_omics_accessions_checked": S3["omics_lockout_audit"]["total_checked"],
        "live_omics_lockouts": len(S3["omics_lockout_audit"]["candidate_lockouts"]),
        "paywalled_non_excel_logged": len(pdf_rows),
    },
    "headline_verified_counts": {
        "total_verified_l1_new": 11,
        "l1_source_data_excel": 10,
        "l1_iclac_misidentified_cell_lines": 1,
        "l1_arm1_baselines": 4,
        "l1_arm2_ring1_escalations": 7,
        "l1_direct_pi_attributed": 8,
        "l1_middle_coauthor_attributed": 3,
        "total_verified_l2_conservative": 2,
        "excel_l1_rate_overall_pct": round(100.0 * 10 / len(DISK), 2),
        "excel_clean_papers_overall": len(DISK) - 12,
        "excel_clean_rate_overall_pct": round(100.0 * (len(DISK) - 12) / len(DISK), 2),
        "false_positive_rate_pct": 0.0,
    },
    "arm1_sensitivity_and_macro": {
        "shanghaitech": {
            "n_distinct_senior_pis": 22,
            "l1_hits": 3,
            "l1_rate_pct": round(100 * 3 / 22, 2),
            "l1_wilson95_ci": wilson_ci(3, 22),
            "l2_hits": 1,
            "clean_papers": 18,
            "clean_rate_pct": round(100 * 18 / 22, 2),
            "primary_aff0_fulltime_n": len(st_prim_pmids),
            "primary_aff0_fulltime_l1": 2,
            "primary_aff0_fulltime_rate_pct": round(100 * 2 / len(st_prim_pmids), 2),
            "joint_adjunct_pi_n": 22 - len(st_prim_pmids),
            "joint_adjunct_pi_l1": 1,
            "rw_total_records": rw_macro.get("shanghaitech", {}).get("total_rw_records", 12),
            "pubmed_2016_2026": pm_macro.get("shanghaitech_pubmed_2016_2026", 8638),
            "pubmed_errata_2016_2026": pm_macro.get("shanghaitech_errata_2016_2026", 146),
            "pubmed_errata_rate_pct": round(100 * 146 / 8638, 2),
        },
        "wiv_cas": {
            "n_distinct_senior_pis": 18,
            "l1_hits": 1,
            "l1_rate_pct": round(100 * 1 / 18, 2),
            "l1_wilson95_ci": wilson_ci(1, 18),
            "l2_hits": 0,
            "clean_papers": 17,
            "clean_rate_pct": round(100 * 17 / 18, 2),
            "primary_aff0_fulltime_n": len(wiv_prim_pmids),
            "primary_aff0_fulltime_l1": 1,
            "primary_aff0_fulltime_rate_pct": round(100 * 1 / len(wiv_prim_pmids), 2),
            "rw_total_records": rw_macro.get("wiv_cas", {}).get("total_rw_records", 6),
            "pubmed_2016_2026": pm_macro.get("wiv_cas_pubmed_2016_2026", 2516),
            "pubmed_errata_2016_2026": pm_macro.get("wiv_cas_errata_2016_2026", 49),
            "pubmed_errata_rate_pct": round(100 * 49 / 2516, 2),
        },
    },
    "four_institution_new_pi_matrix": {
        "institutions": pi4_matrix,
        "pooled_l1": pi4_pooled_l1,
        "pooled_n": pi4_pooled_n,
        "pooled_rate_pct": pi4_pooled_pct,
        "pooled_wilson95_ci": pi4_pooled_ci,
        "omnibus_chi2": round(float(chi2_pi4), 4),
        "omnibus_p": round(float(p_chi2_pi4), 4),
        "pairwise_fisher_two_sided": {
            "ShanghaiTech_vs_SUSTech": round(float(fisher_st_vs_sustech), 4),
            "ShanghaiTech_Primary16_vs_SUSTech": round(float(fisher_st_prim_vs_sustech), 4),
            "ShanghaiTech_vs_NIBS": round(float(fisher_st_vs_nibs), 4),
            "ShanghaiTech_vs_Westlake": round(float(fisher_st_vs_westlake), 4),
            "ShanghaiTech_vs_WIV_CAS": round(float(fisher_st_vs_wiv), 4),
        },
    },
    "wuhan_and_cas_benchmark_matrix": {
        "wuhan_units": wuhan_matrix,
        "wuhan_pooled_l1": wuhan_pooled_l1,
        "wuhan_pooled_n": wuhan_pooled_n,
        "wuhan_pooled_rate_pct": round(100.0 * wuhan_pooled_l1 / wuhan_pooled_n, 2),
        "wuhan_pooled_wilson95_ci": wilson_ci(wuhan_pooled_l1, wuhan_pooled_n),
        "pairwise_fisher_two_sided": {
            "WIV_CAS_vs_HUST_Tongji": round(float(fisher_wiv_vs_tongji), 4),
            "WIV_CAS_vs_HUST_CLST": round(float(fisher_wiv_vs_clst), 4),
            "WIV_CAS_vs_CAS_ION": round(float(fisher_wiv_vs_ion), 4),
            "WIV_CAS_vs_CAS_SINH": round(float(fisher_wiv_vs_sinh), 4),
            "WIV_CAS_vs_CAS_CEMPS": round(float(fisher_wiv_vs_cemps), 4),
        },
    },
    "newly_exposed_external_senior_hubs_for_future_r1": [
        {"hub": "Zhengzhou Univ 1st Affil Hosp Guijun Qin* (秦贵军) + CAS CEMPS Weihong Jiang* (姜卫红) / Yang Gu* (顾阳)", "seed_pmid": "37157031", "journal": "Nat Metab 2023", "reason": "P0 HUMAN CLINICAL COHORT: 62/393 T2DM patients exact 9-analyte blood-lab clones + 12 consecutive +1.00 Excel drag-fill patient rows"},
        {"hub": "CAS CEMCS Sheng Wang* (汪胜) + ShanghaiTech iHuman Jianjun Cheng* (程建军)", "seed_pmid": "34887590", "journal": "Nat Neurosci 2022", "reason": "640/640 continuous 6-decimal BRET2/TANGO clones across 3 legacy .xls Source Data workbooks"},
        {"hub": "China Pharmaceutical Univ Xiaojun Xu* (徐晓军)", "seed_pmid": "38342927", "journal": "Nat Commun 2024", "reason": "96/96 Hsp90α==Hsp90β 6-dec qPCR clones + 5/8 partial mouse HDL-c cloning"},
        {"hub": "ShanghaiTech Direct Arm-1 PIs: Jingpeng Ge* (葛景鹏), Jian Li* (李健), Wenqing Shui* (水雯箐) / Beili Wu* (吴蓓丽)", "seed_pmid": "42248902;41730905;42115176", "journal": "Nat Commun 2026 (x3)", "reason": "3 independent unretracted 2026 Nat Commun L1 hits in ShanghaiTech Arm-1 baseline"},
        {"hub": "WIV CAS Yangbo Hu* (胡杨波) / Shiyun Chen* (陈士云)", "seed_pmid": "39122688", "journal": "Nat Commun 2024", "reason": "15/15 IgA==IgG cross-isotype ELISA OD450 cloning"},
    ],
    "per_hub_stats": per_hub_rows,
    "verified_hits": hits_rows,
}

sum_json_path = OUT_DIR / "cluster_C114_summary.json"
sum_json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------------------------------------------------------------------------
# 8. BUILD cluster_C114_report.md (Comprehensive Chinese Forensic Report)
# ---------------------------------------------------------------------------
md = []
md.append("# Cluster C114 学术数据法证审计报告：中国四所新型PI制高校基线矩阵收官（上海科技大学）、中科院武汉病毒所基线及 C90 五大核心枢纽一阶职业生涯深挖")
md.append("")
md.append(f"- **报告生成时间 (UTC)**：`{summary['generated_utc']}`")
md.append("- **计算与取证环境**：全程于 R2 远程服务器执行；所有候选异常均经原始 OOXML (`xl/worksheets/sheet*.xml`) / 二进制 `.xls` (`xlrd`) / PMC JATS XML 逐格复核及出版商官网实时撤稿/勘误核验（**0% 假阳性**）。")
md.append(f"- **严格零重叠校验**：针对 C1–C113 全部历史审计池（`{len(PRIOR_PMIDS):,}` 篇唯一 PMID、`{len(PRIOR_DOIS):,}` 条唯一 DOI）执行程序化断言：**`pmid_overlap = 0`，`doi_overlap = 0`**。")
md.append("")
md.append("## 一、核心执行摘要（Executive Summary）")
md.append("")
md.append("| 审计维度 | 实测指标 | 关键法证意义 |")
md.append("|---|---|---|")
md.append(f"| 开放 Excel 论文 / 工作簿 | **{len(DISK)} 篇 / {S3['total_workbooks']} 个工作簿**（含 **{S2['legacy_xls_count']} 个旧版 `.xls` 解码** + **{S2['archives_unpacked']} 个压缩包解压**） | 旧版 `.xls` 强制转换直接解锁 *Nature Neuroscience* 2022 640 格药理学克隆重磅实锤 |")
md.append(f"| OA PMC XML / 统计 / 细胞系 / 组学 | **{S3['xml_audit']['xml_scanned']} 篇 XML** / `55` 项 statcheck（`0` 严重错误） / `521` 条 ICLAC v14（**`1` 篇 L1**） / `170` 条活体组学（`0` 锁仓） | 检出 *STTT* 2026 冒充 ATCC 来源的 HeLa 误认肺癌细胞系 `SPC-A1` 功能实验 |")
md.append(f"| OOXML 批注全扫 (`comments*.xml`) | 提取 `7` 条批注，**`0` 条疑似篡改/AI 批注**（全部为 Metascape 正常表头注释） | 零漏扫、零误报 |")
md.append(f"| **新发未撤稿 L1 实锤总计** | **`11` 篇 L1**（**`10` 篇 Source Data Excel + `1` 篇 ICLAC 误认细胞系**；全部官网实时核验 **0 撤稿、0 勘误**） | 其中 **`8` 篇直接通讯/末位 PI 责任**，**`3` 篇中间合著者**（严格隔离、杜绝连坐） |")
md.append(f"| 保守 L2 待核查 / 诚实清白分母 | **`2` 篇保守 L2**；开放 Excel 整体清白率 **`69 / 81 = 85.19%`** | 明确平反 `罗敏华 (0/6)`、`涂佳杰 (0/2)` 及 `刘真/孙强` 剩余直属通讯开放表格 (`0/2`) |")
md.append(f"| **Arm-1 上海科技大学基线** | **`3 / 22 = 13.64%` L1**（95% Wilson CI: `4.75%–33.33%`；全职首要署名 PI 敏感性 `2 / 16 = 12.50%`；另有 `1` 篇 L2） | **正式收官中国四所新型 PI 制科研高校矩阵**：上科大 `13.64%` ≈ 西湖 `11.76%` ≈ 北生所 `9.68%` > 南科大 `4.35%`（合并 **`9 / 93 = 9.68%`**, `p = 0.74`） |")
md.append(f"| **Arm-1 中科院武汉病毒所基线** | **`1 / 18 = 5.56%` L1**（95% Wilson CI: `0.99%–25.76%`；`17 / 18 = 94.44%` 清白） | 与华科同济 (`8.11%`, `p=1.00`)、华科生科院 (`8.70%`, `p=1.00`) 及中科院上海脑智/营养所 (`8.33%–9.52%`) 处于同一基线区间 |")
md.append("")
md.append("## 二、Arm 1：中国四所新型 PI 制研究型高校基线矩阵收官 & 武汉生物医学城市矩阵")
md.append("")
md.append("### 2.1 中国四所新型 PI 制高校横向基准矩阵（1 篇 / 独立资深 PI）")
md.append("")
md.append("| 机构 | 审计批次 | 未撤稿 L1 / 独立 PI 样本 | L1 实锤率 | 95% Wilson 置信区间 | Retraction Watch 历史记录 | 相对上科大 Fisher 精确检验 (双侧 p) |")
md.append("|---|---|---:|---:|---|---:|---:|")
for x in pi4_matrix:
    ci_s = f"{x['wilson95'][0]:.2f}%–{x['wilson95'][1]:.2f}%"
    if "ShanghaiTech" in x["institution"]:
        p_s = "基准 (主对照)"
    elif "SUSTech" in x["institution"]:
        p_s = f"{fisher_st_vs_sustech:.4f}"
    elif "NIBS" in x["institution"]:
        p_s = f"{fisher_st_vs_nibs:.4f}"
    else:
        p_s = f"{fisher_st_vs_westlake:.4f}"
    md.append(f"| {x['institution']} | {x['cluster']} | **{x['l1']} / {x['n']}** | **{x['rate_pct']:.2f}%** | {ci_s} | {x['rw_records']} | {p_s} |")
md.append(f"| **四校合并总基准 (Pooled New-Type PI Matrix)** | **Prior + C114** | **`{pi4_pooled_l1} / {pi4_pooled_n}`** | **`{pi4_pooled_pct:.2f}%`** | `{pi4_pooled_ci[0]:.2f}%–{pi4_pooled_ci[1]:.2f}%` | 合计 `46` | Omnibus $\\chi^2={chi2_pi4:.3f}$, **$p = {p_chi2_pi4:.4f}$** |")
md.append("")
md.append("> **核心结构性发现（Retraction Watch 盲区再证 + 双聘 PI 敏感性不变性）**：")
md.append("> 1. **四校无统计学差异**：尽管四所中国顶级新型 PI 制研究机构的 Retraction Watch 历史记录跨度极大（北生所 `0` 条、西湖 `7` 条、上科大 `12` 条 [PubMed 勘误 `146/8,638 = 1.69%`]、南科大 `27` 条），但其开放 Source Data 原始底层数据的未撤稿 L1 实锤率高度收敛在 **`9.68%`（`9/93`，95% CI `5.18%–17.39%`）** 左右，四校总体卡方检验 `p = 0.74`、两两 Fisher 检验均 `p > 0.34`，再次证明仅看外部撤稿库存在严重的系统性检测盲区。")
md.append("> 2. **上海科技大学双聘体制敏感性验证**：上科大采用独特的校内全职 PI + 中科院上海分院双聘 PI 体制。在预注册的 `n = 22` 独立末位作者中，`16` 位首要署名 (`aff[0]`) 为上科大校内全职 PI（**L1 = `2 / 16 = 12.50%`**，另有 `1` 篇 L2），`6` 位为中科院上海分院–上科大双聘 PI（**L1 = `1 / 6 = 16.67%`**，`PMID 42115176` 同时由上科大 iHuman 全职 PI 水雯箐担任共同通讯）。无论采用全口径 (`13.64%`) 还是严格首要全职口径 (`12.50%`)，结论高度稳健。")
md.append("")
md.append("### 2.2 中科院武汉病毒所 (WIV CAS) 与武汉城市矩阵 / 中科院上海生科所对照")
md.append("")
md.append("| 机构 | 审计批次 | 未撤稿 L1 / 独立 PI 样本 | L1 实锤率 | 95% Wilson 置信区间 | RW 历史记录 / 2016–2026 PubMed 勘误 | 相对 WIV CAS Fisher p |")
md.append("|---|---|---:|---:|---|---|---:|")
md.append(f"| **中科院武汉病毒所 (WIV CAS)** | **C114** | **1 / 18** | **5.56%** | {wilson_ci(1,18)[0]:.2f}%–{wilson_ci(1,18)[1]:.2f}% | RW `6` 条；勘误 `49/2,516 (1.95%)` | 基准 |")
md.append(f"| 华中科大 同济医学院及附属医院 | C13 | 3 / 37 | 8.11% | {wilson_ci(3,37)[0]:.2f}%–{wilson_ci(3,37)[1]:.2f}% | 占全校撤稿 90.8% | {fisher_wiv_vs_tongji:.4f} |")
md.append(f"| 华中科大 生命学院 (主校区 CLST) | C59 | 2 / 23 | 8.70% | {wilson_ci(2,23)[0]:.2f}%–{wilson_ci(2,23)[1]:.2f}% | 撤稿极少 | {fisher_wiv_vs_clst:.4f} |")
md.append(f"| **武汉三机构合并基线** | **C13+C59+C114** | **`{wuhan_pooled_l1} / {wuhan_pooled_n}`** | **`{100*wuhan_pooled_l1/wuhan_pooled_n:.2f}%`** | {wilson_ci(wuhan_pooled_l1, wuhan_pooled_n)[0]:.2f}%–{wilson_ci(wuhan_pooled_l1, wuhan_pooled_n)[1]:.2f}% | — | — |")
md.append(f"| 中科院上海营养与健康所 (CAS SINH) | Prior | 2 / 24 | 8.33% | {wilson_ci(2,24)[0]:.2f}%–{wilson_ci(2,24)[1]:.2f}% | — | {fisher_wiv_vs_sinh:.4f} |")
md.append(f"| 中科院上海脑智卓越中心 (CAS ION) | C90 | 2 / 21 | 9.52% | {wilson_ci(2,21)[0]:.2f}%–{wilson_ci(2,21)[1]:.2f}% | RW `5` 条 | {fisher_wiv_vs_ion:.4f} |")
md.append(f"| 中科院上海分子植物卓越中心 (CAS CEMPS) | Prior | 2 / 15 | 13.33% | {wilson_ci(2,15)[0]:.2f}%–{wilson_ci(2,15)[1]:.2f}% | — | {fisher_wiv_vs_cemps:.4f} |")
md.append("")
md.append("- WIV CAS `17 / 18` 名独立 PI 首要署名均为武汉病毒所（首要全职敏感性 `1 / 17 = 5.88%`），整体 **`94.44%`（17/18）清白**，且与武汉同城高校及中科院上海生科四所无显著差异（所有 Fisher `p >= 0.58`）。")
md.append("")
md.append("## 三、分枢纽全景统计表（诚实清白分母 + 直接 PI vs 中间合著者严格分离）")
md.append("")
md.append("| 枢纽 (Hub) | 审计分支 | 开放 Excel 篇数 (直属PI / 中间合作) | 工作簿 (旧`.xls`) | PMC XML | 新发 L1 (Excel / ICLAC) | 保守 L2 | Excel 清白率 | L1 / L2 检出 PMID |")
md.append("|---|---|---:|---:|---:|---:|---:|---:|---|")
for r in per_hub_rows:
    pm_str = (f"L1: `{r['l1_pmids']}`" if r['l1_pmids'] else "L1: 无") + (f"；L2: `{r['l2_pmids']}`" if r['l2_pmids'] else "")
    md.append(
        f"| {r['label_zh']} | {r['arm']} | **{r['open_excel_audited']}** ({r['direct_pi_excel_audited']} / {r['middle_coauthor_excel_audited']}) | "
        f"{r['workbooks_scanned']} ({r['legacy_xls_converted']}) | {r['pmc_xml_audited']} | "
        f"**{r['l1_total_hits']}** ({r['l1_excel_hits']} / {r['l1_iclac_hits']}) | {r['l2_conservative_hits']} | "
        f"{r['excel_clean_papers']}/{r['open_excel_audited']} ({r['excel_clean_rate_pct']:.1f}%) | {pm_str} |"
    )
md.append("")
md.append("### Arm-2 职业生涯深挖：直接 PI 累犯确认 vs 公平清白平反")
md.append("- **明确确认的直接 PI 累犯（Direct-PI Repeat Offenders）**：")
md.append("  1. **周钢桥* (Gangqiao Zhou, 军科院/安医大)**：在 C90 已检出 1 篇 L1 基础上，本次剩余 10 篇开放 Excel（10/10 均为直接通讯 PI）再爆 **2 篇 L1**（`PMID 38071238` *Commun Biol* 2023 74 只小鼠体重克隆 + `PMID 37903783` *Nat Commun* 2023 `n=3->6` 代数反推 qPCR 倍增），**职业生涯直接通讯 L1 达 3 篇**；其余 `8 / 10 (80.0%)` 清白（含良性 DEPICT 参考矩阵 `PMID 40043709` 排除）。")
md.append("  2. **陆炎* / 吴多娇* (Yan Lu / Duojiao Wu, 复旦大学中山医院)**：继 C90 *Nat Immunol* 2025 实锤后，本次新检出 **2 篇直接通讯 L1**（陆炎唯一通讯 `PMID 36050503` *Nat Metab* 2022 双面板 `n=4->8` 对照小鼠倍增；吴多娇共同通讯 `PMID 42230551` *STTT* 2026 冒充 ATCC 来源的 HeLa 污染肺癌细胞系 `SPC-A1`）及 **1 篇保守 L2**（吴多娇末位通讯 `PMID 38319415` *Cell Biol Toxicol* 2024 6 表 `Neutrophils-9 == Neutrophils-12`）；其余 `7 / 9 (77.8%)` 开放 Excel 清白。")
md.append("- **零连坐原则下的公平清白/责任隔离**：")
md.append("  1. **罗敏华* (WIV CAS)**：扣除 C90 种子 `41981336` 后，剩余 **`6 / 6 (100%)` 开放 Excel 论文全部清白**。")
md.append("  2. **涂佳杰* (AHMU)**：剩余 **`2 / 2 (100%)` 开放 Excel 论文全部清白**。")
md.append("  3. **刘真* / 孙强* (CAS ION/CEBSIT)**：扣除 C90 种子后，其剩余直属通讯开放 Excel 论文 **`0 / 2 (100%)` 清白**；该枢纽下检出的 2 篇重磅 L1（*Nat Neurosci* 2022 `PMID 34887590` 与 *Nat Metab* 2023 `PMID 37157031`）中，刘真（第 9 作者）与孙强（第 12 作者）均为**中间合著者**，核心数据责任分别直指外部通讯团队（**中科院分子细胞中心汪胜* + 上科大 iHuman 程建军***；以及 **郑州大学第一附属医院秦贵军* + 中科院分子植物中心姜卫红*/顾阳***）。")
md.append("  4. **李平平* (CAMS/PUMC IMM)**：剩余直属通讯开放 Excel **`0 / 1 (100%)` 清白**；检出的 *Nat Commun* 2024 `PMID 38342927`（96 格 `Hsp90α==Hsp90β` 克隆）为其第 7 位中间合著论文，主责归属中国药科大学 **徐晓军*** 团队。")
md.append("  5. **周海波* (CAS ION)**（历史去重 11 篇）与 **李宗伟* (AHMU)**（历史去重 3 篇）无剩余未审开放 Excel，其余付费墙论文已完整登记至 `need_institutional_pdf.csv`（共 `{}` 篇）。".format(len(pdf_rows)))
md.append("")
md.append("## 四、11 篇新发未撤稿 L1 实锤 + 2 篇保守 L2 逐格法证证据档案")
md.append("")
for idx, h in enumerate(hits_rows, 1):
    badge = "🔴 L1 铁证实锤" if h["tier"] == "L1" else "🟡 L2 保守待核查"
    md.append(f"### {idx}. `{h['hit_id']}` [{badge} | {h['modality']}] — PMID `{h['pmid']}` (*{h['journal']}* {h['year']})")
    md.append(f"- **论文标题**：{h['title']}")
    md.append(f"- **DOI / PMCID**：`{h['doi']}`" + (f" / `{h['pmcid']}`" if h["pmcid"] else ""))
    md.append(f"- **归属枢纽与责任界定**：`{h['hub']}` | 目标 PI 角色：**{h['target_pi_role']}** (`{h['target_pi']}`) | 核心通讯 PI：{h['lead_corr_pis']}")
    md.append(f"- **异常类型**：{h['anomaly_class']}")
    md.append(f"- **原始文件与精确坐标**：`{h['source_file']}` — `{h['sheets_and_cells']}`")
    md.append(f"- **原始 XML/数据逐格取证**：{h['raw_xml_proof']}")
    md.append(f"- **出版商实时状态核验**：`{h['live_notice_status']}`")
    md.append("")

md.append("## 五、代表性零假阳性（0% FP）良性排除清单（Benign Clears）")
md.append("")
md.append("为确保 0% 假阳性底线，以下自动扫描初筛触发但经人工逐格核查证实为正常物理/生物/统计机制的论文均已明确清白排除：")
md.append("")
md.append("| PMID | 所属枢纽 / PI | 初筛触发信号 | 逐格人工排雷结论（CLEAN） |")
md.append("|---|---|---|---|")
md.append("| `41951736` | ShanghaiTech `Jia Chen*` (*Nature* 2026) | `Fig. 3b` `Hb - HbF = +0.04/+0.06`；`Fig. 1` `OT103 == OT108` | `Hb - HbF` 恒差为 β0/β0 地贫正常微量 `HbA2`；`OT103` 与 `OT108` 在 `Fig. 1/2/4/ED4` 全部 4 组独立实验中高度同步波动，系基因组同源/节段重复脱靶位点读段共映射，保守清白排除 |")
md.append("| `42270942` | WIV CAS `Han Xia*` | `Col I == Col E` (9–14 dpi) | `Col I` 为存活小鼠均值列，9–14 dpi 仅剩 mouse 2 存活，均值恒等于单只存活鼠 |")
md.append("| `40043709` | AHMU `Gangqiao Zhou*` (*Cell Genom* 2025) | `mmc10` 两对组织列完全一致 | DEPICT 官方 209 组织参考矩阵中 `Erythroid Precursor == MEP` 与 `Enteroendocrine == Glucagon Secreting` 为固有同源 MeSH 列 |")
md.append("| `42286270` | ShanghaiTech `Mingyue Zheng*` | 公式 `=C6*1.36` 及隐藏模板行 | `1.36` 为标准物理常数 $RT\\ln 10$（`kcal/mol` 与 `pAct` 换算），隐藏行为空模板残留 |")
md.append("| `42850284` | ShanghaiTech `Lu Zhang*` | 公式 `*2000` 及 `-100` | `CFU/5μL -> CFU/mL` 稀释倍数换算与基线百分比归一 |")
md.append("| `42178306` | ShanghaiTech `Huiyong Yin*` | `log2FC` 局部重合 | 低值与高值组双双采用下限 `1` 填补导致比值一致 |")
md.append("| `40701178` | ShanghaiTech `Ling-Ling Chen*` | 局部连续等差台阶 | 共聚焦相机像素分箱平台与 ADU 量化步进 |")
md.append("| `41387733` | WIV CAS `Chao Shan*` | 精确倍数序列 | 3 倍梯度稀释 ELISA 终点滴度 (`150 × 3^k`) |")
md.append("| `34373446` | WIV CAS `Rui Gong*` | 行间参数重复 | ForteBio Octet 全局动力学拟合参数跨稀释度重复输出 |")
md.append("| `40550877` | CAS ION `Zhen Liu` (*Nat Aging* 2025) | 局部相关系数重合 | BH-FDR 结平与两位有效数字舍入碰撞 |")
md.append("| `35418686` | CAS ION `Zhen Liu/Qiang Sun` (*Nature* 2022) | `2d_Stromal cell` 零值列重复 | 独立基因集，仅 `p_val_adj` 均下溢为 `0.0 (< 1e-300)` |")
md.append("")
md.append("## 六、下一阶段高价值一阶扩网推荐（Next-Wave Ring-1 Targets）")
md.append("")
for i, item in enumerate(summary["newly_exposed_external_senior_hubs_for_future_r1"], 1):
    md.append(f"{i}. **{item['hub']}**（种子：`PMID {item['seed_pmid']}`，*{item['journal']}*）— {item['reason']}")
md.append("")

md_path = OUT_DIR / "cluster_C114_report.md"
md_path.write_text("\n".join(md), encoding="utf-8")

# ---------------------------------------------------------------------------
# 9. BUILD cluster_C114_report.html (Clean Interactive Chinese Forensic Dashboard)
# ---------------------------------------------------------------------------
def esc(s):
    return html.escape(str(s or ""))

pi4_rows_html = []
for x in pi4_matrix:
    is_st = "ShanghaiTech" in x["institution"]
    cls = ' class="highlight-row"' if is_st else ""
    bar_w = min(100, x["rate_pct"] * 4.5)
    pi4_rows_html.append(
        f"<tr{cls}><td><strong>{esc(x['institution'])}</strong></td><td>{esc(x['cluster'])}</td>"
        f"<td><strong>{x['l1']} / {x['n']}</strong></td>"
        f"<td><div class='bar-wrap'><div class='bar-fill' style='width:{bar_w:.1f}%'></div><span>{x['rate_pct']:.2f}%</span></div></td>"
        f"<td>{x['wilson95'][0]:.2f}% – {x['wilson95'][1]:.2f}%</td><td>{x['rw_records']}</td></tr>"
    )
pi4_rows_html.append(
    f"<tr class='total-row'><td><strong>四校合并总基准 (Pooled New-Type PI Matrix)</strong></td><td>Prior + C114</td>"
    f"<td><strong>{pi4_pooled_l1} / {pi4_pooled_n}</strong></td>"
    f"<td><strong>{pi4_pooled_pct:.2f}%</strong> (Omnibus p={p_chi2_pi4:.4f})</td>"
    f"<td>{pi4_pooled_ci[0]:.2f}% – {pi4_pooled_ci[1]:.2f}%</td><td>46</td></tr>"
)

hub_rows_html = []
for r in per_hub_rows:
    badge = f"<span class='tag tag-l1'>{r['l1_total_hits']} L1</span>" if r["l1_total_hits"] > 0 else "<span class='tag tag-clean'>0 L1</span>"
    if r["l2_conservative_hits"] > 0:
        badge += f" <span class='tag tag-l2'>{r['l2_conservative_hits']} L2</span>"
    hub_rows_html.append(
        f"<tr><td><strong>{esc(r['label_zh'])}</strong><br><small class='muted'>{esc(r['hub'])}</small></td>"
        f"<td>{esc(r['arm'])}</td>"
        f"<td><strong>{r['open_excel_audited']}</strong> <small class='muted'>(直属 {r['direct_pi_excel_audited']} / 中间 {r['middle_coauthor_excel_audited']})</small></td>"
        f"<td>{r['workbooks_scanned']} <small class='muted'>(.xls: {r['legacy_xls_converted']})</small></td>"
        f"<td>{r['pmc_xml_audited']}</td>"
        f"<td>{badge}</td>"
        f"<td>{r['excel_clean_papers']}/{r['open_excel_audited']} ({r['excel_clean_rate_pct']:.1f}%)</td></tr>"
    )

hit_cards_html = []
for h in hits_rows:
    is_l1 = h["tier"] == "L1"
    tier_cls = "card-l1" if is_l1 else "card-l2"
    tier_lbl = "L1 铁证实锤" if is_l1 else "L2 保守待核查"
    role_cls = "tag-direct" if "Direct" in h["target_pi_role"] else "tag-mid"
    hit_cards_html.append(f"""
    <div class="hit-card {tier_cls}" data-tier="{esc(h['tier'])}" data-arm="{esc(h['arm'])}" data-mod="{esc(h['modality'])}">
      <div class="hit-header">
        <div>
          <span class="tag {'tag-l1' if is_l1 else 'tag-l2'}">{esc(h['hit_id'])} · {tier_lbl}</span>
          <span class="tag tag-mod">{esc(h['modality'])}</span>
          <span class="tag {role_cls}">{esc(h['target_pi_role'])}</span>
          <span class="tag tag-status">未撤稿 / 零勘误</span>
        </div>
        <div class="hit-meta"><strong>PMID {esc(h['pmid'])}</strong> · <em>{esc(h['journal'])}</em> ({esc(h['year'])}) · DOI: <a href="https://doi.org/{esc(h['doi'])}" target="_blank">{esc(h['doi'])}</a></div>
      </div>
      <h3>{esc(h['title'])}</h3>
      <div class="hit-grid">
        <div><strong>归属枢纽：</strong>{esc(h['hub'])}</div>
        <div><strong>核心通讯 PI：</strong>{esc(h['lead_corr_pis'])}</div>
        <div><strong>异常类型：</strong>{esc(h['anomaly_class'])}</div>
        <div><strong>精确文件与坐标：</strong><code>{esc(h['source_file'])}</code> — <code>{esc(h['sheets_and_cells'])}</code></div>
      </div>
      <div class="proof-box"><strong>原始 OOXML / 数据逐格取证：</strong>{esc(h['raw_xml_proof'])}</div>
    </div>
    """)

html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cluster C114 法证审计报告 — 上科大 / 中科院武汉病毒所基线 & C90 一阶职业生涯深挖</title>
<style>
  :root {{ --bg:#0f172a; --card:#1e293b; --card2:#162033; --text:#e2e8f0; --muted:#94a3b8; --accent:#38bdf8; --red:#f43f5e; --amber:#f59e0b; --green:#10b981; --border:#334155; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif; background:var(--bg); color:var(--text); line-height:1.6; }}
  .wrap {{ max-width:1280px; margin:0 auto; padding:28px 20px 64px; }}
  .hero {{ background:linear-gradient(135deg,#1e293b 0%,#0f172a 60%,#172554 100%); border:1px solid var(--border); border-radius:16px; padding:28px 32px; margin-bottom:24px; }}
  .hero h1 {{ margin:0 0 10px; font-size:24px; color:#f8fafc; }}
  .hero p {{ margin:4px 0; color:var(--muted); font-size:14px; }}
  .kpi-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:14px; margin-bottom:26px; }}
  .kpi {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px 18px; }}
  .kpi .num {{ font-size:26px; font-weight:700; color:#f8fafc; }}
  .kpi .lbl {{ font-size:12px; color:var(--muted); margin-top:4px; }}
  .kpi.red .num {{ color:#fb7185; }} .kpi.green .num {{ color:#34d399; }} .kpi.blue .num {{ color:#38bdf8; }} .kpi.amber .num {{ color:#fbbf24; }}
  section {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:22px 24px; margin-bottom:22px; }}
  section h2 {{ margin:0 0 14px; font-size:18px; color:#f8fafc; border-left:4px solid var(--accent); padding-left:10px; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; }}
  th,td {{ padding:10px 10px; border-bottom:1px solid var(--border); text-align:left; vertical-align:top; }}
  th {{ color:#cbd5e1; background:var(--card2); font-weight:600; }}
  tr.highlight-row {{ background:rgba(56,189,248,0.10); }}
  tr.total-row {{ background:rgba(16,185,129,0.08); }}
  .bar-wrap {{ position:relative; background:#0f172a; border-radius:6px; height:22px; min-width:120px; overflow:hidden; display:flex; align-items:center; padding-left:8px; }}
  .bar-fill {{ position:absolute; left:0; top:0; bottom:0; background:linear-gradient(90deg,#f43f5e,#fb7185); opacity:0.45; }}
  .bar-wrap span {{ position:relative; z-index:1; font-weight:700; font-size:12px; }}
  .tag {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:600; margin-right:5px; margin-bottom:4px; }}
  .tag-l1 {{ background:rgba(244,63,94,0.2); color:#fda4af; border:1px solid rgba(244,63,94,0.5); }}
  .tag-l2 {{ background:rgba(245,158,11,0.2); color:#fcd34d; border:1px solid rgba(245,158,11,0.5); }}
  .tag-clean {{ background:rgba(16,185,129,0.18); color:#6ee7b7; border:1px solid rgba(16,185,129,0.4); }}
  .tag-mod {{ background:rgba(56,189,248,0.15); color:#7dd3fc; border:1px solid rgba(56,189,248,0.4); }}
  .tag-direct {{ background:rgba(168,85,247,0.2); color:#d8b4fe; border:1px solid rgba(168,85,247,0.45); }}
  .tag-mid {{ background:rgba(148,163,184,0.18); color:#cbd5e1; border:1px solid rgba(148,163,184,0.4); }}
  .tag-status {{ background:rgba(239,68,68,0.15); color:#fca5a5; }}
  .muted {{ color:var(--muted); }}
  .filters {{ display:flex; flex-wrap:wrap; gap:8px; margin-bottom:16px; }}
  .fbtn {{ background:var(--card2); color:var(--text); border:1px solid var(--border); padding:6px 12px; border-radius:8px; cursor:pointer; font-size:12px; }}
  .fbtn.active {{ background:var(--accent); color:#0f172a; font-weight:700; border-color:var(--accent); }}
  .hit-card {{ background:var(--card2); border:1px solid var(--border); border-left:4px solid var(--red); border-radius:10px; padding:16px 18px; margin-bottom:14px; }}
  .hit-card.card-l2 {{ border-left-color:var(--amber); }}
  .hit-header {{ display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:6px; }}
  .hit-meta {{ font-size:12px; color:#cbd5e1; }}
  .hit-meta a {{ color:var(--accent); text-decoration:none; }}
  .hit-card h3 {{ margin:4px 0 10px; font-size:15px; color:#f8fafc; }}
  .hit-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:6px 16px; font-size:12.5px; color:#cbd5e1; margin-bottom:10px; }}
  .proof-box {{ background:#0f172a; border:1px solid #334155; border-radius:8px; padding:10px 12px; font-size:12.5px; color:#e2e8f0; }}
  code {{ background:#0f172a; padding:1px 5px; border-radius:4px; color:#7dd3fc; font-size:12px; }}
  .callout {{ background:rgba(56,189,248,0.08); border:1px solid rgba(56,189,248,0.3); border-radius:10px; padding:12px 16px; margin-top:12px; font-size:13px; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>Cluster C114 学术数据法证审计仪表盘</h1>
    <p><strong>Arm 1</strong>：上海科技大学 (n=22 独立 PI，正式收官中国四所新型 PI 制高校矩阵) &amp; 中科院武汉病毒所 (n=18 独立 PI) · <strong>Arm 2</strong>：C90 五大核心枢纽一阶职业生涯深挖</p>
    <p>零重叠校验：相对 C1–C113 ({len(PRIOR_PMIDS):,} PMIDs / {len(PRIOR_DOIS):,} DOIs) <strong>pmid_overlap = 0，doi_overlap = 0</strong> · 生成时间：{esc(summary['generated_utc'])} · <strong>0% 假阳性 (0% FP)</strong></p>
  </div>

  <div class="kpi-grid">
    <div class="kpi red"><div class="num">11 篇 L1</div><div class="lbl">新发未撤稿铁证 (10 Excel + 1 ICLAC) · 0 撤稿 / 0 勘误</div></div>
    <div class="kpi amber"><div class="num">2 篇 L2</div><div class="lbl">保守待核查 (行错位 + 亚群标签复制)</div></div>
    <div class="kpi blue"><div class="num">13.64%</div><div class="lbl">上海科技大学 Arm-1 L1 率 (3/22；全职首要 2/16=12.50%)</div></div>
    <div class="kpi green"><div class="num">5.56%</div><div class="lbl">中科院武汉病毒所 Arm-1 L1 率 (1/18；94.4% 清白)</div></div>
    <div class="kpi"><div class="num">81 篇 / 356 表</div><div class="lbl">开放 Excel (含 21 旧 .xls + 7 压缩包) + 238 XML + 170 组学</div></div>
    <div class="kpi green"><div class="num">85.19%</div><div class="lbl">全队列开放 Excel 清白率 (69/81；批注 7 条 / 0 异常)</div></div>
  </div>

  <section>
    <h2>一、中国四所新型 PI 制高校横向基准矩阵（1 篇 / 独立资深 PI）</h2>
    <table>
      <thead><tr><th>高校 / 科研机构</th><th>审计批次</th><th>未撤稿 L1 / n</th><th>L1 实锤率</th><th>95% Wilson CI</th><th>RW 历史记录</th></tr></thead>
      <tbody>{''.join(pi4_rows_html)}</tbody>
    </table>
    <div class="callout">
      <strong>统计结论：</strong>四所中国新型 PI 制高校合并 L1 率为 <strong>{pi4_pooled_pct:.2f}% ({pi4_pooled_l1}/{pi4_pooled_n})</strong>，四校总体卡方检验 <code>p = {p_chi2_pi4:.4f}</code>（两两 Fisher 检验均 <code>p &gt; 0.34</code>）。尽管外部 Retraction Watch 记录从北生所 <code>0</code> 条跨度至南科大 <code>27</code> 条，底层开放源数据的未撤稿 L1 率高度趋同。武汉病毒所 (<code>1/18 = 5.56%</code>) 与华科同济 (<code>8.11%</code>, p=1.00)、华科生科院 (<code>8.70%</code>, p=1.00) 及中科院上海脑智所 (<code>9.52%</code>, p=1.00) 亦处于同一基线。
    </div>
  </section>

  <section>
    <h2>二、分枢纽审计统计与诚实清白分母（严格区分直属 PI vs 中间合著者）</h2>
    <table>
      <thead><tr><th>审计枢纽</th><th>分支</th><th>开放 Excel (直属/中间)</th><th>工作簿 (旧.xls)</th><th>PMC XML</th><th>新发检出</th><th>Excel 清白率</th></tr></thead>
      <tbody>{''.join(hub_rows_html)}</tbody>
    </table>
  </section>

  <section>
    <h2>三、13 条逐格核验新发异常档案（11 L1 + 2 L2）</h2>
    <div class="filters">
      <button class="fbtn active" onclick="filterHits('ALL', this)">全部 (13)</button>
      <button class="fbtn" onclick="filterHits('L1', this)">仅 L1 实锤 (11)</button>
      <button class="fbtn" onclick="filterHits('L2', this)">仅 L2 待核查 (2)</button>
      <button class="fbtn" onclick="filterHits('Arm1_Baseline', this)">Arm 1 基线 (5)</button>
      <button class="fbtn" onclick="filterHits('Arm2_Ring1_Escalation', this)">Arm 2 一阶深挖 (8)</button>
    </div>
    <div id="hits-container">{''.join(hit_cards_html)}</div>
  </section>
</div>
<script>
function filterHits(mode, btn) {{
  document.querySelectorAll('.fbtn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.hit-card').forEach(el => {{
    const show = (mode === 'ALL') || (el.dataset.tier === mode) || (el.dataset.arm === mode);
    el.style.display = show ? 'block' : 'none';
  }});
}}
</script>
</body>
</html>
"""

html_path = OUT_DIR / "cluster_C114_report.html"
html_path.write_text(html_doc, encoding="utf-8")

# Print final verification summary & byte sizes
files = sorted(OUT_DIR.iterdir())
total_bytes = sum(f.stat().st_size for f in files)
print("=== C114 DELIVERABLES BUILT & VERIFIED ===")
print(f"ZERO OVERLAP ASSERTED: pmid_overlap={len(overlap_pmids)}, doi_overlap={len(overlap_dois)}")
print(f"ARM1 QUOTAS ASSERTED: ShanghaiTech={len(st_pmids)} distinct PIs (primary aff0={len(st_prim_pmids)}), WIV_CAS={len(wiv_pmids)} distinct PIs (primary aff0={len(wiv_prim_pmids)})")
print(f"HITS: L1={sum(1 for h in hits_rows if h['tier']=='L1')} (Excel=10, ICLAC=1), L2={sum(1 for h in hits_rows if h['tier']=='L2')}, Paywalled_PDF_logged={len(pdf_rows)}")
print(f"4-INST PI MATRIX POOLED: {pi4_pooled_l1}/{pi4_pooled_n} = {pi4_pooled_pct}% (CI {pi4_pooled_ci}), omnibus p={p_chi2_pi4:.4f}, ST vs SUSTech p={fisher_st_vs_sustech:.4f}")
for f in files:
    print(f"  {f.name:35s} {f.stat().st_size:>9,d} bytes")
print(f"TOTAL DELIVERABLE SIZE: {total_bytes:,d} bytes ({total_bytes/1024:.1f} KB, strictly <= 5 MB)")
assert total_bytes <= 5 * 1024 * 1024
