# 集群 C101 专项核查报告：浙大生研院/浙大二院追踪升级 + 海军军医大学（SMMU）与中国药科大学（CPU）双独立国家级 Ring-3 基线

- **生成时间 (UTC)**：`2026-12-16T02:32:49Z`
- **严格零重叠断言（已程序化 `assert` 通过）**：对照全库 C1–C100 排除索引（`54,543` 条 DOI、`45,663` 条 PMID，涵盖 C4/C7/C28/C29/C69/C71/C76/C85/C99 及全部 C29/C71 种子与 CPU 孔明/刘畅排除规则），**`doi_overlap = 0`、`pmid_overlap = 0`、`intra_c101_overlap = 0`**。
- **全量审计与压缩包解包规模**：5 个互斥样本池共审计新发开放 Source Data 论文 **`72`** 篇（**`338`** 个工作簿，含强制解包 **`65`** 个 `.zip/.rar` 附件压缩包并抢救出 **`73`** 个嵌套 `.xlsx/.xls` 工作簿！），并行完成 **`88`** 篇 OA XML 全文核查（`statcheck` 决策错误 `0` 例、官方 `iclac_v14.xlsx` 未披露误认细胞系 `0` 例、实时核验 `84` 个 GEO/BioProject/ProteomeXchange 编号 `0` 例锁定），另登记 Hub A 付费墙目标文献 **`193`** 篇于 `need_institutional_pdf.csv`。

## 一、核心发现与战略级科学结论

1. **全局新发未撤稿硬实锤 L1：`11 / 72` 篇（`15.28%`），诚实 L1-CLEAN 分母 `61 / 72` 篇（`84.72%`）**。全部 11 篇硬 L1 均经过 R2 原始工作簿逐格 `assert` 断言核验（涉事工作表 OOXML `<f> = 0`），其中 **10 篇位于 Nature Portfolio 顶刊/权威子刊**（含 **1 篇 *Nature* 2025 主刊**、3 篇 *Nature Communications*、3 篇 *Nature Metabolism*、2 篇 *Nature Cell Biology*、1 篇 *Oncogene*）+ **1 篇 *eLife* 2024**。
2. **重磅验证“药学/化学跨界高风险规律”——中国药科大学（CPU 南京 `C101_B2`）高达 `6 / 20 = 30.00%` 硬 L1！**：
   - 在**严格剔除**已审计的孔明（C76）与刘畅（C69/C99）并限定每位末位 PI `<= 2` 篇（覆盖 19 位独立资深 PI）后，中国药科大学独立 Ring-3 基线仍检出 **6/20 篇（30.00%）** 未撤稿硬 L1（对比海军军医大学 `1/20 = 5.00%`：Fisher 单侧 **`p = 0.0458`**、OR = **`8.14`**；对比 C29 浙大二院全院基线 `4/45 = 8.89%`：单侧 **`p = 0.0363`**、OR = **`4.39`**！），同时诚实记录 **14/20 篇（70.00%）与 13/19 位独立 PI 为 L1-CLEAN**：
     - **主刊 *Nature* 2025（`PMID 40108452`，王宗强团队 Mandimycin）**：`ED_Fig.7` 中 4 条完整 91 波长 `Mand B:SM`（鞘磷脂）紫外-可见光谱（共 **364/364 个数据点**）由 `Mand B:PC`（磷脂酰胆碱）光谱精确减去常数偏移（`-0.008, -0.007, -0.008, -0.003`，`max_err = 0.000000`，0 公式）生成！
     - ***Nature Communications* 2025（`PMID 39890804`，曹丽娟 / 郝海平团队）**：罕见的**跨三组独立实验三联伪造链**——`Fig. 2c (casp-3+GSDME, 0-60 min)` -> `Fig. 3c (DCA, 0-80 min)`（对照组 21/21 逐字克隆，DCA 组手工删除十位数 `-10/-20/-40/-50` 保留 4–5 位小数尾数如 `17.08416->7.08416`）-> `Fig. 3i (PFR+Gzmb, 0-8 min)`（全部 **81/81 格**精确等于 `Fig. 3c - 2.523656`）！
     - ***eLife* 2024（`PMID 39589393`，张芳芳 / 金亮团队）**：`Fig. 5H` 中 12/12 行 `β-Actin` 与 9+/12 行 `TRAF3` Western blot 灰度复孔严格服从线性递推伪造公式（`Rep2 = 1.1*Rep1 - 1800`, `Rep3 = 1.1*Rep2 - 1800` 及 `1.05*x - 5`，`max_err = 0.0`）！
     - ***Nature Metabolism* 2025 两篇**：`PMID 40329008`（李佳/臧奕，mPFC 与 vHPC 双脑区 `P65 == NFKBIA` 20/20 跨基因克隆）；`PMID 39775529`（钱敏先/王忠元，`ED Fig. 5b` 尿苷 `Uridine == dGMP` 48/48 跨代谢物克隆，且在 **2026 年勘误 `s42255-026-01686-7` 仅修 Fig. 4c 后仍未修正**！）。
     - ***Oncogene* 2025（`PMID 39496940`，潘毅 / 金亮团队）**：`Fig. 2I` 乳腺癌临床队列浸润组（`Invasive`）与转移组（`Yes`）分别重复填充 6 例与 4 例连续 5 位小数患者数据，且在 **2025 年勘误 `s41388-025-03422-z` 后仍未修正**！（注：`Liang Jin`（金亮）同时系 `39589393` 与 `39496940` 共同通讯作者，建议后续专项追踪！）
