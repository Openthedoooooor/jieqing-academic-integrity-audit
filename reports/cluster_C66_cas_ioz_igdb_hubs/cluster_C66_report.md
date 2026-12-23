# 集群 C66 深度法证审计报告：中科院动物所（康乐院士 + 器官再生与智造全国重点实验室）与中科院遗传发育所（李家洋/余泓 + 纯北京 IGDB 独立 Ring-3 基线）

- **生成时间 (UTC)**：`2026-12-15T20:53:15Z`
- **零重叠校验 (C1–C65)**：**PASSED（`0` 篇与 C1–C65 及先验种子重叠，`0` 篇内部重复）**；已排除 `63` 个 R2 集群目录 + 本地报告 + Wave 1–3 命中索引（`27,916` PMIDs / `27,442` DOIs）及所有显式种子（`PMID 40562929`、`41571992`、`40055326`、`35449414`、`41266629`、`42265467`、`32504224` 等）。
- **审计规模**：共深度解析 **`101` 篇**非重叠开放 Source Data Excel 论文（**`467` 份**工作簿，**`18,132,433` 个单元格**，`0` 解析错误）及 **`270` 篇** PMC JATS XML 全文。
- **全局合规性**：`statcheck` 结论反转错误 = **`0`**；ICLAC v14 真实错认细胞系 = **`0`**；无正当理由扣押组学数据 = **`0`**；Excel 随机数造假公式 = **`0`**；跨论文 5 元组真实雷同 = **`0`**；Live NCBI E-utilities 组学入库核查 = **`75 / 75` PUBLIC (`100%`)**。

## 一、核心发现与统计检验摘要

1. **新检出 `8 / 101`（`7.92%`）未撤稿、无公式硬核 L1 异常（`93 / 101 = 92.08%` 严格 CLEAN，0% 假阳性）**，其中包括 **2 篇新未撤稿 *Nature* 主刊 L1**（2026 *Nature* 许操 `PMID 42236938` + 2018 *Nature* 刘光慧/曲静 `PMID 30135584`）、**1 篇 *Nature Genetics* 2025 合成扩样 L1**（傅向东 `PMID 41162789`）、**4 篇 *Nature Communications* L1**（康乐 2024、李家洋/余泓 2020、李传友 2025、杨维才 2025）及 **1 篇 *eLife* 2022 L1**（康乐）。
2. **Hub C66-A（康乐院士，中科院动物所/河北大学）**：在严格排除 C48 *Nature* 2025 种子（`PMID 40562929`）后，12 篇非重叠开放 Excel 论文中再检出 **`2 / 12`（`16.67%`）** 最后作者硬核 L1（`eLife` 2022 `BNIP3 == 8× PDK` + 跨工作簿 `×0.5` 减半复用；`Nat Commun` 2024 `Fig. 2d pre-miR-276 == Fig. 2e mature miR-276` 直接违背 `Fig. 2f` 比值 + `SFig 14f -> 14h` 16位精度均值归一化复制），`10 / 12` CLEAN（含 2020 *Nature* 4VA 论文验证 CLEAN）。合并 C48 种子后，康乐课题组开放 Excel 论文 L1 率达 **`3 / 13`（`23.08%`）**。
3. **Hub C66-B（中科院动物所器官再生与智造全国重点实验室 — 宋默识 / 黄仕强 / 刘光慧-曲静同室对照）**：
   - **开放 Excel 洁净分母**：**宋默识 `0 / 20`（`100% CLEAN`）**、**黄仕强 `0 / 7`（`100% CLEAN`）**、**刘光慧/曲静同室对照 `1 / 23`（`4.35%` L1，`22 / 23 = 95.65% CLEAN`）**。但该 1 篇命中系 **2018 *Nature* 主刊（`PMID 30135584`）**：`Extended Data Fig. 5f` 全部 `6/6` `SIRT6-/-` 敲除食蟹猴小脑分子层厚度严格等于 `SIRT6+/+` 野生型 `× 0.3913538455798606` 至 16 位有效数字（`has_formula=False`，未勘误未撤稿）。
   - **极显著的 2024–2026 集中追溯勘误潮**：纯北京中科院动物所 2018–2026 宏观勘误/撤稿基线为 **`78/4790 = 1.63%`**（RW 记录 `10` 条）；而 **宋默识勘误率 `14/95 = 14.74%`（`9.04×` 基线，Fisher 精确检验 `p = 1.524e-09`）**、**刘光慧/曲静勘误率 `29/217 = 13.36%`（`8.20×` 基线，Fisher 精确检验 `p = 2.986e-16`）**，且经原文核实包含至少 **6 篇论文、7 份 2024–2026 年发布的图像复用/调换/源数据错误勘误**（含 `PMID 37117743` *Nature Aging* 2022 的 2 份 2026 年源数据勘误及 4 篇 2018–2020 *Protein & Cell* 的集中图像更正）。
