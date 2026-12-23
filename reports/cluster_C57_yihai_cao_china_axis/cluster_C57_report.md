# 集群 C57 专项法证审计报告：曹义海（Yihai Cao）跨国合作网络与 Nature 系列全量分层审计（Karolinska / 瓯江实验室 / 齐鲁 / 复旦 / 协和）

> **审计声明（严格 0% 重叠 / 零假阳性 / 分层验证 / 零连坐）**：本报告在 R2 独立目录 `/home/auditor/10T3/paper_audit/cluster_C57_yihai_cao_china_axis/` 完成，严格剔除 C33、C49、C38、C14、C2 全部已审计论文及 5 篇既有触发种子（`PMID 35922508, 42860426, 32709869, 39049685, 36482111`），保证与前期所有集群 **0% 重叠、0% 重复计数**。所有候选告警经 `openpyxl(data_only=False)` 逐格核验与实时 API 复核，剔除全部良性假阳性，完整披露 CLEAN 阴性分母。

---

## 一、执行摘要与核心分层结论

在 2016–2026 年间共检索并严格同名消歧 **139 篇**曹义海（`Yihai Cao`，卡罗林斯卡医学院 / 瓯江实验室 / 中国工程院外籍院士）生物医学论文（剔除 241 篇 `Cao Y` 非曹义海同名记录及 7 篇勘误公告），扣除 13 篇跨集群重叠/种子论文后，形成 **126 篇完全非重叠、未撤稿清洁池**：
- **Stratum A（中国轴线合作，China-Axis）**：**84 篇**（82 篇含中国机构合著者 + 2 篇仅曹义海双聘瓯江实验室；71/84 曹义海为末位或前三资深作者；17 篇 Nature `10.1038/`、18 篇 *PNAS*、6 篇 *Adv Sci*）。合法采集并审计 **7 篇 Excel 源数据（21 份工作簿）+ 55 篇 PMC 全文 XML**。
- **Stratum B（纯欧洲/非中国国际合作，Pure European / Non-China）**：**42 篇**（15/42 资深作者；8 篇 Nature `10.1038/`）。合法采集并审计 **2 篇 Excel 源数据（30 份工作簿，含 *EMBO Mol Med* 2025 29 份完整源数据）+ 26 篇 PMC 全文 XML**。
- **全量引擎零故障**：共扫描 **9 篇独立论文 / 51 份去重工作簿**（含 3 份经 `xlrd` 自动转换的旧版 `.xls`、215 张工作表、193,422 条 XML 公式、1,466 条原始告警，**0 超时、0 解析错误**）以及 **81 篇 PMC XML**。

