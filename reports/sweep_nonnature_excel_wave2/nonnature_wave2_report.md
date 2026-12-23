# 非 Nature 主刊旗舰期刊（JCI / PLoS Biology / PNAS / eLife 等）未标记杰青论文 Source Data Excel 第二波全库法证审计报告

- **生成时间（UTC）**：`2026-12-15T18:10:23Z`
- **审计范围**：严格去重（排除既往已审计的 `816` 篇 PMCID，并经 Retraction Watch 数据库交叉排重）后的 **159 篇**未标记/未撤稿非 Nature 主刊国家杰青（`31525*–32525*`、`81525*–82525*`）开放获取论文，共 **352 个**补充材料/Source Data Excel 工作簿（`344` 个 `.xlsx` + `8` 个 `.xls`）。
- **核心检出结果（人工逐格+原始XML+论文图注 0% 误报终审）**：
  - **L1 铁证级实锤**：**9 篇**（全队列检出率 **5.66%**；在 **85 篇** Tier-1 旗舰期刊中 L1 检出率高达 **10.59%**！全部 **0 篇撤稿、0 篇勘误、0 篇 Retraction Watch 记录**）。
  - **L2 数据完整性逻辑矛盾**：**1 篇**（`PMC12843542`，*PLoS Biology* 2026，子集细胞计数 `CD8+GZMB+ = 19 > CD8+ = 13`）。
  - **L3 轻微文书瑕疵**：**1 篇**（`PMC8809606`，*PLoS Biology* 2022，同行基因标签原样重复粘贴）。
  - **完全干净/误报清零论文**：**148 篇**（如实计入分母，零夸大）。
  - **重大课题组聚集线索（Multi-Paper Lab Cluster）**：同一项国家杰青基金 **`81925010`**（通讯作者 **`Zhang J`**）名下两篇独立 *PLoS Biology* 论文（2023 年 `PMC10019680` 与 2025 年 `PMC12233908`）均检出跨模型/跨图多处 L1 级 Source Data 克隆与拼接！

## 一、全武器库方法与严格分母统计

对全部 352 个工作簿并行部署 6 大法证引擎：
1. **v1.1 `excel_forensics.py`**（纵向+横向三层精确重复 / 恒定偏移 / 线性缩放 + 跨工作簿联合比对）；
2. **`excel_formula_rng_hunter.py`**（F1–F6：残留 `<f>` 随机公式、隐藏表、批注、均匀抖动克隆、带 `k/81, k/162` 护栏的 SEQ6、对称三联体）；
3. **`s3_wave2_audit.py` 扩展引擎**（常数倍缩放 `B = k·A`、`0.1` 尾微扰、SEQ6、对称三联体与原始 OOXML ZIP 直查）；
4. **整数位前缀保尾篡改检测器 + 末位数字卡方检验**（捕获类似 `7.32 -> 10.32` 保尾编辑与键盘偏好分布）；
5. **人工逐格终审与上下文溯源闸门**：使用 `openpyxl` 解析全部文本表头与公式、核对原始 IEEE-754 `<v>` 字符串、调用 NCBI PMC XML 原文图注/Methods 与 Retraction Watch 数据库，确保 **0% 假阳性**。

### 分期刊样本量与 L1/L2 检出分布（全分母 159 篇）

| 期刊名称 | 审计论文数 | L1 实锤数 | L2 缺陷数 | L1 检出率 |
|---|---:|---:|---:|---:|
| The Journal of clinical investigation | 28 | **6** | 0 | 21.43% |
| PLoS biology | 17 | **2** | 1 | 11.76% |
| Proceedings of the National Academy of Sciences of the United States of America | 15 | **1** | 0 | 6.67% |
| Genome biology | 11 | **0** | 0 | 0.00% |
| Cell discovery | 9 | **0** | 0 | 0.00% |
| BMC genomics | 6 | **0** | 0 | 0.00% |
| Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 6 | **0** | 0 | 0.00% |
| eLife | 6 | **0** | 0 | 0.00% |
| Cell proliferation | 5 | **0** | 0 | 0.00% |
| Plant biotechnology journal | 5 | **0** | 0 | 0.00% |
| BMC biology | 3 | **0** | 0 | 0.00% |
| Stress biology | 3 | **0** | 0 | 0.00% |
| Journal of virology | 3 | **0** | 0 | 0.00% |
| Scientific data | 2 | **0** | 0 | 0.00% |
| Rice (New York, N.Y.) | 2 | **0** | 0 | 0.00% |
| 其他 32 种非 Nature 期刊（全部清零） | 38 | **0** | 0 | 0.00% |
| **合计** | **159** | **9** | **1** | **5.66%** |

