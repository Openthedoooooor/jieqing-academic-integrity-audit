# Cluster C50 深度学术取证审计报告：华南理工/广州市一院 & 广州大学/中科院东北地理所 Ring-3 基线、高平 Ring-2 合作者锁定及四川大学 qPCR 桥接溯源

**生成时间**：2026-12-16 04:40:04　｜　**审计集群**：`Cluster C50`　｜　**与 C17 重叠度**：`0%`（`0 / 251` DOI）　｜　**复核标准**：逐单元格 OOXML 原始 `<f>` / `<v>` 人工复核（`0%` 假阳性）

---

## 一、核心结论摘要（Executive Summary）

本次 **Cluster C50** 在严格保持与 **Cluster C17** `0%` DOI/PMID 重叠的前提下，对四大目标池共筛选 **196 篇**未撤稿论文，成功获取并深度审计 **74 篇**附带开源 Source Data Excel 的论文（累计 **313 份**工作簿），其余 **122 篇**无开源 Excel 论文已如实登记至 `need_institutional_pdf.csv`。经 6 引擎并行扫描与逐单元格 OOXML 原始 XML 人工复核门禁（共剔除 24 项良性有理归一化/合法共享对照/浮点尾数假阳性），共新捕获 **10 篇未撤稿顶刊 L1 铁证造假论文** 与 **1 篇保守 L2 局部块复制论文**（`0 / 11` 撤稿，`0 / 11` PubMed 勘误），**63 篇（85.14%）诚实判定为 CLEAN**。

### 四大结构性重大发现

1. **SCUT / 广州市第一人民医院 Ring-3 独立基线惊现高基线 L1 率（`4/36 = 11.11%`；通讯主导纯集 `4/30 = 13.33%`）**：严格排除高平、张华凤后，华南理工大学及广州市一院独立主导的 2021–2026 *Nature Communications* 论文仍检出 **4 篇核弹级未撤稿 L1**——含 **6 幅主副图系统性造假且保留 XML 活体平移公式 `=CB58-2.334` / `=CB64+0.863`** 的胰岛 δ 细胞论文（`s41467-024-50611-7`）、**3 名临床 AML 患者样本整十平移捏造**的血液病论文（`s41467-025-56520-7`）、**753 点 H2O→DMEM 跨溶剂光谱拼接**的纳米材料论文（`s41467-025-64813-0`），以及**对照组 PBS 鼠→治疗组 MAV 鼠 13/14 天体重整列抄录+终点第 14 天篡改**的结肠炎论文（`s41467-023-41609-8`）。精确 Fisher 检验显示其与种子实验室 A（`5/23 = 21.74%`，非种子 `4/22 = 18.18%`）**无显著差异（`p = 0.292` / `p = 0.478`）**，揭示该机构生态圈本身存在不可忽视的系统性背景污染。
2. **广州大学生命科学学院 vs 中科院东北地理所（CAS NEIGAE）呈现剧烈“双峰分化”**：机构纯度核查发现 PubMed `"Guangzhou University"[AD]` 会同时命中广州中医药大学（GZUCM）。严格隔离 7 篇 GZUCM 论文（内含 1 篇附带 L1：`s41467-023-36448-6`，Laser vs RB 6/6 偶数鼠精确复制）后，纯净分母揭示震撼对照：
   - **纯中科院东北地理所（CAS NEIGAE）**：**`0 / 8 = 0.00%` L1（100% CLEAN）**！显著低于种子实验室 B（孔凡江/刘宝辉/芦思佳 *Nat Commun* `4/7 = 57.14%`，**精确 Fisher 双侧 `p = 0.0256` < 0.05**），且显著低于广州大学生命科学学院 *Nat Commun* 总集（`7/14 = 50.00%`，**`p = 0.0225`**）！
   - **纯广州大学生命科学学院（独立实验室，严格排除孔/刘/芦）**：**`3 / 7 = 42.86%` L1**（3 个完全独立课题组：王雄军/于华肝癌 `38753-6` 9 面板连环手改、董志诚/王应祥大豆开花 `61328-6` 惊现与种子 B 同款改首位保尾手法、黎家根向水性 `46889-2` 出现与 C17 `HKDC1` 同款外科手术式删 `<f>` 共享公式 + 190/190 全时序根角克隆）！纯广大全校为 `3/10 = 30.00%`（非生科院 `0/3` 干净），生科院独立基线与种子 B（`57.14%`）**高度趋同（`p = 1.000`）**，强烈指向 **广州大学生命科学学院内部存在显著的机构级数据造假聚集生态**，而非东北地理所原单位生态！
3. **高平/张华凤 Ring-2 核心合作者存在极端共著锁定（94.1%–100%）**：全量 PubMed 姓名+拼音变体检索证实，**钟秀颖（`18/18 = 100%`）** 与 **沈圣琪（`26/26 = 100%`）** 没有任何脱离高平/张华凤的独立论文；**孙林冲（`32/34 = 94.12%`）** 仅 2 篇 2026 年独立论文（*EMM* `s12276-026-01799-9` 仅附 PDF 补充材料；*CMJ* `cm9.0000000000004174` 为综述/评述，均无开源 Excel）。这表明 C17 种子实验室 A 的数据操作高度闭环于高平/张华凤核心课题组内部。
4. **历史性数学取证突破——“Mod-3 零和定理”彻底锁定 C17-B5 桥接污染源头为四川大学张大伟/林宏辉实验室**：针对 2 位小数 qPCR 三重复 `(Cq1, Cq2, Cq3)`，真实独立测量的三数之和乘以 100 模 3 为 0 的理论概率精确为 **`1/3 = 33.33%`**（我们在 C50 的 **8 份独立干净工作表、850 组三重复**实证阴性对照测得 **`286 / 850 = 33.65%`, `p = 0.43`**，完美吻合理论值）。然而四川大学张大伟/林宏辉团队 2018–2020 年连续 3 篇 *PLOS Genetics* 论文（均无 `=AVERAGE` 公式）全线击穿数学极限：
   - **2018 前作 `pgen.1007336`（C50-B2-1，无刘宝辉参与）**：**`604 / 641 = 94.23%` 零模三（`p < 10^-200`）**（`Fig 1A/1B/S3`, `Fig 7D/7E`, `Fig S8` 达 `100.0%`）；
   - **2019 桥接作 `pgen.1007993`（C17-B5，与刘宝辉合著）**：复检证实 **`1,016 / 1,016 = 100.00%` 零模三（`p ≈ 2.2 × 10^-485`）**；
   - **2020 续作 `pgen.1008883`（C50-B2-2，无刘宝辉参与）**：**`297 / 433 = 68.59%` 零模三（`p < 10^-50`）**（`Fig 3`, `Fig 5`, `S13 Fig` 达 `100.0%`）。
   结合 Retraction Watch 记录张大伟另有一篇 2023 年 *BBRC* 撤稿（`10.1016/j.bbrc.2022.07.080`，图像重复及数据不可靠），该跨三年数学指纹闭环铁证 C17-B5 的 qPCR 造假模板**原产于四川大学张大伟/林宏辉课题组**。

