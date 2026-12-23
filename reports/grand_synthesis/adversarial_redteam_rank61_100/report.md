# ADV-3 对抗性红队复核报告（Top-100 排行榜第 `#61–#100` 名，共 40 篇）

> **审计定位**：严格以“敌对辩护律师 / 独立法证复核人”视角，在 **R2（104 核）** 上直接重新拉取 40 篇论文的实时 PubMed/Crossref/EuropePMC API 元数据、全部 8 条 Author Correction 正文、原始 Source Data `.xlsx`/`.xls`/`.zip`/`.docx`/`.pdf` 附件，并对照 `SKILL.md` 第 5 节 **6 条对抗性护栏**与全部 **11 项良性 FP 陷阱**逐篇进行反证。

## 一、核心统计结论

| 四级对抗性判定 | 篇数 | 占比 | 说明 |
|---|---:|---:|---|
| **🔴 PRIORITY_INVESTIGATION** | **27** | **67.5%** | 通过全部敌对反证与 11 项良性陷阱，硬核异常完全可复现且未被勘误修复 |
| **🟠 QUALIFIED_ALTERNATIVE_POSSIBLE** | **10** | **25.0%** | 原始文件中异常真实可复现，但缺乏实验记录时存在合理良性/笔误/量化解释 |
| **⚪ PENDING_EXTERNAL_ASSET** | **1** | **2.5%** | 需无损原分辨率 PDF 图像肉眼复核（`#100` `PMC9053567`） |
| **❌ RETRACT_CLAIM_FP** | **2** | **5.0%** | **2 篇并非假阳性，而是已被期刊 2026 年 11–12 月勘误正式确认并修正的真阳性**（须移出“未修正 Top-100”榜单） |
| **合计** | **40** | **100.0%** | **严格硬核存活率：`27/40 = 67.5%`；可复现异常存活率（🔴+🟠）：`37/40 = 92.5%`；纯良性假阳性：`0/40 (0.0%)`** |

## 二、红队重大纠偏与护栏拦截成果

1. **两篇论文已被期刊在 2026 年 11–12 月正式发勘误修正（须移出未修正 Top-100！）**：
   - **`#73` `10.1038/s41556-019-0352-z`（PMID `31332347`，*Nature Cell Biology*，徐平龙/浙江大学）**：`2026-12-03` 发表 Author Correction (`10.1038/s41556-026-02185-3`, PMID `43132866`)，**明确修正了我们检出的 `Fig. 7c` 两组肿瘤生长曲线数据**（以及 `Supp Fig. 7f`、`Fig. 3l`）。
   - **`#82` `10.1038/s41467-025-56648-6`（PMID `39910101`，*Nature Communications*，高艳锋/周修满/中山大学）**：`2026-11-30` 发表 Author Correction (`10.1038/s41467-026-79734-9`, PMID `43113644`)，**明确修正了我们检出的 `Supplementary Fig. 6e RAW264.7/48h` 复制粘贴错误**（同时修正 `Fig. 4g/f`、`Supp Fig. 1b`、`Supp Table 1` 等）。
   - 其余 6 篇带勘误论文（`#61` 仅单位、`#68` 仅 ED Fig.2 图注、`#71` 仅 Fig.1a/1c 图片、`#91` 仅 Fig.3c 标签/ED Fig.5 图注、`#92` 仅 Supp Fig.13b 图片、`#98` 仅作者名拼写 `Jingjun→Jinjun`）**均未触及我们检出的源数据异常面板**。
2. **护栏 #1（API 书目锁）捕获 5 处元数据瑕疵**：补全 3 个空白 PMID（`#61→34099682`、`#65→34916489`、`#100→35487885`），纠正 `#74` 的 **PMCID 错误**（CSV `PMC8854659` → 实时 EuropePMC **`PMC8854395`**），标记 `#64` 排行榜标题被摘要改写。
3. **护栏 #2（工作簿级 vs 目标区域 `<f>` 公式分离）纠正 14 篇表述**：`#64 (2,112)`、`#66 (39)`、`#67 (7)`、`#70 (39)`、`#73 (1)`、`#74 (1,085)`、`#79 (141)`、`#81 (2,074)`、`#82 (457)`、`#83 (3)`、`#86 (16)`、`#90 (110)`、`#92 (12)`、`#98 (160)` 均存在非零工作簿级公式，绝不能笼统写成“全工作簿 `<f>=0`”。
4. **护栏 #5（精度感知舍入零假设）主动降级 2 篇**：
   - **`#72`（Bo Huang *NCB* 2024，`39261719`）**：130 个精确对称中点中 `67` 个为整数（0dp）、`48` 个为 2 位小数（`[0.98, 1.02, 1.0]`）、仅 **`15` 个为 6 位高精度小数**；原 `p=8.15e-35` 混入了整数/2dp 量化，降级为 `🟠`。
   - **`#92`（*Nat Commun* 2021，`34006824`）**：实时复算 `Sup Fig 8` 中 `<1e-4` 精确中点为 `0`，降级为 `🟠`。
