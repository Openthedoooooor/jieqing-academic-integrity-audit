# 集群 C65 专项法证审计报告：复旦大学杨云龙独立组合、山东第一医科大学眼科研究所（谢立信院士/周庆军）及复旦上海医学院独立 Ring-3 基线全量审计

> **审计声明（严格 0% 重叠 / 0 超时 / 0 假阳性 / 完整 CLEAN 分母 / 零连坐）**：本报告在 R2 独立目录 `/home/auditor/10T3/paper_audit/cluster_C65_fudan_shmc_sdfmu_eye/` 完成，预先加载并严格剔除覆盖 C33、C35、C46、C47、C49、C57、C61、C14、C38、C2 及 Agent 20 共 **8,216 篇既审 PMID / 8,218 个 DOI** 与 3 篇显式触发种子（`PMID 39049685, 37993438, 40473608`）。所有 **46 篇 Excel 论文（219 份去重工作簿，258.67 MB，1,273 张工作表，29,052 条 XML 公式，0 超时、0 解析错误）** 与 **127 篇 PMC 全文 XML** 均经 D1–D8 引擎与原始 OOXML 逐格人工核验，剔除全部良性假阳性，诚实披露所有 CLEAN 阴性分母。

---

## 一、三大核心战略结论（打破先入为主的实证大发现）

1. **Hub C65-A（复旦大学基础医学院 `杨云龙` — 严格剥离与曹义海合著的独立论文）：`0 / 4 (0.00%)` L1/L2，`100% CLEAN`（精准零连坐实证！）**
   - 2016–2026 共消歧复旦杨云龙论文 `43` 篇，严格剔除 `23` 篇与曹义海合著论文及 `1` 篇 C38 重叠，形成 **`19` 篇纯独立清洁池**（含 4 篇 Nature `10.1038/`）。
   - 全量审计 **4 篇开放 Excel（11 份工作簿，含 2026 *Nature Communications* `PMID 42449108` 88 张工作表 0 告警！）+ 11 篇 PMC XML + RW 全库**：**0 篇 L1、0 篇 L2、0 篇 XML 异常、0 篇 RW 撤稿**！
   - 实证表明：此前 C33（*Adv Sci* 2024）与 C57（*Nat Commun* 2023，`creator='Takahiro Seki'`）的两项异常均绑定于**曹义海跨国合作轴线**，而杨云龙独立实验室论文全部 CLEAN！

2. **Hub C65-B（山东第一医科大学眼科研究所：谢立信院士 & 周庆军，2018–2026）：历史 `3` 篇同日 RW 撤稿 + 新检出 `2` 篇 Excel L2（`0 / 15` 新 L1，`13 / 15 = 86.7%` CLEAN）**
   - 严格剔除 **`161` 篇北京 301 医院呼吸科同名 `解立新`（Lixin Xie）**及 68 篇其他同名记录与 8 篇跨集群重叠（含 C57 种子 `PMID 40473608`），构建 **`173` 篇纯正山东眼科所非重叠清洁池**。
   - **Retraction Watch 历史实锤**：全库确认 **`3` 篇 *Current Eye Research* 同日撤稿（`2011-12-14`）**，原因均为 `Breach of Policy by Author; Duplication of/in Article; Concerns/Issues about Referencing/Attributions`（`RecordID 3676` `PMID 16109640`、`RecordID 3679` `PMID 21158588` [周庆军与谢立信共著！]、`RecordID 3683` `PMID 19839869`）；2018–2026 池内另检出 **`6` 篇 PubMed 勘误**。
   - **新审计 `15` 篇 Excel（59 份工作簿）+ `85` 篇 XML**：`0 / 15` 新 L1，**`2 / 15 (13.33%)` 新 L2**：
     - **`[C65-B-L2-01]` `PMID 41888595`（*Nature Microbiology* 2026，谢立信 Pos 20/22）**：该文已于 2026-05-05 发勘误（`10.1038/s41564-026-02376-6`）承认 `ED Fig. 2c` 多组时间点图像重复（`14 dpi==21 dpi`、`28 dpi 感染==对照`），但未触及 `MOESM11` 源数据——其中 **`Fig. 4c`（IgM）与 `Fig. 4d`（IgG）两张独立 ELISA 表中，`Control 0hpi` 全部 `5/5` 16 位小数读数均被原样复制进 `Control 7hpi`（共 10/10 格）**，而 14/21/28 hpi 对照均为独立读数！
     - **`[C65-B-L2-02]` `PMID 38971839`（*Stem Cell Res Ther* 2024）**：`MOESM4_ESM.xlsx` 中 `aLSC.DEG` 全部 `721/721` 基因 15 位小数表被整表原样复制到 `qLSC.DEG` 工作表。
     - 其余 **`13 / 15 (86.67%)` Excel 论文与全部 `85 / 85` PMC XML（含 100% 公开组学库、0 ICLAC、0 statcheck）均为 CLEAN**！（含 C57 种子 `PMID 40473608` 累计 L1+L2 = `3/16 = 18.75%`，vs 齐鲁 `0/29` `p = 0.03946`）。

