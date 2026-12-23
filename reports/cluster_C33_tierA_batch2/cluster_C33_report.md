# Cluster C33 深度取证审计报告（Tier-A 未触及杰青五实验室批次 2）

> **生成时间**：2026-12-16 03:08 | **计算节点**：R2 服务器 | **复核标准**：100% 原始 OOXML 逐单元格 + 正文 XML 图注 + 勘误/撤稿实时核验（**0% 假阳性**）
> **声明与伦理准则**：本报告严格区分**实验室通讯作者主导论文**与**跨机构合作署名论文**，明示每个实验室的**完整清洁（CLEAN）分母与清洁率**，绝不搞“株连”或有罪推定；全部文件均来自合法公开 OA / Publisher ESM / AWS S3 渠道，付费墙文献仅登记至 `need_institutional_pdf.csv`。

---

## 一、核心审计结论与全局去重计分板

- **覆盖范围**：5 个前期未审计的 Tier-A 国家杰青实验室（2016–2026 年未撤稿研究论文，经 **ORCID + ROR + PubMed 全名双阶段消歧**，严格剔除 C7/C11/C25 已审文献与 159 篇同名异人干扰文献后，保留 **752** 篇精确归属未撤稿论文）。
- **深度机器扫描量**：开放 Source Data / 附表 Excel **116** 篇（精确归属 **444** 个工作簿；含全量原始扫描 538 个工作簿、**7,898,728** 个数值单元格、**150,323** 条原生 `<f>` 公式，**0 超时**）；OA XML 全文 **441** 篇（`statcheck` 决策翻转 **0** 例）；实时组学登录号核验 **220** 个。
- **净新增确认 L1 实锤（0 重复计数 / 0 假阳性）**：共捕获 **9 篇全新未撤稿 L1 论文**（**8 篇 Source Data Excel 实锤 + 1 篇组学锁定实锤**，**0 篇 L2**）：
  - 其中 **3 篇为目标杰青 PI 亲自担任通讯/共同通讯作者的顶刊论文**（*Nature Cell Biology* ×2、*Nature Communications* ×1）：程涛末位通讯 *Nature Cell Biology* 2022（`PMID=35145224`）、高宁共同通讯 *Nature Communications* 2024（`PMID=38291026`）、谢丹共同通讯 *Nature Cell Biology* 2025（`PMID=40913148`）。
  - 另有 **6 篇为合作署名论文**（5 篇 Excel + 1 篇 MetaboLights HTTP 401 锁定），均在证据表中明确标明通讯作者单位与 PI 署名位次。
- **历史 L1 交叉关联（绝不重复计入）**：`PMID=37945893`（2024 *Nature Chemical Biology*，高宁 23/24 共同通讯、山东大学齐鲁医院孙金鹏/于晓团队主导）已由 Agent 20 计入 L1，本批次**记 0 新增**，仅补充记录同一论文中额外发现的 2 种零公式造假机制（`ED_Fig. 1d` 14/16 硬编码均值伪造第三复孔 + `Supp. Fig. 5c` 56波长整列复制与常数倍缩放）。
- **总体开放 Excel 清洁率**：**`107 / 116 (92.24%)`** 开放 Excel 论文经全套取证电池扫描与人工复核为 **CLEAN**（净新增 Excel L1 检出率 **`8 / 116 (6.90%)`**）；麦海强团队开放 Excel 保持 **`13 / 13 (100.00%)` 全清洁**。
- **付费墙缺口队列**：消歧清理后共登记 **`281`** 篇无开放 Excel/PDF 文献至 `need_institutional_pdf.csv`，待机构权限补扫。

---

## 二、五实验室精确分母与清洁率（CLEAN）总表

| 实验室 / PI（杰青资助号） | 所属单位 | 精确未撤稿论文 | 开放Excel论文(PI通讯) | 工作簿数 | OA XML | 净新增L1(Excel: PI通讯/合作) | 新增L1(组学) | 既有L1关联(不计) | Excel清洁数(清洁率) | 付费墙待补 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **程涛 (Tao Cheng)** `30825017` | CAMS & PUMC Institute of Hematology | 256 | 50 (20) | 190 | 156 | **4** (1 / 3) | 1 | 0 | **46/50 (92.00%)** | 84 |
| **高宁 (Ning Gao)** `31725007` | Peking University (SLS / PTCLS) | 91 | 26 (16) | 81 | 46 | **1** (1 / 0) | 0 | 1 | **24/26 (92.31%)** | 35 |
| **刘俊岭 (Junling Liu)** `81525001` | Shanghai Jiao Tong University School of Medicine | 56 | 10 (2) | 58 | 33 | **2** (0 / 2) | 0 | 0 | **8/10 (80.00%)** | 29 |
| **麦海强 (Hai-Qiang Mai)** `81425018` | Sun Yat-sen University Cancer Center (SYSUCC) | 202 | 13 (6) | 35 | 110 | **0** (0 / 0) | 0 | 0 | **13/13 (100.00%)** | 87 |
| **谢丹 (Dan Xie)** `81225018` | Sun Yat-sen University Cancer Center (SYSUCC) | 147 | 17 (9) | 80 | 96 | **1** (1 / 0) | 0 | 0 | **16/17 (94.12%)** | 46 |
| **合计 (Cluster C33)** | **5 所顶尖生命科学/肿瘤/血液机构** | **752** | **116 (53)** | **444** | **441** | **8** (**3** / **5**) | **1** | **1** | **107/116 (92.24%)** | **281** |

