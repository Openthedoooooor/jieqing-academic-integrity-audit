# 集群 C51 学术诚信取证审计报告
**中山大学生命科学学院（主校区）Ring-3 独立基线 + 崔隽（Jun Cui）Ring-2 合作通讯网络 + 谢敬敦（Jingdun Xie, SYSUCC）独立扩线审计**

- **生成时间 (UTC)**：2026-12-15T19:46:13Z
- **零重叠防污染校验**：已严格排除历史集群 C7、C16、C25、C33、C39 全部 **1,816 篇 DOI / 2,265 篇 PMID**；C51-A 与 C51-B 之间及各 PI 之间 **0% 重叠**（校验：`doi_overlap = 0, pmid_overlap = 0, intra_c51_overlap = 0`）。
- **审计覆盖总规模**：在 **197 篇** 严格消歧无重叠论文（150 篇开放/ESM 探测，共 **51 篇** 付费墙论文登记于 `need_institutional_pdf.csv`）中，共获取并完成 **70 篇未撤稿论文（371 份 Excel 原始数据表）** 的零超时全栈数学取证 + **122 篇 OA 全文 XML** `statcheck` 审计（**0 处**统计决策错误） + **63 个独立 NCBI GEO (`GSE`) 实时存活验证**（**63/63 = 100.0% 公开存活**）。
- **零误报人工复核门控**：全部 46 篇自动化热候选论文及 90 条跨论文 p 值碰撞均已逐单元格核对原始工作表标题、原始 XML 公式计数（`<f>`）、`docProps/core.xml` 元数据及论文正文图注，剔除全部生信/统计/仪器量化假阳性（0% FP）。

---

## 一、核心结论摘要（Executive Summary）

1. **统计学铁证：崔隽（Jun Cui）实验室是中山大学生命科学学院内部的“孤立单一实验室高危震中”，而非全院系统性沦陷！**
   - **Pool C51-A（中山大学生命科学学院 Ring-3 独立基线，38 位完全不同独立通讯 PI 的 2024–2026 Nature 系列开放原始数据论文，严格排除崔隽/刘强/松阳洲）**：共审计 **38 篇 Excel 论文（270 个文件）**，仅检出 **1 篇 Excel-L1（2.63%）**，**37/38（97.37%）原始数据表完全清白**！
   - **与 C39 松阳洲（Zhou Songyang）同院清白基线（0/22 = 0.0%）合并**：中山大学生命科学学院独立基线合计 **1/60（1.67% L1），59/60（98.33%）清白**。
   - **精确双侧 Fisher 精确检验（Exact Two-Sided Fisher's Exact Test）**：
     - 崔隽非种子（`7/20 = 35.0%`） vs 中大生科院 Ring-3 独立基线（`1/38 = 2.63%`）：**OR = 19.92，双侧 P = 1.60 × 10⁻³**；
     - 崔隽含 C16 种子（`8/21 = 38.1%`） vs 中大生科院 Ring-3 独立基线（`1/38 = 2.63%`）：**OR = 22.77，双侧 P = 6.39 × 10⁻⁴**；
     - 崔隽非种子（`7/20 = 35.0%`） vs 中大生科院合并独立基线（C51-A + 松阳洲 = `1/60 = 1.67%`）：**OR = 31.77，双侧 P = 1.65 × 10⁻⁴**；
     - 崔隽含种子（`8/21 = 38.1%`） vs 中大生科院合并独立基线（`1/60 = 1.67%`）：**OR = 36.31，双侧 P = 4.79 × 10⁻⁵**；
     - **极端保守敏感性检验**（将 Pool C51-A 中 Excel 清白但存在图像争议 Editor's Note 的邝栋明 *Nature Cell Biology* 2026 一并计入异常，即 `2/38 = 5.26%` 与 `2/60 = 3.33%`）：崔隽仍高度显著富集（`OR = 9.69–17.85，P = 5.58 × 10⁻³ 至 2.01 × 10⁻⁴`）。
