# C16 专项集群扩展审计报告：中山大学附属第七医院 & 孙逸仙纪念医院 *Nature* (2024) 未撤稿 L1 种子课题组

> **生成时间 (UTC)**：2026-12-15T18:08:41Z | **审计团队**：Cluster-Expansion Specialist Team C16 | **执行环境**：R2 服务器只读复用 `excel_forensics.py v1.1` + `retraction_watch.sqlite` + 全量原始 XML / `openpyxl` / `xlrd` 逐单元格人工复核门禁（**零误报**）

## 核心摘要（Executive Summary）

围绕 Wave-2 发现的未撤稿主刊 *Nature*（2024-07-03）L1 种子论文 `10.1038/s41586-024-07620-9`（中山大学附属第七医院 **张常华、何裕隆**，孙逸仙纪念医院 **尹东**，共同一作 **陈恒星、李云、李华福**，共同通讯 **Axel Behrens**），C16 团队完成了三层深度审计：

1. **种子论文全量扩展（`10.1038/s41586-024-07620-9`）**：对官网全部 20 个 ESM 附件（含全部 12 份 Source Data `.xls` 与 6 份 Supplementary Tables）逐表复核，发现**12 份 Source Data 中有 10 份（`MOESM9, 11–19`）覆盖 25+ 个子图存在 L1 级伪造**（非 Wave-2 最初仅发现的 4 份）。其中包括 **13 张独立 6 位小数表**（合计 **1,165 单元格 / 6,954 位小数**，合并 $\chi^2 = 1218.93, P = 10^{-256.0}$）、**52 组跨 7 个独立动物实验的 6 鼠肿瘤体积整行复制**、**彗星实验周期-6 模板及 60/60 整列抄袭**、**激光微辐照定值偏移曲线**、**小鼠体重 3/6 鼠完全雷同**等。*Nature* 官网已于 2026-07-23 挂出 **Editor's Note**，但**截至本报告生成仍未撤稿**。
2. **跨年份主刊 *Nature* 连续三连击（2022 / 2024 / 2025）**：在 Ring 1（6 位种子作者 2016–2026 严格消歧的 426 篇论文）中，审计 41 篇含开放 Excel 的其他论文（120 个文件），**新确认 3 篇未撤稿 L1 铁证论文**（38/41 为核实 CLEAN）：
   - **主刊 *Nature* 2022 (`10.1038/s41586-022-04888-7`)**：与 2024 种子论文**完全一致的“保持 7–8 位小数尾数不变的零和整数偏移伪造”指纹**（`MOESM7::EDF 3b`），叠加 `MOESM15::EDF 11b` 相反药物间 14 位小数精准复制与 `-0.40/+0.10` 定值平移（官网已挂 Editor's Note，**未撤稿**）。
   - **主刊 *Nature* 2025 (`10.1038/s41586-025-09574-y`) — 【零 Editor's Note，完全未被发现！】**：第一作者 **李华福**（Source Data XML `lastModBy='李华福'`），共同作者 **陈恒星、张常华、Axel Behrens**。`MOESM12::EDF 2b`（`KPR172H/+C` 模型）与 `MOESM19::EDF 11b`（`KPF` 模型及不同载体）的 **42/42 单元格（7 基因 × 6 复孔，9–10 位小数）逐位 100.0% 完全相同**；且 `MOESM9::Fig 2b` 中高表达间质基因 `Fn1` 与 `S100a4` 归一值精确一致至 **7 位有效数字**（`max_rel_dev = 6.87e-8`）。
   - ***Advanced Science* 2024 (`10.1002/advs.202404994`) — 【零 Editor's Note，完全未被发现！】**：何裕隆课题组（`creator='鑫 何'`, `lastModBy='楠'`），`Figure 5` 原始 XML 13 位小数 qPCR Ct 值呈现锁定数位列与递增尾号 `922→932→942→952→962` 及 `Fn1` 9 位数字串错位插入（纯手工篡改铁证）。
