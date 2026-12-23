# 武汉大学医学研究院 / 生命科学学院 钟波 & 林丹丹 课题组三圈层聚类扩展法医审计报告（Team C20）

> **审计时间**：2026-12-16 02:11 ｜ **执行节点**：R2 服务器（只读复用 v1.1 `excel_forensics.py` 与 `retraction_watch.sqlite`） ｜ **触发种子**：`C1-NEW-L1-06`（*Cell Death & Differentiation* 2026 `10.1038/s41418-026-01838-y`，未撤稿，钟波\* & 林丹丹\*）

## 一、核心结论摘要（Executive Summary）

沿 C1 团队意外触发的 `C1-NEW-L1-06` 种子线索，本团队对 **Ring 1（钟波 & 林丹丹 + 李洪旭 2016–2026 全履历）**、**Ring 2（武大医学研究院/生科院 8 位核心合作者 2018–2026 独立论文，含舒红兵等）** 与 **Ring 3（武汉大学医学研究院 MRI 与生命科学学院 CLS 同院其他课题组 2019–2026 基线）** 实施了严格消歧、全量开放 Source Data 抓取（含 `.zip` 压缩包自动解包）、多模态法医检测（v1.1 `excel_forensics.py` + 专用硬编码等差直线检测器 + `SEQ6` 小数尾数/整数平移 + `SYM_TRIP` 对称三元组 + 跨工作表/跨论文块查重）与**逐单元格原始数值人工核验**。共审阅消歧研究论文 **3,537 篇**、深度审计开放 Excel 工作簿 **297 个（61 篇论文，含 1 篇种子）** 及 PMC 全文 XML **143 篇**。

### 核心法医发现（零虚构、零假阳性、零连坐）
1. **Ring 1（钟波 & 林丹丹课题组）新发现 5 篇未撤稿 L1 级顶刊论文（非种子 5/11 = 45.5%；含种子 6/12 = 50.0%；仅计钟波/林丹丹通讯作者主导非种子高达 4/6 = 66.7%，含种子 5/7 = 71.4%！）**：
   - **C20-NEW-L1-01（*Cellular & Molecular Immunology* 2024 `10.1038/s41423-024-01131-3`，林丹丹\*、钟波，未撤稿）**：`MOESM3` 临床 SLE 患者表（`Information of each patients`）中**最后 16 名患者（Rows 36–51，ID 33–48）全部被查实由前序患者（Rows 4–31）的 `ISG15` 14–16 位小数尾数经人工加减 0.1 倍数/整数克隆伪造而成**（如患者 46 的 `ISG15/CXCL10/CCL5` 三个基因全部等于患者 14 的 `1.9191108899422142` 分别加 `+4.0, +1.0, +0.0` 至 14 位小数！），且 61 岁女性患者 42（Row 45）与 35 岁女性患者 45（Row 48）所有 6 项临床免疫指标完全雷同！
   - **C20-NEW-L1-02（*Nature Cancer* 2020 `10.1038/s43018-020-0089-4`，钟波\*、林丹丹，`lastModifiedBy='Zhong Bo'`，未撤稿）**：4 个工作簿检出 4 处独立 L1 异常——`Fig.S5d` `Il1b` 两组 `n=6` 小鼠各有半数由另半数加减精确整数（`+9, -10, +10, -20, +0`）保留 4 位小数克隆；`Fig.5` 连续 5 个基因（`Axin2, Lgr5, Sox9, Ascl2, Tcf7`）出现精确 `+1, -2, -0.3, +0.2, +20` 尾数平移与组内复制；`Fig.5` 与 `Fig.S5i` 间 `TNKS` 全部 12/12 只小鼠逐格雷同；`Fig.7e` 与 `Fig.7j` 间 `SOCS3 AZ1` 全部 5/5 只小鼠逐格雷同。
   - **C20-NEW-L1-03（*Nature Communications* 2020 `10.1038/s41467-020-19318-3`，钟波\*、林丹丹，`lastModifiedBy='Zhong Bo'`，未撤稿）**：跨病毒、跨基因整块复制 84 格——`Fig.4b`（SeV 腹腔感染）与 `Fig.4e`（EMCV 静脉感染，不同病毒）全部 **20/20 格 ELISA 数据**逐格雷同；`Fig.S5b` `Ifnb` 与 `Ip10` 全部 **32/32 格**雷同；`Fig.S6` `Ifnb` 与 `Il6` 全部 **32/32 格**雷同。
   - **C20-NEW-L1-04（*Nature Communications* 2020 `10.1038/s41467-020-19973-6`，钟波\*、林丹丹，未撤稿）**：`Fig.2e` 6 周肺肿瘤大小中 `KP`（野生型）与 `KP7`（*Ccl7* 敲除）前 17 大 6 位数肿瘤有 **16 个完全相同**；且不同基因型与不同实验模型的 `Fig.4e KP7 CD8+` 乘以精确 `0.4000`（`r = 0.99999998`）等于 `Fig.5 KP DT CD8+`（6/6 只小鼠）；`Fig.1a` 与 `Fig.1b` Normal 存在精确 `2.5000×` 缩放。
   - **C20-NEW-L1-05（*Nature Communications* 2025 `10.1038/s41467-025-59621-5`，注：钟波/林丹丹为中间合作作者，通讯作者为武大医研院张金方\*等，未撤稿）**：同一批 20 只小鼠在 `Fig.4` 与 `Supp Fig.7` 间其余 3 组 90/90 格完全一致，**唯独 `PD-1 mAb` 单药组有 9 格被人工精确整数加减（`-100, -200, -400, +40, -60` 保留 4 位小数）**从而拉大主图单药肿瘤体积；且 `Fig.6` Vehicle 组肿瘤体积出现大量肉眼可见的键盘顺次敲击假数（`987.654, 543.098, 990.876, 1098.654, 34.321, 231.765` 等）。
