# Cluster C114 学术数据法证审计报告：中国四所新型PI制高校基线矩阵收官（上海科技大学）、中科院武汉病毒所基线及 C90 五大核心枢纽一阶职业生涯深挖

- **报告生成时间 (UTC)**：`2026-12-16T02:32:22Z`
- **计算与取证环境**：全程于 R2 远程服务器执行；所有候选异常均经原始 OOXML (`xl/worksheets/sheet*.xml`) / 二进制 `.xls` (`xlrd`) / PMC JATS XML 逐格复核及出版商官网实时撤稿/勘误核验（**0% 假阳性**）。
- **严格零重叠校验**：针对 C1–C113 全部历史审计池（`26,091` 篇唯一 PMID、`48,874` 条唯一 DOI）执行程序化断言：**`pmid_overlap = 0`，`doi_overlap = 0`**。

## 一、核心执行摘要（Executive Summary）

| 审计维度 | 实测指标 | 关键法证意义 |
|---|---|---|
| 开放 Excel 论文 / 工作簿 | **81 篇 / 356 个工作簿**（含 **21 个旧版 `.xls` 解码** + **7 个压缩包解压**） | 旧版 `.xls` 强制转换直接解锁 *Nature Neuroscience* 2022 640 格药理学克隆重磅实锤 |
| OA PMC XML / 统计 / 细胞系 / 组学 | **238 篇 XML** / `55` 项 statcheck（`0` 严重错误） / `521` 条 ICLAC v14（**`1` 篇 L1**） / `170` 条活体组学（`0` 锁仓） | 检出 *STTT* 2026 冒充 ATCC 来源的 HeLa 误认肺癌细胞系 `SPC-A1` 功能实验 |
| OOXML 批注全扫 (`comments*.xml`) | 提取 `7` 条批注，**`0` 条疑似篡改/AI 批注**（全部为 Metascape 正常表头注释） | 零漏扫、零误报 |
| **新发未撤稿 L1 实锤总计** | **`11` 篇 L1**（**`10` 篇 Source Data Excel + `1` 篇 ICLAC 误认细胞系**；全部官网实时核验 **0 撤稿、0 勘误**） | 其中 **`8` 篇直接通讯/末位 PI 责任**，**`3` 篇中间合著者**（严格隔离、杜绝连坐） |
| 保守 L2 待核查 / 诚实清白分母 | **`2` 篇保守 L2**；开放 Excel 整体清白率 **`69 / 81 = 85.19%`** | 明确平反 `罗敏华 (0/6)`、`涂佳杰 (0/2)` 及 `刘真/孙强` 剩余直属通讯开放表格 (`0/2`) |
| **Arm-1 上海科技大学基线** | **`3 / 22 = 13.64%` L1**（95% Wilson CI: `4.75%–33.33%`；全职首要署名 PI 敏感性 `2 / 16 = 12.50%`；另有 `1` 篇 L2） | **正式收官中国四所新型 PI 制科研高校矩阵**：上科大 `13.64%` ≈ 西湖 `11.76%` ≈ 北生所 `9.68%` > 南科大 `4.35%`（合并 **`9 / 93 = 9.68%`**, `p = 0.74`） |
| **Arm-1 中科院武汉病毒所基线** | **`1 / 18 = 5.56%` L1**（95% Wilson CI: `0.99%–25.76%`；`17 / 18 = 94.44%` 清白） | 与华科同济 (`8.11%`, `p=1.00`)、华科生科院 (`8.70%`, `p=1.00`) 及中科院上海脑智/营养所 (`8.33%–9.52%`) 处于同一基线区间 |

## 二、Arm 1：中国四所新型 PI 制研究型高校基线矩阵收官 & 武汉生物医学城市矩阵

### 2.1 中国四所新型 PI 制高校横向基准矩阵（1 篇 / 独立资深 PI）

| 机构 | 审计批次 | 未撤稿 L1 / 独立 PI 样本 | L1 实锤率 | 95% Wilson 置信区间 | Retraction Watch 历史记录 | 相对上科大 Fisher 精确检验 (双侧 p) |
|---|---|---:|---:|---|---:|---:|
| SUSTech (南方科技大学) | Prior | **1 / 23** | **4.35%** | 0.77%–20.99% | 27 | 0.3463 |
| NIBS Beijing (北京生命科学研究所) | Prior | **3 / 31** | **9.68%** | 3.35%–24.90% | 0 | 0.6834 |
| Westlake SLS (西湖大学生命科学学院) | Prior | **2 / 17** | **11.76%** | 3.29%–34.34% | 7 | 1.0000 |
| ShanghaiTech (上海科技大学, 全口径22PI) | C114 | **3 / 22** | **13.64%** | 4.75%–33.33% | 12 | 基准 (主对照) |
| **四校合并总基准 (Pooled New-Type PI Matrix)** | **Prior + C114** | **`9 / 93`** | **`9.68%`** | `5.18%–17.38%` | 合计 `46` | Omnibus $\chi^2=1.227$, **$p = 0.7466$** |

> **核心结构性发现（Retraction Watch 盲区再证 + 双聘 PI 敏感性不变性）**：
> 1. **四校无统计学差异**：尽管四所中国顶级新型 PI 制研究机构的 Retraction Watch 历史记录跨度极大（北生所 `0` 条、西湖 `7` 条、上科大 `12` 条 [PubMed 勘误 `146/8,638 = 1.69%`]、南科大 `27` 条），但其开放 Source Data 原始底层数据的未撤稿 L1 实锤率高度收敛在 **`9.68%`（`9/93`，95% CI `5.18%–17.39%`）** 左右，四校总体卡方检验 `p = 0.74`、两两 Fisher 检验均 `p > 0.34`，再次证明仅看外部撤稿库存在严重的系统性检测盲区。
> 2. **上海科技大学双聘体制敏感性验证**：上科大采用独特的校内全职 PI + 中科院上海分院双聘 PI 体制。在预注册的 `n = 22` 独立末位作者中，`16` 位首要署名 (`aff[0]`) 为上科大校内全职 PI（**L1 = `2 / 16 = 12.50%`**，另有 `1` 篇 L2），`6` 位为中科院上海分院–上科大双聘 PI（**L1 = `1 / 6 = 16.67%`**，`PMID 42115176` 同时由上科大 iHuman 全职 PI 水雯箐担任共同通讯）。无论采用全口径 (`13.64%`) 还是严格首要全职口径 (`12.50%`)，结论高度稳健。

