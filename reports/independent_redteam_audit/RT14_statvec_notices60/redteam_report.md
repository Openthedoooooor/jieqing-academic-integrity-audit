# RT-14 Hostile Independent Red Team Audit Report

**Scope**:
- **Part A (`N = 16`)**: All **14** Biomedical Statcheck L1 papers + all **2** PDF-Vector Curve Duplication L1 papers (`stat_vec_16.json`).
- **Part B (`N = 60`)**: All **60** papers with `journal_notice_status != CLEAN` (`noticed_60.json`: 36 `CORRECTION`, 21 `ALREADY_CORRECTED_OR_EOC`, 2 `EOC`, 1 `CORRECTION_FIXES_ANOMALY`).

---

## Executive Summary

| Audit Section | N | Key Outcome |
|---|---:|---|
| **Part A — Statcheck (14)** | 14 | **0 FP retracted (`0.0%`)**, **9 `CONFIRMED_PRIORITY_L1`**, **3 `QUALIFIED_L1_ALT_POSSIBLE`**, **2 `DEMOTE_TO_L2`** (per Step 5 grading schema!). **12/14 mislabeled as `Statcheck` when actually M8 within-table closed-form math.** |
| **Part A — PDF-Vector (2)** | 2 | **2/2 `CONFIRMED_PRIORITY_L1`** (`0.0%` FP). Visually inspected on R1 PDF renders + raw PyMuPDF vector streams + raw `MOESM6_ESM.xlsx`. **1/2 (`s41467-022-34253-1`) mislabeled as PDF-Vector when primary verified defect is Source Data Excel.** |
| **Part B — Noticed Papers (60)** | 60 | **37 `HALF_PATCHED_ERRATUM`** (notice missed flagged panel!), **14 `ALREADY_CORRECTED_OR_EOC`**, **9 `UNFETCHED_NOTICE_PENDING`** (notice text blocked/stub). |

---

## Part A: Major Findings (14 Statcheck + 2 PDF-Vector)

### 1. **14/14 Statcheck Papers Reproduced from Raw PMC XML — Zero Explained by Multiple-Testing Adjustments**
Every single one of the 14 papers was verified directly from raw PMC JATS XML tables/legends (13 cached on R2, `PMC10007818` fetched live from NCBI). **None** can be explained away by Bonferroni, FDR, Holm, Dunnett, one-sided vs two-sided, Welch, df-rounding, Firth, or profile-likelihood asymmetric CIs.

- **CRITICAL TAXONOMY ERROR**: **12/14** papers are actually from `method_M8_crosspaper_stat_collision` (within-table `OR != exp(β)`, `z != β/SE`, point estimate strictly outside 95% CI, verbatim MR OR row clone), **NOT** classic `statcheck` F/t/r/χ²!
- **Per the project's own Step 5 grading schema (`SKILL.md` line 78)**:
  - **2 Classic Statcheck papers → `DEMOTE_TO_L2`**:
    - `10.1002/advs.202406766` (`PMC11714174`): `t(15)=0.0215, p=0.0215` (exact `0.98313`) & non-monotonic `F(2,20)=16.67, p=0.0026 > F(2,20)=8.319, p=0.0023`. (Separate Excel claim unaffected.)
    - `10.1186/s12974-023-02756-3` (`PMC10007818`): 5 gross ANOVA F-vs-P boundary flips verified live in NCBI XML + `Fig. 7F` identical `F(1,20)=0.2811` yielding `P=0.6018` and `P=0.5929`.
  - **3 M8 papers → `QUALIFIED_L1_ALT_POSSIBLE`** (plausible code/transcription error rather than clear synthetic table):
    - `10.3389/fmed.2026.1950889` (`PMC13638423`): 5/7 rows satisfy `OR=exp(β)`; `PLT recovery time` shows exact 10× decimal shift (`ln(3.872)=1.354` vs `β=0.136`).
    - `10.1038/s41598-026-52487-7` (`PMC13396362`): Footnote declares 200 bootstrap resamples; `eICU-Valid` F1 point estimates (`0.856`) match `2·PPV·Sens/(PPV+Sens)` while 95% CIs (`0.406–0.519`) match minority-class F1 (**pos/neg-class swap in code!**), plus verbatim `MIMIC-IV` → `MIMIC-III` F1 column copy-paste.
    - `10.3389/fmed.2025.1709669` (`PMC12705608`): Uniform downward shift across 11/12 predictive metric cells below 95% CIs (possible cutoff/cohort script mismatch).
  - **9 M8 papers → `CONFIRMED_PRIORITY_L1`** (`PMC12263567`, `PMC11214466`, `PMC13216482`, `PMC11552536`, `PMC12688939`, `PMC11688372`, `PMC11965131`, `PMC9817372`, `PMC11708065`).