2. **崔隽 Ring-2 独立合作通讯作者网络（不含崔隽）零 L1 实锤（0/30 = 0.0% L1，P = 3.20 × 10⁻⁴），彻底洗清无辜合作者！**
   - **任间（Jian Ren）**：23/23（100.0%）Excel 论文 + 34 XML 全部清白；
   - **曾谷城（Gucheng Zeng）**：1/1（100.0%）Excel 论文 + 12 XML 全部清白；
   - **李春伟（Chun-Wei Li）**：0/6 L1，仅检出 **1 篇 L2**（*Nat Commun* 2024 `PMID 38168066`，Fig.1D 与 Fig.4G 未声明复用 5/8 对照数据并替换最低 3 个值，保守定级 L2），5/6（83.3%）清白；
   - **金寿恒（Shouheng Jin，31/34 = 91.2% 论文与崔隽合著）** 与 **吴耀星（Yaoxing Wu，30/32 = 93.8% 中大论文与崔隽合著）**：脱离崔隽后几乎无独立含 Excel 原始数据产出（0 篇独立 Excel），进一步印证异常高度锁定在崔隽课题组内部产出链。
3. **重磅新增两篇未撤稿、零 Editor's Note 的顶级 *Nature Communications* 2026 L1 实锤**：
   - **【新增 L1 #1 — 谢敬敦（Jingdun Xie, SYSUCC 麻醉科，严格脱离曾维安/欧阳汉栋）】**：*Nature Communications* 2026-05-12（`10.1038/s41467-026-72932-5`，`PMID 42120379`，**零 Editor's Note**）—— **`Fig.4I`（肿瘤 `shGdf15` 敲低小鼠旷场总路程）与 `Fig.5I`（雪旺细胞 `AAV-CNP-shGfral` 瘤内注射小鼠旷场总路程）10/10 五位小数逐字节完全一致**（`<f>=0`），甚至遗留未改表头 `'PDAC+AAV-CNP-shNC'`/`'PDAC+AAV-CNP-shGfral'` 在 `Fig.4` 工作表内，且**已发表正文 Fig.4I 与 Fig.5I 图注均直接印出完全一致的统计量 `Cohen's d = 4.816, 95% CI [2.638 to 5.336], *** P = 0.0001`**！叠加 C39 已查实的 *JCI* 2024（`10.1172/JCI178541`，13/13 大鼠 Day4==Day7==Day10），谢敬敦独立课题组已成为**连续两篇顶级期刊动物行为学数据跨实验复用的累犯震中**！
   - **【新增 L1 #2 — 李霖锋（Lin-Feng Li, 中山大学生命科学学院）】**：*Nature Communications* 2026-09-17（`10.1038/s41467-026-77785-6`，`PMID 42897195`，**零 Editor's Note**）—— `Supplementary_Data.xlsx::S11`（`<f>=0`）比叶面积（SLA）表中存在双重整块克隆（合计 **42/42 个三位小数生物学重复 + 14 个缺失标记 `'/'`**）：① 长期处理组**五加科人参（*Panax ginseng*）与伞形科胡萝卜（*Daucus carota*）跨科 27/27 数值完全一致**；② 东北土当归（*Aralia continentalis*）**短期处理组与长期处理组 15/15 数值及 13 个 `'/'` 缺失位完全一致**（且 Methods 短期处理组甚至未列该物种）。
4. **透明披露 Pool C51-A 现存图像类 Editor's Note 遥测**：邝栋明（Dong-Ming Kuang，中大生科院）*Nature Cell Biology* 2026（`10.1038/s41556-026-01876-1`，`PMID 41680445`）官网挂有现行 **Editor's Note**（源于 PubPeer 对 Hoechst 细胞核图像 Fig.3l/ED Fig.5d 及 Fig.2d/2i 的图像复用质疑）；对其全部 28 个 Excel 原始数据文件的全栈核查确认 **0 项 Excel L1/L2 异常**（Excel 维度判定清白，同时在敏感性检验中透明纳入对照）。

---

## 二、中山大学生命科学学院宏观遥测与分池统计总表

