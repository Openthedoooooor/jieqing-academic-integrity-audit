# 严格未撤稿 2020–2026 杰青高密度湿实验 OA 论文附表与公式双层取证审计报告

> **生成时间（UTC）**：`2026-12-15T16:56:55Z`  
> **执行节点**：R2 服务器（`/home/auditor/10T3/paper_audit/hunt_unflagged_oa_supp/`）  
> **零误报原则**：全部原始告警均经原始 `.xlsx` 工作簿 XML `<f>`/`<v>` 单元格、表头、邻接行、论文原文图注与在线撤稿/勘误状态人工逐条核验；所有生信矩阵并列、合法对照复用与粗量化重合均记录于《误报排除日志》。

## 一、核心审计结论与扫描漏斗

| 指标 | 精确数量 | 说明 |
|---|---:|---|
| 杰青队列总论文数 | 3,151 | `jieqing_papers.jsonl` 只读载入 |
| 2020–2026 年论文数 | 3,094 | 排除 2020 年前论文 |
| 剔除已撤稿 / 勘误 / 关注表达（PubMed + RW 库） | 86 | 同步交叉校验 114,570 条 Retraction Watch DOI，确保 100% 严格未标记 |
| 剔除 Nature 主刊及 Nature-* 子刊 | 368 | 严格避免与 Nature 主刊批次重复，聚焦非主刊高密度湿实验 OA |
| 目标期刊候选池 / 在线探测篇数 | 477 / 253 | 覆盖 EMBO Press、eLife、STTT、Cell Discovery、Cell Research、Comm Bio、CDD、Oncogene、BMC 等 |
| 实际下载并审计的未撤稿独立论文数 | **93** | 全部经在线期刊页面复核无 Retraction / Erratum / Correction |
| 实际下载并审计的 `.xlsx` 附表/Source Data 文件数 | **240** | 含 38 个自 EMBO Source Data `.zip` 提取的原始图源表格（1 个源端损坏 ZIP，239 个完整可读） |
| 原始 XML `<f>` 公式单元格扫描总数 | **735,652** | 检出 0 个 `RAND`/`RANDBETWEEN`/`NORM.INV` 公式；0 个变常数扰动公式 |
| Layer 1 + Layer 2 原始告警总数 | **21,292** | Layer 1: 21,183（L1=20,552, L2=631）；Layer 2: 109（全为 L2） |
| **人工复核确证 L1 高确定性异常论文 / 条目** | **3 篇 / 4 项** | **全部为此前从未被撤稿、从未被勘误的 2024–2026 顶刊/权威期刊论文** |
| **人工复核确证 L2 中高疑点论文 / 条目** | **2 篇 / 2 项** | 均具有明确公式覆写或跨图逆序复用证据，需核查原始实验记录 |

### 期刊覆盖分布（93 篇论文 / 240 份 `.xlsx`）

| 期刊名称 | 审计论文数 | 审计 `.xlsx` 数 |
|---|---:|---:|
| The EMBO journal | 14 | 44 |
| eLife | 10 | 34 |
| Communications biology | 12 | 23 |
| EMBO reports | 8 | 22 |
| Cell discovery | 9 | 21 |
| EMBO molecular medicine | 4 | 16 |
| Cell research | 6 | 16 |
| Signal transduction and targeted therapy | 7 | 14 |
| Cell death and differentiation | 3 | 10 |
| Cellular & molecular immunology | 3 | 10 |
| Oncogene | 2 | 5 |
| BMC medicine | 1 | 4 |
| Journal of animal science and biotechnology | 1 | 4 |
| Journal of hematology & oncology | 2 | 3 |
| Cell death discovery | 1 | 3 |
| Molecular cancer | 2 | 2 |
| BMC genomics | 1 | 2 |
| Experimental hematology & oncology | 1 | 1 |
| Journal of experimental & clinical cancer research : CR | 1 | 1 |
| Cell death & disease | 1 | 1 |
| Genome biology | 1 | 1 |
| Molecular psychiatry | 1 | 1 |
| Translational psychiatry | 1 | 1 |
| Microbiome | 1 | 1 |

## 二、双层 + 扩展取证检测架构