3. **Ring 2 核心合作者 & Ring 3 两家附属医院其他课题组基线**：
   - **Ring 2（非 Ring 1 合作者论文）**：抓取 119 篇，审计 12 篇含 Excel 论文（47 文件），**12/12 全部核实 CLEAN（0 L1/L2）**。另据 Retraction Watch 记录，共同通讯 **Axel Behrens** 另一篇 *Nature* 2023（`10.1038/s41586-023-05771-9`）已于 2026-01-14 因机构调查确认数据操纵被撤稿。
   - **Ring 3（中山七院 & 孙逸仙纪念医院其他课题组 2019–2026 Nature Portfolio 开放基线）**：抽取 50 篇并审计 **37 篇含 Excel 论文**（188 文件；中山七院 19 篇、孙逸仙纪念医院 18 篇），**34/37 核实 CLEAN**（中山七院 17/19 CLEAN，孙逸仙纪念医院 17/18 CLEAN），但额外捕获 **3 篇独立课题组未撤稿 L1 铁证论文**（其中 **2 篇零 Editor's Note**）：
     - ***Nature Communications* 2025 (`10.1038/s41467-025-64066-x`) — 【零 Editor's Note】**（中山七院心理行为肿瘤研究中心 / SYSUCC）：`Figure S6A` 4 株不同肿瘤细胞系呈精确线性倍增（`r > 0.999998`）+ 跨细胞系基线完全一致 + `Figure 3F` 连续 14 个 PLA 计数原样复制。
     - ***Nature Cancer* 2025 (`10.1038/s43018-025-00937-y`) — 【已挂 Editor's Note，未撤稿】**（中山大学生命科学学院 / 附七院科研中心合作）：`Fig. 2i`（`IKE+Fer1`, `GPX4-WT/C75S`）与 `Fig. 4c`（`RSL3+Fer1`, `Mock/ZDHHC8-KO1`）**8/8 细胞活力复孔 100.0% 雷同**。
     - ***Nature Communications* 2026 (`10.1038/s41467-026-77923-0`) — 【零 Editor's Note】**（孙逸仙纪念医院麻醉科 / SYSUCC 麻醉科）：`sFig 4e` 全部 **30/30** 小鼠基强度阈值（Rheobase）精确等于 `sFig 4d` 60 pA 放电频率 × **0.500**（比值全落 `0.49991–0.50078`，与神经电生理规律完全相反！）并伴 Excel 自动填充拖拽错误（`61..67` 替代 `0..60 pA`）。

### 总盘点统计表（严格含 CLEAN 分母）

| 审计圈层 | 检索/筛选范围 | 审计含 Excel 论文数 | 审计 Excel 文件数 | 新确认未撤稿 L1 | 新确认 L2 | 核实 CLEAN 论文（分母） | 零 Editor's Note 新 L1 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **种子论文（扩展）** | `10.1038/s41586-024-07620-9` (*Nature* 2024) | 1 | 18 (12 SD + 6 ST) | *(种子扩展: 10/12 SD)* | 0 | 0 (2/12 SD 干净) | 0 (已挂 Editor's Note) |
| **Ring 1（6 位种子作者）** | 426 篇消歧论文（探测 307，付费墙 118） | **41** | 120 | **3** | 0 | **38 / 41** (92.7%) | **2** (*Nature* 2025, *Adv Sci* 2024) |
| **Ring 2（核心合作者）** | 7 位核心合作者 119 篇非 R1 论文 | **12** | 47 | **0** | 0 | **12 / 12** (100.0%) | 0 |
| **Ring 3 — 中山七院其他组** | 2019–2026 Nature Portfolio 开放基线 | **19** | 99 | **2** | 0 | **17 / 19** (89.5%) | **1** (*Nat Commun* 2025) |
| **Ring 3 — 孙逸仙纪念其他组** | 2019–2026 Nature Portfolio 开放基线 | **18** | 89 | **1** | 0 | **17 / 18** (94.4%) | **1** (*Nat Commun* 2026) |
| **非种子合计（Ring 1–3）** | 全圈层去重开放 Excel 审计 | **90** | **355** | **6** | **0** | **84 / 90** (93.3%) | **4 / 6** |

---

## 一、种子论文 `10.1038/s41586-024-07620-9`（*Nature* 2024）全量残余附件深度审计

官网共发布 20 个附件：`MOESM1–2` 为补充 PDF，`MOESM3–8` 为补充数据表（其中 `MOESM3/5/6` 为真实 LC-MS/MS 蛋白质组学表格，`MOESM7` 临床随访时间与 `Fig 4h`/`EDF 10b` KM 曲线一致），**`MOESM9–20` 为全部 12 份 Source Data `.xls`**。经逐表取证，仅 **`MOESM10` 与 `MOESM20` 核实未见造假**，其余 **10/12 份 Source Data 文件（`MOESM9, 11, 12, 13, 14, 15, 16, 17, 18, 19`）全部沦陷**，汇总七大类铁证：

### 1.1 13 张独立 6 位小数细胞活力表“键盘乱敲”小数位分布崩溃（合并 $\chi^2 = 1218.93, P = 10^{-256.0}$）