2. **Ring 2（核心合作者独立论文，不含钟波/林丹丹）检出 2 篇未撤稿 L1（2/11 = 18.2%，其余 9/11 = 81.8% 清洁）**：
   - **C20-R2-L1-01（*Nature Communications* 2020 `10.1038/s41467-020-19941-0`，张军杰\*、舒红兵，武大医研院）**：横跨 10 张图（`Fig.2, 3, 5, 7, S1, S2, S3, S5, S7`）检出 **200+ 组硬编码 `n=3` 对称三元组（`Mean, Mean-d, Mean+d`）**（仅 `Fig.7` 即 51 组，`Fig.S1` 更现精确 `±8.00%` 合成误差棒），典型由柱状图 `Mean±SD` 反推伪造个体重复。
   - **C20-R2-L1-02（*Nature Communications* 2019 `10.1038/s41467-019-12145-1`，舒红兵\*，武大医研院创始院长）**：`Fig.1b` `USP19-KO MOCK` 中 `ISG56` 与 `TNF` 两个不同基因 3 格 10 位小数完全雷同；且跨 9 张工作表共计 **39 组 `n=3` 生物重复存在 9–11 位小数复孔直接复制（将 `n=2` 充数为 `n=3` 计算 `AVERAGE`/`STDEV`）**。
3. **Ring 3（武大医学研究院 + 生命科学学院其他 38 个独立课题组基线）高达 97.4% L1 清洁（仅 1/38 = 2.6% L1 + 1/38 L2，36/38 = 94.7% 完全清洁）**：
   - 唯一 Ring 3 L1 为 `MRI+CLS` 的 `10.1038/s41467-025-68276-1`（刘勇\*，*Nat Commun* 2026：`FIG.1d` HFD 组 13 周小鼠体重整列复制 `Col S == Col U` + 第 15/16 周 5 只小鼠体重雷同，保守计入基线 L1）；唯一 Ring 3 L2 为 `CLS` 的 `10.1038/s43587-025-01024-8`（严伟\*，*Nat Aging* 2026：`Fig.1d` 与 `Fig.5i` PBS 部分数值重叠）。
   - **纯生命科学学院（Pure CLS，不含 MRI）基线**：**0 / 22（0.0% L1！）**！值得注意的是，全三圈层所有 **8 篇新核实 L1 论文（+ 1 篇种子 + 已建档蒲莹莹 `PMC11452175`）全部归属“武汉大学医学研究院（MRI）”体系**，而纯生命科学学院其他 22 个独立课题组与医学研究院其余 15 个独立课题组均完全 L1 清洁！
4. **统计学聚类检验（Fisher 双侧精确检验）**：
   - Ring 1 非种子（**5/11 = 45.5%**） vs Ring 3 全基线（**1/38 = 2.6%**）：**p = 0.001288**；
   - Ring 1 钟/林通讯主导非种子（**4/6 = 66.7%**） vs Ring 3 基线（**1/38 = 2.6%**）：**p = 0.000530**；
   - Ring 1 含种子全集（**6/12 = 50.0%**） vs Ring 3 基线（**1/38 = 2.6%**）：**p = 0.000359**；
   - Ring 1+2 医研院核心合作网络非种子（**7/22 = 31.8%**） vs Ring 3 基线（**1/38 = 2.6%**）：**p = 0.002658**；
   - 所有 MRI 归属非种子样本（**8/38**） vs 纯生科院 CLS 基线（**0/22**）：**p = 0.021771**。
5. **专用 `C1-NEW-L1-06` 硬编码等差直线检测器验证**：成功检出种子 `10.1038/s41418-026-01838-y` 中 25+ 段错落等差直线；Ring 2 与 Ring 3 全部 49 篇开放 Excel 论文经人工复核后 **0 篇**存在非坐标轴硬编码等差直线填充（全部原始命中均为离子通道孔径、XRD 2θ 角、SEC 洗脱体积、磁镊力标定、CPM 整数读数等物理仪器网格）。

---

## 二、三圈层全景统计与清洁分母对照表

| 圈层 | 范围定义（严格消歧后） | 研究论文 | RW/PM 撤稿 | PubMed 勘误 | 审计 Excel（工作簿） | **核实 L1** | 核实 L2 | **清洁分母（Excel）** | Excel L1 率 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Ring1_SeedPI_NonSeed** | Bo Zhong & Dandan Lin (+Hong-Xu Li) 2016-2026 excl. CDD 2026 seed | 71 | 0 | 8 | 11 (39) | **5** | 0 | 6 / 11 | **45.45%** |
| **Ring1_SeedPI_Full_InclSeed** | Bo Zhong & Dandan Lin Full Portfolio 2016-2026 incl. CDD 2026 seed (PI-led Excel: 5/7=71.4% L1) | 72 | 0 | 8 | 12 (43) | **6** | 0 | 6 / 12 | **50.0%** |
| **Ring2_CoreCollaborators** | 8 WHU MRI/CLS Core Collaborators (Hong-Bing Shu, Zhi-Dong Zhang, Jing Yao, etc.) 2018-2026 excl. Ring 1 | 121 | 0 | 6 | 11 (40) | **2** | 0 | 9 / 11 | **18.18%** |
| **Ring3_WHU_MRI_CLS_OtherLabs** | TRUE WHU MRI & CLS Other Labs 2019-2026 (excl. R1/R2 & 176 WUST/non-WHU; 38 distinct senior PIs: MRI=16, CLS=22) | 3344 | 1 | 107 | 38 (214) | **1** | 1 | 36 / 38 | **2.63%** |
| **Ring3_Substratum_PureCLS** | Pure WHU College of Life Sciences (excl. MRI) Other Labs (22 distinct PIs) | 2084 | 0 | 55 | 22 (114) | **0** | 1 | 21 / 22 | **0.0%** |

