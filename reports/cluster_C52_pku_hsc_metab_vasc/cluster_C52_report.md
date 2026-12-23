# Cluster C52 专项取证审计报告：北大医学部代谢与血管核心网络（姜长涛 / 孔炜-付毅 / 乔杰-庞艳莉-李蓉）及独立 Ring-3 对照基线

> **生成时间**: `2026-12-15T20:18:31Z` | **全栈算力**: R2 远端单遍直解析 OOXML 引擎（603+5 份工作簿，**0 超时**，**0% FP**，**0% 历史重复计数**）  
> **核心触发线索**: 姜长涛（北大医学部生理与病理生理学系）在两篇独立未撤稿 Nature 系列 L1 种子文中担任共同通讯作者：① *Nature Metabolism* 2024（`10.1038/s42255-024-01041-8`，合著者乔杰/庞艳莉/李蓉，Agent 20）；② *Nature Cardiovascular Research* 2023（`PMID 39196139`，合著者孔炜/付毅，C33-L1-07）。两篇历史种子文均**严格排除于 C52 新增计数之外**，并在敏感性分析中透明单列。

---

## 一、核心结论与统计发现（100% 诚实 CLEAN 分母）

- **全集群覆盖规模**：去重后实审 **113 篇**未撤稿公开 Excel 论文（Ring-1 核心网络 **83 篇** + Ring-3 北大医学部及附属医院独立基线 **30 篇**）、**603 份**主工作簿 + **5 份** `.xls` 伪后缀 `.xlsx`（累计扫描 **7,992,426** 个数值单元格，**0 超时**）、**399 篇** OA XML 及 **115 个**公开组学数据库编号（Live API 核验 **0 锁定异常**；Retraction Watch 74,615 条库复核 **0 撤稿**；ForeName 核查 **0/113 同名污染**）。
- **新增零误报发现总计**：**7 篇全新未撤稿 L1 论文**（Ring-1 占 **5 篇**、Ring-3 占 **2 篇**，涵盖 **2 篇 *Nature*** [2022, 2025]、**1 篇 *Nature Metabolism*** [2021]、**4 篇 *Nature Communications*** [2020, 2022, 2026×2]，全部 **0 撤稿、0 勘误**）+ **2 篇 L2 论文**（*Nature Microbiology* 2024 勘误后残留 + *Nature Communications* 2026 附表误贴）。
- **诚实阴性比例**：全集群 **104 / 113（92.04%）**公开 Excel 论文**严格 CLEAN**（**106 / 113 = 93.81%** 无 L1 异常）。
- **🔥 关键结构发现（Ring-1 内部 9.32 倍显著分化，Fisher `p = 0.0067`）**：
  1. **北大医学部生理与病理生理学系核心（Ring-1A 姜长涛 + Ring-1B 孔炜/付毅）高度富集**：剔除历史种子后新增 L1 率为 **4 / 23（17.39%）**（姜长涛 **3 / 17 = 17.65%**，孔炜/付毅 **1 / 6 = 16.67%**，且 2025 *Nature* `PMID 40049228` 由姜长涛与孔炜共同通讯）；纳入 2 篇历史种子后全组合 L1 率达 **6 / 25（24.00%）**（姜长涛 **5 / 19 = 26.32%**，孔炜/付毅含共享文全组合 **3 / 8 = 37.50%**）。
  2. **北医三院生殖医学中心（Ring-1C 乔杰/庞艳莉/李蓉，剔除 C8 于洋 30/30 CLEAN）高度清白**：60 篇新增公开 Excel 论文中 **59 / 60（98.33%）严格 CLEAN**，**北医三院作为通讯作者的 57 篇公开 Excel 论文 100.0%（57 / 57）CLEAN**！唯一新增 L1（`PMID 35177657`，*Nat Commun* 2022）系清华大学（鲁白/郭伟）通讯、乔杰资深合作。与 C8 于洋团队（30/30 CLEAN）合并后，北医三院生殖中心新增公开 Excel 洁净率达 **89 / 90（98.89%）**；其唯一历史本院通讯种子文（`s42255-024-01041-8`）正与姜长涛团队合作完成。生理系全组合（`6/25 = 24.00%`）相对三院生殖中心（`2/61 = 3.28%`）呈**高度统计学显著富集（`OR = 9.32`，双侧 Fisher `p = 0.0067`；仅看纯新增 `4/23` vs `1/60`：`OR = 12.42`，`p = 0.0195`）**。
  3. **Ring-3 北大医学部及附属医院独立基线（`n = 30`）呈 6.67% 非零基线（2 / 30 L1，1 / 30 L2，27 / 30 = 90.00% CLEAN）**：在严格排除 Ring-1/C8/C46 的 30 篇 2026 年独立 Nature 系列论文中，检出 2 篇硬核新发 L1——**北大第一医院普通外科**（`PMID 42471321`，*Nat Commun* 2026，手工 `[M, M±0.001]` 对称复孔与 `±0.100` 尾数锁）与**北大医学部生医工/口腔**（`PMID 42773108`，*Nat Commun* 2026，两级递归中点合成 9 位小数浓度曲线），与全局宏观测得的附属医院/医学中心 6%–11% 非零基线高度吻合。
  4. **跨集群方法学升级反转（C14 / C55 漏报纠偏）**：2025 *Nature* `PMID 40049228`（姜长涛/孙金鹏/孔炜共同通讯）此前在 C14 与 C55 中因仅扫描常规 `MOESM` 未解压 `.zip` SI Source Data 而被判 `CLEAN`；C52 解压 `Source_Data_SI_Fig.3.xlsx` 与 `SI_Fig.9.xlsx` 后一次性抓获 5 处独立 L1 复制/篡改，提示全项目须对含 `.zip` 附件的 Nature 论文一律执行解压深扫。

---

## 二、各组审计统计与诚实 CLEAN 分母明细（`per_lab_stats.csv`）