3. **Hub C65-C（复旦大学上海医学院 SHMC / 中山医院 / 华山医院 独立 Ring-3 基线，`27` 个完全独立 Nature 旗下课题组，每课题组仅取 1 篇，0% 挑选偏倚）：震撼检出 **`6 / 27 (22.22%)` 未撤稿 L1 源数据造假 + `1 / 27` Excel L2 + `1` XML ICLAC L2**!!**
   - 与 C14 齐鲁医院独立他室基线（`0 / 29 = 0.00%` L1）形成剧烈统计反差：**`6 / 27 (22.22%)` vs `0 / 29 (0.00%)`，`OR = ∞`，双侧 Fisher `p = 0.009117`（L1+L2 `7 / 27 = 25.93%` vs `0 / 29`，`p = 0.003829`）！**
   - **院系内部分层揭示鲜明差异**：
     - **复旦基础医学院 / 上医肿瘤（SHMC_BasicMedSci）**：**`3 / 7 (42.86%)` L1**（`PMID 39794469` *Nature Aging* 2025 四图跨基因/复孔克隆 + `PMID 43058097` *Nat Commun* 2026 负对照克隆改数 + `PMID 39966610` *Nature Cancer* 2025 跨细胞系 CCK-8 克隆 + 50 因子等差数列伪造，前两篇同属**复旦医学分子病毒学教育部/卫健委/医科院重点实验室**！）
     - **复旦附属中山医院（Zhongshan_Hospital）**：**`3 / 11 (27.27%)` L1** + `1` XML ICLAC L2（`PMID 41844609` *Nat Commun* 2026 双图整块克隆 TGF-β→IL-10 18/18 & DMSO→STK 24/24 + `PMID 39929846` *Nat Commun* 2025 保留 10 位尾数的百亿光子篡改 + `PMID 41022720` *Nat Commun* 2025 跨蛋白 `70/87` 精确 `1.066805×` 缩放克隆 + `13/13` 尾段克隆！）
     - **复旦附属华山医院（Huashan_Hospital）**：**`0 / 9 (0.00%)` L1**，`1 / 9` L2（`PMID 40360527` 跨基因型未披露复用对照小鼠），**`8 / 9 (88.89%)` CLEAN**！（基础医学院+中山 `6/18` vs 华山 `0/9`，`p = 0.07066`）。

---

## 二、三大 Hub 统计汇总与院系分层

| Hub | 非重叠清洁池 | Excel 论文(文件) | 新 L1 (Excel) | 新 L2 (Excel) | Excel CLEAN | Excel L1 率 | PMC XML | XML L2 (ICLAC) | RW 撤稿 | PubMed 勘误 | 需机构 PDF | Fisher p (L1 vs 0/29) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Hub C65-A (杨云龙独立无曹义海)** | 19 | **4 (11)** | **0** | **0** | 4 (100.0%) | **0.00%** | 11 | 0 | 0 | 1 | 15 | `1.000` |
| **Hub C65-B (山东第一医大眼科所)** | 173 | **15 (59)** | **0** | **2** | 13 (86.7%) | **0.00%** | 85 | 0 | **3 (2011)** | 6 | 158 | `1.000` |
| **Hub C65-C (复旦上医 Ring-3 基线)** | 36 | **27 (149)** | **6** | **1** | 20 (74.1%) | **22.22%** | 31 | 1 | 0 | 0 | 9 | **`0.009117`** |
| **Cluster C65 合计（严格非重叠）** | **228** | **46 (219)** | **6** | **3** | **37 (80.4%)** | **13.04%** | **127** | **1** | **3** | **7** | **182** | — |

### Hub C65-C 复旦上医三单位细粒度分解（27 独立课题组，每组 1 篇 Nature 旗下）
| 复旦医学单位 | 审计 Excel 论文 | 确诊 L1 | 确诊 Excel L2 | Excel CLEAN | L1 率 |
|---|---:|---:|---:|---:|---:|
| **SHMC_BasicMedSci（基础医学院/肿瘤）** | 7 | **3** | 0 | 4 (57.1%) | **42.86%** |
| **Zhongshan_Hospital（中山医院）** | 11 | **3** | 0 (+1 XML L2) | 8 (72.7%) | **27.27%** |
| **Huashan_Hospital（华山医院）** | 9 | **0** | 1 | 8 (88.9%) | **0.00%** |

---

## 三、全部 10 项新确诊异常逐案法证档案（6 Excel L1 + 3 Excel L2 + 1 XML L2，0% FP）