> **中大生科院（2021–2026 PubMed 宏观基线）**：共检出 `4,053` 篇论文，其中已撤稿 `10` 篇（撤稿率 `0.25%`）、勘误 `77` 篇；Retraction Watch 全历史库共匹配 `16` 条记录。

| 审计池 / 独立 PI | 归属分组 | 消歧保留 | 探测开放 | 付费墙 | **已审 Excel 论文** | 文件数 | OA XML | 现行 Ed.Note | **实锤 L1** | **L2** | **清白 (CLEAN)** | **L1 率** | **清白率** |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SYSU School of Life Sciences (Ring-3 Independent Baseline, 38 distinct PIs) | Ring-3 Baseline | 48 | 48 | 2 | **38** | 270 | 35 | 1 | **1** | 0 | **37** | 2.63% | 97.37% |
| Jian Ren (任间, SYSU SLS/SYSUCC, excl. Jun Cui) | Jun Cui Ring-2 | 49 | 38 | 11 | **23** | 79 | 34 | 0 | **0** | 0 | **23** | 0.00% | 100.00% |
| Chun-Wei Li (李春伟, SYSU 1st Affil Hosp, excl. Jun Cui) | Jun Cui Ring-2 | 39 | 20 | 19 | **6** | 15 | 17 | 0 | **0** | 1 | **5** | 0.00% | 83.33% |
| Gucheng Zeng (曾谷城, SYSU Zhongshan Med, excl. Jun Cui) | Jun Cui Ring-2 | 23 | 16 | 8 | **1** | 2 | 12 | 0 | **0** | 0 | **1** | 0.00% | 100.00% |
| Shouheng Jin (金寿恒, excl. Jun Cui; 31/34 co-authored w/ Cui) | Jun Cui Ring-2 | 3 | 2 | 1 | **0** | 0 | 0 | 0 | **0** | 0 | **0** | N/A | N/A |
| Yaoxing Wu (吴耀星, excl. Jun Cui; 30/32 co-authored w/ Cui) | Jun Cui Ring-2 | 2 | 2 | 0 | **0** | 0 | 2 | 0 | **0** | 0 | **0** | N/A | N/A |
| Jingdun Xie (谢敬敦, SYSUCC Anesthesiology, excl. Zeng/Ouyang/Cui) | SYSUCC Escalation | 33 | 24 | 10 | **2** | 5 | 22 | 0 | **1** | 0 | **1** | 50.00% | 50.00% |
| **C51 合计（100% 零重叠）** | **All C51** | **197** | **150** | **51** | **70** | **371** | **122** | **1** | **2** | **1** | **67** | **2.86%** | **95.71%** |

---

## 三、精确双侧 Fisher 精确检验矩阵（证明崔隽课题组为孤立单一实验室震中）

