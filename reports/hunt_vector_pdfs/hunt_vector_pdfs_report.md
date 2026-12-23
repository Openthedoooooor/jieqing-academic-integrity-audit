# 未标记杰青开放获取（OA）PDF 矢量图谱、散点云与全文统计核查专项报告（Agent 18）

> **生成时间（UTC）**：2026-12-15T17:17:07Z  
> **核心引擎**：R2 16 核并行执行校准版 v1.1 `pdf_vector_spectra.py`（SHA-256 `4a7e1f50...`）+ `stat_forensics.py`（只读复用）+ 生物医学下标扩展全文 `statcheck` + 原始 Source Data Excel / Supplementary Table S1 交叉复算  
> **零误报原则**：对全部 52 条矢量原始预警与 20 条全文统计原始预警执行 **100% 人工视觉与数学复核**，坚决剔除一切良性假阳性。

## 一、核心审计结论总览

| 审计维度 | 核心指标 | 结果 |
| :--- | :--- | :--- |
| **样本规模（严格未撤稿/未关注）** | 生命科学部（`31525*–32525*`）+ 医学部（`81925*–82525*`）OA PDF | **100 篇**（生命 52 + 医学 48，覆盖 **92 位独立 PI**、13 本主流 OA 期刊、**1,651 页**）|
| **矢量对象提取覆盖率** | 含真矢量图 PDF / 曲线数 / 散点分组数 | **49/100 篇**含真矢量对象（**773 条**矢量曲线、**1,062 个**散点云分组；100/100 无超时报错）|
| **矢量谱图/散点取证** | 原始预警 -> 严格核验确认造假命中 | **52 条原始预警**（10 篇，90% 论文零预警） -> **0 条确认造假命中**（52/52 全部确证为良性假阳性并归档）|
| **全文统计核查（Statcheck）** | 基线提取 / 下标扩展提取 / 一致数 / 原始预警 | 基线 **56 条**（8 预警） -> 下标扩展 **233 条**（213 一致，20 原始预警；剔除 13 条假阳性）|
| **严格确证统计异常（零误报）** | **L1 显著性结论反转** + **L2 算术/转录错误** | 共确证 **9 项异常**（**5 项 L1 重大显著性决策错误** + **4 项 L2 算术/转录错误**，涉及 **4 篇未撤稿论文**；其中 2 项 L1 进一步在主文异常触发的附表 S1 中实证发现）|
| **高风险资助簇发现** | 同一 NSFC 杰青基金号跨论文聚集 | **NSFC `32025017`（中国科大张智团队）** 2025 年两篇顶刊论文（`PMC12003881` *Nat. Commun.* 与 `PMC11714174` *Adv. Sci.*）包揽全部 **5 项 L1 显著性决策错误** 及 2 项 L2 错误，且均获作者公开 **Source Data Excel / Table S1** 铁证复算确认 |

## 二、样本构成与真矢量产出分布（100 篇严格未标记 OA PDF）

| 期刊 | 审计 PDF 数 | 含真矢量曲线 PDF | 含矢量散点分组 PDF | 图形特征 |
| :--- | ---: | ---: | ---: | :--- |
| Nature Communications | 31 | 22 | 27 | 高真矢量产出期刊 |
| Advanced Science | 16 | 2 | 3 | 高真矢量产出期刊 |
| PNAS | 12 | 3 | 9 | 高真矢量产出期刊 |
| eLife | 10 | 4 | 5 | 高真矢量产出期刊 |
| Communications Biology | 8 | 2 | 2 | 高真矢量产出期刊 |
| Journal of Nanobiotechnology | 6 | 0 | 0 | PMC PDF 内嵌位图为主 |
| Nucleic Acids Research | 6 | 1 | 3 | 高真矢量产出期刊 |
| Signal Transduction and Targeted Therapy | 3 | 0 | 0 | PMC PDF 内嵌位图为主 |
| Cell Discovery | 2 | 0 | 0 | PMC PDF 内嵌位图为主 |
| EMBO Journal | 2 | 0 | 0 | PMC PDF 内嵌位图为主 |
| Plant Biotechnology Journal | 2 | 0 | 0 | PMC PDF 内嵌位图为主 |
| PLOS Biology | 1 | 0 | 0 | PMC PDF 内嵌位图为主 |
| Redox Biology | 1 | 0 | 0 | PMC PDF 内嵌位图为主 |

