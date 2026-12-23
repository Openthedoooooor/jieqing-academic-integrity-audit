# Cluster C93 多机构与三环深挖法医审计报告

- **生成时间 (UTC)**：2026-12-16T00:48:30Z
- **覆盖范围**：中山大学药学院 (`Xianzhang Bu*`/`Zhenwei Peng*` 剩余生涯 + 药学院独立三环基线)、北京协和医院血管外科 (`Bao Liu*`/`Zhichao Lai*`/`Wei Sun*`)、厦门大学国家杰青 (`Xin Wang*`)、华中农业大学 (`HZAU`) 独立三环基线、中科院北京基因组所 (`CAS BIG/CNCB`) + 中科院微生物所 (`CAS IM`) 独立三环基线。
- **零重叠强校验**：对照 C1–C92 全部 `62,546` 条 DOI、`39,533` 条 PMCID、`45,410` 条 PMID 合并排除库，程序化断言 **`doi_overlap = 0, pmcid_overlap = 0, pmid_overlap = 0, intra_c93_overlap = 0`**。
- **总计完成规模**：审计 **`84` 篇全新未撤稿开放源数据 Excel 论文 (`386` 个 `.xlsx` 工作簿，含 `.zip`/`.rar` 解压)** + **`166` 篇 OA PMC 全文 XML** (`statcheck` 0 异常、`ICLAC v14` 0 命中、`0-mod-3` qPCR 0 异常、`144` 个组学编号核查)。

## 一、核心发现总览（零误报逐格 OOXML 复核）

- **全队列 Excel L1 检出率**：**`6/84` (`7.14%`, 95% Wilson CI `3.31%–14.72%`)**，非 L1 干净率 **`92.86%` (`78/84`)**；另检出 **`2` 例 L2**（1 例 Excel 临床受试者跨队列重复编号 + 1 例 XML 虚构 GEO 编号及跨领域文献错引）。
- **突破性发现 1 — 中山大学药学院校内结构性梯度显著成立**：排除 `Xianzhang Bu` 与 `Guohui Wan` 后，**中山大学药学院独立三环基线 L1 率高达 `3/16 = 18.75%` (`81.25%` CLEAN)**（2 篇 2025 *Nature Communications* + 1 篇 2026 *Science Advances*），较同校 **中山大学生命科学学院 (`1/60 = 1.67%`, C51) 高出 11.25 倍且达统计学显著 (`Fisher P = 0.0276077`)**，亦显著高于中科院 `BIG+IM` 联合基线 (`0/37 = 0.00%`, `P = 0.0239051`)。
- **突破性发现 2 — 北京中科院六所矩阵惊现 `CAS BIG + CAS IM = 0/37 (0.00%)` 满分洁净双基线**：**`CAS BIG/CNCB` (`0/20 = 0.00%`, `76` 工作簿，2021–2026 PubMed 撤稿 `0/1,067 = 0.0000%`)** 与 **`CAS IM` (`0/17 = 0.00%`, `97` 工作簿，PubMed 撤稿 `3/3,455 = 0.0868%`)** 合计 **`0/37 = 0.00%` (`100.0%` CLEAN, `173` 工作簿)**，在统计上显著低于 **`CAS IGDB` (`4/25 = 16.00%`, `P = 0.0226765`)**、**`CAS CEMPS` (`4/30 = 13.33%`, `P = 0.0357544`)** 及 **`清华大学生命学院` (`4/30 = 13.33%`, `P = 0.0357544`)**。
- **突破性发现 3 — 华中农业大学 (HZAU) `2/20 = 10.00%` (`90.00%` CLEAN) 稳居中位，但 2 例均为 2026 Nature 子刊硬伤**：与武汉同城 `HUST CLST (8.70%)`、`HUST Tongji (8.11%)` 及全国农学 `CAS CEMPS (13.33%)`、`CAS IGDB (16.00%)` 高度一致；但检出 2026 *Nat Commun* (`PMC13645721` `Yuqing He*` 四重异常：`12/12` 单株产量翻倍 + `6/6` 八位小数淀粉中点插补 + 周期循环) 与 2026 *Commun Biol* (`PMC13759519` `Yazhou Chen*` `20/20` 十五位浮点整块克隆)。
- **突破性发现 4 — 协和血管外科二环与厦大王鑫公平核查**：协和血管外科 9 篇非重叠 Excel 中，除 2021 *Front Physiol* (`PMC7894049`, `Yuehong Zheng*` 末位/`Bao Liu` 合作) 存在 WGCNA `Early_Red == Early_Yellow` `70/70` 整块复制 (L1) 外，**与 C72 40/140 患者复制案同一通讯组合 (`Bao Liu* / Zhichao Lai*`) 的 2026 *Clin Exp Med* (`PMC13199203`) 再次出现 `Patient 4 (scRNA-seq) == Patient 12 (Stereo-seq)` 全部 `13/13` 临床指标完全一致**（严守零误报定级 L2，因存在单供体双组学误编号可能）；另 `7/9` 篇干净。厦大 `Xin Wang*` 经严格消歧后 `2/2 (100% CLEAN)`，同人 Retraction Watch 为 `0`；`Xianzhang Bu / Zhenwei Peng` 剩余 15 篇均无公开 Excel（已全量登记 `need_institutional_pdf.csv`）。

