# ADV-14 剩余 Closed-Form / 统计类 L1 论文 100% 全量 XML 终审报告

## 一、审计范围与零重复校验
- 总账本 `live_unique_l1_papers_master.csv` 共含 **304** 篇 `Closed-Form Clinical / ML Table Math` 论文与 **14** 篇 `Biomedical Statcheck / Recomputed Stats` 论文：
  - `Biomedical Statcheck` **14/14**（含全部 **12/12** 篇 `M8` 跨论文碰撞）已由 `ADV-7` 完结；
  - `method_M13_regression_closure` **127** 篇已由 `ADV-12` 完结；
  - `method_M2_aimed_f1_youden_audit` **102** 篇（含 1 篇 `M1;M2` 重叠）正由 `ADV-13` 完结；
  - 其余 **19** 篇已在 `adv7_verdicts.csv` 完结（与 `M34` 0 重叠）；
  - **本次 ADV-14 全量覆盖剩余 56/56 篇唯一论文（100% 获取 R2 JATS XML，100% 完成 Crossref + PubMed 在线状态核验）。**

## 二、总裁决结果（N = 56）

- **🔴 PRIORITY_CONFIRMED（确凿严重错误）**：**39** 篇（69.6%）
- **🟠 QUALIFIED_MINOR_OR_AMBIGUOUS（轻微/格式/排版/待补核PDF）**：**14** 篇（25.0%）
- **🔵 ALREADY_CORRECTED_OR_RETRACTED（已正式勘误）**：**1** 篇（1.8%）
- **❌ RETRACT_CLAIM_FP（确认误报，须剔除）**：**2** 篇（3.6%）

## 三、分流统计（按 `stream_bucket`）

| 流分组 | 总数 | 🔴 确凿 | 🟠 轻微/待核 | 🔵 已勘误 | ❌ 误报剔除 |
|---|---:|---:|---:|---:|---:|
| `M9` | 19 | 15 | 4 | 0 | 0 |
| `M1` | 11 | 5 | 5 | 0 | 1 |
| `M29` | 10 | 7 | 3 | 0 | 0 |
| `M6` | 5 | 4 | 1 | 0 | 0 |
| `M18` | 3 | 3 | 0 | 0 | 0 |
| `other` | 8 | 5 | 1 | 1 | 1 |

## 四、分原始流明细（`source_streams`）

| 原始流 | 总数 | 裁决分布 |
|---|---:|---|
| `method_M11_tcm_clinical_netpharm` | 2 | 🔴 1 | 🟠 0 | 🔵 0 | ❌ 1 |
| `method_M12_5specialties_rct` | 2 | 🔴 2 | 🟠 0 | 🔵 0 | ❌ 0 |
| `method_M16_natcommun_3era_temporal` | 1 | 🔴 0 | 🟠 1 | 🔵 0 | ❌ 0 |
| `method_M17_elite_clinical_firewall` | 1 | 🔴 1 | 🟠 0 | 🔵 0 | ❌ 0 |
| `method_M18_elite_aimed_firewall` | 3 | 🔴 3 | 🟠 0 | 🔵 0 | ❌ 0 |
| `method_M1_closedform_clinical_cn_vs_useu` | 11 | 🔴 5 | 🟠 5 | 🔵 0 | ❌ 1 |
| `method_M29_gbd_nhanes_faers` | 10 | 🔴 7 | 🟠 3 | 🔵 0 | ❌ 0 |
| `method_M6_meta_mr_epidemiology` | 5 | 🔴 4 | 🟠 1 | 🔵 0 | ❌ 0 |
| `method_M7_global_stratified_denominator` | 2 | 🔴 1 | 🟠 0 | 🔵 1 | ❌ 0 |
| `method_M9_provincial_hosp_closedform` | 19 | 🔴 15 | 🟠 4 | 🔵 0 | ❌ 0 |

## 五、须从总账本剔除的误报（❌ RETRACT_CLAIM_FP，共 2 篇）

1. **`10.1186/s12877-026-07560-1` (PMC13217956, `M1`)** — `YES_NO_RATIO_PARSED_AS_K_OVER_N_FP`：Table 1 中 Smoking Status `94/350 (21.2%)` 实为 **Yes/No 计数比**（`94+350=444=N`，`94/444=21.17%`），全部4列及 Drinking Status 均精确无误。原正则误把 `Yes/No` 当作 `k/N` 分数。
2. **`10.3389/fmed.2024.1418967` (PMC11288905, `M11/other`)** — `KRUSKAL_WALLIS_CHI2_LABELED_AS_Z_FP`：4组间比较原文写 `(Z = 7.015, p = 0.071)` 与 `(Z = 3.558, p = 0.313)`。按 **Kruskal-Wallis χ²(df=3)** 重算：`chi2.sf(7.015, 3) = 0.07142`，`chi2.sf(3.558, 3) = 0.31332`，与报道 p 值精确吻合到小数点后3位！属作者将 χ² 误标为 Z。

## 六、已正式勘误（🔵，共 1 篇）
- **`10.1016/j.iliver.2022.10.004` (PMC12212652, `M7/other`)**：Crossref 与 PubMed 双重核实已发布正式勘误 Erratum `10.1016/j.iliver.2025.100157`（PMID `41623676`）。

## 七、关键 🟠 归因模式说明（真实错误但属轻微/排版/待补核，避免过度定性）
- **SPSS `1−Specificity` 误读为 `Specificity`**（`#32`, `#43`）：全表出现 `Youden = Sens − Spec`。
- **Youden 漏减 1**（`#42`, `#46`）：全表报告 `Sens + Spec > 1.0`。
- **单行排版列错位**（`#41`, `#48`）：`HR/OR` 与 `P` 列互换导致 `p > 1.0`。
- **系统性查找替换 10× 排版 bug**（`#9`）：4 张表尾部 `.00` 全被放大 10 倍（`1000.00%`, `370.00%`, `40.00`）。
- **OR 搭配未指数化 log-odds β CI**（`#4`）：`exp(lower, upper)` 包含报告 `OR`。
- **轻微单细胞笔误/小数点左移/漏位**（`#7`, `#23`, `#25`, `#27`, `#40`）。
- **补充材料 PDF 待人工核验**（`#22` `10.1038/s41467-025-59664-8` / `PMC12081751`）：主文 XML 不含相关数字，保留待查 Supplementary Information Fig S5 p16。

## 八、产出文件
- `d:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census\adv14_all_adjudicated.csv`
- `d:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census\adv14_purge_dois.json`
- `d:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census\adv14_summary.json`
- `d:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census\ADV14_REPORT.md`
