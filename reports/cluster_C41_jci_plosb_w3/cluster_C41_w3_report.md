# 集群 C41（4个非Nature旗舰种子实验室 Ring-1 深审）+ *JCI* / *PLOS Biology* Wave-3 广域盲扫法医审计报告

- **生成时间**：2026-12-16T08:43:37
- **计算与审计节点**：R2 (`/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3/`)
- **严格口径与零误报 (0% FP) 门控**：Part 1 严格剔除 Wave-2 已检出的 5 篇种子论文；Part 2 严格剔除历史上全站已审计的 `18,822` 篇 PMCID、Part 1 论文及 Retraction Watch 已标记论文。全部命中项均经**逐格数值核验 + 原始 OOXML (`<v>`/`<f>`) 公式排查 + PMC/PubMed 全文图注核验 + 通讯/合作作者角色核验**；无任何连坐推定，明确汇报各实验室与期刊的精确 CLEAN 洁净分母。

## 一、 核心审计总览（Executive Summary）

| 审计模块 | 发现/候选论文 | 审计 Excel 论文数 | 审计工作簿数 | **新增铁证 L1** | **核验 L2** | **明确 CLEAN** | **L1 检出率** | **洁净率 (CLEAN)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Part 1：Cluster C41（4个种子实验室 Ring-1，剔除5篇种子）** | 169 | 44 | 323 | **9**（独立/共同通讯 4 + 合作中间作者 5） | 0 | 35 | **20.45%** | 79.55% |
| **Part 2A：Wave-3 *JCI*（2020–2026 未标记中国队列）** | 450 | 59 | 125 | **6** | 2 | 51 | **10.17%** | 86.44% |
| **Part 2B：Wave-3 *PLOS Biology*（2020–2026 未标记中国队列）** | 322 | 59 | 263 | **8** | 2 | 49 | **13.56%** | 83.05% |
| **Part 2 合计（Wave-3 *JCI* + *PLOS Biology*）** | 772 | 118 | 388 | **14** | 4 | 100 | **11.86%** | 84.75% |
| **本次任务总计（Part 1 + Part 2）** | 941 | **162** | **711** | **23** | **4** | **135** | **14.20%** | **83.33%** |

> **关键战略结论**：
> 1. **Cluster C41 四大种子实验室全部检出全新 Ring-1 L1 论文（总计 9/44 = 20.45%）**，但作者角色分化极为鲜明：**张杰团队 (`81925010`, 厦大医学院) 3/9 (`33.33%`) 新增 L1 全部为张杰末位/共同通讯论文**（包括明确标注杰青项目 `81925010` 的 *Nature Aging* 2026、*Nature Neuroscience* 2026 及 *Nature Metabolism* 2022，连同 Wave-2 两篇 *PLOS Biol* 种子，该实验室已累计 **5 篇通讯 L1**！）；**周大旺团队 (`81925016`, 厦大生科院) 检出 2 篇新增 L1**（其中 *Nature Cell Biology* 2018 共同通讯论文呈现与周大旺 2023 *JCI* 种子完全同源的“改整数位保小数尾数”作案指纹！另其 2025 *JCI* `PMID 41090361` 已带有 `ExpressionOfConcernIn` + `ErratumIn`）；而**邹强 (`82225020`) 新增的 3 篇 L1 与王佳伟 (`32025020`) 新增的 1 篇 L1 均发生在对外合作中间作者论文中**（邹强独立通讯的 *Nat Cell Biol* 2025 / *JCI* 2026 及王佳伟全部独立通讯 Excel 论文均为 **100% CLEAN**！），充分体现了“零连坐、精准归因”的法医价值。
> 2. ***JCI* 与 *PLOS Biology* Wave-3 广域盲扫持续保持两位数超高 L1 检出率**：在严格排除历史上全部 `18,822` 篇已审计论文后，118 篇全新中国论文（388 个工作簿）再次爆出 **14 篇铁证 L1（11.86%）**（*JCI* `6/59 = 10.17%`，*PLOS Biology* `8/59 = 13.56%`）以及 **4 篇 L2**，涵盖 **3,533 点三段式 R²=1.0000000 伪造 SPR 仪器传感曲线**、**200/200 格跨实验排列线性缩放**、**n=99→150 断层式 47/51 键盘顺子凑样本量**、**16/16 梯度 `WT3=(WT1+WT2)/2` 均值合成第三复孔**、**单篇三重核级造假（+1.00 体重偏移 + 541/675 跨实验 PLA 克隆 + 鼠源 4T1 与人源 MDA-MB-468 跨物种 qPCR 克隆）** 等罕见高危手法！
> 3. **Part 1 `statcheck` 与 Retraction Watch 核查**：86 篇 OA PMC XML 共解析出 14 项标准 APA NHST 统计值（均位于张杰实验室论文中），**0 项计算不一致、0 项决策错误（100% CLEAN）**；169 篇 C41 论文在 Retraction Watch 库中 **0 撤稿**，但在 PubMed 中检出 **12 条严格勘误/关切记录（覆盖 9 篇论文，含 1 篇 Expression of Concern；另含 3 条学术评论 CommentIn，合共 15 条 PubMed CommentsCorrections）**；73 篇付费墙/非 OA 论文已登记至 `need_institutional_pdf.csv`。

## 二、 Part 1：Cluster C41 分实验室审计矩阵（严格排除 5 篇 Wave-2 种子）

| 实验室 / 杰青编号 | 发现论文 (通讯) | OA XML `statcheck` | Excel 审计论文 (工作簿) | **新增 L1（通讯 / 合作）** | L2 | **明确 CLEAN** | **L1 率** | PubMed 勘误/关切 (RW) | 付费墙登记 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **张杰 (Jie Zhang)** (`81925010`, 厦门大学医学院神经科学研究所) | 42 (30) | 19 (0误) | 9 (55) | **3** (3 / 0) | 0 | 6 (66.7%) | **33.33%** | 3条/3篇 (EoC:0, RW:0) | 20 |
| **邹强 (Qiang Zou)** (`82225020`, 上海交大医学院上海市免疫学研究所) | 37 (15) | 23 (0误) | 7 (143) | **3** (0 / 3) | 0 | 4 (57.1%) | **42.86%** | 2条/2篇 (EoC:0, RW:0) | 11 |
| **周大旺 (Dawang Zhou)** (`81925016`, 厦门大学生命科学学院) | 36 (12) | 19 (0误) | 9 (30) | **2** (1 / 1) | 0 | 7 (77.8%) | **22.22%** | 7条/4篇 (EoC:1, RW:0) | 15 |
| **王佳伟 (Jia-Wei Wang)** (`32025020`, 中科院分子植物科学卓越创新中心) | 54 (39) | 25 (0误) | 19 (95) | **1** (0 / 1) | 0 | 18 (94.7%) | **5.26%** | 0条/0篇 (EoC:0, RW:0) | 27 |

