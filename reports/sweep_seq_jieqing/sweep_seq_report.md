# Wave-1 NSFC 杰青论文引物/核酸序列与误鉴定细胞系（Seek & Blastn + ICLAC v14）核查报告

> **生成时间（UTC）**：2026-12-15T16:42:39.687289+00:00  
> **执行环境**：R1 服务器（16 线程本地 `blastn-short`，GRCh38 GENCODE v46 + GRCm39 Ensembl 106 + HGNC/NCBI/MGI 别名库 + ICLAC v14）  
> **核查声明**：本报告仅客观记录可独立复现的核酸序列比对与细胞系登记表事实性差异，所有条目均经原始 JATS XML / BioC 附表与碱基级比对人工逐条复核，严格执行零假阳性（0% FP）准入标准，不作任何主观动机推断。

## 一、总体扫描与检出概览

| 指标 | 数值 | 说明 |
|---|---:|---|
| 下载 PMC OA 全文 XML | 300 篇 | NSFC 生命科学部（31525*–32525*）与医学部（81925*–82525*） |
| 严格核验杰青资助论文 | **259 篇** | 剔除 41 篇非资助号数字巧合；医学部 144 篇，生命科学部 115 篇 |
| 解析 BioC 附表文件 | 26 份（12 篇） | 提取附表核酸序列 236 条 |
| 检出含核酸序列论文 | 87 篇 | 共提取 1106 条序列（去重 1078 条），配对引物 167 对 |
| **人工复核确认 L1 序列硬错误** | **7 篇 / 12 组试剂（23 条序列）** | 占含序列论文 **8.05%**（错靶基因 / 种属错配 / 无效序列） |
| **人工复核确认 L1 单碱基插入笔误** | **2 篇 / 2 条 siRNA** | 明确单列子级（`L1_TYPO_INDEL`），与硬性错靶/种属错误区分 |
| **人工复核确认 ICLAC Table 1 未披露误用** | **3 篇** | 占 259 篇 **1.16%**（L-02/HeLa 1 篇；EPC/胖头鱥 2 篇） |
| ICLAC L3 信息提示（非 Table 1 原创误用） | 2 篇 | 综述引用 SMMC-7721 1 篇；Table 2 有真品株 U-937 1 篇 |
| 跨论文错误引物复用（L2 指纹库） | **0 例** | 43 条跨论文相同序列经逐条复核均为合法通用引物/阴性对照/接头 |
| R1 运行耗时 | 468.3 s | 双物种 16 线程 BLAST 共 148.012 s |

## 二、人工复核确认的 L1 引物 / shRNA / siRNA 分子序列异常（9 篇，14 组试剂，25 条序列）

### 2.1 硬性 L1 分子错误（7 篇，12 组试剂，23 条序列）

