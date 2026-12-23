# Cluster C72 深度取证与全国顶级医院基线报告
## C56 环二延伸核查（厦大陈航姿/王占祥、武大张静、中大刘然义/卜宪章/彭振维）+ 北京协和医院（PUMCH）独立临床基线

- **生成时间 (UTC)**：`2026-12-15T20:52:18Z`
- **零重叠核验**：严格排除前序 `C1–C71`（`12,318` DOIs / `5,690` PMCIDs / `11,672` PMIDs）及 C56 全部原始检索集（检出并剔除 1 篇 C56 重叠 `PMID38997456`），程序断言 **`doi_overlap = 0, pmid_overlap = 0, pmcid_overlap = 0, intra_c72_overlap = 0`**。
- **总审计规模**：**`67` 篇**新增未撤稿开放 Excel 论文（**`252` 份** `.xlsx` 工作簿、**`948` 张**工作表）+ **`154` 篇** OA PMC 全文 XML 审计（`statcheck` 决策错误 `0` 例，ICLAC v14 错认细胞系 `1` 例，`68/68` 项公共测序/蛋白组编号 `100% LIVE`）+ **`262` 篇**无公开源数据/付费墙论文登记于 `need_institutional_pdf.csv`。
- **核心审计结果（0% 误报，逐格原始 XML 验证）**：检出 **`4` 篇新增未撤稿 Excel L1 确凿异常** + **`1` 篇 OA XML ICLAC v14 错认细胞系 L2**；全部 Excel 审计干净率 **`63/67 = 94.03%`**；**北京协和医院独立临床基线（30 位不同临床 PI）为 `2/30 = 6.67%`（95% Wilson CI `[1.85%, 21.32%]`，干净率 `28/30 = 93.33%`）**。

---

## 一、核心执行摘要与关键科学发现

1. **中大卜宪章 + 彭振维共同通讯组合再爆核级四图五检 L1（连续第 2 篇未撤稿重灾论文）**：继 C56 在 *Acta Pharmaceutica Sinica B* (2023, `PMC10466008`) 捕获 `31` 条活公式 `=I9*2.1` 篡改 FDR 之后，**完全相同的共同通讯团队（中山大学附属第一医院彭振维* + 中山大学药学院卜宪章*）**在 2025 年 *Cell Death & Disease* (`PMC12219831`, `10.1038/s41419-025-07807-6`) 源数据 `MOESM3_ESM.xlsx`（0 公式硬编码）中同时暴露四幅核心图表伪造：`Fig.6H → Fig.S6D` **30/30** 单元格 6 位小数原封不动仅改整数（$P < 10^{-180}$）、`Fig.S7D D1 → D2` **30/30** 单元格 5–6 位小数原封不动仅平移整数、`Fig.7B` (`36/95, P=1.41e-14`) 与 `Fig.7E` (**`72/116 = 62.1%, P=7.65e-46`**) 字面连续键盘顺子（`12.34, 23.45, 34.56, 45.67, 134.56, 234.56, 345.67, 456.78, 556.78`），以及 `Fig.1H` 小鼠瘤体积 Day 23 11 只小鼠中 5 只同以 `.453` 结尾 + 整百平移。与之鲜明对照，同属 C72-A3 的中山大学肿瘤防治中心**刘然义**独立审计样本 **`0` 例 L1（`100% CLEAN`）**。
2. **北京协和医院（PUMCH）全国一号医院基线正式锚定（`2/30 = 6.67%`，`93.33% CLEAN`，PubMed 2018–2026 撤稿率仅 `0.1928%`）**：严格限定末位作者隶属北京协和医院临床科室（剔除天津血液病研究所/阜外/肿瘤医院/基础所，30 位完全独立 PI，每 PI 仅采 1 篇），28/30 篇完全干净（含 12 篇高信号候选经逐格核验均证实为 KM 置信区间、2×2 小样本 OR、IEEE-754 浮点噪声、8-bit 灰度量化、float32 蛋白组量化等良性信号）。同时，该基线客观揭示**即便全国排名第一的顶尖医院亦无法对源数据造假与严重临床表污染完全免疫**：
   - **风湿免疫科 `PMC12405474` (*Nature Communications* 2025, 郑文洁* 末位通讯)**：`Fig.3B` 两个不同基因（`IL-6 mRNA` vs `TNF mRNA`, `miR-6501-5p`, `n=6`）全部 **6/6** 例重复后 7 位小数完全相同仅改十分位（`+0.2/+0.4/+0.2/+0.0/+0.4/+0.3`，**$P < 10^{-42}$**），且 `Fig.1D` 同现精确 `+4000.000 / -500.00000 / -3000.00000` 保尾平移；
   - **血管外科 `PMC12044721` (*BMC Medicine* 2025, 来志超* 末位通讯)**：发现队列 `Table S1a`（`n=100`，纳入分析 `n=87`）出现 **15 对（30/100=30.0%）** 患者共享 **52–53/53 项**血常规+肝肾功+电解质+血脂化验值逐位一致（含 7 对双方均纳入分析、5 对男女异性、年龄相差高达 16 岁），验证队列 `Table S1b`（`n=40`）再现 **5 对（10/40=25.0%）**（含 2 对男女异性，`ID=13` 男 75 岁 vs `ID=15` 女 75 岁 53/53 全同），双队列合计 **20 对（40/140=28.6%）**；且纳入分析的 `R19/R20` 整行右移 1 列导致已发表 `Table S1d` 血钠均值与标准差精确复现至全部 15 位有效数字（`Na Mean=137.412643678161, SD=20.6785576202809`），`q-value 2` 整列 32 行整体下移 21 行错位！
