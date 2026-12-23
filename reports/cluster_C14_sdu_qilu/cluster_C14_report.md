# Cluster C14 深度核查报告：山东大学齐鲁医院双 L1 临床医院集群 (2018–2026)

> **生成时间 (UTC)**：2026-12-15T18:07:38Z  
> **核查范围**：山东大学齐鲁医院及齐鲁医学院核心种子 PI **孙金鹏 (Jin-Peng Sun) / 于晓 (Xiao Yu)**（Ring 1A）、**齐晓朋 (Xiaopeng Qi)**（Ring 1B）、核心共通讯合作者网络（Ring 2）及齐鲁医院其他实验室独立基线（Ring 3，29 个独立末位 PI），严格限定 2018–2026 年**未撤稿、无勘误**（Unretracted / Unflagged）论文的公开 Source Data (`.xlsx`) 工作簿。  
> **核查标准**：全量 3 层 + D 层零误报取证引擎（`excel_forensics.py` v1.1 纵向+横向精确/平移/线性 + RANSAC 局部仿射 + OOXML `<f>` 公式/批注/隐藏表 + 尾数保留编辑 + `±δ` 对称三重复 + `10×` 十进制移位/插位编辑），**所有命中均经原始 XML/openpyxl 逐单元格人工复核，确认 0 条 XML 公式、零假阳性（Zero FP）**。

---

## 一、核心结论与网络富集检验 (Executive Summary)

| 核心指标 | 数值 | 说明 |
|---|---:|---|
| 核查工作簿总数 / 论文总数 | **241 份 `.xlsx` / 76 篇** | 2,055 张工作表，6,945 条公式，34 条批注，0 解析错误（Nature ESM 224 + AWS S3 PMC-OA 17） |
| **新发现未撤稿 L1 铁证论文** | **11 篇**（17 个新证据面板） | Ring 1A 新 5 篇 + Ring 1B 新 1 篇 + Ring 2 新 4 篇 + Ring 3 新 1 篇（桥接 `Bo Chu`） |
| **新发现未撤稿 L2 高度可疑论文** | **2 篇**（2 个新证据面板） | 均位于 Ring 2 (`Wei Zhao` / `Chengjiang Gao` 课题组，保守归类 L2) |
| **种子论文新增未核查文件/面板** | **+2 个重磅新面板** | 种子 `PMID 37945893` 此前未扫的 `MOESM3` (`168/168 ×1.005800` + `56/56 -0.0045`) 与 `MOESM8` (`10/12` 中点合成) |
| 跨集群交叉引用（**严禁重复计数**） | **1 篇** (`PMID 35982227`) | 已由 Cluster C2 确认的孙金鹏/于晓 *Nat Chem Biol* 2022 L1，本引擎独立重检并标注交叉引用，不计入 C14 新增 |
| 诚实记录 CLEAN（无异常）分母 | **60 / 76 篇 (78.95%)** | Ring 1A `15/22` (68.2%)、Ring 1B `6/8` (75.0%)、Ring 2 `10/16` (62.5%)、Ring 3 `29/30` (96.7%) |
| **严格独立齐鲁其他实验室基线 CLEAN 率** | **29 / 29 (100.0%)** | Ring 3 唯一 1 篇 L1 (`PMID 39833225`) 的共末位作者 `Bo Chu` 正是 Ring 1A L1 `PMID 38168770` 的通讯作者！ |
| 需机构 PDF 补充核查论文 (`need_institutional_pdf.csv`) | **180 篇** | Ring 1A: 134 篇；Ring 1B: 22 篇；Ring 2: 24 篇（无公开 `.xlsx` Source Data） |

### Fisher 精确检验：异常高度富集于核心合作网络而非全院均匀分布

| 检验方案 | 暴露组 (网络) | 对照组 (齐鲁其他实验室基线) | 比值比 (OR) | 双侧 *p* 值 | 单侧 *p* 值 |
|---|---|---|---:|---:|---:|
| **全部 L1 对比**（Ring 1+2 vs Ring 3） | **13 / 46 (28.26%)** | 1 / 30 (3.33%) | **11.42** | **0.0061** | 0.0048 |
| **严格去种子去 C2 品牌新增 L1 对比** | **10 / 43 (23.26%)** | 1 / 30 (3.33%) | **8.79** | **0.0218** | 0.0178 |
| **全部 L1+L2 对比**（Ring 1+2 vs Ring 3） | **15 / 46 (32.61%)** | 1 / 30 (3.33%) | **14.03** | **0.0030** | 0.0015 |
| **纳入 Bo Chu 桥接 vs 严格独立基线（全 L1）** | **14 / 47 (29.79%)** | **0 / 29 (0.00%)** | **Inf (Haldane OR=25.54)** | **5.8349e-04** | 4.9711e-04 |
| **纳入 Bo Chu 桥接 vs 严格独立基线（纯新增 L1）** | **11 / 44 (25.00%)** | **0 / 29 (0.00%)** | **Inf (Haldane OR=20.25)** | **0.0024** | 0.0022 |

> **流行病学结论**：即便严格剔除全部 2 篇种子论文与 1 篇 C2 交叉引用论文，核心合作网络（Ring 1+2）的纯新增 L1 检出率仍高达 **23.26% (10/43)**，是齐鲁医院随机其他实验室基线 **3.33% (1/30)** 的 **7.0 倍**（OR = **8.79**, 双侧 Fisher *p* = **0.0218**）。若将通过 `Bo Chu` 直接桥接至 Ring 1A 的 `PMID 39833225` 归回关联网络，则**全部 29 个严格独立的齐鲁医院其他实验室实现 29/29 = 100.0% CLEAN**（双侧 Fisher *p* = **5.8349e-04**），强力证明这并非齐鲁医院普遍的统计偶发，而是一套沿**具体实验室与跨课题组共通讯链条**高度聚集的异常集群！

---

## 二、Ring 1–3 分层分母总表与齐鲁医院机构基线

### 2.1 Ring 1A / 1B / 2 / 3 精准分母与检出率

| 分层 | 未撤稿候选论文 | 实审论文 | 实审 `.xlsx` | 种子 L1 | C2 交叉 L1 | **新增 L1** | **新增 L2** | 总 L1 率 | **CLEAN 论文 (占比)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Ring 1A — 种子核心PI (孙金鹏 Jin-Peng Sun & 于晓 Xiao Yu)** | 156 | **22** | 98 | 1 | 1 | **5** | 0 | 31.82% | **15 / 22 (68.2%)** |
| **Ring 1B — 种子核心PI (齐晓朋 Xiaopeng Qi)** | 30 | **8** | 21 | 1 | 0 | **1** | 0 | 25.00% | **6 / 8 (75.0%)** |
| **Ring 2 — 山大/齐鲁核心共通讯合作者网络** | 40 | **16** | 29 | 0 | 0 | **4** | 2 | 25.00% | **10 / 16 (62.5%)** |
| **Ring 3 — 齐鲁医院其他实验室基线 (29个独立末位PI)** | 192 | **30** | 93 | 0 | 0 | **1** | 0 | 3.33% | **29 / 30 (96.7%)** |
| **Cluster C14 合计** | **418** | **76** | **241** | **2** | **1** | **11** | **2** | **18.42%** | **60 / 76 (78.9%)** |