| 检验编号 | 对比组别（精确 2×2 列联表） | 2×2 矩阵 | 优势比 (OR) | 双侧精确 P 值 | 结论 |
|---|---|---|---:|---:|---|
| `primary_nonseed_vs_C51A` | Jun Cui (C39 non-seed: 7/20 = 35.0%) vs SYSU SLS Ring-3 Baseline (C51-A Excel-L1: 1/38 = 2.63%) | `[[7, 13], [1, 37]]` | **19.92** | **`1.603e-03`** | **高度显著 (P < 0.01)** |
| `primary_inclseed_vs_C51A` | Jun Cui (incl. C16 seed: 8/21 = 38.1%) vs SYSU SLS Ring-3 Baseline (C51-A Excel-L1: 1/38 = 2.63%) | `[[8, 13], [1, 37]]` | **22.77** | **`6.388e-04`** | **高度显著 (P < 0.01)** |
| `primary_nonseed_vs_SLS_combined` | Jun Cui (C39 non-seed: 7/20 = 35.0%) vs SYSU SLS Combined Clean Baseline [C51-A 1/38 + Zhou Songyang 0/22 = 1/60 = 1.67%] | `[[7, 13], [1, 59]]` | **31.77** | **`1.648e-04`** | **高度显著 (P < 0.01)** |
| `primary_inclseed_vs_SLS_combined` | Jun Cui (incl. C16 seed: 8/21 = 38.1%) vs SYSU SLS Combined Clean Baseline [1/60 = 1.67%] | `[[8, 13], [1, 59]]` | **36.31** | **`4.793e-05`** | **高度显著 (P < 0.01)** |
| `sensitivity_nonseed_vs_C51A_ednote` | Sensitivity: Jun Cui (7/20) vs C51-A incl. Dong-Ming Kuang live image Editor's Note (2/38 = 5.26%) | `[[7, 13], [2, 36]]` | **9.69** | **`5.583e-03`** | **高度显著 (P < 0.01)** |
| `sensitivity_inclseed_vs_C51A_ednote` | Sensitivity: Jun Cui (8/21) vs C51-A incl. Dong-Ming Kuang live image Editor's Note (2/38 = 5.26%) | `[[8, 13], [2, 36]]` | **11.08** | **`2.460e-03`** | **高度显著 (P < 0.01)** |
| `sensitivity_nonseed_vs_SLS_combined_ednote` | Sensitivity: Jun Cui (7/20) vs SYSU SLS Combined incl. Kuang Editor's Note (2/60 = 3.33%) | `[[7, 13], [2, 58]]` | **15.62** | **`6.250e-04`** | **高度显著 (P < 0.01)** |
| `sensitivity_inclseed_vs_SLS_combined_ednote` | Sensitivity: Jun Cui (8/21) vs SYSU SLS Combined incl. Kuang Editor's Note (2/60 = 3.33%) | `[[8, 13], [2, 58]]` | **17.85** | **`2.013e-04`** | **高度显著 (P < 0.01)** |
| `ring2_nonseed_vs_Cui_R2` | Jun Cui (7/20 = 35.0%) vs Jun Cui Ring-2 Independent Co-Senior Network excl. Jingdun Xie (0/30 = 0.0% L1) | `[[7, 13], [0, 30]]` | **Inf** | **`7.761e-04`** | **高度显著 (P < 0.01)** |
| `ring2_inclseed_vs_Cui_R2` | Jun Cui (8/21 = 38.1%) vs Jun Cui Ring-2 Independent Co-Senior Network excl. Jingdun Xie (0/30 = 0.0% L1) | `[[8, 13], [0, 30]]` | **Inf** | **`3.196e-04`** | **高度显著 (P < 0.01)** |

---

## 四、人工逐单元格核实新增实锤清单（0% 误报）

### 1. 【L1】Jingdun Xie (谢敬敦) — *Nature Communications* (2026-05-12) | DOI: `10.1038/s41467-026-72932-5` (PMID: `42120379`)
- **归属池**：Pool C51-B (Jingdun Xie SYSUCC, excl. Weian Zeng/Handong Ouyang)
- **文章标题**：*Tumor-derived GDF15 induces CCN3+ Schwann cells to promote cancer pain in pancreatic cancer.*
- **作者信息**：第一作者 `Guojun Chen; Weicheng Lu; Meng Liu`；通讯/末位作者 `Xiaohua Yang; Xiaolin Luo; Wenjun Xin; Jingdun Xie`；单位：Sun Yat-sen University Cancer Center (SYSUCC), Dept. of Anesthesiology
- **官方状态**：未撤稿（Retracted: No）｜Editor's Note：**No (ZERO Editor's Note)**
- **原始 XML 与元数据验证**：目标表公式标签 `<f> = 0`（纯手工硬编码）；`docProps/core.xml`：`creator=陈国俊 | lastModifiedBy=陈国俊 | modified=2026-03-26T03:01:41Z`
- **异常定位**：`41467_2026_72932_MOESM4_ESM.xlsx :: Fig.4 (4I) == Fig.5 (5I)` — **Cross-Experiment Mouse Behavioral Duplication (Source Data + Published Main-Text Captions)**
- **精确数值与正文图注证据**：10/10 5-decimal open-field Total distance traveled values bit-for-bit identical between cancer-cell shGdf15 knockdown mice (Fig.4I: [7.84584, 8.02760, 8.22905, 8.45398, 9.01237] vs [10.53169, 12.02967, 12.00392, 13.39292, 13.54522]) and Schwann-cell intratumoral AAV-CNP-shGfral knockdown mice (Fig.5I: exact same 10 values; <f>=0 across all 24 sheets). Residual unedited headers 'PDAC+AAV-CNP-shNC' / 'PDAC+AAV-CNP-shGfral' left inside Fig.4 worksheet next to 4H ('shNC'/'shGdf15'). BOTH published main-text figure captions (Fig.4I and Fig.5I) print identical recomputed statistics: Cohen's d = 4.816, 95% CI [2.638 to 5.336], *** P = 0.0001 (recomputed t = 6.8133, P = 0.000136), n = 5 mice/group.
- **集群关联评估**：Second consecutive top-tier unretracted L1 by Jingdun Xie (following C39 JCI 2024 10.1172/JCI178541 13/13 rats Day4==Day7==Day10), strictly WITHOUT Weian Zeng or Handong Ouyang.