在 Wave-2 已报告的 `MOESM14/15/17` 之外，C16 发现该造假手法贯穿全篇 **8 份 Source Data 文件、13 张独立子图**（合计 5–6 位小数单元格 **1,165 个 / 6,954 位小数**）。数字 `0..9` 实际频数：`[524, 1159, 998, 452, 748, 1117, 754, 335, 406, 461]`——键盘左手/小键盘高频区 `{1, 2, 5}` 占比高达 **47.08%**（理论 30.0%），而冷门数字 `7` 暴跌至 **4.82%**（理论 10.0%），且存在 **5 组跨表完全一致的 6 位小数碰撞**（`100.021354`, `70.696521`, `90.801254`, `85.901245`, `100.012151`）：

| 文件 | 工作表（子图） | 5–6 位小数格数 | 总小数位数 | $\chi^2$ (df=9) | $P$ 值 | `{1,2,5}` 占比 | 数字 `7` 占比 (次数) | 发现批次 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `MOESM9` | `Figure 1j` | 42 | 251 | **52.39** | `3.82e-08` | 24.3% | 8.4% (21) | NEW (C16) |
| `MOESM11` | `Figure 3a` | 72 | 431 | **49.30** | `1.46e-07` | 38.5% | 5.1% (22) | NEW (C16) |
| `MOESM13` | `Extended Data Fig. 1b` | 210 | 1252 | **136.80** | `4.71e-25` | 39.5% | 10.1% (127) | NEW (C16) |
| `MOESM14` | `Extended Data Fig. 2e` | 167 | 997 | **102.71** | `4.45e-18` | 39.8% | 7.6% (76) | Wave-2 + C16 |
| `MOESM14` | `Extended Data Fig. 2f` | 150 | 897 | **199.62** | `3.98e-38` | 44.4% | 2.8% (25) | Wave-2 + C16 |
| `MOESM15` | `Extended Data Fig. 3a` | 84 | 503 | **135.35** | `9.39e-25` | 49.7% | 2.2% (11) | Wave-2 + C16 |
| `MOESM15` | `Extended Data Fig. 3c` | 42 | 251 | **45.85** | `6.41e-07` | 43.0% | 2.4% (6) | NEW (C16) |
| `MOESM16` | `Extended Data Fig. 4d` | 72 | 429 | **213.26** | `5.46e-41` | 59.7% | 1.2% (5) | NEW (C16) |
| `MOESM17` | `Extended Data Fig. 6a` | 36 | 215 | **136.12** | `6.53e-25` | 61.4% | 0.5% (1) | Wave-2 + C16 |
| `MOESM17` | `Extended Data Fig. 6e` | 42 | 250 | **81.52** | `8.06e-14` | 52.8% | 3.6% (9) | NEW (C16) |
| `MOESM17` | `Extended Data Fig. 6i` | 72 | 431 | **240.07** | `1.24e-46` | 58.5% | 0.5% (2) | NEW (C16) |
| `MOESM17` | `Extended Data Fig. 6l` | 72 | 427 | **327.26** | `4.25e-65` | 65.6% | 0.9% (4) | NEW (C16) |
| `MOESM19` | `Extended Data Fig. 9f` | 104 | 620 | **275.68** | `3.72e-54` | 56.0% | 4.2% (26) | NEW (C16) |
| **合并合计** | **13 张独立表** | **1,165** | **6,954** | **1218.93** | **`10^-256.0`** | **47.08%** | **4.82% (335)** | **全篇系统性** |

### 1.2 其余六大类种子论文 L1 级新旧铁证

