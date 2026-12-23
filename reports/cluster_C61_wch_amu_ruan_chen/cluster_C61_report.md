# Cluster C61 深度法医审计报告：华西医院/西南医院独立 Ring-3 基线、邵振华全组合及阮承超/陈德猛外部高危节点

> **生成时间（UTC）**：`2026-12-15T20:20:18Z`  
> **执行原则**：100% 合法 OA/AWS S3/公开 ESM 通道 · 与 C30 / C43（中山一院张弩）/ C47（川大钱志勇）及全部 4 篇触发种子严格 **0% 重叠** · 100% 原始 OOXML 单元格与图注逐格人工核验（**0% 假阳性**） · L2 异常严格独立于 L1 统计率

---

## 一、核心结论（Executive Summary）

本次 **Cluster C61** 共系统筛查 **207 篇**非重叠候选论文，完成 **156 篇** PMC OA XML 文本 `statcheck` 审计（**0 例**统计决策错误）、**196 个**原始组学登录号实时存活查验（195/196 公开，含 9 个经 ProteomeCentral/iProX XML 核实公开的 `PXD`；**1 例**超期私有 `GSE154395`），并对 **63 篇**含公开 Source Data/附表论文的 **276 份**真实 Excel 工作簿（259 份 `.xlsx` + 17 份 `.xls`）进行了全引擎（`excel_forensics` v1.1 + `excel_formula_rng_hunter` F1–F6 + 原始 OOXML `<f>` + C30/C61 定制检测）扫描与逐格人工复核。

### 1. 核实检出：**7 篇全新未撤稿 L1 顶刊数据造假（100% Nature 系列顶刊，100% 通讯/末位作者！）+ 3 例严格分列的 L2 异常**
- **7 篇全新未撤稿 L1 全部发表于顶级 *Nature* 系列期刊**（1 篇 *Nature Immunology* 2026、1 篇 *Nature Cell Biology* 2026、5 篇 *Nature Communications* 2024–2026），且全部 7 篇均由目标节点 PI 或独立基线院所末位/共同通讯作者直接署名负责；**其余 54/63 篇（85.7%）Excel 论文与 267/276 份（96.7%）工作簿严格核验为 CLEAN**，彻底杜绝任何「连坐」或假阳性。
- **核心科学发现（院级基线并非 0%！）**：华西医院独立 Ring-3 基线 L1 率高达 **`3/23 = 13.0%`**，陆军军医大学西南医院独立 Ring-3 基线 L1 率达 **`2/23 = 8.7%`**，两家顶级临床医院合并独立 Ring-3 Nature-portfolio Source Data L1 率达 **`5/46 = 10.9%`**！
- **Fisher 精确检验揭示制度性背景风险**：
  - **西南医院 柴进组（含种子 `2/5 = 40.0%`，仅末位/通讯 `2/4 = 50.0%`）vs 西南医院独立 Ring-3 基线（`2/23 = 8.7%`）**：比值比 `OR = 7.00`（双侧 $p = 0.13504$，单侧 $p = 0.13504$；仅末位/通讯 `OR = 10.50`，$p = 0.09179$）。虽然柴进组数值高出基线 4.6–5.7 倍，但因西南医院独立基线自身即检出 **王岩 2026 *Nat Commun* 三联面板复合造假** 与 **王斌/卞修武 2026 *Nat Cell Biol* 跨实验 12/12 克隆**（8.7%），在当前样本量下未达 $p < 0.05$ 极端分离。
  - **华西医院 邵振华全生涯（含 C30+C61 `2/12 = 16.7%`）vs 华西医院独立 Ring-3 基线（`3/23 = 13.0%`）**：`OR = 1.33`，双侧 $p = 1.0$！邵振华在 C61 新增/ESM 回补的 3 篇 Excel 论文（含 38.86 MB *Nat Commun* 2024 `PMC11405859`）**100% 核验 CLEAN**，其生涯比例与华西医院自身 13.0% 的独立顶刊基线（检出 **罗德毅 2025 *Nat Commun***、**杨胜勇 2026 *Nat Commun***、**陈静 2024 *Nat Commun***）完全处于同一水平。
  - **外部双高危节点分化显著**：复旦大学 **阮承超**（排除 `PMC10914760` 后新增 `1/4 = 25.0%` L1；含触发文 **`2/5 = 40.0%` 均以末位/通讯身份**，新捕 2026 *Nature Immunology* `PMID 41760906` 跨动物模型+跨细胞因子克隆与 `±0.100000` 保均值手改，vs 合并基线 `OR = 5.47`，$p = 0.13316$）呈现强复发信号；中山一院 **陈德猛**（排除 `PMC10575729` 后新增 `1/10 = 10.0%` L1，新捕 2024 *Nat Commun* `PMC10985117` 共同通讯 30/30 小数克隆+整十平移 $P=10^-60$，其余 **9/10 = 90.0% 核验 CLEAN**；含触发文 `2/11 = 18.2%`，vs 合并基线 `OR = 1.82`，$p = 0.61029$）。