1. **Layer 1（Verified `excel_forensics.py` 跨工作簿联合审计）**：同篇论文全部 `.xlsx` 联合扫描，覆盖 Tier-1 连续浮点精确重复（`len >= 4`）、Tier-2 一阶差分等差平移重复（`B = A + c`）、Tier-3 线性缩放重复（`B = a*A + b`）、隐藏表/隐藏行列、公式与缓存值冲突、公式列硬编码覆写及元数据时间戳倒挂。
2. **Layer 2（原生 ZIP/XML 铁证与均匀抖动扫描）**：直接解析 `xl/worksheets/sheet*.xml`、`xl/comments*.xml`、`xl/externalLinks/*` 与 `docProps/core.xml`，检查全量 735,652 个 `<f>` 公式中的随机函数（`RAND`/`RANDBETWEEN`/`RANDARRAY`/`NORM.INV`）、跨样本常数微调公式、外部工作簿链接、可疑批注以及“复制+均匀随机抖动”（`std(B-A)/std(A) < 0.08` 或 `CV(B/A) < 0.03` 且 `kurtosis < -0.75`）。
3. **人工复核衍生扩展扫描（全库 240 份文件回扫）**：在对原始告警逐表人工审查时，于 `STTT` `10.1038/s41392-026-02696-3` 发现两类极具隐蔽性的硬编码造假模式，随即扩展全库 240 份文件回扫验证：
   - **五位小数舍入容差（`tol = 2e-4`）邻列对称常数偏移扫描**（捕获因五位小数舍入导致 `±1e-5` 误差而绕过严格 `1e-6` 阈值的机械对称复孔）；
   - **6 位循环键盘顺子小数尾数扫描**（`012345`…`901234`、`987654`…`098765`），有效区分大型组学表的随机偶发本底（~0.01%）与单一湿实验面板的高密度聚集（67.8%–90.6%）。

## 三、人工核验确证 L1 铁证清单（3 篇未撤稿论文 / 4 项独立 L1 异常）

### L1 案例 1（最高危·双图板硬编码造假铁证）：*Signal Transduction and Targeted Therapy* (2026) — `10.1038/s41392-026-02696-3`

- **论文信息**：*Disrupting SOX2 self-association and condensate formation to overcome chemotherapeutic drug resistance in lung squamous cell carcinoma.*
- **发表日期 / 在线状态**：2026-05-13 | `PMID: 42143069` | `PMCID: PMC13179957` | **无撤稿、无勘误、无关注表达**
- **通讯作者 / 杰青项目号**：Hongjie Yao（`yao_hongjie@gzlab.ac.cn`，广州医科大学附属第一医院呼吸疾病全国重点实验室 / 广州国家实验室）| NSFC 杰青项目：**`31925009`**
- **源数据文件**：`10.1038_s41392-026-02696-3__41392_2026_2696_MOESM2_ESM.xlsx`（SHA-256: `da8fb3f3d73b977f367af44aac30a05eb05e73994f40606f29c3fd2dd29683a4`；`core.xml`: `creator=wang juehan`, `lastModifiedBy=hannah wang`, `created=2025-02-14T02:07:00Z`, `modified=2026-03-05T01:28:39Z`）

#### 证据 1A（`UNFL-L1-001A`）：`Supplementary Fig.11k`（MST 结合曲线 `X69:AO84`）高密度 6~8 位键盘顺子小数尾数硬编码

- **量化统计**：该面板共 6 个构体三复孔（`eGFP`、`full length`、`ΔPrLD`、`ΔIDR1`、`ΔIDR2`、`ΔIDR3`，16 个浓度点，XML 公式数 = **0**）。233 个非空数值单元格中，**158/233（67.8%）** 包含 6 位及以上连续循环递增/递减数字串；其中全部 6 组第 2、第 3 复孔占比高达 **145/160（90.6%）**，`eGFP` 第 1 复孔（`X69:X84`）亦达 **13/16（81.3%）**。
- **严格随机概率**：单个 9 位小数随机出现 6 位顺子的概率上界 $p \le 8\times 10^{-5}$，在 233 个单元格中出现 $\ge 158$ 个的二项概率 $P < 10^{-590}$。
- **叠加等差铁证**：`ΔIDR3` 第 2 与第 3 复孔（`AN75:AO80`）连续 6 个非单调浓度点在尾数全为 `456789`/`654321`/`210987`/`987654`/`109876`/`234568` 的同时，两列差值精确恒等于 **`+0.010000000`**；`ΔIDR1`（`AH77:AI80`）连续 4 行差值精确恒等于 **`-0.017777788`**。