| 编号 | PMCID / DOI | 年份 / 期刊 | 资助号 / 学部 | 通讯作者 / 单位 | 声称靶标（物种） | 异常类型 | 序列（5'→3'） | 实际比对靶标与复核证据 |
|---|---|---|---|---|---|---|---|---|
| SEQ-W1-001 | PMC10192316<br>`10.1038/s41368-023-00225-4` | 2023<br>*International Journal of Oral Science* | `82025011`<br>(Medicine) | Yufeng Zhang<br>(0001 2331 6153The State Key Laboratory Breeding Base of Basi) | `Runx2`<br>(Mouse) | `WRONG_GENE_AND_DIVERGENT_PAIR` | `F: CACCACGCTCTTCTGTCTACTGAA`<br>`R: TGCCACAAGCAGGAATGAG` | **Mouse Tnf (ENSMUST00000167924)**；Table 1 声称靶向小鼠 Runx2 的正向引物实际 100% (24/24) 匹配小鼠 Tnf（与反向引物同靶向 Tnf 且呈 -5 bp 反向发散排布），对 Runx2 无任何匹配。 |
| SEQ-W1-002 | PMC10192316<br>`10.1038/s41368-023-00225-4` | 2023<br>*International Journal of Oral Science* | `82025011`<br>(Medicine) | Yufeng Zhang<br>(0001 2331 6153The State Key Laboratory Breeding Base of Basi) | `Col1`<br>(Mouse) | `WRONG_GENE_AND_SPECIES_MISMATCH` | `F: CCTCCTCAGCTCACCTTCTC`<br>`R: GTTGGGAGCCCAAATAGAAA` | **Human SP7 / Osterix (ENST00000303846.3)**；Table 1 声称靶向小鼠 Col1 的正向引物实际 100% (20/20) 匹配人类 SP7 (Osterix)，与反向引物构成 148 bp 人类 SP7 扩增子，对小鼠 Col1a1/Col1a2 及小鼠 Sp7 均无匹配。 |
| SEQ-W1-003 | PMC10192316<br>`10.1038/s41368-023-00225-4` | 2023<br>*International Journal of Oral Science* | `82025011`<br>(Medicine) | Yufeng Zhang<br>(0001 2331 6153The State Key Laboratory Breeding Base of Basi) | `Alp`<br>(Mouse) | `WRONG_GENE_AND_NO_MATCH` | `F: CCTTGAGTCCTTGCGCGGCA`<br>`R: TTGGCCCTCCTCCTCCAGCC` | **NO_MATCH (best >=4 mm transcriptome; 6 mm on Mouse Alpl genomic locus)**；Table 1 声称靶向小鼠 Alp (Alpl) 的正向引物在小鼠 Alpl 转录本及 64.6 kb 基因组区域均无有效匹配（最佳 6 处错配），与反向引物无法配对扩增。 |
| SEQ-W1-004 | PMC10192316<br>`10.1038/s41368-023-00225-4` | 2023<br>*International Journal of Oral Science* | `82025011`<br>(Medicine) | Yufeng Zhang<br>(0001 2331 6153The State Key Laboratory Breeding Base of Basi) | `Gapdh`<br>(Mouse) | `NO_MATCH_NONSENSE` | `F: GACTGATGTTGTTGACAGCCACTG`<br>`R: TAGCCACTCCTTCTGTGACTCTAAC` | **NO_MATCH (0 match to Mouse/Human Gapdh mRNA or 14.7 kb genomic locus)**；Table 1 内参小鼠 Gapdh 正向引物与小鼠/人类 Gapdh 转录本、14.7 kb 基因组区域及 3'->5' 反向序列均无有效匹配，无法在 cDNA 上配对扩增。 |
| SEQ-W1-005 | PMC10233356<br>`10.1158/1078-0432.CCR-22-3836` | 2023<br>*Clinical Cancer Research* | `82125028`<br>(Medicine) | Wen Liu; Feng Ye<br>(Xiamen University) | `OASL`<br>(Human) | `WRONG_GENE` | `F: TGTCCAAGGTGGTAAAGGGTG`<br>`R: CCGGCGATTTAACTGATCCTG` | **Human OAS1 (ENST00000553185.2)**；附表 S2 声称靶向人类 OASL 的正向引物实际 100% (21/21) 匹配另一独立基因 OAS1，与反向引物构成 122 bp OAS1 扩增子，对 OASL 无任何匹配。 |
| SEQ-W1-006 | PMC11775132<br>`10.1038/s41467-025-56414-8` | 2025<br>*Nature Communications* | `32425032`<br>(Life_Sciences) | Deling Kong; Jie Zhuang; Xinglu Huang<br>(Nankai University) | `MT-CO2`<br>(Rat (H9C2 cells)) | `WRONG_GENE` | `F: CCTCCCATTCATTATCGCCGCCCTTGC`<br>`R: GTCTGGGTCTCCTAGTAGGTCTGGGAA` | **Rat MT-CYB / CYTB (NC_001665.2:14687..14713)**；Methods 声称用于检测大鼠 H9C2 细胞线粒体基因 MT-CO2 的正向引物实际 100% (27/27) 匹配大鼠线粒体 CYTB (MT-CYB) 基因，对 MT-CO2 (COX2) 无任何匹配。 |
| SEQ-W1-007 | PMC13771510<br>`10.1002/advs.78526` | 2026<br>*Advanced Science* | `82325004`<br>(Medicine) | Yan Zhang; Zhenwei Pan; Yunlong Xia<br>(Dalian Medical University) | `KRT16 (mouse)`<br>(Mouse) | `NO_MATCH_NONSENSE` | `F: AGCAGCAGTACCTGAGGAAC`<br>`R: TGTAGTCACCTCGTAGTCCG` | **NO_MATCH (6 mm on Mouse Krt16 mRNA; 4 mm on 12.8 kb Krt16 genomic locus)**；Methods 声称用于检测小鼠细胞 (E0771/LLC/MC38) 中小鼠 KRT16 的正向引物与小鼠 Krt16 转录本（6 错配）、基因组区域（4 错配）及人类 KRT16 均无有效匹配。 |
| SEQ-W1-008 | PMC13850548<br>`10.1126/sciadv.aed9754` | 2026<br>*Science Advances* | `82325048`<br>(Medicine) | Fan Meng; Xiuxing Wang; Junxia Zhang; Qi-Gang Zhou<br>(Nanjing Medical University) | `GABBR1 (shRNA 3)`<br>(Human) | `NO_MATCH_NONSENSE` | `s: CGTCTGAGCATATTACGGCAA` | **NO_MATCH (0 match to all 20 Human GABBR1 transcripts & 88.3 kb genomic locus)**；Methods 同句列出的 3 条靶向人类 GABBR1 的 shRNA 中，shRNA 1 与 2 均 100% 匹配人类 GABBR1，但 shRNA 3 对 GABBR1 全部 20 个转录本、88.3 kb 基因组区域及全人/鼠参考转录组均无有效匹配。 |
| SEQ-W1-009 | PMC10186316<br>`10.1038/s41401-023-01095-6` | 2023<br>*Acta Pharmacologica Sinica* | `82125038`<br>(Medicine) | Shu-hua Ou-Yang; Rong-rong He; Yi-fang Li<br>(0004 1790 3548Guangdong Engineering Research Center of Chine) | `Lpcat3`<br>(Human (SH-SY5Y Fig. 3j screen)) | `SPECIES_MISMATCH` | `F: CTACCCGTTGGCTCTGTTTTAC`<br>`R: TGAAGCACGACACATAGCAAG` | **Mouse Lpcat3 (ENSMUST00000133797)**；附表 S1 用于 Fig. 3j 人类 SH-SY5Y 细胞脂质过氧化酶谱 qRT-PCR 筛选；同表中 Gpx4/Pla2g6/Alox15/Alox12/Alox5 均为 100% 人类特异引物，但 Lpcat3 正向引物为 100% 小鼠特异序列，对人类 LPCAT3 存在 5 处错配（含 3' 末端碱基错配）。 |
| SEQ-W1-010 | PMC10186316<br>`10.1038/s41401-023-01095-6` | 2023<br>*Acta Pharmacologica Sinica* | `82125038`<br>(Medicine) | Shu-hua Ou-Yang; Rong-rong He; Yi-fang Li<br>(0004 1790 3548Guangdong Engineering Research Center of Chine) | `Ptgs2`<br>(Human (SH-SY5Y Fig. 3j screen)) | `SPECIES_MISMATCH` | `F: TCAATGAGTACCGCAAACGC`<br>`R: TGGTCTCCCCAAAGATAGCA` | **Mouse Ptgs2 (ENSMUST00000035065)**；附表 S1 中 Ptgs2 引物对为 100% 小鼠特异序列（177 bp 小鼠 Ptgs2 扩增子），混排于 Fig. 3j 人类 SH-SY5Y 筛选引物表中（正向 1 错配、反向 3 错配于人类 PTGS2）；且 Fig. S4a 检测小鼠脑组织 Alox15 mRNA 时表内仅提供人类特异 ALOX15 引物（小鼠错配 6/4 bp）。 |
| SEQ-W1-011 | PMC10189809<br>`10.12336/biomatertransl.2023.01.005` | 2023<br>*Biomaterials Translational* | `81925027`<br>(Medicine) | Song Chen; Bin Li<br>(Soochow University) | `OPN (Spp1)`<br>(Mouse (MC3T3-E1 cells)) | `SPECIES_MISMATCH` | `F: TGAGACTGGCAGTGGTTTGC`<br>`R: CCACTTTCACCGGGAGACA` | **Rat Spp1 (NM_012881.2:108..127)**；Methods 明确声明对小鼠前成骨细胞 MC3T3-E1 (CVCL_0409) 进行 RT-qPCR，但 Table 1 的 OPN 引物对实际为 100% 大鼠 Spp1 引物（76 bp 大鼠扩增子），正向对小鼠 Spp1 存在 2 处错配、反向存在 3 处错配（含 3' 末端碱基错配）。 |
| SEQ-W1-012 | PMC10189809<br>`10.12336/biomatertransl.2023.01.005` | 2023<br>*Biomaterials Translational* | `81925027`<br>(Medicine) | Song Chen; Bin Li<br>(Soochow University) | `Col I (Col1a2)`<br>(Mouse (MC3T3-E1 cells)) | `SPECIES_MISMATCH` | `F: CCTAGCAACATGCCAATCTTTACA`<br>`R: TTGTCCACGCGGTCCTCT` | **Rat Col1a2 (NM_053356.1:54..77) / Human COL1A2 (ENST00000297268.11)**；Table 1 用于小鼠 MC3T3-E1 细胞的 Col I 引物对实际为 100% 大鼠 Col1a2 引物（76 bp 大鼠扩增子），正向引物在小鼠 Col1a2 3' 近端存在 2 处错配（第 18、22 位），反向存在 1 处错配（同文动物部分亦误将 8 周龄 C57BL/6J 小鼠体重写为大鼠体重 250 ± 5 g）。 |

