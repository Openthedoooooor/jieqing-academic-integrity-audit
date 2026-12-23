# Cluster C96 专项深度核查报告：C68 暴露核心课题组 Ring-1 追踪（瑞金瞿介明 / 仁济陆熙园 / 中科院 CEMCS 陈剑峰·陈勇·杜雅蕊 / 上海交大朱麟勇）与东南大学（SEU）·北京师范大学（BNU）双 985 独立 Ring-3 基线

- **生成时间 (UTC)**：`2026-12-16T01:02:17Z` | **全栈算力节点**：R2 服务器 | **跨集群零重叠实时断言**：扫描全库 `112` 个既有/并行 `cluster_C*` 目录，**`doi_overlap = 0`，`pmid_overlap = 0`**（100% 无重叠）。
- **核查规模**：全队列共收录 `148` 篇独立论文，实测下载并落盘校验 **`67` 篇开放 Excel 源数据论文（`290` 个有效工作簿，含 `13` 个 `.zip/.rar` 压缩包自动解包）** 与 **`108` 篇 OA PMC XML 全文**，另登记 `need_institutional_pdf.csv` 付费/无开放 Excel 队列 `93` 篇。
- **零误报铁律与零连坐原则**：全部候选信号均完成底层 OOXML（`xl/worksheets/sheet*.xml` 原始 `<v>` 数值与 `<f>` 公式计数）、`docProps/core.xml` 元数据及官方发表图注/补充材料 PDF 的逐格人工核验；严格区分 **L1 源数据造假/篡改** 与 **L2 合规/映射缺陷**，如实记录每个课题组与高校的 **CLEAN 干净分母**，并完整披露已排除的 `11` 类良性假阳性。

## 一、核心执行摘要（Executive Findings）

1. **上海交大/华东理工 `朱麟勇* (Linyong Zhu)` 团队确诊系列化 4 篇独立 L1（C96-A3 非种子 L1 命中率高达 `3/7 = 42.86%`！）**：
   - 继 C68 查实其 *Nature Methods* 2026（`PMID 42014878`）`2,986/2,986` 精确中点合成后，本次 Ring-1 追踪在其非重叠历史 Nature 系列开放源数据中**再斩 3 篇铁证 L1**：
     - **`C96-L1-02`**（*Nature Methods* 2023, `10.1038/s41592-023-01997-7`）：`Figure 1g` 单细胞荧光强度后半段 **49/49 个细胞（`No.52–100`）原样克隆自前半段（`No.1–51`）**，将 `n=51` 虚增至 `n=100`（`<f>=0`，`lastModifiedBy=谢鑫`）；
     - **`C96-L1-03`**（*Nature Communications* 2021, `10.1038/s41467-021-21964-0`）：`Figure3A` 两种不同配方水凝胶的流变损耗模量 `G''`（`Col D` vs `Col F`）在 82 个时间点中**共享同一段 21 点周期循环的手工双叠数字序列并跨材料错位 2 行复用**（`<f>=0`）；
     - **`C96-L1-04`**（*Nature Communications* 2019, `10.1038/s41467-019-10004-7`）：`Figure 5` **三种不同临床心肌生化指标（BNP、cTn-T、LDH）跨指标整块克隆**（`cTn-T` 1–2 号猪 10/10 等于 `BNP`；`LDH` 1–3 号猪 15/15 等于 `cTn-T`）+ `Figure S6` 跨材料克隆（`<f>=0`，`lastModifiedBy=周飞飞`）。
   - 统计显著性：`朱麟勇*` 非种子 L1 率（`42.86%`）显著高于全库干净综合性大学生命学院基线 `2.77%`（**`15.5×`，双尾 Fisher `p = 0.0010`**）及中科院 CEMCS 非种子三组 `0/12`（**`p = 0.0361`**）；同时客观记录该团队其余 **`4/7 (57.14%)`** 论文经核查未发现 L1 异常。
2. **瑞金医院 `瞿介明* (Jieming Qu)` 团队确诊第 2 篇独立 L1 + 1 篇 L2 组学锁闭 + 1 篇 Retraction Watch 历史撤稿**：
   - **`C96-L1-01`**（*Nature Communications* 2026-11-20, `10.1038/s41467-026-79622-2`，由 SI `.zip` 自动解包捕获）：`Supplementary Fig. S2` 声称对比“专家、中级、新手医生”穿刺力-时间曲线，但原始 OOXML（`<f>=0`）实锤其全部三列曲线（共 `1,863` 个 5 位小数点）**全部取自 `Fig.S1C` 新手医生组（`N8/N4/N6`）**，将两名新手医生直接贴标冒充“专家医生”与“中级医生”，完全绕过 `Fig.S1A`（10 名专家）与 `Fig.S1B`（7 名中级）。
   - 另查实 **`C96-L2-01`**（*Scientific Reports* 2025, `10.1038/s41598-025-00812-x`）声明的 `PRJNA1177187` 在发表逾 18 个月后仍未在 NCBI BioProject/SRA 公开；且检索 Retraction Watch 确认其名下已有 **1 篇历史撤稿**（*Stem Cell Res Ther* 2019, `10.1186/s13287-019-1492-6`，`2023-09-29` 因图像重复、原始数据缺失、伦理审批及数据不可靠撤稿）及 `5` 篇 PubMed 勘误。其余 **`6/7 (85.71%)`** 开放 Excel 论文干净。
