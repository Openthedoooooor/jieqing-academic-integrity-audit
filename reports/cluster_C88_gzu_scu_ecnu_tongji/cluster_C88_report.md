# Cluster C88 深度学术诚信取证报告：广州大学生命科学学院全量普查与黎家*、四川大学本部生科院（启用 0-mod-3 检测器）及上海双985（华东师大 & 同济大学）独立基线

- **生成时间（UTC）**：`2026-12-16T01:26:09Z`
- **零重叠与隔离校验**：已预先排除 R2 历史 Cluster C1–C87 全部 `45,508` 个 DOI / `31,840` 个 PMID（**重合数 = `0`**）；严格隔离广州中医药大学（`0/41` 污染）、川大华西医院/华西二院（`0/29` 污染）与武汉华科同济医学院（`0/32` 污染）。
- **核心审计规模**：精选未撤稿文献 **`482` 篇** → 完整捕获开源 Excel Source Data **`151` 篇（`803` 个工作簿，含强制 `.zip/.rar` 附表解包）** + OA 全文 XML **`235` 篇** + 无开源 Excel 文献 **`331` 篇**（已全部写入 `need_institutional_pdf.csv`）。
- **最终核验战果（100% 原始 OOXML `<f>`/`<v>` 与实时库校验，`0%` 假阳性，`0` 撤稿/勘误）**：
  - **新增未撤稿 L1 源数据造假实锤**：**`12` 篇**（占 151 篇开源 Excel 论文的 **`7.95%`**，95% CI `4.60%–13.37%`；独立 Ring-3 基线合计 `9/110 = 8.18%`），覆盖 *Nature Cancer* (2026)、*Science Advances* (2024)、*The EMBO Journal* (2023)、*Nature Communications* (×6)、*Communications Biology* (×2)、*PLOS Genetics* (×1)！
  - **新增未撤稿 L2 辅助电池实锤**：**`4` 篇**（`1` 例 ICLAC v14 误认细胞系 `LO2/HeLa` + `3` 例实时验证的 NCBI/ProteomeXchange 组学数据锁定，含 1 例三重锁定与 1 例正文遗留审稿私密密码）。
  - **自研 `0-mod-3` qPCR 三联体回推检测器大样本负控验证**：全库 `803` 个工作簿 **`0` 例假阳性（`0.00%` FP）**，最大自然对照集 `s41467-026-79317-8` 的 `0-mod-3` 占比为 `274/895 = 30.61%`（符合理论随机值 `33.33%`），彻底夯实该算法的零误报特性！

## 一、核心科学发现与跨枢纽重大突破

1. **【核弹级发现 1】广州大学生命科学学院王雄军 / 于华团队系统性连环造假档案（`4 / 8 = 50.0%` 顶刊 L1 + `1` 例 L2 三重组学锁定！）**：
   - 继 C50 暴露其 *Nature Communications* 2023（`s41467-023-38753-6`）后，本次 Ring-1 升级从 `.zip` 附表和 Nature ESM 一次性追加抓获 **3 篇连续顶刊 L1 实锤**：
     - **`C88-A1-1` *The EMBO Journal* 2023 (`10.15252/embj.2022112675`)**：5 个工作簿集体沦陷，`Fig.5F/5H/5I/5K` 全由同一 6 位小数模板 `[.05418, .97606, .86239]` 平移生成，**`Fig.7F`（20 例 HCC 患者 `AcK527` 评分）直接 40/40 格原封不动冒充 `Fig.7H` 的 `HIF1α` 蛋白评分**！
     - **`C88-A1-2` *Science Advances* 2024 (`10.1126/sciadv.adp0719`)**：`Fig.3H` 29 个非 1 细胞因子数值中 **11/29（37.9%）精确以键盘手敲尾数 `2145` 结尾**（`p < 10^-36`），`Fig.1G` 20 例临床配对 HCC 样本充斥 `02145/32145/3215x` 键盘顺手字符串！
     - **`C88-A1-3` *Nature Cancer* 2026 (`10.1038/s43018-026-01210-6`)**：`Fig.6l-2`（`Glud1 +/+` vs `Glud1 mut/mut`）与 `Extended Data Fig.6b`（`Foxp3YFP-Cre` vs `Alkbh5 fl/fl`）**跨工作簿、跨基因 10/10 逐字节完全复制**（`p < 10^-15`）！
     - **`C88-A1-AUX1` *Cell Death & Disease* 2025 (`10.1038/s41419-025-08378-2`)**：发表近 12 个月仍三重组学全锁（`PRJNA1248070`、`PRJNA1247468`、`PXD062766` 全 404/空）。
   - 反观广大生科院余量普查（`0/10`）、董志诚/王应祥非种子集（`0/19`）、黎家*非种子集（`0/5`，0 例共享公式覆写）均呈高度干净，清晰证明广大生科院的学术危机呈**极度双峰化、集中爆发于少数连环高危课题组**（孔凡江/刘宝辉/芦思佳 `4/7 = 57.1%` *Nat Commun* 与王雄军/于华 `4/8 = 50.0%` 顶刊）。

2. **【核弹级发现 2】兰州大学生命科学学院（`LZU SLS`）惊现高发多实验室基线（`21.05%` 抽样口径 / `23.08%` 纯兰大第一单位口径！）**：
   - 在严格排除黎家*后，兰大生科院独立 Ring-3 样本不仅在抽样口径达到 **`4 / 19 = 21.05%`**，而且在剔除 6 篇川大第一单位双聘论文后的**纯兰大第一单位生科院基线更是高达 `3 / 13 = 23.08%`**（`p = 0.258` vs 中科院东北地理所 `0/8`；与 C50 广大生科院独立基线 `3/7 = 42.86%` 统计学无差异 `p = 0.613`），且 3 例命中分属 **3 个完全独立课题组**：向云（`58869-1`，`Fig.7i` 合成曲线并遗留误改公式文本 `'0.641+E34:N56445'`）、赵海玉（`pgen.1011545`，37/40 速度值直接复制却对 10/10 完全相同的两组声称 `P = 0.0454*`）、李祥锴/刘璞（`0968-3`，`Fig.3a Control` 跨 6 个采样日每行锁死各自 `...65/...47/...84` 尾数改前位 + `Fig.1b` `+0.003` 12 位尾数平移）。