### 核心发现：异常 100% 集中于中国轴线（Stratum A）与特定子团队，纯欧洲对照组 100% CLEAN
1. **Stratum A（中国轴线）新确诊 2 篇未撤稿 *Nature Communications* L1 源数据造假论文（`2 / 7 = 28.57%`；Nature 旗下子集 `2 / 3 = 66.67%`！）**：
   - **`[C57-A-L1-01]` `PMID 37993438`（*Nature Communications* 2023，`10.1038/s41467-023-43350-8`，未撤稿无勘误；曹义海末位兼共同通讯 Pos 16/16，复旦大学杨云龙共同通讯，一作孙晓婷，共同作者含徐靖 `Xu Jing` & `Takahiro Seki`）**：
     - **`docProps/core.xml creator = 'Takahiro Seki'`**——与 C49 确诊的 *Nature* 2022 主刊 L1（`PMID 35922508`）系**完全同一位工作簿创建者**！
     - **`Fig.6f`（0 条 XML 公式）整块 `Data3 (CA9)` 缺氧免疫荧光面板（16/16 格）系由 `Data2 (cleaved-caspase-3 凋亡)` 互换组别加固定 4 位小数常数平移并手工微调整数位伪造**：
       - `Data2 apoptotic Vehicle (D6:D13)` -> `Data3 CA9 Mirabegron (H6:H13)`：**8/8 格**完全锁定 `.8750` 四位小数尾数（6/8 精确 **`+52.8750`**，仅 R9 手工减 10 为 `+42.8750`、R10 手工加 11 为 `+63.8750`）！
       - `Data2 apoptotic Mirabegron (E6:E13)` -> `Data3 CA9 Vehicle (G6:G13)`：**7/8 格**完全锁定 `.1880` 四位小数尾数（5/8 精确 **`+52.1880`**，仅 R6 为 `+56.1880`、R10 为 `+50.1880`、R13 为 `+58.3880`）！随机巧合概率 `< 10^-48`。
   - **`[C57-A-L1-02]` `PMID 40473608`（*Nature Communications* 2025，`10.1038/s41467-025-60476-z`，未撤稿无勘误；曹义海第 15/17 资深作者，通讯为山东第一医科大学眼科研究所谢立信 & 周庆军，一作 `Mingli Qu`）**：
     - **`Fig.6k`（0 条 XML 公式，Seahorse 线粒体 OCR 12 个连续时间点）**：`AAV-NC` 为 3 孔真实 6 位小数读数（`C, D, E`），而 `AAV-Ucp2` 第 3 复孔 **`H4:H15` 全部 12/12 个连续时间点均为前两孔精确至 8–9 位有效数字的算术中点 `H = (F + G) / 2`（零误差 `0.00000000`）**，且在所有奇数和行留下超出 Seahorse 仪器 6 位精度的第 7 位尾数 `5`（`23.4936425`、`22.3911675`、`25.5704085`、`23.9512255`、`5.7794115`），证实系将 `n = 2` 人工合成第 3 复孔扩增为 `n = 3`！
2. **Stratum A 新增 1 篇 XML 级 L2 异常（ICLAC HeLa 污染误认细胞系）**：
   - **`[C57-A-XML-L2-01]` `PMID 32284997`（*Science Advances* 2020，`10.1126/sciadv.aay6825`，曹义海末位兼共同通讯 Pos 22/22，深圳大学合作）**：Fig. 3A 细胞活力实验使用 ICLAC 登记确认被 HeLa 交叉污染的 **`SMMC-7721`** 细胞系。
3. **Stratum B（纯欧洲/非中国国际合作）100% CLEAN（零连坐实证）**：
   - 审计 2 篇 Excel（含 *EMBO Mol Med* 2025 `PMID 40055574` 共 29 份完整源数据工作簿，通讯为卡罗林斯卡 `Helin Vakifahmetoglu-Norberg`）+ 26 篇 PMC XML：**0 篇 L1、0 篇 L2、0 篇 ICLAC、0 篇失效组学编号**；此外 Stratum A 中由卡罗林斯卡 `Susanne Schlisio` 担任通讯的 *Nature Metabolism* 2022（`PMID 35760869`，11 份工作簿、193,395 条公式）同样 **100% CLEAN**！
4. **Retraction Watch 与公开库核查**：
   - **RW 撤稿历史 = `0`**（全库 74,615 条跨全年代检索卡罗林斯卡 `Cao` 为 0 撤稿）；2016–2026 共检出 **4 篇 PubMed 勘误/编者按**（含 2016 *Cancer Res* 编者按 `PMID 31615812`、2017 *CDD*、2018 *JEM*、2022 *Nat Metab*）。
   - **实时公共组学库核查**：`21/21` GSE、`1/1` PRJNA、`2/2` MetaboLights（`MTBLS`）全部 **100% 公开可访问**；`statcheck` 0 异常。

---

## 二、分层次统计与 Fisher 精确检验

| 分层（Stratum） | 非重叠清洁池 | 曹义海资深/末位 | Nature `10.1038/` | Excel 论文(文件) | 新 L1 (Excel) | Excel CLEAN | L1 率 | PMC XML | XML L2 (ICLAC) | RW 撤稿 | 需机构 PDF | Fisher p (vs 0/29) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Stratum A (China-Axis)** | 84 | 71 | 17 | **7 (21)** | **2** | 5 (71.4%) | **28.57%** | 55 | 1 | 0 | 77 | **`0.03333`** |
| **Stratum B (Pure European)** | 42 | 15 | 8 | **2 (30)** | **0** | 2 (100.0%) | **0.00%** | 26 | 0 | 0 | 40 | `1.000` |
| **C57 合计（严格非重叠 NEW）** | **126** | **86** | **25** | **9 (51)** | **2** | **7 (77.8%)** | **22.22%** | **81** | **1** | **0** | **117** | **`0.05121`** |

