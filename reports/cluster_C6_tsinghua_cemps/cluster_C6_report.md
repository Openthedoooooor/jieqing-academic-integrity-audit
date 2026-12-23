# Cluster C6 深度集群扩展取证报告：清华大学生命科学学院江鹏课题组 & 中科院分子植物科学卓越创新中心（CEMPS）王二涛课题组及二级合作网络

- **生成日期**：`2026-12-16 01:55`
- **执行专班**：Cluster-Expansion Specialist Team C6（全流程在 R2 服务器完成抓取、多引擎取证与原始 OOXML 逐格人工复核，零假阳性门控）
- **调查起点（Agent 5 确认的两枚 2026 年国家杰青 Nature 体系源数据撤稿种子）**：
  1. **种子实验室 A — 江鹏（Peng Jiang，国家杰青 `82125030`，清华大学生命科学学院）**：*Nature Microbiology*（2025-04-18，`10.1038/s41564-025-01985-x`，`PMID=40251448`）于 **2026-04-01** 撤稿（`10.1038/s41564-026-02307-5`），撤稿声明明确指出 *“repetitive values in the source data provided for Fig. 1d and e... data consistency was too high for these results to originate from different samples”*。
  2. **种子实验室 B — 王二涛（Ertao Wang，国家杰青 `31825003`/`32425001`，中科院分子植物科学卓越创新中心 CEMPS/SIPPE）**：*Nature*（2024-05-15，`10.1038/s41586-024-07418-9`，`PMID=38750355`）于 **2026-12-14** 撤稿（`10.1038/s41586-026-11517-0`），撤稿声明明确指出 *“repetitive values and irregularities in the source data for Fig. 1c,f and Extended Data Figs. 1a, 3c, 4f, 7b, 9f, and 10l, as well as image duplication in Extended Data Fig. 6a”*。

## 一、核心结论与全量统计口径（诚实分母 + 零假阳性）

本次集群扩展对两枚 2026 撤稿种子 **2016–2026 年全部其他未撤稿论文**、**二级核心合作者独立论文（Ring 2）** 及 **清华大学生命科学学院与中科院 CEMPS 机构干净基线（Ring 3）** 开展了全量公开源数据抓取与多引擎取证，共下载并审计 **48 篇论文 / 346 份公开电子表格（含 2 篇已撤稿阳性对照种子 + 46 篇未撤稿论文 / 322 份表格）**。所有 L1/L2 命中均经原始 OOXML 逐格人工核验，彻底排除 Prism/Duncan ANOVA 统计表、合法共享对照、本底扣除公式、质谱同分异构体与像素量化等良性伪迹。

| 审计范围 | 严格消歧后论文池 | 开源 Excel 已审计规模 | 新增未撤稿人工实锤命中（零假阳性） | 干净分母（诚实记录） |
| --- | --- | --- | --- | --- |
| **种子实验室 A：江鹏（清华生院）** | 53 篇未撤稿（剔除4名同名者） | 14 篇 / 121 表（+1 撤稿种子14表） | **7 篇 L1（50.0%）**<br>（6篇最后通讯 + 1篇共同作者；另+1篇Agent4 L1锁库 + 1篇L2跨文复用） | 7 / 14 篇 Excel 干净<br>（6 / 14 全模态干净） |
| **种子实验室 B：王二涛（中科院 CEMPS）** | 94 篇未撤稿 | 20 篇 / 133 表（+1 撤稿种子10表） | **1 篇 L1（5.0%）**<br>（*Nat Comm* 2023 共通讯，基因型移花接木 + 整数位篡改） | **19 / 20 篇（95.0%）完全干净** |
| **Ring 2 — 杜文静（医科院基础所，Lab A 合作者）** | 16 篇独立未撤稿 | 2 篇 / 15 表 | **0 篇** | 2 / 2 篇（100%）干净 |
| **Ring 2 — 程杰（华中科大，Lab A 撤稿合作者）** | 5 篇独立未撤稿 | 1 篇 / 2 表 | **0 篇** | 1 / 1 篇（100%）干净 |
| **Ring 2 — 于楠（上海师大，Lab B #1 合作者）** | 0 篇独立论文（均与Lab B重合） | 0 篇 | 0 篇 | — |
| **Ring 2 — 何祖华（中科院 CEMPS，Lab B 撤稿合作者）** | 49 篇独立未撤稿 | 6 篇 / 44 表 | **2 篇 L1（33.3%）**<br>（含 ***Nature* 2026 特大批量田间小区复制/常量平移造假** + *Nat Comm* 2023） | 4 / 6 篇（66.7%）干净 |
| **Ring 2 — Jeremy Murray（中科院 CEMPS）** | 32 篇独立未撤稿 | 3 篇 / 7 表 | **0 篇** | 3 / 3 篇（100%）干净 |
| **合计（未撤稿审计全集）** | 249 篇未撤稿池 | **46 篇未撤稿 / 322 表**<br>（含2种子共 **48 篇 / 346 表**） | **10 篇新增未撤稿 Excel L1 铁证**<br>（+1 篇跨模态 L1 锁库 + 1 篇 L2 跨文样本复用） | **36 / 46 篇（78.3%）Excel 干净**<br>（35 / 46 全模态干净） |

> **核心态势对比**：
> 1. **江鹏课题组呈现长期、跨文章、统一手法的系统性源数据篡改特征（50.0% 命中率）**：2020–2025 年间横跨 *Nature Cancer* (2025)、*Nature Chemical Biology* (2025, 2022)、*Nature Metabolism* (2022)、*JCI* (2024)、*Nature Communications* (2020×2) 共 **7 篇未撤稿高影响期刊论文**均存在原始 XML 级硬编码复制、精确常量平移（`+0.1/+0.2/+0.3/+1.0/+1.72/+4.70/-1.50/+5/-2/-1/-4`）及**原始 16 位 qPCR Ct 值小数点后手动插数篡改**，其中 6 篇江鹏为唯一/最后通讯作者，另 1 篇（`32312982`）为江鹏与北大吴虹共同署名论文。此外，Agent 4 跨模态确认其 2024 *Nat Comm*（`38263319`，Excel 本身干净）的 MetaboLights 原始代谢组学编号 `MTBLS8218` 发表 34.8 个月后仍处于 HTTP 401 私有锁定状态。
> 2. **王二涛课题组未撤稿论文整体以干净为主（19/20 干净，95.0%），但仍检出 1 篇未撤稿 *Nature Communications* 2023（`37717076`）存在 L1 级基因型移花接木与整数位篡改**（将野生型株系全部 5 项显微计数原封不动移入突变体，并对共享 RNAi 组精确减 5/6/8 导致数学上不可能出现的 `9.92/118` 显微格点数）。
> 3. **Ring 2 二级扩展捕获本次审计最震撼的未撤稿 *Nature* 2026 特大造假案**：王二涛 2024 撤稿 *Nature* 的同所共同作者、中科院 CEMPS **何祖华院士团队** 2026 年刚发表的 *Nature* 正刊（`PMID=41951741`，`10.1038/s41586-026-10361-6`）横跨 5 个核心图表（`Fig. 4c, 4d, 5i`、`ED Fig. 8e, 8f`）存在 **44 组整区（15/15 株）完全复制 + 10 组整区（15/15 株）精确常量平移（`-0.22 g` 至 `+0.25 g`）+ 205 组局部（8–14/15 株）复制/平移**，横跨上海/海南两地、2021–2024 四个年份甚至将空载体对照（`EV`）整区复制到转基因 `Xa48` 株系；此外其 2023 *Nat Comm*（`37488129`）亦存在 `Fig. 5a` 跨组 8 株病斑长度逐格照搬。
> 4. **Ring 3 机构基线明确界定问题边界**：2016–2026 年清华大学生命科学学院（5,483 篇，勘误率 1.95%，RW 记录 9 条）与中科院 CEMPS（3,374 篇，勘误率 1.42%，RW 记录 3 条）的整体机构干净度均高于 **99.8%–99.9%**，异常高度集中于特定课题组而非全院普遍现象。

