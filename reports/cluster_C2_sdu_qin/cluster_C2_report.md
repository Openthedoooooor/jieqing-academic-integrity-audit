# 集群扩线取证审计报告（Team C2）：山东大学生殖医学研究中心（秦莹莹 / 陈子江课题组及三环基线）

- **报告生成时间 (UTC)**：2026-12-15T17:18:45Z
- **执行节点与隔离目录**：R2 服务器 `/home/auditor/10T3/paper_audit/cluster_C2_sdu_qin/`（只读复用 `retraction_watch.sqlite` 与 R2 既有虚拟环境）
- **已核实 L1 种子触发案 (`SD-L1-01`)**：*Nature Aging* (2025-07-31), DOI `10.1038/s43587-025-00927-w`（国家杰青 `82125014`，山东大学：董婷、李念宇 [`lny`]、秦莹莹、陈子江、娄红祥、焦雪），未撤稿。`43587_2025_927_MOESM4_ESM.xlsx` 中 `Extend Data Fig.8h` 全部 180/180 细胞均由 `EDF 8c` 乘以常数 `0.780439` 生成（`r = 0.99999965–0.99999988`），伴 3→5–7 位小数精度突变及 33 个键盘连续尾数（`875/765/745/756/576`）。
- **方法论原则**：严格遵循三环扩线协议与**零假阳性人工逐格核验门槛（Zero-FP Gate）**；拒绝任何“株连推断”，同步、如实记录所有**干净分母与清白实验室**。

## 一、核心发现与三环全景统计总表

本次对山东大学生殖医学研究中心及齐鲁医学院（2016–2026）共计 **1,916 篇** PubMed 消歧文献进行了 Retraction Watch、PubMed 勘误/撤稿与 GEO/SRA 检索，并对其中 **125 篇**公开提供 Source Data 的论文（**403 份 `.xlsx`/`.xls` 工作簿、1,516 张工作表、12,139,835 个数值单元格**）及 **458 篇 PMC OA XML 全文**执行了纵横向精确重复、常数平移（`B = A + c`）、移位/跨表等比缩放（`B ≈ k·A`，含对数比哈希）、复制微扰、OOXML `<f>` 公式、跨论文区块去重、`statcheck` 及 NCBI GEO/BioProject 实时合规审计。

### 核心突破摘要（全部未撤稿、0 Retraction Watch、0 PubMed Errata！）
1. **新发现 4 篇未撤稿 L1 级确凿 Source Data 异常论文**（不含种子案 `SD-L1-01`）：
   - **环 1（种子实验室 — 山东大学生殖医学研究中心）新增 1 篇重磅 L1 (`C2-R1-L1-01`)**：*Nature Communications* (2026), DOI `10.1038/s41467-026-70932-z`（第一作者李孟静，共同通讯**陈子江、刘洪彬**、谢伟）。单份零公式工作簿 `41467_2026_70932_MOESM8_ESM.xlsx` 同时命中**三重 L1 铁证**：`Fig.7H` 全部 4 个遗传分组以常数 **`0.921678`** 及其精确平方/立方（`0.849492` / `0.782958`）等比克隆扩增样本量（`r = 1.00000000`），且跨组 `W286A / None = 0.872222`；`Fig.4F`（rRNA-MDC1 共定位）与 `Fig.4G`（Pol II 强度）跨实验交叉处理 9 位有效数字等比缩放（`×1.086543850` 与 `×0.893648596`，`std ~ 3e-10`）；`Extended Data Fig.3B` 存在 97 行 Early / 32 行 Mid 的 `rRNA == SYCP3` 逐像素相同及连续 11 像素三通道跨期复制。**与种子案 `SD-L1-01`（`×0.780439`）手法完全同源！**
   - **环 2（核心合作者网络）新增 1 篇重磅 L1 (`C2-R2-L1-01`)**：*Nature Chemical Biology* (2022), DOI `10.1038/s41589-022-01084-6`（环 2 核心合作者**赵涵**，齐鲁医学院**孙金鹏、于晓**通讯）。`Extended Fig. 6a`（39 种甾体化合物×鼠/人源受体×3 重复）存在 **3 对不同化合物复制/人工改数**（DHT 与 DHEA 5/6 完全相同；Aldosterone 与 5α-Androstan-17b-ol-3one 小数点移位 10 倍且人工前插数字 `1`：`0.0043124 → 0.00143124`；Corticosterone 与 2-Hydroxyestrone 移小数点 10 倍：`0.00103556 → 0.0103556`），以及人鼠受体完全一致（R34/R35）与明显手输/拖拽周期序列 `Repeat 3`（`0.0012/0.0013/0.0014/0.0015` 循环）。
   - **环 3A（齐鲁医学院本土独立其他实验室基线）新增 1 篇重磅 L1 (`C2-R3-L1-01`)**：*Nature Communications* (2026), DOI `10.1038/s41467-026-76079-1`（山东大学齐鲁医学院基础医学院生理学系**李景新**团队，20/20 作者均为山大齐鲁医学院/齐鲁医院）。`Figure 3A`（RKO 细胞，零公式）中 `B.O supernatant` 全部 5/5 复孔精确等于 `B.O supernatant HT × 0.840969634`（9 位有效数字，`r = 1.0000000000`，`CV = 7e-10`），且两列内第 2 孔与第 5 孔完全重复！
   - **环 3B（外部主导、齐鲁医学院共同作者）新增 1 篇 L1 (`C2-R3-L1-02`)**：*Nature Communications* (2026), DOI `10.1038/s41467-026-77826-0`（山东师大杨云帆/周军通讯，山大齐鲁医学院细胞生物学系第二作者孔韵）。`Fig. 3l` 中 `3T3-L1 HFD-CM+Vehicle`（F63:F67）精确等于 `Medium`（E3:E7）`− 0.231142`（5/5 残差 `0.00000000`），且 `SVF` 列存在 16 个单元格按整数十分位平移并保留完全相同 4 位小数尾数（`3680`/`8244`/`7751`）。