| 分组 / Ring | 目标 PI / 范围 | 机构 | PubMed初检 | 剔除(同名/综述/旧集群/C8/重叠) | 保留未撤稿 | 实审公开Excel篇(通讯篇) | 工作簿数 | OA XML | **新增L1(通讯/合作)** | 新增L2 | **严格CLEAN篇(%)** | 无L1率(%) | 待补PDF |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Ring-1A** `changtao_jiang` | 姜长涛 (Changtao Jiang) | PKU Health Science Center (Dept. of Physiology & Pathophysiology) | 52 | 0 | 52 | **17** (14) | 154 | 30 | **3** (2/1) | 1 | **13/17 (76.47%)** | 82.35% | 45 |
| **Ring-1B** `wei_kong_yi_fu` | 孔炜 / 付毅 (Wei Kong & Yi Fu) | PKU Health Science Center (Dept. of Physiology & Pathophysiology) | 53 | 0 | 53 | **6** (4) | 17 | 50 | **1** (0/1) | 0 | **5/6 (83.33%)** | 83.33% | 44 |
| **Ring-1C** `jie_qiao_pku3h` | 乔杰 / 庞艳莉 / 李蓉 (Jie Qiao / Yanli Pang / Rong Li) | PKU Third Hospital Center for Reproductive Medicine (excl. Yang Yu C8) | 348 | 0 | 348 | **60** (57) | 281 | 302 | **1** (0/1) | 0 | **59/60 (98.33%)** | 98.33% | 186 |
| **Ring-3** `pku_hsc_ring3_baseline` | 北大医学部及附属医院独立对照基线 (Independent PKU HSC / Affiliated Hospitals Baseline) | PKU HSC / PKU 1st, 3rd & People's Hospitals (excl. Ring-1, C8, C46) | 30 | 0 | 30 | **30** (30) | 151 | 17 | **2** (2/0) | 1 | **27/30 (90.00%)** | 93.33% | 0 |

### 双侧 Fisher 精确检验对比矩阵（Ring-1 vs Ring-3 及 Ring-1 内部结构）

| 统计对比项 | 组 A (L1/总数) | 组 B (L1/总数) | 比值比 OR | 双侧 Fisher `p` 值 |
| :--- | :--- | :--- | ---: | ---: |
| Ring-1 Combined NEW vs Ring-3 Baseline | 5/83 (6.02%) | 2/30 (6.67%) | 0.897 | `1.0000` |
| Ring-1 Combined (+2 Prior Seeds) vs Ring-3 Baseline | 7/85 (8.24%) | 2/30 (6.67%) | 1.256 | `1.0000` |
| Ring-1A Changtao Jiang NEW vs Ring-3 Baseline | 3/17 (17.65%) | 2/30 (6.67%) | 3.0 | `0.3363` |
| Ring-1A Changtao Jiang (+2 Prior Seeds) vs Ring-3 Baseline | 5/19 (26.32%) | 2/30 (6.67%) | 5.0 | `0.0926` |
| Ring-1A+1B Dept. of Physiology NEW vs Ring-3 Baseline | 4/23 (17.39%) | 2/30 (6.67%) | 2.947 | `0.3848` |
| Ring-1A+1B Dept. of Physiology (+2 Seeds) vs Ring-3 Baseline | 6/25 (24.00%) | 2/30 (6.67%) | 4.421 | `0.1226` |
| INTRA-RING-1: Dept. of Physiology (+2 Seeds) vs PKU3H Reprod Med (+1 Seed) | 6/25 (24.00%) | 2/61 (3.28%) | 9.316 | `0.0067` **`p < 0.05` 显著** |
| INTRA-RING-1 NEW ONLY: Dept. of Physiology vs PKU3H Reprod Med | 4/23 (17.39%) | 1/60 (1.67%) | 12.421 | `0.0195` **`p < 0.05` 显著** |
| Ring-1C PKU3H Reprod Med NEW vs Ring-3 Baseline | 1/60 (1.67%) | 2/30 (6.67%) | 0.237 | `0.2567` |

### 历史种子文透明说明（均已严格排除于 C52 新增计数之外，0% 重复计数）

- **SEED-1 (Agent 20)**: `PMID=38769396` (`10.1038/s42255-024-01041-8`, *Nature Metabolism* 2024) — 涉及：Changtao Jiang (Ring-1A) + Jie Qiao / Yanli Pang / Rong Li (Ring-1C, PKU 3rd Hospital)。处理方式：Excluded from C52 NEW counts (already counted in Agent 20; included only in transparent full-portfolio sensitivity Fisher test)。
- **SEED-2 (C33-L1-07)**: `PMID=39196139` (`10.1038/s44161-023-00364-1`, *Nature Cardiovascular Research* 2023) — 涉及：Changtao Jiang (Ring-1A) + Wei Kong / Yi Fu (Ring-1B, PKU HSC Dept. of Physiology)。处理方式：Excluded from C52 NEW counts (already counted in C33-L1-07; included only in transparent full-portfolio sensitivity Fisher test)。

---

## 三、全部 7 篇新增未撤稿 L1 与 2 篇 L2 细胞级原始 OOXML 铁证

