# 跨模态高危序列-L1 课题组 + 周丽丽 48.9 MB 原始胶图 PDF + 秦成峰 Ring-1 全分辨率图像（CV）深度取证审计报告

- **生成时间（UTC）**：`2026-12-15T19:14:24Z`
- **审计算力节点**：R2 104 核服务器（24 核全分辨率 RootSIFT + FLANN + RANSAC [Orig/HFlip/VFlip/Rot180] + RGB 荧光三通道拆分；零原始图像经 frp 回传，仅同步 2 张 `< 200 KB` 实锤拼图与轻量报告）
- **审计覆盖**：**9 个核心审计单元**（P0 周丽丽 `PMC11842857` 48.9 MB Photoshop CS6 原始胶图 PDF + P0 秦成峰 Ring-1 扩充 20 篇 + P1 7 个已实锤序列-L1 Excel 课题组），总计拉取 `121` 篇未撤稿 OA 论文（经严格 XML 通讯/单位去重剔除 `3` 篇同名异人论文后，**目标课题组实证分母为 `118` 篇未撤稿 OA 论文**）、**`5,351` 张去模板全分辨率图像**、筛查 **`1,225,523` 个图像对**（跨论文 `1,119,279` + 论文内 `106,244`）、Stage-2 几何 RANSAC 精检 **`12,600` 对**；外加 `MOESM5_ESM.pdf` 全部 **`97` 张红框未裁剪胶条（`4,656` 对 D4 变换比对）**。
- **零假阳性与零同名误伤承诺**：全部 **`196 / 196`（100%）** 存活 CV 候选均已完成多模态视觉逐图复核（辅以原始整图、PDF 整页渲染及官方 `MOESM1` 原始胶图扫描件），**绝不将同名异人论文的实锤误归咎于目标 PI**，并如实报告全部清白课题组！

---

## 一、核心审计结论与诚实分母总览

| 审计维度 / 对象 | 严格去重后分母 | 人工/多模态复核 | 实锤发现（0% 假阳性） | 诚实清白结论 |
| :--- | :--- | :--- | :--- | :--- |
| **P0 专项：周丽丽（`82225010`，南方医院）`PMC11842857` 48.9 MB Photoshop 胶图 PDF + 主附图** | `MOESM5_ESM.pdf` 8 页 **97 张红框原始膜**（4,656 对 D4 比对）+ 主/附图 96 张子图（2,093 对） | 全部 8 页整页视觉审查 + Top 候选逐膜核验 + 733 个 PDF XObject 底层流解剖 | **1 例 L2 实锤（`CM-BLOT-02`）**：`MOESM5` 第 5 页将亲笔手写 **`tubulin`** 的蓝色胶片（正文 Fig. 7P 标注 `α-tubulin 60 kDa`）错标为 **`GAPDH` 并错误套印 `25–50 kDa` 分子量阶梯**；**胶条复用为 `0` 例**；733 个 XObject 证实系 Photoshop CS6 `7 Tr` 矢量文字裁剪导出机制（良性，非贴图造假） | 胶条复用 **CLEAN**；存在明确 **L2 原始膜蛋白名/分子量错标** |
| **P0 Ring-1：秦成峰（`81925025`，军事医学研究院）扩充队列（零重叠 `pi_02`）** | **20 篇**未撤稿 OA 新论文 / 548 净图 / 86,838 图像对 | **13 / 13（100%）** 存活候选逐图复核 | **0 例**图像复用 | **Ring-1 扩充队列 20/20 篇 CV CLEAN**（此前 L1 实锤独立定位于 `pi_02` 的 `PMC9053567`） |
| **P1 七大序列-L1 Excel 课题组**（江鹏、张智、缪小平/田剑波、郑磊、胡新央、林爱福/周天华、陈帅/甘振继） | 经 XML 严格去重后 **97 篇目标论文** / 4,707 净图 / 1,136,592 图像对（含 505 张荧光三通道拆分） | **183 / 183（100%）** 存活候选全量视觉复核（含 6 项跨论文候选与全部 WB/IF/肌肉切片候选） | **目标课题组本体图像复用：`0` 例**；另在检索过程意外捕获 **1 例独立 L1 实锤（`CM-IMG-01`）**，经严格 XML 溯源证实属**浙大邵逸夫医院同名异人课题组**（`PMC13139036`《Oncogene》2026，金洪传*/蒋志农*，**非**浙二心内科胡新央 `82225004`），已严格隔离单列！ | **全部 7 个目标序列-L1 课题组（97 篇目标论文）CV 图像复用严格 CLEAN** |

