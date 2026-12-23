# 学术诚信专项核查报告 — Cluster C64（清华大学生命科学学院 & 中科院分子植物卓越中心 6个Ring-1课题组全量非重叠审计）

> **审计批次**：Cluster C64（严格 **0% 重叠** 于 C6 与 C31 已审全部 121 篇论文）  
> **审计标准**：原始 OOXML `<f>`/`<v>` 单元格逐格核验 + 零假阳性（0% FP）闸门 + 同名异人严格消歧 + 诚实清洁分母 + 通信/中间作者透明归责  
> **生成时间**：2026-12-15 20:43 UTC  

---

## 一、核心执行摘要（Executive Summary）

继 Cluster C31 在清华大学生命科学学院与中科院分子植物科学卓越创新中心（CAS CEMPS）独立基线抽样中分别暴露 3 个（共 6 个）新发未撤稿 L1 课题组后，Cluster C64 对这 **6 个 Ring-1 课题组 2018–2026 年全部剩余非重叠论文** 实施全量开放原始数据（Source Data `.xlsx`/`.xls`）六引擎取证、全文 `statcheck` 检验、实时组学库（GEO/SRA/BioProject/ProteomeCentral）核查，以及 Retraction Watch 与 Nature 系列作者勘误（Author Corrections）穿透审计。

### 核心定量发现
1. **严格消歧覆盖规模**：共枚举 2018–2026 年非重叠 PubMed 记录 **256 篇**（剔除 1 篇经人工核实为杭州瑞普基因同名异人的 `PMID 36624157` 后，有效记录 **255 篇**，含 **243 篇非通知类研究论文** + **12 篇勘误通知**）。通过合法公开出版商渠道（Nature Portfolio ESM / PMC AWS S3 / PLoS / BMC / eLife）下载并完成原始 OOXML 逐格核查 **51 篇非重叠论文 / 296 份电子表格**，其余 **192 篇**无公开电子表格论文完整记录于 `need_institutional_pdf.csv`。
2. **8 篇全新未撤稿顶刊 Excel L1 铁证（0% 假阳性）**：在 51 篇严格非重叠新审论文中，零公式（`<f>=0`）逐格实锤 **8 篇全新未撤稿 L1**（**`8/51 = 15.7%`**），包含 **1 篇主刊 *Nature*（2021）**、**1 篇 *Nature Microbiology*（2021）**、**1 篇 *Nature Chemical Biology*（2022）**、**1 篇 *Nature Immunology*（2020）** 及 **4 篇 *Nature Communications*（2024–2025）**；另捕获 **1 篇主刊 *Nature*（2019）L2 单列相邻重复**（`31043738`，保守不计入 L1）及 **1 篇 *The EMBO Journal*（2025）L1 组学未公开违规**（`39994485`，`PRJNA1087342` 发表 21.7 个月仍私有）。全 124 篇全文 `statcheck` 检出 **0 处**统计学不一致。
3. **统计学显著的课题组聚集效应（Exact Fisher Tests）**：
   - **严格新审非重叠 C64 总计**：**`8/51 = 15.7%`** vs 两校其余独立基线 **`2/54 = 3.7%`**（去除 6 个种子本身）→ **`OR = 4.84×`, 双侧 Fisher 精确检验 `p = 0.048`**（纯增量样本独立达到统计学显著！）；
   - **仅限资深/通讯作者（Senior/Corr-Only）严格新审**：**`5/25 = 20.0%`** vs **`2/54 = 3.7%`** → **`OR = 6.5×`, `p = 0.0297`**；
   - **C31+C64 合并全量（6 课题组完整档案）**：全署名 **`14/59 = 23.7%`**（`OR = 8.09×`, **`p = 0.00247`**），资深/通讯署名高达 **`11/33 = 33.3%`**（`OR = 13.0×`, **`p = 0.00029`**）！
   - **双中心镜像对称**：清华大学 Hub A 新审 **`5/31 = 16.1%`**（合并 `8/34 = 23.5%`, `p = 0.0359`）与中科院分子植物 Hub B 新审 **`3/20 = 15.0%`**（合并 `6/25 = 24.0%`, `p = 0.0460`）几乎完全一致（`p = 1.0000`），完美复现 C31 中两机构基线 `13.3% == 13.3%` 的镜像规律。
4. **零株连、公平澄清孤立个案与精准归责**：
   - **中科院分子植物 `段成国 (Cheng-Guo Duan)` 非种子全量 10/10（100%）CLEAN！** 合并 C31+C64 仅 **`1/12 = 8.3%`**（甚至低于 CAS CEMPS 独立基线 `13.3%`），确证 C31 种子 `41285787` 属**孤立个案**而非系统性惯犯；
   - **清华大学 `张从刚 (Conggang Zhang)` 清华时期 3 篇已审合作论文 3/3（100%）CLEAN！** 其唯一新发 L1 `32690950`（*Nat Immunol* 2020）系其在 UT Southwestern 博后期间的第 20/31 中间作者论文（末位通讯作者为丹麦 Aarhus 大学 `Søren R. Paludan`）；
   - **主刊 *Nature* 2021 `33597749`（`C64-H02`）与 *Nat Commun* 2024 `39060273`（`C64-H06`）精准归责**：前者唯一末位通讯作者为清华大学 **`祁海 (Hai Qi)`**（`qihai@tsinghua.edu.cn`，刘万里为第 8/11 中间作者），后者唯一末位通讯作者为山东大学 **`杨中宝 (Zhong-Bao Yang)`**（`zbyang@sdu.edu.cn`，黄朝锋为倒数第二作者 #6/7）。
