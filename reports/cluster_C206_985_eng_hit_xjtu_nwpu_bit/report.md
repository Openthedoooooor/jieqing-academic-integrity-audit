# Cluster C206 Report: 985 Engineering & Materials Flagships (HIT, XJTU, NWPU, BIT)

**设计原则**: 零预扣减（Zero Pre-Subtraction）、每校 20 位不同末位通讯作者（`N=20`/校，总计 `80` 校次 / `77` 篇唯一 PMC）、2023–2026 *Nature Communications* (`78`) / *Communications Chemistry* (`2`) 含 Source Data Excel 论文，严格执行 0.0% 假阳性与 300-DPI 图像目视核验。

## 1. 各校干净分母与检出汇总

| 高校 | 干净扫描 (`scanned_clean`) | 不同末位 PI | Excel 工作簿数 | C186 事后重叠 | L1 (新确诊) | L2 (数据整理错误) | L1 比例 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **HIT** (哈尔滨工业大学) | 20 | 20 | 24 | 5 | **1** | 0 | **5.0%** |
| **XJTU** (西安交通大学，不含附院) | 20 | 20 | 22 | 8 | 0 | **1** | 0.0% |
| **NWPU** (西北工业大学) | 20 | 20 | 20 | 0 | 0 | 0 | 0.0% |
| **BIT** (北京理工大学) | 20 | 20 | 24 | 1 | 0 | 0 | 0.0% |
| **合计** | **80** (77 唯一 PMC) | — | **90** | **14** | **1** | **1** | **1.25%** (唯一 PMC 1.30%) |

> 跨校合作重叠（正常纳入各校独立分母）：`PMC12963592` (Bin Liu, XJTU+NWPU)、`PMC12638966` (Xiaoming Chen, XJTU+NWPU)、`PMC13168690` (Yang Li, HIT+BIT)。事后与 C186 重叠共 14 校次（含 0 篇 C186 已知 L1 种子）。

## 2. 已确认新增命中

### 🔴 L1 — `[HIT] PMC12916806` (Xiaojun Han, *Nature Communications*, 2026)
- **DOI**: `10.1038/s41467-026-68503-3`（**Unretracted**, Crossref `updated-by=0`）
- **标题**: *An artificial cell capable of signal transduction mediated by ADRB2 for the regulation of glycogenolysis*
- **单位**: 哈尔滨工业大学化工与化学学院（3 个单位均为 HIT 纯校内单位）
- **文件与工作表**: `41467_2026_68503_MOESM6_ESM.xlsx` → `Supplementary Fig. 4`（`0` 个 `<f>` 公式；`core.creator='liuyanhao'`, `lastModifiedBy='刘延浩'`, `modified='2025-12-18T09:30:30Z'`）
- **实锤机制**: 声称对应 **7 个独立 cAMP 浓度**（10、50、100、150、200、250、300 μM）的 **7 条 HPLC 色谱图（每条 2,701 个时间点，含负值检测器基线噪声）全部由仅 2 条原始谱图经精确常数倍乘生成**：
  - **Family A**（`4a = 10 μM` 为基底，cols `B/K/N/Q/T`）：
    - `4d (150 μM) / 4a = 4.73437501`（`rel_spread = 1.90e-4`）
    - `4e (200 μM) / 4a = 5.76045628`（`rel_spread = 3.02e-4`）
    - `4f (250 μM) / 4a = 8.32417583`（`rel_spread = 1.79e-4`）
    - `4g (300 μM) / 4a = 15.15000000`（`rel_spread = 1.91e-4`）
  - **Family B**（`4b = 50 μM` 为基底，cols `E/H`）：
    - `4c (100 μM) / 4b = 2.30000000`（`min=2.30000000`, `max=2.30000001`, **`std = 5.25e-10`**, **`rel_spread = 6.41e-9`**）
- **图像目视核验**: 见 [HIT_PMC12916806_SFig4_p5.jpg](evidence/HIT_PMC12916806_SFig4_p5.jpg) 与 [HIT_PMC12916806_SFig4_ratios_plate.jpg](evidence/HIT_PMC12916806_SFig4_ratios_plate.jpg)。发表版 PDF 第 5 页中 `a/d/e/f/g` 呈完全一致的单峰形态（~2.1 min，含同一小肩峰），`b/c` 呈完全一致的另一套双峰形态（~2.4–2.7 min），仅纵轴缩放不同；且 `4h` 由此拟合出 `R²=0.9978` 标准曲线。
- **重要补充**: 该文在 C186 中曾被扫过（当时报告 HIT `L1=0`），**本次 C206 首次新发现并实锤**。

### 🟡 L2 — `[XJTU] PMC12706061` (Fatwa F. Abdi, *Nature Communications*, 2025)
- **DOI**: `10.1038/s41467-025-67294-3`（**Unretracted**, Crossref `updated-by=0`）
- **文件与工作表**: `41467_2025_67294_MOESM13_ESM.xlsx` → `Figure S3`
- **核验结论**: Source Data 中 `Figure S3(d)` 的 `3× (w/ 600 mm Fresnel lens)` (Col `N`) 与 `10× (w/ 300 mm Fresnel lens)` (Col `P`) **2,031/2,031 行比特级完全一致**（`max_abs_diff = 0.0`）。**但目视核验发表版 SI PDF 第 7 页 [XJTU_PMC12706061_FigS3_p7.jpg](evidence/XJTU_PMC12706061_FigS3_p7.jpg) 显示**：图 `d` 中红线（`~3×`，峰值约 48,000）与黑线（`~10×`，峰值约 63,000）是两条明显不同的真实测量曲线。故严格按 0.0% 假阳性原则降级为 **L2（Source Data Excel 粘贴错误，非正文图像造假）**。

## 3. 主要已排除的良性信号（0.0% FP）
- **`[BIT] PMC13507328` (Yijun Shi)**: `Fig. S2a` (`Running-in PI`) 与 `Fig. S2e` (`DMSO`) 10,000/10,000 行完全一致；核验 SI 图注确认两者均为同一组 `engineering PI / hexadecane / DMSO` 对照曲线跨子图复用。
- **`[NWPU] PMC13530207` (Cao Guan)**: `Fig. 3h` 精确比值 `2.007 / 3.010 / 4.013` 对应 `100 / 200 / 300 / 400 Ω` 标准定标电阻。
- **`[BIT] PMC12855986` (Zhenyu Sun)**: `Fig. 4k` 中 `Fe-DTPA` vs `Ce-DTPA` 比值 `-1.0` 为反向电位扫描横轴（`-0.2..+0.2 V`）。
- **`[HIT] PMC12855290` / `[BIT] PMC12847956` / `[HIT] PMC13601573` / `[XJTU] PMC12712056`**: 均为同一基准样品跨子图复绘。
- **`[XJTU] PMC12379145` (Hai Cheng)**: `(P-71/72/73)` 为标准 230Th 年代转 BP (1950) 换算。
- **`[XJTU] PMC12868887`**: ICLAC 原始告警 `222` 实为正文计数 `222.7 ± 29.30 cells per field` 的正则误报。
