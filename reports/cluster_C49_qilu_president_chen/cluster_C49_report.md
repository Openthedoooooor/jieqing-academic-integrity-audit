# 集群 C49 专项法证审计报告：齐鲁医院院长陈玉国（Yu-Guo Chen）/ 徐峰 / 张铭湘非心内非重叠组合 & 临床药学赵维（Wei Zhao）

> **审计声明（零重叠 / 零假阳性 / 诚实分母 / 零连坐）**：本报告严格限定在 R2 独立隔离目录 `/home/auditor/10T3/paper_audit/cluster_C49_qilu_president_chen/` 完成，仅使用合法开放获取来源（Nature/BMC/Springer ESM、AWS S3 `pmc-oa-opendata`、NCBI E-utilities、ClinicalTrials.gov v2 API 与 Retraction Watch 只读库）。**严格剔除 C14（76篇）、C38（36篇 Excel + 234篇 XML）、C2（125篇 Excel）及 C49-B 触发种子 `PMID 41888515`，保证与既有所有集群 0% 重叠、0% 重复计数**。每一例异常均经 `openpyxl(data_only=False)` 逐单元格原值与原始 XML 公式核查，清晰区分作者角色（第一/通讯作者 vs 非通讯合著者），完整披露全部 CLEAN 阴性分母。

---

## 一、执行摘要（Executive Summary）

本次集群扩展审计共检索并同名消歧 **496 篇** 2016–2026 年论文（Hub C49-A = 321 篇；Hub C49-B = 175 篇，硬性排除 9 篇免疫学同名 `Wei Zhao` 及 53 篇非药学同名），在严格扣除与 C14/C38/C2 重叠论文（17 篇）及已撤稿/关注声明记录后，形成 **478 篇完全非重叠、未撤稿清洁池**（Hub C49-A = 304 篇，Hub C49-B = 174 篇）。最终合法采集并完成全量法证审计：
- **Excel 源数据工作簿**：**21 篇独立论文 / 64 份去重工作簿**（含经 `xlrd` 转换审计的 `PMID 33547300` `.xls`；共 356 张工作表、18 条 XML 公式、6 条批注、**0 超时、0 解析错误**）。
- **PMC JATS 全文 XML**：**216 篇**（Hub C49-A = 151 篇，Hub C49-B = 65 篇），同步执行 `statcheck`、实时 NCBI GEO/SRA 核验、ICLAC 误认细胞系扫描与 ClinicalTrials.gov v2 实时核查。