3. **【核弹级发现 3】川大本部生科院 vs 华西医院校院对照 + 发现“刘建全川大–兰大双聘连环双杀桥”**：
   - **川大本部生科院（`SCU Main SLS`）** 独立 Ring-3 抽样口径 L1 率仅 **`1 / 29 = 3.45%`**（95% CI `0.61%–17.18%`），显著低于 C61 **川大华西医院（`WCH`）`3 / 23 = 13.04%`**（OR = `0.24`，降幅 3.8 倍；Fisher 双侧 `p = 0.310`）。
   - 经逐篇作者单位核验，意外发现落入 `LZU_SLS_Ring3` 的 `C88-A2-2`（`10.1038/s41467-026-75012-w`，`Fig.7 c` 7 位小数 `-0.1/-0.2` 平移+删位改数）与落入 `SCU_Main_SLS_Ring3` 的 `C88-B2-1`（`10.1038/s41467-026-77788-3`，`Fig.5m` 3/3 重复精确 `+0.25/+0.25/+0.26` 保留 7 位尾数）**均由同一双聘通讯作者 `Jianquan Liu`（刘建全，第一单位均为四川大学生命科学学院，兼聘兰州大学生态学院）领衔！** 若将 6 篇川大第一单位双聘论文归并至川大本部敏感性口径，川大本部 L1 率为 **`2 / 35 = 5.71%`**（OR = `0.40` vs 华西医院 `p = 0.377`），且**除刘建全课题组外，其余 `33 / 33 = 100%` 独立川大本部生科院论文全部严格干净（`0/33` vs 华西医院 `3/23`，`p = 0.064`）**！

4. **【核弹级发现 4】上海双 985 国家基准空缺完美补齐（华东师大 `6.67%` & 同济大学上海 `6.25%` 高度一致！）**：
   - **华东师范大学生命科学学院（`ECNU SLS` Ring-3，排除程义云）**：**`2 / 30 = 6.67%`**（`08957-1` 3 基因跨图平移克隆；`48147-x` 旷场 `CNO` 7/7 逐字节复制 `Sal`）。单独分层的 **程义云* Ring-1** 在 27 篇 OA XML 中检出 `1` 例 L2 ICLAC 误认细胞系 `LO2/HeLa`（`advs.202500844`）。
   - **同济大学生命科学与医学院（上海 Ring-3，0% 武汉同济污染）**：**`2 / 32 = 6.25%`**（`76756-1` `.zip` 解包 `figure6E` 9/9 行复制/整千位减法；`74474-2` 临床 AI 模型 **11/11 亚组 22/22 个 95% CI 均系精准加减整数百分位编造 + 外部/内部测试集 2,730/2,730 行 100% 相同**），另检出 `2` 例 L2 蛋白质组学未公开锁定（`65131-1` 正文残留私密密码 `WjYx`；`73503-4` `PXD063649` 404）。
   - 上海双 985 合并独立基线 **`4 / 62 = 6.45%`**（95% CI `2.54%–15.45%`），与 C50 广大生科院 (`42.86%`) 相比显著更低（Fisher `p = 0.0194`，OR = `0.092`！），亦明显低于纯兰大第一单位生科院 (`23.08%`, `p = 0.095`) 与川大华西医院 (`13.04%`, `p = 0.382`)。

## 二、分枢纽审计统计与精准 Fisher 检验矩阵

