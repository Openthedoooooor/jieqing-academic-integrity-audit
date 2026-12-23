# Cluster C203 审计报告：云南大学祁斌（Bin Qi）全职业非种子排查与西南边疆高校生命科学基线

- **执行节点**：R2（严格零本地重算，零与 M28/C200 种子重叠）
- **排除种子（3 篇已知 L1）**：`PMC13649122`（*PLOS Biol* 2026，M28）、`PMC11021419`（*Nat Commun* 2024，C200）、`PMC12462476`（*Nat Commun* 2025，C200）
- **祁斌唯一身份锁定**：`ORCID: 0000-0003-2261-1550`（云南大学生命科学学院 / 云南省细胞代谢与疾病重点实验室），严格剔除 15 篇同名异人候选。

## 一、核心结论

1. **祁斌（Bin Qi）正式升级为 `4× 连续 L1` 高危节点**：
   - 在排除 3 篇已知种子后，完成其 **全部 6 篇非种子 OA+Source Data Excel 论文（86 个 Excel 文件）** 的全量审计（另含 1 篇无 Excel 的 *STAR Protocols*），**新捕获 1 篇确凿无误的 `L1`（`C203-H01`：`PMC12956088`，*PLoS Biology* 2026）**！
   - 非种子 Ring-1 阳性率：**`1/6 = 16.67%`**；
   - **全职业 OA+Excel 论文累计 `L1` 率：`4/9 = 44.44%`**（3 种子 + 1 非种子新命中）！
   - **共同通讯/末位作者警报**：`C203-H01` 中祁斌为倒数第二作者（10/11），末位作者为 **Zhaoyu Shan（Shan Z）**（与祁斌在 *EMBO Mol Med* 2026、*eLife* 2024/2025、*Nat Commun* 2024 高度绑定合作）。

2. **西南边疆高校生命科学基线（Arm 2 Ring-3，合计 `57` 篇、`128` 个 Excel）**：
   - **新捕获 1 篇独立 `L1`（`C203-H02`：`PMC12391324`，*Communications Biology* 2025，云南大学信息学院通信工程系，与祁斌完全无重叠）**：`Fig2G TopDom` 与 `Fig3E CTCF_sta` **199/200 行 9 位小数完全比特级一致**（仅末行 R202 不同，`P < 1e-300`）。
   - 基线总 `L1` 率：**`1/57 = 1.75%`**（YNU 独立 PI `1/20 = 5.00%`，GZU 生命/农学 `0/17 = 0.00%`，GXU 生命/生医 `0/20 = 0.00%`）。
   - 祁斌全职业 `L1` 率（`44.4%`）是西南边疆高校基线（`1.75%`）的 **`25.4 倍`**！

## 二、精确分母表（`per_hub_stats.csv`）

| 队列 (`hub_id`) | 说明 | `scanned_clean` | Excel 数 | 新 `L1` | 新 `L2` | `L1` 率 |
|---|---|---:|---:|---:|---:|---:|
| `Ring1_BinQi_YNU` | Arm 1 — Ring-1 Bin Qi (non-seed OA+Suppl) | 7 | 91 | 1 | 0 | 14.29% |
| `Ring2_CoreCoauthor_YNU` | Arm 1 — Ring-2 YNU Cell Metabolism / Co-authors (non-Bin-Qi) | 2 | 3 | 0 | 0 | 0.00% |
| `YNU_nonBinQi` | Arm 2 — Ring-3 Yunnan Univ (independent PIs) | 20 | 25 | 1 | 0 | 5.00% |
| `GZU_LifeAgri` | Arm 2 — Ring-3 Guizhou Univ Life Sci / Agri (excl. FineChem) | 17 | 36 | 0 | 0 | 0.00% |
| `GXU_LifeBio` | Arm 2 — Ring-3 Guangxi Univ Life Sci / Biomed | 20 | 61 | 0 | 0 | 0.00% |

## 三、确凿新命中明细（`0.0% FP`，全部未撤稿/无勘误）

