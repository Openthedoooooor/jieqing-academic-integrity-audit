# Cluster C37 学术诚信深度扩展审计报告：华中科技大学同济医学院及生命学院 4 个新曝课题组全量排查

> **生成时间 (UTC)**：2026-12-15T19:25:48Z  |  **严格零重叠原则**：已剔除 Cluster C13 已审计的全部 55 篇论文（`C37` 所有统计分母 100% 为全新未重复审计样本）  |  **严格零假阳性与零株连原则**：全部 4 例新增未撤稿 L1 铁证均经原始 `.xlsx` 单元格及 XML 逐格复核，明确标注每位 PI 的实际作者位次与 `docProps` 文件溯源，并如实记录所有洁净（CLEAN）分母（含**薛宇课题组 16/16 篇 100.0% 洁净**）。

## 一、执行摘要（Executive Summary）

本轮 Cluster C37 针对 Cluster C13 新曝出的 4 个相互独立的华中科技大学课题组（**Lab 1 同济协和医院李秋柏/黄安斌**、**Lab 2 同济病理生理学系刘萍**、**Lab 3 同济基础医学院免疫学系吴宁**、**Lab 4 华中科大生命学院刘笔锋/陈鹏及薛宇**）开展了 2016–2026 年严格去同名的 PubMed 全量建档（共枚举全新非重叠论文 **337 篇**，其中非综述论著 **294 篇**，Retraction Watch 撤稿 **0 篇**，PubMed 已发表勘误论文 **9 篇**）。

通过合法公开渠道（Nature/Springer/BMC ESM、EuropePMC OA `supplementaryFiles`、NCBI GEO）共计新抓取并深度审计了 **26 篇全新论文 / 144 个 `.xlsx` 工作簿**、**7 份 GEO 表达矩阵**及 **45 篇 PMC 全文 XML**（另整理 **268 篇**非开源/无 `.xlsx` 论文至 `need_institutional_pdf.csv`）。

### 核心发现总览（4 个课题组均新捕获 1 篇未撤稿 L1 铁证，总计 4 例新 L1 / 22 篇 CLEAN）

1. **【P0 临床种子全表复核】`PMID: 42722888`（*Nature Medicine* 2026，李秋柏/黄安斌 SLE 一期临床试验）全量跨表核验**：
   - 经逐表比对原始临床表 `MOESM4`（`ST1–ST17`）与全部绘图源数据（`MOESM5/6/8/10`），确认 `ST2-PK`、`ST4-CBC`、`ST5-Ig`、`ST12-Anti-dsDNA`、`ST14-Kidney Biopsies` 均与对应图表数据 **100% 逐格一致**；
   - 异常被精准锁定于 **`MOESM6 :: f Proteinuria`（`Figure 4f` 源数据）**：仅患者 **P1** 与真实医院 CRF（`MOESM4::ST13`）逐格一致，**其余 11/12 名受试者（P2–P12）的 24h 尿蛋白、UPCR、eGFR 均被整十/整百合成等差数列覆盖**，彻底反转 P12 尿蛋白恶化 4.8 倍（`192→925` 改写为 `600→120`）与 P2 eGFR 下降（`50.82→49.04` 改写为 `95→107`）。
2. **【Lab 1 新捕获未撤稿 L1 铁证】`PMID: 41083534`（*Nature Communications* 2025，`DOI: 10.1038/s41467-025-64149-9`）**：
   - 关键体内抑瘤疗效图 **`MOESM4 :: Figure 7F`（`P-pep` 组 9 只荷瘤小鼠）** 中：**连续 4 只小鼠（#6–#9）第 13 天肿瘤体积与第 11 天逐格完全相同至小数点后 4–5 位**（`[59.63949, 138.6646, 184.0364, 136.9662]`，48 小时增长 `0.00000 mm³`），且 **Mouse #4 与 Mouse #6 在第 9、11、17 天三天共享精确 5 位小数体积**（`52.54268`、`59.63949`、`96.64266`）！
   - *署名与溯源说明*：李秋柏为本文第 8/11 作者（协和医院临床合作者），该工作簿由华中科大生命学院 **马聪（Cong Ma）课题组**创建/修改（`creator: '郑翔'`、`lastModifiedBy: '楚琦 刘'`）；Lab 1 另一篇开源论文 `PMID: 40968270`（*Nat Commun* 2025）及 3 份 `GSE262498` GEO 矩阵均为 **CLEAN**。