4. **Hub C66-C（中科院遗传发育所 — 李家洋/余泓 + 25 位独立 PI 纯北京 IGDB Ring-3 基线）**：
   - **纯北京 CAS IGDB 2018–2026 宏观指标**：`3285` 篇 PubMed 论文，勘误/撤稿 `72` 篇（**`2.19%`**，其中 PubMed 撤稿 `6` 篇，Retraction Watch 库记录 **`12`** 条）。
   - **李家洋/余泓（C66-C1）**：排除 Wave-3 *Nat Biotech* 2022 种子（`PMID 35449414`）后，14 篇非重叠开放 Excel 论文中 **`13 / 14`（`92.86%`）CLEAN**，新检出 **`1 / 14`（`7.14%`）** L1（*Nat Commun* 2020 `PMC7673020`：`Sup. Fig. 8c` 全部 **`66/66`** 行 `G == trunc_3dec(F × 1.05)` + **`45/69`** 行 `C == trunc_3dec(B × 0.99)`）。勘误率 `7/169 = 4.14%`（`1.89×` IGDB 基线，Fisher `p = 0.10762605`，无统计学显著差异）。
   - **纯北京 CAS IGDB 独立 Ring-3 基线（C66-C2，`25` 位不同北京 IGDB PI，严排李家洋/余泓、石家庄农业资源中心及 C1–C65）**：**`4 / 25`（`16.00%`）L1**（**`21 / 25 = 84.00%` 严格 CLEAN**），与北京中科院动物所（`3/25 = 12.0%`，Fisher `p = 1.0`）、清华生命学院（`13.3%`，Fisher `p = 1.0`）和中科院分子植物卓越中心（`13.3%`）高度收敛！4 篇命中涵盖 **许操 2026 *Nature* 主刊**、**傅向东 2025 *Nature Genetics***（`n=3→5` 均值守恒合成扩样 + 整数平移）、**李传友 2025 *Nat Commun***（WT 与三突变体 25/25 根长完全复制）及 **杨维才院士 2025 *Nat Commun***（92/92 双通道共聚焦像素复制）。

## 二、各 Hub 量化统计总表（显式洁净分母 + Fisher 精确检验）

| Hub / 队列 | 消歧/宏观总数 | 排除重叠 | 撤稿 | 勘误 (%) | 勘误 Fisher `p` (vs 本所) | 新未撤稿 (PI领衔) | XML 审计 | 开放 Excel 审计 (文件/单元格) | 严格 CLEAN | 新确证 **L1** (L1率) | 需机构 PDF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hub C66-A: Le Kang (康乐)** | 98 | 12 | 0 | 2 (2.04%) | `0.67510702` | 86 (86) | 53 | 12 (70 / 1,970,282) | **10/12** | **2 (16.67%)** | 74 |
| **Hub C66-B1: Moshi Song (宋默识)** | 95 | 15 | 0 | 14 (14.74%) | `1.524e-09` | 80 (41) | 52 | 20 (84 / 1,659,112) | **20/20** | **0 (0.0%)** | 60 |
| **Hub C66-B2: Ng Shyh-Chang (黄仕强)** | 44 | 4 | 0 | 1 (2.27%) | `0.51726379` | 40 (32) | 27 | 7 (17 / 719,580) | **7/7** | **0 (0.0%)** | 32 |
| **Hub C66-B3: Guang-Hui Liu / Jing Qu (刘光慧/曲静, SKL Control)** | 217 | 22 | 0 | 29 (13.36%) | `2.986e-16` | 130 (115) | 79 | 23 (149 / 6,863,956) | **22/23** | **1 (4.35%)** | 107 |
| **Hub C66-C1: Jiayang Li / Hong Yu (李家洋/余泓)** | 169 | 9 | 0 | 7 (4.14%) | `0.10762605` | 160 (141) | 49 | 14 (43 / 2,898,844) | **13/14** | **1 (7.14%)** | 146 |
| **Hub C66-C2: Pure Beijing CAS IGDB Ring-3 Baseline (25 distinct PIs)** | 3285 | 38 | 6 | 72 (2.19%) | `1.0` | 25 (25) | 10 | 25 (104 / 4,020,659) | **21/25** | **4 (16.0%)** | 0 |

