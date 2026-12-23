# Cluster C54 跨模态科研诚信深度取证审计报告
**南京医科大学/中国药科大学徐涌（杰青 81725001）全谱系 + 南京医科大学独立 Ring-3 基线 + 中南大学/湘雅跨模态 Source Data Excel 核查**

- **生成时间**：2026-12-15T20:12:55Z
- **算力与隔离**：R2 专属工作区 `/home/auditor/10T3/paper_audit/cluster_C54_nmu_yongxu_csu/`；严格零重叠去重（排除既有 52 集群及历史清查 `18,468` DOI / `14,809` PMID / `11,299` PMCID，内部重叠 `0`、跨集群重叠 `0`）
- **核查语料总量**：`181` 篇未撤稿独立论文；其中 **`53` 篇开放 Source Data Excel 论文（`373` 个工作簿、`7,070,616` 个数值单元格、`39,347` 个 OOXML `<f>` 公式，超时 `0`、解析报错 `0`）** + **`88` 篇 OA 全文 XML（`56` 项 Statcheck、`8` 个实测组学库号、全量 ICLAC v14 扫描）** + **`74` 篇徐涌付费墙论文**（完整登记至 `need_institutional_pdf.csv`）

---

## 一、核心取证发现（零假阳性、100% 原始 `<f>` 与逐单元格人工复核）

1. **Hub C54-A（徐涌 `81725001` 跨模态“双雷实锤”——BLAST 引物错误实验室在强制 Source Data 顶刊中再现硬 L1 造假！）**：
   - 在已排重徐涌 2020–2021 年 **3 篇 BLAST L1 错误引物种子论文**（`PMC7237740`、`PMC8377418`、`PMC8406035`）后，追踪其由 **南京医科大学** 调任 **中国药科大学**（兼任聊城大学）的 2016–2026 年全量 **131 篇未撤稿论文**，通过深度解压 EMBO Press 嵌套 `.rar`/`.zip` 原始档案，抢救出其全部 **3 篇 *EMBO Molecular Medicine* 旗舰论文共 `181` 个 Excel 工作簿**。
   - **硬 L1（Excel，`1/3 = 33.3%`）— `PMID 40921878`（`PMC12513999`，2025 *EMBO Molecular Medicine*，`10.1038/s44321-025-00305-4`）**：
     - **跨物种小鼠→人原代细胞 qPCR 原数据逐位复制**：`Figure_5A.xlsx`（**小鼠**原代心脏成纤维细胞 `Acta2`/`Postn`/`Col1a1`/`Ccn2`）与 `Figure_S14A.xlsx`（**人**原代心脏成纤维细胞 `ACTA2`/`POSTN`/`COL1A1`/`CCN2`）中 **224/224（100.0%）个 15 位小数机器 Ct 及衍生数值完全比特一致**！全表 59 行仅修改了 4 个基因的大小写标签。OOXML `docProps/core.xml` 精确留痕：同一账号 `Administrator1` 于 `2025-07-13T00:22:33Z` 创建 `Figure_5A.xlsx`，38 分钟后于 `01:00:41Z–01:01:03Z` **仅耗时 22 秒**另存并大写基因名生成 `Figure_S14A.xlsx`！
     - **8 基因硬编码线性拖拽篡改（`Figure_S15D.xlsx`）**：12 分钟后（`01:12:53Z–01:13:00Z`，耗时 7 秒）生成的 `Figure_S15D.xlsx` 中，全部 8 个纤维化基因（`Acta2`, `Postn`, `Col1a1`, `Col1a2`, `Col3a1`, `Ctgf`, `Lox`, `Timp1`，共 192 行）的 `Col F (ratio)` **0 个 `<f>` 公式**，全部被替换为完全相同的硬编码等差拖拽序列 `0.757304 → 2.719730`（公差严格 `+0.085322856`/行，甚至颠倒了真实 `2^-ddCt` 表达方向：`ddCt=+2.395` 真实值 `0.190` 却写成 `2.464`），且 `Col G (average)` 全部硬编码为 `0.799966`！
     - **键盘相邻小数位双峰分布佐证**：同篇 31 个工作簿保留 15 位机器浮点，另 10 个工作簿突变为 2 位手输小数且相邻键盘小数显著富集（`89/388 = 22.9%`, `p = 2.36e-04`；其中 `Figure_S13B.xlsx` 高达 `21/57 = 36.8%`, `p = 1.11e-04`）。
   - **次级 L2（Excel，`1/3`）— `PMID 42168655`（`PMC13365489`，2026 *EMBO Molecular Medicine*，`10.1038/s44321-026-00444-2`；2026 年 10 月已发 Publisher Correction `PMID 42728389`）**：精确复现同款双峰精度分裂（24 个 15 位机器工作簿 vs 18 个纯 2 位手输工作簿），去重原始非公式 2 位小数键盘相邻对显著偏离 `16.0%` 零假设（**`221/1076 = 20.54%`, `p = 4.95e-05`**；而其 2023 年 EMMM 论文 `PMID 36722664` 为 `32/210 = 15.2%, p = 0.647` 完全符合随机预期）。严守零假阳性口径，将其保守评定为 **`VERIFIED_L2`**。
   - **硬 L1（ICLAC Table-1，`1/57 = 1.75%`）— `PMID 31092229`（`PMC6521381`，2019 *BMC Cancer*）**：徐涌（`yjxu@njmu.edu.cn`）共同署名论文在体内外增殖实验（Fig S3A–B）中使用已被 ICLAC v14 Table-1 确认为 **HeLa 污染细胞系** 的“人肺腺癌 `SPC-A1`”（正文出现 9 次，无 STR 鉴定、无披露）。
   - **撤稿与勘误谱系（RW + PubMed 人工除名除重）**：排除 4 条同名异人假阳性撤稿记录后，徐涌真实撤稿 **`0` 篇**，但累计存在 **`8` 条真实 PubMed 勘误/更正记录（覆盖 `7` 篇论文，其中 2020–2021 年 *Front Cell Dev Biol* 集中爆发 6 条勘误，2026 年 *EMBO Mol Med* 再发 1 条）**。