### Part 1 新增 9 篇铁证 L1 逐篇法医取证

#### 1.1 `PMID_41419666` — *Nature Aging* (2026) | **L1** | 张杰 (Jie Zhang, 81925010, 厦门大学)
- **篇名**：CDK3 induces neuronal death and brain atrophy in Alzheimer's disease.
- **标识与状态**：PMID `41419666` | DOI `10.1038/s43587-025-01026-6` | UNFLAGGED (RW=0, Errata=0)
- **作者角色与单位**：`Senior_Last_Author (24/24; cites 81925010)` | 末位/通讯：Jie Zhang (Last), Karl Herrup, Qingsong Liu | 厦门大学医学院神经科学研究所
- **精确坐标与原始 OOXML**：`43587_2025_1026_MOESM9_ESM.xlsx` :: `ExData Fig. 3` | `ExData Fig.3k (G53:J58) vs ExData Fig.3m (L53:O58)` | **数据格公式数 = `0`**
- **造假类型**：`Integer-Prefix Decimal-Tail-Preserving Fabrication + Verbatim Copy`
- **逐格取证结论**：23/23个5~6位小数比率中，7/23完全逐位一致，其余16/23全部为精确整数偏移且5~6位小数尾数零误差保留（如38.92857->58.92857 [+20]、37.14286->97.14286 [+60]、52.30769->92.30769 [+40]、23.49206->63.49206 [+40]、5.28571->14.28571 [+9]，err=0.00，0公式，p<1e-80）。

#### 1.2 `PMID_42192197` — *Nature Neuroscience* (2026) | **L1** | 张杰 (Jie Zhang, 81925010, 厦门大学)
- **篇名**：Microglial mitochondria transfer to astrocytes via GPNMB-enriched extracellular vesicles alleviates cognitive deficits in tauopathy mice.
- **标识与状态**：PMID `42192197` | DOI `10.1038/s41593-026-02317-w` | UNFLAGGED (RW=0, Errata=0)
- **作者角色与单位**：`Co_Senior_Author (9/10; with Lige Leng)` | 末位/通讯：Lige Leng (Last), Jie Zhang (9/10), Huifang Li | 厦门大学医学院神经科学研究所
- **精确坐标与原始 OOXML**：`41593_2026_2317_MOESM14_ESM.xlsx & MOESM15_ESM.xlsx` :: `Sheet1 (Fig.5p) vs Sheet1 (Fig.6)` | `MOESM14 B77:P78 == MOESM15 B30:P31 (29/29); MOESM15 B29:J29 vs B34:J34 (9/9)` | **数据格公式数 = `0`**
- **造假类型**：`Cross-File Verbatim Cloning + Cross-Metric +0/+10 Offset`
- **逐格取证结论**：双重铁证：(1) MOESM14 Fig.5p GPNMB+(15/15)与GPNMB-(14/14)的29/29个6位小数胞体直径与MOESM15 PS19+EVs-PS19及PS19+EVs-PS19-CcKO在原始XML中16位浮点完全一致；(2) MOESM15内部PS19组的胞体直径(R29: 12.6, 15.4, 16.2, 13.3, 9.4, 8.7, 14.5, 10.6, 10)与分支长度(R34: 22.6, 15.4, 16.2, 13.3, 19.4, 18.7, 14.5, 20.6, 20)全部9/9仅相差精确0或+10.0（0公式）。

#### 1.3 `PMID_36203054` — *Nature Metabolism* (2022) | **L1** | 张杰 (Jie Zhang, 81925010, 厦门大学)
- **篇名**：Microglial hexokinase 2 deficiency increases ATP generation through lipid metabolism leading to beta-amyloid clearance.
- **标识与状态**：PMID `36203054` | DOI `10.1038/s42255-022-00643-4` | ErratumIn (PMID 36241712, 2022 Author Correction; RW=0)
- **作者角色与单位**：`Senior_Last_Author (23/23)` | 末位/通讯：Jie Zhang (Last), Hei-Man Chow, Huaxi Xu | 厦门大学医学院神经科学研究所
- **精确坐标与原始 OOXML**：`42255_2022_643_MOESM15_ESM.xlsx` :: `5n & 5o` | `5n J5:M11 == 5o F5:I11 (28/28); PPARβ/PPARγ/FAS rows 8-9, 11` | **数据格公式数 = `0`**
- **造假类型**：`Cross-Drug Verbatim Cloning + Keyboard Sequential Fabrication`
- **逐格取证结论**：双重铁证：(1) 两种截然不同药物处理组 5n Control+Lonidamine (J5:M11) 与 5o Control+3_BP (F5:I11) 在7个基因×4复孔共28/28个6位小数qPCR值逐位完全一致（另含HSL/ATGL/PPARα面板内跨组完全重复）；(2) PPARβ、PPARγ、FAS行充斥大量明显手敲键盘顺子小数（1.23456, 0.8456, 0.934519, 0.53453, 1.1234, 0.7234, 0.6234, 1.823423, 2.52342, 2.23424, 1.45646, 0.9234等，0公式）。

#### 1.4 `PMID_41073667` — *Nature Microbiology* (2025) | **L1** | 邹强 (Qiang Zou, 82225020, 上海交大医学院)
- **篇名**：Mycobacterium tuberculosis-derived linoleic acid increases regulatory T cell function to promote bacterial survival within macrophages.
- **标识与状态**：PMID `41073667` | DOI `10.1038/s41564-025-02140-2` | ErratumIn (PMID 41326739, 2026 Author Correction; RW=0)
- **作者角色与单位**：`Collaborative_Middle_Author (19/23; Senior: Baoxue Ge)` | 末位/通讯：Baoxue Ge (Last), Hua Yang, Zhe Ji [Qiang Zou 19/23] | 同济大学附属上海市肺科医院 / 上海交大医学院合作
- **精确坐标与原始 OOXML**：`41564_2025_2140_MOESM4_ESM.xlsx & MOESM10_ESM.xlsx` :: `Source Data for Fig.1j & Source Data for ED_Fig.1k` | `Fig.1j C2, E4:G4; ED_Fig.1k H2:I3` | **数据格公式数 = `0`**
- **造假类型**：`Blatant Keyboard Sequential Fabrication`
- **逐格取证结论**：双表手敲键盘顺子铁证（0公式）：(1) MOESM4 Fig.1j中C2=1.23456，且ΔRv1272c+Rv1272c回补组lecithin三复孔E4=123.45、F4=156.78、G4=189.12（连续顺子12345/15678/18912）；(2) MOESM10 ED_Fig.1k同一回补组H2=4.8765329、I2=3.34567891、H3=7.12345678、I3=6.43210987（4个7~8位纯升降键盘顺子）。注：邹强为第19位合作作者，末位通讯为戈宝学团队。