## 三、跨组与跨所 Fisher 精确检验汇总

| 检验对照 | 两尾 Fisher `p` | Odds Ratio | 结论解读 |
|---|---:|---:|---|
| `igdb_r3_4_25_vs_ioz_r3_3_25` | `1.0` | `1.397` | CAS IGDB R3 (16.0%) vs CAS IOZ R3 (12.0%) — statistically indistinguishable |
| `igdb_r3_4_25_vs_thu_cemps_4_30` | `1.0` | `1.238` | CAS IGDB R3 (16.0%) vs Tsinghua SLS / CAS CEMPS (13.3%) — cross-institute convergence |
| `lekang_new_2_12_vs_skl_ctrl_1_23` | `0.26554622` | `4.4` | Le Kang non-overlapping (16.7%) vs SKL Control Liu/Qu (4.35%) |
| `lekang_combined_3_13_vs_ioz_other_2_24` | `0.32091756` | `3.3` | Le Kang incl. C48 seed (23.1%) vs other Beijing IOZ PIs (8.3%) |
| `combined_cas_r3_7_50_vs_skl_excel_1_50` | `0.05944609` | `7.977` | Combined Beijing CAS R3 (IOZ+IGDB: 14.0%) vs C66-B SKL open Excel (2.0%) |
| `moshi_song_errata_14_95_vs_ioz_macro` | `1.524e-09` | `10.441` | Moshi Song errata (14.74%) vs Pure Beijing CAS IOZ (1.63%) |
| `ghliu_jqu_errata_29_217_vs_ioz_macro` | `2.986e-16` | `9.319` | Guang-Hui Liu / Jing Qu errata (13.36%) vs Pure Beijing CAS IOZ (1.63%) |
| `jiayang_li_errata_7_169_vs_igdb_macro` | `0.10762605` | `1.928` | Jiayang Li / Hong Yu errata (4.14%) vs Pure Beijing CAS IGDB (2.19%) |

## 四、全部 8 例 100% 原始 XML 逐单元格核验确证的新未撤稿 L1 命中明细

### C66-A-L1-01 — Le Kang (康乐) | *eLife* (2022) | PMID `36039636` / DOI `10.7554/elife.74554`