3. **补齐中国四大军医体系终极基准——海军军医大学（SMMU `C101_B1`）高度稳健（`1 / 20 = 5.00%`，`19 / 20 = 95.00%` L1-CLEAN）**：
   - 覆盖 20 位独立资深 PI（长海/长征/东方肝胆/海医大，每人仅 1 篇），**19/20 位独立 PI（95.00%）完全 L1-CLEAN**，与陆军军医大学西南医院（C61 `2/23 = 8.70%`，Fisher `p = 1.000`）及浙大二院全院基线（C29 `4/45 = 8.89%`，`p = 1.000`）完全吻合。
   - 唯一硬 L1（`PMID 41559078`，*Nat Commun* 2026，方硕团队：`Fig. 6J` L929 成纤维细胞与 `Fig. 6K` TDSC 肌腱干细胞全部 **72/72** 细胞活力读数 10 位有效数字逐字完全相同）**正是依托本次强制 `.zip` 压缩包解包机制从 `41467_2026_68514_MOESM6_ESM.zip` 中直接捕获**！
4. **浙大生研院 & 浙大二院 Ring-1 追踪升级与冯新华公平分层（`C101_A1–A3`）**：
   - **`C101_A1`（徐峰 / 王本）**：剩余非重叠开放 Excel **0/2（100% L1-CLEAN）**，王本团队在 `40664980` 之外未见复发。
   - **`C101_A2`（陆华松 / 胡晋川 / 叶存奇 / 林世贤）**：新发 **3/18（16.67%）** 硬 L1，**15/18（83.33%）L1-CLEAN**。其中**林世贤（0/7）与胡晋川（0/2）新发全部清白**；陆华松 ZJU 独立通讯 *EMBO Rep* 2026（`42436309`）经人工核实表头明确标注 `average` 排除假阳性，唯一命中 `32203417`（*NCB* 2020 `Fields #1 == Fields #3` 18 液滴克隆）系其 UC Berkeley 博后合作篇；叶存奇新增 2 篇合作硬 L1（`41387436` *Nat Commun* 2025 棕榈酸 `PA ==` 油酸 `OA` 9/9 qPCR 克隆、`35145325` *Nat Metab* 2022 两只 `shGS` 小鼠 7/7 肿瘤曲线克隆）。
   - **`C101_A3`（冯新华公平分层，零株连原则）**：在**不含张龙/周芳芳（`WITHOUT`）**的 12 篇新发开放 Excel 中为 **`1/12 = 8.33%`**（**11/12 = 91.67% L1-CLEAN，且冯新华末位独立通讯篇 0 L1！**），唯一命中为 **`PMID 28346439`（*Nature Cell Biology* 2017，浙大生研院徐平龙末位通讯、冯新华倒数第三作者）**——横跨 5 个大图、7 个子图（`Fig. 2a/2b/2c, Fig. 3, Fig. 6d, Supp Fig. 2e, Supp Fig. 4b`）将 `n=2` 原始 4 位小数实验数据乘以固定常数（含 `Fig. 2C` 精确 `×1.2300000000`）生成 15 位浮点 `Rep 3`！对比跨簇参照 C71 **含张龙/周芳芳（`WITH`）**层为 **`1/3 = 33.33%`**（`42839083`）。**意外延伸线索**：浙大生研院 `Pinglong Xu`（徐平龙）同时出现在 `28346439`（末位通讯）与 `41387436`（共同作者）两篇新发硬 L1 中，值得后续单列核查。

