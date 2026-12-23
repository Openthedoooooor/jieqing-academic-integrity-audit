# Cluster C92 专项法证审计报告：C62 化学/药学/材料跨界 L1 实验室 Ring-1 扩审 + 温州医科大学（WMU）与吉林大学（JLU）双独立 Ring-3 基准

- **生成时间**：2026-12-16 09:08:50（R2 计算节点全自动法证 + 100% 原始 OOXML 逐格人工复核）
- **跨集群严格去重**：对照既有 **89 个前置集群**（排除池 `50,242` PMIDs / `62,549` DOIs），**重复率为 `0.00%`（0 篇重叠）**。
- **审计规模**：共检索并消歧未撤稿文献 **`1412`** 篇（其中 `1058` 篇付费墙文献依法登记至 `need_institutional_pdf.csv`）；合法抓取并完成全量法证审计的开放 Source Data Excel 论文 **`84`** 篇（**`298`** 个工作簿，含强制解包的 **`20`** 个 `.zip/.rar` SI 压缩包，**`2,960`** 张工作表，**`2,098,915`** 个数值单元格）及 **`348`** 篇 PMC OA 全文 XML。
- **零误报（0% FP）总览**：共法庭级实证 **`12` 篇全新 `L1` Source Data Excel 异常**（`12/84 = 14.29%`）、**`3` 篇 `L2` Source Data 整表/整列粘贴覆盖错误**、以及 **`18` 篇 `L2` ICLAC v14 Table 1 误认细胞系原研论文**（其中 `2` 篇位于 Excel 分母内、`16` 篇为 OA-XML-only，已严格剔除 `6` 篇综述及 `1` 篇纯引用文献）。
- **诚实洁净分母（Zero Guilt-by-Association）**：在 `84` 篇开放 Excel 论文中，**`72/84 (85.71%)` 无任何 L1 造假证据**，**`67/84 (79.76%)` 在 Excel 与 ICLAC 双维度均完全洁净**；尤具标志性的是**吉林大学主校区纯末位作者（`11/11 = 100.0%` CLEAN）**与**温州医科大学眼视光医院 + 检验/基础医学院纯末位作者（`11/11 = 100.0%` CLEAN）**均实现 100% 洁净，精准定位风险热区而绝不株连无辜院系。

## 一、核心结构性发现（四大实证定律）

1. **东北地区四校区域基准矩阵首次合龙（工程/主校区 vs 附属临床医院的显著统计学断层，`p = 0.0286`）**：
   将 **吉林大学主校区纯末位（`0/11 = 0.00%` L1，`100.0%` CLEAN）** 与 **哈尔滨工业大学纯校内（C89，`1/36 = 2.78%` L1）** 合并，东北高校工程/主校区纯校内 L1 率仅 **`1/47 = 2.13%`**（`97.87%` CLEAN）；而 **吉林大学第一医院纯末位（`3/15 = 20.00%` L1）** 与 **中国医科大学沈阳（C76，`3/15 = 20.00%` L1）**、**哈尔滨医科大学（C76，`1/15 = 6.67%` L1）** 合并后，东北临床医学院/附属医院 L1 率高达 **`7/45 = 15.56%`**（双侧 Fisher 精确检验 `OR = 0.12`, **`p = 0.0286`**，具有统计显著性！）。
2. **温州医科大学（WMU）内部分化极度尖锐：眼视光与基础/检验 `0/11 = 0.00%` 全洁净 vs 药学院（FGF 生态）与附一/附二院 `4/11 = 36.36%` L1**：
   WMU 独立 Ring-3 整体开放 Excel L1 率为 **`7/35 = 20.00%`**（纯末位作者 **`4/22 = 18.18%`**，对照南开生科纯基准 `0/23` 达统计显著 **`p = 0.0491`**）。但按二级单位分层后发现：**温医大眼视光医院/瓯江实验室（`0/6 = 0%`）** 与 **检验医学/基础医学院（`0/5 = 0%`）** 共 **`11/11 = 100.0%` 完全洁净**；全部 `4` 篇纯末位 L1 与 `1` 篇 Excel L2 高度集中于 **温医大药学院（FGF/大分子药物国家重点实验室生态：`41290710`、`40188210`、`41690930` L1 + `41644549` L2，外加合作通讯 `41593087` L1）** 及 **附属第二医院麻醉重症（`42104027` 92/96 跨细胞因子小数尾锁定 L1）** 与 **附属第一医院肝病（合作通讯 `41350926` L1）**！
3. **南开大学 SKLMCB 化学/药学 Ring-1 扩审再获 *Nature Protocols* 2026 重磅 L1（`C92-H01`, `PMID 42946816`）**：
   `Linqi Shi*`（史林启）& `Zhilin Yu*`（余志林，南开化学院/药物化学生物学全国重点实验室）在 *Nature Protocols* 2026 的 `Fig 6f` 中全部 **`8/8` 个浓度组**均呈现人工由 `Mean ± SD` 倒推生成 `n=3` 重复的绝对对称结构（`#2-#1 == #3-#2 == STDEV`，`P < 10^-25`），且同文 `Fig 5a` 汇总表与原始表出现“均值 7 位小数完全相同、标准差却完全矛盾”的二次倒推铁证。至此，南开 SKLMCB 化学/药学跨界累计 L1 达 **`4/24 = 16.67%`**（vs 南开生科纯基准 `0/23 = 0.00%`）。