### 2.2 已验证单碱基插入/转录笔误（`L1_TYPO_INDEL`，2 篇，2 条 siRNA）

| 编号 | PMCID / DOI | 年份 / 期刊 | 资助号 | 通讯作者 / 单位 | 声称靶标 | 报告序列（5'→3'） | 碱基级差异复核 |
|---|---|---|---|---|---|---|---|
| SEQ-W1-013 | PMC12222077<br>`10.3389/fcell.2025.1621705` | 2025<br>*Frontiers in Cell and Developmental Biology* | `82425038` | Hongyang Wang; Lei Chen<br>(Eastern Hepatobiliary Surgery Hospital) | `PAK2` (Human) | `CCGGATCATACGAAAATCAATT` (22 nt) | Methods 中人类 PAK2 siRNA 正义链（22 nt）较人类 PAK2 靶序列及自身配对反义链（21 nt，100% 匹配 PAK2）多出 1 个 A 碱基插入（AAAA 误写），导致正义链与靶标及反义链错位失配。 |
| SEQ-W1-014 | PMC13771115<br>`10.1038/s41467-026-78588-5` | 2026<br>*Nature Communications* | `82325012` | Kai Jiao<br>(Tangdu Hospital & State Key Laboratory of Oral and Maxillofacial Recon) | `p65 (Rela)` (Mouse (ATDC5 cells)) | `GGACCTTATGAGACCTTCAAGA` (22 nt) | Methods 中用于小鼠 ATDC5 细胞的 p65 (Rela) siRNA 靶序列（22 nt）在第 7 位多出 1 个 T 碱基插入（GGACCT[T]ATGAGACCTTCAAGA vs 小鼠 Rela AGGACCTATGAGACCTTCAAGA），导致无空位比对出现 4 处错配。 |