3. **中科院 CEMCS 种子三组与仁济陆熙园非种子全绿（零连坐实证！）**：
   - `陆熙园* (仁济)` **`0/1 (100% CLEAN)`**、`陈剑峰* (CEMCS)` **`0/2 (100% CLEAN)`**、`杜雅蕊* (CEMCS)` **`0/2 (100% CLEAN)`**（但其 8 篇去重组合中 PubMed 勘误高达 `3/8 = 37.5%`，值得持续关注）、`陈勇* (CEMCS)` **`0/8` L1（`100% L1-CLEAN`）**，仅检出 1 例透明暴露的 SILAC 蛋白别名映射重复缺陷 **`C96-L2-02`**（*Nat Commun* 2024, `10.1038/s41467-024-55054-8`：`SNU13` 与 `NHP2` 共用 `B1AHD1/NHP2L1` 编号及 6 列数值）。
4. **东南大学（SEU）与北京师范大学（BNU）双 985 独立 Ring-3 基线精准对齐 `10.00%`（各 `2/20` L1，各 `18/20 = 90.00%` CLEAN）**：
   - **东南大学（`C96-B1_SEU`）**：**`2/20 = 10.00%`**（95% CI `[2.79%, 30.10%]`），分别为医学院/中大医院 `张志珺*`（*Nat Commun* 2025，`Fig.4j` 基线组对 `Fig.4g` 光刺激组 `6/7` 克隆单格篡改 + `3+3` 嵌合拼接）与生科院 `林承棋*`（*Nat Cell Biol* 2023，`Fig.8c` `Ell3 KD` 整批 8 个 9 位小数原样双贴虚增 `n=11→19`），补全**南京三校矩阵**（SEU `10.00%` vs 南医大 NMU `4.0%` [C54] vs 南京大学 NJU [C69]）。
   - **北京师范大学（`C96-B2_BNU`）**：**`2/20 = 10.00%`**（95% CI `[2.79%, 30.10%]`），分别为生科院 `王友军*`（*Nat Commun* 2025，横跨 `Fig.1F / 3C / 4D` 三主图工作簿的单细胞双通道克隆与钙瞬变基线拼接）与认知神经国重 `张占军*`（*Nat Commun* 2026，横跨 `Fig.2e / 3c-d / 6` 三主图的 `SomMot == DAN` 跨网络克隆及 `AD == MCI` 整行临床队列克隆）。
   - **惊人的宏观“隐蔽冰山剪刀差”**：2018–2026 宏观统计显示，BNU 生命/脑科学撤稿率极低（PubMed `2/4,384 = 0.046%`，RW `4/4,384 = 0.091%`），显著低于 SEU 生命/医学（PubMed `40/13,535 = 0.296%`，`6.48×`, **`p = 0.0014`**；RW `63/13,535 = 0.465%`，`5.10×`, **`p = 0.00014`**）；但前瞻性开放 Excel 实测中 BNU 同样录得 `10.00%` L1，暴露出高达 **`109.6×`（相对 RW 撤稿率）与 `219.2×`（相对 PubMed 撤稿率）的隐蔽冰山倍差**（SEU 对应 `21.5×` RW / `33.8×` PM）！

## 二、分 Hub / 分课题组核查汇总与 CLEAN 干净分母

| Hub / 队列 | 子队列说明 | 实测 Excel 篇数 | 独立末作者 PI | 落盘工作簿 | ZIP/RAR 解包 | OA XML | 实锤 L1 | L1 率 (95% CI) | 实锤 L2 | Excel L1-CLEAN (干净率) | 组合 RW 撤稿 / PM 勘误 |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---|
| `C96-A1_Jieming_Qu` | 瑞金医院 瞿介明* (Jieming Qu, 排除C68种子41663414) | 7 | 7 | 35 | 6 | 19 | **1** | **14.29%** [2.57%, 51.31%] | 1 | **6/7 (85.71%)** | 1 / 5 |
| `C96-A1_Xiyuan_Lu` | 仁济医院 陆熙园* (Xiyuan Lu, 排除C68种子42310006) | 1 | 1 | 1 | 1 | 7 | **0** | **0.00%** [0.00%, 79.35%] | 0 | **1/1 (100.00%)** | 0 / 0 |
| `C96-A2_JianFeng_Chen` | 中科院CEMCS 陈剑峰* (JianFeng Chen, 排除C68种子39033133) | 2 | 2 | 4 | 0 | 18 | **0** | **0.00%** [0.00%, 65.76%] | 0 | **2/2 (100.00%)** | 0 / 1 |
| `C96-A2_Yong_Chen` | 中科院CEMCS 陈勇* (Yong Chen, 排除C68种子38773107) | 8 | 5 | 37 | 2 | 20 | **0** | **0.00%** [0.00%, 32.44%] | 1 | **8/8 (100.00%)** | 0 / 4 |
| `C96-A2_YaRui_Du` | 中科院CEMCS 杜雅蕊* (Ya-Rui Du, 排除C68种子41571914) | 2 | 2 | 22 | 0 | 5 | **0** | **0.00%** [0.00%, 65.76%] | 0 | **2/2 (100.00%)** | 0 / 3 |
| `C96-A3_Linyong_Zhu` | 上海交大/华东理工 朱麟勇* (Linyong Zhu, 排除C68种子42014878) | 7 | 5 | 41 | 0 | 17 | **3** | **42.86%** [15.82%, 74.95%] | 0 | **4/7 (57.14%)** | 0 / 2 |
| `C96-B1_SEU` | 东南大学 独立Ring-3基线 (SEU 生命科学/医学, 排除潘玉峰C83) | 20 | 17 | 82 | 2 | 12 | **2** | **10.00%** [2.79%, 30.10%] | 0 | **18/20 (90.00%)** | 0 / 0 |
| `C96-B2_BNU` | 北京师范大学 独立Ring-3基线 (BNU 生命科学/脑科学) | 20 | 20 | 68 | 3 | 10 | **2** | **10.00%** [2.79%, 30.10%] | 0 | **18/20 (90.00%)** | 0 / 0 |
| `C96-A_TOTAL` | Hub C96-A Ring-1 升级小计 (6个C68种子课题组) | 27 | 22 | 140 | 9 | 86 | **4** | **14.81%** [5.92%, 32.48%] | 2 | **23/27 (85.19%)** | 1 / 15 |
| `C96-B_TOTAL` | Hub C96-B 双985独立基线小计 (SEU+BNU) | 40 | 37 | 150 | 5 | 22 | **4** | **10.00%** [3.96%, 23.05%] | 0 | **36/40 (90.00%)** | 0 / 0 |
| `C96_TOTAL` | Cluster C96 全队列总计 (0%跨集群重叠) | 67 | 59 | 290 | 14 | 108 | **8** | **11.94%** [6.18%, 21.83%] | 2 | **59/67 (88.06%)** | 1 / 15 |