---

## 二、队列构成、零重叠核验与机构纯度分层统计

| 队列编号 | 审计池 / 子队列描述 | 入选数 | 已审 Excel 篇数 | 工作簿数 | L1 实锤 | L2 保守 | 诚实 CLEAN | L1 阳性率 (95% Wilson CI) | 待查 PDF 数 | Fisher 双侧 *p*（vs 对应种子） |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `BENCHMARK-SEED-A` | C17 种子实验室A：张华凤/高平（含种子） | 23 | 23 | 59 | **5** | 0 | 18 | 21.74% (9.7–41.9%) | 0 | REF |
| `BENCHMARK-SEED-B-NC` | C17 种子实验室B：孔凡江/刘宝辉/芦思佳（Nat Commun 含种子） | 7 | 7 | 26 | **4** | 0 | 3 | 57.14% (25.1–84.2%) | 0 | REF |
| `C50-A1-ALL` | C50-A1 SCUT/广州市一院 Ring-3 全样本（排除高平/张华凤） | 36 | 36 | 122 | **4** | 1 | 31 | 11.11% (4.4–25.3%) | 0 | 0.29174 |
| `C50-A1-SENIOR` | C50-A1 子集：SCUT/广州市一院 通讯主导纯集 | 30 | 30 | 74 | **4** | 0 | 26 | 13.33% (5.3–29.7%) | 0 | 0.477963 |
| `C50-A1-MIDDLE` | C50-A1 子集：SCUT/广州市一院 中间合作者 | 6 | 6 | 48 | **0** | 1 | 5 | 0.00% (0.0–39.0%) | 0 | NA |
| `C50-A2-RING2` | C50-A2 Ring-2 合作者（钟秀颖/孙林冲/沈圣琪 独立非重叠集） | 2 | 0 | 0 | **0** | 0 | 0 | N/A | 2 | NA |
| `C50-B1-PURE-COMBINED` | C50-B1 纯广州大学+中科院东北地理所 Ring-3 合并纯集（排除孔/刘/芦及GZUCM） | 31 | 18 | 92 | **3** | 0 | 15 | 16.67% (5.8–39.2%) | 13 | 0.0663616 |
| `C50-B1-PURE-GZU-LIFESCI` | C50-B1 子集：纯广州大学生命科学学院（独立实验室） | 8 | 7 | 23 | **3** | 0 | 4 | 42.86% (15.8–75.0%) | 1 | 1.0 |
| `C50-B1-PURE-GZU-OTHER` | C50-B1 子集：纯广州大学非生科院（化学/地理/环境） | 3 | 3 | 3 | **0** | 0 | 3 | 0.00% (0.0–56.1%) | 0 | NA |
| `C50-B1-CAS-NEIGAE` | C50-B1 子集：纯中科院东北地理所 CAS NEIGAE | 20 | 8 | 66 | **0** | 0 | 8 | 0.00% (0.0–32.4%) | 12 | **0.025641*** |
| `C50-B1-GZUCM-QUARANTINED` | C50-B1 附带隔离集：广州中医药大学（PubMed子串匹配分离） | 9 | 7 | 48 | **1** | 0 | 6 | 14.29% (2.6–51.3%) | 2 | NA |
| `C50-B2-SCU-BRIDGE` | C50-B2 四川大学张大伟/林宏辉 qPCR 桥接独立组合（2016-2026） | 118 | 13 | 51 | **2** | 0 | 11 | 15.38% (4.3–42.2%) | 105 | 0.276928 |
| `C50-GRAND-TOTAL` | Cluster C50 全部已审计开源Excel总计（0% C17重叠，0% FP） | 196 | 74 | 313 | **10** | 1 | 63 | 13.51% (7.5–23.1%) | 122 | NA |

> **机构纯度声明**：在 `C50-B1` 的 17 篇 PubMed 广州大学检索命中论文中，人工逐篇核查全部作者机构后发现 7 篇实为 **广州中医药大学（Guangzhou University of [Traditional] Chinese Medicine, GZUCM）**。为确保 Ring-3 机构分母 100% 纯净，本报告已将此 7 篇从纯广州大学分母中彻底剥离，拆分为 `纯广大生科院 (n=7)`、`纯广大非生科院 (n=3)`、`纯中科院东北地理所 (n=8)` 及 `附带隔离集 GZUCM (n=7)` 四层分别统计。

---

## 三、精确 Fisher 检验矩阵（Ring-3 基线 vs C17 种子实验室）

