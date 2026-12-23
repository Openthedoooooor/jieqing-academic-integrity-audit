# 2019–2020 年国家杰青（NSFC 31525*–32025* & 81525*–82025*）引物/shRNA BLAST 与 ICLAC 细胞系桥接审计报告

> **核心发现（零假阳性人工闭环核验）**：本轮对 **2019–2020 年** 严格未撤稿的 **191 篇** NSFC 生命科学部与医学部杰青 PMC OA 论文（其中研究论著 182 篇、综述 9 篇；含核酸序列论文 **93 篇**，共提取 **2,075 条**序列，含 128 份 BioC 附件表的 1,407 条序列）实施 v1.1 双物种 `blastn`（`--threads 12`）与 ICLAC v14 扫描，并对全部 **566 条**原始 L1 候选序列与 **53 条**原始 ICLAC 命中完成逐条原始 XML/BioC 原文与碱基级比对核验。
> 1. **ICLAC Table-1 断崖拐点被精确锁定在 2019→2020 年**：2019 年未披露 ICLAC Table-1 误认细胞系检出率仍高达 **8.7%**（8/92 篇，研究论著口径 9.2%），但 **2020 年骤降至 2.02%**（2/99 篇，跌幅 >4 倍！），无缝衔接 2021–2026 年的 1.16% 低位。
> 2. **2019 年顶刊惊现「ICLAC/STR 虚假声明悖论」**：*Nature Communications* (`PMC6764945`) 全文 52 次使用 HeLa 杂交系 `MGC-803`，却在 Methods 明确宣称其购自 ATCC 且「未使用任何 ICLAC 误认细胞系」；另一篇 *Nature Communications* (`PMC6814821`) 对 5 株商用细胞购置 STR 证书，却绕过 STR 直接使用获赠的 HeLa 污染系 `GLC-82` 与 `SPC-A1`。
> 3. **L1 硬性引物/shRNA 错靶率丝毫未降、稳居 ~10%**：共核实 **9 篇**硬性 L1 错靶论文（占含序列论文 **9.68%**，共 **22 组**硬性错靶试剂），若计入单碱基缺失错字（`SEQUENCE_TYPO_1NT_INDEL`）则为 **11 篇**（**11.83%**，共 **25 组**试剂），与 2010–2018 年（9.24%）及 2021–2026 年（硬性 8.05% / 含错字 10.34%）完全持平，且全部 **11 篇**目前均**未被撤稿**！

---
## 一、样本池与清洗统计（2019–2020）

- **PMC OA 初始下载**：218 篇（`2019:2020[dp]`，医学 `81525*–82025*` + 生科 `31525*–32025*`）
- **杰青资助号核验通过**：203 篇（剔除非杰青编号碰撞 15 篇）
- **剔除撤稿/异常记录**：9 篇（含 PubMed 撤稿/关注声明 3 篇 + 勘误/非正文记录），另剔除年份越界 3 篇
- **最终严格未撤稿队列**：**191 篇**（2019 年 92 篇、2020 年 99 篇；研究论著 182 篇、综述 9 篇；医学部 120 篇、生命科学部 74 篇，含双学部交叉 3 篇）
- **核酸序列提取规模**：93 篇含序列论文，共 2,075 条序列（去重 2,017 条；其中 55 篇论文的 128 份 BioC 附件贡献 1,407 条）

## 二、2019 vs 2020 年度核心指标对比

| 年份 | 扫描论文 | 研究论著 | 含序列论文 | ICLAC T1 论文 (全样本%) | ICLAC T1 (论著%) | ICLAC T1 实例 | 硬性 L1 论文 (含序列%) | 含错字 L1 论文 (含序列%) | L1 试剂错靶数 (硬/总) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 92 | 87 | 50 | 8 (8.7%) | 9.2% | 11 | 4 (8.0%) | 5 (10.0%) | 7 / 9 |
| 2020 | 99 | 95 | 43 | 2 (2.02%) | 2.11% | 5 | 5 (11.63%) | 6 (13.95%) | 15 / 16 |
| **2019–2020 合计** | **191** | **182** | **93** | **10 (5.24%)** | **5.49%** | **16** | **9 (9.68%)** | **11 (11.83%)** | **22 / 25** |