## 三、严格确证的 L1 / L2 统计取证命中明细（9 项，涉及 4 篇未撤稿杰青论文）

| 编号 | 级别 | PMCID / DOI | 期刊（年份） | 杰青基金号 / 通讯作者 | 位置与面板 | 论文报告值 | 精确重算 / 原始数据实证 |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `STAT-VER-01` | **L1** | `PMC12003881`<br>`10.1038/s41467-025-58851-x` | Nature Communications (2025) | `32025017`<br>Zhi Zhang / Juan Li / Peng Cao (USTC) | Main p.2 (Fig. 1i left) & MOESM1 Table S1 p.27<br>Fig. 1i left (maleDC vs maleSC PWT) | `F(1, 8) = 3.169, p = 0.0288 (omnibus Two-Way RM-ANOVA)` | Analytic & Source Data exact: F(1, 8) = 3.1688, P = 0.1129 (n.s.) |
| `STAT-VER-02` | **L1** | `PMC12003881`<br>`10.1038/s41467-025-58851-x` | Nature Communications (2025) | `32025017`<br>Zhi Zhang / Juan Li / Peng Cao (USTC) | Main p.4 (Fig. 2q left) & MOESM1 Table S1 p.28<br>Fig. 2q left (maleSC EYFP vs eNpHR PWT) | `Main: F(1, 8) = 10.10, p = 0.0099; Table S1: F(1, 10) = 10.10, P = 0.0099 (n=5 vs 5)` | Analytic F(1,8)=10.10 -> p=0.0130; Source Data exact: F(1, 8) = 4.9105, P = 0.0575 (n.s.) |
| `STAT-VER-03` | **L1** | `PMC11714174`<br>`10.1002/advs.202406766` | Advanced Science (2025) | `32025017`<br>Zhi Zhang / Yuanyin Wang / Wenjuan Tao (USTC & AHMU) | Main p.3 (Fig. 1H) & s003 Table S1 p.22<br>Fig. 1G-H (RTPP preference ratio, ARS-Saline vs ARS-BEO) | `t(15) = 0.0215, p = 0.0215 (Unpaired two-sample t-test, n=9 vs 8)` | Exact two-tailed p = 0.9831 (one-tailed p = 0.4916, n.s.) |
| `STAT-VER-04` | **L1** | `PMC11714174`<br>`10.1002/advs.202406766` | Advanced Science (2025) | `32025017`<br>Zhi Zhang / Yuanyin Wang / Wenjuan Tao (USTC & AHMU) | Supporting Info s003 Table S1 p.23 (Main Fig. 4K, p.6)<br>Fig. 4K (ACCGlu GCaMP6f, mCherry n=8 vs ChR2-mCherry n=5) | `Unpaired two-sample t-test: t(11) = 5.059, P = 0.6994 (n.s.)` | Exact two-tailed p = 0.000368 (p < 0.001, highly significant) |
| `STAT-VER-05` | **L1** | `PMC11714174`<br>`10.1002/advs.202406766` | Advanced Science (2025) | `32025017`<br>Zhi Zhang / Yuanyin Wang / Wenjuan Tao (USTC & AHMU) | Supporting Info s003 Table S1 p.23 (Main Fig. 4N, p.6)<br>Fig. 4N (ACCGABA GCaMP6f, mCherry n=6 vs ChR2-mCherry n=7) | `Unpaired two-sample t-test: t(11) = 3.478, P = 0.1454 (n.s.)` | Exact two-tailed p = 0.00516 (p < 0.01, significant) |
| `STAT-VER-06` | **L2** | `PMC11926267`<br>`10.1038/s41467-025-57992-3` | Nature Communications (2025) | `32225020`<br>Hongying Zhu / Wei Xiong (USTC) | Main p.14 (Fig. 7c-d) & MOESM6 Source Data Fig_7d.xlsx<br>Fig. 7c-d (SA-beta-Gal staining, n=9,9,3,3,3) | `F(4, 22) = 17.29, P = 5.50e-9 (One-way ANOVA)` | Analytic F(4,22)=17.29 -> p=1.51e-6 (275x off); Source Data exact: F(4, 22) = 32.8532, P = 5.4972e-9 |
| `STAT-VER-07` | **L2** | `PMC11714174`<br>`10.1002/advs.202406766` | Advanced Science (2025) | `32025017`<br>Zhi Zhang / Yuanyin Wang / Wenjuan Tao (USTC & AHMU) | Main p.3 (Fig. 1C left) & s003 Table S1 p.22<br>Fig. 1C left (EPM open-arm entries, CON n=9, ARS n=7, ARS-BEO n=7) | `F(2, 20) = 16.67, p = 0.0026 (One-way ANOVA)` | Exact p = 5.49e-5 (47.3x smaller than reported p = 0.0026) |
| `STAT-VER-08` | **L2** | `PMC12003881`<br>`10.1038/s41467-025-58851-x` | Nature Communications (2025) | `32025017`<br>Zhi Zhang / Juan Li / Peng Cao (USTC) | Main p.9 (Fig. 6p left) vs MOESM1 Table S1 p.33 & Source Data<br>Fig. 6p left (Optogenetic inhibition PWT, EYFP n=5 vs eNpHR n=5) | `Main p.9: F(1, 8) = 9.699, p = 0.0035` | Exact (confirmed in Table S1 p.33 & Source Data): F(1, 8) = 9.6991, P = 0.0144 (4.1x off) |
| `STAT-VER-09` | **L2** | `PMC11189531`<br>`10.1038/s41467-024-49541-1` | Nature Communications (2024) | `32125019`<br>Fangang Meng / Yina Ma (Capital Med Univ & BNU) | Main p.6 (ACC-amygdala 25-30 Hz RM-ANOVA)<br>Main text p.6 (Supplementary Fig. 7e, f) | `Interaction: F(1, 71) = 1.83, p = 0.191, eta_p^2 = 0.03` | Exact p = 0.1804 (delta_p = 0.0106; both non-significant > 0.18) |