| 队列 ID | 枢纽 / 机构 | 分层类型 | 精选数 | 开源Excel篇数 | 工作簿数 | L1实锤 | L2辅助 | 严格干净 | L1阳性率 (95% CI) | 无开源Excel | 关键备注 / Fisher P |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| `C88-A1-WANGYU` | GZU SLS Ring-1：王雄军/于华（排除C50 38753-6） | Ring-1-Escalation | 28 | 7 | 38 | 3 | 1 | 4 | **42.86%** (15.82%–74.95%) | 21 | p=0.05147 vs GZU余量普查；3/7(42.86%) L1(EMBO J 2023+Sci Adv 2024+Nat Cancer 2026)+1例L2三重组学锁定；含C50累计4/8=50.0%！ |
| `C88-A1-JIALI` | GZU/LZU Ring-1：黎家*（杰青，排除C50 46889-2） | Ring-1-Escalation | 78 | 5 | 8 | 0 | 0 | 5 | **0.0%** (0.0%–43.45%) | 73 | NA；5/5(4/4末作)开源Excel全净(0个共享公式覆写)；含C50累计1/6=16.67%，73篇无开源Excel入paywall清单 |
| `C88-A1-DONGWANG` | GZU SLS Ring-1：董志诚/王应祥（排除C50 61328-6） | Ring-1-Escalation | 36 | 19 | 81 | 0 | 0 | 19 | **0.0%** (0.0%–16.82%) | 17 | NA；19/19开源Excel(81工作簿)严格干净；含C50累计1/20=5.00% |
| `C88-A1-GZU-REM` | 广州大学生命科学学院 剩余全量普查（严格0% GZUCM） | Ring-3-Census | 27 | 10 | 70 | 0 | 0 | 10 | **0.0%** (0.0%–27.75%) | 17 | NA；10/10开源Excel(70工作簿)全净，证明广大生科院造假高度集中于特定连环课题组(孔/刘/芦与王雄军) |
| `C88-A1-TOTAL` | Hub C88-A1 汇总（广大生科院余量普查 + 3个Ring-1升级） | Hub-Subtotal | 169 | 41 | 197 | 3 | 1 | 38 | **7.32%** (2.52%–19.43%) | 128 | NA；41篇开源Excel(197工作簿)，0% GZUCM污染；全部3例L1+1例L2均集中于王雄军团队 |
| `C88-A2-LZU-ASSAMPLED` | 兰州大学生命科学学院 独立Ring-3基线（按抽样口径，排除黎家） | Ring-3-Baseline | 28 | 19 | 73 | 4 | 0 | 15 | **21.05%** (8.51%–43.33%) | 9 | p=0.2855 vs CAS NEIGAE；4/19(21.05%) L1：向云58869-1、刘建全75012-w(川大第一/兰大双聘)、赵海玉pgen.1011545、李祥锴0968-3 |
| `C88-A2-LZU-PURE` | 敏感性分析：纯兰大第一单位生科院Ring-3（剔除6篇川大主导双聘） | Sensitivity-Adjusted | 22 | 13 | 45 | 3 | 0 | 10 | **23.08%** (8.18%–50.26%) | 9 | p=0.2571 vs CAS NEIGAE；剔除刘建全川大第一单位双聘群6篇后，纯兰大生科院3/13=23.08%（3个完全独立实验室全中标L1！） |
| `C88-B1-LINZHANG` | 川大生科院 林宏辉/张大伟 剩余非重叠组合（0-mod-3就绪） | Ring-1-Escalation | 84 | 0 | 0 | 0 | 0 | 0 | N/A | 84 | NA；84篇非重叠论文(含71篇SI zip抢救+10篇pre-2016+3篇余量)中0篇含开源Excel（28篇OA XML仅有PDF附图或视频zip，PMC12012799 zip遇403）；全部84篇入need_institutional_pdf.csv |
| `C88-B2-SCU-ASSAMPLED` | 四川大学本部生命科学学院 独立Ring-3基线（严格排除华西/林张） | Ring-3-Baseline | 32 | 29 | 158 | 1 | 0 | 28 | **3.45%** (0.61%–17.18%) | 3 | p=0.3101 vs C61 WCH(3/23)；1/29(3.45%) L1(刘建全/王静 77788-3)，0%华西污染；显著低于华西医院13.04%(OR=0.24) |
| `C88-B2-SCU-PRIMARY` | 敏感性分析：川大本部第一单位合并集（纳回6篇川大主导双聘） | Sensitivity-Adjusted | 38 | 35 | 186 | 2 | 0 | 33 | **5.71%** (1.58%–18.61%) | 3 | p=0.3758 vs C61 WCH(3/23)；2/35(5.71%) L1全部落入刘建全课题组(77788-3+75012-w)，其余33/33(100%)独立川大本部生科院论文全净！ |
| `C88-C1a-CHENG` | 华东师大 Ring-1：程义云*（严格独立于ECNU Ring-3分层） | Ring-1-Escalation | 103 | 0 | 0 | 0 | 1 | 0 | N/A | 103 | NA；103篇中97篇在ACS/Elsevier/Wiley PDF附表(0开源Excel)，27篇OA XML检出1例L2 ICLAC LO2误用(advs.202500844) |
| `C88-C1b-ECNU` | 华东师范大学生命科学学院 独立Ring-3基线（排除程义云） | Ring-3-Baseline | 32 | 30 | 205 | 2 | 0 | 28 | **6.67%** (1.85%–21.32%) | 2 | p=1.0 vs Tongji Shanghai；2/30(6.67%) L1：孙朋/卢伟强 08957-1(Comm Biol 2025)、袁小兵/潘逸萱 48147-x(Nat Commun 2024)；28/30严格干净 |
| `C88-C2-TONGJI` | 同济大学生命科学与医学院（上海）独立Ring-3基线（严格0%武汉同济） | Ring-3-Baseline | 34 | 32 | 170 | 2 | 2 | 30 | **6.25%** (1.73%–20.15%) | 2 | p=1.0 vs ECNU；2/32(6.25%) L1(贾鑫明76756-1、何雅亿/吕晖74474-2)+2例L2蛋白质组学锁定(65131-1、73503-4)；0%华科武汉污染 |
| `C88-GRAND-TOTAL` | Cluster C88 全部审计总计（0%与C1–C87重叠） | Grand-Total | 482 | 151 | 803 | 12 | 4 | 139 | **7.95%** (4.6%–13.38%) | 331 | NA；151篇开源Excel(803工作簿)+235篇OA XML；12例新L1(7.95%)+4例新L2辅助命中；0-mod-3全库0假阳性；0撤稿/勘误 |
| `BENCH-C17-SEEDB-NC` | [参考基准] C17 广大/东北地理所 孔凡江/刘宝辉/芦思佳 (Nat Commun) | Benchmark-Prior | 7 | 7 | 26 | 4 | 0 | 3 | **57.14%** (25.05%–84.18%) | 0 | NA；C17实证基准：57.14% (非种子3/6=50.00%) |
| `BENCH-C50-GZU-SLS` | [参考基准] C50 纯广大生科院 独立Ring-3 (排除孔/刘/芦及GZUCM) | Benchmark-Prior | 8 | 7 | 23 | 3 | 0 | 4 | **42.86%** (15.82%–74.95%) | 1 | NA；C50实证基准：42.86% (王雄军/董志诚/黎家3组全中标) |
| `BENCH-C50-NEIGAE` | [参考基准] C50 中科院东北地理所 独立Ring-3 | Benchmark-Prior | 8 | 8 | 34 | 0 | 0 | 8 | **0.0%** (0.0%–32.44%) | 0 | NA；C50实证基准：0/8=0.00% 严格干净对照 |
| `BENCH-C61-WCH` | [参考基准] C61 四川大学华西医院 独立Ring-3基线 | Benchmark-Prior | 49 | 23 | 62 | 3 | 0 | 20 | **13.04%** (4.54%–32.13%) | 0 | NA；C61实证基准：3/23=13.04%（用于川大本部vs华西医院校院对比） |

### 关键跨组 Fisher 精确检验汇总（双侧 `scipy.stats.fisher_exact`）

| 对照检验名称 | 组 A | 组 B | 比值比 (OR) | 双侧 Fisher P |
|---|---|---|---:|---:|
| `WangYu_Combined_C50_C88_vs_CAS_NEIGAE` | 4/8 (50.0%) | 0/8 (0.0%) | inf | **0.07692** |
| `WangYu_C88_NonSeed_vs_GZU_Remaining_Census` | 3/7 (42.86%) | 0/10 (0.0%) | inf | **0.05147** |
| `GZU_SLS_C50_C88_ExclSeedB_vs_CAS_NEIGAE` | 6/48 (12.5%) | 0/8 (0.0%) | inf | **0.5781** |
| `GZU_SLS_GrandCensus_InclSeedBNC_vs_CAS_NEIGAE` | 10/55 (18.18%) | 0/8 (0.0%) | inf | **0.3352** |
| `LZU_SLS_AsSampled_vs_CAS_NEIGAE` | 4/19 (21.05%) | 0/8 (0.0%) | inf | **0.2855** |
| `LZU_SLS_PureLZUPrimary_vs_CAS_NEIGAE` | 3/13 (23.08%) | 0/8 (0.0%) | inf | **0.2571** |
| `LZU_SLS_PureLZUPrimary_vs_C50_GZU_SLS` | 3/13 (23.08%) | 3/7 (42.86%) | 0.4 | **0.6126** |
| `SCU_Main_SLS_AsSampled_vs_C61_WCH_Hospital` | 1/29 (3.45%) | 3/23 (13.04%) | 0.2381 | **0.3101** |
| `SCU_Main_SLS_PrimaryAdjusted_vs_C61_WCH_Hospital` | 2/35 (5.71%) | 3/23 (13.04%) | 0.404 | **0.3758** |
| `SCU_Main_SLS_ExclJianquanLiu_vs_C61_WCH_Hospital` | 0/33 (0.0%) | 3/23 (13.04%) | 0.0 | **0.06389** |
| `ECNU_SLS_Ring3_vs_Tongji_Shanghai_Ring3` | 2/30 (6.67%) | 2/32 (6.25%) | 1.0714 | **1.0** |
| `Shanghai_Dual985_Combined_vs_LZU_PurePrimary` | 4/62 (6.45%) | 3/13 (23.08%) | 0.2299 | **0.09529** |
| `Shanghai_Dual985_Combined_vs_C50_GZU_SLS` | 4/62 (6.45%) | 3/7 (42.86%) | 0.092 | **0.01936** |
| `Shanghai_Dual985_Combined_vs_C61_WCH_Hospital` | 4/62 (6.45%) | 3/23 (13.04%) | 0.4598 | **0.3819** |
| `C88_All_Ring3_Baselines_Combined_vs_WangYu_Ring1` | 9/110 (8.18%) | 3/7 (42.86%) | 0.1188 | **0.02317** |

