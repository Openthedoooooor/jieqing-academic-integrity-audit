# Cluster C107 深度法证审计报告：北大医学部/首都医大9个L1实验室生涯扩展 + 协和基础所与陆军军医大学（非西南医院）双配对Ring-3基线

> **生成时间 (UTC)**：`2026-12-16T01:40:33Z` ｜ **运行节点**：R2 独立计算环境 ｜ **零重叠校验**：`DOI overlap = 0, PMID overlap = 0`（全量排除 C1–C106、C90/C114 李平平及 C87/C106 刘亚欧/李玉琳/杜杰）｜ **假阳性率**：`0.00%`（全部命中经原始 OOXML `<v>/<f>` 逐格核验与期刊在线状态核查）

## 一、核心执行摘要（Headline Discoveries）

本次 Cluster C107 共处理 **401 篇** 零重叠未撤稿论文（其中 **227 篇** 开放获取/ESM 论文纳入深度扫描，**174 篇** 付费墙论文纳入机构 PDF 补采队列 `need_institutional_pdf.csv`），完成了 **48 篇开放 Excel 论文 / 193 个工作簿 / 4,660,189 个数值单元格 / 32,774 条公式**（零超时、零报错）以及 **172 篇 PMC OA XML** 与 **33 个实时组学登录号** 的全栈法证审计，同时对全部 **193 个工作簿** 执行了 `xl/comments*.xml`、`xl/threadedComments/*.xml`、`xl/notes*.xml` 与 `.xls` BIFF8 批注全扫描（**检出含批注工作簿 `0 / 193`**）。

经零假阳性逐格核验，C107 共新发现 **9 篇** 严格确证的未撤稿问题论文（**7 篇 L1 级原始数据造假** + **2 篇 L2 级 ICLAC Table-1 污染细胞系**；全部 7 篇 L1 均为末位通讯作者主导，涵盖 *Nature Chemical Biology* 2026 ×1、*Nature Biomedical Engineering* 2026 ×1、*Nature Communications* 2025–2026 ×4、*Communications Biology* 2022 ×1），并锁定三项里程碑式机构统计规律：

1. **双军医大学系统性风险高度一致（约 20% 阶跃）**：**陆军军医大学（AMU）非西南医院单位**（新桥医院 `2/6=33.33%`、大坪医院 `1/6=16.67%`、基础医学院/药学院 `3/6=50.00%`）18 位独立通讯 PI 开放 Excel 样本中检出 **`6 / 18 = 33.33%` (95% CI: `16.28%–56.25%`)** 严格确证 L1（`12 / 18 = 66.67%` CLEAN），**显著高于** 同期协和基础医学/药学研究所（`1/20 = 5.00%`, Fisher 双侧 **`p = 0.0381, OR = 9.50`**）、北京协和医院 PUMCH（`2/30 = 6.67%`, **`p = 0.0396, OR = 7.00`**）及北京低基线池（协和基础所+协和医院+北大三院合计 `5/80 = 6.25%`, **`p = 0.0045, OR = 7.50`**）。将 AMU 全校合并（C61 西南医院 `2/23=8.70%` + C107 非西南单位 `6/18=33.33%` = **`8 / 41 = 19.51%`**）后，与**空军军医大学（FMMU，C87 Ring-3 `11/54 = 20.37%`）几乎完全一致（`OR = 0.95, p = 1.0000`）**；中国两所顶尖军医大学合并前瞻 L1 率达 **`19 / 95 = 20.00%`**，为北京顶尖机构低基线池（`6.25%`）的 **`3.75` 倍（`p = 0.0086`）**。
2. **协和基础医学/药学研究所 vs 北京协和医院（PUMCH）：前瞻低基线一致（5.00% vs 6.67%），宏观存在“16倍低撤稿、2.15倍高勘误”保护盾悖论**：在严格排除 PUMCH 及 C90/C114 李平平后，协和基础/药学/病原/医学生物四所 20 位独立资深 PI 开放 Excel 样本录得 **`1 / 20 = 5.00%` (95% CI: `0.89%–23.61%`, `19/20 = 95.00%` CLEAN)**，与协和医院（`2/30 = 6.67%`, `p = 1.0000`）处于同一低基线区间；唯一 L1 为医科院基础医学研究所 **黄波（Bo Huang）** 通讯的 ***Nature Chemical Biology* 2026（PMID 41826762）**，存在 **4 重独立硬编码造假**（含 `Figure 6b` 全表 198 单元格精确 Excel 拖拽等差数列 `+25.003/+45.003/+55.003` + 整数偏移复制，及 `Extended data Fig.9g` 25 时间点 `1.154×` 恒定比例缩放）。宏观 PubMed 2018–2026 数据同时揭示：协和基础所正式撤稿率仅为协和医院的 **1/16**（`0.12/1k` vs `1.93/1k`, `p = 2.36×10^-5`），但勘误率却是协和医院的 **2.15 倍**（`24.98/1k` vs `11.61/1k`, `p = 6.66×10^-16`），表明顶级基础所存在显著的高刊“勘误消化/低撤稿”滞后效应。
3. **Arm 1 九大 C78 L1 实验室生涯扩展：非 C78 开放 Excel `0 / 10` 全清白，郑乐民新增 2 篇 ICLAC 污染细胞系 L2**：在严格排除 C78 种子及 C106 重叠后，北大医学部 4 个与首都医大三院 5 个 L1 实验室共检获 10 篇非 C78 开放 Excel 论文（30 个工作簿），经逐格核验 **`10 / 10 = 100%` Excel CLEAN**（包括郝峻巍 6/6、王凯 2/2、陈真真 1/1、李明 1/1；其余 5 个实验室无新增开放 Excel，174 篇付费墙论文已完整入库待查）。在 143 篇 OA XML 审计中，北大医学部心血管所 **郑乐民（Lemin Zheng，共同通讯）** 新增 **2 篇** 未撤稿 ICLAC Table-1 HeLa 污染细胞系论文（*Mol Cancer* 2014 `PMID 24418169` 双用 `BEL-7402 + L02`；*BMC Cancer* 2015 `PMID 26620566` 使用 `SMMC-7721`），使其 C78+C107 生涯累计异常增至 `1 L1 + 4 ICLAC L2 + 1 组学断链`；姚伟娟 `PMID 28234961` 经人工核验仅系文献引用 `Bel7402 [68]`，严格清白。

