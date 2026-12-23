# Cluster C15 深度取证审计报告：南京鼓楼医院 / 南京大学模式动物研究所（MARC）骨骼肌双 L1 集群（Ring 1–3 全口径扩展与院所基线）

- **报告生成时间 (UTC)**：`2026-12-15T18:02:13Z`
- **审计团队**：Cluster-Expansion Specialist Team **C15**（R2 专属隔离目录 `/home/auditor/10T3/paper_audit/cluster_C15_nju_ustc/`）
- **核心聚焦对象**：南京大学模式动物研究所（MARC）/ 南京鼓楼医院双 L1 种子课题组——**陈帅 (`Shuai Chen`, `32025019`)**、**甘振继 (`Zhenji Gan`, `32425019`)**，核心合作者 **朴海龙 (`Hai-Long Piao`, 中科院大连化物所)**（Ring 2），以及同单位 **50 个其他独立课题组**（Ring 3 院所基线）。
- **USTC `32025017` 分工移交声明**：按主控协调员指令，因 **Agent 18** 已在 `Zhi Zhang`（中国科大 / 附一院 `32025017`）名下新挖出 2 篇 2025 L1（`PMC12003881` RM-ANOVA 显著性反转、`PMC11714174` 3 处 t 检验决策反转），与原种子 `PMC12847740` 构成三连 L1 并由 Agent 18 全面接管；C15 已将 USTC 137 篇目录及 17 篇/81 份工作簿原始扫描归档于 R2，**未重复计入本报告 C15 新增命中总数**。

## 一、核心结论一览（Zero-FP 逐格原始 XML/OpenPyXL 人工复核通过）

1. **NJU/鼓楼 + Ring 2 核心取证规模**：在 527 篇 PubMed XML（剔除 22 篇非论著勘误通知与 14 篇天津医科大学神经外科 `Xin-Yu Yang` 同名异人）中遴选 386 篇未撤稿论著，对其中拥有公开 Nature/Springer ESM 或 AWS S3 `pmc-oa-opendata` 源数据工作簿（含 Ring 1 压缩包深度解包提取的 `PMC7505845` 15 份工作簿与 `PMC13748538` 8 份工作簿）的 **102 篇 NJU/Ring 2/Ring 3 论文、418 份 Excel 工作簿**（连同归档 USTC 共 119 篇、499 份工作簿）完成了全套零假阳取证检测及逐格人工 XML 复核。
2. **新增未撤稿实锤总数**：共新发现并 100% 人工确认 **17 篇未撤稿异常论文（16 篇 L1 铁证 + 1 篇 L2 保守定级）**；全部 17 篇均经 `retraction_watch.sqlite`（74,615 条）与 PubMed XML 核实为 **UNRETRACTED（未撤稿）**，其中 16/17 篇 **0 勘误 / 0 关切声明**，仅 1 篇（`PMID 35995997`）存在与涉事 Fig 4B 无关的出版商排版更正（`PMID 36068349`）。
3. **种子课题组显著富集（2.14×–3.17× 院所基线）**：
   - **Ring 1 NJU 双种子组（陈帅 + 甘振继）**：23 篇已审计（21 篇非种子 + 2 篇原种子，106 份工作簿）→ **新发现 5 篇 L1**（陈帅组 **3/12 = 25.0%**、甘振继组 **2/8 = 25.0%**、合作篇 `PMC8031738` **0/1 CLEAN**），**样本外 L1 率 = 23.8% (5/21)**，**清白率 = 76.2% (16/21)**；含 2 篇原种子达 **30.4% (7/23)**。
   - **Ring 2 核心合作者（朴海龙 DICP）**：27 篇已审计（148 份工作簿，覆盖 15 个不同末位通讯组）→ **新发现 6 篇 L1（22.2%，清白率 77.8% = 21/27）**，含 1 篇朴海龙共同通讯（`PMC11014849` 136/136 散点矩阵全同）及 5 篇合作作者论文。
   - **Ring 3 院所其他独立课题组基线（MARC NJU + 南京鼓楼医院，完全排除 Ring 1/2）**：52 篇已审计（164 份工作簿，覆盖 **50 个不同末位通讯 PI**）→ **新发现 5 篇 L1 (9.6%) + 1 篇 L2 (1.9%)**，**清白率 = 88.5% (46/52)**；其中严格由 NJU/MARC/鼓楼 PI 担任末位通讯的 27 篇子集中为 **3 篇 L1 (11.1%) + 1 篇 L2 (3.7%)**，**清白率 = 85.2% (23/27)**。
   - **集群富集倍数**：Ring 1 NJU 样本外 L1 率 (`23.8%`) ÷ Ring 3 全部院所基线 (`9.6%`) = **2.48×**（含原种子 `30.4%` vs `9.6%` = **3.16×**）；对比严格 NJU 末位通讯 Ring 3 基线 (`11.1%`) = **2.14×**；Ring 2 朴海龙 (`22.2%`) ÷ Ring 3 (`9.6%`) = **2.31×**。