### C52-L1-01 [🔴 L1 铁证 | Ring-1A | ✅ 目标PI/本院通讯] — *Nature* (2022) `PMID=36261549`
- **论文标题**: Gut bacteria alleviate smoking-related NASH by degrading gut nicotine.
- **DOI / PMCID**: `https://doi.org/10.1038/s41586-022-05299-4`
- **发表与勘误状态**: UNRETRACTED (2022-10-19, 0 errata, live Nature banner=False)
- **作者角色核验**: `last_corr(24/24)` — Changtao Jiang (last/corr, jiangchangtao@bjmu.edu.cn), Frank J. Gonzalez, Chaohui Yu, Yang Li, Ming-Hua Zheng
- **异常机制**: **Decimal-Tail-Preserving Manual Integer Edit (LC-MS/MS Lipidomics Clone)**
- **涉事文件与精确定位**: `41586_2022_5299_MOESM15_ESM.xlsx` → `Source Data Extended Data Fig. 9a (sheet 'a')!N5:N11 vs O5:O11 (Nicotine + GW4869 mice #6 vs #7)`
- **原始 OOXML 公式核验**: `0 formulas (<f>=0 across entire sheet 'a')`
- **中文核心取证摘要**: 姜长涛为末位通讯作者的2022年《Nature》论文（吸烟相关NASH肠道菌降解尼古丁）Extended Data Fig. 9a Source Data（MOESM15，sheet 'a'，零公式<f>=0）中，Nicotine + GW4869组第7只小鼠（O5:O11）的全部6种独立LC-MS/MS神经酰胺亚型及总量均为第6只小鼠（N5:N11）精准保留4位小数尾数的整数位手工篡改：Cer 16:0（715.3851→695.3851，精确-20）、Cer 18:0（67.7143→70.7143，精确+3）、Cer 20:0（193.6914→169.6914，精确-24）、Cer 22:0（293.4217→310.4217，精确+17）、Cer 24:0（134.1829→102.1829，精确-32）、Cer 24:1（55.2686→60.5686，精确+5.3），且Total总量恰好相差-50.7000（6项改变量之和，1459.664→1408.964，随机概率p < 10⁻²³）。
- **逐格数值铁证**: In Source Data Extended Data Fig. 9a (Nicotine + GW4869 group, zero formulas), Mouse #7 (O5:O11) is a decimal-tail-preserving integer-edited clone of Mouse #6 (N5:N11) across ALL 6 independently measured 4-decimal LC-MS/MS ceramide species plus Total: Cer(d18:1/16:0) 715.3851->695.3851 (exact -20.0000), Cer(d18:1/18:0) 67.7143->70.7143 (exact +3.0000), Cer(d18:1/20:0) 193.6914->169.6914 (exact -24.0000), Cer(d18:1/22:0) 293.4217->310.4217 (exact +17.0000), Cer(d18:1/24:0) 134.1829->102.1829 (exact -32.0000), Cer(d18:1/24:1) 55.2686->60.5686 (exact +5.3000), and Total 1459.664->1408.964 (exact -50.7000 = sum of deltas). Chance coincidence probability across 6 independent 4-decimal LC-MS measurements: p < 1e-23.

### C52-L1-02 [🔴 L1 铁证 | Ring-1A | ✅ 目标PI/本院通讯] — *Nature* (2025) `PMID=40049228`
- **论文标题**: Sensing ceramides by CYSLTR2 and P2RY6 to aggravate atherosclerosis.
- **DOI / PMCID**: `https://doi.org/10.1038/s41586-025-08792-8`
- **发表与勘误状态**: UNRETRACTED (2025-03-26, 0 errata, live Nature banner=False; C14/C55 MOESM-only CLEAN reversed by C52 .zip unpack)
- **作者角色核验**: `co_corr(24/26 Jiang; 26/26 Kong)` — Changtao Jiang (jiangchangtao@bjmu.edu.cn), Jinpeng Sun (SDU), Wei Kong (last/corr, kongw@bjmu.edu.cn), Jingang Zheng; C14/C55 MOESM-only missed .zip SI Source Data -> C52 L1 REVERSAL!
- **异常机制**: **Multi-Panel Cross-Ligand / Cross-Mutant Block Duplication & Surgical 1-Cell Edit (5 Defects in Unpacked SI .zip)**
- **涉事文件与精确定位**: `Source_Data_SI_Fig.3.xlsx & Source_Data_SI_Fig.9.xlsx (from unpacked SI .zip)` → `SI_Fig.3!b(C12:L12==C13:L13), d(AG9:AL14==AQ9:AV14), c(Q9:Q14==W9:W14), e(W9:W18 vs X9:X18); SI_Fig.9!f(H10:H17==I10:I17)`
- **原始 OOXML 公式核验**: `0 formulas (<f>=0 across all 5 affected sheets)`
- **中文核心取证摘要**: 姜长涛与孔炜共同通讯（含山东大学孙金鹏）的2025年《Nature》论文（CYSLTR2/P2RY6感知神经酰胺加重动脉粥样硬化，前期C14/C55仅审MOESM判为CLEAN），C52解压其SI Source Data压缩包后发现5处独立零公式（<f>=0）跨配体/跨突变体复制与单格篡改：① SI_Fig.3 表'b'：C18:0与C20:0两种不同神经酰胺的全部10个重复值（C12:L12 vs C13:L13）7位有效数字逐位全同；② SI_Fig.3 表'd'：C18:1与C24:1前6个重复×5个浓度共30格（AG9:AL14 vs AQ9:AV14）逐位全同，而第7–10重复不同；③ SI_Fig.3 表'c'：C16:0第5重复（Q9:Q14）与C18:0第1重复（W9:W14）5点全同；④ SI_Fig.3 表'e'：C18:0第1、2重复（W9:W18 vs X9:X18）8个浓度点中7个逐位全同、仅第14行单格修改；⑤ SI_Fig.9 表'f'：受体点突变体Y123^3.37A第3重复（H10:H17）与Y127^3.41A第1重复（I10:I17）全部8个梯度点逐位全同。
- **逐格数值铁证**: Unpacking the SI Source Data .zip archive (missed by prior C14/C55 MOESM-only scans) reveals FIVE distinct zero-formula copy-paste / partial-clone defects: (1) SI_Fig.3 sheet 'b' (CYSLTR2 activation): ALL 10/10 replicates of C18:0 (C12:L12: 0.0055281, 0.005088, 0.005724, 0.005371, 0.004192, 0.004077, 0.005444, 0.005170, 0.005451, 0.007576) are bit-for-bit identical to C20:0 (C13:L13); (2) SI_Fig.3 sheet 'd': 30 cells (replicates 1-6 x 5 doses) of C18:1 (AG9:AL14) are 100% identical to C24:1 (AQ9:AV14), while replicates 7-10 differ; (3) SI_Fig.3 sheet 'c': C16:0 rep 5 (Q9:Q14, 5 doses) == C18:0 Ceramide rep 1 (W9:W14); (4) SI_Fig.3 sheet 'e': C18:0 rep 1 (W9:W18) vs rep 2 (X9:X18) have 7/8 dose points bit-for-bit identical with only 1 cell edited (R14: 0.002462 -> -0.00155); (5) SI_Fig.9 sheet 'f': ALL 8/8 dose points (-5 to -12 log M) of mutant Y123^3.37A rep 3 (H10:H17) are bit-for-bit identical to mutant Y127^3.41A rep 1 (I10:I17: -0.00072, -0.00028, -0.00217, -0.00031, 0.000904, 0.000753, -0.00088, 0).

