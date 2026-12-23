# 聚类扩展专项审查报告 C99：南京鼓楼医院四大临床 PI 延伸 + 周庆华/李吉/顾兵外部枢纽 + 广东省人民医院（GDPH）独立基线与广州四大旗舰医院横向对比

> **审计时间 (UTC)**：2026-12-16T01:37:38Z  
> **零重叠严格断言**：对照 R2 全部既有集群 C1–C98（`97` 个目录、`232` 份已审计文件、`125` 个工作簿目录，含 **`19,393` PMIDs / `18,866` DOIs**），本批次 **`pmid_overlap = 0`、`doi_overlap = 0`**；GDPH Ring-3 基线 **`20 / 20` 独立临床 PI、100% 末位署名广东省人民医院、0 顾兵重叠**。  
> **零误报门控（0% FP）**：全部 3 例 L1 与 4 例 L2 均经 OpenPyXL 逐单元格裸值、`sheet*.xml` 公式、`docProps/core.xml` 元数据、OA 正文图注与实时 PubMed/Crossref 勘误撤稿校验（全部 **0 撤稿、0 勘误**）；强制执行 `.zip/.rar/.7z` 压缩包全量解包（解压获 `126` 份工作簿，**直接捕获 3 例 L1 中的 2 例！**）及敏感 `0-mod-3` qPCR 倒推扫描。

---

## 一、核心执行摘要与五大重磅发现