> **消歧质控注记**：Phase 3 通过 PubMed EFetch 全作者名（`ForeName` + `ORCID`）逐篇核验，共剔除 `junling_liu` 组 `118` 篇同名异人（含 `23` 篇 `Jun/Jianjun/Jia/Jiayu Liu` 开放 Excel 论文）、`dan_xie` 组 `25` 篇（含 `PMID=33568170` `Dehuan Xie`）、`tao_cheng` 组 `12` 篇（含 `PMID=42809631` `Tianran Cheng`）与 `ning_gao` 组 `4` 篇，确保上述分母 **100% 精确归属目标 PI**。

---

## 三、9 篇净新增未撤稿 L1 实锤逐项取证档案

### C33-L1-01 | 程涛 (Tao Cheng) — *Nature Cell Biology* (2022) | `PMID:35145224`
- **论文标题**：Elucidating minimal residual disease of paediatric B-cell acute lymphoblastic leukaemia by single-cell analysis.
- **DOI / 状态**：`10.1038/s41556-021-00814-7` | UNRETRACTED (EPub 2022-02-10, 0 errata)
- **PI 署名属性**：🔴 **PI 通讯/末位通讯作者** (`last_corr(25/25)`)；通讯作者：Tao Cheng (last/corr, chengtao@ihcams.ac.cn), Jin Gu (Tsinghua), Xiaofan Zhu (CAMS IHC)
- **模态与异常类型**：`Source Data Excel` — **Decimal-Tail-Preserving Manual Integer Edit + Cross-Dose-Series Verbatim Copy**
- **原始文件与精确坐标**：`41556_2021_814_MOESM9_ESM.xlsx` → `ED_Fig_4b!N4:P9,N15:P20,E15:G20 vs ED_Fig_4e!Q4:S9,Q15:S20,B15:D20`
- **原生 OOXML 公式核验**：`0 formulas in all viability data cells (only Col A dose serial formulas)`
- **中文取证综述**：程涛为末位通讯作者的2022年《Nature Cell Biology》Source Data（MOESM9）存在双重铁证：① 保留5–6位小数尾数的整数位手工篡改（14个单元格）：将ED Fig. 4b（EV组）Ara-C杀伤曲线数值复制到ED Fig. 4e时，精准保留全部小数尾数而仅对十位/个位加减整十/整数（REH细胞10–100 nM依次精确+20/+30/+30/+30/+20/+23，如54.64193→84.64193、3.548177→33.54818；RS4;11细胞10–1000 nM精确-10/-20/-16），人为拉高REH对照组存活率以放大P21敲低敏感性差异；② 跨浓度梯度原样粘贴（18个单元格）：将ED Fig. 4b中5倍梯度DNR（0.064–200 nM）的EV组全部18个7位有效数字存活率原封不动粘贴至ED Fig. 4e的4倍高浓度梯度（0.977–1000 nM，高出5–15.6倍）且标签改为P21。
- **英文精确量化证据**：(A) 14/36 Ara-C viability cells in ED_Fig_4e (Q4:S9 RS4;11 EV & Q15:S20 REH P21) preserve exact 5-6 decimal tails from ED_Fig_4b (N4:P9 & N15:P20 EV) while shifting tens/units digits by exact integers: RS4;11 10 nM (-10, 0, -10), 100 nM (-20, -20, -16), 1000 nM (0, -10, 0); REH 1 nM (0, +10, +10), 10 nM (+20, +30, +30: 60.54036->80.54036, 54.64193->84.64193, 53.89974->83.89974), 100 nM (+30, +20, +23: 3.548177->33.54818, 13.70443->33.70443, 7.063802->30.0638), while 0.1/1000/10000 nM stay 100% identical. (B) All 18/18 7-digit REH DNR viability values from ED_Fig_4b!E15:G20 (EV, 5-fold doses 0.064-200 nM) are copied verbatim into ED_Fig_4e!B15:D20 under a different label (P21) and a 5x-15.6x higher 4-fold dose series (0.9765625-1000 nM), artificially shifting apparent IC50 ~8-fold.

