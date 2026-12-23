# C39 专项升级集群审计报告：中山大学四大独立资深课题组全量排查（刘强/松阳洲 · 崔隽 · 项鹏 · 曾维安/欧阳汉栋）

> **生成时间 (UTC)**：2026-12-15T19:06:20Z | **审计团队**：Cluster-Expansion Specialist Team C39 | **去重隔离**：严格剔除 C7 / C16（91 篇已审含 4 篇种子）/ C25 / C33 全部已覆盖论文（并集 1,240 DOI / 1,685 PMID），确保分母 **0% 重叠** | **复核门禁**：100% 原始 XML `<f>=0` 逐单元格人工复核（**0% 误报**）

## 核心摘要（Executive Summary）

围绕 C16 捕获的四家独立中山大学资深课题组种子论文，C39 在 2016–2026 严格消歧并去重后的 **580 篇**独立论文池中，通过 4 通道合法公开来源（Nature ESM / Springer-BMC ESM / AWS S3 `pmc-oa-opendata` / EuropePMC）下载并完成了 **108 篇未撤稿含 Excel 论文（408 份工作簿）+ 366 篇全文 XML（`statcheck` + 215 个 GEO `GSE` 实时在线活性核验）** 的升级版全电池零超时取证：

- **总战果**：新确认 **12 篇未撤稿 L1 铁证论文** + **2 篇未撤稿 L2 异常论文**，其中 **10 / 12（83.3%）篇新 L1 论文至今零 Editor's Note（完全未被期刊标记！）**；同时诚实记录 **94 / 108（87.0%）篇核实 CLEAN 分母**（含 14 篇被人工证伪排除的自动化误报，以及全部 **215 / 215 个 GEO `GSE` 数据集在线正常**、**0 例经复核成立的 `statcheck` 错误**）。
- **第一核心震中 — Lab 2 崔隽（中山大学生命科学学院，国家杰青）**：审计 20 篇含 Excel 论文，**竟有 7 篇确认为 L1 级铁证造假（35.0%！）+ 1 篇 L2（合计 40.0%！）**，仅 12/20（60.0%）为 CLEAN！加上 C16 种子 *Nature Cancer* 2025（已挂 Editor's Note），该课题组累计暴露 **8 篇未撤稿 L1 论文**，其中 **3 篇已被 Nature 子刊挂出 Editor's Note**（*Nat Cancer* 2025, *Nat Microbiol* 2023, *Nat Metab* 2022），**另有 5 篇 L1 至今零警示**（*Nat Cardiovasc Res* 2023, *Nat Commun* 2023, *Nat Commun* 2021, *JCI* 2024, *eLife* 2025）！更触目惊心的是，其 *Nature Communications* 2021（一作王丽秋）全篇 **13 张独立子图共 96 组三复孔**将第 3 复孔直接伪造为 `(Rep1+Rep2)/2 + 固定常数`（$P < 10^{-300}$），而同一一作王丽秋的 *JCI* 2024 亦检出单细胞 FRET 整块复制；*Nature Communications* 2023 将 **1-MT** 与 **CH223191** 两种完全不同抑制剂的 **189/192（98.4%）小鼠肿瘤体积原样克隆**且 `IFNA4 = 0.855437 × IFNB1`！
- **零株连原则下的精准分流 — Lab 1 刘强（国家杰青） vs 松阳洲**：Lab 1 合计审计 57 篇含 Excel 论文（55/57 = 96.5% CLEAN），内部呈现截然分流：
  - **松阳洲（Zhou Songyang）独立审计 22 篇含 Excel 论文：22 / 22（100.0%）全部 CLEAN（0 L1、0 L2、0 撤稿）！**
  - **刘强（Quentin Liu）审计 35 篇含 Excel 论文**：新捕获 **2 篇零 Editor's Note 未撤稿 L1**（*Nature Aging* 2025 `Cle-PARP9==NAMPT` 8/8 + `γH2AX==Cle-PARP1` 27/27，2025-11 勘误未提及；*Nat Struct Mol Biol* 2024 99 个 9 位小数 ER 长度从 `Mut #1/#2` 原样移植到 `DMSO #1/#2`），且另有 1 篇 *Oncotarget* 2016（`10.18632/oncotarget.11298`）已于 **2025-12-31** 因机构官方调查确认图像操纵撤稿（33/35 = 94.3% CLEAN）。
- **Lab 4 曾维安 & 欧阳汉栋（SYSUCC / 孙逸仙纪念麻醉科）**：审计 10 篇含 Excel 论文，新捕获 **2 篇零 Editor's Note 未撤稿 L1（20.0%）**，8/10（80.0%）CLEAN：其中 *Communications Biology* 2023（**与 Lab 4 种子 *Nat Commun* 2026 完全相同的核心一作/通讯群 `Xiaohui Bai, Kun Zhang, Chaopeng Ou, Handong Ouyang`**）在 `S2-D` 与 `S2-H` 跨两种不同基因小鼠拷贝 40/40 速度值、且将 `1f Pinch` 试验后对照 20/20 复制为 `1i Morphine` 试验前对照；*JCI* 2024（曾维安共同通讯）在 `Fig. 4D` 中 `PCX+siMETTL14` 连续 3 个测试日（Day 4/7/10）13/13 只大鼠数值 100% 雷同（39/39），且 `SAL`/`SAL+siNC` 组大鼠 1–4 与大鼠 5–8 多日逐格抄袭。
- **Lab 3 项鹏（中山医学院，国家杰青）**：审计 21 篇含 Excel 论文，**19 / 21（90.5%）核实 CLEAN**，仅检出 **1 篇零警示 L1**（*Nature Communications* 2020 `Fig 5j` `+CNC PCs` 与 `+HBVPs` 两种不同细胞 4/4 复孔 5 位小数 100% 一致）及 **1 篇 L2**（*Nature Communications* 2025 `Fig 4m` 2 组 12 列 RNA-seq 基因行错配）。