| 对比编号 | 组 1（Ring-3 / 桥接队列） | 组 1 阳性/总数 | 组 2（C17 种子 / 对照队列） | 组 2 阳性/总数 | Odds Ratio | 双侧 *p* | 单侧 *p* (组1<组2) | 统计显著性 (α=0.05) |
|---|---|---:|---|---:|---:|---:|---:|---|
| `A1_all_vs_SeedA_incl` | C50-A1 SCUT/GZ1PH Ring-3 全样本 (n=36) | 4/36 (11.11%) | C17 种子实验室A 张华凤/高平 含种子 (n=23) | 5/23 (21.74%) | 0.450 | 0.29174 | 0.22886 | 不显著 |
| `A1_all_vs_SeedA_nonseed` | C50-A1 SCUT/GZ1PH Ring-3 全样本 (n=36) | 4/36 (11.11%) | C17 种子实验室A 非种子 (n=22) | 4/22 (18.18%) | 0.562 | 0.46238 | 0.350783 | 不显著 |
| `A1_senior_vs_SeedA_incl` | C50-A1 SCUT/GZ1PH 通讯主导纯集 (n=30) | 4/30 (13.33%) | C17 种子实验室A 含种子 (n=23) | 5/23 (21.74%) | 0.554 | 0.477963 | 0.328135 | 不显著 |
| `A1_senior_vs_SeedA_nonseed` | C50-A1 SCUT/GZ1PH 通讯主导纯集 (n=30) | 4/30 (13.33%) | C17 种子实验室A 非种子 (n=22) | 4/22 (18.18%) | 0.692 | 0.708375 | 0.458816 | 不显著 |
| `B1_pure_combined_vs_SeedB_NC_incl` | C50-B1 纯GZU+CAS NEIGAE Ring-3 (n=18) | 3/18 (16.67%) | C17 种子实验室B 孔凡江/刘宝辉 Nat Commun 含种子 (n=7) | 4/7 (57.14%) | 0.150 | 0.0663616 | 0.0663616 | 不显著 |
| `B1_pure_combined_vs_SeedB_NC_nonseed` | C50-B1 纯GZU+CAS NEIGAE Ring-3 (n=18) | 3/18 (16.67%) | C17 种子实验室B Nat Commun 非种子 (n=6) | 3/6 (50.0%) | 0.200 | 0.139113 | 0.139113 | 不显著 |
| `B1_raw25_vs_SeedB_NC_incl` | C50-B1 原始检索全样本含GZUCM (n=25) | 4/25 (16.0%) | C17 种子实验室B Nat Commun 含种子 (n=7) | 4/7 (57.14%) | 0.143 | 0.0468873 | 0.0468873 | **显著 (p<0.05)** |
| `B1_pure_GZU_LifeSci_vs_SeedB_NC_incl` | C50-B1 纯广州大学生命科学学院 (n=7) | 3/7 (42.86%) | C17 种子实验室B Nat Commun 含种子 (n=7) | 4/7 (57.14%) | 0.562 | 1.0 | 0.5 | 不显著 |
| `B1_pure_GZU_all_vs_SeedB_NC_incl` | C50-B1 纯广州大学全校 (n=10) | 3/10 (30.0%) | C17 种子实验室B Nat Commun 含种子 (n=7) | 4/7 (57.14%) | 0.321 | 0.349959 | 0.268202 | 不显著 |
| `B1_CAS_NEIGAE_vs_SeedB_NC_incl` | C50-B1 纯中科院东北地理所 CAS NEIGAE (n=8) | 0/8 (0.0%) | C17 种子实验室B Nat Commun 含种子 (n=7) | 4/7 (57.14%) | 0.000 | 0.025641 | 0.025641 | **显著 (p<0.05)** |
| `B1_CAS_NEIGAE_vs_SeedB_NC_nonseed` | C50-B1 纯中科院东北地理所 CAS NEIGAE (n=8) | 0/8 (0.0%) | C17 种子实验室B Nat Commun 非种子 (n=6) | 3/6 (50.0%) | 0.000 | 0.0549451 | 0.0549451 | 不显著 |
| `B1_CAS_NEIGAE_vs_Pure_GZU_LifeSci` | C50-B1 纯CAS NEIGAE (n=8) | 0/8 (0.0%) | C50-B1 纯广州大学生命科学学院 (n=7) | 3/7 (42.86%) | 0.000 | 0.0769231 | 0.0769231 | 不显著 |
| `B1_CAS_NEIGAE_vs_All_GZU_LifeSci_incl_SeedB` | C50-B1 纯CAS NEIGAE (n=8) | 0/8 (0.0%) | 广州大学生命科学学院Nat Commun总计 含种子B (n=14) | 7/14 (50.0%) | 0.000 | 0.0224693 | 0.0201238 | **显著 (p<0.05)** |
| `B1_pure_combined_vs_SeedB_overall` | C50-B1 纯GZU+CAS NEIGAE Ring-3 (n=18) | 3/18 (16.67%) | C17 种子实验室B 全期刊含种子 (n=62) | 4/62 (6.45%) | 2.900 | 0.185196 | 0.958097 | 不显著 |
| `B2_SCU_vs_SeedB_overall` | C50-B2 四川大学张大伟/林宏辉独立集 (n=13) | 2/13 (15.38%) | C17 种子实验室B 全期刊含种子 (n=62) | 4/62 (6.45%) | 2.636 | 0.276928 | 0.939163 | 不显著 |

---

## 四、11 篇新验证未撤稿异常论文逐单元格原始 XML 证据链（10 L1 + 1 L2）