### C33-L1-02 | 程涛 (Tao Cheng) — *Nature Communications* (2023) | `PMID:37474525`
- **论文标题**：Multi-omics analysis of human mesenchymal stem cells shows cell aging that alters immunomodulatory activity through the downregulation of PD-L1.
- **DOI / 状态**：`10.1038/s41467-023-39958-5` | UNRETRACTED (2023-07-20, 0 errata)
- **PI 署名属性**：🟠 合作署名作者（非通讯） (`coauthor(18/21)`)；通讯作者：Jun Wei (CAMS IHC), Lei Zhang (CAMS IHC), Xiaomin Zhang (TMU); Tao Cheng co-author (18/21, same CAMS IHC institute)
- **模态与异常类型**：`Source Data Excel` — **Cross-Protein Western Blot Densitometry Verbatim Duplication (2 Panels)**
- **原始文件与精确坐标**：`41467_2023_39958_MOESM6_ESM.xlsx` → `Supplementary. 4!F22:H26==J22:L26 (Sup Fig. 4e) & B64:C69==F64:G69 (Sup Fig. 4l)`
- **原生 OOXML 公式核验**：`0 formulas (<f>=0 across entire sheet Supplementary. 4)`
- **中文取证综述**：程涛参与合作（18/21，同属医科院血研所，通讯作者为卫俊、张磊、张晓敏）的2023年《Nature Communications》Source Data（MOESM6）中，同一工作表内两个独立Western blot蛋白定量面板均出现跨蛋白整块逐位复制（零公式，<f>=0）：① Sup Fig. 4e中P53蛋白与P21蛋白（NC/H2O2/DOXO三组×5重复共15个7位浮点数）完全一致；② Sup Fig. 4l中PD-L1蛋白与P53蛋白（Adult/Perinatal两组×6重复共12个6位浮点数）完全一致，合计27个跨蛋白条带灰度定量值原样重复。
- **英文精确量化证据**：27 independent 6-7 digit Western-blot protein band quantification values duplicated bit-for-bit across different target proteins in two separate panels: (1) Sup Fig. 4e: all 15/15 values (5 replicates x 3 groups: NC, H2O2, DOXO) for P53 (F22:H26, e.g. 0.6200761, 1.1991353, 1.0479405...) are 100% identical to P21 (J22:L26); (2) Sup Fig. 4l: all 12/12 values (6 replicates x 2 groups: Adult, Perinatal) for PD-L1 (B64:C69, e.g. 0.147782, 1.412624, 4.891665...) are 100% identical to P53 (F64:G69).

### C33-L1-03 | 程涛 (Tao Cheng) — *Nature Communications* (2020) | `PMID:31980627`
- **论文标题**：Kindlin-2 modulates MafA and β-catenin expression to regulate β-cell function and mass in mice.
- **DOI / 状态**：`10.1038/s41467-019-14186-y` | UNRETRACTED (2020-01-24, 0 errata)
- **PI 署名属性**：🟠 合作署名作者（非通讯） (`coauthor(12/15)`)；通讯作者：Chuanyue Wu (Univ. Pittsburgh), Guozhi Xiao (SUSTech); Tao Cheng middle co-author (12/15)
- **模态与异常类型**：`Source Data Excel` — **Exact Constant-Offset (+1.0) qPCR Raw Ct Fabrication**
- **原始文件与精确坐标**：`41467_2019_14186_MOESM3_ESM.xlsx` → `Fig S4d!M19:M27 (Experiment #1 Gapdh) vs M43:M51 (Experiment #3 Gapdh)`
- **原生 OOXML 公式核验**：`0 formulas in Col M raw Gapdh Ct cells (sheet has 119 formulas only in ΔCt/Fold/Avg/SD)`
- **中文取证综述**：程涛为中间合作作者（12/15，通讯作者为南方科技大学肖国芝与匹兹堡大学Chuanyue Wu）的2020年《Nature Communications》Source Data（MOESM3）中，Fig S4d表内独立重复实验Experiment #3的9个硬编码13位小数Gapdh内参原始Ct值（M43:M51，无公式）与Experiment #1（M19:M27）全部精确相差+1.000000000000（最大浮点误差3.2×10⁻¹⁴，涵盖β-gal、K2 WT、K2 QW三组全部9孔），构成精确常数平移造假。
- **英文精确量化证据**：All 9/9 hardcoded 13-decimal raw Gapdh Ct measurements across 3 groups (beta-gal, K2 WT, K2 QW x 3 wells) in Experiment #3 (M43:M51) equal Experiment #1 (M19:M27) + 1.0000000000000 (max float discrepancy 3.2e-14): 18.1922637474307->19.19226374743069, 18.4200314597061->19.420031459706067, 17.099478215672->18.09947821567199, 17.7616225331763->18.7616225331763, 17.6102943260445->18.6102943260445, 17.7088736966692->18.7088736966692, 17.8116058644742->18.8116058644742, 17.9288592441055->18.9288592441055, 18.0053048454401->19.0053048454401.

