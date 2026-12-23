# Cluster C257 — 四家国家专科旗舰医院零预排除干净分母对照审计报告

- **执行服务器**: R2 (`104 CPUs`)
- **采样策略**: 严格零预排除（`pre_subtraction = false`），每院目标 `N = 15` 篇不同末位作者公开 `.xlsx/.xls` Source Data OA 论文，**严格医院隶属锁定**（排除复旦中山医院、通用华西医院、首都儿研所及外地儿童医院）。
- **方法学加固**: 全量执行 `SKILL.md Section 5` 全部 8 条对抗性审查护栏（API-only DOI↔PMID 锁定、分离 `workbook_total_formulas` 与 `target_range_formulas`、逐字表头提取、11 类良性 FP 陷阱排除、Guardrail #7 部分组 `>=70%` 固定增量检测、校准调查分级措辞）。
- **实际样本量**: **`N = 58`**（`ZOC_SYSU = 15`, `SH9H_SJTU = 15`, `WCHS_SCU = 15`, `BCH_CCMU = 13`；共扫描 `151` 个公开 Excel 工作簿，解析 `147` 个）。

> [!NOTE]
> `BCH_CCMU`（北京儿童医院）在严格末位作者隶属锁定（排除首都儿研所等）与公开 `.xlsx/.xls` 附件约束下，跨 2020–2026 Springer/Nature/PLoS/BMC OA 语料实得 **`13/15`** 篇不同末位 PI 论文，已在分母中如实单列。

## 1. 分中心干净分母汇总

