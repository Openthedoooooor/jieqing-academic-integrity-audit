# 集群 C29 专项三环法证调查报告：浙江大学医学院附属第二医院（浙大二院）心血管内科及全院独立基线审查

**审查代号**：Cluster C29 (`cluster_C29_zju2_cardiology`)  
**生成时间（UTC）**：2026-12-15T19:55:13Z  
**审计原则**：Zero-FP（零误报，100% 原始工作簿单元格级断言复核）、严格去重不重叠（剔除 C7 已审 14 篇 `Xinyang Hu` Source Data 论文及 Agent 8 Wave-3 跨集群线索）、零连坐（严格区分纯心内科与挂靠全重实验室非心内课题组，完整披露干净分母）

---

## 一、执行摘要（Executive Summary）

紧随 C7 集群在浙大二院心血管内科核心课题组（`Xinyang Hu` 共同通讯）发现 3/14（21.43%）未撤稿 Nature 系列 Source Data L1 铁证（含 2026 年 *Nature* 主刊 `s41586-026-10346-5` 六因子零公式一维仿射坍缩、*Nat Cardiovasc Res* 2025 与 *Nat Commun* 2023）之后，C29 专班立即启动**严格互斥的三环扩展调查与全院对照基线审计**（所有重计算在 R2 服务器完成，全流程仅采集合法公开 OA/ESM/AWS S3 源数据）：

1. **全新无重叠审计总量**：共检索并筛选 **616 篇**未撤稿目标论文，成功下载并完成全套 Source Data 法证扫描 **104 篇全新未撤稿论文（348 份 Excel 工作簿）** + **389 篇 OA 全文 XML（`statcheck` 检出 0 例统计学决策错误）**，另登记 **195 篇** Ring 1 心内科核心领袖付费墙论文至 `need_institutional_pdf.csv`。
2. **新增 10 篇 100% 单元格级断言复核的未撤稿 L1 铁证（全新总 L1 率 `10 / 104 = 9.62%`）+ 2 篇保守列管 L2 观察名单 + `94 / 104 = 90.38%` L1-CLEAN 干净分母**：
   - **Ring 1（心内科核心领导层，剔除 C7 14 篇后剩余 7 篇开放 XLSX）**：**`0 / 7`（0.00%）L1**（100% L1 干净！仅 1 篇列为保守 L2 观察：`PMID 38228638` *Nat Commun* 2024 `Fig. 3b` DLS 粒径曲线单格平移+`×0.9994` 重标定，等待原始 `.dts` 核验）。
   - **Ring 2A（纯浙大二院心血管内科扩展层，25 篇开放 XLSX）**：**`1 / 25`（4.00%）L1**（`PMID 41513664` *Nat Commun* 2026，`Zhuo-Xian Meng` 浙大二院心内科共通讯、武汉大学 `Yong Liu` 主导：`FIG.3k` 9 组×40 时间点 = **360 单元格**钙信号整块复制 + `FIG.1d` 2 只高脂鼠连续 **13/13 周**体重逐周全等 + `NC` 第 15/16 周 **11/40 只鼠**全等）+ 1 篇保守 L2（`PMID 38926505` *Nat Cell Biol* 2024 清华主导、浙大二院心内科中间作者）；**`24 / 25`（96.00%）L1 干净**。
   - **Ring 2B（经血管植入器械全国重点实验室挂靠的非心内联合/兼聘课题组，25 篇开放 XLSX）**：**`4 / 25`（16.00%）L1**，涵盖 **4 篇顶刊重磅铁证**：
     - **`PMID 39322678` (*Nature* 2024) ↔ `PMID 40229436` (*Nature Cell Biology* 2025)**（`Long Zhang / Fangfang Zhou`，浙大生研院/全重/浙大二院放疗科）：**跨刊、跨蛋白（`AARS1+丙氨酸` → `RIG-I-WT+dsRNA`）MST 结合曲线克隆**——16/16 误差棒小数点后 6 位全等、8/16 均值 9 位全等、余 8/16 均值仅手改首位数而完整保留 7–9 位随机小数尾，且 *Nature* 2024 自身内部存在精确 `+0.200000000` / `+0.400000000` 平移与 `-0.01` 不对称手改！
     - **`PMID 40485562` (*eLife* 2025)**（`Hai Huang`，浙大二院/浙大细胞生物/全重）：`Fig 5L` (`fj-ko cell2`) 从第 121 帧起连续 11 帧克隆 `Fig 5K` (`control cell4`)——前 7 帧 5 位小数逐位全等，后 4 帧手减精确整数 `-1, -2, -2, -2` 并保留全部 6 位小数尾！
     - **`PMID 40164598` (*Nat Commun* 2025)**（`Jianmin Zhang / Ligen Shi`，**浙大二院神经外科 + 全重**）：`Fig. 2L`（野生型 MCAO 小鼠 `Control diet vs PLX5622` 药膳实验）12/12 只小鼠血管覆盖率（至小数点后 8 位）被原封不动克隆至 `Fig. 7G`（`CCR2-KO` 小鼠 `Lenti-control vs Lenti-Mafb` 慢病毒巨噬细胞移植实验）！
   - **Ring 2C（浙大二院非心内科 + 院外心血管研究所合作，2 篇开放 XLSX）**：**`1 / 2`（50.00%）L1**（`PMID 40593548` *Nat Commun* 2025，**浙大二院生殖医学科 `Min Jin`** + 上海新华医院心血管所 `Li Zhang`：`Figure6J` 肛温纵表 `ACK2` 第 2 天与第 11 天 7/8 只鼠全等、`Control` 第 0 天与第 14 天 5/7 只鼠全等）。
   - **Ring 3（浙大二院其他科室完全独立无偏随机基线，2020–2026，确定性随机抽样 `seed=20260729`，45 篇开放 XLSX）**：**`4 / 45`（8.89%）L1**，**`41 / 45`（91.11%）L1 干净**：
     - **`PMID 33398195` (*Nature Metabolism* 2021)**（`Tianhua Zhou / Liangjing Wang / Aifu Lin`，**消化内科**）：Seahorse 曲线三重造假（`shGAS5 #1 == #2` 12/12；`EV rep2 == shScr rep1` 7 点全等 + 5 个峰值精确手移 `+100/-10` 保 4 位小数尾；`EV rep3 == shScr rep2 × 1.200000` 占 11/12 时间点）。
     - **`PMID 35393429` (*Nat Commun* 2022)**（`Rong Zhang`，**检验科** + 中国农大）：`Suppl. Fig. 14b-c` 下半区直接遗留 **370 条活体 OOXML 造假公式**（`=(B84+C84)/2` 至 `=(N162+O162)/2` 直接写入第 3 复孔列！），上半区粘贴为值留有 **272 处**硬编码中点复孔（将 `n=2` 伪造为 `n=3`），叠加 `Fig 3a-c` RT-PCR 跨菌株/手改克隆。
     - **`PMID 39406733` (*Nat Commun* 2024)**（`Min Li / Jian-Bo Wang`，**综合 ICU** + 湖南师大）：三重 L1——`Supp Fig. 10` 不同突变体与底物 **33/33** 个 16 位 IEEE 浮点全等、`Supp Fig. 27` 不同植物来源糖基转移酶 (`FcCGT` vs `NnGT`) **27/27** 个 16 位浮点全等、`Fig. 2c` 精确 `+0.0900000000000`（13 位小数）与 10 位长尾克隆。
     - **`PMID 41507189` (*Nat Commun* 2026)**（`Huiqun Hu / Jingyan Xia / Feng Xu`，**100% 浙大二院感染科 + 放疗科主导**）：双重 L1——`Fig. 2j`（`RAW 264.7` 巨噬细胞）与 `Fig. 2k`（`MLE-12` 肺上皮细胞）**40/40** 个 ELISA 单元格逐位全等；`Fig. 7g`（细胞因子 `IL-1β/TNF-α/IL-6`，单位 `pg/mL`）的 `IR+RU.521-EVs NPs` 组 **12/12** 个 5 位小数浮点被原封不动复制到 `Fig. 7h`（氧化应激指标 `CAT/SOD/MDA`，单位 `%`）！
