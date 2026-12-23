# NSFC 国家杰出青年科学基金（2021 & 2024 统计缺口补全队列）引物 BLAST 与 ICLAC 细胞系核查报告

> **核心结论（0.0% 假阳性 / 100% 人工闭环核验 / CrossRef 0 撤稿）**：本队列在严格排除既往 4 个独立队列与 Agent 3 Wave-3 共 **1,708 篇**已扫 PMCID 后，从 NCBI PMC Open Access 合法抽取 **266 篇**完全不重叠、未撤稿的 NSFC 生命科学部（`31625*–32425*`）与医学科学部（`81625*–82425*`）杰青论文（**2021 年 129 篇 + 2024 年 137 篇**），提取 **2,446 条**核酸序列（116 篇含序列论文，含 105 份补充材料文件）。经 `seq_reagent v1.1` 双物种 `blastn`、Ensembl 基因组/PAM 校验、ICLAC v14 扫描及 100% 人工原始 XML/附表闭环核验：
> - **硬 L1 引物/siRNA/sgRNA 错配率持续高位平台**：检出 **13 篇**（**18 个**独立硬 L1 试剂单元；2021 年 **6/53 = 11.32%**，2024 年 **7/63 = 11.11%**，合计 **13/116 = 11.21%**，95% Wilson CI `[6.66%, 18.24%]`），无任何下降趋势！
> - **ICLAC Table-1 误认细胞系维持低位平台**：检出 **8 篇**（**9 例次**；2021 年 **4/129 = 3.10%**，2024 年 **4/137 = 2.92%**，合计 **8/266 = 3.01%**，95% Wilson CI `[1.53%, 5.82%]`），完全印证 2020 年 STR 强制政策断崖后的低位稳态。
> - **跨波次系统性实验组簇 & STR/ATCC 认证悖论**：首次在 2021 年捕获与 2020 年 `PMC7237740`（南京医科大学/中国科大合作 `Yong Xu`，杰青 `81725001`）**逐碱基复现的坏引物**（`PMC8406035` 复用 `human BRG1 → ARL6IP5` 且叠加 `mouse Ccl7 → Ccl9`；同组 `PMC8377418` 叠加 `Cdk1 → Cdk14` 与 `Ccnb1 → Ccnb1ip1`，形成 **3 篇跨年度错引物簇**）；同时在 2024 年 *Cell Reports Medicine*（`PMC10897507`）捕获最新一例 **STR 认证悖论**（宣称通过 STR 鉴定却使用 HeLa 污染的 `SMMC-7721`），以及 2021 年 *Nature Communications*（`PMC9632329`）**ATCC 归属悖论 + HeLa-vs-HeLa 对照反讽**（将 `HL7702` 归属 ATCC 并作为“正常肝细胞对照”对比 HeLa 肿瘤）。

## 一、抽样纯度与年度汇总统计

| 年份 | 合格未撤稿论文 | 含序列论文 | ICLAC Table-1 论文 (例次) | ICLAC 检出率 (95% CI) | 硬 L1 论文 (试剂单元) | 硬 L1 检出率/含序列 (95% CI) | 检出误认细胞系 |
|---|---:|---:|---:|---:|---:|---:|---|
| 2021 | 129 (122研/7综) | 53 | 4 (5) | 3.10% [1.21%, 7.70%] | 6 (8) | 11.32% [5.29%, 22.58%] | GLC-82; L-02(x3); SPC-A1 |
| 2024 | 137 (126研/11综) | 63 | 4 (4) | 2.92% [1.14%, 7.27%] | 7 (10) | 11.11% [5.49%, 21.20%] | L-02(x3); SMMC-7721 |
| **合计 (2021+2024)** | **266** | **116** | **8 (9)** | **3.01% [1.53%, 5.82%]** | **13 (18)** | **11.21% [6.67%, 18.23%]** | GLC-82; L-02(x6); SMMC-7721; SPC-A1 |

### 学部拆分（医学科学部 `8*` vs 生命科学部 `3*`）

| 学部 | 合格论文 | 含序列论文 | 硬 L1 论文 | 硬 L1 率 (含序列) | ICLAC T1 论文 | ICLAC T1 率 |
|---|---:|---:|---:|---:|---:|---:|
| 医学科学部 (`81625*–82425*`) | 153 | 69 | 12 | 17.39% | 6 | 3.92% |
| 生命科学部 (`31625*–32425*`) | 113 | 47 | 1 | 2.13% | 2 | 1.77% |