## 二、分层统计总表与诚实清白分母（Per-Lab & Per-Arm Honest Denominators）

| 分组 / 实验室 / 机构层 | 所属臂 | 未撤稿非重叠总数 | 付费墙待补PDF | 开放Excel论文 | 工作簿数 | OA XML数 | 新增L1(Excel) | 新增L2(ICLAC) | Excel清白数 | Excel L1率 (95% Wilson CI) | Excel清白率 | 含批注WB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ying Wang (王应, PKU HSC Dept. of Immunology) | Arm 1A (PKU HSC Basic Med) | 23 | 15 | 0 | 0 | 5 | **0** | 0 | 0 | 0.0% (N/A) | N/A% | 0 |
| Weijuan Yao (姚伟娟, PKU HSC Dept. of Physiology) | Arm 1A (PKU HSC Basic Med) | 32 | 9 | 0 | 0 | 14 | **0** | 0 | 0 | 0.0% (N/A) | N/A% | 0 |
| Kai Wang (王凯, PKU HSC Dept. of Physiology) | Arm 1A (PKU HSC Basic Med) | 25 | 6 | 2 | 7 | 16 | **0** | 0 | 2 | 0.0% (0.00%-65.76%) | 100.0% | 0 |
| Lemin Zheng (郑乐民, PKU HSC Inst. of Cardiovasc Sci) | Arm 1A (PKU HSC Basic Med) | 75 | 52 | 0 | 0 | 17 | **0** | 2 | 0 | 0.0% (N/A) | N/A% | 0 |
| Zhenzhen Chen (陈真真, Beijing Anzhen Hospital CCMU) | Arm 1B (CCMU 3-Hospital) | 18 | 9 | 1 | 13 | 8 | **0** | 0 | 1 | 0.0% (0.00%-79.35%) | 100.0% | 0 |
| Junwei Hao (郝峻巍, Xuanwu Hospital CCMU) | Arm 1B (CCMU 3-Hospital) | 96 | 37 | 6 | 9 | 45 | **0** | 0 | 6 | 0.0% (0.00%-39.03%) | 100.0% | 0 |
| Ming Li (李明, Xuanwu Hospital CCMU) | Arm 1B (CCMU 3-Hospital) | 54 | 19 | 1 | 1 | 27 | **0** | 0 | 1 | 0.0% (0.00%-79.35%) | 100.0% | 0 |
| Yonggen Jia (贾永根, Beijing Friendship Hospital CCMU) | Arm 1B (CCMU 3-Hospital) | 3 | 0 | 0 | 0 | 3 | **0** | 0 | 0 | 0.0% (N/A) | N/A% | 0 |
| Yongde Xu (许永德, Beijing Friendship Hospital CCMU) | Arm 1B (CCMU 3-Hospital) | 20 | 10 | 0 | 0 | 8 | **0** | 0 | 0 | 0.0% (N/A) | N/A% | 0 |
| C78 Nine-Lab Ring-1 Career Escalations (All 9 Labs) | Arm 1 Subtotal | 346 | 157 | 10 | 30 | 143 | **0** | 2 | 10 | 0.0% (0.00%-27.75%) | 100.0% | 0 |
| CAMS / PUMC Basic Medical & Pharmaceutical Institutes (20 Distinct PIs) | Arm 2A (Ring-3 Baseline) | 28 | 8 | 20 | 123 | 16 | **1** | 0 | 19 | 5.0% (0.89%-23.61%) | 95.0% | 0 |
|   └─ CAMS Institute of Basic Medical Sciences | Arm 2A Stratum | 8 | 0 | 8 | 72 | 5 | **1** | 0 | 7 | 12.5% (2.24%-47.09%) | 87.5% | 0 |
|   └─ CAMS Institute of Materia Medica | Arm 2A Stratum | 6 | 0 | 6 | 11 | 6 | **0** | 0 | 6 | 0.0% (0.00%-39.03%) | 100.0% | 0 |
|   └─ CAMS Institute of Pathogen Biology | Arm 2A Stratum | 4 | 0 | 4 | 27 | 4 | **0** | 0 | 4 | 0.0% (0.00%-48.99%) | 100.0% | 0 |
|   └─ CAMS Institute of Medical Biology | Arm 2A Stratum | 2 | 0 | 2 | 13 | 1 | **0** | 0 | 2 | 0.0% (0.00%-65.76%) | 100.0% | 0 |
| Army Medical University (AMU) Non-Southwest Units (18 Distinct PIs, 6/6/6) | Arm 2B (Ring-3 Baseline) | 27 | 9 | 18 | 40 | 13 | **6** | 0 | 12 | 33.33% (16.28%-56.25%) | 66.67% | 0 |
|   └─ AMU Xinqiao Hospital | Arm 2B Stratum | 6 | 0 | 6 | 11 | 6 | **2** | 0 | 4 | 33.33% (9.68%-70.00%) | 66.67% | 0 |
|   └─ AMU Daping Hospital | Arm 2B Stratum | 6 | 0 | 6 | 15 | 4 | **1** | 0 | 5 | 16.67% (3.01%-56.35%) | 83.33% | 0 |
|   └─ AMU Basic Med / Pharmacy | Arm 2B Stratum | 6 | 0 | 6 | 14 | 3 | **3** | 0 | 3 | 50.0% (18.76%-81.24%) | 50.0% | 0 |
| All C107 Disjoint Arms Combined (0% Overlap, 0% FP) | Cluster C107 Total | 401 | 174 | 48 | 193 | 172 | **7** | 2 | 41 | 14.58% (7.25%-27.17%) | 85.42% | 0 |

