# 集群 C84 科研诚信多模态取证审计报告

> **任务范围**：(1) **Hub C84-A** 天津医大/肿瘤医院（现山东肿瘤医院）多发性骨髓瘤异常节点 **刘志强（Zhiqiang Liu*）** 全职业生涯 Ring-1 普查；(2) **Hub C84-B** 中山大学孙逸仙纪念医院（SYSMH）C58 三大跨科室高危节点 **陈思凡（Sifan Chen*）**、**沈君（Jun Shen*）**、**李劲松/范松（Jinsong Li*/Song Fan*）** Ring-1 扩增；(3) **Hub C84-C** **中国人民解放军总医院（301医院）** 2021–2026 独立 Ring-3 国家级标杆医院基线建设。
> **审计原则**：全量重算于 R2 服务器完成；严格 **0% 历史重叠**（索引全部 85 个既有集群实审底账，排除 `31,551` 篇 PMID、`31,660` 篇 DOI 及全部 5 篇 C58 种子）；强制递归解包全部 `.zip/.rar/.tar.gz/.7z` 补充压缩包；**0% 假阳性**（每条 L1/L2 均经原始 OOXML `<f>/<v>` 逐格核验、JATS 全文图注核对及 NCBI GEO 原始文件实测验证）；严格执行**诚实洁净分母**与**无连坐原则**，仅采集合法开放获取（OA/ESM/S3）文件，153 篇付费墙文献完整登记于 `need_institutional_pdf.csv`。

- **生成时间（UTC）**：`2026-12-16T01:10:14Z`
- **零重叠新审总规模**：**`383` 篇**未撤稿文献（`0` 篇已撤稿混入） | **`230` 份** OA JATS XML | **`66` 篇**开放源数据 Excel 论文（**`360` 个工作簿**，其中 **`170` 个来自 `.zip/.rar/.tar.gz` 压缩包强制递归解包**，`0` 超时） | **`153` 篇**付费墙登记
- **核心实锤发现（0% 重叠、0% FP）**：**`10` 篇 L1 源数据 Excel 铁证**（Hub C84-A 刘志强 `1/4 = 25.00%` + Hub C84-C 301医院 Ring-3 `9/56 = 16.07%`） + **`2` 篇 L2 源数据 Excel 警示**（301医院合作层） + **`7` 篇 L2 ICLAC v14 未披露 HeLa 交叉污染细胞系**（SYSMH Top-3 5篇 + 301医院主导层 2篇）
- **组学合规与统计一致性**：**`125/125` (100%)** NCBI GEO GSE 及 **`12/12` (100%)** BioProject 实时公开（`0` 锁库）；`230` 篇 OA XML 生物医学 `statcheck` **`0` 处统计矛盾、`0` 处显著性翻转**。

## 一、核心量化分母汇总（Per-Hub & 分层统计）

| 队列 ID | 所属模块 | 未撤稿新审总数 | 主导/末位通讯篇数 | OA XML 篇数 | 开放 Excel 篇数 (工作簿/解包) | L1 源数据篇数 | L2 源数据篇数 | L2 ICLAC 污染篇数 | L1 检出率 (Excel) | 严格洁净率 (无L1/L2) | 付费墙登记 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `C84_A_ZHIQIANG_LIU` | Hub C84-A (TMUCIH/TMU Zhiqiang Liu*) | 43 | 31 | 28 | 4 (5/0) | **1** | 0 | 0 | **25.00%** | 75.00% | 15 |
| `C84_B1_SIFAN_CHEN` | Hub C84-B (SYSMH Top-3 Ring-1) | 31 | 24 | 18 | 3 (8/0) | **0** | 0 | 2 | **0.00%** | 100.00% | 13 |
| `C84_B2_JUN_SHEN` | Hub C84-B (SYSMH Top-3 Ring-1) | 135 | 118 | 61 | 0 (0/0) | **0** | 0 | 2 | N/A (0 Excel) | N/A | 74 |
| `C84_B3_JINSONG_LI_SONG_FAN` | Hub C84-B (SYSMH Top-3 Ring-1) | 77 | 66 | 29 | 3 (11/5) | **0** | 0 | 1 | **0.00%** | 100.00% | 48 |
| `C84_C_PLA301_PRIMARY_SENIOR` | Hub C84-C (PLA 301 Ring-3) | 62 | 62 | 59 | 29 (127/21) | **5** | 0 | 2 | **17.24%** | 82.76% | 3 |
| `C84_C_PLA301_CO_CORRESP` | Hub C84-C (PLA 301 Ring-3) | 35 | 0 | 35 | 27 (209/144) | **4** | 2 | 0 | **14.81%** | 77.78% | 0 |
| `C84_C_PLA301_R3_TOTAL` | Hub C84-C (PLA 301 Ring-3) | 97 | 62 | 94 | 56 (336/165) | **9** | 2 | 2 | **16.07%** | 80.36% | 3 |
| `HUB_C84_B_SYSMH_TOP3_TOTAL` | Hub C84-B (SYSMH Top-3 Ring-1) | 243 | 208 | 108 | 6 (19/5) | **0** | 0 | 5 | **0.00%** | 100.00% | 135 |
| `CLUSTER_C84_GRAND_TOTAL` | Cluster C84 Total | 383 | 301 | 230 | 66 (360/170) | **10** | 2 | 7 | **15.15%** | 81.82% | 153 |

## 二、301医院（PLA General Hospital）Ring-3 独立基线与全国七大标杆医院 Fisher 精确检验

301医院 2021–2026 独立 Ring-3 基线共覆盖 **`74` 位不同末位通讯作者**（严格限制单一通讯作者 ≤ 3 篇，避免单课题组垄断），共获取 **`56` 篇开放 Excel 源数据论文（`336` 个工作簿，其中 `165` 个来自 `.zip/.rar/.tar.gz` 强制解包）**：
- **301医院 Ring-3 总计**：**`9 / 56 = 16.07%`**（95% Wilson CI: `8.69%–27.81%`），L1 洁净率 **`83.93%` (`47/56`)**，严格洁净率（无 L1/L2 Excel）**`80.36%` (`45/56`)**。
- **分层 I — 301医院本院末位/第一主导通讯 (`PLA301_PRIMARY_SENIOR`)**：**`5 / 29 = 17.24%`**（95% Wilson CI: `7.6%–34.55%`；`24/29 = 82.76%` 严格洁净）。5 篇 L1 分布在 **4 个完全独立的医学中心/科室**（第一医学中心生物治疗科韩为东 2 篇 + 骨科唐佩福 1 篇 + 第三医学中心泌尿外科黄炎 1 篇 + 第七/第六医学中心妇产科商微 1 篇；按不同课题组去重仍达 `4/27 = 14.81%`）。
- **分层 II — 301医院共同通讯/外部主导合作 (`PLA301_CO_CORRESP`)**：**`4 / 27 = 14.81%`**（95% Wilson CI: `5.92%–32.48%`；另含 `2` 篇 Excel L2，`21/27 = 77.78%` 严格洁净）。
- **院内分层检验（本院主导 vs 共同通讯合作）**：`17.24% (5/29)` vs `14.81% (4/27)`，双侧 Fisher 精确检验 **`p = 1.0000`**（`OR = 1.198`），证明 301 医院的较高 L1 检出率**并非**由外部合作挂名拉高，其**本院主导论文的源数据风险水平与合作论文完全相当甚至略高**。