### 重点实证案例深度解剖

#### 案例 1：`PMC12003881`（*Nature Communications* 2025, `10.1038/s41467-025-58851-x`, 基金 `32025017`, 中国科大张智/李娟/曹鹏）—— **原始 Source Data 实证 2 项 L1 显著性反转 + 1 项 L2 P 值错贴**
1. **Fig. 1i（左，PWT，主文 p.2 & 附表 S1 p.27）— L1 显著性反转**：主文与 Supplementary Table 1 均将双因素重复测量方差分析组间主效应报告为 `F(1, 8) = 3.169, p = 0.0288`（表 S1 另列事后检验 `D0 P=0.8139, D2 P=0.0120`）。解析计算与作者原始数据 `MOESM4_ESM.xlsx`（`Figure 1` R53–R55）精确复算均为 **`F(1, 8) = 3.1688, P = 0.1129`（不显著！）**。
2. **Fig. 2q（左，PWT，主文 p.4 & 附表 S1 p.28）— L1 原始数据重算不显著 + 自由度冲突**：主文报告 `n = 5/组; F(1, 8) = 10.10, p = 0.0099`（解析 P 为 `0.0130`），附表 S1 p.28 写为不可能的 `F(1, 10) = 10.10, P = 0.0099`。直接复算作者公开 `MOESM4_ESM.xlsx`（`Figure 2` R29–R33），组间主效应仅为 **`F(1, 8) = 4.9105, P = 0.0575`（未达显著！）**——而紧邻的 `Fig. 2q right`（R35–R39）精确复算得 `F(1, 8) = 23.1887, P = 0.001329`，与论文 `F1,8 = 23.19, p = 0.0013` 完全一致！
3. **Fig. 6p（左，PWT，主文 p.9）— L2 主文 P 值错贴**：原始数据与附表 S1（p.33）均证实精确值为 `F(1, 8) = 9.699, P = 0.0144`，主文图注误贴为上一行 `Fig. 6n` 的 `p = 0.0035`（4.1 倍偏差）。

![HIT-01 & HIT-02 PMC12003881 Source Data 复算铁证](evidence_pngs/HIT1_PMC12003881_Fig1i_2q_SourceData.png)

