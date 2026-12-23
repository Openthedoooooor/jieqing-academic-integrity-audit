# 学术诚信集群扩展专项取证报告（Cluster C17）

**审计对象**：
- **种子实验室 A**：中国科学技术大学生命科学与医学部 / 华南理工大学医学院（**张华凤 Huafeng Zhang & 高平 Ping Gao**，国家杰青 `81525022`；已知 L1 种子论文：*Nature Cancer* 2021 `10.1038/s43018-021-00299-1`）
- **种子实验室 B**：广州大学生命科学学院 / 中科院东北地理与农业生态研究所（**孔凡江 Fanjiang Kong、刘宝辉 Baohui Liu、芦思佳 Sijia Lu**，国家杰青 `31725021`；已知 L1 种子论文：*Nature Communications* 2021 `10.1038/s41467-021-25800-3`）
- **报告生成时间 (UTC)**：`2026-12-15T19:04:37Z`
- **审计方法**：PubMed + Retraction Watch SQLite 2016–2026 全量作品集去重消歧；Nature Portfolio ESM + AWS S3 `pmc-oa-opendata` + Springer/EPMC 全开源 Source Data Excel 抓取；R2 服务器 5 引擎联合取证（v1.1 `excel_forensics.py` 纵横三层检测 + 旧版 `.xls` 审计 + 5–8 位小数保尾首位篡改检测器 + Copy-Jitter 深尾净位移检测器 + 跨论文区块复用扫描）+ **全量候选逐格原始 OOXML XML/openpyxl 人工核验门禁（0% 误报）**。

---

## 一、核心审计结论与分母总览

本次对两座 Wave-2 未撤稿 L1 种子实验室的 2016–2026 年**其他全部未撤稿论文**进行了 Ring 1–3 深度穿透取证，**共扫描 251 篇消歧后未撤稿文献，成功下载并审计 83 篇非种子开源 Excel 论文（346 个工作簿）+ 2 篇种子阳性对照（22 个工作簿）= 共 85 篇 / 368 个 Excel 工作簿**。经逐格原始 XML 复核与严格排除所有数学/生信良性伪阳性后，**新确证 7 篇未撤稿 L1 级重度数据篡改论文（全部发表于 *Nature Chemical Biology*、*Nature Communications*、*EMBO Reports* 顶刊！）及 2 篇未撤稿 L2 级线索论文**，并诚实记录 **74 篇已验证 CLEAN 开源 Excel 论文**与 **166 篇需机构权限补充审查的论文**。

| 审计维度 | 种子实验室 A（中科大/华工 张华凤·高平） | 种子实验室 B（广大/东北地理所 孔凡江·刘宝辉·芦思佳） | 合计 |
|---|---:|---:|---:|
| 2016–2026 消歧后未撤稿总文献数 | 74 篇（0 撤稿 / 2 勘误） | 177 篇（0 撤稿 / 1 勘误） | **251 篇** |
| 种子论文阳性对照验证 | `s43018-021-00299-1`（17表，v11 L1=1,218 / cust=536 复现） | `s41467-021-25800-3`（5表，v11 L1=226 / cust=82 复现） | **2/2 复现** |
| **非种子开源 Excel 实审论文 / 工作簿数** | **22 篇 / 162 个工作簿** | **61 篇 / 184 个工作簿** | **83 篇 / 346 簿** |
| **新确证未撤稿 L1 级论文（核心实验室通讯）** | **4 篇**（*Nat Chem Biol* ×2, *Nat Commun* ×1, *EMBO Rep* ×1） | **3 篇**（*Nat Commun* ×3） | **7 篇 L1** |
| **新确证未撤稿 L2 级论文** | **0 篇** | **2 篇**（1 篇核心 *Nat Commun* + 1 篇合作 *PLoS Genet*） | **2 篇 L2** |
| **经逐格核验确认为 CLEAN（分母诚实记录）** | **18 篇（81.8%）** | **56 篇（91.8%）** | **74 篇 CLEAN** |
| 非种子开源 Excel 论文 L1 检出率 | **18.2%（4/22）**（含种子 21.7% = 5/23） | **4.9%（3/61）**；其中**非种子 *Nat Commun* L1 达 50.0%（3/6）**（含种子 57.1% = 4/7；L1+L2 达 66.7%） | **8.4%（7/83）** |
| 跨论文 Excel 区块复用实锤 | 0 篇 | 0 篇（51 对自动命中核实全为 RNA-seq p.adj≈0 截断碰撞） | **0 篇** |
| 无开源 Excel / 需机构权限 PDF 补审 | 51 篇（已录 `need_institutional_pdf.csv`） | 115 篇（已录 `need_institutional_pdf.csv`） | **166 篇** |

> **历史 Retraction Watch 核查注记**：
> - 种子实验室 A：**张华凤（Huafeng Zhang）** 2016–2026 年在中科大/华工期间 0 撤稿，但在 Retraction Watch 数据库中存在 **2 篇早期博后时期撤稿记录**（均出自约翰·霍普金斯大学 Gregg L. Semenza 实验室）：*PNAS* 2009（RW #44097，2023-04-26 撤稿）与 *JBC* 2008/2018（RW #47220，2023-08-07 撤稿）。其余同姓氏撤稿记录（如安徽医大护理系 Ping Gao、解放军总医院 Ping Gao 等）已核查剔除。
> - 种子实验室 B：**孔凡江、刘宝辉、芦思佳**三人在 Retraction Watch 数据库中均为 **0 撤稿记录**（2016–2026 年仅 1 篇 *aBIOTECH* 2022 综述存在勘误）。

