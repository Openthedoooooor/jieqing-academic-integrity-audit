# 集群 C71 专项核查报告：浙大生研院（张龙/周芳芳及 15 位独立同行基线）与浙大二院/中国农大关联实验室（张嵘/沈建忠、张建民/史力根、徐峰/夏景艳）

- **报告生成时间 (UTC)**：`2026-12-15T21:12:37Z`
- **严格零重叠校验（已程序化 `assert` 通过）**：对照全库 C1–C70 排除清单（`16,090` 条 DOI、`4,340` 条 PMID，含 C4/C7/C28/C29 及全部 5 篇 C29 种子论文），**`doi_overlap = 0`、`pmid_overlap = 0`、`intra_c71_overlap = 0`**。
- **总审计规模**：5 个严格互斥样本池共抓取未撤稿文献 **`889`** 篇，合法公开下载并完成全套零假阳性取证的开放 Source Data 工作簿论文 **`131`** 篇（**`542`** 个 `.xlsx/.xls` 文件），完成全文 OA XML 审计 **`449`** 篇（`statcheck` 统计决策错误 `0` 例），另登记付费墙目标文献 **`390`** 篇于 `need_institutional_pdf.csv`。

## 一、核心执行摘要（零假阳性核查结论）

1. **新发未撤稿 Excel 硬实锤 L1：`6 / 131` 篇（`4.58%`），100% 全部位于 Nature Portfolio 顶刊/高水平子刊**（*Nature Biotechnology* 2026 ×1、*Nature Immunology* 2022+2026勘误 ×1、*Nature Cell Biology* 2023 ×1、*Nature Chemical Biology* 2025 & 2026 ×2、*Nature Structural & Molecular Biology* 2026 ×1），**全部经过 R2 原始工作簿逐格 `assert` 断言核验（`formula_count = 0`）且对照官方图注/勘误原文排除所有良性复用**。
2. **诚实干净基线（L1-CLEAN 分母）**：全部 `131` 篇新发开放 Excel 论文中，**`125 / 131` 篇（`95.42%`）为 L1-CLEAN**；另审慎单列 **2 篇保守 L2 观察项**（*PNAS* 2026 `41941628`、*Commun Biol* 2026 `42014854`，均不计入 L1 率）及 **5 项跨模态 XML/组学合规问题**（3 篇未披露 ICLAC v14 误认细胞系 + 2 个未公开 BioProject）。
3. **浙大生研院（LSI）跨实验室双环对照惊人发现**：
   - **核心核查组 `C71_A1`（张龙 / 周芳芳）**：在剔除 C29 *Nature* 2024 + *NCB* 2025 跨论文 MST 克隆种子后，新发 30 篇开放 Excel 中再检出 **3 篇硬 L1（`3/30 = 10.00%`；合并 C29 达 `5/32 = 15.63%`）**！其中最震撼的是 **`PMID 35879450`（*Nature Immunology* 2022，张龙/周芳芳共同通讯）**：作者在 **2026-06-10 刚刚发表勘误（`s41590-026-02574-8`）**承认 4 处原始数据/图片复制粘贴错误并宣称*“全部统计 Source Data 已替换为 GraphPad Prism 直接导出的原始数据”*，但就在这份 **2026年6月全新替换的官方 Source Data 中，`Fig. 6l`（`mCherry-IRF7 2KQ` 突变体）与 `Fig. 7c lower`（`GFP-IRF3 Dual-Ac` 双乙酰化蛋白）跨蛋白、跨荧光标签的 `62 / 62` 个 FRAP 时间点 `ROI 1 (%)` 依然逐字完全相同！**
   - **独立同行基线组 `C71_A2`（浙大生研院 15 位非张龙独立 PI）**：21 篇 2023–2026 Nature 系开放 Excel 中检出 **2 篇硬 L1（`2/21 = 9.52%`；按独立 PI 计 `2/15 = 13.33%`，13/15 = 86.67% 独立 PI 完全 L1-CLEAN！）**——分别为 **`Shixian Lin`（林世贤，*NCB* 2023 `37945829`）**的跨荧光通道/跨蛋白 23/23 FRAP 克隆（`mCherry-YTHDF1-Mut == EGFP-G3BP1`），以及 **`Cunqi Ye`（叶存奇，*Nat Chem Biol* 2025 `39060393`）**的 `Extended Data Fig. 3i` 全部 4 种核苷 `93/94 (98.94%)` 非零三元组硬编码中点 `Rep3 = (Rep1+Rep2)/2` 扩充 `n=2 -> n=3`！
   - **统计检验结论**：张龙/周芳芳组与同院独立同行基线在 Excel L1 率上**无显著差异**（新发 `3/30` vs `2/21` Fisher 双侧 `p = 1.000`；合并 C29 `5/32` vs `2/21` `p = 0.690`），且**两者均与 C29 测得的浙大二院非心内科全院基线（`4/45 = 8.89%`）高度吻合（`2/21` vs `4/45`, `p = 1.000`）**！表明问题不仅是单一课题组孤立事件，更反映出约 9%–10% 的跨院系顶刊 Source Data 质控缺口（但同时 86.7% 同院独立 PI 依然干净，严守“绝不株连”原则）。
