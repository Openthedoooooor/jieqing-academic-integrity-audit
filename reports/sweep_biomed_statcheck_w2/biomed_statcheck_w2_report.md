# Wave-2 生物医学下标感知 Statcheck 全队列扫描 & Zhi Zhang (32025017) Ring 1 集群深度取证报告

> **审计范围与零误报声明**：本报告完全运行于 R2 远程服务器（`/home/auditor/10T3/paper_audit/sweep_biomed_statcheck_w2/`），严格执行**零误报人工+源码/原始数据双重核验闸门**。所有离散 von Frey 细丝网格、1/3 整数均值评分、RNA-seq 单点极值 Q-value、共享对照组、置换检验、Greenhouse-Geisser 球形校正及文本双小数点排版笔误均已逐条剔除并诚实计入分母。

---

## 一、核心定量总览（Executive Summary）

| 审计维度 | 精确数量 / 比例 | 核心发现 |
|---|---|---|
| **Strike A：杰青全文 XML 总审计量** | **`1,857` 篇**（其中严格未标记 `1,855` 篇，覆盖 `1,974` 篇 PMC OA 杰青队列的 **`94.1%`**） | 复用 R2 缓存 `677` 篇 + AWS S3 新增拉取 `1,180` 篇 |
| **Strike A：解析统计检验总数** | **`917` 条**（分布于 `44` 篇论文） | **`54.5%`（`500/917`）为生物医学下标格式**（`F_sub=324, t_sub=176`），传统 `statcheck` 全部漏检 |
| **Strike A：严格核实 L1 显著性反转率** | **`2 / 1,855`（`0.11%` 全队列；`2 / 44 = 4.55%` 有正式统计论文）** | **全队列仅有的 2 篇正文 L1 显著性反转论文（`PMC12003881`、`PMC11714174`）100% 集中于同一杰青课题组：`Zhi Zhang (32025017, USTC)`！** |
| **Strike A：严格核实 L2 统计报告错误** | **`12` 篇论文共 `26` 条**（另剔除 `11` 条良性 FP） | 含 `PMC7311172`（eLife 2020，经 Source Data 将表面 L1 精准降级为 L2 `t` 值抄录错误）及 `PMC13284397`（4× Source Data 实锤 L2） |
| **Strike B：Zhi Zhang Ring 1 完整高影响未撤稿队列（2018–2026）** | **`43` 篇**（从 `96` 篇消歧 USTC 神经领域论文中筛出，撤稿数为 `0`） | 实际可审计 **`23` 篇**（`19` 篇全文 XML + `15` 套公开 Source Data Excel）；另 `20` 篇完全付费墙已诚实登记于 `need_institutional_pdf.csv`（共 `24` 篇缺 OA 全文） |
| **Strike B：Zhi Zhang Ring 1 核实 L1 异常率** | **`10 / 23`（`43.5%` 可审计高影响论文）**；通讯/末位作者论文 **`7 / 18`（`38.9%`）**；公开 Excel 组合 **`9 / 15`（`60.0%`）** | 覆盖 *Nature Communications* (`6` 篇)、*Nature Metabolism* (`2` 篇)、*Nature Immunology* (`1` 篇)、*Advanced Science* (`1` 篇) — **全部未撤稿！** |
| **Strike B：Zhi Zhang Ring 1 L2 与核实清白分母** | **仅 L2 统计错误：`3 / 23`（`13.0%`）**；**严格核实清白：`10 / 23`（`43.5%`）** | 诚实保留全部 `10` 篇清白论文（含 `PNAS 2024` 47/47、`Sci Adv 2024` 40/40、`Science 2022` 8/8 等），绝不夸大分母比例 |

![Wave-2 总览仪表盘](evidence_pngs/fig4_wave2_cohort_dashboard.png)

---

## 二、Strike B 核弹级发现：Zhi Zhang (`32025017`, USTC) Ring 1 十篇未撤稿 L1 铁证

