# SYN-1：未撤稿硬核 L1 论文临床与引用危害分级报告（S / A / B / C / D）

- **统计基准日期（UTC）**：`2026-12-21`
- **总输入唯一 L1 论文**：**1721** 篇（Hard Core 硬核 L1 **1515** 篇；纯组学锁仓 Pure Omics Lockouts **206** 篇，单独分级）
- **API 覆盖率**：OpenAlex 命中 **1717/1721**（99.8%）；Crossref 命中 **1699/1721**；EuropePMC 对 Top-180 候选实时复核命中 **180** 篇
- **实时撤稿/关注/勘误排查**：Hard Core 中新检出已撤稿 **0** 篇（已从 Top-100 剔除）；仍存活但带 **Expression of Concern** **1** 篇；带 **Erratum/Correction** **78** 篇

## 一、核心宏观危害指标（Live Unretracted Hard Core L1）

- **存活未撤稿硬核 L1 论文数**：**1515** 篇
- **累计引用次数（Primary: OpenAlex 优先，Crossref/EuropePMC 补缺）**：**65,918** 次（若取 OA/CR/EPMC 最大值：**66,020** 次）
- **单篇引用分布**：均值 **43.51** | 中位数 **14** | P90 **115** | 最高 **908** 次
- **引用速率（cites/yr）**：均值 **13.1** | 中位数 **6.57**
- **临床/转化关键词命中**：**653** 篇（占比 43.1%）
- **Top-100 头部集中度**：Top-100 贡献 **25,578** 次引用，占全部硬核 L1 总引用的 **38.8%**

### S / A / B / C / D 危害等级分布

| 等级 | 定义概要 | Hard Core 未撤稿篇数 | 占比 | Pure Omics 单独分级 |
| :--- | :--- | ---: | ---: | ---: |
| **S** | CNS/四大临床主刊或 IF≥20 顶刊且高引/高速引用，或直接高危临床/RCT/指南/疫苗造假 | **186** | 12.3% | 5 |
| **A** | ≥50 引或 ≥15 引/年，或 IF 10–20 顶刊多模态/多图/高引 L1 | **483** | 31.9% | 63 |
| **B** | 15–49 引，或 IF≥5 主流期刊具备临床标签/稳定引用速率 | **428** | 28.3% | 75 |
| **C** | 3–14 引，或 2025–2026 主流期刊低引新文 | **264** | 17.4% | 58 |
| **D** | 0–2 引且非核心 OA 期刊 | **154** | 10.2% | 5 |

> **纯组学锁仓（Pure Omics Lockouts）单独汇总**：共 **206** 篇（已撤稿 0 篇），总引用 **5,905** 次，均值 **28.67**，中位数 **16**。

## 二、分模态引用规模与传播速度（Hard Core Live）

| L1 模态 | 篇数 | 总引用 | 均值引用 | 中位数引用 | 均值 cites/yr | 临床命中 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Source Data Excel | 948 | 51,152 | 53.96 | 20 | 17.0 | 271 |
| Primer/shRNA BLAST (R1) | 192 | 8,471 | 44.12 | 13 | 9.64 | 75 |
| Closed-Form Clinical / ML Table Math | 304 | 2,654 | 8.73 | 4 | 3.5 | 269 |
| Image Forensics (CV / GPU) | 34 | 2,383 | 70.09 | 50 | 10.5 | 15 |
| Multi-Modal L1 (2+ modalities) | 22 | 1,014 | 46.09 | 32 | 16.86 | 11 |
| Biomedical Statcheck / Recomputed Stats | 13 | 184 | 14.15 | 2 | 4.62 | 11 |
| PDF-Vector Curve Duplication | 2 | 60 | 30.0 | 56 | 10.78 | 1 |

## 三、Top-25 最高影响未撤稿硬核 L1 论文聚光灯