---

## 二、新确证未撤稿 L1 / L2 论文逐格原始 XML 取证详表

### （一）种子实验室 A（中科大/华工 张华凤 & 高平）— 4 篇新确证未撤稿 L1 实锤

#### C17-A1｜[L1] *Nature Chemical Biology* (2025) — `10.1038/s41589-024-01776-1`
- **标题**：Mitochondria-localized MBD2c facilitates mtDNA transcription and drug resistance.
- **PMID / PMCID**：`39609546` / `无` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Corresponding Authors (Ping Gao, Huafeng Zhang)
- **受影响工作簿与图板**：5 个工作簿｜`Fig. 1h; Fig. 2f; Fig. 2g; Fig. 3g; Fig. 3h; Fig. 4a; Fig. 4f; Extended Data Fig. 4e`
- **造假特征**：**14-16位小数保尾首位篡改 + 移位插数克隆 + 16位小数精确复制（零公式）**
- **关键坐标**：`MOESM12!G18/E20/G21,H18/D20/H21; MOESM13!G18/I18,G23:T26; MOESM14!G14/G17,H14/D15,G22:Z25; MOESM15!H5/F6,C51/F52`
- **统计极值**：`p < 1e-150 (14-16 decimal tail preservation across 5 independent workbooks, 0 formulas)`
- **原始 XML 逐格核验证据**：跨 5 个无公式 Source Data 工作簿（MOESM12/13/14/15/20）检出 60+ 格原始 IEEE-754 14–16 位小数异常：① MOESM12 (Fig. 1h Input%): G18(HSP anti-Flag Rep2)=1.61916308056378 与 E20(atp8 IgG Rep3)=0.219163080563789 (精确-1.4) 及 G21(mt-co1 anti-Flag Rep2)=0.61916308056378877 (精确-1.0) 保尾 14 位；H18=1.453249055 -> D20=0.24532490551182801 (前插'0.2') -> H21=0.84532490551182826 (+0.6)；② MOESM13 (Fig. 2f & Fig. 2g): Fig. 2f G18(shMBD2c NCR Anti-Flag Rep2)=7.3936529920841902 -> I18(mt-co1 IgG Rep1)=0.13936529920841936 ('7.'换'0.1'保尾14位)；Fig. 2g 含 9 组 14–15 位保尾净位移 (G23->S25 -0.7, H23->T25 -0.58, F24->H24 -0.04, K24->L25 -1.04, M24->O26 -1.0, N24->C26 -1.0, P24->C25 -1.1, Q24->F25 -1.02, T24->F26 -1.0)、4 组移位克隆 (S23->G25, T23->H25, J23->P25, S24->O25) 及 3 组 16 位精确复制 (G24==L24, D24==O24, J25==L26)；③ MOESM14 (Fig. 3g & Fig. 3h): Fig. 3g G14(IgG)=0.6878845707680763 -> G17(TFAM-K146Q)=3.9878845707680699 (+3.3), H14(IgG)=0.78322442204912857 -> D15(TFAM-WT)=15.7832244220491 (+15.0)；Fig. 3h 检出 28 对共享 12–15 位连续小数子串 (J22==Y22 nd4l==atp8 1.0525540665637101 且 M25=+0.1, G22->D25 +0.4, I23->I24 +0.8 及 nd4l/nd6、nd5/mt-co1、nd2/mt-co2 移位插数克隆)；④ MOESM15 (Fig. 4a & Fig. 4f): Fig. 4a H5(Veh. T1)=1.7252521621242047 -> F6(CDDP T1)=1.3252521621241999 (-0.4 保尾 14 位)；Fig. 4f C51(EV+CDDP)==F52(MTS-MBD2c+CDDP)=1.2314163090128756 (16位精确复制)；⑤ MOESM20 (EDFig. 4e IC50): F44=96.81259 vs H44=98.81259 (+2.0)。

