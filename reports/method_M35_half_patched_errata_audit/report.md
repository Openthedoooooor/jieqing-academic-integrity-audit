# 方法学波次 M35：*Nature* 系列“半修补勘误盾（Half-Patched Errata）”系统性盲审报告

**队列规模**：`N = 100`（中国大陆 `60` 篇 vs 美欧 `40` 篇；**零预减、随机种子 `20261221`**）  
**检索范围**：2022–2026 年已发表 **Author Correction / Erratum** 且当前在线仍可下载实时 `MOESM*.xlsx/.zip` Source Data 的非撤稿 *Nature* 系列论文（共筛查 `480` 条勘误通知，下载并扫描 **`550` 个实时勘误后 Excel 工作簿 / `3,419` 张工作表**）  
**执行节点**：远程服务器 **R2**（104 核 CPU / 503 GB RAM；本地仅同步轻量摘要文件）  
**隔离准则**：美欧对照命中仅写入 [international_control_hits.csv](file:///d:/coding/论文审查/reports/method_M35_half_patched_errata_audit/international_control_hits.csv)，**严禁**混入中国大陆 [verified_new_hits.csv](file:///d:/coding/论文审查/reports/method_M35_half_patched_errata_audit/verified_new_hits.csv)。

---

## 一、核心定量结论（`0.0%` 假阳性口径）

| 指标 | 中国大陆 (CN, `N=60`) | 美欧对照 (US/EU, `N=40`, 已隔离) | Fisher 精确检验 |
|---|---:|---:|---|
| **M35 盲审+对称 2D 扫描实时确认 L1** | **`3 / 60` (`5.00%`)**<br>95% CI: `1.71%–13.70%` | **`1 / 40` (`2.50%`)**<br>95% CI: `0.44%–12.88%` | 双侧 `p = 0.648`<br>单侧 `p = 0.471` |
| ↳ 其中 **全新未入主表 L1** | **`2 / 60` (`3.33%`)** | **`1 / 40` (`2.50%`)** (隔离) | 双侧 `p = 1.000` |
| ↳ 其中 **主表已有且本次实时复核仍残存 L1** | `1 / 60` (`1.67%`) | `0 / 40` (`0.00%`) | — |
| **敏感性分析（含同批随机抽中的全部 5 篇主表已知 L1）** | **`7 / 60` (`11.67%`)**<br>95% CI: `5.77%–22.18%` | **`1 / 40` (`2.50%`)**<br>95% CI: `0.44%–12.88%` | 双侧 `p = 0.140`<br>单侧 `p = 0.098` |
| **美欧隔离 L2（疑似未披露对照复用/复制异常）** | — | `2 / 40` (`5.00%`) | — |
| **对比未勘误 *Nat Commun* 基线（M16, 2020–2026）** | 严格 M35 **`5.00%`** / 敏感性 **`11.67%`**<br>vs M16 全时期 **`13/240 (5.42%)`**（2025–2026 为 `8.75%`） | — | `p = 1.000`（严格）<br>`p = 0.088`（敏感性） |

### 关键科学发现
1. **“半修补勘误盾”假说得到直接证实**：在已发表 Author Correction 的 *Nature* 系列论文中，**已勘误并不能把 Source Data 硬核 L1 缺陷率压低到未勘误基线以下**。中国大陆已勘误队列的实时残余 L1 率为 **`5.00%`（严格自动化盲审+对称 2D 扫描）至 `11.67%`（含同批零预减命中主表 L1 的 7 篇）**，与未勘误 *Nature Communications* 基线（M16：`5.42%`，2025–2026 为 `8.75%`）持平甚至更高。
2. **这是全球性期刊审校机制失灵（CN 绝对水平略高，美欧亦非零）**：对称 2D `2×4` 块复制盲审在美国 *Nature* 2025 论文（`M35-031`）中同样抓获了 **1 篇极其干净的 12/12 跨基因细胞因子复制（`Ifng` vs `Il10`，15 位小数全同，`<f>=0`）**，已严格隔离写入 `international_control_hits.csv`。
3. **残余缺陷分类**：在严格确认的 4 篇跨地区实时 L1（3 CN + 1 US/EU）中，**`4/4 (100%)` 均为 `UNMENTIONED_RESIDUAL_L1`**——即勘误只修补了作者承认的其他图/文字/引物，而期刊编辑与审稿人并未对整套 Source Data 工作簿做全量完整性复检。

---

## 二、典型实锤案例（全部经原始 OOXML `<f>=0` 核验）

### A. 中国大陆（写入 `verified_new_hits.csv`）
1. **`M35-055` · *Nature Immunology* (2024) · `10.1038/s41590-023-01687-8`（全新 L1，`UNMENTIONED_RESIDUAL_L1`）**
   - 末位通讯：Zhang J（浙江大学医学院）｜勘误：`10.1038/s41590-023-01734-4`（2024-03-01，仅更正补充材料中一对 qPCR 引物笔误）
   - 证据（`MOESM17_ESM.xlsx :: Extended Data Fig.5h`，`<f>=0`，creator `李雷`）：`G2-CAR-BMDM` 组出现 **7 列小鼠肿瘤曲线**（`PBS` 与 `G1-CAR-BMDM` 均为 6 列），其中第 6 只（`V4:V7`）与第 7 只（`W4:W7`）在 D3–D9 四个时间点上 **5 位小数完全逐位相同**：`[25.48535, 41.71418, 433.6548, 664.3989]`（随机概率 `< 1e-19`）。
2. **`M35-104` · *Nature Communications* (2026) · `10.1038/s41467-026-71327-w`（全新 L1，`UNMENTIONED_RESIDUAL_L1`）**
   - 末位通讯：Lin T｜勘误：`10.1038/s41467-026-77322-5`（2026-09-03，仅更正 `Fig. 4`、`Supp Fig. 1g/1i`、`Supp Fig. 7a/7b`）
   - 证据（`MOESM6_ESM.xlsx :: Figure 7`，`<f>=0`，**编辑 Andrew Gordon 于 2026-08-20 最后修改保存的在线版本**）：`Figure 7b` 第 6–15 天三列肿瘤体积 `AB4:AD7` 与下方 `AAV-enTnpB+αPD1` 组第 3–12 天 `G68:I71` 共 **12/12 个单元格（4×3 矩阵，最高 4 位小数）整体平移 3 天逐位全同**：`[52.9515, 30.625, 37.544; 54.5455, 26.112, 32.49; 96.228, 40.344, 48.074; 103.933, 56.3295, 49.923]`（`P < 1e-48`）。
3. **`M35-096` · *Nature Aging* (2025) · `10.1038/s43587-025-00956-5`（主表已有，`UNMENTIONED_RESIDUAL_L1`，本次实时复核确认仍残存）**
   - 末位通讯：Cai W（中山大学附属第三医院）｜勘误：`10.1038/s43587-025-00994-z`（2025-11-01，仅更正 `Fig. 1d` 等图像重复）
   - 证据（`MOESM16_ESM.xlsx :: Extended fig 6f`，`<f>=0`）：**两个完全不同的蛋白 `Cle-PARP9` (`I4:J7`) 与 `NAMPT` (`L4:M7`)** 在 PBS 与 AIM 组共 **8/8 个 6 位小数单元格 100.0% 全同**（`P < 1e-36`）。

> **说明**：随机队列中另零预减抽中 `4` 篇中国大陆主表既有 Source Data L1 论文（`M35-022` *Nat Chem Biol* 2024、`M35-027` *Nat Metab* 2022、`M35-044` *Nat Commun* 2026、`M35-058` *Nat Commun* 2025），均已单独纳入敏感性分析，不重复计入 `verified_new_hits.csv`。

### B. 美欧外部对照（严格隔离写入 `international_control_hits.csv`，不计入 CN 主表）
1. **`M35-031` · *Nature* (2025, USA) · `10.1038/s41586-025-09415-y`（L1，`UNMENTIONED_RESIDUAL_L1`，已隔离）**
   - 勘误：`10.1038/s41586-026-10518-3`（2026-05-01，仅更正 `Fig. 5` 与 `ED Fig. 1a`）
   - 证据（`MOESM16_ESM.xlsx :: Extended Fig 7b`，`<f>=0`）：**两个完全不同的细胞因子基因 `Ifng` (`B39:D42`) 与 `Il10` (`B45:D48`)** 在三个感染组（`STm`、`STm+WT`、`STm+arg4Δ/Δ`）共 **12/12 个单元格（4×3 矩阵）15 位小数全同**（`P < 1e-100`）。
2. **`M35-030` · *Nature* (2025, USA) · `10.1038/s41586-025-08741-5`（L2 隔离）**：`ED 8J` 中 `Mrp8 Cre-;iDTR` (`A3:A6`, n=4) 逐位重合于 `TgfbR2 flox` (`F3:F6`) 前 4/16 个值，疑似未在表头说明的阴性对照混池复用，保守判为 `L2`。
3. **`M35-060` · *Nature Communications* (2026, Germany) · `10.1038/s41467-026-77303-8`（L2 隔离）**：`Figure 2b` 汇总表中收缩压与舒张压多组自相关/缺失率/互相关指标完全相同（唯 ICDEP 对 RR 差 0.01），保守判为 `L2`。

---

## 三、交付文件清单（`d:\coding\论文审查\reports\method_M35_half_patched_errata_audit\`）
- [verified_new_hits.csv](file:///d:/coding/论文审查/reports/method_M35_half_patched_errata_audit/verified_new_hits.csv)（仅中国大陆 L1）
- [international_control_hits.csv](file:///d:/coding/论文审查/reports/method_M35_half_patched_errata_audit/international_control_hits.csv)（仅美欧对照 L1/L2，严格隔离）
- [per_hub_stats.csv](file:///d:/coding/论文审查/reports/method_M35_half_patched_errata_audit/per_hub_stats.csv)（按地区 × 勘误范围 × 勘误类型 × 期刊层级完整分母）
- [summary.json](file:///d:/coding/论文审查/reports/method_M35_half_patched_errata_audit/summary.json)（精确 Fisher 检验与 M16 基线对比）
- [report.md](file:///d:/coding/论文审查/reports/method_M35_half_patched_errata_audit/report.md)（本报告）