### 核心发现一览
1. **Hub C49-A（陈玉国 / 徐峰 / 张铭湘，18 篇 Excel / 54 份文件 + 151 篇 XML）**：
   - **新确诊 L1 级未撤稿 Excel 源数据造假/跨模型复制论文：`3 / 18 (16.67%)`**（涉及 **8 个独立 L1 面板，全部 0 条 XML 公式**；对比 C14 齐鲁医院严格独立他室基线 `0 / 29 (0.00%)`，双侧 Fisher 精确检验 **`p = 0.05032`**，`OR = ∞`；在 Nature 旗下 `10.1038/` 源数据子集中达 **`3 / 7 (42.86%)` L1**，双侧 Fisher **`p = 0.004902`**！）：
     - **`PMID 35922508`（*Nature* 2022，`10.1038/s41586-022-05030-3`，未撤稿无勘误；陈玉国第 15/16 资深作者，通讯曹义海）**：**三项独立 L1 铁证**——(a) `MOESM10::ED Fig.1m`（**结直肠癌 CRC** `CD45 4°C`）**9/10** 个 7 位有效数字被逐比特复制到 `ED Fig.1o`（**纤维肉瘤 Fibrosarcoma**），仅在第 6 行插入 1 格 `3928.117`，直接生成 *Nature* 正文 `P = 0.0006`；(b) `MOESM16::ED Fig.7a` 全部 4 组中 **57/60 格（12/24 只小鼠）** 由 3 只真实小鼠两两取 7 位精确算术中点 `M4=(M1+M2)/2, M5=(M2+M3)/2, M6=(M1+M3)/2` 人工合成，将样本量从 `n=3` 翻倍至 `n=6` 后执行 Tukey 检验（`P < 0.0001`）；(c) `MOESM8::Fig.5a` **20/24 行**存在精确与嵌套中点（达 6 位小数如 `0.039625`、`0.160125`、`0.676875`）+ Day 7 `30°C` 复制到 `4°C` + `n=5 vs 5` 却报告 `df=94`。
     - **`PMID 42860426`（*Signal Transduction and Targeted Therapy* 2026，`10.1038/s41392-026-02952-6`，未撤稿无勘误；陈玉国**共同通讯作者** Pos 17/18，一作徐靖 Xu Jing，共通讯曹义海）**：**跨物种鼠→人复制铁证 + 5 基因 6 位精确锁比**——(a) `Figure 1h`（**小鼠** SARS-CoV-2 肺组织 `CA9 IHC`，`A76:B83` 共 **16/16 格**）被逐字复制到 `Figure 6b`（**人类 COVID-19 患者**肺组织 `CA9 IHC`，`B4:C11`）；(b) `Figure 6c–f` 人类肺组织 5 个独立基因（`CA9`/`HIF1α`/`VEGFA`/`VEGFR2`/`VEGFR1`/`CD31`）RT-qPCR 呈全盘 6 位有效数字 `2×2` 笛卡尔锁比（`NI` 四基因共锁 `1.950544`，`Covid S1-4` 共锁 `1.032447`，`Covid S5-8` 五基因共锁 `0.576920`，`HIF1α NI` 精确 `2.000000×`，且 `Fig 6e VEGFR2 / Fig 6f VEGFR2_inc` 8/8 精确等于 `102.17598`）。
     - **`PMID 36759621`（*Nature Communications* 2023，`10.1038/s41467-023-36409-z`，未撤稿，2023-04-25 勘误 `10.1038/s41467-023-38092-6` 经核实仅补漏基金号，未触动任何图表/源数据；徐峰 Pos 10/13，末三位作者为齐鲁心内张澄/张运/张文程，C38 未覆盖）**：**三项独立 L1 铁证**——(a) `Fig 8D` NOTCH1 荧光素酶报告中 **4 整列（16 个 6 位有效数字）**跨不同启动子截短体及不同对照病毒整列复制（`-35 Ad-Sp1` == `-1923 Ad-GFP`；`-68/-398/-441 Ad-Sp1` == `-1055/-1516/-1923 Ad-Sp1`）；(b) `Fig S2B`（**B16 黑色素瘤**）与 `Fig S3B`（**MC38 结肠癌**）跨不同瘤种整行复制 **2 整行×6 只小鼠（12 格）**（Day 12 `dKO` `I6:N6` + Day 14 `CTR` `C7:H7`）；(c) `Fig 2A` vs `Fig 7` 视网膜分支点 `CTR+vehicle` **5/6 只小鼠**呈精确 `0.99755×` 比例重放（其余血管长度/尖端细胞数均完全不同）。
   - **新确诊 L2 级 Excel 源数据系统性伪重复：`1 / 18 (5.56%)`**（使 Hub C49-A L1+L2 达 **`4 / 18 (22.22%)`**，对比齐鲁独立基线 `0 / 29` 双侧 Fisher **`p = 0.01716`**！）：
     - **`PMID 36482111`（*Nature Metabolism* 2022，`10.1038/s42255-022-00697-4`，未撤稿无勘误；与 *STTT* 2026 同为一作徐靖 + 资深作者陈玉国 Pos 18/20 + 通讯曹义海）**：在 **9/10 份工作簿、24 张工作表的 85 列 RT-qPCR 数据**（含人类尸检样本 `Fig 4b` 与小鼠多组织面板，0 公式）中系统性出现 `v0/v2 == v1/v3` 至 6 位有效数字（`2×2` 目标基因×内参 Ct 笛卡尔配对，将 `n=2` 翻倍为 `n=4`、`n=4` 翻倍为 `n=8` 后执行 t 检验）；本报告严守零假阳性原则保守定级为 **L2**。
   - **Excel 阴性清白分母（诚实记录）**：**`14 / 18 (77.78%)`** 经人工逐表核验确认未发现 Excel L1/L2 异常（详见第四节）。
   - **Retraction Watch 与 XML 法证发现（Hub C49-A）**：
     - **已核实 RW 论文工厂撤稿 1 篇**：**`PMID 34527170`**（*Oxid Med Cell Longev* 2021-09-06 -> **2024-01-09 撤稿**，`10.1155/2021/3309944`，撤稿原因为 **`Paper Mill; Compromised Peer Review; Unreliable Results`**），**徐峰（第 10/12）** 与 **陈玉国（第 11/12 倒数第二资深作者）** 共同署名齐鲁医院急诊科！另有 `PMID 26807981`（*PLoS ONE* 2016，陈玉国）挂有活跃 **`Expression of Concern`** 及 10 篇 PubMed 勘误。
     - **未公开/失效 BioProject（L2）**：`PMID 40146000`（*Neural Regen Res* 2026，**陈玉国 & 徐峰共同通讯**）声明单细胞测序数据提交至 `PRJNA1147425`，实时核查 NCBI BioProject 与 SRA 均为 **`0` 条公开记录**。
     - **ICLAC HeLa 污染误认细胞系（2 篇 L2）**：`PMID 28944890`（*Mol Med Rep* 2017，使用 **`BGC-823`**）与 `PMID 35507914`（*Aging* 2022，使用 **`SGC-7901`**），张铭湘为中间合著者（非通讯，严禁连坐）。
   - **陈玉国跨集群累计画像（C38 + C49，0 重叠）**：结合 C38 已确诊的 3 篇 2024–2026 Nature 子刊 L1（`PMID 38862515`/`39179537`/`43052355`），齐鲁医院院长陈玉国已累计关联 **5 篇未撤稿 Nature 旗下 L1 论文**（*Nature* 2022、*Nat Commun* 2024 ×2、*STTT* 2026、*Nat Commun* 2026，占其 C38+C49 全部 10 篇 Nature 旗下源数据论文的 **50.0%**，对比齐鲁独立基线 `0/29` 双侧 Fisher **`p = 0.000438`**！）+ **1 篇 *Nat Metab* 2022 L2** + **1 篇 RW 论文工厂撤稿** + **1 篇 *PLoS ONE* 关注声明** + **1 项未公开 BioProject**。

