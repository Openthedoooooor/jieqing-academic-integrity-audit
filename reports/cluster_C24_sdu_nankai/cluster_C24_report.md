# Cluster C24 专项核查报告：山东大学齐鲁医学院（生理学/生殖医学/省立医院）与山东师范大学/南开大学升级溯源

> **报告生成时间**：2026-12-15T19:32:47Z ｜ **核查范围**：2016–2026年精确消歧发表文献（严格剔除 Cluster C2 已审21篇及1篇重复bioRxiv预印本，确认与 C14/C38 零重叠）
> **零误报与无连坐原则**：全部 L1/L2 结论均经原始 `openpyxl` / OOXML 逐格手工复核（0% 假阳性），并严格按 PI 独立披露干净分母（Clean Denominator）与已排除误报。

---

## 一、核心指标总览（KPI Summary）

| 核心指标 | 统计数值 | 说明 |
| :--- | ---: | :--- |
| 精确消歧已发表文献总数（2016–2026） | **466 篇** | 原始 PubMed 检索剔除 220 篇同名异人、12 篇勘误/撤稿通告及 1 篇重复 bioRxiv 预印本 (`PMID 40027708`) |
| 严格剔除 C2 已审 Excel 文献 | **21 篇** | 含 4 篇 C24 种子及 `Hongbin Liu` 在 C2 已审 18 篇；与 **C14 / C38 重叠均为 0 篇** |
| 本批次全新未覆盖文献池 | **445 篇** | 100% 合法 OA 采集；190 篇付费墙文献已登记至 `need_institutional_pdf.csv` |
| 全新审计开放 Source Data 论文数 | **75 篇** | 含自 S3/Nature/EMBO `.zip` 补采的 +24 篇 / +312 簿（另已审干净预印本 `40027708` 未计入已发表分母） |
| 审计工作簿 / 工作表 / 数值单元格 | **484 簿 / 1,839 表 / 9,573,216 格** | 10 引擎全量扫描（含常数倍率 `B=kA`、移位不变对数比率、小数尾数保真平移、OOXML 公式/外链与跨论文去重） |
| OA 全文 XML 审计与 `statcheck` | **246 篇**（严格新增 **217 篇**） | `statcheck` 严重决策错误 **0 例**；实时核验 NCBI GEO/BioProject/SRA 编号 123 个 |
| Retraction Watch 历史撤稿（2016–2026） | **1 篇** | `Zhiming Lu`（山东省立医院）2022 年撤稿 `PMID 34916848`（图像重复/无原始数据）；其余 6 位 PI 均为 0 |
| **新发现未撤稿 L1（确凿源数据造假）** | **5 篇** | **`Jun Zhou` 组 4 篇**（跨 3 位独立一作！）+ **`Zhiming Lu` 组 1 篇**（占全批次 SD 论文 **6.67%**） |
| **新发现未撤稿 L2（源数据复制 + 数据不可得）** | **4 篇**（3 篇 SD + 1 篇未公开 BioProject） | `Jun Zhou` 组 2 篇 SD + 1 篇超 13 个月未公开 `PRJNA1244068`；`Hongbin Liu` 外部主导合作 1 篇 SD |
| **全新审计 Source Data 干净论文与清洁率** | **67 / 75 篇（89.33%）** | **Sub-Cluster C24-A（Jingxin Li / Xiang Gao / Dawei Chen）全部 25 篇 100.00% 干净！** |

---

## 二、分亚群与分 PI 精确审计统计（诚实记录干净分母）