### 1. 通讯/末位作者 L1 铁证集群（`7` 篇，均为 Zhi Zhang 团队主导）

#### （1）`PMC11845469`（*Nature Communications* 2025，DOI `10.1038/s41467-025-57050-2`，基金 `32025017`，Zhi Zhang 通讯）—— **工业级常数平移（`+c`）造假铁证**
- **零公式（`formula = False`）硬编码矩阵系统性平移**，横跨完全不同的实验范式与时间尺度（CFA 小鼠机械钳夹 `90 mins` vs CFA 小鼠辣椒素注射 `6 hours` vs Naive 正常小鼠辣椒素注射）：
  1. **`Supplementary Fig. 1d`（`90 mins Control` 热板测试）→ `Supplementary Fig. 2b`（`6 hours Saline` 热板测试）**：`8 鼠 × 7 时间点 = 56` 个高精浮点单元格中，**`46 / 56` 单元格精确差值为 `+0.85`**（连 4 位小数 `16.3688 -> 17.21875` 也精确满足 `+0.85`！），**`53 / 56` 单元格满足 `(B - A) mod 1.00 = 0.85`**（其余单元格仅做 `-2.00 / -1.00 / +4.00` 整数微调，如 `-1.15, -0.15, +4.85`）！
  2. **`Supplementary Fig. 1d`（`90 mins Pinch` von Frey）→ `Supplementary Fig. 2b`（`6 hours CAP` von Frey）**：**全部 `56 / 56` 单元格（`100.0%`）比特级完全一致（`diff = 0.0`）**！机械钳夹 10–90 分钟与化学辣椒素 0.2–6 小时数据完全相同！
  3. **`Supplementary Fig. 1f`（`90 mins Control`）→ `Supplementary Fig. 2d`（`6 hours Saline`）**：`56` 单元格中 **`47 / 56` 精确差值为 `+2.57`**，其余同样保留 `.57` 尾数并做整数微调（`+1.57, +3.57, -0.43, -1.43, +0.57`）！
  4. **`Fig. 1d`（CFA `Saline`）→ `Supplementary Fig. 3f`（Naive 正常鼠 `CAP`）**：3 列分别被整体平移 **`+27.00`**、**`+29.34`**、**`+28.31`**（各 `6/8` 鼠精确匹配）！
  5. **`Supplementary Fig. 1d`（CFA `Pinch`）→ `Supplementary Fig. 3b`（Naive `Saline`）**：3 列分别被整体平移 **`+9.58`**（`6/8`）、**`+11.86`**（`7/8`）、**`+12.33`**（`6/8`）！
  6. **`Fig. 6`（热板 `Pre hM4Di` `C15R19:R24`）→ `Supplementary Fig. 3f`（Naive `CAP BL` `C27R33:R38`）**：**全部 6 只小鼠精确平移 `+10.00`**（`[27.18, 29.55, 35.46, 30.52, '28', 23.36]` → `[37.18, 39.55, 45.46, 40.52, '38', 33.36]`），**甚至将 Excel 文本字符串格式 `'28'` 同步改写为文本字符串 `'38'`**！

![PMC11845469 常数平移造假取证图](evidence_pngs/fig1_pmc11845469_offset_fabrication.png)

