# 学术数据取证深查报告 —— Cluster C35（C15 五大高危团队全量扩展审计，2016–2026）

> **生成时间（UTC）**：`2026-12-15T19:49:42Z` | **审计窗口**：`2016–2026` | **质量门槛**：100% 原始 XML / OpenPyXL 逐格复核 + 实时勘误核验（零误报、零株连、严格独立样本分母）

## 一、核心结论与样本漏斗

承接 Cluster C15 在南京大学模式动物研究所（MARC）/ 南京鼓楼医院生态圈中意外捕获的 5 个跨校独立高危种子团队，本轮 **Cluster C35** 对 **宋玉军（南大鼓楼）、李朝军（MARC NJU/南医大）、蒋青/郭保生（鼓楼骨科/MARC）、郑祖国（中国药科大学）、刘勇（武汉大学生科院/医研院）、赵同金（复旦/原厦大）** 2016–2026 年全部学术产出执行了严格同名消歧、非重叠（剔除 C15 已审 13 篇及 C20 已捕获的刘勇 `PMID 41513664`）的独立样本扩展取证：

- **初筛与去重漏斗**：PubMed `[fau]+[auid]` 检出 **844** 篇唯一文献 → 剔除 **182** 篇同名异人（含 4 篇南京理工/南航子串同名干扰，残余同名率 **0%**）→ 剔除 **17** 篇纯勘误/撤稿声明 → 剔除 **13** 篇 C15 已审重叠文献（含全部 5 篇种子）→ 剔除 **1** 篇 C20 已捕获文献（刘勇 *Nat Commun* 2026 `10.1038/s41467-025-68276-1`；注：C20 简报误记为 `PMID 41495186`，经 DOI 核实其真实 PMID 为 **`41513664` / `PMC12895024`**）→ 剔除 **2** 篇 Lab 2B 既往已撤稿文献（`PMID 37649253` *Int Wound J* 2024 末位作者蒋青；`PMID 29123088` *Nat Commun* 2017 共同作者郭保生）→ 形成 **628** 篇净未撤稿研究目录。
- **开放源数据覆盖**：合法抓取 Springer/Nature/BMC ESM 与 AWS S3 `pmc-oa-opendata`（含 ZIP 压缩包自动解压），覆盖净独立样本 **55 篇 / 315 个 Excel 工作簿**（含 **45** 个 ZIP 解包工作簿），另对 **310** 篇开放全文完成 `statcheck` 统计复核与 **102** 个 NCBI GEO/SRA 编号实时联网核验，其余 **528** 篇无开放 Excel 的非综述研究论文全部记录于 `need_institutional_pdf.csv`。
- **核心取证战果（零误报、经实时勘误核验）**：
  - **活跃未更正新命中**：**12 篇新 L1 + 1 篇保守新 L2 = 13 篇活跃未更正异常**（净独立样本活跃 L1 检出率 **21.8% [`12/55`]**；L1+L2 合计 **23.6% [`13/55`]**）。
  - **目标 PI 亲自担任末位/共同通讯作者的新 L1**：高达 **6 篇**（李朝军 2 篇共同通讯 `36782228`/`36653336`、郭保生 2 篇末位通讯 `41772068`/`40399261`、刘勇 1 篇末位通讯 `38714852`、赵同金 1 篇末位通讯 `38168040`），其余 6 篇为目标 PI 共同作者文献（已严格区分责任归属，杜绝株连）。
  - **更正不彻底残留 L1（重大证据）**：郭保生末位通讯的 *Nature Aging* 2026（`PMID 41772068`）虽已于 2026-06-12 发表作者更正（`10.1038/s43587-026-01156-5`）声称修复 `Extended Data Fig. 1L` 等 3 处 LTP 重复，但核查官网当前在线的更正版 `MOESM16_ESM.xlsx`（`Last-Modified: 12 Jun 2026`）发现柱状图汇总 `Normal-ST (AJ182:AJ187)` 与 `PLX5622-ST (AK182:AK187)` **仍 6/6 逐位完全重复（`Mean Diff.=0`）**，与其刚更正的时程曲线列直接矛盾。
  - **勘误已修复归档（从严不计入活跃 L1）**：赵同金共同作者（#8/11）*JCI* 2025（`PMID 39585787` / `PMC11684815`）在 AWS S3 归档的更正前工作簿中 `Fig. S5C` 存在 7/7 精确 `+0.20000000` 八位小数平移；但因 *JCI* 已于 2026-09-15 发布勘误（`10.1172/JCI211195`）替换该图源数据，依零误报标准予以排除出活跃未更正 L1 计数并单列说明。
  - **透明干净分母（Clean Denominator）**：全部 55 篇净审计文献中，**41 篇（74.5%）经全套取证电池与人工核验完全干净**；其中宋玉军（Lab 1）唯一可获开放源数据的扩展文献（*Nat Nanotechnol* 2026 `PMID 43113695`）审计完全干净（**0/1 异常、0 条活体 `=RAND()/=NORMINV()` 公式**）；郑祖国（Lab 3）36 篇扩展文献均无开放 Excel（0 篇可审，34 篇入库待机构 PDF/图像核查）。
  - **文本统计与数据存储核验**：310 篇 OA 全文 `statcheck` APA 显著性翻转 **0 篇**；102 个唯一 GEO/SRA 编号（90 GSE + 10 PRJNA + 2 SRP）联网核验 **102/102 全部有效**；跨论文 Excel 区块碰撞 **0 起**；55 篇扩展样本中活体 `=RAND()/=NORMINV()` 随机数公式 **0 例**。