#### 案例 2：`PMC11714174`（*Advanced Science* 2025, `10.1002/advs.202406766`, 基金 `32025017`, 中国科大张智/安徽医大王元银/陶文娟）—— **3 项 L1 显著性决策错误 + 1 项 L2 47.3 倍算术矛盾**
1. **Fig. 1H（RTPP，主文 p.3 & 附表 S1 p.22）— L1 统计量被 P 值覆盖**：主文与附表 S1 均报告 `t15 = 0.0215, p = 0.0215`，但 `t(15) = 0.0215` 精确双尾 **`p = 0.9831`**。
2. **Fig. 4K & Fig. 4N（附表 S1 p.23 对应主文 p.6）— 2 项 L1 显著性反转**：`Fig. 4K` 报告 `t11 = 5.059, P = 0.6994`（精确 **`p = 0.000368`**）；`Fig. 4N` 报告 `t11 = 3.478, P = 0.1454`（精确 **`p = 0.00516`**）。
3. **Fig. 1C（左，主文 p.3 & 附表 S1 p.22）— L2 47.3 倍不一致**：报告 `F(2, 20) = 16.67, p = 0.0026`，精确 **`p = 5.49 × 10^-5`**。

![HIT-03/04/05/07 PMC11714174 主文与附表 S1 铁证](evidence_pngs/HIT2_PMC11714174_Main_TableS1_Errors.png)

#### 案例 3：`PMC11926267`（*Nature Communications* 2025, `10.1038/s41467-025-57992-3`, 基金 `32225020`, 中国科大朱红英/熊伟）—— **原始 Source Data 实证 L2 F 值转录错误（275 倍 P 值不自洽）**
- 主文 p.14 Fig. 7c–d 报告 `F(4, 22) = 17.29, P = 5.50e-9`（解析 `p = 1.51e-6`，差 275 倍）；基于作者原始 `Fig_7d.xlsx` 精确复算为 **`F(4, 22) = 32.8532, P = 5.4972e-9`**，铁证证明 `P = 5.50e-9` 准确而 `F = 17.29` 系转录笔误。

![HIT-06 PMC11926267 Fig. 7d Source Data 复算](evidence_pngs/HIT3_PMC11926267_Fig7d_SourceData.png)

#### 案例 4：`PMC11189531`（*Nature Communications* 2024, `10.1038/s41467-024-49541-1`, 基金 `32125019`, 首都医大孟凡刚/北师大马燚娜）—— **L2 轻微非决策算术偏差**
- 主文 p.6 报告 `Interaction: F(1, 71) = 1.83, p = 0.191`，解析精确值为 `p = 0.1804`（`Δp = 0.0106`），双方均不显著，不影响科学结论。

## 四、假阳性剔除日志（FP-Rejection Log：52 项矢量预警 + 13 项统计预警 = 65 项全量归档）

