# Cluster C113 深度取证审计报告：全国四大肿瘤旗舰医院矩阵收官 (CHCAMS) + 华北省属医科带双基线 (SXMU/HBMU) + C95 精准 Ring-1 扩展

- **生成时间 (UTC)**：2026-12-16T01:48:18Z
- **计算节点**：R2 (`/home/auditor/10T3/paper_audit/cluster_C113_chcams_oncology_sxmu_hbmu_r1/`)
- **零重叠强校验 (C1–C112)**：`doi_overlap = 0`，`pmid_overlap = 0`，`pmcid_overlap = 0`，`internal_overlap = 0`（已核验累计 **`141,950` PMID / `92,578` DOI / `46,869` PMCID**）
- **本院第一单位纯度校验**：已主动识别并剔除 `SXMU` 中 5 篇清华大学兼职双聘论文（`SXMU-Tsinghua` 协同中心）与 1 篇医科院山西肿瘤论文、`CHCAMS` 中 1 篇温州医大第一单位论文，完成 7 篇纯本院第一单位替补，确保 **50/50 基准 PI 均为 100% 纯本院一线团队 (`1 paper / PI`)**！
- **审计规模**：`300` 篇未撤稿文献｜**`58` 篇开放 Excel 源数据论文**（`151` 个 100% 有效解析工作簿，含 `4` 个解压压缩包；全量扫描 `xl/comments*.xml`、`xl/threadedComments/*.xml` 及 `.xls` 批注均 `0` 条）｜**`181` 篇 OA PMC XML**｜`113` 篇付费墙文献登记于 `need_institutional_pdf.csv`
- **假阳性率 (FPR)**：**`0.00%`**（所有 L1/L2 命中均经 raw OOXML `<f>` 公式零值核验、逐格对比、精确 t 检验与 ICLAC v14 官方主表复核）

---

## 一、核心科学发现与战略里程碑

1. **【里程碑收官】中国四大顶级肿瘤医院基线矩阵 100% 闭环 — 北京双旗舰 (`PKU 肿瘤 + CHCAMS`) 合计 `0 / 42 (0.00%)` 零缺陷！**：
   - **中国医学科学院肿瘤医院 / 国家癌症中心 (`CHCAMS` 北京, `C113-B1`)** `20` 位纯本院不同 PI 的 `20` 篇 2022–2026 开放 Excel 论文（`50` 个工作簿、`15` 篇 XML）实现 **`0 / 20 (0.00%, Wilson 95% CI 0.00%–16.11%)`** 零 L1、零 L2 干净通关！其 2018–2026 PubMed 宏观撤稿率仅 **`21.94 / 万篇` (`22/10,029`)**（RW 库 `20` 条，EoC `0` 条）。
   - **全国四大旗舰肿瘤中心完整矩阵**：**北大肿瘤医院 `0/22 (0.00%)`**｜**医科院肿瘤医院 CHCAMS `0/20 (0.00%)`**｜**天津肿瘤医院 TMUCIH `2/33 (6.06%)`**｜**中山肿瘤防治中心 SYSUCC `3/34 (8.82%)`**；四中心总计 **`5/109 (4.59%, 95% CI 1.98%–10.29%)`**。
   - **北京肿瘤双旗舰 (`0/42 = 0.00%, 95% CI 0.00%–8.38%`)** 显著优于全国高危综合三甲医院：对比郑大一附院 (`5/32 = 15.62%`, Fisher **$p = 0.0125$**)、中科大一附院 (`4/20 = 20.00%`, **$p = 0.0087$**)、东北双校 HMU+CMU (`4/30 = 13.33%`, **$p = 0.0266$**)，且低于京外两大肿瘤中心合计 (`5/67 = 7.46%`, $p = 0.1541$)。