## 三、人工复核确认的 ICLAC v14 误鉴定细胞系使用统计

### 3.1 确认未披露的 ICLAC Table 1（无已知真品株）实验使用（3 篇 / 259 篇 = 1.16%）

| PMCID / DOI | 年份 / 期刊 | 资助号 | 通讯作者 / 单位 | 细胞系（原文写法） | ICLAC 编号 | 声称来源 → 实际污染源 | 是否披露 | 核查证据摘要 |
|---|---|---|---|---|---|---|---|---|
| PMC13737777<br>`10.1186/s12951-026-04880-7` | 2026<br>*Journal of Nanobiotechnology* | `32125031` | Xiulan Sun<br>(258151.a0000 0001 0708 1323School of Food Science and Techno) | **L-02** (`LO2`) | `ICLAC-00575` | Human - Liver, normal hepatic cells → **HeLa (Human)** | 未披露 | 实验未披露使用 ICLAC Table 1 误鉴定细胞系 L-02 (LO2)：原文将 LO2 作为“人正常肝细胞 (LO2 human normal liver cells)”开展 CCK-8 细胞毒性实验（购自杭州科学指南针），未披露其实际为 HeLa 宫颈腺癌细胞污染且无已知真品株。 |
| PMC9415333<br>`10.3390/v14081838` | 2022<br>*Viruses* | `32225050` | Zhen Xu<br>(Huazhong Agricultural University) | **EPC** (`EPC`) | `ICLAC-00302` | Carp, Cyprinus carpio - Epithelial papilloma → **Unknown (Fathead minnow, Pimephales promelas)** | 未披露 | 实验未披露使用 ICLAC Table 1 误鉴定细胞系 EPC (ICLAC-00302)：原文在 Methods 中培养 EPC 细胞系用于 IHNV 病毒扩增与滴度测定，未披露该细胞系声称源自鲤鱼 (Cyprinus carpio) 实为胖头鱥 (Pimephales promelas) 污染且无已知真品株。 |
| PMC9532620<br>`10.3389/fimmu.2022.1020413` | 2022<br>*Frontiers in Immunology* | `32225050` | Zhen Xu<br>(Huazhong Agricultural University) | **EPC** (`EPC`) | `ICLAC-00302` | Carp, Cyprinus carpio - Epithelial papilloma → **Unknown (Fathead minnow, Pimephales promelas)** | 未披露 | 实验未披露使用 ICLAC Table 1 误鉴定细胞系 EPC (ATCC CRL-2872, ICLAC-00302)：原文在 Methods 中培养 EPC 细胞系用于 IHNV 病毒扩增，未披露其物种误鉴定（实际为胖头鱥 Pimephales promelas，无已知真品株）。 |

