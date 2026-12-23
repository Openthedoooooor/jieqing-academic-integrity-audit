**简体中文 | [English](geo_sra_hunt_report_en.md)**

# 国家自然科学基金生命科学部与医学科学部杰青/青A论文 GEO/SRA 原始测序与表达矩阵实战取证报告

- **审查日期**：`2026-12-15`
- **审查执行节点**：R2 服务器（`/home/auditor/10T3/paper_audit/cohort_geo_hunt/`，Python 3.13 + `sratoolkit 3.2.1` + `sourmash 4.9.4` + `scipy` + `openpyxl`）
- **基因型升级评估（R1 `NGSCheckMate`）**：未触发（Wave-2 共 961 对 SRR 两两比对最大 `sourmash` 包含度仅 `0.301`，无 `> 0.50` 疑似复制/混样测序库，无需浪费 R1 算力）
- **目标基金队列**：NSFC 生命科学部杰青/青A（`31525*`–`32525*`，2015–2025）与医学科学部杰青/青A（`81925*`–`82525*`，2019–2025）

---

## 一、核心发现与执行摘要（零造假、零误报实测结论）

| 审查维度 | 实测覆盖规模 | L1 实锤造假 | L2 重大数据失信/违规 | L3 规范与表格瑕疵 | 深度核验排除假阳性 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1. 论文与登录号全库挖掘** | 严格 8 位杰青号论文 **3,159 篇**；关联组学论文 **341 篇**；去重登录号 **989 个**（`469 GSE` / `469 PRJNA` / `21 CRA` / `20 PRJCA` / `6 SRP` / `4 PRJEB`） | — | — | — | — |
| **2. 公开库可达性与超期封锁核查** | 实时核查 **240 个 GEO `GSE`** + **113 个未关联 PMC 独占 `PRJNA/SRP/PRJEB`**（合计 **353 个** 实时库记录） | **0** | **9 个登录号（涉及 8 篇杰青论文）** | 0 | 15 例（Genome Assembly / elink 复核 / XML 表格拼接） |
| **3. Wave-1 补充表达矩阵深度取证** | 下载并逐项体检 **60 份真实 GEO 表达矩阵**（覆盖 **60 个独立 GSE**，含 **8 份 `.xlsx`**） | **0** | 0 | **6 份矩阵**（5 份 Excel 日期基因损坏 + 1 份原始计数文件名误标） | 6 份矩阵（DESeq2 rlog 收缩、同样本 FPKM/TPM 并列、基因组坐标列、良性 `-LOG10` 公式） |
| **4. Wave-2 原始 SRA FASTQ 抽样指纹取证** | 抽样 **9 个杰青 BioProject** 共 **50 个 SRR Run**（各 50,000 reads = **250 万条原始读段**，含 961 对全两两 `sourmash k=31` 比对） | **0** | 0 | 0 | 1 对心肌组织线粒体高丰度自然重合 |

> **总体评估**：在本次实测的 **60 份真实 GEO 表达矩阵** 与 **50 个 SRA 原始测序 Run（250 万条 reads）** 中，**未检出 L1 级表达矩阵随机造假（`=RAND()`、均匀抖动克隆 `kurtosis < -0.85`、跨处理组列复制）或原始 FASTQ 伪造/跨研究复用**，说明抽检的杰青课题组在**已公开的测序数据本体**层面整体真实度较高。然而，在**数据可获得性合规（L2）**与**生物信息表格处理规范（L3）**方面发现了 **9 起经多库交叉实锤的 L2 数据长期私有封锁/404 失联/空壳 BioProject 违规（涉及 8 篇生命科学部与医学部杰青论文，包含 *PNAS*、*Advanced Science*、*Plant Physiology*、*Bone Research*、*FASEB J*、*BMC Genomics*）**，以及 **6 起 L3 Excel 日期基因损坏/命名误标缺陷**。

---

## 二、L2 级实锤发现：超期私有封锁、404 失联与零数据空壳 BioProject（9 个登录号 / 8 篇杰青论文）

