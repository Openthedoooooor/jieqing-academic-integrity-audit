# Wave-1 实网取证报告：NSFC 生命科学/医学杰青队列统计、Source Data Excel 与 PDF 矢量图谱全量核查

- **生成时间（UTC）**：`2026-12-15T16:47:49Z`
- **执行节点**：R2 服务器隔离环境（`/home/auditor/10T3/paper_audit/vector_excel/venv`），对原始队列数据严格只读
- **合规声明**：本报告仅呈现经人工逐条核验原始 XML / Excel 单元格 / 矢量图后确认的**可复现客观技术异常或数据不一致线索**，不构成对主观学术不端的定性结论。

## 一、全队列扫描覆盖度（实测统计）

| 审计维度 | 实测扫描量 | 原始自动化告警 | 人工复核确认（L1 / L2 / L3） | 误报剔除说明 |
| :--- | :--- | :--- | :--- | :--- |
| **全队列摘要 `statcheck`** | 3,024 / 3,151 篇（抽取 4 条统计式） | 0 条不一致 | **0 / 0 / 0** | 湿实验摘要多仅报 `P < 0.01`，极少附带自由度 `df` |
| **PMC 全文 JATS XML `statcheck`** | **437** 篇含正文全文（抽取 **159** 条完整统计式） | 11 条不一致（2 条决策反转） | **1 L1 / 4 L2 / 0 L3**（涉 2 篇 *Advanced Science*） | 剔除 6 条误报（3 条明确声明单尾 F(1,df2)、2 条 1 位有效数字舍入、1 条 KS 检验 Z） |
| **JATS 临床表格 CSF / GRIM / Mean±SD P 值重算** | 437 篇全文（重算 13 表 10 行） | 5 条原始候选 | **0 / 0 / 1 L3**（涉 1 篇 RCT 基线失衡） | 剔除 4 条误报（3 条非 RCT/含 Total 汇总列、1 条 SGRQ 非整型加权量表） |
| **非 Nature 系高影响 OA 附表 `.xlsx` 审计** | 探测 484 篇 OA → 发现 124 篇 434 个 `.xlsx`；下载 260 份，完成 **206 份 / 59 篇**（跳过 54 份超大组学矩阵） | 21,087 L1 + 246 L2 原始候选（含 15 条结构项） | **2 L1 / 1 L2 / 0 L3**（涉 2 篇 *PNAS* + 1 篇 *Advanced Science*） | 系统剔除共享对照组跨图复用、RFS/DMFS 生存恒等式、基因别名/多同工型、像素刻度轴及 WPS 时区偏移 |
| **非 Nature 系 OA 矢量 PDF 图谱与散点审计** | 下载并解析 **40 篇** OA PDF（提取 **122 条矢量曲线**、**129 组矢量散点**） | 14 条原始 `VEC-FLAT` 候选 | **0 / 0 / 0**（全部确认为阴性/正常） | 视觉核验全部 14 条为平滑 IC50 / Hill 剂量效应 S 型曲线的自然渐近平台，已升级算法永久免疫 |

## 二、经人工逐格/逐句核验的重点异常清单（3 项 L1 · 5 项 L2 · 1 项 L3）

### [W1-L1-001] `L1` · PNAS (2024) · `PMC11252754` (`DOI: 10.1073/pnas.2322972121`)
- **论文标题**：Ubiquitin-induced RNF168 condensation promotes DNA double-strand break repair.
- **通讯/末位作者与机构**：Xin-Juan Fan | Department of Pathology, Henan Provincial Key Laboratory of Radiation Medicine, The First Affiliated Hospital of Zhengzhou University, Zhengzhou, Henan 450052, 
- **关联杰青基金号**：`82225040`
- **精准定位**：`pnas.2322972121.sd01.xlsx :: Raw data for Fig.5!AO39:AO123 (0.5h | RNF168) vs AR3:AR87 (5h | Δ(460-550aa)-LRM2)`
- **核验结论**：【高确定性 L1 客观异常】在 PNAS (2024) 附表 pnas.2322972121.sd01.xlsx 的 Raw data for Fig.5（对应图 5F 辐照后 γ-H2A.X DNA 损伤灶计数）中，「5h | Δ(460-550aa)-LRM2」突变体组的整列全部 85 个硬编码观测值（AR3:AR87，占该列 100%，无任何 Excel 公式），与不同时间点且不同野生型构建体「0.5h | RNF168」第 39–123 行（AO39:AO123）逐一相差精确常数 -1（AR[r] = AO[r+36] - 1，85/85 点零例外，差值集合 {-1}）。该列数据直接支撑图 5F 关于 LLPS 缺陷突变体在 5 h 时滞留更多 γ-H2A.X 损伤灶（均值 16.46 vs 野生型 14.08）的核心结论。
- **原始证据摘录**：`First 10 pairs (AO39..48 vs AR3..12): [(10, 9), (11, 10), (10, 9), (12, 11), (22, 21), (32, 31), (16, 15), (20, 19), (25, 24), (32, 31)]; Last 10 pairs (AO114..123 vs AR78..87): [(19, 18), (24, 23), (20, 19), (16, 15), (14, 13), (26, 25), (20, 19), (16, 15), (21, 20), (16, 15)]`
- **关键量化指标**：`{"matched_cells": 85, "fraction_of_target_column": "85/85 (100%)", "constant_offset": -1, "formulas_present": 0, "ao_slice_mean": 17.4588, "ar_col_mean": 16.4588, "chance_probability": "< 1e-100"}`

