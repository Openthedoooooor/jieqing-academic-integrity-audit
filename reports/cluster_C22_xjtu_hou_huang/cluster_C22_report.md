# 集群扩展法医学审计报告 — Cluster C22（西安交通大学第一附属医院升级深挖：侯鹏 + 黄宁/北大合作桥 + 刘静）

> **生成时间 (UTC)**：`2026-12-15T17:57:04.638272+00:00`  
> **执行节点**：R2 服务器 (`/home/auditor/10T3/paper_audit/cluster_C22_xjtu_hou_huang/`)，复用只读 `retraction_watch.sqlite` 与验证环境  
> **零误报与零株连原则**：严格排除已在 Cluster C3 中审计的全部 325 篇探测文献（含 57 篇 `.xlsx` 文献），确保新增分母零重叠；所有原始算法候选信号均经 raw OOXML / `openpyxl` 逐格人工核验，完整披露核验清白（CLEAN）课题组与论文分母。

---

## 一、核心结论摘要（Executive Summary）

基于 Cluster C3 在西安交通大学第一附属医院（FAH-XJTU）Ring 2 / Ring 3 中新发现的三项未撤稿 L1 级 Source Data 异常种子——**侯鹏课题组**（*Cell Death & Differentiation* 2026，`C3-L1-02`，`RAD51===TXNDC5` 8/8 位精确复制且为全表唯一两处排序断点）、**黄宁课题组**（*Nature Communications* 2026，`C3-L1-03`，174 格 FRAP 液滴克隆 + `WT#7===WT#6` 19 格克隆）、**刘静/魏文毅哈佛-交大合作桥**（*Nature Communications* 2023，`C3-L1-01`，`pancreas MS023 === small intestine GSK3368715` 跨器官跨药物 10/10 精确复制）——本轮 Cluster C22 对三个子集群开展 2016–2026 年全量严格消歧深挖：