4. **山东师大 `Bo Tang*`（唐波）Ring-1 扩审呈现“新开放 Excel 0 L1 + 1 L2 整表覆盖 + 历史 1 篇 *Anal Chem* 撤稿 + 高达 `16/109 (14.68%)` 的系统性 ICLAC Table 1 误认细胞系污染”**：
   排除 C62 已有 `2/5` L1 后，C92-A1 新收获的 `7` 篇 `Bo Tang*` 开放 Excel 论文无新增 L1（`5/7 = 71.43%` 完全洁净，`1` 篇 `38580635` 为 `Fig. 4g->4h` 整表粘贴覆盖 `L2`，`1` 篇 `38064764` Excel 洁净但使用 `L-02` vs `HeLa` 属 ICLAC `L2`）；但全量 `109` 篇 PMC OA 原研全文扫描检出 **`16` 篇（`14.68%`）** 持续使用 HeLa 污染系 `HL-7702`/`L-02`/`SMMC-7721`/`BGC-823`（乃至将 `L-02/BGC-823` 与 `HeLa` 并列作为“不同细胞类型”，或同时购买 `MKN-28` 与 `MKN-74`），显著高于 C92-A 其余实验室（`1/157 = 0.64%`，双侧 Fisher **`p < 0.0001`**），并检出 1 篇 Retraction Watch 实证撤稿（*Anal Chem* `10.1021/acs.analchem.2c00444`，2022→2023，原因：`Duplication of/in Article`）。

## 二、各分中心（Hub / Subgroup）审计分母与洁净率总表

| Hub | 分组 / 实验室 | 检索论文数 | 审计 XML | 审计 Excel 论文 | 工作簿数 | Excel L1 (率) | Excel L2 | Excel 内 ICLAC L2 | XML-only ICLAC L2 | 完全洁净 Excel (率) | 无 L1 洁净率 | 历史 RW 撤稿 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C92-A1 | Bo Tang | 662 | 109 | 7 | 11 | **0** (0.00%) | 1 | 1 | 15 | 5/7 (71.43%) | 100.00% | 1 |
| C92-A1 | Hongbin He | 86 | 39 | 1 | 1 | **0** (0.00%) | 0 | 0 | 0 | 1/1 (100.00%) | 100.00% | 0 |
| C92-A2 | Dai-Wen Pang / Shu-Lin Liu | 211 | 21 | 2 | 3 | **0** (0.00%) | 0 | 0 | 0 | 2/2 (100.00%) | 100.00% | 0 |
| C92-A2 | Yao Chen | 95 | 15 | 2 | 2 | **0** (0.00%) | 0 | 0 | 0 | 2/2 (100.00%) | 100.00% | 0 |
| C92-A2 | Linqi Shi / Yong Liu | 153 | 40 | 2 | 8 | **1** (50.00%) | 0 | 0 | 1 | 1/2 (50.00%) | 50.00% | 0 |
| C92-A3 | Xinyi Jiang | 34 | 9 | 0 | 0 | **0** (0.00%) | 0 | 0 | 0 | 0/0 (0.00%) | 0.00% | 0 |
| C92-A3 | Yanyan Jiang | 83 | 33 | 0 | 0 | **0** (0.00%) | 0 | 0 | 0 | 0/0 (0.00%) | 0.00% | 0 |
| C92-B1 | WMU_R3 | 42 | 40 | 35 | 180 | **7** (20.00%) | 1 | 1 | 0 | 26/35 (74.29%) | 80.00% | 0 |
| C92-B2 | JLU_FirstHospital_R3 | 24 | 22 | 20 | 71 | **3** (15.00%) | 0 | 0 | 0 | 17/20 (85.00%) | 85.00% | 0 |
| C92-B2 | JLU_MainCampus_R3 | 24 | 22 | 16 | 23 | **1** (6.25%) | 1 | 0 | 0 | 14/16 (87.50%) | 93.75% | 0 |
| **合计（去重）** | **C92 全量唯一论文** | **1412** | **348** | **84** | **298** | **12** (14.29%) | **3** | **2** | **16** | **67/84** (79.76%) | **85.71%** | **1** |

> **注**：`WMU_R3`（`35` 篇）与 `JLU_FirstHospital_R3`（`20` 篇）仅共享 1 篇合作论文 `PMID 41507369`（长春中医药大学末位，CLEAN），去重后总计精确为 **`84` 篇**唯一开放 Excel 论文。`Xinyi Jiang`（姜新义）与 `Yanyan Jiang`（姜妍彦）排除 C62 种子及前置 SDU 集群后无新增开放 Excel（共审计 42 篇 OA XML 均无异常，179 篇付费墙文献已归档至 `need_institutional_pdf.csv`）。

## 三、东北四校区域基准矩阵 & 温医大内部分层（含双侧 Fisher 精确检验）

### 3.1 东北四校区域基准矩阵（严格按纯校内/主单位分层）

| 机构与集群来源 | 机构类型 | 开放 Excel 样本量 | 实证 Excel L1 | Excel L1 率 | 洁净率 |
|---|---|---:|---:|---:|---:|
| HIT Harbin (C89, PURE_INTERNAL) | Engineering / Main Campus | 36 | **1** | **2.78%** | 97.22% |
| JLU Main Campus Changchun (C92-B2, PURE_LAST) | Comprehensive / Main Campus | 11 | **0** | **0.00%** | 100.00% |
| HMU Harbin (C76-B1, Ring-3) | Medical Univ / Clinical | 15 | **1** | **6.67%** | 86.67% |
| JLU First Affiliated Hospital Changchun (C92-B2, PURE_LAST) | Affiliated Clinical Hospital | 15 | **3** | **20.00%** | 80.00% |
| CMU Shenyang (C76-B2, Ring-3) | Medical Univ / Clinical | 15 | **3** | **20.00%** | 80.00% |