5. **Ensembl 实时 API 独立复验全部 3 篇非 Excel 引物异常（`#65`、`#69`、`#76`）**：三者均 100% 复现错靶/错配（`#65`: `Pfkl→Pck1` 179bp；`#69`: 人骨 `ALP→胎盘 ALPP` 81bp + 小鼠 `Piezo1` 缺 1 nt `A`；`#76`: `Fn14→CIP2A` 130bp），但无原始 Ct/熔解曲线时保留“制表错贴/选错异构体”可能，公平降级为 `🟠`。

## 三、全部 40 篇逐篇红队判定表

| Rank | DOI | API PMID | 期刊 | 工作簿 `<f>` | 目标区 `<f>` | 判定 | 敌对反证与核心证据摘要 |
|---:|---|---|---|---:|---:|---|---|
| 61 | `10.1038/s41467-021-23659-y` | `34099682` | Nature Communications | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.1b 0 ug/mL AgNO3: rep2=0.90*rep1 & rep3=1.10*rep1 EXACT (±10% synthetic triplicates across 31 rows); 2021 Erratum 34210983 fixed affiliation 1 only; blank PMID resolved -> 34099682 |
| 62 | `10.1038/s41467-021-27683-w` | `35058428` | Nature Communications | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.1!C67:G71 (8w NFD) vs Fig.3!C29:G33 (8w NFD-eWATx): 24/25 exact + C69=33.41->C31=20.41 (exact -13.00 integer edit) |
| 63 | `10.1038/s41586-023-06519-1` | `37704733` | Nature | 0 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Extended Fig10 Tb.Sp wt(D38:G38)==mfge8-/-(D39:G39) 4/4 exact while Tb.N/Tb.Th differ; single 4-cell row copy-paste error plausible (co-author #20/25) |
| 64 | `10.1038/s41586-025-08656-1` | `40011786` | Nature | 2112 | 13 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Guardrail #1: CSV title was paraphrase; Guardrail #2: wb_f=2112, CoTACIT sh_f=1632 with 13 visible =1-E/D column-ref bugs (clerical formula bug, not covert hardcoding) |
| 65 | `10.1038/s41392-021-00822-x` | `34916489` | Signal Transduction and Targeted Therapy | 0 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Blank PMID resolved -> 34916489; live Ensembl confirms Mouse Pfkl primers amplify Mouse Pck1 (179bp, 0mm), 0 hits on Pfkl; Pck1 listed separately w/ valid pair -> clerical mis-paste possible |
| 66 | `10.1038/s43587-021-00165-w` | `37117739` | Nature Aging | 39 | 0 | 🔴 PRIORITY_INVESTIGATION | Guardrail #2: wb_f=39 (sh_f=3, rng_f=0); Fig.3t Runx2(L3:L25) vs COL10A1(R3:R25): 15/23 exact + 6/23 exact +1.000000000000000 preserving 13-15 dp |
| 67 | `10.1038/s41588-025-02407-8` | `41286103` | Nature Genetics | 7 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Guardrail #2: wb_f=7 (sh_f=0); Supp Table 1 CTRL-371(scRNA-seq) vs CTRL-8395(ST+SP) match 19/19 clinical/biochem fields; same donor aliased across modalities is plausible |
| 68 | `10.1038/s42255-022-00643-4` | `36203054` | Nature Metabolism | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | 5n!J5:M11 == 5o!F5:I11 (28/28 exact 6-dp floats across distinct drug groups); 2022 Erratum 36241712 fixed ED Fig.2 legend only |
| 69 | `10.7554/elife.47454` | `31290742` | eLife | 0 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Live Ensembl confirms Human ALP primers amplify placental ALPP (81bp, 0mm), 0 hits on bone ALPL; Mouse Piezo1 F missing 1 'A'; isoform/typo possible without raw melt curves |
| 70 | `10.1038/s41467-020-18565-8` | `32958780` | Nature Communications | 39 | 0 | 🔴 PRIORITY_INVESTIGATION | Guardrail #2: Fig3 wb_f=19 (sh_f=8), Fig5 wb_f=20 (sh_f=9), rng_f=0; Fig.3i vs Fig.5j (D8:D27,F8:F27) 20/40 exact + 18/40 integer-shift decimal-tail-locked |
| 71 | `10.1038/s41556-017-0022-y` | `29358703` | Nature Cell Biology | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.2 V40:V58+2.0==Y40:Y58 (19/19 exact) & Fig.6 D18:D31==N18:N31 (13/14 exact); 2024 Erratum 38877086 fixed Fig.1a/1c image only |
| 72 | `10.1038/s41556-024-01503-x` | `39261719` | Nature Cell Biology | 0 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Guardrail #5: 130 exact midpoints break down into 67 integers (0dp), 48 2-dp rounded, ONLY 15 high-precision (6dp); prior p=8.15e-35 overstates significance by mixing quantization |
| 73 | `10.1038/s41556-019-0352-z` | `31332347` | Nature Cell Biology | 1 | 0 | ❌ RETRACT_CLAIM_FP | TRUE_POSITIVE_ALREADY_CORRECTED_BY_JOURNAL: Raw Fig.7 R26 vs R27 (+1/+2/+3/+3/+3 shifts) confirmed, AND Nature Cell Biol Author Correction 10.1038/s41556-026-02185-3 (2026-12-03, PMID 43132866) explicitly corrected Fig.7c |
| 74 | `10.1038/s41467-022-28611-2` | `35177657` | Nature Communications | 1085 | 5 | 🔴 PRIORITY_INVESTIGATION | Guardrail #1: PMCID mismatch CSV PMC8854659 -> API PMC8854395! Guardrail #2: wb_f=1085, sh_f=26, rng_f=5; Supp Fig.3 B17:J21==B34:J38 40/45 exact (pERK vs pAKT) |
| 75 | `10.1038/s41467-025-56344-5` | `39833225` | Nature Communications | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.6 sh-Ctrl P3:R12 vs AB3:AD12: 21/30 exact + 6/30 exact ±5.0 |
| 76 | `10.1038/ncomms13608` | `27905400` | Nature Communications | 0 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Live Ensembl confirms Fn14 primers (extracted from MOESM1731.pdf) amplify CIP2A (130bp, 0mm), 0 hits on TNFRSF12A; table mis-paste vs wrong reagent possible |
| 77 | `10.1038/s41590-024-01834-9` | `38802511` | Nature Immunology | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.3 R28==R32 (16/16 exact across Fig 3i vs 3j) |
| 78 | `10.1038/s41467-020-18267-1` | `32901012` | Nature Communications | BIFF8 | 0 | 🔴 PRIORITY_INVESTIGATION | Legacy BIFF8 .xls (wb_f=N/A): TG-Rhodamine & ATP-Supp Fig.9b quantized synthetic grid + 10 col clones / 24 row clones |
| 79 | `10.1038/s43587-024-00792-z` | `39779911` | Nature Aging | 141 | 0 | 🔴 PRIORITY_INVESTIGATION | Guardrail #2: paper total wb_f=141 across 19 workbooks; prior 27/30 16-digit qPCR clone (GFAP vs LCN2) uncontested by any erratum |
| 80 | `10.1038/s41586-026-10167-6` | `41781621` | Nature | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | ExFig8l verified exact +0.3/+0.4/+0.3 constant shifts preserving 4dp across DPI 2,5,6,8,9,10,14 (e.g. 87.6286/87.9286/88.3286/88.6286) |
| 81 | `10.1038/s41467-021-26259-y` | `34650057` | Nature Communications | 2074 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Guardrail #2: wb_f=2074 (sh_f=324, rng_f=0); Supp Fig.10 Day24(J7:J11,4dp) rounded to 2dp and pasted as Day27(K7:K11,2dp); single-column copy-paste error plausible |
| 82 | `10.1038/s41467-025-56648-6` | `39910101` | Nature Communications | 457 | 0 | ❌ RETRACT_CLAIM_FP | TRUE_POSITIVE_ALREADY_CORRECTED_BY_JOURNAL: Live Fig S6 B46:Z46==B53:Z53 (25/25) still present, AND Nature Commun Author Correction 10.1038/s41467-026-79734-9 (2026-11-30, PMID 43113644) explicitly corrected Supp Fig.6e RAW264.7/48h + Fig.4g/f + Supp Fig.1b + Supp Table 1 |
| 83 | `10.1038/s41556-018-0194-0` | `30224759` | Nature Cell Biology | 3 | 0 | 🔴 PRIORITY_INVESTIGATION | Guardrail #2: wb_f=3 (sh_f=0, rng_f=0); Fig.5 WT rows 8/9 exact ±15.000000000000% & exact midpoints |
| 84 | `10.1038/s41467-019-13700-6` | `31844113` | Nature Communications | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | MOESM3: 96/515 exact symmetric midpoints across Fig.2 Data (24/54), Fig.3 Data (37/123), Fig.5 Data (10/189), Fig.8 Data (25/57) |
| 85 | `10.1038/s41588-022-01173-1` | `36071173` | Nature Genetics | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Exact 16-digit t-test p-value 8.315431360282975E-5 duplicated between Ex_Fig.3p (I18) and Ex_Fig.6p (I4) |
| 86 | `10.1038/s41467-023-40794-w` | `37607944` | Nature Communications | 16 | 0 | 🔴 PRIORITY_INVESTIGATION | Guardrail #2: wb_f=16 (sh_f=0, rng_f=0); Fig 6b N4:Y11 vs Z4:AK11: 32/96 exact, 62/96 within ±0.3 |
| 87 | `10.1038/s42255-025-01379-7` | `40987840` | Nature Metabolism | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.3g: 9/9 rows exact 16-digit IEEE-754 midpoints (field1==mean==(field2+field3)/2, e.g. 619.87547972357095) |
| 88 | `10.1038/s41590-025-02178-8` | `40494934` | Nature Immunology | BIFF8 | 0 | 🔴 PRIORITY_INVESTIGATION | Legacy BIFF8 .xls (wb_f=N/A): independent scan caught 28/62 exact column clones between Fig.1c (Kla positive area) and Fig.2c (Length of mitochondria) |
| 89 | `10.1038/s41556-025-01610-3` | `40033101` | Nature Cell Biology | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | ED Fig.1e vs 1j affine cloning (23 col clones & 3 row clones detected across MOESM19) |
| 90 | `10.1038/s43018-026-01125-2` | `41721136` | Nature Cancer | 110 | 0 | 🔴 PRIORITY_INVESTIGATION | Guardrail #2: wb_f=110 (sh_f=48); Fig.1l G45='562/19' hand-typed typo verified verbatim + 9 col clones across MOESMs |
| 91 | `10.1038/s41586-021-03239-2` | `33597749` | Nature | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | 4.c C20=D18=1.463367671, D20=C18=1.214595167, E20=E19=1.406373351 verified verbatim; 2021 Erratum 33723461 fixed Fig.3c label & ED Fig.5 legend only |
| 92 | `10.1038/s41467-021-23201-0` | `34006824` | Nature Communications | 12 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Guardrail #2: wb_f=12 (sh_f=0); Guardrail #5: Sup Fig 8 has 0 exact <1e-4 midpoints (2-dp/offset rounding); 2022 Erratum 36167804 fixed Supp Fig.13b image only |
| 93 | `10.1038/s41467-020-16742-3` | `32546728` | Nature Communications | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Figure 8b EIS Nyquist: D==1.2*F-27.4 across 58/58 frequencies |
| 94 | `10.1038/s41467-024-53392-1` | `39424801` | Nature Communications | 0 | 0 | 🟠 QUALIFIED_ALTERNATIVE_POSSIBLE | Keyboard-walk/digit-distribution anomaly on Fig.6e tumor volumes; weaker without raw caliper records or bit-exact clones |
| 95 | `10.1038/s42255-020-00325-z` | `33398195` | Nature Metabolism | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Extended Data Fig.3f shGAS5 #1 == shGAS5 #2 (6/12 exact 4-dp OCR values verified verbatim) |
| 96 | `10.1038/s41467-025-57190-1` | `39987131` | Nature Communications | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.4c ESR spectrum of 1O2: 781/1,023 scan points have exact zero-SD wing shifts (R4:R402 +0.050070, R645:R1026 +0.123370) |
| 97 | `10.1038/s41467-020-16831-3` | `32541859` | Nature Communications | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Figure.2e PL E/C=1.100000 (151/151) & Figure.4g J-V E/C=0.983400 (61/61) |
| 98 | `10.1038/s41594-024-01387-3` | `39227720` | Nature Structural &amp; Molecular Biology | 160 | 0 | 🔴 PRIORITY_INVESTIGATION | Guardrail #2: wb_f=160 (sh_f=48, rng_f=0); Figure5g Cell001 vs Cell009 exact -2000/-1000 preserving 6-7dp; 2024 Erratum 39455739 fixed author name spelling only |
| 99 | `10.1038/s41590-023-01640-9` | `37857825` | Nature Immunology | 0 | 0 | 🔴 PRIORITY_INVESTIGATION | Fig.3d cols L==M (60/60 exact) & L==N (60/60 exact) |
| 100 | `10.1038/s41421-022-00409-y` | `35487885` | Cell Discovery | 225 | 0 | ⚪ PENDING_EXTERNAL_ASSET | Blank PMID resolved -> 35487885; Image Forensics Fig.1f vs Fig.4i requires lossless PDF plate visual re-audit; MOESM3 225 formulas are benign 50x dilution (Trap #3) |