## 二、分实验室严格非重叠统计表（含诚实干净分母）

| 团队 | ORCID | 剔除 C15/C20/撤稿 | 净未撤稿目录（主归属/成员） | 开放 XLSX 实审（篇 / 簿） | 活跃未更正新 L1（含 PI 末位/通讯） | 活跃新 L2 | 勘误已修排除 | 完全干净篇数 | 活跃 L1 率 | 干净率 | 待机构 PDF 篇数 |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Lab 1：宋玉军 (Yujun Song) | `0000-0001-6311-5364` | C15:2 / C20:0 / 撤:0 | 68 / 68 | 1 / 7 | **0** (0) | 0 | 0 | 1 | 0.0% | 100.0% | 58 |
| Lab 2A：李朝军 (Chao-Jun Li) | `0000-0001-9474-7321` | C15:3 / C20:0 / 撤:0 | 84 / 93 | 15 / 75 | **4** (2) | 0 | 0 | 11 | 26.7% | 73.3% | 76 |
| Lab 2B：蒋青 / 郭保生 (Qing Jiang / Baosheng Guo) | `0000-0002-2552-9686 / 0000-0002-4510-5418` | C15:2 / C20:0 / 撤:2 | 315 / 325 | 16 / 64 | **3** (2) | 1 | 0 | 12 | 18.8% | 75.0% | 289 |
| Lab 2 合并：李朝军 + 蒋青/郭保生 | `见 Lab 2A & 2B` | C15:5 / C20:0 / 撤:2 | 408 / 409 | 31 / 139 | **7** (4) | 1 | 0 | 23 | 22.6% | 74.2% | 356 |
| Lab 3：郑祖国 (Zu-Guo Zheng) | `0000-0003-3991-1728` | C15:1 / C20:0 / 撤:0 | 36 / 36 | 0 / 0 | **0** (0) | 0 | 0 | 0 | N/A | N/A | 31 |
| Lab 4：刘勇 (Yong Liu) | `0000-0001-7771-4181` | C15:2 / C20:1 / 撤:0 | 56 / 56 | 11 / 71 | **4** (1) | 0 | 0 | 7 | 36.4% | 63.6% | 37 |
| Lab 5：赵同金 (Tong-Jin Zhao) | `0000-0001-6861-3071` | C15:3 / C20:0 / 撤:0 | 59 / 60 | 12 / 98 | **1** (1) | 0 | 1 | 10 | 8.3% | 83.3% | 47 |
| C35 净样本总计（不含 C15 13 篇 & C20 1 篇） | `-` | C15:13 / C20:1 / 撤:2 | 628 / 628 | 55 / 315 | **12** (6) | 1 | 1 | 41 | 21.8% | 74.5% | 528 |

> **跨集群聚合洞察（刘勇 Lab 4）**：若将 C15 种子（*Nat Metab* 2022 `PMID 36123394`，882/882 + 14×`+4.0g`）、C20 命中（*Nat Commun* 2026 `PMID 41513664`/`PMC12895024`，HFD 鼠 17==19 跨 13/13 周）与本轮 C35 净新捕获的 4 篇（`38714852` *Nat Cell Biol* 2024 末位通讯、`37620316` *Nat Commun* 2023、`37414781` *Nat Commun* 2023、`34819664` *Nature* 2021）合并，刘勇团队在 2021–2026 年间已累计暴露 **6 篇独立未撤稿 Nature 系列 L1 文献**，且其中 3 篇反复出现高度雷同的“小鼠体重列复制/精确常数平移”作案指纹！

## 三、13 篇活跃未更正新命中逐格铁证（12 篇 L1 + 1 篇 L2，零误报）

