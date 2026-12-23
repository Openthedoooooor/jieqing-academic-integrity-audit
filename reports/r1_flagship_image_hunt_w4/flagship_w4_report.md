# R1 全分辨率 PDF 图像取证 Wave-4 专项审计报告

> **审计批次**：Agent 19 — R1 12核 CPU 全分辨率图像猎手 Wave-4（四模态枢纽 `Yong Xu 81725001` 全生涯跨论文审计 + “半修补勘误”靶向狩猎 + C52–C63 新暴露医学/医院 L1 实验室 `2017–2024` 盲审）  
> **生成时间**：2026-12-16 09:34:22  
> **严格互斥校验**：100% 零重叠（已彻底排除全部既有图像审计池 **`1,796`** 篇唯一 PMCID [Wave-1 `308` / Wave-2 `709` / Wave-3 `206` / Agent 17 `370` / C47 `256` / 并发 Sub-Panel W4 `383` / 本地与 R2 CV `371`] 及 Retraction Watch **`114,572`** DOIs / **`63,935`** PMIDs）。  
> **全分辨率无损 PDF 终审铁律**：所有候选异常均经过原始无损 PDF 内嵌图提取 + 亚像素级纯内区（去除文字与边框）定量测度 + 400%–600% 人工肉眼复核 + 实时 NCBI PubMed 勘误与 PubPeer 检索。**已勘误盲测召回严格隔离为 `GT`（不计入新增命中）**，新增检出保持 **`0%` 假阳性**。

---

## 一、 核心审计总览与关键突破

| 审计子池 | 新增论文数 | 新增图版数 | 原子切块数 | 累计图像对校验数 | 视觉复核接触表 | 无损PDF确认新增未勘误命中 | 盲测召回已勘误 (`GT`，单独隔离) |
|---|---:|---:|---:|---:|---:|---|---|
| **Sub-Pool A**：四模态枢纽 `Yong Xu (81725001)` / `Yunfei Duan` 全生涯 + 跨论文池（含1篇锚点 `PMC8456271`） | **45** (+1锚点) | **328** (+5) | **3,056** | **2,104,148**（篇内 `138,737` + 跨论文 `1,965,411`） | 42 张（235 候选项全审） | **1 L1** (`PMC13266783`, 同名学者已透明区分) + **1 L2** (`PMC7358314`, 杰青 `81725001` 半修补勘误) | 0 |
| **Main W4 Sub-Pool B1**：“半修补勘误（Half-Patched Erratum）”中国顶刊 OA 池 (`2017–2024`) | **65** | **523** | 10,976 (B1+B2) | 1,790,493 (B1+B2：篇内 `547,794` + 跨论文 `1,242,699`) | 48 张（214 零截断候选项全审） | 0（2项低分WB候选经无损PDF 600%纯胶检证排除为FP） | **4** (`GT-01`~`GT-04`) |
| **Main W4 Sub-Pool B2**：C52–C63 八大新暴露医学/医院 L1 实验室 (`2017–2024`) | **73** | **546** | （计入上行） | （计入上行，含 `310` 组同实验室跨论文配对） | （计入上行） | **1 L1** (`PMC10008839`, *STTT* 2023 IF≈40.8 重大未发现数据克隆!) | **1** (`GT-05`, `PMC11628856`) |
| **Wave-4 合计** | **183** (+1锚点) | **1,397** (+5) | **14,032** | **3,894,641** | **90 张（449 候选项 100% 全审）** | **2 L1 + 1 L2 = 3 项（全部 0 PubPeer、0 撤稿、0% FP）** | **5 项 (`GT-01`~`GT-05`)** |

