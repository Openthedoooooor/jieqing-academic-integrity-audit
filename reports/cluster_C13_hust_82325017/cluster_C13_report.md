# Cluster C13 学术诚信取证审计报告：华中科技大学同济医学院 `82325017` / *Nature Aging* 2026 种子课题组及一至三环扩展审计

> **生成时间 (UTC)**：2026-12-15T18:07:52Z  |  **审计引擎**：`excel_formula_rng_hunter.py` (F1–F6 含 1/81 理性晶格守卫 + 排列不变排序行恒差检验 + 精确仿射锁检验) + `vector_excel/excel_forensics.py` + 人工逐单元格原始 XML/OpenPyXL 复核  |  **严格零假阳性准则**：每一条阳性命中均经过原始 `.xlsx` 单元格与公式 XML 人工复核，所有阴性洁净论文与同名消歧均完整计入分母。

## 一、核心结论摘要（Executive Summary）

本次 Cluster C13 专项审计以未撤稿 *Nature Aging* 2026 种子论文 `PMC12823430`（`DOI: 10.1038/s43587-025-01028-4`，含 NSFC 杰青项目 `82325017`）为起点，对其全篇全部 **13 个 Source Data `.xlsx` 工作簿**进行了无死角复核，并严格围绕**通讯作者鲁友明（Youming Lu）**与 **`82325017` 负责人朱铃强（Ling-Qiang Zhu）**双核心课题组（Ring 1）、**同济医学院核心合作者**（Ring 2）及 **同济医学院其他独立课题组基线**（Ring 3）开展了大规模公开 Source Data 抓取与取证，共计深度扫描 **55 篇论文 / 271 个 `.xlsx` 工作簿**（并检录 164 篇需机构 PDF 权限的纯 Ring 1/2 论文至 `need_institutional_pdf.csv`）。

### 关键发现总览

1. **种子论文 `PMC12823430` 全篇复核新发现（第 3 重铁证）**：除前期已确认的 `MOESM16 ED Fig. 2b vs 2c`（45/48 行置换恒差）及 33 组横向行恒差外，本轮全篇 13 份 `.xlsx` 审计在 **`MOESM15`、`MOESM16`、`MOESM21` 全部 13 张 Morris 水迷宫工作表**中，新发现了 **298 组同组同日（逃避潜伏期, 游泳距离）数据行严格服从精确仿射方程 `游泳距离(cm) = 10.09 × 潜伏期(s) + c`（精度达 `0.001 cm`）**——其中 **81 行截距 `c = 0.000`**（每只小鼠游泳速度精确锁定 `10.090 cm/s`、零个体速度方差！）、**217 行具有非零固定组内截距 `c`**。其余 10 份工作簿经核查为正常数据（含 16-bit ADC 步长 `0.061035` 与正常 SD/SEM 换算）。
2. **Ring 1 种子课题组（鲁友明 + 共同一作何奥迪 + 罗玲莉）新捕获未撤稿 L1 铁证**：**`PMID: 40210897`**（*Nature Communications* 2025，`DOI: 10.1038/s41467-025-58591-y`，通讯作者 `Dan Liu` / `Aodi He` / `Youming Lu`，`lastModifiedBy: 玲莉 罗`）检出**三重独立 L1 铁证**：
   - **`Figure 8`（`Fig. 8d` 光纤光度 `ΔF/F`，`N=20`）**：全部 **160/160 个非零时间点**严格满足 `|Mean(t)| / SEM(t) ≡ 4.472136 = √20`（标准差 `0.00000`，即每帧 `SD(t) ≡ |Mean(t)|`、`CV ≡ 100%`）；
   - **`Figure 4`（`Fig. 4k` `ACSF` `A22:A29`）vs `Supplementary Figure 15`（`S Fig. 15d` `CMS` `B27:B34`）**：连续 **8/8 个 4 位小数测量值**严格满足 `CMS = ROUND(0.60 × ACSF + 5.00, 2)`，最大舍入残差仅 `0.0045`（零舍入误差！）；
   - **`Figure 1`（`Fig. 1c` vs `Fig. 1d` 相关性散点图，50 个点）**：`35/50` 个 4 位小数完全照搬 `Fig. 1c`，其余 **`15/50` 个点被精确施加 2 位小数人为微调**（低 X 端统一减 `-0.03~-0.05`、高 X 端加 `+0.01~+0.04`，其中 12/15 点完整保留原第 3–4 位小数），使 Pearson 相关性 `r` 从 `0.8710`（`R²=0.7586, p=2.01×10⁻¹⁶`）人为推高至 `0.8933`（`R²=0.7980, p=2.73×10⁻¹⁸`），`p` 值缩小 **73.5 倍**！
3. **Ring 2 同系核心合作者（华中科大病理生理学系 `Hao Li` [种子论文第 11 作者] & `Ping Liu`）新捕获未撤稿 L1 铁证（含活体 Excel 造假公式泄露！）**：**`PMID: 41735301`**（*Nature Communications* 2026，`DOI: 10.1038/s41467-026-69924-w`，4 份命中工作簿 `creator/lastModifiedBy` 均为通讯作者 **`Ping Liu`**）检出**四重独立 L1 铁证**：
   - **活体造假公式泄露（F2 级吸烟枪）**：`MOESM17 :: a-traces!AE27:AE46`（`odr-7;sid-1` 组第 8 号线虫）连续 **20 个单元格直接保留未粘贴数值的活体公式 `=AF27+0.03` 至 `=AF46+0.03`**（将相邻第 9 号线虫钙信号整段加 `+0.03` 伪造而成，第 47 行起恢复独立数值！）；
   - **`MOESM7 :: e-traces!AE37:AF55`**：连续 **19 帧** 4 位小数精确满足 `AF = AE + 0.0400`（14 帧）与 `AF = AE + 0.0800`（5 帧）；
   - **`MOESM6 :: b-traces`**：**3 条完整 100 帧线虫钙轨迹**从 `AL` 正常进食组（Cols 5, 10, 11）整列复制到 `fasting 6h` 禁食组（Cols 40, 41, 42）；
   - **`MOESM18 :: e!C12:D17`**：`Fasted` 与 `PA14+Fasted` 6 对 5 位小数数值**全部保留完全相同的后 4 位小数后缀**（仅第一位小数减 `-3.2, -0.2, -1.9, -2.2, -0.2, -1.2`）！