### [C65-C-L1-01] L1 · Nature Aging (2025) — `PMID 39794469`
- **标识符**：DOI `10.1038/s43587-024-00795-w` | PMCID `N/A` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`SHMC_BasicMedSci (MOE/NHC/CAMS Key Lab of Medical Molecular Virology & Huashan Hosp)`
- **作者与基金**：一作 `Hao Yang` | 通讯/末位 `Chao Zhao (czhao@fudan.edu.cn; Pos 27/27)` | 基金：`未在 PubMed XML 登记` | `core.xml creator`：`Hao Yang (all 15 workbooks)`
- **勘误状态**：NO
- **定位**：文件 `Source_Data_Fig_7.xlsx; Source_Data_Extended_Data_Fig_8.xlsx; Source_Data_Extended_Data_Fig_9.xlsx` | 单元格：`Fig. 7b!K5:K10==Q5:Q10; ED Fig. 8i!M20:R21 & K26:R27; ED Fig. 9c!B12:Y13` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**4-panel multi-workbook cloning with 8th-decimal trailing-digit fingerprints (Mmp2==Tnf 23/24 mice; p21==p53 6/6 mice; Rep2==Rep3 in pAMPK/AMPK 8/8 & beta1-ADRB 5/6)**
- **逐格原始 XML 核验证据**：0 XML formulas across all 4 affected panels (creator='Hao Yang'): (1) Extended Data Fig. 9c (Mouse Kidney SASP Expression, 24 mice across 4 arms): Mmp2 (R12) vs Tnf (R13) match across 23/24 mice — 21/24 bit-exact to 8-9 sig figs (1.08376807, 0.84644598, 0.82090092, 1.14531253, ..., 1.19994085) + 2/24 differing solely by an 8th decimal digit (0.9904854->0.99048545, 0.5735274->0.57352743); (2) Extended Data Fig. 8i (pAMPK/AMPK, shADRA2B-2/shADRB1-2/shADRB2-2): ALL 8/8 columns of Rep 3 (R27 K:R) duplicated from Rep 2 (R26 K:R) (6/8 8-decimal exact + 2/8 8th-decimal digit: 1.0229685->1.02296856, 0.8172252->0.81722523); (3) Extended Data Fig. 8i (beta1-ADRB): 5/6 columns (M:R) of Rep 3 (R21) duplicated from Rep 2 (R20) (4/6 exact + P: 1.2933923->1.29339238); (4) Fig. 7b (Mouse Kidney): ALL 6/6 mice of p53 (PAGln+Carvedilol, Q5:Q10) are bit-exact 8-decimal copies of p21 (PAGln+Carvedilol, K5:K10 = [1.97187836, 1.80584778, 1.22529325, 1.63698464, 1.9765177, 1.23267926]).

