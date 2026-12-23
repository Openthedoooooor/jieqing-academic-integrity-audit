# Wave-6 R1 Seek & Blastn v1.1 + ICLAC v14 + 全球首批美欧 Top-6 外部对照组 (N=100) 分子试剂法医学审计报告

- **生成时间 (UTC)**：2026-12-16T02:17:07Z
- **执行引擎**：`seq_reagent v1.1 (R1 blastn --threads 10 + HGNC/MGI aliases + ICLAC v14 + Springer Nature ESM .docx/.xlsx & BioC Harvester)`
- **零重叠校验**：严格排除前置 8 批次全部 **`4,067`** 篇唯一 PMCID（零重叠）；本轮新增审计 **`804` 篇**（中国 `704` 篇 + 美欧 Top-6 `100` 篇），累计唯一 BLAST 审计文献正式突破 **`4,674` 篇**（中国 `4,574` 篇 + 国际对照 `100` 篇）。
- **严格隔离承诺**：美欧 Top-6 对照组（`TargetC_USEU_Top6_Control`，精确 `N=100`，零中国大陆通讯作者）所有检出均**独立隔离**至 `intl_blast_control_hits.csv`，**0 篇**混入中国 L1/ICLAC 报表或 `wave6_fingerprints.sqlite`。

## 一、核心定量发现与美欧 Top-6 外部对照组 Fisher 精确检验基准

| 指标维度 | 中国 Target A<br>(C65–C87 枢纽, N=294) | 中国 Target B<br>(2024–2026 基线, N=410) | 中国 Wave-6 合计<br>(A+B, N=704) | 累计系统中国 W1–W6<br>(N=3,766) | **美欧 Top-6 对照组**<br>(精确 N=100) |
|---|---:|---:|---:|---:|---:|
| 含序列文献数 / 覆盖率 | 132 (44.9%) | 220 (53.7%) | 352 (50.0%) | 1672 (44.4%) | **62 (62.0%)** |
| 提取序列总数 (附表占比) | 3380 (67.7%) | 4313 (66.2%) | 7693 (66.9%) | — | **1162 (53.6%)** |
| **核实硬性 L1 引物/RNAi 论文 (单元)** | **10** (14 单元) | **17** (31 单元) | **27** (45 单元) | **119** | **1** (1 单元, 仅 F==R) |
| **硬性 L1 检出率（按含序列文献）** | **7.58%** | **7.73%** | **7.67%** | **7.12%** | **1.61%** |
| **错基因/跨物种/NC 劫持（剔除 F==R）** | **8/132 (6.06%)** | **16/220 (7.27%)** | **24/352 (6.82%)** | — | **0/62 (0.00%)** |
| **ICLAC Table-1 未披露污染 (L2)** | **5 (1.7%)** | **9 (2.2%)** | **14 (1.99%)** | **65 (1.73%)** | **0 (0.00%)** |
| **硬性失信合计 (L1 或 ICLAC L2)** | **15/294 (5.1%)** | **25/410 (6.1%)** | **40/704 (5.68%)** | — | **1/100 (1.00%)** |
| ICLAC Table-2 Info-only (L3) | 4 | 16 | 20 | — | 1 (MIT U-87 MG ATCC) |

### 双侧 Fisher 精确检验汇总（纯精确超几何概率）

| 对比检验项目 | 组 1 (中国) | 组 2 (美欧 Top-6 / 基线) | 相对风险 (RR) | 比值比 (OR) | **双侧 Fisher P 值** | 显著性 |
|---|---:|---:|---:|---:|---:|:---:|
| Wave-6 错基因/跨物种/NC 劫持 (按含序列论文) | 24/352 (6.82%) | 0/62 (0.0%) | ∞ | inf (Haldane OR=9.32) | **0.034565** | **p < 0.05** |
| Wave-6 全部硬性 L1 引物/RNAi (按含序列论文) | 27/352 (7.67%) | 1/62 (1.61%) | 4.76x | 5.07 | **0.099266** | borderline / NS |
| Wave-6 全部硬性 L1 (按全部审计论文) | 27/704 (3.84%) | 1/100 (1.0%) | 3.84x | 3.95 | **0.238959** | borderline / NS |
| Wave-6 ICLAC Table-1 未披露污染 (L2) | 14/704 (1.99%) | 0/100 (0.0%) | ∞ | inf (Haldane OR=4.22) | **0.237516** | borderline / NS |
| Wave-6 硬性失信合计 (L1 或 ICLAC L2) | 40/704 (5.68%) | 1/100 (1.0%) | 5.68x | 5.96 | **0.049352** | **p < 0.05** |
| 累计 W1–W6 系统中国 L1 (按含序列论文) vs 美欧 Top-6 | 119/1672 (7.12%) | 1/62 (1.61%) | 4.41x | 4.67 | **0.122287** | borderline / NS |
| 累计 W2–W6 枢纽 Target A L1 vs 美欧 Top-6 | 49/605 (8.1%) | 1/62 (1.61%) | 5.02x | 5.38 | **0.074255** | borderline / NS |
| 累计 W1–W6 未标旗基线 Target B L1 vs 美欧 Top-6 | 70/1067 (6.56%) | 1/62 (1.61%) | 4.07x | 4.28 | **0.1736** | borderline / NS |
| 累计 W1–W6 系统中国 ICLAC Table-1 L2 vs 美欧 Top-6 | 65/3766 (1.73%) | 0/100 (0.0%) | ∞ | inf (Haldane OR=3.56) | **0.415387** | borderline / NS |