### 2. 【L1】Lin-Feng Li (李霖锋) — *Nature Communications* (2026-09-17) | DOI: `10.1038/s41467-026-77785-6` (PMID: `42897195`)
- **归属池**：Pool C51-A (SYSU School of Life Sciences Ring-3 Independent Baseline)
- **文章标题**：*Divergent genome fractionation and adaptation following polyploidy in the Araliaceae.*
- **作者信息**：第一作者 `Jia-Qing Lei; Yu-Qian Niu; Xin-Feng Wang`；通讯/末位作者 `Yu-Xuan Feng; Bao Liu; Jonathan Wendel; Lin-Feng Li`；单位：School of Life Sciences, Sun Yat-sen University (State Key Lab of Biocontrol, lilinfeng@mail.sysu.edu.cn)
- **官方状态**：未撤稿（Retracted: No）｜Editor's Note：**No (ZERO Editor's Note)**
- **原始 XML 与元数据验证**：目标表公式标签 `<f> = 0`（纯手工硬编码）；`docProps/core.xml`：`creator=Wang Xinfeng | lastModifiedBy=jiaqing lei | modified=2026-08-26T17:06:40Z`
- **异常定位**：`Supplementary_Data.xlsx :: S11 (Specific leaf area, SLA)` — **Double Bit-Exact Biological Clone (Cross-Family Species Clone + Cross-Treatment Clone)**
- **精确数值与正文图注证据**：42/42 3-decimal physiological Specific Leaf Area (SLA) biological replicate measurements (+ 14 missing-data '/' slots) bit-exact cloned inside Supplementary_Data.xlsx::S11 (<f>=0): (1) Cross-family species clone under Long-term treatment: ALL 27/27 values across 4 light conditions (Normal/Shade/High/Low, incl. missing '/' at R07 Normal) of Panax ginseng (Araliaceae, R31-R34) are 100% identical to Daucus carota (Apiaceae carrot, R27-R30: 2.933, 2.619, 2.699, 2.7, 2.733, 2.839, '/' ...); (2) Cross-treatment clone for Aralia continentalis: ALL 15/15 values + 13 '/' cells across 4 light conditions identical between Short-term (R07-R10) and Long-term (R23-R26), despite Methods not listing A. continentalis in the Short-term treatment.
- **集群关联评估**：Sole Excel-L1 among 38 independent SYSU School of Life Sciences Ring-3 baseline papers (1/38 = 2.63%).