4. **跨年度作案指纹延续（核心发现）**：
   - **陈帅组 (`32025019`)**：Seed 1 (`PMC12627490`, 2025, 一作 `Xinyu Yang`, 通讯 `Shuai Chen`/`Hong-Yu Wang`, `Pax7 == Myog` 16/16 跨基因 qPCR 复制) 与同团队 2022 年 *Nat Commun* (`PMC9270398`, `C15-R1-02`, 含**同一一作 `Xinyu Yang`** 与**同一通讯 `Shuai Chen`/`Hong-Yu Wang`**, `Pparγ == Srebp1` 24/24 跨基因 qPCR 复制) 及 2022 年 *PLOS Biol* (`PMC8809606`, `C15-R1-03`, `Fatp2 == Fatp5` 8/8 跨基因 qPCR 复制) 呈现**完全一致的跨基因 qPCR 复制模式**；更早 2020 年 *Nat Commun* ZIP 隐藏源数据 (`PMC7505845`, `C15-R1-01`, `Shuai Chen` 共同通讯) 检出 **38/40 单元格保留 13 位浮点尾数的十位数手工篡改 (`p < 10^-200`) 与 10 位有效数字常数缩放**。
   - **甘振继组 (`32425019`)**：Seed 2 (`PMC12749971`, 2025, 一作 `Likun Yang`, 二作 `Lin Liu`, 通讯 `Zhenji Gan`) 与同组 2023 年 *Nat Commun* (`PMC10628247`, `C15-R1-04`, **共同一作同为 `Likun Yang`**, 末位通讯 `Zhenji Gan`) 检出**跨双基因敲除小鼠品系 (`AMPK-DKO` vs `PGC-1α-DKO`) `Vegfa120` 整行复制 + 跨标志物 (`PDGFRβ` vs `NG2`) 15 位浮点复制**；2022 年 *Nat Metab* 合作文 (`PMID 36123394`, `C15-R1-05`, 含 `Zhenji Gan` 与 **Seed 2 二作 `Lin Liu`**) 检出 `hPpargc1a-WT == hXbp1` **882/882 格全同**与 **14 只小鼠精确 `+4.0000 g` 增重**。
   - **Ring 3 院所重磅独立铁证**：南京鼓楼医院胃肠疝外科 `Yujun Song` 末位通讯 2025 年 *Nat Commun* (`PMC12092798`, `C15-R3-01`) 在 `Figure 7b` 残留 **18 个活体 `=NORMINV(RAND(),221,41.3)` 随机数生成公式直接喂给均值/标准差**；鼓楼医院核医学科合作 2026 年 *Nat Commun* (`PMC13022077`, `C15-R3-02`) 跨 6 表出现 **206 个 `123456789`/`987654321` 键盘顺排伪造数字**；MARC `Chao-Jun Li` 2020 *Nat Commun* (`PMC7002740`, `C15-R3-03`) 出现 **`iWAT DNA == eWAT DNA` 36/36 格跨脂肪组织复制**；鼓楼医院骨科 `Baosheng Guo`/`Qing Jiang` + MARC `Yun Stone Shi`/`Guiquan Chen` 2024 *Nat Metab* (`PMID 38409606`, `C15-R3-04`) 出现 **70/70 行 6 位小数连续列全同**。

## 二、Ring 1–3 精确分母、清白率与富集倍数表

| 层级 / 子群 | 未撤稿目录数 | 已审计论文数（含种子） | 非种子审计分母 | 审计工作簿数 | 独立末位 PI 数 | 新增 L1 | 新增 L2 | 非种子清白数（清白率） | 样本外 L1 率 | 含种子 L1 率 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ring 1A: 陈帅 `Shuai Chen` (`32025019`) | 39 | 13 | 12 | 48 | 7 | 3 | 0 | 9/12 (75.0%) | **25.0%** | 30.8% |
| Ring 1B: 甘振继 `Zhenji Gan` (`32425019`) | 36 | 9 | 8 | 57 | 5 | 2 | 0 | 6/8 (75.0%) | **25.0%** | 33.3% |
| Ring 1 联合: 陈帅 + 甘振继合著 | 2 | 1 | 1 | 1 | 1 | 0 | 0 | 1/1 (100.0%) | 0.0% | 0.0% |
| **Ring 1 NJU 双种子合计** | 77 | 23 | 21 | 106 | 12 | 5 | 0 | **16/21 (76.2%)** | **23.8%** | **30.4%** |
| Ring 2: 朴海龙 `Hai-Long Piao` (DICP) | 96 | 27 | 27 | 148 | 15 | 6 | 0 | 21/27 (77.8%) | **22.2%** | 22.2% |
| Ring 3A: MARC NJU 其他课题组（全口径） | 31 | 21 | 21 | 82 | 20 | 2 | 1 | 18/21 (85.7%) | 9.5% | 9.5% |
| └─ 其中：严格 NJU/MARC 末位通讯子集 | — | 13 | 13 | — | 12 | 2 | 1 | 10/13 (76.9%) | 15.4% | — |
| Ring 3B: 南京鼓楼医院其他课题组（全口径） | 45 (池84) | 31 | 31 | 82 | 30 | 3 | 0 | 28/31 (90.3%) | 9.7% | 9.7% |
| └─ 其中：严格鼓楼/NJU 末位通讯子集 | — | 14 | 14 | — | 13 | 1 | 0 | 13/14 (92.9%) | 7.1% | — |
| **Ring 3 院所基线合计（50 独立 PI）** | 76 | 52 | 52 | 164 | 50 | 5 | 1 | **46/52 (88.5%)** | **9.6%** | **9.6%** |
| └─ 严格 NJU/MARC/鼓楼末位通讯合计 | — | 27 | 27 | — | 25 | 3 | 1 | 23/27 (85.2%) | 11.1% | — |
| **C15 主体总计 (Ring 1 NJU + R2 + R3)** | 249 | 102 | 100 | 418 | — | **16** | **1** | **83/100 (83.0%)** | **16.0%** | 17.6% |
| *(归档移交)* Ring 1 USTC `32025017` (交 Agent 18) | 137 | 17 | 16 | 81 | — | 交 Agent 18 | — | R2 已归档 | — | — |

## 三、原验证种子清单（不计入本次 17 篇新增命中）