#### （2）`PMID=37592008`（*Nature Metabolism* 2023，DOI `10.1038/s42255-023-00866-z`，Zhi Zhang 通讯，正文付费墙 + 公开 Nature Source Data）—— **14 天体重错位归一化克隆 & 胃荧光曲线倒置**
1. **`Extended Data Fig. 1c`（`Control` 对照组 6 只鼠，`MOESM14`）**：**6 只对照鼠中有 2 只完全是同组另 2 只鼠“向后平移 1 天再重新按 100% 归一化”的克隆体！** Mouse 1 (`1d–14d`) ÷ `101.3636%` == Mouse 4 (`BL–13d`)，连续 **14 天 6 位有效数字完全重合**（`r = 1.000000`，原始克重完全一致 `22.3, 20.3, 23.0...`）；Mouse 3 (`1d–14d`) ÷ `98.65471%` == Mouse 5 (`BL–13d`)，同样连续 **14 天精确重合**！
2. **`Supplementary Fig. 1g`（`CS` 慢性应激组，`MOESM7`）**：相邻两只应激鼠（`Col 11` 与 `Col 12`）连续 **14 天原始体重克数精确到 0.1g 完全一致**，仅除以两个不同基线（`21.8 g` vs `21.3 g`，`r = 1.000000`）！
3. **`Fig. 2l`（化学遗传对照 `mCherry` 鼠 1）↔ `Extended Data Fig. 6g`（光遗传激活 `ChR2-EYFP` 鼠 5）**：胃部荧光排空曲线 `[100, 98.62286, 87.2433, 85.93863, 85.69703, 84.80309]` 在对照组与光遗传处理组间 **5 位小数完全复制，仅将 `45 min` 与 `75 min` 两个时间点对调**！

#### （3）`PMID=36443522`（*Nature Metabolism* 2022，DOI `10.1038/s42255-022-00688-5`，Zhi Zhang 通讯，正文付费墙 + 公开 Nature Source Data）—— **4 处跨处理组/组内神经元放电频率复制**
1. **`Fig. 2b`（`MOESM7`）**：**`Saline` 对照鼠 3（`Col 5` 全部 14 个神经元 `R4:R17`）== `CFA` 炎症痛鼠 8（`Col 17` 全部 14 个神经元）**，14 个 5 位小数放电率 100% 一致，**连 `R14` 的文本字符串 `'4'` 都原样保留**！
2. **`Extended Data Fig. 10c`（`MOESM19`）**：**`mCherry` 对照鼠 6 的全部 9 个神经元被一分为二**——前 3 个粘贴到 `hM3Dq-mCherry` 激活组鼠 3 末尾（`Col 12 R10:R12`），后 6 个粘贴到 `hM3Dq-mCherry` 鼠 4 顶部（`Col 13 R3:R8`）；且 `mCherry` 鼠 5 的 `R6:R9` 与 `hM3Dq` 鼠 3 的 `R6:R9` 完全相同！
3. **`Extended Data Fig. 1k`（`MOESM13`）**：`hM4Di-mCherry` 组内连续 5 个 5 位小数神经元（`R17:R21`）在 11 行后（`R28:R32`）完全重复！
4. **`Extended Data Fig. 5d`（`mCherry`）↔ `Fig. 4d`**：8 个连续神经元拆分为 `3 + 5` 分别现身 `Fig. 4d Col 20` 与 `Col 24`！

![Nature Metabolism 2022-2023 双篇 Source Data 铁证图](evidence_pngs/fig2_natmetab_bodyweight_and_spikes.png)

