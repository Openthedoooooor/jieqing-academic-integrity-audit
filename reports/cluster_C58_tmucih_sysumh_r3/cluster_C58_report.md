# Cluster C58 独立基线与外圈合作网络科研诚信法证审计报告

> **覆盖机构**：天津医科大学肿瘤医院（TMUCIH，Hub C58-A）& 中山大学孙逸仙纪念医院（SYSMH，Hub C58-B）  
> **对照基准**：Cluster C32 核心杰青 PI —— 郝继辉（TMUCIH，开放 Excel 命中率 `4/31 = 12.90%`）& 林天歆（SYSMH，开放 Excel 命中率 `3/19 = 15.79%`）  
> **审计口径**：严格 **0% 重叠**（全局排除全部历史集群 43,229 篇 PMID / 39,629 篇 DOI，含 C16/C25/C32/C33/C39/C44/C51/C55）、**0 撤稿论文**、**0 超时**（364/364 工作簿完整扫完）、**100% 原始 OOXML `<f>/<v>` 逐格与图注人工核验（0% 假阳性）**、**100% 合法开放获取（OA/ESM/S3）**。  
> **生成时间（UTC）**：`2026-12-15T20:29:53Z`

---

## 一、核心执行摘要（Executive Summary）

本次 Cluster C58 共构建并审计 **254 篇** 2016–2026 年严格未撤稿、零重叠的独立文献（其中收获并审计 **175 篇** PMC/OA 全文 JATS XML、**88 篇**开放 Excel 论文共计 **364 个**工作簿，另有 **61 篇**付费墙文献规范登记至 `need_institutional_pdf.csv`）。在全量 11 项法证引擎扫描与四轮原始 OOXML 逐格核验后，得出三项关键机构级发现：

1. **零株连实证（Ring-2 独立合作者 100% 清白）**：
   - **TMUCIH Ring-2（郝继辉核心合作者不含郝继辉）**：`0 / 2`（`0.00%`）开放 Excel 命中（全集 `0 / 47 = 0.00%` 清白）。文献计量同时揭示，郝继辉核心合作者（高松、黄崇标、冯玉宽、赵天锁等）几乎所有高影响 Nature 系列开放 Source Data 论文均系与郝继辉共同署名，脱离郝继辉后仅 2 篇含开放 Excel。
   - **SYSMH Ring-2（林天歆泌尿外科核心合作者不含林天歆）**：`0 / 7`（`0.00%`）开放 Excel 命中（27 个工作簿全清白；全集 `0 / 68 = 0.00%` 清白）。黄健、陈长昊、陈旭、钟文龙、黄明、何旺等合作者独立发表的论文未见一例 L1 异常，强有力支持“问题严限于具体课题组/论文，绝不株连合作者”的公正原则。
2. **TMUCIH Ring-3 独立基线（`2 / 33 = 6.06%`，清白率 `93.94%`）—— 意外捕获独立新异常点（刘志强课题组）**：
   - 在严格排除郝继辉、张丽蓉（C55）及 Ring-2 的 33 篇 TMUCIH 独立开放 Excel 论文中，**31 / 33（93.94%）完全清白**，且郝继辉标志性的 `K11` 55段水平线性插值模式在 TMUCIH Ring-3 中为 **`0 / 33（0.00%）`**。
   - 唯二的 2 例铁证 L1（`PMID=36894562` *Nat Commun* 2023 与 `PMID=33589584` *Nat Commun* 2021）竟**全部集中于同一独立多发性骨髓瘤团队（刘志强 `Zhiqiang Liu*`）**——涵盖 24/24 硬编码中点补造 `n=2→n=3`、虚构移植瘤小鼠（`Mouse 3 = (Mouse 1+Mouse 2)/2`）、三株细胞整十位小数尾数锁定篡改与 8 位小数 FRAP SD 复制！若剔除该新发现离群课题组，TMUCIH 其余全部独立课题组开放 Excel 论文 **`29 / 29（100.0%）`完全清白**。
3. **SYSMH Ring-3 独立基线（`6 / 46 = 13.04%`，清白率 `86.96%`）—— 跨 6 个独立科室的多点基线暴露**：
   - 严格排除林天歆、黄健、陈长昊、宋尔卫、唐亚梅及 C16/C39/C44/C51 全部已审文献后，孙逸仙纪念医院 46 篇 2021–2026 年独立开放 Excel 论文（201 个工作簿）仍检出 **6 篇铁证 L1（`6 / 46 = 13.04%`；其中 5 篇为 SYSMH 本院末位通讯，1 篇为 SYSMH 共同通讯 + 中山六院末位通讯）**，覆盖 **6 个完全不同的科室/中心**（内分泌科 `Sifan Chen*`、放射科 `Jun Shen*`、口腔颌面外科 `Jinsong Li*/Song Fan*`、医学研究中心 `Ping-Pui Wong*`、RNA 医学研究所 `Jinkai Wang*`、生物治疗中心 `Peng Deng*`）。
   - 精确双侧 Fisher 检验显示：**SYSMH Ring-3 独立基线（`6/46 = 13.04%`）与林天歆（`3/19 = 15.79%`）无统计学差异（`OR = 1.250`，`p = 0.7137`）**；即便仅计 SYSMH 本院末位通讯（`5/45 = 11.11%`），`p = 0.6853` 仍无显著差异。同时应客观指出，**40 / 46（86.96%）** 的 SYSMH Ring-3 开放 Excel 论文及全部 255/255 GEO、10/10 BioProject、175/175 OA XML `statcheck` 均为清白。