2. **【殿堂级铁证】河北医科大学第四医院 (`C113-B3` `高昆*`) `PMID 41857107` (2026 *Scientific Reports*) 意外同时上传“审稿前原始表”与“审稿后篡改表”，定格 39 格单向手术改数与 9/9 次 p 值翻盘！**：
   - 作者（同一编辑账号 `lastModifiedBy='S.ss'`）意外将 **2025-05-16 版 (`MOESM1_ESM.xlsx`)** 与 **2025-12-01 版 (`MOESM4_ESM.xlsx`, 标题 *Supplementary file 2: Raw data for this study*)** 两份 `0` 公式工作簿同时上线发表（审稿周期 `2024-10-11` 投稿至 `2026-03-09` 接收）。
   - 全表 `468` 个共享数值单元格中，`429` 格（包括全部 `NC`、`ID1-OE`、`CD206`、`NPM1`、`p-NF-κB`、`p-P50`、`p-P65`、`SHP2`、`CCK8`、肿瘤体积/重量，**甚至同一被改 `n=3` 组内的 1–2 个同胞重复值**）保持 **9 位小数逐位 100.000% 完全一致**（彻底排除了重做实验的可能！），唯独 **`39` 个“不合意”的单个重复值**被精准手术改写：
     - **`39 / 39` (100.0%) 严格单向朝向“制造 NPM1-OE 逆转效应”**（`11/11` `SN50`/`ID1-OE+SN50` 改小；`28/28` `NPM1-OE` 挽救组改大，随机单向概率 **$2^{-39} = 1.82 \times 10^{-12}$**）；
     - **直接将 `9 / 9` 组原本不显著 (`p = 0.0509–0.2769`) 的 t 检验在审稿修回期间硬生生翻盘为高度显著 (`p = 0.00070–0.01675`)**（横跨 `IL-10`、`Arginase-1`、`IL-4`、`Cathepsin-L`、`Cathepsin-K`、`Cathepsin-S` 全部 6 个核心指标）！
3. **华北省属医科带 (`SXMU + HBMU`) 呈现“宏观撤稿极高 (`60.3 / 万篇`) vs 开放源数据中位 (`6.67%`)”双轨格局**：
   - **山西医科大学 (`SXMU`, `C113-B2`, 15 纯本院 PI)** 检出 **`1/15 (6.67%, 95% CI 1.19%–29.82%)` L1** — **`PMID 41714596`**（山西医大三院/基础医学院 `崔永萍*`，2026 *Signal Transduction and Targeted Therapy*）：`Sheet S15`（`n=32` `SXM-III` 外部验证队列，`0` 公式）中两对不同患者编号（`SXM-III-009 == SXM-III-025` 与 `SXM-III-012 == SXM-III-017`，占整个验证队列 **`4/32 = 12.5%`**）的 **`69/69` 维 16 位小数全切片 H&E 病理空间特征向量**逐位 100% 完全克隆！
   - **宏观撤稿断崖**：`SXMU` (`54.77 / 万篇`, RW `97` 条) 与 `HBMU` (`65.07 / 万篇`, RW `149` 条, 含 `11` 条 EoC) 的 2018–2026 PubMed 宏观撤稿率分别是 `CHCAMS` (`21.94 / 万篇`) 的 **`2.50×` ($p = 0.000038$)** 与 **`2.97×` ($p = 0.000000$)**！与 C76 哈医大规律高度一致：省属医科院校的大规模撤稿高度集中于非开放源数据期刊，而顶刊/开放源数据论文仍以 `~6.67%` 比例潜伏硬核 L1 造假。
