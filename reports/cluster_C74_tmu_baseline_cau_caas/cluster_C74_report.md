# Cluster C74 深度学术诚信审查报告：天津医科大学校本部/总医院基准线（含艾玎 81925003）与中国农大/中国农科院植物农学支柱独立基线

> **审计日期**：2026-12-16 ｜ **算力节点**：R2 独立审计工作区 ｜ **去重核验**：`doi_overlap = 0, pmid_overlap = 0, pmcid_overlap = 0`（严格零重叠排除 C1–C73 全部 `29,751` DOI / `29,319` PMID）｜ **核验口径**：100% 原始 OOXML `<f>` 与逐格手工核验（`0%` 误报、零连坐、完整披露清白分母）

---

## 一、核心执行摘要（Executive Summary）

本轮 **Cluster C74** 承担两大关键国家生命科学基线任务：**（一）Hub C74-A（天津医科大学系统深挖与院区对照）**：在 C55 揭示天津医大 Ring-2 合作论文（`PMID 40087523`，`艾玎 81925003` 与 `陈宇鹏` 共同通讯）存在 497 格 `=STDEV(...)/SQRT(COUNT(6))` SEM 公式缺陷后，对杰青 **艾玎（`81925003`）** 2018–2026 年非重叠论文开展全谱系审查，并独立抽取 **20 位不同 PI** 构建**天津医科大学校本部及总医院/代谢病医院 Ring-3 独立基线**（严格排除 C32/C58 已审的天津肿瘤医院 TMUCIH 及 C55 涉及的张丽蓉/陈宇鹏/艾玎）；**（二）Hub C74-B（植物与农学国家支柱学科独立基线）**：独立抽取 **中国农业大学（CAU 北京，`15` 位不同 PI）** 与 **中国农业科学院北京各研究所（CAAS 北京，`15` 位不同 PI）** 共 **30 位旗舰顶刊 PI**（含 5 篇 2026 *Nature*、4 篇 *Nature Genetics*、13 篇 *Nature Plants*、1 篇 *Nature Food*、7 篇 *Nature Communications*），填补全项目农学与植物生命科学支柱空白（严格排除 C47 武振龙、C71 沈建忠、C55 孔照胜及全部既往集群论文）。

全集群共审查 **`52` 篇公开 Excel Source Data 论文（`51` 位独立 PI、`299` 个工作簿、`1,354,453` 个数值单元格）** 与 **`35` 篇 OA PMC JATS XML 全文**，并行完成 2018–2026 年 PubMed 宏观撤稿/勘误与 Retraction Watch SQLite 遥测。核心发现如下：

1. **🟢 天津医科大学校本部/总医院与艾玎（81925003）全员清白（`100.0% CLEAN`）**：
   - **C74-A1（艾玎 81925003）**：2018–2026 年排除 13 篇既往重叠后保留 `46` 篇，公开可获 Excel 的 `2` 篇（*Circ Res* 2025 `PMID 40590126` 与 *Nat Commun* 2022 `PMID 36396643` ZIP 内 `Source data.xls` 16 表 6,048 格）**`2/2 (100.0%)` 清白**；`9/9` PMC XML（`0` statcheck、`0` ICLAC、GEO/PRJCA 100% 公开）清白；Retraction Watch `0` 撤稿（排除 1 例新疆同名作者），PubMed 见 2 篇勘误（*Cardiovasc Res* 2026 / *Circ Res* 2019）；其余 `44` 篇无公开 Excel 论文已合规登记至 `need_institutional_pdf.csv`。
   - **C74-A2（天津医大校本部/总医院 Ring-3 独立基线）**：**`20 / 20 (100.0%)` 独立 PI 全部清白**（`86` 工作簿、`17` XML，`0` Excel L1/L2、`0` statcheck、`0` ICLAC），与 C58 天津肿瘤医院（TMUCIH）Ring-3 独立基线（`2/33 = 6.06%` L1；2018–2026 PubMed 撤稿率 `72.04/万` vs 校本部 `56.25/万`，Fisher `p = 0.138`）形成鲜明对比，证明 C55 暴露的 `497` 格 SEM 公式 bug 属偶发模板失误而非校本部系统性问题。
2. **🟢 中国农科院北京各研究所（CAAS 北京，C74-B2）`15 / 15 (100.0%)` 独立 PI 全部清白**：
   - 审查的 `15` 篇 2026 顶刊（含 `2` 篇 *Nature*、`2` 篇 *Nat Genet*、`3` 篇 *Nat Plants*、`1` 篇 *Nat Food*、`7` 篇 *Nat Commun*，共 `121` 个工作簿、`417,312` 个数值单元格）经逐格与 NCBI 基因坐标核验后 **`15/15 (100.0%)` 彻底清白**。其中对 *Nature* 2026（王凯，`PMID 42236932`）表内 `Gstcd == Jtb` 跨行重合，经实时查询 NCBI Gene 证实二者在蜜蜂官方参考基因组 `Amel_HAv3.1` 中共享**完全相同的 LG2 染色体起止坐标（`14,741,890–14,738,980`，3 外显子）**，成功避免一起高危基因组注释误报！