### 3.2 次级信息提示（L3，非原创 Table 1 误用，2 篇）

| PMCID / DOI | 年份 / 期刊 | 资助号 | 单位 | 细胞系 | 分类 | 说明 |
|---|---|---|---|---|---|---|
| PMC13710858<br>`10.1038/s41392-026-02790-6` | 2026<br>*Signal Transduction and Targeted Therapy* | `31925013; 32125016; 32525002` | Soochow University | SMMC-7721 (`SMMC7721`) | Table 1 (Review Citation Only) | 综述文章引用历史文献（非作者原创实验）：该综述在总结 2013 年既往研究时提及 SMMC7721（ICLAC Table 1，实际为 HeLa 污染），不计入原创实验误用。 |
| PMC13793236<br>`10.1038/s41467-026-78678-4` | 2026<br>*Nature Communications* | `82525057` | Chongqing Medical University | U-937 (`U937`) | Table 2 (Authentic Stock Known) | ICLAC Table 2（存在已知真品株）：原文在白血病实验中使用 U937 细胞系（ICLAC-00168，Table 2 存在真品株），仅作常规 STR 鉴定提示，不计入 Table 1 无真品株误鉴定。 |

### 3.3 按年份、学部与机构统计分布

- **样本队列年份分布（259 篇）**：2021 年 3 篇，2022 年 43 篇，2023 年 47 篇，2024 年 15 篇，2025 年 67 篇，2026 年 84 篇
- **L1 序列异常论文按年份（9 篇，含硬性 7 篇）**：2023 年 4 篇（硬性 4 篇），2025 年 2 篇（硬性 1 篇），2026 年 3 篇（硬性 2 篇）
- **L1 序列异常论文按学部**：Medicine 8 篇，Life_Sciences 1 篇
- **L1 序列异常论文按机构**：0004 1790 3548Guangdong Engineering Research Center of Chine（1 篇），Soochow University（1 篇），0001 2331 6153The State Key Laboratory Breeding Base of Basi（1 篇），Xiamen University（1 篇），Nankai University（1 篇），Eastern Hepatobiliary Surgery Hospital（1 篇），Tangdu Hospital & State Key Laboratory of Oral and Maxillofacial Recon（1 篇），Dalian Medical University（1 篇），Nanjing Medical University（1 篇）
- **ICLAC Table 1 未披露实验使用按年份/机构**：2022 年 2 篇（Huazhong Agricultural University 2 篇，EPC），2026 年 1 篇（Jiangnan University 1 篇，L-02/LO2）；全部 3 篇均属生命科学部。传统高频 HeLa 污染株（BEL-7402、BGC-823、MGC-803、SGC-7901、HEp-2、KB）在本批次 259 篇原创实验部分未检出未披露使用，仅检出 L-02（LO2）1 篇原创使用及 SMMC-7721 1 篇综述文献引用。

## 四、严格零假阳性过滤门（FP Rejection Breakdown）

### 4.1 原始 L1 候选序列过滤明细（总计 244 条 = 确认 16 条直接命中 + 剔除 228 条 FP；另经成对/附表全行人工复核补回 9 条配对/错配序列，共确认 25 条）