所有 L2 案均满足以下严苛门槛：① 论文在正文 Data Availability 或官方 PubMed DataBankList 中明确宣称原始测序数据存储于该登录号；② 论文已正式发表 **> 6 个月**（基准日 `2026-12-15`，实际超期 **6.9–26.4 个月**）；③ 经 R2 实时核查 **NCBI GEO SOFT、NCBI `esearch`/`elink` 六库（BioProject / SRA / BioSample / Assembly / Nucleotide / GDS）及 ENA Portal/XML API** 多重交叉验证，并人工排除 Umbrella 伞状项目、GenBank 基因组组装项目及 XML 拼接伪影。

| # | 违规类型 | 登录号 | 杰青批准号（学部） | 末位作者/通讯 | 期刊（发表日期 / 距今月数） | PMID / DOI | 实时取证核心证据 |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 🔴 GEO 超期私有封锁 | [GSE256427](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE256427) | `32025031` (生命) | Shuai Zhang | *Plant Physiol* (2024-Dec-23 / **23.7 mo**) | [39331521](https://pubmed.ncbi.nlm.nih.gov/39331521/) [DOI](https://doi.org/10.1093/plphys/kiae517) | 论文已于 2024-Dec-23 正式发表（距 2026-12-15 已逾 23.7 个月），且 PubMed 官方 DataBankList 明确登记 GSE256427；实时查询 NCBI GEO 官方 SOFT 接口显示该数据集仍处于 PRIVATE（私有封锁）状态，预定解禁日期被推迟至 Feb 17, 2028。 |
| 2 | 🔴 GEO 超期私有封锁 | [GSE236190](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE236190) | `31525024` (生命) | Qinghui Ai | *FASEB J* (2024-Nov-30 / **24.5 mo**) | [39570029](https://pubmed.ncbi.nlm.nih.gov/39570029/) [DOI](https://doi.org/10.1096/fj.202401279RR) | 论文已于 2024-Nov-30 正式发表（距 2026-12-15 已逾 24.5 个月），且 PubMed 官方 DataBankList 明确登记 GSE236190；实时查询 NCBI GEO 官方 SOFT 接口显示该数据集仍处于 PRIVATE（私有封锁）状态，预定解禁日期被推迟至 May 15, 2027。 |
| 3 | 🔴 BioProject 全库 404/未公开 | [PRJNA1193680](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1193680) | `32125034` (生命) | Aide Wang | *Plant Physiol* (2024-Dec-23 / **23.7 mo**) | [39607735](https://pubmed.ncbi.nlm.nih.gov/39607735/) [DOI](https://doi.org/10.1093/plphys/kiae635) | 论文发表于 2024-Dec-23（距今 23.7 个月），在 pubmed_databank:BioProject 明确宣称原始测序数据存储于 PRJNA1193680；经 R2 实时交叉核验 NCBI BioProject/SRA/BioSample/Assembly/Nucleotide/GDS 六库全返回 0 条记录，且 ENA 官方 API 返回 HTTP 404（从未公开或登录号错误/失效）。 |
| 4 | 🔴 BioProject 全库 404/未公开 | [PRJNA1231219](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1231219) | `82125023` (医学) | Hui Xie | *Bone Res* (2026-May-20 / **6.9 mo**) | [42161908](https://pubmed.ncbi.nlm.nih.gov/42161908/) [DOI](https://doi.org/10.1038/s41413-026-00541-5) | 论文发表于 2026-May-20（距今 6.9 个月），在 pubmed_databank:BioProject 明确宣称原始测序数据存储于 PRJNA1231219；经 R2 实时交叉核验 NCBI BioProject/SRA/BioSample/Assembly/Nucleotide/GDS 六库全返回 0 条记录，且 ENA 官方 API 返回 HTTP 404（从未公开或登录号错误/失效）。 |
| 5 | 🟠 BioProject 零数据空壳 | [PRJNA1019695](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1019695) | `32325045` (生命) | Qingmei Guan | *Adv Sci (Weinh)* (2025-Jul-25 / **16.7 mo**) | [40278790](https://pubmed.ncbi.nlm.nih.gov/40278790/) [DOI](https://doi.org/10.1002/advs.202504405) | 论文发表于 2025-Jul-25（距今 16.7 个月），在正文 Data Availability 明确登记 PRJNA1019695；NCBI BioProject 存在空壳元数据（标题："Malus domestica cultivar:GL-3 Transcriptome or Gene expression"，数据类型：Transcriptome or Gene expression，注册日期：2023/09/21 00:00，非 Umbrella 伞状项目），但经 NCBI esearch/elink 六库及 ENA 核查，其下属 SRA=0、BioSample=0、Assembly=0、Nucleotide=0、GDS=0 |
| 6 | 🟠 BioProject 零数据空壳 | [PRJNA1019696](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1019696) | `32325045` (生命) | Qingmei Guan | *Adv Sci (Weinh)* (2025-Jul-25 / **16.7 mo**) | [40278790](https://pubmed.ncbi.nlm.nih.gov/40278790/) [DOI](https://doi.org/10.1002/advs.202504405) | 论文发表于 2025-Jul-25（距今 16.7 个月），在正文 Data Availability 明确登记 PRJNA1019696；NCBI BioProject 存在空壳元数据（标题："MdDSK2 MdMTA MeRIP"，数据类型：Other，注册日期：2023/09/21 00:00，非 Umbrella 伞状项目），但经 NCBI esearch/elink 六库及 ENA 核查，其下属 SRA=0、BioSample=0、Assembly=0、Nucleotide=0、GDS=0 |
| 7 | 🟠 BioProject 零数据空壳 | [PRJNA827447](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA827447) | `32225042` (生命) | Jun-Bo Luan | *Proc Natl Acad Sci U S A* (2025-Jun-17 / **17.9 mo**) | [40504144](https://pubmed.ncbi.nlm.nih.gov/40504144/) [DOI](https://doi.org/10.1073/pnas.2427053122) | 论文发表于 2025-Jun-17（距今 17.9 个月），在正文 Data Availability 明确登记 PRJNA827447；NCBI BioProject 存在空壳元数据（标题："Role of small RNAs in whitefly-Hamiltonella  interactions"，数据类型：Raw sequence reads，注册日期：2022/04/16 00:00，非 Umbrella 伞状项目），但经 NCBI esearch/elink 六库及 ENA 核查，其下属 SRA=0、BioSample=0、Assembly=0、Nucleotide=0、GDS=0（同文配对的 mRNA BioProject PRJNA827505 已有 6 个公开 SRA Run，而 piRNA 项目 PRJNA827447 始终为空壳）。 |
| 8 | 🔴 BioProject 全库 404/未公开 | [PRJNA1232059](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1232059) | `32325025` (生命) | Haitao Wu | *Adv Sci (Weinh)* (2025-Aug-31 / **15.5 mo**) | [40448601](https://pubmed.ncbi.nlm.nih.gov/40448601/) [DOI](https://doi.org/10.1002/advs.202504200) | 论文发表于 2025-Aug-31（距今 15.5 个月），在 pmc_data_availability 明确宣称原始测序数据存储于 PRJNA1232059；经 R2 实时交叉核验 NCBI BioProject/SRA/BioSample/Assembly/Nucleotide/GDS 六库全返回 0 条记录，且 ENA 官方 API 返回 HTTP 404（从未公开或登录号错误/失效）。 |
| 9 | 🟠 BioProject 零数据空壳 | [PRJNA824204](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA824204) | `32225049` (生命) | Peng Xu | *BMC Genomics* (2024-Oct-02 / **26.4 mo**) | [39358679](https://pubmed.ncbi.nlm.nih.gov/39358679/) [DOI](https://doi.org/10.1186/s12864-024-10838-6) | 论文发表于 2024-Oct-02（距今 26.4 个月），在正文 Data Availability 明确登记 PRJNA824204；NCBI BioProject 存在空壳元数据（标题："Bulk transcriptomes of common carp during embryogenesis and under thermal stress"，数据类型：Raw sequence reads，注册日期：2022/04/06 00:00，非 Umbrella 伞状项目），但经 NCBI esearch/elink 六库及 ENA 核查，其下属 SRA=0、BioSample=0、Assembly=0、Nucleotide=0、GDS=0（同文配对的 PRJNA823855 仅有 1 个公开 SRA Run，而注册为鲤鱼转录组的 PRJNA824204 始终为空壳）。 |

### 重点 L2 案例核查摘录
1. **GEO 超期私有封锁（长达 24 个月仍锁至 2027–2028 年）**：
   - **`GSE256427`**（PMID `39331521`，*Plant Physiology*，2024-12-23，NSFC `32025031`）：论文已发表近 2 年，GEO 官方实时状态仍为 `Private`，预定公开日被延至 **`Feb 17, 2028`**（发表后 38 个月）。
   - **`GSE236190`**（PMID `39570029`，*FASEB J*，2024-11-30，NSFC `31525024`）：论文已发表 24.5 个月，GEO 官方实时状态仍为 `Private`，预定公开日为 **`May 15, 2027`**。
2. **全库 404 / 从未释出的 BioProject（3 例）**：
   - **`PRJNA1193680`**（PMID `39607735`，*Plant Physiology*，2024-12-23，NSFC `32125034`）、**`PRJNA1232059`**（PMID `40448601`，*Advanced Science*，2025-08-31，NSFC `32325025`，正文声明存储 RNA-seq/ISO-seq/RIP-seq 原始数据）、**`PRJNA1231219`**（PMID `42161908`，*Bone Research*，2026-05-20，NSFC `82125023`），三者在 NCBI BioProject、SRA、BioSample、Assembly、Nucleotide、GDS 全部返回 `0` 且 ENA 返回 `HTTP 404`。
3. **仅注册空壳标题、零实际测序数据的 BioProject（4 例 / 3 篇论文）**：
   - **`PRJNA1019695` & `PRJNA1019696`**（PMID `40278790`，*Advanced Science*，2025-07-25，NSFC `32325045`）：NCBI 仅可见 2023-09-21 注册的两个空壳元数据（标题与论文苹果冷胁迫 `MdDSK2`/`MdMTA` RNA-seq 与 MeRIP-seq 完全吻合），但发表 16.7 个月后其下属 SRA/BioSample 仍全为 `0`。
   - **`PRJNA827447`**（PMID `40504144`，*PNAS*，2025-06-17，NSFC `32225042`）：同文 mRNA 项目 `PRJNA827505` 已正常公开 6 个 SRA Run，但宣称存放白粉虱 piRNA 原始测序数据的 `PRJNA827447`（2022-04-16 注册）至今仍为 `0` 条 SRA Run。
   - **`PRJNA824204`**（PMID `39358679`，*BMC Genomics*，2024-10-02，NSFC `32225049`）：NCBI 元数据标题为鲤鱼热胁迫转录组（`Raw sequence reads`），发表 26.4 个月后仍为 `0` 条 SRA Run / `0` 组装（配对 `PRJNA823855` 仅含 1 个 Run）。

---

## 三、Wave-1：60 份真实 GEO 补充表达矩阵深度取证结果

### 3.1 矩阵覆盖概览与五大法医检验通过情况
- **样本规模**：下载并完整审计 **60 份**真实 GEO 补充表达矩阵（分别隶属 **60 个独立杰青 GSE**，单文件严格限速且 `≤ 50 MB`；包含 **8 份 `.xlsx`** 与 **52 份 `.txt.gz`/`.csv.gz`/`.tsv.gz`/`.tab.gz`**）。
- **数值量纲分布**：连续 FPKM/TPM/估测计数 `33` 份、原始整数计数 `24` 份、Log/Z-score 标准化 `3` 份。
- **检验 A（Excel 残留公式与 RNG 造假检测）**：8 份 `.xlsx` 全量解析底层 `xl/worksheets/sheet*.xml`，检出 **0 个 `=RAND()` / `=RANDBETWEEN()` / 硬编码偏移公式**（仅 `GSE281154` 含 252 个良性 `-LOG10(I2)` 火山图转换公式）。
- **检验 B（跨条件完全/近乎完全复制列检测）**：初筛 3 份矩阵的 `r > 0.9998` 列对经逐列与原始 SRA 复核后 **全部确认为良性**（0 例跨生物学条件复制）。
- **检验 C（Copy + 均匀随机抖动克隆 & RNA-seq 均值-方差物理法则违背）**：在全部 60 份矩阵的所有高相关样本对中，**0 例触发箱型均匀分布（`kurtosis < -0.85` 且 >98% 基因锁死在窄窗口）或违背泊松/负二项均值-方差物理规律**。
- **检验 D（原始计数非整数检查 & Excel 日期损坏基因名）**：发现 **5 份矩阵存在 Excel 自动日期转换损坏基因名（L3，检出率 8.3%）**，以及 **1 份 `raw-counts` 文件名实为 TPM 矩阵（L3）**。
- **检验 E（人类临床样本生物性别核查 `XIST` vs Y 染色体基因）**：本次 60 份矩阵中含 `Homo sapiens` 数据集 `16` 份，主要为体外细胞系（如 HepG2、A549、Huh7、HCAEC、U87/胶质瘤细胞系等）或未在 GEO GSM 元数据标注患者 `sex/gender` 字段，具备临床性别标注可供交叉校验的矩阵数为 `0`（诚实报告，无性别错配检出）。

### 3.2 L3 级实证发现：Excel 日期基因名损坏与文件误标（6 份矩阵）

| # | GSE 登录号 | 矩阵文件名 | 缺陷类型 | 杰青号 / 末位作者 | 期刊（年份）/ PMID | 实测详情 |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [GSE241079](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241079) | `GSE241079_FPKM_anno.txt.gz` | Excel 日期基因损坏（24 个） | `82225005` / Junjie Xiao | *EMBO Rep* (2026) / [41526719](https://pubmed.ncbi.nlm.nih.gov/41526719/) | GEO 补充表达矩阵 GSE241079_FPKM_anno.txt.gz（16716 基因 × 12 样本）检出 24 个被 Microsoft Excel 自动转换为日期格式的基因名（如 1-Mar, 2-Mar, 11-Mar, 3-Mar, 5-Mar, 6-Mar，原应为 MARCH/SEPT 家族基因），证实该表达矩阵在提交前曾直接经 Excel 打开保存而未做文本保护 |
| 2 | [GSE244429](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE244429) | `GSE244429_BMP910_EC_count.txt.gz` | Excel 日期基因损坏（27 个） | `82225009` / Li Tang | *Elife* (2024) / [39453386](https://pubmed.ncbi.nlm.nih.gov/39453386/) | GEO 补充表达矩阵 GSE244429_BMP910_EC_count.txt.gz（48820 基因 × 6 样本）检出 27 个被 Microsoft Excel 自动转换为日期格式的基因名（如 2-Sep, 2-Mar, 10-Sep, 9-Mar, 8-Sep, 4-Sep，原应为 MARCH/SEPT 家族基因），证实该表达矩阵在提交前曾直接经 Excel 打开保存而未做文本保护 |
| 3 | [GSE262508](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE262508) | `GSE262508_TPM.csv.gz` | Excel 日期基因损坏（26 个） | `31925009` / Hongjie Yao | *Cell Prolif* (2025) / [39682078](https://pubmed.ncbi.nlm.nih.gov/39682078/) | GEO 补充表达矩阵 GSE262508_TPM.csv.gz（24597 基因 × 9 样本）检出 26 个被 Microsoft Excel 自动转换为日期格式的基因名（如 1-Mar, 2-Mar, 10-Mar, 11-Mar, 3-Mar, 4-Mar，原应为 MARCH/SEPT 家族基因），证实该表达矩阵在提交前曾直接经 Excel 打开保存而未做文本保护 |
| 4 | [GSE263864](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE263864) | `GSE263864_raw-counts.txt.gz` | Raw-Count 命名误标（实为 TPM） | `82125014` / Shidou Zhao | *Cell Commun Signal* (2025) / [40122822](https://pubmed.ncbi.nlm.nih.gov/40122822/) | 文件名为 GSE263864_raw-counts.txt.gz（宣称 raw-counts），但实际 98.33% 非零值为小数；人工核查表头确认其真实列为 ['Aged TPM', 'Aged_sec TPM', 'Young TPM', 'A/Y', 'AS/A']（实为 TPM 标准化表达值及比值），属良性文件命名误标（非计数造假），但缺少原始整数计数矩阵。 |
| 5 | [GSE271163](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE271163) | `GSE271163_normalized_read_count.csv.gz` | Excel 日期基因损坏（26 个） | `32225012` / Wu Guangming | *FEBS Open Bio* (2025) / [39737574](https://pubmed.ncbi.nlm.nih.gov/39737574/) | GEO 补充表达矩阵 GSE271163_normalized_read_count.csv.gz（56424 基因 × 21 样本）检出 26 个被 Microsoft Excel 自动转换为日期格式的基因名（如 1-Mar, 2-Mar, 10-Mar, 11-Mar, 3-Mar, 4-Mar，原应为 MARCH/SEPT 家族基因），证实该表达矩阵在提交前曾直接经 Excel 打开保存而未做文本保护 |
| 6 | [GSE260684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE260684) | `GSE260684_CON_DFO_FAC.txt.gz` | Excel 日期基因损坏（23 个） | `82225001` / Songmin Ying | *Adv Healthc Mater* (2025) / [39853900](https://pubmed.ncbi.nlm.nih.gov/39853900/) | GEO 补充表达矩阵 GSE260684_CON_DFO_FAC.txt.gz（16645 基因 × 27 样本）检出 23 个被 Microsoft Excel 自动转换为日期格式的基因名（如 8-Sep, 9-Mar, 9-Sep, 6-Sep, 2-Mar, 1-Sep，原应为 MARCH/SEPT 家族基因），证实该表达矩阵在提交前曾直接经 Excel 打开保存而未做文本保护；且其 GEO 样本元数据 GSM8122362–8122364 存在 Excel 拖拽递增填充失误（treatment 字段被误填为 IL33 → IL34 → IL35）。 |

---

## 四、Wave-2：原始 SRA FASTQ 抽样指纹与 `sourmash` 全量查重（9 个杰青项目 / 50 个 SRR Run）

在 R2 服务器上采用 **VDB 缓存隔离的 `sratoolkit 3.2.1` (`fastq-dump -X 50000 -F`)** 联合 **ENA HTTPS 部分流式解压（保留原始 Illumina `@Header`）**，对 **9 个杰青 BioProject**（Wave-2 主队列 8 个项目 44 个 Run + Stage 4c 针对 `GSE313852` 深度复核的 `PRJNA1381679` 6 个 Run）共计 **50 个 SRR Run（250 万条原始 reads）** 完成了单次扫描取证：

- **`sourmash (k=31, scaled=1000)` 全两两查重**：主队列 44 个 Run 共 **946 对**（跨项目 + 项目内）最高最大包含度 `Max Containment = 0.30097`（为同项目 `PRJNA1078324` 内部生物学重复 `SRR28022198` vs `SRR28022201`）；定向复核 `PRJNA1381679` 6 个 Run 共 **15 对**最高包含度 `0.20411`。**全部 961 对严格 `< 0.50`，0 例伪装复制或下采样克隆 FASTQ**。
- **`@Header` 测序仪/流通池/Lane 指纹与重复 Read ID**：全部跨项目流通池冲突数 = **`0`**；跨 Run 重复 Read ID 对数 = **`0`**。
- **合成 RNG FASTQ 特征检测（平坦 Phred 质量 / 25% 均匀 ACGT）**：全部 50 个 Run 均展现真实测序仪碱基偏好（GC 含量 `34.5%–60.6%`，排除 `PRJNA1074098` 中 2 个 8bp 10x Index 文件 `SRR28110444`/`SRR28110445` 后均呈正常 3' 端质量衰减或 NovaSeq 4-bin 质量分布），**合成假 FASTQ = `0` 例**。

| # | BioProject | 关联论文 PMID / 杰青号 | 物种 / 测序策略 | 抽样 Run 数 | 典型测序仪/流通池指纹 | 最高内部/外部 `sourmash` 包含度 | 结论 |
| :-: | :--- | :--- | :--- | :-: | :--- | :-: | :--- |
| 1 | [PRJNA1006367](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1006367) | [41526719](https://pubmed.ncbi.nlm.nih.gov/41526719/) (`82225005`) | Mus musculus / RNA-Seq | 6 / 12 | `A00456:480:HJ2TLDSXY:2` 等 2 个 | 0.2840 | ✅ 真实通过 |
| 2 | [PRJNA1023030](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1023030) | [43114432](https://pubmed.ncbi.nlm.nih.gov/43114432/) (`82225007`) | Homo sapiens / RNA-Seq | 6 / 9 | `A00265:984:HLHNTDSX3:4` | 0.2703 | ✅ 真实通过 |
| 3 | [PRJNA1050310](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1050310) | [41526719](https://pubmed.ncbi.nlm.nih.gov/41526719/) (`82225005`) | Mus musculus / RNA-Seq | 6 / 16 | `A00582:415:HJWWMDSXY:3` | 0.2840 | ✅ 真实通过 |
| 4 | [PRJNA1072960](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1072960) | [41832971](https://pubmed.ncbi.nlm.nih.gov/41832971/) (`32425022`) | Mus musculus / ATAC-seq, Hi-C, OTHER, RNA-Seq | 6 / 21 | `A01403:153:HFTJMDSX5:3` 等 4 个 | < 0.05 | ✅ 真实通过 |
| 5 | [PRJNA1074098](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1074098) | [42191895](https://pubmed.ncbi.nlm.nih.gov/42191895/) (`82025002`) | Mus musculus / RNA-Seq | 6 / 15 | `A00459:24:H7KWJDSXX:1` 等 5 个 | < 0.05 | ✅ 真实通过 |
| 6 | [PRJNA1078318](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1078318) | [41728947](https://pubmed.ncbi.nlm.nih.gov/41728947/) (`32225011`) | Homo sapiens / RIP-Seq | 4 / 4 | `E00513:221:HFK7MCCX2:4` | < 0.05 | ✅ 真实通过 |
| 7 | [PRJNA1078324](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1078324) | [41728947](https://pubmed.ncbi.nlm.nih.gov/41728947/) (`32225011`) | Homo sapiens / RNA-Seq | 6 / 18 | `E00511:502:HHGTVCCX2:1` 等 2 个 | 0.3010 | ✅ 真实通过 |
| 8 | [PRJNA1078325](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1078325) | [41728947](https://pubmed.ncbi.nlm.nih.gov/41728947/) (`32225011`) | Homo sapiens / RNA-Seq | 4 / 6 | `E00513:298:HHFKVCCX2:5` | 0.2834 | ✅ 真实通过 |
| 9 | [PRJNA1381679](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1381679) | [42107071](https://pubmed.ncbi.nlm.nih.gov/42107071/) (`82325003`) | Mus musculus / RNA-Seq | 6 / 6 | `A00808:1129:HKKVCDSX5:1` 等 2 个 | 0.2041 | ✅ 真实通过 |

---

## 五、零误报纪律：人工深度核验排除的良性假阳性清单

为严守科研取证底线、杜绝将正常生物信息处理误判为学术不端，以下初筛触发项均已完成底层数据/原始测序复核并正式排除：

1. **GSE313852 / PRJNA1381679 (PMID 42107071, Adv Sci 2026, Grant 82325003)**
   - **初筛触发**：NEAR_DUP_COLS(6)：WT-1/2/3 与 KO-1/2/3 组内两两 r = 0.999958–0.999967
   - **底层复核证据**：1) 矩阵深度体检：min=-1.968、max=18.06、28,965 个全零基因完全一致，且差值分布具强重尾（kurtosis=4.65–457.3，绝非均匀抖动 -1.2），低表达 Q1 方差（0.004）远小于高表达 Q3/Q4（0.068），符合 GEO 元数据声明的 DESeq2 (v1.28.1) rlog() 正则化对数收缩物理特征；2) 原始 SRA 实证：进一步抽样测序库 PRJNA1381679 全部 6 个 Run（SRR36462330–SRR36462335，各 5 万条 reads），均为真实 NovaSeq A00808 下机数据，存在正常 3' 端 Phred 衰减（3.55–4.25），6 样本两两 sourmash 最大包含度仅 0.2041，共享 Read ID 为 0。
   - **最终判定**：`CLEARED_BENIGN（DESeq2 rlog 正常收缩效应，原始测序数据完全真实独立）`
2. **GSE301343 (PMID 41738493) & GSE260684 (PMID 39853900)**
   - **初筛触发**：同矩阵内列对 r = 1.000000（EXACT/NEAR_DUP_COLS）
   - **底层复核证据**：逐列核对表头：`GSE301343` 中完全一致列为 `st_gene_id` 与 `gene_id`（均为 Entrez Gene ID），高相关列为同一样本的 `fpkm_*` vs `tpm_*` 与 `read_count_*` vs `norm_read_count_*`；`GSE260684` 为同一样本 `fpkm_FAC6A` vs `tpm_FAC6A`。
   - **最终判定**：`CLEARED_BENIGN（同一样本不同标准化口径并列展示，跨样本完全正常）`
3. **GSE193282 (PMID 39438470), GSE249865 (PMID 39915446), GSE308694 (PMID 41974704)**
   - **初筛触发**：初筛列对 r = 0.999997–0.999999
   - **底层复核证据**：核查表头为基因组坐标注释列 `gene_start`/`gene_end`（或 `start_position`/`end_position`），升级列过滤器剔除注释列后全部清零。
   - **最终判定**：`CLEARED_BENIGN（基因组起止坐标自然共线性，非样本表达列）`
4. **GSE281154 (PMID 41484221, GSE281154_CD8+_T_cells_Gene_expr_with_pval.xlsx)**
   - **初筛触发**：XLSX 检出 252 个残留 Excel 公式单元格
   - **底层复核证据**：逐条解析 `xl/worksheets/sheet1.xml` `<f>` 标签，全部 252 个公式均为火山图绘图转换 `-LOG10(I2)` 等标准对数公式，含 0 个 `RAND`/`RANDBETWEEN` 或硬编码偏移。
   - **最终判定**：`CLEARED_BENIGN（正常火山图 -log10(p) 公式）`
5. **PRJNA1006367 (SRR25667423) vs PRJNA1050310 (SRR27154011)**
   - **初筛触发**：跨项目 50k reads 抽样共享 3,789 条 150bp 完全一致序列（占比 10.6%）
   - **底层复核证据**：核查两项目样本组织与原始序列：两者均为小鼠心肌组织（IRI 心肌缺血与衰老心肌）NovaSeq 6000 150bp RNA-seq，分属不同流通池（HHVLCDSXY vs HJWWMDSXY），共享 Read ID 为 0，sourmash 最大包含度仅 0.2228；高频共享序列为小鼠高丰度线粒体 rRNA/mRNA 固定酶切起始片段，属同组织高表达转录本自然重合。
   - **最终判定**：`CLEARED_BENIGN（同物种同心肌组织高丰度线粒体/管家转录本自然重合）`
6. **PRJNA1095168 (PMID 39095478), PRJNA786258 (PMID 39806170), SRP39858539 等及 9 个基因组组装 BioProject**
   - **初筛触发**：Stage 4c 单库检索初筛为 0 Run
   - **底层复核证据**：经 Stage 4d/4e 多库核查：`PRJNA1095168` 通过 `elink bioproject_sra` 确有 40 个 SRA Run；`PRJNA786258` 在 ENA XML 公开（HTTP 200）；`SRP39858539` 等 4 例为 PMC JATS XML 表格单元格无空格拼接伪影（实为 6 位有效号 `SRP398585` + 表格数字 `39`）；另有 9 个 `PRJNA`/`PRJEB` 为 GenBank 全基因组组装/核酸库项目（`Assembly`/`Nucleotide` 有公开数据，而非 SRA 项目）。
   - **最终判定**：`CLEARED_BENIGN（多库交叉验证排除假阳性）`

---

## 六、交付文件清单（本地与 R2 同步归档）

- 本地目录：`d:\coding\论文审查\cohorts\geo_sra_hunt\`
  - [verified_findings.json](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/verified_findings.json)：完整结构化实证 JSON 台账
  - [geo_sra_hunt_report.md](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/geo_sra_hunt_report.md)：本 Markdown 中文取证报告
  - [geo_sra_hunt_report.html](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/geo_sra_hunt_report.html)：可视化中文 HTML 审查报告
  - [jieqing_geo_sra_catalog.json](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/jieqing_geo_sra_catalog.json)：989 个杰青论文组学登录号全量索引
- R2 远程归档目录：`/home/auditor/10T3/paper_audit/cohort_geo_hunt/`（含 `matrices/` 60 份原始表达矩阵、`sra/fastq_samples/` 50 份抽样 FASTQ、`sra/sourmash_sigs/` 签名库及 `results/` 全部报告）