| 中心代码 | 医院名称 | `N` (不同末位PI) | Excel 文件数 | **L1 (优先调查)** | **L2 (审慎标注)** | **Clean** | **L1 占比** | 事后重叠 (`post-hoc`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `ZOC_SYSU` | Zhongshan Ophthalmic Center, Sun Yat-sen University | 15 | 42 | **0** | 0 | 15 | 0.00% | 0 |
| `SH9H_SJTU` | Shanghai Ninth People's Hospital, SJTU | 15 | 38 | **0** | 1 | 14 | 0.00% | 0 |
| `WCHS_SCU` | West China Hospital of Stomatology, Sichuan University | 15 | 46 | **1** | 0 | 14 | 6.67% | 0 |
| `BCH_CCMU` | Beijing Children's Hospital, Capital Medical University | 13 | 25 | **0** | 0 | 13 | 0.00% | 1 |
| **合计** | **Top-4 国家专科旗舰医院** | **58** | **151** | **1** | **1** | **56** | **1.72%** | **1** |

## 2. 已核验发现详情（校准调查分级措辞）

### 🔴 L1 — 优先调查 (`Priority Investigation`)
- **医院 / 中心**: 四川大学华西口腔医院 (`WCHS_SCU`)
- **论文**: `PMID=40750776` | `PMCID=PMC12317061` | `DOI=10.1038/s41467-025-62540-0` | *Nature Communications* (2025)
- **末位/通讯作者**: `Jian Wang`（口腔疾病防治全国重点实验室 / 华西口腔医院修复科）
- **标题**: *Peptide-based rigid nanorod-reinforced gelatin methacryloyl hydrogels for osteochondral regeneration and additive manufacturing.*
- **异常类别**: `EXACT_1X_CLONE`（原始光谱逐点零误差克隆）
- **位置与公式分离**: `41467_2025_62540_MOESM10_ESM.xlsx` 工作表 `Supplementary Fig. 2`，`B3:B65538`（逐字表头：`PRN / Absorption intensity`）vs `D3:D65538`（逐字表头：`Pb / Absorption intensity`）；`workbook_total_formulas = 5`，`target_range_formulas = 0`；`docProps/core.xml` `creator = Junjin Zhu`。
- **量化证据**: 反应产物 `PRN` 与未反应前体 `Pb` 全部 **`65,536/65,536`** 个 ¹H NMR 强度点位（含微弱基线热噪声）完全一致（`max|PRN - Pb| = 0.000e+00`，`std = 89.5824`）；对照前体 `Pa`（`F3:F65538`）完全独立（仅 `1/65,536` 偶然相等，`max|Δ| = 1,919`）。正文明确说明 `PRN` 由 `Pa` 与 `Pb` 按约 `4:3` 共价反应生成，物理上不可能与未反应前体 `Pb` 共享同一仪器的逐点基线噪声。
- **在线状态**: Crossref `updated-by: []`，PubMed `pubtype: ['Journal Article']`（**未撤稿、无勘误**）。
- **视觉证据图**: [WCHS_SCU_40750776_SuppFig2_NMR_clone.jpg](evidence/WCHS_SCU_40750776_SuppFig2_NMR_clone.jpg)（已本地 `read_file` 人工视觉复核）。
- **审慎结论**: 该异常构成可独立复现的高优先级数据核验信号；在未获取原始 MestReNova FID 文件及作者答复前，不排除整理 Source Data 时误将 `Pb` 光谱重复粘贴至 `PRN` 列或存在替代提交。

### 🟠 L2 — 审慎/待核 (`Qualified — Alternative Explanations Possible`)
- **医院 / 中心**: 上海交通大学医学院附属第九人民医院 (`SH9H_SJTU`)
- **论文**: `PMID=42168182` | `PMCID=PMC13385907` | `DOI=10.1038/s41467-026-73058-4` | *Nature Communications* (2026)
- **末位作者**: `Jiahui Du`
- **异常类别**: `EXACT_1X_CLONE_PRISM_EXPORT`
- **详情**: `MOESM16_ESM.xlsx` `Figure 4b, c, h` 顶部绘图区 `Control`（`C3:E23`）重复 3 列、`CKO`（`F3:J23`）重复 5 列完全相同 16 位浮点数；但同表第 26 行以下完整保留原始 `β-actin Ct` / `Runx2 Ct` 与实时公式（`=E26-C26`, `=AVERAGE(F26:F34)`, `=POWER(0.5,H26)`；`workbook_total_formulas = 3464`）。高度符合 GraphPad Prism 导出或排版重复列格式问题，无原始 Ct 伪造证据，审慎定为 `L2`。

## 3. 已排除的良性假阳性陷阱（0% FP 控制）
- 整数列平凡触发的 `D2b_decimal_tail_lock`（`190` 条）
- `SH9H_SJTU PMID=42103951`：WGCNA 二元性状 `p.GS.Con === p.GS.IC`（`10,347` 基因双侧 p 值对称恒等）及 `RichFactor / FoldEnrichment` 单位缩放
- `WCHS_SCU PMID=42864361` 与 `ZOC_SYSU PMID=40355702`：qPCR `ΔΔCt = ΔCt − mean(ΔCt_ctrl)` 恒定偏移
- `ZOC_SYSU PMID=39271703`：`observed / percent.observed` 百分比换算
- `ZOC_SYSU PMID=39030266`（*Nat Med* 2024）：`Figure 5b` 3 位评分者 `k/3` 离散 Likert 均值导致的 `Δ = -0.333333` 部分组触发
- `WCHS_SCU PMID=41896249`：`Fig. S26-S34` 原始整数计数除以 `35` 的离散量化（`×35` 全为精确整数）
- `ZOC_SYSU PMID=39537822`：`Figure 6l` `Density log2`（`±1` 对应整数 2 倍密度比）
- `BCH_CCMU PMID=42402552`：`Table S11` 孟德尔随机化 `b = (lo_ci + up_ci) / 2` 对称 95% CI 中点恒等
- `SH9H_SJTU PMID=41720932`：单检验 `p_value == p_adj`

## 4. 与国内精英医院对照基准对比
- 本批 Top-4 国家专科旗舰医院（`C257`）：**`L1 = 1/58 (1.72%)`**，**`L2 = 1/58 (1.72%)`**，**`Clean = 56/58 (96.55%)`**。
- 与既有 Top-4 综合旗舰医院（`C208`：`1/80 = 1.25%`）及中科院 12 所（`3/226 = 1.33%`）高度一致，显著低于热点科室/问题团队基线。