2. **Hub C49-B（临床药学赵维 `Wei Zhao`，`zhao4wei2@hotmail.com`，3 篇 Excel / 10 份文件 + 65 篇 XML）**：
   - **Excel 源数据全部清白**：排除触发种子 `PMID 41888515` 后，其非重叠组合主体为临床药代动力学（PopPK/PBPK）与新生儿临床试验（171/174 篇无开放 `.xlsx`，已完整登记入 `need_institutional_pdf.csv`）。已采集的 **`3 / 3 (100.0%)` 篇 Excel 论文（10 份文件）均核实 CLEAN**（**0 篇 L1，0 篇 L2**；6 条中文批注均为正常变量缺失说明）。
   - **RW 撤稿数 = `0`**（山东地区 5 条同名 `Wei Zhao` 撤稿经逐条核验全部为非药学同名学者，含免疫学赵伟 JBC 2010、滨州医大×2、青大附院、山东肿瘤医院）。
   - **ClinicalTrials.gov v2 实时核查（15 条 NCT 编号）**：**14 / 15 精准吻合**；发现 **1 例实证 L2 临床试验注册号错配**——**`PMID 41398483`**（2025 *Drugs in R&D*，`10.1007/s40268-025-00528-3`，**赵维共同通讯**，研究麻醉药 **ET-26** 在轻中度肾损伤受试者中的 PK/PD）文末标注临床试验编号 `NCT05789342`，但 ClinicalTrials.gov 实时记录证实 `NCT05789342` 实为江西青峰药业抗流感药 **GP681（玛舒拉沙韦 / suraxavir marboxil）** 在健康受试者中的 DDI 试验（赵维另一篇 2025 论文 `PMID 41550640` 引用正确）。

---

## 二、分中心（Per-Hub）队列统计与 Fisher 精确检验

| 中心（Hub） | 消歧总数 (2016-26) | 重叠剔除 (C14/C38x/C38xml/C2) | 非重叠清洁池 | Excel 审计论文 (文件) | 新确诊 L1 (Excel) | 新确诊 L2 (Excel) | Excel CLEAN | L1 率 | L1+L2 率 | PMC XML | XML L2 实证 | RW 确诊撤稿 | 需机构 PDF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hub C49-A** (陈玉国/徐峰/张铭湘) | 321 | 1 / 6 / 8 / 1 | 304 | 18 (54) | **3** | **1** | 14 | **16.67%** | **22.22%** | 151 | 3 (1 PRJNA + 2 ICLAC) | **1** (+1 EoC, 10 Err) | 286 |
| **Hub C49-B** (临床药学赵维) | 175 | 1 / 0 / 0 / 0 | 174 | 3 (10) | **0** | **0** | 3 | **0.00%** | **0.00%** | 65 | 1 (NCT 错配) | **0** (2 Err) | 171 |
| **集群 C49 合计** | **496** | **2 / 6 / 8 / 1** | **478** | **21 (64)** | **3** | **1** | **17** | **14.29%** | **19.05%** | **216** | **4** | **1** | **457** |

### 对比 C14 齐鲁医院严格独立他室基线（`0 / 29 = 0.00%` L1）Fisher 精确检验
- **Hub C49-A 全量 Excel L1（`3 / 18`） vs 齐鲁独立基线（`0 / 29`）**：`OR = ∞`，双侧 **`p = 0.05032`**
- **Hub C49-A 全量 Excel L1+L2（`4 / 18`） vs 齐鲁独立基线（`0 / 29`）**：`OR = ∞`，双侧 **`p = 0.01716`**（显著富集！）
- **Hub C49-A Nature 旗下 `10.1038/` 源数据 L1（`3 / 7 = 42.86%`） vs 齐鲁独立基线（`0 / 29`）**：`OR = ∞`，双侧 **`p = 0.004902`**（高度显著！）
- **C49 合并全量 Excel L1（`3 / 21 = 14.29%`） vs 齐鲁独立基线（`0 / 29`）**：`OR = ∞`，双侧 **`p = 0.06786`**；L1+L2（`4 / 21 = 19.05%`）双侧 **`p = 0.02599`**
- **Hub C49-B 临床药学赵维非重叠 Excel L1（`0 / 3`） vs 齐鲁独立基线（`0 / 29`）**：`p = 1.0000`（无差异）
- **跨集群参考（陈玉国 C38 + C49 累计 Nature 旗下源数据 L1：`5 / 10 = 50.0%` vs 齐鲁独立基线 `0 / 29`）**：`OR = ∞`，双侧 **`p = 0.0004377`**