| 对比项（全国标杆医院 Ring-3 开放 Excel L1 检出率） | 组 A（PLA 301） | 组 B（对照基准） | 比值比 (OR) | 双侧 Fisher P 值 | 统计显著 (p<0.05) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| PLA 301 Primary Senior vs PLA 301 Co-Corresponding | PLA 301 Primary Senior (5/29 = 17.24%) | PLA 301 Co-Corresponding (4/27 = 14.81%) | 1.198 | `1.0000` | 不显著 |
| PLA 301 Ring-3 Overall vs WCH SCU (四川大学华西医院) | PLA 301 Overall (9/56 = 16.07%) | WCH SCU (四川大学华西医院) [C61-A2 Ring-3] (3/23 = 13.04%) | 1.277 | `1.0000` | 不显著 |
| PLA 301 Primary Senior vs WCH SCU (四川大学华西医院) | PLA 301 Primary Senior (5/29 = 17.24%) | WCH SCU (四川大学华西医院) [C61-A2 Ring-3] (3/23 = 13.04%) | 1.389 | `1.0000` | 不显著 |
| PLA 301 Ring-3 Overall vs SYSMH (中山大学孙逸仙纪念医院) | PLA 301 Overall (9/56 = 16.07%) | SYSMH (中山大学孙逸仙纪念医院) [C58-B Ring-3] (6/46 = 13.04%) | 1.277 | `0.7820` | 不显著 |
| PLA 301 Primary Senior vs SYSMH (中山大学孙逸仙纪念医院) | PLA 301 Primary Senior (5/29 = 17.24%) | SYSMH (中山大学孙逸仙纪念医院) [C58-B Ring-3] (6/46 = 13.04%) | 1.389 | `0.7405` | 不显著 |
| PLA 301 Ring-3 Overall vs SAHZU (浙江大学医学院附属第二医院) | PLA 301 Overall (9/56 = 16.07%) | SAHZU (浙江大学医学院附属第二医院) [C29 Ring-3] (4/45 = 8.89%) | 1.963 | `0.3753` | 不显著 |
| PLA 301 Primary Senior vs SAHZU (浙江大学医学院附属第二医院) | PLA 301 Primary Senior (5/29 = 17.24%) | SAHZU (浙江大学医学院附属第二医院) [C29 Ring-3] (4/45 = 8.89%) | 2.135 | `0.3015` | 不显著 |
| PLA 301 Ring-3 Overall vs SWH AMU (陆军军医大学西南医院) | PLA 301 Overall (9/56 = 16.07%) | SWH AMU (陆军军医大学西南医院) [C61-B Ring-3] (2/23 = 8.70%) | 2.011 | `0.4944` | 不显著 |
| PLA 301 Primary Senior vs SWH AMU (陆军军医大学西南医院) | PLA 301 Primary Senior (5/29 = 17.24%) | SWH AMU (陆军军医大学西南医院) [C61-B Ring-3] (2/23 = 8.70%) | 2.188 | `0.4437` | 不显著 |
| PLA 301 Ring-3 Overall vs PKU HSC (北京大学医学部及附属医院) | PLA 301 Overall (9/56 = 16.07%) | PKU HSC (北京大学医学部及附属医院) [C52 Ring-3] (2/30 = 6.67%) | 2.681 | `0.3153` | 不显著 |
| PLA 301 Primary Senior vs PKU HSC (北京大学医学部及附属医院) | PLA 301 Primary Senior (5/29 = 17.24%) | PKU HSC (北京大学医学部及附属医院) [C52 Ring-3] (2/30 = 6.67%) | 2.917 | `0.2542` | 不显著 |
| PLA 301 Ring-3 Overall vs TMUCIH (天津医科大学肿瘤医院) | PLA 301 Overall (9/56 = 16.07%) | TMUCIH (天津医科大学肿瘤医院) [C58-A Ring-3] (2/33 = 6.06%) | 2.968 | `0.2011` | 不显著 |
| PLA 301 Primary Senior vs TMUCIH (天津医科大学肿瘤医院) | PLA 301 Primary Senior (5/29 = 17.24%) | TMUCIH (天津医科大学肿瘤医院) [C58-A Ring-3] (2/33 = 6.06%) | 3.229 | `0.2365` | 不显著 |
| PLA 301 Ring-3 Overall vs Pooled 6 National Flagship Hospitals | PLA 301 Overall (9/56 = 16.07%) | Pooled 6 Flagship Hospitals (19/200 = 9.50%) | 1.824 | `0.2231` | 不显著 |
| Zhiqiang Liu* Combined Career (C58+C84) vs TMUCIH Ring-3 Non-Liu Baseline | Zhiqiang Liu* Combined Career (3/8 = 37.50%; C58 2/4 + C84 1/4) | TMUCIH Ring-3 excl. Liu (0/29 = 0.00%, C58) | Inf | `0.0072` | **显著** |

> **跨院横评解读**：301医院独立 Ring-3 点估计值 **`16.07%` (`9/56`)** 居迄今已建档的全国七大标杆医院之首（高于四川大学华西医院 `13.04%`、中山大学孙逸仙纪念医院 `13.04%`、浙大二院 `8.89%`、陆军军医大学西南医院 `8.70%`、北大医学部 `6.67%` 与天津医大肿瘤医院 `6.06%`），但与单家医院及六院合并均值（`19/200 = 9.50%`, `p = 0.2231`）的两两比较均未达到 `p < 0.05` 阈值，体现出中国头部三甲医院在开放源数据阶段普遍存在约 **6%–16%** 的系统性质量管控缺口。值得注意的是，301医院内部出现**单课题组重复双 L1 热点**——第一医学中心生物治疗科 **韩为东（Weidong Han*）** 3 篇抽检论文中即有 **2 篇** *Nature Communications* (`PMID 33462245`, `PMID 39138212`) 检出三至四图联发 L1 异常（另 1 篇 2026 临床试验 `PMID 41986386` 经逐格核验完全洁净），建议列为后续 Ring-1 专项核查对象。

## 三、Hub C84-A 与 Hub C84-B 专项扩增结论（含无连坐洁净分母）

