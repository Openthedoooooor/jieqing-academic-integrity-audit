# Modality 1 Full-Career Integrity & Source Data Excel Audit: Youjun Li (`李友军`)

- **Leaderboard Entry**: Rank 137 (`overall_rank 139` in CSV)
- **PI Name**: Youjun Li (`李友军`)
- **Primary Institution**: College of Life Sciences / Medical Research Institute / Zhongnan Hospital, Wuhan University
- **ORCID**: `0000-0003-0133-1277` | **OpenAlex**: `A5079847742`
- **Seed DOIs**: `10.1002/advs.202403629` (*Advanced Science* 2024, `PMC11578309`, `PMID:39325640`) & `10.1038/s41467-024-50138-x` (*Nature Communications* 2024, `PMC11239938`, `PMID:38992029`)
- **Audit Scope**: Full-career disambiguation (ORCID + PubMed EFetch XML + EuropePMC), official PubMed/Crossref retraction & correction notices, and 100% legal OA Source Data Excel OOXML forensics via AWS S3 `pmc-oa-opendata`.
- **Privacy Note**: No raw email addresses, no server filesystem paths, and no non-author Excel `docProps/core.xml` usernames are included in this report.

---

## 1. Career Disambiguation & Homonym Firewall

- **Candidate PMIDs harvested**: `165` unique PMIDs (union of `"Li, Youjun"[Author] OR "Li, You-Jun"[Author]`, `0000-0003-0133-1277[ORCID]`, WHU CLS/MRI/Zhongnan `"Li YJ"` probe, and EuropePMC ORCID hits).
- **Purged homonyms / non-target**: **`122`** records strictly purged:
  - Xi'an Jiaotong / Xi'an: `36`
  - Henan / Luoyang: `24`
  - Jilin University: `17`
  - Central South University: `10`
  - HUST Tongji Hospital (`YJ Li` anesthesiology/spinal cord): `5`
  - Case Western Reserve University (Cleveland): `3`
  - Peking University: `1`
  - Other unrelated affiliations (including WHU civil engineering `PMID:41765971` Nanning red clay): `26`
