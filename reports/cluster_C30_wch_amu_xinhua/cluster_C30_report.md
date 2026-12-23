# 临床旗舰杰青课题组集群扩展核查报告（Cluster C30：川大华西医院 / 陆军医大西南医院 / 上海交大新华医院 / 川大华西口腔医院）

> **核查时间（UTC）**：2026-12-15T19:30:57Z  
> **核查原则**：100% 合法公开源（PubMed / AWS S3 `pmc-oa-opendata` / 出版商公开 ESM / 公共组学库）、严格剔除全部 4 篇先验种子论文、严格作者消歧（0 同名误归）、100% 人工逐单元格原始工作簿复核（0% 假阳性）、如实披露各课题组洁净分母与作者顺位责任界定（杜绝连坐）。

## 一、执行摘要与核心指标总览（严格剔除 4 篇先验种子）

本次集群扩展专项（**Cluster C30**）围绕前期高产出线索涉及的 **4 个临床附属医院旗舰杰青课题组**（2016–2026 完整发表组合）开展多模态数据取证审计，并在统计新增结果时**严格剔除全部 4 篇先验种子论文**（`PMC11437176`、`PMC12695644`、`PMC12216703`、`PMC11473147`）：

| 核心指标 | C30-A 华西医院 (`82425054`) | C30-B 西南医院 (`82325008`) | C30-C 新华/浙大 (`82125005`) | C30-D 华西口腔 (`82125006`) | **总计（净新增）** |
|---|---:|---:|---:|---:|---:|
| 严格消歧非种子论文数 | 241 (97 R1 + 144 R2) | 67 (60 R1 + 7 R2) | 61 (57 R1 + 4 R2) | 179 (全 R1) | **548** (393 R1 + 155 R2) |
| 付费墙 Ring-1 登记数（无 PMCID） | 60 | 23 | 18 | 74 | **175** |
| 具备 PMCID 论文数 | 135 | 43 | 42 | 105 | **325** |
| OA 全文 XML 审计数 | 127 | 40 | 37 | 89 | **293** |
| 含 Excel 论文数 / 工作簿总数 | 14 / 46 | 4 / 14 | 8 / 25* | 17 / 66 | **43 / 151** (145管线+6 ZIP解压) |
| **人工复核洁净（CLEAN）论文 / 工作簿** | **12 / 44** | **3 / 13** | **7 / 24** | **15 / 64** | **37 / 145** |
| **新增实锤 L1 Excel/表格异常（总计）** | **2** (1主责R2 + 1合作R2) | **1** (1主责R1通讯) | **1** (1中间合作作者) | **2** (1主责R1通讯 + 1中间合作) | **6（3主责通讯 + 3合作作者）** |
| 新增实锤已撤稿（Retraction Watch） | 0 | **1** (R2 Wensheng Chen) | 0 | 0 | **1** |
| 非种子勘误记录（PubMed Errata） | 4 | 0 | 3 | 6 | **13** |
| 全文 `statcheck` 决策翻转错误 | 0 (25项检验,5处微小舍入) | 0 | 0 | 0 | **0** |
| 公共组学库实时可用率（GEO/SRA/PRIDE/iProX/GSA） | 53/53 (A+B+C合并) | 见左 | 见左 | 59/59 | **111/111 (100.0% 公开或受控存在)** |

> \*注：`C30-C` 含 `PMC13469093`（*EMBO Mol Med* 2026，Agent 3 Wave-2 已查获 `TBX2` 引物错配）自 `MOESM8` ZIP 包手工解压核验的 6 个真实 `.xlsx` 工作簿（另含 8 个 `.csv` 原表），全部核验为 Excel-CLEAN。在自动化初筛标出的 **79** 个候选工作簿中，经人工逐格对照原始表格与图注，共排除 **73** 个良性假阳性（共享对照、量化分数、Seurat/KEGG 并列值、良性公式选区笔误等），最终确认 **6 项零假阳性（0% FP）L1 实锤**。

### 核心突破性发现速览
1. **【主责通讯 L1 × 3 — 同课题组/同指纹复发实锤】**：
   - **`C30-B-L1-01`（西南医院 `Jin Chai` 柴进，末位通讯 29/29，杰青 `82325008` 明确资助）**：2026 *Nature Communications* (`PMC13128959`) 3 个主图相关性面板（`Fig4L`, `Fig5D`, `Fig5K`）将同一批小鼠的基因/cAMP 数值**拆散重排配对**，将原本负相关且无显著性（`r = -0.3148, -0.0603, -0.1654, -0.4928`）强行翻转为显著正相关（`r = +0.8177, +0.8747, +0.8835, +0.8640`），且在 `Fig5I` 同批 6 只小鼠内部暴露 `EGR1 vs EGR2/EGR3` 相关方向从负翻正的铁证；叠加 `Fig6L`/`FigS6C`/`FigS4D` 跨实验组 9 位小数精确克隆（`1.452220077` 出现 5 次、`1.248818853` 出现 4 次）。与种子论文 `PMC12695644`（*Nat Genet* 2025）构成同一杰青团队**双顶刊实锤**。
   - **`C30-D-L1-01`（华西口腔 `Quan Yuan` 袁泉，末位唯一通讯 16/16，优青 `81722014` 资助）**：2020 *Nature Communications* (`PMC7645772`) `Supplementary figure2` 中，老年鼠（0w–4w）与 2–6 月龄成年鼠（0m–4m）两个独立队列体重数据存在 **5/6 连续精确 `-10.00 g`（第 6 只 `-14.00 g`）恒定平移**，且全表 **39/60（65.0%）** 单元格在对应时间点行共享完全相同的 `.xx` 百分位小数（精确二项检验 $P = 1.96 \times 10^{-33}$，零公式）。与 Agent 12 查获的 2024 *JCI*（`82125006`）Excel L1 及 Agent 3 查获的双篇 2024 *Adv Sci* siRNA 错配构成跨年份跨模态链条。
   - **`C30-A-L1-01`（华西医院 Ring-2 `Zhenhua Shao` 邵振华，末位通讯 14/14，系种子论文 `PMC11437176` 与柯博文共同通讯作者）**：2022 *Nature Communications* (`PMC8758724`) `Figure S6b` 复现了与 2024 种子论文 `PMC11437176` **完全相同的 `F6_SYM_TRIPLICATE_OFFSET`（`[M, M-δ, M+δ]`）人工合成三复孔指纹**：15/16 组精确零残差对称（$P < 10^{-60}$），唯一不对称的第 16 组暴露人工录入笔误（`-1.95` 误替 `-1.85`），而同工作簿对照表 `Figure3d` 为 0/15 对称。**高度值得注意的是**：种子 PI `Bowen Ke` 本人其余 25 个工作簿（含 2026 *Nature* 全部 14 个 Source Data）均核验 **CLEAN**。