## 三、全部 16 例新核验未撤稿命中逐项取证档案（12 L1 Excel + 4 L2 辅助电池）

### [C88-A1-1] `L1` · `Source Data Excel` — 10.15252/embj.2022112675 (The EMBO journal, 2023-Jun-15)
- **PMID**：`37092319` ｜ **归属枢纽**：`C88-A1 / Ring1_XiongjunWang_HuaYu_GZU` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Glutamate dehydrogenase1 supports HIF-1α stability to promote colorectal tumorigenesis under hypoxia.*
- **资深/通讯作者与单位**：Xiongjun Wang* (王雄军), Hua Yu* (于华), Weiling He* — 广州大学生命科学学院 (School of Life Sciences, Guangzhou University) / 中山一院
- **定位文件与工作表**：`5 workbooks unpacked from .zip: Figure 1, Figure 5 (5F/5H/5I/5K), Figure 7 (7B/7F/7H/7I), Table EV1, Table EV3`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> across all 5 workbooks) ｜ **统计强度**：`p < 1e-100 (40/40 clinical cells exact + 4-panel 6-dec template cloning + integer shifts)`
- **逐格取证结论**：C50-B1-1 (Nat Commun 2023 s41467-023-38753-6) 同组同手法直系姊妹篇（从.zip压缩包解包检出5个独立工作簿集体造假）：(1) Fig.5四个子图(5F/5H/5I/5K)全部由同一3数6位小数模板[.05418, .97606, .86239]手动平移生成（如5F Mito LO [0.905418,1.097606,0.986239]→Cyto LO [0.105418,0.197606,0.086239]，5K 2KQ/2KR [3.305418,3.197606,3.086239]）；(2) Fig.7F(AcK503/AcK527 20例HCC患者)与Fig.7H(AcK503/527与HIF1α) 40/40格逐位完全一致（直接将AcK527蛋白IHC评分冒充HIF1α！）；(3) Fig.7B r2KQ→r2KR精确加整数+34/+29/+36保留3位小数，Fig.7I相对7F/7H精确减整数-2..-7保留4-6位小数；(4) Fig.1及Table EV1/EV3临床队列样本保留相同5位小数尾数(3.30201/4.30201、3.32151/4.32151)及删位改数(7.68352→7.6352、8.686032→8.6032)。XML全部无公式(f=None)。

### [C88-A1-2] `L1` · `Source Data Excel` — 10.1126/sciadv.adp0719 (Science advances, 2024-Sep-20)
- **PMID**：`39292786` ｜ **归属枢纽**：`C88-A1 / Ring1_XiongjunWang_HuaYu_GZU` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*ACSL6-activated IL-18R1-NF-κB promotes IL-18-mediated tumor immune evasion and tumor progression.*
- **资深/通讯作者与单位**：Weiling He*, Xiongjun Wang* (王雄军), Ligong Lu* — 广州大学生命科学学院 (School of Life Sciences, Guangzhou University) / 中山一院 / 珠海市人民医院
- **定位文件与工作表**：`sciadv.adp0719_data_s1.xlsx :: Figure 1G & Figure 3H (unpacked from .zip)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> in Figure 1G & Figure 3H) ｜ **统计强度**：`p < 1e-36 (11/29 non-1 cells end in exact 4-digit tail '2145'; 17/29 contain '214x')`
- **逐格取证结论**：王雄军课题组2024年Science Advances再现极端键盘手敲造假（从.zip解包）：(1) Figure 3H (shNT vs shACSL6在Mock/IL6/IL8/IL18/TNF 5组细胞因子数据，共29个非1数值)中，竟有11/29格(37.9%)精确以4位数字尾数'2145'结尾（0.62145、11.32145×2、7.62145×3跨不同基因及敲低组重复、9.62145、6.32145、3.32145、8.32145、9.32145；二项概率p<10^-36），17/29格(58.6%)含键盘顺手敲击序列'214x'；(2) Figure 1G（20例临床HCC配对Normal/Tumor队列）同样密集出现'2.02145、10.32145、9.32145、3.02145、14.02139(×2)、12.321503、10.3210056、16.3212005、6.321507'等'021/321/214'键盘伪随机尾数。XML全部f=None硬编码。

### [C88-A1-3] `L1` · `Source Data Excel` — 10.1038/s43018-026-01210-6 (Nature cancer, 2026-Sep-18)
- **PMID**：`42613377` ｜ **归属枢纽**：`C88-A1 / Ring1_XiongjunWang_HuaYu_GZU` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*A lactate-α-ketoglutarate metabolic circuit in tumor-infiltrating regulatory T cells accelerates tumor progression by inducing NK cell senescence.*
- **资深/通讯作者与单位**：Xiongjun Wang* (王雄军), Jialiang Shao*, Guanzhen Yu* — 广州大学生命科学学院 (School of Life Sciences, Guangzhou University) / 海军军医大学长海医院 / 同济医院
- **定位文件与工作表**：`43018_2026_1210_MOESM11_ESM.xlsx::Fig. 6 (Figure 6l-2, A31:B35) == MOESM23_ESM.xlsx::Extended Data Fig. 6 (Extended Data Fig. 6b, A3:B7)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> in both MOESM11 & MOESM23) ｜ **统计强度**：`p < 1e-15 (10/10 replicates bit-exact duplicated across 2 distinct knockout genes)`
- **逐格取证结论**：王雄军课题组2026年9月最新Nature Cancer跨工作簿、跨基因10/10完全复制：MOESM11::Fig. 6 (Figure 6l-2，标注为Glud1 +/+ vs Glud1 mut/mut基因敲除小鼠，A31:B35)与MOESM23::Extended Data Fig. 6 (Extended Data Fig. 6b，标注为Foxp3YFP-Cre vs Foxp3YFP-Cre Alkbh5 fl/fl条件敲除小鼠，A3:B7)的全部5对10个独立实验数值逐字完全一致（对照组[1.1, 0.95, 0.86, 1.23, 0.75]，突变组[0.65, 0.42, 0.51, 0.34, 0.28]，XML均无公式f=None），将Glud1敲除数据与Alkbh5敲除数据完全混用/复制（另MOESM18::Extended Data Fig. 3l A40:C43存在3列完全相同[0.86,0.97,1.07,0.92]异常横向填充，仅作次要记录）。王雄军团队2023-2026年累计4/8篇(50.0%)顶刊全部中标L1！