#### 1.5 `PMC9605972` — *Nature Communications* (2022) | **L1** | 邹强 (Qiang Zou, 82225020, 上海交大医学院)
- **篇名**：Optogenetic-controlled immunotherapeutic designer cells for post-surgical cancer immunotherapy.
- **标识与状态**：PMID `36289204` | PMCID `PMC9605972` | DOI `10.1038/s41467-022-33891-9` | ErratumIn (PMID 38693112, 2024 Author Correction; RW=0)
- **作者角色与单位**：`Collaborative_Middle_Author (10/12; Corresp: Haifeng Ye*, Fengfeng Cai*)` | 末位/通讯：Haifeng Ye* (Last), Fengfeng Cai* [Qiang Zou 10/12] | 华东师范大学 / 上海交大医学院合作
- **精确坐标与原始 OOXML**：`Statistical _sourceData_Fig S2.xlsx` :: `Sheet1 (Fig S2b, S2c, S2d)` | `Fig S2d B49:B62 == D49:D62 (13/14); S2b/S2d E:G int-prefix + keyboard runs` | **数据格公式数 = `0`**
- **造假类型**：`Replicate Column Cloning + Integer-Prefix & Keyboard Fabrication`
- **逐格取证结论**：多面板系统性编造（0公式）：(1) Fig S2d Dark组复孔1(B49:B62)与复孔3(D49:D62)在13/14行5位小数完全一致；(2) Fig S2b/S2d FRL组大量出现保留4~5位小数尾数仅改整数位的复孔（109.0339/106.0339/119.0345、295.0439/296.0439/289.0435、49.27673/48.27673/45.27673、19.80509/20.80509、6.12057/5.12057）及密集手敲顺子（1.41231, 3.1162/3.2143/3.0123, 51.2456/54.2435/52.2345）。注：邹强为第10位合作作者，通讯作者为叶海峰、蔡丰丰。

#### 1.6 `PMC10761945` — *Nature Communications* (2024) | **L1** | 邹强 (Qiang Zou, 82225020, 上海交大医学院)
- **篇名**：FOXP3+ regulatory T cell perturbation mediated by the IFNγ-STAT1-IFITM3 feedback loop is essential for anti-tumor immunity.
- **标识与状态**：PMID `38167862` | PMCID `PMC10761945` | DOI `10.1038/s41467-023-44391-9` | UNFLAGGED (RW=0, Errata=0)
- **作者角色与单位**：`Collaborative_Middle_Author (13/21; Corresp: Bin Li*, Hecheng Li*, Fan Pan*)` | 末位/通讯：Bin Li* (Last), Hecheng Li*, Fan Pan* [Qiang Zou 13/21] | 上海交通大学医学院上海市免疫学研究所
- **精确坐标与原始 OOXML**：`41467_2023_44391_MOESM4_ESM.xlsx` :: `Supplementary Figure2, Figure3 & Figure7` | `SFig3a R08 == SFig3b R14 (10/10); SFig2d cKO3/cKO4 swapped into SFig7b WT3/WT1` | **数据格公式数 = `0`**
- **造假类型**：`Cross-Organ/Lineage Cloning + Cross-Genotype Replicate Swap`
- **逐格取证结论**：双重铁证（0公式）：(1) SFig3a外周淋巴结CD4+ T细胞(PLN-CD44loCD62Lhi, R08)与SFig3b脾脏CD8+ T细胞(SP-CD44loCD62Lhi, R14)在全部10/10只小鼠(WT1..5+cKO1..5)上完全一致，且CD44hiCD62Lhi亦有7/10只完全一致；(2) SFig7b WT1..4胸腺细胞数在DN/SP CD4/SP CD8(12/12个6位小数)照搬SFig2d WT1..4（尽管SFig7a百分比完全不同），且DP行将SFig2d的cKO4(6.854545)与cKO3(6.116667)交叉填入WT1与WT3！注：邹强为第13位合作作者，通讯为李斌等。

#### 1.7 `PMID_29358703` — *Nature Cell Biology* (2018) | **L1** | 周大旺 (Dawang Zhou, 81925016, 厦门大学)
- **篇名**：RIP3 targets pyruvate dehydrogenase complex to increase aerobic respiration in TNF-induced necroptosis.
- **标识与状态**：PMID `29358703` | DOI `10.1038/s41556-017-0022-y` | ErratumIn (PMID 38877086, 2024 Author Correction; RW=0)
- **作者角色与单位**：`Co_Senior_Author (11/12; with Jiahuai Han)` | 末位/通讯：Jiahuai Han (Last), Dawang Zhou (11/12), Shimin Zhao | 厦门大学生命科学学院细胞应激生物学国家重点实验室
- **精确坐标与原始 OOXML**：`41556_2017_22_MOESM3_ESM.xlsx` :: `Fig.2 & Fig.6` | `Fig.2 V40:V58 +2.00 == Y40:Y58 (19/19); S41:S48 vs AB41:AB48 (8/8 int-prefix); Fig.6 D18:D31 vs N18:N31 (13/14 exact + 1 +5.0)` | **数据格公式数 = `0`**
- **造假类型**：`Constant +2.00 Offset + Integer-Prefix Tail Edits + Cross-Genotype Cloning`
- **逐格取证结论**：三重铁证且与周大旺2023 JCI种子(PMC10575737)手法同源（0公式）：(1) Fig.2 Col Y(Q组rep3)在全部19/19个连续时间点上精确等于Col V(Z组rep3)+2.00(p<1e-36)；(2) Fig.2 Col S(caspase 8 KO+T)与Col AB(caspase ko tz)在8/8个时间点保留2位小数尾数仅作整数加减(-3,-7,-3,-1,-4,+1,-3,+1)；(3) Fig.6f Col D(KO+vector DMSO)与Col N(KO+T135A DMSO)在14个6位小数时间点中13/14逐位一致、R23精确+5.0000(95.0462->100.0462)。

