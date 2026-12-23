# Cluster C248 — C240 Ring-1 同 PI 升级与 PKU/THU/CAS-IOP 顶尖物理/材料对照审计报告

## 核心结论（Executive Summary）

Cluster C248 在 **R2（104 核）** 上完成了双臂（Arm 1 + Arm 2）**零预扣除（Zero Pre-Subtraction）、0.0% 假阳性** Source Data Excel 深度取证审计，共扫描 **58 篇论文 / 71 个 `.xlsx` 工作簿**（`57` 洁净，`1` 项全新 300 DPI 实锤 L1，`0` L2，`0` 撤稿，`1` 既往勘误，`5` 篇事后重叠）：

- **Arm 1（C240 Ring-1 同 PI 非种子，2020–2026 OA Source Data Excel）**：严格排除 3 篇种子论文（`PMC13503706`、`PMC13752301`、`PMC13796888`）及 3 篇同名/异校学者干扰后，仅 `Junliang Zhang`（章俊良，SJTU）存在 1 篇非种子 *Nature Communications* Excel 论文（`PMC8813992`），经全量审查 **0 L1 / 0 L2（洁净）**；`Boyu Zhang`（SJTU）与 `Chenguang Ouyang`（ZJU）在 2020–2026 OA 库中均无其他含直接 `.xlsx` Source Data 的非种子论文。
- **Arm 2（顶尖物理/材料对照：PKU / THU / CAS-IOP，2024–2026 *Nature Communications* / *Communications*，独立末位 PI）**：
  - **PKU（物理/材料/工程/化学，排除医学部/生科）**：**`0/20 = 0.00%`**（`20/20` 洁净，27 个工作簿，事后重叠 2 篇）。
  - **THU（材料/机械/电子/物理/工程，排除医学生科）**：**`0/20 = 0.00%`**（`20/20` 洁净，21 个工作簿，既往勘误 1 篇 `PMC13454631`，事后重叠 2 篇）。
  - **CAS-IOP（北京中科院物理所，严格单位质控剔除 TIPC/APM/ICCAS 误匹配）**：**`1/17 = 5.88%`**（`16/17` 洁净，22 个工作簿，事后重叠 1 篇）——捕获 **1 项全新未重叠的 300 DPI 实锤 `EXACT_1X_CLONE` L1**：`PMC11366024`（Heng Fan，2024 *Nat Commun*，`41467_2024_52082_MOESM4_ESM.xlsx`）。
  - **Arm 2 合计**：**`1/57 = 1.75%`**（显著低于 C240 四所 C9 物理/工程对照 `5/80 = 6.25%` 与 211/理工队列 `10/156 = 6.41%`，尽管样本量有限需谨慎解读）。

## 分组统计（`per_hub_stats.csv`）

| 臂 | 组别 (`hub_id`) | 年份 | 扫描篇数 | 独立末位 PI | 工作簿数 | 洁净 (`scanned_clean`) | L1 | L2 | L1 率 | 撤稿/勘误 | 历史重叠 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Arm 1 | `R1_JunliangZhang_SJTU` | 2020–2026 | 1 | 1 | 1 | 1 | **0** | 0 | **0.00%** | 0 / 0 | 0 |
| Arm 1 | `R1_BoyuZhang_SJTU` | 2020–2026 | 0 | 0 | 0 | 0 | **0** | 0 | N/A (0 Excel) | 0 / 0 | 0 |
| Arm 1 | `R1_ChenguangOuyang_ZJU` | 2020–2026 | 0 | 0 | 0 | 0 | **0** | 0 | N/A (0 Excel) | 0 / 0 | 0 |
| Arm 2 | `PKU` | 2024–2026 | 20 | 20 | 27 | 20 | **0** | 0 | **0.00%** | 0 / 0 | 2 |
| Arm 2 | `THU` | 2024–2026 | 20 | 20 | 21 | 20 | **0** | 0 | **0.00%** | 0 / 1 | 2 |
| Arm 2 | `CAS_IOP` | 2024–2026 | 17 | 17 | 22 | 16 | **1** | 0 | **5.88%** | 0 / 0 | 1 |
| **合计** | **Cluster C248** | **2020–2026** | **58** | **58** | **71** | **57** | **1** | **0** | **1.72%** | **0 / 1** | **5** |

## 唯一 300 DPI 实锤 L1（全新未重叠，`0` 撤稿/勘误）

