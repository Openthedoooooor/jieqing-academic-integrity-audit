# ADV-2 敌对性红队独立复核报告（Top-100 Ranks `#31–#60`）

> **审计立场**：全程以敌对辩护律师/独立法证复核员视角，在远程服务器 **R2**（104 CPUs）上重新从出版商官方源下载 **271 / 271** 个原始 ESM 文件（`ERR=0`），通过实时 Crossref / EuropePMC / PubMed / SpringerNature HTML API 锁定全部 30 篇论文书目与更正/撤稿状态，并严格执行 `SKILL.md` Section 5 全部 **6 条反错护栏** 与 **11 项良性假阳性陷阱排查**。

## 1. 裁决总览（`n = 30`，零重叠 Ranks `#31–#60`）

| 裁决等级 | 篇数 | 占比 | 含义 |
|---|---:|---:|---|
| 🔴 `PRIORITY_INVESTIGATION` | **21** | **70.0%** | 原始文件 100% 复现、经受敌对辩护与良性陷阱排查后依然成立的高危异常 |
| 🟠 `QUALIFIED_ALTERNATIVE_POSSIBLE` | **8** | **26.7%** | 原始文件可复现真实异常，但无原始实验记录/购买凭证时存在合理笔误或操作失误替代解释 |
| ⚪ `PENDING_EXTERNAL_ASSET` | **0** | **0.0%** | 待付费墙原文或外部全库验证 |
| ❌ `RETRACT_CLAIM_FP` | **1** | **3.3%** | **命中良性假阳性陷阱，必须立即从 Top-100 与 L1 账本剔除** |

- **严格红灯存活率（🔴 / 30）**：**21/30 = 70.0%**
- **非假阳性存活率（(🔴+🟠) / 30）**：**29/30 = 96.7%**
- **假阳性撤回率（❌ / 30）**：**1/30 = 3.3%**（1 篇：`#54`）

## 2. 实时 API 书目锁定（Guardrail #1）

- **已撤稿（Retracted）**：`0 / 30`
- **编辑部关注声明（EOC）**：`1 / 30`（`#36`, `10.1038/ncomms2282`, PMID `23250412`, EOC DOI `10.1038/s41467-025-62941-1`）
- **已发更正/勘误（Correction/Erratum）**：`5 / 30`（`#44, #47, #53, #55, #60`）
- **PMID 错配（Mismatch）**：`0 / 23`
- **原表空白 PMID 实时回填**：`7 / 30`（`#35→37925421`, `#37→35974017`, `#38→33664496`, `#41→32371956`, `#45→35121990`, `#51→39881000`, `#54→38310127`）

## 3. 敌对审计重大纠错（毫不护短！）

### 3.1 必须立即撤回的假阳性（❌ `RETRACT_CLAIM_FP`）
- **`#54` (`10.1038/s41467-024-45101-9`, PMID `38310127`, *Nature Communications* 2024)**：
  - 原 Top-100 表内 `evidence_brief` 空白。经对 `41467_2024_45101_MOESM4_ESM.xlsx` 全部 61 个工作表进行全量扫描，唯一命中的整列复制位于 `Supplementary Figure 5b`（`C4:C600`, `K4:K600`, `S4:S600` 共 597 行完全一致）。
  - **直读原始表头证伪**：三列均明确标注为 **`0 min` 初始基线吸光度**（`a) FeOCl NSs 0 min`、`b) FeOCl/FeOOH NSs 0 min`、`c) 0 min`），而所有非零反应时间点（`5 min` 等）`D vs L` 重合率为 **`0/597`**！另 `Figure 3c`/`3e` 的中点命中系两位小数低吸光度读数的自然舍入。
  - **结论**：典型 **Benign FP Trap（共享 `0 min` 初始基线对照）**，**必须从 Top-100 与 L1 总账删除**！