### [C65-C-L1-02] L1 · Nature Communications (2026) — `PMID 43058097`
- **标识符**：DOI `10.1038/s41467-026-78781-6` | PMCID `PMC13785576` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`SHMC_BasicMedSci (MOE/NHC/CAMS Key Lab of Medical Molecular Virology)`
- **作者与基金**：一作 `Yuyi Zhang` | 通讯/末位 `Rong Zhang (rong_zhang@fudan.edu.cn; Pos 18/18)` | 基金：`82572569; 81974305; ZD2021CY001` | `core.xml creator`：`张誉译`
- **勘误状态**：NO
- **定位**：文件 `41467_2026_78781_MOESM10_ESM.xlsx` | 单元格：`Fig5P!E4:G8 (mDDR2-Ecto) -> H4:J8 (hMXRA8-Ecto negative control)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Cross-protein negative-control cloning with surgical decimal-tail-preserving edits (9/15 bit-exact + +18.00 edit + truncated 2nd decimal)**
- **逐格原始 XML 核验证据**：Fig5P (0 XML formulas; Mouse DDR1/DDR2 blockade of BOZOV-GPC VSVpp infection in N2a cells across 5 concentrations 5..0.06 ug/ml): Comparing mDDR2-Ecto (E4:G8) vs hMXRA8-Ecto negative control (H4:J8), 9/15 cells are bit-exact copies — including ALL 3/3 replicates at 1.67 ug/ml ([121.22, 120.01, 105.74]), 2/3 at 0.56 ug/ml (124.87, 117.93), 2/3 at 0.19 ug/ml (109.33, 107.27), and 1/3 at 5 & 0.06 ug/ml (113.86, 102.95) — PLUS R6 Rep 2 edited by exact +18.00 preserving .38 fractional tail (97.38 -> 115.38) AND R8 Rep 3 truncated by dropping the final digit '2' (111.82 -> 111.8), totaling 11/15 copy-derived cells.

### [C65-C-L1-03] L1 · Nature Cancer (2025) — `PMID 39966610`
- **标识符**：DOI `10.1038/s43018-025-00910-9` | PMCID `N/A` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`SHMC_BasicMedSci (Fudan Univ Shanghai Cancer Center / Dept. of Oncology SHMC)`
- **作者与基金**：一作 `Qingguo Li` | 通讯/末位 `Guoxiang Cai (gxcai@fudan.edu.cn; Pos 12/12)` | 基金：`82103154; 8217112384; 82241230; 82341007; T2125002` | `core.xml creator`：`paddling (MOESM8); hello (MOESM15)`
- **勘误状态**：NO
- **定位**：文件 `43018_2025_910_MOESM8_ESM.xlsx; 43018_2025_910_MOESM15_ESM.xlsx` | 单元格：`MOESM8::c. Cell counting of Transwell!B29:G29 -> B51:G51; MOESM15::c!B2:H53 (Extended Data Fig. 5c)` | 受影响区 XML 公式数：**`50`**
- **异常机制**：**Cross-cell-line CCK-8 copy-paste with +0.050 edit (HCT116->SW480 5/6 exact) + 50-cytokine synthetic arithmetic-progression triplicates & paired TTEST vs impossible Wilcoxon claim**
- **逐格原始 XML 核验证据**：(1) MOESM8::c. Cell counting of Transwell (0 XML formulas): HCT116 CCK-8 48H Empty vector (B29:G29 = [0.653, 0.654, 0.667, 0.654, 0.578, 0.606]) copied into SW480 CCK-8 48H Empty vector (B51:G51 = [0.653, 0.654, 0.667, 0.654, 0.628, 0.606]) — 5/6 wells bit-exact + well #5 shifted by exact +0.050 (0.578->0.628); (2) MOESM15::c (Extended Data Fig. 5c, 50 cytokine rows across copGFP-STAT4 & copGFP-NFKB1): Control Rep #1 = exact '1' on ALL 50/50 rows, 16/50 treatment triplicates (E:G) are hand-typed exact arithmetic progressions/midpoints (e.g. [1.24,1.25,1.26], [1.3,1.31,1.32], [0.86,0.85,0.84], [1.62,1.61,1.63], [0.76,0.75,0.74], [0.98,0.96,0.94], [1,0.98,1.02], [0.98,0.97,0.96], [0.9,0.894,0.888], [0.8,0.79,0.78], [0.99,0.98,0.97], [0.91,0.9,0.89], [0.8,0.79,0.81], [0.7,0.69,0.71], [1.35,1.34,1.345], [0.99,0.98,0.985]), Control contains keyboard runs (0.98754, 0.9874) & symmetric pairs ([1,1.07,0.93], [1,1.08,0.92]), AND live formulas =TTEST(B2:D2,E2:G2,2,1) (paired t-test) contradict the caption's mathematically impossible n=3 'unpaired two-sided Wilcoxon test' (min possible P=0.10).

### [C65-C-L1-04] L1 · Nature Communications (2026) — `PMID 41844609`
- **标识符**：DOI `10.1038/s41467-026-69305-3` | PMCID `PMC13144448` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`Zhongshan_Hospital (Zhongshan Hosp & School of Life Sciences / IMIB, Fudan Univ)`
- **作者与基金**：一作 `Yahui Ding` | 通讯/末位 `Steven X Hou (stevenhou@fudan.edu.cn; Pos 13/13)` | 基金：`未在 PubMed XML 登记` | `core.xml creator`：`YH Ding`
- **勘误状态**：NO
- **定位**：文件 `41467_2026_69305_MOESM4_ESM.xlsx` | 单元格：`Fig. 6D-F, I-N!B6:J7 (TGF-beta) -> B18:J19 (IL-10); Suppl.Fig.3 J, K-L, N!B26:E31 (DMSO) -> L26:O31 (STK773477)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Two entire-panel verbatim clones: 18/18 9-decimal TGF-beta values cloned as IL-10 (P<0.0001) + 24/24 DMSO SOAT2 activity integers cloned as STK773477 across all 6 doses**
- **逐格原始 XML 核验证据**：Raw data cells have 0 XML formulas (only summary AVERAGE/STDEV/SQRT cols use formulas): (1) Fig. 6D-F, I-N (PMC caption: 'D, F Secretion levels of TGF-beta and IL-10 in Tregs... n = 13 or 9'): ALL 18/18 9-decimal values of Fig. 6F IL-10 (B18:J19: DMSO=[4.69727548, 3.106065703, ..., 2.963336697], STK773477=[2.45879583, 2.514855927, ..., 2.58212804]) are bit-exact copies of the first 9 replicates of Fig. 6D TGF-beta (B6:J7), driving reported P<0.0001 (while ShScram/ShSoat1 IL-10 right below measures 160-247 vs TGF-beta 0.46-0.98); (2) Suppl.Fig.3 J, K-L, N (PMC text: 'STK incubation had no effect on the enzymatic activity of SOAT2 (Supplementary Fig. 3N)'): ALL 24/24 5-digit integers of STK773477 SOAT2 activity across all 6 concentrations 10^-6 to 10^-1 (L26:O31) are 100% bit-exact copies of DMSO control (B26:E31 = [37346, 40162, 39383, 36909 ... 39239, 37958, 38209, 35018]).