### 四大独立课题组总盘点表（严格剔除 C7/C16/C25/C33，分母零重叠）

| 课题组（PI） | 去重独立论文 (2016–2026) | PubMed 撤稿 / 勘误 | 审计含 Excel 论文（文件数） | 审计 XML（statcheck/GEO） | **新确认未撤稿 L1** | **新确认 L2** | **核实 CLEAN 分母** | 零 Editor's Note 新 L1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Quentin Liu (刘强) & Zhou Songyang (松阳洲)** | 237 *(Nat:52)* | 1 / 18 | **57** (206) | 155 | **2** (3.5%) | 0 | **55 / 57** (96.5%) | **2 / 2** |
| **Jun Cui (崔隽)** | 114 *(Nat:29)* | 0 / 13 | **20** (104) | 54 | **7** (35.0%) | 1 | **12 / 20** (60.0%) | **5 / 7** |
| **Andy Peng Xiang (项鹏)** | 141 *(Nat:32)* | 0 / 1 | **21** (76) | 102 | **1** (4.8%) | 1 | **19 / 21** (90.5%) | **1 / 1** |
| **Weian Zeng (曾维安) & Handong Ouyang (欧阳汉栋)** | 88 *(Nat:6)* | 0 / 1 | **10** (22) | 55 | **2** (20.0%) | 0 | **8 / 10** (80.0%) | **2 / 2** |
| **四大课题组合计** | **580** | **1 / 33** | **108 (408)** | **366** *(215 GSE 全活)* | **12** (11.1%) | **2** | **94 / 108** (87.0%) | **10 / 12** (83.3%) |

> **零株连拆分备注**：Lab 1 内部 `Zhou Songyang` 单独发文审计 **22 / 22（100.0%）CLEAN**（0 L1/L2）；`Quentin Liu` 单独发文审计 **35 篇**（**2 L1**、33/35 CLEAN，外加 1 篇 2025-12-31 官方撤稿 `10.18632/oncotarget.11298`）。

---

## 一、全部 12 篇新确认未撤稿 L1 铁证 + 2 篇 L2 详细取证档案（100% 原始 XML `<f>=0` 核验）

### Quentin Liu (刘强) & Zhou Songyang (松阳洲)（SYSUCC / SYSU 7th / DMU & SYSU SLS｜C16 种子：`PMC12540834 (10.1038/s41467-025-64066-x)`）

#### C39-L1-01｜[**L1 铁证**] *Nature Aging* (2025-09-10) — `10.1038/s43587-025-00956-5`

- **标题**：Senescent-like border-associated macrophages regulate cognitive aging via migrasome-mediated induction of paracrine senescence in microglia.
- **标识与状态**：PMID `40931113` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Mengyan Hu, Xinmei Kang, Zhiruo Liu`；通讯/末作 `Liling Yuan, Quentin Liu, Zhengqi Lu, Wei Cai`
- **文件元数据与公式检查**：`MOESM16 & MOESM18 (.xlsx): creator='a707', lastModifiedBy='胡梦颜', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：Cross-protein 100% verbatim Source Data duplication in TWO separate panels (Cle-PARP9 == NAMPT [8/8] & γH2AX == Cle-PARP1 [27/27])
- **逐单元格硬证**：(1) MOESM16::Extended fig 6f (<f>=0): Cle-PARP9 (PBS & AIM, cols 9–10, R4:R7 = [0.952089, 0.759177, 1.10939, 1.227255] & [1.609676, 1.243438, 2.28811, 2.621125]) is 100.0% bit-for-bit identical across ALL 8/8 6-decimal cells to NAMPT (cols 12–13, R4:R7) — two completely different proteins! (2) MOESM18::Extended fig 7e (<f>=0): gh2ax (R4:R6 × 9 timepoints/conditions = 27/27 9-decimal cells, 0.996043512..6.22160548) is 100.0% bit-for-bit identical to Cle-PARP1 (R10:R12 × 9 cols = 27/27 cells)! Confirmed 2025-11 Author Correction (10.1038/s43587-025-00994-z) did NOT mention or correct Extended Data Fig. 6f or 7e.

#### C39-L1-02｜[**L1 铁证**] *Nature Structural & Molecular Biology* (2024-01-04) — `10.1038/s41594-023-01165-7`