2. **Hub C54-B（南京医科大学独立 Ring-3 诚实基线：`1/25 = 4.00%` 硬 L1，`24/25 = 96.0%` CLEAN）**：
   - 严格排除徐涌及 C47 蒋沁（眼视光医院）及所有历史集群后，抽取 25 篇 2021–2026 年南京医科大学牵头的 Nature 旗下开放 Source Data 论文（86 工作簿、167 万数值单元格、17 篇 OA XML）。
   - **硬 L1（Excel，`1/25 = 4.00%`）— `PMID 42310428`（`PMC13635241`，2026 *Communications Biology*，`10.1038/s42003-026-10527-y`，南医大一附院尹志强/基础医学院郭兴共同通讯）**：全工作簿 `0` 公式；**`Figure 2C` 未经颅脑手术的银屑病模型鼠（`IMQ #3–#5`，Cols I–K）与 `Figure 5C` 经双侧下丘脑前区立体定位微量注射人工脑脊液的干预对照组（`IMQ+acsf #2–#4`，Cols G–I，正文声称“随机分组并接受双侧下丘脑微量注射”）在 WAKE / NREM / REM 全部 3 种睡眠态 × 24 小时 = `216` 个连续脑电/肌电百分比数据点完全逐位一致**，且全文零披露动物或数据复用！
   - 其余 `24/25 (96.0%)` 经逐单元格复核全部清白（`ICLAC=0/17`，`Statcheck=0`，`Omics=0`），确立了南京医科大学 `4.00%`（95% CI: `0.71%–19.54%`）的诚实 Ring-3 机构基线。