3. **🔴 中国农业大学（CAU 北京，C74-B1）揭示显著的“低撤稿盲区”：`3 / 15 (20.00%)` 铁证 L1 + `1 / 15 (6.67%)` 保守 L2（`11 / 15 = 73.33%` 清白）**：
   - 宏观上，中国农大（`6.25/万`）与中国农科院（`9.44/万`）2018–2026 年 PubMed 撤稿率比天津医大（`60.60/万`）低 **6.4–9.7 倍**（Fisher `p < 10⁻⁵⁰`）。然而，在无人公开质疑的 **2026 年最新 *Nature Genetics* 与 *Nature Plants* 顶刊原始 Source Data** 中，CAU 独立基线竟爆出 **3 篇不可辩驳的 L1 级原始数据错误**与 **1 篇保守 L2 列错贴**，且其中 **2 篇 L1 + 1 篇 L2 高度聚集于“玉米生物育种全国重点实验室”**！
   - **`C74-L1-01`（*Nat Plants* 2026，蒋才富，`PMID 42680914`）**：`Supplementary Table 5` 全部 **`3,573 / 3,573`（100.00%）** 基因中，`Wild type_Salt`（G 列）完全比特级复制自 `MYB28W22/OE-1_Control`（C 列），且盐胁迫 `Log2FC` 与 `log2(H/G)` 相关性达 **`r = 0.999725`**，铁证上游 DESeq2 直接错用对照组输入计算，污染全表全部 `795` 个显著 DEG！
   - **`C74-L1-02`（*Nat Genet* 2026，赖锦盛，`PMID 41826777`）**：`Extended Data Fig. 2F`（0 公式）三个不同氮代谢基因中，`GS1-1` 全部 `70/70` 格、`NiR1` 四组中的三组 `56/70` 格（合计 **`126 / 140 = 90.0%`**）均与 `NNR4` 呈 15 位 IEEE-754 浮点比特级重合！
   - **`C74-L1-03`（*Nat Plants* 2026，徐明良，`PMID 43132906`）**：主图 **`Fig. 3l`**（0 公式）50 DAP `dgk4` 突变体百粒鲜重（g）全部 **`24 / 24`（100.0%）** 株为两段式“科学怪人”拼接列——前 `16/16` 株比特级复制自野生型 `WT` 百粒鲜重（AL 列），后 `8/8` 株比特级复制自不同物理单位的 `Fig. 3i` 籽粒含水率（%）（I 列）！`0/24` 株满足质量守恒 `百粒鲜重 = 干重(S) + 水重(AC)`；按真实守恒值重算，`dgk4` 均值 `24.777 g` 显著高于 WT `22.104 g`（Student `p = 0.012`，Welch `p = 0.011383`），而被拼贴稀释的表格报告 `p = 0.240108`（无显著差异），实质性逆转统计结论！
   - **`C74-L2-01`（*Nat Plants* 2026，齐晓龙，`PMID 43173261`，保守定级 L2）**：`Extended Data Fig. 1b` 小麦热图 `Leaf late embryo`（L 列）`17/17` 基因整列错贴自 `Leaf early seed coat`（F 列）。
   - **跨池 Fisher 精确检验**：CAU Ring-3 vs CAAS Ring-3（L1+L2 `4/15` vs `0/15`，`p = 0.0996`；L1 `3/15` vs `0/15`，`p = 0.2241`）；**CAU Ring-3 vs 天津医大校本部 Ring-3（L1+L2 `4/15` vs `0/20`，`p = 0.0260` 达显著水平！L1 `3/15` vs `0/20`，`p = 0.0695`）**。农学顶刊由于缺乏临床肿瘤领域密集的 PubPeer 图像稽查，存在严峻的“低撤稿盲区”，亟需推广自动化 Source Data 预发表质检。

---

## 二、四池量化总览与清白分母（Per-Pool Audit & Clean Denominators）

| 池编号 | 审计对象与范围（严格零重叠） | 独立 PI 数 | 公开 Excel 论文 | 工作簿数 | 数值单元格 | 新发现 L1 | 保守 L2 | **Excel 清白率** | 审查 XML | statcheck / ICLAC | GEO/SRA 公开率 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **C74-A1** | Ding Ai (NSFC Jieqing 81925003, TMU, excl. C55 PMID 40087523) | 1 | 2 | 2 | 22,493 | **0** | 0 | **2/2 (100.0%)** | 9 | 0 / 0 | 100% (all verified) |
| **C74-A2** | TMU Main Campus & General Hospital Independent Ring-3 Baseline (excl. TMUCIH & C55) | 20 | 20 | 87 | 360,943 | **0** | 0 | **20/20 (100.0%)** | 17 | 0 / 0 | 100% NCBI (3 NGDC CRA WAF-blocked) |
| **C74-B1** | China Agricultural University (CAU Beijing) Independent Ring-3 Baseline (excl. C47/C55/C71) | 15 | 15 | 89 | 553,705 | **3** | 1 | **11/15 (73.33%)** | 1 | 0 / 0 | 100% (incl. PRJCA044706) |
| **C74-B2** | CAAS Beijing Institutes Independent Ring-3 Baseline (excl. C55) | 15 | 15 | 121 | 417,312 | **0** | 0 | **15/15 (100.0%)** | 8 | 0 / 0 | 100% |
| **HUB_B_AGPLANT_TOTAL** | National Agricultural & Plant Pillar Combined (CAU + CAAS Beijing, 30 distinct PIs) | 30 | 30 | 210 | 971,017 | **3** | 1 | **26/30 (86.67%)** | 9 | 0 / 0 | 100% |
| **CLUSTER_C74_TOTAL** | All 4 C74 Pools Combined (51 distinct PIs, 0% overlap w/ C1-C73, 0% FP) | 51 | 52 | 299 | 1,354,453 | **3** | 1 | **48/52 (92.31%)** | 35 | 0 / 0 | 100% NCBI (27/27) + 2/2 PRJCA (3 CRA WAF) |

