# Cluster C67 学术诚信取证审计报告：SYSUCC 独立基线（校院对比）+ 靶向扩线 + 北京大学生命科学学院（PKU SLS）旗舰 Ring-3 基线

- **审计批次**: Cluster C67 (`cluster_C67_sysucc_baseline_pku_sls`)
- **生成时间 (UTC)**: 2026-12-15T21:03:24Z
- **零重叠校验**: 对比 `C1–C66` 全部 64 个已审计目录（`41,218` 条 DOI、`32,264` 条 PMID），本批次 **78 篇开源码表论文（384 份 Excel）+ 94 篇 OA XML** 实现 **`doi_overlap = 0, pmid_overlap = 0`**。
- **机构纯度校验**: 经 PubMed XML 末位通讯作者单位逐篇校验，`C67A_SYSUCC_Ring3_Baseline` **`34/34 (100.0%)`** 含 SYSUCC / 华南恶性肿瘤防治全国重点实验室通讯署名（含 1 篇双单位：`PMID 42457944` 林水宾，第一单位中山一院、第三单位华南肿瘤国重/SYSUCC，下文同步给出剔除该篇的 `2/33` 敏感性分析）；`C67B_PKU_SLS_Ring3_Baseline` **`35/35 (100.0%)`** 纯净为北大校本部生科院/北大-清华生命科学联合中心 PI（`0` 篇医学部医院溢出）。

---

## 一、核心执行摘要（零误报取证结论）

1. **SYSUCC 独立 Ring-3 基线（34 位独立 PI，2023–2026）检出 `3/34 = 8.82%` 铁证 L1（`31/34 = 91.18%` L1-CLEAN；严格单一第一单位敏感性分析为 `2/33 = 6.06%`）**：
   - **`PMID 38906867`（*Nature Communications* 2024，张晓 / Xiao Zhang，SYSUCC，无任何 Editor's Note）**：`<f>=0` 全 38 个工作表。`Figure1 Panel I`（CpG 释放动力学）中 `NP-gB(%)` 重复 1–2 的 **12/12 个五位小数**全部由 `NP-gHgL(%)` 精确加减整数（`+10/+20/+3/+4/-2/+0`）保留全部 5 位小数至 IEEE-754 15 位精度生成（P < 10^-60）；且 `FigureS8 Panel G` 中 Mouse 1 与 Mouse 2 的 `8/8` 个稀释梯度中和率完全逐位复制。
   - **`PMID 40691404`（*Nature Genetics* 2025，陈明远 / Ming-Yuan Chen，SYSUCC，已挂出 LIVE Editor's Note！）**：精确锁定官方关注声明背后的源码表造假铁证——`Extended Data Fig.3g`（`<f>=0`，MTT 增殖实验）中两个不同鼻咽癌细胞系 `TW03` 与 `C666` 全部 45 格配对相关系数 r = 0.992296，其中 **`26/45 (57.8%)`** 格差值恰好为 `±0.02`；`C666` 内 `MCAM(+)` 与 `MCAM(-)` 15 格全部（`15/15`）仅差 `±0.02` 或 `-0.04`（`12/15` 恰好 `±0.02`，r = 0.997837）。
   - **`PMID 42457944`（*Nature Cancer* 2026，林水宾 / Shuibin Lin，中山一院 & 华南肿瘤国重/SYSUCC，无 Editor's Note）**：`<f>=0`。`Fig. 5b`（`GSTM2` 表达量 `Normal` vs 5 种 AML 核型亚型）中，`Normal` 对照组（n=516）第 305–427 行的 **123 个连续数值**，竟与右侧 5 个 AML 亚型列中 **全部 `123/123 (100.0%)` 低于 `8.10` 的 AML 患者**（`Complex 36/36`、`inv(16) 13/13`、`t(15;17) 4/4`、`t(8;21) 54/54`、`t(11q23) 16/16`）按亚型分块逐位一致，而 `>= 8.10` 的 284 名 AML 患者则 `0/284` 进入 `Normal`（双向 Fisher 精确检验 P = 1.72e-111），同时 `Normal` 全列被人为截断在 `< 9.00`（`0/516 >= 9.00`，最大值 `8.9906`），构成典型的对照组低值注水+高值截断 L1 操纵！
