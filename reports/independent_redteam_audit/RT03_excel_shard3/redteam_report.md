# RT-03 Independent Hostile Red Team Census — Source Data Excel Shard 3 (n = 90)

**Audit Date:** 2026-12-21 | **Compute:** R2 (`~/rt_work/rt03`, ≤6 threads) | **Legal OA Coverage:** **90/90 (100%)** (85 R2 cache + 5 fresh OA Springer static-content downloads; 0 paywall/CAPTCHA bypasses)

## Executive Summary & Verdict Breakdown

| Standardized Verdict | Count | Share | Notes |
| :--- | :---: | :---: | :--- |
| `CONFIRMED_PRIORITY_L1` | **87** | 96.7% | Independently reproduced from raw OOXML/XLS; unretracted; unaddressed by any erratum; Mainland China corresponding/last author |
| `QUALIFIED_L1_ALT_POSSIBLE` | **2** | 2.2% | `s41467-021-26723-9` (weak `.5`-decimal shifts) & `s41467-020-17525-6` (Karolinska corresponding author, CN co-author 14/21) |
| `NON_MAINLAND_LEAK` | **1** | 1.1% | `s41557-026-02233-3` (*Nature Chemistry* 2026, HKU primary corresponding author Jian He — real 140-pt dup, must quarantine from Mainland count) |
| `ALREADY_CORRECTED_OR_EOC` | 0 | 0.0% | 3 errata found live (`FP-9`), ALL 3 verified verbatim to NOT fix the flagged Source Data anomaly |
| `ALREADY_RETRACTED` | 0 | 0.0% | Zero retractions across all 90 DOIs in live PubMed/EuropePMC |
| `RETRACT_CLAIM_FP` | 0 | 0.0% | Zero pure False Positives in Shard 3 |
| `DEMOTE_TO_L2` | 0 | 0.0% | — |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | 0 | 0.0% | All 90/90 workbooks obtained legally and parsed |

## Major Red Team Catches (Manifest Errors & Critical Verifications)

### 1. Live Metadata Stale/Missed Notices (FP-9) — 3 Author Corrections Found
The manifest listed `journal_notice_status: CLEAN` for all 90 papers. Live PubMed/EuropePMC + verbatim `nature.com` HTML checks uncovered **3 published Author Corrections** (none fix the flagged Source Data defect, so all 3 remain `CONFIRMED_PRIORITY_L1`, but the manifest metadata MUST be updated):
- **`10.1038/s41467-021-26302-y`** → Author Correction `10.1038/s41467-025-61622-3` (2025-07-03): fixes **image misuse in Fig. 4f and Fig. 7h only**; leaves **Fig. 3g qRT-PCR `.xls` row 59** (`-0.30000`, `+0.300000`, `+0.200000` edits) completely unaddressed.
- **`10.1038/s41467-022-28566-4`** → Author Correction `10.1038/s41467-022-30446-w` (2022-05-10): fixes **65,536-row Excel truncation** in `Supplementary Data 3` (`MAF Sun-Exposed Melanoma` tab) only.
- **`10.1038/s41467-023-36409-z`** → Author Correction `10.1038/s41467-023-38092-6` (2023-04-25): adds **omitted grant numbers** (`ZR2020JQ30`, `81970198`, `81970366`, `82030051`, `2021YFA1301102`) only.

### 2. Confirmed `NON_MAINLAND_LEAK` (FP-10)
- **`10.1038/s41557-026-02233-3`** (*Nature Chemistry*, 2026): Corresponding author **Jian He** is primarily affiliated with **Department of Chemistry, The University of Hong Kong, Hong Kong, China** (with secondary HKU-SIRI Shenzhen affiliation). The Source Data duplication itself **is 100% real** (`MOESM6_ESM.xlsx::Supplementary Figure 59`, `D2:D142` `0.04 mM` == `E2:E142` `0.06 mM`, 140+ exact fluorescence points), but it MUST be quarantined out of the Mainland-China-led L1 master count.

### 3. Cryptographically Verified Smoking-Gun XML Comments
- **`10.1038/s41467-026-79269-z`** (*Nature Communications*, 2026, `PMC13845060`): Downloaded `41467_2026_79269_MOESM4_ESM.xlsx` (12,491,345 bytes) directly from `static-content.springer.com` and confirmed **`sha256` exact match** (`a734b33fd75f2314a6a1cfc54245d356e0b39dd2ef2de710a4cbe4e876e3ab9c`) against the cached copy. `xl/comments1.xml` contains 4 Chinese threaded comments (on `G35`, `G41`, `G43`, `G115`) verbatim stating: *“教学用途合成值。按 B=5000 的离散网格与疾病内 24 项 Benjamini–Hochberg 校正设置……不应作为真实研究结果。”*

### 4. Hostile Downgrades to `QUALIFIED_L1_ALT_POSSIBLE` (2 papers)
- **`10.1038/s41467-021-26723-9`**: Blind scan found only `5/6` `.5`-decimal shifts on `Suppl.Fig.15d` (`D vs L`: `573.5->441.5`, `737.5->493.5`, `806.5->732.5`); claimed `90/96` tenths-digit matrix was not independently reproduced without originating coordinates.
- **`10.1038/s41467-020-17525-6`**: Raw anomaly reproduces, but manifest notes Mainland co-author **Tao Cheng** is middle author (14/21) while corresponding author is **Yihai Cao** (Karolinska Institutet, Sweden). Requires non-Mainland-corresponding attribution tag.

### 5. Formula Verification (FP-1 Trap Check)
- **31/90** workbooks contain live `<f>` formulas (`workbook_total_formulas > 0`).
- Sampling all **16** formula-bearing anomaly sheets confirmed benign helper/summary formulas (`AVERAGE`, `STDEV`, `TTEST`, unit conversions) on hardcoded raw inputs — **EXCEPT `10.1038/s41467-022-29493-0`**, where **370 live OOXML formulas** `=(B84+C84)/2`..`=(N162+O162)/2` in `Suppl. Fig. 14b-c` literally synthesize Replicate 3 as the arithmetic mean of Replicates 1–2 (NOT a benign FP-1!).

### 6. Precision Refinement Note on `10.1038/s41467-020-19360-1`
- `Supplementary figure2` `R6` vs `R14` (`I:N`, `<f>=null`) unequivocally reproduces `5/6` exact `-10.00 g` and `1/6` exact `-14.00 g` shifts across age cohorts (`[30.82, 31.8, 32.4, 32.81, 33.93, 39.19]` vs `[20.82, 21.8, 22.4, 22.81, 23.93, 25.19]`). However, in an aligned 55-cell window we got `13/55` `.xx` fractional-tail matches rather than the manifest's `39/60` summary figure — the report narrative should cite exact verified row coordinates.

## Artifacts Generated
- `verdicts.json` (90 standardized per-DOI verdicts with raw evidence, formula counts, notices, and FP-trap checks)
- `summary.json` (machine-readable totals and rates)
- `redteam_report.md` (this memo)