## 三、100% 人工核实的 L1 引物/shRNA 错误清册（零假阳性，全部未撤稿）

| 编号 | 级别 | 年份 | PMCID / 期刊 | 机构 & 杰青号 | 错靶类型 | 宣称靶标 | 实际 BLAST 命中（扩增子） | 核心碱基证据 |
|---|---|---:|---|---|---|---|---|---|
| W2-L1-01 | 硬性 L1 | 2019 | `PMC6381187`<br>Bone Research | 南方医科大学 (Southern Med. Univ.)<br>`81625015` | `WRONG_GENE_AND_SPECIES_MISMATCH` | mouse **ACAN (Acan)** | human **GAPDH** (`226`) | F: 19/19 nt (0mm, +) & R: 20/20 nt (0mm, -) form a 226 bp canonical human GAPDH amplicon; 0 hit on mouse Acan (paper studies mouse ATDC5 chondrocytes & C57BL/6J mice; Col2/MMP13/GAPDH in same sentence are mouse). |
| W2-L1-02 | 硬性 L1 | 2019 | `PMC6381187`<br>Bone Research | 南方医科大学 (Southern Med. Univ.)<br>`81625015` | `SPECIES_MISMATCH` | mouse **Col10 (Col10a1)** | rabbit (Oryctolagus cuniculus) **COL10A1 (rabbit)** (`319`) | F: 20/20 nt (0mm, +639..658) & R: 20/20 nt (0mm, -957..938) form an exact 319 bp Rabbit (Oryctolagus cuniculus) COL10A1 amplicon; 5/20 mm (F) & 3/20 mm (R) to mouse Col10a1 with 0 genomic hit on mouse Col10a1 locus. |
| W2-L1-03 | 硬性 L1 | 2019 | `PMC6530380`<br>Frontiers in Genetics | 中国科学技术大学 (USTC)<br>`31725016` | `WRONG_GENE` | human **LOC200772 (UICLM)** | human **FAM83F (LOC100130899)** (`101 (claimed 135)`) | Verbatim copy-paste of row above (LOC100130899, chr22q13.1): F 20/20 (0mm) & R 20/20 (0mm) amplify 101 bp of human FAM83F (Table 1 claims 135 bp); 0 hit on LOC200772/UICLM (chr2q37.3). |
| W2-L1-04 | 硬性 L1 | 2019 | `PMC6530380`<br>Frontiers in Genetics | 中国科学技术大学 (USTC)<br>`31725016` | `WRONG_GENE` | human **LNC-FENDRR (FENDRR)** | human **UICLM (LOC200772)** (`135 (claimed 141)`) | Downward 1-row shift from LOC200772: F 20/20 (0mm, +511..530) & R 20/20 (0mm, -645..626) amplify 135 bp of human UICLM (NCBI GeneID 200772, chr2q37.3); 0 hit on FENDRR (chr16q24.1). |
| W2-L1-05 | 硬性 L1 | 2019 | `PMC6685704`<br>eLife | 清华大学 (Tsinghua Univ.)<br>`31825014` | `WRONG_GENE` | human **ALP (bone ALPL)** | human **ALPP (placental ALP)** (`81`) | Used for human femur bone osteoporosis qRT-PCR (Fig 7c), where mouse Alp in same file correctly targets bone Alpl (0mm/0mm); yet human ALP pair amplifies placental ALPP (chr2q37.1, 81 bp, 0mm/0mm) with 5/20 mm (F) & 4/19 mm (R) to bone ALPL (chr1p36.12). |
| W2-L1-06 | 1bp 缺失错字 | 2019 | `PMC6685704`<br>eLife | 清华大学 (Tsinghua Univ.)<br>`31825014` | `SEQUENCE_TYPO_1NT_INDEL` | mouse **Piezo1** | mouse **Piezo1 (1-nt deletion typo)** (`NONE (1-nt del in F)`) | F omits 1 nt ('A' at pos 16) relative to mouse Piezo1 ENSMUST00000067252 (TCATCATCCTTAACC[A]CATGGTG), yielding 0 full-length transcript hit (15/22 align only) while R matches mouse Piezo1 22/22 (0mm). |
| W2-L1-07 | 1bp 缺失错字 | 2019 | `PMC6794841`<br>Molecular Cancer | 中山大学 (Sun Yat-sen Univ.)<br>`81525020` | `SEQUENCE_TYPO_1NT_INDEL` | human **GAPDH** | human **GAPDH (1-nt deletion typo)** (`NONE (1-nt del in R)`) | R omits 1 nt ('G' at pos 5) relative to canonical human GAPDH reverse primer TGCT[G]TAGCCAAATTCGTTG (ENST00000229239.10), yielding only 15/19 match (eff_mm=4) and no valid in-silico amplicon. |
| W2-L1-08 | 硬性 L1 | 2019 | `PMC6857059`<br>Theranostics | 中国科学院 (CAS)<br>`81625022` | `WRONG_GENE` | mouse **Ep300 (p300)** | mouse **Crebbp (CBP)** (`N/A (shRNA)`) | BOTH shEp300#1 (21/21, 0mm, pos 843) & shEp300#2 (21/21, 0mm, pos 1344) match mouse Crebbp (CBP) exactly, with 6/21 and 7/21 mismatches to mouse Ep300 (yet Table S1 & Figs 2D/3A claim Ep300 knockdown in RAW264.7 cells). |
| W2-L1-09 | 硬性 L1 | 2019 | `PMC6857059`<br>Theranostics | 中国科学院 (CAS)<br>`81625022` | `NO_MATCH_NONSENSE` | mouse **Tnf (Tnfα)** | none (non-targeting) **NO_MATCH (0 hit Tnf / refseq_rna / mouse nt)** (`NONE`) | 0 hit on mouse Tnf exons or genomic locus (NC_000083.7, >=7/19 mm), 0 hit on human TNF, 0 significant hit in NCBI refseq_rna across all species or Mus musculus nt (RID J2Y00FDE014 & J2Y3X658014); non-targeting zombie primer pair. |
| W2-L1-10 | 1bp 缺失错字 | 2020 | `PMC7136961`<br>EMBO Molecular Medicine | 首都医科大学 (Capital Med. Univ.)<br>`81825008` | `SEQUENCE_TYPO_1NT_INDEL` | mouse **GAPDH (Gapdh)** | mouse **Gapdh (1-nt deletion typo)** (`NONE (112bp if 'T' restored)`) | R omits 1 nt ('T' at pos 16) relative to canonical mouse Gapdh primer TCTCCAGGCGGCACG[T]CAGA (restoring 'T' yields exact 112 bp 0mm/0mm mouse Gapdh amplicon; as published, eff_mm>=4 on both human & mouse). |
| W2-L1-11 | 硬性 L1 | 2020 | `PMC7237740`<br>Frontiers in Cell and Developmental Biology | 南京医科大学 (Nanjing Med. Univ.)<br>`81725001` | `WRONG_GENE` | human **human BRG1 (SMARCA4)** | human **ARL6IP5** (`117`) | F: 21/21 (0mm, +326..346) & R: 21/21 (0mm, -541..521) amplify 117 bp of human ARL6IP5 (JWA, chr3p14.1); 0 hit on SMARCA4/BRG1 (chr19p13.2; mouse Brg1 in same paragraph correctly targets Smarca4 91 bp 0mm/0mm). |
| W2-L1-12 | 硬性 L1 | 2020 | `PMC7305295`<br>Protein & Cell | 中国科学院 (CAS)<br>`81625009` | `WRONG_GENE` | human **MCP1 (CCL2)** | human **CCL20** (`102`) | Upward 1-row Excel shift: F 24/24 (0mm) & R 21/21 (0mm) amplify 102 bp of human CCL20; 0 hit on CCL2/MCP1. |
| W2-L1-13 | 硬性 L1 | 2020 | `PMC7305295`<br>Protein & Cell | 中国科学院 (CAS)<br>`81625009` | `WRONG_GENE` | human **CCL20** | human **IL1A** (`51`) | Upward 1-row Excel shift: F 21/21 (0mm) & R 23/23 (0mm) amplify 51 bp of human IL1A; 0 hit on CCL20. |
| W2-L1-14 | 硬性 L1 | 2020 | `PMC7305295`<br>Protein & Cell | 中国科学院 (CAS)<br>`81625009` | `WRONG_GENE` | human **IL1A** | human **IL1B** (`51`) | Upward 1-row Excel shift: F 20/20 (0mm) & R 20/20 (0mm) amplify 51 bp of human IL1B; 0 hit on IL1A. |
| W2-L1-15 | 硬性 L1 | 2020 | `PMC7305295`<br>Protein & Cell | 中国科学院 (CAS)<br>`81625009` | `WRONG_GENE` | human **IL1B** | human **MMP3** (`51`) | Upward 1-row Excel shift (duplicated verbatim in MMP3 row below): F 20/20 (0mm) & R 22/22 (0mm) amplify 51 bp of human MMP3; 0 hit on IL1B. |
| W2-L1-16 | 硬性 L1 | 2020 | `PMC7305295`<br>Protein & Cell | 中国科学院 (CAS)<br>`81625009` | `WRONG_GENE` | human **CCL5** | human **IFIT1 (ISG56)** (`177`) | Second upward 1-row Excel shift block: F 20/20 (0mm) & R 20/20 (0mm) amplify 177 bp of human IFIT1 (ISG56); 0 hit on CCL5. |
| W2-L1-17 | 硬性 L1 | 2020 | `PMC7305295`<br>Protein & Cell | 中国科学院 (CAS)<br>`81625009` | `WRONG_GENE` | human **ISG56 (IFIT1)** | human **MX1 (MxA)** (`250`) | Upward 1-row Excel shift: F 20/20 (0mm) & R 19/19 (0mm) amplify 250 bp of human MX1 (MxA); 0 hit on IFIT1/ISG56. |
| W2-L1-18 | 硬性 L1 | 2020 | `PMC7305295`<br>Protein & Cell | 中国科学院 (CAS)<br>`81625009` | `WRONG_GENE` | human **MxA (MX1)** | human **NFKBIA (IκBα)** (`135`) | Upward 1-row Excel shift: F 21/21 (0mm) & R 21/21 (0mm) amplify 135 bp of human NFKBIA (IκBα); 0 hit on MX1/MxA. |
| W2-L1-19 | 硬性 L1 | 2020 | `PMC7336305`<br>The Journal of Experimental Medicine | 中国科学院 (CAS)<br>`81825018` | `WRONG_GENE` | mouse **Mouse Ifna4** | mouse **Ifnb1** (`138`) | F: 21/21 (0mm, +82..102) & R: 21/21 (0mm, -219..199) amplify 138 bp of mouse Ifnb1 (distinct from Mouse Ifnb1 row above which amplifies pos 217..340, 124 bp); 0 hit on Ifna4. |
| W2-L1-20 | 硬性 L1 | 2020 | `PMC7336305`<br>The Journal of Experimental Medicine | 中国科学院 (CAS)<br>`81825018` | `WRONG_GENE` | mouse **Mouse Ifit3** | mouse **Ccl22 (reverse primer)** (`NONE (chimeric F/R)`) | F matches mouse Ifit3 (21/21, 0mm), while R GACGGTTATCAAAACAACGCC matches ONLY mouse Ccl22 (21/21, 0mm, -353..333) with 0 hit on Ifit3 -> non-amplifying chimeric pair. |
| W2-L1-21 | 硬性 L1 | 2020 | `PMC7365842`<br>Frontiers in Cell and Developmental Biology | 第四军医大学/空军军医大学 (FMMU)<br>`81625020` | `WRONG_GENE` | human **Bcl-2 (BCL2)** | human **BCL2L15 (pro-apoptotic Bfk)** (`88`) | F: 19/19 (0mm) & R: 21/21 (0mm) amplify 88 bp of human BCL2L15 (pro-apoptotic chr1p13.2 gene); 0 hit on anti-apoptotic BCL2 (chr18q21.33). |
| W2-L1-22 | 硬性 L1 | 2020 | `PMC7365842`<br>Frontiers in Cell and Developmental Biology | 第四军医大学/空军军医大学 (FMMU)<br>`81625020` | `SPECIES_MISMATCH` | human **Caspase3 (CASP3)** | mouse **Casp3 (mouse)** (`73 (mouse)`) | Paper is 100% human (NHKs, HaCaT, PIG1); yet Caspase3 primers target Mouse Casp3 (73 bp, F 1mm / R 0mm) with >=6 mismatches to human CASP3 (0 human amplicon). |
| W2-L1-23 | 硬性 L1 | 2020 | `PMC7365842`<br>Frontiers in Cell and Developmental Biology | 第四军医大学/空军军医大学 (FMMU)<br>`81625020` | `SPECIES_MISMATCH` | human **Cleaved-caspase3 (no distinct mRNA)** | rat (Rattus norvegicus) **Casp3 (rat)** (`231 (rat)`) | Cleaved-caspase3 is a proteolytically cleaved protein with no separate mRNA; BOTH F (22/22, 0mm, +246..267) & R (22/22, 0mm, -476..455) are exact Rat (Rattus norvegicus) Casp3 primers (231 bp) with 2mm/3mm to human CASP3. |
| W2-L1-24 | 硬性 L1 | 2020 | `PMC7365842`<br>Frontiers in Cell and Developmental Biology | 第四军医大学/空军军医大学 (FMMU)<br>`81625020` | `WRONG_GENE` | human **TYR (tyrosinase)** | human **BAX (reverse primer copy-pasted as TYR F)** (`NONE (chimeric F/R)`) | TYR forward primer CCAGCCCATGATGGTTCTGAT is verbatim copy-pasted from Bax Reverse in the same sentence (21/21 0mm on human BAX minus strand; 0 hit on TYR), paired with valid TYR R -> non-amplifying chimeric pair. |
| W2-L1-25 | 硬性 L1 | 2020 | `PMC7507386`<br>EMBO Reports | 复旦大学 (Fudan Univ.)<br>`31525008;81725004` | `WRONG_GENE` | human **FOXP3** | human **EOMES (Eomesodermin)** (`174`) | F: 20/20 (0mm, +1554..1573) & R: 20/20 (0mm, -1727..1708) amplify 174 bp of human EOMES (T-box effector TF on chr3p24.1); 0 hit on FOXP3 (Treg master TF on chrX; USP44/USP7/GAPDH in same sentence all hit human 0mm/0mm). |

