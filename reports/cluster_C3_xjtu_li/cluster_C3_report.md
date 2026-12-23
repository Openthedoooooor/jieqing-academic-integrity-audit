# 聚类扩展法证审计报告（Team C3）：西安交通大学第一附属医院 — 李磊 / 曾津课题组、核心合作网络及本院同院基线

- **报告生成时间（UTC）**：`2026-12-15T17:18:59Z`
- **遵循协议**：`Three-Ring Cluster-Expansion Forensic Audit Protocol v1.0`（坚持「零连坐」与「零假阳性人工逐格复核门禁」，如实记录全部清白分母与新建确证发现）
- **已确证 L1 种子触发器（`SD-L1-04`，未撤稿）**：*Nature Cell Biology* (2025-03-03)，DOI `10.1038/s41556-025-01610-3`，国自然杰青基金 `81925028`（西安交通大学第一附属医院泌尿外科：范义增、曾津、**李磊**，联合哈佛医学院 Wenyi Wei、MD Anderson Boyi Gan）。单本 Source Data 工作簿 `41556_2025_1610_MOESM19_ESM.xlsx` 中存在 4 处跨细胞系、跨药物整块数据复制与精确常数平移（本次流程将其作为阳性对照重新复现验证通过，并在 Ring 1 新增发现统计中严格与其余论文分开计数）。

---

## 一、三环聚类扩展总览与定量统计（含完整清白分母）

本次审计全部在 R2 服务器隔离目录 `/home/auditor/10T3/paper_audit/cluster_C3_xjtu_li/` 完成，联合检索 NCBI PubMed（精确 `<ForeName>/<LastName>` + 单位消歧，剔除 35 篇同名异人 `Lei Li` 文献）、Retraction Watch SQLite（74,615 条只读）、AWS S3 `pmc-oa-opendata`、Nature/Springer/BMC 开放 ESM、JCI CloudFront Supporting Data Values 与 NCBI BioC XML，共探测 **325 篇**文献，下载并完成逐格审计 **57 篇论文、138 份 Excel 工作簿、806 张工作表、1,110,143+ 数值单元格**，并对 **268 篇**开放全文 XML/HTML 同步运行 `statcheck` 与 **175 个**独立 GEO/SRA/BioProject 编号实时合规核验。

| 审计环层 | 检索/消歧文献总数 | 开放/ESM 探测篇数 | 含开放 `.xlsx` 审计篇数（工作簿/表数） | 原始算法候选篇数 | 人工逐格复核确证 **新增 L1** | 人工逐格复核确证 **新增 L2** | 复核确认 **清白分母（CLEAN）** | `.xlsx` 确证 L1 率（L1+L2 率） | 历史撤稿（RW） | PubMed 勘误（图像相关） | `statcheck` 决策翻转 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Ring 1 种子课题组（不含种子）** | 128 | 128 | 10（31 簿 / 133 表） | 6 | **0** | **1**（`C3-L2-01`） | **9（90.00%）** | 0.00%（10.00%） | 1 | 4（**4 篇图像相关，100%**） | 0 |
| *Ring 1 含种子阳性对照参考行* | *129* | *129* | *11（33 簿 / 151 表）* | *7* | *1（种子）* | *1* | *9（81.82%）* | *9.09%（18.18%）* | *1* | *4（4 图像）* | *0* |
| **Ring 2 核心合作网络（互斥）** | 181 | 120 | 12（25 簿 / 113 表） | 6 | **1**（`C3-L1-01`） | **0** *(另 2 篇无效 GEO)* | **11（91.67%）** | **8.33%**（8.33%） | 1 | 8（**6 篇图像相关，75%**） | 0 |
| **Ring 3 本院其他科室基线（互斥）** | 10,123 *(2019–2026全院)* | 76 | 34（80 簿 / 542 表） | 15 | **2**（`C3-L1-02`, `C3-L1-03`） | **1**（`C3-L2-02` 外单位主导） | **31（91.18%）** | **5.88%**（8.82%） | 53 *(全院 55)* | 256 *(全院撤稿/勘误)* | 0 |