- **总体前瞻审计规模**：**`71` 篇零重叠未撤稿论文 / `411` 份 Excel Source Data 工作簿**（含 **`126` 份 `.zip/.rar` 解包工作簿**）+ **`210` 篇 OA 全文**（叠加 `16` 篇 2025–2026 GDPH Nature HTML 补扫 ICLAC），另有 `617` 篇无开放 Excel 的非综述论文记入 `need_institutional_pdf.csv`。
- **核验确认新增未撤稿违规论文**：**`3` 篇重磅末位通讯 *Nature Communications* L1（`3/71 = 4.23%`）+ `4` 篇 L2**（`3` 例 ICLAC v14 未披露 HeLa 污染细胞系 + `1` 例 NCBI 唯一测序库未公开）；Excel 数值层面 **`68 / 71 = 95.77%` CLEAN**（叠加 `PMID 33473107` ICLAC L2 后，71 篇 Excel 审计论文总体 **`67 / 71 = 94.37%` CLEAN**；`0-mod-3` qPCR 倒推 `0` 例、`statcheck` 判决反转 `0 / 210`、跨论文真实克隆 `0` 例）。
- **核心突破与对比结论**：
  1. **暨南大学 `周庆华*`（`C99_B1_Qinghua_Zhou`）捕获殿堂级 `70` 个活体 `=AH...+6` 造假公式（*Nat Commun* 2026, `PMID 41611679`）**：从 `.zip` 附件解包出的 `zip_Source_data_file.xlsx` 中直接留存 **`70` 个活体 `=AH81+6..=AH100+6`（Fig. 4）与 `=AH76+6..=AH135+6`（Fig. 5f）造假公式**，另有 `30/30` 粘贴态 `+6.000` 及 `60/60` 跨实验（雄虫 ROS == 雄虫 mitoGFP）克隆！且该文并列倒二作者 **`Qin-Li Wan`（万钦黎）与末位作者 `Qinghua Zhou`（周庆华）**正是 C69 种子 *Nat Commun* 2022（`PMID 35140229`，5表常数平移 `-5/+2/+13`）的原班核心作者——构成**同一手法、同一搭档的二连 *Nature Communications* L1 铁证**！（另检出周庆华末位 *Nat Commun* 2021 `PMID 33473107` 27次使用未披露 HeLa 污染 `L02` 的 ICLAC L2。）
  2. **湘雅医院皮肤科 `李吉*`（`C99_B2_Ji_Li`）再获二连末位通讯 *Nature Communications* L1（`PMID 41748637`, 2026）——精确复现其 C69 种子算术中点造假签名！** `MOESM24::Fig.S15b & S15c`（最后修改者为并列通讯作者邓智利，`<f>=0`）中，两整批连续毛囊（NB 组第 28–41 列共 14 根 + B 组第 59–65 列共 7 根 = **`21/69`**）的 D4 测量值全部精确等于 `(D2+D6)/2`，暴露出 3 位小数仪器下不可能存在的 4 位半千分位 `.xxx5`（`1.2495, 1.3415, 1.4355` 等，`P < 10⁻⁶³`），与 C69 种子 `PMID 39179539`（16/16 精确中点）如出一辙！
  3. **广州四大旗舰医院 Ring-3 独立基线四重奏（Quartet）圆满收官——广东省人民医院（GDPH）表现最优（`1/20 = 5.00%` L1, `19/20 = 95.00%` CLEAN）！**
     - **广州四大旗舰医院独立 Ring-3 汇总**：中山二院 SYSMH `6/46 (13.04%)` > 中山肿瘤 SYSUCC `3/34 (8.82%)` > 南方医院 Nanfang `2/32 (6.25%)` > **广东省人民医院 GDPH `1/20 (5.00%)`**；四院内部齐性检验 `χ² = 1.59, p = 0.6617`（无显著院际异质性），四院合并基线 **`12 / 132 = 9.09%`**；
     - **跨省对比揭示南京鼓楼医院极端异常富集**：尽管 GDPH 与南京鼓楼医院的被动公开撤稿率几乎完全重合（RW 2018–2026：`3.070‰` [`35/11,399`] vs `3.066‰` [`40/13,045`], `p = 1.000`；PubMed 2018–2026：`3.334‰` vs `3.603‰`, `p = 0.744`），但前瞻性开放 Excel L1 检出率**南京鼓楼医院（C69 `6/20 = 30.00%`）显著高于广州四大旗舰医院合并基线（`12/132 = 9.09%`，`OR = 4.2857, 双侧 Fisher p = 0.0162*`）**，亦为 GDPH（`5.00%`）的 **6 倍**（`OR = 8.1429, p = 0.0915`）。
     - GDPH Ring-3 唯一命中的 `PMID 41261096`（*Nat Commun* 2025，陈振国末位，从 `.zip` 解压获证，且 `core.xml` 最终修改者为 `chenzhenguo1124@hotmail.com`）为三重 L1 铁证：`DDX4 == TUNEL / 15.62`（25/25 16位浮点精确等比）+ `Gabarap11` 11/12 Ct 拼贴篡改 + `fig2 l` `-1.000000` 6位尾数平移。
  4. **诚实记录 CLEAN 分母（零株连原则）**：南京鼓楼医院四大临床 PI（谢峻 `0/4`、刘畅 `0/4`、刘颂 `0/1`、沈萍萍+朱景宁 `0/6`）在剔除 C69 种子后，本批次审及的其余 **`15 / 15`（`100.0%`）开放 Excel 论文全部 CLEAN**（仅在 OA 全文中检出 2 例历史合作论文的 ICLAC L2：`31534518` `HL-7702` 与 `34459127` `BGC-823`）；GDPH `顾兵*`（`C99_B3a`）全部 **`12 / 12`（`100.0%`）开放 Excel 论文 CLEAN**（仅在 2026 年 8 月 *PLoS Pathogens* `PMID 42636267` 检出 1 例未公开测序库 `PRJNA1391018` L2）。

---

## 二、各审计池定量汇总（`per_hub_stats.csv`）与诚实 CLEAN 分母

