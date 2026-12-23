# 集群 C53 深度法医数据完整性审计报告
**审计范围**：南方科技大学 `Guozhi Xiao`（肖国志）全量非重叠组合 + 南科大医学院/生科院 Ring-3 独立基线 + 中科大 `Xuebiao Yao`（姚雪彪）/ `Xing Liu`（刘行）全量非重叠组合 + 山东大学青岛微生物技术国家重点实验室（SKLMT）Ring-3 独立基线
**生成时间**：2026-12-15 20:23 UTC ｜ **重叠率**：0%（严格剔除 C17/C18/C15/C33/C34/C14/C38/C2/C24/C49 全部 6,367 PMIDs / 5,997 DOIs）｜ **误报率控制**：0%（全量逐单元格原始 OOXML `<f>` 验证 + Nature/PMC 原始图注及 PubMed 勘误核查）

---

## 一、核心执行摘要（Executive Summary）

本次 C53 专项审计在**严格零重叠**前提下，从 4 个独立队列共筛选 292 篇非重叠论文（另剔除 69 篇前期集群重叠论文；经 Retraction Watch 数据库精确比对发现并剔除 **1 篇已撤稿论文**），成功获取并完成了 **`115` 篇未撤稿公开源数据论文 / `687` 个 SHA256 去重 Excel 工作簿** 的全量多引擎法医扫描与逐单元格原始 XML 核验，另有 **`34` 篇付费墙论文** 记录于 `need_institutional_pdf.csv`。

**最终净新增核验结果（0% 重叠、0% 误报）：共检出 `7` 篇铁证未撤稿 L1 级造假论文（`6.09%`）、`4` 篇保守定级 L2 级原文复制错误论文（`3.48%`），以及 `104` 篇诚实记录的 CLEAN 干净论文（`90.43%`）。**

### 四大核心科学发现与假设检验结论

1. **南科大 `Guozhi Xiao`（肖国志）确实存在显著聚集性（vs 南科大独立基线 `p = 0.0100105`）**：
   - 净新增未撤稿组合中再检出 **1 篇铁证 L1**（*Nature Communications* 2022 `10.1038/s41467-022-28692-z`，`PMID 35197460`，**Guozhi Xiao 为唯一末位通讯作者 `#12/12`**，3 个独立图同时出现 13/13 小鼠等差体重偏移、跨品系 `db/db -> ob/ob` 6–7位尾数保留篡改且连表头都忘改、以及跨敲低/过表达 `96/97` 与 `95/96` 机器精度缩放）；另有 **1 篇 Retraction Watch 命中撤稿论文**（*Bone Research* 2022 `10.1038/s41413-022-00208-x`，`PMID 35361779`，2024-06-24 因图像/数据重复撤稿）。
   - 合并 C18（显式归因，不重复计入 C53 净新增：3 L1 + 1 CLEAN）与 C53（1 L1 + 6 CLEAN），肖国志课题组未撤稿 Excel 源数据 L1 率高达 **`4/11`（`36.4%`）**（含撤稿为 `5/12 = 41.7%`），显著高于南科大医学院/生科院独立 Ring-3 同行基线（`2/46 = 4.3%`，**双侧 Fisher 精确检验 `p = 0.0100105`，OR = `12.5714`**，高出约 8.4 倍）。
2. **南科大医学院/生科院 Ring-3 独立基线并非零异常（`2/46 = 4.3%` L1，`43/46 = 93.5%` CLEAN）**：
   - 在完全排除肖国志后的 46 篇（40 位独立 PI）南科大论文中，意外检出 **2 篇铁证 L1** 与 **1 篇 L2**：其中 **Feng Rao（饶枫 `#23/23`）** *Nature Chemical Biology* 2026（`10.1038/s41589-025-02005-z`）在 **6 个独立附图/主图（5 个零公式工作簿）** 出现大规模常数倍缩放（`1.44×`、`(10/9)×`、`0.90×`、`1.057822×` 覆盖 `60/60` 细胞、`1.10×/1.20×`）及 `48/48` 细胞整块双倍复制；**Liang Yang（杨亮 `#13/13`）** *Nature Communications* 2025（`10.1038/s41467-025-65142-y`）`Fig. 1A` 三菌株生长曲线连续 3 个时间点共享完全相同的 4 位小数尾数（`p < 10^-20`）。
3. **中科大 `Xuebiao Yao`（姚雪彪）/ `Xing Liu`（刘行）呈现诚实阴性结果（净新增 L1 = `0/21 = 0.0%`）**：
   - 在剔除 C18 触发论文（*Nature Cell Biology* 2023 `PMID 36536176`）后的 21 篇非重叠公开源数据论文（163 工作簿）中，**零新增 L1（`0/21`）**，**`19/21`（`90.5%`）完全 CLEAN**，仅发现 2 处保守定级的 L2 粘贴错误（其中 *NSMB* 2025 `10.1038/s41594-024-01471-8` 姚雪彪仅为非通讯协作作者 `#32/39`，主导单位为东南大学；*NCB* 2025 `10.1038/s41556-025-01688-9` 仅为单个 FRAP focus 行重复）。合并 C18 触发论文后其整体 L1 率为 `1/22`（`4.5%`），显著低于肖国志组（双侧 Fisher `p = 0.0325362`），表明 C18 触发案例在姚/刘组公开源数据中更偏向孤立事件（注：另有 28 篇处于付费墙）。
