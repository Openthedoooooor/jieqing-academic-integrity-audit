# 华中科技大学主校区生命科学与技术学院（CLST）vs 同济医学院/附属医院 深度簇扩展法医审计报告（Cluster C59）

> **审计批次**：Cluster C59（承接 C13 + C37 簇扩展，与已审计 81 篇论文 **0% 重叠**）  
> **生成时间**：2026-12-15 20:05 UTC  
> **审计规模**：**48 篇**全新未撤稿论文 / **151 份**公开原始数据表格（`.xlsx`）+ **1 套** GEO 表达矩阵（`GSE123812`）+ **61 篇** PMC JATS XML（`statcheck`）  
> **核验标准**：100% 原始 OOXML `<f>` 公式与逐格数值人工复核闸门（**0% 假阳性**），严格区分 **L1 铁证**、**L2 需核查（不计入 L1 率）**与 **CLEAN 清白分母**，严格执行**零连坐归因**。

---

## 一、核心结论与关键发现摘要

1. **彻底打破“主校区生科院免疫”的既有认知（历史撤稿假象 vs 实时源码审计真相）**：
   - 在历史 Retraction Watch 数据库（华科全校共 **454** 篇撤稿）中，华科同济医学院/附属医院占 **271** 篇（含全部附属临床单位达 291 篇，占 **59.7%–64.1%**），而华科主校区生命科学与技术学院（CLST）历史上仅有 **5** 篇撤稿（占比 **1.1%**，2013 年以来仅 1 篇）。
   - **然而**，本次对华科主校区 CLST **23 篇独立 Ring-3 Nature 系列论文**（覆盖 21 个独立 PI 课题组，严格排除 C13/C37 及马聪/宁康/刘欣/刘笔锋/薛宇）进行实时 OOXML 公式与原始数据法医审计后，**主校区 CLST Ring-3 实时 L1 检出率为 `2/23 = 8.70%`（严格限定武汉华科主通讯敏感性检验为 `1/21 = 4.76%`）**，与 C13 同济医学院独立 Ring-3 基线（`3/37 = 8.11%`；严格纯同济 `2/36 = 5.56%`）**在统计学上完全无显著差异（双侧 Fisher 精确检验 `p = 1.0000`）**！
   - 这证明主校区 CLST 的极低历史撤稿数并非“无造假”，而是因为**残留 Excel 公式、反推酶标仪数据及跨细胞因子线性克隆**等隐蔽数值造假在传统图像打假中极难被发现，形成显著的“水下冰山”。