| 行号 | 浓度 (μM) | eGFP Rep1 (X) | eGFP Rep2 (Y) | eGFP Rep3 (Z) | ΔPrLD Rep2 (AE) | ΔPrLD Rep3 (AF) | ΔIDR3 Rep2 (AN) | ΔIDR3 Rep3 (AO) | AO − AN |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 69 | 7.629e-09 | `0.012345679` | `-0.018901234` | `0.025678901` | `-0.145123456` | `-0.148765432` | `-0.172345678` | `-0.169012345` | `+0.003333` |
| 70 | 1.526e-08 | `-0.023456789` | `0.032456789` | `-0.031234567` | `-0.14256789` | `-0.145678901` | `0.097654321` | `0.102345678` | `+0.004691` |
| 71 | 3.052e-08 | `0.03456789` | `-0.021345678` | `0.019012345` | `-0.139012345` | `-0.142123456` | `0.153456789` | `0.158901234` | `+0.005444` |
| 72 | 6.104e-08 | `-0.015678901` | `0.029012345` | `-0.027890123` | `-0.135456789` | `-0.13856789` | `0.089012345` | `0.09456789` | `+0.005556` |
| 73 | 1.221e-07 | `-0.015678901` | — | `0.03456789` | `-0.135456789` | `-0.131234567` | `0.128765432` | `0.13456789` | `+0.005802` |
| 74 | 2.441e-07 | — | `-0.01456789` | `-0.023456789` | `-0.128901234` | — | — | `0.137654321` | — |
| 75 | 4.883e-07 | `0.028901234` | `0.036789012` | `0.028901234` | `-0.115789012` | `-0.097654321` | `0.413456789` | `0.423456789` | `+0.010000` |
| 76 | 9.766e-07 | `-0.019012345` | `-0.028901234` | `-0.035678901` | `-0.089012345` | `-0.030123456` | `0.581654321` | `0.591654321` | `+0.010000` |
| 77 | 1.953e-06 | — | `0.041234567` | `0.021345678` | `-0.036789012` | `0.078901234` | `0.553210987` | `0.563210987` | `+0.010000` |
| 78 | 3.906e-06 | `0.041234567` | `-0.035678901` | `-0.029012345` | `0.067901234` | `0.218765432` | `0.570987654` | `0.580987654` | `+0.010000` |
| 79 | 7.813e-06 | `-0.032345678` | `0.027890123` | `0.032456789` | `0.205678901` | `0.358765432` | `0.732109876` | `0.742109876` | `+0.010000` |
| 80 | 1.563e-05 | `0.025678901` | `-0.031234567` | `-0.026789012` | `0.343456789` | `0.498765432` | `1.151234568` | `1.161234568` | `+0.010000` |
| 81 | 3.125e-05 | — | `0.019012345` | — | `0.481234567` | `0.538765432` | — | — | — |
| 82 | 6.250e-05 | `-0.037890123` | — | — | `0.519012345` | — | — | — | — |
| 83 | 1.250e-04 | `0.019012345` | — | — | `0.537890123` | `0.563456789` | `1.308765432` | `1.07654321` | `-0.232222` |
| 84 | 2.500e-04 | `-0.029012345` | `-0.02456789` | `0.037890123` | `0.556789012` | `0.578901234` | `0.698765432` | `0.708765432` | `+0.010000` |

#### 证据 1B（`UNFL-L1-001B`）：`Supplementary Fig.20g`（`B39:V44`）全部 7 组顺铂剂量曲线呈现严格对称常数偏移三复孔

- **现象与逆向还原**：`Supplementary Fig.20g` 中全部 7 组顺铂（CDDP）细胞活力曲线（无公式硬编码，且 `G` 列处于隐藏状态）均满足 `Rep2 - Rep1 ≡ +δ`、`Rep1 - Rep3 ≡ +δ` 至小数点后第 5 位。以 `ctrl-CDDP` 为例，将百分数值乘以 `1.015 / 100` 即可精确还原为三位小数原始酶标仪 OD450 值，其中 4、8、16、32 μM 的三复孔精确为 `Rep1`、`Rep1 + 0.011`、`Rep1 - 0.011`（仅 32 μM Rep2 为 `+0.010`），即单条曲线机械加减 `±0.011` 后除以 0 μM 均值（`1.015`）归一化而成。