### C52-L1-03 [🔴 L1 铁证 | Ring-1A | ⚠️ 非目标PI通讯（合作作者，已如实标注实际通讯单位）] — *Nature Metabolism* (2021) `PMID=34211180`
- **论文标题**: Intestinal MYC modulates obesity-related metabolic dysfunction.
- **DOI / PMCID**: `https://doi.org/10.1038/s42255-021-00421-8`
- **发表与勘误状态**: UNRETRACTED (2021-07-12, 0 errata, live Nature banner=False)
- **作者角色核验**: `senior_coauthor(12/14)` — Weiwei Liu (Tongji Univ.), Frank J. Gonzalez (NCI-NIH); Changtao Jiang senior co-author (12/14, PKU HSC)
- **异常机制**: **Cross-Experiment Control Reuse + Symmetric Mean-Preserving (-0.25/+0.25) Hand Edit (Main Figs 5 & 6)**
- **涉事文件与精确定位**: `42255_2021_421_MOESM9_ESM.xlsx (Fig. 5) & 42255_2021_421_MOESM10_ESM.xlsx (Fig. 6)` → `MOESM9!f(O3:T9) vs h(C3:H9) & g(O3:R8) vs i(C3:F8); MOESM10!a(C3:E12) vs d(C3:E12) & c(C3:E8) vs f(C3:E8)`
- **原始 OOXML 公式核验**: `0 formulas (<f>=0 across all affected sheets in MOESM9 & MOESM10)`
- **中文核心取证摘要**: 姜长涛为倒数第三位资深合作作者（通讯作者为Weiwei Liu与Frank J. Gonzalez）的2021年《Nature Metabolism》正文主图Source Data（Fig. 5 MOESM9与Fig. 6 MOESM10，均零公式<f>=0）存在跨实验对照组复用及均值守恒手工改数铁证：① 主图Fig. 5（MOESM9）表'f'（基因敲除实验Mycfl/+ FA类器官，O3:T9）与表'h'（小分子抑制剂实验Vehicle类器官，C3:H9）在C16:0/C18:0/C18:1/C20:0/C24:0/C24:1全部36格及C22:0第2–5样本共40/42格6位小数逐位全同，而C22:0第1样本被精确减去0.250000（2.26171→2.01171）、第6样本被精确加上0.250000（3.048707→3.298707），严格保持组均值不变以掩盖克隆；② Fig. 5表'g'（Mycfl/+ FA培养液，24格）与表'i'（Vehicle培养液）逐位全同；③ Fig. 6（MOESM10）表'a'/'c'（Mycfl/+，16个基因×3重复共48个9位小数qPCR值）与表'd'/'f'（Vehicle）逐位全同。
- **逐格数值铁证**: Across TWO main-figure Source Data workbooks (zero formulas), genetic Mycfl/+ control data are duplicated into pharmacological Vehicle (10058-F4 inhibitor) controls with a smoking-gun symmetric hand-edit: (1) Source Data Fig. 5 (MOESM9): sheet 'f' (Mycfl/+ FA organoids, O3:T9, 6 samples x 7 ceramides = 42 6-decimal floats) matches sheet 'h' (Vehicle organoids, C3:H9) bit-for-bit across ALL 36/36 cells of C16:0, C18:0, C18:1, C20:0, C24:0, C24:1 AND 4/6 samples of C22:0, while in C22:0 (Row 7) Sample #1 is shifted by EXACTLY -0.250000 (2.26171 -> 2.01171) and Sample #6 is shifted by EXACTLY +0.250000 (3.048707 -> 3.298707), preserving the exact group mean to 16 decimal places while disguising cloned controls; (2) Source Data Fig. 5 (MOESM9): sheet 'g' (Mycfl/+ FA medium, O3:R8, 24 floats) == sheet 'i' (Vehicle medium, C3:F8); (3) Source Data Fig. 6 (MOESM10): sheet 'a' (Mycfl/+ 10 genes x 3 reps = 30 9-decimal qPCR floats) == sheet 'd' (Vehicle) AND sheet 'c' (Mycfl/+ 6 genes x 3 reps = 18 9-decimal floats) == sheet 'f' (Vehicle).