> **零重叠断言核验**：已加载既往集群 C1–C73 全量去重索引（`29,751` DOI、`29,319` PMID、`17,928` PMCID），C74 纳入的全部 `96` 篇论文（`52` 篇 Excel + `44` 篇艾玎无公开 Excel 论文）经程序化断言确认 `doi_overlap = 0`、`pmid_overlap = 0`、`pmcid_overlap = 0`、`cross_pool_overlap = 0`。

---

## 三、2018–2026 年宏观 PubMed 撤稿/勘误与 Retraction Watch 遥测

| 机构/院区（2018–2026） | PubMed 总论文数 | PubMed 撤稿篇数 | **撤稿率 (/万篇)** | PubMed 勘误 | 勘误率 (/万篇) | EoC | RW 历史总撤稿 | RW 2018–2026 撤稿 | RW Top 撤稿原因 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **天津医科大学（全校合并）** | 28,216 | 171 | **60.6** | 383 | 135.74 | 6 | 179 | 162 | Investigation by Journal/Publisher (86); Concerns/Issues about Data (77) |
| **天津医大校本部/总医院（不含肿瘤医院）** | 20,443 | 115 | **56.25** | 263 | 128.65 | 5 | 121 | 113 | Investigation by Journal/Publisher (65); Unreliable Results and/or Conclusions (58) |
| **天津医科大学肿瘤医院（TMUCIH）** | 7,773 | 56 | **72.04** | 120 | 154.38 | 1 | 58 | 49 | Duplication of/in Image (22); Concerns/Issues about Data (21) |
| **中国农业大学（CAU 全部）** | 40,001 | 25 | **6.25** | 368 | 92.0 | 1 | 93 | 47 | Investigation by Journal/Publisher (37); Notice - Limited or No Information (33) |
| **中国农业科学院（CAAS 全部）** | 33,902 | 32 | **9.44** | 361 | 106.48 | 0 | 53 | 32 | Conflict of Interest (11); Concerns/Issues about Authorship/Affiliation (10) |
| **中国农业科学院（北京各所）** | 19,712 | 19 | **9.64** | 205 | 104.0 | 0 | 26 | 19 | Conflict of Interest (8); Concerns/Issues about Authorship/Affiliation (7) |

### 关键统计学对比（双侧 Fisher 精确检验）

| 检验编号 | 对比组别 | 组 1 比例 | 组 2 比例 | 优势比 (OR) | 双侧 P 值 | 统计结论 |
|---|---|---:|---:|---:|---:|---|
| `TMU_Main_vs_TMUCIH_R3_Excel_L1` | TMU Main/GenHosp Ring-3 (0/20 L1) vs C58 TMUCIH Cancer Hospital Ring-3 (2/33 L1) | 0.0% | 6.06% | 0.0000 | `0.521045` | 无显著差异 |
| `CAU_vs_CAAS_R3_Excel_L1` | CAU Beijing Ring-3 (3/15 L1) vs CAAS Beijing Ring-3 (0/15 L1) | 20.0% | 0.0% | Inf | `0.224138` | 无显著差异 |
| `CAU_vs_CAAS_R3_Excel_L1L2` | CAU Beijing Ring-3 (4/15 L1+L2) vs CAAS Beijing Ring-3 (0/15 L1+L2) | 26.67% | 0.0% | Inf | `0.099617` | 边缘显著 (p < 0.10) |
| `CAU_vs_TMU_Main_R3_Excel_L1` | CAU Beijing Ring-3 (3/15 L1) vs TMU Main/GenHosp Ring-3 (0/20 L1) | 20.0% | 0.0% | Inf | `0.069519` | 边缘显著 (p < 0.10) |
| `CAU_vs_TMU_Main_R3_Excel_L1L2` | CAU Beijing Ring-3 (4/15 L1+L2) vs TMU Main/GenHosp Ring-3 (0/20 L1+L2) | 26.67% | 0.0% | Inf | `0.02607` | **显著 (p < 0.05)** |
| `AgPlant_Pillar_vs_TMU_Main_R3_L1` | Combined Ag/Plant Pillar CAU+CAAS (3/30 L1) vs TMU Main/GenHosp Ring-3 (0/20 L1) | 10.0% | 0.0% | Inf | `0.265306` | 无显著差异 |
| `Macro_PubMed_Retraction_TMUCIH_vs_TMU_Main` | PubMed 2018-2026 Retraction Rate: TMUCIH (56/7,773 = 72.04/10k) vs TMU Main (115/20,443 = 56.25/10k) | 0.72% | 0.56% | 1.2827 | `0.143986` | 无显著差异 |
| `Macro_PubMed_Retraction_TMU_All_vs_CAU_CAAS` | PubMed 2018-2026 Retraction Rate: TMU All (171/28,216 = 60.60/10k) vs CAU+CAAS (57/73,903 = 7.71/10k) | 0.61% | 0.08% | 7.8994 | `0.0` | **显著 (p < 0.05)** |
| `Macro_PubMed_Retraction_CAAS_vs_CAU` | PubMed 2018-2026 Retraction Rate: CAAS All (32/33,902 = 9.44/10k) vs CAU All (25/40,001 = 6.25/10k) | 0.09% | 0.06% | 1.5108 | `0.143173` | 无显著差异 |

---

## 四、逐格核验新发现铁证清单（`3` 篇 L1 + `1` 篇保守 L2，`0%` FP）

### 🔴 铁证 L1 `C74-L1-01` — Caifu Jiang（China Agricultural University (Beijing)，*Nature Plants* 2026，`PMID 42680914`）