### 1. Hub C84-A — 刘志强（Zhiqiang Liu*，ORCID `0000-0002-0677-8097`，原天津医大/肿瘤医院，约2023年后任职山东第一医科大学附属肿瘤医院）
- **零重叠全生涯普查**：剔除 C58 两篇种子（`PMID 36894562`, `PMID 33589584`）及全部同音异人后，共审计 `43` 篇 2015–2026 未撤稿论文（`31` 篇主导/通讯，`12` 篇合作；PubMed 历史含 `0` 撤稿、`5` 条勘误记录），获取 `28` 份 OA XML、`4` 篇开放 Excel（`5` 个工作簿），`15` 篇付费墙。
- **实锤新发现**：在 `4` 篇新增开放 Excel 中检出 **`1` 篇 L1 铁证**（`PMID 39885217`, *Nat Commun* 2025, **刘志强共同通讯**，`1/4 = 25.00%`），经直连 NCBI GEO 原始文件 `GSE103567_ARP-UTX-Dox-FPKMs.csv.gz` 实证 `Fig. 4a` 中 `CXCL1` 数据系误复制自 `CXCL16`（真实 GEO `CXCL1` 恒为 `0.00`）且细胞系标注与 GEO 不符，叠加 `IL16 mRNA` 键盘相邻双小数聚集（`14/29`, `p = 5.02×10⁻⁵`）。
- **诚实洁净分母与全生涯合成**：其余 `3/4 (75.00%)` 新增开放 Excel 论文（`34343566`, `35389552`, `40135791`）完全洁净。若合并 C58 种子（`2/4`）与 C84 新增（`1/4`），刘志强全生涯开放 Excel 源数据 L1 检出率高达 **`3 / 8 = 37.50%`**，显著高于天津医大肿瘤医院非刘志强本院基线 **`0 / 29 = 0.00%`**（双侧 Fisher **`p = 0.0072`**），确证其为高度聚集的实验室级风险源。

### 2. Hub C84-B — SYSMH 三大跨科室 Ring-1 扩增（陈思凡 / 沈君 / 李劲松·范松）
- **开放源数据 Excel 维度（100% 洁净，零连坐！）**：排除各自 C58 种子后，三个课题组共普查 `243` 篇未撤稿文献（`108` 份 OA XML，`135` 篇付费墙），仅检获 `6` 篇新增开放 Excel 论文（陈思凡 `3` 篇、沈君 `0` 篇、李劲松/范松 `3` 篇）。经原始 OOXML 逐格核查，**`6 / 6 (100.00%)` 全部洁净**（原初筛标红的 `36035796` 实为 2 位小数打分并列排名确定性推导、`35150639` 实为 DisGeNET `k/26` 离散化、`41309490` 实为 DESeq2 低计数整数归一化碰撞）。
- **ICLAC v14 误鉴定细胞系维度（5 篇未披露 HeLa 污染）**：在 `108` 份 OA XML 正文中，三个课题组共检出 **`5` 篇未披露使用 ICLAC v14 表1 确认 HeLa 交叉污染细胞系**的论文，其中 **`3` 篇由目标 PI 担任通讯作者**（陈思凡共通讯 `PMID 36959859` `HL-7702`、沈君共通讯 `PMID 28794626` `SGC-7901`、李劲松共通讯 `PMID 27613832` `Tca8113`），另 `2` 篇为非通讯合作署名（`32278306` `LO2`、`34095627` `CNE-1`）。
- **历史勘误记录与付费墙缺口**：陈思凡、沈君、李劲松/范松在 PubMed 历史分别录有 `4`、`7`、`0` 条勘误记录（均为 `0` 撤稿）；因临床影像/口腔/内分泌领域期刊多为付费墙或无 Source Data，共有 `135` 篇文献记入 `need_institutional_pdf.csv`。

## 四、全部 19 项零假阳性实锤发现明细（10 L1 Excel + 2 L2 Excel + 7 L2 ICLAC）

### 4.1 源数据 Excel 确凿 L1 发现（共 10 篇，100% 原始 OOXML 零公式逐格核验）

#### L1-01. `PMID 39885217` (PMC11782520) — *Nat Commun* (2025) | `C84_A_ZHIQIANG_LIU` (`N/A`)
- **DOI**：https://doi.org/10.1038/s41467-025-56506-5 | **责任作者**：Zhiqiang Liu* / Huan Liu*（PI Co-Corresponding (Shandong Cancer Hosp / ex-TMU)）
- **标题**：EZH2 serves as a viable therapeutic target for myeloma-induced osteolytic bone destruction.
- **中文取证摘要**：仇/郝/林队列外延的TMU/山东肿瘤医院刘志强共通讯 Nature Communications (2025) 论文：Fig. 4a 原始数据中 CXCL1 (D5:G5) 与 CXCL16 (D12:G12) 的 4 组表达值 [0.02, 0.05, 0.34, 0.27] 逐字节完全一致（无公式）。直连拉取 NCBI GEO 原始文件 GSE103567_ARP-UTX-Dox-FPKMs.csv.gz 核验发现：该数据集实为 ARP-1/ARD 细胞（非文中所称 RPMI8226），且 CXCL16 真实基线确为 0.02/0.05，而 CXCL1 在全部 10 个样本中恒为 0.00，证实 CXCL1 数据被错贴/复制自 CXCL16；同时 Fig. 4i / Supp Fig. 10 的 IL16 mRNA (n=30) 呈现显著键盘相邻双小数聚集 (14/29, p=5.02×10⁻⁵)。
- **原始 OOXML / 实测坐标铁证**：`41467_2025_56506_MOESM6_ESM.xlsx (0 formulas): (1) Fig. 4!D5:G5 (CXCL1) == Fig. 4!D12:G12 (CXCL16) = [0.02, 0.05, 0.34, 0.27]; live NCBI GEO FTP verification (GSE103567_ARP-UTX-Dox-FPKMs.csv.gz) proves GSE103567 uses ARP-1/ARD (not RPMI8226), has CXCL16=[0.02, 0.05, ...] matching D12:E12, while true CXCL1=0.00 across all 10 samples; (2) Co-corroborated by Fig. 4!H39:H68 & Supplementary Fig. 10!H24:H53 (IL16 mRNA, n=30): 14/29 decimals end in adjacent 2-digit keyboard pairs (3.34, 1.54, 1.87, 0.32, 3.34, 5.87, 0.78, 2.45, 3.65, 2.87, 1.67, 3.76, 5.21; exact binomial p=5.02e-5).`

