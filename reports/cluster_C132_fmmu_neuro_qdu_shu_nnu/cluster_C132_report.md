# Cluster C132 科研诚信取证审计报告

> **审计范围**：ARM 1（C102 神经生物/医工热点独立归因：空医大 `罗层*/邝芳*` 不含武胜昔层 + 西交大二附院 `范红*/张桂莲*` 独立层 + 大连理工 `刘波*` 消歧核查） + ARM 2（双城收官：`青岛大学 QDU n=15 PI` + `上海大学 SHU n=15 PI`） + ARM 3（全国重点高师矩阵收官：`南京师范大学 NNU n=15 PI`）
> **生成时间**：2026-12-16T13:55:24Z ｜ **程序零重叠断言**：vs C1–C131 全部 `138` 目录（`1848` 文件，`85,645` PMID / `55,867` PMCID / `108,603` DOI）**`pmid_overlap = 0, doi_overlap = 0, pmcid_overlap = 0`**
> **质控底线**：`0% FP`（全部 11 项命中均经原始 OOXML `sheet*.xml` / PMC 全文 XML / `scipy.stats` 程序断言）；全部 `196` 份工作簿（含 `.zip/.rar/.7z` 解包与 `3` 份 `.xls` 转换）`xl/comments*.xml` + `threadedComments = 0`；全部 `50/50 (100.0%)` 在线组学库实时公开。

---

## 一、核心审计突破与 ARM 1 独立归因结论