2. **新发现 6 篇未撤稿 L2 级确凿数据/合规异常论文**（含 5 篇 Source Data 表格/复孔重复错误 + 1 篇 NCBI SRA 数据未公开合规异常）：
   - 环 1：`C2-R1-L2-01` *Nature Metabolism* (2026) `10.1038/s42255-026-01654-1`（`Fig. 1e` `TC` 与 `NonHDL` 全部 10 类细胞 Pearson `r` 及 `p` 逐位完全相同，数学上不可能）；`C2-R1-GEO-01` *Cell Death & Disease* (2026) `10.1038/s41419-026-09111-3`（声明上传的 `PRJNA1175369`、`PRJNA1175654` 在 NCBI BioProject 与 SRA 均为 0 条公开记录）。
   - 环 2：`C2-R2-L2-01` *Nature Communications* (2024) `10.1038/s41467-024-49549-7`（`Figure 3` `Ncf4−/−-CRC` 组小鼠 `AM` 与 `AL` 连续 15 天完全相同 + 错位 1 行连续 9 天完全相同，24/27 值复制）。
   - 环 3B（外部/附属医院主导）：`C2-R3-L2-01` *Communications Biology* (2026) `10.1038/s42003-026-10332-7`（`Fig7F` 与 `Fig7G` 全部 32/32 值完全相同）；`C2-R3-L2-02` *Nature* (2026) `10.1038/s41586-025-10036-8`（德国 DKFZ 主导，`EDF10` `Colo800WT` 与 `Colo800TG+AZD3965` 第 4 复孔 548/548 时间点完全相同）；`C2-R3-L2-03` *Nature Communications* (2026) `10.1038/s41467-026-70898-y`（苏州大学主导，`Fig.7` 滑膜第 3 组 `IFN-γ == IL-10` 6/6 小鼠相同）。
3. **压倒性多数论文通过全部取证核验（清白分母如实记录）**：
   - 全部 125 篇受检 Source Data 论文中，**115 / 125 篇（92.00%）完全干净**；其中环 1（不含种子）**58 / 60（96.67%）干净**，环 2 **26 / 28（92.86%）干净**，环 3A 山东大学本土独立实验室 **19 / 20（95.00%）干净**。
   - 全部 403 份工作簿中，**RNG 造假公式 = 0**，**跨论文实质区块抄袭 = 0**；全部 458 篇 PMC OA XML 中，**`statcheck` 决策翻转性严重统计错误 = 0**；126 个受检 NCBI GEO/BioProject 编号中 **124 / 126（98.41%）真实公开可访问**。
   - `core.xml` 追踪：`SD-L1-01` 修订者 `lny` 已确认为共同第一作者**李念宇（Nianyu Li）**，该标识在全部 403 份工作簿中仅出现于 `SD-L1-01` 的 3 份 ESM 文件（`MOESM2/3/4`），未扩散至其参与的其他公开工作簿。

### 三环定量对比与基线汇总表 (`ring1_ring2_ring3_stats.csv`)

| 队列层级 | PubMed 总篇数 | RW 命中 (2016–2026) | PubMed Errata (率) | 审计 Source Data 篇数 | 审计工作簿数 | 审计数值单元格 | PMC XML (`statcheck` 严重错) | 核实 L1 (新发现) | 核实 L2 (SD / GEO) | 干净 SD 篇数 (干净率) | L1 率 | L1+L2(SD) 率 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ring1_SeedLab_ExclSeed (2016-2026) | 472 | 0 (0.0%) | 16 (3.39%) | 60 | 216 | 6,026,396 | 253 (0) | **1** (1) | 1 / 1 | 58 (96.67%) | **1.67%** | 3.33% |
| Ring1_SeedLab_InclSeed (2016-2026) | 473 | 0 (0.0%) | 16 (3.38%) | 61 | 219 | 6,039,074 | 253 (0) | **2** (1) | 1 / 1 | 58 (95.08%) | **3.28%** | 4.92% |
| Ring2_CoreCollaborators_Disjoint (2016-2026) | 299 | 0 (0.0%) | 4 (1.34%) | 28 | 96 | 2,277,418 | 134 (0) | **1** (1) | 1 / 0 | 26 (92.86%) | **3.57%** | 7.14% |
| Ring1+Ring2_Combined_ExclSeed (2016-2026) | 771 | 0 (0.0%) | 20 (2.59%) | 88 | 312 | 8,303,814 | 387 (0) | **2** (2) | 2 / 1 | 84 (95.45%) | **2.27%** | 4.55% |
| Ring3A_SDU_Primary_OtherLabs (2019-2026) | 879 | 1 (0.11%) | 25 (2.84%) | 20 | 52 | 2,433,420 | 43 (0) | **1** (1) | 0 / 0 | 19 (95.0%) | **5.0%** | 5.0% |
| Ring3B_ExternalLead_SDUCoAuth (2019-2026) | 265 | 1 (0.38%) | 8 (3.02%) | 16 | 36 | 1,389,923 | 28 (0) | **1** (1) | 3 / 0 | 12 (75.0%) | **6.25%** | 25.0% |
| Ring3_All_OtherLabs_Baseline (2019-2026) | 1144 | 2 (0.17%) | 33 (2.88%) | 36 | 88 | 3,823,343 | 71 (0) | **2** (2) | 3 / 0 | 31 (86.11%) | **5.56%** | 13.89% |
| ALL_RINGS_TOTAL_InclSeed | 1916 | 2 (0.1%) | 53 (2.77%) | 125 | 403 | 12,139,835 | 458 (0) | **5** (4) | 5 / 1 | 115 (92.0%) | **4.0%** | 8.0% |