### 3.2 必须降级的存疑/方法表笔误案例（🟠 `QUALIFIED_ALTERNATIVE_POSSIBLE`，共 8 篇）
- **`#35` (`10.1038/s41392-023-01685-0`)**：`si-hnRNPA2B1#1` 正/反义链同写 `GCAAUUCAUUGAGCGCAUUTT`（真），但无订购凭证不能排除方法表排版误粘。
- **`#37` (`10.1038/s41467-022-32505-8`)**：原表摘要空白；独立扫描新发现 `figure2i`（DSS 模型）与 `figure3h`（IL-10−/− 模型）的 `MLCK/β-actin` **12/12 九位浮点完全一致**（而 `p-MLC2/MLC2` 不同），需核查原始印迹排除跨图误粘贴。
- **`#41` (`10.1038/s41392-020-0155-5`)**：老旧 `.doc` 中 `siMCU` 确含 `MCUR1` 序列，但同文件亦分析 `MCUR1`，存在前作模板误粘可能。
- **`#43` (`10.1038/s41590-023-01462-9`)**：**原记录面板引用错误！** `MOESM15::R97` 实为 `Fig. 5a` 膜突起长度（非 `Fig. 5h FPKM`），确有异常重复尾数；`MOESM24!Sheet1 R69:R75` 未见原报值（疑位于更下方 `10:1` 块），需修正引用并重新定位。
- **`#49` (`10.1038/s41467-019-14146-6`)**：`Figure S5c` 中 6/7 个基因 WT 组数学上确存在 `(w0+w3)/2=0.979242`、`(w1+w2)/2=1.020758` 与精确交叉比值锁，但不能绝对排除误用 2 复孔内参重复归一化。
- **`#51` (`10.1038/s41590-024-02059-6`)**：`Table S11` 中 `CCL2 Reverse` 误粘第 3 行 `S100A4 Forward`（真），属典型附表复制粘贴错误。
- **`#53` (`10.1186/1476-4598-10-10`)**：RT-PCR 段错将 `PTEN` 引物标作 `GAPDH`（真）且使用 ICLAC 细胞系（L2），但正文 TaqMan 段另含正确 `GAPDH` 引物；2026 更正未涉及引物。
- **`#59` (`10.1186/s13045-022-01388-z`)**：`MOESM3` 中 `CD206` 与 `TGF-β` 引物对逐字相同（真），属典型附表误粘。

### 3.3 Guardrail #2 & #3 元数据纠错（避免被第三方抓把柄！）
- **工作簿公式数不可笼统写 `<f>=0`**：`#31`（全 15 文件含 1）、`#32`（`MOESM4` 含 40 个 `AVERAGE/STDEV`）、`#33`（全 23 文件含 2）、`#38`（`MOESM20` 含 8 / 全 15 文件 692）、`#40`（`MOESM13` 含 3 条现行造假公式 / 全 20 文件 18）、`#43`（`MOESM24` 含 21）、`#48`（`MOESM10` 含 170 / `3h` 含 30 / 全 15 文件 618）、`#51`（全 30 文件 206）、`#56`（全 13 文件 4）。
- **`#31` 单元格地址纠错（Guardrail #3）**：`P14`/`P18`/`P11` 对应的是 **`figure 5h` 小鼠 `#4` 第 21/25/18 天**，绝非患者编号！

## 4. 全部 30 篇逐篇裁决表