### C52-L1-04 [🔴 L1 铁证 | Ring-1B | ⚠️ 非目标PI通讯（合作作者，已如实标注实际通讯单位）] — *Nature Communications* (2020) `PMID=33219235`
- **论文标题**: FAM3D is essential for colon homeostasis and host defense against inflammation associated carcinogenesis.
- **DOI / PMCID**: `https://doi.org/10.1038/s41467-020-19691-z` / `PMC7680119`
- **发表与勘误状态**: UNRETRACTED (2020-11-20, 0 errata, live Nature banner=False)
- **作者角色核验**: `coauthor(20/23 Kong; corr=Ying Wang PKU HSC & Ji Ming Wang NCI)` — Ying Wang (PKU HSC Dept. of Immunology, yw@bjmu.edu.cn) & Ji Ming Wang (NCI-NIH); Wei Kong co-author (20/23)
- **异常机制**: **Cross-Treatment Mouse Body-Weight Trajectory Clone + Final-Day Surgical Edit (4 Mice)**
- **涉事文件与精确定位**: `083020_NCOMMS-19-1158189B_Source_Data.xlsx (from unpacked MOESM4.zip)` → `Figure 5 (Fig. 5b)!E3:H10 (WT Adv-FAM3D Ctrl) vs S3:V10 (WT Adv-FAM3D DSS)`
- **原始 OOXML 公式核验**: `0 formulas (<f>=0 across Figure 5b)`
- **中文核心取证摘要**: 孔炜参与合作（20/23，末位通讯作者为北大医学部免疫学系王应及NCI-NIH Ji Ming Wang）的2020年《Nature Communications》解压Source Data（MOESM4.zip，Figure 5b，零公式<f>=0）中，正常饮水对照组WT Adv-FAM3D Ctrl（E3:H10，4只小鼠反推Day 0初始体重精确为20.7g、21.0g、24.4g、21.9g）被克隆至独立DSS造模组WT Adv-FAM3D DSS（S3:V10）：鼠1和鼠2的Day 0–5全部6天、鼠3的Day 0–6全部7天、鼠4的Day 3–6全部4天4位小数体重百分比逐位完全一致，仅最后1–2天被改低（且改后数值仍严格为同一初始体重20.7/21.0/24.4/21.9g的整数倍），而同表其余对照/DSS组从Day 1起即完全独立，确证存在跨处理组克隆小鼠体重曲线并手工修改末日数据。
- **逐格数值铁证**: In Fig. 5b (mouse daily body weight % over Days 0-7, zero formulas), ALL 4 mice in the water-control group WT Adv-FAM3D Ctrl (Cols E:H, exact baseline weights inferred from 100/W0 step denominators: 20.7g, 21.0g, 24.4g, 21.9g) were cloned into the separate DSS colitis treatment group WT Adv-FAM3D DSS (Cols S:V) with bit-for-bit identical 4-decimal percentages across Days 0-5 (Mouse 1: 100, 104.3478, 102.4155, 103.3816, 104.8309, 101.9324; Mouse 2: 100, 104.7619, 101.4286, 104.7619, 106.1905, 100.9524), Days 0-6 (Mouse 3: 100, 103.6885, 102.0492, 100.8197, 103.2787, 101.6393, 98.36066), and Days 3-6 (Mouse 4: 100.4566, 103.1964, 99.54338, 97.7169), with ONLY the final 1-2 days altered (still exact multiples of the identical 100/20.7, 100/21.0, 100/24.4, 100/21.9 baseline weights!). By contrast, WT Adv-null Ctrl vs DSS and Fam3D-/- Adv-null Ctrl vs DSS use completely distinct mice starting Day 1.

### C52-L1-05 [🔴 L1 铁证 | Ring-1C | ⚠️ 非目标PI通讯（合作作者，已如实标注实际通讯单位）] — *Nature Communications* (2022) `PMID=35177657`
- **论文标题**: TrkB agonist antibody ameliorates fertility deficits in aged and cyclophosphamide-induced premature ovarian failure model mice.
- **DOI / PMCID**: `https://doi.org/10.1038/s41467-022-28611-2` / `PMC8854659`
- **发表与勘误状态**: UNRETRACTED (2022-02-17, 0 errata, live Nature banner=False)
- **作者角色核验**: `senior_coauthor(5/7 Qiao; corr=Wei Guo & Bai Lu Tsinghua)` — Wei Guo (Tsinghua) & Bai Lu (Tsinghua); Jie Qiao senior co-author (5/7, PKU Third Hospital)
- **异常机制**: **Cross-Protein ImageJ Western Blot Densitometry Block Copy (35 Cells) + Cross-Mouse Follicle Duplication**
- **涉事文件与精确定位**: `41467_2022_28611_MOESM4_ESM.xlsx` → `Supplementary figure3!B17:J21 (ERK/pERK) == B34:J38 (pAKT/AKT) AND Figure7!T28:T32 (Old1-61) == U28:U32 (Old2-63)`
- **原始 OOXML 公式核验**: `0 formulas in all ImageJ raw densitometry (Area/Mean/Min/Max/IntDen/RefIntDen) and Figure7 follicle cells (formulas only in Col J ratio)`
- **中文核心取证摘要**: 乔杰为倒数第三位资深合作作者（通讯作者为清华大学郭伟与鲁白）的2022年《Nature Communications》Source Data（MOESM4）内存在两处独立整块复制：① Supplementary figure3表内，pERK/ERK免疫印迹第3次重复的全部5泳道×7项ImageJ原始灰度参数（Area/Mean/Min/Max/IntDen/RawIntDen/内参IntDen共35格硬编码原始数据及5格比值，B17:J21）被原封不动整块复制至另一通路蛋白pAKT/AKT第2次重复（B34:J38）；② Figure7表内，两只不同衰老小鼠Old1-61（T28:T32）与Old2-63（U28:U32）的全部5个卵泡荧光强度值（13.728, 21.028, 9.861, 14.719, 15.972）逐位全同。
- **逐格数值铁证**: Two independent duplications inside one Source Data workbook: (1) Supplementary figure3: the entire 5-lane x 7-column raw ImageJ Western-blot densitometry block (Area, Mean, Min, Max, IntDen, RawIntDen, RefIntDen = 35 hardcoded cells + 5 ratio cells) for ERK/pERK blot #3 (B17:J21: Vehicle 1392/122.435/170429/265440, 24h 1464/126.869/185736/180119, 24h 1464/126.278/184871/175155, 48h 1586/108.5/172081/155145, 48h 1586/124.03/196711/181191) is duplicated bit-for-bit into pAKT/AKT blot #2 (B34:J38); (2) Figure7: ALL 5/5 follicle fluorescence measurements of aged mouse Old1-61 (T28:T32: 13.728, 21.028, 9.861, 14.719, 15.972) are duplicated bit-for-bit into a different aged mouse Old2-63 (U28:U32).

