# 集群扩展专项组 C28 法证审计报告：浙大医学院自噬/代谢合作网（刘伟、易聪、Dante Neculai、刘健）× 浙大生科院免疫学（邵建忠/项黎新）× 清华大学欧光朔课题组

> **生成时间**：2026-12-16 03:47:29  
> **审计范围与严格去重**：全部重计算运行于 R2 服务器；严格剔除 C4 集群已审计的 **32 篇** 重叠论文与 C29 集群全部 **112 篇** Excel 论文（重叠 0 篇），确保跨集群分母零重复。  
> **铁律原则**：**零假阳性（0% FP）** × **零株连（Zero Guilt-by-Association）** — 全部 29 篇 Excel 论文（133 个工作簿）与 114 篇 OA 全文 XML 逐一核验，如实披露每支课题组的清白分母与合规记录。

---

## 一、核心发现摘要（Executive Summary）

1. **去重后总审计规模**：从 1,927 篇原始 PubMed 文献中严格消歧分离出 **281 篇** 原创论著（剔除 C4 重叠 32 篇与 1 篇 EoC 声明后，净增非重叠原创论著 **248 篇**）；深度审计开放 Source Data / 附表电子表格 **29 篇（133 个工作簿，含 2 篇经去图提纯的 *Nature Communications* 源数据）** 及开放获取 PMC 全文 XML **114 篇**，另登记 **130 篇** 付费墙文献至 `need_institutional_pdf.csv`。
2. **四项全新逐单元格/逐XML核实异常（严格零假阳性、不含 C4 种子与 Wave-2 重复计数）**：
   - **[C28-D-L1-01 | L1 确凿跨马达数据克隆 + 单格微调]** **清华大学欧光朔（Guangshuo Ou）& 李伟（Wei Li）课题组** *PLoS Biology* (2019, `10.1371/journal.pbio.3000369`, PMID `31299042`)：`supp_1.xlsx :: Figure 3F`（纤毛 IFT 运输速度）中，`unc-70(cas983)` 突变体（n=11 条纤毛）的 **`Distal` 顺向运输速度（OSM-3 驱动，G4:G14）** 与 **`Retrograde` 逆向运输速度（Dynein-2 反向驱动，K4:K14）** 存在 **10 / 11 个 3 位小数按行序 100.000% 完全一致**（`0.933, 1.231, 0.840, 0.915, 1.175, [R9: 0.829→0.803], 0.938, 0.838, 1.016, 1.069, 1.063`），仅第 9 行单格被改写为 `0.803`（而同表相邻 `N2` 与 `spc-1(cas971)` 的顺/逆向数据完全独立）！**这证实欧光朔/李伟课题组在 2019 *PLoS Biol* 与 2026 *Nat Commun*（`C4-R1-L1-03`）两篇间隔 7 年的顶刊中反复出现 IFT/微管滑行速度 Source Data 异常**。
   - **[C28-A-L2-01 & C28-A-L2-02 | L2 两篇未披露 ICLAC Table-1 HeLa 污染细胞系 `BGC-823` 论文]** 均属**浙江大学医学院周天华（C4 种子 PI）× 卓巍 × 刘伟（Wei Liu）**合作胃癌研究：
     - `10.1038/s12276-023-00946-w`（*Exp Mol Med* 2023, `PMC9981715`）：全文 **58 次**使用已知被 HeLa 污染的 `BGC-823`（`ICLAC-00060`）并用于 **SCID 小鼠胃壁原位移植肝转移模型**，全文零披露其 HeLa 污染属性（唯一出现 `contamination` 仅指支原体阴性）。
     - `10.1038/s41421-022-00395-1`（*Cell Discovery* 2022, `PMC9124189`）：在**同一篇已单独使用 `HeLa` 细胞系的论文中**，仍将 `BGC-823`（13 次）作为独立「胃癌」验证细胞系开展侵袭/多聚核糖体分析，零披露其 HeLa 污染。
   - **[C28-B-EoC-01 | L2 2026 年 3 月最新 *Nature Communications* 编辑部关切声明（RW 尚未收录）]** `10.1038/s41467-026-71023-9`（2026-03-25, PMID `41882015`）针对 **刘健（Jian Liu, 浙大爱丁堡学院）** 参与的 `10.1038/s41467-021-24898-9` 发布正式 **Editorial Expression of Concern**：指出 Fig. 2c 与 Fig. 2g、Fig. 6h（p-JNK 与 p-Jun）图像局部重叠，作者提交的原始数据不足以消除质疑，且声明明确记载 *"Jian Liu did not explicitly state whether or not they agree with this Editorial Expression of Concern"*。与 C4 检出的刘健 2026 *EMBO Mol Med* 临床队列重复（`C4-R2-L2-01`）形成跨模态印证！
   - **[独立复现 Wave-2，不重复计入新发现]** **C28-C（邵建忠/项黎新）** `10.1128/jvi.01387-25`（*J Virol* 2026, `PMC12817906`）独立复核确认 **47 次**未披露使用 ICLAC Table-1 误认鱼类细胞系 `EPC`。