- **[SEED-2 | CONFIRMED (Wave-2)] `MOESM12 :: Figure 4a`**：All 48/48 non-100% cells of PDO #5 generated from PDO #4 via exact integer offsets preserving 12–13 decimal places, plus unmistakable manual insertion typo I10 (12.18078237752) -> I22 (8.2818078237752).
- **[SEED-3 | NEW (C16)] `MOESM11 :: Figure 3i & MOESM18 :: Extended Data Fig. 8d (Laser microirradiation)`**：Exact constant-offset replicate tracks across all timepoints (Fig 3i Untreated WT: C=B+0.20, D=B+0.50; Lactate 5mM/10mM: I=H+0.20, J=H+0.40; EDF 8d EGFP-RAD50/MRE11: C=B+0.20, D=B+0.35) plus 100% identical K388R groups.
- **[SEED-4 | NEW (C16)] `MOESM9 :: Figure 1l, MOESM11 :: Figure 3b, MOESM19 :: Extended Data Fig. 9d (Comet assay, n=60 cells)`**：Period-6 integer-shifted (+2.0/-2.0) 6-cell templates across all 12 columns of EDF 9d and Fig 1l/3b, plus 60/60 (100%) verbatim column copy Fig 3b!D6:D65 == EDF 9d!E6:E65 (Si-LDHA) and 55/60 match to EDF 9d!D6:D65 (Si-NC).
- **[SEED-5 | NEW (C16)] `MOESM9/12/14/19 :: 7 animal xenograft experiments (Fig 1e, 1f, 1h, EDF 2a, Fig 4b, Fig 4c, EDF 9g)`**：52 exact 6-mouse xenograft tumor-volume row-block duplicates across 7 independent animal experiments; exact 6-mouse tuple (220, 188, 122, 166, 128, 166) appears 18 times across 6 experiments; Fig 4b (Cisplatin) and Fig 4c (IR) share 10+ 6-mouse rows shifted by 1 week.
- **[SEED-6 | NEW (C16)] `MOESM19 :: Extended Data Fig. 9h (Mouse body weights: Control vs Stiripentol)`**：3 of 6 mice 100% identical across all longitudinal timepoints (9/9, 9/9, 11/11); Mouse 1 exact +0.04/+0.03 offset; Mouse 3 exact -0.02 offset.
- **[SEED-7 | NEW (C16)] `MOESM14 :: Extended Data Fig. 2d ('Reletive intensity')`**：Single-digit-edited 4-decimal rows (PDX-1 IR R15 vs PDX-1 Cisplatin R20: 3.4612->2.4612, 2.6511->3.6513, 2.7161->2.0162) plus 4/6 exact 4-decimal copies (MGC803-P T4:Y4 vs PDX-2 H25:M25).

---

## 二、Ring 1（6 位种子作者）全量论文池、撤稿勘误与开放数据审计

- **严格消歧规模（2016–2026）**：从 PubMed 468 条原始记录中剔除 42 篇同名/异校记录，锁定 **426 篇**中山大学种子作者群论文（`Yulong He: 279`, `Changhua Zhang: 179`, `Dong Yin: 66`, `Yun Li: 31`, `Hengxing Chen: 25`, `Huafu Li: 21`；含 28 篇 Nature Portfolio、67 篇 Springer/BMC、289 篇 PMC OA）。
- **已有撤稿与勘误背景**：PubMed 检出 **3 篇已撤稿论文**与 **14 篇挂有 ErratumIn 的原始论文**：
  - 已撤稿：`10.2147/cmar.s159790` (PMID `29795988`, 2018, *Cancer management and research*) — 涉及种子作者：Yulong He（Retraction Watch 收录：`是`）
  - 已撤稿：`10.1159/000491617` (PMID `29991048`, 2018, *Cellular physiology and biochemistry : international journal of experimental cellular physiology, biochemistry, and pharmacology*) — 涉及种子作者：Changhua Zhang, Yulong He（Retraction Watch 收录：`否`）
  - 已撤稿：`10.1186/s13046-021-02052-z` (PMID `34412665`, 2021, *Journal of experimental & clinical cancer research : CR*) — 涉及种子作者：Changhua Zhang, Yulong He, Huafu Li（Retraction Watch 收录：`是`）
- **开放 Source Data 审计结果**：对除种子外的 307 篇开放候选逐一抓取 ESM / AWS S3 `pmc-oa-opendata`（其余 **118** 篇无开放全文/付费墙，已记入 `need_institutional_pdf.csv`），成功获取并深度审计 **41 篇论文 / 120 个 Excel 文件**（含跨论文数值块比对）。经原始 XML 逐格复核门禁：**新确认 3 篇未撤稿 L1 铁证论文（见第四节），其余 38/41 篇核实 CLEAN**。

---

## 三、Ring 2 核心合作者 & Ring 3 两家附属医院其他课题组基线审计

### 3.1 Ring 2（核心合作者非 Ring 1 论文）
- 围绕高频核心合作者（`Kaishun Hu`, `Yihang Pan`, `Leli Zeng`, `Daning Lu`, `Songyao Chen`, `Lehang Lin`, `Axel Behrens`）抓取 **119 篇**非 Ring 1 论文，审计其中 **12 篇含 Excel 论文（47 文件）**，**12/12 全部核实 CLEAN（0 L1/L2）**。
- **Retraction Watch 重要背景注记**：共同通讯作者 **Axel Behrens**（ICR London，同时为 *Nature* 2022 / 2024 / 2025 三篇论文通讯作者）另一篇独立 *Nature* 2023 论文 `10.1038/s41586-023-05771-9` 已于 **2026-01-14** 被撤稿（撤稿原因为 `Investigation by Company/Institution; Manipulation of Data; Unreliable Results and/or Conclusions`）。

### 3.2 Ring 3（中山大学附属第七医院 & 孙逸仙纪念医院 2019–2026 机构基线）