### [W1-L1-002] `L1` · PNAS (2026) · `PMC12890856` (`DOI: 10.1073/pnas.2517398123`)
- **论文标题**：Ufd2p promotes efficient crossover formation by destabilizing Top2p during meiosis.
- **通讯/末位作者与机构**：Chao Liu | Institute of Reproductive Health and Perinatology, Guangzhou Women and Children's Medical Center, Guangzhou Medical University, Guangzhou 510623, China.
- **关联杰青基金号**：`81925015`
- **精准定位**：`pnas.2517398123.sd01.xlsx :: Sheet1!B10:AA10 (DMA1) vs B11:AA11 (PSH1)`
- **核验结论**：【高确定性 L1 客观异常】在 PNAS (2026) 附表 pnas.2517398123.sd01.xlsx（Dataset S1，39 个酵母减数分裂候选 E3 泛素连接酶表达谱）中，位于不同染色体的两个完全独立基因 DMA1（YHR115C，Chr VIII，第 10 行）与 PSH1（YOL054W，Chr XV，第 11 行）在全部 26 个营养期/减数分裂时间点上的浮点表达数值完全逐格一致（26/26 精确相等，最大差值 0.0），系明显的整行复制粘贴错位。
- **原始证据摘录**：`DMA1 (R10) == PSH1 (R11) across all 26 columns: [28.33, 18.3, 36.56, 43.04, 38.57, 32.76, 18.87, 48.47, 45.46, 25.55] ...`
- **关键量化指标**：`{"matched_columns": "26/26 (100%)", "max_abs_diff": 0.0, "gene_a": "DMA1 (YHR115C, Chr VIII)", "gene_b": "PSH1 (YOL054W, Chr XV)"}`

### [W1-L1-003] `L1` · Advanced Science (2025) · `PMC11714174` (`DOI: 10.1002/advs.202406766`)
- **论文标题**：A Neural Circuit For Bergamot Essential Oil-Induced Anxiolytic Effects.
- **通讯/末位作者与机构**：Wenjuan Tao | College & Hospital of Stomatology, Anhui Medical University, Key Lab of Oral Diseases Research of Anhui Province, Hefei, 230032, China.
- **关联杰青基金号**：`32025017`
- **精准定位**：`PMC11714174.xml :: Figure legend (ARS-Saline n=9 vs ARS-BEO n=8)`
- **核验结论**：【高确定性 L1 统计显著性反转】全文图注报告 `t(15) = 0.0215, p = 0.0215`（ARS-Saline n=9 vs ARS-BEO n=8，df=15）。精确重算 t(15)=0.0215 对应的双尾 p = 0.98313（单尾 p = 0.49157），与报告的 p = 0.0215 在 α=0.05 边界两侧发生根本性显著性反转（Δp = 0.9616）；高概率系作者误将 p 值 0.0215 复制粘贴至 t 统计量位置（且同文另存一处严重 F 检验 p 值矛盾，见 W1-L2-001）。
- **原始证据摘录**：`...before versus during the experimental observation period (ARS-Saline, n = 9 mice; ARS-BEO, n = 8 mice; t15 = 0.0215, p = 0.0215).`
- **关键量化指标**：`{"reported_expression": "t(15) = 0.0215, p = 0.0215", "p_reported": 0.0215, "p_recomputed_2tail": 0.98313, "p_recomputed_1tail": 0.491565, "abs_p_diff": 0.96163, "decision_error": true}`