#### （4）`PMC12003881`（*Nature Communications* 2025，DOI `10.1038/s41467-025-58851-x`，基金 `32025017`，Zhi Zhang 通讯）—— **统计显著性反转 + 跨性别/跨药物数据复制“双 L1 实锤”**
1. **Source Data 实锤 2× L1 显著性反转**：用 `MOESM4_ESM.xlsx` 原始数据直接重算双因素 RM-ANOVA：`Fig. 1i left` 真实 **`F(1,8)=3.1688, P=0.1129`（不显著）**却发表为 `p=0.0288`；`Fig. 2q left` 真实 **`F(1,8)=4.9105, P=0.0575`（不显著）**却发表为 `F1,8=10.10, p=0.0099`（Table S1 甚至给出 `n=5+5` 不可能出现的 `F1,10=10.10`）；另 `Fig. 6p left` L2 错误（`0.0035` vs 真实 `0.0144`）。
2. **雄鼠直接抄作雌鼠**：本篇核心结论为“痛觉条件化敏化仅见于雄鼠、不见于雌鼠”，但 `MOESM4` 中 **`Supplementary Fig. 1f right`（`MaleDC` 6 只雄鼠 × 2 天 = 12 个 3 位小数 PWL 值）与 `Supplementary Fig. 1g right`（`FemaleDC` 6 只雌鼠 × 2 天）100% 比特级一致**！
3. **跨药物基线复制 + 人工整数微调**：`Fig. 1j right`（`DC/SC` 听觉条件痛基线 `D0`，10 鼠）与 `Fig. 4b right`（`Saline/Metyrapone` 应激阻断剂基线 `D0`，10 鼠）中，**后 7 只鼠 100% 完全相同（含文本字符串 `'10'`），前 3 只鼠被人工精确加减整数 `-1.000, +1.000, +2.000`**（`15.265->14.265`, `10.69->11.69`, `6.89->8.89`）！
4. **跨神经环路对照组复制**：`Fig. 6l`（`Glu_mPOA→GABA_vlPAG` 投射抑制）与 `Supplementary Fig. 9c`（`Glu_mPOA` 胞体抑制）各有 `3/5` 只 `mCherry` 鼠在全部 8 个时间点（**24 个 4 位小数单元格**）完全相同！

#### （5）`PMC10781988`（*Nature Communications* 2024，DOI `10.1038/s41467-024-44704-6`，基金 `32025017`，Zhi Zhang 通讯）—— **应激组抄作非应激对照 & 24 细胞 `1.0175×` 精确线性缩放**
1. **`Fig. 5i`（`ARS-2h + mCherry` 急性束缚应激组）↔ `Supplementary Fig. 15d`（`Control + mCherry` 非应激对照组）**：6 个 5 位小数测量值中有 **5 个完全相同**（`39.9968, 26.73602, 52.0987, 46.5933, 29.7026`），且这些数值还同时出现在 `Fig. 2g 12h` 与 `Fig. 4j 12h`！
2. **`Fig. 2f/2g`（米诺环素药物组 `ARS+mino` `0.5h` 与 `12h`）→ `Fig. 4i/4j`（溶剂对照组 `ARS-2h+vehicle` `0.5h`）**：将 `Fig. 2g` 中 `ARS+mino` 两个不同时间点（`0.5h` 4 个 + `12h` 5 个）共 **9 个 5 位小数数值直接拼接**成 `Fig. 4j` 溶剂对照组 `0.5h` 单行数据！
3. **`Fig. 3h`（`0.5 h` vs `12 h`）**：连续 **24 个 6 位小数数值精确满足 `y = 1.017500 × x`（`r = 1.000000`）**，系同一批 24 个细胞除以不同均值复用！

![PMC12003881 与 PMC10781988 铁证图](evidence_pngs/fig3_pmc12003881_pmc10781988_evidence.png)

#### （6）`PMC12847740`（*Nature Communications* 2025，DOI `10.1038/s41467-025-67765-2`，基金 `32025017`，Zhi Zhang 通讯）—— **对照组内克隆鼠**
- `Control (Saline)` 组中 `Mouse 9`（`Col 11`，`BL=171.52`）与 `Mouse 10`（`Col 12`，`BL=182.85`）在基线不同但随后 **`2h, 4h, 6h, 8h, 10h` 全部 5 个时间点粪便重量精确至 0.005 mg 完全相同**（`46.51, 20.69, 66.37, 77.33, 63.235`），且重复出现于 `Fig. 1b`、`Fig. S1a left/right`；此外 `Mouse 7/8` 同一对照鼠在 `Fig. 1b` 为 `0` 而在 `Fig. S1a left` 为 `45.11`/`56.34`。

#### （7）`PMC11714174`（*Advanced Science* 2025，DOI `10.1002/advs.202406766`，基金 `32025017`，Zhi Zhang 通讯）—— **3× L1 统计显著性反转**
- 正文 `Fig. 1H` 与 Table S1 均报告 `t15 = 0.0215, p = 0.0215`（精确 `P = 0.9831`），Table S1 另含 `Fig. 4K`（`t11=5.059, P=0.6994` vs 精确 `0.00037`）与 `Fig. 4N`（`t11=3.478, P=0.1454` vs 精确 `0.00516`）两处严重显著性反转，以及 `Fig. 1C` L2 错误。