3. **客观公正的责任界定与干净分母**：
   - **武汉大学张静（C72-A2）**：除 C56 种子外新增审计 **`0/4` L1（`100% CLEAN`）**，且 6 条 Retraction Watch 粗匹配记录经核验 100% 为不同单位同名学者（同人记录 `0` 条）。
   - **厦大陈航姿 / 王占祥（C72-A1）**：全部 21 篇新增 Excel 中 `20/21` 干净（**陈航姿与王占祥任末位通讯的论文 `0/11 = 0.0%` L1，`100% CLEAN`**）；唯一 L1 为 `PMC6913916`（2019 *PLOS Biology*，WT 电生理输入输出曲线 `R229==R230` 8/8 六位小数克隆直接计入 `=AVERAGE` 与 `/SQRT(17)`），该文**唯一通讯作者为厦门大学 `Xin Wang*` (`wangx@xmu.edu.cn`)**，王占祥系第 22/31 位非通讯中间作者，绝不作连坐归因。
4. **跨医院与高校统计学定位（Exact Two-Sided Fisher Tests）**：北京协和医院（`2/30 = 6.67%`）与西安交大一附院（`2/34 = 5.88%, P=1.000`）、南方医院（`2/32 = 6.25%, P=1.000`）、浙大二院（`4/45 = 8.89%, P=1.000`）处于同一全国旗舰医院稳健区间，明显低于郑大一附院（`15.62%, OR=0.39`）与中科大附一院（`20.00%, OR=0.29`），而与 C56 高发异常簇（林圣彩/张宸崧 `6/14 = 42.86%`）呈显著统计学分离（**`OR = 0.10, P = 0.0080`**），再次强力印证问题高度聚集于特定课题组/实验室，而非全国顶尖医疗机构的普遍系统性崩坏；同时中大卜宪章/彭振维组合（含 C56 种子 `2/7 = 28.57%`）相对中大生科院纯净基线（`1/60 = 1.67%`）显著富集（**`OR = 23.60, P = 0.0270`**），而同组刘然义独立样本 `0/7` L1（`100% CLEAN`）。

---

## 二、分中心（Per-Hub）完整审计统计与干净分母

| Hub ID | 研究对象与定位 | 新增未撤稿 | 付费墙/无Excel | 审计Excel论文 | 工作簿(.xlsx) | 工作表 | 新增Excel L1 | 新增XML L2 | Excel干净数 | L1率 (95% Wilson CI) | 干净率 | 同人/全院RW |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `C72_A1_XMU_Chen_Wang` | Hang-Zi Chen (陈航姿, XMU SLS) & Zhanxiang Wang (王占祥, 1st Affil Hosp XMU) | 124 | 103 | **21** | 86 | 253 | **1** | 0 | 20 | **4.76%** [0.85%, 22.67%] | 95.24% | 1 |
| `C72_A2_WHU_JingZhang` | Jing Zhang (张静, Wuhan Univ MRI / Zhongnan Hosp, sole corr on C56 EMBO J 2023) | 15 | 11 | **4** | 20 | 20 | **0** | 0 | 4 | **0.00%** [0.00%, 48.99%] | 100.00% | 0 |
| `C72_A3_SYSU_Liu_Bu_Peng` | Ran-Yi Liu (刘然义, SYSUCC) & Xianzhang Bu (卜宪章, SYSU Pharm) & Zhenwei Peng (彭振维, SYSU 1st Hosp) | 119 | 107 | **12** | 48 | 258 | **1** | 1 | 11 | **8.33%** [1.49%, 35.39%] | 91.67% | 0 |
| `C72_B_PUMCH_Baseline` | Peking Union Medical College Hospital (PUMCH, 北京协和医院, 30 distinct clinical PIs, 2022-2026) | 71 | 41 | **30** | 98 | 417 | **2** | 0 | 28 | **6.67%** [1.85%, 21.32%] | 93.33% | 61 |
| **合计 (C72 Total)** | 4 个独立池（严格 0% 重叠 C1–C71） | **329** | **262** | **67** | **252** | **948** | **4** | **1** | **63** | **5.97%** | **94.03%** | — |

> **北京协和医院 2018–2026 宏观遥测（PubMed + Retraction Watch SQLite）**：PubMed 总发文量 **`22,303`** 篇，撤稿 **`43`** 篇（**`0.1928%`**），勘误 **`259`** 篇（**`1.1613%`**）；Retraction Watch 历史累计严格匹配北京协和医院记录 **`61`** 条。