#### 1.8 `PMC9584821` — *Nature Metabolism* (2022) | **L1** | 周大旺 (Dawang Zhou, 81925016, 厦门大学)
- **篇名**：HK1 from hepatic stellate cell-derived extracellular vesicles promotes progression of hepatocellular carcinoma.
- **标识与状态**：PMID `36192599` | PMCID `PMC9584821` | DOI `10.1038/s42255-022-00642-5` | UNFLAGGED (RW=0, Errata=0)
- **作者角色与单位**：`Collaborative_Middle_Author (14/16; Corresp: Qiao Wu*, Hang-zi Chen*)` | 末位/通讯：Qiao Wu* (Last), Hang-zi Chen* [Dawang Zhou 14/16] | 厦门大学生命科学学院
- **精确坐标与原始 OOXML**：`42255_2022_642_MOESM10_ESM.xlsx` :: `3h` | `Huh7 (C5:G7) == HepG2 (C16:G18) (15/15 exact 16-digit floats)` | **数据格公式数 = `0`**
- **造假类型**：`Cross-Cell-Line Verbatim Matrix Cloning`
- **逐格取证结论**：Fig.3h中两种不同肝癌细胞系 Huh7 (C5:G7) 与 HepG2 (C16:G18) 的全部5个实验组×3复孔共15/15个16位浮点细胞活力值在原始OOXML中逐位完全一致（如0.94406567413385278、1.4576318352581048等，数据单元格0公式，仅汇总行含COUNT/AVERAGE）。注：周大旺为第14位合作作者，通讯作者为同院吴乔、陈航姿。

#### 1.9 `PMC12827465` — *Nature Communications* (2025) | **L1** | 王佳伟 (Jia-Wei Wang, 32025020, 中科院分子植物卓越中心)
- **篇名**：Blue-light-enhanced interaction between ZmCRY1s and GL2 modulates epidermal wax composition in Zea mays.
- **标识与状态**：PMID `41402351` | PMCID `PMC12827465` | DOI `10.1038/s41467-025-67587-7` | UNFLAGGED (RW=0, Errata=0)
- **作者角色与单位**：`Collaborative_Middle_Author (13/15; Corresp: Hongtao Liu*)` | 末位/通讯：Hongtao Liu* (Last) [Jia-Wei Wang 13/15] | 中科院分子植物科学卓越创新中心 / 深圳大学
- **精确坐标与原始 OOXML**：`41467_2025_67587_MOESM11_ESM.xlsx` :: `Figure 3` | `Fig.3a Dark to Blue (G3:I21) vs Dark to NUV (P3:R21) (19x3 = 57/57 exact constant ratios)` | **数据格公式数 = `0`**
- **造假类型**：`Cross-Treatment Constant-Ratio GC-MS Lipidome Scaling`
- **逐格取证结论**：Fig.3a中两种不同光处理 Dark to Blue (G:I) 与 Dark to NUV (P:R) 在横跨4个数量级(0.0004~5.07)的全部19/19种独立表皮蜡质化学成分(脂肪酸C16-C32、伯醇、醛、烷烃及Total)上，3个生物学重复分别服从7位有效数字精确常数比例：P/G=0.8802045、Q/H=0.9474182、R/I=0.9094338（0公式，物理上不可能源自独立GC-MS样本）。注：王佳伟为第13位合作作者，末位通讯为刘宏涛；王佳伟所有独立通讯Excel论文均100%洁净。

### Part 1 重要 PubMed 勘误与关注声明 (Expression of Concern) 记录
- **周大旺团队 (`C41_L3_DawangZhou_XMU`)**：`PMID 41090361` (*J Clin Invest* 2025) 同时存在 **`ExpressionOfConcernIn`（编辑部关切声明）** 与 `ErratumIn`；此外 `PMID 28504697` (*Nat Immunol* 2017) 累计 3 次勘误，`PMID 28486106` (*Cancer Cell* 2017) 有 2026 年勘误，`PMID 29358703` (*Nat Cell Biol* 2018，本次新增 L1) 有 2024 年勘误。
- **张杰团队 (`C41_L1_JieZhang_XMU`)**：3 篇存在勘误/评论记录（含本次新增 L1 `PMID 36203054` *Nat Metab* 2022 的 2022 Author Correction `PMID 36241712`，以及 *Biol Psychiatry* 2020 `PMID 31955914`、*Autophagy* 2026 `PMID 41518198`）。
- **邹强团队 (`C41_L2_QiangZou_SJTU`)**：2 篇合作论文存在勘误（均为本次新增合作 L1：`PMID 36289204` *Nat Commun* 2022 的 2024 勘误、`PMID 41073667` *Nat Microbiol* 2025 的 2026 勘误）。
- **王佳伟团队 (`C41_L4_JiaWeiWang_CEMPS`)**：0 条勘误/撤稿记录，且其 19 篇审计 Excel 论文中 **18 篇（含全部独立通讯论文）100% CLEAN**。

## 三、 Part 2A：Wave-3 *JCI*（59 篇全新未标记中国论文，125 个工作簿）
- **统计口径**：发现 450 篇严格互斥的 2020–2026 中国 *JCI* OA 候选论文，成功采集并审计 **59 篇含有效 Excel 源数据的论文（125 个工作簿）** -> 核验确认 **6 篇铁证 L1（10.17%）** + **2 篇 L2（3.39%）** + **51 篇明确 CLEAN（86.44%）**。

