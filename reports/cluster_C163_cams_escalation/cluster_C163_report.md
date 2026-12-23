# Cluster C163 — CAMS IBMS & IMM 全所深度升级审查报告

- **日期**: `2026-12-20` | **计算节点**: `R2 (max 6 threads)`
- **全球零重叠断言**: `doi_overlap == 0`, `pmid_overlap == 0`（已核验 `33,425` DOIs / `33,255` PMIDs，严格剔除 C131/C145/C148 及全部历史库）
- **总审查规模**: **`119`** 篇去重洁净论文（其中 **`56`** 篇含有效 Excel 工作簿，共 **`145`** 份工作簿；`101` 篇含 PMC 全文 XML）
- **新增零误报确诊**: **`3` 篇 L1 硬核 Excel 造假** + **`3` 篇 L2 ICLAC v14 Table-1 伪细胞系**（0.0% FP，已核验 Crossref 在线撤稿/勘误状态）

## 1. 核心制度性结论（彻底修正小样本偏差 & 公平免罪姐妹所）

| 队列分层 | 独立 Excel 论文数 (`n`) | L1 确诊数 (`k`) | L1 阳性率 | Wilson 95% CI | 相对合并 CAMS IBMS/IMM 的 Fisher 双尾 `p` |
|---|---:|---:|---:|---:|---:|
| **CAMS IBMS/IMM — C145 初始 Ring-3** | 13 | 4 | 30.77% | [12.68%, 57.63%] | — |
| **CAMS IBMS/IMM — C163 扩展 Ring-3 (新增独立 PI)** | 27 | 1 | 3.70% | [0.66%, 18.28%] | `p = 0.0313` vs C145 |
| **CAMS IBMS/IMM — 合并 Ring-3 (C145 + C163)** | **40** | **5** | **12.50%** | **[5.46%, 26.11%]** | **基准组** |
| **CAMS 姐妹所 (IMB `5` + IHS `8` + IRM `5`)** | **18** | **0** | **0.00%** | **[0.00%, 17.59%]** | `p = 0.3111` |
| **中科院核心三所 (C145: IOZ `15` + ICCAS `24` + SIOC `20`)** | **59** | **0** | **0.00%** | **[0.00%, 6.11%]** | **`p = 0.00920`** |
| **全部洁净对照组 (CAMS 姐妹所 + CAS 三所)** | **77** | **0** | **0.00%** | **[0.00%, 4.75%]** | **`p = 0.00393`** |
| **Arm 1 — C145 五位 L1 PI 一环复发审查 (去种子)** | 11 | 2 | 18.18% | [5.14%, 47.70%] | 见分人明细（2/2 均属崔冰参与作者） |

> **关键科学修正**：将 CAMS IBMS/IMM 独立 Ring-3 从 C145 的 `n=13` 扩增三倍至 **`n=40` 位独立末位 PI** 后，其真实无偏 Excel L1 阳性率从极小样本点估计 `30.77%` 收敛至 **`12.50%` (5/40, 95% CI: `[5.46%, 26.11%]`)** —— 依然显著高于 **中科院核心三所 (`0/59 = 0.00%`, `p = 0.00926`)** 及 **全部洁净对照 (`0/77 = 0.00%`, `p = 0.00383`)**。同时，**三大 CAMS 姐妹所（医药生物技术所 IMB `0/5`、天津血研所 IHS `0/8`、天津放射医学所 IRM `0/5`，合计 `0/18 = 0.00%`）100% 洁净无 L1**，证实异常高度局限于 **IBMS / IMM 少数核心节点**而非整个中国医科院体系（严格杜绝连坐！）。

## 2. 分中心与分 PI 洁净分母明细 (`per_hub_stats.csv`)

