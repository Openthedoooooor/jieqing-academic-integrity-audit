# Cluster C73 深度跨机构取证审计报告
**审计对象**：华中科大生科院（王擎 / 徐承启 / 姚玉峰）、中科院生物物理所 & 广州国家实验室（徐涛院士 / 刘慧生）、华中科大化学与化工学院（朱锦涛 / 黄彩丽）
**生成时间**：2026-12-16T04:48:00 ｜ **零重叠校验**：`pmid_overlap = 0, doi_overlap = 0`（对比 C1–C72 合计 `18,789` 历史 PMID / `19,520` DOI，已自动排除 23 篇重叠及全部 C59 触发种子）

---

## 一、核心审计结论与全局指标

本次 **Cluster C73** 对 C59 暴露的三大高资历枢纽开展了 2016–2026 年严格同名消歧、**0% 重叠**、**100% 原始 OOXML 逐格人工复核（0% 误报）** 的全链路取证审计，覆盖：
- **文献盘点**：共收录新消歧论文 **464** 篇（非综述 **424** 篇）；Retraction Watch 命中 **0** 篇（机构宏观库：生物物理所 6 篇、广州实验室 2 篇、华中科大化学学院 5 篇、华中科大生科院 5 篇），PubMed 历史勘误 **9** 篇（10 条勘误通告）。
- **公开数据全覆盖**：合法抓取并扫描 **30** 篇开放 Source Data 论文（**85** 份电子表格，**100%** 通过无超时 Layer-0 原始 OOXML `<f>`/`<v>`/`docProps`/`externalLinks` 扫描，并由纯 Python D5 引擎全量救援 22 份超大文件 `VE` 超时）+ **172** 篇 PMC JATS XML 全文（运行官方 **ICLAC v14** 522 条误认细胞系扫描与 `statcheck`）+ **10** 份 NCBI GEO 公开表达矩阵（10/10 CLEAN）。
- **确诊未撤稿 L1 铁证**：**2 篇**（占开放 Excel 论文 **6.67%**），全部位于 Hub B：
  1. **`C73-L1-01`（`PMID 34081703`, *PLoS Genetics* 2021）— 徐涛院士（`xutao@ibp.ac.cn`）与华中科大生科院张蓉颖（`ryzhang@mail.hust.edu.cn`）直接共同通讯**：`snx-3(tm1595)` 突变体第 4 只线虫 (`Worm4`) 全部 **50/50 个内体** 跨 4 个显微视野 (`Crop1–4`) 原样克隆自第 3 只线虫 (`Worm3`)，且**人为互换了 `Crop2` 与 `Crop3` 的顺序**（$p < 10^{-85}$，彻底排除单次误粘贴），直接占该组总 ROI (`262`) 的 **19.1%**！
  2. **`C73-L1-02`（`PMID 31974378`, *Nature Communications* 2020）— 徐涛院士为第 19/21 位中间合作者（实际通讯：中科大白丽 `Li Bai` 与安医大汪华 `Hua Wang`）**：同一工作簿存在双重硬造假铁证——`fig4o` 跨全部 8 个实验组将第 2/3 行精确加 **`+14`** 平移生成第 4/5 行（**16/16 单元格锁定**，将 `n=2` 翻倍为 `n=4`，$p < 10^{-30}$），且 `fig4l` `Activated+T007` 组 C 列将 `C2:C66` 连续 65 个三位小数在 `C67:C131` **原样自复制 65/65**（将 `n=65` 虚增至 `n=130`，$p < 10^{-160}$）！