---

## 三、全部新确诊 L1 / L2 异常逐案法证档案（0% 假阳性）

### [C49-A-L1-01] L1 · Nature (2022) — `PMID 35922508`
- **标识符**：DOI `10.1038/s41586-022-05030-3` | PMCID `PMC9365697` | 勘误状态：NO
- **目标 PI 与角色**：Yu-Guo Chen (Pos 15/16 senior author; Corresp: Yihai Cao) | 一作：Takahiro Seki | 通讯：Yihai Cao (Karolinska Institutet); Yuguo Chen Pos 15/16
- **基金号**：`250021 (PubMed XML)` | `core.xml creator`：`Takahiro Seki; sisixie`
- **定位**：文件 `41586_2022_5030_MOESM10_ESM.xlsx; MOESM16_ESM.xlsx; MOESM8_ESM.xlsx` | 工作表/位置：`MOESM10::ED Fig.1m!B4:B13 vs ED Fig.1o!N4:N13; MOESM16::ED Fig.7a!B2:Y6; MOESM8::Fig.5a!B3:K32` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**Cross-cancer-model verbatim clone (CRC->Fibrosarcoma 9/10) + Synthetic pairwise-midpoint sample-size doubling (57/60 cells, n=3->n=6) + Nested midpoints & impossible df=94**
- **逐格核验证据**：(1) MOESM10 (0 formulas): ED Fig.1m (Colorectal Cancer CRC, CD45 4°C, B4:B12 = [9314.092, 5610.769, 5043.824, 3389.271, 2866.129, 2810.756, 3104.146, 4252.085, 3438.032]) copied bit-for-bit (9/10 7-sig-fig values) into ED Fig.1o (Fibrosarcoma, CD45 4°C, N4:N5 & N7:N13) with 1 inserted cell N6=3928.117, driving P=0.0006; (2) MOESM16::ED Fig.7a (0 formulas): ALL 4 groups (30°C-WT 15/15, 4°C-WT 15/15, 30°C-Ucp1-/- 15/15, 4°C-Ucp1-/- 12/15 -> 57/60 cells across 12/24 mice!) synthesized via exact 7-sig-fig pairwise midpoints M4=(M1+M2)/2, M5=(M2+M3)/2, M6=(M1+M3)/2 (e.g. Day 10 30°C-WT: 101.6055=avg(101.9306,101.2804), 101.6457=avg(101.2804,102.0109), 101.9708=avg(101.9306,102.0109)), doubling n=3->6 before Tukey test (P<0.0001, P=0.0044, P=0.0009); (3) MOESM8::Fig.5a (0 formulas): 20/24 rows contain exact & nested midpoints up to 6 decimals (0.039625, 0.065625, 0.160125, 0.282125, 0.676875) + Day 7 30°C-Vehicle cloned into 4°C-Vehicle + impossible df=94 for n=5 vs 5 mice.

### [C49-A-L1-02] L1 · Signal Transduction and Targeted Therapy (2026) — `PMID 42860426`
- **标识符**：DOI `10.1038/s41392-026-02952-6` | PMCID `PMC13655177` | 勘误状态：NO
- **目标 PI 与角色**：Yu-Guo Chen (CO-CORRESPONDING, Pos 17/18; co-corresp Yihai Cao) | 一作：Xu Jing | 通讯：Yuguo Chen (Qilu Hospital SDU); Yihai Cao (Karolinska / Oujiang Lab)
- **基金号**：`232684; 200734; 2-1329/2024; 2020-03427; 2020-06121; 2019-01502; 2021-06122` | `core.xml creator`：`Microsoft Office User`
- **定位**：文件 `41392_2026_2952_MOESM2_ESM.xlsx` | 工作表/位置：`Figure 1!A76:B83 vs Figure 6!B4:C11; Figure 6!B16:F21, B28:B35, B40:F47, B52:F59` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**Cross-species Mouse-to-Human verbatim copy-paste (16/16 cells) + 6-sig-fig multi-gene RT-qPCR ratio-locked sample doubling + 102.176x exact clone**
- **逐格核验证据**：(1) Cross-species copy-paste (0 formulas): Figure 1h (Murine SARS-CoV-2 lung CA9 IHC, A76:B83: NI=[0.072,0.068,0.101,0.089,0.081,0.08,0.04,0.096], SARS-CoV-2=[0.905,0.866,0.782,1.123,0.745,0.77,0.871,0.787]) copied 16/16 bit-exact into Figure 6b (Human COVID-19 patient lung tissues CA9 IHC, B4:C11) despite PMC captions explicitly specifying murine model (Fig 1) vs human patient lungs (Fig 6); (2) Human lung RT-qPCR (Figure 6c-f, 0 formulas): across 5 independent genes (CA9, HIF1a, VEGFA, VEGFR2, VEGFR1, CD31), samples obey 6-sig-fig 2x2 Cartesian ratio-locks: NI S1/S3=S2/S4=1.950544 across CA9/HIF1a/VEGFR2/VEGFR1 (plus HIF1a NI S2=2.000000*S1 & S4=2.000000*S3), Covid S1/S3=S2/S4=1.032447 across CA9/HIF1a/VEGFR2, Covid S5/S7=S6/S8=0.576920 across ALL 5 genes, AND Fig 6e VEGFR2 / Fig 6f VEGFR2_inc = 102.17598 exact across all 8/8 Covid samples.