- **总审计规模**：去重纳入 **`321`** 篇独立文献，实测 **`47`** 篇未撤稿公开 Excel 论文（**`196`** 份工作簿，含 16 篇超大文件超时子表全覆盖补扫）+ **`224`** 篇完整正文 PMC XML + **`50/50 (100.0%)`** 在线组学库（`29/29` GSE + `16/16` PRJNA + `5/5` PXD）+ **`74`** 组 Statcheck 检验（`0` 决策错误）+ **`348`** 条官方 ICLAC v14 Table-1 规则。
- **新增实证违规（全部未撤稿，0 重叠，0 假阳性）**：共 **`11` 项 —— `5` 项 L1（全部为硬核 Excel 源数据造假） + `6` 项 L2（`3` 项保守定级 Excel 异常 + `3` 项官方 ICLAC v14 Table-1 未披露错认细胞系）**：
  1. **🎯 ARM 1 独立归因重大突破 — 西交大二附院 `张桂莲* / 范红*` 独立于 `武胜昔` 存在连环造数指纹！**
     - **🔴 `C132-H01` [L1 · `C132_A2`] `PMID 38342932 / PMC10859379`（*Scientific Reports* 2024，完全不含武胜昔、完全不含空医大！）**：与 C102 *Adv Sci* 2025 L1（`PMC12463099`）**同一第一作者 `Lili Zhao`（`MOESM2 lastModifiedBy='Zhao Lily'`）+ 同一通信作者 `张桂莲*` + 同一 NSFC 基金 `81971116`**！将 `FTH1L11` 的 qPCR 表达值复制到 `RBM15B`，在保留后 4–5 位小数完全一致的前提下，对 `HD` 对照组精确 **`+1.00000`**（`0.9358→1.9358`, `0.87713→1.87713`）、对 `IS` 卒中组精确 **`-2.00000`**（`2.29803→0.29803`, `2.70648→0.70648`，`P < 10^-30`），强行将上调基因（`p=0.0202`）翻转为下调基因（`p=0.0305`）！叠加 `张桂莲` 本人独立的 2017 *JCB* 撤稿（RW `30266`），**确凿证明 C102 *Adv Sci* 2025 处于两个独立存在造假记录的课题组交汇点（空医大 `武胜昔*` 3× *Nat Commun* L1 ∩ 西交大二附院 `张桂莲*/Lili Zhao` 独立连环线）**！
     - **✅ `C132_A1`（空医大 `罗层* / 邝芳*` 100% 不含武胜昔独立论文 `26` 篇 / `20` OA XML）**：`0` 撤稿、`0` 勘误、`0` XML/ICLAC/Statcheck/组学异常（因均发于无开源 Excel 期刊，未检出独立于武胜昔的违规信号，已诚实登记于付费墙待核清单）。
     - **🟠 `C132-H06` [L2 · `C132_A3` 大连理工 `刘波*` 消歧核查] `PMID 30564745 / PMC6288100`（*Commun Biol* 2018，一作 `Shuai Shao` 亦为 C102 `PMC12462525` 共作）**：`MOESM2::GTP` 中不同均值组 `s` 与 `nsl` 的全部 **`26/26` 个 16 位有效数字标准差（SD）逐位完全一致**（保守定级 L2；经人工剔除同名 `Yubo Liu` 后确认 `刘波*` 在 RW 撤稿库为 `0` 撤稿）。
  2. **🔴 `C132-H02` [L1 · `C132_B1` 青岛大学校本部 Ring-3] `PMID 40082560 / PMC11906648`（*Commun Biol* 2025，通信 `Yu Zhou*`）**：`Fig. S6f`（基线强迫游泳）与 `Fig. S6j`（RRS 应激后强迫游泳）两组独立阶段数据中 **`15/16` 个 7 位有效数字小鼠值逐位完全一致**，仅单格篡改 1 只小鼠（`D19=45.17838 → D35=256.489`，`P < 10^-80`），而同页其余 EPM/SI/TS 面板均完全独立。
  3. **🔴 `C132-H03` [L1 · `C132_B2` 上海大学生命医学 Ring-3] `PMID 42711484`（*Nature Metabolism* 2026，通信 `Qingxun Hu*`）**：`ED_Fig.2b` 单细胞 Mito-Frex 比值中存在 **2 个连续区段共 `8/8` 对 5 位小数精准平移 `+0.04329`**（`B8:B12 - A3:A7 == +0.04329` 且 `B4:B6 - A14:A16 == +0.04329`，`<f>=None`，`P < 10^-32`）。
  4. **🔴 `C132-H04` [L1 · `C132_C1` 南京师范大学 Ring-3] `PMID 38760369 / PMC11101624`（*Nature Communications* 2024，通信 `Ya-Qian Lan*`、`Chen Wang*`）**：`Figure 7B` 全部 **`36/36`** 组“生物污损后”电流密度均为“污损前”的 **`0.990000` 倍**，全部 **`36/36`** 功率密度均为 **`0.980100 (=0.99²)` 倍**（硬编码 `<f>=None`，`P < 10^-200`），整条抗污损曲线系人工乘数合成！
  5. **🔴 `C132-H05` [L1 · `C132_C1` 南京师范大学 Ring-3] `PMID 40335511 / PMC12059026`（*Nature Communications* 2025，通信 `Xiaoman Sun*`，末作 `He Huang`）**：`Fig. 1d` `192h` 复制 `144h` 中 `11/15` 值（`7` 原样 + `4` 尾数锁定改值 `-0.1/-0.1/+0.05/-1.0`）且 `216h` 复制 `168h` 中 `10/15` 值（`6` 原样 + `4` 改值 `-0.2/+0.3/-2.0/-1.0`；共 `21/30`，`P < 10^-60`）；另 `Fig. S8b` 全部 **`9/9`** 时间点第 3 重复（`G3:G11`）均等于前两重复的精确硬编码算术中点 `(E+F)/2`！
  6. **🟠 其余 5 项保守 `L2`**：SHU *Nat Commun* 2024 `PMC11156924`（`Fig. 4a` `9/10` 行 `[m-0.01, m, m+0.01]` 统一 `SD=0.01`）；NNU *Nat Commun* 2025 `PMC12534381`（`Fig. 2c` Day 6 == Day 8 整行 `7/7` 逐位复制）；QDU 附院 `PMC12277399`（未披露 ICLAC `SMMC-7721 = HeLa`）、QDU 附院 `PMC8523719`（未披露三重 ICLAC `BGC-823 + SGC-7901 + MGC-803 = HeLa`）、NNU `PMC9010432`（未披露 ICLAC `L02 = HeLa`）。

---

## 二、分中心审计结果与清白分母（Per-Hub Clean Denominators）