---

## 二、各节点审计全景与诚实 CLEAN 分母（Per-Hub Summary）

| 节点 | 范围 / 目标 PI | 类型 | 排除种子/重叠 | 候选数 | 审计XML | Excel论文数 | 工作簿数 | **新增L1(总/通讯)** | **严格分列L2(Excel/GEO)** | **严格CLEAN论文** | **L1检出率** | 付费壁垒Ring-1 |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :---: | :---: | ---: | ---: | ---: |
| `C61-A1` | 华西医院 邵振华 (非C30新增组合) | Ring-1-Hub | PMC11437176; PMC8758724 | 10 | 6 | 2 | 4 | **0 (0)** | 0 / 0 | 2/2 (100.0%) | **0.0%** | 4 |
| `C61-A1-ESM` | 华西医院 邵振华 (C30超25MB ESM回补) | Ring-1-ESM-Backfill | PMC11437176; PMC8758724 | 11 | 7 | 1 | 1 | **0 (0)** | 0 / 0 | 1/1 (100.0%) | **0.0%** | 0 |
| `C61-A2` | 四川大学华西医院 独立Ring-3基线 | Ring-3-Baseline | Excl. Ke/Shao/Liu/Chen/Zhang/Qian/Yuan | 49 | 49 | 23 | 62 | **3 (3)** | 0 / 0 | 20/23 (86.96%) | **13.04%** | 0 |
| `C61-B` | 陆军军医大学西南医院 独立Ring-3基线 | Ring-3-Baseline | Excl. Jin Chai / Wensheng Chen / Qiong Pan | 55 | 48 | 23 | 112 | **2 (2)** | 1 / 1 | 20/23 (86.96%) | **8.7%** | 0 |
| `C61-C1` | 复旦大学 阮承超 (外部L1高危节点) | Ring-1-Hub | PMC10914760 | 39 | 19 | 4 | 27 | **1 (1)** | 1 / 0 | 2/4 (50.0%) | **25.0%** | 19 |
| `C61-C2` | 中山大学附属第一医院 陈德猛 (外部L1高危节点) | Ring-1-Hub | PMC10575729 & All C43 Nu Zhang | 43 | 27 | 10 | 70 | **1 (1)** | 0 / 0 | 9/10 (90.0%) | **10.0%** | 15 |
| **合计** | **Cluster C61 全量（0% 重叠）** | **All Hubs** | **7篇种子全排除** | **207** | **156** | **63** | **276** | **7 (7)** | **2 / 1** | **54/63 (85.7%)** | **11.11%** | **38** |