- **严格消歧与去重规模**：从 557 篇 PubMed 候选中剔除 **347 篇同名异人记录**（含西安电子科技大学体育部同名“Peng Hou” ORCID `0000-0002-2225-6926` 及其 Retraction Watch 撤稿 `RW#73342`，绝不误算到交大一附院侯鹏名下）及 **22 篇已在 C3 探测的重复文献**，形成 **191 篇全新独立文献**（覆盖侯鹏 104 篇 + 核心组 2 篇、黄宁 30 篇、北大滕俊琳/陈建国合作桥 22 篇、刘静 33 篇）。
- **全量 v1.1 Excel 核验规模**：合法获取并深度审计 **14 篇全新文献 / 43 个工作簿 / 146 张工作表 / 806,510 个数值单元格**，同步执行垂直+水平三层重复、Copy-Jitter、`SEQ6` 键盘序列、`SYM_TRIP` 等差三重复、排序断点行克隆（`RAD51===TXNDC5` 特征）、百位整数前缀篡改及跨论文（含 C3 种子）高精浮点 4-gram 碰撞检测（跨论文碰撞 **0 对**）。
- **核心定量与定性发现**：
  1. **新确认 1 项未撤稿 L1 级 Source Data 异常（`C22-L1-01`）**：`C22B_Ring1_NingHuang` 职业早期 NIH/NINDS 合作论文 *Nature Metabolism*（2020，PMID `33020662`，DOI `10.1038/s42255-020-00289-0`，一作 Sunan Li，黄宁第 3/4 作者，通讯 Zu-Hang Sheng）中，`Fig. 7a` 源数据 `AA2:AA21` 与 `AB2:AB21`（均为 `ddH2O` 对照组独立神经元膜片钳 EPSC 衰减曲线）**20/20 个 7 位小数 100% 位级完全一致（0 公式）**，且两列同时计入论文已发表的 Two-Way RM-ANOVA（`F(2,59)=7.764, P=0.0010, N=62=19+24+19`），将 `ddH2O` 样本量由 `n=18` 虚增为 `n=19`（剔除重复列 `AB` 后 `F(2,58)=7.680, P=0.0011`）。**零株连声明**：该工作簿 `core.xml` 创建者与最后修改者均为一作 `Sunan Li`，黄宁为第三作者，不能归咎于黄宁个人；但该异常在“单细胞/单神经元时间序列邻列克隆虚增 `n`”形态上与 `C3-L1-03`（`Fig. S4i WT#7===WT#6`）高度相似。
  2. **北大滕俊琳/陈建国合作桥 100% 核验清白（ZERO GUILT-BY-ASSOCIATION）**：`C22B_Ring2_PKU_TengChen` 全量 22 篇独立论文中，**4/4（100.0%）开放 Source Data `.xlsx` 文献（含 2026 年 35.1 MB *Nat Commun* `42062288`、2025 年 *Nat Commun* `39753555`、2022 年 *EMBO Rep* `35005829`、2019 年 *BMC Biol* `31521166`）全部核验 CLEAN**，且 **0 撤稿、0 勘误、0 `statcheck` 错误、0 无效 GEO**。有力证明 `C3-L1-03`（*Nat Commun* 2026）174 格液滴克隆系交大一作/末位通讯稿件整理环节（`creator=MH / lastModifiedBy=Huang Ning`）的局域问题，未向北京大学合作课题组扩散。
  3. **侯鹏课题组现有开放 Excel 与撤稿/勘误记录未见系统性蔓延**：`C22A_Ring1_PengHou` 104 篇全新文献中，**0 Retraction Watch 撤稿**、**0 图像/数据勘误**（唯一 1 篇勘误 `31391459` 为合作者姓氏拼写勘误），**4/4（100.0%）开放 `.xlsx` 文献全部核验 CLEAN**（原始 `SEQ6`/`SYM_TRIP` 信号经核验均为蛋白磷酸化芯片 `1/1431` 与 Illumina 探针 `1/770` 整数比值商）。仅在 `PMID=36309484`（*Cell Death & Disease* 2022）发现 1 处单篇 1 位数字笔误（将真实 EGFR-TKI 数据集 `GSE51212` 误写作不存在的 `GSE512512`，严格归类为 L3 轻微引用笔误，不计入 L1/L2）。需指出，侯鹏课题组 100/104 篇全新论文未附开放 `.xlsx`（多为 `.docx`/`.pdf` 补充材料），已按优先级列入 `need_institutional_pdf.csv` 待机构 PDF/GPU 图像核查。
  4. **刘静（交大一附院泌尿外科 / 哈佛 BIDMC）发现 1 项 `.xlsx` L2 精度异常 + 显著高频图像勘误模式（`C22-L2-01` & `C22-L2-02`）**：在 33 篇全新独立文献中，4 篇开放 `.xlsx` 文献里 **3 篇 CLEAN**，1 篇 *Nature Cell Biology*（2020，PMID `32015438`，刘静第 11/21 作者，魏文毅通讯）存在 `Fig. 5b GLUT1 S606A` 组 3 个 `Cq` 单元格为 1–2 位小数（`25.26, 25.7, 25.31`）而同表其余 116/119 个 `Cq` 均为 13 位小数仪器原始输出的 L2 混合精度异常（`C22-L2-01`）。更值得高度关注的是：**刘静 33 篇全新文献共有 4 篇官方勘误，其中 3/4（75.0%）为确认的图像重复/整图替换勘误（`C22-L2-02`）**，且 3 篇均由刘静担任**共同第一作者或末位通讯作者**——包括 2025 年 7 月 *Neoplasia* 勘误（PMID `37269817` → `40273836`，刘静为末位通讯作者，`Fig. 6C` 将 `EV` 组克隆形成图重复用作 `EV+MS023` 组，所涉 PRMT1 抑制剂 `MS023` 与其未撤稿 L1 种子 `C3-L1-01` 完全相同！）、2025 年 7 月 *Nature Communications* 勘误（`34795215` → `40745173`，共同一作，`Fig. 4d` Tubulin 条带与 `Fig. 4h` 重复）、2023 年 1 月 *Cell Death & Differentiation* 勘误（`35217790` → `35440730`，共同一作，`Fig. 6` 整图替换）。
- **全集群 `statcheck` 与 GEO 合规汇总**：共扫描 **86 篇 OA 全文 XML**（`statcheck` 检出 **0 项不一致 / 0 项决策错误**）；在线逐条核验 **54 个唯一公共库编号**（53 个有效/外部库 + 1 个单篇 1 位笔误 `GSE512512 → GSE51212`）。全集群 **0 篇 Retraction Watch 撤稿**。