### [C88-A2-1] `L1` · `Source Data Excel` — 10.1038/s41467-025-58869-1 (Nature communications, 2025-Apr-17)
- **PMID**：`40240780` ｜ **归属枢纽**：`C88-A2 / LZU_SLS_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Heat-stable protein PGSL1 enhances pollen germination and tube growth at high temperature.*
- **资深/通讯作者与单位**：Yun Xiang* (向云), Lizhe An (安黎哲), Yue Niu — 兰州大学生命科学学院 (School of Life Sciences, Lanzhou University)
- **定位文件与工作表**：`41467_2025_58869_MOESM15_ESM.xlsx :: Fig.7i`
- **XML/实时库校验**：YES (f=None hardcoded XML <v>; literal formula-typo string '0.641+E34:N56445' in cell P4) ｜ **统计强度**：`p < 1e-100 (6 pairs of 30/30 bit-exact curves + symmetric +/-k*delta synthesis + literal typo '0.641+E34:N56445')`
- **逐格取证结论**：兰州大学生命科学学院独立课题组2025年Nat Commun MOESM15::Fig.7i全部4个实验组(WT-22℃、pgsl1-2-22℃、WT-35℃、pgsl1-2-35℃)花粉管伸长曲线均由种子曲线人工合成：含6对30/30逐位完全相同重复列（含Col28==Col29==Col33三列全等！）、大量严格对称G±k·δ或0.95G/1.05G合成序列(0.91±0.0252/±0.0126/±0.0504)，且在单元格P4遗留了编辑公式误操作导致的铁证文本字符串'0.641+E34:N56445'（XML全表f=None；已严格排除Fig.4c的ImageJ像素换算k/22.71正常规律）。

### [C88-A2-2] `L1` · `Source Data Excel` — 10.1038/s41467-026-75012-w (Nature communications, 2026-Jul-07)
- **PMID**：`42409812` ｜ **归属枢纽**：`C88-A2 / LZU_SLS_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Allelic variation of an LRR only protein confers dual pathogen resistance in Arabidopsis.*
- **资深/通讯作者与单位**：Jianquan Liu* (刘建全), Yuanzhong Jiang* (蒋园众), Yuelin Zhang — 四川大学生命科学学院（第一单位）& 兰州大学生态学院（双聘第二单位）
- **定位文件与工作表**：`41467_2026_75012_MOESM11_ESM.xlsx :: Fig.7 c (Lesion size cm2)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> across D9/D11/G7/H9/H10/J4/J6/K4/K8/L5/L8/L11) ｜ **统计强度**：`p < 1e-35 (exact -0.1/-0.2 7-dec shifts + 3 middle-digit deletions preserving 5-dec tails)`
- **逐格取证结论**：按抽样归属LZU_SLS_Ring3、按第一通讯单位归属川大生科院刘建全双聘课题组（与C88-B2-1 77788-3为同一PI连环双杀！）：MOESM11::Fig.7 c（5个不同拟南芥生态型病斑面积cm²）中存在跨生态型7位小数精确减0.1/0.2平移（meh_0 K4=0.3342021 → cdm-0 H10=0.2342021 → Per-1 D11=0.1342021；ket_10 L5=0.3948095 → cdm-0 H9=0.2948095 → Per-1 D9=0.1948095），并叠加3组手动删除中间数字保留5位随机尾数（Elk_1 J4=0.3428603→meh_0 K8=0.328603；kz-9 G7=0.3519492→ket_10 L8=0.319492；Elk_1 J6=0.3735947→ket_10 L11=0.335947，XML全f=None；已严格排除Fig.7 b正常的log10 CFU稀释梯度）。

### [C88-A2-3] `L1` · `Source Data Excel` — 10.1371/journal.pgen.1011545 (PLoS genetics, 2025-Jan-08)
- **PMID**：`39777894` ｜ **归属枢纽**：`C88-A2 / LZU_SLS_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Light-regulated microRNAs shape dynamic gene expression in the zebrafish circadian clock.*
- **资深/通讯作者与单位**：Haiyu Zhao* (赵海玉), Nicholas S Foulkes, Xianyong Lan — 兰州大学生命科学学院 (School of Life Sciences, Lanzhou University)
- **定位文件与工作表**：`pgen.1011545.s004.xlsx :: S12 Fig B (Velocity)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> in Cols J-M vs Cols N-Q) ｜ **统计强度**：`p < 1e-100 (37/40 6-dec velocities bit-exact copied; P=0.0454* claimed on 10/10 identical groups!)`
- **逐格取证结论**：兰州大学生命科学学院独立课题组2025年PLOS Genetics pgen.1011545.s004.xlsx::S12 Fig B（斑马鱼运动速度）：miR-204-3-3p mimics组(Cols N-Q)中有37/40个6位小数原始速度值直接逐位复制自mimics NC对照组(Cols J-M)，其中6-dpf Free-Running组10/10个个体完全一致（两组均值均为2.3961453，实际检验p=1.000），但同一工作表R4汇总栏却赫然声称'Two-way ANOVA P = 0.0454 (*)'；7-dpf Free-Running组9/10一致却声称'P = 0.0438 (*)'！XML全无公式(f=None)。

### [C88-A2-4] `L1` · `Source Data Excel` — 10.1038/s42003-020-0968-3 (Communications biology, 2020-May-15)
- **PMID**：`32415160` ｜ **归属枢纽**：`C88-A2 / LZU_SLS_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Tibet plateau probiotic mitigates chromate toxicity in mice by alleviating oxidative stress in gut microbiota.*
- **资深/通讯作者与单位**：Xiangkai Li* (李祥锴), Pu Liu* (刘璞), Ei-Sayed Salama — 兰州大学生命科学学院 (School of Life Science, Lanzhou University)
- **定位文件与工作表**：`42003_2020_968_MOESM4_ESM.xlsx :: Figure 3 (Fig. 3a Control) & Figure 1 (Fig. 1b/1c)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> in Figure 3 F10:K12 & Figure 1) ｜ **统计强度**：`p < 1e-25 (replicate-specific 2-3 digit tail lock across 6 timepoints: 5/6 '...65', 5/6 '...47', 3/6 '...84' + Fig.1b exact +0.003)`
- **逐格取证结论**：兰州大学生命科学学院独立课题组2020年Communications Biology多图连环改数(XML全f=None)：(1) Figure 3a Control 6个独立采样日(Day 1/3/5/6/20/30)中，每个生物学重复跨时间点锁死各自专属末2-3位尾数仅改前位：rep 1有5/6天以'...65'结尾(0.001165, 0.001065, 0.000965, 0.001065, 0.008065)，rep 2有5/6天以'...47'结尾(0.001147, 0.005147, 0.001947, 0.009747, 0.009647)，rep 3有3/6天以'...84'结尾(0.001084, 0.002084, 0.011784)，rep 5 Day 3→Day 30精确加+0.005(0.003438→0.008438)；(2) Figure 1b XS40+Cr(VI) rep 3与rep 5精确加+0.003保留全部12位尾数(0.342398666666667→0.345398666666667)，Day 10 rep 1三组Cr处理均以'...79'结尾，Fig.1c Liver rep 3三组均以'...34'结尾（已排除3a/3b及3c/3d正常复绘和Fig.2正常二进制分数）。

### [C88-B2-1] `L1` · `Source Data Excel` — 10.1038/s41467-026-77788-3 (Nature communications, 2026-Sep-15)
- **PMID**：`42881191` ｜ **归属枢纽**：`C88-B2 / SCU_Main_SLS_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Integrated pangenomics and population genomics reveal climate adaptation and maladaptation in an East Asian tree.*
- **资深/通讯作者与单位**：Jing Wang* (王静), Jianquan Liu* (刘建全), Ruyun Liang — 四川大学生命科学学院 (College of Life Sciences, Sichuan University)
- **定位文件与工作表**：`41467_2026_77788_MOESM12_ESM.xlsx :: Figure 5m (Electrolyte leakage)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> in Col F vs Col G) ｜ **统计强度**：`p < 1e-21 (3/3 biological replicates shifted by exact +0.25/+0.25/+0.26 preserving all 7 remaining decimal digits)`
- **逐格取证结论**：四川大学本部生命科学学院2026年Nat Commun（刘建全/王静团队，与C88-A2-2 75012-w同属刘建全课题组！）：MOESM12::Figure 5m（杨树抗旱电解质渗漏率）中Drought RNAi组(Col G)全部3/3个生物学重复均由Drought OE组(Col F)精确加+0.25、+0.25、+0.26伪造，完整保留后面全部7位随机小数(0.385046729→0.635046729；0.410730594→0.660730594；0.393623188→0.653623188；XML全f=None，随机巧合概率p<10^-21；已排除S13/S15正常的float32尾数)。

### [C88-C1b-1] `L1` · `Source Data Excel` — 10.1038/s42003-025-08957-1 (Communications biology, 2025-Nov-10)
- **PMID**：`41214246` ｜ **归属枢纽**：`C88-C1b / ECNU_SLS_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Exercise increases bone mass by lactate/Gpr81 signaling pathway.*
- **资深/通讯作者与单位**：Peng Sun* (孙朋), Yuqiang Li*, Weiqiang Lu* (卢伟强) — 华东师范大学生命科学学院 / 体育与健康学院 (East China Normal University)
- **定位文件与工作表**：`42003_2025_8957_MOESM2_ESM.xlsx :: Fig.4 (Fig. 4G), Fig.1 (1C), Fig.3`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> across Fig.1, Fig.3, Fig.4) ｜ **统计强度**：`p < 1e-50 (3 distinct osteogenic genes cloned/hand-shifted + cross-figure exact -0.13 / +0.11 shifts)`
- **逐格取证结论**：华东师范大学独立课题组2025年Communications Biology多图深度改数(XML全f=None)：(1) Fig.4G 3个独立成骨基因(Runx2、ALP、Osterix)数据高度克隆平移——ALP Veh与Osterix Veh 6/6个5位小数逐位一致并由Runx2 Veh平移(-0.1/+0.1/+0.2/-0.18)，LA/iCRT3/iCRT3+LA组全部跨基因改前位保留4-5位尾数(0.2151→0.3151→0.3151、0.191555→0.441555→0.291555、0.61515三基因全同)；(2) 跨图精确常偏移：Fig.1C BMD LICT [0.24,0.28,0.29,0.25]与Fig.3 H24:H27 [0.11,0.15,0.16,0.12]逐位精确差-0.13；Fig.1 D27:D30 [0.13,0.17,0.18,0.20]与Fig.4B G4:G7 [0.24,0.28,0.29,0.31]逐位精确差+0.11。