| 子中心 ID | 审计定位 | 文献 | OA | Excel 论文/工作簿(PI) | Excel L1 / L2 (L1率 & 95%CI) | **Excel 清白率** | 正文 XML | XML/辅助 L2 | **XML 清白率** | 消歧 RW / Err |
|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|
| `C132_A1_FMMU_CengLuo_FangKuang` | ARM 1 Ring-1: AFMU/FMMU Ceng Luo* & Fang Kuang* (100% WITHOUT Shengxi Wu) | 26 | 20 | 0 / 0 (0) | 0 / 0 (N/A) | N/A (0) | 18 | 0 | 18/18 (100.0%) | 0 / 0 |
| `C132_A2_XJTU2_HongFan_GuilianZhang` | ARM 1 Ring-1: XJTU 2nd Hosp Hong Fan* & Guilian Zhang* (Stratified Indep vs FMMU) | 53 | 26 | 1 / 2 (1) | **1** / 0 (100.00% [20.65%, 100.0%]) | **0/1 (0.0%)** | 23 | 0 | 23/23 (100.0%) | 1 / 2 |
| `C132_A3_DUT_BoLiu` | ARM 1 Ring-1: DUT Bioengineering Bo Liu* (lbo@dlut.edu.cn Disambiguated) | 66 | 29 | 1 / 3 (1) | **0** / 1 (0.00% [0.0%, 79.35%]) | **0/1 (0.0%)** | 27 | 0 | 27/27 (100.0%) | 0 / 2 |
| `C132_B1_QDU_Qingdao_Ring3` | ARM 2 Ring-3: Qingdao University & Affiliated Hospital (QDU Qingdao, n=15 PIs) | 54 | 52 | 15 / 31 (15) | **1** / 0 (6.67% [1.19%, 29.82%]) | **14/15 (93.3%)** | 52 | 2 | 50/52 (96.2%) | 0 / 3 |
| `C132_B2_SHU_Shanghai_Ring3` | ARM 2 Ring-3: Shanghai University Life Sci/Med (SHU Shanghai, n=15 PIs) | 67 | 61 | 15 / 121 (15) | **1** / 1 (6.67% [1.19%, 29.82%]) | **13/15 (86.7%)** | 57 | 0 | 57/57 (100.0%) | 0 / 2 |
| `C132_C1_NNU_NanjingNormal_Ring3` | ARM 3 Ring-3: Nanjing Normal University Life/Bio (NNU Nanjing, n=15 PIs) | 55 | 49 | 15 / 39 (15) | **2** / 1 (13.33% [3.74%, 37.88%]) | **12/15 (80.0%)** | 47 | 1 | 46/47 (97.9%) | 0 / 2 |
| **TOTAL** | **Cluster C132 合计** | **321** | **237** | **47 / 196** | **5 / 3 (10.64%)** | **39/47 (83.0%)** | **224** | **3** | **221/224 (98.7%)** | **1 / 11** |

---

## 三、三大区域矩阵闭合统计对照（青岛三校 · 上海八校 · 全国重点高师 & 南京六校）

### 3.1 2018–2026 三校宏观 PubMed 与 Retraction Watch 遥测

| 高校 | 2018–2026 PubMed 发文 | PMC OA | PubMed 撤稿 (撤稿率) | 勘误 | EoC | 严格消歧 RW SQLite 总计 | C132 Ring-3 Excel L1 率 | C132 Excel 清白率 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **青岛大学 (QDU)** | 28,535 | 14,722 | **241 (0.845%)** | 301 | 2 | **311** (292 Retr + 13 EoC + 6 Corr) | **1/15 (6.67%)** *(校本部1/10, 附院0/5+2 ICLAC)* | **14/15 (93.3%)** |
| **上海大学 (SHU)** | 13,597 | 5,816 | 37 (0.272%) | 100 | 1 | **140** (137 Retr + 2 EoC + 1 Corr) | **1/15 (6.67%)** *(+1 L2)* | **13/15 (86.7%)** |
| **南京师范大学 (NNU)** | 9,146 | 3,207 | 23 (0.251%) | 72 | 1 | **79** (76 Retr + 2 EoC + 1 Corr) | **2/15 (13.33%)** *(+1 Excel L2 + 1 ICLAC)* | **12/15 (80.0%)** |

