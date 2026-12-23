# 2010–2018年国家杰青（生命科学/医学学部）历史论文引物BLAST核验与ICLAC误认细胞系时序审计报告

> **审计范围**：NCBI PMC Open Access 2010–2018年发表、明确受国家自然科学基金杰出青年科学基金项目（生命科学部 `31025*`–`31825*`、医学科学部 `81025*`–`81825*`）资助、且经 XML 元数据 + PubMed `esummary` + CrossRef 三重核验**严格未撤稿（Unflagged）**的人/鼠湿实验论文。

> **技术栈**：R1 服务器只读复用 GRCh38 人转录组（254K）+ GRCm39 鼠转录组（142K）+ HGNC/MGI 别名库（658K）+ ICLAC v14（608株）+ GRCh38 全基因组二次过滤，`blastn` 线程严格限流 `--threads 12`；所有候选 L1 引物异常与 ICLAC 命中均经**逐条原始 XML 表格/正文人工复核闸门（零假阳性标准）**。

## 一、核心发现总览（Executive Summary）

| 核心指标 | 实测数值 | 说明 |
|---|---:|---|
| 下载 PMC OA 全文 XML | **250** 篇 | 2010–2018 按出版年份与学部均匀分层抽样 |
| 排除非杰青编号碰撞 / 撤稿与非论著 | **84** 篇 | 排除 83 篇非资助区数字碰撞（如基因坐标/表格数字）+ 1 篇已撤稿（`PMC3884778`）+ 1 篇 Letter（`PMC4450327`） |
| **有效未撤稿 2010–2018 杰青论文** | **166** 篇 | 其中原创研究论文 **160** 篇，综述 6 篇；医学学部 **111** 篇，生命科学部 **56** 篇（含跨学部交叉资助 1 篇） |
| 解析 BioC 补充材料引物表 | **96** 份（54 篇论文） | 贡献 1,209 条补充材料寡核苷酸序列 |
| 提取并双物种 BLAST 核验序列总数 | **2,210** 条（去重 2,120 条） | 覆盖 **119** 篇含序列论文（占比 71.7%） |
| **人工实锤 VERIFIED_L1 试剂错误** | **15 项（11 篇未撤稿论文）** | 占全样本 **6.63%**，占含序列论文 **9.24%**；涵盖 *Nat Commun*、*J Exp Med*、2篇 *Cell Res*、*Cell Death Dis*、*Mol Cancer*、*Theranostics* 等期刊 |
| **人工实锤未披露 ICLAC Table 1 误认细胞系** | **13 篇（28 株次）** | 占全样本 **7.83%**，占原创研究论文 **8.12%**；其中 3 篇声称“通过 STR 鉴定”却仍未披露 HeLa 污染！
| 另含 ICLAC Table 2 高风险污染株 | **2 篇** | `U-87 MG`（`PMC5351638`）与 `Eca-109`（`PMC5479030`）；合计 Table 1+2 共 **15 篇（9.38% 原创论文）** |
| **双重重灾区（同时命中 VERIFIED_L1 + ICLAC Table 1）** | **3 篇** | `PMC3038148, PMC3492136, PMC5789414`（同时存在错靶引物与未披露 HeLa/M14 污染细胞系！） |

## 二、人工实锤 VERIFIED_L1 引物 / siRNA / shRNA 错靶清单（11 篇未撤稿论文，15 项铁证错误，0 假阳性）

经逐一核对原始 JATS XML 表格/正文及人/鼠全转录组碱基级比对，以下 **15 项试剂错误**（涉及 28 条错误寡核苷酸序列）分布在 **11 篇严格未撤稿的 2010–2018 年杰青论文**中（12 项 `WRONG_GENE`、2 项 `SPECIES_MISMATCH`、1 项 `NO_MATCH_NONSENSE`）：

