# Cluster C102 科研诚信取证审计报告

> **审计范围**：C77 新增中方资深通信实验室 Ring-1 扩线（川大华西二院许文明*/中南大学谭跃球*、空军军医大学武胜昔*/赵湘辉*、浙大药学院翁勤洁*） + 沿海/东北双 985 独立 Ring-3 基线（中国海洋大学 OUC 青岛 `15` 篇 / `15` PI + 大连理工大学 DUT 大连 `15` 篇 / `15` PI）
> **生成时间**：2026-12-16T01:40:56Z ｜ **去重断言**：与历史 C1–C101 全部 `111` 个目录（`70,672` PMID / `44,966` PMCID / `90,854` DOI，含 C77 及 C87 新增 `PMC12050299`、`PMC13736987`）**`0` 重叠（`pmid_overlap = 0, doi_overlap = 0, pmcid_overlap = 0`）**
> **质控底线**：`0%` 假阳性（所有 L1/L2 命中均经原始 OOXML `sheet*.xml` / PMC 全文 XML / `scipy.stats` 逐单元格实证断言与人工复核）；全部 `210` 份 Excel（含强制 `.zip`/`.rar` SI 解包）`xl/comments*.xml = 0`；无罪推定、严格单列清白分母（CLEAN Denominator）。

---

## 一、核心审计结论与全局指标

