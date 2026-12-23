# ADV-7 对抗性红队复核报告：全部 14 篇 Statcheck + Top-40 非 M34 Closed-Form 闭式数学 L1 论文

- **审计环境**：全部 Crossref / PubMed / EuropePMC 元数据校验、PMC 全文 XML 抓取及统计复算均在远端服务器 **R2**（104 核）执行。
- **XML 覆盖率**：**52 / 54** 篇成功获取原始 PMC 全文 XML 并逐格解析（考虑 `rowspan`/`colspan`）；仅 2 篇（`CF#29`, `CF#30`）暂无法经 NCBI/EPMC 获取 XML，按零误报铁律未定为 `🔴`。
- **实时撤稿/勘误核查**：54 篇论文经 Crossref + PubMed + EuropePMC 实时联查，目前检出撤稿/关注声明/勘误标记 `0` 篇（`🔵 = 0`）。

## 一、总体与分组裁决汇总

| 组别 | 总数 | 🔴 确认数学不可能 | 🟠 降级/待核/轻微笔误 | 🔵 已有撤稿/勘误 | ❌ 误报撤回 (FP) | 严格 🔴 存活率 | FP 误报率 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Statcheck（全部）** | 14 | 14 | 0 | 0 | 0 | 100.0% | 0.0% |
| **Closed-Form（Top-40 非 M34）** | 40 | 28 | 7 | 0 | 5 | 70.0% | 12.5% |
| **合计（ALL 54）** | 54 | 42 | 7 | 0 | 5 | 77.8% | 9.3% |

## 二、全部 ❌ 误报撤回（FP）根因清单（共 5 篇，全部位于 Closed-Form 组）

| ID | DOI | 期刊 | 来源模块 | FP 根因分类与原始 XML 证据 |
|---|---|---|---|---|
| `CLOSED_FORM_TOP40#02` | `10.1038/s41598-024-77784-x` | Scientific Reports | `method_M13_regression_closure` | PARSER_COLUMN_SHIFT_FP：M13 声称 Table 3 存在不可能 P=41.675 (>1.0)；原始 PMC XML Table 3 显示 41.675 是 METS-IR 的『Inflection point（拐点阈值）』数值，放在最右列被解析器误读为 P 值。 |
| `CLOSED_FORM_TOP40#07` | `10.1038/s41467-024-53048-0` | Nature Communications | `method_M18_elite_aimed_firewall` | CV_FOLD_AVERAGING_FP：M18 声称 Table 1 Classifier C 测试集 F1=0.788 > max(P=0.676, R=0.739)；原始 XML 正文 Methods 明确声明所有分类器『built on the basis of five-fold cross-validation』，折均 F1 可合法超出折均 P/R 范围。 |
| `CLOSED_FORM_TOP40#23` | `10.3389/fpsyg.2021.759229` | Frontiers in Psychology | `method_M2_aimed_f1_youden_audit` | MULTICLASS_MERGED_CELL_FP：M2 将 TABLE 2 中跨越 3 行的合并单元格『总准确率 Accuracy = 94.68%』（由 TABLE 1 3×3 混淆矩阵 (189+154+102)/470 = 94.68% 精确验证！）误归属于第 1 行 Normal group，导致与该行 Sens=100%/Spec=99.64% 冲突。 |
| `CLOSED_FORM_TOP40#27` | `10.3389/fonc.2021.606677` | Frontiers in Oncology | `method_M2_aimed_f1_youden_audit` | BENIGN_IDENTICAL_FEATURE_TIE_FP：M2 称 Table 3 Adaboost 在 DC 与 RF 列的 5 项指标完全一致（0.990, 0.967, 0.960, 0.967, 0.961）；核查 Table 2 发现 DC 与 RF 选出高度重合的特征子集（6–7 个完全相同的特征），小样本（n=120）下树模型输出相同预测属良性巧合（GBDT 与 DT 亦同）。 |
| `CLOSED_FORM_TOP40#34` | `10.3389/fonc.2023.1100087` | Frontiers in Oncology | `method_M2_aimed_f1_youden_audit` | DISCRETE_SATURATION_COLLISION_FP：M2 称 Table 3 CT 与 MR Validation 行 6 项指标完全相同（0.996, 0.996, 0.992, 1.000, 1.000, 0.996）；但在小样本增广验证集上仅错 1 个阴性/阳性样本即达天花板离散值，且同表 Training 与 Testing 行 CT vs MR 完全不同（Testing AUC 0.677 vs 0.676, Acc 0.737 vs 0.720）。 |

## 三、🟠 降级 / 轻微笔误 / XML 暂缺清单（共 7 篇）