3. **跨集群非重叠医院语境交叉引用（严禁重复计数）**：Agent 8 Wave-3（739 篇普查）在浙大二院/浙大药学院 `Ji Cao / Bo Yang / Jun Li` 团队的 *Nature Cancer*（2026-12-02，DOI `10.1038/s43018-026-01284-2`，PMID `43126908`）中亦独立检出 `Extended Data Fig. 7j` 全部 4/4 组（32 单元格）精确等比克隆（`r=1.0000000`）。经核实，该文位于我方 Ring 3 216 篇候选池中、但未落入 45 篇随机样本，不计入 Ring 3 4/45 分母，仅作全院语境印证。
4. **核心流行病学结论（Fisher 精确检验，拒绝连坐，精准画像）**：
   - **纯心内科整体 vs 全院独立基线并无升高**：合并 C7 + Ring 1 + Ring 2A 全部纯心内科开放 Source Data 论文（`4 / 46 = 8.70%`）与全院其他科室 Ring 3 无偏随机基线（`4 / 45 = 8.89%`）**完全持平**（Rate Ratio = `0.978`，双侧 Fisher `p = 1.000`）！
   - **纯心内科内部呈明显“单点核心实验室聚焦”特征**：`Xinyang Hu` 种子实验室（C7 `3 / 14 = 21.43%`）相对心内科其他所有课题组（Ring 1 + Ring 2A 合并 `1 / 32 = 3.13%`）呈现 **6.86 倍**（OR = `8.46`, 单侧 `p = 0.077`, 双侧 `p = 0.077`）富集趋势，证明问题高度聚焦而非整个心内科普遍沦陷。
   - **真正的全院级警讯在于“跨科室顶刊 Source Data 系统性高发”**：合并 C7 + C29 全部 118 篇无重叠浙大二院开放 Source Data 论文，总 L1 率达 **`13 / 118 = 11.02%`**（C29 新增 `10 / 104 = 9.62%`），且遍及 **8 个独立学科/联合平台**（心内科、神经外科、放疗科/浙大生研院全重、细胞生物全重、感染科、消化内科、检验科、综合 ICU、生殖医学科），与该院 Retraction Watch **76 条记录（69 篇撤稿，其中 66/69 = 95.7% 位于非心内科）**的院级背景高度吻合。