### 典型重灾案例剖析
- **`PMC7305295` (*Protein & Cell*, 2020, CAS/BIG)**：附件 Excel 引物表（`13238_2020_728_MOESM2_ESM.xlsx`）存在两段连续的「整行上移错位」，导致 **7 对人类 qPCR 引物全部 0mm 精准错靶**（`MCP1→CCL20`、`CCL20→IL1A`、`IL1A→IL1B`、`IL1B→MMP3`[与下移 MMP3 重复]、`CCL5→IFIT1`、`ISG56→MX1`、`MxA→NFKBIA`）。
- **`PMC7365842` (*Frontiers in Cell & Dev. Biol.*, 2020, 第四军医大学西京医院)**：全人源黑素细胞/角质细胞研究（零动物实验），单段 qPCR 引物同时集齐 **4 项硬性 L1 错误**：`Bcl-2` 错靶促凋亡基因 `BCL2L15`（88bp, 0mm）、`Caspase3` 实为**小鼠 `Casp3`**（73bp）、生物学上不存在独立 mRNA 的 `Cleaved-caspase3` 实为**大鼠 `Casp3`**（`NM_001436899.1`, 231bp, 0/22+0/22 完美命中！）、`TYR` 正向引物直接复制粘贴了同段 `Bax` 反向引物导致嵌合失配（另 `MITF-F` 含非法简并碱基 `R`）。
- **`PMC6381187` (*Bone Research*, 2019, 南方医科大学)**：全小鼠骨关节炎研究，单段引物出现**三物种拼装**——`ACAN` 实为**人类 `GAPDH`**（226bp, 0mm/0mm），紧邻的 `Col10` 实为**家兔 (*Oryctolagus cuniculus*) `COL10A1`**（`XM_051854386.3`, 319bp, 0/20+0/20 完美命中；与小鼠 `Col10a1` 差 5bp/3bp）！（该文 2019 与 2025 年两次 Correction 仅更正拼图，均未修正引物错误。）
- **`PMC6857059` (*Theranostics*, 2019, 中科院上海药物所 / 上海交大新华医院 — 双料命中论文)**：不仅使用未披露的 HeLa 污染系 `L-02`，而且 Table S1 宣称用于敲低 `Ep300` 的两条 shRNA（`shEp300#1`、`shEp300#2`）均 21/21 0mm 精准命中同源基因 **`Crebbp` (`CBP`)**（与 `Ep300` 差 6–7bp），且 Table S2 的 `Tnf` 引物在全库 `refseq_rna` 与小鼠 `nt` 均零命中（僵尸非靶向引物）。
- **`PMC7336305` (*J. Exp. Med.*, 2020, 中科院上海营养与健康所)**：`Mouse Ifna4` 引物 0mm/0mm 实扩增 **`Ifnb1`**（138bp，且与其上一行 `Ifnb1` 扩增不同区段），`Mouse Ifit3` 反向引物 0mm 实命中 **`Ccl22`** 造成嵌合失配。
- **`PMC7507386` (*EMBO Reports*, 2020, 复旦大学/上海交大/CAS)**：研究 Treg 核心转录因子 `FOXP3`，其 `FOXP3-F/R` 却 0mm/0mm 精准扩增效应 T 细胞转录因子 **`EOMES`**（174bp）。
- **`PMC6685704` (*eLife*, 2019, 清华大学)**：人骨质疏松股骨标本 `ALP` qPCR 引物 0mm/0mm 错靶**胎盘型碱性磷酸酶 `ALPP`**（2 号染色体，而非 1 号染色体骨型 `ALPL`，同表小鼠 `Alp` 正确靶向 `Alpl`），且小鼠 `Piezo1-F` 存在 1bp 缺失错字。
- **`PMC6530380` (*Frontiers in Genetics*, 2019, 中国科大)**：Table 1 向下错行导致 `LOC200772 (UICLM)` 误复制上行 `LOC100130899 (FAM83F)` 引物，而真正的 `UICLM` 引物（135bp）下移至 `LNC-FENDRR` 行。