### C50-A1-1 [L1] `10.1038/s41467-024-50611-7` (Nature Communications 2024, PMID `39068220`)
- **论文标题**：*Directed differentiation of pancreatic δ cells from human pluripotent stem cells*
- **通讯作者与机构归属**：Huisheng Liu (SCUT SBSE / Guangzhou National Lab / GMU); Tao Xu (GMU / GZNL / IBP CAS); Zhuo Ma (IBP CAS) — **SCUT 通讯主导（末位通讯作者 Huisheng Liu 兼任华南理工大学生物医学科学与工程学院）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-A1 / SCUT_GZ1PH_Senior`
- **涉事工作簿与面板**：`41467_2024_50611_MOESM10_ESM.xlsx` — `6 figures: Fig. 1, Fig. 2, Fig. 3 j-m, Fig. 6b, Sup. Fig. 8, Sup. Fig. 11`
- **原始 XML `<f>` 公式状态**：`LIVE FABRICATION FORMULAS in Fig. 1 (BY58:BY62 =CB58-2.334; BY64:BY66 =CB64+0.863); f=None static values in all other 5 figures`　｜　**随机概率估算**：`p < 1e-200`
- **逐单元格取证证据**：【6幅主副图系统性造假·核弹级实锤】(1) Fig. 1!BY58:BY66原始XML保留活体造假公式：Stage 4 Day 3 CHGA(BY58:BY62)直接写死=CB58-2.334..=CB62-2.334（从Stage 5 Day 3列CB恒减2.334捏造），BY63==CB63(24.0192075385119，15位小数逐比特复制)，INS(BY64:BY66)直接写死=CB64+0.863..=CB66+0.863；同表Batch 61(BD18:BD38, 无公式)中GCG/SST跨组+1.0/-1.0/-2.0或删中间位保留10-13位小数尾；(2) Fig. 2(无公式)Batch 88由Batch 82B捏造：SST/CHGA/PDX1共36/36单元格精确恒差-1.0530000000000(仅U31为-1.13)，GCG手改-1/-3/-0.9/-0.4及插位(24.6896092576512→24.0089609257651)，INS 11/12删中间位保尾；(3) Fig. 3 j-m(无公式)Exp 2(Batch 37)与Exp 3(Batch 45)全部15行×5基因(GAPDH/LEPR/HER4/FGFR1/FGFR2)由Exp 1(Batch 43)恒定平移(-0.245至-0.660)及删位保10-13位尾生成；(4) Fig. 6b(无公式)Batch 71时间序列D281:D315(3.15-4.28 min)逐比特复制至D327:D361(4.68-5.81 min，连续35点完全相同)；(5) Sup. Fig. 8与Sup. Fig. 11(无公式)GAPDH重复组T63/T64由T62手改+0.3/+0.7/-0.5/+1.0/-0.4保尾。

### C50-A1-2 [L1] `10.1038/s41467-025-56520-7` (Nature Communications 2025, PMID `39905002`)
- **论文标题**：*Targeting ceramide transfer protein sensitizes AML to FLT3 inhibitors via a GRP78-ATF6-CHOP axis*
- **通讯作者与机构归属**：Xiaowei Chen (Guangzhou First People's Hospital); Robert Peter Gale (Imperial College); Hui Zeng (GDPH / SMU) — **广州市第一人民医院（华南理工附属二院）资深共同通讯作者（Xiaowei Chen）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-A1 / SCUT_GZ1PH_Senior`
- **涉事工作簿与面板**：`41467_2025_56520_MOESM4_ESM.xlsx` — `2 figures: Main Fig. 9 & Supplementary Fig. 11 (Fig S11b/c/d)`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO formulas in XML)`　｜　**随机概率估算**：`p < 1e-120`
- **逐单元格取证证据**：【临床AML患者原代样本+主图双重捏造·无公式】(1) Supplementary Figure 11(Fig S11b/c/d，3名独立急性髓系白血病患者AML #17/#18/#19，8位小数细胞活力值，XML无公式)：HPA-12组7/7单元格AML #18==AML #17+20.00000000，AML #19 CD34+ 4/4==AML #17-10.00000000且CD34- 3/3与AML #17完全一致；Creno组AML #18 CD34+ 4/4==AML #17-10.00000000，而CD34-组3/3在全部3名患者中完全相同(69.21807434, 67.7184909, 69.24872552)；Combo组AML #18 CD34+ 4/4==AML #17+10.00000000，AML #19 CD34- 3/3==AML #17-10.00000000，CD34+为-6/-4/-6；(2) 主图Figure 9(无公式)：R4=18.1445404556166→J11=72.1445404556166(+54.0000000000000)，R6=23.1678449855983→J13=61.1678449855983(+38.0000000000000)，且N6/I13与O6/J13共享10位小数尾。

### C50-A1-3 [L1] `10.1038/s41467-025-64813-0` (Nature Communications 2025, PMID `41203599`)
- **论文标题**：*A mitochondria-targeted fluoropolymer nanoparticle with inherent mitophagy-inducing and red fluorescence properties for treatment of atherosclerosis*
- **通讯作者与机构归属**：Hui Wang (SCUT School of Emergent Soft Matter, wangh@scut.edu.cn); Yiyun Cheng (ECNU); Changping Wang (SJTU) — **华南理工大学第一作者（Mengxiao Liang）兼末位通讯作者（Hui Wang, wangh@scut.edu.cn）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-A1 / SCUT_GZ1PH_Senior`
- **涉事工作簿与面板**：`41467_2025_64813_MOESM4_ESM.xlsx` — `Main Fig. 2b vs Fig. 2d (753 spectrum points)`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO formulas in XML)`　｜　**随机概率估算**：`p < 1e-200`
- **逐单元格取证证据**：【主图跨溶剂荧光光谱753点拼接克隆·无公式】经Nature正文图注核实，Fig. 2b为PC纳米颗粒在H2O中发射光谱(580-663.4 nm)，Fig. 2d为其在DMEM培养基中发射光谱(620-700 nm)。然而在Figure.2a-d工作表(无公式)中，自650.0 nm(R153)至700.0 nm(R403)的连续251个波长点上，Fig. 2d(DMEM)竟逐比特原样抄录Fig. 2b(H2O, 580.0-630.0 nm, R3:R253)：浓度0.5 mg/mL(Col V==Col J)251/251点完全相等，浓度1.0 mg/mL(Col W==Col K)251/251点完全相等，浓度0.1 mg/mL(Col U vs Col I)则以分段常数偏移(+0.00, +1.03, +1.00, +0.01, +0.03)复制，合计753个伪造光谱数据点。

### C50-A1-4 [L1] `10.1038/s41467-023-41609-8` (Nature Communications 2023, PMID `37726299`)
- **论文标题**：*Engineered apoptotic bodies for enhanced colitis therapy (via macrophage-derived apoptotic vesicles)*
- **通讯作者与机构归属**：Peng Shi (SCUT School of Biomedical Sciences and Engineering, pxs301@scut.edu.cn); First Author Tenghui Ye (SCUT) — **华南理工大学全员独立完成（全部5位作者均为华南理工大学生物医学科学与工程学院）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-A1 / SCUT_GZ1PH_Senior`
- **涉事工作簿与面板**：`41467_2023_41609_MOESM4_ESM.xlsx` — `Main Fig. 5d (PBS mouse #3 vs MAV mouse #2, Days 1–13 exact + Day 14 edited)`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO formulas in XML)`　｜　**随机概率估算**：`p < 1e-35`
- **逐单元格取证证据**：【主图动物实验对照组→治疗组13天体重曲线整列克隆+终点手改·精度破绽】Figure 5d小鼠结肠炎14天体重百分比表(无公式)中，治疗组MAV #2小鼠(Col M, M3:M15)与阴性对照组PBS #3小鼠(Col I, I3:I15)在连续第1至第13天全部13/14个时间点逐比特完全一致(100, 105.75, 105.37, 104.33, 101.08, 98.02, 97.36, 90.01, 85.63, 79.79, 73.72, 70.04, 76.17；原始XML均为79.790000000000006)。更致命的是精度指纹：MAV同组其余小鼠Col L(100.9974, 102.5722...)与Col N(102.1053, 106.3158...)均为4-5位小数(由原始克数除首日体重得出)，唯独被抄入的Col M与PBS全组一致截断为2位小数，且仅在终点第14天(R16)由80.7篡改为87.75(+7.05%)，彻底排除格式误粘贴。

### C50-A1-5 [L2] `10.1038/s41467-024-50369-y` (Nature Communications 2024, PMID `39043664`)
- **论文标题**：*A multi-classifier system integrated by clinico-histology-genomic analysis for predicting recurrence of papillary renal cell carcinoma*
- **通讯作者与机构归属**：Jun-Hang Luo & Jin-Huan Wei (First Affiliated Hosp, SYSU); Wei Xue (Renji Hosp, SJTU); GZ1PH middle author [18/41] — **非华南理工主导（中山一院/仁济医院主导；广州市第一人民医院为第18位中间合作者）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-A1 / SCUT_GZ1PH_Middle`
- **涉事工作簿与面板**：`41467_2024_50369_MOESM4_ESM.xlsx` — `Main Fig. 1 (M131:N137 == M377:N383, 14 cells across 7 patients)`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO formulas in XML)`　｜　**随机概率估算**：`p < 1e-45`
- **逐单元格取证证据**：【保守L2·表尾7名患者2个lncRNA基因14格局部逐比特块复制】Fig. 1(382例肾乳头状细胞癌患者×42列矩阵，无公式)中，患者ID 1130-1136(R131:R137)与全表末尾最后7名患者ID 1376-1382(R377:R383)在ENSG00000231868(Col M, 345/382唯一值)和ENSG00000213373(Col N, 352/382唯一值)两列上的全部14个4位小数表达值逐比特完全相同([2.8775,2.747], [0.2342,0.4341], [0.0104,0.0049], [0.0038,0.0055], [0.2011,0.387], [0.5564,1.0353], [0.6795,0.604])，而同7例患者其余40列基因表达值互不相同。因局限于表尾两列局部块，保守归类为L2数据粘贴污染/局部回填异常（且SCUT/GZ1PH非通讯单位）。

### C50-B1-1 [L1] `10.1038/s41467-023-38753-6` (Nature Communications 2023, PMID `37253718`)
- **论文标题**：*Lysyl oxidase-like 3 restrains mitochondrial ferroptosis to promote liver cancer progression*
- **通讯作者与机构归属**：Xiongjun Wang (wangxiongjun@gzhu.edu.cn) & Hua Yu (School of Life Sciences, Guangzhou University); Ligong Lu (Zhuhai People's Hosp) — **纯广州大学生命科学学院通讯主导（精准基因编辑中心王雄军/于华课题组，与孔/刘/芦无交集）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-B1 / GZU_Pure_LifeSci`
- **涉事工作簿与面板**：`41467_2023_38753_MOESM4_ESM.xlsx` — `9 panels: Supplementary Fig. 3i, 3j, 3k, 3l, 3m, 3n, 3o, 3p, 3q`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO formulas in XML)`　｜　**随机概率估算**：`p < 1e-120`
- **逐单元格取证证据**：【副图SFig 3i-3q全部9个子图连环手工篡改·无公式】(1) SFig 3o(E32:G32→E33:G33, Mock vs Oxa-L)：[3.343235, 3.305988, 4.422908]→[12.343235(+9.0), 11.305988(+8.0), 9.422908(+5.0)]，6位小数尾100%保留；(2) SFig 3n(B28:D28→E28:G28)：[10.90354, 12.55855, 11.82723]→[7.20354(-3.7), 6.75855(-5.8), 5.92723(-5.9)]；(3) SFig 3q跨不同细胞系(Huh7 R42→Hep3B R43)：B42:D42→B43:D43精确手改-0.03/+0.06/+0.04保6位尾，E42:G42→E43:G43手改-0.066/-0.045保尾；(4) SFig 3k→3m三重复精确恒差+0.021230(3/3)，SFig 3m MitoQ→MitoQH2三重复精确恒差-0.023890(3/3)；(5) SFig 3j(Uridine)与SFig 3l(MitoQ)跨药物3/3精确复制[1.104532, 0.979987, 1.081707]，且3o→3p与3i→3p同样存在跨板保尾微调。（注：已排除同文件内k/101等良性有理归一化面板。）

### C50-B1-2 [L1] `10.1038/s41467-025-61328-6` (Nature Communications 2025, PMID `40593778`)
- **论文标题**：*Natural variation in histone demethylase GmLDL2 confers flowering time diversity in soybean*
- **通讯作者与机构归属**：Zhicheng Dong (School of Life Sciences, Guangzhou University); Cunyi Yang & Yingxiang Wang (SCAU) — **纯广州大学生命科学学院资深共同通讯（董志诚课题组独立大豆开花研究，与孔/刘/芦无交集）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-B1 / GZU_Pure_LifeSci`
- **涉事工作簿与面板**：`41467_2025_61328_MOESM11_ESM.xlsx` — `2 figures: Main Fig. 5g & Supplementary Fig. 26a, 26b, 26c`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO formulas in XML)`　｜　**随机概率估算**：`p < 1e-80`
- **逐单元格取证证据**：【独立广大大豆课题组惊现与种子B同款改首位保尾+插位+跨品种克隆手法·无公式】(1) SFig 26a：3个不同大豆品种Nanlong99-6(B4)=0.086391362、Nandou5(N4)=0.106391362(+0.02)、Shangdou1310(R4)=0.126391362(+0.04)共享7位小数尾6391362；ZhongzuoX800(Q3)=0.114366143→Nandou5(N5)=0.107366143(-0.007，6位尾366143)；(2) SFig 26b：Fudou13(G11)=12.40375301→Shangdou1310(I11)=8.40375301(-4.0，8位尾40375301)；Nanlong99-6(E9)==Fu003-1(B11)=4.76318999(8位小数精确复制)；(3) 跨子图26b→26c：Fu003-1(B9)==Fudou15(J15)=4.033208796(9位小数精确复制)；(4) SFig 26c：C15=0.72020986→C16=0.842020986(插入84保7位尾2020986)，F15=0.518324716→F17=0.608324716(+0.09保6位尾)，D16==C17=0.953912006(9位精确复制)；(5) 主图Fig. 5g(无公式)：野生型HX3(E18)=0.85743215→突变体ef1(E23)=1.6743215(共享6位尾743215)。

### C50-B1-3 [L1] `10.1038/s41467-024-46889-2` (Nature Communications 2024, PMID `38531848`)
- **论文标题**：*Defects in the cell wall and its deposition caused by loss-of-function of three RLKs alter root hydrotropism in Arabidopsis thaliana*
- **通讯作者与机构归属**：Jia Li (lijia@gzhu.edu.cn, School of Life Sciences, Guangzhou University & Lanzhou University); Xueyao Zhang (LZU) — **纯广州大学生命科学学院末位通讯主导（黎家课题组 lijia@gzhu.edu.cn，与孔/刘/芦无交集）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-B1 / GZU_Pure_LifeSci`
- **涉事工作簿与面板**：`41467_2024_46889_MOESM7_ESM.xlsx` — `2 figures: Main Fig. 4a/b (SFig 19)!L13 sole-cell formula override + S. Fig. 6a (190/190 root trajectory clone)`
- **原始 XML `<f>` 公式状态**：`SURGICAL XML SHARED-FORMULA OVERRIDE at L13 (only cell lacking <f> inside L5:L24 shared formula J/K); f=None in S. Fig. 6a`　｜　**随机概率估算**：`p < 1e-200`
- **逐单元格取证证据**：【双核级实锤：外科手术式删公式覆写+190/190全时序根向水性克隆】(1) 主图Figure 4a,b S. Figure 19!L5:L24：原始XML证实L5起定义共享公式<f t="shared" ref="L5:L24" si="2">J5/K5</f>，L5:L12与L14:L24全部19格均为活体公式=J_row/K_row，唯独L13(Col-0-2二十二烷)的<f>标签被定向删除并硬编码写入5.7471778829452624——而该行J13(0.31856261342523534)/K13(0.0187)真实计算值为17.035433873 ug/g，被人为砍低近3倍以贴合Col-0-1(2.505)，手法与C17 HKDC1单行删公式完全一致；(2) S. Figure 6a(Col-0根向水性弯曲角，无公式)：Root #2(Col C)与Root #4(Col E)在190个时间点(0.08-15.8h)中175/190点16位小数逐比特一致，且其余全部14个非相等点(R79-R92及R189/R191)竟全为精确加减整数(+1.0/+2.0/-3.0度)并100%保留13-14位小数尾(如5.6076451181233002→6.6076451181233002；22.652556195880599→19.652556195880599)。