### [W1-L2-001] `L2` · Advanced Science (2025) · `PMC11714174` (`DOI: 10.1002/advs.202406766`)
- **论文标题**：A Neural Circuit For Bergamot Essential Oil-Induced Anxiolytic Effects.
- **通讯/末位作者与机构**：Wenjuan Tao | College & Hospital of Stomatology, Anhui Medical University, Key Lab of Oral Diseases Research of Anhui Province, Hefei, 230032, China.
- **关联杰青基金号**：`32025017`
- **精准定位**：`PMC11714174.xml :: EPM Figure legend (CON n=9, ARS n=7, ARS-1% BEO n=7)`
- **核验结论**：【L2 严重统计算术矛盾（同文第二处）】图注报告 `left, F(2, 20) = 16.67, p = 0.0026; right, F(2, 20) = 8.319, p = 0.0023`。精确重算 F(2,20)=16.67 对应 p = 0.000055（与报告 0.0026 相差 47 倍）；且在同一自由度 (2,20) 下，更大的 F 值 16.67 却报告了比 F=8.319（p=0.0023，精确 0.00237）更大的 p 值（0.0026），在数学上严格不可能。
- **原始证据摘录**：`...EPM tests (CON, n = 9 mice; ARS, n = 7 mice; ARS-1% BEO, n = 7 mice; left, F(2, 20) = 16.67, p = 0.0026; right, F(2, 20) = 8.319, p = 0.0023).`
- **关键量化指标**：`{"reported_expression": "F(2, 20) = 16.67, p = 0.0026", "p_reported": 0.0026, "p_recomputed": 5.5e-05, "fold_discrepancy": 47.3, "adjacent_consistent_expr": "F(2, 20) = 8.319, p = 0.0023 (exact 0.00237)"}`

### [W1-L2-002] `L2` · Advanced Science (2025) · `PMC12021060` (`DOI: 10.1002/advs.202413370`)
- **论文标题**：Prefrontal FGF1 Signaling is Required for Accumbal Deep Brain Stimulation Treatment of Addiction.
- **通讯/末位作者与机构**：Ti-Fei Yuan | Shanghai Key Laboratory of Psychotic Disorders, Brain Health Institute, National Center for Mental Disorders, Shanghai Mental Health Center, Shanghai Jiaotong U
- **关联杰青基金号**：`82325019`
- **精准定位**：`PMC12021060.xml :: Figure I legend (morphine-induced CPP, Two-way ANOVA treatment)`
- **核验结论**：【L2 显著性夸大（3 处反复出现之一）】图 I 双因素方差分析报告 `treatment F(1,24) = 10.895, p < 0.001`。精确重算无校正上尾 F 检验 p = 0.003006（超过 0.001 三倍），且 Bonferroni 事后校正仅用于两两比较并增大 p 值，无法解释总体 ANOVA p 值被低报至 <0.001。另注：该面板含 3 个处理组（OE+sham n=8, control+DBS n=10, OE+DBS n=9），报告 df1=1 亦需核查。
- **原始证据摘录**：`Two-way ANOVA (treatment F(1,24) = 10.895, p < 0.001; test F(2,24) = 2.947, p > 0.05; interaction F(2,24) = 6.840, p < 0.001)...`
- **关键量化指标**：`{"reported_expression": "F(1, 24) = 10.895, p < 0.001", "p_reported": "< 0.001", "p_recomputed": 0.003006, "overstatement_ratio": 3.01}`

### [W1-L2-003] `L2` · Advanced Science (2025) · `PMC12021060` (`DOI: 10.1002/advs.202413370`)
- **论文标题**：Prefrontal FGF1 Signaling is Required for Accumbal Deep Brain Stimulation Treatment of Addiction.
- **通讯/末位作者与机构**：Ti-Fei Yuan | Shanghai Key Laboratory of Psychotic Disorders, Brain Health Institute, National Center for Mental Disorders, Shanghai Mental Health Center, Shanghai Jiaotong U
- **关联杰青基金号**：`82325019`
- **精准定位**：`PMC12021060.xml :: Figure I legend (Two-way ANOVA interaction)`
- **核验结论**：【L2 显著性夸大（同文第 2 处）】图 I 交互效应报告 `interaction F(2,24) = 6.840, p < 0.001`，精确重算 p = 0.004459（高于 0.001 阈值 4.46 倍）。
- **原始证据摘录**：`...interaction F(2,24) = 6.840, p < 0.001), Bonferroni corrected post hoc comparisons, OE+sham, n = 8; control+DBS, n = 10; OE+DBS, n = 9...`
- **关键量化指标**：`{"reported_expression": "F(2, 24) = 6.840, p < 0.001", "p_reported": "< 0.001", "p_recomputed": 0.004459, "overstatement_ratio": 4.46}`