---

## 三、全国医院基线与高校基线双侧 Fisher 精确检验（PUMCH 2/30 = 6.67% 锚点）

| 对照基准类别 | 对照机构 / 集群 | 对照组 L1/N (%) | 2×2 列联表 | 比值比 (OR) | 双侧 Fisher P 值 | 显著性 (α=0.05) |
|---|---|---:|---|---:|---:|---|
| 全国三甲医院基线 | SAHZU (浙大二院, C29 Ring-3) (4/45 = 8.89%) *(vs 2/30)* | 4/45 (8.89%) | `[[2, 28], [4, 41]]` | 0.73 | `1.0000` | 无显著差异 |
| 全国三甲医院基线 | FAH-ZZU (郑大一附院, C11 Ring-3) (5/32 = 15.62%) *(vs 2/30)* | 5/32 (15.62%) | `[[2, 28], [5, 27]]` | 0.39 | `0.4267` | 无显著差异 |
| 全国三甲医院基线 | USTC 1st Hosp (中科大附一院, C34 Ring-3B) (4/20 = 20.00%) *(vs 2/30)* | 4/20 (20.00%) | `[[2, 28], [4, 16]]` | 0.29 | `0.2017` | 无显著差异 |
| 全国三甲医院基线 | XJTU 1st Hosp (西安交大一附院, C3 Ring-3) (2/34 = 5.88%) *(vs 2/30)* | 2/34 (5.88%) | `[[2, 28], [2, 32]]` | 1.14 | `1.0000` | 无显著差异 |
| 全国三甲医院基线 | Nanfang Hosp (南方医院, C5 Ring-3 Lead) (2/32 = 6.25%) *(vs 2/30)* | 2/32 (6.25%) | `[[2, 28], [2, 30]]` | 1.07 | `1.0000` | 无显著差异 |
| 纯净高校/院所基线 | SYSU SLS Combined Clean (中大生科院合并, C51) (1/60 = 1.67%) *(vs 2/30)* | 1/60 (1.67%) | `[[2, 28], [1, 59]]` | 4.21 | `0.2567` | 无显著差异 |
| 纯净高校/院所基线 | SYSU SLS Pure Ring-3 (中大生科院纯R3, C51-A) (1/38 = 2.63%) *(vs 2/30)* | 1/38 (2.63%) | `[[2, 28], [1, 37]]` | 2.64 | `0.5792` | 无显著差异 |
| 纯净高校/院所基线 | IBP CAS Strict-Last (中科院生物物理所通讯, C45) (1/23 = 4.35%) *(vs 2/30)* | 1/23 (4.35%) | `[[2, 28], [1, 22]]` | 1.57 | `1.0000` | 无显著差异 |
| 纯净高校/院所基线 | IBP CAS All-Author (中科院生物物理所全口径, C45) (3/41 = 7.32%) *(vs 2/30)* | 3/41 (7.32%) | `[[2, 28], [3, 38]]` | 0.90 | `1.0000` | 无显著差异 |
| 纯净高校/院所基线 | XMU Senior Baseline (厦大生科/药学院, C26 R3) (2/44 = 4.55%) *(vs 2/30)* | 2/44 (4.55%) | `[[2, 28], [2, 42]]` | 1.50 | `1.0000` | 无显著差异 |
| 高发异常簇对照 | C56 Lin/Zhang Hub (林圣彩/张宸崧合并, C56) (6/14 = 42.86%) *(vs 2/30)* | 6/14 (42.86%) | `[[2, 28], [6, 8]]` | 0.10 | `0.0080` | **显著 (P < 0.05)** |
| 环二延伸对照 | SYSU SLS Combined Clean Baseline (1/60 = 1.67%) *(vs 2/7)* | 1/60 (1.67%) | `[[2, 5], [1, 59]]` | 23.60 | `0.0270` | **显著 (P < 0.05)** |

---

## 四、逐例确凿新增未撤稿发现（4 例 L1 + 1 例 OA-XML ICLAC L2，0% 误报）