### [C65-C-L1-05] L1 · Nature Communications (2025) — `PMID 39929846`
- **标识符**：DOI `10.1038/s41467-025-56755-4` | PMCID `PMC11811159` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`Zhongshan_Hospital (Dept. of Ultrasound, Zhongshan Hospital, Fudan Univ)`
- **作者与基金**：一作 `Shaoyue Li` | 通讯/末位 `Huixiong Xu (xu.huixiong@zs-hospital.sh.cn; Pos 17/17)` | 基金：`82151318; SHSLCZDZK03502` | `core.xml creator`：`邵跃`
- **勘误状态**：NO
- **定位**：文件 `41467_2025_56755_MOESM4_ESM.xlsx` | 单元格：`Fig. 4!L3:V6 (Fig. 4j IVIS in vivo retention radiance across Days 0-3)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Cross-group verbatim IVIS cloning (6/6 12-digit cells) + 10-digit-tail-preserving billion-photon manual edits (+40B/+20B/+30B/-30B) across Days 2-3**
- **逐格原始 XML 核验证据**：Fig. 4 (Fig. 4j in vivo IVIS fluorescence radiance, raw cells have 0 XML formulas): (1) Day 0 & Day 1 (R3:R4): ALL 6/6 12-digit radiance values of MN-aUCP1 (P3:R4) are bit-exact copies of InJ-MP/aUCP1 (L3:N4 = [359005156900, 311730769900, 232186847100; 199143324600, 172930084100, 172051181300]); (2) Day 2 (R5): ALL 3/3 mice of MN-MP/aUCP1 (T5:V5 = [156680994400, 146123836200, 141038157400]) equal MN-aUCP1 (P5:R5 = [116680994400, 126123836200, 111038157400]) plus exact +40,000,000,000, +20,000,000,000, and +30,000,000,000, preserving ALL 10 trailing digits (6680994400, 6123836200, 1038157400) bit-exact; (3) Day 3 (R6): InJ-MP/aUCP1 M2 (85678920570) -> M3 (55678920570, exact -30B preserving 10 trailing digits 5678920570), AND MN-aUCP1 M1/M2 (79372254700, 88095933000) -> MN-MP/aUCP1 M2/M3 (119372254700, 128095933000, exact +40B/+40B preserving 9 trailing digits).

### [C65-C-L1-06] L1 · Nature Communications (2025) — `PMID 41022720`
- **标识符**：DOI `10.1038/s41467-025-63616-7` | PMCID `PMC12480533` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`Zhongshan_Hospital (Zhongshan Hosp & Inst. for Translational Brain Research, Fudan Univ)`
- **作者与基金**：一作 `Xurui Shen` | 通讯/末位 `Hanting Yang (yanght@fudan.edu.cn; Pos 8/8)` | 基金：`2023M730689; 23216; 32171216; 2022ZD0212600` | `core.xml creator`：`Xurui Shen`
- **勘误状态**：NO
- **定位**：文件 `41467_2025_63616_MOESM4_ESM.xlsx` | 单元格：`Fig.S11b-d,f!S4:S85 -> U4:U83 (SLC30A10 N43H x 1.066805 -> ZnT1 H43N); R97:R109 == S94:S106 (WT == N43H)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Cross-protein 70/87 exact constant-multiplier fabrication (ZnT1 H43N = 1.066805 x SLC30A10 N43H, r=0.99999999999966) + 13/13 WT==N43H verbatim tail clone**
- **逐格原始 XML 核验证据**：Fig.S11b-d,f (Fig.S11d, 0 XML formulas; single-cell fluorescence assays of distinct transporter proteins SLC30A10 vs ZnT1): (1) 70/87 (80.5%) 6-decimal cells of ZnT1 H43N (Col U) equal SLC30A10 N43H (Col S) multiplied by exact constant k = 1.06680498 (r = 0.99999999999966, max residual 8.1e-7): 23 consecutive rows at shift 0 (R4:R26, e.g. 0.831946->0.887525, 1.075348->1.147186, 0.452017->0.482215) + 47 consecutive rows at shift -2 (S39:S85 -> U37:U83, e.g. 0.753112->0.803423, 1.958473->2.089309, 0.833657->0.889349, 1.044038->1.113785), whereas ZnT1 WT / SLC30A10 WT ratios vary randomly (0.63-1.98); (2) ALL 13/13 bottom 6-decimal values of SLC30A10 WT (R97:R109) are bit-exact copies of SLC30A10 N43H (S94:S106 = [0.47568, 2.749642, 1.461543, 1.191599, 3.195089, 3.109685, 1.586054, 0.394876, 0.748412, 1.203845, 0.922243, 0.899669, 1.6746]).

### [C65-C-L2-01] L2 · Nature Communications (2025) — `PMID 40360527`
- **标识符**：DOI `10.1038/s41467-025-59618-0` | PMCID `PMC12075589` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`Huashan_Hospital (Huashan Hosp & School of Life Sciences / IMIB, Fudan Univ)`
- **作者与基金**：一作 `Yixiao Zhuang` | 通讯/末位 `Xingxing Kong (kongxingxing@fudan.edu.cn; Pos 16/16)` | 基金：`未在 PubMed XML 登记` | `core.xml creator`：`puff p`
- **勘误状态**：NO
- **定位**：文件 `41467_2025_59618_MOESM4_ESM.xlsx` | 单元格：`fig 2j!F4:G8 -> fig 7h!B4:C8 (2 mice, 10 cells); fig 2k!F4:H8 -> fig 7i!B4:D8 (3 mice, 15 cells)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Undisclosed partial control-mouse reuse across different mouse genotypes (C57BL/6 shNC in Fig. 2 -> Park7^flox/flox shNC in Fig. 7: 2/5 GTT mice & 3/5 ITT mice)**
- **逐格原始 XML 核验证据**：0 XML formulas; PMC captions specify male C57BL/6 mice (Fig. 2, n=7) vs male Park7^flox/flox mice (Fig. 7, n=5) without disclosing shared controls: (1) GTT (fig 2j shNC -> fig 7h Flox+shNC): 2 complete 5-timepoint mice (10/10 cells) copied verbatim ([5, 10.7, 10.3, 7, 5.7] and [3.8, 9, 9.8, 7.7, 5.7]); (2) ITT (fig 2k shNC -> fig 7i Flox+shNC): 3 complete 5-timepoint mice (15/15 cells) copied verbatim ([7.5, 4.8, 4, 4, 4.6], [6.9, 6.2, 5.3, 4.5, 4.4], and [8, 4.6, 4.6, 3.8, 4.2]). Conservatively tiered L2 (undisclosed cross-experiment/cross-genotype partial control reuse).

### [C65-C-XML-L2-01] L2 · Signal Transduction and Targeted Therapy (2025) — `PMID 40685403`
- **标识符**：DOI `10.1038/s41392-025-02308-6` | PMCID `PMC12277428` | Hub：`Hub_C65C_Fudan_SHMC_Indep_Baseline` | 单位：`Zhongshan_Hospital (School of Basic Med Sci & Liver Cancer Inst., Zhongshan Hosp)`
- **作者与基金**：一作 `Jie Qin` | 通讯/末位 `Chunmin Liang (cmliang@fudan.edu.cn; Pos 20/20)` | 基金：`31471147; 31971111; 32270886; 82090053; U24A20729` | `core.xml creator`：`N/A (XML)`
- **勘误状态**：NO
- **定位**：文件 `Hub_C65C_Fudan_SHMC_Indep_Baseline_PMID40685403_PMC12277428.xml` | 单元格：`Results / HCC cell-line panel (SMMC7721 + LO2)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Dual ICLAC Misidentified Cell Lines (SMMC-7721 & LO2 — both HeLa contamination)**
- **逐格原始 XML 核验证据**：Uses BOTH SMMC7721 (mislabeled human HCC line) AND LO2 (mislabeled normal human hepatocyte line) — both confirmed by the ICLAC Register to be HeLa-contaminated misidentified cell lines — to profile CCR7 chemokine receptor expression across HCC vs normal liver.