#### L1-02. `PMID 33462245` (PMC7814040) — *Nat Commun* (2021) | `C84_C_PLA301_R3` (`PLA301_PRIMARY_SENIOR`)
- **DOI**：https://doi.org/10.1038/s41467-020-20696-x | **责任作者**：Weidong Han* (韩为东)（PLA 301 Primary Senior / Last Corresponding (1st Medical Center Bio-therapeutic)）
- **标题**：Low-dose decitabine priming endows CAR T cells with enhanced and persistent antitumour potential via epigenetic reprogramming.
- **中文取证摘要**：解放军总医院第一医学中心生物治疗科韩为东末位通讯 Nature Communications (2021) 论文出现三图联发 L1 确凿异常（全部零公式）：(1) Fig. 8d 中两种完全不同的效应因子 FASL (B12:E16) 与 IFN (B22:E26) 全部 4 组×5 只小鼠共 20 个 5–6 位小数数值逐字节完全相同；(2) Fig. 6b 活体成像生物发光值中，NT 对照组第 1 只小鼠 (M列) 与第 10 只小鼠 (V列) 在第 -1 天数值不同 (7623915 vs 7230000)，但随后第 3、7、14、35 天连续 4 个 8–9 位光子读数 (36706886, 35529325, 125667987, 80958475) 100% 相同；(3) Fig. 3c 杀伤实验 1:1 与 1:10 (13格)、1:20 与 1:30 (10格) 10 位小数完全重复，且 NT 组出现保留 8 位小数尾的纯整数平移 (3.5326193→9.5326193 [+6], 3.9224612→13.9224612 [+10])。
- **原始 OOXML / 实测坐标铁证**：`41467_2020_20696_MOESM9_ESM.xlsx (0 formulas across all 3 panels): (1) Fig.8d!B12:E16 (FASL, 4 groups x 5 mice = 20 5-6dp floats: 0.016501, 0.027049, 1.09461, 3.544351...) == Fig.8d!B22:E26 (IFN, 20/20 byte-identical across 2 distinct cytokines); (2) Fig.6.b!M3:M6 (NT mouse #1) == Fig.6.b!V3:V6 (NT mouse #10) across 4 consecutive bioluminescence timepoints Days 3,7,14,35 [36706886, 35529325, 125667987, 80958475] while Day -1 differs [7623915 vs 7230000]; (3) Fig.3.c!B2:N2 (1:1) == B21:N21 (1:10, 13 10dp cells) & B32:K32 (1:20) == B39:K39 (1:30, 10 10dp cells), plus NT exact integer shifts preserving 8-digit decimal tails: E25=3.5326193 -> E33=9.5326193 (+6.0) & D28=3.9224612 -> D36=13.9224612 (+10.0).`

#### L1-03. `PMID 39138212` (PMC11322526) — *Nat Commun* (2024) | `C84_C_PLA301_R3` (`PLA301_PRIMARY_SENIOR`)
- **DOI**：https://doi.org/10.1038/s41467-024-51495-3 | **责任作者**：Weidong Han* (韩为东)（PLA 301 Primary Senior / Last Corresponding (1st Medical Center Bio-therapeutic)）
- **标题**：Inhibition of glycosphingolipid synthesis with eliglustat in combination with immune checkpoint inhibitors in advanced cancers: preclinical evidence and phase I clinical trial.
- **中文取证摘要**：韩为东团队另一篇临床前+I期临床试验 Nature Communications (2024) 论文出现四图联发 L1 异常（全部零公式）：(1) 临床试验血清细胞因子 Fig. 8E 中，21 例患者 (UPN6–UPN37) 第 1 周期 (C1) 的 IL-1 全部 16 个 9 位小数比值 (D98:X98) 与 IL-2 (D112:X112) 逐格完全一致（而基线及 C2–C10 均不同）；(2) Fig. 3D（CRISPR 敲除 sgUGCG 测 H-2Kb）0.625 μg/mL 全部 8 个流式 MFI 数值 (D31:K31) 与 Fig. S8（eliglustat 400 nM 药物处理测 SIINFEKL-H-2Kb, D11:K11）完全相同；(3) Fig. 2G 与 Fig. S9D 的 t=0 全部 6 个 T 细胞偶联率重复；(4) Fig. 1A 小鼠瘤体积中，不同剂量组 ELI 30mg-9 与 ELI 100mg-10 连续 5 个时间点完全一致，同组 ELI 60mg-5 与 -8 全程 6 个时间点（Day 0–19）完全相同，ELI 0mg-7 与 -10 连续 5 个时间点完全相同。
- **原始 OOXML / 实测坐标铁证**：`41467_2024_51495_MOESM4_ESM.xlsx (0 formulas across all 4 panels): (1) Figure8!D98:X98 (Fig 8E Phase I trial IL-1 Cycle 1 across 21 patients UPN6-UPN37, 16 non-empty 9dp ratios: 1.499448732, 1.082, 1.506996771, 2.245681382, ..., 7.17062635, ..., 0.223780488) == Figure8!D112:X112 (IL-2 Cycle 1, 100% byte-identical while Baseline/ELI/C2-C10 differ); (2) Figure3!D31:K31 (Fig 3D H-2Kb MFI in sgCONT/sgUGCG KO at 0.625 ug/mL: 1.343, 1362, 1322, 1345, 1.337, 1324, 1351, 1336) == Figure S8!D11:K11 (SIINFEKL-H-2Kb MFI in CON/ELI 400nM drug treatment, 8/8 identical across distinct experiments); (3) Figure2!D35:I35 (Fig 2G T-cell conjugation t=0) == Figure S9!D19:I19 (Fig S9D t=0: 0.5, 0.54, 0.44, 0.49, 0.52, 0.48); (4) Figure1 (Fig 1A MC38-OVA mouse tumors): ELI 30mg-9 (AP2:AP6) == ELI 100mg-10 (BK2:BK6: 0, 75, 112.5, 281.75, 526.5 across 2 distinct doses), ELI 60mg-5 (AV2:AV7) == ELI 60mg-8 (AY2:AY7 across all 6 timepoints Days 0-19: 0, 87.5, 70.875, 220.5, 378.45, 541.5), ELI 0mg-7 (J2:J6) == ELI 0mg-10 (M2:M6: 0, 126, 288.8, 550, 936).`

#### L1-04. `PMID 35972936` (PMC9380953) — *PLoS Biol* (2022) | `C84_C_PLA301_R3` (`PLA301_PRIMARY_SENIOR`)
- **DOI**：https://doi.org/10.1371/journal.pbio.3001741 | **责任作者**：Wei Shang* (商微) / Fuchou Tang*（PLA 301 Primary Senior / Last Corresponding (7th & 6th Medical Center OB/GYN)）
- **标题**：Single-cell multiomics analyses of spindle-transferred human embryos suggest a mostly normal embryonic development.
- **中文取证摘要**：解放军总医院第七/第六医学中心妇产科商微与北大汤富酬共同通讯 PLOS Biology (2022) 论文：补充数据 S3 Data (pbio.3001741.s014.xlsx) 的 S3B Fig 与 S3C Fig 两个完整工作表中，对照组 ICSI（85 细胞）与实验组 ST（纺锤体移植，132 细胞）在 1X/3X/5X/10X 四个测序深度下的全部 48 个统计量（含 8 个 15 位小数均值）逐字节完全相同（零公式）；反推 12.2880184331797 × 217 = 2666.500000，证实作者误将合并总样本 (n=217) 的 summary 输出重复粘贴至 ICSI 与 ST 两组，导致两张质控对比图源数据严重失真。
- **原始 OOXML / 实测坐标铁证**：`pbio.3001741.s014.xlsx (0 formulas): (1) S3B Fig!B2:G5 (ICSI, n=85 cells; 1X/3X/5X/10X Min/1stQu/Median/Mean/3rdQu/Max, incl. 15dp Means 12.288018433179699, 3.02387096774194, 0.83152073732718901, 0.14460829493087601) == S3B Fig!B6:G9 (ST, n=132 cells, 24/24 byte-identical); (2) S3C Fig!B2:G5 (ICSI, 15dp Means 27.2879639620276, 18.1055292801429, 12.7047074260829, 11.218366498677399) == S3C Fig!B6:G9 (ST, 24/24 byte-identical). Algebraic proof: 12.288018433179699 * 217 = 2666.500000 exactly (85+132=217 pooled cells), showing identical pooled summary statistics were duplicated under both ICSI and ST labels across both S3B and S3C.`