2. **【合作作者 L1 × 3 — 严格区分通讯主责，绝不张冠李戴】**：
   - **`C30-C-L1-01`（`Li Zhang` 新华医院，第 13/18 位中间合作作者；通讯/末位为复旦大学 `Cheng-Chao Ruan`）**：2024 *Nature Communications* (`PMC10914760`) `Figure S5D` 体外共培养与 `Figure 2H` 体内鼠心存在 **36/36 个 6 位小数逐字节完全克隆**，且 `Figure 2H` 与 `Figure 6F` 共 25 列存在系统性“前 3 行高精度 → 后 4 行 1–2 位小数补样”断层。**`Li Zhang` 通讯的其余非种子论文及 `Min Jin` 全部非种子工作簿均核验 CLEAN。**
   - **`C30-D-L1-02`（`Quan Yuan` 华西口腔，第 14/18 位中间合作作者；通讯为中山大学 `Demeng Chen` 等）**：2023 *JCI* (`PMC10575729`) 两个临床 HNSCC 队列存在 **50/51（98.0%）分段恒定整数平移**（`Cohort 1`，$P < 10^{-80}$）及连续分段整数加减生成 `Cohort 2`。
   - **`C30-A-L1-02`（华西医院麻醉科 Ring-2 `Jin Liu` 第 10/12 位作者；通讯为同科 `Chan Chen`）**：2026 *Anesthesiology* (`PMC13537500`) 两对主回归与声称的“2 年滞后期敏感性分析”补充表（`ST23 == ST29` 620 格、`ST34 == ST38` 648 格）共 **1,268/1,268 个 15 位浮点格 100.00% 整表克隆**（仅表头 A1 不同）。
3. **【Ring-2 已撤稿实锤 × 1】**：西南医院消化内科 `Wensheng Chen`（与 `Jin Chai` 核实存在 6 次直接合著）末位通讯论文 `PMC7468407`（*Drug Des Devel Ther* 2020）已于 2024-08-23 因数据抄袭及无法提供原始数据/图像正式撤稿。

## 二、研究范围、严苛消歧与四重取证方法学

1. **严苛作者消歧（0 同名误归）**：对常见中文拼音姓名（尤其是 `Li Zhang`、`Jin Liu`、`Quan Yuan`）实施“机构关键词 + 科室/合作者网络 + 基金号/ORCID”三重硬约束；人工抽检确认 `Li Zhang` 涵盖其现单位**上海交通大学医学院附属新华医院心内科**及曾任职单位**浙江大学医学院附属第一医院心内科**（与 `Qishan Chen` 等固定合作），共剔除 66 篇同名异人或时间窗外记录，实现 0 误归。
2. **全公开多源合法资产采集**：通过 AWS S3 `pmc-oa-opendata`（零限流）及出版商开放获取 ESM 链接采集 293 篇 OA XML 与 151 个原始 Excel 工作簿（含 145 个自动管线工作簿 + `PMC13469093` 6 个 ZIP 解压 `.xlsx` 及 8 个 `.csv`）；对 175 篇无 PMCID 的付费墙 Ring-1 论文不作任何绕过，全部规范登记至 `need_institutional_pdf.csv`。
3. **六大取证检测引擎并联运行（全部重计算在 R2 服务器执行）**：
   - `excel_forensics.py` v1.1（纵向+横向精确克隆、恒定偏移、线性变换、隐藏工作表、公式缓存不匹配）；
   - `excel_formula_rng_hunter.py`（OOXML `<f>` 公式扫描、`RAND`/`RANDBETWEEN`、硬编码乘数、外部链接、`F5_SEQ6` 键盘连续小数、`F6_SYM_TRIPLICATE_OFFSET` 对称三复孔 `[M, M±δ]`）；
   - 专项定制检测器 `C1–C5`（跨表高精数值克隆与小鼠重排配对、小数精度断层、分段恒定整数偏移、百位小数碰撞检验、整表克隆检测）；
   - `stat_forensics.run_statcheck`（293 篇 OA XML 统计检验一致性复核）；
   - Retraction Watch SQLite + PubMed `CommentsCorrectionsList` 撤稿/关注/勘误交叉核验；
   - 111 个唯一公共组学登录号（GEO/SRA/BioProject/PRIDE/iProX/GSA/dbGaP）实时 API 可用性探测。

## 三、按课题组 / PI 的洁净分母与核查明细表（杜绝连坐）