| 假阳性类别 | 来源引擎 | 剔除数 | 涉及论文 | 成因机理 | v1.2 引擎优化建议 |
| :--- | :--- | ---: | :--- | :--- | :--- |
| **VEC-FP-01: ECDF Cumulative Probability Asymptote (y = 1.0)** | `pdf_vector_spectra (vector_flat_zero_noise_segment)` | 17 | PMC12914037 (15 alerts, p.10 Fig. 7n-o); PMC11991698 (2 alerts, p.8 Fig. 5C) | Empirical cumulative distribution functions (ECDFs) mathematically reach and stay identically flat at y = 1.0 for all x >= max(sample), causing PDF exporters to compress tail vertices into a straight chord. | Suppress flat-segment alerts when curve is monotonically non-decreasing (cumdist) and flat chord lies at y == y_max or y == y_min. |
| **VEC-FP-02: Sigmoidal IC50 Dose-Response Curve Fit Plateaus** | `pdf_vector_spectra (vector_flat_zero_noise_segment)` | 13 | PMC12463013 (13 alerts across p.3 Fig.1E-F, p.4 Fig.2, p.6 Fig.3C-D, p.9 Fig.5) | GraphPad Prism 4-parameter logistic (Hill/IC50) non-linear fitted curves have mathematically flat upper (100%) and lower (0%) asymptote tails exported as simplified straight chords. | Reject simplified straight chords occurring strictly at start_idx <= 2 or end_idx >= N-3 (curve endpoints) on smooth monotonic/sigmoidal curves. |
| **VEC-FP-03: Multi-Panel Single-Cell UMAP Threshold Sweep** | `pdf_vector_spectra (vector_scatter_point_cloud_overlap)` | 6 | PMC11926267 (6 alerts, p.12 Fig. 6b-f) | Panels b-f intentionally display the exact same single-cell UMAP embedding with varying GSH percentile cutoffs (5%, 15%, 25%, 35%, 50%), creating exact translation-shifted copies of cell coordinates across subplot columns/rows. | Cross-check nearby axis labels for 'UMAP'/'t-SNE'/'PCA' and skip cross-panel coordinate matches when identical embedding axes appear across >=3 sibling panels. |
| **VEC-FP-04: scATAC-seq Tn5 Motif Footprinting Sequence-Bias Periodicity** | `pdf_vector_spectra (vector_shared_noise_fingerprint)` | 4 | PMC12318100 (4 alerts, p.13 Fig. 9G: JunB, Fos, PU.1, MafK) | Genome-wide aggregated Tn5 transposase insertion profiles at 45d vs 47d share identical deterministic DNA sequence cleavage bias and 10.5 bp helical-turn periodicity across -200..+200 bp around the same genomic motifs (r=0.89-0.98) while showing true condition-specific amplitude differences. | Check whether two matched curves are overlaid in the exact same (x, y) axis box (IoU > 0.75) or have a sharp narrowband ~10 bp periodicity on ATAC footprint plots. |
| **VEC-FP-05: Patch-Clamp Pre-Pulse / Quiescent Resting-Potential Baseline** | `pdf_vector_spectra (vector_flat_zero_noise_segment)` | 3 | PMC11091113 (2 alerts, p.11 Fig. 7d -30 pA step); PMC6533056 (1 alert, p.7 Fig. 4D green EGIn trace) | Quiescent resting membrane potential baselines prior to or between current-injection pulses have minimal voltage fluctuation and are simplified to straight segments during vector PDF export. | Require flat segments embedded strictly INSIDE high-noise spectral interiors (not resting baselines at y_min/y_max) with high-frequency baseline noise present elsewhere. |
| **VEC-FP-06: Superimposed Electrophysiology Average + Grey Individual Sweeps** | `pdf_vector_spectra (vector_shared_noise_fingerprint)` | 2 | PMC6533056 (2 alerts: p.7 Fig. 4D green vs grey, p.11 Fig. 7C black vs grey) | Highlighted dark/colored average or representative trace plotted directly on top of light-grey (#cbcbcb) sweep layer at identical (x, y) coordinates (bbox IoU > 0.90) inside the exact same trace panel. | Exclude intra-panel superimposed pairs whose PDF (x, y) bounding-box IoU > 0.70 when one trace is light grey (#b0b0b0-#dcdcdc). |
| **VEC-FP-07: Working Model / Graphical Abstract Downscaled Thumbnail (Organic Positive Control!)** | `pdf_vector_spectra (vector_shared_noise_fingerprint)` | 2 | PMC12914037 (2 alerts: p.10 Fig. 7j -> p.14 Fig. 9 Working Model, r=0.9998-0.9999, scale=0.184x) | Authors legitimately reused downscaled (18.4% width) thumbnails of their own Fig. 7j Control & RERE-OE mEPSC traces inside the Fig. 9 Working Model schematic. Crucially proves v1.1 catches cross-page 5.4x scaled vector curve reuse with r=0.9999! | Flag cross-page schematic/working-model caption matches as 'INFO / Schematic Reuse' during automated triage rather than L1 misconduct. |
| **VEC-FP-08: Carotenoid PDA UV-Vis Vibronic Peak Curvature SG Ringing (Baseline Noise Uncorrelated!)** | `pdf_vector_spectra (vector_shared_noise_fingerprint)` | 1 | PMC13080032 (1 alert, p.5 Fig. 3C: substrate n5 vs acetylated product a5 PDA spectra) | Substrate phaneroxanthinol (n5) and product phaneroxanthin (a5) share an identical conjugated polyene chromophore; sharp 3-peak vibronic curvature (415/440/469 nm) leaked into the SG(11,3) residual (peak window r=0.90), whereas baseline regions outside the peaks have completely independent random noise (left baseline r=-0.025, right baseline r=-0.032)! | Require high residual correlation outside extreme |d2y/dx2| peak-curvature zones (or verify SG7 / second-difference baseline correlation > 0.75). |
| **VEC-FP-09: Other Benign Vector Geometry (FlowJo Tail, SPR Fitted Pre-Injection, Violin KDE, Rotated Axis Glyphs)** | `pdf_vector_spectra (flat segment x3, scatter x1)` | 4 | PMC13142975 (p.3 Fig. 1K FlowJo zero-count tail); PMC13503906 (p.7 Fig. 4d SPR 1:1 Langmuir fitted pre-injection baseline t<0); PMC12914037 (p.4 Fig. 2p Violin plot KDE outline); PMC12318100 (p.9 Fig. 5E/J rotated x-axis text glyphs 'NS/HDM') | FlowJo histograms naturally have y=0 empty tails; SPR theoretical fitted lines are identically 0 before injection (t<0); violin KDE outlines are smooth contours; rotated text characters rendered as vector paths produce identical sub-glyph clouds. | Filter curve endpoints at y==y_min, filter captions labeled 'Fitted lines', and exclude scatter markers overlapping PDF text/rotated tick-label bounding boxes. |
| **STAT-FP-01: Two-Way RM-ANOVA Omnibus F Paired with Timepoint-Specific Post-Hoc P-Values** | `expanded_statcheck` | 8 | PMC12847740 (8 alerts across p.5, p.7, p.8, p.10) | Authors wrote 'F1,18 = 1.999, P < 0.0001 for 1 h, P = 0.0004 for 2 h', omitting the omnibus group p-value and listing Bonferroni/Sidak post-hoc p-values for specific timepoints immediately after F. | When a matched P-value is immediately followed by 'for <time/group>' (e.g. 'for 1 h', 'at day 2'), treat it as a post-hoc p-value and do not pair it with the omnibus F-statistic. |
| **STAT-FP-02: Explicitly Stated One-Tailed F(1, df2) Tests** | `stat_forensics & expanded_statcheck` | 3 | PMC11542842 (3 alerts: p.6 F(1,176)=0.031 & 3.484; p.25 F(1,128)=2.281) | Text explicitly states '; one-tailed]' for directional decoding accuracy > chance tests; since F(1, df2) = t(df2)^2, p_one_tailed = 0.5 * p_two_tailed matches every reported p-value to 3 decimal places. | Compute one_tailed p = 0.5 * p_two_tailed for F-tests whenever df1 == 1 and check context for 'one-tailed'/'one-sided'. |
| **STAT-FP-03: Kolmogorov-Smirnov Z Statistic Misparsed as Normal z-Test** | `expanded_statcheck` | 1 | PMC11991698 (1 alert, p.9: two-sample Kolmogorov-Smirnov test, Z = 0.1, p = 0.8) | Kolmogorov-Smirnov test statistic Z follows the Kolmogorov distribution (not standard normal N(0,1)). | Reject z-test matches when 'Kolmogorov-Smirnov' or 'KS test' appears within +/-80 chars. |
| **STAT-FP-04: Minor '< 0.0001' Floor-Truncation Formatting Slip** | `expanded_statcheck` | 1 | PMC11845469 (1 alert, p.3: F1,14 = 40.08, p = 0.0001 vs exact 1.86e-5) | Dropped '<' sign when reporting GraphPad Prism's '< 0.0001' threshold; non-decision conservative typo with zero scientific impact. | Classify reported 'p = 0.0001' when 'p_exact < 0.0001' as low-priority formatting notice rather than substantive L2 inconsistency. |

![假阳性验证门禁典型案例展示](evidence_pngs/FP_GATE_Calibration_Showcase.png)

## 五、方法学发现与系统优化建议
1. **v1.1 矢量引擎实战精度**：在 100 篇未撤稿 OA PDF 上实现 **90% 论文零预警**、**0 超时**，且在 `PMC12914037` 中跨 4 页检出经 5.4 倍缩放的工作模型矢量微缩图复用（`r = 0.9999, N = 980`），充当天然灵敏度阳性对照；合入上述 9 条 FP 规则至 v1.2 后可将残余良性预警再降 >95%。
2. **生物医学 PDF 下标统计提取提升 4.2x 召回**：标准 `statcheck` 正则仅解析 56 条检验且漏掉全部 5 项 L1 显著性决策错误，下标扩展后跃升至 233 条检验；建议合入 `t_df` / `F_df1,df2`、`F(1, df2)` 单尾识别与 `for <time>` 事后检验防护规则。
3. **Source Data Excel 自动联动复算**：针对 *Nature Communications* 等公开 Source Data 的期刊，将 `statcheck` 预警自动联动 `MOESM*.xlsx` 复算，可一锤定音区分转录笔误（`PMC11926267`）与原始数据不显著却宣称显著（`PMC12003881` Fig. 1i & 2q）。