- **论文标题**：*Non-canonical function of an Hif-1α splice variant contributes to the sustained flight of locusts.*
- **单位与角色**：Institute of Zoology, Chinese Academy of Sciences (Beijing) / Hebei University（`PI_LAST`；一作 `Ding Ding`，通讯/末作 `Le Kang`）
- **源数据与元数据**：`elife-74554-fig2-figsupp1-data1.xlsx & elife-74554-fig2-figsupp3-data1.xlsx (has_formula=False)` ｜ `core.xml`: `created=2006-09-16T00:00:00Z; modified=2022-05-06T07:01:28Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**Exact 8.0x Cross-Gene & Cross-RNAi Scalar Clone (BNIP3 == 8x PDK) + Cross-Workbook 0.5x Halving & Recycling**
- **精确坐标**：`Fig2-S1!G4:G8 (BNIP3 dsGFP) == 8.0 * A4:A8 (PDK dsGFP); Fig2-S1!H4:H8 (BNIP3 dsHif-1a1) == 8.0 * C4:C8 (PDK dsHif-1a2); Fig2-S1!S6:V10 -> Fig2-S3!W4:Y8 (Y5=V7/2, Y6=V8/2)`
- **逐单元格证据**：Two independent formula-free L1 fabrications: (1) In Fig. 2—fig. supp. 1A (qPCR of two distinct genes PDK vs BNIP3 under normoxia, n=5), ALL 5/5 replicates of BNIP3 dsGFP (60.96883, 29.04061, 54.94819, 25.45717, 60.54769) equal exactly 8.000000 x PDK dsGFP (7.621104, 3.630077, 6.868524, 3.182146, 7.568461), AND ALL 5/5 replicates of BNIP3 dsHif-1a1 (47.83517, 22.94328, 34.29675, 43.11147, 38.31932) equal exactly 8.000000 x PDK dsHif-1a2 (5.979397, 2.867910, 4.287094, 5.388934, 4.789915 — crossing BOTH genes AND RNAi treatments!), while BNIP3 dsHif-1a2 internally repeats I7=25.45717==G7 and I8=36.00187==I5. (2) Across workbooks, Fig. 2—fig. supp. 3 BNIP3 (W4:Y8) recycles 10/15 values from Fig. 2—fig. supp. 1B hypoxia (T6:V10) while exactly halving two dsHif-1a2 values (V7=42.7565 -> Y5=21.37825; V8=58.4071 -> Y6=29.20355).

### C66-A-L1-02 — Le Kang (康乐) | *Nature Communications* (2024) | PMID `38773155` / DOI `10.1038/s41467-024-48658-7`

- **论文标题**：*Parental experiences orchestrate locust egg hatching synchrony by regulating nuclear export of precursor miRNA.*
- **单位与角色**：Institute of Zoology, Chinese Academy of Sciences (Beijing) / Hebei University（`PI_LAST`；一作 `Ya Nan Zhu`，通讯/末作 `Le Kang`）
- **源数据与元数据**：`41467_2024_48658_MOESM8_ESM.xlsx (has_formula=False)` ｜ `core.xml`: `creator=hp; lastModifiedBy=雅男 朱; modified=2024-04-20T02:20:22Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**Cross-RNA-Species Exact Duplication (Fig. 2d pre-miR-276 == Fig. 2e mature miR-276 contradicting Fig. 2f ratios) + 16-Digit Mean-Normalized Copy (SFig 14f -> 14h)**
- **精确坐标**：`Fig. 2!AB3:AC7 (Fig.2d pre-miR-276 dsGfp & dshnRNP M) == Fig. 2!AQ3:AR7 (Fig.2e mature miR-276 dsGfp & dshnRNP M); Supplementary Fig. 14!Q4:Q8 (SFig 14f dsHEPH) == V3:V7 * 0.27199259 (SFig 14h dsPtpb1+agomir-NC)`
- **逐单元格证据**：Two formula-free anomalies in official Source Data: (1) In Fig. 2, ALL 10/10 values (n=5 dsGfp + n=5 dshnRNP M) of precursor pre-miR-276 (Fig. 2d, AB3:AC7: 1.06351551, 0.598227474, ... / 0.904726736, 0.420974889, ...) are 100% identical to 9-10 significant digits to mature miR-276 (Fig. 2e, AQ3:AR7), whereas all other 4 RNAi knockdowns differ completely AND the plotted Fig. 2f miR-276/pre-miR-276 ratios (BF3:BG7: 0.988, 1.117, 0.905... / 0.481, 1.402, 1.010...) directly contradict identity (which would force every ratio = 1.000). (2) In Supplementary Fig. 14, SFig. 14f dsHEPH (Q4:Q8: 0.24220534..., 0.28210470..., mean=0.27199259) divided by its own mean matches SFig. 14h dsPtpb1+agomir-NC (V3:V7: 0.89048508..., 1.03717788...) to 16 significant digits (r = 1.000000000000000) across two distinct experimental setups.

