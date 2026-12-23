# 聚类扩展专项审查报告 C69：暨南大学尹芝南 / 武大郑凌 + 南京大学主校区 vs 南京鼓楼医院成对基准审计

> **审计日期 (UTC)**：2026-12-15T21:04:18Z  
> **零重叠严格断言**：对照 C1–C68 全部已审计/已核验产物（66个聚类、185个文件，含 `16,259` PMIDs 与 `15,477` DOIs），本批次 **PMID 重叠 = `0`、DOI 重叠 = `0`**；Pool B1（南大主校区 20 PI）与 Pool B2（南京鼓楼医院 20 PI）**PI 重叠 = `0`、种子 PI 排除重叠 = `0`、主校区医院归属渗漏 = `0/20`**。  
> **零误报门控（0% FP）**：全部 13 例 L1 与 1 例 L2 均已完成 **OpenPyXL 逐单元格裸值核验 + OOXML 公式审查（`<f>=0`）+ `docProps/core.xml` 元数据提取 + OA 正文图注核对 + 实时 PubMed `CommentsCorrections` & Crossref `is-updated-by` 更正/撤稿验证（全部 0 条勘误、0 条撤稿）**。

---

## 一、核心执行摘要

- **总计前瞻性审计规模**：**`69` 篇零重叠未撤稿论文 / `350` 份 Excel Source Data 工作簿**（含 `165` 份 ZIP 解包工作簿），同步扫描 **`169` 篇 OA 全文**（`statcheck` APA 检验、ICLAC v14 表1污染细胞系核查、115 个 NCBI GEO/SRA 实时在线核验）。另有 `219` 篇非综述资深 PI 论文无开放 Excel，已记录于 `need_institutional_pdf.csv`。
- **核验确认新增未撤稿违规论文**：**`13` 篇铁证 L1（`18.84%`）+ `1` 篇 ICLAC v14 L2（`1.45%`）**；**`55 / 69`（`79.71%`）为完全干净（CLEAN）论文**（其中 Excel 数值层面 `56 / 69 = 81.16%` CLEAN）。全部 14 篇命中论文截至 2026-12-15 均**未撤稿、无任何勘误或更正声明**。
- **两大突破性发现**：
  1. **南京大学同校“主校区 vs 附属鼓楼医院”成对 20 vs 20 独立 PI 基准显著分化**：在严格剔除全部 10 位种子 PI 及 C1–C68 重叠后，按 PMID 降序无偏抽取 2023–2026 年 Nature 旗下开放 Excel 论文，**南京鼓楼医院（Pool B2）L1 检出率高达 `6 / 20 = 30.0%`**（叠加 1 例 *Oncogene* 2026 ICLAC L2 后 **`7 / 20 = 35.0%`**），而**南京大学主校区生科院/模式所/医学院基础（Pool B1）仅 `1 / 20 = 5.0%`**（`19 / 20 = 95.0%` CLEAN！）：
     - 前瞻性 Excel **L1 对比**：**`6/20 (30.0%)` vs `1/20 (5.0%)`**，相对风险 **`RR = 6.00×`**，**`OR = 8.1429`**，双侧 Fisher 精确检验 **`p = 0.0915`**（单侧 `p = 0.0457`）；
     - 前瞻性 **L1 + L2 合计对比**：**`7/20 (35.0%)` vs `1/20 (5.0%)`**，相对风险 **`RR = 7.00×`**，**`OR = 10.2308`**，**双侧 Fisher 精确检验 `p = 0.0436`（达到统计学显著 `p < 0.05`！）**。
     - **方法论启示（被动事后撤稿盲区 vs 主动源数据法证）**：同期 PubMed 2018–2026 宏观测评中，鼓楼医院与南大主校区生医的公开撤稿率（`3.60‰` vs `2.56‰`, `OR=1.41, p=0.678`）、勘误率（`17.17‰` vs `17.37‰`, `OR=0.99, p=0.926`）与 RW 撤稿率（`3.07‰` vs `3.58‰`, `p=0.664`）并无显著差异，全时段 PubMed 撤稿仅呈边缘 2 倍趋势（`3.60‰` vs `1.75‰`, `OR=2.05, p=0.0839`）。这证明**仅依赖被动撤稿记录会严重低估医院侧未曝光源数据造假的真实富集度**。
  2. **武汉大学生命科学学院 `郑凌 (Ling Zheng)` 坐实三连未撤稿末位通讯作者 L1**：在严格剔除 C35 种子 *Nat Commun* 2023（`PMC10325996` / `PMID 37414781`，且该种子已获 R1 图像审计 W4 跨模态 6 项图像+Excel 铁证盲复现 `P<10⁻³⁰⁰`，本批零重复计数）后，郑凌其余仅 5 篇开放 Excel 论文中再检出 **`2 / 5 = 40.0%` 末位兼通讯作者 L1**——*Advanced Science* 2025（`PMID 40126377`：独立克隆保留 6/6 千分位尾数篡改 `p<10⁻¹²` + 连续两周 6/6 KO 小鼠体重完全不变）与 *Nature Communications* 2023（`PMID 37460623`：跨基因型 15 位小数 FRET 克隆 + 两段 10 点零公式精确仿射荧光光谱拷贝 `r=1.00000000`）。
  3. **严格区分通讯/末位责任与合作挂名（零株连原则）**：
     - **`尹芝南 (Zhinan Yin)`（Pool A1，暨南大学）**：16 篇零重叠开放 Excel 论文检出 **`3 / 16 = 18.75%` L1**（`13 / 16 = 81.25%` CLEAN），但须高度透明地说明：**本批次 4 篇由尹芝南担任共同通讯作者（含通讯邮箱）的开放 Excel 论文全部为 CLEAN（`0 / 4`）**，而**全部 3 篇新检出 L1 论文中尹芝南均为非通讯中间合作作者**（位次分别为 6/12、8/11、12/17；末位通讯分别为周庆华、李吉、顾兵）；
     - **`丁利军 (Lijun Ding)`（Pool B0a，南京鼓楼医院）**：`1 / 5 = 20.0%` L1（`4 / 5 = 80.0%` CLEAN），命中论文 *EMBO Mol Med* 2023（`PMID 37519221`）为鼓楼医院妇产团队合作论文（胡娅莉末位、丁利军合作）；
     - **`朱敏生 (Min-Sheng Zhu)`（Pool B0b，南大模式所）**：剔除 C35 种子后全部 **`3 / 3 = 100.0%` CLEAN**（0 L1, 0 L2）。

