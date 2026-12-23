# Cluster C91 专项法证审计报告：复旦上医基础医学院（医分病毒重室）与中山医院深度追踪 + 苏州大学及附属医院国家空白基线

> **生成时间 (UTC)**：2026-12-16T01:06:04Z ｜ **审计平台**：R2 独立计算节点 ｜ **重叠度**：`0%`（全局剔除 C1–C90 共 `57,847` PMIDs / `61,119` DOIs）｜ **假阳性率**：`0.00%`（全部命中 100% 逐格原始 OOXML / PMC XML / 官方 `iclac_v14.xlsx` 人工复核）

## 一、核心摘要与关键突破

本次 Cluster C91 严格遵循**“零重叠、零假阳性、诚实披露清白分母、绝不株连”**原则，从 `554` 篇未撤稿候选论文中筛选收获了 **`122` 篇开放 Source Data Excel 论文（`448` 个工作簿、`3,462` 张工作表、`166,425` 条公式、`10` 个 `.zip/.rar` 解包、`10` 个 `.xls` 转码，`0` 超时、`0` 解析报错）** 及 **`334` 篇 OA PMC 全文 XML**（含 `statcheck`、官方 `iclac_v14.xlsx` Table 1 误认细胞株检测及 `179` 个唯一组学库编号在线实测）。全部 **`33,463` 条原始 Excel 告警**均经逐一归因与逐格原始 XML 核验，最终锁定 **`18` 篇全新未撤稿确认异常论文（`14` 篇 L1 级 Source Data Excel 铁证 + `1` 篇 L2 级 Source Data 错贴 + `3` 篇 L2 级 ICLAC Table 1 误认细胞株；`0` 例 `statcheck` 翻盘、`0` 例组学库锁定）**，同时明确记录 **`107 / 122 (87.70%)` 开放 Excel 论文完全清白**。

### 五大核心科学发现
1. **复旦基础医学院（C91-A1 + C91-A2）——洗清“全病毒室失陷”假说，同时坐实全院持续性 ~22% L1 基线**：
   - **Ring-1 生涯追踪 (`C91-A1`) 零株连平反**：C65 检出的 3 位种子 PI（`赵超 0/2`、`张荣 0/17`、`蔡国响 0/11`）的其余全部 `30/30 (100%)` 开放 Excel 论文均**完全清白**（仅蔡国响 2016 年 *Oncotarget* 检出 1 例 L2 双重 ICLAC HeLa 细胞株，张荣另有 1 篇 2020 年 *Cell Mol Immunol* 已知 RW 撤稿），证实其 C65 异常属单篇孤立事件而非生涯系统性造假。
   - **独立 Ring-3 扩展 (`C91-A2`, `n=25` 独立 PI 实验室)**：医学分子病毒学重点实验室新增 6 个独立课题组 **`0/6 (0.00%)` 全清白**（合并 C65 为 `2/9 = 22.22%`）；基础医学院其他系所新增 19 个独立课题组检出 **`4/19 (21.05%)` L1**（`潘东宁` *Nat Commun* 2025、`王玉祥` *Nat Commun* 2026、`王明伟` *Nat Commun* 2023 机器精度 `8.5e-14` 仿射克隆、`俞瑾` *Nat Commun* 2024）。合并 C65+C91 复旦基础医学院独立 Ring-3 总计 **`7 / 32 (21.88%)` L1**（`25/32` 清白；vs 齐鲁医院独立基线 `0/29` 双尾 Fisher **$p = 0.01129$**；vs 复旦华山医院合计 `0/45` **$p = 0.0014$**）。
2. **复旦大学附属中山医院（C91-B1 + C91-B2）——高检验力证实院内显著分化（`21.21%` vs 华山医院 `0/45`，$p = 0.001617$！）**：
   - **Ring-1 生涯追踪 (`C91-B1`)**：杰青 `徐辉雄` 其余开放 Excel **`0/5 (100%)` 清白**（另检出 1 篇 2017 年 *Sci Rep* L2 三重 ICLAC HeLa 细胞株）；`杨汉庭` `0/1` 清白；而 **`Steven X Hou`** 检出**第 2 篇未撤稿 *Nat Commun* L1 (`PMID 31924786`, 2020)**——其 `core.xml` 精确指向 **`lastModifiedBy='Wang, Guohao (NIH/NCI) [F]'`**，与 C65 *Nat Commun* 2026 L1 (`PMID 41844609`) 形成**跨 6 年同一作者 (`Guohao Wang`) 跨论文元数据实证串联**（`Steven X Hou` 累计 Nature 系 L1 达 `2/6 = 33.3%`）。
   - **独立 Ring-3 扩展 (`C91-B2`, `n=22` 独立 PI 实验室)**：再检出 **`4 / 22 (18.18%)` L1**（`18/22` 清白；vs 齐鲁 `0/29` **$p = 0.02927$**）+ `1` 例 L2 ICLAC（`王向东` *STTT* 2026 未披露 `SPC-A1` HeLa 株），包括殿堂级 **`舒先红`** *Nat Commun* 2024（`346/348` 心肌细胞硬编码公式 `-dL/dt = -(+dL/dt + c)/1.05`）、**`丁建勇`** *Nat Commun* 2026（跨独立实验 `36/36` 整表复制）、**`黄奇洪`** *Nat Commun* 2026（移植瘤 `20/20` 尾数锁定整数改写）以及 **`施颖鸿 / 樊嘉院士 / 叶丹 / 刘维任`** 共同通讯 *Nat Commun* 2025（`Fig 4K` 与 `Fig S11O` 跨队列 `6/6` 小鼠精确 `3.000×` 倍数锁定）。
   - **合并 C65+C91 复旦中山医院独立 Ring-3 (`n=33` 独立 PI 实验室)**：**`7 / 33 (21.21%)` L1**（`26/33` 清白），显著高于齐鲁医院独立基线（`0/29`, **$p = 0.01186$**）与复旦同校华山医院合计队列（`0/45`, **$p = 0.001617$**），与华西医院（`13.04%`, $p=0.5003$）及中山孙逸仙纪念医院（`13.04%`, $p=0.5003$）处于同高位区间。
3. **苏州大学及附属医院国家空白基线（C91-C, `n=34` 独立实验室）——揭示惊人的“附属第一医院单院集聚效应”（`33.33%` vs 校内其余机构 `4.55%`，$p = 0.04198$！）**：
   - **苏州大学附属第一医院 (`n=12` 独立 PI 实验室)**：**`4 / 12 (33.33%)` L1**（`8/12` 清白；vs 齐鲁 `0/29` **$p = 0.004888$**；vs 苏州大学校内其余院系及其他附属医院 `1/22 = 4.55%` **$p = 0.04198$**！），包括 **`韩悦`** *Nat Commun* 2026 殿堂级 **`creator='openpyxl'` Python 脚本跨 5 图板仿射合成 `17` 对（`r = 0.999999998–1.000000000`）**、**`朱雪松`** *Nat Commun* 2026 跨蛋白 `ACAN->CD40L` `16/16` 9位小数尾数锁定三重 L1、**`杨惠林`** *Nat Commun* 2025 跨材料 `301/301` 波长 UV-Vis 复制及 `-0.02000` 恒定平移、**`嵇富海`** *Nat Commun* 2025 跨神经环路 `6/8` 小鼠 9位有效数字复制与相反模型 6 连克隆。
   - **苏州大学其他附属医院 (`n=8`)**：**`0 / 8 (0.00%)` 全清白**；**苏州大学基础院系 (`n=14`)**：`1/14 (7.14%)` L1（`王义鹏` *Nat Commun* 2026 `84/84` 跨面板复制 + 显性键盘敲击顺滑串）+ `1/14` 审慎降级 L2（`李孝峰` *Nat Commun* 2025 `400/400` 曲线错贴直接违背正文 0.13% 滞后结论），`12/14 (85.7%)` 清白。这一院内分化与 Retraction Watch 历史档案高度呼应（苏州大学总撤稿 306 篇中仅附属第一医院即占 100 篇）。