### 2. 合作署名（非通讯）L1 扩展发现（`3` 篇，关联 Ring 1 合作网络）

1. **`PMID=40033120`（*Nature Immunology* 2025，DOI `10.1038/s41590-025-02081-w`，Zhi Zhang 为中间合作作者、非通讯，公开 Source Data）**：**3 处 30 单元格跨敲除品系/跨基因块级完全复制**：`Fig. 2h`（`Gabbr1WT/ΔRorc`）== `Fig. 3d`（`Gad2+/+/-/-`，30 格含字符串 `'2'`）；`Fig. 3f right`（`Gad2+/+/-/-`）== `Fig. 4f`（`CebpbWT/ΔRorc`，30 格）；`Fig. 4e`（`CebpbWT` 10 个转录因子基因）== `Extended Data Fig. 1j`（`shCtrl` 10 个 GABA 受体基因，30 个 3 位小数单元格完全相同）！
2. **`PMC12868878`（*Nature Communications* 2026，DOI `10.1038/s41467-025-68057-7`，基金 `32025017`，Zhi Zhang 合作作者）**：**`Fig. 2f`（`aPir_Glu` 神经元 `H2O Pre/During`，60 单元格）与 `ED Fig. 14e`（`NAc` 脑区 `Unpaired/Paired`，60 单元格）100% 完全相同**；另 `ED Fig. 13c` 将无量纲比值 `Post/Pre`（10 个 6 位小数）原样粘贴进 `Post-Pre (s)` 时间差列！
3. **`PMC11452707`（*Nature Communications* 2024，DOI `10.1038/s41467-024-52815-x`，Zhi Zhang 合作作者）**：`SF 1n` 中 `footshock+DMSO baseline` == `Control+DMSO fast glucose`（6 鼠含文本 `'5'`）；`SF 5i CP` `CRH` 列内连续 **57 个高精数值完全重复**（`R118:R174 == R178:R234`）。

### 3. Zhi Zhang Ring 1 仅 L2 统计报告错误（`3` 篇，均为通讯作者）与清白分母（`10` 篇）
- **L2 统计错误（`3` 篇）**：`PMC13284397`（*Nat Comm* 2026，经 `.xls` 转换重算实锤 4× L2，Excel 本身清白）、`PMC9754001`（*JCI* 2022，5× L2，含 `F(3,418.152)=15.572, P=0.005` 偏差 `3.9×10^6` 倍）、`PMC6742420`（*PLOS Biol* 2019，Source Data 实锤 3× L2 自由度/截断错误，Excel 清白）。
- **严格核实清白（`10` 篇）**：`PMC12718390`（*Proceedings of the National Academy of Sciences of the United States of America* 2025）、`PMC11753405`（*Science advances* 2025）、`PMC10945766`（*Proceedings of the National Academy of Sciences of the United States of America* 2024）、`PMC11430459`（*Science advances* 2024）、`PMC9945406`（*National science review* 2023）、`PMC10447530`（*Nature communications* 2023）、`PMID36109623`（*Nature metabolism* 2022）、`PMC9636983`（*Science (New York, N.Y.)* 2022）、`PMC8219131`（*PLoS biology* 2021）、`PMC7020652`（*Cell reports* 2019）——具体 43 篇逐篇清册见 `zhi_zhang_ring1_audit.csv`。
- **付费墙待机构库补采（`24` 篇缺 OA 全文 XML，其中 `20` 篇无任何公开数据、`4` 篇仅缺正文但已审计其公开 Excel）**：全部登记于 `need_institutional_pdf.csv`（含 4 篇 *Nature Neuroscience*、8 篇 *Cell Reports*、2 篇 *Neuron*、2 篇 *Molecular Psychiatry*、*Science 2026*、*Cell 2022* 等）。

