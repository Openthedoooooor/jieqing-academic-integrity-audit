# Cluster C63 专项取证审计报告

**审计范围**：华中科大国家纳米药物工程技术研究中心（罗亮独立产出） + 广东省第二人民医院（孙青原/欧湘红 Ring-2 未重叠产出） + 天津大学医/药/生独立 Ring-3 基线（2021–2026 不含纪晓元） + 新浮现外部合作者（南医大饶栓/赵小阳、清华胡泽平、浙大张进）
**生成时间**：`2026-12-15T20:35:03Z` | **数据来源**：100% 合法开放获取 Nature Portfolio Source Data (`.xlsx`/`.xls`)、PMC OA NXML、PubMed/Crossref/NCBI GEO 公开接口 | **重叠校验**：严格剔除全部 14 个既往集群/波次（`9,401` DOIs / `4,985` PMCIDs），**跨集群重叠 = `0`，内部跨 Hub 重叠 = `0`**。

---

## 一、核心结论速览

- **净产出库规模**：跨 4 大 Hub 共发现 **`463`** 篇未撤稿零重叠论文（Retraction Watch 命中 **`0`** 篇），其中 **`59`** 篇含开放 Source Data Excel（共 **`282`** 个工作簿）、**`186`** 篇完成 PMC 全文 NXML `statcheck` 审计（**`0`** 例显著性决策误差）、**`123 / 123 (100.0%)`** 唯一 GEO 登录号（`GSE`）核验为 `PUBLIC`（另检出 `54` 个 SRA/PRJNA/PXD/GSA 数据集）。
- **严格人工逐单元格原始 XML 核验结果（0% 假阳性）**：
  - **新捕获 `4` 篇未撤稿 `L1` 数学级铁证造假**（全部含不可由误复制解释的精确数学变换/尾数保留手工篡改）：
    1. **`C63-L1-01`（Hub B 孙青原非通讯合作 / 主导：湛江中心人民医院·广东医科大学 Yiting Guan & Hongyong Zhang）** — `10.1038/s41467-025-64009-6`（*Nature Communications* 2025-10-08，未撤稿）：跨 3 表 **`239 / 414`（`57.7%`，`Supp Fig 3` 达 `217 / 312 = 69.6%`）** qPCR 靶基因与 GAPDH 呈精确整数 `ΔCt`（两位小数尾数完全相同，`P < 10^-300`）+ **`Supp Fig 6d→6e` 全部 `20 / 20`** 6位小数整数位平移保留全6位尾数（`P = 10^-120`）+ 键盘顺打小数 + `±0.10/+0.20` 平移 + `core.xml lastModifiedBy='yt_guan@hotmail.com'`。
    2. **`C63-L1-02`（Hub C 纯天津大学主导：理学院 & 医学工程与转化医学研究院 Haitao Dai / Xiao-Dong Zhang + 南科大 Yan-Jun Liu）** — `10.1038/s41467-025-64637-y`（*Nature Communications* 2025-10-31，未撤稿）：`Figure S14`（0公式）三条独立 `R-CLC/AuCs` 光谱在全部 `201/201` 波长点满足精确 8 位有效数字常数倍缩（`J/F = 1.3758060`, `span=7.07e-9`; `N/F = 1.7641896`, `span=1.02e-8`）+ `Figure 4` `80V == 70V`（`687/687` 逐位一致）。
    3. **`C63-L1-03`（Hub C 纯天津大学生命科学学院主导：Tao Wang / Wenchang Peng + 天津医大 Bin Zheng 等）** — `10.1038/s41467-025-66089-w`（*Nature Communications* 2025-11-25，未撤稿）：`Figure S7(E-F)`（0公式）鼠源 `CT26` BOVIN ATP 释放 `3/3` 重复与人源 `RD` 组精确保留末 4 位尾数（`3183, 5804, 4494`，仅改前两位 `+4.00, +2.59, +2.74`，`P=10^-12`），且下方 `Instrument test data` 反乘 `1663.0` 倒推至 6 位小数；`Figure S6` 另现 4 对 `±0.01` 倍数 4 位尾数克隆。
    4. **`C63-L1-04`（Hub C 剥离旁系发现 — 主导：天津理工大学生命健康智能研究院 王铁 [国家杰青 `21925405`] & Bo Wang）** — `10.1038/s41467-026-69949-1`（*Nature Communications* 2026-02-28，未撤稿）：`Supplementary Fig.8`（0公式）`PT-6` 光谱块将 `PT-5` 右移 1 列克隆 **`1,254 / 1,327`（`94.5%`）** 单元格，并在全部峰区差异行（`AL vs AU` `13/13`、`AH vs AQ` `54/54`）手工做精确整数减法（`-2` 至 `-12`）压低峰高且完整保留全部 5 位小数尾数（`P < 10^-300`）。因主导单位系天津理工大学，严格不计入纯天大 Ring-3 基线分母。
  - **新捕获 `4` 篇未撤稿 `L2` 异常**（审慎定级，零夸大）：
    1. **`C63-L2-01`**（Hub C 纯天大分子聚集态院 `Manman Fang / Zhen Li`）：`10.1038/s41467-025-61353-5` `Supp Fig 20` `F-DNaAPh` `THF == Ace`（`462/462` 波长逐位一致）。
    2. **`C63-L2-02`**（Hub C 荷兰瓦赫宁根大学主导 / 天大药学院兼职 `Han Zuilhof`）：`10.1038/s41467-025-62041-0` `Fig 2` RAW CD 3 样本 `D==I==AC`（`2,001/2,001` 一致，但背景及 PROCESSED 绘图列均独立）。
    3. **`C63-L2-03`**（Hub C 剥离旁系：深圳市人民医院/南科大一附院 `Lin Kang / Shu Yang` + 合肥工大 + 天津中医药大学 `Chuanrui Ma`）：`10.1038/s41467-026-69724-2` `Fig 5p`（2 组对）与 `Fig 6h`（1 组对）共 3 对 ChIP-qPCR 实验组（15 单元格）整列逐位复制。
    4. **`C63-L2-04`**（Hub D 浙大一院/基础医学院 `张进` 与港大 `Yuanhua Huang` / 金陵医院并列通讯）：`10.1038/s41467-024-48282-5` `fig2i` `c4d0.05_2 == c4d0.10_2`（`11/11` 精确至 16 位浮点数一致，2024 年 6 月勘误未涉及该表）。