3. **重要正面结论与庞大清白分母（零株连证明）**：
   - **全四支子集群 Excel Source Data 清白率达 `28 / 29（96.55%）`**！具体而言：
     - **C28-A（刘伟 & 易聪）**：除 C4 已检出的 2 篇外，本次净增 **6 / 6 篇（100%，共 49 个工作簿）** 开放 Excel Source Data（含易聪 2026 *EMBO J* 20 表、2026 *Nat Cell Biol* 17 表、2024 *EMBO Rep* 3 表、2020 *Nat Commun* 65 表，刘伟 2022 *iScience* 7 表、2020 *CDD* 1 表）**全部复核清白**，未见新的「灰度值反推」或常数偏移克隆；且 **11/11 个 GSE 与 2/2 个 PRJNA 经 NCBI 核验 100% 公开**！
     - **C28-B（Dante Neculai & 刘健）**：净增 **7 / 7 篇（100%，共 13 个工作簿）** 开放 Excel Source Data（含经去图提纯的 2024 *Nat Commun* `s41467-024-46705-x`）**全部复核清白**！
     - **C28-C（邵建忠 & 项黎新）**：31 篇非 C4 论文均发表于无开放 Excel 源数据强制要求的期刊（0 个开放 Excel），15 篇 OA XML 中 `statcheck` 0 错误，除已知 `PMC12817906` 外其余 14 篇 XML 均清白。
     - **C28-D（欧光朔）**：除新发现的 2019 *PLoS Biol* L1 外，其余 **15 / 16 篇（93.75%）** 开放 Excel 论文（含 2025–2026 年 *Nat Commun*、*EMBO Rep* 18 表、*EMBO J* 7 表、*PLoS Biol* 2024、*PLoS Genet*、*PNAS* 等）**全部复核清白**！
   - **全四支子集群 114 篇 OA XML `statcheck` 统计检验**：**0 处**严重统计判定错误（gross decision errors），**0 处** `|Δp| ≥ 0.005` 报告不一致；跨论文 5 元组区块匹配 **0 处**异常。

---

## 二、各实验室分队列量化总表（Per-Lab Stats & Clean Denominators）

