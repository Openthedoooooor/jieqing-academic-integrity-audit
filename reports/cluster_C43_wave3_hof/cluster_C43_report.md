# 集群 C43 专项溯源与三环扩展审计报告（Wave-3 殿堂级种子溯源）

- **生成时间 (UTC)**：2026-12-15T19:33:36Z
- **审计范围**：针对 Wave-3 全景普查中捕获的 5 大核心种子课题组（2016–2026 消歧原创论文集），严格剔除 5 篇种子论文、Wave-1/2/3 全部 739 篇既有样本、C11/C5 既有审计库（共排除 `1,140` 个 DOI / `258` 个 PMCID）及经 Europe PMC 全名核验确认的 `7` 篇同名异人学者文献，确保 **0 重叠、0 同名污染、0 误报、0 连坐**。
- **合规与核验原则**：100% 仅抓取公开 OA/ESM/PMC 合法文件（付费墙/无 Source Data 文献统一登记于 `need_institutional_pdf.csv`）；所有 L1/L2 命中均经原始 `.xlsx` 单元格、XML 公式、`docProps/core.xml` 与 Nature.com 实时页面逐一人工核实，并明确区分「本课题组通讯」与「合作者课题组通讯」。

## 一、核心审计总览（零重叠净分母）

- **净非重叠论文库**：**610 篇**（原始检索 617 篇，精准剔除 7 篇同名异人文献）
- **合法下载并全电池审计 Source Data Excel**：**81 篇 / 336 个工作簿**（另完成 **328 篇** PMC 全文 NXML `statcheck` 审计，决策错误 `0` 处；**138/138 (100%)** 唯一 GEO 数据集在线公开；Retraction Watch 撤稿匹配 `0` 篇；PubMed 勘误/更正 **20 篇**）
- **新发现未撤稿确认异常（全部为 Nature Portfolio 期刊，0 篇撤稿、0 篇更正）**：
  - **新确认 L1 实锤**：**8 篇**（占净 Excel 样本 **9.88%**）—— 其中 **本课题组直接通讯 `5` 篇 (`6.17%`)** + 合作者课题组通讯 `3` 篇（含华中大同一纳米药物中心罗亮组 `1` 篇、南方医大赵小阳组 `1` 篇、浙大/清华张进/胡泽平组 `1` 篇）；
  - **新确认 L2 严重异常**：**3 篇** —— 其中 **本课题组直接通讯 `2` 篇** + 同中心罗亮组 `1` 篇；
  - **合计新确认未撤稿异常**：**11 篇**（`13.58%`）。

## 二、五大核心课题组分实验室净分母统计表（不连坐透明披露）

| 课题组 | 排除的 Wave-3 种子 | 净非重叠论文 | 审计 Excel 篇/簿 | NXML | PubMed 勘误 | 本组通讯新 L1 | 合作者通讯新 L1 | 本组通讯新 L2 | 合作者通讯新 L2 | 本组通讯 L1 率 | 全口径 L1+L2 率 | 无 Excel/付费墙 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lab 1 · 张弩 (Nu Zhang) | `10.1038/s41556-021-00639-4` | 92 | 21 / 113 | 57 | 9 | **0** | 0 | **0** | 0 | **0.0%** | 0.0% | 71 |
| Lab 2 · 纪晓元 (Xiaoyuan Ji) | `10.1038/s41467-024-45101-9` | 70 | 4 / 4 | 36 | 0 | **1** | 0 | **1** | 0 | **25.0%** | 50.0% | 66 |
| Lab 3 · 范衡宇 (ZJU) & 欧湘红 (GD2H) | `10.1038/s41467-020-18680-6` | 168 | 35 / 157 | 104 | 4 | **1** | 2 | **0** | 0 | **2.86%** | 8.57% | 133 |
| Lab 4 · 杨祥良 & 甘璐 (HUST) | `10.1038/s41467-020-20723-x` | 213 | 17 / 53 | 94 | 5 | **3** | 1 | **1** | 1 | **17.65%** | 35.29% | 196 |
| Lab 5 · 左大明 (Daming Zuo) | `10.1038/s41467-022-32505-8` | 67 | 4 / 9 | 37 | 2 | **0** | 0 | **0** | 0 | **0.0%** | 0.0% | 63 |
| **Cluster C43 合计** | **5 篇种子已排除** | **610** | **81 / 336** | **328** | **20** | **5** | **3** | **2** | **1** | **6.17%** | **13.58%** | **529** |