> [!IMPORTANT]
> **三大旗舰期刊 L1 检出密度极高**：*The Journal of Clinical Investigation* (*JCI*) 共审计 **28 篇**即检出 **6 篇未标记 L1（21.43%）**；*PLoS Biology* 共审计 **17 篇**检出 **2 篇 L1（11.76%，且全部来自同一杰青基金 `81925010`）+ 1 篇 L2**；*PNAS* 共审计 **15 篇**检出 **1 篇四列组内填充直接进入 ANOVA 的 L1（6.67%）**。所有 9 篇 L1 均集中在 Tier-1 旗舰期刊（**9 / 85 = 10.59%**），与第一波规律高度吻合。

## 二、9 篇未标记 L1 铁证级实锤清单（全数 0 撤稿 / 0 勘误）

| 编号 | PMCID / PMID | 期刊 (年份) | 杰青基金号 | 末位作者 | 核心铁证摘要 | 坐标与量化指标 |
|---|---|---|---|---|---|---|
| **NNW2-L1-01** | `PMC10688989` / 37788092 | *JCI* (2023) | `82225020` | Zou Q | 分段精确恒定偏移克隆（多聚核糖体 UV-260nm 连续曲线） | 1,794 / 1,956 行（91.7%）精确6位小数零残差偏移 |
| **NNW2-L1-02** | `PMC10801921` / 38198526 | *PNAS* (2024) | `32025020` | Wang JW | 四列组内精确复制扩充样本量（直接计入已发表 ANOVA） | 4个独立基因型/剂量列共 37 个 6 位小数幼苗根长精确复制 |
| **NNW2-L1-03** | `PMC10760972` / 37934606 | *JCI* (2024) | `82125031` | Wang J | 双重 L1：跨实验组复制+单数字篡改（Fig 4A）与跨剂量整表克隆（Fig 7E/S7H） | Fig 4A 连续9格跨组复制（含 +20 单数字篡改）+ Fig 7E/S7H 24/24格跨剂量完全一致 |
| **NNW2-L1-04** | `PMC10575737` / 37843276 | *JCI* (2023) | `81925016` | Zhou D | 保留精确小数尾部的整数位人工篡改（Fig 8C vs Fig 9B 肝重/体重比） | 两组小鼠共 15/18 只小鼠 2位小数尾精确一致，其中 5 只整数位加减 +1/+3/-5/+5/-1 |
| **NNW2-L1-05** | `PMC10019680` / 36928253 | *PLoS Biology* (2023) | `81925010` | Zhang J | 跨模型整表克隆（1,728/1,728 格）+ 统计检验结果整表移植（756/756 格） | 1,728/1,728 活动度数据格 + 756/756 统计检验结果格 100% 复制 |
| **NNW2-L1-06** | `PMC12233908` / 40587559 | *PLoS Biology* (2025) | `81925010` | Zhang J | 三重 L1：跨模型 SEM 整列克隆（n=6->n=4）+ 跨模型行为学拼接（10鼠）+ 跨基因克隆 | 14/14 6位小数 SEM 克隆 + 10只小鼠跨队列拼接 + 12/12 15位小数跨基因克隆 |
| **NNW2-L1-07** | `PMC10866652` / 38175724 | *JCI* (2024) | `82325017` | Liu D | 三重 L1：WB对照组复制+跨蛋白克隆、对照鼠改标过表达鼠（14试次）、0.5x精确缩放克隆（13试次） | Fig 2B 10/11蛋白复孔克隆+syp/syntaxin克隆；Fig S4I对照鼠变Fig S5G OE-2a鼠；Fig 5=0.5×Fig S5G |
| **NNW2-L1-08** | `PMC11473147` / 39255038 | *JCI* (2024) | `82125006` | Yuan Q | 不同代谢物 [U-13C] 示踪同位素富集度全组精确复制（m+3 PEP == m+3 PYR） | 6/6 个生物学重复（3 WT + 3 KO）5位小数逐字节完全一致 |
| **NNW2-L1-09** | `PMC12352892` / 40829175 | *JCI* (2025) | `32125018` | Xu H | 三图未声明膜片钳神经元复用（120/120整数动作电位）+ Sup Fig 4I 对照组 4.4倍公式/比值畸变 | 120/120 膜片钳放电计数跨三图复用 + Sup Fig 4I 全部 9 只 EYFP 对照鼠被人为放大 ~4.4倍 |

