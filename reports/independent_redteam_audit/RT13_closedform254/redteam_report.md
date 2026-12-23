# RT-13 Hostile Independent Red-Team Audit: All 254 Closed-Form Clinical/ML Table Math L1 Papers

**Server & Raw Evidence**: R2 (`~/rt_work/rt13`, max 6 threads), **248/254 raw PMC JATS XML/HTML files** retrieved & inspected (97.6%), **254/254 live PubMed `esummary`**, **253/254 live Crossref REST API**, independent FP-6/FP-9/FP-10/FP-11 screening.

## 1. Executive Verdict Table (N = 254)

| RT-13 Verdict | Count | Share (%) | Action Required |
|---|---:|---:|---|
| **`CONFIRMED_PRIORITY_L1`** | **183** | **72.05%** | Keep in Hard-Core Unretracted Unaddressed L1 |
| **`QUALIFIED_L1_ALT_POSSIBLE`** | **36** | **14.17%** | Keep ONLY in Qualified/Secondary Tier (NOT ironclad fabrication) |
| **`DEMOTE_TO_L2`** | **19** | **7.48%** | Remove from Hard-Core L1 -> L2 (typesetting/formula misuse/sign drop) |
| **`RETRACT_CLAIM_FP`** | **7** | **2.76%** | **PURGE completely** (benign FP-6 traps!) |
| **`ALREADY_CORRECTED_OR_EOC`** | **2** | **0.79%** | Remove from unaddressed L1 (published Corrigendum/Erratum!) |
| **`UNVERIFIABLE_NO_RAW_ARTIFACT`** | **7** | **2.76%** | Hold out of verified L1 until raw XML/PDF obtained |
| **`ALREADY_RETRACTED`** | 0 | 0.00% | — |
| **`NON_MAINLAND_LEAK`** | 0 | 0.00% | — |
| **Total** | **254** | **100.00%** | **35 papers (13.78%) removed from Hard-Core L1** |

## 2. Fate of the 64 `QUALIFIED_ALTERNATIVE_POSSIBLE` Sitting Inside L1

The Paper-Auditing AI left **64 `QUALIFIED_ALTERNATIVE_POSSIBLE`** papers inside its headline 254 Closed-Form L1 count. RT-13 finds that **NONE** of those 64 belong in ironclad Hard-Core L1, and **29 of 64 (45.3%)** must be **removed from L1 altogether**:
- **`RETRACT_CLAIM_FP`: 7** (header-label `Z` as `β`, 5-fold CV averaging, multiclass, benign cutoff tie, discrete saturation, segmentation metric definition)
- **`DEMOTE_TO_L2`: 19** (systematic sign omission `exp(-β)=OR`, systematic formula misuse `F1=HM(Sens,Spec)` / `Youden=Sens-Spec` / `Youden=Sens+Spec`, find-replace `.00×10`, reversed UI order, single-row typos/column shifts)
- **`ALREADY_CORRECTED_OR_EOC`: 1** (`10.3389/fonc.2025.1603672` — **NEWLY CAUGHT Corrigendum!**)
- **`UNVERIFIABLE_NO_RAW_ARTIFACT`: 2** (`10.3389/fendo.2026.1818129` XML unavailable; `10.1038/s41467-025-59664-8` claim absent from main XML, only in Supp PDF)
- **`QUALIFIED_L1_ALT_POSSIBLE`: 35** (real quantitative mismatch with plausible benign/typo alternative; keep segregated from ironclad fabrication)

## 3. Critical New Catches (FP-9, FP-6, FP-11)

### A. Newly Caught Live Corrigendum (FP-9) — Missed in Manifest!
- **`10.3389/fonc.2025.1603672`** (`PMC12116352`, `PMID 40438697`, *Frontiers in Oncology* 2025) — Manifest erroneously labeled `CLEAN`. Live **Crossref AND PubMed** BOTH confirm a published Corrigendum: **`10.3389/fonc.2025.1632503`** (`PMID 40567608`, `PMC12188608`, 2025-06-11).
- Plus **`10.1016/j.iliver.2022.10.004`** (`PMC12212652`, `PMID 40636345`, *iLIVER* 2022) — Already flagged `ALREADY_CORRECTED_OR_EOC` in manifest, yet **still counted inside the 254 denominator**. Corrigendum: **`10.1016/j.iliver.2025.100157`** (`PMID 41623676`, `PMC12859622`, 2025-04-01).