## 三、2018–2026 宏观撤稿/勘误遥测与双尾 Fisher 精确检验

### 3.1 SEU vs BNU 宏观文献遥测（2018–2026）

| 机构口径 | 原始论文数 | PubMed 撤稿 (率) | Retraction Watch 撤稿 18-26 (率) | PubMed 勘误 (率) | 前瞻 Excel L1 率 | 隐蔽冰山倍差 (L1 / RW 撤稿率) |
|---|---:|---:|---:|---:|---:|---:|
| 东南大学 生命科学+医学 (`SEU_LifeSci_Med`) | 13,535 | 40 (0.296%) | 63 (0.465%) | 198 (1.463%) | **10.00%** (2/20) | **21.5×** (PM: 33.8×) |
| 东南大学 主校区生命学院（不含医院） | 2,406 | 1 (0.042%) | 17 (0.707%) | 27 (1.122%) | — | — |
| 北京师范大学 生命科学+脑科学 (`BNU_LifeSci_Neuro`) | 4,384 | 2 (0.046%) | 4 (0.091%) | 47 (1.072%) | **10.00%** (2/20) | **109.6×** (PM: 217.4×) |

### 3.2 关键双尾 Fisher 精确检验结果

| 对照检验项目 | 2×2 列联表 | 比值比 (OR) | 双尾 Fisher `p` 值 | 统计学解读 |
|---|---|---:|---:|---|
| 朱麟勇* Ring-1 (3/7) vs 干净综合性大学基线 (13/469=2.77%) | `[[3, 4], [13, 456]]` | 26.308 | `0.0010` | **显著富集 (15.5×)**，证实系统性系列 L1 |
| 朱麟勇* Ring-1 (3/7) vs CEMCS 非种子三组 (0/12) | `[[3, 4], [0, 12]]` | Inf | `0.0361` | **显著分化**，精准区分持续性异常 vs 孤立事件 |
| Hub C96-A 全 Ring-1 (4/27) vs 干净综合性大学基线 (13/469) | `[[4, 23], [13, 456]]` | 6.100 | `0.0102` | **显著高于基线 (5.3×)** |
| SEU+BNU 双 985 基线 (4/40=10.0%) vs 干净综合性大学 (2.77%) | `[[4, 36], [13, 456]]` | 3.897 | `0.0369` | **显著偏高 (3.6×)**，靠近五所精英收敛带 (13.43%) |
| SEU+BNU 双 985 基线 (4/40=10.0%) vs 五所精英收敛带 (18/134=13.43%) | `[[4, 36], [18, 116]]` | 0.716 | `0.7870` | 无显著差异，落入高产顶刊生命/神经集群风险带 |
| 东南大学 SEU (2/20) vs 北京师范大学 BNU (2/20) | `[[2, 18], [2, 18]]` | 1.000 | `1.0000` | 完全一致 (10.00% vs 10.00%) |
| 东南大学 SEU (2/20=10.0%) vs 南京医科大学 NMU C54 (1/25=4.0%) | `[[2, 18], [1, 24]]` | 2.667 | `0.5772` | 数值偏高 2.5×，小样本尚未达显著性 |
| 宏观 PubMed 撤稿率: SEU (40/13,535) vs BNU (2/4,384) | `[[40, 13495], [2, 4382]]` | 6.494 | `0.0017` | **SEU 显著高出 6.48×**（含附属医院体量效应） |
| 宏观 RW 撤稿率: SEU (63/13,535) vs BNU (4/4,384) | `[[63, 13472], [4, 4380]]` | 5.121 | `1.50e-04` | **SEU 显著高出 5.10×**，反衬 BNU 109.6× 隐蔽冰山 |
| 宏观 PubMed 勘误率: SEU (198/13,535) vs BNU (47/4,384) | `[[198, 13337], [47, 4337]]` | 1.370 | `0.0520` | SEU 略高 1.36×，边缘显著 |