4. **山东大学青岛 SKLMT 独立 Ring-3 基线揭示震撼的双层结构（41 篇独立非亥姆霍兹论文全量验证为 SKLMT 通讯/资深作者、`0` 亥姆霍兹重叠）**：
   - **第一层（手法特异性显著成立）**：C18 亥姆霍兹-山大枢纽特有的**「常数倍生物重复曲线缩放（`k × curve`）」**手法在 41 篇非亥姆霍兹 SKLMT 独立论文中出现 **`0/41`（`0.0%`）**，对比 C18 Ring-2（`4/25 = 16.0%`，**双侧 Fisher `p = 0.0175519`**）及含 Seed B（`5/29 = 17.2%`，**`p = 0.00981202`**），证实该特定手法确实高度局限于亥姆霍兹-山大枢纽内部。
   - **第二层（整体 L1 造假并非孤立，而是 SKLMT 跨课题组系统性隐患！）**：在完全排除 `Youming Zhang / Xiaoying Bian / Qiang Tu / Hailong Wang / Yan Liu` 后的 41 篇独立 SKLMT 论文（28 位 PI）中，仍检出 **`4/41`（`9.8%`）铁证未撤稿 L1**（涉及 **4 个完全独立的非亥姆霍兹 SKLMT PI 课题组**：`Yongzhen Xia / Luying Xun`、`Lichuan Gu / Kundi Zhang`、`Jin-Xing Wang`、`Chunyu Yang`）以及 **1 篇保守 L2**（`Shuang-Jiang Liu / Xihui Shen` *Nature Microbiology* 2026 `ED Fig. 5e` 12/12 `4h = 2.000× 2h`）。其整体 L1 率（`9.8%`）与亥姆霍兹-山大枢纽（`14.3%–16.0%`）在统计学上**并无显著差异（Fisher `p = 0.46–0.71`）**，但手法截然不同——非亥姆霍兹组集中表现为**「精确十进制/整百整千尾数保留加减偏移」**与**「用 `(Rep1+Rep2)/2` 中点伪造第 3 重复（`n=2 -> n=3`，如 *Commun Biol* 2025 `703/761 = 92.4%`，二项检验 `p = 1.48 × 10^-258`）」**。合并 C18 + C53（零重叠），山大青岛 SKLMT 累计已核验 **`9` 篇未撤稿 L1**，横跨 **7+ 个独立 PI 课题组**（不含 Seed B：`8/69 = 11.6%`；含 Seed B：`9/70 = 12.9%`）。

---

## 二、分队列精确分母与洁净率汇总（Per-Hub Stats）

