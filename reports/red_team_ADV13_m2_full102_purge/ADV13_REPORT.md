# Red-Team ADV-13：`method_M2_aimed_f1_youden_audit` 全量 102/102 独立裁定与 FP 清洗报告

## 1. 总体裁定结论（102/102，100.0% 原始 XML/HTML 核验）

| 裁定等级 | 篇数 | 占比 | 定义 |
|---|---:|---:|---|
| 🔴 `PRIORITY_CONFIRMED_M2` | **68** | 66.7% | 原始 XML/HTML 实锤单队列闭式数学不可能或跨组合大块数据复制粘贴 |
| 🟠 `QUALIFIED_M2` | **21** | 20.6% | 存在真实偏差但属公式误用（`F1=HM(Sens,Spec)`）、单格笔误、CV 折均存疑或像素分割定义差异 |
| ❌ `RETRACT_CLAIM_FP` | **13** | 12.7% | 确证误报（需从 `retracted_fp_exclusions.json` 清洗剔除） |
| **合计** | **102** | **100.0%** | 真实异常准确率（🔴+🟠）= **87.3%**；确证误报率 = **12.7%** |

- **核验来源复用（零重复劳动）**：继承 ADV-8 已核验 **28** 篇 + ADV-7 已核验 **9** 篇 + 本次 R2 新抓原始 XML/HTML 全量核验 **65** 篇（含补齐此前 ADV-8/ADV-7 缺失 XML 的全部 3 篇：`PMC12852002`、`PMC11228685`、`PMC12825770`，均已确证为 🔴）。

## 2. 确证误报（❌ `RETRACT_CLAIM_FP`）分类与剔除清单（共 13 篇）

| FP 根因分类 | 篇数 |
|---|---:|
| `BENIGN_TIE_OR_SATURATION_FP` | 7 |
| `PVALUE_OR_REVIEW_TABLE_FP` | 3 |
| `MULTICLASS_MERGED_CELL_FP` | 2 |
| `CV_FOLD_AVERAGING_FP` | 1 |