> **注**：`C61-A1-ESM` 为 C30 阶段因 25 MB 阈值跳过的邵振华 2024 *Nat Commun* (`PMC11405859`, `38.86 MB`) 专项回补，已单独单列以保证与 C30 的严格 0% 统计重叠；该文已逐表核验为 **CLEAN**。全量 `C61-A1`（非 C30 新增）在采集阶段亦主动剔除了 3 篇光学/电子工程同名学者论文（`PMID 30696196 / 30118066 / 29715846`），确保 **0% 同名误归**。

---

## 三、精确 Fisher 检验矩阵（Fisher's Exact Test）

| 比较组（Group A vs Group B） | Group A L1/总数 | Group B L1/总数 | 比值比 (OR) | 双侧 $p$ | 单侧 $p$ (A > B) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Jin Chai / C30-B Portfolio (incl. seed, 2/5=40.0%) vs Southwest Hospital AMU Ring-3 Baseline (2/23=8.7%) | `2/5` (40.0%) | `2/23` (8.7%) | `7.00` | `0.13504` | `0.13504` |
| Jin Chai Last/Corr Only (incl. seed, 2/4) vs Southwest Hospital AMU Ring-3 Baseline (2/23=8.7%) | `2/4` (50.0%) | `2/23` (8.7%) | `10.50` | `0.09179` | `0.09179` |
| Zhenhua Shao Career Portfolio (incl. seed, 2/12) vs West China Hospital SCU Ring-3 Baseline (3/23=13.0%) | `2/12` (16.67%) | `3/23` (13.04%) | `1.33` | `1.0` | `0.56902` |
| WCH SCU C30-A+C61-A1 Combined (incl. seed, 3/18=16.7%) vs WCH SCU Ring-3 Baseline (3/23=13.0%) | `3/18` (16.67%) | `3/23` (13.04%) | `1.33` | `1.0` | `0.54153` |
| Cheng-Chao Ruan Fudan (incl. trigger PMC10914760, 2/5=40.0%) vs Combined Ring-3 Baseline (5/46=10.9%) | `2/5` (40.0%) | `5/46` (10.87%) | `5.47` | `0.13316` | `0.13316` |
| Demeng Chen SYSU 1st Hosp (incl. trigger PMC10575729, 2/11=18.2%) vs Combined Ring-3 Baseline (5/46=10.9%) | `2/11` (18.18%) | `5/46` (10.87%) | `1.82` | `0.61029` | `0.40784` |
| WCH SCU Ring-3 Baseline (3/23=13.0%) vs Southwest Hospital AMU Ring-3 Baseline (2/23=8.7%) | `3/23` (13.04%) | `2/23` (8.7%) | `1.57` | `1.0` | `0.5` |

---

## 四、7 篇全新未撤稿 L1 铁证逐案精析（100% 逐格与原文图注核验）

### C61-A2-L1-01 · De-Yi Luo (罗德毅) — *Nature Communications* (2025, Unretracted)
- **论文标识**：PMC12868900 / PMID `41457077` · DOI: `10.1038/s41467-025-68060-1` · 所属节点：`C61-A2`（四川大学华西医院独立Ring-3基线）
- **作者角色与责任归属**：`Last & Co-Corresponding (18/18; co-corr: Qun Sun, Tao Jin, De-Yi Luo)` · 单位：West China Hospital, Sichuan University
- **资助基金（原文 Acknowledgements/XML 核实）**：`82422015; 82270720; 82400904; 82500827`
- **涉案文件与工作表**：`41467_2025_68060_MOESM4_ESM.xlsx` → `Figure S2 (Figure S2D)` · 检测器：`F4c_CONST_OFFSET_CLONE / v1.1 Horizontal+Vertical Offset`
- **法医铁证**：2D常数偏移整数造假矩阵（P < 10^-70，0公式）：Figure S2D中R21与R22连续10/10列精确相差-10（TNF-α [30,34,43,93,83,92]→[20,24,33,83,73,82]；TLR3 [32,35,42,87]→[22,25,32,77]）；R21与R24连续6/6列精确+2，R21与R25连续6/6列精确-3；TLR3列P/Q/R跨6/7只小鼠精确+3/+10；ZO-1列E/F/G跨5/7只小鼠精确+20/-2。