### 三环聚集比与统计学解读（Fisher 精确检验）
- **环 1（含种子）vs 环 3A（山大本土独立实验室）L1 率**：`3.28% (2/61)` vs `5.0% (1/20)`，相对风险 `RR = 0.66`，Fisher 精确检验 `p = 1.0`（无统计学显著差异）。
- **环 1（不含种子）vs 环 3A 本土基线 L1 率**：`1.67% (1/60)` vs `5.0% (1/20)`，`RR = 0.33`，`p = 0.4399`。
- **环 1+环 2（核心生殖合作网，含种子）vs 环 3A 本土基线 L1+L2(SD) 总率**：`5.62% (5/89)` vs `5.0% (1/20)`，`RR = 1.12`，`p = 1.0`。
- **核心洞见**：在统计学率值上，种子课题组并未显著高于山东大学齐鲁医学院整体高影响因子 Nature Portfolio 论文的本土基线（两者 L1 率均落在 **~3%–5%** 区间，95% 左右的受检论文完全清白）；但从**作案手法（Modus Operandi）**看，**“零公式硬编码 + 任意常数等比缩放（`B = k·A`）”**在山东大学生殖医学研究中心内部先后两次独立命中（`SD-L1-01` *Nature Aging* 2025 的 `×0.780439` 与 `C2-R1-L1-01` *Nature Communications* 2026 的 `×0.921678 / ×0.872222 / ×1.086543850 / ×0.893648596`），并在同校齐鲁医学院基础医学院生理学系另一独立实验室（`C2-R3-L1-01` *Nature Communications* 2026 的 `×0.840969634`）再次独立出现，提示该类隐蔽 Source Data 手法在高水平期刊发表环节长期处于审稿与 Retraction Watch 的双重盲区（本次新发现的 10 篇 L1/L2 论文在 RW 与 PubMed Errata 均呈 **0 记录**）。

## 二、环 1（种子实验室）逐案深度取证详情

> **范围**：2016–2026 年山东大学生殖医学研究中心 **秦莹莹 (140 篇)、陈子江 (371 篇)、焦雪 (57 篇)、董婷 (13 篇，含移至医科院药物生物技术研究所后与山大药学院合作的 2026 *Nat Commun* `PMID 41888515`)、李念宇 (9 篇)** 经严格同名消歧后共 **473 篇**（剔除 775 篇物理学/口腔医学等同姓同名与纯勘误条目）。2016–2026 年 Retraction Watch 命中 **0 篇**，PubMed Errata **16 篇 (3.38%)**。

### [L1] C2-R1-L1-01 — *Nature Communications* (2026), DOI `10.1038/s41467-026-70932-z` (PMID `41888129`)
- **论文题目**：Nucleolar migration regulates meiotic sex chromosome inactivation via phase separation during mammalian spermatogenesis
- **作者信息**：第一作者 `Mengjing Li`；通讯/核心作者 `Zi-Jiang Chen; Hongbin Liu (Shandong Univ Center for Reproductive Medicine); Wei Xie (Tsinghua Univ)`
- **发表状态**：`UNRETRACTED (0 RW, 0 Errata)`
- **核验文件与元数据**：`41467_2026_70932_MOESM8_ESM.xlsx`（`creator=zhenhai; lastModifiedBy=孟静 李; modified=2026-02-02T13:25:28Z; total_formulas=0`）
- **精确坐标**：`Fig.7H (A3:D26); Fig.4F (N4:N12, P5:P11) vs Fig.4G (O4:O12, M5:M11); Extended Data Fig.3B (B3:I289)`
- **定量证据**：Fig.7H: exact geometric ratio k=0.921678 (std=1.4e-7..1.3e-6, r=1.00000000), k^2=0.849492, k^3=0.782958 across ALL 4 genetic groups + cross-group W286A/None k=0.872222 (r=0.9999999999); Fig.4F->4G: 4G_CX5461/4F_DMSO=1.086543850 (6 cells, std=2.5e-10) & 4G_DMSO/4F_CX5461=0.893648596 (8 cells, std=6.1e-10); EDF3B: 97 Early & 32 Mid rows rRNA==SYCP3 + 11 consecutive 3-channel pixels Early==Mid (R279:R289)
- **人工逐格核验结论**：同属山东大学生殖医学研究中心（陈子江、刘洪彬共同通讯，第一作者李孟静）的未撤稿 Nature Communications (2026) 论文，在同一份零公式硬编码 Source Data 工作簿中出现三重 L1 级确凿异常：(1) Fig.7H 全部 4 个独立遗传分组（WT、None、W286A/W288A、GFP-NPM1WT）均用 6 细胞种子块按固定常数 0.921678 及其精确平方 0.849492、立方 0.782958 逐块放大样本量（r=1.00000000，std~1e-7），且跨组 W286A C21:C26 = 0.872222 × None B3:B8；(2) Fig.4G（Pol II XY-body 强度）与完全不同实验 Fig.4F（rRNA-MDC1 共定位）间存在双向交叉处理 9 位有效数字等比缩放：4G_CX5461 = 1.086543850 × 4F_DMSO（6 细胞，std=2.54e-10）且 4G_DMSO = 0.893648596 × 4F_CX5461（8 细胞，std=6.06e-10）；(3) Extended Data Fig.3B 中 97 行 Early 与 32 行 Mid 的 rRNA 与 SYCP3 荧光强度逐像素完全相同，且 R279:R289 连续 11 个像素 Early 与 Mid 的三通道（rRNA/NPM1/SYCP3）全部完全一致。与种子案 SD-L1-01（×0.780439）手法高度同源。