### C72-A3-001 [L1] — PMC12219831 (2025 *Cell Death & Disease*, `10.1038/s41419-025-07807-6`)
- **所属模块**：C72-A3 中山大学 刘然义 / 卜宪章 / 彭振维（C56 APSB 2023 环二延伸） | **状态**：`UNRETRACTED` | **PMID**：`40651962`
- **作者角色与通讯归属**：匹配学者 `Zhenwei Peng & Xianzhang Bu`（`LAST & CO-LAST (Corresponding)`）；通讯作者：`Xin Yue*, Xianzhang Bu* (SYSU School of Pharmaceutical Sciences), Zhenwei Peng* (The First Affiliated Hospital, SYSU)`
- **证据文件**：`41419_2025_7807_MOESM3_ESM.xlsx (100 sheets, <f>=0, core.xml: creator='Lenovo', lastModifiedBy='真 项', modified='2025-03-31')`
- **中文取证摘要**：【未撤稿 L1 — 四图五检核级实锤，与 C56 APSB 2023 活公式造假（=I9*2.1）为完全相同的卜宪章+彭振维共同通讯团队】源数据 MOESM3_ESM.xlsx（100 张工作表、0 公式硬编码）四幅核心图表同时暴露极端伪造铁证：(1) Fig.6H（TRIM14-KO, Q2:S11）至 Fig.S6D（IU1-47+Necroptosis-Inh, H2:J11）跨越全部 10 个药物浓度共 30/30 个单元格保留全部 6 位小数尾部完全不变，仅手工修改整数位（+50/+45/+40/+30/+20/+10/-3 等，如 53.01031→103.01031、49.400985→99.400985，P < 1e-180）；(2) Fig.S7D 中 D1（DMSO NR, B3:D12）至 D2（DMSO, B17:D26）全部 30/30 个单元格保留 5–6 位小数完全一致并施加整数平移（-10/-20/-3，如 84.01151→74.01151、102.78152→92.78152）；(3) 细胞因子 ELISA 图 Fig.7B（36/95=37.9% 升序相邻键盘小数对，P=1.41e-14）与 Fig.7E（72/116=62.1% 升序相邻键盘对，P=7.65e-46）充斥字面顺子 12.34, 23.45, 34.56, 45.67, 134.56, 234.56, 345.67, 456.78, 556.78, 678.98；(4) 小鼠瘤体积 Fig.1H 出现 Day 23 11 只小鼠中 5 只同以 .453 结尾（732.453, 583.453, 574.453, 443.453, 573.453）及 Day 20 整百平移（377.495 vs 477.495、298.384 vs 498.384）。
- **技术复现细目**：MOESM3_ESM.xlsx (<f>=0, 100 sheets, lastModifiedBy='真 项'): (1) Fig.6H (Q2:S11) -> Fig.S6D (H2:J11): 30/30 cells across all 10 doses preserve all 6 decimal digits verbatim with round integer edits (+50,+45,+50,+40,+44,+47,+30,+18,+20,+10,-3,+1,+6,+4,-3; e.g. 53.01031->103.01031, 49.400985->99.400985, 11.213209->17.213209, P < 1e-180); (2) Fig.S7D D1 (B3:D12) -> D2 (B17:D26): 30/30 cells preserve 5-6 decimals with integer shifts (-10,-20,-3; e.g. 84.01151->74.01151, 102.78152->92.78152); (3) Fig.7B (36/95=37.9% asc kbd-pair decimals, binomial P=1.41e-14) & Fig.7E (72/116=62.1% asc, P=7.65e-46, literal 12.34, 23.45, 34.56, 45.67, 134.56, 234.56, 345.67, 456.78, 556.78, 678.98); (4) Fig.1H mouse tumor volumes: 5/11 Day-23 mice end in .453 + exact +100.000/+200.000 offsets (377.495 vs 477.495, 298.384 vs 498.384).

### C72-B-001 [L1] — PMC12405474 (2025 *Nature Communications*, `10.1038/s41467-025-63348-8`)
- **所属模块**：C72-B 北京协和医院（PUMCH）独立临床基线（30 位不同临床 PI） | **状态**：`UNRETRACTED` | **PMID**：`40885735`
- **作者角色与通讯归属**：匹配学者 `Wenjie Zheng`（`LAST (Corresponding)`）；通讯作者：`Hua Chen*, Wenjie Zheng* (Department of Rheumatology and Clinical Immunology, Peking Union Medical College Hospital)`
- **证据文件**：`41467_2025_63348_MOESM10_ESM.xlsx (9 sheets, <f>=0, core.xml: creator='Microsoft Office User', lastModifiedBy='Menghao Zhang', modified='2025-07-29')`
- **中文取证摘要**：【北京协和医院风湿免疫科 Nature Communications 2025 未撤稿 L1】源数据 MOESM10_ESM.xlsx（0 公式硬编码）两幅主图同时存在不可自然生成的保尾首位篡改铁证：(1) Fig.3B（HMDM 巨噬细胞转染 miR-6501-5p 模拟物后的两个不同基因 mRNA 表达，公开图注 n=6）中，IL-6 mRNA（R35: B35:G35）与 TNF mRNA（R46: B46:G46）全部 6/6 例生物学重复的后 7 位小数 100% 逐位完全一致，仅精准篡改十分位（+0.2, +0.4, +0.2, +0.0, +0.4, +0.3：0.44662285→0.64662285、0.39163676→0.79163676、0.53078872→0.73078872、0.65213914→0.65213914、0.32941168→0.72941168、0.50045064→0.80045064，随机巧合概率 P < 1e-42）；(2) Fig.1D（TNF 分泌，n=10）中 R56 出现 D56=4749.319 与 H56=8749.319（精确 +4000.000），R58（BD PMN exosomes）出现 B58=3266.72535 与 H58=2766.72535（精确 -500.00000，5 位小数完全一致）以及 C58=4450.04401 与 F58=1450.04401（精确 -3000.00000，5 位小数完全一致）。
- **技术复现细目**：MOESM10_ESM.xlsx (<f>=0, lastModifiedBy='Menghao Zhang'): (1) Fig3!B35:G35 (Fig.3B IL-6 mRNA, miR-6501-5p, n=6) vs Fig3!B46:G46 (Fig.3B TNF mRNA, miR-6501-5p, n=6, two distinct genes): ALL 6/6 replicates preserve all 7 trailing decimal digits verbatim with exact tenths-digit edits (+0.20000000, +0.40000000, +0.20000000, +0.00000000, +0.40000000, +0.30000000; 0.44662285->0.64662285, 0.39163676->0.79163676, 0.53078872->0.73078872, 0.65213914->0.65213914, 0.32941168->0.72941168, 0.50045064->0.80045064, P < 1e-42); (2) Fig1!R56/R58 (Fig.1D TNF production, n=10): D56(4749.319) vs H56(8749.319) exact +4000.000; B58(3266.72535) vs H58(2766.72535) exact -500.00000; C58(4450.04401) vs F58(1450.04401) exact -3000.00000.

