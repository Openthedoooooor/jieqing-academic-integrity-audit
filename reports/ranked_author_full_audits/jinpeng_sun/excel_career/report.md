# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Jin-Peng Sun (孙金鹏)

- **ORCID**: `0000-0003-3572-1580`
- **Institution**: School of Basic Medical Sciences / Qilu Hospital, Shandong University & Peking University (山东大学基础医学院 / 齐鲁医院；北京大学)
- **Verified OpenAlex IDs**: `A5046921329, A5100663030, A5157978644, A5164381005` (primary ORCID-pinned profile `A5100663030`; split SDU/Shandong Provincial Hospital profiles verified with zero homonym leakage)
- **Ranking Seed**: Overall #16 / Batch 3 (`4` confirmed L1 + `2` qualified seed DOIs; all `6/6` resolved and re-verified verbatim from raw OOXML)

## 1. Full-Career Disambiguation Summary

| Metric | Value |
|---|---:|
| Raw candidates (OpenAlex + PubMed) | 278 |
| Notice records separated | 6 |
| Homonyms purged | 24 |
| Preprint/version duplicates removed | 4 |
| **Deduplicated true career corpus (`n`)** | **244** (2002-2026) |
| First author | 15 (incl. 4 also corr) |
| Last and corresponding | 57 |
| Last (not flagged corr) | 17 |
| Corresponding (non-last) | 67 |
| Total last or corresponding | 141 |
| Middle author | 88 |
| Co-authored with **Xiao Yu (于晓)** | **107 / 244 (43.9%)** |
| Seed confirmed L1 DOIs resolved | **4/4** |
| Seed qualified DOIs resolved | **2/2** |

> **Fair Attribution Note**: Jin-Peng Sun and Xiao Yu (山东大学, `0000-0003-1119-8334`) share `107/244` career publications (`43.9%`), including 3 of the 4 seed confirmed L1 papers (`10.1038/s41589-022-01084-6`, `10.1038/s41589-023-01456-6`, `10.1038/s41467-024-54305-y`), 1 of the 2 qualified seeds (`10.1038/s42255-023-00899-4`), and middle-author L1 `10.1038/s41467-022-33851-3`. Conversely, `10.1038/s41586-025-08792-8` (PKU collaboration with Changtao Jiang & Wei Kong), `10.1038/s41467-024-52585-y`, and the newly discovered `10.1038/s41586-024-07569-9` (`corr` 18/20) do **not** include Xiao Yu.

## 2. Official Notices Census (100% PubMed + Crossref)

- Checked **244** disambiguated career papers (**197** PMIDs, **241** DOIs).
- **0 Retractions**, **0 Expressions of Concern**.
- **9 Corrected papers** (**17** notice records in PubMed/Crossref) — full table in [official_notices.csv](official_notices.csv). None of the 4 seed L1s, 2 qualified DOIs, or the newly discovered *Nature* 2024 L1 carry any official retraction, EOC, or correction notice. One clean OA Excel control (`10.1038/s42255-024-01070-3`) carries Correction `10.1038/s42255-025-01335-5`.

## 3. Legal OA Source Data Excel Forensics (Raw OOXML)

- **OA candidates probed**: **56** (Nature Portfolio, eLife, PLOS).
- **Deduplicated OA Excel papers audited**: **21** (**117** unique `.xlsx` workbooks).
- **Seed L1s reproduced verbatim**: **`4/4`**.
- **Seed qualified DOIs reproduced verbatim**: **`2/2`** (including RT34 formula-aware verification of live `=AVERAGE(C58:D58)` and `=AVERAGE(C59:D59)` in `10.1038/s41467-024-52585-y`).
- **Additional prior master/C14 confirmed L1 co-author papers**: **2** (both middle author: `10.1038/s41556-023-01314-6`, `10.1038/s41467-022-33851-3`).
- **NEW unflagged L1 discovered**: **1** — **`10.1038/s41586-024-07569-9`** (*Nature* 2024, **corresponding author** `18/20`, `wb_f=0, sh_f=0, rng_f=0`, `Extended Data Fig. 9e` `S194A` `G53:I58` 6/6 consecutive doses exact arithmetic midpoint).
- **NEW conservative L2 / pending text-check**: **2** (both middle author: `10.1038/s41467-026-71834-w`, `10.1038/s42003-026-10686-y`).
- **Clean OA Excel controls**: **`10/21` (`47.6%`)** — 5 zero-alert papers + 5 raw alerts cleared under 0%-FP criteria (lattice rounding, Prism ANOVA summary tables, serial dilution axis, legitimately labeled shared WT/control curves).