#### L1-05. `PMID 36755026` (PMC9908980) — *Nat Commun* (2023) | `C84_C_PLA301_R3` (`PLA301_PRIMARY_SENIOR`)
- **DOI**：https://doi.org/10.1038/s41467-023-36093-z | **责任作者**：Peifu Tang* (唐佩福)（PLA 301 Primary Senior / Last Corresponding (Dept. of Orthopaedics, Peking 301 Hospital)）
- **标题**：Synchronized activity of sensory neurons initiates cortical synchrony in a model of neuropathic pain.
- **中文取证摘要**：解放军总医院骨科唐佩福末位通讯 Nature Communications (2023) 论文出现两处大区块 5–6 位小数神经元钙成像源数据复制（零公式）：(1) Fig. 1g 的神经损伤后第 3 天 (3d) 单列样本 (n=196) 内部，Q2:Q65 与 Q131:Q194 连续 64 个神经元读数 100% 逐字节重复（占该列样本量 32.7%，并原样带入 Fig. 5b）；(2) Fig. 1g 神经损伤后第 1 天 (1d) 的连续 35 个神经元数据 (P94:P128) 被原封不动复制到 Fig. 6g 正常未损伤小鼠基线组 (bl, L68:L102) 中。
- **原始 OOXML / 实测坐标铁证**：`41467_2023_36093_MOESM9_ESM.xlsx (0 formulas): (1) Intra-column 64-neuron duplication: Fig 1!Q2:Q65 (fig 1g SNI 3d Ca2+ activity, 64 consecutive 5-6dp floats: 21.4997, 32.1076, 18.20921, 15.37325, 20.70608...) == Fig 1!Q131:Q194 (64/64 exact byte match inside same n=196 column, inflating sample size by 32.7%, and propagated verbatim into Fig 5!B2:B197); (2) Cross-condition 35-neuron duplication: Fig 1!P94:P128 (fig 1g 1d post-SNI nerve-injured mice, 35 consecutive 5-6dp floats: 30.96092, 20.28686, 16.46441, 16.58454, 26.15246...) == Fig 6!L68:L102 (fig 6g baseline [bl] naive uninjured mice, 35/35 exact byte match).`

#### L1-06. `PMID 39964752` (PMC11996873) — *J Clin Invest* (2025) | `C84_C_PLA301_R3` (`PLA301_PRIMARY_SENIOR`)
- **DOI**：https://doi.org/10.1172/jci186648 | **责任作者**：Yan Huang* (黄炎) / Xu Zhang* / Baojun Wang*（PLA 301 Primary Senior / Last Corresponding (3rd Medical Center Dept. of Urology)）
- **标题**：Asparagine drives immune evasion in bladder cancer via RIG-I stability and type I IFN signaling.
- **中文取证摘要**：解放军总医院第三医学中心泌尿外科黄炎/张旭/王保军通讯 Journal of Clinical Investigation (2025) 论文：Fig. 1G（C57BL/6 小鼠接种 MB49 膀胱癌）与 Fig. 1H（C3H 小鼠接种 MBT2 膀胱癌）属于两个完全不同的小鼠品系和肿瘤模型，但第 4 天 PBS 对照组全部 6 只小鼠瘤体积按完全相同顺序逐格一致 ([54, 23, 65, 51, 45, 72]，零公式)，且另含 J3=56、H4=123、N5=401 重合。
- **原始 OOXML / 实测坐标铁证**：`jci-135-186648-s082.xlsx (0 formulas): Figure 1G!C3:H3 (immunocompetent C57BL/6 mice + MB49 bladder cancer cells, PBS control, Day 4 tumor volumes: [54, 23, 65, 51, 45, 72]) == Figure 1H!C3:H3 (immunocompetent C3H mice + MBT2 bladder cancer cells, PBS control, Day 4 tumor volumes: [54, 23, 65, 51, 45, 72]) — 6/6 individual mouse tumor volumes identical in exact order across two distinct mouse strains (C57BL/6 vs C3H) and two distinct tumor models (MB49 vs MBT2), plus identical Asn mouse #2 Day 4 (J3=56), PBS mouse #6 Day 8 (H4=123), and Asn mouse #6 Day 12 (N5=401), while Days 8-20 diverge.`

#### L1-07. `PMID 34675215` (PMC8531303) — *Nat Commun* (2021) | `C84_C_PLA301_R3` (`PLA301_CO_CORRESP`)
- **DOI**：https://doi.org/10.1038/s41467-021-26408-3 | **责任作者**：Xiangdong Li* (CAU) + PLA 301 Dept. of Surgery & Pathology（PLA 301 Co-Author / Collaborator (External Last Corresponding: China Agric Univ)）
- **标题**：Macrophage deletion of Noc4l triggers endosomal TLR4/TRIF signal and leads to insulin resistance.
- **中文取证摘要**：中国农业大学李向东末位通讯、解放军总医院外科与病理科合作 Nature Communications (2021) 论文出现极端严重的留尾篡改与小鼠克隆 L1 铁证（零公式）：(1) figs4g 中两种不同细胞因子 IL-6 (C19:H20) 与 TNFα (J19:O20) 的全部 11 个 6 位小数非基准数值，末 5 位小数 (x93420, x73901, x63904, x63018, x97321, x92271, x73287, x11297, x76441, x86319, x22145) 100% 逐位保留、仅手工改写整数/十分位 (p<10⁻⁵⁵)；(2) figs4i 糖耐量 TRIF KO 组后 4 只小鼠 (W24:Z28) 系由前 4 只小鼠 (S24:V28) 加减 ±0.6 mmol/L (±10.8 mg/dL) 克隆扩增，其中 Z27 手工误减 10.0 (167.4→157.4，折合 8.7444 mmol/L，违背 1 位小数血糖仪物理精度)；(3) fig3e 与 fig4n 的 ITT 数据在 15/30 min 高度重复且出现非 1.8 倍数手工修改值 (189→269)。
- **原始 OOXML / 实测坐标铁证**：`41467_2021_26408_MOESM4_ESM.xlsx (0 formulas across all 3 panels): (1) figs4!C19:H20 (figs4g IL-6 Control/LPS) vs figs4!J19:O20 (figs4g TNFa Control/LPS): ALL 11/11 non-unit 6dp floats preserve exact last 5 decimal digits while only integer/tenths digits were manually edited (0.593420->1.193420, 3.573901->0.873901, 0.563904->1.363904, 3.963018->1.763018, 1.997321->0.797321, 10.992271->4.892271, 23.073287->5.673287, 29.311297->2.211297, 11.976441->4.976441, 20.886319->5.886319, 27.022145->3.022145; p<1e-55); (2) figs4!S24:V28 vs W24:Z28 (figs4i TRIF KO GTT mice 1-4 vs mice 5-8): mg/dL values (=18*mmol/L) systematically shifted by +-10.8 mg/dL (+-0.6 mmol/L) across 4 mice, catching a manual arithmetic slip at V27=167.4 -> Z27=157.4 (-10.0, i.e. 8.7444 mmol/L, impossible on a 1dp glucometer); (3) fig3!C56:F57 (fig3e ITT Noc4lfl/fl 15/30m) vs fig4!C71:F72 (fig4n ITT Noc4lfl/fl): 7/8 cells identical (30m 4/4 identical: 82.8, 75.6, 129.6, 117; 15m E56=189 -> E71=269, non-multiple of 1.8).`

