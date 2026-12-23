# 方法学波次 M41 — 生物医学 *Nature* 旗舰子刊盲法机制对照报告（CN `N=40` vs 纯 US/EU `N=40`）

> **盲法锁定校验（SHA-256）**：`976e57f6e6a6b170f8c21e0eee7a71e1eafde43928c2448b274edd8de43288f4`（`SEED = 20261241`，全部 `80` 篇盲号 `M41-001..M41-080` 及 `599` 份源数据工作簿完成扫描与人工零假阳性核查后锁定 `blind_grades_locked.json`，解盲前校验哈希一致）。

## 1. 队列设计与严格均衡匹配
- **期刊范围（2023–2026，含公开 `MOESM*.xlsx/.xls` Source Data）**：`7` 本生物医学 *Nature* 旗舰子刊精确 `1:1` 期刊匹配：
  - *Nature Medicine* (`6 vs 6`)、*Nature Immunology* (`6 vs 6`)、*Nature Cell Biology* (`6 vs 6`)、*Nature Biotechnology* (`5 vs 5`)、*Nature Metabolism* (`6 vs 6`)、*Nature Chemical Biology* (`5 vs 5`)、*Nature Cancer* (`6 vs 6`)。
- **Arm A（中国大陆 `CN`）**：`40` 篇（`40` 位独立末位/通讯 PI，共 `338` 份工作簿；**零预剔除**历史命中）。
- **Arm B（纯 `US/EU`）**：`40` 篇（`40` 位独立末位/通讯 PI，共 `261` 份工作簿；**全作者列表零大陆/港/澳/台合作者或单位**）。

## 2. 核心发现与机制二分检验

| 分组 | 样本量 (`N` / 独立PI / 工作簿) | 总 L1 检出 (`%`, Wilson 95% CI) | `1.0×` 精确复制粘贴克隆 (`EXACT_1X`) | 合成缩放/偏移/中点/公式 (`SYNTHETIC`) | 洁净数 |
|---|---:|---:|---:|---:|---:|
| **Mainland CN** | `40` / `40` / `338` | **`1/40` (`2.50%`, `[0.44%, 12.88%]`)** | **`1/40` (`2.50%`, `[0.44%, 12.88%]`)** | **`0/40` (`0.00%`, `[0.00%, 8.76%]`)** | `39/40` |
| **Pure US/EU** | `40` / `40` / `261` | **`1/40` (`2.50%`, `[0.44%, 12.88%]`)** | **`1/40` (`2.50%`, `[0.44%, 12.88%]`)** | **`0/40` (`0.00%`, `[0.00%, 8.76%]`)** | `39/40` |

- **Fisher 精确检验（双侧）**：
  - 总 L1：`OR = 1.00`, `p = 1.0000`
  - `EXACT_1X_COPY_PASTE_CLONE`：`OR = 1.00`, `p = 1.0000`
  - `SYNTHETIC_SCALAR_AFFINE_MIDPOINT_OR_FORMULA`：`p = 1.0000`（`0/40` vs `0/40`）

> **跨领域机制一致性结论**：本波次在生物医学 *Nature* 旗舰子刊中**完整复现**了化学/材料领域（`M36+M37+M38+M39`，纯 US/EU `N=200`：`7/200 = 3.50%` `1.0×` 克隆、`0/200 = 0.00%` 合成异常）的机制基线——纯 US/EU 在**两大领域合计 `N=240`** 中呈现 **`8/240 (3.33%)` `1.0×` 精确复制粘贴克隆**，而 **`0/240 (0.00%)` 合成缩放/偏移/中点/造假公式**。同时需公平指出：在本波次随机抽样的顶级生物医学旗舰子刊 `N=40` 横截面中，中国大陆组同样未检出合成型造假（`0/40`），仅检出 `1/40`（`2.50%`）`1.0×` 克隆且该论文已有勘误通知，提示合成型异常高度集中于特定重复异常热点实验室而非随机旗舰 PI。

## 3. 已验证并严格隔离的异常明细（`0` 跨文件污染）

### A. 中国大陆组（仅写入 `verified_new_hits.csv`）
- **`M41-079`** | *Nature Cell Biology* 2026 | `PMID 41398051` | `DOI 10.1038/s41556-025-01829-0` | **Li He**（中国科学技术大学附属第一医院）
  - 机制：`EXACT_1X_COPY_PASTE_CLONE`（`workbook_total_formulas = 0`, `target_range_formulas = 0`）
  - 证据：`Ext Data Fig. 6k` 中 `S45:S59`（`shMFN1 / Rep3`）与 `T45:T59`（`shMFN2 / Rep1`）**`15/15` 完全一致**（`6` 位小数，`max|diff| = 0.0`）；`Ext Data Fig. 8i` 中 `Q47:Q61`（`shMTFP1-2 / Rep1`）与 `R47:R61`（`shMTFP1-2 / Rep2`）**`15/15` 完全一致**。
  - 状态：未撤稿；PubMed 记录存在既有勘误通知（🔵 `ErratumIn: Nat Cell Biol. 2026 Aug;28(8):1772, 10.1038/s41556-026-02017-4`）。
  - 证据图：`evidence/M41-079_proof.jpg`（`219 KB`，已通过视觉核查）。

### B. 纯 US/EU 对照组（仅写入 `international_control_hits.csv`，严格隔离）
- **`M41-049`** | *Nature Cell Biology* 2026 | `PMID 42056493` | `DOI 10.1038/s41556-026-01931-x` | **Lee Zou**（Duke University School of Medicine, Durham, NC, USA）
  - 机制：`EXACT_1X_COPY_PASTE_CLONE`（`workbook_total_formulas = 0`, `target_range_formulas = 0`）
  - 证据：`Fig. 2`（`Fig. 2D Fiber assay ATM cGAS DKO rescue`）中 `AS20:AS119`（`Mock / Repeat2`）与 `BG20:BG119`（`DKO rescue cGAS K427/428A / Repeat1`）**`100/100` 完全一致**（`99` 个唯一 `8–10` 位高精度浮点数，`max|diff| = 0.0`）。
  - 状态：未撤稿，无既有勘误通知（`CommentsCorrections: []`）。
  - 证据图：`evidence/M41-049_proof.jpg`（`172 KB`，已通过视觉核查）。

## 4. 关键良性假阳性排雷记录（盲法阶段剔除）
- `M41-064`：Legacy `.xls`（`Fig.1q/1r/2k`）共享 X 轴为同一批 `14` 例样本的配对 X–Y 相关性散点图，非克隆。
- `M41-022` / `M41-058` / `M41-027`：明示复用的跨图对照/基准组（`H1/Primed/shLUC`、`Untreated` 等）。
- `M41-020` / `M41-007`：明示空白扣除（`Corrected RLU = Raw - 35153`）与校准平移（`CE = Value - 5`）。
- `M41-006`：质谱同系物质量差步长（`28.0313 Da = C2H4`）。
- `M41-053` / `M41-058`（`Figure S16`）/ `M41-042`：计数除以后续测序深度/视野面积产生的量化网格（非合成中点）。