- **标题**：Aurora kinase A-mediated phosphorylation triggers structural alteration of Rab1A to enhance ER complexity during mitosis.
- **标识与状态**：PMID `38177680` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Wei Zhang, Zijian Zhang, Yun Xiang`；通讯/末作 `Yidong Shen, Junjie Hu, Song Gao, Quentin Liu`
- **文件元数据与公式检查**：`MOESM12 (cols K/L <f>=0) & MOESM17 (all <f>=0)`（原始 XML `<f>` = **0**）
- **造假特征**：99 exact 9-decimal 3D-SIM ER-element length measurements transplanted verbatim from Mutant cells (Fig. 7a Mut #1 & #2) into Vehicle control cells (Extended Data Fig. 4b DMSO #1 & #2)
- **逐单元格硬证**：MOESM12::Source Data Fig. 7 (Fig. 7a Mut #1 col K [n=50] & Mut #2 col L [n=52]; ET-XML verified <f>=0 in cols K/L) vs MOESM17::Source Data ED Fig. 4 (Extended Data Fig. 4b DMSO #1 col C [n=60] & DMSO #2 col D [n=55]; <f>=0): 50/50 exact 9-decimal floats of Mut #1 (1.728078756, 0.938306711, 2.336700664, 0.459516865, 1.857373931, ...) appear in IDENTICAL order in DMSO #1, and 49/52 exact 9-decimal floats of Mut #2 (0.807395586, 1.030572837, 1.367156838, 1.265190994, 0.4504889, 2.696996825, ...) appear in IDENTICAL order (shifted by 2 rows) in DMSO #2; whereas Cells #3..#8 share 0/330 values, proving these are two distinct 8-cell experiments (Rab1A mutant vs MDA-MB-231 DMSO control), NOT a shared control dataset.

### Jun Cui (崔隽)（School of Life Sciences, Sun Yat-sen University｜C16 种子：`PMID 40108413 (10.1038/s43018-025-00937-y)`）

#### C39-L1-03｜[**L1 铁证**] *Nature Microbiology* (2023-04-20) — `10.1038/s41564-023-01357-3`

- **标题**：Modulation of virus-induced neuroinflammation by the autophagy receptor SHISA9 in mice.
- **标识与状态**：PMID `37081201` | 未撤稿 | 🟠 **Active Nature Microbiology Editor's Note（仍未撤稿）**
- **作者**：一作 `Yanyan Zheng, Liqiu Wang, Qingxiang Liu`；通讯/末作 `Sihui Cai, Shuai Yang, Shouheng Jin, Jun Cui`
- **文件元数据与公式检查**：`MOESM4 & MOESM24 (.xlsx): creator='zhengyy', lastModifiedBy='zhengyy', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：3 distinct mouse organs (heart/spleen/lung) 100% bit-exact across 8 genes (144 cells) + cross-gene exact integer/0.1-offset fabrication preserving 6 decimals + WT/KO verbatim swap (ccl7 vs ifng)
- **逐单元格硬证**：(1) MOESM4::figure 1 (Fig 1a, <f>=0): ALL 8 Shisa genes (Shisa2–Shisa9 × 6 replicates = 48 6-decimal cells) are 100.0% bit-for-bit identical across THREE completely different mouse organs: heart-/heart+ == spleen-/spleen+ == lung-/lung+ (144 cells total, e.g., Shisa2: -0.40832, -0.87779, -1.22162, -0.12139, -2.31977, 0.582171 repeated 3×!). (2) MOESM24::Extended Data 5 (<f>=0): ccl7 (R45:R48) vs ifng (R75:R78): R45->R75 5/6 identical with 1 exact -0.100000 edit (0.257127->0.157127); R46->R76 ALL 6/6 cells of ifng generated by adding exact integer/0.1 offsets (+4, +5.2, +4, +8, +10.9, +13) to ccl7 while preserving ALL 6 decimal digits (2.445281->6.445281, ..., 2.938337->15.938337); R47->R77 WT and KO literally SWAPPED verbatim ([1.385109, 1.647182, 1.510473] <-> [0.82932, 0.858565, 0.843816]); R48->R78 ALL 6/6 cells generated via exact integer/0.5 offsets (+1, +3, +1, +2, +3.5, +5) preserving all 6 decimal digits.

#### C39-L1-04｜[**L1 铁证**] *Nature Cardiovascular Research* (2023-08-11) — `10.1038/s44161-023-00314-x`

- **标题**：MCM8-mediated mitophagy protects vascular health in response to nitric oxide signaling in a mouse model of Kawasaki disease.
- **标识与状态**：PMID `39195969` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Meng Lin, Huifang Xian, Zhanghua Chen`；通讯/末作 `Jun Cui, Yuzhang Wu, Xiaoqiong Gu, Yuxia Zhang`
- **文件元数据与公式检查**：`44161_2023_314_MOESM4_ESM.xlsx: creator='Meng Lin', lastModifiedBy='Meng Lin', ALL 16 sheets <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：4 independent L1 signatures in one workbook: exact affine clone (SeV = 2.5×Unstimu + 15.36, 0.00e0 error), 8/8 fabricated midpoint 3rd replicates (ED_9a), exact integer-offset tail-locks across stimuli (ED_2e & Fig_2), & keyboard-smashed decimals (chi2=164.7)
- **逐单元格硬证**：MOESM4 (<f>=0 across ALL 16 sheets): (1) Extended_9 (ED_9d, R10:R15): ALL 6/6 replicates of SeV equal EXACT 2.5 × Unstimu + 15.36 with ZERO residual error (0.00e+00) to 5 decimal places (16.056->55.5, 14.2357->50.94925, 16.0774->55.5535, 13.2497->48.48425, 12.382->46.315, 19.679->64.5575)! (2) Extended_9 (ED_9a Nitric oxide, R4:R6): ALL 8/8 columns have Replicate 3 fabricated as the EXACT midpoint (Rep1 + Rep2)/2 to 6 decimals (e.g., (151.56015+126.8545)/2 = 139.207325, (803.50215+1002.147)/2 = 902.824575). (3) Extended_2 (ED_2e, R33 SeV vs R41 Poly(dA:dT), IFI16 sgRNA): ALL 6/6 replicates shifted by exact integers (-40, -40, -40, -100, -70, -80) preserving 6–7 decimal tails (65.826145->25.826145, 139.127578->39.127578) + keyboard-smashed decimals chi2=164.70 (P=7.83e-31). (4) Fig_2 (Fig. 2h vs 2i): SeV 10h Ctrl shifted by (-2, +1, -1) preserving 6–7 decimals (37.569485->35.569485), and SeV 16h MCM8 KO replicates are 233.875327, 253.875327 (+20), 243.875327 (+10) sharing exact .875327 tail!