### C33-L1-04 | 程涛 (Tao Cheng) — *Nature Communications* (2020) | `PMID:32709869`
- **论文标题**：Therapeutic paradigm of dual targeting VEGF and PDGF for effectively treating FGF-2 off-target tumors.
- **DOI / 状态**：`10.1038/s41467-020-17525-6` | UNRETRACTED (2020-07-24, 0 errata)
- **PI 署名属性**：🟠 合作署名作者（非通讯） (`coauthor(14/21)`)；通讯作者：Yihai Cao (Karolinska Institutet, yihai.cao@ki.se); Tao Cheng middle co-author (14/21)
- **模态与异常类型**：`Source Data Excel` — **Zero-Formula Constant-Ratio (B = 3.1 x A) Time-Point Fabrication**
- **原始文件与精确坐标**：`41467_2020_17525_MOESM4_ESM.xlsx` → `Figure S1!D60:I60 (Day 1) vs D61:I61 (E0771-FGF-2+ VT Day 2) & D61:I69`
- **原生 OOXML 公式核验**：`0 formulas (<f>=0 across entire sheet Figure S1)`
- **中文取证综述**：程涛为中间合作作者（14/21，通讯作者为卡罗林斯卡医学院曹义海）的2020年《Nature Communications》Source Data（MOESM4）中，Figure S1（Fig. S1e，E0771-FGF-2+体外增殖实验，零公式<f>=0）内VT组Day 2全部6个独立复孔读数（D61:I61）与Day 1全部6孔（D60:I60）呈精确常数倍关系B = 3.1 × A（r = 1.00000000，残差严格为0，例如0.117→0.3627、0.138→0.4278、0.112→0.3472）；且D61:I69全部54个Day 2–4数据均严格为0.0031的整数倍，证明存在未声明的×3.1统一缩放及Day 1向Day 2的整行复制倍率构造。
- **英文精确量化证据**：In Fig. S1e (E0771-FGF-2+ cell proliferation assay, 0 formulas), all 6/6 replicate wells of VT Day 2 (D61:I61 = [0.3627, 0.4278, 0.3472, 0.3999, 0.3472, 0.3472]) equal EXACTLY 3.1 x Day 1 (D60:I60 = [0.117, 0.138, 0.112, 0.129, 0.112, 0.112]) with Pearson r=1.00000000 and residual=0. Furthermore, all 54/54 cells across D61:I69 (VT, Anti-VEGF 1 mg/mL, Anti-VEGF 2 mg/mL, Days 2-4) are exact integer multiples of 0.0031 (=3.1 x 0.001), demonstrating undocumented 3.1x multiplication on top of verbatim Day 1 replicate copying into Day 2.

### C33-L1-05 | 程涛 (Tao Cheng) — *Advanced Science* (2024) | `PMID:39049685`
- **论文标题**：Effective Prevention and Treatment of Acute Leukemias in Mice by Activation of Thermogenic Adipose Tissues.
- **DOI / 状态**：`10.1002/advs.202402332` | UNRETRACTED (EPub 2024-07-25, Print 2024-Oct, >18 months post-pub)
- **PI 署名属性**：🟠 合作署名作者（非通讯） (`coauthor(13/17)`)；通讯作者：Yunlong Yang (Fudan Univ.), Yihai Cao (Karolinska Institutet); Tao Cheng middle co-author (13/17)
- **模态与异常类型**：`Omics Compliance` — **Publicly Declared MetaboLights Accession Locked (HTTP 401 >12m)**
- **原始文件与精确坐标**：`PMC11481385.xml (MTBLS10444)` → `Data Availability Statement: EBI MetaboLights MTBLS10444`
- **原生 OOXML 公式核验**：`N/A (Live EBI MetaboLights REST API HTTP 401)`
- **中文取证综述**：程涛为中间合作作者（13/17，通讯作者为复旦大学杨云龙与卡罗林斯卡医学院曹义海）的2024年《Advanced Science》论文（2024-07-25在线发表）在数据可用性声明中明确宣称代谢组学数据已存放在EBI MetaboLights（编号MTBLS10444），但实时API核验两项公开端点均返回HTTP 401（MetabolightsAuthenticationException），发表超18个月仍处于私密锁定状态（达到>12个月L1锁定标准）。
- **英文精确量化证据**：Paper Data Availability Statement declares metabolomics data deposited at EBI MetaboLights under reference number MTBLS10444. Live API verification of both https://www.ebi.ac.uk/metabolights/ws/studies/public/study/MTBLS10444 and /ws/studies/MTBLS10444/meta-info returns HTTP 401 MetabolightsAuthenticationException ('User has no permission to execute.') >18-28 months after EPub 2024-07-25 (strictly exceeding 12-month L1 release window).