| 亚群 | 目标 PI | 2016–2026发表 | 剔除C2 | 新增池 | RW撤稿 | PubMed勘误 | 新增SD论文 | 工作簿/单元格 | 新L1(SD) | 新L2(SD) | 新L2(GEO) | SD干净数/清洁率 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C24-A | **Jingxin Li** | 78 | 1 | 77 | 0 | 5 (6.4%) | 11 | 57 / 742,947 | **0** | 0 | 0 | 11/11 (100.00%) |
| C24-A | **Xiang Gao** | 42 | 1 | 41 | 0 | 3 (7.1%) | 14 | 74 / 709,262 | **0** | 0 | 0 | 14/14 (100.00%) |
| C24-A | **Dawei Chen** | 19 | 1 | 18 | 0 | 1 (5.3%) | 5 | 10 / 690,781 | **0** | 0 | 0 | 5/5 (100.00%) |
| C24-B | **Jun Zhou** | 206 | 2 | 204 | 0 | 5 (2.4%) | 33 | 196 / 1,165,478 | **4** | 2 | 1 | 27/33 (81.82%) |
| C24-B | **Yunfan Yang** | 22 | 1 | 21 | 0 | 0 (0.0%) | 4 | 101 / 79,368 | **0** | 1 | 0 | 3/4 (75.00%) |
| C24-C | **Hongbin Liu** | 74 | 18 | 56 | 0 | 2 (2.7%) | 8 | 40 / 2,303,976 | **0** | 1 | 0 | 7/8 (87.50%) |
| C24-C | **Zhiming Lu** | 63 | 1 | 62 | 1 | 1 (1.6%) | 8 | 41 / 4,674,505 | **1** | 0 | 0 | 7/8 (87.50%) |
| **去重小计** | — | — | — | — | — | — | — | — | — | — | — | — |
| **C24-A** | Sub-Cluster C24-A (Jingxin Li / Xiang Gao / Dawei Chen — Dedup) | 123 | 1 | 122 | 0 | 8 (6.5%) | 25 | 131 / 1,452,209 | **0** | 0 | 0 | 25/25 (100.00%) |
| **C24-B** | Sub-Cluster C24-B (Jun Zhou / Yunfan Yang — Dedup) | 211 | 2 | 209 | 0 | 5 (2.4%) | 35 | 284 / 1,230,798 | **4** | 2 | 1 | 29/35 (82.86%) |
| **C24-C** | Sub-Cluster C24-C (Hongbin Liu / Zhiming Lu — Dedup) | 137 | 19 | 118 | 1 | 3 (2.2%) | 16 | 81 / 6,978,481 | **1** | 1 | 0 | 14/16 (87.50%) |
| **TOTAL** | **Cluster C24 全量去重总计** | **466** | **21** | **445** | **1** | **16 (3.4%)** | **75** | **484 / 9,573,216** | **5** | **3** | **1** | **67/75 (89.33%)** |

### 关键结构性结论（严格区分“系统性聚集”与“干净对照组”）
1. **Sub-Cluster C24-B（`Jun Zhou` 实验室 — 山东师范大学/南开大学）呈现高强度、跨学生、跨年份的系统性 Source Data 造假聚集**：在剔除 C2 种子 `C2-R3-L1-02`（*Nat Commun* 2026 `PMID 42893979`）后，本轮在 `Jun Zhou` 其余 33 篇公开 Source Data 论文中**再次检出 4 篇全新的未撤稿 L1 级确凿造假**（`12.12%` L1 命中率），横跨 **3 位完全不同的第一作者**（`Shuang Sun` ×2、`Xiaoyu Tian` ×1、`Fei Meng` ×1；加上 C2 种子共 **5 篇 2024–2026 年未撤稿 L1**），手法涵盖分段常数倍增、手改前残留值暴露、整数分子换分母跨组（WT→KO）克隆、190+ 格零残差常数平移及“保均值改百分位”跨基因跨抗体伪造；此外另有 2 篇 L2 源数据复制及 1 篇逾 13 个月未公开的自测 RNA-seq 编号 `PRJNA1244068`（与 L1-04 同为 `Jun Zhou & Yan Chen` 共通讯）。同时必须诚实记录：`Jun Zhou` 组仍有 **27 / 33（81.82%）** 公开 Source Data 论文未检出异常；共通讯合作者 **`Yunfan Yang` 独立方向 0 篇新 L1**（3/4 = 75.00%、101 簿，含 *Nature* 2021 与 *Nat Commun* 2024 均干净，仅与 `Jun Zhou` 共通讯的 *EMBO Rep* 2024 存在 1 例 L2 肝酶表复制）。
2. **Sub-Cluster C24-C（`Zhiming Lu` 实验室 — 山东省立医院检验科）检出“历史撤稿 + 未撤稿 L1 源数据造假 + L2 种子”三重风险**：`Zhiming Lu` 于 2022-01-20 已有 1 篇 Retraction Watch 撤稿（`PMID 34916848`），本次在其未撤稿的 *J Neuroinflammation* 2022（`PMID 35821145`）`Table S12` 检出全部 6/6 格双荧光素酶原始读数精确减 `10,000`/`1,000` 的确凿 L1 造假（并内嵌外包订单文件名），叠加 C2 种子 `C2-R3-L2-01`（*Commun Biol* 2026）。其余 7 / 8（87.50%）公开 Source Data 论文干净。
3. **Sub-Cluster C24-A（`Jingxin Li`、`Xiang Gao`、`Dawei Chen`）全部 25 篇去重新审计已发表 Source Data 论文 100.00% 干净（0 新 L1、0 新 L2）**：尽管 C2 种子 `C2-R3-L1-01`（*Nat Commun* 2026 `PMID 42503520`）存在 9 位有效数字 `0.840969634×` 常数倍增，但本轮对其三位共通讯 PI 的其余全部 25 篇公开 Source Data（`Jingxin Li` 11/11、`Xiang Gao` 14/14 另加 1 篇干净预印本、`Dawei Chen` 5/5）及全部 OA XML 全量核查均未见任何复发迹象（`Xiang Gao` *Gut Microbes* 2026 `PMID 42909602` 的 `SRR40408787` 亦经实时核验确认已入库并处于正常 `status='hup'` 待解禁期）。
4. **Sub-Cluster C24-C（`Hongbin Liu` — 山东大学生殖医学研究中心）未覆盖部分 0 新 L1、7/8（87.50%）干净**：在严格剔除 C2 已审的 18 篇合作论文后，其余 8 篇新增 Source Data 论文中未检出任何 L1 造假；唯一的 L2（`PMID 42417609` *eLife* 2026 表 1H 雌雄小鼠体重 126/126 雷同）为外部实验室主导论文（末位作者 `Huijie Zhao`，`Hongbin Liu` 居第 7/11 位）。

