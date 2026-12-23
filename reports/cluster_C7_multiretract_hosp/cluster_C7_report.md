# Cluster C7 专项取证审计报告：高责任多撤稿 / 2026顶刊撤稿附属医院杰青课题组未撤稿论文源数据与统计核查

> **报告生成时间 (UTC)**：2026-12-15T17:43:59Z  
> **审计团队**：Cluster-Expansion Specialist Team C7（R2 服务器独立取证流水线，严格零误报人工逐格复核闸门）  
> **审计对象**：4 个高责任多撤稿 / 2026 顶刊撤稿 C9/985 附属医院杰青课题组（2018–2026 年全部**未撤稿**论文，严格单位锚定消歧）

## 一、执行摘要与核心结论

本次审计针对前期种子发现的 4 个具有**高责任撤稿记录**（通讯/第一作者多篇图像或数据造假撤稿，或 2026 年 *Nature Communications* 新近撤稿）的附属医院杰青课题组，对其 2018–2026 年发表的其余**未撤稿**文献开展全量单位锚定抓取、公开 Source Data 电子表格（`.xlsx`/`.xls`）深度数学与底层 OOXML 取证（含同文内 + 同课题组跨论文比对）、开放获取 XML 的 `statcheck` 统计一致性扫描，并对所有候选信号执行**零误报人工逐格复核**。

### 关键量化结论（严格区分模态，零重复计数）

1. **严格消歧语料库**：从 PubMed 原始检索 706 篇 2018–2026 文献中，通过作者级 `<AffiliationInfo>` 精确剔除 **79 篇同名异人论文**（含同医院异科室同名学者，如武汉协和医院胸外科/泌尿外科同名 Lili Chen、邵逸夫医院肿瘤学同名 Xinyang Hu）、29 篇更正/勘误通知与 **4 篇已撤稿论文**，确立 **594 篇未撤稿目标论文**。
2. **Team C7 源数据（Source Data）独立审计结果**：
   - 共抓取并完成全套零误报取证扫描 **74 篇含公开 Excel 源数据的未撤稿论文（295 个 `.xlsx`/`.xls` 文件）**，以及 **386 篇 OA 全文 XML**（`statcheck` 扫描均未出现 APA 格式 `stat(df)=val` 统计三元组，决策错误为 0）；另有 **201 篇付费墙无公开源数据论文**登记至 `need_institutional_pdf.csv`。
   - 在 74 篇可审源数据论文中，**逐格人工确证 5 篇全新未撤稿 L1 铁证（Smoking-Gun）造假论文**（占可审 XLSX 论文 **6.76%**，其中 **4 篇由目标杰青 PI 担任通讯/最后作者**，含 **2026 年 *Nature* 1 篇、2025 年 *Nature Cardiovascular Research* 1 篇、2024 年 *Nature Metabolism* 1 篇、2019 年 *Nature Communications* 1 篇**，以及同心内科团队中作者 *Nature Communications* 2023 1 篇）与 **1 篇 L2 质控预警论文**（2026 年 *Nature Cell Biology* 源数据残留未删除的中文内部批注质疑组别与数据标错）。
   - 其余 **68 / 74 篇（91.89%）** 源数据论文经人工复核确认为**干净（CLEAN）**，同课题组跨论文 Excel 重复扫描确认 **0 例**真实跨文源数据造假。
   - **诚实分母记录**：**谢辉（Hui Xie）课题组在 14 篇（51 个文件）公开 Excel 源数据中确认 0 篇 L1/L2 异常（14/14 CLEAN）**——其 2026 *Nature Aging* 自动化候选偏移经人工还原为固定 ROI 面积 `0.3128405 mm²` 整数网格量化效应，已严格否决。
3. **跨模态情报整合（Agent 3 Wave-2 R1 Seek & Blastn v1.1 + ICLAC v14，单独计数不混入 C7 源数据）**：
   - Agent 3 在 R1 引物/细胞系扫描中额外于本集群发现 **5 篇未撤稿 L1 引物错误 / 误用细胞系论文**（谢辉组 **4 篇**，含 `PMC11344439` 与 `PMC12781770` 跨文复用错误 `ACTA2→ACTA1` 引物及 2026 年未披露 `L-02/HeLa`；陈莉莉组 **1 篇** `PMC13634475` 2026 *Adv Sci* `IL12B→IL23A` 引物错误）。
   - 经逐一核验，上述 5 篇论文在 AWS S3 / PMC 均**无公开 Excel 源数据（0 表格）**，与 C7 源数据审计集合**零重叠**。
   - **跨模态总览**：将 C7 源数据审计与 Agent 3 引物/细胞系审计合并审视，**全部 4/4（100%）高责任多撤稿附属医院杰青课题组均在未撤稿 2019–2026 文献中检出全新 L1 级硬异常**（跨模态去重合计 **10 篇未撤稿 L1 论文 + 1 篇 L2 质控预警**）。

## 二、四课题组全量审计分母与发现总览表

