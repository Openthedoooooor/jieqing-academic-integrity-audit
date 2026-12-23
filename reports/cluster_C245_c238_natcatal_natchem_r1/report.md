# Cluster C245 审计报告 — C238 *Nature Catalysis* & *Nature Chemistry* 旗舰阳性 Ring-1 扩展审计

- **执行节点**：R2 (`104 CPUs, 503 GiB RAM`)
- **审计范围**：2019–2026 年 7 本 *Nature* Portfolio 期刊（`Nat Commun`, `Nat Catal`, `Nat Chem`, `Nat Mater`, `Nat Energy`, `Commun Chem`, `Commun Mater`），严格剔除 3 篇 C238 种子论文：
  - `10.1038/s41929-023-00968-7` (Peng Wu / Hao Xu, ECNU, *Nat Catal* 2023)
  - `10.1038/s41557-026-02168-9` (Ben-Lin Hu, CAS NIMTE, *Nat Chem* 2026)
  - `10.1038/s41557-024-01480-6` (Zhihong Wei / Jian Zhang, SXU/NWPU, *Nat Chem* 2024)
- **取证标准**：0.0% 假阳性；全量 OOXML `<f>` 公式扫描；精确逐位复制/常值平移/比例缩放/仿射变换检测；10 类良性陷阱排除；300 DPI 取证图目视核验；Crossref/PubMed 撤稿与勘误核查。

## 一、分实验室分母与命中统计（100% 洁净口径）

| 实验室 (Hub) | 原始候选 | 排除同名/错单位 | 无 Source Data `.xlsx` | `scanned_clean` | **L1** | **L2** | 命中率 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Peng Wu` & `Hao Xu` (ECNU) | 4 | 1 | 1 | **2** | **1** | 0 | **50.0%** |
| `Ben-Lin Hu` (CAS NIMTE) | 0 | 0 | 0 | **0** | 0 | 0 | 0.0% |
| `Zhihong Wei` (SXU) & `Jian Zhang` (NWPU 化学/高分子) | 13 | 3 | 6 | **4** | 0 | 0 | 0.0% |
| **合计** | **17** | **4** | **7** | **6** | **1** | **0** | **16.7%** |

> 说明：`Ben-Lin Hu` 已同时核查其两个 OpenAlex 作者 ID（主 ID `A5045820753` 共 71 篇、种子 ID `A5072187510` 共 4 篇）及 EuropePMC，确认在 2019–2026 年上述 7 本期刊中除种子论文 `10.1038/s41557-026-02168-9` 外无其余论文。

## 二、新增确证 L1 发现

### `10.1038/s41467-021-27828-x` (*Nature Communications*, 2022-01-13, PMID `35027532`)
- **标题**：*Intra-crystalline mesoporous zeolite encapsulation-derived thermally robust metal nanocatalyst in deep oxidation of light alkanes*
- **通讯作者**：`Honggen Peng` (南昌大学)、`Chi He` (西安交通大学)、`Taicheng An` (广东工业大学)、`Sheng Dai` (ORNL/UTK)
- **目标团队角色（公平归因）**：**`Peng Wu`（华东师范大学）为第 8/15 位合作作者（非通讯作者）**
- **NSFC 资助号**（据原文 Acknowledgements）：`21976078`, `21922606`, `21876139`, `21773016`
- **撤稿/勘误状态**：`None`（Crossref 与 PubMed 均无撤稿或勘误记录）
- **取证文件**：`41467_2021_27828_MOESM3_ESM.xlsx`（全工作簿 OOXML `has_<f>=False`，0 公式）
- **机制与数值铁证**：
  - 主图 **`Fig. 7b`**（*"XRD patterns of Pd@IM-S-1 and Pd/S-1 before and after thermal treated at 800 oC for 8 h in argon"*）中，两种不同催化剂 **`Pd@IM-S-1` (cols E/F)** 与 **`Pd/S-1` (cols I/J)** 的 **全部 `1,499` 行原始 PXRD 整数计数（`5.04°`–`64.96°`，步长 `0.04°`）逐位完全一致**：
    - `max|ΔX| = 0.000000°`, `max|ΔY| = 0`, 精确相等 `1,499 / 1,499 (100.00%)`
    - 强度范围 `35–2,140` 计数（全部为整数），`std(Y) = 227.30`，Pearson `r = 1.000000000000`
  - **跨表铁证（`Supplementary Fig. 3`）**：同一工作簿 `Supplementary Fig. 3` 中：
    - `Pd@IM-S-1` (cols D/E) 与 `Fig. 7b` 的 `Pd@IM-S-1` **完全逐位一致（`1,499/1,499`）**；
    - 但 `Supplementary Fig. 3` 的 **`Pd/S-1` (cols F/G)** 为**完全不同的实测谱图**（强度 `31–2,573`，与 `Fig. 7b` 的 `Pd/S-1` 相比 `max|ΔY| = 615`, `mean|ΔY| = 31.25`, `std(ΔY) = 61.85`, 仅 `35/1,499` 偶然相等，`r = 0.968739`）。
- **取证图**：[`evidence/s41467-021-27828-x_fig7b_pxrd_clone.jpg`](evidence/s41467-021-27828-x_fig7b_pxrd_clone.jpg)（已 300 DPI 目视核验）

## 三、其余已审计洁净论文与排除说明

1. **已审计洁净（5 篇，全部 0 L1 / 0 L2）**：
   - `10.1038/s41929-025-01465-9` (*Nat Catal* 2026, ECNU Peng Wu & Hao Xu)：无精确复制/平移/缩放/仿射；L2 最高为 `fig.2i` 相邻平滑曲线 (`r=0.999996`)。
   - `10.1038/s41929-021-00641-x` (*Nat Catal* 2021, NWPU Jian Zhang)：`Fig.2 b` 精确重合列为共享 `Potential (V vs. RHE)` X 轴。
   - `10.1038/s41467-021-26853-0` (*Nat Commun* 2021, NWPU Jian Zhang)：0 发现。
   - `10.1038/s41467-023-37251-z` (*Nat Commun* 2023, NWPU Jian Zhang)：精确平移/重合列分别为 `Time (h)` 与 `Chemical Shift (ppm)` X 轴；`=G5*10000` 为良性单位换算。
   - `10.1038/s41929-025-01316-7` (*Nat Catal* 2025, NWPU Jian Zhang)：无精确复制；L2 抽检均为 `Chemical Shift` / `E (V)` X 轴。
2. **同名/错单位排除（4 篇）**：
   - `10.1038/s41467-023-42977-x`（Hao Xu, CAS 上海药物所，非 ECNU）
   - `10.1038/s41467-019-13351-7`（Zhihong Wei, 德国 Leibniz-Institut für Katalyse，非 SXU）
   - `10.1038/s41467-019-10885-8`（Jian Zhang, 德国 TU Dresden，非 NWPU）
   - `10.1038/s41467-020-17068-w`（Jian Zhang, 香港城市大学，非 NWPU）
3. **无 Source Data `.xlsx`（7 篇）**：
   - `10.1038/s42004-019-0233-1`、`10.1038/s42004-021-00620-0`、`10.1038/s41929-023-00959-8`、`10.1038/s41467-020-15141-y`、`10.1038/s41467-020-15668-0`（Publisher Correction）、`10.1038/s41467-022-30873-9`、`10.1038/s41557-025-01945-2`（`MOESM2_ESM.zip` 仅含 DFT `.xyz`/`.docx`，无 Excel）。