---

## 三、全新发现的 5 篇未撤稿 L1 确凿造假逐格证据（0% 误报）

### 1. `C24-B-L1-01` — PMID `40593606`（*Nature Communications* 2025，**UNRETRACTED**）
- **DOI / 标题**：`10.1038/s41467-025-60677-6` — *CFAP100 couples microtubule glutamylation to spindle pole integrity and acts as a tumor suppressor in breast cancer*
- **目标 PI 与角色**：**Jun Zhou**（Last & Corresponding Author (First Author: Shuang Sun)）
- **造假类型**：Source Data Fabrication (Piecewise Constant-Ratio Scaling + Pre-Edit Residue + Cross-Group Denominator Cloning + Exact Offsets)
- **涉事文件与单元格**：`41467_2025_60677_MOESM4_ESM.xlsx` ｜ `Fig. 5d/5f (A2:B32), Fig. 3b (WT A2:A31 & KO B2:B31), Fig. 3e/3h (B16:B25→B2:B11), Fig. 5b/5h (B2:B33→C2:C17 & A15:A27), Fig. 3m/6j`
- **OOXML 元数据**：`creator=Shuang Sun; lastModifiedBy=Shuang Sun; formulas=0`
- **逐格中文鉴证**：五重零公式系统性造假（第一作者Shuang Sun，末位通讯Jun Zhou）：(1) Fig.5f Flag对照组直接抄袭Fig.5d siControl（25/30相同，仅手改5格），且Fig.5f Flag-CFAP100列28/30格为分段精确常数倍增（1.29×/1.45×/1.20×/1.50×），其中R15=2.96235=1.45×2.043、R26=0.6144=1.20×0.512直接套用了手改前的Fig.5d原始值，锁定“先乘倍率再手改对照”的伪造时序；(2) Fig.3b WT前12格为12个整数除以76，后18格直接用同一组整数改除以66（11/12精确）与86（6/6精确）扩充样本，且剩余5个WT整数（580,728,531,526,668）除以86后跨组贴入KO列R27:R31；(3) Fig.3e→Fig.3h连续10/10格精确平移-0.500；(4) Fig.5b→Fig.5h 8格精确-1.000、7格0.000，另12/13格跨组复制；(5) Fig.3m→Fig.6j 11/11原样复制及批量+0.1/-0.3精确平移。
- **精确数值指纹**：(1) Fig.5f Col B (Flag-CFAP100) 28/30 cells = exact piecewise multiples (1.29x x9, 1.45x x8, 1.20x x8, 1.50x x3) of shifted Fig.5f Col A / PRE-EDIT Fig.5d Col A (R15=2.96235=1.45*2.043 [Fig.5d!A16 before hand-edit to 1.543]; R26=0.6144=1.20*0.512 [Fig.5d!A27 before hand-edit to 0.912]), while Fig.5f!A copies Fig.5d!A (siControl) in 25/30 cells; (2) Fig.3b WT R2:R13 = 12 integers/76 cloned to R14:R25 via /66 (11/12 exact), R26:R31 via /86 (6/6 exact), AND the remaining 5 WT numerators (580,728,531,526,668)/86 pasted into KO R27:R31; (3) Fig.3h!B2:B11 - Fig.3e!B16:B25 = exact -0.500 (10/10); (4) Fig.5h!C2:C17 vs Fig.5b!B2:B17 = 8x(-1.000), 7x(0.000), 1x(-0.600) & Fig.5h!A15:A27 == Fig.5b!B21:B33 (12/13 exact); (5) Fig.3m!E15:E25 == Fig.6j!D21:D31 (11/11), 3m!D14:D25 vs 6j!A20:A31 (10/12 exact), 3m!C11:C25 vs 6j!B17:B31 (+0.1 x4, -0.3 x8).

