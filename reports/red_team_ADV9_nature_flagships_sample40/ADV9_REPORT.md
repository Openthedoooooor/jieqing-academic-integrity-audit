# Red-Team ADV-9 对抗性复核报告：Top-100 以外 *Nature* 旗舰子刊 L1 随机抽样（N = 40）

- **抽样池与排除规则**：从 `live_unique_l1_papers_master.csv`（1,777 条）中筛选全部 *Nature* 旗舰子刊（不含主刊 *Nature*、*Nature Communications* / *Communications\** / *Scientific Reports* / *npj\**，共计 **193** 篇），剔除 `top100_highest_impact_unretracted_l1.csv`（38 篇重叠）及 Bo Huang 21 篇/28 条记录（9 篇重叠，3 篇双重重叠），得到 **149** 篇合格候选论文。
- **模态分布**：149/149（**100.0%**）均为 `Source Data Excel` 模态（*Nature* 旗舰子刊主要依托强制开放的 Source Data Excel 审查）。
- **分层随机抽样（`SEED=20261209`, `N=40`）**：按 Excel 异常机制分层等比例抽取：`exact_block_copy_only` **22** 篇、`offset_tail_lock_plus` **9** 篇、`affine_ratio_plus` **3** 篇、`other_mechanism` **3** 篇、`clinical_patient_dup_plus` **2** 篇、`formula_comment_leak` **1** 篇。
- **执行环境**：全部 API 书目锁定（Crossref + PubMed + Nature.com）、原始 Source Data `.xlsx`/`.xls` 下载与 OOXML 逐格核验均在 **R1**（`Lu-1`, 48 CPUs, 250G RAM）完成，**40/40（100%）** 原始文件下载并核验通过。

## 一、核心裁决汇总与 95% Wilson 置信区间

| 裁决等级 | 数量 | 占比 (N=40) | 含义说明 |
| :--- | :---: | :---: | :--- |
| `🔴 PRIORITY_INVESTIGATION` | **34** | **85.0%** | 原始 Source Data 可 100% 独立复现且无良性假阳性陷阱，需优先调查 |
| `🟠 QUALIFIED_ALTERNATIVE_POSSIBLE` | **4** | **10.0%** | 存在确凿异常，但不能完全排除非蓄意原因（上游列映射/公开队列合并/小整数碰撞/SEM 缩放导出错误） |
| `🔵 ALREADY_CORRECTED_EOC_OR_RETRACTED` | **2** | **5.0%** | 期刊已发布正式更正并明确修订了涉事 Source Data，应移出“新未更正命中”计数 |
| `❌ RETRACT_CLAIM_FP` | **0** | **0.0%** | 经 11 类良性陷阱复核后判定为假阳性，需从主账本永久剔除 |

- **非假阳性率（`🔴 + 🟠 + 🔵` / 40）**：**40/40 = 100.0%**（95% Wilson CI: **[91.2%, 100.0%]**）
- **未更正异常存活率（`🔴 + 🟠` / 40）**：**38/40 = 95.0%**（95% Wilson CI: **[83.5%, 98.6%]**）
- **严格 `🔴` 优先调查率（`🔴` / 40）**：**34/40 = 85.0%**（95% Wilson CI: **[70.9%, 92.9%]**）
- **剔除 2 篇已更正论文后的未更正存活率（`🔴 + 🟠` / 38）**：**38/38 = 100.0%**（95% Wilson CI: **[90.8%, 100.0%]**）

## 二、关键对抗性发现（Guardrail 拦截与勘误核查）

### 1. 需移出“新未更正命中”计数的 2 篇已更正论文（`🔵`）
- `ADV9-02`（`10.1038/s41587-026-03054-y`, *Nat Biotechnol* 2026）：Author Correction `10.1038/s41587-026-03247-5`（2026-07-06）明确修订了 Figs. 1a, 1b, 4n, 4o, 5b–d, 5h, 6d 的 Source Data。
- `ADV9-34`（`10.1038/s42255-023-00866-z`, *Nat Metab* 2023）：Author Correction `10.1038/s42255-026-01648-z`（2026-11）明确修订了 Fig. 5d, Fig. 6g, ED Fig. 1c, ED Fig. 4g, ED Fig. 10f 的 Source Data（备注：现行在线 `MOESM7::S Fig 1g` 仍可见 `1.02347×` 等比关系 14/15 行）。

