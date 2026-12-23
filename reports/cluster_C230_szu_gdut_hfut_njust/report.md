# Cluster C230 审计报告：4 所高成长工科/综合高校 Source Data Excel 零预扣除基准（N=80）

- **生成时间**: 2026-12-21T02:40:59Z
- **审计口径**: 2023–2026 *Nature Communications* / *Communications* 系列 OA（含 Source Data Excel，`.zip` 自动递归解包），每校 `N=20` 位独立 PI，**零预扣除（Zero Pre-Subtraction）**，事后核查历史集群重叠。
- **总规模**: **80** 篇论文 / **217** 个 Excel 工作簿；事后重叠 **31/80** 篇（均已透明标记；2 篇 L1 命中均与历史集群重叠情况在下方逐项列明）；Crossref/PubMed 实时撤稿 **0** 篇，勘误 **0** 篇。
- **总发现**: **`2` 篇 0.0% FP 铁证 L1**（总检出率 **`2.50%`**，其中末位通讯作者归属 L1 **`1` 篇**，非主导合作单位 L1 **`1` 篇**）；`L2 = 0`；**纯净分母 `78/80 = 97.50% CLEAN`**。

## 1. 分校完整纯净分母表（Per-Hub Clean Denominators）

| 高校 | 样本量 N | 独立 PI | 末位作者 | 校内合作作者 | Excel 文件数 | 事后重叠 | L1 (总) | L1 (末位) | L2 | CLEAN | Clean % | L1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **SZU** | 20 | 20 | 20 | 0 | 44 | 10 | **0** | 0 | 0 | 20 | 100.00% | 0.00% |
| **GDUT** | 20 | 20 | 7 | 13 | 99 | 5 | **1** | 0 | 0 | 19 | 95.00% | 5.00% |
| **HFUT** | 20 | 20 | 13 | 7 | 40 | 15 | **0** | 0 | 0 | 20 | 100.00% | 0.00% |
| **NJUST** | 20 | 20 | 16 | 4 | 34 | 1 | **1** | 1 | 0 | 19 | 95.00% | 5.00% |

## 2. 已确认 0.0% FP L1 命中（均经原始 OOXML `<f>=0` + 300-DPI 视觉核验）

### [NJUST] `10.1038/s41467-025-68088-3` (PMID `41462021`, 2025 *Nature Communications*)
- **归属角色（Fair Attribution）**: last_author (corresponding; Excel creator '维 仲' = first author Wei Zhong)
- **事后历史重叠**: `NONE` | **撤稿/勘误**: 均无
- **核心铁证**: MOESM9_ESM.xlsx Supp Fig.73 (<f>=0, 26 rows, -3..+3 V): independent electrode metals Sn_rep1/Au_rep1 = 0.91111111111111 (CV=1.39e-16, machine epsilon). Across all 9 current columns (Cu/Au/Sn replicates, 1,001 fractional digits), digits '2' (234, 23.38%) and '5' (219, 21.88%) = 453/1,001 (45.25%, binomial p=1.55e-72, chi2=484.90, p=9.80e-99), classic hand-typed fabrication. Supp Fig.51 also shows 125/324 (38.6%) '2'/'5' enrichment.
- **300-DPI 视觉证据图**: `evidence/c230_njust_41462021_sfig73.png`

### [GDUT] `10.1038/s41467-026-75687-1` (PMID `42463659`, 2026 *Nature Communications*)
- **归属角色（Fair Attribution）**: co_author_campus (NOT GDUT-led; senior/last author is Defeng Xing, HIT; Excel creator 'Eva Ho')
- **事后历史重叠**: `C186,C206` | **撤稿/勘误**: 均无
- **核心铁证**: MOESM7_ESM.xlsx SI-Fig.44b (<f>=0, 1,001 rows, 1.000..2.000 VRHE): 5 independent NaCl concentration LSV curves (1, 1.5, 2, 2.5, 3 M) are exact machine-epsilon scalar multiples of 1 M NaCl: ratios = 1.533333333333 (CV=2.25e-16), 3.093333333333 (CV=1.44e-16), 4.180000000000 (CV=1.19e-16), 4.733333333333 (CV=2.11e-16). First-difference noise correlation r(diff_1M, diff_1.5M) = 1.000000000000000 (n=1,000), proving direct scaling including stochastic noise. Fair attribution: HIT-led paper, GDUT co-author only.
- **300-DPI 视觉证据图**: `evidence/c230_gdut_42463659_sifig44b.png`

## 3. 已排除的典型良性假阳性陷阱（0.0% FP 守门记录）

- `SZU | PMID=42957692`: `figure3c/d/e` 高斯拟合 x 轴孔径平移（+3/+5 nm 网格）→ 良性。
- `SZU | PMID=43078810`: `fig7c/d` `HD_percentage` 与计数呈固定比值 `118.93`（总细胞数/100）；`s48` 为确定性评分指标 → 良性。
- `SZU | PMID=40419776`: `Fig2D` z-score 离散量表重复数值 → 良性。
- `SZU | PMID=42649214`: `=C3*0.005`（200 fps 相机帧转秒）→ 良性。
- `SZU | PMID=41413665`: `=J513+22`（基因组 22-bp 附着位点坐标）→ 良性。
- `SZU | PMID=42303610`: XML `fraction_pct_mismatch` 为 Case%/Image 双单位分母表 → 良性。
- `GDUT | PMID=38965253`: TGA 温度斜坡起始点偏差 `-0.031°C` → 良性。
- `GDUT | PMID=42098136`: FTIR 波数轴平移 `4 cm⁻¹` → 良性。
- `GDUT | PMID=41587993`: 排放因子模型 `CO2/CH4` 固定换算系数 → 良性。
- `GDUT | PMID=42463659 SI-Fig.8`: 理论 DFT 晶面弹性模量线性曲线 → 良性（但**同工作簿 `SI-Fig.44b` 实测 LSV 曲线确认为 L1 铁证！**）。
- `GDUT | PMID=42907452`: PRM 肽段参考列表跨表复用 → 良性。
- `HFUT | PMID=41006253`: 时间轴归零公式 `=A1596-1695.589` → 良性。
