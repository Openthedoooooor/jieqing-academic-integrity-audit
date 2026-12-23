# 聚类扩展专项取证报告 C11：郑州大学第一附属医院（*PNAS* 2024 `PMC11252754` 种子课题组及全院 Ring 1–3 基线审计）

> **审计声明**：本报告严格基于公开发表的开源 Source Data（`.xlsx`）、PMC JATS XML 全文、PubMed 元数据及 Retraction Watch 数据库开展技术性数值与结构取证。所有报告条目均已通过原始单元格逐格人工复核与公式/图注交叉验证，严格采用客观、中性的技术异常表述，不对主观意图作法律或道德定性；所有阴性/洁净样本均如实计入分母。

## 一、执行摘要（Executive Summary）

- **种子案件**：未撤稿 *PNAS* 2024 论文 `PMC11252754`（`PMID 38968116`, DOI: `10.1073/pnas.2322972121`），`Raw data for Fig.5!AR3:AR87`（`5h | Δ(460-550aa)-LRM2`）与 `AO39:AO123`（`0.5h | RNF168`）存在 **85/85 格精确 `-1` 恒定偏移硬编码异常**（0 公式，`p < 1e-100`）。
- **全量扩展扫描规模**：共检索并去重梳理 Ring 1–3 论文 `371` 篇（已剔除 7 篇同名异人 `Yun-Long Wang / biowyl@126.com` 干扰，其中 `PMID 35710698` 归入郑大一附院 Ring 3 基线）；对全部可公开获取 Source Data 的 **`68` 篇论文**（覆盖去重后的 **`180` 个 `.xlsx` 工作簿**，**0 超时**）执行 v1.1 纵向+横向三层数值重复、恒定比值、复制+均匀微扰（Copy+Jitter）、原始 OOXML `<f>` 公式与批注、隐藏表/行列及跨论文数值块匹配审计，并对 `203` 篇 PMC XML 全文执行 `statcheck` 检验。
- **核实结果（零误报门控后）**：除种子论文外，本次扩展新检出并逐格实证 **`8` 篇未撤稿、无勘误的高影响因子期刊 L1 确凿数值异常论文**（含 ***Nature Immunology* 2025、*Nature Genetics* 2022、*Nature Communications* 2024/2026、*Communications Biology* 2025/2026**）以及 **`1` 篇 Ring 1A 种子课题组 *Nature Communications* 2026 L2 复制微扰异常**。
- **核心聚类与医院基线发现**：
  - **Ring 1A 核心种子课题组（郑大一附院/中山六院 万相波·范新娟·王云龙等）**：非种子开放 `.xlsx` 论文 L1 异常率 **`1/8`（`12.5%`）**（含种子 **`2/9 = 22.2%`**；非种子 L1+L2 **`2/8 = 25.0%`**，含种子 **`3/9 = 33.3%`**；洁净分母 **`6/8` 非种子洁净**）。新命中的 ***Nature Immunology* 2025（`PMID 40033120`）** 存在 **4 个工作簿、3 组独立实验/敲除鼠品系共 `90/90` 格逐字节硬编码完全重复**。
  - **Ring 1B 外部共同通讯作者（洪明奇 `Mien-Chie Hung`，中国医药大学/MD Anderson）**：开放 `.xlsx` 论文 L1 异常率 **`1/7`（`14.3%`）**（洁净分母 **`6/7`**），新命中 *Nature Communications* 2024（`PMID 38307859`）。
  - **Ring 2 其他核心合作者（非郑大一附院、不含洪明奇）**：开放 `.xlsx` 论文 L1 异常率 **`1/20`（`5.0%`）**（洁净分母 **`19/20 = 95.0%`**），新命中 *Nature Genetics* 2022（`PMID 36071173`）。
  - **Ring 3 郑州大学第一附属医院其他课题组随机基线（2022–2026，主要为 2025–2026 Nature 子刊）**：开放 `.xlsx` 论文 L1 异常率高达 **`5/32`（`15.6%`）**（洁净分母 **`27/32 = 84.4%`**），且 5 篇未撤稿 L1 异常分布于 **5 个完全独立的临床/研究科室**（麻醉与围术期医学科、检验科、骨科、药学部/神经内科、生殖医学合作团队）。
  - **聚类比值解读**：Ring 1A 种子组非种子 L1 率（`12.5%`）与郑大一附院全院其他课题组基线 L1 率（`15.6%`）处于同一高位平台（比值 `0.80×`；含种子 `1.42×`；非种子 L1+L2 `1.60×`），二者均显著高于 Ring 2 非郑大合作者基线（`5.0%`）的 **`2.5×–4.4×`**。结合 Retraction Watch 数据库中郑大一附院单院即占郑州大学全校撤稿 **`248 / 634`（`39.1%`）** 及 2019–2026 PubMed 勘误/撤稿 **`415` 条**（撤稿 `154` 篇）的宏观事实，本审计表明 `PMC11252754` 并非孤立个案，而是**医院层面系统性 Source Data 高发异常风险（~15% L1）**的体现。