### Fisher 精确富集检验汇总
- **C57 Stratum A 新发现 Excel L1（`2 / 7 = 28.57%`） vs 齐鲁独立他室基线（`0 / 29`）**：`OR = ∞`，双侧 **`p = 0.03333`**（统计显著！）
- **C57 Stratum A Nature 旗下新发现 L1（`2 / 3 = 66.67%`） vs `0 / 29`**：`OR = ∞`，双侧 **`p = 0.006048`**（高度显著！）
- **C57 合并新发现 Excel L1（`2 / 9 = 22.22%`） vs `0 / 29`**：`OR = ∞`，双侧 **`p = 0.05121`**
- **Stratum A（`2 / 7`） vs Stratum B（`0 / 2`）组间对比**：`p = 1.000`（Stratum B 开放 Excel 样本量仅 `n = 2`，统计功效有限，诚实披露，不作夸大推断）。
- **跨集群参考（C49 + C57 合并曹义海中国轴线直接逐格审计 Excel 论文，0 重叠，共 12 篇：C49 5 篇 [含 CLEAN `PMID 33547300` 与 `32709869`] + C57 Stratum A 7 篇）**：L1 = **`4 / 12 (33.33%)`**（vs `0 / 29`，双侧 **`p = 0.004888`**），L1+L2 = **`5 / 12 (41.67%)`**（双侧 **`p = 0.001057`**），其中 Nature 旗下子集 L1 = **`4 / 8 (50.00%)`**（双侧 **`p = 0.00106`**），另加 C33 确诊 *Adv Sci* 2024 Omics L1（`PMID 39049685`）。

---

## 三、新确诊 L1 / L2 逐案法证档案（0% 假阳性）