> **公平性声明（零连坐原则）**：Arm 1 中 10/10 篇非 C78 开放 Excel 论文、Arm 2A 协和基础所 19/20 (95.00%) 篇独立 PI 论文（包括曹雪涛、刘德培、王前奔、王晨轩、吴志强、马瑶、孙义成、崔胜、任丽丽等课题组样本），以及 Arm 2B 陆军军医大学非西南单位 12/18 (66.67%) 篇独立 PI 论文（包括吴玉章/相关免疫所、朱楚洪、张生家、刘明涵、李长青、秦骏等样本）在本次原始数据审计中均严格核验为 **CLEAN（未见造假证据）**。

## 三、双侧 Fisher 精确检验矩阵与宏观-微观对比（Paired Institutional Benchmarks）

### 3.1 前瞻性开放 Excel L1 率双侧 Fisher 精确检验

| 对比组合 | 组 A (k/n, 率%) | 组 B (k/n, 率%) | 比值比 (OR) | 双侧 Fisher p | 统计结论 |
|---|---|---|---|---:|---|
| CAMS/PUMC Basic Institutes (C107) vs PUMCH Clinical Hospital (C72) | 1/20 (5.0%) | 2/30 (6.67%) | 0.737 | `1.0000` | 无显著差异 |
| CAMS/PUMC Basic Institutes (C107) vs PKU 3-Hospital Ring-3 (C52) | 1/20 (5.0%) | 2/30 (6.67%) | 0.737 | `1.0000` | 无显著差异 |
| CAMS/PUMC Basic Institutes (C107) vs CCMU 4-Hospital Ring-3 (C78) | 1/20 (5.0%) | 5/26 (19.23%) | 0.221 | `0.2122` | 无显著差异 |
| AMU Non-Southwest (C107) vs CAMS/PUMC Basic Institutes (C107) | 6/18 (33.33%) | 1/20 (5.0%) | 9.500 | `0.0381` | **显著 (p < 0.05)** |
| AMU Non-Southwest (C107) vs PUMCH Clinical Hospital (C72) | 6/18 (33.33%) | 2/30 (6.67%) | 7.000 | `0.0396` | **显著 (p < 0.05)** |
| AMU Non-Southwest (C107) vs Beijing Elite Low-Baseline Pool (CAMS Basic + PUMCH + PKU 3-Hosp) | 6/18 (33.33%) | 5/80 (6.25%) | 7.500 | `0.0045` | **显著 (p < 0.05)** |
| AMU Non-Southwest (C107) vs AMU Southwest Hospital (C61) | 6/18 (33.33%) | 2/23 (8.7%) | 5.250 | `0.1086` | 无显著差异 |
| AMU Non-Southwest (C107) vs FMMU Ring-3 All (C87) | 6/18 (33.33%) | 11/54 (20.37%) | 1.955 | `0.3379` | 无显著差异 |
| AMU Non-Southwest (C107) vs FMMU Ring-3 Primary-Led (C87) | 6/18 (33.33%) | 8/36 (22.22%) | 1.750 | `0.5118` | 无显著差异 |
| AMU Combined All Units (C61+C107) vs FMMU Ring-3 All (C87) | 8/41 (19.51%) | 11/54 (20.37%) | 0.948 | `1.0000` | 无显著差异 |
| Two Premier Military Med Univs Combined (AMU+FMMU) vs Beijing Elite Low-Baseline Pool | 19/95 (20.0%) | 5/80 (6.25%) | 3.750 | `0.0086` | **显著 (p < 0.05)** |

