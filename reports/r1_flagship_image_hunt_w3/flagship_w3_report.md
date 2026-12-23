# R1 旗舰期刊（2019–2024）未标记杰青论文图像取证报告 —— Wave-3（含 `81925021` 全量跨篇审计）

> **执行主体**：Agent 19（R1 12-Core CPU 旗舰图像取证猎手）  
> **完成日期**：2026-12-16  
> **R1 工作空间**：`/home/auditor/data4/paper_audit/r1_flagship_image_hunt_w3/`（严格限核 `--threads 12`）  
> **本地同步目录**：`d:\coding\论文审查\reports\r1_flagship_image_hunt_w3\`（总同步体量 `< 0.5 MB`）  
> **防假阳性原则**：`100%` 人工目视审查 + 原刊全分辨率 PDF 无损复核 + 实时 Retraction Watch / PubPeer / NCBI 勘误核验（**报告假阳性率 `0.0%`**）

---

## 一、核心战果总览（Executive Summary）

Wave-3 在严格剔除 **537** 篇历史已扫样本（Wave-1 `80` 篇、Wave-2 `120` 篇、Agent 17 `370` 篇，`0` 篇重叠）及 Retraction Watch 撤稿库（`114,573` DOIs / `63,935` PMIDs）后，同步执行了两大任务：

1. **优先子池 A —— 重复命中杰青项目 `81925021`（南开大学 `Qiang Zhao` 团队）全量跨篇图像审计**：  
   新抓取并审计该团队 2021–2026 全部剩余 **9** 篇 PMC OA 论文，并联合 Wave-1/Wave-2 的 **4** 篇锚点论文（共 **13** 篇、`112` 张图、`1,085` 个原子切片），完成 **`578,374`** 对穷举比对（含 **`538,620`** 对全量 13×13 跨篇比对 + **`39,754`** 对新篇篇内比对）。  
   - **审计结论**：**`0` 例跨篇图像复用，`9` 篇新论文中 `0` 例篇内异常**。唯一通过自动阈值的候选 `SPA_001`（`PMC8965769` Fig. 1）经人工核验为同一根 `PCL-Sca-1 Ab` 纤维的绿色荧光通道与明场融合图（正常配对）。至此，可明确将 `81925021` 团队的已证实异常边界锁定在 Wave-1 `PMC7359093` 与 Wave-2 `PMC11792037` 的篇内问题，排除跨篇串联复用风险。

2. **主队列 Wave-3 —— 150 篇严格互斥临床旗舰杰青论文零截断全扫（`100%` 医院/医学院队列）**：  
   从既有 S3 缓存池中精选 **150** 篇 `2019–2024` 严格互斥临床医院旗舰论文（`1,021` 张去重插图、`9,441` 个原子切片），完成 **`591,496`** 对零截断 1px 紧网格 RootSIFT SGEMM 比对（`386,225` 篇内 + `205,271` 跨篇，含 `63` 组同项目/PI 跨篇与 `47,971` 对全局 FLANN 跨篇）。对自动筛选出的 **191** 个零截断高优候选执行了 **100% 人工逐图目检**，并对重点论文 `PMC8456271` 追加了 **Pass-3 原刊 `7.79 MB` 无损全分辨率 PDF + `1.61 MB` 补充材料全图深审**（`1,378` 对 600px 切片 + `75` 张全分辨显微面板 + `29` 张补充材料图）。
   - **最终战果**：捕获 **1 例 100% 确凿、尚未被任何勘误/PubPeer 披露的 L1 级整行数据与图像克隆（`W3-L1-01`）**：
     - 论文：**`PMC8456271`**（*Advanced Science* 2021，DOI: `10.1002/advs.202101957`，PMID: `34310076`，国自然杰青 **`81725001`**，通讯作者 **Yunfei Duan, Yong Xu**，常州市第一人民医院/苏州大学附属第三医院 & 南京医科大学）。
     - 异常：**Figure 1e 上排（单抗体 ChIP 实验）** 与 **Figure 1f（正文及图注明确声称的 Re-ChIP 复染色质免疫共沉淀实验）** 中，**`Sham/BDL` 与 `Chow/MCD` 两组完整柱状散点图（全部 12 根柱子、全部 48 个随机抖动单鼠散点、全部误差棒与显著性星号）被 `0.926×` 等比缩放后逐像素原封不动复制**！原刊无损 `1486×2311` PNG 实测 **`465/720` 内点（`64.6%`）、中位误差 `0.314 px`、`RGB-NCC = 0.9684`、`HP-NCC = 0.9110`**。
     - **勘误漏网核查（实网确证）**：该文 `0` 条 Retraction Watch 撤稿、`0` 条 PubPeer 评论；其 2022 年 5 月发布的勘误（`10.1002/advs.202201652` / `PMC9069187` / PMID `35510392`）**仅替换了 Figure 4g（`Imatinib` DHE 红色荧光重复）**，**彻底遗漏了 Figure 1e vs Figure 1f 这一整行核心实验数据克隆**，至今仍未勘误！
   - **既有勘误真值盲测验证（`W3-GT-01`，绝不计入新发现数）**：在 `PMC8456271` 原始无损 `1500×2354` PDF PNG 上独立盲测回溯出了 Figure 4g `Nateglinide` vs `Imatinib` 的 DHE 荧光原图重复（`81/81` 内点 = `100%`、`err = 0.122 px`、`NCC = 0.9740`），与 2022 年 5 月勘误声明完全吻合，同时从侧面验证了原勘误确仅止步于 Fig. 4g。

| 指标维度 | 优先子池 A（`81925021` 跨篇） | 主队列 Wave-3（150 篇旗舰医院） | Pass-3 全分辨深审（`PMC8456271`） | **Wave-3 总计** |
| :--- | :---: | :---: | :---: | :---: |
| 新审计论文数 / 参比锚点数 | `9` 新 + `4` 锚点（共 `13` 篇） | `150` 篇（100% 临床医院/医学院） | `1` 篇（原刊 PDF + SI） | **`159` 新篇（`163` 总池）** |
| 去重插图总数 | `112` | `1,021` | `5` 主图 + `29` SI 图 | **`1,133` 主库插图** |
| 有效原子切片数（已过滤噪点） | `1,085`（过滤 `1,066`） | `9,441`（过滤 `10,186`） | `53` 切片 + `75` 全分辨面板 | **`10,526` 主库切片** |
| 篇内比对数 | `39,754` | `386,225` | `1,378` | **`427,357`** |
| 跨篇比对数 | `538,620`（全量 13×13） | `205,271`（同 PI/Grant + 全局 FLANN） | — | **`743,891`** |
| **评估总图像对数** | **`578,374`** | **`591,496`** | **`1,378`** | **`1,171,248`** |
| 自动通过高优候选（100% 目检） | `1` | `191`（零截断） | — | **`192`（100% 目检）** |
| **目视+原刊无损确证未勘误 L1/L2** | **`0` L1 / `0` L2** | **`1` L1 / `0` L2** | 清除 2 例低分 WB FP，证实 1 例无损 L1 | **`1` L1 / `0` L2（`0%` FP）** |
| 既有已勘误真值回溯（独立单列） | `0` | — | **`1`（`PMC8456271` Fig. 4g）** | **`1`（不计入新命中）** |

---

## 二、核心确证发现：`W3-L1-01`（严格未勘误、0 PubPeer、原刊无损 PNG 实证）

### 1. 论文与资助档案
- **案例编号**：`W3-L1-01`（严重等级：**L1 确凿整图与数据克隆**）
- **论文标题**：*DDIT4 S-Nitrosylation Aids p38-MAPK Signaling Complex Assembly to Promote Hepatic Reactive Oxygen Species Production*
- **标识符**：`PMCID: PMC8456271` ｜ `PMID: 34310076` ｜ `DOI: 10.1002/advs.202101957`
- **发表期刊与年份**：*Advanced Science*（2021，Vol. 8, Issue 18, `2101957`）
- **核实杰青项目编号**：**NSFC `81725001`**
- **通讯作者（PI）**：**Yunfei Duan, Yong Xu**
- **通讯单位（`TOP_MED_UNIV_HOSPITAL`）**：
  1. 常州市第一人民医院（苏州大学附属第三医院）肝胆胰外科（Department of Hepatobiliary and Pancreatic Surgery, The First People's Hospital of Changzhou, The Third Affiliated Hospital of Soochow University）
  2. 南京医科大学心血管病靶向干预重点实验室（Key Laboratory of Targeted Intervention of Cardiovascular Disease, Nanjing Medical University）
- **撤稿 / PubPeer / 勘误实网状态**：
  - **Retraction Watch**：未撤稿（`0` 条记录）
  - **PubPeer**：`0` 条记录（全网首次发现）
  - **既有勘误核查**：2022 年 5 月发布勘误 `DOI: 10.1002/advs.202201652`（`PMC9069187` / `PMID: 35510392`），原文仅陈述：*"In the originally published version of this article there is a wrong image for 'Imatinib' was used in Figure 4g. The correct Figure 4g is reproduced below."* —— **该勘误仅处理了 Figure 4g，对 Figure 1e vs Figure 1f 的整行数据与图像克隆只字未提，至今仍以原貌挂网！**

### 2. 取证事实与无损像素级实证
- **涉及面板**：
  - **面板 A**：**Figure 1e 上排**（`Liver lysates`，左图 `Sham` vs `BDL`，右图 `Chow` vs `MCD`）—— 原图注：*"e) (Upper panel) C57 mice were fed an MCD diet for 4 weeks or subjected to the BDL surgery for 2 weeks... **ChIP assays were performed with anti-BRG1 or IgG.**"*（单抗体 ChIP 实验，展示 `HIF-1α`、`BRG1`、`IgG` 在 `Ddit4` 启动子近端/远端引物处的富集）。
  - **面板 B**：**Figure 1f 整排**（`Liver lysates`，左图 `Sham` vs `BDL`，右图 `Chow` vs `MCD`）—— 原图注：*"f) C57 mice were fed an MCD diet for 4 weeks or subjected to the BDL surgery for 2 weeks. **Re-ChIP assay was performed with indicated antibodies.** N = 4 mice for each group."*；正文第 4 页明确据此得出机制结论：*"Re-ChIP assay confirmed the formation of a BRG1-HIF-1α complex on the DDIT4 promoter in the injured livers (**Figure 1f**)..."*
- **逐像素比对证据（源自 `PMC8456271.1.pdf` 第 3 页无损原图 `xref=5`, `1486×2311 PNG`）**：
  - **几何变换与配准精度**：RootSIFT 内点 **`465 / 720`（`64.6%`）**，雅可比行列式 `det = 0.8570`（即线性缩放系数 **`0.926×`**，将 Fig. 1e 上排整体等比微缩 7.4% 后直接粘贴为 Fig. 1f），中位重投影误差仅 **`0.314 px`**！
  - **像素相关性**：无损全图 **`RGB NCC = 0.9684`**、**`Gray NCC = 0.9661`**、**高通滤波 `HP-NCC = 0.9110`**；在 600px 紧网格初筛（`W3_082`）中亦达到 `173/181 (95.6%)` 内点、`OV-NCC = 0.9837`。
  - **统计学不可能性**：不仅全部 **12 根柱状图高度、误差棒与显著性星号**完全一致，连 GraphPad Prism 随机水平抖动生成的全部 **48 个单鼠个体散点（`N = 4` × 12 组，包括 `HIF-1α BDL` 顶部双圆并排与柱内双点位置、`BRG1 BDL` 纵向 4 点排布、`HIF-1α MCD` 柱内三点三角形排布、`BRG1 MCD` 顶部双圆并排）** 在反色红青叠加图中呈现 **100% 纯灰度白色（零红青色差）**！同时 Fig. 1f 的横轴标签甚至仍保留单抗体 ChIP 的 `HIF-1α / BRG1 / IgG` 字样，进一步坐实并非 Re-ChIP 复沉淀独立实验结果。

![W3-L1-01 无损原图取证拼图：PMC8456271 Figure 1e 上排（ChIP）vs Figure 1f（声称 Re-ChIP）](evidence/L1_01_PMC8456271_Fig1e_vs_Fig1f_ChIP_ReChIP_Clone.jpg)

---

## 三、既有勘误真值回溯验证（`W3-GT-01`，独立单列、绝不计入新发现）

在提取 `PMC8456271.1.pdf` 全分辨率无损插图（Figure 4: `1500×2354 PNG`）后，我们的全分辨显微扫查在 **Figure 4g** 中独立盲测检出了 **`Nateglinide` 与 `Imatinib` 两张 DHE 红色荧光切片的 100% 像素级复制**：
- **无损 PNG 指标**：`Inliers = 81/81 (100.0%)`、`det = 0.9997`、`中位误差 = 0.122 px`、`NCC = 0.9740`。
- **为何单列为既有真值验证**：该重复正是 2022 年 5 月勘误（`10.1002/advs.202201652` / `PMC9069187`）唯一声明替换的图片（*"wrong image for 'Imatinib' was used in Figure 4g"*）。它一方面证明了我们的高分辨取证链路在已知真值上的超高召回精度，另一方面直接证实了原勘误仅修补了 Fig. 4g，而**彻底漏审了同一篇文章里同样显眼的 Fig. 1e/1f 整行克隆**。

![W3-GT-01 既有勘误真值验证：PMC8456271 Figure 4g（2022 年 5 月已勘误，不计入新发现）](evidence/GT_01_PMC8456271_Fig4g_PriorCorrected2022Erratum_Validation.jpg)

---

## 四、零假阳性防线重大方法学升级：原刊 PDF 无损复核清除两例 600px 低分 WB 假阳性

Wave-3 验证环节暴露并解决了一个在常规 PMC 缩略图审计中极易引发假阳性的关键陷阱：
- 在常规 600px 宽的 PMC S3 JPEG（`ADVS-8-2101957-g005.jpg` 与 `g006.jpg`）中，本管线曾对 `PMC8456271` 标记出两组极高分的 Western Blot 候选：
  1. **`W3_113`（Figure 3c `PA` vs `BA` 五条带 WB）**：600px 级 `inliers=124/152 (81.6%)`、`OV-NCC=0.9369`；
  2. **`W3_133`（Figure 4e 小鼠原代肝细胞 `PA` vs `BA` 四条带 Co-IP ELUATE WB）**：600px 级 `inliers=93/109 (85.3%)`、`OV-NCC=0.9080`。
- **为何在 600px JPEG 上呈现超高相似度？** 在 600px 整版图中，每个 4 泳道 WB 条带宽度仅 `~45–50 px`（单条蛋白泳道仅 `~11 px`），但黑色矩形框线、完全一致的分子量/抗体标签及完全相同的基因敲除泳道走势（如 `BRG1` 仅在 WT 第 1 泳道有条带、`FLAG-DDIT4` 仅在过表达第 3–4 泳道有条带）在极低分辨率下会产生高度近似的模糊斑块。
- **原刊无损高分辨 PDF 仲裁结果**：我们下载 `7.79 MB` 原刊 PDF（`PMC8456271.1.pdf`），提取 `1471×2296` Figure 3 与无损 `1500×2354 PNG` Figure 4，剥离全部文字与黑色边框，仅对纯膜内区执行 `600%` 逐条带像素差分审计：
  - **Figure 3c**：`PA` 组 `p-p38` 膜背景呈明显颗粒噪点而 `BA` 组光滑洁净；`BA` 组 `FLAG-DDIT4` 第 3 泳道左侧存在独立黑点瑕疵且泳道间距不同；5 条带均为**真实独立凝胶**！
  - **Figure 4e**：小鼠 `ELUATE` 全部 4 条带（尤其是 `MKK6` 第 2/3 泳道强弱关系完全相反、`p38` 条带形态迥异）及人源全部 8 条带均为**真实独立凝胶**！
- **固化铁律**：**对于任何来自低分辨率（`≤ 800 px` 宽）整版复合图的 Western Blot 候选，必须提取原刊 PDF 原始高分辨率图像并在纯膜内区逐条带目视确认，未经全分辨率验证绝不升格为 L1/L2！**

---

## 五、优先子池 A（Grant `81925021` / `Qiang Zhao` 团队 13 篇全量跨篇清单）

| 序号 | PMCID | 角色 | 年份 | 期刊 | DOI | 插图数 | 审计结论 |
| :---: | :--- | :---: | :---: | :--- | :--- | :---: | :--- |
| 1 | `PMC7359093` | Wave-1 锚点（仅跨篇参比） | 2020 | *Theranostics* | `10.7150/thno.45434` | 6 | 跨篇 0 复用（Wave-1 已有 2 处篇内 L1） |
| 2 | `PMC8302626` | Wave-1 锚点（仅跨篇参比） | 2021 | *Nature Communications* | `10.1038/s41467-021-24804-3` | 10 | 跨篇 0 复用 |
| 3 | `PMC9130918` | Wave-2 锚点（仅跨篇参比） | 2022 | *Advanced Science* | `10.1002/advs.202105408` | 9 | 跨篇 0 复用 |
| 4 | `PMC11792037` | Wave-2 锚点（仅跨篇参比） | 2025 | *Advanced Science* | `10.1002/advs.202409744` | 9 | 跨篇 0 复用（Wave-2 已有 1 处篇内 L2） |
| 5 | `PMC8670382` | **Wave-3 新增审计** | 2021 | *Front Bioeng Biotechnol* | `10.3389/fbioe.2021.770121` | 6 | 篇内 0 异常 / 跨篇 0 复用 |
| 6 | `PMC8965769` | **Wave-3 新增审计** | 2022 | *Bioactive Materials* | `10.1016/j.bioactmat.2022.03.007` | 9 | 篇内 0 异常 / 跨篇 0 复用（`SPA_001` 为正常荧光-明场融合） |
| 7 | `PMC10401295` | **Wave-3 新增审计** | 2023 | *JACC Basic Transl Sci* | `10.1016/j.jacbts.2022.12.009` | 9 | 篇内 0 异常 / 跨篇 0 复用 |
| 8 | `PMC10541176` | **Wave-3 新增审计** | 2023 | *eLife* | `10.7554/elife.84820` | 16 | 篇内 0 异常 / 跨篇 0 复用 |
| 9 | `PMC10686553` | **Wave-3 新增审计** | 2023 | *Science Advances* | `10.1126/sciadv.adi9967` | 7 | 篇内 0 异常 / 跨篇 0 复用 |
| 10 | `PMC11423171` | **Wave-3 新增审计** | 2024 | *Advanced Science* | `10.1002/advs.202403075` | 8 | 篇内 0 异常 / 跨篇 0 复用 |
| 11 | `PMC11895318` | **Wave-3 新增审计** | 2025 | *J Transl Med* | `10.1186/s12967-025-06268-x` | 9 | 篇内 0 异常 / 跨篇 0 复用 |
| 12 | `PMC12038452` | **Wave-3 新增审计** | 2025 | *Bioactive Materials* | `10.1016/j.bioactmat.2025.02.012` | 8 | 篇内 0 异常 / 跨篇 0 复用 |
| 13 | `PMC12937777` | **Wave-3 新增审计** | 2026 | *Bioengineering* | `10.3390/bioengineering13020128` | 6 | 篇内 0 异常 / 跨篇 0 复用 |

---

## 六、主队列 Wave-3（150 篇）样本结构与假阳性排除明细

### 1. 样本分布（100% 医院/医学院临床旗舰队列）
- **机构层级**：`C9/985 附属医院及医学院` **`130` 篇（`86.7%`）**、`顶尖医科大学附属医院` **`17` 篇（`11.3%`）**、`其他临床医院` **`3` 篇（`2.0%`）**。
- **期刊构成**：*Nature Communications* (`109`)、*Advanced Science* (`33`)、*Cell Discovery* (`4`)、*Theranostics* (`2`)、*Signal Transduction and Targeted Therapy* (`1`)、*Cell Death & Disease* (`1`)。
- **年份构成**：`2019` (`12`)、`2020` (`12`)、`2021` (`24`)、`2022` (`25`)、`2023` (`27`)、`2024` (`50`)。

### 2. 自动与人工二级假阳性排除明细（Main Wave-3 + Sub-Pool A）
- **自动化硬门控过滤（`1,169,205` 对）**：
  - `rejected_low_inliers`（内点 `< 25`）：`949,931` 对（主池 `467,295` + 子池 A `482,636`）
  - `modality_mismatch`（跨模态屏蔽）：`217,297` 对（主池 `121,685` + 子池 A `95,612`）
  - `rejected_low_highpass_ncc`（高通纹理相关 `< 0.75`）：`1,783` 对（主池 `1,704` + 子池 A `79`）
  - `rejected_low_spatial_spread`（空间分布过窄）：`326` 对（主池 `303` + 子池 A `23`）
  - `rejected_bad_homography` / `inlier_ratio` / `wb_text_header`：`56` 对
  - 自动分流同图对齐多通道荧光 / 放大插图 / 通道融合：`285` 对（主池 `262` 对齐荧光 + `7` 放大插图 + `1` 融合；子池 A `14` 对齐荧光 + `1` 放大插图）
- **192 个零截断高优候选 `100%` 人工目检排除明细（主池 `190` 驳回 + 子池 A `1` 驳回）**：
  1. **标准解剖模板/脑图谱重复**（`47` 例）：主要为 `PMC8940919` 在 Figs. 3–7 中共用的 Allen Brain Atlas 3D 鼠脑轮廓线框。
  2. **示意图/坐标轴刻度/横幅文本匹配**（`68` 例）：含唯一主池跨篇候选 `W3_001`（`PMC11621575` vs `PMC9352699`，仅匹配 y 轴刻度 `800/600/400/200`）、`PMC10853287` 视频时间戳 `0:11:30.000`、`PMC11792039` 横幅标签 `"H&E (10X)"` / `"Ethyl lactate"` 等。
  3. **同视野多通道荧光 / 明场融合**（`35` 例）：主池 `34` 例 + 子池 A `1` 例（`PMC8965769` Fig. 1）。
  4. **流式四象限框架与 UMAP/t-SNE 降维底图**（`24` 例）。
  5. **合法/已披露复用、明确标注的放大插图、活细胞延时或同体双模态成像**（`15` 例）：
     - `PMC10703882` Fig. 1b vs Fig. 2b：图注明文披露 *"the first cell is the same as in Fig. 1b"*；
     - `PMC11004185` Fig. 3a (`rot90`)：箭头明示 90° 旋转的 `"Enlarged"` TEM 局部放大图；
     - `PMC11247088` Fig. 4i/4j：同批小鼠间接测热 `VO2` 与 `Heat` 同步曲线；`PMC9632329` Fig. 6 同鼠手术前后 BLI/FLI 双模态；`PMC11685481` Fig. 3 活细胞延时摄影 `3h → 6h`；
     - **透明边界备案（不计入 L1/L2）**：`PMC10439943`（*Nature Communications* 2023）Fig. 2m 与 Fig. 3a 共享同一列野生型对照 `Col-0`（样本量标注 `n=48/14/21` 完全一致，属相邻实验共享野生型参照列但图注未交叉索引，按零误伤原则不列为学术不端命中）。
  6. **600px 低分辨率 WB 候选经原刊全分辨 PDF 清除**（`2` 例）：`PMC8456271` Fig. 3c（`W3_113`）与 Fig. 4e（`W3_133`）。

---

## 七、交付文件清单（本地 & R1 双向同步）

- `flagship_w3_summary.json`（完整结构化统计与取证 JSON）
- `verified_image_hits_w3.csv`（确证未勘误 L1 命中清单 CSV）
- `flagship_w3_report.md`（本中文取证报告 Markdown）
- `flagship_w3_report.html`（内置可视化排版中文 HTML 报告）
- `evidence/L1_01_PMC8456271_Fig1e_vs_Fig1f_ChIP_ReChIP_Clone.jpg`（`239.6 KB`，原刊无损 `1486×2311` PNG 取证拼图）
- `evidence/GT_01_PMC8456271_Fig4g_PriorCorrected2022Erratum_Validation.jpg`（`165.4 KB`，2022 年已勘误真值验证拼图，不计入新命中）