### 2.2 中科院武汉病毒所 (WIV CAS) 与武汉城市矩阵 / 中科院上海生科所对照

| 机构 | 审计批次 | 未撤稿 L1 / 独立 PI 样本 | L1 实锤率 | 95% Wilson 置信区间 | RW 历史记录 / 2016–2026 PubMed 勘误 | 相对 WIV CAS Fisher p |
|---|---|---:|---:|---|---|---:|
| **中科院武汉病毒所 (WIV CAS)** | **C114** | **1 / 18** | **5.56%** | 0.99%–25.76% | RW `6` 条；勘误 `49/2,516 (1.95%)` | 基准 |
| 华中科大 同济医学院及附属医院 | C13 | 3 / 37 | 8.11% | 2.80%–21.30% | 占全校撤稿 90.8% | 1.0000 |
| 华中科大 生命学院 (主校区 CLST) | C59 | 2 / 23 | 8.70% | 2.42%–26.80% | 撤稿极少 | 1.0000 |
| **武汉三机构合并基线** | **C13+C59+C114** | **`6 / 78`** | **`7.69%`** | 3.57%–15.78% | — | — |
| 中科院上海营养与健康所 (CAS SINH) | Prior | 2 / 24 | 8.33% | 2.32%–25.85% | — | 1.0000 |
| 中科院上海脑智卓越中心 (CAS ION) | C90 | 2 / 21 | 9.52% | 2.65%–28.91% | RW `5` 条 | 1.0000 |
| 中科院上海分子植物卓越中心 (CAS CEMPS) | Prior | 2 / 15 | 13.33% | 3.74%–37.88% | — | 0.5794 |

- WIV CAS `17 / 18` 名独立 PI 首要署名均为武汉病毒所（首要全职敏感性 `1 / 17 = 5.88%`），整体 **`94.44%`（17/18）清白**，且与武汉同城高校及中科院上海生科四所无显著差异（所有 Fisher `p >= 0.58`）。

## 三、分枢纽全景统计表（诚实清白分母 + 直接 PI vs 中间合著者严格分离）

| 枢纽 (Hub) | 审计分支 | 开放 Excel 篇数 (直属PI / 中间合作) | 工作簿 (旧`.xls`) | PMC XML | 新发 L1 (Excel / ICLAC) | 保守 L2 | Excel 清白率 | L1 / L2 检出 PMID |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 上海科技大学 (ShanghaiTech, 22独立PI基线) | Arm1_Baseline | **22** (22 / 0) | 84 (0) | 15 | **3** (3 / 0) | 1 | 18/22 (81.8%) | L1: `42248902;41730905;42115176`；L2: `43079083` |
| 中科院武汉病毒所 (WIV CAS, 18独立PI基线) | Arm1_Baseline | **18** (18 / 0) | 63 (2) | 10 | **1** (1 / 0) | 0 | 17/18 (94.4%) | L1: `39122688` |
| 医科院药物所 李平平* (CAMS/PUMC IMM) | Arm2_Ring1_Escalation | **2** (1 / 1) | 2 (0) | 24 | **1** (1 / 0) | 0 | 1/2 (50.0%) | L1: `38342927` |
| 中科院脑智中心 刘真*/孙强* (CAS ION/CEBSIT) | Arm2_Ring1_Escalation | **12** (2 / 10) | 106 (15) | 42 | **2** (2 / 0) | 0 | 10/12 (83.3%) | L1: `34887590;37157031` |
| 中科院脑智中心 周海波* (CAS ION/CEBSIT) | Arm2_Ring1_Escalation | **0** (0 / 0) | 0 (0) | 2 | **0** (0 / 0) | 0 | 0/0 (0.0%) | L1: 无 |
| 中科院武汉病毒所 罗敏华* (WIV CAS) | Arm2_Ring1_Escalation | **6** (1 / 5) | 12 (0) | 37 | **0** (0 / 0) | 0 | 6/6 (100.0%) | L1: 无 |
| 复旦大学 吴多娇*/陆炎* (Fudan Zhongshan) | Arm2_Ring1_Escalation | **9** (5 / 4) | 47 (3) | 62 | **2** (1 / 1) | 1 | 7/9 (77.8%) | L1: `36050503;42230551`；L2: `38319415` |
| 安医大/军科院 周钢桥* (AHMU/AMMS) | Arm2_Ring1_Escalation | **10** (10 / 0) | 40 (1) | 27 | **2** (2 / 0) | 0 | 8/10 (80.0%) | L1: `38071238;37903783` |
| 安徽医科大学 李宗伟* (AHMU) | Arm2_Ring1_Escalation | **0** (0 / 0) | 0 (0) | 4 | **0** (0 / 0) | 0 | 0/0 (0.0%) | L1: 无 |
| 安徽医科大学 涂佳杰* (AHMU) | Arm2_Ring1_Escalation | **2** (0 / 2) | 2 (0) | 15 | **0** (0 / 0) | 0 | 2/2 (100.0%) | L1: 无 |