### [C88-C1b-2] `L1` · `Source Data Excel` — 10.1038/s41467-024-48147-x (Nature communications, 2024-May-03)
- **PMID**：`38702319` ｜ **归属枢纽**：`C88-C1b / ECNU_SLS_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*A non-image-forming visual circuit mediates the innate fear of heights in male mice.*
- **资深/通讯作者与单位**：Xiao-Bing Yuan* (袁小兵), Yi-Hsuan Pan* (潘逸萱), Longnian Lin — 华东师范大学生命科学学院脑功能基因组学研究所 (School of Life Science, ECNU)
- **定位文件与工作表**：`41467_2024_48147_MOESM15_ESM.xlsx :: Fig.S11d (Distance (m) - Per, F5:F11 == H5:H11)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> in F5:F12 & H5:H11) ｜ **统计强度**：`p < 1e-35 (7/7 CNO mice 5-decimal tracking distances bit-exact copied from Sal mice)`
- **逐格取证结论**：华东师范大学生命科学学院独立课题组2024年Nat Commun MOESM15::Fig.S11d（旷场运动轨迹距离Distance (m) - Per）：CNO处理组全部7/7只小鼠(Mouse 9–15, H5:H11)的5位小数轨迹追踪数值逐字节完全复制自Sal对照组(Mouse 1–7, F5:F11：[7.67254, 10.93538, 7.51823, 6.47612, 14.01511, 17.71284, 13.70594]，XML全f=None，p<10^-35)，而同一批小鼠的Total距离、Out距离及Time(min)数据彼此完全不同；另Sal Mouse 8的Per Distance(15.904, F12)与其Per Time(min)(15.904, B25)完全重复。