4. **Ring 3 同济医学院其他独立课题组基线（37 篇）新捕获 3 篇未撤稿 L1 铁证（其中 1 篇为 *Nature Medicine* 2026 一期临床试验！）**：
   - **`PMID: 41781710`**（*Nature Immunology* 2026，同济基础医学院免疫学系 `Ning Wu`）：`MOESM12` 中全身敲除队列 `5d`（`WT LPS / KO LPS`）与中性粒细胞条件敲除队列 `5i`（`Xkr8fl/fl LPS / Xkr8fl/fl Ly6G-Cre+ LPS`）**全部 14/14 只小鼠数值 100.000% 逐格完全相同**（同文件 `5b≠5g`、`5c≠5h` 证实两者确为独立队列）；
   - **`PMID: 42722888`**（*Nature Medicine* 2026，同济协和医院风湿免疫科 `Qiubai Li` / `Anbin Huang` 等，SLE 双抗一期临床试验）：`MOESM6 :: f Proteinuria`（`Figure 4f` 绘图源数据，由 `openpyxl` 于 2026-06-18 生成、`lastModifiedBy: Jason Xu`）仅患者 **P1** 与真实医院检验表 **`MOESM4 :: ST13-Kidney Biomarkers`** 一致，**P2–P12 的全部 24h 尿蛋白、UPCR、eGFR 数据均被合成的整十/整百等差数列覆盖，直接与论文自身的 `ST13` 临床原始记录矛盾甚至颠倒疗效**（例如 P12 真实 24h 尿蛋白由 `192` 恶化近 5 倍至 `925 mg/24h`，而 `Fig. 4f` 源数据伪造为每月 `-50` 的平滑下降 `600→120`；P2 真实 eGFR 由 `50.82` 降至 `49.04`，而 `Fig. 4f` 伪造为正常上升 `95→107`；且 9/9 随访患者 `M6→M9` eGFR 同步下降精确 `-1`、`M9→M12` 同步上升 `+2/+3`！）；
   - **`PMID: 42971974`**（*Nature Communications* 2026，华中科大生命学院 `Peng Chen` / `Bi-Feng Liu` 与同济附属湖北省妇幼保健院 `Dongjuan Chen`）：`MOESM11 :: Supplementary Fig 15`（`S Fig. 15f`）5 个独立制备批次中，**10/12 芯片**满足 `Batch 5 = Batch 4 + 0.3`、**8/12** 满足 `Batch 4 = Batch 3 + 0.4`、**9/12** 满足 `Batch 5 = Batch 3 + 0.7`。
5. **同济医学院之外的非同济同名消歧池（4 篇，严格剔除出 Ring 1–3 分母）**：在华中科大生命学院（CLST）`Dan Liu` 同名论文 **`PMID: 39134903`**（*Nature Metabolism* 2024，华中科大 `Yu Xue` & 川大 `Da Jia`）中另附带检出 1 例 L1/L2 块复制（`MOESM19 :: ED Fig. 8i` `F5:F10 == F11:F16` 连续 6 个 3 位小数 Mander's 共定位系数在同组内首尾相接重复粘贴）。
6. **聚类富集效应与历史勘误/撤稿画像**：
   - **核心病理生理学系集群（Seed + Ring 1 + Ring 2，严格去同名）** L1 阳性率高达 **`21.4%`（3/14；剔除种子论文后为 `15.4%`，2/13）**，其中病理生理学系内部高达 **30.0%（3/10）**，而同为 Ring 2 合作者的药理学系 **陈建国（Jian-Guo Chen）课题组 4/4 篇（0.0%）全部洁净**；
   - **同济医学院其他独立课题组基线（Ring 3）** L1 阳性率为 **`8.1%`（3/37；34/37 = 91.9% 洁净）**；核心群组较院系基线呈现 **`2.64×`** 富集（剔除种子后 **`1.9×`**）；
   - **历史勘误与撤稿记录**：Ring 1 核心团队在 Retraction Watch 中撤稿为 **0 篇**，但在 2016–2026 年的 **159 篇** PubMed 论文中已累计发生 **11 篇独立勘误（Errata）**（含 `82325017` 资助的 2 篇勘误，其中 2026 年 *Nature Neuroscience* `PMID: 41254283` 刚因「提交草稿版 Source Data」于 2026 年 6 月被 Nature 制作团队 `MC_DD5` 紧急替换 Source Data！）；同时 Retraction Watch 全库证实华中科大生物医学类撤稿中 **`95.4%`（`288/302`）** 集中于附属医学院及临床医院系统。

---

## 二、两篇种子论文完整元数据核查

### 2.1 种子论文 #1：`PMC12823430`（*Nature Aging* 2026，Grant `82325017`）