### [C49-A-L1-03] L1 · Nature Communications (2023) — `PMID 36759621`
- **标识符**：DOI `10.1038/s41467-023-36409-z` | PMCID `PMC9911748` | 勘误状态：YES (Grant-number-only Author Correction 10.1038/s41467-023-38092-6; Source Data untouched)
- **目标 PI 与角色**：Feng Xu (Pos 10/13; bridges to Qilu Cardiology Yun Zhang, Cheng Zhang, Wencheng Zhang) | 一作：Hanlin Lu | 通讯：Wencheng Zhang (Qilu Hospital Cardiology; senior co-authors Yun Zhang & Cheng Zhang)
- **基金号**：`ZR2020JQ30; 81970198; 81970366; 82030051; 2021YFA1301102 (from Author Correction)` | `core.xml creator`：`(empty)`
- **定位**：文件 `41467_2023_36409_MOESM4_ESM.xlsx` | 工作表/位置：`Figure 8!AG5:AZ8; supplement Fig 2!C7:N7,I6:N6 vs supplement Fig 3!C7:N7,I6:N6; Figure 2!J4:J9 vs Figure 7!Y4:Y9` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**4 promoter-construct columns cloned verbatim (16 6-sig-fig cells, incl. Ad-Sp1->Ad-GFP) + Cross-tumor-line B16 melanoma==MC38 colon cancer (2 full 6-mouse rows) + 5/6 retinal branch-point x0.99755 rescaling**
- **逐格核验证据**：(1) Figure 8::Fig 8D NOTCH1 luciferase (0 formulas): 4 complete 4-replicate columns (16 6-sig-fig values) cloned verbatim across different promoter deletions & viruses: AG5:AG8 (-35 Ad-Sp1)==AZ5:AZ8 (-1923 Ad-GFP) [1.028933,0.912665,0.980296,0.992820]; AJ==AS (-68 vs -1055 Ad-Sp1) [0.063521,0.066464,0.084533,0.083365]; AM==AV (-398 vs -1516 Ad-Sp1) [0.071206,0.073662,0.074951,0.076143]; AP==AY (-441 vs -1923 Ad-Sp1) [0.07714,0.07838,0.070476,0.069844]; (2) supplement Fig 2 (Fig S2B B16 melanoma) == supplement Fig 3 (Fig S3B MC38 colon cancer): TWO full 6-mouse rows copied bit-exact across different tumor cell lines: Day 12 dKO I6:N6 [0.064,0.158,0.098,0.075,0.134,0.195] AND Day 14 CTR C7:H7 [0.451,0.376,0.408,0.433,0.624,0.578]; (3) Figure 2!J4:J8 (CTR+vehicle ACEI) vs Figure 7!Y4:Y8 (CTR+vehicle DAPT): 5/6 retinal branch-point values rescaled by exact 0.99755x ([104.2,117.74,79.17,85.52,130.9] -> [103.95,117.45,78.97,85.31,130.58]) while all other metrics on same retinas differ.