#### C39-L1-05｜[**L1 铁证**] *Nature Metabolism* (2022-03-14) — `10.1038/s42255-022-00547-3`

- **标题**：Ifnar gene variants influence gut microbial production of palmitoleic acid and host immune responses to tuberculosis.
- **标识与状态**：PMID `35288721` | 未撤稿 | 🟠 **Active Nature Metabolism Editor's Note（仍未撤稿）**
- **作者**：一作 `Lingming Chen, Guoliang Zhang, Guobao Li`；通讯/末作 `Xinchun Chen, Baoxue Ge, Zheng W Chen, Gucheng Zeng (Jun Cui co-author)`
- **文件元数据与公式检查**：`MOESM17/MOESM10/MOESM5 (.xlsx): creator='chenlm', lastModifiedBy='WPS_1616468563', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：Exact integer-offset fabrication preserving 6–8 decimal places across Medium vs M.tb lysates (ED Fig. 6c vs 6e) + exact -0.10/-0.09 hand edits across Fig. 2b vs Fig. 6a
- **逐单元格硬证**：(1) MOESM17::Extended Data Fig.6 (<f>=0): ED Fig. 6c (Medium, C2..C7) vs ED Fig. 6e (M.tb lysates+BHI, C24..C29): IL-2 (R3): ALL 6/6 replicates shifted by exact integers (0, +1, +1, +5, +5, 0) preserving all 6 decimal digits (18.027943->19.027943, 17.028296->18.028296, 15.028649->20.028649); IL-4 (R4): 5/6 replicates shifted by (+1, 0, +3, 0, +4) preserving 6 decimals; IL-10 (R8): ALL 6/6 replicates shifted by (-2, 0, +3, 0, -0.6, -11) preserving ALL 8 decimal digits (12.59978619->10.59978619, 7.56823264->10.56823264, 20.59471091->9.59471091). (2) MOESM5::Fig.2b vs MOESM10::Fig.6a (<f>=0): Day 18 A. muciniphila values hand-edited by exact -0.100000 / -0.0900000 preserving 6–7 decimals (0.421828->0.321828, 0.4786615->0.3886615, 0.4757561->0.3757561).

#### C39-L1-06｜[**L1 铁证**] *Nature Communications* (2023-09-05) — `10.1038/s41467-023-41218-5`

- **标题**：AhR diminishes the efficacy of chemotherapy via suppressing STING dependent type-I interferon in bladder cancer.
- **标识与状态**：PMID `37670034` | PMCID `PMC10480448` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Zikun Ma, Zhiyong Li, Yize Mao`；通讯/末作 `Chen Wei, Jun Cui, Zhuowei Liu, Xiaoyu Liang`
- **文件元数据与公式检查**：`41467_2023_41218_MOESM10_ESM.xlsx: creator='Zikun Ma', lastModifiedBy='Zikun Ma', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：189/192 (98.4%) tumor-volume cells cloned verbatim across TWO DIFFERENT DRUG experiments (1-MT vs CH223191) with 3 minor hand-edits + exact 0.855437× linear scaling between distinct genes IFNB1 and IFNA4
- **逐单元格硬证**：(1) MOESM10::Fig 3 (Fig3J: sg GFP+Cis, sg GFP+Cis+1-MT, sg STING+Cis, sg STING+Cis+1-MT; 4 arms × 6 mice × 8 days = 192 cells) vs MOESM10::Fig 4 (Fig4Q: sg GFP+Cis, sg GFP+Cis+CH223191, sg STING+Cis, sg STING+Cis+CH223191; 192 cells) (<f>=0): 189 OF 192 CELLS (98.4%!), INCLUDING BOTH DIFFERENT-DRUG ARMS (IDO1 inhibitor 1-MT vs AhR inhibitor CH223191 across 6 mice × 8 timepoints Day 10–24), ARE 100.0% IDENTICAL, differing in ONLY 3 hand-edited cells (481.72->481.92, 481.92->476.12, 742.52->742.82)! (2) MOESM10::Fig 1 (Fig1P, <f>=0): ALL 6/6 biological replicates of IFNA4 (sg IFNAR1-1+Cis: 0.595404..1.528315) equal EXACT 0.855437 × IFNB1 (0.696024..1.786589), with every single ratio in [0.8554360, 0.8554376]!

#### C39-L1-07｜[**L1 铁证**] *Nature Communications* (2021-05-18) — `10.1038/s41467-021-23201-0`

- **标题**：Perfluoroalkyl substance pollutants activate the innate immune system through the AIM2 inflammasome.
- **标识与状态**：PMID `34006824` | PMCID `PMC8131593` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Li-Qiu Wang, Tao Liu, Shuai Yang`；通讯/末作 `Qing Bao, Guang-Hui Dong, Chun-Wei Li, Jun Cui`
- **文件元数据与公式检查**：`41467_2021_23201_MOESM4_ESM.xlsx: creator='ryota', lastModifiedBy='ryota', <f>=0 on all 12 affected sheets`（原始 XML `<f>` = **0**）
- **造假特征**：Systemic whole-paper fabrication of Replicate 3 as exact (Rep1 + Rep2)/2 + constant offset across 96 triplets spanning 13 separate figure sheets (P < 10^-300)
- **逐单元格硬证**：MOESM4 (<f>=0 across Fig 1–5 & Sup Fig 3–10): 96 independent n=3 biological-replicate triplets across 13 separate sheets (28 exact midpoints <1e-4 + 68 constant-offset midpoints <0.01) have Replicate 3 fabricated as (Rep1+Rep2)/2 + c: Sup Fig 8 (11 triplets, exact c=0: [54.14142, 44.84848, 49.49495], [10.90909, 13.06397, 11.98653], [47.48, 60.34, 53.91], [0.76, 2.17, 1.465]); Sup Fig 5 (6 triplets, exact c=0); Sup Fig 4 (3 exact c=0 + 3 c=+0.000125); Fig 1 (5/5 triplets all c=+0.000022); Fig 2 (c=+0.001021); Fig 3 (c=+0.005120 & +0.007500); Sup Fig 3 (3/3 c=+0.000139); Sup Fig 7 (20 triplets all c=+0.005000); Sup Fig 9 (16 triplets c=0 & +0.001220); Sup Fig 10 (4/4 c=+0.000124). Confirmed 2022 Author Correction (10.1038/s41467-022-33408-4) ONLY replaced a lung IHC image in Sup Fig 13b.