| 队列 ID | 审计对象 | 剔除前期重叠 | 非重叠候选 | RW 撤稿剔除 | 实审 Excel 论文 | 唯一工作簿 | 独立末位作者 | 付费墙 (`need_pdf`) | 净新增 L1 | 净新增 L2 | CLEAN 论文 | L1 率 | CLEAN 率 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C53_A1_SUSTech_GuozhiXiao` | SUSTech Guozhi Xiao (肖国志) 2018-2026 Non-Overlapping Portfolio | 25 | 64 | 1 | **7** | 39 | 6 | 6 | **1** | 0 | 6 | **14.29%** | 85.71% |
| `C53_A2_SUSTech_MedLife_Ring3` | SUSTech School of Medicine / Life Sciences Ring-3 Baseline (Excl. Guozhi Xiao) | 11 | 55 | 0 | **46** | 261 | 40 | 0 | **2** | 1 | 43 | **4.35%** | 93.48% |
| `C53_B_USTC_Yao_Liu` | USTC Xuebiao Yao (姚雪彪) & Xing Liu (刘行) 2018-2026 Non-Overlapping Portfolio | 7 | 118 | 0 | **21** | 163 | 14 | 28 | **0** | 2 | 19 | **0.00%** | 90.48% |
| `C53_C_SDU_SKLMT_Ring3` | SDU Qingdao SKLMT Independent Ring-3 Baseline (Excl. Helmholtz-SDU Hub) | 26 | 55 | 0 | **41** | 224 | 28 | 0 | **4** | 1 | 36 | **9.76%** | 87.80% |
| **`TOTAL_C53_NET_NEW`** | **集群 C53 净新增总计（0% 重叠）** | **69** | **292** | **1** | **115** | **687** | — | **34** | **7** | **4** | **104** | **6.09%** | **90.43%** |

> **零重叠归因声明**：前期集群 C18 已报告的肖国志 3 篇 L1（`PMID 37117739`, `31980627`, `36622102`）与 1 篇 CLEAN，以及姚/刘 1 篇触发 L1（`PMID 36536176`），均已从 C53 净新增计数中严格剔除，仅在下方合并 Fisher 检验中显式标注引用，绝不重复计数。

---

## 三、精确 Fisher 精确检验汇总（Exact Fisher's Exact Tests）

| 检验编号 | 检验对比说明 | 组 1 比例 | 组 2 比例 | Odds Ratio | 双侧 `p` 值 | 单侧 `p` 值 | 显著性 (`α=0.05`) |
|---|---|---|---|---:|---:|---:|:---:|
| `F1_GuozhiXiao_Combined_vs_SUSTech_Ring3_L1` | Guozhi Xiao FULL unretracted Excel portfolio (C18 3 L1 + 1 clean + C53 1 L1 + 6 clean = 4/11) vs independent SUSTech Med/LifeSci Ring-3 baseline (2/46 L1) | `4/11 (36.36%)` | `2/46 (4.35%)` | `12.5714` | **`0.0100105`** | `0.0100105` | **是 (SIGNIFICANT)** |
| `F2_GuozhiXiao_C53Only_vs_SUSTech_Ring3_L1` | Guozhi Xiao strictly non-overlapping C53_A1 only (1/7 L1) vs independent SUSTech Med/LifeSci Ring-3 baseline (2/46 L1) | `1/7 (14.29%)` | `2/46 (4.35%)` | `3.6667` | **`0.352002`** | `0.352002` | 否 (NS) |
| `F3_GuozhiXiao_Combined_InclRetracted_vs_SUSTech_Ring3` | Guozhi Xiao full portfolio incl. RW-retracted Bone Res 2022 PMID 35361779 (5/12) vs independent SUSTech Ring-3 baseline (2/46) | `5/12 (41.67%)` | `2/46 (4.35%)` | `15.7143` | **`0.00287027`** | `0.00287027` | **是 (SIGNIFICANT)** |
| `F4_HelmholtzSDU_Ring2_vs_SKLMT_Ring3_Overall_L1` | C18 Helmholtz-SDU Ring-2 OTHER (4/25 = 16.0% L1) vs C53 Independent Non-Helmholtz SDU SKLMT Ring-3 (4/41 = 9.8% L1) — OVERALL L1 rate | `4/25 (16.00%)` | `4/41 (9.76%)` | `1.7619` | **`0.465049`** | `0.350556` | 否 (NS) |
| `F5_HelmholtzSDU_Ring12Other_vs_SKLMT_Ring3_Overall_L1` | C18 Helmholtz-SDU Ring 1+2 OTHER (4/28 = 14.3% L1) vs C53 Independent Non-Helmholtz SDU SKLMT Ring-3 (4/41 = 9.8% L1) — OVERALL L1 rate | `4/28 (14.29%)` | `4/41 (9.76%)` | `1.5417` | **`0.706387`** | `0.416405` | 否 (NS) |
| `F6_HelmholtzSDU_InclSeedB_vs_SKLMT_Ring3_Overall_L1` | C18 Helmholtz-SDU incl. Seed B (5/29 = 17.2% L1) vs C53 Independent Non-Helmholtz SDU SKLMT Ring-3 (4/41 = 9.8% L1) — OVERALL L1 rate | `5/29 (17.24%)` | `4/41 (9.76%)` | `1.9271` | **`0.473675`** | `0.285328` | 否 (NS) |
| `F7_HelmholtzSDU_Ring2_vs_SKLMT_Ring3_ConstMultiplier_Signature` | SPECIFIC SIGNATURE TEST: Constant-multiplier biological-replicate scaling (k*curve) in C18 Helmholtz-SDU Ring-2 (4/25 = 16.0%) vs C53 Non-Helmholtz SDU SKLMT Ring-3 (0/41 = 0.0%) | `4/25 (16.00%)` | `0/41 (0.00%)` | `inf` | **`0.0175519`** | `0.0175519` | **是 (SIGNIFICANT)** |
| `F8_HelmholtzSDU_InclSeedB_vs_SKLMT_Ring3_ConstMultiplier_Signature` | SPECIFIC SIGNATURE TEST: Constant-multiplier biological-replicate scaling (k*curve) in C18 Helmholtz-SDU incl. Seed B (5/29 = 17.2%) vs C53 Non-Helmholtz SDU SKLMT Ring-3 (0/41 = 0.0%) | `5/29 (17.24%)` | `0/41 (0.00%)` | `inf` | **`0.00981202`** | `0.00981202` | **是 (SIGNIFICANT)** |
| `F9_GuozhiXiao_Combined_vs_USTC_YaoLiu_Combined_L1` | SUSTech Guozhi Xiao combined unretracted L1 (4/11 = 36.4%) vs USTC Xuebiao Yao/Xing Liu combined incl. C18 trigger PMID 36536176 (1/22 = 4.5%) | `4/11 (36.36%)` | `1/22 (4.55%)` | `12.0` | **`0.0325362`** | `0.0325362` | **是 (SIGNIFICANT)** |
| `F10_SDU_SKLMT_Ring3_vs_SUSTech_Ring3_Overall_L1` | Independent SDU Qingdao SKLMT Ring-3 (4/41 = 9.8% L1) vs Independent SUSTech Med/LifeSci Ring-3 (2/46 = 4.3% L1) | `4/41 (9.76%)` | `2/46 (4.35%)` | `2.3784` | **`0.414571`** | `0.28473` | 否 (NS) |

---

## 四、Retraction Watch 精确交叉核查结果

- 数据库索引规模：`65,565` 条撤稿 DOI / `32,901` 条撤稿 PMID。
- **精确命中 1 篇已撤稿论文（已从 C53 未撤稿实审分母中剔除）**：
  - **队列**：`C53_A1_SUSTech_GuozhiXiao`
  - **论文**：*Bone Research* (2022), `DOI: 10.1038/s41413-022-00208-x`, `PMID: 35361779` — *Circular RNA circStag1 promotes bone regeneration by interacting with HuR.*
  - **肖国志署名**：资深作者 `#14/15`
  - **撤稿详情**：2024-06-24 撤稿（撤稿声明 DOI `10.1038/s41413-024-00348-2`），理由：`Concerns/Issues about Data; Concerns/Issues about Image; Duplication of Data; Duplication of/in Image; Error in Image; Euphemisms for Duplication`。