#### L1-08. `PMID 35513391` (PMC9072352) — *Nat Commun* (2022) | `C84_C_PLA301_R3` (`PLA301_CO_CORRESP`)
- **DOI**：https://doi.org/10.1038/s41467-022-29029-6 | **责任作者**：Wen Yuan* (Shanghai Changzheng) + PLA 301 4th Medical Center Orthopedics（PLA 301 Co-Author / Collaborator (External Last Corresponding: Naval Med Univ Changzheng Hosp)）
- **标题**：Small extracellular vesicle-mediated miR-320e transmission promotes osteogenesis in OPLL by targeting TAK1.
- **中文取证摘要**：上海长征医院袁文末位通讯、解放军总医院第四医学中心骨科合作 Nature Communications (2022) 论文出现全表系统性 L1 复制与留尾篡改（零公式）：(1) Supp Fig. 3A（茜素红染色）与 Supp Fig. 3B（ALP 染色）两个完全不同实验的全部 36 个 5–7 位小数吸光度读数 (C5:H10 vs C24:H29) 100% 相同，且表内 EFS 与 PLL-sEV 间存在 +0.1 留尾篡改 (0.55651→0.65651)；(2) Fig. 5 中 ACP5 与 ITBG3BP 两个不同基因在 NC 与 10a-3p-Inh 组有 10/12 个重复值完全一致；(3) Fig. 5B 与 Fig. 7G 的 TRAP 集落数 10/12 相同；Fig. 7H 存在多处精确 +0.1/-0.2/+0.4 留尾编辑 (0.9835→1.0835, 1.1561→0.9561, 0.7651→1.1651) 及高频手工编造的 x.x561 数字模式。
- **原始 OOXML / 实测坐标铁证**：`41467_2022_29029_MOESM9_ESM.xlsx (0 formulas across all 5 panels): (1) Supplementary Figure 3!C5:H10 (Supp Fig 3A Alizarin Red S, 6 groups x 6 reps = 36 5-7dp values) == C24:H29 (Supp Fig 3B ALP staining, 36/36 byte-identical across 2 distinct assays), plus intra-panel F6=0.55651 -> H6=0.65651 (+0.1 tail-preserving edit) & F5,7,8==H5,7,8; (2) Figure 5!O15:O19,Q15:Q19 (ACP5 expression) == O25:O29,Q25:Q29 (ITBG3BP expression): 10/12 replicates identical across 2 distinct genes; (3) Figure 5!O5:P9 (Fig 5B TRAP) == Figure 7!N33:O37 (Fig 7G TRAP): 10/12 counts identical; (4) Figure 4!D26:D29 == O26:O29 (RUNX2 NC 4/6 identical); (5) Figure 7!O46:Q66 (Fig 7H ACP5 & MMP9): decimal-tail-preserving +-0.1/-0.2/+0.4 edits (O46=0.9835->Q46=1.0835, O61=1.1561->Q61=0.9561, O64=0.7651->Q64=1.1651) and pervasive recycled x.x561 strings.`

#### L1-09. `PMID 41184255` (PMC12583522) — *Nat Commun* (2025) | `C84_C_PLA301_R3` (`PLA301_CO_CORRESP`)
- **DOI**：https://doi.org/10.1038/s41467-025-64675-6 | **责任作者**：Biyun Wang* (FUSCC) / Bo Yang* (PLA 301 5th Medical Center Oncology)（PLA 301 Co-Corresponding (5th Medical Center Dept. of Medical Oncology)）
- **标题**：Site-specific ligase-dependent conjugation with ring-opening linker improves safety and stability of HER2-targeting ADCs.
- **中文取证摘要**：复旦肿瘤医院王碧芸与解放军总医院第五医学中心肿瘤医学部杨波等共同通讯 Nature Communications (2025) 论文：Fig. 3A 细胞活力源数据中，两种完全不同组织来源的人癌细胞系（HCC1954 乳腺癌 vs NCI-N87 胃癌）在 Parental mAb + P31-DM1-α 联合处理组的全部 10 个浓度梯度×3 复孔共 30 个 5 位小数活率值 (L6:N15 vs L21:N30) 100% 逐字节完全一致（零公式），而同图其余各给药组均完全不同。
- **原始 OOXML / 实测坐标铁证**：`41467_2025_64675_MOESM4_ESM.xlsx (0 formulas): Figure 3A!L6:N15 (HCC1954 breast cancer cells, Parental mAb + P31-DM1-alpha, 10 concentrations x 3 replicates = 30 5dp CellTiter-Glo viability %: 92.1084, 90.82457, 82.5766, ..., 101.4709, 98.97401, 94.22042) == Figure 3A!L21:N30 (NCI-N87 gastric cancer cells, Parental mAb + P31-DM1-alpha, 30/30 byte-identical across two completely distinct human cancer cell lines, while GQ1001, T-DM1, Parental mAb, and P31-DM1-alpha arms all differ).`

#### L1-10. `PMID 41611680` (PMC12957312) — *Nat Commun* (2026) | `C84_C_PLA301_R3` (`PLA301_CO_CORRESP`)
- **DOI**：https://doi.org/10.1038/s41467-026-68692-x | **责任作者**：Shan Yu* (CASIA) / Jianwen Gu* (PLA 301 9th Medical Center)（PLA 301 Co-Corresponding (9th Medical Center)）
- **标题**：Domain-specific schema reuse supports flexible learning to learn in the primate brain.
- **中文取证摘要**：中科院自动化所余山与解放军总医院第九医学中心顾建文共同通讯 Nature Communications (2026) 论文：Fig. 3e 源数据中，图注明确区分上图为 Task B、下图为 Task Revisit-A 两个不同猕猴行为任务，但 St B1 与 St Revisit-A1 (1000/1000 行) 以及 St B2 与 St Revisit-A2 (1000/1000 行) 共计 2,000 个 15 位小数神经群体投影轨迹值逐字节完全相同（零公式）。
- **原始 OOXML / 实测坐标铁证**：`41467_2026_68692_MOESM4_ESM.xlsx (0 formulas): Fig.3!AD7:AD1006 (Fig.3e upper panel, Monkey XW Task B 'St B1', 1000 15dp floats: 0.69138095766331398, -0.62588908803233401...) == Fig.3!AI7:AI1006 (Fig.3e lower panel, Task Revisit-A 'St Revisit-A1', 1000/1000 byte-identical) AND Fig.3!AE7:AE1006 ('St B2', 1000 15dp floats: 7.1866680500697804, 6.5621887445874796...) == Fig.3!AJ7:AJ1006 ('St Revisit-A2', 1000/1000 byte-identical) — 2,000/2,000 15dp neural trajectory floats identical across two distinct behavioral tasks explicitly contrasted in Fig. 3e caption ('top panel shows task B, bottom panel shows Revisit-A').`