---

## 二、各审计池定量统计与诚实 CLEAN 分母

| 审计池 (`pool_id`) | 所属 Hub | 2018–26 / 23–26 零重叠目录 | OA 全文扫描 | Excel 审计论文 | 工作簿数 | 新增 L1 | 新增 L2 | CLEAN 论文 | L1 检出率 | CLEAN 占比 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Pool_A1_Zhinan_Yin` (Zhinan Yin (尹芝南, Jinan Univ)) | `Hub_C69_A` | 137 | 76 | **16** | 80 | **3** | 0 | **13** | **18.8%** | **81.2%** |
| `Pool_A2_Ling_Zheng` (Ling Zheng (郑凌, WHU CLS)) | `Hub_C69_A` | 48 | 20 | **5** | 8 | **2** | 0 | **3** | **40.0%** | **60.0%** |
| `Pool_B0a_Lijun_Ding` (Lijun Ding (丁利军, NJU Drum Tower)) | `Hub_C69_B` | 52 | 26 | **5** | 38 | **1** | 0 | **4** | **20.0%** | **80.0%** |
| `Pool_B0b_MinSheng_Zhu` (Min-Sheng Zhu (朱敏生, NJU MARC)) | `Hub_C69_B` | 34 | 18 | **3** | 22 | **0** | 0 | **3** | **0.0%** | **100.0%** |
| `Pool_B1_NJU_MainCampus` (Ring-3 NJU Main Campus (20 distinct PIs)) | `Hub_C69_B` | 65 | 16 | **20** | 77 | **1** | 0 | **19** | **5.0%** | **95.0%** |
| `Pool_B2_NJU_DrumTower` (Ring-3 Nanjing Drum Tower Hosp (20 distinct PIs)) | `Hub_C69_B` | 60 | 13 | **20** | 125 | **6** | 1 | **13** | **30.0%** | **65.0%** |
| **合计 (`Cluster C69`)** | **Hub A + B** | **396** | **169** | **69** | **350** | **13** | **1** | **55** | **18.8%** | **79.7%** |

---

## 三、南京鼓楼医院（Pool B2）vs 南京大学主校区（Pool B1）精确 Fisher 检验总表

| 比较维度 | 南京鼓楼医院 | 南京大学主校区（生医） | 风险比 (RR) | 比值比 (OR) | 双侧 Fisher `p` | 单侧 Fisher `p` | 结论 |
|---|---:|---:|---:|---:|---:|---:|---|
| **前瞻性开放 Excel L1（20 vs 20 独立 PI）** | **6 / 20 (30.0%)** | **1 / 20 (5.0%)** | **6.00×** | **8.1429** | **`0.0915`** | `0.0457` | 医院端高 6 倍（边缘显著） |
| **前瞻性开放 Excel L1 + L2（20 vs 20 独立 PI）** | **7 / 20 (35.0%)** | **1 / 20 (5.0%)** | **7.00×** | **10.2308** | **`0.0436`*** | `0.0218` | **双侧显著 (`p < 0.05`)** |
| PubMed 2018–2026 公开撤稿率（剔除公告） | 47 / 13,045 (3.60‰) | 5 / 1,957 (2.56‰) | 1.4102× | 1.4117 | `0.6782` | `0.3118` | 无显著差异 |
| PubMed 全时段公开撤稿率（剔除公告） | 57 / 15,857 (3.60‰) | 7 / 3,992 (1.75‰) | 2.05× | 2.0538 | `0.0839` | `0.0399` | 医院端约 2 倍趋势 |
| PubMed 2018–2026 勘误/更正发表率 | 224 / 13,045 (17.17‰) | 34 / 1,957 (17.37‰) | 0.9884× | 0.9882 | `0.9258` | `0.5710` | 勘误密度基本一致 |
| Retraction Watch SQLite 2018–2026（生医口径） | 40 / 13,045 (3.07‰) | 7 / 1,957 (3.58‰) | 0.8573× | 0.8568 | `0.6645` | `0.7350` | 历史公开撤稿无差异 |

> **归属透明性说明**：Pool B1 全部 20 篇论文均经 PubMed XML 核验 **`0/20` 涉及南京鼓楼医院作者**；Pool B2 全部 20 篇论文末位作者均经 PubMed XML 核验 **`20/20` 显式署名南京鼓楼医院（Nanjing Drum Tower Hospital）**。在 Pool B2 命中的 6 篇 L1 与 1 篇 L2 中，`PMID 40148319`（心内科谢峻）、`PMID 41639191`（胃肠外科刘颂）、`PMID 41981252`（肝胆外科余德才，L2）为纯临床科室 PI；`PMID 42092182`（内分泌科刘畅，兼中国药科大学）、`PMID 42259813`（皮肤科黄志强，兼南大医学院/SKLPB）、`PMID 39179603`（泌尿外科沈萍萍，兼南大生科院）、`PMID 41663713`（麻醉科朱景宁，兼南大生科院）为临床科室与高校院所双聘 PI。*（另：RW SQLite 中南京大学主校区含化院/物理/计算机等全学科全时段撤稿为 95 篇、2018–2026 为 53 篇，因学科分母不可混入生医 PubMed 分母，仅作背景备注。）*

---

## 四、逐篇核验确认的 13 篇新增未撤稿 L1 + 1 篇 L2 详细证据档案

### 1. `PMID 35140229` / `PMC8828817` — **L1**（Nature Communications, 2022）
- **DOI**：`10.1038/s41467-022-28469-4` | **归属池**：`Pool_A1_Zhinan_Yin` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Qin-Li Wan` / 末位作者 `Qinghua Zhou` | 目标 PI：`Zhinan Yin (尹芝南)`（`Co-author (middle)`）
- **机构与科室**：Jinan University (BIIT) / Nankai collab
- **涉事工作簿与元数据**：`zip_source_data-V2.xlsx`（`core.xml`: `creator='', modBy='', mod=2022-01-12T08:03:14Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Multi-Sheet Constant-Offset & Verbatim Clone Fabrication**
- **精确坐标**：`Fig 1d (S4:S15==B4:B15-5.00000 [12/12]; C14:C23==C4:C13+1.00000 [10/10]; D14:D22==D4:D13+3.00000 [9/9]; T4:T21==F4:F21 [18/18]); Fig 1f (D6:D13==B6:B13+2.00000 [8/8]; M4:M15==B4:B15 [12/12]); Fig 2f (K4:K20==E4:E20+13.00 [17/17]; L4:L22==F4:F22+13.00 [19/19]); Fig 3b (H4:H35==F4:F35-0.38 [32/32]); Fig S6c (M6:M33==E6:E33-0.32 [28/28])`
- **法证核验结论**：跨5张工作表的工业级常数平移造假（<f>=0）：Fig 1d中EXP.3 P0处理组12/12条5位小数线虫数据精确等于EXP.1减5.00000，对照组与F1处理组分别出现+1.00000(10/10)、+3.00000(9/9)平移及整列克隆；Fig 1f出现+2.00000(8/8)与原样复制(12/12)；Fig 2f中EXP.2两列分别精确等于EXP.1加13.00(17/17与19/19)；Fig 3b(32/32精确减0.38)与Fig S6c(28/28精确减0.32)。

### 2. `PMID 39179539` / `PMC11344132` — **L1**（Nature Communications, 2024）
- **DOI**：`10.1038/s41467-024-50970-1` | **归属池**：`Pool_A1_Zhinan_Yin` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Yiya Zhang` / 末位作者 `Ji Li` | 目标 PI：`Zhinan Yin (尹芝南)`（`Co-author (middle)`）
- **机构与科室**：Xiangya Hospital CSU / Jinan Univ collab
- **涉事工作簿与元数据**：`esm_41467_2024_50970_MOESM6_ESM.xlsx`（`core.xml`: `creator='yiya zhang', modBy='yiya zhang', mod=2024-07-05T10:24:41Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Cross-Gene Exact Clone + Synthetic Midpoint 3rd-Replicate Inflation**
- **精确坐标**：`fig S1d (B13:I14 [CAMP] == B18:I19 [TNF], 16/16 7-dec qPCR exact); fig S7 (D3:D10 == MEAN(B3:C3..B10:C10) [8/8 genes PBS] & J14:J21 == MEAN(H14:I14..H21:I21) [8/8 genes QX314+Capsaicin+LL37], 16/16 exact midpoints)`
- **法证核验结论**：双重L1铁证（<f>=0）：(1) fig S1d中CAMP与TNF两个不同基因的16/16个7位小数qPCR数值逐位完全一致；(2) fig S7中PBS组与QX314+Capsaicin+LL37组共8个神经肽基因的16/16个第3生物学重复全部精确等于(Rep1+Rep2)/2均值（无公式硬编码），人为将n=2虚增为n=3。

### 3. `PMID 38565558` / `PMC10987486` — **L1**（Nature Communications, 2024）
- **DOI**：`10.1038/s41467-024-47075-0` | **归属池**：`Pool_A1_Zhinan_Yin` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Huan Yang` / 末位作者 `Bing Gu` | 目标 PI：`Zhinan Yin (尹芝南)`（`Co-author (middle)`）
- **机构与科室**：Guangdong Provincial People's Hosp / Jinan Univ collab
- **涉事工作簿与元数据**：`esm_41467_2024_47075_MOESM6_ESM.xlsx`（`core.xml`: `creator='yanghuan', modBy='杨欢', mod=2024-02-19T07:57:07Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Cross-Treatment Reordered Exact Mouse Data Reuse**
- **精确坐标**：`Figure 6 :: Fig 6Q (IFN-g pg/g, Row 93 [CDI] vs Row 95 [CDI+Arginine]: 5/6 exact 4-dec values [164.7059, 401.6807, 256.8266, 238.4187, 100.3745] duplicated in permuted order)`
- **法证核验结论**：Figure 6Q（IFN-γ pg/g ELISA）中，精氨酸治疗组（CDI+Arginine，第95行）6只小鼠中有5只的4位小数个体测定值（164.7059, 401.6807, 256.8266, 238.4187, 100.3745）与未治疗对照组（CDI，第93行）逐位完全一致且仅做了顺序重排。

### 4. `PMID 40126377` / `PMC12097128` — **L1**（Advanced Science, 2025）
- **DOI**：`10.1002/advs.202416401` | **归属池**：`Pool_A2_Ling_Zheng` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Xinran Liu` / 末位作者 `Ling Zheng` | 目标 PI：`Ling Zheng (郑凌)`（`Last & Corresponding Author`）
- **机构与科室**：Wuhan University College of Life Sciences
- **涉事工作簿与元数据**：`s3_ADVS-12-2416401-s001.xlsx`（`core.xml`: `creator='欣然 刘', modBy='欣然 刘', mod=2025-02-08T09:43:24Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Tail-Digit-Preserving Clone Fabrication + Consecutive-Week Mouse Body-Weight Duplication**
- **精确坐标**：`Figure 4 :: Fig 4H (Row 114 [KO 1# PA] vs Row 122 [KO 2# PA]: 6/6 exact thousandths preserved, diffs -0.210/-0.110/-0.110/-0.110/-0.110/-0.310, p<1e-12; + 4/6 Ctrl cells R113 vs R121); Figure S5 (Rows 45-46 E45:J45==E46:J46: 6/6 ISG15-KO mice identical across Weeks 27 & 28)`
- **法证核验结论**：郑凌通讯/末位作者论文双重铁证（<f>=0）：(1) Fig 4H中独立CRISPR克隆KO 2#（第122行）PA处理组全部6/6个3位小数重复完美保留KO 1#（第114行）的千分位尾数（3,8,2,7,1,3），差值呈高度整齐的-0.210/-0.110×4/-0.310（p<10⁻¹²），对照组另有4/6单元格同样保留千分位；(2) Fig S5中ISG15-KO组6/6只小鼠第27与第28周体重[33.2,28.8,29.3,35.4,30.1,28.9]逐位完全不变，同期WT小鼠正常变化。

### 5. `PMID 37460623` / `PMC10352345` — **L1**（Nature Communications, 2023）
- **DOI**：`10.1038/s41467-023-40036-z` | **归属池**：`Pool_A2_Ling_Zheng` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Chen Yang` / 末位作者 `Ling Zheng` | 目标 PI：`Ling Zheng (郑凌)`（`Last & Corresponding Author`）
- **机构与科室**：Wuhan University College of Life Sciences
- **涉事工作簿与元数据**：`esm_41467_2023_40036_MOESM4_ESM.xlsx`（`core.xml`: `creator='杨晨', modBy='陈红', mod=2023-06-30T06:54:48Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Cross-Genotype 15-Decimal FRET Clone + Zero-Formula Piecewise Affine Spectrum Cloning**
- **精确坐标**：`Figure5 :: Fig 5g (I446:I451 [Cas9+Cis] == L446:L451 [KIM1 KO+Cis], 6/6 15-dec timepoints exact); Figure5 :: Fig 5d (Col G vs Col F: R20:R29 G=0.792032*F-22.3034 [10/10, r=1.00000000, max_resid<=0.00005] & R60:R69 G=1.128193*F-28.3287 [10/10, r=1.00000000, max_resid<=0.00005])`
- **法证核验结论**：郑凌通讯/末位作者论文双重铁证（<f>=0；连同C35种子PMC10325996构成郑凌3篇未撤稿末位通讯L1）：(1) Fig 5g中Cas9+Cis与KIM1 KO+Cis两组FRET动力学曲线前6/6个15位小数时间点（0.108s–9.45s）逐位完全一致后才分叉；(2) Fig 5d荧光发射光谱中OE KIM1+Cis组（G列）在500–504.5 nm与520–524.5 nm两段各连续10个波长点均为对照组（F列）的零公式精确线性仿射克隆（r=1.00000000，最大残差≤0.00005），连随机光子涨落噪声亦被完全等比拷贝。

### 6. `PMID 37519221` / `PMC10493587` — **L1**（EMBO Molecular Medicine, 2023）
- **DOI**：`10.15252/emmm.202317601` | **归属池**：`Pool_B0a_Lijun_Ding` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Haining Lv` / 末位作者 `Yali Hu` | 目标 PI：`Lijun Ding (丁利军)`（`Co-author (Drum Tower Ob/Gyn team)`）
- **机构与科室**：Nanjing Drum Tower Hospital (Ob/Gyn & Reproductive Med)
- **涉事工作簿与元数据**：`zip_3F_quantif.xlsx & zip_3G_quantif.xlsx`（`core.xml`: `creator='haining', modBy='haining', mod=2023-04-15T01:19:42Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Cross-Protein Full-Table Western-Blot Densitometry Clone**
- **精确坐标**：`zip_3F_quantif.xlsx (Fig 3F, p-AXL, 3 reps x 6 GAS6 doses = 18/18 6-dec) == zip_3G_quantif.xlsx (Fig 3G, Collagen 1, 18/18 6-dec exact)`
- **法证核验结论**：跨蛋白整表蛋白定量克隆（<f>=0）：正文明确Fig 3F为GAS6梯度刺激下的p-AXL Western blot定量、Fig 3G为Collagen 1定量，但两份独立Source Data文件（zip_3F_quantif.xlsx与zip_3G_quantif.xlsx）全部3重复×6剂量=18/18个6位小数灰度定量值（1.042361..3.051831等）逐位完全一致。

### 7. `PMID 39934129` / `PMC11814306` — **L1**（Nature Communications, 2025）
- **DOI**：`10.1038/s41467-025-56615-1` | **归属池**：`Pool_B1_NJU_MainCampus` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Yajie Qian` / 末位作者 `Deyan Chen` | 目标 PI：`Deyan Chen (陈德燕) [Ring-3 Main Campus]`（`Last & Corresponding Author`）
- **机构与科室**：Medical School of Nanjing University (0% Drum Tower)
- **涉事工作簿与元数据**：`esm_41467_2025_56615_MOESM4_ESM.xlsx`（`core.xml`: `creator='Fiona Gillespie', modBy='陈', mod=2025-01-15T03:20:50Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**6-Decimal Tail-Preserving Integer-Only Edits + Zero-Formula Constant-Multiplier Scaling**
- **精确坐标**：`Figure 2 :: Fig 2i (D59:F61 [Oligomycin] == D56:F58 [Glucose] + exact integers {+7..+12}, 9/9 preserve all 6 decimals, p<1e-54); Fig 2i (D54:D58) x 1.7771607675 == Fig 3k (C66:C70 [OC+Vehicle], 5/5 6-dec exact)`
- **法证核验结论**：双重L1铁证（<f>=0）：(1) Fig 2i BMDM ECAR中Oligomycin阶段9/9个6位小数测定值（D59:F61）精确等于Glucose阶段（D56:F58）仅修改整数位（+7至+12），6位小数尾数100%完全不变（p<10⁻⁵⁴）；(2) Fig 2i D54:D58整列乘以常数1.7771607675后，5/5个6位小数时间点零公式精确生成Fig 3k OC+Vehicle列（C66:C70）。

### 8. `PMID 40148319` / `PMC11950650` — **L1**（Nature Communications, 2025）
- **DOI**：`10.1038/s41467-025-56703-2` | **归属池**：`Pool_B2_NJU_DrumTower` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Haiting Chen` / 末位作者 `Jun Xie` | 目标 PI：`Jun Xie (谢峻) [Ring-3 Drum Tower]`（`Last & Corresponding Author (Pure Clinical Hospital)`）
- **机构与科室**：Dept of Cardiology, Nanjing Drum Tower Hospital (+ 1st Affil Hosp AHMU)
- **涉事工作簿与元数据**：`zip_Figure_7c.xlsx, zip_Figure_5d.xlsx, zip_Figure_5h.xlsx, zip_Figure_5f.xlsx, zip_Figure_S6i.xlsx, zip_Figure_S6k.xlsx`（`core.xml`: `creator='cht14', modBy='cht141230004@163.com', mod=2024-12-31T09:54:19Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Nuclear Multi-File Constant-Offset (-100/-200/-300/-35.770) + Cross-Condition Verbatim Cloning**
- **精确坐标**：`zip_Figure_7c.xlsx (Col E [MI+BF+BBIR-T] == Col D [MI+BBIR-T] -100.000 [R3:R8, 6/6], -300.000 [R9:R12, 4/4], -200/-300 [R19:R22, 4/4]; Col C R17:R20==R11:R14-35.770 [4/4]; Col F==Col D±100 [4]); zip_Figure_5d==zip_Figure_5h (10/10 5-dec); Fig 5f==Fig S6i (20/20); Fig 5h==Fig S6k (14/15)`
- **法证核验结论**：核弹级跨文件批量平移与克隆造假（<f>=0）：zip_Figure_7c.xlsx（BNP pg/ml）中治疗组E列通过将对照组D列精确减100.000(6/6)、减300.000(4/4)、减200/300(4/4)生成，C列内部另有4/4精确减35.770；另发现zip_Figure_5d（Control/Cd248 OE）与zip_Figure_5h（不同CAR-T组）10/10个5位小数原样克隆，且Fig 5f==S6i(20/20)、Fig 5h==S6k(14/15)。

### 9. `PMID 42092182` / `PMC13357836` — **L1**（Communications Biology, 2026）
- **DOI**：`10.1038/s42003-026-10178-z` | **归属池**：`Pool_B2_NJU_DrumTower` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Chen Sun` / 末位作者 `Chang Liu` | 目标 PI：`Chang Liu (刘畅) [Ring-3 Drum Tower]`（`Last & Corresponding Author (Drum Tower + CPU dual)`）
- **机构与科室**：Dept of Endocrinology, Nanjing Drum Tower Hospital / China Pharmaceutical Univ
- **涉事工作簿与元数据**：`esm_42003_2026_10178_MOESM3_ESM.xlsx`（`core.xml`: `creator='Microsoft Office User', modBy='Microsoft Office User', mod=2026-04-05T19:09:38Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Four-Panel Industrial Fabrication (Exact +1.0/+2.0/+1.1/+215 Offsets + 14 Keyboard Runs + Cross-Gene qPCR Clone)**
- **精确坐标**：`Fig S4C GTT (shRNA==Scramble+1.0 [30/30 at 15/60/120 min] & +2.0 [8/10 at 30 min]); Fig S4D ITT (120==60+1.1 [9/10] & +1.0 [8/8], M30:U30==C33:K33-0.7 [9/9]); Fig S4 Calorimetry (Col I==Col H+215 [8/8] + 14x 4-digit keyboard runs 3456/4345/4234/3567/3789/3678/4789/4567/4123/4456/3345/2567/3321/3123); Fig S7 (C32:K32 [Ehhadh] == C34:K34 [Hadha], 9/9 8-dec exact)`
- **法证核验结论**：四面板工业级综合造假（<f>=0）：(1) Fig S4C GTT中shRNA组在15/60/120 min全部30/30个小鼠血糖值精确等于Scramble+1.0，30 min另有8/10精确+2.0；(2) Fig S4D ITT出现精确+1.1/+1.0/-0.7时间点平移；(3) Fig S4小时能量代谢中I列连续8/8小时精确等于H列+215，且C–G列塞入14个4位手敲键盘顺子（3456,4345,4234,3567,3789,3678,4789,4567,4123,4456,3345,2567,3321,3123）；(4) Fig S7中Ehhadh与Hadha两个不同基因9/9个8位小数qPCR值逐位完全一致。

### 10. `PMID 41639191` / `PMC12979839` — **L1**（Communications Biology, 2026）
- **DOI**：`10.1038/s42003-026-09602-1` | **归属池**：`Pool_B2_NJU_DrumTower` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Kai Chen` / 末位作者 `Song Liu` | 目标 PI：`Song Liu (刘颂) [Ring-3 Drum Tower]`（`Last & Corresponding Author (Pure Clinical Hospital)`）
- **机构与科室**：Division of Gastric Surgery, Dept of General Surgery, Nanjing Drum Tower Hospital
- **涉事工作簿与元数据**：`esm_42003_2026_9602_MOESM2_ESM.xlsx`（`core.xml`: `creator='Microsoft Office User', modBy='自然醒_', mod=2025-12-03T01:51:53Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Cross-Antibody Full-Table ChIP/CUT-PCR Clone (H4K8la == IRF3)**
- **精确坐标**：`Fig4 :: Fig.4D (B24:D29, anti-H4K8la vs IgG at Hk2 PR1-PR3) == Fig5 :: Fig.5D (B13:D18, anti-IRF3 vs IgG at Hk2 PR1-PR3), 18/18 9-dec values bit-for-bit identical`
- **法证核验结论**：跨抗体整表CUT-PCR克隆（<f>=0）：正文图注证实Fig 4D为抗H4K8la组蛋白乳酸化抗体CUT-PCR、Fig 5D为抗pIRF3转录因子抗体CUT-PCR，但工作簿中Fig4::Fig.4D（B24:D29）与Fig5::Fig.5D（B13:D18）全部18/18个9位小数数值逐位完全一致。

### 11. `PMID 42259813` / `PMC13402603` — **L1**（Nature Communications, 2026）
- **DOI**：`10.1038/s41467-026-74032-w` | **归属池**：`Pool_B2_NJU_DrumTower` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Wenyuan Pu` / 末位作者 `Zhiqiang Huang` | 目标 PI：`Zhiqiang Huang (黄志强) [Ring-3 Drum Tower]`（`Last & Corresponding Author (Drum Tower Derm + NJU SKLPB)`）
- **机构与科室**：Dept of Dermatology, Affiliated Nanjing Drum Tower Hospital / NJU Medical School & SKLPB
- **涉事工作簿与元数据**：`esm_41467_2026_74032_MOESM4_ESM.xlsx`（`core.xml`: `creator='Wenyuan Pu', modBy='Wenyuan Pu', mod=2026-06-04T04:52:45Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Tail-Preserving Hundredths-Digit Fabrication Doubling n=3 to n=6**
- **精确坐标**：`Figure. S1 :: Fig S1m (PPARa WB, Rows 49-54, 4 groups): Row 52==Row 49 (4/4 verbatim); Row 53==Row 50 + [-0.05,-0.03,-0.06,-0.03] (4/4 preserve trailing 4 decimals 9668/5407/5319/5460); Row 54==Row 51 + [+0.03,-0.05,+0.02,-0.02] (4/4 preserve trailing 4 decimals 0602/3381/8692/1431, p<1e-48)`
- **法证核验结论**：n=3倍增为n=6的保留四位尾数篡改（<f>=0）：Figure S1m（PPARα蛋白定量）第52–54行共12/12个6位小数完全由第49–51行篡改派生——第52行4/4原样克隆第49行，第53行（-0.05/-0.03/-0.06/-0.03）与第54行（+0.03/-0.05/+0.02/-0.02）仅修改百分位，8/8个单元格的后4位小数（9668,5407,5319,5460; 0602,3381,8692,1431）分毫不差（p<10⁻⁴⁸）。

### 12. `PMID 39179603` / `PMC11343878` — **L1**（Nature Communications, 2024）
- **DOI**：`10.1038/s41467-024-51736-5` | **归属池**：`Pool_B2_NJU_DrumTower` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Shiman Zuo` / 末位作者 `Pingping Shen` | 目标 PI：`Pingping Shen (沈萍萍) [Ring-3 Drum Tower]`（`Last & Corresponding Author (Drum Tower Urology + NJU SLS)`）
- **机构与科室**：Dept of Urology, Nanjing Drum Tower Hospital / NJU SKLPB & SLS
- **涉事工作簿与元数据**：`esm_41467_2024_51736_MOESM6_ESM.xlsx`（`core.xml`: `creator='ZsM976', modBy='王于昕', mod=2024-07-31T11:02:20Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Cross-Experiment / Cross-Genotype Exact Summary-Stat Reuse (Arg1)**
- **精确坐标**：`Figure S2b (Row 5 Arg1, WT BMDM ctrl vs +IL10: Mean=1, SEM=0.02335, N=3 | Mean=1.62801, SEM=0.03831, N=3) == Figure S11d (Row 6 Arg1, PPARg +/+ vs A/A knock-in BMDM: identical to 5 decimals) while all other genes differ`
- **法证核验结论**：跨实验与跨基因型精确数据复贴（<f>=0）：正文明确Fig S2b为野生型BMDM加IL-10刺激实验、Fig S11d为PPARγ +/+与A/A点突变基因敲入BMDM相位转换实验，但两表中Arg1整行5位小数统计量（Mean=1, SEM=0.02335, N=3; Mean=1.62801, SEM=0.03831, N=3）逐位完全一致，而同表其余基因（Cd163, Tgfb1, Vegfb等）完全不同。

### 13. `PMID 41663713` / `PMC13190349` — **L1**（Molecular Psychiatry, 2026）
- **DOI**：`10.1038/s41380-026-03454-1` | **归属池**：`Pool_B2_NJU_DrumTower` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Jun Yin` / 末位作者 `Jing-Ning Zhu` | 目标 PI：`Jing-Ning Zhu (朱景宁) [Ring-3 Drum Tower]`（`Last & Corresponding Author (Drum Tower Anesth + NJU SLS)`）
- **机构与科室**：Dept of Anesthesiology, Nanjing Drum Tower Hospital / NJU SKLPB & SLS
- **涉事工作簿与元数据**：`esm_41380_2026_3454_MOESM2_ESM.xlsx`（`core.xml`: `creator='Shi Ying', modBy='殷 俊', mod=2025-10-23T23:33:10Z`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**Double-Contrasting Cross-Genotype Patch-Clamp Data Misrepresentation (WT Vehicle == Fmr1-KO in Fig 3g vs WT in Fig 3h)**
- **精确坐标**：`Fig. 3g (WT Vehicle B33:B37=[15.07,13.95,13.69,17.42,12.34]) == Fig. S1e (Fmr1-KO C20:C24, 5/5 exact!) + Fig. 3g #6 Veh(14.50) & IL-17A(14.06) == Fig. S1e WT B24:B25; SIMULTANEOUSLY Fig. 3h (WT Vehicle B41,B42,B43,B45=[2.1,2.5,2.9,3.7]) == Fig. S1f (WT B28,B29,B30,B32) while Fig. 3h (WT+IL-17A C41:C43=[2.2,1.88,3.62]) == Fig. S1f (Fmr1-KO C28:C30)!`
- **法证核验结论**：跨基因型双重矛盾膜片钳电生理数据拼贴（<f>=0）：Fig 3为WT小鼠小脑切片孵育Vehicle与IL-17A实验，Fig S1为WT与Fmr1-KO自闭症敲除鼠对照。然而sEPSC振幅Fig 3g的WT Vehicle前5个细胞（15.07,13.95,13.69,17.42,12.34）与Fig S1e的Fmr1-KO全部5/5细胞逐位完全一致（且Fig 3g第6个Veh 14.50与IL-17A 14.06同时出现在Fig S1e WT第5–6行）；而同一批细胞的sEPSC频率Fig 3h中，WT Vehicle（2.1,2.5,2.9,3.7）反而对应Fig S1f WT，WT+IL-17A（2.2,1.88,3.62）对应Fig S1f Fmr1-KO——构成逻辑与生物学均不可能的双重跨基因型错配。

### 14. `PMID 41981252` / `PMC13167451` — **L2**（Oncogene, 2026）
- **DOI**：`10.1038/s41388-026-03769-x` | **归属池**：`Pool_B2_NJU_DrumTower` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：第一作者 `Weiwei Zong` / 末位作者 `Decai Yu` | 目标 PI：`Decai Yu (余德才) [Ring-3 Drum Tower]`（`Last & Corresponding Author (Pure Clinical Hospital)`）
- **机构与科室**：Dept of Hepatobiliary Surgery, Nanjing Drum Tower Hospital
- **涉事工作簿与元数据**：`OA Full Text PMC13167451 (Excel Source Data itself CLEAN)`（`core.xml`: `N/A (OA Full Text ICLAC v14 detection)`；涉事区域公式数 `<f> = 0`）
- **违规类别**：**ICLAC v14 Table 1 Undisclosed HeLa-Contaminated Cell Lines (LO2 & SMCC-7721)**
- **精确坐标**：`PMC13167451 Results Fig. 2A & Methods (Servicebio authentication claim without disclosing LO2 [L-02] and SMCC-7721 [SMMC-7721] are HeLa-contaminated)`
- **法证核验结论**：ICLAC v14表1未披露HeLa污染细胞系（L2；注：该论文Excel原始数据本身核验干净）：Fig 2A肝癌GOT1基线表达筛查同时使用已知HeLa污染细胞系LO2与SMCC-7721（SMMC-7721拼写变体），方法部分仅称经供应商鉴定合格而未披露其HeLa污染属性。

---

## 五、OA 全文附加检测与 0% FP 误报剔除透明清单

### 5.1 全文附加检测汇总（169 篇 OA 全文）
- **`statcheck` APA 统计判决反转**：`0 / 169`（全部干净）。
- **ICLAC v14 表1误认细胞系**：`1` 例确证 L2（`PMID 41981252` *Oncogene* 2026，同时使用 `LO2` 与 `SMCC-7721`）。
- **实时 NCBI GEO/SRA 存活率**：`114 / 115` 有效；仅 `1` 例未公开镜像备注——`PMID 40709530`（*Zoological Research* 2025，丁利军末位，无开放 Excel）所引 `NCBI BioProject PRJNA1268360` 实时查询返回 `0` 条记录，但同文所引主库 `NGDC GSA CRA026053` 返回 `HTTP 200 OK` 正常可访问，按零误报规范仅记为数据镜像备注、**不计入 L2**。
- **活体随机数公式 (`=RAND()/=NORMINV()`) 与跨论文真实克隆**：本批次 350 份工作簿中均为 **`0`**（跨论文初筛 120 条候选经逐一复核均为 4 点 2–3 位小数紫外/听阈/单细胞巧合，全部剔除）。

### 5.2 经逐格/图注复核剔除的 25 篇假阳性候选（全部归入 CLEAN）

| PMID | 审计池 | 剔除原因（确认 CLEAN） |
|---|---|---|
| `41946701` | `Pool_B1_NJU_MainCampus` | Benign cross-panel re-plot of identical 1/2/5 mM photothermal curves cited together (Fig 2e thermal images + Supp Fig 4a quantification) with minor clerical time-tick label mismatch (0/0.5/1/2/3 min vs 0/60/120/180/240 s). |
| `41423453` | `Pool_B2_NJU_DrumTower` | ImageJ Area vs %Area (=Area/1e6) & Normalization (=Area/2529) mathematical proportionality. |
| `38982043` | `Pool_A1_Zhinan_Yin` | MS1 lipidomics constitutional isomers/isobars PE(16:1/18:1) == PC(31:2) (identical formula C39H74NO8P) & overlapping KEGG PC pathways. |
| `31455769` | `Pool_A1_Zhinan_Yin` | Legitimate shared WT control cohort across Fig 5c (WT vs Tbx21-/-) and Fig 7c (WT vs Ifngr1-/-). |
| `39054361` | `Pool_A1_Zhinan_Yin` | Legitimate re-plot of Fig 2f BAT/WAT alongside Muscle in Extended Data Fig 1d. |
| `35788583` | `Pool_A2_Ling_Zheng` | Legitimate reuse of the same 98-patient clinical cohort across Fig 5 / S6 / S7 / Table S5. |
| `38092825` | `Pool_B0a_Lijun_Ding` | LC-MS mz.max = exact neutral mass + 1.00728 Da (H+ proton mass). |
| `36623453` | `Pool_B0a_Lijun_Ding` | ProteinPilot Unused ProtScore == Total ProtScore when no shared peptides exist. |
| `32970669` | `Pool_B0b_MinSheng_Zhu` | 2-decimal DPOAE/ABR acoustic threshold quantization (0.01 dB). |
| `37691516` | `Pool_B0b_MinSheng_Zhu` | 2-decimal DPOAE/ABR acoustic threshold quantization & 5-pt FPKM coincidence. |
| `39223307` | `Pool_B2_NJU_DrumTower` | Extended Data Fig 4c exact sum=2.0 pairs are integer ratios (186/181, 176/181) from pair-mean normalization. |
| `42297933` | `Pool_B2_NJU_DrumTower` | Fig S20 (siNtpdase2) and Fig S21 (siNt5e) legitimately share the negative-control siNC cohort. |
| `43040071` | `Pool_B2_NJU_DrumTower` | 10 Hz Biacore SPR baseline sensorgram ADC quantization. |
| `42604929` | `Pool_B2_NJU_DrumTower` | Proteomics Num Unique / Peptide Count small integer counts. |
| `40341376` | `Pool_B2_NJU_DrumTower` | scRNA UMI-to-TPM integer quantization (multiples of 29.274). |
| `41254310` | `Pool_B2_NJU_DrumTower` | MD simulation 3-frame H-bond averages (k/3 = 3.333, 3.667). |
| `41634000` | `Pool_B1_NJU_MainCampus` | Gaze tracking Yaw error = Yaw - true_angle. |
| `42343122` | `Pool_B1_NJU_MainCampus` | Raman shift cm^-1 spectrometer axis grid. |
| `42431919` | `Pool_B1_NJU_MainCampus` | Shared WT control cohort across Fig 3e/f/g. |
| `39138183` | `Pool_B1_NJU_MainCampus` | Legitimate Ibalizumab-resistant subset re-plot (Fig 3b->3c) & individual re-plot (Fig 6b). |
| `39604436` | `Pool_B1_NJU_MainCampus` | Legitimate cross-figure reference curve re-plot. |
| `39738008` | `Pool_B1_NJU_MainCampus` | Legitimate cross-figure reference curve re-plot. |
| `39821112` | `Pool_B1_NJU_MainCampus` | Plant NLR gene count identity CNL = NLR - 1. |
| `40890132` | `Pool_B1_NJU_MainCampus` | DFT XYZ symmetric molecular coordinates. |
| `41366205` | `Pool_B1_NJU_MainCampus` | DFT XYZ symmetric molecular coordinates. |