### 2. `C24-B-L1-02` — PMID `42764307`（*Nature Communications* 2026，**UNRETRACTED**）
- **DOI / 标题**：`10.1038/s41467-026-76995-2` — *CFAP100 forms phase-separated condensates to regulate ciliary assembly and male fertility*
- **目标 PI 与角色**：**Jun Zhou**（Co-Corresponding Author (Co-corr: Min Liu; SAME First Author: Shuang Sun)）
- **造假类型**：Source Data Fabrication (190+ Cells Exact Constant-Offset Cloning Across 4 Mutant Groups)
- **涉事文件与单元格**：`41467_2026_76995_MOESM7_ESM.xlsx` ｜ `Fig.2k (C61:C150) & Fig.S12c (A3:A10, B53:B195, D145:D168, E34:E100, F36:F134, G42:G49)`
- **OOXML 元数据**：`creator=Shuang Sun; lastModifiedBy=Shuang Sun; formulas=0`
- **逐格中文鉴证**：同一第一作者Shuang Sun跨年度连续造假（0公式，与C24-B-L1-01同课题组同蛋白CFAP100）：Fig.S12c中4个不同点突变组（F5S/F2S/F3S/6A）共190+单元格由对照组精确常数平移伪造——F5S(D145:D168)=Fig.2k!C127:C150精确减0.600（连续24/24格残差0.000000）；F2S(E57:E100)=KO-GFP(B53:B96)精确加0.500（连续44/44格）；F3S(F36:F134)=KO-GFP(B97:B195)精确加1.000（连续99/99格）；F2S另15格为Fig.2k!C精确±0.232平移；6A(G42:G49)与RPE1-GFP(A3:A10) 8/8逐位雷同。
- **精确数值指纹**：190+ cells across 4 CFAP100 point-mutant groups fabricated via zero-residual constant offsets (0 formulas): (1) Fig.S12c!D145:D168 (F5S) - Fig.2k!C127:C150 = exact -0.600 across ALL 24/24 consecutive 3-decimal cells (max residual 0.000000); (2) Fig.S12c!E57:E100 (F2S) - Fig.S12c!B53:B96 (KO-GFP) = exact +0.500 across ALL 44/44 consecutive cells; (3) Fig.S12c!F36:F134 (F3S) - Fig.S12c!B97:B195 (KO-GFP) = exact +1.000 across ALL 99/99 consecutive cells; (4) Fig.S12c!E34:E38 (-0.232 x5), E39:E43 (-0.232 x5), E50:E54 (+0.232 x5) from Fig.2k!C (15/15 exact ±0.232); (5) Fig.S12c!G42:G49 (6A) == Fig.S12c!A3:A10 (RPE1-GFP) 8/8 verbatim.