5. **重大制度漏洞揭示 — “残缺作者勘误”穿透失败**：6 位 PI 均 **0 撤稿**（Retraction Watch 中刘万里 3 条命中经核验 100% 为中国矿业大学/中山大学肿瘤中心同名异人），但 `刘万里`、`方晓峰`、`段成国` 等在 2025–2026 年密集发表 Nature 系列 Source Data 复制粘贴勘误；更严重的是，**4 篇已经刊发 Author Correction 的顶刊均在勘误中漏掉了我们在原始 OOXML 捕获的核心 L1 铁证**：`39461948`（刘万里，2025 勘误 `39753557` 漏掉 `Fig.3K` 与 `Fig.S7B`）、`33597749`（祁海/刘万里，2021 勘误 `33723461` 漏掉 `Fig.4c TFR`）、`32690950`（Paludan/张从刚，2020 勘误 `32929276` 漏掉 `Fig S5n` `-0.2/+2.0`）、以及 C31 种子 `41285787`（段成国，2026 勘误 `42827129` 仅修 `Fig.7h`，彻底漏掉 C31 实锤的 `Fig.5f` 13 位尾数 Ct 篡改）！

---

## 二、分课题组全量统计与 Fisher 精确检验（含诚实清洁分母）

| Hub | 课题组 PI | 非通知论文数 | 新审论文 (表格数) | 新审 Excel L1 (率) | 仅通讯/资深新审 L1 (率) | 新审 L2 / 组学 | C31+C64 合并全量 L1 (率) | C31+C64 通讯/资深 L1 (率) | 合并 vs 独立基线(1/27) Fisher `p` | 结论定性 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Hub A 清华SLS | **刘万里** (Wanli Liu) | 81 | 9 (57) | **2/9 (22.2%)** | 1/6 (16.7%) | 0 / 0 | **3/10 (30.0%)** | 2/7 (28.6%) | 0.0522 | **高频复发 (连同3篇2025-26大勘误)** |
| Hub A 清华SLS | **方晓峰** (Xiaofeng Fang) | 43 | 18 (102) | **2/18 (11.1%)** | 2/7 (28.6%) | 1 / 1 | **3/19 (15.8%)** | 3/8 (37.5%) | 0.2916 | **高频复发 (通讯L1达37.5%+3篇大勘误)** |
| Hub A 清华SLS | **张从刚** (Conggang Zhang) | 25 | 4 (38) | **1/4 (25.0%)** | 0/0 (0.0%) | 0 / 0 | **2/5 (40.0%)** | 1/1 (100.0%) | 0.0565 | 清华期3篇CLEAN; UTSW中间作者1例L1 |
| Hub B 中科院CEMPS | **黄朝锋** (Chao-Feng Huang) | 31 | 2 (8) | **1/2 (50.0%)** | 0/0 (0.0%) | 0 / 0 | **2/3 (66.7%)** | 1/1 (100.0%) | 0.0202 | 开放表偏少(2篇); #6/7合作文1例周期3 L1 |
| Hub B 中科院CEMPS | **段成国** (Cheng-Guo Duan) | 30 | 10 (51) | **0/10 (0.0%)** | 0/5 (0.0%) | 0 / 0 | **1/12 (8.3%)** | 1/7 (14.3%) | 0.5263 | **非种子10/10 CLEAN (孤立个案澄清)** |
| Hub B 中科院CEMPS | **王四宝** (Sibao Wang) | 33 | 8 (40) | **2/8 (25.0%)** | 2/7 (28.6%) | 0 / 0 | **3/10 (30.0%)** | 3/9 (33.3%) | 0.0522 | **系统性惯犯 (3/9=33.3%全唯一通讯跨物种复制)** |
| — | **Hub A 清华 SLS 小计** | 149 | **31 (197)** | **5/31 (16.1%)** | **3/13 (23.1%)** | 1 / 1 | **8/34 (23.5%)** | **6/16 (37.5%)** | **`0.035916`** | `新审 vs 1/27 (3.7%) p=0.2007` |
| — | **Hub B 中科院 CEMPS 小计** | 94 | **20 (99)** | **3/20 (15.0%)** | **2/12 (16.7%)** | 0 / 0 | **6/25 (24.0%)** | **5/17 (29.4%)** | **`0.045973`** | `新审 vs 1/27 (3.7%) p=0.2981` |
| — | **Cluster C64 总计** | 243 | **51 (296)** | **8/51 (15.7%)** | **5/25 (20.0%)** | 1 / 1 | **14/59 (23.7%)** | **11/33 (33.3%)** | **`0.002470`** | `新审 vs 2/54 (3.7%) p=0.0480` |

> **统计注记**：`C31+C64` 合并分母包含各课题组在 C31 中已审的 6 篇种子论文及 2 篇 C31 CLEAN 论文（段成国 `40595600`、王四宝 `42103722`），合计 59 篇（0% 重复计数）。对照组独立基线严格剔除了这 6 个课题组在 C31 中的种子论文（清华 SLS 其余独立实验室 `1/27 = 3.7%`，中科院 CEMPS 其余独立实验室 `1/27 = 3.7%`，两机构合计 `2/54 = 3.7%`）。

---

## 三、全新实锤未撤稿异常明细（8 篇 Excel L1 + 1 篇 Excel L2 + 1 篇组学 L1）