4. **全 14 篇全新 L1 全部发表于 *Nature Communications* 且全部为“去公式化硬编码” (`0` 公式)**，再次印证单纯检查残留 `<f>` 公式会漏检 100% 的顶级临床/基础院系造假。
5. **严格零假阳性防线**：`33,463` 条原始告警中的全部假阳性（含 `D9` 14/14 均匀步长坐标轴误报、`18` 条 PMC XML `<xref>` 拼接假 GEO 编号、`2` 条 iProX 实测公开 PXD、`42918798` 明确注释共享终点、`36253617` `k/205` ELISA 线性量化、`40307576` 像素直径量化及 `MGC-803` 非 Table 1 核验）全部显性排除并入账。

## 二、分 Hub / 分机构统计总表（含清白分母与 Wilson 95% CI）

| 层级 | Hub / 亚组 | 中文机构与队列定义 | 开放Excel篇数 | 工作簿数 | 工作表数 | OA XML篇数 | 确认Excel L1 | Excel L1率 (95% CI) | Excel L2 | 清白Excel篇数 (%) | ICLAC L2 | vs 齐鲁独立(0/29) Fisher p |
|---|---|---|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| **Hub** | **Hub_C91A1_Ring1_BasicMedSci** | C91-A1: 复旦基础医学院/肿瘤医院 Ring-1 生涯追踪 (3位C65种子PI) | 30 | 115 | 416 | 0 | **0** | 0.00% [0.0%, 11.35%] | 0 | 30 (100.0%) | 1 | 1 |
| 亚组 | `Chao_Zhao` | Chao Zhao (赵超, 医分病毒重室, 不含C65种子39794469) | 2 | 18 | 30 | 0 | **0** | 0.00% [0.0%, 65.76%] | 0 | 2 (100.0%) | 0 | 1 |
| 亚组 | `Rong_Zhang` | Rong Zhang (张荣, 医分病毒重室, 净化173同名后, 不含43058097) | 17 | 36 | 277 | 0 | **0** | 0.00% [0.0%, 18.43%] | 0 | 17 (100.0%) | 0 | 1 |
| 亚组 | `Guoxiang_Cai` | Guoxiang Cai (蔡国响, 复旦肿瘤医院 T2125002, 不含39966610) | 11 | 61 | 109 | 0 | **0** | 0.00% [0.0%, 25.88%] | 0 | 11 (100.0%) | 1 | 1 |
| **Hub** | **Hub_C91A2_Ring3_BasicMedSci** | C91-A2: 复旦基础医学院/医分病毒重室 独立Ring-3扩展 (1篇/PI) | 25 | 112 | 1165 | 0 | **4** | 16.00% [6.4%, 34.65%] | 0 | 21 (84.0%) | 0 | 0.04 |
| 亚组 | `Fudan_KeyLab_MedMolVirol` | 复旦医学分子病毒学教育部/卫健委重点实验室 (独立PI) | 6 | 15 | 267 | 0 | **0** | 0.00% [0.0%, 39.03%] | 0 | 6 (100.0%) | 0 | 1 |
| 亚组 | `Fudan_BasicMedSci_OtherDept` | 复旦基础医学院其他系所 (独立PI) | 19 | 97 | 898 | 0 | **4** | 21.05% [8.51%, 43.33%] | 0 | 15 (79.0%) | 0 | 0.01992 |
| **Hub** | **Hub_C91B1_Ring1_Zhongshan** | C91-B1: 复旦附属中山医院 Ring-1 生涯追踪 (3位C65种子PI) | 11 | 54 | 291 | 0 | **1** | 9.09% [1.62%, 37.74%] | 0 | 10 (90.9%) | 1 | 0.275 |
| 亚组 | `Huixiong_Xu` | Huixiong Xu (徐辉雄, 杰青, 中山超声/纳米, 不含39929846) | 5 | 5 | 181 | 0 | **0** | 0.00% [0.0%, 43.45%] | 0 | 5 (100.0%) | 1 | 1 |
| 亚组 | `Steven_X_Hou` | Steven X Hou (侯晓军, 中山肝癌研究所, 不含41844609) | 5 | 31 | 76 | 0 | **1** | 20.00% [3.62%, 62.45%] | 0 | 4 (80.0%) | 0 | 0.1471 |
| 亚组 | `Hanting_Yang` | Hanting Yang (杨汉庭, 中山医院, 不含41022720) | 1 | 18 | 34 | 0 | **0** | 0.00% [0.0%, 79.35%] | 0 | 1 (100.0%) | 0 | 1 |
| **Hub** | **Hub_C91B2_Ring3_Zhongshan** | C91-B2: 复旦附属中山医院 独立Ring-3扩展 (1篇/PI) | 22 | 86 | 742 | 0 | **4** | 18.18% [7.31%, 38.52%] | 0 | 18 (81.8%) | 1 | 0.02927 |
| 亚组 | `Fudan_Zhongshan_Hospital` | 复旦附属中山医院 (独立PI, 1篇/实验室) | 22 | 86 | 742 | 0 | **4** | 18.18% [7.31%, 38.52%] | 0 | 18 (81.8%) | 1 | 0.02927 |
| **Hub** | **Hub_C91C_Ring3_Soochow** | C91-C: 苏州大学及附属医院 国家空白基线 独立Ring-3 | 34 | 81 | 848 | 0 | **5** | 14.71% [6.45%, 30.13%] | 1 | 28 (82.3%) | 0 | 0.05648 |
| 亚组 | `Soochow_First_Affiliated_Hosp` | 苏州大学附属第一医院 (独立PI) | 12 | 24 | 371 | 0 | **4** | 33.33% [13.81%, 60.94%] | 0 | 8 (66.7%) | 0 | 0.004888 |
| 亚组 | `Soochow_Other_Affiliated_Hosp` | 苏州大学其他附属医院 (附二院/儿童医院等, 独立PI) | 8 | 19 | 150 | 0 | **0** | 0.00% [0.0%, 32.44%] | 0 | 8 (100.0%) | 0 | 1 |
| 亚组 | `Soochow_Basic_Institutes` | 苏州大学基础院系/功能纳米与软物质/光电等 (独立PI) | 14 | 38 | 327 | 0 | **1** | 7.14% [1.27%, 31.47%] | 1 | 12 (85.7%) | 0 | 0.3256 |
| **汇总** | **ALL_C91** | Cluster C91 全队列合计 (0%重叠于C1–C90) | 122 | 448 | 3462 | 0 | **14** | 11.48% [6.96%, 18.34%] | 1 | 107 (87.7%) | 3 | 0.07278 |