#### C17-A2｜[L1] *Nature Chemical Biology* (2023) — `10.1038/s41589-023-01391-6`
- **标题**：ENO1 promotes liver carcinogenesis through YAP1-dependent arachidonic acid metabolism.
- **PMID / PMCID**：`37500770` / `无` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Corresponding Authors (Huafeng Zhang, Ping Gao) — Direct ENO1 sequel to Seed A
- **受影响工作簿与图板**：3 个工作簿｜`Fig. 4d; Fig. 4k; Fig. 5b; Fig. 5d; Extended Data Fig. 1c`
- **造假特征**：**裸鼠肿瘤体积8位小数精确整加(+30/+10/+0/+0/+20/-26/-29) + 30/30格共享11位无理尾 + k/99循环小数手改插数破坏**
- **关键坐标**：`MOESM18!L26:Q30,D121:H121/D127:H127,H128/H134,D151/E151; MOESM19!I35/F60,J81/L81,C159:L164; MOESM21!K11/H13`
- **统计极值**：`p < 1e-80 (5/5 mice exact integer volume deltas to 8 decimals + 30/30 11-dec tail + k/99 invariant break)`
- **原始 XML 逐格核验证据**：跨 3 个无公式 Source Data 工作簿（MOESM18/19/21）检出 4 处独立实锤：① MOESM18 (Fig. 4k 裸鼠移植瘤体积 V=0.5*L*W^2): shENO1+S40A 组 Day 15 全部 5/5 只小鼠 (R127) 为 Day 12 (R121) 精确加整数 [+30, +10, +0, +0, +20] mm^3 并保留全部 7–8 位小数 (26.6209392->56.6209392, 44.81918->54.81918, 44.6870424==44.6870424, 30.5690112==30.5690112, 22.27847856->42.27847856)；shENO1+M4 小鼠5 Day 15->Day 18 精确+10 (21.0923488->31.0923488)；Day 27 shENO1+S40A 小鼠1与小鼠2 精确-20 (113.14568152->93.14568152)；② MOESM18 (Fig. 4d PGE2 含量): 全部 30/30 格 (L26:Q30, 6组x5重复, 零公式) 结尾竟完全一致为 11 位非周期尾 ...47392497713 (29/30格) / ...07392497713 (Q26)，仅前 4 位小数不同；③ MOESM19 (Fig. 5b 肿瘤体积 & Fig. 5d AA 含量): Fig. 5b 检出 Day 1 ENO1+DMSO Rep6 (I35=50.89289088) -> Day 10 YAP1+Aspirin Rep3 (F60=24.89289088, 精确-26.00000000) 及 Day 19 YAP1+Aspirin J81(60.21363153) vs L81(31.21363153, 精确-29.00000000)，且 Day 4 同组两鼠 7 位完全重合 (12.6951552, 40.7760392)；Fig. 5d 全部 3 行 DMSO 为 k/99 循环小数，而全部 3 行 Aspirin (EV/ENO1/YAP1+Aspirin) 直接复制 DMSO 后对首位小数加减 ±0.1/-0.5/+0.3/+0.4/-0.3/±1.0 或键盘插数 (1.252525->1.725253, 2.767677->2.276768)，数学上彻底破坏 k/99 分母不变量；④ MOESM21 (Extended Data Fig. 1c): NEXN shE2 Rep3 (K11=0.486327474) vs KDR shE1 Rep3 (H13=0.786327474, 精确+0.300000000 保尾 8 位)。

#### C17-A3｜[L1] *Nature Communications* (2024) — `10.1038/s41467-024-45712-2`
- **标题**：HKDC1 promotes tumor immune evasion in hepatocellular carcinoma by coupling cytoskeleton to STAT1 activation.
- **PMID / PMCID**：`38351096` / `PMC10864387` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Corresponding Authors (Xiuying Zhong, Ping Gao, Huafeng Zhang)
- **受影响工作簿与图板**：1 个工作簿｜`Supplementary Fig. 1a (56-gene TCGA-LIHC glycolysis screen — Title Gene HKDC1)`
- **造假特征**：**论文标题基因 HKDC1 定向 P 值精确减 0.015000000000 + 公式列唯一硬编码覆盖**
- **关键坐标**：`MOESM4::Supplementary Fig. 1a!D26,E26,J26`
- **统计极值**：`Exact deterministic XML formula override + -0.0150000000000000 shift on the paper's sole title gene (1/56)`
- **原始 XML 逐格核验证据**：41467_2024_45712_MOESM4_ESM.xlsx :: Supplementary Fig. 1a 展示 56 个糖酵解基因 TCGA-LIHC 筛选数据：其余 55/56 个基因的 E 列 (-log10(P-value)) 全部为共享动态公式 =-LOG10(D_row)，且左右两表 P 值 (D 列与 J 列) 16 位小数逐字节一致（仅 R52 起因漏列 PYGL 顺移一行）。唯独第 26 行——正是本论文标题主角基因 HKDC1——出现双重定向篡改：① 左表 D26 = 0.0393153318970296 (-log10 = 1.405438054)，右表 J26 = 0.0243153318970296，两者精确相差 J26 - D26 = -0.0150000000000000 且 13 位小数尾 '3153318970296' 逐字节相同；② E26 是整个 56 行公式列中唯一被硬编码覆盖的单元格，填入静态常数 1.61411979806517 (= -log10(0.0243153318970296))，人为拔高 HKDC1 显著性纵坐标。