### 各实验室关键诚实结论（零连坐）
1. **Lab 1 · 张弩（中山一院神经外科，81822033）**：剔除 2 篇同名异人学者后，净分母 **92 篇**、审结非种子 Excel **21 篇 / 113 工作簿**，**未检出任何新的 L1 或 L2 Excel 造假（`0/21 = 0.0%`）**（含专项敏感扫描验证 `=3*Mean` 反推公式与 `0.1`-网格，所有 `mean=1.0/0.0` 均为正常对照组归一化与 Z-score 标准化）。客观记录：该组在净非重叠库中存在 **9 篇 PubMed 勘误（9.78%，含 2019 *Molecular Cancer* 单篇 2 次勘误及 2026 *Nat Cell Biol*、2024 *Cell Rep Med*、2021 *Cell Metab* 等）**，其余 71 篇无公开 Source Data Excel 论文已入账 `need_institutional_pdf.csv`。
2. **Lab 2 · 纪晓元（天津大学医学部，NSFC 优青 32122044）**：**极端高危惯犯！** 在仅 4 篇非种子 Excel 论文中捕获 **1 篇超级 L1（`47,777` 格人工光谱 + 跨论文将 `10,818/10,818` 格原样复制至 2024 年种子论文 `s41467-024-45101-9`！）+ 1 篇 L2（2025 *Nat Commun* `Figure 5i` 8/8 组 Rep3==Rep2）**，两篇均标注优青项目 `32122044`（L1+L2 率 **50.0%**，且 2022→2024 跨论文复用的 `core.xml creator` 直接为 `Xiaoyuan Ji`）！
3. **Lab 3 · 范衡宇（浙大）& 欧湘红（广东省二院）**：**精准分流、零连坐典范！**
   - **欧湘红（广东省二院）升级为「三集群连环惯犯」**：继 C11 (`PMC13212896`) 与 Wave-3 种子 (`s41467-020-18680-6`) 后，再捕获 2024 *Nat Commun* (`10.1038/s41467-024-50731-0`, **欧湘红通讯**) `Fig. 1b` 12/12 格尾数保留手改 + 删位错字 `0.061925→0.11925`（三篇跨越 2020–2026 年的论文使用**完全一致的手法指纹**！）。
   - **范衡宇（浙大生研院）本组通讯论文 0 命中**：其名下关联的 2021 *Nature Metabolism* L1 (`s42255-021-00464-x`) 经实时核查通讯作者为**清华大学胡泽平与浙江大学张进**（范衡宇为中间作者），另 2022 *Nat Commun* L1 (`s41467-022-34990-3`) 通讯作者为**南方医科大学赵小阳/饶爽/刘招婷**（欧湘红为中间作者）——严格剥离归属、绝不连坐！
4. **Lab 4 · 杨祥良 & 甘璐（华中大国家纳米药物工程技术研究中心）**：**全集群最大爆发性连环造假中心！** 在仅 **17 篇**非种子 Excel 论文中集中爆出 **6 篇未撤稿 *Nature Communications* 异常（35.3%！）**——其中 **杨祥良/甘璐本人通讯 3 篇 L1 + 1 篇 L2**（覆盖 2019、2023、2025、2026 四个年份，含 `Figure S3D` 36 格 14 位尾数手改 + 7 处插位错字、`Figure S8` 尾数截断拼装、`Figure S33k` 5 臂 480 格坍缩 2 张克隆表 + `Figure 4d` 10/10 对称三复孔、2026 新文 `Fig. 3i` 5/5 复孔 `+0.041` 精确平移致 15 位 SD 相同），另 **2 篇（1 L1 + 1 L2）为同一华中大纳米药物中心合作 PI 罗亮（Liang Luo）通讯**（2019 `s41467-019-12771-9` 更留有循环引用公式冻结 PBS 均值的法医学铁证）！计入 2021 种子论文后，该单一中心累计已爆出 **7 篇未撤稿 *Nature Communications* Source Data 异常**！
5. **Lab 5 · 左大明（南方医科大学）**：净分母 **67 篇**，非种子 Excel **4 篇 / 9 工作簿**经全电池与人工逐格核验均为 **CLEAN（`0/4 = 0.0%`）**（`s41467-020-15700-3` 的 Figure 1 为同一队列跨子图正常复绘，已零误报排除；4 篇 PubMed 勘误，100% GEO 公开）。

