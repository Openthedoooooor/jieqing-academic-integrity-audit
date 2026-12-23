# Cluster C207 — Top-4 Chinese Agricultural & Plant Biology Flagships (Zero Pre-Sub)

## 1. Study Design & Cohort Integrity
- **Zero pre-subtraction** strictly stratified Open-Excel benchmark across China's Top-4 Agricultural Universities (**CAU**, **HZAU**, **NJAU**, **NWAFU**), targeting `N=20` verified Source Data Excel papers per university (**80 papers total**, **80 distinct last-authors/PIs**, **253 Excel workbooks**, 2022–2026 *Nature Communications* / *Communications Biology* / *Nature Genetics* / *Nature Plants* / *Plant Communications* / *Molecular Plant*).
- Executed completely on **R2** (104 CPUs) with raw OOXML `<f>`/`<v>` parsing, 12-detector Excel forensic suite, closed-form XML check (`0` hits), ICLAC v14 scan (`0` hits), and live PubMed/Crossref retraction & corrigendum status verification.
- **0.0% False Positive Protocol**: All raw alerts (11,308 total before triage) were systematically triaged and deep-audited at raw XML cell level against all 10 benign FP traps (symmetric error bars / Tukey HSD / MetaWin 95% CIs, Bland-Altman mean columns, qPCR ΔΔCt calibrator subtraction, unit conversions, XPS peak deconvolution baselines, shared X-axes across panels, discrete rounding, normalized fold-change = 1.0).

## 2. Clean Per-University Denominators

| University | Hub | Sampled Total | Active Clean (`scanned_clean`) | Distinct Last-PIs | Workbooks | Retracted in Sample | Corrigendum-Only | L1 (New Unflagged) | L2 (New Unflagged) | Known-Retracted TP |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| China Agricultural University | `CAU` | 20 | **20** | 20 | 64 | 0 | 0 | **1** | **0** | 0 |
| Huazhong Agricultural University | `HZAU` | 20 | **19** | 20 | 56 | 1 | 0 | **0** | **0** | 1 |
| Nanjing Agricultural University | `NJAU` | 20 | **20** | 20 | 64 | 0 | 0 | **0** | **0** | 0 |
| Northwest A&F University | `NWAFU` | 20 | **20** | 20 | 69 | 0 | 1 | **0** | **0** | 0 |
| **TOTAL** | **C207** | **80** | **79** | **80** | **253** | **1** | **1** | **1** | **0** | **1** |

- Harvest also pre-skipped JATS-tagged retraction/correction notices (`CAU=2`, `HZAU=3`, `NJAU=8`, `NWAFU=7`).
- Live PubMed/Crossref check on the 80 sampled research articles identified:
  - **1 already-retracted article**: `HZAU` `PMC13043926` (`10.1038/s41467-026-69695-4`, retracted `10.1038/s41467-026-80283-4` on 2026-11-24; earlier Correction `10.1038/s41467-026-72371-2`).
  - **1 corrigendum-only article**: `NWAFU` `PMC13199489` (`10.1038/s41467-026-71219-z`, Correction `10.1038/s41467-026-75448-0` on 2026-07-09; Source Data clean).

## 3. Verified New Unflagged Hit (`L1 = 1`, `L2 = 0`)

### 3.1 `[CAU]` `PMC13739920` (`10.1038/s41467-026-78320-3` | PMID `42988799` | *Nature Communications* 2026)
- **Last/Corresponding PI**: Weiming Tan (College of Agronomy and Biotechnology, China Agricultural University)
- **Title**: *pH-responsive manganese carboxymethyl chitosan hydrogel releases pesticide to promote rice tillering and suppress root-parasitic weeds*
- **Live Status**: **ACTIVE / UNFLAGGED** (no retraction or corrigendum notices on PubMed or Crossref)
- **Raw-XML Evidence (`41467_2026_78320_MOESM10_ESM.xlsx`, sheet `Fig. 4F`)**:
  - Caption: *"F XRD patterns of CMCS, CMCS-Mn, CMCS-DK6, and DK6."*
  - **4,252 / 4,252** intensity values (**100.00%**, `diffs=0`, `has_formula=0`) between Column **F (`DK6`)** and Column **H (`CMCS-DK6`)** are bit-for-bit identical down to 4 decimal places, including full instrument noise:
    - Row 103: `427.0430` == `427.0430`
    - Row 104: `308.4946` == `308.4946`
    - Row 105: `414.9461` == `414.9461`
    - Row 1503: `221.9114` == `221.9114`
    - Row 1504: `137.5989` == `137.5989`
    - Row 1505: `171.6198` == `171.6198`
- **Fair Attribution Caveat**: Consistent with either accidental copy-paste of the `DK6` XRD trace into the `CMCS-DK6` column during Source Data compilation **or** deliberate spectrum duplication. Requires original raw XRD instrument files for adjudication.

## 4. Segregated Known-Retracted True-Positive Validation (`N = 1`)
- **`[HZAU]` `PMC13043926` (`10.1038/s41467-026-69695-4`, *Nature Communications* 2026, Min Deng — ALREADY RETRACTED `10.1038/s41467-026-80283-4`)**:
  - `41467_2026_69695_MOESM7_ESM.xlsx`, sheet `Supp.Fig.6` (`Supp.Fig.6b-e EDU positive`).
  - Column **G (`PANC1 24h Vehicle`)** vs Column **I (`PANC1 48h Vehicle`)**: **5 consecutive 5-dp values identical** (`50.42735`, `44.68085`, `41.37931`, `46.91358`, `40.54054`), followed by truncated/rounded trailing entries (`50.19512` vs `50`; `52.37374` vs `52`).
  - Excluded from `L1_new_unflagged` and `scanned_clean_active` to keep denominators strictly honest.