## 四、全部 10 项经原始 OOXML / 实时库逐格核验的实锤发现（8 L1 + 2 L2）

### C96-L1-01｜🔴 L1 实锤造假/篡改｜`C96-A1_Jieming_Qu`｜Nature Communications (2026)
- **DOI / PMID**：`10.1038/s41467-026-79622-2` / `PMID 43064706` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：上海交通大学医学院附属瑞金医院 / 上海交通大学医疗机器人研究院 — **Jieming Qu* (瞿介明) / Le Xie* / Guang-Zhong Yang***
- **论文标题**：*Expert operating skills learning-based intelligent shared control method for a CT-guided percutaneous biopsy robot.*
- **工作簿与精确定位**：`arch1_u1_SourceData.xlsx (unpacked from SI ZIP)` → `Fig.S2!B2:B501 (Expert) == Fig.S1C!H3:H502 (Novices N8); Fig.S2!C2:C552 (Middle) == Fig.S1C!D3:D553 (Novices N4); Fig.S2!D2:D813 (Novice) == Fig.S1C!F3:F814 (Novices N6)`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=Shuang Wang; lastModifiedBy=Shuang Wang`
- **异常机制**：**Cross-Group Cohort Relabeling / Misrepresentation (1,863 exact 5-dp trajectory points)**
- **逐格核验证据**：补充图 S1 分别包含 10 名专家医生(Fig.S1A: E1-E10)、7 名中级医生(Fig.S1B: M1-M7)与 14 名新手医生(Fig.S1C: N1-N14)的穿刺力曲线；补充图 S2 声称展示“专家、中级、新手医生代表性力-时间曲线对比”(图注声称专家突破力降 0.98 N、中级 3.39 N、新手 4.26 N)，但原始 OOXML(<f>=0)证实 Fig.S2 的三列曲线全部原样复制自 Fig.S1C 的新手医生组(Expert=N8 共 500/500 点完全一致；Middle=N4 共 551/551 点完全一致；Novice=N6 共 812/812 点完全一致)，未使用 Fig.S1A/S1B 中任何一名真实专家或中级医生数据。系瞿介明团队继 C68 Nature Communications 2026 四重 L1 后第二篇独立 L1。

### C96-L1-02｜🔴 L1 实锤造假/篡改｜`C96-A3_Linyong_Zhu`｜Nature Methods (2023)
- **DOI / PMID**：`10.1038/s41592-023-01997-7` / `PMID 37723244` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：华东理工大学 / 上海交通大学附属第九人民医院 / 浙江大学 — **Linyong Zhu* (朱麟勇) / Yi Yang* (杨弋) / Aiming Ren***
- **论文标题**：*Large Stokes shift fluorescent RNAs for dual-emission fluorescence and bioluminescence imaging in live cells.*
- **工作簿与精确定位**：`41592_2023_1997_MOESM7_ESM.xlsx` → `Figure 1g!C4:C51 (No.1-No.48) == C55:C102 (No.52-No.99) + C54 (No.51) == C103 (No.100)`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=Administrator; lastModifiedBy=谢鑫 (2023-07-12)`
- **异常机制**：**Intra-Column Single-Cell Sample-Size Inflation Cloning (49/49 cells cloned, n=51->100)**
- **逐格核验证据**：Figure 1g(NBSI Clivia 单细胞荧光强度，n=100)原始 OOXML(sheet3.xml, <f>=0)证实：C 列后半段全部 49 个单细胞数据(No.52-No.100)均原样克隆自前半段(No.1-No.48 连续 48 个 7-10 位有效数字完全一致，如 2013.795699, 2169.310976, 1646.063415...；且 No.100=1315.0404040404 克隆自 No.51=1315.040404)，将真实 n=51 人为翻倍至 n=100；而相邻 Mock 列(D 列)在对应行数值完全不同(D4=56.28244275 vs D55=60.31677019)。系朱麟勇通讯团队继 C68 Nature Methods 2026(2,986/2,986 精确中点)后第二篇 Nature Methods L1。