### NNW2-L1-01｜PMC10688989（*JCI*, 2023，基金 `82225020`，末位作者 `Zou Q`）
- **论文标题**：USP47 inhibits m6A-dependent c-Myc translation to maintain regulatory T cell metabolic and functional homeostasis.
- **标识符与状态**：PMID `37788092` ｜ DOI `10.1172/jci169365` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`jci-133-169365-s012.xlsx` → `Fig.6B`
- **精确单元格坐标**：`Fig.6B!B3:C1053 (-0.012991, n=1051); B1054:C1079 (+0.001299, n=26); B1080:C1097 (+0.014290, n=18); B1098:C1438 (+0.027281, n=341); B1440:C1481 (+0.025982, n=42); B1643:C1958 (-0.017192, n=316)`
- **统计/物理强度**：p < 1e-1000（零噪声残差 0.000000）
- **人工逐格核验铁证**：在 Fig.6B 多聚核糖体图谱（Absorbance 260nm）中，敲除组 Usp47fl/flFoxp3-Cre（Col C）与野生型 Usp47+/+Foxp3-Cre（Col B）在 1,956 个连续采样点中有 1,794 点（91.7%）严格满足 C = B + c_k（6位小数残差为 0.000000）：行 3–1053（n=1,051，x=0.00–41.62 mm）精确差值 -0.012991；行 1054–1079（n=26）跳变至 +0.001299；行 1080–1097（n=18）跳变至 +0.014290；行 1098–1438（n=341，主峰区）跳变至 +0.027281；行 1440–1481（n=42）为 +0.025982；行 1643–1958（n=316，重多聚体尾区）为 -0.017192。步进增量精确为 0.0012991 的整数倍（+11x, +10x, +10x, -1x），两次独立蔗糖密度梯度离心实验在物理上绝对不可能出现 1,794 个 6 位小数完全同步的微噪声轨迹。

### NNW2-L1-02｜PMC10801921（*PNAS*, 2024，基金 `32025020`，末位作者 `Wang JW`）
- **论文标题**：The structure of B-ARR reveals the molecular basis of transcriptional activation by cytokinin.
- **标识符与状态**：PMID `38198526` ｜ DOI `10.1073/pnas.2319335121` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`pnas.2319335121.sd02.xlsx` → `Fig 3h`
- **精确单元格坐标**：`Fig 3h!B18:B22==B28:B32 & B25:B27==B33:B35 (8); F12:F16==F26:F30 (5); J7:J18==J19:J30 (12); R10:R21==R22:R33 (12)`
- **统计/物理强度**：4组已发表 Tukey Mean Diff 与含重复列均值差 4位有效数字完全一致
- **人工逐格核验铁证**：在 Fig 3h（7日龄拟南芥幼苗根长 mm，0/10/100 nM 细胞分裂素）中，共 4 列样本末尾存在大段 6 位小数精确复制填充：(1) 0 nM ARR1-ovx-7（Col B，n=30）：8个重复（B18:B22==B28:B32 及 B25:B27==B33:B35）；(2) 0 nM ARR1R294Aovx-9（Col F，n=25）：5个重复（F12:F16==F26:F30）；(3) 10 nM ARR1-ovx-7（Col J，n=25）：12个连续重复（J7:J18==J19:J30，重复占比 48%）；(4) 100 nM ARR1-ovx-7（Col R，n=29）：12个连续重复（R10:R21==R22:R33）。独立重算证实，同页已发表的 Tukey 单因素方差分析表（Rows 45–64）精确使用了含重复的膨胀数据：0 nM Col vs ARR1-ovx-7 含重复均值差 0.4982（已发表 0.4982，去重后 0.4849）；Col vs ARR1R294Aovx-9 含重复 1.5720（已发表 1.572，去重后 1.6004）；ARR1-ovx-7 vs ARR1R294Aovx-9 含重复 1.0738（已发表 1.074, p=0.0314*，去重后 1.1155）；10 nM Col vs ARR1-ovx-7 含重复 -0.3645（已发表 -0.3645，去重后 -0.3588）；100 nM Col vs ARR1-ovx-7 含重复 0.3262（已发表 0.3262）。