### [W1-L2-004] `L2` · Advanced Science (2025) · `PMC12021060` (`DOI: 10.1002/advs.202413370`)
- **论文标题**：Prefrontal FGF1 Signaling is Required for Accumbal Deep Brain Stimulation Treatment of Addiction.
- **通讯/末位作者与机构**：Ti-Fei Yuan | Shanghai Key Laboratory of Psychotic Disorders, Brain Health Institute, National Center for Mental Disorders, Shanghai Mental Health Center, Shanghai Jiaotong U
- **关联杰青基金号**：`82325019`
- **精准定位**：`PMC12021060.xml :: shRNA CPP Figure legend (Two-way ANOVA test factor)`
- **核验结论**：【L2 显著性夸大（同文第 3 处）】shFGF1 敲低组双因素方差分析报告 `test F(2,46) = 6.719, p < 0.001`，精确重算 p = 0.002754（高于 0.001 阈值 2.75 倍），该文在多处将 0.002–0.005 区间的 p 值错误标为 p < 0.001。
- **原始证据摘录**：`Assessed by two-way ANOVA (treatment F(1,23) = 2.880, p > 0.05; test F(2,46) = 6.719, p < 0.001; interaction F(2,46) = 3.977, p < 0.05)...`
- **关键量化指标**：`{"reported_expression": "F(2, 46) = 6.719, p < 0.001", "p_reported": "< 0.001", "p_recomputed": 0.002754, "overstatement_ratio": 2.75}`

### [W1-L2-005] `L2` · Advanced Science (2025) · `PMC12561360` (`DOI: 10.1002/advs.202416455`)
- **论文标题**：Homeostasis of Gut Microbiota Protects against Susceptibility to Fungal Pneumonia.
- **通讯/末位作者与机构**：Xiulan Sun | School of Food Science and Technology, International Joint Laboratory on Food Safety, Synergetic Innovation Center of Food Safety and Quality Control, Jiangnan 
- **关联杰青基金号**：`32125031`
- **精准定位**：`ADVS-12-e16455-s005.xlsx :: Table S4 - Metabolism-Con VS F_!FM4:FM19 (L-Alanyl-L-alanine) vs FN4:FN19 (Cadaverine)`
- **核验结论**：【L2 代谢组学待核查异常】小鼠肺部非靶向代谢组附表 Table S4 中，两个分子量差异悬殊的相邻代谢物列「L-Alanyl-L-alanine」（MW 160.17，FM 列）与「Cadaverine」（尸胺，MW 102.18，FN 列）在全部 16 只小鼠样本中呈现近乎完全共线的峰面积强度（r = 0.999999，FN/FM 比值恒落于 0.9982–0.9996，如 45,979,220 vs 45,953,670）。极可能为非靶向质谱共洗脱峰重复积分/误注释技术缺陷，须核查原始质谱色谱峰（mzML/raw），不作主观造假定性。
- **原始证据摘录**：`L-Alanyl-L-alanine: [45979220, 64549190, 66078840, 79233150, 76124380]; Cadaverine: [45953670, 64506420, 66041920, 79195260, 76091940]`
- **关键量化指标**：`{"samples_matched": 16, "pearson_r": 0.999999, "ratio_range": "0.998205 - 0.999602", "mw_col_fm": 160.17, "mw_col_fn": 102.18}`

### [W1-L3-001] `L3` · Advanced Science (2026) · `PMC13656827` (`DOI: 10.1002/advs.77664`)
- **论文标题**：Sex- and Time-Resolved Physiological and Gut Ecosystem Responses to a Food-Grade Microbiome-Targeted Intervention in Collegiate Endurance Athletes.
- **通讯/末位作者与机构**：Wenyi Zhang | Key Laboratory of Dairy Biotechnology and Engineering, Ministry of Education, Inner Mongolia Agricultural University, Hohhot, China.
- **关联杰青基金号**：`32325040`
- **精准定位**：`PMC13656827.xml :: TABLE 1 (150 randomized athletes: CPYE n=100 vs Placebo n=50)`
- **核验结论**：【仅 L3 统计分诊】2:1 随机双盲安慰剂对照试验（n=150）基线表 Table 1（13 个连续变量）经 Carlisle-Stouffer-Fisher 检验提示基线显著失衡（Fisher p = 0.00263），主要由基线总抗氧化能力 T-AOC（0.124±0.028 vs 0.145±0.017，F=23.71，p=3.0×10⁻⁶，SMD=0.83）及空腹血糖（5.9±0.9 vs 5.5±0.7，p=0.0067，SMD=0.41）驱动。作者已在表 1 透明披露 SMD=0.83，提示潜在随机化失衡或生化检测批次效应，仅作 L3 分诊。
- **原始证据摘录**：`TABLE 1: T-AOC, µmol/mL: Overall 0.131±0.027 | CPYE (n=100) 0.124±0.028 | Placebo (n=50) 0.145±0.017 | Absolute SMD 0.83`
- **关键量化指标**：`{"n_baseline_vars": 13, "stouffer_z": 1.4855, "min_combined_p": 0.002629, "max_imbalance_var": "T-AOC (p = 3.0e-6, reported SMD = 0.83)", "triage_only": true}`