---

## 二、子集群分环统计与清白分母总表（严格排除 C3 已有 325 篇文献）

| 子集群 | 新增消歧论文 | 排除C3重叠 | 全口径总计 | OA XML (`statcheck`错) | 审计 `.xlsx` 论文 (簿/表/单元格) | 原始候选 | **新确认 L1** | **新确认 L2** | **核验 CLEAN** | `.xlsx` L1率 | RW撤稿 | 勘误(图像相关) | 待PDF/图像队列 |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C22A_Ring1_PengHou | 104 | 2 | 106 | 43 (0) | 4 (6/14/146,143) | 3 | **0** | 0 | **4** | 0.00% | 0 | 1 (0) | 100 |
| C22A_Ring2_CoreLab | 2 | 0 | 2 | 1 (0) | 0 (0/0/0) | 0 | **0** | 0 | **0** | 0.00% | 0 | 0 (0) | 2 |
| C22B_Ring1_NingHuang | 30 | 1 | 31 | 16 (0) | 2 (9/33/78,841) | 2 | **1** | 0 | **1** | 50.00% | 0 | 0 (0) | 28 |
| C22B_Ring2_PKU_TengChen | 22 | 0 | 22 | 13 (0) | 4 (5/29/21,391) | 3 | **0** | 0 | **4** | 0.00% | 0 | 0 (0) | 18 |
| C22C_Ring1_JingLiu | 33 | 19 | 52 | 13 (0) | 4 (23/70/560,135) | 3 | **0** | 1 (+1图勘模式) | **3** | 0.00% | 0 | 4 (3) | 29 |
| **TOTAL_C22_NEW** | 191 | 22 | 213 | 86 (0) | 14 (43/146/806,510) | 11 | **1** | 1 (+1图勘模式) | **12** | 7.14% | 0 | 5 (3) | 177 |

> **排除清单说明**：
> - `C22A_Ring1_PengHou` 排除 2 篇 C3 已审文献：`43058217`（*CDD* 2026，C3 种子 `C3-L1-02`）与 `40001243`（*JECCR* 2025，C3 核验 CLEAN）；另排除 212 篇同名异人（含 3 篇西安电子科技大学体育部 / 西安交大人文学院 Peng Hou ORCID `0000-0002-2225-6926` 及其撤稿 `RW#73342`）。
> - `C22B_Ring1_NingHuang` 排除 1 篇 C3 已审文献：`42098154`（*Nat Commun* 2026，C3 种子 `C3-L1-03`）；另排除 60 篇同名异人（含西交二附院生物诊断中心同名 Ning Huang）。
> - `C22C_Ring1_JingLiu` 排除 19 篇 C3 已探测文献（含 `37193698` *Nat Commun* 2023 种子 `C3-L1-01`、`40662365` *JCI* 2025 `C3-L2-01` 及 4 篇 C3 已审 CLEAN `.xlsx` 文献 `32839551`、`38424044`、`38781342`、`39632881`）；另排除 75 篇同名异人。

---

## 三、全新逐格核验 L1 / L2 级异常详表（Zero-FP 核验）

### C22-L1-01｜[L1] `C22B_Ring1_NingHuang` — *Nature Metabolism* (2020)
- **标识**：PMID `33020662` ｜ DOI `10.1038/s42255-020-00289-0` ｜ 状态：`UNRETRACTED (Published 2020-09-21)`
- **论文标题**：AMPK–PAK–myosin VI axis recruits axonal mitochondria to presynaptic terminals to sustain synaptic transmission
- **关键作者与归属说明**：Sunan Li (1st), ..., Ning Huang (3/4, NIH/NINDS postdoc), Zu-Hang Sheng (Senior, NIH/NINDS)  
  *责任边界说明*：core.xml creator/lastModifiedBy='Sunan Li' (1st author, NIH/NINDS); Ning Huang is 3rd/4 authors during NIH postdoc prior to joining FAH-XJTU. Zero guilt-by-association: attribution explicitly distinguished.