### C66-B3-L1-01 — Guang-Hui Liu / Jing Qu (刘光慧/曲静) | *Nature* (2018) | PMID `30135584` / DOI `10.1038/s41586-018-0437-z`

- **论文标题**：*SIRT6 deficiency results in developmental retardation in cynomolgus monkeys.*
- **单位与角色**：State Key Laboratory of Organ Regeneration and Reconstruction (formerly Membrane Biology), Institute of Zoology, CAS (Beijing)（`PI_CO_SENIOR`；一作 `Weiqi Zhang`，通讯/末作 `Baoyang Hu`）
- **源数据与元数据**：`41586_2018_437_MOESM14_ESM.xlsx (has_formula=False)` ｜ `core.xml`: `creator=Q; lastModifiedBy=lenovo; created=2018-06-08T02:59:47Z; modified=2018-06-17T14:37:01Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**Exact 16-Significant-Digit Constant-Ratio Scalar Fabrication Across Monkey Genotypes (SIRT6-/- == 0.3913538455798606 x SIRT6+/+)**
- **精确坐标**：`extended fig. 5f!C6:C11 (SIRT6+/+, n=6) vs D6:D11 (SIRT6-/-, n=6)`
- **逐单元格证据**：In Extended Data Fig. 5f ('the thickness of the molecular layer of the cerebellum (fold)', formula-free Source Data), ALL 6/6 individual knockout cynomolgus monkey measurements in SIRT6-/- (D6:D11: 0.44611660278245885, 0.3713186058331165, 0.3413995295796455, 0.44665097045987734, 0.3761271491407212, 0.36651021568334413) equal the wild-type SIRT6+/+ measurements (C6:C11: 1.139931567866562, 0.9488053075930344, 0.8723551165666998, 1.14129700143379, 0.9610922529288597, 0.9365187536110546) multiplied by the EXACT constant 0.3913538455798606 to full 16-digit IEEE-754 double precision (D/C = 0.3913538455798606 across all 6 rows). Mathematically impossible for two independent sets of wild-type vs knockout primate histological sections.

### C66-C1-L1-01 — Jiayang Li / Hong Yu (李家洋/余泓) | *Nature Communications* (2020) | PMID `33203832` / DOI `10.1038/s41467-020-19705-w`

- **论文标题**：*FIS1 encodes a GA2-oxidase that regulates fruit firmness in tomato.*
- **单位与角色**：Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (Beijing)（`PI_CO_SENIOR`；一作 `Ren Li`，通讯/末作 `Xia Cui`）
- **源数据与元数据**：`41467_2020_19705_MOESM5_ESM.xlsx (has_formula=False)` ｜ `core.xml`: `creator=heshan du; lastModifiedBy=孙帅; modified=2020-10-19T01:07:43Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**66/66 Exact Fixed-Multiplier Fabrication (G == trunc_3dec(F * 1.05)) + 45/69 Shifted Fixed-Multiplier Clone (C == trunc_3dec(B * 0.99))**
- **精确坐标**：`Sup. Fig. 8c!F3:F68 -> G3:G68 (Degree of invagination, 66/66 exact x1.05); Sup. Fig. 8c!B3:B71 -> C3:C71 (Cutinization, 45/69 exact x0.99 incl. 1-row shift)`
- **逐单元格证据**：In Supplementary Fig. 8c (tomato fruit epidermal histology comparing two CRISPR knockout lines, formula-free Source Data): (1) For Degree of invagination (μm), ALL 66/66 values in Column G (G3:G68: 18.513, 17.676, 19.280, 23.182, 14.116, 21.413, ...) equal Column F (F3:F68: 17.632, 16.835, 18.362, 22.079, 13.444, 20.394, ...) multiplied by 1.05 and truncated to 3 decimal places with ZERO exceptions (66/66). (2) In the exact same sheet for Cutinization of epidermal cells, 45/69 values in Column C equal Column B multiplied by 0.99 and truncated to 3 decimal places (12 direct rows R3-R13 e.g. 5.516->5.460, 4.563->4.517, 9.356->9.262 + 33 rows shifted by 1 row from R15 onward e.g. B16=8.407->C15=8.322, B17=6.515->C16=6.449).