### C52-L1-06 [🔴 L1 铁证 | Ring-3 | ✅ 目标PI/本院通讯] — *Nature Communications* (2026) `PMID=42471321`
- **论文标题**: Chemotherapy-induced senescence promotes stroma stiffness and antioxidant adaptation to promote chemoresistance in pancreatic ductal adenocarcinoma.
- **DOI / PMCID**: `https://doi.org/10.1038/s41467-026-75772-5` / `PMC13433754`
- **发表与勘误状态**: UNRETRACTED (2026, 0 errata, live Nature banner=False)
- **作者角色核验**: `last_corr(PKU First Hospital)` — Xiaodong Tian (tianxiaodong@pkufh.com), Xiaojie Xu, Yinmo Yang (YangyinmoSCI@bjmu.edu.cn) — Independent Ring-3 PKU First Hospital Baseline
- **异常机制**: **Pervasive Hand-Typed Symmetric Triplicates [M, M±0.001 / ±0.005] + ±0.100 Digit-Shift Fabrication**
- **涉事文件与精确定位**: `Source_Data_2-main_figure.xlsx & Source_Data_3-supplementary_figure.xlsx` → `Main Fig.3e (R16:R22), Main Fig.3d (R8:R34), & Supplementary Fig. 20a (R17:R22)`
- **原始 OOXML 公式核验**: `0 formulas in all raw OD1/OD2/OD3 cells (formulas only in Mean & Cell Viability % in main workbook)`
- **中文核心取证摘要**: 【Ring-3北大第一医院独立基线新发L1】北京大学第一医院普通外科杨尹默、田孝东为通讯作者的2026年《Nature Communications》主图与附图Source Data（原始OD孔均零公式）存在系统性手工构造对称复孔铁证：① Main Fig. 3e（吉西他滨CCK-8 OD1/OD2/OD3）大面积出现精确[M, M±0.001]三复孔（如2.094/2.095/2.093、1.910/1.909/1.911、1.879/1.878/1.880、0.768/0.767/0.769），更惊人的是部分孔位在被手工加减0.100制造离散度后，末两位仍死锁[M, M-1, M+1]尾数对称（如0.553/0.552/0.654、1.175/1.076/1.174、1.808/1.807/1.909、0.933/0.832/0.834）；② Supplementary Fig. 20a（Erastin实验）存在23组精确±0.002/±0.003/±0.005等差对称三复孔（如0.815/0.820/0.825、0.500/0.495/0.505、0.450/0.445/0.455、0.280/0.285/0.275）；③ Main Fig. 3d全部3次生物学重复均呈现规则递减步长约0.100的OD1>OD2>OD3排列。
- **逐格数值铁证**: Across BOTH Main and Supplementary Source Data workbooks (zero formulas in raw OD wells), CCK-8 cytotoxicity replicates display impossible manual construction: (1) Fig.3e (Gemcitabine OD1/OD2/OD3): repeated exact [M, M-0.001, M+0.001] triplicates (2.094/2.095/2.093, 2.226/2.227/2.225, 1.910/1.909/1.911, 2.152/2.151/2.153, 1.103/1.102/1.104, 1.879/1.878/1.880, 0.858/0.859/0.857, 1.547/1.548/1.546, 0.768/0.767/0.769), AND even when one well is shifted by ±0.100 to inject variance, the last two digits remain locked in [M, M-1, M+1] symmetry (0.553/0.552/0.654 -> 53/52/54; 1.175/1.076/1.174 -> 75/76/74; 1.808/1.807/1.909 -> 08/07/09; 0.933/0.832/0.834 -> 33/32/34)! (2) Supplementary Fig. 20a (Erastin OD1/OD2/OD3): 23 symmetric triplicates with exact ±0.002/±0.003/±0.005 spacing (1.840/1.838/1.842, 0.815/0.820/0.825, 0.800/0.805/0.810, 0.500/0.495/0.505, 0.450/0.445/0.455, 0.948/0.952/0.950, 0.280/0.285/0.275, 0.195/0.198/0.192, 0.215/0.218/0.212). (3) Fig.3d: strictly monotonic OD1>OD2>OD3 with ~0.100 uniform drop across all 3 independent biological repeats (e.g. Rep1 500nM 0.912/0.815/0.713, 1000nM 0.777/0.679/0.578; Rep2 0.978/0.872/0.772, 0.834/0.733/0.634; Rep3 1.048/0.948/0.843).