## 三、全文 `statcheck` 统计报告错误率分年份与分期刊统计（437 篇全文 XML）

| 发表年份 | 扫描全文数 | 含完整统计式论文数 | 抽取统计式总数 | 原始不一致数 | 人工确证不一致数 | 确证 L1 决策反转 | 确证错误率 (%) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2018 | 1 | 0 | 0 | 0 | **0** | **0** | 0.00% |
| 2019 | 3 | 1 | 2 | 0 | **0** | **0** | 0.00% |
| 2020 | 7 | 1 | 24 | 0 | **0** | **0** | 0.00% |
| 2021 | 14 | 0 | 0 | 0 | **0** | **0** | 0.00% |
| 2022 | 29 | 0 | 0 | 0 | **0** | **0** | 0.00% |
| 2023 | 69 | 0 | 0 | 0 | **0** | **0** | 0.00% |
| 2024 | 109 | 2 | 58 | 3 | **0** | **0** | 0.00% |
| 2025 | 146 | 4 | 73 | 8 | **5** | **1** | 6.85% |
| 2026 | 59 | 1 | 2 | 0 | **0** | **0** | 0.00% |

### 按主要期刊分布（抽取统计式 ≥ 1 或全文数 ≥ 5）

| 期刊名称 | 扫描全文数 | 含统计式论文数 | 抽取统计式数 | 原始不一致 | 确证不一致 | 确证错误率 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 190 | 3 | 53 | 5 | **5** | 9.43% |
| Proceedings of the National Academy of Sciences of the United States of America | 64 | 1 | 48 | 0 | **0** | 0.00% |
| Translational psychiatry | 1 | 1 | 24 | 0 | **0** | 0.00% |
| eLife | 24 | 3 | 24 | 3 | **0** | 0.00% |
| PLoS biology | 1 | 1 | 10 | 3 | **0** | 0.00% |

## 四、误报严格剔除明细（保障极低 FPR）

1. **`statcheck`（6 / 11 条剔除）**：`PMC11542842`（PLOS Biology）3 条明确标注 `one-tailed` 的 `F(1, df2)` 单尾检验（`p_2tail / 2` 精确吻合）；`PMC11991698`（eLife）2 条科学计数法 1 位小数舍入差异及 1 条 Kolmogorov-Smirnov 非正态 `Z` 统计量。
2. **JATS 临床表格 CSF / GRIM（4 / 5 条剔除）**：3 条非随机观察队列或含 `Total/Overall` 汇总列（`PMC10242233`、`PMC10702049`、`PMC9675243`）；1 条 SGRQ 呼吸问卷为非整型加权连续分值（不适用 GRIM）。
3. **PDF 矢量图谱（14 / 14 条原始 `VEC-FLAT` 剔除）**：经渲染 PNG 视觉核验，全部 14 条均为平滑拟合的 4 参数逻辑/IC50/Hill 剂量-效应 S 型曲线自然渐近平台（`PMC11452175` 1 条、`PMC12463013` 13 条）。已在 `pdf_vector_spectra.py` 中新增二阶差分过零率 `zcr >= 0.25` 永久免疫平滑解析曲线。
4. **Source Data Excel（15 / 15 结构项及绝大多数 3 层批量候选剔除）**：结构项中 `PMC11220716` 为公式区上方数字孔板列标 `1..12`、`PMC12626423` 为 `1x` 未稀释对照行、`PMC13335810` 为 WPS Office 北京时间（UTC+8）与 UTC 元数据时区偏差；数值查重中系统排除了跨子图共享同一对照组（如 `PMC12685124`、`PMC10945766`、`PMC11643619`、`PMC7311172`、`PMC12626423`）、生存分析 RFS/DMFS/OS 恒等式（`PMC12994205`、`PMC11744581`）、骨微结构 `BV/TV + Po(tot) = 100%`（`PMC12704770`）及组学基因别名/同工型簇。