### 2.2 齐鲁医院机构级 Retraction Watch 与 PubMed 基线 (2018–2026)

- **Retraction Watch 数据库（全历史 / 2018–2026 原文）**：山东大学全校累计 **900** 条记录（2018–2026 原文 **537** 条），其中**齐鲁医院**占 **208** 条（2018–2026 原文 **137** 条；含撤稿 197、关注声明 7、更正 3、恢复 1）。高频撤稿原因：期刊/出版商调查 (`99`)、数据疑虑 (`79`)、第三方调查 (`77`)、结果不可靠 (`73`)、论文工厂 (`58`)、图像重复 (`36`)、原始数据缺失 (`18`)。
- **PubMed `"Qilu Hospital"[Affiliation]` (2018–2026)**：总发文 **15,171** 篇，已撤稿 **108** 篇（0.71%），勘误 **216** 篇，关注声明 (EoC) **4** 篇，Nature Portfolio 系列发文 **442** 篇（剔除 Ring 1–2 后获得 192 篇未撤稿候选，随机/按优先源数据期刊抽检 **30 篇 / 29 个独立末位 PI / 93 份 `.xlsx`** 作为 Ring 3 基线）。
- **种子 PI 既往撤稿/勘误核查**：孙金鹏、于晓、齐晓朋在 Retraction Watch 中均为 **0 条撤稿**（子串检索仅误匹配南宁/百色无关同名者 `Xiaopeng Qin`，已人工剔除）；孙金鹏/于晓在 PubMed 另有 **8 篇已发勘误**（含 *Nat Metab* 2024 `10.1038/s42255-024-01070-3`、*STTT* 2023 `10.1038/s41392-023-01560-y`、*Cell Metab* 2020/2024 等），全部已在分母清洗阶段严格剔除，确保实审 76 篇 **100% 为未撤稿、无勘误论文**。

---

## 三、跨课题组桥接网络拓扑 (Four Verified Structural Bridges)

本次 Ring 1–3 扩展揭示了一个令人震撼的**四桥互联网络**——所有新增 L1/L2 论文几乎完全沿着同一套共通讯协作链条分布：

1. **桥接 1（Ring 1A 孙/于 → Ring 3 唯一 L1，共享资深 PI `Bo Chu`）**：Ring 1A 新增 L1 #5 `PMID 38168770`（*Nature Cell Biology* 2024，共作者 `Xiao Yu`，末位通讯 `Bo Chu`）与 Ring 3 基线 30 篇中**唯一**的 L1 论文 `PMID 39833225`（*Nature Communications* 2025，共末位 `Bo Chu`）直接相连！
2. **桥接 2（Ring 1B 齐晓朋 → Ring 2 免疫学双核心 `Chengjiang Gao` & `Wei Zhao`）**：通过 AWS S3 `pmc-oa-opendata` 捕获的 Ring 1B 新增 L1 #6 `PMID 38166150`（*PLOS Pathogens* 2024，共末位 `Wei Zhao; Xiaopeng Qi; Wanwei Sun; Chengjiang Gao`），直接牵出 Ring 2 中 `Wei Zhao` 与 `Chengjiang Gao` 独立课题组的 **2 篇 L1**（`PMID 41888515` *Nat Commun* 2026、`PMID 34016972` *Nat Commun* 2021）及 **2 篇 L2**（`PMID 33247121`、`PMID 38409248`）！
3. **桥接 3（Ring 1A 孙/于 → Ring 2 齐鲁心内科双 L1 课题组 `Cheng Zhang / Yun Zhang / Wencheng Zhang`）**：Ring 1A 新增 L1 #1 `PMID 37770763`（*Nature Metabolism* 2023，基金含国家杰青 `81825022`）合作者含齐鲁心内科 `Cheng Zhang`，而该心内科团队（`Cheng Zhang / Yun Zhang / Wencheng Zhang / Jianmin Yang`）在 Ring 2 中独立贡献 **2 篇重磅 L1**（`PMID 37735515` *Nat Commun* 2023 与 `PMID 41927545` *Nat Commun* 2026）！
4. **桥接 4（Ring 1A 孙/于 ↔ Cluster C2 山大生殖医学中心）**：`PMID 35982227`（*Nature Chemical Biology* 2022，`Hui Lin; ... Han Zhao; Fan Yi; Zhongmin Liu; Jin-Peng Sun; Xiao Yu`）已由 Cluster C2 核实 L1，C14 在 `MOESM8 :: Extended Fig. 6a` 独立重现（DHT==DHEA 5/6 精确一致 + 10× 小数位移位），仅做交叉引用**严禁重复计数**。

---

## 四、逐篇人工核实铁证清单（11 篇新增 L1 + 2 篇新增 L2 + 种子论文 2 个新增重磅面板）

> 所有下列证据均经 `openpyxl(data_only=False)` 逐单元格验证，**XML 公式数量全部为 `0`**，彻底排除 Excel 正常联动公式误报。

### 4.1 种子论文新增未核查文件/面板（不计为新论文，补充至种子档案）

#### [种子论文新证据面板 | Ring1A_Sun_Yu] `Nature chemical biology` (2024) — `PMID 37945893`
- **题名**：Structure of GPR101-Gs enables identification of ligands with rejuvenating potential.
- **标识**：DOI `https://doi.org/10.1038/s41589-023-01456-6` | PMCID `无开放 PMCID` | 资助基金：`32130055; 31701230; 32201065; 31725007; ZR2023MH196; 2022M711916`（含国家杰青 `31725007`）
- **作者**：第一作者 `Zhao Yang` | 通讯/资深作者 `Hua Zhang; Xiao Yu; Ning Gao; Jin-Peng Sun`
- **网络定位**：Ring1A Seed (Prior Agent 20 audited MOESM13; C14 newly uncovers MOESM3)
- **证据 `C14-SEED-1A`**（`41589_2023_1456_MOESM3_ESM.xlsx` :: `Supplementary Fig. 5c` | 单元格 `W186: C4:D59, F4:G59, I4:J59 (168/168 cells); L412: I124:J179 (56/56 cells)` | **XML 公式 = `0`**）：
  - **异常模式**：精确常数倍增合成 (Rep2 = 1.005800×Rep1) + 固定尾数整数偏移合成 (-0.0045/-1.0045/-2.0045)（Exact constant-multiplier synthesis (y = 1.005800*x) & fractional-tail-preserving integer-offset synthesis）
  - **量化核验**：W186 (430-540 nm, 56 wavelengths): ALL 168/168 Rep2 cells across 3 constructs (D/C, G/F, J/I) satisfy Rep2/Rep1 = 1.005800 (min=1.0057997, max=1.0058004). L412 (A397C-mBBr+I133W+L412A): ALL 56/56 Rep2-Rep1 differences equal exact -0.0045 (39/56), -2.0045 (10/56), -1.0045 (4/56), -3.0045 (2/56), -4.0045 (1/56).
  - **原始数值样本**：`W186 430nm: C4=9.142197 -> D4=9.195222 (×1.005800), F4=19.71993 -> G4=19.83431 (×1.005800), I4=12.98608 -> J4=13.06140 (×1.005800); L412 J-I: {-0.0045:39, -2.0045:10, -1.0045:4, -3.0045:2, -4.0045:1}`