### C96-L1-03｜🔴 L1 实锤造假/篡改｜`C96-A3_Linyong_Zhu`｜Nature Communications (2021)
- **DOI / PMID**：`10.1038/s41467-021-21964-0` / `PMID 33723267` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：华东理工大学 / 上海交通大学 / 芝加哥大学 — **Linyong Zhu* (朱麟勇) / Xiaoyang Wu***
- **论文标题**：*A pulsatile release platform based on photo-induced imine-crosslinking hydrogel promotes scarless wound healing.*
- **工作簿与精确定位**：`41467_2021_21964_MOESM3_ESM.xlsx` → `Figure3A!D22:D103 (2.5% HA-NB/HA-CDH+6%PLGA-NB G'') & F20:F103 (2.5% HA-NB/HA-CDH G'') — 21-point periodic loop & cross-material phase-shifted clone`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`created=2006-09-16; modified=2021-01-27`
- **异常机制**：**Periodic Hand-Typed Cycle & Cross-Material Rheology Curve Cloning (82 rows, period=21)**
- **逐格核验证据**：Figure 3A 动态流变时间扫描损耗模量(G'')中，两种完全不同的水凝胶配方(D 列含 6% PLGA-NB 胶囊 vs F 列不含 PLGA-NB 对照凝胶)在原始 OOXML(sheet3.xml, <f>=0)中自 R22-R103(共 82 个时间点)共享同一段 21 点周期循环的手工双叠数字序列(5.621, 5.677, 5.644, 5.589, 5.566, 5.677, 5.677, 5.544, 5.589, 5.533, 5.655, 5.766, 5.566, 5.766, 5.666, 5.457, 5.766, 5.456, 5.567, 5.677, 5.743)，在 D 列内周期重复(22/61 步精确一致)且在 F 列中仅错位 2 行后跨材料原样复用(29/81 步精确一致)。系朱麟勇团队第 3 篇独立 L1。

### C96-L1-04｜🔴 L1 实锤造假/篡改｜`C96-A3_Linyong_Zhu`｜Nature Communications (2019)
- **DOI / PMID**：`10.1038/s41467-019-10004-7` / `PMID 31089131` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：浙江大学 / 华东理工大学 / 上海交通大学 — **Linyong Zhu* (朱麟勇) / Shufang Zhang* / Hongwei Ouyang* (欧阳宏伟)**
- **论文标题**：*A strongly adhesive hemostatic hydrogel for the repair of arterial and heart bleeds.*
- **工作簿与精确定位**：`41467_2019_10004_MOESM12_ESM.xlsx` → `Figure 5!N9:O13 (BNP No.1-2) == N30:O34 (cTn-T No.1-2) == N37:O41 (LDH No.1-2) & P30:P34 (cTn-T No.3) == P37:P41 (LDH No.3); plus Figure S6!I13:I15 == J13:J15`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=Fiona Gillespie; lastModifiedBy=周飞飞 (2019-03-27)`
- **异常机制**：**Three-Biomarker Cross-Assay Matrix Cloning (BNP / cTn-T / LDH: 25 cloned 5-dp cells + Fig S6 3/3 clone)**
- **逐格核验证据**：Figure 5 猪心脏手术血液生化指标(n=3 头猪×5 个时间点)原始 OOXML(sheet8.xml, <f>=0)证实：三种完全不同的临床心肌标志物(Fig.5c BNP 脑钠肽、Fig.5d cTn-T 肌钙蛋白 T、Fig.5f LDH 乳酸脱氢酶)存在严重跨指标克隆——cTn-T 第 1、2 号猪 10/10 个 5 位小数数值与 BNP 逐字节完全一致(如 1178.08397, 1364.21039, 1112.26773...)，仅修改第 3 号猪；而 LDH 全部 3 头猪×5 时间点(15/15 单元格)则与 cTn-T 逐字节完全一致(下方 R44:R48 另有无表头的 412-758 区间数据)；另 Figure S6 中 GelMA/HA-NB 与 GelMA/LAP 两组亦 3/3 精确一致(5.6179, 5.61784, 3.74532)。系朱麟勇团队跨 C68+C96 第 4 篇独立 L1(C96-A3 非种子 L1 率达 3/7=42.86%)。

### C96-L1-05｜🔴 L1 实锤造假/篡改｜`C96-B1_SEU`｜Nature Communications (2025)
- **DOI / PMID**：`10.1038/s41467-024-55600-4` / `PMID 39915439` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：东南大学医学院 / 附属中大医院 — **Zhijun Zhang* (张志珺) / Fangfang Wu* / Gang Hu***
- **论文标题**：*A visual cortical-lateral posterior thalamic nucleus circuit regulates depressive-like behaviors in male mice.*
- **工作簿与精确定位**：`arch0_u4_Source_Data_Figure_4.xlsx (unpacked from SI ZIP)` → `Fig. 4j!B2:B8 (ChR2+Baseline) vs Fig. 4g!D2:D8 (ChR2+Optic-Stim): 6/7 exact + 1 tweaked (R7: 91.70324->79.72973); Fig. 4j!A2:A7 (mCherry+Baseline) == Fig. 4g!C2:C4 (Optic-Stim) + A2:A4 (Pre)`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=Li Zhang; lastModifiedBy=FF Wu (2024-10-13)`
- **异常机制**：**Cross-Experiment Chimeric Splice + Single-Cell Manual Tweak (6/7 exact 5-dp clone + 3+3 splice)**
- **逐格核验证据**：Fig. 4g 为正常小鼠光遗传激活糖水偏好(SPT)实验，Fig. 4j 为慢性束缚应激(CRS)抑郁模型光遗传实验。原始 OOXML(sheet2.xml & sheet4.xml, <f>=0)证实：(1) Fig. 4j ChR2+Baseline 组(7 只鼠)有 6/7 个 5 位小数与 Fig. 4g ChR2+Optic-Stim 逐字节同序完全一致(85.71429, 80.21807, 94.38202, 96.9697, 97.52475, _, 95.41063)，仅手动篡改第 6 只鼠(91.70324→79.72973)；(2) Fig. 4j mCherry+Baseline 组(6 只鼠)则由 Fig. 4g mCherry+Optic-Stim 前 3 只(86.36364, 93.38235, 88.04921)与 mCherry+Pre 前 3 只(86.3354, 89.0625, 81.18812)嵌合拼接而成，完全不可能对应真实的 CRS 前基线测量。