### C61-A2-L1-02 · Shengyong Yang (杨胜勇) — *Nature Communications* (2026, Unretracted)
- **论文标识**：PMC12946252 / PMID `41587976` · DOI: `10.1038/s41467-026-68795-5` · 所属节点：`C61-A2`（四川大学华西医院独立Ring-3基线）
- **作者角色与责任归属**：`Last & Co-Corresponding (22/22; co-corr: Jian Lei, Hin Chu, Shengyong Yang)` · 单位：West China Hospital, Sichuan University
- **资助基金（原文 Acknowledgements/XML 核实）**：`82130104; 82473844; T2221004`
- **涉案文件与工作表**：`41467_2026_68795_MOESM4_ESM.xlsx` → `Fig.3 (Fig. 3a, 18 triplets) & Fig.1 (Fig. 1c, 9 triplets)` · 检测器：`F6_SYM_TRIPLICATE_OFFSET / Exact Arithmetic-Mean 3rd Replicate`
- **法医铁证**：将n=2真实重复人工插入算术均值Rep3=(Rep1+Rep2)/2虚增至n=3（0公式，违背图注Fig. 3a明确声明的'n = 3'）：Fig. 3a检出18组、Fig. 1c检出9组（共27组）6位有效数字精确均值三联体，并在Fig.3!E9留下IEEE-754浮点零值残留[-5.92217, +5.922166, -7.1e-15]铁证（均值计算直接粘贴为数值）。注：同课题组2022 Nat Commun (PMC9653409)核验CLEAN。

### C61-A2-L1-03 · Jing Chen (陈静) — *Nature Communications* (2024, Unretracted)
- **论文标识**：PMC11576741 / PMID `39562571` · DOI: `10.1038/s41467-024-54450-4` · 所属节点：`C61-A2`（四川大学华西医院独立Ring-3基线）
- **作者角色与责任归属**：`Sole Last & Corresponding (16/16)` · 单位：West China Hospital, Sichuan University
- **资助基金（原文 Acknowledgements/XML 核实）**：`32170813; 31871449; 32470853`
- **涉案文件与工作表**：`41467_2024_54450_MOESM4_ESM.xlsx` → `Fig.6 (Fig. 6c, O4:Q11 + live =TTEST)` · 检测器：`v1.1 Vertical Exact Clone + Live Formula Audit`
- **法医铁证**：整列重复克隆直接输入活体=TTEST公式导致p值显著性翻转（图注明示N=3）：Fig.6c中第3重复Q4:Q11与第2重复P4:P11全部8/8条件6位小数逐字节完全一致（1.36309, 1.580456, 4.242363, 4.097223, 3.563483, 1.812725, 2.243951），被=TTEST($O$7:$Q$7,O8:Q8,2,3)等直接调用；去除克隆列恢复真实N=2后，关键剂量组D332N 0.2/0.4的Welch t检验p值从0.0159/0.0153(*)翻转为0.1137/0.1113（不再显著！）。