| 剔除类别 | 剔除条数 | 占比（占 228 FP） | 代表案例与 Phase 3 校准规则 |
|---|---:|---:|---|
| `FP_TABLE_PROSE_LABEL_PARSE_BLEED` | 78 | 34.2% | PMC10183818 (MAVS: Post-sequence parenthetical label shift: sequences are valid sh-STING ); PMC10197149 (Mix: Prose/table gene-label extraction noise (stopword/'This paper'/siRNA1-) |
| `FP_NON_HUMAN_MOUSE_OR_VIRAL` | 68 | 29.8% | PMC10173384 (Am: Non-human/mouse organism: Bacterial 16S / Akkermansia muciniphila); PMC10186316 (Lpcat3: HSV-1 viral gene Ul54 primer mis-attributed to preceding row Lpcat3) |
| `FP_GENOMIC_INTRON_CHIP_GENOTYPING` | 38 | 16.7% | PMC10146892 (Irg1: Phase 3 calibration: ChIP / promoter / mouse genotyping / genomic PCR ); PMC10288234 (an: Phase 3 calibration: ChIP / promoter / mouse genotyping / genomic PCR ) |
| `FP_CLONING_MUTAGENESIS_ADAPTER_PROBE` | 22 | 9.6% | PMC10183818 (miR: Site-directed mutagenesis primers / circPVT1 back-splice junction FISH); PMC10212707 (AA: Promoter mutagenesis / cloning restriction overhang / circRNA back-spl) |
| `FP_GENE_ALIAS_OR_LOCUS_MERGE` | 12 | 5.3% | PMC11788745 (ACE2: Unicode hyphen/species prefix (hACE2/mGapdh/Mice‐vimentin/Mice‐Actin) ); PMC13326038 (‐vimentin: Unicode hyphen/species prefix (hACE2/mGapdh/Mice‐vimentin/Mice‐Actin) ) |
| `FP_DOC_SPECIES_INFERENCE` | 7 | 3.1% | PMC10186316 (Gpx4: Valid 100% Human primers for SH-SY5Y Fig. 3j (mouse-style capitalizati); PMC11832932 (PSAT1: Valid Human PSAT1 shRNA in dual human/mouse paper) |
| `FP_U6_MIRNA_SMALLRNA` | 3 | 1.3% | PMC10197897 (U6: Phase 3 calibration: U6 / miR-34c-5p / universal reverse primer (URP)); PMC10233356 (RERE: Phase 3 calibration: U6 (RNU6-1) snRNA primer (mis-labeled RERE by Bio) |

### 4.2 原始 L1 候选引物对过滤明细（总计 52 对 = 确认 6 对直接命中 + 剔除 46 对 FP）

| 剔除类别 | 剔除对数 |
|---|---:|
| `FP_NON_HUMAN_MOUSE_OR_VIRAL` | 31 |
| `FP_SIRNA_DUPLEX_NOT_PCR_PAIR` | 6 |
| `FP_GENOMIC_INTRON_CHIP_GENOTYPING` | 5 |
| `FP_CLONING_MUTAGENESIS_ADAPTER_PROBE` | 2 |
| `FP_AMPLICON_LENGTH_THRESHOLD` | 1 |
| `FP_TABLE_PROSE_LABEL_PARSE_BLEED` | 1 |

### 4.3 原始 ICLAC 候选命中过滤明细（总计 75 条 = 确认 Table 1 未披露 3 条 + L3 信息提示 2 条 + 剔除 70 条 FP）

| 剔除类别 | 剔除条数 | 占比（占 70 FP） | 说明 |
|---|---:|---:|---|
| `FP_GENE_PROTEIN_CLINICAL_ACRONYM` | 32 | 45.7% | 基因/蛋白/化学/临床术语（YAP 6、ND-1 3、MDS 3、AKI 2、SpR 2、BT-B 2、CMP 2、OST 2、CCL3 2、C13 2、ACC2/KAT7/SH-2/SH-3/C16/HBC 各 1） |
| `FP_HEK293_AUTHENTIC` | 18 | 25.7% | Phase 3 校准规则：合法 HEK-293T / HEK293 / HEK-Blue 误触发 ICLAC-00063 (HEK) |
| `FP_COMMON_ENGLISH_WORD` | 9 | 12.9% | 普通英语/法语词误触发（Grey 7、CaVe 1、CO/École 1） |
| `FP_BIOLOGICAL_OR_DEVICE_ACRONYM` | 4 | 5.7% | 内皮祖细胞 EPCs / 外胚层锥 EPC / EPC 10 膜片钳放大器 |
| `FP_CONFERENCE_ABSTRACT_BOOK` | 3 | 4.3% | ISEV2023 多摘要会议论文集（PMC10187017 非杰青作者的其他摘要） |
| `FP_SPLIT_SYNONYM_ARTIFACT` | 2 | 2.9% | MCF-7/AdrR 同义词拆分片段 NCI 误命中 NCI/NIH 与 NCI-H266 |
| `FP_INITIALS_OR_MEDIUM` | 2 | 2.9% | 作者姓名缩写 (KB) 与细菌 King's B (KB) 培养基 |