### C33-L1-06 | 高宁 (Ning Gao) — *Nature Communications* (2024) | `PMID:38291026`
- **论文标题**：Molecular mechanisms underlying the BIRC6-mediated regulation of apoptosis and autophagy.
- **DOI / 状态**：`10.1038/s41467-024-45222-1` | UNRETRACTED (2024-01-30, 0 errata)
- **PI 署名属性**：🔴 **PI 通讯/末位通讯作者** (`co_corr(12/13)`)；通讯作者：Ning-Ning Li (PKU), Ning Gao (PKU, gaon@pku.edu.cn), Xiao-Bo Qiu (BNU, xqiu@bnu.edu.cn)
- **模态与异常类型**：`Source Data Excel` — **Cross-Protein/Cross-Replicate Densitometry Reuse (r=1.0000000000) + Within-Column Exact Lane Copy**
- **原始文件与精确坐标**：`41467_2024_45222_MOESM5_ESM.xlsx` → `Figure 5d!D6:D12 (LC3I 2nd) vs Figure 5e!C6:C12 (LC3II 1st); plus R7(AVPI)==R10(hu-LIR-Mut)`
- **原生 OOXML 公式核验**：`0 formulas (<f>=0 on both Figure 5d and Figure 5e)`
- **中文取证综述**：高宁为共同通讯作者（12/13，与北大李宁宁、北师大邱小波共同通讯）的2024年《Nature Communications》Source Data（MOESM5，零公式<f>=0）存在双重铁证：① 跨蛋白跨重复条带定量复写：Figure 5e（LC3II蛋白第1次重复，C6:C12）全部7个泳道（CTR/AVPI/NFEKL/hu-LIR-WT/hu-LIR-Mut/LIR1-WT/LIR1-Mut）与Figure 5d（LC3I蛋白第2次重复，D6:D12）逐行比值严格恒等于1.000000601467487（精度达15位有效数字，r=1.0000000000），证明同一组7泳道原始灰度向量在微小CTR归一化舍入差异下被同时充当LC3I第2次重复与LC3II第1次重复；② 同列跨处理组16位浮点完全一致：在上述同一向量中，不同多肽处理组AVPI（第7行）与hu-LIR-Mut（第10行）的16位浮点数完全相等（1.1869626984900892 / 1.1869634124095605）。
- **英文精确量化证据**：(1) All 7/7 experimental lanes (CTR, AVPI, NFEKL, hu-LIR-WT, hu-LIR-Mut, LIR1-WT, LIR1-Mut) in Figure 5e!C6:C12 (LC3II, 1st replicate) equal Figure 5d!D6:D12 (LC3I, 2nd replicate) x 1.000000601467487 to ALL 15-16 significant digits (Pearson r=1.0000000000, ratio identical across all 7 lanes to 1e-15; e.g. hu-LIR-WT: 0.10133331075477046 vs 0.10133337170346224; LIR1-WT: 1.912295870208446 vs 1.9122970203922378), proving the exact same 7-lane blot quantification vector was reused across distinct proteins (LC3I vs LC3II) and replicates (2nd vs 1st) with a 6e-7 CTR rounding shift. (2) Within BOTH reused columns, two distinct peptide treatments — AVPI (Row 7) and hu-LIR-Mut (Row 10) — share the EXACT same 16-digit float (1.1869626984900892 in Fig 5d Col D; 1.1869634124095605 in Fig 5e Col C).

### C33-L1-07 | 刘俊岭 (Junling Liu) — *Nature Cardiovascular Research* (2023) | `PMID:39196139`
- **论文标题**：Alkaline ceramidase 1-mediated platelet ceramide catabolism mitigates vascular inflammation and abdominal aortic aneurysm formation.
- **DOI / 状态**：`10.1038/s44161-023-00364-1` | UNRETRACTED (2023-11-16; 2025 Erratum s44161-025-00720-3 only fixed ED Fig. 4a image swap, NOT ED Fig. 1f)
- **PI 署名属性**：🟠 合作署名作者（非通讯） (`coauthor(14/19)`)；通讯作者：Changtao Jiang, Yi Fu, Wei Kong (Peking Univ. HSC); Junling Liu co-author (14/19)
- **模态与异常类型**：`Source Data Excel` — **Zero-Formula Constant-Ratio (B = 1.765943 x A) Cross-Treatment LC-MS Lipidomics Reuse**
- **原始文件与精确坐标**：`44161_2023_364_MOESM15_ESM.xlsx` → `Sheet1!F25:F32 (ED Fig. 1f Saline #5) vs O25:O32 (ED Fig. 1f AngII #7)`
- **原生 OOXML 公式核验**：`0 formulas (<f>=0 across entire workbook MOESM15)`
- **中文取证综述**：刘俊岭为合作作者（14/19，通讯作者为北京大学医学部孔炜、付毅、姜长涛）的2023年《Nature Cardiovascular Research》Source Data（MOESM15，零公式<f>=0）中，Extended Data Fig. 1f的LC-MS脂质组学数据内，AngII处理组小鼠#7（O列）全部7种独立神经酰胺亚型（16:0、18:0、18:1、20:0、22:0、24:0、24:1）及总量共8个6–7位有效数字，与Saline对照组小鼠#5（F列）呈精确常数倍关系B = 1.765943 × A（r = 1.00000000，全部8项比值落在1.7659416–1.7659432），证明不同处理组两只小鼠实为同一份质谱峰谱图乘以单一缩放系数复用；已核验该文2025年勘误仅涉及ED Fig. 4a图片互换，未修正此处。
- **英文精确量化证据**：In Extended Data Fig. 1f (mouse ceramide lipidomics, 0 formulas), all 8/8 rows (total ceramide + 7 chemically distinct species: 16:0, 18:0, 18:1, 20:0, 22:0, 24:0, 24:1) of AngII mouse #7 (Col O) equal Saline control mouse #5 (Col F) x 1.765943 across all 6-7 significant digits (Pearson r=1.00000000; exact ratios: 1.7659423, 1.7659416, 1.7659430, 1.7659431, 1.7659432, 1.7659428, 1.7659429, 1.7659431). Verified 2025 Author Correction (10.1038/s44161-025-00720-3) only amended an image swap in Extended Data Fig. 4a and left ED Fig. 1f uncorrected.