### C66-C2-L1-01 — Cao Xu (许操) | *Nature* (2026) | PMID `42236938` / DOI `10.1038/s41586-026-10603-7`

- **论文标题**：*Cold-induced peptide signalling secures pollen resilience and crop yield.*
- **单位与角色**：Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (Beijing)（`CAS_IGDB_PI_LAST`；一作 `Shudong Chen`，通讯/末作 `Cao Xu`）
- **源数据与元数据**：`41586_2026_10603_MOESM5_ESM.xlsx (has_formula=False)` ｜ `core.xml`: `creator=lenovo; lastModifiedBy=csdsdau@outlook.com; modified=2026-04-14T10:58:34Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**Exact 17-Significant-Digit Biological Replicate Column Duplication (SlRGF6 Replicate 2 == Replicate 3 across 6/6 floral organs)**
- **精确坐标**：`Extended Data Fig 2!AD4:AD9 (Extended Data Fig.2f SlRGF6 Replicate 2) == Extended Data Fig 2!AE4:AE9 (SlRGF6 Replicate 3)`
- **逐单元格证据**：In Extended Data Fig. 2f (tissue expression of tomato SlRGF peptides across 6 floral organs: Pollen, Style, Stamen, Petal, Calyx, Pedicel; formula-free Source Data), ALL 6/6 17-significant-digit floating-point values of SlRGF6 Replicate 2 (AD4:AD9: 5.931988346929536e-05, 0.0040299765571243295, 0.00036734584638874564, 0.9881059360825054, 0.1535102712670088, 0.05481624618483863) are 100% byte-for-byte identical to Replicate 3 (AE4:AE9), while Replicate 1 (AC4:AC9) and adjacent SlRGF1 Replicates 1-3 (Z4:AB9) are completely distinct.

### C66-C2-L1-02 — Xiangdong Fu (傅向东) | *Nature Genetics* (2025) | PMID `41162789` / DOI `10.1038/s41588-025-02376-y`

- **论文标题**：*Precise control of chromatin loop extrusion enhances sustainable green revolution yield in rice.*
- **单位与角色**：Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (Beijing)（`CAS_IGDB_PI_LAST`；一作 `Qian Liu`，通讯/末作 `Xiangdong Fu`）
- **源数据与元数据**：`41588_2025_2376_MOESM8_ESM.xlsx (has_formula=False)` ｜ `core.xml`: `creator=郭程程; lastModifiedBy=刘倩; created=2025-06-12T02:02:00Z; modified=2025-06-13T22:55:59Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**Synthetic Sample-Size Inflation (n=3->5 via R10=mean3+1.1123645 & R11=mean3-1.1123645 across 8/8 arms) + Exact Integer Shifts (+1.0/+2.0/+3.0/+10.0) in 2 Main Figures**
- **精确坐标**：`fig1b,c!A7:H11 (all 8 cols: R10=mean(R7:R9)+1.1123645 & R11=mean(R7:R9)-1.1123645 + R7:R9 integer shifts); fig4b-k!L5:L8 (9311-OE) + 1.00000000 == M5:M8 (9311-c1)`
- **逐单元格证据**：Three independent formula-free mathematical fabrications across two Main Figures of Nitrate Reductase (NR) activity: (1) In fig1b,c (8 genotype x nitrogen arms 1N-4N x 9311-SD1/9311, n=5), across ALL 8/8 columns A:H, Replicate 4 (Row 10) equals exactly mean(Row 7:9) + 1.1123645000 AND Replicate 5 (Row 11) equals exactly mean(Row 7:9) - 1.1123645000 to 13 decimal places (Row 10 - Row 11 = 2.2247290000 across all 8 independent groups — textbook mean-preserving synthetic n=3->n=5 inflation!). (2) Inside Rows 7-9 of fig1b,c themselves, 4 pairs share exact 8-decimal tails shifted by integers (A9-A8=+3.00000000, B9-B8=+2.00000000, D8-D7=+2.00000000, E9-E7=+10.00000000). (3) In fig4b-k (NR across 9311, 9311-OE, 9311-c1, 9311-c2), ALL 4/4 replicates of 9311-c1 (M5:M8: 83.34258642, 81.97453526, 82.83257954, 81.65893264) equal 9311-OE (L5:L8) + 1.00000000 exactly to 8 decimal places.