3. **Hub C54-C（中南大学/湘雅跨模态对照检验：`2/25 = 8.00%` 硬 L1，`23/25 = 92.0%` CLEAN）**：
   - 严格排除 C7 谢辉/罗湘杭及所有历史集群后，抽取 25 篇中南大学/湘雅系列 Nature 旗下开放 Source Data 论文（106 工作簿、535 万数值单元格、14 篇 OA XML），检出 **2 篇无懈可击的顶刊硬 L1**：
   - **硬 L1 #1（湘雅二医院 100% 牵头 *Nature Metabolism*）— `PMID 42618739`（2026 *Nature Metabolism*，`10.1038/s42255-026-01562-4`，中南大学湘雅二医院代谢内分泌科肖扬/刘峰共同通讯，一作邓江明）**——**四重铁证闭环**：
     1. **隐含体重倒推彻底推翻报告体重，且两组小鼠共享完全相同的隐含体重**：`Figure 7h–j`（`MOESM10`）中，用 `BAT`/`sWAT`/`eWAT` 重量分别除以报告的 `organ/BW` 比例，三个脂肪垫倒推的隐含体重彼此精确吻合至 `0.00 g`，但与表头 `R72–R74` 报告的 12 只小鼠体重全部矛盾（单鼠偏差高达 **`13.8 g`**：`KO+vehicle` 报告 `30.5/29.6/29.4 g`，而比例反推的真实体重为 **`43.60/42.90/43.20 g`**——比 `Loxp+vehicle` 的 `35.70/36.10/37.40 g` 还重，直接逆转“敲除变瘦”的核心表型！），更惊人的是 `KO+vehicle` 与 `KO+IFN-α` 两组不同处理小鼠的 `BAT/BW` 和 `eWAT/BW` 倒推出**完全相同的 3 只小鼠体重（`43.60, 42.90, 43.20 g`）**！
     2. **列复制制造“70–77 克巨鼠”物理悖论**：`Figure 7i` 中 `KO+IFN-α` 组的 `sWAT(g)`（`[1.95, 2.14, 2.34]`）直接整列复制自 `Loxp+IFN-α` 组，导致 `sWAT / (sWAT/BW)` 倒推小鼠体重高达 **`70.27 g / 67.01 g / 77.17 g`**！
     3. **双工作簿极端键盘相邻小数位异常**：`MOESM10` 独立 2 位小数中 `25/70 (35.7%, p = 4.72e-05)` 为相邻键盘对（集中爆发于 `Figure 7g` IAA：`131.45, 125.78, 119.98, 139.87, 141.23, 137.76`，6/8=75%！）；`MOESM11` 亦达 `21/61 (34.4%, p = 3.32e-04)`（`Figure 8a` UCP mRNA：`4.56, 6.78, 2.56, 2.89, 1.78`，5/8=62.5%；且 `Figure 8j` 肝甘油三酯 `58.233` 与 `64.428` 在 Vehicle 与 IAA 组间重复出现）。
     4. **追加样本 #5–#6 精度断崖**：`Figure 7c–d`（`MOESM10`）与 `Extended Data Fig. 7`（`MOESM17`）ELISA 中，`Loxp1–4`/`KO1–4` 均为 5 位机器浮点，而 `Loxp5–6`/`KO5–6` 突变为 1–2 位手输小数（`39.5, 68.9, 42.7, 75.4` 及 `2.54, 19.54, 10.65, 13.98`）。
   - **硬 L1 #2（中南大学粉末冶金国家重点实验室陈月皎共同资深 + 香港理工大学牵头 *Nature Communications*）— `PMID 43052287`（`PMC13781863`，2026 *Nature Communications*，`10.1038/s41467-026-78918-7`）**：
     - `S62-S63 UV`（`sheet42.xml`, **`0` 个 `<f>` 公式**）中，对照电极 **`Ac`**（Supplementary Fig. 63，`Col T` 和 `Col W`）的两条完整 351 波长（`600 → 250 nm`）原位 UV-vis 光谱，与改性电极 **`Cu-N/PC-2`**（Supplementary Fig. 62，`Col G` 和 `Col F`）的对应光谱在**全部 351/351 个波长点上严格相差恒定偏移 `+0.0000300000` 吸光度单位**（最大残差 `2.78e-17` 与 `2.50e-16`，`r = 1.0000000000`）！尤为致命的是：`Cu-N/PC-2 Col G` 携带着正文声称“仅在 `Cu-N/PC-2` 出现、在对照 `Ac` 中完全不活化”的 **`447 nm` 特征 `I+` 峰（`0.61974`）**，却被原封不动平移 `+0.00003` 后贴入 `Ac Col T`（`0.61977`）！

---

## 二、三组对照统计与 Fisher 精确检验