- **异常类型**：Within-Group Individual Patch-Clamp Trace Exact Duplication Inflating Sample Size n (18->19) in Published Two-Way RM-ANOVA
- **精确定位**：`42255_2020_289_MOESM12_ESM.xlsx :: 7a!AA2:AA21 vs 7a!AB2:AB21 (20/20 cells, 0 formulas)`
- **逐格核验铁证**：In Source Data Fig. 7a (paired cortical neuron 20 Hz whole-cell patch-clamp EPSC depression, 20 action-potential timepoints), individual recording #18 (Col AA: 'ddH2O', AA2:AA21) and #19 (Col AB: 'ddH2O', AB2:AB21) are 100% bit-for-bit identical across all 20/20 7-decimal values (1, 0.6516802, 0.5112812, 0.4386676, 0.4664297, 0.3830797, ..., 0.3654186; 0 formulas). Both identical copies directly entered the embedded Prism Two-Way RM-ANOVA and published Fig. 7a caption (F(2,59)=7.764, P=0.0010, N=62=19+24+19, DF_Subject=59). SciPy recomputation exactly reproduces published F(2,59)=7.7643 (P=0.001015) with duplicate AB included, vs F(2,58)=7.6801 (P=0.001099) after removing AB (qualitative P<0.01 preserved, but verified sample-size inflation). Note: Same paper also reuses identical control columns across separate panels (1k/2l/5k CTRL/DMSO/AICAR/PTX 30-34 cells; 2d/4n WT/WT-MYO6 30 cells; 7c/7d GFP Ctr n=22 x 10=220 cells) without legend disclosure; kept analytically distinct from within-group duplicate AA===AB.
- **核验方法**：Raw openpyxl/XML cell-by-cell inspection + published Nature Metabolism Fig. 7 caption + SciPy Two-Way RM-ANOVA exact recomputation

### C22-L2-01｜[L2] `C22C_Ring1_JingLiu` — *Nature Cell Biology* (2020)
- **标识**：PMID `32015438` ｜ DOI `10.1038/s41556-020-0463-6` ｜ 状态：`UNRETRACTED (Published 2020-02-17)`
- **论文标题**：Hippo-mediated phosphorylation of Raptor restricts mTORC1 activation and suppresses tumorigenesis
- **关键作者与归属说明**：Middle author Jing Liu (11/21, BIDMC/Harvard), Wenyi Wei (Co-Senior, BIDMC/Harvard)  
  *责任边界说明*：core.xml creator/lastModifiedBy='小 鱼'; Jing Liu is middle author (11/21) in Wenyi Wei Harvard lab. Strictly graded L2 (not L1) because a benign 2-decimal qPCR software re-run cannot be ruled out from Source Data alone.
- **异常类型**：Mixed-Precision / Truncated Cq Entry Anomaly Inside 13-Decimal Raw qPCR Instrument Export
- **精确定位**：`41556_2020_463_MOESM7_ESM.xlsx :: Statistical Source Data Fig. 5!C28:C30`
- **逐格核验铁证**：Across 119 qPCR Cq cells in Fig. 5b/5c/5f (MOESM7_ESM.xlsx), 116/119 cells are raw 13-decimal instrument exports (e.g., C25=26.429698566257599, C26=26.450053344440299, C27=26.360989358963302), including GADPH S606A (C10:C12) and GLUT1 WT/S606D (C22:C27). ONLY the 3 replicate cells of Fig. 5b GLUT1 S606A appear as 1-2 decimal values in raw XML (<v>25.26</v>, <v>25.7</v>, <v>25.31</v>). Benign alternative: single triplicate re-assayed on a 2-decimal qPCR export. (Note: identical GADPH C35:C43 vs C98:C106 across Fig. 5c/5f is cleared as benign shared cDNA plate.)
- **核验方法**：Raw OOXML xl/worksheets/sheet1.xml <c>/<v> inspection across all 7 workbooks