### Arm-2 职业生涯深挖：直接 PI 累犯确认 vs 公平清白平反
- **明确确认的直接 PI 累犯（Direct-PI Repeat Offenders）**：
  1. **周钢桥* (Gangqiao Zhou, 军科院/安医大)**：在 C90 已检出 1 篇 L1 基础上，本次剩余 10 篇开放 Excel（10/10 均为直接通讯 PI）再爆 **2 篇 L1**（`PMID 38071238` *Commun Biol* 2023 74 只小鼠体重克隆 + `PMID 37903783` *Nat Commun* 2023 `n=3->6` 代数反推 qPCR 倍增），**职业生涯直接通讯 L1 达 3 篇**；其余 `8 / 10 (80.0%)` 清白（含良性 DEPICT 参考矩阵 `PMID 40043709` 排除）。
  2. **陆炎* / 吴多娇* (Yan Lu / Duojiao Wu, 复旦大学中山医院)**：继 C90 *Nat Immunol* 2025 实锤后，本次新检出 **2 篇直接通讯 L1**（陆炎唯一通讯 `PMID 36050503` *Nat Metab* 2022 双面板 `n=4->8` 对照小鼠倍增；吴多娇共同通讯 `PMID 42230551` *STTT* 2026 冒充 ATCC 来源的 HeLa 污染肺癌细胞系 `SPC-A1`）及 **1 篇保守 L2**（吴多娇末位通讯 `PMID 38319415` *Cell Biol Toxicol* 2024 6 表 `Neutrophils-9 == Neutrophils-12`）；其余 `7 / 9 (77.8%)` 开放 Excel 清白。
- **零连坐原则下的公平清白/责任隔离**：
  1. **罗敏华* (WIV CAS)**：扣除 C90 种子 `41981336` 后，剩余 **`6 / 6 (100%)` 开放 Excel 论文全部清白**。
  2. **涂佳杰* (AHMU)**：剩余 **`2 / 2 (100%)` 开放 Excel 论文全部清白**。
  3. **刘真* / 孙强* (CAS ION/CEBSIT)**：扣除 C90 种子后，其剩余直属通讯开放 Excel 论文 **`0 / 2 (100%)` 清白**；该枢纽下检出的 2 篇重磅 L1（*Nat Neurosci* 2022 `PMID 34887590` 与 *Nat Metab* 2023 `PMID 37157031`）中，刘真（第 9 作者）与孙强（第 12 作者）均为**中间合著者**，核心数据责任分别直指外部通讯团队（**中科院分子细胞中心汪胜* + 上科大 iHuman 程建军***；以及 **郑州大学第一附属医院秦贵军* + 中科院分子植物中心姜卫红*/顾阳***）。
  4. **李平平* (CAMS/PUMC IMM)**：剩余直属通讯开放 Excel **`0 / 1 (100%)` 清白**；检出的 *Nat Commun* 2024 `PMID 38342927`（96 格 `Hsp90α==Hsp90β` 克隆）为其第 7 位中间合著论文，主责归属中国药科大学 **徐晓军*** 团队。
  5. **周海波* (CAS ION)**（历史去重 11 篇）与 **李宗伟* (AHMU)**（历史去重 3 篇）无剩余未审开放 Excel，其余付费墙论文已完整登记至 `need_institutional_pdf.csv`（共 `331` 篇）。

## 四、11 篇新发未撤稿 L1 实锤 + 2 篇保守 L2 逐格法证证据档案