| 杰青 PI（资助号） | 依托医院 | 既往高责任撤稿种子 | PubMed 原始(2018-26) | 剔除同名/通知/已撤 | 未撤稿保留 | OA XML (`statcheck`) | 公开 XLSX 论文 / 文件数 | **C7 源数据 L1（通讯）** | **C7 L2** | C7 CLEAN XLSX | C7 L1 检出率 | 待购 PDF | Agent 3 跨模态 BLAST/ICLAC L1（零重叠） |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **谢辉 (Hui Xie)**<br>`82125023` | 中南大学湘雅医院 | 1 flagship 2026 corr retraction: Nat Commun 10.1038/s41467-022-29191-x (retracted 2026-08-27 via 10.1038/s41467-026-77218-4) | 150 | 49/1/1 | 99 | 71 (0 err) | 14 / 51 | **0** (0) | 0 | 14/14 | 0.0% | 27 | 4 |
| **陈莉莉 (Lili Chen)**<br>`31725011` | 华中科技大学同济医学院附属协和医院 | 3 corr retractions (2013): 10.3892/etm.2013.887; 10.1155/2013/438243; 10.1155/2013/578479 (Image/Data Duplication) | 111 | 5/5/0 | 101 | 62 (0 err) | 6 / 23 | **1** (1) | 0 | 5/6 | 16.7% | 38 | 1 |
| **胡新央 (Xinyang Hu)**<br>`82225004` | 浙江大学医学院附属第二医院 | 2 retractions: PLoS One 10.1371/journal.pone.0103587 (2014); Stem Cell Res Ther 10.1186/s13287-021-02519-y (2021) (Image/Data) | 119 | 25/2/1 | 91 | 53 (0 err) | 14 / 68 | **3** (2) | 0 | 11/14 | 21.4% | 34 | 0 |
| **徐瑞华 (Rui-Hua Xu)**<br>`82425048` | 中山大学肿瘤防治中心 | 2 corr retractions (2019): J Exp Clin Cancer Res 10.1186/s13046-019-1114-2; Cell Death Dis 10.1038/s41419-019-1652-8 (Image/Data Duplication) | 326 | 0/21/2 | 303 | 200 (0 err) | 40 / 153 | **1** (1) | 1 | 38/40 | 2.5% | 102 | 0 |
| **合计 (4 Labs)** | **4 所 C9/985 附属医院** | **8 篇既往高责任撤稿** | **706** | **79/29/4** | **594** | **386 (0 err)** | **74 / 295** | **5 (4)** | **1** | **68/74** | **6.76%** | **201** | **5** |

## 三、审计方法与零误报质量控制体系

1. **严格单位锚定消歧**：以 `"Last, First"[fau]` 联合医院/高校英文标准名称与杰青项目编号抓取 PubMed XML，并逐篇解析目标 PI 自身的 `<AffiliationInfo>`（避免仅按文章级单位误收跨校合著的同名学者）。对武汉协和医院陈莉莉额外过滤胸外科/泌尿外科同名学者；对浙大二院胡新央剔除邵逸夫医院/浙工大同音同名者；对湘雅医院谢辉剔除湘雅二/三医院及外院同名者。
2. **全渠道开放源数据抓取**：并行遍历 Nature Portfolio ESM（`nature.com/articles/...` HTML 源数据链接，覆盖 *Nature*、*Nat Metab*、*Nat Cell Biol*、*Nat Cardiovasc Res*、*Nat Commun* 等）、Springer/BMC ESM、以及 AWS S3 `pmc-oa-opendata` 补充表格与全文 JATS XML；同时针对 `retraction_watch.sqlite`（74,615 条，更新至 2026-11-27）及线上页面实时复核撤稿状态，确保全部 594 篇目标论文均为未撤稿。
3. **全栈源数据数学与底层 OOXML 取证**：对全部 295 个表格运行 `excel_forensics.py`（纵向/横向精确连续重复 `len≥4`、恒定偏移 `B=A+c`、线性放缩 `B=aA+b`）、自研增强检测器（恒定比例 `B=kA`、`0.1` 倍数小数尾重复）、`excel_formula_rng_hunter.py`（RNG/公式注入、Copy+Uniform-Jitter、对称三复本偏移）、底层 OOXML `<f>` 公式计数/隐藏工作表/隐藏行列/批注 XML 审计，以及**同课题组跨论文重复扫描**。
4. **零误报人工逐格复核闸门**：对所有自动化候选信号均直接调取 `openpyxl` 原始单元格、底层 XML `<f>` 标签、期刊原文图注（含 `n=` 样本量与实验分组定义）以及通讯作者清单进行人工核验，坚决剔除共享对照组、仪器 ADC/ROI 网格量化、标准曲线、同分异构体、商业图表模板隐藏页及未入图剪切板残留。

## 四、Team C7 源数据逐格确证新发现详情（5 篇 L1 铁证 + 1 篇 L2 质控预警）

### 【C7-01 | L1 铁证】陈莉莉（唯一通讯 & 最后作者）— *Nature Metabolism* (2024)

- **论文信息**：Shaoling Yu, ..., **Lili Chen*** (唯一通讯作者，华中科技大学同济医学院附属协和医院，NSFC 杰青 `31725011`)  
- **题目**：*Time of exercise differentially impacts bone growth in mice.*  
- **文献标识**：PMID `38806654` | DOI `10.1038/s42255-024-01057-0` | *Nature Metabolism* (2024) | 状态：**未撤稿**  
- **涉事源数据文件**：`42255_2024_1057_MOESM11_ESM.xlsx`（`Figure 5c`）、`42255_2024_1057_MOESM18_ESM.xlsx`（`Extended Data Figure 6c`, `Extended Data Figure 6e`）、`42255_2024_1057_MOESM6_ESM.xlsx`（`Figure 1e`, `Figure 1f`）；**三文件底层 OOXML 公式数 `<f>` 均为 `0`**。

#### 异常 1：两套完全独立的动物给药实验间，全部 60/60 个 micro-CT 测量值（`BV/TV`、`Tb.Th`、`Tb.N`）发生整表平移动手脚与实验组互换

