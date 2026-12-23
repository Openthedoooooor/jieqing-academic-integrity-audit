# Cluster C225: C219 5 个 L1 命中点的集群升级审计报告（R2）

- **排除规则**：严格排除 C219 全部 5 篇种子 L1 论文（`PMC12397247`、`PMC13462575`、`PMC12491509`、`PMC11101624`、`PMC12321983`）、1 篇 L2 论文（`PMC13458083`）及 C219 ECUST 全部 20 篇论文和 20 位末位 PI。
- **核心发现**：**Arm 2（ECUST 独立零预减基线，`N=20` 独立末位 PI，35 个 `.xlsx` 工作簿）** 新增 **1 篇确凿 L1**（**`PMC11696549`**，Youjun Yang，2025 *Nature Communications*，`5.0%`）；合并 C219 + C225 Arm 2 的 ECUST 独立零预减队列达 **`N=40`**，**`L1 = 3/40 (7.5%)`**，**`L1+L2 = 4/40 (10.0%)`**。

## 1. 分臂 / 分节点统计（`per_hub_stats.csv`）

| 臂 | 节点 | 目标 / 机构 | EPMC 精确匹配 | 排除种子 | 非种子 OA PMC | 发现 xlsx 论文 | 已下载 | 扫描 clean | L1 | L2 | L1 率 | 已有勘误 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Arm 1 | `PI_ECUST_ZLL` | Zong-lin Li (ECUST) | 10 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0.0% | 0 |
| Arm 1 | `PI_ECUST_KFL` | Kang Fei Liu (ECUST) | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0.0% | 0 |
| Arm 1 | `PI_NJTECH_SC` | Shuangjun Chen (NanjingTech) | 7 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0.0% | 0 |
| Arm 1 | `PI_SCNU_CW` | Chen Wang (见下归属更正) | 0 (SCNU) | 1 | 4 (NNU) | 0 | 0 | 0 | 0 | 0 | 0.0% | 0 |
| Arm 1 | `PI_SCNU_XYW` | Xiaoyun Wang (SCNU) | 16 | 1 | 7 | 2 | 0* | 0 | 0 | 0 | 0.0% | 0 |
| **Arm 2** | **`ECUST_R3`** | **ECUST 独立基线 (2022–2026)** | 174 | 20 | 20 | 20 | 20 | **19** | **1** | **0** | **5.0%** | **2** |

*\*注：`Xiaoyun Wang`（SCNU）的 2 篇非种子末位 OA 论文含 11 个 `.xlsx`（`PMC10581176` *Microbiol Spectr* 2023 [3 xlsx]、`PMC11267274` *Adv Sci* 2024 [8 xlsx]），因 NCBI PMC `/bin/` 返回 HTTP 404 且 Europe PMC `supplementaryFiles` 超时未能下载，诚实记为 `download_blocked=2`（不计入 `scanned_clean`）。*

## 2. 关键归属更正（`PMC11101624` — `Chen Wang`）

- 核查 C219 种子论文 `PMC11101624`（`10.1038/s41467-024-48613-6`）的原始 PMC XML 发现：
  - 末位通讯作者 **`Chen Wang`** 的**唯一单位是南京师范大学（Nanjing Normal University, `Aff1`）**。
  - **华南师范大学（SCNU, `Aff3`）** 归属于共同通讯作者 **`Ya-Qian Lan`**（同时挂名 `Aff1` 南京师范大学与 `Aff3` 华南师范大学）。
  - 因此 SCNU 校内 `Chen Wang` 无精确机构匹配（同名异人已严格剔除）；进一步排查南京师范大学 `Chen Wang`（纳米流体/膜方向）的 4 篇非种子 OA PMC 论文（`PMC13557080`、`PMC13459053`、`PMC12100660`、`PMC12459381`），PMC XML 中均无 `.xlsx` 附件。

## 3. 已核验新增 L1 命中（`verified_new_hits.csv`）

### **`ECUST_R3` `PMC11696549`** (`10.1038/s41467-024-55445-x`, 2025 *Nature Communications*, **Youjun Yang**, ECUST)
- **标题**: *A stable and biocompatible shortwave infrared nanoribbon for dual-channel in vivo imaging*
- **工作簿 / 位置**: `41467_2024_55445_MOESM6_ESM.xlsx` → `Supplementary Fig. 36C!AJ3:AJ1394 (C2-88D)` 与 `AK3:AK1394 (C2-90D)`
- **异常类型**: **`LIVE_LINEAR_EXTRAPOLATION_SYNTHETIC_SPECTRA`**（**2,784 个活 Excel 公式单元格**）
- **确定性证据**:
  - `C2-20D` 至 `C2-86D` 为 20 °C–86 °C 吸收光谱原始数据；
  - **`C2-88D`（88 °C，列 `AJ`）全 1,392/1,392 行**均为活公式 **`=ROUND(AI{r}-(AH{r}-AI{r})*0.9, 4)`**（由 84 °C 与 86 °C 线性外推合成）；
  - **`C2-90D`（90 °C，列 `AK`）全 1,392/1,392 行**均为活公式 **`=ROUND(AJ{r}-(AH{r}-AI{r})*0.3, 4)`**（在已合成的 88 °C 光谱基础上继续外推合成）。
- **300 DPI 视觉核验**: 已渲染 SI PDF 第 20 页并放大核验面板 C（`evidence/ecust_r3_11696549_s36_p20-20_panelC.jpg`）。图上标注温度扫描为 `T = 20 °C` → `T = 90 °C`，第 20–21 页图注声明 `"temperature-dependent absorption spectra between 293 K and 363 K"`，**未披露任何外推或数据合成**。
- **出版状态**: Crossref/PubMed 均无撤稿或勘误记录。

## 4. 假阳性排除（0.0% FP）与已有勘误

- **良性排除**:
  - `PMC11871307`（`Fig. 4D`）：78/78 精确中点为显式标注 `Motif_score` 列的 `=AVERAGE(B:C)` 活公式（`ARG_box_E.coli` 与 `MEME-ArgR_Regulon` 均值）；`Fig. 5B/5D` 为 `T.TEST` 统计公式 → **良性**。
  - `PMC10943107`（`Fig. 1h`）：3 个 `=1000/T` 阿伦尼乌斯温度换算公式 → **良性**。
  - `PMC8748799`（`Supp. Fig. 40`）：30 个 `=ROUND(cell,2)` 显示舍入公式 → **良性**。
  - `PMC11696549`（`Fig. 2c, S8, S10, S11`）：`ESi5 in MeOH` / `MeCN` / `MeOH` 跨面板对照重绘 → **良性**（L1 仅针对 `Supp. Fig. 36C` 的 2,784 个活外推合成公式）。
  - `PMC11530681`（XAS 能量轴）、`PMC10667242`（电化学电位轴）、`PMC12913659`（XRD 2θ 轴）、`PMC11341957`（DOS 能量轴） → **良性横轴对齐**。
  - `PMC11825942`（12 作者国际合作，ECUST `Siyuan Shen` 为通讯作者、末位为 `Christoph Scherber`） → 0 异常。
- **已有出版通知（无撤稿）**:
  - `ECUST_R3 PMC12215895`（`10.1038/s41467-025-60858-3`）：出版商 Correction `10.1038/s41467-026-69147-z`。
  - `ECUST_R3 PMC11148020`（`10.1038/s41467-024-48364-4`）：出版商 Correction `10.1038/s41467-025-67497-8`。