---

## 二、浙大二院全院历史撤稿与勘误基线（Retraction Watch + PubMed）

严格限定机构为 `Second Affiliated Hospital, Zhejiang University`（排除温州医科大学附二院、浙江中医药大学附二院等同省混淆机构）：

| 维度 | 心血管内科（Cardiology） | 浙大二院其他科室（Other Depts） | 浙大二院全院合计 |
|---|---:|---:|---:|
| **Retraction Watch 总记录数** | 5 条（涵盖 3 篇独立论文） | 71 条 | **76 条** |
| **RW 撤稿（Retraction）** | 3 篇（其中 1 篇撤后恢复/转勘误） | 66 篇 | **69 篇** |
| **RW 关切声明（EoC）/ 勘误（Correction）** | 1 Correction / 1 Reinstatement | 3 EoC / 2 Correction | **3 EoC / 3 Correction / 1 Reinst.** |
| **PubMed 勘误/EoC（2016–2026）** | 21 篇 | 191 篇 | **212 篇** |
| **RW 高峰与主要事由** | 图像/数据重复（`pone.0103587`, `s13287-021-02519-y`, `CIRCRESAHA.116.308301`） | 2023 年达峰（20 篇）；含 18 篇 Paper Mill、13 篇 Computer-Generated | 95.7% 历史撤稿分布于非心内科 |

---

## 三、三环互斥队列审计统计与干净分母（Zero Overlap）

| 队列分层 | 互斥说明 | 检索筛选篇数 | 实审开放 XLSX 篇数 | 实审工作簿数 | OA XML `statcheck` 篇数（决策错） | 核实 L1 篇数 | 保守 L2 观察 | **L1-CLEAN 干净篇数（占比）** | **核实 L1 率** |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *(参考) C7 种子层：`Xinyang Hu`* | *C7 已审，C29 严格剔除* | *105* | *14* | *26* | *68 (0)* | *3* | *0* | *11 (78.57%)* | *21.43%* |
| **C29 Ring 1：心内科核心领袖层** | 剔除 C7 14 篇后全部非重叠核心 PI | 432 | **7** | 9 | 237 (0) | **0** | 1 | **7 (100.00%)** | **0.00%** |
| **C29 Ring 2A：纯心内科扩展层** | 明确归属浙大二院心内科 | 25* | **25** | 89 | 21 (0) | **1** | 1 | **24 (96.00%)** | **4.00%** |
| **C29 Ring 2B：经血管全重非心内层** | 经血管植入器械全重兼聘/联合课题组 | 25* | **25** | 98 | 19 (0) | **4** | 0 | **21 (84.00%)** | **16.00%** |
| **C29 Ring 2C：院内他科+院外心研所** | 生殖医学科/公卫 + 院外心血管所 | 2* | **2** | 2 | 2 (0) | **1** | 0 | **1 (50.00%)** | **50.00%** |
| **C29 Ring 2 小计（2A+2B+2C）** | 严格互斥 Ring 1 & C7 | 121 | **52** | 189 | 98 (0) | **6** | 1 | **46 (88.46%)** | **11.54%** |
| **C29 Ring 3：全院他科独立基线** | 2020–2026 随机无偏抽样（`seed=20260729`） | 63 | **45** | 150 | 54 (0) | **4** | 0 | **41 (91.11%)** | **8.89%** |
| **C29 全新无重叠总计（R1+R2+R3）** | **100% 全新审计，0 重叠** | **616** | **104** | **348** | **389 (0)** | **10** | **2** | **94 (90.38%)** | **9.62%** |
| *(汇总) 浙大二院 C7 + C29 全景* | *14 + 104 严格互斥合并* | *721* | *118* | *374* | *457 (0)* | *13* | *2* | *105 (88.98%)* | *11.02%* |

*注：Ring 2 共检索 121 篇开放源数据期刊候选文，其中 52 篇实际含有可下载 `.xlsx`/`.xls` 源数据文件，按逐作者机构精准细分至 2A（25）/ 2B（25）/ 2C（2）。另 195 篇 Ring 1 心内科核心领袖付费墙论文已完整记录至 `need_institutional_pdf.csv`（0 篇越权抓取）。*

---

## 四、Fisher 精确检验与院内聚集度分析