### C72-B-002 [L1] — PMC12044721 (2025 *BMC Medicine*, `10.1186/s12916-025-04046-6`)
- **所属模块**：C72-B 北京协和医院（PUMCH）独立临床基线（30 位不同临床 PI） | **状态**：`UNRETRACTED` | **PMID**：`40312349`
- **作者角色与通讯归属**：匹配学者 `Zhichao Lai`（`LAST (Corresponding)`）；通讯作者：`Bao Liu*, Wei Sun*, Zhichao Lai* (Department of Vascular Surgery, Peking Union Medical College Hospital)`
- **证据文件**：`zip_Additional_file_1_tableS1.xlsx (Tables S1a-S1e, core.xml: creator='Chaonan Wang', lastModifiedBy='Chaonan Wang', modified='2024-11-02')`
- **中文取证摘要**：【北京协和医院血管外科 BMC Medicine 2025 未撤稿 L1 — 跨发现/验证双队列 20 对（40/140 例患者）临床化验单整行克隆含 7 对男女异性配对 + 15 位有效数字级已发表统计量错列污染】补充数据表 tableS1.xlsx 存在三层不可辩驳的严重临床数据完整性崩溃：(1) 发现队列 Table S1a（n=100，最终纳入 DIA-MS 分析 n=87）中存在 15 对（30/100=30.0%）不同编号、不同年龄（最大相差 16 岁）、不同斑块分型患者共享 52–53/53 项血常规+肝肾功+电解质+血脂全套检验指标逐位完全一致，其中 7 对（14/87=16.1%）双方均被纳入正式分析、5 对为不同性别（如 ID=4 73 岁女性 vs ID=228 68 岁男性 52/53 项全同；ID=21 58 岁男性 vs ID=64 74 岁女性 46/53 项全同）；(2) 独立验证队列 Table S1b（n=40）再现 5 对（10/40=25.0%）30–53/53 项检验指标全同配对（含 2 对男女异性，如 ID=13 75 岁男性 vs ID=15 75 岁女性 53/53 项 100% 一致），双队列合计 20 对（40/140=28.6%）；(3) 纳入分析的 R19（ID=20）与 R20（ID=21）整行右移 1 列（LD 214/152 误填入 ChE，血钾 4.1/3.8 误填入血钠 Na，尿酸 372/332 误填入血磷 P），直接导致已发表 Table S1d 血钠均数与标准差精确复现至全部 15 位有效数字（Na Mean=137.412643678161, SD=20.6785576202809，正常人血钠 SD≈2–3；ChE SD 膨胀至 26.86），且 Table S1d 的 W53:W84（q-value 2）整列 32/32 行系 V32:V63（p-value 2）整体下移 21 行的粘贴错位。
- **技术复现细目**：zip_Additional_file_1_tableS1.xlsx (lastModifiedBy='Chaonan Wang'): (1) Table S1a (n=100 total, n=87 included): 15 distinct patient pairs (30/100=30.0%) share 52-53/53 bit-exact CBC+liver+renal+electrolyte+lipid labs (U..BU), incl. 7 pairs (14/87=16.1%) BOTH included in DIA-MS analysis & 5 opposite-sex (M vs F) pairs up to 16 yrs apart (e.g. R5 ID=4 F 73 vs R98 ID=228 M 68: 52/53 exact; R7 ID=6 M 66 vs R79 ID=164 M 55: 53/53 exact; R20 ID=21 M 58 vs R32 ID=64 F 74: 46/53 + 1-col shift); (2) Table S1b (validation n=40): 5 MORE pairs (10/40=25.0%, incl. 2 opposite-sex: R14 ID=13 M 75 vs R16 ID=15 F 75 53/53 exact) -> combined 20 pairs (40/140=28.6%, 7 opposite-sex); (3) Included rows R19 & R20 shifted right by 1 col (K=4.1/3.8 in Na, LD=214/152 in ChE, UA=372/332 in P), reproducing published Table S1d Na Mean=137.412643678161, SD=20.6785576202809 to ALL 15 sig figs (and ChE SD=26.856); (4) Table S1d W53:W84 (q-value 2, 32 consecutive rows) == V32:V63 (p-value 2) shifted down by 21 rows.