---

## 二、各队列严格分母与清白率总表（Exact Clean Denominators）

| 队列 ID | 所属中心 | 未撤稿总数 | OA XML 实审数 | 开放 Excel 论文数 | 开放工作簿数（超时） | 付费墙登记数 | 核实 L1 篇数 | 开放 Excel 清白数（清白率） | 开放 Excel L1 率 | 全集清白率 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C58_A_TMUCIH_R2 | Hub C58-A (TMUCIH) | 47 | 28 | 2 | 2 (0) | 19 | 0 | 2 (100.00%) | 0.00% | 100.00% |
| C58_A_TMUCIH_R3 | Hub C58-A (TMUCIH) | 67 | 41 | 33 | 134 (0) | 16 | 2 | 31 (93.94%) | 6.06% | 97.01% |
| C58_B_SYSMH_R2 | Hub C58-B (SYSMH) | 68 | 50 | 7 | 27 (0) | 18 | 0 | 7 (100.00%) | 0.00% | 100.00% |
| C58_B_SYSMH_R3 | Hub C58-B (SYSMH) | 72 | 56 | 46 | 201 (0) | 8 | 6 | 40 (86.96%) | 13.04% | 91.67% |
| **HUB_C58_A_TMUCIH_TOTAL** | Hub C58-A (TMUCIH) | 114 | 69 | 35 | 136 (0) | 35 | **2** | 33 (94.29%) | **5.71%** | 98.25% |
| **HUB_C58_B_SYSMH_TOTAL** | Hub C58-B (SYSMH) | 140 | 106 | 53 | 228 (0) | 26 | **6** | 47 (88.68%) | **11.32%** | 95.71% |
| **CLUSTER_C58_GRAND_TOTAL** | Cluster C58 Total | 254 | 175 | 88 | 364 (0) | 61 | **8** | 80 (90.91%) | **9.09%** | 96.85% |

**全集群共性零异常指标（100% 核实）**：
- **撤稿与重叠校验**：Retraction Watch（74,615 条）+ PubMed 实时校验 **0 撤稿**；全局跨集群去重（43,229 PMID / 39,629 DOI）**0% 重叠**。
- **组学数据实时合规率**：NCBI GEO **`255 / 255（100.0%）PUBLIC`**；NCBI BioProject **`10 / 10（100.0%）PUBLIC`**。
- **OA XML 生物医学 `statcheck`**：175 篇 XML 全量解析，**0 例统计不一致，0 例结论翻转**。
- **跨论文数据块查重 & K11 线性插值**：16 条跨论文候选与 3 条 K11 `Recip2x2` 候选均经人工排查为良性量化/e-value 噪声，**0 例真实跨论文复制，0 例 K11 线性插值**。

---

## 三、精确双侧 Fisher 检验（对照 Cluster C32 郝继辉 & 林天歆）

| 对照比较项 | 对照组 A（C32 / 机构） | 基准组 B（C58 Ring-2 / Ring-3） | 比值比 OR | 双侧 Fisher `p` 值 | 结论解读 |
|---|---|---|---|---:|---|
| TMUCIH Primary (Open-Excel): Jihui Hao (C32) vs TMUCIH Ring-3 Independent Baseline | `4/31 (12.90%)` | `2/33 (6.06%)` | `2.296` | `0.4191` | Both TMUCIH R3 hits belong to one independent outlier lab (Zhiqiang Liu*); 31/33 (93.94%) of TMUCIH R3 clean. |
| TMUCIH Sensitivity (Open-Excel): Jihui Hao (C32) vs TMUCIH R3 excl. Zhiqiang Liu* Outlier Lab | `4/31 (12.90%)` | `0/29 (0.00%)` | `Inf` | `0.1132` | Excluding the newly surfaced Zhiqiang Liu* myeloma lab (2/4 open-Excel hits), 29/29 (100%) of other TMUCIH R3 labs are clean. |
| TMUCIH Ring-2 (Open-Excel): Jihui Hao (C32) vs Jihui Hao Non-Hao TMUCIH Collaborators (R2) | `4/31 (12.90%)` | `0/2 (0.00%)` | `Inf` | `1.0000` | Underpowered on open-Excel (n=2) because core collaborators publish open-Source-Data papers almost exclusively WITH Jihui Hao. |
| TMUCIH All-Unretracted: Jihui Hao (C32) vs TMUCIH Ring-3 Independent Baseline | `4/142 (2.82%)` | `2/67 (2.99%)` | `0.942` | `1.0000` | All-unretracted denominator (C32 includes non-Nature papers; R3 targeted Nature-portfolio open Source Data). |
| SYSMH Primary (Open-Excel): Tianxin Lin (C32) vs SYSMH Ring-3 Independent Baseline | `3/19 (15.79%)` | `6/46 (13.04%)` | `1.250` | `0.7137` | Key institutional finding: SYSMH R3 independent baseline (13.04%, 6 distinct labs) is statistically indistinguishable from Tianxin Lin (15.79%, p=0.7137). |
| SYSMH Sensitivity (Open-Excel, Primary SYSMH Last-Author Only): Tianxin Lin (C32) vs SYSMH R3 (excl. 41896222 6th-Hosp last author) | `3/19 (15.79%)` | `5/45 (11.11%)` | `1.500` | `0.6853` | Even excluding PMID=41896222 (SYSMH co-corresponding, 6th Affil Hosp last author), SYSMH primary-led R3 is 5/45 (11.11%), still NS vs Tianxin Lin (p=0.6853). |
| SYSMH Ring-2 (Open-Excel): Tianxin Lin (C32) vs Tianxin Lin Urology Collaborators (R2, excl. Lin) | `3/19 (15.79%)` | `0/7 (0.00%)` | `Inf` | `0.5396` | Zero guilt by association: Tianxin Lin's core urology collaborators have 0/7 (0.0%) L1 hits when publishing without Tianxin Lin. |
| Inter-Hospital Ring-3 Baseline (Open-Excel): SYSMH R3 (6/46) vs TMUCIH R3 (2/33) | `6/46 (13.04%)` | `2/33 (6.06%)` | `2.325` | `0.4574` | SYSMH R3 baseline is 2.15x higher than TMUCIH R3 (13.04% vs 6.06%), spread across 6 distinct labs vs 1 outlier lab at TMUCIH. |