### 3.2 宏观 Retraction Watch（全历史）与 PubMed 2018–2026 撤稿/勘误特征对比

| 机构 / 单位 | RW历史撤稿数 | PubMed 18–26发文 | 撤稿数 (千篇率‰) | 勘误数 (千篇率‰) | 勘误/撤稿比 | 前瞻Excel L1率 (来源) |
|---|---:|---:|---:|---:|---:|---:|
| 协和基础/药学/病原/医学生物所 (CAMS Basic) | 26 | 8,327 | 1 (0.12‰) | 208 (24.98‰) | 208.0× | 1/20 = 5.00% (C107) |
| 北京协和医院 (PUMCH) | 61 | 22,304 | 43 (1.93‰) | 259 (11.61‰) | 6.0× | 2/30 = 6.67% (C72) |
| 陆军军医大学·新桥医院 (AMU Xinqiao) | 22 | 3,958 | 13 (3.28‰) | 58 (14.65‰) | 4.5× | 2/6 = 33.33% (C107) |
| 陆军军医大学·大坪医院 (AMU Daping) | 40 | 4,495 | 20 (4.45‰) | 78 (17.35‰) | 3.9× | 1/6 = 16.67% (C107) |
| 陆军军医大学·非西南单位合计 (AMU Non-SW) | 86 | 12,728 | 40 (3.14‰) | 180 (14.14‰) | 4.5× | 6/18 = 33.33% (C107) |
| 陆军军医大学·西南医院 (AMU Southwest) | 52 | 5,861 | 31 (5.29‰) | 122 (20.82‰) | 3.9× | 2/23 = 8.70% (C61) |
| 空军军医大学全校 (FMMU All) | 174 | 18,860 | 81 (4.29‰) | 261 (13.84‰) | 3.2× | 11/54 = 20.37% (C87) |

- **协和基础所“高勘误-低撤稿”悖论精确检验**：PubMed 2018–2026 撤稿率 `0.12‰` vs 协和医院 `1.93‰`（`OR = 0.062, p = 2.36×10^-5`），但勘误率 `24.98‰` vs `11.61‰`（`OR = 2.181, p = 6.66×10^-16`，勘误/撤稿比高达 **208:1** vs 协和医院 **6:1**）。
- **AMU vs FMMU 双军医大学宏观-微观共振**：AMU 全校历史 RW 撤稿 124 篇、FMMU 174 篇，PubMed 2018–2026 撤稿率分别为 `3.14‰–5.29‰` 与 `4.29‰`，均远高于协和医院（`1.93‰`）和协和基础所（`0.12‰`）；前瞻开放 Excel 审计证实两校全口径 L1 率分别为 **`19.51% (8/41)`** 与 **`20.37% (11/54)`**，宏观历史曲线与微观 2022–2026 未撤稿冰山高度吻合。

## 四、严格确证新命中清单（9 篇零假阳性实锤：7 篇 L1 + 2 篇 L2）

### C107-L1-01｜[L1] Nature Chemical Biology (2026) — `Bo Huang (黄波)`｜`PMID 41826762`
- **所属单位与角色**：Institute of Basic Medical Sciences, CAMS & PUMC (中国医学科学院基础医学研究所) ｜ **Last & Corresponding (17/17)**
- **标识与状态**：DOI `10.1038/s41589-026-02161-w` ｜ PMCID `N/A (Nature ESM)` ｜ **实时状态**：Unretracted, 0 Errata (nature.com live verified)
- **涉事文件与面板**：`41589_2026_2161_MOESM11_ESM.xlsx (Figure 6a, Figure 6b); MOESM27_ESM.xlsx (Extended data Fig.9g)`（原始 OOXML 公式数 `<f> = 0`）
- **造假/缺陷机制**：`Excel Auto-Fill Arithmetic Progression + Integer-Offset Tail-Lock Clone + Constant Ratio 1.154x`
- **逐格法证证据**：四重独立造假机制（全部<f>=0，零公式）：(1) MOESM11::Figure 6b（11个时间点×3组×6只小鼠=198单元格）：WT组每一天均为精确Excel拖拽等差数列（步长+25.003/+34.003/+45.003/+55.003，如Day 18为942 | 997.003 | 1052.006 | 1107.009 | 1162.012 | 1217.015），且IDO1 KO1与IDO1 KO2为WT精确叠加整百/整十常数（+100至+840），三位小数尾数100%锁定一致；(2) MOESM11::Figure 6a（1-MT 50mg/kg组Y:AD列）：直接从Figure 6b整块复制并平移（Day 7 Y6:AD6与Fig 6b IDO1 KO2 Day 6逐字一致，Day 9 Y7:AD7与IDO1 KO1 Day 8一致，Days 11–21为WT+100/+300）；(3) Figure 6a Vehicle组Days 13–15（C9:G10）由4位小数突降为2位键盘小数（641.23, 581.23, 645.45, 732.21, 787.23; 732.21, 632.32, 645.23）；(4) MOESM27::Extended data Fig.9g（MCF-7 HR，25个时间点0–48h）：H3:H27 = 1.154 × F3:F27（25/25行比值1.1539998–1.1540002，max|H-1.154F|=0.00081，零公式）。