根据 *Nature Metabolism* 原文图注，`Figure 5` 与 `Extended Data Figure 6` 为**两套完全独立的体内动物实验队列**：
- **`Figure 5`**：寡霉素 A（oligomycin A）**骨髓腔内注射（i.m.），剂量 `1 mg/kg/d`，运动前 5 分钟给药**（`n=5`）；
- **`Extended Data Figure 6`**：寡霉素 A **腹腔注射（i.p.），剂量 `15 mg/kg/d`（15 倍剂量），运动前 60 分钟给药**（`n=5`）。

然而将 `Figure 5c` 的 **`ZT21` 行** 与 `Extended Data Figure 6c` 的 **`ZT1` 行** 逐格比对发现，全部 20 只小鼠 × 3 项高精度 micro-CT 骨微结构指标（**60/60 单元格**）均保留了原值长达 **5–6 位小数** 的精确尾数，仅通过人工加减整数或 `0.1`/`0.01` 倍数、甚至**直接互换治疗分组**生成：

| 指标（精度） | 源位置 (`Figure 5c` i.m. `1 mg/kg/d`, `ZT21`) | 目标位置 (`ED Fig. 6c` i.p. `15 mg/kg/d`, `ZT1`) | 逐格原始数值示例（源 → 目标） | 精确差值（保留 5–6 位小数尾） |
|---|---|---|---|---|
| **BV/TV** (5dp, 20/20 鼠) | `B9:U9`（4 组共 20 只鼠） | `B7:U7`（4 组共 20 只鼠） | `37.91277 → 47.91277`；`42.85124 → 45.85124`；`44.80198 → 51.80198`；`36.64578 → 46.64578` | 全部 20 鼠差值为纯整数：`[10.0, 3.0, 10.0, 10.0, 4.0, 10.0, 0.0, 10.0, 10.0, 0.0, 7.0, 0.0, 4.0, 4.0, 2.0, 10.0, 4.0, 10.0, 10.0, 7.0]` |
| **Tb.Th** (6dp, 组别互换!) | `Exe + solvent` (`L14:P14`, 5 鼠) | **`Sed + oligmycin A`** (`G12:K12`, 5 鼠) | `[0.157764, 0.142017, 0.177577, 0.188639, 0.237016]` → `[0.257764, 0.242017, 0.277577, 0.288639, 0.337016]` | **5/5 精确 `+0.100000`**（6 位小数完全一致） |
| **Tb.Th** (6dp) | `Exe + oligmycin A` (`Q14:T14`, 4 鼠) | `Exe + oligmycin A` (`Q12:T12`, 4 鼠) | `[0.103627, 0.099728, 0.121952, 0.102859]` → `[0.253627, 0.249728, 0.271952, 0.252859]` | **4/4 精确 `+0.150000`**；其余 10 鼠以 `+0.10/+0.16/+0.21` 跨列平移并保留全部 6dp 尾数 |
| **Tb.N** (6dp, 组别互换!) | `Sed + solvent` (`B19:F19`, 5 鼠) | `Sed + solvent` (`B17:F17`, 5 鼠) | `[1.008038, 1.000211, 1.19181, 1.047168, 0.981919]` → `[0.708038, 0.700211, 0.89181, 0.747168, 0.681919]` | **5/5 精确 `-0.300000`** |
| **Tb.N** (6dp, 组别互换!) | `Exe + solvent` (`L19:P19`, 5 鼠) | **`Sed + oligmycin A`** (`G17:K17`, 5 鼠) | `[1.794179, 1.502406, 1.687767, 1.699435, 1.904646]` → `[1.094179, 0.802406, 0.987767, 0.999435, 1.204646]` | **5/5 精确 `-0.700000`** |
| **Tb.N** (6dp, 组别互换!) | `Sed + oligmycin A` (`G19:K19`, 5 鼠) | **`Exe + solvent`** (`L17:P17`, 5 鼠) | `[1.056356, 1.157441, 1.052096, 1.045053, 1.127607]` → `[1.056356, 0.857441, 1.052096, 1.045053, 0.927607]` | **差值 `[0, -0.3, 0, 0, -0.2]`**（6dp 尾数完全一致）；`Exe+oligmycin A` 差值 `[-0.1, 0, -0.1, -0.3]` |

#### 异常 2：腹腔注射寡霉素 A 组织学数据（`Extended Data Figure 6e`）系直接挪用无给药昼夜节律基线实验（`Figure 1e/1f`）并手工减去整百数

`Figure 1e/1f` 测量的是**未注射任何药物或溶剂**的 6 个昼夜时间点（`Sed` 及 `Exe_ZT1–ZT21`）生长板增殖区（PZ）与肥大区（HZ）高度；但 `Extended Data Figure 6e`（腹腔注射寡霉素 A/溶剂挽救实验）中几乎全部组别均直接复制 `Figure 1e/1f` 原值，或精确减去 `-10 / -40 / -100 / -130 / -150`（保留全部 3 位小数）：

