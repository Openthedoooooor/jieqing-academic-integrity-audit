# Cluster C222 审计报告：4 所未覆盖海洋/地学/冶金/材料高校零预扣基准（N=80）

- **执行节点**：R2 (`~/audit_C222_earth_ocean_metallurgy_4univs`)
- **抽样策略**：严格分层、**零预扣**（zero pre-subtraction），2024–2026 *Nature* 系列 OA 论文且含可下载 Source Data Excel，每校 `N=20` 位互不重复末位作者 PI，合计 **`80` 篇 / `80` 个唯一 DOI / `96` 个工作簿**（中南大学严格排除湘雅医院及附属医院临床医学，`hospital_contamination = 0`）。
- **误报控制**：完整 OOXML `<f>` 公式审计 + 精确比例/偏移/克隆/键盘序列/中点检测 + 10 类良性陷阱排除（地球化学摩尔比、碳酸钙换算、力-应力换算、主图-附图同款重复展示、基线零值重合等均已剔除）。

## 一、各校干净分母与命中统计（100% Clean Denominators）

| 校区代码 | 高校 | `scanned_clean` | 唯一 PI | 工作簿数 | 年份分布 | 期刊分布 | 医院污染 | PubMed/Crossref 公告 | **L1 确认** | **L1 率** | L2 待核 |
|---|---|---:|---:|---:|---|---|---:|---:|---:|---:|---:|
| **OUC** | 中国海洋大学 | 20 | 20 | 25 | 2024:2, 2025:7, 2026:11 | Nat Commun:12, Commun Biol:8 | 0 | 0 | **1** | 5.0% | 1 |
| **CUG** | 中国地质大学（武汉/北京） | 20 | 20 | 27 | 2025:8, 2026:12 | Nat Commun:19, Nat Ecol Evol:1 | 0 | 1 | **1** | 5.0% | 0 |
| **CSU** | 中南大学（材料/冶金/化学，非湘雅） | 20 | 20 | 21 | 2024:1, 2025:11, 2026:8 | Nat Commun:20 | 0 | 0 | **1** | 5.0% | 0 |
| **USTB** | 北京科技大学 | 20 | 20 | 23 | 2024:5, 2025:6, 2026:9 | Nat Commun:20 | 0 | 0 | **0** | 0.0% | 1 |
| **合计** | **4 校总计** | **80** | **80** | **96** | 2024:8, 2025:32, 2026:40 | Nat Commun:71, Commun Biol:8, Nat Ecol Evol:1 | **0** | **1** | **3** | **3.75%** | **2** |

## 二、已核实 L1 命中（均经 300 DPI 视觉复核）

### 1. [OUC] `PMC12534559` — Yaoguang Chang (*Nature Communications*, 2025, `10.1038/s41467-025-63891-4`)
- **文件/工作表**：`41467_2025_63891_MOESM7_ESM.xlsx` → `Supplementray Figure 7`
- **异常类型**：**跨酶种色谱曲线机器精度 `1.2500×`（`0.8000×`）缩放**（4 对独立组合，共 **8,325** 个数据点）：
  1. `C` (`WfGH168_Ⅳ`, 5 min) vs `AL` (`RiGH168_Ⅱ`, 5 min)：`n=2,083`, `min = max = 1.250000000000`, `std = 1.170e-16`
  2. `D` (`WfGH168_Ⅳ`, 30 min) vs `BG` (`PkGH168_Ⅰ`, 30 min)：`n=2,078`, `min = max = 1.250000000000`, `std = 1.154e-16`
  3. `M` (`VbGH168_Ⅰ`, 5 min) vs `AB` (`Pb41GH168_Ⅲ`, 5 min)：`n=2,083`, `min = max = 1.250000000000`, `std = 1.092e-16`
  4. `N` (`VbGH168_Ⅰ`, 30 min) vs `BL` (`KbGH168_Ⅰ`, 30 min)：`n=2,081`, `min = max = 1.250000000000`, `std = 1.134e-16`