### [L2] C2-R1-L2-01 — *Nature Metabolism* (2026), DOI `10.1038/s42255-026-01654-1` (PMID `43045854`)
- **论文题目**：Hyperandrogenism drives pathogenic adipocyte differentiation to promote insulin resistance in PCOS
- **作者信息**：第一作者 `Gengchen Feng`；通讯/核心作者 `Shaozhuang Liu; Shumin Li; Han Zhao; Shigang Zhao; Zi-Jiang Chen (co-author: Yingying Qin)`
- **发表状态**：`UNRETRACTED (0 RW, 0 Errata)`
- **核验文件与元数据**：`42255_2026_1654_MOESM6_ESM.xlsx`（`creator=Feng gengchen; lastModifiedBy=Feng gengchen`）
- **精确坐标**：`Fig. 1e (D5:D14 vs G5:G14; D18:D27 vs G18:G27)`
- **定量证据**：10/10 cell-type Pearson r values (df=3, n=5 verified to 12 digits) & 10/10 adjusted P-values of TC and NonHDL identical (max_diff = 0.00e+00), mathematically impossible since NonHDL = TC - HDL and HDL correlations vary widely (-0.745 to +0.692)
- **人工逐格核验结论**：山东大学生殖医学研究中心（秦莹莹、陈子江、赵涵、赵世刚等）Nature Metabolism (2026) 的 Fig. 1e Source Data 中，10 类脂肪组织细胞比例与总胆固醇（TC，D 列）和非高密度脂蛋白胆固醇（NonHDL，G 列）的 Pearson 相关系数（df=3, n=5 精确验证至 12 位小数）及校正 P 值全部 10/10 逐位完全相同（最大差值 0.00）。由于 NonHDL = TC − HDL 且同表 HDL 相关性在 −0.745 至 +0.692 间大幅变化，数学上不可能相等，确证为脚本列引用错误或制表整列复制错误（严格定级 L2，需核查原图与勘误）。

### [L2] C2-R1-GEO-01 — *Cell Death & Disease* (2026), DOI `10.1038/s41419-026-09111-3` (PMID `42436114`)
- **论文题目**：Role of the trophoblastic BMP7-TGM2 axis in the pathogenesis and prevention of preeclampsia
- **作者信息**：第一作者 `Qiaoqiao Ding`；通讯/核心作者 `Zi-Jiang Chen; Daimin Wei; Yan Li (Shandong Univ Center for Reproductive Medicine)`
- **发表状态**：`UNRETRACTED (0 RW, 0 Errata)`
- **核验文件与元数据**：`PMC13642358.xml (Data Availability Statement)`（`N/A (XML Data Availability Audit)`）
- **精确坐标**：`NCBI SRA/BioProject: PRJNA1175369 & PRJNA1175654`
- **定量证据**：Both claimed RNA-seq BioProject accessions return count=0 in NCBI BioProject and count=0 in NCBI SRA (sole 2/126 non-public accessions across all 3 rings)
- **人工逐格核验结论**：论文 Data Availability 声明细胞系与小鼠胎盘 RNA-seq 原始数据已上传至 NCBI SRA（PRJNA1175654、PRJNA1175369），但实时核验两个编号在 NCBI BioProject 与 SRA 均返回 0 条公开记录（未释放/不可访问），系三环 126 个受检 NCBI 编号中唯一 2 个不合规编号（定级 L2 数据可及性合规异常）。

#### `C2-R1-L1-01` (*Nature Communications* 2026, `41467_2026_70932_MOESM8_ESM.xlsx`) 关键逐格核验证据表

| 子表与比对区间 | 源组 (A) 示例值 | 目标组 (B) 示例值 | 精确比值 `B / A` | 相关系数 `r` / `std(ratio)` | 生物学含义与判定 |
|---|---|---|---|---|---|
| `Fig.7H` `None` `B3:B8` → `B9:B14` | `1.005361, 0.942625, 0.925169, 0.840399, 0.885742, 0.847467` | `0.926620, 0.868797, 0.852708, 0.774578, 0.816369, 0.781092` | `0.921678` (6/6 精确) | `r = 1.0000000000`, `std = 3.27e-07` | 同组内等比克隆虚增细胞样本量 (L1) |
| `Fig.7H` `None` `B9:B13` → `B15:B19` | `0.926620, 0.868797, 0.852708, 0.774578, 0.816369` | `0.854046, 0.800752, 0.785923, 0.713912, 0.752430` | `0.921679` (`0.921678²=0.849492`) | `r = 1.0000000000`, `std = 1.41e-07` | 二次等比递推克隆 (L1) |
| `Fig.7H` `None` `B3:B8` → `B21:B26` | `1.005361, 0.942625, 0.925169, ...` | `0.976872, 0.915914, 0.898952, ...` | `0.971663` (6/6 精确) | `r = 1.0000000000`, `std = 4.16e-07` | 第三批等比克隆 (L1) |
| `Fig.7H` **跨组** `None B3:B8` → `W286A C21:C26` | `1.005361, 0.942625, 0.925169, 0.840399, 0.885742, 0.847467` | `0.876898, 0.822179, 0.806952, 0.733015, 0.772564, 0.739179` | `0.872222` (6/6 精确) | `r = 0.9999999999`, `std = 5.66e-07` | 跨不同突变体拯救组等比复制 (L1) |
| `Fig.7H` `GFP-NPM1WT` `D3:D8` → `D9:D14` → `D15:D20` → `D21:D26` | `0.373902, 0.424469, 0.440271, ...` | `D9:D14` (`×k`), `D15:D20` (`×k²`), `D21:D26` (`×k³`) | `k = 0.921678`, `k³ = 0.782958` | `r = 1.0000000000`, `std ≤ 1.35e-06` | 连续三轮以同一常数 `0.921678` 生成 18 个新细胞值 (L1) |
| `Fig.4F DMSO (P5,P7:P11)` → `Fig.4G CX-5461 (M5,M7:M11)` | `0.917748; 0.975, 0.79, 0.931, 0.946, 0.801` | `0.997173445; 1.059380253, 0.858369641, 1.011572324, 1.027870482, 0.870321624` | `1.086543850` (9 位精确) | `std = 2.54e-10` | 跨不同实验指标（rRNA 共定位→Pol II）与不同药处理（DMSO→CX-5461）缩放 (L1) |
| `Fig.4F CX-5461 (N4:N10,N12)` → `Fig.4G DMSO (O4:O10,O12)` | `0.31, 0.441, 0.331, 0.389, 0.292, 0.3421, 0.2, 0.272` | `0.277031065, 0.394099031, 0.295797685, 0.347629304, 0.26094539, 0.305717185, 0.178729719, 0.243072418` | `0.893648596` (9 位精确) | `std = 6.06e-10` | 反向跨实验跨药处理 8 细胞精确等比缩放 (L1) |
| `Extended Data Fig.3B` `Early` vs `Mid` | `R3:R20` 等 97 行 `Early rRNA == SYCP3`; `R279:R289` 连续 11 行 `(18.392, 3.895, 2.839)...` | `Mid` 同行 `R279:R289` 三通道 `(18.392, 3.895, 2.839)...` | 逐位完全相同 | 残差 `0.000000` | 不同细胞分裂期图像线扫三通道完全相同 (L1) |