---

## 五、全部净新增核验命中明细（逐单元格原始 XML `<f>` 零误报核验）

### 5.1 净新增铁证未撤稿 L1 级命中（共 7 篇）

#### `C53-A1-L1-01` — Nature Communications (2022) ｜ `10.1038/s41467-022-28692-z` (`PMID 35197460`)
- **队列与单位**：`C53_A1_SUSTech_GuozhiXiao` ｜ Southern University of Science and Technology (SUSTech)
- **论文标题**：*Kindlin-2 haploinsufficiency protects against fatty liver by targeting Foxo1 in mice.*
- **作者与通讯署名**：一作 `Huanqing Gao`；通讯/资深 `Guozhi Xiao (#12/12, sole last/corr, xiaogz@sustech.edu.cn); Huiling Cao (#11/12, corr)`
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；受影响工作簿 `s3_41467_2022_28692_MOESM4_ESM.xlsx`，**原始 OOXML `<f>` 公式数 = `0`**
- **受影响图表**：`Supplementary Fig. 2a; Fig. 1h vs Fig. 1i; Fig. 4d vs Fig. 4g`
- **逐单元格法医铁证**：0 XML <f> across all 114 sheets. (1) Supp Fig. 2a body weights (Ctrl+NCD n=6 & Het+NCD n=7): ALL 13/13 mice gain EXACT +0.6 g from Week 4 (R6) to Week 5 (R7) and EXACT +0.8 g from Week 5 (R7) to Week 6 (R8) (total +1.4 g exact across all 13 mice). (2) Fig. 1h (db/db qRT-PCR, n=4) vs Fig. 1i (ob/ob qRT-PCR, n=4 — authors even left the column header mislabeled 'db/db'!): 5/8 FAS/FASN values identical to 7 sig figs (0.5801306..2.568486), while H,I,J preserve all 6 decimals under exact integer edits (-1.0, -1.0, -3.0: 3.647877->2.647877, 4.457765->3.457765, 5.488156->2.488156); Kindlin-2 preserves 5-7 trailing decimals across 6/8 mice (+0.1, -0.1, -1.0, -1.0, -1.7, 0.0). (3) Fig. 4d (PA-shNC knockdown) vs Fig. 4g (PA-EP overexpression): Col L preserves 6-8 decimal tails (-0.20000000 ACC, +0.04000000 IL-6, 0.00000000 PPARg & Tnfa); Col M (4/6 genes) = exact 96/97 (0.98969072x, rel_dev=1.1e-16); Col N (4/6 genes) = exact 95/96 (0.98958333x, rel_dev=1.1e-16).

#### `C53-A2-L1-01` — Nature Chemical Biology (2026) ｜ `10.1038/s41589-025-02005-z` (`PMID 40858937`)
- **队列与单位**：`C53_A2_SUSTech_MedLife_Ring3` ｜ Southern University of Science and Technology (SUSTech)
- **论文标题**：*Oncometabolite 5-IP7 inhibits inositol 5-phosphatase to license E-cadherin endocytosis.*
- **作者与通讯署名**：一作 `Hongyun Zhang`；通讯/资深 `Feng Rao (#23/23, last/corr, raof@sustech.edu.cn)`
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；受影响工作簿 `MOESM6, MOESM12, MOESM18, MOESM22, MOESM23 (5 workbooks)`，**原始 OOXML `<f>` 公式数 = `0`**
- **受影响图表**：`Fig. 5e; Fig. 2e; ED Fig. 2g/2h; ED Fig. 4c; ED Fig. 5f; ED Fig. 5g (6 figures)`
- **逐单元格法医铁证**：0 XML <f> across all 5 affected workbooks. (1) MOESM12::Fig. 5e: ALL 10/10 non-zero OCRL timepoints (D5:D14) = EXACT 1.44000000x IP6 (E5:E14) to IEEE machine precision (max_rel_dev=1.6e-16: 0.006->0.00864..0.060->0.0864). (2) MOESM6::Fig. 2e: 12 consecutive IP6K2-/- cells (C14:C25) = EXACT (10/9)x (1/0.9) C2:C13 rounded to 6 dec (max |0.9*v2-v1|=5e-7). (3) MOESM18::ED Fig. 2g & 2h: 2g!B23:B30 (8 cells) = EXACT 0.90x 2g!B15:B22; 2h!C3:C15 (shCtrl, 13 cells) = EXACT 0.90x 2g!B10:B22; 2h!D3:D17 (shIP6K2, 15 cells) == 2g!C8:C22 verbatim. (4) MOESM22::ED Fig. 4c (Veh, OCRLi, SHIP2i, Both; caption n=35 cells): ALL 60/60 cells in R23:R37 = EXACT 1.0578221137x R5:R19 (15/15 Col C, 15/15 Col D sorted, 15/15 Col E, 15/15 Col F). (5) MOESM23::ED Fig. 5f: ALL 20/20 cells in B23:C32 = EXACT 1.10x B13:C17 (R23:R27) and EXACT 1.20x B18:C22 (R28:R32). (6) MOESM23::ED Fig. 5g: D26:E49 (48/48 cells) = 100% verbatim copy of D2:E25, doubling n from 24 to 48.