| 检验编号 | 对比组（Group 1 vs Group 2） | Group 1 L1/N（95% Wilson CI） | Group 2 L1/N（95% Wilson CI） | Rate Ratio | Odds Ratio | 双侧 Fisher `p` | 单侧 `p` (G1>G2) | 流行病学解读 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `T1_Pure_Cardio_All_vs_Ring3_Baseline` | Pure SAHZU Cardiology All (C7[14]+R1[7]+R2A[25]=46) vs SAHZU Other-Dept Ring 3 Baseline (45) | 4/46 = **8.70%** (3.43%–20.32%) | 4/45 = **8.89%** (3.51%–20.73%) | **0.978×** | 0.976 | `1.0` | `0.65548` | 纯心内科整体与全院基线完全持平（无全科性升高） |
| `T2_XinyangHu_SeedLab_vs_Other_Pure_Cardio` | Focal Xinyang Hu Lab (C7=14) vs All Other Pure SAHZU Cardiology (R1[7]+R2A[25]=32) | 3/14 = **21.43%** (7.57%–47.59%) | 1/32 = **3.12%** (0.55%–15.74%) | **6.857×** | 8.455 | `0.07751` | `0.07751` | 纯心内内部高度聚焦于种子课题组（6.86×，边际显著） |
| `T3_XinyangHu_SeedLab_vs_Ring3_Baseline` | Focal Xinyang Hu Lab (C7=14) vs SAHZU Other-Dept Ring 3 Baseline (45) | 3/14 = **21.43%** (7.57%–47.59%) | 4/45 = **8.89%** (3.51%–20.73%) | **2.411×** | 2.795 | `0.33985` | `0.20683` | 种子课题组为全院基线的 2.41×（样本量所限未达 0.05） |
| `T4_C29_New_R1R2_All_vs_Ring3_Baseline` | C29 Brand-New Ring 1+2 All (59) vs SAHZU Other-Dept Ring 3 Baseline (45) | 6/59 = **10.17%** (4.74%–20.46%) | 4/45 = **8.89%** (3.51%–20.73%) | **1.144×** | 1.16 | `1.0` | `0.55085` | C29 新增 Ring 1+2 整体与全院基线相近（1.14×） |
| `T5_Ring2B_SKL_NonCardio_vs_Ring2A_PureCardio` | Ring 2B SKL Transvascular Non-Cardio (25) vs Ring 2A Pure SAHZU Cardiology (25) | 4/25 = **16.00%** (6.4%–34.65%) | 1/25 = **4.00%** (0.71%–19.54%) | **4.0×** | 4.571 | `0.34868` | `0.17434` | 全重非心内联合层 L1 率为纯心内扩展层的 4.00× |
| `T6_Ring2B_SKL_NonCardio_vs_Ring3_Baseline` | Ring 2B SKL Transvascular Non-Cardio (25) vs SAHZU Other-Dept Ring 3 Baseline (45) | 4/25 = **16.00%** (6.4%–34.65%) | 4/45 = **8.89%** (3.51%–20.73%) | **1.8×** | 1.952 | `0.4435` | `0.30049` | 全重非心内联合层高于全院基线 1.80× |
| `T7_Cardio_Plus_SKL_All_vs_SAHZU_NonCardioNonSKL` | All SAHZU Cardiology + SKL Combined (C7+R1+R2A+R2B=71) vs SAHZU Non-Cardio/Non-SKL (R3+R2C=47) | 8/71 = **11.27%** (5.82%–20.69%) | 5/47 = **10.64%** (4.63%–22.59%) | **1.059×** | 1.067 | `1.0` | `0.58244` | 心内+全重合并 vs 院内其余科室总体持平（全院普遍风险） |

---

## 五、10 篇全新核实未撤稿 L1 铁证逐案法证档案（全部经 R2 原始工作簿 `assert` 断言通过）

### C29-L1-01｜[Ring 2B (SKL Transvascular / ZJU LSI)] *Nature* (2024) — PMID `39322678` / DOI `10.1038/s41586-024-07992-y`
- **论文标题**：AARS1 and AARS2 sense L-lactate to regulate cGAS as global lysine lactyltransferases.
- **浙大二院关键作者及归属**：Long Zhang (Co-Corr, ZJU LSI & SKL Transvascular Implantation Devices SAHZU); Fangfang Zhou (Co-Corr)（State Key Lab of Transvascular Implantation Devices (SAHZU) / ZJU Life Sciences Institute）
- **源数据文件与工作表**：`41586_2024_7992_MOESM18_ESM.xlsx` :: `Extended Data Fig. 3d`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`CROSS_PAPER_MST_SOURCE + INTRA_PAPER_EXACT_OFFSET_AND_ERROR_EDIT`
- **单元格级断言核实证据**：AARS1+Alanine MST binding curve (16 doses, <f>=0) is the verbatim cross-paper donor for Nature Cell Biology 2025 (PMID 40229436, RIG-I-WT+dsRNA); PLUS intra-paper exact +0.200000000 (R15=0.538363964 vs R17=0.738363964) & +0.400000000 (R16=0.655859344 vs R24=1.055859344) to 9dp and asymmetric ±Error hand-edit (+0.02539 vs -0.01539, exact -0.01).