| # | DOI | PMID (API) | 期刊 (年) | 工作簿 `<f>` / 目标格 `<f>` | 裁决 | 核心复核结论 |
|---:|---|---|---:|---|---|---|
| 31 | `10.1038/s41590-020-00850-9` | `33432230` (MATCH) | Nature Immunology (2021) | MOESM18:0; MOESM10:0 (all 15 files total=1) / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM18::figure 5h中16处倒序小数键盘游走(P11=1136.54321, P14=2039.65432→P18=2639.65432精确+600.00000锁尾.65432)与5i/6g跨图1203.654复现; 0公式硬编码。 |
| 32 | `10.1038/s41467-024-47801-8` | `38643278` (MATCH) | Nature Communications (2024) | MOESM4:40 (AVERAGE/STDEV) / 0 (Fig1e数据格; Fig1f=0) | 🔴 PRIORITY_INVESTIGATION | 20组n=3中6组err=0.0000精确中点、10组<=0.005、均值非对称性0.0077(远偏离0.50); 另Fig 1f(0公式)中SKOV3 NT与BC19 CAR 3/3 10位浮点全同。 |
| 33 | `10.1038/s41556-023-01314-6` | `38168770` (MATCH) | Nature Cell Biology (2024) | MOESM10:0 (all 23 files total=2) / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM10::Fig 3k中DMSO对照组Mouse#7(I4:I13)与IDA给药组Mouse#7(Q4:Q13)全部10/10时间点逐位全同(0..1.4197)。 |
| 34 | `10.1038/s41556-020-0485-0` | `32203417` (MATCH) | Nature Cell Biology (2020) | MOESM2:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM2::Fig. 1b(TAZ 40 µM)中Fields #1(G30:X30)与Fields #3(G32:X32)全部18/18液滴完全一致。 |
| 35 | `10.1038/s41392-023-01685-0` | `37925421` (BACKFILLED) | Signal Transduction and Targeted Therapy (2023) | N/A (.docx) / N/A | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | MOESM1_ESM.docx证实si-hnRNPA2B1#1正义/反义链同写GCAAUUCAUUGAGCGCAUUTT(对比#2正常互补)；无订购单无法排除排版误复制，保守降级。 |
| 36 | `10.1038/ncomms2282` | `23250412` (MATCH) | Nature Communications (2012) | N/A (Image) / N/A | 🔴 PRIORITY_INVESTIGATION | 2025年8月Nature Communications发布编辑部关注声明(10.1038/s41467-025-62941-1, PMID 40817264)，直接确认涉事Fig. 1e/5a处于正式调查中。 |
| 37 | `10.1038/s41467-022-32505-8` | `35974017` (BACKFILLED) | Nature Communications (2022) | MOESM4:0 / 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | MOESM4中figure2i(DSS模型)与figure3h(IL-10−/−模型)的MLCK/β-actin(F129:I131 vs F144:I146)全部12/12 9位浮点全同(而p-MLC2/MLC2不同)；需核查原始印迹排除整块误粘贴。 |
| 38 | `10.1038/s41556-021-00639-4` | `33664496` (BACKFILLED) | Nature Cell Biology (2021) | MOESM20:8 (all 15 files total=692) / 0 | 🔴 PRIORITY_INVESTIGATION | MOESM20::Extend Fig1中Circ-PRKAR1B(K4:K47)与Circ-PLN2(P4:P47)32/44行全同且呈精确等差数列(步长+0.9991685692至15位); AB4:AB47==AC4:AC47 44/44全同; 外部Science独立标为critical。 |
| 39 | `10.1038/s41586-026-10346-5` | `41951742` (MATCH) | Nature (2026) | MOESM5:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现ED Fig. 6 R106:R111(6个细胞因子ELISA): IL-10=0.912241*IL-4+4.646941(18/20鼠, max_err=2.38e-5), IL-17A=0.769344*TNFα+49.260690(15/20鼠), IL-10/IFNg(14/20), IL-4/IFNg(13/20)。 |
| 40 | `10.1038/s41586-022-04756-4` | `35585240` (MATCH) | Nature (2022) | MOESM13:3 (all 20 files total=18) / 3 (=F6+2, =AI24+5, =AI26+5) | 🔴 PRIORITY_INVESTIGATION | MOESM13::Ext. data Fig. 2g含且仅含3条公式: Y6(4w鼠)=F6+2(8.34g, 同组1w=6.34g而其他4w为17.4-22.3g)、AJ24=AI24+5、AJ26=AI26+5，同列兄弟全为硬编码。 |
| 41 | `10.1038/s41392-020-0155-5` | `32371956` (BACKFILLED) | Signal Transduction and Targeted Therapy (2020) | N/A (.doc) / N/A | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | MOESM1_ESM.doc确含CUUCGACACUCAUGCCUUA(siMCU)且同文件亦分析MCUR1；无原始实验记录无法区分方法表误粘前作MCUR1 vs 误用试剂，保守降级。 |
| 42 | `10.1038/s41586-018-0437-z` | `30135584` (MATCH) | Nature (2018) | MOESM14:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM14::extended fig. 5f中全部6/6只SIRT6-/-猴(D6:D11)精确等于SIRT6+/+(C6:C11)×0.3913538455798606(16位IEEE-754全同)。 |
| 43 | `10.1038/s41590-023-01462-9` | `36959292` (MATCH) | Nature Immunology (2023) | MOESM24:21(Sheet2); MOESM15:0 / 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | MOESM15::R97实为Fig.5a膜突起长度(非Fig.5h FPKM)，确实呈现异常重复尾数(64/97/37/27)；MOESM24!Sheet1 R69:R75未见原报0.1101133等值(疑位于更下方10:1区)，降级复核。 |
| 44 | `10.1038/s42255-022-00616-7` | `35995997` (MATCH) | Nature Metabolism (2022) | MOESM7:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM7::Figure 4(Fig. 4B, D7:E26)中19/19连续细胞精确E-D=+0.200000及首行+0.300000(0.334→0.634)。 |
| 45 | `10.1038/s43018-021-00299-1` | `35121990` (BACKFILLED) | Nature Cancer (2021) | MOESM4:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM4::Figure 1: R92(K92:M92==N92:P92)3/3 15位全同；R93(N93:P93=K93:M93+3.0000000000000)精确+3 Ct人工8倍富集。 |
| 46 | `10.1038/s41467-021-26718-6` | `34728628` (MATCH) | Nature Communications (2021) | Source_data:0 (zip解压) / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现Figure 7a跨药物尾数平移(.1298/.14/.6353/.45/.634)及Figure 1c患者组织m6A(10P/10T)→Figure S4c PLC细胞系首位数字篡改粘贴(+1.0/+0.8等)。 |
| 47 | `10.1038/s42255-020-0267-9` | `32839595` (MATCH) | Nature Metabolism (2020) | MOESM12:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现ED Fig. 4a Flag Exp.2/3 12/12精确整数平移锁6位小数(+9,+10,+4,...,+40)及ED Fig. 4d Flag Exp.3 12/12精确中点(含4处.xxx5奇偶泄露)。 |
| 48 | `10.1038/s42255-022-00642-5` | `36192599` (MATCH) | Nature Metabolism (2022) | MOESM10:170 (all 15 files total=618) / 0 (3h C5:G7 & C16:G18) | 🔴 PRIORITY_INVESTIGATION | 100%复现3h表Huh7(C5:G7)==HepG2(C16:G18)全部15/15 16位浮点全同；另MOESM2确含Human ARRDC1误配小鼠Arrdc1引物。 |
| 49 | `10.1038/s41467-019-14146-6` | `31941964` (MATCH) | Nature Communications (2020) | MOESM4:0 / 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | 数学100%复现Figure S5c 6/7基因WT组(w0+w3)/2=0.979242、(w1+w2)/2=1.020758及精确交叉比值锁(runx2/alp等)；无法绝对排除误用2复孔内参归一化之操作失误，保守降级。 |
| 50 | `10.1038/s41592-022-01547-7` | `35879607` (MATCH) | Nature Methods (2022) | MOESM5:0; MOESM6:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM5::Fig. 1g(AAV9==AAV-cMG.QRP, 6/6)与MOESM6::Fig. 2g(AAV-MG1.2 OFC==Striatum, 5/5 9位有效数字)。 |
| 51 | `10.1038/s41590-024-02059-6` | `39881000` (BACKFILLED) | Nature Immunology (2025) | MOESM13:0 (all 30 files total=206) / 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | MOESM13证实CCL2 Reverse误粘第3行S100A4 Forward(TTCTTGGTTTGATCCTGACTGC)；属典型附表排版错位，无原始qPCR记录降级。 |
| 52 | `10.1038/s41586-022-04888-7` | `35768509` (MATCH) | Nature (2022) | MOESM7:0; MOESM15:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现ED Fig. 3b Mouse 4=Mouse 3+(+3,+3,-6)、Mouse 5=Mouse 3+(-12,+4,+8)保7-8位小数；ED Fig. 11b相反药物6h_BMP2与6h_LDN193189 4格14位全同及-0.40/+0.10精确平移。 |
| 53 | `10.1186/1476-4598-10-10` | `21276221` (MATCH) | Molecular Cancer (2011) | N/A (HTML) / N/A | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | 出版商HTML证实GAPDH RT-PCR错写为PTEN引物且含ICLAC Table-1细胞系(BCAP-37, MDA-MB-435S)；但TaqMan段另含有效GAPDH引物，保守降级为方法表/L2合并缺陷。 |
| 54 | `10.1038/s41467-024-45101-9` | `38310127` (BACKFILLED) | Nature Communications (2024) | MOESM4:0 / 0 | ❌ RETRACT_CLAIM_FP | 原CSV无证据摘要。全表61 sheet扫描唯一整列复制为Supp Fig. 5b中C/K/S列(597行)，经直读表头证实全为"0 min"初始基线吸光度，非零时间点(5 min等)0/597重合；Fig. 3c/3e仅2-dp低OD值自然舍入。假阳性，必须剔除! |
| 55 | `10.1038/s41589-022-01014-6` | `35484257` (MATCH) | Nature Chemical Biology (2022) | MOESM18:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现ED Fig. 8c–d中3株独立工程酵母(RB79/RB104/RB148)在CaA与FA双HPLC通道同步发生2/3重复3位小数全同。 |
| 56 | `10.1038/s41590-024-02047-w` | `39762445` (MATCH) | Nature Immunology (2025) | MOESM12/13/18:0 (all 13 files total=4) / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现ED Fig. 9j R39 6只小鼠=C38(9.8893905)+[+3,+10,+16,+12,+5,+10]、R33 4格锁.66565、R10 3格516.4655175及ED Fig. 1l/4a跨队列克隆。 |
| 57 | `10.1038/s41467-024-53242-0` | `39414822` (MATCH) | Nature Communications (2024) | MOESM4:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现Figure 4c中AF==AN(16/16), AG==AO(16/16), AH/AP=0.9363057(=147/157精确比值, 15/15连续天)。 |
| 58 | `10.1038/s41467-023-41943-x` | `37794001` (MATCH) | Nature Communications (2023) | MOESM3:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现Figure 4d EIS Nyquist(In2S3/Cu2S=1.2000×, 37/37行双轴; SnS2/In2S3 Z''=1.3158×, 36/37行)及Figure 5a FT-IR(+50uL H2O/+100mL CO2=1.2100×, 2075/2075行)。 |
| 59 | `10.1186/s13045-022-01388-z` | `36527118` (MATCH) | Journal of Hematology &amp; Oncology (2022) | N/A (.docx) / N/A | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | MOESM3_ESM.docx证实CD206与TGF-β引物对逐字完全相同(CAATTCCTGGCGATACCTCAG / GCACAACTCCGGTGACATCAA)；属典型附表误粘，保守降级。 |
| 60 | `10.1038/s41587-023-01796-7` | `37231262` (MATCH) | Nature Biotechnology (2024) | MOESM3:0 / 0 | 🔴 PRIORITY_INVESTIGATION | 100%复现MOESM3::Fig. 1d PAPV组81/84格(含非Day0的75/78格=96.2%)与PTC(46)/hi-WSN(45)逐行拼接完全一致；2024更正仅提及4c未提及1d。 |