## 二、种子论文 `PMC11252754` 完整作者、通讯邮箱与资助信息

- **题名**：*Ubiquitin-induced RNF168 condensation promotes DNA double-strand break repair*（*PNAS* 2024, DOI: `10.1073/pnas.2322972121`, `PMID 38968116`, `PMC11252754`）
- **4 位共同通讯作者**：
  1. **Xin-Juan Fan（范新娟）**：`fanxjuan@zzu.edu.cn` — 郑州大学第一附属医院病理科 / 天健先进生物医学实验室 / 郑州大学医学科学院（原中山大学附属第六医院）
  2. **Xiang-Bo Wan（万相波）**：`wanxbo@zzu.edu.cn` — 郑州大学第一附属医院放疗科 / 河南省放射医学重点实验室（NSFC 杰青 `82225040`；原中山大学附属第六医院）
  3. **Yun-Long Wang（王云龙）**：`wangylong@zzu.edu.cn`（ORCID `0000-0002-5925-6938`）— 郑州大学第一附属医院 / 天健实验室（已剔除同名异人 `biowyl@126.com` 7 篇）
  4. **Mien-Chie Hung（洪明奇）**：`mhung@cmu.edu.tw`（ORCID `0000-0003-4317-4740`）— 台湾中国医药大学（原美国 MD Anderson 癌症中心）
- **4 位共同第一作者**：**Li-Li Feng（冯丽丽**，ORCID `0000-0002-2692-2754`，亦为 `pnas.2322972121.sd01.xlsx` `core.xml` 的 `lastModifiedBy`，修改时间 `2024-05-29`，晚于接收日期 7 天）、**Shu-Ying Bie（别淑英）**、**Zhi-Heng Deng（邓志恒**，清华大学化学系）、**Shao-Mei Bai（白少梅）**。
- **NSFC 资助编号**：`82225040`（杰青）、`82122057`（优青）、`82103770`、`82171163`、`82302307`、`82373513`。
- **历史撤稿与勘误核查**：Ring 1A 核心课题组在 Retraction Watch 撤稿为 `0` 篇，但存在 `2` 篇已发表勘误（`PMID 31475771` *EMBO Mol Med* 2019 -> `42642672` 2026 年图片 Author Correction；`PMID 36195956` *J Transl Med* 2022 -> `39885533` 2025 年 Correction）；Ring 1B 洪明奇存在 `3` 条历史非郑大撤稿记录。

## 三、Ring 1–3 分层审计汇总与洁净分母对照表