> **跨论文 Excel 区块比对与「百位/整数前缀篡改保留小数尾数」专项核查结论**：
> 1. 在全部 57 篇（含种子论文 `10.1038/s41556-025-01610-3`）跨三环工作簿的全局高精序列与常数平移比对中，**未检出任何跨论文精确或常数平移数值块复用（`cross_exact = 0, cross_offset = 0`）**；50 组高精浮点集合重叠经抽检均为大型组学/GWAS 表近零 p 值随机碰撞，已全部排除。
> 2. 针对种子论文 `MOESM19_ESM.xlsx` 新增暴露的 **「百位/整数前缀篡改但保留精确小数尾数」**（如 `Fig. 4f` Day 27 `[-200, -100, +100, 0, -100]` 保留 `.5635 / .496 / .546 / .488` 及 `Fig. 6` `[-30, -30, -30]`）与 **「空白平移线性缩放 `r > 0.999999`」** 特征，我们专项构建并运行了 `03b_decimal_tail_edit_hunter.py` 扫描全部 57 篇论文：**种子阳性对照即刻命中 8 处整数前缀保留小数尾数篡改 + 26 处换位列块；而其余 56 篇 Ring 1 / Ring 2 / Ring 3 论文中该特定手法检出率为 `0/56`（仅见良性 `k/30` 步进及 `OR = exp(Beta) ≈ 1 + Beta` 数学恒等式，已全部核清排除）**。

---

## 二、核心流行病学与聚类发现（不搞连坐、数据说话）

1. **种子课题组及直接跨国桥梁（Ring 1 + Ring 2）呈现显著的历史图像问题聚集 + 哈佛/西交大 PRMT 甲基化桥梁再现 L1 跨器官跨药物复用**：
   - 在 **Ring 1 种子课题组**其余 10 篇有开放 `.xlsx` 的未撤稿论文中，**9 篇经人工逐格核验完全清白（90.0%）**，仅 1 篇（`C3-L2-01`，*JCI* 2025）检出双图近复制/单调漂移复孔（定级 L2）；但该组历史档案已有 **1 篇图像重复撤稿**（*FEBS Open Bio* 2021，李磊末位作者）与 **4 篇 100% 为图像重复/误用的勘误**（含 2026-04-17 最新发表的 *Cell Death & Disease* 4 面板替换勘误）。
   - 在 **Ring 2 核心合作网络**中，我们在 **12 篇**有开放 `.xlsx` 论文中清白放行 **11 篇（91.67%）**，同时在直接桥接种子论文的 **Jing Liu（一作，西交大教育部重点实验室/现西交大一附院泌尿外科 PI，与李磊合著 12 篇）+ Wenyi Wei（末位通讯，与种子论文 `SD-L1-04` 为同一哈佛医学院通讯作者）** 2023 年 *Nature Communications* 论文（`10.1038/s41467-023-38443-3`）中，新发确证 **1 例铁证 L1 跨器官、跨药物整块数据复用（`C3-L1-01`）**！此外 Ring 2 还有 1 篇撤稿（吴开杰 *IJMM* 2021 图像重复/论文工厂）与 6 篇图像相关勘误，以及 2 篇跨年度传播不存在 GEO 编号 `GSE62293` 的论文（`C3-L2-03`）。
2. **本院其他科室基线（Ring 3）91.18% 课题组清白，同时意外揪出 2 个独立本院主导的 2026 年 Nature 子刊 L1 铁证案例**：
   - 在本院非泌尿外科 **34 篇**高影响 Nature/BMC 开放 `.xlsx` 论文中，**31 篇（91.18%）经逐格复核完全清白**，充分证明西安交大一附院绝大多数临床与基础科室数据规范可靠。
   - 然而，严格审计同步在另外两个完全独立的本院主导 2026 年顶刊论文中发现了不可辩驳的 L1 级 Source Data 铁证：**内分泌代谢科/肿瘤精准医学中心侯鹏课题组** *Cell Death & Differentiation* (2026) 蛋白组表核心靶蛋白 `RAD51` 与 `TXNDC5` 8/8 个 16 位双精度质谱值逐位相同且伴全表仅有的两处排序破口（`C3-L1-02`），以及**麻醉科与脑科学研究中心黄宁课题组** *Nature Communications* (2026) FRAP 液滴曲线 6 列连续复制将样本量从 `n=25` 虚增至 `n=31`（`C3-L1-03`）。按三环协议，这两个独立课题组已满足 L1 触发阈值，建议后续单独建案升级 Ring 1/2 审计。