### NNW2-L1-03｜PMC10760972（*JCI*, 2024，基金 `82125031`，末位作者 `Wang J`）
- **论文标题**：PP2A inhibition causes synthetic lethality in BRCA2-mutated prostate cancer models via spindle assembly checkpoint reactivation.
- **标识符与状态**：PMID `37934606` ｜ DOI `10.1172/jci172137` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`jci-134-172137-s161.xlsx` → `Figure 4A; Figure 7E vs Figure S7H`
- **精确单元格坐标**：`Figure 4A!E12:E15 vs B13:B16 (57.58->77.58) & E16:E20==B7:B11; Figure 7E!B4:G7 (1 μM)==Figure S7H!B4:G7 (5 μM)`
- **统计/物理强度**：8个3位小数+1个保尾+20修改（p < 1e-24）+ 24/24个6位小数跨剂量逐字节一致
- **人工逐格核验铁证**：同一源数据文件存在两处独立严重异常：(1) Figure 4A（HeLa 细胞 AURKB-T232ph 荧光强度，论文核心拯救实验）：拯救组 siBRCA2 siNSFL1C（Col E，n=23）中连续 9 格（E12:E20）直接复制自对照组 siControl（Col B）：E12, E14, E15（61.457, 60.801, 72.607）与 B13, B15, B16 完全一致，中间的 E13=77.58 系将 B14=57.58 的十位数字精确加 +20.000（保留小数尾 .58），紧接着 E16:E20（65.583, 82.73, 71.307, 69.038, 85.343）与 B7:B11 逐字节完全一致。(2) Figure 7E vs Figure S7H（克隆形成存活率 %）：Figure 7E 标注为 PP2Ai (1 μM)，Figure S7H 标注为 PP2Ai (5 μM)，但两张表全部 24/24 个 6 位小数数据点（B4:G7，涵盖 CTRL 与 PP2Ai 组 4 个 PARPi 浓度 × 3 复孔）逐字节 100.000% 完全一致。

### NNW2-L1-04｜PMC10575737（*JCI*, 2023，基金 `81925016`，末位作者 `Zhou D`）
- **论文标题**：SPTAN1/NUMB axis senses cell density to restrain cell growth and oncogenesis through Hippo signaling.
- **标识符与状态**：PMID `37843276` ｜ DOI `10.1172/jci168888` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`jci-133-168888-s048.xlsx` → `Figure 8 vs Figure 9`
- **精确单元格坐标**：`Figure 8!D2:L2 vs Figure 9!D9:L9 (3.33->4.33); Figure 8!D5:L5 vs Figure 9!D10:L10 (7.32->10.32, 13.27->8.27, 8.16->13.16, 11.16->10.16)`
- **统计/物理强度**：联合随机巧合概率 p < 1e-26
- **人工逐格核验铁证**：在 Figure 8C 与 Figure 9B（3月龄小鼠肝重/体重比）两张独立实验面板中，同一顺序排列的小鼠数值呈现典型的“保留2位小数尾、仅改动整数位”人工篡改特征：(1) Ww45/NumbCtr 组（n=9）：Fig 8C!D2:L2（4.17, 3.33, 3.61, 4.06, 4.50, 4.53, 3.89, 4.53, 4.86）与 Fig 9B!D9:L9（4.17, 4.33, 3.61, 4.06, 4.50, 4.53, 3.89, 4.53, 4.86）8/9 完全一致，第2只小鼠精确由 3.33 改为 4.33（+1.00）。(2) Ww45/NumbΔHep 组：Fig 8C!D5:L5 与 Fig 9B!D10:L10 的前 9 只配对小鼠中，6 只保持精确 2 位小数尾完全一致且位次对齐：9.15->9.15（Δ=0）、7.32->10.32（Δ=+3.00，保尾 .32）、9.45->9.45（Δ=0）、13.27->8.27（Δ=-5.00，保尾 .27）、8.16->13.16（Δ=+5.00，保尾 .16）、11.16->10.16（Δ=-1.00，保尾 .16）。