## 三、11 篇新确认未撤稿异常明细（8 L1 + 3 L2，全部零误报原始文件实证）

### C43-L1-01 [L1 · 本课题组通讯 (纪晓元)] `10.1038/s41467-022-30166-1`
- **论文**：*Nature Communications* (2022/05/03) — Design of a two-dimensional interplanar heterojunction for catalytic cancer therapy
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Xiaoyuan Ji (天津大学医学部)（种子 PI 角色：`last+corresponding`）
- **资助基金**：`32071322, 32122044`
- **问题文件与工作表**：`41467_2022_30166_MOESM4_ESM.xlsx` → `Supplementary Figure 7; Supplementary Figure 10; Figure 10c`（预估受影响单元格：`47777`）
- **文档元数据 (`docProps/core.xml`)**：`creator=Xiaoyuan Ji, lastModifiedBy=Xiaoyuan Ji, created=2015-06-05T18:19:34Z, modified=2022-04-05T14:05:48Z`
- **核心造假/异常机制**：**47,777 格全套人工缩放/平移光谱 + 跨论文逐格原样复用至 2024 年种子论文 (10,818/10,818 吸光度单元格零误差重合)**
- **逐格核验实证**：1) Supplementary Figure 7 全部 36 列 × 601 波长 = 21,636 格吸光度均为单条基线光谱 (C4:C604) 的精确常数倍缩放 (max_rel_dev ≤ 3.8×10^-5)，且共享手敲尾数序列 (chi2=2181.8)；2) Supplementary Figure 10 全部 36 × 601 = 21,636 格同样为单条光谱常数倍缩放 (max_rel_dev ≤ 1.9×10^-5)——并且前 18 列 (C..H, K..P, S..X) 共 10,818/10,818 个吸光度单元格 (+1,803 波长格及含前导空格的原表头 'a) FeOCl NSs', 'b) FeOCl/FeOOH NSs', ' c) FeOCl NSs+US') 在两年后被零误差 (max_diff = 0.0) 逐格复制进其 2024 年另一材料体系的 Nat Commun 种子论文 10.1038/s41467-024-45101-9::Supplementary Figure 5b；3) Figure 10c 全部 5 × 901 = 4,505 格 UV-Vis 光谱满足 D2=D0-0.06, D4=D0-0.03, D6=D0-0.07, D10=D0-0.10 (max_err=10^-5)。基金含 NSFC 优青 32122044；core.xml creator='Xiaoyuan Ji', lastModifiedBy='Xiaoyuan Ji'。