| 实验组（列范围） | 剂量 (μM) | Rep1 | Rep2 | Rep3 | Rep2 − Rep1 | Rep1 − Rep3 |
|---|---:|---:|---:|---:|---:|---:|
| ctrl-CDDP (C2–C4) | 0 | 99.80296 | 100.88670 | 99.31034 | `+1.08374` | `+0.49262` |
| ctrl-CDDP (C2–C4) | 2 | 92.81806 | 94.87475 | 90.76137 | `+2.05669` | `+2.05669` |
| ctrl-CDDP (C2–C4) | 4 | 85.32020 | 86.40394 | 84.23645 | `+1.08374` | `+1.08375` |
| ctrl-CDDP (C2–C4) | 8 | 73.69458 | 74.77833 | 72.61084 | `+1.08375` | `+1.08374` |
| ctrl-CDDP (C2–C4) | 16 | 57.43842 | 58.52217 | 56.35468 | `+1.08375` | `+1.08374` |
| ctrl-CDDP (C2–C4) | 32 | 40.78818 | 41.77340 | 39.70443 | `+0.98522` | `+1.08375` |
| ctrl-CDDP + Hx1R8 (C5–C7) | 0 | 99.83594 | 100.86860 | 99.29550 | `+1.03266` | `+0.54044` |
| ctrl-CDDP + Hx1R8 (C5–C7) | 2 | 86.11272 | 87.15499 | 85.07045 | `+1.04227` | `+1.04227` |
| ctrl-CDDP + Hx1R8 (C5–C7) | 4 | 73.86605 | 74.90832 | 72.82378 | `+1.04227` | `+1.04227` |
| ctrl-CDDP + Hx1R8 (C5–C7) | 8 | 57.16078 | 58.20305 | 56.11851 | `+1.04227` | `+1.04227` |
| ctrl-CDDP + Hx1R8 (C5–C7) | 16 | 37.84019 | 38.88246 | 36.79792 | `+1.04227` | `+1.04227` |
| ctrl-CDDP + Hx1R8 (C5–C7) | 32 | 22.63077 | 23.67304 | 21.58850 | `+1.04227` | `+1.04227` |
| LT-CDDP-CDDP (C8–C10) | 0 | 99.82962 | 100.89120 | 99.27916 | `+1.06158` | `+0.55046` |
| LT-CDDP-CDDP (C8–C10) | 2 | 97.11664 | 96.42857 | 97.31324 | `-0.68807` | `-0.19660` |
| LT-CDDP-CDDP (C8–C10) | 4 | 94.89515 | 95.95675 | 93.83355 | `+1.06160` | `+1.06160` |
| LT-CDDP-CDDP (C8–C10) | 8 | 88.90891 | 89.97051 | 87.84731 | `+1.06160` | `+1.06160` |
| LT-CDDP-CDDP (C8–C10) | 16 | 78.30275 | 79.36435 | 77.24115 | `+1.06160` | `+1.06160` |
| LT-CDDP-CDDP (C8–C10) | 32 | 63.15531 | 64.21691 | 62.09371 | `+1.06160` | `+1.06160` |
| LT-CDDP-CDDP + Hx1R8 (C11–C13) | 0 | 99.83182 | 100.87970 | 99.28846 | `+1.04788` | `+0.54336` |
| LT-CDDP-CDDP + Hx1R8 (C11–C13) | 2 | 88.49898 | 89.54688 | 87.45108 | `+1.04790` | `+1.04790` |
| LT-CDDP-CDDP + Hx1R8 (C11–C13) | 4 | 83.92898 | 82.86167 | 83.54086 | `-1.06731` | `+0.38812` |
| LT-CDDP-CDDP + Hx1R8 (C11–C13) | 8 | 77.19525 | 78.24315 | 76.14735 | `+1.04790` | `+1.04790` |
| LT-CDDP-CDDP + Hx1R8 (C11–C13) | 16 | 61.37003 | 62.41793 | 60.32213 | `+1.04790` | `+1.04790` |
| LT-CDDP-CDDP + Hx1R8 (C11–C13) | 32 | 42.91536 | 43.96326 | 41.86746 | `+1.04790` | `+1.04790` |
| LT-Hx1R8-CDDP (C14–C16) | 0 | 99.83014 | 100.88850 | 99.28135 | `+1.05836` | `+0.54879` |
| LT-Hx1R8-CDDP (C14–C16) | 2 | 92.23532 | 93.29370 | 91.17695 | `+1.05838` | `+1.05837` |
| LT-Hx1R8-CDDP (C14–C16) | 4 | 85.23830 | 86.29667 | 84.17992 | `+1.05837` | `+1.05838` |
| LT-Hx1R8-CDDP (C14–C16) | 8 | 73.61578 | 74.67416 | 72.55741 | `+1.05838` | `+1.05837` |
| LT-Hx1R8-CDDP (C14–C16) | 16 | 57.51478 | 58.57316 | 56.45641 | `+1.05838` | `+1.05837` |
| LT-Hx1R8-CDDP (C14–C16) | 32 | 40.91399 | 41.97236 | 39.85562 | `+1.05837` | `+1.05837` |
| LT-Hx1R8-CDDP + Hx1R8 (C17–C19) | 0 | 99.83878 | 100.87380 | 99.28740 | `+1.03502` | `+0.55138` |
| LT-Hx1R8-CDDP + Hx1R8 (C17–C19) | 2 | 85.85109 | 86.89582 | 84.80637 | `+1.04473` | `+1.04472` |
| LT-Hx1R8-CDDP + Hx1R8 (C17–C19) | 4 | 73.52723 | 74.57195 | 72.48251 | `+1.04472` | `+1.04472` |
| LT-Hx1R8-CDDP + Hx1R8 (C17–C19) | 8 | 56.77297 | 57.81769 | 55.72824 | `+1.04472` | `+1.04473` |
| LT-Hx1R8-CDDP + Hx1R8 (C17–C19) | 16 | 37.40689 | 38.45162 | 36.36217 | `+1.04473` | `+1.04472` |
| LT-Hx1R8-CDDP + Hx1R8 (C17–C19) | 32 | 22.16167 | 23.20640 | 21.11695 | `+1.04473` | `+1.04472` |
| LT comb-CDDP (C20–C22) | 0 | 99.83057 | 100.88630 | 99.28318 | `+1.05573` | `+0.54739` |
| LT comb-CDDP (C20–C22) | 2 | 92.43101 | 93.48669 | 91.37532 | `+1.05568` | `+1.05569` |
| LT comb-CDDP (C20–C22) | 4 | 85.46154 | 86.51722 | 84.40585 | `+1.05568` | `+1.05569` |
| LT comb-CDDP (C20–C22) | 8 | 73.93698 | 74.99267 | 72.88130 | `+1.05569` | `+1.05568` |
| LT comb-CDDP (C20–C22) | 16 | 57.89645 | 58.95214 | 56.84077 | `+1.05569` | `+1.05568` |
| LT comb-CDDP (C20–C22) | 32 | 41.35740 | 42.41309 | 40.30172 | `+1.05569` | `+1.05568` |