#### C39-L1-08｜[**L1 铁证**] *Journal of Clinical Investigation* (2024-12-02) — `10.1172/jci177924`

- **标题**：Palmitoylation acts as a checkpoint for MAVS aggregation to promote antiviral innate immune responses.
- **标识与状态**：PMID `39621307` | PMCID `PMC11601910` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Liqiu Wang, Mengqiu Li, Guangyu Lian`；通讯/末作 `Jing Cai, Zhe Cai, Yaoxing Wu, Jun Cui`
- **文件元数据与公式检查**：`jci-134-177924-s010.xlsx: creator='Li-Qiu Wang', lastModifiedBy='Li-Qiu Wang', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：Verbatim intra-column single-cell FRET efficiency block duplication in BOTH arms of Fig 3D (inflating single-cell sample size n)
- **逐单元格硬证**：jci-134-177924-s010.xlsx::Fig 3D (<f>=0, single-cell FRET efficiency, n=14 cells per group): (1) +SeV arm (col 2, R3:R16): 5 consecutive 3-decimal single-cell values R6:R10 = [0.467, 0.262, 0.318, 0.857, 0.313] are duplicated verbatim in R11:R15 = [0.467, 0.262, 0.318, 0.857, 0.313] (probability < 10^-14)! (2) -SeV arm (col 1, R3:R16): 3 consecutive 3-decimal single-cell values R3:R5 = [0.336, 0.048, 0.095] are duplicated verbatim in R6:R8 = [0.336, 0.048, 0.095]! Note: Same #1 first author (Liqiu Wang) as C39-L1-07 (Nat Commun 2021) & #2 co-first of C39-L1-03 (Nat Microbiol 2023).

#### C39-L1-09｜[**L1 铁证**] *eLife* (2025-05-27) — `10.7554/elife.100601`

- **标题**：Phase transition of WTAP regulates m6A modification of interferon-stimulated genes.
- **标识与状态**：PMID `40424294` | PMCID `PMC12113268` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Sihui Cai, Jie Zhou, Xiaotong Luo`；通讯/末作 `Chenqiu Zhang, Shouheng Jin, Jian Ren, Jun Cui`
- **文件元数据与公式检查**：`elife-100601-fig1-data1.xlsx & elife-100601-fig2-data3.xlsx: creator='Natalie Choi', lastModifiedBy='Natalie Cai', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：Two separate Source Data workbooks duplicate entire 45-point and 101-point 6-decimal FRAP single-cell fluorescence recovery traces verbatim (146/146 exact cells)
- **逐单元格硬证**：(1) elife-100601-fig1-data1.xlsx::g (<f>=0, IFN-β FRAP recovery curves): col 21 == col 22 across ALL 45/45 timepoints to 6 decimal places (1, 0.559411, 0.632317, 0.636172, 0.654399, 0.724851, 0.607431, 0.606379, 0.808272, ...). (2) elife-100601-fig2-data3.xlsx::g (<f>=0, 5ST-D FRAP recovery curves): col 11 == col 12 across ALL 101/101 non-empty timepoints to 6 decimal places (1, 0.303937, 0.334646, 0.361417, 0.349606, ...).

#### C39-L2-01｜[**L2 异常（保守定级）**] *Science Advances* (2018-05-02) — `10.1126/sciadv.aar2824`

- **标题**：Broad and diverse mechanisms used by deubiquitinase family members in regulating the type I interferon signaling pathway during antiviral responses.
- **标识与状态**：PMID `29732405` | PMCID `PMC5931765` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Qingxiang Liu, Yaoxing Wu, Yunfei Qin`；通讯/末作 `Jiajia Hu, Weihong Xie, F Xiao-Feng Qin, Jun Cui`
- **文件元数据与公式检查**：`aar2824_TableS1.xlsx: <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：Exact 6-timepoint 9-decimal row duplication between adjacent distinct genes (USP25 == USP26) in one stimulation arm (classified conservatively as L2 pending original Ct verification)
- **逐单元格硬证**：aar2824_TableS1.xlsx::Sheet1 (cols 18–23, 3rd stimulation arm, <f>=0): R27 (USP25) and R28 (USP26) share ALL 6 timepoints (0, 12, 15, 18, 21, 24 h) identically to 9 decimal places: [1, 1.777685362, 1.453972517, 1.404444876, 1.925188886, 2.928171392], whereas arms 1 and 2 differ completely. Conservatively graded L2 as an isolated 1-row adjacent copy-paste anomaly.

### Andy Peng Xiang (项鹏)（Zhongshan School of Medicine, Sun Yat-sen University｜C16 种子：`PMC11653701 (10.1002/advs.202404994)`）

#### C39-L1-10｜[**L1 铁证**] *Nature Communications* (2020-10-15) — `10.1038/s41467-020-19042-y`