## 三、环 2（核心合作者与子 PI 网络）逐案取证与清白记录

> **范围**：从环 1 合作网络客观筛选前 7 位山东大学生殖医学研究中心资深子 PI（**赵涵、赵世斗、颜军昊、崔琳琳、刘洪彬、赵世刚、吴克良**）及种子案共同通讯**娄红祥**（山大药学院天然药物化学），检索其 **2016–2026 年不含环 1 核心成员的独立论文共 299 篇**（严格互斥）。2016–2026 年 RW 命中 **0 篇**（注：检索全历史 RW 发现 1 条 2013 年 *Tumor Biology* 同名作者 `Shigang Zhao` 撤稿记录 `10.1007/s13277-013-1216-y`，属 2017 年 Springer 同行评议批量撤稿，超出 2016–2026 统计窗）。

### [L1] C2-R2-L1-01 — *Nature Chemical Biology* (2022), DOI `10.1038/s41589-022-01084-6` (PMID `35982227`)
- **论文题目**：Structures of the ADGRG2-Gs complex in apo and ligand-bound forms
- **作者信息**：第一作者 `Hui Lin`；通讯/核心作者 `Zhongmin Liu; Jin-Peng Sun; Xiao Yu (Cheeloo College of Medicine, Shandong Univ; Ring 2 co-author: Han Zhao, Center for Reproductive Medicine)`
- **发表状态**：`UNRETRACTED (0 RW, 0 Errata)`
- **核验文件与元数据**：`41589_2022_1084_MOESM8_ESM.xlsx`（`creator=DELL; lastModifiedBy=DELL; modified=2022-05-31T15:28:56Z; total_formulas=0`）
- **精确坐标**：`Extended Fig. 6a (E5:J43 — R6 vs R8; R12 vs R32; R20 vs R22; R34 & R35; Col G & Col J Repeat 3)`
- **定量证据**：3 steroid pairs copied/digit-edited: R20(DHT) vs R22(DHEA) 5/6 identical; R6(Aldosterone) vs R8(5a-Androstan-17b-ol-3one) 10x decimal shift + prepended '1' (0.0043124->0.00143124); R12(Corticosterone) vs R32(2-Hydroxyestrone) 3 exact + 10x shift (0.00103556->0.0103556); R34 & R35 mADGRG2==hADGRG2; Col G Repeat 3 is 0.001/0.002 in 24/29 rows; Col J Repeat 3 cyclic 0.0012/0.0013/0.0014/0.0015
- **人工逐格核验结论**：环 2 核心合作者赵涵（山东大学生殖医学研究中心）与齐鲁医学院孙金鹏、于晓团队合作的未撤稿 Nature Chemical Biology (2022) 论文，在 Extended Fig. 6a（39 种甾体化合物×mADGRG2/hADGRG2 受体×3 重复，零公式）中存在四重确凿 L1 级造假证据：(1) Dihydrotestosterone（R20）与 DHEA（R22）5/6 个数值完全一致，仅第 6 格由 0.0013 改为 0.0015；(2) Aldosterone（R6）与 5α-Androstan-17b-ol-3one（R8）3 格完全相同、首格移小数点（-0.00076→-0.0076）、第 5 格人工前插数字 1（0.0043124→0.00143124）；(3) Corticosterone（R12）与 2-Hydroxyestrone（R32）3 格完全相同、第 4 格移小数点 10 倍（0.00103556→0.0103556）；(4) 6β-Hydroxy-17β-Estradiol（R34）与 Pregnenolone（R35）鼠源与人源受体三重复完全相同，且 mADGRG2 Repeat 3 列 24/29 行为 0.001/0.002，hADGRG2 Repeat 3 列 R15:R33 呈明显手输/拖拽周期序列（0.0012→0.0013→0.0014→0.0015 反复循环）。

### [L2] C2-R2-L2-01 — *Nature Communications* (2024), DOI `10.1038/s41467-024-49549-7` (PMID `38886341`)
- **论文题目**：NCF4 attenuates colorectal cancer progression by modulating inflammasome activation and immune surveillance
- **作者信息**：第一作者 `Longjun Li`；通讯/核心作者 `Xiangbo Meng; Tao Xu; Xiaopeng Qi (Shandong Univ Advanced Medical Research Institute; Ring 2 co-author: Hongbin Liu)`
- **发表状态**：`UNRETRACTED (0 RW, 0 Errata)`
- **核验文件与元数据**：`41467_2024_49549_MOESM9_ESM.xlsx`（`creator=lilongjun; lastModifiedBy=xqi`）
- **精确坐标**：`Figure 3 (Ncf4-/- -CRC: AL3:AL27 vs AM3:AM26)`
- **定量证据**：24/27 values of mouse AM duplicate mouse AL (AL3:AL17 == AM3:AM17 exact for 15 consecutive days, then AM18:AM26 == AL19:AL27 exact shifted by 1 row for 9 consecutive days; all exact multiples of 100/21.4g)
- **人工逐格核验结论**：环 2 核心合作者刘洪彬（生殖医学研究中心）参与的山东大学高等医学研究院齐晓朋团队 Nature Communications (2024) 论文，Figure 3 的 Ncf4−/−-CRC 组小鼠体重百分比曲线中，AM 列小鼠与相邻 AL 列小鼠在第 1–15 天（R3:R17）15 个时间点逐位完全相同，随后第 16–24 天（AM18:AM26）与 AL19:AL27 错位 1 行后再度连续 9 天完全相同（24/27 个值均为初始体重 21.4g 同一小鼠数据，疑似删格错位导致的重复小鼠列复制，虚增样本量 +1，严格定级 L2）。