---

### L1 案例 2（跨组整行复制并违背全概率守恒）：*Communications Biology* (2024) — `10.1038/s42003-024-06028-5`

- **论文信息**：*BNST GABAergic neurons modulate wakefulness over sleep and anesthesia.*
- **发表日期 / 在线状态**：2024-03-19 | `PMID: 38503808` | `PMCID: PMC10950862` | **无撤稿、无勘误、无关注表达**
- **通讯作者 / 杰青项目号**：Jingyu Xiao（`jyxiao1989@cqu.edu.cn`）、Hongliang Liu、Han Qin（重庆大学附属肿瘤医院 / 广阳湾实验室 / 陆军军医大学大坪医院）| NSFC 杰青项目：**`31925018`**
- **源数据文件**：`10.1038_s42003-024-06028-5__42003_2024_6028_MOESM4_ESM.xlsx`（SHA-256: `3e6a1973517af2091046648c84b88a96880f4d5ba66c869801dc2a46601e5da2`；`core.xml`: `creator=李梦瑶`, `lastModifiedBy=jy xiao`, `modified=2024-02-24T03:35:12Z`）
- **取证定位**：`Supplementary Figure 3` — `Supplementary Fig. 3d Percent of NREM (%)`：`B22:M22`（对照组 `mCherry` 2 号小鼠）== `B31:M31`（光遗传实验组 `ChR2` 2 号小鼠），连续 12 个时间点逐格完全重合。
- **全概率守恒方向性铁证**：任意小鼠任意时间段须满足 `Wake% + NREM% + REM% = 100%`。经核查全部 16 只小鼠，其中 14 只全点严格守恒（含 `ChR2` 2 号小鼠 12/12 点均为 `100.0%`）；唯独 `mCherry` 2 号小鼠在全部 12/12 时间点严重违背守恒律（范围 `21.7%` ~ **`136.5%`**），直接证实 `ChR2` 2 号小鼠 NREM 数据被整行复制覆盖至 `mCherry` 对照组。

| 时间点 | mCherry #2 Wake (R4) | **mCherry #2 NREM (R22)** | mCherry #2 REM (R40) | **mCherry #2 总和 (异常)** | ChR2 #2 Wake (R13) | **ChR2 #2 NREM (R31)** | ChR2 #2 REM (R49) | ChR2 #2 总和 (守恒) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 9:15 | 13.3 | **8.4** | 0 | **`21.7%`** | 91.6 | **8.4** | 0 | `100.0%` |
| 9:30 | 22.7 | **68.4** | 0 | **`91.1%`** | 31.6 | **68.4** | 0 | `100.0%` |
| 9:45 | 32.4 | **35.6** | 0 | **`68.0%`** | 64.4 | **35.6** | 0 | `100.0%` |
| 10:00 | 9.3 | **77.3** | 8 | **`94.6%`** | 22.7 | **77.3** | 0 | `100.0%` |
| 10:15 | 32.9 | **32** | 5.3 | **`70.2%`** | 68 | **32** | 0 | `100%` |
| 10:30 | 15.1 | **34.7** | 0 | **`49.8%`** | 65.3 | **34.7** | 0 | `100.0%` |
| 10:45 | 20.4 | **67.1** | 0 | **`87.5%`** | 32.9 | **67.1** | 0 | `100.0%` |
| 11:00 | 6.7 | **21.8** | 20 | **`48.5%`** | 78.2 | **21.8** | 0 | `100.0%` |
| 11:15 | 25.3 | **56.9** | 2.7 | **`84.9%`** | 43.1 | **56.9** | 0 | `100.0%` |
| 11:30 | 80.9 | **55.6** | 0 | **`136.5%`** | 44.4 | **55.6** | 0 | `100.0%` |
| 11:45 | 46.2 | **33.8** | 0 | **`80.0%`** | 66.2 | **33.8** | 0 | `100.0%` |
| 12:00 | 6.7 | **39.6** | 21.8 | **`68.1%`** | 60.4 | **39.6** | 0 | `100.0%` |

---

### L1 案例 3（跨时间点 25 分箱分布整表重复）：*eLife* (2024) — `10.7554/eLife.99194`