### 3. 【L2】Chun-Wei Li (李春伟) — *Nature Communications* (2024-01-06) | DOI: `10.1038/s41467-023-44488-1` (PMID: `38168066`)
- **归属池**：Pool C51-B (Jun Cui Ring-2 Independent Co-Senior, WITHOUT Jun Cui)
- **文章标题**：*Extracellular matrix remodeling via matrix metalloproteinases drives differentiation of human airway nasal organoids.*
- **作者信息**：第一作者 `Liyue Li; et al.`；通讯/末位作者 `Chunwei Li`；单位：The First Affiliated Hospital, Sun Yat-sen University (Dept. of Otolaryngology)
- **官方状态**：未撤稿（Retracted: No）｜Editor's Note：**No (ZERO Editor's Note)**
- **原始 XML 与元数据验证**：目标表公式标签 `<f> = 0`（纯手工硬编码）；`docProps/core.xml`：`creator=LIYUE LI | lastModifiedBy=LC | modified=2023-12-12T16:38:24Z`
- **异常定位**：`41467_2023_44488_MOESM12_ESM.xlsx :: Figure 1D vs Figure 4G` — **Undisclosed Partial Control Reuse + Selective Replacement of 3 Lowest Replicates Flipping Significance + Sample-Size Mismatch**
- **精确数值与正文图注证据**：In Collagen degradation (F-CFP/Collagen ratio, <f>=0), 5/8 untreated values in BOTH D17 (3.104809112, 4.942309829, 1.375398079, 1.055041203, 2.064606716) and D24 (4.358695, 11.993305, 10.192799, 17.921628, 12.201995) are reused bit-exact (9-10 sig figs) from Fig.1D into Fig.4G (UT vs Actinonin), while the 3 lowest replicates of BOTH D17 (0.206, 0.503, 0.875 -> 3.876, 6.296, 3.615) and D24 (2.096, 2.725, 4.015 -> 4.762, 4.647, 7.801 + 19.357 'NT') are replaced by much larger values, flipping D17 (MWU P=0.4234 -> 0.00247; t-test P=0.1736 -> 0.00196) and D24 (MWU P=0.1949 -> 0.00790) from NS to P<0.01. Caption states n=9 per condition vs Excel D17 UT n=8, D17 Act n=9, D24 UT n=8 (+1 'NT'), D24 Act n=8. Classified conservatively as L2 (partial donor-batch substitution possible).
- **集群关联评估**：Only non-clean finding among all 30 audited Excel papers across Jun Cui's 5 Ring-2 co-senior PIs (0/30 L1).

### 附：Pool C51-A 现行非 Excel 类 Editor's Note 透明记录
- **Dong-Ming Kuang (邝栋明)**（School of Life Sciences, Sun Yat-sen University）— *Nature Cell Biology* (2026-03) | DOI: `10.1038/s41556-026-01876-1` (PMID: `41680445`)
- **Excel 核查结果**：CLEAN (0 L1 / 0 L2 across all 28 Source Data .xlsx files; Fig 1h vs ED Fig 4b shared BLCA metastasis score; Fig 4r vs 4s legitimate 17-patient stratification)
- **官网状态**：YES — Active Nature Cell Biology Editor's Note ('concerns have been raised regarding the reliability of data presented in this article'), tied to PubPeer image-reuse allegations (Hoechst nuclei Fig 3l / ED Fig 5d; Figs 2d & 2i).

---

## 五、零误报门控：典型假阳性排除审计日志