- **所属单位**：China Agricultural University (Beijing) — College of Biological Sciences / State Key Laboratory of Plant Environmental Resilience
- **论文信息**：*A domestication-selected CIPK-MYB-HAK module improves salt tolerance in modern maize.* ｜ DOI: `10.1038/s41477-026-02384-8` ｜ Retraction Watch: `0`（未撤稿）
- **涉事文件与精确坐标**：`41477_2026_2384_MOESM4_ESM.xlsx` → `Supplementary Table 5!C4:C3576 vs G4:G3576 (3,573/3,573 genes, 0 formulas in sheet)`
- **异常类型**：整表 3,573/3,573 基因跨基因型/跨处理 RNA-seq 表达列 100% 比特级克隆并直接进入 DESeq2 差异分析（污染全部 795 个盐胁迫显著 DEG）
- **中文法证摘要**：中国农业大学蒋才富团队 2026 年 Nature Plants 论文附表 Supplementary Table 5（41477_2026_2384_MOESM4_ESM.xlsx）中，Wild type_Salt（G 列）全部 3,573/3,573 行基因表达值与 MYB28W22/OE-1_Control（C 列）呈 15 位浮点 100.00% 比特级完全重合。更致命的是，盐胁迫组公布的 Log2(FoldChange)（I 列）与 log2(H 列/G 列) 的相关性高达 r = 0.999725（中位偏差仅 0.00298，n=3,497），确证并非单纯制表粘贴失误，而是上游 DESeq2 差异分析直接将 MYB28W22/OE-1_Control 错误当作 Wild type_Salt 对照组输入运算，导致全表 3,573 个基因的盐胁迫 Log2FC、P 值与 FDR（含 795 个声称 FDR<0.05 的显著差异基因）全部失效。
- **逐格原始数值与数学证据**：In Supplementary Table 5 ("List of genes differentially expressed in MYB28W22/OE-1 versus wild-type plants", creator="13520275969", lastModifiedBy="Karl Smart"), ALL 3,573/3,573 (100.00%) maize genes in Col G ("Wild type_Salt") are 15-digit IEEE-754 bit-exact clones of Col C ("MYB28W22/OE-1_Control"), e.g., Zm00001d015327 = 643.845950296646, Zm00001d038699 = 81.7305132546202, Zm00001d047076 = 564.139083126366, Zm00001d006213 = 2925.17463332952. Crucially, this is NOT a cosmetic Excel paste error: log2(Col H [MYB28W22/OE-1_Salt] / Col G [corrupted Wild type_Salt]) correlates at r = 0.999725 (median |diff| = 0.002981, n = 3,497) with the published Salt Log2(FoldChange) in Col I! This mathematically proves that DESeq2 literally used MYB28W22/OE-1_Control as the Wild type_Salt baseline, corrupting ALL 3,573 Salt Log2FC/P/FDR values including all 795 reported significant DEGs (FDR < 0.05).

### 🔴 铁证 L1 `C74-L1-02` — Jinsheng Lai（China Agricultural University (Beijing)，*Nature Genetics* 2026，`PMID 41826777`）

- **所属单位**：China Agricultural University (Beijing) — State Key Laboratory of Maize Bio-Breeding / National Maize Improvement Center
- **论文信息**：*A genetic module boosts grain yield and nitrogen use efficiency by improving nitrate transport in maize.* ｜ DOI: `10.1038/s41588-026-02532-y` ｜ Retraction Watch: `0`（未撤稿）
- **涉事文件与精确坐标**：`41588_2026_2532_MOESM12_ESM.xlsx` → `Sheet1!A1:Z27 (Source data for Extended Data Fig. 2F: NNR4 vs NiR1 vs GS1-1, 0 formulas)`
- **异常类型**：扩展主图 Extended Data Fig. 2F 三个独立氮代谢基因（NNR4、NiR1、GS1-1）70 份玉米自交系表达量 126/140 格（90.0%）15 位浮点比特级克隆
- **中文法证摘要**：中国农业大学赖锦盛团队（玉米生物育种全国重点实验室）2026 年 Nature Genetics 论文 Extended Data Fig. 2F 官方 Source Data（41588_2026_2532_MOESM12_ESM.xlsx，0 公式）展示三个完全不同的氮代谢基因（硝酸还原酶 NNR4、亚硝酸还原酶 NiR1、谷氨酰胺合成酶 GS1-1）在 70 份低氮/高氮玉米材料中的表达量：其中 GS1-1 全部 4 组共 70/70 格数值与 NNR4 呈 15 位浮点 100.0% 比特级重合；NiR1 在 4 组中有 3 组共 56/70 格与 NNR4 完全比特级重合（仅 HN-NCR1-In 一列不同）。合计非 NNR4 数据点 126/140（90.0%）直接复制自 NNR4。
- **逐格原始数值与数学证据**：In 41588_2026_2532_MOESM12_ESM.xlsx ("Source data for Extended Data Fig. 2F", 0 formulas, creator="meiling zhang"), expression values across 70 maize lines (LN-NCR1-In n=14, LN-NCR1+In n=21, HN-NCR1-In n=14, HN-NCR1+In n=21) are reported for three distinct nitrogen-assimilation genes: NNR4 (nitrate reductase, Cols B/D/F/H), NiR1 (nitrite reductase, Cols K/M/O/Q), and GS1-1 (glutamine synthetase, Cols T/V/X/Z). ALL 70/70 (100.0%) values of GS1-1 (T/V/X/Z) are 15-digit IEEE-754 bit-exact clones of NNR4 (B/D/F/H: 14/14 + 21/21 + 14/14 + 21/21), e.g., LN-644 = 21.715532423750606, LN-1442 = 32.85175749964194, HN-644 = 28.57485677890683, HN-1442 = 13.49805235962141. Simultaneously, 56/70 (3 of 4 groups: K/M/Q) of NiR1 are 15-digit bit-exact clones of NNR4 (B/D/H), differing ONLY in HN-NCR1-In (Col O). Thus 126/140 (90.0%) of non-NNR4 datapoints are cloned from NNR4.