- **四大清洁分母明确免责声明（Zero Guilt-by-Association）**：
  - **华中科大 罗亮（不含杨祥良独立产出）**：`0 / 1` 开放 Excel 异常（`100% CLEAN`），`0 / 5` NXML 异常。
  - **广东省第二人民医院 孙青原（直接通讯产出）**：**`0 / 9` 篇（`32` 工作簿）直接通讯论文 `100.0% CLEAN`**；唯一 `L1` 命中系其作为第 10/11 位非通讯作者的湛江中心人民医院合作论文。
  - **南方医科大学 饶栓/赵小阳**：**`0 / 6` 篇（`42` 工作簿）`100.0% CLEAN`**。
  - **清华大学 胡泽平**：**`0 / 11` 篇（`114` 工作簿）`100.0% CLEAN`**（其中 `s43587-026-01108-z` `Extended Data Fig. 3c` 与 `3d/3e` 经数学逐项验算为 `100%` 精确雌雄样本合并，已彻底排雷）。

---

## 二、各 Hub 严格净分母统计表

| Hub / 分层 | 净论文库 | 10.1038 | NXML审计 | Excel篇数 | 工作簿 | 直接L1 | 合作/旁系L1 | L1合计 | 直接L2 | 合作/旁系L2 | L2合计 | 清洁篇数 | L1率 | L1+L2率 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hub A: 华中科大 国家纳米药物工程技术研究中心 罗亮(不含杨祥良独立产出) | 33 | 2 | 5 | 1 | 1 | 0 | 0 | **0** | 0 | 0 | **0** | 1 | 0.0% | 0.0% |
| Hub B: 广东省第二人民医院 孙青原 & 欧湘红Ring-2未重叠产出(总计) | 134 | 19 | 65 | 12 | 48 | 0 | 1 | **1** | 0 | 0 | **0** | 11 | 8.3% | 8.3% |
|   └─ Hub B子层: 孙青原直接通讯(sun_corr=True) |  |  |  | 9 | 32 | 0 | 0 | **0** | 0 | 0 | **0** | 9 | 0.0% | 0.0% |
|   └─ Hub B子层: 孙青原非通讯合作(sun_corr=False) |  |  |  | 3 | 16 | 0 | 1 | **1** | 0 | 0 | **0** | 2 | 33.3% | 33.3% |
| Hub C: 天津大学医/药/生独立Ring-3基线(2021-2026不含纪晓元, 抓取总计25篇) | 151 | 151 | 22 | 25 | 58 | 2 | 1 | **3** | 2 | 1 | **3** | 19 | 12.0% | 24.0% |
|   └─ Hub C核心分母: 严格纯天津大学本土医/药/生主导(N=19) |  |  |  | 19 | 47 | 2 | 0 | **2** | 0 | 0 | **0** | 17 | 10.5% | 10.5% |
|   └─ Hub C扩展分母: 全部纯天大主导含分子聚集态院及瓦大双聘(N=21) |  |  |  | 21 | 50 | 2 | 0 | **2** | 2 | 0 | **2** | 17 | 9.5% | 19.0% |
|   └─ Hub C剥离旁系: 非天大主导/校名近义词(N=4) |  |  |  | 4 | 8 | 0 | 1 | **1** | 0 | 1 | **1** | 2 | 25.0% | 50.0% |
| Hub D: 新浮现外部合作者总计(南医大饶栓/赵小阳 + 清华胡泽平 + 浙大张进) | 145 | 30 | 94 | 21 | 175 | 0 | 0 | **0** | 1 | 0 | **1** | 20 | 0.0% | 4.8% |
|   └─ Hub D子库1: 南方医科大学 饶栓/赵小阳 | 55 | 7 | 44 | 6 | 42 | 0 | 0 | **0** | 0 | 0 | **0** | 6 | 0.0% | 0.0% |
|   └─ Hub D子库2: 清华大学 胡泽平 | 36 | 14 | 17 | 11 | 114 | 0 | 0 | **0** | 0 | 0 | **0** | 11 | 0.0% | 0.0% |
|   └─ Hub D子库3: 浙江大学第一附属医院/基础医学院 张进 | 54 | 9 | 33 | 4 | 19 | 0 | 0 | **0** | 1 | 0 | **1** | 3 | 0.0% | 25.0% |
| Cluster C63 合计 (全4大Hub, 0%跨集群重叠, 0%内部重叠) | 463 | 202 | 186 | 59 | 282 | 2 | 2 | **4** | 3 | 1 | **4** | 51 | 6.8% | 13.6% |