#### 2A.1 `PMC13367968` — *J Clin Invest* (2026) | **L1** | 大连医科大学 / 美国西北大学
- **篇名**：SIRT2-mediated deacetylation activates USP22 catalytic function for PD-L1 protein stabilization and tumor immune escape.
- **标识与通讯**：PMID `42228402` | DOI `10.1172/JCI198270` | 通讯/末位：Deyu Fang, Zhaolin Sun, Peng Chu | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-198270-s184.xlsx` :: `Figure 8` | `Fig 8I R26:35 C2:21 (133/152 keyboard runs); Fig 8A G vs J, H vs M, I vs Q, L vs P (int-prefix)` | **公式数 = `0`**
- **异常类型**：`Mass Keyboard Sequential Fabrication + Integer-Prefix Tail Edits`
- **逐格取证结论**：双重铁证（0公式）：(1) Fig 8I小鼠肿瘤体积表中133/152(87.5%)浮点数携带4位连续键盘顺子尾数(.1234/.2345/.3456/.4567/.5678/.6789/.8901/.9012，如72.4567, 68.9012, 58.2345, 70.1234)；(2) Fig 8A四对跨组列(Ctrl G vs AGK2 J、AGK2 H vs PD-1 M、AGK2 I vs PD-1 Q、PD-1 L vs P)跨时间点精确保留5位小数尾数仅改整数位(如+26/+48/+60/+85/+85/+89, 0/+3/+10/-10/-20/-30)。

#### 2A.2 `PMC13626824` — *J Clin Invest* (2026) | **L1** | 哈尔滨医科大学
- **篇名**：Inhibiting menin attenuates high-fat diet-induced weight gain by limiting intestinal lipid absorption in mice.
- **标识与通讯**：PMID `42579365` | DOI `10.1172/JCI202709` | 通讯/末位：Jian Ma, Feng Geng | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-202709-s052.xlsx` :: `Fig4 K & Sfig2D-E` | `Fig4 K F/G vs H/I (R3:R20); Sfig2D-E D=0.98*E, G=0.97*E, L=0.98*K (R4:R8)` | **公式数 = `0`**
- **异常类型**：`Cross-Genotype Cloning/+10 Offset + Constant-Multiplier Synthetic Mice`
- **逐格取证结论**：双重铁证：(1) Fig4 K (0公式)中Eto+Men1 KO+Palmitate(F/G)与Eto+Vector+Palmitate(H/I)的Seahorse OCR均值有9/9点14位浮点完全一致(R12:R20)、4/4点精确+10.00000000(R8:R11)，SD列12/18点完全一致且R12:R14精确+2/+1/+1；(2) Sfig2D-E原始血糖行(0公式)中3只小鼠由同组另一小鼠乘以精确常数合成：Men1f/f D=0.98×E、G=0.97×E，Men1ΔIEC L=0.98×K（全部5/5时间点零误差）。

#### 2A.3 `PMC13178652` — *J Clin Invest* (2026) | **L1** | 中山大学孙逸仙纪念医院 / 中山医学院
- **篇名**：Targeting RANKL-independent osteoclastogenesis overcomes denosumab resistance in models of ER+ breast cancer bone metastasis.
- **标识与通讯**：PMID `42138086` | DOI `10.1172/JCI199285` | 通讯/末位：Chang Gong, Jun Li, Qiang Liu | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-199285-s312.xlsx` :: `Fig. S7A` | `Z2:AK11 (Patients 25..36) == AR2:BC11 (Patients 43..54) (119/120 exact)` | **公式数 = `0`**
- **异常类型**：`Clinical Patient Cohort Block Cloning`
- **逐格取证结论**：Fig. S7A乳腺癌患者表达矩阵（0公式）中，连续12例无转移患者 BC w/o metastasis-25~36 (Z2:AK11) 与另12例患者 BC w/o metastasis-43~54 (AR2:BC11) 在全部10个基因共120个单元格中有119/120逐位完全一致（仅AB9=0.2 vs AT9=0一格不同）。

#### 2A.4 `PMC13574151` — *J Clin Invest* (2026) | **L1** | 中科院上海营养与健康研究所 / 南京鼓楼医院 / 西南医科大学
- **篇名**：Palmitic acid coordinates impaired visceral adipose ICOShi Treg-mediated immunosuppression and systemic metabolic disturbance during obesity.
- **标识与通讯**：PMID `42490153` | DOI `10.1172/JCI207089` | 通讯/末位：Yu Li, Chunxiang Zhang, Yan Bi, Aoyuan Cui | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-207089-s044.xlsx` :: `Fig. S4K` | `Col R (Week 16) == Col Q (Week 15) + 0.50 (15/15 mice exact)` | **公式数 = `0`**
- **异常类型**：`Constant +0.50 Offset Timepoint Fabrication`
- **逐格取证结论**：Fig. S4K高脂饮食小鼠周体重表（0公式）中，两个基因型(Foxp3-Cre与Foxp3-Cre CREBZFfl/fl)全部15/15只小鼠从第15周(Q2:Q16)到第16周(R2:R16)体重增幅精确等于+0.50 g（46.4->46.9, 51.2->51.7, ..., 38.7->39.2，零例外，p<1e-25）。

#### 2A.5 `PMC13668642` — *J Clin Invest* (2026) | **L1** | 山东大学齐鲁医院乳腺外科
- **篇名**：FBXW5 blunts RIGI/MDA5/IFN signaling to drive immune evasion and chemo-immune resistance in triple-negative breast cancer models.
- **标识与通讯**：PMID `42640714` | DOI `10.1172/JCI201573` | 通讯/末位：Qifeng Yang, Tingting Ma | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-201573-s089.xlsx` :: `supplementary Figure 5, Figure 6 & supplementary Figure 6` | `SFig5 R7==R6+1.00 (24/24); Fig6D MDA5==RIGI (541/675) & L5:26==L27:48 (22/22); SFig6 4T1==MDA-MB-468 (C6:H6==C14:H14)` | **公式数 = `0`**
- **异常类型**：`Triple Fabrication: +1.00 Weight Offset + Cross-Assay PLA Cloning + Cross-Species qPCR Cloning`
- **逐格取证结论**：三重核级铁证（全部0公式）：(1) SFig5全部4个给药组24/24只小鼠(H..AE)第11天体重精确等于第9天+1.00 g (p<1e-48)；(2) Fig 6D两种不同蛋白互作PLA实验(MDA5-SQSTM1 vs RIGI-SQSTM1)有541/675(80.1%)格完全一致，且Col L R5:26与R27:48 22/22周期克隆；(3) SFig6小鼠4T1细胞(Fig 6A, C6:H6)与人源MDA-MB-468细胞(Fig 6B, C14:H14)的poly(I:C) LMW 6/6个7位数字qPCR值完全一致！

#### 2A.6 `PMC13221233` — *J Clin Invest* (2026) | **L1** | 山东大学药学院 / 天津医科大学
- **篇名**：Physiological MplW514L expression in hematopoietic stem cell causes an essential thrombocythemia and progressive myelofibrosis.
- **标识与通讯**：PMID `42024446` | DOI `10.1172/JCI199690` | 通讯/末位：Baobing Zhao, Zhigang Cai | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-199690-s086.xlsx` :: `Fig 2H` | `TER119+ WT (B14:B17) == MplW514L (I14:I17) (4/4); LSK MplW514L/+ C2:C5 == H2:H5 (4/4)` | **公式数 = `0`**
- **异常类型**：`Cross-Genotype Verbatim Cloning (WT -> Homozygous Mutant)`
- **逐格取证结论**：Fig 2H脾脏流式细胞比例表（0公式）中，% TER119+细胞左侧WT组全部4/4只小鼠的2位小数流式比例(70.91, 59.41, 62.23, 60.99)被逐位原样复制到右侧纯合突变组MplW514L(I14:I17)，且LSK面板MplW514L/+两组(C2:C5 vs H2:H5) 4/4完全一致。