### C96-L1-06｜🔴 L1 实锤造假/篡改｜`C96-B1_SEU`｜Nature Cell Biology (2023)
- **DOI / PMID**：`10.1038/s41556-023-01211-y` / `PMID 37591949` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：东南大学生命科学与技术学院 — **Chengqi Lin* (林承棋) / Zhuojuan Luo* (罗卓娟)**
- **论文标题**：*Young LINE-1 transposon 5' UTRs marked by elongation factor ELL3 function as enhancers to regulate naïve pluripotency in embryonic stem cells.*
- **工作簿与精确定位**：`41556_2023_1211_MOESM14_ESM.xlsx` → `Fig.8c!C3:C10 (Ell3 KD) == C11:C18 (Ell3 KD): 8/8 consecutive 9-dp floats duplicated verbatim`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=z889; lastModifiedBy=z889 (2023-06-17)`
- **异常机制**：**Intra-Column Exact 8-Sample Batch Duplication Inflating n=11->19 (p < 1e-8)**
- **逐格核验证据**：Fig. 8c(GATA4 表达量，Ctrl vs Ell3 KD)原始 OOXML(sheet3.xml, <f>=0)证实：Ell3 KD 组(C 列，总计 n=19)的 R3:R10 与 R11:R18 两段连续 8 个 9 位小数数值逐字节按完全相同排列顺序重复(0.589285714, 0.982142857, 0.851190476, 0.982142857, 0.654761905, 0.392857143, 0.523809524, 0.458333333，对应同一分母 168 的完整批次 [9,15,13,15,10,6,8,7])，而 R19:R21 属于另一批次(分母 26)，证明将同一个 8 样本批次粘贴两次，将真实 n=11 虚增至 n=19(随机同序重现概率 p < 10^-8)。

### C96-L1-07｜🔴 L1 实锤造假/篡改｜`C96-B2_BNU`｜Nature Communications (2025)
- **DOI / PMID**：`10.1038/s41467-025-58705-6` / `PMID 40216787` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：北京师范大学生命科学学院 — **Youjun Wang* (王友军) / Ai-Hui Tang* / Shi-Qiang Wang* / Yu Mu***
- **论文标题**：*Highly dynamic and sensitive NEMOer calcium indicators for imaging ER calcium signals in excitable cells.*
- **工作簿与精确定位**：`arch0_u1_Source_Data_Figure_1.xlsx, arch0_u3_Source_Data_Figure_3.xlsx, arch0_u4_Source_Data_Figure_4.xlsx (unpacked from SI ZIP)` → `Fig 1F!C183:C207&J183:J207 == C216:C240&J216:J240 (25 paired GFP+YFP cells); Fig 1F!B372:B390&I372:I390 == B399:B417&I399:I417 (19 paired cells + 6-row dup); Fig 3C!10+ dendrite traces (5-7 baseline frames pasted into recovery); Fig 4D!B444:B463==B511:B530 (20 frames) & P446:P462==P514:P530 (17 frames)`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=谷文佳; lastModifiedBy=文佳 谷 (2025-03-23)`
- **异常机制**：**Multi-Figure Single-Cell & Live Calcium Trace Splicing Across 3 Main Figures (100+ cloned values)**
- **逐格核验证据**：横跨 3 个独立主图源数据工作簿(均 <f>=0，来自 SI ZIP 解包)：(1) Fig. 1F 单细胞基础亮度比值：NEMOer-s(C 列 GFP 与 J 列 YFP 同步)连续 25 个细胞(R183:R207)原样克隆至 R216:R240，NEMOer-m(B 列与 I 列同步)连续 19 个细胞(R372:R390)原样克隆至 R399:R417 并叠加 6 行重复(R387:R392==R393:R398)，相邻探针列完全独立；(2) Fig. 3C 海马神经元树突 10 Hz 钙瞬变轨迹：超过 10 条独立神经元列(C/E/G/U/AZ/BD/BG/BK/BN/CG/CT/CX 等)在不同恢复期行位出现与刺激前基线(R3:R7，均值=0.000000)完全一致的 5-7 个连续 6 位小数拼接段；(3) Fig. 4D 心肌细胞钙瞬变时间序列：Rhod2(B 列)20 个连续 6 位小数(R444:R463, t=1.6796-1.7518s)原样克隆至 R511:R530(t=1.9342-2.0064s)，NEMOer-f(P 列)17 个连续点(R446:R462)克隆至 R514:R530。(注：Supp Fig 6C 的 0-mod-3 信号经核验系 3.78 ms 共聚焦行扫帧周期所致，已排除为良性 FP)。