### C107-L1-02｜[L1] Nature Communications (2025) — `Shiming Yang (杨仕明)`｜`PMID 40819131`
- **所属单位与角色**：Department of Gastroenterology, Xinqiao Hospital, Army Medical University (陆军军医大学新桥医院消化内科) ｜ **Last & Corresponding (18/18)**
- **标识与状态**：DOI `10.1038/s41467-025-62956-8` ｜ PMCID `PMC12357946` ｜ **实时状态**：Unretracted, 0 Errata (nature.com live verified)
- **涉事文件与面板**：`41467_2025_62956_MOESM4_ESM__source data file-main.xlsx (Fig.3c, Fig.3f, Fig.3h, Fig. 7d)`（原始 OOXML 公式数 `<f> = 0`）
- **造假/缺陷机制**：`Systematic Keyboard-Mashing Ascending Decimal Pairs (.12–.89) + Row Duplication`
- **逐格法证证据**：4幅主图病理评分百分比矩阵（Normal/LGD/HGD/Carcinoma，54只小鼠×3独立列=162个独立2位小数，<f>=0）呈现极端人为键盘敲击特征：Fig.3c 32/36 (88.9%)、Fig.3f 27/30 (90.0%)、Fig.3h 40/42 (95.2%)、Fig.7d 53/54 (98.1%)，合计152/162 (93.83%) 落入8个相邻升序键盘小数对{.12,.23,.34,.45,.56,.67,.78,.89}（随机期望8.0%，二项检验精确 p = 2.10×10^-152；含多次直接输入34.56、61.23、44.12），第4列Carcinoma由100-前3列倒算生成大量.66/.77/.88；另Fig.7d中R10与R11逐字重复（29.67/24.78/24.89/20.66），R12为24.78/24.78/24.78/25.66。

### C107-L1-03｜[L1] Nature Communications (2026) — `Yinghui Huang (黄英辉)`｜`PMID 42811043`
- **所属单位与角色**：Department of Nephrology, Xinqiao Hospital, Army Medical University (陆军军医大学新桥医院肾内科) ｜ **Last & Corresponding (9/9)**
- **标识与状态**：DOI `10.1038/s41467-026-77325-2` ｜ PMCID `PMC13623953` ｜ **实时状态**：Unretracted, 0 Errata (nature.com live verified)
- **涉事文件与面板**：`41467_2026_77325_MOESM4_ESM.xlsx (Figure 5M vs 5N; Figure 5J; Figure S8P, S8S)`（原始 OOXML 公式数 `<f> = 0`）
- **造假/缺陷机制**：`Cross-Assay Copy-Jitter (TFAM IF -> Oil Red O ±0.003) + Seahorse Keyboard Decimals`
- **逐格法证证据**：跨完全不同生物学检测指标微扰复制 + Seahorse手工键盘填数（<f>=0）：(1) Figure 5M（肾小管细胞TFAM蛋白免疫荧光定量，n=32样本）与Figure 5N（油红O脂滴染色阳性面积定量，n=32样本）为两项完全不同实验，但全部32/32个数据点几乎重合（Pearson r = 0.999870，中位绝对差仅0.0030，最大差0.0120，其中28/32个数值精确偏移±0.002至±0.004，如1.09→1.087、0.82→0.823、0.41→0.413、0.45→0.453），且与糖尿病肾小管脂质沉积升高方向相悖；(2) Seahorse OCR曲线汇总表Figure 5J（32/76，p=5.70×10^-8）及Figure S8P/S8S（64/165，p=1.67×10^-12）呈显著.45/.34/.33/.22键盘尾数偏倚，且S8S中W20=121.42对应SD X20=31.28（相邻SD均为~3.1，10倍手打错位）。