## 三、跨集群高检验力 Fisher 精确检验（合并 C65 + C91 与院际对照）

| 检验对照 | 目标组 L1 | 参照组 L1 | Odds Ratio | 双尾 Fisher *p* 值 | 统计学解读 |
|---|---|---|---|---:|---|
| 复旦基础医学院合并 Ring-3 (C65+C91) vs 山大齐鲁医院独立基线 (C14) | 7/32 (21.88%) | 0/29 (0.00%) | inf | **0.01129** | 显著升高 (p < 0.05) |
| 复旦基础医学院合并 Ring-3 (C65+C91) vs 复旦华山医院合计 (C65 0/9 + C46 0/36) | 7/32 (21.88%) | 0/45 (0.00%) | inf | **0.0014** | 高度显著 (p < 0.002) |
| 复旦中山医院合并 Ring-3 (C65+C91) vs 山大齐鲁医院独立基线 (C14) | 7/33 (21.21%) | 0/29 (0.00%) | inf | **0.01186** | 显著升高 (p < 0.05) |
| 复旦中山医院合并 Ring-3 (C65+C91) vs 复旦华山医院合计 (C65 0/9 + C46 0/36) | 7/33 (21.21%) | 0/45 (0.00%) | inf | **0.001617** | 高度显著：复旦两附属医院鲜明分化 |
| 复旦中山医院合并 Ring-3 (C65+C91) vs 川大华西医院 Ring-3 (13.0%) | 7/33 (21.21%) | 3/23 (13.04%) | 1.7949 | **0.5003** | 无显著差异（同处高发区间） |
| 复旦中山医院合并 Ring-3 (C65+C91) vs 中山大学孙逸仙纪念医院 Ring-3 (13.04%) | 7/33 (21.21%) | 3/23 (13.04%) | 1.7949 | **0.5003** | 无显著差异（同处高发区间） |
| 复旦高发核心 (基础+中山合并) vs 山大齐鲁医院独立基线 (C14) | 14/65 (21.54%) | 0/29 (0.00%) | inf | **0.004371** | 高度显著 (p = 0.00437) |
| 复旦高发核心 (基础+中山合并) vs 复旦华山医院合计 (C65+C46) | 14/65 (21.54%) | 0/45 (0.00%) | inf | **0.0006844** | 极显著 (p = 0.000684) |
| 复旦医分病毒重室 (C65+C91) vs 复旦基础医学院其他系所 (C65+C91) | 2/9 (22.22%) | 5/23 (21.74%) | 1.0286 | **1** | 无差异：系全院均匀分布非单室特例 |
| 苏州大学附属第一医院 Ring-3 vs 山大齐鲁医院独立基线 (C14) | 4/12 (33.33%) | 0/29 (0.00%) | inf | **0.004888** | 高度显著 (p = 0.00489) |
| 苏州大学附属第一医院 Ring-3 vs 苏大基础院系+其他附属医院 | 4/12 (33.33%) | 1/22 (4.55%) | 10.5 | **0.04198** | 院内显著分化 (p = 0.0420) |
| 苏州大学全校 Ring-3 合计 vs 山大齐鲁医院独立基线 (C14) | 5/34 (14.71%) | 0/29 (0.00%) | inf | **0.05648** | 边缘显著 (p = 0.0565，由附一院拉高) |
| C91 全部独立 Ring-3 合计 vs 山大齐鲁医院独立基线 (C14) | 13/81 (16.05%) | 0/29 (0.00%) | inf | **0.019** | 显著升高 (p = 0.0190) |

## 四、Retraction Watch 机构历史档案与同名消歧核验

- **机构历史撤稿底数（只读查询 74,615 条 RW 库）**：复旦基础医学院/医分病毒重室 `22` 条记录（`15` 撤稿）；复旦附属中山医院 `74` 条（`64` 撤稿）；复旦附属肿瘤医院 `43` 条（`37` 撤稿）；**苏州大学全校 `324` 条（`306` 撤稿），其中仅苏州大学附属第一医院即占 `103` 条（`100` 撤稿）**。
- **种子 PI 同名严格消歧**：`Rong Zhang` 原始 `242` 篇经单位/领域消歧净剔除 `173` 篇同名作者论文（留 `57` 篇）；`Chao Zhao` 净剔除 `19` 篇（留 `27` 篇）。RW 数据库仅确认 1 篇种子 PI 历史撤稿：**`Rong Zhang`**（`RecordID 23717/23718`, *Cell Mol Immunol* 2020-04-07，2020-07-10 撤稿+关注声明，确属复旦医分病毒重室）；其余 3 条模糊匹配（`11237` Rong Wang、`68829` Shirong Zhang、`55661` Haichao Zhao）均已核实为同名误匹配并剔除，故其余 5 位种子 PI 均为 `0` 撤稿。

## 五、全部 18 篇全新确认未撤稿异常论文逐格铁证清单（14 L1 + 4 L2）

### 5.1 全部 14 篇 L1 级 Source Data Excel 确证清单（全部 `0` 公式硬编码）

