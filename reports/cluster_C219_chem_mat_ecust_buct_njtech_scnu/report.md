# Cluster C219: 中国化学/化工特色高校零预减 Source Data Excel 基准审计报告

- **设计**: 4 所未覆盖高校 × `N=20` 独立末位通讯 PI = **80 篇**（2024–2026 *Nature Communications* / *Communications Chemistry* / *Communications Biology* OA，共 **107** 个 manifest 工作簿，**103** 个 xlsx/xlsm 完成高精度 rescan）
- **总计**: `scanned_clean = 74`, **`L1 = 5`** (`6.25%`), **`L2 = 1`** (`1.25%`), `L1+L2 = 6` (`7.50%`), 已有勘误/更正 = **2**（均在 BUCT，无撤稿）

## 分校分母统计 (`per_hub_stats.csv`)

| 机构 | 论文数 | 独立PI | 工作簿 | Clean | L1 | L2 | L1率 | L1+L2率 | 已有勘误 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **ECUST** (East China University of Science and Technology) | 20 | 20 | 20 | 17 | **2** | **1** | 10.0% | 15.0% | 0 |
| **BUCT** (Beijing University of Chemical Technology) | 20 | 20 | 24 | 20 | **0** | **0** | 0.0% | 0.0% | 2 |
| **NanjingTech** (Nanjing Tech University) | 20 | 20 | 29 | 19 | **1** | **0** | 5.0% | 5.0% | 0 |
| **SCNU** (South China Normal University) | 20 | 20 | 34 | 18 | **2** | **0** | 10.0% | 10.0% | 0 |

## 已核验 L1 / L2 命中清单 (`verified_new_hits.csv`)

| 机构 | PMCID / DOI | 年份 / 期刊 | 末位作者 | 等级 | 异常类型 | 公式数 | 核心证据 |
| :--- | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| ECUST | `PMC12397247` (`10.1038/s41467-025-63341-1`) | 2025 Nature Communications | Zong-lin Li | **L1** | `EXACT_MIDPOINT_REPLICATE_IMPUTATION` | 0 | Headers explicitly read Experiment1/Experiment2/Experiment3 with 0 formulas. 24/34 numeric triplets across 4 sheets satisfy Exp3=(Exp1+Exp2)/2 exact or rounded to +-0.5e-6, including 7-dp parity leak 0.5327235 in Fig. 3b (0.531561, 0.533886, 0.5327235) and 9/9 (100%) in Supp. Fig. 4b PagluGDH. |
| ECUST | `PMC13462575` (`10.1038/s41467-026-75150-1`) | 2026 Nature Communications | Kang Fei Liu | **L1** | `DUAL_AXIS_EXACT_SCALAR_MULTIPLICATION` | 0 | 0 formulas in workbook. Two distinct tensile curves of R-CNTF in Supp. Fig. 7a (visually verified in SI p.9) satisfy Strain_F/Strain_B = 0.986437-0.986494 (176/176 rows) and Load_G/Load_C = 0.92728958-0.92729184 (175/175 rows, 100.0%, zero noise). |
| ECUST | `PMC13458083` (`10.1038/s41467-026-74197-4`) | 2026 Nature Communications | Guan Wang | **L2** | `LIVE_AVERAGE_REPLICATE_IMPUTATION` | 44 | SI p.20 states 'mean +- SD from three biological replicates', but 6 individual replicate cells inside the raw n=3 matrix contain live =AVERAGE(...) formulas computing the mean of the other two replicates (e.g. K12=AVERAGE(L12:M12), G13=AVERAGE(E13:F13), I20=AVERAGE(H20,J20)). |
| NanjingTech | `PMC12491509` (`10.1038/s41467-025-63853-w`) | 2025 Nature Communications | Shuangjun Chen | **L1** | `EXACT_SCALAR_MULTIPLICATION_8_9` | 0 | 0 formulas in workbook. Fig. 3b visually verified (main PDF p.5) plots 30%-20C and 50%-20C as distinct IL-content cocrystal gels. Across 1,176/1,176 consecutive rows (100.0%), Displacement is identical and Peel strength(50%-20C) = Peel strength(30%-20C) * 8/9 (0.888888888889), zero noise. |
| SCNU | `PMC11101624` (`10.1038/s41467-024-48613-6`) | 2024 Nature Communications | Chen Wang | **L1** | `EXACT_SCALAR_MULTIPLICATION_099_09801` | 0 | 0 formulas in workbook. Fig. 7B visually verified (main PDF p.10) claims current & power density of PESM 'before and after biofouling (bacteria attachment)'. Across ALL 36/36 rows (100.0%), After Current = Before * 0.99 and After Power = Before * 0.9801 (=0.99^2), zero noise. |
| SCNU | `PMC12321983` (`10.1038/s42003-025-08623-6`) | 2025 Communications Biology | Xiaoyun Wang | **L1** | `EXACT_MIDPOINT_REPLICATE_IMPUTATION` | 0 | 0 formulas in workbook. Fig. 2d caption claims 'RT-qPCR experiments ... in S2 cells (n = 3)'. 11/12 numeric triplets (91.7%: GF-Control 5/6, GF-Folate 6/6) satisfy col3=(col1+col2)/2 exact or rounded to +-0.5e-6; the 12th triplet (r2 GF-Control: 1.026334, 0.974342, 1.100338) differs from the exact midpoint 1.000338 by exactly +0.100000 (single-digit transcription typo). |

## 视觉核验与假阳性排除（0.0% FP）

- **`SCNU PMC11101624` Fig. 7B**: 主文 PDF p.10 渲染图确认 `Before biofouling` 与 `After biofouling` 为两条独立标注曲线；电流密度全 36/36 行精确 `×0.99`，功率密度全 36/36 行精确 `×0.9801 (=0.99²)` → **确认 L1**。
- **`NanjingTech PMC12491509` Fig. 3b**: 主文 PDF p.5 渲染图确认 `30%-20°C` 与 `50%-20°C` 为不同 IL 含量的独立曲线；1,176/1,176 行位移相同、剥离强度精确 `×8/9 (0.888889)` → **确认 L1**。
- **`ECUST PMC13462575` Supp. Fig. 7a**: SI PDF p.9 渲染图确认面板 (a) 绘制 R-CNTF 5 条独立拉伸曲线；`B,C` 与 `F,G` 175/175 行 `Strain ×0.98648` 且 `Load ×0.92729` → **确认 L1**。
- **`ECUST PMC12663121` Supp. Fig. 20**: SI PDF p.20 渲染图与图注确认 `10mg` 曲线系 `Before` 曲线除以 `t=0` 值 (`1.16068`) 的基线归一化重绘 → **排除为良性 (`BENIGN_REPLOT`)**。
- **其余排除项**: BUCT `PMC13396442`（中点列显式标注 `average`）、BUCT `PMC12660761`（自旋极化 COHP 反对称 `-1.0`）、BUCT `PMC12717102`（RRDE 收集效率 `0.20837` 及 Raman 展示缩放 `0.5`）、SCNU `PMC12764954`（`SEM=SD/7`）、ECUST `PMC13065738`（DFT 自由能阶梯）、NanjingTech `PMC11039726`（热电 `PF=S²σ`）、BUCT `PMC13381967`（标曲/NH₃ 分子量换算）。

## 已有出版通知（Crossref / PubMed）

- **BUCT `PMC12518808`** (`10.1038/s41467-025-64141-3`): 2026-12-02 Correction (`10.1038/s41467-026-80425-8`).
- **BUCT `PMC12660761`** (`10.1038/s41467-025-65273-2`): 2026-11-30 Correction (`10.1038/s41467-026-80454-3`).