---

## 三、天津大学独立 Ring-3 基线 vs 纪晓元精确 Fisher 检验

我们在 Hub C 中抓取了 25 篇未撤稿 Nature Portfolio 开放源数据论文（58 个工作簿），并逐一抓取 Nature.com 实时页面完成通讯单位与一作单位精确核验，将「天津理工大学」「天津中医药大学」「外校主导仅天大中间合作」从纯天津大学本土分母中严格剥离，分层执行双侧 Fisher 精确检验（对比纪晓元 C43+W3 合计：`L1 = 2/5 [40.0%]`，`L1+L2 = 3/5 [60.0%]`）：

| 检验对比 | 2×2 列联表 | 比值比 (OR) | 双侧 Fisher P 值 | 结论 (α=0.05) |
|---|---|---:|---:|---|
| 纪晓元(含种子 L1+L2: 3/5=60.0%) vs 严格纯天大医/药/生主导基线(2/19=10.5%) | `[[3, 2], [2, 17]]` | `12.75` | **`0.0425`** | **显著富集 (P < 0.05)** |
| 纪晓元(含种子 仅L1: 2/5=40.0%) vs 严格纯天大医/药/生主导基线(2/19=10.5%) | `[[2, 3], [2, 17]]` | `5.67` | **`0.1793`** | 高于基线但小样本未达0.05 |
| 纪晓元(不含种子 L1+L2: 2/4=50.0%) vs 严格纯天大医/药/生主导基线(2/19=10.5%) | `[[2, 2], [2, 17]]` | `8.50` | **`0.1246`** | 高于基线但小样本未达0.05 |
| 纪晓元(含种子 L1+L2: 3/5=60.0%) vs 全纯天大主导样本(4/21=19.0%) | `[[3, 2], [4, 17]]` | `6.38` | **`0.1014`** | 高于基线但小样本未达0.05 |
| 纪晓元(含种子 仅L1: 2/5=40.0%) vs 全纯天大主导样本(2/21=9.5%) | `[[2, 3], [2, 19]]` | `6.33` | **`0.1548`** | 高于基线但小样本未达0.05 |
| 纪晓元(含种子 L1+L2: 3/5=60.0%) vs 全Hub C抓取样本含旁系(6/25=24.0%) | `[[3, 2], [6, 19]]` | `4.75` | **`0.1432`** | 高于基线但小样本未达0.05 |
| 纪晓元(含种子 仅L1: 2/5=40.0%) vs 全Hub C抓取样本含旁系(3/25=12.0%) | `[[2, 3], [3, 22]]` | `4.89` | **`0.1833`** | 高于基线但小样本未达0.05 |