| 编号 | 年份 | PMCID / DOI | 期刊 | 杰青项目号 | 依托机构 | 错误类型 | 声称靶基因 | 实际 BLAST 命中（转录本 / 扩增长度） |
|---|---:|---|---|---|---|---|---|---|
| `HIST-L1-01` | 2011 | `PMC3038148` (`10.1186/1476-4598-10-10`) | *Molecular Cancer* | `81025014` | 中山大学 (Sun Yat-sen Univ.) | **WRONG_GENE** (RT-PCR primer pair) | `GAPDH` (human) | **`PTEN`** (human, `ENST00000700022.1`, 75 bp) |
| `HIST-L1-02` | 2012 | `PMC3492136` (`10.1371/journal.pone.0048958`) | *PLoS ONE* | `81125016` | 上海交通大学 (Shanghai Jiao Tong Univ.) | **WRONG_GENE** (RT-qPCR primer pair) | `ARHGEF7` (human) | **`UGGT1`** (human, `ENST00000418197.1`, 147 bp) |
| `HIST-L1-03` | 2013 | `PMC3865307` (`10.1371/journal.pone.0083310`) | *PLoS ONE* | `81025001` | 中国医学科学院/北京协和医学院 (CAMS/PUMC) | **WRONG_GENE** (RT-qPCR primer pair) | `IL-10 (Il10)` (mouse) | **`Il6`** (mouse, `ENSMUST00000199765`, 87 bp) |
| `HIST-L1-04` | 2013 | `PMC3865307` (`10.1371/journal.pone.0083310`) | *PLoS ONE* | `81025001` | 中国医学科学院/北京协和医学院 (CAMS/PUMC) | **WRONG_GENE** (RT-qPCR primer pair) | `GAPDH (Gapdh)` (mouse) | **`Rb1`** (mouse, `ENSMUST00000022701`, 79 bp) |
| `HIST-L1-05` | 2014 | `PMC4011338` (`10.1038/cr.2014.36`) | *Cell Research* | `31225015` | 中国科学院 (CAS) | **WRONG_GENE** (siRNA pool (3 sequences)) | `Rad51 (RAD51)` (human) | **`RAD51C`** (human, `ENST00000413590.5`, N/A (siRNA) bp) |
| `HIST-L1-06` | 2014 | `PMC4649834` (`10.1038/cddis.2014.518`) | *Cell Death & Disease* | `81225017` | 南京医科大学 (Nanjing Med. Univ.) | **SPECIES_MISMATCH** (RT-qPCR primer pair) | `HPRT (HPRT1)` (human) | **`Hprt (mouse-only R)`** (mouse, `ENSMUST00000026723`, 240 (mouse) bp) |
| `HIST-L1-07` | 2014 | `PMC4649834` (`10.1038/cddis.2014.518`) | *Cell Death & Disease* | `81225017` | 南京医科大学 (Nanjing Med. Univ.) | **SPECIES_MISMATCH** (RT-qPCR primer pair) | `GAPDH` (human) | **`Gapdh (mouse-only R)`** (mouse, `ENSMUST00000073605`, 436 (mouse) bp) |
| `HIST-L1-08` | 2015 | `PMC4348640` (`10.1038/srep08735`) | *Scientific Reports* | `81125005` | 中国科学技术大学 (USTC) | **WRONG_GENE** (RT-qPCR primer pair) | `ERRγ (ESRRG)` (human) | **`HPRT1`** (human, `ENST00000298556.8`, 94 bp) |
| `HIST-L1-09` | 2015 | `PMC4598844` (`10.1038/ncomms9471`) | *Nature Communications* | `81325016` | 中国科学院 (CAS) | **WRONG_GENE** (RT-qPCR primer pair) | `Actin (human ACTB)` (human) | **`PUM1`** (human, `ENST00000257075.9`, 211 bp) |
| `HIST-L1-10` | 2016 | `PMC4729775` (`10.7150/thno.13350`) | *Theranostics* | `81325009` | 军事医学科学院/解放军总医院 (AMMS/PLAGH) | **NO_MATCH_NONSENSE** (siRNA (corrupted/non-targeting)) | `profilin-1 (Pfn1)` (mouse) | **`NO_MATCH (6mm / 0-hit mPfn1)`** (none (corrupted), `NONE (ENSMUST00000108549)`, N/A (siRNA) bp) |
| `HIST-L1-11` | 2016 | `PMC4783467` (`10.1038/cr.2016.16`) | *Cell Research* | `31425010` | 中国科学院 (CAS) | **WRONG_GENE** (shRNA target sequence) | `Mex3D (MEX3D)` (human) | **`MEX3A`** (human, `ENST00000532414.3`, N/A (shRNA) bp) |
| `HIST-L1-12` | 2018 | `PMC5789414` (`10.1084/jem.20171116`) | *The Journal of Experimental Medicine* | `81725014` | 中国科学院 (CAS) | **WRONG_GENE** (RT-qPCR primer pair) | `hYAP (YAP1)` (human) | **`NYAP1`** (human, `ENST00000300179.7`, 117 bp) |
| `HIST-L1-13` | 2018 | `PMC5789414` (`10.1084/jem.20171116`) | *The Journal of Experimental Medicine* | `81725014` | 中国科学院 (CAS) | **WRONG_GENE** (RT-qPCR primer pair) | `mGAPDH (Gapdh)` (mouse) | **`Gapdhs (spermatogenic)`** (mouse, `ENSMUST00000074758`, 213 bp) |
| `HIST-L1-14` | 2018 | `PMC6251386` (`10.3389/fimmu.2018.02647`) | *Frontiers in Immunology* | `81525019` | 中南大学 (Central South Univ.) | **WRONG_GENE** (RT-qPCR primer pair) | `h-TNF-α (TNF)` (human) | **`TGFA`** (human, `ENST00000444975.5`, 70 bp) |
| `HIST-L1-15` | 2018 | `PMC6251386` (`10.3389/fimmu.2018.02647`) | *Frontiers in Immunology* | `81525019` | 中南大学 (Central South Univ.) | **WRONG_GENE** (RT-qPCR primer pair) | `h-GAPDH (GAPDH)` (human) | **`ACTB`** (human, `ENST00000646664.1`, 562 bp) |

### 重点典型案例逐条分子法证解析

- **`HIST-L1-01` | `PMC3038148` (2011, *Molecular Cancer*, NSFC `81025014`, 中山大学 (Sun Yat-sen Univ.))**：
  - 论文标题：Bmi-1 promotes invasion and metastasis, and its elevated expression is correlated with an advanced stage of breast cancer
  - 原始定位与原文：`XML Methods (RT-PCR)` — `The forward primer for GAPDH was 5-'AGCCGTTCGGAGGATTATTCG'-3, the reverse primer was CTTCTCCTCAGCAGCCAGAG.`
  - 分子核验铁证：F: 21/21 nt (0mm, +119..139) & R: 20/20 nt (0mm, -193..174) on human PTEN; 0 hit on GAPDH. (Paper uses separate valid GAPDH primers in TaqMan paragraph.)
  - 撤稿核查状态：Unflagged (non-retracted; unrelated 2026 Correction 10.1186/s12943-026-02709-3)