#### 2A.7 `PMC13574146` — *J Clin Invest* (2026) | **L2** | 深圳市疾控中心 / 华中科技大学同济医学院 / 四川大学华西医院
- **篇名**：UA-30 ameliorates motor deficits through RalA-mediated mitophagy in ALS mice.
- **标识与通讯**：PMID `42741938` | DOI `10.1172/JCI202787` | 通讯/末位：Xifei Yang, Gongping Liu, Yongmei Xie | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-202787-s094.xlsx` :: `Supplemental Figure 8` | `SFig 8A male WT R4 (0.7 wk) B4:I4 == R6 (2.2 wk) B6:I6 (8/8 mice)` | **公式数 = `0`**
- **异常类型**：`Non-Adjacent Timepoint Row Duplication (L2 Conservative)`
- **逐格取证结论**：SFig 8A雄性WT组第0.7周(R4)与第2.2周(R6)全部8/8只小鼠2位小数体重完全一致(27.9, 26.3, 28.78, 27.3, 27.4, 26.09, 27.66, 26.23)，而同表WT+UA-30组已变化。因属单行错粘可能，按零FP原则保守定级L2（另SFig 13B已核验为良性配对印迹归一化，予以排除）。

#### 2A.8 `PMC13626821` — *J Clin Invest* (2026) | **L2** | 云南大学生命科学学院 / 大连医科大学
- **篇名**：S100A11 regulates hepatic cholesterol metabolism and promotes steatohepatitis via noncanonical SREBP2 signaling.
- **标识与通讯**：PMID `42550612` | DOI `10.1172/JCI201406` | 通讯/末位：Bin Liang, Xiaoju Zou, Jingjing Zhang, Yingjie Wu | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`jci-136-201406-s023.xlsx` :: `FigureS8B` | `R14 (Week 11) D14:U14 == R15 (Week 12) D15:U15 (18/18 consecutive mice)` | **公式数 = `0`**
- **异常类型**：`Consecutive Timepoint Partial-Row Duplication (L2 Conservative)`
- **逐格取证结论**：FigureS8B周体重表（0公式）中，第11周(R14)与第12周(R15)横跨两实验组的连续18/18只小鼠体重(D14:U14 vs D15:U15)逐位完全一致，仅两侧B/C/V/W/X列发生改变。保守定级为L2级数据复制错误。

## 四、 Part 2B：Wave-3 *PLOS Biology*（59 篇全新未标记中国论文，263 个工作簿）
- **统计口径**：发现 322 篇严格互斥的 2020–2026 中国 *PLOS Biology* OA 候选论文，成功采集并审计 **59 篇含有效 Excel 源数据的论文（263 个工作簿）** -> 核验确认 **8 篇铁证 L1（13.56%）** + **2 篇 L2（3.39%）** + **49 篇明确 CLEAN（83.05%）**。

#### 2B.1 `PMC12851441` — *PLoS Biol* (2026) | **L1** | 西北农林科技大学 / 空军军医大学
- **篇名**：Optineurin binding to the novel interacting partner Junction plakoglobin prevents muscle atrophy in mice.
- **标识与通讯**：PMID `41570057` | DOI `10.1371/journal.pbio.3003581` | 通讯/末位：Jiang Wei Wu, Li Nong Yao | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003581.s009.xlsx` :: `Fig. 5B vs S3B Fig` | `ALL 4x50 = 200/200 cells (S3B = 0.480417 * permuted Fig.5B [+ 0.385110])` | **公式数 = `0`**
- **异常类型**：`Cross-Experiment Permuted Linear Rescaling + Constant Shift (200/200 cells)`
- **逐格取证结论**：核级铁证（0公式，p<1e-1000）：两个完全不同的独立实验——Fig.5B(Jup敲低)与S3B Fig(OPTN Δ210-410缺失突变体)的4组×50根肌管直径共200/200个6位小数全部满足精确仿射克隆：S3B A(Vector)=0.480417×Fig.5B B(OPTN)(50/50)；S3B B(Dex)=0.480417×Fig.5B A(Vector)(50/50)；S3B D(MUT)=0.480417×Fig.5B C(Vec+JupKD)(45/50，另5/50精确+0.385110)；S3B C(Dex+OPTN)=0.480417×Fig.5B D(OPTN+JupKD)(15/50，另35/50精确+0.385110)！