### C29-L1-02｜[Ring 2B (SKL Transvascular / Radiation Oncology)] *Nature Cell Biology* (2025) — PMID `40229436` / DOI `10.1038/s41556-025-01646-5`
- **论文标题**：Targeting a key disulfide linkage to regulate RIG-I condensation and cytosolic RNA-sensing.
- **浙大二院关键作者及归属**：Long Zhang (Last/Corr, SAHZU Radiation Oncology & SKL Transvascular & ZJU LSI); Fangfang Zhou (Co-Corr)（Dept of Radiation Oncology & SKL of Transvascular Implantation Devices (SAHZU) / ZJU LSI）
- **源数据文件与工作表**：`41556_2025_1646_MOESM6_ESM.xlsx` :: `Extended data Figure 6 (ED Fig. 6b)`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`CROSS_PAPER_CLONE + LEADING_DIGIT_HAND_EDIT`
- **单元格级断言核实证据**：RIG-I-WT+dsRNA MST binding curve (16 doses, <f>=0) copies ALL 16/16 ±Error values bit-for-bit to 6dp AND 8/16 Mean values bit-for-bit to 9dp from Nature 2024 (PMID 39322678, AARS1+Alanine); ALL 8 remaining Mean values have hand-edited leading digits preserving exact 7-9dp tails (e.g., 0.244837489->0.1244837489, 0.538363964->0.3418363964, 0.655859344->0.4555859344).

### C29-L1-03｜[Ring 2B (SKL Transvascular / Cell Biology)] *eLife* (2025) — PMID `40485562` / DOI `10.7554/eLife.100037`
- **论文标题**：Fat body-derived cytokine Upd2 controls disciplined migration of tracheal stem cells in Drosophila.
- **浙大二院关键作者及归属**：Hai Huang (Last/Corr, SAHZU & ZJU Dept of Cell Biology & SKL Transvascular)（SAHZU / ZJU Dept of Cell Biology & SKL of Transvascular Implantation Devices）
- **源数据文件与工作表**：`elife-100037-data1.xlsx` :: `Fig 5K vs Fig 5L`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`CROSS_GENOTYPE_TRAJECTORY_CLONE + INTEGER_HAND_SHIFT`
- **单元格级断言核实证据**：Fig 5L (fj-ko cell2, R124:R134) jumps abruptly from 6.217763 (R123) to clone 11 consecutive time frames from Fig 5K (control cell4, E124:E134): 7 frames (R124:R130) 100% bit-for-bit identical to 5dp + 4 final frames (R131:R134) hand-shifted by exact -1.000000, -2.000000, -2.000000, -2.000000 preserving all 6dp tails (10.487656->9.487656, 11.380191->9.380191, 11.648836->9.648836, 11.07514->9.07514).

### C29-L1-04｜[Ring 2B (SKL Transvascular / Neurosurgery)] *Nature Communications* (2025) — PMID `40164598` / DOI `10.1038/s41467-025-58254-y`
- **论文标题**：Repair-associated macrophages increase after early-phase microglia attenuation to promote ischemic stroke recovery.
- **浙大二院关键作者及归属**：Xiaotao Zhang (1st, SAHZU Neurosurgery & SKL Transvascular); Jianmin Zhang & Ligen Shi (Co-Corr, SAHZU Neurosurgery)（Dept of Neurosurgery & SKL of Transvascular Implantation Devices (SAHZU)）
- **源数据文件与工作表**：`41467_2025_58254_MOESM11_ESM.xlsx` :: `Figure 2 (2L) vs Figure 7 (7G)`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`CROSS_EXPERIMENT_VERBATIM_CLONE`
- **单元格级断言核实证据**：ALL 12/12 mouse vascular coverage [%] values (to 8dp: 1.88..3.13633333 & 4.38933333..6.89466667, <f>=0) from Fig. 2L (WT MCAO mice on Control diet vs PLX5622 drug diet, n=6/group, A20:B25) are 100% bit-for-bit cloned into Fig. 7G (CCR2-KO MCAO mice transplanted with Lenti-control vs Lenti-Mafb macrophages, n=6/group, B11:C16).