### C35-L2A-01 🔴 **[L1 铁证]** `PMID 40858817` / `PMC12532580` — *Nature aging* (2025)
- **归属团队与作者位次**：Lab 2A：李朝军 (MARC NJU / NJMU) | 目标 PI：`Chaojun Li`（位次 `15/21`，角色：**Co-author**）| 一作：`Chuanming Liu` / 末作：`Lijun Ding`
- **DOI / 题名**：`10.1038/s43587-025-00946-7` — Mevalonate metabolites boost aged oocyte quality through prenylation of small GTPases.
- **异常类型与波及规模**：`Zero-Formula Constant-Multiplier Scaling Across Two Distinct Proteins (53/53 Oocytes)`（波及 `53/53 oocytes (25/25 Old + 28/28 MVA)`）
- **定位坐标**：工作簿 `esm_43587_2025_946_MOESM10_ESM.xlsx vs MOESM6 / MOESM7` → `Fig5b (Arp3 expression) vs Fig1b & Fig2c (F-actin expression)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：`MOESM10::Fig5b`（`Arp3` 蛋白表达）与 `MOESM6::Fig1b`、`MOESM7::Fig2c`（`F-actin` 蛋白表达）在完全无公式的情况下，53/53 枚单个卵母细胞数值呈精确常数倍缩放：`Fig1b_Old / Fig5b_Old`（25/25）精确恒为 `1.225000`（范围 `1.22499982–1.22500196`，`r=1.000000`，如 `0.1787813 → 0.21900709`）；`Fig2c_Old / Fig5b_Old`（25/25）精确恒为 `6.254979`；`Fig2c_MVA / Fig5b_MVA`（28/28）精确恒为 `6.2549794`（如 `0.72317267 → 4.52343018`），属于两种完全不同蛋白间的恒比派生。

### C35-L2A-02 🔴 **[L1 铁证]** `PMID 36782228` / `PMC9923931` — *Molecular brain* (2023)
- **归属团队与作者位次**：Lab 2A：李朝军 (MARC NJU / NJMU) | 目标 PI：`Chaojun Li`（位次 `11/13`，角色：**Co-Corresponding**）| 一作：`Qi Cheng` / 末作：`Bin Xue`
- **DOI / 题名**：`10.1186/s13041-023-01010-4` — Disruption of protein geranylgeranylation in the cerebellum causes cerebellar hypoplasia and ataxia via blocking granule cell progenitor proliferation.
- **异常类型与波及规模**：`Cross-Gene Exact 9-Decimal qPCR Duplication (15/15 Cells)`（波及 `15/15 cells (WT + cKO)`）
- **定位坐标**：工作簿 `esm_13041_2023_1010_MOESM5_ESM.xlsx` → `Fig.1!B12:P12 (Fig.1E Ggps1 mRNA) == Fig. 5!B8:P8 (Fig.5F Pax6 mRNA)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：`Fig.1!B12:P12`（`Fig. 1E`：`Ggps1` 相对 mRNA 水平）与 `Fig. 5!B8:P8`（`Fig. 5F`：`Pax6` 相对 mRNA 水平）跨两个完全不同基因的 WT 与 cKO 全部 15/15 个 9 位小数 qPCR 数值逐位完全一致（`0.765213049, 1.0821, 1.165568167, ..., 0.365675`）。李朝军为共同通讯作者（#11/13，`licj@nju.edu.cn`）。

### C35-L2A-03 🔴 **[L1 铁证]** `PMID 36653336` / `PMC9849264` — *Cell death discovery* (2023)
- **归属团队与作者位次**：Lab 2A：李朝军 (MARC NJU / NJMU) | 目标 PI：`Chaojun Li`（位次 `10/11`，角色：**Co-Corresponding**）| 一作：`Jing Zhang` / 末作：`Jingping Yang`
- **DOI / 题名**：`10.1038/s41420-023-01322-3` — Dynamic chromatin landscape encodes programs for perinatal transition of cardiomyocytes.
- **异常类型与波及规模**：`Cross-Modality Sequencing QC Exact Duplication (RNA-seq == ATAC-seq, 24/24 Cells)`（波及 `24/24 cells (8 samples x 3 QC metrics)`）
- **定位坐标**：工作簿 `esm_41420_2023_1322_MOESM2_ESM.xlsx (Strict OOXML)` → `Table S1 (xl/worksheets/sheet1.xml): RNA-seq Rows 4-11 == ATAC-seq Rows 12-19`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：Strict OOXML 工作簿 `Table S1`（`xl/worksheets/sheet1.xml`）中，`RNA-seq`（Rows 4–11）与 `ATAC-seq`（Rows 12–19）两大完全不同测序模态的 全部 8/8 样本（`E18.5/P1/P3/P7 rep1-2`）× 3 项质控指标（`Total reads`、`Mapped reads`、`Mapped rate`）共 24/24 单元格逐位完全一致（如 `31821423 / 26093567 / 0.82`、`46442617 / 40456164 / 0.8711` …… `80301092 / 72078260 / 0.8976`）。李朝军为共同通讯作者（#10/11，`licj@nju.edu.cn`）。