### C33-L1-08 | 刘俊岭 (Junling Liu) — *Nature Communications* (2025) | `PMID:39827193`
- **论文标题**：Lymphatic platelet thrombosis limits bone repair by precluding lymphatic transporting DAMPs.
- **DOI / 状态**：`10.1038/s41467-025-56147-8` | UNRETRACTED (2025-01-18, 0 errata)
- **PI 署名属性**：🟠 合作署名作者（非通讯） (`coauthor(6/14)`)；通讯作者：Qianqian Liang, YongJun Wang (Longhua Hospital, Shanghai Univ. TCM); Junling Liu co-author (6/14)
- **模态与异常类型**：`Source Data Excel` — **Cross-Compartment Verbatim Copy + Surgical 2-Cell Tweaking (2 Panels)**
- **原始文件与精确坐标**：`41467_2025_56147_MOESM20_ESM.xlsx` → `Supplementary Figure 5b!F3:I7 vs K3:N7 (18/20 identical) & Supplementary Figure 4b!F3:I7 vs K3:N7 (14/20 identical)`
- **原生 OOXML 公式核验**：`0 formulas (<f>=0 on both Supplementary Figure 5b and 4b)`
- **中文取证综述**：刘俊岭为中间合作作者（6/14，通讯作者为上海中医药大学附属龙华医院梁倩倩、王拥军）的2025年《Nature Communications》Source Data（MOESM20，零公式<f>=0）中，跨解剖部位（骨内膜ENDO vs 骨髓BM）两个独立面板均出现大面积原样复制并微调极少数单元格：① Supplementary Figure 5b（Day 3）4组×5鼠共20个数值中，18/20在完全相同的小鼠行序下逐位一致（CLO-N 5/5全同、CLO-M 5/5全同、VEH-N 4/5、VEH-M 4/5），仅第3行2个单元格微调（1.4→0.6、3.6→3.2），使报道p值由0.027变为0.018；② Supplementary Figure 4b（Day 1）同样出现14/20个数值按行序完全一致（CLO-N与CLO-M均4/5一致，仅各改1格）。
- **英文精确量化证据**：(1) Supplementary Figure 5b (Day3-ENDO vs Day3-BM, 4 groups x 5 mice = 20 cells, 0 formulas): 18/20 values are 100% bit-for-bit identical in exact mouse row order (5/5 CLO-N, 5/5 CLO-M [4.6,3.4,4.4,4.4,4.2], 4/5 VEH-N, 4/5 VEH-M), with ONLY two Row-3 cells tweaked (F3: 1.4->K3: 0.6; H3: 3.6->M3: 3.2), shifting reported VEH-M vs CLO-M p-value from P=0.027 to P=0.018. (2) Supplementary Figure 4b (Day1-ENDO vs Day1-BM): identical pattern repeated across 14/20 cells (4/5 CLO-N differing only at G3: 1.8->L3: 0.8; 4/5 CLO-M differing only at I7: 4.2->N7: 2.6; 3/5 VEH-N; 3/5 VEH-M).

### C33-L1-09 | 谢丹 (Dan Xie) — *Nature Cell Biology* (2025) | `PMID:40913148`
- **论文标题**：Phase separation of ERCC6L2-CtIP regulates the extent of DNA end resection.
- **DOI / 状态**：`10.1038/s41556-025-01760-4` | UNRETRACTED (EPub 2025-09-05, Print 2025-Oct, 0 errata)
- **PI 署名属性**：🔴 **PI 通讯/末位通讯作者** (`co_corr(15/16)`)；通讯作者：Dan Xie (SYSUCC, xiedan@sysucc.org.cn), Muyan Cai (SYSUCC, caimy@sysucc.org.cn)
- **模态与异常类型**：`Source Data Excel` — **Triple-Panel TCGA Pan-Cancer Cohort Misattribution & Verbatim Duplication (777+4 Cells)**
- **原始文件与精确坐标**：`41556_2025_1760_MOESM31_ESM.xlsx` → `Sheet1!AK3:AK261 (ED Fig. 8m STAD Normal) == BM3:BM261 (8v SARC Tumor) == BP3:BP261 (8w THYM Tumor); BL3:BL4==BO3:BO4`
- **原生 OOXML 公式核验**：`0 formulas (<f>=0 across entire workbook MOESM31)`
- **中文取证综述**：谢丹为共同通讯作者（15/16，与蔡木炎共同通讯，中山大学肿瘤防治中心）的2025年10月《Nature Cell Biology》Source Data（MOESM31，零公式<f>=0）在TCGA泛癌表达分析（Extended Data Fig. 8）中出现严重跨癌种整列错配与原样复制（合计781个单元格）：① ED Fig. 8m（胃癌STAD正常组织，AK列，n=259）全部259例数值（11.47, 11.42, 11.4, 11.28…）与ED Fig. 8v（肉瘤SARC肿瘤组织，BM列，n=259）逐位完全一致，即将259例肉瘤肿瘤样本错误当作259例正常胃组织纳入Mann-Whitney检验并写入正文图注（“STAD: n = 259 normal”）；② ED Fig. 8w（胸腺瘤THYM，BO/BP列，n=2+259）与ED Fig. 8v（肉瘤SARC，BL/BM列，n=2+259）全部261个数值完全相同，与正文图注宣称的“THYM: n = 2 normal, 119 tumour”直接矛盾。
- **英文精确量化证据**：In Source Data for Extended Data Fig. 8 (TCGA pan-cancer ERCC6L2 mRNA expression, 0 formulas): (1) All 259/259 values of Extended Data Fig. 8m STAD Normal (Col AK: 11.47, 11.42, 11.4, 11.28...) are 100% bit-for-bit identical to Extended Data Fig. 8v SARC Tumor (Col BM, n=259), proving 259 Sarcoma TUMOR samples were mislabeled and statistically tested as 259 Stomach NORMAL tissues (even printed as 'STAD: n=259 normal, 375 tumour' in the published XML caption!). (2) Extended Data Fig. 8w THYM (Cols BO:BP, n=2 normal + 259 tumor) is 100% bit-for-bit identical across all 261 cells to Extended Data Fig. 8v SARC (Cols BL:BM), directly contradicting the published XML caption claiming 'THYM: Thymoma, n = 2 normal, 119 tumour'.