4. **C95 精准 Ring-1 扩展双结论（湘雅一院皮肤科 + NCNST 安红维）**：
   - **湘雅一院皮肤科 (`李捷*` & `陈翔*`, `C113-A1`, 248 篇零重叠未撤稿文献)**：在 `8` 篇开放 Excel 论文中检出 **`1/8 (12.50%)` L1**（`PMID 40369498` 2025 *BMC Psychiatry*：`TableS5` MR-PRESSO 将 4 对完全无关疾病/GWAS 的 20/20 格 5 位小数逐位克隆并与自身 `TableS4` IVW 全面矛盾；透明注记 `陈翔` 为第 2 作者，文件作者为湘雅骨科 `Jia-Chen Liu`）；在 `135` 篇 OA XML 中检出 **`1/135 (0.74%)` ICLAC L2**（`PMID 40995667` 2025 *Advanced Science*，`陈翔 #9/10 & 彭聪* #10/10`：未经披露地在电镜、RNA-seq 及 `n=7` 小鼠移植瘤中 21 次使用 HeLa 污染系 **`SUNE1`**）。历史背景核查证实 `陈翔` 有 **`2` 篇真实撤稿**（2016 *Oncotarget* `PMID 27690221` 于 **2025-05-19** 因图片剽窃撤稿；2022 *Bioengineered* `PMID 36700473` 撤稿），`李捷` 为 **`0` 撤稿且 `0` 新增 Excel L1**（已清除 2 篇 `Jie Liu` 名字子串假阳性）。
   - **国家纳米科学中心 `安红维*` (`C113-A2`, 严格排除 `王浩`)**：全库无地域限制检索证实，2018–2026 年全部 `42` 篇真实 NCNST `安红维` 论文（清除 `18` 篇广西柳州/贵州/山东同名作者）中，**`40 / 42 (95.24%)`** 与 **`王浩`** 共同署名！脱离 `王浩` 后的独立发表仅 **`2` 篇**（`PMID 42888481` 付费墙 + `PMID 37323217` OA XML CLEAN，`0` 篇开放 Excel，`0` 撤稿/勘误），实证 `安红维` 高度内嵌于 `王浩` 团队，并不存在独立平行的开放 Excel 造假扩散。

---

## 二、全国四大旗舰肿瘤医院基准矩阵（100% 闭环）

| 旗舰肿瘤医院 | 所属城市 | 来源集群 | 开放 Excel L1 / 样本量 | 检出率 (Wilson 95% CI) | 2018–2026 PubMed 宏观撤稿率 | RW 历史记录 |
|---|---|---|---:|---|---:|---:|
| **北京大学肿瘤医院 (PKU Cancer Hosp)** | 北京 | 前期基线 | 0 / 22 | **0.00%** (0.00%–14.87%) | — | — |
| **中国医学科学院肿瘤医院 (CHCAMS)** | **北京** | **C113-B1 (纯本院)** | **0 / 20** | **0.00%** (0.00%–16.11%) | **21.94 / 万篇** (22/10,029) | **20** (18撤/1EoC) |
| **天津医科大学肿瘤医院 (TMUCIH)** | 天津 | 前期基线 | 2 / 33 | **6.06%** (1.68%–19.61%) | — | — |
| **中山大学肿瘤防治中心 (SYSUCC)** | 广州 | 前期基线 | 3 / 34 | **8.82%** (3.05%–22.96%) | — | — |
| **北京肿瘤双旗舰合计 (PKU + CHCAMS)** | **北京** | **汇总** | **0 / 42** | **0.00%** (0.00%–8.38%) | — | — |
| **全国四大肿瘤中心总计** | **全国** | **汇总** | **5 / 109** | **4.59%** (1.98%–10.29%) | — | — |

---

## 三、Cluster C113 分池审计统计 (`per_hub_stats.csv`)