- **300 DPI 证据图**：[OUC_PMC12534559_SuppFig7.png](file:///d:/coding/论文审查/reports/cluster_C222_earth_ocean_metallurgy_4univs/evidence/OUC_PMC12534559_SuppFig7.png)

### 2. [CUG] `PMC12460672` — Fan Xia (*Nature Communications*, 2025, `10.1038/s41467-025-62077-2`)
- **文件/工作表**：`41467_2025_62077_MOESM4_ESM.xlsx` → `Fig2D`
- **异常类型**：**XPS 光谱逐位克隆并平移 `−0.10 eV`（未在 2026 勘误中修正）**
  - `col B` (`polyA-5@OS`, BE `411.03 eV` 起) vs `col H` (`polyA-60@OS`, BE `410.93 eV` 起)：**`361/361` 逐位完全相等**（`max|y1−y2| = 0.000000000000`，`355` 个唯一值），且 12 点 SG 平滑列 `J` 与 `P` 亦完全一致。
  - **勘误核查**：2026-02-25 勘误 `10.1038/s41467-026-70024-y`（PMID `41741439`）**仅修正 Fig. 3H** 的顺序与配色，声明 Source Data 不变，**未涉及 Fig. 2D**。
- **300 DPI 证据图**：[CUG_PMC12460672_Fig2D.png](file:///d:/coding/论文审查/reports/cluster_C222_earth_ocean_metallurgy_4univs/evidence/CUG_PMC12460672_Fig2D.png)

### 3. [CSU] `PMC11929921` — Jun Pan (*Nature Communications*, 2025, `10.1038/s41467-025-58193-8`)
- **文件/工作表**：`41467_2025_58193_MOESM5_ESM.xlsx` → `Fig.3`
- **异常类型**：**LSV 极化曲线精确 `0.99×` 缩放（零独立测量噪声）**
  - `Fig.3b col J` (`ac-Ni(OH)2@m-Pt`) vs `Fig.3g col AZ` (`ac-Ni(OH)2@m-Pt-BOL`)：`n=901` 个电位点（1.100–0.200 V vs RHE），`min_ratio=0.98986080`，`max_ratio=0.99011236`，`mean=0.98999939`，`median=0.99000000`，`100.00%` 落在 `round(0.99 × J, 5) ± 1e−5` 内，扩散极限电流段随机噪声纹波完全镜像同步（高电位端微波动呈标准 5 位小数舍入漏斗）。
- **中性归因备注**：两图均标注为同一催化剂（`ac-Ni(OH)2@m-Pt` 与其 BOL 曲线），但存在未声明的精确 `0.99×` 确定性缩放。
- **300 DPI 证据图**：[CSU_PMC11929921_Fig3.png](file:///d:/coding/论文审查/reports/cluster_C222_earth_ocean_metallurgy_4univs/evidence/CSU_PMC11929921_Fig3.png)

## 三、L2 待复核项（暂不计入 L1）

1. **[OUC] `PMC13745502`** — Yun Li (*Communications Biology*, 2026, `10.1038/s42003-026-10720-z`)：`Supplementary Table 6!E15`（`Chr17_16489508`, `MAF`）含活体公式 `=E14*1.1211`（`0.278×1.1211=0.3116658`）。核查发现第 10–15 行 `PVE/(2·MAF·(1−MAF))` 恒等于 `0.5025`，可能为反推或模板缩放，保守定级 **L2**。
2. **[USTB] `PMC13655180`** — Lijie Qiao (*Nature Communications*, 2026, `10.1038/s41467-026-77328-z`)：`Supplementary Fig. 5c` 与 `5d` 含 `146/146` 逐位完全相同的 `Distance` 与 `Atomic signal intensity`；待核查 SI PDF 图注以区分不同区域误贴与同源线扫重复展示，保守定级 **L2**。