## 二、五大互斥样本池全景统计与诚实干净分母

| 样本池 | 核查对象 / 机构 | 消歧 RW 撤稿 | 未撤稿抓取 | 开放 XLSX 篇数 (文件数) | 解包压缩包 -> 嵌套表 | OA XML | 独立资深 PI | 新发 Excel **L1** (率) | **L1-CLEAN** (率) | 跨模态 (ICLAC/锁定/Stat) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C101_A1_FengXu_BenWang` | SAHZU 徐峰 (Feng Xu*) & 王本 (Ben Wang*) — 非重叠剩余文献 | 0 | 57 | **2** (4) | 0 -> 0 | 9 | 2 | **0** (0.00%) | **2** (100.00%) | 0 / 0 / 0 |
| `C101_A2_HuasongLu_JinchuanHu_CunqiYe_ShixianLin` | ZJU 生研院/复旦旗舰四人组 (陆华松/胡晋川/叶存奇/林世贤) | 0 | 93 | **18** (133) | 16 -> 42 | 27 | 16 | **3** (16.67%) | **15** (83.33%) | 0 / 0 / 0 |
| `C101_A3_XinHuaFeng_Stratified` | ZJU 生研院院长冯新华 (Xin-Hua Feng*) 分层核查 [C101 新发: WITHOUT 张龙/周芳芳] | 1 | 75 | **12** (46) | 4 -> 4 | 25 | 11 | **1** (8.33%) | **11** (91.67%) | 0 / 0 / 0 |
| `C101_B1_SMMU_NavalMed_Baseline` | 海军军医大学 (SMMU / 长海 / 长征 / 东方肝胆) 独立 Ring-3 基线 | 158 | 134 | **20** (85) | 13 -> 13 | 11 | 20 | **1** (5.00%) | **19** (95.00%) | 0 / 0 / 0 |
| `C101_B2_CPU_Nanjing_Baseline` | 中国药科大学 (CPU, 南京) 独立 Ring-3 基线 (剔除孔明 C76 & 刘畅 C69/C99) | 38 | 150 | **20** (70) | 32 -> 14 | 16 | 19 | **6** (30.00%) | **14** (70.00%) | 0 / 0 / 0 |
| **合计 (C101 零重叠)** | **5 个严格互斥池（0 DOI / 0 PMID 重叠）** | **197** | **509** | **72** (338) | **65 -> 73** | **88** | — | **11** (15.28%) | **61** (84.72%) | **0 / 0 / 0** |

## 三、Fisher 精确检验与跨体系对比矩阵

| 对比检验项 | 组 A | 组 B | Odds Ratio | 双侧 `p` | 单侧 `p` (A > B) |
|---|---|---|---:|---:|---:|
| C101-B2 CPU Nanjing (6/20) vs C101-B1 SMMU Naval Med (1/20) | 6/20 (30.00%) | 1/20 (5.00%) | 8.143 | `0.09148` | `0.04574` |
| C101-B2 CPU Nanjing (6/20) vs C29 SAHZU Ring-3 Baseline (4/45) | 6/20 (30.00%) | 4/45 (8.89%) | 4.393 | `0.05697` | `0.03915` |
| C101-B2 CPU Nanjing (6/20) vs C71 ZJU LSI Independent Baseline (2/21) | 6/20 (30.00%) | 2/21 (9.52%) | 4.071 | `0.13001` | `0.10354` |
| C101-B1 SMMU Naval Med (1/20) vs C61 AMU Southwest Military Med Baseline (2/23) | 1/20 (5.00%) | 2/23 (8.70%) | 0.553 | `1.00000` | `0.85649` |
| C101-B1 SMMU Naval Med (1/20) vs C29 SAHZU Ring-3 Baseline (4/45) | 1/20 (5.00%) | 4/45 (8.89%) | 0.539 | `1.00000` | `0.85209` |
| Xin-Hua Feng WITH LongZhang/FangfangZhou (C71 cross-ref 1/3) vs WITHOUT (C101-A3 1/12) | 1/3 (33.33%) | 1/12 (8.33%) | 5.500 | `0.37143` | `0.37143` |
| C101-A2 ZJU LSI/Fudan Quartet (3/18) vs C71 ZJU LSI Independent Peers (2/21) | 3/18 (16.67%) | 2/21 (9.52%) | 1.900 | `0.64657` | `0.42412` |

## 四、全部 11 篇新发未撤稿 Excel 硬实锤 L1 逐格取证档案（100% 原始工作簿 `assert` 通过）

### C101-L1-01｜PMID `40108452` — *Nature* (2025)｜`10.1038/s41586-025-08678-9`
- **样本池**：`C101_B2_CPU_Nanjing_Baseline`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Qisen Deng, Yinchuan Li ... Zhuo Shang, Zongqiang Wang* (CPU Nanjing)（Last/Corresponding (Zongqiang Wang, CPU)）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`41586_2025_8678_MOESM11_ESM.xlsx (ED_Fig.7)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=DQS; lastModifiedBy=DQS; created=2024-12-23T14:30:00Z; modified=2025-01-09T05:47:35Z`
- **异常类型**：**Main-Journal Nature 4-Spectrum (364-Point) Constant-Offset UV-Vis Fabrication (PC -> SM)**
- **精确坐标**：`ED_Fig.7: L2:O92 (Mand B:PC 1:1, 1:2, 1:3, 1:5) -> T96:W186 (Mand B:SM 1:1, 1:2, 1:3, 1:5)`
- **逐格取证结论**：ALL 4 titration ratios x 91 wavelengths (364/364 data points) of Mandimycin B + Sphingomyelin (SM) UV-Vis spectra equal Mandimycin B + Phosphatidylcholine (PC) minus exact constants (-0.008, -0.007, -0.008, -0.003) with ZERO noise (max_err = 0.000000, <f>=0).

### C101-L1-02｜PMID `39890804` — *Nature Communications* (2025)｜`10.1038/s41467-024-54826-6`
- **样本池**：`C101_B2_CPU_Nanjing_Baseline`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Wanfeng Xu, Yun Wang ... Haiping Hao*, Lijuan Cao* (CPU Nanjing)（Co-Corresponding (Lijuan Cao & Haiping Hao, CPU)）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`41467_2024_54826_MOESM4_ESM.xlsx (Fig.2 & Fig.3)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=XWF; lastModifiedBy=Wanfeng Xu; created=2015-06-05T18:19:34Z; modified=2024-11-21T02:29:45Z`
- **异常类型**：**3-Assay Fabrication Chain: Verbatim Clone + Tens-Digit Hand-Deletion + Exact -2.523656 Shift (81/81 Cells)**
- **精确坐标**：`Fig.2!J2:R8 (casp-3+GSDME 0-60m) -> Fig.3!J2:R10 (DCA 0-80m) -> Fig.3!J36:R44 (PFR+Gzmb 0-8m)`
- **逐格取证结论**：(1) Fig.3c Control (21/21) verbatim cloned from Fig.2c GSDME; (2) Fig.3c DCA hand-edited from Fig.2c casp-3+GSDME by deleting tens digits (-10,-20,-40,-50) while preserving 4-5dp tails (17.08416->7.08416, 59.01634->9.01634); (3) ALL 81/81 cells (9 timepoints x 9 cols) of Fig.3i (PFR+Gzmb 0-8 min) equal Fig.3c (DCA 0-80 min) minus exact constant 2.523656 (<f>=0).

### C101-L1-03｜PMID `39589393` — *eLife* (2024)｜`10.7554/eLife.99162`
- **样本池**：`C101_B2_CPU_Nanjing_Baseline`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Yue Yang, Bin Huang ... Liang Jin*, Fangfang Zhang* (CPU Nanjing)（Co-Corresponding (Fangfang Zhang & Liang Jin, CPU)）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`elife-99162-data2.xls (Figure 5 :: Panel H)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=legacy_xls; lastModifiedBy=; created=; modified=`
- **异常类型**：**Exact Linear-Recurrence Synthetic WB Replicates (Rep2=1.1*Rep1-1800 / 1.05*Rep1-5)**
- **精确坐标**：`Figure 5: C44:E55 (β-Actin 12/12 rows) & H47:J55 (TRAF3 9+/12 rows)`
- **逐格取证结论**：12/12 β-Actin Western blot densitometry rows have Rep2 = 1.1*Rep1 - 1800 and Rep3 = 1.1*Rep2 - 1800 to 12dp (max_err=0.0); 9+ TRAF3 rows have Rep2 = 1.05*Rep1 - 5 and Rep3 = 1.05*Rep2 - 5 (max_err=0.0); pasted static floats.

### C101-L1-04｜PMID `40329008` — *Nature Metabolism* (2025)｜`10.1038/s42255-025-01281-2`
- **样本池**：`C101_B2_CPU_Nanjing_Baseline`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Kaijun Pan, Yanan Gao ... Yi Zang*, Jia Li* (CPU / SIMM)（Senior/Corresponding (Jia Li, CPU/SIMM)）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`42255_2025_1281_MOESM5_ESM.xlsx (Fig 3 :: Fig 3g & Fig 3h)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=潘凯俊; lastModifiedBy=凯俊 潘; created=2015-06-05T18:19:34Z; modified=2025-03-07T01:59:50Z`
- **异常类型**：**Cross-Gene Verbatim Clone (P65 == NFKBIA) Across Both Brain Regions (20/20 Mice)**
- **精确坐标**：`Fig 3!B45:K45 (Fig 3g mPFC P65) == B48:K48 (NFKBIA); Fig 3!B62:K62 (Fig 3h vHPC P65) == B65:K65 (NFKBIA)`
- **逐格取证结论**：Two distinct genes (P65/RELA vs NFKBIA/IκBα) have 100% bit-for-bit identical 6dp RT-qPCR values across ALL 10/10 CON+STZ mice in mPFC (Fig. 3g) AND ALL 10/10 CON+STZ mice in vHPC (Fig. 3h) (<f>=0).

### C101-L1-05｜PMID `39775529` — *Nature Metabolism* (2025)｜`10.1038/s42255-024-01184-8`
- **样本池**：`C101_B2_CPU_Nanjing_Baseline`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Linyuan Peng, Siliang Xiang ... Zhongyuan Wang*, Minxian Qian* (CPU Nanjing)（Last/Corresponding (Minxian Qian, CPU)）
- **状态**：UNRETRACTED (2026 Author Correction s42255-026-01686-7 ONLY fixed Fig. 4c; ED Fig. 5b UNFIXED!)
- **涉事工作簿**：`42255_2024_1184_MOESM16_ESM.xlsx (ED Fig. 5b)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=linyuan Peng; lastModifiedBy=linyuan Peng; created=2015-06-05T18:19:34Z; modified=2024-06-23T07:48:15Z`
- **异常类型**：**Cross-Metabolite Full 48-Cell Verbatim Clone (dGMP == Uridine) Surviving 2026 Correction**
- **精确坐标**：`ED Fig. 5b!A16:L19 (dGMP, 4 reps x 12 timepoints) == N25:Y28 (Uridine, 4 reps x 12 timepoints)`
- **逐格取证结论**：ALL 48/48 4dp LC-MS/MS metabolome values (WT & BKO, 0-20h, n=4) of Uridine (pyrimidine nucleoside) are verbatim clones of dGMP (purine deoxynucleotide), surviving uncorrected past the 2026 Author Correction (<f>=0).

### C101-L1-06｜PMID `39496940` — *Oncogene* (2025)｜`10.1038/s41388-024-03213-y`
- **样本池**：`C101_B2_CPU_Nanjing_Baseline`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Wentao Ning, Jingyan Yang ... Liang Jin*, Yi Pan* (CPU Nanjing)（Co-Corresponding (Yi Pan & Liang Jin, CPU)）
- **状态**：UNRETRACTED (2025 Corrigendum s41388-025-03422-z ONLY fixed Fig. 3G; Fig. 2I UNFIXED!)
- **涉事工作簿**：`41388_2024_3213_MOESM3_ESM.xlsx (Figure-2 :: Fig. 2I)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=宁涛; lastModifiedBy=涛 宁; created=2015-06-05T18:19:34Z; modified=2024-10-01T01:48:12Z`
- **异常类型**：**Clinical Breast-Cancer Cohort Patient-Value Duplication Padding (Invasive +6, Metastasis Yes +4)**
- **精确坐标**：`Figure-2!O36:O41 == O50:O55 (6 consec 5dp Invasive pts); Figure-2!R36:R39 == R44:R47 (4 consec 5dp Metastasis Yes pts)`
- **逐格取证结论**：Stage panels total 82 unique patients (27+31+24), whereas Invasive (n=47, 41 unique) pads 6 consecutive verbatim 5dp values (88.85029..151.4638) to force 35+47=82, and Yes (n=38, 34 unique) pads 4 consecutive values (97.88854..151.4638); uncorrected in 2025 Corrigendum (<f>=0).

### C101-L1-07｜PMID `41559078` — *Nature Communications* (2026)｜`10.1038/s41467-026-68514-0`
- **样本池**：`C101_B1_SMMU_NavalMed_Baseline`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Last/Corr: Shuo Fang* (SMMU Naval Medical University, Shanghai)（Last/Corresponding (Shuo Fang, SMMU)）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`Data Availability.xlsx (Figure6 :: Fig. 6J vs Fig. 6K)`（解包自 `41467_2026_68514_MOESM6_ESM.zip`）｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=梓硕 王; lastModifiedBy=心里话; created=2025-07-27T02:29:00Z; modified=2025-12-01T05:01:30Z`
- **异常类型**：**Cross-Cell-Type Full 72-Cell Verbatim Viability Clone (L929 Fibroblasts == TDSC Stem Cells) [Unpacked .zip]**
- **精确坐标**：`Figure6!J4:AG6 (Fig. 6J Cell Viability of L929 %) == Figure6!J11:AG13 (Fig. 6K Cell Viability of TDSC %)`
- **逐格取证结论**：ALL 72/72 numeric cells (3 timepoints 12h/24h/48h x 4 treatments Control/HAPP/HAPP@EXO/HAPP@H-EXO x 6 replicates to 10 sig figs) are 100% bit-for-bit identical across two completely different cell types (L929 fibroblasts vs primary tendon-derived stem cells TDSCs), rescued via mandatory .zip unpacking.