- **Verified Primary Corpus**: **`42` primary articles** (`2005–2026`), plus `1` verified official Erratum record (`PMID:40220289`) segregated into `official_notices.csv`.
  - *Note*: `1` additional 2008 Pittsburgh article (`PMID:17873907`, *Oncogene*, `10.1038/sj.onc.1210794`, author listed only as initials `Y Li` with `E V Prochownik`, Children's Hospital of Pittsburgh) is documented separately outside the exact-name count (`42`).
- **ORCID-confirmed Career Eras** (matching `42` primary articles):
  - **Wuhan University** (College of Life Sciences / Medical Research Institute / Zhongnan Hospital, **2010–present**): **`34` papers**
  - **University of Pittsburgh / UPMC** (**2002–2010**): **`8` papers**
- **Authorship Role Split** (`42` primary papers):
  - `corresponding_last`: **`30`**
  - `first`: **`7`**
  - `middle`: **`5`**
- **PMCID Coverage**: **`26/42`** verified primary papers carry valid PMCIDs.

---

## 2. Official Journal Notices (PubMed `CommentsCorrections` + Crossref API)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Published Errata / Corrections**: **`2`**
  1. **`PMID:17360671`** (`10.1073/pnas.0610163104`, *PNAS* 2007, Pittsburgh era, 1st author) — Correction **`10.1073/pnas.0702407104`** (*PNAS* 2007 Apr 10; 104(15):6491).
  2. **`PMID:39522165`** (`10.1016/j.celrep.2024.114962`, *Cell Reports* 2024, WHU era, last/corresponding author) — Erratum **`PMID:40220289`** / **`10.1016/j.celrep.2025.115586`** (*Cell Reports* 2025 Apr 22; 44(4):115586).
- *API Note*: `3` DOIs (`10.4161/cc.6.9.4161`, `10.1002/hep.31249`, `10.1186/s13045-022-01340-1`) returned Crossref HTTP 429 on both initial and retry passes; all 3 remain verified clean in PubMed `CommentsCorrections`.

---

## 3. Legal OA Source Data Excel OOXML Forensics (`20/20` ZIP-Verified Workbooks)

All `26` PMCIDs were probed against AWS S3 `pmc-oa-opendata` (and Springer CDN fallback for `10.1038/` DOIs when S3 returned 0 files). **`4` papers** yielded **`20` `.xlsx` workbooks** (`0` archives, `0` skipped HTTP errors, **`20/20` passed full `zipfile.testzip()` integrity verification**).

### Summary Denominator Table

| Paper Type | Papers Audited | Workbooks Scanned | Verdict |
|---|---:|---:|---|
| **Seed Papers** (`PMC11578309`, `PMC11239938`) | `2` | `11` | **`2/2` `L1` Priority Investigation** (both reproduced + **1 NEW unrecorded `L1` panel** in `PMC11578309`!) |
| **Net-New Papers** (`PMC9905075`, `PMC10353994`) | `2` | `9` | **`2/2` `CLEAN`** (`0` net-new `L1`, `0` net-new `L2`) |
| **Total** | **`4`** | **`20`** | `2` Seed L1 / `2` Net-New Clean |

### A. Seed 1: `10.1002/advs.202403629` (*Advanced Science* 2024, `PMC11578309`, last/corresponding `7/7`) — **L1 (Reproduced + NEW `Figure 5N` L1)**

1. **REPRODUCED — `ADVS-11-2403629-s003.xlsx :: Extended Data Figure 1A`** (`workbook_total_formulas = 162`, `target_range_formulas = 0`):
   - `R2:R103` vs `R277:R378`, columns `I:AQ` (35 genes including `MRPL51`, `ATP6V1F`, `NAA38`, `PSMB6`, `NOP10`): **`102/102` consecutive rows (`3,570/3,570` numeric cells)** match verbatim across **`102/102` DIFFERENT TCGA HCC patient IDs** (e.g., `R2 'TCGA-DD-A1EA' I=31.0267` vs `R277 'TCGA-CC-A7IK' I=31.0267`; `R103 'TCGA-G3-A3CG' AQ=9.6914` vs `R378 'TCGA-5R-AA1D' AQ=9.6914`).
2. **REPRODUCED — `ADVS-11-2403629-s004.xlsx :: Figure 4G`** (`workbook_total_formulas = 401`, `target_sheet_formulas = 0`, `target_range_formulas = 0`):
   - Across `234` numeric Ct rows (`78` triplets), **`13/78` vertical Ct triplets** are exact arithmetic midpoints (e.g., `KAT2A PBS`: `[26.09, 26.20, 26.145]`; `KAT2B PBS`: `[20.32, 20.54, 20.43]`), and `KAT3A PBS` (`[26.09, 26.20, 26.14]`) duplicates `KAT2A PBS`.
3. **NEW UNRECORDED L1 FINDING — `ADVS-11-2403629-s004.xlsx :: Figure 5N`** (`workbook_total_formulas = 401`, `target_sheet_formulas = 0`, `target_range_formulas = 0`):
   - Across **all `3` post-injection timepoints** `R5` (`26.960411 min`), `R6` (`35.419687 min`), and `R7` (`43.874253 min`), **all `4/4` replicates (`12/12` cells)** in `N-Actyl-GABA 20μM` (`F5:I7`) equal `PBS` (`B5:E7`) **plus exact `+10.000000` to all 6 decimal places**:
     - `R5 (26.960411)`: `PBS = [98.39289, 84.703322, 84.864783, 37.362444]` → `20μM = [108.39289, 94.703322, 94.864783, 47.362444]` (`diff = [10.0, 10.0, 10.0, 10.0]`)
     - `R6 (35.419687)`: `PBS = [100.125524, 83.087219, 80.275886, 35.963468]` → `20μM = [110.125524, 93.087219, 90.275886, 45.963468]` (`diff = [10.0, 10.0, 10.0, 10.0]`)
     - `R7 (43.874253)`: `PBS = [100.35726, 82.327712, 78.781536, 35.051717]` → `20μM = [110.35726, 92.327712, 88.781536, 45.051717]` (`diff = [10.0, 10.0, 10.0, 10.0]`)
   - In the same sheet, columns `O` (`N-Actyl-GABA 20μM`) and `P` (`N-Actyl-GABA 50μM`), labeled `Pvalue` at `R14`, are **identical to 15 decimal places at `9/12` timepoints** (`R2:R7`, `R11:R13`).

### B. Seed 2: `10.1038/s41467-024-50138-x` (*Nature Communications* 2024, `PMC11239938`, last/corresponding `6/6`) — **L1 (Reproduced & Expanded)**

- **REPRODUCED & EXPANDED — `41467_2024_50138_MOESM11_ESM.xlsx :: Supplemental Fig.3`** (`workbook_total_formulas = 349`, `target_sheet_formulas = 0`, `target_range_formulas = 0`):
  - Under `Supplemental Fig.3h`, column block `X/Y/Z` (`shDUSP18-2`):
    - **Upper 6-decimal block (`R2:R11`, `10/10` rows**: `ACAT2`, `SREBP2`, `SQLE`, `HMGCS1`, `IDI1`, `MVK`, `HMGCR`, `DHCR7`, `MVD`, `FDFT1`): **`10/10` rows** have `Z = (X + Y) / 2` to 6 decimals (`6` exact `0.00e+00`, `4` half-ULP `5.00e-07` rounding).
    - **Lower 2-decimal block (`R14:R22`, `9` rows)**: `5/9` exact (`R14 ACAT2: 0.56/0.50/0.53`, `R15 SREBP2: 0.59/0.49/0.54`, `R16 SQLE: 0.51/0.45/0.48`, `R19 MVK: 0.76/0.80/0.78`, `R21 DHCR7: 0.63/0.53/0.58`) and remaining `4/9` match 2-decimal rounding of `(X+Y)/2` (`HMGCS1: 0.455→0.46`, `IDI1: 0.505→0.50`, `HMGCR: 0.625→0.63`, `MVD: 0.765→0.76`).
- All 6 other workbooks (`MOESM4–MOESM9`) are **CLEAN** after ruling out standard MAGeCK column equivalence (`MOESM5`), scale-threshold `1e-07` sterol midpoint FP (`MOESM8`), and `dCT = CT - const` affine relation (`MOESM11::Fig.2`).

### C. Net-New Audited Papers (`2/2` CLEAN)

1. **`PMC9905075`** (`10.1038/s41419-023-05625-2`, *Cell Death & Disease* 2023, last/corresponding `17/17`): **`8/8` workbooks CLEAN** (`MOESM2–MOESM9`; 1 automated exact-clone hit in `MOESM3::Sheet1` `Benjamini` vs `FDR` confirmed benign DAVID GOTERM equivalence).
2. **`PMC10353994`** (`10.1038/s41467-023-40087-2`, *Nature Communications* 2023, middle author `10/12`): **`1/1` workbook (`MOESM4`, 30.1 MB) CLEAN** (`19/20` clone alerts are shared MST serial-dilution x-axis concentrations; `1/20` is an adjacent duplicate `Err-Values` column `H:I` in `Supplementary Figure 2`, non-substantive formatting duplication).

---

## 4. Calibrated Assessment

This audit establishes **reproducible quantitative anomalies** requiring priority institutional/editorial review for both 2024 seed papers (`10.1002/advs.202403629` and `10.1038/s41467-024-50138-x`), including a **newly discovered `12/12`-cell exact `+10.000000` offset** in `ADVS-11-2403629-s004.xlsx :: Figure 5N` and an expanded `19`-row midpoint pattern in `MOESM11 :: Supplemental Fig.3h`, while confirming **`0` retractions**, **`0` expressions of concern**, **`2` published errata/corrections**, and **`2/2` net-new OA Source Data papers (`9/9` workbooks) CLEAN**. Note that forensic spreadsheet analysis alone cannot determine individual intent or attribution without raw instrument files and lab notebooks.