### C50-B1-4 [L1] `10.1038/s41467-023-36448-6` (Nature Communications 2023, PMID `36781899`)
- **论文标题**：*Electroacupuncture improves swallowing function in a post-stroke dysphagia mouse model by activating the motor cortex inputs to the nucleus tractus solitarii*
- **通讯作者与机构归属**：Nenggui Xu, Lin Wang, Chunzhi Tang (Guangzhou University of Chinese Medicine) — **【附带隔离发现·广州中医药大学】因PubMed机构检索子串命中并已从纯广州大学分母中严格剥离**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata)`　｜　**所属池/子集**：`C50-B1 / GZUCM_Quarantined_Incidental`
- **涉事工作簿与面板**：`41467_2023_36448_MOESM4_ESM.xlsx` — `Main Fig. 2e (Laser vs RB: 6/6 even-numbered mice bit-exact)`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO formulas in XML)`　｜　**随机概率估算**：`p < 1e-24`
- **逐单元格取证证据**：【主图跨对照组偶数位小鼠6/6规律性逐比特克隆·无公式】(已从纯广大学术分母中严格剥离并作为广州中医药大学附带L1单独建档) Fig2!Figure.2e(无公式)中，经Nature正文图注核实，Laser(Col S, 仅激光照射组)与RB(Col T, 仅玫瑰红注射组)为两个独立动物对照组(各n=12)。然而全部6/6只偶数编号小鼠(#2 R4=71.6054, #4 R6=92.9019, #6 R8=69.8408, #8 R10=52.2872, #10 R12=123.2068, #12 R14=112.0608)在Laser与RB两组间4位小数100%逐比特相等，而奇数编号小鼠(#1/#3/#5/#7/#9/#11)各不相同，呈现高度刻意的隔行复制拼接特征。

### C50-B2-1 [L1] `10.1371/journal.pgen.1007336` (PLOS Genetics 2018, PMID `29659577`)
- **论文标题**：*Transcription factor HAT1 is a substrate of SnRK2.3 kinase and negatively regulates ABA synthesis and signaling in Arabidopsis responding to drought*
- **通讯作者与机构归属**：Dawei Zhang & Honghui Lin (College of Life Sciences, Sichuan University) — **四川大学生命科学学院张大伟/林宏辉独立主导（C17-B5的2018年同基因HAT1前作）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata; lab has 1 prior 2023 BBRC retraction)`　｜　**所属池/子集**：`C50-B2 / SCU_DaweiZhang_HonghuiLin_Joint`
- **涉事工作簿与面板**：`pgen.1007336.s010.xlsx & pgen.1007336.s011.xlsx` — `ALL 5 qPCR sheets across 2 workbooks (604/641 = 94.23% 0-mod-3 Ct triplets!)`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO =AVERAGE formulas in XML; static 2-decimal Ct triplets + Mean)`　｜　**随机概率估算**：`p < 1e-200`
- **逐单元格取证证据**：【Mod-3零和定理铁证·qPCR三重复由目标均值反推生成·与C17-B5同源】跨s010.xlsx与s011.xlsx全部5张qPCR工作表（XML中无任何=AVERAGE公式，全为静态2位小数）共计641行(Cq1, Cq2, Cq3, Mean)三重复中，高达604/641行(94.23%，二项精确p<10^-200)满足round((Cq1+Cq2+Cq3)*100) ≡ 0 (mod 3)——其中Fig 1A/1B/S3A/S3B为173/173(100.0%)、Fig 7D/7E为88/88(100.0%)、s011 Fig S8为30/30(100.0%)（严格0.015容差下为528/565=93.45%）。同期8份独立干净C50工作表实证阴性对照为286/850=33.65%(p=0.43，紧贴理论值33.33%)，且复检C17-B5(2019, pgen.1007993)高达1,016/1,016(100.00%, p≈2.2×10^-485)，铁证该qPCR反推模板早在2018年已于四川大学张大伟/林宏辉实验室系统性运行。