---

## 三、Strike A 全队列（`1,857` 篇杰青 XML）核实统计异常明细

| 队列 | 分级 | Source Data 核验 | PMCID | 年份 | 期刊 | 基金号 / 通讯 | 位置 | 论文报告值 | 精确重算值 |
|---|---|---|---|---|---|---|---|---|---|
| StrikeA+StrikeB | **L1_SIGNIFICANCE_FLIP** | YES_SOURCE_DATA_PROVEN | `PMC12003881` | 2025 | Nature Communications | 32025017 / Zhi Zhang (corr., USTC) | Fig. 1i left (Main & Table S1) | `F1,8 = 3.169, p = 0.0288` | `F(1,8) = 3.1688, P = 0.1129 (n.s.)` |
| StrikeA+StrikeB | **L1_SIGNIFICANCE_FLIP** | YES_SOURCE_DATA_PROVEN | `PMC12003881` | 2025 | Nature Communications | 32025017 / Zhi Zhang (corr., USTC) | Fig. 2q left (Main & Table S1) | `F1,8 = 10.10, p = 0.0099 (Table S1: F1,10 = 10.10)` | `F(1,8) = 4.9105, P = 0.0575 (n.s.)` |
| StrikeA+StrikeB | **L1_SIGNIFICANCE_FLIP** | NO_SOURCE_DATA_ANALYTIC_PROVEN | `PMC11714174` | 2025 | Advanced Science | 32025017 / Zhi Zhang / Wenjuan Tao (USTC) | Fig. 1H (Main & Table S1) | `t15 = 0.0215, p = 0.0215` | `t(15) = 0.0215 -> P = 0.9831 (n.s.)` |
| StrikeA+StrikeB | **L1_SIGNIFICANCE_FLIP** | NO_SOURCE_DATA_TABLE_S1_PROVEN | `PMC11714174` | 2025 | Advanced Science | 32025017 / Zhi Zhang / Wenjuan Tao (USTC) | Table S1 Fig. 4K | `t11 = 5.059, P = 0.6994` | `t(11) = 5.059 -> P = 0.000368 (sig.)` |
| StrikeA+StrikeB | **L1_SIGNIFICANCE_FLIP** | NO_SOURCE_DATA_TABLE_S1_PROVEN | `PMC11714174` | 2025 | Advanced Science | 32025017 / Zhi Zhang / Wenjuan Tao (USTC) | Table S1 Fig. 4N | `t11 = 3.478, P = 0.1454` | `t(11) = 3.478 -> P = 0.00516 (sig.)` |
| StrikeA | **L2_SOURCE_DATA_RESOLVED_FROM_L1** | YES_SOURCE_DATA_PROVEN | `PMC7311172` | 2020 | eLife | 31825013 / Yan-Gang Sun (CAS ION) | Fig. 3g (formalin phase II) | `t18 = 0.9344, p = 0.0376` | `Source Data: t(18) = 2.2452, P = 0.03756 (analytic for t=0.9344 was P=0.3625)` |
| StrikeA | **L2_INCONSISTENCY** | YES_ANALYTIC_SWAP | `PMC7311172` | 2020 | eLife | 31825013 / Yan-Gang Sun (CAS ION) | Fig. 3k & 3l (CFA pain) | `(k) F9,140=0.7866, p=0.9075; (l) F9,140=0.4463, p=0.6291` | `(k) P = 0.6291; (l) P = 0.9075` |
| StrikeA+StrikeB | **L2_INCONSISTENCY** | YES_SOURCE_DATA_PROVEN | `PMC13284397` | 2026 | Nature Communications | 32025017 / Zhi Zhang (senior, USTC) | Fig. 1h (CPP preference ratio) | `Brown-Forsythe F(3, 18.83) = 12.64, P = 0.014` | `Source Data Brown-Forsythe F(3, 18.83) = 12.6409, P = 9.29e-5` |
| StrikeA+StrikeB | **L2_INCONSISTENCY** | YES_SOURCE_DATA_PROVEN | `PMC13284397` | 2026 | Nature Communications | 32025017 / Zhi Zhang (senior, USTC) | Fig. 3q, 4n, 6h (3x 2x2 ANOVA CPP) | `F(1,25)=14.97 P<0.0001; F(1,25)=11.74 P=0.0002; F(1,26)=13.60 P<0.0001` | `Source Data exact 2x2 interactions: P=0.000693; P=0.002124; P=0.001050` |
| StrikeA+StrikeB | **L2_INCONSISTENCY** | YES_SOURCE_DATA_PROVEN | `PMC12003881` | 2025 | Nature Communications | 32025017 / Zhi Zhang (corr., USTC) | Fig. 6p left | `F1,8 = 9.699, p = 0.0035` | `Source Data & Table S1: F(1,8) = 9.699, P = 0.0144` |
| StrikeA+StrikeB | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC11714174` | 2025 | Advanced Science | 32025017 / Zhi Zhang / Wenjuan Tao (USTC) | Fig. 1C left | `F(2,20) = 16.67, p = 0.0026` | `P = 5.49e-5` |
| StrikeB_Ring1 | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC9754001` | 2022 | Journal of Clinical Investigation | Ring1_ZhiZhang / Zhi Zhang (senior, USTC) | Fig. 2L (3x), Fig. 3P, Fig. 5V, Fig. 7J | `F(3,418.152)=15.572 P=0.005; F(1,280.105)=14.96 P=0.048; F(3,459.614)=6.161 P<0.0001; F(1,270.918)=18.013 P=0.0002; t(15)=0.2537 P=0.8212` | `P=1.28e-9; P=0.000137; P=0.000411; P=3.02e-5; P=0.8032` |
| StrikeB_Ring1 | **L2_INCONSISTENCY** | YES_SOURCE_DATA_PROVEN | `PMC6742420` | 2019 | PLOS Biology | Ring1_ZhiZhang / Zhi Zhang (senior, USTC) | Fig. 5N, S11D Fig, S11I Fig | `F(1,13)=11.58 P=0.004; unpaired t(5)=10.30 P<0.0001; paired t(5)=7.474 P=0.0003 (n=6)` | `Source Data: F(1,13)=11.5823 P=0.00471; unpaired t(10)=10.3042 P=1.21e-6; paired t(6)=7.4742 P=0.000296 (n=7)` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC10927919` | 2024 | CNS Neuroscience & Therapeutics | 32025017 / Haitao Wang (Grant 32025017) | Fig. 5D | `t(10) = 9.406, p = 0.0006` | `P = 2.78e-6` |
| StrikeA | **L2_INCONSISTENCY** | YES_SOURCE_DATA_PROVEN | `PMC11926267` | 2025 | Nature Communications | 32225020 / Wei Xiong (USTC) | Fig. 7d | `F(4, 22) = 17.29, P = 5.50e-9` | `Source Data: F(4, 22) = 32.85, P = 5.50e-9 (for F=17.29 exact P=1.51e-6)` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC12021060` | 2025 | Advanced Science | 82325019 / Ti-Fei Yuan (SJTU) | Fig. 4I & 4O (3x 2-way ANOVA) | `F1,24=10.895 p<0.001; F2,24=6.840 p<0.001; F2,46=6.719 p<0.001` | `P = 0.00301; P = 0.00446; P = 0.00275` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC12462251` | 2025 | Acta Neuropathologica Communications | 81925029 / Chao Liu / Jun-Li Cao | Fig. S3F, S3H, S3J (3x unpaired t-test) | `t(6)=4.80 p=0.03; t(4)=5.40 p=0.03; t(4)=7.70 p=0.02` | `P = 0.00300; P = 0.00569; P = 0.00153` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC12569177` | 2025 | Nature Communications | 32325033 / Jianyang Xia (ECNU) | Results (SPEI trend) | `t(10) = -3.69, P < 0.001` | `P = 0.00418 (1-tailed: 0.00209)` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC13315589` | 2026 | npj Digital Medicine | 82425024 / Zhanjun Zhang (BNU) | Results (MCI-specific sex effect) | `t(9) = -2.65, p < 0.001` | `P = 0.0265 (1-tailed: 0.0132)` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC7435370` | 2020 | Sensors | 81925020 / Dong Ming (Tianjin Univ) | Section 3 Results | `t(11) = -127.67, p = 8.53 x 10^-9` | `P = 8.523 x 10^-19` |
| StrikeA | **L2_INCONSISTENCY** | YES_INTERNAL_TABLE1 | `PMC12042429` | 2025 | BMC Psychiatry | 81925020 / Dong Ming / Shuang Liu | Results prose vs Table 1 | `t(34.296) = 2.286, p = 0.027 (Table 1: p = 0.029)` | `P = 0.02855 (rounds to 0.029)` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC10137126` | 2023 | Brain Sciences | 81925020 / Dong Ming (Tianjin Univ) | Section 3 Results (2x RM-ANOVA) | `F(2,52)=2.857 p=0.052; F(2,52)=2.252 p=0.059` | `P = 0.0665; P = 0.1154` |
| StrikeA | **L2_INCONSISTENCY** | NO_SOURCE_DATA | `PMC13260373` | 2026 | Communications Psychology | 32325023 / Jian Li (PKU) | Results (Exp. 1 & 2) | `F(1,94)=9.51 p=0.002; t(51.004)=-1.451 p=0.159` | `P = 0.00268; P = 0.1529` |

---

## 四、误报剔除审计日志（Zero-FP Audit Log）
- **Statcheck 自动+人工剔除（`29` 条误报）**：8 条两因素 ANOVA 事后时间点配对（如 `PMC12847740`）、4 条调整后 p 值上下文、3 条显式单尾检验（`PMC11542842`）、2 条省略 `<` 截断下限、1 条显式 `p_adj`；人工剔除 1 条双小数点笔误（`PMC11246488` `p=0.0.4680`）、1 条 db-RDA 置换伪 F 检验（`PMC12363235`）、1 条置换 ANOVA（`PMC11189531`）、1 条多因子 ANCOVA 混写（`PMC13457102`）、3 条潜在 Greenhouse-Geisser 球形校正（`PMC7348905`、`PMC10137126` 2 条）、Holm/舍入微差（`PMC12216281`、`PMC13315589` #1、`PMC10927919` #1、`PMC7311172` #5）。
- **Excel 离散网格与共享对照剔除**：`PMC13284397` 全部 `3,674` 条原始告警均为离散 von Frey 细丝均值网格；`PMC11845469` `143` 条 `1/3` 刷毛评分与 `81` 条 von Frey 剔除后，依然留下 6 组铁证如山的连续热板常数平移造假矩阵；`PMC8219131` RNA-seq 单极值 Q-value 线性相关性误报剔除；`PMC11452707` `SF6` ADC 步长量化（`0.024866`）误报剔除；`PMC10945766` / `PMC10447530` / `PMC6742420` / `PMID36109623` 共享对照或基线子集全部严格剔除。

---

## 五、交付文件清单
- `biomed_statcheck_w2_summary.json` — Strike A + Strike B 全量结构化统计摘要
- `verified_stat_flips.csv` — 全部严格核实的 L1/L2 统计异常清册（含 Source Data 重算结论）
- `zhi_zhang_ring1_audit.csv` — Zhi Zhang Ring 1 全部 `43` 篇高影响未撤稿论文诚实分母审计台账
- `need_institutional_pdf.csv` — 缺失 OA 全文的 `24` 篇付费墙论文清单
- `evidence_pngs/fig1–fig4_*.png` — 4 张高分辨率紧凑取证图（均 `< 150 KB`）