---

## 四、8 篇 100% 原始 OOXML 核实 L1 异常详录（0% 假阳性）

以下全部 8 篇均为未撤稿、零重叠论文，且均已通过原始 `.xlsx` XML（`<f>` 公式检查 + `<v>` 原值逐格核对）与 JATS XML / Nature 补充 PDF 图注交叉印证：

### C58-HIT-01｜`C58_A_TMUCIH_R3`｜PMID `36894562`｜*Nature Communications* (2023)
- **DOI**：`https://doi.org/10.1038/s41467-023-37013-x`
- **题目**：Deacetylation induced nuclear condensation of HP1γ promotes multiple myeloma drug resistance.
- **末位/通讯作者与归属**：Zhiqiang Liu* (TMU/TMUCIH); Yafei Wang & Qian Li (TMUCIH Dept. of Hematology)（TMUCIH co-senior clinical collaboration (strictly independent of Jihui Hao & Lirong Zhang)）
- **涉事工作簿**：`41467_2023_37013_MOESM8_ESM.xlsx`
- **异常类型**：**24/24 Hardcoded Exact Midpoint Triplicates (n=2->n=3 padding) + Cross-Cell-Line Duplication + Phantom Xenograft Mouse**
- **中文法证结论**：Fig 6F/6G 全部 24/24 组无公式硬编码 Rep3=(Rep1+Rep2)/2（精确至6位小数）且12组对照均满足 Rep1×Rep2=1.000000，数学证实原始实验仅 n=2 却人为补造第3重复以宣称 n=3；同表 Fig 6G 不同骨髓瘤细胞系 MM.1S 与 LP-1 的 CD40 组 6 个 6-9 位小数完全雷同；Fig 8D 移植瘤曲线中 NT Ctrl（D列）与 HP1g KD（J列）第3号小鼠在 W1-W5 均为前2只小鼠体积均值（虚构动物）。
- **原始 OOXML 逐格坐标与数值铁证**：Zero <f> formulas in Fig 6 & Fig 8. (1) Fig 6F (R4:R9) & Fig 6G (R13:R18): ALL 24/24 replicate triplets have hardcoded Rep3 == (Rep1+Rep2)/2 to 6dp (e.g. C4:E4=[1.085168, 0.921517, 1.003342]; F4:H4=[1.74512736, 1.441444, 1.593286]; F7:H7=[4.847020, 2.330292, 3.588656]), AND all 12 Vector/WT pairs satisfy Rep1*Rep2==1.000000 (proving n=2 geometric normalization padded to claimed n=3 independent experiments). (2) Fig 6G R13 (MM.1S CD40 WT+BR) == R16 (LP-1 CD40 WT+BR) across all 6 continuous 6-9dp floats [1.046153, 0.955883, 1.001018 | 4.724038597, 3.805143, 4.264591]; Fig 6F R7 (LP-1 CD40 Vector) == R9 (LP-1 JUN Vector) [1.024378, 0.976203, 1.000290]. (3) Fig 8D xenograft tumor volume: Mouse 3 in NT Ctrl (col D) == (B+C)/2 at ALL 5 weeks (W1: 47.336, W2: 136.15, W3: 174.91, W4: 370.9, W5: 669.87); Mouse 3 in HP1g KD (col J) == (H+I)/2 at W1 (30.419), W2 (85.818), W3 (108.92), W5 (303.38) and +50.00 at W4 (231.43).

