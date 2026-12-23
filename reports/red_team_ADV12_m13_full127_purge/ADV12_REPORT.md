# ADV-12 全量敌对红队裁决与清洗报告（`method_M13_regression_closure` 127/127）

> **执行环境**：远程服务器 **R2**（复用 `~/adv8_work/m13_xml` 30 篇缓存 + 新拉取 92 篇 PMC/EuropePMC 原始 JATS XML，另 5 篇因接口限流按 `m13_verified_audit_v2.json` 原始表格单元格人工复核）；全部 **127/127** 篇 PubMed 实时状态均已复核（`0` 撤稿、`0` 勘误）。

## 一、127/127 全量最终裁决总表

| 裁决类别 | 篇数 | 占比 | 治理动作 |
|---|---:|---:|---|
| 🔴 **`PRIORITY_CONFIRMED_M13`** | **68** | **53.5%** | 保留为高优先级数学不可能实锤 |
| 🟠 **`QUALIFIED_M13`** | **25** | **19.7%** | 保留为审慎降级（排版笔误/漏印负号/单格笔误） |
| ❌ **`RETRACT_CLAIM_FP`** | **34** | **26.8%** | **立即从 Master 清洗剔除（写入 `m13_purge_dois.json`）** |
| **合计（`🔴+🟠` 保留率 73.2%）** | **127** | **100.0%** | **100% 完成无遗漏** |

- **ADV-8 复用 30 篇**：🔴 `12` / 🟠 `10` / ❌ `8`
- **本次新增 97 篇**：🔴 `56` / 🟠 `15` / ❌ `26`

## 二、按主触发规则分层统计（`C1 / C2 / C3 / C4`）

| 主规则类型 | 总数 | 🔴 `PRIORITY` | 🟠 `QUALIFIED` | ❌ `FP` | 假阳性率 |
|---|---:|---:|---:|---:|---:|
| `C1_OR_expB` | 45 | 34 | 9 | 2 | **4.4%** |
| `C2_Wald_B_SE` | 37 | 9 | 6 | 22 | **59.5%** |
| `C3_OR_CI_Pgt1` | 36 | 18 | 10 | 8 | **22.2%** |
| `C4_P_flip_CI` | 9 | 7 | 0 | 2 | **22.2%** |

## 三、全部 34 篇 `RETRACT_CLAIM_FP` 根因分布

| 假阳性根因 (`fp_cause`) | 篇数 | 占 FP 比例 |
|---|---:|---:|
| `z_labeled_as_Wald` | 21 | 61.8% |
| `profile_likelihood_CI_vs_Wald_CI` | 5 | 14.7% |
| `parser_column_shift_P_as_Wald` | 2 | 5.9% |
| `Wald_chi2_labeled_as_Z` | 2 | 5.9% |
| `parser_double_hyphen_range_separator` | 1 | 2.9% |
| `linear_beta_parsed_as_OR` | 1 | 2.9% |
| `parser_column_shift_beta_as_OR` | 1 | 2.9% |
| `parser_column_shift_inflection_as_P` | 1 | 2.9% |

## 四、关键审计洞察

1. **`z_labeled_as_Wald` 是头号假阳性来源**：在全部 `RETRACT_CLAIM_FP` 中占 **21/34 (61.8%)**，作者普遍将 `z = β/SE` 置于 `"Wald"` / `"Wald χ²"` 列头下（如 `PMC12999793` 11/11 行、`PMC13138412` 14/14 行、`PMC12465473` 7/7 行）。
2. **`profile_likelihood_CI_vs_Wald_CI` 与解析器误位移**：检出 `5` 篇标准 R/Firth 非对称 `profile-likelihood` 95% CI 误报、`2` 篇 `"P (Wald)"` 列误解析、`1` 篇双连字符 `--` 范围分隔符误判为负号、`1` 篇 `"Inflection point"` 拐点值误位移至 `P` 值列。
3. **保留的 68 篇 🔴 案例全部为硬核数学崩溃**：典型如 `OR/HR` 严格越界自身 `95% CI`（如 `PMC12105317` 6/6 行、`PMC13500878` 4/4 行、`PMC12290569`）、全表 `exp(β)` 与 `OR` 剧烈矛盾（如 `PMC11272545` 12/12 行、`PMC11265283` 11/11 行）、`CI` 宽泛跨 `1.0` 却 `P < 0.001` 或反之。

## 五、交付文件清单

- [m13_all127_adjudicated.csv](file:///d:/coding/论文审查/reports/red_team_ADV12_m13_full127_purge/m13_all127_adjudicated.csv)
- [m13_purge_dois.json](file:///d:/coding/论文审查/reports/red_team_ADV12_m13_full127_purge/m13_purge_dois.json)
- [m13_summary.json](file:///d:/coding/论文审查/reports/red_team_ADV12_m13_full127_purge/m13_summary.json)
- [ADV12_REPORT.md](file:///d:/coding/论文审查/reports/red_team_ADV12_m13_full127_purge/ADV12_REPORT.md)