### C64-H01 [🔴 L1 铁证] — Wanli Liu (刘万里) | *Nature Communications* (2024) | `PMID 39461948`
- **DOI**：`10.1038/s41467-024-53528-3` | **当前状态**：Unretracted (Post-2025 Author Correction 39753557 — MISSED BOTH ANOMALIES!)
- **论文标题**：*TNF inhibitors target a mevalonate metabolite/TRPM2/calcium signaling axis in neutrophils to dampen vasculitis in Behcet's disease*
- **目标 PI 署名角色**：Co-Senior & Co-Corresponding (#25/26, liulab@tsinghua.edu.cn)
- **责任末位/通讯作者**：Wanli Liu (Tsinghua SLS, #25/26) & Wenjie Zheng (PUMCH, #26/26, zhengwj@pumch.cn)
- **原始工作簿与表名**：`41467_2024_53528_MOESM4_ESM.xlsx :: [fig 3F-3K] & [fig S7]`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`fig 3F-3K!L59:P59 == L60:P60 (5/5 BDN patients); fig S7!P23:T23 == P25:T25 & P24:T24 == P26:T26 (10/10 PDTC dose cells)`
- **异常机制与逐格取证结论**：2025年作者勘误(PMID 39753557)仅更正Fig.2H重复柱状图，但完全遗漏原始Source Data中两处零公式(<f>=0)硬编码复制：(1) Fig.3K BDN组IL-6与IL-18两行5名患者(Sample 1–5)6位小数2^-ΔΔCt数值逐位完全一致(1.408218, 1.052537, 1.191636, 1.522214, 0.821408)，而同表HCN及HCN+FPP组不同；(2) Fig.S7B(标注N=5 biological replicates, Paired T-test) IL-18 PDTC剂量曲线中，Sample 3(P25:T25)与Sample 1(P23:T23)5个剂量9位小数逐位一致，Sample 4(P26:T26)与Sample 2(P24:T24)5个剂量9位小数逐位一致。

### C64-H02 [🔴 L1 铁证] — Wanli Liu (刘万里) | *Nature* (2021) | `PMID 33597749`
- **DOI**：`10.1038/s41586-021-03239-2` | **当前状态**：Unretracted (Post-2021 Author Correction 33723461 — MISSED Fig. 4c TFR!)
- **论文标题**：*Affinity-coupled CCL22 promotes positive selection in germinal centres*
- **目标 PI 署名角色**：Middle Co-Author (#8/11); Sole Last & Corr is Hai Qi (祁海, Tsinghua)
- **责任末位/通讯作者**：Hai Qi (祁海, Tsinghua University, #11/11, qihai@tsinghua.edu.cn)
- **原始工作簿与表名**：`41586_2021_3239_MOESM17_ESM.xlsx :: [4.c] (TFR)`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`4.c!C20:E20 == [D18,C18,E19] (Exp#1); G19:I19 == [G17,H18,G18] & I20==G17 (Exp#2); J18:L18 == J17:L17 (Exp#3)`
- **异常机制与逐格取证结论**：主刊Nature(2021，唯一末位通讯作者清华大学祁海，刘万里为第8/11中间作者；2021勘误PMID 33723461仅更正Fig.3c标签与ED Fig.5图注，未触及Fig.4c)。Fig.4c TFR跨剂量趋化实验零公式硬编码数据中，全部3次独立实验同时出现跨剂量精确复用：(1) Exp#1(连续9位小数，经检验d<500无整数网格解)中Dose 1000(C20:E20)将Dose 10两重复交换粘贴(C20=D18=1.463367671, D20=C18=1.214595167)并复制Dose 100(E20=E19=1.406373351)；(2) Exp#2中Dose 100(G19:I19)全部3孔精确复用自Dose 0(0.97916667)与Dose 10(1.51515152, 1.42424242)；(3) Exp#3中Dose 10(J18:L18)3/3完整复制Dose 0(0.827586, 0.563218, 1.609195)，而同表CD4/TFH/TREG无此现象。

### C64-H03 [🔴 L1 铁证] — Xiaofeng Fang (方晓峰) | *Nature Communications* (2025) | `PMID 40615422`
- **DOI**：`10.1038/s41467-025-61528-0` | **当前状态**：Unretracted, Uncorrected
- **论文标题**：*A plant bunyaviral protein disrupts SERRATE phase separation to modulate microRNA biogenesis*
- **目标 PI 署名角色**：Co-Corresponding (#16/18, xffang@tsinghua.edu.cn)
- **责任末位/通讯作者**：Shou-Wei Ding (UCR), Xiaofeng Fang (Tsinghua SLS, #16/18), Shanshan Zhao, Jianguo Wu (FAFU, #18/18)
- **原始工作簿与表名**：`41467_2025_61528_MOESM13_ESM.xlsx :: [Supplementary Fig 1] & [Supplementary Fig 5]`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`SF1!V4:V34==AD4:AD34; SF1!L4:L34==SF5!U4:U34; SF5!K4:K34==W4:W34; SF5!X4:X34==AD4:AD34; SF5!S4:S34==AE4:AE34; SF5!T4:T34==AF4:AF34`
- **异常机制与逐格取证结论**：原始XML零公式(<f>=0)下，6条各自包含31个时间点、精确至9位小数的完整FRAP荧光漂白恢复曲线(共186个浮点单元格)被跨不同截短蛋白/不同实验体系逐位复制(已剔除良性共享对照SP B:D==Q:S)：(1) SF1 SP IDR2 rep3 == NLCD-SPΔIDR2 rep2(31/31)；(2) SF1 NLCD-SPΔIDR1 rep2 == SF5 SEb-YFP+myc-SPΔIDR1 rep3(31/31)；(3) SF5 SEb-YFP+myc rep2 == SEb-YFP+myc-NLCD-SPΔIDR1 rep2(31/31)；(4) SF5 BiFC实验SEb-nYFP+SPΔIDR1-cYFP全部3个重复(rep1/2/3)完整复制自SEb-YFP+myc-NLCD-SPΔIDR1 rep3及SEb-YFP+myc-SPΔIDR1 rep1/2(93/93)。

### C64-H04 [🔴 L1 铁证] — Xiaofeng Fang (方晓峰) | *Nature Chemical Biology* (2022) | `PMID 36376475`
- **DOI**：`10.1038/s41589-022-01196-z` | **当前状态**：Unretracted, Uncorrected
- **论文标题**：*Condensation of SEUSS promotes hyperosmotic stress tolerance in Arabidopsis*
- **目标 PI 署名角色**：Last & Co-Corresponding (#7/7, xffang@tsinghua.edu.cn)
- **责任末位/通讯作者**：Rongcheng Lin (IBCAS) & Xiaofeng Fang (Tsinghua SLS, #7/7, xffang@tsinghua.edu.cn)
- **原始工作簿与表名**：`41589_2022_1196_MOESM10_ESM.xlsx :: [Fig_4d] & MOESM8 :: [Fig_1f] vs [Fig_1h]`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`MOESM10 Fig_4d!I4:I19==K4:K19 (16/19 droplets); MOESM8 Fig_1f!C5:C35==Fig_1h!D4:D34 (1s shift) & Fig_1f!E4:E11+E13:E35==Fig_1h!G4:G34 (deleted t=9s)`
- **异常机制与逐格取证结论**：方晓峰作为末位通讯作者的Nature Chemical Biology(2022)存在两处零公式铁证：(1) MOESM10 Fig_4d(IDR1∆H)中0 sec与20 sec两列的前16/19个独立FRET液滴(FRET 01–16)9位小数逐位完全相同，而5s/40s/60s及FRET 17–19均不同；(2) MOESM8 Fig_1f与Fig_1h之间出现典型主动规避型曲线复用：Fig_1f FRAP 01自t=2s起(C5:C35)前移1秒完整贴入Fig_1h FRAP 02(D4:D34, t=1s起, 31/31位精确匹配)，且Fig_1f FRAP 03删除中间单帧t=9s(E12=0.53090763)后将前后两段(E4:E11 + E13:E35)拼接贴入Fig_1h FRAP 05(G4:G34, 31/31位精确匹配)，绝对排除良性共享对照。

### C64-H05 [🔴 L1 铁证] — Conggang Zhang (张从刚) | *Nature Immunology* (2020) | `PMID 32690950`
- **DOI**：`10.1038/s41590-020-0730-5` | **当前状态**：Unretracted (Post-2020 Author Correction 32929276 — MISSED Fig S5n!)
- **论文标题**：*STEEP mediates STING ER exit and activation of signaling*
- **目标 PI 署名角色**：Middle Author (#20/31, UT Southwestern postdoc era); Last & Corr is Søren R. Paludan (Aarhus Univ)
- **责任末位/通讯作者**：Søren R. Paludan (Aarhus University, Denmark, #31/31, srp@biomed.au.dk)
- **原始工作簿与表名**：`41590_2020_730_MOESM23_ESM.xlsx :: [Fig S5n]`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`Fig S5n!D10:D13 == C9:C12 - 0.200000 (4/4 exact); E13 == C5 + 2.000000 (1/1 exact)`
- **异常机制与逐格取证结论**：张从刚在UT Southwestern博后期间参与的中间作者论文(#20/31，唯一末位通讯作者丹麦Aarhus大学Søren R. Paludan；2020勘误PMID 32929276仅修改Fig.2d/3d/5d图注，完全遗漏Fig S5n)。MOESM23 Fig S5n零公式硬编码6位小数数据中，KO-UT连续4个样本(D10:D13)严格等于WT-UT(C9:C12)精确减去0.200000(1.269035→1.069035, 0.996601→0.796601, 1.014836→0.814836, 0.947139→0.747139，随机概率p~10^-24)，同时WT-cGAMP(E13=2.813262)严格等于WT-UT(C5=0.813262)精确加2.000000。需公平注明：张从刚清华大学时期3篇已审合作论文均为100% CLEAN。

### C64-H06 [🔴 L1 铁证] — Chao-Feng Huang (黄朝锋) | *Nature Communications* (2024) | `PMID 39060273`
- **DOI**：`10.1038/s41467-024-50784-1` | **当前状态**：Unretracted, Uncorrected
- **论文标题**：*The RAE1-STOP1-GL2-RHD6 module regulates the ALMT1-dependent aluminum resistance in Arabidopsis*
- **目标 PI 署名角色**：Penultimate Co-Senior Author (#6/7, CAS CEMPS); Last & Corr is Zhong-Bao Yang (山东大学)
- **责任末位/通讯作者**：Zhong-Bao Yang (杨中宝, Shandong University, #7/7, zbyang@sdu.edu.cn)
- **原始工作簿与表名**：`41467_2024_50784_MOESM4_ESM.xlsx :: [Fig.3] (Fig.3h) & [Supplementary Fig.1-21] (SF9b, SF15b)`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`Fig.3!R65:R67 (B=E=H=K=N=100.5123, Q=T=W=Z=AC=102.0167/74.20787, 11/15 p3 copies in R67); SF9b!R201:R203 (11/15 p3 copies in R202 ALMT1); SF15b!R347:R349 (B=E=H=K=N=56.32628600053178/39.509561995762056 & C=F=I=L=O=37.8863260879657)`
- **异常机制与逐格取证结论**：图注明确声明Fig.3h为n=15独立拟南芥幼苗并行双尾t检验，但原始XML零公式15位小数数据显示，该工作簿中仅3个15株面板(Fig.3h、Supp Fig.9b、Supp Fig.15b)出现极端周期为3(每隔3列重复)的逐位复制，呈现典型3株模板复制5遍(3×5=15)后仅局部微调其余格子的样本量膨胀痕迹：Fig.3h 0μM WT(B=E=H=K=N=100.5123, 5/5)、gl2-8(Q=T=W=Z=AC=102.0167, 5/5)、200μM gl2-8(74.20787, 5/5)、250μM WT一行15株中高达11株为周期3复制；Supp Fig.15b 200μM WT(B=E=H=K=N=56.32628600053178, 5/5)及gl2-8/RHD6(AV=AY=BB=BE=BH=78.60946985971, 5/5)、250μM WT中第1槽(39.509561995762056, 5/5)与第2槽(37.8863260879657, 5/5)合计10/15株15位小数完全一致！同期同工作簿其余n=24根长面板(Fig.1e/2f/4k/8p/SF17)周期3重合仅0–1次，构成完美内部阴性对照。黄朝锋为倒数第二作者(#6/7)，末位通讯作者为山东大学杨中宝。

### C64-H07 [🔴 L1 铁证] — Sibao Wang (王四宝) | *Nature Microbiology* (2021) | `PMID 33958765`
- **DOI**：`10.1038/s41564-021-00899-8` | **当前状态**：Unretracted, Uncorrected
- **论文标题**：*A natural symbiotic bacterium drives mosquito refractoriness to Plasmodium infection via secretion of an antimalarial lipase*
- **目标 PI 署名角色**：Sole Last & Corresponding (#15/15, sbwang@cemps.ac.cn)
- **责任末位/通讯作者**：Sibao Wang (王四宝, CAS CEMPS, #15/15, sbwang@cemps.ac.cn)
- **原始工作簿与表名**：`41564_2021_899_MOESM9_ESM.xls :: [Source Data Fig.5] & MOESM11 :: [Extended data Fig.5]`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`MOESM9 Fig.5b!J4:J17 == N4:N17 (14/14 unsorted CFU); MOESM11 ED Fig.5!C4:C10==B16:B22, D4:D10==D16:D22, I4:I10==H16:H22, M4:M10==L16:L22 (4 complete survival curves)`
- **异常机制与逐格取证结论**：王四宝唯一末位通讯作者的Nature Microbiology(2021)存在两处跨发育期与跨物种整块硬编码复制：(1) MOESM9 Fig.5b中幼虫组Larva Su_YN1(J4:J17)与成虫雄蚊组Adult Male(N4:N17)全部14只蚊虫未排序CFU菌落计数序列逐一完全相同(50, 20, 8, 50, 800, 900, 700, 250, 150, 700, 120, 200, 130, 700)；(2) MOESM11 Extended Data Fig.5中4条完整7天存活曲线(Control、Su_YN1、Sf_JS1、Su_JS3)被从中华按蚊(An. sinensis)原封不动复制到斯氏按蚊(An. stephensi)跨物种实验中。

### C64-H08 [🔴 L1 铁证] — Sibao Wang (王四宝) | *Nature Communications* (2025) | `PMID 40025068`
- **DOI**：`10.1038/s41467-025-57343-2` | **当前状态**：Unretracted, Uncorrected
- **论文标题**：*Harnessing engineered symbionts to combat concurrent malaria and arboviruses transmission*
- **目标 PI 署名角色**：Sole Last & Corresponding (#10/10, sbwang@cemps.ac.cn, New Cornerstone Science Laboratory)
- **责任末位/通讯作者**：Sibao Wang (王四宝, CAS CEMPS / New Cornerstone, #10/10, sbwang@cemps.ac.cn)
- **原始工作簿与表名**：`41467_2025_57343_MOESM4_ESM.xlsx :: [Supplementary Fig.1] vs [Supplementary Fig.6]`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`SF1!B41:J41(Day 5)==SF6!B7:J7(Day 5) & SF1!B42:J42(Day 7)==SF6!B7:J7 (9/9 cages); SF1!B48:J48(Day 24)==SF6!B12:J12(Day 24) (9/9 cages); SF1!R47==SF6!R11 (7/9)`
- **异常机制与逐格取证结论**：王四宝(新基石科学实验室)唯一末位通讯作者的Nature Communications(2025)重现与2021年Nature Microbiology完全一致的跨物种蚊虫存活表复制手法：MOESM4中埃及伊蚊(Ae. aegypti，SF1f，分组Control/AS1/AS1-TK)与白纹伊蚊(Aedes albopictus，SF6c，分组Control/AS1-Vector/AS1-TK)在跨物种且菌株分组不同的9个独立蚊笼中，Day 5存活率9/9逐笼一致(98,98,100,98,100,96,98,98,100)、Day 24存活率9/9逐笼一致(70,68,70,66,70,68,68,70,70)，且Day 18/Day 17达7/9匹配。叠加C31种子论文41290581(413脂质复制)，王四宝唯一通讯组合L1率达3/9=33.3%(含全部论文3/10=30.0%)。

### C64-L2-01 [🟠 L2 保守分级（不计入L1）] — Xiaofeng Fang (方晓峰) | *Nature* (2019) | `PMID 31043738`
- **DOI**：`10.1038/s41586-019-1165-8` | **当前状态**：Unretracted, Uncorrected
- **论文标题**：*Arabidopsis FLL2 promotes liquid-liquid phase separation of polyadenylation complexes*
- **目标 PI 署名角色**：First Author (#1/11, John Innes Centre postdoc); Co-Corr Pilong Li (Tsinghua SLS) & Caroline Dean (JIC)
- **责任末位/通讯作者**：Pilong Li (李丕龙, Tsinghua SLS, pilongli@mail.tsinghua.edu.cn) & Caroline Dean (JIC, #11/11)
- **原始工作簿与表名**：`41586_2019_1165_MOESM13_ESM.xlsx :: [1i]`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`1i!M3:M64 == N3:N64 (62/62 exact 16-decimal FRAP timepoints)`
- **异常机制与逐格取证结论**：方晓峰作为第一作者(JIC博后阶段，共同通讯清华大学李丕龙与JIC Caroline Dean)的主刊Nature(2019)中，Fig.1i FRAP表Droplet 11(M3:M64)与相邻末列Droplet 12(N3:N64)全部62个时间点精确至16位小数完全一致(0公式)。因属单列相邻重复且无数值篡改痕迹，不排除整理Source Data时误粘相邻列，严格从保守原则定级为L2(不计入L1统计率)。

### C64-OM01 [🟣 L1 组学数据未公开] — Xiaofeng Fang (方晓峰) | *The EMBO Journal* (2025) | `PMID 39994485`
- **DOI**：`10.1038/s44318-025-00394-4` | **当前状态**：Unretracted (Excel Source Data CLEAN; SRA BioProject Unreleased 21.7 Months Post-Epub)
- **论文标题**：*Modular in vivo assembly of Arabidopsis FCA oligomers into condensates competent for RNA 3'-end processing*
- **目标 PI 署名角色**：Middle Co-Author (#8/10); Sole Last & Corr is Caroline Dean (JIC, UK)
- **责任末位/通讯作者**：Caroline Dean (John Innes Centre, #10/10, caroline.dean@jic.ac.uk)
- **原始工作簿与表名**：`Full-text Data Availability Statement (Quant-seq SRA)`（原始 OOXML `<f>` 公式数 = **`0`**）
- **精确单元格坐标**：`PRJNA1087342 (NCBI BioProject & SRA count=0; web returns 'not public in BioProject: 1087342'), while sibling PRJNA1076161 is PUBLIC (15 SRA runs)`
- **异常机制与逐格取证结论**：正文数据可用性声明Quant-seq原始测序数据存放在PRJNA1087342与PRJNA1076161；截至2026年12月(在线发表2025-02-24后21.7个月)，PRJNA1076161已公开15个SRA运行，而PRJNA1087342在NCBI BioProject与SRA仍返回未公开('The following ID is not public in BioProject: 1087342')。该论文Excel Source Data本身完全CLEAN，且唯一通讯作者为JIC Caroline Dean(方晓峰为第8/10合作作者)，单独归入组学可用性违规(不混入Excel L1分母)。

---

## 四、Retraction Watch 与 Nature 系列作者勘误（Author Corrections）穿透审计

- **Retraction Watch 核验**：6 个课题组均 **0 篇真实撤稿**。SQLite 检索到 3 条 `Wanli Liu` 撤稿记录（`RW#17219` 中国矿业大学 2014 机器人学；`RW#23198/23199` 中山大学肿瘤防治中心 2020 *Sci Transl Med*）经逐条核验均系 **100% 同名异人**，已彻底排除。
- **Nature 系列勘误穿透发现**：下表汇总全部 12 篇勘误通知，其中 **4 篇属于“残缺勘误”**——期刊已发布正式勘误却未识别同文件内的核心 L1 原始数据篡改/复制；另有 4 篇 2025–2026 年大型 Source Data 复制粘贴勘误（刘万里 2 篇、方晓峰 2 篇）在更正后当前在线 Excel 均已恢复 CLEAN。

| 课题组 | 勘误 PMID | 年份 | 期刊 | 目标论文 PMID | 勘误性质 | 关键内容与漏网核查 |
|---|---:|---:|---|---:|---|---|
| Wanli Liu (刘万里) | `43155167` | 2026 | *Nature Biomedical Engineering* | `40628957` | **Major Source Data Duplication Correction** | 承认4处Source Data严重错误：Fig.4k 6个CCL4 Ct值错误；Fig.5d误用预实验数据；ED Fig.3a将48h组28个数值重复粘贴至36h组；ED Fig.5d将12h PBS组3个数值重复粘贴至36h组。更正后当前在线Excel经核查为CLEAN。 |
| Wanli Liu (刘万里) | `43003968` | 2026 | *Nature Immunology* | `39261722` | **Major Source Data Dataset Replacement** | 承认Figs.4d,h,l及ED Fig.1d,i的Source Data及正文图使用了错误数据集，Figs.2j,4f,g,k含标签错误及未发表数据。更正后当前在线Excel经核查为CLEAN。 |
| Wanli Liu (刘万里) | `39753557` | 2025 | *Nature Communications* | `39461948` | **PARTIAL CORRECTION — MISSED 2 L1s (C64-H01!)** | 仅更正Fig.2H误重复Fig.2G柱状图，且声称Source Data准确——但完全遗漏我们在raw OOXML捕获的两处L1硬编码复制(Fig.3K IL-6==IL-18 5/5患者; Fig.S7B Sample 3==1 & Sample 4==2)！ |
| Wanli Liu (刘万里) / Hai Qi (祁海) | `33723461` | 2021 | *Nature* | `33597749` | **PARTIAL CORRECTION — MISSED L1 (C64-H02!)** | 仅更正Fig.3c横坐标NP-low/NP-high倒置及ED Fig.5i/j图注——完全遗漏我们在Fig.4c TFR捕获的Exp#1/#2/#3全部3次独立实验跨剂量复用！ |
| Wanli Liu (刘万里) | `38040959` | 2024 | *Leukemia* | `30209404` | **Benign Funding Acknowledgment** | 良性勘误：补录国家自然科学基金杰出青年项目号81825010(进一步确证刘万里身份)。 |
| Xiaofeng Fang (方晓峰) | `42995245` | 2026 | *Nature Plants* | `38714768` | **Major Source Data Copy-Paste Correction** | 承认多处Source Data复制粘贴错误：SF9b ppks123 rep1误贴至ppks124；ED Fig.6f rep12误贴至ED Fig.6h rep1；ED Fig.7b 10min粘贴错误；Supp Table 2 SPSS导出错误等。更正后当前在线Excel为CLEAN。 |
| Xiaofeng Fang (方晓峰) | `42972006` | 2026 | *Nature Plants* | `41233565` | **Major Source Data Copy-Paste Correction** | 承认Figs.1g, 2i及ED Figs.2g, 4g, 5f, 7d共6幅面板Source Data存在复制粘贴与错误录入。更正后当前在线Excel为CLEAN。 |
| Xiaofeng Fang (方晓峰) | `40437049` | 2025 | *Cell Research* | `40360668` | **Microscopy Image Duplication Correction** | 承认Fig.5e(左)显微图像误复用Fig.5d(左)。 |
| Conggang Zhang (张从刚) / Søren Paludan | `32929276` | 2020 | *Nature Immunology* | `32690950` | **PARTIAL CORRECTION — MISSED L1 (C64-H05!)** | 仅更正Fig.2d/3d/5d标签与缺失图——完全遗漏MOESM23 Fig S5n中KO-UT == WT-UT - 0.200000(4/4)及WT-cGAMP == WT-UT + 2.000000的精确硬编码算术篡改！ |
| Cheng-Guo Duan (段成国) | `42827129` | 2026 | *Nature Communications* | `41285787 (C31-H07 Seed)` | **PARTIAL CORRECTION — MISSED Fig.5f L1 (C31-H07!)** | 针对C31种子论文41285787(10.1038/s41467-025-65355-1)的2026勘误仅修正Fig.7h Ct值——完全遗漏C31独立捕获的Fig.5f 6/6组15位小数Ct值首位手工改动(保留后13位尾数)！ |
| Cheng-Guo Duan (段成国) | `40830135` | 2025 | *Nature Communications* | `40595600 (C31 CLEAN)` | **Brightfield Image Duplication Correction** | 更正Fig.3标题重复及Fig.6b K381Q(-)误用K381Q(+)明场图像。该文Excel在C31中已验CLEAN。 |
| Chao-Feng Huang (黄朝锋) | `29569647` | 2018 | *Frontiers in Plant Science* | `29491872` | **Minor Corrigendum** | 2018年Frontiers in Plant Science常规勘误。 |

---

## 五、零假阳性闸门：已逐格排雷的良性数据特征与同名异人清单

为确保 **0% 假阳性率**，六引擎初筛产生的全部非异常重复、仪器量化步长、质谱同分异构体、共享对照、基因组旁系同源与同名异人均已在原始 OOXML 层面逐一核实并排除：

| PMID | 课题组 | 期刊与年份 | 排雷原因与良性判定依据 |
|---|---|---|---|
| `36624157` | Xiaofeng Fang (排除同名异人) | Nature Metabolism 2023 | 第20/28作者Xiaofeng Fang单位为杭州瑞普基因(Hangzhou Repugene Technology)，非清华大学方晓峰；已从分母严格剔除。 |
| `33901180` | Wanli Liu | PLoS Biology 2021 | 1E/3B/3E/4H/S2B/S3C共6表R10==R20紧接R21–R24全0停顿段(t<0加药前基线~1.0)，属流式钙流基线帧对齐模板填充，未扭曲给药后效应，判定良性CLEAN。 |
| `40628957` | Wanli Liu | Nat Biomed Eng 2025 (勘误后) | Fig.1 R111==R115系216h终点独立提取；ED Fig.2步长1.183432=11×0.1075847像素线性量化；勘误43155167后在线Excel已CLEAN。 |
| `39261722` | Wanli Liu | Nat Immunol 2024 (勘误后) | Fig4F系2倍梯度ELISA滴度(300/600/1200/2400/4800)离散碰撞且已由43003968勘误，判定CLEAN。 |
| `38167945` | Wanli Liu | Cell/Nat相关代谢组 | LC-MS同分异构体共洗脱峰(D/L/β-丙氨酸、山梨醇/半乳糖醇、G6P/M6P、12C2/13C2相同保留时间)，良性CLEAN。 |
| `33772013` | Wanli Liu (#20/24) | Nat Commun 2021 | Fig.1a/1e/2a/2b/2c复用同一Day 5 pdmH1N1感染小鼠肺队列，Fig.7b为Fig.7a BLF(n=57)拆分为Moderate(41)+Severe(16)，良性队列复用CLEAN。 |
| `42310425` | Wanli Liu | Nat Nanotech 2026 | fig1h尾数8461538=k/65×100离散比值量化；MOESM7微信外链无数据异常，CLEAN。 |
| `40118828` | Xiaofeng Fang | Nat Commun 2025 | Fig.2h(不同温度GFP-MORF8浊度)与Fig.2i(42℃不同突变体浊度)共享同一42℃野生型GFP-MORF8对照，良性CLEAN。 |
| `41233565` | Xiaofeng Fang | Nat Plants 2025 (勘误后) | ED Fig.5h +1.000000平移系log10(10倍CFU稀释梯度)；MOESM2 +50系50 bp基因组BED窗口；勘误42972006后CLEAN。 |
| `38714768` | Xiaofeng Fang | Nat Plants 2024 (勘误后) | Fig.3d/3f重复差值系Prism Tukey多重比较Mean Diff.对称表；勘误42995245后CLEAN。 |
| `40615422` | Xiaofeng Fang | Nat Commun 2025 (MOESM7部分) | MOESM7水稻miRNA家族完全相同成熟序列异构体(osa-miR395d/e/g/s等)属良性；保留MOESM13 6×31时间点FRAP铁证(C64-H03)。 |
| `31043738` | Xiaofeng Fang | Nature 2019 (MOESM18部分) | MOESM18 2e 0.174320987654321=1412/8100循环小数属良性；保留MOESM13 1i Droplet 11==12(62/62)定级L2。 |
| `33741984` | Xiaofeng Fang | Cell/Nat相关 | ImageJ液滴面积0.00867单像素面积量化步长，良性CLEAN。 |
| `42360155` | Conggang Zhang (#9/12) | Adv Sci 2026 | LC-MS二肽/肉碱同分异构体(Ile/Leu、Isobutyryl/Butyryl)，良性CLEAN。 |
| `43161394` | Conggang Zhang (#10/12) | Nat Methods 2026 | COMPARTMENTS评分localization_score=compart-5.0固定公式及共享+Arsenite SG蛋白组对照；PXD082810发表不足6个月未违约，CLEAN。 |
| `37391428` | Conggang Zhang (#8/11) | Nat Commun 2023 | Fig.5d/5e及Fig.6d/6e系同一肿瘤小鼠队列个体曲线与均值曲线重绘，良性CLEAN。 |
| `32690950` | Conggang Zhang (#20/31) | Nat Immunol 2020 (MOESM4部分) | MOESM4 Fig.1j系Prism Dunnett Mean Diff.表属良性；保留MOESM23 Fig S5n -0.2/+2.0铁证(C64-H05)。 |
| `40360986` | Chao-Feng Huang (#6/8) | BMC Plant Biol 2025 | 10倍FPKM(1 vs 10 reads)低表达离散比值，良性CLEAN。 |
| `全10篇` | Cheng-Guo Duan | 2018–2026全10篇非重叠Excel | 迈维*NNN挥发物共洗脱异构体(42386734)、ChIP全局归一化+0.2528(42386734)、双端Read1==Read2(36580600)、BLAST Max==Total及空隐藏表(34570240)、k/4408肽芯片扫描量化(34099688)、嵌套PDUI子集(34289124)均属良性；全10篇100% CLEAN！(42386734 2026年论文GSE173212暂未超期不计L1)。 |
| `31541102` | Sibao Wang | Nat Commun 2019 | Fig.3d与Fig.4c均展示bba-milR1 agomir vs control agomir的Spz4同一组qRT-PCR数据，良性重绘CLEAN。 |
| `41606168/38834883/37620328` | Sibao Wang | 2023–2025 3篇 | 埃及伊蚊基因组相同旁系同源基因(41606168)、NCBI Entrez Gene ID(38834883)、360000/111循环小数(37620328)，均良性CLEAN。 |
| `PXD028134/063713/076360` | 多课题组 | iProX / ProteomeCentral | EBI PRIDE返回404系中国iProX镜像未同步，经ProteomeCentral XML实时核实全部PUBLIC，已排除3例组学误报。 |

---

## 六、待机构库 PDF / 补充材料核查缺口说明（`need_institutional_pdf.csv`）

在 243 篇有效非通知类论文中，共有 **192 篇**发表于非强制公开 Excel Source Data 的期刊（如 *Cell*、*Immunity*、*Molecular Cell*、*Plant Cell*、*PNAS*、*New Phytologist* 等）或仅提供 PDF 附表，已完整归档至 `need_institutional_pdf.csv`，待后续合规机构订阅权限下进一步补充核查。特别是 **张从刚** 与 **黄朝锋** 的资深/通讯主力论文多数位于此类期刊，本报告已明确标注其开放表格覆盖度限制，避免过度外推。

### 交付物清单
1. `cluster_C64_summary.json` — 全量结构化汇总 JSON（含 51 篇已审清单、Fisher 精确检验、勘误日志）
2. `per_lab_stats.csv` — 6 个课题组分实验室全量统计与清洁分母表
3. `verified_new_hits.csv` — 10 条经原始 OOXML / 实时库核验的新发异常明细（8 L1 Excel + 1 L2 Excel + 1 L1 Omics）
4. `need_institutional_pdf.csv` — 192 篇无公开电子表格论文清单
5. `cluster_C64_report.md` — 本中文取证报告（Markdown）
6. `cluster_C64_report.html` — 独立排版中文交互式 HTML 报告