| 指标 | 源组 (`Figure 1e/1f`，无给药基线) | 目标组 (`Extended Data Figure 6e`，i.p. 寡霉素 A) | 源值 (3 复本) | 目标值 (3 复本) | 手工差值 |
|---|---|---|---|---|---|
| PZ height | `Fig 1e Sed` | `ZT1 Sed + solvent` | `[371.964, 325.4, 364.022]` | `[371.964, 325.4, 364.022]` | **3/3 完全一致 (`0, 0, 0`)** |
| PZ height | `Fig 1e Exe_ZT1` | `ZT1 Exe + solvent` | `[445.177, 457.706, 451.573]` | `[435.177, 457.706, 451.573]` | `[-10, 0, 0]` |
| PZ height | `Fig 1e Exe_ZT5` | `ZT13 Sed + solvent` | `[413.706, 475.252, 466.864]` | `[413.706, 375.252, 366.864]` | `[0, -100, -100]` |
| PZ height | `Fig 1e Exe_ZT13` | `ZT13 Exe + solvent` | `[560.484, 592.787, 588.715]` | `[460.484, 480.55, 488.715]` | `[-100, -100]`（第 1、3 值精确 `-100`） |
| PZ height | `Fig 1e Exe_ZT17` | `ZT1 Exe + oligmycin A` | `[479.947, 517.852, 489.456]` | `[379.947, 345.405, 389.456]` | `[-100, ..., -100]`（首尾精确 `-100`） |
| PZ height | `Fig 1e Exe_ZT21` | `ZT13 Exe + oligmycin A` | `[466.82, 477.69, 491.302]` | `[366.82, 347.69, 341.302]` | **`[-100, -130, -150]`（3/3 保留 3dp 尾）** |
| HZ height | `Fig 1f Sed` | `ZT1 Sed + solvent` | `[273.066, 232.166, 252.873]` | `[273.066, 232.166, 252.873]` | **3/3 完全一致 (`0, 0, 0`)** |
| HZ height | `Fig 1f Exe_ZT9` | `ZT1 Exe + oligmycin A` | `[239.794, 250.316, 248.403]` | `[239.794, 250.316, 248.403]` | **3/3 完全一致 (`0, 0, 0`)** |
| HZ height | `Fig 1f Exe_ZT5` | `ZT1 Sed + oligmycin A` | `[237.727, 248.378, 299.956]` | `[237.727, 208.378, 199.956]` | **`[0, -40, -100]`（3/3 保留 3dp 尾）** |
| HZ height | `Fig 1f Exe_ZT17` | `ZT13 Sed + oligmycin A` | `[348.788, 364.228, 357.068]` | `[248.788, 264.228, 257.068]` | **`[-100, -100, -100]`（3/3 保留 3dp 尾）** |

### 【C7-02 | L1 铁证】胡新央（最后作者 & 共同通讯）— *Nature* (2026)

- **论文信息**：Xiaoying Li, ..., Yang Xu*, **Xinyang Hu*** (最后作者 & 共同通讯作者，浙江大学医学院附属第二医院，NSFC 杰青 `82225004`)  
- **题目**：*Engineered immunosuppressive dendritic cells protect against cardiac remodelling.*  
- **文献标识**：PMID `41951742` | DOI `10.1038/s41586-026-10346-5` | *Nature* (2026) | 状态：**未撤稿**  
- **涉事源数据文件**：`41586_2026_10346_MOESM5_ESM.xlsx`，工作表 `Extended data Figure 6`（`Figure 6h`，`R106:R111`，`B..U` 共 20 只小鼠，4 组 `Sham` / `I/R` / `VecDC` / `iCDC` 各 `n=5`），**底层 OOXML 公式数 `<f> = 0`**。

#### 取证事实：6 项独立血清细胞因子 ELISA 测定（IFN-γ、IL-6、TNF-α、IL-17A、IL-4、IL-10）坍缩为精确无公式仿射线性方程（`r = 1.0000000`）

原文图注 `Extended Data Fig. 6h` 明确声明该数据为通过独立 ELISA 试剂盒测定的 6 种小鼠血清细胞因子浓度（`pg/mL`）。在生物学与分析化学中，20 只独立小鼠的 6 种不同细胞因子浓度绝无可能在 5–6 位有效数字精度上满足精确线性方程；但在该零公式 Excel 中，多组细胞因子直接由另一细胞因子经仿射变换 `Y = a·X + b` 线性生成，最大残差仅约 `10⁻⁵`（完全落在四舍五入截断误差内）：

| 细胞因子线性关系 | 适用样本范围（共 20 鼠，索引 0..19） | 回归方程 `Y = a·X + b` | Pearson `r` | 最大绝对残差 `max |Y - Ŷ|` |
|---|---|---|---:|---:|
| **`IL-10` vs `IL-4`** | **18 / 20 鼠**（跨越全部 4 个实验组：`idx 1..18`） | `IL-10 = 0.912244 × IL-4 + 4.646903` | `1.0000000` | `6.73e-06` |
| **`IL-17A` vs `TNF-α`** | **15 / 20 鼠**（`idx 1,2,5..12,14..16,18,19`） | `IL-17A = 0.769345 × TNF-α + 49.260672` | `1.0000000` | `3.04e-05` |
| **`IL-10` vs `IFN-γ`** | **14 / 20 鼠**（跨越全部 4 组：`Sham` 5/5 + `I/R` 3/5 + `VecDC` 4/5 + `iCDC` 2/5） | `IL-10 = 0.962272 × IFN-γ + (-3.149206)` | `1.0000000` | `7.13e-06` |
| **`IL-4` vs `IFN-γ`** | **13 / 20 鼠**（跨越全部 4 组：`Sham` 4/5 + `I/R` 3/5 + `VecDC` 4/5 + `iCDC` 2/5） | `IL-4 = 1.05484 × IFN-γ + (-8.546077)` | `1.0000000` | `5.61e-06` |
| **`Sham` 组 4 因子一维坍缩** | **`Sham` 5 / 5 鼠**（`IFN-γ / IL-6 / IL-17A / IL-10`） | `IL-6 = 0.897257·IFN-γ + 25.372299`；`IL-17A = 2.774596·IFN-γ + 14.008883` | `1.0000000` | `1.58e-05` |
| **`I/R` 组 4 因子一维坍缩** | **`I/R` 5 / 5 鼠**（`TNF-α / IL-17A / IL-4 / IL-10`） | `IL-4 = 0.219366·TNF-α + (-5.209585)`；`IL-10 = 0.200115·TNF-α + (-0.105513)` | `1.0000000` | `1.70e-06` |