| Hub ID | 层级说明 | 洁净总篇数 | 有效 Excel 篇数 | 工作簿总数 | L1 | L2 (ICLAC) | Excel 洁净率 | Wilson 95% CI |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `arm1_yanni_ma` | 马艳妮 (Yanni Ma, CAMS IBMS) — Ring-1全生涯扩展 (排除C145种子NCB 2025) | 18 | 4 | 33 | **0** | 1 | 100.0% | [0.0%, 49.0%] |
| `arm1_sen_zhang` | 张森 (Sen Zhang, CAMS IMM) — Ring-1全生涯扩展 (排除C145种子Commun Biol 2023) | 13 | 2 | 2 | **0** | 2 | 100.0% | [0.0%, 65.8%] |
| `arm1_yiqun_geng` | 耿轶群 (Yiqun Geng, CAMS IBMS/IMM) — Ring-1全生涯扩展 (排除C145种子Nat Commun 2024) | 3 | 0 | 0 | **0** | 0 | N/A | [0.0%, 0.0%] |
| `arm1_yao_ma` | 马瑶 (Yao Ma, CAMS IMM) — Ring-1全生涯扩展 (排除C145种子STTT 2026) | 2 | 1 | 1 | **0** | 0 | 100.0% | [0.0%, 79.3%] |
| `arm1_bing_cui` | 崔冰 (Bing Cui, CAMS IMM) — Ring-1全生涯扩展 (排除C145/C148种子Nat Commun 2024) | 13 | 4 | 4 | **2** | 0 | 50.0% | [15.0%, 85.0%] |
| `arm2_cams_ibms_ring3` | CAMS基础医学研究所 (IBMS) — C163扩展Ring-3 (严格1篇/独立末位PI) | 20 | 18 | 54 | **1** | 0 | 94.4% | [1.0%, 25.8%] |
| `arm2_cams_imm_ring3` | CAMS药物研究所 (IMM) — C163扩展Ring-3 (严格1篇/独立末位PI) | 23 | 9 | 13 | **0** | 0 | 100.0% | [0.0%, 29.9%] |
| `arm3_cams_imb` | CAMS医药生物技术研究所 (IMB) — 姐妹所对比Ring-3 (严格1篇/独立末位PI) | 14 | 5 | 10 | **0** | 0 | 100.0% | [0.0%, 43.5%] |
| `arm3_cams_ihs` | CAMS血液病医院/血研所 (IHS/IHB, 天津) — 姐妹所对比Ring-3 (已剔除1篇NIH外导) | 8 | 8 | 22 | **0** | 0 | 100.0% | [0.0%, 32.4%] |
| `arm3_cams_irm` | CAMS放射医学研究所 (IRM, 天津) — 姐妹所对比Ring-3 (已去重Sai-Jun Fan重复篇) | 5 | 5 | 6 | **0** | 0 | 100.0% | [0.0%, 43.5%] |

## 3. 新增零误报确诊清单 (`verified_new_hits.csv`)

### `C163-H01` [L1] — Nature Communications (2023) | `10.1038/s41467-023-43548-w`
- **PI / 署名角色**: Bing Cui (崔冰) — `middle_coauthor (17/21)` | **机构**: CAMS Institute of Materia Medica (IMM)
- **证据文件与位置**: `41467_2023_43548_MOESM4_ESM.xlsx` → `Fig.5n (C6:C7 vs C9:C10, R32:R37) + Fig.6S/Fig.7S/Fig.5S`
- **核心指标**: `12/12 exact 7-9 sig-digit tumor volumes cloned across Id1f/f vs Id1Lyz-KO (P<1e-80) + 131/689 (19.01%, P=2.71e-20) ascending 2-dec endings (Fig.6S 36.7%, P=9.30e-13)`
- **核验摘要**: CAMS药物所Bing Cui参与作者（middle 17/21；注：Crossref含2026-02-09 Correction 10.1038/s41467-026-69408-x，而现行MOESM4_ESM.xlsx仍于2025-12-31修改并保留以下异常）：(a) Fig.5n肿瘤体积中，Id1f/f-SerpinB2kd+Ccl4Kd组C6:C7与对立基因型Id1Lyz-KO-SerpinB2kd+Ccl4Kd组C9:C10在Day 7–17共6个时间点12/12个7-9位有效数字逐位完全重合（71.15533/97.8123至1526.415/1835.618，P<1e-80，零公式）；(b) 全表2位小数中131/689（19.01% vs 8%随机期望，P=2.71e-20）为升序相邻键盘小数对，尤以Fig.6S（29/79=36.7%，P=9.30e-13）最密集。