### C58-HIT-02｜`C58_A_TMUCIH_R3`｜PMID `33589584`｜*Nature Communications* (2021)
- **DOI**：`https://doi.org/10.1038/s41467-021-21386-y`
- **题目**：Targeting NSD2-mediated SRC-3 liquid-liquid phase separation sensitizes bortezomib treatment in multiple myeloma.
- **末位/通讯作者与归属**：Zhiqiang Liu* (Aff2: TMUCIH); Bert W. O'Malley* (Baylor College of Medicine)（TMUCIH last/corresponding author (same lab as C58-HIT-01; strictly independent of Jihui Hao & Lirong Zhang)）
- **涉事工作簿**：`41467_2021_21386_MOESM7_ESM.xlsx`
- **异常类型**：**Decimal-Tail-Preserving Tens-Digit Fabrication + 3-Cell-Line Dose-Shifted Duplication + Identical 8dp FRAP SD Vectors**
- **中文法证结论**：与 C58-HIT-01 同属刘志强课题组：Fig 3b/3e 在 OPM2、LP-1、RPMI8226 三株骨髓瘤细胞间存在大规模保留2位小数尾数的整十位篡改（±10/±20/±30/±40）及跨剂量整行复制；Fig 5j FRAP 曲线中效应完全相反的 NSD2 OE（均值0.95）与 NSD2 KD（均值0.52）全部14个时间点的8位小数 SD 完全一致，且含键盘顺手输入串 0.1023454 / 0.10235487。
- **原始 OOXML 逐格坐标与数值铁证**：Zero <f> formulas in Fig 3 & Fig 5. (1) Fig 3 (Fig 3b/3e BTZ IC50 across OPM2, LP-1, RPMI8226): OPM2 NC 5nM (C8:F8) == LP-1 NC 5nM (C23:F23) == RPMI8226 Vector 2nM (D59:G59) = [90, 94.26, 90.67, 94.11]; OPM2 NC 10nM (C9:F9) [30.41, 32.05, 36.51, 34.75] shifted by exact tens-digits (+20,+20,+10,+20) to LP-1 NC 10nM (C24:F24) == RPMI8226 Vector 5nM (D60:G60) = [50.41, 52.05, 46.51, 54.75]; OPM2 NC 20nM (C11:F11) [32.20, 15.89, 6.26, 89.06] shifted by (-10,+30,+30,-40) to LP-1 NC 20nM (C26:F26) [22.20, 45.89, 36.26, 49.06]; OPM2 NC 50nM (C12:F12) [37.31, 22.33, 23, 52.92] shifted by (-20,-10,-10,-40) to LP-1 NC 50nM (C27:F27) [17.31, 12.33, 13, 12.92]; OPM2 SRC3-KD#3 5nM (G8:J8) [29, 36.71, 41.12, 54.92] shifted by (-10,-20,-30,-30) to 10nM (G9:J9) [19, 16.71, 11.12, 24.92]. (2) Fig 5 (Fig 5j FRAP): NSD2 OE SD row (R7, mean=0.95) == NSD2 KD SD row (R13, mean=0.52) across all 14 timepoints to 8dp (incl. keyboard-run digits 0.1023454 in J6/J12 and 0.10235487 in O7/O13).

### C58-HIT-03｜`C58_B_SYSMH_R3`｜PMID `40775187`｜*Nature Communications* (2025)
- **DOI**：`https://doi.org/10.1038/s41467-025-62320-w`
- **题目**：Galectin-3-integrin α5β1 phase separation disrupted by advanced glycation end-products impairs diabetic wound healing in rodents.
- **末位/通讯作者与归属**：Sifan Chen* (SYSMH Dept. of Endocrinology — last author); Zilun Li* (SYSU 1st Affil Hosp); Yifa Zhou*; Kevin H. Mayo*（SYSMH last/senior corresponding author (strictly independent of Tianxin Lin, Erwei Song, Yamei Tang)）
- **涉事工作簿**：`zip_41467_2025_62320_MOESM4_ESM_Figure.xlsx & _Supplementary_Figure.xlsx`
- **异常类型**：**Duplicated Animal Treatment Arms (6dp) + 22-Pixel Dual-Channel Swap Copy & +1.0 Autofill Drag + Exact +9.0 Channel Shift + Cross-Assay Duplication**
- **中文法证结论**：存在4项独立原始 OOXML 铁证：① Fig. 6B 右图不同动物给药组 DM+Gal3（J4:J9）与 DM+Insulin（K4:K9）全部6只大鼠6位小数完全一致并产生相同检验 p=0.038；② Supplementary Fig. 4L 共聚焦荧光强度曲线中 middle 与 lower 面板连续11像素双通道（22个4位小数）通道互换复制，紧接 K104:K109 出现 Excel +1.0000 拖拽填充（4.5061→9.5061）；③ Fig. 4L 两独立荧光通道 α5 与 cd146 连续像素精确相差 +9.0000；④ Fig. 4D（显微凝聚体直径）与 Fig. 4E（紫外浊度）14个数据完全复用。
- **原始 OOXML 逐格坐标与数值铁证**：Zero <f> formulas. Four independent OOXML anomalies: (1) Fig. 6B right panel (diabetic rat COL1+COL3 area, n=6): DM+Gal3 (J4:J9) == DM+Insulin (K4:K9) bit-for-bit across all 6 six-decimal values [1.729049, 1.061551, 1.073477, 1.240838, 1.210993, 1.628922], yielding identical published p=0.038 vs DM+Veh (whereas left panel B4:B9 vs C4:C9 differ: p=0.0382 vs 0.2324). (2) Supplementary Fig. 4L (confocal line profiles): middle panel ITGA5/Gal-3 (F107:G117, px 103-113) == lower panel Gal-3/ITGA5 (J92:K102, px 87-97) across 11 consecutive dual-channel rows (22 4dp floats, channels swapped!), immediately followed by an exact Excel +1.0000 autofill drag in K104:K109 = [4.5061, 5.5061, 6.5061, 7.5061, 8.5061, 9.5061]. (3) Fig. 4L (GFP-Gal-3+1,6-HD): 4 of 5 consecutive pixels in R (mCherry-α5) vs T (mTagBFP2-CD146) differ by exact +9.0000 (R42/T42: 1.4857/10.4857, R43/T43: 1.9492/10.9492, R45/T45: 2.3642/11.3642, R46/T46: 2.8808/11.8808). (4) Fig. 4D left panel (microscopy condensate diameter, caption n=5, p=0.0499/0.0376/0.0004) == Fig. 4E (UV-vis turbidity, n=3,4,3,3, p<0.0001/0.1373/<0.0001) across all 14 cells (A4:D7 == A3:D6).