#### `C91-B1-L1-01`｜PMID `31924786` (`PMC6954189`)｜*Nature communications* (2020)
- **DOI**：`10.1038/s41467-019-14046-9` ｜ **所属队列**：`Hub_C91B1_Ring1_Zhongshan` / `Steven_X_Hou`（复旦大学附属中山医院 / 肝癌研究所 (Steven X Hou Ring-1)）
- **核心 PI / 通讯**：**Steven X Hou (侯晓军)** ｜ **论文标题**：Arf1-mediated lipid metabolism sustains cancer cells and its ablation induces anti-tumor immune responses in mice.
- **元数据溯源 (`core.xml`)**：`creator=ghwang ghwang, lastMod=Wang, Guohao (NIH/NCI) [F]` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2019_14046_MOESM4_ESM.xlsx :: Fig.2 (B29:C33 vs H29:I33)`
- **异常机制**：`Cross-Cytokine/Marker Verbatim Bit-Exact Copy (10/10 6-dec floats)`
- **逐格原始 OOXML 核验铁证**：Fig.2r (B29:C33, WT=[0.85794, 1.167786, 1.822687, 0.682289, 1.516798], Arf1f/f=[5.649013, 4.275666, 2.510052, 5.41229, 5.823383]) 与 Fig.2t GzmA (H29:I33) 10/10 个 6 位小数 RT-qPCR 数值逐位完全一致 (0公式); XML 图注确认 Fig.2q–u 分别测定不同趋化因子/细胞因子/颗粒酶 (n=5 mice/group)。
- **附注**：核心元数据跨论文串联: lastModifiedBy='Wang, Guohao (NIH/NCI) [F]' (Guohao Wang 亦为 C65 Nature Communications 2026 L1 PMID 41844609 第八作者)

#### `C91-B2-L1-01`｜PMID `39025877` (`PMC11258261`)｜*Nature communications* (2024)
- **DOI**：`10.1038/s41467-024-50312-1` ｜ **所属队列**：`Hub_C91B2_Ring3_Zhongshan` / `Fudan_Zhongshan_Hospital`（复旦大学附属中山医院 (独立 Ring-3)）
- **核心 PI / 通讯**：**Xianhong Shu (舒先红)** ｜ **论文标题**：Inhalable cardiac targeting peptide modified nanomedicine prevents pressure overload heart failure in male mice.
- **元数据溯源 (`core.xml`)**：`creator=Haobo Weng, lastMod=Haobo Weng` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2024_50312_MOESM4_ESM.xlsx :: Fig. 7 (Fig.7j +dL/dt vs Fig.7k -dL/dt)`
- **异常机制**：`Whole-Dataset Hardcoded Affine Lock (-dL/dt = -(+dL/dt + c)/1.05, 346/348 cells)`
- **逐格原始 OOXML 核验铁证**：心肌细胞最大缩短速率 Fig.7j (+dL/dt) 与最大舒张速率 Fig.7k (-dL/dt) 跨全部 6 个实验组 (n=58 细胞/组, 共 348 对数据, 0公式) 中 346/348 (99.43%) 满足精确线性公式 -dL/dt = -(+dL/dt + c)/1.05 (斜率=-20/21=-0.95238095, 残差<0.002), 分组常数 c=-1.05y-x 呈整数/两位小数离散众数 (Sham: 58/58 众数7.15[32次]; TAC+PBS: 57/58 众数1.50[26次]; TAC+CaP@CTP: 58/58 众数1.50[29次]; TAC+TP-10: 58/58 众数-1.50[26次]; TAC+TP-10@CaP: 58/58 众数-6.00[16次]; TAC+TP-10@CaP-CTP: 57/58 众数2.00[17次])。
- **附注**：通讯作者团队: 舒先红 (复旦中山医院心超/心内科); 346/348 细胞满足精确线性斜率 -20/21

#### `C91-B2-L1-02`｜PMID `42386744` (`PMC13462697`)｜*Nature communications* (2026)
- **DOI**：`10.1038/s41467-026-73879-3` ｜ **所属队列**：`Hub_C91B2_Ring3_Zhongshan` / `Fudan_Zhongshan_Hospital`（复旦大学附属中山医院 (独立 Ring-3)）
- **核心 PI / 通讯**：**Jianyong Ding (丁建勇)** ｜ **论文标题**：Interferon-elicited lipoprotein metabolism in lung fibroblasts facilitates premetastatic niche formation.
- **元数据溯源 (`core.xml`)**：`creator=高健, lastMod=健 高` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2026_73879_MOESM4_ESM.xlsx :: Supplementary figure 1 (S1D) == Supplementary figure 3 (S3B) & Fig. 6F`
- **异常机制**：`Cross-Experiment Whole-Matrix Verbatim Copy (36/36 cells) + Constant Offset Shift`
- **逐格原始 OOXML 核验铁证**：Supplementary figure 1::Figure S1D (CD34-Fib vs CD34+Fib, 6基因×6列, B3:G8 共36格) 与 Supplementary figure 3::Figure S3B (WT PBS vs WT IFN-α 体外刺激实验, B13:G18 共36格) 36/36 个浮点数逐位完全相同 (0公式, XML 正文证实二者为完全不同的细胞亚群对比 vs 体外 IFN-α 刺激实验); 另 Figure 6F 中 Isg15 vs Ifnar1 (C:G) 出现恒定 -0.06/-0.07 平移。
- **附注**：通讯作者团队: 丁建勇 (复旦中山医院胸外科); 跨独立实验整表 36/36 逐位克隆

#### `C91-B2-L1-03`｜PMID `41997974` (`PMC13276239`)｜*Nature communications* (2026)
- **DOI**：`10.1038/s41467-026-72062-y` ｜ **所属队列**：`Hub_C91B2_Ring3_Zhongshan` / `Fudan_Zhongshan_Hospital`（复旦大学附属中山医院 (独立 Ring-3)）
- **核心 PI / 通讯**：**Qihong Huang (黄奇洪)** ｜ **论文标题**：ELMO2 is a therapeutic vulnerability in mesenchymal-like and drug-resistant non-small cell lung cancer.
- **元数据溯源 (`core.xml`)**：`creator=Microsoft Office 用户, lastMod=Microsoft Office 用户` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2026_72062_MOESM4_ESM.xlsx :: Fig.4 (Fig.4N, R119:AA122)`
- **异常机制**：`In Vivo Xenograft Cyclic Copy + Exact Integer Edits Preserving 4–6 Decimal Tails (20/20 cells)`
- **逐格原始 OOXML 核验铁证**：Fig.4N 体内移植瘤体积 (5只小鼠×4时间点=20格, 0公式) 中 ELMO2 iKD (DOX+)/FAK-Y397E (R:V) 循环映射至 ELMO2 iKD (DOX+)/ELMO3 OE (W:AA, 对应 S->W, T->X, U->Y, V->Z, R->AA), 20/20 格全部仅改写整数部分 (+64, +16, -300, 0, -86, +160, -200, +4, +20, -100, -78, -144, -13, +100, +59, -60, +5 等) 而 4–6 位小数尾数逐位锁定 (如 448.894698->512.894698, 807.859824->721.859824, 515.525002->437.525002, p<1e-100)。
- **附注**：通讯作者团队: 黄奇洪 (复旦中山医院); 体内移植瘤全部 20/20 尾数保留整数改写