| # | DOI | PMCID | 规则类型 | FP 根因 | 关键证据 |
|---:|---|---|---|---|---|
| 1 | `10.1038/s41598-025-21854-1` | PMC12575724 | `accuracy_outside_sens_spec` | `PVALUE_OR_REVIEW_TABLE_FP` | Table 1 解析器误将第 3 行卡方统计量 χ2值(6.63, 13.62, 0.53...) 当作诊断指标。 |
| 2 | `10.1371/journal.pone.0273318` | PMC9394801 | `accuracy_outside_sens_spec` | `PVALUE_OR_REVIEW_TABLE_FP` | [ADV-8继承] Table 1标题明确为'Summary of related work'（引用文献综述表） |
| 3 | `10.3389/fpsyg.2021.759229` | PMC8569253 | `accuracy_outside_sens_spec` | `MULTICLASS_MERGED_CELL_FP` | [ADV-7继承] MULTICLASS_MERGED_CELL_FP：M2 将 TABLE 2 中跨越 3 行的合并单元格『总准确率 Accuracy = 94.68%』（由 TABLE 1 3×3 混淆矩阵 (189+154+102)/470 = 94.68% 精确验证！）误归属于第 1 行 Normal group，导致与该行 Sens=100%/Spec=99.64% 冲突。 |
| 4 | `10.4274/dir.2023.232386` | PMC11589516 | `accuracy_outside_sens_spec` | `PVALUE_OR_REVIEW_TABLE_FP` | [ADV-8继承] Supp Table S1第2行标明'P value vs. radiologist'，数值均为假设检验P值而非诊断指标 |
| 5 | `10.1186/s13048-026-02061-6` | PMC13162358 | `f1_exceeds_harmonic_bound` | `MULTICLASS_MERGED_CELL_FP` | Table 6 原始 XML colspan=2 将 Precision 合并跨至 Sensitivity 列导致解析列错位；实际 KNN Val 2×0.271×0.731/1.002=0.395≈0.396 精确闭合。 |
| 6 | `10.3389/fcvm.2023.1173769` | PMC10358979 | `f1_exceeds_harmonic_bound` | `CV_FOLD_AVERAGING_FP` | Table 2 全部指标为 5×5 重复分层交叉验证 mean±SD，折均 F1 合法偏离 HM(mean P, mean R)。 |
| 7 | `10.1007/s10238-025-01873-y` | PMC12553575 | `repeated_stat_collision` | `BENIGN_TIE_OR_SATURATION_FP` | HTML_T3 中 MLP 与 NN 9/9 指标（含 AUC=0.8837、Brier=0.1355）完全一致，系同一种神经网络模型的重复别名行。 |
| 8 | `10.1016/j.tranon.2026.102941` | PMC13452226 | `repeated_stat_collision` | `BENIGN_TIE_OR_SATURATION_FP` | [ADV-8继承] Table 5为消融实验(逐步添加 vs 逐步移除)，重合行实为完全相同的模型配置 |
| 9 | `10.1038/s41598-025-02534-6` | PMC12098868 | `repeated_stat_collision` | `BENIGN_TIE_OR_SATURATION_FP` | Table 2 极小样本(train n=36, test n=10) 天花板饱和重合（LR/SVM/RF/ET/XGB 均仅错 1 例阳性），属良性离散饱和。 |
| 10 | `10.1186/s12880-025-01705-1` | PMC12220082 | `repeated_stat_collision` | `BENIGN_TIE_OR_SATURATION_FP` | Table 1 重复的 4 行均为同一 Raw 基线对照组(Ref)在不同预处理分组下的重复展示。 |
| 11 | `10.21037/qims-2025-1132` | PMC12591794 | `repeated_stat_collision` | `BENIGN_TIE_OR_SATURATION_FP` | Table 1 验证集(n=51) KNN 与 XGBoost 离散预测恰好同为 TP=17/TN=24，但 AUC 95%CI 不同(0.784–0.962 vs 0.778–0.968)且训练集不同。 |
| 12 | `10.3389/fonc.2021.606677` | PMC8339967 | `repeated_stat_collision` | `BENIGN_TIE_OR_SATURATION_FP` | [ADV-7继承] BENIGN_IDENTICAL_FEATURE_TIE_FP：M2 称 Table 3 Adaboost 在 DC 与 RF 列的 5 项指标完全一致（0.990, 0.967, 0.960, 0.967, 0.961）；核查 Table 2 发现 DC 与 RF 选出高度重合的特征子集（6–7 个完全相同的特征），小样本（n=120）下树模型输出相同预测属良性巧合（GBDT 与 DT 亦同）。 |
| 13 | `10.3389/fonc.2023.1100087` | PMC9978213 | `repeated_stat_collision` | `BENIGN_TIE_OR_SATURATION_FP` | [ADV-7继承] DISCRETE_SATURATION_COLLISION_FP：M2 称 Table 3 CT 与 MR Validation 行 6 项指标完全相同（0.996, 0.996, 0.992, 1.000, 1.000, 0.996）；但在小样本增广验证集上仅错 1 个阴性/阳性样本即达天花板离散值，且同表 Training 与 Testing 行 CT vs MR 完全不同（Testing AUC 0.677 vs 0.676, Acc 0.737 vs 0.720）。 |

## 3. 分规则类型表现

| 规则类型 (`top_detector`) | 🔴 PRIORITY | 🟠 QUALIFIED | ❌ FP | 合计 |
|---|---:|---:|---:|---:|
| `accuracy_outside_sens_spec` | 47 | 4 | 4 | 55 |
| `f1_exceeds_harmonic_bound` | 17 | 9 | 2 | 28 |
| `repeated_stat_collision` | 1 | 5 | 7 | 13 |
| `tp_fp_tn_fn_rate_mismatch` | 2 | 0 | 0 | 2 |
| `youden_mismatch` | 1 | 3 | 0 | 4 |

## 4. 交付物路径

- `m2_all102_adjudicated.csv`（102 篇全量逐篇裁定表）
- `m2_purge_dois.json`（待剔除的全部 `13` 个 FP DOI 清单）
- `m2_summary.json`（结构化汇总指标与 FP 分类）
- `ADV13_REPORT.md`（本报告）