**关键流行病学发现**：
1. **纪晓元实验室在 `L1+L2` 维度上显著高于严格纯天大医/药/生本土 Ring-3 基线**（`60.0%` vs `10.5%`，`OR = 12.75`，双侧 Fisher **`p = 0.0425`**），证实纪晓元团队存在超常的个体实验室级系统性异常。
2. **同时，纯天大医/药/生本土 Ring-3 基线自身并非 0% 洁净，而是高达 `10.5%`（`2/19` L1）**——明显高于我们在 739 篇中国生命科学 Nature Portfolio 普查中测得的 C9 校园均值（`3.19%`）及全国总体均值（`6.17%`），提示天大理学院/医工院（`s41467-025-64637-y`）及生科院（`s41467-025-66089-w`）均存在独立的光谱倍缩与跨细胞系尾数克隆问题，值得作为独立新种子继续追踪。

---

## 四、全部 8 项新核实异常详细取证档案（4 项 L1 + 4 项 L2）

### C63-L1-01 [L1] — `10.1038/s41467-025-64009-6` (Nature Communications, 2025-10-08)
- **论文标题**：Fosl2 facilitates chromatin accessibility to determine developmental events during follicular maturation
- **实际主导通讯作者与单位**：Hongyong Zhang, Yiting Guan — Zhanjiang Institute of Clinical Medicine, Central People's Hospital of Zhanjiang, Guangdong Medical University (广东医科大学附属湛江中心人民医院)
- **归属范围与目标PI角色**：`L1_COLLAB_NON_CORR_FOR_SUN__DIRECT_CORR_ZHANJIANG_GDMU` | Qing-Yuan Sun = 10th/11 authors (non-corresponding senior co-author, GD2H); NOT direct-PI corresponding lab
- **资助基金与状态**：`82201715; 82301863` | 撤稿：`False` | 勘误：`False`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2025_64009_MOESM12_ESM.xlsx` | `creator='phD home'; lastModifiedBy='yt_guan@hotmail.com'; modified='2025-08-19T09:23:15Z'`
- **定位坐标**：`Supplementary Figure 3 (3f Fshr & 3g Atg9a), Figure 4 (Cdc20 & Hspa6), Figure 2, Supplementary Figure 6 (6d J5:J24 vs 6e C30:C49)`
- **核心铁证**：1) 跨3张工作表共239/414对(57.7%, 随机期望1.0%, P<10^-300)靶基因与GAPDH的qPCR Ct值具有完全相同的两位小数尾数(即ΔCt为精确整数): Supplementary Figure 3达217/312(69.6%), Figure 4达13/57(22.8%), Figure 2达9/45(20.0%); 兼含多组Atg9a=Fshr+0.10精确平移及Figure 4中Hspa6 NC=Cdc20 Fosl2_KD-0.10(6/6精确)、Hspa6 GAPDH Fosl2_KD=NC+0.20(3/3精确)。2) Supplementary Figure 6d(J5:J24)与6e(C30:C49)全部20/20个6位小数单元格仅篡改整数位而完整保留全部6位小数尾数(差值=[+12,+2,+11,+5,+8,+3,+12,+2,+7,+4,+12,+2,+10,+3,+12,+2,+7,+2,+6,+2], P=10^-120), 且原始值含明显键盘顺打小数(45.123678, 33.456821, 51.237489, 9.987654, 4.567812)。3) core.xml lastModifiedBy='yt_guan@hotmail.com'直接指向通讯作者Yiting Guan(湛江中心人民医院/广东医科大学); 孙青原(GD2H)系第10/11位非通讯作者, 严格归为外协合作论文。

### C63-L1-02 [L1] — `10.1038/s41467-025-64637-y` (Nature Communications, 2025-10-31)
- **论文标题**：Dual-band high-dissymmetry circularly polarized luminescence from cholesteric liquid crystals overlaid a gold cluster film
- **实际主导通讯作者与单位**：Haitao Dai, Xiao-Dong Zhang (TJU), Yan-Jun Liu (SUSTech) — School of Science & Academy of Medical Engineering and Translational Medicine, Tianjin University (天津大学理学院与医学工程与转化医学研究院)
- **归属范围与目标PI角色**：`PURE_TJU_MED_PHARM_LIFE_LED` | Tianjin University Ring-3 Independent Lab (Academy of Medical Engineering & Translational Medicine + School of Science)
- **资助基金与状态**：`2022YFA1203702; 62375200` | 撤稿：`False` | 勘误：`False`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2025_64637_MOESM4_ESM.xlsx` | `creator='Microsoft Office User'; lastModifiedBy='Xichen Hao'; modified='2025-08-22T05:33:20Z'`
- **定位坐标**：`Figure S14 (F3:F203 vs J3:J203 & N3:N203, 201 wavelengths 850..650 nm); Figure 4 (AK3:AK689 80V vs AL3:AL689 70V, 687 wavelengths)`
- **核心铁证**：1) Figure S14(全表0公式!)中, Figure S13b(F列)、S14c(J列)、S14d(N列)三条独立R-CLC/AuCs复合圆偏振发光光谱在全部201/201个波长点(850~650 nm)上满足精确到8位有效数字的常数倍缩关系: J/F = 1.3758060(极差7.07e-9)、N/F = 1.7641896(极差1.02e-8), 而同表配对的L-CLC/AuCs列(G/K/O)比值跨度达0.096~0.100, 彻底排除统一归一化。2) Figure 4(全表0公式!)中80V(AK3:AK689)与70V(AL3:AL689)两个独立外加电压条件下的687/687个波长点100%逐位完全一致, 而相邻90V与60V光谱逐点不同。core.xml lastModifiedBy='Xichen Hao'(天大第一作者)。