### 2. **2/2 PDF-Vector Papers — Visually Inspected & Confirmed L1**
1. **`10.1038/s41467-026-78361-8` (`PMC13731645`, *Nature Communications* 2026)** — **`CONFIRMED_PRIORITY_L1`** (dual CN-DE corresponding authors):
   - Visually verified on [p1_crop_top.png](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT14_statvec_notices60/plots/p1_crop_top.png) and [p1_crop_bot.png](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT14_statvec_notices60/plots/p1_crop_bot.png):
   - **BOTH Puff 1** (`n=55` vertices, `max_resid = 0.001403 pt`) **AND Puff 2** (`n=115` vertices, `max_resid = 0.001424 pt`) in **Fig. 2k red** (`200% ΔF/F₀`, *"direct Ca²⁺ measurements"*, R-GECO1) are **exact vector-path translations** of **Fig. 2d blue** (`20 mV`, membrane potential, XXM2.0) shifted by **`dx = -0.152 pt, dy = +358.799 pt`**. Physically impossible cross-modality duplication.
2. **`10.1038/s41467-022-34253-1` (*Nature Communications* 2022, `PMID 36323669`)** — **`CONFIRMED_PRIORITY_L1`** (**MODALITY MISLABEL**):
   - Primary verified anomaly is **Source Data Excel** (`41467_2022_34253_MOESM6_ESM.xlsx`, 114 total workbook formulas), NOT PDF-vector!
   - Tested **FP-2 (shared control)**: `shGFP`/`Mll4KO-shGFP` overlap between Fig. 3i and Fig. 5e *alone* could be a shared control, **BUT** raw Excel proves:
     - Cross-gene shRNA cloning: `Mll4KO Mda5-sh2` (Fig. 3i) vs `Mll4KO Gsdmd-sh2` (Fig. 5e) share exact floats (`Day 16: 219.9016, 171.2216`; `Day 18: 392.999, 279.0187`; `Day 20: 611.454`; `Day 24: 792.6544, 941.6287`).
     - Cross-gene individual mice: `Mda5-sh1` vs `Gsdmd-sh1` (`252.7803`, `494.9233`, `6.767192`).
     - Intra-cohort Day 12 clone within Fig. 3i `sgVector shGFP`: `[252.6583, 109.2004, 205.5606, 109.2004, 205.5606]`.

---

## Part B: Brutal Audit of All 60 Noticed Papers (`journal_notice_status != CLEAN`)

Fetched live Crossref / PubMed / `nature.com` OA notice texts for all **60/60** papers (**52/60** with actual notice text; **8** blocked/stubbed/unindexed).