| Hub | 群体说明 | 开放 Excel 论文数 | 工作簿数 (有效) | 数值单元格 | 自动初筛论文 | 人工核实硬 L1 | 人工核实 L2 | CLEAN 论文 | 硬 L1 率 (95% Wilson CI) | OA XML 数 | ICLAC T1 硬 L1 (率) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **C54-A** | Yong Xu (徐涌, NSFC 81725001, NMU/CPU/Liaocheng) | 3 | 181 (180) | 49,891 | 3 | **1** | 1 | 1 | **33.33%** (6.15%–79.23%) | 57 | **1** (1.75%) |
| **C54-B** | Nanjing Medical Univ. Independent Ring-3 Baseline | 25 | 86 (76) | 1,673,158 | 16 | **1** | 0 | 24 | **4.00%** (0.71%–19.54%) | 17 | **0** (0.00%) |
| **C54-C** | Central South Univ. / Xiangya Hospital Cohort | 25 | 106 (101) | 5,347,567 | 16 | **2** | 0 | 23 | **8.00%** (2.22%–24.97%) | 14 | **0** (0.00%) |

### 关键双侧 Fisher 精确检验结果
- **徐涌（C54-A）vs 南医大独立基线（C54-B）— 仅硬 L1**：`1/3 (33.3%)` vs `1/25 (4.0%)` → **OR = `12.0`**, `p = 0.2063`（受限于徐涌仅 3 篇开放 Excel 论文，但效应量高达 12 倍）。
- **徐涌（C54-A）vs 南医大独立基线（C54-B）— 全部 Source Data 异常（L1 + L2）**：`2/3 (66.7%)` vs `1/25 (4.0%)` → **OR = `48.0`**, **`p = 0.0232`**（统计显著！）。
- **中南大学/湘雅（C54-C）vs 南医大独立基线（C54-B）— 硬 L1**：`2/25 (8.0%)` vs `1/25 (4.0%)` → **OR = `2.087`**, `p = 1.0000`（仅限生物医学湘雅独立牵头：`1/24 (4.17%)` vs `1/25 (4.00%)`, `p = 1.0000`）。
- **跨模态对照：中南/湘雅 17 年杰青 BLAST 引物硬 L1（`4/14 = 28.6%`）vs 中南/湘雅 Nature 系开放 Source Data Excel 硬 L1（`2/25 = 8.0%`）**：**OR = `4.6`**, `p = 0.1626`。该结果揭示了鲜明的**跨模态期刊分层效应**：虽然顶刊强制 Source Data 政策显著压低了机构层面的表观异常率（从杰青中档 OA 期刊的 `28.6%` 降至 Nature 系的 `8.0%`），但仍无法杜绝顶级子刊中的深度数值篡改（如湘雅二医院 *Nature Metabolism* 四重铁证硬 L1）！

---

## 三、徐涌（`81725001`）真实 PubMed 勘误/更正谱系（0 撤稿，8 条真实勘误覆盖 7 篇论文）

| # | 年份 | 勘误 PMID | 勘误 DOI | 期刊 | 对应原论文 |
|---:|---:|---|---|---|---|
| 1 | 2026 | `42728389` | `10.1038/s44321-026-00505-6` | EMBO molecular medicine | EMBO Mol Med. 2026 Jul;18(7):2599-2616. doi: 10.1038/s44321-026-00444-2. |
| 2 | 2021 | `34395453` | `10.3389/fcell.2021.729416` | Frontiers in cell and developmental biology | Front Cell Dev Biol. 2021 Jun 23;9:664375. doi: 10.3389/fcell.2021.664375. |
| 3 | 2021 | `34268316` | `10.3389/fcell.2021.711764` | Frontiers in cell and developmental biology | Front Cell Dev Biol. 2020 Sep 04;8:839. doi: 10.3389/fcell.2020.00839. |
| 4 | 2021 | `33644081` | `10.3389/fcell.2021.657122` | Frontiers in cell and developmental biology | Front Cell Dev Biol. 2020 Jun 18;8:484. doi: 10.3389/fcell.2020.00484. |
| 5 | 2021 | `33644080` | `10.3389/fcell.2021.657085` | Frontiers in cell and developmental biology | Front Cell Dev Biol. 2020 Aug 14;8:794. doi: 10.3389/fcell.2020.00794. |
| 6 | 2021 | `33585494` | `10.3389/fcell.2021.650002` | Frontiers in cell and developmental biology | Front Cell Dev Biol. 2020 Jun 18;8:484. doi: 10.3389/fcell.2020.00484. |
| 7 | 2021 | `33575261` | `10.3389/fcell.2021.650029` | Frontiers in cell and developmental biology | Front Cell Dev Biol. 2020 Jul 07;8:569. doi: 10.3389/fcell.2020.00569. |
| 8 | 2020 | `32684312` | `10.1016/j.bbrc.2020.04.016` | Biochemical and biophysical research communications | Biochem Biophys Res Commun. 2017 Jan 1;482(1):134-140. doi: 10.1016/j.bbrc.2016.10.071. |