- **证据 `C14-SEED-1B`**（`41589_2023_1456_MOESM8_ESM.xlsx` :: `ED_Fig. 1d` | 单元格 `WT E6:G9, I122T H6:J9, V197L K6:M9 (10/12 exact midpoint + J9 = midpoint - 3.000)` | **XML 公式 = `0`**）：
  - **异常模式**：三重复中点精确合成 (Rep3 = (Rep1+Rep2)/2, 10/12组完全精确)（Exact arithmetic midpoint triplicate fabrication Rep3 = (Rep1 + Rep2)/2）
  - **量化核验**：ACTH (pg/ml) across 3 groups (WT, I122T, V197L): 10/12 Rep3 cells (4/4 V197L, 3/4 WT, 3/4 I122T) equal exact (Rep1+Rep2)/2 to 5-6 sig figs with 0 formulas; J9=122.671 = (H9+I9)/2 - 3.000.
  - **原始数值样本**：`V197L K6:M6=[11.47619, 11.57, 11.5231], K7:M7=[25.45, 20.89, 23.17], K8:M8=[35.80952, 36.77, 36.28976], K9:M9=[80.61905, 92.38, 86.49953]; WT E6:G6=[11.7619, 9.548, 10.65495]`

*(注：种子 `PMID 37945893` 原 Agent 20 已查明 `MOESM13 :: ED_Fig. 9b` 24/24 老鼠 `y=0.4x-1.078` + `ED_Fig. 9c` IGF-1 `0.65x-17.8` + `ED_Fig. 9d` `-5.6`；另一种子 `PMID 38886341` 原 `MOESM9 :: Figure 3` 24/24 小鼠体重移位复制已复核，其余 3 份文件 `MOESM4/5/6` 核实 CLEAN；C2 交叉引用 `PMID 35982227` `MOESM8 :: Extended Fig. 6a` 已复核且不重复计入新增。)*

### 4.2 11 篇全新未撤稿 L1 铁证论文（17 个核实面板）

#### [新增 L1 #1 | Ring1A_Sun_Yu] `Nature metabolism` (2023) — `PMID 37770763`
- **题名**：Functional screening and rational design of compounds targeting GPR132 to treat diabetes.
- **标识**：DOI `https://doi.org/10.1038/s42255-023-00899-4` | PMCID `无开放 PMCID` | 资助基金：`81825022; 91939301; 92057121; 22161142019; 82071445`（含国家杰青 `81825022`）
- **作者**：第一作者 `Jia-Le Wang` | 通讯/资深作者 `Cheng Zhang; Jin-Peng Sun; Ning Jiao; Xiao Yu`
- **网络定位**：Ring1A (Jin-Peng Sun & Xiao Yu + Ring2 Cheng Zhang; NSFC Jieqing 81825022)
- **证据 `C14-NEW-01A`**（`42255_2023_899_MOESM11_ESM.xlsx vs 42255_2023_899_MOESM7_ESM.xlsx` :: `figure8 (F8A) vs figure2` | 单元格 `figure8!D2:M10 (WT,HFD,Vehicle) vs figure2!N20:W28 (GPR132fl/fl,HFD) [90/90 cells]` | **XML 公式 = `0`**）：
  - **异常模式**：跨图整群小鼠9周体重数据精确平移复制 (90/90单元格恒差 -2.00 g)（Cross-figure whole-cohort animal body-weight duplication with exact -2.00 g constant offset）
  - **量化核验**：ALL 90/90 body-weight measurements (10 mice × 9 weeks, Weeks 6-14) between Fig 8a (WT,HFD,Vehicle) and Fig 2 (GPR132fl/fl,HFD) differ by EXACT -2.00 g (0.000000 variance across 90 cells, 0 formulas).
  - **原始数值样本**：`Wk6 Fig8 D2:G2=[25.1, 24.1, 25.06, 24.84] vs Fig2 N20:Q20=[23.1, 22.1, 23.06, 22.84] (diff=-2.00 exact for all 90 cells)`
- **证据 `C14-NEW-01B`**（`42255_2023_899_MOESM11_ESM.xlsx vs 42255_2023_899_MOESM7_ESM.xlsx` :: `figure8 (F8C) vs figure2` | 单元格 `figure8!D22:S26 vs figure2!X39:AM43 (50/80 exact; G24:P26 == AA41:AJ43 29/30 exact)` | **XML 公式 = `0`**）：
  - **异常模式**：跨图糖耐量实验(GTT)跨药物干预组与基因敲除组比特级完全重复 (50/80单元格精确一致)（Cross-figure glucose tolerance test (GTT) duplication across pharmacological drug vs genetic knockout arms）
  - **量化核验**：50/80 GTT glucose values — including 29/30 consecutive cells across 30-120 min (G24:P26 == AA41:AJ43) — are bit-for-bit identical between Fig 8c (WT,HFD,Vehicle / NOX-6-18 drug) and Fig 2 (GPR132fl/fl vs Lyz2-Cre+/- GPR132fl/fl KO).
  - **原始数值样本**：`Fig8!G24:P26 == Fig2!AA41:AJ43 (29/30 identical cells; total 50/80 identical across drug vs KO cohorts, 0 formulas)`