### C22-L2-02｜[L2] `C22C_Ring1_JingLiu` — *Nature Communications (2021) / Cell Death & Differentiation (2022) / Neoplasia (2023)* (2023)
- **标识**：PMID `34795215;35217790;37269817` ｜ DOI `10.1038/s41467-021-26871-y;10.1038/s41418-022-00960-x;10.1016/j.neo.2023.100912` ｜ 状态：`3/4 CORRECTED VIA OFFICIAL IMAGE ERRATA (2023-2025)`
- **论文标题**：Cluster of 3/4 (75%) Image-Duplication / Figure-Replacement Errata on Co-First & Senior-Author Papers of Jing Liu
- **关键作者与归属说明**：Jing Liu (Co-First on 34795215 & 35217790; Senior/Last Author on 37269817), Wenyi Wei (Co-Senior)  
  *责任边界说明*：Strictly excludes benign affiliation/contribution erratum PMID 32669607->32859994 (Cell Research 2021). All 3 image errata occurred on papers where Jing Liu was co-first or senior/last author.
- **异常类型**：Recurrent Published Western Blot & Colony-Formation Image Duplication Errata (incl. Same PRMT1 Inhibitor MS023 as Seed C3-L1-01)
- **精确定位**：`Official notices PMID 40745173 (PMC12313855), PMID 35440730 (PMC9883215), PMID 40273836 (PMC12041750)`
- **逐格核验铁证**：(1) PMID 34795215 (Nat Commun 2021, Co-First Jing Liu) -> Correction 2025-07-31 (PMID 40745173): Fig. 4d Tubulin Western blot inadvertently duplicated from Fig. 4h (replaced with Vinculin + corrected Source Data); (2) PMID 35217790 (Cell Death Differ 2022, Co-First Jing Liu) -> Correction 2023-01 (PMID 35440730): error in Fig. 6 requiring full corrected figure replacement; (3) PMID 37269817 (Neoplasia 2023, Senior/Last Author Jing Liu, 'PRMT1 methylates METTL14') -> Corrigendum 2025-07 (PMID 40273836): Fig. 6C inadvertently redisplayed EV colony-formation image as EV+MS023 — using the exact same PRMT1 inhibitor MS023 as Jing Liu's unretracted L1 seed C3-L1-01 (Nat Commun 2023 PMID 37193698).
- **核验方法**：Exact official publisher/PMC Erratum & Corrigendum full-text inspection

---

## 四、全部 14 篇全新 `.xlsx` 审计文献完整台账（清白分母全透明披露）

| 子集群 | PMID | 年份 | 期刊 | 目标作者位次 | 工作簿 / 表 / 数值单元格 | 最终判定 |
|---|---:|---:|---|---|---:|---|
| `C22A_Ring1_PengHou` | `38532312` | 2024 | BMC cancer | middle(11/13) | 2 / 2 / 142,819 | **CLEAN** |
| `C22A_Ring1_PengHou` | `38795180` | 2024 | Cellular and molecular life sciences : CMLS | last(9/9) | 1 / 1 / 249 | **CLEAN** |
| `C22A_Ring1_PengHou` | `34344877` | 2021 | Cell death & disease | last(7/7) | 2 / 9 / 2,507 | **CLEAN** |
| `C22A_Ring1_PengHou` | `28931918` | 2017 | Scientific reports | middle(4/11) | 1 / 2 / 568 | **CLEAN** |
| `C22B_Ring1_NingHuang` | `35119360` | 2022 | eLife | middle(6/10) | 2 / 2 / 66,727 | **CLEAN** |
| `C22B_Ring1_NingHuang` | `33020662` | 2020 | Nature metabolism | co-senior(3/4) | 7 / 31 / 12,114 | **VERIFIED_L1 (C22-L1-01)** |
| `C22B_Ring2_PKU_TengChen` | `42062288` | 2026 | Nature communications | middle(9/11) | 1 / 13 / 10,136 | **CLEAN** |
| `C22B_Ring2_PKU_TengChen` | `39753555` | 2025 | Nature communications | middle(3/5) | 1 / 5 / 1,194 | **CLEAN** |
| `C22B_Ring2_PKU_TengChen` | `35005829` | 2022 | EMBO reports | last(4/4) | 2 / 10 / 10,052 | **CLEAN** |
| `C22B_Ring2_PKU_TengChen` | `31521166` | 2019 | BMC biology | last(8/8) | 1 / 1 / 9 | **CLEAN** |
| `C22C_Ring1_JingLiu` | `35217790` | 2022 | Cell death and differentiation | second(2/16) | 6 / 8 / 67,996 | **CLEAN** |
| `C22C_Ring1_JingLiu` | `33762578` | 2021 | Cell death & disease | second(2/43) | 1 / 1 / 45 | **CLEAN** |
| `C22C_Ring1_JingLiu` | `34795215` | 2021 | Nature communications | first(1/8) | 9 / 54 / 490,304 | **CLEAN** |
| `C22C_Ring1_JingLiu` | `32015438` | 2020 | Nature cell biology | middle(11/21) | 7 / 7 / 1,790 | **VERIFIED_L2 (C22-L2-01)** |