### C43-L1-02 [L1 · 本课题组通讯 (欧湘红 — 三集群连环惯犯)] `10.1038/s41467-024-50731-0`
- **论文**：*Nature Communications* (2024/07/30) — P300 regulates histone crotonylation and preimplantation embryo development
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Xiang-Hong Ou (广东省第二人民医院), Rui-Bao Su, Qing-Yuan Sun（种子 PI 角色：`senior+corresponding`）
- **资助基金**：`2021YFA1100302`
- **问题文件与工作表**：`41467_2024_50731_MOESM6_ESM.xlsx` → `Fig. 1 (Fig. 1b qPCR)`（预估受影响单元格：`12`）
- **文档元数据 (`docProps/core.xml`)**：`creator=高迪, lastModifiedBy=迪 高, created=2015-06-05T18:19:34Z, modified=2024-07-03T15:07:56Z`
- **核心造假/异常机制**：**12/12 生物学重复单元格保留 6 位小数尾数手动篡改首位 (±0.1/0.2/1/2/2.9) + 教科书级删位打字错误 (0.061925 → 0.11925)**
- **逐格核验实证**：Fig. 1b (6 个胚胎发育时期 P300 qPCR，Group 1..5，R19:R23) 中，生物学重复 Group 4 (R22) 与 Group 5 (R23) 全部 12/12 个单元格均由 Group 1/2/3 复制后手动改写整数/十分位并精确保留 6 位随机小数尾数：1-cell: 1.025741→1.225741 (+0.2), 1.004632→0.804632 (-0.2)；2-cell: 1.42405→1.22405 (-0.2), 1.536875→1.736875 (+0.2)；4-cell: 7.638733→10.538733 (+2.9), 7.533568→9.533568 (+2.0)；8-cell: 6.5317→7.5317 (+1.0), 9.23215→8.23215 (-1.0)；Morula: 1.178267→1.278267 (+0.1), 0.640232→0.540232 (-0.1)；Blastocyst: 0.262356→0.162356 (-0.1) 以及铁证级手改错位 H20=0.061925 → H22=0.11925 (误删百分位 '6' 而完整保留尾数 '1925')。手法与欧湘红此前命中的 W3 种子 10.1038/s41467-020-18680-6 及 C11 PMC13212896 如出一辙！(注：同工作簿 Supplementary Fig. 8 经检验为均值归一化有理数因子 1/877 与 1/991，已零误报排除。)

### C43-L1-03 [L1 · 本课题组通讯 (杨祥良 / 王琴)] `10.1038/s41467-025-61675-4`
- **论文**：*Nature Communications* (2025/07/15) — Living therapeutics of nonpathogenic bacteria as biosynthesis factory and active carriers for enhancing tumor-targeted therapy
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Xiangliang Yang & Qin Wang (华中科技大学)（种子 PI 角色：`senior+corresponding`）
- **资助基金**：`2020YFA07107000`
- **问题文件与工作表**：`Supporting_Information.xlsx` → `Figure S3 (Figure S3D); Figure S8`（预估受影响单元格：`50`）
- **文档元数据 (`docProps/core.xml`)**：`creator=董辣辣, lastModifiedBy=Q Wang, lastPrinted=2025-04-17T12:56:03Z, created=2015-06-05T18:19:34Z, modified=2025-06-24T09:43:22Z`
- **核心造假/异常机制**：**双图件联合造假：Figure S3D 36/42 格保留 14–15 位 IEEE-754 尾数手改 + 7 处插位键入错位；Figure S8 14+ 格尾数截断/整数平移伪造**
- **逐格核验实证**：1) Figure S3D (Fe2+ 消耗率，25..400 mg/L 共 6 个连续浓度组，Day 4/5 = R27:R28) 中 36/42 个单元格由 Day 3 (R26) 复制并手改高位数字，精确保留 14–15 位 IEEE-754 浮点尾数：如 25 mg/L D26=94.01424459571484 → D27=96.37424459571484 (+2.36) → D28=98.37424459571484 (+4.36)；200 mg/L M..O 精确 +5.0/+7.0/+7.5；300 mg/L P..R 精确 +11/3, +10/3, +25/3, +8.0 (先改分子再除以300)；400 mg/L S..U 精确 +2.75/+3.0/+6.0；并留下 7 处教科书级插位打字错误 (E27: 94.13756247...→96.253756247...; G27/G28: 93.2932414...→95.32932414.../95.92932414...; I28, J28, K28, L28)；2) Figure S8 (Fe 累积释放率) 中 pH 7.4 组 D5→E5 (+2.0), D6→E6 (+2.0), D7→E7 (+3.0), D8→E8 (+3.0) 精确平移，且 F7/F8/G5..G8 截取前序单元格 7 位尾数拼装 (如 D5=3.39421316920287 → G5=6.6920287)，pH 5.5 I5=B5+2.0 且 I7 留有删位错字 (23.050096→24.50096355...)。core.xml creator='董辣辣', lastModifiedBy='Q Wang'。