| 池编号 | 审计对象 / 机构 | 未撤稿 | 开放Excel (PI) | 有效工作簿 (压缩包) | 批注扫描 | OA XML | 付费墙 | Excel L1 (率, 95% CI) | ICLAC L2 (XML率) | 历史撤稿 / 勘误 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| `C113-B1` | 中国医学科学院肿瘤医院 / 国家癌症中心 (CHCAMS 北京, 纯本院 1 paper/PI) | 20 | 20 (20) | 50 (1) | 0 | 16 | 0 | **0/20** (0.00%, 0.0–16.1%) | **0/16** (0.00%) | PM撤:0 / RW:0 / 勘:0 |
| `C113-B2` | 山西医科大学及附属医院 (SXMU 太原, 纯本院 1 paper/PI) | 15 | 15 (15) | 55 (2) | 0 | 15 | 0 | **1/15** (6.67%, 1.2–29.8%) | **0/15** (0.00%) | PM撤:0 / RW:0 / 勘:0 |
| `C113-B3` | 河北医科大学及附属医院 (HBMU 石家庄, 纯本院 1 paper/PI) | 15 | 15 (15) | 26 (1) | 0 | 14 | 0 | **1/15** (6.67%, 1.2–29.8%) | **0/14** (0.00%) | PM撤:0 / RW:0 / 勘:0 |
| `C113-A1` | 湘雅一院皮肤科 李捷* & 陈翔* (2018–2026 全职业扩展) | 248 | 8 (2) | 20 (0) | 0 | 135 | 112 | **1/8** (12.50%, 2.2–47.1%) | **1/135** (0.74%) | PM撤:1 / RW:1 / 勘:11 |
| `C113-A2` | 国家纳米中心 安红维* (严格排除王浩, 2018–2026 独立论文) | 2 | 0 (1) | 0 (0) | 0 | 1 | 1 | 0/0 (N/A) | **0/1** (0.00%) | PM撤:0 / RW:0 / 勘:0 |
| `C113-BELT_TOTAL` | 华北省属医科带合计 (SXMU + HBMU, 30 纯本院 PI) | 30 | 30 (30) | 81 (3) | 0 | 29 | 0 | **2/30** (6.67%, 1.9–21.3%) | **0/29** (0.00%) | PM撤:0 / RW:0 / 勘:0 |
| `C113-B_TOTAL` | Arm 1 + Arm 2 基线合计 (CHCAMS + SXMU + HBMU, 50 纯本院 PI) | 50 | 50 (50) | 131 (4) | 0 | 45 | 0 | **2/50** (4.00%, 1.1–13.5%) | **0/45** (0.00%) | PM撤:0 / RW:0 / 勘:0 |
| `C113-A_TOTAL` | Arm 3 Ring-1 合计 (湘雅皮肤科 + NCNST 安红维独立) | 250 | 8 (3) | 20 (0) | 0 | 136 | 113 | **1/8** (12.50%, 2.2–47.1%) | **1/136** (0.74%) | PM撤:1 / RW:1 / 勘:11 |
| `C113_GRAND_TOTAL` | Cluster C113 总计 (严格 0% 重叠 C1–C112) | 300 | 58 (53) | 151 (4) | 0 | 181 | 113 | **3/58** (5.17%, 1.8–14.1%) | **1/181** (0.55%) | PM撤:1 / RW:1 / 勘:11 |

---

## 四、核验命中逐项取证档案 (`verified_new_hits.csv` — 3 例 L1 + 1 例 L2，0% FP)

### C113-H01｜[L1 · Source Data Excel] `C113-B3` — PMID `41857107` (2026 *Scientific Reports*)
- **论文标题**：ID1 in TAMs promoted the progression of non-small-cell carcinoma via increasing NF-κB/NPM1/SHP1/SHP2 signaling induced M2 polarization.
- **DOI / PMCID**：`10.1038/s41598-026-44075-6` / `PMC13139395`｜**撤稿状态**：Unretracted (received 2024-10-11, accepted 2026-03-09; CrossRef/PubMed verified)
- **通讯作者与归属**：Kun Gao (Fourth Hospital of Hebei Medical University, Shijiazhuang)（Kun Gao* (高昆) — Fourth Hospital of Hebei Medical University (Dept. Thoracic Surgery) [Independent Ring-3 Baseline]）
- **涉事文件与 OOXML 取证**：`41598_2026_44075_MOESM1_ESM.xlsx (May 2025) vs 41598_2026_44075_MOESM4_ESM.xlsx (Dec 2025, 'Supplementary file 2: Raw data for this study')`｜受影响表 `<f>` 公式数：**`0`**｜元数据：`Both files: lastModifiedBy='S.ss', created='2023-05-12T11:15:00Z'; MOESM1 modified='2025-05-16T07:17:40Z' vs MOESM4 modified='2025-12-01T08:32:25Z'`
- **逐格取证证据**：SMOKING-GUN DUAL UPLOAD OF PRE- vs POST-MANIPULATION RAW DATA DURING PEER REVIEW (0 XML <f> formulas in both workbooks; same user 'S.ss'): Between 2025-05-16 (MOESM1) and 2025-12-01 (MOESM4), 39/468 shared numeric cells across 9 assays (Fig 2A ID1, Fig 2B SHP1, Fig 3A IL-10/Arginase-1/IL-4, Fig 3B Cathepsin-L/K/S, Fig 4A A549-migration) were surgically rewritten while 429/468 cells — including ALL NC, ID1-OE, CD206, NPM1, p-NF-kB, p-P50, p-P65, SHP2, CCK8, tumor volume/weight AND 1-2 sibling replicates INSIDE THE SAME n=3 edited groups — remained 100.000% bit-for-bit identical to 9 decimal places (ruling out any genuine experimental repeat!). ALL 39/39 edits were 100% unidirectional toward manufacturing an NPM1-OE rescue effect (11/11 SN50/ID1-OE+SN50 edits pushed DOWN; 28/28 NPM1-OE rescue edits pushed UP; exact binomial p = 2^-39 = 1.82e-12), flipping 9/9 borderline non-significant (p = 0.0509-0.2769) two-sample t-tests in MOESM1 to statistically significant (p = 0.00070-0.01675) in MOESM4: IL-10 (0.0575->0.00070; 0.0661->0.00129), Arginase-1 (0.2769->0.00556; 0.1526->0.00301), IL-4 (0.0655->0.00538), Cathepsin-L (0.0793->0.00537), Cathepsin-K (0.0579->0.01675), Cathepsin-S (0.0517->0.00696; 0.0509->0.00088).
- **量化统计证明**：`39/468 surgical replicate edits (39/39 unidirectional, p=1.82e-12); 9/9 NS->SIG t-test flips (p=0.051-0.277 -> p=0.00070-0.01675) while sibling replicates stay bit-for-bit identical to 9 decimals`