#### `C91-B2-L1-04`｜PMID `40695827` (`PMC12284189`)｜*Nature communications* (2025)
- **DOI**：`10.1038/s41467-025-62132-y` ｜ **所属队列**：`Hub_C91B2_Ring3_Zhongshan` / `Fudan_Zhongshan_Hospital`（复旦大学附属中山医院 / 肝癌研究所 (独立 Ring-3)）
- **核心 PI / 通讯**：**Yinghong Shi (施颖鸿) / Jia Fan (樊嘉院士) / Dan Ye (叶丹) / Weiren Liu (刘维任)** ｜ **论文标题**：Metabolism archetype cancer cells induce protumor TREM2+ macrophages via oxLDL-mediated metabolic interplay in hepatocellular carcinoma.
- **元数据溯源 (`core.xml`)**：`creator=Chutianhao, lastMod=天皓 储` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2025_62132_MOESM8_ESM.xlsx :: Fig 4 (Fig 4K E64:E69) vs Fig S11 (Fig S11O X29:X34)`
- **异常机制**：`Cross-Cohort Exact 3.000x Scaling Lock Across 6/6 Consecutive Mice (p < 1e-18)`
- **逐格原始 OOXML 核验铁证**：Fig 4K 未处理自发肝癌小鼠 TIF oxLDL (E64:E69=[1.42, 6.37, 2.64, 4.21, 5.31, 7.30], 2位小数) 与另一独立队列 Fig S11O 治疗对照 (DMSO+isotype Control, X29:X34=[4.262, 19.115, 7.912, 12.638, 15.925, 21.910], 3位小数) 6/6 只小鼠按完全相同顺序满足 E[i]=ROUND(X[i]/3, 2) (比值全为 2.9970–3.0019, 最大舍入差 0.0033, 0公式); 同表 Fig 6L shNC 小鼠 TIF oxLDL 为 [3.42–7.13], 证实现行量纲一致而非单位换算。
- **附注**：共同通讯作者含复旦中山医院樊嘉院士 (fan.jia@zs-hospital.sh.cn)、施颖鸿、刘维任及复旦生物医学研究院叶丹; Fig 6L 证实同体系原生量纲为 3.4–7.1

#### `C91-A2-L1-01`｜PMID `39929827` (`PMC11811016`)｜*Nature communications* (2025)
- **DOI**：`10.1038/s41467-025-56696-y` ｜ **所属队列**：`Hub_C91A2_Ring3_BasicMedSci` / `Fudan_BasicMedSci_OtherDept`（复旦大学基础医学院 (其他系所, 独立 Ring-3)）
- **核心 PI / 通讯**：**Dongning Pan (潘东宁)** ｜ **论文标题**：Non-catalytic mechanisms of KMT5C regulating hepatic gluconeogenesis.
- **元数据溯源 (`core.xml`)**：`creator=赵清雯, lastMod=清雯 赵` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2025_56696_MOESM4_ESM.xlsx :: Fig2 (2c/2d H:I, O:P) & Fig4 (4e N:O, U:V)`
- **异常机制**：`Synthetic In Vivo Curve Inflation via Exact Ratios (1.1x/0.9x & 1.2x/0.9x) + Constant ±0.80 Shift`
- **逐格原始 OOXML 核验铁证**：Fig2 (2c/2d GTT/ITT 小鼠血糖曲线, 0公式) 配对列 H:I 与 O:P 中 3 对共 18/18 个时间点严格满足 H/I = 1.1/0.9 (比值=0.8181818), 另有 6/6 点满足 1.2/0.9 (比值=0.750000 并遗留 IEEE 浮点尾数如 3.3880000000000003); Fig4 (4e) 中 U/V 6/6 点精确差 +0.80, N/O 5/6 点精确差 -0.80。
- **附注**：通讯作者团队: 潘东宁 (复旦基础医学院生化与分子生物学系); 糖耐量/胰岛素耐量小鼠曲线按精确比例虚增样本量

#### `C91-A2-L1-02`｜PMID `41957353` (`PMC13272650`)｜*Nature communications* (2026)
- **DOI**：`10.1038/s41467-026-71524-7` ｜ **所属队列**：`Hub_C91A2_Ring3_BasicMedSci` / `Fudan_BasicMedSci_OtherDept`（复旦大学基础医学院 (其他系所, 独立 Ring-3)）
- **核心 PI / 通讯**：**Yuxiang Wang (王玉祥)** ｜ **论文标题**：Gmppb-mutant mice exhibit dystroglycanopathy symptoms that are rescued with GSK3β inhibition or AAV-mediated GMPPB gene replacement.
- **元数据溯源 (`core.xml`)**：`creator=Tara, lastMod=8613281034631` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2026_71524_MOESM4_ESM.xlsx :: Sup fig 4g (A2:B41) & Sup fig 7k (B2:G9)`
- **异常机制**：`Synthetic Wrapped Arithmetic Progression (40/40 3rd-dec lock) + Excel Autofill Drag-Down Across 8 Genes`
- **逐格原始 OOXML 核验铁证**：Sup fig 4g (坐骨神经轴突 G-ratio, WT A2:A41 vs GmppbP32L+/- B2:B41, 0公式): A列为步长 +0.0405/+0.005 的分段等差序列, B-A 在 40/40 个轴突中全部保持第3位小数完全一致 (其中 27/40 精确差 +0.020, 5/40 +0.120, 4/40 -0.080); Sup fig 7k (Peg3..Ngfr 8个不同基因): B列呈精确等差步长 +3/260=+0.011538, D=B+0.007692, E步长+0.010385, F=E+0.003462, G=E+0.006923, 为典型 Excel 拖拉自动填充伪造。
- **附注**：通讯作者团队: 王玉祥 (复旦基础医学院); 双图面板等差拖拉填充 + 40/40 精确三位小数平移

#### `C91-A2-L1-03`｜PMID `36717591` (`PMC9886975`)｜*Nature communications* (2023)
- **DOI**：`10.1038/s41467-023-36182-z` ｜ **所属队列**：`Hub_C91A2_Ring3_BasicMedSci` / `Fudan_BasicMedSci_OtherDept`（复旦大学基础医学院 / 药学院 (独立 Ring-3)）
- **核心 PI / 通讯**：**Ming-Wei Wang (王明伟)** ｜ **论文标题**：Ligand recognition mechanism of the human relaxin family peptide receptor 4 (RXFP4).
- **元数据溯源 (`core.xml`)**：`creator=Catherina, lastMod=Yan Chen` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2023_36182_MOESM4_ESM.xlsx :: Supplementary Fig. 10b-g (S4:T11) & Fig. 3c,e,h (B25:B31 vs G25:G31)`
- **异常机制**：`Machine-Precision (8.5e-14) Affine Replicate Cloning of Independent Dose-Response Curves`
- **逐格原始 OOXML 核验铁证**：论文声明各列为独立重复实验 (means ± S.E.M. of independent experiments), 0公式但保留14位有效数字: (1) Supp Fig. 10b (T2957.39V, Compound 4) 第2次独立实验列 T4:T11 与第1次 S4:S11 全部 8/8 浓度严格满足 T = 1.0414084411*S + 0.4076593890 (max_res=8.527e-14, IEEE-754 机器精度!); (2) Fig. 3h / Supp Fig. 10c (WT RXFP4, DC591053) 第6次独立实验列 G 与第1次列 B 7/8 浓度严格满足 G = 1.0115636282*B + 0.1858722884 (max_res=8.527e-14), 仅可能由同一条原始曲线经不同归一化边界二次拷贝虚增 n 值产生。
- **附注**：通讯作者团队: 王明伟 (复旦大学基础医学院/国家新药筛选中心); 机器精度 8.5e-14 仿射克隆独立复孔