| 审计池 | PMID | 候选位置 | 人工复核排除原因（确认良性） |
|---|---|---|---|
| `C51B_JingdunXie` | `42120379` | `Fig.8G-I IGFBP5` | 36 cells spanning 12 discrete values with linear second difference (+38.9323..+38.9448 pg/mL, Δ2=+0.0013): 4PL/quadratic ELISA standard curve evaluated on 0.001-step OD450 readings. |
| `C51B_JingdunXie` | `42120379` | `Fig.1H/1J, 1I/1K, 1N/3K, 1L, 6C` | Shared PDAC mouse/patient cohorts replotted in scatter correlations; patch-clamp AP saturation; replicate Seahorse glycolysis wells. |
| `C51B_JingdunXie` | `39108262` | `Table_4 miRNA 6对` | Identical hsa-miR-1-3p rows come from duplicate genomic precursors (hsa-mir-1-1 / hsa-mir-1-2) mapping to the same mature miRNA. |
| `C51B_JianRen` | `34018555` | `Supplementary_Table_S3` | COSMIC mutational signature benchmark where MesKit and MutationalPatterns both execute deterministic NNLS. |
| `C51B_JianRen` | `42257818` | `MOESM4 Table S3` | Protein-group quantification shared across UniProt isoforms Q12906-2..7 (ILF3_HUMAN). |
| `C51B_JianRen` | `30889858 / 32494026 / 29617790 / 33240890 / 36460653 / 30065750 / 29503092` | `Various genomics tables` | RNA-seq raw vs clean reads, BED peak start/end coordinates, dbSNP pos/pos+1, UniProt PTM subsets, rational /7 fractions, and p-value ties. |
| `C51B_ChunWeiLi` | `38168066` | `Figure 3D MMP activity` | Kinetic plate-reader cleavage at 40 vs 60 min (60/40 = 1.50 -> linear slope 1.480). |
| `C51B_ChunWeiLi` | `33863904 / 39753035 / 36389817 / 34232259` | `Fig 1B / mmc2 / GO / proteinGroups` | Formula-driven Avg summary (f=20), UCSC phastCons conservation scores, GO enrichment p-values, proteomics peptide counts. |
| `C51A_SYSU_SLS_Baseline` | `41680445 (Dong-Ming Kuang)` | `MOESM17/20/26 (28 files)` | Fig 1h vs ED Fig 4b shared BLCA single-cell score; Fig 1o Days=60/62 outlier leverage; Fig 4r vs 4s identical 17 patients split into Non-Metastasis (n=10) vs Metastasis (n=7). |
| `C51A_SYSU_SLS_Baseline` | `38744885 (Zheng-Shuang Hua)` | `SD1 Organic matter vs TOC` | Exact ratio 1.72400 = textbook Van Bemmelen soil conversion factor (1 / 0.58). |
| `C51A_SYSU_SLS_Baseline` | `40312414 (Zhiye Wang)` | `Fig2 GO EnrichmentScore vs rich_factor` | Exact ratio 0.01156 = GO background gene-set fraction (EnrichmentScore = rich_factor / bg_ratio). |
| `C51A_SYSU_SLS_Baseline` | `40055493 (Lixin Zhu)` | `Fig.4c qPCR CT / deltaCT` | Constant offset = subtraction of ACTB reference Ct mean (-11.975, -13.742, -9.004). |
| `C51A_SYSU_SLS_Baseline` | `42140961 (Bao-Ming Chen)` | `RawData3 Co-invasion biomass` | Constant offset -1.349673 = subtraction of fixed monoculture mean/3 (4.04902/3). |
| `C51A_SYSU_SLS_Baseline` | `40082670 (Gang Wan)` | `Figure 6e / ED Fig 3` | Quantized multiples of 0.00363 um^2 microscope pixel area & /3 rational fractions. |
| `C51A_SYSU_SLS_Baseline` | `41501166 / 40790107 / 41354765 / 41290652 / 42844284 / 38565528 / 41951738 / 43187601 / 41844941 / 40181169 / 41315816 / 39341906 / 42509462 / 40307563 / 41203830 / 41820338 / 42860421` | `17 additional C51-A hot papers` | All verified benign: shared timepoint/cohort replots, LC-MS standards, GTDB-Tk FastANI vs placement AF, viral dual-host abundance, circular phage terminal repeats, Recall=TP/N, Percentage=N/Total, and rounded p-values. |

---

## 六、XML 统计一致性、GEO 公开存活与付费墙透明登记
- **OA 全文 `statcheck` 审计**：122 篇全文 XML 共检出 **0 例** 统计决策错误。
- **NCBI GEO (`GSE`) 实时存活验证**：从 122 篇 XML 中提取全部 **63 个唯一 GSE 编号**，经 NCBI Entrez `gds` 实时核验，**63/63（100.0%）已公开上线**（0 个死链或未释放）。
- **付费墙清单**：共 **51 篇** 无公开 OA/Excel 的付费墙文献已完整登记于 `need_institutional_pdf.csv`（严守 100% 合法 OA 边界）。