| 医院机构 | 2019–2026 PubMed 总发文 | PubMed 已撤稿 | PubMed 勘误 | Retraction Watch 全量记录 | Ring 3 其他组开放 Excel 审计 | 新确认未撤稿 L1 | 核实 CLEAN（分母） |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **中山大学附属第七医院** | 3,998 | 14 | 60 | **13 条**（13 Retraction） | **19 篇** (99 文件) | **2** | **17 / 19** (89.5%) |
| **中山大学孙逸仙纪念医院** | 8,244 | 25 | 147 | **38 条**（32 Retraction, 4 EoC, 2 Correction） | **18 篇** (89 文件) | **1** | **17 / 18** (94.4%) |

---

## 四、全部 6 篇新确认未撤稿 L1 铁证档案（100% 原始 XML `<f>=0` 人工逐格复核）

### C16-L1-01｜[Ring 1] *Nature* (2022-06-29) — `10.1038/s41586-022-04888-7`

- **论文标题**：GREM1 is required to maintain cellular heterogeneity in pancreatic cancer.
- **检索标识**：PMID `35768509` | **状态**：未撤稿 | 🟠 **Active Nature Editor's Note（仍未撤稿）**
- **核心作者**：一作 `Linxiang Lan, Theodore Evan, Huafu Li`；通讯/末作 `Yulong He, Changhua Zhang, Anguraj Sadanandam, Axel Behrens`
- **种子重合 / 机构**：Huafu Li, Yulong He, Changhua Zhang (+ Axel Behrens) ｜ Digestive Medicine Centre, The Seventh Affiliated Hospital of Sun Yat-Sen University, Shenzhen, China (with ICR London)
- **文件元数据与公式检查**：`Source Data MOESM7 (.xlsx) & MOESM15 (.xlsx), <f>=0 hardcoded floats`（原始 XML `<f>` 公式计数 = **0**）
- **造假特征归类**：Zero-sum exact integer-offset fabrication preserving 7–8 decimal tails (identical signature to Nature 2024 PDO#4->#5) + cross-drug exact 14-decimal copies & exact -0.40/+0.10 offsets
- **逐格硬证细节**：(1) MOESM7::Extended Data Fig. 3b (<f>=0): Mouse 4 (E1:E3 = 60.8752673, 4.45466936, 34.6700633) = Mouse 3 (D1:D3 = 57.8752673, 1.45466936, 40.6700633) + (+3, +3, -6); Mouse 5 (F1:F3 = 45.8752673, 5.45466936, 48.6700633) = Mouse 3 + (-12, +4, +8) — preserving 7–8 decimal digits while forcing sum = 100.0%. (2) MOESM15::Extended Data Fig. 11b (<f>=0): 4 exact 14-decimal cell copies between opposite drugs 6h_BMP2 and 6h_LDN193189 (E8==K8=1.03231403120677, G8==M8=1.2163778932882801, E9==K9=2.2368708847330399, F9==L9=1.8831598831270999); 0h_vehicle (B4:D4) copied to 12h_LDN193189 (N6:P6) with exact -0.40000000 (1.23758657 -> 0.83758657); C6=1.19304802 -> D6=1.29304802 (+0.10000000).

### C16-L1-02｜[Ring 1] *Nature* (2025-09-24) — `10.1038/s41586-025-09574-y`

- **论文标题**：SPP1 is required for maintaining mesenchymal cell fate in pancreatic cancer.
- **检索标识**：PMID `40993391` | PMCID `PMC12675285` | **状态**：未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **核心作者**：一作 `Huafu Li (#1 first author), Linxiang Lan, Hengxing Chen`；通讯/末作 `Anguraj Sadanandam, Shao-Zhen Lin, Changhua Zhang, Axel Behrens`
- **种子重合 / 机构**：Huafu Li, Hengxing Chen, Changhua Zhang (+ Axel Behrens) ｜ The Seventh Affiliated Hospital, Sun Yat-sen University, Shenzhen, China (with ICR London)
- **文件元数据与公式检查**：`MOESM9/12/19 (.xlsx): lastModBy='李华福' (Huafu Li), <f>=0 hardcoded floats`（原始 XML `<f>` 公式计数 = **0**）
- **造假特征归类**：42/42-cell bit-for-bit cross-experiment block duplication across distinct mouse genetic models (KPR172H/+C vs KPF) + 7-significant-digit identical normalized expression of distinct mesenchymal genes Fn1 and S100a4
- **逐格硬证细节**：(1) MOESM12::Extended data fig.2 b (C5:I11: KPR172H/+C; Plv-con vs Plv-Spp1) == MOESM19::Extended data fig.11 b (C6:I12: KPF; Plv-GFP&pINDUCER-con vs Plv-Spp1-GFP&pINDUCER-Grem1; Vehicle): ALL 42/42 numeric cells (7 genes × 6 replicates to 9–10 decimal places) are 100.0% bit-for-bit identical across two different mouse genetic models and distinct viral constructs (captions confirmed in EuropePMC PMC12675285; both files lastModBy='李华福', <f>=0). (2) MOESM9::Figure 2b (<f>=0): Highly expressed mesenchymal genes Fn1 (C8:E8 = 0.951432868, 1.050973828, 0.997593304) and S100a4 (C9:E9 = 0.951432926, 1.050973758, 0.997593316) in Itgb3 WT/WT agree to 7 significant digits (max_rel_dev = 6.87e-8; cannot be Ct=40 ceiling because Itgb3 Δ/Δ drops both 7×–16×), while in Itgb3 Δ/Δ (G:I), S100a4/Fn1 = 0.39647355 (max_rel_dev=1.01e-7) and Vim/Fn1 = 0.00045022 (max_rel_dev=2.15e-6).

### C16-L1-03｜[Ring 1] *Advanced Science* (2024-10-11) — `10.1002/advs.202404994`

- **论文标题**：Gastric Cancer Actively Remodels Mechanical Microenvironment to Promote Chemotherapy Resistance via MSCs-Mediated Mitochondrial Transfer.
- **检索标识**：PMID `39392399` | PMCID `PMC11653701` | **状态**：未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **核心作者**：一作 `Xin He, Li Zhong, Nan Wang`；通讯/末作 `Yuehan Yin, Yulong He, Andy Peng Xiang, Jiancheng Wang`
- **种子重合 / 机构**：Yulong He ｜ Scientific Research Center & Digestive Diseases Center, The Seventh Affiliated Hospital of Sun Yat-sen University, Shenzhen, China
- **文件元数据与公式检查**：`ADVS-11-2404994-s002.xlsx: creator='鑫 何' (Xin He), lastModBy='楠' (Nan Wang), <f>=0`（原始 XML `<f>` 公式计数 = **0**）
- **造假特征归类**：Systematic hand-mutation of 13-decimal raw qPCR Ct templates (locked digit columns, sequential tail counters 922..962, keyboard digit-insertion shift) + verbatim 4-value copy
- **逐格硬证细节**：ADVS-11-2404994-s002.xlsx :: Figure 5 (<f>=0): (1) GAPDH Panel E (D54:D58): 20.4289234527942, 20.1385264922922, 20.4284224324932, 20.2485214624952, 21.0182254425962 — locked digit columns (...8_2_4_2_9_2) with sequential hand-typed counter 922, 932, 942, 952, 962! (2) GAPDH Panel G (D89:D92): tails ...22942, ...23952, ...22972, ...26982 (same locked template + sequential counter). (3) Fn1 Panel E keyboard insertion shift: 31.699223317836 -> 31.694225317826 -> 31.5493223317836 (9-digit substring '223317836' shifted right by 1 decimal place after manual edit). (4) Similar locked-column hand edits in cola3 (D61:D66) + S2 verbatim 4-value copy F8:F11 == F12:F15 = [1.837, 1.333, 1.646, 1.148].

### C16-L1-04｜[Ring 3] *Nature Communications* (2025-10-21) — `10.1038/s41467-025-64066-x`

- **论文标题**：Chromatin looping-based CRISPR screen identifies TLK2 as chromatin loop formation regulator in cancer stemness plasticity.
- **检索标识**：PMID `41120304` | PMCID `PMC12540834` | **状态**：未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **核心作者**：一作 `Zifeng Wang, Fang Liu, Nana Chen`；通讯/末作 `Bo Wang, Zhou Songyang, Bin He, Quentin Liu`
- **种子重合 / 机构**：NONE (Independent SYSU 7th / SYSUCC Lab) ｜ Psychobehavioral Cancer Research Center, The Seventh Affiliated Hospital, Sun Yat-sen University & State Key Laboratory of Oncology in South China, SYSUCC, Guangzhou, China
- **文件元数据与公式检查**：`41467_2025_64066_MOESM6_ESM.xlsx, <f>=0 hardcoded floats`（原始 XML `<f>` 公式计数 = **0**）
- **造假特征归类**：4 distinct cancer cell lines generated by exact linear multipliers (r > 0.999998) with propagating internal tie + cross-line baseline copies + 14-cell verbatim PLA foci duplication
- **逐格硬证细节**：(1) MOESM6::Figure S6 (Figure S6A, <f>=0): 4 distinct cancer cell lines (MCF7, T47D, HCC1806, U2OS) Day-3 9-well proliferation OD rows are exact linear multiples of each other: r(MCF7, T47D) = 0.9999981 (~1.135×), r(T47D, HCC1806) = 0.99999955 (1.110×), r(HCC1806, U2OS) = 0.99999857 (1.120×); internal tie F==K propagates across all 4 lines; T47D siNC == HCC1806 shCtrl ([0.214075, 0.211675, 0.215975]) and HCC1806 siNC == U2OS shCtrl ([0.2397375, 0.2370375, 0.2419375]). (2) MOESM6::Figure 3 (Figure 3F, <f>=0): 14 consecutive PLA foci counts duplicated verbatim (D16:D29 == D43:D56 = [8,9,9,7,8,9,11,12,14,12,13,9,8,5]).

### C16-L1-05｜[Ring 3] *Nature Cancer* (2025-03-19) — `10.1038/s43018-025-00937-y`

- **论文标题**：Palmitoylation of GPX4 via the targetable ZDHHC8 determines ferroptosis sensitivity and antitumor immunity.
- **检索标识**：PMID `40108413` | **状态**：未撤稿 | 🟠 **Active Nature Cancer Editor's Note（仍未撤稿）**
- **核心作者**：一作 `Liang Zhou, Guangyu Lian, Tao Zhou`；通讯/末作 `Xiaoqian Zhou, Desheng Lu, Feng Zhi, Jun Cui`
- **种子重合 / 机构**：NONE (Independent SYSU School of Life Sciences / 7th Affil co-authored Lab) ｜ School of Life Sciences & Innovation Center of Sixth Affiliated Hospital, SYSU; co-authored with Scientific Research Center, The Seventh Affiliated Hospital of Sun Yat-sen University, Shenzhen, China
- **文件元数据与公式检查**：`43018_2025_937_MOESM4_ESM.xlsx, <f>=0 hardcoded floats`（原始 XML `<f>` 公式计数 = **0**）
- **造假特征归类**：8/8 (100%) verbatim cell viability replicate duplication across distinct drugs (IKE+Fer1 vs RSL3+Fer1) and distinct genetic perturbations (GPX4-WT/C75S vs Mock/ZDHHC8-KO1)
- **逐格硬证细节**：MOESM4::Fig. 2 (Fig. 2i row 47: IKE+Fer1, GPX4-WT & GPX4-C75S) vs MOESM4::Fig. 4 (Fig. 4c row 18: RSL3+Fer1, Mock & ZDHHC8-KO1) (<f>=0): ALL 8/8 cell viability replicates are 100.0% identical across both arms — [106.53, 103.16, 102.74, 116.21] and [102.36, 123.5, 105.7, 102.36].

### C16-L1-06｜[Ring 3] *Nature Communications* (2026-09-24) — `10.1038/s41467-026-77923-0`

- **论文标题**：Chronic stress activates a hypothalamic vagal circuit to promote hepatocellular carcinoma progression in male mice.
- **检索标识**：PMID `42918811` | PMCID `PMC13691123` | **状态**：未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **核心作者**：一作 `Kun Zhang, Jianxing Zhang, Dongmei Chi`；通讯/末作 `Weian Zeng, Handong Ouyang, Chaopeng Ou, Xiaohui Bai`
- **种子重合 / 机构**：NONE (Independent SYSU Memorial / SYSUCC Anesthesiology Lab) ｜ Dept. of Anesthesiology, Sun Yat-sen Memorial Hospital, Sun Yat-sen University & Dept. of Anesthesiology, SYSUCC, Guangzhou, China
- **文件元数据与公式检查**：`41467_2026_77923_MOESM9_ESM.xlsx (caption verified in MOESM1_ESM.pdf p.6), <f>=0 hardcoded floats`（原始 XML `<f>` 公式计数 = **0**）
- **造假特征归类**：30/30 values of Rheobase (pA) fabricated as exact 0.500 × Firing Frequency at 60 pA (biologically inverted!) + Excel auto-drag error (61..67 instead of 0..60 pA)
- **逐格硬证细节**：MOESM9::sFig 4 (<f>=0; Supplementary Fig. 4d & 4e captions confirmed via pymupdf on MOESM1_ESM.pdf p.6): ALL 30/30 mouse values (10 mice × 3 groups) of Rheobase (S Figure 4e, D27:M29) equal exact 0.500 × Firing frequency at 60 pA (S Figure 4d, D9:M9, D16:M16, D23:M23), with every single ratio between 0.49991 and 0.50078! Biologically impossible & inverted: CXCL1-excited neurons firing at 2.5× higher frequency MUST have LOWER rheobase (threshold current), yet multiplying firing rate by 0.5 produced a 2.5× HIGHER rheobase! In addition, C17:C23 contains an Excel auto-drag bug (61, 62, 63, 64, 65, 66, 67 instead of 0, 10, 20, 30, 40, 50, 60 pA).

---

## 五、零误报门禁（Zero-FP Gate）排除记录与 CLEAN 分母透明度

以下 12 篇论文在自动化初筛中触发了浮点碰撞、高相关或比例告警，但经原始 XML、数学逆推与生物学场景逐一人工核验后确认为良性现象，**全部排除并诚实计入 CLEAN 分母**：

| 圈层 | DOI | 期刊 | 人工核验排除原因（良性机制） |
| :--- | :--- | :--- | :--- |
| Ring 1 | `10.1038/s41556-019-0299-0` | Nat Cell Biol (2019) | 246/246 floats lie on exact 0.01-grid log2(v) -> benign 2-decimal Ct 2^(-ddCt) quantization. |
| Ring 1 | `10.1038/s41467-025-55851-9` | Nat Commun (2025) | Shared siNC/NC GAPDH reference baseline across panels & survival months = days/30. |
| Ring 1 | `10.1007/s00464-025-12181-7` | Surg Endosc (2025) | Reformatted summary table of the same clinical meta-analysis dataset across sheets. |
| Ring 1 | `10.3389/fphar.2021.792293` | Front Pharmacol (2021) | Standard LOCF (last observation carried forward) clinical endpoint handling. |
| Ring 3 (7th) | `10.1038/s41467-025-60746-w` | Nat Commun (2025) | Birthday paradox across 7,394 6-decimal floats in sFig.5 predicts 273.3 random collisions (observed 236 < expected). |
| Ring 3 (7th) | `10.1038/s41467-026-78947-2` | Nat Commun (2026) | Symmetric 95% confidence interval bounds (±0.003) around point estimates. |
| Ring 3 (7th) | `10.1038/s41467-026-70709-4` | Nat Commun (2026) | Standard statistical identity SE = (CI_high - CI_low) / 3.92. |
| Ring 3 (7th) | `10.1038/s41467-026-70132-9` | Nat Commun (2026) | Benign rational denominators (/180, /81) from fixed cell/field count ratios. |
| Ring 3 (7th) | `10.1038/s42003-026-10827-3` | Commun Biol (2026) | Sholl analysis averages over n=5 neurons (/5 rational discretization). |
| Ring 3 (Mem) | `10.1038/s41589-025-01888-2` | Nat Chem Biol (2025) | Mean of 3 integer replicates (/3 rational discretization). |
| Ring 3 (Mem) | `10.1038/s41467-026-76459-7` | Nat Commun (2026) | Same 20-patient clinical cohort vectors reused in paired correlation scatterplots. |
| Ring 3 (Mem) | `10.1038/s41556-019-0407-1` | Nat Cell Biol (2019) | Complementary E-cadherin / Vimentin co-staining percentage pairs summing to 100%. |

---

## 六、付费墙 / 需机构权限队列与后续行动建议

- **付费墙待补审计队列**：Ring 1 尚有 **118 篇**无开放 PMCID 且非开放 ESM 的论文（已完整输出至 `need_institutional_pdf.csv`），按期刊影响力与种子作者重合度分级：**HIGH 优先级 21 篇**、**MEDIUM 优先级 32 篇**、**STANDARD 65 篇**。
- **最紧迫优先核查建议**：
  1. **立即重点关注 *Nature* 三连击（2022 / 2024 / 2025）**：尤其 **`10.1038/s41586-025-09574-y`（*Nature* 2025-09-24，一作李华福 `lastModBy='李华福'`）** 目前官网尚无任何 Editor's Note，但其 42/42 跨小鼠遗传模型复制与 `Fn1/S100a4` 7 位有效数字一致性铁证确凿，且与已挂 Editor's Note 的 *Nature* 2022/2024 共享同一套作者群（`Huafu Li` / `Hengxing Chen` / `Changhua Zhang` / `Axel Behrens`）。
  2. **三篇完全无警示的新 L1 论文**：`10.1002/advs.202404994`（*Adv Sci* 2024，何裕隆组）、`10.1038/s41467-025-64066-x`（*Nat Commun* 2025，中山七院/SYSUCC）、`10.1038/s41467-026-77923-0`（*Nat Commun* 2026，孙逸仙纪念/SYSUCC 麻醉科）均无任何期刊警示，建议纳入下一轮 PubPeer / 编辑部取证核查包。
  3. **SYSUCC 跨院区联动线索**：Ring 3 捕获的 2 篇零警示 *Nature Communications* L1 论文均同时挂靠**中山大学肿瘤防治中心（SYSUCC）**与附属七院/孙逸仙纪念医院，提示后续可对 SYSUCC 相关课题组做独立定向基线审查。