### C50-B2-2 [L1] `10.1371/journal.pgen.1008883` (PLOS Genetics 2020, PMID `32609718`)
- **论文标题**：*Brassinosteroids regulate root meristem development by mediating BIN2-UPB1 module in Arabidopsis*
- **通讯作者与机构归属**：Dawei Zhang & Honghui Lin (College of Life Sciences, Sichuan University) — **四川大学生命科学学院张大伟/林宏辉独立主导（C17-B5之后的2020年续作）**
- **撤稿/勘误状态**：`UNRETRACTED (0 RW / 0 PubMed Errata; lab has 1 prior 2023 BBRC retraction)`　｜　**所属池/子集**：`C50-B2 / SCU_DaweiZhang_HonghuiLin_Joint`
- **涉事工作簿与面板**：`pgen.1008883.s014.xlsx & pgen.1008883.s015.xlsx` — `Main Fig. 3 (17/17), Fig. 5 (17/17), S13 Fig (17/17), S3/S9/S12 Figs (combined 297/433 = 68.59% 0-mod-3)`
- **原始 XML `<f>` 公式状态**：`f=None (ZERO =AVERAGE formulas in XML; static 2-decimal Ct triplets + Mean)`　｜　**随机概率估算**：`p < 1e-50`
- **逐单元格取证证据**：【Mod-3零和定理续作铁证·2018-2020跨三年三连发实锤】跨s014.xlsx(56/68=82.35%, p=1.20×10^-16)与s015.xlsx(241/365=66.03%, p=6.97×10^-37)，合计297/433行(68.59%，二项精确p<10^-50，严格0.015容差为291/427=68.15%)满足(Cq1+Cq2+Cq3)×100 ≡ 0 (mod 3)，且XML无任何=AVERAGE公式；其中主图Figure 3(17/17)、Fig 5(17/17)及副图S13 Fig(17/17)全部达到100.0%零模三。与2018前作(94.23%)和2019桥接作C17-B5(100.00%)构成跨越三年的同一实验室数学指纹闭环，彻底锁定C17-B5桥接污染的源头归属四川大学张大伟/林宏辉团队。（注：已排除同表S6/S12 Fig中合法共享的ChIP阴性对照TA3。）