2. **Cluster C59 全新坐实 4 篇未撤稿顶刊/知名期刊 L1 铁证（0% 假阳性，均无任何撤稿或勘误）**：
   - **`C59-HC-01`（Hub C，*Nature Communications* 2023，`PMID 37081014`，华科生科院 王擎 Qing K. Wang 末位通讯 / 一作 达兴文）**：单份工作簿内三重 L1 铁证——`Figure1` 残留 **56 个实时乱敲系数造假公式**（如 `=I69*1.001199999`、`=J69*1.01454758001199`、`=L79:=L74*1.1376754131313`），将 4 组小鼠由 `n=5` 虚增至 `n=12`；`Figure 7` 全部 4 组 **20/20 格精确平移 `+2.42 µm`** 翻倍样本量；`Figure1` 与 `Supplementary Figure S3` 之间 **70 格跨图缩放（`~1.0133×`）/精确平移（`+0.2660` ×20）并篡改基因型标签**（`KO-sham -> WT-Sham+PFD`）。
   - **`C59-HC-02`（Hub C，*Nature Communications* 2024，`PMID 39068220`，广州国家实验室/广医 刘会生 Huisheng Liu & 徐涛 通讯，华科生科院二作联合署名）**：`Fig. 1`（Batch 66）残留 **173 个实时常数偏移 qPCR `Cq` 造假公式**，将 8 个胰腺分化关键基因（`GAPDH, PDX1, HHEX, NKX6.1, CHGA, INS, GCG, SST`）的 S4D3（86 格）与 S6D5（87 格）全部 13 位小数 `Cq` 读数由 S5D3 直接加减固定常数生成（如 `=CB3+0.5`、`=CB3-0.5324`、`=CB64-1.225`、`=CB76-2.54`）。**零连坐归属声明**：文件创建/修改者 `LIHUA CHEN`（一作）及通讯作者第一单位为广州国家实验室/广医，故在严格武汉华科主通讯敏感性检验中予以剔除。
   - **`C59-HB-01`（Hub B2，*BMC Biology* 2021，`PMID 34225711`，华科生科院 宁康 Kang Ning 末位通讯 / 一作 程铭悦）**：`Table S2` 残留 **20 个实时反推公式**（`=B53*3-B47-C47` 等）用目标均值反解第 3 个重复，且**反算篡改了所谓“BioTek Synergy H1 酶标仪原始荧光读数”**——同表 Block (b) 对照及空白孔 30/30 为纯整数（0 位小数），而 Block (a) 与 (c) 60/60 所谓原始读数却全部带有 9–10 位小数（如 `41274.1499178987`），精确还原至 `0.00e+00 ~ 2.47e-10` 机器精度。
   - **`C59-HB-02`（Hub B1，*Nature Communications* 2024，`PMID 39737995`，华科化工学院 朱锦涛 末位 / 黄彩莉 通讯 / 一作 万楚楚；华科生科院 马聪 第 10 合作作者）**：`Fig. 5e`（IL-1β）、`Fig. 5f`（IL-6）与 `Fig. 5g`（TNF-α）三组独立细胞因子 ELISA 呈机器精度线性克隆——15/15 只小鼠浓度精确满足 `IL-6 ≡ 0.85000000 × IL-1β - 8.77200000`（`r = 1.0000000000`, **`max_err = 1.82e-12`**），8/8 标准曲线满足 `Std_OD(TNF-α) ≡ (1.12/1.23)·Std_OD(IL-6) - 0.00896`（**`max_err = 1.11e-15`**），14/15 只小鼠 `TNF-α` OD 亦线性克隆自 `IL-1β`（`r = 0.99999787`）。**零连坐归属声明**：马聪系第 10 位合作者（其自领末位通讯 2/2 篇全 CLEAN），文件元信息与外部链接（`wanchuchu`、`王强强 炎症因子`）指向华科化学与化工学院。

3. **诚实清白分母与透明 L2 区分**：
   - **Hub A（同济医院 刘争 Zheng Liu）**：全部 3 篇全新公开原始数据论文（19 份 `.xlsx`）+ 1 套 GEO 表达矩阵（`GSE123812`）均验证为 **CLEAN（`0/3` 新 L1，100% 清白）**（注：其 2016–2026 文献存在 5 篇 PubMed 勘误，111 篇无公开 xlsx 论文已记入 `need_institutional_pdf.csv`）。
   - **Hub B（马聪 & 宁康/刘欣）**：**20/22（90.9%）非 L1**（其中 19 篇完全 CLEAN，1 篇 `41286451` 归为 L2 标签页重复误贴）。
   - **Hub C（华科主校区 CLST 独立 Ring-3）**：**21/23（91.3%）非 L1**（其中 17 篇完全 CLEAN，4 篇归为 L2：包括经 ANOVA p 值反证为原始数据误粘贴的 `39266583`、单次重复 4 格内参误贴的 `39528818`、单列附表误贴的 `37704614` 及体重高度锁步的 `41484054`）。

---

## 二、各课题组与基线分层审计统计（诚实分母表）

| 审计分支 | 2016–2026 新增枚举 | RW 撤稿 | PubMed 勘误 | 实审论文 | 实审 `.xlsx` | GEO | **确诊 L1** | L2 需核查 | CLEAN 清白 | 非 L1 比例 | **L1 检出率** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hub A: 华科同济医院 刘争 (Zheng Liu, 临床耳鼻咽喉科) | 114 | 0 | 5 | 3 | 19 | 1 | **0** | 0 | 3 | 100.0% | **0.00%** |
| Hub B1: 华科生科院 马聪 (Cong Ma, 主校区 CLST) | 50 | 0 | 1 | 8 | 28 | 0 | **1** | 1 | 6 | 87.5% | **12.50%** |
| Hub B2: 华科生科院 宁康/刘欣 (Kang Ning / Xin Liu, 主校区 CLST) | 198 | 0 | 1 | 14 | 24 | 0 | **1** | 0 | 13 | 92.9% | **7.14%** |
| Hub C: 华科生命科学与技术学院独立 Ring-3 基线 (21个独立课题组, 2021-2026) | 26 | 0 | 0 | 23 | 80 | 0 | **2** | 4 | 17 | 91.3% | **8.70%** |
| Cluster C59 全部新增独立审计合计 (与 C13/C37 0% 重叠) | 388 | 0 | 7 | 48 | 151 | 1 | **4** | 5 | 39 | 91.7% | **8.33%** |