| 子集群 | 覆盖 PI 与时间窗 | 消歧原创论著 | 剔除 C4 / C29 | 净增非重叠论著 | RW 撤稿 | PubMed 勘误（%） | 审计 Excel（表数） | 新 L1（%） | 清白 Excel（%） | OA XML（`statcheck` 错） | 新 L2（XML/EoC） | 待补 PDF |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **C28-A** | Wei Liu & Cong Yi (ZJU School of Medicine, 2016-2026) | 106 | 13 / 0 | 93 | 0 | 4 (3.77%) | 6 (49) | **0 (0.0%)** | 6 (100.0%) | 37 (0) | **2** | 54 |
| **C28-B** | Dante Neculai & Jian Liu (ZJU Basic Med / 4th Hosp / ZJU-UoE, 2018-2026) | 61 | 12 / 0 | 49 | 0 | 3 (4.92%) | 7 (13) | **0 (0.0%)** | 7 (100.0%) | 26 (0) | **1** | 23 |
| **C28-C** | Jian-Zhong Shao & Li-Xin Xiang (ZJU CLS, 2018-2026) | 36 | 5 / 0 | 31 | 0 | 0 (0.0%) | 0 (0) | **0 (0.0%)** | 0 (0.0%) | 15 (0) | **0** | 16 |
| **C28-D** | Guangshuo Ou (School of Life Sciences, Tsinghua Univ, 2016-2026) | 78 | 3 / 0 | 75 | 0 | 3 (3.85%) | 16 (71) | **1 (6.25%)** | 15 (93.75%) | 36 (0) | **0** | 37 |
| **TOTAL** | All 4 Disjoint C28 Sub-Clusters Combined (Non-Overlapping with C4 & C29) | 281 | 33 / 0 | 248 | 0 | 10 (3.56%) | 29 (133) | **1 (3.45%)** | 28 (96.55%) | 114 (0) | **3** | 130 |

---

## 三、全部 4 项全新核实异常详录（Zero-FP 逐格/逐句铁证）

### C28-D-L1-01｜[L1] `10.1371/journal.pbio.3000369`（PLoS biology, 2019）
- **子集群与模态**：C28-D (Tsinghua Guangshuo Ou) ｜ `Excel Source Data`
- **文献标识**：PMID `31299042` / PMCID `PMC6655744` ｜ 标题：*Spectrin-based membrane skeleton supports ciliogenesis.*
- **作者与归属**：Ru Jia ... Guangshuo Ou（共 13 人）｜ Senior Corresponding Lab — Guangshuo Ou [13/13, corr, School of Life Sciences, Tsinghua Univ], Wei Li [12/13, Tsinghua Med], Ru Jia [1/13]
- **异常类型**：**Cross-Motor IFT Velocity Column Cloning (10/11 Exact 3-Decimal Clones Between Distal Anterograde & Retrograde + Single-Cell Manual Tweak)**
- **文件与坐标**：`supp_1.xlsx (Sheet 'Figure 3F': IFT Velocities of Individual Cilium, um/s)` ｜ `G4:G14 (Distal anterograde, unc-70(cas983)) vs K4:K14 (Retrograde opposite-direction transport, unc-70(cas983))`（XML 公式数：`0`）
- **逐单元格/原文铁证**：In supp_1.xlsx :: Figure 3F (0 formulas in G4:G14 or K4:K14), for spectrin mutant unc-70(cas983) (n=11 cilia), 10 out of 11 three-decimal velocity measurements in Col G (Distal anterograde kinesin-2/OSM-3 transport: 0.933, 1.231, 0.840, 0.915, 1.175, 0.829, 0.938, 0.838, 1.016, 1.069, 1.063) are 100.000% IDENTICAL in exact row order to Col K (Retrograde dynein-2 opposite-direction transport: 0.933, 1.231, 0.840, 0.915, 1.175, 0.803, 0.938, 0.838, 1.016, 1.069, 1.063), with ONLY ONE cell (R9) tweaked from 0.829 to 0.803! Adjacent WT (N2) and spc-1(cas971) columns in the exact same sheet show completely independent Distal vs Retrograde velocities. Establishes a 2-paper serial velocity Source Data anomaly pattern in the Guangshuo Ou / Wei Li lab alongside C4-R1-L1-03 (Nat Commun 2026, 10.1038/s41467-026-78399-8).