### 环 2 明确清白合作者记录（Zero Guilt-by-Association）
- **Han Zhao**：受检独立 Source Data 论文 `4/5 clean`
- **Hongbin Liu**：受检独立 Source Data 论文 `9/10 clean`
- **Hongxiang Lou**：受检独立 Source Data 论文 `3/3 clean`
- **Junhao Yan**：受检独立 Source Data 论文 `4/4 clean`
- **Keliang Wu**：受检独立 Source Data 论文 `3/3 clean`
- **Linlin Cui**：受检独立 Source Data 论文 `1/1 clean`
- **Shigang Zhao**：受检独立 Source Data 论文 `5/5 clean`
- 特别说明：种子案共同通讯**娄红祥**团队独立发表的公开 Source Data（含 *PNAS* 2026、*Communications Biology* 2023 等）以及**颜军昊、赵世刚、崔琳琳、吴克良、赵世斗**的独立公开 Source Data 经全部算法与人工核查后均**未发现任何 L1/L2 异常**。

## 四、环 3（同中心/齐鲁医学院其他实验室基线）取证详情与清白实验室名录

> **范围**：2019–2026 年山东大学生殖医学研究中心及齐鲁医学院/基础医学院**严格剔除全部环 1、环 2 作者后的其他实验室论文**。宽口径分母 **1,144 篇（覆盖 775 位独立通讯/末位作者）**，Retraction Watch 命中 **2 篇 (0.17%)**（*Stem Cell Res Ther* 2021 撤稿 `10.1186/s13287-021-02371-0`；*Nature* 2026 关注声明 `10.1038/s41586-026-10113-6`），PubMed Errata **33 篇 (2.88%)**。从中按“每名末位 PI 限选 1 篇”抽样审计 **36 篇独立其他实验室公开 Source Data（88 份工作簿）**，并严格区分为 **环 3A（山东大学本土第一/通讯作者主导，20 实验室）** 与 **环 3B（外部机构主导、山大齐鲁医学院共同作者，16 篇）**。

### [L1 / Ring3A] C2-R3-L1-01 — *Nature Communications* (2026), DOI `10.1038/s41467-026-76079-1` (PMID `42503520`)
- **所属归类**：Cheeloo College of Medicine / Basic Medical Sciences (Shandong Univ Primary Lab — Jingxin Li)
- **论文题目**：Obesity-driven microbial GABA depletion promotes metabolic rewiring and colorectal cancer progression
- **作者信息**：第一作者 `Wei Guo`；通讯/核心作者 `Xiang Gao; Dawei Chen; Jingxin Li (Dept of Physiology, School of Basic Medical Sciences, Cheeloo College of Medicine, Shandong Univ)`
- **核验文件与精确坐标**：`41467_2026_76079_MOESM7_ESM.xlsx` — `Figure 3 (Figure3 A, RKO cells: D9:D13 vs E9:E13)`
- **定量证据**：ALL 5/5 replicates of 'B.O supernatant' (E9:E13) == 0.840969634 x 'B.O supernatant HT' (D9:D13) to 9 significant digits (r=1.0000000000, CV=7e-10, 0 formulas) + Replicate 2 (R10) == Replicate 5 (R13) identically in BOTH columns
- **人工逐格核验结论**：山东大学齐鲁医学院基础医学院生理学系李景新团队（环 3A 独立本土实验室，20/20 作者均属山大齐鲁医学院/齐鲁医院）未撤稿 Nature Communications (2026) 论文，Figure 3A（RKO 细胞，零公式硬编码）中，独立实验组 B.O supernatant（E9:E13）全部 5/5 个复孔精确等于热灭活组 B.O supernatant HT（D9:D13）乘以固定常数 0.840969634（精确至 9 位有效数字，r=1.0000000000，CV=7e-10），且两列内部均存在第 2 孔（R10）与第 5 孔（R13）完全重复（0.771777802、0.649041696）。与种子案及 C2-R1-L1-01 同属零公式跨组等比缩放造假（确凿 L1）。

### [L1 / Ring3B] C2-R3-L1-02 — *Nature Communications* (2026), DOI `10.1038/s41467-026-77826-0` (PMID `42893979`)
- **所属归类**：External-Lead w/ Cheeloo Medicine Co-Author (Shandong Normal Univ Yunfan Yang & Jun Zhou + SDU Yun Kong)
- **论文题目**：Transient activation of ciliary CCR2 signaling promotes the initiation of adipogenesis
- **作者信息**：第一作者 `Yue Wu`；通讯/核心作者 `Jun Zhou; Yunfan Yang (Shandong Normal Univ; co-author Yun Kong at Dept of Cell Biology, School of Basic Medical Sciences, Cheeloo College of Medicine, Shandong Univ)`
- **核验文件与精确坐标**：`41467_2026_77826_MOESM6_ESM.xlsx` — `Fig. 3l (E3:E7 vs F63:F67; Col C repeated 4-digit decimal tails)`
- **定量证据**：3T3-L1 HFD-CM+Vehicle (F63:F67) == 3T3-L1 Medium (E3:E7) - 0.231142 EXACTLY across all 5/5 cells (residual = 0.00000000) + SVF HFD-CM+Vehicle (Col C) contains 16 cells across 3 exact 4-digit decimal tail families ('3680' n=6, '8244' n=5, '7751' n=5) shifted by exact round numbers (+0.20/+0.40/+0.80/+1.00)
- **人工逐格核验结论**：山东师范大学杨云帆/周军团队与山东大学齐鲁医学院基础医学院细胞生物学系（第二作者孔韵）合作的未撤稿 Nature Communications (2026) 论文，Fig. 3l 纤毛长度数据（零公式）中，3T3-L1 HFD-CM+Vehicle 组 F63:F67 连续 5 个细胞精确等于 3T3-L1 Medium 对照组 E3:E7 减去常数 0.231142（残差 0.00000000）；同时 SVF HFD-CM+Vehicle 组（C 列）出现 3 组高度异常的 6 位小数等尾克隆（尾数 3680 出现 6 次、8244 出现 5 次、7751 出现 5 次，彼此相差 0.20/0.40/0.80/1.00 等整数十分位），确证为常数平移克隆造假（L1，注：归属环 3B 外部主导合作论文）。