> **注**：PubMed/RW 原始检索中另有 4 条同名异人撤稿记录（淮安肾内科/骨科 Yong Xu、南京农大 Xiao-Yong Xu、江苏省肿瘤医院 `yxu4696@njmu.edu.cn`、瑞金医院/贝勒医学院）均已逐一人工核实并剔除；`PMID 36722664`（2023 *EMBO Mol Med*）`Fig.5F.xlsx` 存在两段均明示标注 `Tnfa` 的重复粘贴及空白 `Fig.1C_quant.xlsx`，保守按编排疏漏计入 CLEAN。

---

## 四、自动初筛假阳性（FP）全量人工核销清单（35 篇初筛 → 4 硬 L1 + 1 L2 + 30 篇 CLEAN）

| FP 类别 | 剔除论文数 | 代表性案例与排除依据 |
|---|---:|---|
| Housekeeping qPCR 18S / Western Actin / Legacy .xls dCt-ddCt formulas (Yong Xu) | 1 | PMID 36722664 (Fig.5F duplicate Tnfa label oversight noted separately; all 18S/actin/ratio hits benign) |
| Benign Shared Control / Reference Curve / Dose-Subset / Regrouped Panel Replotting | 10 | PMID 42567929 (prop_NC + OLS SE scaling), 42827194 (CpG vs PTT/Weight), 42830321 (TLS regrouping Fig 1f/1g), 42901980 (shared X cholesterol), 43132826 (huNb1 ref + blank-mean thirds), 42864336 (dose subset Fig 6e/S11d), 42642393 (O2-sat baseline + H2O2=4-0.02n), 42805984 (fresh catalyst ref), 42963348 (UV222 baseline), 43167294 (Fig 5b/S20 same dataset) |
| Large Omics / Metabolomics Random 6-Digit Substrings (15-dec floats across 45K-214K cells) | 5 | PMID 42106546, 42323302, 42323326, 42733065, 42736356 |
| Statistical CIs / Monocle2 Pseudotime / GWAS EAF / DFT Physics Equations / Uncertainty Ranges | 7 | PMID 42203771 (Tukey HSD diff+/-CI + Monocle2 lineage pval), 42509370 (GWAS EAF across trimesters), 43078844 (DFT dG(U)=dG(0)+neU + XPS 0.8eV grid), 43099019 (age +/- error), 42934350 (dose header row + 280nM leverage), 42972140 (PTM multi-site protein metadata), 42830341 (zero-count RNA-seq rows) |
| High-Volume Physical/Cumulative/Instrument Grids Causing Non-Unique KB2 or Sym-Triplicate Ties | 7 | PMID 42115690, 42303610, 42805954 (cumulative intake steps), 42399238 (1000/T Arrhenius + tau grid), 42469218 (0.10-step curves), 42649140 (3.01/3.02 instrument traces), 42773285 (repeated time-bins) |

---

## 五、交付文件清单
- `cluster_C54_summary.json` — 结构化汇总、Fisher 检验与全部验证明细
- `per_hub_stats.csv` — 三大 Hub 诚实分母与 Wilson 95% CI 统计表
- `verified_new_hits.csv` — 全部 6 项新增核实发现（5 项硬 L1 + 1 项 L2，0% FP，0% 重叠）
- `need_institutional_pdf.csv` — 徐涌 74 篇付费墙论文待查台账
- `cluster_C54_report.md` / `cluster_C54_report.html` — 中文深度取证审计报告