2. **中山大学“校院对比”（SYSUCC 肿瘤医院 vs 中大校本部生科院 SYSU SLS `1/60 = 1.67%`）**：
   - Excel-L1 检出率：SYSUCC Ring-3 为 **`8.82%`（3/34）**（敏感性 `6.06%`，2/33）vs 中大生科院 **`1.67%`（1/60）**（OR = 5.71，双尾 Fisher P = 0.133；趋势呈 5.3 倍升高）。
   - **2018–2026 宏观勘误率与细胞系污染呈极显著校院分化**：SYSUCC PubMed 勘误率 **`2.373%`（308/12,982）** 显著高于中大生科院 **`1.586%`（90/5,674）**（OR = 1.508，P = 5.10e-04）；且 SYSUCC OA XML 中 **`9/41 (21.95%)`** 使用 ICLAC 登记的 HeLa 污染鼻咽癌细胞系（`CNE-1`/`CNE-2`/`HONE-1`/`HNE1`），而北大生科院为 **`0/25 (0.0%)`**（P = 0.0108）。
3. **北京大学生命科学学院（PKU SLS）旗舰 Ring-3 基线（35 位独立校本部 PI，2024–2026）**：
   - **严格 L1 率仅 `1/35 = 2.86%`（`34/35 = 97.14%` L1-CLEAN，无任何 Editor's Note）**，大幅低于高风险头部基线合并组（清华生科院 `13.33%` + 分子植物卓越中心 `13.33%` + 中科院动物所 `12.00%` + 中科大校本部 `12.00%` = 合并 `14/110 = 12.73%`，PKU SLS vs 合并组 OR = 0.202，P = 0.119），并与 **PKU SLS 极低的 2018–2026 PubMed 宏观撤稿率（`2/6,657 = 0.030%`，撤稿/勘误比仅 `0.014`，历史 RW 总数仅 `4` 篇；显著低于 SYSUCC `0.277%` [P = 4.43e-05] 及中大生科院 `0.229%` [P = 2.75e-03]）**高度吻合！
   - **但北大生科院并非“零风险免疫”——本轮首次在 *Nature Plants* 2026 捕获 1 起跨省多地点田间试验铁证 L1**：**`PMID 41813825`（`10.1038/s41477-026-02246-3`，焦雨铃 / Yuling Jiao，北大生科院 & 北大-清华生命科学联合中心，无 Editor's Note）**，`<f>=0` 工作表中存在跨小麦品种/跨转基因背景的 `60/60 (100%)` 全块精确克隆（`ED Fig. 6b` NC4/`duo2` == `Fig. 7f` Fielder/`tara2_m1`）、温室与北京昌平田间 `20/20 (100%)` 精确克隆、河北赵县与北京昌平跨省田间及高低播量（180 vs 360 粒/㎡）`68%–85%` 逐株微调复制（`ED Fig. 7a/b/c`、`ED Fig. 5a`）及 `Fig. 5n` qPCR 等差数列 `[1.02, 1.03, 1.04]` / `[6.23, 6.24, 6.25]`。
   - 同时，PKU SLS 另检出 **3 篇严格区分于 L1 的 L2 瑕疵**（`41957282` 雷晓光 *Nat Chem Biol* 2026 `Fig. 3l` WT 对照组 `Replicate 3 == (R1+R2)/2` 9/9 中点填补 [10/10 突变体均真实]；`40389608` 陈知行 *Nat Methods* 2025 `Fig. 5d` 单列 40/40 光漂白曲线复制；`42401543` 秦跟基 *Nat Commun* 2026 `Fig. 2j -> Fig. 6l` 未披露跨实验对照复用并伴 4 处手录舍入错位）。
4. **靶向扩线零连坐验证**：
   - **李霖锋（SYSU SLS，除 C51 种子外其余 5 篇开源码表）**：**`5/5 = 100.0% CLEAN`**（`0` L1 / `0` L2 / `0` RW / `0` ICLAC），证明 C51 检出的 `PMC13548891` 胡萝卜==人参克隆未扩散至其另 5 篇论文。
   - **信文君（中山医学院，C51 谢敬敦 *Nat Commun* 2026 共同通讯，4 篇非重叠开源码表 + 23 篇 XML）**：**`0/4 L1`（100% L1-CLEAN）**，仅 `PMID 42315515`（*Nat Commun* 2026，末位冯霞、共通讯信文君）检出 **1 处 L2**（`Fig. 1B` SNI 第 21 天与 `Fig. 1L` SNI+Saline 2h 有 5/6 只小鼠 Von Frey PWT 严格按序一致，仅第 6 只微调）。
   - **谢敬敦（SYSUCC 剩余非重叠文献）**：经 `C1–C66` 41,218 条 DOI 全量排重后，剩余非重叠 PubMed 论文为 **`0` 篇**（含 `PMID 40715477` 在内的 41 篇已在 C39/C51 覆盖，另 5 篇为无 PMID 预印本）。