| 子集群 | 层级 | PI / 学者 | 杰青基金 | 单位与角色 | 新增论文 | 付费墙R1 | XML审计 | Excel论文/工作簿 | **洁净(CLEAN)论文/工作簿** | 新增L1(通讯主责/合作) | 已撤稿 | 勘误 | 核查摘要 |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| C30-A | Ring-1 | **Bowen Ke (柯博文)** | `82425054` | 华西医院麻醉科（种子PI） | 97 | 60 | 34 | 2 / 25 | **2 / 25** | 0 (0/0) | 0 | 4 | 25个非种子工作簿(含2026 Nature 14个+2021 Cell Host Microbe 11个)全部CLEAN |
| C30-A | Ring-2 | **Zhenhua Shao (邵振华)** | `—` | 华西医院生物治疗国重（种子共通讯） | 35 | 0 | 19 | 8 / 16 | **7 / 15** | 1 (1/0) | 0 | 0 | 1项L1通讯主责(PMC8758724, 15/16对称三复孔); 另7篇/15工作簿(2025 NSMB/Nat Commun, 2023/2022/2020 Nat Commun等)CLEAN |
| C30-A | Ring-2 | **Jin Liu (刘进)** | `—` | 华西医院麻醉科（核心合作者） | 62 | 0 | 45 | 2 / 2 | **1 / 1** | 1 (0/1) | 0 | 0 | 1项L1合作者(PMC13537500 Anesthesiology 2026, ST23==ST29 & ST34==ST38整表克隆, 通讯为同科Chan Chen); 另1篇/1工作簿CLEAN |
| C30-A | Ring-2 | **Wensheng Zhang (张文胜)** | `—` | 华西医院麻醉科（核心合作者） | 47 | 0 | 29 | 2 / 3 | **2 / 3** | 0 (0/0) | 0 | 0 | 2026 PNAS(PMC13099552)循环引用经核为良性笔误; 全部2篇/3工作簿CLEAN |
| C30-B | Ring-1 | **Jin Chai (柴进)** | `82325008` | 西南医院胆汁淤积肝病中心/消化内科（种子PI） | 60 | 23 | 34 | 3 / 13 | **2 / 12** | 1 (1/0) | 0 | 0 | 1项L1通讯主责(PMC13128959 Nat Commun 2026 MOESM8, 82325008资助); 另2篇完全洁净(2025/2023 Nat Commun共10工作簿)+同文另2工作簿共12个工作簿CLEAN |
| C30-B | Ring-2 | **Wensheng Chen (陈文生)** | `—` | 西南医院消化内科（6次直接合著者） | 5 | 0 | 5 | 0 / 0 | **0 / 0** | 0 (0/0) | 1 | 0 | 1项Ring-2通讯撤稿(PMC7468407, 2024-08-23数据抄袭撤稿) |
| C30-B | Ring-2 | **Qiong Pan (潘琼)** | `82422014 (优青)` | 西南医院消化内科（核心合作者） | 2 | 0 | 1 | 1 / 1 | **1 / 1** | 0 (0/0) | 0 | 0 | 单独归属2篇(含1工作簿)均CLEAN(另系PMC13128959共同通讯, 计入Jin Chai行防重复) |
| C30-C | Ring-1 | **Li Zhang (张力)** | `82125005` | 新华医院心内科/原浙大一院心内科（种子PI） | 30 | 9 | 19 | 5 / 16 | **4 / 15** | 1 (0/1) | 0 | 2 | 1项L1仅第13/18中间作者(PMC10914760 MOESM6, 复旦通讯); 其余4篇完全洁净(含2026/2025 Nat Commun及EMBO Mol Med 6个ZIP解压Excel)+同文另1工作簿共15个工作簿CLEAN |
| C30-C | Ring-1 | **Min Jin (金敏)** | `82125005 合作` | 浙大二院生殖医学科（种子共通讯） | 27 | 9 | 15 | 3 / 9 | **3 / 9** | 0 (0/0) | 0 | 1 | 全部3篇/9个非种子工作簿均CLEAN(0新异常) |
| C30-C | Ring-2 | **Qishan Chen (陈启山)** | `—` | 原浙大一院心内科核心合作者 | 4 | 0 | 3 | 0 / 0 | **0 / 0** | 0 (0/0) | 0 | 0 | 全部4篇均CLEAN(0新异常) |
| C30-D | Ring-1 | **Quan Yuan (袁泉)** | `82125006` | 四川大学华西口腔医院（增量主责PI） | 179 | 74 | 89 | 17 / 66 | **15 / 64** | 2 (1/1) | 0 | 6 | 1项L1通讯主责(PMC7645772 Nat Commun 2020) + 1项L1中间作者14/18(PMC10575729 JCI 2023, 中山大学通讯); 另15篇/64工作簿均Excel-CLEAN |

## 四、6 项新增 L1 级表格/原始数据实锤异常逐格取证详述

### 4.1 `C30-B-L1-01` — Jin Chai (柴进) | *Nature Communications* (2026) | `PMC13128959` (`PMID 41826328`)