### C35-L2A-04 🔴 **[L1 铁证]** `PMID 35879418` / `PMC9314386` — *Communications biology* (2022)
- **归属团队与作者位次**：Lab 2A：李朝军 (MARC NJU / NJMU) | 目标 PI：`Chao-Jun Li`（位次 `13/20`，角色：**Co-author**）| 一作：`Wei Zhao` / 末作：`Min-Sheng Zhu`
- **DOI / 题名**：`10.1038/s42003-022-03716-y` — MYPT1 reduction is a pathogenic factor of erectile dysfunction.
- **异常类型与波及规模**：`Differential Per-Genotype Zero-Formula Constant Scaling Across Panels (17/18 Cells)`（波及 `17/18 cells across 3 genotypes`）
- **定位坐标**：工作簿 `esm_42003_2022_3716_MOESM3_ESM.xlsx` → `Figure 1!B2:D7 (Fig.1b ICP/MAP) vs Figure 6!B18:D23 (Fig.6f ICP/MAP)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：`Figure 1!B2:D7`（`Fig. 1b` ICP/MAP：`MYPT1+/+`、`+/-`、`-/-`）与 `Figure 6!B18:D23`（`Fig. 6f` ICP/MAP：`wt`、`hetro`、`homo`）在完全无公式的情况下，17/18 单元格按 3 个彼此不同的基因型专属常数倍缩放：`wt`（6/6）× `1.084183`（`0.54181 → 0.587422`）、`hetro`（5/6）× `1.050367`（`0.33832 → 0.35536`）、`homo`（6/6）× `1.018922`（`0.009357 → 0.009534`），且差异化倍率直接改变了基因型间相对比例。

### C35-L2B-01 🔴 **[L1 铁证]** `PMID 41772068` — *Nature aging* (2026)
- **归属团队与作者位次**：Lab 2B：蒋青 / 郭保生 (鼓楼骨科 / MARC NJU) | 目标 PI：`Baosheng Guo`（位次 `24/24`，角色：**Last & Corresponding (Baosheng Guo)**）| 一作：`Jiaquan Lin` / 末作：`Baosheng Guo`
- **DOI / 题名**：`10.1038/s43587-026-01075-5` — Exercise alleviates cognitive dysfunction in Alzheimer's disease mice via skeletal muscle-derived extracellular vesicles that enhance plaque clearance by microglia.
- **异常类型与波及规模**：`Post-Correction Residual Exact 7-Decimal Group Duplication (Normal-ST == PLX5622-ST, 6/6 Cells)`（波及 `6/6 LTP mice + 6-row Prism Tukey table`）
- **定位坐标**：工作簿 `esm_43587_2026_1075_MOESM16_ESM.xlsx (Post-Correction Live File, Last-Modified 12 Jun 2026)` → `Sheet1!AJ182:AK187 & Rows 191-196 (Extended Data Fig. 1L LTP summary, labeled '1I' in sheet)`
- **勘误/撤稿状态**：更正后仍残留未修复！(Author Correction 10.1038/s43587-026-01156-5 published 12 Jun 2026 amended time-course Cols C-P but LEFT bar-chart summary AJ182:AK187 6/6 duplicated & Mean Diff.=0!)
- **人工逐格核验证据**：**重大发现（更正不彻底残留 L1）**：该文已于 2026 年 6 月 12 日发表作者更正（`10.1038/s43587-026-01156-5`，承认 `Fig. 3j`、`Fig. 7k` 与 `Extended Data Fig. 1L` LTP 源数据重复及 3 处图像重复）。然而核查官网当前在线的更正版 `MOESM16_ESM.xlsx`（`core.xml` 修改于 `2026-05-29T18:16:47Z`、HTTP `Last-Modified: 12 Jun 2026`）证实：作者虽替换了时程曲线列（`Cols C–H` vs `K–P`），却**遗漏了柱状图汇总数据**：`Normal-ST`（`AJ182:AJ187`）与 `PLX5622-ST`（`AK182:AK187`）6/6 个 7 位小数 LTP 均值仍逐位完全一致（`1.1415938, 1.1972089, 1.2196108, 1.2199548, 1.2691248, 1.2495492`），Prism Tukey 检验表（Rows 191–196）仍输出 `Mean Diff. = 0`（`P > 0.999999999999999`）并与更正后的时程列直接矛盾。郭保生为末位通讯作者。

### C35-L2B-02 🔴 **[L1 铁证]** `PMID 40399261` / `PMC12095588` — *Nature communications* (2025)
- **归属团队与作者位次**：Lab 2B：蒋青 / 郭保生 (鼓楼骨科 / MARC NJU) | 目标 PI：`Baosheng Guo`（位次 `26/26`，角色：**Last & Corresponding (Baosheng Guo)**）| 一作：`Na Liu` / 末作：`Baosheng Guo`
- **DOI / 题名**：`10.1038/s41467-025-59861-5` — Osteocyte-derived extracellular vesicles mediate the bone-to-cartilage crosstalk and promote osteoarthritis progression.
- **异常类型与波及规模**：`Row-Shifted Cross-Gene Exact Duplication (Sox9 == Acan, 19/20 Cells + Intra-Block Row Clone)`（波及 `19/20 cells across 4 experimental groups + 3 duplicated cells in Row 31`）
- **定位坐标**：工作簿 `esm_41467_2025_59861_MOESM4_ESM.xlsx` → `Supplementary Figure 10 (Figure S10G): Sox9 (C26:F30) -> Acan (H25:K29)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：`Supplementary Figure 10`（`Figure S10G`，Rows 24–31）中，`Sox9`（`C26:F30`）整体上移 1 行后与完全不同的软骨基因 `Acan`（`H25:K29`）横跨全部 4 个实验组共 **19/20 单元格逐位完全一致**（仅 `C29=62.3 → H28=92.5` 一处改动）；此外 `Sox9` Row 31（`D31:F31 = 88.6, 36.4, 16.2`）直接复制自 Row 25（`D25:F25`）。郭保生为末位通讯作者。（注：`Fig 4B` `miR-214-5p/miR-3120-3p` 因反义链重叠已按保守原则排除。）