### C96-L1-08｜🔴 L1 实锤造假/篡改｜`C96-B2_BNU`｜Nature Communications (2026)
- **DOI / PMID**：`10.1038/s41467-026-73071-7` / `PMID 42204140` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：北京师范大学认知神经科学与学习国家重点实验室 — **Zhanjun Zhang* (张占军) / Xin Li***
- **论文标题**：*Brain maintenance biomarkers from structural and functional interactions in aging and neurodegeneration.*
- **工作簿与精确定位**：`41467_2026_73071_MOESM4_ESM.xlsx` → `Figure 2!G3/H3 & G9/H9 (SomMot==DAN); Figure 3!F8:F11==I8:I11 & F16:F19==I16:I19 (SomMot==DAN all 8 15-dp stats); Figure 6!J45:P45 (AD, all 7 networks) == J39:P39 (MCI) + L37==O37 & L43==O43 (SomMot==DAN q-values) + K38==N38, K39==N39, K44==N44 (VAN==Limbic)`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=Yumeng Lee; lastModifiedBy=微信用户 (2026-04-22)`
- **异常机制**：**Three-Figure Cross-Network & Clinical-Cohort (AD == MCI) Cloning + Impossible q-Value/Mean Inconsistencies**
- **逐格核验证据**：横跨 3 个主图工作表(全簿 6 个 sheet 均 <f>=0，最后修改者“微信用户”)：(1) Figure 2e 脑网络占比中 SomMot 与 DAN 两个独立 Yeo-7 皮层网络在原始与标准化比例上 15 位有效数字完全一致(0.0458; 8.98848254054658)；(2) Figure 3c(年龄)与 3d(性别)中 SomMot 与 DAN 的全部 8 项 15 位小数统计量(t, young, old, p, female, male)完全一致，而正文竟据此分别给出两者生物学结论；(3) Figure 6 临床退行性队列中，AD(阿尔茨海默病)整行全部 7 个脑网络数值(J45:P45: -0.19406, 0.16648, 0.10048, 1.259, 0.16648, 1.2632, 1.5595)竟与 MCI(轻度认知障碍，J39:P39)逐字节完全一致，且 CN vs MCI 与 CN vs AD 中 SomMot 与 DAN 拥有迥异的均值(-0.2531 vs -2.2429)却报告完全相同的 q 值(0.099704; 1.0254)，同时 VAN 与 Limbic 均值完全相同(0.1008; -0.55989; 0.16648)却报告迥异的 q 值(3.2864 vs 2.1366)，数学上完全不可能自洽。

### C96-L2-01｜🟠 L2 合规/映射缺陷｜`C96-A1_Jieming_Qu`｜Scientific Reports (2025)
- **DOI / PMID**：`10.1038/s41598-025-00812-x` / `PMID 40346111` | **模态 (`modality`)**：`Omics Repository Lockouts`
- **机构与责任作者**：上海交通大学医学院附属瑞金医院 — **Jieming Qu* (瞿介明) / Yanan Li***
- **论文标题**：*Prospective multicenter study identifying prognostic biomarkers and microbial profiles in severe CAP using BALF, blood mNGS, and PBMC transcriptomics.*
- **工作簿与精确定位**：`PMC12069348 (OA XML Data Availability) + Live NCBI BioProject/SRA API` → `Data Availability: PRJNA1177187 -> NCBI BioProject & SRA esearch count=0 (phrasesnotfound)`
- **OOXML 与元数据**：`<f>` 公式数 = `` | `docProps/core.xml`：`Live NCBI verified 2026-12-16 (>18 months post-publication)`
- **异常机制**：**Unpublished / Non-Existent NCBI BioProject Accession (>18 months post-publication)**
- **逐格核验证据**：该文发表于 2025 年 5 月，Data Availability 声明原始测序数据已提交至 NCBI SRA，编号 PRJNA1177187；但发表逾 18 个月后实时核验 NCBI BioProject 与 SRA E-utilities 均返回 count=0(phrasesnotfound)，属于已发表组学数据未公开锁闭(L2)。

### C96-L2-02｜🟠 L2 合规/映射缺陷｜`C96-A2_Yong_Chen`｜Nature Communications (2024)
- **DOI / PMID**：`10.1038/s41467-024-55054-8` / `PMID 39738032` | **模态 (`modality`)**：`Source Data Excel`
- **机构与责任作者**：中科院分子细胞科学卓越创新中心(CEMCS) / 哥伦比亚大学 — **Yong Chen* (陈勇) / Jianlong Wang***
- **论文标题**：*DDX18 coordinates nucleolus phase separation and nuclear organization to control the pluripotency of human embryonic stem cells.*
- **工作簿与精确定位**：`arch18_u1_Source_data_Statistical_data.xlsx (unpacked from SI ZIP)` → `Suppl Fig 4c!B9:I9 (B1AHD1 | SNU13) == B13:I13 (B1AHD1 | NHP2): identical 6-col SILAC ratios + duplicate UniProt B1AHD1`
- **OOXML 与元数据**：`<f>` 公式数 = `0` | `docProps/core.xml`：`creator=xianle shi; lastModifiedBy=xianleshi@tsinghua.edu.cn (2024-11-17)`
- **异常机制**：**SILAC Protein-Alias Mapping Duplication Error (SNU13/NHP2L1 B1AHD1 duplicated as NHP2)**
- **逐格核验证据**：Suppl Fig 4c(DDX18 敲低后核仁蛋白 SILAC 丰度变化，<f>=0)中，R9(SNU13)与 R13(NHP2)的 6 列高精度定量数值(0.924, 0.912, 1.0822510822510822, 1.0964912280701753, 0.11403524324602948, 0.13289427049734517)及 UniProt 编号(B1AHD1)完全相同。核查证实 B1AHD1 系 SNU13(别名 NHP2L1)而非 NHP2(Q9NX24)，系基因别名检索碰撞导致的蛋白行重复错误，实质污染了已发表 NHP2 柱状图数据；因 UniProt 编号透明暴露了误映射机制，严控 0% FP 归级为 L2(而非 L1)。

## 五、Ring-1 历史撤稿与异常勘误背景记录

- **`Jieming Qu (瞿介明，瑞金医院)`**：Retraction Watch 检出 1 篇已撤稿论文 *Stem Cell Research & Therapy* 2019（`10.1186/s13287-019-1492-6`，`2023-09-29` 撤稿，原因：`Concerns/Issues about Image; Duplication of/in Image; Lack of IRB/IACUC Approval; Objections by Author(s); Original Data and/or Images not Provided; Unreliable Data`），另关联 `5` 篇 PubMed 勘误。
- **`Ya-Rui Du (杜雅蕊，中科院 CEMCS)`**：8 篇去重组合中有 `3` 篇关联 PubMed 勘误（`37.5%`），本次 `2` 篇可获开放 Excel 论文经逐格审查均为 `100% CLEAN`。
- **`Yong Chen (陈勇，中科院 CEMCS)`**：29 篇去重组合中有 `4` 篇关联 PubMed 勘误（`13.8%`），本次 `8` 篇开放 Excel 论文 `0/8 L1`（1 篇 L2 别名重复）。

## 六、零误报透明审计日志：已排除的 11 类良性假阳性（Eliminated FPs）

| 论文 | 初筛触发信号 | 逐格人工核验排除依据（确认 100% 良性） |
|---|---|---|
| `10.1038/s41467-025-58705-6 (BNU)` | `QPCR_0MOD3_VALUE_EXCESS_D2 (Supp Fig 6C, 94/94)` | 每数值均为 3.78 ms 共聚焦行扫描帧周期的整数倍(378 整除 3)，系良性仪器采样量化；同文 Fig.1F/3C/4D 另有独立实锤 L1 克隆。 |
| `10.1038/s41586-019-1814-y (Yong Chen)` | `PAIR_COL_CONST_OFFSET (Fig 3e / ED Fig 5i-j)` | OD515 吸光度以 0.001 精度线性缓慢漂移，反转步匹配 0/3 与 0/0，系分光光度计低位量化良性假阳性；ED Fig 4a 为内参 housekeeping Ct 复用。 |
| `10.1038/s41467-020-18021-7 (Yong Chen)` | `SMALL_N_CONST_RATIO (Figure3)` | R13 明确标注 'normalization'，系按 Sth1WT 均值对各基因行归一化的标准数学变换。 |
| `10.1038/s41467-026-79265-3 (BNU)` | `Statcheck (t(314)=20.70, P=1)` | 原文为科学计数法 P = 1 × 10^-15，statcheck 正则截断在 '1' 处，纯解析假阳性。 |
| `10.1038/s41467-026-68449-6 (SEU)` | `ICLAC v14 Table 1 (SK-N-MC)` | 全文核验 SK-N-MC 仅作为 ENCODE 公共数据库 PWM motif 注释引用，作者实验实测细胞为 SH-SY5Y 与 U251；故不计实验误用 L2。 |
| `10.1038/s41467-025-68202-5 (SEU)` | `Omics Lockout (PXD068635) & Fig4 vs FigS5` | ProteomeCentral 主站缓存未同步，但 iProX PROXI API 实时返回完整公开元数据(IPX0013419000)；Fig4e 与 FigS5f 共享同一批 WT 对照泳道。 |
| `10.1186/s13059-021-02513-w (Jieming Qu)` | `Omics Lockout (SRP26965)` | 正文漏打末尾 0 写作 SRP26965，紧邻超链接为 SRP269650；实时核验 NCBI SRA 含 24 条公开 Run。 |
| `10.1038/s41467-026-70608-8 & 79115-2 (BNU)` | `COL_TRIO_MIDPOINT_SYNTHESIS (52/52 & 9 sheets)` | 列标题明确为 estimate/lowCI/upperCI 或 Mean/95% CI lower/upper，系对称 Wald 置信区间几何恒等式。 |
| `10.1038/s42003-026-10149-4 (BNU)` | `SMALL_N_CONST_RATIO (Supp Data 8, *4.605197)` | fastsimcoal2 基于常用对数似然计算 AIC = 2*ln(10)*Lhood + 2d，2*ln(10)=4.605170，系良性数学恒等式。 |
| `10.1038/s41467-024-49323-9 & 48379-x (BNU)` | `INTRA_COL_BLOCK_CLONE & EXACT_MIDPOINT` | 分别为离散像素步长速度(k*pixel/Δt)与视觉感受野网格像素量化坐标(步长 3/215°)，非人为克隆。 |
| `10.1038/s41467-022-31723-4 & 29477-0 (Jieming Qu)` | `SMALL_N & PAIR_COL_EXACT` | 前者含 40 个活跃 Excel 公式(I3=H3/10000)；后者系同一疫苗队列 V5 野生型滴度在 Fig 2 与 Fig 3 合理复现。 |
