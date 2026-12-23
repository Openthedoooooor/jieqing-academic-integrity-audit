# ADV-8 敌对红队独立复核报告（`Wave3_NaturePortfolio_SourceData` 全量 12 篇 + `M13` 30/127 + `M2` 30/102）

> **执行标准**：全部原始 Excel（`nature.com` / `static-content.springer.com`）与原始 PMC JATS XML/HTML 表格均在远程服务器 **R2** 重新拉取并逐格人工复核；严格执行 `SEED=20261208` 分层随机抽样与 Wilson 95% 置信区间。

## 一、三大高风险流核心裁决总表

| 数据流 | 总数 / 抽样 / 实测 | 🔴 `PRIORITY`（95% CI） | 🟠 `QUALIFIED` | 可复现保留率 `🔴+🟠`（95% CI） | ❌ 假阳性 `FP`（95% CI） | ⚪ 待核 | 治理建议 |
|---|---:|---:|---:|---:|---:|---:|---|
| **`Wave3_NaturePortfolio_SourceData`** | `12 / 12 / 12` | **11/12 = 91.7%** (`64.6–98.5%`) | 1/12 = 8.3% | **12/12 = 100.0%** (`75.8–100.0%`) | **0/12 = 0.0%** (`0.0–24.2%`) | 0 | **严禁清除！恢复 ADV-1 误驳的 5 篇旗舰案** |
| **`method_M13_regression_closure`** | `127 / 30 / 30` | **12/30 = 40.0%** (`24.6–57.7%`) | 10/30 = 33.3% | **22/30 = 73.3%** (`55.6–85.8%`) | **8/30 = 26.7%** (`14.2–44.4%`) | 0 | **隔离重审（重点清洗 `C2` 与 `C3`）** |
| **`method_M2_aimed_f1_youden_audit`** | `102 / 30 / 28` | **17/28 = 60.7%** (`42.4–76.4%`) | 8/28 = 28.6% | **25/28 = 89.3%** (`72.8–96.3%`) | **3/28 = 10.7%** (`3.7–27.2%`) | 2 | **定向清洗（排除 P 值表/综述表/消融重复）** |

## 二、重大反转发现：`Wave3_NaturePortfolio_SourceData` 12/12 全部可复现（推翻 ADV-1 误驳！）

**ADV-1 此前误将 Top-30 中的 5 篇 Wave-3 论文判定为 `RETRACT_CLAIM_FP` 的根本原因**：`live_unique_l1_papers_master.csv` 中该流的 `evidence_brief` 字段为空字符串，导致 ADV-1 脚本仅跑了 `exact_block_copy` 检测器，而**完全未核验 `wave3_verified_findings.json` 中的原始 `signature_summary` 签名**！

本次直接在 R2 对全部 **12/12** 篇原始 Excel 工作簿逐格复核，结果令人震撼：
- **全部 5 篇被 ADV-1 误驳的论文均为铁证级 🔴 `PRIORITY_INVESTIGATION`**：
  - `10.1038/s41590-020-0699-0`（*Nature Immunology* 2020）：`MOESM5` LPS `F.2b/F.2c=[10.8]*6`, `F.2d/F.2b=[92.0]*6`；`MOESM9` F.4b **6/8 组**精确 `Rep2/Rep1=1.112000 & Rep3/Rep1=0.940000`（第 7 组 `Rep3/Rep1=0.940000`）。
  - `10.1038/s41587-022-01281-7`（*Nature Biotechnology* 2022）：`MOESM6::Fig_1_b` `R42(IPA1-UTR4) - R36(IPA1-Pro8) = +0.006460` **8/8 植株精确恒定**（`max_res=0.0`）。
  - `10.1038/s41467-023-44464-9`（*Nature Communications* 2024）：`MOESM5::Figure 3e & 4b`（`wb_f=748`）硬编码 **`STD = 0.030000 × AVE` 至 15 位小数**，且 `Figure 4b R20` 留有中文批注 **`'不给三个'`**。
  - `10.1038/s42255-020-00324-0`（*Nature Metabolism* 2020）：`MOESM3::1b` **11/11 剂量** `F-E = [0,0,+2,-8,0,-3,-2,0,0,0,+1]` 精确整数平移并保留 8–9 位小数（`1c` 另含键盘敲击尾数 `...465465...`）。
  - `10.1038/s41467-020-20723-x`（*Nature Communications* 2021）：`MOESM4::Figure 5 5c` 跨组跨时间点 7 位有效数字原样回收（`Man-MPs D0 #1–#7 == Met@MPs D0 #1–#7`）。