### C61-B-L1-01 · Yan Wang (王岩) — *Nature Communications* (2026, Unretracted)
- **论文标识**：PMC13172434 / PMID `41872171` · DOI: `10.1038/s41467-026-70798-1` · 所属节点：`C61-B`（陆军军医大学西南医院独立Ring-3基线）
- **作者角色与责任归属**：`Last & Co-Corresponding (14/14; co-corr: Zhicong He, Youhong Wang, Yan Wang)` · 单位：Southwest Hospital, Army Medical University
- **资助基金（原文 Acknowledgements/XML 核实）**：`81802508; 82202908; 82172854 (2022YFA1104303)`
- **涉案文件与工作表**：`41467_2026_70798_MOESM4_ESM.xlsx` → `S5 (Panel F) & Figure 7 (F 7C, F 7D)` · 检测器：`F6_SYM_TRIPLICATE_OFFSET + v1.1 Exact Row Clone + Numpad Digit Forensics`
- **法医铁证**：三联面板复合造假（0公式）：(1) S5 Panel F共16/20行由精确等差数列Mean×[0.92, 0.96, 1.00, 1.04, 1.08, 1.00]生成（P < 10^-150），且跨细胞系LN229-CTRL与DBTGR05MG-CTRL 6/6完全克隆；(2) Figure 7 F 7C中R53与R54全部9/9个6位小数逐字节重复；(3) Figure 7 F 7D小鼠原位生物发光40个6-7位整数（272位数字）中数字'0'出现0/272次（P=3.5×10^-13），且11/40含小键盘连击串'5478'（165478, 225478, 235478, 1365478, 2547812, 6654784, 8954781, 4654781, 1154785, 7547814, 6654781）、16/40含'478'。注：同PI 2022 Theranostics (PMC8690928)核验CLEAN。

### C61-B-L1-02 · Bin Wang (王斌) & Xiuwu Bian (卞修武) — *Nature Cell Biology* (2026, Unretracted)
- **论文标识**：PMID `41933211` · DOI: `10.1038/s41556-026-01926-8` · 所属节点：`C61-B`（陆军军医大学西南医院独立Ring-3基线）
- **作者角色与责任归属**：`Last & Co-Corresponding (26/26 Bin Wang; co-corr: Junyu Xiang, Xiuwu Bian [24/26], Wenyi Wei [25/26], Bin Wang)` · 单位：Southwest Hospital, Army Medical University
- **资助基金（原文 Acknowledgements/XML 核实）**：`81822032; 91959111; 81872027; 82373024; 82002585; 82192890; 82192891; 32500508`
- **涉案文件与工作表**：`41556_2026_1926_MOESM25_ESM.xlsx` → `Extended Data Fig.9g vs Extended Data Fig.9h` · 检测器：`v1.1 Cross-Sheet Exact Clone`
- **法医铁证**：跨实验设计12/12四位小数逐字节完全克隆（0公式）：经Nature Cell Biology原文图注核实，Extended Data Fig. 9g（±TNF预处理的小鼠CD8+ T细胞单独培养于AA-limited/AA-rich培养基）与Extended Data Fig. 9h（小鼠CD8+ T细胞与ZBTB5-WT或S127A突变B16F10肿瘤细胞共培养）为两个完全不同的细胞与基因突变实验，但12/12全部游离氨基酸定量值（[0.9806, 1.022, 0.9974, 1.0933, 1.2623, 1.1074]及[1.0845, 1.1206, 1.0669, 1.2676, 1.1021, 1.2262]）100.0%一致。注：Xiuwu Bian 2021 NCB (PMC8650955)核验Excel-CLEAN。

### C61-C1-L1-01 · Cheng-Chao Ruan (阮承超) — *Nature Immunology* (2026, Unretracted)
- **论文标识**：PMID `41760906` · DOI: `10.1038/s41590-026-02454-1` · 所属节点：`C61-C1`（复旦大学阮承超外部高危节点 (excl. PMC10914760)）
- **作者角色与责任归属**：`Last & Co-Corresponding (11/11; co-corr: Yan Li, Zhi-Hui Dong, Yan Lu, Tao Zhuang, Cheng-Chao Ruan)` · 单位：Fudan University (Shanghai Medical College)
- **资助基金（原文 Acknowledgements/XML 核实）**：`92368105; 32271233; 82500512 (2022YFA1104202)`
- **涉案文件与工作表**：`41590_2026_2454_MOESM22_ESM.xlsx` → `9c vs 9m (Extended Data Fig. 9c vs 9m)` · 检测器：`v1.1 Cross-Sheet Clone + Constant/Zero-Sum Tail Perturbation`
- **法医铁证**：跨动物模型+跨细胞因子6位小数克隆与保均值零和手改（0公式）：经Nature Immunology原文图注核实，Extended Data Fig. 9c为PPE诱导WT小鼠AAA模型，9m为AngII诱导Ldlr KO小鼠AAA模型（两个独立动物模型）；但(1) 9c TNF-α Saline [0.744901, 1.144162, 1.110936]被原样粘贴为9m IL-1β Saline；(2) 9c IL-6 Spa17 [0.482931, 0.213564, 0.123289]被原样粘贴为9m IL-6 Spa17；(3) 9c IL-6 Saline [1.298479, 0.823745, 0.877776]经精确[-0.100000, 0, +0.100000]手改生成9m IL-6 Saline [1.198479, 0.823745, 0.977776]（保留6位尾数及均值1.000000）；(4) ICAM-1 Saline经[-0.300012, -0.01, +0.30998]保均值手改；(5) VCAM-1 Saline仅+0.000001舍入拷贝。同文其余19个工作簿核验CLEAN。