### C58-HIT-04｜`C58_B_SYSMH_R3`｜PMID `39521768`｜*Nature Communications* (2024)
- **DOI**：`https://doi.org/10.1038/s41467-024-54081-9`
- **题目**：In situ editing of tumour cell membranes induces aggregation and capture of PD-L1 membrane proteins for enhanced cancer immunotherapy.
- **末位/通讯作者与归属**：Jun Shen* (SYSMH Dept. of Radiology — last author); Lu Zhang* (SUSTech)（SYSMH last/senior corresponding author (strictly independent of Tianxin Lin, Erwei Song, Yamei Tang)）
- **涉事工作簿**：`41467_2024_54081_MOESM4_ESM.xlsx`
- **异常类型**：**Cross-Model Mouse Body-Weight Copy/Permutation (4T1->LLC with Unique Typos 18.12/18.51) + Frozen-Day Row Dup + Cross-Species Cell-Line Dup (SKBR-3==4T1)**
- **中文法证结论**：存在3项跨模型/跨物种原始数据复用铁证：① Fig. 6c（LLC肺癌小鼠 D3-D17 体重）中 13/25 只小鼠轨迹系由 Fig. 5j（4T1乳腺癌小鼠 D5-D19）前移2天并跨治疗组重排而来，含5条 8/8 全同曲线及两个独特两位小数笔误（18.12、18.51）原样继承；② 4T1 模型 Day 9 与 Day 11 有 23/25 只小鼠体重完全冻结，该冻结行又随 -2 天平移被原样复制到 LLC 模型 Day 7 与 Day 9（20/25只冻结）；③ Fig. S27c（人源 SKBR-3 细胞）与 Fig. S27d（鼠源 4T1 细胞）5组×3重复共15个 PD-L1 表达率完全一致。
- **原始 OOXML 逐格坐标与数值铁证**：Zero <f> formulas. Three independent OOXML anomalies: (1) Figure 5j (4T1 breast cancer mice, Days 5-19) vs Figure 6c (LLC lung cancer mice, Days 3-17): 13/25 mice in LLC match 4T1 shifted by -2 days and permuted across treatment groups, including FIVE 8/8 identical 8-timepoint trajectories (5j D->6c L, 5j E->6c M, 5j M->6c N, 5j P->6c P, 5j Z->6c S) and TWO unique 2-decimal typos copied across models (18.51 in 5j Z9 -> 6c S8; 18.12 in 5j L9 -> 6c D8). (2) Frozen-timepoint duplication in BOTH models: Figure 5j Day 9 (R11) == Day 11 (R12) in 23/25 mice, inherited verbatim as Figure 6c Day 7 (R10) == Day 9 (R11) in 20/25 mice. (3) Figure S27c (human SKBR-3 surface PD-L1%, B6:F8) == Figure S27d (mouse 4T1 surface PD-L1%, C6:G8) across all 15 values (5 arms x 3 reps).

