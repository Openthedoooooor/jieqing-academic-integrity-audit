#!/usr/bin/env python3
"""Build verified zero-FP Wave-5 R1 Seek & Blastn + ICLAC v14 + ESM Harvester reports.

Merges Wave-5 Main (582 verified papers: 256 Target A C51-C64 + 326 Target B)
and Wave-5 Target B Top-Up (200 verified strictly unflagged 2019-2026 Jieqing papers)
into a unified 782-paper Wave-5 cohort (cumulative 3,870 unique BLAST-audited papers, 0 overlap).

Outputs all 5 compact (<500 KB total) deliverables into:
  /home/auditor/data4/paper_audit/sweep_seq_jieqing_wave5/
    - wave5_seq_summary.json
    - verified_primer_l1_wave5.csv  (explicit tier='L1', modality='Primer/shRNA BLAST (R1)')
    - iclac_hits_wave5.csv          (explicit tier='L2'/'L3', modality='ICLAC Misidentified Cell Lines')
    - wave5_seq_report.md
    - wave5_seq_report.html
"""

from __future__ import annotations

import csv
import html
import json
import os
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime, timezone
from typing import Any, Dict, List

W5_DIR = "/home/auditor/data4/paper_audit/sweep_seq_jieqing_wave5"
TB_DIR = os.path.join(W5_DIR, "topup_b")