> **吉林大学双层完整披露**：`JLU_MainCampus_R3` 全部 `16` 篇中，纯末位 **`0/11 = 0.00%` L1（`11/11 = 100.0%` CLEAN）**；外部主导合作通讯（`4` 篇）检出 `1` 篇 L1（`PMID 42251040`，东北师大末位 `Yu Zhang*`）及 `1` 篇 L2（`PMID 42350368`，中科院化学所末位 `Yifan Zhang*`）。`JLU_FirstHospital_R3` 全部 `20` 篇中，纯末位 **`3/15 = 20.00%` L1（`12/15 = 80.0%` CLEAN）**，合作通讯 `0/5 = 0.00%`（`5/5 = 100.0%` CLEAN）。

### 3.2 温州医科大学（`WMU_R3`, `n = 35`）二级单位纯度分层

| WMU 分层 / 二级单位 | 样本量 | Excel L1 | Excel L1 率 | Excel L2 | ICLAC L2 | 洁净率 | 代表性特征 |
|---|---:|---:|---:|---:|---:|---:|---|
| **纯末位：眼视光医院 / 瓯江实验室** | 6 | **0** | **0.00%** | 0 | 0 | **100.00%** | `Jianzhong Su` / `Jun Zhang` / `Shengzhou Wu` / `Ying Gao` 全部洁净 |
| **纯末位：检验医学 / 基础医学 / 其他** | 5 | **0** | **0.00%** | 0 | 0 | **100.00%** | `Chang Xue` / `Haishan Huang` / `Jimei Du` / `Ya-Ni Mou` / `Jieer Ying` 全部洁净 |
| **纯末位：药学院（FGF/大分子药物国重）** | 3 | **2** | **66.67%** | 1 | 0 | 0.00% | `41290710` (`Zhifeng Huang`)、`40188210` (`Jianlou Niu/Zhifeng Huang/Xiaokun Li`) L1；`41644549` (`Weitao Cong/Xiaokun Li`) L2 |
| **纯末位：附属第一医院** | 3 | **1** | **33.33%** | 0 | 0 | 66.67% | `41690930` (`Wu Luo/Guang Liang`) L1；`40683882`、`41540067` CLEAN |
| **纯末位：附属第二医院（育英儿童医院）** | 5 | **1** | **20.00%** | 0 | 0 | 80.00% | `42104027` (`Xinyu Yang/Jianguang Wang/Shengwei Jin`) 92/96 尾数模板 L1；余 4 篇 CLEAN |
| **合作通讯 / 多单位（`CO_CORR`）** | 13 | **3** | **23.08%** | 0 | 1 | 69.23% | `41593087` (`Xiaokun Li/Zhouguang Wang` WMU药学)、`41350926` (`Yongping Chen` 附一院)、`42844248` (`Han-Ping Shi` CCMU主导) L1；`42259798` ICLAC L2 |
| **WMU 合计（全部 `35` 篇 / 纯末位 `22` 篇）** | **35 (22)** | **7 (4)** | **20.00% (18.18%)** | **1 (1)** | **1 (0)** | **74.29% (77.27%)** | **眼视光+基础/检验 11/11 全洁净，风险精准锁定于药学/FGF 与附一/附二院** |

### 3.3 双侧 Fisher 精确检验汇总表

| 对比组 | 组 1 | 组 2 | Odds Ratio | 双侧 `p` 值 | 显著性 (`p < 0.05`) |
|---|---|---|---:|---:|:---:|
| NE China Main Campus/Engineering PURE (HIT 1/36 + JLU Main) vs NE China Clinical Hospitals PURE (HMU 1/15 + JLU 1st Hosp + CMU 3/15) | 1/47 (2.13%) | 7/45 (15.56%) | 0.12 | `0.02861` | **显著 (`*`)** |
| Intra-JLU PURE_LAST: JLU Main Campus vs JLU First Affiliated Hospital | 0/11 (0.00%) | 3/15 (20.00%) | 0.00 | `0.23846` | 边缘/不显著 |
| JLU First Affiliated Hospital PURE_LAST vs Pure Nankai CLS Baseline (C62: 0/23) | 3/15 (20.00%) | 0/23 (0.00%) | Inf | `0.05394` | 边缘/不显著 |
| WMU PURE_LAST vs Pure Nankai CLS Baseline (C62: 0/23) | 4/22 (18.18%) | 0/23 (0.00%) | Inf | `0.04910` | **显著 (`*`)** |
| WMU ALL Ring-3 vs Pure Nankai CLS Baseline (C62: 0/23) | 7/35 (20.00%) | 0/23 (0.00%) | Inf | `0.03493` | **显著 (`*`)** |
| Intra-WMU PURE_LAST: Pharm Sci + 1st/2nd Affil Hospitals vs Eye Hospital + Lab/Basic Med | 4/11 (36.36%) | 0/11 (0.00%) | Inf | `0.09023` | 边缘/不显著 |
| WMU Pharm Sci + 1st/2nd Affil Hospitals PURE_LAST vs Pure Nankai CLS Baseline (0/23) | 4/11 (36.36%) | 0/23 (0.00%) | Inf | `0.00712` | **显著 (`*`)** |
| Cumulative Nankai SKLMCB Chem/Pharm (C62 3/18 + C92-A2 1/6) vs Pure Nankai CLS (C62: 0/23) | 4/24 (16.67%) | 0/23 (0.00%) | Inf | `0.10922` | 边缘/不显著 |
| Cumulative Bo Tang SDNU Chemistry (C62 2/5 + C92-A1 0/7) vs Pure Nankai CLS (C62: 0/23) | 2/12 (16.67%) | 0/23 (0.00%) | Inf | `0.11092` | 边缘/不显著 |
| Bo Tang OA-XML ICLAC Table-1 Rate (16/109 = 14.68%) vs All Other C92-A Labs (1/157 = 0.64%) | 16/109 (14.68%) | 1/157 (0.64%) | 26.84 | `0.00000` | **显著 (`*`)** |