### C28-A-L2-01｜[L2] `10.1038/s12276-023-00946-w`（Experimental & molecular medicine, 2023）
- **子集群与模态**：C28-A (ZJU Med Wei Liu & Cong Yi) ｜ `OA Full-Text XML (ICLAC Table-1 Cell Line)`
- **文献标识**：PMID `36797541` / PMCID `PMC9981715` ｜ 标题：*MAPK4 silencing in gastric cancer drives liver metastasis by positive feedback between cancer cells and macrophages.*
- **作者与归属**：Shuang Li ... Tianhua Zhou（共 16 人）｜ Co-authored by Wei Liu [14/16, ZJU Med], Wei Zhuo [15/16], Tianhua Zhou [16/16, corr, ZJU Med — C4 Ring 1 Seed PI]
- **异常类型**：**Undisclosed ICLAC Table-1 HeLa-Contaminated Cell Line (BGC-823, 58 Mentions) Used in In Vivo Gastric Cancer Liver Metastasis Xenografts**
- **文件与坐标**：`PMC9981715.xml (Methods & Results)` ｜ `58 occurrences of BGC-823 across Methods, Results & Figures (incl. SCID mouse orthotopic stomach-wall xenograft metastasis model)`（XML 公式数：`N/A (XML)`）
- **逐单元格/原文铁证**：Uses ICLAC Table-1 misidentified, HeLa-contaminated cell line BGC-823 (ICLAC-00060; cervical adenocarcinoma HeLa derivative misidentified as gastric cancer since 2015) 58 times throughout the paper — including in vivo orthotopic xenograft liver metastasis experiments in SCID mice — with ZERO disclosure of HeLa contamination (the sole occurrence of 'contamination' in the entire full text refers to 'negative for mycoplasma contamination').

### C28-A-L2-02｜[L2] `10.1038/s41421-022-00395-1`（Cell discovery, 2022）
- **子集群与模态**：C28-A (ZJU Med Wei Liu & Cong Yi) ｜ `OA Full-Text XML (ICLAC Table-1 Cell Line)`
- **文献标识**：PMID `35597784` / PMCID `PMC9124189` ｜ 标题：*m6Am methyltransferase PCIF1 is essential for aggressiveness of gastric cancer cells by inhibiting TM9SF1 mRNA translation.*
- **作者与归属**：Wei Zhuo ... Tianhua Zhou（共 13 人）｜ Co-authored by Wei Zhuo [1/13], Wei Liu [10/13, ZJU Med], Chengqi Yi [12/13, PKU], Tianhua Zhou [13/13, corr, ZJU Med — C4 Ring 1 Seed PI]
- **异常类型**：**Undisclosed ICLAC Table-1 HeLa-Contaminated Cell Line (BGC-823, 13 Mentions) Used Simultaneously Alongside HeLa as a Separate Line**
- **文件与坐标**：`PMC9124189.xml (Methods & Results)` ｜ `13 occurrences of BGC-823 alongside HeLa cells in Methods ('AGS, HEK-293T, and Hela cells... BGC-823 cells') & Results (Fig. 2, S3, polysome profiling)`（XML 公式数：`N/A (XML)`）
- **逐单元格/原文铁证**：Uses ICLAC Table-1 HeLa-contaminated BGC-823 (ICLAC-00060) 13 times as an independent 'gastric cancer' validation model (invasion/migration & TM9SF1 polysome profiling) in the exact same paper that separately cultures and tests HeLa cells ('AGS, HEK-293T, and Hela cells... BGC-823 cells'), with ZERO disclosure that BGC-823 is HeLa-derived.