## 二、全部 13 篇（18 个试剂单元）已核实硬 L1 引物/siRNA/sgRNA 错误清单

| # | PMCID (年份) | 期刊 / 单位 / 杰青号 | 错误类型 | 论文声称靶标 | 实际 BLAST/基因组靶标 | 核心序列证据 |
|---:|---|---|---|---|---|---|
| 1 | `PMC8185073` (2021) | *Bone Research* / Shanghai Jiao Tong University / `81725010` | `WRONG_GENE` | Setd2 (mouse) | Setd3 (mouse, ENSMUSG00000056770) | `AAATCAGGTACTGGGGCTACA` / `GGCCCATTTCATTAGATCAGGGA` — F 21/21 (0mm) & R 23/23 (0mm) exact match to mouse Setd3 (actin histidine methyltransferase); ZERO match to claimed Setd2 (H3K36me3 methyltransferase). |
| 2 | `PMC8191996` (2021) | *PLoS Pathogens* / Wuhan University / `81825015` | `SPECIES_MISMATCH` | Human NEDD4-targeted sgRNA | Nedd4 (mouse, ENSMUSG00000032216; PAM=CGG) | `TACTGGGGCCTCCGACTCGT` — 20/20 (0mm) exact match to mouse Nedd4 (ENSMUST00000184450 nt 98-117) with canonical SpCas9 CGG PAM; ZERO match across entire 166.7 kb human NEDD4 genomic locus (best = 8/20 mm). |
| 3 | `PMC8363609` (2021) | *Nature Communications* / Chinese Academy of Sciences / `81925015` | `WRONG_GENE` | Centlein / Cntln (mouse, chr4) | Pzp (mouse, ENSMUSG00000030359, chr6) | `GTAGCTGTGGTGGCATCTCTGGG` / `TTCTTTATGAAGCGCTGCGTTGG` — Both 23-nt sgRNAs (ending in GGG/TGG PAMs) match mouse Pzp (Pregnancy zone protein, chr6) 23/23 (0mm) at pos 110 & 2648; ZERO 12-mer hit anywhere in the 247.6 kb mouse Cntln locus on chr4. |
| 4 | `PMC8377418` (2021) | *Frontiers in Cell and Developmental Biology* / Nanjing Medical University / `81725001` | `WRONG_GENE` | Cdk1 (mouse) | Cdk14 (mouse, ENSMUSG00000028926) | `CTTTGTCCGAGAGTTTCAGCC` / `AGTTCCGGGTAGACATCTTTGT` — F 21/21 (0mm) & R 22/22 (0mm) exact match to mouse Cdk14 (PFTK1); ZERO match to claimed Cdk1. **Same Jieqing lab cluster as PMC7237740 (2020) & PMC8406035 (2021) [Yong Xu, 81725001]** |
| 5 | `PMC8377418` (2021) | *Frontiers in Cell and Developmental Biology* / Nanjing Medical University / `81725001` | `WRONG_GENE` | Ccnb1 (mouse) | Ccnb1ip1 (mouse, ENSMUSG00000071470) | `CAATTATCGGAAGTGTCGGATCA` / `CTGGTGAACGACTGAACTCCC` — F 23/23 (0mm) & R 21/21 (0mm) exact match to mouse Ccnb1ip1 (Cyclin B1 interacting protein 1, E3 ubiquitin ligase), NOT Ccnb1 (Cyclin B1). **Same Jieqing lab cluster as PMC7237740 (2020) & PMC8406035 (2021) [Yong Xu, 81725001]** |
| 6 | `PMC8406035` (2021) | *Redox Biology* / Nanjing Medical University / `81725001` | `WRONG_GENE` | BRG1 / SMARCA4 (human) | ARL6IP5 (human, ENSG00000144746) | `TCATGTTGGCGAGCTATTTCC` / `GGTTCCGAAGTCTCAACGATG` — F 21/21 (0mm) & R 21/21 (0mm) exact match to human ARL6IP5 (JWA), NOT BRG1/SMARCA4. IDENTICAL broken primer pair reused verbatim from PMC7237740 (2020, JCI Insight, Yong Xu 81725001)! **EXACT_BROKEN_PRIMER_RECURRENCE -> PMC7237740 (2020, Wave-2 Bridge; Yong Xu 81725001)** |
| 7 | `PMC8406035` (2021) | *Redox Biology* / Nanjing Medical University / `81725001` | `WRONG_GENE` | Ccl7 (mouse) | Ccl9 (mouse, ENSMUSG00000019122) | `GCAGTCTGAAGGCACAGCAA` / `GGTTGGCACAGACCTGGAAC` — F 20/20 (0mm) & R 20/20 (0mm) exact match to mouse Ccl9 (MIP-1gamma), NOT claimed Ccl7 (MCP-3). **Same Jieqing lab cluster as PMC7237740 (2020) & PMC8377418 (2021) [Yong Xu, 81725001]** |
| 8 | `PMC8527100` (2021) | *Frontiers in Microbiology* / Huazhong Agricultural University / `31825025` | `SPECIES_MISMATCH` | mIL-6 (mouse) | IL6 (human, ENSG00000136244) | `AATGAGGAGACTTGCCTGGT` / `GCAGGAACTGGATCAGGACT` — Table 2 explicitly prefixes mouse primers with 'm' (mIL-6-F/R alongside mβ-actin, mIL-1β, mCCL-2, mCCL-5) and human with 'h' (hβ-actin); both mIL-6 primers match human IL6 20/20 (0mm) with ZERO hit to mouse Il6. |
| 9 | `PMC10883836` (2024) | *Molecular Therapy. Nucleic Acids* / Fudan University / `82225014` | `EXACT_RC_SELF_COMPLEMENTARY_PAIR` | OTOF split-site cDNA (human AAV transgene) | OTOF-201 nt 2698-2718 vs 2718-2698 (self-complementary 21 bp) | `TGGCGGACGAGCCCCAGCACA` / `TGTGCTGGGGCTCGTCCGCCA` — F and R are exact 21/21 reverse complements of each other at identical OTOF-201 coordinates (2698-2718 vs 2718-2698); physically impossible to amplify any cDNA fragment spanning the AAV split site. |
| 10 | `PMC10935813` (2024) | *Alzheimer's Research & Therapy* / Sun Yat-sen University / `81925031` | `WRONG_GENE` | CXCL1 (mouse) | Cx3cl1 (mouse, ENSMUSG00000031778) | `CTACTAGGAGCTGCGACACG` / `AAGCCACTGGGATTCGTGAG` — F 20/20 (0mm) & R 20/20 (0mm) exact match to mouse Cx3cl1 (fractalkine), NOT claimed Cxcl1 (KC/GRO-alpha). |
| 11 | `PMC10981524` (2024) | *Cardiovascular Research* / Shenzhen University / `82125012` | `WRONG_GENE_NON_AMPLIFYING_MATE` | CTGF (Homo sapiens) | F -> CCN2/CTGF (human, 0mm); R -> Ctnnb1/CTNNB1 (mouse 0mm / human 1mm) | `TTACCAATGACAACGCCTCC` / `CCAGCTGATTGCTATCACCT` — F matches human CCN2/CTGF 20/20 (0mm), but paired R matches Ctnnb1 (0mm mouse) / CTNNB1 (1mm human) with ZERO match to CTGF; physically non-amplifying. |
| 12 | `PMC10981524` (2024) | *Cardiovascular Research* / Shenzhen University / `82125012` | `WRONG_GENE_NON_AMPLIFYING_MATE` | Edn1 (Mus musculus) | F -> Fgfr3 (mouse, 0mm); R -> Edn1 (mouse, 0mm) | `CACACCCCTTGTCCGGATT` / `GCAAAACGAAGAGGACGGTG` — F matches mouse Fgfr3 19/19 (0mm) with ZERO match to Edn1, while paired R matches mouse Edn1 20/20 (0mm); physically non-amplifying. |
| 13 | `PMC11103130` (2024) | *Clinical and Translational Medicine* / Central South University / `82225039` | `WRONG_GENE` | Human-IL-1α | IL6 (human, ENSG00000136244) | `ACTCACCTCTTCAGAACGAATTG` / `CCATCTTTGGAAGGTTCAGGTTG` — F 23/23 (0mm) & R 23/23 (0mm) exact match to human IL6 (canonical IL6 qPCR pair, identical to valid IL6 primers in PMC11348072); ZERO match to claimed IL1A. |
| 14 | `PMC11103130` (2024) | *Clinical and Translational Medicine* / Central South University / `82225039` | `INTRONIC_NON_AMPLIFYING_CDNA_MATE` | Mouse-Ccnd1 | F -> Ccnd1 Exon 3 (0mm); R -> Ccnd1 Intron 4 genomic (pos 7105, 0mm) | `AGGCGGATGAGAACAAGCAG` / `CCTTGTTTAGCCAGAGGCCG` — F maps to mouse Ccnd1 Exon 3 (genomic pos 2566, 0mm), while R maps 0mm inside Intron 4 (pos 7105; between Exon 4 [5761-5909] and Exon 5 [7154-9994]) with ZERO match to spliced Ccnd1 mRNA (best = 6/20 mm). |
| 15 | `PMC11319824` (2024) | *Nature Communications* / Capital Medical University / `82325038` | `WRONG_GENE_NON_AMPLIFYING_MATE` | ECHS1 (human) | F -> ECHS1 (human, 0mm); R -> GAPDH (human, 0mm; copy-pasted GAPDH-R) | `CCAGGACTGTTACTCCAGCAAGTTC` / `TGGTGAAGACGCCAGTGGA` — ECHS1-R (TGGTGAAGACGCCAGTGGA) is an exact copy-paste of GAPDH-R listed on the immediately following gene in Methods (0mm human GAPDH, ZERO match to ECHS1). |
| 16 | `PMC11558077` (2024) | *Advanced Science* / Central South University / `82025022` | `SPECIES_MISMATCH` | Human IL6 | Il6 (mouse, ENSMUSG00000025746) | `AGTTGCCTTCTTGGGACTGA` / `TCCACGATTTCCCAGAGAAC` — F 20/20 (0mm) & R 20/20 (0mm) are canonical mouse Il6 primers mislabeled as 'Human IL6' in Table S3 (which separately lists a distinct 'Mouse Il6' pair below); ZERO match to human IL6. |
| 17 | `PMC11558077` (2024) | *Advanced Science* / Central South University / `82025022` | `SPECIES_MISMATCH` | Human GAPDH | Gapdh (mouse, ENSMUSG00000057666 / pseudogenes) | `AACTTTGGCATTGTGGAAGG` / `ACACATTGGGGGTAGGAACA` — F 20/20 (0mm) & R 20/20 (0mm) are canonical mouse Gapdh primers mislabeled as 'Human GAPDH' in Table S3; R has ZERO match to human GAPDH (best = 5mm unrelated PML). |
| 18 | `PMC11653653` (2024) | *Advanced Science* / Sichuan University / `82125006` | `SPECIES_MISMATCH` | mouse Glut1 (Slc2a1) siRNA in BM neutrophils | SLC2A1 (human, ENSG00000117394) | `GGAATTCAATGCTGATGATGA` / `TCATCATCAGCATTGAATTCC` — Both sense & antisense strands match HUMAN SLC2A1 21/21 (0mm, nt 367-387); ZERO match to mouse Slc2a1 (best mouse transcriptome hit = 5mm to unrelated lncRNA Gm13749), yet Methods claims 'siRNA targeting mouse Glut1 was designed and used to block Glut1 in BM neutrophils'. |