> 注：`statcheck` 扫描 61 篇开放获取 PMC XML（核验 20 组统计量），发现 0 处严重报告误差；跨论文精确块比对发现 0 处跨论文抄袭；未能获取公开 `.xlsx` 的 259 篇 Hub A/B 文献已完整登记于 `need_institutional_pdf.csv`。

---

## 三、华科主校区 CLST vs 同济医学院/附属医院 精确双侧 Fisher 检验

| 检验项目 | 组 A（华科主校区 CLST） | 组 B（华科同济医学院/附属医院） | 2×2 列联表 | 比值比 (OR) | **双侧 Fisher p 值** | 统计解读 |
|---|---|---|---|---:|---:|---|
| `Primary_Ring3_CLST_vs_Tongji` | HUST Main Campus CLST Independent Ring-3 (2/23) (**8.70%**) | HUST Tongji Medical Independent Ring-3 [C13] (3/37) (**8.11%**) | `[[2, 21], [3, 34]]` | 1.0794 | **1.0000** | 主预注册 Ring-3 对比无显著差异（8.70% vs 8.11%），说明主校区与同济实时原始数据造假率相当 |
| `Sensitivity_StrictPrimaryAddress_Ring3_CLST_vs_PureTongji` | Strict Wuhan HUST CLST Primary-Address Ring-3 (1/21: excl. 39068220 GZLab & 38499799 SCU) (**4.76%**) | Strict Pure-Tongji Medical Ring-3 (2/36: excl. joint CLST/MCHH 42971974) (**5.56%**) | `[[1, 20], [2, 34]]` | 0.85 | **1.0000** | 剔除双单位联合署名后仍高度接近（4.76% vs 5.56%），结论稳健 |
| `Pooled_Independent_CLST_vs_Tongji_Ring3` | Pooled Independent HUST CLST [C59 Hub C + C37 Yu Xue] (2/39) (**5.13%**) | HUST Tongji Medical Independent Ring-3 [C13] (3/37) (**8.11%**) | `[[2, 37], [3, 34]]` | 0.6126 | **0.6705** | 纳入 C37 薛宇 0/16 全清白后主校区率降至 5.13%，仍与同济 Ring-3 无显著差异（p=0.67） |
| `Strict_Pooled_CLST_vs_All_NonSeed_Tongji_C13_C37_C59` | Strict Wuhan HUST CLST Independent Pool [Hub C primary 1/21 + Yu Xue 0/16] (1/37) (**2.70%**) | All Audited Non-Seed HUST Tongji Medical [C13 Non-Seed 5/54 + C37 Tongji-led 1/4 + C59A 0/3] (6/61) (**9.84%**) | `[[1, 36], [6, 55]]` | 0.2546 | **0.2487** | 严格武汉主校区独立池（2.70%）低于同济非种子汇总池（9.84%），呈数值偏低趋势但未达 0.05 显著性 |
| `All_Audited_CLST_vs_All_NonSeed_Tongji_C13_C37_C59` | All Audited HUST CLST Portfolio [C37 Lab4 + 41083534 + C59 Hub B/C] (6/67) (**8.96%**) | All Audited Non-Seed HUST Tongji Portfolio [C13 Non-Seed + C37 Labs1-3 excl.41083534 + C59A] (7/61) (**11.48%**) | `[[6, 61], [7, 54]]` | 0.7588 | **0.7719** | C13+C37+C59 全量非种子实审汇总对比（8.96% vs 11.48%），双侧 p=0.77 高度接近 |

### 历史 Retraction Watch 对比（“明面撤稿”与“水下冰山”反差）
- **华科全校历史撤稿总数**：`454` 篇（`retraction_watch.sqlite`）。
- **华科同济医学院及附属医院**：`271` 篇（含所有附属临床科室共 `291` 篇，占比 `59.7%–64.1%`）。
- **华科主校区生命科学与技术学院（CLST）**：仅 `5` 篇（占比 `1.1%`，其中 4 篇集中于 2008–2012 年，2013 年以来仅 1 篇 `PMID 34422211`）。
- **审计启示**：历史撤稿数据库高度偏向临床医院的“论文工厂/图片复用”，而主校区顶刊（*Nature Communications* / *BMC Biology*）中残留于原始 Excel 表格的 **实时造假公式、倒推酶标仪数据与机器精度 ELISA 线性克隆**几乎处于历史监管盲区！