# ---------------------------------------------------------------------------
# 1. VERIFIED L1 PRIMER / siRNA / OLIGO ERRORS (100% raw XML/ESM + Hamming verified, 0% FP)
# ---------------------------------------------------------------------------
VERIFIED_L1_UNITS: List[Dict[str, Any]] = [
    # --- TARGET A (C51-C64 Serial Excel L1 Hubs & Hotspots): 14 papers / 27 units ---
    {
        "pmcid": "PMC8786955",
        "hub_or_grant": "C51_WHU_MRI_Serial",
        "seed_pi_verified": "Xinghuan Wang (co-author, Zhongnan Hosp WHU Urology); Xinhua Zhang (corr.)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Twist (Human)",
        "claimed_species": "human",
        "actual_target": "Human POLR1F (TWISTNB)",
        "forward_seq": "GCCTAGAGTTGCCGACTTATG",
        "reverse_seq": "TGCGTTTCCTGTTAAGGTAGC",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41419_2022_4522_MOESM1_ESM.docx (Table S6/Table#7)",
        "hamming_proof": "F: 10mm vs TWIST1 (3tx), 8mm vs TWIST2 (3tx), 0mm POLR1F; R: 8mm vs TWIST1/TWIST2, 0mm POLR1F",
        "evidence_zh": "人源 qPCR 引物表（Gene (Human)）声称靶向 Twist（TWIST1/TWIST2），实测正/反向引物均 100%（0 mm）匹配人类 POLR1F（亦名 TWISTNB，RNA 聚合酶 I 亚基），与 TWIST1/TWIST2 全部转录本存在 8–10 nt 错配，属典型基因名混淆误配。",
    },
    {
        "pmcid": "PMC8786955",
        "hub_or_grant": "C51_WHU_MRI_Serial",
        "seed_pi_verified": "Xinghuan Wang (co-author, Zhongnan Hosp WHU Urology); Xinhua Zhang (corr.)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "SOD2 (Human)",
        "claimed_species": "human",
        "actual_target": "Human SOD1",
        "forward_seq": "TGTGGCCGATGTGT",
        "reverse_seq": "GCGTTTCCTGTCTTTGTACTTTC",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41419_2022_4522_MOESM1_ESM.docx (Table S6/Table#7)",
        "hamming_proof": "F(14nt): 4mm vs SOD2 (15tx), 0mm SOD1; R(23nt): 8mm vs SOD2 (15tx), 0mm SOD1",
        "evidence_zh": "同一张人源 qPCR 引物表中声称靶向线粒体 SOD2，实测 F（14 nt 截短）及 R（23 nt）均 100%（0 mm）靶向胞质 SOD1（与 SOD2 全部 15 条转录本存在 4 mm / 8 mm 错配）；注：同表 GRP78 亦为小鼠 Hspa5 序列（2/1 mm 错配人源 HSPA5）。",
    },
    # PMC10262929: 7 identical F=R pairs in one STTT 2023 Table S1 (C53 Rong Zhang, Fudan SBMS)
    *[
        {
            "pmcid": "PMC10262929",
            "hub_or_grant": "C53_Fudan_SHMC_Zhongshan",
            "seed_pi_verified": "Rong Zhang (co-author, School of Basic Medical Sciences, Fudan Univ); Chengfeng Qin / Xiaotao Duan (corr.)",
            "error_category": "SAME_STRAND_PAIR_F_EQ_R",
            "reagent_type": "qPCR_pair",
            "claimed_gene": cg,
            "claimed_species": "human",
            "actual_target": f"Identical F==R ({tgt}, plus/plus)",
            "forward_seq": sq,
            "reverse_seq": sq,
            "seq_count": 2,
            "source_channel": "ESM_docx",
            "source_file": "41392_2023_1483_MOESM1_ESM.docx (Table#0)",
            "hamming_proof": f"F == R exact duplicate ({len(sq)}nt); same-strand binding on {tgt} (0 bp convergent amplicon impossible)",
            "evidence_zh": f"STTT 2023 补充材料引物表 9 组人源 qPCR 引物中竟有 7 组（本条为 {cg}）正/反向引物列完全复制粘贴同一条序列（{sq}，F==R，而同表其余 5 组引物正反向不同，排除合并单元格解析误差），物理上绝对无法形成指数 PCR 扩增。",
        }
        for cg, tgt, sq in [
            ("hIFN-β", "Human IFNB1", "CCAACAAGTGTCTCCTCCAAATT"),
            ("hIFN-α2", "Human IFNA1/IFNA2", "GCTTGGGATGAGACCCTCCTA"),
            ("hIFN-λ4", "Human IFNL4", "CGATCCTGGAGCTGCTG"),
            ("hIFITM1", "Human IFITM1", "CCAAGGTCCACCGTGATTAAC"),
            ("hIFIT2/ISG54", "Human IFIT2", "AAGCACCTCAAAGGGCAAAAC"),
            ("hCXCL10", "Human CXCL10", "TGAAAAAGAAGGGTGAGAAGAGATG"),
            ("hGAPDH", "Human GAPDH", "CCAGGTGGTCTCCTCTGACTTC"),
        ]
    ],
    {
        "pmcid": "PMC11657131",
        "hub_or_grant": "C53_Fudan_SHMC_Zhongshan",
        "seed_pi_verified": "Guoxiang Cai (corr., Fudan Univ Shanghai Cancer Center)",
        "error_category": "SPECIES_MISMATCH",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "SLC38A2 (Human CRC DLD1/HCT116)",
        "claimed_species": "human",
        "actual_target": "Mouse Slc38a2",
        "forward_seq": "GCGTTGGCATTCAATAGCACCG",
        "reverse_seq": "TCGTAGATGGGAAGAACAGCGG",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "13045_2024_1643_MOESM2_ESM.xlsx (Table S6)",
        "hamming_proof": "F(22nt): 7mm vs Human SLC38A2 (14tx), 0mm Mouse Slc38a2; R(22nt): 2mm vs Human SLC38A2 (14tx), 0mm Mouse Slc38a2",
        "evidence_zh": "Table S6 为 14 个人源结直肠癌（DLD1/HCT116，Fig. 4E）qPCR 引物表（其余 13 组全为人源引物），唯独核心靶基因 SLC38A2 正/反向引物均为 100% 小鼠 Slc38a2 序列，正向引物与人类 SLC38A2 全部 14 条转录本存在高达 7 nt 错配。",
    },
    {
        "pmcid": "PMC13168446",
        "hub_or_grant": "C53_Fudan_SHMC_Zhongshan",
        "seed_pi_verified": "Huixiong Xu (corr., Zhongshan Hosp, Fudan Univ)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Rat_Calca (CGRP)",
        "claimed_species": "rat",
        "actual_target": "Mouse Il1b (4mm/1mm vs Rat Il1b)",
        "forward_seq": "GAAATGCCACCTTTTGACAGTG",
        "reverse_seq": "TGGATGCTCTCATCAGGACAG",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC13168446.xml (Methods)",
        "hamming_proof": "F(22nt): 9mm vs Rat Calca NM_017338.2 & 8mm vs Mouse Calca, 0mm Mouse Il1b (4mm Rat Il1b); R(21nt): 8mm vs Rat Calca, 0mm Mouse Il1b",
        "evidence_zh": "2026 年 Nature Communications 正文 Methods 声称用于检测大鼠神经痛指标 Calca（CGRP），实测引物系直接照搬文献 51 的小鼠促炎因子 Il1b 经典引物（跨库 7 篇独立论文均作 Mouse Il1b 使用），与大鼠 Calca（NM_017338.2）存在 9/8 nt 错配（既错基因又错物种）。",
    },
    {
        "pmcid": "PMC8674414",
        "hub_or_grant": "C54_SYSMH_R3",
        "seed_pi_verified": "Sifan Chen (corr., Sun Yat-sen Memorial Hosp / GMU)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Mouse Pfkl",
        "claimed_species": "mouse",
        "actual_target": "Mouse Pck1 (PEPCK)",
        "forward_seq": "ATCCCAACTCGAGATTCTGC",
        "reverse_seq": "CATGGCTGCTCCTACAAACA",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41392_2021_822_MOESM1_ESM.docx (Table#0)",
        "hamming_proof": "F(20nt): 7mm vs Mouse Pfkl (8tx), 0mm Mouse Pck1 (4tx); R(20nt): 7mm vs Mouse Pfkl (8tx), 0mm Mouse Pck1 (4tx)",
        "evidence_zh": "STTT 2021 糖脂代谢论文声称检测糖酵解关键酶 Mouse Pfkl，实测正/反向引物均 100%（0 mm）靶向相反代谢通路（糖异生）关键酶 Mouse Pck1（PEPCK），与 Pfkl 全部 8 条转录本均存在 7 nt 错配。",
    },
    {
        "pmcid": "PMC8674414",
        "hub_or_grant": "C54_SYSMH_R3",
        "seed_pi_verified": "Sifan Chen (corr., Sun Yat-sen Memorial Hosp / GMU)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Human Mafk",
        "claimed_species": "human",
        "actual_target": "Human MAFF",
        "forward_seq": "GCCCCACAACAAAACTCAGCG",
        "reverse_seq": "TGTTCTCGCTCAGCTCTCGC",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41392_2021_822_MOESM1_ESM.docx (Table#0)",
        "hamming_proof": "F(21nt): 7mm vs Human MAFK (3tx), 0mm Human MAFF (8tx); R(20nt): 5mm vs Human MAFK (3tx), 0mm Human MAFF (8tx)",
        "evidence_zh": "同一张引物表中声称靶向 Human Mafk，实测正/反向引物均 100%（0 mm）匹配人类 MAFF（不同染色体旁系同源转录因子），与 MAFK 全部 3 条转录本存在 7/5 nt 错配。",
    },
    {
        "pmcid": "PMC11550832",
        "hub_or_grant": "C54_SYSMH_R3",
        "seed_pi_verified": "Jun Shen / Lu Zhang (corr., Sun Yat-sen Memorial Hosp SYSU)",
        "error_category": "SPECIES_MISMATCH",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "GZMB (Mouse 4T1 tumor)",
        "claimed_species": "mouse",
        "actual_target": "Human GZMB",
        "forward_seq": "CCCTGGGAAAACACTCACACA",
        "reverse_seq": "GCACAACTCAATGGTACTGTCG",
        "seq_count": 2,
        "source_channel": "BioC_pdf",
        "source_file": "41467_2024_54081_MOESM1_ESM.pdf.bioc.json",
        "hamming_proof": "F(21nt): 5mm vs Mouse Gzmb (pos 2,3,8,12,18), 0mm Human GZMB; R(22nt): 8mm vs Mouse Gzmb (incl. 3'-penultimate pos 21!), 0mm Human GZMB",
        "evidence_zh": "2024 年 Nature Communications 小鼠 4T1 乳腺癌肿瘤免疫 RT-qPCR 引物表中，Actb/Ifng/Il2/Tnf 均为小鼠引物，唯独 GZMB 正/反向引物系 100% 人源 GZMB（与小鼠 Gzmb 错配 5 nt / 8 nt 且反向引物 3' 倒数第 2 位错配）；注：同课题组 2026 年 Science Advances（PMC13127589）另检出未披露 HeLa 污染细胞系 WRL-68。",
    },
    {
        "pmcid": "PMC10806020",
        "hub_or_grant": "C55_TMUCIH_TJMU",
        "seed_pi_verified": "Yongsheng Chang (corr., Tianjin Medical Univ)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "β-actin (mouse)",
        "claimed_species": "mouse",
        "actual_target": "Mouse Acta2 (α-SMA)",
        "forward_seq": "CTCCAGAACGCAAGTACTCT",
        "reverse_seq": "CCAGCTTCGTCGTATTCCTG",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41392_2023_1727_MOESM1_ESM.docx (Table#1)",
        "hamming_proof": "F(20nt): 2mm vs Mouse Actb (9tx), 0mm Mouse Acta2; R(20nt): 5mm vs Mouse Actb (9tx, pos 3,5,6,9,15), 0mm Mouse Acta2",
        "evidence_zh": "STTT 2024 脂肪性肝炎（MASH）论文声称作内参的 Mouse β-actin（Actb）引物，实测 100%（0 mm）靶向平滑肌肌动蛋白 Mouse Acta2（α-SMA，恰为肝纤维化强上调标志物！与 Actb 存在 2/5 nt 错配），作内参将导致严重定量失真。",
    },
    {
        "pmcid": "PMC11039711",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Huisheng Liu / Tao Xu / Jincun Zhao (corr., Guangzhou National Lab / GMU)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "h-CDX2",
        "claimed_species": "human",
        "actual_target": "Human ACTB/ACTG1/ACTC1",
        "forward_seq": "ACACCTTCTACAATGAGC",
        "reverse_seq": "ACGTCACACTTCATGATG",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41392_2024_1790_MOESM1_ESM.docx (Table#2)",
        "hamming_proof": "F(18nt): 6mm vs Human CDX2 (2tx), 0mm Human ACTB (23tx); R(18nt): 7mm vs Human CDX2 (2tx), 0mm Human ACTB (23tx)",
        "evidence_zh": "STTT 2024 人胰岛类器官论文 Table#2 声称靶向人源肠上皮转录因子 h-CDX2，实测正/反向引物均 100%（0 mm）靶向管家基因 β-actin（ACTB），与 CDX2 全部转录本存在 6/7 nt 错配。",
    },
    {
        "pmcid": "PMC11039711",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Huisheng Liu / Tao Xu / Jincun Zhao (corr., Guangzhou National Lab / GMU)",
        "error_category": "SAME_STRAND_PAIR",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "h-INS",
        "claimed_species": "human",
        "actual_target": "Human INS (plus/plus same strand; CROSS-PAPER COPIED in PMC11283558!)",
        "forward_seq": "AGGCCATCAAGCAGATCACT",
        "reverse_seq": "GCAGCCTTTGTGAACCAACAC",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41392_2024_1790_MOESM1_ESM.docx (Table#2)",
        "hamming_proof": "F(20nt): 0mm (+) & R(21nt): 0mm (+) on Human INS ENST00000381330.5 (both plus strand; physically non-amplifying) — IDENTICAL broken pair reused in PMC11283558!",
        "evidence_zh": "核心靶基因人胰岛素 h-INS 正/反向引物均落于 INS（ENST00000381330.5）同一条正义链（plus/plus，反向引物未取反向互补），物理上无法指数扩增；且该组完全相同的错误同链引物对被同一课题组（刘会生/徐涛）在同年 Nature Communications（PMC11283558）中跨论文原样复现！",
    },
    {
        "pmcid": "PMC11283558",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Huisheng Liu / Tao Xu (corr., Guangzhou National Lab / GMU)",
        "error_category": "SAME_STRAND_PAIR",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "INS",
        "claimed_species": "human",
        "actual_target": "Human INS (plus/plus same strand; CROSS-PAPER COPIED from/to PMC11039711!)",
        "forward_seq": "AGGCCATCAAGCAGATCACT",
        "reverse_seq": "GCAGCCTTTGTGAACCAACAC",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41467_2024_50611_MOESM7_ESM.xlsx (Sheet1)",
        "hamming_proof": "F(20nt): 0mm (+) & R(21nt): 0mm (+) on Human INS ENST00000381330.5 (plus/plus) — exact cross-paper recurrence with PMC11039711!",
        "evidence_zh": "2024 年 Nature Communications 胰腺 δ 细胞分化论文 Supplementary Table 7 复现了同课题组 STTT 2024（PMC11039711）完全相同的 INS 同链不可扩增引物对（plus/plus）。",
    },
    {
        "pmcid": "PMC11283558",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Huisheng Liu / Tao Xu (corr., Guangzhou National Lab / GMU)",
        "error_category": "SAME_STRAND_PAIR",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "PDX1",
        "claimed_species": "human",
        "actual_target": "Human PDX1 (plus/plus same strand)",
        "forward_seq": "CGTCCAGCTGCCTTTCCCAT",
        "reverse_seq": "CGGAACTTTCTATTTAGGATGTGG",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41467_2024_50611_MOESM7_ESM.xlsx (Sheet1)",
        "hamming_proof": "F(20nt): 0mm (+) & R(24nt): 0mm (+) on Human PDX1 ENST00000381033.5 (both plus strand; physically non-amplifying)",
        "evidence_zh": "同表核心胰腺祖细胞标志物 PDX1 正/反向引物亦均结合于 PDX1 正义链（plus/plus，未取反向互补），无法形成 PCR 扩增产物。",
    },
    {
        "pmcid": "PMC11283558",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Huisheng Liu / Tao Xu (corr., Guangzhou National Lab / GMU)",
        "error_category": "SAME_STRAND_PAIR_F_EQ_R",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "NKX6.1",
        "claimed_species": "human",
        "actual_target": "Identical F==R (Human NKX6-1, plus/plus)",
        "forward_seq": "GGGCTCGTTTGGCCTATTCGTT",
        "reverse_seq": "GGGCTCGTTTGGCCTATTCGTT",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41467_2024_50611_MOESM7_ESM.xlsx (Sheet1)",
        "hamming_proof": "F == R exact duplicate (22nt) on Human NKX6-1 ENST00000295886.5 (plus/plus)",
        "evidence_zh": "同表 NKX6.1 正/反向引物完全相同（F==R，GGGCTCGTTTGGCCTATTCGTT），物理上不可扩增。",
    },
    {
        "pmcid": "PMC11283558",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Huisheng Liu / Tao Xu (corr., Guangzhou National Lab / GMU)",
        "error_category": "SAME_STRAND_PAIR_F_EQ_R",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "NGN3",
        "claimed_species": "human",
        "actual_target": "Identical F==R (Human NEUROG3, plus/plus)",
        "forward_seq": "GGCTGTGGGTGCTAAGGGTAAG",
        "reverse_seq": "GGCTGTGGGTGCTAAGGGTAAG",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41467_2024_50611_MOESM7_ESM.xlsx (Sheet1)",
        "hamming_proof": "F == R exact duplicate (22nt) on Human NEUROG3 ENST00000242462.5 (plus/plus)",
        "evidence_zh": "同表 NGN3（NEUROG3）正/反向引物完全相同（F==R，GGCTGTGGGTGCTAAGGGTAAG），一张仅含数行的小表中竟出现 4 组完全不可扩增引物对（INS/PDX1/NKX6.1/NGN3）。",
    },
    {
        "pmcid": "PMC11303720",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Yuxia Zhang (corr., NSFC Jieqing 82125015, GWCMC / GMU)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Human MT-ND1",
        "claimed_species": "human",
        "actual_target": "Human MT-CO1 (Complex IV)",
        "forward_seq": "CTCTTCGTCTGATCCGTCCT",
        "reverse_seq": "TGAGGTTGCGGTCTGTTAGT",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC11303720.xml (Methods)",
        "hamming_proof": "F(20nt): 7mm vs MT-ND1, 0mm MT-CO1; R(20nt): 6mm vs MT-ND1, 0mm MT-CO1",
        "evidence_zh": "2024 年 Nature Communications 正文 Methods 声称检测线粒体复合体 I 基因 Human MT-ND1，实测正/反向引物均 100%（0 mm）靶向复合体 IV 基因 MT-CO1（与 MT-ND1 存在 7/6 nt 错配）。",
    },
    {
        "pmcid": "PMC11303720",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Yuxia Zhang (corr., NSFC Jieqing 82125015, GWCMC / GMU)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Human MT-ND2",
        "claimed_species": "human",
        "actual_target": "Human MT-CYB (Complex III)",
        "forward_seq": "GTAGACAGTCCCACCCTCAC",
        "reverse_seq": "TTGATCCCGTTTCGTGCAAG",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC11303720.xml (Methods)",
        "hamming_proof": "F(20nt): 7mm vs MT-ND2, 0mm MT-CYB; R(20nt): 7mm vs MT-ND2, 0mm MT-CYB",
        "evidence_zh": "同段紧邻声称检测线粒体复合体 I 基因 Human MT-ND2，实测正/反向引物均 100%（0 mm）靶向复合体 III 基因 MT-CYB（与 MT-ND2 存在 7/7 nt 错配），两组核心 mtRNA 引物全部张冠李戴。",
    },
    {
        "pmcid": "PMC11493980",
        "hub_or_grant": "C57_GZLab_SKLRD",
        "seed_pi_verified": "Du Feng (co-author, GMU/GZLab); Zhenyu Cai (corr., Tongji Univ)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "CTSB (Mouse)",
        "claimed_species": "mouse",
        "actual_target": "Mouse Ctsd (Cathepsin D)",
        "forward_seq": "GCTTCCGGTCTTTGACAACCT",
        "reverse_seq": "CACCAAGCATTAGTTCTCCTCC",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC11493980.xml (Methods)",
        "hamming_proof": "F(21nt): 8mm vs Mouse Ctsb (7mm Human CTSB), 0mm Mouse Ctsd; R(22nt): 8mm vs Mouse Ctsb (6mm Human CTSB), 0mm Mouse Ctsd",
        "evidence_zh": "2024 年 Cell Death & Disease 正文 Methods 声称检测溶酶体组织蛋白酶 B（CTSB），实测正/反向引物均 100%（0 mm）靶向小鼠组织蛋白酶 D（Mouse Ctsd，跨库 PMC13462883 确证作 Ctsd 使用），与人/鼠 CTSB 均存在 6–8 nt 错配。",
    },
    {
        "pmcid": "PMC9584821",
        "hub_or_grant": "C58_XMU_Lin_Liu_Wu",
        "seed_pi_verified": "Qiao Wu / Hang-zi Chen (corr., Xiamen Univ)",
        "error_category": "SPECIES_MISMATCH",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Human ARRDC1 (LX-2 cells)",
        "claimed_species": "human",
        "actual_target": "Mouse Arrdc1",
        "forward_seq": "CTTCCGAGCTATCCGGGTGA",
        "reverse_seq": "GTCCCTCAAAAGATGTGGGTG",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "42255_2022_642_MOESM2_ESM.xlsx (primer for qPCR)",
        "hamming_proof": "F(20nt): 2mm vs Human ARRDC1 (12tx, pos 1,10), 0mm Mouse Arrdc1; R(21nt): 3mm vs Human ARRDC1 (12tx, pos 2,11,14), 0mm Mouse Arrdc1",
        "evidence_zh": "2022 年 Nature Metabolism 补充材料表已严格区分 Human 与 Mouse 引物（Extended Data Fig. 1k 用于检测人肝星状细胞 LX-2 的 ARRDC1 敲低效率），但标注为 Human ARRDC1 的一对引物实测均为 100% 小鼠 Arrdc1 序列（与人类 ARRDC1 全部 12 条转录本合计存在 5 处错配）。",
    },
    {
        "pmcid": "PMC13830305",
        "hub_or_grant": "C60_CAS_IOZ_IGDB_CEMPS_CEMCS",
        "seed_pi_verified": "JianFeng Chen (corr., HIAS-UCAS / SIBCB CAS)",
        "error_category": "SPECIES_MISMATCH",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "human GAPDH",
        "claimed_species": "human",
        "actual_target": "Mouse Gapdh",
        "forward_seq": "GACAACTTTGGCATTGTGGA",
        "reverse_seq": "CATCATACTTGGCAGGTTTCTC",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC13830305.xml (Methods)",
        "hamming_proof": "F(20nt): 2mm vs Human GAPDH (11tx, pos 12,15), 0mm Mouse Gapdh; R(22nt): 2mm vs Human GAPDH (11tx, incl. 3'-proximal pos 20/22!), 0mm Mouse Gapdh",
        "evidence_zh": "2026 年 Communications Biology 正文 Methods 在同句紧邻 Mouse GAPDH 之前明确标注 human GAPDH，实测正/反向引物实为 100% 小鼠 Gapdh 序列（与人源 GAPDH 全部 11 条转录本存在 4 处错配，含反向引物 3' 端第 20/22 位关键错配）。",
    },
    {
        "pmcid": "PMC10933415",
        "hub_or_grant": "C62_SDNU_Nankai",
        "seed_pi_verified": "Jun Zhou / Yunfan Yang (corr., Nankai Univ / SDNU)",
        "error_category": "SPECIES_MISMATCH",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "IFT88 (human)",
        "claimed_species": "human",
        "actual_target": "Mouse Ift88",
        "forward_seq": "TGAGGACGACCTTTACTCTGG",
        "reverse_seq": "GAAAACCCGTGTCATTCTCCAA",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "44319_2024_92_MOESM9_ESM.docx (Table#0)",
        "hamming_proof": "F(21nt): 5mm vs Human IFT88 (7tx, pos 4,7,10,16,19), 0mm Mouse Ift88; R(22nt): 4mm vs Human IFT88 (7tx, pos 6,8,10,11), 0mm Mouse Ift88",
        "evidence_zh": "2024 年 EMBO Reports 补充材料引物表紧接在 IFT88 (mouse) 上方明确标注 IFT88 (human)，实测该组引物亦为 100% 小鼠 Ift88 序列，与人类 IFT88 全部 7 条转录本存在 5/4 nt 严重错配（含正向引物 3' 端第 19/21 位错配）。",
    },

    # --- TARGET B (Strictly Unflagged 2019-2026 NSFC Jieqing Cohort): 14 papers / 16 units ---
    {
        "pmcid": "PMC10477896",
        "hub_or_grant": "82125028",
        "seed_pi_verified": "Wen Liu (corr., Xiamen Univ, NSFC Jieqing 82125028)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "SLC25A25",
        "claimed_species": "human",
        "actual_target": "Human SLC22A5",
        "forward_seq": "GCTCATCTCTCAGGGACGAT",
        "reverse_seq": "AGCCCAAAATAGCCCACTGA",
        "seq_count": 2,
        "source_channel": "BioC_xlsx",
        "source_file": "ADVS-10-2206663-s001.xlsx.bioc.json",
        "hamming_proof": "F(20nt): 7mm vs Human SLC25A25 (12tx), 0mm Human SLC22A5 (22tx); R(20nt): 7mm vs Human SLC25A25 (12tx), 0mm Human SLC22A5 (22tx)",
        "evidence_zh": "2023 年 Advanced Science（刘文 82125028）补充引物表声称检测线粒体载体 SLC25A25，实测正/反向引物均 100%（0 mm）靶向肉碱转运体 SLC22A5（不同基因家族与染色体），与 SLC25A25 全部 12 条转录本均存在 7 nt 错配。",
    },
    {
        "pmcid": "PMC11467389",
        "hub_or_grant": "81825005",
        "seed_pi_verified": "Ling Ye / Yu Shi (corr., West China Hosp Stomatology SCU, 81825005)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Bglap (Osteocalcin)",
        "claimed_species": "mouse",
        "actual_target": "Mouse Runx2",
        "forward_seq": "CCAACCGAGTCATTTAAGGCT",
        "reverse_seq": "GCTCACGTCGCTCATCTTG",
        "seq_count": 2,
        "source_channel": "BioC_pdf",
        "source_file": "44319_2024_237_MOESM1_ESM.pdf.bioc.json",
        "hamming_proof": "F(21nt): 9mm vs Mouse Bglap (2tx), 0mm Mouse Runx2 (14tx); R(19nt): 6mm vs Mouse Bglap (2tx), 0mm Mouse Runx2 (14tx)",
        "evidence_zh": "2024 年 EMBO Reports 成骨代谢论文补充材料声称检测晚期成骨标志物骨钙素 Bglap，实测正/反向引物均 100%（0 mm）靶向早期成骨转录因子 Runx2（与 Bglap 存在 9/6 nt 错配）。",
    },
    {
        "pmcid": "PMC9085743",
        "hub_or_grant": "81625022",
        "seed_pi_verified": "Dalei Wu / Cheng Luo / Fraydoon Rastinejad (corr., Shandong Univ, 81625022)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "TCF20",
        "claimed_species": "human",
        "actual_target": "Human IFIT1",
        "forward_seq": "GGTCGGTTTCAGGAATTTCA",
        "reverse_seq": "GCCCGCTCATAGTACTCCAG",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC9085743.xml (Methods)",
        "hamming_proof": "F(20nt): 6mm vs Human TCF20 (7tx), 0mm Human IFIT1 (2tx); R(20nt): 6mm vs Human TCF20 (7tx), 0mm Human IFIT1 (2tx)",
        "evidence_zh": "2022 年 Nature Communications 正文 Methods 声称检测 TCF20，实测正/反向引物均 100%（0 mm）靶向干扰素诱导基因 Human IFIT1（与 TCF20 存在 6/6 nt 错配，且同句后方另列有一对不同序列的 IFIT1 引物）。",
    },
    {
        "pmcid": "PMC10366100",
        "hub_or_grant": "81725021",
        "seed_pi_verified": "Yonghui Zhang / Qingyi Tong (corr., HUST Tongji School of Pharmacy, 81725021)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "Sh3bp5",
        "claimed_species": "mouse",
        "actual_target": "Mouse Sh3bp5l",
        "forward_seq": "GGAGATGGTCTTTGTGGCTGAG",
        "reverse_seq": "GTTCACCTCGAAGCCGCTCTTC",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41421_2023_578_MOESM3_ESM.xlsx (Table S2)",
        "hamming_proof": "F(22nt): 6mm vs Mouse Sh3bp5 (4tx), 0mm Mouse Sh3bp5l (5tx); R(22nt): 8mm vs Mouse Sh3bp5 (4tx), 0mm Mouse Sh3bp5l (5tx)",
        "evidence_zh": "2023 年 Cell Discovery 补充引物表 Table S2 声称检测小鼠 Sh3bp5，实测正/反向引物均 100%（0 mm）靶向位于不同染色体的旁系基因 Mouse Sh3bp5l（与 Sh3bp5 全部 4 条转录本存在 6/8 nt 错配）。",
    },
    {
        "pmcid": "PMC11785523",
        "hub_or_grant": "81625002",
        "seed_pi_verified": "Jun Pu (corr., Renji Hosp SJTU School of Medicine, 81625002)",
        "error_category": "CHIMERIC_PRIMER_PAIR",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "CCL2 (human)",
        "claimed_species": "human",
        "actual_target": "F=Human CCL2 + R=Human S100A4 Forward (copied from Row 2!)",
        "forward_seq": "TCTCGCCTCCAGCATGAAAG",
        "reverse_seq": "TTCTTGGTTTGATCCTGACTGC",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41590_2024_2059_MOESM13_ESM.xlsx (Table S11)",
        "hamming_proof": "F(20nt): 0mm (+) CCL2; R(22nt): 6mm vs CCL2 (3tx), 0mm (+) S100A4 (exact copy of S100A4 Forward in Row 2 of same sheet -> 0 common amplicon)",
        "evidence_zh": "2025 年 Nature Immunology Table S11 中 CCL2 (human) 反向引物列误将同表第 2 行 S100A4 (human) Forward（TTCTTGGTTTGATCCTGACTGC）原样粘入，导致 CCL2-F + S100A4-F 嵌合配对在全转录组无共同扩增子。",
    },
    {
        "pmcid": "PMC7181851",
        "hub_or_grant": "81625018",
        "seed_pi_verified": "Lijun Jia / Lihui Li (corr., SHUTCM / FUSCC, 81625018)",
        "error_category": "WRONG_GENE",
        "reagent_type": "siRNA",
        "claimed_gene": "Cul2 (Human siRNA)",
        "claimed_species": "human",
        "actual_target": "Human UBE2M (Ubc12)",
        "forward_seq": "GGGCTTCTACAAGAGTGGGAAGTTT",
        "reverse_seq": "",
        "seq_count": 1,
        "source_channel": "ESM_docx",
        "source_file": "41392_2020_140_MOESM1_ESM.docx (Methods Para#23)",
        "hamming_proof": "siRNA(25nt): 10mm vs Human CUL2 (49tx), 25/25 0mm (+) Human UBE2M (ENST00000593801.1); all other 8 siRNAs in Para#23 match their claimed genes",
        "evidence_zh": "2020 年 STTT 补充 Methods 所列 9 条 Cullin/CRL 通路 siRNA 中其余 8 条均准确匹配，唯独声称敲低 Cul2 的 25 nt siRNA（5'-GGGCUUCUACAAGAGUGGGAAGUTT-3'）实测 25/25（0 mm）靶向 NEDD8 结合酶 Human UBE2M（与 CUL2 全部 49 条转录本存在 10 nt 错配）。",
    },
    {
        "pmcid": "PMC6585145",
        "hub_or_grant": "81825016",
        "seed_pi_verified": "Tianxin Lin / Jian Huang / Xu Chen (corr., Sun Yat-sen Memorial Hosp SYSU, 81825016)",
        "error_category": "WRONG_GENE",
        "reagent_type": "FRET_oligo",
        "claimed_gene": "LBCS-2 (lncRNA LBCS FRET oligo)",
        "claimed_species": "human",
        "actual_target": "Human ACTB/ACTC1 (β-actin)",
        "forward_seq": "CTCATTGTAGAAGGTGTGGTGCCA",
        "reverse_seq": "",
        "seq_count": 1,
        "source_channel": "ESM_docx",
        "source_file": "12943_2019_1037_MOESM14_ESM.docx (Table S10)",
        "hamming_proof": "Oligo(24nt, 5'-TAMRA): 9mm vs LNC-LBCS (32tx), 24/24 0mm (-) Human ACTB/ACTC1 (while LBCS-1/LBCS-3/LBCS-F/R all 0mm LNC-LBCS)",
        "evidence_zh": "2019 年 Molecular Cancer Table S10（FRET RNA-RNA 结合验证探针表）中 LBCS-1/LBCS-3 均 0 mm 匹配 LNC-LBCS，唯独 LBCS-2（5'-TAMRA）实为 24/24（0 mm）人源 β-actin（ACTB）反向引物序列（与 LNC-LBCS 全部 32 条转录本存在 9 nt 错配）。",
    },
    {
        "pmcid": "PMC6585145",
        "hub_or_grant": "81825016",
        "seed_pi_verified": "Tianxin Lin / Jian Huang / Xu Chen (corr., Sun Yat-sen Memorial Hosp SYSU, 81825016)",
        "error_category": "WRONG_GENE",
        "reagent_type": "FRET_oligo",
        "claimed_gene": "AR-2 & AR-3 (AR 5'-UTR FRET oligos)",
        "claimed_species": "human",
        "actual_target": "Human RNU6-1 (U6 snRNA, duplicated as both AR-2 & AR-3!)",
        "forward_seq": "CACGAATTTGCGTGTCATCCTT",
        "reverse_seq": "",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "12943_2019_1037_MOESM14_ESM.docx (Table S10)",
        "hamming_proof": "Oligo(22nt, 5'-FAM, identical for both AR-2 & AR-3): 8mm vs Human AR (8tx), 22/22 0mm (-) Human RNU6-1/U6 snRNA",
        "evidence_zh": "同一张 FRET 探针表中声称靶向雄激素受体 AR 5'-UTR 的 AR-2 与 AR-3（5'-FAM）不仅彼此完全重复，且实测 22/22（0 mm）为经典人源 U6 snRNA（RNU6-1）内参引物（与 AR 全部 8 条转录本存在 8 nt 错配）。",
    },
    {
        "pmcid": "PMC12381121",
        "hub_or_grant": "81825016",
        "seed_pi_verified": "Tianxin Lin / Xu Chen (corr., Sun Yat-sen Memorial Hosp SYSU, 81825016 — 2nd L1 paper in same lab!)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "GFP",
        "claimed_species": "human",
        "actual_target": "Human RB1 (written with U instead of T!)",
        "forward_seq": "CAGAAGGTCTGCCAACACCAAC",
        "reverse_seq": "TTGAGCACACGGTCGCTGTTAC",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41467_2025_63377_MOESM3_ESM.xlsx (Supplementary Data 4)",
        "hamming_proof": "F(22nt): 9mm vs pEGFP-N1 U55762.1, 0mm (+) Human RB1 (13tx); R(22nt): 9mm vs pEGFP-N1 U55762.1, 0mm (-) Human RB1 (13tx)",
        "evidence_zh": "2025 年 Nature Communications（同为林天歆/陈旭 81825016 课题组）Supplementary Data 4 声称检测基因环路报告基因 GFP（且 DNA 引物竟误用 RNA 碱基 U 书写），实测正/反向引物均 22/22（0 mm）靶向抑癌基因 Human RB1（与 pEGFP-N1 存在 9/9 nt 错配）。",
    },
    {
        "pmcid": "PMC12381121",
        "hub_or_grant": "81825016",
        "seed_pi_verified": "Tianxin Lin / Xu Chen (corr., Sun Yat-sen Memorial Hosp SYSU, 81825016 — 2nd L1 paper in same lab!)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "MAX",
        "claimed_species": "human",
        "actual_target": "pEGFP-N1 / EGFP (same + strand, swapped from GFP!)",
        "forward_seq": "CCTGAAGTTCATCTGCACCAC",
        "reverse_seq": "CAACGAGAAGCGCGATCACAT",
        "seq_count": 2,
        "source_channel": "ESM_xlsx",
        "source_file": "41467_2025_63377_MOESM3_ESM.xlsx (Supplementary Data 4)",
        "hamming_proof": "F(21nt): 7mm vs Human MAX (19tx, incl. 3'-end pos 21), 0mm (+) pEGFP-N1 U55762.1@809; R(21nt): 8mm vs Human MAX (19tx), 0mm (+) pEGFP-N1@1313 (same strand!)",
        "evidence_zh": "同一张引物表（仅 5 个基因！）中声称靶向 Human MAX 的引物对实为 EGFP（pEGFP-N1，U55762.1）序列（与 MAX 全部 19 条转录本存在 7/8 nt 错配，且两条 EGFP 引物均落于正义链 +/+），与上条 GFP→RB1 形成双向串行/错贴。",
    },
    {
        "pmcid": "PMC10625632",
        "hub_or_grant": "81825016",
        "seed_pi_verified": "Changhao Chen / Shanqing Li (corr., PUMCH / SYSMH SYSU, 81825016 — 3rd 81825016 L1 paper!)",
        "error_category": "SAME_STRAND_PAIR_F_EQ_R",
        "reagent_type": "siRNA_duplex",
        "claimed_gene": "si-hnRNPA2B1#1",
        "claimed_species": "human",
        "actual_target": "Identical Sense == Antisense (Human HNRNPA2B1; cannot anneal)",
        "forward_seq": "GCAATTCATTGAGCGCATTTT",
        "reverse_seq": "GCAATTCATTGAGCGCATTTT",
        "seq_count": 2,
        "source_channel": "BioC_docx",
        "source_file": "41392_2023_1685_MOESM1_ESM.docx.bioc.json",
        "hamming_proof": "sense == antisense exact duplicate (GCAAUUCAUUGAGCGCAUUTT == GCAAUUCAUUGAGCGCAUUTT); all other 6 siRNA duplexes in same table have proper reverse-complement antisense strands",
        "evidence_zh": "2023 年 STTT（同样标注 81825016 基金）补充材料 siRNA 表中，核心机制蛋白 si-hnRNPA2B1#1 的正义链与反义链完全相同（GCAAUUCAUUGAGCGCAUUTT），无法互补配对退火形成双链 siRNA（同表其余 6 组 siRNA 均为正常互补双链）。",
    },
    {
        "pmcid": "PMC6347643",
        "hub_or_grant": "81825014",
        "seed_pi_verified": "Lingqiang Zhang / Yu Wang (corr., Beijing Inst of Lifeomics, 81825014)",
        "error_category": "WRONG_GENE",
        "reagent_type": "siRNA",
        "claimed_gene": "Oct-1 siRNA (POU2F1)",
        "claimed_species": "human",
        "actual_target": "Human POU2AF1 (OCA-B / BOB-1)",
        "forward_seq": "CACCTTACACCGAGTATGT",
        "reverse_seq": "",
        "seq_count": 1,
        "source_channel": "PMC_XML",
        "source_file": "PMC6347643.xml (Methods)",
        "hamming_proof": "siRNA(19nt): 6mm vs Human POU2F1 (17tx) & 4mm vs Mouse Pou2f1 (18tx), 19/19 0mm (+) Human POU2AF1 (12tx, chr11 vs POU2F1 chr1)",
        "evidence_zh": "2019 年 Nature Communications（图 3o 转染人源 HeLa 细胞）声称敲低转录因子 Oct-1（官方符号 POU2F1，chr1），实测 19 nt siRNA 100%（0 mm）靶向 B 细胞特异性共激活因子 POU2AF1（OCA-B，chr11，与人/鼠 POU2F1 存在 6/4 nt 错配），属经典 POU2F1 vs POU2AF1 符号混淆错购。",
    },
    {
        "pmcid": "PMC11582648",
        "hub_or_grant": "82425047",
        "seed_pi_verified": "Tongzheng Liu / Chengqian Yin / Lu Si / Qiushi Zhang (corr., 82425047)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "GAPDH (Human)",
        "claimed_species": "human",
        "actual_target": "R=Human FOXC1 (21/21 0mm); F=No-match (11mm/8mm vs GAPDH)",
        "forward_seq": "GATCGAATTAAACCTTATCGTCGT",
        "reverse_seq": "GCAGCAGAACTTCCACTCGGT",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC11582648.xml (Methods)",
        "hamming_proof": "F(24nt): 11mm vs Human GAPDH (11tx) & 9mm vs 10.88kb GAPDH genomic NG_007073.2 (0 transcript hits); R(21nt): 8mm vs GAPDH (7mm genomic), 21/21 0mm (+) Human FOXC1",
        "evidence_zh": "2024 年 Nature Communications 正文 Methods 声称作人源内参的 GAPDH 引物对，正/反向引物与全部 11 条人源 GAPDH 转录本及 10.88 kb 基因组全长存在 11/8 nt（基因组 9/7 nt）错配，反向引物实为 21/21（0 mm）转录因子 FOXC1 序列，完全不可扩增 GAPDH。",
    },
    {
        "pmcid": "PMC7214441",
        "hub_or_grant": "31925008",
        "seed_pi_verified": "Weijun Pan / Ping Hu / Hong Cheng (corr., SIBCB CAS, 31925008)",
        "error_category": "WRONG_GENE",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "GAPDH (Mouse myogenesis Table S2)",
        "claimed_species": "mouse",
        "actual_target": "F=Human H1-2 (20/20 0mm); R=No-match (8mm/7mm vs Mouse & Zebrafish Gapdh)",
        "forward_seq": "AATAGGCGAACGCCTACTTC",
        "reverse_seq": "CCAGCTCTTTATTGAGATCAG",
        "seq_count": 2,
        "source_channel": "ESM_docx",
        "source_file": "41419_2020_2570_MOESM1_ESM.docx (Table#2)",
        "hamming_proof": "Table#2 LEMP=Mouse Mtln (0mm), MHC=Mouse Myh3 (0mm); GAPDH F(20nt): 8mm vs Mouse Gapdh (13tx) & 8mm vs Zebrafish gapdh/gapdhs, 20/20 0mm Human H1-2; R(21nt): 7mm vs Mouse/Zebrafish Gapdh (0 hits)",
        "evidence_zh": "2020 年 Cell Death & Disease 补充表 Table#2（其余 LEMP/MHC 均为 0 mm 小鼠引物）中声称作内参的 GAPDH 引物对与小鼠 Gapdh 及斑马鱼 gapdh/gapdhs 全部存在 8/7 nt 错配，正向引物实为 20/20（0 mm）人组蛋白 H1-2 序列，完全无法扩增 Gapdh。",
    },
    {
        "pmcid": "PMC12275285",
        "hub_or_grant": "32425056",
        "seed_pi_verified": "Lin Feng / Xiaoqiu Zhou (corr., Sichuan Agricultural Univ, 32425056)",
        "error_category": "SAME_STRAND_PAIR_F_EQ_R",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "nectin (grass carp)",
        "claimed_species": "non_hm_carp",
        "actual_target": "Identical F==R (physically non-amplifying in any species)",
        "forward_seq": "GCCAGTGACCAAGATGAC",
        "reverse_seq": "GCCAGTGACCAAGATGAC",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC12275285.xml (Table)",
        "hamming_proof": "F == R exact duplicate (18nt) across two distinct XML <td> cells (accession MN661350); species-agnostic physical impossibility",
        "evidence_zh": "2025 年 JASB 正文引物表中 nectin 正/反向引物在两个独立单元格中完全相同（GCCAGTGACCAAGATGAC，F==R），在任何物种中均物理上无法完成 PCR 扩增。",
    },
    {
        "pmcid": "PMC12391779",
        "hub_or_grant": "32425056",
        "seed_pi_verified": "Lin Feng / Xiaoqiu Zhou (corr., Sichuan Agricultural Univ, 32425056 — 2nd 2025 F==R paper!)",
        "error_category": "SAME_STRAND_PAIR_F_EQ_R",
        "reagent_type": "qPCR_pair",
        "claimed_gene": "CAT (grass carp)",
        "claimed_species": "non_hm_carp",
        "actual_target": "Identical F==R (physically non-amplifying in any species)",
        "forward_seq": "GAAGTTCTACACCGATGAGG",
        "reverse_seq": "GAAGTTCTACACCGATGAGG",
        "seq_count": 2,
        "source_channel": "PMC_XML",
        "source_file": "PMC12391779.xml (Table)",
        "hamming_proof": "F == R exact duplicate (20nt) across two distinct XML <td> cells (accession FJ560431); species-agnostic physical impossibility",
        "evidence_zh": "同课题组同年另一篇 Animal Nutrition（2025）正文引物表中 CAT 正/反向引物再次在两个独立单元格中完全相同（GAAGTTCTACACCGATGAGG，F==R），物理上不可扩增。",
    },
]

# ---------------------------------------------------------------------------
# 2. VERIFIED ICLAC v14 HITS (tier='L2' Table-1 undisclosed wet-lab + tier='L3' Table-2 Info-only wet-lab)
# ---------------------------------------------------------------------------
# Explicit whitelist of verified L2 (Table 1 undisclosed original wet-lab) & L3 (Table 2 wet-lab info-only)
VERIFIED_ICLAC_L2_KEYS = {
    # Target A (6 papers / 8 Table-1 instances)
    ("PMC10562466", "BIU-87"): ("C51_WHU_MRI_Serial", "Xinghuan Wang (corr.)", "膀胱癌实验组将 ICLAC Table 1 误鉴定细胞系 BIU-87（无真实株）当作人膀胱癌细胞进行 qPCR/功能实验，全文零披露。"),
    ("PMC9259736", "COLO 38"): ("C54_SYSMH_R3", "Jinsong Li / Song Fan (corr.)", "Nature Communications 2022 将 ICLAC Table 1 误鉴定细胞系 Colo38（实为 M14 黑色素瘤）作为独立黑色素瘤株使用，全文零披露。"),
    ("PMC13127589", "WRL 68"): ("C54_SYSMH_R3", "Jun Shen / Lu Zhang (corr., 跨模态命中: 同组 PMC11550832 含 L1 引物错误!)", "2026 年 Science Advances（出现 14 次）仍将 HeLa 污染株 WRL-68 称作“人胎肝上皮细胞系”作正常对照，全文零披露。"),
    ("PMC9054788", "BEL-7402"): ("C58_XMU_Lin_Liu_Wu", "Sheng-Cai Lin / Chen-Song Zhang (co-authors); Hai-long Piao (corr.)", "Cell Death & Disease 2022（出现 19 次）将 HeLa/HCT 8 污染株 Bel-7402 作为肝癌细胞进行核心机制实验，全文零披露。"),
    ("PMC9054788", "SMMC-7721"): ("C58_XMU_Lin_Liu_Wu", "Sheng-Cai Lin / Chen-Song Zhang (co-authors); Hai-long Piao (corr.)", "同文同时使用第二株 HeLa 污染肝癌株 SMMC-7721（出现 5 次，双 HeLa 污染），全文零披露。"),
    ("PMC7298296", "WRL 68"): ("C61_SYSU_Pharm_1stHosp", "Xianzhang Bu (co-author); Weiling He / Guohui Wan (corr.)", "The EMBO Journal 2020 将 HeLa 污染株 WRL68 称作“正常肝细胞系”（出现 7 次）与同样为 HeLa 污染的 SMMC-7721 对照，全文零披露。"),
    ("PMC7298296", "SMMC-7721"): ("C61_SYSU_Pharm_1stHosp", "Xianzhang Bu (co-author); Weiling He / Guohui Wan (corr.)", "同文将 HeLa 污染株 SMMC-7721（出现 6 次）作肝癌索拉非尼耐药模型（与 WRL68 构成 HeLa vs HeLa 伪对照），全文零披露。"),
    ("PMC6836669", "SMMC-7721"): ("C61_SYSU_Pharm_1stHosp", "Zhenwei Peng (co-author); Sui Peng / Qi Zhou (corr.)", "JECCR 2019 将 HeLa 污染株 SMMC-7721 作为主要实验及 RNA-seq 测序细胞系（出现 39 次），全文零披露。"),
    # Target B (9 papers / 11 Table-1 instances, incl. TopUp-B PMC11879044!)
    ("PMC8900330", "EC9706"): ("82125028", "Wen Liu / Chun Chen (corr.)", "Molecular Cancer 2022 在食管鳞癌细胞系面板中使用 HeLa 污染株 EC9706（且同用 Table 2 风险株 EC109），全文零披露。"),
    ("PMC13410803", "WRL 68"): ("82525068", "Yong Ma (corr., 1st Affil Hosp HMU)", "2026 年 Advanced Science 仍将 HeLa 污染株 WRL68 用作肝缺血再灌注缺氧/复氧人肝细胞模型，全文零披露。"),
    ("PMC13136303", "L-02"): ("82525043", "Daqian Xu / Shijian Liu / Peng Zhan / Zheng Wang (corr., ZJU)", "2026 年 Nature Communications 既将 HeLa 污染株 HL7702（L-02）用作“正常肝细胞系”，又在 Methods 作出虚假声明称“本研究未采用任何 ICLAC 常见误鉴定细胞系列表中的细胞系”！"),
    ("PMC8668973", "L-02"): ("81525026", "Baohua Liu / Yong-Xian Cheng / Xiaolong Tang (corr.)", "2021 年研究将 HeLa 污染株 LO2 作“非癌正常对照”且声称购自 ATCC（ATCC 并无 LO2 细胞株），全文零披露。"),
    ("PMC6471881", "U-118 MG"): ("81625021", "Yue Chen / Yaxin Lu (corr., Nankai Univ)", "J Transl Med 2019 将 ICLAC Table 1 误鉴定株 U118MG（实为 U-138 MG）作为全篇唯一胶质瘤实验细胞系（出现 25 次），全文零披露。"),
    ("PMC11126936", "MKN28"): ("81725014", "Zhaocai Zhou / Liwei An / Yang Tang (corr., Fudan Univ)", "2024 年 JBC 胃癌药敏面板（7 株）同时混入 3 株 Table 1 误鉴定株，本条 MKN-28 实为 MKN74（出现 9 次），全文零披露。"),
    ("PMC11126936", "MGC-803"): ("81725014", "Zhaocai Zhou / Liwei An / Yang Tang (corr., Fudan Univ)", "同文胃癌面板第二株 Table 1 误鉴定株 MGC-803（HeLa 杂交污染株，出现 4 次），全文零披露。"),
    ("PMC11126936", "AZ521"): ("81725014", "Zhaocai Zhou / Liwei An / Yang Tang (corr., Fudan Univ)", "同文胃癌面板第三株 Table 1 误鉴定株 AZ521（实为十二指肠癌 HuTu 80），单篇三连命中，全文零披露。"),
    ("PMC11074649", "HEp-2"): ("81825015", "Mingzhou Chen / Yali Qin / Zhifei Li (corr., Wuhan Univ)", "Virologica Sinica 2023 将 HeLa 污染株 HEp-2 与 HeLa 并列培养并当作独立细胞系验证 RSV 颗粒，全文零披露。"),
    ("PMC10396298", "L-02"): ("81825019", "Wei Liu / Ke Peng / Hao Li (corr., WIV CAS)", "Science Advances 2023 将 HeLa 污染株 HL-7702 与 HeLa 并列作为 Fig. 4 的 5 株独立感染模型之一，全文零披露。"),
    ("PMC11879044", "BEL-7404"): ("82225036", "Dan Ye / Pu Wang / Tian-Xiang Wang (corr., Huashan Hosp Fudan / Westlake)", "J Mol Cell Biol 2024（TopUp-B）在 HeLa 污染株 BEL-7404 中构建两株 CRISPR GPX4-KO 克隆并称其为肝癌 HCC 模型（出现 31 次），全文零披露。"),
}

# Verified Table-2 authentic-stock-known wet-lab L3 info-only (0 FPs: excludes Grey, D17, Yamada, reviews, citations)
VERIFIED_ICLAC_L3_KEYS = {
    ("PMC11550803", "RT4"),
    ("PMC10904755", "J-82"), ("PMC10904755", "RT4"),
    ("PMC10562466", "J-82"), ("PMC10562466", "RT4"),
    ("PMC10314945", "J-82"),
    ("PMC10140023", "J-82"), ("PMC10140023", "RT4"),
    ("PMC13785576", "U-87 MG"),
    ("PMC13402676", "U-87 MG"),
    ("PMC11987370", "J-82"),
    ("PMC7884723", "NCI-H929"),
    ("PMC7303115", "Ca9-22"),
    ("PMC12536447", "U-87 MG"),
    ("PMC13408177", "U-87 MG"),
    ("PMC8900330", "Eca-109"),
    ("PMC13153160", "U-937"),
    ("PMC12381121", "RT4"),
    ("PMC10023711", "U-937"),
    ("PMC7584606", "U-937"),
    ("PMC12892965", "U-87 MG"),
    ("PMC11734739", "U-87 MG"),
}


def main() -> None:
    m_main = json.load(open(os.path.join(W5_DIR, "manifest_wave5.json"), encoding="utf-8"))
    s_main = json.load(open(os.path.join(W5_DIR, "raw_wave5_summary.json"), encoding="utf-8"))
    c_main = json.load(open(os.path.join(W5_DIR, "candidate_l1_review_wave5.json"), encoding="utf-8"))
    ic_main = json.load(open(os.path.join(W5_DIR, "candidate_iclac_review_wave5.json"), encoding="utf-8"))

    m_tb = json.load(open(os.path.join(TB_DIR, "manifest_topup_b.json"), encoding="utf-8"))
    s_tb = json.load(open(os.path.join(TB_DIR, "raw_topup_b_summary.json"), encoding="utf-8"))
    c_tb = json.load(open(os.path.join(TB_DIR, "candidate_l1_topup_b.json"), encoding="utf-8"))
    ic_tb = json.load(open(os.path.join(TB_DIR, "candidate_iclac_topup_b.json"), encoding="utf-8"))

    # Merge verified manifests (assert zero overlap!)
    ver_main = [r for r in m_main["records"] if r.get("verified_cohort_member")]
    ver_tb = [r for r in m_tb["records"] if r.get("verified_cohort_member")]
    set_main = {r["pmcid"] for r in ver_main}
    set_tb = {r["pmcid"] for r in ver_tb}
    assert not (set_main & set_tb), f"Overlap between main and topup_b: {set_main & set_tb}"
    all_ver = ver_main + ver_tb
    meta_by_pmcid = {r["pmcid"]: r for r in all_ver}

    # Cohort breakdowns
    ta_papers = [r for r in all_ver if r.get("cohort") == "TargetA_C51_C76"]
    tb_papers = [r for r in all_ver if r.get("cohort") != "TargetA_C51_C76"]
    n_ta = len(ta_papers)
    n_tb = len(tb_papers)
    n_total = len(all_ver)

    # Sequence paper counts (exact from summaries!)
    ta_seq_papers = s_main["target_a_papers_with_sequences"]
    tb_seq_papers = s_main["target_b_papers_with_sequences"] + s_tb["papers_with_sequences"]
    total_seq_papers = ta_seq_papers + tb_seq_papers

    # Sequence & supp totals
    total_seqs = s_main["total_sequences_extracted"] + s_tb["total_sequences_extracted"]
    supp_files_parsed = s_main["supp_files_parsed"] + s_tb["supp_files_parsed"]
    supp_seqs = s_main["supp_seqs_extracted"] + s_tb["supp_seqs_extracted"]
    supp_seq_pct = round(100.0 * supp_seqs / total_seqs, 1)

    esm_xlsx_files = s_main["supp_parse_stats"].get("files_esm_xlsx", 0) + s_tb["supp_parse_stats"].get("files_esm_xlsx", 0)
    esm_xlsx_seqs = s_main["supp_parse_stats"].get("seqs_esm_xlsx", 0) + s_tb["supp_parse_stats"].get("seqs_esm_xlsx", 0)
    esm_docx_files = s_main["supp_parse_stats"].get("files_esm_docx", 0) + s_tb["supp_parse_stats"].get("files_esm_docx", 0)
    esm_docx_seqs = s_main["supp_parse_stats"].get("seqs_esm_docx", 0) + s_tb["supp_parse_stats"].get("seqs_esm_docx", 0)
    bioc_files = s_main["supp_parse_stats"].get("files_bioc", 0) + s_tb["supp_parse_stats"].get("files_bioc", 0)
    bioc_seqs = s_main["supp_parse_stats"].get("seqs_bioc", 0) + s_tb["supp_parse_stats"].get("seqs_bioc", 0)

    # Raw candidate totals (closed-loop FP accounting)
    raw_l1_seqs = len(c_main["candidate_l1_sequences"]) + len(c_tb["candidate_l1_sequences"])
    raw_l1_pairs = len(c_main["candidate_l1_pairs"]) + len(c_tb["candidate_l1_pairs"])
    raw_iclac_all = ic_main + ic_tb
    raw_iclac_n = len(raw_iclac_all)

    # SQLite DB totals
    conn = sqlite3.connect(os.path.join(W5_DIR, "wave5_fingerprints.sqlite"))
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*), COUNT(DISTINCT paper_id), COUNT(DISTINCT seq_dna) FROM fingerprints")
    fp_rows, fp_papers, fp_uniq_seqs = cur.fetchone()
    conn.close()

    # 1. Enrich & write verified_primer_l1_wave5.csv
    l1_rows: List[Dict[str, Any]] = []
    for u in VERIFIED_L1_UNITS:
        r = meta_by_pmcid[u["pmcid"]]
        row = {
            "tier": "L1",
            "modality": "Primer/shRNA BLAST (R1)",
            "pmcid": u["pmcid"],
            "doi": r.get("doi") or "",
            "year": r.get("year") or "",
            "journal": r.get("journal") or "",
            "cohort": r.get("cohort") or "",
            "hub_or_grant": u["hub_or_grant"],
            "nsfc_grants": ";".join(r.get("nsfc_jieqing_grants") or []),
            "corresponding_authors": "; ".join(r.get("corresponding_authors") or []),
            "seed_pi_verified": u["seed_pi_verified"],
            "affiliation_primary": (r.get("affiliations") or [""])[0][:140],
            "paper_title": r.get("title") or "",
            "error_category": u["error_category"],
            "reagent_type": u["reagent_type"],
            "claimed_gene": u["claimed_gene"],
            "claimed_species": u["claimed_species"],
            "actual_target": u["actual_target"],
            "forward_seq": u["forward_seq"],
            "reverse_seq": u["reverse_seq"],
            "seq_count": u["seq_count"],
            "source_channel": u["source_channel"],
            "source_file": u["source_file"],
            "hamming_proof": u["hamming_proof"],
            "evidence_zh": u["evidence_zh"],
        }
        l1_rows.append(row)

    l1_csv_path = os.path.join(W5_DIR, "verified_primer_l1_wave5.csv")
    with open(l1_csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(l1_rows[0].keys()))
        w.writeheader()
        w.writerows(l1_rows)

    # 2. Enrich & write iclac_hits_wave5.csv (L2 Table-1 undisclosed + L3 Table-2 wet-lab info-only)
    iclac_rows: List[Dict[str, Any]] = []
    seen_ic = set()
    for x in raw_iclac_all:
        pmcid = x["pmcid"]
        cn = x.get("canonical_name") or ""
        key = (pmcid, cn)
        if key in seen_ic:
            continue
        r = meta_by_pmcid.get(pmcid)
        if not r:
            continue
        if key in VERIFIED_ICLAC_L2_KEYS:
            seen_ic.add(key)
            hub_g, pi_v, note_zh = VERIFIED_ICLAC_L2_KEYS[key]
            iclac_rows.append({
                "tier": "L2",
                "modality": "ICLAC Misidentified Cell Lines",
                "iclac_table": "Table 1 (No Authentic Stock)",
                "pmcid": pmcid,
                "doi": r.get("doi") or "",
                "year": r.get("year") or "",
                "journal": r.get("journal") or "",
                "cohort": r.get("cohort") or "",
                "hub_or_grant": hub_g,
                "nsfc_grants": ";".join(r.get("nsfc_jieqing_grants") or []),
                "corresponding_authors": "; ".join(r.get("corresponding_authors") or []),
                "seed_pi_verified": pi_v,
                "affiliation_primary": (r.get("affiliations") or [""])[0][:140],
                "paper_title": r.get("title") or "",
                "cell_line_canonical": cn,
                "matched_token": x.get("matched_text") or "",
                "registration_id": x.get("registration_id") or "",
                "contaminating_cell_line": x.get("contaminating_cell_line") or "",
                "occurrences": x.get("occurrence_count") or 1,
                "disclosed_by_author": "False",
                "evidence_zh": note_zh,
            })
        elif key in VERIFIED_ICLAC_L3_KEYS:
            seen_ic.add(key)
            hub_g = ";".join(r.get("seed_labs_verified") or r.get("nsfc_jieqing_grants") or [])
            iclac_rows.append({
                "tier": "L3",
                "modality": "ICLAC Misidentified Cell Lines",
                "iclac_table": "Table 2 (Authentic Stock Known - Info Only)",
                "pmcid": pmcid,
                "doi": r.get("doi") or "",
                "year": r.get("year") or "",
                "journal": r.get("journal") or "",
                "cohort": r.get("cohort") or "",
                "hub_or_grant": hub_g,
                "nsfc_grants": ";".join(r.get("nsfc_jieqing_grants") or []),
                "corresponding_authors": "; ".join(r.get("corresponding_authors") or []),
                "seed_pi_verified": "; ".join(r.get("corresponding_authors") or []),
                "affiliation_primary": (r.get("affiliations") or [""])[0][:140],
                "paper_title": r.get("title") or "",
                "cell_line_canonical": cn,
                "matched_token": x.get("matched_text") or "",
                "registration_id": x.get("registration_id") or "",
                "contaminating_cell_line": x.get("contaminating_cell_line") or "",
                "occurrences": x.get("occurrence_count") or 1,
                "disclosed_by_author": "N/A (Info-only Table 2)",
                "evidence_zh": f"ICLAC Table 2 风险提示（存在真实细胞株但部分流通批次受 {x.get('contaminating_cell_line')} 污染），属 L3 信息提醒，未计入 L2 误鉴定率。",
            })

    # Sort L2 first, then L3, then Target A -> Target B, then year desc
    iclac_rows.sort(key=lambda z: (0 if z["tier"] == "L2" else 1, 0 if z["cohort"] == "TargetA_C51_C76" else 1, -int(z["year"] or 0), z["pmcid"]))
    assert sum(1 for z in iclac_rows if z["tier"] == "L2") == len(VERIFIED_ICLAC_L2_KEYS)
    assert sum(1 for z in iclac_rows if z["tier"] == "L3") == len(VERIFIED_ICLAC_L3_KEYS)

    ic_csv_path = os.path.join(W5_DIR, "iclac_hits_wave5.csv")
    with open(ic_csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(iclac_rows[0].keys()))
        w.writeheader()
        w.writerows(iclac_rows)

    # 3. Compute exact statistics for summary JSON & reports
    l1_ta_units = [z for z in l1_rows if z["cohort"] == "TargetA_C51_C76"]
    l1_tb_units = [z for z in l1_rows if z["cohort"] != "TargetA_C51_C76"]
    l1_ta_papers = sorted({z["pmcid"] for z in l1_ta_units})
    l1_tb_papers = sorted({z["pmcid"] for z in l1_tb_units})
    l1_all_papers = sorted({z["pmcid"] for z in l1_rows})
    l1_total_seqs = sum(z["seq_count"] for z in l1_rows)
    l1_supp_units = sum(1 for z in l1_rows if z["source_channel"] != "PMC_XML")

    l2_ic_rows = [z for z in iclac_rows if z["tier"] == "L2"]
    l3_ic_rows = [z for z in iclac_rows if z["tier"] == "L3"]
    l2_ta_papers = sorted({z["pmcid"] for z in l2_ic_rows if z["cohort"] == "TargetA_C51_C76"})
    l2_tb_papers = sorted({z["pmcid"] for z in l2_ic_rows if z["cohort"] != "TargetA_C51_C76"})
    l2_all_papers = sorted({z["pmcid"] for z in l2_ic_rows})
    l3_all_papers = sorted({z["pmcid"] for z in l3_ic_rows})

    # Hub breakdown across all 14 Target A hubs
    hub_papers_all = Counter()
    for r in ta_papers:
        for h in r.get("seed_labs_verified") or []:
            hub_papers_all[h] += 1
    hub_l1_papers = defaultdict(set)
    hub_l1_units = Counter()
    for z in l1_ta_units:
        hub_l1_papers[z["hub_or_grant"]].add(z["pmcid"])
        hub_l1_units[z["hub_or_grant"]] += 1
    hub_l2_papers = defaultdict(set)
    for z in l2_ic_rows:
        if z["cohort"] == "TargetA_C51_C76":
            hub_l2_papers[z["hub_or_grant"]].add(z["pmcid"])

    hub_table = []
    for h in sorted(hub_papers_all.keys()):
        hub_table.append({
            "hub": h,
            "audited_papers": hub_papers_all[h],
            "l1_papers": len(hub_l1_papers[h]),
            "l1_units": hub_l1_units[h],
            "iclac_l2_papers": len(hub_l2_papers[h]),
            "l1_pmcids": sorted(hub_l1_papers[h]),
            "iclac_l2_pmcids": sorted(hub_l2_papers[h]),
        })

    # Cumulative across Waves 1-5 + Agent-16 (prior = 3,088 unique papers -> now 3,870!)
    prior_unique_papers = 3088
    cumulative_unique_papers = prior_unique_papers + n_total

    ta_rate_seq = round(100.0 * len(l1_ta_papers) / ta_seq_papers, 2)
    tb_rate_seq = round(100.0 * len(l1_tb_papers) / tb_seq_papers, 2)
    all_rate_seq = round(100.0 * len(l1_all_papers) / total_seq_papers, 2)
    ta_rate_all = round(100.0 * len(l1_ta_papers) / n_ta, 2)
    tb_rate_all = round(100.0 * len(l1_tb_papers) / n_tb, 2)
    all_rate_all = round(100.0 * len(l1_all_papers) / n_total, 2)

    summary = {
        "wave": "Wave-5",
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "engine": "seq_reagent v1.1 (R1 blastn --threads 10 + HGNC/MGI aliases + ICLAC v14 + Springer Nature ESM .docx/.xlsx + BioC Harvester)",
        "zero_overlap_verified": True,
        "prior_excluded_unique_pmcids": prior_unique_papers,
        "cumulative_unique_blast_audited_papers": cumulative_unique_papers,
        "cohort_totals": {
            "wave5_verified_papers": n_total,
            "target_a_c51_c64_papers": n_ta,
            "target_b_unflagged_jieqing_papers": n_tb,
            "target_b_breakdown": {"main_sweep": len(ver_main) - n_ta, "topup_b": len(ver_tb)},
            "papers_with_sequences_total": total_seq_papers,
            "papers_with_sequences_target_a": ta_seq_papers,
            "papers_with_sequences_target_b": tb_seq_papers,
        },
        "sequence_and_esm_yield": {
            "total_sequences_extracted": total_seqs,
            "supp_files_parsed": supp_files_parsed,
            "supp_sequences_extracted": supp_seqs,
            "supp_sequence_share_pct": supp_seq_pct,
            "esm_xlsx_files": esm_xlsx_files,
            "esm_xlsx_seqs": esm_xlsx_seqs,
            "esm_docx_files": esm_docx_files,
            "esm_docx_seqs": esm_docx_seqs,
            "bioc_files": bioc_files,
            "bioc_seqs": bioc_seqs,
            "verified_l1_units_from_supp": l1_supp_units,
            "verified_l1_units_from_supp_pct": round(100.0 * l1_supp_units / len(l1_rows), 1),
        },
        "verified_primer_l1": {
            "tier": "L1",
            "modality": "Primer/shRNA BLAST (R1)",
            "total_l1_papers": len(l1_all_papers),
            "total_l1_units": len(l1_rows),
            "total_l1_sequences": l1_total_seqs,
            "target_a_l1_papers": len(l1_ta_papers),
            "target_a_l1_units": len(l1_ta_units),
            "target_b_l1_papers": len(l1_tb_papers),
            "target_b_l1_units": len(l1_tb_units),
            "l1_rate_per_seq_paper_all_pct": all_rate_seq,
            "l1_rate_per_seq_paper_target_a_pct": ta_rate_seq,
            "l1_rate_per_seq_paper_target_b_pct": tb_rate_seq,
            "cross_modal_enrichment_seq_paper_ratio": round(ta_rate_seq / tb_rate_seq, 2),
            "l1_rate_per_audited_paper_all_pct": all_rate_all,
            "l1_rate_per_audited_paper_target_a_pct": ta_rate_all,
            "l1_rate_per_audited_paper_target_b_pct": tb_rate_all,
            "cross_modal_enrichment_all_paper_ratio": round(ta_rate_all / tb_rate_all, 2),
            "by_error_category": dict(Counter(z["error_category"] for z in l1_rows)),
            "by_year_papers": dict(sorted(Counter(str(meta_by_pmcid[p]["year"]) for p in l1_all_papers).items())),
            "by_source_channel_units": dict(Counter(z["source_channel"] for z in l1_rows)),
            "cross_paper_broken_recurrence": [
                {
                    "pair": "Human INS (F=AGGCCATCAAGCAGATCACT, R=GCAGCCTTTGTGAACCAACAC, plus/plus same-strand)",
                    "pmcids": ["PMC11039711", "PMC11283558"],
                    "hub": "C57_GZLab_SKLRD",
                    "lab": "Huisheng Liu / Tao Xu (Guangzhou National Lab / GMU)",
                    "journals": ["Signal Transduction and Targeted Therapy (2024)", "Nature Communications (2024)"],
                }
            ],
            "serial_multi_paper_labs_in_wave5": [
                {"lab": "Huisheng Liu / Tao Xu (C57_GZLab_SKLRD)", "pmcids": ["PMC11039711", "PMC11283558"], "units": 6},
                {"lab": "Tianxin Lin / Xu Chen / SYSMH Urology (NSFC 81825016)", "pmcids": ["PMC6585145", "PMC10625632", "PMC12381121"], "units": 5},
                {"lab": "Lin Feng / Xiaoqiu Zhou (NSFC 32425056)", "pmcids": ["PMC12275285", "PMC12391779"], "units": 2},
                {"lab": "Jun Shen / Lu Zhang (C54_SYSMH_R3 — Dual-modal L1 BLAST + L2 ICLAC!)", "pmcids": ["PMC11550832 (L1 GZMB)", "PMC13127589 (L2 WRL-68 HeLa)"], "units": 2},
            ],
        },
        "verified_iclac": {
            "modality": "ICLAC Misidentified Cell Lines",
            "l2_table1_undisclosed_papers": len(l2_all_papers),
            "l2_table1_undisclosed_instances": len(l2_ic_rows),
            "l2_target_a_papers": len(l2_ta_papers),
            "l2_target_b_papers": len(l2_tb_papers),
            "l2_rate_all_pct": round(100.0 * len(l2_all_papers) / n_total, 2),
            "l2_rate_target_a_pct": round(100.0 * len(l2_ta_papers) / n_ta, 2),
            "l2_rate_target_b_pct": round(100.0 * len(l2_tb_papers) / n_tb, 2),
            "l2_by_cell_line": dict(Counter(z["cell_line_canonical"] for z in l2_ic_rows).most_common()),
            "l2_by_year_papers": dict(sorted(Counter(str(meta_by_pmcid[p]["year"]) for p in l2_all_papers).items())),
            "l2_false_iclac_declaration_cases": [
                "PMC13136303 (2026 Nature Communications, 82525043): explicitly claimed 'None of the cell lines employed in our study were listed in the database of commonly misidentified cell lines maintained by ICLAC' while using HL7702 (L-02, ICLAC-00575, HeLa)!"
            ],
            "l3_table2_info_only_papers": len(l3_all_papers),
            "l3_table2_info_only_instances": len(l3_ic_rows),
        },
        "target_a_hub_breakdown": hub_table,
        "sqlite_fingerprint_db": {
            "path": os.path.join(W5_DIR, "wave5_fingerprints.sqlite"),
            "total_indexed_rows": fp_rows,
            "distinct_papers_with_seqs": fp_papers,
            "distinct_sequences": fp_uniq_seqs,
        },
        "fp_rejection_closed_loop": {
            "raw_candidate_l1_seqs": raw_l1_seqs,
            "verified_l1_seqs": l1_total_seqs,
            "rejected_fp_seqs": raw_l1_seqs - l1_total_seqs,
            "raw_candidate_l1_pairs": raw_l1_pairs,
            "verified_l1_pairs": sum(1 for z in l1_rows if z["reagent_type"] in ("qPCR_pair", "siRNA_duplex")),
            "rejected_fp_pairs": raw_l1_pairs - sum(1 for z in l1_rows if z["reagent_type"] in ("qPCR_pair", "siRNA_duplex")),
            "raw_iclac_hits": raw_iclac_n,
            "verified_iclac_l2_instances": len(l2_ic_rows),
            "verified_iclac_l3_instances": len(l3_ic_rows),
            "rejected_fp_iclac_hits": raw_iclac_n - len(l2_ic_rows) - len(l3_ic_rows),
            "key_manual_fp_exclusions": [
                "PMC12402336 (C57 EMBO J 2025): ARHGEF10->ARHGAP10 仅引物表 1 处笔误（正文 6 次均为 ARHGAP10，引物实为有效 ARHGAP10），保守剔除。",
                "PMC12615601 (82525013 Nat Commun 2025) & PMC10432554 (82125023 Bone Res 2023): 双物种实验（同时含人 Huh7 / HMEC 与鼠细胞），人源 siRNA 合理有效，剔除。",
                "PMC10411471 (81725016 IJBS 2023): si-COL1A1#1/#2 命中 COL1A1 基因组内含子（NG_007400.1, 0mm），si-BGLAP#1/#2 命中 PMF1-BGLAP 通读上游内含子，保守归入边缘排除。",
                "PMC10477896 (82125028): LINC00673 为 LINC00511 历史重名位点，仅保留 SLC25A25->SLC22A5。",
                "PMC12873431 (C57 Nat Commun 2026) & PMC9270467 & PMC10026235 & PMC13505323: 段落跨句配对、Word 合并单元格、病毒平铺探针与 siRNA 互补链误配，全部剔除。",
                "PMC12023682/13564269 (猪), PMC13508893 (中华鳖), PMC11265352 (海参), PMC11129376 (大鼠), PMC11189392 (莱茵衣藻), PMC9345975 (CRISPR sgRNA 22/20nt 表): 非人鼠物种及非 qPCR 探针全部剔除。",
                "ICLAC FP 剔除：McCoy's 5A 培养基、CCL3/CCL13/KAT5/KAT7/YAP/KMT2/ND1 基因名、DAPT/LT1 试剂、MDS/CHB/CMP/AKI/BTB/SPR/WISH/KB(kilobase)/Grey 缩写、NCI-H*/HEK293/CAMA-1/HCE-2 正常株、PMC12842694 已主动披露综述及 PMC13129108 公共 ENCODE ChIP-seq 再利用，全部剔除，确保 0% 误报。",
            ],
        },
        "timing_sec": {
            "main_extract": s_main["timing"]["extract_sec"],
            "main_blast": s_main["timing"]["total_blast_sec"],
            "topup_extract": s_tb["timing"]["extract_sec"],
            "topup_blast": round(s_tb["timing"]["human_blast_sec"] + s_tb["timing"]["mouse_blast_sec"], 1),
        },
    }

    sum_path = os.path.join(W5_DIR, "wave5_seq_summary.json")
    with open(sum_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    # 4. Build concise, high-density Chinese Markdown report
    md_lines = [
        "# Wave-5 论文核苷酸序列（Seek & Blastn v1.1）与 ICLAC v14 误鉴定细胞系法证审计报告",
        "",
        f"> **生成时间（UTC）**：`{summary['generated_utc']}` ｜ **运行节点**：R1 集群（`--threads 10` 隔离限流）｜ **零重叠校验**：严格剔除前期全部 `{prior_unique_papers:,}` 篇已审 PMCID（重叠 = `0`）",
        "",
        "## 一、核心执行指标与累计覆盖里程碑",
        "",
        "| 核心维度 | Target A（C51–C64 连续 Excel L1 热点组） | Target B（2019–2026 无标记杰青基线组） | Wave-5 合计 | 跨模态富集 / 累计里程碑 |",
        "|---|---:|---:|---:|---|",
        f"| **本轮核验通过 OA 论文数** | `{n_ta}` 篇 | `{n_tb}` 篇（主扫 `326` + 补扫 `200`） | **`{n_total}` 篇** | **累计独立 BLAST 审计：`{cumulative_unique_papers:,}` 篇** |",
        f"| **含可提取引物/RNAi/探针论文数** | `{ta_seq_papers}` 篇 | `{tb_seq_papers}` 篇 | **`{total_seq_papers}` 篇** | 补充材料提取序列占比 **`{supp_seq_pct}%`**（`{supp_seqs:,}/{total_seqs:,}`） |",
        f"| **核实 L1 硬错误论文数（0% 误报）** | **`{len(l1_ta_papers)}` 篇**（`{len(l1_ta_units)}` 个试剂单元） | **`{len(l1_tb_papers)}` 篇**（`{len(l1_tb_units)}` 个试剂单元） | **`{len(l1_all_papers)}` 篇（`{len(l1_rows)}` 单元 / `{l1_total_seqs}` 序列）** | **补充材料贡献 `{l1_supp_units}/{len(l1_rows)}`（`{summary['sequence_and_esm_yield']['verified_l1_units_from_supp_pct']}%`）** |",
        f"| **L1 检出率（按含序列论文计）** | **`{ta_rate_seq}%`**（`{len(l1_ta_papers)}/{ta_seq_papers}`） | **`{tb_rate_seq}%`**（`{len(l1_tb_papers)}/{tb_seq_papers}`） | **`{all_rate_seq}%`** | **Target A 富集 `{summary['verified_primer_l1']['cross_modal_enrichment_seq_paper_ratio']}×`** |",
        f"| **L1 检出率（按全量已审论文计）** | **`{ta_rate_all}%`**（`{len(l1_ta_papers)}/{n_ta}`） | **`{tb_rate_all}%`**（`{len(l1_tb_papers)}/{n_tb}`） | **`{all_rate_all}%`** | **Target A 富集 `{summary['verified_primer_l1']['cross_modal_enrichment_all_paper_ratio']}×`** |",
        f"| **ICLAC Table 1 未披露误鉴定（L2）** | **`{len(l2_ta_papers)}` 篇**（`{sum(1 for z in l2_ic_rows if z['cohort']=='TargetA_C51_C76')}` 例） | **`{len(l2_tb_papers)}` 篇**（`{sum(1 for z in l2_ic_rows if z['cohort']!='TargetA_C51_C76')}` 例） | **`{len(l2_all_papers)}` 篇（`{len(l2_ic_rows)}` 例）** | 另核实 L3 Table 2 风险提示 `{len(l3_all_papers)}` 篇 / `{len(l3_ic_rows)}` 例 |",
        "",
        f"- **ESM/BioC 补充材料收割再创新高**：本轮共解析 `{supp_files_parsed}` 份补充材料文件（Springer Nature ESM `.xlsx` `{esm_xlsx_files}` 份/`{esm_xlsx_seqs:,}` 条、ESM `.docx` `{esm_docx_files}` 份/`{esm_docx_seqs:,}` 条、BioC `{bioc_files}` 份/`{bioc_seqs:,}` 条），贡献全轮 **`{supp_seq_pct}%`** 的序列及 **`{summary['sequence_and_esm_yield']['verified_l1_units_from_supp_pct']}%`（`{l1_supp_units}/{len(l1_rows)}`）** 的核实 L1 硬错误！",
        f"- **跨论文序列指纹库规模**：`wave5_fingerprints.sqlite` 已累计索引 `{fp_rows:,}` 条序列记录，覆盖 `{fp_papers:,}` 篇含序列论文、`{fp_uniq_seqs:,}` 条唯一序列。",
        "",
        "## 二、重磅发现摘要（跨模态收敛、跨论文坏引物复用与 2026 顶刊虚假声明）",
        "",
        "1. **跨论文原样复现不可扩增引物对（`C57_GZLab_SKLRD` 刘会生 / 徐涛课题组）**：2024 年 *STTT*（`PMC11039711`）与同年 *Nature Communications*（`PMC11283558`）两篇高分论文均使用完全相同的 **人源 `INS` 同链（plus/plus）不可扩增引物对**（`AGGCCATCAAGCAGATCACT` / `GCAGCCTTTGTGAACCAACAC`）；此外 `PMC11039711` 还含 `h-CDX2 → ACTB` 错配，`PMC11283558` 单表同时存在 `INS` + `PDX1`（plus/plus）+ `NKX6.1`（F==R）+ `NGN3`（F==R）**4 组物理不可扩增引物对**。",
        "2. **单表 7/9 人源引物全员 F==R 复制粘贴（`C53` `PMC10262929`, *STTT* 2023）**：9 组人源干扰素/ISG qPCR 引物中竟有 **7 组**（`hIFN-β`, `hIFN-α2`, `hIFN-λ4`, `hIFITM1`, `hIFIT2/ISG54`, `hCXCL10`, `hGAPDH`）正向与反向序列逐字完全一致（而同表其余 5 组正常，排除排版合并误差）。",
        "3. **同一基金（NSFC `81825016`，中山大学孙逸仙纪念医院泌尿外科）三篇顶刊连环命中 L1**：`PMC6585145`（*Molecular Cancer* 2019，FRET 探针表将 **β-actin** 错贴作 `LBCS-2`、将 **U6 snRNA** 重复错贴作 `AR-2` 与 `AR-3`）、`PMC12381121`（*Nature Communications* 2025，`GFP → Human RB1` 且用 RNA 碱基 `U` 书写、`MAX → EGFP` 同链双向串行）、`PMC10625632`（*STTT* 2023，`si-hnRNPA2B1#1` 正义链==反义链无法退火）。",
        "4. **2026 顶刊多点实锤**：*Nature Communications* 2026 `PMC13168446`（`C53` 徐辉雄，声称 `Rat_Calca` 实为小鼠 `Il1b`）、*Communications Biology* 2026 `PMC13830305`（`C60` 陈剑峰，`human GAPDH` 实为小鼠 `Gapdh`）、*Nature Immunology* 2025 `PMC11785523`（`81625002` 卜军，`CCL2` 反向引物直接复制粘贴第 2 行 `S100A4` 正向引物形成嵌合空扩增子）。",
        "5. **2026 *Nature Communications* 出现“明确声明未用 ICLAC 误鉴定细胞系但实测使用 HeLa 污染株 HL7702”虚假陈述（`PMC13136303`）**：此外 `C54` 沈君/张璐课题组形成双模态交叉命中（2024 *Nat Commun* `PMC11550832` 小鼠 4T1 肿瘤混用人源 `GZMB` 引物 + 2026 *Science Advances* `PMC13127589` 将 HeLa 株 `WRL-68` 作“正常胎肝细胞”）；2024 *JBC* `PMC11126936`（周兆才 `81725014`）胃癌面板单篇混入 `MKN-28` + `MGC-803` + `AZ521` 三株 Table 1 误鉴定细胞系。",
        "",
        "## 三、Target A（C51–C64 十四大热点组）分中心核查汇总",
        "",
        "| 热点组（Hub） | 已审 OA 论文 | 核实 L1 论文 | 核实 L1 单元 | ICLAC L2 论文 | 命中 PMCID |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for h in hub_table:
        pm_str = ", ".join(h["l1_pmcids"] + [f"{p}(ICLAC)" for p in h["iclac_l2_pmcids"]]) or "—"
        md_lines.append(f"| `{h['hub']}` | {h['audited_papers']} | **{h['l1_papers']}** | {h['l1_units']} | **{h['iclac_l2_papers']}** | {pm_str} |")

    md_lines += [
        "",
        f"## 四、核实 L1 硬错误清单（共 `{len(l1_all_papers)}` 篇论文 / `{len(l1_rows)}` 个独立试剂单元，0% 误报）",
        "",
        "| # | PMCID（年份/期刊） | 队列/热点或基金 | 通讯/核实 PI | 错误类别 | 声称靶标 → 实测靶标 | 来源通道 | 碱基滑动窗口 Hamming 铁证 |",
        "|---:|---|---|---|---|---|---|---|",
    ]
    for idx, z in enumerate(l1_rows, 1):
        md_lines.append(
            f"| {idx} | `{z['pmcid']}` ({z['year']}, *{z['journal']}*) | `{z['hub_or_grant']}` | {z['seed_pi_verified']} | `{z['error_category']}` | `{z['claimed_gene']}` → **`{z['actual_target']}`** | `{z['source_channel']}` | {z['hamming_proof']} |"
        )

    md_lines += [
        "",
        f"## 五、核实未披露 ICLAC v14 Table 1 误鉴定细胞系清单（`tier=L2`，共 `{len(l2_all_papers)}` 篇 / `{len(l2_ic_rows)}` 例）",
        "",
        "| # | PMCID（年份/期刊） | 队列/热点或基金 | 通讯/核实 PI | 误鉴定细胞系（ICLAC ID） | 真实污染源 | 出现次数 | 核实说明 |",
        "|---:|---|---|---|---|---|---:|---|",
    ]
    for idx, z in enumerate(l2_ic_rows, 1):
        md_lines.append(
            f"| {idx} | `{z['pmcid']}` ({z['year']}, *{z['journal']}*) | `{z['hub_or_grant']}` | {z['seed_pi_verified']} | **`{z['cell_line_canonical']}`** (`{z['registration_id']}`) | {z['contaminating_cell_line']} | {z['occurrences']} | {z['evidence_zh']} |"
        )

    md_lines += [
        "",
        "## 六、闭环误报排除核账（Zero-FP Gate）",
        "",
        f"- **原始序列候选闭环**：`{raw_l1_seqs:,}` 条原始 L1 候选序列 → 经原始 XML/ESM 表格核对与全转录本 Hamming 复核，剔除 `{raw_l1_seqs - l1_total_seqs:,}` 条误报（非人鼠物种、克隆酶切过悬、ChIP 基因组引物、跨句 lookback、Word 合并单元格及同义名），保留 **`{l1_total_seqs}` 条（`{len(l1_rows)}` 单元 / `{len(l1_all_papers)}` 篇）** 100% 实锤 L1。",
        f"- **原始 ICLAC 候选闭环**：`{raw_iclac_n}` 条原始 ICLAC 命中 → 剔除 `{raw_iclac_n - len(l2_ic_rows) - len(l3_ic_rows)}` 条非细胞系缩写/培养基/基因名/综述与已披露项，精准分级输出 **`{len(l2_ic_rows)}` 例 Table 1 未披露（`L2`，`{len(l2_all_papers)}` 篇）** 与 **`{len(l3_ic_rows)}` 例 Table 2 风险提示（`L3`，`{len(l3_all_papers)}` 篇）**。",
        "",
    ]
    for note in summary["fp_rejection_closed_loop"]["key_manual_fp_exclusions"]:
        md_lines.append(f"- {note}")

    md_text = "\n".join(md_lines) + "\n"
    md_path = os.path.join(W5_DIR, "wave5_seq_report.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_text)

    # 5. Build clean Chinese HTML report
    def esc(s: Any) -> str:
        return html.escape(str(s or ""))

    l1_trs = []
    for idx, z in enumerate(l1_rows, 1):
        badge = "badge-red" if z["error_category"] in ("WRONG_GENE", "CHIMERIC_PRIMER_PAIR") else "badge-amber"
        l1_trs.append(
            f"<tr><td>{idx}</td><td><b>{esc(z['pmcid'])}</b><br><small>{esc(z['year'])} · {esc(z['journal'])}</small></td>"
            f"<td><code>{esc(z['hub_or_grant'])}</code><br><small>{esc(z['seed_pi_verified'])}</small></td>"
            f"<td><span class='badge {badge}'>{esc(z['error_category'])}</span><br><small>{esc(z['source_channel'])}</small></td>"
            f"<td><code>{esc(z['claimed_gene'])}</code> → <b>{esc(z['actual_target'])}</b><br>"
            f"<small class='mono'>F: {esc(z['forward_seq'])}" + (f" | R: {esc(z['reverse_seq'])}" if z["reverse_seq"] else "") + "</small></td>"
            f"<td><small>{esc(z['hamming_proof'])}</small><br>{esc(z['evidence_zh'])}</td></tr>"
        )

    ic_trs = []
    for idx, z in enumerate(l2_ic_rows, 1):
        ic_trs.append(
            f"<tr><td>{idx}</td><td><b>{esc(z['pmcid'])}</b><br><small>{esc(z['year'])} · {esc(z['journal'])}</small></td>"
            f"<td><code>{esc(z['hub_or_grant'])}</code><br><small>{esc(z['seed_pi_verified'])}</small></td>"
            f"<td><span class='badge badge-purple'>{esc(z['cell_line_canonical'])}</span><br><small>{esc(z['registration_id'])}</small></td>"
            f"<td><b>{esc(z['contaminating_cell_line'])}</b> (n={esc(z['occurrences'])})</td>"
            f"<td>{esc(z['evidence_zh'])}</td></tr>"
        )

    hub_trs = []
    for h in hub_table:
        hub_trs.append(
            f"<tr><td><code>{esc(h['hub'])}</code></td><td>{h['audited_papers']}</td>"
            f"<td><b>{h['l1_papers']}</b></td><td>{h['l1_units']}</td><td><b>{h['iclac_l2_papers']}</b></td>"
            f"<td><small>{esc(', '.join(h['l1_pmcids'] + [p+'(ICLAC)' for p in h['iclac_l2_pmcids']]) or '—')}</small></td></tr>"
        )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>Wave-5 核苷酸序列与 ICLAC v14 法证审计报告</title>
<style>
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;margin:24px;color:#1e293b;background:#f8fafc;line-height:1.55}}
.wrap{{max-width:1320px;margin:0 auto;background:#fff;padding:28px 32px;border-radius:12px;box-shadow:0 2px 12px rgba(15,23,42,.08)}}
h1{{font-size:22px;margin:0 0 8px;color:#0f172a}} h2{{font-size:17px;margin:26px 0 10px;border-left:4px solid #2563eb;padding-left:10px;color:#0f172a}}
.meta{{color:#475569;font-size:13px;margin-bottom:18px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:16px 0 22px}}
.card{{background:#f1f5f9;border-radius:8px;padding:12px 14px;border:1px solid #e2e8f0}}
.card .num{{font-size:24px;font-weight:700;color:#0f172a}} .card .lbl{{font-size:12px;color:#475569;margin-top:2px}}
.card.red .num{{color:#dc2626}} .card.blue .num{{color:#1d4ed8}} .card.purple .num{{color:#7c3aed}}
table{{width:100%;border-collapse:collapse;font-size:13px;margin:10px 0 18px}}
th,td{{border:1px solid #e2e8f0;padding:8px 9px;text-align:left;vertical-align:top}}
th{{background:#f8fafc;color:#334155;font-weight:600}} tr:nth-child(even){{background:#fcfdff}}
code,.mono{{font-family:Consolas,Menlo,monospace;font-size:11.5px;background:#f1f5f9;padding:1px 4px;border-radius:3px}}
.badge{{display:inline-block;padding:2px 6px;border-radius:4px;font-size:11px;font-weight:600;color:#fff}}
.badge-red{{background:#dc2626}} .badge-amber{{background:#d97706}} .badge-purple{{background:#7c3aed}}
ul{{margin:8px 0 14px 20px}} li{{margin:5px 0;font-size:13.5px}}
</style></head><body><div class="wrap">
<h1>Wave-5 论文核苷酸序列（Seek &amp; Blastn v1.1）与 ICLAC v14 法证审计报告</h1>
<div class="meta">生成时间（UTC）：{esc(summary['generated_utc'])} ｜ 节点：R1（--threads 10 限流）｜ 严格零重叠剔除前期 {prior_unique_papers:,} 篇（重叠 = 0）｜ 累计独立 BLAST 审计突破 <b>{cumulative_unique_papers:,}</b> 篇</div>
<div class="cards">
  <div class="card blue"><div class="num">{n_total} 篇</div><div class="lbl">Wave-5 核验 OA 论文（A:{n_ta} / B:{n_tb}）</div></div>
  <div class="card"><div class="num">{supp_seq_pct}%</div><div class="lbl">ESM/BioC 补充序列占比（{supp_seqs:,}/{total_seqs:,}）</div></div>
  <div class="card red"><div class="num">{len(l1_all_papers)} 篇 / {len(l1_rows)} 单元</div><div class="lbl">核实 L1 硬错误（0% 误报，{l1_total_seqs} 序列）</div></div>
  <div class="card red"><div class="num">{ta_rate_seq}% vs {tb_rate_seq}%</div><div class="lbl">Target A vs B 序列论文 L1 率（{summary['verified_primer_l1']['cross_modal_enrichment_seq_paper_ratio']}× 富集）</div></div>
  <div class="card purple"><div class="num">{len(l2_all_papers)} 篇 / {len(l2_ic_rows)} 例</div><div class="lbl">ICLAC Table 1 未披露（L2）+ L3 {len(l3_ic_rows)} 例</div></div>
  <div class="card blue"><div class="num">{cumulative_unique_papers:,} 篇</div><div class="lbl">Wave 1–5 + Agent-16 累计唯一覆盖</div></div>
</div>
<h2>一、Target A（C51–C64 十四大热点组）核查分布</h2>
<table><thead><tr><th>热点组（Hub）</th><th>已审 OA 论文</th><th>L1 论文</th><th>L1 单元</th><th>ICLAC L2 论文</th><th>命中 PMCID</th></tr></thead><tbody>{''.join(hub_trs)}</tbody></table>
<h2>二、核实 L1 引物 / siRNA / 探针硬错误明细（{len(l1_all_papers)} 篇 / {len(l1_rows)} 单元，tier=L1）</h2>
<table><thead><tr><th>#</th><th>PMCID / 期刊</th><th>热点组或基金 / PI</th><th>类别 / 来源</th><th>声称 → 实测靶标及序列</th><th>Hamming 铁证与核查结论</th></tr></thead><tbody>{''.join(l1_trs)}</tbody></table>
<h2>三、核实未披露 ICLAC v14 Table 1 误鉴定细胞系（{len(l2_all_papers)} 篇 / {len(l2_ic_rows)} 例，tier=L2）</h2>
<table><thead><tr><th>#</th><th>PMCID / 期刊</th><th>热点组或基金 / PI</th><th>误鉴定细胞系</th><th>真实污染源</th><th>核实说明</th></tr></thead><tbody>{''.join(ic_trs)}</tbody></table>
<h2>四、零误报闭环核账</h2>
<ul>
<li>原始 L1 候选序列 {raw_l1_seqs:,} 条 → 剔除误报 {raw_l1_seqs - l1_total_seqs:,} 条 → 核实保留 <b>{l1_total_seqs} 条（{len(l1_rows)} 单元 / {len(l1_all_papers)} 篇）</b>。</li>
<li>原始 ICLAC 候选 {raw_iclac_n} 条 → 剔除误报/综述/已披露 {raw_iclac_n - len(l2_ic_rows) - len(l3_ic_rows)} 条 → 核实保留 <b>{len(l2_ic_rows)} 例 L2（{len(l2_all_papers)} 篇）</b> + <b>{len(l3_ic_rows)} 例 L3（{len(l3_all_papers)} 篇）</b>。</li>
{''.join(f'<li>{esc(n)}</li>' for n in summary['fp_rejection_closed_loop']['key_manual_fp_exclusions'])}
</ul>
</div></body></html>
"""
    html_path = os.path.join(W5_DIR, "wave5_seq_report.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_doc)

    # Print exact file sizes & key metrics
    deliverables = [sum_path, l1_csv_path, ic_csv_path, md_path, html_path]
    tot_b = sum(os.path.getsize(p) for p in deliverables)
    print(f"=== WAVE-5 REPORTS BUILT CLEANLY (total={tot_b/1024:.1f} KB) ===")
    for p in deliverables:
        print(f"  {os.path.basename(p):32s} {os.path.getsize(p)/1024:6.1f} KB")
    print(json.dumps({
        "wave5_verified_papers": n_total,
        "target_a": n_ta, "target_b": n_tb,
        "seq_papers": total_seq_papers, "ta_seq": ta_seq_papers, "tb_seq": tb_seq_papers,
        "total_seqs": total_seqs, "supp_seqs": supp_seqs, "supp_pct": supp_seq_pct,
        "l1_papers": len(l1_all_papers), "l1_units": len(l1_rows), "l1_seqs": l1_total_seqs,
        "ta_l1_papers": len(l1_ta_papers), "tb_l1_papers": len(l1_tb_papers),
        "ta_seq_rate": ta_rate_seq, "tb_seq_rate": tb_rate_seq,
        "iclac_l2_papers": len(l2_all_papers), "iclac_l2_instances": len(l2_ic_rows),
        "iclac_l3_papers": len(l3_all_papers), "iclac_l3_instances": len(l3_ic_rows),
        "cumulative_unique_papers": cumulative_unique_papers,
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