#### 2B.2 `PMC12875582` — *PLoS Biol* (2026) | **L1** | 华南农业大学昆虫学系
- **篇名**：Grik2b and Grik2c kainate receptors regulate oviposition in Bactrocera dorsalis.
- **标识与通讯**：PMID `41628229` | DOI `10.1371/journal.pbio.3003609` | 通讯/末位：Daifeng Cheng, Yongyue Lu, Guy Smagghe | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003609.s022.xlsx` :: `Panel I (Fig 5I SPR)` | `ALL 3,533/3,533 timepoints across Cols B(7.8uM), C(15.6uM), D(31.2uM)` | **公式数 = `0`**
- **异常类型**：`Piecewise-Linear SPR Sensorgram Fabrication (3,533 pts, R2=1.0000000)`
- **逐格取证结论**：核级仪器曲线造假（0公式，p<1e-1000）：Fig 5I D-AP5与Grik2c结合的3条独立浓度SPR传感曲线(7.8, 15.6, 31.2 μmol/l)在全部3,533个时间点(-59.96s~+300.44s)上严格服从三段式线性缩放(三段R²均=1.0000000)：基线期(t<0, 574点) C=1.627604·B、D=2.812500·B(连微秒级随机电噪声峰都按精确常数同比例放大！)；结合期(0≤t<120, 1,174点) C=1.562500·B、D=1.875000·B(IQR=0)；解离期(t≥120, 1,785点) C=1.562500·B-0.025000(R²=1.0000000)。

#### 2B.3 `PMC13541193` — *PLoS Biol* (2026) | **L1** | 山东师范大学生命科学学院
- **篇名**：Hyperglycemic stress aggravates diabetic retinopathy and nephropathy by promoting cilium disassembly via a deacetylation- and methylation-mediated regulatory mechanism.
- **标识与通讯**：PMID `42691060` | DOI `10.1371/journal.pbio.3003975` | 通讯/末位：Min Liu, Jie Ran, Dengwen Li | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003975.s010.xlsx` :: `Fig 1, S2 Fig & S3 Fig` | `Fig 1I Q:V (40/40); S2I J:O (40/40) exact +0.1/+0.2; S3 Fig C70:C88 (19-step AP)` | **公式数 = `0`**
- **异常类型**：`Synthetic +0.1/+0.2 Triplicate Generation + Arithmetic Progression`
- **逐格取证结论**：三重合成数据铁证（0公式）：(1) Fig 1I Control(20/20)与Diabetes(20/20)全部视网膜外核层厚度三复孔精确满足Rep2=Rep1+0.1、Rep3=Rep1+0.2；(2) S2 Fig S2I Prmt1 fl/fl(20/20)与CAG-Cre(20/20)同样80/80组精确+0.1/+0.2等差三复孔；(3) S3 Fig Col C R70:R88连续19个数据点构成步长+0.0255的精确等差数列(2.073->2.533)。