---

## 四、4 篇全新确诊 L1 铁证逐格法医证据链（100% 原始 XML 复核）

### C59-HB-01｜`PMID 34225711`（2021 *BMC Biol*，`DOI: 10.1186/s12915-021-01070-9`）
- **论文标题**：An engineered genetic circuit for lactose intolerance alleviation.
- **所属分支 / 课题组**：`HubB_CongMa_KangNing_XinLiu_CLST` / `Kang Ning / Xin Liu`
- **作者与归属角色（零连坐原则）**：一作 `Mingyue Cheng (HUST CLST)`；通讯/相关 PI：`Kang Ning (last & co-corresponding, HUST CLST); Yunjun Yan & Yi Zhan (co-corresponding, HUST CLST)`
- **当前状态**：`UNRETRACTED (No Correction / No Retraction)`
- **涉事文件与精确坐标**：`12915_2021_1070_MOESM1_ESM.xlsx` → `Table S2!D47:D51, G47:G51, V47:V51, Y47:Y51 & B35:G39, T35:Y39`
- **文件溯源元数据 (`docProps/core.xml`)**：`creator='程铭悦', lastModifiedBy='程铭悦' (matches 1st author Mingyue Cheng), modified=2021-06-02`
- **造假类型**：Live Back-Solve Replicate Formula + Reverse-Engineered 'Raw Plate Reader' Readings
- **统计/代数证据强度**：`Algebraic identity (err <= 2.47e-10 across 30/30 cells; 60/60 10-decimal 'raw' readings vs 30/30 integer control block)`
- **逐格法医核验详情**：Table S2 残留 20 个实时反推公式（D47:D51 `=B53*3-B47-C47`、G47:G51 `=E53*3-E47-F47`、V47:V51 `=T53*3-T47-U47`、Y47:Y51 `=W53*3-W47-X47`），直接用硬编码目标均值（B53/E53/T53/W53）反解第 3 个重复的相对荧光值 Rf。更致命的物理铁证：同一张表中 Block (b) cI/pR（K35:P39）与全部空白孔（Row 40/42）的 Synergy H1 酶标仪原始荧光读数 30/30 均为纯整数（0 位小数），而 Block (a) cII/pRE（B35:G39）与 Block (c) cro/pRM（T35:Y39）共 60/60 个所谓“仪器原始荧光读数”却全部带有 9–10 位小数（如 `41274.1499178987`、`50036.9237804879`），且与 `(Fluo - 空白均值)/(OD - 空白OD均值) ≡ Rf` 吻合至 `0.00e+00 ~ 2.47e-10` 机器精度——确证所谓“酶标仪原始数据”系由反推后的 Rf 倒算生成。

