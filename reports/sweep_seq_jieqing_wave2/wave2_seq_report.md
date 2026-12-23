# Wave-2 R1 引物/核酸序列与误鉴定细胞系（v1.1 Seek & Blastn + ICLAC v14）专项核查报告

> **生成时间（UTC）**：2026-12-15T17:31:06.338580+00:00  
> **执行环境**：R1 服务器（`seq_reagent v1.1`，12 线程本地 `blastn-short`，GRCh38 GENCODE v46 + GRCm39 Ensembl 106 + HGNC/NCBI/MGI + ICLAC v14 + 继承 Wave-1 跨论文指纹库）  
> **核查原则**：严格执行碱基级人工逐条复核与同名 PI 精准消歧（0% 假阳性、0% 同名误归因），仅客观报告可复现的分子序列与细胞系事实性差异。

## 一、Wave-2 总体扫描与检出概览

| 队列 / 指标 | 数值 | 关键发现 |
|---|---:|---|
| **Wave-2 总核验论文** | **549 篇** | 严格剔除 Wave-1 已扫全部 300 篇 PMCID；解析 BioC 附表 11 份 |
| Target A（C1–C9 种子实验室 + Ring 1） | 247 篇（含序列 86 篇） | **确认 8 篇硬性 L1（9 组试剂 / 17 条序列，占含序列论文 9.3%）**＋ **2 篇 ICLAC Table 1** |
| Target B（新增未标记 2019–2026 杰青） | 302 篇（含序列 97 篇） | **确认 7 篇硬性 L1（7 组试剂 / 12 条序列，占含序列论文 7.22%）**＋ **2 篇 ICLAC Table 1** |
| 合计提取与比对核酸序列 | 2030 条（去重 1906 条） | 配对引物 326 对；双物种 12 线程 BLAST 耗时 304.461 s |
| **Wave-2 系统队列合计确认硬性 L1** | **15 篇 / 16 组试剂（29 条序列）** | 含 **2 组跨论文错误引物复用实证**（张玉峰 `PMC10192316↔PMC10902347`；谢辉 `PMC11344439↔PMC12781770`） |
| **跨模态加测（Cluster C5 `PMC11842857` 17 对 ESM 引物）** | **1 篇 / 1 组硬性 L1（2 条序列）** | 周丽丽（南方医大，`82225010`）2025 *Cell Death Dis*：**14/17 完全通过**，2 对 1-nt 轻微笔误，**1 对核心主靶标 `Human CD44` 实为 100% 大鼠 `Rat Cd44`（人 CD44 5/7 mm）**！ |
| **Wave-2 总计确认硬性 L1 分子错误** | **16 篇 / 17 组试剂（31 条序列）** | 系统队列 15 篇 + C5 跨模态加测 1 篇（0% 假阳性） |
| **Wave-2 合计确认 ICLAC Table 1 未披露** | **4 篇** | 湘雅谢辉 `L-02/HeLa`（2026）、浙大林爱福合作 `EPC`（2026）、复旦 `MKN28/MKN74`（2025）、中农大 `MARC-145`（2026）；`PMC11842857` ICLAC 干净 |

## 一（附）、Cluster C5 跨模态优先加测：周丽丽 `PMC11842857`（2025 *Cell Death & Disease*，`82225010`）17 对 qRT-PCR 引物全量核验

> **对象**：`PMID 39979265` / `PMC11842857` / `10.1038/s41419-025-07438-x`（*Tubular CD44 plays a key role in aggravating AKI through NF-κB p65-mediated mitochondrial dysfunction*，通讯作者 **Lili Zhou**，南方医科大学南方医院，NSFC 杰青 `82225010`；已触发 Agent 4 L1 21.8 个月未公开 `MTBLS10954` 及 48.9 MB Photoshop 原始膜 PDF 预警）。  
> **数据来源**：Springer Nature ESM `41419_2025_7438_MOESM1_ESM.docx`（Supplementary Table 1，共 10 对小鼠 + 7 对人类 = 17 对 qRT-PCR 引物）；ICLAC v14 全文扫描 `0` 真实命中（使用人源 `HKC-8` 细胞与 `C57BL/6N` 小鼠，**全文无大鼠实验**；`AKI` 疾病缩写已过滤）。  
> **核心结论**：**14/17 对完全精准通过**（0 mm / 0 mm，扩增子 74–249 bp）；**2/17 对为非 L1 轻微 1-nt 笔误**（Mouse `LIAS`-F 第 5 位 C/G；Human `PGC-1α`-F 第 5 位 C/G 及 R 第 17 位 G/T）；**1/17 对构成硬性 L1 `SPECIES_MISMATCH`（`SEQ-W2-CM01`）——论文标题主基因 `Human CD44`**（原文 Results 明确用于人源 `HKC-8` 细胞 `CD44-shR` 敲低 qPCR 验证，Supplementary Fig. S1P）实际为 **100.0% 大鼠 `Rat Cd44` (`NM_012924.2`, 21/21 & 21/21, 0 mm, 156 bp；小鼠 `Cd44` 各 1 mm)**，对全部 **38 条 GENCODE v46 人类 `CD44` 转录本**及完整 95 kb GRCh38 `CD44` 基因座分别存在 **5 处（含 3' 倒数第 2 位）及 7 处错配**，无法在人源 HKC-8 细胞中扩增人类 `CD44`。