| 审计池 (`pool_id`) | 所属 Hub | 零重叠目录 | OA 全文 | Excel 审计 | 工作簿(含ZIP解包) | 新增 L1 | 新增 L2 (总/Excel内) | Excel CLEAN | Excel L1 率 | Excel CLEAN 率 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C99_A1_Jun_Xie` (Jun Xie (谢峻, Drum Tower Cardiology, excl. 40148319)) | `Hub_C99_A` | 49 | 20 | **4** | 17 (0) | **0** | 0 (0) | **4** | **0.00%** | **100.00%** |
| `C99_A2_Chang_Liu` (Chang Liu (刘畅, Drum Tower Endocr / CPU, excl. 42092182)) | `Hub_C99_A` | 77 | 23 | **4** | 14 (0) | **0** | 1 (0) | **4** | **0.00%** | **100.00%** |
| `C99_A3_Song_Liu` (Song Liu (刘颂, Drum Tower Gastric Surg, excl. 41639191)) | `Hub_C99_A` | 87 | 19 | **1** | 2 (0) | **0** | 1 (0) | **1** | **0.00%** | **100.00%** |
| `C99_A4_Shen_Zhu` (Pingping Shen + Jing-Ning Zhu (NJU SLS / Drum Tower, excl. 39179603/41663713)) | `Hub_C99_A` | 72 | 21 | **6** | 31 (0) | **0** | 0 (0) | **6** | **0.00%** | **100.00%** |
| `C99_B1_Qinghua_Zhou` (Qinghua Zhou (周庆华, Jinan Univ BIIT, excl. 35140229)) | `Hub_C99_B` | 38 | 14 | **9** | 109 (77) | **1** | 1 (1) | **8** | **11.11%** | **88.89%** |
| `C99_B2_Ji_Li` (Ji Li (李吉, CSU Xiangya Hosp Derm, excl. 39179539)) | `Hub_C99_B` | 203 | 49 | **15** | 110 (11) | **1** | 0 (0) | **14** | **6.67%** | **93.33%** |
| `C99_B3a_Bing_Gu` (Bing Gu (顾兵, GDPH Lab Med, excl. 38565558)) | `Hub_C99_B` | 202 | 60 | **12** | 56 (15) | **0** | 1 (0) | **12** | **0.00%** | **100.00%** |
| `C99_B3b_GDPH_Ring3` (GDPH Independent Ring-3 Baseline (20 distinct clinical PIs, 2021-2026)) | `Hub_C99_B` | 70 | 4 | **20** | 72 (23) | **1** | 0 (0) | **19** | **5.00%** | **95.00%** |
| **合计 (`Cluster C99`)** | **Hub A + B** | **798** | **210** | **71** | **411 (126)** | **3** | **4 (1)** | **68** | **4.23%** | **95.77%** |

---

## 三、广州四大旗舰医院 Ring-3 独立基线四重奏与跨省统计检验

### 3.1 广州四大旗舰医院独立 Ring-3 基线对比

| 医院 | 来源集群 | 前瞻性开放 Excel 审计篇数 | 核验 L1 篇数 | L1 检出率 | Excel CLEAN 篇数 | Excel CLEAN 率 |
|---|---|---:|---:|---:|---:|---:|
| SYSMH (Sun Yat-sen Memorial Hospital, 中山二院) | `C58 Ring-3` | 46 | **6** | **13.04%** | 40 | 86.96% |
| SYSUCC (Sun Yat-sen Univ Cancer Center, 中山肿瘤) | `C67 Ring-3` | 34 | **3** | **8.82%** | 31 | 91.18% |
| Nanfang Hospital SMU (南方医科大学南方医院) | `C5 Ring-3 Lead` | 32 | **2** | **6.25%** | 30 | 93.75% |
| GDPH (Guangdong Provincial People's Hosp, 广东省人民医院) | `C99 Ring-3` | 20 | **1** | **5.00%** | 19 | 95.00% |
| **广州四大旗舰医院合并基线（Quartet Pooled）** | **C5+C58+C67+C99** | **132** | **12** | **9.09%** | **120** | **90.91%** |

### 3.2 精确双侧 Fisher 检验与 GDPH 宏观撤稿基线

- **GDPH 宏观 PubMed / RW 基线**：2018–2026 PubMed 非公告论文 **`11,399`** 篇，公开撤稿 **`38`** 篇（**`3.334‰`**），勘误 **`152`** 篇（**`13.335‰`**）；全时段撤稿 `46 / 13,022`（`3.532‰`）；`retraction_watch.sqlite` 全时段 **`45`** 篇、2018–2026 **`35`** 篇（**`3.070‰`**）。

| 统计检验项目 | 组 A | 组 B | OR | RR | 双侧 Fisher `p` | 结论 |
|---|---|---|---:|---:|---:|---|
| GDPH (C99 1/20) vs SYSMH (C58 6/46) Prospective Open-Excel L1 | 1/20 (5.00%) | 6/46 (13.04%) | 0.3509 | 0.3833× | `0.6656` | 无显著差异 / 边缘趋势 |
| GDPH (C99 1/20) vs Other 3 Guangzhou Flagships Combined (11/112) | 1/20 (5.00%) | 11/112 (9.82%) | 0.4833 | 0.5091× | `0.6919` | 无显著差异 / 边缘趋势 |
| Nanjing Drum Tower Hosp (C69 6/20) vs GDPH (C99 1/20) Prospective L1 | 6/20 (30.00%) | 1/20 (5.00%) | 8.1429 | 6.0× | `0.0915` | 无显著差异 / 边缘趋势 |
| Nanjing Drum Tower Hosp (C69 6/20) vs Guangzhou Flagship Quartet Pooled (12/132) | 6/20 (30.00%) | 12/132 (9.09%) | 4.2857 | 3.3× | `0.0162` | **显著 (`p < 0.05`)** |
| PubMed 2018-2026 Retraction Rate: Drum Tower (47/13,045) vs GDPH (38/11,399) | 47/13045 (0.36%) | 38/11399 (0.33%) | 1.0811 | 1.0808× | `0.7450` | 无显著差异 / 边缘趋势 |
| RW SQLite 2018-2026 Retraction Rate: Drum Tower (40/13,045) vs GDPH (35/11,399) | 40/13045 (0.31%) | 35/11399 (0.31%) | 0.9986 | 0.9987× | `1.0000` | 无显著差异 / 边缘趋势 |

---

## 四、全部 7 篇新增核验命中（3 篇 L1 + 4 篇 L2）逐格法证档案

### 1. `PMID 41611679` / `PMC12957315` — **L1** | `Source Data Excel`（Nature Communications, 2026）
- **DOI**：`10.1038/s41467-026-68813-6` | **归属池**：`C99_B1_Qinghua_Zhou` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：一作 `Zhenhuan Luo` / 末作 `Qinghua Zhou` | 目标 PI：`Qinghua Zhou (周庆华)`（`Last & Corresponding Author (co-lead Qin-Li Wan)`）
- **机构**：Jinan University (College of Life Science and Technology / Shantou Central Hosp)
- **涉事载体与元数据**：`zip_Source_data_file.xlsx (unpacked from .zip)`（`core.xml`: `creator='ZhenHuan Luo', modBy='ZhenHuan Luo', mod=2026-01-06T15:00:01Z`；公式核验：`70 LIVE Excel fabrication formulas (=AH81+6..=AH100+6 in Fig. 4; =AH76+6..=AH135+6 in Fig. 5) + 30 pasted +6.000 + 60/60 cross-assay clone`）
- **违规类别**：**Live '=AH+6' Fabrication Formulas + Constant-Offset + Cross-Assay Clone (ROS == mitoGFP)**
- **精确坐标**：`Fig. 4 :: Fig. 4g (Exp.1 AI6:AI35 [alkb-1D247A] == AH6:AH35 [N2] + 6.000 [30/30 pasted]; AI81:AI100 = live '=AH81+6'..'='AH100+6' [20 live formulas!]); Fig. 5 :: Fig. 5f (Exp.2 AI76:AI135 = live '=AH76+6'..'='AH135+6' [50 live formulas!] & AH76:AH105 == Fig.4g AH6:AH35 [30/30 clone]); Fig. 4a bottom (ROS male Exp.2 H40:I69) == Fig. 4i (ges-1p::mitoGFP male Exp.1 AM6:AN35) [60/60 3-dec exact]`
- **法证核验结论**：殿堂级活体公式造假铁证（周庆华末位通讯、万钦黎并列倒二作者，与C69种子PMID 35140229同一常数平移手法、从.zip解压获证）：zip_Source_data_file.xlsx中竟直接遗留70个活体`=AH...+6`造假公式（Fig. 4 AI81:AI100共20个 + Fig. 5f AI76:AI135共50个），直接将野生型数值加6生成alkb-1D247A突变体数据；另Fig. 4g Exp.1（AI6:AI35）30/30条3位小数为粘贴态+6.000；且Fig. 4a bottom（雄虫ROS水平Exp.2，H40:I69）与Fig. 4i（雄虫ges-1p::mitoGFP Exp.1，AM6:AN35）跨两项完全不同实验60/60个3位小数逐位克隆。

### 2. `PMID 41748637` / `PMC13062005` — **L1** | `Source Data Excel`（Nature Communications, 2026）
- **DOI**：`10.1038/s41467-026-70153-4` | **归属池**：`C99_B2_Ji_Li` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：一作 `Guo Li` / 末作 `Ji Li` | 目标 PI：`Ji Li (李吉)`（`Last & Corresponding Author (modBy co-corr 邓智利)`）
- **机构**：Dept of Dermatology, Xiangya Hospital, Central South University
- **涉事载体与元数据**：`esm_41467_2026_70153_MOESM24_ESM.xlsx`（`core.xml`: `creator='Dzl', modBy='邓智利', mod=2026-02-10T02:28:24Z`；公式核验：`0 formulas (<f>=0) in fabricated D4 midpoint cells; Two-way ANOVA & t-test (p<0.0001) run directly on fabricated D4 values`）
- **违规类别**：**Contiguous-Batch Exact Arithmetic-Midpoint D4=(D2+D6)/2 Fabrication (Leaving .xxx5 4th Decimals)**
- **精确坐标**：`Fig.S15b (R3=D2, R4=D4, R5=D6) & Fig.S15c (R2=D2, R3=D4, R4=D6): ALL 14 consecutive NB follicles (Cols 28..41, e.g. C28: (0.79+1.709)/2=1.2495, C32: (0.77+1.913)/2=1.3415, C38: (0.852+2.019)/2=1.4355) + ALL 7 consecutive B follicles (Cols 59..65, e.g. C65: (0.438+0.96)/2=0.699) = 21/69 exact D4==(D2+D6)/2 (p<1e-63, <f>=0)`
- **法证核验结论**：李吉末位通讯第2篇未撤稿Nature Communications L1，手法与C69种子PMID 39179539（16/16精确中点）高度一致！MOESM24::Fig.S15b与Fig.S15c（最后修改者为并列通讯邓智利，<f>=0）中，两整批连续毛囊——NB组第28–41列连续14根与B组第59–65列连续7根（合计21/69）——的D4值全部精确等于(D2+D6)/2，暴露出仪器3位小数精度下不可能出现的4位小数半千分位`.xxx5`（如1.2495, 1.3415, 1.1805, 1.1125, 1.4355, 1.1145；其余真实测量列均为3位小数，P<10⁻⁶³），且该批虚构D4值直接用于文中双向方差分析与t检验（p<0.0001）。

### 3. `PMID 41261096` / `PMC12630831` — **L1** | `Source Data Excel`（Nature Communications, 2025）
- **DOI**：`10.1038/s41467-025-65328-4` | **归属池**：`C99_B3b_GDPH_Ring3` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：一作 `Hanbin Zhang` / 末作 `Zhenguo Chen` | 目标 PI：`Zhenguo Chen (陈振国) [GDPH Ring-3]`（`Last & Corresponding Author (modBy chenzhenguo1124@hotmail.com)`）
- **机构**：Dept of Anesthesiology, Guangdong Provincial People's Hospital (Guangdong Academy of Medical Sciences) / SMU Cell Biology
- **涉事载体与元数据**：`zip_Source_data_.xlsx (unpacked from .zip)`（`core.xml`: `creator='makee', modBy='chenzhenguo1124@hotmail.com', mod=2025-10-03T13:52:14Z`；公式核验：`0 data formulas (<f>=0) on all 3 fabricated panels (only Mean±SD summary cells use =ROUND(AVERAGE(...)))`）
- **违规类别**：**Triple L1: Cross-Assay Exact Constant-Multiplier Scaling (25/25 DDX4 == TUNEL/15.62) + Cross-Gene qPCR Ct Franken-Cloning (Gabarap11 11/12) + 6-Decimal -1.000000 Edits**
- **精确坐标**：`Supplementary Fig.9 b (A3:Y3, Relative intensity of DDX4 per tubule, 25 mice x 5 groups) == Supplementary Fig.9 d (A3:Y3, TUNEL-positive cells 10^3/mm2) / 15.62000000 [25/25 exact to 16 decimals, <f>=0]; Supplementary Fig.14 a (figS14 Ct: Row 32 Gabarap11 copies 7/12 exact + 2/12 exact -1.00 from Row 30 Atg4d & 2/12 exact from Row 28 Atg4b = 11/12 Franken-pasted); fig2 l (Testicular T: Month 8 Ctrl 1.79749/1.789678 -> Month 10 Ctrl 0.79749/0.789678 exact -1.000000; Month 6 cKO 0.468138/0.98135 -> Month 8 cKO 0.468138/0.78135)`
- **法证核验结论**：广东省人民医院Ring-3唯一L1命中即三重铁证（从.zip解压获证，core.xml最终编辑者为末位通讯作者chenzhenguo1124@hotmail.com，<f>=0）：(1) Supplementary Fig.9 b（DDX4生殖细胞免疫荧光强度）全部5组共25/25只小鼠数值在16位浮点精度上逐格精确等于Supplementary Fig.9 d（TUNEL凋亡阳性细胞数，10³/mm²）除以15.62000000，跨两项完全不同检测指标等比造假；(2) Supplementary Fig.14 a（qPCR Ct）中Gabarap11（第32行）12个值有11个直接拼贴/篡改自Atg4d（7/12原样复制 + 2/12精确减1.00）与Atg4b（2/12原样复制）；(3) fig2 l中第8月Ctrl睾酮（1.79749, 1.789678）精确减1.000000保留6位尾数生成第10月Ctrl（0.79749, 0.789678），且第6/8月cKO亦现原样复制与-0.20000平移。

### 4. `PMID 33473107` / `PMC7817833` — **L2** | `ICLAC Misidentified Cell Lines`（Nature Communications, 2021）
- **DOI**：`10.1038/s41467-020-20780-2` | **归属池**：`C99_B1_Qinghua_Zhou` | **状态**：Unretracted, 0 Errata (1 editorial CommentIn 33779488)
- **作者与角色**：一作 `Wenjun Wang` / 末作 `Qinghua Zhou` | 目标 PI：`Qinghua Zhou (周庆华)`（`Last & Corresponding Author`）
- **机构**：Jinan University (First Affiliated Hospital / Zhuhai Inst Transl Med)
- **涉事载体与元数据**：`OA Full Text PMC7817833 (Excel Source Data itself CLEAN)`（`core.xml`: `N/A (OA Full Text ICLAC v14 detection)`；公式核验：`N/A (Excel Fig 6i vs S11b verified legitimate shared KU-60019 baseline)`）
- **违规类别**：**ICLAC v14 Table 1 Undisclosed HeLa-Contaminated Cell Line (L02 used 27x as primary liver model)**
- **精确坐标**：`PMC7817833 Results & Figs. 1-6 (L02 cited 27x as 'human liver cell line' with 0 HeLa/misidentification disclosure)`
- **法证核验结论**：ICLAC v14表1未披露HeLa污染细胞系（L2；注：该文Excel数据本身核验干净）：全文27次将已知HeLa污染细胞系L02作为核心“人肝细胞系”用于ENDOG敲除/过表达及彗星实验（Figs 1–6），全文零披露其HeLa污染属性。

### 5. `PMID 34459127` / `PMC8351524` — **L2** | `ICLAC Misidentified Cell Lines`（Clinical and Translational Medicine, 2021）
- **DOI**：`10.1002/ctm2.522` | **归属池**：`C99_A3_Song_Liu` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：一作 `Chao Wang` / 末作 `Wenxian Guan` | 目标 PI：`Song Liu (刘颂)`（`Co-author (#11/12, Drum Tower General Surgery team; Last: Wenxian Guan)`）
- **机构**：Dept of General Surgery, Nanjing Drum Tower Hospital
- **涉事载体与元数据**：`OA Full Text PMC8351524 (No open Excel)`（`core.xml`: `N/A (OA Full Text ICLAC v14 detection)`；公式核验：`N/A`）
- **违规类别**：**ICLAC v14 Table 1 Undisclosed HeLa-Contaminated Cell Line (BGC-823 / BGC823)**
- **精确坐标**：`PMC8351524 Results Fig. S11A-C & Fig. S13A-C (CD36 & APOC2 functional knockdown in BGC-823/BGC823 with 0 HeLa disclosure)`
- **法证核验结论**：ICLAC v14表1未披露HeLa污染细胞系（L2，OA全文检出）：在Fig S11A–C与Fig S13A–C中将已知HeLa污染胃癌细胞系BGC-823（BGC823）用于核心CD36/APOC2敲低迁移侵袭增殖实验，全文未披露其HeLa污染属性。

### 6. `PMID 31534518` / `PMC6735373` — **L2** | `ICLAC Misidentified Cell Lines`（Theranostics, 2019）
- **DOI**：`10.7150/thno.36505` | **归属池**：`C99_A2_Chang_Liu` | **状态**：Unretracted, 0 PubMed/Crossref errata
- **作者与角色**：一作 `Zu-Guo Zheng` / 末作 `Xiaojun Xu` | 目标 PI：`Chang Liu (刘畅)`（`Co-author (CPU collaboration; First: Zu-Guo Zheng, Last: Xiaojun Xu)`）
- **机构**：China Pharmaceutical University (State Key Lab of Natural Medicines)
- **涉事载体与元数据**：`OA Full Text PMC6735373 (No open Excel)`（`core.xml`: `N/A (OA Full Text ICLAC v14 detection)`；公式核验：`N/A`）
- **违规类别**：**ICLAC v14 Table 1 Undisclosed HeLa-Contaminated Cell Line (HL-7702 / HL7702 used 23x as primary hepatocyte model)**
- **精确坐标**：`PMC6735373 Methods & Figs. 2A-C, 5A-B (HL-7702/HL7702 purchased from Keygen Biotech Nanjing, 23 occurrences, 0 HeLa disclosure)`
- **法证核验结论**：ICLAC v14表1未披露HeLa污染细胞系（L2，OA全文检出；注：一作郑祖国亦为C15/C35 206格键盘顺子L1作者）：全文23次将已知HeLa污染细胞系HL-7702（HL7702，购自南京凯基生物）作为核心“人肝细胞”用于HSP90β脂质代谢及SREBP筛选实验（Figs 2, 5），零披露其HeLa污染属性。

### 7. `PMID 42636267` / `PMC13524336` — **L2** | `Omics Repository Lockouts`（PLoS Pathogens, 2026）
- **DOI**：`10.1371/journal.ppat.1014537` | **归属池**：`C99_B3a_Bing_Gu` | **状态**：Unretracted, 0 Errata (publisher VOR update 2026-08-28)
- **作者与角色**：一作 `Xiaoxiao Liu` / 末作 `Bing Gu` | 目标 PI：`Bing Gu (顾兵)`（`Last & Corresponding Author`）
- **机构**：Laboratory Medicine, Guangdong Provincial People's Hospital (GAMS)
- **涉事载体与元数据**：`OA Full Text PMC13524336 (No open Excel)`（`core.xml`: `N/A (Live NCBI BioProject E-utilities verification)`；公式核验：`N/A`）
- **违规类别**：**Unreleased / Non-Existent Sole Declared NCBI BioProject Accession (PRJNA1391018)**
- **精确坐标**：`PMC13524336 Methods RNA-seq: 'raw transcriptomic sequencing data have been deposited in the NCBI Sequence Read Archive (SRA) under BioProject accession number PRJNA1391018' -> live NCBI esearch db=bioproject count=0 (NOT_FOUND as of 2026-12-16, ~4 months post-publication)`
- **法证核验结论**：唯一声明测序库缺失/未公开（L2，OA全文实测核验）：2026年8月发表（距审计约4个月），方法部分声明原始转录组测序数据已存至NCBI BioProject `PRJNA1391018`，但实时查询NCBI BioProject接口返回`count=0`（未公开/不存在），且全文无任何替代公开测序库。

---

## 五、0% FP 门控剔除的 16 篇假阳性候选清单（全部归入 CLEAN）

> *注：NGDC GSA/GSA-Human 页面返回自动化 `SecurityCheck` 拦截页，依规不绕过，不计为缺失；全部 NCBI GEO/BioProject/SRA 均已完成实时在线核验。*

| PMID | 审计池 | 人工逐格/原文核验剔除依据 |
|---|---|---|
| `41520091` | `C99_B3b_GDPH_Ring3` | Fig. 5 Col 15 is benign AVERAGE(Cols 12..14) excluding zeros (not synthetic Rep3 midpoint). |
| `41387412` | `C99_B3b_GDPH_Ring3` | Figure 2c rows 5-6 are two Enrichr GO terms both with 2/9 overlap (hypergeometric P/OR mathematically identical). |
| `42091869` | `C99_B3b_GDPH_Ring3` | Fig 5i C11 = C10 / 0.286689 mm^2 = C10 * 3.4881003 (explicit unit conversion from PCNA+ cells/field to cells/mm^2). |
| `42533107` | `C99_B3b_GDPH_Ring3` | Hidden sheets 'ST5 Suspicious Loci' & 'TEMP PRS Bias' are benign GWAS LocusZoom QC & PRS draft tables with valid formulas. |
| `40537528` | `C99_B3b_GDPH_Ring3` | Shared row 2 in 1C/2H is X (nm^2) grid; HEp-2 mention occurs solely inside a 1974 Reference citation title. |
| `41513853` | `C99_B3b_GDPH_Ring3` | BLI sensorgrams (ED Fig 9i vs Fig 6f) equal rows are 0.0 baseline / dissociation decay tails. |
| `40016451` | `C99_B3b_GDPH_Ring3` | Fig 3a/3d & ExFig 1b/c/e/f share clinical patient cohort survival column; Excel comments are benign clinical pathology notes. |
| `33473107` | `C99_B1_Qinghua_Zhou` | Excel Fig 6i vs Fig S11b legitimately plot the same KU-60019 ATM-inhibitor experiment (Excel CLEAN; paper flagged separately as ICLAC L02 L2). |
| `37277441` | `C99_B1_Qinghua_Zhou` | Fig 5F C6+C7=2.0 is benign n=2 pair-mean control normalization. |
| `40113759` | `C99_B1_Qinghua_Zhou` | Fig 5b & Fig 5e share identical UMAP1/UMAP2 cell coordinates colored by Cluster vs GSH abundance. |
| `34433808` | `C99_B2_Ji_Li` | Fig 7m & Fig 7o legitimately share the same Scram tumor control cohorts (AL, IF, IF+T+D). |
| `37402769` | `C99_B2_Ji_Li` | Figure 4d legitimately shares the same empty-Vector negative control across LRRC4, SH3PXD2A, and SLC26A8. |
| `41559085` | `C99_B3a_Bing_Gu` | Supp Fig 23 midpoints are symmetric 95% CI (auc, ci_lower, ci_upper); Supp Fig 21d/22d ROC share n=121 cohort steps (k/121). |
| `41034497` | `C99_A1_Jun_Xie` | Fig 2c vs ED Fig 2f delta=-100.0 is % change vs % remaining; Table4a/4b conserved off-target scores. |
| `37580320` | `C99_A3_Song_Liu` | Supp Fig 5 CD56 == CD56dim whenever CD56bright == 0 (mathematical identity). |
| `40934008` | `C99_A2_Chang_Liu` | Methods 2.5 cites unreleased Submission ID PRJNA1050802, but official Data Availability Statement supplies live working PRJNA1314776 + GSE272409 -> logged as minor DAS mismatch note, NOT L2. |