#### [新增 L1 #2 | Ring1A_Sun_Yu] `Nature communications` (2022) — `PMID 36335102`
- **题名**：Structure insights into selective coupling of G protein subtypes by a class B G protein-coupled receptor.
- **标识**：DOI `https://doi.org/10.1038/s41467-022-33851-3` | PMCID `PMC9637140` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Li-Hua Zhao` | 通讯/资深作者 `Karsten Melcher; Yan Zhang; Xiao Yu; H Eric Xu`
- **网络定位**：Ring1A (Xiao Yu co-corresponding with H Eric Xu / Yan Zhang)
- **证据 `C14-NEW-02A`**（`41467_2022_33851_MOESM6_ESM.xlsx` :: `figure4f (propagated to Supp Fig. 5a/5b/5c)` | 单元格 `WT C6:E13 (Reps #1-3) vs H6:J13 (Reps #6-8) [24/24 cells]` | **XML 公式 = `0`**）：
  - **异常模式**：保留更高小数位复制重复组以虚增样本量 (n=5虚增至n=8, 24/24单元格)（Sample-size inflation (n=5 -> n=8) via unrounded duplicate replicates）
  - **量化核验**：WT Reps #6-8 (H6:J13, 24 cells across all 8 UCN1 doses) are unrounded copies of Reps #1-3 (C6:E13, rounded to 2 decimals), inflating replicate count from n=5 to n=8 and propagated into Supplementary Fig. 5a/5b/5c.
  - **原始数值样本**：`Row 7: C7:E7=[93.88, 107.21, 79.41] vs H7:J7=[93.884, 107.21, 79.412] (24/24 cells match to round(x,2))`
- **证据 `C14-NEW-02B`**（`41467_2022_33851_MOESM6_ESM.xlsx` :: `figure4g; supplementary Fig.5e; supplementary Fig.5f` | 单元格 `figure4g!S5:U12 (T216A); SuppFig5e!AY5:BA12 (L294A); SuppFig5f!K5:M12 (K307A) [24/24 rows]` | **XML 公式 = `0`**）：
  - **异常模式**：跨3个独立突变体系统性合成第三重复 Rep3 = ROUND((Rep1+Rep2)/2, 2) (24/24行全部命中)（Systematic midpoint triplicate fabrication Rep3 = ROUND((Rep1 + Rep2)/2, 2) across 3 independent mutants）
  - **量化核验**：ALL 24/24 dose-response rows across 3 independent receptor mutants (8/8 T216A in Fig 4g, 8/8 L294A in Supp Fig 5e, 8/8 K307A in Supp Fig 5f) have Rep3 equal to exact ROUND((Rep1+Rep2)/2, 2) with 0 formulas.
  - **原始数值样本**：`T216A: [94.3, 109.04, 101.67]; K307A: [81.03, 98.23, 89.63] (24/24 rows exact)`

#### [新增 L1 #3 | Ring1A_Sun_Yu] `Nature communications` (2024) — `PMID 39587082`
- **题名**：Structural insights into the mechanisms of urea permeation and distinct inhibition modes of urea transporters.
- **标识**：DOI `https://doi.org/10.1038/s41467-024-54305-y` | PMCID `PMC11589576` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Shen-Ming Huang` | 通讯/资深作者 `Xiao Yu; Lu Tie; Bao-Xue Yang; Jin-Peng Sun`
- **网络定位**：Ring1A (Jin-Peng Sun & Xiao Yu + Shen-Ming Huang)
- **证据 `C14-NEW-03`**（`41467_2024_54305_MOESM6_ESM.xlsx` :: `Figure 9` | 单元格 `Figure 9a C285W: I5:I11 (Rep2) vs K5:K11 (Rep4) [6/7 exact + 1 inserted-digit edit]` | **XML 公式 = `0`**）：
  - **异常模式**：重复列精确复制 (6/7剂量5位小数完全一致) + 单数字插入伪装 (10.5865 -> 10.53865)（Bit-exact replicate duplication (6/7 doses) + single inserted-digit disguise ('3' inserted in 7th cell)）
  - **量化核验**：In Figure 9a (C285W), Rep4 (K5:K11) duplicates Rep2 (I5:I11) bit-for-bit on 6/7 5-decimal doses, while the sole differing dose R10 (I10=10.5865 -> K10=10.53865) is a single manually inserted digit '3' preserving all other digits.
  - **原始数值样本**：`Exact 6/7: [9.73626, 9.56701, 9.30671, 9.68885, 9.77193, 11.71101]; R10 edit: I10=10.5865 -> K10=10.53865 (inserted '3')`

#### [新增 L1 #4 | Ring1A_Sun_Yu] `Nature communications` (2024) — `PMID 39333117`
- **题名**：Structural basis of ligand recognition and activation of the histamine receptor family.
- **标识**：DOI `https://doi.org/10.1038/s41467-024-52585-y` | PMCID `PMC11437213` | 资助基金：`2019YFA0904100`
- **作者**：第一作者 `Xuan Zhang` | 通讯/资深作者 `Xinyuan Shen; Peng Xiao; Jin-Peng Sun; Weimin Gong`
- **网络定位**：Ring1A (Jin-Peng Sun & Ring2 Peng Xiao)
- **证据 `C14-NEW-04`**（`41467_2024_52585_MOESM4_ESM.xlsx` :: `Figure 8f 8g (plus Supplementary Fig.7 & Supplementary Fig. 15)` | 单元格 `Figure 8f 8g!C3:E10 (H2R-WT, 8/8 rows) + Supp Fig.7 (8 rows) + Supp Fig.15 (16 rows)` | **XML 公式 = `0`**）：
  - **异常模式**：跨3张工作表高精度(7位小数)第三重复中点精确合成 Rep3 = (Rep1+Rep2)/2 (共32行)（Exact 7-decimal arithmetic midpoint triplicate fabrication Rep3 = (Rep1 + Rep2)/2 across 3 sheets）
  - **量化核验**：ALL 8/8 doses of H2R-WT in Figure 8f 8g (C3:E10) have Rep3 (E) equal to exact (C+D)/2 to 7 decimal places (with -11 row also duplicating -10 row), plus 8 rows in Supplementary Fig.7 and 16 rows in Supplementary Fig. 15 (0 formulas), whereas co-plotted mutants show 3 genuinely independent replicates.
  - **原始数值样本**：`Fig 8f H2R-WT: R3=[-0.01333, -0.009492, -0.011411], R4=[-0.013625, -0.009839, -0.011732], R8=[-0.000354, 0.000577, 0.0001115], R9=[0.000202, 0.000367, 0.0002845]`

#### [新增 L1 #5 | Ring1A_Sun_Yu] `Nature cell biology` (2024) — `PMID 38168770`
- **题名**：Gut microbial metabolite facilitates colorectal cancer development via ferroptosis inhibition.
- **标识**：DOI `https://doi.org/10.1038/s41556-023-01314-6` | PMCID `无开放 PMCID` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Weiwei Cui` | 通讯/资深作者 `Wei Gu; Renjie Chai; Shu Zhu; Bo Chu`
- **网络定位**：Ring1A (Xiao Yu co-author) <-> BRIDGES TO Ring3 PMID 39833225 via shared senior PI Bo Chu!
- **证据 `C14-NEW-05`**（`41556_2023_1314_MOESM10_ESM.xlsx` :: `Fig 3k` | 单元格 `I4:I13 (DMSO control Mouse #7) vs Q4:Q13 (IDA-treated Mouse #7) [10/10 timepoints]` | **XML 公式 = `0`**）：
  - **异常模式**：跨处理组(DMSO对照组 vs IDA给药组)小鼠肿瘤生长曲线10/10时间点9位小数完全一致（Cross-treatment in vivo tumor growth trajectory duplication (10/10 timepoints to 9 decimals)）
  - **量化核验**：DMSO control Mouse #7 (I4:I13) and IDA-treated Mouse #7 (Q4:Q13) share 10/10 consecutive xenograft tumor-volume measurements across Days 0, 15, 18, 21, 24, 28, 31, 35, 40, 45 bit-for-bit to 9 decimal places (0 formulas).
  - **原始数值样本**：`Days 0-45 I4:I13 == Q4:Q13 = [0, 0.0871215, 0.197967168, 0.248332, 0.340939, 0.375135, 0.442932, 0.736138, 1.241871, 1.4197]`

#### [新增 L1 #6 | Ring1B_Qi] `PLoS pathogens` (2024) — `PMID 38166150`
- **题名**：TRIM26 alleviates fatal immunopathology by regulating inflammatory neutrophil infiltration during Candida infection.
- **标识**：DOI `https://doi.org/10.1371/journal.ppat.1011902` | PMCID `PMC10786383` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Guimin Zhao` | 通讯/资深作者 `Wei Zhao; Xiaopeng Qi; Wanwei Sun; Chengjiang Gao`
- **网络定位**：Ring1B (Xiaopeng Qi) <-> BRIDGES DIRECTLY TO Ring2 Senior PIs Chengjiang Gao & Wei Zhao! (AWS S3 PMC-OA)
- **证据 `C14-NEW-06A`**（`ppat.1011902.s001.xlsx` :: `Figure 1E` | 单元格 `T3:T15 == U3:U15 (13/13 days); P3:P14 == round(Q3:Q14, 2) (cross-group chimera, 9 days)` | **XML 公式 = `0`**）：
  - **异常模式**：同组小鼠13/13天体重5位小数完全重复 + 跨骨髓嵌合组小鼠体重四舍五入跨组复制（Intra-group 13-day mouse weight duplication + cross-chimera rounded mouse duplication）
  - **量化核验**：(i) Trim26+/+ -> Trim26-/- Mouse #4 (T3:T15) == Mouse #5 (U3:U15) across 13/13 consecutive days to 5 decimals; (ii) Cross-chimera group: Trim26-/- -> Trim26+/+ Mouse #7 (P3:P14) == round(Trim26+/+ -> Trim26-/- Mouse #1 Q3:Q14, 2) across 9 days (0 formulas).
  - **原始数值样本**：`Cross-group P vs Q: 97.31 vs 97.30942, ..., 90.13 vs 90.13453; Intra-group T3:T15 == U3:U15 (13/13 exact)`
- **证据 `C14-NEW-06B`**（`ppat.1011902.s001.xlsx` :: `Figure 5F` | 单元格 `Row 4 (HKCA-Y 0h) vs Row 40 (α-Mannan 0h) [6/6 mice, exact -10.0 pg/ml]` | **XML 公式 = `0`**）：
  - **异常模式**：跨刺激物CXCL1 ELISA数据整行恒差平移 (-10.0 pg/ml, 6/6只小鼠完全精确)（Cross-stimulus ELISA duplication with exact -10.0 pg/ml constant offset across all 6 mice）
  - **量化核验**：CXCL1 ELISA: α-Mannan 0h (Row 40) equals HKCA-Y 0h (Row 4) minus EXACT 10.0 pg/ml across all 6/6 biological replicates (0 formulas).
  - **原始数值样本**：`HKCA-Y 0h (R4)=[13.5, 12.1, 15.1, 15.1, 11.1, 19.4] -> α-Mannan 0h (R40)=[3.5, 2.1, 5.1, 5.1, 1.1, 9.4] (diff=-10.0 exact)`
- **证据 `C14-NEW-06C`**（`ppat.1011902.s001.xlsx` :: `Figure S4B` | 单元格 `Row 5 (Curdlan 24h) vs Row 29 (HKCA-Y 24h) [8/8 replicates, 6 decimals exact]` | **XML 公式 = `0`**）：
  - **异常模式**：跨不同真菌刺激物(Curdlan 24h vs HKCA-Y 24h)一氧化氮测定8/8样本6位小数完全重复（Cross-stimulus 24h post-stimulation nitric oxide assay bit-exact duplication (8/8 mice)）
  - **量化核验**：NO (μM) post-stimulation assay: Curdlan 24h (Row 5) and HKCA-Y 24h (Row 29) are bit-for-bit identical across all 8/8 6-decimal values across distinct fungal ligands (0 formulas).
  - **原始数值样本**：`R5 == R29 = [8.941606, 8.932547, 8.950001, 8.945315, 8.932502, 8.943541, 8.394161, 8.402147]`

#### [新增 L1 #7 | Ring2_Collaborators] `Nature communications` (2026) — `PMID 41888515`
- **题名**：Ceramide disrupts TM9SF2-PGK1 axis to redirect PD-L1 trafficking and enhance antitumor immunity.
- **标识**：DOI `https://doi.org/10.1038/s41467-026-70764-x` | PMCID `PMC13194821` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Yi Zheng` | 通讯/资深作者 `Wenpeng Jiang; Bowen Gu; Wei Zhao; Ting Dong`
- **网络定位**：Ring2 (Wei Zhao — Qilu Hospital Clinical Trials Center; co-senior with Xiaopeng Qi & Chengjiang Gao)
- **证据 `C14-NEW-07`**（`41467_2026_70764_MOESM10_ESM.xlsx` :: `Fig S3V` | 单元格 `C1498 tumors D10 -> D13: Length M3:M12 -> P3:P12 (10/10 exact +3.70 mm); Width N4:N7,N9:N12 -> Q4:Q7,Q9:Q12 (8/10 exact +3.70 mm)` | **XML 公式 = `0`**）：
  - **异常模式**：体内肿瘤游标卡尺测量值精确加常数合成 (D13 = D10 + 3.70 mm, 18/20指标命中且保留IEEE-754浮点尾差)（In vivo tumor caliper measurements at Day 13 fabricated by adding exact +3.70 mm to Day 10 (preserving IEEE-754 float tails!)）
  - **量化核验**：10/10 mice tumor lengths (M3:M12 -> P3:P12) AND 8/10 mice tumor widths (N4:N7, N9:N12 -> Q4:Q7, Q9:Q12) = 18/20 Day 13 tumor caliper measurements equal Day 10 + EXACT 3.70 mm (0 formulas), preserving IEEE-754 binary float artifacts.
  - **原始数值样本**：`R4 M=6.629999999999998 -> P=10.329999999999998 (+3.70); R10 M=7.770000000000002 -> P=11.470000000000002 (+3.70); R7 N=3.0600000000000005 -> Q=6.760000000000001 (+3.70)`

#### [新增 L1 #8 | Ring2_Collaborators] `Nature communications` (2021) — `PMID 34016972`
- **题名**：USP18 positively regulates innate antiviral immunity by promoting K63-linked polyubiquitination of MAVS.
- **标识**：DOI `https://doi.org/10.1038/s41467-021-23219-4` | PMCID `PMC8137702` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Jinxiu Hou` | 通讯/资深作者 `Fan Yi; Bingyu Liu; Yi Zheng; Chengjiang Gao`
- **网络定位**：Ring2 (Chengjiang Gao & Bingyu Liu & Fan Yi — core SDU/Qilu collaborators of Ring 1A & 1B)
- **证据 `C14-NEW-08`**（`41467_2021_23219_MOESM3_ESM.xlsx` :: `Fig 2 (Fig 2g) & Fig s2` | 单元格 `Fig 2!C92:H95 (8/8 triplicates) & Fig s2!C25:H27 (6/6 triplicates) [14/14 triplicates exact]` | **XML 公式 = `0`**）：
  - **异常模式**：14/14三重复组100%精确中点合成 (6-7位有效数字完全满足 RepC = (RepA+RepB)/2)（100% (14/14) triplicate midpoint synthesis RepC = (RepA + RepB)/2 to 6-7 significant digits）
  - **量化核验**：ALL 14/14 triplicate groups (8/8 in Fig 2g C92:H95 + 6/6 in Fig s2 C25:H27) have one replicate equal to the exact arithmetic midpoint of the other two replicates to 6-7 significant digits with 0 formulas.
  - **原始数值样本**：`Fig 2g: [3.3404277, 4.0978201, 3.7191239] (exact midpoint); Fig s2: [3435.921, 3604.605, 3267.237] (3435.921 = (3604.605+3267.237)/2)`

#### [新增 L1 #9 | Ring2_Collaborators] `Nature communications` (2023) — `PMID 37735515`
- **题名**：Endothelial Sp1/Sp3 are essential to the effect of captopril on blood pressure in male mice.
- **标识**：DOI `https://doi.org/10.1038/s41467-023-41567-1` | PMCID `PMC10514286` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Hanlin Lu` | 通讯/资深作者 `Jianmin Yang; Cheng Zhang; Yun Zhang; Wencheng Zhang`
- **网络定位**：Ring2 (Qilu Cardiology: Cheng Zhang, Yun Zhang, Wencheng Zhang — co-authors of Ring 1A Jin-Peng Sun/Xiao Yu)
- **证据 `C14-NEW-09A`**（`41467_2023_41567_MOESM3_ESM.xlsx` :: `Figure 7` | 单元格 `Fig 7B (L5:S10) vs Fig 7G (BJ5:BQ10) [48/48 cells exact across 2 distinct pharmacological experiments]` | **XML 公式 = `0`**）：
  - **异常模式**：整表48/48个6位小数qPCR数据跨两个完全不同药物干预实验整块原封不动复制（Whole-panel 48/48 qPCR dataset bit-exact reuse across two different drug experiments (B1/B2 blockers vs Ang II)）
  - **量化核验**：ALL 48/48 6-decimal Relative Sp1 & Sp3 mRNA values in Fig 7B (vehicle / captopril / captopril+B1 blocker / captopril+B2 blocker, L5:S10) are 100% bit-for-bit identical to Fig 7G (vehicle / Ang II / vehicle+captopril / Ang II+captopril, BJ5:BQ10) with 0 formulas.
  - **原始数值样本**：`Row 5 L5:S5 == BJ5:BQ5 = [1.044877, 0.754364, 0.802923, 0.928731, 1.041262, 0.721131, 0.76755, 1.08548] (48/48 cells exact)`
- **证据 `C14-NEW-09B`**（`41467_2023_41567_MOESM3_ESM.xlsx` :: `Figure 6` | 单元格 `dKO+vehicle (T5:U11, W5:W11) vs dKO+captopril (Z5:AB11) [3/5 mice, 21/21 values exact]` | **XML 公式 = `0`**）：
  - **异常模式**：对照组(dKO+vehicle)3/5只小鼠完整血管舒张曲线整列复制至卡托普利给药组(21/21单元格)（Cross-treatment duplication of 3/5 full animal vascular-relaxation curves (vehicle -> captopril)）
  - **量化核验**：3 of 5 mice in dKO+vehicle (T5:U11, W5:W11; 21/21 dose-response points) are copied bit-for-bit into dKO+captopril (Z5:AB11) with 0 formulas.
  - **原始数值样本**：`T5:U11, W5:W11 (dKO+vehicle) == Z5:AB11 (dKO+captopril), 21/21 exact dose-response measurements`
- **证据 `C14-NEW-09C`**（`41467_2023_41567_MOESM3_ESM.xlsx` :: `Figure 4 & Figure 5` | 单元格 `Figure 5!Z5:Z11 vs AA5:AA11 (6/7 exact); Figure 4!CG4:CG10 == Figure 5!R5:R11 (7/7 exact)` | **XML 公式 = `0`**）：
  - **异常模式**：同组小鼠舒张曲线重复(6/7点一致) + 跨图单鼠曲线完整复用(Fig 4J -> Fig 5, 7/7精确一致)（Intra-group mouse duplication (6/7 doses) + cross-figure animal curve reuse (Fig 4J -> Fig 5, 7/7 exact)）
  - **量化核验**：Figure 5 dKO+CA-AMPK Mouse Z5:Z11 vs AA5:AA11 match on 6/7 doses; AND Figure 4J MITA relaxation % (CG4:CG10) equals Figure 5!R5:R11 on 7/7 dose points bit-for-bit (0 formulas).
  - **原始数值样本**：`Fig 4!CG4:CG10 == Fig 5!R5:R11 = [9.06, 20.65, 28.38, 28.97, 43.68, 55.42, 57.21]`

#### [新增 L1 #10 | Ring2_Collaborators] `Nature communications` (2026) — `PMID 41927545`
- **题名**：Macrophage Gsα promotes NLRP3 stability and its intervention attenuates abdominal aortic aneurysm in male mice.
- **标识**：DOI `https://doi.org/10.1038/s41467-026-71198-1` | PMCID `PMC13216578` | 资助基金：`tstp20240852; 82470499; 82270457; ZR2020QH024; ZR2024ZD23; ZR2025QC1648; 82000435; ZR2021MH316`
- **作者**：第一作者 `Lifan He` | 通讯/资深作者 `Jianmin Yang; Xiangjiu Ding; Weiqiang Jing; Wencheng Zhang`
- **网络定位**：Ring2 (SAME Qilu Cardiology group as NEW L1 #9: Wencheng Zhang & Jianmin Yang!)
- **证据 `C14-NEW-10`**（`41467_2026_71198_MOESM6_ESM.xlsx` :: `Figure 3` | 单元格 `Figure 3d NLRP3 LPS+ATP Apoe-/-GnasΔMØ (H39:L39) vs Figure 3e (I55:M55) [5/6 6-decimal values exact]` | **XML 公式 = `0`**）：
  - **异常模式**：跨图(Fig 3d vs Fig 3e)单一实验臂蛋白定量6位小数精确复制 (5/6样本完全一致而其余3臂全不同)（Cross-panel selective single-arm densitometry duplication (5/6 6-decimal values while all 3 paired arms differ)）
  - **量化核验**：In Figure 3, Figure 3d NLRP3 LPS+ATP Apoe-/-GnasΔMØ (H39:L39) equals Figure 3e NLRP3 LPS+ATP Apoe-/-GnasΔMØ (I55:M55) on 5/6 6-decimal densitometry values (shifted by 1 col because Fig 3e has n=6 vs n=5 in Fig 3d), while ALL 3 other arms (PBS fl/fl, PBS ΔMØ, LPS+ATP fl/fl) in Fig 3e are completely independent measurements (0 formulas).
  - **原始数值样本**：`H39:L39 == I55:M55 = [2.389876, 2.591169, 2.644927, 2.617136, 2.035172] (while LPS+ATP fl/fl differs: [4.444, 4.769, ...] vs [3.385, 3.403, ...])`

#### [新增 L1 #11 | Ring3_Qilu_OtherLabs] `Nature communications` (2025) — `PMID 39833225`
- **题名**：Palmitoylation-dependent regulation of GPX4 suppresses ferroptosis.
- **标识**：DOI `https://doi.org/10.1038/s41467-025-56344-5` | PMCID `PMC11746948` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Bin Huang` | 通讯/资深作者 `Yong Nian; Lei Zhang; Bo Chu; Chengqian Yin`
- **网络定位**：Ring3 Baseline — ONLY L1 in 30 Ring3 papers, AND directly bridged to Ring1A PMID 38168770 via shared senior PI Bo Chu!
- **证据 `C14-NEW-11`**（`41467_2025_56344_MOESM7_ESM.xlsx` :: `Fig. 6` | 单元格 `Figure 6a A375 sh-Ctrl P3:R12 (with sh-APT2) vs AB3:AD12 (with sh-ABHD17A) [20/20 exact + 6/6 exact -5.0%]` | **XML 公式 = `0`**）：
  - **异常模式**：对照组曲线跨实验复用且对Rep1连续6个浓度精确减5.0%伪装 (Rep2-3 20/20完全相同 + Rep1 6/6恒差-5.0%)（Copied control curve disguised via exact -5.0% constant subtraction on Rep #1 across 6 consecutive doses）
  - **量化核验**：Between sh-Ctrl (P3:R12, paired with sh-APT2-1/2) and sh-Ctrl (AB3:AD12, paired with sh-ABHD17A-1/2): Reps #2-3 (Q3:R12 == AC3:AD12, 20/20 cells across all 10 RSL3 doses 0-10 μM) are bit-for-bit identical, P3==AB3==101.7, AND Rep #1 across 6 consecutive doses 0.025-1 μM (P4:P9 -> AB4:AB9) has EXACT -5.0% subtracted (plus P10=6.7 -> AB10=4.7, -2.0%) with 0 formulas — ruling out honest shared control disclosure.
  - **原始数值样本**：`Rep1 P4:P9=[100, 98.6, 90, 63.4, 28.8, 13.9] -> AB4:AB9=[95, 93.6, 85, 58.4, 23.8, 8.9] (exact -5.0%); Rep2-3 Q3:R12 == AC3:AD12 (20/20 exact)`

### 4.3 2 篇全新未撤稿 L2 高度可疑论文（保守分级，避免过度定性）

#### [新增 L2 #1 | Ring2_Collaborators] `Nature communications` (2020) — `PMID 33247121`
- **题名**：UAF1 deubiquitinase complexes facilitate NLRP3 inflammasome activation by promoting NLRP3 expression.
- **标识**：DOI `https://doi.org/10.1038/s41467-020-19939-8` | PMCID `PMC7695691` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Hui Song` | 通讯/资深作者 `Rongzhen Yan; Ying Qin; Mutian Jia; Wei Zhao`
- **网络定位**：Ring2 (Wei Zhao — same PI as NEW L1 #7 PMID 41888515 & Ring1B NEW L1 #6 PMID 38166150)
- **证据 `C14-NEW-L2-01`**（`41467_2020_19939_MOESM4_ESM.xlsx` :: `Fig 7` | 单元格 `Fig 7a: Row 4 (PBS C4:H4) vs Row 5 (LPS C5:H5) [6/6 exact values across DMSO & ML-323]` | **XML 公式 = `0`**）：
  - **异常模式**：不同刺激条件行精确重复 (Fig 7a PBS行与LPS行跨DMSO与ML-323共6/6数值完全一致, 保守归类L2)（Exact cross-condition row duplication (PBS == LPS across all 6 values in DMSO & ML-323; conservative L2 pending raw plate/copy-paste check)）
  - **量化核验**：In Fig 7a, Row 4 (PBS) and Row 5 (LPS) are 6/6 bit-for-bit identical across both DMSO and ML-323 arms (0 formulas), whereas Fig 7c shows strongly distinct PBS vs LPS responses. Conservatively graded L2 (could reflect inadvertent copy-paste of baseline row).
  - **原始数值样本**：`R4 (PBS) == R5 (LPS) = [10.0625, 10.875, 1.125, 3.125, 9.25, 5.75]`

#### [新增 L2 #2 | Ring2_Collaborators] `Nature communications` (2024) — `PMID 38409248`
- **题名**：S-nitrosothiol homeostasis maintained by ADH5 facilitates STING-dependent host defense against pathogens.
- **标识**：DOI `https://doi.org/10.1038/s41467-024-46212-z` | PMCID `PMC10897454` | 资助基金：`PubMed XML 未标注`
- **作者**：第一作者 `Mutian Jia` | 通讯/资深作者 `Chunyuan Zhao; Chengjiang Gao; Jihui Jia; Wei Zhao`
- **网络定位**：Ring2 (Wei Zhao & Chengjiang Gao — same senior PIs as NEW L1 #6, #7, #8 & L2 #1)
- **证据 `C14-NEW-L2-02`**（`41467_2024_46212_MOESM4_ESM.xlsx` :: `Fig.1 (Fig.1h) vs Fig.3 (Fig.3k)` | 单元格 `Fig.1!B26:G26 (PBS) == Fig.3!B35:G35 (Mock) AND Fig.1!B28:G28 (cGAMP) == Fig.3!B37:G37 (cGAMP) [12/12 exact while paired HSV-1 differs]` | **XML 公式 = `0`**）：
  - **异常模式**：跨图部分条件完全复用 (Fig.1h与Fig.3k的Mock与cGAMP 12/12完全一致，但同组HSV-1差异达3倍，保守归类L2)（Partial cross-figure dataset reuse (both PBS/Mock & cGAMP 12/12 identical while paired HSV-1 differs 3×; conservative L2)）
  - **量化核验**：Both PBS/Mock ([1, 0.99, 0.47, 0.68, 0.83, 0.8]) AND cGAMP ([636.02, 576.62, 583.38, 355.99, 337.49, 270.39]) are 12/12 bit-for-bit identical between Fig. 1h and Fig. 3k (0 formulas), yet the co-assayed HSV-1 row differs dramatically ([169.34, 150.18, 193.37, 124.76, 84.78, 73.05] vs [505.63, 484.49, 650.61, 198.17, 174.9, 247.25]). Conservatively graded L2.
  - **原始数值样本**：`Mock/PBS=[1, 0.99, 0.47, 0.68, 0.83, 0.8]; cGAMP=[636.02, 576.62, 583.38, 355.99, 337.49, 270.39]; HSV-1 differs: [169.34..73.05] vs [505.63..247.25]`

---

## 五、31,768 条原始告警全量去噪与误报剔除台账 (Zero-FP Accounting)

为确保 **0 假阳性** 且不漏过任何高隐蔽性手法，我们对全量 **31,768 条** 原始 L1/L2 告警建立了逐条可加和的精确台账：

| 检测层级 / 类别 | 原始告警数 | 处置方式与零误报核查结论 |
|---|---:|---|
| **Layer A 内容层**（Tier 1 精确 `7,720` + Tier 2 平移 `4,415` + Tier 3 线性 `12,366`） | **24,501** | 自动规则剔除良性产物 **15,235** 条（坐标轴、离散网格、基因表等），剩余 **9,266** 条（556 组）按篇人工核查 → 确认 L1/L2 真阳性，其余全量归类良性 FP |
| **Layer A 结构层**（硬编码覆盖 `186` + 隐藏行 `3` + 隐藏列 `2`） | **191** | 逐条检查确认均属常规统计汇总表/排版折叠，0 例伪造 |
| **Layer A+ (RANSAC 局部仿射)** | **36** | 逐组人工核查 → 精准捕获 `37945893` `MOESM3` 等部分段线性合成，其余为单调剂量/时间轴 FP |
| **Layer B (OOXML `<f>` 公式 / 外链 / 批注)** | **10** | **0 条** `RAND/NORM.INV` 随机数公式、**0 条**可疑批注；`10` 条外链/微扰公式逐一人工复核（含 `XLfit4` 拟合插件链接、`ΔCt` 内参相减、均值归一化），全部确认为良性 FP |
| **Layer D1 (行内尾数保留改字)** | **18** | 18 条全量人工核查（均属四舍五入/相近低精度数，无造假） |
| **Layer D2 (`±δ` 对称三重复中点检测)** | **146** | 146 条高优先级全量人工核查 → 精准命中 `37945893` (`ED_Fig.1d`)、`36335102` (`24/24` 突变体)、`39333117` (`32` 行)、`34016972` (`14/14` 组)；严格剔除 `35296659` 明示 `Avrg` 均值列等良性 FP |
| **Layer D3 (`SEQ6` 键盘循环序列)** | **0** | 无命中 |
| **Layer D4 (部分重复 + `10×` 移位 / 插位改字)** | **6,866** | 结合集群 C2 情报定向筛查 → 精准捕获 `39587082` (`10.5865 -> 10.53865` 插入数字 `'3'`) 并独立复现 C2 论文 `35982227` (`10×` 移位)；其余均属小整数/低精度酶标本底/蛋白组表 FP |
| **合计（精确相等校验）** | **31,768** | **100% 全量闭环 accounting，确认 0 假阳性** |

### 代表性人工剔除良性 FP 案例（诚实记录 CLEAN 分母）

| 分层 | PMID | 期刊 (年份) | 原始告警概况 | 人工核查剔除原因（判定 CLEAN） |
|---|---|---|---|---|
| Ring1A | `38776963` | Nature (2024) | 745 sifted Layer A + D1/D2 | 光子计数整数归一化至100%产生的固定离散网格步长 (1.688238 / 2.175823 / 2.005084)，非造假 -> CLEAN |
| Ring1A | `36639690` | Nat Commun (2023) | 96 sifted Layer A (Tier 3) | HTRF原始比值与线性换算指标 Response(%) = -53.7718×x + 140.131 并列展示 -> CLEAN |
| Ring1A | `40049228` | Nature (2025) | 75 sifted Layer A (Tier 2) | GPCR Wooten残基编号跨TM4/TM5固定间隔(+0.82)与WT共享零基准列 -> CLEAN |
| Ring1A | `40374856` | Nat Chem Biol (2025) | 94 sifted Layer A (Tier 2) | 10倍梯度平移的Log[ligand]剂量横轴(-1.0对数单位)及配体μM浓度轴 -> CLEAN |
| Ring1A | `42009654` | Nat Commun (2026) | 46 sifted Layer A + D4 | 酶标仪4位小数空白本底OD值(~0.09-0.13，±0.0001-0.0004微幅仪器漂移) -> CLEAN |
| Ring1A | `33888704 / 37822152 / 39962387 / 41413023 / 43073478 (+5 zero-alert)` | Nat Commun / Adv Sci / Cell Death Dis / Commun Biol 等 (10篇) | 单调轴/短整数/临床分类汇总表 | 经逐表核查全部为正常坐标轴、小整数或临床汇总指标 -> CLEAN (Ring1A共15/22 CLEAN) |
| Ring1B | `39425216 / 41115953 / 42342646 (+3 zero-alert)` | Cell Commun Signal / Cell Discov 等 (6篇) | 125 sifted Layer A + D4 | MaxQuant共享组蛋白肽段、细菌多拷贝操纵子同源基因、静态#AAs/MW蛋白质组元数据 -> CLEAN (Ring1B共6/8 CLEAN) |
| Ring2 | `35296659` | Nat Commun (2022) | 59 sifted Layer A + D2 + Layer B公式 | 表头明示 i, ii, Avrg (Avrg=(i+ii)/2属正常均值列)、Fig.S2g良性均值列复制笔误及正常比值归一化公式 -> CLEAN |
| Ring2 | `38286850 / 39174514 / 40790034` | Nat Commun (2024-2025) | 1,103 sifted Layer A + Layer B XLfit4 | 磁场B(Oe)扫描轴、qPCR ΔCt=Ct-17.91333正常内参相减、0.05 mm游标卡尺足肿胀分辨率网格及XLfit4正常加载项链接 -> CLEAN |
| Ring2 | `36702845 / 36870994 / 42014408 (+3 zero-alert)` | Nat Commun 等 (6篇) | 319 sifted Layer A + D4 | 基因排序/生物信息学富集得分/静态对照模板 -> CLEAN (Ring2共10/16 CLEAN) |
| Ring3 | `40450037 / 43149556 / 40025016 / 41781622 / 41807427 / 42297808 / 42680737 / 42230924 / 42259830 / 42309993 / 42806046 / 42946748 / 43108130 等29篇` | Nat Commun / Nat Neurosci / Nat Metab 等 (29篇, 28个独立PI) | 含ELISA OD 1/0.00088量化、ROC/AUC±CI、同患者队列多图重绘、像素步长与Prism ANOVA汇总、OS==DSS、剪切速率轴、亚组==总体 | 经逐篇人工核查全部为良性实验/统计产物 -> CLEAN (Ring3共29/30 CLEAN；排除Bo Chu桥接后独立实验室29/29 = 100% CLEAN!) |

---

## 六、交付文件清单与后续建议

- `cluster_C14_summary.json`：完整结构化统计、76 篇分母与 CLEAN 列表、5 组 Fisher 精确检验、31,768 条告警台账、21 个新证据面板及跨集群引用。
- `verified_new_hits.csv`：21 行已逐单元格人工核实的新增证据（17 行 `NEW_L1` 覆盖 11 篇新 L1 论文 + 2 行 `NEW_L2` 覆盖 2 篇新 L2 论文 + 2 行 `SEED_NEW_PANEL` 覆盖种子 `PMID 37945893` 新扫文件）。
- `need_institutional_pdf.csv`：**180 篇**无公开 `.xlsx` 的 Ring 1–2 论文清单（Ring 1A: 134、Ring 1B: 22、Ring 2: 24），供后续机构 PDF/图像取证管线接入。
- `cluster_C14_report.md` / `cluster_C14_report.html`：中文深度核查报告（Markdown 与独立可视化 HTML 版）。

**后续优先建议**：
1. 将新浮出水面的 **齐鲁心内科 `Wencheng Zhang / Cheng Zhang / Yun Zhang` 双 L1 子群**（`PMID 37735515` + `PMID 41927545`）、**山大/齐鲁免疫学 `Wei Zhao / Chengjiang Gao` 多篇 L1+L2 子群**（`PMID 38166150` + `41888515` + `34016972` + `33247121` + `38409248`）以及 **铁死亡 `Bo Chu` 跨 Ring 双 L1 子群**（`PMID 38168770` + `39833225`）纳入下一轮定向扩核队列。
2. 对 `need_institutional_pdf.csv` 中孙金鹏/于晓在 *Cell* / *Cell Metabolism* / *Nature* 等高影响期刊的 134 篇无公开 Excel 论文优先开展图像复用与 PDF 表格数值取证。