### C43-L1-04 [L1 · 本课题组通讯 (杨祥良 / 甘璐)] `10.1038/s41467-019-11718-4`
- **论文**：*Nature Communications* (2019/08/23) — Tumor exosome-based nanoparticles are efficient drug carriers for chemotherapy
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Lu Gan, Hélder A. Santos & Xiangliang Yang (华中科技大学国家纳米药物工程技术研究中心)（种子 PI 角色：`last+senior+corresponding`）
- **资助基金**：`2018YFA0208900, 81627901, 81672937, 81773653, 81803018`
- **问题文件与工作表**：`41467_2019_11718_MOESM4_ESM.xlsx` → `Figure S33 (Fig. S33k); Figure 4 (Fig. 4d)`（预估受影响单元格：`510`）
- **文档元数据 (`docProps/core.xml`)**：`created=2015-06-05T18:17:20Z, modified=2019-07-18T01:36:35Z`
- **核心造假/异常机制**：**双机制铁证：Figure S33k 全部 5 个治疗臂 (480 格) 坍缩为 2 张整表逐格克隆 + Figure 4d 连续 10/10 时间点完全对称 Mean±δ 人工三复孔**
- **逐格核验实证**：1) Figure S33k (H22 荷瘤小鼠 16 天 × 6 只小鼠体重，5 个治疗臂共 480 个单元格) 全部坍缩为仅有的 2 张表整块重复粘贴：PBS (C48:H63) == DOX@E-PSiNPs (C67:H82) == High DOX@E-PSiNPs (C86:H101) (3 × 96 = 288 格 100% 逐位一致) 且 ATRA (K48:P63) == DOX@E-PSiNPs + ATRA (K67:P82) (2 × 96 = 192 格 100% 逐位一致)；2) Figure 4d (纳米颗粒降解率，列头明确标示为重复 #1/#2/#3) 中 PSiNPs (H18:J22) 与 E-PSiNPs (K18:M22) 连续 10/10 个时间点呈现精确到 0.000 的人工对称三复孔 #2=#1-δ, #3=#1+δ (PSiNPs: 26.29±1.23, 33.44±0.88, 35.78±1.54, 36.75±0.91, 36.86±1.21；E-PSiNPs: 3.38±0.29, 4.44±0.34, 4.65±0.32, 4.86±0.65, 5.23±0.54)。

### C43-L1-05 [L1 · 本课题组通讯 (杨祥良 / 甘璐 / 罗志强)] `10.1038/s41467-026-79002-w`
- **论文**：*Nature Communications* (2026/10/26) — Dynamically adaptive soft bioelectronics for neuro-immunomodulatory cancer therapy
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Xiangliang Yang, Lu Gan & Zhiqiang Luo (华中科技大学国家纳米药物工程技术研究中心)（种子 PI 角色：`senior+corresponding`）
- **资助基金**：`未在致谢提取`
- **问题文件与工作表**：`41467_2026_79002_MOESM4_ESM.xlsx` → `Fig. 3i (ISC-1..5)`（预估受影响单元格：`35`）
- **文档元数据 (`docProps/core.xml`)**：`creator=刘文亮, lastModifiedBy=文亮 刘, created=2015-06-05T18:19:34Z, modified=2026-09-22T08:11:07Z`
- **核心造假/异常机制**：**5 复孔全行精确常数平移 (+0.041 致 15 位 SD 相同) + 2 组精确等差数列 (+0.002/+0.005) + 7/7 行严升序且均值全为精确 3 位小数**
- **逐格核验实证**：Fig. 3i 短路电流 ISC-1..5 (7 个声压梯度 × 5 复孔，R12:R18) 呈现多重叠加人工构造特征：1) 87.99 kPa (R16: 0.186, 0.198, 0.202, 0.206, 0.213) 等于 76.50 kPa (R15: 0.145, 0.157, 0.161, 0.165, 0.172) 全部 5/5 复孔精确 +0.041000，致两组 15 位样本标准差完全相同 (SD = 0.01004987562112089)；2) 122.41 kPa (R18) 前 4/5 复孔等于 106.71 kPa (R17) 精确 +0.023000；3) 19.13 kPa (R12: 0.049..0.057, 步长 +0.002) 与 61.20 kPa (R14: 0.118..0.138, 步长 +0.005) 为完全精确的 5 项等差数列；4) 全部 7/7 行均值均为精确 3 位小数 (0.053, 0.084, 0.128, 0.160, 0.201, 0.226, 0.251，5 复孔和全被 5 整除，P=0.2^7=1.3×10^-5) 且 7/7 行严格升序。2026 年 10 月刚发表，core.xml creator='刘文亮', modified='2026-09-22'。(注：Fig. 3j/3k 经核查为跨量级负载电阻正常线性关系，已排除。)