由于 6 项指标之间不存在任何 Excel 公式、亦非由同一标准品推算的衍生比率（如 `IL-4/IL-10` 之类），跨全部 4 个实验组 18/20 鼠的 `r=1.0000000` 仿射共线属于物理上不可能发生的源数据数学捏造。

### 【C7-03 | L1 铁证】胡新央（唯一通讯 & 最后作者）— *Nature Cardiovascular Research* (2025)

- **论文信息**：Guohua Li, ..., **Xinyang Hu*** (唯一通讯 & 最后作者，浙江大学医学院附属第二医院，NSFC 杰青 `82225004`)  
- **题目**：*Dynamic molecular atlas of cardiac fibrosis at single-cell resolution shows CD248 in cardiac fibroblasts orchestrates interactions with immune cells.*  
- **文献标识**：PMID `40148545` | DOI `10.1038/s44161-025-00617-1` | *Nature Cardiovascular Research* (2025) | 状态：**未撤稿**  
- **涉事源数据文件**：`44161_2025_617_MOESM24_ESM.xlsx`，工作表 `Extended Data Figure 6`（`Extended Data Figure 6a`：心梗后基线、3 天、7 天、14 天小鼠 7 器官 `CD248` mRNA RT-qPCR），**底层 OOXML 公式数 `<f> = 0`**。

#### 取证事实：整只小鼠跨时间点复制（12/12 非心脏器官 6 位小数完全一致）+ 仅对靶器官“心脏”精确手工加 `+0.500000` / `+0.600000`

心梗后第 7 天（`MI 7days`）第 5、6 号小鼠（`G17:H23`）的 7 器官 RT-qPCR 测量值被整体复制到第 14 天（`MI 14days`）第 3、4 号小鼠（`E24:F30`）：**其余 6 个非靶器官（共 12/12 单元格）至小数点后第 6 位 100% 逐位一致，唯独论文核心靶器官 `Heart` 被精确人工抬高 `+0.500000` 与 `+0.600000`**，直接排除了“误复制粘贴”的可能，构成蓄意篡改靶器官表达趋势的 L1 铁证：

| 器官 | `MI (7days)` Mouse #5 (`G17:G23`) | `MI (14days)` Mouse #3 (`E24:E30`) | 差值 (`E - G`) | `MI (7days)` Mouse #6 (`H17:H23`) | `MI (14days)` Mouse #4 (`F24:F30`) | 差值 (`F - H`) |
|---|---:|---:|---:|---:|---:|---:|
| **Heart** | **1.632323** | **2.132323** | **+0.500000** | **2.257329** | **2.857329** | **+0.600000** |
| Lung | 0.078915 | 0.078915 | +0.000000 | 0.08351 | 0.08351 | +0.000000 |
| Aorta | 0.298072 | 0.298072 | +0.000000 | 0.298397 | 0.298397 | +0.000000 |
| Liver | 0.009092 | 0.009092 | +0.000000 | 0.011025 | 0.011025 | +0.000000 |
| Kidney | 0.143042 | 0.143042 | +0.000000 | 0.137229 | 0.137229 | +0.000000 |
| Spleen | 0.025827 | 0.025827 | +0.000000 | 0.026532 | 0.026532 | +0.000000 |
| Intestinal tract | 0.001707 | 0.001707 | +0.000000 | 0.002168 | 0.002168 | +0.000000 |

### 【C7-04 | L1 铁证】胡新央（中间作者，同浙大二院心内科团队）— *Nature Communications* (2023)

- **论文信息**：Feng Gao, ..., **Xinyang Hu** (中作者), ..., Jian'an Wang*, Da-Zhi Wang*, Jinghai Chen*（通讯作者王建安系浙大二院心内科主任、胡新央长期合作者及既往撤稿合著者）  
- **题目**：*A defect in mitochondrial protein translation influences mitonuclear communication in the heart.*  
- **文献标识**：PMID `36949106` | PMCID `PMC10033703` | DOI `10.1038/s41467-023-37291-5` | *Nature Communications* (2023) | 状态：**未撤稿**  
- **涉事源数据文件**：`41467_2023_37291_MOESM3_ESM.xlsx`（**底层 OOXML 公式数 `<f> = 0`**），同一工作簿内存在 **4 处独立跨条件/跨指标整块完全重复**：

