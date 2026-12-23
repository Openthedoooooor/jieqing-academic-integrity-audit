# Cluster C240 — C9 Physical/Materials/Engineering Clean Control (`N=80`, Zero Pre-Sub)

## 核心结论（Executive Summary）

本队列对 **4 所 C9 顶尖高校的物理/材料/工程/化学学院**（严格排除医学院与附属医院）执行了 **零预扣除（Zero Pre-Subtraction）、`N=20` 独立通讯末位 PI/校、2026 *Nature Communications* / *Communications Engineering* OA 含 Source Data Excel** 盲审，共扫描 **80 篇论文 / 101 个 Excel 工作簿**，经 300 DPI PDF 图像肉眼复核与全部 10 类良性假阳性陷阱排除后：

- **C9 物理/材料/工程汇总 L1 率：`5/80 = 6.25%`**（`75/80` 洁净，`0` L2，`0` 撤稿，`2` 篇既往勘误）
- **对比 211/理工/师范队列（`C219+C226`）：`10/156 = 6.41%`**（Fisher 精确检验双侧 `p = 1.0000`）
- **科学判断**：顶尖 C9 物理/材料/工程实验室的 Source Data Excel 异常率（**6.25%**）与 211/理工/师范院校（**6.41%**）**几乎完全重合**；`ZJU`（**10.0%**）与 `SJTU`（**10.0%**）直接追平 `DUT`（10.0%）与 `BUAA`（10.0%）。**高异常率是“物理/材料/工程/化学实验曲线与表征数据”这一学科模态的系统性现象，而非低梯队院校独有。**

## 分校统计（`per_hub_stats.csv`）

| 校区 | 扫描篇数 | 独立末位 PI | 工作簿数 | 洁净篇数 (`scanned_clean`) | L1 | L2 | L1 率 | 既往勘误/撤稿 | 历史队列重叠 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NJU** (Nanjing University (Phys/Mat/Chem/Eng)) | 20 | 20 | 23 | 20 | **0** | 0 | **0.00%** | 0 | 6 |
| **Fudan** (Fudan University (Phys/Mat/Chem/Eng, excl. SHMC/hospitals)) | 20 | 20 | 21 | 19 | **1** | 0 | **5.00%** | 1 | 12 |
| **ZJU** (Zhejiang University (Eng/Mat/Energy/Phys, excl. Med/hospitals)) | 20 | 20 | 35 | 18 | **2** | 0 | **10.00%** | 0 | 4 |
| **SJTU** (Shanghai Jiao Tong University (Eng/Mat/Phys/Chem, excl. Med/hospitals)) | 20 | 20 | 22 | 18 | **2** | 0 | **10.00%** | 1 | 2 |
| **合计（C9 物理/工程）** | **80** | **80** | **101** | **75** | **5** | **0** | **6.25%** | **2 勘误 / 0 撤稿** | **24** |

## 5 篇 300 DPI 实锤 L1（全部 0 OOXML `<f>` 公式，0 撤稿/勘误）

1. **`[ZJU] PMC13796888`** (`10.1038/s41467-026-79064-w`, Chenguang Ouyang, 2026 *Nat Commun*) — **完全曲线克隆**
   - `Fig.5c!M` (`2.6 mm`) 与 `Fig.5c!R` (`3.1 mm`)：**1,507/1,507 行 5 位小数逐位全同**（`max_abs_diff = 0.000e+00`，`<f>=0`）。
   - **300 DPI 目检**（`evidence/PMC13796888_fig5_p8-08.jpg`）：Fig. 5c 二维阻抗匹配等高线图在 `3.1 mm` 处肉眼可见一条横切主峰的异常青色条带。