#### 2B.4 `PMC13649122` — *PLoS Biol* (2026) | **L1** | 云南大学生命科学学院
- **篇名**：Pathogen subversion of neuro-epidermal signaling impairs lysosomal function to disrupt collagen homeostasis in Caenorhabditis elegans.
- **标识与通讯**：PMID `42771683` | DOI `10.1371/journal.pbio.3004016` | 通讯/末位：Bin Qi, Weilie Xiao | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3004016.s027.xlsx` :: `Fig 7C` | `Col E (nsif-1;elt-3) R102:R152 (#100-#150): 47/51 keyboard runs (vs 0/99 in #1-#99)` | **公式数 = `0`**
- **异常类型**：`Sample-Size Padding via Keyboard Sequential Fabrication (n=99 -> n=150)`
- **逐格取证结论**：教科书级凑样本量造假（0公式，p<1e-100）：Fig 7C声称n=150个溶酶体荧光强度，#1~#99(R3:R101)中Col E含顺子为0/99且Col B均为6位小数；但从#100~#150(R102:R152)起突然断层，Col E高达47/51(92.2%)为手敲键盘升降顺子(34.56789, 56.789012, 11.234568, 12.3456789, 49.87654321, 54.32109876, 18.76543219等)，同时Col B(WT)全部51/51骤降为≤4位小数(含34.6789)！

#### 2B.5 `PMC13537684` — *PLoS Biol* (2026) | **L1** | 首都医科大学附属北京儿童医院 / 云南大学
- **篇名**：Oxaloacetate damages mitochondria by perturbing MIC60-dependent membrane remodeling.
- **标识与通讯**：PMID `42664297` | DOI `10.1371/journal.pbio.3003649` | 通讯/末位：Chonglin Yang, Jie Zhang | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003649.s013.xlsx` :: `6C` | `His6-CHCH-3 WT3 (D3:D18) == (WT1 B3:B18 + WT2 C3:C18) / 2 (16/16 doses exact)` | **公式数 = `0`**
- **异常类型**：`Fabricated 3rd Replicate via Exact Midpoint Averaging (WT3 = (WT1+WT2)/2)`
- **逐格取证结论**：Fig 6C微量热泳动(MST)结合曲线（0公式）中，声称n=3次独立实验的His6-CHCH-3 WT1/WT2/WT3三列，其WT3(D3:D18)在全部16/16个OAA浓度梯度上精确等于(WT1+WT2)/2至小数点后6位(最大绝对误差4.5e-6，p<1e-70)，属于由2次实测硬编码合成第3次独立重复的典型L1造假。

#### 2B.6 `PMC13178990` — *PLoS Biol* (2026) | **L1** | 深圳大学医学部
- **篇名**：USP39 promotes antiviral defense through post-transcriptional control of RIG-I and stabilization of STING.
- **标识与通讯**：PMID `42113893` | DOI `10.1371/journal.pbio.3003796` | 通讯/末位：Weilin Chen, Zherui Wu | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003796.s005.xlsx` :: `Figure 3` | `Lung Ifn-a4 WT (N94:N101) == 0.9697453 * Liver Ifn-a4 WT (H94:H101) (8/8); Liver Ifn-a4 KO (I94:I102) ~= 0.861 * Liver Ifn-b WT (H80:H88) (9/9)` | **公式数 = `0`**
- **异常类型**：`Cross-Organ & Cross-Gene Constant-Ratio qPCR Scaling`
- **逐格取证结论**：双重跨器官/跨基因常数缩放铁证（0公式）：(1) 肺组织PBS组Ifn-a4 mRNA(N94:N101)在连续8/8只小鼠上精确等于肝组织PBS组Ifn-a4 mRNA(H94:H101)×0.9697453（全部8行7位有效数字零误差！）；(2) 肝组织Usp39 KO组Ifn-a4 mRNA(I94:I102)在9/9只小鼠上约等于肝组织WT组Ifn-b mRNA(H80:H88)×0.861(0.8604~0.8636)。

#### 2B.7 `PMC12978566` — *PLoS Biol* (2026) | **L1** | 北京大学 / 清华-北大生命科学联合中心
- **篇名**：Gpc3 selectively suppresses subcutaneous adipogenesis in diet-induced obesity.
- **标识与通讯**：PMID `41779769` | DOI `10.1371/journal.pbio.3003700` | 通讯/末位：Meng Xie, Carlos F Ibáñez | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003700.s007.xlsx` :: `S3 Fig` | `fat mass Gpc3fl B88:B106 == C88:C106 == D88:D106 (3 mice x 19 weeks = 57/57 exact)` | **公式数 = `0`**
- **异常类型**：`Triplicate Longitudinal Mouse Column Cloning`
- **逐格取证结论**：S3 Fig(S3C Fig)高脂饮食小鼠周脂肪质量表（0公式）中，Gpc3fl对照组3只独立小鼠(B/C/D列)从第6周到第24周全部19/19个周测量值(2.39, 3.04, 5.02, ..., 22.2)三列完全逐位一致(57/57单元格)，而同表上方这3只小鼠的体重记录(B75:D84)均互不相同。

#### 2B.8 `PMC13075795` — *PLoS Biol* (2026) | **L1** | 中科院水生生物研究所
- **篇名**：A dual-threshold system relying on multiple c-di-GMP metabolic enzymes controls cell fate of a cyanobacterium.
- **标识与通讯**：PMID `41950278` | DOI `10.1371/journal.pbio.3003750` | 通讯/末位：Cheng-Cai Zhang, Xiaoli Zeng | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003750.s014.xlsx` :: `Fig. 2(A.B)` | `3ΔPDE (AC30:AC49) == 4ΔPDE (AD171:AD190) (20/20 consecutive 5-decimal values)` | **公式数 = `0`**
- **异常类型**：`Cross-Mutant 20-Cell Block Splice`
- **逐格取证结论**：Fig. 2(A.B)蓝藻细胞宽度显微测量表（0公式）中，两种不同多重基因敲除突变株 3ΔPDE (AC30:AC49) 与 4ΔPDE (AD171:AD190) 存在连续20/20个5位小数单细胞测量值逐位完全一致的拼接区块(3.76365, 3.8269, 4.1967, ..., 3.8746)。

#### 2B.9 `PMC13229367` — *PLoS Biol* (2026) | **L2** | 浙江大学农业与生物技术学院
- **篇名**：miR408-5p and miR408-3p cooperatively reduce cadmium uptake and accumulation in rice.
- **标识与通讯**：PMID `42228685` | DOI `10.1371/journal.pbio.3003811` | 通讯/末位：Liang Wu, Dezhi Wu, Shengke Tian | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3003811.s016.xlsx` :: `Figure S1` | `S1B (J5:U9 MIR408-OE) == S1D (J32:U36 mir408 KO) (60/60 exact, contradicting S1D Tukey table)` | **公式数 = `0`**
- **异常类型**：`Source Data Compilation Copy-Paste Error Contradicting Embedded ANOVA (L2)`
- **逐格取证结论**：Figure S1中S1B(过表达株MIR408-OE)的4种金属元素×3基因型×5重复共60/60个7位小数全部原样错贴到S1D(敲除株mir408#1/#2)，且与S1D正下方嵌入的Tukey方差分析表直接矛盾（数据差值-3.205 vs Tukey表差值-6.282, P=0.2267），确证为原始数据汇编错贴而非造假，精准定级L2。

#### 2B.10 `PMC13795799` — *PLoS Biol* (2026) | **L2** | 陕西师范大学生命科学学院
- **篇名**：GEI-17-mediated SUMOylation of GDP dissociation inhibitor GDI-1 regulates apoptotic cell clearance.
- **标识与通讯**：PMID `43056391` | DOI `10.1371/journal.pbio.3004123` | 通讯/末位：Hui Xiao, Hui Wang | UNFLAGGED (RW=0)
- **精确坐标与原始 OOXML**：`pbio.3004123.s020.xlsx` :: `Fig 1. c vs Fig 1. g` | `Fig 1.c N2/control RNAi (B3:P8) == Fig 1.g N2 (B3:P8) (96/96 integer counts exact)` | **公式数 = `0`**
- **异常类型**：`Undisclosed Cross-Experiment Control Reuse (L2)`
- **逐格取证结论**：Fig 1.c(RNAi喂菌体系N2/control RNAi)与Fig 1.g(敲除突变体对比N2)的6个胚胎发育期×16个胚胎共96/96个凋亡细胞尸计数完全逐位一致，而图注未披露两图共用同一对照组数据，定级L2。

## 五、 零误报门控（0% FP）典型排除案例清单
为确保本报告零假阳性，以下自动化引擎触发但经逐格、图注与方法学复核确认为良性的案例已全部明确归入 CLEAN 分母：
- PMID_40781141 (Qiang Zou senior Nat Cell Biol 2025): Fig 7 same patient IGFBP1 plotted against Tex% vs IFNg% — CLEAN
- PMC13262734 (Qiang Zou senior JCI 2026): SFig 14 120min timepoint replotted from time-course above — CLEAN
- PMC6488588 (Dawang Zhou): 2^-dCt normalized to control mean — CLEAN
- PMC9671898 / PMC9849336 / PMC13136490 / PMID_35318444 / PMC8762864 / PMC13242688 / PMC7853526 (Jia-Wei Wang): shared t=0 baseline, identical mature miRNAs, BH-vs-Storey pi0, Fisher LSD, GO RichFactor/FoldEnrichment, k/81 grid — ALL CLEAN
- PMC13318118 (Wave-3 JCI): 3 zero-count Normal samples with identical z-score — CLEAN
- PMC13528938 (Wave-3 JCI): Fig 4N replots Day 7 von Frey from Fig 1E; discrete Chaplan thresholds — CLEAN
- PMC13623151 (Wave-3 PLOS Biol SpaMOAL): SpatialGlue is RNA+ATAC dual-omics so Sim1==Sim3, Sim4==Sim5, Sim6==Sim7 expected — CLEAN
- PMC13432146 (Wave-3 PLOS Biol): Longitudinal repeated-measures baseline on same n=8 cohorts in Fig 7G/7K/7M — CLEAN
- PMC13375009 / PMC13193390 (Wave-3 PLOS Biol): Shared TCID50 / dsGFP controls — CLEAN
- PMC13089896 / PMC12818735 / PMC13293388 / PMC13293516 (Wave-3 PLOS Biol): Basal-to-100% normalization, sorted GWAS weights, 95% CI scaling, GO RichFactor — CLEAN

## 六、 交付文件清单
- `cluster_C41_w3_summary.json`：结构化总览与全部核验记录 JSON
- `per_lab_stats.csv`：Cluster C41 四大实验室与 Wave-3 *JCI*/*PLOS Biology* 精确分母与检出率表
- `verified_new_hits.csv`：23 篇新增 L1 + 4 篇 L2 逐格坐标与证据 CSV
- `need_institutional_pdf.csv`：Cluster C41 73 篇付费墙/非 OA 论文清单（待机构合法访问补采）
- `cluster_C41_w3_report.md` / `cluster_C41_w3_report.html`：中文化法医审计报告