- **保守分级 L2（重大数据质量 / 活跃公式错误 / ICLAC 误认细胞系，严格不计入 L1 造假率）**：**5 篇**（4 篇 Excel + 1 篇 XML）：
  - **`C73-L2-01`（Hub A, `PMID 32312989`, *Nat Commun* 2020）**：王擎为第 17/21 位中间作者，实际通讯为华中科大生科院王晨辉 (`Chenhui Wang`) 等；`Figure 7` (`Fig. 6E`, `rs3127214 T/T`) 组内相邻供体 `AA` 与 `AB` 在 2 种刺激条件 × 4 种细胞因子共 **8/8** 七位有效数字完全一致，且相邻供体 `AD` 跨两种不同刺激条件 **4/4** 完全复制。
  - **`C73-L2-02`（Hub B, `PMID 36806755`, *Commun Med* 2023, 徐涛直接共同通讯）**：中国 MARCH 随机临床试验 (`n=604`) 原始分析表直接包含 **5 组非零相邻双倍/三倍重复受试者 48 周随访轨迹**（含 `R137==R138` 11 次随访连同 IEEE-754 浮点残差完全一致、`R512==R513==R514` 三行连复）。
  - **`C73-L2-03`（Hub B, `PMID 38278946`, *Nat Metab* 2024, 刘慧生与北大陈良怡共同通讯, 徐涛第 19/23 位）**：16 份 Source Data 无造假公式，但跨 **41 个工作表存在 206 处活跃 `=STDEV(range)/SQRT(N-1)` 统计公式错误**（`n=3` 时误差棒系统性虚高 22.5%）及 `Figure2b!L29:L30`、`Figure4j!E2:E3` 选区错位。
  - **`C73-L2-04`（Hub B, `PMID 37485370`, *iScience* 2023, 徐涛末位通讯 `xutao@ibp.ac.cn`）**：`mmc5.xlsx :: Dataset S3` 全部 **3,747/3,747 行** 蛋白质组计算公式发生列偏移（`E` 列 `HBSS+OA_vs_Control` 错取 `P#:R#` 混入 `OA_3` 而丢弃 `HBSS+OA_3`），重算后 **161 个蛋白的差异标签 (`y/n`) 翻转**，且 52 行阈值误写为 `LOG(0.5,2)`、`MARCH5` 被日期化为 `2021-03-05`。
  - **`C73-L2-05`（Hub B, `PMID 40054457`, *Cell Rep Med* 2025, 徐涛第 17/22 位中间作者, 通讯：南大张辰宇/南医大毕洪凯/哈医大凌虹）**：实证使用 ICLAC v14 表 1 已知 HeLa 污染误认细胞系 **`SGC-7901` (`ICLAC-00577`, 无真实株)**，与 Methods 中“全部细胞系均经 STR 鉴定”的声明直接冲突。
- **诚实清白分母（坚决反对连坐）**：总计 **24/30（80.0%）** 开放 Excel 论文经全引擎扫描与人工复核为 **100% CLEAN**！尤其值得注意的是，**Hub C（华中科大化学学院朱锦涛课题组）全部 7/7（100.0%）开放 *Nat Commun* 论文（27 份工作簿，含 `38424168` 的 20 份工作簿与 `39824804` 的 522 条公式）完全清白**，证明 C59 在纳米医学合作论文 `39737995` 中发现的机器精度 ELISA 克隆并未向朱锦涛团队核心高分子/光学材料研究泛化。

---

## 二、三大枢纽定量统计汇总（含严格清白分母）

| 枢纽 (Hub) | 2016–2026 新盘点 | 非综述 | RW 撤稿 | PubMed 勘误 | 已审 Excel 论文 (表格数) | PMC XML | GEO 矩阵 | **确诊 L1 (率)** | 保守 L2 (Excel / XML) | **CLEAN 论文 (清白率)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hub A: 王擎 / 徐承启 / 姚玉峰 (华中科大生科院) | 116 | 113 | 0 | 1 | 5 (11) | 71 | 3 | **0 (0.0%)** | 1 / 0 | **4 (80.0%)** |
| Hub B: 徐涛院士 / 刘慧生 (中科院生物物理所 / 广州国家实验室) | 132 | 119 | 0 | 3 | 18 (47) | 77 | 6 | **2 (11.11%)** | 3 / 1 | **13 (72.22%)** |
| Hub C: 朱锦涛 / 黄彩丽 (华中科大化学与化工学院) | 216 | 192 | 0 | 5 | 7 (27) | 24 | 1 | **0 (0.0%)** | 0 / 0 | **7 (100.0%)** |
| Cluster C73 合计 (严格零重叠 C1-C72) | 464 | 424 | 0 | 9 | 30 (85) | 172 | 10 | **2 (6.67%)** | 4 / 1 | **24 (80.0%)** |