## 三、全部 8 篇（9 例次）已核实 ICLAC Table-1 误认细胞系清单

| # | PMCID (年份) | 期刊 / 单位 / 杰青号 | 声称细胞系 | ICLAC 真实身份 | 悖论/特殊特征 |
|---:|---|---|---|---|---|
| 1 | `PMC8113035` (2021) | *Redox Biology* / Sun Yat-sen University / `81825013` | `GLC-82` (`GLC-82`) | **HeLa** | 未披露 HeLa 污染 — Experimental use of undisclosed HeLa-contaminated GLC-82 (alongside SPC-A1) in nanomedicine ferroptosis assays. |
| 2 | `PMC8113035` (2021) | *Redox Biology* / Sun Yat-sen University / `81825013` | `SPC-A1` (`SPC-A1`) | **HeLa** | 未披露 HeLa 污染 — Second undisclosed HeLa-contaminated lung cancer line used in the same study. |
| 3 | `PMC8151897` (2021) | *Pharmaceuticals* / Huazhong Univ. of Science & Tech. / `81725021` | `L02` (`L-02`) | **HeLa** | 未披露 HeLa 污染 — Undisclosed HeLa-contaminated L02 used as normal human hepatocyte model for FXR cholestasis study. |
| 4 | `PMC8710033` (2021) | *Journal of Nanobiotechnology* / Xiamen University / `81925019` | `LO2` (`L-02`) | **HeLa** | 未披露 HeLa 污染 — Undisclosed HeLa-contaminated LO2 used as normal hepatocyte toxicity control. |
| 5 | `PMC9632329` (2021) | *Nature Communications* / Zhejiang University / `81725009` | `HL7702` (`L-02`) | **HeLa** | **ATCC 归属悖论**；**HeLa-vs-HeLa 对照反讽** — ATCC ATTRIBUTION PARADOX + HeLa-vs-HeLa CONTROL IRONY: explicitly claims 'HL7702 human hepatocyte cells (ATCC, VA)' (ATCC never stocked HL7702) and uses HeLa-contaminated HL7702 as the 'normal hepatocyte control' to prove folic-AIEgen selectively targets HeLa tumors! |
| 6 | `PMC10897507` (2024) | *Cell Reports Medicine* / Sichuan University / `32125013` | `SMMC-7721` (`SMMC-7721`) | **HeLa** | **STR 认证悖论** — 2024 STR AUTHENTICATION PARADOX: explicitly states 'The cell lines were authenticated by short tandem repeat (STR) DNA profiling' directly after listing SMMC-7721 (HeLa-contaminated, ICLAC Table-1 no authentic stock) from CAS Cell Bank! |
| 7 | `PMC11059443` (2024) | *Bioactive Materials* / Jinan University / `82225025` | `LO2` (`L-02`) | **HeLa** | 未披露 HeLa 污染 — Undisclosed HeLa-contaminated LO2 used as normal hepatocyte cell line in selenium microcarrier radioprotection study. |
| 8 | `PMC11167002` (2024) | *Nature Communications* / Zhejiang University / `31925010` | `HL7702` (`L-02`) | **HeLa** | 未披露 HeLa 污染 — Undisclosed HeLa-contaminated HL7702 (CAS Cell Bank GNHu6) used as normal liver cell control in HCC RNF214-TEAD-YAP study. |
| 9 | `PMC11391549` (2024) | *ACS Omega* / Chongqing University / `82125022` | `HL-7702` (`L-02`) | **HeLa** | **HeLa-vs-HeLa 对照反讽** — HeLa-vs-HeLa CONTROL IRONY: undisclosed HeLa-contaminated HL-7702 used as 'normal somatic cell line' negative control directly alongside HeLa in cell-cycle telomerase ALTMAN assay! |