| # | 等级 | 分值 | 期刊 | 年份 | 引用 | 引/年 | 模态 | 临床标签 | 状态 | DOI |
| ---: | :---: | ---: | :--- | :---: | ---: | ---: | :--- | :--- | :--- | :--- |
| 1 | **S** | 94.4 | Nature | 2024 | 754 | 305.66 | Excel | patient_cohort;therapeutic_target | LIVE✓ | `10.1038/s41586-024-07620-9` |
| 2 | **S** | 81.9 | Nature | 2024 | 555 | 248.12 | Excel | - | LIVE✓ | `10.1038/s41586-024-07992-y` |
| 3 | **S** | 80.25 | Nature Immunology | 2021 | 409 | 76.61 | Excel | vaccine | LIVE (Erratum/Correction) | `10.1038/s41590-021-00996-0` |
| 4 | **S** | 78.92 | Nature | 2018 | 737 | 88.26 | Excel | - | LIVE✓ | `10.1038/s41586-018-0415-5` |
| 5 | **S** | 78.77 | Nature | 2017 | 766 | 81.28 | Excel | - | LIVE✓ | `10.1038/nature23275` |
| 6 | **S** | 76.33 | Nature Cancer | 2025 | 202 | 114.92 | Excel | therapeutic_target | LIVE✓ | `10.1038/s43018-025-00937-y` |
| 7 | **S** | 75.71 | Nature | 2022 | 286 | 65.25 | Excel | - | LIVE✓ | `10.1038/s41586-022-05030-3` |
| 8 | **A** | 74.61 | Nature Communications | 2019 | 830 | 113.25 | Excel | therapeutic_target | LIVE✓ | `10.1038/s41467-019-11718-4` |
| 9 | **S** | 74.36 | Nature Cell Biology | 2020 | 402 | 63.56 | Excel | therapeutic_target;biomarker_diag_ai | LIVE✓ | `10.1038/s41556-020-0562-4` |
| 10 | **S** | 73.57 | Nature | 2024 | 244 | 96.66 | Excel | - | LIVE✓ | `10.1038/s41586-024-07669-6` |
| 11 | **A** | 71.85 | Nature Communications | 2019 | 614 | 85.79 | Excel | therapeutic_target | LIVE✓ | `10.1038/s41467-019-12771-9` |
| 12 | **S** | 71.55 | Nature Metabolism | 2020 | 293 | 48.29 | Excel | therapeutic_target | LIVE✓ | `10.1038/s42255-020-00324-0` |
| 13 | **S** | 71.06 | Nature | 2022 | 235 | 56.32 | Excel | - | LIVE✓ | `10.1038/s41586-022-05299-4` |
| 14 | **S** | 70.92 | Nature | 2021 | 184 | 36.27 | Excel | - | LIVE✓ | `10.1038/s41586-021-04127-5` |
| 15 | **S** | 70.44 | Cancer Cell | 2016 | 696 | 67.0 | BLAST | - | LIVE✓ | `10.1016/j.ccell.2016.06.021` |
| 16 | **S** | 70.05 | Molecular Cancer | 2019 | 565 | 78.68 | BLAST | - | LIVE (Erratum/Correction) | `10.1186/s12943-019-1079-y` |
| 17 | **S** | 69.81 | Nature | 2024 | 148 | 73.75 | Excel | - | LIVE (Erratum/Correction) | `10.1038/s41586-024-08329-5` |
| 18 | **S** | 69.72 | Science Translational Medicine | 2025 | 80 | 47.05 | BLAST; Excel | therapeutic_target | LIVE✓ | `10.1126/scitranslmed.adr4458` |
| 19 | **S** | 69.49 | Nature | 2024 | 143 | 71.26 | Excel | - | LIVE✓ | `10.1038/s41586-024-08348-2` |
| 20 | **A** | 69.32 | Nature Communications | 2024 | 659 | 222.25 | Excel | - | LIVE✓ | `10.1038/s41467-023-44464-9` |
| 21 | **S** | 69.2 | Nature | 2025 | 53 | 42.73 | Excel | biomarker_diag_ai | LIVE✓ | `10.1038/s41586-025-09574-y` |
| 22 | **S** | 68.66 | Nature Immunology | 2024 | 155 | 53.26 | Excel | therapeutic_target | LIVE✓ | `10.1038/s41590-023-01738-0` |
| 23 | **S** | 68.33 | Nature Immunology | 2020 | 451 | 69.21 | Excel | - | LIVE✓ | `10.1038/s41590-020-0699-0` |
| 24 | **A** | 68.31 | Nature Communications | 2019 | 908 | 119.38 | Excel | - | LIVE✓ | `10.1038/s41467-019-10004-7` |
| 25 | **S** | 68.3 | Nature Biotechnology | 2022 | 387 | 82.9 | Excel | - | LIVE✓ | `10.1038/s41587-022-01281-7` |

## 四、高频问题期刊 Top-10（按硬核 L1 总引用排序）

| 期刊 | 档次 | 篇数 | 总引用 | Tier S | Tier A |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Nature Communications | IF10_20_FLAGSHIP | 522 | 31,006 | 9 | 335 |
| Nature | MAIN_CNS_CLIN | 28 | 5,170 | 25 | 1 |
| Nature Cell Biology | IF20_FLAGSHIP | 28 | 3,421 | 21 | 3 |
| Nature Metabolism | IF20_FLAGSHIP | 31 | 2,973 | 27 | 1 |
| Nature Immunology | IF20_FLAGSHIP | 21 | 2,756 | 17 | 1 |
| Nature Chemical Biology | IF20_FLAGSHIP | 18 | 976 | 11 | 4 |
| Molecular Cancer | IF20_FLAGSHIP | 5 | 890 | 3 | 0 |
| Cell Death & Disease | IF5_15_SOLID | 32 | 786 | 0 | 9 |
| Signal Transduction and Targeted Therapy | IF20_FLAGSHIP | 20 | 764 | 9 | 1 |
| Nature Cancer | IF20_FLAGSHIP | 13 | 699 | 6 | 3 |
