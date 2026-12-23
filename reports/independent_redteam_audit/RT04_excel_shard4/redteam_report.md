# RT-04 Independent Hostile Red Team Report — Excel Shard 4 (`90` Papers)

## Executive Summary
- **Total Audited**: **90 / 90** *Nature Communications* (2023–2024) papers (`unflagged_excel_shard_4.json`).
- **Raw Primary OOXML Coverage**: **90 / 90 (100.0%)** readable workbooks verified directly on **R2** (31 cached on R2 + 59 legally fetched via official Springer Nature OA APIs; `0` paywalled/unreachable).
- **Reproducibility**: **90 / 90** workbooks reproduced independent, formula-free OOXML anomalies (`exact_dup`, `symmetric_midpoint`, `offset_tail_lock`, `constant_ratio`, `keyboard_walk`, or `shared_formula_gap`). **0** pure `RETRACT_CLAIM_FP` and **0** `ALREADY_RETRACTED`.

### Standardized Red Team Verdicts
| Verdict | Count | Share | Notes |
|---|---:|---:|---|
| `CONFIRMED_PRIORITY_L1` | **78** | 86.7% | Raw OOXML reproduced, unretracted, unaddressed, Mainland China led |
| `QUALIFIED_L1_ALT_POSSIBLE` | **6** | 6.7% | Reproduced, but partial notice, intl co-senior, or single-panel caveat |
| `DEMOTE_TO_L2` | **3** | 3.3% | Self-labeled L2 papers leaked into L1 Shard 4 manifest |
| `NON_MAINLAND_LEAK` | **3** | 3.3% | **0 Mainland China corresponding authors** (Harvard, Penn State, HK PolyU) |
| `ALREADY_RETRACTED` | **0** | 0.0% | Live Crossref + Nature banner checks clean |
| `ALREADY_CORRECTED_OR_EOC` | **0** | 0.0% | All 3 published Corrections leave the flagged Excel panel unpatched |
| `RETRACT_CLAIM_FP` | **0** | 0.0% | 0 fabricated/false-positive raw Excel claims |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | **0** | 0.0% | 90/90 OA primary workbooks verified |

## Critical Red Team Catches (Why This Shard Could Not Be Shipped Unaudited)

### 1. Three Confirmed `NON_MAINLAND_LEAK` Cases (FP-10)
Verified directly from live `nature.com` Correspondence sections:
- **`10.1038/s41467-023-38443-3`**: Sole corresponding authors **Gordon J. Freeman** (`gordon_freeman@dfci.harvard.edu`) & **Wenyi Wei** (`wwei2@bidmc.harvard.edu`), Harvard/DFCI/BIDMC (USA). `0` Mainland China corresponding authors.
- **`10.1038/s41467-023-42254-x`**: Sole corresponding authors **Yandong Zhou** (`zhouyd@psu.edu`) & **Donald L. Gill** (`dongill@psu.edu`), Penn State College of Medicine (USA). `0` Mainland China corresponding authors.
- **`10.1038/s41467-024-53006-w`**: Sole corresponding author **Kenneth King-yip Cheng** (`kenneth.ky.cheng@polyu.edu.hk`), **The Hong Kong Polytechnic University (Hong Kong SAR)**. `0` Mainland China corresponding authors.

### 2. Three Pipeline Leaks: Self-Labeled `L2` Papers Inside the `L1` Manifest (`DEMOTE_TO_L2`)
- **`10.1038/s41467-024-46025-0`**: Originating report (`cluster_C61`) explicitly classifies this as **`C61-B-L2-01` (`L2-Interpolation — Excluded from L1 Rate`)** — unreported piecewise linear interpolation of daily mouse weight.
- **`10.1038/s41467-024-48282-5`**: Evidence brief explicitly states **`属计算基准测试单列误粘贴, 审慎定级L2`** (single-column copy in synthetic Vireo-bulk benchmark `fig2i`).
- **`10.1038/s41467-024-49549-7`**: Originating report (`cluster_C2`) explicitly classifies this as **`C2-R2-L2-01`** ("疑似删格错位导致的重复小鼠列复制，虚增样本量 +1，严格定级 L2").

### 3. Systematic Formula-Count Reporting Error (`14 / 90` `[F_CLAIM_MISMATCH]`)
- **37 / 90** papers have **`workbook_total_formulas > 0`** (up to `35,576` formulas in `s41467-023-44393-7`).
- In **14 / 90 (15.6%)** papers, the originating AI brief inaccurately claimed `"0 formulas"` / `"zero formulas"` / `"零公式"` / `"无公式"` when `workbook_total_formulas > 0`.
- While the **target anomaly cells themselves remain formula-free**, claiming `"0 formulas across workbook"` is a factual error that weakens external credibility.