3. **聚类比率量化对比**：
   - **开放 `.xlsx` 确证 L1 率**：Ring 1（不含种子）`0/10 (0.00%)`；Ring 1（含种子）`1/11 (9.09%)`；Ring 2 `1/12 (8.33%)`；Ring 1+2 合计（含种子）`2/23 (8.70%)` vs Ring 3 本院其他科室基线 `2/34 (5.88%)`（本院主导 L1 聚类比约 **1.48×**；若仅计新增未撤稿 L1，Ring 2 为 8.33% vs Ring 3 为 5.88%）。
   - **历史图像撤稿+图像勘误密度**：Ring 1 达 `5/129 (3.88%)`、Ring 2 达 `7/181 (3.87%)`，显著高于全院 Retraction Watch 粗撤稿比率（`55/10,123 = 0.54%`，约 **7.1×**；注：全院 PubMed 撤稿+勘误通知总计 256 篇，约 `2.53%`，泌尿外科相关通知在图像勘误比例上显著偏高）。

---

## 三、人工逐格复核确证的新增 L1 / L2 发现详表

### [L1] `C3-L1-01` — Nature Communications (2023) | `Ring2` | **UNRETRACTED**
- **论文题目**：PRMT1 mediated methylation of cGAS suppresses anti-tumor immunity.
- **标识信息**：DOI `10.1038/s41467-023-38443-3` | PMID `37193698` | PMCID `PMC10188589`
- **归属与关联**：Seed-Lab Core Collaborator Bridge: First Author Jing Liu (dual-affiliated at BIDMC/Harvard & XJTU MOE Key Lab of Environment and Genes Related to Diseases; current PI at FAH-XJTU Dept. of Urology jingliu@xjtu.edu.cn with 12 Lei Li co-authored papers 2020-2026); Senior Author Wenyi Wei (exact Harvard co-corresponding author of Seed Paper SD-L1-04 10.1038/s41556-025-01610-3).
- **关键作者**：Jing Liu (1st), Xia Bu, ..., Gordon J Freeman, Wenyi Wei (Corresponding)
- **异常类型**：`L1-A Cross-Organ & Cross-Drug Exact Source Data Duplication (10/10 6-decimal cells + identical 17-digit TTEST p-value)`
- **涉事文件与元数据**：`Source_data_for_bar_graph.xlsx`（`creator=Microsoft Office User; created=2023-03-30T09:30:28Z; modified=2023-04-03T13:10:14Z`）
- **精确单元格坐标**：`figure 6g!D12:E16 (pancreas: Vehicle vs MS023 i.p. 50 mg/kg) === figure 6i!D5:E9 (small intestine: PBS vs GSK3368715 gavage 80 mg/kg); E17 === E10 (=TTEST p=0.011555681231199773)`
- **逐格法证证据**：Source Data 工作簿 Source_data_for_bar_graph.xlsx 中，表 figure 6g（腹腔注射 50 mg/kg PRMT1 抑制剂 MS023 处理 14 天后小鼠胰腺 pancreas 组织 mPD-L1 定量，Vehicle D12:D16 = [0.734583, 2.318013, 0.510535, 0.776799, 0.660069]，MS023 E12:E16 = [4.108932, 3.706788, 5.066939, 3.078615, 9.987175]）与表 figure 6i（灌胃 80 mg/kg PRMT5 抑制剂 GSK3368715 处理 14 天后小鼠小肠 small intestine 组织 mPD-L1 定量，PBS D5:D9 与 GSK3368715 E5:E9）全部 10/10 个 6 位小数实测值 100% 逐格完全一致（跨器官、跨药物、跨给药途径、跨对照组），并由此计算得出 17 位有效数字完全一致的 TTEST p 值 0.011555681231199773。该文第一作者 Jing Liu 署名西安交大教育部环境与疾病相关基因重点实验室（后入职西交大一附院泌尿外科任 PI，与李磊合著 12 篇论文），通讯作者 Wenyi Wei 与种子论文 SD-L1-04（Nature Cell Biology 2025）为同一哈佛医学院通讯作者。