4. **浙大二院 / 中国农大三组 Ring-1 精准分化结论（科学昭雪 vs 真实复发）**：
   - **`C71_B1`（张嵘 / 沈建忠院士）— Excel 侧精准昭雪**：新发 **59/59 篇（`100.00%`）开放 Excel 完全 L1-CLEAN**，**0 条 `=(A+B)/2` 公式复发**（显著低于张龙/周芳芳组：新发 `p = 0.036`、合并 C29 `p = 0.0044`），证实 C29 *Nat Commun* 2022（`35393429`）370 条均值公式系单篇孤立事件；仅在非 Excel 侧发现 2 篇中国农大 `L02/HeLa` 细胞系合规问题（`36009217`, `36139911`）及 2 个浙大二院已发表但 NCBI 仍未释放的 BioProject（`PRJNA1037737`, `PRJNA1379233`）。
   - **`C71_B2`（张建民 / 史力根，浙大二院神外）— 零假阳性审慎清白**：新发 **17/17 篇（`100.00%`）开放 Excel 完全 L1-CLEAN**（经调取 S3 原始 DOCX 图注，审慎排除了 `40931631` `Sup 3C` 右侧未绘图的模板残留 `CD8` 列及 `41832195` 二维数位板物理零值）。
   - **`C71_B3`（徐峰 / 夏景艳，浙大二院感染科/放疗科）— 确诊真实实验室级复发信号！**：新发 4 篇开放 Excel 中检出 **1 篇 *Nature Biotechnology* 2026 硬 L1（`PMID 40664980`，`Fig 3d` 双重 10 鼠整行体温克隆：`PBS Day 2 == APC Day 2` 且 `APC Day 10 == APC Day 24`）**，合并 C29 种子 `41507189`（*Nat Commun* 2026）后**高达 `2 / 5 = 40.00%`**（对比 `C71_B1` `0/59` Fisher `p = 0.0056`），需列为高优先级持续关注对象！
5. **跨论文 5-Tuple 全局碰撞矩阵**：将全部 131 篇新发工作簿与 5 篇 C29 种子工作簿进行全对全精确 5-tuple 及 4 位小数尾数 5-tuple 碰撞扫描，**未发现新的跨论文整块克隆（`0` 例新增跨论文碰撞）**。

## 二、五大互斥样本池全景统计与诚实干净分母