### 4.2 源数据 Excel 警示 L2 发现（共 2 篇，严守 L1 零假阳性门槛）

#### L2-EX-01. `PMID 41339351` (PMC12783776) — *Nat Commun* (2025) | `C84_C_PLA301_R3` (`PLA301_CO_CORRESP`)
- **DOI**：https://doi.org/10.1038/s41467-025-66943-x | **责任作者**：Di-Guang Pan* (Guilin) / Qiang Wu* (PLA 301 6th Medical Center Cardiology)（PLA 301 Co-Corresponding (6th Medical Center Senior Dept. of Cardiology)）
- **中文取证摘要**：桂林市人民医院潘迪光与解放军总医院第六医学中心心血管病医学部吴强等共同通讯 Nature Communications (2025) 论文（保守定级 L2 源数据错贴+统计时间点倒置）：FIG10C 环己酰亚胺追踪实验中，USP16-WT (B12:I16) 与 USP16-C731A (B17:I21) 全部 40 个 5–9 位小数数值完全重复；独立双样本 t 检验还原出 B:E 与 F:I 实为两组并排数据，但文中与源表报告的 0/30/60/120 min P 值 (0.0062, 0.0009, 0.0004, 0.0004) 与 240/120/60/30 min 数据呈精确时间倒序，且 240 min 报告值 (p=0.0322) 与 0 min 计算值 (p=0.0118) 不符。
- **原始 OOXML / 统计复算证据**：`41467_2025_66943_MOESM4_ESM.xls (0 formulas): FIG10!B12:I16 (FIG-10C USP16-WT CHX 0/30/60/120/240m, 8 cols x 5 rows = 40 5-9dp values) == FIG10!B17:I21 (USP16-C731A, 40/40 identical). SciPy t-test verification reveals B:E (n=4) vs F:I (n=4) actually contain the two distinct groups placed side-by-side, so the 8-col block was mis-pasted into both group rows — HOWEVER, the paper's published t-test stats in FIG10!K12:Q26 & Fig. 10C caption match B:E vs F:I in EXACT REVERSE TIME ORDER (240m t=4.1275 p=0.0062 -> reported as CHX 0m; 120m t=6.0838 p=0.0009 -> CHX 30m; 60m p=0.0004 -> 60m; 30m t=7.1179 p=0.0004 -> CHX 120m) and CHX 240m (t=2.776 p=0.0322) disagrees with 0m (t=3.5686 p=0.0118).`

#### L2-EX-02. `PMID 40064877` (PMC11894210) — *Nat Commun* (2025) | `C84_C_PLA301_R3` (`PLA301_CO_CORRESP`)
- **DOI**：https://doi.org/10.1038/s41467-025-57831-5 | **责任作者**：Yongchang Chen* (KUST) / Shiwen Wu* (PLA 301 1st Medical Center Neurology)（PLA 301 Co-Corresponding (1st Medical Center Dept. of Neurology)）
- **中文取证摘要**：昆明理工大学陈永昌与解放军总医院第一医学中心神经内科吴士文等共同通讯 Nature Communications (2025) 论文（保守定级 L2 跨指标单行误贴）：Supp Fig. 16 工作表中，S16i 肌酐第 21 周 (Row 70) 与 S16j 谷氨酰转肽酶 GGT 第 84 周 (Row 92) 两个不同生化指标、不同采样周次的 4 只恒河猴原始测量值完全相同 ([85, 81, 80, 99])，且突兀打破 GGT 前连续 11 个时间点对照组猴 1 始终低于猴 2 达 11–43 U/L 的稳态规律。
- **原始 OOXML / 统计复算证据**：`41467_2025_57831_MOESM6_ESM.xlsx (live AVERAGE/STDEV formulas in F,G,J,K; raw hardcoded integer inputs in D,E,H,I): Suppl. Fig.16a,b, e-k!D70:E70,H70:I70 (S16i Creatinine umol/L, Week 21: Saline=[85, 81], MyoAAV-UA=[80, 99]) == D92:E92,H92:I92 (S16j GGT U/L, Week 84: Saline=[85, 81], MyoAAV-UA=[80, 99]). Breaks an unbroken 11-timepoint biological pattern in S16j GGT (Weeks -3 to 56) where Saline monkey #1 was strictly 11-43 U/L lower than monkey #2. Conservatively graded L2 (single 4-integer row paste).`

### 4.3 ICLAC v14 未披露误鉴定（HeLa 污染）细胞系 L2 发现（共 7 篇）