### C72-A1-001 [L1] — PMC6913916 (2019 *PLOS Biology*, `10.1371/journal.pbio.3000525`)
- **所属模块**：C72-A1 厦门大学 陈航姿 / 王占祥（C56 JCI/SCLS 环二延伸） | **状态**：`UNRETRACTED` | **PMID**：`31774814`
- **作者角色与通讯归属**：匹配学者 `Zhanxiang Wang (MID; sole corr: Xin Wang*)`（`MID (Non-Corresponding; 22nd/31 authors; sole corr: Xin Wang* XMU)`）；通讯作者：`Xin Wang* (wangx@xmu.edu.cn, Xiamen University — sole corresponding; Zhanxiang Wang is non-corresponding middle author)`
- **证据文件**：`pbio.3000525.s001.xlsx :: Fig 3 (panel Fig 3F; core.xml: creator='Marjan', lastModifiedBy='曾凡伟', modified='2019-10-18')`
- **中文取证摘要**：【PLOS Biology 2019 未撤稿 L1 — 特别客观署名标注：王占祥为非通讯中间作者（第 22/31 位），唯一通讯作者为厦门大学 Xin Wang* (wangx@xmu.edu.cn)】源数据 pbio.3000525.s001.xlsx :: Fig 3（panel Fig 3F，海马突触输入-输出电生理曲线 20–160 μA）中，WT 对照组第 R229 行（B229:I229）与紧邻第 R230 行（B230:I230）全部 8/8 个 6 位小数电生理幅值 100% 逐位完全复制（6.453624, 9.710979, 13.17567, 17.33139, 17.97211, 30.48395, 28.92446, 33.93486，P < 1e-40），而同一两行右侧 CAM-USP6 组（J229:N229 vs J230:N230）为完全独立的真实记录；且底部汇总行 R254（=AVERAGE(B228:B244)）与 R255（=STDEV(B228:B244)/SQRT(17)）活公式同时计入 R229 与 R230 两行，直接将 WT 真实样本量由 16 人为膨胀至 17 并向下拉偏 WT 均值曲线。
- **技术复现细目**：pbio.3000525.s001.xlsx::Fig 3 (Fig 3F, WT 20-160 uA input-output curve): B229:I229 == B230:I230 across all 8/8 6-decimal fEPSP amplitudes (6.453624, 9.710979, 13.17567, 17.33139, 17.97211, 30.48395, 28.92446, 33.93486, P < 1e-40), whereas CAM-USP6 recordings on the exact same two rows (J229:N229 vs J230:N230) are completely distinct. Bottom live summary formulas R254=AVERAGE(B228:B244) and R255=STDEV(B228:B244)/SQRT(17) include BOTH duplicated rows, inflating WT n from 16 to 17 and biasing the WT curve downward (33.93 vs mean 89.90 at 160 uA). Responsibility attribution: sole corresponding author is Xin Wang* (wangx@xmu.edu.cn); Zhanxiang Wang is non-corresponding middle author (22nd/31).

### C72-A3-002 [L2] — PMC6836669 (2019 *Journal of Experimental & Clinical Cancer Research*, `10.1186/s13046-019-1419-1`)
- **所属模块**：C72-A3 中山大学 刘然义 / 卜宪章 / 彭振维（OA XML 细胞系核查） | **状态**：`UNRETRACTED` | **PMID**：`31694662`
- **作者角色与通讯归属**：匹配学者 `Zhenwei Peng (MID; corr: Qi Zhou*, Sui Peng*)`（`MID (5th/11 authors; corr: Qi Zhou*, Sui Peng*)`）；通讯作者：`Qi Zhou*, Sui Peng* (The First Affiliated Hospital, Sun Yat-sen University; Zhenwei Peng is 5th non-corresponding author)`
- **证据文件**：`PMC6836669 JATS Full-Text XML (Materials and Methods; xlsx_audited_count=0 — counted strictly in XML suite, separate from Excel L1 rate)`
- **中文取证摘要**：【OA XML ICLAC v14 错认细胞系 L2 — 独立于 Excel 分母统计】论文将 ICLAC v14 明确列为 HeLa 污染错认细胞系的 SMMC-7721 作为 4 株核心肝癌细胞系之一用于克隆形成、流式、γ-H2AX 及 RNA-seq 实验，且在方法部分声称已通过 STR 鉴定（'SMMC-7721... were purchased from the Cell Bank of CAS and confirmed by STR'）；彭振维为第 5 非通讯作者，通讯作者为 Qi Zhou*、Sui Peng*。
- **技术复现细目**：ICLAC v14 confirmed HeLa-contaminated cell line SMMC-7721 used as primary HCC model (colony formation, flow cytometry, gamma-H2AX, RNA-seq) while Methods claims 'confirmed by STR'. Audited via OA PMC XML suite (xlsx_audited_count=0; excluded from Excel-L1 denominator).