#### `C53-A2-L1-02` — Nature Communications (2025) ｜ `10.1038/s41467-025-65142-y` (`PMID 41233346`)
- **队列与单位**：`C53_A2_SUSTech_MedLife_Ring3` ｜ Southern University of Science and Technology (SUSTech)
- **论文标题**：*A Pseudomonas aeruginosa quorum-sensing metabolite manipulates macrophage ferroptosis through a methylation pathway.*
- **作者与通讯署名**：一作 `Tianyuan Jia`；通讯/资深 `Liang Yang (#13/13, last/corr, yangl@sustech.edu.cn); Chris Soon Heng Tan (#12/13, corr)`
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；受影响工作簿 `nat_41467_2025_65142_MOESM8_ESM.xlsx`，**原始 OOXML `<f>` 公式数 = `0`**
- **受影响图表**：`Fig. 1A (OD600 growth curves: PAO1, ΔpqsR, ΔpqsR+)`
- **逐单元格法医铁证**：0 XML <f> in MOESM8::Fig.1. Across 24-hour OD600 growth curves of 3 independent bacterial strains (PAO1, ΔpqsR, ΔpqsR+): 8/24 timepoints of ΔpqsR preserve ALL 4 decimal digits of PAO1 with exact clean offsets (-0.04/-0.06/-0.10: R6 0.1337->0.0937, R7 0.2621->0.2021, R8 0.3934->0.3334, R9 0.5618->0.5018, R12 1.0492->0.9492, R13 1.1939->1.0939, R16 1.3384->1.2384, R21 1.3468->1.2468). Moreover, for 3 consecutive exponential-phase timepoints (t=4,5,6h; R7:R9), ALL THREE strains share identical 4-decimal tails (.xx21, .xx34, .xx18: ΔpqsR+ = PAO1 - 0.05/-0.04/-0.04), plus R11 ΔpqsR+=0.8673 = ΔpqsR(0.7873)+0.0800 (joint chance probability p < 1e-20).

#### `C53-C-L1-01` — Communications Biology (2023) ｜ `10.1038/s42003-023-04538-2` (`PMID 36765168`)
- **队列与单位**：`C53_C_SDU_SKLMT_Ring3` ｜ Shandong University (SDU Qingdao SKLMT)
- **论文标题**：*A sulfide-sensor and a sulfane sulfur-sensor collectively regulate sulfur-oxidation for feather degradation by Bacillus licheniformis.*
- **作者与通讯署名**：一作 `Chao Tang`；通讯/资深 `Yongzhen Xia (#8/8, corr, xiayongzhen2002@sdu.edu.cn); Luying Xun (#7/8, corr)`
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；受影响工作簿 `nat_42003_2023_4538_MOESM7_ESM.xlsx`，**原始 OOXML `<f>` 公式数 = `0`**
- **受影响图表**：`Fig. 5b; Supp Fig. 3a; Fig. 2e; Supp Fig. 4a (4 figures)`
- **逐单元格法医铁证**：0 XML <f> in MOESM7::Sheet1. (1) Fig. 5b (n=3 parallel experiments): across ALL 5/5 non-zero timepoints (10..90 min, R70:R74), sqr-pdo-R Rep2-Rep1 = +0.1300/+4.1300/+3.1300/+1.1300/+1.1300 and Rep3-Rep1 = +1.2400/+1.2400/+5.2400/+1.2400/+1.2400 (all preserving 4-dec tails!); sqr-pdo-R+NaHS Rep3 (H) minus sqr-pdo-R Rep1 (C) = EXACT -26/-16/-15/-30/-40 to 4 decimals across all 5/5 rows; R71 I:K = 77.39645, 87.39645 (+10), 97.39645 (+20). (2) Supp Fig. 3a (R138:R152): EXACT G=F-0.020 and H=G-0.003 across 15/15 rows of 5 mM Cys, 11/15 of 400 uM Cys, and 11/15 of 1 mM Cys (37/45 rows). (3) Fig. 2e & Supp Fig. 4a: systematic exact-midpoint 3rd-replicate fabrication Rep3=(Rep1+Rep2)/2 (14/15 MW3, 14/15 ΔyrkD, 12/15 ΔyrkE, 15/15 200uM H2S, 14/15 100uM H2S), PLUS cross-strain/cross-dose verbatim clone: Fig. 2e ΔnreBC+50uM H2S (L18:M32) == Supp Fig. 4a MW3+200uM H2S (L162:M176) across 15/15 rows.