1. **`Supplementary figure 1` (`1A`, `Relative Mrps5 mRNA expression`)**：`Remote zone`（`B3:S3`，18 只鼠）与 `Border zone`（`B4:S4`，18 只鼠）**18/18 数值至小数点后 8 位完全一致**（如 `0.90121005, 1.16517256, 0.83379031, ...`）。
2. **`Supplementary figure 5` (`5L` / `5M` / `5N`)**：`5L LVID;s`（左室收缩末期内径，`B43:AI43`，34 鼠）与 `5M LV Vol;s`（左室收缩末期容积，`B47:AI47`，34 鼠）**34/34 数值至小数点后 6 位完全一致**（`1.037121, 1.075758, 1.223485, ...`）；且 `5N` 标为 `EF`（射血分数）却填入 `1.307–2.957` 毫米级内径数据。
3. **`Echocardiography` 表**：不同周龄、不同样本量的 `KO9w Mrps5 cKO (n=9)`（`U6:V17`）与 `KO10w Mrps5 cKO (n=4)`（`Y6:Z17`），全部 **12 项超声心动图指标的 MEAN 与 SEM（共 24 个 15 位浮点统计量）100% 逐位一致**。
4. **`Figure 1` (`48h Cox6b2`, `Log2 fold change`)**：去氧肾上腺素组 `PE_1..PE_4`（`AB70:AB73`）与异丙肾上腺素组 `ISO_1..ISO_4`（`AB74:AB77`）**4/4 复本至 7 位小数完全一致**（`-1.04378, -0.8142096, -0.5868203, -0.6891305`），而紧邻基因/时间点（`Nppa`、`12h/24h Cox6b2`、`Cox7a1`、`Cox7c`）在 PE 与 ISO 间均明显不同。

### 【C7-05 | L1 铁证】徐瑞华（共同通讯作者）— *Nature Communications* (2019)

- **论文信息**：Jialiang Zhang, ..., Rufu Chen*, **Rui-Hua Xu***, Jian Zheng*, Dongxin Lin*（共同通讯作者，中山大学肿瘤防治中心，NSFC 杰青 `82425048`）  
- **题目**：*Excessive miR-25-3p maturation via N6-methyladenosine stimulated by cigarette smoke promotes pancreatic cancer progression.*  
- **文献标识**：PMID `31015415` | PMCID `PMC6478927` | DOI `10.1038/s41467-019-09712-x` | *Nature Communications* (2019) | 状态：**未撤稿**  
- **涉事源数据文件**：`41467_2019_9712_MOESM9_ESM.xlsx`，工作表 `Fig 6`（`Fig 6a`, `Fig 6b`, `Fig 6c`：PANC-1 与 BXPC-3 胰腺癌细胞系 `PHLPP2` 3'-UTR 双荧光素酶报告基因实验，**底层 OOXML 公式数 `<f> = 0`**）。

#### 取证事实：≥7 组独立荧光素酶报告基因列对呈现大面积 `0.1`/整数倍数手工偏移造假（保留精确 4 位小数尾数）

| 编号 | 源列 (`Fig 6a`) | 目标列 (`Fig 6a` / `Fig 6c`) | 源值 (4dp) | 目标值 (4dp) | 精确差值（全为 `0.1`/整数倍） |
|---|---|---|---|---|---|
| 1 | `Fig 6a` BXPC-3 3'UTR-2 `No miRNA` (`G15:G20`) | `Fig 6a` BXPC-3 3'UTR-2 `miRNA control` (`H15:H20`) | `[4.98, 5.4169, 4.8444, 3.5919, 4.7484, 4.3681]` | `[3.18, 4.8169, 5.3444, 3.8919, 4.2484, 4.3681]` | **`[-1.8, -0.6, 0.5, 0.3, -0.5, 0.0]`**（6/6 尾数锁死，`p~10⁻¹⁸`） |
| 2 | `Fig 6a` BXPC-3 3'UTR-1 `miR-25 5pmol` (`E15:E19`) | `Fig 6c` BXPC-3 3'UTR-1 `WT+miR-25 5pmol` (`L37:L41`) | `[2.8006, 2.6308, 2.6314, 2.6012, 2.6496]` | `[1.8006, 1.6308, 1.6314, 1.6012, 1.6496]` | **`[-1.0, -1.0, -1.0, -1.0, -1.0]`**（5/6 精确 `-1.0000`） |
| 3 | `Fig 6a` PANC-1 3'UTR-1 `miR-25 1pmol` (`D6,D8:D11`) | `Fig 6c` PANC-1 3'UTR-1 `WT+miR-25 5pmol` (`D37,D39:D42`) | `[1.8568, 1.6684, 1.8771, 1.6685, 1.8706]` | `[0.8568, 0.8684, 0.8771, 0.8685, 0.8706]` | **`[-1.0, -0.8, -1.0, -0.8, -1.0]`**（5/6 精确 `-1.0 / -0.8`） |
| 4 | `Fig 6a` BXPC-3 3'UTR-1 `miR-25 1pmol` (`D15:D18`) | `Fig 6c` BXPC-3 3'UTR-1 `mut+miR-25 5pmol` (`M37:M40`) | `[3.9322, 3.846, 2.3673, 2.5442]` | `[4.2322, 3.846, 4.3673, 4.3442]` | **`[0.3, 0.0, 2.0, 1.8]`**（4/4 保留 4dp 尾） |
| 5 | `Fig 6a` PANC-1 3'UTR-2 `miRNA control` (`H6:H11`) | `Fig 6c` PANC-1 3'UTR-2 `miRNA control` (`G37:G42`) | `[3.2856, 3.4889, 4.9993, 4.0559, 3.3872, 4.5276]` | `[3.2856, 3.4889, 5.0993, 4.0559, 3.3872, 4.5276]` | `[0.0, 0.0, 0.1, 0.0, 0.0, 0.0]`（5/6 相同 + 1 格 `+0.1000`） |
| 6 | `Fig 6a` PANC-1 3'UTR-2 `miR-25 5pmol` (`J6,J8:J11`) | `Fig 6c` PANC-1 3'UTR-2 `WT+miR-25 5pmol` (`H37,H39:H42`) | `[2.0031, 2.2548, 2.2458, 2.1, 2.2503]` | `[1.7031, 2.8548, 2.2458, 1.7, 1.7503]` | **`[-0.3, 0.6, 0.0, -0.4, -0.5]`**（5/6 保留 4dp 尾） |
| 7 | `Fig 6a` BXPC-3 3'UTR-1 `No miRNA` (`C18:C20`) | `Fig 6c` BXPC-3 3'UTR-1 `miRNA control` (`K37:K42`) | `[4.6717, 4.4034, 3.802]` | `[3.6717, 4.4034, 3.802, 4.6717, 3.4034, 4.802]` | 3 数值循环复制 2 遍并施加 `±1.0000` 偏移 |