- **论文信息**：*Cyclic di-GMP as an antitoxin regulates bacterial genome stability and antibiotic persistence in biofilms.*
- **发表日期 / 在线状态**：2024-10-04 | `PMID: 39365286` | `PMCID: PMC11452175` | **无撤稿、无勘误、无关注表达**
- **末位作者 / 杰青项目号**：Yingying Pu（武汉大学医学研究院 / 免疫与代谢前沿科学中心）| NSFC 杰青项目：**`82025011`**
- **源数据文件**：`10.7554_eLife.99194__elife-99194-fig1-figsupp1-data1-v1.xlsx`（SHA-256: `4c56061a4b787785dc3edca54264cbe7d2ec7f987c62c6be71ea1f531347d28f`；`core.xml`: `creator/lastModifiedBy=liao Hebin`, `modified=2024-09-06T01:50:08Z`）
- **取证定位与原文图注核验**：eLife 原文 API 图注明确写明 *`(C–E) Frequency distribution of c-di-GMP levels (R⁻¹ score) within the planktonic subpopulation from the static biofilm system harboring c-di-GMP biosensor at 0.5 hr (C), 2 hr (D), 3.5 hr (E).`*。但 `Fig. 1- figure supplement 1C`（0.5 h）与 `Fig. 1- figure supplement 1E`（3.5 h）全部 25 个分箱（`B3:B27`）6 位小数频率完全相同，精确对应同一批 `N = 137` 细胞计数（`1, 29, 84, 19, 4`），而中间 2 h（1D）为独立样本 `N = 145`。

| R⁻¹ Score 分箱 | Fig. 1-supp 1C (0.5 h) | 反推细胞数 (N=137) | Fig. 1-supp 1D (2 h) | Fig. 1-supp 1E (3.5 h) | 1C 与 1E 差值 |
|---:|---:|---:|---:|---:|---:|
| 0.1 | `0` | 0/137 | `0` | `0` | `0.000000` |
| 0.2 | `0.007299` | 1/137 | `0` | `0.007299` | `0.000000` |
| 0.3 | `0.211679` | 29/137 | `0.2` | `0.211679` | `0.000000` |
| 0.4 | `0.613139` | 84/137 | `0.537931` | `0.613139` | `0.000000` |
| 0.5 | `0.138686` | 19/137 | `0.206897` | `0.138686` | `0.000000` |
| 0.6 | `0.029197` | 4/137 | `0.041379` | `0.029197` | `0.000000` |
| 0.7 | `0` | 0/137 | `0.006897` | `0` | `0.000000` |
| 0.8 | `0` | 0/137 | `0.006897` | `0` | `0.000000` |
| 0.9 | `0` | 0/137 | `0` | `0` | `0.000000` |
| 0.8–2.5 (共 18 格) | `0` | 0/137 | `0` | `0` | `0.000000` |

## 四、人工核验确证 L2 中高疑点清单（2 篇未撤稿论文 / 2 项独立 L2 异常）

### L2 案例 1（公式列硬编码覆写并传导至下游 %MPE）：*eLife* (2020) — `10.7554/eLife.55289`

- **论文信息**：*Different neuronal populations mediate inflammatory pain analgesia by exogenous and endogenous opioids.* | 2020-06-10 | `PMID: 32519950` | `PMCID: PMC7311172` | PI: **Yan-Gang Sun**（中科院神经科学研究所）| NSFC 杰青项目：**`31825013`** | 在线无撤稿/勘误
- **定位与证据**：`10.7554_eLife.55289__elife-55289-fig3-data1-v2.xlsx` :: `3d-vglut2ki s.c. tail immersion` 单元格 **`F13`**（69 号小鼠）。同列其余 21/22 只小鼠均使用公式 `=AVERAGE(D_r:E_r)`，唯独 `F13` 无公式且硬编码为 **`4.46`**（真实均值 `AVERAGE(4.30, 4.46) = 4.38`），直接传入下游 `%MPE` 区域 `G37:M37`（`=(G13-F13)/(20-F13)*100`），使全部 7 个给药后时间点镇痛百分比系统性偏移。

| 行号 | 小鼠编号 | 基线 1 (D) | 基线 2 (E) | F 列公式/值 | 真实均值 | 下游 %MPE 5/15/30 min（当前值） |
|---:|---:|---:|---:|---|---:|---|
| 12 | 61 | 4.16 | 4.09 | `=AVERAGE(D12:E12)` (= 4.125) | `4.125` | [6.709, 18.173, 37.071] |
| 13 | 69 | 4.3 | 4.46 | `4.46` (= 4.46) | `4.38` | [-0.45, 0.644, -4.376] |
| 14 | 68 | 4.56 | 4.03 | `=AVERAGE(D14:E14)` (= 4.295) | `4.295` | [5.062, 17.479, 29.768] |

### L2 案例 2（跨图 F4/80+ 细胞密度逆序/逐格复用与同面板标志物完全一致）：*eLife* (2024) — `10.7554/eLife.95811`