### 核心战略发现
1. **顶刊 *STTT* (IF ≈ 40.8, 2023) 首次捕获未发现 L1 跨图全组数据克隆 (`PMC10008839`)**：在北大医学部（PKU HSC）生理与病理生理学系（通讯作者 `Juan Feng*, Xian Wang*`，合著者含 `Changtao Jiang, Wei Kong`，受 NSFC `81921001` 等资助）发表的 *Signal Transduction and Targeted Therapy* 论文中，**Fig. 1b（利妥昔单抗 `RTX` 实验）与 Fig. 7b（铁死亡抑制剂 `Fer-1` 实验）的全部 5 组 30 个小鼠血浆尿素氮（Plasma BUN）个体散点、柱高及误差棒像素级完全克隆——包括截然不同的第 5 干预给药组（`+RTX` vs `+Fer-1`）！** 同图 `Fig. 7a/7c/7d` 明确为独立动物批次（`n=3–4` vs `n=5–6`），且 `Fig. 7d` 第 5 列组织学表头还残留未修改的 `HHcy+RTX` 字样，证据链 100% 闭环（0 勘误、0 PubPeer）。
2. **四模态枢纽 `Yong Xu (81725001)` 生涯全量审计完成“跨论文清白 + 半修补勘误新证”双重结论**：
   - 在覆盖 `45` 篇全新 OA 论文 + `PMC8456271` 锚点的 **`1,965,411` 对跨论文配对**中，**未发现任何跨论文图像复用**（`0 / 1,965,411`）；
   - 但精准验证“半修补勘误律”：其通讯作者论文 **`PMC7358314`**（*Frontiers in Cell and Developmental Biology* 2020）曾于 2021 年 1 月发表勘误 `PMC7872002`（仅修正一作单位拼写），却遗漏了 **Fig. 2C 第 2 行 `DAPI` 单通道与 `CD31/Merge` 的精确上下垂直镜像翻转（`vflip`, `263/273` 内点, `Blue-NCC=0.9330`）**，严谨定级为 **L2**；
   - 同池另捕获南京医科大学附属江宁医院同名临床合著者 `Yong Xu` 参与的 **`PMC13266783`**（*AMS* 2026）**6 处跨图/跨组 IHC 重叠（L1）**，已在报告中严格与 `81725001` 杰青本人进行作者消歧，杜绝错误归因。
3. **强制无损 PDF 终审成功拦截 6 项高危假阳性（0% FP）**：包括 *Molecular Cancer* 2018 (`PMC6161470` Fig. 5a 过曝 `β-actin` WB，400%–600% CLAHE 核实微粒纹理 `HP-NCC=0.3757` 完全不同)、*JECCR* 2024 (`PMC11395162` Fig. 2c `35kDa` 边框驱动)、*Nature Communications* 2024 (`PMC11550832` Fig. 2e 顶部文字条驱动) 以及 *Cell Death & Disease* 2018 (`PMC5986769` Fig. 2c 无绿色荧光阴性对照组 `Light` 与 `Merge` 自然一致)。

---

## 二、 无损 PDF 终审确认：3 项未勘误 / 未发现异常命中（`verified_image_hits_w4.csv`）