### 1. `C203-H01` — `PMC12956088`（*PLoS Biology* 2026，Ring-1 祁斌）
- **DOI**：`10.1371/journal.pbio.3003685` | **PMID**：`41746947`
- **标题**：*Microbial tryptophan metabolism activates host lysosomal activity to facilitate lipid breakdown.*
- **作者**：`Zhang K, Luo Z, Chen Y, Li Y, Wang L, Liu Y, Yang R, Li Q, Zhao J, Qi B, Shan Z`
- **元数据 (`docProps/core.xml`)**：`creator=柯楠 张 / lastModifiedBy=柯楠 张 (modified 2026-02-05T14:26:48Z)`（精确对应第一作者 `Zhang K`）
- **取证文件与坐标**：`pbio.3003685.s011.xlsx :: Fig.2H`
- **核心证据**：`WT`（`R54:R71`）与突变体 `lbp-8(gk5151)`（`R5:R22`）**连续 18 条线虫完全比特级一致**（36 个原始 `oil area` + `whole area` 测量值及 36 个派生比值/归一化值，合计 **72/72 单元格完全一致**，`P < 1e-100`）。
- **数学实证污染已发表均值**：真实 `WT`（`R5:R53`, n=49）均值为 `0.069059`，而混入 18 条克隆突变体行后的 `WT`（`R5:R71`, n=67）均值为 **`0.11120992308046`**，与表格 `Col E` 硬编码归一化分母 **`0.11120992308045`** 仅差 **`6.81e-15`**——直接导致对照组基准均值被抬高 **+61.0%**！
- **Crossref 状态**：未撤稿、无勘误（仅 `new_version` 预印本关联）。

### 2. `C203-H02` — `PMC12391324`（*Communications Biology* 2025，Ring-3 YNU 独立 PI）
- **DOI**：`10.1038/s42003-025-07635-6` | **PMID**：`40866611`
- **标题**：*Deciphering chromatin domain, domain community and chromunity for 3D genome maps with Mactop.*
- **作者**：`Duan R, Dang D, Fan S, Yao S, Zhang S`（云南大学信息学院通信工程系，独立于祁斌）
- **元数据 (`docProps/core.xml`)**：`creator=然 段 / lastModifiedBy=然 段 (modified 2024-12-31T14:11:40Z)`
- **取证文件与坐标**：`42003_2025_7635_MOESM3_ESM.xlsx :: Figure2!Z (TopDom)` vs `Figure3!L (CTCF_sta)`
- **核心证据**：**199/200 行连续 9 位小数完全比特级一致**（仅末行 R202 不同：`0.164759264` vs `0.153649275`）；相邻配对列（`Directionality` vs `CTCF_dya`）**0/200 匹配**（均值 `0.187605` vs `0.158928`），`P < 1e-300`。注：仅凭 Excel 无法区分无意复制粘贴与有意复用。
- **Crossref 状态**：未撤稿、无勘误。

## 四、已排除的良性假阳性陷阱（0.0% FP 控制）
- `PMC11377039` (*eLife* 2024, 祁斌) `Fig4J` `R:W == J:O`：同表头同 `n` 的粘贴值作图副本。
- `PMC11618335` (*Nat Commun* 2024, 祁斌) `Fig3F` vs `FigS8A`：明确标注的共享 `WT(N2)` 对照。
- `PMC11458176` (*eLife* 2024, 祁斌) `Fig4F/Fig3B/Fig4E`：qPCR 原始技术复孔 CT 均值汇总。
- `PMC12484869` (*Commun Biol* 2025, YNU) `fig2D`：多方法空间转录组 SVG 基因评分表。
- `PMC8921200` (*Nat Commun* 2022, YNU) `RAND()`：古气候团簇同位素蒙特卡洛不确定度模拟。
- `PMC11772610` (*Nat Commun* 2025, GZU) `SuppFig1` & `Fig8/SuppFig12`：DLS 粒径坐标轴与主/附表重复展示。