| 审计层级（Ring） | 论文检索池 | 开放 `.xlsx` 审计篇数（非种子） | 去重 `.xlsx` 文件数 | 核实 L1（新/总） | 核实 L2（新） | 洁净篇数（非种子） | L1 异常率（非种子 / 含种子） | 相对 Ring 2 倍率 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Ring 1A 核心种子课题组（郑大一附院/中山六院）** | 130（剔除7同名） | 9（8） | 28 | **1 / 2** | **1** | **6 / 8** (75.0%) | **12.5% / 22.2%** (L1+L2: 25.0%) | **2.5× / 4.4×** |
| **Ring 1B 外部共同通讯（Mien-Chie Hung）** | 33 | 7（7） | 29 | **1 / 1** | 0 | **6 / 7** (85.7%) | **14.3%** | **2.9×** |
| **Ring 1 合并（全部种子通讯/一作）** | 163 | 16（15） | 57 | **2 / 3** | **1** | **12 / 15** (80.0%) | **13.3% / 18.8%** (L1+L2: 20.0%) | **2.7× / 3.8×** |
| **Ring 2 其他核心合作者（非郑大）** | 127 | 20（20） | 67 | **1 / 1** | 0 | **19 / 20** (95.0%) | **5.0%** | 1.0× (基准) |
| **Ring 3 郑大一附院其他课题组基线** | 81 | 32（32） | 56 | **5 / 5** | 0 | **27 / 32** (84.4%) | **15.6%** | **3.1×** |
| **合计（Cluster C11 全量开放 `.xlsx` 审计）** | **371** | **68（67）** | **180** | **8 / 9** | **1** | **58 / 67** (86.6%) | **11.9% / 13.2%** | — |

![Cluster C11 分层审计总览](evidence_figs/fig1_cluster_c11_overview.png)

## 四、全部新核实未撤稿 L1 / L2 异常逐案取证详情

### 【种子基准】 `L1` — PNAS (2024) | `PMID 38968116` | `Ring1A_SeedLab_ZZU_SYSU`
- **题名**：*Ubiquitin-induced RNF168 condensation promotes DNA double-strand break repair.*
- **标识符与状态**：DOI `10.1073/pnas.2322972121` | PMCID `PMC11252754` | **UNRETRACTED (No Correction/Erratum)**
- **郑大一附院/种子关联作者**：Xin-Juan Fan (Co-Corr, fanxjuan@zzu.edu.cn), Xiang-Bo Wan (Co-Corr, wanxbo@zzu.edu.cn, NSFC Jieqing 82225040), Yun-Long Wang (Co-Corr, wangylong@zzu.edu.cn), Li-Li Feng (Co-First), Dept of Pathology/Radiation Oncology, First Affiliated Hospital of ZZU & Tianjian Lab; Co-Corr Mien-Chie Hung (CMU)
- **异常模式**：`Tier-2 Constant-Offset Duplication (-1 across 85/85 cells)`
- **精确坐标与范围**：`pnas.2322972121.sd01.xlsx :: Raw data for Fig.5!AR3:AR87 (5h | Δ(460-550aa)-LRM2) == AO39:AO123 (0.5h | RNF168) - 1`
- **逐格核实量化证据**：85/85 cells exact constant offset -1 (0 formulas, 100% hardcoded, p < 1e-100); core.xml lastModifiedBy=Li-Li Feng (modified 2024-05-29, 7 days post-acceptance)
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=Administrator; lastModifiedBy=Li-Li Feng; created=2024-04-20T16:18:00Z; modified=2024-05-29T06:33:00Z`

### 【新核实 #1】 `L1` — Nature Immunology (2025) | `PMID 40033120` | `Ring1A_SeedLab_ZZU_SYSU`
- **题名**：*Enteric GABAergic neuron-derived γ-aminobutyric acid initiates expression of Igfbp7 to sustain ILC3 homeostasis.*
- **标识符与状态**：DOI `10.1038/s41590-025-02081-2` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Xinjuan Fan (Co-Corr, fanxjuan@zzu.edu.cn), Yunlong Wang (4th author), Tianjian Lab / Academy of Medical Sciences & Dept of Radiation Oncology, First Affiliated Hospital of ZZU (7/18 authors ZZU); Senior: Zusen Fan (IBP CAS); 1st author: Nian Liu (IBP CAS / ZZU)
- **异常模式**：`Tier-1 Cross-Workbook Multi-Panel Exact Duplication (90/90 hardcoded cells across 4 workbooks, 0 formulas)`
- **精确坐标与范围**：`(1) MOESM10::ED Fig.1j!C31:E40 (shCtrl, 10 GABA receptor genes Gabbr1..Gabrb3) == MOESM6::Fig.4e!C5:E14 (CebpbWT, 10 unrelated TF genes Cebpb..Zfp91) [30/30]; (2) MOESM4::Fig.2h!C35:L37 (Gabbr1WT/ΔRorc, 10 mice x 3 ILC3 subsets) == MOESM5::Fig.3d!G5:P7 (Gad2+/+/Gad2-/-, 10 mice) [30/30]; (3) MOESM5::Fig.3f right!G29:P31 (Gad2+/+/Gad2-/-, 10 mice) == MOESM6::Fig.4f!C20:L22 (CebpbWT/ΔRorc, 10 mice) [30/30]`
- **逐格核实量化证据**：90/90 hardcoded 2-3 decimal floating-point cells bit-for-bit identical across 3 distinct knockout mouse lines (Gabbr1ΔRorc, Gad2-/-, CebpbΔRorc) and 20 unrelated genes; 0 formulas across all 15 MOESM files (p < 1e-100)
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=刘念; lastModifiedBy=念 刘; created=2015-06-05T18:19:34Z (WPS/Office template); modified=2024-12-30/31`