| 样本池 | 调查对象 / 机构 | 消歧 RW 撤稿 | 未撤稿抓取 | 开放 XLSX 篇数 (文件数) | OA XML 篇数 | 新发 Excel **L1** (率) | **L1-CLEAN** 篇数 (率) | 保守 L2 | 跨模态 XML/组学 | 合并 C29 累计 L1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C71_A1_LongZhang_FangfangZhou` | Long Zhang (张龙, ZJU LSI) & Fangfang Zhou (周芳芳, 苏州大学/ZJU) | 0 | 178 | **30** (127) | 117 | **3** (10.00%) | **27** (90.00%) | 1 | ICLAC:1 / BP:0 | 5/32 (15.63%) |
| `C71_A2_ZJU_LSI_Baseline` | ZJU 生研院独立同行 Ring-3 基线 (15 位非张龙独立 PI) | 1 | 28 | **21** (157) | 14 | **2** (9.52%) | **19** (90.48%) | 1 | ICLAC:0 / BP:0 | 2/21 (9.52% papers; 2/15 = 13.33% distinct PIs) |
| `C71_B1_RongZhang_JianzhongShen` | Rong Zhang (张嵘, 浙大二院检验科) & 沈建忠院士 (中国农大) | 1 | 429 | **59** (181) | 183 | **0** (0.00%) | **59** (100.00%) | 0 | ICLAC:2 / BP:2 | 1/60 (1.67%) |
| `C71_B2_JianminZhang_LigenShi` | Jianmin Zhang (张建民) / Ligen Shi (史力根, 浙大二院神外) | 0 | 193 | **17** (61) | 110 | **0** (0.00%) | **17** (100.00%) | 0 | ICLAC:0 / BP:0 | 1/18 (5.56%) |
| `C71_B3_FengXu_JingyanXia` | Feng Xu (徐峰, 浙大二院感染科) / Jingyan Xia (夏景艳, 放疗科) | 0 | 61 | **4** (16) | 25 | **1** (25.00%) | **3** (75.00%) | 0 | ICLAC:0 / BP:0 | 2/5 (40.00%) |
| **合计 (C71 零重叠)** | **5 个互斥池（0 DOI / 0 PMID 重叠）** | **2** | **889** | **131** (542) | **449** | **6** (4.58%) | **125** (95.42%) | **2** | **ICLAC:3 / BP:2** | — |

> **注（浙大生研院 15 位独立 PI 基线名单）**：`Aiming Ren`, `Bin Zhao`, `Chao Jiang`, **`Cunqi Ye (L1: 39060393)`**, `Dong Fang`, `Fangwei Wang`, `Jianping Jin`, `Jianzhao Liu`, `Jin Jin`, `Jun Huang`, `Saiyong Zhu`, **`Shixian Lin (L1: 37945829)`**, `Wenjing Su`, `Xiangwei He (L2: 42014854)`, `Yijun Ruan`（**13 / 15 = 86.67% 独立 PI 完全 L1-CLEAN**）。

## 三、Fisher 精确检验与跨院系聚类对比

| 对比检验项 | 组 A | 组 B | Odds Ratio | 双侧 `p` | 单侧 `p` (A > B) |
|---|---|---|---:|---:|---:|
| C71-A1 LongZhang/FangfangZhou (New Only) vs C71-A2 ZJU LSI Independent Peers (Papers) | 3/30 (10.00%) | 2/21 (9.52%) | 1.056 | `1.00000` | `0.66861` |
| C71-A1 LongZhang/FangfangZhou (Combined w/ C29 Seeds) vs C71-A2 ZJU LSI Independent Peers (Papers) | 5/32 (15.62%) | 2/21 (9.52%) | 1.759 | `0.68972` | `0.41964` |
| C71-A1 LongZhang/FangfangZhou (Combined w/ C29) vs C71-A2 ZJU LSI Independent Peers (Distinct PIs) | 5/32 (15.62%) | 2/15 (13.33%) | 1.204 | `1.00000` | `0.60586` |
| C71-A1 LongZhang/FangfangZhou (New Only) vs C71-B1 RongZhang/JianzhongShen (New Only) | 3/30 (10.00%) | 0/59 (0.00%) | Inf | `0.03575` | `0.03575` |
| C71-A1 LongZhang/FangfangZhou (Combined w/ C29) vs C71-B1 RongZhang/JianzhongShen (Combined w/ C29) | 5/32 (15.62%) | 1/60 (1.67%) | 10.926 | `0.01822` | `0.01822` |
| C71-B3 FengXu/JingyanXia (Combined w/ C29) vs C71-B1 RongZhang/JianzhongShen (New Only) | 2/5 (40.00%) | 0/59 (0.00%) | Inf | `0.00496` | `0.00496` |
| C71-B3 FengXu/JingyanXia (Combined w/ C29) vs C29 SAHZU Ring-3 Hospital Baseline (4/45) | 2/5 (40.00%) | 4/45 (8.89%) | 6.833 | `0.10301` | `0.10301` |
| C71-A2 ZJU LSI Independent Peers (2/21) vs C29 SAHZU Ring-3 Hospital Baseline (4/45) | 2/21 (9.52%) | 4/45 (8.89%) | 1.079 | `1.00000` | `0.62797` |

## 四、全部 6 篇新发未撤稿 Excel 硬实锤 L1 逐格取证档案（100% 程序化 `assert` 核验）

### C71-L1-01｜PMID `35879450` — *Nature Immunology* (2022)｜`10.1038/s41590-022-01269-0`
- **归属样本池**：`C71_A1_LongZhang_FangfangZhou`｜**作者角色**：Co-Corresponding (Fangfang Zhou & Long Zhang)
- **关键作者**：Ziran Qin, Xiuwu Fang ... Heng Ru, Huasong Lu, Shixian Lin, Fangfang Zhou*, Long Zhang*
- **论文状态**：UNRETRACTED (June 10, 2026 Author Correction s41590-026-02574-8 FAILED to fix this!)
- **涉事工作簿与元数据**：`41590_2022_1269_MOESM10_ESM.xlsx (FIG.6) vs 41590_2022_1269_MOESM12_ESM.xlsx (FIG.7)`｜OOXML `<f>` 公式数 = **`0`**｜`docProps/core.xml`：`creator=ThinkPad; lastModifiedBy=Meenakshi S.K; created=2026-06-03T01:13:44Z; modified=2026-06-09T07:04:27Z`
- **异常类型**：**Cross-Protein / Cross-Tag 62-Point FRAP Verbatim Clone Surviving 2026 Author Correction**
- **精确单元格坐标**：`MOESM10::FIG.6 BC7:BC68 (Fig. 6l mCherry-IRF7 2KQ ROI 1 %) == MOESM12::FIG.7 AO5:AO66 (Fig. 7c lower GFP-IRF3 Dual-Ac ROI 1 %)`
- **逐格取证结论**：62/62 exact 3dp FRAP timepoints identical (0.996, 0.996, 0.361, 0.373, 0.370...) across TWO different proteins (IRF7 vs IRF3) & tags (mCherry vs GFP); ROI 2 (1/62) & ROI 3 (2/62) completely different; surviving INSIDE June 10, 2026 'directly exported from GraphPad Prism' replacement Source Data!

### C71-L1-02｜PMID `41748916` — *Nature Structural & Molecular Biology* (2026)｜`10.1038/s41594-026-01766-y`
- **归属样本池**：`C71_A1_LongZhang_FangfangZhou`｜**作者角色**：Co-Author (Long Zhang); Senior Corr is ZJU LSI colleague Huasong Lu & Fudan Jinchuan Hu
- **关键作者**：Co-author: Long Zhang (3rd-to-last); Corr: Huasong Lu* (ZJU LSI) & Jinchuan Hu* (Fudan)
- **论文状态**：UNRETRACTED (0 corrections)
- **涉事工作簿与元数据**：`41594_2026_1766_MOESM6_ESM.xlsx (Extended Fig. 4f & Fig. 3g)`｜OOXML `<f>` 公式数 = **`0`**｜`docProps/core.xml`：`creator=hi; lastModifiedBy=lee; created=2025-09-09T06:57:00Z; modified=2026-01-26T14:31:46Z`
- **异常类型**：**Massive Multi-Block 9dp Single-Cell Intensity Duplication (133 Cloned Cells across 3 Groups)**
- **精确单元格坐标**：`ED Fig. 4f Control-3h B34:B85==B171:B222 (52 consec, 90/105 at shift +137, 101 total dups/238); INTS12 KO G148:G168==G221:G241 (21 consec); Fig. 3g C63:C73==C94:C104 (11 consec)`
- **逐格取证结论**：133 verbatim 9-decimal-place single-cell fluorescence intensities duplicated across 3 distinct experimental groups in 2 panels (0 formulas).

### C71-L1-03｜PMID `42839083` — *Nature Chemical Biology* (2026)｜`10.1038/s41589-026-02328-5`
- **归属样本池**：`C71_A1_LongZhang_FangfangZhou`｜**作者角色**：Co-Corresponding (Long Zhang & Fangfang Zhou)
- **关键作者**：Co-Corr: Long Zhang*, Fangfang Zhou*, Xin-Hua Feng*, Jianzhao Liu*
- **论文状态**：UNRETRACTED (0 corrections)
- **涉事工作簿与元数据**：`41589_2026_2328_MOESM22_ESM.xlsx (ED8 :: Extended Data Fig. 8j)`｜OOXML `<f>` 公式数 = **`0`**｜`docProps/core.xml`：`creator=22731; lastModifiedBy=caojie; created=2026-06-29T11:49:57Z; modified=2026-06-29T11:49:57Z`
- **异常类型**：**Sorted-Tail 15-Cell Sample-Size Padding Beyond Caption n=60 (n=60 -> n=75)**
- **精确单元格坐标**：`ED8::P50:P64 == ED8::P65:P79 (RLIM M phase, 15 consecutive 9dp lowest cells 0.277612199..0.249168177)`
- **逐格取证结论**：Caption explicitly states n=37 (G2) and n=60 (M). H3pS10 G2=37, RLIM G2=37, H3pS10 M=60, yet RLIM M has 75 rows (60 unique) due to verbatim cloning of the lowest 15 sorted 9dp values (0 formulas).

### C71-L1-04｜PMID `37945829` — *Nature Cell Biology* (2023)｜`10.1038/s41556-023-01258-x`
- **归属样本池**：`C71_A2_ZJU_LSI_Baseline`｜**作者角色**：Independent ZJU LSI PI (Shixian Lin; non-Long Zhang)
- **关键作者**：Last/Co-Corr: Shixian Lin* (ZJU LSI), Chuan He* (UChicago)
- **论文状态**：UNRETRACTED (0 corrections)
- **涉事工作簿与元数据**：`41556_2023_1258_MOESM34_ESM.xlsx (EDFig10b vs EDFig10d)`｜OOXML `<f>` 公式数 = **`0`**｜`docProps/core.xml`：`creator=Administrator; lastModifiedBy=Administrator; created=2023-08-31T09:06:54Z; modified=2023-08-31T09:21:01Z`
- **异常类型**：**Cross-Channel / Cross-Protein 23-Point FRAP Replicate-1 Verbatim Clone**
- **精确单元格坐标**：`EDFig10b::E4:E26 (mCherry-YTHDF1-Mut Replicate-1) == EDFig10d::E4:E26 (EGFP-G3BP1 in YTHDF1-Mut Replicate-1)`
- **逐格取证结论**：All 23/23 6-decimal-place FRAP recovery points identical across two distinct fluorescence channels/proteins (mCherry-YTHDF1 vs EGFP-G3BP1), while Replicate-2 & Replicate-3 differ completely (0 formulas).

### C71-L1-05｜PMID `39060393` — *Nature Chemical Biology* (2025)｜`10.1038/s41589-024-01689-z`
- **归属样本池**：`C71_A2_ZJU_LSI_Baseline`｜**作者角色**：Independent ZJU LSI PI (Cunqi Ye; non-Long Zhang)
- **关键作者**：Last/Corr: Cunqi Ye* (ZJU LSI)
- **论文状态**：UNRETRACTED (0 corrections)
- **涉事工作簿与元数据**：`41589_2024_1689_MOESM12_ESM.xlsx (Sheet6 :: Extended Data Fig. 3i)`｜OOXML `<f>` 公式数 = **`0`**｜`docProps/core.xml`：`creator=; lastModifiedBy=; created=2015-06-05T18:19:34Z; modified=2024-06-09T09:20:08Z`
- **异常类型**：**Hardcoded Synthetic Midpoint Replicate-3 Fabrication (n=2 -> n=3, 93/94 Triples)**
- **精确单元格坐标**：`Sheet6 (Fig.S3i): Cytidine R6:R12, Adenosine R17:R23, Guanosine R28:R34, Uridine R39:R45 (merged 3-col headers B4:D4, B15:D15, B26:D26, B37:D37)`
- **逐格取证结论**：93/94 (98.94%) non-zero triples across ALL 4 nucleosides have Col3 hardcoded to 6dp as exact midpoint (Col1+Col2)/2 (0 formulas), under 3-subcolumn merged Prism headers matching 4-subcolumn replicate tables in Sheet1/3/4/5 (0/203, 1/177, 0/58, 0/147 midpoints).

### C71-L1-06｜PMID `40664980` — *Nature Biotechnology* (2026)｜`10.1038/s41587-025-02736-3`
- **归属样本池**：`C71_B3_FengXu_JingyanXia`｜**作者角色**：SAHZU Co-Corresponding (Feng Xu) & Co-Author (Jingyan Xia)
- **关键作者**：Co-Corr: Feng Xu* (SAHZU Infectious Dis), Ben Wang* (SAHZU Cancer Inst); Co-author: Jingyan Xia (SAHZU Rad Oncol)
- **论文状态**：UNRETRACTED (0 corrections)
- **涉事工作簿与元数据**：`41587_2025_2736_MOESM5_ESM.xlsx (Fig 3d)`｜OOXML `<f>` 公式数 = **`0`**｜`docProps/core.xml`：`creator=Microsoft Office User; lastModifiedBy=Microsoft Office User; created=2025-05-05T11:33:39Z; modified=2025-06-04T03:47:30Z`
- **异常类型**：**Double 10-Mouse Verbatim Core Body-Temperature Row Clones (Cross-Group & Cross-Day)**
- **精确单元格坐标**：`Fig 3d: (1) PBS Day 2 B4:K4 == APC Day 2 AP4:AY4 (10/10 mice); (2) APC Day 10 AP8:AY8 == APC Day 24 AP15:AY15 (10/10 mice)`
- **逐格取证结论**：TWO separate 10-mouse verbatim clones in n=10 MRSA lung infection temperature curves: (1) PBS vs APC Day 2 [37.7,37.2,37.4,36.2,37.9,37.7,37.9,37.2,38.1,37.7] (Day -2 & Day 0 differ completely); (2) APC Day 10 vs Day 24 [38.1,38,38.2,37.8,38.4,38.3,38.2,38.4,38,38.1] (0 formulas).

## 五、保守 L2 观察项（2 篇，不计入 L1 率）与跨模态 XML/组学发现（5 项）

| 编号 | 分级 | 样本池 | PMID / DOI | 期刊 (年份) | 核心证据与定位 |
|---|---|---|---|---|---|
| `C71-L2-01` | `L2_CONSERVATIVE_WATCHLIST` | `C71_A1_LongZhang_FangfangZhou` | `41941628` / `10.1073/pnas.2522978123` | *PNAS* (2026) | **Plotted MST Replicate-3 Overwritten with Replicate-1 (Raw Replicate-3 Present Adjacent)**：12/12 MST concentrations duplicated in plotted ΔFnorm column while genuine distinct raw Fnorm Rep3 sits adjacent; conservatively classified as L2 copy-paste corruption. |
| `C71-L2-02` | `L2_CONSERVATIVE_WATCHLIST` | `C71_A2_ZJU_LSI_Baseline` | `42014854` / `10.1038/s42003-026-10093-3` | *Communications Biology* (2026) | **Template-Overwrite Tail Splice Contaminating Mutant Column (18 WT Cells Spliced into Chr1ci-2)**：Fig. 2i has WT n=86 and Chr1ci-2 n=68; in Fig. S8c Chr1ci-2 has n=86 because 18 trailing WT values were left spliced beneath the 68 Chr1ci-2 values; conservatively classified as L2. |
| `C71-MM-01` | `MULTIMODAL_ICLAC_V14` | `C71_A1_LongZhang_FangfangZhou` | `28443643` / `10.1038/ncomms15021` | *Nature Communications* (2017) | **Undisclosed Misidentified Cell Line (MDA-MB-435 = M14 Melanoma, ICLAC-00018)**：Cultures and describes MDA-MB-435 as 'breast cancer cells' without disclosing M14 melanoma identity (ICLAC-00018). |
| `C71-MM-02` | `MULTIMODAL_ICLAC_V14` | `C71_B1_RongZhang_JianzhongShen` | `36009217` / `10.3390/antiox11081506` | *Antioxidants (Basel)* (2022) | **Undisclosed Misidentified Cell Line (L02 / HL-7702 = HeLa, ICLAC-00575)**：Uses L02 (HL-7702) as normal human hepatocyte model without disclosing HeLa contamination (ICLAC-00575). |
| `C71-MM-03` | `MULTIMODAL_ICLAC_V14` | `C71_B1_RongZhang_JianzhongShen` | `36139911` / `10.3390/antiox11091829` | *Antioxidants (Basel)* (2022) | **Undisclosed Misidentified Cell Line (L02 / HL-7702 = HeLa, ICLAC-00575)**：Uses L02 (HL-7702) as normal human hepatocyte model without disclosing HeLa contamination (ICLAC-00575). |
| `C71-MM-04` | `MULTIMODAL_WITHHELD_OMICS` | `C71_B1_RongZhang_JianzhongShen` | `38629492` / `10.1080/22221751.2024.2341975` | *Emerging Microbes & Infections* (2024) | **Withheld / Unreleased Raw Sequencing BioProject (PRJNA1037737)**：Live NCBI BioProject query returns count=0 and live web page found=False >2 years post-publication. |
| `C71-MM-05` | `MULTIMODAL_WITHHELD_OMICS` | `C71_B1_RongZhang_JianzhongShen` | `43107782` / `10.1002/advs.202512029` | *Advanced Science* (2026) | **Withheld / Unreleased Raw Sequencing BioProject (PRJNA1379233)**：Live NCBI BioProject query returns count=0 and live web page found=False post-publication. |

## 六、零假阳性（0% FP）审慎排除记录（展示严格医学/物理上下文核查标准）

| PMID | 样本池 | 期刊 (年份) | 初筛原始信号 | 人工核验排除依据 |
|---|---|---|---|---|
| `40931631` | `C71_B2_JianminZhang_LigenShi` | CNS Neurosci Ther 2025 | Sup Figure 3::C4:D7 == Sup Figure 4::C11:D14 (8/8 CD8 values) | 对照 S3 原始 DOCX 图注证实 Sup 3C 仅绘制单指标 TMEM119+IBA1+ (A4:B7), 右侧 CD8 列系套用 Sup 4C 模板后遗留的未绘图残留列; 审慎排除, 不计 L1。 |
| `41832195` | `C71_B2_JianminZhang_LigenShi` | Nat Commun 2026 | Figure 4f Full == Full - Vz (253/253) & Full == Full - Pressure | 2D 数位板书写落笔阶段 Vz≡0、抬笔悬空阶段 Pressure≡0, 消融该特征在物理上必然产生恒等输出, 100% 良性物理特性。 |
| `40311753` | `C71_B2_JianminZhang_LigenShi` | J Adv Res 2026 | 10 例 iNPH 患者基线元数据三表重复 | 同一批 10 例 iNPH 患者的三时点配对采样 (LCSF / pre-VCSF / post-VCSF), 临床基线一致属正常设计。 |
| `40404899` | `C71_A2_ZJU_LSI_Baseline` | Nat Chem Biol 2026 (Jianzhao Liu) | Fig. 3i (m6A-STG-arrays) == ED Fig. 5e (m6A-GSATII) | 图注明确定义 m6A-GSATII RNA 即转录自 STG 阵列, 属同一阳性对照组的跨图共享展示。 |
| `40783398` | `C71_B1_RongZhang_JianzhongShen` | Nat Commun 2025 | 同一人群按 Diet 与按 BMI 两次分层 | 同一临床队列的双向分层分析, 良性复用。 |
| `38944647` | `C71_B1_RongZhang_JianzhongShen` | Nat Commun 2024 | WT/Cecum 对照组跨面板复现 | 同一实验共享阴性对照, 良性。 |
| `38565805` | `C71_B1_RongZhang_JianzhongShen` | Nat Commun 2024 | 多组 OD 值在 0.039–0.042 高度一致 | 无菌肉汤空白/完全抑菌孔本底读数, 物理测量下限, 良性。 |
| `39527628` | `C71_B3_FengXu_JingyanXia` | PLoS Pathogens 2024 | Fig 6C (CHX/DMSO) 与 Fig 6D/E (Fluc CHX/DMSO) | 明确披露的同一环己酰亚胺半衰期对照曲线跨图复绘, 良性。 |
| `35879450 (FIG.7B)` | `C71_A1_LongZhang_FangfangZhou` | Nat Immunol 2022 | FIG. 7B 中 wt(=FIG.6H IRF3/IRF7-WT) | 表格表头已明确标注 '=FIG.6H', 属已披露共享对照, 未计入异常(本篇仅对未披露的 Fig. 6L IRF7-2KQ vs Fig. 7C IRF3-Dual-Ac 62/62 克隆定性 L1)。 |
