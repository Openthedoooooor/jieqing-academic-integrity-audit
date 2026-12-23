**简体中文 | [English](jieqing_triage_report_en.md)**

# NSFC 杰青生命科学及医学交叉学部既往诚信信号扫描与 Phase 4 Top-32 高优先级目标实验室分诊报告

> **生成时间 (UTC)**：2026-12-15  
> **执行节点**：R2 服务器 (`/home/auditor/10T3/paper_audit/cohort_triage/`)  
> **本地同步目录**：`d:\coding\论文审查\cohorts\jieqing_triage\`  
> **数据原则**：100% 来自 NCBI PubMed XML、PMC 全文 XML、OpenAlex API (`/awards`, `/works`, `/authors`)、ORCID Public API 及本地 Crossref Retraction Watch SQLite (`74,615` 条实时记录) 的实测核验结果，零虚构、零估算。

---

## 一、全量 NSFC 杰青既往诚信信号扫描总览（零重复实测统计）

### 1.1 扫描范围与覆盖规模
本次面向国家自然科学基金委（NSFC）**生命科学部杰青（`30825*`–`32525*`，2008–2025 年）**与**医学科学部杰青（`81025*`–`82525*`，2010–2025 年）**开展跨多源全量扫描：
- **OpenAlex `/awards` 全量枚举**：精准识别 **1,094** 个 8 位杰青项目（生命科学部 **569** 项，医学科学部 **525** 项），全量拉取并水合 **21,022** 篇关联论文元数据（含 **17,819** 篇 PMID、**9,769** 篇 PMCID）。
- **NCBI PubMed `[gr]` 基金号全量 XML 解析**：检索原始命中共 `4,457` 篇，严格按 8 位 NSFC 杰青正则与资助机构过滤后保留 **3,824** 篇（覆盖 **811** 个杰青项目），直接解析 `<CommentsCorrectionsList>`（弥补 PubMed 勘误/撤稿通告本身不标注基金号的盲区，捕获的 `ErratumIn` 数量较单纯 `[pt]` 检索提升超过 11 倍）。
- **并集去重覆盖**：共覆盖 **1,124** 个经核验的 8 位 NSFC 杰青项目（生命科学部 **583** 项、医学科学部 **541** 项）。
- **Retraction Watch SQLite 实时联表**：将 PubMed + OpenAlex 全部杰青论文 DOI/PMID 与 R2 上 `74,615` 条 Retraction Watch 记录精确比对，并拉取 **112** 条杰青直接通告及 **108** 条候选实验室扩展通告的 **PMC XML 全文**，对图像/图表/数据类勘误执行严格语义关键词分类（必须命中 `figure/panel`、`image/micrograph`、`western_blot/gel`、`duplication/reuse`、`flow_cytometry` 或 `data/table/stats` 等实质性实验数据字段，排除纯作者姓名/单位/基金号/排版类行政勘误）。

### 1.2 全量杰青基金直接关联诚信信号核验统计（`jieqing_errata_retractions.csv`）

共去重确认 **173** 条独立杰青既往诚信信号事件，涉及 **130** 个独立杰青项目（其中 **26** 个杰青项目存在撤稿或关注声明）：

| 信号类型 | 生命科学部 (`30825*`–`32525*`) | 医学科学部 (`81025*`–`82525*`) | 合计 | 其中实质图像/图表/数据原因实证确认 |
| :--- | :---: | :---: | :---: | :---: |
| **撤稿 (Retraction)** | **9** | **21** | **30** | **19**（含 RW 图像/数据原因或撤稿正文实证） |
| **关注声明 (Expression of Concern, EoC)** | **1** | **2** | **3** | **3**（100% 涉及数据/源数据问题） |
| **勘误/更正 (Erratum / Corrigendum)** | **60** | **80** | **140** | **59**（生命 **16** + 医学 **43**；其中 PMC/PubMed 全文实证 55 + RW 原因实证 4） |
| **总计（去重独立事件）** | **70** | **103** | **173** | **81** |

> **勘误全文细分（140 条）**：
> - 实质性图像/图表/数据类勘误（`image_data_confirmed=True`）：**59 条**（`55` 条经 PMC/PubMed 全文匹配 Western blot/显微图像重复/错放/流式/Source Data 错误 + `4` 条经 Retraction Watch 标注）
> - 纯行政/作者/基金号/单位排版勘误（`admin_author_funding_only`）：**13 条**（已严格剔除，不计入高危信号）
> - 其他文本/文献更正（`other_text`）：**13 条**
> - 无公开摘要/付费墙通告（`no_text`）：**55 条**（完整保留在 CSV 中供后续人工或机构订阅核查）

> **实验室级 10 年扩展验证补充**：在对 Top-50 候选杰青实验室近 10 年（2016–2026）`2,750` 篇 PMC/Nature 开放获取论文进行 PubMed XML 扫描时，额外检索到 **108** 条实验室非杰青标注论文的勘误通告，提取其中 `100` 篇 PMC 全文 XML 后，**新实证确认 70 条图像/图表/数据类勘误**（另有 `14` 条行政类、`11` 条其他、`13` 条无全文），显著增强了 Tier A 风险排序的灵敏度。

### 1.3 典型高关注撤稿、EoC 与重复图像勘误实证摘录
1. **3 项经核验的关注声明 (EoC)**：
   - **`82125032` | *Nature* (2026)** `10.1038/s41586-026-10113-6` (`PMID:41708849`)：《In vivo base editing of Chd3 rescues behavioural abnormalities in mice》——通讯/末位作者为生命科学部杰青 **Zilong Qiu (`31625013`)** 与 Fei Li，Retraction Watch 标注 `Concerns/Issues about Data; Investigation by Journal/Publisher` 并关联 PubPeer 讨论。
   - **`82125030` | *Nature Microbiology* (2025→2026)** `10.1038/s41564-025-01985-x` (`PMID:40251448`, **Peng Jiang**)：因 Fig. 1d/e Source Data 中存在重复数值，先后经历勘误 (2025.11)、关注声明 (2025.12) 并最终**撤稿 (2026.04)**。
   - **`30825010` | *Int J Hyperthermia* (2015)** `10.3109/02656736.2015.1091953` (`PMID:26608701`, **Ping Liang**)：Retraction Watch 标注 `Concerns/Issues about Data; Concerns/Issues about Third Party Involvement`。
2. **近期代表性顶刊与多篇撤稿**：
   - **`82225010` | *Nature Communications* (2026)** `10.1038/s41467-026-71553-2` (`PMID:41963348`, Lili Zhou)：因 Supplementary Fig. S10 血清肌酐/BUN 数据错误及图像问题撤稿。
   - **`81925032` | *Nature Cancer* (2025)** `10.1038/s43018-025-01031-z` (**Xiaoping Miao**)：2025 年撤稿。
   - **`81525015` | *Mol Genet Genomic Med* (2019 ×3)** (`10.1002/mgg3.934`, `mgg3.1074`, `mgg3.1097`, **Bofeng Zhu**)：同一杰青项目下 3 篇论文因数据与知情同意问题撤稿（且实验室 10 年文献另有 1 条 RW 撤稿记录）。
   - **`31225027` | *BioMed Res Int* (2013) & *ISRN Virology* (2014)** (**Shaobo Xiao**，生命科学部)：同一项目下 2 篇撤稿（含图像问题）。
   - **`81525021` | *Cancer Letters* (2019) & *STTT* (2023)** (**Jihui Hao**)：2 篇撤稿（含 `Duplication of/in Image` + PubPeer）。
   - **`81125004` | *Molecular Therapy* (2017) & *Mol Ther Nucleic Acids* (2018)** (**Yi Lin**)：2 篇撤稿（含 `Duplication of/in Image; Manipulation of Images`）。
3. **高频图像/Western blot 勘误聚集案例**：
   - **Tianxin Lin (`81825016`)**：2 篇杰青直接图像勘误 + 12 篇实验室 10 年 PMC 全文实证图像/数据勘误（合计 **14 条**），且具备 **104 篇** 2018–2026 年 PMC OA 论文。
   - **Xiaochun Bai (`81625015`)**：1 篇撤稿 (*Molecular Therapy*) + 6 条实证图像/数据勘误（含 *Cell Prolif* 等），42 篇 2018–2026 PMC OA（23 篇 Nature 系）。
   - **Lili Chen (`31725011`，生命科学部)**：同一篇 *Cell Proliferation* 论文在 2024 年因 Figure 4A/4B Western blot 条带错误发布第 1 次勘误 (`PMID:39301697`) 后，2026 年又因 Figure 5A 显微图像重复发布第 2 次勘误 (`PMID:41587943`)，合计 **4 条**实证图像/数据勘误。

---

## 二、Phase 4 32-Agent 并行审计目标队列（`top32_target_labs.json` / `.csv`）

### 2.1 分层规则与数据完整性校验
为支持 Phase 4 的 **32-Agent 并发多模态深度审查**（跨论文跨年份图像查重 + Excel/Source Data 统计核查 + 引物/测序数据一致性质控），所有 32 个目标实验室均通过以下 5 项强制质控校验：
1. **标识符 100% 核验完备**：32/32 均具备唯一 `OpenAlex Author ID`、唯一 `ORCID`、标准 `ROR` 机构码及精确 8 位 `NSFC 杰青项目号`。
2. **同名消歧严格隔离**：采用 `ORCID [auid]` + `ORCID Public API` + `OpenAlex 机构 ROR 交集` 组合策略，杜绝常见中文姓名同名论文混入；同时对多项目 PI 逐一核验项目归属（剔除合著他人项目号如 `82325027`，保留经核实的 2024–2025 杰青延续资助配对如 `31925017/32525003`、`31925013/32525002`、`31825006/32425004`）。
3. **分层结构清晰**：
   - **Priority Tier A（22 个实验室，`Agent_01`–`Agent_22`）**：均存在 **≥ 1 条实证撤稿/关注声明（17 个实验室）** 或 **≥ 4 条 PMC 全文实证图像/数据勘误（5 个实验室）**，且每个实验室拥有 **19–104 篇** 2018–2026 年 PMC 开放获取论文（远超 ≥ 8 篇基准线）。
   - **Priority Tier B（10 个实验室，`Agent_23`–`Agent_32`）**：全部为 **生命科学部（`3YY25*`）** 高产出湿实验/多组学实验室，每个实验室拥有 **31–90 篇** 2018–2026 年 PMC OA 论文、**10–46 篇** Nature 系期刊论文及丰富的 GEO/SRA 数据库登录号（`DataBankList`）。
4. **队列汇总规模**：
   - 领域分布：**17 个生命科学部 (`3YY25*`)** + **15 个湿实验医学交叉 (`8YY25*`)**。
   - 待审计开放获取文献清单：**2,182 篇** 近 10 年（2016–2026）OA 论文（其中 `2,181` 篇含 DOI、**1,860 篇含 PMCID**、**1,690 篇为 2018–2026 年 PMC OA**、**81 篇含明确 GEO/SRA/BioProject 等 DataBank 登录号**）。
   - 队列已捕获既往高危信号总计：**25 条撤稿/EoC** + **79 条实证图像/图表/数据勘误**。

### 2.2 Top-32 目标实验室完整部署清单（`Agent_01` – `Agent_32`）

| 序号 / Slot | 分层 | 学部 | PI 姓名 | OpenAlex ID | ORCID | 依托机构 (ROR) | 杰青项目号 | 撤稿/EoC | 实证图像数据勘误 | 10年OA总数 | 18-26 PMC OA | 湿实验PMC | Nature系 | GEO/DB | 优先级分 |
| :---: | :---: | :---: | :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| #01 (`Agent_01`) | **Tier_A** | 医学交叉 | **Bofeng Zhu** | `A5016021980` | `0000-0002-9038-2342` | Xi'an Jiaotong University (`017zhmm22`) | `81525015` | **4** | 0 | 106 | 68 | 29 | 0 | 1 | 255.05 |
| #02 (`Agent_02`) | **Tier_A** | 医学交叉 | **Xiaochun Bai** | `A5100636559` | `0000-0001-9631-4781` | Southern Medical University (`01vjw4z39`) | `81625015` | **1** | **6** | 48 | 42 | 38 | 23 | 5 | 232.90 |
| #03 (`Agent_03`) | **Tier_A** | 医学交叉 | **Tianxin Lin** | `A5003905939` | `0000-0003-3180-8697` | Sun Yat-sen Memorial Hospital (`01px77p81`) | `81825016` | 0 | **14** | 117 | 104 | 80 | 13 | 1 | 209.80 |
| #04 (`Agent_04`) | **Tier_A** | 医学交叉 | **Peng Jiang** | `A5038161005` | `0000-0002-4218-0092` | Center for Life Sciences / Tsinghua (`05kje8j93`) | `82125030` | **2** | **3** | 30 | 19 | 15 | 10 | 0 | 204.75 |
| #05 (`Agent_05`) | **Tier_A** | 生命科学 | **Tao Cheng** | `A5060867127` | `0000-0002-5925-2769` | CAMS & PUMC (`02drdmm93`) | `30825017` | **1** | **3** | 53 | 52 | 40 | 10 | 5 | 169.00 |
| #06 (`Agent_06`) | **Tier_A** | 生命科学 | **Ping Liang** | `A5006460108` | `0000-0001-8933-6392` | Chinese PLA General Hospital (`04gw3ra78`) | `30825010` | **2** | 0 | 138 | 59 | 39 | 2 | 7 | 167.75 |
| #07 (`Agent_07`) | **Tier_A** | 医学交叉 | **Jianfeng Zhou** | `A5028465455` | `0000-0002-1332-9230` | Tongji Hospital (`04xy45965`) | `81025011` | **1** | **3** | 54 | 51 | 34 | 7 | 7 | 165.50 |
| #08 (`Agent_08`) | **Tier_A** | 医学交叉 | **Yanan Du** | `A5063887888` | `0000-0003-2627-9727` | Center for Life Sciences / Tsinghua (`05kje8j93`) | `82125018` | 0 | **6** | 48 | 40 | 25 | 8 | 2 | 164.05 |
| #09 (`Agent_09`) | **Tier_A** | 生命科学 | **Shaobo Xiao** | `A5066099820` | `0000-0003-0023-9188` | Huazhong Agricultural University (`023b72294`) | `31225027` | **2** | 0 | 48 | 44 | 24 | 1 | 1 | 148.40 |
| #10 (`Agent_10`) | **Tier_A** | 医学交叉 | **Yang Yu** | `A5051894963` | `0000-0002-4310-1966` | Peking University Third Hospital (`04wwqze12`) | `82225019` | 0 | **5** | 46 | 38 | 29 | 14 | 1 | 147.45 |
| #11 (`Agent_11`) | **Tier_A** | 生命科学 | **Lili Chen** | `A5100349900` | `0000-0002-9965-8990` | Huazhong Univ of Sci & Tech (`00p991c53`) | `31725011` | 0 | **4** | 39 | 37 | 22 | 7 | 1 | 147.10 |
| #12 (`Agent_12`) | **Tier_A** | 生命科学 | **Ning Gao** | `A5013434529` | `0000-0003-3067-9993` | Peking University (`02v51f717`) | `31725007` | 0 | **4** | 77 | 46 | 43 | 34 | 4 | 142.75 |
| #13 (`Agent_13`) | **Tier_A** | 医学交叉 | **Jihui Hao** | `A5079537374` | `0000-0002-1607-1730` | Tianjin Med Univ Cancer Inst (`0152hn881`) | `81525021` | **2** | 0 | 39 | 34 | 32 | 13 | 0 | 142.20 |
| #14 (`Agent_14`) | **Tier_A** | 医学交叉 | **Xiaoping Miao** | `A5005035346` | `0000-0002-6818-9722` | Wuhan University (`033vjfk17`) | `81925032` | **1** | **3** | 90 | 56 | 25 | 7 | 3 | 141.45 |
| #15 (`Agent_15`) | **Tier_A** | 医学交叉 | **Yi Lin** | `A5090942414` | `0000-0001-8956-5734` | Shanghai Jiao Tong University (`0220qvk04`) | `81125004` | **2** | 0 | 53 | 45 | 17 | 5 | 3 | 136.65 |
| #16 (`Agent_16`) | **Tier_A** | 医学交叉 | **Junling Liu** | `A5100701947` | `0000-0002-2510-790X` | Shanghai Jiao Tong University (`0220qvk04`) | `81525001` | **1** | **3** | 45 | 40 | 27 | 7 | 0 | 136.35 |
| #17 (`Agent_17`) | **Tier_A** | 生命科学 | **Dezhi Mu** | `A5056073315` | `0000-0002-2599-7041` | Sichuan University (`011ashp19`) | `30825039` | **1** | **2** | 72 | 72 | 23 | 4 | 3 | 133.75 |
| #18 (`Agent_18`) | **Tier_A** | 医学交叉 | **Rui Chen** | `A5100403656` | `0000-0002-7003-6602` | Capital Medical University (`013xs5b60`) | `82025031` | **1** | **3** | 60 | 57 | 19 | 4 | 1 | 132.95 |
| #19 (`Agent_19`) | **Tier_A** | 生命科学 | **Zilong Qiu** | `A5029546120` | `0000-0003-4286-3288` | CAS / Xinhua Hosp SJTU (`034t30j35`) | `31625013` | **1** | **2** | 47 | 31 | 25 | 10 | 0 | 132.25 |
| #20 (`Agent_20`) | **Tier_A** | 医学交叉 | **Weiguo Zou** | `A5022404028` | `0000-0003-2516-0302` | Chinese Academy of Sciences / CEMCS (`034t30j35`) | `81725010` | **1** | **1** | 65 | 50 | 44 | 23 | 3 | 131.60 |
| #21 (`Agent_21`) | **Tier_A** | 医学交叉 | **Hai-Qiang Mai** | `A5037467201` | `0000-0002-9035-6814` | Sun Yat-sen Univ Cancer Center (`0400g8r85`) | `81425018` | **1** | **1** | 69 | 50 | 41 | 9 | 4 | 111.85 |
| #22 (`Agent_22`) | **Tier_A** | 医学交叉 | **Dan Xie** | `A5075846774` | `0000-0003-2242-3138` | Sun Yat-sen Univ Cancer Center (`0400g8r85`) | `81225018` | **1** | **1** | 36 | 30 | 29 | 20 | 2 | 109.05 |
| #23 (`Agent_23`) | **Tier_B** | 生命科学 | **Fuchou Tang** | `A5003323474` | `0000-0002-8625-7717` | Peking University (`02v51f717`) | `31625018` | 0 | 1 | 135 | 90 | 81 | 31 | 4 | 258.20 |
| #24 (`Agent_24`) | **Tier_B** | 生命科学 | **Yulong Li** | `A5100428710` | `0000-0002-9166-9919` | Peking University (`02v51f717`) | `31925017, 32525003` | 0 | 2 | 96 | 86 | 74 | 46 | 2 | 244.80 |
| #25 (`Agent_25`) | **Tier_B** | 生命科学 | **Long Zhang** | `A5100363498` | `0000-0001-8139-0474` | Zhejiang University (`00a2xv884`) | `31925013, 32525002` | 0 | 2 | 89 | 77 | 75 | 25 | 2 | 222.20 |
| #26 (`Agent_26`) | **Tier_B** | 生命科学 | **Bin Zhou** | `A5100673837` | `0000-0001-5278-5522` | Chinese Academy of Sciences / CEMCS (`034t30j35`) | `31625019` | 0 | 2 | 91 | 71 | 65 | 33 | 2 | 212.60 |
| #27 (`Agent_27`) | **Tier_B** | 生命科学 | **Wei Li** | `A5100318024` | `0000-0001-7864-404X` | Chinese Academy of Sciences / IOZ (`034t30j35`) | `32225030` | 0 | 2 | 72 | 62 | 58 | 20 | 2 | 166.80 |
| #28 (`Agent_28`) | **Tier_B** | 生命科学 | **Shuhua Xu** | `A5032774298` | `0000-0002-1975-1002` | CAS / Fudan University (`034t30j35`) | `31525014` | 0 | 1 | 93 | 68 | 49 | 10 | 3 | 154.60 |
| #29 (`Agent_29`) | **Tier_B** | 生命科学 | **Yuanhe Yang** | `A5014814366` | `0000-0002-5399-4606` | CAS / Institute of Botany (`034t30j35`) | `31825006, 32425004` | 0 | 0 | 73 | 38 | 31 | 26 | 4 | 136.40 |
| #30 (`Agent_30`) | **Tier_B** | 生命科学 | **Fangqing Zhao** | `A5087698339` | `0000-0002-6216-1235` | CAS / Beijing Inst of Life Sci (`034t30j35`) | `32025009` | 0 | 1 | 62 | 55 | 36 | 15 | 2 | 131.40 |
| #31 (`Agent_31`) | **Tier_B** | 生命科学 | **Fangfang Zhou** | `A5100736734` | `0000-0003-1870-7584` | Soochow University (`05t8y2r12`) | `32125016` | 0 | 1 | 53 | 47 | 45 | 12 | 0 | 130.40 |
| #32 (`Agent_32`) | **Tier_B** | 生命科学 | **Hui Yang** | `A5080035671` | `0000-0003-3590-722X` | CAS / Institute of Neuroscience (`034t30j35`) | `31925016` | 0 | **3** | 38 | 31 | 29 | 17 | 4 | 117.00 |

---

## 三、交付文件清单与 Phase 4 调度接入说明

所有交付件已双端同步至 **R2 远程专属目录**与 **本地专属汇总目录**：

| 文件名 | R2 路径 (`/home/auditor/10T3/paper_audit/cohort_triage/`) | 本地路径 (`d:\coding\论文审查\cohorts\jieqing_triage\`) | 内容说明 |
| :--- | :--- | :--- | :--- |
| `top32_target_labs.json` | `/home/auditor/10T3/paper_audit/cohort_triage/top32_target_labs.json` | [top32_target_labs.json](file:///d:/coding/论文审查/cohorts/jieqing_triage/top32_target_labs.json) | 32-Agent 并行调度主清单（1.59 MB，含 32 个实验室完整标识、既往信号证据及 **2,182 篇**近 10 年 OA DOI/PMID/PMCID/GEO-SRA 清单） |
| `top32_target_labs.csv` | `/home/auditor/10T3/paper_audit/cohort_triage/top32_target_labs.csv` | [top32_target_labs.csv](file:///d:/coding/论文审查/cohorts/jieqing_triage/top32_target_labs.csv) | Top-32 目标实验室扁平摘要表 |
| `jieqing_errata_retractions.csv` | `/home/auditor/10T3/paper_audit/cohort_triage/jieqing_errata_retractions.csv` | [jieqing_errata_retractions.csv](file:///d:/coding/论文审查/cohorts/jieqing_triage/jieqing_errata_retractions.csv) | 全量去重后的 **173 条**杰青既往撤稿/EoC/勘误总表（含实质性图像/数据分类标签与原文证据片段） |
| `jieqing_triage_report.md` | `/home/auditor/10T3/paper_audit/cohort_triage/jieqing_triage_report.md` | [jieqing_triage_report.md](file:///d:/coding/论文审查/cohorts/jieqing_triage/jieqing_triage_report.md) | 本中文分诊总结报告 |

### Phase 4 32-Agent 并行执行建议
- **并发槽位映射**：每个 Agent 按 `agent_slot`（`Agent_01`–`Agent_32`）直接读取 `top32_target_labs.json["labs"][i]["oa_papers_last_10y"]`，优先拉取 `is_pmc_oa == true`（共 **1,860 篇 PMCID**）与 `is_nature_family == true` 论文的 PMC 原图、Source Data Excel 附表及方法学引物/序列。
- **跨论文查重高命中优先级**：建议优先对 **Tier A 前 12 个实验室**（尤其具备多次图像重复/Western blot 勘误或图像撤稿史的 `Xiaochun Bai`、`Tianxin Lin`、`Peng Jiang`、`Lili Chen`、`Yanan Du`、`Yang Yu`、`Shaobo Xiao`、`Jihui Hao`、`Yi Lin`、`Weiguo Zou`、`Zilong Qiu`）执行**实验室内部跨年份、跨论文子图特征 FAISS 检索**，同时对高 Nature/GEO-SRA 密度的 **Tier B 10 个生命科学部实验室**开展 Source Data 统计异常、引物/载体一致性与 GEO/SRA 测序重复检测。