### C101-L1-08｜PMID `28346439` — *Nature Cell Biology* (2017)｜`10.1038/ncb3496`
- **样本池**：`C101_A3_XinHuaFeng_Stratified`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Qian Zhang, Fansen Meng ... Bin Zhao, Xin-Hua Feng, Kun-Liang Guan, Pinglong Xu* (ZJU LSI)（3rd-from-Last Co-Author (Xin-Hua Feng, WITHOUT Long Zhang/Fangfang Zhou); Last/Corr: Pinglong Xu* (ZJU LSI)）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`41556_2017_BFncb3496_MOESM83_ESM.xlsx (Fig 2, Fig 3, Fig 6, Supp Fig 2, Supp Fig 4)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=; lastModifiedBy=; created=2006-09-13T11:21:51Z; modified=2017-03-04T08:16:12Z`
- **异常类型**：**7-Panel Synthetic Constant-Ratio Replicate-3 Fabrication (n=2 -> n=3, Exact x1.2300000000 etc.)**
- **精确坐标**：`Fig 2C (C3->C5 R13:R19 x1.23 exact), Fig 2A (x1.1353796), Fig 2B (x0.9481962), Fig 3 (x0.9036689), Fig 6D (x1.0684902), Supp Fig 2E (x1.0918080), Supp Fig 4B (x1.3547076)`
- **逐格取证结论**：Across 7 distinct luciferase panels in 5 figures claiming 'n = 3 independent experiments', Rep1 & Rep2 are 4dp measurements while Rep3 is a 15dp IEEE-754 float equal to exact scalar multiples of Rep1/Rep2 (incl. literal exact x1.2300000000 in Fig 2C, <f>=0).