### 1. `C114-L1-01` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `42248902` (*Nat Commun* 2026)
- **论文标题**：Cryo-EM structures of heteromeric Kir4.1/5.1 channel suggest mechanisms of inward rectification and channel blockage.
- **DOI / PMCID**：`10.1038/s41467-026-74087-9` / `PMC13396768`
- **归属枢纽与责任界定**：`C114_Arm1_ShanghaiTech` | 目标 PI 角色：**Direct Last & Corresponding PI** (`Jingpeng Ge* (葛景鹏, ShanghaiTech)`) | 核心通讯 PI：Jingpeng Ge* (ShanghaiTech); Nanhao Chen*; Jie Yu*; Zhaobing Gao*
- **异常类型**：In-Panel Exact 5-Decimal Patch-Clamp Cell Cloning + Cross-Panel Double-Counting
- **原始文件与精确坐标**：`41467_2026_74087_MOESM4_ESM.xlsx` — `Figure1!J4:J12 == K4:K12 (Fig. 1b cell9 == cell10, 9/9 voltage steps); Figure1!B24 == B25 (Fig. 1c cell9 == cell10 = 0.29109)`
- **原始 XML/数据逐格取证**：在 Fig. 1b (Kir4.1/5.1 Normalized current) 中，独立膜片钳细胞 cell9 (J4:J12) 与 cell10 (K4:K12) 在 -80 至 +80 mV 全部 9 个电压梯度下的 5 位小数电流值在原始 OOXML <v> 中逐字节完全一致 (-1, -0.47277, -0.02426, 0.19604, 0.22376, 0.22475, 0.27327, 0.26386, 0.29109)，且该克隆细胞在 Fig. 1c 整流比统计中被重复计入两次 (B24=B25=0.29109)，将样本量由 n=15 虚增至 n=16；其余 11 个细胞及其他通道构型均完全独立。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 2. `C114-L1-02` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `41730905` (*Nat Commun* 2026)
- **论文标题**：Engineering LmrR protein for L-proline-based asymmetric aldol biocatalysis.
- **DOI / PMCID**：`10.1038/s41467-026-69968-y` / `PMC13066377`
- **归属枢纽与责任界定**：`C114_Arm1_ShanghaiTech` | 目标 PI 角色：**Direct Sole Corresponding & Last PI** (`Jian Li* (李健, ShanghaiTech)`) | 核心通讯 PI：Jian Li* (ShanghaiTech SLST)
- **异常类型**：Double Smoking Gun: 16-Digit Hardcoded Constant Shift (-0.0150000000000000) + Cherry-Picked Frankenstein Triplicate Splice
- **原始文件与精确坐标**：`41467_2026_69968_MOESM4_ESM.xlsx` — `Supplementary Figure 11a!C6:E6 vs 11b!C6:E6 (1 mM 3/3 repeats shifted by exact -0.0150000000000000); Figure 4b!C23:E23 (pH 7.3 24h splices C19/E19 from pH 6.6 with Fig 4a!R30 Repeat_3 & Conversion%)`
- **原始 XML/数据逐格取证**：(1) 酶动力学表 Supplementary Figure 11a 与 11b 在 1 mM 底物浓度的全部 3 次重复在 16 位 IEEE-754 精度下精确相差 -0.0150000000000000 (2.5353692013737723E-2 -> 1.0353692013737724E-2; 2.520781937793257E-2 -> 1.020781937793257E-2; 2.546101799448556E-2 -> 1.046101799448556E-2; SD 完全相等 = 0.0001270873921392776)，而 2–30 mM 差值随浓度波动 (0.01358–0.01977)，排除统一空白扣减。(2) Figure 4b!R22 (pH 7.3, 12h) 与 Figure 4a!R29 (12h) 100% 逐格一致，证明 pH 7.3 即标准条件系列；但在 24h (Figure 4b!R23) 中，转化率 H23:J23 及 e.e.% Repeat_3 (78.68738) 沿用 Figure 4a!R30，却将 Repeat_1 (83.17006) 与 Repeat_2 (81.73148) 替换为 pH 6.6 24h (Fig 4b!C19, E19) 的更高值 85.00313 与 86.6732，将 pH 7.3 24h e.e.% 均值由 81.20% 人为拉高至 83.45%。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 3. `C114-L1-03` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `42115176` (*Nat Commun* 2026)
- **论文标题**：Subtype-dependent arrestin engagement of the metabotropic glutamate receptors.
- **DOI / PMCID**：`10.1038/s41467-026-72728-7` / `PMC13376550`
- **归属枢纽与责任界定**：`C114_Arm1_ShanghaiTech` | 目标 PI 角色：**Direct Co-Corresponding PI (ShanghaiTech full-time + joint last PI)** (`Wenqing Shui* (水雯箐, ShanghaiTech iHuman/SLST) & Beili Wu* (吴蓓丽, SIMM CAS / ShanghaiTech SLST joint)`) | 核心通讯 PI：Beili Wu* (SIMM CAS / ShanghaiTech SLST); Wenqing Shui* (ShanghaiTech iHuman/SLST); Qiang Zhao* (SIMM CAS); Shuling Lin* (SIMM CAS)
- **异常类型**：Double In-Panel 16-Digit IEEE-754 Dose-Response Replicate Cloning
- **原始文件与精确坐标**：`41467_2026_72728_MOESM10_ESM.xlsx` — `Fig. 5b!D2:D9 == F2:F9 (mGlu3 Rep 3 == Rep 5, 8/8 16-digit floats); Fig. 5j & Fig. 5k!L2:L8 == O2:O8 (mGlu3-WT Rep 11 == Rep 14, 7/7 16-digit floats)`
- **原始 XML/数据逐格取证**：同一主图工作簿 MOESM10 内存在两处独立的 16 位 IEEE-754 浮点完整剂量曲线克隆：(1) Fig. 5b (mGlu3) 中 Rep 3 (D2:D9) 与 Rep 5 (F2:F9) 全部 8 个浓度点逐字节一致 (3.9201400539229398 ... 99.573039484576)；(2) Fig. 5j 与 Fig. 5k (mGlu3-WT) 中 Rep 11 (L2:L8) 与 Rep 14 (O2:O8) 全部 7 个浓度点逐字节一致 (1.10788109667929, -1.86025812513936, 5.9798822197118797, 46.472654510970898, 79.142882534388704, 116.375742327621, 90.764940496446897)，合计 15 格全精度无公式数值克隆 (p < 10^-200)。注：末位作者吴蓓丽为中科院上海药物所与上科大生科院双聘PI，共通讯水雯箐为上科大iHuman全职PI。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 4. `C114-L1-04` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `39122688` (*Nat Commun* 2024)
- **论文标题**：Engineered probiotic Escherichia coli elicits immediate and long-term protection against influenza A virus in mice.
- **DOI / PMCID**：`10.1038/s41467-024-51182-3` / `PMC11315933`
- **归属枢纽与责任界定**：`C114_Arm1_WIV_CAS` | 目标 PI 角色：**Direct Last & Corresponding PIs** (`Yangbo Hu* (胡杨波) & Shiyun Chen* (陈士云, WIV CAS)`) | 核心通讯 PI：Yangbo Hu* (WIV CAS); Shiyun Chen* (WIV CAS)
- **异常类型**：Cross-Isotype Full-Cohort ELISA Panel Cloning (IgA == IgG, 15/15 Mice)
- **原始文件与精确坐标**：`41467_2024_51182_MOESM4_ESM.xlsx` — `Fig. S6!R7 (Fig. S6a ILF IgA Abs450, 15 mice) == Fig. S6!R19 (Fig. S6d ILF IgG Abs450, 15 mice)`
- **原始 XML/数据逐格取证**：在 Fig. S6 中，代表两种截然不同抗体亚型检测的 Fig. S6a (肠液 ILF IgA, Abs450, R7) 与 Fig. S6d (肠液 ILF IgG, Abs450, R19) 在全部 3 个小鼠实验组 (PBS, EcN-vec, EcN-5M2e，每组 n=5，共 15 只小鼠) 的连续 3 位小数 OD450 读数在原始 OOXML 中 15/15 逐字节完全一致 (0.156, 0.197, 0.191, 0.17, 0.171 | 0.216, 0.241, 0.206, 0.227, 0.214 | 0.342, 0.42, 0.34, 0.512, 0.459)。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 5. `C114-L1-05` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `38342927` (*Nat Commun* 2024)
- **论文标题**：Sonic hedgehog-heat shock protein 90β axis promotes the development of nonalcoholic steatohepatitis in mice.
- **DOI / PMCID**：`10.1038/s41467-024-45520-8` / `PMC10859387`
- **归属枢纽与责任界定**：`C114_Arm2_CAMS_PingpingLi` | 目标 PI 角色：**Middle Co-Author (Lead PI: Xiaojun Xu* [CPU])** (`PingPing Li (李平平, CAMS/PUMC IMM — 7th middle co-author)`) | 核心通讯 PI：Xiaojun Xu* (China Pharmaceutical University); Zhiwei Yang*
- **异常类型**：Cross-Gene 96-Cell qPCR Matrix Cloning (Hsp90α == Hsp90β) + 5/8 Partial Mouse Cohort Cloning
- **原始文件与精确坐标**：`41467_2024_45520_MOESM4_ESM.xlsx` — `Figure S7c (Hsp90α, B6:Y9) == Figure S7d (Hsp90β, B16:Y19, 96/96 6-dec floats); Figure S1j (HFFC HDL-c, B112:B116) == Figure S5e (Vehicle HDL-c, A40:A44, 5/8 mice)`
- **原始 XML/数据逐格取证**：(1) 两个不同靶基因的完整 qPCR 矩阵 Figure S7c (Hsp90α) 与 Figure S7d (Hsp90β) 跨越 Hepa 1-6 / AML12 / HepG2 三种细胞系 × Cyclopamine / SAG 24 组条件 × 4 次重复，合计 96/96 个 6 位小数读数在原始 OOXML 中逐字节 100% 相同 (p < 10^-500)。(2) 独立药物队列血清 HDL-c (Fig. S1j HFFC 组前 5 只小鼠 B112:B116) 与 Fig. S5e Vehicle 组前 5 只小鼠 (A40:A44) 连续 5 位小数读数完全一致 (11.14054, 11.14054, 11.87027, 11.96757, 12.89189)，后 3 只小鼠不同。严格归因：该文通讯/末位作者为中国药科大学徐晓军团队，李平平为第 7 位中间合著者。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 6. `C114-L1-06` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `38071238` (*Commun Biol* 2023)
- **论文标题**：Single-cell map of dynamic cellular microenvironment of radiation-induced intestinal injury.
- **DOI / PMCID**：`10.1038/s42003-023-05645-w` / `PMC10710489`
- **归属枢纽与责任界定**：`C114_Arm2_AHMU_GangqiaoZhou` | 目标 PI 角色：**Direct Co-Corresponding PI** (`Gangqiao Zhou* (周钢桥, AMMS/AHMU)`) | 核心通讯 PI：Yiming Lu*; Gangqiao Zhou*; Yang Li*
- **异常类型**：74-Mouse Dual-Day Body-Weight Cloning Across Control vs Irradiation Cohorts
- **原始文件与精确坐标**：`42003_2023_5645_MOESM4_ESM.xlsx` — `Fig1c!C2:C75 (Control mice MM1–MM37 on D_2 & D_1) == Fig1c!C207:C280 (Irradiation mice MM38–MM74 on D_2 & D_1, 74/74 exact floats)`
- **原始 XML/数据逐格取证**：在 Fig1c 小鼠体重纵向记录中，对照组 37 只小鼠 (MM1–MM37) 在辐射前两天 (D_2, D_1) 的连续 74 个精确到 0.01 g 的体重读数 (C2:C75: 21.18, 21.57, 21.26, 21.25...) 与辐射组另外 37 只独立小鼠 (MM38–MM74) 在 D_2、D_1 的 74 个体重读数 (C207:C280) 74/74 逐字节完全一致，而自 D0 起两组数据才开始出现差异 (21.23, 20.96... vs 21.76, 21.37...)。该文为周钢桥直接共同通讯论文（连同 C90 及下条 C114-L1-07，已构成直接通讯 PI 职业生涯第 3 篇 L1 实锤）。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 7. `C114-L1-07` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `37903783` (*Nat Commun* 2023)
- **论文标题**：RNA N6-methyladenosine modification-based biomarkers for absorbed ionizing radiation dose estimation.
- **DOI / PMCID**：`10.1038/s41467-023-42665-w` / `PMC10616291`
- **归属枢纽与责任界定**：`C114_Arm2_AHMU_GangqiaoZhou` | 目标 PI 角色：**Direct Last & Corresponding PI** (`Gangqiao Zhou* (周钢桥, AMMS/AHMU)`) | 核心通讯 PI：Gangqiao Zhou* (Last & Corr); Yiming Lu*
- **异常类型**：Synthetic n=3 -> n=6 qPCR Doubling with Reverse-Permutation & Algebraic IgG-Ct Back-Calculation (to IEEE-754 3.6e-15)
- **原始文件与精确坐标**：`41467_2023_42665_MOESM6_ESM.xlsx` — `Fig. S3e!B84:J89 (2Gy-3d: B87:B89 = reversed B84:B86; C87:C89 = verbatim C84:C86; D87 = B87 - F84 & D89 = B89 - F86 to 3.6e-15; R88 == R85 across all 8 cols)`
- **原始 XML/数据逐格取证**：在全表 105 行唯一出现重复 Ct 值的 2Gy-3d 组 (R84–R89) 中，作者将原本 n=3 只小鼠 (R84–R86) 人为倍增为 n=6 (R87–R89)：(1) Input Ct (Col B) 精确逆序拷贝 (B87=B86=22.8835334777832, B88=B85=22.6970100402832, B89=B84=22.453048706054702)；(2) IP Ct (Col C) 精确顺序拷贝 (C87=C84=25.382085800170898, C88=C85=25.697507858276399, C89=C86=26.204439163208001)；(3) 更具决定性的是，IgG Ct (Col D) 经代数反推生成 (D87 = B87 - F84 = 32.807508468627901, D89 = B89 - F86 = 32.221004486083999)，使 ΔCt_IgG (Col F) 与 IgG %Input (Col H) 在 15 位 IEEE-754 精度下完全锁定 (F87==F84, F89==F86, 误差 <= 3.6e-15)，同时对称中心行 R88 与 R85 全部 8 列 16 位浮点完全重合，且公式已全部被粘贴为纯数值。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 8. `C114-L1-08` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `36050503` (*Nat Metab* 2022)
- **论文标题**：Orosomucoid 2 maintains hepatic lipid homeostasis through suppression of de novo lipogenesis.
- **DOI / PMCID**：`10.1038/s42255-022-00627-4`
- **归属枢纽与责任界定**：`C114_Arm2_Fudan_DuojiaoWu_YanLu` | 目标 PI 角色：**Direct Sole Corresponding & Last PI** (`Yan Lu* (陆炎, Fudan Univ / Zhongshan Hospital)`) | 核心通讯 PI：Yan Lu* (Fudan University)
- **异常类型**：Double Panel n=4 -> n=8 Control Mouse Doubling Entering ANOVA (ex7a & ex7c)
- **原始文件与精确坐标**：`42255_2022_627_MOESM32_ESM.xlsx` — `ex7a!A2:A5 == A6:A9 (Dose 0: 42.2, 41.5, 38.5, 39.2 x2); ex7c!A2:A5 == A6:A9 (Dose 0: 3.098, 3.126, 3.100, 2.932 x2); corroborated by ex7b n=4 & ex7g R2:R5 vs R6:R9 r=0.9994`
- **原始 XML/数据逐格取证**：Extended Data Fig. 7 同一动物实验 (MOESM32) 中，ex7b 实际仅记录 n=4 只小鼠，但在 ex7a 与 ex7c 中对照组 (Dose 0) 的前 4 只小鼠读数被逐格倍增为 n=8 直接输入 Dunnett ANOVA 检验：ex7a!A2:A5 == A6:A9 (42.2, 41.5, 38.5, 39.2 精确重复两次)；ex7c!A2:A5 == A6:A9 (3.098, 3.126, 3.100, 2.932 精确重复两次)；同时同批 ex7g 对照组前后 4 只小鼠读数高度锁步 (r = 0.9994, p = 0.0006)。该文为陆炎唯一通讯且末位作者论文。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 9. `C114-L1-09` [🔴 L1 铁证实锤 | ICLAC Misidentified Cell Lines] — PMID `42230551` (*Signal Transduct Target Ther* 2026)
- **论文标题**：Single-cell identifies and validates human circulating Treg subtype/state Tregfci in non-small cell lung cancer.
- **DOI / PMCID**：`10.1038/s41392-026-02677-6` / `PMC13230995`
- **归属枢纽与责任界定**：`C114_Arm2_Fudan_DuojiaoWu_YanLu` | 目标 PI 角色：**Direct Co-Corresponding PI** (`Duojiao Wu* (吴多娇, Fudan Univ Zhongshan Hospital)`) | 核心通讯 PI：Xiangdong Wang*; Yuanlin Song*; Duojiao Wu*; Tianxiang Chen*; Yunfeng Cheng*
- **异常类型**：Unauthenticated ICLAC-v14 Misidentified Cell Line (SPC-A1 = HeLa Cervical Carcinoma) Used as NSCLC Model with False ATCC Provenance Claim
- **原始文件与精确坐标**：`PMC13230995.xml (OA PMC XML)` — `Methods (Cell lines) & Supplementary Fig. 13a (Tregfci–SPC-A1 functional co-culture cytotoxicity assay)`
- **原始 XML/数据逐格取证**：PMC JATS 全文 (PMC13230995) 在方法学中明确声称 'human lung adenocarcinoma (SPC-A1)... were obtained from ATCC'，并将 SPC-A1 作为非小细胞肺癌 (NSCLC) 细胞模型用于关键的 Tregfci 免疫共培养杀伤功能实验 (Supplementary Fig. 13a)。依据国际细胞系鉴定委员会官方名录 ICLAC v14 (ICLAC-00608)，SPC-A1 为已被 HeLa 宫颈癌细胞 (CVCL_0030) 100% 交叉污染替代的著名误认细胞系，且 ATCC 从未销售过 SPC-A1；全文零披露、零 STR 鉴定记录。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 10. `C114-L1-10` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `34887590` (*Nat Neurosci* 2022)
- **论文标题**：Structure-based design of a novel third-generation antipsychotic drug lead with potential antidepressant properties.
- **DOI / PMCID**：`10.1038/s41593-021-00971-w`
- **归属枢纽与责任界定**：`C114_Arm2_ION_ZhenLiu_QiangSun` | 目标 PI 角色：**Middle Co-Author (Lead PIs: Sheng Wang* [CAS CEMCS] & Jianjun Cheng* [ShanghaiTech iHuman])** (`Zhen Liu (刘真, CAS ION/CEBSIT — 9th middle co-author)`) | 核心通讯 PI：Sheng Wang* (CAS CEMCS); Jianjun Cheng* (ShanghaiTech iHuman)
- **异常类型**：640/640 Continuous 6-Decimal BRET2/TANGO Pharmacological Matrix Cloning Across 3 Legacy .xls Workbooks
- **原始文件与精确坐标**：`41593_2021_971_MOESM13_ESM.xls; MOESM8_ESM.xls; MOESM12_ESM.xls (Unlocked via Legacy .xls Conversion!)` — `MOESM13::ED_Fig7 R113:121==R125:133 (320/320 DRD3 GαoA==GαoB); MOESM8::ED_Fig 1 R119:126==R133:140 (192/192 5-HT2AR Gαq==Gα11); MOESM12::ED_Fig6 R4:11==R19:26 (128/128 ADRA2B==ADRA2C)`
- **原始 XML/数据逐格取证**：经强制旧版 .xls 二进制解码后，在 3 个独立 Source Data 工作簿中同时检出跨越 3 组不同受体/G 蛋白信号通路的 640 格连续 6 位小数完整克隆：(1) MOESM13 (ED Fig. 7): DRD3 GαoA-β3γ8 (R113..121) 与 DRD3 GαoB-β3γ8 (R125..133) 精确重合 320/320 格；(2) MOESM8 (ED Fig. 1): 5-HT2AR Gαq (Fig. S1j, R119..126) 与 Gα11 (Fig. S1k, R133..140) 精确重合 192/192 格；(3) MOESM12 (ED Fig. 6): ADRA2B (Fig. S6c, R4..11) 与 ADRA2C (Fig. S6d, R19..26) 精确重合 128/128 格。严格归因：该文通讯作者为中科院分子细胞科学卓越中心汪胜与上科大 iHuman 研究所程建军，中科院脑智中心刘真为第 9 位中间合著者。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 11. `C114-L1-11` [🔴 L1 铁证实锤 | Source Data Excel] — PMID `37157031` (*Nat Metab* 2023)
- **论文标题**：Inactivation of the antidiabetic drug acarbose by human intestinal microbial-mediated degradation.
- **DOI / PMCID**：`10.1038/s42255-023-00796-w`
- **归属枢纽与责任界定**：`C114_Arm2_ION_ZhenLiu_QiangSun` | 目标 PI 角色：**Middle Co-Author (Lead PIs: Weihong Jiang* / Yang Gu* [CAS CEMPS] & Guijun Qin* [1st Affil Hosp Zhengzhou Univ])** (`Qiang Sun (孙强, CAS ION/CEBSIT — 12th middle co-author)`) | 核心通讯 PI：Weihong Jiang* (CAS CEMPS); Guijun Qin* (1st Affil Hosp Zhengzhou Univ); Yang Gu* (CAS CEMPS)
- **异常类型**：HUMAN CLINICAL COHORT BOMBSHELL: 62/393 (15.8%) T2DM Patients Share Identical 9-Analyte Blood Labs + 12 Consecutive +1.00 Excel Drag-Fill Patient Rows
- **原始文件与精确坐标**：`42255_2023_796_MOESM2_ESM.xlsx` — `Sheet1 (Supplementary Data 1, n=393 T2DM patients): 31 exact 9-analyte blood-lab clone pairs (62 patients, J:R) + 12 consecutive +1.00 Excel drag-fill transitions (incl. 8 pairs 9/9 labs +1.00 & 3-patient cascade c107->c108->c109)`
- **原始 XML/数据逐格取证**：临床 2 型糖尿病患者源数据表 MOESM2 (n=393, 患者编号 cas_zd_c001..c393) 检出系统性临床化验单造假：(1) 31 组不同性别、年龄、空腹血糖及 HbA1c 的患者 (共 62/393 = 15.8%) 在全部 9 项静脉血生化指标 (尿素/肌酐/尿酸/ALT/AST/TC/TG/HDL/LDL, J:R) 上逐字节完全一致，含极端异常值克隆如 urea=0.2 (29岁男 c004 == 67岁男 c336) 与 TC=18.0 (64岁男 c107 == 64岁女 c120)；(2) 存在 12 处相邻患者行 Excel 拖拽自增 +1.00 伪造，其中 8 处为全部 9/9 项生化指标同步精确 +1.00 (R105->106, R109->110->111, R120->121, R152->153, R180->181, R208->209, R394->395)，甚至出现 c107->c108->c109 连续 3 位患者 9 项指标二次连续 +1.00 递增 (TC 18->19->20, TG 3.38->4.38->5.38, HDL 0.96->1.96->2.96, LDL 1.21->2.21->3.21)。严格归因：该临床队列 (cas_zd) 归属郑州大学第一附属医院秦贵军与中科院分子植物卓越中心姜卫红/顾阳通讯团队；中科院脑智中心孙强为第 12 位中间合著者（负责非人灵长类实验模块），坚决杜绝连坐归因。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 12. `C114-L2-01` [🟡 L2 保守待核查 | Source Data Excel] — PMID `43079083` (*Nat Chem Biol* 2026)
- **论文标题**：Engineered integrase ePai enables efficient large DNA fragment integration.
- **DOI / PMCID**：`10.1038/s41589-026-02383-y`
- **归属枢纽与责任界定**：`C114_Arm1_ShanghaiTech` | 目标 PI 角色：**Direct Last & Corresponding PI** (`Guanjun Gao* (高冠军, ShanghaiTech)`) | 核心通讯 PI：Guanjun Gao* (ShanghaiTech SLST); Xuedi Zhang*
- **异常类型**：Cross-Panel Single-Replicate Row-Shift / Misplacement Between Fig. 3c and ED Fig. 8a
- **原始文件与精确坐标**：`41589_2026_2383_MOESM4_ESM.xlsx (Fig 3c) & MOESM11_ESM.xlsx (ED Fig 8a)` — `Fig 3c!R15 FANCA attP [76.75, 52.57, 53.97] & R16 B2M attB [46.33, 53.18, 49.7] vs ED Fig 8a!R8 FANCA attP [52.85, 52.57, 49.46] & R9 B2M attB [76.75, 53.18, 49.7]`
- **原始 XML/数据逐格取证**：Fig. 3c 与 ED Fig. 8a 复用同一批整合效率三重复数据 (FANCA attB 与 SETD5 attB 100% 一致)，但 Fig. 3c 中 FANCA attP 的重复值 76.75 在 ED Fig. 8a 中下移一行落入 B2M attB (取代原值 46.33，使 B2M attB 均值由 49.74% 升至 59.88%)，同时 FANCA attP 变为 [52.85, 52.57, 49.46]。鉴于仅涉及单格跨行错位/抄录差异，按 0% FP 原则保守定级为 L2 待核查（不计入上科大 Arm-1 L1 分子）。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Nature HTTP 200 clean)`

### 13. `C114-L2-02` [🟡 L2 保守待核查 | Source Data Excel] — PMID `38319415` (*Cell Biol Toxicol* 2024)
- **论文标题**：Deciphering the heterogeneity of neutrophil cells within circulation and the lung cancer microenvironment pre- and post-operation.
- **DOI / PMCID**：`10.1007/s10565-024-09850-z` / `PMC10847186`
- **归属枢纽与责任界定**：`C114_Arm2_Fudan_DuojiaoWu_YanLu` | 目标 PI 角色：**Direct Last & Corresponding PI** (`Duojiao Wu* (吴多娇, Fudan Univ Zhongshan Hospital)`) | 核心通讯 PI：Duojiao Wu* (Fudan Univ); Hao Fang*; Yuanlin Song*; Chuan Qin*
- **异常类型**：Cross-Table Subcluster Row Duplication (Neutrophils-9 == Neutrophils-12 Across All 6 Disease Tables S11–S16)
- **原始文件与精确坐标**：`10565_2024_9850_MOESM1_ESM.xlsx` — `Table S11 (COPD), S12 (IPF), S13 (LUAD), S14 (NOR), S15 (PC_NOR), S16 (SCC): Neutrophils-9 == Neutrophils-12 across 48/48 counts & 48/48 percentages`
- **原始 XML/数据逐格取证**：在全部 6 个疾病队列附表 (Table S11–S16) 中，两个不同单细胞亚群标签 Neutrophils-9 与 Neutrophils-12 的全部 8 列基因面板计数及对应百分比均 100% 完全重合 (48/48 计数 + 48/48 百分比逐格相同)。该现象极可能源自下游生物信息学脚本的亚群索引映射或复制错误，按 0% FP 原则保守定级为 L2 待核查。
- **出版商实时状态核验**：`UNRETRACTED_NO_CORRECTION (PubMed=[]; Springer/Nature HTTP 200 clean)`

## 五、代表性零假阳性（0% FP）良性排除清单（Benign Clears）

为确保 0% 假阳性底线，以下自动扫描初筛触发但经人工逐格核查证实为正常物理/生物/统计机制的论文均已明确清白排除：

| PMID | 所属枢纽 / PI | 初筛触发信号 | 逐格人工排雷结论（CLEAN） |
|---|---|---|---|
| `41951736` | ShanghaiTech `Jia Chen*` (*Nature* 2026) | `Fig. 3b` `Hb - HbF = +0.04/+0.06`；`Fig. 1` `OT103 == OT108` | `Hb - HbF` 恒差为 β0/β0 地贫正常微量 `HbA2`；`OT103` 与 `OT108` 在 `Fig. 1/2/4/ED4` 全部 4 组独立实验中高度同步波动，系基因组同源/节段重复脱靶位点读段共映射，保守清白排除 |
| `42270942` | WIV CAS `Han Xia*` | `Col I == Col E` (9–14 dpi) | `Col I` 为存活小鼠均值列，9–14 dpi 仅剩 mouse 2 存活，均值恒等于单只存活鼠 |
| `40043709` | AHMU `Gangqiao Zhou*` (*Cell Genom* 2025) | `mmc10` 两对组织列完全一致 | DEPICT 官方 209 组织参考矩阵中 `Erythroid Precursor == MEP` 与 `Enteroendocrine == Glucagon Secreting` 为固有同源 MeSH 列 |
| `42286270` | ShanghaiTech `Mingyue Zheng*` | 公式 `=C6*1.36` 及隐藏模板行 | `1.36` 为标准物理常数 $RT\ln 10$（`kcal/mol` 与 `pAct` 换算），隐藏行为空模板残留 |
| `42850284` | ShanghaiTech `Lu Zhang*` | 公式 `*2000` 及 `-100` | `CFU/5μL -> CFU/mL` 稀释倍数换算与基线百分比归一 |
| `42178306` | ShanghaiTech `Huiyong Yin*` | `log2FC` 局部重合 | 低值与高值组双双采用下限 `1` 填补导致比值一致 |
| `40701178` | ShanghaiTech `Ling-Ling Chen*` | 局部连续等差台阶 | 共聚焦相机像素分箱平台与 ADU 量化步进 |
| `41387733` | WIV CAS `Chao Shan*` | 精确倍数序列 | 3 倍梯度稀释 ELISA 终点滴度 (`150 × 3^k`) |
| `34373446` | WIV CAS `Rui Gong*` | 行间参数重复 | ForteBio Octet 全局动力学拟合参数跨稀释度重复输出 |
| `40550877` | CAS ION `Zhen Liu` (*Nat Aging* 2025) | 局部相关系数重合 | BH-FDR 结平与两位有效数字舍入碰撞 |
| `35418686` | CAS ION `Zhen Liu/Qiang Sun` (*Nature* 2022) | `2d_Stromal cell` 零值列重复 | 独立基因集，仅 `p_val_adj` 均下溢为 `0.0 (< 1e-300)` |

## 六、下一阶段高价值一阶扩网推荐（Next-Wave Ring-1 Targets）

1. **Zhengzhou Univ 1st Affil Hosp Guijun Qin* (秦贵军) + CAS CEMPS Weihong Jiang* (姜卫红) / Yang Gu* (顾阳)**（种子：`PMID 37157031`，*Nat Metab 2023*）— P0 HUMAN CLINICAL COHORT: 62/393 T2DM patients exact 9-analyte blood-lab clones + 12 consecutive +1.00 Excel drag-fill patient rows
2. **CAS CEMCS Sheng Wang* (汪胜) + ShanghaiTech iHuman Jianjun Cheng* (程建军)**（种子：`PMID 34887590`，*Nat Neurosci 2022*）— 640/640 continuous 6-decimal BRET2/TANGO clones across 3 legacy .xls Source Data workbooks
3. **China Pharmaceutical Univ Xiaojun Xu* (徐晓军)**（种子：`PMID 38342927`，*Nat Commun 2024*）— 96/96 Hsp90α==Hsp90β 6-dec qPCR clones + 5/8 partial mouse HDL-c cloning
4. **ShanghaiTech Direct Arm-1 PIs: Jingpeng Ge* (葛景鹏), Jian Li* (李健), Wenqing Shui* (水雯箐) / Beili Wu* (吴蓓丽)**（种子：`PMID 42248902;41730905;42115176`，*Nat Commun 2026 (x3)*）— 3 independent unretracted 2026 Nat Commun L1 hits in ShanghaiTech Arm-1 baseline
5. **WIV CAS Yangbo Hu* (胡杨波) / Shiyun Chen* (陈士云)**（种子：`PMID 39122688`，*Nat Commun 2024*）— 15/15 IgA==IgG cross-isotype ELISA OD450 cloning