| 字段 | 核实详情 |
| :--- | :--- |
| **PMID / PMCID / DOI** | `PMID: 41419665` / `PMC12823430` / `DOI: 10.1038/s43587-025-01028-4` |
| **期刊与年份** | *Nature Aging* (2026) |
| **论文标题** | Allosteric activation of a cell-type-specific GPR120 inhibits amyloid pathology of Alzheimer's disease |
| **共同第一作者 (4人)** | `Aodi He` (ORCID `0009-0006-7100-3323`, 华中科大解剖学系)、`Yue Wang` (华中科大病理生理学系)、`Yuhang Shen` (华中科大解剖学系)、`Zhiqiang Dong` (ORCID `0000-0001-6259-915X`, 华中农业大学) |
| **通讯作者 (2人)** | **鲁友明 (`Youming Lu`)** (#15, `lym@hust.edu.cn`, ORCID `0000-0002-6754-4411`, 华中科大脑医学创新中心/病理生理学系) ；**张启发 (`Qifa Zhang`)** (#14, `qifazh@mail.hzau.edu.cn`, ORCID `0000-0003-2693-2685`, 华中农业大学) |
| **杰青基金 `82325017` 归属** | **朱铃强 (`Ling-Qiang Zhu`)** (#13 作者, `zhulq@mail.hust.edu.cn`, 华中科大基础医学院病理生理学系) |
| **标注 NSFC 基金号** | `82430044`, `32421003`, `82271486`, `82325017` |
| **全部 ESM 附件 (22个)** | PDF 6个 (`MOESM1,2,8,11,19,22`)；MP4 3个 (`MOESM3,4,5`)；**Excel Source Data 13个 (`MOESM6, 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 20, 21`) — 已 100% 审计完毕** |

#### `PMC12823430` 全篇 13 个 `.xlsx` 工作簿逐一审计结论
- **确认 L1 造假的工作簿（3 个：`MOESM15`、`MOESM16`、`MOESM21`）**：
  1. **【本轮新发现】精确 `10.09×` 仿射速度锁（298 组小鼠行）**：横跨全部 13 张 Morris 水迷宫工作表（`ED Fig. 1d, 1e, 1f, 1g, 2b, 2c, 2d, 2e, 2f, 2g, 2h, 2i, 9e-f`），同组同日的 `(Escape Latency, Swimming Distance)` 严格满足 `Distance(cm) = 10.09 × Latency(s) + c`（精度 `0.001 cm`），其中 **81 行** `c = 0.000`（如 `70.2 s → 708.318 cm`、`82.3 s → 830.407 cm`），**217 行**具有精确组常数截距 `c ≠ 0`（如 `ED Fig. 1d` `c = -51.200`、`ED Fig. 1e` `c = -27.734`）。所有实验动物个体间游泳速度方差恒等于零，在真实活体行为学实验中物理上不可能发生。
  2. **`MOESM16 ED Fig. 2b` vs `2c` 置换恒差**：独立复现验证 **45/48 行**在列置换后满足精确恒定平移（如 `C57/Vehicle Day 1` 全部 11 只小鼠置换后精确 `+2.000 cm` 至 `0.001 cm`）。
  3. **`MOESM15` & `MOESM16` 横向行恒差与整行克隆**：确认 **33 组以上**横向恒差/完全复制行（`-92.572 cm` 15/15 鼠、`+99.680 cm` 14/15 鼠、`+80.087 cm` 14/15 鼠、`+17.000 cm` 11/11 鼠、`ED Fig. 2f` Day 5 11/11 完全复制及 `ED Fig. 1b` 19 组体重恒差行）。
- **经核查确认无异常的工作簿（10 个）**：`MOESM6, 7, 9, 10, 12, 13, 14`（`Fig. 7c/7f` 差值步长为 16-bit ADC 量化步长 `1000/16384 = 0.061035`）、`MOESM17`（`3h-i` 比值 `0.5` 为 `SD/SEM` 且 `n=4`）、`MOESM18`、`MOESM20`。

### 2.2 种子论文 #2：`10.1038/s41586-022-04782-2`（*Nature* 2022，与华中科大无关联）

- **PMID / PMCID / DOI**：`PMID: 35650441` / `PMC9837982` / `DOI: 10.1038/s41586-022-04782-2`
- **标题**：*Spatiotemporal dynamics of noradrenaline during learned behaviour*
- **共同第一作者**：`Vincent Breton-Provencher`（`vincent.breton-provencher@cervo.ulaval.ca`，MIT Picower Institute / 加拿大拉瓦尔大学 CERVO，亦为共同通讯作者）、`Gabrielle T Drummond`（MIT）
- **中间作者**：`Jiesi Feng`、`Yulong Li`（北京大学生命科学学院）
- **末位/通讯作者**：`Mriganka Sur`（`msur@mit.edu`，MIT Picower Institute for Learning and Memory）
- **关联说明**：该论文为 MIT / 拉瓦尔大学 / 北京大学合作成果，与华中科技大学同济医学院集群无任何作者或基金交集，已按任务指令完整建档。

---

## 三、Ring 1 / Ring 2 / Ring 3 严格消歧分层统计与聚类对比

> **严格身份消歧说明**：在原始自动化抓取的 55 篇论文中，本审计通过逐篇核验 PubMed 邮箱与院系单位，排除了 2 类常见文献计量陷阱：(a) 仅共享多中心重大项目 `32421003` 但不含鲁友明/朱铃强的 2 篇论文（`41922393` 归入 Ring 3 同济药理学系；`41688711` 归入非同济 CLST 池）；(b) 华中科大校内同名异人论文 7 篇（同济医院妇瘤/肿瘤科 `Dan Liu` `tj_liudan@tjh.tjmu.edu.cn` 3 篇与骨科 `Hao Li` 1 篇归入 Ring 3 同济基线；华中科大生命学院 CLST `Dan Liu` 2 篇与光电国重 `Hao Li` 1 篇归入非同济池，不污染 Ring 2 与 Ring 3 分母）。

| 审计层级（严格去同名） | 审计论文数 | 审计 `.xlsx` 数 | L1/L2 确认命中数 | 洁净 (CLEAN) 论文数 | 阳性率 (%) | 代表命中 PMID |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Seed（种子论文）** | 1 | 13 | **1** | 0 | **100.0%** | `41419665` (`PMC12823430`) |
| **Ring 1（鲁友明/朱铃强种子组其他论文）** | 8 | 21 | **1** | 7 | **12.5%** | `40210897` (*Nat Commun* 2025) *(另 `41254283` 已于 2026-06 勘误替换)* |
| **Ring 2（同济基础医学院核心合作者）** | 5 | 46 | **1** | 4 | **20.0%** | `41735301` (*Nat Commun* 2026，活体公式泄露) |
| **合计：Seed + Ring 1 + Ring 2 核心群组** | **14** | **80** | **3** | **11** | **21.4%** *(去种子 15.4%)* | 全部 3 篇均位于**病理生理学系/脑医学中心** |
| **Ring 3（同济医学院其他独立课题组基线）** | 37 | 154 | **3** | 34 | **8.1%** | `41781710` (*Nat Immunol* 2026)、`42722888` (*Nat Med* 2026)、`42971974` (*Nat Commun* 2026) |
| **非同济华中科大同名消歧池（剔除出基线）** | 4 | 37 | 1 | 3 | 25.0% | 附带发现 `39134903` (*Nat Metab* 2024, CLST) |
| **总计（全部审计样本）** | **55** | **271** | **7** *(6篇L1 + 1篇L1/L2)* | **48** | **12.7%** | 零假阳性，全部逐格复核 |

### 聚类比值与机构内部异质性
- **核心群组 vs 院系基线富集比**：`21.4% / 8.1% = ` **`2.64×`**（剔除种子论文后为 `15.4% / 8.1% = ` **`1.9×`**）。
- **系所级精准分化**：核心群组中全部 3 篇 L1 铁证论文（`PMC12823430`、`40210897`、`41735301`）均高度聚集于**同济基础医学院病理生理学系/脑医学中心**（系内阳性率 **3/10 = 30.0%**，且 `41254283` 刚因草稿 Source Data 发布勘误）；而同为 Ring 2 的**药理学系陈建国团队 4/4 篇（0.0%）全部洁净**。
- **同济医学院整体基线警示**：即便在排除了种子课题组及其合作者后，同济医学院其他独立课题组在 Nature 子刊的开源 Source Data 中仍存在 **8.1%（3/37）** 的未撤稿 L1 级数据异常，涵盖基础免疫（*Nat Immunol*）、转化临床试验（*Nat Med*）与医工交叉（*Nat Commun*），与 Retraction Watch 中华中科大生物医学撤稿 **95.4%（288/302）** 集中于医科/临床系统的历史结构高度吻合。

---

## 四、所有经逐单元格复核的未撤稿 L1/L2 阳性铁证详录

### C13-SEED-01｜`PMID: 41419665`（*Nat Aging* 2026，`DOI: 10.1038/s43587-025-01028-4`）— **[L1] Seed Extended Full-Paper Discovery (10.09x across MOESM15/16/21)**
- **归属层级与院系**：`Seed` ｜ HUST Tongji Medical College, Dept. Pathophysiology / Innovation Center for Brain Medical Sciences
- **第一作者**：Aodi He, Yue Wang, Yuhang Shen, Zhiqiang Dong
- **通讯作者**：Youming Lu (lym@hust.edu.cn, HUST), Qifa Zhang (qifazh@mail.hzau.edu.cn, HZAU)
- **命中工作簿与精确坐标**：`43587_2025_1028_MOESM15_ESM.xlsx; MOESM16_ESM.xlsx; MOESM21_ESM.xlsx` → `ALL 13 Morris Water Maze sheets (ED Fig. 1d-1g, 2b-2i, 9e-f); ED Fig. 1b; ED Fig. 2b vs 2c`
- **异常机制**：**Exact 10.09x Affine Speed Lock (NEW full-paper audit) + Permuted Constant Row Shift + Horizontal Row Offset**
- **逐格原始证据**：1) NEW FULL-PAPER AUDIT FINDING: 298 direct same-group/same-day (Escape Latency, Swimming Distance) mouse rows across ALL 13 MWM sheets obey Distance(cm) = 10.09 * Latency(s) + c to 0.001 cm precision (81 rows with exact c=0.000, e.g. 70.2->708.318, 82.3->830.407; 217 rows with exact group-constant intercept c!=0, e.g. c=-51.200 in ED Fig.1d, c=-27.734 in ED Fig.1e) — zero swim-speed variance! 2) MOESM16 ED Fig.2b vs 2c: 45/48 rows show exact constant shifts after bijective column permutation (e.g. exact +2.000 cm across 11/11 mice). 3) MOESM15/16: 33+ horizontal constant-offset / clone pairs (-92.572 cm 15/15 mice, +99.680 cm 14/15, +80.087 cm 14/15, +17.000 cm 11/11, ED Fig.2f 11/11 exact duplicate).
- **文件元数据取证 (`docProps/core.xml`)**：`creator=None; modified=2025-09-28..2025-10-25; 0 live formulas (paste-values)`