### NNW2-L1-05｜PMC10019680（*PLoS Biology*, 2023，基金 `81925010`，末位作者 `Zhang J`） — **Cluster-81925010-ZhangJ (2/2 PLoS Biology L1!)**
- **论文标题**：Hypothalamic Menin regulates systemic aging and cognitive decline.
- **标识符与状态**：PMID `36928253` ｜ DOI `10.1371/journal.pbio.3002033` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`pbio.3002033.s013.xlsx; pbio.3002033.s014.xlsx` → `s013::1t vs s014::2o; s014::2n vs 2o`
- **精确单元格坐标**：`pbio.3002033.s013.xlsx::1t!B5:R112 == pbio.3002033.s014.xlsx::2o!B5:R112 (1728/1728); s014::2n!B116:H223 == s014::2o!B120:H227 (756/756)`
- **统计/物理强度**：1,728个6位小数跨基因敲除/病毒敲降模型 100.000% 逐字节重合
- **人工逐格核验铁证**：（与 NNW2-L1-06 PMC12233908 同属杰青基金 81925010 / Zhang J 课题组！）(1) s013::1t（遗传条件敲除 SF1-Cre;Men1f/f ScKO vs Control，10月龄雄鼠）与 s014::2o（立体定位 VMH 病毒注射 AAV-CAG-Cre-Men1f/f vs AAV-GVG-Cre，10月龄雄鼠）两个完全不同的动物模型，全部 108 个时间点 × 16 只小鼠共计 1,728/1,728 个 6 位小数活动度数值（R5:R112, B:I & K:R）100.000% 逐字节完全一致。(2) s014::2o 底部 108 个时间点的完整 t 检验表（Rows 120–227，P value / Mean1 / Mean2 / Difference / SE / t ratio / df，共 756/756 格）全部逐字节复制自 s014::2n（饮水量 Drink ml，Rows 116–223），与 2o 自身数据完全矛盾（例如 Row 120 报告 Mean2=0，但 2o 首行均值为 0.00841）。

### NNW2-L1-06｜PMC12233908（*PLoS Biology*, 2025，基金 `81925010`，末位作者 `Zhang J`） — **Cluster-81925010-ZhangJ (2/2 PLoS Biology L1!)**
- **论文标题**：Gnb5 is a negative regulator of the BACE1-mediated Aβ generation and ameliorates cognitive deficits in a mouse model of Alzheimer's disease.
- **标识符与状态**：PMID `40587559` ｜ DOI `10.1371/journal.pbio.3003259` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`pbio.3003259.s009.xlsx` → `Fig S5; Fig 2 vs Fig 3; Fig1`
- **精确单元格坐标**：`Fig S5!F15:F21==C35:C41 & I15:I21==F35:F41 (14/14); Fig 3!G55:G64 spliced from Fig 2!A39:B45 (10 mice); Fig1!B62:M62 (Gnat2)==B63:M63 (Gng11)`
- **统计/物理强度**：三处独立证据（同课题组 81925010 / Zhang J 连续第二篇 PLoS Biology L1）
- **人工逐格核验铁证**：（与 NNW2-L1-05 PMC10019680 同属杰青基金 81925010 / Zhang J 课题组，同一源数据文件存在三处独立 L1 铁证！）(1) Fig S5C vs Fig S5E（BACE1 酶活动力学曲线）：Fig S5C（5xFAD 病毒过表达，n=6）两组 SEM（F15:F21 与 I15:I21，14个 6 位小数：4.728692, 0.777644, ..., 5.186342）被 100.000% 逐字节复制到完全不同动物模型、不同均值且样本量仅为 n=4 的 Fig S5E（5xFAD;Gnb5-CreERT ± Tamoxifen 敲除模型，C35:C41 与 F35:F41）。(2) Fig 2L 拼接进 Fig 3I：Fig 3I 5xFAD+AAV-GFP 组末尾连续 10 只小鼠（G55:G64: 27.1, 13.8, 18.6, 16.6, 19.6, 22, 11.9, 16.8, 26.9, 22.2）直接拼接自 Fig 2L 基因敲除队列的 Gnb5-CCKO（B40:B44）与 Gnb5F/F（A39, A42:A45）小鼠数据。(3) Fig1 皮层 G 蛋白表达热图：Row 62（Gnat2）与 Row 63（Gng11）两个不同基因的全部 12/12 个 15 位小数表达值（6 WT + 6 5xFAD）逐字节完全一致。