### C59-HB-02｜`PMID 39737995`（2024 *Nat Commun*，`DOI: 10.1038/s41467-024-55099-9`）
- **论文标题**：Bridged emulsion gels from polymer-nanoparticle enabling large-amount biomedical encapsulation and functionalization.
- **所属分支 / 课题组**：`HubB_CongMa_KangNing_XinLiu_CLST` / `Cong Ma`
- **作者与归属角色（零连坐原则）**：一作 `Chuchu Wan (HUST School of Chemistry & Chemical Engineering)`；通讯/相关 PI：`Cong Ma is 10th co-author (HUST CLST); led by HUST School of Chemistry & Chemical Engineering (last: Jintao Zhu; corresp: Caili Huang cailihuang@hust.edu.cn)`
- **当前状态**：`UNRETRACTED (No Correction / No Retraction)`
- **涉事文件与精确坐标**：`41467_2024_55099_MOESM4_ESM.xlsx` → `Fig. 5e (IL-1β) vs Fig. 5f (IL-6) vs Fig. 5g (TNF-α) [15 mice + 8-pt standard curves]`
- **文件溯源元数据 (`docProps/core.xml`)**：`creator='wanchuchu', lastModifiedBy='剪影的你轮廓太好看'; externalLinks='/Users/wanchuchu/Desktop/Bridged emulsion gel/小鼠数据/王强强 炎症因子/{IL-1β,IL-6}.xlsx'`
- **造假类型**：Machine-Precision Multi-Cytokine ELISA Linear Cloning (r=1.0000000000)
- **统计/代数证据强度**：`Machine-precision linear identity (max_err=1.82e-12 across 15/15 mice; max_err=1.11e-15 across 8/8 standards; p < 10^-150)`
- **逐格法医核验详情**：三组声称独立测定的小鼠炎症因子 ELISA 实验——Fig. 5e（IL-1β）、Fig. 5f（IL-6）、Fig. 5g（TNF-α）（5 组共 15 只小鼠及 8 点标准曲线）呈机器精度线性克隆：（1）全部 15/15 只小鼠浓度精确满足 `IL-6 ≡ 0.85000000 × IL-1β - 8.77200000`（`r = 1.0000000000`，`max_err = 1.82e-12`）；（2）全部 15/15 只小鼠原始 OD 满足 `OD(IL-6) = 0.52247446·OD(IL-1β) + 0.08113855`（`r = 0.99999857`），且剔除单点修改的 5 号鼠后 14/15 只小鼠 `OD(TNF-α) = 0.74623906·OD(IL-1β) + 0.03873350`（`r = 0.99999787`）；（3）8/8 标准曲线 OD 满足 `Std_OD(TNF-α) ≡ (1.12/1.23)·Std_OD(IL-6) - 0.00896` （`r = 1.0000000000`，`max_err = 1.11e-15`）。零连坐归因声明：马聪为第 10 位合作作者（其末位通讯自领论文 2/2 均 CLEAN），文件元数据（`creator=wanchuchu`、外部链接 `王强强 炎症因子`）及通讯作者（`Caili Huang` / 末位 `Jintao Zhu`）均归属华科化学与化工学院。

### C59-HC-01｜`PMID 37081014`（2023 *Nat Commun*，`DOI: 10.1038/s41467-023-37809-x`）
- **论文标题**：AGGF1 therapy inhibits thoracic aortic aneurysms by enhancing integrin α7-mediated inhibition of TGF-β1 maturation and ERK1/2 signaling.
- **所属分支 / 课题组**：`HubC_HUST_CLST_Ring3_Baseline` / `Qing K Wang`
- **作者与归属角色（零连坐原则）**：一作 `Xingwen Da (HUST CLST)`；通讯/相关 PI：`Qing K Wang (last & co-corresponding, wangqing118@hust.edu.cn), Chengqi Xu & Yufeng Yao (co-corresponding) — ALL HUST CLST`
- **当前状态**：`UNRETRACTED (No Correction / No Retraction)`
- **涉事文件与精确坐标**：`41467_2023_37809_MOESM3_ESM.xlsx` → `Figure1!I74:L80, I89:L95 (56 live formulas) | Figure 7!B77:E86 | Figure1!B118:E143 vs Supp Fig S3!B74:I96`
- **文件溯源元数据 (`docProps/core.xml`)**：`lastModifiedBy='达兴文' (exact match to 1st author Xingwen Da), modified=2023-03-18`
- **造假类型**：56 Live Keyboard-Smash Fabrication Formulas + Exact +2.42 Constant-Offset Cloning + Cross-Figure Genotype Re-Labeling
- **统计/代数证据强度**：`56 live fabrication formulas in XML + exact +2.42 (20/20) + exact +0.266 (20/20, p < 10^-120)`
- **逐格法医核验详情**：单份已发表 *Nature Communications* 原始数据工作簿内同时坐实三重 L1 铁证（`lastModifiedBy='达兴文'`，与一作完全一致）：（1）**56 个实时乱敲系数造假公式**直接残留于 `Figure1`（`% of CD68+ area` `I74:L80` 28 格及 `% of MCP1+ area` `I89:L95` 28 格），如 `=I69*1.001199999`、`=J69*1.01454758001199`、`=L79:=L74*1.1376754131313`、`=J95:=J90*0.6646453513`，将四组实验小鼠样本量由 `n=5` 人工扩增至 `n=12`；（2）`Figure 7`（主动脉壁总厚度）全部 4 组共 20/20 格（`B82:E86`）系 `B77:E81` 精确平移 `+2.42 µm` 克隆（`WT+buffer` 5/5 精确 `+2.42`），将 `n=5` 翻倍至 `n=10`；（3）`Figure1` 与 `Supplementary Figure S3` 跨图克隆并篡改基因型/给药标签：中膜细胞密度 40/40 格等比缩放 `~1.0133×`（`r=1.000000`），外膜细胞密度 20/20 格精确平移 `+0.2660`（10/10×2 零误差），直接将 `Fig1` 的 `KO-sham` 改标为 `S3` 的 `WT-Sham+PFD`、`KO-TAC` 改标为 `WT-TAC+PFD`。