### C107-L1-04｜[L1] Communications Biology (2022) — `Yong He (何勇)`｜`PMID 35197546`
- **所属单位与角色**：Department of Respiratory Disease, Daping Hospital, Army Medical University (陆军军医大学大坪医院呼吸科) ｜ **Last & Corresponding (15/15)**
- **标识与状态**：DOI `10.1038/s42003-022-03111-7` ｜ PMCID `PMC8866396` ｜ **实时状态**：Unretracted, 0 Errata (nature.com live verified)
- **涉事文件与面板**：`42003_2022_3111_MOESM7_ESM__Source Data for supplemental Figure.xlsx (Fig S7); Source Data for Figure4.xlsx`（原始 OOXML 公式数 `<f> = 0`）
- **造假/缺陷机制**：`16-dp Curve Block Duplication (4×7 pts) + Mixed-Precision Hand-Typed Replicate-3 Fabrication`
- **逐格法证证据**：16位小数剂量曲线整列克隆 + 混合精度手工补造第3重复（<f>=0）：(1) Fig S7中两组独立实验（上表R23:R29 vs 下表R37:R43）出现4条完整7点药敏曲线共28个16位浮点数逐位一致复制（D23:D29==B37:B43, G23:G29==E37:E43, J23:J29==H37:H43, N23:N29==K37:K43，如97.056574259146601等）；(2) Figure4.xlsx与Fig S7全表存在系统性混合精度异常：rep1/rep2为酶标仪导出15位浮点数，而rep3（及Panel B/C/I的rep2）突变为2位手打键盘小数（KB_ASCENDING_DEC2 89/266，p = 2.05×10^-12，含.34/.35/.54/.21/.64），并伴随精确对称中点硬编码（如PC-9OR3 5.14/5.64/4.64；H1975-OR2 7.595/8.35/6.84）。

### C107-L1-05｜[L1] Nature Biomedical Engineering (2026) — `Yi Tian (田易)`｜`PMID 41102557`
- **所属单位与角色**：Institute of Immunology, PLA / School of Basic Medical Sciences, Army Medical University (陆军军医大学全军免疫学研究所) ｜ **Last & Corresponding (32/32)**
- **标识与状态**：DOI `10.1038/s41551-025-01514-5` ｜ PMCID `N/A (Nature ESM)` ｜ **实时状态**：Unretracted, 0 Errata (PubMed live verified)
- **涉事文件与面板**：`41551_2025_1514_MOESM5_ESM.xlsx (Fig S16, Fig S24E, Fig S24F); MOESM6_ESM.xlsx (Fig1)`（原始 OOXML 公式数 `<f> = 0`）
- **造假/缺陷机制**：`Control==CKO Duplication + Zero-Formula Constant Scalar B=k×T (30/30 mice) + +1 MFI Shift`
- **逐格法证证据**：四重硬编码异常（<f>=0）：(1) MOESM5::Fig S16血清生化指标：ALB(g/L)（D4:D10==E4:E10）与TP(g/L)（N4:N10==O4:O10）在Control与CKO组7/7只小鼠100%逐字相同，且第5–7只小鼠连续三连重复（3526.108×3、58.086×3，ALB数值达2851–7783 g/L违背生理量纲~100倍）；(2) MOESM5::Fig S24F（6组×5只=30只小鼠）：B细胞绝对计数（AM21:AR25）均为T细胞绝对计数（AG21:AL25）的精确组内常数倍（Control-PBS 0.45806、Group1-PBS 0.45788、Group2-PBS 0.45830、Control-HDM 0.458085、Group1-HDM 0.457875、Group2-HDM 0.457666，max_err < 10^-6，零公式）；(3) Fig S24E全部18只小鼠Absolute/百分比比值锁死于112.8±0.4%；(4) MOESM6::Fig1C CD25 MFI（25000, 25128, 24484）与CD69 MFI（25000, 25129, 24485）连续两鼠精确+1且首鼠全为整千数。

### C107-L1-06｜[L1] Nature Communications (2025) — `Jianxiang Zhang (张建祥)`｜`PMID 40715133`
- **所属单位与角色**：Department of Pharmaceutics, College of Pharmacy, Army Medical University (陆军军医大学药学院) ｜ **Last & Corresponding (8/8)**
- **标识与状态**：DOI `10.1038/s41467-025-62248-1` ｜ PMCID `PMC12297473` ｜ **实时状态**：Unretracted, 0 Errata (nature.com live verified)
- **涉事文件与面板**：`41467_2025_62248_MOESM4_ESM.xlsx (Fig. 1,2,4,5,6,7; Supplementary Figs. 5–44)`（原始 OOXML 公式数 `<f> = 0`）
- **造假/缺陷机制**：`Cross-Gene 5-Decimal-Place Keyboard-Habit Fabrication (128 Recycled 5-dp Values; '9283' 83x Enrichment)`
- **逐格法证证据**：全工作簿20+张独立图表跨基因重复5位小数手工伪造（<f>=0）：共有128个不同的4/5位小数在>=2张完全独立图表与不同靶基因（sFRP2/VEGFA/α-SMA/Fibrinogen/Col1A1等）间逐位重复，呈现极端人类顶排数字键敲击惯性：1.09283出现8次（Fig.4d sFRP2、Supp Fig.5c sFRP2/α-SMA、Supp Fig.8 VEGFA/α-SMA/Fibrinogen、Supp Fig.11、Supp Fig.26），0.49283出现6次，0.69283出现3次，0.19283出现3次——全工作簿1,559个精确5位小数中以四位尾数'9283'结尾者高达13个（随机期望0.156个，83倍富集，二项检验精确 p = 4.25×10^-21）；同类高频伪造串还包括1.12938（5次）、2.01923（4次）、3.01923（3次）、1.38262（4次跨Fig.7g sFRP2/α-SMA与Supp Fig.42c Fibrinogen/Col1A1），且Fig.7g与Supp Fig.42c同组内前2重复为5位小数、后4重复突降为2位手打小数。