2. **`[ZJU] PMC13824453`** (`10.1038/s41467-026-79066-8`, Bin Yang, 2026 *Nat Commun*) — **双重实锤（XRD 克隆 + 假 n=3 合成三点回填）**
   - `Figure S12!B` (`PE/RM`) 与 `C` (`PE/HF`)：**2,497/2,497 行 5 位小数逐位全同**（`<f>=0`）。
   - `Figure S16`：图注声称 `n=3 each; All error bars are as mean±SD`，但 Excel 中每组 3 个所谓原始重复均为精确的 **`[mean, mean-SD, mean+SD]` 合成三点**（如 PE/HF 抗折强度：`15.03002, 14.23002, 15.83002`，`Mean=15.03002, SD=0.8`）。
   - **300 DPI 目检**（`evidence/PMC13824453_figS12_p38-38.jpg`、`evidence/PMC13824453_figS16_p42-42.jpg`）：Fig. S16 每个柱顶的三个空心圆点精确钉在上误差帽、柱顶与下误差帽上。
3. **`[SJTU] PMC13752301`** (`10.1038/s41467-026-78658-8`, Boyu Zhang, 2026 *Nat Commun*) — **精确常数比例缩放**
   - `Fig.S18!A:B` (`0 h`) 与 `G:H` (`12 h`)：循环拉伸应力-应变曲线在 **73/73 行全部满足精确常数比 `0 h / 12 h = 7.66666667 (23/3)`**（`unique_ratios=1`, `rdev=2.3e-16`, `<f>=0`），且应变 X 轴完全相同。
   - **300 DPI 目检**（`evidence/PMC13752301_figS18_p23-23.jpg`）：图注将 `0 h` 与 `12 h` 描述为不同碱处理时间的实测曲线，且正文据此选用 `12 h` 样品用于软体机器人演示。
4. **`[SJTU] PMC13503706`** (`10.1038/s41467-026-75766-3`, Junliang Zhang, 2026 *Nat Commun*) — **完全曲线克隆**
   - `figure4e-g!J` (`-0.4V`) 与 `K` (`-0.45V`)：**779/779 行 9 位小数逐位全同**（`max_abs_diff = 0.000e+00`，`<f>=0`）。
   - **300 DPI 目检**（`evidence/PMC13503706_fig4_p6-06.jpg`）：Fig. 4e 展示 `Zn-N-C` 在 `0.0 V` 至 `-1.1 V` 的独立原位 ATR-SEIRAS 光谱。
5. **`[Fudan] PMC13392247`** (`10.1038/s41467-026-73953-w`, Dongliang Chao, 2026 *Nat Commun*) — **精确常数比例缩放（EIS 实部与虚部同步缩放）**
   - `Supplementary Fig. 18!AL:AM` (`1.0 mA cm-2`) 与 `AN:AO` (`1.5 mA cm-2`)：**全部 37/37 行 `Re(Z)` 与 `-Im(Z)` 均同步按常数 `~1.1495×` 缩放**（比值 `0.869943 ± 0.000003` 与 `0.86994 ± 0.00001`，5 位小数，`<f>=0`）。
   - **300 DPI 目检**（`evidence/PMC13392247_figS18_p26-26.jpg`）：图 b 给出两个看似独立的 Nyquist 弧与拟合值（`Rct = 116.19 Ω` vs `101.61 Ω`），但几何形状（含负虚部感抗钩）完全同比例放大。

## 事后重叠检查（Post-Hoc Overlap Check）与良性假阳性排除

- 历史队列重叠数：**`24/80`**（所有重叠均在分母中诚实保留；L1 命中重叠情况见 `verified_new_hits.csv`）。
- 本轮共排除 **11 项良性假阳性陷阱**（含 CD/摩尔椭圆率单位换算 `PMC13490367`、`R/R0` 归一化 `PMC13376812`、瀑布图水平偏移 `PMC13376637`、堆叠图垂直平移 `PMC13276174` / `PMC13677736`、Raw-vs-Fit 同一样品复绘 `PMC13586381`、Origin 导出负数公式串等）。
- Crossref/PubMed 既往勘误 2 篇：`[Fudan] PMC13106799`（2026-12-16 Correction）、`[SJTU] PMC13518808`（2026-11-30 Correction）；**撤稿 0 篇**。