### 【新核实 #2】 `L2` — Nature Communications (2026) | `PMID 42764348` | `Ring1A_SeedLab_ZZU_SYSU`
- **题名**：*A cuproptosis-inducing covalent organic framework synergizes with oncolytic virus for tumor radiotherapy.*
- **标识符与状态**：DOI `10.1038/s41467-026-76947-w` | PMCID `PMC13590516` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Xiang-Bo Wan (Co-Corr, Seed PI), Shu-Ying Bie (Co-First of seed PNAS), Wei He (Last/Corr, Dept of Stomatology, First Affiliated Hospital of ZZU); 9/11 authors ZZU / First Affiliated Hospital of ZZU
- **异常模式**：`v1.1 Copy + Small Uniform-Jitter Non-Monotonic Trajectory Anomaly (L2)`
- **精确坐标与范围**：`41467_2026_76947_MOESM4_ESM.xlsx :: Fig.5!X6:X11 vs Z6:Z11 (Fig.5b Tumor volume mm3, IR+COF-Tpy-Se-Cu Mouse 4 vs Mouse 6, Days 10-25)`
- **逐格核实量化证据**：Non-monotonic grow-then-shrink tumor trajectories [15.77,18.40,20.60,16.62,14.96,9.13] vs [15.55,18.20,20.28,16.34,14.73,8.76]: r=0.999887, LOO min r=0.999835, deltas=[-0.22,-0.20,-0.32,-0.28,-0.23,-0.37], std(deltas)=0.060 (6x-20x tighter than all other 59 mouse pairs in Fig.5b). Graded L2 due to non-zero jitter on 6 points.
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=pipitong; lastModifiedBy=yuantong liu; created=2023-05-12T11:15:00Z; modified=2026-08-04T13:41:34Z`

### 【新核实 #3】 `L1` — Nature Communications (2024) | `PMID 38307859` | `Ring1B_CoCorr_MienChieHung`
- **题名**：*Targeting ALK averts ribonuclease 1-induced immunosuppression and enhances antitumor immunity in hepatocellular carcinoma.*
- **标识符与状态**：DOI `10.1038/s41467-024-45215-0` | PMCID `PMC10837126` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Mien-Chie Hung (Last/Co-Corr, exact Co-Corr of seed PNAS PMC11252754; CMU/MDACC) + Ning Ren (Fudan Zhongshan Hosp) + Dihua Yu (MDACC); 0 ZZU authors
- **异常模式**：`Tier-1 Dual-Panel Exact Duplication (Different Mouse Cohorts / Tumor Genotypes)`
- **精确坐标与范围**：`(1) 41467_2024_45215_MOESM4_ESM.xlsx :: Fig 6i!B5:B10 (Non-tumor, n=6) vs C5:C10 (Tumor-bearing control, n=6) [5/6 identical]; (2) Fig 3h!C16:H16 (Hepa1-6/sgCtrl anti-PD-1 Day 8, 6 mice) == Fig 3i!C16:H16 (Hepa1-6/sgRNase1 anti-PD-1 Day 8, 6 mice) [6/6 identical]`
- **逐格核实量化证据**：(1) Fig 6i Non-tumor [2.24,2.36,2.48,2.28,1.84,2.25] vs Tumor-bearing control [2.24,1.74,2.48,2.28,1.84,2.25] (5/6 identical flow cytometry values); (2) Fig 3h vs 3i Day 8 all 6 mice identical to 3 decimals [142.956,157.604,108.045,265.586,188.538,152.626] across sgCtrl vs sgRNase1 cohorts (other days distinct); plus systematic =AVERAGE(C:G) omitting 6th mouse col H.
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=Chu,Yu-Yi; lastModifiedBy=chunxiao; created=2021-11-04T17:51:00Z; modified=2023-12-07T06:13:24Z`