### 2. “更正不彻底 / 无关勘误”重要核查（保留 `🔴 / 🟠`）
- **更正不彻底残留（Half-Patched Erratum）**：`ADV9-26`（`10.1038/s43587-026-01075-5`, *Nat Aging* 2026）— 2026-08 更正 `10.1038/s43587-026-01156-5` 声称修复了 LTP 数据，但 R1 实时下载的现行在线 `MOESM16_ESM.xlsx`（`modified=2026-05-29`）中 `AJ182:AJ187 (Normal-ST)` 与 `AK182:AK187 (PLX5622-ST)` 仍 **6/6 逐字完全一致**。
- **无关勘误（仅修复其他图注/图像/登录号）**：`ADV9-04`（仅修 ED Fig. 2a 图像）、`ADV9-06`（仅修 GSA 登录号）、`ADV9-15`（仅修 Fig. 6h 比例尺，未修 156/167 中点合成）、`ADV9-32`（仅修 Fig. 2d/3d/5d/5e/6b/ED 5h）、`ADV9-40`（仅修引用/GEO/Fig.3f 配色/ED 10k 图像，未修 Fig. 3b AST 中点合成）。

### 3. Guardrail #1（API 书目锁定）与 Guardrail #2（工作簿 vs 目标区域公式分离）
- **纠正 1 条主账本错误 PMID**：`ADV9-36`（`10.1038/s43018-020-0089-4`）主账本误记为 `35121853`，PubMed 实时核验正确 PMID 为 **`35122046`**。
- **补齐 3 条缺失 PMID**：`ADV9-10` → **`38641678`**，`ADV9-11` → **`42209739`**，`ADV9-24` → **`43126908`**（另 `ADV9-19`、`ADV9-27` 为纯化学/催化期刊，未收录于 PubMed，已通过 Crossref 核实 CLEAN）。
- **严格区分整本公式数与目标区域公式数**：如 `ADV9-28`（`MOESM15::Sheet1` 整表含 **1,029** 个归一化公式，但目标列 `C27:C211` 与 `I27:I211` 为 **0** 公式且 185/185 行 6 位微小数尾锁定，`max_err=7.28e-12`）；`ADV9-25`（全论文工作簿含 **26,000** 公式，但涉事 `ExData Fig. 3` 为 **0** 公式）。

### 4. 审慎降级为 `🟠 QUALIFIED_ALTERNATIVE_POSSIBLE` 的 4 篇论文
- `ADV9-01`（`10.1038/s41477-026-02384-8`, *Nat Plants* 2026）：`Supplementary Table 5` 中 3,510/3,573 行 15 位浮点重合且传播至 Log2FC，属真实数据错误，但不能排除上游 DESeq2 管道列映射失误。
- `ADV9-06`（`10.1038/s41477-022-01197-9`, *Nat Plants* 2022）：小整数植物农艺性状计数本身碰撞率较高，虽有序重合度异常，仍审慎保留替代解释。
- `ADV9-16`（`10.1038/s41593-026-02254-8`, *Nat Neurosci* 2026）：`1.50000×` 精确比值伴随 24 帧偏移，虽极可疑，仍提示核查 SEM/SD（`√(9/4)=1.5`）缩放及导出错误可能。
- `ADV9-23`（`10.1038/s43018-026-01190-7`, *Nat Cancer* 2026）：`Fig. 5b` 中 123/123 个值与 AML 亚型列重合，不能排除公开数据集（TCGA/AML）样本合并去重失误。

## 三、全部 40 篇逐篇裁决总表