## 四、未披露 ICLAC Table-1 误认细胞系清册与「STR/ICLAC 认证悖论」

| 年份 | PMCID / 期刊 | 机构 & 杰青号 | 误认细胞系 (Table 1) | 实际污染源 | 正文频次 | STR / ICLAC 认证悖论核查 |
|---:|---|---|---|---|---:|---|
| 2019 | `PMC6376462`<br>Theranostics | 军事医学科学院/解放军总医院 (AMMS/PLAGH)<br>`81625010` | **BEL-7404** (`BEL-7404`) | HeLa | 1 | 未披露（无 STR 声明） |
| 2019 | `PMC6376462`<br>Theranostics | 军事医学科学院/解放军总医院 (AMMS/PLAGH)<br>`81625010` | **SMMC-7721** (`SMMC-7721`) | HeLa | 2 | 未披露（无 STR 声明） |
| 2019 | `PMC6457570`<br>PLoS Pathogens | 中国科学院 (CAS)<br>`31725026` | **EPC** (`EPC`) | Unknown | 28 | 未披露（无 STR 声明） |
| 2019 | `PMC6729091`<br>Cancer Cell International | 中山大学 (Sun Yat-sen Univ.)<br>`81625017` | **L-02** (`L02`) | HeLa | 2 | 未披露（无 STR 声明） |
| 2019 | `PMC6729091`<br>Cancer Cell International | 中山大学 (Sun Yat-sen Univ.)<br>`81625017` | **SMMC-7721** (`SMMC-7721`) | HeLa | 1 | 未披露（无 STR 声明） |
| 2019 | `PMC6764945`<br>Nature Communications | 中国医学科学院/北京协和医学院 (CAMS/PUMC)<br>`31725013` | **MGC-803** (`MGC-803`) | Hybrid, HeLa / unknown | 52 | ⚠️ ICLAC/ATCC 虚假声明悖论：Methods 明确宣称 MGC-803 购自 ATCC（ATCC 从未保藏 MGC-803）且宣称「本研究未使用任何 ICLAC/NCBI Biosample 误认细胞系」，但全文 52 次使用 ICLAC Table-1 HeLa 杂交系 MGC-803！ |
| 2019 | `PMC6779874`<br>Cell Death & Disease | 南开大学 (Nankai Univ.)<br>`81625021` | **U-118 MG** (`U118MG`) | U-138 MG | 12 | 未披露（无 STR 声明） |
| 2019 | `PMC6783512`<br>Frontiers in Oncology | 南开大学 (Nankai Univ.)<br>`81625021` | **U-118 MG** (`U118MG`) | U-138 MG | 28 | ⚠️ ATCC 溯源悖论：Methods 宣称 U118MG、U87MG、SHG-44 等均购自 ATCC（其中 U-118 MG 为 ICLAC Table-1 U-138 MG 污染系，U-87 MG 为 Table-2 未知来源系，且 SHG-44 并非 ATCC 细胞系）。 |
| 2019 | `PMC6814821`<br>Nature Communications | 中国科学院 (CAS)<br>`31525014` | **GLC-82** (`GLC-82`) | HeLa | 4 | ⚠️ 选择性 STR 绕过悖论：Methods 明确对 5 株商用肺癌细胞购买了 Cobioer STR 鉴定证书，却对他人馈赠的 GLC-82 与 SPC-A1（均为 ICLAC Table-1 HeLa 污染系）跳过 STR 鉴定直接发表于 Nature Communications！ |
| 2019 | `PMC6814821`<br>Nature Communications | 中国科学院 (CAS)<br>`31525014` | **SPC-A1** (`SPC-A1`) | HeLa | 4 | ⚠️ 选择性 STR 绕过悖论：Methods 明确对 5 株商用肺癌细胞购买了 Cobioer STR 鉴定证书，却对他人馈赠的 GLC-82 与 SPC-A1（均为 ICLAC Table-1 HeLa 污染系）跳过 STR 鉴定直接发表于 Nature Communications！ |
| 2019 | `PMC6857059`<br>Theranostics | 中国科学院 (CAS)<br>`81625022` | **L-02** (`L02`) | HeLa | 2 | 未披露（无 STR 声明） |
| 2020 | `PMC7649419`<br>Frontiers in Immunology | 中国科学院 (CAS)<br>`31725026` | **EPC** (`EPC`) | Unknown | 28 | 未披露（无 STR 声明） |
| 2020 | `PMC7971137`<br>The Journal of Experimental Medicine | 中国科学院 (CAS)<br>`81725008;81725014` | **AZ521** (`AZ-521`) | HuTu 80 | 1 | 未披露（无 STR 声明） |
| 2020 | `PMC7971137`<br>The Journal of Experimental Medicine | 中国科学院 (CAS)<br>`81725008;81725014` | **BGC-823** (`BGC-823`) | HeLa | 1 | 未披露（无 STR 声明） |
| 2020 | `PMC7971137`<br>The Journal of Experimental Medicine | 中国科学院 (CAS)<br>`81725008;81725014` | **MGC-803** (`MGC-803`) | Hybrid, HeLa / unknown | 1 | 未披露（无 STR 声明） |
| 2020 | `PMC7971137`<br>The Journal of Experimental Medicine | 中国科学院 (CAS)<br>`81725008;81725014` | **MKN28** (`MKN-28`) | MKN74 | 1 | 未披露（无 STR 声明） |