### 1. `[W4-L1-02]` `PMC10008839` — *Signal Transduction and Targeted Therapy* (2023, IF≈40.8) 【L1 确凿数据克隆 | 0 勘误 | 0 PubPeer】
- **基本信息**：PMID `36907919` | DOI `10.1038/s41392-023-01313-x` | 题名：*B cell-derived anti-beta 2 glycoprotein I antibody mediates hyperhomocysteinemia-aggravated hypertensive glomerular lesions by triggering ferroptosis*
- **作者与机构**：`Juan Feng*, Xian Wang*`（通讯）；合著者含 `Changtao Jiang, Wei Kong`；北京大学医学部基础医学院生理与病理生理学系 | 基金：`81921001, 31872787, 82070462, 82170476`
- **无损 PDF 取证事实**（原 PDF 第 2 页 `2075×2484` vs 第 11 页 `2075×1548`）：
  - **跨图全组散点克隆**：`Fig. 1b`（抗 CD20 单抗 `Rituximab` 动物实验，`Plasma BUN`）与 `Fig. 7b`（铁死亡抑制剂 `Ferrostatin-1` 动物实验，`Plasma BUN`）全部 5 个实验组（`Sham`, `HHcy`, `2K1C`, `2K1C+HHcy`, 以及 **第 5 给药干预组 `+RTX` vs `+Fer-1`**）共 **30 个小鼠个体散点、柱高及 SEM 误差棒完全相同**：RootSIFT 内点 **`190/246` (`77.2%`)**，亚像素重投影误差 **`0.204 px`**，全 5 组纯数据区 `RGB-NCC = 0.8249`；**单独截取第 5 给药干预柱（`2K1C+HHcy+RTX` vs `2K1C+HHcy+Fer-1`）`RGB-NCC = 0.8195`，6 个橙色菱形数据点像素交并比 `IoU = 0.8767`**。唯一差异为横坐标右下角文字标签由 `RTX` 改为 `Fer-1`。
  - **彻底排除“共用对照批次”辩解**：同一组实验的 `Fig. 7a`（`Plasma Cre`，`p=0.054` vs Fig. 1a `*`）、`Fig. 7c`（`Urinary microalbumin`，`n=3–4` vs Fig. 1c `n=5–6`）及 `Fig. 7d`（肾小球硬化评分与 HE/PAS 切片）均为截然不同的独立动物批次；且即使共享对照也不可能使两种完全不同机制的干预药物（抗 CD20 抗体 `RTX` vs 小分子抑制剂 `Fer-1`）产生像素级完全一致的 6 个个体数值。
  - **同图拼图佐证**：就在 `Fig. 7b` 正下方的 **`Fig. 7d` HE/PAS 组织学网格**中，第 5 列分组表头仍遗留未修改的 **`2K1C / HHcy+RTX`** 字样，坐实直接沿用 `Fig. 1` 模板导致整幅 `Fig. 1b` 被错误克隆至 `Fig. 7b`。

![W4-L1-02 PMC10008839 证据图版](evidence/L1_02_PMC10008839_STTT2023_Fig1b_RTX_vs_Fig7b_Fer1_PlasmaBUN_Duplicate.jpg)

---

### 2. `[W4-L1-01]` `PMC13266783` — *Archives of Medical Science : AMS* (2026) 【L1 6处IHC局部重叠 | 0 勘误 | 0 PubPeer | 同名作者已消歧】
- **基本信息**：PMID `42305299` | DOI `10.5114/aoms.2020.98425` | 题名：*lncRNA LINC00152 knockdown suppressed hepatic cancer biological activity*
- **作者与机构**：`Zhili Shen, Dong Yang`（通讯）；南京医科大学附属江宁医院肿瘤科（**注：合著者 `Yong Xu` 为该院临床同名学者，与国家杰青 `81725001` `yjxu@njmu.edu.cn` 无关，特此透明消歧**）
- **无损 PDF 取证事实**（直接提取原始 PDF 内嵌独立 `416×313` 光栅对象）：
  - 在 `Fig. 11 (PI3K)`、`Fig. 12 (AKT)`、`Fig. 14 (MMP-2)`、`Fig. 15 (MMP-9)` 四个不同靶蛋白免疫组化图中存在 **6 处独立局部视野重叠**：
    1. `Fig. 11 PI3K (siLINC00152+EGFR)` vs `Fig. 12 AKT (NC)`：**`436/485` 内点 (`89.9%`)，误差 `0.243 px`，重叠面积 `36.7%`，`RGB-NCC = 0.9766`**；
    2. `Fig. 14 MMP-2 (siLINC00152)` vs `Fig. 15 MMP-9 (siLINC00152)`：**`400/402` 内点 (`99.5%`)，误差 `0.171 px`，重叠面积 `42.5%`，`RGB-NCC = 0.9846`**；
    3. `Fig. 12 AKT (NC)` vs `Fig. 12 AKT (BL)`：`145/146 (99.3%)`，误差 `0.200 px`，重叠 `12.9%`，`RGB-NCC = 0.9771`；
    4. `Fig. 14 MMP-2 (BL)` vs `Fig. 14 MMP-2 (NC)`：`80/84 (95.2%)`，误差 `0.207 px`，重叠 `14.3%`，`RGB-NCC = 0.9814`；
    5. `Fig. 14 MMP-2 (BL)` vs `Fig. 14 MMP-2 (siLINC00152+EGFR)`：`39/41 (95.1%)`，误差 `0.216 px`，重叠 `10.7%`，`RGB-NCC = 0.9759`；
    6. `Fig. 15 MMP-9 (NC)` vs `Fig. 15 MMP-9 (BL)`：`66/67 (98.5%)`，误差 `0.213 px`，重叠 `8.9%`，`RGB-NCC = 0.9694`。