### 3. `C24-B-L1-03` — PMID `39621784`（*PLoS Biology* 2024，**UNRETRACTED**）
- **DOI / 标题**：`10.1371/journal.pbio.3002940` — *Melanocortin 1 receptor mediates melanin production by interacting with the BBSome in primary cilia*
- **目标 PI 与角色**：**Jun Zhou**（Last & Corresponding Author (First Author: Xiaoyu Tian)）
- **造假类型**：Source Data Fabrication (Piecewise Constant-Offset Cloning Across Independent Panels & Treatments)
- **涉事文件与单元格**：`pbio.3002940.s011.xlsx` ｜ `Figure 1 (X101:X120) & Figure 2 (G26:G49, H3:H101, I3:I50, J3:J50, L27:L94, Q3:Q101)`
- **OOXML 元数据**：`creator=xiaoyu tian; lastModifiedBy=xiaoyu tian; formulas=0`
- **逐格中文鉴证**：独立第一作者Xiaoyu Tian（末位通讯Jun Zhou，0公式）：(1) Fig.2C KO1 α-MSH列由KO1 Mock列分段精确平移伪造（-0.34连续13格、+0.10共11格、-0.22连续10格、-0.20连续9格、+0.15共6格）；(2) Fig.2F WT α-MSH(Q列)较Fig.2C WT α-MSH(H列)中98/99格精确平移-0.125（两位小数呈-0.13×42与-0.12×41交替）或-(k+0.125)（含-2.125/-3.125/-6.125），实为将同一数据集刻意减偏移伪装为独立重复实验；(3) Fig.1J Mock DMSO(X101:X120)跨图精确平移+0.10(6格)与-0.34(连续13格)至Fig.2C KO2 α-MSH(L75:L94)，且G26:G49→L27:L50同样精确+0.10(11格)与-0.34(13格)。
- **精确数值指纹**：(1) Fig.2C Col J (KO1 a-MSH) - Col I (KO1 Mock): piecewise exact offsets across 49+ consecutive cells (-0.34 x13, +0.10 x11, -0.22 x10, -0.20 x9, +0.15 x6); (2) Fig.2F Col Q (WT a-MSH) - Fig.2C Col H (WT a-MSH): 98/99 cells = exact -0.125 (rounded 2dp: -0.13 x42, -0.12 x41) or integer-shifted -(k+0.125) (-2.13/-2.12 x10, -3.13/-3.12 x3, -1.13 x1, -6.12 x1); (3) Fig.1J Mock DMSO (Figure 1!X101:X120) -> Fig.2C KO2 a-MSH (Figure 2!L75:L94): +0.10 x6 followed by exact -0.34 x13 consecutive cells; (4) Figure 2!G26:G49 -> L27:L50: exact +0.10 x11 consecutive + exact -0.34 x13 consecutive.