#### C17-A4｜[L1] *EMBO Reports* (2025) — `10.1038/s44319-025-00573-8`
- **标题**：CDK1-mediated phosphorylation of LDHA fuels mitosis through LDHB-dependent lactate oxidation.
- **PMID / PMCID**：`40940446` / `PMC12550033` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Corresponding Author (Ping Gao, SCUT / Guangzhou First People's Hospital)
- **受影响工作簿与图板**：3 个工作簿｜`Fig. 1A; Fig. 2B; Fig. 2G (Live-cell Mitotic Duration tracking)`
- **造假特征**：**未排序单细胞有丝分裂时长跨组/跨图整段精确复制(12格/10格) + 精确+33分钟恒定平移(11格)**
- **关键坐标**：`Fig1A!D15:D24==Fig2B!G56:G65; Fig2B!F75:F86==Fig2G!C199:C210; Fig1A!C54:C64 +33 == Fig2B!F173:F183`
- **统计极值**：`Bonferroni-corrected p = 4.54e-13 (12-cell exact), 3.44e-11 (10-cell exact), 1.23e-08 (11-cell +33 min offset)`
- **原始 XML 逐格核验证据**：跨 3 个独立活细胞延时显微追踪工作簿 (按 Cell # 1,2,3... 原始未排序采集, sorted=False, 3分钟帧间隔) 检出 3 段高统计显著性跨处理组/跨图整块复制：① Fig. 2B (LDHB KD + D-lactate, F75:F86) == Fig. 2G (LDHB KD, C199:C210): 连续 12 个未排序单细胞完全相同 [78, 72, 63, 102, 87, 75, 99, 102, 96, 93, 108, 93] (经验单次 p=1.17e-17, Bonferroni 校正 p=4.54e-13)；② Fig. 1A (LDHB KD, D15:D24) == Fig. 2B (LDHB KD + L-lactate, G56:G65): 连续 10 个未排序单细胞完全相同 [66, 84, 111, 84, 138, 66, 69, 45, 105, 99] (p=1.77e-15, Bonferroni p=3.44e-11)；③ Fig. 1A (LDHA KD, C54:C64) 精确 +33 min == Fig. 2B (LDHB KD + D-lactate, F173:F183): 连续 11 个未排序单细胞整体平移 +33 分钟 ([51,48,51,39,42,45,57,48,42,45,54] -> [84,81,84,72,75,78,90,81,75,78,87], p=1.86e-14, Bonferroni p=1.23e-08)。（注：已人工核实排除 Fig. 2C SoNar 为良性 /1.003 归一化，零误报。）

### （二）种子实验室 B（广州大学/中科院东北地理所 孔凡江·刘宝辉·芦思佳）— 3 篇核心 L1 + 2 篇 L2

#### C17-B1｜[L1] *Nature Communications* (2023) — `10.1038/s41467-023-42608-5`
- **标题**：PH13 improves soybean shade traits and enhances yield for high-density planting at high latitudes.
- **PMID / PMCID**：`37884530` / `PMC10603158` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Core Lab Corresponding Authors (Fanjiang Kong, Baohui Liu, Sijia Lu)
- **受影响工作簿与图板**：1 个工作簿｜`SFig. 17c (β-gal assay); SFig. 33g (Pods/plant) vs SFig. 33h (Grain yield) vs Fig. 5e (5 cm)`
- **造假特征**：**种子B同款6-8位小数保尾首位手改(3/3重复) + 75/75全表单株产量冒充单株荚数(小数荚数) + 跨图微调**
- **关键坐标**：`MOESM13::SFig. 17c!C3:D5; MOESM13::SFig. 33g!B3:E22 == SFig. 33h!B3:E22 vs Fig. 5e!N4:P23`
- **统计极值**：`p < 1e-20 (3/3 replicates 6-8 dec tail match in SFig. 17c) + 75/75 non-integer yield-as-pods copy + 11 tweaked cells`
- **原始 XML 逐格核验证据**：41467_2023_42608_MOESM13_ESM.xlsx (零公式) 检出两处独立 L1 实锤：① SFig. 17c (β-半乳糖苷酶活性, Miller units): BD+AD-GmCOP1b 组 (D3:D5) 全部 3/3 重复完全复制自 AD-GmCOP1b+BD 组 (C3:C5) 并手改前 1–2 位小数 (-0.10, +0.04, +0.03) 同时保留 6–8 位随机小数尾 (0.655457395->0.555457395, 0.441721288->0.481721288, 0.48446851->0.51446851; p<1e-20)，与种子 B 论文 10.1038/s41467-021-25800-3 手法完全一致！另 AD+BD 组 B3:B5 为精确等差数列 (50/62.48, 51/62.48, 52/62.48)；② SFig. 33g ('Pods per plant', 单株荚数理应为整数) 竟填入 3 位小数克重 (3.604, 2.435, 16.152, 10.001)，且 75/75 单元格 (TL1H3/phd-1/phd-2/JY202) 与 SFig. 33h ('Grain yield per plant', 单株产量) 100% 逐格重合！同时 SFig. 33h 与 Fig. 5e (5 cm 密植) 对比，60 格中有 49 格 3 位小数完全一致，另 11 格出现微小人工改动 (如 5.123<->5.032, 3.123<->3, 2.147<->2, 10.000<->10.001, 16.012<->16.152, 13.123<->13, 8.902<->8.9)。

#### C17-B2｜[L1] *Nature Communications* (2024) — `10.1038/s41467-024-50623-3`
- **标题**：Subfunctionalisation and self-repression of duplicated E1 homologues finetunes soybean flowering.
- **PMID / PMCID**：`39039090` / `PMC11263555` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Core Lab Corresponding Authors (Fanjiang Kong, Baohui Liu, Sijia Lu)
- **受影响工作簿与图板**：1 个工作簿｜`Fig. 2e; SFig. 8e; SFig. 8f; SFig. 8g (ChIP-qPCR Ct raw matrices)`
- **造假特征**：**整套 ChIP-qPCR Ct 矩阵跨不同靶基因启动子 100% 复制 (80/80格) + 同表内 P5(N)==ELF1B 16/16格精确复制**
- **关键坐标**：`MOESM10::Fig 2e!B3:I12 == SFig 8e!B3:I12 == SFig 8f!B3:I10; SFig 8f!B11:I12 == SFig 8f!B13:I14`
- **统计极值**：`Deterministic 80/80 cross-promoter Ct copy + 16/16 intra-sheet P5(N)==ELF1B exact copy (0 formulas)`
- **原始 XML 逐格核验证据**：41467_2024_50623_MOESM10_ESM.xlsx (零公式) 检出整套 ChIP-qPCR 原始 Ct 矩阵跨图/表内复制：① 正文 Fig. 2e (对应 FT2a 启动子 ChIP-qPCR，表内 A1 标题误标 promoter of E1) 全部 80/80 个 IP+Input Ct 数值 (P1–P4 及 ELF1B) 与 SFig. 8e (promoter of E1，仅将 P4 改名为 P4(N)) 100% 逐字节相同，且与 SFig. 8f (明确标注 promoter of E1Lb，完全不同的靶基因启动子！) 前 80 格 100% 逐字节相同；② 更在 SFig. 8f 单张工作表内部，P5(N)-Wm82 (R11) 与 P5(N)-E1Lb-3xFLAG (R12) 全部 16/16 个 IP+Input Ct 数值竟与阴性内参基因 ELF1B-Wm82 (R13) 及 ELF1B-E1Lb-3xFLAG (R14) 100% 逐格复制 (29.59, 28.4, 28.17, 28.59, 18.74, 19.04, 18.93, 19.02 与 30.92, 30.21, 31.25, 30.21, 21.52, 21.65, 21.92, 22.03)；且 SFig. 8g 的 ELF1B 16 格亦原样复用同一组 Ct。

#### C17-B3｜[L1] *Nature Communications* (2022) — `10.1038/s41467-022-34153-4`
- **标题**：Natural variation of Dt2 determines branching in soybean.
- **PMID / PMCID**：`36307423` / `PMC9616897` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Core Lab Corresponding Authors (Fanjiang Kong, Baohui Liu, Sijia Lu)
- **受影响工作簿与图板**：1 个工作簿｜`Fig. 2g (Flowering time); SFig. 5c (Maturity data — all 5/5 genotypes)`
- **造假特征**：**全部 5/5 基因型表型列内部整块自复制扩增样本量 + 独立敲除/过表达株系间 13格/9格精确复制**
- **关键坐标**：`MOESM7::SFig 5c!A3:E33; MOESM7::Fig 2g!B3:E12`
- **统计极值**：`5/5 genotypes in SFig. 5c internally block-padded + 13-plant CRISPR copy + 2x 9-plant copies in main Fig. 2g`
- **原始 XML 逐格核验证据**：41467_2022_34153_MOESM7_ESM.xlsx 两张主/附图同时检出大规模基因型间复制与列内块粘贴扩样（与种子 B 21/21 基因型复制同构）：① SFig. 5c (成熟期天数, 全部 5/5 基因型均中招): 两个独立 CRISPR 敲除系 Dt2CR1 (D3:D15) 与 Dt2CR2 (E3:E15) 连续 13 株完全相同 [118,119,118,118,120,117,117,118,119,120,118,117,116]；野生型 DN50 末尾 10 株 (A24:A33) 100% 复制自前 10 株 (A3:A12: [112,112,99,108,108,112,108,112,103,105])；Dt2OE1 (B3:B11==B12:B20, 9株自复制)、Dt2OE2 (C3:C11==C12:C20, 9株自复制且等于 B5:B12)、Dt2CR1 (D9:D15==D16:D22, 7株自复制)、Dt2CR2 (E7:E14==E16:E23, 8株自复制)；② 主图 Fig. 2g (开花期天数): Dt2OE1 (B3:B11) == Dt2OE2 (C3:C11) 连续 9 株完全相同 [28,29,27,30,28,28,28,28,28]；Dt2CR1 (D3:D11) == Dt2CR2 (E4:E12) 错位 1 行连续 9 株完全相同 [39,41,40,40,41,40,39,38,42]。

#### C17-B4｜[L2] *Nature Communications* (2023) — `10.1038/s41467-023-42991-z`
- **标题**：Soybean reduced internode 1 determines internode length and improves grain yield at dense planting.
- **PMID / PMCID**：`38040709` / `PMC10692089` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Core Lab Corresponding Authors (Fanjiang Kong, Baohui Liu, Sijia Lu)
- **受影响工作簿与图板**：1 个工作簿｜`SFig. 1 vs SFig. 2 (rin1 10-plant phenotype comparison)`
- **造假特征**：**同一批 10 株 rin1 突变体其余 6 项指标14位小数全同，唯独单株荚数 9/10 株被改写**
- **关键坐标**：`MOESM33::SFig 1!B13:H22 vs SFig 2!C13:I22`
- **统计极值**：`60/60 exact match across 6 traits vs 9/10 plants discordant in Pod numbers per plant alone`
- **原始 XML 逐格核验证据**：41467_2023_42991_MOESM33_ESM.xlsx 中，SFig. 1 (HN35 vs rin1) 与 SFig. 2 (HH43 vs rin1) 的 10 株 rin1 数据 (R13:R22) 在株高、节数、节间长 (14位小数)、单株粒数、单株粒重 (4位小数)、百粒重 (10位小数) 共 6 项性状上 60/60 单元格完全一致，证明为同一批 10 株植株；但仅「单株荚数 (Pod numbers per plant)」一列有 9/10 株数值在两图间明显不一致 (100->105, 101->121, 102->103, 94->98, 95->123, 108->116, 102->104, 100->102, 98->134，仅第10株均为122)。（注：本论文 Fig 1d/5d/5e/SFig 9 的 1/13、1/17、1/19、1/21 循环小数尾已核实为株高/节数整数商，SFig 11e/13 的 Tubulin 为同批次内参，均已排除为良性；此处仅报 L2 跨图荚数篡改/矛盾。）

#### C17-B5｜[L2] *PLoS Genetics* (2019) — `10.1371/journal.pgen.1007993`
- **标题**：Regulation of anthocyanin accumulation via MYB75/HAT1/TPL-mediated transcriptional repression.
- **PMID / PMCID**：`30883549` / `PMC6438577` ｜ **状态**：UNRETRACTED (0 retractions, 0 errata)
- **作者归属**：Middle Co-author (Baohui Liu, GZU); Corresponding Authors: Dawei Zhang, Honghui Lin (Sichuan Univ)
- **受影响工作簿与图板**：1 个工作簿｜`Fig. 1B-F; Fig. 3B-E; Fig. 4B-E; Fig. 5D/F-I; Fig. 7B-D (qPCR Cq raw data)`
- **造假特征**：**跨基因/跨图 qPCR 4格 Cq 精确复制(3组) + 3复孔微扰模板高频平移复用(809组仅312种模板)**
- **关键坐标**：`s018::Fig1B-F!J17:M17==Fig5D!M40:P40; Fig4B-E!J55:M55==Fig7B-D!J13:M13; Fig1B-F!T66:W66==Fig3B-E!H35:K35`
- **统计极值**：`3 exact 4-cell cross-gene/cross-figure Cq copies + 15x/15x/14x/14x jitter-template shifts across 809 triplets`
- **原始 XML 逐格核验证据**：pgen.1007993.s018.xlsx (共 809 组 qPCR 3复孔+均值 Cq，零公式，除 1 行外部链接) 检出：① 3 组跨完全不同基因与不同主图的 4 格 Cq 精确复制：Fig 1B-F DFR(Col-0 High light) == Fig 5D LDOX(Col-0 Control) [22.82, 22.84, 22.77, 22.81]；Fig 4B-E LDOX(Col-0 Control) == Fig 7B-D MYB75(35S:MYB75-HAT1N #9) [24.39, 24.31, 24.26, 24.32]；Fig 1B-F HAT1(High light 1.5h) == Fig 3B-E EGL3(+Vector) [25.36, 25.48, 25.63, 25.49]；② 极度高频的 3 复孔 Cq 差值模板恒定平移复用（例如差值 (+0.02, -0.05) 在全表出现 15 次，仅 Fig 1B-F 一表即跨 Actin 8/DFR/UF3GT 出现 5 次，如 17.33/17.35/17.28 +6.81 -> 24.14/24.16/24.09, +5.49 -> 22.82/22.84/22.77, +6.49 -> 23.82/23.84/23.77；(-0.03,-0.03) 15次、(+0.03,-0.06) 14次、(+0.04,-0.01) 14次）。归属注记：广州大学刘宝辉为中间合作作者（第6/8），通讯作者为四川大学林宏辉/张大伟团队，按严格归属原则单列标注为 L2 合作线索。

---

## 三、Ring 3 依托学院清洁基线（USTC 生命科学 vs 广州大学生命科学）

| 依托机构（Ring 3 基线） | RW 全校记录数 | RW 生科/医学记录数 | PubMed 全校 (2016–2026) | PubMed 生科院 (2016–2026) | PubMed 生科院撤稿/声明 | PubMed 生科院勘误 |
|---|---:|---:|---:|---:|---:|---:|
| **中国科学技术大学生命科学与医学部 (USTC)** | 101 | 25 | 38,270 | 10,567 | 19 (0.18%) | 157 (1.49%) |
| **广州大学生命科学学院 (Guangzhou Univ)** | 170 | 99 | 25,555 | 1,166 | 3 (0.26%) | 12 (1.03%) |

> **基线解读**：
> 1. 两校生科院在 PubMed 官方已标注撤稿率仅为 `0.18%`（中科大生科）与 `0.26%`（广州大学生科），但广州大学全校 Retraction Watch 记录达 `170` 条（其中生科相关 `99` 条，多为未同步或非 PubMed 期刊撤稿）。
> 2. 两座国家级杰青实验室在 2016–2026 年官方撤稿数均为 **0**，但在开源 Source Data Excel 实审中，种子实验室 A 非种子论文 L1 实锤率高达 **18.2%（4/22）**（含种子 21.7%），种子实验室 B 在 *Nature Communications* 非种子论文中 L1 实锤率高达 **50.0%（3/6）**（含种子 57.1%，L1+L2 高达 66.7%）——表明**高度集中于特定高产顶刊课题组的系统性 Source Data 人工手改模式，完全逃逸了传统撤稿监测体系**。

---

## 四、零误报核验门禁：已排除的自动化伪阳性审计日志

所有自动化初筛候选均经逐格原始 XML、分母还原与论文图注交叉检验，以下典型良性模式已全部剔除并归入 CLEAN 分母：

| 实验室 | 论文与工作簿 | 初筛信号 | 人工逐格核验排除依据 |
|---|---|---|---|
| Lab A | `10.1038/s44319-025-00573-8 (Fig 2C SoNar)` | 5组±0.1五位保尾命中 | 经分母检测证实 157/159 格为 4位有效数 / 1.003 归一化（0.1003/1.003 = 0.1），剔除为良性（该文 L1 仅保留未排序单细胞有丝分裂时长 12/10/11 格实锤）。 |
| Lab A | `10.1038/s41467-024-45712-2 (Fig 2n ΔCt)` | 10对两列小数尾重合 | ΔCt(HKDC1-18S) 与 ΔCt(CD274-18S) 同行减去同一 3 复孔 18S 均值（产生 k/300 循环尾 .xx66666667），剔除为良性（该文 L1 仅保留 SFig 1a 标题基因 HKDC1 定向改 P 值与公式覆盖）。 |
| Lab A | `10.1038/s41467-024-51882-w (Fig 6d vs SFig 5e)` | 28格 HIF-1α H-score 重合 | 同批肝癌临床样本队列 HIF-1α H-score 在主图与附图相关性分析中合理复用，判定 CLEAN。 |
| Lab A | `10.1038/s41467-019-13485-8 (MOESM7 Seahorse)` | ROW4 == ROW17 (Basal) | Seahorse 能量代谢标准算法定义 Basal 即加药前基础时间点行，质谱表为常规谱计数/肽段冗余，判定 CLEAN。 |
| Lab A | `10.1038/s41419-021-04199-1 (MOESM3 Proteomics)` | 52组6位小数尾重合 | 质谱强度 ~5e8 以 float32 存储，尾数 .390625/.234375/.203125/.484375 全部为二进制分母 k/64 精度网格，判定 CLEAN。 |
| Lab A | `10.1038/s41467-023-43988-4 (Fig 1e TCGA)` | 45格/17格整数重合 | TCGA-LIHC 生存表合并列 days 依生死状态取 days_to_death 或 days_to_last_followup，判定 CLEAN。 |
| Lab A | `10.1038/s41590-023-01719-3 / s41556-020-0510-3 / s44318-024-00201-6` | 膜片钳 EV 对照/PTEN 队列/GO富集重复 | 经核查为跨面板共享公共对照组、固定半径坐标轴 (4/3 步长) 或通路分析重复导出列，判定 CLEAN。 |
| Lab B | `10.1038/s41467-023-42991-z (Fig 1d/5d/5e/SFig 9 & SFig 11e/13)` | 多组6位小数尾 & Tubulin 14格重合 | 节间长=株高/整数节数 (1/13, 1/17, 1/19, 1/21 循环尾)，Tubulin 为同批 cDNA 内参对照，均剔除为良性（该文仅保留 SFig 1 vs SFig 2 荚数 9/10 株矛盾为 L2）。 |
| Lab B | `10.1038/s41467-023-42608-5 (SFig 24 光谱 & MOESM5 MAF)` | 5对光谱尾 & 3对 MAF 尾 | SFig 24 为 360-780 nm 连续光谱仪读数；MOESM5 MAF 为 k/1080 样本量比值，均剔除为良性（该文 L1 仅保留 SFig 17c 与 SFig 33g/h/Fig 5e 实锤）。 |
| Lab B | `10.1093/plcell/koae041 (Fig. S14)` | 10对列间精确重合 | 表头明确为 SPSS one-way ANOVA Duncan 齐性子集输出 (Subset for alpha=0.05: 1/2/3)，跨列重叠均值属统计软件标准格式，判定 CLEAN。 |
| Lab B | `10.1038/s41467-025-63582-0 (Fig. 1g 100-seed weight)` | 63组2位小数平移 | 经核实两列均为升序排列 (colA_sorted=True, colB_sorted=True) 的密集 2 位小数百粒重，属排序碰撞，判定 CLEAN。 |
| Lab B | `10.1007/s11032-023-01403-2 / pbi.14133 / pbi.70053 / pbi.70466 / 40392-w / 41824-3` | Ka/Ks 分母、DESeq2 log2(n)、RNA-seq 大表碰撞、LC-MS 保留时间轴 | 核实为 Nei-Gojobori k/12 密码子位点分数、DESeq2 log2(整数) 尾数、3万行矩阵生日悖论 (ratio ~1.0x) 及固定色谱保留时间网格，全部判定 CLEAN。 |
| Lab B | `跨论文 51 对窗口重合` | 4-float 窗口跨 DOI 命中 | 逐一核查表头全部为 RNA-seq p.adj / FDR 极小值四舍五入截断至 0.00000 碰撞，确认本簇零跨论文数据复制。 |

---

## 五、经核验 CLEAN 开源 Excel 论文诚实分母清单

### 种子实验室 A CLEAN 论文（共 18 篇，零已确证数据异常）

| 年份 | 期刊 | DOI | 开源 Excel 数 |
|---:|---|---|---:|
| 2026 | EMBO reports | `10.1038/s44319-026-00829-x` | 29 |
| 2026 | Proceedings of the National Academy of Sciences of the United States of America | `10.1073/pnas.2532309123` | 2 |
| 2025 | Advanced science (Weinheim, Baden-Wurttemberg, Germany) | `10.1002/advs.202416590` | 7 |
| 2025 | Life science alliance | `10.26508/lsa.202402978` | 2 |
| 2025 | Protein & cell | `10.1093/procel/pwae052` | 7 |
| 2024 | Cell discovery | `10.1038/s41421-023-00634-z` | 1 |
| 2024 | Nature communications | `10.1038/s41467-024-51882-w` | 3 |
| 2024 | Nature immunology | `10.1038/s41590-023-01719-3` | 12 |
| 2024 | The EMBO journal | `10.1038/s44318-024-00201-6` | 4 |
| 2023 | Nature communications | `10.1038/s41467-023-37227-z` | 4 |
| 2023 | Nature communications | `10.1038/s41467-023-43988-4` | 1 |
| 2022 | Protein & cell | `10.1007/s13238-021-00846-7` | 1 |
| 2021 | BMC biology | `10.1186/s12915-021-01112-2` | 1 |
| 2021 | Cell death & disease | `10.1038/s41419-021-04199-1` | 4 |
| 2020 | Nature cell biology | `10.1038/s41556-020-0510-3` | 14 |
| 2020 | Nature metabolism | `10.1038/s42255-020-0179-8` | 1 |
| 2019 | Life science alliance | `10.26508/lsa.201900413` | 5 |
| 2019 | Nature communications | `10.1038/s41467-019-13485-8` | 3 |

### 种子实验室 B CLEAN 论文（共 56 篇，零已确证数据异常）

| 年份 | 期刊 | DOI | 开源 Excel 数 |
|---:|---|---|---:|
| 2026 | Plant biotechnology journal | `10.1111/pbi.70382` | 11 |
| 2026 | Plant biotechnology journal | `10.1111/pbi.70466` | 11 |
| 2025 | BMC plant biology | `10.1186/s12870-025-06312-4` | 1 |
| 2025 | Frontiers in plant science | `10.3389/fpls.2025.1554399` | 1 |
| 2025 | Frontiers in plant science | `10.3389/fpls.2025.1602756` | 1 |
| 2025 | International journal of molecular sciences | `10.3390/ijms26051882` | 1 |
| 2025 | International journal of molecular sciences | `10.3390/ijms26062588` | 1 |
| 2025 | International journal of molecular sciences | `10.3390/ijms26146689` | 1 |
| 2025 | Nature communications | `10.1038/s41467-025-63582-0` | 5 |
| 2025 | Plant biotechnology journal | `10.1111/pbi.70053` | 1 |
| 2025 | Plant biotechnology journal | `10.1111/pbi.70092` | 1 |
| 2025 | Plant biotechnology journal | `10.1111/pbi.70142` | 1 |
| 2025 | Proceedings of the National Academy of Sciences of the United States of America | `10.1073/pnas.2508709122` | 3 |
| 2024 | Biology | `10.3390/biology13110868` | 1 |
| 2024 | Nature plants | `10.1038/s41477-024-01696-x` | 2 |
| 2024 | Nucleic acids research | `10.1093/nar/gkad786` | 1 |
| 2024 | Plant biotechnology journal | `10.1111/pbi.14409` | 1 |
| 2024 | Proceedings of the National Academy of Sciences of the United States of America | `10.1073/pnas.2321473121` | 5 |
| 2024 | The Plant cell | `10.1093/plcell/koae041` | 2 |
| 2023 | Frontiers in plant science | `10.3389/fpls.2023.1150363` | 1 |
| 2023 | International journal of molecular sciences | `10.3390/ijms24087250` | 1 |
| 2023 | Molecular breeding : new strategies in plant improvement | `10.1007/s11032-023-01380-6` | 1 |
| 2023 | Molecular breeding : new strategies in plant improvement | `10.1007/s11032-022-01352-2` | 1 |
| 2023 | Molecular breeding : new strategies in plant improvement | `10.1007/s11032-023-01403-2` | 3 |
| 2023 | Nature communications | `10.1038/s41467-023-40392-w` | 15 |
| 2023 | Nature communications | `10.1038/s41467-023-41824-3` | 3 |
| 2023 | Nature plants | `10.1038/s41477-023-01350-y` | 15 |
| 2023 | Plant biotechnology journal | `10.1111/pbi.13975` | 1 |
| 2023 | Plant biotechnology journal | `10.1111/pbi.13996` | 1 |
| 2023 | Plant biotechnology journal | `10.1111/pbi.14133` | 1 |
| 2023 | Plant biotechnology journal | `10.1111/pbi.14171` | 1 |
| 2023 | Proceedings of the National Academy of Sciences of the United States of America | `10.1073/pnas.2210791120` | 1 |
| 2023 | Proceedings of the National Academy of Sciences of the United States of America | `10.1073/pnas.2212468120` | 4 |
| 2022 | Frontiers in plant science | `10.3389/fpls.2022.821647` | 5 |
| 2022 | Frontiers in plant science | `10.3389/fpls.2022.987073` | 1 |
| 2022 | Plant biotechnology journal | `10.1111/pbi.13682` | 1 |
| 2022 | Plant biotechnology journal | `10.1111/pbi.13791` | 4 |
| 2022 | Plant physiology | `10.1093/plphys/kiac092` | 1 |
| 2022 | Proceedings of the National Academy of Sciences of the United States of America | `10.1073/pnas.2208708119` | 1 |
| 2021 | BMC plant biology | `10.1186/s12870-021-03301-1` | 1 |
| 2021 | Frontiers in plant science | `10.3389/fpls.2021.649634` | 1 |
| 2021 | Molecular breeding : new strategies in plant improvement | `10.1007/s11032-021-01224-1` | 1 |
| 2021 | Molecular breeding : new strategies in plant improvement | `10.1007/s11032-021-01237-w` | 1 |
| 2021 | Molecular breeding : new strategies in plant improvement | `10.1007/s11032-021-01235-y` | 1 |
| 2020 | Frontiers in plant science | `10.3389/fpls.2020.00272` | 1 |
| 2020 | Frontiers in plant science | `10.3389/fpls.2020.00429` | 1 |
| 2020 | Frontiers in plant science | `10.3389/fpls.2020.593999` | 1 |
| 2019 | BMC plant biology | `10.1186/s12870-019-2117-z` | 3 |
| 2019 | PloS one | `10.1371/journal.pone.0226116` | 3 |
| 2018 | Frontiers in plant science | `10.3389/fpls.2018.00995` | 1 |
| 2018 | Frontiers in plant science | `10.3389/fpls.2018.01867` | 2 |
| 2018 | Nature genetics | `10.1038/s41588-018-0229-2` | 4 |
| 2017 | Genome biology | `10.1186/s13059-017-1289-9` | 10 |
| 2017 | Nature genetics | `10.1038/ng.3819` | 12 |
| 2017 | PloS one | `10.1371/journal.pone.0179554` | 2 |
| 2016 | PloS one | `10.1371/journal.pone.0163012` | 5 |