1. **`[CAS_IOP] PMC11366024`**（`10.1038/s41467-024-52082-2`, PMID `39217151`, **Heng Fan**, 2024 *Nature Communications*, *"Probing spin hydrodynamics on a superconducting quantum simulator"*）
   - **异常类型**：**`EXACT_1X_CLONE`**（实验误差棒列完全逐位克隆，`0` OOXML `<f>` 公式）。
   - **工作簿与位置**：`41467_2024_52082_MOESM4_ESM.xlsx` (`SourceDataFig3`), `Sheet1!O5:O31` (`Errorbar`, `W/2pi = 3.5MHz`) vs `Sheet1!P5:P31` (`Errorbar`, `W/2pi = 7MHz`)。
   - **量化证据**：两组不同无序强度实验条件（`3.5 MHz` vs `7 MHz`）的自相关函数主曲线完全独立（`I5:I31` vs `J5:J31`: `0/27` 相同，`max_abs_diff = 2.533e-02`），其余 4 组频率（`11/17/32/50 MHz`）的误差棒亦彼此不同；**但 `3.5 MHz` 与 `7 MHz` 的实验标准差误差棒列 `O5:O31` 与 `P5:P31` 在全部 `27/27` 行按 17 位有效数字逐位全同（`max_abs_diff = 0.000e+00`, $P < 10^{-300}$）**。全部 4 个工作簿 `OOXML <f> = 0`；`docProps/core.xml` 显示 `lastModifiedBy = 运豪 时`（2024-08-19，Microsoft Excel）。
   - **300 DPI 目检**：[PMC11366024_fig3_p5_crop.jpg](file:///d:/coding/论文审查/reports/cluster_C248_c240r1_pku_thu_iop_phys/evidence/PMC11366024_fig3_p5_crop.jpg) — 图注明确声明 `"Error bars (experimental data) and shaded regions (numerical data) represent the standard deviation."`；Fig. 3a 中棕红色圆圈（`3.5 MHz`）与红色方块（`7 MHz`）的误差棒已按该 Source Data 绘制。
   - **公平归因**：主实验曲线本身完全独立，此问题属于**实验误差棒列的完全复制/误覆盖（源数据组装错漏或未披露复用），而非主曲线数据捏造**。
   - **状态与重叠**：Crossref = `CLEAN`、PubMed = `CLEAN`（0 撤稿、0 勘误）；历史队列重叠 = `NONE_NEW_L1`。

## 质量控制（QC）与同名/假阳性排除记录

1. **Arm 1 同名与异校排除**：
   - `PMC12074626`（*Pest Manag Sci* 2025）：深圳大学/交大药学院海洋生物防治团队同名 `Junliang Zhang`，非燃料电池章俊良团队。
   - `PMC13864739`（*Nat Commun* 2026）：华东理工大学 `Bowei Zhang`，非 `Boyu Zhang`。
   - `PMC12273794`（*Sci Adv* 2025）：华东理工大学 `Jinlong Zhang`，非 `Junliang Zhang`。
2. **`CAS_IOP` 单位质控净化**：初筛正则误匹配了 12 篇非物理所中科院论文（TIPC/APM-Wuhan/ICCAS），已全部剔除并替换为严格核验的北京中科院物理所末位作者论文（最终 `17/20` 为 2024–2026 *Nature Communications* / *Communications* OA 中直接附带 PMC XML `.xlsx` 的最大可得独立 PI 数）。
3. **10 类良性假阳性陷阱排除**：
   - `[R1_JunliangZhang_SJTU] PMC8813992`：`Fig 4d/5c` 中点为显式标注的 `H2O2 selectivity-average = (selectivity-1 + selectivity-2)/2`。
   - `[PKU] PMC13809062`：`p.adjust` 与 `qvalue` 常数比（`0.7325331`）为 Storey q-value 定义（$\pi_0 \cdot p_{\text{adjust}}$）。
   - `[PKU] PMC13578233`：碳排放强度基线差值公式。
   - `[PKU] PMC13724732` / `[CAS_IOP] PMC11549371` / `[CAS_IOP] PMC11760362`：线性坐标轴或 $\pi$ 周长换算。
   - `[THU] PMC13482828`：二维技术经济模型参数网格。
   - `[THU] PMC13635144`：`EbN0 [dB]` 表头数字混入 BER 列导致的伪线性比。
   - `[CAS_IOP] PMC11634973`：`bulk` 与 `boundary` 表中共享同一参考位点 `#14`。
   - `[THU] PMC13454631`：Crossref 存在 `Correction` 勘误，扫描本身洁净。
4. **事后重叠清单（未预扣除）**：`PMC13389024`（C206）、`PMC13809062`（C149/C206）、`PMC13538381`（C222）、`PMC13728177`（C169）、`PMC13686960`（C159）。