---

## 四、既有 L1 交叉关联（0 重复计数）

- **`PMID:37945893` (`10.1038/s41589-023-01456-6`, *Nature Chemical Biology* 2024)** — 高宁 (`co_corr(23/24)`)，归属先期 **Agent 20 (hunt_c9_hospital_jieqing — Shandong Univ. Qilu Hospital, Jin-Peng Sun / Xiao Yu lead lab)** 已确认 L1，**本批次新增计为 0**。
  - **C33 补充核验**：Beyond Agent 20's prior L1 proof on MOESM13 ED_Fig. 9b (y = 0.4x - 1.078), C33's upgraded battery uncovered two additional independent zero-formula L1 mechanisms in the same paper: (i) MOESM8 ED_Fig. 1d (ACTH pg/ml): 14/16 third replicates are hardcoded exact arithmetic averages (Rep1 + Rep2)/2 (e.g. [11.7619, 9.548, 10.65495], [25.48, 27.74, 26.61]); (ii) MOESM3 Supplementary Fig. 5c: exact 56-wavelength column copy G124:G179==P64:P119 + 15 pairs of 56-wavelength spectra with zero-formula exact constant-ratio scaling (r=1.000000).

---

## 五、误报清零日志（已人工复核排除的 26 组良性统计/生信结构）