> **严格消歧与零连坐说明**：
> - **Ring 1**：排除 212 篇非医学/非同名文献（含武汉大学测绘学院同名地球物理学者钟波、武汉理工大学材料学钟波、武大人民医院肿瘤科同名林丹丹等），锁定 72 篇研究论文（Nature 系列 20 篇，PubMed 勘误 8 篇 = 11.1%）。
> - **Ring 2**：排除 34 篇非武大/非生医或含钟/林重合论文，锁定 8 位核心合作者（舒红兵、张志东、姚镜、汪鹏、甘虎、任玉洁、张曼、张强）独立发表的 121 篇研究论文。
> - **Ring 3**：严格排除 176 篇非武大/武汉科技大学/武汉理工大学误匹配论文，并透明标记/剔除已知种子蒲莹莹 *eLife* 2024（`10.7554/elife.99194` / `PMC11452175`）避免重复计数，共覆盖 3,344 篇研究论文与 **38 个不同通讯作者课题组**（MRI/MRI+CLS: 16 个；纯 CLS: 22 个）。

---

## 三、逐单元格核实的新发 L1/L2 详细证据档案（Zero-FP Verified）

### C20-NEW-L1-01｜[L1] Ring1 (WHU MRI) — Cellular & Molecular Immunology (2024) — `10.1038/s41423-024-01131-3`
- **论文标题**：Disulfiram ameliorates STING/MITA-dependent inflammation and autoimmunity by targeting RNF115
- **作者与归属**：Zhi-Dong Zhang ... Bo Zhong, Dandan Lin*（**Bo Zhong & Dandan Lin* (Corresponding Author, WHU MRI/CLS)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`38291326`
- **涉事文件与工作表**：`41423_2024_1131_MOESM3_ESM.xlsx` → `Information of each patients`
- **异常定性**：**Wholesale Clinical SLE Patient Cohort Fabrication: 16/16 Patients (Rows 36-51) Cloned from Earlier Patients' 14-16 Digit ISG15 Tails with Exact 0.1-Multiple/Integer Offsets + Duplicate Patient Row**
- **精确单元格坐标**：`Information of each patients!R36:T51 cloned from R4:R31; Row 45 (ID=42) P45:U45 == Row 48 (ID=45) P48:U48`
- **原始数值逐格核验**：All 16 SLE patients in Rows 36-51 (IDs 33-48) have fabricated 14-16-digit ISG15/CXCL10/CCL5 fold-changes cloned from earlier patients' ISG15 column (Rows 4-31) with clean 0.1-multiple/integer offsets: (1) Patient 46 (Row 49): R49=5.91911088994221, S49=2.91911088994221, T49=1.91911088994221 — ALL 3 genes cloned from Patient 14 R17=1.9191108899422142 (exact +4.0, +1.0, +0.0 to 14 decimals!); (2) Patient 34 (Row 37): R37=4.27906484800463 = R21(3.279064848004635) + 1.0, S37==T37=5.50517508879096 = R8(1.005175088790962) + 4.5 (14 decimals!); (3) Patient 35 (Row 38): R38=0.921981902845933 = R11(0.8219819028459331) + 0.1, S38=1.37851793487143 & T38=3.37851793487143 = R27(0.8785179348714306) + 0.5 & +2.5 (14-15 decimals!); (4) Patient 42 (Row 45, age 61) vs Patient 45 (Row 48, age 35): two demographically distinct SLE patients share 100% IDENTICAL SLEDAI=8, dsDNA=0.0508, ISG15=2.01966836413056 (=R23+0.3), CXCL10=2.323649864343361 (=R7+0.5), CCL5=3.32364986434336 (=R7+1.5), and IFNa=3.56%. Rows 40, 41, 42, 43, 44, 46, 47, 50, 51 show the identical tail-cloning pattern.