---

## 五、误报拦截与良性信号清洗审计轨迹（Zero-FP Gate）

以下 11 项原始算法候选信号均经逐格 XML 与数学原理复核，证实为良性生物实验结构、有理分数循环小数（`1/81`、`1/162`、`1/770`）或正常数据分析过程，已**全部拦截剔除**，不计入任何 L1/L2 异常：

| PMID | 子集群 | 原始算法触发信号 | 逐格人工核验排除依据 |
|---:|---|---|---|
| `38795180` | `C22A_Ring1_PengHou` | SEQ6 (F79=0.6532098765432099) + SYM_TRIP (C5R68:R70) | Exact rational quotients from phospho-array integer optical densities divided by housekeeping intensity (1431 = 27x53 -> denominator factor 81 yields .012345679/.987654321; R68:R70*1431 = 204.5, 202.0, 199.5 exact 2.5 scanner steps). VERIFIED CLEAN. |
| `34344877` | `C22A_Ring1_PengHou` | tail_edits (GENOTYPE CALLING) + v11_horiz + hidden_cols | Whole-exome sequencing SNV calling table where p(Bayes0.333)=1.0 vs p(HET) BINOM=0.0 (delta=-1) and repeated genotype probability vectors across identical diploid calls. VERIFIED CLEAN. |
| `38532312` | `C22A_Ring1_PengHou` | SEQ6 (K2385, L2583) + SYM_TRIP (C4R63:R65) + col_clones | Illumina BeadChip microarray table: K2385=1/2.822299314 and L2583=log2(0.364302836) match exact arithmetic (chance 6-digit substrings in 142k cells); Detection Pval steps 12/770, 13/770, 14/770; trimmed==mean for single-sample columns. VERIFIED CLEAN. |
| `35119360` | `C22B_Ring1_NingHuang` | 8x SEQ6 in Proteins Col H + v11_horiz | Mass-spectrometry protein Coverage [%] for 81-aa / 162-aa proteins (exact 100*k/81 -> 1.2345679, 76.5432098, 87.6543209, etc.). VERIFIED CLEAN. |
| `35005829` | `C22B_Ring2_PKU_TengChen` | 13x COPY_MULTIPLICATIVE_UNIFORM_JITTER (Fig. 3D) + 12x SEQ6 (Fig. 3G) | Fig. 3D is ER Ca2+ step-drop curves (480->150 uM upon histamine) across 3 replicate runs driving high r with independent baseline noise; Fig. 3G AF8*162=114887.000 & AF14*162=113906.000 exact integers/162. VERIFIED CLEAN. |
| `42062288` | `C22B_Ring2_PKU_TengChen` | 6x SEQ6 (fig4/fig5/fig6f) + 2x SYM_TRIP (fig3/fig6f) | fig4/fig5 values are exact 17/81 & 19/81 fractions; fig3 line-profile is 8-bit grayscale/255; fig6f is sorted 1,200-protein log10(WC/KC) table. VERIFIED CLEAN. |
| `31521166` | `C22B_Ring2_PKU_TengChen` | post_submission_modification metadata only | Journal copy-editing / deposit timestamp update; 0 numeric anomalies. VERIFIED CLEAN. |
| `35217790` | `C22C_Ring1_JingLiu` | MOESM2 col_clones + MOESM5 row_clone (novel.551 vs ENSMUSG00000084169) + 1x SEQ6 | MOESM2 splits TCGA MYC diploid cohort into side-by-side column; MOESM5 two rows have identical raw DESeq2 read counts (KO=0, WT=19.2399) yielding identical DESeq2 stats; single random SEQ6 in 68k cells. VERIFIED CLEAN (Excel). |
| `34795215` | `C22C_Ring1_JingLiu` | MOESM3/4 row_clones & col_clones + 1x SEQ6 | MOESM4 permutation p-values quantized to 1/10,000 produce identical Fisher combined p/q for tied input pairs; MOESM3 same recurrent fusion across tumor types; single random SEQ6 in 490k cells. VERIFIED CLEAN (Excel). |
| `32015438` | `C22C_Ring1_JingLiu` | MOESM13 EDF1 E4:E17==E19:E32 + MOESM7 Fig5c/5f GAPDH + MOESM11/21 SYM_TRIP | EDF1 Col E is benign control-mean normalization denominator; Fig5c/5f share same-plate GAPDH cDNA control; Fig7 & EDF8 SYM_TRIP are formula quotients of integer/0.05-step weights and counts (70,75,80/486). (Only MOESM7 C28:C30 kept as L2.) |
| `33020662` | `C22B_Ring1_NingHuang` | MOESM3 1f copy_jitter + MOESM12 hardcoded_override (0,2,4,6,8,10) | 1f segment bridged blank rows into Prism ANOVA table; hardcoded_override is benign 2-sec time axis. (Only MOESM12 7a AA===AB elevated to L1!) |