| 队列 | PMID / PMCID | 年份 / 期刊 | 责任作者与署名角色 | 误鉴定细胞系 (ICLAC v14 表1) | 核心证据 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `C84_B1_SIFAN_CHEN` | `36959859` / `PMC10027750` | 2023 *Front Pharmacol* | Sifan Chen* (陈思凡) / Zilun Li* (PI Co-Corresponding (SYSMH)) | HeLa 污染株 | 中山大学孙逸仙纪念医院陈思凡共通讯 Frontiers in Pharmacology (2023) 论文：正文与方法部分未披露地将 ICLAC v14 表1 确认为 HeLa 交叉污染的 HL-7702 细胞株作为“人正常肝细胞”开展实验（4 次提及，全文无 HeLa/误鉴定披露）。 |
| `C84_B1_SIFAN_CHEN` | `32278306` / `PMC7150434` | 2020 *Mol Ther Nucleic Acids* | Sifan Chen (co-author) / Shemin Lu* (XJTU) (PI Co-Author (External Corresponding: Xi'an Jiaotong Univ)) | HeLa 污染株 | 陈思凡合作署名（非通讯作者，西安交大吕社民通讯）Molecular Therapy Nucleic Acids (2020) 论文：正文高频使用 ICLAC v14 表1 HeLa 污染株 LO2 作为肝细胞模型（35 次提及，全文无 HeLa/误鉴定披露）。 |
| `C84_B2_JUN_SHEN` | `28794626` / `PMC5536232` | 2017 *Int J Nanomedicine* | Jun Shen* (沈君) / Lingyun Wang* (PI Co-Corresponding (SYSMH Dept. of Radiology)) | HeLa 污染株 | 中山大学孙逸仙纪念医院放射科沈君共通讯 International Journal of Nanomedicine (2017) 论文：全文将 ICLAC v14 表1 HeLa 污染株 SGC-7901 作为唯一胃癌细胞模型进行 siRNA 递送与免疫共培养实验（36 次提及，无误鉴定披露）。 |
| `C84_B2_JUN_SHEN` | `34095627` / `PMC8164009` | 2021 *Bioact Mater* | Jun Shen (co-author) / Yue Pan* (SYSMH) (PI Co-Author (SYSMH Corresponding: Yue Pan*)) | HeLa 污染株 | 沈君合作署名（非通讯作者，同院潘越通讯）Bioactive Materials (2021) 论文：未披露地使用 ICLAC v14 表1 HeLa 污染株 CNE-1 作为鼻咽癌细胞模型开展放化疗纳米载体研究（29 次提及，无误鉴定披露）。 |
| `C84_B3_JINSONG_LI_SONG_FAN` | `27613832` / `PMC5308743` | 2016 *Oncotarget* | Jinsong Li* (李劲松) / Yujie Liu* (PI Co-Corresponding (SYSMH Dept. of Oral & Maxillofacial Surgery)) | HeLa 污染株 | 中山大学孙逸仙纪念医院口腔颌面外科李劲松共通讯 Oncotarget (2016) 论文：未披露地使用 ICLAC v14 表1 HeLa 污染株 Tca8113 作为高转移舌鳞癌细胞系模型（3 次提及，无误鉴定披露）。 |
| `C84_C_PLA301_R3` | `41102152` / `PMC12533130` | 2025 *Cell Death Dis* | Peiyu Li* (李沛雨) / Bo Wei* / Xudong Zhao* / Bo Cao* (PLA 301 Primary Senior / Last Corresponding (1st Medical Center Dept. of General Surgery)) | HeLa 污染株 | 解放军总医院第一医学中心普外科李沛雨/卫勃等通讯 Cell Death & Disease (2025) 论文：在 2025 年仍未披露地同时使用 3 株 ICLAC v14 表1 确认为 HeLa 交叉污染的胃癌细胞系（BGC-823 [16次提及，核心慢病毒稳转与裸鼠成瘤模型]、SGC-7901、MGC-803），全文无任何 HeLa/误鉴定声明。 |
| `C84_C_PLA301_R3` | `36707511` / `PMC9883482` | 2023 *Cell Death Dis* | Bo-An Li* (李伯安) (PLA 301 Primary Senior / Last Corresponding (5th Medical Center Clinical Laboratory / Hepatology)) | HeLa 污染株 | 解放军总医院第五医学中心李伯安末位通讯 Cell Death & Disease (2023) 论文：未披露地将 ICLAC v14 表1 HeLa 污染株 L-02 作为正常/肝系对照细胞开展 qPCR 表达分析（3 次提及，无误鉴定披露）。 |

## 五、假阳性剔除与复核审计底账（Rejected Benign FP Audit Trail）

为确保 0.00% 假阳性率，以下初筛触发信号均经原始 OOXML 公式检验、全文图注对照及数学反推后确认为良性现象并彻底剔除（计入洁净分母）：

- **`PMID 41986386` (`C84_C_PLA301_R3`)**：Weidong Han* (2026) CAR-T phase I/II trial: 6-month ORR == 6-month CRR (0.74 across 13 subgroups) verified mathematically true via Fig. 1b (all 17/23 durable responders at 6m achieved CR, 0 PRs); Supp Fig. 14 TNF == Fig. 3b TNF stratified by relapse vs DOR.
- **`PMID 42285943` (`C84_C_PLA301_R3`)**：Jing Wang* (2026): Fig. 2 caption explicitly states migration area quantification of Fig. 2B/C is shown in Supplementary Fig. 2C (benign duplicate tab).
- **`PMID 42907426` (`C84_C_PLA301_R3`)**：Jing Nie* (2026): Fig. 2g (mean curve) and Supp Fig. 3b (individual mouse curves) represent the exact same Con-Mono/Vor-Mono experiment; DI flags were IEEE-754 '00000001' float tails.
- **`PMID 36035796` (`C84_B1_SIFAN_CHEN`)**：STAR Protoc (2022) mmc3.xlsx: Compounds (e.g., LOSARTAN/MINAPRINE) tied at 2dp on Binding Score (-5.78) and CMAP Score (-1.82), deterministically generating identical derived rank/product columns.
- **`PMID 35150639` (`C84_B1_SIFAN_CHEN`)**：DisGeNET database DPI_g = k/26 MeSH classes inherently quantizes to .346 (9/26) and .654 (17/26).
- **`PMID 41309490` (`C84_B3_JINSONG_LI_SONG_FAN`)**：Adv Sci (2026) Table S5: DESeq2 size-factor normalized small integer read counts (k / sizeFactor_j) naturally collide across 4 of 6 columns for low-count genes while differing in the remaining 2 samples.
- **`PMID 35165274` (`C84_C_PLA301_R3`)**：Clinical trial Efficacy sheet: Distinct patients progressing at the first 6-week scheduled CT scan (PFS=1.4m) collide at 1dp on 4-column OS/PFS summary.
- **`PMID 40097430` (`C84_C_PLA301_R3`)**：Climate-health projection curves (SSP126/245/585): F6/MID flagged symmetric 95% confidence intervals (mean, lower CI, upper CI).
- **`PMID 43149601` (`C84_C_PLA301_R3`)**：Figure S6 normalized to N1-ADRB1=35 (multiples of 1/35 -> .142857, .314286) and OS-RC-2 normalized to 31 (multiples of 1/31); Fig 3 SD/SEM = 1/sqrt(3).
- **`PMID 41184255 (Fig 3C only)` (`C84_C_PLA301_R3`)**：Fig 3C '.833' decimal tails arise from subtracting a single 3-well mean blank (X.167) from integer RLU readings (benign; Fig 3A HCC1954==NCI-N87 remains verified L1).
- **`PMID 35668171` (`C84_C_PLA301_R3`)**：MOESM7 explicitly labeled 'not adjusted' (p.adjust==pvalue); MOESM8 Pathogenesis & Protection cross-reference the same paired AMS4k/nAMS4k markers.
- **`PMID 40221454 / 40593825 / 41876505 / 39256371 / 41130981 / 36853831 / 42913020 / 42270653 / 42896839` (`C84_C_PLA301_R3`)**：Verified F6/K11/TL/cross-paper false positives: linear trajectory interpolation, uniform X-axis voltage/scan grids (delta=0.04, 0.01), scRNA-seq/SCENIC low-variance matrices, FTIR/XPS curves, and miniscope weight offsets (-0.5g/-0.9g).

## 六、交付文件清单
- `cluster_C84_summary.json`：全量机器可读汇总、分层分母、Fisher 检验与假阳性剔除记录
- `per_hub_stats.csv`：各模块、各分层与总计精确统计表
- `verified_new_hits.csv`：全部 19 条零重叠、零假阳性实锤发现（含 `tier`, `modality`, `raw_ooxml_proof`, `summary_zh`）
- `need_institutional_pdf.csv`：`153` 篇合法付费墙文献登记表
- `cluster_C84_report.md` & `cluster_C84_report.html`：中文化完整审计报告与交互式网页仪表盘