### C13-R1-01｜`PMID: 40210897`（*Nat Commun* 2025，`DOI: 10.1038/s41467-025-58591-y`）— **[L1] NEW UNRETRACTED RING 1 SMOKING GUN**
- **归属层级与院系**：`Ring1_SeedLab` ｜ HUST Tongji Medical College, Dept. Pathophysiology / Dept. Anatomy / Dept. Medical Genetics
- **第一作者**：Lingli Luo (#5 of PMC12823430), Wei Jing (#12 of PMC12823430)
- **通讯作者**：Dan Liu (liudan_echo@mail.hust.edu.cn), Aodi He (adhe@hust.edu.cn), Youming Lu (lym@hust.edu.cn)
- **命中工作簿与精确坐标**：`41467_2025_58591_MOESM6_ESM.xlsx` → `Figure 8 (Fig.8d B4:D164); Figure 4 (Fig.4k A22:A29) vs Supplementary Figure 15 (S Fig.15d B27:B34); Figure 1 (Fig.1c A36:C59 vs Fig.1d A63:B112)`
- **异常机制**：**Triple L1: Exact |Mean|/SEM=sqrt(20) Lock + Exact 0.60x+5 Affine Synthesis + Selective 15-Point Correlation Editing**
- **逐格原始证据**：1) Fig.8d (ΔF/F, N=20): ALL 160/160 non-zero frames satisfy |Mean(t)|/SEM(t) == 4.472136 = sqrt(20) (std=0.00000; i.e. SD(t)===|Mean(t)|, CV===100% at every frame; e.g. t=-1.95s Mean=0.030615309 SEM=0.006845791; t=-1.60s Mean=-0.278580401 SEM=0.062292471). 2) Fig.4k ACSF (A22:A29) vs S Fig.15d CMS (B27:B34): 8/8 consecutive 4-decimal measurements obey CMS = ROUND(0.60*ACSF+5.0, 2) with ZERO rounding discrepancy (max |err|=0.0045<0.005: 301.5298->185.92, 347.2856->213.37, 396.3378->242.80, 424.3446->259.61, 453.9261->277.36, 400.1640->245.10, 341.3971->209.84, 367.0758->225.25). 3) Fig.1c vs Fig.1d (50 points): 35/50 4-decimal points identical verbatim, 15/50 hand-modified by clean 2-decimal increments (-0.05..-0.01 at low X, +0.01..+0.04 at high X) preserving exact 3rd-4th decimal digits on 12/15 points (e.g. 0.7571->0.7171, 0.6448->0.6148, 0.7033->0.6533, 0.7489->0.7089, 0.6707->0.6207, 0.7474->0.7874), inflating Pearson r from 0.8710 (R2=0.7586, p=2.01e-16) to 0.8933 (R2=0.7980, p=2.73e-18, 73.5x p-drop).
- **文件元数据取证 (`docProps/core.xml`)**：`creator='admin'; lastModifiedBy='玲莉 罗'; modified='2025-02-03T13:40:25Z'`