---

## 五、零误报质量控制：人工逐格复核并排除的 19 类良性信号

| Hub | 论文 | 逐格复核后排除原因（确认为良性/CLEAN） |
|---|---|---|
| `C72_B_PUMCH_Baseline` | PMC10475135 (2023 Nat Commun) | Live formulas =F41+4.077 / =F41-24.517 are legitimate Kaplan-Meier Mean ± 95%CI bounds. |
| `C72_B_PUMCH_Baseline` | PMC13863482 (2026 Nat Med) | ST23 identical Odds Ratios arise from exact small-count 2x2 contingency ties (2/9, 1/2, 2/3). |
| `C72_B_PUMCH_Baseline` | PMC10159618 (2023 eLife) | {4,5,6} digit deficit caused by IEEE-754 float serialization tails (...999999999 / ...0000000001). |
| `C72_B_PUMCH_Baseline` | PMC11731049 (2025 Nat Commun) | Fig 2a quantized steps (0.03372549 / 0.05058824 / 0.06745099) are exact 2,3,4 * k/255 8-bit grayscale steps. |
| `C72_B_PUMCH_Baseline` | PMC9209506 (2022 Cell Discov) | MOESM3 seq6 hits occur in >10,000-row 16-digit float p-value tables (expected by Poisson chance); MOESM8 ±x symmetric pairwise diffs. |
| `C72_B_PUMCH_Baseline` | PMC12868004 (2025 STTT) | Table S3 log2 proteomics matrix (9 chance midpoints across thousands of cells). |
| `C72_B_PUMCH_Baseline` | PMC13443604 (2026 Nat Commun) | Supplementary Data 10 LC-MS fatty acid calibration standard curves (R2, Recovery%, RSD%). |
| `C72_B_PUMCH_Baseline` | PMC12049455 (2025 Commun Med) | MOESM5 Wilcoxon P-value / BH-adjusted FDR column ties (FDR=0.97 across non-significant taxa). |
| `C72_B_PUMCH_Baseline` | PMC11452968 (2024 J Transl Med) | HIVHBV_statistics rows R19/R27 ('median') == R22/R30 ('Percentile 50') — mathematically identical definitions. |
| `C72_B_PUMCH_Baseline` | PMC10668393 (2023 J Transl Med) | 5 seq6 hits in 28,000-row 15-digit float scRNA-seq marker tables (expected ~2.8 by random Poisson chance). |
| `C72_B_PUMCH_Baseline` | PMC10478377 (2023 J Transl Med) | Table S2 sorted by P.Value; adjacent genes C9orf40 (t=3.120337) & MIR32 (t=-3.120329) have matching |t|. |
| `C72_B_PUMCH_Baseline` | PMC9135696 (2022 Cell Rep) | Tables S3-S5 trailing fractions (.6796875=87/128, .421875=27/64, .9375=15/16) are binary float32 DIA/TMT quantization. |
| `C72_A1_XMU_Chen_Wang` | PMC11358276 (2024 Nat Commun, 45 xlsx) | Raw LC-MS sheets copied to 数据处理 sheets; CHG-5 column explicitly labeled side-by-side 'for prism'; NMR blank subtraction live formulas (=C22-1.403); Tecan plate reader OD 0.31-0.32 narrow range. |
| `C72_A1_XMU_Chen_Wang` | PMC11520580 (2024 Stem Cell Res Ther) | C-T308 vs C-T14 are chemical structural isomers (C4H7NO3, 117.0426 Da) mapping to the same LC-MS feature. |
| `C72_A1_XMU_Chen_Wang` | PMC11709107 (2025 Aging Cell) | MaxQuant proteomics table capping absent-in-one-group ratios at 0.001 / 1000. |
| `C72_A2_WHU_JingZhang` | PMC12826982 (2025 Virol Sin) | Tables S3 & S4 identical rows are exact k/19 (step=0.05261835) low-read-count edgeR/DESeq2 ties. |
| `C72_A3_SYSU_Liu_Bu_Peng` | PMC10545747 (2023 Nat Commun) | Fig S4b raw BLI/SPR kinetic sensorgrams (-37.5s..) & Fig S7 normal dose-response. |
| `C72_A3_SYSU_Liu_Bu_Peng` | PMC11870738 (2025 JCI) | s013 seq6 hits are exact k/81 rational fractions (17/81, 32.5/81, 8/81); s011 low-cardinality clinical integers. |
| `C72_A3_SYSU_Liu_Bu_Peng` | PMC11266571 / PMC5992159 / PMC8657281 | Training-set repeated in Total-cases column; binary clinical codes (0/1/2); shared genomic POS coordinates across tumor subclones. |

---

## 六、北京协和医院（PUMCH）30 位独立审计临床 PI 清单（2022–2026）