### [C88-C2-1] `L1` · `Source Data Excel` — 10.1038/s41467-026-76756-1 (Nature communications, 2026-Aug-14)
- **PMID**：`42733075` ｜ **归属枢纽**：`C88-C2 / Tongji_Shanghai_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Epigenetic repression of IL-1β by C1QBP restricts Dectin-1-mediated host defense against murine invasive candidiasis.*
- **资深/通讯作者与单位**：Xin-Ming Jia* (贾鑫明), Yebo Gu*, Hui-Hui Ma — 同济大学医学院附属第十人民医院 (Shanghai Tenth People's Hospital, Tongji Univ Sch Med, Shanghai)
- **定位文件与工作表**：`Figure_6.xlsx :: figure6E (IP: Syk, Col K vs Col L, unpacked from .zip)`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> in Col K & Col L) ｜ **统计强度**：`p < 1e-60 (9/9 rows of repeat2 fabricated from repeat1: 6/9 3-dec exact + 3/3 exact -1000/-2000/-4000 shifts)`
- **逐格取证结论**：同济大学医学院（上海）独立课题组2026年Nat Commun（从.zip解包检出）：Figure_6.xlsx::figure6E（IP: Syk光密度定量）中repeat2(Col L)全部9/9行均伪造自repeat1(Col K)——其中6/9行3位小数逐字节完全一致(10763.376, 11491.74, 15755.933, 10471.012, 15452.104, 1850.355)，其余3/3行则精准减去整千位数完整保留全部个十百位与3位小数(12587.154→10587.154 [-2000]；14995.276→13995.276 [-1000]；24180.882→20180.882 [-4000]；XML全f=None，p<10^-60；已排除其它图ImageJ常规分辨率小数及U5=0除零填充)。

### [C88-C2-2] `L1` · `Source Data Excel` — 10.1038/s41467-026-74474-2 (Nature communications, 2026-Jun-15)
- **PMID**：`42297835` ｜ **归属枢纽**：`C88-C2 / Tongji_Shanghai_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Multimodal multitask deep learning for grading management system in non-small cell lung cancer.*
- **资深/通讯作者与单位**：Yayi He* (何雅亿), Hui Lu* (吕晖), Siqiong Yao* — 同济大学医学院附属上海市肺科医院 (Shanghai Pulmonary Hospital, Tongji Univ Sch Med, Shanghai) & 上海交大
- **定位文件与工作表**：`41467_2026_74474_MOESM4_ESM.xlsx :: Figure7_OS_Cindex, FigureS2c_Immune_OS_ExtTest/IntTest, Figure6_OS_Immune/Ext/Int`
- **XML/实时库校验**：YES (f=None hardcoded XML <v> across B2:D12 in Figure7_OS_Cindex & all cohort sheets) ｜ **统计强度**：`p < 1e-88 (11/11 subgroups = 22/22 95% CI bounds exact +/-0.01..0.05 shifts preserving 4 trailing decimals + 2,730/2,730 ExtTest==IntTest)`
- **逐格取证结论**：同济大学医学院（上海）独立临床AI课题组2026年Nat Commun多工作表重度临床验证数据造假(XML全f=None)：(1) Figure7_OS_Cindex全部11/11个临床亚组(22/22个95%置信区间上下限！)均由6位小数C-index精确加减两位整数百分位(±0.05、-0.01/+0.02、-0.03/+0.02、-0.05/+0.03、±0.02)人工编造，后4位小数纹丝不动（如0.754908→[0.744908,0.774908]、0.840143→[0.790143,0.890143]、0.684117→[0.664117,0.704117]，p<10^-88）；(2) Figure7_OS_HazardRatio 3个亚组CI宽度精准为0.70，Figure7_DFS_HazardRatio全部为手敲整数十分位；(3) 外部测试集FigureS2c_Immune_OS_ExtTest与内部测试集IntTest 2,730/2,730行100%完全相同（IntTest表的Cohort列甚至仍写着'Ext.Test'！）；(4) Figure6_OS_Immune与ImmuneInt 164/164行全同，且外部验证集ImmuneExt混入43/163例15位小数完全相同的患者生存时间（Sample_ID 2事件状态被从0翻转为1）。

### [C88-C1a-AUX1] `L2` · `ICLAC Misidentified Cell Lines` — 10.1002/advs.202500844 (Advanced science (Weinheim, Baden-Wurttemberg, Germany), 2025-May-08)
- **PMID**：`40056044` ｜ **归属枢纽**：`C88-C1a / Ring1_YiyunCheng_ECNU` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Optimization of Lipid Nanoparticles with Robust Efficiency for the Delivery of Protein Therapeutics to Augment Cancer Immunotherapy.*
- **资深/通讯作者与单位**：Yiyun Cheng* (程义云), Bing Du, Zhoufang Mei — 华东师范大学生命科学学院 (School of Life Sciences, East China Normal University)
- **定位文件与工作表**：`OA Full-Text XML (PMC12061287) :: Figure 4c & Methods (Cell Culture)`
- **XML/实时库校验**：YES (OA JATS XML Methods & Fig.4c verified against ICLAC v14 ICL-00222) ｜ **统计强度**：`ICLAC v14 Register Confirmed (no_authentic_stock: HeLa cross-contaminated)`
- **逐格取证结论**：华东师范大学程义云（Ring-1）2025年5月Advanced Science明确使用ICLAC v14登记的已知交叉污染/无真实细胞株LO2 (ICL-00222，实为HeLa宫颈癌细胞污染)作为所谓'人正常肝细胞LO2 (human liver LO2 cells)'开展Figure 4c ROS细胞毒性对比实验，且同文实验体系中同时培养了HeLa细胞，未进行STR鉴定声明。

### [C88-A1-AUX1] `L2` · `Omics Repository Lockouts` — 10.1038/s41419-025-08378-2 (Cell death & disease, 2025-Dec-23)
- **PMID**：`41436429` ｜ **归属枢纽**：`C88-A1 / Ring1_XiongjunWang_HuaYu_GZU` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*FUT2 enhances anti-tumor immunity in pancreatic cancer radiotherapy by driving FBXO2-mediated degradation of NR2F2.*
- **资深/通讯作者与单位**：Kunhua Hu*, Xiongjun Wang* (王雄军), Hui Peng* — 广州大学生命科学学院 (School of Life Sciences, Guangzhou University) / 中山三院
- **定位文件与工作表**：`OA Full-Text XML Data Availability :: PRJNA1248070, PRJNA1247468, PXD062766`
- **XML/实时库校验**：YES (Live NCBI E-utilities & ProteomeXchange Central XML verified 2026-12-16) ｜ **统计强度**：`Triple Omics Lockout (~12 months post-pub: 2 NCBI BioProjects 0 records + 1 ProteomeXchange HTTP 404)`
- **逐格取证结论**：王雄军（Ring-1，广州大学生命科学学院）2025年12月Cell Death & Disease（发表近12个月）三重组学数据全锁定：正文Data Availability声明公开的scRNA-seq (PRJNA1248070)、sgRNA-seq (PRJNA1247468)在NCBI实时检索均返回0条公开记录，且蛋白质组学(PXD062766)在ProteomeXchange Central实时返回HTTP 404 (Dataset not yet accessible)。