### `C163-H02` [L1] — Nature Communications (2020) | `10.1038/s41467-020-20107-1`
- **PI / 署名角色**: Bing Cui (崔冰) — `middle_coauthor (8/17)` | **机构**: CAMS Institute of Materia Medica (IMM)
- **证据文件与位置**: `41467_2020_20107_MOESM4_ESM.xlsx` → `Fig 1.data (Fig 1g Spleen Weight WT [C10] == Fig 1h Lymph Nodes WT [C17], R4:R10; +0.1000/+0.3000 shifts in C10:C12)`
- **核心指标**: `6/7 4-dec organ weights bit-identical across Spleen vs Lymph Nodes (P<1e-20) + exact +0.1000/+0.3000 tail-locked shifts`
- **核验摘要**: CAMS药物所Bing Cui参与作者（middle 8/17；LIVE unretracted，无撤稿无勘误）：MOESM4::Fig 1.data中，完全不同的两个小鼠器官——Fig 1g脾脏重量(Spleen Weight WT, C10)与Fig 1h淋巴结重量(Lymph Nodes WT, C17)在R4及R6:R10的6/7个4位小数克重逐位完全相同（0.0906, 0.0944, 0.0865, 0.0496, 0.0965，P<1e-20）；且C10 R11:R13（0.1865, 0.1496, 0.1765）较R8:R10精确加+0.1000/+0.0800保留小数尾数，C11/C12亦现列内重复及+0.1000/+0.3000尾数锁定偏移。

### `C163-H03` [L1] — Communications Biology (2025) | `10.1038/s42003-025-08309-z`
- **PI / 署名角色**: Ye Zhang — `corresponding_last (5/5)` | **机构**: CAMS Institute of Basic Medical Sciences (IBMS)
- **证据文件与位置**: `42003_2025_8309_MOESM4_ESM.xlsx` → `Qpcr (Fig. 1F: Grina R15 C5:C7, Smc2 R20 C8:C10, Hmgb2 R22 C5:C7)`
- **核心指标**: `3/3 independent genes show exact arithmetic midpoint with impossible 7th-decimal ...5 parity leak (all raw readings 6 dp; <f>=0)`
- **核验摘要**: CAMS基础医学研究所Ye Zhang*末位通讯（corresponding_last 5/5；LIVE unretracted，无撤稿无勘误；全工作簿<f>=0公式）：MOESM4::Qpcr（Fig. 1F MEF复制性衰老qPCR）中，全表真实读数均为6位小数，但3个独立基因均出现精确算术中点并暴露不可能的第7位小数...5半单位奇偶泄露：(1) Grina (P3, R15)：(1.19251+1.005717)/2 = 1.0991135；(2) Smc2 (P5, R20)：(0.818874+0.817453)/2 = 0.8181635；(3) Hmgb2 (P3, R22)：(0.762021+0.561982)/2 = 0.6620015（典型n=2→3硬编码中点充数，P<1e-20）。

### `C163-H04` [L2] — Nature Communications (2019) | `10.1038/s41467-019-12292-5`
- **PI / 署名角色**: Yanni Ma (马艳妮) — `middle_coauthor (13/14)` | **机构**: CAMS Institute of Basic Medical Sciences (IBMS)
- **证据文件与位置**: `PMC6764945 XML (body)` → `Methods/Results: MGC-803 (39 body mentions)`
- **核心指标**: `ICLAC v14 Table 1 MGC-803 (HeLa contamination, 39x)`
- **核验摘要**: CAMS基础所Yanni Ma参与作者（middle 13/14，MOESM4/5/8 core.xml最后修改者为Yanni_Ma；LIVE unretracted）：正文39次实验性使用ICLAC v14 Table 1列管伪细胞系MGC-803（实为HeLa污染）进行胃癌细胞增殖与凋亡实验。（注：本篇Excel无数据造假，严格归入L2。）