| # | Wave | Paper Key | Year | Journal | DOI | 末位临床 PI | Excel 文件数 | 审计结论 |
|---:|---:|---|---:|---|---|---|---:|---|
| 1 | W1 | `PMC12868004` | 2026 | Signal transduction and target | `10.1038/s41392-025-02554-8` | Ling Leng | 4 | CLEAN |
| 2 | W1 | `PMC13376731` | 2026 | Nature communications | `10.1038/s41467-026-72962-z` | Bao Liu | 5 | CLEAN |
| 3 | W1 | `PMC13443604` | 2026 | Nature communications | `10.1038/s41467-026-74591-y` | Qiwen Yang | 2 | CLEAN |
| 4 | W1 | `PMC13817016` | 2026 | Nature communications | `10.1038/s41467-026-79186-1` | Nan Wu | 1 | CLEAN |
| 5 | W1 | `PMC13863482` | 2026 | Nature medicine | `10.1038/s41591-026-04737-4` | Lan Zhu | 3 | CLEAN |
| 6 | W1 | `PMID43173287` | 2026 | Nature aging | `10.1038/s43587-026-01274-0` | Guiyou Liu | 1 | CLEAN |
| 7 | W1 | `PMC11731049` | 2025 | Nature communications | `10.1038/s41467-024-55505-2` | Zhanqi Zhao | 1 | CLEAN |
| 8 | W1 | `PMC12040280` | 2025 | PLoS biology | `10.1371/journal.pbio.3003126` | Yang Du | 1 | CLEAN |
| 9 | W1 | `PMC12122724` | 2025 | Nature communications | `10.1038/s41467-025-60028-5` | Lin Lu | 4 | CLEAN |
| 10 | W1 | `PMC12405474` | 2025 | Nature communications | `10.1038/s41467-025-63348-8` | Wenjie Zheng | 6 | **C72-B-001 (L1)** |
| 11 | W1 | `PMC10066231` | 2023 | Nature communications | `10.1038/s41467-023-37527-4` | Zhi-Cheng Jing | 4 | CLEAN |
| 12 | W1 | `PMC10159618` | 2023 | eLife | `10.7554/elife.80365` | Mei Li | 7 | CLEAN |
| 13 | W1 | `PMC10475135` | 2023 | Nature communications | `10.1038/s41467-023-41177-x` | Yuehong Zheng | 1 | CLEAN |
| 14 | W1 | `PMC10724272` | 2023 | Nature communications | `10.1038/s41467-023-43380-2` | Meng Xiao | 5 | CLEAN |
| 15 | W1 | `PMC9209506` | 2022 | Cell discovery | `10.1038/s41421-022-00402-5` | Xiao Long | 11 | CLEAN |
| 16 | W2 | `PMC13139480` | 2026 | NPJ precision oncology | `10.1038/s41698-026-01378-1` | Naixin Liang | 5 | CLEAN |
| 17 | W2 | `PMC13270683` | 2026 | BMC medicine | `10.1186/s12916-026-04887-9` | Bing Han | 2 | CLEAN |
| 18 | W2 | `PMC13281811` | 2026 | Science advances | `10.1126/sciadv.adz0887` | Yamei Niu | 6 | CLEAN |
| 19 | W2 | `PMC11670307` | 2025 | Clinical and translational med | `10.1002/ctm2.70143` | Lei Li | 1 | CLEAN |
| 20 | W2 | `PMC12044721` | 2025 | BMC medicine | `10.1186/s12916-025-04058-2` | Zhichao Lai | 6 | **C72-B-002 (L1)** |
| 21 | W2 | `PMC12049455` | 2025 | Communications medicine | `10.1038/s43856-025-00876-w` | Xingming Chen | 6 | CLEAN |
| 22 | W2 | `PMC12663339` | 2025 | Communications medicine | `10.1038/s43856-025-01221-x` | Yuxiu Li | 2 | CLEAN |
| 23 | W2 | `PMC10349853` | 2023 | Cell death & disease | `10.1038/s41419-023-05970-2` | Zhigang Ji | 1 | CLEAN |
| 24 | W3 | `PMC12822095` | 2026 | Journal of translational medic | `10.1186/s12967-025-06901-9` | Yulin Jiang | 1 | CLEAN |
| 25 | W3 | `PMC13523427` | 2026 | Journal of translational medic | `10.1186/s12967-026-08471-w` | Shunda Du | 1 | CLEAN |
| 26 | W3 | `PMC11452968` | 2024 | Journal of translational medic | `10.1186/s12967-024-05681-y` | Taisheng Li | 2 | CLEAN |
| 27 | W3 | `PMC10478377` | 2023 | Journal of translational medic | `10.1186/s12967-023-04477-w` | Xuejun Zeng | 1 | CLEAN |
| 28 | W3 | `PMC10668393` | 2023 | Journal of translational medic | `10.1186/s12967-023-04730-2` | Xunyao Wu | 1 | CLEAN |
| 29 | W3 | `PMC8722033` | 2022 | Journal of translational medic | `10.1186/s12967-021-03202-9` | Juntao Liu | 2 | CLEAN |
| 30 | W3 | `PMC9135696` | 2022 | Cell reports | `10.1016/j.celrep.2022.110955` | Shu-Yang Zhang | 5 | CLEAN |