- **论文信息**：*GDF2 and BMP10 coordinate liver cellular crosstalk to maintain liver health.* | 2024-10-25 | `PMID: 39453386` | `PMCID: PMC11509670` | PI: **Li Tang**（北京蛋白质组研究中心）| NSFC 杰青项目：**`82225009`** | 在线无撤稿/勘误
- **定位与证据**：`Figure 1E`（图注声明 `CLEC4F/F4/80`，3–12 周龄，`n=6/group`，标尺 100 μm，实表 n=5）与 `Figure 2E`（图注声明 `F4/80/CD64`，12 周龄，`n=5/group`，标尺 50 μm）：
  - `Figure 1E` WT `CLEC4F+` (`B2:F2`) = `[560.01, 503.6, 418.97, 441.17, 454.65]` **完全等于** `Figure 1E` WT `F4/80+` (`I2:M2`) = `[560.01, 503.6, 418.97, 441.17, 454.65]`；
  - `Figure 2E` WT `F4/80+` (`I2:M2`) = `[454.65, 441.17, 418.97, 503.6, 560.01]` 为 `Figure 1E` 的**精确逆序**；
  - `Figure 2E` KO `F4/80+` (`I3:M3`) = `[374.17, 390.77, 412.34, 263, 279.59]` 与 `Figure 1E` KO `F4/80+` (`I3:M3`) = `[374.17, 390.77, 412.34, 263, 279.59]` **逐格完全相同**。
  - 需核查两图是否源自同一批多标切片定量及为何图注周龄/n 值/标尺不一致，按零误报原则保守定级为 **L2**。

## 五、误报排除日志（FP-Rejection Log — 零误报人工闸门记录）

本次双层扫描共产生 **21,292** 条 Layer 1 + Layer 2 原始告警，以及 628 条扩展顺子小数告警与 16 条舍入等差告警。经人工逐表审查表头、邻接单元格、XML 公式与论文原文方法/图注后，**剔除全部良性假阳性**，分类记录如下：

