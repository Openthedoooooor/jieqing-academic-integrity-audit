# Cluster C202 审计报告：福州大学（C199）Ring-1 升级与厦门大学化学学院同省对照

**生成时间 (UTC)**：2026-12-21T00:51:22.183228+00:00  
**运行节点**：R2 (`104 CPUs / 503 GiB RAM`)  
**去重护盾**：`143,614` DOIs / `251,668` PMIDs / `92,327` PMCIDs（与 `C199` 全部 65 篇扫描论文及 5 篇种子 **0 重叠**）

## 1. 核心结论（执行摘要）

- **总计净扫描**：**`32` 篇**非种子、去重后公开 Source Data Excel 论文（Arm 1 Ring-1 同 PI 扩展 `4` 篇；Arm 2 福州大学光催化/化学非 Ring-1 独立 PI `8` 篇；同省对照厦门大学化学化工学院 `20` 篇）。
- **新增 L1 实锤（0.0% FP，双图已通过 200-DPI 视觉复核）**：**`2` 篇**（均未撤稿）：
  1. **福州大学 Ring-1（`Zizhong Zhang` 同课题组非种子）`PMC7297725`** (`10.1038/s41467-020-16742-3`, 2020 *Nature Communications*) — `Figure 8b` EIS Nyquist **`Zre(Pt/SiC) = 1.200000 × Zre(Cu2O-Pt/SiC) - 27.400000`**，全部 `58/58` 频点机器零误差 (`max |err| = 4.26e-14 Ω`, `<f>=0`)。**与 `C199` 种子 `PMC10550947`（`Zizhong Zhang`, 2023 *Nat Commun*）使用完全相同的 `1.2000×` EIS 缩放指纹！** 并且发现 `Zizhong Zhang` 与 `Jinlin Long` 共同署名了 `C199` 的两篇 FZU L1 种子（`PMC10550947`、`PMC12549993`），确认属**同一光催化实验室聚集现象**。
  2. **厦门大学化学对照 `PMC10495402`** (`10.1038/s41467-023-41250-5`, 2023 *Nature Communications*, `Haiping Xia`) — **跨多张图、多张 Sheet 的系统性 UV-Vis 等比缩放克隆** (`<f>=0`)：`Supp Fig. 13` 全部 `1,101/1,101` 波长点满足 `0.01mL = blank/1.02`、`0.04mL = blank`、`0.1mL = 1.04×0.01mL`、`2.0mL = 1.04×0.5mL` (`max rel err = 2.18e-16`)；`Supp Fig. 14` 满足 `2h = 1.15×2a` (`err = 0.0`) 且 `2g = blank`；另见 `Supp Fig. 12a` (`1/1.1, 1/1.08, 1/1.2, 0.90`) 与 `Fig 6f` (`Br−/Cl− = 1/1.1`)。
- **新增 L2 高度可疑**：**`1` 篇**：
  - **厦门大学 `PMC13009509`** (`10.1038/s41467-026-69506-w`, 2026 *Nature Communications*, `Z Chen`) — `Supplementaby Fig. 42a` 原位拉曼 `-1.0 V` 与 `-1.2 V` 在全部 `879/879` 个波数点上精确逐位相同（5 位小数一致），审慎定级为 `L2_PROBABLE`（不计入 L1）。

## 2. 分队列精确分母与命中统计 (`per_hub_stats.csv`)

| 队列 (`hub_id`) | 臂 | 机构 / PI | EPMC 总数 | 护盾排除 | 净扫描 (`N`) | L1 | L2 | L1 率 | 备注 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `R1_FZU_ZizhongZhang` | Arm1 | FZU — Zizhong Zhang | 4 | 3 | 1 | **1** | 0 | **100.0%** | `PMC7297725` L1（`1.2x-27.4` EIS） |
| `R1_FZU_JinlinLong` | Arm1 | FZU — Jinlin Long | 3 | 2 | 1 | 0 | 0 | 0.0% | `PMC13066637` 良性共用参考谱 |
| `R1_FZU_YiJunXu` | Arm1 | FZU — Yi-Jun Xu | 2 | 2 | 0 | 0 | 0 | N/A | 2/2 已在主护盾中 |
| `R1_NCU_YiwangChen` | Arm1 | NCU — Yiwang Chen | 6 | 3 | 2 | 0 | 0 | 0.0% | `PMC12078634`、`PMC9981560` 清洁 |
| `R1_SUDA_YangPeng` | Arm1 | SUDA — Yang Peng | 11 | 3 | 0 | 0 | 0 | N/A | 无可下载 `.xlsx` Source Data |
| `R23_FZU_ChemPhoto` | Arm2 | FZU 光催化/化学（非 Ring-1 PI） | 178 | 0 | 8 | 0 | 0 | **0.0%** | 全部良性排除（单位换算/归一化/MD） |
| `CTRL_XMU_Chem` | Arm2 | 厦门大学化学化工学院（对照） | 250 | 0 | 20 | **1** | **1** | **5.0%** | `PMC10495402` L1；`PMC13009509` L2 |
| **合计** | — | — | — | — | **32** | **2** | **1** | **6.25%** | 零重叠 C199 |

## 3. Fisher 精确检验（双侧）

- **FZU 光催化/化学（非 Ring-1：`0/8`） vs 厦门大学化学对照（`1/20` L1）**：**`p = 1.0000`**（无统计学显著差异）。
- **FZU 光催化/化学（`0/8`） vs 厦门大学化学对照（`2/20` L1+L2）**：**`p = 1.0000`**。
- **FZU Ring-1（`1/2`） vs FZU 非 Ring-1（`0/8`）**：`p = 0.2000`（提示异常高度局限于 `Zizhong Zhang` / `Jinlin Long` 课题组内部，而非全院蔓延）。
- **FZU Ring-1（`1/2`） vs 厦门大学化学对照（`1/20` L1）**：`p = 0.1775`。

## 4. 新增实锤证据图

- `evidence/PMC7297725_Fig8b_EIS_affine_clone.jpg` — `Zre(Pt/SiC)` vs `1.2 × Zre(Cu2O-Pt/SiC) - 27.4` 残差图（`max |err| = 4.26e-14 Ω`）
- `evidence/PMC10495402_SuppFig13_UVVis_scalar_clone.jpg` — `Supp Fig. 13` 逐波长比值直线图（`1.020000`, `1.000000`, `1.040000`）

## 5. 科学判断与反确认偏差说明

1. **福大内部呈"课题组聚集"特征**：`C199` 命中的 `Zizhong Zhang` 与 `Jinlin Long` 两篇 L1 互为共同作者，本次在 `Zizhong Zhang` 早期非种子论文 `PMC7297725`（2020）中再次捕获完全相同的 **`1.2000×` EIS Nyquist 缩放指纹**，而学院其他 `8` 位非 Ring-1 PI 均为 `0/8` 清洁。
2. **对称零误报检验发现同省对照亦有实锤**：严格执行同一套 0.0% FP 标准，在原本作为清洁对照的厦门大学化学化工学院 `20` 篇论文中检出 `1` 篇多图系统性 UV-Vis 等比克隆 L1（`PMC10495402`, *Nat Commun* 2023）及 `1` 篇原位拉曼逐位重复 L2（`PMC13009509`, *Nat Commun* 2026）。