### Critical Finding #1: **4 Papers Must Be Reclassified to `ALREADY_CORRECTED_OR_EOC` (Remove from "Unaddressed L1"!)**
1. **`10.1038/s41467-025-68119-z`** (*Nat Commun* 2026, `PMID 41501070`): Author Correction `10.1038/s41467-026-75190-7` (`PMID 42399246`) **explicitly replaces the placeholder image and Source Data for `Fig. 4c`** — our exact flagged panel!
2. **`10.1172/jci196094`** (*JCI* 2026, `PMID 41805887`): Official **Expression of Concern** `10.1172/jci214632` (`PMID 43037063`) already issued for Source Data & Figs. 2G, S3A, S5A, S5G after institutional audit.
3. **`10.1172/jci177924`** (*JCI* 2024, `PMID 39621307`): Official **Expression of Concern** `10.1172/jci213314` (`PMID 42878090`) already issued.
4. **`10.1038/s41467-025-65355-1`** (*Nat Commun* 2025, `PMID 41285787`): Author Correction `10.1038/s41467-026-78523-8` (2026-10-02) explicitly updates Ct values & Source Data for `Fig. 7h`.

### Critical Finding #2: **6 REVERSE ERRORS — Previously Labeled `ALREADY_CORRECTED_OR_EOC`, Actually Unrelated Notices (`HALF_PATCHED_ERRATUM`!)**
The Paper-Auditing AI **prematurely wrote off** 6 papers as "already fixed" purely because a notice existed — **without reading the notice text**:
1. **`10.1038/s41467-024-46357-x`** (`s41467-024-49969-5`): **ONLY changed Wei Lu's affiliation from `2` to `3`!**
2. **`10.1038/s41419-024-07157-9`** (`s41419-025-07705-x`): **ONLY swapped `"Jitkaew Siriporn"` → `"Siriporn Jitkaew"`!**
3. **`10.1038/s41392-023-01560-y`** (`s41392-023-01599-x`): **ONLY fixed a Sirius Red image in Fig. 2b** — missed `Vcam1→Col1a1` primer hijack!
4. **`10.1038/s41413-021-00148-y`** (`s41413-021-00160-2`): **ONLY fixed Fig. 3k title typo** — missed `Setd2→Setd3` primer hijack!
5. **`10.1038/s41467-018-07895-3`** (`s41467-021-25986-6`): **ONLY replaced Supp Fig. 1a blots** — missed primer claim!
6. **`10.1038/s41413-018-0041-8`** (`s41413-019-0065-8` & `s41413-025-00462-9`): **ONLY fixed images/legends** — missed human `GAPDH`/rabbit `COL10A1` primer hijack!

### Critical Finding #3: **37 Total `HALF_PATCHED_ERRATUM` Papers**
31 of the 36 `CORRECTION` papers + the 6 reverse-error papers above have **verified verbatim notices that did NOT address our flagged anomaly** (see full per-paper details in [verdicts.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT14_statvec_notices60/verdicts.json)).

### Notice Verdict Cross-Tab (`old -> rt14`)
- `CORRECTION -> HALF_PATCHED_ERRATUM`: **31**
- `CORRECTION -> ALREADY_CORRECTED_OR_EOC`: **2** (`s41467-025-68119-z`, `s41467-025-65355-1`)
- `CORRECTION -> UNFETCHED_NOTICE_PENDING`: **3** (`s41586-026-10361-6`, `advs.202512494`, `s41467-024-54191-4`)
- `EOC -> ALREADY_CORRECTED_OR_EOC`: **2** (`jci196094`, `jci177924`)
- `CORRECTION_FIXES_ANOMALY -> ALREADY_CORRECTED_OR_EOC`: **1** (`s41467-025-56648-6`)
- `ALREADY_CORRECTED_OR_EOC -> ALREADY_CORRECTED_OR_EOC`: **9**
- `ALREADY_CORRECTED_OR_EOC -> HALF_PATCHED_ERRATUM`: **6** (REVERSE ERRORS caught!)
- `ALREADY_CORRECTED_OR_EOC -> UNFETCHED_NOTICE_PENDING`: **6** (`pbio.3003698`, `advs.202502929`, `s13045-024-01643-5`, `apsb.2024.03.030`, `iliver.2022.10.004`, `1476-4598-10-10`)