### C29-L1-05｜[Ring 2A (Pure SAHZU Cardiology Co-Corr)] *Nature Communications* (2026) — PMID `41513664` / DOI `10.1038/s41467-025-68276-1`
- **论文标题**：Endothelial IRE1α promotes thrombospondin-1 mRNA decay and supports metabolic stress adaptation of pancreatic islets.
- **浙大二院关键作者及归属**：Zhuo-Xian Meng (Co-Corr, SAHZU Dept of Cardiology & ZJU Pathology); 1st Xiaoge Zhang & Last/Corr Yong Liu (Wuhan Univ)（Dept of Cardiology (SAHZU, co-corr) & Wuhan University (lead lab)）
- **源数据文件与工作表**：`41467_2025_68276_MOESM4_ESM.xlsx` :: `FIG.3k & FIG.1d`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`TRIPLE_CLONE_TRACES_MICE_AND_WEEKS`
- **单元格级断言核实证据**：Three independent clones (<f>=0): (1) FIG.3k Ern1ECKO calcium traces: 9 consecutive columns CD2:CL41 == DL2:DT41 across all 40 timepoints (360/360 6dp floats bit-for-bit identical); (2) FIG.1d HFD_Body weight: Ern1fl/fl Mouse #17 (S18:S30) == Mouse #19 (U18:U30) across ALL 13/13 consecutive weeks (22.6g..48.2g); (3) FIG.1d NC_Body weight: 11/40 mice (two full 5-mouse cages C10:G10 & W10:AA10 + AN10) bit-for-bit identical between Week 15 and Week 16.