| 假阳性类别 | 排除原始告警数 | 代表性核查案例 | 排除依据 |
|---|---:|---|---|
| Bioinformatics / Omics / GO-KEGG / Proteomics Bulk Ties (Layer 1 Tier 1/2/3) | 20,880 | 10.1038/s41422-024-01058-4 (Cell Research, Rice DEG all_compare sparse zero/p-val rows)<br>10.1038/s41422-021-00532-7 (Cell Research, 'C3 vs DMSO' vs subset sheet 'C3 vs DMSO changed proteins' & lipidomics QC-1/QC-2/QC-3 pooled injections)<br>10.1038/s41418-025-01582-9 (CDD, MS Peptides identical Qvality PEP/1,1,1 metadata) | 生信差异表达表、蛋白组质谱误差列（观测质量与偏差列天然相差固定理论质量）、富集分析离散计数/p值并列、以及主表与子集筛选表间的合法重复，非湿实验造假。 |
| Legitimate Shared Controls / Cross-Panel Re-Plotting / Coordinate Axes (Layer 1 Tier 1/2) | 282 | 10.1038/s44321-026-00494-6 (EMBO Mol Med, Fig.7E bar data legitimately re-plotted as Fig.7F gH2AX vs IL1 scatter correlation)<br>10.1038/s44319-026-00749-w (EMBO Rep, EV3A USP25 vs CYR61 & EV3B USP25 vs CTGF sharing same 374 TCGA LIHC USP25 column)<br>10.1038/s42003-023-05637-w (Comm Bio, Supp Fig 2D EPSC baseline = Supp Fig 2F ACSF pre-drug baseline of the same 14 patched neurons) | 逐一核对原始表头与论文图注/方法后，确认为同一实验队列在不同子图的多维展示（如柱状图→相关性散点图、给药前基线、化羽分食前基线、浓度稀释轴或固定序列长度坐标）。 |
| Discrete Quantization Grid / Smooth Monotonic Growth-Curve Collisions (Layer 1 Tier 1/2) | 152 | 10.1038/s44318-026-00956-0 (EMBO J, 1D vs 5D OD600 growth curves: 6-point shifted window at 230–280 min vs 130–180 min diverges immediately at adjacent 220 min & 290 min; 0.001-step smooth monotonic birthday-paradox collision)<br>10.1038/s42003-026-10827-3 (Comm Bio, Fig 5E Sholl intersections quantized on 0.2 grid across 25 neurons)<br>10.1038/s44319-025-00507-4 (EMBO Rep, microtubule density quantized to 0.1) | 粗离散量化步长（0.1 / 0.2 / 0.43 octave / 0.001 OD 单调递增曲线）在大规模滑窗配对下产生的生日悖论偶发短序列重合，邻接行立即发散，非人工复制平移。 |
| Post-Paste Uniform Jitter Alerts on Physiological Curves & Technical Replicates (Layer 2 Jitter) | 103 | 10.1038/s41418-026-01838-y (CDD, Seahorse XF Mito Stress OCR technical replicate wells tracking identical Oligomycin/FCCP/Rot-AA phase transitions; plus LUAD tumor iBAQ cross-order housekeeping correlation)<br>10.1038/s44321-025-00299-z (EMBO Mol Med, Fig EV4A protected mice body weight % fluctuating tightly within 92–103% physiological homeostasis, CV~0.02)<br>10.7554/eLife.107214 (eLife, replicate 2/3 compared directly against the Mean column of those replicates) | Seahorse 阶梯加药曲线同组技术复孔、保护组小鼠正常体重稳态（92–103%）、以及复孔与自身均值的天然高相关导致低残差方差，经逐表核查后全部排除。 |
| Benign Hidden Rows / Columns (Proteome Discoverer Outlines, AutoFilter, Instrument Export & Separator Cols) | 9 | 10.1038/s44318-024-00244-9 (EMBO J, 4 sheets: Proteome Discoverer native collapsed peptide sub-rows under Master Protein rows)<br>10.1038/s41423-025-01376-6 (CMI, Proteins sheet: 12,802 collapsed Proteome Discoverer nested peptide rows)<br>10.1038/s41422-025-01080-0 (Cell Research, 5,751 hidden rows from active Excel AutoFilter) | 质谱软件（Proteome Discoverer / MultiQuant）原生折叠肽段行或仪器诊断列、Excel 自动筛选器隐藏行及表头排版隐藏行，非异常隐藏阴性样本。 |
| Benign Hardcoded Summary Totals Below =SUM() Row (Layer 1 Override) | 4 | 10.1038/s44319-025-00537-y (EMBO Rep, 4 cells: E43206/I43206 & E40679/I40679 placed below the =SUM() row as group total annotations) | 位于 4 万行 FPKM 表最底端 =SUM() 汇总行下方的分组统计数字标注，并非篡改数据列公式。 |
| Timezone-Induced Metadata Timestamp Inversion (Layer 1 Metadata) | 2 | 10.1186/s12916-023-03232-8 (BMC Medicine, MOESM5 & MOESM6: created=2023-11-01T17:51:29Z vs modified=2023-11-01T09:54:09Z, exact -8h UTC+8 Beijing time vs UTC software offset) | 创建时间与修改时间恰好相差 8 小时（UTC+8 本地时间与 UTC 标准时间混写，WPS/Excel 常见元数据特性），实为创建后 3 分钟保存，非篡改时间。 |
| Benign Metascape Template Comments & Bioinformatics VLOOKUP External Links (Layer 2 XML) | 6 | 10.1186/s40104-024-01016-5 (JASB, 2 Metascape auto-generated GO header comments: 'We may only review _Summary rows...')<br>10.1038/s41392-021-00614-3 (STTT, VLOOKUP external link to local sum_kraken_stat_20200818.xlsx)<br>10.1186/s12864-024-10838-6 (BMC Genomics, VLOOKUP external link to local Revise1 bmc genomics/Supplementary Tables.xlsx) | Metascape 富集表自带字段说明批注，以及生信注释表残留的本地 VLOOKUP 外部工作簿链接（仅提示路径隐私暴露，不构成数据造假）。 |
| Random-Chance 6-Digit Keyboard Runs Inside Massive >10k-Row Omics Matrices (Extended Scan) | 470 | 10.1038/s41392-026-02742-0 (STTT, 185 scattered hits across 12,141 proteins × >100 cols = >1.2M floats, rate ~0.015%)<br>10.1038/s44319-025-00537-y (EMBO Rep, 107 scattered hits across 4 sheets × 43k genes × 8 cols = ~1.4M floats, rate ~0.008%)<br>10.1186/s40168-024-01818-9 (Microbiome, 95 scattered hits across 7 sheets × 18k taxa × 18 cols = >2M floats, rate ~0.004%) | 超百万级生信矩阵中按均匀随机期望（~0.008%–0.015%）零星出现的随机 6 位顺子数字，与 STTT 10.1038/s41392-026-02696-3 Supplementary Fig.11k 单一湿实验小表 67.8%（158/233，复孔 90.6%）的聚集率存在数百个数量级差异。 |

## 六、局限性与复核建议

1. **随机函数零检出**：在全部 240 份未撤稿 `.xlsx` 的 735,652 个原生 XML `<f>` 公式中未检出残留 `RAND()`/`RANDBETWEEN()`/`NORM.INV()` 公式；但正如 L1 案例 1（`STTT` `10.1038/s41392-026-02696-3`）所示，现代造假往往在发布前“粘贴为数值”（0 公式），却在数值层留下了无法抹去的**键盘顺子小数尾数**与**精确对称常数偏移**指纹。
2. **后续复核建议**：建议对 3 篇 L1 论文（尤其是 `10.1038/s41392-026-02696-3` 的 `Supplementary Fig.11k` 与 `Supplementary Fig.20g`）开展原始仪器导出文件（NanoTemper MST 原始 `.moc`/`.xlsx` 文件与酶标仪原始 OD 导出表）核验，并对同课题组其他未撤稿论文附表做定向延伸审计。