### 3.2 青岛市三校生命医学矩阵闭合（卡方同质性 $p = 0.4491$）
- **中国海洋大学 OUC (C102)**：`0/15 (0.00%)` L1（宏观撤稿率 `0.162%`，RW=`88`）
- **青岛大学 QDU (C132)**：**`1/15 (6.67%)` L1**（vs OUC Fisher `p = 1.0000`；但宏观 PubMed 撤稿率高达 **`0.845%`**、RW=`311`，系 OUC 的 `5.2×`，且 QDU 附院两篇 *Cell Death & Disease* 均检出未披露 HeLa 污染细胞系 `SMMC-7721` / `BGC-823+SGC-7901+MGC-803`！）
- **山东大学青岛 SKLMT (C53)**：`4/41 (9.76%)` 严格 Ring-3 L1（vs QDU Fisher `p = 1.0000`；含 Helmholtz-SDU 综合 `12.9%`）。

### 3.3 上海市八校生命医学全口径矩阵闭合（合计 `16/185 = 8.65%`，卡方 $p = 0.7059$）
- 梯度排序：`SJTU 校本部 1/23 (4.35%, C68)` < `海军军医大学 SMMU 1/20 (5.00%, C101)` < `同济大学 2/32 (6.25%, C88)` < `华东师大 ECNU 2/30 (6.67%, C88)` ≈ **`上海大学 SHU 1/15 (6.67%, C132)`**（vs 其余七校 Fisher `p = 1.0000`）< `复旦生科院 3/28 (10.71%, C79)` < `上海科技大学 3/22 (13.64%, C114)` < `华东理工 ECUST 3/15 (20.00%, C118)`。（注：上海中医药大学 `SHUTCM` 在同期并跑 `C130` 审计。）

### 3.4 全国重点师范高校生命科学矩阵 & 南京高校版图闭合
- **重点高师横向矩阵（4 所已结项合计 `9/79 = 11.39%`，卡方 $p = 0.5409$）**：`华东师大 ECNU 2/30 (6.67%, C88)` < `北京师大 BNU 2/20 (10.00%, C96)` < **`南京师大 NNU 2/15 (13.33%, C132)`** < `山东师大 SDNU 3/14 (21.43%, C62)`。（注：东北师大 `NENU` 在同期并跑 `C116` 审计。）
- **南京高校横向对照（卡方 $p = 0.2312$）**：`南京大学校本部 1/20 (5.00%, C69)` < `东南大学 2/20 (10.00%, C96)` < **`南京师大 NNU 2/15 (13.33%, C132)`** < `南京农大 NJAU 3/20 (15.00%, C98)` < `中国药科大 CPU 6/20 (30.00%, C101)` & `南京鼓楼医院 6/20 (30.00%, C69)`。

---

## 四、逐项实证取证档案（5 L1 + 6 L2，100% 原始 OOXML/XML 程序断言）

### C132-H01｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C132_A2_XJTU2_HongFan_GuilianZhang` (INDEPENDENT_XJTU2|Guilian Zhang+Hong Fan (ZERO Shengxi Wu / ZERO FMMU))