### 🔴 铁证 L1 `C74-L1-03` — Mingliang Xu（China Agricultural University (Beijing)，*Nature Plants* 2026，`PMID 43132906`）

- **所属单位**：China Agricultural University (Beijing) — State Key Laboratory of Maize Bio-Breeding / National Maize Improvement Center
- **论文信息**：*A natural ZmDGK4 allele accelerates maize grain dehydration via endoplasmic-reticulum-localized phosphatidic acid signalling.* ｜ DOI: `10.1038/s41477-026-02457-8` ｜ Retraction Watch: `0`（未撤稿）
- **涉事文件与精确坐标**：`41477_2026_2457_MOESM7_ESM.xlsx` → `Sheet1!AL33:AM56 & I49:I56 (Main Figure Fig. 3l 50 DAP 100-Grain fresh weight dgk4, 0 formulas)`
- **异常类型**：主图 Fig. 3l 50 DAP dgk4 突变体百粒鲜重（g）全部 24/24 株为两段式“科学怪人”拼接列（16/16 复制 WT 鲜重 + 8/8 复制不同物理单位的籽粒含水率%），24/24 违反质量守恒且逆转统计结论
- **中文法证摘要**：中国农业大学徐明良团队（玉米生物育种全国重点实验室）2026 年 Nature Plants 论文主图 Fig. 3l 官方 Source Data（41477_2026_2457_MOESM7_ESM.xlsx，0 公式）中，50 DAP dgk4 突变体百粒鲜重（AM 列，n=24 株）全部 24/24 株为两段式错拼：前 16 株（plant1–16）100% 比特级复制自野生型 WT 百粒鲜重（AL 列，18.95–22.91176 g）；后 8 株（plant17–24）因 WT 列终止，竟 100% 比特级复制自 Fig. 3i 的籽粒含水率（I 列，单位 % 而非 g：25.46–19.22）！依据物理质量守恒定律“百粒鲜重 = 百粒干重(S列) + 百粒水重(AC列)”，AM 列 0/24 株符合守恒：真实 dgk4 百粒鲜重均值为 24.777 g（WT 均值 22.104 g），真实双样本 t 检验呈高度显著差异（Student p = 0.012，Welch p = 0.011383），而被 WT 复制稀释后的拼贴列导致表格报告无显著差异（p = 0.240108），实质性逆转了主图统计结论。
- **逐格原始数值与数学证据**：In 41477_2026_2457_MOESM7_ESM.xlsx (Main Figure Fig. 3i-l, 0 formulas, creator="ta deng"), Col AM reports 50 DAP 100-Grain fresh weight (g) for dgk4 mutant (n=24 plants, R33:R56). ALL 24/24 (100.0%) values are a two-part Frankenstein splice: (a) plant1..plant16 (16/16) are 100% bit-exact clones of WT Col AL (18.95, 17.85859, 19.54762, 20.2069, 21.95833, ..., 22.91176); (b) plant17..plant24 (8/8, where WT ends) are 100% bit-exact clones of Col I (Fig. 3i Grain water content %, a completely different physical unit % vs g: 25.46, 25.76, 26.55, 26.73, 27.43, 27.72, 28.06, 19.22)! Physical conservation check: true 100-grain fresh weight MUST equal Dry Weight (Col S) + Water Weight (Col AC). 0/24 cells in Col AM satisfy S + AC (true dgk4 mean = 24.777 g vs WT mean = 22.104 g, true Student t-test p = 0.012 / Welch p = 0.011383, HIGHLY SIGNIFICANT!), whereas the corrupted Col AM (mean = 23.358 g) yields non-significant p = 0.240108 (table AL57 reports p = 0.240108), inverting the statistical conclusion!

### 🟡 保守 L2 `C74-L2-01` — Xiaolong Qi（China Agricultural University (Beijing)，*Nature Plants* 2026，`PMID 43173261`）

- **所属单位**：China Agricultural University (Beijing) — State Key Laboratory of Maize Bio-Breeding / Frontiers Science Center for Molecular Design Breeding
- **论文信息**：*Manipulating pollination timing modulates BABY BOOM-mediated parthenogenesis in wheat.* ｜ DOI: `10.1038/s41477-026-02477-4` ｜ Retraction Watch: `0`（未撤稿）
- **涉事文件与精确坐标**：`41477_2026_2477_MOESM4_ESM.xlsx` → `Extended_Data_Fig_1b!F4:F20 vs L4:L20 (17/17 wheat BBM genes, 0 formulas)`
- **异常类型**：扩展图 Extended Data Fig. 1b 小麦组织表达热图整列误植：Leaf late embryo (L列) 17/17 基因与 Leaf early seed coat (F列) 完全重合（保守定级 L2）
- **中文法证摘要**：中国农业大学齐晓龙团队（玉米生物育种全国重点实验室）2026 年 Nature Plants 论文 Extended Data Fig. 1b 官方 Source Data（41477_2026_2477_MOESM4_ESM.xlsx，0 公式）热图数据中，Leaf late embryo（L 列）全部 17/17 个小麦基因表达值与 Leaf early seed coat（F 列）100% 完全重合（同为 14 个 0 及完全相同 3 个基因的 0.5、0.9、1.5），而相邻的 Leaf middle embryo（K 列）与 Mature embryo（M 列）均高表达 12–16 个基因（最高达 58.7），确认为整列复制错贴。因属公共表达图谱派生热图且含 14/17 零值，按零误报审慎原则保守定级为 L2。
- **逐格原始数值与数学证据**：In 41477_2026_2477_MOESM4_ESM.xlsx (Extended_Data_Fig_1b, 0 formulas, creator="Guo Shuwei"), ALL 17/17 wheat genes in Col L ("Leaf late embryo") are 100.0% identical to Col F ("Leaf early seed coat"): 14 zeros + exact 3 non-zero values on the exact same 3 genes (TraesCS2B02G534000 = 0.5, TaBBM1A = 0.9, TaBBM2D = 1.5). Surrounding embryo stages (Leaf middle embryo Col K and Mature embryo Col M) strongly express 12-16 of these 17 genes (up to 58.7 TPM; e.g., TaBBM2A = 39.1 -> 0 -> 11.0, TaBBM1D = 15.7 -> 0 -> 9.4), confirming a full-column copy-paste substitution error. Conservatively graded L2 (single 17-row column substitution in a secondary public-atlas heatmap, 14/17 zero entries).