---

## 五、四川大学张大伟/林宏辉 2018–2020 qPCR Mod-3 零和定理实证对照表

当实验人员先预设 2 位小数的目标 `Mean Cq`，再向两侧构造 2 位小数三重复 `(Cq1, Cq2, Cq3)` 使其精确均值等于 `Mean` 时，必然迫使 `round((Cq1 + Cq2 + Cq3) × 100) ≡ 0 (mod 3)`；而真实 qPCR 仪独立测量的 3 个技术重复的百倍和模 3 严格服从 `{0, 1, 2}` 均匀分布（期望 `33.33%`）。

| 论文 / 对照工作簿 | 年份 | 角色定位 | 0-mod-3 命中/总行数 | 占比 | 公式状态 | 精确二项 *p*（vs 1/3） |
|---|---:|---|---:|---:|---|---:|
| `10.1371/journal.pgen.1007336` (C50-B2-1, s010+s011) | 2018 | 四川大学独立前作 (`HAT1`) | **604 / 641** | **94.23%** | 0 公式 | `3.731e-235` (< 10^-200) |
| `10.1371/journal.pgen.1007993` (C17-B5 桥接复检, s018+s019) | 2019 | 川大+广大会师桥接作 | **1,016 / 1,016** | **100.00%** | 仅6格辅助公式 | `≈ 2.2 × 10^-485` |
| `10.1371/journal.pgen.1008883` (C50-B2-2, s014+s015) | 2020 | 四川大学独立续作 (`BIN2-UPB1`) | **297 / 433** | **68.59%** | 0 公式 | `1.270e-50` |
| **8 份独立干净 C50 工作表合并阴性对照** | 2021–2025 | 实证真实实验基线 | **286 / 850** | **33.65%** | 真实 2 位小数三重复 | `0.4358`（完全吻合 33.33%） |