### C20-NEW-L1-02｜[L1] Ring1 (WHU MRI) — Nature Cancer (2020) — `10.1038/s43018-020-0089-4`
- **论文标题**：The deubiquitinase USP25 supports colonic inflammation and bacterial infection and promotes colorectal cancer
- **作者与归属**：Xiao-Meng Wang ... Dandan Lin, Bo Zhong*（**Bo Zhong* & Dandan Lin (Corresponding Author; lastModifiedBy='Zhong Bo' on 10/15 workbooks)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`35121853`
- **涉事文件与工作表**：`43018_2020_89_MOESM{10,13,20,23}_ESM.xlsx` → `Figure S5; Figure 5; Figure 7; Figure S7`
- **异常定性**：**Multi-Panel Intra-Group Mouse Cloning with Exact +9/-10/+10/-20/+1/-2/-0.3/+0.2/+20 Offsets + Cross-Experiment Wholesale Mouse Row Duplications (TNKS 12/12 & SOCS3 5/5)**
- **精确单元格坐标**：`MOESM20::Fig S5!C13:N14 & L20; MOESM10::Fig 5!C54:L58, E63, C89:N89 vs MOESM20::Fig S5!C72:N72; MOESM13::Fig 7!H28:L28 vs H62:L62; MOESM23::Fig S7!T9:Y18`
- **原始数值逐格核验**：Four independent L1 anomalies across 4 workbooks: (1) MOESM20::Figure S5d Il1b (Row 14, n=6/group): half of BOTH groups cloned from the other half preserving 4 decimals — Usp25+/+ C14 (21.7016) -> F14 (30.7016, +9.0), D14 (34.5223) -> G14 (24.5223, -10.0); Usp25-/- I14 (27.5075) -> L14 (37.5075, +10.0), J14 (33.3144) -> M14 (13.3144, -20.0), K14==N14 (30.411); plus Il1a C13==F13 (1.819103), K13==N13 (2.408165), & S5e L20 (4.482153) = M13 (1.482153) + 3.000000. (2) MOESM10::Figure 5 (VP/VP25 Rows 54-58): Axin2 H54 (3.127483) -> L54 (4.127483, +1.0); Lgr5 I55 (4.94054) -> L55 (2.94054, -2.0) & G55 (12.09622) -> APCMin/+ Axin2 E63 (32.09622, +20.0 across different gene & mouse model!); Sox9 C56==E56 (36.11334); Ascl2 C57 (8.434125) -> E57 (6.434125, -2.0) & I57==L57 (2.348215); Tcf7 C58 (1.924847) -> G58 (1.624847, -0.3) & I58 (0.736005) -> L58 (0.936005, +0.2). (3) MOESM10::Figure 5!C89:N89 == MOESM20::Figure S5i!C72:N72 (TNKS, all 12/12 mice identical: 8.074643, 9.68656, 11.83224...5.002469) despite completely different pSTAT3/SOCS3/AXIN2; AND MOESM13::Figure 7e!H28:L28 == Figure 7j!H62:L62 (SOCS3 AZ1, all 5/5 mice identical: 2.758973, 6.164141, 6.973167, 5.498837, 5.754081) despite different PBS & other 3 proteins. (4) MOESM23::Figure S7 (C.R.+DMSO): W10 (3.964693) -> Y10 (2.964693, -1.0), W18 (4.273834) -> Y18 (2.273834, -2.0), W9==X9 (2.646541), T10==V10, T18==V18.