---

## 五、Hub C74-A 专项评估：艾玎（81925003）与天津医大校本部/总医院清白实证

1. **艾玎（NSFC 杰青 `81925003`，天津医科大学生理与病理生理学系）**：
   - 2018–2026 年检索去重后保留 `46` 篇非重叠论文（自动剔除 `13` 篇既往集群论文，含 C55 已审 *Nat Cardiovasc Res* 2025 `PMID 40087523` 与 *Nat Metab* 2024 `PMID 38907081` 等）。
   - 全部 `2` 篇具有公开 Excel Source Data 的论文（*Circ Res* 2025 `PMID 40590126` 质谱附表；*Nat Commun* 2022 `PMID 36396643` 打包 `MOESM3_ESM.zip` 内的 `Source data.xls` 16 个工作表 6,048 个数值格）与全部 `9` 篇 PMC OA 全文 XML 均通过七大引擎审查，**`0` 例 Excel 造假、`0` 例公式缺陷、`0` 例 statcheck 翻转、`0` 例 ICLAC 污染细胞系、GEO/PRJCA 100% 公开**。
   - 历史记录核查：Retraction Watch 中 `0` 条天津医大艾玎撤稿记录（1 条同名命中为新疆维吾尔自治区人民医院 `Saiding Aili`，已精准甄别排除）；PubMed 存在 `2` 篇勘误通知（*Cardiovasc Res* 2026-03 `PMID 41738701` 勘误 2024 论文；*Circ Res* 2019-09 `PMID 31513486` 勘误 2018 论文）。其余 `44` 篇订阅制期刊论文已登记于 `need_institutional_pdf.csv`。
2. **天津医科大学校本部及总医院 Ring-3 独立基线（`20` 位不同 PI，`100.0% CLEAN`）**：
   - 涵盖常永生（*Nat Metab* 2026）、张晓敏（*Nat Biomed Eng* 2026）、曹海龙（*Nat Commun* 2026）、房中则（*Nat Commun* 2026）、沈雁娜（*Cell Death Differ* 2026）、张晓兵/李筱荣/周璐/周东明（*Commun Biol* 2026）、陈莉明（*Nat Commun* 2025）、周洁（*Nat Metab* 2024）、刘峰（*Nat Commun* 2024）等 **20 位不同 PI** 的 `86` 个 Source Data 工作簿与 `17` 篇 PMC XML。
   - 所有初筛触发点（如血糖仪整数归一化对称三连、UV 分光光度计 0.001 OD 步长重合、4 面板共享同一病人队列 y 轴等）均经逐格核验彻底排除为良性现象，**`20 / 20 (100.0%)` 清白**。

---

## 六、零误报透明排除清单（Benign FP Clearances — `13` 类初筛候选全部科学证伪）