| DOI | `workbook_total_formulas` | Originating Claim Excerpt |
|---|---:|---|
| `10.1038/s41467-023-38516-3` | 252 | 41467_2023_38516_MOESM4_ESM__Source_data_points.xlsx::Fig1.c,f,g,h,i,l (Panel f, sh_f=0): ... |
| `10.1038/s41467-023-40036-z` | 37 | 郑凌通讯/末位作者论文双重铁证（<f>=0；连同C35种子PMC10325996构成郑凌3篇未撤稿末位通讯L1）：(1) Fig 5g中Cas9+Cis与KIM1 KO+Cis两组... |
| `10.1038/s41467-023-40176-2` | 574 | Zero formulas. Bottom 8 consecutive 3-decimal lesion lengths (cm) of OsSGS3 RNAi negative ... |
| `10.1038/s41467-023-41493-2` | 684 | Zero formulas. (1) Genotype transplant: Fig. 3c WT(R108) Plant #1 [34.05172414, 5.17241379... |
| `10.1038/s41467-023-42341-z` | 3838 | Dual independent algebraic replicate synthesis in one workbook: (1) Figure S1C (F-actin or... |
| `10.1038/s41467-023-42608-5` | 105 | 41467_2023_42608_MOESM13_ESM.xlsx (零公式) 检出两处独立 L1 实锤：① SFig. 17c (β-半乳糖苷酶活性, Miller units)... |
| `10.1038/s41467-023-43548-w` | 2 | CAMS药物所Bing Cui参与作者（middle 17/21；注：Crossref含2026-02-09 Correction 10.1038/s41467-026-69408... |
| `10.1038/s41467-024-45745-7` | 8 | 0 formulas in A3:B39 (only 2 =AVERAGE formulas in summary row R40). Across 16 consecutive ... |
| `10.1038/s41467-024-46572-6` | 437 | MOESM8::figureS2f (NOX4, sh_f=0): ALL 12/12 rows of 'independently repeat-2' (D6:D17) fabr... |
| `10.1038/s41467-024-48200-9` | 1206 | 41467_2024_48200_MOESM4_ESM.xlsx (Fig. 1 & Fig. 3, sh_f=0): Off-lattice exact integer subt... |
| `10.1038/s41467-024-48418-7` | 178 | 相分离液滴面积未排序原始序列整块复制以扩增样本量 n (250mM 14行 + 600mM 19行 = 33个液滴重复, <f>=0)... |
| `10.1038/s41467-024-50138-x` | 350 | MOESM11::Supplemental Fig.3 (sh_f=0): In shDUSP18-2 (X/Y/Z), 12/12 rows (R2:R11 + R14:R15)... |
| `10.1038/s41467-024-50464-0` | 316 | 跨越 7 张主图与附图、13 个数据列的系统性时间序列片段拼接克隆 (>150 个 5 位小数时间点, 均无公式 <f>=0)... |
| `10.1038/s41467-024-50623-3` | 2 | 41467_2024_50623_MOESM10_ESM.xlsx (零公式) 检出整套 ChIP-qPCR 原始 Ct 矩阵跨图/表内复制：① 正文 Fig. 2e (对应 FT... |

### 4. Live Journal Notices Verified (`3 / 90` Corrections — NONE Patch Flagged Panel)
- **`10.1038/s41467-023-38605-3`** → Correction `10.1038/s41467-025-61049-w` (2025-06-20): Fixed Fig. 6d, SFig. 6d, SFig. 10b. **Unpatched**: `MOESM6::Supplementary Fig. 7` (`E32:E34` & `H32:H34`, 6/6 exact hardcoded midpoints, `sheet_f=0`).
- **`10.1038/s41467-023-43548-w`** → Correction `10.1038/s41467-026-69408-x` (2026-02-09): Fixed Fig. 5p. **Unpatched**: `MOESM4::Fig.5` (`sheet_f=2`; `71.15533` & `1526.415` duplicated verbatim across `Id1f/f` vs `Id1Lyz-KO`).
- **`10.1038/s41467-024-48282-5`** → Correction `10.1038/s41467-024-48984-w` (2024-06-05): Fixed equal-contribution authorship only. **Unpatched**: `fig2i` (demoted to L2 as above).
- All `12` DOIs that hit Crossref HTTP 429 were independently checked via live `nature.com` pages: **`0` retraction/correction/EOC banners**.

### 5. Targeted Bit-Level OOXML Spot-Verifications (`8 / 8` Confirmed)
- **`10.1038/s41467-024-46889-2`**: `MOESM7::Figure 4a, b S. Figure 19` (`sheet_f=1461`): `L12_f=True`, **`L13_f=False`**, `L14_f=True`; hardcoded `L13=5.7471778829452624` vs true `J13/K13 = 17.035434`.
- **`10.1038/s41467-024-52082-2`**: `MOESM4::Sheet1` (`sheet_f=0`): `O5:O31 == P5:P31`, **27/27** bit-identical errorbar floats (`f_in_range=0`).
- **`10.1038/s41467-024-52585-y`**: `Figure 8f 8g` (`C3:E10`): **8/8** exact hardcoded midpoints (`diff=0.0`).
- **`10.1038/s41467-023-41858-7`**: `S-Figure 10` (`sheet_f=0`): `r3_r13` n=20 `maxdiff=0.68`, `r4_r14` n=20 `maxdiff=0.80`.
- **`10.1038/s41467-024-51736-5`**: `MOESM8` `Figure S2b` & `Figure S11d` (`sheet_f=0`): both contain `1.62801`.
- **`10.1038/s41467-024-47796-2`**: `MOESM5_ESM.zip::source date/Supplementary Fig.17.xlsx` (`f=0`): 3,003-row stress series confirmed across 5 sheets (`0.028%`, `0.17%`, `4.75%`, `21.9%`, `58.4%`).
- **`10.1038/s41467-023-38605-3`**: `MOESM6::Supplementary Fig. 7` (`sheet_f=0`): **6/6** hardcoded midpoints (`9.435, 10.955, 12.085, 17.5465, 18.46, 19.69`).
- **`10.1038/s41467-023-43548-w`**: `MOESM4::Fig.5` (`sheet_f=2`): `71.15533` & `1526.415` exact cross-genotype duplicates.

### 6. Bottom Line Recommendation
- Remove **3** `NON_MAINLAND_LEAK` DOIs and **3** `DEMOTE_TO_L2` DOIs from the Mainland China Priority L1 master table immediately.
- Separate **6** `QUALIFIED_L1_ALT_POSSIBLE` DOIs with explicit caveats (partial correction, international co-senior authorship, or single-panel scope).
- Fix the **14** `"0 formulas"` wording errors by reporting **both** `workbook_total_formulas` and `target_range_formulas` on every single entry.