### [C65-B-L2-01] L2 · Nature Microbiology (2026) — `PMID 41888595`
- **标识符**：DOI `10.1038/s41564-026-02266-x` | PMCID `N/A` | Hub：`Hub_C65B_SDFMU_Eye_Xie_Zhou` | 单位：`N/A (Eye Institute of SDFMU / Qingdao)`
- **作者与基金**：一作 `Shuang Liu` | 通讯/末位 `Qingli Zhang (YSFRI); Lixin Xie (Pos 20/22 senior)` | 基金：`32073016; 31672695; 82371058; CARS-48` | `core.xml creator`：`86131 (MOESM11)`
- **勘误状态**：YES (2026-05-05 Author Correction 10.1038/s41564-026-02376-6 for ED Fig. 2c duplicated images; MOESM11 Source Data untouched)
- **定位**：文件 `41564_2026_2266_MOESM11_ESM.xlsx` | 单元格：`Fig. 4c Source Data file!B3:B7==B8:B12 (IgM); Fig. 4d Source Data file!B3:B7==B8:B12 (IgG)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Unacknowledged Control 0hpi == Control 7hpi 16-decimal duplication across BOTH IgM & IgG ELISA panels (10/10 cells) on paper already corrected for ED Fig. 2c timepoint image duplication**
- **逐格原始 XML 核验证据**：Raw ELISA cells have 0 formulas (summary cols compute =AVERAGE(B8:B12)/=STDEVP(B8:B12)): In BOTH Fig. 4c (CMNV-specific IgM) and Fig. 4d (CMNV-specific IgG), ALL 5/5 16-decimal Control 0hpi values (B3:B7) are copied bit-exact into Control 7hpi (B8:B12) (IgM: [1.926882839231211, 1.70426111454006, 1.5554173714823987, 1.9524537335609267, 2.793963955505412]; IgG: [2.193176203676483, 2.0379653900202706, 1.939139834928179, 2.358709778045253, 2.4155003537546476]), whereas 14hpi, 21hpi, and 28hpi Controls have distinct measurements. Notably, this paper's 2026-05-05 Author Correction (10.1038/s41564-026-02376-6) already corrected duplicated timepoint images in ED Fig. 2c (14 dpi==21 dpi & 28 dpi CMNV==Control) without addressing MOESM11. Conservatively tiered L2.

### [C65-B-L2-02] L2 · Stem Cell Research & Therapy (2024) — `PMID 38971839`
- **标识符**：DOI `10.1186/s13287-024-03816-y` | PMCID `PMC11227725` | Hub：`Hub_C65B_SDFMU_Eye_Xie_Zhou` | 单位：`N/A (Eye Institute of SDFMU / Qingdao)`
- **作者与基金**：一作 `Di Sun` | 通讯/末位 `Shengqian Dou; Qingjun Zhou & Lixin Xie (SDFMU Eye Inst.)` | 基金：`2022KJ186; 202306390; 82070927; 82101092` | `core.xml creator`：``
- **勘误状态**：NO
- **定位**：文件 `13287_2024_3816_MOESM4_ESM.xlsx` | 单元格：`aLSC.DEG!A1:F722 == qLSC.DEG!A1:F722 (all 721 genes duplicated verbatim)` | 受影响区 XML 公式数：**`0`**
- **异常机制**：**Whole-worksheet supplementary DEG table duplication (aLSC.DEG copied 721/721 rows verbatim into qLSC.DEG)**
- **逐格原始 XML 核验证据**：13287_2024_3816_MOESM4_ESM.xlsx (0 XML formulas): the entire 721-gene scRNA-seq differential-expression worksheet aLSC.DEG (Ifitm3=2.64820799441301, Fabp5=2.42163629580917, Krt6a=2.30155209298771, ...) is duplicated verbatim across all 721 rows into the distinct stem-cell subtype worksheet qLSC.DEG. Conservatively tiered L2 (unacknowledged whole-sheet supplementary copy-paste error).

---

## 四、假阳性剔除账本（12,160 条原始告警 -> 0% FP）与 37 篇 Excel CLEAN 清单
1. Hub C65-A PMID 38389841 (Theranostics 2024): Table_S7 D6 chi2=7856.3 reflects miRanda 32-bit->64-bit float export artifacts (-193.070001, -116.799999); Table_S5 exact duplicates are tied GO hypergeometric enrichment rows -> verified CLEAN.
2. Hub C65-B PMID 29715322 (PLoS ONE 2018): D6 & D4 alerts on logMAR visual acuity reflect standard Snellen-to-logMAR conversion (-log10(0.02)=1.6989 vs -log10(0.2)=0.6989) -> verified CLEAN.
3. Hub C65-B PMID 30485371 (PLoS ONE 2018): D6 top3=572 (99.8%) reflects standard 0.25 mm corneal trephine graft diameters (7.75, 8.25, 8.75, 9.25 mm) -> verified CLEAN.
4. Hub C65-B PMID 40762538 & 41060151 (IOVS 2025): approximate KEGG pathway averages & Seurat FindAllMarkers pct.1/pct.2 (0.997-0.999) -> verified CLEAN.
5. Hub C65-C PMID 39107403 (Nat Immunol 2024): Tier-3 exact r=-1.000000 (y=100 - 0.06204*x) is algebraic Tumor Growth Inhibition TGI% = 100*(1 - V/mean_ctrl) -> verified CLEAN.
6. Hub C65-C PMID 39333076 (Nat Commun 2024) & PMID 41176543 (Nat Cancer 2026): D5 exact multipliers (k=0.898807, 0.851326, 0.777741, 0.726655) are clusterProfiler GO qvalue = pi0 * p.adjust; all 6 hidden-row sheets in 41176543 verified via raw sheet XML to have active <autoFilter>; 6/6 Excel comments in 39966610 are benign NCBI taxonomy/Entrez column notes -> rejected as benign.
7. Hub C65-C PMID 42103705 (Nat Commun 2026): Tier-2 offsets (+/-1.0929, +/-1.31148, +/-0.98361) reflect clinical HbA1c 0.1% steps converted to mmol/mol (x10.929) across patient subgroup plots; efig5A repeats the same crossover arm for plotting -> verified CLEAN.
8. Hub C65-C PMID 42399637 (Nat Commun 2026): D7 midpoints in Fig.4D/4E reflect discrete quantized ELISA/ImageJ lattice (integer multiples of step 0.5562) -> verified CLEAN.
9. Hub C65-C PMID 42642385 (Nat Commun 2026): D6 top3=367 reflects OS_time_days/30 (.3333333, .6666667); Tier-2 +/-0.301 is log10(2) 2-fold drug dilution grid; XML ICLAC match 'L02' verified as Sino Biological catalog #L02-35G (GST-LATS2 protein, NOT L-02 cell line!) -> verified CLEAN.
10. Hub C65-C PMID 42830321 (Nat Commun 2026): Figure 1d/1f & Figure S2a/S2b re-stratify the exact same patient TLS cohort by compartment vs clinical response -> verified CLEAN.
11. Hub C65-C PMID 43099015 (Nat Commun 2026): 1,711 hidden rows are Proteome Discoverer standard collapsible peptide sub-rows -> verified CLEAN.
12. Hub C65-C PMID 40473603 (STTT 2025, XML): PRJNA106130 verified as a 1-digit truncation typo of live public BioProject PRJNA1061300 ('Mus musculus feces Raw sequence reads', submitted alongside PRJNA1061240 & PRJNA1061315) -> 0 withheld-omics FPs!

### 经逐表核验确认 Excel CLEAN 的 37 篇非重叠论文
| Hub | 单位 | PMID | 年份 | 期刊 | DOI | 文件数 | 末位作者 |
|---|---|---:|---:|---|---|---:|---|
| Hub_C65A | - | 35951441 | 2022 | The Journal of clinical investig | `10.1172/jci157399` | 3 | Dongmei Zhang |
| Hub_C65A | - | 38389841 | 2024 | Theranostics | `10.7150/thno.92943` | 5 | Chen Zhao |
| Hub_C65A | - | 41444337 | 2025 | Cell death & disease | `10.1038/s41419-025-08347-9` | 1 | Shenglan Gao |
| Hub_C65A | - | 42449108 | 2026 | Nature communications | `10.1038/s41467-026-74639-z` | 2 | Yunlong Yang |
| Hub_C65B | - | 29715322 | 2018 | PloS one | `10.1371/journal.pone.0196741` | 1 | Lixin Xie |
| Hub_C65B | - | 30485371 | 2018 | PloS one | `10.1371/journal.pone.0208163` | 1 | Lixin Xie |
| Hub_C65B | - | 34531764 | 2021 | Frontiers in physiology | `10.3389/fphys.2021.731234` | 4 | Lixin Xie |
| Hub_C65B | - | 35381040 | 2022 | PloS one | `10.1371/journal.pone.0266072` | 1 | Jun Cheng |
| Hub_C65B | - | 35821117 | 2022 | Cell discovery | `10.1038/s41421-022-00397-z` | 6 | Hua Gao |
| Hub_C65B | - | 39312222 | 2024 | Investigative ophthalmology & vi | `10.1167/iovs.65.11.36` | 1 | Xiaolei Wang |
| Hub_C65B | - | 40121310 | 2025 | Communications biology | `10.1038/s42003-025-07903-5` | 1 | Qingjun Zhou |
| Hub_C65B | - | 40762538 | 2025 | Investigative ophthalmology & vi | `10.1167/iovs.66.11.9` | 7 | Lixin Xie |
| Hub_C65B | - | 41060151 | 2025 | Investigative ophthalmology & vi | `10.1167/iovs.66.13.11` | 9 | Lixin Xie |
| Hub_C65B | - | 41533912 | 2026 | Investigative ophthalmology & vi | `10.1167/iovs.67.1.10` | 1 | Xiaolei Wang |
| Hub_C65B | - | 41563016 | 2026 | Investigative ophthalmology & vi | `10.1167/iovs.67.1.45` | 1 | Qingjun Zhou |
| Hub_C65B | - | 42070230 | 2026 | Advanced science (Weinheim, Bade | `10.1002/advs.75464` | 6 | Lixin Xie |
| Hub_C65B | - | 42734304 | 2026 | Investigative ophthalmology & vi | `10.1167/iovs.67.11.25` | 2 | Weiyun Shi |
| Hub_C65C | Huashan_Hospital | 36127333 | 2022 | Cell discovery | `10.1038/s41421-022-00459-2` | 1 | Yao Zhao |
| Hub_C65C | Huashan_Hospital | 37080992 | 2023 | Nature communications | `10.1038/s41467-023-38045-z` | 1 | Jixi Li |
| Hub_C65C | Huashan_Hospital | 38493178 | 2024 | Nature communications | `10.1038/s41467-024-46786-8` | 5 | Guanghua Huang |
| Hub_C65C | Zhongshan_Hospital | 39107403 | 2024 | Nature immunology | `10.1038/s41590-024-01912-y` | 14 | Zhaocai Zhou |
| Hub_C65C | Huashan_Hospital | 39333076 | 2024 | Nature communications | `10.1038/s41467-024-52285-7` | 15 | Chen Ding |
| Hub_C65C | Zhongshan_Hospital | 39551842 | 2024 | Nature communications | `10.1038/s41467-024-54387-8` | 2 | Shao-Lai Zhou |
| Hub_C65C | Huashan_Hospital | 40199880 | 2025 | Nature communications | `10.1038/s41467-025-58535-6` | 3 | Dashi Qi |
| Hub_C65C | Huashan_Hospital | 40866361 | 2025 | Signal transduction and targeted | `10.1038/s41392-025-02367-9` | 1 | Huliang Jia |
| Hub_C65C | Zhongshan_Hospital | 41176543 | 2026 | Nature cancer | `10.1038/s43018-025-01058-2` | 13 | Peng Wang |
| Hub_C65C | SHMC_BasicMedSci | 41249116 | 2025 | Signal transduction and targeted | `10.1038/s41392-025-02472-9` | 6 | Minhong Shen |
| Hub_C65C | Zhongshan_Hospital | 41315351 | 2025 | Nature communications | `10.1038/s41467-025-65757-1` | 12 | Xinhua Lin |
| Hub_C65C | Huashan_Hospital | 41365850 | 2025 | Nature communications | `10.1038/s41467-025-65955-x` | 4 | Hongjie Yu |
| Hub_C65C | Zhongshan_Hospital | 42000726 | 2026 | Nature communications | `10.1038/s41467-026-71981-0` | 2 | Taotao Liu |
| Hub_C65C | Huashan_Hospital | 42103705 | 2026 | Nature communications | `10.1038/s41467-026-72574-7` | 1 | Qinghua Wang |
| Hub_C65C | SHMC_BasicMedSci | 42204170 | 2026 | Nature communications | `10.1038/s41467-026-73577-0` | 3 | Qian Gao |
| Hub_C65C | Zhongshan_Hospital | 42399637 | 2026 | Nature communications | `10.1038/s41467-026-72148-7` | 1 | Dan Meng |
| Hub_C65C | SHMC_BasicMedSci | 42642385 | 2026 | Nature communications | `10.1038/s41467-026-75386-x` | 2 | Zhi-Ming Shao |
| Hub_C65C | Zhongshan_Hospital | 42830321 | 2026 | Nature communications | `10.1038/s41467-026-77267-9` | 2 | Shi Jiao |
| Hub_C65C | SHMC_BasicMedSci | 42897266 | 2026 | Nature cell biology | `10.1038/s41556-026-02100-w` | 20 | Lulu Hu |
| Hub_C65C | Zhongshan_Hospital | 43099015 | 2026 | Nature communications | `10.1038/s41467-026-78898-8` | 4 | Jinzhong Lin |

> 全部 182 篇无开放 Excel 源数据的非重叠论文（Hub C65-A = 15，Hub C65-B = 158，Hub C65-C = 9）已完整登记入 `need_institutional_pdf.csv`。