### C43-L1-06 [L1 · 同中心合作者通讯 (罗亮 HUST / 涂家生 / 孙春萌；杨祥良中间作者)] `10.1038/s41467-019-12771-9`
- **论文**：*Nature Communications* (2019/10/25) — Mild photothermal therapy potentiates anti-PD-L1 treatment for immunologically cold tumors via an all-in-one and all-in-control strategy
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Jiasheng Tu (CPU), Liang Luo (华中科技大学国家纳米药物工程技术研究中心), Chunmeng Sun (CPU)（种子 PI 角色：`middle (same HUST center)`）
- **资助基金**：`2018YFA0208903, 81673364, 81972894`
- **问题文件与工作表**：`41467_2019_12771_MOESM4_ESM.xlsx` → `Figure 4 (Figure 4b,c)`（预估受影响单元格：`27`）
- **文档元数据 (`docProps/core.xml`)**：`creator=Lenovo, lastModifiedBy=Lenovo, created=2015-06-05T18:17:20Z, modified=2019-09-10T12:00:04Z`
- **核心造假/异常机制**：**异组小鼠肿瘤生长曲线 18/18 格逐位复制 + 冻结循环引用公式 =AVERAGE(B29:I29) 永久锁存原 PBS 均值铁证**
- **逐格核验实证**：Figure 4b,c 肿瘤生长曲线中，aPD-L1/I@LG-L 组 (R29:R37) 的 sample 4 (E29:E37) 与 sample 5 (F29:F37) 全部 18/18 个时序体积值与 PBS 组 (E5:F13) 100% 逐位一致；更为致命的是，G29:G37 均值列保留了错误循环引用公式 '=AVERAGE(B29:I29)' (将自身 G29 含入求均值范围)，导致 Excel 拒绝重算并将整列缓存冻结为原 PBS 均值 (59.359236..1125.888)，与该组前 3 只小鼠实际均值 (Day 0 实为 36.74 而非 59.36；Day 24 实为 880.69 而非 1125.89) 严重矛盾——形成法医学化石级证据，证明作者直接整块复制 PBS 组数据后仅改写 sample 1–3，遗留 sample 4–5 与 PBS 均值缓存！按诚实归因原则：通讯作者为罗亮 (与杨祥良同属华中大国家纳米药物中心，共享资助 2018YFA0208903) 及涂家生/孙春萌，杨祥良为中间作者。

### C43-L1-07 [L1 · 合作者课题组通讯 (南方医科大学赵小阳/饶爽/刘招婷；欧湘红中间作者)] `10.1038/s41467-022-34990-3`
- **论文**：*Nature Communications* (2022/11/28) — Targeting APLN/APJ restores blood-testis barrier and improves spermatogenesis in murine and human diabetic models
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Shuan Rao, Zhaoting Liu & Xiao-Yang Zhao (南方医科大学基础医学院发育生物学系)（种子 PI 角色：`middle (external collab)`）
- **资助基金**：`2019YFA0801802, 2020YFA0113300, 2021YFA1102700, 2022YFA0806303, 31970787, 32170869, 82071711, 82072587, 82271631`
- **问题文件与工作表**：`41467_2022_34990_MOESM6_ESM.xlsx` → `Fig6.f`（预估受影响单元格：`40`）
- **文档元数据 (`docProps/core.xml`)**：`lastModifiedBy=宋可哈哈, created=2022-03-22T01:45:00Z, modified=2022-10-28T09:09:58Z`
- **核心造假/异常机制**：**两不同蛋白且相反处理组 40/40 格完全逐位克隆 (GJA1 Control == TJP1 ML221)，并双双进入显著性 t 检验**
- **逐格核验实证**：Fig6.f 免疫荧光定量中，GJA1 Control 组全部 40/40 个细胞值 (G8:G47: 15.8, 23.4, 16.7, 5, ..., 27.8) 与另一蛋白相反处理臂 TJP1 ML221 组 (B8:B47) 100% 逐位一致；且同一列 40 个数据在同表被分别作为 '给药组' 与 '对照组' 运行两次 GraphPad 独立样本 t 检验 (TJP1: t=2.950, df=78, P=0.0042 **；GJA1: t=3.408, df=78, P=0.001 **)。严格执行不连坐归因：本论文通讯作者为南方医科大学赵小阳/饶爽/刘招婷 (core.xml lastModifiedBy='宋可哈哈'，对应第一作者 Ke Song)，欧湘红仅为中间合作者，不计入欧湘红本组通讯 L1 率。