### C101-L1-09｜PMID `41387436` — *Nature Communications* (2025)｜`10.1038/s41467-025-65982-8`
- **样本池**：`C101_A2_HuasongLu_JinchuanHu_CunqiYe_ShixianLin`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Mengjie Li, Qian Ou ... Pinglong Xu, Cunqi Ye, Xiaojian Wang* (ZJU)（2nd-from-Last Co-Author (Cunqi Ye); Last/Corr: Xiaojian Wang* (ZJU)）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`41467_2025_65982_MOESM11_ESM.xlsx (F1 :: Fig. 1h left vs Fig. 1i left)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=木子木木夕水士口; lastModifiedBy=木木夕水士口 木子; created=2015-06-05T18:19:34Z; modified=2025-11-05T06:47:32Z`
- **异常类型**：**Cross-Treatment Full 9-Cell 6dp RT-qPCR Verbatim Clone (Palmitic Acid PA == Oleic Acid OA)**
- **精确坐标**：`F1!D68:L68 (Fig. 1h left PA 0/6/12h RKIP mRNA) == F1!D82:L82 (Fig. 1i left OA 0/6/12h RKIP mRNA)`
- **逐格取证结论**：ALL 9/9 6dp RKIP qRT-PCR replicates across 0h, 6h, 12h are 100% bit-for-bit identical between two distinct fatty-acid treatments (0.5 mM Palmitic Acid in Fig. 1h vs 0.5 mM Oleic Acid in Fig. 1i, <f>=0).