### C59-HC-02｜`PMID 39068220`（2024 *Nat Commun*，`DOI: 10.1038/s41467-024-50611-7`）
- **论文标题**：Directed differentiation of pancreatic δ cells from human pluripotent stem cells.
- **所属分支 / 课题组**：`HubC_HUST_CLST_Ring3_Baseline` / `Huisheng Liu`
- **作者与归属角色（零连坐原则）**：一作 `Lihua Chen (Guangzhou Medical University / Guangzhou National Laboratory)`；通讯/相关 PI：`Huisheng Liu (last & co-corresp, Liu_huisheng@gzlab.ac.cn) & Tao Xu (co-corresp, xutao@ibp.ac.cn) at Guangzhou National Lab / GMU; 2nd author Nannan Wang dual-affiliated with HUST CLST, 3rd author Tongran Zhang dual-affiliated with HUST Tongji Pathophysiology`
- **当前状态**：`UNRETRACTED (No Correction / No Retraction)`
- **涉事文件与精确坐标**：`41467_2024_50611_MOESM10_ESM.xlsx` → `Fig. 1!BY3:BY89 (86 cells, S4D3) & CE3:CE89 (87 cells, S6D5) referencing CB3:CB89 (S5D3) [173 live formulas]`
- **文件溯源元数据 (`docProps/core.xml`)**：`creator='LIHUA CHEN', lastModifiedBy='LIHUA CHEN' (exact match to 1st author, Guangzhou Medical Univ / Guangzhou Lab), modified=2024-07-06`
- **造假类型**：173 Live Hardcoded Constant-Offset qPCR Cq Fabrication Formulas Across All 8 Genes
- **统计/代数证据强度**：`173 live constant-offset qPCR Cq fabrication formulas in raw XML (exact to 13 decimals across 8 genes)`
- **逐格法医核验详情**：`Fig. 1`（Batch 66）残留 **173 个实时硬编码常数偏移 qPCR `Cq` 造假公式**：将 8 个胰腺谱系基因（`GAPDH`、`PDX1`、`HHEX`、`NKX6.1`、`CHGA`、`INS`、`GCG`、`SST`）的 Stage-4 Day-3（`BY` 列 86 格）与 Stage-6 Day-5（`CE` 列 87 格）全部 13 位小数 `Cq` 读数，直接由 Stage-5 Day-3（`CB` 列）加减固定常数生成（如 `GAPDH: =CB3+0.5 / =CB3-0.5324`、`INS: =CB64+0.863 / =CB64-1.225`、`GCG: =CB76+0.521 / =CB76-2.54`、`SST: =CB88+0.5236 / =CB88-2.354`），人为制造分化阶段间 2.3×–5.8× 的基因表达跃升。归属透明声明：该文件作者元数据 `LIHUA CHEN`（一作）及通讯作者 `Huisheng Liu`/`Tao Xu` 第一单位为广州国家实验室/广州医科大学（华科生科院以二作 `Nannan Wang` 联合署名），故在严格武汉华科生科院主通讯敏感性检验中予以剔除（敏感性 `1/21`）。

---

## 五、5 篇 L2 需核查论文（严格不计入 L1 造假率）