## 二、七个子池分项审计统计表（诚实干净分母）

| 子池 ID | 类别 | 新增未撤稿候选 | Excel 审计篇数 (独立末位PI) | 工作簿数 | 需馆藏 PDF | Excel L1 | Excel L1 率 (95% Wilson CI) | Excel 非L1干净率 | L2 (Excel/XML) | Raw 勘误数 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C93_A1a_Bu_Peng_Remaining` | Ring-1 Remaining | 15 | **0** (0) | 0 | 15 | **0** | N/A (0 Excel) | N/A | 0 / 0 | 2 |
| `C93_A1b_SYSU_Pharm_Baseline` | Ring-3 Baseline | 48 | **16** (15) | 55 | 32 | **3** | 18.75% (6.59%–43.01%) | 81.25% (13/16) | 0 / 1 | 3 |
| `C93_A2a_PUMCH_Vasc_BaoLiu` | Ring-1 Escalation | 104 | **9** (4) | 38 | 95 | **1** | 11.11% (1.99%–43.50%) | 88.89% (8/9) | 1 / 0 | 2 |
| `C93_A2b_XMU_XinWang` | Ring-1 Escalation | 24 | **2** (2) | 29 | 22 | **0** | 0.00% (0.00%–65.76%) | 100.00% (2/2) | 0 / 0 | 0 |
| `C93_B1_HZAU_Baseline` | Ring-3 Baseline | 42 | **20** (20) | 91 | 22 | **2** | 10.00% (2.79%–30.10%) | 90.00% (18/20) | 0 / 0 | 0 |
| `C93_B2a_CAS_BIG_Baseline` | Ring-3 Baseline | 52 | **20** (17) | 76 | 32 | **0** | 0.00% (0.00%–16.11%) | 100.00% (20/20) | 0 / 0 | 0 |
| `C93_B2b_CAS_IM_Baseline` | Ring-3 Baseline | 28 | **17** (16) | 97 | 11 | **0** | 0.00% (0.00%–18.43%) | 100.00% (17/17) | 0 / 0 | 1 |
| **联合 `CAS BIG + CAS IM`** | Dual R3 | 80 | **37** (33) | 173 | 43 | **0** | **0.00%** (0.00%–9.41%) | **100.00%** (37/37) | 0 / 0 | 1 |
| **C93 全队列合计** | **All 7 Pools** | **313** | **84** | **386** | **229** | **6** | **7.14%** (3.31%–14.72%) | **92.86%** (78/84) | **1 / 1** | — |

## 三、2021–2026 机构宏观 PubMed 撤稿/勘误与 Retraction Watch 遥测

| 机构 | 2021–2026 PubMed 发文 | 撤稿数 | 撤稿率 | 勘误数 | 勘误率 | 全时段 Retraction Watch |
|---|---:|---:|---:|---:|---:|---:|
| 中山大学药学院 (SYSU Pharm) | 3,376 | 7 | 0.2073% | 62 | 1.8365% | 11 |
| 华中农业大学 (HZAU) | 14,190 | 24 | 0.1691% | 152 | 1.0712% | 69 |
| 中科院北京基因组所 (CAS BIG/CNCB) | 1,067 | 0 | 0.0000% | 22 | 2.0619% | 9 |
| 中科院微生物研究所 (CAS IM，北京) | 3,455 | 3 | 0.0868% | 60 | 1.7366% | 7 |

> 补充：协和血管外科目标作者群全时段 RW = `0`；厦大王鑫 (`Xin Wang`) 人工消歧后同人 RW = `0`（原始 SQLite 3 条命中心理/其他领域同名者 `Yongxin Wang`、`Wenxin Wang`、`Kexin Wang`，已全部排除）。

## 四、四大基准矩阵精确双侧 Fisher 检验

### 4.1 中山大学校内对比矩阵 (SYSU Pharm R3 vs SYSU SLS / SYSMH / Bu+Peng)

| 对照组 A | A 比例 | 对照组 B | B 比例 | 比值比 (OR) | 双侧 Fisher P | 显著性 (P<0.05) |
|---|---:|---|---:|---:|---:|:---:|
| SYSU Pharm R3 (C93, excl. Bu/Wan) | 3/16 (18.75%) | SYSU SLS Clean Combined (C51) | 1/60 (1.67%) | 13.6154 | `0.0276077` | **显著** |
| SYSU Pharm R3 (C93, excl. Bu/Wan) | 3/16 (18.75%) | SYSU SLS Pure R3 (C51) | 1/38 (2.63%) | 8.5385 | `0.0730432` | 不显著 |
| SYSU Pharm R3 (C93, excl. Bu/Wan) | 3/16 (18.75%) | SYSMH Ring-3 (C58) | 6/46 (13.04%) | 1.5385 | `0.683389` | 不显著 |
| SYSU Pharm R3 (C93, excl. Bu/Wan) | 3/16 (18.75%) | Bu+Peng Senior Career (C56+C72) | 2/7 (28.57%) | 0.5769 | `0.621385` | 不显著 |
| SYSU Pharm R3 (C93) | 3/16 (18.75%) | CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | inf | `0.0239051` | **显著** |

### 4.2 武汉同城生命与农医矩阵 (HZAU R3 vs WHU / HUST)

| 对照组 A | A 比例 | 对照组 B | B 比例 | 比值比 (OR) | 双侧 Fisher P | 显著性 (P<0.05) |
|---|---:|---|---:|---:|---:|:---:|
| HZAU R3 (C93) | 2/20 (10.00%) | WHU CLS R3 (C20) | 0/22 (0.00%) | inf | `0.220674` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | WHU SPH R3 (C1) | 0/23 (0.00%) | inf | `0.21041` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | WHU MRI Combined Non-Seed (C20+C42) | 26/114 (22.81%) | 0.3761 | `0.245459` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | HUST CLST R3 All (C59) | 2/23 (8.70%) | 1.1667 | `1.0` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | HUST CLST Strict Wuhan (C59) | 1/21 (4.76%) | 2.2222 | `0.606004` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | HUST Tongji R3 (C13) | 3/37 (8.11%) | 1.2593 | `1.0` | 不显著 |

### 4.3 全国农业与植物科学矩阵 (HZAU R3 vs CAS CEMPS / IGDB / NEIGAE / SICAU)

| 对照组 A | A 比例 | 对照组 B | B 比例 | 比值比 (OR) | 双侧 Fisher P | 显著性 (P<0.05) |
|---|---:|---|---:|---:|---:|:---:|
| HZAU R3 (C93) | 2/20 (10.00%) | CAS CEMPS R3 (C31) | 4/30 (13.33%) | 0.7222 | `1.0` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | CAS IGDB Pure Beijing R3 (C66) | 4/25 (16.00%) | 0.5833 | `0.678087` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | CAS NEIGAE R3 (C50) | 0/8 (0.00%) | inf | `1.0` | 不显著 |
| HZAU R3 (C93) | 2/20 (10.00%) | SICAU Other Labs R3 (C19) | 0/43 (0.00%) | inf | `0.0972862` | 不显著 |

### 4.4 北京中科院六所及顶尖机构收敛矩阵 (CAS BIG+IM 0/37 vs IBP / IOZ / IGDB / CEMCS / CEMPS / Tsinghua / PUMCH)

| 对照组 A | A 比例 | 对照组 B | B 比例 | 比值比 (OR) | 双侧 Fisher P | 显著性 (P<0.05) |
|---|---:|---|---:|---:|---:|:---:|
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | CAS IGDB Pure Beijing R3 (C66) | 4/25 (16.00%) | 0.0 | `0.0226765` | **显著** |
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | CAS IOZ Pure Beijing R3 (C48) | 3/25 (12.00%) | 0.0 | `0.0608144` | 不显著 |
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | CAS IBP Strict-Last R3 (C45) | 1/23 (4.35%) | 0.0 | `0.383333` | 不显著 |
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | CAS CEMCS Shanghai R3 (C68) | 3/24 (12.50%) | 0.0 | `0.0562378` | 不显著 |
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | CAS CEMPS Shanghai R3 (C31) | 4/30 (13.33%) | 0.0 | `0.0357544` | **显著** |
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | Tsinghua SLS R3 (C31) | 4/30 (13.33%) | 0.0 | `0.0357544` | **显著** |
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | PUMCH Independent R3 (C72) | 2/30 (6.67%) | 0.0 | `0.196744` | 不显著 |
| CAS BIG+IM Combined R3 (C93) | 0/37 (0.00%) | HZAU R3 (C93) | 2/20 (10.00%) | 0.0 | `0.119048` | 不显著 |

### 4.5 协和血管外科 vs 协和医院独立基线

| 对照组 A | A 比例 | 对照组 B | B 比例 | 比值比 (OR) | 双侧 Fisher P | 显著性 (P<0.05) |
|---|---:|---|---:|---:|---:|:---:|
| PUMCH Vascular Non-Seed Excel (C93) | 1/9 (11.11%) | PUMCH Independent R3 (C72) | 2/30 (6.67%) | 1.75 | `0.55575` | 不显著 |
| PUMCH Vascular Incl. C72 Seed (2/10) | 2/10 (20.00%) | PUMCH Non-Vascular R3 (1/29) | 1/29 (3.45%) | 7.0 | `0.155925` | 不显著 |

## 五、全部 8 例人工逐格复核命中明细（6 例 L1 + 2 例 L2，0% 误报）

### [C93-A1b-001] `L1` | `Source Data Excel` — PMC11799215 (2025 *Nature Communications*)
- **所属子池**：`C93_A1b_SYSU_Pharm_Baseline` | **DOI**：`10.1038/s41467-025-56648-6` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Yanfeng Gao* (LAST); Xiuman Zhou* — School of Pharmaceutical Sciences, Sun Yat-sen University
- **定位与元数据**：`41467_2025_56648_MOESM4_ESM.xlsx` :: `Fig S6 (Extended Fig6e. MTT)` (`<f>=0`, `lastModifiedBy='九九 萧'`)
- **异常类别与极值概率**：Cross-Cell-Line & Cross-Timepoint Verbatim MTT Matrix Cloning (25/25 5-Decimal Wells) (`P = < 1e-80`)
- **逐格法医摘要**：在未撤稿2025年 Nature Communications 论文源数据 Fig S6 (Extended Fig6e. MTT) 中，树突状细胞 DC2.4 孵育 24 h 的整行全部 25 个 5 位小数 MTT 吸光度读数 (B46:Z46，涵盖 Control 及 3.125–100 μM 全部 7 个浓度梯度)，与巨噬细胞 RAW264.7 孵育 48 h 的整行全部 25 个数值 (B53:Z53) 逐位完全一致 (0.22275, 0.24375, 0.25075, ..., 0.25875, 0.17375, 0.23675)；原始 OOXML 验证两行均无任何公式 (<f>=0)，属跨细胞系、跨时间点整行克隆。
- **原始单元格坐标**：`Fig S6!B46:Z46 (DC2.4 24 h) == Fig S6!B53:Z53 (RAW264.7 48 h): 25/25 bit-exact 5-decimal OD values; <f>=0 in both rows.`

### [C93-A1b-002] `L1` | `Source Data Excel` — PMC11695607 (2025 *Nature Communications*)
- **所属子池**：`C93_A1b_SYSU_Pharm_Baseline` | **DOI**：`10.1038/s41467-024-55452-y` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Jiaguo Huang* (LAST) — School of Pharmaceutical Sciences, Sun Yat-sen University
- **定位与元数据**：`zip_Source_Data-SI-Fig.-18.xlsx` :: `SI-Fig.18` (`<f>=0`, `creator='然 伊'`)
- **异常类别与极值概率**：100% Synthetic Mean-Imputed 4th Replicate (Rep1 == Mean == (Rep2+Rep3+Rep4)/3 across 6/6 Doses) (`P = < 1e-25`)
- **逐格法医摘要**：在未撤稿2025年 Nature Communications 论文压缩包源数据 SI-Fig.18 中，全部 6/6 个浓度组 (0, 20, 40, 60, 80, 100 μM，R2:R7) 的第 1 号复孔 (B2:B7) 均精确等于均值列 (F2:F7) 及第 2–4 号复孔的算术平均值 (C+D+E)/3 至全部 5 位小数 (0.99056, 0.95265, 1.01337, 0.97153, 0.97200, 0.95438，最大舍入残差 3.33×10⁻⁶)；原始 OOXML 验证整表无任何公式 (<f>=0)，系将 n=3 均值硬编码填补为第 4 个复孔 (n=3→4，人为压低 SD/SEM 且保持均值不变)。
- **原始单元格坐标**：`SI-Fig.18!B2:B7 == F2:F7 == mean(C2:E2..C7:E7) to 5 decimals across 6/6 dose groups (max err 3.33e-6); <f>=0.`

### [C93-A1b-003] `L1` | `Source Data Excel` — PMC13262624 (2026 *Science Advances*)
- **所属子池**：`C93_A1b_SYSU_Pharm_Baseline` | **DOI**：`10.1126/sciadv.aec7770` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Yinyue Deng* (LAST, dengyle@mail.sysu.edu.cn) — School of Pharmaceutical Sciences (Shenzhen), Sun Yat-sen University
- **定位与元数据**：`zip_aec7770_data_s1.xlsx` :: `FigS3 (Fig.S3H vs Fig.S3I)` (`<f>=0`, `creator='Liu ...'`)
- **异常类别与极值概率**：Cross-Analyte Tail-Preserving Round-Ten Manual Editing (-40 / -60 / -40 across 3/3 Replicates) (`P = 1.0e-9`)
- **逐格法医摘要**：在未撤稿2026年 Science Advances 论文源数据 FigS3 中，Fig.S3H 测定胞内 2',3'-cAMP 而 Fig.S3I 测定完全不同的分析物 2',3'-cGMP；但敲除株 ΔA1S_2339 在 Fig.S3I 的全部 3/3 个生物学重复 (N28:N30: 153.268, 149.185, 175.917) 与 Fig.S3H (E28:E30: 193.268, 209.185, 215.917) 逐位保留全部 3 位小数尾数 (.268, .185, .917)，仅十位整数被精准减去 -40、-60、-40 (其余 6 个菌株列均为 4–6 位小数且无任何尾数重合)；原始 OOXML 无公式 (<f>=0)，独立 LC-MS 测定巧合概率 P = 10⁻⁹。
- **原始单元格坐标**：`FigS3!E28:E30 (Fig.S3H cAMP: 193.268, 209.185, 215.917) vs N28:N30 (Fig.S3I cGMP: 153.268, 149.185, 175.917) -> exact deltas -40, -60, -40 preserving all 3 decimals; <f>=0.`

### [C93-A1b-XML-001] `L2` | `Omics Repository Lockouts` — PMC13589929 (2026 *Acta Pharmaceutica Sinica B*)
- **所属子池**：`C93_A1b_SYSU_Pharm_Baseline` | **DOI**：`10.1016/j.apsb.2026.06.021` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Peiqing Liu* (LAST) — School of Pharmaceutical Sciences, Sun Yat-sen University
- **定位与元数据**：`PMC13589929.xml (OA JATS XML; no public Excel)` :: `Methods 2.9 / Fig. 1M / Results / Ref 21` (`<f>=0`, `NCBI E-utilities db=gds live verified`)
- **异常类别与极值概率**：Non-Existent GEO Accession (GSE422832) + Unrelated Reference Citation Mismatch (`P = N/A (deterministic DB audit)`)
- **逐格法医摘要**：在未撤稿2026年 Acta Pharmaceutica Sinica B 论文正文中，作者在方法 2.9、结果及图 1M 图注三处声明其人肝单细胞测序分析 (n=5 normal, n=4 MASH stage 4 fibrosis) 源自 GEO 数据集 GSE422832 并引用文献 [21]。经 NCBI E-utilities 官方 db=gds 实时核查，GSE422832 并不存在 (count=0，远超当前 GEO 编号上限)；且文献 [21] 实为心肌缺血再灌注研究 (Yin et al., Circ Res 2025;137:986–1005)，与人肝纤维化单细胞数据完全无关 (定级 L2 组学编号失实/溯源断裂)。
- **原始单元格坐标**：`PMC13589929 XML cites GSE422832 (NCBI GDS count=0) + Ref 21 = Yin et al. Circ Res 2025 cardiac I/R paper (non-liver mismatch).`

### [C93-A2a-001] `L1` | `Source Data Excel` — PMC7894049 (2021 *Frontiers in Physiology*)
- **所属子池**：`C93_A2a_PUMCH_Vasc_BaoLiu` | **DOI**：`10.3389/fphys.2021.601952` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Yuehong Zheng* (LAST); Bao Liu (co-author, PUMCH Vascular Surgery) — Department of Vascular Surgery, Peking Union Medical College Hospital (PUMCH)
- **定位与元数据**：`Table_3.XLSX` :: `Sheet1 (Table S3 WGCNA GO Enrichment)` (`<f>=0`, `OOXML verified`)
- **异常类别与极值概率**：100% Verbatim Duplication Across Mutually Exclusive WGCNA Modules (Early_Red == Early_Yellow, 70/70 GO Terms) (`P = < 1e-300`)
- **逐格法医摘要**：在未撤稿2021年 Frontiers in Physiology 论文补充表 Table_3.XLSX (协和医院血管外科郑月宏末位通讯、刘暴合作) 中，WGCNA 定义上严格互斥的两个共表达模块 Early_Red (R6936:R7005，共 70 条 GO 富集条目，中间隔着正常的 Early_Tan 模块 R7007:R7014) 与 Early_Yellow (R7016:R7085，共 70 条)，在全部 70/70 行、全部 6 列 (GO ID、术语名、15 位有效数字 p.adjust、长达 52 个基因的完整基因串及基因计数，计 420 个单元格) 上 100% 逐位完全相同 (如 GO:0070268 cornification p=2.30289034706082E-12 至 GO:0016755 p=0.04770371259)。注：生信富集汇总表中存在严重复制粘贴错置可能，客观记录郑月宏为末位通讯、刘暴为中间作者。
- **原始单元格坐标**：`Table_3.XLSX::Sheet1!A6936:F7005 (Early_Red, 70 rows) == A7016:F7085 (Early_Yellow, 70 rows): 70/70 GO terms & 15-digit p.adjust bit-identical.`

### [C93-A2a-002] `L2` | `Source Data Excel` — PMC13199203 (2026 *Clinical and Experimental Medicine*)
- **所属子池**：`C93_A2a_PUMCH_Vasc_BaoLiu` | **DOI**：`10.1007/s10238-026-02090-x` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Bao Liu* (LAST); Zhichao Lai* (CO-CORR); Yue Wang*; Jiang Shao* — Department of Vascular Surgery, Peking Union Medical College Hospital (PUMCH)
- **定位与元数据**：`10238_2026_2090_MOESM2_ESM.xlsx` :: `Sheet2 (Supplementary table 1)` (`<f>=0`, `OOXML verified`)
- **异常类别与极值概率**：Undisclosed Clinical Subject ID Duplication Across scRNA-seq & Stereo-seq Cohorts (13/13 Variables Bit-Identical) (`P = < 1e-12`)
- **逐格法医摘要**：在未撤稿2026年 Clinical and Experimental Medicine 论文 (由 C72 已检出 40/140 患者复制的同一协和血管外科通讯组合刘暴*与来志超*主导) 临床基线表 Supplementary table 1 中，正文分别描述 9 例患者用于 scRNA-seq (Patient 1–9，其中同一患者双侧标本已规范标注为 Patient 2L/2R) 与 3 例患者用于 Stereo-seq (Patient 10–12)，未披露任何跨队列样本重叠；但 Patient 4 (scRNA-seq，R6) 与 Patient 12 (Stereo-seq，R14) 的全部 13/13 项临床生理指标完全一致 (59岁、右侧、男、173 cm、82 kg、SBP 126、DBP 85、HR 83、高血压1、吸烟1、糖尿病1、CVD 0、高脂血症0)。鉴于同一供体斑块拆分做双组学却误编独立患者号或制表复制粘贴均有可能，严守零误报原则定级 L2 (未披露受试者重复编号/样本量虚增)。
- **原始单元格坐标**：`MOESM2::Sheet2!C6:O6 (Patient 4 scRNA-seq) == C14:O14 (Patient 12 Stereo-seq): 13/13 identical demographics & vital signs (59,R,M,173,82,126,85,83,1,1,1,0,0).`

### [C93-B1-001] `L1` | `Source Data Excel` — PMC13645721 (2026 *Nature Communications*)
- **所属子池**：`C93_B1_HZAU_Baseline` | **DOI**：`10.1038/s41467-026-78253-x` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Yuqing He* (LAST); Aiqing You* — National Key Laboratory of Crop Genetic Improvement, Huazhong Agricultural University (HZAU)
- **定位与元数据**：`41467_2026_78253_MOESM6_ESM.xlsx` :: `Fig. 7 / Fig. 3 / Table 1 / Supplementary Figure 19` (`<f>=0`, `creator='Fiona Gillespie'; lastModifiedBy='a64235'`)
- **异常类别与极值概率**：Multi-Panel Fabrication Triad: 12/12 Intra-Row Yield Doubling + 6/6 Exact 8-Dec Midpoint Synthesis + Periodic Looping (`P = < 1e-85`)
- **逐格法医摘要**：在未撤稿2026年 Nature Communications 论文单一源数据工作簿 MOESM6 (<f>=0 全硬编码) 中发现四处独立确凿异常：(1) Fig. 7 (Fig.7c 单株产量) R19 (T-Ghd7-0) 中，Test 1–12 (B19:M19) 全部 12/12 个 3 位小数单株产量数值被逐位原样复制到 Test 13–24 (N19:Y19: 21.408, 24.078, ..., 48.106)，将样本量凭空翻倍 (n=12→24, P<10⁻⁴⁰)；(2) Fig. 3 (Total starch content %, R12:R17) 全部 6/6 个基因型的 Test 8 (Col I) 均精确等于 (Test 6 + Test 7)/2 至全部 8 位小数 (err=0.00000000，如 73.64137027=(73.32+73.96274053)/2，P<10⁻⁴⁵)，且 Supplementary Figure 19 蛋白质含量 R24 同样出现精确均值插补 (113.592=(112.78+114.404)/2)；(3) Table 1 (R73 NIP 与 R74 Ghd7-KO) 出现严格四值周期循环 [2.6, 2.8, 2.7, 2.9] 分别连续重复 4.5 轮与 3 轮。
- **原始单元格坐标**：`Fig. 7!B19:M19 == N19:Y19 (12/12 exact yields); Fig. 3!I12:I17 == (G12:G17+H12:H17)/2 to 8 dec (6/6, err=0); Table 1!D73:U73 & B74:M74 exact [2.6,2.8,2.7,2.9] loops; <f>=0.`

### [C93-B1-002] `L1` | `Source Data Excel` — PMC13759519 (2026 *Communications Biology*)
- **所属子池**：`C93_B1_HZAU_Baseline` | **DOI**：`10.1038/s42003-026-10709-8` | **状态**：`UNRETRACTED`
- **通讯作者与单位**：Yazhou Chen* (LAST); Shuangxia Jin*; Gang Wu* — Huazhong Agricultural University (HZAU)
- **定位与元数据**：`42003_2026_10709_MOESM8_ESM.xlsx` :: `Fig.4e` (`<f>=0`, `creator='Valarmorghulis'; lastModifiedBy='文远 余' (first author Wenyuan Yu)`)
- **异常类别与极值概率**：20/20 15-Digit Float Block Cloning Across All 4 Knockdown Arms (n=5 -> n=10 Sample Doubling) (`P = < 1e-250`)
- **逐格法医摘要**：在未撤稿2026年 Communications Biology 论文源数据 Fig.4e (<f>=0 全硬编码，最后修改者元数据为第一作者'文远 余') 中，对照组 dsLTA 包含 11 行各不相同的 15 位小数观测值 (A3:B13)，而两个敲低实验组 dsADAR2-1 (B>B/B>Z, D:E) 与 dsADAR2-2 (B>B/B>Z, G:H) 的全部 4 个实验列均将 R3:R7 整块 5 行 × 4 列共 20/20 个 15 位高精度浮点数一字不差地克隆粘贴到 R8:R12 (如 D3=D8=0.21464135910943899, E3=E8=0.26980705912610697, G7=G12=0.231647015472592)，将全部 4 个敲低臂的样本量直接翻倍 (n=5→10, P<10⁻²⁵⁰)。
- **原始单元格坐标**：`Fig.4e!D3:E7 == D8:E12 AND G3:H7 == G8:H12: all 20/20 15-digit floats bit-identical across both dsADAR2 knockdown arms; <f>=0.`

## 六、零误报拦截记录（17 类高信号良性模式已人工逐一核清排除）

| 论文 | 子池 | 期刊与通讯 | 初筛高信号 | 人工逐格排除依据（确证 100% 良性） |
|---|---|---|---|---|
| `PMC12559242` | `C93_B2a_CAS_BIG_Baseline` | Nat Commun 2025 (Zhaoqi Liu) | MOESM7::Sheet1 rMats/SCASL 与 BRIE1/BRIE2 行数值一致 | SCASL 与 rMats、BRIE2 与 BRIE1 共享完全相同的剪接事件参考集 (15,979 / 1,077 事件)，作者评估自有方法 SCSES 在同一事件集上的 AUC 必然逐位相等，而 rMats (0.639) 与 SCASL (0.681) 自身完全不同 -> 100% 算法设计正常。 |
| `PMC12183866` | `C93_B2a_CAS_BIG_Baseline` | Genome Biol 2025 (Lan Jiang) | MOESM7 UCE 列 train==test / epoch==total | UCE 为零样本预训练基础模型 (无训练迭代，1 epoch=总耗时=特征提取内存)，其余可训练模型 (CellMemory/scGPT/Geneformer) 均正常不同 -> 100% 正常。 |
| `PMC11463272` | `C93_B2a_CAS_BIG_Baseline` | Sci Adv 2024 (Caixia Guo) | zip_adr2643_table_s1.xlsx::CHD4/VGLL3 肽段行重复 | Proteome Discoverer/SEQUEST 经典蛋白异构体共享 MS/MS 扫描号 (HSP70 1A/1B、hnRNP D0 isoform b/c/d) -> 100% 正常。 |
| `PMC11885473` | `C93_B2a_CAS_BIG_Baseline` | Nat Commun 2025 (Caixia Guo) | MOESM6 Fig.4a/6a 水平三联中点提示 | CellProfiler 数百细胞核×10+列荧光强度密集矩阵 (0.06–0.14) 随机碰撞，全部残差 err=0.00010–0.00018 无零残差 -> 100% 正常。 |
| `PMC13674475` | `C93_B2a_CAS_BIG_Baseline` | Sci Adv 2026 (Yanyi Huang) | Data S5.2/S7 4/5/6缺失与 Data S10 表型预测一致 | 古 DNA f4 统计量 (-0.002/-0.003 前导零偏倚) + HIrisPlex-S 纯合 SNP 决定论输出 (眼/发概率相同，肤色概率不同) -> 100% 正常。 |
| `PMC13323719` | `C93_B2b_CAS_IM_Baseline` | Nat Commun 2026 (Huawei Zhu) | MOESM6 Fig.5c/Supp Fig.17/26 4/5/6缺失 | 电化学工作站循环伏安 ADC 步长量化 (0.01525 mA/cm²) 及光电流密度 0.00005 步长尾数 -> 100% 正常。 |
| `PMID42486981` | `C93_B2b_CAS_IM_Baseline` | Nature 2026 (Ming Li) | MOESM7 Fig.3a log10(PFU/mL) 重复值与共享对照 | 离散噬菌斑计数对数 (log10(1.5e8)=8.17609) 及跨子图共享 EP02SG 空载对照行 -> 100% 正常。 |
| `PMC13578455` | `C93_B2b_CAS_IM_Baseline` | Nat Commun 2026 (Yanan Wang) | Data S12/14 =B3/7162 公式、IncHI2==IncHI2A、k/81循环小数 | 公开透明流行率除法公式 + 共携带质粒复制子 + 有理数 k/81 (1/81=0.012345679) -> 100% 正常。 |
| `PMID41933199` | `C93_B2b_CAS_IM_Baseline` | Nat Microbiol 2026 (Cui Hua Liu) | Fig.4/6 及 ED Fig.7l 量化步长与中点 | 离散细胞计数除以视野面积常数 (k×0.249483871 / 0.22433 mm²) -> 100% 正常。 |
| `PMC13547334` | `C93_B1_HZAU_Baseline` | Nat Commun 2026 (Jing Gong) | MOESM4::233_MNVs 相邻 MNV 行完全相同 | 完全连锁不平衡 (r²=1.0) 相邻多核苷酸变异对共享相同 TCGA 基因型向量 -> 100% 正常。 |
| `PMID42907491` | `C93_B1_HZAU_Baseline` | Nat Plants 2026 (Bo Li) | MOESM2 J:O == R:W 行内重复 | 相同肽段序列 MS/MS 理论 b/y 离子质荷比列表重复展示 -> 100% 正常。 |
| `PMC13720069` | `C93_B1_HZAU_Baseline` | Nat Commun 2026 (Junlong Zhao) | MOESM9 Col J 精确中点 | 列标题明示 baseMean = (baseMeanA + baseMeanB)/2 -> 100% 正常。 |
| `PMC13778210` | `C93_B1_HZAU_Baseline` | Nat Commun 2026 (Xiaoluo Huang) | Fig.5b =B7+65 公式 | DNA 编码序列加 65 bp 引物/接头固定长度 -> 100% 正常。 |
| `PMC12335462` | `C93_A1b_SYSU_Pharm_Baseline` | Nat Commun 2025 (Taotao Zou) | Fig.5c =E7-24.6225 / =POWER(2,-K7) 公式 | 完全透明的标准 2^-ΔΔCt qPCR 实时计算公式 -> 100% 正常。 |
| `PMC12069253` | `C93_A1b_SYSU_Pharm_Baseline` | APSB 2025 (Hongsheng Wang) | mmc3.xlsx HNRNPA1L2 == HNRNPA2B1 | 同源 RBP 家族共享同一 RBPmap PWM 基序产生确定性 Z-Score -> 100% 正常。 |
| `PMID40295810` | `C93_A2a_PUMCH_Vasc_BaoLiu` | Nat Cardiovasc Res 2025 (Xin Liu) | MOESM8::Fig6c IGHG1 == IGHG3 若干单细胞行一致 | 单细胞 RNA-seq 稀疏矩阵中 1-UMI 经 log1p 归一化后必然给出完全相同浮点值 -> 100% 正常。 |
| `PMID37264159` | `C93_A2b_XMU_XinWang` | Nat Neurosci 2023 (Xin Wang*) | MOESM10 Fig.1b vs Fig.1c B2M 列一致 | Fig.1b 展示对照组与 AD 组 B2M 水平，Fig.1c 用同一 B2M 队列与 Aβ 做 Spearman 相关性分析 -> 100% 正常。 |

---
*注：本报告所列全部异常均已完成原始 OOXML (`sheet*.xml` / `docProps/core.xml`) 或官方 NCBI E-utilities API 独立复核；本工具仅提供可复现的数学与文件结构法医线索，最终学术诚信定性须由期刊编辑部及机构双人同行复核并调取原始仪器文件确认。*