## 五、100% 闭环假阳性过滤拆解（Zero-FP 透明审计）

### 1. 原始 566 条 L1 候选序列全量去向
| 分类标签 | 序列数 | 占比 | 典型示例说明 |
|---|---:|---:|---|
| `FP_NON_HUMAN_MOUSE_OR_VIRAL` | 240 | 42.4% | 非人鼠模式生物/病毒/细菌序列（血吸虫、鱼类 SVCV/GCRV/大黄鱼、伯克霍尔德菌、恒河猴、ZIKV/HEV/HPIV3） |
| `FP_GENOMIC_CHIP_CLONING_OR_CRISPR` | 139 | 24.6% | 基因组/ChIP-qPCR/DRIP-qPCR/小鼠基因分型/CRISPR sgRNA/酶切克隆/密码子优化/circRNA 反向剪接位点 |
| `FP_TABLE_OR_PROSE_LABEL_BLEED` | 65 | 11.5% | PDF/BioC 表格错列或正文虚词抓取偏移（含全部 4 条 NC_TARGETS_REAL_GENE 漂移） |
| `VERIFIED_L1` | 41 | 7.2% | 人工核实确认为真正 L1 错靶/错物种/无靶/1bp缺失序列（另人工复核找回对应配对引物） |
| `FP_SMALL_RNA_MIRNA_RRNA_OR_REPEAT` | 38 | 6.7% | miRNA isomiR 测序表/茎环引物/U6/18S rRNA/LINE1 逆转座子重复序列 |
| `FP_MULTI_SPECIES_DOC_INFERENCE` | 23 | 4.1% | 人鼠双物种论文中的文档级默认物种推断偏移（有效人源或鼠源引物） |
| `FP_GENE_ALIAS_OR_SYMBOL_NORM` | 14 | 2.5% | 旧 LOC 合并（LOC100130899→FAM83F）/基因别名（Synaptophysin→SYP, IL-7→Il7r, circRNA 亲本基因） |
| `BORDERLINE_CONSERVATIVELY_EXCLUDED` | 6 | 1.1% | 保守剔除边界项（`PMC6685704` hMMP9 落于 MMP9 基因内含子/SLC12A5-AS1 重叠区；`PMC7210294` ChIP-qPCR 同向复制） |