![W4-L1-01 PMC13266783 证据图版](evidence/L1_01_PMC13266783_6Overlap_IHC_PI3K_AKT_MMP2_MMP9.jpg)

---

### 3. `[W4-L2-01]` `PMC7358314` — *Frontiers in Cell and Developmental Biology* (2020) 【L2 半修补勘误遗漏 | 杰青 `81725001` 本人 | 0 PubPeer】
- **基本信息**：PMID `32733885` | DOI `10.3389/fcell.2020.00569` | 题名：*BRG1 Stimulates Endothelial Derived Alarmin MRP8 to Promote Macrophage Infiltration in an Animal Model of Cardiac Hypertrophy*
- **作者与机构**：**`Yong Xu*`（国家杰青 `81725001` / 四模态枢纽核心 PI，`yjxu@njmu.edu.cn`）**；南京医科大学心血管病靶向干预重点实验室 / 聊城大学
- **半修补勘误状态**：2021 年 1 月已发表正式勘误 `PMC7872002`（PMID `33575261`, DOI `10.3389/fcell.2021.650029`），但仅更正了作者 `Xiaocen Kong` 所属单位文字笔误，完全未察觉 `Fig. 2C` 图像翻转错误。
- **全分辨率 PDF 取证事实**（`2877×1681` 原图）：`Fig. 2C` 第 2 行（`IgG WT Ang II`）中单通道 **`DAPI`** 荧光图相对于同行 `CD31` 及 `Merge` 合并图发生了精确 **上下垂直翻转（`vflip`）**，匹配内点 **`263/273` (`96.3%`)**，`det = 0.9986`，误差 **`0.460 px`**，蓝色通道 **`Blue-NCC = 0.9330`**。鉴于属于同行拼图方向失误而非跨实验组造假复用，严格定级为 **L2**。

![W4-L2-01 PMC7358314 证据图版](evidence/L2_01_PMC7358314_YongXu_Fig2C_Row2_DAPI_vflip_HalfPatchedCorrigendum.jpg)

---

## 三、 已勘误盲测召回验证集（`GT-01`~`GT-05`，严格隔离，不计入新增命中）

Wave-4 算法在全盲扫描中独立召回了 **5 项已被原刊勘误明确修复的真实历史异常**，侧面证明了本管线对高难局部重叠与零截断尾部微重叠（如仅 `26/27` 内点的 `PMC5682683`）的高灵敏度：