### [C49-A-L2-01] L2 · Nature Metabolism (2022) — `PMID 36482111`
- **标识符**：DOI `10.1038/s42255-022-00697-4` | PMCID `PMC9771808` | 勘误状态：NO
- **目标 PI 与角色**：Yu-Guo Chen (Pos 18/20 senior author; Corresp: Yihai Cao; First: Xu Jing) | 一作：Xu Jing | 通讯：Yihai Cao (Karolinska Institutet); Yuguo Chen Pos 18/20
- **基金号**：`未在 PubMed XML 列出` | `core.xml creator`：`高隽`
- **定位**：文件 `9/10 workbooks (MOESM3,5,6,7,8,9,10,11,12_ESM.xlsx)` | 工作表/位置：`85 RT-qPCR columns across 24 sheets (1e,1g,1i,3b,4b,EF1c,EF1e,EF2a,EF2b,EF3e-g,EF4c-e,EF5c-e,EF5i-k,EF5m,EF6c-d)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**Systemic 2x2 Cartesian qPCR pseudoreplication / sample-size doubling (v0/v2==v1/v3 to 6 sig figs across 85 columns)**
- **逐格核验证据**：Same first author (Xu Jing) and senior team (Yuguo Chen & Yihai Cao) as STTT 2026 L1 PMID 42860426. 85 RT-qPCR columns across 24 sheets in 9/10 workbooks (0 formulas) obey exact 6-sig-fig ratio-locks v0/v2==v1/v3 (e.g. EF5m UCP1 4D & COX4 4D both share 0.916270; human autopsy Fig 4b M5:M8 & P5:P8 share 0.961458, N5:N8 & Q5:Q8 share 1.690427; EF1c K5:K8 exact 0.500000), consistent with taking all 2x2 Cartesian pairings of 2 target Ct wells x 2 reference Ct wells to double reported n (n=2->4, n=4->8) prior to unpaired t-tests. Conservatively tiered L2 (distinct from L1 cross-species/cross-model fabrication).

### [C49-A-XML-L2-01] L2 · Neural Regeneration Research (2026) — `PMID 40146000`
- **标识符**：DOI `10.4103/nrr.nrr-d-24-01269` | PMCID `PMC12184995` | 勘误状态：NO
- **目标 PI 与角色**：Yu-Guo Chen (CO-CORRESPONDING) & Feng Xu (CO-CORRESPONDING) | 一作：Tangxing Jiang | 通讯：Yunyun Guo; Yuguo Chen; Feng Xu (Qilu Hospital Emergency Medicine)
- **基金号**：`未在 PubMed XML 列出` | `core.xml creator`：`N/A (XML)`
- **定位**：文件 `Hub_C49A_Qilu_President_Chen_PMID40146000_PMC12220692.xml` | 工作表/位置：`Data Availability Statement (PRJNA1147425)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**Non-public / Unreleased NCBI BioProject Accession (PRJNA1147425)**
- **逐格核验证据**：Article Data Availability states single-cell RNA-seq data were submitted to NCBI SRA under BioProject PRJNA1147425 (https://dataview.ncbi.nlm.nih.gov/object/PRJNA1147425). Live NCBI E-utilities queries on both db=bioproject and db=sra return 0 public records.

### [C49-A-XML-L2-02] L2 · Molecular Medicine Reports (2017) — `PMID 28944890`
- **标识符**：DOI `10.3892/mmr.2017.7576` | PMCID `PMC5647021` | 勘误状态：NO
- **目标 PI 与角色**：Ming-Xiang Zhang (middle co-author; Corresp: De-Shan Liu) | 一作：Zhong-Kuan Lyu | 通讯：De-Shan Liu (Dept. of TCM, Qilu Hospital SDU)
- **基金号**：`未在 PubMed XML 列出` | `core.xml creator`：`N/A (XML)`
- **定位**：文件 `Hub_C49A_Qilu_President_Chen_PMID28944890_PMC5865884.xml` | 工作表/位置：`Methods & Results (BGC823 / BGC-823 cells)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**ICLAC Misidentified Cell Line (BGC-823 = HeLa contamination)**
- **逐格核验证据**：Uses BGC823 (ICLAC Register confirmed HeLa-contaminated misidentified cell line) as primary gastric cancer model for proliferation, migration, and invasion assays.

### [C49-A-XML-L2-03] L2 · Aging (2022) — `PMID 35507914`
- **标识符**：DOI `10.18632/aging.204051` | PMCID `PMC9134946` | 勘误状态：NO
- **目标 PI 与角色**：Ming-Xiang Zhang (middle co-author; Corresp: Wenbin Yu) | 一作：Danping Sun | 通讯：Wenbin Yu (Qilu Hospital SDU)
- **基金号**：`未在 PubMed XML 列出` | `core.xml creator`：`N/A (XML)`
- **定位**：文件 `Hub_C49A_Qilu_President_Chen_PMID35507914_PMC9134943.xml` | 工作表/位置：`Results / Fig 2D (SGC-7901 cells)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**ICLAC Misidentified Cell Line (SGC-7901 = HeLa contamination)**
- **逐格核验证据**：Uses SGC-7901 (ICLAC Register confirmed HeLa-contaminated misidentified cell line) as a gastric cancer cell line model alongside GES-1/HGC-27/NCI-N87/SNU-1. (Note: its 3 open RNA-seq Excel files were verified CLEAN of Excel L1 fabrication.)

### [C49-B-XML-L2-01] L2 · Drugs in R&D (2025) — `PMID 41398483`
- **标识符**：DOI `10.1007/s40268-025-00528-3` | PMCID `PMC12756201` | 勘误状态：NO
- **目标 PI 与角色**：Wei Zhao (Clinical Pharmacy, CO-CORRESPONDING) | 一作：Fan Yang | 通讯：Yi Zheng; Xiao-Ran Yang; Wei Zhao (Clinical Pharmacy, Qilu Hospital / SDU)
- **基金号**：`2023YFC2706100; NO.tstp20230660; 82425054; 82273784` | `core.xml creator`：`N/A (XML)`
- **定位**：文件 `Hub_C49B_Clinical_Pharmacy_Wei_Zhao_PMID41398483_PMC12756201.xml` | 工作表/位置：`Declarations / Trial Registration (NCT05789342)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**Misattributed ClinicalTrials.gov Identifier (ET-26 renal trial cites GP681/suraxavir marboxil DDI NCT05789342)**
- **逐格核验证据**：Paper reports PK/PD and safety of anesthetic ET-26 in mild-to-moderate renal impairment (NMPA CTR20233783), but registers 'Clinical Trial registration identifier: NCT05789342'. Live ClinicalTrials.gov v2 API confirms NCT05789342 is an unrelated Phase I drug-drug interaction study of anti-influenza drug GP681 (suraxavir marboxil, sponsor Jiangxi Qingfeng Pharmaceutical, n=54 healthy volunteers), which Wei Zhao's own separate 2025 PBPK paper (PMID 41550640, Pharm Sci Adv) cites correctly. All 14 other Hub C49-B NCT IDs matched ClinicalTrials.gov cleanly.

---

## 四、假阳性剔除明细与诚实 CLEAN 阴性分母（共 6,692 条原始告警 -> 0% FP）

本次对 21 篇论文 / 64 份工作簿产生的 **6,692 条原始自动化告警**（含 63 份 `.xlsx` 的 6,652 条及 `PMID 33547300` `.xls` 的 40 条）实施了 100% 逐格/逐机制人工核验，明确剔除以下全部良性工程与生物学假阳性：
1. Layer D6 raw IEEE-754 float artifact (25 raw alerts): trailing '...99999' from binary float representation (e.g. 0.2499999999999) inflated digit '9' to 24-37%. Re-tested using Python shortest round-trip decimal formatting: remaining biases confirmed as 0.025 metabolic-cage sensor quantization in PMID 36482111 (2k/EF4h) and small-n/calibration grids in PMID 38977723 -> 0 keyboard-mashing FPs.
2. PMID 36482111 (Nat Metab 2022) food intake 2b & Ext Fig 3a: 3 identical columns per cage reflect co-housed 3 mice/cage total divided by 3 (e.g. 2.866667 = 8.6/3); 2k & EF4h reflect 0.025 g metabolic-cage step quantization -> rejected as benign (only its 85-column 2x2 Cartesian qPCR ratio-lock was retained as L2).
3. PMID 35922508 (Nature 2022) ED Fig.5a vs ED Fig.5d: exact 0.764525 slope reflects benign normalization of fasting glucose (mean 130.8 mg/dL) to % of baseline mean in GTT t=0 -> rejected as benign (only ED Fig.1m==1o CRC/Fibrosarcoma clone, ED Fig.7a 57/60 midpoints, and Fig.5a 20/24 midpoints/df=94 retained as L1).
4. PMID 32709869 (Nat Commun 2020): Fig 1b/1c/1d/1e share the same multi-arm E0771-vector vehicle control group; Fig 3 fractions (k/242, k/237) reflect integer cell-count percentages -> verified CLEAN.
5. PMID 33547300 (Nat Commun 2021, converted .xls): Table 1 patient BMI & Fig 2 PaO2/FiO2 legitimately replotted in Supp Fig 4 & Supp Fig 5 -> verified CLEAN.
6. PMID 38977723 (Nat Commun 2024): Fig 3g KEGG Impact column uses fixed MetaboAnalyst pathway topology scores across CV death/HF/MI-stroke; Supp Data 5 isomers (2- vs 4-Hydroxyphenylacetic acid) share exact m/z -> verified CLEAN.
7. PMID 41025841 (CNS Neurosci Ther 2025): Mendelian randomization GWAS exposure SNPs shared across outcome tables + algebraic F=R2*(N-2)/(1-R2) identity -> verified CLEAN.
8. PMID 41665703 (Transl Stroke Res 2026): KEGG RichFactor vs FoldEnrichment algebraic identity + identical gene-count rows -> verified CLEAN.
9. PMID 40784924 (CMBL 2025), PMID 35507914 (Aging 2022, Excel only), PMID 42626783 (Circ Res 2026, 2 empty hidden spacer rows 35 & 37), PMID 34917613 (Front Cell Dev Biol 2021, EigenIndex integers) -> verified CLEAN.
10. Excel comments (6/6 in Hub C49-B PMID 34041714): benign Chinese column definitions ('出生体重', '胎龄 0代表数据缺失', etc.) -> verified CLEAN.
11. Clinical trial registry sharing: NCT02536677 (EMPACT, 4 papers) & NCT04044066 (BIPass, 2 papers) verified legitimate prospective registries; N=129 subgroup overlap across EMPACT & BIPass benign; 14/15 Hub C49-B NCT IDs verified accurate on ClinicalTrials.gov (only PMID 41398483 misattributed NCT05789342 -> L2).

### 经人工核验确认 Excel CLEAN 的 17 篇非重叠论文
| Hub | PMID | 年份 | 期刊 | DOI | 工作簿数 | 目标 PI |
|---|---:|---:|---|---|---:|---|
| Hub_C49A | 32709869 | 2020 | Nature communications | `10.1038/s41467-020-17525-6` | 1 | Yu-Guo Chen |
| Hub_C49A | 35507914 | 2022 | Aging | `10.18632/aging.204051` | 3 | Ming-Xiang Zhang |
| Hub_C49A | 35782311 | 2022 | Resuscitation plus | `10.1016/j.resplu.2022.100259` | 1 | Feng Xu, Yu-Guo Chen |
| Hub_C49A | 37610263 | 2023 | Environmental health perspectives | `10.1289/ehp11841` | 1 | Yu-Guo Chen |
| Hub_C49A | 38977723 | 2024 | Nature communications | `10.1038/s41467-024-50125-2` | 2 | Feng Xu, Yu-Guo Chen |
| Hub_C49A | 40784924 | 2025 | Cellular & molecular biology letters | `10.1186/s11658-025-00768-w` | 1 | Feng Xu, Ming-Xiang Zhang |
| Hub_C49A | 40913417 | 2025 | FASEB journal : official publication of the Federation of American Societies for Experimental Biology | `10.1096/fj.202501823r` | 1 | Yu-Guo Chen |
| Hub_C49A | 41025841 | 2025 | CNS neuroscience & therapeutics | `10.1111/cns.70617` | 5 | Ming-Xiang Zhang |
| Hub_C49A | 41437945 | 2026 | Resuscitation plus | `10.1016/j.resplu.2025.101170` | 1 | Feng Xu, Yu-Guo Chen |
| Hub_C49A | 41665703 | 2026 | Translational stroke research | `10.1007/s12975-026-01419-8` | 7 | Ming-Xiang Zhang |
| Hub_C49A | 41675157 | 2025 | iMetaOmics | `10.1002/imo2.70022` | 2 | Yu-Guo Chen |
| Hub_C49A | 41734032 | 2026 | JCI insight | `10.1172/jci.insight.197555` | 2 | Feng Xu, Yu-Guo Chen |
| Hub_C49A | 42626783 | 2026 | Circulation research | `10.1161/circresaha.126.328454` | 1 | Yu-Guo Chen |
| Hub_C49B | 34041714 | 2021 | Clinical pharmacokinetics | `10.1007/s40262-021-01033-x` | 1 | Wei Zhao (Clinical Pharmacy) |
| Hub_C49B | 34917613 | 2021 | Frontiers in cell and developmental biology | `10.3389/fcell.2021.765578` | 7 | Wei Zhao (Clinical Pharmacy) |
| Hub_C49B | 38575196 | 2024 | Aging | `10.18632/aging.205706` | 2 | Wei Zhao (Clinical Pharmacy) |
| Hub_C49A | 33547300 | 2021 | Nature communications | `10.1038/s41467-021-21085-8` | 1 | Feng Xu, Yu-Guo Chen |

---

## 五、XML 深度审计（Statcheck / GEO-SRA / ICLAC / 临床试验）与待机构访问清单

- **Statcheck**：扫描全部 216 篇 PMC XML（Hub A = 151，Hub B = 65），0 篇以标准 APA `(df)` 元组报告 NHST（临床与转化医学论文普遍直接报告 P 值或均值±SD），故 `0` 条决断性矛盾。
- **GEO / SRA 数据可得性**：实时核验 21 个唯一 GSE（**21/21 公开**）与 3 个唯一 PRJNA（**2/3 公开，1/3 未公开：`PRJNA1147425` in `PMID 40146000`**）。Hub A 有 9/17 篇组学论文缺少公共库编号（1 篇仅称 `upon reasonable request`）；Hub B 有 2/3 篇缺少编号（1 篇 `upon reasonable request`）。
- **需机构 PDF 核查清单**：457 篇无开放 Excel 源数据的非重叠论文（Hub A = 286 篇，Hub B = 171 篇）已全部完整导出至 `need_institutional_pdf.csv`，供后续合法机构订阅 PDF 图像/表格复核。