## 四、100% 闭环假阳性（FP）排除核算

- **原始 L1 序列候选总数：`394` 条** → 确认硬 L1 对应原始命中序列 **`26` 条**（另 `PMC10883836` 自互补 `OTOF` 对在人工核查 `SP01/SP02` 语境时检出），其余 **`368` 条** 100% 归类排除：
  - `FP_PARSER_PROSE_OR_TABLE_BLEED`: **148**
  - `FP_NON_HUMAN_MOUSE_ORGANISM`: **93**
  - `FP_GENOMIC_CHIP_GENOTYPING_SGRNA_FISH_EMSA`: **55**
  - `FP_EXOGENOUS_VIRAL_BACTERIAL_OR_NGS_ADAPTER`: **39**
  - `FP_DUAL_SPECIES_OR_TRANSGENE_CONTEXT`: **28**
  - `VERIFIED_HARD_L1_SEQ`: **26**
  - `FP_NC_PARSER_OR_RIP_CHIP_CONTROL`: **5**
- **原始 L1 引物对异常总数：`41` 对** → 100% 核查归类（含非人鼠物种/外源病毒细菌/鼠尾基因分型/siRNA 双链配对）：
  - `FP_NON_HUMAN_MOUSE_ORGANISM`: **22**
  - `FP_EXOGENOUS_VIRAL_BACTERIAL_OR_ADAPTER`: **12**
  - `FP_PARSER_PAIRING_OR_SIRNA_DUPLEX`: **4**
  - `FP_GENOMIC_TAIL_GENOTYPING`: **1**
  - `FP_OTHER`: **1**
  - `FP_5PRIME_MISMATCH_VALID_MOUSE_CCL2`: **1**
- **原始 ICLAC 候选命中总数：`72` 条**（另加 Unicode 破折号召回复核 `PMC11302872` `sgc-7901`，确认为参考文献 #57 引用，排除）：
  - `FP_COMMON_GENE_REAGENT_OR_WORD_COLLISION`: **56**
  - `VERIFIED_ICLAC_TABLE1_EXPERIMENTAL`: **9**
  - `FP_BIOLOGY_ACRONYM_OR_NON_CELL_LINE`: **6**
  - `EXCLUDED_TABLE2_AUTHENTIC_STOCK_U937`: **1**
- **CrossRef 撤稿状态复核**：全部 21 篇阳性论文（13 篇硬 L1 + 8 篇 ICLAC T1，无重叠）经 CrossRef API 核验 **0 篇撤稿、0 篇关注声明**（仅 `PMC8185073` 存在 1 条无关勘误 `10.1038/s41413-021-00160-2`）。