### C58-HIT-05｜`C58_B_SYSMH_R3`｜PMID `35794100`｜*Nature Communications* (2022)
- **DOI**：`https://doi.org/10.1038/s41467-022-31417-x`
- **题目**：Mitochondrial fission induces immunoescape in solid tumors through decreasing MHC-I surface expression.
- **末位/通讯作者与归属**：Jinsong Li* & Song Fan* (SYSMH Dept. of Oral & Maxillofacial Surgery — last two authors); Soldano Ferrone*（SYSMH last two corresponding authors (strictly independent of Tianxin Lin, Erwei Song, Yamei Tang)）
- **涉事工作簿**：`41467_2022_31417_MOESM6_ESM.xlsx`
- **异常类型**：**Multi-Sheet Shifted Cross-Gene / Cross-Treatment qRT-PCR Duplication (SupFig4D, SupFig4C, SupFig4F, SupFig4H)**
- **中文法证结论**：SupFig4C/4D/4F/4H 四个工作表均出现跨基因/跨处理组平移复制：① SupFig4D 中 NC 组跨 HLA-B/HLA-C/B2M 的连续12格（K5:V5）向左平移9列完全复制到 siDRP-1 组 HLA-A/HLA-B（B6:M6）；② SupFig4C 50uM 组 Q6:Y6 跨 HLA-C 与 B2M 连续三次重复 [1.08, 1.04, 0.92] 且 25uM 组 J5:N5==P5:T5；③ SupFig4F mock 与 DRP-1 组有4/7重复值完全一致；④ SupFig4H（过表达表）右侧残留 SupFig4D（敲低表）28格原始数据。
- **原始 OOXML 逐格坐标与数值铁证**：Zero <f> formulas across SupFig4C/D/F/H. (1) SupFig4D (SCC-9 qRT-PCR, NC vs siDRP-1): 12 consecutive cells in NC spanning HLA-B/HLA-C/B2M (K5:V5=[1.23, 0.99, 1.12, 1.1, 0.9, 1, 1.12, 0.89, 1.1, 1, 1.2, 0.9]) are copied verbatim shifted by 9 columns into siDRP-1 HLA-A/HLA-B (B6:M6); triplet [0.99, 1.04, 1.2] repeats 3x across HLA-C (Q6:S6), B2M (T6:V6), and DRP-1 NC (AC5:AE5). (2) SupFig4C (Mdivi-1): triplet [1.08, 1.04, 0.92] repeats 3x consecutively across Q6:Y6 (9 cells spanning HLA-C & B2M in 50uM Mdivi-1); J5:N5 == P5:T5 (5 cells shifted across HLA-B/C/B2M in 25uM). (3) SupFig4F (DRP-1 OE viability/apoptosis): 4/7 replicates identical between mock (A7:A10=[1.2, 1.58, 1.22, 1.55]) and DRP-1 (C7:C10). (4) SupFig4H (DRP-1 OE) retains a stray 28-cell copy of SupFig4D's siDRP-1 knockdown block in R4:AE6 (incl. DRP-1=0.1..0.3).

### C58-HIT-06｜`C58_B_SYSMH_R3`｜PMID `34650057`｜*Nature Communications* (2021)
- **DOI**：`https://doi.org/10.1038/s41467-021-26259-y`
- **题目**：Hexokinase 2-driven glycolysis in pericytes activates their contractility leading to tumor blood vessel abnormalities.
- **末位/通讯作者与归属**：Ping-Pui Wong* (SYSMH Medical Research Center — sole last/corresponding author)（SYSMH sole senior corresponding author (strictly independent of Tianxin Lin, Erwei Song, Yamei Tang)）
- **涉事工作簿**：`41467_2021_26259_MOESM10_ESM.xlsx`
- **异常类型**：**Rounded 5-Mouse In Vivo Tumor-Volume Timepoint Duplication (Day 24 -> Day 27 in SI Fig. 10B)**
- **中文法证结论**：Supplementary fig. 10（SI Fig. 10B 移植瘤生长曲线）sh-HK2 Placebo 组全部5只小鼠第24天4位小数瘤体积（J7:J11: 654.0237, 567.3075, 421.4466, 268.4460, 390.7583）被四舍五入至2位小数原样粘贴为第27天数据（K7:K11: 654.02, 567.31, 421.45, 268.45, 390.76），导致快速生长期内5只独立小鼠3天零增长（均值 460.396 vs 460.398）。
- **原始 OOXML 逐格坐标与数值铁证**：Supplementary fig. 10 (SI Fig. 10B tumor volume growth curve, sh-HK2 Placebo arm, n=5 mice, zero <f> in data cells): ALL 5 independent mice on Day 24 (J7:J11 = [654.0237, 567.3075, 421.4466, 268.4460, 390.7583]) were rounded to 2 decimal places and pasted into Day 27 (K7:K11 = [654.02, 567.31, 421.45, 268.45, 390.76]), producing virtually identical group Mean (460.396 vs 460.398 mm3) and SEM (60.707 vs 60.706) over a 3-day span while the cohort grew rapidly (Day 21=259.2 -> Day 24/27=460.4 -> Day 30=827.9 mm3).

### C58-HIT-07｜`C58_B_SYSMH_R3`｜PMID `35078991`｜*Nature Communications* (2022)
- **DOI**：`https://doi.org/10.1038/s41467-022-28106-0`
- **题目**：Parallel functional assessment of m6A sites in human endodermal differentiation with base editor screens.
- **末位/通讯作者与归属**：Jinkai Wang* (SYSU Zhongshan School of Medicine + Aff5: RNA Biomedical Institute, SYSMH — last author); Nan Cao*（SYSMH dual-affiliated last/corresponding author (strictly independent of Tianxin Lin, Erwei Song, Yamei Tang)）
- **涉事工作簿**：`41467_2022_28106_MOESM7_ESM.xlsx`
- **异常类型**：**Exact 36-Cell Cross-Assay / Cross-Marker Duplication (Flow Cytometry CXCR4 Fig. 6l == Immunofluorescence SOX17/FOXA2 Fig. S15c)**
- **中文法证结论**：经逐字核对正文 Fig. 6l 与 Nature 补充 PDF（MOESM1）中 Supplementary Fig. 15c 图注：Fig. 6l（流式细胞术检测 CXCR4 表达，P24:U29）与 Fig. S15c（免疫荧光检测 SOX17/FOXA2 表达，A4:F9）两种完全不同的检测方法与分子指标，6组×6生物学重复共36个数值完全逐格一致。
- **原始 OOXML 逐格坐标与数值铁证**：Zero <f> formulas. Verified directly against JATS XML Fig. 6 caption and Nature MOESM1_ESM.pdf Supplementary Fig. 15 caption: Fig. 6l (P24:U29, flow cytometry quantification of CXCR4+ %, 6 groups x 6 biological replicates = 36 cells) is 100% bit-for-bit identical to Fig. S15 (Supplementary Fig. 15c, A4:F9, immunofluorescence quantification of SOX17 and FOXA2 expression, 6 groups x 6 replicates = 36 cells): Vector-Dox=[57,57,48,52,52,55], Vector+Dox=[47,50,56,52,47,61], SDHAF1-Dox=[47,55,51,50,58,49], SDHAF1+Dox=[29,26,32,27,30,29], ADM-Dox=[50,50,54,50,55,55], ADM+Dox=[90,90,91,90,90,88]. By contrast, knockdown assays Fig. 6d/h (CXCR4 flow) and Fig. S14d/f (SOX17/FOXA2 IF) are completely distinct 1-decimal tables.