此外，`Fig 6b` 中同样存在多格直接照搬 `Fig 6a/6c` 4 位小数原值（如 `L28=1.6314, L30=1.6496`, `N28=4.8444, N29=3.8919`, `H27=2.1969, H29=2.2458`）。

### 【C7-06 | L2 质控/批注预警】徐瑞华（共同通讯作者）— *Nature Cell Biology* (2026)

- **论文信息**：Yan-Yu Zhang, ..., Tian Tian*, **Rui-Hua Xu***, Huai-Qiang Ju*（共同通讯作者，中山大学肿瘤防治中心，NSFC 杰青 `82425048`）  
- **题目**：*Peritumoural adipose tissue promotes ferroptosis resistance by 3-hydroxykynurenine-mediated suppression of ferritinophagy.*  
- **文献标识**：PMID `41813885` | PMCID `PMC13086588` | DOI `10.1038/s41556-026-01907-x` | *Nature Cell Biology* (2026) | 状态：**未撤稿**  
- **涉事源数据文件**：`41556_2026_1907_MOESM17_ESM.xlsx`（`Sheet1!B3`，`Figure S2a` / Extended Data Fig. 2a）。  
- **取证事实**：在已公开发表的源数据 `xl/comments1.xml` 中，作者遗留一条未删除的内部中文批注：**“这张图和图B的顺序不一样，不知道是组别和数据之间有没有标错”**；同时核查发现该表内 `Figure S2c`（列序：`WAT`, `non-adipose`, `WAT+CD8`）与 `Figure S2d`（列序：`non-adipose`, `WAT`, `non-adipose+CD8`）存在实验组顺序反转。遵循零误报分级纪律，本项严格定级为 **L2 质控与分组错标风险（不归入 L1 数值捏造）**。

## 五、跨模态情报整合：Agent 3 R1 Wave-2 引物 BLAST / ICLAC 细胞系命中（单独归属、零重复计数）

> **计数隔离声明**：以下 5 篇未撤稿 L1 论文由 **Agent 3（R1 Seek & Blastn v1.1 + ICLAC v14 Wave-2）** 独立发现并验证。Team C7 已逐一核实这 5 篇论文均已收录于本集群 594 篇未撤稿清单，且在 AWS S3 / PMC 均**无任何公开 Excel 源数据（0 表格）**，与 C7 源数据审计集合完全正交，因此在统计学上**严格单独列示、不计入 C7 源数据检出率分母/分子**。

| 编号 | 课题组 PI | PMID / PMCID | 年份 / 期刊 | 通讯角色 | 公开 XLSX 数 | 异常类型与核验详情（归属 Agent 3 Wave-2） |
|---|---|---|---|---|---:|---|
| `A3-W2-01` | Hui Xie | PMID `39182021`<br>`PMC11344439` | 2024 *Molecular Medicine* | Hui Xie, Jiang-Hua Liu | 0 | **L1_PRIMER_CROSS_PAPER**：Cross-paper recurring wrong alpha-SMA (ACTA2) primer pair (TGCCAACAACGTCATGTCG / CAGCGCGGTGATCTCTTTCT) actually amplifies 100% Human ACTA1 (skeletal muscle alpha-actin; 5/4 mismatches vs ACTA2); identical erroneous pair reused in PMC12781770 (2026). |
| `A3-W2-02` | Hui Xie | PMID `41501766`<br>`PMC12781770` | 2026 *Journal of Nanobiotechnology* | Hui Xie, Jiang-Hua Liu | 0 | **L1_PRIMER_CROSS_PAPER**：Cross-paper reuse of identical wrong alpha-SMA (ACTA2) primer pair (TGCCAACAACGTCATGTCG / CAGCGCGGTGATCTCTTTCT -> 100% Human ACTA1; 5/4 mm vs ACTA2) previously published in PMC11344439 (2024). |
| `A3-W2-03` | Hui Xie | PMID `39170204`<br>`PMC11336831` | 2024 *Heliyon* | Sheng Zhu (Hui Xie senior co-author) | 0 | **L1_PRIMER**：Mouse Gapdh primer pair actually amplifies 100% testis-specific Gapdhs (4/7 mismatches vs somatic Gapdh). |
| `A3-W2-04` | Hui Xie | PMID `42293385`<br>`PMC13255075` | 2026 *Materials Today Bio* | Chun-Yuan Chen, Hui Xie (grant 82125023) | 0 | **L1_ICLAC_MISIDENTIFIED_CELL_LINE**：Undisclosed 2026 use of misidentified cell line L-02 (LO2, ICLAC-00575 = HeLa contamination). |
| `A3-W2-05` | Lili Chen | PMID `42829923`<br>`PMC13634475` | 2026 *Advanced Science* | Yulin Jia, Bin Su, Lili Chen | 0 | **L1_PRIMER**：Reported IL12B (p40) primer pair actually amplifies 100% Human IL23A (p19; 9/8 mismatches vs IL12B). |