### B. 7 Confirmed Benign False Positives (`RETRACT_CLAIM_FP`) Still Inside the 254
1. **`10.1186/s12877-026-07277-1`** (`PMC13069736`) — `FP-6_HEADER_LABEL_Z_AS_BETA`: all 6/6 rows satisfy `β² == Wald` exactly and OR is at exact geometric center of 95% CI.
2. **`10.21037/tp-2026-0587`** (`PMC13833304`) — `FP-6_CV_FOLD_AVERAGING`: 5-fold CV explicitly stated for train & test.
3. **`10.3389/fmed.2025.1603472`** (`PMC12267015`) — `FP-6_CV_FOLD_AVERAGING`: 5-fold CV fold-averaged metrics across full cohort (`n=670`).
4. **`10.3389/fonc.2025.1485393`** (`PMC11968691`) — `FP-6_CV_AND_MULTICLASS`: 5-fold CV fold-averaged 3-class multiclass metrics.
5. **`10.1186/s12885-024-11995-3`** (`PMC10885392`) — `FP-6_BENIGN_FEATURE_TIE`: `K-TIRADS>=4` vs `EU-TIRADS>=4` threshold overlap.
6. **`10.1007/s12672-023-00837-6`** (`PMC10700264`) — `FP-6_DISCRETE_SATURATION_TIE`: `Val n≈91, AUC=1.000` (1 FP difference).
7. **`10.21037/jgo-23-587`** (`PMC10643591`) — `FP-6_SEGMENTATION_METRIC_DEF`: pixel segmentation metric definition.

### C. Raw-XML Verification of the 189 `PRIORITY_INVESTIGATION` Claims
- **183/189 (96.8%)** SURVIVE as **`CONFIRMED_PRIORITY_L1`**!
  - All **9 M13 `C2_Wald_B_SE`** priority cases were spot-checked against raw XML `<thead>` headers — **all 9** explicitly report `Wald`/`Wald χ²` and crash simultaneously against `exp(B)`, `CI`, and `P` (NOT `Z`-as-`Wald` FPs!).
  - All **50 `M2/M18` priority cases** mentioning `cross-validation` somewhere in the text were screened at the `<table-wrap>` level — **0** had fold-averaged CV `Mean ± SD` in their ML metrics tables (the 2 `±` hits were baseline Table 1 patient-characteristic tables!).
  - All **4 `M13` `bootstrap_ci`/`macro_micro` hits** (`[019, 024, 035, 070]`) were confirmed benign keyword mentions (`bootstrap` for nomogram validation; `T1-weighted` MRI) — real regression crashes remain intact.
  - **`[250] 10.1155/2020/2576563`** (`PMC7315287`) confirmed verbatim in raw XML: `Z = 0.841, P = 0.037` and `Z = 5.133, P = 0.029` (impossible under both `Z` and `χ²(1)`).
- **1/189** downgraded to **`QUALIFIED_L1_ALT_POSSIBLE`**: `10.1001/jamanetworkopen.2022.31956` (`PMC9486453`, Table 3 merged-cell layout shift + possible multiclass global P mixing).
- **5/189** held as **`UNVERIFIABLE_NO_RAW_ARTIFACT`**: raw XML fetch failed on R2 (`10.2196/79064`, `10.2196/56580`, `10.1186/s13244-023-01380-2`, `10.1016/j.lanwpc.2022.100406`, `10.1186/s13023-022-02304-x`).

### D. Authorship Check (FP-10)
- **202/254** explicitly verified Mainland China corresponding/senior authors in raw PMC JATS XML.
- **0/254** confirmed non-Mainland leaks (`non_mainland_only_corresp = 0`).

## 4. Bottom Line for Grand Trends v4
The headline **"254 Closed-Form Clinical/ML Table Math L1"** count is inflated by **35 papers (13.8%)** that must be purged, demoted, segregated as already-corrected, or held pending raw artifacts — **plus 36 `QUALIFIED_L1_ALT_POSSIBLE`** papers that must NOT be conflated with ironclad fabrication. The true verified hard-core count is **183 `CONFIRMED_PRIORITY_L1` (+ 36 `QUALIFIED_L1_ALT_POSSIBLE` = 219 total)**!