- **标题**：Transplantation of hPSC-derived pericyte-like cells promotes functional recovery in ischemic stroke mice.
- **标识与状态**：PMID `33060592` | PMCID `PMC7566513` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Jiaqi Sun, Yinong Huang, Jin Gong`；通讯/末作 `Xiaoping Li, Wei Zhang, Andy Peng Xiang, Weiqiang Li`
- **文件元数据与公式检查**：`41467_2020_19042_MOESM8_ESM.xlsx: creator='sunjiaqi', lastModifiedBy='lwq', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：100% verbatim 4/4 replicate duplication (5 decimal places) between two distinct cell types (+CNC PCs vs +HBVPs) in Figure 5j transcytosis assay
- **逐单元格硬证**：MOESM8::Figure 5 (Figure 5j Transcytosis of Alexa 488-tagged 10-kDa dextran across HBMECs, R51:R54, <f>=0): ALL 4/4 biological replicates of +CNC PCs (hPSC-derived neural crest pericyte-like cells: [46.93343, 42.85069, 41.48135, 45.2895]) are 100.0% bit-for-bit identical to +HBVPs (primary human brain vascular pericytes: [46.93343, 42.85069, 41.48135, 45.2895]), reported alongside HBMECs control ([111.0469, 97.42209, 92.33493, 99.1961]) to claim equivalent barrier function between engineered CNC PCs and primary HBVPs.

#### C39-L2-02｜[**L2 异常（保守定级）**] *Nature Communications* (2025-03-26) — `10.1038/s41467-025-58275-7`

- **标题**：Evolutionary divergence in CTCF-mediated chromatin topology drives transcriptional innovation in humans.
- **标识与状态**：PMID `40140405` | PMCID `PMC11947266` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Xia Wu, Dan Xiong, Rong Liu`；通讯/末作 `Wenjun Xin, Tianyun Wang, Andy Peng Xiang, Zhonghui Tang`
- **文件元数据与公式检查**：`41467_2025_58275_MOESM8_ESM.xlsx: <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：2 exact 12-replicate cross-species RNA-seq rows assigned to conflicting gene/loop entries in Fig. 4m (conservatively graded L2 as likely table-join/paste error)
- **逐单元格硬证**：MOESM8::Fig. 4 (Fig. 4m, 4 primate species × 3 replicates = 12 9-decimal floats, <f>=0): (1) R53 (Gained | LY86) == R141 (Lost | LPIN1): ALL 12/12 values identical (12.88852212, 12.95870559, ..., 10.78988914), contradicting R52 (Gained | LPIN1 = 19.41035037, ...). (2) R87 (Gained | SLC17A9) == R167 (Lost | SFXN2): ALL 12/12 values identical. Conservatively classified L2 (erratum-grade bioinformatics table join error).

### Weian Zeng (曾维安) & Handong Ouyang (欧阳汉栋)（SYSUCC / Sun Yat-sen Memorial Hosp Anesthesiology｜C16 种子：`PMC13691123 (10.1038/s41467-026-77923-0)`）

#### C39-L1-11｜[**L1 铁证**] *Communications Biology* (2023-07-17) — `10.1038/s42003-023-05106-4`