**跨模态协同洞察**：谢辉课题组虽在 14 篇可审 Excel 源数据中全部干净（0/14），但在其无源数据的生物医学实验论文中却存在 **跨论文复用的错误 `αSMA (ACTA2)` 引物（实为骨骼肌 `ACTA1`，连续出现在 2024 *Mol Med* 与 2026 *J Nanobiotechnol* 两篇同一通讯作者组合论文中）**、睾丸特异性 `Gapdhs` 误作体细胞内参 `Gapdh`，以及 **2026 年标注杰青资助号 `82125023` 的未披露 `L-02/HeLa` 污染细胞系**；陈莉莉课题组则同时呈现 **源数据 L1（2024 *Nat Metab* 唯一通讯）+ 引物 L1（2026 *Adv Sci* 通讯）** 双模态命中。

## 六、诚实干净分母记录与典型人工否决误报（Zero-FP 审查日志）

本次审计共人工排查并**明确否决了 68 篇干净源数据论文中的所有自动化候选信号**，确保零误报。以下列举最具代表性的 11 项高隐蔽性误报拦截记录：

| 课题组 | PMID / 期刊 | 自动化初筛触发信号 | 人工逐格否决依据 |
|---|---|---|---|
| Xinyang Hu | `41946976` (*Nat Cardiovasc Res (2026)*) | MOESM23 Fig. 5g F348:H364 == Fig. 5h M191:O207 (17 rows) | Caption specifies Fig. 5g cKO n=141; R72:R212 already holds exact 141 rows, followed by 135 empty rows (R213:R347) before 17 stray 'KO','f' rows at R348:R364 -> unplotted Excel clipboard residue, NOT fabricated figure data. |
| Hui Xie | `41491871` (*Nat Aging (2026)*) | MOESM10!D84:H84 vs MOESM6!E31:I31 constant offset -83.109447; MOESM3 vs MOESM8 ratio; MOESM8 correlation dup | Proved N.AdCs/Ar = integer_count / 0.3128405 mm^2 (fixed ROI area), yielding integer counts [46,49,53,39,46] vs [20,23,27,13,20] (quantized grid coincidence on 5/10 index-shifted mice); MOESM3/MOESM8 ratio is legitimate fold-change normalization vs mean(Y1..Y6); MOESM8 n/o reuse same human subjects. |
| Hui Xie | `38129412` (*Nat Commun (2023)*) | Exact column duplicate in summary table | Q2 (50th percentile) == median (mathematically identical definitions). |
| Lili Chen | `37429900` (*Nat Commun (2023)*) | Fig 2i vs S4c duplicate; Fig 3i constant diff; Fig S5d smooth curve | Fig 2i/S4c share the same baseline control; Fig 3i shows 0.3445 mV AFM/KPFM hardware ADC quantization; Fig S5d is a physical ferroelectric P-E hysteresis sweep. |
| Lili Chen | `39680455` (*J Clin Invest (2024)*) | Small decimal offset matches | Proportions of small discrete counts (k/13 and k/14). |
| Xinyang Hu | `40192103` (*Adv Sci (2025)*) | Exact copy between longitudinal curve and bar chart | Day-28 systolic blood pressure (SBP) longitudinal timepoint legitimately replotted as Day-28 summary bar chart ('Body weight 28' is a minor label typo). |
| Xinyang Hu | `30996254` (*Nat Commun (2019)*) | Exact qPCR column duplicate | Shared Control mimic reference group plotted in parallel comparison panels. |
| Rui-Hua Xu | `40307212` (*Nat Commun (2025)*) | Constant offset & exact OS/DFS matches | dCt vs ddCt (=E81-F81 formula); OS == DFS in clinical patients without progression/recurrence. |
| Rui-Hua Xu | `42901884` (*Nat Commun (2026)*) | Identical HR and P-values across two B-cell signatures | Dichotomized median-split survival groups for B-cell Danaher IO vs BostonGene produced identical patient partitions. |
| Rui-Hua Xu | `41813885` (*Nat Cell Biol (2026)*) | SPR/BLI offsets, metabolomics exact matches, hidden sheets | 1/512 instrument quantization steps; co-eluting metabolomics isomers (Citric/Isocitric, Glucose/Fructose/Mannose-6P); commercial Excel chart template hidden sheets (Design/PlotTitleLookup/Options). |
| Rui-Hua Xu | `37794586` (*Cell Rep Med (2023)*) | Cross-paper / intra-table tight clusters | Normal clinical WGS alignment QC uniformity (>99% mapped reads). |

## 七、付费墙文献与无公开源数据清单（`need_institutional_pdf.csv`）

在 594 篇未撤稿论文中，共 **201 篇**缺乏开放获取全文 XML 且无公开 Excel 源数据，已全部按课题组、作者顺位与 DOI 结构化登记至 `need_institutional_pdf.csv`，供后续依托机构权限补充 PDF 图像取证与人工核查：

- **谢辉 (`hui_xie`)**：27 篇
- **陈莉莉 (`lili_chen`)**：38 篇
- **胡新央 (`xinyang_hu`)**：34 篇
- **徐瑞华 (`ruihua_xu`)**：102 篇