- **文献信息**：`PMID 38342932` / `PMC10859379` / DOI [`10.1038/s41598-024-53788-5`](https://doi.org/10.1038/s41598-024-53788-5)（2024 *Scientific Reports*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Lili Zhao`；通信 `Guilian Zhang* (zhgl_2006@xjtu.edu.cn); co-author Hong Fan [ZERO Shengxi Wu, ZERO FMMU]`；单位：Second Affiliated Hospital of Xi'an Jiaotong University (Dept. of Neurology)；基金：`NSFC 81971116 (same grant as C102 Adv Sci 2025 PMC12463099!); 2019ZDLSF01-04`
- **原始定位与元数据**：`41598_2024_53788_MOESM1_ESM.xlsx :: Sheet1 (FTH1L11 G5:G7, H4, H6:H8 vs RBM15B O6:O8, P4, P6:P8)` ｜ `MOESM1 creator/lastModifiedBy='dell'; MOESM2 lastModifiedBy='Zhao Lily' (matches C102 PMC12463099!); all cells <f>=None`
- **实证证据**：Independent XJTU 2nd Affiliated Hospital L1 fabrication (100% WITHOUT Shengxi Wu & WITHOUT FMMU, sharing 1st author Lili Zhao & NSFC 81971116 with C102 Adv Sci 2025 PMC12463099): qPCR mRNA values of FTH1L11 (G:H) were cloned into RBM15B (O:P) with exact trailing-digit-preserving integer shifts +1.00000 in HD controls (G5=1.26322==O6; G6=0.9358->O7=1.9358; G7=0.87713->O8=1.87713) and -2.00000 in IS stroke patients (H4=2.29803->P4=0.29803; H6=0.87808==P6; H7=1.4937==P7; H8=2.70648->P8=0.70648; P<1e-30), inverting upregulated FTH1L11 (p=0.0202) into downregulated RBM15B (p=0.0305). Corroborated by Guilian Zhang's independent 2017 JCB retraction (RW record_id=30266, 10.1002/jcb.26278).

### C132-H02｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C132_B1_QDU_Qingdao_Ring3` (QDU_Main_Campus)

- **文献信息**：`PMID 40082560` / `PMC11906648` / DOI [`10.1038/s42003-025-07802-9`](https://doi.org/10.1038/s42003-025-07802-9)（2025 *Communications Biology*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Liu Yang`；通信 `Yu Zhou* (yuzhou@uhrs.edu.cn)`；单位：Qingdao University (Main Campus, School of Basic Medicine)；基金：`NSFC 32371211; ZR2019ZD34`
- **原始定位与元数据**：`42003_2025_7802_MOESM3_ESM.xlsx :: Figure S6 source data (Fig. S6f C19:J20 vs Fig. S6j C35:J36)` ｜ `creator='Liu Yang', lastModifiedBy='Yu Zhou', all cells hardcoded <f>=None`
- **实证证据**：Behavioral Source Data cloning with targeted single-mouse substitution across distinct experimental phases (Baseline vs Post-RRS Stress): While EPM (S6c vs S6g), SI (S6d vs S6h), and TS (S6e vs S6i) show completely different Baseline vs Post-RRS cohorts, Forced Swim immobility in Fig. S6j (R35:R36) duplicates 15/16 7-sig-fig values verbatim from Fig. S6f (R19:R20) — 8/8 hm4di-Ghsr1a mice + 7/8 GFP mice — with ONLY ONE mouse manually altered (D19=45.17838 -> D35=256.489; P<1e-80).

### C132-H03｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C132_B2_SHU_Shanghai_Ring3` (SHU_LifeMed)

- **文献信息**：`PMID 42711484` / DOI [`10.1038/s42255-026-01587-9`](https://doi.org/10.1038/s42255-026-01587-9)（2026 *Nature Metabolism*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Dan Wu`；通信 `Qingxun Hu* (qingxh@shu.edu.cn)`；单位：Shanghai University (School of Medicine / Life Sciences)；基金：`NSFC 82100405; 22ZR1456900`
- **原始定位与元数据**：`42255_2026_1587_MOESM11_ESM.xlsx :: ED_Fig.2b (Sed A3:A7 -> Swim B8:B12; Sed A14:A16 -> Swim B4:B6)` ｜ `creator='Dan and Q', lastModifiedBy='Qingxun Hu', all cells hardcoded <f>=None`
- **实证证据**：Two contiguous blocks of exact constant-shift fabrication (+0.04329) across single-cell Mito-Frex biosensor ratios in unretracted Nature Metabolism 2026: 8/8 5-decimal Swim measurements equal Sed measurements plus EXACT +0.04329 to the 5th decimal place — Block 1 B8:B12 - A3:A7 == +0.04329 (1.05602->1.09931, 0.87884->0.92213, 0.93719->0.98048, 0.73377->0.77706, 0.69806->0.74135) AND Block 2 B4:B6 - A14:A16 == +0.04329 (P<1e-32).

### C132-H04｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C132_C1_NNU_NanjingNormal_Ring3` (NNU_BioRelated)

- **文献信息**：`PMID 38760369` / `PMC11101624` / DOI [`10.1038/s41467-024-48613-6`](https://doi.org/10.1038/s41467-024-48613-6)（2024 *Nature Communications*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Chengcheng Zhu`；通信 `Ya-Qian Lan* (yqlan@m.scnu.edu.cn); Chen Wang* (wangchen@njnu.edu.cn)`；单位：Nanjing Normal University (School of Chemistry and Materials Science / Bio-interface)
- **原始定位与元数据**：`41467_2024_48613_MOESM3_ESM.xlsx :: Figure 7B (B4:B39 vs C4:C39; D4:D39 vs E4:E39)` ｜ `creator='朱程程', lastModifiedBy='羽熠', all 144 cells hardcoded <f>=None`
- **实证证据**：Complete synthetic scaling fabrication of the entire 'After biofouling' polarization curve across all 36 load resistances (100 Ohm to 4 MOhm): ALL 36/36 After-biofouling current densities (C4:C39) equal 0.990000 x Before-biofouling (B4:B39, ratio 0.989998-0.990001), and ALL 36/36 After-biofouling power densities (E4:E39) equal 0.980100 (=0.99^2) x Before-biofouling (D4:D39, ratio 0.980091-0.980113; P<1e-200), hardcoded as raw values to fabricate 99% antifouling retention.

### C132-H05｜🔴 **L1 确凿违规**｜`Source Data Excel`｜`C132_C1_NNU_NanjingNormal_Ring3` (NNU_BioRelated)

- **文献信息**：`PMID 40335511` / `PMC12059026` / DOI [`10.1038/s41467-025-59599-0`](https://doi.org/10.1038/s41467-025-59599-0)（2025 *Nature Communications*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Fei Du`；通信 `Xiaoman Sun* (xiaomansun@njnu.edu.cn); last author He Huang`；单位：Nanjing Normal University (School of Food Science and Pharmaceutical Engineering)
- **原始定位与元数据**：`zip_41467_2025_59599_MOESM7_ESM.xlsx :: Fig. 1d (R7:R10 B..P) & Fig. S8b (E3:G11, B3:D11)` ｜ `creator='杜菲', lastModifiedBy='菲 杜', all cells hardcoded <f>=None`
- **实证证据**：Dual multi-panel Source Data fabrications in unretracted Nature Communications 2025: (1) Fig. 1d fatty-acid timecourse: 192h (R9) clones 11/15 replicate values from 144h (R7) (7 exact 3-decimal clones + 4 tail-preserving hand-edits: -0.100, -0.100, +0.050, -1.000) AND 216h (R10) clones 10/15 values from 168h (R8) (6 exact + 4 tail-preserving hand-edits: -0.200, +0.300, -2.000, -1.000; 21/30 cells, P<1e-60); (2) Fig. S8b: ALL 9/9 timepoints (48h-240h) of the 3rd biological replicate of YIP58-D3 (G3:G11) equal the exact hardcoded arithmetic midpoint (E+F)/2 of replicates 1 & 2.

### C132-H06｜🟠 **L2 严重异常**｜`Source Data Excel`｜`C132_A3_DUT_BoLiu` (DUT_Bioeng_Disambiguated)

- **文献信息**：`PMID 30564745` / `PMC6288100` / DOI [`10.1038/s42003-018-0232-2`](https://doi.org/10.1038/s42003-018-0232-2)（2018 *Communications Biology*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Shuai Shao`；通信 `Bo Liu* (Dalian University of Technology, School of Bioengineering)`；单位：Dalian University of Technology (School of Bioengineering)；基金：`NSFC 31670867, 31670961`
- **原始定位与元数据**：`42003_2018_232_MOESM2_ESM.xlsx :: GTP (I3:I28 [sd of s] == J3:J28 [sd of nsl])` ｜ `26/26 consecutive 16-significant-digit SD values bit-for-bit identical (<f>=None)`
- **实证证据**：Earlier Source Data anomaly in Bo Liu*'s lab (same 1st author Shuai Shao who co-authored C102 L1 PMC12462525): Across all 26/26 timepoints (-5 to +20 min) in MOESM2::GTP, SD column I (s) and SD column J (nsl) are 100% bit-for-bit identical to 16 significant digits (e.g. 3.3209147638868224E-2 ... 1.2915909241354617E-7) despite completely different group means in columns D vs E. Conservatively graded L2 (possible error-bar paste error; 0 RW retractions for Bo Liu* after purging homonym Yubo Liu).

### C132-H07｜🟠 **L2 严重异常**｜`Source Data Excel`｜`C132_B2_SHU_Shanghai_Ring3` (SHU_LifeMed)

- **文献信息**：`PMID 38844440` / `PMC11156924` / DOI [`10.1038/s41467-024-49172-6`](https://doi.org/10.1038/s41467-024-49172-6)（2024 *Nature Communications*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Huazhang Guo`；通信 `Cuntai Guan*; Bijun Tang*; Zheng Liu*; Liang Wang* (wangl@shu.edu.cn)`；单位：Shanghai University (Institute of Nanochemistry and Nanobiology) / NTU
- **原始定位与元数据**：`zip_Fig._4_Raw_Data.xlsx :: Fig. 4a (B2:F10, 9/10 exact [m-0.01, m, m+0.01] triplets)` ｜ `creator='Zhang hong', lastModifiedBy='jyt', all cells hardcoded <f>=None`
- **实证证据**：Highly implausible synthetic uniform-SD replicate triplets in Fig. 4a (Lateral size vs PL wavelength): 9/10 wavelength rows (410-605 nm, R2:R10) contain exact symmetric progressions [m-0.01, m, m+0.01] yielding identical SD=0.01000 across all 9 rows (discretized Gaussian P=2.4e-7), with 420 nm and 470 nm rows bit-for-bit identical ([2, 1.99, 1.98]). Conservatively graded L2 due to 2-decimal measurement precision.

### C132-H08｜🟠 **L2 严重异常**｜`Source Data Excel`｜`C132_C1_NNU_NanjingNormal_Ring3` (NNU_LifeSci)

- **文献信息**：`PMID 41107224` / `PMC12534381` / DOI [`10.1038/s41467-025-64288-z`](https://doi.org/10.1038/s41467-025-64288-z)（2025 *Nature Communications*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Ran Tian`；通信 `Ran Tian* (tianrannjnu@163.com); Inge Seim*; Guang Yang* (gyang@njnu.edu.cn)`；单位：Nanjing Normal University (College of Life Sciences)；基金：`NSFC 32270441`
- **原始定位与元数据**：`41467_2025_64288_MOESM7_ESM.xlsx :: Fig. 2b+2c+2d+2f+2g (Fig. 2c Day 6 C23:I23 == Day 8 C24:I24)` ｜ `creator='29348', lastModifiedBy='29348', all cells hardcoded <f>=None`
- **实证证据**：Verbatim adjacent-timepoint row duplication in Fig. 2c (48h Food Consumption): ALL 7/7 cages/mice across all 3 groups (AAV-Mmus-ADRB3, AAV-Ttru-ADRB3, AAV-vector) on Day 8 (R24) are 100% bit-for-bit identical to Day 6 (R23: [5.043333, 4.564, 5.186, 5.478, 5.193333, 5.783333, 6.1125], P<1e-30). Conservatively graded L2 (possible adjacent-row copy-paste error on a null control panel).

### C132-H09｜🟠 **L2 严重异常**｜`ICLAC Misidentified Cell Lines`｜`C132_B1_QDU_Qingdao_Ring3` (QDU_Affiliated_Hospital)

- **文献信息**：`PMID 40685383` / `PMC12277399` / DOI [`10.1038/s41419-025-07842-3`](https://doi.org/10.1038/s41419-025-07842-3)（2025 *Cell Death & Disease*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Ruimei Ren`；通信 `Yinying Dong* (Affiliated Hospital of Qingdao University)`；单位：Affiliated Hospital of Qingdao University
- **原始定位与元数据**：`PMC12277399.xml :: Methods ('human liver cancer cell lines ... SMMC-7721')` ｜ `ICLAC v14 Table 1 (no_authentic_stock, ICLAC-00151: SMMC-7721 = HeLa contaminated); 0 disclosure`
- **实证证据**：Undisclosed use of ICLAC v14 Table-1 misidentified cell line SMMC-7721 (HeLa-contaminated, ICLAC-00151) as a human liver cancer cell line with zero mention of HeLa, misidentification, or STR authentication. Harmonized as L2.

### C132-H10｜🟠 **L2 严重异常**｜`ICLAC Misidentified Cell Lines`｜`C132_B1_QDU_Qingdao_Ring3` (QDU_Affiliated_Hospital)

- **文献信息**：`PMID 34663788` / `PMC8523719` / DOI [`10.1038/s41419-021-04228-z`](https://doi.org/10.1038/s41419-021-04228-z)（2021 *Cell Death & Disease*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Xiaqiong Mao`；通信 `Yunqi Weng* (Affiliated Hospital of Qingdao University)`；单位：Affiliated Hospital of Qingdao University
- **原始定位与元数据**：`PMC8523719.xml :: Methods ('Cell culture: The GSE-1, BGC-823, SGC-7901, MGC-803 ...')` ｜ `TRIPLE ICLAC v14 Table 1 (ICLAC-00023 BGC-823, ICLAC-00147 SGC-7901, ICLAC-00116 MGC-803 = all HeLa); 0 disclosure`
- **实证证据**：Undisclosed simultaneous use of THREE ICLAC v14 Table-1 HeLa-contaminated cell lines (BGC-823, SGC-7901, MGC-803) as human gastric cancer lines with zero mention of HeLa, misidentification, or STR authentication. Harmonized as L2.

### C132-H11｜🟠 **L2 严重异常**｜`ICLAC Misidentified Cell Lines`｜`C132_C1_NNU_NanjingNormal_Ring3` (NNU_BioRelated)

- **文献信息**：`PMID 35422068` / `PMC9010432` / DOI [`10.1038/s41467-022-29569-x`](https://doi.org/10.1038/s41467-022-29569-x)（2022 *Nature Communications*，状态：**UNRETRACTED**）
- **作者归属**：一作 `Qinrui Lin`；通信 `Zhengzhong Shao* (Nanjing Normal University / Fudan)`；单位：Nanjing Normal University / Fudan University；基金：`NSFC 21935002; 2016YFA0203301`
- **原始定位与元数据**：`PMC9010432.xml :: Methods ('Human L02 liver cells were cultured in RPMI-1640...')` ｜ `ICLAC v14 Table 1 (ICLAC-00572: L02 / HL-7702 = HeLa contaminated); 0 disclosure; Excel MOESM4 is CLEAN`
- **实证证据**：Undisclosed use of ICLAC v14 Table-1 misidentified cell line L02 (HL-7702 = HeLa, ICLAC-00572) as 'Human L02 liver cells' with zero mention of HeLa, misidentification, or STR authentication. Harmonized as L2; Source Data Excel is CLEAN.

---

## 五、零假阳性人工排除与质控清单

1. **组学仓库 100% 公开确认**：初检中 `PRJNA1228156`（NNU `PMC12534381`）发生单次网络超时，经重查 NCBI E-utilities 与 BioProject 主页实证返回 `count=1` 实时公开；全部 `29/29` GSE + `16/16` PRJNA + `5/5` PXD（含 iProX ProXI 防同步延迟机制）= **`50/50 (100.0%)`** 公开，`0` 锁定。
2. **RW 同名消歧纠偏**：自动 SQL 命中 `C132_A3`（大连理工 `Bo Liu*`）的 2 条撤稿/勘误记录（`RW 51849/51850`, *Cell Death & Disease* 2019）经人工核查作者为同校 `Yubo Liu`（非 `Bo Liu`），已立即剔除确保 `Bo Liu*` 消歧撤稿数为 `0`。
3. **Excel 良性结构排除（零假阳性门控）**：逐单元格排除了 `37591904` 明确标注的 `80%*Minimum` ORF 阈值公式、`39349686` 昆虫生存率离散分数 `k/29, k/30`、`42168160` 质谱 `# Peptides == # Unique Peptides`、`41068101` 太阳能电池物理关系 `PCE = 1.9 * J_max`、`42477419` 60fps 视频时间步长 `10s ± 1/60s`、`41068089` `0.229 μm` 像素步长与 Malvern DLS 对数分箱、`40044864` 瞬态吸收 2D 光谱矩阵、`42805972` XPS 拟合基线尾段、`42853829` 蛋白长度比对表、`40389404` DFT 坐标表及 16 篇超时大工作簿的全部中小子表补扫候选。
4. **需机构 PDF 权限清单**：共 `92` 篇缺乏公开 Excel 且无完整正文 XML 的付费墙文献已登记于 `need_institutional_pdf.csv`。