> **重要方法学洞察（跨模态解耦现象）**：在 7 个此前已实锤高比例 Excel 源数据异常（20%–87.5%）的课题组中，对其 97 篇未撤稿 OA 论文实施 113.6 万图像对全分辨率 CV 深度复查后，**目标课题组本体检出 0 例跨论文或论文内图像复制**（且周丽丽 `PMC11842857` 97 张未裁剪胶膜同样为 0 复用）。这说明表格源数据篡改/错贴与图像视觉复制在部分实验室之间存在显著的模态分化——**多模态交叉审计既能发现双模态叠加案例（如李明洲 2021+2026 两篇《Nat Commun》），也能以诚实阴性分母防止跨模态臆测！**

---

## 二、实锤取证档案（严格区分目标 PI 与意外捕获的同名异人案例）

### 案例 1 [CM-IMG-01 | L1 实锤 — 意外捕获之浙大邵逸夫医院同名异人案（非胡新央 82225004）]

- **严格去重归属声明**：该文第二作者 `Xinyang Hu` 隶属**浙江大学医学院附属邵逸夫医院病理科 / 肿瘤生物学实验室**（通讯作者：**Hongchuan Jin* `jinhc@zju.edu.cn`、Zhinong Jiang* `jiangzn@zju.edu.cn`**），研究方向为乳腺癌病理，**与本次目标 PI 浙大二院心内科胡新央教授（杰青 `82225004`）系同名异人**。本报告严格隔离记录，绝不张冠李戴！
- **涉事论文**：Hui Chen, Xinyang Hu, ..., Hongchuan Jin*, Zhinong Jiang*, *PIAS4 inhibition induces cell cycle arrest and exhibits a synergistic effect in combination with CDK4/6 inhibitor in breast cancer treatment.*, ***Oncogene*** (2026) | `PMC13139036` | DOI: [10.1038/s41388-026-03753-5](https://doi.org/10.1038/s41388-026-03753-5)（**未撤稿**）
- **精确位置**：**Fig. 7H（`MCF7` 细胞系）** vs **Fig. 7I（`BT-474` 细胞系）**——全部 **6 条 Co-IP / Input Western Blot 胶条**（`IP: CCND1, Flag`；`Input: p807/811-RB1, PIAS4, CCND1, β-ACTIN`）在两个不同乳腺癌细胞系之间整组完全复制！
- **算法与官方原始胶图（`MOESM1_ESM.docx`）双重实锤**：
  1. **RootSIFT + 去除文字的纯胶条像素校验**：`142` 个几何内点（内点率 **93.4%**），`HP-NCC = 0.898`，`det = 1.000`；仅截取 6 条胶条像素区（零文字标签）计算得 **`Raw-NCC = 0.94836`，`HP-NCC = 0.87272`**。
  2. **官方原始胶图扫描件直接反证**：下载并解析 Nature 官网附件 [`41388_2026_3753_MOESM1_ESM.docx`](https://static-content.springer.com/esm/art%3A10.1038%2Fs41388-026-03753-5/MediaObjects/41388_2026_3753_MOESM1_ESM.docx)（`Original Western Blot Scans`, `image4.jpeg`）证实：`MCF7`（Fig. 7H，左半 1–4 泳道）与 `BT-474`（Fig. 7I，右半 5–8 泳道）本跑在同一张 8 泳道膜的两半，右半 `BT-474` 具有明显不同的条带特征（如浅灰背景 `IP CCND1`、清晰锐利的 `PIAS4` 双带、完全不同的 `Input CCND1` 强弱分布）；但作者在发表正文 Fig. 7I（`BT-474`）时却错误地将左半 `MCF7` 的全部 6 条胶条原样重复粘贴，并配以另一套不同 p 值的柱状图（`p=0.008/0.013` vs `p=0.006/0.018`）。
  3. *零假阳性附注*：同步复核了同附件 `image7.jpeg`（`Fig. S6E MCF7` vs `Fig. S6F BT-474`），其高频相关性 `HP-NCC=0.653` 且泳道强弱及 Marker 渗色不同，确认系同一 9 泳道设计下的两张独立生物膜，予以严谨排除。

![CM-IMG-01: Incidental ZJU SRRSH Oncogene 2026 PMC13139036 Fig. 7H vs Fig. 7I](evidence/incidental_ZJU_SRRSH_PMC13139036_Fig7H_MCF7_vs_Fig7I_BT474.jpg)

---

### 案例 2 [CM-BLOT-02 | L2 实锤 — P0 专项：周丽丽（`82225010`，南方医科大学南方医院）`PMC11842857` 原始胶图蛋白名与分子量阶梯错标]

- **涉事论文**：***Cell Death & Disease*** (2025) | `PMC11842857` | PMID: `39979265` | DOI: [10.1038/s41419-025-07438-x](https://doi.org/10.1038/s41419-025-07438-x)（**未撤稿**；此前已实锤 2 项 L1：21.8 个月未公开 `MTBLS10954` + 人类细胞错用大鼠 `Cd44` 引物）
- **P0 专项 48.9 MB `41419_2025_7438_MOESM5_ESM.pdf` 深度解剖结果**：
  1. **实锤 L2 错标**：正文 **Fig. 7P** 底部内参明确标注为 **`α-tubulin`（`60 kDa`）**，且 `MOESM5_ESM.pdf` 第 5 页底部对应的蓝色 X 光原片左上角亦由实验人员亲笔黑色油性笔写明 **`tubulin`**；然而作者在拼装原始胶图 PDF 时，将该膜左侧蛋白名称错打为 **`GAPDH`**，并错误套印了 **`50-, 40-, 35-, 30-, 25- kDa`** 分子量刻度（将本应位于 ~55 kDa 的 tubulin 条带错误标注在 ~36 kDa 位置）。
  2. **原始膜复用与 Photoshop 结构诚实结论**：全自动提取全部 8 页共 **97 张红框未裁剪膜** 并执行 **4,656 对全量 D4 变换（Orig/HFlip/VFlip/Rot180）比对**，结合肉眼逐对复核，确认 **0 例胶条复用**；正文 `Fig. 1–10` 及附图 `S1–S2`（96 张子图，2,093 对）亦为 **0 例图像复用**。此外，文件内 733 个全页 CMYK XObject 经 PDF 内容流底层解剖确认为 Adobe Photoshop CS6 导出矢量文字层时自动生成的 `7 Tr`（文字裁剪路径）渲染分片，属软件常规导出特征而非人工贴图拼缝。

![CM-BLOT-02: Lili Zhou PMC11842857 Fig. 7P alpha-tubulin vs MOESM5 p.5 GAPDH mislabel](evidence/lab_00_lili_zhou_PMC11842857_Fig7P_tubulin_vs_MOESM5_GAPDH.jpg)

---

## 三、全部 9 个审计单元分母与 CV 统计总表（严格去重、透明披露 CLEAN）

| 单元 ID | 课题组 / PI | 杰青编号 | 单位 | 去重后目标论文数 (剔除同名) | 净图数 | CV 筛查图像对 | RANSAC 精检 | 视觉复核候选 | 目标组实锤 | 意外同名实锤 | 最终 CV 结论 |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `lab_00_lili_zhou_pmc11842857` | Lili Zhou (周丽丽) | `82225010` | Nanfang Hospital, Southern Medical University | **1** (0) | 96 | 2,093 | 600 | 0 | L1:0 / L2:1 | 0 | **VERIFIED_L2_BLOT_MISLABEL (CV_MAIN_CLEAN)** |
| `lab_01_chengfeng_qin_ring1` | Cheng-Feng Qin (秦成峰 — Ring 1 Excl. pi_02) | `81925025` | AMMS / CAMS (Beijing) | **20** (0) | 548 | 86,838 | 1,500 | 13 | L1:0 / L2:0 | 0 | **CLEAN** |
| `lab_02_peng_jiang` | Peng Jiang (江鹏) | `82125030` | School of Life Sciences, Tsinghua University | **11** (1) | 513 | 94,504 | 1,500 | 15 | L1:0 / L2:0 | 0 | **CLEAN** |
| `lab_03_zhi_zhang` | Zhi Zhang (张智) | `32025017` | University of Science and Technology of China (USTC) | **14** (0) | 667 | 152,723 | 1,500 | 29 | L1:0 / L2:0 | 0 | **CLEAN** |
| `lab_04_miao_tian` | Xiaoping Miao / Jianbo Tian (缪小平 / 田剑波) | `81925032` | Wuhan University SPH / Tongji Medical College HUST | **14** (0) | 575 | 95,824 | 1,500 | 26 | L1:0 / L2:0 | 0 | **CLEAN** |
| `lab_05_lei_zheng` | Lei Zheng (郑磊) | `82025024` | Nanfang Hospital, Southern Medical University | **16** (0) | 833 | 245,474 | 1,500 | 56 | L1:0 / L2:0 | 0 | **CLEAN** |
| `lab_06_xinyang_hu` | Xinyang Hu (胡新央) | `82225004` | Department of Cardiology, 2nd Affiliated Hospital, Zhejiang University | **14** (2) | 730 | 191,381 | 1,500 | 10 | L1:0 / L2:0 | L1:1 | **CLEAN (Target Lab CLEAN; +1 Incidental ZJU Homonym L1 Logged Separately)** |
| `lab_07_lin_zhou` | Aifu Lin / Tianhua Zhou (林爱福 / 周天华) | `32225014` | College of Life Sciences, Zhejiang University | **13** (0) | 649 | 148,888 | 1,500 | 21 | L1:0 / L2:0 | 0 | **CLEAN** |
| `lab_08_chen_gan` | Shuai Chen / Zhenji Gan (陈帅 / 甘振继) | `32025019 / 32425019` | Model Animal Research Center (MARC), Nanjing University | **15** (0) | 740 | 207,798 | 1,500 | 26 | L1:0 / L2:0 | 0 | **CLEAN** |

- **总计（9 个审计单元）**：原始拉取 `121` 篇 -> 严格 XML 去重剔除 `3` 篇同名异人论文 -> **目标课题组实证分母 `118` 篇**；共提取 `5,351` 张全分辨率净图（索引 `4,428` 张非白底图，其中 `552` 张荧光图执行 RGB 三通道独立检索），筛查 **`1,225,523`** 图像对（跨论文 `1,119,279` + 论文内 `106,244`），Stage-2 RANSAC 精检 **`12,600`** 对，**`196/196`（100%）** 存活候选完成视觉复核；外加周丽丽 `MOESM5_ESM.pdf` `97` 张原始膜 / `4,656` 对胶条核验。

---

## 四、零假阳性防线：典型良性剔除审计日志

| 良性类别 | 核验依据与典型剔除记录 | 处置 |
| :--- | :--- | :---: |
| Lili Zhou P0 MOESM5_ESM.pdf (733 PDF XObjects & 97 Uncropped Blots) | 733 full-page CMYK XObjects proven benign Adobe Photoshop CS6 '7 Tr' vector-text clipping export artifact (NOT pasted gel layers); all-vs-all 97-blot sweep (4,656 pairs, Orig/HFlip/VFlip/Rot180) visually verified 0 duplicated strips; Main+Supp Fig1..10 & S1/S2 sweep (96 figs, 2,093 pairs) -> 0 duplicated images. | `VERIFIED_BENIGN (except L2 Fig. 7P GAPDH/tubulin mislabeling)` |
| Cross-Paper Grid/Header Matches (lab_08 Shuai Chen / Zhenji Gan) | 6 cross-paper hits between 2025 Nat Commun PMC12528421 (AS160-imKO) & PMC12627490 (TBC1D1-imKO): full-res inspection proved completely distinct myofibers & cells across all channels (matched strictly on shared black grid lines & DAPI/PAX7/MYOD1/EdU/Merge headers). | `REJECTED_BENIGN` |
| Intra-Paper Distinct WB / IF / Muscle Histology Matched on Shared Templates | lab_08 PMC13671750 Fig. 5i (HeLa) vs 5k (HEK-293T) DHHC13/Calnexin (distinct blots on PDF p.10); lab_08 PMC12627490 Fig. 2g/k & 6j/n (distinct TA muscle cross-sections); lab_08 PMC12774766 Fig. 5B vs 5F (distinct Apo B-48 vs FGF21 blots); lab_05 PMC13650138 Fig. S14 C vs F (distinct BMDM fields on PDF p.15); lab_03 PMC12868878 aPir cannula & PMC12976502 Hoechst/DAPI (distinct brain/cell fields). | `REJECTED_BENIGN` |
| Graphical Abstracts, Schematics, Split-Channel vs Merge, Bar/ROC/GWAS Plots | lab_01 PMC10754076 s3_04 (180x180 graphical abstract thumbnail of Fig. 1C); lab_01 EC50 & FACS panels; lab_03 fiber photometry cartoons & split-channel IF; lab_04 26/26 GWAS/ROC/KM/Manhattan plots; lab_05 confusion matrices/ROC/heatmaps; lab_07 C9ORF50 IF grids & bar charts. | `REJECTED_BENIGN` |
| PMC13139036 Fig. S6E vs S6F Secondary Check | Checked MOESM1 image7.jpeg (Fig. S6E MCF7 vs S6F BT-474): HP-NCC=0.653 and distinct band intensities/ladder bleeds confirmed two genuinely separate biological membranes sharing the same 9-lane layout (rejected benign; ONLY Fig. 7H == Fig. 7I is L1!). | `REJECTED_BENIGN` |