### C29-L1-06｜[Ring 2C (SAHZU Reproductive Med w/ External Cardio)] *Nature Communications* (2025) — PMID `40593548` / DOI `10.1038/s41467-025-60754-w`
- **论文标题**：Commitment of adipose-resident c-kit+ progenitors to brown adipocytes contributes to adipose tissue homeostasis and remodeling.
- **浙大二院关键作者及归属**：Qishan Chen (1st) & Min Jin (Last/Corr, SAHZU Dept of Reproductive Medicine); Li Zhang (Co-Corr, Shanghai Xinhua Hosp)（Dept of Reproductive Medicine (SAHZU; non-Cardiology, collaborated w/ Xinhua Hosp Cardiovascular Inst)）
- **源数据文件与工作表**：`41467_2025_60754_MOESM4_ESM.xlsx` :: `Figure6J`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`MULTI_TIMEPOINT_MOUSE_VECTOR_CLONE`
- **单元格级断言核实证据**：Rectal temperature longitudinal table (<f>=0): ACK2 Day 2 (B4:H4) == Day 11 (B7:H7) across 7/8 consecutive mice [36.7,37.1,37.1,36.9,36.4,36.9,36.2] (only mouse #8 edited 37.8->36.1); Control Day 0 (J3:N3) == Day 14 (J8:N8) across 5/7 consecutive mice [37.3,37.8,37.5,38.2,37.4] and Day 0 == Day 11 across 4/7 mice.

### C29-L1-07｜[Ring 3 (SAHZU Other Dept: Gastroenterology)] *Nature Metabolism* (2021) — PMID `33398195` / DOI `10.1038/s42255-020-00325-z`
- **论文标题**：Mitochondrial long non-coding RNA GAS5 tunes TCA metabolism in response to nutrient stress.
- **浙大二院关键作者及归属**：Tianhua Zhou, Liangjing Wang (Co-Corr, SAHZU Gastroenterology), Aifu Lin (Last/Corr, ZJU)（Dept of Gastroenterology (SAHZU)）
- **源数据文件与工作表**：`42255_2020_325_MOESM17_ESM.xlsx & MOESM21_ESM.xlsx` :: `Extended Data Fig. 3f vs 6f`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`SEAHORSE_EXACT_CLONE + INTEGER_SHIFT + EXACT_1.2X_SCALING`
- **单元格级断言核实证据**：Triple Seahorse OCR fabrication (<f>=0): (1) ED Fig 3f shGAS5 #1 == shGAS5 #2 on 12/12 cells (6 timepoints x 2 reps, 4dp); (2) ED Fig 6f EV rep2 == ED Fig 3f shScr rep1 on 7/12 points + exact +100,-10,+100,+100,+100 shifts preserving all 4dp tails on 5 peak points; (3) EV rep3 == shScr rep2 x 1.200000 on 11/12 points (and x1.2 - 120 on the 12th).

### C29-L1-08｜[Ring 3 (SAHZU Other Dept: Clinical Laboratory)] *Nature Communications* (2022) — PMID `35393429` / DOI `10.1038/s41467-022-29493-0`
- **论文标题**：Collateral sensitivity to pleuromutilins in vancomycin-resistant Enterococcus faecium.
- **浙大二院关键作者及归属**：Rong Zhang (Co-Corr, SAHZU Clinical Laboratory); Jianzhong Shen (Co-Corr, CAU)（Dept of Clinical Laboratory (SAHZU)）
- **源数据文件与工作表**：`41467_2022_29493_MOESM4_ESM.xlsx` :: `Suppl. Fig. 14b-c & Fig 3a-c`（原始 OOXML 公式 `<f>` = **`370`**）
- **造假模式标签**：`LIVE_OOXML_MIDPOINT_FORMULA_LEAK (370x) + HARDCODED_MIDPOINT + HAND_EDITED_RT_PCR_CLONE`
- **单元格级断言核实证据**：Double L1 + Live Formula Leak: (1) Suppl. Fig. 14b-c: 370 LIVE OOXML fabrication formulas '=(B84+C84)/2'..'=(N162+O162)/2' literally left inside the 3rd replicate column (rows 84-162), PLUS 272 pasted-as-values exact (Rep1+Rep2)/2 midpoints in rows 3-60 (w/ IEEE-754 tails like 0.6303000000000001), fabricating n=3 from n=2; (2) Fig 3a-c msrC RT-PCR: Exp.3 clones Exp.1 w/ hand-edited tenths (+0.300000, -0.010000) and resistant CAU378 Exp.2 copies sensitive CAU369 Exp.1.

### C29-L1-09｜[Ring 3 (SAHZU Other Dept: General ICU)] *Nature Communications* (2024) — PMID `39406733` / DOI `10.1038/s41467-024-53209-1`
- **论文标题**：An efficient C-glycoside production platform enabled by rationally tuning the chemoselectivity of glycosyltransferases.
- **浙大二院关键作者及归属**：Min Li (1st) & Jian-Bo Wang (Last/Corr, SAHZU Dept of General ICU & ZJU Microbiology & Hunan Normal Univ)（Dept of General Intensive Care Unit (SAHZU)）
- **源数据文件与工作表**：`41467_2024_53209_MOESM3_ESM.xlsx` :: `Supplementary Fig. 10, 27 & Fig. 2c`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`TRIPLE_PANEL_CROSS_ENZYME_CLONE + TAIL_SHIFT`
- **单元格级断言核实证据**：Triple L1 (<f>=0 in kinetic tables): (1) Supp Fig 10: MiCGT-QDP (2a, R11:R13) == MiCGT-ATD (3a, R17:R19) across 33/33 16-digit IEEE floats; (2) Supp Fig 27: distinct plant enzymes FcCGT-T149Q/A189D (R5:R7) == NnGT-S126P/C156Q/L197D (R16:R18) across 27/27 16-digit IEEE floats; (3) Fig. 2c: exact +0.0900000000000 to 13dp (0.1032854719624 vs 0.1932854719624), 10-digit shared tail (0.642359184761 vs 0.8842359184761), and cross-mutant clone (0.5341627893547).

### C29-L1-10｜[Ring 3 (SAHZU Other Dept: Infectious Dis & Radiation Oncol)] *Nature Communications* (2026) — PMID `41507189` / DOI `10.1038/s41467-025-68140-2`
- **论文标题**：Chlorella-derived extracellular vesicle-based nanogels suppress cGAS-STING for treatment of radiation-induced lung injury.
- **浙大二院关键作者及归属**：Huiqun Hu (1st, SAHZU Infectious Dis); Jingyan Xia (Co-Corr, SAHZU Radiation Oncol); Feng Xu (Last/Corr, SAHZU Infectious Dis)（Dept of Infectious Diseases & Dept of Radiation Oncology (100% SAHZU-led)）
- **源数据文件与工作表**：`41467_2025_68140_MOESM4_ESM.xlsx` :: `Fig.2 (2j vs 2k) & Fig.7 (7g vs 7h)`（原始 OOXML 公式 `<f>` = **`0`**）
- **造假模式标签**：`DOUBLE_PANEL_CROSS_CELLLINE_AND_CROSS_ASSAY_CLONE`
- **单元格级断言核实证据**：Double L1 (<f>=0): (1) Fig 2j (RAW 264.7 macrophages) == Fig 2k (MLE-12 lung epithelial cells) across ALL 40/40 IL-6 & TNF-α ELISA cells (5 groups x n=4, 5-6dp bit-for-bit identical); (2) Fig 7g (IL-1β/TNF-α/IL-6 ELISA in pg/mL) == Fig 7h (CAT/SOD/MDA oxidative assays in %) in IR+RU.521-EVs NPs group across ALL 12/12 5dp floats (AC5:AF7 == AC14:AF16).

---

## 六、2 篇保守列管 L2 观察名单（严格不计入 L1 统计）

### C29-L2-01｜[Ring 1 (SAHZU Cardiology Core Leadership)] *Nature Communications* (2024) — PMID `38228638` / DOI `10.1038/s41467-024-44726-0`
- **论文标题**：Enhancing aortic valve drug delivery with PAR2-targeting magnetic nano-cargoes for calcification alleviation.
- **关键作者与科室**：Jinyong Chen (1st), Jian An Wang & Xianbao Liu (Co-Corr, SAHZU Dept of Cardiology)
- **文件与工作表**：`41467_2024_44726_MOESM4_ESM.xlsx` :: `Fig.3 (Fig. 3b)`（`<f>=0`）
- **观察依据与未升格为 L1 原因**：Fig 3b DLS size distribution (<f>=0): PFeXCT rep3 (I7:I20) matches bare FeXCT rep3 (F6:F19) shifted down 1 geometric bin on 11/14 bins bit-for-bit and equals round_3sig(0.9994*F) on ALL 14/14 bins (r=0.99999978, max|I-F|=0.01 vs lognormal resid 1.135). Conservatively classified as L2 (excluded from L1) pending raw Malvern .dts file check.

### C29-L2-02｜[Ring 2A (Pure SAHZU Cardiology Co-Author)] *Nature Cell Biology* (2024) — PMID `38926505` / DOI `10.1038/s41556-024-01445-4`
- **论文标题**：A dual role of ERGIC-localized Rabs in TMED10-mediated unconventional protein secretion.
- **关键作者与科室**：Rui Tian & Qiming Sun (Middle co-authors, SAHZU Cardiology & ZJU Biochem); Lead/Corr: Liang Ge & Min Zhang (Tsinghua Univ)
- **文件与工作表**：`41556_2024_1445_MOESM30_ESM.xlsx` :: `Extended Data Fig. 7i`（`<f>=0`）
- **观察依据与未升格为 L1 原因**：Extended Data Fig. 7i (GM130 colocalization, n=52 cells, <f>=0): ERGIC53 col A rows R16:R20 [73.27,64.76,51.56,57.74,71.51] == R22:R26 while TMED10 differs, embedded in ~6-row periodic oscillations. Conservatively classified as L2 (excluded from L1).

---

## 七、Zero-FP 误报剔除与负向核查记录（严防冤假错案）

本轮审计严格对全部 54 篇自动化初筛候选论文逐表逐单元格人工复核，**明确排除 42 篇良性假阳性**（完整保留至干净分母），代表性剔除案例包括：
- **Ring 1 剔除**：
  - `PMID 39789010`（*Nat Commun* 2025，`Jinghai Chen` 参与）：`Fig. 7g`（`Sham/BDL/BDL+ISRIB` 羟脯氨酸）与 `Supplementary Fig. 5e` 标有完全相同组别标签的同一 4×3 表格重复粘贴，结合正文为修稿编号错贴，非跨实验造假；
  - `PMID 40568844`（*Autophagy* 2025）：小整数荧光点计数（`19=16+3`, `54=27+27`）偶发重合；
  - `PMID 34568467`（miRNA 长度整数 `21,22`）、`36998052`（临床评分整数）、`32046637`（外显子 AF 复用）；
  - **Ring 1 GEO/BioProject 在线存活核查**：35 个检索编号中 34 个公开存活；唯一返回 `count=0` 的 `PRJNA562645` 经 XML 核查系被 `38228638` 与 `40439629` 共同引用的第三方已发表人类主动脉瓣单细胞公共数据集，两文自有新测序数据（如 `GSE252268`）均公开可访问。
- **Ring 2 剔除**：`33067228`（`=B14*0.9` 为 `TotalReads × MappingRatio` 合法计算）、`39424837`（FTIR/UV-Vis/XPS 仪器基线）、`32103012`（明确声明共享 WT 对照）、`42678745`（作者原文备注 `48h (same data as CD62Llo above)`）、`41258106`（同一 MDD 队列 T 细胞与 4 项抑郁量表相关性）、`37244895`（DAVID GO 富集比例列）、`37147290`（理论 catch-bond 数学曲线）等。
- **Ring 3 剔除**：`42988938`（*Nat Metab* 2026 `Fig. 6` 同一 78 例临床队列 `P-TBK1` IHC 评分对 3 种蛋白的散点相关性）、`42754587↔42893987`（Malvern Zetasizer 固定对数粒径横轴 `0.463..0.965 nm`）、`38347199`（合法对照均值归一化）、`43052284`（箱线图 `q1_hinge == percentile25` 同义列）、`42860427`（硬件 `0.138` 量化步长+共享 `L4440` 对照）、`32005806`（共享 `eGFP/hChR2` 对照）等。

---

## 八、跨集群关联与下一阶段追踪建议

1. **立即新增高价值追踪集群建议——`Long Zhang / Fangfang Zhou`（浙大生命科学研究院 / 浙大二院放疗科 & 经血管植入器械全重）**：本轮在 Ring 2B 意外破获其 *Nature*（2024，`39322678`）↔ *Nature Cell Biology*（2025，`40229436`）跨顶刊、跨蛋白 MST 曲线系统克隆与手改首位数铁证，建议作为独立集群开展全课题组近 10 年开放源数据普查。
2. **浙大二院全院层面**：联合 C7（`Xinyang Hu` 3/14）、C29（全新 10/104，含 100% 浙大二院主导的 2026 *Nat Commun* `41507189` 与神经外科 2025 *Nat Commun* `40164598`）以及 Agent 8 Wave-3（`Ji Cao / Bo Yang` *Nature Cancer* 2026 `s43018-026-01284-2`），可见问题并非心血管内科独有，而是多学科顶刊 Source Data 质量管控缺口。
3. **付费墙跟进**：`need_institutional_pdf.csv` 已完整列出 195 篇 Ring 1 心内科核心领袖付费墙文献（含 DOI/PMID/期刊/年份），可在具备合法机构订阅权限后进行图像与 PDF 专项补充审计。