- **SEED-1 (`32025019`)**: `41253787` / `PMC12627490` (`10.1038/s41467-025-65141-z`, *Nature Communications* 2025) — Shuai Chen / Hong-Yu Wang (南京大学模式动物研究所 MARC / 南京鼓楼医院)。已验证缺陷：Fig S12b (Pax7) == Fig S12d (Myog): 16/16 6位小数 qPCR 数值逐位完全一致。归属：Cluster C15 (NJU/Drum Tower 核心聚焦)。
- **SEED-2 (`32425019`)**: `41298552` / `PMC12749971` (`10.1038/s41467-025-66684-x`, *Nature Communications* 2025) — Zhenji Gan / Hai-Long Piao (南京大学模式动物研究所 MARC / 南京鼓楼医院 + 中科院大连化物所 DICP)。已验证缺陷：Extended Data Fig. 1: AchRδ == Utrn 12/12 6位小数 qPCR 数值逐位完全一致。归属：Cluster C15 (NJU/Drum Tower 核心聚焦)。
- **SEED-3 (`32025017`)**: `41436468` / `PMC12847740` (`10.1038/s41467-025-67765-7`, *Nature Communications* 2025) — Xiaoqing Chai / Zhi Zhang / Sheng Wang / Peng Cao (中国科学技术大学附属第一医院 / USTC)。已验证缺陷：Control Mouse #9 vs #10 5/5 给药后时间点数值逐位完全一致。归属：已移交 Agent 18 专项深挖 (Agent 18 已在 Zhi Zhang 名下新发现 PMC12003881 与 PMC11714174 两篇 2025 L1，形成三连 L1；C15 仅在 R2 归档 137 篇目录及 17 篇/81 份工作簿原始扫描结果，不重复计入 C15 命中数)。

## 四、全部 17 篇新增实锤未撤稿论文逐格取证档案（16 L1 + 1 L2）

### 4.1 Ring 1A — 陈帅课题组 (`Shuai Chen`, `32025019`, 3 篇新增 L1)