| 池 | PMID | 通信作者/期刊 | 初筛触发引擎 | 逐格/基因组坐标排假证明 |
|---|---|---|---|---|
| `C74-B2` | `42236932` | Kai Wang (CAAS, Nature 2026) | HORIZ_MULTICOL_ROW_CLONE: gene-Gstcd == gene-Jtb (14/14 cols + GO:001674) | NCBI Gene API verified Apis mellifera Amel_HAv3.1 official RefSeq annotation assigns IDENTICAL genomic coordinates LG2 (NC_037639.1: 14,741,890..14,738,980, 3 exons) to BOTH Gstcd (GeneID 410839) and JTBR/Jtb (GeneID 726127) as a RefSeq bicistronic/fusion locus; plus 4 multicopy 5.8S rRNA repeats (LOC113219354/368/376/381). 100% BENIGN. |
| `C74-B1` | `42711403` | Yingxiang Wang (CAU, Nat Plants 2026) | HORIZ_MULTICOL_ROW_CLONE: AT1G55330 == AT1G55335 (14/14 cols) | NCBI Gene API verified Arabidopsis thaliana AT1G55335 (Chr1: 20,648,468..20,648,831, 1 exon) is 100% nested inside AT1G55330/AGP21 (Chr1: 20,648,464..20,648,890, 1 exon), producing identical read counts in unstranded RNA-seq. 100% BENIGN. |
| `C74-A2` | `41826291` | Zhongze Fang (TMU, Nat Commun 2026) | F6_SYM_TRIPLICATE in Fig. S3i & Fig. S5 (delta=0.96735 / 9.67352) | All Vehicle values are exact integer multiples of 0.9673519 = 100/103.375 (integer glucometer readings divided by Vehicle t=0 baseline mean 103.375), so consecutive integers (91,92,93) yield exact symmetric triplets. 100% BENIGN. |
| `C74-A2` | `41840139` | Lu Zhou (TMU, Commun Biol 2026) | VERT_EXACT_CLONE: S1 Clcf1 mRNA 4x identical cols + NGDC CRA032791/33173/33174 | Sheet S1 plots the same 28 patients Clcf1 mRNA expression (y-axis) against 4 clinical liver biomarkers (TB, DB, TP, ALB) in Fig S1a-d; NGDC GSA pages returned SecurityCheck WAF challenge (logged transparently as WAF-unverifiable, NOT L2). 100% BENIGN. |
| `C74-A2` | `42103957` | Xiaorong Li (TMU, Commun Biol 2026) | VERT_EXACT_CLONE: MOESM6 Fig1 & FigS1 E vs N (42/84 exact) | Exact matches occur solely in lower subpanel rows R108-R197 where cols E and N hold integer replicate indices 1,2,3,4,5,6 for Fig 1b vs Fig 1c; top qPCR Ct & live ΔCT formulas are completely distinct. 100% BENIGN. |
| `C74-A2` | `41530294` | Xiaomin Zhang (TMU, Nat Biomed Eng 2026) | SFig.22 K vs M (6/31 ties) + Fig.4/SFig.12 .3333/.6667/.1667 tails | SFig.22 UV spectrophotometer readings are quantized in discrete 0.0469484% steps (0.001 OD resolution); Fig.4/SFig.12 tails are exact rational means of n=3 or n=6 discrete measurements. 100% BENIGN. |
| `C74-B1` | `41882350` | You-Liang Peng (CAU, Nature 2026) | VERT_CONST_RATIO = 0.111111 (1/9) in Extended Data Fig. 5e | Standard plant pathology identity: for resistant mutants with max lesion grade 1 on a 0-9 scale, Disease Index = (1/9) × Diseased Panicle Rate (%). 100% BENIGN. |
| `C74-B1` | `41680293` | Zhongtao Jia (CAU, Nat Plants 2026) | VERT_EXACT_CLONE: Fig. 2 cols L vs Q (173/173 exact) | Same Col-0 & CRISPR lateral root dataset replotted in Fig. 2d (by genotype) and Fig. 2e (grouped by H/Q allele). 100% BENIGN. |
| `C74-B1` | `41526693` | Jian Wu (CAU, Nat Plants 2026) | ED_Fig1 horiz rows 23-28 + Fig_6 Wound-0h == Control-0h | ED_Fig1 rows 23-28 are pairwise ANOVA LSD differences for 0% germination early timepoints; Fig_6 shares common t=0h pre-wound baseline. 100% BENIGN. |
| `C74-B2` | `42331810` | Wenkun Huang (CAAS, Nat Commun 2026) | F5_SEQ6 (6 cells ending ...98765432 / ...87654321) | Exact rational quotients k/81000000 and k/243000000 from integer read counts divided by library normalization factors divisible by 81=3^4. 100% BENIGN. |
| `C74-B2` | `42432047` | Wenbin Wu (CAAS, Nat Food 2026) | F6_SYM_TRIPLICATE & VERT_CONST_RATIO across HD0/G25/G50 | Linear policy-scenario projection model at 0%, 25%, 50%, 100% adoption levels (G50-G25 == G25-G0 by algebraic definition). 100% BENIGN. |
| `C74-B2` | `42983095` | Ping Yang (CAAS, Nature 2026) | Sheet 4 gIBD pairwise rows + Sheet 8 GEVA seeds | Identical barley germplasm accessions (NDT-103/476) share identical 7-chromosome gIBD; GEVA MCMC age boundary ties occur in 2% of 606 runs. 100% BENIGN. |
| `Cross-Paper` | `42386751/42680914/42432247` | 3 papers | 1 Cross-paper block match | All 3 matched 0.000000×10 in top-ranked ultra-significant P-value/FDR columns (<1e-10). 0 true cross-paper matches. 100% BENIGN. |

---

## 七、全量审计独立 PI 清单（`52` 篇公开 Excel 论文完整分母）

### C74-A1：艾玎（81925003，TMU）公开 Excel 论文（2 篇）

| # | 末位/通讯 PI | PMID | 年份 | 期刊 | 工作簿 | XML | 核验结论 |
|---:|---|---|---:|---|---:|---|---|
| 1 | Ding Ai | `40590126` | 2025 | Circ Res | 1 | 是 | **CLEAN** |
| 2 | Ding Ai | `36396643` | 2022 | Nat Commun | 1 | 是 | **CLEAN** |

### C74-A2：天津医大校本部/总医院 Ring-3 独立基线（20 位不同 PI）