### 附：L3 级轻微笔误记录（不计入 L1/L2）
- **`C22-L3-GEO-01` (`C22A_Ring1_PengHou`, PMID `36309484`, *Cell Death & Disease* 2022)**：Single-paper 1-digit GEO accession typo: Methods cites non-existent 'GSE512512' (NCBI count=0), verified to be 1-digit insertion typo for actual EGFR-mutant erlotinib dataset 'GSE51212' ('Whole transcriptome analysis of erlotinib treatment in EGFR-mutant cells'). Paper's own bulk RNA-seq GSE201549 and all other 30+ cited GEO accessions are valid & live. Strictly logged as minor L3 typo, NOT L1/L2.

---

## 六、待机构 PDF / GPU 图像审计优先队列摘要（`need_institutional_pdf.csv`）

共记录 **175 篇**未开放 `.xlsx` Source Data 的论文（其中 `P0_URGENT_GPU_IMAGE` = **42 篇**，`P1_HIGH_FLAGSHIP` = **37 篇**，`P2_STANDARD` = **96 篇**）。优先建议如下：
1. **刘静 (`C22C`) 高危图像优先队列**：鉴于其已出现 1 项未撤稿 L1（`C3-L1-01`）+ 1 项 L2（`C3-L2-01`）+ 1 项 `.xlsx` L2（`C22-L2-01`）+ **3 篇图像重复/替换勘误（含 2025 年 *Neoplasia* `MS023` 克隆图克隆）**，建议优先对其 2020–2026 年尚未勘误的高分论文（*Cancer Cell* 2026 [C3 队列]、*Cell Metabolism* 2023 `38006878`、*Cell Research* 2021 `32669607`、*Cell Research* 2023 `36693901`、*Science Advances* 2020 `32128407`、*Neoplasia* 2023 `37269817` 其余图版）开展 GPU 跨论文 Western blot / 克隆图查重。
2. **侯鹏 (`C22A`) 无 `.xlsx` 旗舰论文队列**：优先覆盖其 2022–2026 年 *Experimental & Molecular Medicine*（`37524874`, `40523992`, `41152554`, `41413687`）、*Cell Death & Disease*（`36042202`, `36309484`, `37479689`）、*Oncogene*（`37020036`）、*NPJ Precision Oncology*（`42185586`）、*Advanced Science*（`42003777`）及 `Zhen Yang` 共同署名论文的 Western blot 原始 PDF 图像与 `.docx` 补充蛋白表核查。
3. **黄宁 (`C22B`) 独立建组后无 `.xlsx` 论文队列**：优先覆盖 2023–2026 年西交大阶段论文 *Cell Reports*（`38280197`）、*Current Biology*（`38452759`）、*Cell Discovery*（`43009488`）、*Advanced Science*（`42325213`）、*JMCB*（`41055405`, `42644662`）的共聚焦荧光与 FRAP 图像核查。