### [L2 / Ring3B] C2-R3-L2-01 — *Communications Biology* (2026), DOI `10.1038/s42003-026-10332-7` (PMID `42243457`)
- **所属归类**：External-Lead Affiliated Teaching Hospital (Shandong Provincial Hospital — Zhiming Lu)
- **论文题目**：Cardiac-derived extracellular vesicles carrying miR-4433b-3p accelerate cognitive decline and brain aging by suppressing TP53INP2-mediated neuronal autophagy in mice
- **作者信息**：第一作者 `Qian Cheng`；通讯/核心作者 `Yunshan Wang; Ming Li; Zhiming Lu (Shandong Provincial Hospital Affiliated to Shandong First Medical Univ; Cheeloo Medicine co-affil)`
- **核验文件与精确坐标**：`42003_2026_10332_MOESM2_ESM.xlsx` — `Sheet1 (Fig7F K139:N146 == Fig7G P139:S146; Fig5C-5E R99:R108 == R250:R259)`
- **定量证据**：ALL 32/32 6-decimal values (4 groups x 8 mice) of Fig7F are bit-for-bit identical to Fig7G despite Fig.7F vs Fig.7G measuring distinct cognitive vs Open Field Test behavioral assays; plus Fig5C-5E block duplicated
- **人工逐格核验结论**：山东省立医院（环 3B 外部医院主导、含齐鲁医学院关联署名）Communications Biology (2026) 论文，Source Data 中 Fig7F 与 Fig7G 两张不同行为学实验图（4 组×8 只小鼠共 32 个 6 位小数）全部 32/32 逐位完全相同，且 Fig 5C–5E 数据块在同表重复粘贴两次（严格定级 L2，需核查成图是否误用同组数据）。

### [L2 / Ring3B] C2-R3-L2-02 — *Nature* (2026), DOI `10.1038/s41586-025-10036-8` (PMID `41639449`)
- **所属归类**：External-Lead International Collaboration (DKFZ Germany — Mathias Heikenwälder; 2 SDU middle authors)
- **论文题目**：Activated ATF6α is a hepatic tumour driver restricting immunosurveillance
- **作者信息**：第一作者 `Xin Li`；通讯/核心作者 `Dirk Haller; Randal J Kaufman; Mathias Heikenwälder (DKFZ Germany; SDU Cheeloo Medicine middle authors [32/97, 84/97])`
- **核验文件与精确坐标**：`41586_2025_10036_MOESM5_ESM.xlsx` — `EDF10 (Q511:Q1058 vs Y511:Y1058)`
- **定量证据**：Replicate 4 of Colo800TG+AZD3965 (Y511:Y1058) is 100% bit-for-bit identical across all 548/548 consecutive timepoints to Replicate 4 of Colo800WT (Q511:Q1058)
- **人工逐格核验结论**：德国 DKFZ 主导（山东大学齐鲁医学院两位作者为中间作者）的 Nature (2026) 论文，Extended Data Fig. 10 Source Data 中，Colo800TG+AZD3965 组的第 4 个复孔（Y511:Y1058）连续 548 个时间点与 Colo800WT 组第 4 个复孔（Q511:Q1058）完全相同（跨组复孔复制粘贴错误，定级 L2；明确标注属环 3B 外部国际主导合作，不归因于山东大学本土实验室）。

### [L2 / Ring3B] C2-R3-L2-03 — *Nature Communications* (2026), DOI `10.1038/s41467-026-70898-y` (PMID `41851116`)
- **所属归类**：External-Lead Collaboration (Soochow Univ — Xinyun Zhang; 1 SDU 3rd Hospital co-author)
- **论文题目**：DC-CD4 bispecific tolerogenic nanovesicles induce antigen-specific regulatory T cells and ameliorate collagen-induced arthritis in mice
- **作者信息**：第一作者 `Lei Zhao`；通讯/核心作者 `Jie Pan; Yiran Zheng; Xinyun Zhang (Soochow Univ; 1 co-author at Shandong Provincial Third Hospital, Cheeloo Medicine)`
- **核验文件与精确坐标**：`41467_2026_70898_MOESM5_ESM.xlsx` — `Fig.7 (Synovium Q59:V59 IFN-γ == Q60:V60 IL-10)`
- **定量证据**：ALL 6/6 6-decimal cytokine values in treatment group 3 (Q..V) are bit-for-bit identical between IFN-γ (R59) and IL-10 (R60) while groups 1-2 differ completely
- **人工逐格核验结论**：苏州大学主导（山东大学齐鲁医学院附属山东省第三医院 1 名共同作者）的 Nature Communications (2026) 论文，Fig. 7 滑膜细胞因子 ELISA 数据中，第 3 处理组全部 6/6 只小鼠的 IFN-γ（Q59:V59）与 IL-10（Q60:V60）6 位小数数值完全一致（跨细胞因子复制错误，定级 L2；明确标注属环 3B 外部主导合作）。

### 环 3A 明确核验清白的山东大学本土独立实验室（19 / 20 实验室 = 95.00% CLEAN！）