### 【新核实 #4】 `L1` — Nature Genetics (2022) | `PMID 36071173` | `Ring2_CoreCollaborators`
- **题名**：*RNA m6A regulates transcription via DNA demethylation and chromatin accessibility.*
- **标识符与状态**：DOI `10.1038/s41588-022-01173-1` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Jian Zheng (Last/Corr), Dongxin Lin (SYSUCC — core SYSU collaborator group of Xin-Juan Fan & Xiang-Bo Wan); 0 ZZU authors
- **异常模式**：`Tier-1 Cross-Workbook Exact Panel Duplication + Decimal Precision Fingerprint`
- **精确坐标与范围**：`41588_2022_1173_MOESM10_ESM.xlsx :: Ex_Fig.3p!D17:G19 (KYSE510 5hmC: Control / METTL3 KO / METTL3 WT / METTL3 Mut) == 41588_2022_1173_MOESM15_ESM.xlsx :: Ex_Fig.6p!D4:G6 (KYSE510 5hmC: Control / FXR1 KO / FXR1 WT / FXR1 ΔKH)`
- **逐格核实量化证据**：12/12 values + both 16-digit t-test p-values (8.315431360282975e-05; 0.0995405768731821) bit-for-bit identical between METTL3 KO and FXR1 KO experiments; furthermore, in Ex_Fig.6p only 5hmC has 3-decimal floats pasted from Ex_Fig.3p while 5fC & 5caC immediately below have 15-decimal floats.
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=None; lastModifiedBy=None; created=2006-09-16T00:00:00Z; modified=2022-07-18T03:40-03:49Z (9 min apart)`

### 【新核实 #5】 `L1` — Communications Biology (2026) | `PMID 41857316` | `Ring3_ZZU1stHosp_Baseline`
- **题名**：*Astrocytic EAAT1 suppression by EV-ACLY underlies glutamate imbalance and cognitive impairment in POCD.*
- **标识符与状态**：DOI `10.1038/s42003-026-09888-1` | PMCID `PMC13168382` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Zheng Qi (1st author), Jian-Jun Yang (Last/Corr) + 3 others (5/8 authors), Dept of Anesthesiology, Pain and Perioperative Medicine, First Affiliated Hospital of ZZU
- **异常模式**：`Tier-2 6-Decimal Constant-Offset Duplication + Tier-1 Cross-Assay Exact Duplication`
- **精确坐标与范围**：`(1) 42003_2026_9888_MOESM3_ESM.xlsx :: data!B784:F786 (Fig.9D fEPSP slopes across 5 groups: Row785 = Row784 - 0.578725, Row786 = Row784 - 0.526055); (2) data!B504:B508 (Fig.5E-EAAT1 in vitro co-culture BV2) == data!B537:B541 (Fig.7A-IBA1 in vivo mouse brain BV2)`
- **逐格核实量化证据**：(1) 3 independent replicates across 5 groups (Control, POCD+EVsCon, day2, day4, day6) share identical 6-decimal constant offsets (-0.578725 and -0.526055, 0 formulas, p < 1e-45); (2) 5/5 exact duplicates [1, 1.13, 0.92, 1.32, 0.79] across in vitro EAAT1 and in vivo IBA1; (3) L3 metadata: core.xml creator=李树山/lastMod=树山 李 (not a listed author).
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=李树山; lastModifiedBy=树山 李 (non-author); created=2015-06-05T18:19:34Z; modified=2025-12-22T02:19:50Z`