### C13-R2-01｜`PMID: 41735301`（*Nat Commun* 2026，`DOI: 10.1038/s41467-026-69924-w`）— **[L1] NEW UNRETRACTED RING 2 SMOKING GUN (LIVE FORMULA LEAK)**
- **归属层级与院系**：`Ring2_CoreCollab` ｜ HUST Tongji Medical College, Dept. of Pathophysiology, Key Lab for Neurological Disorders
- **第一作者**：Hao Li (#11 author of PMC12823430, 39-paper co-author with Lu/Zhu) et al.
- **通讯作者**：Ping Liu (pingl@hust.edu.cn)
- **命中工作簿与精确坐标**：`41467_2026_69924_MOESM17_ESM.xlsx; MOESM7_ESM.xlsx; MOESM6_ESM.xlsx; MOESM18_ESM.xlsx` → `MOESM17::a-traces!AE27:AE46 (LIVE FORMULAS); MOESM7::e-traces!AE37:AF55; MOESM6::b-traces!Cols 5,10,11 vs 40,41,42; MOESM18::e!C12:D17`
- **异常机制**：**Quadruple L1: LIVE '=AF27+0.03' Fabrication Formula Leak + +0.04/+0.08 Trace Shift + 3x100-Frame Trace Clones + 5-Decimal Suffix-Locked Edits**
- **逐格原始证据**：1) LIVE FORMULA LEAK in MOESM17::a-traces!AE27:AE46 (Worm #8 of odr-7;sid-1): 20 consecutive cells contain live Excel XML formulas '=AF27+0.03' through '=AF46+0.03' adding +0.03 to adjacent Worm #9, reverting to independent floats at AE47. 2) MOESM7::e-traces!AE37:AF55 (ASH::sri-36): 19 consecutive 4-decimal frames satisfy AF = AE + 0.0400 (R37:R39, R45:R55) and AF = AE + 0.0800 (R40:R44). 3) MOESM6::b-traces: 3 entire 100-timepoint calcium traces from 'AL' (Cols 5, 10, 11) copied verbatim into 'fasting 6h' (Cols 40, 41, 42; 100/100 identical for 10==41 and 11==42; 100/100 multiset for 5==40). 4) MOESM18::e!C12:C17 (Fasted) vs D12:D17 (PA14+Fasted): all 6 five-decimal values share exact 4 trailing decimal digits with exact 1-decimal subtractions: 4.83561->1.63561 (-3.2), 3.59037->3.39037 (-0.2), 3.78522->1.88522 (-1.9), 5.08146->2.88146 (-2.2), 3.51413->3.31413 (-0.2), 3.57836->2.37836 (-1.2).
- **文件元数据取证 (`docProps/core.xml`)**：`ALL 4 files: creator='Ping Liu'; lastModifiedBy='Ping Liu'; modified='2026-01-12T09:33..09:40Z'`

### C13-R3-01｜`PMID: 41781710`（*Nat Immunol* 2026，`DOI: 10.1038/s41590-026-02456-z`）— **[L1] NEW UNRETRACTED RING 3 (TONGJI BASELINE) SMOKING GUN**
- **归属层级与院系**：`Ring3_OtherLab` ｜ HUST Tongji Medical College, School of Basic Medicine, Dept. of Immunology
- **第一作者**：Weixiang Liu et al.
- **通讯作者**：Ning Wu (School of Basic Medicine, Tongji Medical College, HUST) et al.
- **命中工作簿与精确坐标**：`41590_2026_2456_MOESM12_ESM.xlsx` → `Sheet '5d'!B3:C9 vs Sheet '5i'!B3:C9`
- **异常机制**：**Exact 14/14 Cross-Cohort Mouse Matrix Duplication (Global KO vs Neutrophil cKO)**
- **逐格原始证据**：MOESM12 panels 5b-5d test global Xkr8 KO (WT LPS vs KO LPS; 5b WT=19.35, 5c WT=4.7407) while panels 5g-5i test neutrophil-specific conditional KO (Xkr8fl/fl LPS vs Xkr8fl/fl Ly6G-Cre+ LPS; 5g=5.4, 5h=7.6108 — completely distinct cohorts). Yet Sheet '5d' (WT LPS: [7.2, 6.2, 8, 4.2, 6.4, 7, 8]; KO LPS: [2.6, 4.6, 1.6, 2.6, 4.6, 3.6, 6.4]) and Sheet '5i' (Xkr8fl/fl LPS vs Xkr8fl/fl Ly6G-Cre+ LPS) are 100.000% verbatim identical across ALL 14/14 mice in BOTH columns.
- **文件元数据取证 (`docProps/core.xml`)**：`creator='伟香 刘'; lastModifiedBy='伟香 刘'; modified='2026-01-29T10:54:33Z'`

### C13-R3-02｜`PMID: 42722888`（*Nat Med* 2026，`DOI: 10.1038/s41591-026-04572-7`）— **[L1] NEW UNRETRACTED RING 3 (TONGJI BASELINE) SMOKING GUN — CLINICAL TRIAL**
- **归属层级与院系**：`Ring3_OtherLab` ｜ HUST Tongji Medical College, Union Hospital, Dept. of Rheumatology & Immunology
- **第一作者**：Phase 1 SLE Bispecific CD3xCD19 Trial Team
- **通讯作者**：Qiubai Li, Anbin Huang (Union Hospital, Tongji Medical College, HUST) & Jason Xu et al.
- **命中工作簿与精确坐标**：`41591_2026_4572_MOESM6_ESM.xlsx vs 41591_2026_4572_MOESM4_ESM.xlsx` → `MOESM6::'f Proteinuria'!A3:M43 vs MOESM4::'ST13-Kidney Biomarkers'!A1:T95`
- **异常机制**：**Clinical Trial Source Data Contradiction & Synthetic Integer Progression Overwrite (P2-P12)**
- **逐格原始证据**：In MOESM6::'f Proteinuria' (Figure 4f Source Data, created via openpyxl 2026-06-18, lastModifiedBy 'Jason Xu'), Patient P1 matches the source-verified hospital CRF (MOESM4::ST13) 100% verbatim, but Patients P2-P12 are completely replaced by synthetic round-integer progressions that directly contradict MOESM4::ST13 and invert real clinical outcomes: (1) P12 24h urine protein: real ST13 WORSENED 4.8x (Screening=192 -> M2=329 -> M9=418 -> M12=925 mg/24h), whereas Fig.4f fabricates a linear -50/mo DROP (600, 480, 400, 350, 300, 250, 200, 150, 120); (2) P4 24h protein: real ST13 persistent nephrotic (6585 -> M5=5079 -> M6=5208 -> M12=2524), whereas Fig.4f fabricates linear -200/mo drop (2800, 2200, 1800, 1600, 1400, 1200, 1000, 800, 700); (3) P2 eGFR: real ST13 declined (50.82 -> M5=36.99 -> M9=34.94 -> M12=49.04), whereas Fig.4f fabricates rising normal values (95, 92, 98, 100, 102, 104, 106, 105, 107); (4) eGFR M6->M9->M12 across ALL 9/9 follow-up synthetic patients (P2,P3,P4,P6,P7,P8,P9,P11,P12) drops by EXACTLY -1 from M6->M9 and rises by +2 (7/9) or +3 (2/9) from M9->M12 in lockstep.
- **文件元数据取证 (`docProps/core.xml`)**：`MOESM6: creator='openpyxl', lastModifiedBy='Jason Xu', modified='2026-06-19T00:23:19Z'; MOESM4: creator='Xu, Jason', lastModifiedBy='Meenakshi S.K'`

### C13-R3-03｜`PMID: 42971974`（*Nat Commun* 2026，`DOI: 10.1038/s41467-026-77744-1`）— **[L1] NEW UNRETRACTED RING 3 (TONGJI BASELINE) SMOKING GUN**
- **归属层级与院系**：`Ring3_OtherLab` ｜ HUST CLST & Maternal & Child Health Hospital of Hubei Province, Tongji Medical College, HUST
- **第一作者**：Tao Xu et al.
- **通讯作者**：Peng Chen, Bi-Feng Liu (HUST CLST) & Dongjuan Chen (Maternal & Child Health Hospital, Tongji Medical College, HUST)
- **命中工作簿与精确坐标**：`41467_2026_77744_MOESM11_ESM.xlsx` → `Sheet 'Supplementary Fig 15'!I4:K15 (Supplementary Fig. 15f: Batch 3, Batch 4, Batch 5)`
- **异常机制**：**Exact Constant Cross-Batch Offset Lock (+0.4, +0.3, +0.7 across 12 Chips)**
- **逐格原始证据**：In Supplementary Fig. 15f (5 independent fabrication batches, n=12 chips/batch, R4:R15): Batch 5 == Batch 4 + 0.3 EXACTLY in 10/12 rows (R5..R11, R13..R15: 50.0->50.3, 50.4->50.7, 50.3->50.6, 50.1->50.4, 49.9->50.2, 50.5->50.8, 50.2->50.5, 50.3->50.6, 50.2->50.5, 50.1->50.4); Batch 4 == Batch 3 + 0.4 EXACTLY in 8/12 rows (R5..R10, R14..R15); Batch 5 == Batch 3 + 0.7 EXACTLY in 9/12 rows (including R12: Batch 3=49.6 -> Batch 5=50.3 even though Batch 4=51.2!).
- **文件元数据取证 (`docProps/core.xml`)**：`creator='HP'; lastModifiedBy='tao xu'; modified='2026-08-12T10:33:49Z'`

### C13-HUST-CLST-01｜`PMID: 39134903`（*Nat Metab* 2024，`DOI: 10.1038/s42255-024-01093-w`）— **[L1/L2] BONUS NEW UNRETRACTED NON-TONGJI HUST CLST HIT**
- **归属层级与院系**：`NonTongji_HUST` ｜ HUST College of Life Science and Technology (CLST)
- **第一作者**：HUST CLST & SCU West China Hospital Team (contains Dan Liu @ HUST CLST homonym)
- **通讯作者**：Yu Xue (xueyu@hust.edu.cn, HUST CLST) & Da Jia (Sichuan University)
- **命中工作簿与精确坐标**：`42255_2024_1093_MOESM19_ESM.xlsx` → `Sheet 'Extended Data Fig. 8i'!F5:F10 vs F11:F16 (Mander's overlap coefficients mTOR/LAMP1, β-OHB+, K147R)`
- **异常机制**：**Exact 6-Cell Verbatim In-Column Block Duplication (3-Decimal Floats)**
- **逐格原始证据**：In Extended Data Fig. 8i (Col F, 'β-OHB +, K147R', n=18 cells): F5:F10 = [0.393, 0.909, 0.621, 0.938, 0.698, 0.903] is duplicated verbatim back-to-back in F11:F16 = [0.393, 0.909, 0.621, 0.938, 0.698, 0.903] (6 consecutive 3-decimal Mander's coefficients pasted twice inside the same replicate column).
- **文件元数据取证 (`docProps/core.xml`)**：`creator='admin'; lastModifiedBy='DELL'; modified='2024-05-30T03:39:02Z'`

### 关键原始数据对照表（逐格实证）

#### 表 4A：Ring 1 `PMID 40210897`（*Nat Commun* 2025，鲁友明 + 何奥迪）`Fig. 4k ACSF` vs `S Fig. 15d CMS` 精确 `0.60x + 5.0` 仿射合成对照

| 序号 | `Figure 4!A22:A29` (`Fig.4k ACSF`) | 精确公式预测 `0.60 × x + 5.0` | `Supplementary Figure 15!B27:B34` (`S Fig.15d CMS` 实际值) | 舍入残差 (`实际 - 预测`) |
| :---: | :---: | :---: | :---: | :---: |
| 1 | `301.5298` | `185.9179` | **`185.92`** | `+0.0021` |
| 2 | `347.2856` | `213.3714` | **`213.37`** | `-0.0014` |
| 3 | `396.3378` | `242.8027` | **`242.80`** | `-0.0027` |
| 4 | `424.3446` | `259.6068` | **`259.61`** | `+0.0032` |
| 5 | `453.9261` | `277.3557` | **`277.36`** | `+0.0043` |
| 6 | `400.1640` | `245.0984` | **`245.10`** | `+0.0016` |
| 7 | `341.3971` | `209.8383` | **`209.84`** | `+0.0017` |
| 8 | `367.0758` | `225.2455` | **`225.25`** | `+0.0045` |

#### 表 4B：Ring 3 `PMID 42722888`（*Nat Med* 2026 SLE 一期临床试验）`MOESM4::ST13`（真实医院 CRF）vs `MOESM6::f Proteinuria`（`Figure 4f` 绘图源数据）核心矛盾摘录

| 患者与指标 | `MOESM4::ST13` 真实临床原始检验记录 | `MOESM6::f Proteinuria` (`Fig. 4f` 绘图源数据) | 临床方向影响 |
| :--- | :--- | :--- | :--- |
| **P1 24h尿蛋白 / UPCR / eGFR** | `1076, 819, 616, 81, 823...` / `90.9→114.3` | **100% 逐格一致** | 唯一保留真实数据的患者 |
| **P12 24h尿蛋白 (mg/24h)** | `BL=192 → M2=329 → M9=418 → M12=925` (**恶化 4.8 倍**) | `BL=600 → 480 → 400 → 350 → 300 → 250 → 200 → 150 → 120` (**每月 `-50`**) | **彻底颠倒临床恶化为大幅好转** |
| **P4 24h尿蛋白 (mg/24h)** | `BL=6585 → M5=5079 → M6=5208 → M9=3793 → M12=2524` | `BL=2800 → 2200 → 1800 → 1600 → 1400 → 1200 → 1000 → 800 → 700` (**每月 `-200`**) | **重度肾病综合征被平滑为线性缓解** |
| **P2 eGFR (mL/min/1.73m²)** | `BL=50.82 → M5=36.99 → M9=34.94 → M12=49.04` (**CKD 3期波动下降**) | `BL=95 → 92 → 98 → 100 → 102 → 104 → 106 → 105 → 107` | **肾功能不全被改写为正常且持续升高** |
| **P2,3,4,6,7,8,9,11,12 eGFR (`M6→M9→M12`)** | 9 位患者各具真实不规则小数波动（涨跌不一） | **全部 9/9 人同步 `M6→M9` 精确 `-1`，`M9→M12` 同步 `+2`（7/9）或 `+3`（2/9）** | 典型程序/人工合成等差占位数据 |

---

## 五、华中科技大学 Retraction Watch 基线与 Ring 1 历史 11 篇勘误清单

### 5.1 Retraction Watch 全库审计（共 `74,615` 条记录）
- **华中科技大学全校累计撤稿**：`454` 篇（其中医疗/临床附属单位 `291` 篇，占 `64.1%`）；
- **生物医学学科（BLS / HSC）撤稿**：`302` 篇，其中附属医院及同济医科单位 **`288` 篇（占比 `95.4%`）**；
- **2019–2026 年近年撤稿**：全校 `294` 篇（医科 `239` 篇，占 `81.3%`）；基础医学院系统 `17` 篇（病理生理/神经方向 `3` 篇）；
- **Ring 1 核心团队（鲁友明 / 朱铃强 / 何奥迪 / 沈宇航）Retraction Watch 撤稿数**：**`0` 篇**。

### 5.2 Ring 1 核心团队 2016–2026 年 11 篇已发表勘误（Errata）全清单

| 原论文 PMID | 年份 | 期刊 | 鲁友明 | 朱铃强 | 涉及基金 | 勘误 DOI | 核实摘要 |
| :--- | :---: | :--- | :---: | :---: | :--- | :--- | :--- |
| `41254283` | 2026 | *Nat Neurosci* | ✓ | ✓ | `82325017, 82401423, 82371403` | `10.1038/s41593-026-02356-3` | Nat Neurosci 2026 (Lu+Zhu+82325017): Author Correction (10.1038/s41593-026-02356-3) — 承认提交了草稿版 Source Data 而非最终核对版，Fig. 6n, o 与 ED Fig. 2a, m 图像错误；Nature 编辑部 MC_DD5 于 2026-06-11 替换了 MOESM6 |
| `39160208` | 2024 | *Cell Discov* | ✓ | ✓ | `82325017, 82371403, 82030032` | `10.1038/s41421-025-00782-4` | Cell Discov 2024 (Lu+Zhu+82325017): Author Correction (10.1038/s41421-025-00782-4) — Supp Fig. S12d 脑片免疫荧光染色图误贴其他脑片图像 |
| `34702328` | 2021 | *Mol Neurodegener* | ✓ | — | `—` | `10.1186/s13024-023-00607-6` | Mol Neurodegener 2021 (Lu): Correction (10.1186/s13024-023-00607-6) |
| `33398092` | 2021 | *Cell Death Differ* | ✓ | ✓ | `81700789, 81701653, 31330036` | `10.1038/s41418-024-01290-w` | Cell Death Differ 2021 (Lu+Zhu): Correction (10.1038/s41418-024-01290-w) |
| `33068460` | 2020 | *Aging Cell* | ✓ | ✓ | `—` | `10.1111/acel.70006` | Aging Cell 2020 (Lu+Zhu): Corrigendum (10.1111/acel.70006) |
| `32222058` | 2020 | *Aging Cell* | ✓ | — | `—` | `10.1111/acel.13327` | Aging Cell 2020 (Lu+Aodi He): Corrigendum (10.1111/acel.13327) — 涉及种子论文共同第一作者 Aodi He |
| `31959917` | 2020 | *Cell Res* | ✓ | ✓ | `—` | `10.1038/s41422-021-00492-y` | Cell Res 2020 (Lu+Zhu): Author Correction (10.1038/s41422-021-00492-y) |
| `28597200` | 2018 | *Mol Neurobiol* | ✓ | — | `81130079, 91232302, 81571078` | `10.1007/s12035-017-0672-6` | Mol Neurobiol 2018 (Lu): Erratum (10.1007/s12035-017-0672-6) |
| `27955702` | 2016 | *Acta Neuropathol Commun* | ✓ | ✓ | `R01 MH079407` | `10.1186/s40478-017-0423-y` | Acta Neuropathol Commun 2016 (Lu+Zhu): Erratum (10.1186/s40478-017-0423-y) |
| `40549156` | 2025 | *Cell Mol Life Sci* | — | ✓ | `82371443, 2023YFE0117600` | `10.1007/s00018-025-05914-3` | Cell Mol Life Sci 2025 (Zhu): Correction (10.1007/s00018-025-05914-3) |
| `38086513` | 2024 | *J Ethnopharmacol* | — | ✓ | `—` | `10.1016/j.jep.2025.119505` | J Ethnopharmacol 2024 (Zhu): Corrigendum (10.1016/j.jep.2025.119505) |

---

## 六、完整 55 篇审计样本名录（含全部 48 篇洁净 CLEAN 分母）

| 最终归属层级 | PMID | 年份 | 期刊 | 末位/通讯作者 | `.xlsx` 数 | 审计结论 | 备注 / 消歧记录 |
| :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| `Ring1_SeedLab` | `31541182` | 2021 | *Cell Mol Immunol* | Xiang-Ping Yang | 1 | CLEAN | Pure Ring 1 Seed Lab (Lu/Zhu/He/Shen) |
| `Ring1_SeedLab` | `33771994` | 2021 | *Nat Commun* | Ling-Qiang Zhu | 1 | CLEAN | Pure Ring 1 Seed Lab (Lu/Zhu/He/Shen) |
| `Ring1_SeedLab` | `35286657` | 2022 | *Neurotherapeutics* | Rong Liu | 1 | CLEAN | Pure Ring 1 Seed Lab (Lu/Zhu/He/Shen) |
| `Ring1_SeedLab` | `36496505` | 2022 | *Nat Commun* | Wen-Bo Zeng | 1 | CLEAN | Pure Ring 1 Seed Lab (Lu/Zhu/He/Shen) |
| `Ring1_SeedLab` | `40210897` | 2025 | *Nat Commun* | Youming Lu | 1 | **L1 (C13-R1-01)** | Pure Ring 1 Seed Lab (Lu/Zhu/He/Shen) |
| `Ring1_SeedLab` | `40549156` | 2025 | *Cell Mol Life Sci* | Bin Zhang | 5 | CLEAN | Pure Ring 1 Seed Lab (Lu/Zhu/He/Shen) |
| `Ring1_SeedLab` | `41254283` | 2026 | *Nat Neurosci* | Ling-Qiang Zhu | 2 | CLEAN | Post-erratum Source Data (2026-06-11 MC_DD5 replaced); live files CLEAN |
| `NonTongji_HUST` | `41688711` | 2026 | *Nat Chem Biol* | Jianfeng Liu | 14 | CLEAN | Excluded from Ring1 core (grant 32421003 only; PI Jianfeng Liu, HUST CLST) |
| `Ring3_OtherLab` | `41922393` | 2026 | *Nat Commun* | Mingfeng Li | 14 | CLEAN | Reclassified from Ring1 (grant 32421003 only; PI Mingfeng Li, Dept. Pharmacology, Tongji Medical College, HUST) |
| `Ring1_SeedLab` | `42538395` | 2026 | *Mol Psychiatry* | Ziyuan Guo | 9 | CLEAN | Pure Ring 1 Seed Lab (Lu/Zhu/He/Shen) |
| `Ring3_OtherLab` | `29712898` | 2018 | *Nat Commun* | Qing-Lei Gao | 9 | CLEAN | Reclassified from Ring2 (Dan Liu homonym @ Tongji Hospital Cancer Biology, PI Qing-Lei Gao) |
| `Ring3_OtherLab` | `33024092` | 2020 | *Nat Commun* | Qing-Lei Gao | 1 | CLEAN | Reclassified from Ring2 (Dan Liu homonym @ Tongji Hospital ObGyn, PI Qing-Lei Gao) |
| `Ring2_CoreCollab` | `37872351` | 2023 | *Nat Metab* | Jian-Guo Chen | 15 | CLEAN | True Tongji School of Basic Medicine Neuro/Pathophysiology/Pharmacology collaborator |
| `Ring2_CoreCollab` | `37985735` | 2023 | *Nat Metab* | Jian-Guo Chen | 13 | CLEAN | True Tongji School of Basic Medicine Neuro/Pathophysiology/Pharmacology collaborator |
| `Ring2_CoreCollab` | `38042894` | 2023 | *Nat Commun* | Jian-Guo Chen | 2 | CLEAN | True Tongji School of Basic Medicine Neuro/Pathophysiology/Pharmacology collaborator |
| `NonTongji_HUST` | `38413618` | 2024 | *Nat Commun* | Guangda Niu | 1 | CLEAN | Excluded from Ring2 (Hao Li homonym @ HUST WNLO Optoelectronics, PI Guangda Niu) |
| `NonTongji_HUST` | `38693116` | 2024 | *Nat Commun* | Luoying Zhang | 8 | CLEAN | Excluded from Ring2 (Dan Liu homonym @ HUST CLST, PI Luoying Zhang) |
| `NonTongji_HUST` | `39134903` | 2024 | *Nat Metab* | Yu Xue | 14 | **L1/L2 (C13-HUST-CLST-01)** | Excluded from Ring2 (Dan Liu homonym @ HUST CLST, PI Yu Xue & SCU Da Jia) |
| `Ring3_OtherLab` | `39284881` | 2024 | *Commun Biol* | Tian Ma | 5 | CLEAN | Reclassified from Ring2 (Hao Li homonym @ Tongji Hospital Orthopedics, PI Tian Ma) |
| `Ring3_OtherLab` | `41310329` | 2025 | *Nat Commun* | Yong Fang | 1 | CLEAN | Reclassified from Ring2 (Dan Liu homonym tj_liudan@tjh.tjmu.edu.cn @ Tongji Hospital, PI Yong Fang) |
| `Ring2_CoreCollab` | `41735301` | 2026 | *Nat Commun* | Ping Liu | 15 | **L1 (C13-R2-01)** | True Tongji School of Basic Medicine Neuro/Pathophysiology/Pharmacology collaborator |
| `Ring2_CoreCollab` | `43113625` | 2026 | *Signal Transduct Target Ther* | Jian-Guo Chen | 1 | CLEAN | True Tongji School of Basic Medicine Neuro/Pathophysiology/Pharmacology collaborator |
| `Ring3_OtherLab` | `41554743` | 2026 | *Nat Commun* | Jun Zhao | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41639090` | 2026 | *Nat Commun* | Zhiqiang Luo | 2 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41651821` | 2026 | *Nat Commun* | Hongjun Yu | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41654488` | 2026 | *Nat Commun* | Dejun Zhang | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41708645` | 2026 | *Nat Commun* | Hongjun Yu | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41720774` | 2026 | *Nat Commun* | Xiaochuan Wang | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41781710` | 2026 | *Nat Immunol* | Ning Wu | 12 | **L1 (C13-R3-01)** | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41844620` | 2026 | *Nat Commun* | Man Jiang | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41888139` | 2026 | *Nat Commun* | Ping Liu | 2 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `41927796` | 2026 | *Nat Metab* | Bo Huang | 11 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42014864` | 2026 | *Nat Cancer* | Weimin Wang | 2 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42103759` | 2026 | *Nat Commun* | Lu Gan | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42185305` | 2026 | *Nat Commun* | Jichao Qin | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42248891` | 2026 | *Nat Commun* | Jian-Zhi Wang | 4 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42310293` | 2026 | *Nat Commun* | Weimin Wang | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42393307` | 2026 | *Nat Aging* | Jinjin Zhang | 8 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42420321` | 2026 | *Nat Commun* | Tao Xu | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42477140` | 2026 | *Nat Cell Biol* | Zhiyin Song | 12 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42527588` | 2026 | *Nature* | Zheng Guo | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42717190` | 2026 | *Nat Commun* | Ding-Sheng Jiang | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42722888` | 2026 | *Nat Med* | Qiubai Li | 12 | **L1 (C13-R3-02)** | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42773104` | 2026 | *Nat Commun* | Chuan Qin | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42844331` | 2026 | *Nat Biomed Eng* | Hao Wu | 9 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42919905` | 2026 | *Nat Biomed Eng* | Bo Huang | 12 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42946743` | 2026 | *Nat Commun* | Wei Luo | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42971974` | 2026 | *Nat Commun* | Peng Chen | 5 | **L1 (C13-R3-03)** | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `42988793` | 2026 | *Nat Commun* | Xing Zeng | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `43039938` | 2026 | *Nat Commun* | Bobin Mi | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `43064703` | 2026 | *Nat Commun* | Kehan Song | 12 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `43078852` | 2026 | *Nat Commun* | Zhiqiang Luo | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `43108105` | 2026 | *Nat Commun* | Xiaoxv Yin | 1 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Ring3_OtherLab` | `43145078` | 2026 | *Nat Commun* | Bo Hu | 3 | CLEAN | HUST Tongji Medical College OTHER-lab baseline |
| `Seed` | `41419665` | 2026 | *Nat Aging* | Youming Lu | 13 | **L1 (C13-SEED-01)** | Seed Paper (PMC12823430, Nat Aging 2026; Lu & Zhang corr., Zhu grant 82325017) |

---

## 七、需机构 PDF 权限补扫清单与交付物索引
- 共整理去同名后的纯 Ring 1 与 Ring 2 非开源/无 `.xlsx` 论文 **`164` 篇**，已按规范导出至 `need_institutional_pdf.csv`。
- **全部 5 项规范交付物**：`cluster_C13_summary.json`、`verified_new_hits.csv`、`need_institutional_pdf.csv`、`cluster_C13_report.md`、`cluster_C13_report.html`。