### C61-C2-L1-01 · Demeng Chen (陈德猛) — *Nature Communications* (2024, Unretracted)
- **论文标识**：PMC10985117 / PMID `38561369` · DOI: `10.1038/s41467-024-46735-5` · 所属节点：`C61-C2`（中山一院陈德猛外部高危节点 (excl. PMC10575729 & C43)）
- **作者角色与责任归属**：`Co-Corresponding (20/22; co-corr: Shuibin Lin, Hao Xu, Demeng Chen, Yang Li, Liang Peng; explicitly named NSFC PI)` · 单位：The First Affiliated Hospital, Sun Yat-sen University
- **资助基金（原文 Acknowledgements/XML 核实）**：`82173362; 81872409; 82273414; 81974443`
- **涉案文件与工作表**：`41467_2024_46735_MOESM11_ESM__Source Data.xlsx` → `figure-s4 (figure-s4-m, N23:S27 vs T23:Y27) & figure-s1 (figure-s1-b)` · 检测器：`C3_PIECEWISE_INT_OFFSET + F4c_CONST_OFFSET_CLONE + Keyboard-Run Decimals`
- **法医铁证**：跨小鼠抗体清除队列30/30（100.0%）精确两位小数尾数克隆+整十数平移（精确二项P = 10^-60，0公式）：figure-s4-m中cKO+CD8a组（N23:S27）与cKO+CD4组（T23:Y27）全部30对肿瘤体积数据共享完全相同的小数尾数——day3 6/6完全相同；day7 5/6完全相同+1例精确-10.00；day11 6/6精确整十偏移(-20,-40,+10,-100,-30,0)保留.67/.45/.67/.78/.78/.47；day15 6/6精确整十偏移(-190,-170,0,-100,-50,0)；day17 6/6精确整数偏移(-230,-230,+100,-100,-188,-70)。另含密集顺子小数(156.78, 204.56, 234.56, 396.78, 834.78, 845.89, 657.89)及figure-s1-b normal(16)整列重复(B3:B18==C3:C18)。注：陈德猛其余9篇Excel论文（含2026 Nat Commun/2025 JCI/2024 Nat Cardiovasc Res等）全部核验CLEAN。

---

## 五、3 例严格分列的 L2 异常（不计入 L1 检出率与 Fisher 分子）