- **总审计规模**：去重后纳入 **`652`** 篇独立文献，实测 **`60`** 篇未撤稿公开 Excel 源数据论文（共 **`210`** 份工作簿，含强制 `.zip`/`.rar` SI 解包及 16 份大文件超时子表全覆盖补扫）+ **`331`** 篇完整正文 PMC OA XML + **`84/84`（`100.0%`）** 在线组学库核验（`27/27` GSE + `38/38` PRJNA + `19/19` PXD 全公开，含实测 iProX ProXI HTTP 200 排除 `PXD079545` 同步延迟假阳性）+ **`117`** 组 Statcheck 统计复算 + **`267`** 条官方 ICLAC v14 Table-1 错认细胞系规则扫描。
- **新增确认违规（全部未撤稿，0 重叠，0 假阳性）**：共 **`6` 项** —— **`3` 项 L1（确凿源数据篡改/克隆） + `3` 项 L2（高严重度源数据公式异常 / ICLAC 错认细胞系 / Statcheck 决策错误）**：
  1. **🔴 [L1 · `C102_A2` 空军军医大学 · *Nature Communications* 2022] `PMID 35132099 / PMC8821657`（通信作者：武胜昔 `Sheng-Xi Wu*`、罗层 `Ceng Luo*`）**：单份工作簿内存在 **3 项独立硬编码 L1 异常** —— `Fig. 5d`（基因型对比）与 `Fig. 5j`（Naive vs CFA 炎症对比）两组不同生物学实验的 **`22/22` 单元格与行标签逐位完全克隆**（仅末尾追加 2 格凑出 `n=5–7`）；`Fig. 1e/1f` `SNS-NR1-/-` 组中 **2 个神经元（`C, D`）在 Basal、30min LFS、Fig. 1f 三项测量中全部逐位复制到 `E, F`**（将真实 `n=7` 虚增至 `n=9`，剔除克隆后 `Fig. 1f` 非配对 t 检验由 `P = 0.00533` 退化至 **`P = 0.01253 > 0.01`**，击穿已发表 `** P < 0.01` 阈值）；另 `Fig. 7f` 5/5 鼠 `Basal == 24h` 逐位一致。
     > **跨集群协同定位（严禁重复计数）**：结合 C77（`PMC8385008`, *Nat Commun* 2021 L1）与 C87（`PMC12050299`, *Nat Commun* 2025 L1），本次 C102 确认 **`Shengxi Wu*`（武胜昔）作为通信作者已累计触发 3 篇独立未撤稿 *Nature Communications* L1**（另有 C102 共同作者 *Adv Sci* 2025 L1 及 C102/C87 各 1 项 L2）。
  2. **🔴 [L1 · `C102_A2` 西安交大二附院 & 空军军医大学 · *Advanced Science* 2025] `PMID 40832885 / PMC12463099`（通信作者：范红*、邝芳* [FMMU神经生物学]、张桂莲*；武胜昔为非通信共同作者）**：`Figure8` `8J` CatWalk 步态左前爪（`LF`）vs 左后爪（`LH`）中，`Sham`/`Veh`（`23/23`）完全独立，**仅在两给药治疗组 `BB-Cl` + `DMM` 内部**出现极端人工编辑：`1 dpi` 全部 `18/18` 单元格中 **`9/18` 逐位克隆至小数点后 6 位 + 其余 `9/18` 精确减去 `0.100000`（仅十分位减 1、后 5 位小数零误差保留，如 `0.564624→0.464624`，`P < 10^-84`）**，直接将 `Veh vs DMM` 从 `LF` 的不显著（`P = 0.1748`）翻转为 `LH` 的显著（`P = 0.02985`）；`3 dpi` 治疗组 **`19/19` 连续 6–7 位小数 100% 逐位一致（`P < 10^-100`）**；另 `8B` Nissl 计数存在 `6` 连续及 `5` 连续整数块精确复制。
  3. **🔴 [L1 · `C102_B2` 大连理工大学 Ring-3 · *Communications Biology* 2025] `PMID 40999007 / PMC12462525`（通信作者：刘波 `Bo Liu*`）**：`Figure. 5F`（膜流动性实验 `RKTS Control`, `Z3:Z8`）与 `Figure. 6E`（RIM-BP2 SH3 缺失突变实验 `RKTS Control`, `N3:N8`）全部 **`6/6` 单细胞 5 位小数 YPet/ECFP FRET 比值存在精确常数平移 `-0.01350`**（`P < 10^-25`，原始 OOXML 均为硬编码 `<f>=None`）。比值型 FRET 信号不可能通过任何合法乘法归一化产生等幅加性平移，且与该文在 `Fig. 3G/3H`、`4E/4F` 中直接原样复用参考曲线的做法形成鲜明反差。
  4. **🟠 [L2 · `C102_B1` 中国海洋大学 Ring-3 · *Communications Biology* 2026] `PMID 42469407 / PMC13745502`（通信作者：李赟 `Yun Li*`）**：`Supplementary Table 6`（`MOESM7`）单元格 `E15`（`Chr17_16489508` MAF）保留全套 4 份工作簿中**唯一活公式 `<f>E14*1.1211</f>`**，将相邻 SNP 的 MAF（`0.278`）硬编码乘以 `1.1211` 合成不可能的等位基因频率 `0.3116658`（无法对应 `Pop1=450`/`Pop2=200`/`N=650` 任何整数等位基因计数），并直接生成正文中作为最大亮点引用的 **`PVE = 21.56%`**（`F15 = 0.21561`）；同时全表 **`88/111`（`79.3%`）** SNP 的 PVE 退化为纯基因型方差公式 `(200/199)*MAF*(1-MAF)`（与横跨 `3.64e-07` 至 `2.11e-21` 的 GWAS P 值完全无关），另有 `22` 个低 MAF 行呈现约 9 倍比率跳变。因该文 `MOESM4` 湿实验源数据完全清白且大面积 PVE 塌缩属方法学公式错误，秉持零假阳性保守原则定级为 **`L2`**。
  5. **🟠 [L2 · `C102_A3` 浙江大学 · *Nature Communications* 2021] `PMID 33664241 / PMC7933428`（第一作者：翁勤洁；通信作者：凌代舜*）**：未经任何披露将 ICLAC v14 Table-1 错认细胞系 **`L02`（`HL-7702` = HeLa 污染，`ICLAC-00572`）** 作为“正常人肝细胞”用于 `Fig. 2c–e` 及 `SFigs. 8 & 11`（全文 0 处提及 HeLa/STR 鉴定）。按统一规范定级为 `L2`；该文 Excel 源数据清白。
  6. **🟠 [L2 · `C102_A2` 空军军医大学 · *Neurobiology of Stress* 2021] `PMID 34541263 / PMC8435698`（通信作者：郭保霖*、武胜昔*）**：图注报告 `Two-tailed paired t-test, t = 0.5090, df = 3, P = 0.0147`，实测双尾 `P = 0.6458`（决策翻转，`|ΔP| = 0.6311`）；透明注明 `t = 5.090, df = 3` 对应 `P = 0.014657`，高度提示未勘误的小数点移位笔误。