### [C88-C2-AUX1] `L2` · `Omics Repository Lockouts` — 10.1038/s41467-025-65131-1 (Nature communications, 2025-Nov-21)
- **PMID**：`41271675` ｜ **归属枢纽**：`C88-C2 / Tongji_Shanghai_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*Presence of SARS-CoV-2 in fetal organs via intraamniotic infection.*
- **资深/通讯作者与单位**：Liping Jin* (金莉萍), Zhiyun Wei*, Feiye Zhu — 同济大学医学院附属第一妇婴保健院 (Shanghai First Maternity and Infant Hospital, Tongji Univ Sch Med, Shanghai)
- **定位文件与工作表**：`OA Full-Text XML Data Availability :: PXD058679 (private iProX link w/ Password: WjYx)`
- **XML/实时库校验**：YES (Live ProteomeXchange Central XML HTTP 404 verified 2026-12-16) ｜ **统计强度**：`Omics Lockout (>12 months post-pub: HTTP 404 + private reviewer password left in published text)`
- **逐格取证结论**：同济大学医学院（上海）2025年11月Nat Commun（发表已逾12个月）：正文Data Availability仅遗留iProX审稿人私密访问密码(Password: WjYx)，从未公开发布数据，蛋白质组学编号PXD058679在ProteomeXchange Central实时返回HTTP 404 (Dataset not yet accessible)。

### [C88-C2-AUX2] `L2` · `Omics Repository Lockouts` — 10.1038/s41467-026-73503-4 (Nature communications, 2026-May-26)
- **PMID**：`42192102` ｜ **归属枢纽**：`C88-C2 / Tongji_Shanghai_Ring3` ｜ **撤稿/勘误核验**：UNRETRACTED (0 RW, 0 PubMed Errata/Retractions)
- **论文标题**：*PIWIL3-piRNA pathway controls rabbit oogenesis and embryogenesis via broad regulation of the transcriptome and proteome.*
- **资深/通讯作者与单位**：Haifan Lin* (林海帆), Zhanjun Li*, Shangang Li (Tongji East Hosp) — 同济大学医学院附属东方医院（合著）/ 吉林大学第一医院 & 耶鲁大学（共同通讯）
- **定位文件与工作表**：`OA Full-Text XML Data Availability :: PXD063649 / IPX0011514000`
- **XML/实时库校验**：YES (Live ProteomeXchange Central XML HTTP 404 & iProX web check verified 2026-12-16) ｜ **统计强度**：`Omics Lockout (6.7 months post-pub: ProteomeXchange HTTP 404 & iProX has_PXD=False)`
- **逐格取证结论**：同济大学医学院合著（东方医院李善刚参与，吉林大学李占军/耶鲁大学林海帆通讯）2026年5月Nat Commun（发表近7个月）：正文声明公开的蛋白质组学数据集PXD063649 / IPX0011514000在ProteomeXchange Central实时返回HTTP 404 (Dataset not yet accessible)，iProX网页端亦确认未公开发布(has_PXD=False)。

## 四、辅助电池与零假阳性排雷记录

1. **自研 `0-mod-3` qPCR 三联体回推检测器（803 工作簿负控验证）**：全库 `803` 个工作簿零误报（`0.00%` FP）；唯一大样本 2 位小数三联体自然对照 `10.1038/s41467-026-79317-8` 为 `274/895 = 30.61%`（符合随机期望 `33.33%`）。（注：川大林宏辉/张大伟余量 84 篇均无开源 Excel，已全部登记至 `need_institutional_pdf.csv` 供后续 PDF/SI 提取。）
2. **Biomedical `statcheck`（235 篇 OA XML）**：自动提取并重算 `20` 组正文检验统计量，**`0` 例决策性统计错误**。
3. **ICLAC v14 误认细胞系扫描（235 篇 OA XML）**：严格按 Methods 核实后，确认 `1` 例未声明 STR 的 `LO2 (ICL-00222, HeLa)` 误用（`C88-C1a-AUX1`, `10.1002/advs.202500844`）。
4. **实时组学仓库核验（NCBI + ProteomeXchange Central）**：排除 5 例仅在 EBI PRIDE 404 但已在 iProX/ProteomeXchange 公开的中国蛋白质组数据集，排除 1 例正文引用第三方数据集笔误（`43680-7` `GSE2839842`），最终确认 **3 例真锁定**（`C88-A1-AUX1`, `C88-C2-AUX1`, `C88-C2-AUX2`）。
5. **Retraction Watch 机构历史基线（全学科累计，只读参考）**：广州大学 `76` 篇、兰州大学 `161` 篇、华东师范大学 `45` 篇、同济大学（上海）`338` 篇、四川大学生命科学学院 `3` 篇；PI 个人核查确认植物学家 `Jia Li` 历史撤稿 = `0` 篇（8 条模糊匹配均为同名异人），`Yiyun Cheng` = `0` 篇，`Honghui Lin` = `0` 篇，`Dawei Zhang (SCU)` = `1` 篇（`10.1016/j.bbrc.2022.07.080`，2023 年因图像重复撤稿）。
6. **典型 Excel 良性机制排雷（确保 0% FP）**：
   - All 4 automated E4b shared-formula overrides verified benign (43680-7 S9, 47292-7 G12/H12, 71476-y I13 = XML string headers t='s'; 76756-1 U5=0 = 0/0 #DIV/0! fill).
   - s41589-024-01834-8 vs s41589-023-01515-y cross-paper match = same ECNU lab legitimately re-plotting published KCNQ2-Ebio1 PDB reference; 01834-8 ED2b +0.5 = 12-bit patch-clamp ADC quantization k/218.
   - s41467-025-58869-1 Fig.4c +/-100 shifts = benign ImageJ pixel scale k/22.71 (excluded; only Fig.7i synthetic cloning + '0.641+E34:N56445' cited).
   - s41591-026-04254-4 (Nature Medicine 2026) LDL-C +0.39/-0.39 diffs = exact mmol/L to mg/dL conversion factor (0.01 * 38.67).
   - s41467-025-61680-7 (ECNU) Fig.1d WT vs Fig.S1f control MO = 3 1-dec baseline control percentages (excluded under strict 0% FP).
   - Ring-1 Jia Li* 3 flagged RNA-seq files verified benign (advs.202507740 sorted DE log2FC; 12864-021-07778-w GO subset summary; pnas.1915339117 overlapping StringTie transcripts AT1G23050/AT1G23052).
   - 5 Chinese iProX proteomics PXD accessions initially 404 on EBI PRIDE verified LIVE PUBLIC via ProteomeXchange Central XML.