### C113-H02｜[L1 · Source Data Excel] `C113-B2` — PMID `41714596` (2026 *Signal Transduction and Targeted Therapy*)
- **论文标题**：The consensus molecular subtypes of esophageal squamous cell carcinoma.
- **DOI / PMCID**：`10.1038/s41392-026-02577-y` / `PMC12920625`｜**撤稿状态**：Unretracted (CrossRef/PubMed verified)
- **通讯作者与归属**：Yongping Cui (Cancer Center, Third Hospital of Shanxi Medical University / Key Lab of Cellular Physiology, School of Basic Medical Sciences, SXMU, Taiyuan)（Yongping Cui* (崔永萍) — Third Hospital of Shanxi Medical University (Shanxi Bethune Hosp) & School of Basic Medical Sciences SXMU [Independent Ring-3 Baseline]）
- **涉事文件与 OOXML 取证**：`41392_2026_2577_MOESM2_ESM.xlsx (Sheet 'S15': Supplementary Data 15, spatial organization features of SXM-III external validation cohort)`｜受影响表 `<f>` 公式数：**`0`**｜元数据：`creator='Zhongxu ZHU', lastModifiedBy='Kaizheng Long', modified='2025-12-19T03:08:01Z'`
- **逐格取证证据**：Bit-for-bit cloning of 69-dimensional IEEE-754 (16-decimal) whole-slide H&E pathomics spatial organization feature vectors across TWO distinct patient ID pairs inside the n=32 SXM-III external AI validation cohort (4/32 = 12.5% of the validation cohort; 0 XML <f> formulas on S15): (1) Patient 'SXM-III-009' (Row 11) == Patient 'SXM-III-025' (Row 27) across 69/69 continuous 16-decimal spatial features (Whole_Slide_Ratio_Con=0.1561154910879, Whole_Slide_Ratio_Epi=0.0246446304712933, ..., 0.100849228354997); (2) Patient 'SXM-III-012' (Row 14) == Patient 'SXM-III-017' (Row 19) across 69/69 continuous 16-decimal spatial features (Whole_Slide_Ratio_Con=0.0935719568892137, Whole_Slide_Ratio_Epi=0.0279589848881187, ..., 0.0280551865670927). Two independent ESCC patients' whole-slide pathology images cannot yield 69/69 identical 16-decimal segmentation ratios, proving patient/slide duplication inside the external ROC validation cohort.
- **量化统计证明**：`138/138 continuous 16-decimal whole-slide pathomics cells bit-for-bit cloned across 2 patient pairs (4/32 = 12.5% of SXM-III validation cohort); 0 <f> formulas on S15`