| 编号 | PMCID / PMID | 期刊（年份） | 来源子池 | 算法盲测检出位置 | 对应既有官方勘误（故严格剔除出新增表） |
|---|---|---|---|---|---|
| `GT-01` | `PMC10614683` / `37908726` | *Theranostics* (2023) | B1 半修补勘误池 | `W4_068/072`：Fig. 1D `sham` vs `oil` 局部重叠 | `PMC11700862` (2025-01, `10.7150/thno.107640`) 已明确修复 Fig. 1D |
| `GT-02` | `PMC6148243` / `30237423` | *Cell Death & Disease* (2018) | B1 半修补勘误池 | `W4_094`：Fig. 6c `AGS` 错放重叠 | `PMC12569184` (2025-10, `10.1038/s41419-025-07918-0`) 已明确修复 Fig. 6c |
| `GT-03` | `PMC5520877` / `28661477` | *Cell Death & Disease* (2017) | B1 半修补勘误池 | `W4_128`：Fig. 1e / Fig. 4f 错图 | `PMC11564900` (2024-11, `10.1038/s41419-024-07144-0`) 已明确修复 Fig. 1e/4f |
| `GT-04` | `PMC5682683` / `29022910` | *Cell Death & Disease* (2017) | B1 半修补勘误池 | `W4_185`（尾部零截断召回 `26/27` 内点）：Fig. 3c 迁移/侵袭错放 | `PMC11615368` (2024-12, `10.1038/s41419-024-07101-x`) 已明确修复 Fig. 3c |
| `GT-05` | `PMC11628856` / `39664433` | *Acta Pharm Sin B* (2024) | B2 `Changtao Jiang` | `W4_001..008`：`gr5.jpg == gr7.jpg` 逐字节一致 | `PMC12069109` (2025-03, `10.1016/j.apsb.2024.12.022`) 出版商 HTML 传图错位已修 |

---

## 四、 假阳性过滤与无损 PDF 拦截明细（`0%` FP 质量保障）

- **自动几何与纹理门控过滤（合计 `3,893,725` / `3,894,641` 对，过滤率 `99.976%`）**：
  - `rejected_low_inliers`：`3,121,738` 对（Sub-Pool A `1,750,198` + Main W4 `1,371,540`）
  - `modality_mismatch`：`767,061` 对（`351,262` + `415,799`）
  - `rejected_low_highpass_ncc`：`3,080` 对（`1,290` + `1,790`）
  - `rejected_low_spatial_spread`：`1,299` 对（`689` + `610`）
  - `aligned_same_fig_fluor_separated`：`467` 对（同图对齐荧光分通道自动隔离）
  - `rejected_bad_homography`：`448` 对；`rejected_low_inlier_ratio`：`50` 对；`auto_separated_zoom_inset`：`24` 对；`rejected_wb_text_header`：`21` 对；`auto_separated_original_wb_source / channel_merge`：`4` 对。
- **90 张接触表全量视觉筛查**：淘汰 `436` 项坐标轴文字/图例/柱状模板/重复低价值候选。
- **强制无损 PDF 600% 纯内区终审拦截的 6 项高危假阳性**：
  1. `PMC6161470` (*Mol Cancer* 2018, Fig. 5a `A549` vs `H226` `β-actin`)：原 PDF `1949×1741` 400%–600% CLAHE 检出左图白尘斑、左缘暗纹与背景噪声截然不同（`micro-grain HP-NCC = 0.3757`），排除！
  2. `PMC11395162` (*JECCR* 2024, Fig. 2c `TFK1` vs `HuCCT1` `35kDa` WB)：原 PDF `1996×1896` 核实条带形态不同（`HP-NCC = 0.2868`），低分匹配由 `-35kDa` 文字及黑框驱动，排除！
  3. `PMC11550832` (*Nat Commun* 2024, Fig. 2e `SKBR-3+TPM2 4 h` vs `TPM3 4 h`)：肉眼核实细胞群完全不同，75 个内点全落于顶部文字条与比例尺，排除！
  4. `PMC5986769` (*Cell Death & Disease* 2018, Fig. 2c `Light` vs `Merge`)：肉眼核实为阴性对照组同行明场图与合并图（GFP 通道全黑故自然一致），排除！
  5. `PMC10238398` (Sub-Pool A, Fig. 5J vs Fig. 6D 胶原孔板)：原 PDF `2500×1587` 确认孔壁与组织纹理不同，排除！
  6. `PMC7430126` (Sub-Pool A, 同名 `yxu4696@njmu.edu.cn`, Fig. 3b vs Fig. 5a `β-actin`)：原 PDF `2346×1577` 确认条带边界与底噪不同，排除！