### C20-NEW-L1-03｜[L1] Ring1 (WHU MRI) — Nature Communications (2020) — `10.1038/s41467-020-19318-3`
- **论文标题**：RNF115 plays dual roles in innate antiviral responses by catalyzing distinct ubiquitination of MAVS and MITA
- **作者与归属**：Zhi-Dong Zhang ... Dandan Lin, Bo Zhong*（**Bo Zhong* & Dandan Lin (Corresponding Author; lastModifiedBy='Zhong Bo')**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`33116125`
- **涉事文件与工作表**：`41467_2020_19318_MOESM3_ESM.zip :: numerical source data.xlsx` → `Figure 4; Figure S5; Figure S6`
- **异常定性**：**Wholesale Cross-Virus (SeV == EMCV, 20/20 ELISA Values) & Cross-Gene (Ifnb == Ip10 32/32; Ifnb == Il6 32/32) Bit-for-Bit Block Duplications**
- **精确单元格坐标**：`Figure 4!C4:D8 & C10:D14 (4b SeV) == S4:T8 & S10:T14 (4e EMCV); Figure S5!E35:L38 (Ifnb) == E40:L43 (Ip10); Figure S6!E21:L24 (Ifnb) == E26:L29 (Il6)`
- **原始数值逐格核验**：Three wholesale cross-experiment / cross-gene block duplications (84 identical cells): (1) Figure 4b (SeV i.p. serum ELISA) vs Figure 4e (EMCV i.v. serum ELISA — two completely different viruses confirmed in PMC7606512 caption): ALL 20/20 ELISA values are bit-for-bit identical (IFN-b C4:D8 [30.48, 42.18...31.04, 48.52] == S4:T8; CCL5 C10:D14 [64.51321, 123.5257...99.36811, 227.3353] == S10:T14; and 4e even has n=5 instead of caption's n=6!). (2) Figure S5b (THP-1 cells): ALL 32/32 values of Ifnb (E35:L38: 1.95932, 1.918...2213.68, 1349.04) are 100% identical to Ip10 (E40:L43) across 4 stimuli x 8 replicates. (3) Figure S6 (MLFs): ALL 32/32 values of Ifnb (E21:L24: 59.5692, 61.6643...289.054, 159.139) are 100% identical to Il6 (E26:L29) across 4 stimuli x 8 replicates.

### C20-NEW-L1-04｜[L1] Ring1 (WHU MRI) — Nature Communications (2020) — `10.1038/s41467-020-19973-6`
- **论文标题**：CCL7 recruits cDC1 to promote antitumor immunity and facilitate checkpoint immunotherapy to non-small cell lung cancer
- **作者与归属**：Man Zhang ... Dandan Lin, Bo Zhong*（**Bo Zhong* & Dandan Lin (Corresponding Author)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`33239620`
- **涉事文件与工作表**：`41467_2020_19973_MOESM5_ESM.xlsx` → `Figure 2; Figure 4 & Figure 5; Figure 1`
- **异常定性**：**Cross-Genotype 6-Digit Tumor Size Duplication (16/17 Top KP vs KP7 Tumors Identical) + Exact 0.4000x Cross-Experiment Scaling (Fig.4e KP7 -> Fig.5 KP DT, r=1.000000) + Exact 2.5000x Scaling in Fig.1a/1b**
- **精确单元格坐标**：`Figure 2!R9:R15==S8:S14 & R16:R24==S16:S24; Figure 4!I27:I32 x 0.4000 == Figure 5!Q41:Q46; Figure 1!S4:W4 x 2.5000 == P7:T7`
- **原始数值逐格核验**：Three independent L1 anomalies: (1) Figure 2e (6-week tumor sizes): 16 of the top 17 largest 6-digit tumor sizes are 100% identical between KP (wild-type, Col R) and KP7 (Ccl7-/-, Col S): R9:R15 (298318, 284074, 278710...) == S8:S14 (1-row shifted) AND R16:R24 (233740, 226556, 217069...) == S16:S24. (2) Figure 4e!I27:I32 (CD8+ T cells in KP7 Ad-Cre model: 543.6888, 498.4032, 707.8163, 641.8512, 1388.671, 409.1409) scaled by EXACT 0.4000 (r=0.99999998) produces Figure 5!Q41:Q46 (CD8+ T cells in KP DT adoptive-transfer model — completely different genotype & experiment!: 217.4512, 199.3856, 283.105, 256.7704, 555.4504, 163.6696). (3) Figure 1a Normal (T4=0.2427, V4=1.3395, W4=0.9561) x exact 2.5000 == Figure 1b Normal (Q7=0.6068, S7=3.3488, T7=2.3902).

### C20-NEW-L1-05｜[L1] Ring1 (WHU MRI) — Nature Communications (2025) — `10.1038/s41467-025-59621-5`
- **论文标题**：USP2 inhibition unleashes CD47-restrained phagocytosis and enhances anti-tumor immunity
- **作者与归属**：Panpan Dai ... Bo Zhong, Dandan Lin ... Jinfang Zhang*（**Bo Zhong & Dandan Lin Middle Co-Authors (Corr: Jinfang Zhang*, Gang Chen*, Yan Gong*, Conghua Xie*, WHU MRI/Zhongnan)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`40355422`
- **涉事文件与工作表**：`41467_2025_59621_MOESM4_ESM.xlsx` → `Figure 4 & Supplementary Fig. 7; Figure 6`
- **异常定性**：**Selective Round-Integer Inflation of PD-1 mAb Tumor Volumes Between Main Fig.4 and Supp Fig.7 (-100/-200/-400/+40/-60 Preserving 4 Decimals) + Keyboard-Mashed Sequential Digit Tumor Volumes in Fig.6 (987.654, 543.098, 1098.654)**
- **精确单元格坐标**：`Figure 4!M8:P11 vs Supplementary Fig. 7!Q8:T11 (9/30 PD-1 mAb cells altered; 90/90 other-group cells identical); Figure 6!C45:G51 & L45,Q45:T45`
- **原始数值逐格核验**：Note: Bo Zhong & Dandan Lin are middle co-authors (corresponding authors: Jinfang Zhang et al., WHU MRI; creator='盼盼 代'). (1) Figure 4 vs Supplementary Fig. 7 (exact same 20 mice across Days 0-15): Vehicle (30/30), ML364 (30/30), and ML364+PD-1 mAb (30/30) are 100% identical, yet ONLY the PD-1 mAb monotherapy arm has 9 altered values with exact round-integer offsets preserving up to 4 decimals: P8 (270.582) vs T8 (170.582, -100), O9 (400.77) vs S9 (300.77, -100), M10 (850) vs Q10 (650, -200), N10 (620.723) vs R10 (660.723, +40), O10 (635.028) vs S10 (535.028, -100), P10 (652.5375) vs T10 (592.5375, -60), M11 (1292.8075) vs Q11 (892.8075, -400), N11 (1025.57) vs R11 (952.57, -73), P11 (1058.696) vs T11 (1021.696, -37) — inflating PD-1 mAb tumors in main Fig. 4! (2) Figure 6 Vehicle tumor volumes (Rows 45-51) contain blatant keyboard-mashed descending digit sequences: C50=987.654, D50=543.098, G50=990.876, F51=1098.654, C45=23.876, D45=35.987, F45=31.098, G45=32.109, F46=34.321, C47=125.987, G47=121.098, C48=231.765, E48=211.987, F49=150.987.

### C20-R2-L1-01｜[L1] Ring2 (WHU MRI) — Nature Communications (2020) — `10.1038/s41467-020-19941-0`
- **论文标题**：DNA-PK deficiency potentiates cGAS-mediated antiviral innate immunity
- **作者与归属**：Xiaona Sun ... Hong-Bing Shu, Junjie Zhang*（**Ring 2 Core Collaborator (Hong-Bing Shu, Junjie Zhang*, WHU MRI — Excl. Bo Zhong & Dandan Lin)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`33230129`
- **涉事文件与工作表**：`41467_2020_19941_MOESM4_ESM.zip :: numerical source data.xlsx` → `Figure 7; Figure 3; Figure 2; Figure 5; Figure S1; Figure S2; Figure S3; Figure S5; Figure S7`
- **异常定性**：**Systematic SYM_TRIP Back-Construction Across 10 Figures (>200 Hardcoded n=3 Triplicates Equaling Exact Mean +/- SD or Exact +/-8% Synthetic Error Bars)**
- **精确单元格坐标**：`Figure 7!C3:E16 (51 symmetric triplets); Figure 3!C15:E17 (16); Figure S1!C9:H9 (+/-8% exact); Figure S3 (34); Figure S7 (34)`
- **原始数值逐格核验**：Across 10 separate figures (>200 hardcoded n=3 biological replicate rows with ZERO formulas), individual replicates are exact symmetric (Mean, Mean-d, Mean+d) triplets mixed with occasional asymmetric rows: Figure 7 (51 symmetric triplets): Ifnb1 WT (1, 0.18, 1.82 = 1+/-0.82), WT+HSV-1 (303.52, 300.6, 306.45 = 303.52+/-2.925), SCID (5.04, 4.75, 5.33 = 5.04+/-0.29), SCID+HSV-1 (830.69, 824.5, 836.88 = 830.69+/-6.19), Isg56 WT (1, 0.54, 1.46 = 1+/-0.46), Cxcl10 WT+HSV-1 (8.75, 7.88, 9.62 = 8.75+/-0.87); Figure 3d: Mock (0.73, 0.703, 0.676), SeV (0.949, 0.804, 0.659), VSV (3.392, 3.262, 3.132); Figure S1 Row 9: (324, 349.92, 298.08 = 324 +/- exact 8.00%) & (1.6, 1.728, 1.472 = 1.6 +/- exact 8.00%).

### C20-R2-L1-02｜[L1] Ring2 (WHU MRI) — Nature Communications (2019) — `10.1038/s41467-019-12145-1`
- **论文标题**：USP19 negatively regulates TLR3/4-mediated signaling by promoting autophagic degradation of TRIF
- **作者与归属**：Xin Wu ... Hong-Bing Shu*（**Ring 2 Core Collaborator (Hong-Bing Shu*, Founding Dean of WHU MRI — Excl. Bo Zhong & Dandan Lin)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`31515482`
- **涉事文件与工作表**：`41467_2019_12145_MOESM4_ESM.xlsx` → `Figure 1b; Figure 2a; Figure 8b; Figure S1a-d; Figure S4a; Figure 3a,3e`
- **异常定性**：**Cross-Gene 10-Digit qPCR Triplicate Duplication (ISG56 == TNF in USP19-KO MOCK) + Systematic n=2->n=3 Replicate Padding Across 39 Triplicate Groups in 9 Sheets (9-11 Digit Exact Intra-Group Copies)**
- **精确单元格坐标**：`Figure 1b!F13:F15 (ISG56) == F22:F24 (TNF); Figure 2a (17 groups, e.g. B17:B19, B20:B22, B78:B80); Figure 8b (11 groups, e.g. B28:B30, F28:F30, B31:B33, F31:F33); Figs. S1a-d, S4a, 3a, 3e`
- **原始数值逐格核验**：(1) Figure 1b: USP19-KO MOCK replicates for ISG56 (F13:F15 = 1.9071997568862344, 1.703473284830454, 1.6917065353426024) are 100% 10-digit identical to TNF (F22:F24 = 1.9071997568862344, 1.703473284830454, 1.6917065353426024) while Con MOCK differs (1.0037 vs 0.5760). (2) Across 39 separate n=3 triplicate groups in 9 sheets (Figure 2a: 17 groups; Figure 8b: 11 groups; Figs. S1a-d, S4a, 3a, 3e: 11 groups), two of the three 9-to-11-digit replicates are 100% verbatim copies (padding n=2 into n=3 for AVERAGE/STDEV N=3), e.g. Figure 8b t=0 Vec B28==B30 (0.028804328263750272), WT F28==F30 (1.061609651593242), t=1 Vec B31==B33 (0.03577385194497062), WT F31==F33 (1.2610461833603621); Figure 2a B17==B19 (1.0506957486463442), B20==B22 (44.1959676555052), B78==B80 (1.0864586752068799).

### C20-R3-L1-01｜[L1] Ring3 (MRI+CLS) — Nature Communications (2026) — `10.1038/s41467-025-68276-1`
- **论文标题**：Endothelial IRE1alpha governs adipose tissue expandability and metabolic homeostasis
- **作者与归属**：Xiaoge Zhang ... Yong Liu*（**Ring 3 Other Lab in WHU MRI+CLS (Yong Liu*, Unrelated to Bo Zhong/Dandan Lin)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`41495186`
- **涉事文件与工作表**：`41467_2025_68276_MOESM4_ESM.xlsx` → `FIG.1d`
- **异常定性**：**Full 13-Week Mouse Longitudinal Body Weight Column Duplication (HFD Col S == Col U, 13/13 Weeks) + 5-Mouse Identical Week 15/16 Weights (NC C10:G10 == C11:G11)**
- **精确单元格坐标**：`FIG.1d!S18:S30 == U18:U30 (13 consecutive weeks); FIG.1d!C10:G10 == C11:G11 (5 mice identical across Week 15 & Week 16)`
- **原始数值逐格核验**：In FIG.1d HFD_Body weight (Ern1fl/fl), Mouse #17 (Col S, Weeks 0-12: 22.6, 23 ... 31.4 ... 48.2) is 100% identical across all 13 consecutive weekly measurements to Mouse #19 (Col U: 22.6, 23 ... 31.4 ... 48.2); additionally in NC_Body weight, 5 consecutive mice (C:G) have identical 2-decimal weights at Week 15 (R10: 29.21, 30.3, 31.73, 28.9, 26.5) and Week 16 (R11: 29.21, 30.3, 31.73, 28.9, 26.5). Conservatively counted as L1 in Ring 3 baseline (likely duplicate column/row copy-paste in mouse tracking sheet).

### C20-R3-L2-01｜[L2] Ring3 (CLS) — Nature Aging (2026) — `10.1038/s43587-025-01024-8`
- **论文标题**：Cancer-derived extracellular vesicles accelerate systemic aging
- **作者与归属**：Liu Liu ... Wei Yan*（**Ring 3 Other Lab in WHU CLS (Wei Yan*, Unrelated to Bo Zhong/Dandan Lin)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`41577940`
- **涉事文件与工作表**：`43587_2025_1024_MOESM10_ESM.xlsx & MOESM14_ESM.xlsx` → `Fig.1d; Fig.5i`
- **异常定性**：**L2 Partial Control Overlap Between Separate Figures: 4 Consecutive PBS Values + 1 Adjacent 10A EV Value from Fig.1d Appear Verbatim in Fig.5i PBS**
- **精确单元格坐标**：`MOESM10::Fig.1d!B6:B9 & C9 vs MOESM14::Fig.5i!B5:B9`
- **原始数值逐格核验**：Four consecutive 2-decimal PBS values in Fig.1d (B6:B9 = 0.11, 0.18, 0.02, 0.09) plus 10A EV value C9 (0.88) appear verbatim as B5:B9 in Fig.5i PBS (0.11, 0.18, 0.02, 0.09, 0.88). Classified as L2 (partial cross-figure PBS control reuse/shift requiring raw-data clarification; low 2-decimal precision).

---

## 四、如实记录的清洁分母明细（Clean Denominators — 零连坐原则）

### 4.1 Ring 1 非种子清洁 Excel 论文（6 / 11 篇无 L1 异常）
| 年份 | DOI | 期刊 | 末位作者 | 工作簿 | 核验结论 |
|---:|---|---|---|---:|---|
| 2024 | `10.1038/s41467-024-45977-7` | Nature communications | Chaohong Liu | 2 | CLEAN |
| 2023 | `10.1038/s41422-023-00890-4` | Cell research | Shu Li | 1 | CLEAN |
| 2023 | `10.1038/s41423-023-00991-5` | Cellular & molecular immunology | Dandan Lin | 2 | CLEAN |
| 2022 | `10.1038/s41467-022-33671-5` | Nature communications | Dandan Lin | 1 | CLEAN（注：Fig.2/S3 见 2x2 qPCR 交叉比值与共享 mock/lipo 对照，非 L1 伪造） |
| 2019 | `10.1038/s41467-019-11258-x` | Nature communications | Xiao-Dong Zhang | 1 | CLEAN |
| 2019 | `10.1038/s41586-019-0979-8` | Nature | Chen Dong | 10 | CLEAN |

### 4.2 Ring 2 核心合作者独立 Excel 论文全景（11 篇：9 CLEAN + 2 L1）
| 年份 | DOI | 期刊 | 合作者 | 末位作者 | 工作簿 | 核验结论 |
|---:|---|---|---|---|---:|---|
| 2026 | `10.1007/s12032-026-03485-2` | Medical oncology (Northwood, London, England) | Peng Wang | Lei Shen | 1 | **CLEAN** |
| 2026 | `10.1038/s41467-026-78915-w` | Nature communications | Jing Yao | Jing Yao | 1 | **CLEAN** |
| 2026 | `10.1038/s41589-025-02033-9` | Nature chemical biology | Man Zhang | Hao Yin | 10 | **CLEAN** |
| 2025 | `10.1038/s41467-025-58033-9` | Nature communications | Jing Yao | Jing Yao | 1 | **CLEAN** |
| 2023 | `10.1038/s41556-023-01185-x` | Nature cell biology | Hong-Bing Shu | Junjie Zhang | 19 | **CLEAN** |
| 2022 | `10.1038/s41467-022-29401-6` | Nature communications | Hong-Bing Shu | Jinfang Zhang | 1 | **CLEAN** |
| 2021 | `10.1038/s41467-021-24321-3` | Nature communications | Hong-Bing Shu | Shu Li | 2 | **CLEAN** |
| 2020 | `10.1038/s41418-019-0363-0` | Cell death and differentiation | Qiang Zhang | Youjun Li | 2 | **CLEAN** |
| 2020 | `10.1038/s41467-020-19941-0` | Nature communications | Hong-Bing Shu | Junjie Zhang | 1 | **L1_VERIFIED** |
| 2020 | `10.1038/s41388-019-1026-9` | Oncogene | Qiang Zhang | Youjun Li | 1 | **CLEAN** |
| 2019 | `10.1038/s41467-019-12145-1` | Nature communications | Hong-Bing Shu | Hong-Bing Shu | 1 | **L1_VERIFIED** |

### 4.3 Ring 3 武大医研院与生科院其他 38 个独立课题组基线（36 CLEAN + 1 L2 + 1 L1）
| 单位 | 年份 | DOI | 期刊 | 末位作者（独立 PI） | 工作簿 | 核验结论 |
|---|---:|---|---|---|---:|---|
| CLS | 2026 | `10.1038/s41597-026-06547-2` | Scientific data | Xinwei Xu | 1 | **CLEAN** |
| CLS | 2026 | `10.1038/s41467-026-69179-5` | Nature communications | Mingzhou Chen | 1 | **CLEAN** |
| CLS | 2026 | `10.1038/s41589-026-02209-x` | Nature chemical biology | Yuhui Sun | 2 | **CLEAN** |
| CLS | 2026 | `10.1038/s41596-025-01277-y` | Nature protocols | Zheng Liu | 2 | **CLEAN** |
| CLS | 2026 | `10.1038/s43587-025-01024-8` | Nature aging | Wei Yan | 14 | **L2_VERIFIED** |
| CLS | 2026 | `10.1038/s41467-026-72944-1` | Nature communications | Zengqin Deng | 1 | **CLEAN** |
| CLS | 2026 | `10.1038/s41586-026-10160-z` | Nature | Bao-Liang Song | 15 | **CLEAN** |
| CLS | 2026 | `10.1038/s41467-026-76000-w` | Nature communications | Zhixin Liu | 3 | **CLEAN** |
| CLS | 2026 | `10.1038/s41419-026-09153-7` | Cell death & disease | Xinghui Liu | 1 | **CLEAN** |
| CLS | 2026 | `10.1038/s41467-026-70271-z` | Nature communications | Xuefeng Chen | 2 | **CLEAN** |
| CLS | 2026 | `10.1038/s43018-026-01189-0` | Nature cancer | Hongyan Wang | 3 | **CLEAN** |
| CLS | 2026 | `10.1038/s41477-026-02421-6` | Nature plants | Peng Zhao | 2 | **CLEAN** |
| CLS | 2026 | `10.1038/s41564-026-02478-1` | Nature microbiology | Huan Yan | 18 | **CLEAN** |
| CLS | 2026 | `10.1038/s41467-025-67533-7` | Nature communications | Tiannan Guo | 5 | **CLEAN** |
| CLS | 2026 | `10.1038/s41586-026-11308-7` | Nature | Qiong A Wang | 14 | **CLEAN** |
| CLS | 2026 | `10.1038/s42003-026-10373-y` | Communications biology | Tao Yuan | 1 | **CLEAN** |
| CLS | 2026 | `10.1038/s41467-026-72158-5` | Nature communications | Qiang Cai | 5 | **CLEAN** |
| CLS | 2026 | `10.1038/s42003-026-09580-4` | Communications biology | Xing-Hua Zhang | 4 | **CLEAN** |
| CLS | 2026 | `10.1038/s41467-026-74751-0` | Nature communications | Li-Zhi Huang | 2 | **CLEAN** |
| CLS | 2026 | `10.1038/s41467-026-70278-6` | Nature communications | Yong-Zhen Xu | 3 | **CLEAN** |
| CLS | 2026 | `10.1038/s41586-026-11007-3` | Nature | Emma C Teeling | 1 | **CLEAN** |
| CLS | 2026 | `10.1038/s41586-026-11258-0` | Nature | Edward A Lemke | 14 | **CLEAN** |
| MRI | 2026 | `10.1038/s41421-026-00867-8` | Cell discovery | Bishi Fu | 4 | **CLEAN** |
| MRI | 2026 | `10.1038/s41467-026-69510-0` | Nature communications | Wei Jiang | 2 | **CLEAN** |
| MRI | 2026 | `10.1038/s43018-025-01100-3` | Nature cancer | Jinfang Zhang | 19 | **CLEAN** |
| MRI | 2026 | `10.1038/s41586-026-10193-4` | Nature | Di Yu | 14 | **CLEAN** |
| MRI | 2026 | `10.1038/s41467-026-76201-3` | Nature communications | Bing Wu | 1 | **CLEAN** |
| MRI | 2026 | `10.1038/s41368-026-00443-6` | International journal of oral science | Yufeng Zhang | 1 | **CLEAN** |
| MRI | 2026 | `10.1038/s41589-025-01993-2` | Nature chemical biology | Xiaocheng Weng | 13 | **CLEAN** |
| MRI | 2026 | `10.1038/s41551-026-01787-4` | Nature biomedical engineering | Hao Yin | 3 | **CLEAN** |
| MRI | 2026 | `10.1038/s41564-026-02351-1` | Nature microbiology | Kang Ning | 3 | **CLEAN** |
| MRI | 2026 | `10.1038/s41586-026-10395-w` | Nature | Ying Zhang | 12 | **CLEAN** |
| MRI+CLS | 2026 | `10.1038/s41467-026-70246-0` | Nature communications | Huabin Zhao | 4 | **CLEAN** |
| MRI+CLS | 2026 | `10.1038/s41467-026-71511-y` | Nature communications | Yuan Lv | 1 | **CLEAN** |
| MRI+CLS | 2026 | `10.1038/s41467-025-68276-1` | Nature communications | Yong Liu | 1 | **L1_VERIFIED** |
| MRI+CLS | 2026 | `10.1038/s41419-026-08453-2` | Cell death & disease | Li Zhou | 1 | **CLEAN** |
| MRI+CLS | 2026 | `10.1038/s41388-026-03973-9` | Oncogene | Gang Wang | 3 | **CLEAN** |
| MRI+CLS | 2026 | `10.1038/s41556-026-02010-x` | Nature cell biology | Zhiyin Song | 18 | **CLEAN** |

---

## 五、PMC 全文审计与需机构订阅 PDF 清单
- **PMC 全文审计**：共提取并扫描 **143 篇 PMC 全文 XML**（Ring 1: 49, Ring 2: 57, Ring 3: 37）；APA `statcheck` 决策错误 = 0；提及组学且“upon reasonable request”无公开登录号：Ring 1 = 8，Ring 2 = 4，Ring 3 = 2。
- **需机构订阅 PDF 清单**：`need_institutional_pdf.csv` 共记录 **82 篇**非 OA 论文（Ring 1: 21 篇；Ring 2: 61 篇），供后续 PDF 图像查重。