### C52-L1-07 [🔴 L1 铁证 | Ring-3 | ✅ 目标PI/本院通讯] — *Nature Communications* (2026) `PMID=42773108`
- **论文标题**: Eradication of MRSA biofilm-associated implant infections by low-immunogenic sustained-release lysostaphin fused to thermosensitive polypeptides.
- **DOI / PMCID**: `https://doi.org/10.1038/s41467-026-76664-4` / `PMC13549659`
- **发表与勘误状态**: UNRETRACTED (2026, 0 errata, live Nature banner=False)
- **作者角色核验**: `last_corr(PKU HSC)` — Weiping Gao (gaoweiping@hsc.pku.edu.cn), Wanliang Lu (luwl@bjmu.edu.cn), Mingming Xu (pkuss.bjmu.edu.cn), Shengtao Zhu — Independent Ring-3 PKU HSC Baseline
- **异常机制**: **Zero-Formula Recursive Midpoint Curve Synthesis (26 Temperatures x 2 Concentration Curves to 9 Decimals)**
- **涉事文件与精确定位**: `41467_2026_76664_MOESM4_ESM.xlsx` → `Data 5 (Heating OD350 curves, 10°C-60°C)!C5:F30 (5 μM & 10 μM synthesized from 50 μM & 100 μM)`
- **原始 OOXML 公式核验**: `0 formulas (<f>=0 across entire sheet '5')`
- **中文核心取证摘要**: 【Ring-3北大医学部独立基线新发L1】北京大学医学部高卫平、吕万良、许明明等为共同通讯作者的2026年《Nature Communications》Source Data（MOESM4，sheet '5'，Lst-ELP(V)90升温浊度OD350曲线，零公式<f>=0）中，5 μM与10 μM两条独立浓度升温曲线（10°C–60°C全部26个温度点）实由50 μM与100 μM曲线经两级递归中点平均（10 μM = (50+100)/2 + k·0.01，5 μM = (10+50)/2 + m·0.01）人工合成，在全部温度段留下长达9位小数的精确二进分数尾数（...625、...125、...375、...875）：如10°C（0.2542125 / 0.25401875）、12°C（0.28836875 / 0.288365625）、14°C（0.31459375 / 0.315403125）至52°C（10 μM精确中点1.44915625，5 μM精确中点+0.070000000=1.485246875）、56°C（5 μM精确中点1.472621875）、60°C（两级中点各精确-0.050000000）。
- **逐格数值铁证**: In Data 5 ('Heating and cooling profiles of Lst-ELP(V)90 in PBS, OD350', zero formulas <f>=0), the ENTIRE 10 μM and 5 μM heating curves across 26 temperature points (10°C to 60°C) are recursively synthesized by midpoint averaging of 50 μM and 100 μM plus exact 0.01-multiple offsets, leaving unmistakable 9-decimal dyadic fractions (...625, ...125, ...375, ...875): e.g. 10°C: 10μM=(0.253825+0.2546)/2=0.2542125, 5μM=(0.2542125+0.253825)/2=0.25401875; 12°C: 10μM=0.28836875, 5μM=0.288365625; 14°C: 10μM=0.31459375, 5μM=0.315403125; 18°C: 10μM=0.2371125, 5μM=0.23841875; 20°C: 10μM=0.2304125, 5μM=0.23146875; 22°C: 10μM=0.22219375, 5μM=0.223078125; 28°C: 10μM=0.2122875, 5μM=0.21250625; and in the high-temperature plateau (48°C-60°C), exact midpoints shifted by clean hundredths (e.g. 52°C: 10μM=(1.3813375+1.516975)/2=1.44915625 exact, 5μM=(1.44915625+1.3813375)/2 + 0.070000000 = 1.485246875; 56°C: 10μM=(1.5363875+1.581325)/2 - 0.15 = 1.40885625, 5μM=(1.40885625+1.5363875)/2 = 1.472621875 exact; 60°C: 10μM=(1.4898125+1.548425)/2 - 0.05 = 1.46911875, 5μM=(1.46911875+1.4898125)/2 - 0.05 = 1.429465625).

### C52-L2-01 [🟠 L2 存疑/错贴 | Ring-1A | ✅ 目标PI/本院通讯] — *Nature Microbiology* (2024) `PMID=38233647`
- **论文标题**: Gut commensal Christensenella minuta modulates host metabolism via acylated secondary bile acids.
- **DOI / PMCID**: `https://doi.org/10.1038/s41564-023-01570-0`
- **发表与勘误状态**: UNRETRACTED (Has Aug-2026 Author Correction 10.1038/s41564-026-02436-x fixing Fig.1a & Fig.3j dup; Table 15 still unaddressed)
- **作者角色核验**: `co_corr(20/22 Jiang; w/ Hong-Wei Liu & Shuang-Jiang Liu IMCAS)` — Changtao Jiang (jiangchangtao@bjmu.edu.cn), Hong-Wei Liu (IMCAS), Shuang-Jiang Liu (IMCAS)
- **异常机制**: **Post-Correction Residual Adjacent-Row Metabolite Duplication (Chemically Non-Isomeric Bile Acids)**
- **涉事文件与精确定位**: `41564_2023_1570_MOESM3_ESM.xlsx` → `Table 15!E61:N61 (3-DHCA, HMDB0000502) == E62:N62 (UCA, HMDB0000917)`
- **原始 OOXML 公式核验**: `0 formulas (<f>=0 on Table 15)`
- **中文核心取证摘要**: 姜长涛共同通讯的2024年《Nature Microbiology》虽已于2026年8月因Fig. 3j Source Data重复值及Fig. 1a错表发布Author Correction（10.1038/s41564-026-02436-x），但MOESM3 Table 15第61–62行仍残留未修正的跨代谢物复制：分子量不同的两种非同分异构胆汁酸3-DHCA（C₂₄H₃₈O₅，MW 406.56）与UCA（C₂₄H₄₀O₅，MW 408.57）在全部10只小鼠中4位小数测量值逐位全同；保守定级L2。
- **逐格数值铁证**: Even after an August 2026 Author Correction (10.1038/s41564-026-02436-x) amending duplicated Source Data values in Fig. 3j, Supplementary Table 15 retains an unaddressed 10-mouse identical LC-MS concentration vector across two chemically distinct, non-isomeric bile acids: Row 61 3-DHCA (HMDB0000502, C24H38O5, MW 406.56) and Row 62 UCA (HMDB0000917, C24H40O5, MW 408.57) share identical 4-decimal measurements across all 10 mice (DIO_CK_1..5 & CM_1..5: 996.7653, 2448.5752, 111.3858, 764.3120, 376.3418, 217.6420, 282.9157, 916.1813, 235.9003, 213.6403). Conservatively graded L2 as a residual single-row metabolomics table copy-paste.