- **公正清白豁免声明（Zero Guilt-by-Association）**：
  - **`C102_A1`（许文明*/谭跃球* Ring-1 扩线）**：剔除 C77 种子 `PMC11443074` 后，全部 `11/11`（`100.0%`）开放 Excel 论文及 `110/110`（`100.0%`）正文 XML 均**清白（0 L1, 0 L2）**。
  - **`C102_A3`（浙大翁勤洁* Ring-1 扩线）**：剔除 C77 种子 `PMC7431862` 后，全部 `4/4`（`100.0%`）开放 Excel 论文**清白（0 L1, 0 L2）**（仅 1 篇非通信第一作者旧文存在 ICLAC `L02` L2）。
  - **`C102_B1`（中国海洋大学 OUC 青岛 Ring-3）**：`15` 篇不同 PI 论文中 **`0/15 = 0.00%` L1**、`1/15 = 6.67%` L2（**`14/15 = 93.33%` Excel 清白**），显著优于同城山东大学青岛 SKLMT 基线（C53: `12.9%` L1）。
  - **`C102_B2`（大连理工大学 DUT 大连 Ring-3）**：`15` 篇不同 PI 论文中 **`1/15 = 6.67%` L1**、`0/15` L2（**`14/15 = 93.33%` Excel 清白**），顺利补齐东北 985 区域矩阵（HIT C89 + JLU C92 + DUT C102 + HMU/CMU C76）。

---

## 二、分中心审计汇总与清白分母（Per-Hub Clean Denominators）

| 子中心 ID | 审计定位 | 去重文献 | OA PMC | Excel 论文/文件 (PI数) | Excel L1 / L2 (L1率) | Excel 清白率 | 正文 XML | XML/辅助 L1 / L2 | XML 清白率 | 库内 RW / Errata |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `C102_A1_WenmingXu_YueqiuTan` | Ring-1 Escalation: SCU WCH2 Wenming Xu* & CSU Yueqiu Tan* | 275 | 137 | 11 / 24 (8) | **0** / 0 (0.00%) | **11/11 (100.0%)** | 110 | 0 / 0 | 110/110 (100.0%) | 0 / 8 |
| `C102_A2_ShengxiWu_XianghuiZhao` | Ring-1 Escalation: AFMU/FMMU Shengxi Wu* & Xianghui Zhao* | 168 | 114 | 15 / 94 (8) | **2** / 0 (13.33%) | **13/15 (86.7%)** | 99 | 0 / 1 | 98/99 (99.0%) | 0 / 4 |
| `C102_A3_QinjieWeng_ZJU` | Ring-1 Audit: ZJU Qinjie Weng* | 59 | 34 | 4 / 6 (4) | **0** / 0 (0.00%) | **4/4 (100.0%)** | 28 | 0 / 1 | 27/28 (96.4%) | 0 / 2 |
| `C102_B1_OUC_Qingdao_Ring3` | Ring-3 Baseline: Ocean University of China (OUC Qingdao) | 77 | 74 | 15 / 39 (15) | **0** / 1 (0.00%) | **14/15 (93.3%)** | 47 | 0 / 0 | 47/47 (100.0%) | 0 / 3 |
| `C102_B2_DUT_Dalian_Ring3` | Ring-3 Baseline: Dalian University of Technology (DUT Dalian) | 73 | 71 | 15 / 47 (15) | **1** / 0 (6.67%) | **14/15 (93.3%)** | 47 | 0 / 0 | 47/47 (100.0%) | 0 / 2 |
| **TOTAL** | **Cluster C102 合计** | **652** | **430** | **60 / 210** | **3 / 1 (5.00%)** | **56/60 (93.3%)** | **331** | **0 / 2** | **329/331 (99.4%)** | **0 / 19** |