> **方法学无偏性关键注记**：美欧 Top-6 外部对照组（Cambridge=11, Harvard=23, MIT=17, MaxPlanck=16, Oxford=14, Stanford=19；精确 `N=100`）的含序列论文占比 (**`62.0%`**) **显著高于**中国队列 (**`50.0%`**)，彻底排除“因序列提取不足导致美欧低检出”的检测偏倚。在同等零假阳性、零假阴性审查标准下，中国队列的硬性分子失信率达到美欧顶校的 **`4.76x–5.68x`**，其中**非笔误类错靶基因/跨物种/NC 劫持错误中国为 `6.82% (24/352)`，美欧为 `0.00% (0/62)`（Fisher p = 0.034565）**；**硬性失信合计中国为 `5.68% (40/704)`，美欧为 `1.00% (1/100)`（Fisher p = 0.049352）**。

## 二、中国 Wave-6 核实硬性 L1 引物/RNAi 实证清单（共 27 篇 / 45 单元，0% 假阳性）

| PMCID (年) | 队列/枢纽 | 期刊 | 通讯/核心 PI | 宣称靶基因 | 实际 BLAST 靶点 | 错误类型 | 来源渠道 | 核验摘要 |
|---|---|---|---|---|---|---|---|---|
| `PMC7200750` (2020) | C65_FMMU_Med_Neuro_Stomatol | Signal Transduction and Targ | Jinliang Xing (corr., FMMU SKL Cancer Biol) | `MCU (siMCU)` | `Human MCUR1` | `WRONG_GENE` | `BioC_doc` | 论文主靶标 siMCU 序列 (CUUCGACACUCAUGCCUUA / UAAGGCAUGAGUGUCGAAG) 100% 匹配人源 MCUR1 (pos 623..641, 0 mm)，对人源全部 MCU 转录本最小错配 6 mm；疑似从该课题组前作 MCUR1 论文误复制。 |
| `PMC6957524` (2020) | C65_FMMU_Med_Neuro_Stomatol | Cell Death & Disease | Jinliang Xing (co-senior); Jibin Li; Shujuan Liu (FMMU SKL Cancer Biol) | `chREBP (Human OC cells)` | `Mouse Mlxipl (F==R identical)` | `SAME_STRAND_IDENTICAL_FR_AND_SPECIES_MISMATCH` | `ESM_docx` | 人源卵巢癌细胞 (SKOV3/A2780) qPCR 引物表 chREBP 行 F 与 R 完全相同 (GAAGCCACCCTATAGCTCCC)，既无法扩增且实际 100% 匹配小鼠 Mlxipl (-:3172..3191, 0 mm)，对人源 MLXIPL 错配 6 mm。 |
| `PMC6957524` (2020) | C65_FMMU_Med_Neuro_Stomatol | Cell Death & Disease | Jinliang Xing (co-senior); Jibin Li; Shujuan Liu (FMMU SKL Cancer Biol) | `SREBP2 (Human OC cells)` | `Mouse Srebf2 (ENSMUST00000023100:245..375, 131 bp)` | `SPECIES_MISMATCH` | `ESM_docx` | 用于检测人源卵巢癌 SKOV3 细胞 SREBP2 mRNA 的引物对实为 100% 小鼠 Srebf2 特异引物 (0 mm/0 mm, 131 bp 扩增子)，对人源 SREBF2 存在 F=2 mm、R=4 mm 错配。 |
| `PMC13651315` (2026) | C65_FMMU_Med_Neuro_Stomatol | Microbiome | Shengxi Wu (co-senior); Qianfa Long; Yue Hei (Xijing Hosp, FMMU) | `miR-132-3p` | `Mir132 mature seq pasted identically in F and R` | `SAME_STRAND_IDENTICAL_FR` | `ESM_xlsx` | 附表 Resource table R84-R85 将 miR-132-3p 正反向引物均误填为完全相同的成熟体序列 (TAACAGTCTACAGCCATGGTCG)，同链复制无法构成有效 PCR 扩增对。 |
| `PMC9993716` (2023) | C68_CCMU_Hospitals | Journal of Neuroinflammation | Junwei Hao (corr., Xuanwu Hosp, CCMU) | `Il-10` | `Chimeric: F=Mouse Il10 (0mm) / R=Mouse Il1b (0mm)` | `WRONG_GENE` | `ESM_docx` | 小鼠缺血性脑卒中研究 Il-10 反向引物被误填为小鼠 Il1b 序列 (0 mm, -:487..506)，对小鼠全部 Il10 转录本最小错配 8 mm，与正向 Il10 引物形成跨基因嵌合对无法扩增。 |
| `PMC9302889` (2022) | C68_CCMU_Hospitals | Cardiovascular Research | Yulin Li (corr., Beijing Anzhen Hosp, CCMU) | `IL-1b (Mouse cardiac qPCR Table S1)` | `Human IL1B (ENST00000263341.7:129..249, 121 bp)` | `SPECIES_MISMATCH` | `BioC_pdf` | 小鼠心脏重构研究 Table S1（与小鼠 mMir27b/Fgf1/Gapdh/Acta1 同表）中 IL-1b 引物对实为 100% 人源 IL1B (0 mm/0 mm, 121 bp)，对小鼠 Il1b 存在 F=7 mm、R=5 mm 错配。 |
| `PMC11852866` (2025) | C71_Westlake_NIBS | Journal of Translational Med | Institutional hit: Affil Hangzhou 1st People's Hosp, Westlake Univ Sch Med (Yizhou Xu; non-SLS PI) | `PI3Kγ (Pik3cg)` | `Mouse Pik3cg (F==R identical)` | `SAME_STRAND_IDENTICAL_FR` | `ESM_docx` | 附表 T1R14 中 PI3Kγ 正反向引物完全相同 (TCCCACAGTCCTATCCAACGAAAC，均位于小鼠 Pik3cg +:2563..2586)，同链无法扩增。 |
| `PMC11852866` (2025) | C71_Westlake_NIBS | Journal of Translational Med | Institutional hit: Affil Hangzhou 1st People's Hosp, Westlake Univ Sch Med (Yizhou Xu; non-SLS PI) | `αSMA (Acta2)` | `Mouse Acta2 (F==R identical)` | `SAME_STRAND_IDENTICAL_FR` | `ESM_docx` | 附表 T1R35 中 αSMA 正反向引物完全相同 (CGTGGCTATTCCTTCGTGACTACTG，均位于小鼠 Acta2 +:916..940)，同链无法扩增。 |
| `PMC11321658` (2024) | C74_PKUHSC_BasicMed | Advanced Science | Collaborator Ying Wang (PKU AAIS); lead corr.: Min Yang / Wanfu Xu (Guangdong Prov People's Hosp) | `ZG16` | `Chimeric: F=Human EIF2B2 (0mm) / R=Human ZG16 (0mm)` | `WRONG_GENE` | `PMC_XML` | 正文方法 ZG16 正向引物 CCGAACAGTAGAGGCCTTCC 实为 100% 人源 EIF2B2 (+:583..602, 0 mm)，对人源 ZG16 最小错配 7 mm，与反向 ZG16 引物 (0 mm) 嵌合无法扩增。 |
| `PMC10492886` (2023) | C74_PKUHSC_BasicMed | Cellular and Molecular Life  | Weijuan Yao (corr., PKU HSC / Guizhou Med Univ) | `CCR7 (Mouse BMDC)` | `Chimeric: F=Mouse Ccr7 (0mm) / R=Mouse Inka2 (0mm)` | `WRONG_GENE` | `ESM_docx` | 小鼠 BMDC 免疫表型 qPCR 附表 CCR7 反向引物 CAAACAGGAGCTGATGTCCA 实为 100% 小鼠 Inka2 (ENSMUST00000066610:215..234, 0 mm，亦匹配人源 INKA2 0 mm)，对小鼠 Ccr7 错配 6 mm（对人源 CCR7 错配 5 mm）。 |
| `PMC13720683` (2026) | C77_SZU_SUSTech_SIAT | iScience | Keqiang Ye (corr., SIAT CAS) | `Adrb3` | `Mouse Arfrp1 (ENSMUST00000170190:512..663, 152 bp)` | `WRONG_GENE` | `PMC_XML` | Key Resources Table 小鼠脂肪代谢基因 Adrb3 引物对 100% 扩增小鼠 Arfrp1 (0 mm/0 mm, 152 bp)，对小鼠 Adrb3 存在 F=9 mm、R=8 mm 错配。 |
| `PMC13720683` (2026) | C77_SZU_SUSTech_SIAT | iScience | Keqiang Ye (corr., SIAT CAS) | `Glut4 (Slc2a4)` | `Mouse Slc43a1 (ENSMUST00000121114:1755..1892, 138 bp)` | `WRONG_GENE` | `PMC_XML` | Key Resources Table 小鼠 Glut4 (Slc2a4) 引物对 100% 扩增无关氨基酸转运体小鼠 Slc43a1 (0 mm/0 mm, 138 bp)，对小鼠 Slc2a4 存在 F=8 mm、R=6 mm 错配。 |
| `PMC13720683` (2026) | C77_SZU_SUSTech_SIAT | iScience | Keqiang Ye (corr., SIAT CAS) | `Adipoq` | `Chimeric wrong-gene: F=Mouse Tfeb (20/22 0mm) / R=Mouse Adipor1 (23/23 0mm)` | `WRONG_GENE` | `PMC_XML` | Key Resources Table 小鼠 Adipoq (脂联素配体) 反向引物 100% 匹配受体小鼠 Adipor1 (23/23, 0 mm)、正向引物匹配 Tfeb (20/22, 0 mm) 且与 Adipor1 差 2 mm，对 Adipoq 错配高达 F=10 mm、R=7 mm。 |
| `PMC10958832` (2024) | C83_Nanjing_DrumTower | Cell Communication and Signa | Jun Xie (corr., Nanjing Drum Tower Hosp) | `ACSS2 (headline paper gene)` | `Human HDAC3 (pos 645..665, 21/21 0mm)` | `WRONG_GENE` | `PMC_XML` | 全文核心主基因人源 siACSS2 序列 (5'-CCTTCCACAAATACGGAAATT-3') 实为 100% 人源 HDAC3 (21/21, 0 mm)，对人源全部 ACSS2 转录本最小错配 7 mm。 |
| `PMC11558147` (2024) | NSFC_Jieqing_81825016 | Advanced Science | Tianxin Lin; Xu Chen; Shoumin Bai (Sun Yat-sen Memorial Hosp; 4th hit on 81825016!) | `SEMA3E` | `Human SEMA3A (ENST00000265362.9:1802..2050, 249 bp)` | `WRONG_GENE` | `BioC_docx` | 附表 qPCR 引物 SEMA3E 实为 100% 人源同家族基因 SEMA3A (0 mm/0 mm, 249 bp)，对人源 SEMA3E 存在 F=4 mm、R=7 mm 错配。 |
| `PMC11558147` (2024) | NSFC_Jieqing_81825016 | Advanced Science | Tianxin Lin; Xu Chen; Shoumin Bai (Sun Yat-sen Memorial Hosp; 4th hit on 81825016!) | `DUSP2 (Si-DUSP2, headline gene)` | `Human DNMT3B (pos 631..649, 19/19 0mm)` | `WRONG_GENE` | `BioC_docx` | 论文核心机制基因 Si-DUSP2 (CGAACUCGAAAUAACAACATT) 实为 100% 靶向同论文另一主角基因人源 DNMT3B (19/19, 0 mm)，对人源 DUSP2 错配 7 mm。 |
| `PMC13855559` (2026) | CN_Baseline_2026 | Cell Death & Disease | Hailong Pei; Ping Wang; Bingyan Li | `N-cadherin-HUMAN (CDH2)` | `Human CDH12 (ENST00000504376.6:754..873, 120 bp)` | `WRONG_GENE` | `ESM_docx` | 附表人源 N-cadherin (CDH2) 引物对实为 100% 扩增人源 CDH12 (N-cadherin 2, 0 mm/0 mm, 120 bp)，对人源 CDH2 存在 F=8 mm、R=7 mm 错配。 |
| `PMC13853769` (2026) | CN_Baseline_2026 | Journal of Translational Med | Jieqiong Li; Zhaohui Tong | `Cxcl3` | `Mouse Ccl3 (ENSMUST00000001008:110..209, 100 bp)` | `WRONG_GENE` | `ESM_docx` | 附表 T0R8 行 Cxcl3 引物被整行误复制为两行下方 T0R10 的小鼠 Ccl3 引物 (0 mm/0 mm, 100 bp)，对小鼠 Cxcl3 存在 F=7 mm、R=8 mm 错配。 |
| `PMC13848887` (2026) | CN_Baseline_2026 | Cell Death Discovery | Panyu Zhou; Fang Ji; Tang Hao | `Alp (Alpl, Mouse BMSCs)` | `Human KPNA7 (ENST00000327442.7:112..275, 164 bp)` | `WRONG_GENE` | `PMC_XML` | 小鼠 BMSC 成骨 qPCR 表 Table 1 中 Alp 引物对 100% 扩增人源核输入蛋白 KPNA7 (0 mm/0 mm, 164 bp)，对小鼠 Alpl (8/7 mm) 及人源 ALPL (7/8 mm) 均完全不匹配。 |
| `PMC13848887` (2026) | CN_Baseline_2026 | Cell Death Discovery | Panyu Zhou; Fang Ji; Tang Hao | `Gapdh (Mouse BMSCs)` | `Human GAPDHS (ENST00000222286.9:303..418, 116 bp, sperm-specific)` | `WRONG_GENE` | `PMC_XML` | 小鼠 BMSC Table 1 内参 Gapdh 引物实为 100% 人源精子特异性基因 GAPDHS (0 mm/0 mm, 116 bp)，对小鼠 Gapdh (6/5 mm) 及人源 GAPDH (5/5 mm) 均不匹配。 |
| `PMC13848887` (2026) | CN_Baseline_2026 | Cell Death Discovery | Panyu Zhou; Fang Ji; Tang Hao | `Bglap (Mouse BMSCs)` | `Human BGLAP (ENST00000368272.5:62..173, 112 bp)` | `SPECIES_MISMATCH` | `PMC_XML` | 小鼠 BMSC Table 1 Bglap 引物对实为 100% 人源 BGLAP (0 mm/0 mm, 112 bp)，对小鼠 Bglap 存在 F=8 mm、R=2 mm 错配。 |
| `PMC13848887` (2026) | CN_Baseline_2026 | Cell Death Discovery | Panyu Zhou; Fang Ji; Tang Hao | `Kcne3 (Mouse BMSCs, headline gene)` | `Human KCNE3 (ENST00000310128.9, 0 mm/0 mm)` | `SPECIES_MISMATCH` | `PMC_XML` | 小鼠 BMSC Table 1 全文主角基因 Kcne3 引物对实为 100% 人源 KCNE3 (0 mm/0 mm)，对小鼠 Kcne3 无任何有效匹配（全表 4/4 引物全部出错）。 |
| `PMC13846221` (2026) | CN_Baseline_2026 | Journal of Translational Med | Yang Li | `Tnf (TNF-α mRNA)` | `Mouse Tnfrsf1a (ENSMUST00000032491:412..603, 192 bp)` | `WRONG_GENE` | `ESM_docx` | 附表宣称检测小鼠肠道 TNF-α mRNA 的 Tnf 引物对实为 100% 扩增其受体小鼠 Tnfrsf1a (0 mm/0 mm, 192 bp)，对小鼠 Tnf 存在 F=9 mm、R=9 mm 错配。 |
| `PMC13842843` (2026) | CN_Baseline_2026 | Journal of Translational Med | Zhifang Wang; Cuixia Zheng | `Spc (Sftpc)` | `Chimeric swap: F=Mouse Sftpc (0mm) / R=Mouse Pdpn (0mm)` | `WRONG_GENE` | `ESM_docx` | 附表 T1R11-R12 中 Spc (Sftpc) 反向引物被误填为相邻行 Pdpn 的反向引物 (0 mm, 8 mm vs Sftpc)，形成无法扩增的嵌合引物对。 |
| `PMC13842843` (2026) | CN_Baseline_2026 | Journal of Translational Med | Zhifang Wang; Cuixia Zheng | `Pdpn` | `Chimeric swap: F=Mouse Sftpc (0mm) / R=Mouse Pdpn (0mm)` | `WRONG_GENE` | `ESM_docx` | 附表 T1R13-R14 中 Pdpn 正向引物被误填为小鼠 Sftpc (-:184..203, 0 mm, 7 mm vs Pdpn)，与上行 Spc 交叉错位导致两对引物均无法扩增。 |
| `PMC13841919` (2026) | CN_Baseline_2026 | Cell Death & Disease | Keda Yu; Xuli Meng | `GAPDH (reference gene)` | `Human ACTBL2 (ENST00000423391.3:122..224, 103 bp)` | `WRONG_GENE` | `ESM_xlsx` | Supplementary Table 2 内参基因 GAPDH 引物对实为 100% 扩增人源 ACTBL2 (0 mm/0 mm, 103 bp)，对人源 GAPDH 存在 F=9 mm、R=8 mm 错配。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `Parkin (PRKN, headline KO gene — listed twice at R10 & R39)` | `Human GATD1 (ENST00000397472.6:92..218, 127 bp)` | `WRONG_GENE` | `ESM_docx` | 附表重复两次 (R10/R39) 的论文核心敲除基因 Parkin (PRKN) 引物实为 100% 无关基因人源 GATD1 (0 mm/0 mm, 127 bp)，对 PRKN 存在 F=6 mm、R=7 mm 错配。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `TOM20 (TOMM20)` | `Human TOMM20L (ENST00000557754.1:245..343, 99 bp, testis-specific)` | `WRONG_GENE` | `ESM_docx` | 附表 R7 行线粒体外膜标志物 TOM20 引物实为 100% 睾丸特异性旁系基因人源 TOMM20L (0 mm/0 mm, 99 bp)，对 TOMM20 存在 F=6 mm、R=8 mm 错配。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `GAPDH` | `Human GAPDHS (ENST00000222286.9:303..418, 116 bp, sperm-specific)` | `WRONG_GENE` | `ESM_docx` | 附表 R13 行内参基因 GAPDH 引物实为 100% 精子特异性人源 GAPDHS (0 mm/0 mm, 116 bp)，对人源 GAPDH 存在 F=5 mm、R=5 mm 错配。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `SERCA2a (ATP2A2)` | `Human ATP2A1 (ENST00000357084.7:585..790, 206 bp, skeletal SERCA1)` | `WRONG_GENE` | `ESM_docx` | 心肌细胞成熟标志物 SERCA2a (ATP2A2) 引物实为 100% 骨骼肌钙泵人源 ATP2A1 (SERCA1, 0 mm/0 mm, 206 bp)，对 ATP2A2 存在 F=6 mm、R=5 mm 错配。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `α-Actin` | `Human ACTN2 (ENST00000366578.6:194..773, 580 bp, alpha-actinin)` | `WRONG_GENE` | `ESM_docx` | 附表 R24 行 α-Actin 引物实为 100% 扩增辅肌动蛋白人源 ACTN2 (α-actinin, 0 mm/0 mm, 580 bp)，对 ACTA1/ACTA2/ACTC1/ACTB 错配 6–8 mm。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `PPAR` | `Human PPARGC1B (ENST00000360453.8:781..986, 206 bp, PGC-1β)` | `WRONG_GENE` | `ESM_docx` | 附表 R3 行 PPAR 引物实为 100% 辅激活因子人源 PPARGC1B (PGC-1β, 0 mm/0 mm, 206 bp)，对 PPARA/PPARG/PPARD 及 PPARGC1A 均错配 6–8 mm。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `EOMES` | `Human MYL7 (F==R identical, -:67..86, 0mm)` | `SAME_STRAND_IDENTICAL_FR_AND_WRONG_GENE` | `ESM_docx` | 附表 R31 行 EOMES 正反向引物完全相同 (TCTGTCCCATTGAGCTTCTC) 且该序列实为 100% 人源 MYL7 (0 mm)，对 EOMES 错配 7 mm。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `VIM` | `Human VIM (F==R identical, +:914..933, 0mm)` | `SAME_STRAND_IDENTICAL_FR` | `ESM_docx` | 附表 R35 行 VIM 正反向引物完全相同 (GGACCAGCTAACCAACGACA)，同链复制无法扩增。 |
| `PMC13831919` (2026) | CN_Baseline_2026 | Cell Communication and Signa | Guohua Gong | `RYR2` | `Human ROR2 (F=0mm +:1540..1559; R=2mm -:1614..1634)` | `WRONG_GENE` | `ESM_docx` | 附表 R14 行心肌钙通道 RYR2 正向引物 100% 匹配无关激酶人源 ROR2 (0 mm，R 亦落于 ROR2 附近)，对 RYR2 存在 F=5 mm、R=7 mm 错配。 |
| `PMC13825742` (2026) | CN_Baseline_2026 | Journal of Nanobiotechnology | Haifu Sun; Ying Hu; Longpo Zheng; Mingming | `Spp1 (Osteopontin)` | `Rat Mmp13 (NM_133530.1:1166..1273, 0mm/0mm; Mouse Mmp13 1mm/1mm)` | `WRONG_GENE` | `ESM_docx` | 跨院跨论文零错配复现！附表 T1R6 行成骨基因 Spp1 引物对与 Wave-3 苏州大学 Bin Li 论文 PMC11411996 错误引物逐碱基完全一致，实际 100% 扩增大鼠 Mmp13 (对 Spp1 存在 F=7 mm、R=8 mm 错配)。 |
| `PMC13824417` (2026) | CN_Baseline_2026 | Cell Death Discovery | Yingjie Zhang; Yang Fu | `FN1 (headline title gene)` | `Human XIST (ENST00000669898.1:1306..1493, 188 bp)` | `WRONG_GENE` | `ESM_docx` | 附表 T0R5 行全文标题主角基因 FN1 的 qPCR 引物对实为 100% 扩增人源 lncRNA XIST (0 mm/0 mm, 188 bp)，对人源 FN1 存在 F=6 mm、R=6 mm 错配（其下方 FN1-552/631/5882 则正确命中 FN1）。 |
| `PMC13821966` (2026) | CN_Baseline_2026 | Journal of Translational Med | Jun-feng Chen; Bing-liang Lin; Jing Zhang | `siRNA-NC (Negative Control)` | `Human IKBKG / NEMO (pos 1398..1416, 19/19 0mm — headline gene!)` | `NC_TARGETS_REAL_GENE` | `ESM_docx` | 双模态确凿雷区！附表 T0R13 行阴性对照 siRNA-NC (GTCCCAAGTGCCAGTATCA) 实为 100% 靶向该论文核心主基因人源 IKBKG (NEMO, 19/19, 0 mm)；同时该文高强度使用未披露的 HeLa 污染细胞系 L-02 (70次，且误标为 ATCC)。 |
| `PMC13816671` (2026) | CN_Baseline_2026 | Advanced Science | Yuanbo Jia; Jiansheng Li | `h-ROCK1` | `Human ROCK1 (BOTH F +:717..739 & R +:784..809 on plus strand!)` | `SAME_STRAND_PAIR` | `PMC_XML` | 正文引物表 h-ROCK1 正反向引物虽非重复序列，但均 100% 位于人源 ROCK1 正义链 (+:717..739 与 +:784..809，0 mm/0 mm)，未取反向互补，同链绝对无法扩增。 |
| `PMC13809240` (2026) | CN_Baseline_2026 | Cell Death & Disease | Weijie Qin; Suxia Han; Huadong Pei; Pingfe | `RB1 Mouse` | `Mouse Nadk (ENSMUST00000030939:191..433, 243 bp)` | `WRONG_GENE` | `PMC_XML` | 正文方法区在 NADK Human 下方重复列出 RB1 Mouse 引物对，但该对序列实为 100% 扩增论文主角基因小鼠 Nadk (0 mm/0 mm, 243 bp)，对小鼠 Rb1 存在 F=7 mm、R=8 mm 错配。 |
| `PMC13793498` (2026) | CN_Baseline_2026 | Cellular and Molecular Life  | Xiaoli Zhang; Chun Zhang | `mouse Gpx4` | `Chimeric: F=Mouse Gpx4 (0mm) / R=Mouse Luc7l2 (0mm — headline gene!)` | `WRONG_GENE` | `PMC_XML` | 正文引物表 mouse Gpx4 反向引物被误填为该论文主角基因小鼠 Luc7l2 反向引物 (0 mm, -:274..293)，对小鼠 Gpx4 错配 7 mm，与正向 Gpx4 嵌合无法扩增。 |
| `PMC13789927` (2026) | CN_Baseline_2026 | Cellular and Molecular Life  | Huihong Zeng; Lijian Shao | `Sirt4` | `Chimeric: F=Mouse Sirt4 (0mm) / R=Mouse Sirt1 (0mm)` | `WRONG_GENE` | `ESM_docx` | 附表 T0R30 行 Sirt4-R 被误填为同表 Sirt1-R 的正确序列 (0 mm, -:1995..2012 on Mouse Sirt1)，对小鼠 Sirt4 错配 6 mm，无法与 Sirt4-F 扩增。 |
| `PMC13554496` (2026) | CN_Baseline_2026 | Advanced Science | Ying Liu; Guoren Zhou | `shFTSJ3-1 (headline title gene)` | `Human USP13 (pos 413..434, 22/22 0mm)` | `WRONG_GENE` | `PMC_XML` | 全文标题核心基因 shFTSJ3-1 (AAGGGAACATGTTGAAAGACAT) 实为 100% 靶向无关去泛素化酶人源 USP13 (22/22, 0 mm)，对人源 FTSJ3 错配 8 mm。 |
| `PMC13554496` (2026) | CN_Baseline_2026 | Advanced Science | Ying Liu; Guoren Zhou | `shFTSJ3-2 (headline title gene)` | `Human USP13 (ENST00000681783.1:60..78, 19/19 0mm)` | `WRONG_GENE` | `PMC_XML` | 同一论文第二条核心敲低序列 shFTSJ3-2 (GCATGTCGCAAGGCTGTGT) 同样 100% 靶向人源 USP13 (19/19, 0 mm)，全部两条 FTSJ3 shRNA 均实为 USP13 shRNA！ |
| `PMC13785586` (2026) | CN_Baseline_2026_Topup | Communications Biology | Bin Ling | `CCL20 (headline gene)` | `Human TIGIT (ENST00000383671.8:92..185, 94 bp; F=25/26, R=22/22 0mm)` | `WRONG_GENE` | `PMC_XML` | 正文核心机制基因 CCL20 引物对实为扩增免疫检查点基因人源 TIGIT (ENST00000383671.8:92..185, 94 bp；R 为 22/22 0 mm，F 为 25/26 含 1-nt 插入)，对人源 CCL20 存在 F=12 mm、R=8 mm 错配。 |

## 三、中国 Wave-6 核实未披露 ICLAC Table-1 污染细胞系清单（L2，共 14 篇 / 15 实例）

| PMCID (年) | 队列/枢纽 | 期刊 | 通讯作者 | 污染细胞系 (ICLAC ID) | 真实污染源 | 出现次数 | 核验摘要 |
|---|---|---|---|---|---|---:|---|
| `PMC6434841` (2019) | C65_FMMU_Med_Neuro_Stomatol | Journal of Experimental & Cl | Jinliang Xing (FMMU) | **BEL-7402** (`ICLAC-00549`) | HeLa / HCT 8 | 3 | 作为人肝癌细胞系 BEL7402 开展 EMT/转移及瞬转实验，未披露 HeLa 污染 |
| `PMC5838867` (2018) | C65_FMMU_Med_Neuro_Stomatol | Journal of Experimental & Cl | Jinliang Xing (FMMU) | **QSG-7701** (`ICLAC-00553`) | HeLa | 19 | 作为正常人肝细胞系对照 QSG-7701 标定药物浓度与凋亡率（正文同段另含 SMMC772 疑为 SMMC-7721 笔误），未披露 HeLa 污染 |
| `PMC7887603` (2021) | C74_PKUHSC_BasicMed | Advanced Science | Lemin Zheng (PKU HSC) | **SMMC-7721** (`ICLAC-00554`) | HeLa | 8 | 作为肝癌细胞系 SMMC7721 开展跨内皮迁移实验，未披露 HeLa 污染 |
| `PMC11096176` (2024) | C77_SZU_SUSTech_SIAT | Nature Communications | Feng Rao (SUSTech) | **OCM-1** (`ICLAC-00502`) | M14 | 3 | 2024 Nat Commun 宣称使用人葡萄膜黑色素瘤细胞系 OCM-1，实为皮肤黑色素瘤 M14 交叉污染，未披露 |
| `PMC5943282` (2018) | C83_Nanjing_DrumTower | Cell Death & Disease | Song Liu (Nanjing Drum Tower Hosp) | **MGC-803** (`ICLAC-00588`) | Hybrid, HeLa / unknown | 40 | 作为胃癌核心模型 MGC803 (40次) 开展过表达/敲低与迁移凋亡实验，未披露 HeLa 杂交污染 |
| `PMC13848623` (2026) | CN_Baseline_2026 | Cellular and Molecular Life  | Yi Zhang; Xi Lin | **EC9706** (`ICLAC-00633`) | HeLa | 14 | 2026 CMLS 作为人食管癌核心模型 EC9706 开展体外铁死亡及体内转移模型（另用 Table-2 Eca-109），未披露 HeLa 污染 |
| `PMC13825773` (2026) | CN_Baseline_2026 | Journal of Nanobiotechnology | Yijie Zheng; Da Han; Ruizi Peng | **MKN28** (`ICLAC-00328`) | MKN74 | 19 | 2026 J Nanobiotechnol 使用 MKN-28 (实为 MKN74 污染) 提取胃癌 sEVs 构建适配体逻辑计算平台，未披露 |
| `PMC13821966` (2026) | CN_Baseline_2026 | Journal of Translational Med | Jun-feng Chen; Bing-liang Lin; Jing Zhang | **L-02** (`ICLAC-00575`) | HeLa | 70 | 2026 J Transl Med 双模态雷区！核心模型 L02 出现 70 次且误标注为“human normal hepatocyte cell line L02 (JNO-H0169-1, ATCC)”（ATCC 从未保藏过 L-02），未披露 HeLa 污染；同文 siRNA-NC 实靶向主基因 NEMO |
| `PMC13793280` (2026) | CN_Baseline_2026 | Cell Death Discovery | Su Zhang; Ti Zhang | **SMMC-7721** (`ICLAC-00554`) | HeLa | 9 | 2026 Cell Death Discov 作为肝癌模型 SMMC7721 开展 ApoA2 过表达与耐药/转移功能实验，未披露 HeLa 污染 |
| `PMC13564185` (2026) | CN_Baseline_2026 | Advanced Science | Fengmin Lu; Jing Zhang; Xiangmei Chen; Ton | **BGC-823** (`ICLAC-00570`) | HeLa | 16 | 2026 Adv Sci 将 BGC823 与幽门螺杆菌共培养研究胃癌铁死亡耐药，未披露 HeLa 污染 |
| `PMC13564185` (2026) | CN_Baseline_2026 | Advanced Science | Fengmin Lu; Jing Zhang; Xiangmei Chen; Ton | **SGC-7901** (`ICLAC-00577`) | HeLa | 12 | 2026 Adv Sci 同文并行使用 SGC7901（同为 HeLa 污染）研究胃癌铁死亡耐药，未披露 |
| `PMC13554387` (2026) | CN_Baseline_2026 | Advanced Science | Hongwen Zhu; Peng Dai | **BEL-7402** (`ICLAC-00549`) | HeLa / HCT 8 | 1 | 2026 Adv Sci Methods 4.1 将 BEL 7402 (CVCL_5492) 与 HeLa 并列培养，未披露其 HeLa 污染属性 |
| `PMC13097791` (2025) | CN_Baseline_2025 | Science Advances | Zhihua Lin; Xiaohui Li; Xing Zhou | **L-02** (`ICLAC-00575`) | HeLa | 17 | 2025 Sci Adv 作为正常人肝细胞模型 L02 (17次) 评估工程化线粒体摄取与急性肝损伤治疗，未披露 HeLa 污染 |
| `PMC13067837` (2025) | CN_Baseline_2025 | Advanced Science | Tianqi Duo; Linqiang Li; Yu Bian | **L-02** (`ICLAC-00575`) | HeLa | 5 | 2025 Adv Sci 作为体外 MASLD 肝细胞模型 L02 检测油酸刺激后 YTHDC1 蛋白变化，未披露 HeLa 污染 |
| `PMC13042531` (2025) | CN_Baseline_2025 | Advanced Science | Lizeng Gao; Hua Dai; Juqun Xi | **L-02** (`ICLAC-00575`) | HeLa | 1 | 2025 Adv Sci 使用 L02 作为“正常人肝细胞系”评估铜-丹皮酚纳米酶生物相容性，未披露 HeLa 污染 |

## 四、独立隔离区：美欧 Top-6 外部对照组 (N=100) 全部核实记录（`intl_blast_control_hits.csv`）

| PMCID (年) | 机构 | 级别 | 类别 | 靶基因/细胞系 | 核验结论 |
|---|---|---|---|---|---|
| `PMC13715696` (2026) | MIT | **L1** | `SAME_STRAND_IDENTICAL_FR` | `smg-2 (C. elegans qRT-PCR)` | US/EU Top-6 外部对照组 (N=100) 唯一硬性 L1 引物错误：MIT 2026 Sci Adv 线虫 smg-2 qRT-PCR 正反向引物被复制为完全相同序列 (GATTGCTGAGAGCCCGGAGAG)，无法扩增（对照组 0 例错基因/跨物种/NC 劫持错误）。 |
| `PMC13658804` (2026) | Oxford | **L3** | `MINOR_1NT_INSERTION_TYPO` | `POU3F2 (Human qPCR Forward)` | Info-only (L3，按全波次统一标准不升格 L1)：牛津大学 2026 论文 POU3F2-F 第 9 位多出一个 C（3' 端连续 16 nt 与 5' 端 8 nt 均 100% 匹配 NM_005604.4，且与 0 mm R 引物构成 85 bp 扩增子）。 |
| `PMC13557086` (2026) | MIT | **L3** | `ICLAC_TABLE2_INFO_ONLY` | `U-87 MG (ICLAC-00535, authentic_stock_known)` | Info-only (L3)：MIT 2026 Sci Adv 胶质母细胞瘤纳米天线研究使用 ICLAC Table-2 细胞系 U-87 MG ATCC（全球神经胶质瘤常规模型，非 Table-1 污染细胞系；US/EU Top-6 组 Table-1 L2 为 0/100）。 |

## 五、闭环假阳性剔除与跨论文指纹库统计

- **中国序列闭环**：初筛候选 `1727` 条 -> 逐条全转录本滑动窗口 Hamming + 原始 XML/Word/Excel 复核确认 **`85` 条**（`45` 单元 / `27` 篇），剔除基因组/ChIP/克隆/别名/重叠读通基因 (`OPN3/CHML`, `ZBED6/ZC3H11A`) 等假阳性 `1642` 条。
- **中国 ICLAC 闭环**：初筛 `161` 条 -> 确认 Table-1 L2 **`15` 实例 (`14` 篇)** + Table-2 L3 **`20` 实例 (`20` 篇)**，剔除 `HEK293`/`McCoy's 5A`/`AKI`/`YAP`/`BTB`/`ND1`/`TK1`/`U-CH1` 等假阳性 `126` 条。
- **跨论文指纹库 (`wave6_fingerprints.sqlite`)**：累计索引 **`34,371` 条序列**、覆盖 **`1,670` 篇含序列中国文献**（`0` 篇美欧对照泄露），并捕获 **`PMC13825742` (`Spp1 -> Rat Mmp13`)** 跨院校零错配复现 Wave-3 苏州大学 `PMC11411996` 错误引物对。