| ID | DOI | 期刊 | XML | 降级原因 |
|---|---|---|---|---|
| `CLOSED_FORM_TOP40#01` | `10.1016/j.eclinm.2023.102176` | eClinicalMedicine | `XML_VERIFIED` | PMC10474371 Table 2 脚注明确声明 primary cohort 采用 5 折交叉验证（M18 原始报警指向 CV 内部验证行 0.786 vs [0.693,0.717]，属 CV 折均误报）；但外部测试集 1 Radiomics 行亦出现 Acc=82.6 远超 [Sens=60.0, Spec=54.4]（偏离 22.6pp），仍建议人工复核。 |
| `CLOSED_FORM_TOP40#04` | `10.1016/j.eclinm.2022.101336` | eClinicalMedicine | `XML_VERIFIED` | PMC9046105 Table 3 Neutrophils OR=0.09 (0.21–4.66), P=0.987（几何均值 sqrt(0.21×4.66)=0.989，高度疑似 0.99→0.09 笔误）；Table 4 BMI≥24 P=1.302 高度疑似从 OR=1.30 误贴（均不影响核心结论）。 |
| `CLOSED_FORM_TOP40#11` | `10.1038/s41746-025-01885-8` | npj Digital Medicine | `XML_VERIFIED` | PMC12336336 Table 2 生存预测任务 Multi-Task 2 外部验证集（n=51）报 Youden=0.6234 vs Sens+Spec-1=0.6857（差 0.0623）；同表其余 3 行全部精确吻合至 4 位小数（0.7113/0.6571/0.8039），属小样本删失生存任务下的单项偏差/笔误或 bootstrap 口径差异（CI 亦越界 1.0251/1.0372）。 |
| `CLOSED_FORM_TOP40#18` | `10.1017/s2045796024000295` | Epidemiology and Psychiatric Sciences | `XML_VERIFIED` | PMC11362682 Table 1 原文 93 处 95% UI 确为上界在前、下界在后（如 Global 1990: 172.72 [197.44, 150.25]），属系统性排版/格式倒序错误，无数值篡改证据。 |
| `CLOSED_FORM_TOP40#29` | `10.1097/js9.0000000000003422` | International Journal of Surgery (London, England) | `XML_NOT_AVAILABLE` | PMC12825770（Int J Surg 2025）无法通过 NCBI/EPMC 获取全文 XML，按零误报铁律暂缓定为 🔴，保留待出版商 PDF 人工复核。 |
| `CLOSED_FORM_TOP40#30` | `10.1186/s12885-024-12300-y` | BMC Cancer | `XML_NOT_AVAILABLE` | PMC11055382（BMC Cancer 2024）无法通过 NCBI/EPMC 获取全文 XML，按零误报铁律暂缓定为 🔴，保留待出版商 PDF 人工复核。 |
| `CLOSED_FORM_TOP40#38` | `10.2147/cia.s349978` | Clinical Interventions in Aging | `XML_VERIFIED` | PMC8979591 Table 2 原文 Test Cohort 为带 SD 的折均表（KNN mean/SD: Acc=0.863±0.021, Sens=0.576±0.187, Spec=0.741±0.096）；虽然分层折均下 E[Acc] 理论上仍在 [E[Sens], E[Spec]] 内，故 KNN 高度可疑，但因存在折均/非分层切分可能，审慎降级为 🟠。 |

## 四、关键方法学发现（供主账本校准）

1. **Statcheck/M8 组零误报（14/14 = 100% 🔴）**：经典正文 `t/F` 检出（`SC#01` 26 处 F/P 冲突、`SC#02` `t15=0.0215, p=0.0215`）及 M8 临床回归表闭式检出（12 篇）全部在原始 PMC XML 中逐字坐实，无一例列错位或事后校正误报。
2. **Closed-Form Top-40 严格 🔴 存活率 70.0%（28/40）**：自动化闭式解析器在 5 类场景产生假阳性/过度分级：
   - **解析器列错位**：`CF#02`（*Sci Rep* 2024）将阈值 `Inflection point = 41.675` 误读为 `P = 41.675`；
   - **多分类合并单元格**：`CF#23`（*Front Psychol* 2021）将 3×3 混淆矩阵整体准确率 `94.68%` 误归属第 1 行；
   - **5 折交叉验证折均**：`CF#07`（*Nat Commun* 2024）与 `CF#01` 主报警行；
   - **小样本特征重合/离散饱和巧合**：`CF#27`（DC vs RF 选出相同特征子集）、`CF#34`（验证集仅 1 处离散错误）；
   - **系统性排版笔误/倒序 UI**：`CF#18`（GBD 93 行上界在前下界在后）、`CF#04`（`0.99→0.09`、`0.32→1.302` 笔误）。
3. **红队反向加固案例**：`CF#13`（*J Oncol* 2021，平衡测试集 `30+30`）经核验**不是** CV 折均误报；`CF#08`（*Front Pharmacol* 2022，Control 分母 `41 > 表头 n=40`）排除缺失数据可能；`SC#09`（*Sci Rep* 2026）脚注证实为 200 次 bootstrap，非 CV 折均，根因为正/负类标签反转 + CI 复制粘贴。

## 五、完整逐篇裁决表（54 篇）

完整机读结果见 `adv7_verdicts.csv` 与 `adv7_summary.json`。