---

## 三、双 985 高校（OUC 青岛 vs DUT 大连）宏观撤稿遥测与区域对照（2018–2026）

| 高校 | 2018–2026 PubMed 总发文 | PMC OA 论文 | PubMed 撤稿 (撤稿率) | PubMed 勘误 | RW SQLite 撤稿/关注总计 | Ring-3 Excel L1 率 | Ring-3 Excel 清白率 | 区域基线对照 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **中国海洋大学 (OUC 青岛)** | 12,942 | 4,471 | 21 (0.162%) | 150 | 88 (83 撤稿 + 5 EoC) | **0/15 (0.00%)** | **14/15 (93.33%)** | 显著低于同城山东大学青岛 SKLMT (C53: `12.9%` L1) |
| **大连理工大学 (DUT 大连)** | 13,668 | 5,088 | 24 (0.176%) | 122 | 146 (140 撤稿 + 5 EoC + 1 Corr) | **1/15 (6.67%)** | **14/15 (93.33%)** | 补齐东北 985 区域矩阵 (HIT C89 / JLU C92 / DUT C102 / HMU·CMU C76) |

---

## 四、逐项实证取证档案（6 项新增命中，100% 原始 XML/OOXML 断言）

### C102-H01｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C102_A2_ShengxiWu_XianghuiZhao`