### 2. 原始 53 条 ICLAC 候选命中全量去向
| 分类标签 | 命中数 | 占比 | 明细 |
|---|---:|---:|---|
| `FP_TOKEN_SUBSTRING_COLLISION` | 32 | 60.4% | 词元/子串碰撞假阳性：`YAP`×7, `HEK`×5, `CCL3`×4, `SH-2`×3, `Grey`×3, `MCF-7/AdrR`×2, `BT-B`×1, `LT-1`×1, `McCoy`×1, `Mash-1`×1, `NS-3`×1, `CAC2`×1, `CaVe`×1, `AKI`×1 |
| `VERIFIED_ICLAC_TABLE1_UNDISCLOSED` | 16 | 30.2% | 确认为实验实际使用的未披露 ICLAC Table-1 误认细胞系（覆盖 10 篇研究论著） |
| `EXCLUDED_TABLE2_AUTHENTIC_STOCK_STANDARD` | 2 | 3.8% | ICLAC Table-2 明确购自 ATCC 正品库标准系（`PMC6524247` `J-82`、`RT4`） |
| `EXCLUDED_REVIEW_ARTICLE_CITATION` | 2 | 3.8% | 综述文献引用剔除（`PMC8454568` `SMMC-7721`、`Tca8113`） |
| `VERIFIED_ICLAC_TABLE2_CONTAMINATED_RISK` | 1 | 1.9% | ICLAC Table-2 未知来源高风险系（`PMC6783512` `U-87 MG`，该文已在 T1 计入 `U-118 MG`） |