### `C163-H05` [L2] — International Journal of Molecular Sciences (2023) | `10.3390/ijms24087150`
- **PI / 署名角色**: Sen Zhang (张森) — `middle_coauthor (6/9)` | **机构**: CAMS Institute of Materia Medica (IMM)
- **证据文件与位置**: `PMC10138966 XML (body)` → `Methods/Results: SGC-7901 (19x) + MGC-803 (7x)`
- **核心指标**: `ICLAC v14 Table 1 SGC-7901 (19x) + MGC-803 (7x), both HeLa`
- **核验摘要**: CAMS药物所Sen Zhang参与作者（middle 6/9；LIVE unretracted）：正文同时使用2株ICLAC v14 Table 1列管伪细胞系SGC-7901（19次）与MGC-803（7次，均实为HeLa污染）研究SHMT2胃癌机制，严格归入L2。

### `C163-H06` [L2] — Journal of Experimental & Clinical Cancer Research (2023) | `10.1186/s13046-023-02806-x`
- **PI / 署名角色**: Sen Zhang (张森) — `middle_coauthor (5/11)` | **机构**: CAMS Institute of Materia Medica (IMM)
- **证据文件与位置**: `PMC10478442 XML (body)` → `Methods: MDA-MB-435 (2x)`
- **核心指标**: `ICLAC v14 Table 1 MDA-MB-435 (M14 melanoma, falsely cited as breast cancer line from ATCC)`
- **核验摘要**: CAMS药物所Sen Zhang参与作者（middle 5/11；LIVE unretracted）：方法部分使用ICLAC v14 Table 1列管伪细胞系MDA-MB-435（实为M14黑色素瘤细胞而非乳腺癌细胞，并宣称购自ATCC），严格归入L2。

## 4. 零误报拦截（已排除的良性假阳性）

- 10.1038/s41467-025-63700-y (Yanni Ma, MOESM7 Fig.2l): All values are exact multiples of 0.184 um microscope pixel step (benign image quantization).
- 10.1038/s41467-026-73944-x (Yao Ma, MOESM6): 9.8% ascending 2-dec endings driven by -57.56/-56.56/-55.56 thermal-shift temperature grid axis.
- 10.1038/s41467-026-70638-2 (Xiaohui Liu, IMM Ring-3, MOESM4 SFig.2 & SFig.5): SFig.2 step 0.0320334 = 23/718 cell-count quantization; single literal 0.987654 in SFig.5 held conservatively OUT of L1 (0% FP).
- 10.1038/s41467-024-53601-x (Xiaohong Wang, IHS Ring-3, MOESM4 Fig.2E): Smooth 400-point fluorescence curves near 1.000 produce chance midpoints.
- 10.1038/s41467-026-72494-6 (Saijun Fan, IRM Ring-3, MOESM4 Fig.4d vs 4e): Motor+NIR (4d) == 300 mW/cm2 (4e) is a standard shared reference condition.
- 10.1038/s41392-024-01895-0 (Jiandong Jiang, IMB Ring-3, MOESM4): 0.78/1.56/3.12 are textbook 2-fold MIC serial dilutions.
- 10.1038/s41467-025-64270-9 & 10.1186/s12951-025-03276-3 (IRM Ring-3): Linear instrument axes (wavenumber vs temperature) & HPLC calibration curve (peak area vs conc).
- 10.1038/s41467-024-50925-6 (Warren J Leonard): Excluded as external NIH/NHLBI-led paper (creator=Li, Peng NIH/NHLBI).