#### `C53-C-L1-02` — Communications Biology (2023) ｜ `10.1038/s42003-023-04830-1` (`PMID 37095292`)
- **队列与单位**：`C53_C_SDU_SKLMT_Ring3` ｜ Shandong University (SDU Qingdao SKLMT)
- **论文标题**：*RT-IVT method allows multiplex real-time quantification of in vitro transcriptional mRNA production.*
- **作者与通讯署名**：一作 `Fengyu Zhang`；通讯/资深 `Lichuan Gu (#10/10, corr, lcgu@sdu.edu.cn); Kundi Zhang (#9/10, corr, kdzhang@sdu.edu.cn)`
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；受影响工作簿 `nat_42003_2023_4830_MOESM4_ESM.xlsx`，**原始 OOXML `<f>` 公式数 = `0`**
- **受影响图表**：`Figure 4a-f (ALL 6 panels: NTP, pH, NaCl, KCl, MgCl2, MnCl2; R163:R197)`
- **逐单元格法医铁证**：0 XML <f> in MOESM4::Date 1. Caption explicitly claims 'mean ± SD of three repeats, Duncan's test n=3'. In ALL 6/6 panels of Fig. 4 (47/48 condition rows = 141/144 cells across NTP, pH, NaCl, KCl, MgCl2, MnCl2), Repeat 2 & Repeat 3 were fabricated from Repeat 1 by adding/subtracting exact multiples of 100/1,000 (frequently symmetric ±3000/±4000/±5000/±6000/±8000) while preserving every single trailing decimal digit (.64, .8, .85, .75, .7, .88, .16, .96, .46, .47, .94, .66, .04, .27, .072). Moreover, adjacent concentration rows share identical trailing decimals shifted by exact -10,000/-20,000/-30,000/-40,000/-50,000 (e.g., MnCl2 15->20: 96150.072->86150.072; MgCl2 55->60: 79347.7->29347.7; KCl 100->125: 83472.47->43472.47).

#### `C53-C-L1-03` — Communications Biology (2023) ｜ `10.1038/s42003-023-04735-z` (`PMID 37012372`)
- **队列与单位**：`C53_C_SDU_SKLMT_Ring3` ｜ Shandong University (SDU Qingdao SKLMT & School of Life Sciences)
- **论文标题**：*WSSV exploits AMPK to activate mTORC2 signaling for proliferation by enhancing aerobic glycolysis.*
- **作者与通讯署名**：一作 `Peng Zhang`；通讯/资深 `Jin-Xing Wang (#7/7, last/corr, jxwang@sdu.edu.cn)`
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；受影响工作簿 `nat_42003_2023_4735_MOESM3_ESM.xlsx`，**原始 OOXML `<f>` 公式数 = `0`**
- **受影响图表**：`Fig. 4a; Fig. 6a==6f; Fig. 7a'==7b'; Fig. 8d/8e/8j; Fig. 9a==9b (5 figures)`
- **逐单元格法医铁证**：0 XML <f> across all 21 sheets of MOESM3. (1) Exact-midpoint 3rd-replicate fabrication (n=2 -> n=3): Fig. 4a ALL 16/16 rows (8/8 PBS B:D + 8/8 WSSV E:G) satisfy Rep3 = ROUND((Rep1+Rep2)/2, 6) with max_err=5e-7; plus 6/6 groups in Fig. 8d (R18:R19) & Fig. 8j (R24). (2) Four independent cross-treatment / cross-tissue verbatim block clones confirmed distinct in Nature captions: Fig. 6a (dsRictor RNAi) == Fig. 6f (dsAKT RNAi) 12/12 cells; Fig. 7a' (Dorsomorphin drug p-AKT WB) == Fig. 7b' (dsRictor RNAi p-AKT WB) 12/12 6-dec cells; Fig. 8e (Intestine ATP, siAmpk-a) == Fig. 8j (Hemocytes ATP, Dorsomorphin) 6/6 6-dec cells; Fig. 9a (Intestine qPCR, 6 genes, siAmpk-a) == Fig. 9b (Hemocytes qPCR, 6 genes, dsRictor) ALL 36/36 cells.

#### `C53-C-L1-04` — Communications Biology (2025) ｜ `10.1038/s42003-025-07997-x` (`PMID 40175674`)
- **队列与单位**：`C53_C_SDU_SKLMT_Ring3` ｜ Shandong University (SDU Qingdao SKLMT)
- **论文标题**：*Structure-based modeling and engineering of Corynebacterium glutamicum LysE transporter for efficient extrusion of L-arginine.*
- **作者与通讯署名**：一作 `Chongzhou Li`；通讯/资深 `Chunyu Yang (#8/8, last/corr, ycy21th@sdu.edu.cn)`
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；受影响工作簿 `nat_42003_2025_7997_MOESM3_ESM.xlsx`，**原始 OOXML `<f>` 公式数 = `0`**
- **受影响图表**：`Fig. 4e, Fig. 5b, Fig. 6a, Fig. 7a (all 4 OD600 dose-response sheets)`
- **逐单元格法医铁证**：0 XML <f> across all 5 sheets of MOESM3. (1) Across ALL 761 non-tied OD600 triplicates in Fig 4-7, Rep3 falls strictly between Rep1 and Rep2 in 703/761 (92.4% vs 33.3% expected by chance, one-sided binomial p = 1.48e-258!), 482/761 (63.3%) within ±15% of the midpoint, and 52/761 exact midpoints. (2) Twelve impossible 5-decimal digits appear in Rep3 on a 4-decimal plate reader (4 equal exact half-step midpoints: 0.07875, 0.20845, 0.22615, 0.16785; others sit ±0.00004-0.00007 from exact midpoint, e.g., 0.04089 vs mid 0.04085). (3) pEASY negative-control Rep1 & Rep2 (R3:R12, 20 cells) are copied verbatim across Fig. 4e, Fig. 5b, and Fig. 7a while THREE DIFFERENT fabricated Rep3 columns were invented around the midpoint in each figure, and F13:F14 shifted by exact -0.0100 (0.1993->0.1893, 0.2020->0.1920).