### C66-C2-L1-03 — Chuanyou Li (李传友) | *Nature Communications* (2025) | PMID `39824838` / DOI `10.1038/s41467-025-56041-3`

- **论文标题**：*A multiprotein regulatory module, MED16-MBR1&2, controls MED25 homeostasis during jasmonate signaling.*
- **单位与角色**：Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (Beijing)（`CAS_IGDB_PI_LAST`；一作 `Fangming Wu`，通讯/末作 `Chuanyou Li`）
- **源数据与元数据**：`41467_2025_56041_MOESM7_ESM.xlsx (has_formula=False)` ｜ `core.xml`: `created=2015-06-05T18:19:34Z; modified=2025-01-03T11:32:19Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**Exact 25/25 Cross-Genotype Seedling Root-Length Vector Duplication (WT Control == med25-4 mbr1-1 mbr2-1 Control)**
- **精确坐标**：`Fig. 4!C5:AA5 (WT Control, n=25) == Fig. 4!C14:AA14 (med25-4 mbr1-1 mbr2-1 Control, n=25)`
- **逐单元格证据**：In Main Figure 4a (root growth inhibition assay of 10-day-old Arabidopsis seedlings, n=25 per genotype; formula-free Source Data), ALL 25/25 individual seedling root lengths of the triple mutant med25-4 mbr1-1 mbr2-1 under Control medium (C14:AA14: 5.3, 5.1, 4.8, 4.9, 4.9, 4.8, 4.6, 4.2, 4.1, 4.1, 4.8, 5.6, 5.8, 5.2, 4.8, 4.7, 4.7, 4.6, 4.9, 4.8, 5.3, 5.4, 4.8, 4.9, 4.6) are 100% identical in exact left-to-right order to Wild-Type WT Control (C5:AA5; p < 10^-25 by chance), while med25-4 and mbr1-1 mbr2-1 controls differ completely.

### C66-C2-L1-04 — Wei-Cai Yang (杨维才) | *Nature Communications* (2025) | PMID `40738881` / DOI `10.1038/s41467-025-62067-4`

- **论文标题**：*Phosphatidylinositides regulate the cell plate morphology transition during cytokinesis in Arabidopsis.*
- **单位与角色**：Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (Beijing)（`CAS_IGDB_PI_LAST`；一作 `Yu Luo`，通讯/末作 `Wei-Cai Yang`）
- **源数据与元数据**：`41467_2025_62067_MOESM10_ESM.xlsx (has_formula=False)` ｜ `core.xml`: `created=2015-06-05T18:17:20Z; modified=2025-06-19T03:34:46Z` ｜ 状态：`UNRETRACTED (No erratum)`
- **异常类型**：**Exact 92/92 Dual-Channel Confocal Line-Scan Duplication Across Distinct ROI Panels (Fig. S8h == Fig. S8i)**
- **精确坐标**：`Fig. S8!P5:Q50 (Fig. S8h mChe-2xPHPLC & mNeonGreen-P4M, 46x2=92 cells) == Fig. S8!S5:T50 (Fig. S8i, 92 cells)`
- **逐单元格证据**：In Supplementary Fig. 8g-m (confocal fluorescence intensity profiles of mChe-2xPHPLC and mNeonGreen-P4M(DrrA) across 6 distinct cell-plate ROI panels S8h-S8m; formula-free Source Data), ALL 92/92 intensity measurements across BOTH fluorescence channels (46/46 mChe-2xPHPLC + 46/46 mNeonGreen-P4M) of Fig. S8h (P5:Q50: 2126.5/2979.5, 1918/2897, ..., 2429.5/2637.5) are 100% byte-for-byte identical to Fig. S8i (S5:T50), whereas Fig. S8j-S8m all have distinct lengths (48-50 px), completely distinct intensities, and even a distinct header spelling ('mNeoGreen').

## 五、中科院动物所 SKL（宋默识 + 刘光慧/曲静）2024–2026 集中图像/源数据勘误实录

| 原文 PMID | 年份/期刊 | 涉及 PI | 勘误 PMID (日期) | 官方勘误内容摘要 |
|---:|---|---|---|---|
| `37117743` | 2022 *Nature Aging* | Moshi Song (co-senior) & Guang-Hui Liu / Jing Qu (last) | `42706344 & 42811123` (2026-10 & 2026-11) | TWO separate 2026 Author Corrections: (1) discrepancies between raw data and published data; (2) irrelevant dataset inadvertently included in Source Data for Fig. 3f and Extended Data Fig. 7. |
| `32504224` | 2020 *Protein & Cell* | Moshi Song & Guang-Hui Liu / Jing Qu | `37452701 & 40391739` (2024-01 & 2025-12) | TWO separate image corrections: (1) Supp. Fig. S1F Ki67 top image copied & pasted as bottom image; (2) Fig. S5D inaccurate image. (Also flagged for primer L1 in sweep_seq_2019_2020.) |
| `32371953` | 2020 *Nature Communications* | Moshi Song & Guang-Hui Liu / Jing Qu | `40000689` (2025-02) | Author Correction: Phospho-H3 (Ser10) EV image in Supp. Fig. 10g switched with another group. |
| `31642032` | 2019 *Protein & Cell* | Moshi Song & Guang-Hui Liu / Jing Qu | `40391743` (2025-08) | Correction: Fig. 1I PAX6 immunofluorescence images for DJ-1+/+ and DJ-1-/- swapped. |
| `30069858` | 2019 *Protein & Cell* | Moshi Song & Guang-Hui Liu / Jing Qu | `40156914` (2025-11) | Correction: Fig. 2C image in 200 nmol/L group inadvertently sourced from a different experimental group. |
| `29968158` | 2018 *Protein & Cell* | Moshi Song & Guang-Hui Liu / Jing Qu | `39977441` (2025-11) | Correction: Incorrect image in Fig. 2G (corrected 7 years post-publication). |

## 六、诚实洁净分母公示（`93 / 101` 篇开放 Excel 严格 CLEAN）

- **C66-A 康乐 (`10/12` CLEAN)**：含 *Nature* 2020 4VA 聚集信息素论文（`PMID 32788724`，`Fig. 1a/1c` 与 `1e/1g` 共享 50 ng/μL 剂量经正文核实合理）、*Nature Ecology & Evolution* 2023（`PMID 37156891`）、*PNAS* 2023、*Microbiome* 2023 等 10 篇。
- **C66-B1 宋默识 (`20/20` CLEAN)** & **C66-B2 黄仕强 (`7/7` CLEAN)**：所有非重叠开放 Excel 工作簿均未发现硬核 L1 数值造假（其中 `PMC11802746` 异种移植对照组共享按 0% FP 原则保守排除）。
- **C66-B3 刘光慧/曲静 (`22/23` CLEAN)**：涵盖 *Nature* 2023（`PMID 37907096`）、*Nature Aging* 2023/2024/2025/2026 ×6、*Nature Microbiology* 2025、*Nature Nanotechnology* 2022 等 22 篇严格 CLEAN。
- **C66-C1 李家洋/余泓 (`13/14` CLEAN)**：涵盖 *Nature* 2020（`PMID 32528176`）、*Nature* 2018（`PMC6784863`）、*Nature Biotechnology* 2020/2021 ×2、*Nature Plants* 2022、*Nature Communications* 2019/2024/2026 等 13 篇严格 CLEAN。
- **C66-C2 纯北京 CAS IGDB 独立 Ring-3 基线 (`21/25` CLEAN)**：曹晓风、高彩霞、韩方普、何康敏、贾顺姬、李磊、刘阳、鲁非、田烨、周俭民、周奕华、杜茁、李苗苗、李云海、凌宏清、刘志勇、陆平、肖军、郑树松、焦雨铃、钱文峰等 21 位 PI 均严格 CLEAN。