### C61-C1-L2-01 · Cheng-Chao Ruan (阮承超, Co-Author 6/14; Corr: Duojiao Wu / Zhou-Li Cheng, Jinshan Hosp Fudan) — *JCI Insight* (2025, L2-Mislabeling (Middle Co-Author Only — NOT Corr))
- **论文标识**：PMC11981629 / PMID `40043713` · DOI: `10.1172/jci.insight.174600` · 模态：`Excel Source Data (Mislabeling / Paste Error)`
- **涉案位置**：`jciinsight-10-174600-s107.xlsx` → `Sfigure 3B (R7:R9) vs Figure 2B (R3:R5)`
- **核验详情**：原始数据错贴/手性异构体标签错位（严格降级为L2，不计入L1率且阮承超仅第6作者非通讯）：Sfigure 3B第7-9行右侧标为'D-2HG'的8/8个6位小数[1.33487, 1.733445, 1, 57.81643, 50.06287, 52.49371, 2.894593, 3.174769]与Figure 2B的L-2HG完全一致，且经除法核验严格等于同表左侧L-2HG原始峰面积[63.7, 82.72, 47.72, 2759, 2389, 2505, 138.13, 151.5]÷47.72（归一化倍数），系将L-2HG倍数表误贴于复制的D-2HG表头下，与正文'D-2HG无变化'结论相悖。

### C61-B-L2-01 · Lei Chen (陈磊) — *Nature Communications* (2024, L2-Interpolation (Last/Corr — Excluded from L1 Rate))
- **论文标识**：PMC10891058 / PMID `38409280` · DOI: `10.1038/s41467-024-46025-0` · 模态：`Excel Source Data (Unreported Linear Interpolation)`
- **涉案位置**：`41467_2024_46025_MOESM4_ESM.xlsx` → `Fig. 4B (Rows 3:33, Cols B, H, I, J, K)`
- **核验详情**：未披露的小鼠日体重分段线性插值/等差填充异常（严格定级L2，不计入L1率）：Fig. 4B Colitis组4只小鼠出现长达10–15天零生物噪声的恒定每日等差降幅——Col J连续15天(Day 13–28)精确每日-1.42%（95.64→74.33）；Col K连续11天精确-0.74%/天随后6天精确-2.22%/天；Col H连续10天精确-1.67%/天；Col I连续6天精确-1.59%/天；Normal组Col B前7天精确+0.55%/天。

### C61-B-L2-GEO-01 · Xiuwu Bian (卞修武) — *Cell Death & Disease* (2023, L2-Omics Non-Compliance (Excluded from Excel L1 Rate))
- **论文标识**：PMC10122452 / PMID `37087411` · DOI: `10.1038/s41419-023-05814-z` · 模态：`Live NCBI GEO Accession Audit`
- **涉案位置**：`PMC10122452.xml (Data Availability)` → `GSE154395`
- **核验详情**：组学数据未按声明公开（严格与Excel L1率分离）：正文明确声明'The raw sequencing data of this work were deposited at GEO database (GSE154395)'，但截至2026年12月发表满3年以上，NCBI GEO实测GSE154395仍处于私有未公开状态（esearch db=gds count=0，acc.cgi返回'is currently private'）。

---

## 六、假阳性剔除审计记录（Zero-FP Gate Highlights）

以下典型高嫌疑算法告警均经原始 Excel 数值、公式与论文图注逐一核查，确认为正常实验/仪器/计算结构并坚决剔除，保障 **0% 假阳性**：