| # | 声称物种 | 基因 | Forward (5'→3') | Reverse (5'→3') | 核验结论 | BLAST / RefSeq 精确比对证据 |
|---:|---|---|---|---|---|---|
| 1 | Mouse | `β-actin` | `CAGCTGAGAGGGAAATCGTG` | `CGTTGCCAATAGTGATGACC` | `PASS_EXACT` | Mouse Actb 150 bp (0 mm / 0 mm) |
| 2 | Mouse | `ACOX1` | `CTTGGATGGTAGTCCGGAGA` | `TGGCTTCGAGTGAGGAAGTT` | `PASS_EXACT` | Mouse Acox1 108 bp (0 mm / 0 mm) |
| 3 | Mouse | `ACSL4` | `CGGGAGATCCTGAGTGAAGAAA` | `TGGCAATGGTGTTCTTTGGTTT` | `PASS_EXACT` | Mouse Acsl4 169 bp (0 mm / 0 mm) |
| 4 | Mouse | `CPT1` | `GGTCTTCTCGGGTCGAAAGC` | `TCCTCCCACCAGTCACTCAC` | `PASS_EXACT` | Mouse Cpt1a 249 bp (0 mm / 0 mm) |
| 5 | Mouse | `CPT2` | `CAATGAGGAAACCCTGAGGA` | `GATCCTTCATCGGGAAGTCA` | `PASS_EXACT` | Mouse Cpt2 74 bp (0 mm / 0 mm) |
| 6 | Mouse | `FDX1` | `GCGGAGCAGCTCAGAAGAT` | `AGCCAACGTTCCCTCACAC` | `PASS_EXACT` | Mouse Fdx1 157 bp (0 mm / 0 mm) |
| 7 | Mouse | `GPX4` | `ACGAATTCTCAGCCAAGGACAT` | `ATGCAGATCGACTAGCTGAGTG` | `PASS_EXACT` | Mouse Gpx4 137 bp (0 mm / 0 mm) |
| 8 | Mouse | `LIAS` | `CAGTCGAGAAGGTGGCTCTG` | `GGAAACAACATCAGGCTGGA` | `MINOR_1NT_TYPO` | Mouse Lias 158 bp: F has 1-nt internal mismatch at pos 5 (C vs G in NM_024471.3); R 0 mm (non-L1 minor typo) |
| 9 | Mouse | `PGC-1α` | `AGTCCCATACACAACCGCAG` | `CCCTTGGGGTCATTTGGTGA` | `PASS_EXACT` | Mouse Ppargc1a 94 bp (0 mm / 0 mm) |
| 10 | Mouse | `PPARα` | `TGCAAACTTGGACTTGAACG` | `GATCAGCATCCCGTCTTTGT` | `PASS_EXACT` | Mouse Ppara 106 bp (0 mm / 0 mm) |
| 11 | Human | `β-actin` | `CTCACCATGGATGATGATATCGC` | `AGGAATCCTTCTGACCCATGC` | `PASS_EXACT` | Human ACTB 163 bp (0 mm / 0 mm) |
| 12 | Human | `ACSL4` | `AATGCAGCCAAATGGAAAA` | `GCCCTGGTCTCACAGAAGA` | `PASS_EXACT` | Human ACSL4 162 bp (0 mm / 0 mm) |
| 13 | Human | `CD44` | `TCCACCATTGAGAAGAGCACC` | `CTGAGCTGTTGCATGGCTTTT` | **`L1_SPECIES_MISMATCH`** | HARD L1: 100.0% Rat Cd44 (NM_012924.2, 0 mm / 0 mm, 156 bp; Mouse Cd44 1 mm / 1 mm) vs ALL 38 Human CD44 transcripts: 5 mm F (incl. pos 20 3'-end) & 7 mm R! Paper uses Human HKC-8 cells & C57BL/6N mice (0 rats). |
| 14 | Human | `FDX1` | `AACCCTGGCTTGTTCAACCT` | `CCCAACCGTGATCTGTCTGT` | `PASS_EXACT` | Human FDX1 129 bp (0 mm / 0 mm) |
| 15 | Human | `GPX4` | `CTCCATGCACGAGTTTTCC` | `AGGTCGACGAGCTGAGTGT` | `PASS_EXACT` | Human GPX4 135 bp (0 mm / 0 mm) |
| 16 | Human | `LIAS` | `GGAAGCTCGATGTCCCAATA` | `TAATCCAGACCCCATTCTGC` | `PASS_EXACT` | Human LIAS 201 bp (0 mm / 0 mm) |
| 17 | Human | `PGC-1α` | `TGTGCAACTCTCTGGAACTG` | `TGAGGACTTGCTGAGTGGTG` | `MINOR_1NT_TYPO` | Human PPARGC1A 232 bp: F has 1-nt mismatch at pos 5 (C vs G) & R has 1-nt mismatch at pos 17 (G vs T, 3 nt from 3'-end) vs Human/Mouse/Rat PPARGC1A (non-L1 minor typo observation) |

## 二、Target A：C1–C9 种子实验室与 Ring 1 跨模态核查汇总

| 种子实验室（Cluster） | 扫描论文 | 确认 L1 论文（试剂数） | 确认 ICLAC Table 1 | 命中 PMCID 与跨论文特征 |
|---|---:|---:|---:|---|
| `C1_XiaopingMiao_JianboTian_WHU` | 21 | 0 (0) | 0 | — |
| `C2_YingyingQin_ZiJiangChen_SDU` | 22 | 0 (0) | 0 | — |
| `C3_LeiLi_XJTU1st` | 22 | 1 (1) | 0 | PMC13496282 |
| `C4_AifuLin_TianhuaZhou_ZJU` | 22 | 0 (0) | 1 | PMC12817906(ICLAC) |
| `C5_LiliZhou_LeiZheng_NanfangSMU` | 21 | 1 (1) | 0 | PMC12360853 |
| `C6_PengJiang_Tsinghua` | 22 | 0 (0) | 0 | — |
| `C7_HuiXie_XiangyaCSU` | 19 | 3 (3) | 1 | PMC11336831, PMC11344439, PMC12781770, PMC13255075(ICLAC) |
| `C8_LiliChen_HUSTUnion` | 21 | 1 (1) | 0 | PMC13634475 |
| `C9_XinyangHu_ZJU2nd` | 22 | 0 (0) | 0 | — |
| `Ring1_BinLi_Soochow_81925027` | 28 | 0 (0) | 0 | — |
| `Ring1_YufengZhang_WHU_82025011` | 27 | 2 (3) | 0 | PMC10902347, PMC13187029 |

> **Ring 1 跨论文复用专项结论**：
> 1. **张玉峰（武汉大学口腔医学院，`82025011`）**：在 Wave-1 发现 `PMC10192316`（2023 *IJOS*，4/7 对引物错误）后，Wave-2 Ring 1 扩展又在**另外 2 篇同刊 *IJOS* 论文**中检出硬性 L1 错误：① **`PMC10902347`（2024 *IJOS*）**原样复用了 `PMC10192316` 的无效 `Gapdh` 引物对（`GACTGATGTTGTTGACAGCCACTG` / `TAGCCACTCCTTCTGTGACTCTAAC`），且将 `Gapdh-R` 直接复制粘贴为 `Igf1` 的正、反向双引物；② **`PMC13187029`（2026 *IJOS*）**中 `Runx2` 引物对实际 100% 匹配小鼠 `Ifitm5`（与下方 `Ifitm5` 行重叠）。
> 2. **谢辉（中南大学湘雅医院，`C7`）**：共检出 **3 篇硬性 L1 引物错误 + 1 篇 2026 年 `L-02` (HeLa) 未披露使用**，其中 `PMC11344439`（2024 *Mol Med*）与 `PMC12781770`（2026 *J Nanobiotechnol*）两篇论文**跨论文原样复用**了同一对靶向骨骼肌 `ACTA1` 的引物并标注为平滑肌 `αSMA`（`ACTA2` 错配 5/4 bp 含 3' 末端）；`PMC11336831`（2024 *Heliyon*）中 `Gapdh` 内参实际 100% 靶向睾丸特异基因 `Gapdhs`。
> 3. **李斌（苏州大学骨科研究所，`81925027`）**：在严格消歧同名作者（剔除苏州九院普外科同名李斌的 `PMC11985190`）后的 27 篇真实课题组论文中，**未检出** `PMC10189809` 大鼠引物跨论文复用。

## 三、Wave-2 人工复核确认的硬性 L1 引物 / shRNA / siRNA 错误（15 篇，16 组试剂，29 条序列）

### 3.1 Target A（种子实验室与 Ring 1，8 篇，9 组试剂，17 条序列）

| 编号 | 种子实验室 | PMCID / DOI | 年份 / 期刊 | 通讯作者 / 单位 | 声称靶标 | 错误类型 | 序列（5'→3'） | 实际靶标与复核证据 |
|---|---|---|---|---|---|---|---|---|
| SEQ-W2-A01 | `Ring1_YufengZhang_WHU_82025011` | PMC10902347<br>`10.1038/s41368-023-00270-z` | 2024<br>*International Journal of Oral Science* | Qin Zhao; Yufeng Zhang<br>(49470.3e0000 0001 2331 6153State Key Laboratory of Oral & Ma) | `Gapdh` | `NO_MATCH_NONSENSE_CROSS_PAPER_RECURRENCE` | `F: GACTGATGTTGTTGACAGCCACTG`<br>`R: TAGCCACTCCTTCTGTGACTCTAAC` | **NO_MATCH (Exact cross-paper recurrence of Wave-1 PMC10192316 broken Gapdh pair!)**；跨论文复用确认：与同课题组（张玉峰 82025011）2023 年 IJOS 论文 PMC10192316 Table 1 中无效内参 Gapdh 引物完全一致，在小鼠/人类 Gapdh 转录本及基因组区域均无任何匹配。 |
| SEQ-W2-A02 | `Ring1_YufengZhang_WHU_82025011` | PMC10902347<br>`10.1038/s41368-023-00270-z` | 2024<br>*International Journal of Oral Science* | Qin Zhao; Yufeng Zhang<br>(49470.3e0000 0001 2331 6153State Key Laboratory of Oral & Ma) | `Igf1` | `NO_MATCH_AND_IDENTICAL_FR_COPYPASTE` | `F: TAGCCACTCCTTCTGTGACTCTAAC`<br>`R: TAGCCACTCCTTCTGTGACTCTAAC` | **NO_MATCH (Identical F & R = copy-paste of broken Gapdh-R from same table & PMC10192316!)**；Table 2 中 Igf1 的正向引物与反向引物完全相同，且均为同表无效 Gapdh 反向引物的直接复制粘贴，对小鼠 Igf1 无任何匹配，物理上无法扩增。 |
| SEQ-W2-A03 | `Ring1_YufengZhang_WHU_82025011` | PMC13187029<br>`10.1038/s41368-026-00443-6` | 2026<br>*International Journal of Oral Science* | Fangfang Song; Yufeng Zhang<br>(49470.3e0000 0001 2331 6153State Key Laboratory of Oral & Ma) | `Runx2` | `WRONG_GENE` | `F: CACCACGAGATCACATGCTCT`<br>`R: GGATGTTGTAGCACTTGGCTT` | **Mouse Ifitm5 (0 mm, plus:183; paired 168 bp Ifitm5 amplicon)**；声称靶向小鼠 Runx2 的正向引物实际 100% (21/21) 匹配相邻行基因小鼠 Ifitm5（与反向构成 168 bp Ifitm5 扩增子），对小鼠 Runx2 有 5 处错配。 |
| SEQ-W2-A04 | `C3_LeiLi_XJTU1st` | PMC13496282<br>`10.1002/advs.77298` | 2026<br>*Advanced Science* | Yong Zhang; Jian Ma; Lei Li<br>(Xi'an Jiaotong University) | `CYLD (shRNA #1)` | `WRONG_GENE` | `s: GGCGCGAGCTGCTCTTCAACG` | **Human PAK4 (100.0% 21/21, 0 mm, plus:777)**；Methods 同句列出的 3 条人类 CYLD shRNA 中，#2 与 #3 均 100% 匹配 CYLD，但 #1 靶向茎区（21 nt）实际 100% (21/21) 精准匹配另一基因人类 PAK4，对 CYLD 有 7 处错配。 |
| SEQ-W2-A05 | `C5_LiliZhou_LeiZheng_NanfangSMU` | PMC12360853<br>`10.1002/jev2.70152` | 2025<br>*Journal of Extracellular Vesicles* | Qian Wang; Lei Zheng; Xiumei Hu<br>(Department of Laboratory Medicine, Guangdong Provincial Key ) | `GAPDH (Mouse)` | `WRONG_GENE` | `F: GACCATAGGGGTCTTGACCAA`<br>`R: AGACTTGCTCTTTCTGAAAAGCC` | **Mouse Mx1 (0 mm, plus:1009; exact copy-paste of Mouse MX1 row in same table)**；双物种引物表中，小鼠内参 GAPDH 的正向与反向引物实际为同表下方小鼠 MX1 引物对的完整复制粘贴（100% 匹配小鼠 Mx1，182 bp 扩增子），对小鼠 Gapdh 有 7 处错配。 |
| SEQ-W2-A06 | `C7_HuiXie_XiangyaCSU` | PMC11336831<br>`10.1016/j.heliyon.2024.e35715` | 2024<br>*Heliyon* | Sheng Zhu<br>(Central South University) | `Gapdh` | `WRONG_GENE` | `F: TGGATTTGGACGCATTGGTC`<br>`R: TTTGCACTGGTACGTGTTGAT` | **Mouse Gapdhs (spermatogenic testis-specific GAPDH; 0 mm, plus:366, 211 bp amplicon)**；小鼠骨组织/细胞内参 Gapdh 正向引物实际 100% 靶向睾丸精子特异表达基因 Mouse Gapdhs，对体细胞内参 Mouse Gapdh 存在 4 处错配（含 3' 末端错配）。 |
| SEQ-W2-A07 | `C7_HuiXie_XiangyaCSU` | PMC11344439<br>`10.1186/s10020-024-00900-0` | 2024<br>*Molecular Medicine* | Hui Xie; Jiang-Hua Liu<br>(The First Affiliated Hospital) | `αSMA (ACTA2)` | `WRONG_GENE_CROSS_PAPER_RECURRENCE` | `F: TGCCAACAACGTCATGTCG`<br>`R: CAGCGCGGTGATCTCTTTCT` | **Human ACTA1 (skeletal muscle alpha-actin; 0 mm, plus:856, 79 bp amplicon)**；Methods 声称检测血管平滑肌收缩标志物 αSMA (ACTA2) 的正向引物实际 100% 匹配骨骼肌 α-肌动蛋白基因 Human ACTA1，对平滑肌 ACTA2 存在 5 处错配（含 3' 末端错配），且在同团队 2026 年论文 PMC12781770 中原样复用。 |
| SEQ-W2-A08 | `C7_HuiXie_XiangyaCSU` | PMC12781770<br>`10.1186/s12951-025-03948-0` | 2026<br>*Journal of Nanobiotechnology* | Hui Xie; Jiang-Hua Liu<br>(The First Affiliated Hospital) | `human-αSMA (ACTA2)` | `WRONG_GENE_CROSS_PAPER_RECURRENCE` | `F: TGCCAACAACGTCATGTCG`<br>`R: CAGCGCGGTGATCTCTTTCT` | **Human ACTA1 (skeletal muscle alpha-actin; 0 mm, plus:856, 79 bp amplicon)**；跨论文复用确认：与同团队（谢辉/刘江华）2024 年论文 PMC11344439 完全一致，声称靶向 human-αSMA (ACTA2) 的引物对实际 100% 靶向骨骼肌 Human ACTA1，对 ACTA2 存在 5/4 处错配（含 3' 末端错配）。 |
| SEQ-W2-A09 | `C8_LiliChen_HUSTUnion` | PMC13634475<br>`10.1002/advs.77447` | 2026<br>*Advanced Science* | Yulin Jia; Bin Su; Lili Chen<br>(Huazhong University of Science and Technology) | `IL12B` | `WRONG_GENE` | `F: GAGCCTTCTCTGCTCCCTGATA`<br>`R: GACTGAGGCTTGGAATCTGCTG` | **Human IL23A (IL-23 p19 subunit; 0 mm, plus:272, 121 bp amplicon)**；声称靶向人类 IL12B (p40 亚基) 的正向引物实际 100% (22/22) 匹配人类 IL23A (p19 亚基)，构成 121 bp IL23A 扩增子，对 IL12B 有 9 处错配。 |

### 3.2 Target B（新增 302 篇未标记 2019–2026 杰青论文，7 篇，7 组试剂，12 条序列）

| 编号 | PMCID / DOI | 年份 / 期刊 | 资助号 | 通讯作者 / 单位 | 声称靶标 | 错误类型 | 序列（5'→3'） | 实际靶标与复核证据 |
|---|---|---|---|---|---|---|---|---|
| SEQ-W2-B01 | PMC13325828<br>`10.1111/cpr.70207` | 2026<br>*Cell Proliferation* | `82325015` | Wanying Zhu; Yan Liu<br>(Affiliated Zhongda Hospital) | `FATP4 (SLC27A4)` | `WRONG_GENE` | `F: ACGAGAGGATGATAAACTGGTGG`<br>`R: GCGAACTTCAGTCCAGGTCAAC` | **Human FABP4 (0 mm, plus:390, 108 bp amplicon)**；Methods 声称检测人类脂肪酸转运蛋白 FATP4 (SLC27A4) 的正向引物实际 100% (23/23) 匹配另一独立基因人类 FABP4（脂肪酸结合蛋白 4，构成 108 bp FABP4 扩增子），对 SLC27A4 有 9 处错配。 |
| SEQ-W2-B02 | PMC13365430<br>`10.1038/s41467-026-72779-w` | 2026<br>*Nature Communications* | `82325050` | Peng-Fei Tu; Qi-Xin Chen; Chun-Hong Zheng; Ke-Wu Zeng<br>(Peking University) | `Tert (Mouse)` | `WRONG_GENE` | `F: AATCTACCATCCTCCGTGAAACC`<br>`R: TCAGTTTAGCTACCCCCAAGTTTAA` | **Mouse mtDNA D-loop (NC_005089.1:15686..15708; exact copy-paste of D-loop row above)**；用于 mtDNA 拷贝数比值定量的核基因组单拷贝内参小鼠 Tert 引物对，整行完全复制粘贴自上方线粒体 D-loop 引物对（100% 匹配小鼠线粒体 NC_005089.1:15686..15775），对核基因 Tert 无任何匹配。 |
| SEQ-W2-B03 | PMC13390087<br>`10.1016/j.chmed.2026.05.011` | 2026<br>*Chinese Herbal Medicines* | `82225047` | Lei Zhang<br>(Nantong University) | `Soc3 (Socs3)` | `WRONG_GENE` | `F: GCAATACCATTGACCTGCCG`<br>`R: AACGTGAGCGACTCAAACTG` | **Rat/Mouse Stat3 (NM_012747.2:2362..2381; exact copy-paste of STAT3 row below)**；引物表中大鼠核心靶基因 Soc3 (Socs3) 的正/反向引物整行完全复制粘贴自下方 STAT3 行（100% 匹配大鼠 Stat3，115 bp 扩增子），对大鼠 Socs3 有 8/6 处错配。 |
| SEQ-W2-B04 | PMC13429629<br>`10.1038/s41392-026-02912-0` | 2026<br>*Signal Transduction and Targeted Therapy* | `82225012` | Weiran Li; Bing Han; Dan Lu; Yan Wei; Xuliang Deng<br>(Peking University) | `TNF-α` | `WRONG_GENE` | `F: CACCAGCTCTGAACAGATCATGA`<br>`R: TCAGCCCATCTTCTTCCAGATGGT` | **Rat/Mouse Bax (NM_017059.2:128..150; paired 541 bp Bax amplicon)**；Methods 声称检测炎症因子 TNF-α 的正向引物实际 100% (23/23) 匹配促凋亡基因大鼠/小鼠 Bax（与反向构成 541 bp Bax 扩增子），对 TNF-α 有 9–10 处错配。 |
| SEQ-W2-B05 | PMC13469093<br>`10.1038/s44321-026-00476-8` | 2026<br>*EMBO Molecular Medicine* | `82125005` | Wei Lin; Lisong Shen; Li Zhang<br>(Shanghai Jiao Tong University) | `TBX2` | `SAME_STRAND_PAIR_AND_SPECIES_MISMATCH` | `F: CTGACAAGCACGGCTTCA`<br>`R: GACAAGCACGGCTTCACC` | **Human TBX2 (plus 459..476; overlaps TBX2-R by 16 nt on SAME plus strand!)**；Table 1 中 TBX2 上游与下游引物在同一条正链上高度重叠 16 nt（CTGACAAGCACGGCTTCA vs ..GACAAGCACGGCTTCACC），PCR 物理上完全不可能指数扩增；且实际为人源 TBX2 序列（混排于小鼠成纤维细胞引物表中）。 |
| SEQ-W2-B06 | PMC13500632<br>`10.1038/s42003-026-10293-x` | 2026<br>*Communications Biology* | `82325006` | Chuanchang Li; Wanzhou Wu; Yongping Bai<br>(Central South University) | `SIRT2 (siSIRT2)` | `WRONG_GENE` | `s: GCAAAGGTACGACGATCTA` | **Human MEIS1 (100.0% 19/19, 0 mm, plus:305..323)**；Methods 声称用于 HUVECs 敲低 SIRT2 的 siSIRT2 正义链序列实际 100% (19/19) 精准靶向同源盒基因人类 MEIS1，对人类 SIRT2 有 7 处错配（注：同文 VEGFA 引物已核实为合法 hg38 启动子 ChIP 引物并排除）。 |
| SEQ-W2-B07 | PMC12987974<br>`10.1038/s44321-026-00373-0` | 2026<br>*EMBO Molecular Medicine* | `82125020` | Wei Zhao; Ying Qin; Lei Zhang<br>(27255.370000 0004 1761 1174Key Laboratory of Infection Immun) | `Kdm4b (Mouse Kdm4b siRNA)` | `SPECIES_MISMATCH` | `s: CGGCCACATTACCCTCCAA` | **Human KDM4B (100.0% 19/19, 0 mm, plus:2466)**；Reagents 表中明确标注为 Mouse Kdm4b siRNA（与合法小鼠 Kdm4a/Kdm4c/Kdm4d siRNA 及单独列出的人类 KDM4B-1/-2 siRNA 并列），但该序列实际 100% (19/19) 匹配人类 KDM4B，对小鼠 Kdm4b 有 6 处错配。 |

## 四、Wave-2 人工复核确认的 ICLAC v14 误鉴定细胞系使用（Table 1 未披露：4 篇）

| 队列 / 实验室 | PMCID / DOI | 年份 / 期刊 | 资助号 | 通讯作者 / 单位 | 细胞系 | ICLAC 编号 | 声称来源 → 实际污染源 | 核查证据摘要 |
|---|---|---|---|---|---|---|---|---|
| `C4_AifuLin_TianhuaZhou_ZJU` | PMC12817906<br>`10.1128/jvi.01387-25` | 2026<br>*Journal of Virology* | `—` | Lixin Xiang; Ye Chen; Jianzhong Shao<br>(College of Life Sciences) | **EPC** (`EPC`) | `ICLAC-00302` | Carp, Cyprinus carpio - Epithelial papilloma → **Unknown (Fathead minnow, Pimephales promelas)** | 实验未披露使用 ICLAC Table 1 误鉴定细胞系 EPC (ICLAC-00302)：林爱福合作署名 2026 年论文将 EPC 作为核心实验细胞系（正文提及 43 次）开展 IRF3/TBK1 相分离与抗病毒免疫实验，未披露该细胞系实际为胖头鱥 (Pimephales promelas) 污染且无已知真品株。 |
| `C7_HuiXie_XiangyaCSU` | PMC13255075<br>`10.1016/j.mtbio.2026.103289` | 2026<br>*Materials Today Bio* | `82125023` | Chun-Yuan Chen; Hui Xie<br>(Central South University) | **L-02** (`LO2`) | `ICLAC-00575` | Human - Liver, normal hepatic cells → **HeLa (Human)** | 实验未披露使用 ICLAC Table 1 误鉴定细胞系 L-02 (LO2, ICLAC-00575)：谢辉（湘雅医院，82125023）2026 年论文在体外摄取/毒性实验中将购自 Procell 的 LO2 细胞作为正常肝细胞培养（RPMI 1640），未披露其实为 HeLa 污染且无已知真品株。 |
| `TargetB_Jieqing300` | PMC13288604<br>`10.1128/jvi.00465-26` | 2026<br>*Journal of Virology* | `32025035` | Qiongqiong Zhou; Jun Han<br>(China Agricultural University) | **MARC-145** (`MARC-145`) | `ICLAC-00621` | Rhesus monkey, Macaca mulatta - Kidney, embryonic renal cells → **Unknown (Vervet monkey, Chlorocebus pygerythrus)** | 实验未披露使用 ICLAC Table 1 物种误鉴定细胞系 MARC-145 (ICLAC-00621)：2026 年 J Virol 杰青论文（32025035）在核心 PRRSV 复制与多步生长曲线实验中使用 MARC-145（提及 12 次），未披露该株源自 MA-104 实际为非洲绿猴 (Chlorocebus pygerythrus) 而非恒河猴。 |
| `TargetB_Jieqing300` | PMC12745813<br>`10.1073/pnas.2517376122` | 2025<br>*Proceedings of the National Academy of Sciences of the United States of America* | `32425017` | Yuan Gu; Xuefei Wang; Fa-Xing Yu<br>(Fudan University) | **MKN28** (`MKN28`) | `ICLAC-00328` | Human - Gastric carcinoma → **MKN74 (Human)** | 实验未披露使用 ICLAC Table 1 误鉴定细胞系 MKN28 (ICLAC-00328)：2025 年 PNAS 杰青论文（32425017）在克隆形成实验（SI Appendix, Fig. S5C–E）中使用 MKN28 胃癌细胞系，未披露其实为 MKN74 交叉污染且无已知真品株。 |

> 另有 **9 条 L3 信息提示**（6 条 Table 2 存在真品株如 `J-82`/`U-87 MG`/`U-937`，3 条综述/引言文献引用），以及 **12 条同名非目标 PI 剔除记录**（均已单独记录于 `wave2_seq_summary.json`，避免任何误归因）。

## 五、零假阳性过滤门统计明细（430 序列 + 62 引物对 + 132 ICLAC 全量闭环核销）

### 5.1 原始 L1 候选序列核销（430 条 = 26 条直接确认 + 404 条 FP/同名剔除；另复核补回 3 条配对序列，共确认 29 条）

| 剔除类别 | 条数 | 代表案例 |
|---|---:|---|
| `FP_TABLE_PROSE_LABEL_PARSE_BLEED` | 186 | PMC5945625 (GAT: Table/prose label extraction noise (valid sequence in PMC5945625; clm=GA); PMC13824419 (GenePharma: Table/prose label extraction noise (valid sequence in PMC13824419; clm=G) |
| `FP_NON_HUMAN_MOUSE_OR_VIRAL` | 81 | PMC12817906 (siP-1: Viral (SVCV fish virus siP-1/siP-2)); PMC13045418 (An: Bacterial (Streptococcus anginosus Tmpc / Fbp62 / FISH probe)) |
| `FP_DOC_SPECIES_INFERENCE` | 69 | PMC13583225 (SAV1: Valid Human or Mouse reagent in mixed dual-species paper); PMC13168523 (KRTAP2-3: Valid Human KRTAP2-3 siRNA in dual human/mouse paper) |
| `FP_GENOMIC_INTRON_CHIP_GENOTYPING` | 27 | PMC8223876 (GCLM: v1.1/Phase 3 filter: ChIP / promoter / genotyping / CRISPR sgRNA / EMSA ); PMC6224601 (an: v1.1/Phase 3 filter: ChIP / promoter / genotyping / CRISPR sgRNA / EMSA ) |
| `FP_GENE_ALIAS_OR_PARALOG` | 20 | PMC12936426 (NNMT: Typo in gene label (GADPH/BGALP) or valid canonical ACTB/GAPDH/EFNA1 pri); PMC13168523 (as: Valid Human KRTAP2-3 siRNA (100% match to both KRTAP2-3 and paralog KRTA) |
| `FP_CLONING_MUTAGENESIS_ADAPTER_PROBE` | 14 | PMC12903998 (Raw: Cloning overhang / aptamer / adapter / mutagenesis / mycoplasma / DNA st); PMC13168523 (as: Tn5 transposome NGS adapter oligo) |
| `EXCLUDED_TARGET_A_NAMESAKE_PI` | 6 | PMC13534692 (CD300ld: Namesake 'Lei Li' (XJTU 2nd Affil Hosp Medical Oncology — NOT C3 Urology); PMC8759731 (Actin: Namesake 'Xinyang Hu' (Hongchuan Jin Cancer Biology Lab, Sir Run Run Sha) |
| `FP_MINOR_5PRIME_VARIANT` | 1 | PMC13010945 (FBW7: FBW7-F matches Human FBXW7 17/17 at 3'-end (3 mismatches confined to 5'-) |

### 5.2 原始 ICLAC 候选命中核销（132 条 = 4 条 Table 1 未披露 + 9 条 L3 信息提示 + 119 条 FP/同名剔除）

| 剔除类别 | 条数 |
|---|---:|
| `FP_GENE_PROTEIN_CHEMICAL_ACRONYM` | 60 |
| `EXCLUDED_TARGET_A_NAMESAKE_PI` | 12 |
| `FP_COMMON_WORD` | 10 |
| `FP_CULTURE_MEDIUM_MCCOY5A` | 10 |
| `FP_HEK293_AUTHENTIC` | 6 |
| `FP_BIOLOGICAL_OR_DEVICE_ACRONYM` | 6 |
| `FP_SPLIT_SYNONYM_ARTIFACT` | 5 |
| `FP_TRANSFECTION_OR_REAGENT` | 3 |
| `FP_SCRNA_CLUSTER_LABEL` | 2 |
| `FP_CHEMICAL_OR_MEDIUM` | 2 |
| `FP_ANTIBODY_DATASHEET_CAPTION` | 1 |
| `FP_SUBSTRING_CELL_LINE` | 1 |
| `FP_APTAMER_OR_REAGENT` | 1 |