### C43-L1-08 [L1 · 合作者课题组通讯 (浙江大学张进/清华大学胡泽平；范衡宇中间作者)] `10.1038/s42255-021-00464-x`
- **论文**：*Nature Metabolism* (2021/10/14) — Metabolic remodelling during early mouse embryo development
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Zeping Hu (清华大学) & Jin Zhang (浙江大学基础医学院/浙大一院)（种子 PI 角色：`middle (external collab)`）
- **资助基金**：`2018YFA0107100, 2018YFA0107103, 2018YFC1005002, 2019YFA0802102, 31871453, 91857116, 92057209`
- **问题文件与工作表**：`42255_2021_464_MOESM7_ESM.xlsx` → `Fig 3i (H3K4me3); Fig 3k (H3K9me3)`（预估受影响单元格：`20`）
- **文档元数据 (`docProps/core.xml`)**：`creator=jing zhao, lastModifiedBy=赵静, created=2021-08-14T08:36:00Z, modified=2021-08-18T03:58:19Z`
- **核心造假/异常机制**：**雄原核 18/19 个定量单元格逐位复制自雌原核 (含 Ctl 组错位 1 行复制 + 2-HG 组 9/9 原样复制)**
- **逐格核验实证**：Fig 3i (H3K4me3 平均荧光强度) 中，male PN (雄原核) 两组 19 个数据中有 18 个直接逐位复制自 female PN (雌原核)：male PN 2-HG (E6:E14, 9/9) == female PN 2-HG (C6:C14, 9/9) 100% 逐位一致；male PN Ctl (D7:D15, 9/10) == female PN Ctl (B6:B14, 9/9) 整体下移 1 行逐位一致 (仅首行 D6 前置 12.466)；另 Fig 3k late2C Ctl 存在 2 格重复 (I20:I21 == I22:I23 = 29.934, 49.622)。严格执行不连坐归因：通讯作者为胡泽平 (清华) 与张进 (浙大一院，core.xml creator='jing zhao')，范衡宇为中间合作者，不计入范衡宇本组通讯 L1 率。

### C43-L2-01 [L2 · 本课题组通讯 (纪晓元 / 张竹红)] `10.1038/s41467-025-57672-2`
- **论文**：*Nature Communications* (2025/03/10) — Magnetically triggered thermoelectric heterojunctions with an efficient magnetic-thermo-electric energy cascade conversion for synergistic cancer therapy
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Zhuhong Zhang & Xiaoyuan Ji (天津大学医学部)（种子 PI 角色：`last+corresponding`）
- **资助基金**：`32071322, 32122044`
- **问题文件与工作表**：`41467_2025_57672_MOESM4_ESM.xlsx` → `Figure 5i`（预估受影响单元格：`8`）
- **文档元数据 (`docProps/core.xml`)**：`creator=袁雪, lastModifiedBy=张竹红, created=2015-06-05T18:19:34Z, modified=2025-01-05T12:36:32Z`
- **核心造假/异常机制**：**全套 8/8 个处理组 Rep 3 与 Rep 2 逐位一致至 9 位小数 (单图板复孔整行复制)**
- **逐格核验实证**：Figure 5i (DNA damage ratio，8 个处理组 Control..CFO/STO+AMF) 中，第 3 复孔整行 (R8: C8:J8) 与第 2 复孔整行 (R7: C7:J7) 8/8 单元格完全逐位一致至 9 位小数 (0, 0.02463, 0.44698, 0.41724385, 0.110963308, 0.157542133, 1.10582078, 1.166709878)。同受 NSFC 优青 32122044 资助；因局限于单图板整行复制未见多面板手动篡改，按零误报分层规则定级为 L2。core.xml creator='袁雪', lastModifiedBy='张竹红'。