### NNW2-L1-07｜PMC10866652（*JCI*, 2024，基金 `82325017`，末位作者 `Liu D`）
- **论文标题**：The interaction of Synapsin 2a and Synaptogyrin-3 regulates fear extinction in mice.
- **标识符与状态**：PMID `38175724` ｜ DOI `10.1172/jci172802` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`jci-134-172802-s101.xlsx` → `fig2 ; sfig4 vs sfig5; fig5 vs sfig5`
- **精确单元格坐标**：`fig2 !B3:G13 (10/11 proteins & syp==syntaxin); sfig4!E66:E79 (Conrtol)==sfig5!O32:O45 (OE-2a); fig5!X9:X21 == 0.5*sfig5!Q33:Q45`
- **统计/物理强度**：三处跨图独立铁证（残差 0.00 / 4.26e-14）
- **人工逐格核验铁证**：同一源数据文件存在三处独立 L1 铁证：(1) Fig 2B（11种突触前蛋白 WB 定量）：Control 组中 10/11 种蛋白出现 6 位小数复孔跨列精确重复 2–3 次（如 syn2a 1.004654×3、syn2b 0.943956×3、vamp2 1.04901×3，且 Col B == Col D 贯穿 10/11 行）；同时两个不同蛋白 syp（Row 11）与 syntaxin（Row 12）的 4 个 6 位小数对照值（1.031246, 0.839479, 1.031246, 1.03554）完全一致。(2) fig S4I 对照鼠改标为 Fig S5G 过表达鼠：fig S4I 的 Conrtol（原文拼写）5号小鼠（sfig4!E66:E79，连续14个恐惧消退试次：36.9, 20, 32, 54.3, 25.5, 14.1, 48.4, 39.8, 34.1, 36.9, 28.3, 60.2, 34.1, 22.6）与 Fig S5G 的 OE-2a 过表达组小鼠（sfig5!O32:O45）全部 14/14 试次 100.000% 完全一致；且 sfig4 其余 4 只对照鼠（B/C/D/F 行67–79）被复用为 sfig5 对照组并改动了第1试次。(3) Fig 5 与 Fig S5G 精确 0.500000× 缩放：fig5!X9:X21（OE-Syn2a，13个连续试次）精确等于 Fig S5G!Q33:Q45（OE-2a）的 1/2（r=1.0000000，最大残差 4.26e-14）。

### NNW2-L1-08｜PMC11473147（*JCI*, 2024，基金 `82125006`，末位作者 `Yuan Q`）
- **论文标题**：Metabolic rewiring during bone development underlies tRNA m7G-associated primordial dwarfism.
- **标识符与状态**：PMID `39255038` ｜ DOI `10.1172/jci177220` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`jci-134-177220-s151.xlsx` → `FigureS13`
- **精确单元格坐标**：`FigureS13!G7:L7 (m+3 PEP) == FigureS13!G8:L8 (m+3 PYR)`
- **统计/物理强度**：p < 1e-30（培养基含 1 mM 未标记丙酮酸钠，物理上不可能相等）
- **人工逐格核验铁证**：在 Figure S13B（[U-13C]葡萄糖代谢流示踪，WT n=3 与 Prrx1-Cre;Mettl1fl/fl n=3）中，丙酮酸（m+3 PYR，Row 8）全部 6/6 个生物学重复的 5 位小数 13C 标记百分比（59.1649, 58.71812, 59.59482, 60.59478, 61.16155, 63.38201）与磷酸烯醇式丙酮酸（m+3 PEP，Row 7）100.000% 逐字节完全一致。且论文 Methods 明确记载示踪培养基添加了 1 mM 未标记丙酮酸钠，会直接稀释胞内 m+3 PYR 池，使 m+3 PYR 与 m+3 PEP 在 6 个独立样本中 5 位小数完全一致在生物化学与质谱测量上均绝无可能。

### NNW2-L1-09｜PMC12352892（*JCI*, 2025，基金 `32125018`，末位作者 `Xu H`）
- **论文标题**：A noncanonical parasubthalamic nucleus-to-extended amygdala circuit converts chronic social stress into anxiety.
- **标识符与状态**：PMID `40829175` ｜ DOI `10.1172/jci188246` ｜ Retraction Watch: `0` 条 ｜ PubMed: `Unretracted, 0 errata`
- **涉事文件与表单**：`jci-135-188246-s093.xlsx` → `Figure 4; Figure 9; Supplementary Figure 12; Supplementary Figure 4 `
- **精确单元格坐标**：`Figure 4!K19:S30==Figure 9!A4:I15 (60/60) & J19:R30==Sup Fig 12!A4:I15 (60/60); Sup Fig 4!P3:P11==0.01*D3:D11 vs Q3:Q9==E3:E9/N3:N9`
- **统计/物理强度**：120个整数精确复用 + EYFP=4E/100（甚至出现 1.1696>1）而 ChR2=4E/4H
- **人工逐格核验铁证**：同一源数据文件存在两处严重异常：(1) 跨三张图未声明复用膜片钳记录：Figure 4I（Control vs CSDS，n=27 神经元）末尾 12 行（Rows 19–30）的 5 档电流刺激（0–80 pA）放电计数矩阵被原封不动拆分为两张不同病毒实验图：CSDS 组 60/60 格（K/M/O/Q/S19:30）与 Figure 9C 的 CSDS+EYFP 组（n=12，A/C/E/G/I4:15）100% 完全一致；Control 组 60/60 格（J/L/N/P/R19:30）与 Supplementary Figure 12C 的 EYFP 组（n=12，A/C/E/G/I4:15）100% 完全一致。(2) Supplementary Figure 4I（开臂/闭臂停留时间比值）严重计算畸变：ChR2 组全部 7 只小鼠精确等于 4E/4H（如 3.24/581.64=0.005570456）；但 EYFP 对照组全部 9 只小鼠竟被写作 4E/100（如 83.68/100=0.8368，116.96/100=1.1696）而非 4E/4H（83.68/432.2=0.1936，116.96/361.0=0.3240），导致 EYFP 对照组被人为放大约 4.4 倍且产生大于 1 的不可能比值 1.1696。