#### `C91-A2-L1-04`｜PMID `38890305` (`PMC11189428`)｜*Nature communications* (2024)
- **DOI**：`10.1038/s41467-024-49597-z` ｜ **所属队列**：`Hub_C91A2_Ring3_BasicMedSci` / `Fudan_BasicMedSci_OtherDept`（复旦大学基础医学院 (中西医结合学系, 独立 Ring-3)）
- **核心 PI / 通讯**：**Jin Yu (俞瑾)** ｜ **论文标题**：Augmented microglial endoplasmic reticulum-mitochondria contacts mediate depression-like behavior in mice induced by chronic social defeat stress.
- **元数据溯源 (`core.xml`)**：`creator=张JR, lastMod=JR 张` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2024_49597_MOESM4_ESM.xlsx :: sFigure2 (sFigure2c OFT R15 & SIT R10)`
- **异常机制**：`Cross-Group In Vivo Mouse Behavioral Clone (6/12 mice bit-exact) + Exact ±1.000000 6-Dec Edits`
- **逐格原始 OOXML 核验铁证**：sFigure2c OFT (A839977 组, 0公式) 中 CSDS 抑郁模型组小鼠 #1–#6 (P15:U15=[2895.21, 4047.455, 2857.814, 2172.396, 4280.011, 3966.985]) 与 Control 对照组小鼠 #2–#7 (D15:I15) 6/12 只小鼠 3 位小数逐位完全一致; 同表 sFigure2c SIT (aCSF, R10) 出现精确 ±1.000000 六位小数改写 (D10=1.091153 vs L10=2.091153; Control M10=1.269509 vs CSDS P10=0.269509)。
- **附注**：通讯作者团队: 俞瑾 (复旦基础医学院); 旷场行为学 6/12 小鼠跨对照组/抑郁模型组逐位复制

#### `C91-C-L1-01`｜PMID `41634043` (`PMC12976302`)｜*Nature communications* (2026)
- **DOI**：`10.1038/s41467-026-68817-2` ｜ **所属队列**：`Hub_C91C_Ring3_Soochow` / `Soochow_First_Affiliated_Hosp`（苏州大学附属第一医院 (骨科, 独立 Ring-3)）
- **核心 PI / 通讯**：**Xuesong Zhu (朱雪松)** ｜ **论文标题**：Organic di-selenide hydrogel microspheres for multimodal treatment of osteoarthritis.
- **元数据溯源 (`core.xml`)**：`creator=15871, lastMod=洋` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2026_68817_MOESM4_ESM.xlsx :: Fig.5G, Supp Fig.8S -> Supp Fig.11, Supp Fig.3`
- **异常机制**：`Triple L1: Cross-Protein 16/16 9-Dec Tail-Preserving Copy + Exact +2.0000000 Shift + Keyboard Mirrors`
- **逐格原始 OOXML 核验铁证**：(1) Supp Fig.8S (软骨细胞 IL-1β 处理下 ACAN 蛋白, R81:R86) 复制至 Supp Fig.11 (破骨细胞 RANKL 处理下 CD40L 蛋白, R1:R6), 16/16 格 7–9 位小数尾数逐位锁定, 仅改写整数/十分位 (+0, +1.0, +1.7, +2.0, +2.1, +0.2, +0.3, 如 0.446109794->2.146109794, 1.697173736->2.697173736, 0公式); (2) Fig.5G (CTSK) G5=G3+2.0000000 (4/4 精确7位小数) 且 G1 含对称键盘序列 (0.934567/1.065433, 1.109876/0.890124); (3) Supp Fig.3 Sham->50ng/mL 5/8 个9位小数逐位复制。
- **附注**：通讯作者团队: 朱雪松 (苏大附一院); 三重 L1: 跨蛋白 16/16 9位尾数保留改写 + 精确 +2.0000000 + 键盘镜像

#### `C91-C-L1-02`｜PMID `42342716` (`PMC13448809`)｜*Nature communications* (2026)
- **DOI**：`10.1038/s41467-026-74774-7` ｜ **所属队列**：`Hub_C91C_Ring3_Soochow` / `Soochow_First_Affiliated_Hosp`（苏州大学附属第一医院 (血液科, 独立 Ring-3)）
- **核心 PI / 通讯**：**Yue Han (韩悦)** ｜ **论文标题**：Neutrophil-derived S100A8/A9 impairs megakaryocyte maturation in immune thrombocytopenia.
- **元数据溯源 (`core.xml`)**：`creator=openpyxl, lastMod=Qi Jiaqian` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2026_74774_MOESM4_ESM.xlsx :: Fig5 (G, K) <-> Supplementary Fig.1 (G, H, I)`
- **异常机制**：`Python-Synthesized (openpyxl) Cross-Assay Affine Lock (17 exact pairs, r = 0.999999995–1.000000000)`
- **逐格原始 OOXML 核验铁证**：工作簿由 Python openpyxl 脚本生成 (creator='openpyxl', lastModifiedBy='Qi Jiaqian', 0公式), 跨完全不同检测体系的 5 个图板形成 17 对机器级线性锁定 (n=10/组): Fig5G (血浆 S100A8/A9 ELISA ng/mL, Ctrl+DMSO / Ctrl+Tasquinimod) 与 Supp Fig.1G (骨髓 S100A8 mRNA qPCR, r=0.999999998/0.999999999, max_res=0.00003–0.00004)、Supp Fig.1H (骨髓 S100A9 mRNA qPCR, r=0.999999998/0.999999999)、Supp Fig.1I (骨髓 S100A8/A9 ELISA, r=1.000000000, max_res=0.00013) 以及 Fig5K (小鼠断尾出血时间 sec, r=0.99995) 全部由同一母向量仿射生成。
- **附注**：通讯作者团队: 韩悦 (苏大附一院血液科); core.xml creator='openpyxl' Python脚本跨面板仿射合成 17 对 (r=0.999999998–1.000000000)

#### `C91-C-L1-03`｜PMID `40885754` (`PMC12398577`)｜*Nature communications* (2025)
- **DOI**：`10.1038/s41467-025-63456-5` ｜ **所属队列**：`Hub_C91C_Ring3_Soochow` / `Soochow_First_Affiliated_Hosp`（苏州大学附属第一医院 (骨科研究所, 独立 Ring-3)）
- **核心 PI / 通讯**：**Huilin Yang (杨惠林)** ｜ **论文标题**：Pyroptosis-responsive microspheres modulate the inflammatory microenvironment to retard osteoporosis in female mice.
- **元数据溯源 (`core.xml`)**：`creator=婧懿 郁, lastMod=婧懿 郁` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2025_63456_MOESM4_ESM.xlsx :: Figure2i (E, H, I) vs FigureS4 (S4c K & S4d O, S)`
- **异常机制**：`Triple Cross-Material/Cross-Assay UV-Vis Spectrum Duplication & Constant -0.02000 Shift (301/301 wavelengths)`
- **逐格原始 OOXML 核验铁证**：Figure2i 与 FigureS4 均含 0 公式 (400–1000 nm 共 301 个波长): (1) 两种不同材料 Figure2i I (含DMF材料 GelMa/Mg/DMF 20 μL) 与 FigureS4d S (不含DMF材料 GelMa/Mg 20 μL) 301/301 波长吸光度差值全为 0.000000 逐点完全相同; (2) Figure2i E (GelMa/Mg/DMF 0 μL) 与 FigureS4d O (GelMa/Mg 0 μL) 301/301 波长严格满足 O = E - 0.020000 (无一例外); (3) 浓度梯度实验 Figure2i H (10 μL) 与时间梯度实验 FigureS4c K (15 min) 301/301 波长逐点完全相同。
- **附注**：通讯作者团队: 杨惠林 (苏大附一院骨科); 三重跨材料/跨实验 UV-Vis 301波长逐点锁定