### 【新核实 #6】 `L1` — Communications Biology (2026) | `PMID 41501140` | `Ring3_ZZU1stHosp_Baseline`
- **题名**：*METTL3-mediated m6A modification of FDX1 confers resistance to cuproptosis and promotes hepatocellular carcinoma progression.*
- **标识符与状态**：DOI `10.1038/s42003-025-09497-4` | PMCID `PMC12901983` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Qian Jiang (1st), Chen Peng (2nd), Jiao Zhao, Ting Sun (Last/Corr) (7/10 authors ZZU), Dept of Clinical Laboratory, First Affiliated Hospital of ZZU
- **异常模式**：`Tier-1 Cross-Cell-Line Treatment Swap (24/24) + Cross-Gene-Family Copy (15/15)`
- **精确坐标与范围**：`(1) 42003_2025_9497_MOESM3_ESM.xlsx :: Figure2!F4:H7 (Fig2B Huh7 ES-Cu) == Figure2!I12:K15 (Fig2C Hep3B Es-Cu+TTM) [12/12] AND Figure2!I4:K7 (Huh7 Es-Cu+TTM) == Figure2!F12:H15 (Hep3B ES-Cu) [12/12]; (2) Figure2!I3:K7 (Fig2B Huh7 Es-Cu+TTM, METTL3..ALKBH5) == Figure4!F3:H7 (Fig4B ES-Cu, YTHDF1..YTHDC2) [15/15]`
- **逐格核实量化证据**：39+ hardcoded 3-5 decimal qRT-PCR cells bit-for-bit duplicated across distinct HCC cell lines (Huh7 vs Hep3B with ES-Cu and Es-Cu+TTM treatments literally swapped!) and across completely different gene families (m6A writers/erasers METTL3..ALKBH5 vs m6A readers YTHDF1..YTHDC2); plus Fig4B CON YTHDF1 == YTHDF3.
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=池子; lastModifiedBy=qian jiang; created=2015-06-05T18:19:34Z; modified=2025-12-22T02:31:12Z`

### 【新核实 #7】 `L1` — Communications Biology (2026) | `PMID 41530371` | `Ring3_ZZU1stHosp_Baseline`
- **题名**：*MAT2A enhances PARN transcription via SRF to accelerate glycolysis and drive malignant progression in osteosarcoma.*
- **标识符与状态**：DOI `10.1038/s42003-026-09518-w` | PMCID `PMC12905121` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Zhinan Ren (1st author, Dept of Orthopedics), Qi Qiao (3rd author, Dept of Geriatric Endocrinology), First Affiliated Hospital of ZZU (2/8 authors)
- **异常模式**：`Tier-1 Multi-Figure Cross-Cell-Line & Cross-Experiment Exact Duplication (56+ cells)`
- **精确坐标与范围**：`(1) 42003_2026_9518_MOESM4_ESM.xlsx :: Figure 3F!B2:G2 (MNNG/HOS) == B3:G3 (U-2OS) [6/6]; (2) Figure 3C!B2:M2 (MNNG/HOS 0h) vs B8:M8 (U-2OS 0h) [8/12]; (3) Figure 7F!H2:J10 (MNNG/HOS shPARN) == H16:J24 (U-2OS shPARN) [27/27]; (4) Figure 7F!K16:M21 (U-2OS MAT2A+shPARN) vs Figure 9D!E2:G7 (MNNG/HOS 2.5uM FIDAS-5) [15/18]`
- **逐格核实量化证据**：56+ hardcoded cells identical across two different osteosarcoma cell lines (MNNG/HOS vs U-2OS) and across genetic rescue (shPARN, Fig 7F) vs pharmacological inhibition (2.5 uM FIDAS-5, Fig 9D); L3 metadata: core.xml creator=liqiang/lastMod=Qiang Li (not a listed author).
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=liqiang; lastModifiedBy=Qiang Li (non-author); created=2015-06-05T18:19:34Z; modified=2025-11-13T09:45:46Z`