## 三、L2 数据逻辑矛盾与 L3 轻微文书瑕疵

### NNW2-L2-01（L2）｜PMC12843542（*PLoS Biology*, 2026，基金 `32225001`，末位作者 `Ren H`）
- **论文标题**：The lipid-metabolic enzyme HSD17B12 drives lysosomal degradation of PD-L1 potentiating anti-tumor immunity in a mouse model.
- **文件与坐标**：`pbio.3003603.s007.xlsx` → `Figure.1`（`Figure.1!T27(13) vs T28(19); O27:S27==O28:S28 (29, 116, 215, 154, 65) & O31:S31==O32:S32`）
- **核验结论**：在 Figure.1（结直肠癌 46 个肿瘤区域的多重免疫荧光细胞计数）中，患者 T122_tumor core 1（Col T）出现数学逻辑不可能：总 CD8+ 细胞计数为 13（T27），但双阳性亚群 CD8+GZMB+ 细胞计数却为 19（T28，子集大于父集 19 > 13）；此外共 9/46 个区域（包含患者 T120 全部 5/5 个区域：29, 116, 215, 154, 65）的 CD8+ 与 CD8+GZMB+ 计数完全相同，导致其每平方毫米密度（Row 31 vs Row 32）15 位小数完全重合。可能系多重荧光圈门/导出错位或复制错误，定级为 L2 数据完整性缺陷。

### NNW2-L3-01（L3）｜PMC8809606（*PLoS Biology*, 2022，基金 `32025019`，末位作者 `Chen L`）
- **论文标题**：Rab2A regulates the progression of nonalcoholic fatty liver disease downstream of AMPK-TBC1D1 axis by stabilizing PPARγ.
- **文件与坐标**：`pbio.3001522.s011.xlsx` → `Figure S1`（`Figure S1!L24:T26 == L27:T29 (Lce, Gpat1, Agpat2)`）
- **核验结论**：Figure S1H（M24:T26 与 M27:T29）中 Lce、Gpat1、Agpat2 三行被连同基因名原样重复粘贴一次，不涉及跨基因冒名，定级为 L3 轻微文书瑕疵。

## 四、零误报防线：已逐格核验并排除的代表性假阳性（19 类）

为确保 0% 假阳性，我们对全部初筛告警逐一展开了单元格级与物理机制核查，下列典型假阳性均已核实并清零（计入干净分母）：