| 实验室 | 文献/对象 | 期刊/范围 | 机器初筛定位 | 人工原生 OOXML / API 排除依据 |
|---|---|---|---|---|
| `tao_cheng` | `37072407` | Nat Commun 2023 | `MOESM8 LDA xenograft2 / MOESM11 Fig 1c, 1d, 6e, S4d-f` | 10-fold limiting dilution doses (6.43e7->6.43e6->6.43e5); absolute_count = % * N_total; inside+outside=100%; discrete cell-count ratios k/330 |
| `tao_cheng` | `38558935` | iScience 2024 | `mmc7, mmc8, mmc10, mmc11` | mmc10 identical cols are Concentration (uM) serial dilutions; mmc7 repeats summary IC50 across dose rows; mmc11 tiny p-values <1e-7 rounded to 0.0000 |
| `tao_cheng` | `42678731` | JCI 2026 | `jci-136-204701-s208.xlsx` | ED2C vs ED3B shared parental Ba/F3-FLT3-ITD baseline; Fig 4A symmetric spacing 0.148258% is exact integer luminescence count lattice (1 count / 674.5) |
| `tao_cheng` | `33657410` | Cell 2021 | `mmc4.xlsx STable 4.3 & 4.4` | STable 4.3 shares identical Virus+ BALF mean when compared vs Virus- BALF and Virus- PBMC; STable 4.4 'All sample' vs '10x 3-prime' overlap |
| `tao_cheng` | `38360940` | Nat Commun 2024 | `MOESM4 Fig 9 & Supp Fig 9` | Same 10-sample FLNA, YAP, KPa & Apto% variables legitimately re-plotted as pairwise scatter panels (9b/9c/9d, S9b/S9c) |
| `tao_cheng` | `40036065` | JCI 2025 | `jci-135-183607-s022.xlsx Fig 3B` | Cols AH:AN contain raw Prism input with 3 starred outlier cells (0.4*, 4.8*, 2.2*) excluded from plotted B16:H20; minor/benign |
| `tao_cheng` | `40597397` | Stem Cell Res Ther 2025 | `MOESM8 DEG` | Duplicate Irs1 export row; Stfa1 & Il10 both have raw count=1 in p18_2 and 0 elsewhere -> identical DESeq2 normalized value 1.958712 |
| `tao_cheng` | `42220553` | Blood Science 2026 | `bs9-8-e00294-s005.xlsx Sheet2` | Shared Donor HSPCs Input sequencing QC row legitimately listed as reference baseline for both Table S3 (LK+) and Table S4 (c-Kit+) |
| `tao_cheng` | `9 PXD accessions` | Proteomics OA XMLs | `PXD011381/019025/033812/037073/039261/038167/041430/042246/042977` | PRIDE-404 false alarms cleared via ProteomeXchange Central XML API: 8/9 public on iProX, 1/9 public on MassIVE |
| `ning_gao` | `33986552` | NSMB 2021 | `MOESM4 Fig4, MOESM10 Fig7, MOESM12 Supp.Fig8` | Shared WT GMPPB control (PPB/BWT) & zebrafish control; sFig8d (uM) = 0.5 x sFig8c (pmol/10^6 cells) exact unit conversion for 2 uL cell volume |
| `ning_gao` | `36797253` | Nat Commun 2023 | `MOESM7 Fig 3d vs Supp Fig 8a` | Identical Seahorse assay measurement timestamps Time (min) = [1.38, 9.96, 18.52, ..., 96.16]; all OCR values differ |
| `ning_gao` | `36550107` | Cell Discov 2022 | `MOESM2, MOESM3, MOESM4` | Col D & Col T both report identical 'Fold change' summary column; row collinearity driven by large Entrez Gene ID / MS scaling |
| `ning_gao` | `41663364` | Nat Commun 2026 | `MOESM3 molar amount vs mol%` | Exact proportional relationship mol% = molar_amount / sum(molar_amount) |
| `ning_gao` | `42967920` | Nat Commun 2026 | `MOESM5 DAVID GO enrichment` | Shared DAVID hypergeometric P-value floor / repeated identical gene-set hits across GO terms |
| `junling_liu` | `35589797` | Nat Commun 2022 | `MOESM4 Fig 4d cytokine arrays` | 2-group row-mean normalization x1/mean(x1,x2) + x2/mean(x1,x2) = 2.000 identically (r=-1.0) |
| `junling_liu` | `36402779` | Nat Commun 2022 | `MOESM4 RNA-seq 5 sheets` | 2-decimal tight log2 expression replicates across >25,000 rows naturally yield ~2% arithmetic triads |
| `junling_liu` | `37604832` | Nat Commun 2023 | `MOESM4 Table1 / Fig 1 / Fig 5a` | Clinical cohort Table1 legitimately split into Fig 1b-d & S1a-c plots; Biacore SPR 32-bit float noise in Fig 5a |
| `junling_liu` | `39881000` | Nat Immunol 2025 | `MOESM18/20/21/23/27` | Parent/child GO terms with identical gene lists; clusterProfiler unadjusted pAdjustMethod='none' (pvalue==p.adjust) & qvalue=pi0*p.adjust |
| `haiqiang_mai` | `37580352` | Nat Commun 2023 | `MOESM11 S15 vs f3i/f4f/f4h/S13, f1b/f2b` | S15 is master summary table of panels f3i/f4f/f4h/S13; f1b/f2b are discrete integer RECIST tumor diameter fractions (-k/37, -k/27, -k/9) |
| `haiqiang_mai` | `32901110` | Cell Res 2020 | `MOESM13 10X genomics QC` | CellRanger read counts (~4e8) dominate linear correlation across 19 QC metrics |
| `haiqiang_mai` | `39744943` | JCI 2025 | `jci-135-182768-s146.xlsx S3/S4` | GWAS LD=1.0 proxy SNPs (rs2076483 & rs2267633) share identical association statistics |
| `haiqiang_mai` | `40624598` | Genome Biol 2025 | `MOESM2 Table S8 vs Table S15` | Sub-1e-6 tiny LDSC/IPA values rounded to 0.0000 in cross-sheet hash; actual columns completely distinct |
| `dan_xie` | `43035544` | Nat Commun 2026 | `MOESM9 fig1/fig3/fig6/fig7/fig8` | fig6 p_adjusted==p_holm (both Holm); fig7 raw mean==analysis-scale (identity scale); fig1 I:K=[AUC, CI_lo, CI_hi] symmetric ±1.96*SE; fig3/8 ln(count+1) lattice |
| `dan_xie` | `42760340` | Nat Cancer 2026 | `MOESM6-12 foundation model benchmarks` | Breast/BileDuct n=10 slides discrete k/10 accuracy shared with BMC binary task; MOESM8-12 discrete k/N_test accuracy lattice |
| `dan_xie` | `39043664` | Nat Commun 2024 | `MOESM4 Fig 1 vs Supp Table 2` | Same 382-patient ENSG expression matrix legitimately provided in Fig. 1 and Supplementary Table 2 |
| `dan_xie` | `34864630` | Redox Biol 2021 | `mmc7.xlsx TarPmiR` | hsa-miR-27a-3p and hsa-miR-27b-3p share identical seed/duplex binding site on FOXM1 NM_202002 |