### Confirmed & Qualified Excel Findings (`11` papers, verbatim raw OOXML)

| DOI | Year | Journal | Role (pos) | XY | Tag | Tier | WB/Sh/Rng `<f>` | Verbatim Pattern |
|---|---:|---|---|---|---|---|---|---|
| `10.1038/s41586-025-08792-8` | 2025 | Nature | corr (25/26) | False | seed_L1 | `CONFIRMED_PRIORITY_L1` | `0/0/0` | C18:0 (C12:L12) and C20:0 (C13:L13) match 10/10 values bit-for-bit (e.g., 0.0055281, 0.0050880, 0.0057240, ..., 0.0075760); zero formulas. Co-corr collaboration with Changtao Jiang & Wei Kong (PKU). |
| `10.1038/s41589-022-01084-6` | 2022 | Nature Chemical Biology | corr (29/30) | True | seed_L1 | `CONFIRMED_PRIORITY_L1` | `0/0/0` | Cross-compound exact duplication (Dihydrotestosterone E20:I20 vs DHEA E22:I22: [0.019427, 0.024187, 0.001, -0.01038, -0.00919]) plus ED Fig. 6g symmetric midpoint cluster (7 triplets); zero formulas. Xiao Yu is last/co-corr author. |
| `10.1038/s41589-023-01456-6` | 2023 | Nature Chemical Biology | last_and_corr (24/24) | True | seed_L1 | `CONFIRMED_PRIORITY_L1` | `0/0/0` | Exact constant-multiplier synthesis (W186 D/C = 1.005800 verbatim), exact -0.0045 fractional-tail-lock offset (L412 I124:J179), and ED_Fig. 1d exact midpoint triplicates (ACTH pg/ml: [11.7619, 9.548, 10.65495]); zero formulas. Jin-Peng Sun is last/co-corr; Xiao Yu co-corr. |
| `10.1038/s41467-024-54305-y` | 2024 | Nature Communications | last_and_corr (26/26) | True | seed_L1 | `CONFIRMED_PRIORITY_L1` | `0/0/0` | Bit-exact replicate duplication on 6/7 5-decimal doses (9.73626, 9.56701, 9.30671, 9.68885, 9.77193, 11.71101) plus single inserted-digit '3' edit on row 10 (I10=10.5865 -> K10=10.53865); zero formulas. Jin-Peng Sun is last/co-corr; Xiao Yu co-author. |
| `10.1038/s42255-023-00899-4` | 2023 | Nature Metabolism | corr (20/22) | True | seed_qualified | `QUALIFIED_L1_ALT_POSSIBLE` | `120/120/0` | Cross-workbook body-weight offset of exact -2.00 g across WT,HFD,Vehicle (Fig 8) vs GPR132fl/fl,HFD (Fig 2) (e.g., 25.1->23.1, 24.1->22.1, 25.06->23.06, 24.84->22.84, 23.89->21.89); live formulas are solely T.TEST p-values (MOESM11=88, MOESM7=32) with rng_f=0 on data cells. Xiao Yu is co-corr. |
| `10.1038/s41467-024-52585-y` | 2024 | Nature Communications | corr (15/16) | False | seed_qualified | `QUALIFIED_L1_ALT_POSSIBLE` | `4/2/0` | Confirmed RT34 partial live formulas =AVERAGE(C58:D58) and =AVERAGE(C59:D59) in Supplementary Fig. 15 (sh_f=2), alongside formula-free Figure 8f 8g H2R-WT C3:E10 (sh_f=0, rng_f=0; 8/8 exact 7-decimal midpoints plus -11 row duplicating -10 row). Formula-aware separation confirms hardcoded midpoints coexist with live AVERAGE cells. |
| `10.1038/s41556-023-01314-6` | 2024 | Nature Cell Biology | middle (19/23) | False | master_L1_coauth | `CONFIRMED_PRIORITY_L1` | `0/0/0` | Prior master/C14 confirmed L1 reproduced verbatim: 10/10 exact 9-decimal tumor-volume trajectory match (0, 0.0871215, 0.197967168, ..., 1.4197) across arms; zero formulas. Jin-Peng Sun is middle author (19/23); Bo Chu is senior PI. |
| `10.1038/s41467-022-33851-3` | 2022 | Nature Communications | middle (9/13) | True | prior_c14_L1_coauth | `CONFIRMED_PRIORITY_L1` | `0/0/0` | Prior C14-NEW-02A/B confirmed L1: WT replicate block propagated across figure4f and Supp Fig. 5a/5b/5c with zero formulas. Jin-Peng Sun is middle author (9/13); Xiao Yu & H. Eric Xu are co-corresponding. |
| `10.1038/s41586-024-07569-9` | 2024 | Nature | corr (18/20) | False | NEW_unflagged_L1 | `CONFIRMED_NEW_L1` | `0/0/0` | NEW DISCOVERY: 6/6 consecutive FFA doses (-4 to -6.5 log M) of S194A have exact arithmetic midpoint Rep2=(Rep1+Rep3)/2 to 7 decimal places (G53:I53=[-0.004882588,-0.0063875,-0.0078924], G54:I54=[-0.0052,-0.006305,-0.00741], G55:I55=[-0.003584,-0.005017,-0.00645], G56:I56=[-0.00195,-0.002625,-0.0033], G57:I57=[-0.000518,-0.00104,-0.001562], G58:I58=[+0.000159,-0.0004755,-0.00111]), zero formulas across workbook (wb_f=0). Co-plotted WT (D53:F58) and F198A (J53:L58) show 0/6 midpoints. Note: Fig. 1c/ED Fig. 6 lattice-quantized midpoints excluded (0% FP); pasted-as-values AVERAGE for a missing 3rd replicate cannot be ruled out without raw instrument logs. Jin-Peng Sun is corresponding author (18/20). |
| `10.1038/s41467-026-71834-w` | 2026 | Nature Communications | middle (12/17) | True | NEW_unflagged_L2 | `QUALIFIED_L2` | `0/0/0` | Conservative L2: SI1g J093-0968 shows 5/6 doses with exact -0.0005 offset (D40:D44 vs F40:F44: 0.093->0.0925, 0.0936->0.0931, 0.0908->0.0903, 0.0957->0.0952, 0.0982->0.0977) and 4/6 exact -0.0004 offset (D40:D43 vs E40:E43), zero formulas; low-precision 0.0001 OD lattice warrants conservative L2 pending raw plate export. Middle author (12/17); Xiao Yu co-author. |
| `10.1038/s42003-026-10686-y` | 2026 | Communications Biology | middle (11/13) | False | NEW_unflagged_L2 | `QUALIFIED_L2_PENDING_TEXT_CHECK` | `0/0/0` | Conservative L2 pending label/text check: 6/6 exact 6-decimal floats (1.629148, 1.575384, 1.876568, 1.443044, 1.490119, 1.331065) appear vertically in 3F (N16A) and horizontally in upper Figure3 row K21:P21 (plus WT B75=I22=2.008135), likely transposed reuse of same N16A cohort. Middle author (11/13). |

### Clean OA Excel Controls (`10/21`)

`10.1038/s41419-025-08339-9`, `10.1038/s41467-020-18433-5`, `10.1038/s41467-021-22731-x`, `10.1038/s41467-021-25020-9`, `10.1038/s41467-023-35882-w`, `10.1038/s41467-023-37267-5`, `10.1038/s41467-023-40705-z`, `10.1038/s41467-025-61966-w`, `10.1038/s41589-025-01896-2`, `10.1038/s42255-024-01070-3`

> **Forensic Calibration Note**: All findings document reproducible quantitative anomalies and investigation priority tiers from legally accessible OA Source Data OOXML and API-locked bibliographic metadata. No claim of intentional fraud is made without access to original laboratory notebooks, raw instrument files, and author responses.

## Deliverables
- [career_ledger.csv](career_ledger.csv)
- [official_notices.csv](official_notices.csv)
- [excel_verdicts.json](excel_verdicts.json)
- [summary.json](summary.json)
- [report.md](report.md)