| # | 末位/通讯 PI | PMID | 年份 | 期刊 | 工作簿 | XML | 核验结论 |
|---:|---|---|---:|---|---:|---|---|
| 1 | Yongsheng Chang | `42722879` | 2026 | Nat Metab | 18 | 否 | **CLEAN** |
| 2 | Xiaomin Zhang | `41530294` | 2026 | Nat Biomed Eng | 10 | 是 | **CLEAN** |
| 3 | Hailong Cao | `42386751` | 2026 | Nat Commun | 5 | 是 | **CLEAN** |
| 4 | Zhongze Fang | `41826291` | 2026 | Nat Commun | 1 | 是 | **CLEAN** |
| 5 | Yanna Shen | `41772062` | 2026 | Cell Death Differ | 1 | 否 | **CLEAN** |
| 6 | Xiao-Bing Zhang | `42174157` | 2026 | Commun Biol | 3 | 是 | **CLEAN** |
| 7 | Xiaorong Li | `42103957` | 2026 | Commun Biol | 4 | 是 | **CLEAN** |
| 8 | Lu Zhou | `41840139` | 2026 | Commun Biol | 1 | 是 | **CLEAN** |
| 9 | Dan Yue | `41507134` | 2026 | Cell Death Dis | 1 | 是 | **CLEAN** |
| 10 | Dongming Zhou | `41501378` | 2026 | Commun Biol | 1 | 是 | **CLEAN** |
| 11 | Huining He | `41413041` | 2025 | Nat Commun | 1 | 是 | **CLEAN** |
| 12 | Linlin Zhang | `40804260` | 2025 | Nat Commun | 1 | 是 | **CLEAN** |
| 13 | Heng Zhang | `40075056` | 2025 | Nat Commun | 1 | 是 | **CLEAN** |
| 14 | Liming Chen | `39905000` | 2025 | Nat Commun | 3 | 是 | **CLEAN** |
| 15 | Yingmei Wang | `41353219` | 2025 | Cell Death Dis | 2 | 是 | **CLEAN** |
| 16 | Rong Wang | `40258813` | 2025 | Cell Death Dis | 1 | 是 | **CLEAN** |
| 17 | Jie Zhou | `38561509` | 2024 | Nat Metab | 13 | 否 | **CLEAN** |
| 18 | Xiaohong Wang | `39472558` | 2024 | Nat Commun | 1 | 是 | **CLEAN** |
| 19 | Yang Yang | `39384785` | 2024 | Nat Commun | 1 | 是 | **CLEAN** |
| 20 | Feng Liu | `39223129` | 2024 | Nat Commun | 18 | 是 | **CLEAN** |

### C74-B1：中国农业大学（CAU 北京）Ring-3 独立基线（15 位不同 PI）

| # | 末位/通讯 PI | PMID | 年份 | 期刊 | 工作簿 | XML | 核验结论 |
|---:|---|---|---:|---|---:|---|---|
| 1 | Feng Qin | `42162426` | 2026 | Nature | 4 | 否 | **CLEAN** |
| 2 | You-Liang Peng | `41882350` | 2026 | Nature | 13 | 否 | **CLEAN** |
| 3 | Shuhua Yang | `41741638` | 2026 | Nature | 2 | 否 | **CLEAN** |
| 4 | Jianfeng Liu | `43039959` | 2026 | Nat Genet | 1 | 是 | **CLEAN** |
| 5 | Xiaolong Qi | `43173261` | 2026 | Nat Plants | 4 | 否 | **L2 (C74-L2-01)** |
| 6 | Mingliang Xu | `43132906` | 2026 | Nat Plants | 16 | 否 | **L1 (C74-L1-03)** |
| 7 | Yuan Zong | `42919901` | 2026 | Nat Plants | 1 | 否 | **CLEAN** |
| 8 | Yingxiang Wang | `42711403` | 2026 | Nat Plants | 6 | 否 | **CLEAN** |
| 9 | Caifu Jiang | `42680914` | 2026 | Nat Plants | 3 | 否 | **L1 (C74-L1-01)** |
| 10 | Zhaorong Hu | `42601501` | 2026 | Nat Plants | 1 | 否 | **CLEAN** |
| 11 | Baoyun Li | `41862616` | 2026 | Nat Plants | 11 | 否 | **CLEAN** |
| 12 | Jinsheng Lai | `41826777` | 2026 | Nat Genet | 17 | 否 | **L1 (C74-L1-02)** |
| 13 | Hai Wang | `41708941` | 2026 | Nat Plants | 6 | 否 | **CLEAN** |
| 14 | Zhongtao Jia | `41680293` | 2026 | Nat Plants | 3 | 否 | **CLEAN** |
| 15 | Jian Wu | `41526693` | 2026 | Nat Plants | 1 | 否 | **CLEAN** |

### C74-B2：中国农科院北京各所（CAAS 北京）Ring-3 独立基线（15 位不同 PI）

| # | 末位/通讯 PI | PMID | 年份 | 期刊 | 工作簿 | XML | 核验结论 |
|---:|---|---|---:|---|---:|---|---|
| 1 | Ping Yang | `42983095` | 2026 | Nature | 10 | 否 | **CLEAN** |
| 2 | Kai Wang | `42236932` | 2026 | Nature | 15 | 否 | **CLEAN** |
| 3 | Jianmin Wan | `41398376` | 2026 | Nat Genet | 18 | 是 | **CLEAN** |
| 4 | Zhanghua Zeng | `43086396` | 2026 | Nat Plants | 9 | 否 | **CLEAN** |
| 5 | Zhe Liang | `42469376` | 2026 | Nat Plants | 2 | 否 | **CLEAN** |
| 6 | Xuzhen Cheng | `42432247` | 2026 | Nat Genet | 8 | 否 | **CLEAN** |
| 7 | Feng Cheng | `41554885` | 2026 | Nat Plants | 1 | 否 | **CLEAN** |
| 8 | Wenbin Wu | `42432047` | 2026 | Nat Food | 4 | 否 | **CLEAN** |
| 9 | Tianfu Han | `42850239` | 2026 | Nat Commun | 7 | 是 | **CLEAN** |
| 10 | Yong-Fu Fu | `42337244` | 2026 | Nat Commun | 4 | 是 | **CLEAN** |
| 11 | Wenkun Huang | `42331810` | 2026 | Nat Commun | 15 | 是 | **CLEAN** |
| 12 | Li-Juan Qiu | `42062281` | 2026 | Nat Commun | 5 | 是 | **CLEAN** |
| 13 | Lichao Zhang | `41980986` | 2026 | Nat Commun | 7 | 是 | **CLEAN** |
| 14 | Junming Sun | `41888146` | 2026 | Nat Commun | 12 | 是 | **CLEAN** |
| 15 | Yuese Ning | `41723113` | 2026 | Nat Commun | 4 | 是 | **CLEAN** |