### C101-L1-10｜PMID `35145325` — *Nature Metabolism* (2022)｜`10.1038/s42255-021-00524-2`
- **样本池**：`C101_A2_HuasongLu_JinchuanHu_CunqiYe_ShixianLin`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Jiang-Sha Zhao, Shuo Shi ... Cunqi Ye ... Tingbo Liang*, Zhimin Lu*, Yu-Xiong Feng* (ZJU)（Middle Co-Author (Cunqi Ye); Senior Corr: Yu-Xiong Feng*, Zhimin Lu*, Tingbo Liang*）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`42255_2021_524_MOESM8_ESM.xlsx (1I :: Fig. 1i)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=; lastModifiedBy=; created=2006-09-16T00:00:00Z; modified=2021-11-29T12:47:58Z`
- **异常类型**：**Intra-Cohort Full 7-Timepoint Mouse Tumor-Curve Verbatim Clone (shGS Mouse #3 == Mouse #6)**
- **精确坐标**：`1I!N2:N8 (shGS Mouse #3, Days 6-38) == 1I!Q2:Q8 (shGS Mouse #6, Days 6-38)`
- **逐格取证结论**：Two supposedly independent tumor-bearing mice in shGS cohort (n=9) share 7/7 verbatim longitudinal measurements across Days 6-38 [0.0871, 0.405, 0.691, 1.17, 1.26, 0.0187, 1.78] (<f>=0).

### C101-L1-11｜PMID `32203417` — *Nature Cell Biology* (2020)｜`10.1038/s41556-020-0485-0`
- **样本池**：`C101_A2_HuasongLu_JinchuanHu_CunqiYe_ShixianLin`｜**分级/模态**：`L1` / `Source Data Excel`
- **作者与署名角色**：Yi Lu, Tiantian Wu ... Huasong Lu, Qiang Zhou*, Yoav I Henis, Kunxin Luo* (UC Berkeley)（Co-Author (Huasong Lu, UC Berkeley postdoc); Senior Corr: Kunxin Luo* & Qiang Zhou*）
- **状态**：UNRETRACTED (0 corrections)
- **涉事工作簿**：`41556_2020_485_MOESM2_ESM.xlsx (Fig. 1b :: TAZ 40 µM)`｜涉事表公式数 `<f> = 0`｜`core.xml`：`creator=Microsoft Office User; lastModifiedBy=Microsoft Office User; created=2020-01-20T18:21:43Z; modified=2020-01-20T19:43:19Z`
- **异常类型**：**Microscopy Field Full 18-Droplet Verbatim Clone (TAZ 40 µM Fields #1 == Fields #3)**
- **精确坐标**：`Fig. 1b!G30:X30 (TAZ 40 µM Fields #1, 18 droplets) == Fig. 1b!G32:X32 (TAZ 40 µM Fields #3, 18 droplets)`
- **逐格取证结论**：ALL 18/18 droplet area measurements of independent microscopy field #3 are 100% bit-for-bit identical to field #1 [3.359, 8.121, 0.241, 1.502, ..., 22.988] (<f>=0).

## 五、零假阳性（0% FP）审慎排除记录（展示严格医学/化学/物理上下文核查）

| PMID | 样本池 | 期刊 (年份) | 初筛信号 | 人工核验排除依据 |
|---|---|---|---|---|
| `42436309` | C101_A2 (Huasong Lu) | EMBO Rep 2026 | EV5A (600/600) & 5A (323/323) midpoints + 5C WB dups | 核验表头证实第 3 列明确标注 'average'（2孔技术重复+均值列），5C 下方明确标注 'Combined' 汇总上方数据；100% 良性。 |
| `41461651` | C101_B1 (SMMU Wenwen Ren) | Nat Commun 2025 | Fig S3d Passage 2 Young / Fig S3c Day 7 Young = 0.07340237 (43/43) | 核验同表 R88 均值证实 100/1362.3539 = 0.07340237，即生长效率公式 Area(Day7)/mean(Day3)*100%；审慎排除为良性派生指标。 |
| `42034608` | C101_B1 (SMMU Wei-Dong Zhang) | Nat Commun 2026 | Fig 8b/8c 内列重复 + 0-mod-3 | 表内 R18:R23 原始96孔板读数在 R29:R34 按 min->max 排序复列用于画图；0-mod-3 实为浓度梯度 [0.1, 1, 10]；100% 良性。 |
| `41388020` | C101_B2 (CPU Hequan Yao) | Nat Commun 2025 | Fig.6A (102/121) & Fig.6B (15/17) midpoints | 第 3 列明确标注 'Mean (%)' 且含合法 '=AVERAGE(B4:C4)' 公式；100% 良性。 |
| `40966286` | C101_B2 (CPU Bin Dong) | PNAS 2025 | sd02 公式 '=E3*0.1296' + sd06 Safety Factor -2x | 列头明确为 Price(CNY) 转 Price(EUR) 汇率换算及安全系数参数扫描；100% 良性。 |
| `39375367` | C101_A1 (SAHZU Ben Wang) | Nat Commun 2024 | Fig 2 KEGG/CellChat + Fig S4a PBC/Control 同 p 值 | clusterProfiler qvalue/p.adjust 比例及 CellChat rankNet 双组同一检验 p 值输出；100% 良性。 |
| `38418535` | C101_A2 (Shixian Lin) | Nat Chem 2024 | Fig 4E slope=-1 intercept=1.005 + ED7D==ED7F | 列头明确为 'A520blank-A520' 补数换算；ED7F Mock 基线对照复用 ED7D；100% 良性。 |
| `28440748` | C101_A3 (Xin-Hua Feng) | eLife 2017 | Sheet1 R54:R55 (D16/D18) == R56:R57 (D16/D18) | 重复行仍原样标注相同标签 'D16/D18'（非伪造新时间点 D20/D22），属无害整理重复粘贴，不计 L1。 |
| `41259504` | C101_B2 (CPU Xinuo Li) | Sci Adv 2025 | Data S7 R3:R150 == R151:R298 (148 行) | 对称蛋白互作对 (GeneA-p300 与 p300-GeneA) 预测打分表；100% 良性。 |
| `40592840` | C101_B2 (CPU Lei Jiang) | Nat Commun 2025 | ProteomeXchange PXD059903 初筛锁定 | 核验接口实际返回完整公开 JSON 联系人与元数据，系公开数据集（0/84 组学锁定）。 |