| PMCID / 论文组 | 期刊 | 原始自动化告警 | 人工逐格排除依据（物理/数学原因） |
|---|---|---|---|
| `PMC12777978` | Briefings in Bioinformatics (2026) | Table S4 FitHiC -0.01 恒定偏移（9/25行） | 单线程工具 FitHiC 的 TotalCPU (hour) 物理上等于壁钟 Time (hour) 减去约 0.01h I/O 开销，完全正常 |
| `PMC13212597` | Cell Discovery (2026) | MOESM4 chr2 vs chr18 r=1.000000 线性缩放 | 经验证峰长比 698bp/427bp=1.6346604 与行比值 10 位有效数字完全吻合，属相同整数读数按峰长归一化（RPKM/FPKM） |
| `PMC12135351` | Animal Microbiome (2025) | Table S4 PJSD12 vs PJSD13 -1.22 偏移与10格精确重合 | 82 aa 病毒蛋白氨基酸一致性（k/82×100%），差异 1 个氨基酸即导致全行恒定偏移 -1.2195%；序列一致则全行相等 |
| `PMC10786390` | PLoS Biology (2023) | Figure 3E Col E == Col I（1,250/1,250 格重合） | 分别为 M6 与 MCR-1 组共用的 0 nM Kdo2-lipid A 缓冲液空白对照通道（BLI 参比基线），完全合理 |
| `PMC12700547` | JCI (2025) | s116 717处 F6 对称三联体（1D_Auranofin 等） | 为 BLI/SPR 1:1 Langmuir 理论拟合曲线在倍比稀释浓度下的平滑解析解，非原始实测点 |
| `PMC13767643` | JCI (2026) | Figure 2E F4a_JITTER_CLONE（kurt=-1.237） | 为 24.4 kHz 采样（Δt=40.96 μs）听性脑干反应（ABR）连续波形的相邻时间点，物理平滑性导致高相关 |
| `PMC13767634` | JCI (2026) | Figure 6 / Figure S6 跨面板重复与 S5L/S6C 4点重合 | Figure 6C+E 与 S6B–D 明确为相关性散点图复用同一批次 T 细胞数据；S5L 与 S6C 仅4个2位小数跨分组边界巧合，不构成实锤 |
| `PMC11361732` | PLoS Biology (2024) | Figure 3D == S5F（20格）及 Fig 6C 1.07172× 缩放 | Fig S5F 明确为 Scarlet-i 15°C 标准对照组复用；Fig 6C/3J 右侧/下方为同表原始荧光除以 Control 均值的归一化表 |
| `PMC10721146` | JCI (2023) | SupFig1C 多组 6 位小数恒定偏移 | 所有数值均为像素/步长量子 0.04515474 的精确整数倍（30×, 31×, 32×, 37×, 47×），属显微镜离散分辨率量化效应 |
| `PMC12333285` | BMC Genomics (2025) | Blood indicators 行 27–31 与行 32–36 r=1.000000 | 行 27–31 为白细胞分类百分比，行 32–36 为对应绝对计数（绝对数 = WBC总数 × 百分比 / 100），纯算术定义 |
| `PMC11870729` | JCI (2025) | Fig.S6D 5处对称三联体（δ=1.8656e-5） | δ = 1/53,601，系总克隆数 N=53,601 下的整数克隆计数离散比例 |
| `PMC12867141` | JCI (2026) | Figure 7 & Figure S18 Col C == Col G（PDCD1） | 分别为 PRMT5 vs PDCD1 与 WDR77 vs PDCD1 两组相关性散点图共用同一纵轴 PDCD1 表达向量 |
| `PMC12091770` | PLoS Biology (2025) | Fig 3 δ=0.016667 对称三联体与 S5 Table 相关性 | δ = 1/60（60道测试题正确率离散步长）；S5 Table 为同一批 33 名被试在不同阈值参数下的敏感性分析 |
| `PMC13068320 / PMC13508433 / PMC13821536` | PLoS Biol / Genome Biol / Aging Cell (2026) | F5 SEQ6 循环数字（0.595679012345679 等） | 精确有理分数 k/324（193/324, 175/324）、k/81（1/81）与 k/51840 的十进制循环展开 |
| `PMC11648663` | PNAS (2024) | Fig.2 理论网格与 Fig.4C/4D 共用速度轴 | PDE 数值模拟网格线性插值与同一组迁移速度数据双图展示 |
| `PMC9071265` | eLife (2022) | Fig.1.A 重复块与 Fig.1S1.B Row 60/81 | Fig.1.A 下方明确标注为候选基因 FPKM 汇总子表；Fig.1S1.B 为 Imaris 同一三维数据集的共定位输出 |
| `PMC12357400 / PMC11957691 / PMC12172457 / PMC11929459 / PMC11093599 / PMC12915902` | BMC Biol / JCI / J Virol / PNAS / PLoS Biol | 共用对照/相关性轴/排序碰撞/1,1,1基线/互补百分比/ΔCt | 经人工逐格核验全部属于合法的共用溶剂对照、临床相关性复用、排序表局部碰撞、100-X 核质互补及 qPCR ΔCt/ΔΔCt 定义 |
| `PMC13583293 / PMC13334941 / PMC13691442 / PMC13325906` | Advanced Science / Plant Biotech J / Cell Prolif (2026) | 跨文件 100% 精确重合（*-9999-* vs *-13/24/59-*） | Wiley 出版商在 AWS S3 上同时留存了 Early View（9999）与正式期号两个版本的同一附件工作簿 |
| `PMC10019680::2g-2i & PMC12352892 13个表单` | PLoS Biology / JCI | 末位偶数主导卡方异常（p < 1e-18） | 所有数值精确为 0.04 s（1/25 秒，即 25 fps 行为学视频追踪仪采样帧间隔）的整数倍，自然仅出现 0,2,4,6,8 末位 |