- **严重级别与归属**：`L1-Primary (Corr/Last Author)` — Last & Corresponding Author (pos 29/29; co-corr Qiong Pan)
- **通讯 / 末位作者**：Jin Chai (jin.chai@cldcsw.org)（Cholestatic Liver Diseases Center / Dept. of Gastroenterology, Southwest Hospital, Army Medical University (AMU), Chongqing）
- **论文题名**：*Hepatocyte SLCO4C1 is a cAMP uptake transporter for inhibiting lipogenesis and a therapeutic target for MASLD.*（DOI: `10.1038/s41467-026-70729-0`）
- **原文致谢基金**：NSFC 82325008 (Jieqing, J.C.); 82450104 (J.C.); 82422014 (Q.P.); 2024ZD0531300; 2025ZD01906400
- **撤稿/勘误现状**：Unretracted; 0 errata
- **涉事文件与精确坐标**：`41467_2026_70729_MOESM8_ESM.xlsx` — `Fig1D!D53:D58; Fig4!B14,C16; Fig4K!C29:C34; Fig4L!E28:F33; Fig5C!K3:K8; Fig5D!M3:N8; Fig5I!B4:D9; Fig5K!F3:I8; Fig6C-E,H-N!B87:D96; FigS4-6,11!M59:N63,Q69,Q71`
- **逐格取证详情**：(A) 3个主图相关性散点图(Fig4L, Fig5D, Fig5K)将同源小鼠(Fig1D/Fig4K/Fig5C/Fig5I)个体数据独立重排配对，将原本负相关且无统计显著性的真实同鼠配对强行翻转为显著正相关：Fig4L(Slco4c1 vs Liver cAMP, n=6)原序 r=-0.3148(p=0.5434) → 重排小鼠[#1,#4,#2,#8,#5,#3]并引入#8号鼠(2.824543336)配对极值cAMP(50.58547)后翻转为 r=+0.8177(p=0.0468)；Fig5D(Slco4c1 vs Fgf21, n=6)原序 r=-0.0603(p=0.9097) → 重排Slco4c1为[#2,#6,#3,#1,#4,#5]后翻转为 r=+0.8747(p=0.0226)；Fig5K(Egr1/2/3 vs Slco4c1, n=6)四个基因被拆成4种互不兼容的小鼠排序(Slco4c1:[#2,#6,#3,#1,#4,#5], EGR1:[#7,#11,#12,#9,#10,#8], EGR2:[#10,#11,#8,#7,#9,#12], EGR3:[#10,#11,#12,#7,#8,#9])，同鼠内部铁证：Fig5I同一批6只小鼠(#7..#12)中EGR1与EGR2/EGR3真实相关为负(r=-0.4215, -0.5099)，但在Fig5K翻转为+0.7951/+0.8120，与Slco4c1相关由-0.1654/-0.4928/-0.4510翻转为+0.8835(p=0.0196)/+0.8640(p=0.0265)/+0.6528。(B) 跨实验组及组内9位小数精确克隆：1.452220077出现5次(Fig6L Chow diet-WT B94、AAV-CTR C89与C95组内重复、FigS6C GAN diet-WT N61、FigS4D Q69)；1.248818853出现4次(Fig6L AAV-CTR C91、AAV-Slco4c1治疗组 D96、FigS6C N63、FigS4D Q71)；Fig6L的Chow diet-WT(B87:B90,B95)与AAV-CTR(C87:C91)整块逐字复制自FigS6C(M59:M63, N59:N63)；另有Fig4!B14(CTR+Jat)==Fig4!C16(Vector+Jat-cAMP)=1.230982019。
- **代表性原始数值摘录**：`Fig4L Slco4c1=[0.461419352, 0.340412474, 0.562135362, 2.824543336(#8), 0.728559563, 0.653159164] vs cAMP=[23.23775, 22.84534, 24.47775, 50.58547, 29.93691, 27.67426]; Clone1=1.452220077 (5x across Chow-WT/AAV-CTR/GAN-WT/FigS4D); Clone2=1.248818853 (4x across AAV-CTR/AAV-Slco4c1/GAN-WT/FigS4D)`
- **统计学/逻辑铁证**：3 independent correlation sign-flips (r: -0.3148→+0.8177, -0.0603→+0.8747, -0.1654/-0.4928→+0.8835/+0.8640) + 9-decimal exact cross-group clones (P < 1e-40)
- **责任界定说明**：Jin Chai为本文末位及通讯作者(29/29)，论文明确标注受杰青基金82325008资助；与种子论文PMC12695644(Nat Genet 2025)构成同一杰青课题组双实锤。

### 4.2 `C30-D-L1-01` — Quan Yuan (袁泉) | *Nature Communications* (2020) | `PMC7645772` (`PMID 33154378`)

- **严重级别与归属**：`L1-Primary (Corr/Last Author)` — Last & Corresponding Author (pos 16/16)
- **通讯 / 末位作者**：Quan Yuan (yuanquan@scu.edu.cn)（State Key Laboratory of Oral Diseases, West China Hospital of Stomatology, Sichuan University）
- **论文题名**：*Alpha-ketoglutarate ameliorates age-related osteoporosis via regulating histone methylations.*（DOI: `10.1038/s41467-020-19360-1`）
- **原文致谢基金**：NSFC 81722014 (Youqing); 81970913; 2016YFC1102700; SKLOD201804 (pre-82125006 Jieqing)
- **撤稿/勘误现状**：Unretracted; 0 errata
- **涉事文件与精确坐标**：`41467_2020_19360_MOESM3_ESM.xlsx` — `Supplementary figure2!B4:G8,I4:N8 (Suppl Fig. 2a aged mice 0w-4w) vs B12:G16,I12:N16 (Suppl Fig. 2b adult 2-6m mice 0m-4m)`
- **逐格取证详情**：跨年龄独立小鼠队列体重数据(Suppl Fig. 2a 老年鼠0w-4w约31-39g vs Suppl Fig. 2b 2-6月龄成年鼠0m-4m约17-28g)存在人工减整常数及系统性百分位小数克隆(零公式)：(1) I6:N6(2w 0.25% AKG老年鼠)与I14:N14(2m AKG成年鼠)连续5/6只小鼠呈精确 -10.00 g 恒定平移、第6只呈精确 -14.00 g 整数平移；(2) 全部60个配对单元格中，高达 39/60 (65.0%) 在对应时间点行拥有完全一致的 .xx 百分位小数(0w↔0m: Vehicle 6/6 + AKG 5/6；1w↔1m: 5/6 + 5/6；2w↔2m: 4/6 + 6/6；3w↔3m: 2/6 + 4/6；4w↔4m: 0/6 + 2/6)，零假设下随机碰撞期望 <= 3.51/60，精确二项检验 P = 1.96×10^-33。
- **代表性原始数值摘录**：`I6:N6 (2w AKG)=[30.82, 31.80, 32.40, 32.81, 33.93, 39.19] -> I14:N14 (2m AKG)=[20.82, 21.80, 22.40, 22.81, 23.93, 25.19] (diffs=[-10,-10,-10,-10,-10,-14]); 0w↔0m Vehicle decimals: [.49,.26,.99,.45,.66,.92] 6/6 exact match in 0m Vehicle`
- **统计学/逻辑铁证**：Exact constant -10.00 g shift (5/6) + -14.00 g (1/6) + 39/60 (65.0%) matched hundredths decimals across paired rows (exact binomial P = 1.96e-33, zero formulas)
- **责任界定说明**：Quan Yuan为末位及唯一通讯作者(16/16)。与Agent 12已查获的2024 JCI Excel L1(PMC11473147)及Agent 3 Wave-3查获的双篇2024 Adv Sci siRNA跨物种错配(PMC11234428, PMC11653653)共同表明该实验室长期跨模态数据问题。

### 4.3 `C30-A-L1-01` — Zhenhua Shao (邵振华) | *Nature Communications* (2022) | `PMC8758724` (`PMID 35027551`)

- **严重级别与归属**：`L1-Primary (Ring-2 Corr/Last Author)` — Last & Co-Corresponding Author (pos 14/14; direct co-corr with Bowen Ke on seed PMC11437176 & 2026 STTT)
- **通讯 / 末位作者**：Zhenhua Shao (West China Hospital SCU; co-corr Yan Zhang, ZJU)（State Key Laboratory of Biotherapy, West China Hospital, Sichuan University）
- **论文题名**：*Molecular mechanism of agonism and inverse agonism in ghrelin receptor.*（DOI: `10.1038/s41467-022-27975-9`）
- **原文致谢基金**：NSFC 31972916 (Z.S.); 2019YFA0508800 (Z.S. & Y.Z.); 81922071 (Y.Z.); 32100959 (C.M.); 2020YJ0208 (Z.S.)
- **撤稿/勘误现状**：Unretracted; 0 errata
- **涉事文件与精确坐标**：`41467_2022_27975_MOESM4_ESM.xlsx` — `Figure 2h & Figure S6 (Figure S6b)!B5:J19 vs internal control sheet Figure3d!B4:D19`
- **逐格取证详情**：与华西医院种子论文 PMC11437176(Bowen Ke & Zhenhua Shao 共通讯 Nat Commun 2024) 呈现完全一致的 F6_SYM_TRIPLICATE_OFFSET ([M, M-δ, M+δ]) 人工合成三复孔指纹(零公式)：(1) Figure S6b(ΔpEC50) 全部 16 组非ND突变体×配体三复孔中，15/16 (Compound 21: 4/4; PF05190457: 6/7; ghrelin peptide: 5/5) 呈现 4-5 位小数级精确零残差对称 [M, M-δ, M+δ] (mid_err = 0.000000, P < 10^-60)，而图注声称 n=3 独立生物重复；(2) 唯一不对称的第16组(R11 F119^3.28A PF05190457: [-1.901, -1.95, -1.952]) 暴露经典人工录入笔误：将 -1.901 ± 0.051 的上界 -1.850 误敲为 -1.95，导致两翼均低于均值；(3) 同工作簿内对照铁证：Sheet Figure3d 测量完全相同的 ΔpEC50 指标(15个突变体)，但 0/15 对称，全部为正常非对称生物重复。
- **代表性原始数值摘录**：`F119^3.28A Comp21=[-1.346, -1.6025, -1.0895] (δ=0.2565); E124^3.33A PF05190457=[-0.726, -0.80084, -0.65116] (δ=0.07484); Q120^3.29A Comp21=[-0.001, -0.8534, 0.8514] (δ=0.8524); Typo R11=[-1.901, -1.95, -1.952]; Control Figure3d F38A=[-0.347, -0.237, -0.393]`
- **统计学/逻辑铁证**：15/16 exact zero-residual symmetric [M, M±δ] triplets to 4-5 decimals (P < 1e-60) + manual typo (-1.95 vs -1.85) + 0/15 in same-workbook control sheet Figure3d
- **责任界定说明**：Zhenhua Shao为本文末位及通讯作者(14/14)，且与C30-A种子PI Bowen Ke共同通讯2024 Nat Commun(PMC11437176)——两篇跨年份论文高度一致的[M, M±δ]指纹强烈指向共享数据汇总/造表模式；而Bowen Ke本人在2026 Nature(14个工作簿)及2021 Cell Host Microbe(11个工作簿)中均核验CLEAN。

### 4.4 `C30-C-L1-01` — Li Zhang (张力, Xinhua Hospital SJTU) | *Nature Communications* (2024) | `PMC10914760` (`PMID 38443404`)

- **严重级别与归属**：`L1-CoAuthor (Middle Author — Corr at Fudan Univ)` — Middle Co-Author (pos 13/18, ORCID 0000-0003-1488-0937); NOT corresponding/senior author
- **通讯 / 末位作者**：Cheng-Chao Ruan (Fudan University; last/corr)（Paper led by Fudan Univ (Cheng-Chao Ruan); Li Zhang affiliated with Xinhua Hospital SJTU (pos 13/18)）
- **论文题名**：*ALKBH5-mediated m6A modification of IL-11 drives macrophage-to-myofibroblast transition and pathological cardiac fibrosis in mice.*（DOI: `10.1038/s41467-024-46357-x`）
- **原文致谢基金**：2022YFA1104200; NSFC 81922004 (C.-C.R.); 32271233; 92368105; 82070456; 82300513 (NOT 82125005)
- **撤稿/勘误现状**：Unretracted; 2024 Author Correction (PMC11222473 / PMID 38961169) ONLY fixed author affiliation typo
- **涉事文件与精确坐标**：`41467_2024_46357_MOESM6_ESM.xlsx` — `Figure S5D!C4:Z6 vs Figure 2H!B5:Y11; Figrue S2C!I6; Figure 6F!B5:Z11`
- **逐格取证详情**：(1) 跨实验完全克隆：Figure S5D(体外巨噬细胞+成纤维细胞共培养, n=3) C4:Z6 全部 36/36 个6位小数数值(Col I, Col III, SMA × WT/KO × PBS/Ang II共12组)与 Figure 2H(体内高血压小鼠心脏组织) B5:Y7 逐字节完全一致(另 Figrue S2C!I6 = 2.768452 亦与 Figure 2H!N7 及 Figure S5D!O6 相同)；(2) 系统性小数精度断层补样(6位→1-2位小数)：Figure 2H 全部12列中，前3行(第5-7行，克隆自Figure S5D)全为6位小数(如3.740546, 3.542526, 3.045825)，第8-11行(补足至n=5-7)骤降为1-2位小数(4.35, 3.56, 5.1, 4.02)；同一精度断层模式在 Figure 6F 的13列中再次复现(前3行3-4位小数如2.666, 2.823, 2.682；第8-11行骤降为1-2位小数2.9, 2.9, 3.3, 3.1)。
- **代表性原始数值摘录**：`Figure S5D!C4:Z6 == Figure 2H!B5:Y7 (36/36 exact 6-decimal cells: 0.966352, 0.870436, 3.740546, 1.547465, 2.768452...); Figure 2H rows 8-11 precision drop: [4.35, 3.56, 5.1, 4.02]; Figure 6F rows 5-7 [2.666, 2.823, 2.682] -> rows 8-11 [2.9, 2.9, 3.3, 3.1]`
- **统计学/逻辑铁证**：36/36 exact 6-decimal cross-experiment cell identity (in vitro == in vivo, P < 1e-180) + systematic precision-jump padding across 25 columns in 2 figures
- **责任界定说明**：重要责任界定：Li Zhang(新华医院)仅为本文第13/18位中间合作作者，论文由复旦大学Cheng-Chao Ruan通讯主持且未标注82125005资助。Li Zhang作为通讯作者的其余非种子开源Excel论文(PMC13171901, PMC12533083, PMC13469093)及Min Jin全部3篇/9个非种子工作簿均核验CLEAN。

### 4.5 `C30-D-L1-02` — Quan Yuan (袁泉) | *Journal of Clinical Investigation* (2023) | `PMC10575729` (`PMID 37643007`)

- **严重级别与归属**：`L1-CoAuthor (Middle Author — Corr at Sun Yat-sen Univ)` — Middle Co-Author (pos 14/18); NOT corresponding/senior author
- **通讯 / 末位作者**：Demeng Chen (Sun Yat-sen Univ; co-corr Qianming Chen, Liang Peng, Qi Liu)（Paper & HNSCC clinical cohorts led by Sun Yat-sen Univ (Demeng Chen); Quan Yuan at WCH Stomatology SCU (pos 14/18)）
- **论文题名**：*The CTBP2-PCIF1 complex regulates m6Am modification of mRNA in head and neck squamous cell carcinoma.*（DOI: `10.1172/jci170173`）
- **原文致谢基金**：NSFC 82173362; 81872409; 2019A1515110110; 2022M720175 (NOT 82125006)
- **撤稿/勘误现状**：Unretracted; 0 errata
- **涉事文件与精确坐标**：`jci-133-170173-s010.xlsx` — `Fig1!M4:N60 (Cohort 1 Normal_p vs Normal_c) & Fig1!AC4:AD43 (Cohort 2 vs Cohort 1)`
- **逐格取证详情**：两个独立临床头颈鳞癌(HNSCC)队列的IHC评分存在显著分段恒定整数平移造假(零公式)：(1) Cohort 1 癌旁正常组织配对(Fig1!M4:N60, 51例非零患者)中，高达 50/51 (98.0%) 满足 Normal_p(PCIF1) 与 Normal_c(CTBP2) 呈分段恒定差值：R5-14(10/10精确-5)、R18-28(11/11精确-3)、R29-36(8/8精确-2)、R37-43(7/7精确-6)、R47-60(14/14精确-5) (P < 10^-80)；(2) 号称独立的 Cohort 2(40例患者, Fig1!AC4:AD43) 同样由 Cohort 1(M, N) 经连续分段恒定整数加减生成：AC-M 含 R11-15(5× +7)、R18-24(7× -6)、R25-28(4× -5)、R29-33(5× +15)、R34-37(4× -8)；AD-N 含 R4-7(4× -2)、R8-14(7× +6)、R18-23(6× +10)、R24-27(4× +20)、R31-34(4× -20)、R35-36(2× -100)。
- **代表性原始数值摘录**：`Cohort 1 (Normal_c - Normal_p): R5-14=10x(-5), R18-28=11x(-3), R29-36=8x(-2), R37-43=7x(-6), R47-60=14x(-5) [50/51=98.0%]; Cohort 2 vs Cohort 1: AC-M=[R11-15:+7, R18-24:-6, R25-28:-5, R29-33:+15, R34-37:-8]; AD-N=[R4-7:-2, R8-14:+6, R18-23:+10, R24-27:+20, R31-34:-20, R35-36:-100]`
- **统计学/逻辑铁证**：50/51 (98.0%) piecewise-constant integer offsets in Cohort 1 (P < 1e-80) + contiguous piecewise-constant integer shifts generating Cohort 2 from Cohort 1 (zero formulas)
- **责任界定说明**：重要责任界定：Quan Yuan仅为本文第14/18位合作作者，临床HNSCC样本与论文通讯均归属中山大学Demeng Chen等团队，未标注82125006资助。

### 4.6 `C30-A-L1-02` — Jin Liu (刘进) | *Anesthesiology* (2026) | `PMC13537500` (`PMID 42241297`)

- **严重级别与归属**：`L1-Table Cloning (Ring-2 Co-Author — Same Dept WCH SCU)` — Co-Author (pos 10/12; same Dept. of Anesthesiology, West China Hospital SCU)
- **通讯 / 末位作者**：Chan Chen (chenchan@scu.edu.cn, Dept. of Anesthesiology, West China Hospital SCU)（Department of Anesthesiology, West China Hospital, Sichuan University）
- **论文题名**：*Genetic Contributors to Postoperative Delirium and Their Implications for Dementia Outcomes.*（DOI: `10.1097/aln.0000000000006191`）
- **原文致谢基金**：Not listed in PubMed/XML funding-statement (UK Biobank cohort study)
- **撤稿/勘误现状**：Unretracted; 0 errata (2 editorial CommentsIn)
- **涉事文件与精确坐标**：`aln-145-0857-s003.xlsx` — `ST23 == ST29 (620/620 numeric cells); ST34 == ST38 (648/648 numeric cells)`
- **逐格取证详情**：两套核心2年滞后期(2-year landmark)敏感性分析补充表与主回归表存在 100.00% 整表15位浮点数逐字克隆(共 1,268/1,268 个数值单元格完全一致，仅表头 A1 标题不同)：(1) ST23(主模型 Cox 回归, N=226,806, 3,673例痴呆) 与 ST29(声称排除术后2年内痴呆病例的2年滞后期敏感性 Cox 回归)：620/620 个15位浮点数值完全一致；(2) ST34(主模型 Logistic 回归) 与 ST38(声称2年滞后期敏感性 Logistic 回归)：648/648 个15位浮点数值完全一致；而相邻的其他敏感性表格(ST26-28, ST30, ST35-37, ST39)数值均各不相同，表明2年滞后期敏感性分析结果系严重复制粘贴错误或未实际运行即直接复用主表。
- **代表性原始数值摘录**：`ST23 vs ST29: 620/620 identical 15-digit floats (only A1 title differs); ST34 vs ST38: 648/648 identical 15-digit floats (only A1 title differs); Neighboring ST26-28, ST30, ST35-37, ST39 all have distinct regression estimates`
- **统计学/逻辑铁证**：1,268/1,268 (100.00%) exact 15-digit floating-point cell identity across two distinct primary-vs-sensitivity regression pairs (ST23==ST29 & ST34==ST38)
- **责任界定说明**：Jin Liu(华西麻醉科)为第10/12位作者，通讯作者为同科Chan Chen(chenchan@scu.edu.cn)。属于重大补充表格整体错贴/敏感性分析未执行缺陷，需作者勘误并提交真实2年滞后期重算结果。

## 五、Ring-2 已撤稿实锤记录与非种子勘误（Errata）汇总

### 5.1 已撤稿实锤（`C30-B-RW-01`）
- **涉事论文**：Wensheng Chen (陈文生)（西南医院消化内科，与柴进核实存在 6 篇直接合著），*Cyanidin-3-O-Glucoside Improves Colonic Motility During Severe Acute Pancreatitis by Inhibiting the H2S-Regulated AMPK/mTOR Pathway.*，*Drug Design, Development and Therapy* (2020)，`PMID 32943841` / `PMC7468407` / DOI `10.2147/dddt.s256450`。
- **撤稿详情**：RETRACTED 2024-08-23 (PMID 39205663 / PMC11350428; doi:10.2147/DDDT.S492610)。西南医院消化内科 Ring-2 合作者 Wensheng Chen(与柴进有6篇直接合著记录)末位/通讯论文已于 2024-08-23 正式撤稿。Retraction Watch 标注撤稿原因：Plagiarism of Data; Concerns/Issues about Data; Original Data and/or Images not Provided and/or not Available; Author Unresponsive; Investigation by Journal/Publisher & Third Party。
- **责任界定**：属于 Ring-2 合作者独立通讯论文撤稿(柴进非该文作者)，严格记录于 Ring-2 风险背景，不归责于柴进个人名下。

### 5.2 非种子论文 PubMed 勘误记录（共 13 篇）

| 子集群 | PI | 年份 | 期刊 | PMID / PMCID | 末位作者 | 勘误引文 |
|---|---|---:|---|---|---|---|
| C30-A | Bowen Ke | 2019 | *Critical care medicine* | `30431495` | Jin Liu | Crit Care Med. 2019 Jun;47(6):e537. doi: 10.1097/CCM.0000000000003749. |
| C30-A | Bowen Ke | 2021 | *ACS applied materials & interfaces* | `34455796` | Li Qiu | ACS Appl Mater Interfaces. 2024 Nov 13;16(45):63083-63084. doi: 10.1021/acsami.4c17682. |
| C30-A | Bowen Ke | 2022 | *Bioorganic & medicinal chemistry letters* | `35091071` | Bowen Ke | Bioorg Med Chem Lett. 2022 Jul 15;68:128765. doi: 10.1016/j.bmcl.2022.128765. |
| C30-A | Bowen Ke | 2026 | *Nature* | `41606342` | Zhenhua Shao | Nature. 2026 Mar;651(8104):E5. doi: 10.1038/s41586-026-10249-5. |
| C30-C | Li Zhang (Xinhua SJTU) | 2017 | *Arteriosclerosis, thrombosis, and vascular biology* | `28912364` / `PMC5660626` | Qingzhong Xiao | Arterioscler Thromb Vasc Biol. 2020 Nov;40(11):e311. doi: 10.1161/ATV.0000000000000135. |
| C30-C | Min Jin (ZJU 2nd Affil / Xinhua collab) | 2020 | *BMC urology* | `33243200` / `PMC7690008` | Min Jin | BMC Urol. 2021 Feb 5;21(1):19. doi: 10.1186/s12894-021-00783-x. |
| C30-C | Li Zhang (Xinhua SJTU) | 2024 | *Nature communications* | `38443404` / `PMC10914760` | Cheng-Chao Ruan | Nat Commun. 2024 Jul 3;15(1):5595. doi: 10.1038/s41467-024-49969-5. |
| C30-D | Quan Yuan | 2021 | *Cell proliferation* | `34101283` / `PMC8249787` | Xin Xu | Cell Prolif. 2022 Jan;55(1):e13159. doi: 10.1111/cpr.13159. |
| C30-D | Quan Yuan | 2019 | *Bone research* | `31666998` / `PMC6804951` | Shujuan Zou | Bone Res. 2020 Oct 6;8:36. doi: 10.1038/s41413-020-00114-0. |
| C30-D | Quan Yuan | 2018 | *Cell research* | `29844583` / `PMC6082844` | Hu Zhao | Cell Res. 2019 Jun;29(6):506. doi: 10.1038/s41422-019-0180-5. |
| C30-D | Quan Yuan | 2018 | *The EMBO journal* | `30181118` / `PMC6187217` | Quan Yuan | EMBO J. 2020 Oct 15;39(20):e105578. doi: 10.15252/embj.2020105578. |
| C30-D | Quan Yuan | 2017 | *Bone research* | `28955517` / `PMC5613922` | Quan Yuan | Bone Res. 2020 Mar 31;8:15. doi: 10.1038/s41413-020-0093-4. |
| C30-D | Quan Yuan | 2016 | *Scientific reports* | `26955758` / `PMC4783709` | Quan Yuan | Sci Rep. 2020 Jun 8;10(1):9482. doi: 10.1038/s41598-020-65651-4. |

## 六、零假阳性（0% FP）人工复核排除清单（洁净确认）

自动化取证脚本初筛共标记 **79** 个含候选信号的工作簿。经逐格对照原始单元格、公式文本、表头注释与论文图注，以下 **73** 个工作簿全部确认为良性现象并彻底排除（下表列举关键旗舰论文复核记录）：

| 子集群 / PI | 代表性核验论文 | 自动触发信号 | 人工复核结论 | 排除依据（原始数据核验） |
|---|---|---|---|---|
| C30-A (Ring-1 Bowen Ke) | 2026 Nature (PMID 41606342, 14 Source Data workbooks) | Shared control column / exact ties / constant ratio candidates | **CLEAN (FP Eliminated)** | MOESM5!B14明确注释共享CUMS模型对照组；多药效曲线共享5-HT及5-HT2AR-WT参考基线；其余数值重合为k/12与k/185有限样本比值量化碰撞，未发现人工造假或对称三复孔。 |
| C30-A (Ring-1 Bowen Ke) | 2021 Cell Host & Microbe (PMC7846228, 11 workbooks) | Minor tie/offset candidates | **CLEAN (FP Eliminated)** | 全部11个工作簿逐格核验均为正常生物实验及共享空白/溶剂对照，无跨组克隆或人工构造规律。 |
| C30-A (Ring-2 Wensheng Zhang) | 2026 PNAS (PMC13099552, Figure 4) | F2d_CACHE_MISMATCH at Z89:AD89 | **CLEAN (Benign Formula Typo)** | 公式 =AVERAGE(Z81:Z90) 意外包含自身单元格 Z89 导致循环引用，但缓存值精确等于 Z81:Z88 真实均值，属良性选区笔误，非人为篡改。 |
| C30-A (Ring-2 Zhenhua Shao) | 2023 Nat Commun (PMC9944328), 2022 Nat Commun (PMC9177848), 2020 Nat Commun (PMC7576152), 2025 NSMB/Nat Commun | Exact ties / constant scaling (/1115.4) / shared WT curve | **CLEAN (FP Eliminated)** | PMC9944328为k/41与k/123离散计数量化比值；PMC9177848为多突变体共享WT cAMP基线；PMC7576152的/1115.4系精确除以WT均值归一化。与PMC8758724的15/16对称三复孔形成鲜明对照。 |
| C30-B (Ring-1 Jin Chai) | 2025 Nat Commun (PMC11873286) & 2023 Nat Commun (PMC9911648, 9 workbooks) | Cross-sheet identical vector (Fig7i) / scRNA-seq FindMarkers ties | **CLEAN (FP Eliminated)** | PMC11873286中Fig 7i本身即为复用同实验数据的相关性展示图(按原小鼠顺序配对，无重排)；PMC9911648为单细胞测序Seurat FindMarkers输出表及Fig 1h/S2d合法数据引用。 |
| C30-C (Ring-1 Li Zhang & Min Jin) | 2026 Nat Commun (PMC13171901), 2025 Nat Commun (PMC12533083, PMC12102168), 2026 EMBO Mol Med (PMC13469093, 6 xlsx + 8 csv) | Shared male Vehicle control (k/24) / caliper tumor volume 0.5*L*W^2 ties | **CLEAN (Excel Clean)** | PMC13171901为合法共享雄性Vehicle对照；PMC13469093(Agent 3已查获TBX2引物错误)的6个ZIP解压xlsx与8个csv原表均呈正常生物离散度，无表格造假。 |
| C30-D (Ring-1 Quan Yuan) | 2026 Nat Commun (PMC13658242, 21 wbs), 2024 Adv Sci (PMC11653653, PMC11234428), 2026 PLoS Biol/Genet, 2026/2024 JCI Insight, 2024 PNAS, 2023 eLife (15 papers / 64 wbs) | KEGG/GO p-value ties, integer counts, shared WT baselines | **CLEAN (Excel Clean)** | 15篇非命中论文共64个工作簿全部人工复核CLEAN(PMC11653653的KEGG通路显著性并列属正常富集输出；注意PMC11653653与PMC11234428已有Agent 3 Wave-3的siRNA跨物种错配实锤，但不重复计入Excel异常)。 |

## 七、全文统计检验（`statcheck`）与公共组学库实时可用性核验

- **全文 `statcheck`（293 篇 OA XML）**：共解析 25 项完整 APA 统计检验句式（均位于 `C30-A`），检出 **0 处显著性决策翻转错误（0 decision errors）**；仅 `PMC8824691` 存在 5 处因 Welch 校正自由度小数截断导致的微小 $p$ 值舍入差异（`|Δp| <= 0.008`），属正常统计软件舍入，判为 CLEAN。
- **公共组学数据库实时探测（111 个唯一登录号：`C30-A/B/C` 53 个 + `C30-D` 59 个）**：覆盖 GEO (`GSE`)、NCBI BioProject/SRA (`PRJNA`/`SRP`)、EBI PRIDE / ProteomeCentral / iProX (`PXD`)、NGDC GSA/GSA-Human (`CRA`/`HRA`) 与 dbGaP。经复测 `PRJNA487655`、`PRJNA634718`（均返回 `count=1` 公开可查）及在 ProteomeCentral/iProX 实证确认 `PXD068365`（四川大学华西口腔医院，已公开），**111/111（100.0%）** 均为公开可访问或合规受控存在，**0 处缺失/私有空壳登录号**。

## 八、严格排除的 4 篇先验种子论文参考区与付费墙清单说明

以下 4 篇先验已查获论文严格不计入本次 Cluster C30 新增分子与分母，仅作溯源对照：

| 子集群 | PI / 杰青号 | PMCID / PMID | 期刊（年份） | 先验来源 | 排除原因摘要 |
|---|---|---|---|---|---|
| C30-A | Bowen Ke (柯博文) (`82425054`) | `PMC11437176` / `39333070` | *Nature Communications* (2024) | AWS S3 Wave-2 (Agent 21) | Seed paper: 48/48 cross-assay BRET==NanoBiT clones + 32 exact [M, M±δ] synthetic triplicates contradicting n=2 raw curves |
| C30-B | Jin Chai (柴进) (`82325008`) | `PMC12695644` / `41286103` | *Nature Genetics* (2025) | AWS S3 Wave-2 (Agent 21) | Seed paper: 19/19 clinical liver control patient row duplications in Table S1 |
| C30-C | Li Zhang / Min Jin (`82125005`) | `PMC12216703` / `40593548` | *Nature Communications* (2025) | AWS S3 Wave-2 (Agent 21) | Seed paper: Excel L1 anomaly (forms cross-modal pair with Agent 3 Wave-2 PMC13469093 TBX2 primer hit) |
| C30-D | Quan Yuan (袁泉) (`82125006`) | `PMC11473147` / `39255038` | *Journal of Clinical Investigation* (2024) | Agent 12 (Prior JCI Excel L1) | Prior audited JCI Excel L1 strictly excluded per parent instruction (note: Agent 3 Wave-3 2024 Adv Sci siRNA papers PMC11234428 & PMC11653653 were audited for Excel/statcheck/GEO and verified Excel-clean) |

- **付费墙 Ring-1 文献清单（`need_institutional_pdf.csv`）**：共记录 **175** 篇无 PMCID 的 Ring-1 文献（`C30-A`: 60、`C30-B`: 23、`C30-C`: 18、`C30-D`: 74），可供具备机构图书馆合法订阅权限的团队后续调阅全文与补充材料。