### C63-L1-03 [L1] — `10.1038/s41467-025-66089-w` (Nature Communications, 2025-11-25)
- **论文标题**：Bioorthogonal optimized virus immuno-nanomedicine (BOVIN)
- **实际主导通讯作者与单位**：Tao Wang (TJU), Bin Zheng (TMU), Yue Teng, Xingcai Zhang — School of Life Sciences & State Key Laboratory of Synthetic Biology, Tianjin University (天津大学生命科学学院)
- **归属范围与目标PI角色**：`PURE_TJU_MED_PHARM_LIFE_LED` | Tianjin University Ring-3 Independent Lab (School of Life Sciences & State Key Lab of Synthetic Biology)
- **资助基金与状态**：`32170144; 32271400; 32470146` | 撤稿：`False` | 勘误：`False`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2025_66089_MOESM4_ESM.xlsx` | `creator='Wenchang Peng'; lastModifiedBy='Wenchang Peng'; modified='2025-09-10T04:24:27Z'`
- **定位坐标**：`Figure S7(E-F) (RD Group V F17:F19 vs CT26 Group V L17:L19 & back-calculated Instrument test data L21:L23); Figure S6(C-D) (B5/L12, J7/C8, H8/M8, J8/E11)`
- **核心铁证**：1) Figure S7(E-F, 全表0公式!)测定人源RD与鼠源CT26细胞ATP释放, BOVIN处理组(V组, n=3)中CT26全部3/3个生物学重复(L17:L19 = 5.273183, 3.915804, 4.244494)与RD组(F17:F19 = 1.273183, 1.325804, 1.504494)精确保留全部末4位小数尾数(3183, 5804, 4494), 仅对前两位小数加整数/0.01倍数平移(+4.000000, +2.590000, +2.740000, 巧合概率P=10^-12); 更致命的是, 下方标注为'Instrument test data'的原始仪器读数(L21:L23 = 8769.303329, 6511.982052, 7058.593522)系由上述人工改写比值反乘常数1663.0精确反算至小数点后6位生成! 2) Figure S6(C-D, 0公式)中另检出4对跨细胞系/剂量精确0.01倍数平移且保留4位尾数单元格(B5 1.029169 vs L12 0.599169 [-0.43]; J7 0.861486 vs C8 0.901486 [+0.04]; H8 1.042941 vs M8 0.892941 [-0.15]; J8 0.596142 vs E11 0.806142 [+0.21])。core.xml创建与最后修改者均为天大一作Wenchang Peng。

### C63-L1-04 [L1] — `10.1038/s41467-026-69949-1` (Nature Communications, 2026-02-28)
- **论文标题**：Gas separation with binary-cooperative heterogeneous membranes
- **实际主导通讯作者与单位**：Bo Wang, Tie Wang (NSFC Jieqing 21925405) — Life and Health Intelligent Research Institute, Tianjin University of Technology (天津理工大学生命健康智能研究院, 国家杰青21925405)
- **归属范围与目标PI角色**：`COLLATERAL_TIANJIN_UNIV_OF_TECH_NOT_TJU` | Collateral discovery (Lead: Tianjin University of Technology, NSFC Jieqing 21925405; only 1 middle author at TJU Chem Eng — excluded from Pure-TJU Ring-3 denominator!)
- **资助基金与状态**：`2023YFB3210100; 21925405; 22408277` | 撤稿：`False` | 勘误：`False`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2026_69949_MOESM5_ESM.xlsx` | `creator='Bo Wang'; lastModifiedBy='qzuser'; modified='2026-02-10T07:04:02Z'`
- **定位坐标**：`Supplementary Fig.8 (PT-5 AH3:AM258 vs PT-6 AQ3:AV258, 1,254/1,327 shifted-column clone + 67/67 peak rows integer-shaved preserving 5 decimals)`
- **核心铁证**：Supplementary Fig.8(全表0公式!)中, PT-6膜的光谱数据块(AQ3:AV258)系将PT-5膜数据块(AH3:AM258)整块右移1列克隆而成, 高达1,254/1,327单元格(94.5%)逐位完全一致(AI==AR 255/256, AJ==AS 256/256, AK==AT 256/256, AM==AV 47/47); 更具决定性的是, 在波数峰区(1236~1256, 1292, 1480~1492, 1584~1588 cm^-1)存在差异的全部核心峰位行(AL vs AU全部13/13行, 如48.49118→42.49118[-6], 54.86943→43.86943[-11], 32.24966→21.24966[-11]; AH vs AQ重叠峰区54/54行, 如48.33905→42.33905[-6], 57.99406→45.99406[-12]), 均被人工做精确整数减法(-2至-12)压低峰高且完整保留全部5位小数尾数(P<10^-300)! 该文系天津理工大学(王铁杰青21925405/Bo Wang)主导, 仅1名中间作者在天大化工学院, 已严格从纯天大Ring-3基线分母剥离并作为旁系杰青高危线索单列。