- **`HIST-L1-02` | `PMC3492136` (2012, *PLoS ONE*, NSFC `81125016`, 上海交通大学 (Shanghai Jiao Tong Univ.))**：
  - 论文标题：MicroRNA-550a Acts as a Pro-Metastatic Gene and Directly Targets Cytoplasmic Polyadenylation Element-Binding Protein 4 in Hepatocellular Carcinoma
  - 原始定位与原文：`Supplementary Table S1 (pone.0048958.s006.doc)` — `Table S1 The primer sequences for real-time PCR: ARHGEF7 Sense 5'-TGATGACGCCTCTAAG-3' / Antisense 5'-TGAAAGCGGATCTGTA-3'`
  - 分子核验铁证：F: 16/16 nt (0mm, +163..178) & R: 16/16 nt (0mm, -309..294) on human UGGT1; 0 hit on ARHGEF7.
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-03` | `PMC3865307` (2013, *PLoS ONE*, NSFC `81025001`, 中国医学科学院/北京协和医学院 (CAMS/PUMC))**：
  - 论文标题：Notch γ-Secretase Inhibitor Dibenzazepine Attenuates Angiotensin II-Induced Abdominal Aortic Aneurysm in ApoE Knockout Mice by Multiple Mechanisms
  - 原始定位与原文：`XML Table 1 (row IL-10)` — `Table 1: IL-6 | 5'-AGTTGCCTTCTTGGGACTGA-3' | 5'-TGGGTGGTATCCTCTGTGAAG-3' ; IL-10 | 5'-AGTTGCCTTCTTGGGACTGA-3' | 5'-TGGGTGGTATCCTCTGTGAAG-3'`
  - 分子核验铁证：Exact copy-paste of IL-6 row immediately above in Table 1: F 20/20 nt (0mm, +69..88) & R 18/21 nt (-155..138) on mouse Il6; 0 hit on Il10 (yet Fig 5E plots IL-10 mRNA).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-04` | `PMC3865307` (2013, *PLoS ONE*, NSFC `81025001`, 中国医学科学院/北京协和医学院 (CAMS/PUMC))**：
  - 论文标题：Notch γ-Secretase Inhibitor Dibenzazepine Attenuates Angiotensin II-Induced Abdominal Aortic Aneurysm in ApoE Knockout Mice by Multiple Mechanisms
  - 原始定位与原文：`XML Table 1 (row GAPDH)` — `Table 1: GAPDH | 5'-TGTACCGTCTAGCATATCTCCGAC-3' | 5'-ATGATGTGCTCTAGCTCTGGGTG-3'`
  - 分子核验铁证：F: 24/24 nt (0mm, +2121..2144) & R: 23/23 nt (0mm, -2199..2177) on mouse Rb1; 0 hit on mouse Gapdh (claimed as qPCR internal control for all figures).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-05` | `PMC4011338` (2014, *Cell Research*, NSFC `31225015`, 中国科学院 (CAS))**：
  - 论文标题：Ago2 facilitates Rad51 recruitment and DNA double-strand break repair by homologous recombination
  - 原始定位与原文：`XML Methods (siRNA knockdown)` — `Rad51 (5′-GGCAGUAGAUGUGCAGAUAdTdT-3′, 5′-GGGACAUGCUGCUACAAUAdTdT-3′, 5′-CUGCUACAAUACGGCUAAUdTdT-3)′`
  - 分子核验铁证：ALL THREE siRNAs match human RAD51C (chr17q22) at 19/19 nt (0mm: pos 52-70, 553-571, 561-579); 0 hit on human RAD51 (chr15q15.1) despite cloning/antibody targeting RAD51.
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-06` | `PMC4649834` (2014, *Cell Death & Disease*, NSFC `81225017`, 南京医科大学 (Nanjing Med. Univ.))**：
  - 论文标题：A novel biomarker Linc00974 interacting with KRT19 promotes proliferation and metastasis in hepatocellular carcinoma
  - 原始定位与原文：`Supplementary Table S1 (cddis2014518x1.pdf)` — `Supplementary Table 1: HPRT mRNA Forward 5'-ATACAAAGCCTAAGATGAG-3' Reverse 5'-GATAAGCGACAATCTACC-3'`
  - 分子核验铁证：Reverse primer GATAAGCGACAATCTACC matches ONLY mouse Hprt (18/18 nt, 0mm, -971..954; 240 bp mouse amplicon) with 0 hit on human HPRT1, despite qRT-PCR being run on human HCC tissues & Huh7/Hep3B cells.
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-07` | `PMC4649834` (2014, *Cell Death & Disease*, NSFC `81225017`, 南京医科大学 (Nanjing Med. Univ.))**：
  - 论文标题：A novel biomarker Linc00974 interacting with KRT19 promotes proliferation and metastasis in hepatocellular carcinoma
  - 原始定位与原文：`Supplementary Table S1 (cddis2014518x1.pdf)` — `Supplementary Table 1: GAPDH Forward 5'-GGCATCTTGGGCTACACT-3' Reverse 5'-GCCGAGTTGGGATAGGG-3'`
  - 分子核验铁证：Forward matches mouse Gapdh (18/18 0mm; 1mm to human) & Reverse GCCGAGTTGGGATAGGG matches ONLY mouse Gapdh (17/17 nt, 0mm) with 0 hit on human GAPDH (claimed internal control for human HCC qRT-PCR).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-08` | `PMC4348640` (2015, *Scientific Reports*, NSFC `81125005`, 中国科学技术大学 (USTC))**：
  - 论文标题：MicroRNA-320a sensitizes tamoxifen-resistant breast cancer cells to tamoxifen by targeting ARPP-19 and ERRγ*
  - 原始定位与原文：`XML Methods (Real-time PCR)` — `ERRγ Forward: 5′TGACACTGGCAAAACAATGCA3′, Reverse: 5′GGTCCTTTTCACCAGCAAGCT3′;`
  - 分子核验铁证：F: 21/21 nt (0mm, +558..578) & R: 21/21 nt (0mm, -651..631) on human HPRT1 (canonical HPRT1 housekeeping primer pair); 0 hit on ESRRG (ERRγ).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-09` | `PMC4598844` (2015, *Nature Communications*, NSFC `81325016`, 中国科学院 (CAS))**：
  - 论文标题：BAP1 promotes breast cancer cell proliferation and metastasis by deubiquitinating KLF5
  - 原始定位与原文：`Supplementary Table 2 (ncomms9471-s1.pdf)` — `Supplementary Table 2 (RT-qPCR): Actin-F (human) CAGGCTGCCTACCAACTCAT | Actin-R (human) GTTCCCGAACCATCTCATTC`
  - 分子核验铁证：F: 20/20 nt (0mm, +2753..2772) & R: 20/20 nt (0mm, -2963..2944) on human PUM1 (11 isoforms, 211 bp amplicon); 0 hit on ACTB/ACTG1.
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-10` | `PMC4729775` (2016, *Theranostics*, NSFC `81325009`, 军事医学科学院/解放军总医院 (AMMS/PLAGH))**：
  - 论文标题：In vivo MR and Fluorescence Dual-modality Imaging of Atherosclerosis Characteristics in Mice Using Profilin-1 Targeted Magnetic Nanoparticles
  - 原始定位与原文：`XML Methods (Profilin-1 siRNA)` — `The sequence of the mouse profilin-1siRNA (5' to 3') was as follows (RNA): 5'-CGTTACGGACGCGGCCATCG-3'; 5'-CAGCGTGCGTGATGTTGACGA-3'.`
  - 分子核验铁证：Published as mouse Pfn1 RNA duplex in MOVAS cells, yet written as non-complementary DNA oligos ~86 bp apart: Seq1 has 6 mismatches to mouse Pfn1 (only 14/20 3' match); Seq2 has 0 10-mer match to mouse Pfn1 (mutated human PFN1 minus-strand primer).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-11` | `PMC4783467` (2016, *Cell Research*, NSFC `31425010`, 中国科学院 (CAS))**：
  - 论文标题：The RNA-binding protein Mex3B is a coreceptor of Toll-like receptor 3 in innate antiviral response
  - 原始定位与原文：`XML Methods (pSuper.Retro-RNAi)` — `The targeted sequences for the other three human Mex3s were as follows: GACCAACACCTACATCAAG (Mex3A); GGAAGTGGCTCTACAGATT (Mex3C); GCCATCCGAATATTCTCCT (Mex3D).`
  - 分子核验铁证：19/19 nt (0mm, +2010..2028) exact match on human MEX3A; 0 hit on human MEX3D in top 80 hits. Used to claim Mex3D knockdown does not affect TLR3/IFN-β signaling (Fig S6B).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-12` | `PMC5789414` (2018, *The Journal of Experimental Medicine*, NSFC `81725014`, 中国科学院 (CAS))**：
  - 论文标题：Targeting IRF3 as a YAP agonist therapy against gastric cancer
  - 原始定位与原文：`XML Methods (Real-time PCR)` — `hYAP: forward, 5′-GCATGATCTGCCCTAAGGC-3′, and reverse, 5′-TGACCGCCGAGTACACCAT-3′;`
  - 分子核验铁证：F: 19/19 nt (0mm, +1445..1463) & R: 19/19 nt (0mm, -1561..1543) on human NYAP1 (neuronal PI3K adaptor on chr7); 0 hit on YAP1 (Hippo effector on chr11).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-13` | `PMC5789414` (2018, *The Journal of Experimental Medicine*, NSFC `81725014`, 中国科学院 (CAS))**：
  - 论文标题：Targeting IRF3 as a YAP agonist therapy against gastric cancer
  - 原始定位与原文：`XML Methods (Real-time PCR)` — `mGAPDH: forward, 5′-AATGGATTTGGACGCATTGGT-3′, and reverse, 5′-TTTGCACTGGTACGTGTTGAT-3′.`
  - 分子核验铁证：F: 21/21 nt (0mm, +382..402) & R: 21/21 nt (0mm, -594..574) on mouse Gapdhs (testis/spermatogenic-specific isozyme); 0 hit on somatic mouse Gapdh in top 80 hits.
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-14` | `PMC6251386` (2018, *Frontiers in Immunology*, NSFC `81525019`, 中南大学 (Central South Univ.))**：
  - 论文标题：ALS-Associated E478G Mutation in Human OPTN (Optineurin) Promotes Inflammation and Induces Neuronal Cell Death
  - 原始定位与原文：`XML Table 2 (row h-TNF-α)` — `Table 2: h-TNF-α | 5′-TTGCTGCCACTCAGAAACAG-3′ / 5′-ATCTGCCACAGTCCACCTG-3′`
  - 分子核验铁证：F: 20/20 nt (0mm, +871..890) & R: 19/19 nt (0mm, -940..922) on human TGFA (Transforming Growth Factor Alpha); 0 hit on human TNF (Tumor Necrosis Factor Alpha).
  - 撤稿核查状态：Unflagged (non-retracted)
- **`HIST-L1-15` | `PMC6251386` (2018, *Frontiers in Immunology*, NSFC `81525019`, 中南大学 (Central South Univ.))**：
  - 论文标题：ALS-Associated E478G Mutation in Human OPTN (Optineurin) Promotes Inflammation and Induces Neuronal Cell Death
  - 原始定位与原文：`XML Table 2 (row h-GAPDH)` — `Table 2: h-GAPDH | 5′-CTGGG GACGACATGGAGAAAA-3′ / 5′-AAGGAAGGCTGGAAGAGTGC-3′`
  - 分子核验铁证：F matches human ACTB (+319..340, 18/21 nt with 1 extra G typo in CTGGG[G]ACGACATGGAGAAAA) & R matches human ACTB 20/20 nt (0mm, -880..861); 0 hit on human GAPDH.
  - 撤稿核查状态：Unflagged (non-retracted)

## 三、2010–2018 年历史时序演化曲线（ICLAC 误认细胞系 & VERIFIED_L1 引物错误）

### 3.1 逐年精准统计（2010–2018）

| 出版年份 | 扫描论文数 | 原创研究数 | 含序列论文 | ICLAC Table 1 篇数 | Table 1 占比(全部) | Table 1 占比(原创) | Table 1+2 合计篇数 | 检出 Table 1 误认细胞系 | VERIFIED_L1 篇数(项数) | L1 占比(含序列论文) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| **2010** | 2 | 2 | 2 | **0** | 0.0% | 0.0% | 0 | — | **0** (0) | 0.0% |
| **2011** | 13 | 13 | 7 | **1** | 7.7% | 7.7% | 1 | BCaP-37; MDA-MB-435S | **1** (1) | 14.3% |
| **2012** | 22 | 20 | 16 | **3** | 13.6% | 15.0% | 3 | 5-8F; CNE-2; HEp-2; SMMC-7721; SUNE2; TSCCa; Tca8113 | **1** (1) | 6.2% |
| **2013** | 19 | 16 | 16 | **2** | 10.5% | 12.5% | 2 | 2008/C13*5.25; HO-8910; OV2008; QGY-7703; SMMC-7721 | **1** (2) | 6.2% |
| **2014** | 22 | 21 | 13 | **0** | 0.0% | 0.0% | 0 | — | **2** (3) | 15.4% |
| **2015** | 24 | 24 | 18 | **2** | 8.3% | 8.3% | 2 | CNE-2; L-02; SMMC-7721; SUNE1 | **2** (2) | 11.1% |
| **2016** | 24 | 24 | 17 | **1** | 4.2% | 4.2% | 2 | 5-8F; SUNE2 | **2** (2) | 11.8% |
| **2017** | 18 | 18 | 14 | **2** | 11.1% | 11.1% | 3 | CNE-2; L-02; SLK | **0** (0) | 0.0% |
| **2018** | 22 | 22 | 16 | **2** | 9.1% | 9.1% | 2 | BGC-823; L-02; MGC-803; SGC-7901; SMMC-7721 | **2** (4) | 12.5% |

### 3.2 三年阶段演进趋势（2010–2012 vs 2013–2015 vs 2016–2018）

| 历史阶段 | 扫描论文数 | 原创研究数 | 含序列论文 | ICLAC Table 1 篇数（占比全部 / 原创） | ICLAC Table 1+2 篇数（占比） | VERIFIED_L1 篇数 / 项数（占含序列论文比） |
|---|---:|---:|---:|---|---|---|
| **2010-2012** | 37 | 35 | 25 | **4** (10.8% / 11.4%) | 4 (10.8%) | **2 篇 / 2 项** (8.0%) |
| **2013-2015** | 65 | 61 | 47 | **4** (6.2% / 6.6%) | 4 (6.2%) | **5 篇 / 7 项** (10.6%) |
| **2016-2018** | 64 | 64 | 47 | **5** (7.8% / 7.8%) | 7 (10.9%) | **4 篇 / 6 项** (8.5%) |

> **关键时序洞察**：
> 1. **ICLAC 误认细胞系在 2010–2018 全周期持续高发，未在 2015–2018 年消失**：2010–2012（10.8% 全部 / 11.4% 原创）→ 2013–2015（6.2% / 6.6%）→ 2016–2018（7.8% / 7.8%；若计入 Table 2 高风险株 `U-87 MG`/`Eca-109`，2016–2018 升至 **10.9%**！）。2018 年仍见 *J. Exp. Med.*（`PMC5789414` 同用 `BGC-823`/`MGC-803`/`SGC-7901`）与 *Autophagy*（`PMC6984767` 同用 `HL-7702`/`SMMC-7721`）等顶级期刊论文。
> 2. **“STR 鉴定悖论”浮现（2015–2017）**：`PMC4745723`（2015）、`PMC4767473`（2015）、`PMC5577134`（2017）三篇论文均在 Methods 明确宣称细胞系已通过 STR 鉴定（`PMC5577134` 甚至宣称 `L02`/`CNE2` 购自 ATCC 并经供应商 STR 认证，实际 ATCC 从未保藏 L02/CNE2，且二者均为 HeLa 交叉污染株！），表明 2015 年后期刊强制要求“STR 声明”催生了**形式化套话声明**。
> 3. **医学学部问题浓度显著高于生命科学部**：医学学部（`81025*`–`81825*`）ICLAC Table 1 检出率 **11.7%**（13/111），VERIFIED_L1 含序列论文检出率 **11.0%**（9/82）；生命科学部（`31025*`–`31825*`）ICLAC Table 1 为 **0.0%**（0/56），VERIFIED_L1 含序列论文检出率 **5.3%**（2/38）。

### 3.3 实锤 ICLAC Table 1 误认细胞系高频谱与完整明细（13 篇论文，28 株次）

- **最高频污染源**：**HeLa 宫颈癌交叉污染占 24/28 株次（85.7%）**；其余为 ME-180 宫颈癌污染 2 株次（`OV2008`、`2008/C13*5.25`）、M14 黑色素瘤污染 1 株次（`MDA-MB-435S`）、Caki-1 肾癌污染 1 株次（`SLK`）。
- **最高频细胞系**：`SMMC-7721`（4篇）、`L-02/HL-7702`（3篇）、`CNE-2`（3篇）、`SUNE2`（2篇）、`5-8F`（2篇，另`PMC4745723`正文使用 en-dash `5–8F`/`6–10B`）、`HEp-2`/`Tca8113`/`TSCCa`/`QGY-7703`/`OV2008`/`C13*`/`HO-8910`/`BGC-823`/`MGC-803`/`SGC-7901`/`MDA-MB-435S`/`BCaP-37`/`SLK`/`SUNE1`（各1篇）。

| 年份 | PMCID | 期刊 | 依托机构 | 误认细胞系 (ICLAC Table 1) | 真实污染源 | 出现次数 | 特殊核查备注 |
|---:|---|---|---|---|---|---:|---|
| 2011 | `PMC3038148` | *Molecular Cancer* | 中山大学 (Sun Yat-sen Univ.) | **`BCaP-37`** (`BCAP-37`) | HeLa | 2 | 🔥 双重命中(兼有VERIFIED_L1引物错靶) |
| 2011 | `PMC3038148` | *Molecular Cancer* | 中山大学 (Sun Yat-sen Univ.) | **`MDA-MB-435S`** (`MDA-MB-435S`) | M14 | 23 | 🔥 双重命中(兼有VERIFIED_L1引物错靶) |
| 2012 | `PMC3398043` | *PLoS ONE* | 中山大学 (Sun Yat-sen Univ.) | **`HEp-2`** (`HEp2`) | HeLa | 68 | 未披露 |
| 2012 | `PMC3398043` | *PLoS ONE* | 中山大学 (Sun Yat-sen Univ.) | **`TSCCa`** (`TSCCa`) | HeLa | 3 | 未披露 |
| 2012 | `PMC3398043` | *PLoS ONE* | 中山大学 (Sun Yat-sen Univ.) | **`Tca8113`** (`Tca8113`) | HeLa | 17 | 未披露 |
| 2012 | `PMC3492136` | *PLoS ONE* | 上海交通大学 (Shanghai Jiao Tong Univ.) | **`SMMC-7721`** (`SMMC-7721`) | HeLa | 12 | 🔥 双重命中(兼有VERIFIED_L1引物错靶) |
| 2012 | `PMC3777465` | *Chinese Journal of Cancer* | 中山大学 (Sun Yat-sen Univ.) | **`5-8F`** (`5-8F`) | HeLa | 10 | 未披露 |
| 2012 | `PMC3777465` | *Chinese Journal of Cancer* | 中山大学 (Sun Yat-sen Univ.) | **`CNE-2`** (`CNE-2`) | HeLa | 5 | 未披露 |
| 2012 | `PMC3777465` | *Chinese Journal of Cancer* | 中山大学 (Sun Yat-sen Univ.) | **`SUNE2`** (`SUNE2`) | HeLa | 61 | 未披露 |
| 2013 | `PMC3775511` | *Bioscience Reports* | 复旦大学 (Fudan Univ.) | **`QGY-7703`** (`QGY-7703`) | HeLa | 4 | 未披露 |
| 2013 | `PMC3775511` | *Bioscience Reports* | 复旦大学 (Fudan Univ.) | **`SMMC-7721`** (`SMMC-7721`) | HeLa | 3 | 未披露 |
| 2013 | `PMC3789083` | *Oncology Letters* | 华中科技大学 (HUST) | **`2008/C13*5.25`** (`C13`) | ME-180 | 4 | 未披露 |
| 2013 | `PMC3789083` | *Oncology Letters* | 华中科技大学 (HUST) | **`HO-8910`** (`HO8910`) | HeLa | 1 | 未披露 |
| 2013 | `PMC3789083` | *Oncology Letters* | 华中科技大学 (HUST) | **`OV2008`** (`OV2008`) | ME-180 | 2 | 未披露 |
| 2015 | `PMC4745723` | *Oncotarget* | 中山大学 (Sun Yat-sen Univ.) | **`CNE-2`** (`CNE2`) | HeLa | 1 | ⚠ 声称STR认证却未披露HeLa污染 |
| 2015 | `PMC4745723` | *Oncotarget* | 中山大学 (Sun Yat-sen Univ.) | **`SUNE1`** (`Sune1`) | HeLa | 1 | ⚠ 声称STR认证却未披露HeLa污染 |
| 2015 | `PMC4767473` | *Oncotarget* | 南京医科大学 (Nanjing Med. Univ.) | **`L-02`** (`L02`) | HeLa | 2 | ⚠ 声称STR认证却未披露HeLa污染 |
| 2015 | `PMC4767473` | *Oncotarget* | 南京医科大学 (Nanjing Med. Univ.) | **`SMMC-7721`** (`SMMC-7721`) | HeLa | 2 | ⚠ 声称STR认证却未披露HeLa污染 |
| 2016 | `PMC5190001` | *Oncotarget* | 中山大学 (Sun Yat-sen Univ.) | **`5-8F`** (`5-8F`) | HeLa | 3 | 未披露 |
| 2016 | `PMC5190001` | *Oncotarget* | 中山大学 (Sun Yat-sen Univ.) | **`SUNE2`** (`SUNE2`) | HeLa | 10 | 未披露 |
| 2017 | `PMC5577134` | *Nature Communications* | 中国科学院 (CAS) | **`CNE-2`** (`CNE2`) | HeLa | 1 | ⚠ 声称STR认证却未披露HeLa污染 |
| 2017 | `PMC5577134` | *Nature Communications* | 中国科学院 (CAS) | **`L-02`** (`L02`) | HeLa | 1 | ⚠ 声称STR认证却未披露HeLa污染 |
| 2017 | `PMC5619820` | *PLoS Pathogens* | 武汉大学 (Wuhan Univ.) | **`SLK`** (`SLK`) | Caki-1 | 40 | 未披露 |
| 2018 | `PMC5789414` | *The Journal of Experimental Medicine* | 中国科学院 (CAS) | **`BGC-823`** (`BGC-823`) | HeLa | 17 | 🔥 双重命中(兼有VERIFIED_L1引物错靶) |
| 2018 | `PMC5789414` | *The Journal of Experimental Medicine* | 中国科学院 (CAS) | **`MGC-803`** (`MGC-803`) | Hybrid, HeLa / unknown | 3 | 🔥 双重命中(兼有VERIFIED_L1引物错靶) |
| 2018 | `PMC5789414` | *The Journal of Experimental Medicine* | 中国科学院 (CAS) | **`SGC-7901`** (`SGC-7901`) | HeLa | 2 | 🔥 双重命中(兼有VERIFIED_L1引物错靶) |
| 2018 | `PMC6984767` | *Autophagy* | 浙江大学 (Zhejiang Univ.) | **`L-02`** (`HL-7702`) | HeLa | 2 | 未披露 |
| 2018 | `PMC6984767` | *Autophagy* | 浙江大学 (Zhejiang Univ.) | **`SMMC-7721`** (`SMMC-7721`) | HeLa | 2 | 未披露 |

## 四、依托机构分布统计（Top 机构及全量命中机构）

| 依托机构 | 扫描论文 | 含序列论文 | ICLAC Table 1 篇数(率) | VERIFIED_L1 篇数(项数) | 检出问题细胞系 / L1 论文 |
|---|---:|---:|---:|---:|---|
| 中国科学院 (CAS) | 38 | 25 | **2** (5.3%) | **4** (5) | ICLAC: BGC-823, CNE-2, L-02, MGC-803, SGC-7901; L1: PMC4011338, PMC4598844, PMC4783467, PMC5789414 |
| 中山大学 (Sun Yat-sen Univ.) | 18 | 10 | **5** (27.8%) | **1** (1) | ICLAC: 5-8F, BCaP-37, CNE-2, HEp-2, MDA-MB-435S, SUNE1, SUNE2, TSCCa, Tca8113; L1: PMC3038148 |
| 南京医科大学 (Nanjing Med. Univ.) | 7 | 6 | **1** (14.3%) | **1** (2) | ICLAC: L-02, SMMC-7721; L1: PMC4649834 |
| 上海交通大学 (Shanghai Jiao Tong Univ.) | 6 | 4 | **1** (16.7%) | **1** (1) | ICLAC: SMMC-7721; L1: PMC3492136 |
| 复旦大学 (Fudan Univ.) | 10 | 8 | **1** (10.0%) | **0** (0) | ICLAC: QGY-7703, SMMC-7721 |
| 浙江大学 (Zhejiang Univ.) | 9 | 6 | **1** (11.1%) | **0** (0) | ICLAC: L-02, SMMC-7721 |
| 中南大学 (Central South Univ.) | 5 | 5 | **0** (0.0%) | **1** (2) | L1: PMC6251386 |
| 军事医学科学院/解放军总医院 (AMMS/PLAGH) | 5 | 4 | **0** (0.0%) | **1** (1) | L1: PMC4729775 |
| 武汉大学 (Wuhan Univ.) | 4 | 4 | **1** (25.0%) | **0** (0) | ICLAC: SLK |
| 中国医学科学院/北京协和医学院 (CAMS/PUMC) | 3 | 2 | **0** (0.0%) | **1** (2) | L1: PMC3865307 |
| 中国科学技术大学 (USTC) | 3 | 2 | **0** (0.0%) | **1** (1) | L1: PMC4348640 |
| 华中科技大学 (HUST) | 2 | 2 | **1** (50.0%) | **0** (0) | ICLAC: 2008/C13*5.25, HO-8910, OV2008 |
| 北京大学 (Peking Univ.) | 7 | 4 | **0** (0.0%) | **0** (0) | — |
| 首都医科大学 (Capital Med. Univ.) | 6 | 4 | **0** (0.0%) | **0** (0) | — |
| 南京大学 (Nanjing Univ.) | 5 | 5 | **0** (0.0%) | **0** (0) | — |
| 江南大学 (Jiangnan Univ.) | 4 | 3 | **0** (0.0%) | **0** (0) | — |

## 五、人工复核闸门与假阳性（FP）全量拆解（100% 闭环对账）

### 5.1 原始 486 条候选 L1 序列全量核销表

| 复核归类 | 原始候选序列数 | 占比 | 典型误报成因与过滤逻辑 |
|---|---:|---:|---|
| `VERIFIED_L1` | **23** | 4.7% | 人工复核 XML/BioC 原文 + 双物种 BLAST 实锤（23 条来自原始 L1 候选 + 5 条人工核验配对互补链，合计 28 条寡核苷酸 / 15 项试剂错误） |
| `FP_TABLE_OR_PROSE_LABEL_BLEED` | **142** | 29.2% | 跨行/跨句解析串位（如将前一行基因名或 `as`/`an`/`FAM`/`HEX`/`rse`/`ard`/三碱基密码子误当靶基因；含全部 5 条原始 `NC_TARGETS_REAL_GENE` 串行误报） |
| `FP_GENOMIC_SNP_CHIP_OR_CLONING` | **195** | 40.1% | 基因组/非转录组场景：Sequenom MassARRAY `ACGTTGGATG` 标签 SNP 引物、亚硫酸氢盐 MSP 引物、微卫星 `D16Mit*`、ChIP/启动子/外显子测序/带酶切位点克隆引物 |
| `FP_NON_HUMAN_MOUSE_OR_MICROBE_MODEL` | **91** | 18.7% | 非人/鼠实验模型（大鼠 SD/NRK 细胞、猪、大豆、昆虫、细菌/病毒），因正文提及人/鼠文献而被检索纳入 |
| `FP_MULTI_SPECIES_DOC_INFERENCE` | **15** | 3.1% | 论文同时使用人细胞系与鼠模型，人源有效引物/siRNA 被文档级物种推断误判为鼠源 |
| `FP_GENE_ALIAS_OR_SYMBOL_NORM` | **16** | 3.3% | 有效基因别名或希腊字母丢失（如 `Aggrecan→ACAN`、`GATA→Gata3`、`γ-catenin→JUP`、`AR1→AR`、`BCR-ABL→BCR`） |
| `BORDERLINE_CONSERVATIVELY_EXCLUDED` | **4** | 0.8% | 保守剔除的临界案例（`PMC6107287` Mvh 5'端4bp鼠错配但3'端18bp全匹配；`PMC6220530` Tollip 酶切克隆引物正文与图注人/鼠矛盾；`PMC5789414` mIRF3 F 5'端4bp错配；`PMC3859948` shsiscramble 仅命中鼠 Smad4 而实验纯用人细胞） |
| **合计（Exact Reconciliation）** | **486** | **100.0%** | 全部 486 条原始 L1 候选 100% 闭环核销；原始至实锤假阳性过滤率 **95.3%** |

- **原始 9 组非 `NON_AMPLIFYING` 引物对异常**（7 组 `SAME_STRAND_PAIR` + 2 组 `INVALID_AMPLICON`）：经逐条核验全部为非 qPCR 误报（4 组 Sequenom MassARRAY 单碱基延伸引物、2 组巢式 3'UTR 克隆引物、2 组 siRNA 正义/反义双链被误配为 19bp 扩增子、1 组 pLKO.1 退火 shRNA 发夹寡核苷酸），均严格归零。

### 5.2 原始 71 条 ICLAC 命中全量核销表

| 复核归类 | 命中条数 | 占比 | 明细说明 |
|---|---:|---:|---|
| `VERIFIED_ICLAC_TABLE1_UNDISCLOSED` | **28** | 39.4% | 13 篇原创实验论文实际培养并使用且未披露（100% 无真实株系的 ICLAC Table 1 误认细胞系） |
| `VERIFIED_ICLAC_TABLE2_CONTAMINATED_RISK` | **2** | 2.8% | 2 篇原创实验论文使用 ICLAC Table 2 高风险污染株（`U-87 MG` 与 `Eca-109`） |
| `FP_TOKEN_SUBSTRING_COLLISION` | **32** | 45.1% | 词元/子串碰撞误报：`HEK` 命中 HEK293/293T（13）、`MCF-7/AdrR` 别名 `NCI` 命中 NCI-N87/H226/H716（4）、`SH-2`/`SH-3` 命中 shRNA 或蛋白结构域（4）、`NS-3` 命中 HCV NS3 蛋白（2）、`Grey` 命中英文颜色词（2）、`CaOV` 命中 CAOV-3（1）、`McCoy` 命中培养基（1）、`C13` 命中碳13同位素（1）、`EPC` 命中膜片钳放大器（1）、`YAP` 基因（1）、`CHB` 慢乙肝（1）、`MDS` 仪器商（1） |
| `EXCLUDED_REVIEW_ARTICLE_CITATION` | **4** | 5.6% | 综述论文（`PMC3289390`、`PMC3831114`）仅文献引用，未开展湿实验培养 |
| `EXCLUDED_DISCUSSION_ONLY_CITATION` | **2** | 2.8% | 仅在 Discussion 讨论段提及（`PMC3777465` 提及 `Hone-1` 与 `SUNE1`） |
| `EXCLUDED_TABLE2_AUTHENTIC_STOCK_STANDARD` | **2** | 2.8% | ICLAC Table 2 中常规保藏株已长期无污染争议（`U-937` 1995年已纠正、`BJA-B`；且 `PMC5619820` 已因 `SLK` 计入 Table 1） |
| `FP_DUPLICATE_SYNONYM_ENTRY` | **1** | 1.4% | `PMC3398043` 中 `HEp2` 同时触发 `HEp-2` 与 `Hep2` 两条重复条目，去重归并 |
| **合计（Exact Reconciliation）** | **71** | **100.0%** | 全部 71 条原始 ICLAC 命中 100% 闭环核销 |

## 六、方法学局限与复现产物清单

- **样本局限**：2010 年符合 `31025*`/`81025*` 杰青资助且 PMC OA 全文公开的论文仅 2 篇（因 2010 年度杰青资助起始于 2011 年 1 月），因此 2010–2012 合并阶段统计（n=37）较单一年份 2010（n=2）更具统计稳健性。
- **本地与 R1 同步交付产物**：`hist_seq_summary.json`、`verified_primer_l1.csv`、`iclac_yearly_stats.csv`、`hist_seq_report.md`、`hist_seq_report.html`。