3. **【Lab 2 新捕获未撤稿 L1 铁证】`PMID: 32314960`（*eLife* 2020，`DOI: 10.7554/eLife.53986`）**：
   - 单通道膜片钳动力学汇总表 **`elife-53986-fig8-data1.xlsx :: Panel_ABC_bar graph`（0 个活体公式，纯粘贴数值）** 存在**四重机器精度常数倍造假，覆盖全部 29/29 个记录神经元（100.0%）**：
     - `wild type`（14/14 细胞）：**`amp1 ≡ 2.600000 × tau1`**（`max_err = 0.000000`）且 **`amp2 ≡ 3.100000 × tau2`**（`max_err = 0.000004`）；
     - `scyl-1(zw99)` 突变体（15/15 细胞）：**`amp1 ≡ 6.000000 × tau1`**（`max_err = 0.000009`）且 **`amp2 ≡ 8.000000 × tau2`**（`max_err = 0.000000`）；
     - 同表 `tau/area` 列遍布明显键盘敲击顺子数字（`0.123, 0.3456, 1.234, 3.456, 4.2345, 6.234, 12.34, 34.56`）及 3 对细胞间完全重复参数。
   - *署名与溯源说明*：刘萍（Ping Liu）为该 UConn 时期论文第 2/4 作者（一作/文件创建者 `Niu,Longgang`，通讯/最后修改者 `Bojun Chen`）；该论文附带的 3 份 `GSE141316` RNA-seq 表达矩阵核查为 **CLEAN**。
4. **【Lab 3 新捕获未撤稿 L1 铁证】`PMID: 34413521`（*Nature Immunology* 2021，`DOI: 10.1038/s41590-021-00996-0`）**：
   - 人体补硒流感疫苗临床队列源数据 **`MOESM19 :: ED_Fig10`（`Fig S10,d`，`CD4+ T cells`）** 中，**全部 57/57 名受试者的 `Day 30` 测量值（Control 29 人 + Se-Met 28 人）与 `Day 0` 100.000% 逐格完全一致**（而同表 `Day 7` 及右侧 `CXCR5+ cells` 三个时间点均互不相同）；
   - **关键核查**：该论文虽已于 2021 年 12 月与 2024 年 9 月发表过 **2 次 Author Correction**（修复引物与流式图重复），但 **`MOESM19` 自 2021-06-21 以来从未修改，`ED Fig. 10d` 57 人纵向时间点整列复制问题至今仍未勘误**！
   - *署名与溯源说明*：吴宁为本文第 34/39 作者，通讯作者为同济医院 **刘争（Zheng Liu）** 与澳大利亚昆士兰大学 **于迪（Di Yu）**（`creator: '邓军'`）；Lab 3 另一篇由吴宁主导的 *Nat Commun* 2023（`PMID: 37925509`）经复核为 **100% CLEAN**。
5. **【Lab 4 新捕获未撤稿 L1 铁证与薛宇洁净对照】`PMID: 42067625`（*Nature Microbiology* 2026，`DOI: 10.1038/s41564-026-02351-1`）**：
   - **`MOESM7 :: Fig. 4e`（*Enterococcus raffinosus* 产 DCA-3S 时间曲线）** 中，**`repeat3` 与 `repeat2` 在全部 6 个时间点（5 个非零 16 位有效数字 IEEE-754 浮点数）逐比特完全一致，甚至连反序排列的时间标签（`0, 24, 12, 6, 3, 1 h`）都原样复制**；另同工作簿 `Fig. 5o-p` 存在 1 个含数值的隐藏 Control 行（Row 14）。
   - *署名与零株连对照*：刘笔锋（Bifeng Liu）为本文第 11/15 作者，通讯作者为华中科大生命学院 **宁康（Kang Ning）** 与 **刘鑫（Xin Liu）**（`lastModifiedBy: '浩博 张'`）；**尤为关键的是，同属 Lab 4 的薛宇（Yu Xue）课题组全部 16 篇新审计论文（101 个 `.xlsx` 工作簿 + 1 份 GEO 矩阵）经人工逐格核查 16/16（100.0%）全部洁净（CLEAN）**（已精准排除果蝇 Cufflinks 重叠基因位点与 LC-MS 同分异构体假阳性），刘笔锋/陈鹏其余 4 篇论文亦全部洁净！

---

## 二、4 个独立课题组分实验室统计总表（严格零重叠、零假阳性）