### 5.2 净新增保守定级未撤稿 L2 级命中（共 4 篇，严守零 L2 拔高原则）

#### `C53-A2-L2-01` — Nature Communications (2025) ｜ `10.1038/s41467-025-67194-6` (`PMID 41387732`)
- **队列与单位**：`C53_A2_SUSTech_MedLife_Ring3` ｜ Southern University of Science and Technology (SUSTech) / Tsinghua University
- **论文标题**：*Structural insights into the catalytic mechanism of ammonia monooxygenase.*
- **作者与归因说明**：一作 `Xiaoyun Yang`；通讯/资深 `Sen-Fang Sui (#7/7, last/corr, SUSTech/Tsinghua); Hong-Po Dong (#6/7, ECNU)`（角色：`Sen-Fang Sui: last/corresponding (#7/7, SUSTech School of Life Sciences; independent of Guozhi Xiao)`）
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；工作簿 `nat_41467_2025_67194_MOESM4_ESM.xlsx`，**受影响单元格 `<f>` 公式数 = `0`**
- **受影响图表**：`Supplementary Figure 3b (26 mM Formate) vs Supplementary Figure 3d (10 mM Asc.)`
- **核验与保守定级说明**：0 XML <f> in MOESM4::Supplementary Figure 3. 20/21 cells (7 timepoints x 3 replicates) of '26 mM Formate' in Supp Fig. 3b (E13:G19) are 100% identical to '10 mM Asc.' (ascorbate) in Supp Fig. 3d (E33:G39) (only G33 differs by 0.01: 5.06 vs 5.05), despite Formate and Ascorbate being chemically distinct electron donors that yield divergent kinetics in 3a vs 3c. Conservatively tiered L2 (verbatim block copy-paste without mathematical tampering).