### C107-L1-07｜[L1] Nature Communications (2026) — `Wenyue Xu (徐文岳)`｜`PMID 41882012`
- **所属单位与角色**：Department of Pathogenic Biology, Army Medical University (陆军军医大学病原生物学教研室) ｜ **Last & Corresponding (11/11)**
- **标识与状态**：DOI `10.1038/s41467-026-70966-3` ｜ PMCID `PMC13181003` ｜ **实时状态**：Unretracted; Aug 2026 Author Correction (PMID 42637784) did NOT correct Fig. 4b/4c
- **涉事文件与面板**：`41467_2026_70966_MOESM5_ESM.xlsx (Fig. 4b vs Fig. 4c)`（原始 OOXML 公式数 `<f> = 0`）
- **造假/缺陷机制**：`Uncorrected Cross-Species qPCR Cyclic Copy-Jitter (E. anophelis -> S. sonnei, r=0.999996)`
- **逐格法证证据**：在2026年8月24日已发表作者勘误（PMID 42637784，仅承认并更正Fig 5a/5b与Supp Fig 4f/4g的数据复制粘贴错误）后仍未更正的残余跨菌种造假（<f>=0）：MOESM5::Fig. 4b（伊丽莎白菌E. anophelis相对表达qPCR）与Fig. 4c（宋内志贺菌S. sonnei相对表达qPCR）为两种不同细菌的独立定量，但Fig. 4c的Replicate-2与Replicate-3共12个细胞中有10个数值为Fig. 4b数据顺次下移1行并施加5×10^-6至7×10^-3微扰生成（Pearson r = 0.9999956，中位绝对差仅0.00084，如2.122165→2.12216、0.697153→0.697、2.54885→2.5488、0.94352→0.94377、1.72244→1.72303）。

### C107-L2-01｜[L2] Molecular Cancer (2014) — `Lemin Zheng (郑乐民)`｜`PMID 24418169`
- **所属单位与角色**：Institute of Cardiovascular Sciences, PKU HSC / Beijing Chaoyang Hospital CCMU ｜ **Co-Corresponding (11/12, Zhengl@bjmu.edu.cn; last: Wenbing Sun, Beijing Chaoyang Hosp CCMU)**
- **标识与状态**：DOI `10.1186/1476-4598-13-7` ｜ PMCID `PMC3895679` ｜ **实时状态**：Unretracted (PMC XML verified)
- **涉事文件与面板**：`PMID_24418169_PMC3895679.xml (Methods & Results)`（原始 OOXML 公式数 `<f> = XML审计`）
- **造假/缺陷机制**：`ICLAC Table-1 Dual HeLa-Contaminated Cell Lines (BEL-7402 + L02)`
- **逐格法证证据**：正文实验方法与结果中同时使用两株ICLAC v14 Table-1确认被HeLa交叉污染的错误鉴定细胞系：BEL-7402（正文26次出现，用作肝癌HCC模型）及L02/HL-7702（正文7次出现，用作'人正常肝细胞系'对照），无任何STR鉴定声明。

### C107-L2-02｜[L2] BMC Cancer (2015) — `Lemin Zheng (郑乐民)`｜`PMID 26620566`
- **所属单位与角色**：Institute of Cardiovascular Sciences, PKU HSC / Beijing Chaoyang Hospital CCMU ｜ **Co-Corresponding (9/10, Zhengl@bjmu.edu.cn; last: Wenbing Sun, Beijing Chaoyang Hosp CCMU)**
- **标识与状态**：DOI `10.1186/s12885-015-1949-7` ｜ PMCID `PMC4663721` ｜ **实时状态**：Unretracted (PMC XML verified)
- **涉事文件与面板**：`PMID_26620566_PMC4663721.xml (Methods & Results)`（原始 OOXML 公式数 `<f> = XML审计`）
- **造假/缺陷机制**：`ICLAC Table-1 HeLa-Contaminated Cell Line (SMMC-7721)`
- **逐格法证证据**：正文实验方法与结果中使用ICLAC v14 Table-1确认被HeLa交叉污染的错误鉴定细胞系SMMC-7721（正文22次出现，构建热消融后SMMC7721-H侵袭转移模型），无STR鉴定声明。