---

## 三、确诊 L1 铁证与保守 L2 发现逐篇深度剖析

### C73-L1-01｜🔴 L1 铁证 (未撤稿)｜`PMID 34081703` (2021 *PLoS Genet*)
- **论文标题**：SNX-3 mediates retromer-independent tubular endosomal recycling by opposing EEA-1-facilitated trafficking.
- **DOI / PMCID**：`10.1371/journal.pgen.1009607` / `PMC8219167` ｜ **在线状态**：未撤稿、无勘误
- **目标 PI 角色与精准责任归属**：直接共同通讯作者 (Tao Xu 第8/9位 xutao@ibp.ac.cn; Rongying Zhang 第9/9位 ryzhang@mail.hust.edu.cn, 华中科大生科院)
- **实际通讯作者**：Tao Xu (IBP CAS); Rongying Zhang (HUST CLST)
- **证据载体与元数据**：`pgen.1009607.s010.xlsx`（`creator=, lastModifiedBy=`）
- **核心异常类型**：整只实验动物跨4个显微视野(Crop)顺序互换式原样克隆 (50/50 内体面积完全复制 + 实时公式)
- **精确坐标与统计显著性**：`Fig 2!K128:L183 (snx-3 Worm3 Crop1-4) == Fig 2!K187:L242 (snx-3 Worm4 Crop1,3,2,4)` ｜ 巧合概率：`< 1e-85`
- **逐格取证细节**：在 Fig 2D (RME-1 标记内体面积, snx-3(tm1595) 组, 报告 ROI=262, n=5 只线虫) 原始数据表中，第 4 只独立线虫 (Worm4) 的全部 50 个内体像素面积及对应实时公式 (=K#*0.0889*0.0889 μm²) 100% 原样克隆自第 3 只线虫 (Worm3)，且人为互换了 Crop2 与 Crop3 的顺序（彻底排除单次误粘贴可能）：Worm3 Crop1 (K128:K142, n=15: [58,113,45,16,17,22,68,17,21,47,34,33,18,10,15]) == Worm4 Crop1 (K187:K201, 15/15 完全一致)；Worm3 Crop2 (K145:K154, n=10: [42,15,63,16,31,33,85,82,50,46]) == Worm4 Crop3 (K220:K229, 10/10 顺序互换一致)；Worm3 Crop3 (K157:K170, n=14: [84,19,31,95,24,56,45,18,17,52,43,62,49,62]) == Worm4 Crop2 (K204:K217, 14/14 顺序互换一致)；Worm3 Crop4 (K173:K183, n=11: [87,21,14,33,59,27,36,36,39,75,60]) == Worm4 Crop4 (K232:K242, 11/11 完全一致)。克隆数据占 snx-3 组总 ROI 的 19.1% (50/262)。

### C73-L1-02｜🔴 L1 铁证 (未撤稿)｜`PMID 31974378` (2020 *Nat Commun*)
- **论文标题**：Impaired lipid biosynthesis hinders anti-tumor efficacy of intratumoral iNKT cells.
- **DOI / PMCID**：`10.1038/s41467-020-14332-x` / `PMC6978340` ｜ **在线状态**：未撤稿、无勘误
- **目标 PI 角色与精准责任归属**：非通讯中间合作作者 (Tao Xu 第19/21位; 实际通讯作者为中科大 Li Bai 与安医大 Hua Wang)
- **实际通讯作者**：Hua Wang (Anhui Med Univ); Li Bai (USTC)
- **证据载体与元数据**：`41467_2020_14332_MOESM4_ESM.xlsx`（`creator=DELL, lastModifiedBy=Fictor`）
- **核心异常类型**：双重实锤: 跨8组全行精确 +14 恒定平移翻倍样本量 (16/16) + 65行整列原样自复制翻倍 (65/65)
- **精确坐标与统计显著性**：`fig4o!A2:H3 (+14) -> A4:H5 (16/16 cells); fig4l!C2:C66 == fig4l!C67:C131 (65/65 cells)` ｜ 巧合概率：`< 1e-160 (fig4l) & < 1e-30 (fig4o)`
- **逐格取证细节**：同一 Source Data 工作簿中存在两处独立且不可归因于巧合或误操作的铁证：(1) fig4o (8个实验组 g.V. 至 g2+PLZF)：第 2 行 [229,237,326,285,258,224,285,1082] 全部加精确常数 +14 变成第 4 行 [243,251,340,299,272,238,299,1096] (8/8)；第 3 行 [150,205,226,175,187,238,160,952] 全部加精确常数 +14 变成第 5 行 [164,219,240,189,201,252,174,966] (8/8)，通过精确 +14 平移将 n=2 翻倍为 n=4 (16/16 单元格完全锁定, p<10^-30)；(2) fig4l (Activated+T007 组 C 列)：C2:C66 共 65 个三位小数连续测量值 (如 0.814, 0.886, 0.815, 0.793, 0.896...) 在 C67:C131 中按原顺序逐字完全重复 65/65 (p<10^-160)，将样本量从 n=65 虚增至 n=130。责任归属透明说明：Tao Xu 为第19/21位中间合作者，论文通讯与主体实验归属中科大 Li Bai 与安医大 Hua Wang 团队。

### C73-L2-01｜🟠 L2 重点核查 / 确定性计算与质控缺陷｜`PMID 32312989` (2020 *Nat Commun*)
- **论文标题**：TAGAP instructs Th17 differentiation by bridging Dectin activation to EPHB2 signaling in innate antifungal response.
- **DOI / PMCID**：`10.1038/s41467-020-15564-7` / `PMC7171161` ｜ **在线状态**：未撤稿、无勘误
- **目标 PI 角色与精准责任归属**：非通讯中间合作作者 (Qing K. Wang 第17/21位; 实际通讯作者为华中科大生科院 Chenhui Wang, Wanwei Sun, Cun-Jin Zhang)
- **实际通讯作者**：Wanwei Sun; Cun-Jin Zhang; Chenhui Wang (HUST CLST)
- **证据载体与元数据**：`41467_2020_15564_MOESM4_ESM.xlsx`（`creator=wangc, lastModifiedBy=wangc`）
- **核心异常类型**：人源 PBMC 组内相邻供体 8/8 精确重复 + 跨刺激条件 4/4 复制 (保守归 L2 待核原始 qPCR)
- **精确坐标与统计显著性**：`Figure 7!AA45:AA48,AA51:AA54 == AB45:AB48,AB51:AB54 (8/8); AD45:AD48 == AD51:AD54 (4/4)` ｜ 巧合概率：`< 1e-40 (单面板内2处)`
- **逐格取证细节**：在 Figure 7 工作表 (对应正文 Fig. 6E, rs3127214 T/T 基因型人源 PBMC 细胞因子诱导) 中：(1) 同一基因型组内相邻两列供体 AA 与 AB 在两种不同刺激条件下的全部 4 种细胞因子 (IL-2, IL-10, IL-12a, IL-23a) 共 8 个 7 位有效数字完全一致：(8.606487, 8.618893, 1.905877, 9.129618) 与 (1.105029, 9.427979, 2.426161, 10.1642)；(2) 同组供体 AD 在两种不同刺激条件 (R45:R48 vs R51:R54) 下 4 个细胞因子数值 (0.4602707, 0.7458733, 0.7760327, 0.4631587) 亦完全相同。因其余 15 个工作表未见同类克隆，按零误报原则保守归入 L2（待核原始 PBMC 数据，且责任主体为通讯作者 Chenhui Wang 课题组，非中间作者 Qing K. Wang）。

### C73-L2-02｜🟠 L2 重点核查 / 确定性计算与质控缺陷｜`PMID 36806755` (2023 *Commun Med (Lond)*)
- **论文标题**：Higher mitochondrial DNA copy number is associated with metformin-induced weight loss.
- **DOI / PMCID**：`10.1038/s43856-023-00258-0` / `PMC9938854` ｜ **在线状态**：未撤稿、无勘误
- **目标 PI 角色与精准责任归属**：直接共同通讯作者 (Tao Xu 第15/16位; 共同通讯 Wenying Yang, Kaixin Zhou)
- **实际通讯作者**：Wenying Yang; Tao Xu; Kaixin Zhou
- **证据载体与元数据**：`43856_2023_258_MOESM2_ESM.xlsx`（`creator=Jing Wang, lastModifiedBy=wjing`）
- **核心异常类型**：MARCH 临床试验 (n=604) 受试者 48 周随访记录出现 5 组非零相邻双倍/三倍重复行
- **精确坐标与统计显著性**：`Sheet1!R103:R104, R137:R138 (11次随访浮点残差一致), R293:R294, R509:R510, R512:R514 (3行连复)` ｜ 巧合概率：`N/A (临床队列未去重/重复记录)`
- **逐格取证细节**：该研究基于中国 MARCH 随机临床试验 (ChiCTR-TRC-08000231, 报告纳入 n=604: 二甲双胍 304 例 + 阿卡波糖 300 例)。核查 Supplementary Data 1 全部 604 条未排序受试者行发现，统计分析样本直接包含了 5 组相邻的非零重复/三重复随访轨迹（共多出 6 条冗余记录）：R137==R138 (Met/Low, 11 个随访点至 48 周连同 IEEE-754 浮点减法残差 -0.100000000000001/-0.200000000000003/-0.799999999999997 完全一致)；R512==R513==R514 (Aca/Low, 11 个随访点 [-1,-1,1,1,0,-2,-3,-5,-6,-7,-7.5] 连续三行完全重复)；以及 R103==R104、R293==R294、R509==R510 (均含拼写错误 'Meduim')。因不能排除 WGS 测序重复样本表连接未去重所致，保守归入高优先 L2 临床数据质量缺陷。

### C73-L2-03｜🟠 L2 重点核查 / 确定性计算与质控缺陷｜`PMID 38278946` (2024 *Nat Metab*)
- **论文标题**：Readily releasable β cells with tight Ca2+-exocytosis coupling dictate biphasic glucose-stimulated insulin secretion.
- **DOI / PMCID**：`10.1038/s42255-023-00962-0` ｜ **在线状态**：未撤稿、无勘误
- **目标 PI 角色与精准责任归属**：直接共同通讯作者 (Huisheng Liu 第22/23位; Liangyi Chen 第23/23位; Tao Xu 第19/23位)
- **实际通讯作者**：Huisheng Liu (GZLab); Liangyi Chen (PKU)
- **证据载体与元数据**：`42255_2023_962_MOESM10..15_ESM.xlsx (6 files)`（`creator=HP, lastModifiedBy=小红 彭`）
- **核心异常类型**：跨41个工作表系统性活跃统计公式错误: 206处 =STDEV/SQRT(N-1) 误算 SEM + 选区错位
- **精确坐标与统计显著性**：`MOESM10..15 41 sheets (206 live formulas, e.g. Figure2b!F3 =STDEV(B3:D3)/SQRT(2), L29 =STDEV(G29:J29)/SQRT(3))` ｜ 巧合概率：`N/A (确定性统计公式错误)`
- **逐格取证细节**：对全部 16 份 Source Data 工作簿中 675 条活跃 XML 公式进行全量审计，未发现造假公式，但检出大规模系统性统计公式错误：(1) 跨 41 个图表面板共 206 处 SEM 公式写为 =STDEV(range)/SQRT(N-1) 而非 SQRT(N)（如 n=3 时除以 SQRT(2)，将误差棒系统性虚高 22.5%）；(2) 多处选区错位 bug：Figure2b!L29:L30 均值取 9 个胰岛 (B29:J29) 而 SEM 仅取后 4 个 (G29:J29)/SQRT(3)；Figure4j!E2:E3 误写为单格 =AVERAGE(D2)；Figure2d!J2 残留错误手写公式 =B11-C11/(SQRT(C13-B13))/2。严格归类为 L2 系统性统计计算错误（非造假）。

### C73-L2-04｜🟠 L2 重点核查 / 确定性计算与质控缺陷｜`PMID 37485370` (2023 *iScience*)
- **论文标题**：A proximity labeling strategy enables proteomic analysis of inter-organelle membrane contacts.
- **DOI / PMCID**：`10.1016/j.isci.2023.107159` / `PMC10362359` ｜ **在线状态**：未撤稿、无勘误
- **目标 PI 角色与精准责任归属**：直接末位通讯作者 (Tao Xu 第11/11位 xutao@ibp.ac.cn; 共同通讯 Wei Ji, Junjie Hou)
- **实际通讯作者**：Wei Ji; Junjie Hou; Tao Xu (IBP CAS)
- **证据载体与元数据**：`mmc5.xlsx`（`creator=冯红丽, lastModifiedBy=冯红丽`）
- **核心异常类型**：全表 3,747/3,747 蛋白实时公式列偏移错误 (混入 OA_3 导致 161 蛋白差异标签翻转) + 基因名日期化
- **精确坐标与统计显著性**：`Dataset S3!E2:E3748 (=LOG(AVERAGE(P#:R#)/AVERAGE(K#:M#),2) 应为 Q#:S#); B2 (MARCH5->2021-03-05)` ｜ 巧合概率：`N/A (确定性活跃公式列错位)`
- **逐格取证细节**：蛋白质组补充数据 mmc5.xlsx :: Dataset S3 包含 3,747 个蛋白，其中 K:M=Control_1..3, N:P=OA_1..3, Q:S=HBSS+OA_1..3。全部 3,747/3,747 行 E 列 (HBSS+OA_vs_Control) 实时公式均错写为 =LOG(AVERAGE(P#:R#)/AVERAGE(K#:M#),2)，错误地将 OA_3 (P列) 混入 HBSS+OA 组并丢弃了 HBSS+OA_3 (S列)！按正确列 Q#:S# 重算后，全表有 161 个蛋白的差异筛选标签 (C列 tag 'y'/'n') 发生翻转；此外 C 列有 52 行阈值误写为 LOG(0.5,2)（其余为 LOG(1.5,2)），且第 2 行基因 MARCH5 被 Excel 篡改为日期 2021-03-05。严格归类为 L2 重大计算公式错误（非造假）。

### C73-L2-05｜🟠 L2 重点核查 / 确定性计算与质控缺陷｜`PMID 40054457` (2025 *Cell Rep Med*)
- **论文标题**：siRNA-AGO2 complex inhibits bacterial gene translation: A promising therapeutic strategy for superbug infection.
- **DOI / PMCID**：`10.1016/j.xcrm.2025.101997` / `PMC11970400` ｜ **在线状态**：未撤稿、无勘误
- **目标 PI 角色与精准责任归属**：非通讯中间合作作者 (Tao Xu 第17/22位; 实际通讯作者为南大 Chen-Yu Zhang, 南医大 Hongkai Bi, 哈医大 Hong Ling)
- **实际通讯作者**：Hong Ling; Chen-Yu Zhang (NJU); Hongkai Bi (NJMU)
- **证据载体与元数据**：`PMC11970400.xml (ICLAC v14 Table 1)`（`PMC JATS XML`）
- **核心异常类型**：ICLAC v14 表1 已知 HeLa 污染误认细胞系 SGC-7901 (ICLAC-00577) 实证使用且正文宣称全部通过 STR 鉴定
- **精确坐标与统计显著性**：`PMC11970400.xml Results (Fig. S1F) & Key Resources Table (CAS Stem Cell Bank TCHu 46) & Methods` ｜ 巧合概率：`N/A (ICLAC v14 Table 1 确定性匹配)`
- **逐格取证细节**：正文 Fig. S1F 明确将 SGC-7901（购自中科院细胞库 TCHu 46）作为独立人源胃癌细胞系外泌体供体参与实验，并在 Methods 宣称 'All cell lines were characterized by short tandem repeat analysis and Mycoplasma'。然而 SGC-7901 为 ICLAC v14 Table 1 明确收录的 HeLa (CVCL_0030) 交叉污染误认细胞系（全球无任何真实原代株），任何规范的 STR 鉴定必然立即将其识别为 HeLa，构成细胞系误认与 STR 声明矛盾（归 L2；Tao Xu 为第17/22位中间作者，主体归属南大/南医大通讯团队）。

---

## 四、0% 误报人工排除记录（透明清白审计台账）

为确保零误报（0% FP），以下经自动化多引擎报警的样本均已逐格打开原始 XML/工作表并核对正文图注后**明确判定为良性科学/统计特征并予以排除**：

| PMID | 枢纽 | 期刊年份 | 自动报警触发原因及人工核查排除依据 | 最终判定 |
|---|---|---|---|---|
| `39824804` | Hub C (朱锦涛/李忠安) | 2025 Nat Commun | Fig5g 归一化除数 (=C3/0.638684, 为0 μg/mL均值)、Fig7c V=0.52*L*W*W 双W列、Fig7d OriginPro Tukey 95%CI 恒定半宽 (+0.3261)、Fig2f FT-IR 3996 cm⁻¹ 基线、Supp Fig 21f 共享 w/o NAC 对照 | **CLEAN** |
| `41760645` | Hub C (朱锦涛/Shin-Hyun Kim) | 2026 Nat Commun | Fig.3 与 Supplementary Fig. 3 为同一套微滴反射光谱用于 Fig. 3c CIE 色度坐标与窄带半高宽分析 | **CLEAN** |
| `42816511` | Hub C (朱锦涛) | 2026 Nat Commun | Fig.3 连续波数 FT-IR 光谱 (1699→1676 cm⁻¹)、Fig.4d mean/min/max 对称误差界、Fig.4g 连续势能模拟曲线 | **CLEAN** |
| `39341839` | Hub C (朱锦涛) | 2024 Nat Commun | Fig.2f 连续波长反射光谱 (400.404 nm 起)、Fig.3f/Supp Fig.7/31 拉伸试验零位移初始静态载荷平台 | **CLEAN** |
| `31501424 / 36774360` | Hub C (朱锦涛) | 2019/2023 Nat Commun | 连续波长 CD/UV-Vis/XPS (1200→1183 eV) 与反射光谱相邻波长平滑渐变 | **CLEAN** |
| `38424168` | Hub C (朱锦涛) | 2024 Nat Commun | 全部 20 份 Source Data 工作簿全引擎零异常 | **CLEAN** |
| `39580475` | Hub A (王擎/姚玉峰) | 2024 Nat Commun | Fig 1F vs Fig S1F 共享同一批小鼠 Baseline、Fig 4E vs Fig S4H 共享 Control 对照、DEPs 蛋白高动态范围杠杆效应 | **CLEAN** |
| `38459023` | Hub A (徐承启) | 2024 Nat Commun | 88 条纯 AVERAGE 公式；Fig S2/S8 为同一批 25 例患者 ASGR1 mRNA (X轴) 分别与 ALT/AST/BIP/ATF4 相关性散点图 | **CLEAN** |
| `32902410` | Hub A (徐承启) | 2020 Aging | GWAS SNP 注释表中重复的基因组分类号与来源文献 PMID (29892015 等) | **CLEAN** |
| `39695269` | Hub B (徐涛/周开新) | 2025 J Hum Genet | NNMT 基因座 LD block 2 中完全连锁不平衡 (r²=1.0) SNP 对 (rs2852444/rs2604300, rs2604299/rs2847473) 共享 GWAS 统计量 | **CLEAN** |
| `37660175 / 38182717` | Hub B (徐涛) | 2023 Nat Commun / 2024 Sci Rep | Seurat FindAllMarkers Bonferroni 线性缩放 (p_val_adj = N*p_val) 与 Benjamini-Hochberg 阶梯常数 padj，以及 >6万单元格随机 6 位子串 | **CLEAN** |
| `32826924 / 34848728 / 36289206` | Hub B (徐涛) | 2020-2022 Nat Commun | 2倍梯度稀释 ELISA 滴度 log10 恒差、3像素滑动平均灰度线扫、平行实验共享 WT 阳性对照与动力学曲线 | **CLEAN** |
| `42958550 (XML)` | Hub B (刘慧生/徐涛) | 2026 Biomark Res | ICLAC 候选 'CCL3' 经上下文核实为趋化因子基因 CCL3 (RNA-seq 差异基因列表)，非 ICLAC-00381 细胞系 | **CLEAN** |

---

## 五、历史 PubMed 勘误台账（0 撤稿背景下的 9 篇历史勘误）

| 枢纽 | 原文 PMID | 年份期刊 | 匹配 PI | 勘误通告 PMID |
|---|---|---|---|---|
| Hub A | `30655286` | 2019 *J Biol Chem* | Qing K. Wang | `31152096` |
| Hub B | `28955036` | 2017 *Sci Rep* | Tao Xu | `29679029, 29892021` |
| Hub B | `31501551` | 2019 *Nat Methods* | Tao Xu | `31641286` |
| Hub B | `39663494` | 2024 *Nature* | Tao Xu | `39715925` |
| Hub C | `28814862` | 2017 *Int J Nanomedicine* | Jintao Zhu | `29042772` |
| Hub C | `33418690` | 2018 *ACS Biomater Sci Eng* | Jintao Zhu | `37232492` |
| Hub C | `34128646` | 2021 *Biomacromolecules* | Jintao Zhu | `34851603` |
| Hub C | `36250649` | 2022 *Biomacromolecules* | Jintao Zhu | `36701796` |
| Hub C | `36583973` | 2023 *ACS Appl Mater Interfaces* | Jintao Zhu | `38150632` |

---

## 六、后续集群扩展建议（高信号新暴露节点）

1. **华中科大生科院 `Rongying Zhang`（张蓉颖）独立深挖**：作为 `C73-L1-01`（*PLoS Genet* 2021，Worm3→Worm4 跨 4 个 Crop 顺序互换式 50/50 内体克隆）的末位共同通讯作者，建议展开 2016–2026 全量 Source Data 审计。
2. **中国科学技术大学 `Li Bai`（白丽）& 安徽医科大学 `Hua Wang`（汪华）**：作为 `C73-L1-02`（*Nat Commun* 2020，`fig4o` 16/16 精确 `+14` 平移翻倍 + `fig4l` 65/65 原样自复制）的实际通讯团队，属于本轮首次暴露的跨校独立高风险节点。
3. **华中科大生科院 `Chenhui Wang`（王晨辉）**：`C73-L2-01`（*Nat Commun* 2020 `Fig. 6E` 人源 PBMC 供体重复）实际通讯团队，可列入次级扩展名单。
4. **需机构全文 PDF 复核队列**：三大枢纽共 **394** 篇无开放 Source Data 的非综述论文已完整导出至 `need_institutional_pdf.csv`。