### C52-L2-02 [🟠 L2 存疑/错贴 | Ring-3 | ✅ 目标PI/本院通讯] — *Nature Communications* (2026) `PMID=42988808`
- **论文标题**: Multi-omics profiling uncovers diagnostic biomarker panel, progression-associated subtypes, and prognostic signature in pediatric mitochondrial disease.
- **DOI / PMCID**: `https://doi.org/10.1038/s41467-026-78387-y` / `PMC13667978`
- **发表与勘误状态**: UNRETRACTED (2026, 0 errata, live Nature banner=False)
- **作者角色核验**: `co_corr(PKU First Hospital Pediatrics)` — Yanling Yang (PKU First Hosp), Hezhi Fang (CICAMS), Jianxin Lyu (Zhejiang Prov People's Hosp) — Independent Ring-3 Baseline
- **异常机制**: **Supplementary Prediction Table Tab Overwrite (Transcriptomics Duplicates Multi-omics, Contradicting Reported AUC)**
- **涉事文件与精确定位**: `41467_2026_78387_MOESM11_ESM.xlsx` → `Sheet 'Transcriptomics'!B2:C25 == Sheet 'Multi-omics'!B2:C25 (48/48 cells identical)`
- **原始 OOXML 公式核验**: `0 formulas (<f>=0)`
- **中文核心取证摘要**: 【Ring-3独立基线L2】北大第一医院杨艳玲等共同通讯的2026年《Nature Communications》MOESM11中，model_AUC表汇报Transcriptomics与Multi-omics验证集AUC分别为0.8519与0.8472，但Transcriptomics工作表全部24例验证患者16位浮点预测概率（48/48格）实为Multi-omics工作表的原样误贴（重算AUC均为0.8472，与0.8519矛盾）；保守定级L2数据表上传错贴。
- **逐格数值铁证**: In MOESM11, sheet 'model_AUC' reports distinct validation-cohort test AUCs for Transcriptomics (0.8519) vs Multi-omics (0.8472), while Proteomics (0.4120) and Metabolomics (0.7546) match exact recomputed Mann-Whitney ROC-AUCs from their respective tabs. However, the 'Transcriptomics' prediction tab contains 48/48 identical 16-digit cells copied from 'Multi-omics' (exact recomputed AUC = 0.8472 != reported 0.8519). Conservatively graded L2 as an erroneous Supplementary Data tab overwrite.

---

## 四、误报排雷审计记录（0% FP 保障机制）

Phase 2 自动化引擎共初筛 70 篇候选论文（164 份工作簿）及 2 组跨文 4-gram；经逐格原始 OOXML + 质谱化学异构体核查 + 正文图注核验，**共排除 61 篇良性假阳性**，典型排雷案例如下：

| 分组 | 排除论文 | 良性机制核验结论 |
| :--- | :--- | :--- |
| Ring-1A | PMID=39695227 (Nature 2025) | CE-MS/Lipidomics isomers (3-/4-Methyl-2-oxovaleric acid, GDP-galactose/mannose, PS/PS 36:1), GraphPad Prism Tukey Mean Diff tables, hyperinsulinemic clamp steady-state GIR plateau (110–120 min), and k/810 rational fractions -> CLEAN |
| Ring-1A | PMID=32546794 (Nat Commun 2020) | Untargeted serum lipidomics constitutional isomer & [M+Na]+/[M+H]+ adduct co-annotations (PE(18:0/18:1) == PC(15:0/18:1) exact C41H80NO8P isomer; PE(40:3) vs PC(18:0/21:6) 22 Da adduct) -> CLEAN |
| Ring-1A | PMID=38698281 (Nat Metab 2024) | MOESM15 Fig. 7a/7b/7c legitimately replots the same 'Healthy subjects' baseline cohort across subpanels (6 vs 10 decimal formatting) -> CLEAN |
| Ring-1A | PMID=36907919 (STTT 2023) & 40593752 (Nat Commun 2025) | Ultra-small 1e-8 oxPL concentrations rounded to 0.00000 in 5-dp hash (actually distinct values); shared Healthy/HC cohort and rNOb X-axis across Fig. 1d/7g/7h/7k -> CLEAN |
| Ring-1B | PMID=32978402 (Nat Commun 2020) | Figure S23 fluorescence emission spectra (460–474 nm) sharing identical hundredths digits across curves at each wavelength = benign fluorometer 2-dp buffer blank subtraction from 1-dp raw scans -> CLEAN |
| Ring-1C | PMID=39478217 (Nature 2024) & 42056098 (Nat Commun 2026) | CellChat paired Ctrl_M/KS relative-contribution tables, Seurat power=2*AUC-1, clusterProfiler qvalue=pi0*p.adjust, Prism Tukey tables, linear concentration-scaled ITC/SPR traces -> CLEAN |
| Ring-1C | PMID=32487258, 32876878, 41946711, 41162766 (5 .xlsx-named-.xls) | Huge chr genomic coordinates dominating row correlation; zero-denominator pseudocount fold-changes; identical TSS TE percentages; 5 renamed-.xls files audited cleanly with 0 hits -> CLEAN |
| Ring-3 | PMID=43126861, 42020549, 42103725, 42203790, 42749924, 42875493, 42951909, 43113643 | Repeated standalone AI baseline row across readers; endpoint Day4+14 extracted from growth curve; shared Lactobacillus X-axis across 3 correlation panels; multi-pathway gene repeats (TRAF6/ICAM1); Raw vs Z-score Scaled Expression; 6-order dynamic range metabolomics; Hooke's law linear sensor calibration -> ALL CLEAN |

---

## 五、交付物清单与合规声明

- 本次审计 100% 仅采集合法公开 OA / Springer Nature ESM / AWS S3 PMC Source Data 与公开 API，未绕过任何付费墙；275 篇需机构权限论文已规范登记于 `need_institutional_pdf.csv`。
- 本报告严格区分**通讯作者主导**与**合作作者参与**，拒绝株连：例如北医三院生殖医学中心 59/60（98.33%）新增论文严格 CLEAN（本院通讯 57/57 = 100% CLEAN），孔炜/付毅组唯一新发独立文 `PMID 33219235` 实际通讯单位为北大医学部免疫学系王应实验室，均已在表格与正文逐一透明标明。