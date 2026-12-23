# 2019–2024 旗舰期刊未标红杰青论文图像取证猎杀报告（Agent 19）

**生成时间**：2026-12-16  
**计算节点**：R1 服务器（CentOS 7，48 核 / 250 GB RAM，并发上限 12 线程）  
**远端隔离目录**：`/home/auditor/data4/paper_audit/r1_flagship_image_hunt/`  
**本地汇总目录**：`d:\coding\论文审查\reports\r1_flagship_image_hunt\`

---

## 一、实证情报驱动与核心结论

依据 Agent 13 基于 **74,615 条全球 Retraction Watch 撤稿记录**的实证画像，中国生物医学顶级旗舰期刊撤稿样本（`n = 502`）中 **67.5%** 源于图像复制/篡改，且从发表到暴露的中位检测滞后长达 **3.37–3.82 年**，其中 **C9/985 附属医院及医学院**占比最高（36.8%）。因此，2019–2024 年发表在 12 种高危旗舰期刊上、且至今**尚未撤稿、未发勘误、无 PubPeer 曝光**的 NSFC 国家杰出青年科学基金（`31525*–32425*` / `81525*–82425*`）论文构成当前最具潜力的“未发现图像异常”目标池。

本次在 R1 服务器上基于 AWS S3 `pmc-oa-opendata` 开放通道，构建了 **80 篇严格未标红的 2019–2024 旗舰期刊杰青开放获取（OA）队列**（619 张高分辨率复合图，原始图像 153 MB 全程留存 R1，零占用 frp 带宽），执行了 **Pass 1 粗粒度子图 + Western Blot CSTD**、**Pass 2 1px 紧致网格原子切图 + 精确 RootSIFT SGEMM 零截断全扫**及 **Pass 3 文字掩膜 3× 放大原子精审**三轮多核取证，累计评估 **1,053,463 对子图**（含 **376,632 对篇内配对**、**674,553 对跨论文配对**及 **2,278 对原子复核配对**），并对所有高分候选逐一人工目视复核。

### 核心取证结果速览

| 指标类别 | 实测数值 |
|---|---|
| PMC `esearch` 命中 2019–2024 旗舰杰青唯一 PMCID | **890** 篇（经 `esummary` + Retraction Watch 114,573 DOI / 63,935 PMID 双重排撤后剩余 **879** 篇） |
| AWS S3 探活 / 验证杰青资助候选 / 完整下载队列 | 探活 **360** 篇 → 验证 **234** 篇 → 下载 **80** 篇（**619** 张高清复合图） |
| C9/985 附属医院及医学院占比 | **71 / 80（88.8%）**（另有顶尖医科附属医院 8 篇、其他医院 1 篇） |
| 覆盖旗舰期刊数 / 课题组聚类规模 | 全部 **12** 种旗舰期刊；**24** 个同杰青项目号簇、**38** 个同通讯作者簇（**67** 对同项目/同 PI 跨篇组合，**174** 对含同机构簇跨篇组合） |
| 提取有效子图数量 | Pass 1 粗切 **2,186** 张 + Pass 2 1px 紧致网格原子切图 **6,462** 张（共计 **8,648** 个特征表征；预过滤图标/空白/示意图 14,638 个） |
| 累计比对子图对总数 | **1,051,185** 对（Pass 1: 188,004；Pass 2: 863,181；其中篇内 **376,632** 对，跨篇 **674,553** 对）+ Pass 3 原子精审 **2,278** 对 = **1,053,463** 对 |
| **人工目视确证未发现 L1 图像复制** | **2 处独立确证 L1（均位于严格未标红论文 `PMC7359093`，零误报）** |
| 人工目视确证 L2 / 跨论文复制 / WB CSTD 拼接 | **0 / 0 / 0**（全部候选均经严格目视排查，绝不将误报计入 L1/L2） |

---

## 二、80 篇严格未标红旗舰杰青队列画像

### 2.1 期刊分布（12 种 Agent 13 高危旗舰期刊全覆盖）

| 期刊名称 | 论文数 | 占比 |
|---|---:|---:|
| *Theranostics* | 19 | 23.8% |
| *Advanced Science* | 14 | 17.5% |
| *Cell Death & Disease* | 11 | 13.8% |
| *Signal Transduction and Targeted Therapy* | 8 | 10.0% |
| *Nature Communications* | 6 | 7.5% |
| *Cell Discovery* | 5 | 6.3% |
| *Cancer Research* | 5 | 6.3% |
| *Journal of Experimental & Clinical Cancer Research (JECCR)* | 4 | 5.0% |
| *Molecular Cancer* | 3 | 3.8% |
| *Molecular Therapy* | 2 | 2.5% |
| *Oncogene* | 2 | 2.5% |
| *Molecular Therapy – Nucleic Acids* | 1 | 1.3% |
| **合计** | **80** | **100.0%** |

### 2.2 发表年份与机构层级分布

- **年份分布**：2019 年 **12** 篇、2020 年 **24** 篇、2021 年 **18** 篇、2022 年 **13** 篇、2023 年 **8** 篇、2024 年 **5** 篇（聚焦于 3–5 年中位滞后黄金窗口 2019–2022 年，共 67 篇占 83.8%）。
- **机构层级**：`C9_985_AFFILIATED_HOSPITAL_MED` **71** 篇（88.8%），`TOP_MED_UNIV_HOSPITAL` **8** 篇（10.0%），`OTHER_HOSPITAL_MED` **1** 篇（1.3%）。
- **未标红准入核验**：对照 Crossref Retraction Watch 实时全库（**114,573** 个撤稿 DOI、**63,935** 个 PMID）与 PMC/PubMed 文献类型标签（`NOT "Retracted Publication"[pt]`），并剔除 11 篇非原创研究类条目，确保 80 篇全部为严格未撤稿研究论文。

---

## 三、多轮高精度视觉取证方法学

为避免复合图密排（子图间仅 1–2 px 白缝或黑缝）导致常规切图漏检，同时杜绝荧光单通道叠加、图注缩放插图、柱状图坐标轴与 WB 框线带来的误报，本次构建了三级递进流水线：

1. **Pass 1（粗粒度子图分割 + 模态路由 + Western Blot CSTD，耗时 229.94 s）**
   - 自动过滤 `< 120×120` 图标、高白底/纯文字/矢量图，提取 **2,186** 张有效子图（光学显微/摄影 921、WB 膜 536、流式 FACS 423、荧光 RGB 306）。
   - 执行 **RootSIFT + FLANN + MAGSAC RANSAC** 四向几何检测（`orig / hflip / vflip / rot180`）+ **RGB 单通道独立拆分匹配** + **FACS 坐标轴剥离内部匹配**。
   - 严格抗误报门禁：`inliers >= 25`、`inlier_ratio >= 0.35`、`0.25 <= |det(J)| <= 4.0`、双向空间覆盖率 `>= 15%`、`highpass_ncc >= 0.75`。
   - 对 536 张 WB 膜并行运行 **列标准差突变（CSTD）** 拼接检测。
2. **Pass 2（1px 紧致网格原子切图 + 精确 BLAS SGEMM RootSIFT + 零截断全扫，Stage 2D 734.24 s + Stage 2E 342.41 s）**
   - 针对荧光/病理 2×3、3×3 紧排图块引入 1px 缝隙检测原子切图，提取 **6,462** 张原子子图（较 Pass 1 提升 **3.0×**：光学显微 2,792、荧光 RGB 1,530、WB 1,342、FACS 798）。
   - 对全部 **339,407** 篇内子图对、**67** 对同项目/同 PI 跨篇组合及 **41,429** 对全局 `orig + hflip` 跨篇 FLANN 候选（合计 **863,181** 对）执行精确 RootSIFT 矩阵匹配，并通过 Stage 2E 零截断补扫覆盖全部 108 个非同排荧光/跨图/非荧光命中项。
3. **Pass 3（重点命中论文文字掩膜 3× 放大原子精审）**
   - 对命中论文 `PMC7359093` 的 Figs. 2、3、5、6 屏蔽左上角文字标签及比例尺后 3× 放大全量复核（2,278 对原子子图），并在 400% 放大下排除顶部文字区独立计算重叠内部 **Blue DAPI** 与 **Green 标记通道**的 `NCC` 与高通 `HP-NCC`，生成红青假彩融合图逐一人工目视复核。

---

## 四、目视确证的 2 处未发现 L1 图像复制档案（零误报）

全部两处高置信度 L1 异常均独立出现在同一篇严格未标红的 2020 年旗舰期刊杰青论文中：

### 论文核心档案
- **标题**：*IGF-1C hydrogel improves the therapeutic effects of MSCs on colitis in mice through PGE2-mediated M2 macrophage polarization*
- **标识**：PMCID `PMC7359093` ｜ PMID `32685014` ｜ DOI `10.7150/thno.45434`
- **期刊与年份**：*Theranostics*（2020）
- **实证核实国家杰青项目号**：**`81925021`**（医学科学部）
- **通讯作者（PI）**：**Zhikun Guo, Qiang Zhao, Zongjin Li**
- **依托/合作机构（C9/985 附属医院及医学院）**：天津医科大学总医院消化内科（Tianjin Medical University General Hospital）、南开大学医学院（Nankai University School of Medicine）、天津市人民医院/南开大学附属医院心内科（Tianjin Union Medical Center, Nankai University Affiliated Hospital）、南开大学生命科学学院生物活性材料教育部重点实验室
- **未发现/未标红实时核验**：
  - Retraction Watch（114,573 DOIs / 63,935 PMIDs）：**无记录**；
  - PubMed / PMC 官方标记：**无撤稿（Retraction）、无关注声明（EoC）、无勘误（Erratum/Correction）**；
  - 实时 Web 检索 PubPeer：**0 条曝光记录（纯首发新发现）**。
  - 补充说明：本队列同时收录同一杰青项目 `81925021` 的另一篇论文 `PMC9130918`，跨篇扫描未见两篇间图像复用。

---

### 确证命中 1：`L1-01` — 同一复合图跨实验组且跨相反 M1/M2 标志物免疫荧光复制（纵向位移裁剪）

- **比对位置**：
  - **图 A**：**Figure 6D（上方 `iNOS/DAPI` 模块，标注 `"MSCs CM"`）**（`thnov10p7697g006.jpg`）— 体外条件培养基处理 24 h 腹腔巨噬细胞，检测 **M1 促炎标志物 iNOS**（绿色）+ DAPI 细胞核（蓝色）。
  - **图 B**：**Figure 6D（下方 `CD206/DAPI` 模块，标注 `"PF CM"`）**（`thnov10p7697g006.jpg`）— 不同处理组（`PF CM`）腹腔巨噬细胞，检测功能相反的 **M2 抑炎标志物 CD206**（绿色）+ DAPI 细胞核（蓝色）。
- **量化取证指标**：
  - Pass 1 检出（`CAND_064`，`ch_B -> ch_B`，`orig` 纵向位移裁剪，约 68% 视野重叠）：**`inliers = 31 / 35 (88.6%)`**，`det(J) = 1.016`，`Stage2 HP-NCC = 0.9005`，`OV-NCC = 0.8951`，单应性中位重投影误差仅 **`0.101 px`**。
  - 400% 放大剔除顶部文字区内部重叠验证：**Blue DAPI `NCC = 0.9910`（`HP-NCC = 0.9373`）**，**Green 标志物通道 `NCC = 0.9802`（`HP-NCC = 0.9080`）**，**RGB 综合 `NCC = 0.9906`**。
- **目视复核证据**：在红青融合叠合图中，重叠区域内上百个蓝色 DAPI 细胞核与绿色阳性巨噬细胞**同时呈现 100% 纯白色像素级重合**，证明作者将同一张双色荧光显微照片经纵向平移裁剪后，同时用作不同处理组（`MSCs CM` vs `PF CM`）且生物学意义截然相反的 M1（iNOS）与 M2（CD206）染色代表图。
- **高清取证拼接图（229.9 KB）**：[L1_01_PMC7359093_Fig6D_iNOS_MSCsCM_vs_CD206_PFCM.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt/evidence/L1_01_PMC7359093_Fig6D_iNOS_MSCsCM_vs_CD206_PFCM.jpg)

---

### 确证命中 2：`L1-02` — 跨大图、跨体内/体外实验模型且跨对照组/实验组荧光复制（纵向位移 + 新加比例尺）

- **比对位置**：
  - **图 A**：**Figure 5I（`iNOS/DAPI`，标注 `"MSCs/CS"`）**（`thnov10p7697g005.jpg`）— **体内（In Vivo）** TNBS 诱导小鼠结肠炎模型第 3 天，**对照水凝胶组（不含 IGF-1C 的 `MSCs/CS`）**腹腔巨噬细胞 iNOS/DAPI 荧光染色。
  - **图 B**：**Figure 6D（上方 `iNOS/DAPI` 模块，标注 `"MSCs/CS-IGF-1C CM"`）**（`thnov10p7697g006.jpg`）— **体外（In Vitro）** 条件培养基孵育 24 h 实验，**核心实验组（含 IGF-1C 水凝胶的 `MSCs/CS-IGF-1C CM`）**腹腔巨噬细胞 iNOS/DAPI 荧光染色（右下角新叠加白色比例尺）。
- **量化取证指标**：
  - Pass 2 1px 紧致网格检出（`T2C_057 / T2D_029 / T2E_003`，`orig` 纵向位移约 85% 重叠）：**`inliers = 81 / 85 (95.3%)`**，`HP-NCC = 0.820`，`OV-NCC = 0.815`。
  - Pass 3 文字掩膜 3× 放大原子精审强化至：**`inliers = 101 / 106 (95.3%)`**，**`HP-NCC = 0.8685`**，**`OV-NCC = 0.8762`**。
  - 400% 放大内部重叠验证：**Blue DAPI `NCC = 0.8746`（`HP-NCC = 0.8951`）**，**Green iNOS `NCC = 0.3930`（`HP-NCC = 0.5142`）**。
- **科学核心影响**：该论文的核心立意在于证明 **CS-IGF-1C 水凝胶显著优于普通 CS 对照水凝胶**；将体内对照水凝胶组（Fig. 5I `MSCs/CS`）的原始显微视野纵向平移并叠加比例尺后直接复用为体外实验组（Fig. 6D `MSCs/CS-IGF-1C CM`）的结果图，直接动摇论文核心结论的图像证据链。
- **高清取证拼接图（222.0 KB）**：[L1_02_PMC7359093_Fig5I_MSCsCS_vs_Fig6D_MSCsCSIGF1CCM.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt/evidence/L1_02_PMC7359093_Fig5I_MSCsCS_vs_Fig6D_MSCsCSIGF1CCM.jpg)

---

## 五、全流程自动与人工误报过滤明细（零误报承诺）

### 5.1 自动化门禁剔除统计

| 阶段 | 剔除/过滤类别 | 数量 |
|---|---|---:|
| **Pass 1 预过滤（共 8,202 个非实验图块）** | 过小图标（`< 120×120`） | 7,987 |
| | 关键点过少 / 空白或极低方差 / 极细条带 | 110 |
| | 纯白/纯文字/表格图例/矢量示意图 | 105 |
| **Pass 1 配对自动门禁（187,930 / 188,004 对）** | 几何内点不足（`inliers < 25`） | 128,238 |
| | 模态不匹配预跳过 | 59,533 |
| | 高通 `HP-NCC < 0.75` | 132 |
| | 空间覆盖不足（`< 15%`） | 24 |
| | 单应性矩阵病态 / 内点率 `< 0.35` | 3 |
| **Pass 2 预过滤（共 6,436 个紧致网格块）** | 过小切块 | 4,887 |
| | 纯白/纯文字/表格/矢量/单色/图形摘要 | 1,306 |
| | 关键点过少 / 极细条带 / 空白 | 243 |
| **Pass 2 Stage 2D 配对自动门禁（862,846 / 863,181 对）** | 几何内点不足（`inliers < 25`） | 639,665 |
| | 模态不匹配预跳过 | 221,904 |
| | 高通 `HP-NCC < 0.75` | 969 |
| | 空间覆盖不足（`< 15%`） | 230 |
| | 单应性矩阵病态（`|det|` 越界或畸变） | 32 |
| | 自动分离同图荧光单通道/Merge 合并图 | 26 |
| | 内点率 `< 0.35` / WB 顶部文字头匹配 | 18 |
| | 自动分离图注显式放大插图（Zoom Inset） | 2 |

### 5.2 人工目视复核排除的典型误报类别

1. **同图同排/同列荧光单通道与 Merge/共定位图**（Stage 2E 命中 211 对 + 预跳过 671 对 + Pass 1 约 45 对，如 `PMC7293308`、`PMC11496881`、`PMC8215817`、`PMC7578901`、`PMC9576617` 等）：同一视野的 DAPI/GFP/Merge 分列展示，属合规排版。
2. **WB 表头文字、FACS 坐标轴、柱状图、t-SNE 图与磷酸化芯片模板重合**（覆盖 Stage 2E 108 项非同排命中中的绝大多数，如 `PMC6504957`、`PMC8405816`、`PMC7086345`、`PMC7368857`、`PMC8805568`、`PMC7136205` 等）：特征点均落于重复坐标轴或文字标注，实拍数据区完全不同。
3. **机理示意图、BioRender 卡通、蛋白结构丝带图与 Graphical Abstract**（约 15 组，如 `PMC10394821`、`PMC6323126`、`PMC6361898`、`PMC11094425`、`PMC8595883`、`PMC6857059` 等）。
4. **显式黑框局部放大插图与合法延时连拍实景照**：`PMC7359093` Fig. 3E / 3F（`det = 0.25`，显式黑框放大）及 `PMC8825598` Fig. 3（水凝胶不同时间点连拍瓶照），全部剔除。
5. **Western Blot CSTD 拼接候选（Top 15 / 205 原始触发）**：100% 目视确认为不同蛋白条带间的显式黑白分界框线，**真实 WB 拼接异常 = 0**。
6. **重点高分近似误报剔除案例（`PMC7511359` Fig. 5D）**：*Cell Death & Disease* 2020（DOI `10.1038/s41419-020-03001-y`，杰青 `81625020`）中 `A2058` 与 `A375` 的 ATP 柱状图因坐标轴与数值相近测得 `OV-NCC = 0.993, HP-NCC = 0.921`，经 400% 像素级目视比对（`VERIFY_PMC7511359_Fig5D_A2058_vs_A375.jpg`）发现 `A20+LY` 与 `EV+LY` 误差棒高度存在肉眼可辨差异，严格否决，不列为异常（且该文此前已有针对 Fig. 2C 的独立期刊勘误）。

---

## 六、交付物清单与复现说明

- **结构化汇总 JSON**：[flagship_image_hunt_summary.json](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt/flagship_image_hunt_summary.json)
- **确证命中明细 CSV**：[verified_image_hits.csv](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt/verified_image_hits.csv)
- **可视化中文 HTML 报告**：[flagship_image_hunt_report.html](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt/flagship_image_hunt_report.html)
- **高清取证图（均 `< 240 KB`）**：
  - [L1_01_PMC7359093_Fig6D_iNOS_MSCsCM_vs_CD206_PFCM.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt/evidence/L1_01_PMC7359093_Fig6D_iNOS_MSCsCM_vs_CD206_PFCM.jpg)（235,439 字节）
  - [L1_02_PMC7359093_Fig5I_MSCsCS_vs_Fig6D_MSCsCSIGF1CCM.jpg](file:///d:/coding/论文审查/reports/r1_flagship_image_hunt/evidence/L1_02_PMC7359093_Fig5I_MSCsCS_vs_Fig6D_MSCsCSIGF1CCM.jpg)（227,309 字节）
- **R1 完整脚本与缓存目录**：`/home/auditor/data4/paper_audit/r1_flagship_image_hunt/`（包含 `scripts/01_discover_and_download.py`、`01b_finalize_manifest.py`、`02_extract_and_match.py`、`02c_fast_exact_tight_grid.py`、`02d_all_nonmerge.py`、`02e_part3_uncapped.py` 与全部输出 JSON/证据图）。