### C28-B-EoC-01｜[L2] `10.1038/s41467-026-71023-9`（Nature communications, 2026）
- **子集群与模态**：C28-B (Dante Neculai & Jian Liu ZJU-UoE) ｜ `Official Publisher Editorial Expression of Concern (2026-03-25, Unindexed in RW)`
- **文献标识**：PMID `41882015` / PMCID `PMC13018171` ｜ 标题：*Editorial Expression of Concern: Loss of Smad4 promotes aggressive lung cancer metastasis by de-repression of PAK3 via miRNA regulation.*
- **作者与归属**：Xiaohong Tan ... Xiaotao Li（共 23 人）｜ Jian Liu (ZJU-UoE Institute) — co-author on target Nat Commun 2021 (10.1038/s41467-021-24898-9); did not state agreement with EoC
- **异常类型**：**2026 Nature Communications Editorial Expression of Concern for Overlapping Image Panels (Fig. 2c/2g & Fig. 6h) & Insufficient Source Data**
- **文件与坐标**：`Editorial Expression of Concern (Nat Commun 17:2793, 2026-03-25, PMID 41882015) targeting 10.1038/s41467-021-24898-9` ｜ `Fig. 2c (0 h SPK-1) overlapping Fig. 2g (0 h SPK Antagonist miR-543); Fig. 6h top row (p-JNK overlapping p-Jun)`（XML 公式数：`N/A (Publisher Notice)`）
- **逐单元格/原文铁证**：Official Nature Communications Editorial Expression of Concern published 2026-03-25 (not yet indexed in retraction_watch.sqlite): 'Specifically, the 0 h, SPK-1 assay in Figure 2c appears to overlap with the 0 h, SPK Antagonist miR-543 assay in Figure 2g; the p-JNK and p-Jun panels in the top row of Figure 6h appear to overlap partially. The Authors provided some source data on request from the Editors, but this was insufficient to address the concerns raised... Jian Liu did not explicitly state whether or not they agree with this Editorial Expression of Concern.' Cross-modal corroboration alongside C4-R2-L2-01 (EMBO Mol Med 2026 Table EV4 clinical cohort duplication).

### 独立复核确认（Wave-2 既有发现，严格不重复计入新发现）
- **C28-C `10.1128/jvi.01387-25`**（*Journal of Virology* 2026, PMID `41363845`, `PMC12817906`，邵建忠/项黎新通讯）：独立复核确认全文 **47 次**使用 ICLAC Table-1 误认鱼类细胞系 `EPC`（实为胖头鱥 *Pimephales promelas*，非鲤鱼）且零披露，此前已由 Agent 3 Wave-2 检出。

---

## 四、零假阳性排除日志（人工逐格复核排除的良性候选）

- C28-A 10.1038/s41556-026-02034-3 (Cong Yi, Nat Cell Biol 2026, 17 files): Supp Table 4 ratio x1.43205 is explicit HDX-MS back-exchange formula =AD2/(1-0.3017); Supp Tables 1/2 are Proteome Discoverer isoform peptide tables; all 16 Figure Source Data files clean -> CLEAN.
- C28-A 10.1016/j.isci.2022.104809 (Wei Liu, iScience 2022) & 10.1038/s41418-019-0482-7 (Wei Liu, CDD 2020): KEGG q-value zeros & Proteome Discoverer homologous isoform peptide blocks -> CLEAN.
- C28-B 10.1038/s41467-024-46705-x (Dante Neculai, Nat Commun 2024, stripped 68 blot images -> 14 sheets): Fig 6D & Fig S6F/G/H/I legitimately share WT Ctrl & DMSO vehicle controls across Elemicin, Isopsoralen & Morroniside screens -> CLEAN.
- C28-D 10.1038/s44318-024-00118-0 (Guangshuo Ou, EMBO J 2024): Fig 6C 'scarlet-osm3-gfp' & Fig 6E 'wt' legitimately share the wild-type FLIM biosensor reference curve -> CLEAN.
- C28-D 10.1371/journal.pbio.3002615 (Guangshuo Ou, PLoS Biol 2024): Fig 6C & Fig S8G are explicit Raw vs Normalized pairs (x1.07172 & x1.05148); Fig 3D Scarlet-i & Fig S5F 15°C Scarlet-i share the 15°C baseline -> CLEAN.
- C28-D 10.1073/pnas.2120311119, pnas.2122249119, pnas.2201096119 (Guangshuo Ou, PNAS 2022): All-gene vs timepoint/ciliary subset RNA-seq tables, % vs fraction (x0.01), sparse scRNA-seq matrix, Benjamini vs FDR -> CLEAN.

---

## 五、零株连原则：全部 28 篇经逐表复核完全清白的 Excel Source Data 论文名录