### [L1] `C3-L1-02` — Cell Death & Differentiation (2026) | `Ring3` | **UNRETRACTED**
- **论文题目**：FKBP10 dictates RAD51 stability to drive resistance of DNA-damaging therapies in breast cancer.
- **标识信息**：DOI `10.1038/s41418-026-01927-y` | PMID `43058217` | PMCID `PMC13786416`
- **归属与关联**：FAH-XJTU Other Department (100% Primary First & Corresponding Lab): Department of Endocrinology & Metabolism and International Joint Research Center for Tumor Precision Medicine of Shaanxi Province, The First Affiliated Hospital of Xi'an Jiaotong University.
- **关键作者**：Zhen Yang (1st), Yan Liu, Hexiang Li, ..., Peng Hou (Corresponding, phou@xjtu.edu.cn)
- **异常类型**：`L1-A Proteomics Table Cross-Protein Exact 16-Digit Row Duplication + Dual Sort-Order Break on Title-Hero Protein RAD51`
- **涉事文件与元数据**：`41418_2026_1927_MOESM4_ESM.xlsx`（`creator=振 杨; lastModifiedBy=振 杨; created=2025-10-13T15:22:41Z; modified=2026-08-31T05:38:21Z`）
- **精确单元格坐标**：`Supplementary Table S3!D11:L11 (Q06609, RAD51) === Supplementary Table S3!D44:L44 (Q8NBS9, TXNDC5)`
- **逐格法证证据**：在定量蛋白质组差异表 Supplementary Table S3（MCF-7 细胞敲低 FKBP10 与对照 NC 组的 115 个差异蛋白，Down 组严格按 SH/NC Ratio 升序排列）中，论文标题核心靶蛋白 Row 11（Q06609, RAD51）与完全无关的内质网硫氧还蛋白 Row 44（Q8NBS9, TXNDC5）的全部 8/8 个 16 位 IEEE-754 双精度浮点数值逐位完全一致：SH/NC Ratio=0.4403478311138964、P=8.950061146562924e-08、NC_01~03=[1.136011123929513, 1.153013302609523, 1.166419826946524]、SH_01~03=[0.5073209499831769, 0.5114160007627145, 0.5028604318114521]。更具决定性的是排序破口证据：整张 117 行表格按 SH/NC Ratio 升序排列，全表仅存在 2 处排序破坏，恰好就是 Row 11（RAD51=0.4403 排在 Row 10 FASN=0.4510 之后，且 FASN 的 Ratio 仅保留 9 位小数而非其余行的 16 位）与 Row 44（TXNDC5=0.4403 夹在 Row 43 SLC43A3=0.5917 与 Row 45 RNPS1=0.6015 之间）。RAD51 与 TXNDC5 无共享肽段，8/8 个 16 位质谱定量值完全一致且伴随双重排序破口，构成确凿的 L1 级蛋白组表人工篡改/行覆盖证据。按三环协议建议对该课题组（侯鹏课题组）独立升级启动 Ring 1/2 审计。