### [C57-A-L1-01] L1 · Nature Communications (2023) — `PMID 37993438`
- **标识符**：DOI `10.1038/s41467-023-43350-8` | PMCID `PMC10665320` | 分层：`Stratum_A_China_Axis`（`A1_China_Coauthor_Collab`）
- **作者与角色**：曹义海 `LAST & CO-CORRESPONDING AUTHOR (Pos 16/16)` | 一作：`Xiaoting Sun` | 通讯：`Yunlong Yang (Fudan Univ); Ping Huang; Minghua Ge; Yihai Cao (Karolinska / Oujiang Lab)`
- **子团队 / 中国合作机构**：`Team_Fudan_YunlongYang; SubTeam_XuJing; SubTeam_TakahiroSeki; SubTeam_Wu_Sun` | `Fudan_Univ; Zhejiang; Oujiang_Wenzhou; Qilu_SDU` | `core.xml creator`：`Takahiro Seki (EXACT SAME creator as Nature 2022 L1 PMID 35922508!)`
- **定位**：文件 `41467_2023_43350_MOESM4_ESM.xlsx` | 位置：`Fig.6f!D6:E13 (Data2 apoptotic cleaved-caspase-3) -> Fig.6f!G6:H13 (Data3 CA9 hypoxia)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**Entire 16/16 CA9 IHC panel fabricated from swapped cleaved-caspase-3 (apoptotic) data via fixed 4-decimal offsets (+52.8750 & +52.1880) + manual integer-digit edits**
- **逐格核验证据**：Fig.6f (0 XML formulas; PMC caption confirms Data2 = cleaved-caspase-3+ apoptotic cells vs Data3 = CA9+ hypoxic area, n=8 fields/group): (1) Data2 apoptotic Vehicle (D6:D13 = [13.9021, 9.9704, 13.3028, 15.36, 15.1654, 17.7451, 12.3446, 18.3694]) -> Data3 CA9 Mirabegron (H6:H13 = [66.7771, 62.8454, 66.1778, 58.235, 79.0404, 70.6201, 65.2196, 71.2444]): ALL 8/8 cells preserve exact 4-decimal fractional offset .8750 (6/8 exact +52.8750, plus R9 +42.8750 [-10 tens-digit edit] and R10 +63.8750 [+11 edit]); (2) Data2 apoptotic Mirabegron (E6:E13 = [19.8967, 13.5669, 10.3737, 13.862, 11.0619, 13.8464, 18.2109, 19.1575]) -> Data3 CA9 Vehicle (G6:G13 = [76.0847, 65.7549, 62.5617, 66.05, 61.2499, 66.0344, 70.3989, 77.5455]): 7/8 cells preserve exact 4-decimal fractional offset .1880 (5/8 exact +52.1880, plus R6 +56.1880 [+4 edit], R10 +50.1880 [-2 edit], R13 +58.3880 [+6.2 edit]). Joint chance probability across 13/16 4-decimal fractional locks < 1e-48.

### [C57-A-L1-02] L1 · Nature Communications (2025) — `PMID 40473608`
- **标识符**：DOI `10.1038/s41467-025-60476-z` | PMCID `PMC12141490` | 分层：`Stratum_A_China_Axis`（`A1_China_Coauthor_Collab`）
- **作者与角色**：曹义海 `SENIOR TOP-3 AUTHOR (Pos 15/17; Corresp: Lixin Xie & Qingjun Zhou)` | 一作：`Mingli Qu` | 通讯：`Lixin Xie; Qingjun Zhou (Eye Institute of Shandong First Medical University, Qingdao, China)`
- **子团队 / 中国合作机构**：`Karolinska_or_Other_Collab (Shandong First Med Univ Eye Institute)` | `Qilu_SDU (Shandong First Med Univ / Qingdao)` | `core.xml creator`：`Administrator`
- **定位**：文件 `41467_2025_60476_MOESM4_ESM.xlsx` | 位置：`Fig.6k!F4:H15 (Seahorse OCR, AAV-Ucp2 replicates 1, 2, and synthetic replicate 3)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**Synthetic 3rd biological replicate manufactured as exact 9-sig-fig midpoint H=(F+G)/2 across all 12/12 Seahorse OCR timepoints (n=2 inflated to n=3)**
- **逐格核验证据**：Fig.6k (0 XML formulas; PMC Fig. 6k,l caption explicitly claims 'n = 3 samples per group. Maximal Res, P = 0.0290, Spare Res, P = 0.0368; unpaired two-sided Student's t test'; Seahorse XF mitochondrial OCR stress test, 12 timepoints 1.59-74.43 min: AAV-NC cols C-E vs AAV-Ucp2 cols F-H): While AAV-NC has 3 independent 6-decimal Seahorse traces, ALL 12/12 consecutive timepoints of AAV-Ucp2 Replicate #3 (H4:H15) equal the EXACT arithmetic midpoint (F+G)/2 to 0.00000000 error (e.g. R4: 23.4936425 = avg(25.424099, 21.563186); R5: 22.3911675 = avg(23.905196, 20.877139); R11: 25.5704085 = avg(24.129763, 27.011054); R12: 23.9512255 = avg(22.958811, 24.94364); R15: 5.7794115 = avg(5.151778, 6.407045)), leaving a telltale 7th decimal digit '5' on every odd-sum row beyond the Seahorse instrument's 6-decimal precision (n = 2 artificially inflated to n = 3).

### [C57-A-XML-L2-01] L2 · Science Advances (2020) — `PMID 32284997`
- **标识符**：DOI `10.1126/sciadv.aay6825` | PMCID `PMC7141822` | 分层：`Stratum_A_China_Axis`（`A1_China_Coauthor_Collab`）
- **作者与角色**：曹义海 `LAST & CO-CORRESPONDING AUTHOR (Pos 22/22)` | 一作：`Shiyou Chen` | 通讯：`Liping Liu; Han Zhang (Shenzhen Univ); Yihai Cao (Karolinska Institutet)`
- **子团队 / 中国合作机构**：`Karolinska_or_Other_Collab (Shenzhen Univ / Guangdong)` | `Guangdong_Jinan (Shenzhen)` | `core.xml creator`：`N/A (XML)`
- **定位**：文件 `Stratum_A_China_Axis_PMID32284997_PMC7141822.xml` | 位置：`Fig. 3A (SMMC-7721 cells)` | 受影响表 XML 公式数：**`0`**
- **异常类别**：**ICLAC Misidentified Cell Line (SMMC-7721 = HeLa contamination)**
- **逐格核验证据**：Uses SMMC-7721 (ICLAC Register confirmed HeLa-contaminated misidentified cell line, historically mislabeled as human hepatocellular carcinoma) in Fig. 3A nanomaterial biosafety/viability assays (n=3 biological samples, Student's t tests).

---

## 四、实验室全组 vs 子团队集中度剖析（含 5 篇已排除既有种子对照）

| 论文 (PMID / 期刊 / 年份) | 来源集群 | 级别 | 分层 | 核心执行者 / 通讯 / `creator` | 造假/异常机制签名 |
|---|---|---|---|---|---|
| `PMID 35922508` (*Nature* 2022) | C49 种子 (已剔除) | **L1** | China-Axis | **`Takahiro Seki` (creator)** / 陈玉国 / 曹义海通讯 | CRC→纤维肉瘤 9/10 复制 + `ED Fig.7a` 57/60 中点翻倍 + `Fig.5a` `df=94` |
| **`PMID 37993438` (*Nat Commun* 2023)** | **C57 新发现** | **L1** | China-Axis | **`Takahiro Seki` (creator)** / 孙晓婷 / 徐靖 / 杨云龙 & 曹义海共通讯 | **`Fig.6f` 16/16 `CA9` 由凋亡数据 `+52.8750`/`+52.1880` 平移伪造** |
| `PMID 42860426` (*STTT* 2026) | C49 种子 (已剔除) | **L1** | China-Axis | **`Xu Jing` 一作** / 陈玉国 & 曹义海共通讯 | 小鼠→人类 16/16 `CA9 IHC` 跨物种复制 + 5 基因 2×2 笛卡尔锁比 |
| `PMID 36482111` (*Nat Metab* 2022) | C49 种子 (已剔除) | **L2** | China-Axis | **`Xu Jing` 一作** / 陈玉国 / 曹义海通讯 | 9/10 工作簿 85 列 RT-qPCR 2×2 笛卡尔锁比扩增样本量 |
| **`PMID 40473608` (*Nat Commun* 2025)** | **C57 新发现** | **L1** | China-Axis | `Mingli Qu` / 曹义海 Pos 15/17 / 山东第一医大周庆军通讯 | **`Fig.6k` 12/12 Seahorse OCR 第 3 复孔精确 9 位中点 `H=(F+G)/2`** |
| `PMID 39049685` (*Adv Sci* 2024) | C33 种子 (已剔除) | **L1** | China-Axis | 复旦杨云龙 / 曹义海 | C33 确诊 Omics L1 |

**法证洞察**：该跨国异常高度集中于 **“卡罗林斯卡核心成员（`Takahiro Seki`、`Xu Jing`）× 中国顶尖临床/转化合作团队（齐鲁医院陈玉国、复旦大学杨云龙）”** 的核心轴线，且在外部山东合作团队（山东第一医大眼科研究所 `PMID 40473608`）中亦复现同类 `H=(F+G)/2` 中点合成手法；而卡罗林斯卡纯欧洲独立主导课题（`PMID 40055574` *EMBO Mol Med* 2025 29 份工作簿、`PMID 35760869` *Nat Metab* 2022 11 份工作簿、`PMID 31242036` *ATVB* 2019）均为 **100% CLEAN**，体现精准归因与零连坐原则。

---

## 五、假阳性剔除账本（1,466 条原始告警 -> 0% FP）与 7 篇 Excel CLEAN 清单
1. PMID 37993438 (Nat Commun 2023) Fig.3a & Fig.S4a D7 midpoint alerts: tumor volumes 0.2205, 0.245, 0.2695 reflect benign 0.1 cm caliper length grid at fixed width W=0.7 cm (0.5*L*W^2 = 0.245*L); Fig.6a R15->R27 (k=0.08439) is benign % of control mean; Fig.2d vs Fig.2e is benign fasting glucose t=0 of ITT -> all rejected as benign; ONLY Fig.6f 16/16 CA9 fabricated via +52.8750/+52.1880 offsets from cleaved-caspase-3 retained as L1.
2. PMID 35760869 (Nat Metab 2022, 11 files, 193,395 formulas, Corresp Susanne Schlisio): Fig. 5l C25:C30==E33:E38 is standard GraphPad Prism duplicate 'Mean Diff.' output in Tukey summary vs test details; Fig. 6b anti-correlation is normal Seahorse oligomycin/FCCP trace -> verified CLEAN.
3. PMID 40055574 (EMBO Mol Med 2025, Stratum B Pure European, 29 workbooks, Corresp Helin Vakifahmetoglu-Norberg): Figure_1A vs Figure_1B share TGFB1 proteomics rows from the same dataset; Figure_5A cols D vs E are correlated protein intensities -> verified CLEAN.
4. PMID 36805487 (Gut 2023): 4 hidden rows [11, 60, 69, 73] verified via raw sheet1.xml to result from an active Excel <autoFilter> on a 76-row clinical table -> verified CLEAN.
5. PMID 31488714 (PNAS 2019, RNA-seq/SILAC), PMID 34035882 (JEV 2021, Proteomics), PMID 35141048 (Mol Ther Nucleic Acids 2022, scRNA-seq markers), PMID 31242036 (ATVB 2019, 0 alerts) -> verified CLEAN.
6. Live GEO re-verification: 3 GSEs (GSE112201, GSE172117, GSE224484) that hit NCBI HTTP 429 burst during initial scan were re-queried with 1.5s spacing and ALL 3 confirmed 100% PUBLIC (21/21 GSE, 1/1 PRJNA, 2/2 MetaboLights PUBLIC -> 0 accession FPs!).

### 经逐表核验确认 Excel CLEAN 的 7 篇非重叠论文
| 分层 | PMID | 年份 | 期刊 | DOI | 文件数 | 一作 | 曹义海角色 |
|---|---:|---:|---|---|---:|---|---|
| Stratum_A | 31488714 | 2019 | Proceedings of the National Academy of Sciences of the United States of America | `10.1073/pnas.1908998116` | 2 | Chentao Ge | senior_top3_author |
| Stratum_A | 34035882 | 2021 | Journal of extracellular vesicles | `10.1002/jev2.12096` | 1 | Maohua Huang | senior_top3_author |
| Stratum_A | 35141048 | 2022 | Molecular therapy. Nucleic acids | `10.1016/j.omtn.2022.01.005` | 4 | Qun Wang | senior_top3_author |
| Stratum_A | 35760869 | 2022 | Nature metabolism | `10.1038/s42255-022-00593-x` | 11 | Shuijie Li | senior_top3_author |
| Stratum_A | 36805487 | 2023 | Gut | `10.1136/gutjnl-2022-327913` | 1 | Xiaobo Li | middle_coauthor |
| Stratum_B | 31242036 | 2019 | Arteriosclerosis, thrombosis, and vascular biology | `10.1161/atvbaha.118.312190` | 1 | Zaheer Ali | senior_top3_author |
| Stratum_B | 40055574 | 2025 | EMBO molecular medicine | `10.1038/s44321-025-00210-w` | 29 | Xun Zhou | middle_coauthor |

> 全部 117 篇无开放 Excel 源数据的非重叠论文（Stratum A = 77，Stratum B = 40）已完整登记入 `need_institutional_pdf.csv`。