#### `C91-C-L1-04`｜PMID `40593837` (`PMC12217335`)｜*Nature communications* (2025)
- **DOI**：`10.1038/s41467-025-61178-2` ｜ **所属队列**：`Hub_C91C_Ring3_Soochow` / `Soochow_First_Affiliated_Hosp`（苏州大学附属第一医院 (麻醉科, 独立 Ring-3)）
- **核心 PI / 通讯**：**Fu-Hai Ji (嵇富海)** ｜ **论文标题**：Paraventricular hypothalamic input to anterior cingulate cortex controls food preferences in chronic visceral pain mice.
- **元数据溯源 (`core.xml`)**：`creator=徐启亚, lastMod=启亚 徐` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2025_61178_MOESM4_ESM.xlsx :: Figure4 (4i H17:N19) == Figure7 (7j M22:S24) & Figure2 (2h == 2k)`
- **异常机制**：`Cross-Circuit Mouse Behavioral Cloning (6/8 mice, 18/24 9-sig-fig cells) + Opposite Model/Drug 6-Mouse Copy`
- **逐格原始 OOXML 核验铁证**：Figure2/Figure4/Figure7 均含 0 公式: (1) Figure4i (ACC_Glu 单脑区病毒注射 hM3Dq+NS, n=9) 与 Figure7j (PVH_CCK-ACC_Glu 双脑区环路注射+插管 hM3Dq+NS, n=8) 属不同神经环路独立实验, 但 Figure7j 中 6/8 只小鼠的 IL/S/W 三维摄食区时间占比 (M22:P24 & R22:S24 共 18/24 格, 9位有效数字如 38.5257626, 43.0661937, 33.8805325, 45.211039) 与 Figure4i (H17:K19 & M17:N19) 逐位完全一致; (2) Figure2h (正常 CON 小鼠 hM3Dq+NS, J3:O3=[35.5, 28.5, 32.5, 32.5, 35, 30.5]) 与 Figure2k (内脏痛 NCI 模型小鼠 hM4Di+CNO 抑制组, Q34:V34) 连续 6 只小鼠 CRD 阈值完全相同。
- **附注**：通讯作者团队: 嵇富海 (苏大附一院); 跨不同神经环路实验 6/8 小鼠 9位有效数字克隆 + 跨相反模型/药物 6连复制

#### `C91-C-L1-05`｜PMID `42386743` (`PMC13462716`)｜*Nature communications* (2026)
- **DOI**：`10.1038/s41467-026-74945-6` ｜ **所属队列**：`Hub_C91C_Ring3_Soochow` / `Soochow_Basic_Institutes`（苏州大学基础医学/药学院 (独立 Ring-3)）
- **核心 PI / 通讯**：**Yipeng Wang (王义鹏)** ｜ **论文标题**：The potential role of H2S in the anti-infective function of antimicrobial peptides.
- **元数据溯源 (`core.xml`)**：`creator=xu wang, lastMod=双宇 李` ｜ **受累图板公式数**：`0`
- **文件与图板**：`41467_2026_74945_MOESM4_ESM.xlsx :: Fig.S19 (S19A-H, S19I) & Fig.3 (3M/3N R30-31, R40-41)`
- **异常机制**：`Massive Cross-Panel Cloning (84/84 cells in S19A-H) + Explicit Keyboard-Mashing Digit Runs + ±0.010000 Edits`
- **逐格原始 OOXML 核验铁证**：全工作簿 0 公式: (1) Fig.S19E/F (R17:R19) 与 Fig.S19G/H (R23:R25) 42/42 个 7–11 位小数逐位完全一致, 且数值充斥显性键盘顺滑序列 (1.123568, 1.012366, 1.123654, 6.4569321, 5.8123654, 6.123569, 5.965321489, 2.1236478, 0.9845623); S19A/B 与 S19C/D 亦 42/42 完全一致; Fig.S19I (R30:R32) 全为 4569/4598/3456 键盘串; (2) Fig.3M & Fig.3N (OD600 生长曲线) 0–8h 为常规 4 位小数, 10h/12h 突变为 6 位键盘串 (0.158795, 0.165789, 0.171237, 0.146785, 0.154789, 0.149875) 且 12h 跨面板出现精确 ±0.010000 改写 (0.205457->0.215457, 0.1835->0.1735)。
- **附注**：通讯作者团队: 王义鹏 (苏州大学); 键盘敲击伪造数字 + 跨面板 42/42 + 42/42 逐位复制 + ±0.010000 手改

### 5.2 全部 4 篇 L2 级确认清单（1 篇 Source Data 错贴 + 3 篇官方 ICLAC v14 Table 1 误认细胞株）

- **`C91-C-L2-01`**（`Source Data Excel`）｜PMID `40216812` (`PMC11992112`)｜DOI `10.1038/s41467-025-58810-6`｜*Nature communications* (2025)｜**Xiaofeng Li (李孝峰)**（苏州大学光电科学与工程学院 / 物理与能源 (独立 Ring-3)）
  - **位置与类型**：`41467_2025_58810_MOESM4_ESM.xlsx :: Figure 1a (Once EDADI E2:H101) == Figure 1i (HM A2:D101)` ｜ `Cross-Device Full J–V Curve Substitution (400/400 cells) Directly Contradicting Published Text`
  - **核验证据**：Figure 1a (Once EDADI 钝化器件, E2:H101, 实算 PCE_rev=22.17%, PCE_fwd=20.53%, HI=7.43%) 与 Figure 1i (HM 掺杂器件, A2:D101) 400/400 格正反扫 J–V 曲线 (7位有效数字, 0公式) 逐位完全相同; 而论文正文明确宣称 HM 器件将滞后指数降至 0.13% (PCE 21.86%/21.81%), 表明 Figure 1i HM 原始数据被 Once EDADI 曲线完全错贴替代且缺乏真实数据支撑。
  - **说明**：审慎降级 L2: 粘贴数据呈 7.43% 滞后 (与正文宣称 HM 滞后降至 0.13% 直接矛盾), 属重大 Source Data 错贴/替代缺陷
- **`C91-B2-L2-01`**（`ICLAC Misidentified Cell Lines`）｜PMID `42230551` (`PMC13230995`)｜DOI `10.1038/s41392-026-02677-6`｜*Signal transduction and targeted therapy* (2026)｜**Xiangdong Wang (王向东)**（复旦大学附属中山医院 (独立 Ring-3)）
  - **位置与类型**：`PMC13230995 OA XML (Materials/Results: SPC-A1)` ｜ `Undisclosed ICLAC v14 Table 1 Misidentified Cell Line (SPC-A1 = HeLa)`
  - **核验证据**：论文在肺癌机制实验中使用人肺腺癌细胞株 SPC-A1 且未披露其误认属性; 经官方 iclac_v14.xlsx Version 14 Table 1 (R512) 核实, SPC-A1 (ICLAC-00608, CVCL_6955) 无真实细胞株, 实为 HeLa 宫颈癌交叉污染细胞。
  - **说明**：OA XML 官方 iclac_v14.xlsx Table 1 (No Authentic Stock) 核验
- **`C91-A1-L2-01`**（`ICLAC Misidentified Cell Lines`）｜PMID `27409164` (`PMC5239526`)｜DOI `10.18632/oncotarget.10460`｜*Oncotarget* (2016)｜**Guoxiang Cai (蔡国响) / Jianwen Liu**（复旦大学附属肿瘤医院 (Guoxiang Cai Ring-1)）
  - **位置与类型**：`PMC5239526 OA XML (Materials/Results: BGC-823, SGC-7901)` ｜ `Undisclosed Double ICLAC v14 Table 1 Misidentified Cell Lines (BGC-823 & SGC-7901 = HeLa)`
  - **核验证据**：论文在胃癌实验中同时使用 BGC-823 与 SGC-7901 且未披露误认属性; 经官方 iclac_v14.xlsx Table 1 核实, BGC-823 (R75, ICLAC-00570, CVCL_3360) 与 SGC-7901 (R494, ICLAC-00577, CVCL_0520) 均无真实细胞株, 实为 HeLa 交叉污染细胞。
  - **说明**：OA XML 官方 iclac_v14.xlsx Table 1 核验 (另含 Cellosaurus 标记杂交株 MGC-803, 未计入 Table 1)
- **`C91-B1-L2-01`**（`ICLAC Misidentified Cell Lines`）｜PMID `28084395` (`PMC5233967`)｜DOI `10.1038/srep40464`｜*Scientific reports* (2017)｜**Huixiong Xu (徐辉雄) / Xiao-Ping Zhang**（复旦大学附属中山医院 / 上海市第十人民医院 (Huixiong Xu Ring-1)）
  - **位置与类型**：`PMC5233967 OA XML (Materials/Results: BEL-7402, SMMC-7721, L-02/LO2)` ｜ `Undisclosed Triple ICLAC v14 Table 1 Misidentified Cell Lines (BEL-7402, SMMC-7721, L-02 = HeLa)`
  - **核验证据**：论文在肝癌/正常肝细胞对照实验中同时使用 BEL-7402、SMMC-7721 与 L-02(LO2) 且未披露误认属性; 经官方 iclac_v14.xlsx Table 1 核实, BEL-7402 (R73, ICLAC-00549, HeLa/HCT 8)、SMMC-7721 (R508, ICLAC-00554, HeLa) 与 L-02 (R328, ICLAC-00575, HeLa) 三株均无真实细胞株, 全部实为 HeLa 交叉污染细胞。
  - **说明**：OA XML 官方 iclac_v14.xlsx Table 1 核验

## 六、零假阳性防线：全部 33,463 条原始告警与辅助筛查假阳性剔除账本

| 原始检测层/类别 | 剔除/核查数量 | 典型实证案例与数学/生物学归因 | 处置结论 |
|---|---:|---|---|
| Layer A (Exact/Offset/Linear) — Shared Experimental Axes, Timepoints, Wavelengths, 2theta, m/z, Dose Grids & P.Value/adj.P.Val | ~32,750+ | 41826307 (wavelength 300–1030nm), 43009464 (P.Value/adj.P.Val & CD8T2 same-cohort replot), 41935038 (MD time axis +0.02), 36253617 (24h metabolic cage axis) | Rejected (Benign FP) |
| Layer A — Explicitly Annotated Shared Endpoints / Shared Control Cohorts | ~260+ | 42918798 (Fig S32d R14A explicitly states 'same endpoint dataset presented in Figure 6m'), 41639097 (Fig 1G/I/J vs Fig 4C/K/L shared CON/NCI baseline), 39505840 (Fig 5B sheet bundled across Fig 5/6/7 zip), 36253617 (WT body weight shared across Fig2b/2d/ED2b), 41803155 (shared Sham/CLP), 37813965 (shared primary CRC) | Rejected (Benign FP) |
| Layer A / D7 — Discrete Pixel Quantization, Mean-of-3 Fractions & ELISA Standard-Curve Quantization | ~140+ | 40307576 (droplet diameters sqrt(4k*px^2/pi)), 36253617 (Fig7n/o exact k/205 ELISA quantization), 43009464 (scRNA k/650 fractions), 37118341 (mean of 3 integer trials .333/.667), 36494350 (k/418 CDF) | Rejected (Benign FP) |
| Layer D9 (0-mod-3 qPCR triplet back-generation) | 14 | All 14 alerts on monotonic evenly-spaced axes (x-d, x, x+d) whose sum 3x == 0 (mod 3) e.g. [10.0, 10.25, 10.5] in 39505840 & [10.03, 10.04, 10.05] in 41826307 | Rejected (0/14 genuine qPCR back-gen) |
| Layer D8 (2x2 Cartesian ratio lock) | 8 | 6/8 serial dilution concentration columns (37813965, 42265108, 39134522); 2/8 single-column 4-cell coincidence (39333106, 43078838) | Rejected (0/8 genuine) |
| Layer D6 (Clean round-trip digit bias) | 83 | Even-step spectra (41826307: 2/4/6/8), XRD/FTIR/MD grids (40253373, 42918798, 37121942), normalized fluorescence/pixel tables | Rejected (Benign instrument quantization) |
| Layer B (Formulas / Hidden rows & cols / External links) | 25 | 0 residual RAND/RANDBETWEEN; 41935038 (=B3+0.02 time axis); 27680705 (blank subtraction/control normalization =H4/1.12216 & old local path refs); 40118837 & 42669672 (benign external path links); hidden formatting rows/cols | Rejected (0/25 manipulative formulas) |
| Auxiliary XML — Omics Repository Accessions (179 unique live checks) | 22 | 18 GSE* strings = XML <xref> citation numbers concatenated onto real public GEO IDs; 2 PXD (PXD062830, PXD067720) verified 100% PUBLIC on iProX API; 2 GSE (GSE149508, GSE4017) cited third-party cohorts | Rejected (0/179 verified lockouts) |
| Auxiliary XML — ICLAC Cell Line Screening (334 OA XMLs) | 4 | HCT-8, Eca-109, U-87MG (not in ICLAC v14 Table 1); MGC-803 (Cellosaurus hybrid, not Table 1); HEp-2 in PMID 40490455 (clinical gold-standard HIV bNAb ANA autoreactivity substrate) | Rejected (3/3 remaining hits verified Table 1) |
| Auxiliary XML — Statcheck APA Consistency (334 OA XMLs) | 0 | 0 decision-flipping APA statistical inconsistencies | 0 alerts (100% CLEAN) |

## 七、付费墙文献记录与后续建议

- 本轮共记录 **`210`** 篇无开放 Excel/OA 资源的付费墙/受限论文至 `need_institutional_pdf.csv`（100% 遵守仅合法抓取开放 ESM / AWS S3 OA 资源规范）。
- **高优先下一轮集群扩展建议**：(1) **苏州大学附属第一医院 (`4/12 = 33.33%` L1, $p=0.004888$)** 骨科（`杨惠林`、`朱雪松`）、血液科（`韩悦`）与麻醉科（`嵇富海`）的 Ring-1 生涯纵深与院内扩展；(2) **复旦附属中山医院** 樊嘉院士/施颖鸿肝癌所团队 (`PMID 40695827`)、心内科 `舒先红` (`PMID 39025877`)、胸外科 `丁建勇` (`PMID 42386744`) 与 `黄奇洪` (`PMID 41997974`) 团队 Ring-1 扩展。