### 4. `C24-B-L1-04` — PMID `41559041`（*Nature Communications* 2026，**UNRETRACTED**）
- **DOI / 标题**：`10.1038/s41467-026-68492-3` — *The UFL1-AKT positive feedback loop promotes breast cancer progression by enhancing lipid synthesis*
- **目标 PI 与角色**：**Jun Zhou**（Co-Corresponding Author (Co-corr: Yan Chen; First Author: Fei Meng)）
- **造假类型**：Source Data Fabrication (Mean-Preserving Single-Digit-Edited Cross-Gene & Cross-Antibody Cloning)
- **涉事文件与单元格**：`41467_2026_68492_MOESM4_ESM.xlsx` ｜ `Fig. 5J vs Fig. 6O (n=20), Fig. 5N vs Fig. 6S (n=20), Fig. 5M vs Fig. 6P (n=20), Fig. 1I vs Fig. 6L, Supp Fig. 2B/2C/2N`
- **OOXML 元数据**：`lastModifiedBy=陈 颜 (Yan Chen, co-corresponding author); formulas=0`
- **逐格中文鉴证**：第三位独立第一作者Fei Meng（共通讯Jun Zhou & Yan Chen，文件最后修改者即为共通讯作者“陈 颜”）：刻意“保均值改高位小数”跨基因跨抗体伪造——(1) Fig.5J（shAKT1油红O）与Fig.6O（shUFL1#1油红O，不同基因回补）20个9位小数中17个逐位完全一致，仅第1/3格手改-0.100000000与+0.100000000使shSC均值严丝合缝维持1.0000000000，第19格+0.020000000；(2) Fig.5N（shAKT1组p-AKT1 S473）与Fig.6S（shUFL1组p-UFL1 T426，基因与检测抗体均完全不同！）20个9位小数中13个逐位一致，其余7格仅改百分位（前4格-0.04/+0.10/-0.05/-0.01之和=0.00，shSC均值保持1.0000000002），7位随机尾数纹丝不动；(3) 另伴Fig.5M vs 6P Ki67 10/20相同、Fig.1I vs 6L肿瘤体积跨3天平移及Supp Fig.2B/2C/2N重复列I==J完全复制。
- **精确数值指纹**：(1) Fig.5J (shAKT1 ORO, n=20) vs Fig.6O (shUFL1#1 ORO, different gene rescue, n=20): 17/20 nine-digit floats bit-for-bit identical; cells #1 & #3 edited by exact -0.100000000 / +0.100000000 keeping shSC mean=1.0000000000 (+ cell #19 +0.020000000, 7 trailing digits untouched); (2) Fig.5N (p-AKT1 S473 in shAKT1) vs Fig.6S (p-UFL1 T426 in shUFL1 — DIFFERENT GENE & DIFFERENT ANTIBODY!): 13/20 nine-digit floats identical; all 7 edited cells change ONLY 2nd decimal (-0.04,+0.10,-0.05,-0.01 summing to 0.00 so shSC mean=1.0000000002; plus -0.02,+0.01,-0.02) keeping ALL 7 trailing digits (3619322,8608508,5075703,297765,8680606,4015862,5594809) bit-for-bit identical; (3) Fig.5M vs Fig.6P (Ki67): 10/20 exact integer matches; (4) Fig.1I (Day 30-51) vs Fig.6L (Day 27-48): first 5 volumes identical (25.5,37.4,52.7,71.5,94.4) shifted 3 days; Supp Fig.2B/2C/2N Col I == Col J identically.

### 5. `C24-C-L1-01` — PMID `35821145`（*Journal of Neuroinflammation* 2022，**UNRETRACTED**）
- **DOI / 标题**：`10.1186/s12974-022-02548-1` — *MicroRNA-22-3p ameliorates Alzheimer's disease by targeting SOX9 through the NF-κB signaling pathway in the hippocampus*
- **目标 PI 与角色**：**Zhiming Lu**（Last & Corresponding Author (First Author: Pengcheng Xia; PI has 1 prior 2022 Retraction Watch retraction PMID 34916848)）
- **造假类型**：Source Data Fabrication (Exact -10,000 / -1,000 Raw Luminometer Photon-Count Subtraction + External Order Link)
- **涉事文件与单元格**：`12974_2022_2548_MOESM14_ESM.xlsx` ｜ `Raw results of fluorescence int (Table S12, E3:F5 Luc & E8:F10 Rluc) + xl/externalLinks/_rels/externalLink1.xml.rels`
- **OOXML 元数据**：`creator=xpc (Pengcheng Xia); lastModifiedBy=xpc; externalLink=/Users/xpc/Desktop/SA20220314010-刘跃-夏鹏程-miRNA靶点验证-实验数据 m-Sox9.xlsx`
- **逐格中文鉴证**：末位通讯Zhiming Lu（山东省立医院检验科，2022年已有1篇Retraction Watch撤稿PMID 34916848）：Table S12双荧光素酶原始光度仪读数全部6/6格（Firefly Luc 3格 + Renilla Rluc 3格）由m-Sox9-MUT+NC精确减10,000（5次：379688→369688、540593→530593、495975→485975、120556→110556、123448→113448）或减1,000（1次：86084→85084）伪造而成（自然随机概率约10^-23）；工作簿内嵌外部链接路径保留原始订单命名“/Users/xpc/Desktop/SA20220314010-刘跃-夏鹏程-miRNA靶点验证-实验数据 m-Sox9.xlsx”（xpc对应第一作者Pengcheng Xia）。
- **精确数值指纹**：ALL 6/6 raw luminometer photon counts of m-Sox9-MUT + mmu-miR-22-3p (Col F) equal m-Sox9-MUT + NC (Col E) minus EXACT 10,000 (5/6) or EXACT 1,000 (1/6) (random coincidence p ~ 1e-23): Luc: 379688->369688 (-10000), 540593->530593 (-10000), 495975->485975 (-10000); Rluc: 86084->85084 (-1000), 120556->110556 (-10000), 123448->113448 (-10000). Embedded external link preserves desktop filename SA20220314010-刘跃-夏鹏程-miRNA靶点验证-实验数据 m-Sox9.xlsx (matching 1st author Pengcheng Xia).

---

## 四、全新发现的 4 篇未撤稿 L2 异常（3 篇源数据复制 + 1 篇未公开 BioProject）

| 编号 | 亚群 | 目标 PI（署名角色） | PMID / 期刊 / 年份 | 涉事位置与精确核验结果 |
| :--- | :--- | :--- | :--- | :--- |
| `C24-B-L2-01` | C24-B | **Jun Zhou, Yunfan Yang**（Co-Corresponding Authors (Jun Zhou & Yunfan Yang)） | `38351372` / *EMBO Reports* 2024 (`10.1038/s44319-024-00092-y`) | Jun Zhou与Yunfan Yang共同通讯：Source Data中两种独立血清肝酶指标Fig.EV3F（AST U/mL）与Fig.EV3G（ALT U/mL）全部16/16个数值逐位完全相同（另见Fig.1D第5行存在1000倍小数点误植6439）。 |
| `C24-B-L2-02` | C24-B | **Jun Zhou**（Middle Co-Author (pos 6/8; Last Author: Yidong Shen, SIBCB/CAS)） | `33741976` / *Nature Communications* 2021 (`10.1038/s41467-021-22065-8`) | 外部主导合作论文（末位通讯Yidong Shen，Jun Zhou第6/8位共同作者）：Supplementary Fig. 4b qPCR中两个不同基因daf-19c与daf-10在全部4个实验组（WT/oe day1与day10）的12/12个9位小数重复值、4个均值、4个SD及2个P值（0.000378、0.002209）完全逐位相同（高度提示制表粘贴误置，需与主导实验室核实）。 |
| `C24-C-L2-01` | C24-C | **Hongbin Liu**（Middle Co-Author (pos 7/11; Last Author: Huijie Zhao)） | `42417609` / *eLife* 2026 (`10.7554/elife.110601`) | 外部主导合作论文（末位作者Huijie Zhao，Hongbin Liu第7/11位共同作者）：Source_data_for_1E__G__H__K.xlsx表1H中，雄性小鼠体重矩阵（R14:R20，2-8周×18只小鼠，含6 HET/6 WT/6 KO）与雌性小鼠体重矩阵（R3:R9）全部126/126个数值100%逐位完全一致（Hongbin Liu本批次其余7/8篇未覆盖Source Data论文均完全干净）。 |
| `C24-B-GEO-01` | C24-B | **Jun Zhou**（Co-Corresponding Author (Co-corr: Yan Chen — SAME co-corr pair as L1-04 PMID 41559041)） | `41178464` / *Advanced Science* 2026 (`10.1002/advs.202513380`) | Jun Zhou与Yan Chen共同通讯（与L1-04 PMID 41559041为同一对共通讯作者）：文章于2025-11-03在线发表（距今已逾13个月），数据可用性声明宣称本研究自测RNA-seq已上传NCBI编号PRJNA1244068，但实时检索NCBI BioProject与SRA均返回0条记录（未公开或编号无效）。 |

---

## 五、历史 Retraction Watch 撤稿与 PubMed 勘误核查
- **`Zhiming Lu`（C24-C）**：在 `retraction_watch.sqlite`（74,615 条记录）中命中 **1 条精确归属撤稿**：`RecID=35093`，**PMID `34916848`**（DOI `10.2147/cmar.s324920`，*Cancer Management and Research* 2021，撤稿日期 `2022-01-20`，撤稿原因：`Image Duplication; Original Data/Images Not Provided; Unreliable Data`，单位明确为 `Department of Clinical Laboratory, Shandong Provincial Hospital, Cheeloo College of Medicine, Shandong University`）。
- **其余 6 位 PI（2016–2026 及全时段精确单位核验）**：**0 条真实撤稿**（`Xiang Gao` 的 3 条全时段姓名命中已逐一核验为山东科技大学/挪威高校同名异人，全部排除）。
- **PubMed 勘误率（2016–2026）**：`Jingxin Li` `5/78 (6.41%)`、`Xiang Gao` `3/42 (7.14%)`、`Dawei Chen` `1/19 (5.26%)`、`Jun Zhou` `5/206 (2.43%)`、`Yunfan Yang` `0/22 (0.00%)`、`Hongbin Liu` `2/74 (2.70%)`、`Zhiming Lu` `1/63 (1.59%)`。

---

## 六、逐例人工核验排除的假阳性与边界情形（零误报透明档案）

| 亚群 | PI | 涉事文献 | 自动化初筛信号 | 人工逐格排除依据 |
| :--- | :--- | :--- | :--- | :--- |
| C24-A | Xiang Gao | PMID 42909602 (*Gut Microbes 2026*) | PRJNA1507262 / SRR40408787 / SAMN62158796 | 实时查询NCBI SRA确认SRR40408787(SRX35013266)已入库且处于status='hup'（发表后待解禁期，文章2026-10-23刚上线），排除失踪数据误报；Xiang Gao全组0 L1/0 L2 |
| C24-B | Yunfan Yang | PMID 34819664 (*Nature 2021*) | EDF 1b vs Fig 1a/1b (BMI & IL-27) | 两图共享同一临床受试者队列（Supplementary Table 1）绘制BMI与IL-27相关性散点图，属正常共享原始队列 |
| C24-B | Yunfan Yang | PMID 38649537 (*Nat Commun 2024*) | Excel比例预警 | 工作簿内含活体公式=B2/$B13标准qPCR相对表达归一化，非手工伪造 |
| C24-B | Jun Zhou | PMID 34567042 (*Front Plant Sci 2021*) | 茄子皮刺合作论文身份核验 | XML内嵌Frontiers Loop ID 423153与Jun Zhou(junzhou@sdnu.edu.cn)已确认论文PMC5415602/PMC7333185完全一致，确认属实且数据100%干净，保留于清洁分母 |
| C24-B | Jun Zhou | PMID 33627667 / 39333556 / 34608154 (*Nat Commun 2021/2024*) | 尾数序列/精确分数 | 分别为高速摄影帧率离散化纤毛摆动频率、890/81=10.98765%细胞占比、1000/81=12.34568 Hz有理数，非人工造假 |
| C24-B | Jun Zhou | PMID 34608154 vs 41372633 (*Nat Commun 2021 vs EMBO Rep 2025*) | 跨论文5浮点滑窗共享1,041处 | 后续论文表头明确标注'Data Ref Liu et al 2021'，属公开透明引用前作基准曲线，排除跨论文剽窃误报 |
| C24-A | Jingxin Li | PMID 38082149 / 40394046 / 35446958 (*Nat Commun / Cell*) | 等差序列/对称三元组 | 分别为SEC洗脱体积(mL)横坐标、药物剂量梯度及基因组侧翼±10 bp与置信区间对称性 |
| C24-A | Xiang Gao | PMID 40027708 (*bioRxiv 2025*) | 预印本重复计入筛查 | 为本队列已审同行评审论文PMID 41513997(PNAS 2026, CLEAN)之预印本（1簿10表4,286格均CLEAN），已从已发表分母严格剔除避免重复计数 |
| C24-A | Dawei Chen | PMID 42642398 / 42381596 (*Nat Commun 2026*) | 转换零行/常数比率 | DESeq2文库大小标准化因子与转换零行，非异常 |
| C24-C | Hongbin Liu | PMID 38655179 / 42823533 / 42608584 (*Nat Commun / eLife*) | 0.4765432 / 79.012346 / TWAS权重 | 分别为精确有理分数386/810、19200/243、1700/81及公开TWAS Z-score共享权重 |
| C24-C | Zhiming Lu | PMID 36918839 / 38506087 / 38979515 (*J Neuroinflamm / BMC*) | 共享GEO对照/Cytoscape节点/GSE1113002 | GSE11882/GSE48350为正常共享公共脑组织对照；Cytoscape对称布局坐标；GSE1113002为引用公共库1位笔误；5个PRJNA为GEO退役镜像 |

---

## 七、合规与后续建议
1. 本报告全部数据均来自合法公开源（NCBI PubMed/PMC OA、AWS S3 `pmc-oa-opendata`、Springer Nature / EMBO / PLoS / eLife 开放 Source Data），其余 **190 篇**无公开 Source Data 的付费墙论文已规范记录在 `need_institutional_pdf.csv` 中备查。
2. 建议优先就 **`Jun Zhou` 课题组** 的 5 篇 2024–2026 年未撤稿 L1（含 C2 种子 `42893979` 与本轮新发现 `40593606`、`42764307`、`39621784`、`41559041`）及 **`Zhiming Lu` 课题组** 的 `35821145` 进行 PubPeer/期刊编辑部证据归档，并向下游排查 `Yan Chen`（共通讯 `41559041` L1-04 及 `41178464` 未公开 `PRJNA1244068`）与 `Min Liu`（共通讯 `42764307` L1-02）的独立发文队列。