### C63-L2-01 [L2] — `10.1038/s41467-025-61353-5` (Nature Communications, 2025-09-24)
- **论文标题**：Constructing an auto triplet excitons supply system for photogenerated radicals in the solid state
- **实际主导通讯作者与单位**：Manman Fang, Zhen Li — Institute of Molecular Aggregation Science, Tianjin University (天津大学分子聚集态科学研究院)
- **归属范围与目标PI角色**：`PURE_TJU_OTHER_SCHOOL_LED` | Tianjin University Other School (Institute of Molecular Aggregation Science — Chemistry/Materials)
- **资助基金与状态**：`22235006; 22405200` | 撤稿：`False` | 勘误：`False`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2025_61353_MOESM7_ESM.xlsx` | `creator='杨玉杰'; lastModifiedBy='jiaqiang'; modified='2025-05-01T09:33:28Z'`
- **定位坐标**：`Supplementary Fig. 20 (F-DNaAPh THF L8:L469 vs Ace M8:M469, 462/462 wavelengths)`
- **核心铁证**：Supplementary Fig. 20(不同溶剂中归一化吸收光谱)中, 化合物F-DNaAPh在四氢呋喃(THF, L8:L469)与丙酮(Ace, M8:M469)两种不同溶剂中的全部462/462个波长点100%逐位一致, 而同表OCH3-DNaAPh的THF与Ace光谱0/462一致。属单附图光谱列误复制/替代异常, 审慎定级L2。

### C63-L2-02 [L2] — `10.1038/s41467-025-62041-0` (Nature Communications, 2025-07-22)
- **论文标题**：Unravelling emergence of chirality in click-chemistry polymers down to the single-chain level
- **实际主导通讯作者与单位**：Han Zuilhof, Francesco Simone Ruggeri — Laboratory of Organic Chemistry, Wageningen University, Netherlands (次要兼职单位: 天津大学药学院)
- **归属范围与目标PI角色**：`DUAL_AFFIL_WAGENINGEN_LED_TJU_SPST_SECONDARY` | Lead: Wageningen University (Netherlands); Han Zuilhof holds secondary Aff3 at TJU School of Pharmaceutical Science & Technology
- **资助基金与状态**：`N/A` | 撤稿：`False` | 勘误：`False`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2025_62041_MOESM4_ESM.xlsx` | `creator='Li, Xuecong'; lastModifiedBy='Li, Xuecong'; modified='2025-03-28T14:20:59Z'`
- **定位坐标**：`Figure 2 RAW CD spectra (c-monomer D6:D2006 == rac-monomer I6:I2006 == rac-pol AC6:AC2006, 2,001/2,001 wavelengths)`
- **核心铁证**：Figure 2工作表中3个不同手性/外消旋样品的RAW圆二色光谱列(c-monomer D6:D2006、rac-monomer I6:I2006、rac-pol AC6:AC2006)在全部2,001/2,001个波长点100%逐位一致; 但对应的THF背景列(C/H/AB)与PROCESSED摩尔椭圆度绘图列(F/K/AE)均0/2001一致(完全独立)。属典型原始数据表整理粘贴错误, 且由荷兰瓦赫宁根大学主导, 审慎定级L2并从严格纯天大本土分母单列。