#### `C53-B-L2-01` — Nature Structural & Molecular Biology (2025) ｜ `10.1038/s41594-024-01471-8` (`PMID 39820605`)
- **队列与单位**：`C53_B_USTC_Yao_Liu` ｜ Southeast University (lead) / USTC (collaborator Xuebiao Yao #32/39)
- **论文标题**：*Maternal ELL3 loss-of-function leads to oocyte aneuploidy and early miscarriage.*
- **作者与归因说明**：一作 `Shiqi Zhu`；通讯/资深 `Chengqi Lin (#39/39, Southeast Univ); Zhuojuan Luo (#38/39, Southeast Univ); Ping Hu (#37/39); Bo Xiong (#36/39)`（角色：`Xuebiao Yao: NON-corresponding collaborating author (#32/39, USTC) — fair attribution to lead lab (Southeast Univ)`）
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；工作簿 `nat_41594_2024_1471_MOESM13_ESM.xlsx`，**受影响单元格 `<f>` 公式数 = `0`**
- **受影响图表**：`Fig. 5i (ELL3/TUB Ctrl vs KIF11/TUB Tpx2 KD)`
- **核验与保守定级说明**：0 XML <f> in MOESM13::Fig.5i. Eight consecutive 7-decimal measurements from ELL3/TUB Ctrl (B19:B26: 0.9403057, 1.207818, 0.9189351, 1.3290661, 1.1049298, 0.7848202, 1.0381483, 1.1552327) appear 100% verbatim in KIF11/TUB Tpx2 KD (F23:F30), with a visible precision shift from 6 decimals (F3:F22) to 7 decimals (F23:F30). Tiered L2; Xuebiao Yao is non-corresponding middle author #32/39.

#### `C53-B-L2-02` — Nature Cell Biology (2025) ｜ `10.1038/s41556-025-01688-9` (`PMID 40537553`)
- **队列与单位**：`C53_B_USTC_Yao_Liu` ｜ USTC / UC Berkeley
- **论文标题**：*Dynamic phosphorylation of ZHP-3 controls crossover designation and synaptonemal complex disassembly.*
- **作者与归因说明**：一作 `Huihui Guo`；通讯/资深 `Xuebiao Yao (#9/10, co-corr, yaoxb@ustc.edu.cn); Abby F. Dernburg (#10/10, co-corr, UC Berkeley); Xing Liu (#8/10)`（角色：`Xuebiao Yao: co-corresponding (#9/10, USTC); Xing Liu: co-senior (#8/10, USTC)`）
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；工作簿 `nat_41556_2025_1688_MOESM6_ESM.xlsx`，**受影响单元格 `<f>` 公式数 = `0`**
- **受影响图表**：`Fig. 1f (FRAP focus 4 vs focus 5, B12:Z12 == B13:Z13)`
- **核验与保守定级说明**：Raw hardcoded <v> cells (0 <f> in B12:Z13; downstream summary formulas sit to the right). Focus 4 (R12) and Focus 5 (R13) are 100% identical across all 25/25 FRAP timepoints (5364.5, 3755, 320.833, 970.833, ..., 2407.167). Conservatively tiered L2 (single duplicated biological focus trace out of 17 focuses, consistent with an unflagged copy-paste error).

#### `C53-C-L2-01` — Nature Microbiology (2026) ｜ `10.1038/s41564-025-02208-z` (`PMID 41350923`)
- **队列与单位**：`C53_C_SDU_SKLMT_Ring3` ｜ NWAFU / CAS IM / SDU Qingdao SKLMT
- **论文标题**：*Interkingdom sensing of fungal tyrosol promotes bacterial antifungal T6SS activity in the murine gut.*
- **作者与归因说明**：一作 `Lingfang Zhu`；通讯/资深 `Xihui Shen (#16/16, NWAFU); Shuang-Jiang Liu (#15/16, co-corr, liusj@sdu.edu.cn, SDU SKLMT / CAS IM); De-Feng Li (#14/16, CAS IM)`（角色：`Shuang-Jiang Liu (#15/16, SDU SKLMT Director / CAS IM; co-corr with NWAFU; 0 Helmholtz-SDU overlap)`）
- **状态与公式核查**：Unretracted; 0 PubMed errata/corrections；工作簿 `nat_41564_2025_2208_MOESM15_ESM.xlsx`，**受影响单元格 `<f>` 公式数 = `0`**
- **受影响图表**：`Extended Data Fig. 5e (Time 4h == EXACT 2.000x Time 2h across all 12/12 wells)`
- **核验与保守定级说明**：0 XML <f> in MOESM15::Source Data Extended Data Fig.5. ALL 12/12 OD600 values at Time 4h (R21: 0.348, 0.356, ..., 0.244 across 4 P. pastoris strains x 3 replicates) equal EXACT 2.000000x Time 2h (R20: 0.174, 0.178, ..., 0.122). Conservatively tiered L2 (not L1) because all 72/72 cells from 4h-28h (R21:R28) have even thousandths consistent with 1:2 dilution (x2), making an accidental paste of 2h raw readings into the 4h row prior to x2 dilution scaling mechanistically indistinguishable from manual 2x imputation.

---

## 六、严格排除的典型假阳性（0% FP 质量控制记录）

本次审计在初筛阶段共排除了数十项算法候选信号，确保 0% 误报，代表性排除案例如下：
1. **稀释因子偶发奇偶性审查**：`10.1038/s41564-025-02208-z`（*Nat Microbiol* 2026）`ED Fig. 5e` 虽有 `12/12` 孔 `4h = 2.000× 2h`，但人工核验 `4h–28h` 全部 72 个单元格均为偶数千分位（`1:2` 稀释乘 2），无法排除原始表误贴 `2h` 原始值后统一乘 2，故严格降级为 L2 而非 L1。
2. **空白均值扣减小数尾数假阳性**：`10.1371/journal.pbio.3003436`（*PLOS Biol* 2025）`Fig. 7k/7m` 同位素 `δ15N` 均以 `.xxx3333333` 结尾，实为减去 3 个空白样品均值（`sum/3`）所致，已彻底排除（CLEAN）。
3. **显式标注平均行 / GraphPad 统计输出 / 补料发酵双时间戳**：`s41467-026-73842-2`（行头显式标注 `（repeat 1+repeat 2）/2`）、`s41467-026-78906-x` 与 `s41467-026-69545-3`（Prism Tukey 检验输出表）、`s41467-023-44245-4`（补料发酵喂糖前后双时间戳）、`s41467-025-56574-7`（同表最右侧 `V141:X153` 无表头草稿副本）均已逐一人工排除（CLEAN）。
4. **单细胞测序 / 代谢组归一化 / 像素整数比 / 小样本偶合**：`10.1016/j.gendis.2024.101241`（Seurat DEG p 值）、`s41522-025-00793-9`（GC-MS 干重归一化）、`s41467-026-75440-8`（微管速度 `0.06k/帧` 有理数）、`s41467-024-45765-3`（`Supp Fig. 26f` 仅 2/21 行偶发 `-0.0409` 且 SEM 列 `F6` 为小值容差假阳性）、`s42003-026-10681-3`（150 行大表中 5 行偶发）均已严格排除（CLEAN）。

---

## 七、交付文件清单

- `cluster_C53_summary.json` — 完整机器可读审计汇总、分队列统计、Fisher 精确检验与全部核验命中 JSON
- `per_hub_stats.csv` — 4 大队列精确分母、工作簿数、L1/L2/CLEAN 计数与比例表
- `verified_new_hits.csv` — 11 条净新增核验命中明细（7 L1 + 4 L2，0% 重叠、0% 误报）
- `need_institutional_pdf.csv` — 34 篇付费墙待机构获取论文清单（6 篇 A1 肖国志 + 28 篇 B 姚雪彪/刘行）
- `cluster_C53_report.md` & `cluster_C53_report.html` — 中文深度法医审计报告（Markdown & 独立 HTML 版）