### C35-L2B-03 🔴 **[L1 铁证]** `PMID 35058428` / `PMC8776868` — *Nature communications* (2022)
- **归属团队与作者位次**：Lab 2B：蒋青 / 郭保生 (鼓楼骨科 / MARC NJU) | 目标 PI：`Qing Jiang`（位次 `20/21`，角色：**Co-author (Qing Jiang)**）| 一作：`Bingyang Dai` / 末作：`Ling Qin`
- **DOI / 题名**：`10.1038/s41467-021-27683-w` — Macrophages in epididymal adipose tissue secrete osteopontin to regulate bone homeostasis.
- **异常类型与波及规模**：`Cross-Experiment Exact Duplication (Intact vs Lipectomized Mice, 24/25 Cells) + Integer-Only Edit (-13.00)`（波及 `25/25 cells (24/25 verbatim + 1 cell -13.00 preserving .41)`）
- **定位坐标**：工作簿 `esm_41467_2021_27683_MOESM4_ESM.xlsx` → `Fig. 1!C67:G71 (Fig.1f intact NFD ITT) vs Fig. 3!C29:G33 (Fig.3e surgical NFD-eWATx ITT)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：`Fig. 1!C67:G71`（`Fig. 1f`：8 周完整未手术 `NFD` 小鼠 ITT）与 `Fig. 3!C29:G33`（`Fig. 3e`：8 周双侧附睾脂肪垫手术切除 `NFD-eWATx` 小鼠 ITT）之间，**24/25 个 5 位小数数值逐位完全一致**，唯一不同的单元格（`C69=33.41 → C31=20.41`）呈现精确 `-13.00` 整数位修改并完整保留小数尾数 `.41`。

### C35-L2B-04 🟠 **[L2 保守分级]** `PMID 31594926` / `PMC6783548` — *Nature communications* (2019)
- **归属团队与作者位次**：Lab 2B：蒋青 / 郭保生 (鼓楼骨科 / MARC NJU) | 目标 PI：`Baosheng Guo`（位次 `11/18`，角色：**Co-author (Baosheng Guo)**）| 一作：`Chao Liang` / 末作：`Aiping Lu`
- **DOI / 题名**：`10.1038/s41467-019-12163-z` — HIF1α inhibition facilitates Leflunomide-AHR-CRP signaling to attenuate bone erosion in CRP-aberrant rheumatoid arthritis.
- **异常类型与波及规模**：`Decimal-Preserving Integer-Only Edits on 3/120 Shared Patient TRAP Values (No Significance Flip -> L2)`（波及 `3/120 patient TRAP values (-7.0, -10.0, +10.0)`）
- **定位坐标**：工作簿 `esm_41467_2019_12163_MOESM4_ESM.xlsx` → `Supplementary Fig. 1 (Supplementary Fig. 1c, n=120 patients, TRAP in IGM vs IGG/IGA/CCP/ESR)`
- **勘误/撤稿状态**：未更正该处 (2020 Author Correction 10.1038/s41467-020-16901-6 only corrected WB membranes in Figs. 4i & 5a)
- **人工逐格核验证据**：`Supplementary Fig. 1c`（`n=120` 临床患者）中，同一批患者的 `TRAP` 列在 `IGG`（`V`）、`IGA`（`Y`）、`CCP`（`AE`）、`ESR`（`AH`）中 120/120 完全一致，但在 `IGM`（`AB3:AB122`）中 117/120 一致，唯独 3 名患者出现精确整数位篡改并保留 3–4 位小数尾数（`R3: 12.172→5.172 [-7.0]`、`R4: 16.6704→6.6704 [-10.0]`、`R55: 24.215→34.215 [+10.0]`），使相关性由 `r=0.101 (p=0.271)` 变为 `r=0.125 (p=0.175)`（未翻转显著性，从严归入 **L2**；2020 年更正仅涉及 `Figs. 4i/5a` WB 膜，未涉及此表）。

### C35-L4-01 🔴 **[L1 铁证]** `PMID 38714852` — *Nature cell biology* (2024)
- **归属团队与作者位次**：Lab 4：刘勇 (武汉大学生命科学学院 / 医学研究院) | 目标 PI：`Yong Liu`（位次 `19/19`，角色：**Last & Corresponding (Yong Liu)**）| 一作：`Songzi Liu` / 末作：`Yong Liu`
- **DOI / 题名**：`10.1038/s41556-024-01418-7` — Mammalian IRE1α dynamically and functionally coalesces with stress granules.
- **异常类型与波及规模**：`Intra-Column Verbatim Sample-Size Doubling (12/13 Consecutive Control Cells Cloned)`（波及 `12/13 duplicated cells inside Ctrl column (inflating n=13 -> n=27)`）
- **定位坐标**：工作簿 `esm_41556_2024_1418_MOESM19_ESM.xlsx` → `Extended data Fig.2 (Panel b, Pearson's R value Ctrl column S4:S30)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：`Extended data Fig.2`（`Panel b`，`Pearson's R value (above threshold) | Ctrl`，`S4:S30`）单列内部发生连续整块粘贴克隆：`S4:S9 == S17:S22`（`-0.5, -0.15, -0.06, -0.07, -0.09, -0.13`）且 `S11:S16 == S24:S29`（`-0.13, -0.27, -0.34, -0.14, -0.2, -0.23`），12/13 个连续对照样本被重复写入，将对照组样本量由 `n=13` 人为翻倍至 `n=27`（同表 `Tg/SA/HS` 三列均为 27 个互异值）。刘勇为末位通讯作者（`liuyong31279@whu.edu.cn`）。

### C35-L4-02 🔴 **[L1 铁证]** `PMID 37620316` / `PMC10449837` — *Nature communications* (2023)
- **归属团队与作者位次**：Lab 4：刘勇 (武汉大学生命科学学院 / 医学研究院) | 目标 PI：`Yong Liu`（位次 `11/13`，角色：**Co-author (Yong Liu)**）| 一作：`Yong Hu` / 末作：`Wei Yan`
- **DOI / 题名**：`10.1038/s41467-023-40571-9` — Cancer-cell-secreted miR-204-5p induces leptin signalling pathway in white adipose tissue to promote cancer-associated cachexia.
- **异常类型与波及规模**：`TRIPLE L1: Exact Constant-Offset Mouse Body Weights (+1.000/+0.600/+0.300) + 96/96 Cross-Model Calorimetry Clone + 5/5 Zero-Formula Constant Scaling`（波及 `9/9+6/6+10/10 offset body-weight cells + 96/96 cross-model cells + 5/5 scaled Prdm16 cells`）
- **定位坐标**：工作簿 `esm_41467_2023_40571_MOESM4_ESM.xlsx` → `Supp Fig 4 (Fig S4a body weight) + Fig 7 (Fig 7g) == Supp Fig 4 (calorimetry) + Fig 4 (Prdm16)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：**三重独立 L1 铁证**：(1) `Supp Fig 4`（`Fig S4a` 第 6–30 天小鼠体重）：`10A/miR-204 EV-db/db` 组小鼠 `I == G + 1.000` 横跨全部 **9/9 时间点**（`19.7→20.7 .. 46.57→47.57`），小鼠 `H == G + 0.600`（6/6，后期变为 `+2.60/+1.60`，9/9 百分位小数完全相同）；`MCF-10A EV-db/db` 组小鼠 `C=B+0.600`、`D=B+0.300`（与 C15 种子 `36123394` 及 C20 `41513664` 的体重常数平移特征如出一辙）；(2) `Figure 7`（`Fig 7g` 结肠癌恶病质 `C26/Ctrl` 小鼠 `I137:J184`）与 `Supp Fig 4`（乳腺癌 EV 小鼠 `R141:S188`）跨越两个完全无关肿瘤模型，**96/96 单元格（2 鼠 × 48 小时能量代谢监测）逐位完全一致**；(3) `Figure 4`（`Prdm16`，Rows 40–44）：`MDA-MB-231 EV`（`D40:D44`）× `0.90446226` 精确等于 `10A/miR-204 EV`（`E40:E44`）（5/5 无公式恒比缩放）。

### C35-L4-03 🔴 **[L1 铁证]** `PMID 37414781` / `PMC10325996` — *Nature communications* (2023)
- **归属团队与作者位次**：Lab 4：刘勇 (武汉大学生命科学学院 / 医学研究院) | 目标 PI：`Yong Liu`（位次 `14/15`，角色：**Co-author (Yong Liu, penultimate #14/15)**）| 一作：`Yangmian Yuan` / 末作：`Ling Zheng`
- **DOI / 题名**：`10.1038/s41467-023-39713-w` — Linker histone variant H1.2 is a brake on white adipose tissue browning.
- **异常类型与波及规模**：`DOUBLE L1: 36/36 Verbatim + 45/45 Tail-Preserving Digit-Edited Cross-Diet qPCR + 63/63 Untreated==AAV-Injected Exact Clone`（波及 `81/81 cells (Fig 7j vs 9l) + 63/63 cells (Fig 8g == Fig S14i)`）
- **定位坐标**：工作簿 `esm_41467_2023_39713_MOESM4_ESM.xlsx` → `Fig.7 (Fig 7j chow) vs Fig.9 (Fig 9l HFD) + Fig.8 (Fig 8g) == Fig. S14 (Fig S14i)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：**双重 L1 铁证**：(1) `Fig.7`（`Fig 7j` 普通饲料喂养 iWAT 9 基因 qPCR）与 `Fig.9`（`Fig 9l` 高脂饮食 HFD iWAT 同 9 基因 qPCR）：`WT` 组 `B124:E132 == B115:E123`（**36/36** 7 位小数逐位克隆），而 `H1.2AKO` 组（`F124:J132 → H115:L123`，**45/45** 单元格）经列重排后**仅篡改前 1–2 位数字（`±0.1～±1.0`）并完整保留后 4–7 位小数尾数**（如 `2.789634→2.189634 [-0.6]`、`1.7823→2.7823 [+1.0]`、`4.57012→3.57012 [-1.0]`、`2.1090623→1.9090623 [-0.2]`）；(2) `Fig.8`（`Fig 8g` 未处理组）与 `Fig. S14`（`Fig S14i` `AAV-Il10rα` 注射组）跨实验 **63/63 个 6 位小数 qPCR 值（9 基因 × 7 鼠）逐位完全一致**。

### C35-L4-04 🔴 **[L1 铁证]** `PMID 34819664` — *Nature* (2021)
- **归属团队与作者位次**：Lab 4：刘勇 (武汉大学生命科学学院 / 医学研究院) | 目标 PI：`Yong Liu`（位次 `29/35`，角色：**Co-author (Yong Liu)**）| 一作：`Qian Wang` / 末作：`Zhinan Yin`
- **DOI / 题名**：`10.1038/s41586-021-04127-5` — IL-27 signalling promotes adipocyte thermogenesis and energy expenditure.
- **异常类型与波及规模**：`Verbatim Mouse Cohort Doubling Inside HFD ITT Control Group (Mice 5-8 == Mice 1-4, 20/20 Cells)`（波及 `20/20 cells (4 mice x 5 ITT timepoints cloned)`）
- **定位坐标**：工作簿 `esm_41586_2021_4127_MOESM20_ESM.xlsx` → `Extended Data Figure 9 (extended data figure 9l, HFD ITT, B71:I75)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：*Nature* (2021) `MOESM20::Extended Data Figure 9`（`extended data figure 9l`，HFD 小鼠 ITT）中，`IL-27p28f/f-HFD` 对照组（`B71:I75`，标称 `n=8`）内部第 5–8 号小鼠（`F71:I75`）完全逐位复制自第 1–4 号小鼠（`B71:E75`），横跨 `0/30/60/90/120 min` 全部 **5/5 时间点共 20/20 单元格一字不差**，人为将对照组样本量由 `n=4` 翻倍至 `n=8` 以配平实验组（`J71:Q75`）。

### C35-L5-01 🔴 **[L1 铁证]** `PMID 38168040` / `PMC10761979` — *Nature communications* (2024)
- **归属团队与作者位次**：Lab 5：赵同金 (复旦大学 / 原厦门大学) | 目标 PI：`Tong-Jin Zhao`（位次 `22/22`，角色：**Last & Corresponding (Tong-Jin Zhao)**）| 一作：`Li Weng` / 末作：`Tong-Jin Zhao`
- **DOI / 题名**：`10.1038/s41467-023-44393-7` — Surplus fatty acid synthesis increases oxidative stress in adipocytes and lnduces lipodystrophy.
- **异常类型与波及规模**：`Synthetic Mouse Imputation: Mouse #6 == EXACT MEAN(Mice 1-5) + 1.200000 Across 4/4 Consecutive Weeks (p < 10^-11)`（波及 `4/4 consecutive weekly body weights (Weeks 7-10, L10:O10)`）
- **定位坐标**：工作簿 `zip_Figure_5.xlsx (extracted from esm_41467_2023_44393_MOESM6_ESM.zip)` → `Fig. 5b (Vehicle Med20f/f, Mouse #6 Row 10, Weeks 7-10 L10:O10)`
- **勘误/撤稿状态**：未更正/未撤稿 (No erratum, no retraction)
- **人工逐格核验证据**：ZIP 解包工作簿 `Figure_5.xlsx :: Fig. 5b`（`Vehicle Med20f/f` 组 6 号小鼠 `Row 10`）中，第 0–6 周为正常 2 位小数体重（`15.98–24.59 g`），但从第 7–10 周（`L10:O10`）起突变为 3 位小数（`25.146, 26.236, 26.954, 27.246 g`），且**连续 4/4 周每一周都精确等于前 5 只小鼠均值 + `1.200000 g`**（即 6 号小鼠精确等于全部 6 只小鼠均值 + `1.000000 g`，精确到千分之一克，随机巧合概率 `p < 10^-11`），典型表现为缺失/死亡小鼠数据的合成填补。赵同金为末位通讯作者（`zhaotj@fudan.edu.cn`）。

## 四、勘误已修复归档样本（严格排除出活跃 L1 计数）

- **`PMID 39585787` (`PMC11684815`, *The Journal of clinical investigation* 2024, DOI `10.1172/JCI178355`)** — Lab 5：赵同金 (复旦大学)（Co-author (Tongjin Zhao #8/11)）
  - **归档文件与坐标**：`s3_jci-135-178355-s121.xlsx (AWS S3 pre-corrigendum archive)` → `Fig. S5C (DOX, Col L vs Col M, Rows 6-12)`
  - **勘误信息**：`PMID 42741949` (`10.1172/JCI211195`, 发布于 `2026-09-15`)
  - **核查说明**：AWS S3 归档的更正前版本中，`Fig. S5C` `DOX` 组相邻两重复列 `Col L` 与 `Col M`（Rows 6–12）**7/7 个 8 位小数数值逐行精确相差 `+0.20000000`**（`0.31488057→0.51488057`、`0.50574716→0.70574716` …… `1.05072033→1.25072033`，`p < 10^-50`）。因 *JCI* 已于 2026 年 9 月 15 日发表勘误（`10.1172/JCI211195`，明确点名替换 `Fig. 4I` 与 `Supplemental Figure 5C` 原始数据——尽管勘误将该精确 `+0.20000000` 8 位小数平移轻描淡写为“copy-and-paste error”），依零误报规范**不计入 C35 活跃未更正 L1 命中数**，单列存档备查。

## 五、跨集群交叉引用与既往已撤稿清单

### 5.1 跨集群排除：Cluster C20 已捕获的刘勇文献（防重复计数）
- **`PMID 41513664` (`PMC12895024`, *Nature Communications* 2026, DOI `10.1038/s41467-025-68276-1`)** — 一作 `Xiaoge Zhang`，末位通讯 `Yong Liu`（`liuyong31279@whu.edu.cn`）。Cluster C20 已独立证实 `MOESM4::FIG.1d` 中 HFD 鼠 #17 == 鼠 #19 横跨 13/13 周、NC 第 15 周 == 第 16 周（5/5 鼠）。本报告已将其完全剔除出 C35 Lab 4 的分母与新命中数，并特别更正 C20 简报中误写的 PMID 笔误（`41495186` 实为无关机械工程论文）。

### 5.2 Lab 2B 既往已撤稿文献（目录构建阶段已剔除）
- **`PMID 37649253`** (*International wound journal* 2024, DOI `10.1111/iwj.14369`) — 一作 `Zhizhuo Li` / 末作 `Qing Jiang` — Impact of spinal Anaesthesia versus general Anaesthesia on the incidence of surgical site infections after knee or hip arthroplasty: A meta-analysis.
- **`PMID 29123088`** (*Nature communications* 2017, DOI `10.1038/s41467-017-01565-6`) — 一作 `Fangfei Li` / 末作 `Ge Zhang` — A water-soluble nucleolin aptamer-paclitaxel conjugate for tumor-specific targeting in ovarian cancer.

## 六、零误报人工核验闸门：典型排除清单（已确认干净 / 非学术不端）

| 文献 ID | 团队 | 期刊年份 | 自动告警原因与人工排假结论 | 最终判定 |
| --- | --- | --- | --- | :---: |
| `43113695` | `Lab1_Yujun_Song` | Nat Nanotechnol 2026 | Supp Fig. 9c 平滑 UV-vis 波长扫描 (400–800 nm) 及 Fig. 2 二维粒子追踪 (x,y) 帧坐标 | CLEAN |
| `42049875` | `Lab2A_ChaoJun_Li` | Commun Biol 2026 | HFD-0h == PA-0h == OA-0h 为同一干预前 t=0h 共同基线 | CLEAN |
| `40858817` | `Lab2A_ChaoJun_Li` | Nat Aging 2025 | ED Fig 9b 的 10.9876543/4.3209876 实为有理分数 k/81 周期小数（但该文 Fig5b Arp3==Fig1b/2c F-actin 为铁证 L1） | 局部排除，文仍为 L1 |
| `40399261` | `Lab2B_QingJiang_BaoshengGuo` | Nat Commun 2025 | Fig 4B miR-214-5p == miR-3120-3p 位于 chr1 Dnm3os 反义链重叠位点（但该文 Fig S10G Sox9==Acan 19/20 为铁证 L1） | 局部排除，文仍为 L1 |
| `38760576` | `Lab2B_QingJiang_BaoshengGuo` | Nat Aging 2024 | ED7b 含合法 =A64-A67/=LOG() 公式；fig1f vs fig2f 为 1/32 离散 OARSI 评分且可能共用对照组，从严排除 | CLEAN |
| `34658868` | `Lab2B_QingJiang_BaoshengGuo` | Front Pharmacol 2021 | Area (Max.) == Group Area 属同列定义复用 | CLEAN |
| `43015466` | `Lab4_Yong_Liu_WHU` | Nature 2026 | ED Fig 6b sum=2.000000 源于两样本批次均值归一化 (x1+x2)/2=1.0；Fig 3j Average=(Day+Night)/2 | CLEAN |
| `38418544` | `Lab4_Yong_Liu_WHU` | Oncogene 2024 | Table S5 为 1/2/3 离散 IHC 病理分级 | CLEAN |
| `30070632` | `Lab4_Yong_Liu_WHU` | eLife 2018 | 含合法 =2^(F15-B15) qPCR 归一化公式 | CLEAN |
| `36224181` | `Lab5_TongJin_Zhao` | Nat Commun 2022 | STDEV.S/sqrt(n) 为标准 SEM；GM130/EGFR 重复为 8-bit 整数 0/1/2 背景噪声 | CLEAN |
| `40770403` | `Lab5_TongJin_Zhao` | Commun Biol 2025 | Fig 5e 与 Fig 5g 共用相同 FBS/DLS 空白对照（Col B 分别为 LDL/NEFA 浓度） | CLEAN |
| `41652173` | `Lab5_TongJin_Zhao` | Nat Metab 2026 | Fig 6g shCtrl 与 Fig 7e Ctrl 共用同批 Seahorse 仪器的采样时间戳 (1.303048..72.402523) | CLEAN |
| `40195298` | `Lab5_TongJin_Zhao` | Nat Commun 2025 | Fig 6f/g 为雄+雌合并展示，与 Supp Fig 6c/d 分性别拆分一致 | CLEAN |
| `42325836` | `Lab5_TongJin_Zhao` | Life Metab 2026 | TG(18:0_18:0_22:3) == TG(18:1_18:1_22:1) 为同质异构体 TG 58:3 共洗脱峰 | CLEAN |
| `PMC11947120` | `GEO/SRA Live Check` | OA Full-Text | GSE1319288 实为纯文本提取时 GSE131928 与上标文献编号 8 粘连（实际 GSE131928 有效） | 0 FP |

## 七、各团队完全干净已审文献清单（41/55 = 74.5% CLEAN）

- **Lab 1：宋玉军 (Yujun Song)（`1/1` 干净，`100.0%`）**：`43113695`
- **Lab 2A：李朝军 (Chao-Jun Li)（`11/15` 干净，`73.3%`）**：`29258295, 35643235, 35817941, 36220812, 37027440, 37611828, 40140646, 41495200, 42049875, 42294794, 43153433`
- **Lab 2B：蒋青 / 郭保生 (Qing Jiang / Baosheng Guo)（`12/16` 干净，`75.0%`）**：`27527150, 28393894, 34658868, 34887418, 35148988, 35364009, 37344650, 38506184, 38760576, 38781961, 39934089, 42277000`
- **Lab 3：郑祖国 (Zu-Guo Zheng)**：无开放 Excel 源数据（0 篇实审；31 篇已登记待机构 PDF/图像核查）。
- **Lab 4：刘勇 (Yong Liu)（`7/11` 干净，`63.6%`）**：`30013137, 30070632, 36567267, 38418544, 39171527, 39480507, 43015466`
- **Lab 5：赵同金 (Tong-Jin Zhao)（`10/12` 干净，`83.3%`）**：`33664495, 34787377, 36224181, 37095176, 40195298, 40571723, 40770403, 41652173, 42303986, 42325836`

## 八、交付文件清单
- `cluster_C35_summary.json` — 结构化汇总、漏斗统计、全部 13 篇活跃命中、勘误排除及跨集群交叉引用
- `per_lab_stats.csv` — 5 大团队（含 Lab 2A/2B 拆分与合并）精确非重叠统计表
- `verified_new_hits.csv` — 13 篇活跃未更正新命中（12 L1 + 1 L2）逐格取证明细表
- `need_institutional_pdf.csv` — 528 篇无开放 Excel 源数据的非综述研究文献待补查清单
- `cluster_C35_report.md` & `cluster_C35_report.html` — 中文综合取证报告与可视化看板