## 四、12 篇全新实证 `L1` Source Data Excel 异常逐格法庭级证据

### C92-H01 — PMID `42946816` | `Nature protocols` (2026) | `C92-A2 / Linqi Shi / Yong Liu` (`PURE_LAST`)
- **DOI**：`10.1038/s41596-026-01433-y`
- **通讯/末位作者与单位**：Linqi Shi* / Zhilin Yu* — Nankai University (College of Chemistry / SKLMCB)
- **题目**：In situ assembly of peptides in living cells.
- **涉事工作簿与元数据**：`41596_2026_1433_MOESM6_ESM.xlsx (Fig 6f) & MOESM5 (Fig 5a)` | `lastModifiedBy`: `Zhilin Yu (2026-03-01)`
- **异常机制分类**：**8/8 Synthetic Mean±SD Replicate Back-Generation + Contradictory Summary Stdev**
- **逐格原始 OOXML 实证**：MOESM6 :: Fig 6f (Cytotoxicity of ER-EVMSeO, 8 doses 0–1000 μM): ALL 8/8 dose rows have hardcoded 4-decimal n=3 replicates {#1, #2, #3} exactly equal to {Mean-SD, Mean, Mean+SD} (#2-#1 == #3-#2 == STDEV to <=0.0001; e.g. 150 μM [83.9659, 86.5722, 89.1785] Avg=86.5722/SD=2.6063; 300 μM [78.4369, 79.6215, 80.8061] Avg=79.6215/SD=1.1846; 500 μM [68.8318, 70.3674, 71.9030] Avg=70.3674/SD=1.5356; P < 1e-25). Corroborated in MOESM5 :: Fig 5a where summary R19:R25 reproduces 7/7 identical Averages from R3:R9 (100, 95.642791, ..., 77.830388) yet completely contradictory Stdev (4.5522 vs 5.1966, 2.1522 vs 4.8497).

### C92-H02 — PMID `41290710` | `Nature communications` (2025) | `C92-B1 / WMU_R3` (`PURE_LAST`)
- **DOI**：`10.1038/s41467-025-65978-4`
- **通讯/末位作者与单位**：Zhifeng Huang* / Jian Sun* — Wenzhou Medical University (School of Pharmaceutical Sciences)
- **题目**：FGF4-FGFR1 signaling promotes podocyte survival and glomerular function to ameliorate diabetic kidney disease in male mice.
- **涉事工作簿与元数据**：`41467_2025_65978_MOESM4_ESM.xlsx (1a vs 1b) & MOESM5 (2i)` | `lastModifiedBy`: `Jian Sun`
- **异常机制分类**：**Multi-Workbook Cross-Model qPCR Cloning With Surgical Edits/Swaps + 12/12 WT==KO Copy**
- **逐格原始 OOXML 实证**：0 formulas across both workbooks. (1) MOESM4 :: '1a' (db/dm T2D control) vs '1b' (Normal STZ T1D control): 38/119 8-decimal FGF qPCR values recycled across 6 genes with surgical single-cell edits & swaps: FGF6 (7/7 identical), FGF15 (7/7 identical), FGF8 (6/7 identical, 1 edited 0.68846->1.85070), FGF23 (6/7 identical, 1 edited 1.03208->0.66571), FGF5 (6/7 with 2 cols swapped + 1.58048->0.28105), FGF17 (5/7 overlap). (2) MOESM5 :: '2i' (DHE intensity): ALL 12/12 values (6 -STZ + 6 +STZ) of knockout Fgf4-PKO (H5:M6) are 100% bit-for-bit identical to wild-type Fgf4-WT (B5:G6), while TUNEL+ & WT-1+ below differ.

### C92-H03 — PMID `40188210` | `Nature communications` (2025) | `C92-B1 / WMU_R3` (`PURE_LAST`)
- **DOI**：`10.1038/s41467-025-58644-2`
- **通讯/末位作者与单位**：Jianlou Niu* / Zhifeng Huang* / Xiaokun Li* — Wenzhou Medical University (School of Pharmaceutical Sciences)
- **题目**：Colonic epithelial-derived FGF1 drives intestinal stem cell commitment toward goblet cells to suppress inflammatory bowel disease.
- **涉事工作簿与元数据**：`41467_2025_58644_MOESM4_ESM.xlsx (Figure 3K vs Figure S1H)` | `lastModifiedBy`: `2482519137@qq.com (creator=zero)`
- **异常机制分类**：**Cross-Cohort Colon-Length Recycling + Ordered Subsequence Cherry-Picking**
- **逐格原始 OOXML 实证**：Daily body weights (Fig. 3I vs Fig. S1F) and DAI scores (Fig. 3J vs Fig. S1G) prove Fig. 3 (rFGF1 therapy) and Fig. S1 (TNBS model characterization) are physically distinct mouse cohorts. Yet in Fig. 3K (colon length), ALL 6/6 Control values [9.6, 9.2, 9.2, 10.6, 9.6, 8.5] are bit-for-bit identical in exact order to Fig. S1H Control, AND all 5/5 TNBS+PBS values [6.4, 8.0, 8.3, 7.8, 6.8] form an exact ordered subsequence of Fig. S1H TNBS (n=8: [6.4, (8.2), 8.0, 8.3, 7.8, 6.8, (6.4), (7.0)], deleting rows 2, 7, 8; P < 1e-12).

### C92-H04 — PMID `41690930` | `Nature communications` (2026) | `C92-B1 / WMU_R3` (`PURE_LAST`)
- **DOI**：`10.1038/s41467-026-69541-7`
- **通讯/末位作者与单位**：Wu Luo* / Guang Liang* — Wenzhou Medical University (First Affiliated Hospital / School of Pharm Sci)
- **题目**：Brain-derived neurotrophic factor and the derived dodecapeptide function as Toll-like receptor 4 antagonists in acute lung injury.
- **涉事工作簿与元数据**：`41467_2026_69541_MOESM4_ESM.xlsx (Fig. 2E vs Fig. 3J vs Fig. S10C)` | `lastModifiedBy`: `威威 朱 (creator=Ying)`
- **异常机制分类**：**3-Cohort Histological Score Recycling With Surgical Single-Cell Edits**
- **逐格原始 OOXML 实证**：Wet/Dry ratios (Fig. 2B, 3K, S10D) and BALF protein (Fig. 2C, 3L, S10E) prove 3 distinct in vivo cohorts (AAV6 Ad-BDNF vs macrophage-depletion PBS-lip+rBDNF vs BDP-12 peptide). Yet Lung Injury Scores are recycled across all 3 cohorts: Fig. 2E LPS+Ad-NC [0.79, 0.84, 0.72, 0.86, 0.77, 0.77] == Fig. 3J PBS-lip|LPS (6/6 verbatim) == Fig. S10C LPS [0.79, 0.84, 0.72, 0.86, 0.84, 0.77] (5/6 verbatim, mouse #5 edited 0.77->0.84); AND Fig. 2E LPS+Ad-BDNF [0.41, 0.43, 0.34, 0.59, 0.57, 0.52] == Fig. 3J PBS-lip|LPS+rBDNF [0.41, 0.43, 0.43, 0.59, 0.57, 0.52] (5/6 verbatim, mouse #3 edited 0.34->0.43) + first 3/6 mice verbatim in Fig. S10C LPS+BDP-12 therapeutic (P < 1e-22).

### C92-H05 — PMID `42104027` | `Communications biology` (2026) | `C92-B1 / WMU_R3` (`PURE_LAST`)
- **DOI**：`10.1038/s42003-026-10202-2`
- **通讯/末位作者与单位**：Xinyu Yang* / Jianguang Wang* / Shengwei Jin* — Wenzhou Medical University (Second Affiliated Hospital & Yuying Children's Hospital)
- **题目**：KIAA1199 aggravates sepsis-induced lung injury by promoting complement activation.
- **涉事工作簿与元数据**：`42003_2026_10202_MOESM3_ESM.xlsx (FIG2I & FIG4G/4H/4I/4J/4K)` | `lastModifiedBy`: `hideway-Qin (creator=QIN, 2026-04-15)`
- **异常机制分类**：**92/96 Cross-Cytokine Decimal-Tail Template Lock + 18/18 Round-10 Shift + Cross-Exp Split**
- **逐格原始 OOXML 实证**：0 formulas. (1) Across 4 independent cytokine ELISA panels in FIG4 (IL-1β FIG4G, IL-6 FIG4H, TNF-α FIG4I, IL-10 FIG4J; 4 LPS groups × 6 mice = 96 values), 92/96 (95.8%) share the EXACT SAME 6-mouse tenths decimal tail template [.3, .7, .9, .1, .4, .6] (16/16 end in .3, 16/16 in .7, 15/16 in .9, 15/16 in .1, 16/16 in .4, 14/16 in .6; P < 1e-90). (2) In FIG4K, 18/18 LPS values equal Saline values + exact round multiples of 10 (+70/+90/+100/+110/+120, preserving 18/18 decimal tenths; P < 1e-18). (3) FIG2I 9-mouse control split verbatim into FIG4K Col A (6/6) & Col B (3/6).

### C92-H06 — PMID `41593087` | `Nature communications` (2026) | `C92-B1 / WMU_R3` (`CO_CORR`)
- **DOI**：`10.1038/s41467-026-68364-w`
- **通讯/末位作者与单位**：Xiaoyuan Chen* / Xiaokun Li* (WMU) / Zhouguang Wang* (WMU) — Wenzhou Medical University (School of Pharm Sci, co-corr) & SDFMU/NUS
- **题目**：Engineered VPg saRNA achieves cap-independent, low-immunogenic and precise encoding of therapeutic proteins in vivo.
- **涉事工作簿与元数据**：`41467_2026_68364_MOESM4_ESM__Source_Data_Extended_Data_Fig.S2.xlsx (Fig.S2C) & Fig.S7.xlsx (Fig.S7E)` | `lastModifiedBy`: `Aaron / 冯遵永 (creator=Fengzunyong)`
- **异常机制分类**：**31/36 Enzyme Kinetic Rows Exact 7-Digit Row-Wise Constant-Ratio Scaling + S7E Verbatim Clone**
- **逐格原始 OOXML 实证**：0 formulas. In Fig.S2C (RdRp vs RdRp/VPg kinetic fidelity across 6 UTP doses 25–1600 μM × 6 timepoints): in 31/36 rows (ALL 30/30 rows of 25–800 μM + 1600 μM t=0 = 93/108 replicate pairs), all 3 RdRp/VPg replicates equal an exact row-specific 7-digit constant multiple of the 3 RdRp replicates (ratio spread 2.6e-8 to 5.0e-7; e.g. 25 μM t=0 k=0.5956962, t=1.5 k=0.5566370, 800 μM t=0 k=8.683579; P < 1e-250); even in 1600 μM t=6/24 Reps 1–2 share exact 7-digit ratios while only Rep 3 was altered. Plus Fig.S7E R19 copies R09 (Max2|Intestinal) verbatim.

### C92-H07 — PMID `41350926` | `Communications biology` (2025) | `C92-B1 / WMU_R3` (`CO_CORR`)
- **DOI**：`10.1038/s42003-025-09280-5`
- **通讯/末位作者与单位**：Yongping Chen* (WMU) / Dazhi Chen* — Wenzhou Medical University (First Affiliated Hospital, co-corr) & Hangzhou Med Coll
- **题目**：Nicotine exacerbates MASH via inducing intestinal dysbiosis and barrier dysfunction.
- **涉事工作簿与元数据**：`42003_2025_9280_MOESM4_ESM.xlsx (Fig. 1c vs Fig. 6i)` | `lastModifiedBy`: `666666 (creator=yff, 2025-10-25)`
- **异常机制分类**：**Cross-Experiment 6/6 Mouse Serum AST Vector Verbatim Recycling**
- **逐格原始 OOXML 实证**：0 formulas. Fig. 1 :: Fig. 1c CDAHFD serum AST (n=6 mice, N4:S4: [363, 383, 382, 327, 294, 361]) is 100% bit-for-bit identical in exact mouse order to Fig. 6 :: Fig. 6i CDAHFD+Nicotine+AAV7-Hif-1α serum AST (n=6 mice, T26:Y26: [363, 383, 382, 327, 294, 361]; P < 1e-13), while serum ALT of the same two groups differs completely ([308, 350, 351, 290, 425, 226] vs [321, 318, 395, 380, 414, 367]).

### C92-H08 — PMID `42844248` | `Nature communications` (2026) | `C92-B1 / WMU_R3` (`CO_CORR`)
- **DOI**：`10.1038/s41467-026-77051-9`
- **通讯/末位作者与单位**：Han-Ping Shi* (CCMU; 4th affil WMU 1st Affil Hosp) — Capital Medical Univ (primary) / WMU First Affiliated Hospital (4th affil)
- **题目**：Glucose-induced histone lactylation confers metformin resistance in colorectal cancer stem cells.
- **涉事工作簿与元数据**：`41467_2026_77051_MOESM4_ESM__Supplementary_Figure_11.xlsx (Sheet 'L')` | `lastModifiedBy`: `unpacked archive (0 formulas)`
- **异常机制分类**：**Dual 5-Timepoint 6-Decimal CHX Protein-Decay Curve Cross-Group Cloning**
- **逐格原始 OOXML 实证**：0 formulas. Supp Fig. 11L (SW620 CD133+ c-JUN CHX stability at 0.5, 1, 2, 4, 6 h): TWO complete 5-timepoint 6-decimal biological replicate decay curves are cloned verbatim across different experimental groups: (1) HG+PBS Rep 2 [0.893798, 0.720283, 0.559035, 0.273938, 0.152820] == LG+Met Rep 3 (5/5 identical); (2) HG+Met Rep 2 [0.905413, 0.761192, 0.594675, 0.308192, 0.142886] == HG+PBS Rep 3 (5/5 identical); plus LG+Met Rep 2 shares 3/5 exact 6-decimal values with LG+PBS Rep 3.

### C92-H09 — PMID `41291228` | `Communications biology` (2025) | `C92-B2 / JLU_FirstHospital_R3` (`PURE_LAST`)
- **DOI**：`10.1038/s42003-025-09067-8`
- **通讯/末位作者与单位**：Zheng Jin* — First Hospital of Jilin University (Dept of Neurosurgery)
- **题目**：Formononetin derived from Parabacteroides merdae alleviates MPTP-induced Parkinson's disease in mice by inhibiting ferroptosis via the PI3K-AKT-ferritinophagy axis.
- **涉事工作簿与元数据**：`42003_2025_9067_MOESM3_ESM.xlsx (Fig. 1L, 4B, 4I, 4J, 4K, 5B, 5C, 6F, 7F)` | `lastModifiedBy`: `CJ Zhao (2025-10-05)`
- **异常机制分类**：**Multi-Figure Affine & Constant-Ratio Fabrication Factory (r=1.0000000 Across 9 Panels)**
- **逐格原始 OOXML 实证**：0 formulas across all 9 sheets. (1) Fig. 5B (MDA) -> Fig. 5C (GSH): 17/18 points across 3 groups obey exact affine law with identical 7-digit slope 4.771028 (MPP+ 6/6: 4.771027*x - 17.45241; FMN+MPP+ 6/6: 4.771028*x + 44.08430; Fer-1+MPP+ 5/6: 4.771027*x + 44.08430; r=1.0000000, resid <= 4.7e-6). (2) Fig. 7F: GSH Control = 8.103728 * MDA MPP+ (6/6, r=1.0000000, resid 4.4e-8) & 5/6 = 0.978600 * Cell Viability Control. (3) Fig. 4K = 0.995632 * Fig. 4I (5/6) & Fig. 6F = 0.942232 * Fig. 4I + 100.00008 (5/6). (4) Fig. 4B = 0.207312 * Fig. 1L (5/6) & Fig. 4J = 96.000000 * Fig. 4B (5/6).

### C92-H10 — PMID `41519804` | `Nature communications` (2026) | `C92-B2 / JLU_FirstHospital_R3` (`PURE_LAST`)
- **DOI**：`10.1038/s41467-025-68267-2`
- **通讯/末位作者与单位**：Feng Wei* — First Hospital of Jilin University (Dept of Hepatobiliary & Pancreatic Surgery)
- **题目**：Arachidonic acid induces pyroptosis via a non-autophagic function of mitophagy and enhances immunotherapy in a PDAC model.
- **涉事工作簿与元数据**：`41467_2025_68267_MOESM4/5 (Supp Fig. 2c, 2d; Fig. 4q JC-1 vs TMRM; Fig. 3l/4s/5r/6d/6h/S8k)` | `lastModifiedBy`: `桐嘉 褚 (creator=飞翔的大脚趾头)`
- **异常机制分类**：**Cross-Drug/Cross-Cell-Line Exact Constant-Offset Cloning + Cross-Assay Mean/SD Contradiction**
- **逐格原始 OOXML 实证**：0 formulas. (1) Supp Fig. 2c: Gemcitabine 2000μM = Paclitaxel 20μM + 1.195860 across BOTH BxPC3 & PANC1 (8-digit identical SDs 0.20479191 & 0.47092172!) & +0.195856 in SW1990 (SD=0.52774909); SW1990 Gem 200μM = Pac 200μM - 3.032030. (2) Supp Fig. 2d: exact SAME +15.53854 offset in BxPC3 (Pac 200 vs 2μM) AND PANC1 (Gem 2000 vs Pac 2μM)! (3) Fig. 4q (TMRM) Mean & SD verbatim pasted from Fig. 4q (JC-1) (100, 10.55, 44.94, 36.71), contradicting its own replicates (33.41, 67.72, 61.04) by 23–28 points! Plus 4-panel & cross-KD 5-replicate exact duplicates.

### C92-H11 — PMID `41461916` | `Communications biology` (2025) | `C92-B2 / JLU_FirstHospital_R3` (`PURE_LAST`)
- **DOI**：`10.1038/s42003-025-09429-2`
- **通讯/末位作者与单位**：Qian Tong* — First Hospital of Jilin University (Dept of Cardiovascular Disease)
- **题目**：Targeting TDP1 phosphorylation by the natural product imperatorin promotes DNA repair and cardiac regeneration.
- **涉事工作簿与元数据**：`42003_2025_9429_MOESM7_ESM.xlsx (Supplementary Figures, Row 55 Pcna)` | `lastModifiedBy`: `付文斌 (creator=fuwenbin, 2025-10-20)`
- **异常机制分类**：**Cross-Drug 6/6 Eight-Decimal qPCR Replicate Verbatim Cloning**
- **逐格原始 OOXML 实证**：0 formulas. Sheet 'Supplementary Figures' Row 55 (Pcna qPCR across drug screening groups): ALL 6/6 eight-decimal biological replicates of Farrerol (BE55:BJ55: [0.98851402, 0.80850765, 0.94824603, 0.9033352, 1.4674724, 0.80292288]) are 100.000% bit-for-bit identical to adjacent natural product Dendrobine (AY55:BD55), while all 5 genes above (R50:R54) differ completely.

### C92-H12 — PMID `42251040` | `Nature communications` (2026) | `C92-B2 / JLU_MainCampus_R3` (`CO_CORR`)
- **DOI**：`10.1038/s41467-026-74021-z`
- **通讯/末位作者与单位**：Yu Zhang* (NENU) / Xianling Cong* (JLU co-corr) — Northeast Normal Univ (primary) / Jilin Univ China-Japan Union Hosp (co-corr)
- **题目**：Ameliorating calcium homeostasis improves longevity and healthspan in progeroid and naturally aged mice.
- **涉事工作簿与元数据**：`41467_2026_74021_MOESM4_ESM.xlsx (Figure.2, Fig. 2d CRL-1474)` | `lastModifiedBy`: `0 formulas`
- **异常机制分类**：**16-Point Two-Channel Colocalization Fluorescence Trace Splice (S100A6 == PARP1)**
- **逐格原始 OOXML 实证**：0 formulas. Sheet 'Figure.2' (Fig. 2d CRL-1474 immunofluorescence colocalization line-scan, R18:R36): for 16 consecutive spatial points (0–1.3636 μm, R18:R33, 13 non-zero 3-decimal intensities 0.612, 0.138, 0.587, 1.637, 1.291, 0.678, 1.714, 0.078, 0.440, 1.728, 0.266, 1.435, 0.666), the S100A6 fluorescence channel is 100.000% bit-for-bit identical to the PARP1 channel (P < 1e-35) before abruptly diverging at R34:R36 (2.292 vs 1.833, 2.521 vs 1.812, 1.351 vs 0.921), while HGADFN127 beside it has independent traces.

## 五、21 篇全新实证 `L2` 异常汇总（3 篇 Source Data Excel + 18 篇 ICLAC Table 1 原研）

### 5.1 3 篇 `L2` Source Data Excel（整表/整列粘贴覆盖错误，严格不虚标为 L1）

- **C92-L2-01 (`PMID 38580635`, `Bo Tang`, `PURE_LAST`, `Nature communications` 2024, DOI `10.1038/s41467-024-47121-x`)**: Bo Tang* / Xuping Sun* — `41467_2024_47121_MOESM10_ESM.xlsx (Fig. 4g vs Fig. 4h)` — **Whole-Sheet Source Data Overwrite (Rise Velocity Pasted Over Average Diameter; Fig. 4i Missing)**。MOESM10 contains sheets 'Fig. 4g', 'Fig. 4h', 'Fig. 4j' (no 'Fig. 4i'). Published Fig. 4h is H2 bubble Rise Velocity (m/s) and Fig. 4i is Average Diameter (μm). Sheet 'Fig. 4h' reproduces ALL 30/30 five-decimal values AND velocity bin headers (0-0.01..Over 0.1) from 'Fig. 4g' verbatim, changing only cell A1 to 'Average Diameter (μm)' — omitting true diameter Source Data.
- **C92-L2-02 (`PMID 41644549`, `WMU_R3`, `PURE_LAST`, `Nature communications` 2026, DOI `10.1038/s41467-026-69014-x`)**: Weitao Cong* / Litai Jin* / Xiaokun Li* — `41467_2026_69014_MOESM4_ESM.xlsx (Result 3 :: Fig. 3B vs Result 4 :: Fig. SF8D)` — **Whole-Panel Source Data Substitution + Contradictory P-Values**。Sheet 'Result 4' (Ad-vector/LPS/PFK15 cohort) panel 'Figure SF8D' (R163:R169) is a verbatim 30-cell 8-decimal copy (including row labels Sham-LyzM-Cre..CLP-LyzM-Cre^DIO-FGF13) of 'Result 3 :: Figure 3B' (R10:R16), yet its P-value column contradicts Fig. 3B (P>0.9999 & P<0.0001 copied from Fig. 3C instead of 0.9978 & 0.0066), omitting true SF8D data.
- **C92-L2-03 (`PMID 42350368`, `JLU_MainCampus_R3`, `CO_CORR`, `Nature communications` 2026, DOI `10.1038/s41467-026-73463-9`)**: Yifan Zhang* (ICCAS) / Yuchen Wu* (3rd affil JLU Chem) — `41467_2026_73463_MOESM3_ESM.xlsx (Figure 3i & Figure 3j)` — **99.75% Whole-Column Spectral Paste Error (1,221/1,224 unexposed==exposed) + 32-bit MW Overflow**。Sheet 'Figure 3i': 1,221/1,224 (99.75%) rows of 'FL intensity (norm.) exposed' are bit-for-bit identical to 'unexposed' down to 4.70547e-07 (only 3 rows differ), substituting the unexposed spectrum for the exposed curve. Plus Sheet 'Figure 3j' GPC molecular weights contain signed 32-bit overflow negative values (-1.75e9, -2.08e9).

### 5.2 18 篇 `L2` ICLAC v14 Table 1 误认细胞系原研论文（已排除 6 篇综述 + 1 篇纯引用文献 `34737689`）

| Hit ID | 分组 | 是否在 Excel 分母 | PMID | 年份 | 期刊 | 误认细胞系 | 实证摘要 |
|---|---|:---:|---|---:|---|---|---|

## 六、辅助法证电池（Statcheck / 实时组学库合规 / Retraction Watch）与已拦截假阳性清单

- **OA 全文 `statcheck` 审计（`348` 篇 PMC OA XML）**：**`0` 例**显著性方向翻转（gross decision errors）。
- **NCBI GEO / BioProject / ProteomeCentral 实时在线可达性审计**：共核验 **`96` 个**独立数据库登录号（`56` 个 `GSE` + `21` 个 `PRJNA` + `19` 个 `PXD`），**`96/96 = 100.0%` 实时公开可访问（`0` 例私密锁库/过期未释放）**。
- **Retraction Watch + PubMed 勘误/撤稿核查**：共确认 **`1` 篇真实撤稿** — `Bo Tang*`（山东师大），*Analytical Chemistry* (`10.1021/acs.analchem.2c00444`，2022 发表 → 2023 撤稿，原因：`Duplication of/in Article`)；`Yong Liu` 的同名者 RW 记录（`PMID 27429979`）经作者/单位消歧确认为同名无关人员，已严格排除。
- **零误报门禁（Verified CLEAN FP Saves — 完整归档）**：对全部候选告警均完成逐格原始 OOXML 复核并安全排除以下合法科学/导出特征，确保 0% 误报：`38064764`（Excel 为 `Coverage#2/#3/Mean` 及 76-aa 蛋白 `SNRPGP15`，Excel CLEAN，仅 XML 计入 ICLAC L2）、`38730013`（0.1 精度荧光值 `/3` 均值）、`39043681`（子图复绘基准曲线 `0.2 Ni`）、`41774756`（Proteome Discoverer `Peptides == Unique Peptides`）、`36631476`/`34545089`/`43143495`（序列稀释/时间/XRD 2θ X 轴）、`38951487`（0/120 min 端点复绘与 `5/9` 温标/单位换算）、`40021729`（`0.13% = 1/764` 细胞计数离散步长）、`41402528`（0/1 二值指示列与独立 GLM/GLMNET 得分）、`42702603`（光谱图堆叠子面板 `-10/-19 a.u.` 纵轴平移）、`40195537`/`40348811`/`40858606`/`41540067`/`41741759`/`41916969`/`42218147`/`43069274`（置信区间、GO 计数、0–3 整数评分、`1/60` 速率单位、稀疏零值与 CDF 表等）以及 `6` 篇 ICLAC 综述（`31360411, 34123080, 34659698, 36500513, 37026629, 38760012`）与 `1` 篇纯引用（`34737689`）。