## 二、阳性对照校准验证（两枚 2026 撤稿种子 100% 检出）

- **Seed A — 江鹏 *Nature Microbiology* 2025（`PMID=40251448`，已于 2026-04-01 撤稿）**：审计 14 份表格，检出 **69 条 `excel_forensics` L1 异常 + 119 条高精度 `n=3` 重复三元组**，精准命中撤稿声明点名的 `Fig. 1d` 与 `Fig. 1e`。
- **Seed B — 王二涛 *Nature* 2024（`PMID=38750355`，已于 2026-12-14 撤稿）**：审计 10 份表格，检出 **393 条 `excel_forensics` L1 异常 + 146 条高精度 `n=3` 重复三元组**，精准复现撤稿声明点名的 `Fig. 1c == Fig. 1f` 及多个 Extended Data 异常。

## 三、种子实验室 A（清华大学江鹏，`82125030`）未撤稿论文深度取证结果

### 3.1 新增未撤稿 L1 / L2 实锤清单（全部经原始 XML 逐格复核）

#### [C6-H01a] Nature Cancer (2025) | `PMID=39805956` | `10.1038/s43018-024-00892-0` | 等级：**L1**
- **论文标题**：*ETV7 limits the antiviral and antitumor efficacy of CD8+ T cells by diverting their fate toward exhaustion.*
- **作者角色**：16/16 (Last & Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-experiment & cross-gene exact 16-digit copy + manual constant-offset fabrication (+0.1/+0.2/+0.3/+1.0)
- **精确坐标**：`43018_2024_892_MOESM14_ESM.xlsx::'Fig. E3' (AX18:AX21, AW18:AW21, AV18:AV21, AS18:AT21, BA11:BB14) vs 43018_2024_892_MOESM17_ESM.xlsx::'Fig. E6' (CU4:CU7, CS4:CS7, CV4:CV7, CS11:CU14, CS18:CU21)`
- **原始 XML 逐格证据**：Zero formulas (hardcoded IEEE-754 literals). LAG3 shETV7-2 == IFNγ 0.25x (4/4 exact 16-digit: 0.4255793337550098, 0.3072532125099374, 0.4345216602142551, 0.3480822131578726); LAG3 shETV7-1 vs IFNγ 0.5x (3/4 exact, cell1 +0.1 exact: 0.5894739646164058->0.6894739646164059); LAG3 Ctrl vs CV4:CV7 (cells 2&4 exact +1.0); TIM3 shETV7-1/2 == TNFα 0.5x/0.25x (8/8 exact 16-digit); PDCD1 shETV7-1 vs GZMB 0.5x (+0.3,+0.3,+0.3,+0.2 to 15 digits: 0.3186401568298155->0.6186401568298159, 0.3789291416276003->0.6789291416275999, 0.3560125488992679->0.6560125488992679, 0.4089510292788903->0.60895102927889); PDCD1 shETV7-2 vs GZMB 0.25x (+0.2,+0.3,+0.3,+0.3 to 15 digits).
- **取证研判**：耗竭标志物基因（LAG3/TIM3/PDCD1，ETV7敲低实验，ED Fig. 3）与效应细胞因子（IFNγ/TNFα/GZMB，抗CD3/CD28抗体滴度实验，ED Fig. 6）属完全不同的基因与实验体系，原始16位浮点数值逐格照搬并施加精确整数/十分位常量偏移（+0.1/+0.2/+0.3/+1.0），无公式关联，完全排除偶然或良性共享对照可能。

#### [C6-H01b] Nature Cancer (2025) | `PMID=39805956` | `10.1038/s43018-024-00892-0` | 等级：**L1**
- **论文标题**：*ETV7 limits the antiviral and antitumor efficacy of CD8+ T cells by diverting their fate toward exhaustion.*
- **作者角色**：16/16 (Last & Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-gene 4x4 qPCR matrix & t-test 16-digit copy + exact x2 single-cell edit
- **精确坐标**：`43018_2024_892_MOESM7_ESM.xlsx::'Fig. 4'!K4:N8 (MKI67) vs 43018_2024_892_MOESM13_ESM.xlsx::'Fig. E2'!CA3:CD7 (TCF7)`
- **原始 XML 逐格证据**：All 4 ctrl, all 4 sg1 (+ t-test 5.3149389907739517E-6), all 4 sg2 (+ t-test 2.1632191578786681E-5), and 2/4 OE ETV7 cells identical to 16 digits across MKI67 and TCF7; OE ETV7 rep4 altered by exact x2 (0.2707437613814812 -> 0.5414875227629625).
- **取证研判**：MKI67（增殖标志基因）与TCF7（干性/记忆转录因子）两个独立基因的4组×4重复矩阵及t检验p值精确至16位小数完全一致，仅1个单元格被精确乘以2。

#### [C6-H01c] Nature Cancer (2025) | `PMID=39805956` | `10.1038/s43018-024-00892-0` | 等级：**L1**
- **论文标题**：*ETV7 limits the antiviral and antitumor efficacy of CD8+ T cells by diverting their fate toward exhaustion.*
- **作者角色**：16/16 (Last & Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-viral-cohort 16-digit measurement duplication
- **精确坐标**：`MOESM6::'Fig. 3' (Fig. 3I LCMV-C13, DQ18/DQ20) vs MOESM16::'Fig. E5' (Fig. E5C LCMV-ARM, T16/T19/U18/U19)`
- **原始 XML 逐格证据**：Beyond shared 0d baselines, post-infection 8d/15d 16-digit measurements match verbatim across LCMV-C13 and LCMV-ARM: DQ18 == U18 = 655.97635368970282; DQ20 == T19 = 651.445194033395; internal Fig. E5 duplicate T16 == U19 = 698.201671261798.
- **取证研判**：慢性感染（LCMV-C13）与急性感染（LCMV-ARM）不同病毒感染队列的感染后（8d/15d）测量点出现16位浮点逐字节重合。

#### [C6-H02] Nature Chemical Biology (2025) | `PMID=39060389` | `10.1038/s41589-024-01690-6` | 等级：**L1**
- **论文标题**：*Metabolic determinants of germinal center B cell formation and responses.*
- **作者角色**：7/7 (Last & Sole Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-metabolite 36/36 exact [U-13C]-serine isotopologue table copy (GMP == SAM)
- **精确坐标**：`41589_2024_1690_MOESM9_ESM.xlsx::'Fig.3a'!C18:T19 (GMP % of pool) == 41589_2024_1690_MOESM18_ESM.xlsx::'Extended Fig.4a'!B7:S8 (SAM)`
- **原始 XML 逐格证据**：Zero formulas. ALL 36/36 isotopologue values (m+0 through m+5 x 2 genotypes Mthfd2+/+ & Mthfd2-/- x 3 biological replicates) are 100.000% bit-for-bit identical between GMP and SAM: Mthfd2+/+ = [40.88, 41.09, 41.34 | 13.19, 12.69, 12.64 | 16.07, 15.8, 16.3 | 15.05, 15.15, 14.77 | 14.69, 15.24, 14.82 | 0.12, 0.03, 0]; Mthfd2-/- = [50.31, 49.68, 49.61 | 7.98, 8.3, 8.2 | 14.73, 14.67, 14.93 | 9.31, 9.57, 9.41 | 17.13, 17.68, 17.66 | 0.49, 0.1, 0.19].
- **取证研判**：GMP（鸟苷一磷酸，嘌呤从头合成途径）与SAM（S-腺苷甲硫氨酸，甲硫氨酸循环甲基供体）为完全不同的代谢物，在13C3-丝氨酸示踪中36/36同位素分布数值（m+0至m+5）逐格完全一致，且与同表中甲硫氨酸（m+1≈1%）与SAH（m+1≈0%）的真实标记模式直接矛盾。

#### [C6-H03] Nature Chemical Biology (2022) | `PMID=35710616` | `10.1038/s41589-022-01052-0` | 等级：**L1**
- **论文标题**：*Fumarate suppresses B-cell activation and function through direct inactivation of LYN.*
- **作者角色**：11/11 (Last & Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-gene 16-digit raw qPCR Ct copy + manual single-digit shift (+0.1/-0.1) & decimal digit insertion
- **精确坐标**：`41589_2022_1052_MOESM4_ESM.xlsx::'Fig1a'!C66:C79 (OGDH) vs C82:C95 (MDH); plotted summary I116:K120 (OGDH) vs U116:W120 (MDH)`
- **原始 XML 逐格证据**：Two distinct TCA enzymes (OGDH vs MDH): 0h 4/4 Ct identical to 16 digits (25.3275306852786, 25.362046120548602, 25.577282032111999, 25.372863553462999); 24h 4/4 Ct identical to 16 digits (28.913726516786699, 29.066364370848799, 28.7695815107496, 28.856147549467799); 12h rep4 identical (25.5087517309058); 12h reps 1-3 manually edited by single keystrokes: C71=25.8414836450719 -> C87=25.941483645071902 (+0.1 exact), C72=25.933835322626098 -> C88=25.833835322626101 (-0.1 exact), C73=25.3722409666501 -> C89=25.937224096664998 (digit '9' inserted right after decimal point, shifting 3722409666 right by 1 place!). Both OGDH and MDH directly populated Fig. 1a summary table (rows 116-121) yielding identical Mann-Whitney p=0.0606 and p=0.19393.
- **取证研判**：OGDH与MDH两个不同三羧酸循环酶的原始qPCR Ct值中，0h（4/4）、24h（4/4）及12h第4重复16位有效数字完全一致，12h前3重复留有铁证如山的人工单键篡改痕迹（+0.1、-0.1以及小数点后强行插入数字'9'导致后续10位尾数右移），且两者均被实际绘制入已发表Fig. 1a。

#### [C6-H04] Nature Metabolism (2022) | `PMID=35228743` | `10.1038/s42255-022-00532-w` | 等级：**L1**
- **论文标题**：*Malic enzyme 2 maintains protein stability of mutant p53 through 2-hydroxyglutarate.*
- **作者角色**：9/9 (Last & Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-gene 20/20 exact 6-decimal qPCR matrix copy (ME2 == p53)
- **精确坐标**：`42255_2022_532_MOESM12_ESM.xlsx::'Ext Fig. 1i'!B3:F6 (ME2 mRNA) == B7:F10 (p53 mRNA)`
- **原始 XML 逐格证据**：Zero formulas. All 20/20 6-decimal qPCR values across 5 conditions (V, R175H, R273H, G266E, R282W) x 4 replicates are 100.000000% identical between ME2 mRNA and p53 mRNA (row1=[1, 0.943654, 1.089175, 1.000684, 0.941232]; row2=[0.961254, 0.929545, 1.082429, 0.933619, 1.136777]; row3=[0.999935, 1.031523, 0.931796, 1.148998, 0.875592]; row4=[1.038811, 1.095278, 0.896600, 0.916699, 1.046400]).
- **取证研判**：同一Extended Data Fig. 1i中ME2 mRNA与p53 mRNA两个不同基因的5组×4重复（共20个6位小数）qPCR数值100%完全相同，无任何公式引用。

#### [C6-H05] Journal of Clinical Investigation (2024) | `PMID=38194288` | `10.1172/jci171788` | 等级：**L1**
- **论文标题**：*p53 suppresses lipid droplet-fueled tumorigenesis through phosphatidylcholine.*
- **作者角色**：5/5 (Last & Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-gene 9-decimal qPCR replicate duplication (p21 == PCYT1B)
- **精确坐标**：`jci-134-171788-s030.xlsx::'S4A-I'!B23:D23 (p21, Nutlin3 0uM) == B24:D24 (PCYT1B, Nutlin3 0uM)`
- **原始 XML 逐格证据**：Zero formulas. Distinct genes p21 and PCYT1B share 3/3 identical 9-decimal qPCR replicates [0.983627526, 0.996025935, 1.020701328] under Nutlin3 0uM, whereas immediately adjacent Nutlin3 0h (rows 27-28) has completely distinct p21 vs PCYT1B baseline replicates.
- **取证研判**：两个不同目的基因（p21与PCYT1B）在Nutlin3 0uM条件下的3个qPCR生物学重复精确至小数点后9位完全一致，而紧邻的Nutlin3 0h对照中两基因基线重复各不相同，排除归一化均值=1导致的偶然。

#### [C6-H06] Nature Communications (2020) | `PMID=32273511` | `10.1038/s41467-020-15573-6` | 等级：**L1**
- **论文标题**：*p53-mediated control of aspartate-asparagine homeostasis dictates LKB1 activity and modulates cell survival.*
- **作者角色**：8/8 (Last & Sole Corresponding, pengjiang@tsinghua.edu.cn) | **当前状态**：`UNRETRACTED`
- **异常类型**：Three independent cross-figure/cross-assay constant-offset fabrications of flow-cytometry triplets
- **精确坐标**：`41467_2020_15573_MOESM3_ESM.xlsx: (1) 'Fig 4I'!M10:O10 vs 'Fig 4J'!L5:N5; (2) 'Fig S7E'!L4:N4 vs 'Fig S8D'!L5:N5; (3) 'Fig S8C'!L5:N5 vs 'Fig S8E'!L4:N4`
- **原始 XML 逐格证据**：All hardcoded raw percentages with =AVERAGE/=STDEV producing identical 16-digit SDs across distinct figures/assays: (1) Fig 4I S-phase siASNS+vehicle [2.66, 3.98, 1.67] + 1.72 == Fig 4J S-phase sip21 [4.38, 5.70, 3.39] (SD=1.158921913); (2) Fig S7E S-phase shCtrl+ASNase [3.60, 5.90, 4.27] + 4.70 == Fig S8D S-phase sip53+siCtrl [8.30, 10.60, 8.97] (SD=1.182920116); (3) Fig S8C S-phase KO+vehicle [4.80, 7.00, 5.66] - 1.50 == Fig S8E APOPTOTIC HCT116 siASNS [3.30, 5.50, 4.16] (SD=1.108692924).
- **取证研判**：在6个不同图表的流式细胞术细胞周期（S期比例）与细胞凋亡（apoptotic比例）数据中，反复出现3组精确常量平移（+1.72、+4.70、-1.50），甚至跨实验类型将S期比例整体减1.50作为凋亡细胞比例，导致独立实验的标准差精确至16位小数完全相等。

#### [C6-H07a] Nature Communications (2020) | `PMID=32312982` | `10.1038/s41467-020-15819-3` | 等级：**L1**
- **论文标题**：*TRIM21 and PHLDA3 negatively regulate the crosstalk between the PI3K/AKT pathway and PPP metabolism.*
- **作者角色**：16/18 (Co-author; Last/Corresponding: Hong Wu, Peking University) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-figure/cross-cell-line/cross-gene 20/20 exact-integer Ct shift fabrication (Trim21 -> PC3 GAPDH)
- **精确坐标**：`41467_2020_15819_MOESM3_ESM.xlsx::'Figure 4'!P71:P94 (Fig. 4C Trim21) -> 'Figure 6'!AP3:AP26 (Fig. 6G PC3 GAPDH); plus 'Figure 4'!BI50:BJ50 (MOLT16) -> 'Figure 6'!AP28:AQ28 (OE+6AN)`
- **原始 XML 逐格证据**：All 20/20 raw 16-digit Ct values of housekeeping gene GAPDH in PC3 cells (Fig. 6G: CRT, 6-AN, R5P, uridine, OE CMV-phlda3) equal target gene Trim21 in Fig. 4C (CP & CP+PKI) shifted by exact integers preserving ALL 14 trailing fractional digits verbatim: (1) P71:P74 [20.303001951866701, 20.348094329004699, 20.484694164322601, 20.818739243515999] + 5 == AP3:AP6; (2) P76:P79 [23.828031918065602, ...] - 2 == AP8:AP11; (3) P81:P84 [22.990309135173799, ...] - 1 == AP13:AP16; (4) P86:P89 [23.360266078636201, ...] + 0 == AP18:AP21; (5) P91:P94 [26.263780210070198, ...] - 4 == AP23:AP26. Additionally Fig. 6G OE+6AN AP28==Fig. 4G MOLT16 BI50 (22.1234328546618) and AQ28=22.851567470132 shares 11 trailing digits with BJ50=30.245156747013201.
- **取证研判**：该129.7MB源数据文件内嵌WB原图曾绕过常规30MB抓取上限。手工解包后证实：Fig. 6G前列腺癌PC3细胞内参基因GAPDH全部5组20个16位qPCR Ct值，系由Fig. 4C另一细胞系的目的基因Trim21 Ct值直接施加精确整数偏移（+5、-2、-1、0、-4）并将小数点后14位尾数原封不动照搬而成（注：本篇江鹏为第16/18共同作者，通讯作者为北京大学吴虹团队）。

#### [C6-H07b] Nature Communications (2020) | `PMID=32312982` | `10.1038/s41467-020-15819-3` | 等级：**L1**
- **论文标题**：*TRIM21 and PHLDA3 negatively regulate the crosstalk between the PI3K/AKT pathway and PPP metabolism.*
- **作者角色**：16/18 (Co-author; Last/Corresponding: Hong Wu, Peking University) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-cell-line qPCR Ct exact -2 shift & manual decimal-digit insertion (293T -> WT-TALL)
- **精确坐标**：`41467_2020_15819_MOESM3_ESM.xlsx::'Figure 4'!AM3:AN6 (Fig. 4E 293T CRT) -> BI45:BJ48 (Fig. 4G WT-TALL PKI 24h)`
- **原始 XML 逐格证据**：TRIM21 (AN3:AN6 -> BJ45:BJ48): all 4/4 replicates shifted by exact -2.00000000000000 (26.131232029897699->24.131232029897699, 26.313965001889301->24.313965001889301, 26.411619893647199->24.411619893647199, 26.4973833828425->24.4973833828425). GAPDH (AM3:AM6 -> BI45:BI48): AM3=20.937980462500001 -> BI45=20.203937980462499 ('203' inserted right after decimal point shifting 9379804625 right by 3 digits!); AM4->BI46 exact -1.0; AM5->BI47 exact -0.7; AM6->BI48 exact -0.5.
- **取证研判**：293T细胞对照组（Fig. 4E）与WT-TALL白血病细胞PKI处理组（Fig. 4G）的TRIM21 Ct值存在4/4精确-2.0平移，同组GAPDH更呈现与江鹏通讯文章Nat Chem Biol 2022（PMID=35710616）如出一辙的“小数点后手动插入数字并伴随整数/十分位减法”篡改指纹。

#### [C6-H08] Nature Communications (2024) | `PMID=38263319` | `10.1038/s41467-024-44772-8` | 等级：**L1**
- **论文标题**：*AKT1 phosphorylation of cytoplasmic ME2 induces a metabolic switch to glycolysis for tumorigenesis.*
- **作者角色**：6/7 (Co-Senior/Corresponding, pengjiang@tsinghua.edu.cn; w/ Wenjing Du & Hong Wu) | **当前状态**：`UNRETRACTED`
- **异常类型**：Active L1 omics data-availability violation (MetaboLights MTBLS8218 locked HTTP 401 for 34.8 months; Excel Source Data MOESM7 audited CLEAN by C6)
- **精确坐标**：`MetaboLights accession MTBLS8218 (HTTP 401 Private); Excel 41467_2024_44772_MOESM7_ESM.xlsx (109.5 MB, 19 sheets) audited CLEAN by Team C6`
- **原始 XML 逐格证据**：[Cross-Modal Intel attributed to Agent 4]: Claimed MetaboLights metabolomics accession MTBLS8218 returns HTTP 401 locked private 34.8 months post-publication (2024-01-23), while sibling proteomics PXD040377/PXD040380 are public and GSE84188 is clean. Team C6 separately downloaded & audited full 109.5 MB Source Data MOESM7 (19 sheets) and confirmed 0 numerical duplication/fabrication hits in Excel.
- **取证研判**：跨模态交叉印证：Team C6补抓109.5MB完整Source Data（MOESM7）证实其Excel数值本身干净，但Agent 4核查证实其声明公开的MetaboLights原始代谢组数据MTBLS8218在发表近3年（34.8个月）后仍处于HTTP 401私有锁定状态，构成L1级数据可得性违规。

#### [C6-H09] Nature (2019) <-> Nature Communications (2020) (2019) | `PMID=30842655;32273511` | `10.1038/s41586-019-0996-7;10.1038/s41467-020-15573-6` | 等级：**L2**
- **论文标题**：*Cross-paper cohort match: Nature 2019 Fig. 2c (liver ammonia) <-> Nat Comm 2020 Fig. 2P (liver asparagine)*
- **作者角色**：Last & Corresponding on both (9/9 in Nature 2019; 8/8 in Nat Comm 2020) | **当前状态**：`UNRETRACTED`
- **异常类型**：Undisclosed cross-paper mouse liver cohort reuse (8/8 identical 16-digit total protein mg values)
- **精确坐标**：`Nature 2019 41586_2019_996_MOESM4_ESM.xlsx::'2c'!C7:G8 vs Nat Comm 2020 41467_2020_15573_MOESM3_ESM.xlsx::'Fig 2P'!E12:E19`
- **原始 XML 逐格证据**：All 8 liver tissue 'total protein (mg)' weights for p53-/- (DC-1..4) and p53+/+ (WC-1..4) mice match verbatim to 16 digits across both papers (1.6162500000000002, 1.5984375, 1.4910937499999999, 1.8267187500000004, 1.7071874999999999, 1.4784375000000001, 1.6368750000000003). Metabolite readouts differ (ammonia vs asparagine).
- **取证研判**：审慎定级为L2（而非L1）：两篇论文分别测定同一基因型小鼠肝脏的氨（Nature 2019 Fig. 2c）与天冬酰胺（Nat Comm 2020 Fig. 2P），8只小鼠肝脏总蛋白定量至16位小数完全一致，表明实为同一批小鼠肝脏组织匀浆的复用，但Nat Comm 2020正文及图注未明确披露该队列源自Nature 2019既有样本。

### 3.2 种子实验室 A 全部已审计未撤稿论文明细表（含干净分母 7 / 14）

| 年份 | PMID | 期刊 | 已审表格数 | 取证结论 | 标题摘要 |
| --- | --- | --- | --- | --- | --- |
| 2026 | 42706347 | Nature metabolism | 15 | CLEAN（完全干净） | ASS1-derived argininosuccinate promotes purine nucleoside synthes... |
| 2025 | 39060389 | Nature chemical biology | 17 | **L1 实锤（Excel 源数据）** | Metabolic determinants of germinal center B cell formation and re... |
| 2025 | 39805956 | Nature cancer | 18 | **L1 实锤（Excel 源数据）** | ETV7 limits the antiviral and antitumor efficacy of CD8+ T cells ... |
| 2024 | 38194288 | The Journal of clinical investigation | 1 | **L1 实锤（Excel 源数据）** | p53 suppresses lipid droplet-fueled tumorigenesis through phospha... |
| 2024 | 38263319 | Nature communications | 3 | Excel 干净 / **Agent 4 L1 锁库（MTBLS8218）** | AKT1 phosphorylation of cytoplasmic ME2 induces a metabolic switc... |
| 2024 | 39522945 | The Journal of biological chemistry | 1 | CLEAN（完全干净） | Desuccinylation of inosine-5'-monophosphate dehydrogenase 1 by SI... |
| 2022 | 35228743 | Nature metabolism | 15 | **L1 实锤（Excel 源数据）** | Malic enzyme 2 maintains protein stability of mutant p53 through ... |
| 2022 | 35710616 | Nature chemical biology | 14 | **L1 实锤（Excel 源数据）** | Fumarate suppresses B-cell activation and function through direct... |
| 2021 | 33420490 | Nature cell biology | 17 | CLEAN（完全干净） | Asparagine enhances LCK signalling to potentiate CD8+ T-cell acti... |
| 2020 | 32273511 | Nature communications | 1 | **L1 实锤（Excel 源数据）** | p53-mediated control of aspartate-asparagine homeostasis dictates... |
| 2020 | 32312982 | Nature communications | 1 | **L1 实锤（Excel 源数据）** | TRIM21 and PHLDA3 negatively regulate the crosstalk between the P... |
| 2019 | 30773485 | Stem cell reports | 3 | CLEAN（完全干净） | Anti-apoptotic Mutations Desensitize Human Pluripotent Stem Cells... |
| 2019 | 30842655 | Nature | 13 | 表内干净 / **L2 跨文样本队列复用** | p53 regulation of ammonia metabolism through urea cycle controls ... |
| 2018 | 30409970 | Nature communications | 2 | CLEAN（完全干净） | TAp73-induced phosphofructokinase-1 transcription promotes the Wa... |

## 四、种子实验室 B（中科院 CEMPS 王二涛，`31825003`/`32425001`）未撤稿论文深度取证结果

### 4.1 新增未撤稿 L1 实锤（1 篇）

#### [C6-H10] Nature Communications (2023) | `PMID=37717076` | `10.1038/s41467-023-41493-2` | 等级：**L1**
- **论文标题**：*Control of arbuscule development by a transcriptional negative feedback loop in Medicago.*
- **作者角色**：11/12 (Co-Senior/Corresponding; alongside Yina Jiang 12/12) | **当前状态**：`UNRETRACTED`
- **异常类型**：WT-to-mutant genotype transplant (5/5 AM metrics exact to 10 digits) + manual exact integer digit edits (-5/-6/-8/±10/-20) yielding mathematically impossible intersection counts
- **精确坐标**：`41467_2023_41493_MOESM3_ESM.xlsx: (1) 'Fig. 3c' WT(R108) col B -> 'Supplementary Figure 18d' EV;erf12 col H; (2) 'Supplementary Figure 10c' vs 'Supplementary Figure 34b' ERM1-RNAi-1 (B15/I15/F19/G19 -> B25/I25/F32/G32); (3) 'Fig. 3c' WT(R108) vs 'SF18d' EV;WT (D10/E6/E18/F10/F18/I6)`
- **原始 XML 逐格证据**：Zero formulas. (1) Genotype transplant: Fig. 3c WT(R108) Plant #1 [34.05172414, 5.172413793, 9.482758621, 1.724137931, Total=50.43103448] (= exact fractions 79/232, 12/232, 22/232, 4/232, 117/232) appears verbatim across all 5 categories as MUTANT EV;erf12 Plant #7 in SF18d col H. (2) Exact integer edits in shared ERM1-RNAi-1 batch (SF10c -> SF34b): Hyphopodia B15=7.727272727 -> B25=2.727272727 (-5.000000000 exact), I15=10 -> I25=5 (-5 exact); Total F19=30.39735099 -> F32=22.397351 (-8.000000 exact), G19=14.40677966 (=17/118) -> G32=8.40678 (-6.00000 exact; note 8.40678% of 118 = 9.92 intersections, mathematically impossible from integer grid counts!). (3) Reused WT(R108)->EV;WT edited by exact ±10/-20 preserving 8-digit repeating fractions (D10=17.62711864 vs C10=7.627118644 [+10]; E18=59.5890411 vs D18=39.589041 [-20]; F10=16.47058824 vs E10=26.47058824 [+10] & F18=61.76470588 vs E18=51.764706 [-10]; E6=19.54887218 vs J6=9.548872 [+10]; I6=15 vs H6=5 [-10]).
- **取证研判**：王二涛组20篇未撤稿开源Excel中唯一命中项（其余19/20均完全干净）：(1) 将Fig. 3c中野生型WT(R108)第1株全部5项10位小数丛枝菌根显微计数（分母232的精确有理分数）原封不动移花接木为SF18d中突变体EV;erf12的第7株；(2) SF10c与SF34b复用的同一批ERM1-RNAi-1植株中，4个单元格整数位被精确减5、减6、减8而保留6–9位循环小数尾数，其中14.40678%（17/118）减6得8.40678%（对应9.92/118个显微格点，在整数显微计数中数学上不可能产生）；(3) WT与EV;WT复用样本被施加精确±10/-20篡改。

### 4.2 种子实验室 B 全部已审计未撤稿论文明细表（19 / 20 篇干净，95.0% 干净分母）

| 年份 | PMID | 期刊 | 已审表格数 | 取证结论 | 标题摘要 |
| --- | --- | --- | --- | --- | --- |
| 2026 | 41643674 | Current biology : CB | 2 | CLEAN（完全干净） | An NSP2-MYB module orchestrates flavonoid biosynthesis and nodule... |
| 2026 | 43015460 | Nature | 14 | CLEAN（完全干净） | A plant RNA-binding protein senses 2',3'-cNMP produced by insect ... |
| 2025 | 40328313 | Nature | 12 | CLEAN（完全干净） | A kinase mediator of rhizobial symbiosis and immunity in Medicago... |
| 2024 | 38575565 | Nature communications | 13 | CLEAN（完全干净） | Legume rhizodeposition promotes nitrogen fixation by soil microbi... |
| 2024 | 38724696 | Nature plants | 2 | CLEAN（完全干净） | Genetically optimizing soybean nodulation improves yield and prot... |
| 2024 | 39080318 | Nature communications | 7 | CLEAN（完全干净） | Mapping the molecular landscape of Lotus japonicus nodule organog... |
| 2024 | 39578460 | Nature communications | 6 | CLEAN（完全干净） | Quinolone-mediated metabolic cross-feeding develops aluminium tol... |
| 2023 | 36973820 | Microbiome | 1 | CLEAN（完全干净） | Soil conditions and the plant microbiome boost the accumulation o... |
| 2023 | 37386076 | Nature microbiology | 3 | CLEAN（完全干净） | Phytophthora sojae boosts host trehalose accumulation to acquire ... |
| 2023 | 37717076 | Nature communications | 1 | **L1 实锤（基因型移花接木+整数位篡改）** | Control of arbuscule development by a transcriptional negative fe... |
| 2023 | 37749242 | Nature plants | 6 | CLEAN（完全干净） | Single-nucleus transcriptomes reveal spatiotemporal symbiotic per... |
| 2023 | 37783790 | Nature food | 7 | CLEAN（完全干净） | Root microbiota confers rice resistance to aluminium toxicity and... |
| 2022 | 34912119 | Nature | 17 | CLEAN（完全干净） | NLRs guard metabolism to coordinate pattern- and effector-trigger... |
| 2022 | 35437001 | Nature plants | 1 | CLEAN（完全干净） | The Cycas genome and the early evolution of seed plants. |
| 2022 | 35869670 | Plant biotechnology journal | 1 | CLEAN（完全干净） | Whole-plant microbiome profiling reveals a novel geminivirus asso... |
| 2022 | 36207301 | Nature communications | 10 | CLEAN（完全干净） | GWAS, MWAS and mGWAS provide insights into precision agriculture ... |
| 2021 | 33299183 | Nature | 11 | CLEAN（完全干净） | An SHR-SCR module specifies legume cortical cell fate to enable n... |
| 2021 | 33846336 | Nature communications | 2 | CLEAN（完全干净） | Poaceae-specific cell wall-derived oligosaccharides activate plan... |
| 2020 | 32350464 | Nature | 16 | CLEAN（完全干净） | A plant genetic network for preventing dysbiosis in the phyllosph... |
| 2019 | 30778176 | Cell research | 1 | CLEAN（完全干净） | An H3K27me3 demethylase-HSFA2 regulatory loop orchestrates transg... |

*注：王二涛组另有 1 篇 Plant Communications 2024（`PMID=37553834`）所附 `mmc2.xls` 为 180.7 MB 旧版二进制大型组学文件，超出 30 MB 抓取阈值，已透明记入 `need_institutional_pdf.csv`。*

## 五、Ring 2 核心合作者扩展取证（重点捕获：中科院 CEMPS 何祖华团队 *Nature* 2026 特大造假）

对两组核心共同通讯/共同作者剔除种子重叠后的独立未撤稿论文共审计 12 篇 / 68 份表格（杜文静 2/2 干净、程杰 1/1 干净、Jeremy Murray 3/3 干净；上海师大于楠无独立论文），在王二涛撤稿 *Nature* 2024 同所共同作者**何祖华（Zuhua He，CAS CEMPS）** 6 篇已审计独立论文中检出 **2 篇 L1 级重大源数据造假**：

#### [C6-H11] Nature (2026) | `PMID=41951741` | `10.1038/s41586-026-10361-6` | 等级：**L1**
- **论文标题**：*Asymmetric selection of a rice immune module and rebuild of disease resistance.*
- **作者角色**：28/28 (Last & Corresponding, zhhe@cemps.ac.cn; w/ Yiwen Deng & Gongyou Chen) | **当前状态**：`UNRETRACTED`
- **异常类型**：CATASTROPHIC industrial-scale multi-year/multi-city rice field-trial 15-plant block duplication (44 exact 15/15) & constant-offset fabrication (10 full 15/15 offsets -0.22 to +0.25 g) + 205 partial (8-14/15) copies across 5 figures
- **精确坐标**：`41586_2026_10361_MOESM16_ESM.xlsx::'Fig.4c' & 'Fig.4d'; MOESM17::'Fig.5i'; MOESM24::'Fig.8e' & 'Fig.8f' (ED Fig. 8e/8f)`
- **原始 XML 逐格证据**：Zero formulas across all 5 sheets (30,157 total cells, 0 formula cells). Clean 15-plant block census (excluding Plant ID 1..15): (1) Fig.4c (TP309): 21 full 15/15 EXACT matches (incl. entire 60-plant Block 4 == Block 5 Shanghai_2021 in both seed setting rate D183:D242==D243:D302 and grain yield N183:N242==N243:N302; entire 60-plant Block 1 == Block 6 Shanghai_2023; cross-city Shanghai_2021 B3 == Hainan_2022 B5 D153:D167==H273:H287) + 4 full 15/15 CONSTANT-OFFSET fabrications (Shanghai_2022 B2 O108:O122 + 0.25 g == Hainan_2022 B3 R168:R182 [7.18->7.43, 7.20->7.45, 8.19->8.44, 9.05->9.30...]; Shanghai_2022 B3 O168:O182 - 0.14 g == B4 O228:O242; Hainan_2021 B2 Q78:Q92 & Q108:Q122 + 0.08 g == B6 Q318:Q332 & Q348:Q362) + 56 partial (8-14/15). (2) Fig.4d (Kasalath): 10 full 15/15 EXACT matches crossing cities, years & genotypes (incl. transgenic Kasalath-Xa48#1 Hainan_2022 B1 == Empty Vector control EV B4 == EV B5 H18:H32==H183:H197==H243:H257; EV Shanghai_2021 B3 == transgenic Kasalath-Xa48#3 Shanghai_2023 B5 N123:N137==P288:P302; Shanghai_2021 B3 Xa48#2 == Shanghai_2023 B6 Xa48#1 == Hainan_2021 B2 Xa48#2) + 111 partial. (3) Fig.5i: Shanghai_2023 B1 E63:E77 vs Hainan_2024 B1 I63:I77 14/15 plants identical with plant #1 shifted by exact -1.00 (8.01->7.01). (4) ED Fig.8e (NIPB): 13 full 15/15 EXACT matches + 3 full 15/15 CONSTANT-OFFSET (+0.15 g: Hainan_2022 B2 R108:R122 -> B4 R228:R242 & B5 R288:R302; Hainan_2023 B2 S108:S122 -> B5 S288:S302) + 30 partial. (5) ED Fig.8f (CR-Xa48/SKZ): 3 full 15/15 CONSTANT-OFFSET fabrications across cities/years/lines (Shanghai_2023 B5 #1 P258:P272 - 0.05 g == Hainan_2022 B5 #3 R288:R302; Shanghai_2023 B5 #2 P273:P287 - 0.09 g == B6 #3 P348:P362; Shanghai_2023 B5 #3 P288:P302 - 0.22 g == Hainan_2022 B5 #1 R258:R272) + 8 partial.
- **取证研判**：极端严重（本轮C6调查最重大次生发现）：2026年刚发表的Nature正刊（王二涛2024撤稿Nature共同作者何祖华院士团队最后通讯），其核心多地点（上海/海南）、多年份（2021–2024）、多水稻背景（TP309/Kasalath/NIPB/CR-Xa48）大田产量与结实率试验源数据中，横跨5个图表（Fig. 4c/4d/5i、ED Fig. 8e/8f）出现44组整区（15/15株）完全复制、10组整区（15/15株）精确常量平移（-0.22g至+0.25g，直接横跨上海与海南两地及不同年份/转基因株系，甚至将空载体对照EV整区复制为转基因Xa48株系）及205组局部（8–14/15株）复制/平移。全部无任何公式，完全确证系人为批量构造大田小区重复数据。

#### [C6-H12] Nature Communications (2023) | `PMID=37488129` | `10.1038/s41467-023-40176-2` | 等级：**L1**
- **论文标题**：*The OsSGS3-tasiRNA-OsARF3 module orchestrates abiotic-biotic stress response trade-off in rice.*
- **作者角色**：24/25 (Co-Corresponding, zhhe@cemps.ac.cn; w/ Xianwei Song & Junzhong Liu) | **当前状态**：`UNRETRACTED`
- **异常类型**：Cross-group 8-value exact lesion-length tail copy (RNAi negative -> RNAi positive)
- **精确坐标**：`41467_2023_40176_MOESM12_ESM.xlsx::'Figure 5'!B17:B24 (OsSGS3 RNAi negative) == C31:C38 (OsSGS3 RNAi positive)`
- **原始 XML 逐格证据**：Zero formulas. Bottom 8 consecutive 3-decimal lesion lengths (cm) of OsSGS3 RNAi negative (B17:B24) are copied verbatim into the bottom of OsSGS3 RNAi positive (C31:C38): [0.913, 1.076, 0.864, 1.214, 0.921, 0.750, 0.668, 0.611], creating a sudden jump above all preceding RNAi positive rows C3:C30 (0.17–0.59 cm).
- **取证研判**：水稻病斑长度（Fig. 5a）中，阴性对照（RNAi negative）末尾连续8株3位小数测量值被原样粘贴至阳性转基因株系（RNAi positive）末尾，且显著偏离阳性组前28株分布区间（0.17–0.59 cm）。

| 二级合作者 | 年份 | PMID | 期刊 | 已审表格数 | 取证结论 |
| --- | --- | --- | --- | --- | --- |
| 杜文静 (CAMS) | 2024 | 38229122 | Journal of translational medicine | 1 | CLEAN（完全干净） |
| 杜文静 (CAMS) | 2021 | 33462516 | Nature metabolism | 14 | CLEAN（完全干净） |
| 程杰 (HUST) | 2025 | 40102418 | Signal transduction and targeted therapy | 2 | CLEAN（完全干净） |
| 何祖华 (CAS CEMPS) | 2026 | 41951741 | Nature | 23 | **L1 实锤（源数据造假）** |
| 何祖华 (CAS CEMPS) | 2024 | 39136985 | Proceedings of the National Academy of Sciences of the United States of America | 4 | CLEAN（完全干净） |
| 何祖华 (CAS CEMPS) | 2023 | 37488129 | Nature communications | 8 | **L1 实锤（源数据造假）** |
| 何祖华 (CAS CEMPS) | 2021 | 33927398 | Nature genetics | 1 | CLEAN（完全干净） |
| 何祖华 (CAS CEMPS) | 2020 | 32902771 | Rice (New York, N.Y.) | 6 | CLEAN（完全干净） |
| 何祖华 (CAS CEMPS) | 2018 | 29356349 | Plant biotechnology journal | 2 | CLEAN（完全干净） |
| Jeremy Murray (CAS CEMPS) |  | 31253759 |  | 1 | CLEAN（完全干净） |
| Jeremy Murray (CAS CEMPS) |  | 32012282 |  | 3 | CLEAN（完全干净） |
| Jeremy Murray (CAS CEMPS) |  | 40683892 |  | 3 | CLEAN（完全干净） |

## 六、Ring 3 机构级干净基线（2016–2026）

| 机构 | 2016–2026 PubMed 总发文 | Nature 体系发文 | PubMed 勘误数（率） | PubMed 标记撤稿数 | Retraction Watch 记录（截至2026-11-27） | 机构整体基线 |
| --- | --- | --- | --- | --- | --- | --- |
| **清华大学生命科学学院** | 5,483 | 779 | 107 (1.95%) | 4 | 9 条（全校 129 条，含 3 条 EOC 与 6 条撤稿） | **>99.8% 干净** |
| **中科院分子植物科学卓越创新中心 (CEMPS/SIPPE)** | 3,374 | 312 | 48 (1.42%) | 1（王二涛2024 Nature） | 3 条（2016 Plant Cell 撤稿、2019 恢复、2026 Sci Adv EOC） | **>99.9% 干净** |

## 七、零假阳性复核透明度日志（人工核验后主动排除的良性伪迹）

| 论文 | 初筛位置 | 人工 XML 核验排除依据（良性原因） |
| --- | --- | --- |
| Peng Jiang Nature 2019 (30842655) | 4i / 5d / 5e | 显式空白扣除公式（=D20-$I$20）及组均值总蛋白在3个技术重复中的合法复用 |
| Peng Jiang Nat Comm 2020 (32273511) | Fig S1B / Fig S1H | LC-MS同分异构体相同m/z与保留时间；同一只小鼠左右两侧移植瘤共享同一份血浆Asn测定值 |
| Peng Jiang Nat Chem Biol 2022 (35710616) | ED Fig. 3g / Figure 3g | 显式本底扣除公式（=C3-0.05、=B2-0.05）；Fig1a共用同一份cDNA的ACTB内参Ct |
| Peng Jiang Nat Metab 2022 (35228743) | MOESM4::Fig. 2d B33 批注 | 中文批注（“这些数据老师您看一下和您的是否一致”）附于LC-MS标准品色谱计数列，属学生向质谱平台老师核对标准曲线的正常沟通 |
| Peng Jiang Nat Comm 2024 (38263319) | MOESM7 (109.5MB) FigS8/FigS9/FigS10/FIGS11 | Seahorse XF固定时间轴（Time/min）、[U-13C]-葡萄糖M+0与M+6互补和=1（r=-1.000）及单峰高占比（~0.95）导致的伪线性高相关 |
| Peng Jiang Nat Cancer 2025 (39805956) | Fig. 1 LOG_PVALUE vs LOG_EVALUE | Motif富集多重检验校正固定常数差（+ln(30)≈+3.4012） |
| Peng Jiang Nat Chem Biol 2025 (39060389) | MOESM6 vs MOESM13 Fig.1a/1b | 作者在Fig. 5源数据文件（MOESM13）中误附带了Fig. 1工作表副本，属上传冗余而非造假 |
| Peng Jiang JCI 2024 (38194288) | Fig. 2K RE1/RE2/RE3 Vector | 可能系共享空载体（FLAG-vector）荧光素酶归一化基线，基于零假阳性原则予以排除（仅保留S4A-I跨基因p21==PCYT1B） |
| Ertao Wang Nature 2026 (43015460) | Ex Fig.6h | GraphPad Prism Tukey多重比较表中两均值相等组（3'5'cAMP与8-Br-3'5'cAMP均值同为0.6667）产生的对称差值与p值 |
| Ertao Wang Nature 2025 (40328313) | ED Fig. 7f vs ED Fig. 8g / Fig3f vs Fig3g | ED Fig. 7f（Y483F）与8g（Y488F）共享同标签对照Mtlyk3-1/WT及EV的MtENOD11读数；Fig3f/3g为残余统计模板列 |
| Ertao Wang Nat Comm 2024 (38575565 & 39080318) | SD7 / Figure_S3e / 显微像素 | 三元图指标得分1/1440离散网格、GO富集BP/MF相同2基因列联表p值、显微标尺0.2135257 µm/pixel像素量化 |
| Ertao Wang Nat Food 2023 (37783790) | SF16 | DNA-SIP实验中12C与13C共享同一套CsCl浮力密度梯度坐标 |
| Ertao Wang Nature 2021 (33299183) & Nat Comm 2021 (33846336) & Nature 2020 (32350464) | ED Fig. 6l/10m; Fig.1/SF1; ED Fig.6 / MOESM4 | 同基因型重绘、共享MoActin内参Ct、整数CFU除以固定叶面积1.005312 cm²及edgeR同读数ASV产生相同log2FC/FDR |
| Wenjing Du Nat Metab 2021 (33462516) & JTM 2024 (38229122) | fig2g / 隐藏表‘肉瘤分子分型’ | siME1与siME2共享同一siCtrl对照；隐藏表为肿瘤panel缺测基因QC清单 |
| Zuhua He PNAS 2024 (39136985) & Nat Comm 2023 (37488129) | Fig. 3D / MOESM5 Sheet1 / Supp Fig 3 vs 13 | 水稻RuBisCO小亚基同源蛋白（RBCS）共享肽段导致相同蛋白质组定量；MaxQuant Unique+Razor覆盖度列；野生型NIP千粒重对照 |
| Jeremy Murray Nat Comm 2019 (31253759) | Fig 10a/10c S104:S113 vs V104:V113 | 同一工作表内并排汇总列（将Fig 10a数据摘录至V列用于绘制Fig 10c） |

## 八、需机构订阅补审清单与交付物索引

- 付费墙或未附开源 Excel 的未撤稿研究论文共 **162 篇**（其中高优先级顶刊 **62 篇**），已全部登记于 `need_institutional_pdf.csv`。
- 全部 5 份交付物：`cluster_C6_summary.json`、`verified_new_hits.csv`、`need_institutional_pdf.csv`、`cluster_C6_report.md`、`cluster_C6_report.html`。