- **标题**：Selective activation of AKAP150/TRPV1 in ventrolateral periaqueductal gray GABAergic neurons facilitates conditioned place aversion in male mice.
- **标识与状态**：PMID `37460788` | PMCID `PMC10352381` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Xiaohui Bai, Kun Zhang, Chaopeng Ou`；通讯/末作 `Jingxiu Huang, Handong Ouyang, Minghui Cao, Wan Huang`
- **文件元数据与公式检查**：`42003_2023_5106_MOESM4_ESM.xlsx: ALL 8 sheets <f>=0 (EXACT same first/senior authors as C16/Lab 4 Seed 10.1038/s41467-026-77923-0!)`（原始 XML `<f>` = **0**）
- **造假特征**：40/40 velocity measurements duplicated verbatim across two distinct genetic cohorts (S2-D vs S2-H) + 20/20 Pinch Post-test Control values reused verbatim as Morphine Pre-test Control (Fig 1f vs Fig 1i)
- **逐单元格硬证**：(1) MOESM4::Supplementary Figure 2 (<f>=0): ALL 40/40 locomotor velocity measurements (20 mice × Pre-virus & Post-virus, R12:R13 vs R23:R24) are 100.0% identical between S2-D (AKAP150 flox mice + CMV-EGFP: Pre=[2.4, 3.2, 2.9, 2.7, ..., 2.6], Post=[2.2, 2.5, 1.9, 2.5, ..., 2.9]) and S2-H (Vgat1-shRNA-NC + Vgat1-TRPV1-shRNA: Pre=[2.4, 3.2, 2.9, 2.7, ..., 2.6], Post=[2.2, 2.5, 1.9, 2.5, ..., 2.9]) — two completely different genetic mouse cohorts and viral constructs! (2) MOESM4::Figure 1 (<f>=0, caption verified in PMC10352381): ALL 20/20 compartment-time values (10 mice × chambers a & b) of Fig. 1f Control (Post-test Pinch CPA: a=[433, 478, 550, 549, 439, 295, 466, 225, 527, 501]) are 100.0% identical to Fig. 1i Control (Pre-test Morphine Withdrawal CPA); additionally, 3 Morphine Post-test mice (#1=694, #5=717, #7=627) exactly match Pinch Post-test mice (#1, #5, #7).

#### C39-L1-12｜[**L1 铁证**] *Journal of Clinical Investigation* (2024-02-06) — `10.1172/jci174847`

- **标题**：METTL14-mediated m6A epitranscriptomic modification contributes to chemotherapy-induced neuropathic pain by stabilizing GluN2A expression via IGF2BP2.
- **标识与状态**：PMID `38319733` | PMCID `PMC10940092` | 未撤稿 | 🔴 **零 Editor's Note（完全未被标记！）**
- **作者**：一作 `Weicheng Lu, Xiaohua Yang, Weiqiang Zhong`；通讯/末作 `Weian Zeng, Junting Huang, Huijie Ma, Jingdun Xie`
- **文件元数据与公式检查**：`jci-134-174847-s178.xlsx: creator='weicheng lu', lastModifiedBy='weicheng lu', <f>=0`（原始 XML `<f>` = **0**）
- **造假特征**：3 consecutive behavioral test days 100% identical across all 13 rats (39/39 cells in Fig. 4D PCX+siMETTL14) + Rats 1–4 copied verbatim into Rats 5–8 across 4–5 days in SAL & SAL+siNC + duplicate multi-day rows in Fig. 4B & Fig. 6H
- **逐单元格硬证**：(1) jci-134-174847-s178.xlsx::Fig. 4D (Cold allodynia, <f>=0): In PCX+siMETTL14 (n=13 rats, C67:C79), ALL 13/13 individual rat scores are 100.0% IDENTICAL across THREE separate testing days: Day 4 == Day 7 == Day 10 = [0, 4, 2, 6, 0, 1, 1, 6, 6, 7, 8, 5, 3] (39/39 cells)! (2) In the same sheet Fig. 4D, Group SAL (n=10) has Rats 1–4 == Rats 5–8 on ALL 5/5 testing days (20/20 cells: Day -3 [1,0,0,1], Day 0 [0,0,0,1], Day 4 [0,1,1,0], Day 7 [0,0,1,1], Day 10 [0,1,0,1]), and Group SAL+siNC (n=10) has Rats 1–4 == Rats 5–8 on 4/5 days (16/16 cells: Day -3/0 [0,1,1,2], Day 4 [2,1,0,0], Day 7 [1,1,0,0]), while PCX contains excluded-outlier asterisks ('2*','6*','9*'). (3) Additional full-group cross-day row duplicates in Fig. 4B (R4==R5, 10/10 rats) and Fig. 6H (R6==R7, 10/10 rats).

---

## 二、关键人脉与跨论文连环造假模式（Cross-Paper Signature Analysis）

1. **崔隽课题组（Lab 2）多篇连环一作重合**：
   - **王丽秋（Liqiu Wang / Li-Qiu Wang）**同时为 3 篇 L1 论文核心第一/共同一作：`10.1038/s41467-021-23201-0`（*Nat Commun* 2021 一作，13 张表 96 组第 3 复孔按 `(R1+R2)/2+c` 伪造）、`10.1038/s41564-023-01357-3`（*Nat Microbiol* 2023 共一，三器官 144 格全同 + 整数保尾数偏移）、`10.1172/jci177924`（*JCI* 2024 一作，`creator='Li-Qiu Wang'`，双臂单细胞 FRET 整段复制）。
   - **连广宇（Guangyu Lian）**串联 C16 种子 *Nature Cancer* 2025（共一）与 *JCI* 2024（三作）；**蔡思慧（Sihui Cai）+ 金寿恒（Shouheng Jin）**串联 *Nature Microbiology* 2023（已挂 Editor's Note）与 *eLife* 2025（双文件 146 格 FRAP 曲线逐位复制）。
   - **崔隽组已挂出 3 份 Nature Portfolio Editor's Note**（*Nat Cancer* 2025、*Nat Microbiol* 2023、*Nat Metab* 2022），另有 **5 篇 L1 至今完全无期刊警示**（*Nat Cardiovasc Res* 2023、*Nat Commun* 2023、*Nat Commun* 2021、*JCI* 2024、*eLife* 2025）及 13 篇 PubMed 勘误记录。
2. **欧阳汉栋 / 曾维安麻醉科团队（Lab 4）同一核心作者组双连击**：
   - **`Xiaohui Bai, Kun Zhang, Chaopeng Ou` + `Handong Ouyang`** 既是 C16/Lab 4 种子 *Nature Communications* 2026（`Rheobase = 0.500 × Firing` 违背神经电生理常识）的核心班底，也是本次新捕获的零警示 *Communications Biology* 2023（跨基因型 40/40 速度复制 + Pinch 试验后对照当 Morphine 试验前对照）的同一班底。
3. **刘强（Lab 1） vs 松阳洲严格解耦**：
   - 松阳洲 22/22（100.0%）CLEAN，彻底洗清连带嫌疑；刘强课题组则出现 2 篇零警示 Nature 子刊 L1（*Nat Aging* 2025 + *NSMB* 2024），叠加 1 篇 2025-12-31 官方调查撤稿（*Oncotarget* 2016）及 18 篇 PubMed 勘误。

---

## 三、`statcheck`、GEO/SRA 实时活性与零误报门禁排除记录（诚实记录 CLEAN 分母）

- **GEO/SRA 实时在线核验**：从 366 篇 OA 全文 XML 中共提取 **215 个唯一 `GSE` 登录号**，经 NCBI GDS API 逐一核验，**215 / 215（100.0%）全部公开在线可用（0 个死链/未释放数据）**。
- **`statcheck` 全文统计学核验**：对全部 366 篇全文 XML 运行 `stat_forensics.py :: run_statcheck`，唯一触发决策误差告警的 `10.1038/s41467-021-21731-1`（`F(2,25)=1.112; P=0.0171`）经回查 `Fig. 3l` Day 14 原始 Source Data 复算单因素 ANOVA 得 $F(2,25)=6.8048, P=0.00437$，证实原文 `F=1.112` 为两因素 RM-ANOVA 跨天主效应、而 `P=0.0171/0.0074` 为 Day 14 事后检验——**确认为误报并诚实排除**！
- **14 项典型人工核验排除记录（全部归入 CLEAN 分母）**：

| 课题组 | DOI | 期刊 | 人工核验排除原因（良性机制） |
| :--- | :--- | :--- | :--- |
| Lab 1 | `10.1038/s41418-025-01657-7` | Cell Death Differ (2026) | Shared KMT2D expression column across the same 35 lung cancer cell lines correlated against Osimertinib vs Gefitinib IC50 (benign). |
| Lab 1 | `10.1038/s41392-025-02159-1` | STTT (2025) | Same metagenomic abundance row of s__Akkermansia_muciniphila plotted in both Fig 2d heatmap and Fig 2e relative abundance panel (benign). |
| Lab 1 | `10.1093/carcin/bgx099` | Carcinogenesis (2017) | LC-MS/MS proteomics calc. pI and MW [kDa] software output columns (benign Proteome Discoverer output). |
| Lab 1 | `10.1186/s12935-021-01975-z & 02127-z` | Cancer Cell Int (2021) | Cross-paper match is the same annotated clinical lung cancer cohort (SampleID 3439, 3338, 3284... OS_month) analyzed in two follow-up studies. |
| Lab 1 | `10.1038/s41556-025-01809-4` | Nat Cell Biol (2025) | Fig 2c DEXDc/HELICc are co-occurring helicase domains in the exact same RNA helicase proteins (benign domain percentage table). |
| Lab 1 | `10.1038/s41467-020-16880-8` | Nat Commun (2020) | r=1.000 in Fig 7b is driven by 1 single high-leverage outlier (19,710 vs 0.5–1.8); remaining points uncorrelated. |
| Lab 1 | `10.1038/s41467-022-32957-y` | Nat Commun (2022) | MOESM8_ESM.xlsx and _2.xlsx were two copies from Nature+S3 with slightly different metadata; internal Fig 6 r=0.99999 driven by 100/200/300 concentration column. |
| Lab 1 | `10.1038/s41556-023-01165-1` | Nat Cell Biol (2023) | MAGeCK CRISPR screen RRA p-value / FDR discretization (0.99995, 0.99947) in Lib_A/Lib_B. |
| Lab 2 | `10.1038/s41564-025-02107-3` | Nat Microbiol (2025) | Extended Fig. 3b & 3c col 1 is a shared time axis (1.306, 7.788, 14.260, 20.861... min) for two paired Seahorse traces. |
| Lab 2 | `10.1016/j.bioactmat.2025.11.035` | Bioact Mater (2026) | Shared baseline RNA-seq count vectors across Fig 3D/3E (with vs without rRNA) and Fig 3I/4I reference arm. |
| Lab 3 | `10.1038/s43587-024-00613-3` | Nat Aging (2024) | Repeating rational decimals (/7, /19, /23) from integer cell-proportion denominators & IEEE-754 float tails (...999999). |
| Lab 3 | `10.1093/humrep/deae199` | Hum Reprod (2024) | Ratio 1.44270 = 1/ln(2) converting natural-log FC to log2FC; tiny scRNA-seq p-value leading zeros caused D5 chi2 inflation. |
| Lab 4 | `10.1038/s41467-021-21731-1` | Nat Commun (2021) | STATCHECK FALSE POSITIVE DISPROVED: Recomputing one-way ANOVA on Fig. 3l Day 14 raw Source Data yields F(2,25)=6.8048, P=0.00437 (consistent with post-hoc P=0.0171/0.0074); printed F=1.112 is the overall 2-way RM-ANOVA group main effect across Days 0–14. Fig. 5o duplicates are 0.0225 pA patch-clamp ADC quantization steps. |
| Lab 4 | `10.3389/fnins.2022.994575 & fpsyt.2022.1004945` | Frontiers (2022) | GO/KEGG enrichment p-value vs Benjamini-Hochberg FDR constant-ratio scaling. |

---

## 四、付费墙待补审计队列（`need_institutional_pdf.csv`）与优先核查建议

- 四大课题组共登记 **131 篇**无开放 PMCID 且非开放 ESM 的去重付费墙论文（其中 **HIGH 优先级高影响期刊 56 篇**，STANDARD 75 篇），已完整写入 `need_institutional_pdf.csv`。
- **最紧迫优先行动建议**：
  1. **最高优先级：中山大学生命科学学院崔隽课题组（Lab 2）**：7/20（35.0%）开放 Excel 论文确认为 L1 铁证（含种子共 8 篇，5 篇零 Editor's Note），其中 `10.1038/s41467-021-23201-0`（96 组伪造中点复孔）、`10.1038/s44161-023-00314-x`（4 重造假含精确 `2.5x+15.36` 仿射克隆）、`10.1038/s41467-023-41218-5`（1-MT 与 CH223191 跨药 189/192 肿瘤曲线克隆）均为无懈可击的 L1 核弹级证据；建议同步对 `need_institutional_pdf.csv` 中崔隽组 28 篇付费墙论文（含 *Immunity* / *Mol Cell* / *Cell* 子刊等）进行机构权限补充图像+数据核查。
  2. **高优先级：曾维安 / 欧阳汉栋麻醉科团队（Lab 4）与刘强课题组（Lab 1）**：重点核查 4 篇完全无警示的新 L1 论文（`10.1038/s42003-023-05106-4`、`10.1172/jci174847`、`10.1038/s43587-025-00956-5`、`10.1038/s41594-023-01165-7`）。