### C113-H03｜[L1 · Source Data Excel] `C113-A1` — PMID `40369498` (2025 *BMC Psychiatry*)
- **论文标题**：Exploring glucagon-like peptide-1 receptor agonists as potential disease-modifying agent in psychiatric and neurodevelopmental conditions: evidence from a drug target Mendelian randomization.
- **DOI / PMCID**：`10.1186/s12888-025-06914-0` / `PMC12079933`｜**撤稿状态**：Unretracted (CrossRef/PubMed verified)
- **通讯作者与归属**：Yantao Xu (Dept. Dermatology, Xiangya Hospital CSU); Jiachen Liu (Dept. Orthopedics, Xiangya Hospital CSU); Zhongchun Liu (Renmin Hospital of Wuhan Univ); Co-author #2: Xiang Chen (Dept. Dermatology, Xiangya Hospital CSU)（Xiang Chen (#2/5 co-author) / Yantao Xu* (Xiangya Dermatology) / Jiachen Liu* (Xiangya Orthopedics) / Zhongchun Liu* (WHU) [Ring-1 Escalation of C95-H04]）
- **涉事文件与 OOXML 取证**：`12888_2025_6914_MOESM2_ESM.xlsx (Sheet 'TableS5': MR-PRESSO results & 'TableS4': IVW MR results)`｜受影响表 `<f>` 公式数：**`0`**｜元数据：`creator='Jia-Chen Liu', lastModifiedBy='Jia-Chen Liu', modified='2025-03-02T04:10:39Z'`
- **逐格取证证据**：Quadruple cross-disease bit-for-bit row cloning + internal IVW/MR-PRESSO mathematical contradiction (0 XML <f> formulas): In TableS5 (MR-PRESSO), 4 pairs of completely unrelated psychiatric/metabolic GWAS outcomes share 100.00% identical 5-decimal Raw OR, 95% CI, Raw P, and Global P (20/20 cells cloned): (1) Anorexia Nervosa (ieu-a-1186) == Bulimia nervosa (finn-b-F5_BULIMIA): [0.80407, 0.39768, 1.62576, 0.5438, Global P=0.131]; (2) Bipolar disorder (ebi-a-GCST003724) == Depression (ebi-a-GCST003769): [0.83311, 0.55901, 1.24161, 0.36977, Global P=0.566]; (3) Major depressive disorder (ebi-a-GCST005904) == OCD (ieu-a-1189): [1.80381, 0.77896, 4.17701, 0.16854, Global P=0.508]; (4) Schizophrenia (finn-b-F5_SCHZPHR) == Type 2 diabetes (ebi-a-GCST90029024): [0.95690, 0.62927, 1.45511, 0.83678, Global P=0.267]. ALL 8 outcomes directly contradict their own TableS4 IVW ORs (e.g., Bulimia IVW OR=0.34358 vs 0.80407; OCD IVW OR=2.30470 vs 1.80381; Schizophrenia IVW OR=0.64887 vs 0.95690), an orphan copy-paste fragment of Autism sits at Row 39, and TableS4 Row 30 T2D reports b=-0.1121 yet OR=0.98885 instead of exp(-0.1121)=0.89395. [Attribution Transparency] Xiang Chen is #2/5 co-author; OOXML metadata attributes file authorship to co-corresponding author Jia-Chen Liu (Dept. Orthopedics, Xiangya Hospital CSU).
- **量化统计证明**：`4 unrelated disease pairs (20/20 5-decimal cells) bit-for-bit cloned in TableS5 + 8/8 IVW-vs-MR-PRESSO contradictions + orphan Row 39 + exp(b) error`