| 实验室 / 子课题组 | C13 排除种子 | 2016–2026 新枚举 (非综述) | RW 撤稿 / 勘误论文 | 新审论文 (`.xlsx`数) | **核实新 L1 命中** | **核实 CLEAN 分母** | L1 阳性率 (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Lab 1 [P0 Clinical]: Qiubai Li & Anbin Huang (Union Hospital, Tongji Med. Coll., HUST)** | `PMID 42722888 (Nat Med 2026)` | 70 (58) | 0 / 2 | 2 (4) | **1** | 1 | **50.0%** |
| **Lab 2: Ping Liu (Dept. Pathophysiology, Tongji Med. Coll., HUST)** | `PMID 41735301 (Nat Commun 2026)` | 11 (11) | 0 / 0 | 1 (8) | **1** | 0 | **100.0%** |
| **Lab 3: Ning Wu (Dept. Immunology, School of Basic Med., Tongji Med. Coll., HUST)** | `PMID 41781710 (Nat Immunol 2026)` | 18 (15) | 0 / 2 | 2 (17) | **1** | 1 | **50.0%** |
| **Lab 4: Bi-Feng Liu / Peng Chen & Yu Xue (HUST CLST)** | `PMID 42971974 & 39134903` | 238 (210) | 0 / 5 | 21 (115) | **1** | 20 | **4.8%** |
| **  └─ Lab 4A: Bi-Feng Liu / Peng Chen (HUST CLST)** | `PMID 42971974` | — | 0 / 2 | 5 (14) | **1** | 4 | **20.0%** |
| **  └─ Lab 4B: Yu Xue (HUST CLST, NSFC Jieqing)** | `PMID 39134903` | — | 0 / 3 | 16 (101) | **0** | 16 | **0.0%** |
| **TOTAL NEW C37 (Strict Zero-Overlap with C13's 55 Papers)** | `All 55 C13 PMIDs excluded` | 337 (294) | 0 / 9 | 26 (144) | **4** | 22 | **15.4%** |

> **GEO 表达矩阵与全文 `statcheck` 审计结论**：全部 **7 份**公开下载的 GEO 表达矩阵（`GSE262498` × 3、`GSE141316` × 3、`GSE56066` × 1）经 `sequencing_rng_detector.py` 扫描均为 **0 异常（CLEAN）**；45 篇缓存 PMC 全文 XML 经 `statcheck` 扫描为 **0 项严重统计决策错误**。

---

## 三、P0 临床种子 `PMID 42722888`（*Nature Medicine* 2026）全表跨表核验补充

- **一致性通过的临床表（5 组完全一致）**：
  - ✓ `MOESM4::ST2-PK === MOESM8::a PK (100% verbatim match)`
  - ✓ `MOESM4::ST4-CBC === MOESM10::b CBC (100% verbatim match)`
  - ✓ `MOESM4::ST5-Ig === MOESM10::a Immunoglobulins (100% verbatim match)`
  - ✓ `MOESM4::ST12-Autoantibodies === MOESM6::d Anti-dsDNA (100% verbatim match)`
  - ✓ `MOESM4::ST14-Kidney Biopsies === MOESM6::g-i Kidney biopsy (100% verbatim match)`
- **唯一确认被合成等差数列覆盖的临床表**：`MOESM6::f Proteinuria (Figure 4f Source Data, created via openpyxl 2026-06-18, lastModifiedBy 'Jason Xu') vs MOESM4::ST13-Kidney Biomarkers: ONLY Patient P1 matches ST13 verbatim; ALL 11 other patients (P2-P12) are overwritten with synthetic round-integer progressions reversing real clinical deterioration (P12 24h protein: real 192->925 mg/24h vs plotted 600->120; P4 24h protein: real 6585->2524 vs plotted 2800->700; P2 eGFR: real 50.82->49.04 vs plotted 95->107; 9/9 follow-up patients lockstep M6->M9 = -1, M9->M12 = +2/+3).`

---

## 四、全部 4 例全新未撤稿 L1 铁证逐格证据详录

### C37-L1-01｜`PMID: 41083534`（*Nat Commun* 2025，`DOI: 10.1038/s41467-025-64149-9`）— **[L1] Unretracted**
- **论文标题**：Munc13-4 mediates tumor immune evasion by regulating the sorting and secretion of PD-L1 via exosomes.
- **目标 PI 署名角色（严格避免株连）**：Qiubai Li (Author #8/11, Dept. Rheumatology & Immunology, Union Hospital, Tongji Medical College, HUST)
- **第一/通讯作者**：1st: Chuqi Liu (HUST CLST); Corr.: Cong Ma (cong.ma@hust.edu.cn, HUST CLST) & Jun He (GIBH-CAS)
- **命中工作簿与精确单元格**：`41467_2025_64149_MOESM4_ESM.xlsx` → `Figure 7F!P6:S6 == P7:S7 (Day 11 vs Day 13, Mice #6-#9); N5==P5 (Day 9), N6==P6 (Day 11), N9==P9 (Day 17)`
- **造假/异常机制**：**In Vivo Xenograft Tumor Volume Multi-Mouse Cross-Day & Cross-Animal Exact 5-Decimal Duplication**
- **逐格原始证据**：In key in vivo therapeutic efficacy panel Figure 7F ('Tumor volume (mm3)', P-pep group, n=9 mice): (1) ALL 4 consecutive mice #6-#9 on Day 13 (P7:S7) are 100.000% verbatim identical to Day 11 (P6:S6) to 4-5 decimal places ([59.63949, 138.6646, 184.0364, 136.9662] — 0.00000 mm3 growth over 48h, then jumping to [179.8735, 185.0796, 265.3228, 178.2675] on Day 15); (2) Mouse #4 (Col N) and Mouse #6 (Col P) share bit-for-bit identical 5-decimal tumor volumes on THREE separate days: Day 9 (N5=P5=52.54268), Day 11 (N6=P6=59.63949), and Day 17 (N9=P9=96.64266), while differing on Days 13/15/19/21.
- **文件元数据溯源 (`docProps/core.xml`)**：`creator='郑翔'; lastModifiedBy='楚琦 刘'; modified='2025-09-10T08:54:31Z' (0 formulas in Figure 7F)`

### C37-L2-01｜`PMID: 32314960`（*Elife* 2020，`DOI: 10.7554/eLife.53986`）— **[L1] Unretracted**
- **论文标题**：Slo2 potassium channel function depends on RNA editing-regulated expression of a SCYL1 protein.
- **目标 PI 署名角色（严格避免株连）**：Ping Liu (Author #2/4, prior Dept. Neuroscience, Univ. of Connecticut Health Center; later HUST Dept. Pathophysiology)
- **第一/通讯作者**：1st: Long-Gang Niu; 2nd: Ping Liu; 3rd: Zhao-Wen Wang; Corr.: Bojun Chen (UConn Health Center)
- **命中工作簿与精确单元格**：`elife-53986-fig8-data1.xlsx` → `Panel_ABC_bar graph!E4:I17 (wild type, n=14) & V4:Z18 (scyl-1(zw99), n=15)`
- **造假/异常机制**：**Quadruple Exact Machine-Precision Multiplier Synthesis (amp = k * tau across 29/29 Neurons) + Keyboard-Run Decimals**
- **逐格原始证据**：In single-channel bi-exponential dwell-time fit summary 'Panel_ABC_bar graph' (0 live formulas, static values): (1) wild type (n=14/14 cells): amp1 === 2.600000 * tau1 EXACT (max_err=0.000000; e.g. 0.8632->2.24432, 0.7856->2.04256, 0.9562->2.48612) AND amp2 === 3.100000 * tau2 EXACT (max_err=0.000004; e.g. 5.623->17.4313, 4.365->13.5315, 7.326->22.7106); (2) scyl-1(zw99) mutant (n=15/15 cells): amp1 === 6.000000 * tau1 EXACT (max_err=0.000009; e.g. 1.023->6.138, 1.2321->7.3926, 1.352->8.112) AND amp2 === 8.000000 * tau2 EXACT (max_err=0.000000; e.g. 3.756->30.048, 3.689->29.512, 3.762->30.096). (Whereas Conductance=Amplitude/0.03 is benign Ohm's Law, exponential fit amplitude and tau are independent physical parameters!) (3) Pervasive keyboard-typed digits in tau/area columns (0.123, 0.3456, 1.234, 3.456, 4.2345, 6.234, 12.34, 34.56) plus duplicate tau/amp pairs (WT R4==R13 0.8632/2.24432; MUT R7==R9 1.235/7.41; MUT R14==R17 3.862/30.896).
- **文件元数据溯源 (`docProps/core.xml`)**：`creator='Niu,Longgang'; lastModifiedBy='chen'; modified='2020-04-13T17:04:37Z' (0 live formulas)`

### C37-L3-01｜`PMID: 34413521`（*Nat Immunol* 2021，`DOI: 10.1038/s41590-021-00996-0`）— **[L1] Unretracted (2 Prior Author Corrections in 2021 & 2024; ED Fig. 10d STILL UNCORRECTED)**
- **论文标题**：Selenium-GPX4 axis protects follicular helper T cells from ferroptosis.
- **目标 PI 署名角色（严格避免株连）**：Ning Wu (Author #34/39, Dept. of Immunology, School of Basic Medicine, Tongji Medical College, HUST)
- **第一/通讯作者**：1st: Yin Yao (Tongji Hospital HUST), Zhian Chen (UQ); Corr.: Zheng Liu (Tongji Hospital HUST) & Di Yu (UQ)
- **命中工作簿与精确单元格**：`41590_2021_996_MOESM19_ESM.xlsx` → `ED_Fig10!CJ5:CK33 (Fig S10,d CD4+ T cells Day 0) == CN5:CO33 (Day 30)`
- **造假/异常机制**：**57/57 Human Clinical Vaccination Trial Longitudinal Timepoint Verbatim Copy-Paste (Day 0 === Day 30)**
- **逐格原始证据**：In human selenium-supplementation influenza vaccination trial Source Data 'ED_Fig10' (panel Fig S10,d, 'CD4+ T cells'): (1) Day 30 Control (CN5:CN33, n=29 subjects) is 100.000% verbatim identical to Day 0 Control (CJ5:CJ33, n=29: 0.85, 1.04, 0.9, 0.97, 1.02, 0.95, 1.01, ..., 1.16, 1.03, 1.02); (2) Day 30 Se-Met (CO5:CO32, n=28 subjects) is 100.000% verbatim identical to Day 0 Se-Met (CK5:CK32, n=28: 0.78, 0.77, 0.9, 0.85, 0.91, 0.9, 1.15, ..., 1.11, 0.77, 1.02); whereas Day 7 (CL5:CM33) differs and adjacent 'CXCR5+ cells' (CQ5:CV33) in the exact same sheet has completely distinct Day 0, Day 7, and Day 30 values across all 57 subjects. Neither the Dec 2021 Author Correction (10.1038/s41590-021-01063-4) nor the Sep 2024 Author Correction (10.1038/s41590-024-01949-z) fixed MOESM19 (last modified 2021-06-21).
- **文件元数据溯源 (`docProps/core.xml`)**：`creator='邓军'; lastModifiedBy='Administrators'; modified='2021-06-21T09:19:21Z'`

### C37-L4-01｜`PMID: 42067625`（*Nat Microbiol* 2026，`DOI: 10.1038/s41564-026-02351-1`）— **[L1] Unretracted**
- **论文标题**：Sulfated bile acid produced by a human gut commensal alleviates paediatric sepsis in mice.
- **目标 PI 署名角色（严格避免株连）**：Bifeng Liu (Author #11/15, College of Life Science and Technology, HUST)
- **第一/通讯作者**：1st: Xiang Liu, Haobo Zhang (HUST CLST); Corr.: Kang Ning (ningkang@hust.edu.cn) & Xin Liu (xliu@mail.hust.edu.cn, HUST CLST) & Quan-Fei Zhu
- **命中工作簿与精确单元格**：`41564_2026_2351_MOESM7_ESM.xlsx` → `Fig. 4e!C10:D15 (repeat2) == C16:D21 (repeat3); plus hidden Control Row 14 in Fig. 5o-p`
- **造假/异常机制**：**Bit-for-Bit 16-Digit IEEE-754 Float Biological Replicate Duplication (repeat2 === repeat3, incl. Reversed Time Order)**
- **逐格原始证据**：In 'Fig. 4e' ('DCA-3S relative level', Enterococcus raffinosus time course): repeat1 (R4:R9, Time 0,1,3,6,12,24 h) is distinct, whereas repeat3 (R16:R21) is 100.000% bit-for-bit identical to repeat2 (R10:R15) across ALL 6 timepoints to 16 significant digits — even duplicating the identical reversed time order (0, 24, 12, 6, 3, 1 h): [0, 0.0219440071793212, 0.0201901561695027, 0.0311635833977609, 0.0266774433064882, 0.0257226548264049]. Additionally, sheet 'Fig. 5o-p' contains 1 hidden non-empty Control row (Row 14: Shannon=4.3995386, Pielou=0.7433042).
- **文件元数据溯源 (`docProps/core.xml`)**：`creator='HAP'; lastModifiedBy='浩博 张'; modified='2026-03-05T01:34:44Z' (0 formulas)`

### 表 4A：Lab 2 `PMID 32314960`（*eLife* 2020）`elife-53986-fig8-data1.xlsx :: Panel_ABC_bar graph` 四重机器精度乘数摘录

| 组别 / 行号 | `tau1` | `amp1` | **`amp1 / tau1`** | `tau2` | `amp2` | **`amp2 / tau2`** | 键盘顺子示例 (`Closed tau1/2`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| WT R4 (`05_15_0004`) | `0.8632` | `2.24432` | **`2.600000`** | `5.623` | `17.4313` | **`3.100000`** | `0.123` |
| WT R5 (`05_15_0006`) | `0.7856` | `2.04256` | **`2.600000`** | `4.365` | `13.5315` | **`3.100000`** | `0.252` |
| WT R6 (`05_16_0010`) | `0.9562` | `2.48612` | **`2.600000`** | `7.326` | `22.7106` | **`3.100000`** | `0.3456`, `area1=34.56` |
| WT R7 (`05_16_0022`) | `1.0232` | `2.66032` | **`2.600000`** | `5.23596` | `16.23148` | **`3.100000`** | `3.456`, `area1=12.34` |
| WT R8 (`05_16_0028`) | `0.9923` | `2.57998` | **`2.600000`** | `4.2345` | `13.12695` | **`3.100000`** | `tau2=4.2345` |
| `scyl-1` R4 (`05_14_0003`) | `1.023` | `6.138` | **`6.000000`** | `3.756` | `30.048` | **`8.000000`** | `tau2=1.234` |
| `scyl-1` R5 (`05_15_0005`) | `1.2321` | `7.3926` | **`6.000000`** | `3.689` | `29.512` | **`8.000000`** | `tau1=1.2321` |
| `scyl-1` R16 (`05_17_0026`) | `0.96322` | `5.77932` | **`6.000000`** | `4.325` | `34.6` | **`8.000000`** | 全组 15/15 锁定 6.0 / 8.0 |
| `scyl-1` R18 (`05_17_0028`) | `1.352` | `8.112` | **`6.000000`** | `3.762` | `30.096` | **`8.000000`** | 全组 15/15 锁定 6.0 / 8.0 |

---

## 五、全部 26 篇 C37 新审计论文完整名录（含 22 篇 CLEAN 洁净分母）

| 实验室 / 子组 | PMID | 年份 | 期刊 | 目标 PI | 末位作者 | `.xlsx`数 | 审计结论 | 人工复核说明 |
| :--- | :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| `Lab1_QiubaiLi_AnbinHuang` | `40968270` | 2025 | *Nat Commun* | Qiubai Li | Florian Heyd | 3 | CLEAN | CLEAN (CD wavelength spectrum 350–200 nm + 3 GEO GSE262498 rMATS tables CLEAN) |
| `Lab1_QiubaiLi_AnbinHuang` | `41083534` | 2025 | *Nat Commun* | Qiubai Li | Cong Ma | 1 | **L1 (C37-L1-01)** | In Vivo Xenograft Tumor Volume Multi-Mouse Cross-Day & Cross-Animal Exact 5-Decimal Duplication |
| `Lab2_PingLiu` | `32314960` | 2020 | *Elife* | Ping Liu | Bojun Chen | 8 | **L1 (C37-L2-01)** | Quadruple Exact Machine-Precision Multiplier Synthesis (amp = k * tau across 29/29 Neurons) + Keyboard-Run Decimals |
| `Lab3_NingWu` | `34413521` | 2021 | *Nat Immunol* | Ning Wu | Di Yu | 16 | **L1 (C37-L3-01)** | 57/57 Human Clinical Vaccination Trial Longitudinal Timepoint Verbatim Copy-Paste (Day 0 === Day 30) |
| `Lab3_NingWu` | `37925509` | 2023 | *Nat Commun* | Ning Wu | Ning Wu | 1 | CLEAN | CLEAN (Fig. 4b shared TPM vs FSC/SSC scatter; Fig. 2 shared peptide dose axis 0.1..1000 pM) |
| `Lab4B_YuXue` | `26561303` | 2016 | *Mol Genet Genomics* | Yu Xue | Shunping He | 10 | CLEAN | CLEAN (Yu Xue; 0 signals across 10 xlsx) |
| `Lab4B_YuXue` | `27306108` | 2016 | *Sci Rep* | Yu Xue | Jian Ren | 2 | CLEAN | CLEAN (Yu Xue; 0 signals across 2 xlsx) |
| `Lab4B_YuXue` | `27910954` | 2016 | *Sci Rep* | Yu Xue | Yu Xue | 1 | CLEAN | CLEAN (Yu Xue; 0 signals) |
| `Lab4B_YuXue` | `28004786` | 2016 | *Sci Rep* | Yu Xue | Yu Xue | 1 | CLEAN | CLEAN (Yu Xue; 0 signals) |
| `Lab4B_YuXue` | `28512345` | 2017 | *Sci Rep* | Yu Xue | Jianke Li | 10 | CLEAN | CLEAN (Yu Xue; 0 signals across 10 xlsx) |
| `Lab4A_BiFengLiu_PengChen` | `31501430` | 2019 | *Nat Commun* | Bi-Feng Liu; Peng Chen | Bi-Feng Liu | 1 | CLEAN | CLEAN (Bi-Feng Liu/Peng Chen; XPS/XRD/Raman/FT-IR continuous spectroscopy sweeps) |
| `Lab4B_YuXue` | `32472030` | 2020 | *Sci Data* | Yu Xue | Yu Xue | 3 | CLEAN | CLEAN (Yu Xue; dbPSP 2.0 prokaryote phosphorylation database entries) |
| `Lab4B_YuXue` | `32483184` | 2020 | *Nat Commun* | Yu Xue | Luoying Zhang | 9 | CLEAN | CLEAN (Yu Xue; Drosophila Cufflinks overlapping/nested gene loci e.g. Obp8a/CG15368/CG15369) |
| `Lab4B_YuXue` | `33208927` | 2020 | *Nat Biomed Eng* | Yu Xue | Zheng Wang | 1 | CLEAN | CLEAN (Yu Xue; COVID-19 open clinical benchmark table) |
| `Lab4B_YuXue` | `34059679` | 2021 | *Nat Commun* | Yu Xue | Da Jia | 10 | CLEAN | CLEAN (Yu Xue; LC-MS co-eluting constitutional isomers 3,4-DOPAC & Homogentisic acid C8H8O4) |
| `Lab4B_YuXue` | `34315882` | 2021 | *Nat Commun* | Yu Xue | Meng-Qiu Dong | 6 | CLEAN | CLEAN (Yu Xue; C. elegans longevity screen; 1 benign external link to Supplementary Data 2.xlsx) |
| `Lab4B_YuXue` | `36068222` | 2022 | *Nat Commun* | Yu Xue | Pengyu Huang | 8 | CLEAN | CLEAN (Yu Xue; shared HDF+FHH+DMSO vehicle control for Fer1 & Lip1 + GEO GSE56066 CLEAN) |
| `Lab4B_YuXue` | `36289218` | 2022 | *Nat Commun* | Yu Xue | Leng Han | 8 | CLEAN | CLEAN (Yu Xue; large-N TCGA pan-cancer autophagy atlas; random 6-digit substrings within expectation) |
| `Lab4B_YuXue` | `37198164` | 2023 | *Nat Commun* | Yu Xue | Yu Xue | 9 | CLEAN | CLEAN (Yu Xue; verified Data 3a Cufflinks overlapping Drosophila loci fabp/sea, CG14683/pug, CG9279/l(3)76BDr; shared ZT axis) |
| `Lab4A_BiFengLiu_PengChen` | `38499848` | 2024 | *Nat Chem* | Bi-Feng Liu; Peng Chen | Yiwei Li | 8 | CLEAN | CLEAN (Bi-Feng Liu/Peng Chen; Fig. 2c New == Fig. 2d Uncategoried counts; FRAP time axis) |
| `Lab4B_YuXue` | `39749667` | 2024 | *Brief Bioinform* | Yu Xue | Yu Xue | 6 | CLEAN | CLEAN (Yu Xue; GPSD ML benchmark tables) |
| `Lab4A_BiFengLiu_PengChen` | `41507229` | 2026 | *Nat Commun* | Bi-Feng Liu; Peng Chen | Yiwei Li | 1 | CLEAN | CLEAN (Bi-Feng Liu/Peng Chen; WT-ctl replot + FRAP Time axis + Distance X-axis) |
| `Lab4B_YuXue` | `41507521` | 2026 | *Nat Biomed Eng* | Yu Xue | Yu Xue | 2 | CLEAN | CLEAN (Yu Xue; Fig. S5o documented subset of Fig. S5 genes; NC control replot) |
| `Lab4A_BiFengLiu_PengChen` | `42067625` | 2026 | *Nat Microbiol* | Bi-Feng Liu | Kang Ning | 3 | **L1 (C37-L4-01)** | Bit-for-Bit 16-Digit IEEE-754 Float Biological Replicate Duplication (repeat2 === repeat3, incl. Reversed Time Order) |
| `Lab4B_YuXue` | `42552442` | 2026 | *Nat Biomed Eng* | Yu Xue | Da Jia | 15 | CLEAN | CLEAN (Yu Xue; CPTAC cohort metadata counts + large-N AI benchmark table) |
| `Lab4A_BiFengLiu_PengChen` | `42773147` | 2026 | *Nat Commun* | Bi-Feng Liu; Peng Chen | Bi-Feng Liu | 1 | CLEAN | CLEAN (Bi-Feng Liu/Peng Chen; single-EV fluorescence marker ratio table in MCF 7) |

---

## 六、4 个实验室 2016–2026 年历史勘误（Errata）清单（共 9 篇，撤稿 0 篇）

| 实验室 | 原论文 PMID | 年份 | 期刊 | 目标 PI | 勘误记录 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `Lab1_QiubaiLi_AnbinHuang` | `27863383` | 2016 | *Oncotarget* | Qiubai Li | PMID 37737661: Oncotarget. 2023 Sep 22;14:821-823. doi: 10.18632/oncotarget.28236. |
| `Lab1_QiubaiLi_AnbinHuang` | `32838309` | 2020 | *Lancet Rheumatol* | Anbin Huang | PMID 36570415: Lancet Rheumatol. 2021 Jun;3(6):e408. doi: 10.1016/S2665-9913(21)00137-5. |
| `Lab3_NingWu` | `34413521` | 2021 | *Nat Immunol* | Ning Wu | PMID 34608307: Nat Immunol. 2021 Dec;22(12):1599. doi: 10.1038/s41590-021-01063-4.; PMID 39117868: Nat Immunol. 2024 Sep;25(9):1764. doi: 10.1038/s41590-024-01949-z. |
| `Lab3_NingWu` | `37925509` | 2023 | *Nat Commun* | Ning Wu | PMID 38182584: Nat Commun. 2024 Jan 5;15(1):309. doi: 10.1038/s41467-023-44400-x. |
| `Lab4_BiFengLiu_PengChen_YuXue` | `27281120` | 2016 | *Int J Cancer* | Yu Xue | PMID 28542813: Int J Cancer. 2017 Jul 15;141(2):E5. doi: 10.1002/ijc.30640. |
| `Lab4_BiFengLiu_PengChen_YuXue` | `27503607` | 2016 | *Anal Chem* | Bi-Feng Liu | PMID 27723292: Anal Chem. 2016 Nov 1;88(21):10773. doi: 10.1021/acs.analchem.6b03815. |
| `Lab4_BiFengLiu_PengChen_YuXue` | `30952982` | 2019 | *Nat Biomed Eng* | Yu Xue | PMID 30976071: Nat Biomed Eng. 2019 May;3(5):414. doi: 10.1038/s41551-019-0402-7. |
| `Lab4_BiFengLiu_PengChen_YuXue` | `34291435` | 2021 | *Protein Cell* | Yu Xue | PMID 34725788: Protein Cell. 2022 Mar;13(3):227-229. doi: 10.1007/s13238-021-00873-4. |
| `Lab4_BiFengLiu_PengChen_YuXue` | `36907560` | 2023 | *J Hepatol* | Bi-Feng Liu | PMID 42716826: J Hepatol. 2026 Nov;85(5):1056-1057. doi: 10.1016/j.jhep.2026.09.002. |

---

## 七、后续扩展建议与需机构 PDF 权限清单
- 共整理 4 个实验室非开源/无 `.xlsx` 论著 **268 篇**至 `need_institutional_pdf.csv`。
- **新暴露的 HUST 扩展线索（供下阶段评估）**：本轮新增的 4 例 L1 铁证中，有 3 例指向另外 3 个华中科技大学核心课题组——**华中科大生命学院 马聪（Cong Ma，`PMID 41083534`）**、**华中科大生命学院 宁康/刘鑫（Kang Ning / Xin Liu，`PMID 42067625`）** 及 **同济医院 刘争（Zheng Liu，`PMID 34413521`）**，建议在后续轮次作为独立种子核查。