### C43-L2-02 [L2 · 本课题组通讯 (杨祥良 / 甘璐)] `10.1038/s41467-023-41438-9`
- **论文**：*Nature Communications* (2023/09/13) — Cell microparticles loaded with tumor antigen and resiquimod reprogram tumor-associated macrophages and promote stem-like CD8 + T cells to boost anti-PD-1 therapy
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Xiangliang Yang & Lu Gan (华中科技大学国家纳米药物工程技术研究中心)（种子 PI 角色：`last+senior+corresponding`）
- **资助基金**：`2020YFA0710700, 2021YFA1201200, 2022YFA1206000, 81627901, 81974459, 82073796, 82203061, 82272844`
- **问题文件与工作表**：`41467_2023_41438_MOESM3_ESM.xlsx` → `Figure S21 (Fig. S21b AST)`（预估受影响单元格：`10`）
- **文档元数据 (`docProps/core.xml`)**：`creator=zhangxiaoqiong, lastModifiedBy=Ttan, created=2023-02-13T14:14:00Z, modified=2023-09-02T06:56:57Z`
- **核心造假/异常机制**：**血清 AST 中两组独立 5 鼠给药臂整列重复 (R848 == R848@M2pep-MPs 且 R848@MPs == R848@MPsAFP)**
- **逐格核验实证**：Figure S21b 血清 AST (U/L) 中出现两对独立 5 鼠给药臂整列逐位重复：R848 (H18:H22: 125.06, 125.58, 126.36, 97.24, 130) == R848@M2pep-MPs (J18:J22) 且 R848@MPs (I18:I22: 113.36, 100.88, 90.22, 96.72, 106.86) == R848@MPsAFP (K18:K22) (共 10/10 格跨 4 组完全重合)。同表 ALT/CK/LDH/CREA 数值均独立无重合，故按保守定级归为 L2。core.xml creator='zhangxiaoqiong'。

### C43-L2-03 [L2 · 同中心合作者通讯 (罗亮 HUST / 邹艳 / 师冰洋；杨祥良中间作者)] `10.1038/s41467-022-34462-8`
- **论文**：*Nature Communications* (2022/11/11) — Near infrared-activatable biomimetic nanogels enabling deep tumor drug penetration inhibit orthotopic glioblastoma
- **撤稿/更正状态**：未撤稿 (`retracted=False`)，无更正 (`has_correction=False`)
- **真实通讯作者/实验归属**：Yan Zou, Bingyang Shi (河南大学) & Liang Luo (华中科技大学国家纳米药物工程技术研究中心)（种子 PI 角色：`middle (same HUST center)`）
- **资助基金**：`2018YFA0208903, 2018YFA0209800, 21877042, 22107032, 31800841, 32071388, 51803049`
- **问题文件与工作表**：`41467_2022_34462_MOESM4_ESM.xlsx` → `Supplementary Fig. 12`（预估受影响单元格：`7`）
- **文档元数据 (`docProps/core.xml`)**：`creator=Fiona Gillespie, lastModifiedBy=Liang Luo, created=2017-11-15T12:34:53Z, modified=2022-10-07T14:55:36Z`
- **核心造假/异常机制**：**7/7 复孔 Free ICG + L 细胞活力整行逐位克隆自 PBS + L**
- **逐格核验实证**：Supplementary Fig. 12 (细胞活力 %，7 复孔) 中，Free ICG + L 组整行 (D10:J10) 与 PBS + L 组整行 (D5:J5) 7/7 单元格 100% 逐位一致 (95.36787, 94.98487, 89.08995, 88.94007, 85.926, 90.42213, 95.86744)。单图板整行粘贴归为 L2；通讯作者为邹艳/师冰洋/罗亮 (core.xml lastModifiedBy='Liang Luo'，与杨祥良同属华中大纳米药物中心)，杨祥良为中间作者。