---

## 二、各审计队列分池统计与干净分母（诚实披露 CLEAN 分母）

| 队列 ID | 说明 | 审计 Excel 篇数 | 审计文件数 | OA XML 数 | Live Ed.Note | 铁证 L1 | L1 检出率 | 确认 L2 | L1-CLEAN 分母 | 严格 CLEAN (无L1/L2) | ICLAC 污染 XML | 重叠 (C1-C66) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C67A_SYSUCC_Ring3_Baseline` | SYSUCC Independent Ring-3 Baseline (2023–2026, 34 distinct PIs) | 34 | 111 | 41 | 1 | **3** | **8.82%** | 0 | 31/34 (91.18%) | 31/34 (91.18%) | 9 | 0 |
| `C67B_PKU_SLS_Ring3_Baseline` | PKU SLS Independent Ring-3 Baseline (2024–2026, 35 distinct PIs) | 35 | 244 | 25 | 0 | **1** | **2.86%** | 3 | 34/35 (97.14%) | 31/35 (88.57%) | 0 | 0 |
| `C67A_LinFengLi` | Lin-Feng Li Escalation (SYSU SLS, non-overlapping) | 5 | 24 | 5 | 0 | **0** | **0.00%** | 0 | 5/5 (100.00%) | 5/5 (100.00%) | 0 | 0 |
| `C67A_WenjunXin` | Wenjun Xin Escalation (SYSU ZSSOM, non-overlapping) | 4 | 5 | 23 | 0 | **0** | **0.00%** | 1 | 4/4 (100.00%) | 3/4 (75.00%) | 0 | 0 |
| `C67A_JingdunXie_Rem` | Jingdun Xie Remaining Escalation (SYSUCC, non-overlapping) | 0 | 0 | 0 | 0 | **0** | **0.00%** | 0 | 0/0 (0.00%) | 0/0 (0.00%) | 0 | 0 |

> **全库质控汇总**：78 篇开源码表论文（384 个 Excel 文件）+ 94 篇 OA XML；跨论文非 P 值 exact 重复 = **0**；`statcheck` 统计决策错误 = **0**；NCBI GEO `GSE` 登录号存活率 = **89/89 (100.0%)**；付费墙/无开源码表论文共 **70** 篇已完整登记至 `need_institutional_pdf.csv`。

---

## 三、PubMed 2018–2026 宏观撤稿/勘误与 Retraction Watch 对照

| 机构单元 | 2018–2026 PubMed 总发文 | 撤稿数 (占比) | 勘误数 (占比) | 撤稿/勘误比 | RW 全历史记录 | 独立 Ring-3 Excel-L1 率 |
|---|---:|---:|---:|---:|---:|---:|
| **SYSUCC (中山大学肿瘤防治中心)** | 12,982 | 36 (0.277%) | 308 (2.373%) | 0.117 | 52 | **3/34 (8.82%)** [敏感性 2/33 = 6.06%] |
| **SYSU SLS (中山大学生命科学学院)** | 5,674 | 13 (0.229%) | 90 (1.586%) | 0.144 | 16 | **1/60 (1.67%)** [C39+C51] |
| **PKU SLS (北京大学生命科学学院)** | 6,657 | **2 (0.030%)** | 138 (2.073%) | **0.014** | **4** | **1/35 (2.86%)** [敏感性 2/35 = 5.71%] |

---

## 四、双向 Fisher 精确检验基准矩阵

### 4.1 中山大学校院对比（SYSUCC 肿瘤医院 vs 中大校本部生科院）

| 对比项 | 组 A | 组 B | 比值比 (OR) | 双尾 Fisher P 值 |
|---|---|---|---:|---:|
| SYSUCC Ring-3 Excel-L1 (Primary, 3/34) vs SYSU Main Campus SLS Baseline (1/60, C39+C51) | 3/34 (8.82%) | 1/60 (1.67%) | 5.7097 | `0.132945` |
| SYSUCC Ring-3 Excel-L1 (Sensitivity excl. dual-affil 42457944, 2/33) vs SYSU SLS Baseline (1/60) | 2/33 (6.06%) | 1/60 (1.67%) | 3.8065 | `0.286177` |
| PubMed 2018–2026 Retraction Rate: SYSUCC (36/12,982) vs SYSU SLS (13/5,674) | 36/12982 (0.28%) | 13/5674 (0.23%) | 1.2109 | `0.64222` |
| PubMed 2018–2026 Errata Rate: SYSUCC (308/12,982) vs SYSU SLS (90/5,674) | 308/12982 (2.37%) | 90/5674 (1.59%) | 1.5078 | `0.00050954` |
| ICLAC Misidentified Cell-Line Rate (OA XML): SYSUCC Ring-3 (9/41) vs PKU SLS Ring-3 (0/25) | 9/41 (21.95%) | 0/25 (0.00%) | Inf | `0.0107184` |

### 4.2 北京大学生命科学学院（PKU SLS）全国 C9 / 顶尖科研院所对标矩阵

| 对比项 | PKU SLS | 对照基准 | 比值比 (OR) | 双尾 Fisher P 值 |
|---|---|---|---:|---:|
| PKU SLS (1/35, 2.86%) vs Tsinghua SLS (4/30, 13.33%, C31) | 1/35 (2.86%) | 4/30 (13.33%) | 0.1912 | `0.172679` |
| PKU SLS (1/35, 2.86%) vs CAS CEMPS (4/30, 13.33%, C31) | 1/35 (2.86%) | 4/30 (13.33%) | 0.1912 | `0.172679` |
| PKU SLS (1/35, 2.86%) vs CAS IOZ (3/25, 12.00%, C48) | 1/35 (2.86%) | 3/25 (12.00%) | 0.2157 | `0.298399` |
| PKU SLS (1/35, 2.86%) vs USTC Main (3/25, 12.00%, C34) | 1/35 (2.86%) | 3/25 (12.00%) | 0.2157 | `0.298399` |
| PKU SLS (1/35, 2.86%) vs XMU Senior (2/44, 4.55%, C26) | 1/35 (2.86%) | 2/44 (4.55%) | 0.6176 | `1.0` |
| PKU SLS (1/35, 2.86%) vs SYSU SLS (1/60, 1.67%, C39+C51) | 1/35 (2.86%) | 1/60 (1.67%) | 1.7353 | `1.0` |
| PKU SLS (1/35, 2.86%) vs SYSUCC Ring-3 (3/34, 8.82%, C67-A) | 1/35 (2.86%) | 3/34 (8.82%) | 0.3039 | `0.356478` |
| PKU SLS (1/35, 2.86%) vs Pooled High-Rate Elite Baselines (THU+CEMPS+IOZ+USTC = 14/110, 12.73%) | 1/35 (2.86%) | 14/110 (12.73%) | 0.2017 | `0.11859` |
| Sensitivity [PKU SLS incl. 41957282 = 2/35, 5.71%] vs Tsinghua SLS (4/30, 13.33%) | 2/35 (5.71%) | 4/30 (13.33%) | 0.3939 | `0.402543` |
| PubMed 2018–2026 Retraction Rate: PKU SLS (2/6,657, 0.030%) vs SYSUCC (36/12,982, 0.277%) | 2/6657 (0.03%) | 36/12982 (0.28%) | 0.1081 | `4.4304e-05` |
| PubMed 2018–2026 Retraction Rate: PKU SLS (2/6,657, 0.030%) vs SYSU SLS (13/5,674, 0.229%) | 2/6657 (0.03%) | 13/5674 (0.23%) | 0.1309 | `0.00274603` |

---

## 五、逐篇核验实锤列表（4 篇 L1 铁证 + 4 篇 L2 瑕疵，零误报）

### 1. 🔴 铁证 L1 — `PMID 38906867` | *Nat Commun* (2024) | Xiao Zhang (张晓, SYSUCC) 【未撤稿 / 零 Editor's Note】
- **所属池**: `C67A_SYSUCC_Ring3_Baseline` | **DOI**: `10.1038/s41467-024-49546-w`
- **标题**: A cocktail nanovaccine targeting key entry glycoproteins elicits high neutralizing antibody levels against EBV infection.
- **文件与元数据**: `41467_2024_49546_MOESM4_ESM.xlsx`（目标页 `<f>` 公式数 = `0`；`creator=ZL; lastModifiedBy=ling zhong; modified=2024-06-07T15:09:00Z`）
- **涉事图板**: `Figure1 (Panel I) + FigureS8 (Panel G)`
- **异常机制**: Integer-Offset Decimal-Preserving Fabrication (12/12 5-decimal cells) + Exact Mouse Dilution-Curve Clone (8/8)
- **逐格原始 XML 核验实据**: Zero formulas (<f>=0 across all 38 sheets). In Figure1 Panel I (CpG release kinetics %, 1–48 h), ALL 12/12 5-decimal values of NP-gB(%) Reps 1–2 (I124:J129) were fabricated from NP-gHgL(%) Reps 1–2 (F124:G129) via exact integer offsets preserving all 5 decimal places to 15-digit IEEE-754 precision: Rep 1 (+10, +10, +3, +10, +4, -2: 14.28508->24.28508, 23.44195->33.44195, 39.49264->42.49264, 64.84898->74.84898, 84.19134->88.19134, 92.62808->90.62808); Rep 2 (+10, +20, +10, +10, +3, +0: 17.98641->27.98641, 18.01121->38.01121, 33.11958->43.11958, 68.82309->78.82309, 86.23122->89.23122, 89.72673==89.72673; P<1e-60). Additionally, in FigureS8 Panel G (NP-gHgL serial dilution 10..1280), Mouse 1 (C51:C58) and Mouse 2 (D51:D58) are 8/8 bit-exact [92.4, 89.5, 71.4, 63, 42, 17.2, 20.1, 23.7]. Paper also uses ICLAC HeLa-contaminated CNE2 and HNE1 lines.

### 2. 🔴 铁证 L1 — `PMID 40691404` | *Nat Genet* (2025) | Ming-Yuan Chen (陈明远, SYSUCC) 【⚠️ 已挂 LIVE Editor's Note】
- **所属池**: `C67A_SYSUCC_Ring3_Baseline` | **DOI**: `10.1038/s41588-025-02253-8`
- **标题**: Single-cell and spatial transcriptomics reveal mechanisms of radioresistance and immune escape in recurrent nasopharyngeal carcinoma.
- **文件与元数据**: `41588_2025_2253_MOESM13_ESM.xlsx`（目标页 `<f>` 公式数 = `0`；`creator=SQL; lastModifiedBy=xiao liu; modified=2025-04-12T20:32:05Z`）
- **涉事图板**: `Extended Data Fig. 3g`
- **异常机制**: Constant ±0.02 Hand-Edited Matrix Fabrication Across Two Cell Lines (C666 vs TW03) & Treatment Groups (MCAM- vs MCAM+)
- **逐格原始 XML 核验实据**: Carries an active Nature Genetics Editor's Note alerting readers to data reliability concerns. Zero formulas (<f>=0) on sheet Extended Data Fig.3g (MTT proliferation OD of C666 and TW03 NPC cell lines co-cultured with PBS, MCAM(-) or MCAM(+) CAFs at 24h–120h). Across ALL 45 paired OD cells between two distinct NPC cell lines (C666 B3:J7 vs TW03 B10:J14), Pearson r = 0.992296 and 26/45 (57.8%) cells differ by literally ±0.02 (including PBS Rep 1 exact -0.02 at all 5/5 timepoints: [0.22,0.43,0.58,0.81,1.21] -> [0.20,0.41,0.56,0.79,1.19]). Within C666, MCAM(+) (H3:J7) vs MCAM(-) (E3:G7) yields r = 0.997837 with 15/15 (100%) cells differing exclusively by ±0.02 (12/15) or -0.04 (3/15), including Rep 2 exact +0.02 across all 5/5 timepoints ([0.27,0.56,0.62,0.85,1.23] -> [0.29,0.58,0.64,0.87,1.25]).

### 3. 🔴 铁证 L1 — `PMID 42457944` | *Nat Cancer* (2026) | Shuibin Lin (林水宾, SYSU 1st Affil Hosp & State Key Lab of Oncology in South China / SYSUCC) 【未撤稿 / 零 Editor's Note】
- **所属池**: `C67A_SYSUCC_Ring3_Baseline` | **DOI**: `10.1038/s43018-026-01190-7`
- **标题**: PAPOLA-mediated hyperactive polyadenylation promotes leukemogenesis and leukemia stem cell self-renewal through metabolic reprogramming.
- **文件与元数据**: `43018_2026_1190_MOESM7_ESM.xlsx`（目标页 `<f>` 公式数 = `0`；`creator=ZYT; lastModifiedBy=86155; modified=2026-06-17T09:26:10Z`）
- **涉事图板**: `Fig. 5b (Sheet1!E3:J518)`
- **异常机制**: Control-Group Stuffing with Threshold-Filtered AML Patients (<8.10: 123/123) + Artificial Hard Ceiling (<9.00) (Fisher P = 1.72e-111)
- **逐格原始 XML 核验实据**: Zero formulas (<f>=0). In Fig. 5b (GSTM2 expression in Normal vs 5 AML cytogenetic subtypes: inv(16), t(8;21), t(15;17), t(11q23), Complex), rows 305–427 (123 consecutive values, mean=7.5012) of the Normal control column (E3:E518, n=516) consist of EXACTLY 123/123 (100.0%) of all AML subtype patients with GSTM2 < 8.10 and 0/284 (0.0%) of AML subtype patients with GSTM2 >= 8.10 (two-sided Fisher P = 1.72e-111), pasted verbatim in contiguous subtype-block order: Complex (36/36, E305:E340), inv(16) (13/13, E341:E353), t(15;17) (4/4, E354:E357), t(8;21) (54/54, E358:E411), t(11q23) (16/16, E412:E427). Simultaneously, Normal[0:302] are 302/302 < 8.10 (max=8.0940) and Normal[425:516] (91 rows) lie strictly in [8.1024, 8.9906] with a hard ceiling at 9.00 (0/516 >= 9.00), depressing the Normal baseline distribution relative to AML subtypes. Note: Shuibin Lin holds dual affiliations (1st: SYSU First Affiliated Hospital; 3rd: State Key Lab of Oncology in South China / SYSUCC).

### 4. 🔴 铁证 L1 — `PMID 41813825` | *Nat Plants* (2026) | Yuling Jiao (焦雨铃, PKU SLS & PKU-CLS) 【未撤稿 / 零 Editor's Note】
- **所属池**: `C67B_PKU_SLS_Ring3_Baseline` | **DOI**: `10.1038/s41477-026-02246-3`
- **标题**: Grass inflorescence morphodynamics guides yield improvement in wheat.
- **文件与元数据**: `41477_2026_2246_MOESM11_ESM.xlsx`（目标页 `<f>` 公式数 = `0`；`creator=(empty); lastModifiedBy=(empty); modified=2026-01-31T08:02:46Z`）
- **涉事图板**: `ED Fig. 6b == Fig. 7f; Fig. 7d == ED Fig. 7a; ED Fig. 7a/b/c; ED Fig. 5a/h; Fig. 5n`
- **异常机制**: Multi-Sheet Cross-Cultivar Exact Block Clone (60/60) + Multi-City/Multi-Sowing-Density Field-Trial Copy-Jitter + Arithmetic-Progression qPCR
- **逐格原始 XML 核验实据**: Zero formulas (<f>=0) on all six affected sheets (Fig4, Fig6, Fig7, ED_Fig4, ED_Fig5, ED_Fig7). (1) Cross-cultivar/cross-construct exact clone: ALL 60/60 individual spikelet counts (3 groups x n=20) of Extended Data Fig. 6b (cv. NC4, gTaRA2-D/duo2#1, #2; Fig6!A3:C22) are 100.0% bit-exact to Fig. 7f (cv. Fielder, gTaRA-D2/tara2_m1#1, #2; Fig7!A9:C28). (2) Greenhouse-to-Field exact clone: Greenhouse Fielder (Fig. 7d/7f, n=20) is 20/20 (100%) bit-exact to Changping 2021/2022 field-trial low-density Fielder (ED Fig. 7a!D5:D24) and 18/20 (90%) bit-exact to Changping high-density Fielder (ED Fig. 7a!J5:J24). (3) Multi-city (~300 km apart: Zhaoxian, Hebei vs Changping, Beijing) & multi-sowing-density (180 vs 360 seeds/m2) copy-jitter cloning: ED Fig. 7a Spikelet CP_low==CP_high 51/60 (85.0%) & ZX_high==CP_high 45/60 (75.0%); ED Fig. 7b Tiller ZX_low==ZX_high 46/60 (76.7%) & CP_low==CP_high 37/60 (61.7%); ED Fig. 7c Grain/spike (range 50–80) ZX_high(Hebei)==CP_high(Beijing) 41/60 (68.3%); ED Fig. 5a NC4/duo2 Grain/spike (range 40–85) low vs high density 59/80 (73.8%, r=0.931–0.964 across all 4 groups). (4) Fig. 5n Histone H4 RT-qPCR triplicates are exact +0.01 arithmetic progressions: NC4=[1.02, 1.03, 1.04], duo2=[6.23, 6.24, 6.25].

### 5. 🟡 核验 L2 — `PMID 41957282` | *Nat Chem Biol* (2026) | Xiaoguang Lei (雷晓光, PKU SLS / PKU-CLS) 【未撤稿 / 零 Editor's Note】
- **所属池**: `C67B_PKU_SLS_Ring3_Baseline` | **DOI**: `10.1038/s41589-026-02195-0`
- **标题**: Development of a clinically viable MRGPRX4 inverse agonist for cholestatic itch treatment.
- **文件与元数据**: `41589_2026_2195_MOESM9_ESM.xlsx (vs MOESM8)`（目标页 `<f>` 公式数 = `0`；`creator=Jun Yang`）
- **涉事图板**: `Figure 3l (WT control curve) vs Figure 2f`
- **异常机制**: Synthetic Midpoint-Padded 3rd Replicate on WT Control Curve Only (R3 == (R1+R2)/2, 9/9 concentrations)
- **逐格原始 XML 核验实据**: Zero formulas (<f>=0 across all 12 MOESM files). In Figure 3l (MOESM9), WT Replicate 3 (D7:D15) equals (Replicate 1 + Replicate 2)/2 EXACTLY across all 9/9 concentrations (-9 to -5), retaining IEEE-754 half-sum artifacts (6.300000000000001, 99.85499999999999, 101.17500000000001), whereas Figure 2f (MOESM8) plots the same WT data with n=2 (SD=|R1-R2|/sqrt(2)). All 10/10 mutant dose-response curves (Y254A..K96A) in Figure 3l have genuine independent n=3 replicates. Classified conservatively as L2 (padding a reused n=2 WT control curve with its mean to match n=3; shrinks WT SEM without changing WT mean/IC50).

### 6. 🟡 核验 L2 — `PMID 40389608` | *Nat Methods* (2025) | Zhixing Chen (陈知行, PKU SLS / Future Tech) 【未撤稿 / 零 Editor's Note】
- **所属池**: `C67B_PKU_SLS_Ring3_Baseline` | **DOI**: `10.1038/s41592-025-02693-4`
- **标题**: A palette of bridged bicycle-strengthened fluorophores.
- **文件与元数据**: `41592_2025_2693_MOESM11_ESM.xlsx`（目标页 `<f>` 公式数 = `0`；`creator=钧维 张; lastModifiedBy=钧维 张; modified=2025-02-26T13:15:14Z`）
- **涉事图板**: `Figure 5d (SiR-HTL)`
- **异常机制**: Isolated Single-Column Exact Photobleaching Trace Duplication (40/40 frames)
- **逐格原始 XML 核验实据**: Zero formulas (<f>=0). In Figure 5d (Normalized Intensity-SiR-HTL, 6 replicate traces), Col K (Cell 4) and Col L (Cell 5) are 40/40 bit-exact to 8 decimal places ([1, 0.89365667, 0.8120935, 0.80379581, 0.74906116, ...]). No other duplicate columns found across all 4 MOESM workbooks; classified as isolated L2 copy-paste error.

### 7. 🟡 核验 L2 — `PMID 42401543` | *Nat Commun* (2026) | Genji Qin (秦跟基, PKU SLS) 【未撤稿 / 零 Editor's Note】
- **所属池**: `C67B_PKU_SLS_Ring3_Baseline` | **DOI**: `10.1038/s41467-026-75154-x`
- **标题**: The BZR1-BLH1-PIF4 feedback module acts as a molecular amplifier for precise thermomorphogenesis in Arabidopsis.
- **文件与元数据**: `41467_2026_75154_MOESM4_ESM.xlsx`（目标页 `<f>` 公式数 = `0`；`creator=qinwenqi; lastModifiedBy=wenqi qin; modified=2026-06-19T05:26:40Z`）
- **涉事图板**: `Figure 2j -> Figure 6l (35S-BLH1-GFP L1)`
- **异常机制**: Undisclosed Cross-Experiment Control Recycling (50/50 seedlings) with Manual Rounding Transcription Errors
- **逐格原始 XML 核验实据**: Zero formulas (<f>=0). In Figure 6l (cotyledon angles of WT, 35S-PIF4-FLAG, 35S-BLH1-GFP L1, and double line), while WT uses a distinct concurrent batch (n=34,35) and Fig. 6k measured n=(31,32) on 35S-BLH1-GFP L1, Fig. 6l's 35S-BLH1-GFP L1 (n=25,25; AN4:AO28) silently recycles all 50/50 measurements from Fig. 2j (Y4:Z28, 3-decimal), manually rounded to 2 decimals with 4 transcription discrepancies (144.233->144.24, 142.279->142.37 [digit swap], 133.361->133.37, 145.222->145.24). Classified as L2 undisclosed cross-experiment control reuse.

### 8. 🟡 核验 L2 — `PMID 42315515` | *Nat Commun* (2026) | Xia Feng (co-senior: Wenjun Xin 信文君, SYSU Zhongshan School of Medicine) 【未撤稿 / 零 Editor's Note】
- **所属池**: `C67A_WenjunXin` | **DOI**: `10.1038/s41467-026-74217-3`
- **标题**: Lateral septum GABAergic neurons mediate the effects of dexmedetomidine on allodynia and sleep in a male mouse model of neuropathic pain.
- **文件与元数据**: `41467_2026_74217_MOESM4_ESM.xlsx`（目标页 `<f>` 公式数 = `0`；`creator=fan fighting; lastModifiedBy=fighting fan; modified=2026-05-29T13:01:22Z`）
- **涉事图板**: `Figure 1 (Panel 1B SNI Day 21 vs Panel 1L SNI+Saline 2h)`
- **异常机制**: 5/6 Ordered Mouse Von Frey PWT Row Match Across Two Panels (1 mouse altered)
- **逐格原始 XML 核验实据**: Zero formulas (<f>=0) on Figure 1. Panel 1B SNI Day 21 (J6:O6: [0.415, 0.132, 0.0275, 0.0364, 0.1904, 0.2767]) and Panel 1L SNI+Saline 2h (K36:P36: [0.415, 0.132, 0.0275, 0.0364, 0.1904, 0.2257]) share 5/6 identical discrete Von Frey PWT outcomes in exact mouse order (chance probability ~1.3e-6), with only Mouse 6 changed (0.2767->0.2257). Only 1 such row pair occurs across 107 float rows in 16 sheets; conservatively classified as L2 rather than L1 (possible reuse of Day-21 SNI cohort with 1 mouse modified).

---

## 六、零误报排除清单（典型良性/技术性伪阳性排除记录）

- ✅ **已排除（CLEAN）**: SYSUCC 41090348 (Liao D, JCI 2025 Fig. 2O/2P): .xxx118/.xxx451/.xxx784 fractional tail quantization proven benign technical-triplicate mean (1/300 spacing) minus constant reference normalizer.
- ✅ **已排除（CLEAN）**: SYSUCC 41813900 (Nature 2026 MOESM7 vs MOESM8): shared RAT clinical trial arm (n=110) plotted in Fig. 4 and ED Fig. 3.
- ✅ **已排除（CLEAN）**: SYSUCC 41629701 (Zeng MS, Nature 2026): 4-fold serial dilution + 1-decimal mouse / 2-decimal macaque weights.
- ✅ **已排除（CLEAN）**: SYSUCC 41986726 (Xu M, Nature 2026): reciprocal biallelic HLA residue encoding (AA_A70Q vs AA_A70H).
- ✅ **已排除（CLEAN）**: SYSUCC 41173874 (Gao S, Nat Commun 2025): Poisson sqrt(Counts) histogram error bars.
- ✅ **已排除（CLEAN）**: PKU 40461459 (Wang X, Nat Commun 2025): DIA-ABPP multi-cysteine shared peptides.
- ✅ **已排除（CLEAN）**: PKU 40437094 (Zhang Z, Nature 2025): shared thymus CM09 SampleIDs across ED Fig. 3e and 7d.
- ✅ **已排除（CLEAN）**: PKU 40885856 (Lin Y, Commun Biol 2025): shared REGN10987 Ref_RBD neutralization curve.
- ✅ **已排除（CLEAN）**: PKU 42062292 (Zhou Y, Nat Commun 2026): 1/108 adjacent calcium-imaging ROI row duplication (cellIndex 50==51, logged as benign export glitch).
- ✅ **已排除（CLEAN）**: PKU 40603633 (Xie XS, Nat Genet 2025): 1/810 adjacent single-cell RMSD row duplication (cell_299==cell_300 with unique sequencing QC, benign export glitch).
- ✅ **已排除（CLEAN）**: Lin-Feng Li (C67A_LinFengLi): 5/5 non-overlapping papers 100% CLEAN (Hi-C PCA scores, 100 kb genomic windows, rational /13 fractions).