- 其余 7 篇中 6 篇为 🔴（含 `W3-L1-01` *Nat Cell Biol* **242+12 个活 `=3*Mean-Rep2-Rep1` 反解公式**、`W3-L1-10` *Nat Cancer* 2026 `ExFig.7j KRAS` **4/4 组 32/32 格恒定倍数且同表 MDM2 正常波动**），1 篇（`W3-L1-11` *NSMB* 2026）因 `1-y=a(1-x)` 在理论上不能 100% 排除共享基线荧光归一化而审慎评为 🟠 `QUALIFIED`。

## 三、`method_M13_regression_closure`（`30/127`）假阳性根因与分层特征

- **假阳性率**：**`8/30 = 26.7%`**（95% CI `14.2–44.4%`）。
- **假阳性根因分布**：
  - `z_labeled_as_Wald`：**4 篇**（`PMC12975247`, `PMC12905897`, `PMC13663129`, `PMC12546742`）—— 作者将 `z = β/SE` 误标为 `Wald`/`Wald χ²`，导致 `C2_Wald_B_SE` 分层误报率高达 **5/9 = 55.6%**！
  - `Wald_chi2_labeled_as_Z`：**1 篇**（`PMC12182082`）。
  - `profile_likelihood_CI_vs_Wald_CI`：**1 篇**（`PMC13779911`，标准 R `confint(glm)` 非对称区间）。
  - `linear_beta_parsed_as_OR`：**1 篇**（`PMC13008222`）。
  - `parser_column_shift_beta_as_OR`：**1 篇**（`PMC12323053`）。
- **结论**：**建议对 `M13`（127 篇）执行与 `M33` 同款的定向隔离与重审**，优先对 `C2` 增加 `|printed - B/SE| < 0.02` 与 `|printed - (B/SE)²| < 0.05` 双容差过滤器，并排除线性回归 `β` 与 R profile-likelihood CI。

## 四、`method_M2_aimed_f1_youden_audit`（`30/102`，实测 `28` 篇）假阳性根因

- **假阳性率**：**`3/28 = 10.7%`**（95% CI `3.7–27.2%`），另有 2 篇（`PMC11228685`, `PMC12852002`）因 PMC/EuropePMC 429/503 限流暂列 `PENDING_EXTERNAL_ASSET`。
- **假阳性根因分布**：
  - `p_values_parsed_as_metrics`：**1 篇**（`PMC11589516` `Supp Table S1` 为 `P value vs. radiologist`）。
  - `cited_literature`：**1 篇**（`PMC9394801` `Table 1` 明确为 `"Summary of related work"`）。
  - `ablation_duplicate_config`：**1 篇**（`PMC13452226` `Table 5` 逐步添加 vs 移除中的相同配置行）。
- **🟠 审慎降级亮点**：`PMC11347340` 全部 **6/6 行** 的 `F1` 精确等于 **`HM(Sens, Spec)`**（而非 `HM(PPV, Sens)`），证明系**指标公式误用**而非数据造假；`PMC10700264`（`n≈91`, `AUC=1.000`）与 `PMC10885392`（K/EU-TIRADS 二分类阈值高度重合）属小样本/临床阈值碰撞。
- **未见纯 CV 折平均导致的假阳性**：硬核 `🔴` 案例（`17/28 = 60.7%`）多数存在跨行多指标不可能（如 `PMC12448597` `Spec=0.984` 与 `FPR=0.2` 和为 `1.184`、`PMC10544369` `F1=6.15`、`PMC13456936` 混淆矩阵 `TP/FP/TN/FN` 与报告率直接冲突）。

## 五、交付文件清单

- [adv8_wave3_all12.csv](file:///d:/coding/论文审查/reports/red_team_ADV8_legacy_wave3_m13_m2/adv8_wave3_all12.csv)
- [adv8_m13_sample30.csv](file:///d:/coding/论文审查/reports/red_team_ADV8_legacy_wave3_m13_m2/adv8_m13_sample30.csv)
- [adv8_m2_sample30.csv](file:///d:/coding/论文审查/reports/red_team_ADV8_legacy_wave3_m13_m2/adv8_m2_sample30.csv)
- [adv8_summary.json](file:///d:/coding/论文审查/reports/red_team_ADV8_legacy_wave3_m13_m2/adv8_summary.json)
- [ADV8_REPORT.md](file:///d:/coding/论文审查/reports/red_team_ADV8_legacy_wave3_m13_m2/ADV8_REPORT.md)