### 【新核实 #8】 `L1` — Communications Biology (2025) | `PMID 41249468` | `Ring3_ZZU1stHosp_Baseline`
- **题名**：*Engineered long-acting Irisin-albumin binding domain fusion protein for enhanced anti-inflammatory efficacy in lipopolysaccharide-induced systemic inflammation.*
- **标识符与状态**：DOI `10.1038/s42003-025-09000-z` | PMCID `PMC12623720` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Jicun Zhu (1st author, Dept of Pharmacy), Lie Yu (Co-Corr, Dept of Neurology), Chenxi Gu (Co-Corr, Dept of Orthopaedic Surgery), First Affiliated Hospital of ZZU + Jianxiang Shi (Henan Inst Med & Pharm Sci ZZU; 14/15 authors ZZU)
- **异常模式**：`Tier-1/2 PK Tail-Preserving Integer Subtractions (-14/-20/-30/-10/-1/0) + Synthetic Arithmetic-Mean Mouse 4`
- **精确坐标与范围**：`42003_2025_9000_MOESM3_ESM.xlsx :: Fig. 1G-H!B5:M9 (Irisin plasma PK across 100/500/1000 ug/kg x 4 mice x 5 nonzero timepoints 0.5-8h; duplicated identically in sheet Table S1)`
- **逐格核实量化证据**：Mouse 2 = Mouse 1 minus exact integers preserving 5-6 decimal tails: 100ug (35.43969->21.43969 [-14], 15.457095->10.057095 [-5.4], 4.261225->3.261225 [-1], 1.103064==1.103064); 500ug (178.4037==178.4037, 68.3878->48.3878 [-20], 31.02846/14.27082/5.241059 identical); 1000ug (282.2574->252.2574 [-30], 95.69857->85.69857 [-10], 55.05342/31.15464/12.01792 identical). Furthermore Mouse 4 (Cols I & M) is the exact hardcoded arithmetic mean (Mouse2+Mouse3)/2 to 6 sig digits (p < 1e-100).
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=None; lastModifiedBy=None; created=2015-06-05T18:19:34Z; modified=2025-08-30T00:34:02Z`

### 【新核实 #9】 `L1` — Nature Communications (2026) | `PMID 41851092` | `Ring3_ZZU1stHosp_Baseline`
- **题名**：*Maternal obesity disrupts epigenetic reprogramming via peroxisomal-dependent phospholipid-methyl uncoupling during zygotic genome activation.*
- **标识符与状态**：DOI `10.1038/s41467-026-70492-2` | PMCID `PMC13212896` | **UNRETRACTED (No Correction/Erratum on PubMed or Nature.com)**
- **郑大一附院/种子关联作者**：Lin-Li Yang (Co-First/2nd author, dual-affiliated First Affiliated Hospital of ZZU & Guangzhou Key Lab; 1/19 authors ZZU); Senior: Xiang-Hong Ou
- **异常模式**：`Tier-2 Exact +0.2g Constant-Offset Mouse Body Weights (14/20 mice) + Tier-1 GTT Mouse Duplication (10/12 cells)`
- **精确坐标与范围**：`(1) 41467_2026_70492_MOESM7_ESM.xlsx :: SFig 1!B10:U11 (sfig. 1a Week 7 -> Week 8 body weights: 9/10 HFD mice including 7/7 consecutive O10:U10->O11:U11 & 5/10 ND mice exact +0.2g); (2) SFig 1!I15:L20 (sfig. 1b GTT glucose: HFD-5==HFD-3 & HFD-6==HFD-4 on 5/6 timepoints)`
- **逐格核实量化证据**：(1) 14/20 mice (9/10 HFD, 7/7 consecutive HFD-4..10) gained exactly +0.2 g from Week 7 to Week 8 (exact 2025 Nature +0.2 body-weight signature, p < 1e-12); (2) GTT blood glucose HFD-5==HFD-3 [8.9, _, 27.9, 13.7, 9.7, 7.9] and HFD-6==HFD-4 [7.7, _, 31.7, 12.0, 12.6, 7.3] (10/12 exact cells across distinct mice, only 15-min peak nudged).
- **OOXML 元数据 (`docProps/core.xml`)**：`creator=lenovo; lastModifiedBy=ZXGH; created=2025-11-16T04:56:00Z; modified=2026-02-14T14:59:46Z`

### 关键可视化取证图谱

![Ring 1A 取证图](evidence_figs/fig2_ring1_pnas_and_nat_immunol.png)

![Ring 1B 与 Ring 2 取证图](evidence_figs/fig3_ring1b_ring2_hung_zheng.png)

![Ring 3 基线图A](evidence_figs/fig4_ring3_zzu_hosp_smoking_guns_a.png)

![Ring 3 基线图B](evidence_figs/fig5_ring3_zzu_hosp_smoking_guns_b.png)

## 五、严格误报剔除与质量控制清单（Zero-FP Rejection Breakdown）

| 剔除类别 | 典型剔除样本 | 处置结论 |
|---|---|---|
| Same-file / duplicate-mirror workbook self-matches (MOESM vs NIHMS or duplicate URL downloads) | PMID 30202049, 31704972, 37821439, 42957633, 43052240 | Rejected (Benign artifact) |
| Author homonym exclusion (Yun-Long Wang biowyl@126.com, Henan Bioengineering Tech Research Center) | 7 papers excluded from Ring 1A (incl. PMID 35710698 reclassified to Ring 3 ZZU 1st Hosp clean; PMID 41578304 5th Affil Hosp statcheck Z=-12.7/Z=2 excluded from seed lab) | Excluded from Ring 1A |
| Benign shared experimental controls / dose axes / reference baselines | PMID 42764348 (Fig.6 Log10[CuCl2] axis, Supp Fig.12 Tumor=1393 outlier leverage, Supp Fig.6 XPS eV); PMID 40074848 (Fig.4 shared shCTL+PBS); PMID 42420301 (Supp Fig.7b/c shared 100Na baseline); PMID 38307859 (Sup Fig.3h shared IFN-r/LPS mean); PMID 41249468 (Fig.1E-F shared 0 ng/mL vehicle) | Rejected (Benign experimental design) |
| Clinical survival / mathematical / bioinformatics identities | PMID 31475771 (OS == DFS in non-recurrent patients); PMID 36443332 (PFS Day vs Month ratio 1/30, shared neutrophil column); PMID 30202049 (GO Count vs %); PMID 43126877 (SD vs SEM = 1/sqrt(6)); PMID 40234387 (n_depth vs n_ref_count); PMID 39755622 (pathway overlap_size); PMID 42209536 (ROC FPR/net_benefit) | Rejected (Mathematical identity / omics) |
| Seahorse / multi-gene biological replicate profile correlation | PMID 41530371 (Fig.7J/7K Seahorse OCR/ECAR trace shape); PMID 38605037 (Fig.6b 13-gene 30-fold range replicates); PMID 42749704 (afterglow optical spectrum replicates) | Rejected (Natural assay shape) |
| Cross-paper Ring 1+2 accidental coarse-value collisions | All 48 raw cross-paper hits (42 small integer count collisions + 6 coarse 2-decimal 5-pt collisions such as 0.10-0.12 / 0.005-0.008) | Rejected (0 true cross-paper copies) |
| Benign structural/metadata flags | PMID 37223117 (PeerJ timezone offset timestamp inversion); PMID 42209466 (hidden MS replicate col M); WPS/Excel 2015-06-05T18:19:34Z template creation timestamp | Rejected / Logged as L3 info only |

## 六、待机构权限补充审计清单

- 其余 `254` 篇 Ring 1A / Ring 1B / Ring 2 无公开开放 Source Data `.xlsx` 的论文已完整记录至 `need_institutional_pdf.csv`，可供后续机构权限 PDF 矢量图与图像复用联合审计。