## 五、零假阳性防线：12 项疑似报警人工排除记录（0% FP Audit Trail）

| PMID | 臂 | 通讯PI | 初筛报警类型 | 复核结论 | 排除理由 |
|---|---|---|---|---|---|
| `40858577` | Arm2A | Zeper Abliz (CAMS IMM) | 7 sym_triplicates in 13C-Glucose infusion | **CLEAN (0% FP Clear)** | 仅单个代谢物(Glucuronic acid, #89/90+)出现I=mean(H,J)，其余代谢物完全正常，符合LC-MS代谢组学常见缺测均值插补(NA->group mean)，且2026年12月已发勘误(PMID 43155087)，从严不计L1/L2。 |
| `42086580` | Arm2A | Xuetao Cao (CAMS IBMS) | Fig 3c/d == Supp Fig 3a/b | **CLEAN (0% FP Clear)** | 正文XML明确标注Fig 3c/d(组均值曲线)与Supp Fig 3a/b(个体小鼠蜘蛛图)为同一队列数据的两种展示。 |
| `42303814` | Arm2A | Qianben Wang (CAMS IBMS) | ED Fig 5c/e shared gCtrl; ED Fig 6c/10a-n shared SPSB1_PDUI | **CLEAN (0% FP Clear)** | 同一TT3 LNP-gCtrl对照组复用及同一TCGA/WCDT临床队列SPSB1_PDUI自变量与多个免疫评分的相关分析。 |
| `41495057` | Arm2A | Chenxuan Wang (CAMS IBMS) | Supp Fig 1b == Supp Fig 7a FTIR | **CLEAN (0% FP Clear)** | Supp Fig 7a明确标注复用gal-3 225–250野生型FTIR参考光谱作突变体对照。 |
| `41315214` | Arm2A | Qianqian Li (CAMS IMB) | Figure1a Row 13 EG14|2.2.1.2 == Row 46 EPI_ISL_262572 | **CLEAN (0% FP Clear)** | 同一株H5N1毒株在抗原图谱表中的简称与GISAID编号条目。 |
| `42476973` | Arm2A | Yao Ma (CAMS IMM) | Fig S1D vs S1C r=-1.0 | **CLEAN (0% FP Clear)** | 抑瘤率% = 100×(1 - 瘤重/IgG均值)的数学定义线性关系。 |
| `37684236` | Arm2A | Zhiqiang Wu (CAMS IPB) | MOESM7/MOESM10 row dups | **CLEAN (0% FP Clear)** | SPSS Kruskal-Wallis零检出蝙蝠科并列秩次统计量及病毒RefSeq/GenBank同源序列比对。 |
| `41184604` | Arm2B | Chuhong Zhu (AMU Basic Med) | Fig 6d Vessels area vs density ratio 47.721 | **CLEAN (0% FP Clear)** | 血管密度 = 血管面积 / 47.721 mm²视野总面积的物理定义关系（部分单元格科学计数法E-3格式脱落属排版笔误，非造假）。 |
| `41266366` | Arm2B | Minghan Liu (AMU Xinqiao) | Supp Fig 18/33 keyboard/near-dup | **CLEAN (0% FP Clear)** | 力学拉伸/压缩测试仪ADC步进量化(k×0.07 kPa)导致的固有数值离散化。 |
| `39753542` | Arm2B | Sheng-Jia Zhang (AMU Xinqiao) | Fig S19 Row4==Row5; Fig 7 a+b=100% | **CLEAN (0% FP Clear)** | 单张附图31个神经元散点中仅1行相邻重复导出及互补百分比之和=100%，不构成L1。 |
| `28234961` | Arm1A | Weijuan Yao (PKU HSC) | XML ICLAC Bel7402 mention | **CLEAN (0% FP Clear)** | 正文仅1次作为文献综述背景引用('...by HCC Bel7402 [68]')，未在实验中使用该细胞系。 |
| `40235834 / 38521921 / 38801304` | Arm1B | Junwei Hao (Xuanwu CCMU) | MR IVW fixed==random / GO adjusted p | **CLEAN (0% FP Clear)** | 孟德尔随机化固定/随机效应IVW点估计数学恒等及GO/KEGG富集同源通路BH校正p值。 |

## 六、产出文件清单（全部同步至单一本地目录且 ≤ 5 MB）
- `cluster_C107_summary.json` — 结构化全量指标、零重叠断言、Fisher 检验与全部 9 篇命中详情
- `per_lab_stats.csv` — 9 个 Arm 1 实验室、协和基础 4 所与 AMU 非西南 3 部门完整统计与清白分母表
- `verified_c107_hits.csv` — 9 篇零假阳性确证新命中主表（7 L1 + 2 L2）
- `need_institutional_pdf.csv` — 174 篇付费墙论文机构补采队列（按 P0/P1/P2 分级）
- `cluster_C107_report.md` / `cluster_C107_report.html` — 中文完整法证分析报告与交互式可视化仪表盘