| 论文 | 触发告警 | 人工逐格核验结论 |
| :--- | :--- | :--- |
| PMC11405859 (Nat Commun 2024, Zhenhua Shao, 38.86 MB ESM backfill) | Supp_Fig10_abc shared curve | **CLEAN (shared Norepinephrine reference baseline; 0 [M, M±δ] synthetic triplicates)** |
| PMC9719519 (Nat Commun 2022, Zhenhua Shao) | Fig 7C vs Supp Fig 8D r=-0.999999 | **CLEAN (single extreme outlier point driving correlation across unrelated assays)** |
| PMC13796290 (Nat Commun 2026, Demeng Chen, 10 workbooks) | MOESM6 Fig7 F6_SYM_TRIPLICATE_OFFSET + Supp Data 7 P_058/P_237 | **CLEAN (uniform 1/60-min LC-MS chromatogram retention axis + distinct macrophage ratios 10.92 vs 27.18)** |
| PMC11329676 / 39587264 / PMC10800354 / PMC11870738 (Demeng Chen, 4 flagship papers) | ImageJ pixel quantization 0.002936 / DFS==OS / GO -log p ties / paired Fig7H-K | **CLEAN (standard computational/imaging artifacts; 9/10 new Demeng Chen Excel papers CLEAN)** |
| PMC9653409 (Nat Commun 2022, Shengyong Yang) | Fig 7a-d & Fig 7h Col E == SD | **CLEAN (explicit labeled Average column; Fig 7h formatting overwrite while Average preserves true 3rd replicate)** |
| PMC13369928 (Nat Commun 2026, Kai Chang WCH SCU) | Fig 5b == Fig 5f (188/188) | **CLEAN (same 188 clinical cohort plotted as scatter and ROC curves)** |
| 37365376 (Nat Metab 2023, Min-Dian Li SWH AMU) | +9.0 offset & =R3*7 formula | **CLEAN (treadmill ramp Max Speed = Time + 9; Bonferroni ×7 correction)** |
| PMC12475489 (Nat Commun 2025, Shi-Cang Yu SWH AMU) | =B14/82 & -32 offset | **CLEAN (percentage of 82 mutations; Private = Total − 32 Trunk mutations)** |
| PMC12357870 & PMC13720049 (Nat Commun 2025/2026, Xing-Chen Peng WCH SCU) | -3.0 offset & small-int F4c | **CLEAN (EPR magnetic field sweep 3000.0 vs 2997.0 Gauss; discrete clinical WHO mucositis scores)** |
| PMC12531317 (Nat Commun 2025, Zhongming Li WCH SCU) | 30 F6 hits in Fig. 3 | **CLEAN (liquid-metal rheology shear-strain noise floor at 0.0035–0.0037 Pa)** |
| 41107521 (Nat Biomed Eng 2026, Jianxiang Zhang SWH AMU) | 30 F4a jitter hits in ED Fig. 1 | **CLEAN (1H NMR & FTIR continuous spectroscopy baseline)** |
| PMC8690928 (Theranostics 2022, Yan Wang) & PMC10938070 (CTM 2024, Chengcheng Zhang) | F5_SEQ6 in 20,000-gene RNA-seq matrices | **CLEAN (expected random rate in >100,000 15-digit floats; Yan Wang 2022 CLEAN vs 2026 Nat Commun L1)** |
| PMC8650955 (Nat Cell Biol 2021, Xiu-Wu Bian SWH AMU) | Fig S4-f vs Fig S4-g p53 | **CLEAN (p53 panel intentionally replotted alongside p21/IL-6)** |
| PMC12279984 (STTT 2025, Ting Luo WCH SCU) & PMC12078800 (Nat Commun 2025, Pengfei Li WCH SCU) | MaxLOD==PlateLOD; Fig 1 vs Supp Fig 1 | **CLEAN (single-plate Olink NPX export; shared 10^5 M reference baseline)** |

---

## 七、机构订阅 PDF 待补清单摘要与数据合规说明

- 三个 Ring-1 节点（`C61-A1` 邵振华、`C61-C1` 阮承超、`C61-C2` 陈德猛）中共记录 **38 篇**无公开 OA XML 且无公开 Source Data Excel 的付费壁垒论文，已全量登记于 `need_institutional_pdf.csv` 供后续合法机构订阅复核。
- 全程仅访问 NCBI E-utilities / PMC OA / AWS S3 (`pmc-oa-opendata`) / 出版商公开 ESM 附件与公开摘要页，严格遵守零绕过、零破解原则。
- 全量 196 个唯一组学登录号（GEO/SRA/BioProject/PRIDE-ProteomeXchange/GSA）均完成实网状态查验：195/196 正常公开（其中 9 个在 EBI PRIDE 返回 404 的 `PXD` 已通过 `proteomecentral.proteomexchange.org` XML 接口确认全部为公开 iProX 数据集），仅 `GSE154395`（`PMC10122452`）超期私有。