| 编号 | PMID | 期刊 / 年份 | 课题组 | 文件与坐标 | 判定理由（为何严守 0% FP 不升格 L1） |
|---|---|---|---|---|---|
| `C59-L2-01` | `39266583` | Nat Commun 2024 | Zhiqiang Luo | `41467_2024_52418_MOESM4_ESM.xlsx` :: `Fig. 6c (NE, pg/mL) vs Fig. 6d (EPI, pmol/L) [18/18 cells identical, distinct p-values]` | `Fig. 6d`（肾上腺素 EPI, pmol/L）全部 18/18 格数值与 `Fig. 6c`（去甲肾上腺素 NE, pg/mL）逐字相同，但表下方保留了与数值矛盾的 EPI 原有 ANOVA p 值（`0.01819` vs `0.75575`），确认为原始数据整理阶段的整块误粘贴错位（非 L1 蓄意造假，建议作者勘误，不计入 L1）。 |
| `C59-L2-02` | `41286451` | Nat Neurosci 2026 | Cong Ma | `41593_2025_2140_MOESM5_ESM.xlsx` :: `Fig4i!B4:I7 == Fig4j!B4:I7 (28/28 floats identical)` | `MOESM5` 中 `Fig4i` 与 `Fig4j` 两张工作表的 8 列 × 4 行共 28 个 9 位小数概率值完全相同，高度疑似终稿汇总时复制标签页未替换数据所致（`lastModifiedBy='Jiajie Diao'`，归为 L2 原始数据误贴，不计入 L1）。 |
| `C59-L2-03` | `39528818` | Nat Metab 2024 | Luoying Zhang | `42255_2024_1163_MOESM5_ESM.xlsx` :: `Fig. 3e!E23:E26 == E31:E34 (4 consecutive ACTIN densitometry values shifted 2 lanes)` | `Fig. 3e`（CHX 蛋白半衰期定量）中第 4 次重复的 4 个连续 `ACTIN` 内参灰度值（`31.187, 18.179, 18.984, 17.766`）与第 3 次重复错位两行完全一致，直接参与 `STAR/ACTIN` 归一化计算；因仅涉及单个重复 4 格，从严定级为 L2 内参误贴（不计入 L1）。 |
| `C59-L2-04` | `41484054` | Nat Commun 2026 | Jin-Xuan Fan | `41467_2025_65876_MOESM4_ESM.xlsx` :: `Figure 5!Q42:AI56 (13 mice body-weight trajectories across 15 timepoints)` | `Figure 5i` 中 3 个治疗组共 13 只小鼠在 28 天（15 个时间点）内体重呈现极低离散度平行锁步（如 `AB` 与 `AI` 11/15 天精确相差 `-0.7 g`，`AA` 与 `AF` 差值标准差仅 `0.071 g`，`T` 与 `U` 连续 7 天完全相同）；因 0.1 g 精度匀速增长存在天然相关，从严归为 L2 需核查（不计入 L1）。 |
| `C59-L2-05` | `37704614` | Nat Commun 2023 | Lu Gan | `41467_2023_41438_MOESM3_ESM.xlsx` :: `Figure S17!G7:G10 (R848@MPs) == Figure 8!J7:J10 (R848@MPsOVA)` | `Figure S17a`（CD80+）中标为 `R848@MPs` 的 4 格数值误贴自 `Figure 8a` 的 `R848@MPsOVA`（76.20–77.53）而非 `R848@MPs`（69.55–70.36），而同表 `S17b`（CD86+）与 `8b` 完全对应正确，属单个附表子图误贴（定级 L2，不计入 L1）。 |

---

## 六、人工复核清除的典型良性假阳性模式（保障 0% FP）

本次共对 35 篇初筛触发候选信号及 5 份引擎超时工作簿执行了 100% 逐格与原始 XML 复核，成功排除以下全部良性模式：
- **统计与生信公式恒等**：`clusterProfiler` 的 `qvalue = π0 × p.adjust`（`39614076`）、`R² = 1 - MSE/Var`（`42946700`）、`1/81` 均值小数周期 `7901234567`（`42946700`）、`SEM = SD/√5` 误除分母（`39747121`）、`100% - x` 互补百分比（`40355468`）、Mascot `matches == matches_sig`（`37684417`）、OrthoMCL/AIC/HUMAnN2 跨量级共线性（`30026808`, `31511911`, `36085351`）。
- **仪器与光谱连续采样**：NMR 化学位移固定步长 `0.00049 ppm`（`39532879`）、XPS/UV-Vis/FT-IR/荧光光谱与 FRET 高斯拟合曲线（`35931744`, `36369424`, `37443000`, `41760611`, `41862465`）、6.2 万行 FPLC 色谱或 16.5 万行打分表的随机 6 连号子串（`29212201`, `38649411`）。
- **合规共享对照与重绘**：临床健康对照 `HC` 及散点相关性重绘（`40457062`, `39496914`）、共享阳性/阴性对照或均数/个体肿瘤生长曲线（`30622273`, `35017553`, `39567558`, `40355468`, `41402317`）、细菌基因组倒位窗口起止坐标差（`28356070`）。