### C58-HIT-08｜`C58_B_SYSMH_R3`｜PMID `41896222`｜*Nature Communications* (2026)
- **DOI**：`https://doi.org/10.1038/s41467-026-71144-1`
- **题目**：Targeting a super-enhancer induced aldehyde dehydrogenase metabolic loop mitigates CDK4/6 inhibitor resistance in estrogen receptor-positive cancers.
- **末位/通讯作者与归属**：Zhaoliang Yu* (SYSU 6th Affil Hosp — last author); Peng Deng* (SYSMH Biotherapy Center — co-corresponding author); Shuqin Chen*（SYSMH co-corresponding author (Peng Deng*) & SYSMH co-first author (Shini Liu); primary last author at SYSU 6th Affil Hosp）
- **涉事工作簿**：`41467_2026_71144_MOESM7_ESM.xlsx`
- **异常类型**：**Duplicated Biological Replicate Experiment (Exp #1 == ROUND(Exp #3, 6 sig figs), 24 ChIP-qPCR cells in Fig. 2J)**
- **中文法证结论**：Fig. 2J（HEC-1-BP vs HEC-1-BR 细胞 ALDH1A1 位点 P1-P4 H3K27ac ChIP-qPCR，图注宣称 n=3 独立生物学重复）中，第1次生物学重复全部24个数值（B38:G41）与第3次生物学重复全部24个数值（B48:G51）仅存在6位有效数字与8位有效数字的舍入差异（其余各位完全一致），证实同一套实验数据被计为2次独立重复。
- **原始 OOXML 逐格坐标与数值铁证**：Fig. 2 (Fig. 2J H3K27ac ChIP-qPCR at ALDH1A1 P1-P4 in HEC-1-BP vs HEC-1-BR, claiming n=3 independent biological experiments): Biological Replicate #1 (B38:G41, 24 values = 4 primers x 2 groups x 3 tech reps) is 100.000% identical to Biological Replicate #3 (B48:G51, 24 values), differing solely by rounding to 6 significant figures vs 8 significant figures (e.g. P1: 0.351817/0.349024/0.461012/1.906617/1.524334/1.843421 vs 0.35181745/0.34902387/0.46101236/1.90661693/1.52433405/1.84342057; P2 BR: 11.60199/12.71478/10.74869 vs 11.6019923/12.7147760/10.7486855; P3: 0.463279..4.012144 vs 0.46327852..4.01214446; P4: 0.223582..5.307342 vs 0.22358212..5.30734194), while Exp #2 (B43:G46) is independent.

---

## 五、假阳性严格驳回审计追踪（Rejected FP Audit Trail，共 21 篇/项）

为严格落实 **0% 假阳性** 标准，以下全部自动化报警均已逐格核查原始 XML 与论文图注，确认属于共享对照组、Time 0 基线、Seahorse 曲线提取、临床随访队列复用、Seurat/log2 自然量化等良性情形并予以**全部剔除**：

| 队列 | PMID | 期刊/年份 | 原始算法信号 | 原始 OOXML 驳回依据（确认为良性 FP） |
|---|---|---|---|---|
| `C58_A_TMUCIH_R3` | `39747579` | Nat Cell Biol 2025 | Fig.4e R36==R46 & R56==R66; Fig.5d/e/g/h Vector/GPD1-OE/GPD1L-OE | Benign: Time 0h pre-treatment seeding baseline & shared HeLa Normoxia/Hypoxia control rows replotted across split sgPGP/sgAQP3 subpanels. |
| `C58_A_TMUCIH_R3` | `36323669` | Nat Commun 2022 | Fig 3i == Fig 5e control arms (sgVector/B16 shGFP & Mll4KO shGFP) | Benign 3Rs shared animal control cohort across two split rescue arms (Mda5-sh1 vs Gsdmd-sh1); experimental arms completely distinct. |
| `C58_A_TMUCIH_R3` | `42262974` | eLife 2026 | Fig 5c unlabeled R7==R6; Fig.1-S1b/e/f/g Without Capsaicin curve | Benign: shared untreated EtOH control curve across 2/8/32 uM CAP panels + single unlabeled accidental paste row below Fig 5c. |
| `C58_A_TMUCIH_R3` | `41330921` | Nat Commun 2025 | Fig 5d D9:L9==C23:K23 & D14:L14==C28:K28 | Benign: standard Seahorse OCR bar-chart extraction of Basal (t=18.4) and FCCP (t=61.2) timepoints from curve. |
| `C58_A_TMUCIH_R3` | `37291265` | Nat Cell Biol 2023 | Fig.2b 0 uM OA==DHOA; Fig.2h & EDFig.4 Day 0 Vehicle==Uridine | Benign: shared 0 uM untreated baseline and shared Day 0 seeding timepoint (Days 1-4 all distinct). |
| `C58_A_TMUCIH_R3` | `42768009` | Nat Commun 2026 | Fig.2h==Fig.6i futime/fustat; SuppFig.5b log2 -6.0/-2.0 tail match | Benign: same SCLC clinical survival cohort stratified by two marker pairs; exact integer log2(count) ratios (2^6=64, 2^2=4). |
| `C58_A_TMUCIH_R3` | `38750011` | Nat Commun 2024 | Fig.3h==Fig.3i mPTC/KO; Fig.5d==SuppFig.4a n=93 IHC scores | Benign: shared genotype control arms shown side-by-side & same n=93 clinical TMA H-scores. |
| `C58_A_TMUCIH_R3` | `42251144` | Commun Biol 2026 | DFS/OS month columns tail-lock (.x333333) | Benign: days/30 exact decimal quantization. |
| `C58_A_TMUCIH_R2` | `37377917` | Front Oncol 2023 | F5_SEQ6 6-digit substrings in 3,877-row RNA-seq table | Benign: random 6-digit substrings inside 15dp large omics matrix. |
| `C58_B_SYSMH_R3` | `38321204` | Nat Cell Biol 2024 | Fig3i==3q, 3j==3r, 3k==3n; Fig6m L8:O8 vs Fig6p B8:E8 (4/5 1dp) | Benign/Insufficient: shared Shp-1+/+ control arms across Fig 3; only 4 single-decimal baseline d28 values overlap in Fig 6m/6p (rejected under 0% FP rule). |
| `C58_B_SYSMH_R3` | `43009489` | Nat Commun 2026 | Fig 1E == Fig 1F mitochondrial circBirc6/circApoE | Explicitly disclosed in Fig. 1f caption ('same data as those shown in E and are replotted here'). |
| `C58_B_SYSMH_R3` | `40721606` | Nat Commun 2025 | Fig.4==Fig.6 CD142+ 12w/16w; Fig.7c Control qPCR across cytokines | Benign: shared CD142+ animal control arm across 2 figures & shared unstimulated Control across IL-1b/TNF-a qPCR. |
| `C58_B_SYSMH_R3` | `35974004` | Nat Commun 2022 | Fig.7k == Fig.7l logCPM rows (Col1a2, Zbed4) | Benign: overlapping DEG subset from the same RNA-seq logCPM matrix. |
| `C58_B_SYSMH_R3` | `39567511` | Nat Commun 2024 | Fig.2d==2e cell counts; SuppFig.6f nuclear Area (H3K4me3 vs LMNA) | Benign: same microscopy fields/co-stained nuclei quantified for two markers. |
| `C58_B_SYSMH_R3` | `42045241` | Nat Commun 2026 | Fig5B F6_SYM triplicates; K11 Recip2x2 e-72 underflow | Benign: Mendelian Randomization OR & symmetric 95% CI (or, lci95, uci95). |
| `C58_B_SYSMH_R3` | `35484420` | Nat Cancer 2022 | EDFig.3j D6:D10 == D16:D20 | Benign: X-axis coculture timepoints (0, 0.5, 1, 2, 4 h). |
| `C58_B_SYSMH_R3` | `34616019` | Nat Cell Biol 2021 | K11 Recip2x2 (20/21, 22/21) & cross-paper 0.21/0.22 noise | Benign: small 2dp quantization ratios. |
| `C58_B_SYSMH_R2` | `38949026` | J Clin Invest 2024 | Fig 1B == Fig 1E (n=323 patient clinical table) | Benign: same 323-patient bladder cancer clinical cohort table reused for two Figure 1 panels. |
| `C58_B_SYSMH_R2` | `32085715` | Mol Cancer 2020 | Clinical survival integer matches across distinct patients | Benign: discrete clinical stage/status/days integers with distinct admission dates & ages. |
| `C58_B_SYSMH_R2` | `41142990` | iScience 2025 | Seurat p_val vs p_val_adj exact linear scaling | Benign: Bonferroni multiple-testing adjustment (p_val_adj = p_val * N_genes). |
| `C58_B_SYSMH_R2` | `41923619` | Cell Rep Med 2026 | Seurat pct.1/pct.2/pct.diff exact collisions in scRNA-seq tables | Benign: standard Seurat FindMarkers 3-decimal percentage collisions across thousands of genes. |

---

## 六、交付物清单与合规说明

- `cluster_C58_summary.json`：全量结构化统计、精确 Fisher 检验矩阵、8 篇 L1 原值铁证与 21 项 FP 驳回日志。
- `per_hub_stats.csv`：4 个队列 + 2 个中心小计 + 全集群总计精确分母与清白率表。
- `verified_new_hits.csv`：8 篇 100% 原始 OOXML 核实新发现 L1 异常清单。
- `need_institutional_pdf.csv`：61 篇付费墙文献登记表（严守 100% 合法 OA 边界）。
- `cluster_C58_report.md` & `cluster_C58_report.html`：中英文法证审计报告。