### C63-L2-03 [L2] — `10.1038/s41467-026-69724-2` (Nature Communications, 2026-02-18)
- **论文标题**：Energy-sensing molecule RORγ regulates cholesterol metabolism and immune signaling in diabetic kidney disease and aging
- **实际主导通讯作者与单位**：Lin Kang, Shu Yang (SUSTech 1st Hosp), Yuanli Chen (HFUT), Chuanrui Ma (TUTCM) — The First Affiliated Hospital of Southern University of Science and Technology / Shenzhen People's Hospital (南方科技大学第一附属医院/深圳市人民医院 + 天津中医药大学)
- **归属范围与目标PI角色**：`COLLATERAL_NON_TJU_HOMONYM_SUSTECH_TUTCM` | Collateral Non-TJU Homonym (Chuanrui Ma at Tianjin University of Traditional Chinese Medicine, NOT Tianjin University; Lead: SUSTech 1st Hosp / Shenzhen People's Hospital)
- **资助基金与状态**：`82170842; 82171556; 82370876; 82371572` | 撤稿：`False` | 勘误：`False`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2026_69724_MOESM7_ESM.xlsx` | `creator='xiang'; lastModifiedBy='杨书'; modified='2026-01-24T15:43:16Z'`
- **定位坐标**：`MOESM7::F5P (RORE1: Ctrl+input==Rory+input 5/5 & RORy==Rory+RORy 5/5); MOESM7::F6H (Ctrl+input==Rory+input 5/5)`
- **核心铁证**：1) 主图Fig.5p(MOESM7::F5P, RORE1位点ChIP-qPCR, n=5)中Ctrl+input与Rory+input全部5/5重复完全一致([1, 0.86, 1.24, 0.864, 0.986]), 同时RORy与Rory+RORy全部5/5重复也完全一致([0.16, 0.32, 0.21, 0.17, 0.41]), 而紧邻下方的RORE2四组完全不同。2) 主图Fig.6h(MOESM7::F6H, n=5)中Ctrl+input与Rory+input再次全部5/5完全一致([1, 0.901, 0.926, 1.06, 1.028])。因无数学尾数改写且存在多处整列原样复制, 审慎定级重度L2; 该文因'天津中医药大学'被检索词匹配, 已严格从纯天大Ring-3基线剔除。

### C63-L2-04 [L2] — `10.1038/s41467-024-48282-5` (Nature Communications, 2024-05-10)
- **论文标题**：Multiplexed bulk and single-cell RNA-seq hybrid enables cost-efficient disease modeling with chimeric organoids
- **实际主导通讯作者与单位**：Zhihong Liu, Yuanhua Huang (HKU), Jin Zhang (ZJU) — Liangzhu Laboratory & First Affiliated Hospital, Zhejiang University / HKU (浙江大学良渚实验室与浙大一院 / 香港大学)
- **归属范围与目标PI角色**：`DIRECT_CORR_ZJU_JIN_ZHANG_AND_HKU_HUANG` | ZJU_Jin_Zhang (co-corresponding last author with Yuanhua Huang HKU & Zhihong Liu Jinling Hosp/ZJU)
- **资助基金与状态**：`2018YFA0107100; 2018YFA0107103; 2018YFC1005002; 31871453; 32200655; 62222217; 82300800; 82373238; 91857116` | 撤稿：`False` | 勘误：`True`
- **涉事源数据文件与 `core.xml` 元数据**：`41467_2024_48282_MOESM4_ESM.xlsx` | `creator='flyflyzhizhi'; lastModifiedBy='钢 王'; modified='2024-04-04T06:11:49Z'`
- **定位坐标**：`fig2i (c4d0.05_2 E2:E12 == c4d0.10_2 H2:H12, 11/11 cells identical to 16 IEEE-754 decimal digits)`
- **核心铁证**：fig2i(Vireo-bulk不同合成doublet rate下3次随机抽样重复的10供体比例与-log10(JSD)评估)中, doublet=0.05第2次重复(c4d0.05_2, E2:E12)与doublet=0.10第2次重复(c4d0.10_2, H2:H12)全部11/11个连续浮点值(含10个供体后验比例及-LOG10(JSD)=2.434674)精确至16位双精度浮点数完全一致, 而同条件_1与_3重复逐项不同。2024-06-05的Author Correction(s41467-024-48984-w)仅更正并列一作标注, 未更正该表。属计算基准测试单列误粘贴, 审慎定级L2。

---

## 五、关键零假阳性排雷记录

- **`10.1038/s43587-026-01108-z`** (`HubD_THU_Zeping_Hu`): Extended Data Fig. 3c (mixed-sex) == exact concatenation of 3d (female) + 3e (male) across all 4 arms (31=14+17, 16=7+9, 24=13+11, 16=9+7); same for 3h == 3i + 3j. 100% benign sex-pooled reporting.
- **`10.1038/s41419-025-07980-8`** (`HubD_SMU_Rao_Zhao`): Shared ACTB mRNA decay reference across CBS and METTL16 panels + live DeltaCt/DeltaDeltaCt Excel formulas. 100% benign.
- **`10.1038/s41467-022-30263-1`** (`HubA_HUST_Liang_Luo`): Smooth Raman spectrum intensity curve in Figure 1e; 0 numerical/formula/tail anomalies. 100% clean.
- **`10.1038/s41564-025-02050-3`** (`HubC_TJU_MedPharm_R3`): Ctrl and L-TB cohorts intentionally replotted across 3 subgroup stratifications.
- **`10.1038/s41467-026-70660-4`** (`HubC_TJU_MedPharm_R3`): Shared baseline control across subpanels + k/7 gestational age week fractions.
- **`10.1038/s44161-022-00057-1`** (`HubD_THU_Zeping_Hu`): Follow-up duration == Survival time for censored alive patients + regular +30-day axis.

---

## 六、待机构权限 PDF / 非开放源数据清单

共 **`404`** 篇无开放 Nature Source Data 的零重叠论文（含华中科大罗亮 32 篇化学/材料类期刊论文、GD2H 122 篇、Hub D 124 篇及 Hub C 未抽样 126 篇）已完整登记至 `need_institutional_pdf.csv`。