| ID | DOI | Live PMID | 期刊 (年份) | Crossref/PubMed | 整本/目标 `<f>` | 裁决等级 | 关键证据与陷阱核查 |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| ADV9-01 | `10.1038/s41477-026-02384-8` | 42680914 (OK) | Nature Plants (2026) | CLEAN/CLEAN | 688/0/3573 | 🟠 QUALIFIED | Wild type_Salt (G) == MYB28W22/OE-1_Control (C) across 3,510/3,573 rows (15-dp exact). Real data error propagated to DESeq2 Log2FC, but accidental pipeline column swap cannot be ruled out. |
| ADV9-02 | `10.1038/s41587-026-03054-y` | 41851305 (OK) | Nature Biotechnology (2026) | CORRECTION/CORRECTION | 0/fixed | 🔵 CORRECTED | Live July 2026 Correction explicitly revised Source Data for Figs. 1a, 1b, 4n, 4o, 5b-d, 5h, and 6d (Segregated as already corrected, NOT new unretracted hit). |
| ADV9-03 | `10.1038/s41589-022-01130-3` | 36138141 (OK) | Nature Chemical Biology (2023) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | F272A Col BG / Col BD == 6.90226 across 7/8 ligand concentrations (plus R184A vs WT ratio claim in fig. 3c). Unretracted. |
| ADV9-04 | `10.1038/s42255-021-00524-2` | 35145325 (OK) | Nature Metabolism (2022) | CORRECTION/CORRECTION | 12/0 | 🔴 PRIORITY | shGS Mouse #3 (N2:N8) == Mouse #6 (Q2:Q8) verbatim across 7/7 longitudinal tumor measurements (0.0871..1.78); plus MOESM20::1g R3(SK-MES-1)==R5(Huh7) 7/7. Half-patched/unrelated 2022 correction. |
| ADV9-05 | `10.1038/s42255-024-01085-w` | 39143266 (OK) | Nature Metabolism (2024) | CLEAN/CLEAN | 211/0 | 🔴 PRIORITY | Fig. 1F vs ED Fig. 2J exact unsorted droplet sequence reuse; Fig. 2E K vs R 156/1,338 exact matches; MOESM4 Fig. 1F U vs AB 38/917 exact. Unretracted. |
| ADV9-06 | `10.1038/s41477-022-01197-9` | 35851621 (OK) | Nature Plants (2022) | CORRECTION/CORRECTION | 1/0 | 🟠 QUALIFIED | Repeated exact matches across integer plant-trait columns (e.g., ED Fig. 4a 16/40, Fig. 1j/1k 8-12/20). Small integer range weakens forensic p-value, though order-preserving overlap warrants query. 2023 Correction fixed only GSA accession code. |
| ADV9-07 | `10.1038/s41551-025-01514-5` | 41102557 (OK) | Nature Biomedical Engineering (2025) | CLEAN/CLEAN | 9406/0 | 🔴 PRIORITY | ALB (D4:D10 == E4:E10) and TP (N4:N10 == O4:O10) 7/7 Control==CKO verbatim clone with triple repeats. Guardrail #2: other workbooks have 9,406 formulas while MOESM5 has 0. |
| ADV9-08 | `10.1038/s41556-023-01211-y` | 37591949 (OK) | Nature Cell Biology (2023) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | Ell3 KD C3:C10 == C11:C18 verbatim across 8/8 consecutive 9-dp floats (0.589286, 0.982143, 0.851190, 0.982143...), inflating n=11 to n=19. Unretracted. |
| ADV9-09 | `10.1038/s41556-026-01926-8` | 41933211 (OK) | Nature Cell Biology (2026) | CLEAN/CLEAN | 120/0 | 🔴 PRIORITY | Values 0.9806, 1.0845 verified verbatim in BOTH Extended Data Fig. 9g and 9h (distinct experimental designs: ±TNF monoculture vs ZBTB5-WT/S127A co-culture). Unretracted. |
| ADV9-10 | `10.1038/s41557-024-01480-6` | 38641678 (POPULATED) | Nature Chemistry (2024) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | After (B) == Before (D) verbatim across all 369,899/369,899 raw TOF-MS ion counts (max|B-D| = 0.0). Guardrail #1: populated missing PMID 38641678. |
| ADV9-11 | `10.1038/s41557-026-02168-9` | 42209739 (POPULATED) | Nature Chemistry (2026) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | Fig. 3A 333K (C/D) == 353K (E/F) 2,001/2,001 identical X & Y; Fig. 3D 448K (F) - 348K (H) = +290,000.0 exact across 1,028/1,028 points. Guardrail #1: populated missing PMID 42209739. |
| ADV9-12 | `10.1038/s41564-026-02351-1` | 42067625 (OK) | Nature Microbiology (2026) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | repeat3 (R16:R21) == repeat2 (R10:R15) bit-for-bit 16-digit IEEE-754 floats INCLUDING identical reversed time-point order. Fair attribution: Bifeng Liu is middle co-author #11/15. |
| ADV9-13 | `10.1038/s41564-026-02411-6` | 42477069 (OK) | Nature Microbiology (2026) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | fig 5 b SFTSV(I)/ATRA(E) = 1.145867-1.145894 (n=38) and SF+RA(M)/ATRA(E) = 1.208762-1.208789 (n=42); fig 4 k B/A = 0.37036 (n=6). Unretracted. |
| ADV9-14 | `10.1038/s41589-022-01084-6` | 35982227 (OK) | Nature Chemical Biology (2022) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | MOESM8::ED Fig. 6a R20==R22 5/6 exact; MOESM7::ED Fig. 5d 11-deoxycortisol vs Estradiol Rep1 7/8 exact, Rep3 vs Rep2 7/8 exact. Unretracted. |
| ADV9-15 | `10.1038/s41593-024-01754-9` | 39266660 (OK) | Nature Neuroscience (2024) | CORRECTION/CORRECTION | 0/0 | 🔴 PRIORITY | 156/167 metabolites have Ctrl_3 == (Ctrl_1+Ctrl_2)/2 verbatim + 11 significant rows shifted by exact integer/0.25 steps (-1500, -0.25, -21, -10000, +10000, -45000, -1000, -25). 2024 Correction only fixed Fig. 6h scale bars. |
| ADV9-16 | `10.1038/s41593-026-02254-8` | 41981336 (OK) | Nature Neuroscience (2026) | CLEAN/CLEAN | 0/0 | 🟠 QUALIFIED | M28:M88 (gD-pHluorin) / O4:O64 (VP26-mCherry) = 1.499991-1.500009 across 61/61 consecutive frames shifted by 24 frames. Strongly anomalous; graded qualified pending raw Prism check. |
| ADV9-17 | `10.1038/s41593-026-02369-y` | 42477457 (OK) | Nature Neuroscience (2026) | CLEAN/CLEAN | 108/0 | 🔴 PRIORITY | ED Fig. 6b F==P & G==Q 404/410 exact (plus adjacent 410/410 clones); ED Fig. 3c push time == occupancy on feeder 24/24 exact (12 saline + 12 25C-NBOMe). Unretracted. |
| ADV9-18 | `10.1038/s41594-026-01766-y` | 41748916 (OK) | Nature Structural &amp; Molecular Biology (2026) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | ED Fig. 4f B34:B85==B171:B222 (52/52), G148:G168==G221:G241 (21/21); Fig. 3g C63:C73==C94:C104 (11/11). Unretracted. |
| ADV9-19 | `10.1038/s41929-026-01624-6` | — (OK) | Nature Catalysis (2026) | CLEAN/NO_PMID | 0/n/a (.xls) | 🔴 PRIORITY | NADP+, NADP++2a, and 2a are 996/996 identical (delta=0.0) across the full UV-Vis spectrum; plus Figure_4d(C+D) 587/590 identical. Note: not indexed in PubMed (chemistry journal); verified CLEAN on Crossref. |
| ADV9-20 | `10.1038/s42255-020-00289-0` | 33020662 (OK) | Nature Metabolism (2020) | CLEAN/CLEAN | 237/0 | 🔴 PRIORITY | AA (ddH2O #18) == AB (ddH2O #19) across 19/20 non-initial 7-dp patch-clamp timepoints. Guardrail #2: workbook has 59 formulas, target sheet 7a has 0. |
| ADV9-21 | `10.1038/s42255-022-00601-0` | 35817856 (OK) | Nature Metabolism (2022) | CLEAN/CLEAN | 5112/0 | 🔴 PRIORITY | G (C16 Peak area) == I (C18-2&C18-1 Peak area) 9/9 hardcoded (f_any=0); plus MOESM14::Final results R25==R36 15/15. Guardrail #2: workbook has 279 formulas. |
| ADV9-22 | `10.1038/s42255-025-01281-2` | 40329008 (OK) | Nature Metabolism (2025) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | P65 == NFKBIA 10/10 exact on R45==R48 AND 10/10 exact on R62==R65 (20/20 mice across mPFC and vHPC). Unretracted. |
| ADV9-23 | `10.1038/s43018-026-01190-7` | 42457944 (OK) | Nature Cancer (2026) | CLEAN/CLEAN | 0/0 | 🟠 QUALIFIED | E305:E427 (123/123 consecutive values) appear verbatim inside columns F..L (AML subtypes). Genuine data duplication error requiring correction, though accidental public-dataset merge is an alternative to fabrication. |
| ADV9-24 | `10.1038/s43018-026-01284-2` | 43126908 (POPULATED) | Nature Cancer (2026) | CLEAN/CLEAN | 6/0 | 🔴 PRIORITY | ExFig.7j HCT116 KRAS RNA abundance: rep2/rep1 is exact constant across all 8/8 fractions in Control (1.315216x), Everolimus (1.403622x), BSJ-4-116 (1.226359x), and Combination (1.330833x), while rep3 is independent. Guardrail #1: populated missing PMID 43126908. |
| ADV9-25 | `10.1038/s43587-025-01026-6` | 41419666 (OK) | Nature Aging (2025) | CLEAN/CLEAN | 26000/0 | 🔴 PRIORITY | G53:J58 vs L53:O58: 7/23 exact + 16/23 exact integer-prefix decimal-tail locks (23/23 total, e.g., 38.92857->58.92857 [+20], 8.5->12.5 [+4]). Guardrail #2: other workbooks have 26,000 formulas while ExData Fig. 3 has 0. |
| ADV9-26 | `10.1038/s43587-026-01075-5` | 41772068 (OK) | Nature Aging (2026) | CORRECTION/CORRECTION | 0/0 | 🔴 PRIORITY | Verified on LIVE online MOESM16_ESM.xlsx (core.xml modified 2026-05-29): AJ182:AJ187 (Normal-ST) == AK182:AK187 (PLX5622-ST) 6/6 exact verbatim [1.1415938..1.2495492]. |
| ADV9-27 | `10.1038/s44160-022-00167-5` | — (OK) | Nature Synthesis (2022) | CLEAN/NO_PMID | 0/0 | 🔴 PRIORITY | P (30% strain) / N (20% strain): n=136, mean ratio = 1.22000013, std = 1.08e-5, CV = 8.82e-6. Not indexed in PubMed (chemistry journal); verified CLEAN on Crossref. |
| ADV9-28 | `10.1038/s41592-025-02962-2` | 41299071 (OK) | Nature Methods (2026) | CLEAN/CLEAN | 139513/0 | 🔴 PRIORITY | Guardrail #2 verified directly: E/K/Q/W have 1,029 normalization formulas, while target range C27:C211 and I27:I211 have 0 formulas and share 185/185 identical 6-dp micro-decimal tails (max_err = 7.28e-12). |
| ADV9-29 | `10.1038/s41477-025-02217-0` | 41617858 (OK) | Nature Plants (2026) | CLEAN/CLEAN | 172/0 | 🔴 PRIORITY | N1:P12 vs AC1:AE12: 10/36 exact 4-dp copies + 5/36 integer-shift 4-dp tail-locks (mod_by='Aiyuan Ma'). Unretracted. |
| ADV9-30 | `10.1038/s41589-023-01456-6` | 37945893 (OK) | Nature Chemical Biology (2024) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | ED_Fig. 9b satisfies y = 0.4*x - 1.078 across permuted columns (J==0.4*C-1.078: 6/6, H==0.4*D-1.078: 5/6, G==0.4*E-1.078: 5/6, I==0.4*F-1.078: 5/6). Unretracted. |
| ADV9-31 | `10.1038/s41589-024-01683-5` | 39039255 (OK) | Nature Chemical Biology (2025) | CLEAN/CLEAN | 41/0 | 🔴 PRIORITY | Smurf1 & Smurf1-C426A Days 1-4 Rep1/Rep2 carry 17-digit repeating floats from baseline normalization, while Rep3 holds short hand-typed values (0.197, 0.261, 0.68, 1.2 / 0.178, 0.227, 0.59, 0.91) right at (Rep1+Rep2)/2. |
| ADV9-32 | `10.1038/s41590-020-0730-5` | 32690950 (OK) | Nature Immunology (2020) | CORRECTION/CORRECTION | 2275/0 | 🔴 PRIORITY | D10:D13 - C9:C12 = [-0.2, -0.2, -0.2, -0.2] exact to 6 dp; E13 - C5 = +2.0 exact. Fair attribution: Conggang Zhang is middle co-author #20/31; last author Søren R. Paludan. |
| ADV9-33 | `10.1038/s41590-026-02454-1` | 41760906 (OK) | Nature Immunology (2026) | CLEAN/CLEAN | 9/0 | 🔴 PRIORITY | Exact 6-dp values (0.744901, 0.482931, 0.823745) verified directly across both Extended Data Fig. 9c (PPE WT model) and 9m (AngII Ldlr KO model). Unretracted. |
| ADV9-34 | `10.1038/s42255-023-00866-z` | 37592008 (OK) | Nature Metabolism (2023) | CORRECTION/CORRECTION | 0/fixed | 🔵 CORRECTED | Live Nov 2026 Correction explicitly updated Source Data for Fig. 5d, Fig. 6g, ED Fig. 1c, ED Fig. 4g, and ED Fig. 10f (Segregated as already corrected; note live S Fig 1g still exhibits ratio 1.02347 across 14/15 rows). |
| ADV9-35 | `10.1038/s42255-024-01057-0` | 38806654 (OK) | Nature Metabolism (2024) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | BV/TV 20/20 mice preserve exact 5-dp mantissas with integer offsets [+10, +3, +10, +10, +4, +10, 0, +10, +10, 0...]. Unretracted. |
| ADV9-36 | `10.1038/s43018-020-0089-4` | 35122046 (CORRECTED) | Nature Cancer (2020) | CLEAN/CLEAN | 3/0 | 🔴 PRIORITY | Row 14 Il1b: C=21.7016->F=30.7016 (+9.0), D=34.5223->G=24.5223 (-10.0), I=27.5075->L=37.5075 (+10.0), J=33.3144->M=13.3144 (-20.0), K=30.411==N=30.411. Unretracted. |
| ADV9-37 | `10.1038/s44161-024-00561-6` | 39528719 (OK) | Nature Cardiovascular Research (2024) | CLEAN/CLEAN | 48/0 | 🔴 PRIORITY | Fig 4 R22==R29 (16/20), R23==R30 (16/20); Fig 6 R28==R52 (13/24); Fig 5 R36==R41 (5/12), R52==R57 (6/12); mod_by='Lei Zhang'. Unretracted. |
| ADV9-38 | `10.1038/s41564-021-00899-8` | 33958765 (OK) | Nature Microbiology (2021) | CLEAN/CLEAN | 0/n/a (.xls) | 🔴 PRIORITY | J4:J17 (Larva Su_YN1) == N4:N17 (Adult Male): 14/14 unsorted CFU counts identical [50, 20, 8, 50, 800, 900...]. Unretracted. |
| ADV9-39 | `10.1038/s41589-024-01689-z` | 39060393 (OK) | Nature Chemical Biology (2025) | CLEAN/CLEAN | 0/0 | 🔴 PRIORITY | Col3 == (Col1+Col2)/2: 30/31 exact (31/31 within 0.005) hardcoded in 6-dp raw replicate table (not a Mean±SD summary sheet). Unretracted. |
| ADV9-40 | `10.1038/s42255-023-00808-9` | 37188818 (OK) | Nature Metabolism (2023) | CORRECTION/CORRECTION | 13/0 | 🔴 PRIORITY | Figure 3b AST: 110.2159, 80.98406 -> 95.60002 and 135.7226, 69.97762 -> 102.8501 exact midpoint synthesis (0 formulas). 2026 Correction did NOT fix Figure 3b Source Data. |