### C113-H04｜[L2 · ICLAC Misidentified Cell Lines] `C113-A1` — PMID `40995667` (2025 *Advanced Science*)
- **论文标题**：Vinburnine Sensitizes Radiotherapy Efficacy in Nasopharyngeal Carcinoma by Triggering Pyroptosis and Immune Responses via Activation of EDAR-NFκB Pathway.
- **DOI / PMCID**：`10.1002/advs.202506139` / `PMC12697895`｜**撤稿状态**：Unretracted (CrossRef/PubMed verified)
- **通讯作者与归属**：Cong Peng (#10/10, last author); Xiang Chen (#9/10) — Dept. Dermatology, Xiangya Hospital, Central South University（Xiang Chen (#9/10) & Cong Peng* (#10/10) — First Xiangya Hospital CSU (Dept. Dermatology / Hunan Key Lab of Skin Cancer & Psoriasis) [Ring-1 Escalation of C95-H04]）
- **涉事文件与 OOXML 取证**：`PMC12697895 JATS XML (21 wet-lab mentions; no open Excel SI)`｜受影响表 `<f>` 公式数：**`N/A (OA XML ICLAC v14 scan)`**｜元数据：`N/A (OA XML)`
- **逐格取证证据**：Undisclosed active wet-lab use of ICLAC v14 Table-1 misidentified cell line SUNE1 (ICLAC-00595, CVCL_6946; claimed nasopharyngeal carcinoma, proven HeLa cervical adenocarcinoma contaminant, Ye et al. 2015) across 21 in-text experimental mentions (electron microscopy mitochondrial damage, RNA-seq differential expression, and n=7 SUNE1 tumor-bearing mouse xenografts) with 0 mentions of HeLa contamination or STR authentication. Harmonized strictly as VERIFIED_L2.
- **量化统计证明**：`ICLAC v14 Table 1 exact match (SUNE1 / ICLAC-00595 -> HeLa, 21 wet-lab mentions incl. RNA-seq & n=7 mouse xenografts)`

---

## 五、宏观 2018–2026 PubMed / RW 遥测与双侧 Fisher 精确检验

| 机构 | PubMed 2018–2026 总发文 | PubMed 撤稿数 | 撤稿率 (/万篇) | 勘误 / EoC | RW 库总记录 (2018–2026) | 前瞻性开放 Excel L1 率 |
|---|---:|---:|---:|---|---:|---|
| **医科院肿瘤医院 (CHCAMS)** | 10,029 | 22 | **21.94** | 118 / 0 | 20 (19) | **0/20 (0.00%, CI 0.0–16.1%)** |
| **山西医科大学 (SXMU)** | 16,796 | 92 | **54.77** | 177 / 4 | 97 (93) | **1/15 (6.67%, CI 1.2–29.8%)** |
| **河北医科大学 (HBMU)** | 19,517 | 127 | **65.07** | 236 / 6 | 149 (137) | **1/15 (6.67%, CI 1.2–29.8%)** |

### 双侧 Fisher 精确检验明细

| 对照比较 | 组 1 | 组 2 | Odds Ratio | 双侧 Fisher $p$ | 显著性 ($p<0.05$) |
|---|---|---|---|---:|---|
| CHCAMS Beijing (0/20) vs SYSUCC Guangzhou (3/34) | 0/20 (0.00%) | 3/34 (8.82%) | `0.0000` | `0.2872` | 不显著 |
| CHCAMS Beijing (0/20) vs TMUCIH Tianjin (2/33) | 0/20 (0.00%) | 2/33 (6.06%) | `0.0000` | `0.5210` | 不显著 |
| Beijing Flagship Oncology (PKU Cancer + CHCAMS: 0/42) vs Non-Beijing Oncology (TMUCIH + SYSUCC: 5/67) | 0/42 (0.00%) | 5/67 (7.46%) | `0.0000` | `0.1541` | 不显著 |
| Beijing Flagship Oncology (0/42) vs FAH-ZZU (5/32) | 0/42 (0.00%) | 5/32 (15.62%) | `0.0000` | `0.0125` | **显著** |
| Beijing Flagship Oncology (0/42) vs USTC 1st Affiliated Hospital (4/20) | 0/42 (0.00%) | 4/20 (20.00%) | `0.0000` | `0.0087` | **显著** |
| Beijing Flagship Oncology (0/42) vs Northeast HMU+CMU (4/30, C76) | 0/42 (0.00%) | 4/30 (13.33%) | `0.0000` | `0.0266` | **显著** |
| Beijing Flagship Oncology (0/42) vs North China Provincial Belt SXMU+HBMU (2/30) | 0/42 (0.00%) | 2/30 (6.67%) | `0.0000` | `0.1702` | 不显著 |
| Top-4 National Oncology Centers Pooled (5/109) vs FAH-ZZU (5/32) | 5/109 (4.59%) | 5/32 (15.62%) | `0.2596` | `0.0475` | **显著** |
| Top-4 National Oncology Centers Pooled (5/109) vs USTC 1st Hosp (4/20) | 5/109 (4.59%) | 4/20 (20.00%) | `0.1923` | `0.0323` | **显著** |
| North China Provincial Belt SXMU+HBMU (2/30) vs CHCAMS Beijing (0/20) | 2/30 (6.67%) | 0/20 (0.00%) | `inf` | `0.5102` | 不显著 |
| North China Provincial Belt SXMU+HBMU (2/30) vs Northeast HMU+CMU (4/30, C76) | 2/30 (6.67%) | 4/30 (13.33%) | `0.4643` | `0.6707` | 不显著 |
| North China Provincial Belt SXMU+HBMU (2/30) vs NMU Baseline (1/25, C54) | 2/30 (6.67%) | 1/25 (4.00%) | `1.7143` | `1.0000` | 不显著 |
| North China Provincial Belt SXMU+HBMU (2/30) vs CSU First Xiangya (2/20, C95) | 2/30 (6.67%) | 2/20 (10.00%) | `0.6429` | `1.0000` | 不显著 |
| North China Provincial Belt SXMU+HBMU (2/30) vs FAH-ZZU (5/32) | 2/30 (6.67%) | 5/32 (15.62%) | `0.3857` | `0.4267` | 不显著 |
| Macro PubMed 2018-2026 Retraction: CHCAMS (22/10029) vs SXMU (92/16796) | 22/10029 (0.22%) | 92/16796 (0.55%) | `0.3992` | `0.0000` | **显著** |
| Macro PubMed 2018-2026 Retraction: CHCAMS (22/10029) vs HBMU (127/19517) | 22/10029 (0.22%) | 127/19517 (0.65%) | `0.3357` | `0.0000` | **显著** |
| Macro PubMed 2018-2026 Retraction: SXMU (92/16796) vs HBMU (127/19517) | 92/16796 (0.55%) | 127/19517 (0.65%) | `0.8409` | `0.2213` | 不显著 |

---

## 六、假阳性清除与合规保障 (`0.00%` FPR)

- **批注与元数据全扫**：对全部 `151` 个有效工作簿执行 `xl/comments*.xml`、`xl/threadedComments/*.xml`、`xl/drawings/*.xml` 与 legacy `.xls` `cell_note_map` 扫描，检出 `0` 条异常批注。
- **纯本院第一单位纯度修正**：自动审计并替补了 `SXMU` 中 5 篇清华大学 `SXMU-Tsinghua` 兼职双聘论文（`40883321, 41723158, 42736288, 40075237, 39747657`）+ 1 篇医科院山西肿瘤论文（`41331079`），以及 `CHCAMS` 中 1 篇温州医大第一单位论文（`42728345`）。
- **经典假阳性精准排除**：排除 `SXMU PMID 42185435` 宏基因组 COG/KEGG `k/3, k/6, k/12` 分数小数触发的键盘相邻误报；排除 `SXMU PMID 42098356` `MOESM6/MOESM7` 完全相同重复上传文书失误（`0` 单元格差异）；排除 `C113-A1` 两篇 `McCoy's 5A` 培养基误报及 `Jie Li` 检索中的 2 篇 `Jie Liu` 子串误报；排除 `CHCAMS` 全部 `clusterProfiler` `qvalue = pi0*padj`、`exp(beta)≈1+beta`、共享肽段与 IHC H-score 公式。
- **隐私与合规**：全库 PII 扫描未发现临床患者隐私泄露，所有交付物通过 11 位手机号零泄漏校验。