#### `C15-R1-01` [L1] `PMID 32958780` / `PMC7505845` — *Nature Communications* (2020)
- **标题**：CD36 facilitates fatty acid uptake by dynamic palmitoylation-regulated endocytosis.
- **DOI**：`10.1038/s41467-020-18565-8` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Jian-Wei Hao`；末位 `Tong-Jin Zhao`；责任定位：Co-Corresponding (#16/17, MARC NJU; Author Contributions: 'S.C. and T.-J.Z. designed the experiments, analyzed the data, and wrote the paper')
- **异常类型**：`Ten-Digit Manual Tampering (38/40 cells, 13-dec IEEE-754 mantissa preserved) + 10-Sig-Fig Constant-Ratio Rescaling + Constant +0.97 Offset`
- **源数据文件与精确坐标**：`41467_2020_18565_MOESM9_ESM.zip -> Figure 3.xlsx, Figure 5.xlsx, Figure 6.xlsx, Supplementary Fig. 1.xlsx` → `Figure 3.xlsx::Fig. 3i (D8:D27, F8:F27) vs Figure 5.xlsx::Fig. 5j (D8:D27, F8:F27); Figure 6.xlsx::Fig. 6k (C, E18:E23); Supplementary Fig. 1.xlsx::Supplementary Fig. 1e`
- **逐格原始数值铁证**：(1) Fig. 3i (ML348) vs Fig. 5j (PP2) 不同药物实验间 38/40 单元格保留 13 位小数尾数并仅篡改十位数 (p<10^-200)：WT D8:D27 中 19/20 匹配（9 格逐位一致，10 格十位改写：33.9990260610923->23.9990260610923 [-10], 66.7052951615922->36.7052951615922 [-30], 60.8978781283920->80.8978781283920 [+20], 68.2908417302192->98.2908417302192 [+30], 67.6878719305520->57.6878719305520 [-10], 66.0388941240347->36.0388941240347 [-30], 69.1948804464640->49.1948804464640 [-20], 44.1997731649512->34.1997731649512 [-10], 81.1797533498682->41.1797533498682 [-40], 63.7155661588880->33.7155661588880 [-30]）；Cd36-/- F8:F27 中 19/20 匹配（11 格一致 + 8 格十位改写：+10,-40,-20,-30,-10,-20,-10,-20）。(2) 跨图精确 10 位有效数字常数缩放：Fig. 5j/Fig. 3i Cd36-/- DMSO = 0.9468527559 (11/20格)；Fig. 6k!E18:E23 / Fig. 3i!E19:E24 = 0.8901616992 (r=1.000000, 6格移位缩放) + 第20格完全一致(44.8154184188343)；Fig. 6k!C / Fig. 5j!C WT DMSO = 0.9401268565。(3) Supp Fig. 1e: ShCD36-OA (0.16, 0.27, 0.15) vs ShCAV1-OA (1.13, 1.24, 1.12) 精确 +0.97 平移 (3/3)。

#### `C15-R1-02` [L1] `PMID 35803934` / `PMC9270398` — *Nature Communications* (2022)
- **标题**：TRIM24 is an insulin-responsive regulator of P-bodies.
- **DOI**：`10.1038/s41467-022-31735-0` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Wen Wei`；末位 `Shuai Chen`；责任定位：Last & Corresponding (#14/14, Shuai Chen, MARC NJU / Drum Tower); Hong-Yu Wang (#13/14); Xinyu Yang (#7/14, Seed 1 第一作者)
- **异常类型**：`Cross-Gene Exact Block Duplication (24/24 7-sig-fig qPCR values identical: Pparγ == Srebp1)`
- **源数据文件与精确坐标**：`41467_2022_31735_MOESM7_ESM.xlsx` → `Figure 7!A8:G13 (Fig. 7B: Pparγ mRNA stability) == Supplementary Figure 10!A1:G6 (Supp Fig. 10A: Srebp1 mRNA stability)`
- **逐格原始数值铁证**：经核验 PDF 附表图注 (41467_2022_31735_MOESM1_ESM.pdf)：Fig. 7B 为肝细胞 ActD 处理 0/2/4/6 h 后的 Pparγ mRNA 稳定性曲线，Supp Fig. 10A 为完全不同转录因子基因 Srebp1 的 mRNA 稳定性曲线（Free GFP vs GFP-TRIM24, n=3）。两表 24/24 个 7 位有效数字 qPCR 数值逐位完全一致（如 1.091353, 1.046814, 0.8618335, 0.7069812, 1.486322, 0.8066973 等）。注意：与 Seed 1 (PMC12627490, Pax7 == Myog) 呈现完全相同的“跨基因 qPCR 整块复制”作案手法，且含同一第一作者 Xinyu Yang 与共同通讯 Shuai Chen / Hong-Yu Wang。

#### `C15-R1-03` [L1] `PMID 35061665` / `PMC8809606` — *PLOS Biology* (2022)
- **标题**：Rab2A regulates the progression of nonalcoholic fatty liver disease downstream of AMPK-TBC1D1 axis by stabilizing PPARγ.
- **DOI**：`10.1371/journal.pbio.3001522` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Zi-Yue Chen`；末位 `Liang Chen`；责任定位：Co-Senior (#12/13 Shuai Chen, #10/13 Hong-Yu Wang, Drum Tower Hosp / MARC NJU; Last: Liang Chen 安徽医科大学, 原 Shuai Chen 课题组成员)
- **异常类型**：`Cross-Gene Exact Row Duplication (8/8 9-dec qPCR values identical: Fatp2 == Fatp5) + S1H 3-Gene Block Repeat`
- **源数据文件与精确坐标**：`pbio.3001522.s011.xlsx` → `Figure S1!Row 39 (S1F: Fatp2) == Figure S1!Row 42 (S1F: Fatp5); S1H Rows 24-26 == Rows 27-29 (Lce/Gpat1/Agpat2)`
- **逐格原始数值铁证**：18 月龄 WT vs TBC1D1-KI 小鼠肝脏 qPCR (Fig. S1F) 中，两个不同脂肪酸转运蛋白基因 Fatp2 (Row 39) 与 Fatp5 (Row 42) 的 8/8 个 9 位小数数值逐位完全一致：[0.867685947, 1.10652728, 1.141370139, 0.884416635, 1.075487123, 0.990187953, 0.867790505, 1.010326653]；此外同工作表 S1H 中 Lce/Gpat1/Agpat2 三行在 Rows 24-26 与 Rows 27-29 逐字重复。

### 4.2 Ring 1B — 甘振继课题组 (`Zhenji Gan`, `32425019`, 2 篇新增 L1)

#### `C15-R1-04` [L1] `PMID 37932296` / `PMC10628247` — *Nature Communications* (2023)
- **标题**：FNIP1 abrogation promotes functional revascularization of ischemic skeletal muscle by driving macrophage recruitment.
- **DOI**：`10.1038/s41467-023-42690-9` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Zongchao Sun (co-first Likun Yang)`；末位 `Zhenji Gan`；责任定位：Last & Corresponding (#22/22, Zhenji Gan, MARC NJU); Co-First: Zongchao Sun & Likun Yang (#2/22, Seed 2 第一作者)
- **异常类型**：`Cross-Genotype Exact qPCR Duplication (4/4 6-dec) + Cross-Marker 15-Digit Pericyte Data Copying (6/12 cells, p<10^-14)`
- **源数据文件与精确坐标**：`41467_2023_42690_MOESM4_ESM.xlsx` → `Figure 3!L5:O5 (Fig. 3d Vegfa120, Fnip1-/- AMPKα1/α2-DKO) == Supplementary Figure 6!L25:O25 (Supp Fig. 6d Vegfa120, Fnip1-/- PGC-1α-DKO); Figure 1!B92:B99 (Fig. 1j PDGFRβ) vs Figure 6!E104:E111 (Fig. 6k NG2)`
- **逐格原始数值铁证**：(1) 跨双敲除小鼠基因型整行复制（经 PDF 附表图注 MOESM1 核实）：Fig. 3d 的 Fnip1-/-; AMPKα1/α2f/f; Myf5-Cre 双敲小鼠 Vegfa120 qPCR 数值 与 Supp Fig. 6d 的 Fnip1-/-; PGC-1αf/f; MCK-Cre（完全不同双基因敲除系！）Vegfa120 4/4 个 6 位小数完全一致：[0.861703, 1.038569, 1.148696, 1.271783]。(2) 跨不同免疫荧光周细胞标志物复制：Fig. 1j (PDGFRβ pericytes/mm²) 与 Fig. 6k (NG2 pericytes/mm²) 在对应样本行 #1, #2, #5, #6, KO-1, KO-2 中有 6/12 个 15 位高精度浮点数完全一致：304.3550271509586, 558.9065044044877, 409.4958547121988, 503.5692267406769, 1527.308863521174, 1123.3467365753565 (p<10^-14)。

#### `C15-R1-05` [L1] `PMID 36123394` — *Nature Metabolism* (2022)
- **标题**：Adipocyte IRE1α promotes PGC1α mRNA decay and restrains adaptive thermogenesis.
- **DOI**：`10.1038/s42255-022-00631-8` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Yong Chen`；末位 `Yong Liu`；责任定位：Co-Authors (#18/23 Zhenji Gan, #6/23 Lin Liu, Drum Tower Hosp / MARC NJU; Last: Yong Liu 武汉大学)
- **异常类型**：`Cross-Substrate 882/882 Exact Matrix Duplication (hPpargc1a-WT == hXbp1) + Exact +4.0000 g Body-Weight Offset (14 mice, p<10^-15)`
- **源数据文件与精确坐标**：`42255_2022_631_MOESM13_ESM.xlsx; 42255_2022_631_MOESM15_ESM.xlsx` → `MOESM13::Fig. 6f Cols C:T (hPpargc1a-WT) == Cols AQ:BH (hXbp1) [49×18=882 cells]; MOESM15::Fig. 7a Row 19 (Wk 12) -> Row 20 (Wk 14) Cols 26-35 (Ern1fl/fl) & Cols 62-65 (Ern1AKO)`
- **逐格原始数值铁证**：(1) MOESM13 (Fig. 6f 体外 IRE1α 切割动力学)：待测底物 hPpargc1a-WT (Cols C:T, 49 时间点 × 18 孔) 与阳性对照底物 hXbp1 (Cols AQ:BH) 共 882/882 个单元格逐位完全一致！(2) MOESM15 (Fig. 7a HFD 体重追踪)：第 12 周 (Row 19) 至第 14 周 (Row 20)，连续 10 只 Ern1fl/fl 小鼠 (Cols 26-35: 50.4->54.4, 48.6->52.6, 47.5->51.5, ..., 49.8->53.8) 及连续 4 只 Ern1AKO 小鼠 (Cols 62-65) 体重增量全部精确等于 +4.0000 g (14/14 只完全一致，p<10^-15)。

### 4.3 Ring 2 — 核心合作者朴海龙 (`Hai-Long Piao`, DICP CAS, 6 篇新增 L1)

#### `C15-R2-01` [L1] `PMID 38609408` / `PMC11014849` — *Nature Communications* (2024)
- **标题**：Integrated proteogenomic and metabolomic characterization of papillary thyroid cancer with different recurrence risks.
- **DOI**：`10.1038/s41467-024-47581-1` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Xia Shi`；末位 `Rongliang Shi`；责任定位：Co-Corresponding (#19/20, Hai-Long Piao, hpiao@dicp.ac.cn; Co-Corr/Last: Rongliang Shi 复旦大学附属肿瘤医院)
- **异常类型**：`Cross-Panel 136/136 Exact 15-Digit Duplication (Fig 3g Citric acid/TG == Fig 3h PS(18:1_22:6)/MSN_phosph)`
- **源数据文件与精确坐标**：`41467_2024_47581_MOESM7_ESM.xlsx` → `Figure 3g-h: Fig 3g (Citric acid vs TG_protein, 68 patients × 2 axes) == Fig 3h (PS(18:1_22:6) vs MSN_phosph, 68 patients × 2 axes)`
- **逐格原始数值铁证**：同一张工作表内，Fig 3g（柠檬酸 vs TG 蛋白相关性）与 Fig 3h（磷脂酰丝氨酸 PS(18:1_22:6) vs MSN 磷酸化相关性）两对完全不同代谢物/蛋白散点图的 68 名患者 × 2 坐标轴共 136/136 个 15 位高精度浮点数逐位完全一致。

#### `C15-R2-02` [L1] `PMID 35995997` — *Nature Metabolism* (2022)
- **标题**：Long non-coding RNA SNHG6 couples cholesterol sensing with mTORC1 activation in hepatocellular carcinoma.
- **DOI**：`10.1038/s42255-022-00616-7` | **撤稿/勘误核查**：`UNRETRACTED` · `Publisher Correction (PMID 36068349) — 仅更正无关排版，未涉及 Fig 4B`
- **作者归属**：一作 `Liu Liu`；末位 `Aifu Lin`；责任定位：Co-Author (#18/21 Hai-Long Piao; Last: Aifu Lin 浙江大学)
- **异常类型**：`Constant +0.200/+0.300 Tenth-Digit Shift Across 20/20 Consecutive Cells (p<10^-38)`
- **源数据文件与精确坐标**：`42255_2022_616_MOESM7_ESM.xlsx` → `Figure 4 :: Figure 4B (SNHG6-positive mTOR signals, Cholesterol - vs +: D7:D26 vs E7:E26)`
- **逐格原始数值铁证**：Figure 4B 中 Cholesterol '-' (D7:D26) 与 Cholesterol '+' (E7:E26) 两组独立条件共 20 对连续样本中，19/20 对精确相差 +0.200、1/20 对精确相差 +0.300，全部 20/20 单元格的百分位与千分位小数逐位一致 (p<10^-38)。

#### `C15-R2-03` [L1] `PMID 33398195` — *Nature Metabolism* (2021)
- **标题**：Mitochondrial long non-coding RNA GAS5 tunes TCA metabolism in response to nutrient stress.
- **DOI**：`10.1038/s42255-020-00325-z` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Lingjie Sang`；末位 `Aifu Lin`；责任定位：Co-Author (Hai-Long Piao; First: Lingjie Sang, Huai-Qiang Ju; Last: Aifu Lin 浙江大学)
- **异常类型**：`Hundreds/Tens-Digit Manual Editing Preserving 4-Dec Fractional Mantissa (12/12 Seahorse OCR timepoints)`
- **源数据文件与精确坐标**：`42255_2020_325_MOESM17_ESM.xlsx; 42255_2020_325_MOESM21_ESM.xlsx` → `MOESM17::ED Fig. 3f (shScr. Col B) vs MOESM21::ED Fig. 6f (EV Col C) [12/12 timepoints]`
- **逐格原始数值铁证**：两项不同延伸图 Seahorse OCR 曲线中，ED Fig. 3f (shScr. Col B) 与 ED Fig. 6f (EV Col C) 全部 12/12 个 4 位小数时间点保留完全相同的小数尾数，仅在百位/十位做精确整数加减篡改（差值序列：+100, -10, 0, 0, 0, 0, +100, +100, +100, 0, 0, 0）。

#### `C15-R2-04` [L1] `PMID 39366973` / `PMC11452520` — *Nature Communications* (2024)
- **标题**：MDM2 induces pro-inflammatory and glycolytic responses in M1 macrophages by integrating iNOS-nitric oxide and HIF-1α pathways in mice.
- **DOI**：`10.1038/s41467-024-53006-w` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Qi Li`；末位 `Kenneth King-Yip Cheng`；责任定位：Co-Author (Hai-Long Piao; Last: Kenneth King-Yip Cheng 香港理工大学)
- **异常类型**：`Cross-Gene Exact Block Duplication (24/24 6-dec qPCR values identical: MCP1 == GLUT1)`
- **源数据文件与精确坐标**：`41467_2024_53006_MOESM3_ESM.xlsx` → `Fig 7F (MCP1, B9:G12) == Fig 7G (GLUT1, B2:G5) [24/24 cells]`
- **逐格原始数值铁证**：两个完全无关基因——趋化因子 MCP1 (Fig 7F, B9:G12) 与葡萄糖转运蛋白 GLUT1 (Fig 7G, B2:G5)——共 24/24 个 6 位小数 qPCR 数值逐位完全一致。

#### `C15-R2-05` [L1] `PMID 41813885` / `PMC13086588` — *Nature Cell Biology* (2026)
- **标题**：Peritumoural adipose tissue promotes ferroptosis resistance by 3-hydroxybutyrate in colorectal cancer.
- **DOI**：`10.1038/s41556-026-01907-x` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Wen-Long Guan`；末位 `Rui-Hua Xu`；责任定位：Co-Author (#15/20 Hai-Long Piao; Last: Huai-Qiang Ju & Rui-Hua Xu 中山大学肿瘤防治中心 SYSUCC)
- **异常类型**：`Cross-Channel Confocal Line-Profile Copy-Paste (FTH1->NCOA4 9 pts & FTH1 self-splice 13 pts) + Leaked Internal Chinese Comment`
- **源数据文件与精确坐标**：`41556_2026_1907_MOESM13_ESM.xlsx; 41556_2026_1907_MOESM17_ESM.xlsx` → `MOESM13::Sheet1 (Fig 5a Ctrl): C135:C143 (FTH1 8.57-9.10 μm) == B144:B152 (NCOA4 9.16-9.69 μm) & C122:C134 (FTH1 7.71-8.50 μm) == C144:C156 (FTH1 9.16-9.95 μm); MOESM17::xl/comments1.xml!B3`
- **逐格原始数值铁证**：(1) Fig 5a Ctrl 共聚焦线扫荧光强度曲线存在跨通道与同通道拼接复制：FTH1 通道 8.57-9.10 μm (C135:C143, 9 点) 被直接粘贴到另一蛋白 NCOA4 通道 9.16-9.69 μm (B144:B152)，同时 FTH1 7.71-8.50 μm (C122:C134, 13 点) 被逐位粘贴到 FTH1 9.16-9.95 μm (C144:C156)。(2) 同文 MOESM17_ESM.xlsx 残留内部中文审校批注 (xl/comments1.xml!B3)：「这张图和图B的顺序不一样，不知道是组别和数据之间有没有标错」。

#### `C15-R2-06` [L1] `PMID 32274306` / `PMC7141014` — *Advanced Science* (2020)
- **标题**：Switching from Fatty Acid Oxidation to Glycolysis Improves the Outcome of Acute-on-Chronic Liver Failure.
- **DOI**：`10.1002/advs.201902996` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Jie Gao`；末位 `Guowang Xu`；责任定位：Co-Author (Hai-Long Piao; Last: Quancheng Kan 郑大一附院 & Guowang Xu DICP)
- **异常类型**：`Non-Isomeric Metabolite Exact Row Duplication (25/25 14-digit LC-MS intensities: N-Carboxyglycine == Oxalic acid)`
- **源数据文件与精确坐标**：`ADVS-7-1902996-s002.xlsx` → `hypoxia :: Row 90 (N-Carboxyglycine, C3H5NO4 MW 119.08) == Row 91 (Oxalic acid, C2H2O4 MW 90.03) [25/25 samples]`
- **逐格原始数值铁证**：两个分子式与分子量完全不同（非同分异构体，不可能共洗脱）的代谢物——N-Carboxyglycine (C3H5NO4, MW 119.08, Row 90) 与 Oxalic acid (C2H2O4, MW 90.03, Row 91)——在全部 25/25 个样本中的 14 位有效数字 LC-MS 峰强度逐位完全一致。

### 4.4 Ring 3 — 南京大学 MARC 与南京鼓楼医院其他独立课题组基线（5 篇新增 L1 + 1 篇新增 L2）

#### `C15-R3-01` [L1] `PMID 40393960` / `PMC12092798` — *Nature Communications* (2025)
- **标题**：Reactive oxygen species responsive nanomotors for gene edited metabolic reprogramming of cancer.
- **DOI**：`10.1038/s41467-025-59590-9` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Xiaohan Zhou`；末位 `Yujun Song`；责任定位：Last & Corresponding (#8/8, Yujun Song, 南京鼓楼医院胃肠疝外科 / 南京大学)
- **异常类型**：`LIVE OOXML <f> RNG Fabrication Formulas (=NORMINV(RAND(),221,41.3), 18 live cells feeding directly into AVERAGE/STDEV)`
- **源数据文件与精确坐标**：`41467_2025_59590_MOESM16_ESM.xlsx` → `Figure 7b (Tumor volume mm^3): AG55:AI57 & AL55:AN57 (18 live =NORMINV(RAND(),221,41.3) cells -> Rows 59-60 =AVERAGE/=STDEV)`
- **逐格原始数值铁证**：在原始 OOXML 工作表公式中直接捕获 18 个未清除的活体随机数生成公式 =NORMINV(RAND(),221,41.3)（位于 AG55:AI57 与 AL55:AN57），且第 59-60 行的均值 =AVERAGE(...) 与标准差 =STDEV(...) 直接引用该 18 个随机数单元格生成正文 Figure 7b 肿瘤体积统计数据——属最硬核的机器级实锤造假证据。（注：同通讯作者 Yujun Song 2026 年另 1 篇 PMC12881422 经全面核验为 CLEAN。）

#### `C15-R3-02` [L1] `PMID 41698947` / `PMC13022077` — *Nature Communications* (2026)
- **标题**：GCN5 drives MASLD progression through LXRα/SREBP1c signaling pathway-mediated lipogenesis.
- **DOI**：`10.1038/s41467-026-69736-y` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Si-Yu Tian`；末位 `Zu-Guo Zheng`；责任定位：Drum Tower Co-Authors (#9/17 Jian He, #10/17 Yan-Rong Wen, 南京鼓楼医院核医学科; Last: Zu-Guo Zheng 中国药科大学)
- **异常类型**：`Massive Keyboard-Run Fabrication (SEQ6: 206 hand-typed 123456789/987654321 cells across 6 sheets, exact 2.000000000 control pairs)`
- **源数据文件与精确坐标**：`41467_2026_69736_MOESM5_ESM.xlsx` → `6 sheets total 206 SEQ6 cells: Fig3 (63), FigS1 (31), FigS4 (23), FigS5 (27), FigS6 (18), FigS13 (44)`
- **逐格原始数值铁证**：跨 6 张核心数据表共出现 206 个纯手工键盘顺排/倒排伪造数字（含 123456789 / 987654321 序列），且对照组两两配对之和精确等于 2.000000000 以凑出均值 1.0：例如 Fig3Q Acta2: 0.782345678, 1.287654321, 0.87654321, 1.123456789；FigS4H Kat2a: 0.945678901, 1.054321098, 0.83456789, 1.165432109。

#### `C15-R3-03` [L1] `PMID 32024826` / `PMC7002740` — *Nature Communications* (2020)
- **标题**：Liver governs adipose remodelling via extracellular vesicles in response to lipid overload.
- **DOI**：`10.1038/s41467-020-14450-6` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Yue Zhao`；末位 `Chao-Jun Li`；责任定位：Last & Corresponding (#14/14, Chao-Jun Li, MARC NJU / 南京大学医学院 + 鼓楼医院共同作者)
- **异常类型**：`Cross-Tissue Exact Block Duplication (36/36 cells: iWAT DNA == eWAT DNA across 6 timepoints × 6 mice)`
- **源数据文件与精确坐标**：`41467_2020_14450_MOESM6_ESM.xlsx` → `Fig. 1 :: A21:F26 (iWAT DNA μg) == H21:M26 (eWAT DNA μg) [36/36 cells]`
- **逐格原始数值铁证**：两个解剖部位完全不同的脂肪组织——皮下腹股沟白脂肪 iWAT DNA (μg) (A21:F26) 与附睾内脏白脂肪 eWAT DNA (μg) (H21:M26)——在全部 6 个高脂饮食时间点 × 6 只小鼠共 36/36 个数值逐位完全一致。

#### `C15-R3-04` [L1] `PMID 38409606` — *Nature Metabolism* (2024)
- **标题**：Osteocyte-derived sclerostin impairs cognitive function during ageing and Alzheimer's disease progression.
- **DOI**：`10.1038/s42255-024-00989-x` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Tongzhou Shi`；末位 `Baosheng Guo`；责任定位：Last & Corresponding (#24/24 Baosheng Guo, #23/24 Qing Jiang 鼓楼医院骨科; #22/24 Yun Stone Shi, #13/24 Guiquan Chen MARC NJU)
- **异常类型**：`70/70 Continuous Column Exact Duplication (rAAV-DSS-Nter-Ctrl Col G == Col H)`
- **源数据文件与精确坐标**：`42255_2024_989_MOESM6_ESM.xlsx` → `Figure 3 S :: Col G == Col H under rAAV-DSS-Nter-Ctrl [70/70 rows, 6-sig-fig continuous floats]`
- **逐格原始数值铁证**：Figure 3 S 的 rAAV-DSS-Nter-Ctrl 实验组下，连续两列独立观测数据 Col G 与 Col H 全部 70/70 行 6 位有效数字连续测量值逐位完全一致（如 108.4037, 99.25455, 85.67311 等）。

#### `C15-R3-05` [L1] `PMID 40360460` / `PMC12075465` — *Nature Communications* (2025)
- **标题**：Improving AI models for rare thyroid cancer subtype by text guided diffusion models.
- **DOI**：`10.1038/s41467-025-59478-8` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Wenbin Xu`；末位 `Hui Lu`；责任定位：Drum Tower Co-Author (#14/19 Jianfeng Sang, 南京鼓楼医院; Last: Hui Lu 上海交通大学)
- **异常类型**：`Cross-Cohort Exact Calibration Matrix Duplication (80/80 4-dec cells: Benign vs PTC == Benign vs FTC)`
- **源数据文件与精确坐标**：`41467_2025_59478_MOESM6_ESM.xlsx` → `Supplementary Fig 1 :: Benign vs PTC == Benign vs FTC (4 models × 2 rows × 10 bins = 80/80 cells)`
- **逐格原始数值铁证**：Supplementary Fig 1 中，两种不同甲状腺癌亚型队列的校准曲线矩阵——Benign vs PTC 与 Benign vs FTC——全部 4 个模型 × 2 行 × 10 分箱共 80/80 个 4 位小数完全逐位一致，尽管下方紧邻的 FTC 汇总统计行 (HL/Brier/MCC/Kappa) 数值截然不同。

#### `C15-R3-06` [L2] `PMID 40774949` / `PMC12332152` — *Nature Communications* (2025)
- **标题**：Impaired mitochondria-initiated crosstalk with lysosomes reciprocally exacerbates mitochondrial dysfunction and aging.
- **DOI**：`10.1038/s41467-025-62147-5` | **撤稿/勘误核查**：`UNRETRACTED` · `0 errata / 0 EOC`
- **作者归属**：一作 `Chao Zhang`；末位 `Qing Zhang`；责任定位：Last & Corresponding (#11/11, Qing Zhang, MARC NJU)
- **异常类型**：`Mean-Preserving ±100.0 Hundreds-Digit Edit on Re-Plotted Control Bar (10-dec mantissa identical, 2 cells — conservatively L2)`
- **源数据文件与精确坐标**：`41467_2025_62147_MOESM8_ESM.xlsx` → `Fig. 5k vs Fig. 6b (Mef2>w1118 Acon control bar: 55083.6275302573->55183.6275302573 [+100.0]; 55428.0076340665->55328.0076340665 [-100.0])`
- **逐格原始数值铁证**：Fig. 5k 与 Fig. 6b 重绘同一对照组 (Mef2>w1118 Acon) 柱状图时，其中 2 个生物学重复保留全部 10 位小数尾数，但百位数被分别施加精确 +100.0 与 -100.0 的对称改写（55083.6275302573 -> 55183.6275302573；55428.0076340665 -> 55328.0076340665），恰好保持对照组均值不变而微调离散度；因仅涉 2 单元格且属同对照组重绘，保守定级为 L2。

## 五、Zero-FP 人工复核门控：已严格剔除的典型假阳性日志

| 层级 | 课题组/单位 | 论文标识 | 自动化初筛触发项 | 逐格人工核验剔除理由（确保 0 假阳） |
|---|---|---|---|---|
| Ring1 | Shuai Chen | `35879328 / PMC9314365 (Nat Commun 2022)` | ±1.30269 / ±2.60538 恒定差值 | 共聚焦线扫采样时间量子 (1.30269 ms/line) 物理离散步长，属正常仪器特性，剔除。 |
| Ring1 | Shuai Chen | `39505896 / PMC11542008 (Nat Commun 2024)` | Supp Fig 3m/3n 线性比例 & -0.21 差值 | 图注明确以同一原始 Ct 表分别按 36b4 与 Timp1 归一化；-0.21 为 2 位小数心超 LVAW;s - LVAW;d，剔除。 |
| Ring1 | Zhenji Gan | `37217599 (Nat Cell Biol 2023)` | Ext 8f vs Fig 7g 重复 & Ext 9f/9g 共享列 | Ext 8f 为在 Fig 7g Eva1 基础上增加第 5 个 AKO+Succinate 拯救组重绘；Heat 为 1 位小数；Ext 9f/9g 共享小鼠体重协变量，剔除。 |
| Ring1 | Zhenji Gan | `41957025 / PMC13223318 (Nat Commun 2026)` | 体重增幅偏移 & Fig 6m == Fig 6p t=0 | BW gain = BW(t) - BW(0) 定义恒等；Fig 6m 空腹血糖与 Fig 6p GTT 0 min 基线为同一测量值，剔除。 |
| Ring1 | Zhenji Gan | `39747484 (Nat Metab 2025)` | Fig 2j 等差漂移 (-0.00025/frame) | Fluo-4 荧光基线线性漂移校正公式导致，非人工造假，剔除。 |
| Ring3 | Drum Tower | `40240370 / PMC12003706 (Nat Commun 2025)` | Figure 3c 触发 84 个 F6 对称三联体 | 均匀间距网格 (55, 57.5, 60...) 上生成的平滑 KDE 核密度估计曲线，剔除。 |
| Ring3 | MARC NJU | `36782071 (Nat Metab 2023)` | 精确 +15 / +28 / +36 偏移 | 非参数检验统计量数学恒等式：Wilcoxon W = Mann-Whitney U + n(n+1)/2，剔除。 |
| Ring3 | MARC NJU | `32546794 / PMC7298042 (Nat Commun 2020)` | Fig 7e 重复 & supple 4 规律小数 | Fig 7e 合法共享空载体 (V) 对照；supple 4 数值为 1/81 计数比例有理小数网格，剔除。 |
| Ring3 | MARC NJU | `37188792 (2023) & 33986258 / PMC8119430 (2021)` | 局部 F6 对称三联体命中 | 平滑 Hi-C 接触衰减曲线与荧光光谱连续扫描曲线，剔除。 |
| Ring3 | MARC/DT | `PMC8933567, PMC12750017, PMC9852468, PMC13381536, PMC13424298` | 面板间小段完全一致 | 核对原始工作表及正文均为合法共享对照重绘或同一对照引用，全部剔除。 |
| Ring3 | Drum Tower | `41651840 / PMC12992566 (Nat Commun 2026)` | 9-HODE == 9,10-EpOME 代谢物重复 | 两者为同分子式 C18H32O3 同分异构体（典型 LC-MS 共洗脱异构体对，区别于 C15-R2-06 非异构体），剔除。 |
| Cross-Paper | USTC / All | `63 条跨论文 Excel 数值块候选` | 跨论文数值匹配 (含 0.32/0.38667/0.46667/0.53333) | 全部核验为 von Frey 细丝离散刻度表、时间网格、1.0 归一化基准或短低精度整数序列，0 例跨论文抄袭实锤。 |

## 六、诚实记录的清白课题组（Ring 3 NJU/MARC/鼓楼末位通讯清白名单）与机构 PDF 补采队列

为避免“只报异常不报分母”的选择性偏差，以下列出 Ring 3 中经完整 Excel 源数据取证核验为 **100% CLEAN** 的 NJU / MARC / 南京鼓楼医院末位通讯论文（共 **23/27 篇，清白率 85.2%**）：
- **MARC NJU 末位通讯清白 (10/13)**：Di Chen (38001113), Jianghuai Liu (35304449), Jianghuai Liu (35387980), Jinzhong Qin (41291012), Liangqian Huang (42680774), Lijun Ding (37188792), Weijiang He (33986258), Xinying Wang (36782071), Yan Li (40855361), Zhongzhou Yang (40199910)。
- **南京鼓楼医院/NJU 末位通讯清白 (13/14)**：Dongjin Wang (42618633), Jingping Yang (42749723), Liang Li (42778568), Luoran Shang (41629347), Rong Yang (43003801), Shouyu Wang (41193870), Wei Wang (40240370), Xianguang Ding (40133312), Xiuwen Wu (41844895), Xudong Wu (42304006), Yujun Song (41507183), Zhen Liu (41519832), Zhiqiang Huang (42151128)。
- **Ring 1 NJU 非种子清白 (16/21)**：陈帅组 9/12 篇清白（含 2026 年压缩包 `PMC13748538`）、甘振继组 6/8 篇清白、陈帅+甘振继合著 `PMC8031738` 1/1 篇清白。
- **机构 PDF 补采队列 (`need_institutional_pdf.csv`)**：已移除本次通过 ESM ZIP 解包补齐审计的 `PMID 32958780 (PMC7505845)`，剩余 **243 篇**无公开 Excel 源数据的 Ring 1+2 论著等待后续机构 PDF/图文取证（含陈帅组 26 篇、甘振继组 27 篇、合著 1 篇、Ring 2 69 篇、USTC 归档 120 篇）。