### [L1] `C3-L1-03` — Nature Communications (2026) | `Ring3` | **UNRETRACTED**
- **论文题目**：CCDC120 phase separation contributes to desmosomal integrity and epidermal barrier function.
- **标识信息**：DOI `10.1038/s41467-026-72821-x` | PMID `42098154` | PMCID `PMC13365428`
- **归属与关联**：FAH-XJTU Co-Corresponding Author: Ning Huang (Department of Anesthesiology & Center for Brain Science, The First Affiliated Hospital of Xi'an Jiaotong University + Institute of Neuroscience, XJTU, ning.huang@xjtu.edu.cn); co-corresponding with Junlin Teng & Jianguo Chen (Peking University).
- **关键作者**：Hui Meng (1st, XJTU), Wei Zhao, ..., Junlin Teng (PKU), Jianguo Chen (PKU), Ning Huang (FAH-XJTU/XJTU, Corresponding)
- **异常类型**：`L1-A Multi-Column FRAP Sample-Size Inflation Block Duplication (6 consecutive droplets x 29 timepoints = 174 cells + Fig. S4i duplicate WT curve)`
- **涉事文件与元数据**：`41467_2026_72821_MOESM4_ESM.xlsx`（`creator=MH; lastModifiedBy=Huang Ning; created=2023-05-12T11:15:00Z; modified=2026-03-19T07:33:12Z`）
- **精确单元格坐标**：`Fig. 3j!M2:R30 (droplet#12..#17) === Fig. 3j!AA2:AF30 (droplet#26..#31) [6x29=174 cells exact]; Fig. S4i!G3:G21 (WT#6) === Fig. S4i!H3:H21 (WT#7) [19 cells exact]`
- **逐格法证证据**：Source Data 工作簿 41467_2026_72821_MOESM4_ESM.xlsx（lastModifiedBy=Huang Ning）存在两处独立确凿的整列克隆：(1) 在 Fig. 3j（CCDC120 体外液滴 FRAP 荧光漂白恢复曲线，正文图注明确声明 'n = 31 droplets were measured from three independent experiments'）中，连续 6 列 droplet#26~#31（AA2:AF30，每列 29 个时间点共 174 个 6 位小数荧光值）与 droplet#12~#17（M2:R30）100% 逐格完全一致——即实际仅 25 个独立液滴，通过整块复制 6 列将样本量从 n=25 虚增至 n=31；(2) 同工作簿 Fig. S4i 中，WT#7（H3:H21，19 个时间点 6–7 位小数）与 WT#6（G3:G21）100% 逐格完全一致。按三环协议建议对该通讯课题组独立升级启动 Ring 1/2 审计。

### [L2] `C3-L2-01` — The Journal of Clinical Investigation (2025) | `Ring1` | **UNRETRACTED**
- **论文题目**：Cancer-associated SPOP mutations enlarge nuclear size and facilitate nuclear envelope rupture upon farnesyltransferase inhibitor treatment.
- **标识信息**：DOI `10.1172/jci189048` | PMID `40662365` | PMCID `PMC12259254`
- **归属与关联**：Ring 1 Seed Lab (100% Primary Lab): Jian Ma, Jing Liu, Yang Gao, Lei Li (Corresponding), Dept. of Urology, The First Affiliated Hospital of Xi'an Jiaotong University.
- **关键作者**：Jian Ma (Co-Corresponding), Jing Liu, Yang Gao, Chenji Wang, Lei Li (Corresponding)
- **异常类型**：`L2 Dual-Figure Near-Duplicate / Copy-Jitter Replicates (Fig. 2C WB CHX r=0.999976 + Fig. S6F Xenograft Tumor r=0.999920 with Monotonic Drift)`
- **涉事文件与元数据**：`JCI189048.sdval.xlsx`（`creator=admin; lastModifiedBy=MA JIAN; created=2015-06-05T18:19:34Z; modified=2025-04-03T09:32:26Z`）
- **精确单元格坐标**：`Fig. 2C!E3:E8 vs G3:G8 (MYC SPOP Rep1 vs Rep3, r=0.999976); Fig. S6F!S3:S9 vs T3:T9 (Lonafarnib+SPOP F133V Mouse 3 vs Mouse 4, r=0.999920)`
- **逐格法证证据**：在李磊/马建团队 2025 年 JCI 支持数据工作簿 JCI189048.sdval.xlsx（lastModifiedBy=MA JIAN）中检出两处高风险近复制/微扰（严格定级为 L2 需调取原始 WB 全膜与动物测量记录核查）：(1) Fig. 2C（LMNB2 环己酰亚胺半衰期实验，正文图注明确声明 'mean ± SD of 3 biological replicates (n = 3)'）中，MYC SPOP 组复孔 1（E3:E8）与复孔 3（G3:G8）跨 6 个非单调时间点相关性高达 r=0.999976，差值 G-E 恒负且极小（[-0.00527, -0.00582, -0.00571, -0.00112, -0.00202, -0.00158]），两者在 t=8h 同时反常回升 +0.0135/+0.0136（复孔 2 F 列呈下降 -0.0389）且在 t=16h 同时回升 +0.0256/+0.0247；(2) Fig. S6F（Lonafarnib+SPOP F133V 小鼠皮下瘤体积曲线，Day 0–18 共 7 个时间点）中，第 3 只与第 4 只小鼠（S3:S9 vs T3:T9）在经历 Day 0→3 上升、Day 3→15 缩小、Day 15→18 回弹的两次非单调拐点下相关性仍达 r=0.999920，且逐日差值严格单调递增（T-S = [+0.44, +0.57, +0.63, +0.67, +0.80, +0.86, +1.03] mm³）。

### [L2] `C3-L2-02` — Nature Cell Biology (2025) | `Ring3` | **UNRETRACTED**
- **论文题目**：The nuclear matrix stabilizes primed-specific genes in human pluripotent stem cells.
- **标识信息**：DOI `10.1038/s41556-024-01595-5` | PMID `39789220` | PMCID `无`
- **归属与关联**：External Corresponding Lab (SUSTech Andrew P Hutchins & Yiming Li + Guangzhou Med Univ Dongwei Li); FAH-XJTU Reproductive Medicine (Wenting Yang, Guoqing Tong) are middle co-authors ONLY — NOT FAH-XJTU-led.
- **关键作者**：Gang Ma (1st, SUSTech), ..., Wenting Yang (FAH-XJTU), Guoqing Tong (FAH-XJTU), ..., Yiming Li & Andrew P Hutchins (Corresponding, SUSTech)
- **异常类型**：`L2 Undisclosed Control Relabeling / Cross-Condition Reuse (Wild-Type H1 STORM data relabeled as shLUC knockdown control, 41/41 cells x 2 metrics)`
- **涉事文件与元数据**：`41556_2024_1595_MOESM8_ESM.xlsx`（`N/A`）
- **精确单元格坐标**：`raw data and plot data!C775:C815 & F775:F815 (EDF 6d,f untransfected H1) === C824:C864 & F824:F864 (EDF 6h,j shLUC knockdown control) === D55:D95 (Fig 3b,c Primed)`
- **逐格法证证据**：在 41556_2024_1595_MOESM8_ESM.xlsx 中，Extended Data Fig. 6h,j 的慢病毒敲低对照组 shLUC（HNRNPU 聚类密度 C824:C864 及共定位比例 F824:F864，共 41 个单细胞×2 指标=82 个 5 位小数数值）与 Extended Data Fig. 6d,f 未转染野生型 H1（C775:C815、F775:F815）及 Fig. 3b,c Primed 组（D55:D95）100% 逐格完全一致。因该文通讯及第一单位为南方科技大学与广州医科大学（西交大一附院生殖医学科仅为中间合作作者），且不能完全排除共用对照未在图注声明的情形，严格定级为 L2 并在医院基线统计中明确标注非本院主导。

### [L2] `C3-L2-03` — Cell Death & Disease (2024) & Cell Death Discovery (2022) (2024) | `Ring2` | **UNRETRACTED**
- **论文题目**：Two Urology Ring-2 papers citing non-existent NCBI GEO accession GSE62293
- **标识信息**：DOI `10.1038/s41419-024-06464-5;10.1038/s41420-022-01069-3` | PMID `38246916;35668070` | PMCID `PMC10817881;PMC9203556`
- **归属与关联**：Ring 2 Core Collaborators (FAH-XJTU Dept. of Urology): Kaijie Wu, Xinyang Wang, Dalin He, Shiqi Wu, Yanan Gu.
- **关键作者**：Yanan Gu, Shiqi Wu, ..., Xinyang Wang, Dalin He, Kaijie Wu
- **异常类型**：`L2 Cross-Paper Propagation of Non-Existent GEO Accession (GSE62293 -> NOT_FOUND in NCBI GEO)`
- **涉事文件与元数据**：`N/A (GEO/XML Omics Compliance Audit)`（`Live verified via NCBI GEO acc.cgi`）
- **精确单元格坐标**：`PMC9203556 (2022) Methods & Fig. 1B; PMC10817881 (2024) Results & Supp Fig. 1A`
- **逐格法证证据**：西交大一附院泌尿外科 Ring 2 核心合作团队（吴开杰、王新阳、贺大林等）2022 年 Cell Death Discovery（PMID 35668070）与 2024 年 Cell Death & Disease（PMID 38246916）两篇论文均在正文中声称下载并分析了公共队列 GSE62293，但经 NCBI GEO 官方接口实时核验，GSE62293 为不存在的无效编号（疑似将真实前列腺癌队列 GSE69223 笔误后跨年度复制传播，且 2022 年论文在同一段既列了 GSE69223 又列了无效的 GSE62293，2024 年论文进一步仅列 GSE62293）。

---

## 四、Ring 1 与 Ring 2 历史撤稿及勘误逐篇核查（已拉取官方通知原文）

| 环层 | 原文 PMID / DOI | 期刊（年份） | 通知类型与日期 | 官方通知原文要点核查 |
|---|---|---|---|---|
| **Ring 1** | `33145996` / `10.1002/2211-5463.13025` | *FEBS Open Bio* (2020/2021) | **撤稿**（2022-12-12, `PMC9891741`） | 李磊末位作者、梁亮第一作者。官方撤稿声明指出第三方举报揭示本文与先前发表文章存在「不恰当且无法解释的重复」，经主编、Wiley 与作者协商撤稿；Retraction Watch 标注 `Duplication of/in Image; Paper Mill; False/Forged Authorship`。 |
| **Ring 1** | `28182001` / `10.1038/cddis.2017.9` | *Cell Death & Disease* (2017) | **图像勘误**（**2026-04-17**, `PMC13090392`） | 曾津/贺大林/王新阳等。承认 `Fig. 3A`、`Fig. 4C`、`Fig. 4F`、`Fig. 4G` 共 **4 处侵袭/代表图面板误用**并替换。 |
| **Ring 1** | `26625310` / `10.18632/oncotarget.6372` | *Oncotarget* (2016) | **图像勘误**（2019-06-11, `PMC6570470`） | `Fig. 1B` 22Rv1 图像制图错误替换。 |
| **Ring 1** | `28030804` / `10.18632/oncotarget.14131` | *Oncotarget* (2017) | **图像勘误**（2022, `PMC8901075`） | `Fig. 2B` 中 C4-2 图像意外复制了同列 CWR22Rv1 图像。 |
| **Ring 1** | `29467870` / `10.3892/ol.2018.7764` | *Oncology Letters* (2018) | **图像勘误**（2021-08, `PMC8228379`） | 读者指出 `Fig. 2C` 与 `2D` 含重叠面板，源自同一原始图像。 |
| **Ring 2** | `33846765` / `10.3892/ijmm.2021.4932` | *Int J Mol Med* (2021) | **撤稿**（2023-06-09） | 吴开杰（与 Ring 1 合著 20 篇）等，署名西交大第一医院泌尿外科。RW 标注 `Duplication of/in Image; Investigation by Third Party; Paper Mill`。 |
| **Ring 2** | `31164632` / `10.1038/s41419-019-1669-z` | *Cell Death & Disease* (2019) | **图像勘误**（2025-04-25, `PMC12032198`） | 贺大林等，承认 `Fig. 6B` 第二张图误用并替换。 |
| **Ring 2** | `31534497` / `10.7150/thno.33282` | *Theranostics* (2019) | **图像勘误**（2023, `PMC10240812`） | `Fig. 2` GAPDH 蛋白条带在相似实验中误用。 |
| **Ring 2** | `30226607` / `10.3892/or.2018.6678` | *Oncology Reports* (2018) | **图像勘误**（2025, `40576134`） | `Fig. 1B` 与 `Fig. 4A` 划痕实验图像重复误用。 |
| **Ring 2** | `32901879` / `10.3892/or.2020.7759` | *Oncology Reports* (2020) | **图像勘误**（2022, `36102314`） | `Fig. 2F` 与 `Fig. 4` 迁移/成管图像误用。 |
| **Ring 2** | `32902124` / `10.1111/jcmm.15831` | *J Cell Mol Med* (2020) | **图像勘误**（2025-10, `PMC12534193`） | 贺大林/王新阳/吴开杰，`Fig. 2C` 与 `Fig. 3B` 图件错误替换。 |
| **Ring 2** | `29702203` / `10.1016/j.cellsig.2018.04.006` | *Cellular Signalling* (2018) | **勘误**（2026-11, `42476885`） | 王新阳/贺大林等 Corrigendum。 |
| **Ring 2** | `39289451` / `10.1038/s41598-024-72985-w` | *Scientific Reports* (2024) | **良性作者勘误**（2024-11-28, `PMC11605078`） | 仅补录共同第一作者标注，**非图像/数据问题（明确排除）**。 |

---

## 五、GEO / SRA 数据可及性合规与 `statcheck` 审计

- **`statcheck` 全文统计复算**：扫描 **268 篇**开放全文（Ring 1: 77，Ring 2: 115，Ring 3: 76），共提取 APA 检验式 2 例，**统计不一致 = 0，决策显著性翻转 = 0**。
- **GEO / SRA 实时核验（175 个独立编号）**：
  - **Ring 1**：22 篇涉及测序/组学数据的论文中，17 篇提供了公开有效编号；5 篇声称新开展 RNA-seq / snRNA-seq / WES 的全文（`42067723`, `42774890`, `36629160`, `40778021`, `36482460`）未在 Data Availability 提供任何公开库编号（均标注 *upon reasonable request* 或 *included in article*，记为 L3 合规缺陷）。
  - **Ring 2**：40 篇涉及测序/组学论文中，35 篇提供有效编号；3 篇新测序缺公开编号（注：`42766568` 已存入 Figshare，合规）；**2 篇（`38246916` 与 `35668070`）均引用了不存在的 GEO 编号 `GSE62293`（已列入 `C3-L2-03`）**。
  - **Ring 3**：43 篇中 37 篇提供有效编号；6 篇缺公开编号（其中 2 篇 *Nature Medicine* 涉及人类受控隐私数据，属正当伦理受限；其余 4 篇仅称 *upon request*）。

---

## 六、清白分母完整核验台账（51/56 篇非种子开放 `.xlsx` 论文确认 CLEAN）

坚持「零连坐」与「零假阳性」原则，本次审计对全部 21 篇产生原始算法候选但经人工逐格检查确认为良性科学结构的论文予以明确澄清放行（例如：`40662365` *JCI* `Fig. 1F/S1D` 共聚焦体素精确量子化步长 `0.082784 µm³`；`38424044` *Nat Commun* 11 株细胞系 WB 量化复用于 IC50 散点相关；`32839551` *NCB* 2020 同批 cDNA `GAPDH` 与 qPCR `ΔΔCt` 公式；`35361799` *Nat Commun* 2022 组均值曲线与单鼠蜘蛛图一致；`39256488` *Nature Cancer* 2024 `pT0 ⊂ pCR ⊂ pDS` 嵌套分层；`40033947` `OR=exp(beta)≈1+beta`；`41298353` 分母为 0 时的 `#DIV/0!` 硬编码 `0` 防护；`39289669` 空白对照减除等）。完整清白清单见 `cluster_C3_summary.json`。

---

## 七、需通过机构权限调取 PDF 深化图像/矢量审计队列（`need_institutional_pdf.csv`，共 85 篇）

Ring 1 种子课题组近年大量高影响论文发表于 *Cancer Cell* (2026)、*Cell Metabolism* (2025, 2026)、*Molecular Cell* (2023, 2024, 2026)、*Cancer Research* (2025)、*Cancer Letters*（7 篇）等闭源或无开放 `.xlsx` 期刊。全部优先待调取文献已按 `P0/P1/P2` 分级登记至 `need_institutional_pdf.csv`，建议下一阶段获取机构 PDF 后送本地 RTX 5060 GPU 执行跨年度 Western/IF/Transwell 图像去重与矢量谱图审计。

### Top 12 最高优先级待调取机构 PDF 文献（P0）

| 优先级 | 环层 | 年份 | PMID | DOI | 期刊 | 标题 |
|---|---|---:|---|---|---|---|
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2026 | `41512867` | `10.1016/j.ccell.2025.12.013` | Cancer cell | Ubiquitination-directed cytosolic DNA degradation governs cGAS-STING-mediated im |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2026 | `42225060` | `10.1016/j.molcel.2026.05.010` | Molecular cell | NuRD-enabled CTCF-TET crosstalk orchestrates epigenome reprogramming and genome  |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2026 | `43186670` | `10.1016/j.cmet.2026.11.013` | Cell metabolism | Energy status governs itaconate abundance to regulate tumor progression. |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2025 | `39809284` | `10.1016/j.cmet.2024.11.012` | Cell metabolism | Itaconate transporter SLC13A3 confers immunotherapy resistance via alkylation-me |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2025 | `40729484` | `10.1158/0008-5472.can-24-4096` | Cancer research | A Peptide-Based PROTAC Degrader of BRCA2 Sensitizes Metastatic Castration-Resist |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2024 | `39173637` | `10.1016/j.molcel.2024.08.001` | Molecular cell | Consecutive palmitoylation and phosphorylation orchestrates NLRP3 membrane traff |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2023 | `37802025` | `10.1016/j.molcel.2023.09.007` | Molecular cell | Targeting LYPLAL1-mediated cGAS depalmitoylation enhances the response to anti-t |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2021 | `33587979` | `10.1016/j.canlet.2021.02.003` | Cancer letters | OTUD5-mediated deubiquitination of YAP in macrophage promotes M2 phenotype polar |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2020 | `31843555` | `10.1016/j.canlet.2019.12.018` | Cancer letters | Androgen receptor suppresses prostate cancer metastasis but promotes bladder can |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2019 | `30928381` | `10.1016/j.canlet.2019.03.044` | Cancer letters | Activation of PSGR with β-ionone suppresses prostate cancer progression by block |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2017 | `28323036` | `10.1016/j.canlet.2017.03.022` | Cancer letters | Targeting androgen receptor versus targeting androgens to suppress castration re |
| `P0_RING1_FLAGSHIP_PAYWALL` | Ring1 | 2017 | `28373004` | `10.1016/j.canlet.2017.03.035` | Cancer letters | Natural killer cells suppress enzalutamide resistance and cell invasion in the c |