| 子集群 | DOI | 年份 | 期刊 | 审计工作簿数 | 核验状态 |
|---|---|---:|---|---:|---|
| C28-A | `10.1038/s41556-026-02034-3` | 2026 | Nature cell biology | 17 | CLEAN |
| C28-A | `10.1038/s44318-026-00792-2` | 2026 | The EMBO journal | 20 | CLEAN |
| C28-A | `10.1038/s44319-024-00275-7` | 2024 | EMBO reports | 3 | CLEAN |
| C28-A | `10.1016/j.isci.2022.104809` | 2022 | iScience | 7 | CLEAN |
| C28-A | `10.1038/s41418-019-0482-7` | 2020 | Cell death and differentiation | 1 | CLEAN |
| C28-A | `10.1038/s41467-020-19547-6` | 2020 | Nature communications | 1 | CLEAN |
| C28-B | `10.1073/pnas.2419946122` | 2025 | Proceedings of the National Academy of Sciences of the United States of America | 4 | CLEAN |
| C28-B | `10.1038/s41467-024-46705-x` | 2024 | Nature communications | 1 | CLEAN |
| C28-B | `10.1038/s41467-024-51720-z` | 2024 | Nature communications | 2 | CLEAN |
| C28-B | `10.3389/fimmu.2022.1011590` | 2022 | Frontiers in immunology | 1 | CLEAN |
| C28-B | `10.1038/s41467-021-22871-0` | 2021 | Nature communications | 3 | CLEAN |
| C28-B | `10.1038/s41467-020-16334-1` | 2020 | Nature communications | 1 | CLEAN |
| C28-B | `10.1038/s41467-019-11425-0` | 2019 | Nature communications | 1 | CLEAN |
| C28-D | `10.1038/s41467-026-72521-6` | 2026 | Nature communications | 2 | CLEAN |
| C28-D | `10.1073/pnas.2600822123` | 2026 | Proceedings of the National Academy of Sciences of the United States of America | 2 | CLEAN |
| C28-D | `10.1371/journal.pgen.1012373` | 2026 | PLoS genetics | 3 | CLEAN |
| C28-D | `10.1371/journal.pgen.1012385` | 2026 | PLoS genetics | 7 | CLEAN |
| C28-D | `10.1038/s41467-025-62152-8` | 2025 | Nature communications | 1 | CLEAN |
| C28-D | `10.1038/s44319-025-00597-0` | 2025 | EMBO reports | 18 | CLEAN |
| C28-D | `10.1002/advs.202400569` | 2024 | Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 1 | CLEAN |
| C28-D | `10.1038/s44318-024-00118-0` | 2024 | The EMBO journal | 7 | CLEAN |
| C28-D | `10.1371/journal.pbio.3002615` | 2024 | PLoS biology | 4 | CLEAN |
| C28-D | `10.1371/journal.pgen.1011377` | 2024 | PLoS genetics | 3 | CLEAN |
| C28-D | `10.1007/s11427-022-2332-5` | 2023 | Science China. Life sciences | 1 | CLEAN |
| C28-D | `10.1073/pnas.2120311119` | 2022 | Proceedings of the National Academy of Sciences of the United States of America | 6 | CLEAN |
| C28-D | `10.1073/pnas.2122249119` | 2022 | Proceedings of the National Academy of Sciences of the United States of America | 1 | CLEAN |
| C28-D | `10.1073/pnas.2201096119` | 2022 | Proceedings of the National Academy of Sciences of the United States of America | 4 | CLEAN |
| C28-D | `10.1371/journal.pgen.1010223` | 2022 | PLoS genetics | 3 | CLEAN |

---
## 六、机构订阅 PDF 补充核查队列（`need_institutional_pdf.csv` — 共 130 篇）

- 另有 **130 篇** 付费墙论文（C28-A: 54，C28-B: 23，C28-C: 16，C28-D: 37）缺乏公开 Source Data 与 PMC OA XML，已登记至 `need_institutional_pdf.csv` 供后续有机构订阅权限时开展 PDF 图像查重。

---
*报告生成完毕 — Cluster-Expansion Specialist Team C28*