| 末位 PI | 所属单元 | 期刊 (年份) | DOI | 受检工作簿数 | 核验状态 |
|---|---|---|---|---:|---|
| Wei Xie | Center for Reproductive Medicine (Other Lab) | *Nature cell biology* (2025) | `10.1038/s41556-025-01805-8` | 2 | **CLEAN（通过全部取证核验）** |
| Haiquan Lu | Center for Reproductive Medicine (Other Lab) | *NPJ microgravity* (2026) | `10.1038/s41526-026-00651-8` | 2 | **CLEAN（通过全部取证核验）** |
| Hongxia Ma | Center for Reproductive Medicine (Other Lab) | *Human genomics* (2026) | `10.1186/s40246-026-01028-4` | 1 | **CLEAN（通过全部取证核验）** |
| Jian Li | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Cell discovery* (2026) | `10.1038/s41421-026-00941-1` | 3 | **CLEAN（通过全部取证核验）** |
| Jingyi Han | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-78070-2` | 1 | **CLEAN（通过全部取证核验）** |
| Tania Dottorini | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-78346-7` | 6 | **CLEAN（通过全部取证核验）** |
| Xiaopeng Qi | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Cell discovery* (2026) | `10.1038/s41421-026-00898-1` | 2 | **CLEAN（通过全部取证核验）** |
| Yu-Wen Xue | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Cell death & disease* (2026) | `10.1038/s41419-026-09084-3` | 3 | **CLEAN（通过全部取证核验）** |
| Xiulian Sun | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Cell death & disease* (2026) | `10.1038/s41419-026-08809-8` | 1 | **CLEAN（通过全部取证核验）** |
| Baobing Zhao | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Cell death & disease* (2026) | `10.1038/s41419-026-08799-7` | 1 | **CLEAN（通过全部取证核验）** |
| Zhongshang Yuan | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-72164-7` | 1 | **CLEAN（通过全部取证核验）** |
| Shenming Huang | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-71834-w` | 1 | **CLEAN（通过全部取证核验）** |
| Chao Dong | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Cell death & disease* (2026) | `10.1038/s41419-026-08616-1` | 1 | **CLEAN（通过全部取证核验）** |
| Lei Sun | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-72351-6` | 6 | **CLEAN（通过全部取证核验）** |
| Donghai Wang | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Communications biology* (2026) | `10.1038/s42003-026-10095-1` | 4 | **CLEAN（通过全部取证核验）** |
| Ke Liu | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Communications biology* (2026) | `10.1038/s42003-026-09914-2` | 6 | **CLEAN（通过全部取证核验）** |
| Kun Zhao | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-69858-3` | 1 | **CLEAN（通过全部取证核验）** |
| Feifei Teng | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-70715-6` | 6 | **CLEAN（通过全部取证核验）** |
| Wei Wang | Cheeloo College of Medicine / Basic Medical Sciences (Other Lab) | *Nature communications* (2026) | `10.1038/s41467-026-69941-9` | 1 | **CLEAN（通过全部取证核验）** |

## 五、零假阳性人工核验门控：已排除的典型良性信号示例

为确保报告中**零误报（Zero False Positives）**，全部算法初筛候选均经原始 OOXML `<f>` 公式与上下文人工逐格审查，以下典型良性信号已明确排除并记入清白分母：

| 环别 | PMID / 期刊 | 算法初筛信号 | 人工逐格排除依据 |
|---|---|---|---|
| Ring1 | `36732629` *Nature Medicine (2023)* | Exact ratio k=0.437436 (First -> First.after) | Benign normalization dividing by WT mean (2.28605) so Mean(WT)=1.000000. |
| Ring1 | `41888515` *Nature Communications (2026, Ting Dong)* | Ratio k=0.648158 (Fig 1G) & =B3/193 (Fig 6C) | Benign normalization to Control group average (1.542833 and 193). |
| Ring1 | `36847712` *EMBO Molecular Medicine (2023, Yingying Qin)* | Exact/ratio rows in lipidomics & seqKNN proteomics | Benign LC-MS co-eluting isomer annotation (Cer d39:1/t39:0) and seqKNN imputation of high-missingness features. |
| Ring2 | `41057307` *Cell Death Discovery (2025, Junhao Yan)* | Formulas =O54/0.019353 & ratio 0.30103 | Benign qPCR 2^-dCt division by Control AVERAGE(O54:O61)=0.019353, and log10(2)=0.30103 conversion. |
| Ring3A | `42009654` *Nature Communications (2026, Xiao Yu / Shenming Huang)* | Small -0.0004/-0.0005 offsets in Supp Fig 1g | Consistent with monotonic optical/baseline drift across 3 technical reads (0.09-0.13 AU) across SI1d-k; cleared under Zero-FP gate. |
| Ring3B | `43045811` *Communications Biology (2026, Minghui Zhao)* | Identical GAPDH densitometry in Fig 2G & Fig 3D | Both panels assay identical PD0/PD3 mouse ovary groups; compatible with shared stripped-membrane GAPDH loading control. |
| Ring3A | `43113670` *NPJ Microgravity (2026, Haiquan Lu)* | Ratio k~2.035 across 9 consecutive rows | Metabolomics table is sorted descending by Fold Change around FC=2.03. |
| Ring3B | `40750602` *Nature Communications (2025, Lin Liu)* | Exact Usp17l row in Fig 1E & Fig S2B | Same Usp17l knockdown efficiency control replotted alongside target genes in Fig S2B. |

## 六、跨论文区块审计、`statcheck`、GEO 合规与待机构 PDF 清单

- **跨论文 Excel 区块去重**：在 403 份工作簿提取的全部高精度非单调 5 浮点指纹中，初筛 20 对跨论文候选经逐一复核均为趋零 `p-value` / `gnomAD AF` / `ACME CI`（`0.00000, 0.00002, ...`），**未发现任何跨论文实质实验数据抄袭（0 例）**。
- **`statcheck` 全文统计一致性**：对三环下载的 **458 篇 PMC OA XML** 全文运行 `vector_excel.stat_forensics.run_statcheck`，**决策翻转性严重统计错误（gross inconsistency）= 0 例**。
- **NCBI GEO / BioProject 实时合规核验**：从全部 OA XML 提取并实时核验 **126 个**唯一 NCBI `GSE`/`PRJNA` 编号，**124 / 126（98.41%）公开可访问**，仅环 1 `PMID 42436114`（*Cell Death & Disease* 2026）声明的 `PRJNA1175369` 与 `PRJNA1175654` 两个编号在 NCBI BioProject 与 SRA 均返回 0 条记录。
- **付费墙 / 无公开 Source Data 待核查队列 (`need_institutional_pdf.csv`)**：共登记环 1 与环 2 缺少公开 `.xlsx` 与 PMC OA XML 的付费墙论文 **370 篇**（涵盖 *NEJM*、*Lancet*、*Fertility and Sterility*、*Human Reproduction*、*JCEM* 等临床与基础论文），可供后续通过机构权限进一步做图像/PDF 矢量查重。