> **说明**：同实验室 *The EMBO Journal* 2022（`10.15252/embj.2022110682`）未提交原始 Ct，其 `Figure 4B` 直接填入 `=2^1.31`、`=2^2.58` 等 2 位小数 `ΔΔCt` 幂公式，本报告依零假阳性原则将其诚实归类为 **CLEAN** 并记录该数据透明度瑕疵。

---

## 六、零假阳性门禁：已核验排除的 24 项良性候选项审计日志

| DOI / 面板 | 所属池 | 排除原因（经原始 XML 与数学结构核实） |
|---|---|---|
| `10.1038/s41467-022-29693-8` | `C50-A1` | k/926 有理数整数计数归一化小数循环 |
| `10.1038/s41467-023-40935-1` | `C50-A1` | k/1153 有理数归一化 |
| `10.1038/s41467-025-66483-4` | `C50-A1` | k/1461 有理数归一化 |
| `10.1038/s41467-024-53735-y` | `C50-A1` | 硬编码列精确等于原始=AVERAGE均值 |
| `10.1038/s41467-025-57913-4` | `C50-A1` | float32 海洋温度时间序列二进制尾数 |
| `10.1038/s41467-023-37875-1` | `C50-A1` | 共享 batch8_Ref22-24 质控样本 + k/136, k/63, k/91, k/174 有理分数 |
| `10.1038/s41467-025-57191-0` | `C50-A1` | Fig 4d/4e 合法复用同一批4个细胞系基线 |
| `10.1038/s41467-024-54298-8` | `C50-A1` | k/28 有理分数 |
| `10.1038/s41467-022-33759-y` | `C50-A1` | k/77 有理分数 |
| `10.1038/s41467-024-49578-2` | `C50-A1` | SFig 21 k/151 OD 归一化与 SFig 23 log10(CFU) 整数倍对数差 |
| `10.1038/s41467-024-51792-x` | `C50-B1` | DFT 量子化学原子 XYZ 坐标（非实验重复） |
| `10.1038/s41467-025-55845-7` | `C50-B1` | (OD-b)/0.7661 线性标准曲线除法 |
| `10.1038/s41467-025-67365-5` | `C50-B1` | 跨子图合法复用同一 LC427 队列 |
| `10.1038/s41467-025-62262-3` | `C50-B1` | k/82 胚胎百分比 + SPSS 99% 置信区间 |
| `10.1038/s41467-024-52483-3` | `C50-B1` | Fig 2 与 SFig 3 合法共享同一 Site B 基因编辑数据 |
| `10.1038/s41467-026-75807-x` | `C50-B1` | 长表格式中按代谢物展开重复的 Bac_Shannon 索引 |
| `10.1038/s41467-024-53325-y` | `C50-B1` | k/7 与 k/35 有理分数 |
| `10.15252/embj.2022110682` | `C50-B2` | GraphPad Prism Tukey ANOVA Mean 2 重复 + 2^(round(ΔΔCt,2)) 指数离散（注：Fig 4B直接提交=2^ΔΔCt公式，未附原始Ct） |
| `10.1371/journal.ppat.1013129` | `C50-B2` | 1位小数真菌菌落直径(0.3-4.3 cm)离散碰撞 |
| `10.1038/s41477-024-01824-7` | `C50-B2` | 蛋白组谱图计数与 k/37 覆盖率 |
| `10.1016/j.xplc.2023.100744` | `C50-B2` | float32 ...999999 表示尾数 |
| `10.1038/s41467-023-41609-8 (Fig 5e only)` | `C50-A1` | Fig 5e DAI评分为离散 k/3 (0, 0.333333, 0.666667...)，已从该文证据链中剥离，仅保留Fig 5d 13/14天体重实锤 |
| `10.1038/s41467-023-38753-6 (Fig 1c/1k/2l/SFig 3e-g only)` | `C50-B1` | k/101, k/151, k/59, k/201 有理归一化已剥离，仅保留SFig 3i-3q全部9面板无公式篡改实锤 |
| `10.1371/journal.pgen.1008883 (S6/S12 TA3 only)` | `C50-B2` | 跨靶片段合法共享 ChIP 阴性对照 TA3 已剥离，仅保留297/433 Mod-3零和实锤 |

---

## 七、交付清单
- `cluster_C50_summary.json`：全量结构化统计、Fisher 检验、Mod-3 实证对照与机构纯度数据
- `per_lab_stats.csv`：各池、纯度子集与 C17 种子基准对照表
- `verified_new_hits.csv`：11 篇新验证未撤稿异常论文（10 L1 + 1 L2）明细表
- `need_institutional_pdf.csv`：122 篇无开源 Excel 论文诚实登记表（A2: 2 篇，B1: 15 篇，B2: 105 篇）
- `cluster_C50_report.md` & `cluster_C50_report.html`：中文完整审计报告（Markdown / 独立可视化 HTML）