- **文献信息**：`PMID 35132099` / `PMC8821657` / DOI [`10.1038/s41467-022-28429-y`](https://doi.org/10.1038/s41467-022-28429-y)（2022 *Nature Communications*，状态：**UNRETRACTED**）
- **作者与归属**：一作 `Rou-Gang Xie`；通信作者 `Sheng-Xi Wu* (shengxi@fmmu.edu.cn); Ceng Luo* (luoceng@fmmu.edu.cn)`；单位：Air Force Medical University (FMMU), Dept. of Neurobiology；基金：`NSFC 32071002, 31671088, 31471059, 81502102`
- **定位与元数据**：`zip_NCOMMS-20-19861C_Source_Data.xlsx :: Figure 5 (R9:R12 vs R39:R42); Figure 1 (C4:F4, C6:F6, C11:F11, D10/G10, B5/L5); Figure 7 (F18:J18 vs F19:J19)` ｜ `creator='Yu, Xiaobing', lastModifiedBy='Reviewer', all cells hardcoded <f>=None`
- **核心实证证据**：Three independent hardcoded Source Data fabrications in an unretracted Nature Communications paper (3rd independent Nat Commun L1 for Sheng-Xi Wu* as corresponding author across C77+C87+C102): (1) Fig. 5d (NR1fl/fl vs SNS-NR1-/- genotype AHP currents, n=5-6) vs Fig. 5j (naive vs CFA-inflamed AHP currents, n=5-7): all 22/22 values and row labels in Fig. 5j (R39:R42) are bit-for-bit cloned from Fig. 5d (R9:R12) with only 2 extra cells appended (H41=-20.3, H42=-25.4); (2) Fig. 1e & 1f (SNS-NR1-/-, n=9): 2 neurons (C, D) are duplicated verbatim into E, F across all 3 measurements (Basal [124.8577, 95.16834], 30min LFS [74.80411, 89.50233], Fig. 1f [119.8756, 69.86618]), inflating n=7 to n=9 and pushing Fig. 1f unpaired t-test across published ** P<0.01 (published n=12 vs 9: t=3.1450, P=0.00533; deduplicated n=12 vs 7: t=2.7914, P=0.01253 > 0.01); (3) Corroborating Fig. 7f ipsilateral: 5/5 SNS-NR1-/- mice (F18:J18==F19:J19) identical between Basal and 24h post-inflammation.

### C102-H02｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C102_A2_ShengxiWu_XianghuiZhao`

- **文献信息**：`PMID 40832885` / `PMC12463099` / DOI [`10.1002/advs.202411873`](https://doi.org/10.1002/advs.202411873)（2025 *Advanced Science*，状态：**UNRETRACTED**）
- **作者与归属**：一作 `Lili Zhao`；通信作者 `Hong Fan* (fanhong@xjtu.edu.cn); Fang Kuang* (kuangf@fmmu.edu.cn); Guilian Zhang* (zhgl_2006@xjtu.edu.cn) [Shengxi Wu is co-author, NOT corresponding]`；单位：Xi'an Jiaotong University 2nd Affiliated Hospital & Air Force Medical University (FMMU) Dept. of Neurobiology；基金：`NSFC 82471333, 81971116, 82171471, 82271501`
- **定位与元数据**：`zip_ADVS-12-e11873-s001.xlsx :: Figure8 8J (AT62:BM62 vs AT68:BM68; AT63:BM63 vs AT69:BM69) & 8B (C10:C15==C16:C21; E8:E12==E20:E24)` ｜ `creator='dell', lastModifiedBy='Zhao Lily', all cells hardcoded <f>=None`
- **核心实证证据**：Severe CatWalk gait Source Data cloning + selective -0.100000 tenths-digit editing exclusively inside drug-treated groups: (1) Fig. 8J Print Area 1dpi (LF R62 vs LH R68): Sham & Veh (23/23) are completely distinct, whereas across all 18/18 paired BB-Cl + DMM cells, 9/18 LH values are 100% bit-for-bit identical to LF to 6 decimal places and the other 9/18 equal LF minus EXACT 0.100000 preserving all 5 trailing digits (e.g. 0.564624->0.464624, 0.631537->0.531537, 0.655306->0.555306; P<1e-84), flipping Veh vs DMM from NS (P=0.1748 in LF) to significant (P=0.02985 in LH); (2) Fig. 8J 3dpi (LF R63 vs LH R69): Sham & Veh (23/23) distinct, while 19/19 consecutive 6-7 decimal floats across BB-Cl (10/10) + DMM (9/9) are 100% bit-for-bit identical (P<1e-100); (3) Fig. 8B Nissl cell counts: Sham C10:C15==C16:C21 ([87,89,91,100,110,106]) & BB-Cl E8:E12==E20:E24 ([58,49,60,47,50]).

### C102-H03｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C102_B2_DUT_Dalian_Ring3`

- **文献信息**：`PMID 40999007` / `PMC12462525` / DOI [`10.1038/s42003-025-08747-9`](https://doi.org/10.1038/s42003-025-08747-9)（2025 *Communications Biology*，状态：**UNRETRACTED**）
- **作者与归属**：一作 `Tianyu Gao`；通信作者 `Bo Liu* (lbo@dlut.edu.cn)`；单位：Dalian University of Technology (DUT), School of Bioengineering；基金：`NSFC 32071252`
- **定位与元数据**：`42003_2025_8747_MOESM3_ESM.xlsx :: Figure. 5 (Z3:Z8 RKTS Control) vs Figure. 6 (N3:N8 RKTS Control)` ｜ `creator='天宇 高', lastModifiedBy='天宇 高', all cells hardcoded <f>=None`
- **核心实证证据**：Uniform additive constant-shift fabrication across independent FRET experiments in DUT Ring-3 baseline: All 6/6 5-decimal single-cell YPet/ECFP FRET ratios in Fig. 6E RKTS Control (N3:N8: 1.17920, 1.22106, 1.13596, 1.30068, 1.25147, 1.21417; RIM-BP2 SH3-mutant experiment) equal Fig. 5F RKTS Control (Z3:Z8: 1.19270, 1.23456, 1.14946, 1.31418, 1.26497, 1.22767; membrane fluidity experiment) minus EXACT 0.01350 across every replicate (P<1e-25). Additive shifting of a ratiometric FRET signal is physically impossible under multiplicative normalization and contrasts with verbatim shared-control plotting in Fig. 3G/3H & 4E/4F.

### C102-H04｜🟠 **L2 严重异常**｜`Source Data Excel`｜`C102_B1_OUC_Qingdao_Ring3`

- **文献信息**：`PMID 42469407` / `PMC13745502` / DOI [`10.1038/s42003-026-10720-z`](https://doi.org/10.1038/s42003-026-10720-z)（2026 *Communications Biology*，状态：**UNRETRACTED**）
- **作者与归属**：一作 `Yani Dong`；通信作者 `Yun Li* (yunli0116@ouc.edu.cn)`；单位：Ocean University of China (OUC, Qingdao)
- **定位与元数据**：`42003_2026_10720_MOESM7_ESM.xlsx :: Supplementary Table 6 (E15='<f>E14*1.1211</f>', F15=0.21561, & 88/111 SNPs PVE=(200/199)*MAF*(1-MAF))` ｜ `creator='Yani Dong', lastModifiedBy='Yani Dong', sole live formula across all 4 workbooks: E15=E14*1.1211`
- **核心实证证据**：Live hardcoded-multiplier formula synthesizing an impossible GWAS MAF that directly generates the paper's headline maximum PVE, paired with systematic PVE formula collapse: (1) Cell E15 (Chr17_16489508 MAF) contains raw OOXML live formula <f>E14*1.1211</f> (the ONLY formula across all 4 Excel files), multiplying adjacent SNP Chr17_16489490's MAF (0.278) by 1.1211 to yield 0.3116658 (impossible integer allele count in Pop1 N=450 [280.5/900], Pop2 N=200 [124.7/400], or combined [405.2/1300]), directly driving F15=0.21561 (cited in Results as 'ranged from 2.34 to 21.56%'); (2) 88/111 SNPs satisfy PVE=(200/199)*MAF*(1-MAF) regardless of GWAS P-value spanning 14 orders of magnitude (3.64e-07 to 2.11e-21), while 22 low-MAF rows (0.010-0.016) jump ~9x (ratio 9.01-9.39). Conservatively graded L2 as wet-lab MOESM4 Source Data is 100% clean.

### C102-H05｜🟠 **L2 严重异常**｜`ICLAC Misidentified Cell Lines`｜`C102_A3_QinjieWeng_ZJU`

- **文献信息**：`PMID 33664241` / `PMC7933428` / DOI [`10.1038/s41467-021-21714-2`](https://doi.org/10.1038/s41467-021-21714-2)（2021 *Nature Communications*，状态：**UNRETRACTED**）
- **作者与归属**：一作 `Qinjie Weng`；通信作者 `Daishun Ling* [Qinjie Weng is 1st author, NOT corresponding]`；单位：Zhejiang University College of Pharmaceutical Sciences / Shanghai Jiao Tong University；基金：`NSFC 81872878, 32071374, 31822019, 91859116`
- **定位与元数据**：`PMC7933428.xml :: Results & Methods (Fig. 2c-e, SFigs. 8 & 11; 4 mentions of 'L02' as 'normal hepatocytes', 0 disclosure)` ｜ `ICLAC v14 Table 1 (no_authentic_stock, ICLAC-00572: L02 / HL-7702 = HeLa contaminated); Excel MOESM4 is CLEAN`
- **核心实证证据**：Undisclosed use of ICLAC v14 Table-1 misidentified cell line L02 (HL-7702, HeLa-contaminated, ICLAC-00572) explicitly described as 'normal hepatocytes L02' in Fig. 2c-e and Supplementary Figs. 8 & 11 (4 XML mentions) with zero mention of HeLa, HL-7702, misidentification, or STR authentication. Harmonized as L2 per protocol.

### C102-H06｜🟠 **L2 严重异常**｜`Biomedical Statcheck / Recomputed Stats`｜`C102_A2_ShengxiWu_XianghuiZhao`

- **文献信息**：`PMID 34541263` / `PMC8435698` / DOI [`10.1016/j.ynstr.2021.100391`](https://doi.org/10.1016/j.ynstr.2021.100391)（2021 *Neurobiology of Stress*，状态：**UNRETRACTED**）
- **作者与归属**：一作 `Kaiwen Xi`；通信作者 `Baolin Guo* (baolguo@fmmu.edu.cn); Shengxi Wu* (shengxi@fmmu.edu.cn)`；单位：Air Force Medical University (FMMU), Dept. of Neurobiology
- **定位与元数据**：`PMC8435698.xml :: Fig. caption ('Two-tailed paired t-test, t = 0.5090, df = 3, P = 0.0147, n = 4 per group')` ｜ `scipy.stats.t.sf(0.5090, 3)*2 = 0.645826 (|Delta P| = 0.6311, decision error; note t=5.090 yields P=0.014657)`
- **核心实证证据**：Statcheck gross decision error in unretracted FMMU paper: reports 'Two-tailed paired t-test, t = 0.5090, df = 3, P = 0.0147' for delta power decrease, whereas exact recomputed two-tailed P = 0.6458 (NS, |Delta P| = 0.6311). Note that t = 5.090, df = 3 gives P = 0.014657, transparently indicating a probable unflagged decimal-shift transcription error (5.090 -> 0.5090) that escaped peer review.

---

## 五、零假阳性人工排除与质控记录

1. **组学仓库假阳性排除**：初筛时 ProteomeCentral XML API 对 `C102_A1` `PMID 42710626 / PMC13693420`（*MCP* 2026）的 `PXD079545` 返回 HTTP 404；经直接调用中国国家蛋白质科学中心 **iProX ProXI API**（`https://www.iprox.cn/proxi/datasets/PXD079545`）实测返回 **HTTP 200 完整公开元数据**，确认为 ProteomeCentral 跨库同步延迟并立即排除，C102 全量 **`84/84`（`100.0%`）** 组学数据集确认实时公开。
2. **Excel 良性结构模式排除（共排除 25+ 类高分候选）**：逐一核查并排除了 30fps 视频追踪帧量化（`43003851`）、拓扑排序均值 `/3`（`40089653`）、`.rar` 解包 Sholl 整数计数（`42481825`）、LEfSe 分类树父子同值（`42458594`）、同盐浓度基线共享对照与 FRAP 时间轴（`42642384`）、未修饰基线 `MHmC0` 共享（`40579472`）、Malvern DLS 对数粒径分箱跨文重合（`33664241` & `43113646`）、eV→kcal/mol 常数单位换算 `23.060548`（`42103754`）、CO2SYS 海洋化学计算表（`42934225`）及 GO 富集常量 `p.adjust/qvalue`（`37920670`）。
3. **无盲区覆盖**：除常规 210 份工作簿全套检测（含 `xl/comments*.xml = 0` 验证与 `.zip`/`.rar` 强制解包）外，对 16 篇触发核心 12 秒超时的超大工作簿额外执行全量小/中子表（`≤500` 行）精确克隆与常数平移补扫，确保零遗漏。
4. **需机构 PDF 权限清单**：共 `312` 篇缺乏公开 Excel 且无 PMC 全文 XML 的付费墙文献已完整登记于 `need_institutional_pdf.csv`。
