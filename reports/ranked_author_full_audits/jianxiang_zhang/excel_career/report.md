# Rank 110 Modality 1 Audit: Jianxiang Zhang (`张建祥`)

**Affiliation**: Department of Pharmaceutics, College of Pharmacy, Third Military Medical University / Army Medical University (`陆军军医大学药学与检验医学系`, Chongqing; formerly University of Michigan, Peter X. Ma lab)
**ORCID**: `0000-0002-0984-2947` | **OpenAlex**: `A5100781833`
**Seeds (both verified in master L1 ledger)**:
- `10.1038/s41467-022-34878-2` (`PMC9684510`, PMID `36418325`, 2022, *Nature Communications*, last author)
- `10.1038/s41467-025-62248-1` (`PMC12297473`, PMID `40715133`, 2025, *Nature Communications*, last author)

---

## 1. Full-Career Disambiguation & Clean Denominators

Combined EuropePMC (`AUTHORID` + affiliation-restricted searches) and PubMed E-utilities XML (`ORCID[auid]` + `"Jianxiang Zhang"[Author]` full pull, `207` XML records fetched; OpenAlex works API returned HTTP `429` after author profile lookup).

| Metric | Count |
|---|---:|
| Total unique papers examined | **209** |
| **Verified Jianxiang Zhang records kept** | **141** (`139` primary articles/reviews + `2` published erratum records) |
| **Purged homonyms / unrelated** | **68** |
| Keep breakdown: `orcid_exact` | `98` |
| Keep breakdown: `aff_amu_tmmu` | `39` |
| Keep breakdown: `seed_doi` | `2` |
| Keep breakdown: `aff_umich_ma_lab` | `1` |
| Keep breakdown: `aff_zju_pharm` | `1` |
| Author roles (among 141 kept) | `last`: `68` \| `middle`: `54` \| `first`: `19` |
| Kept with DOI / PMCID | `140` / `56` |

**Purged homonym clusters (68 total)**: Zhengzhou University First Affiliated Hospital (general/breast surgery, oncology), Anhui Medical University First Affiliated Hospital (orthopaedics), Jiangsu/Yangzhou Key Lab of Plant Functional Genomics, Arkansas Children's Nutrition Center, Foshan University Business School, and High School Affiliated to Renmin University.

---

## 2. Official Notices Audit (PubMed XML + Crossref)

- **Crossref checked**: `133 / 140` kept DOIs (`7` errors/timeouts)
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Published Erratum / Correction pairs**: **`2`** (both middle-author papers; neither seed *Nat Commun* paper carries an official notice):
  1. `10.1016/j.apsb.2025.06.026` (PMID `41132850`, *Acta Pharm Sin B* 2025) → Erratum `10.1016/j.apsb.2025.10.043` (PMID `41584345`, 2026 Jan;16(1):660–663).
  2. `10.1186/s12951-020-00614-5` (PMID `32293461`, *J Nanobiotechnology* 2020) → Correction `10.1186/s12951-020-00689-0` (PMID `32977806`, 2020 Sep 25;18(1):137).

---

## 3. Legal OA Source Data Excel OOXML Forensics (AWS Open Data PMC S3)

- Direct `nature.com` / `static-content.springer.com` egress returned HTTP `502/503` from R2, and `pmc.ncbi.nlm.nih.gov/articles/instance/.../bin/` served an HTML download interstitial (not bypassed).
- Using the sanctioned **AWS Open Data PMC S3 bucket** (`pmc-oa-opendata.s3.amazonaws.com`), we audited **`53 / 56`** PMCID papers (`3` not in S3).
- **Only `2` of the 53 S3-indexed PMCID papers carry `.xlsx`/`.xls`/`.xlsm`/`.zip` files** — both are the known seed *Nature Communications* papers. `14` additional papers carry `.docx`/`.doc` ESM files (suitable for downstream primer/text inspection, not Excel OOXML).
- **Pending external Source Data check (no PMCID)**: `10.1038/s41551-025-01521-6` (*Nature Biomedical Engineering*, 2026, last author).

### Re-Verified Seed Workbooks (Calibrated Forensic Findings)

#### A. `10.1038/s41467-022-34878-2` (`PMC9684510`, 2022, *Nat Commun*, last author)
- **File**: `41467_2022_34878_MOESM7_ESM.xlsx` (`19,827,915 B`, `SHA256 fe0b3f67d51ab077`, `39` sheets, `0` comments)
- **Formulas separated**: `workbook_total_formulas = 2` (both on `Fig.2`); all flagged ascending-decimal cells are hardcoded (`<f> = None`).
- **Metadata**: `creator / lastModifiedBy = Microsoft Office User` (`2022-05-08` → `2022-10-25`).
- **Confirmed Investigation-Priority Anomaly (expanded across 5 sheets!)**: Extreme ascending 2-decimal endings (`.12/.23/.34/.45/.56/.67/.78/.89` vs exact `8.0%` uniform null):
  - `Fig.2`: **`49 / 161 = 30.43%`**, binomial `p = 1.23e-16` (`M7=172.45`, `I8=172.56`, `N9=175.78`, `M12=172.89`, `AW12=14.12`, `AV13=22.67`)
  - **`Supplementary Fig.35` (newly highlighted)**: **`34 / 79 = 43.04%`**, `p = 3.39e-17` (`E8=99.12`, `D9=100.78`, `F9=99.12`, `G9=98.23`)
  - **`Supplementary Fig.6` (newly highlighted)**: **`18 / 27 = 66.67%`**, `p = 4.16e-14` (`F3=20.45`, `G3=19.34`, `C4=21.45`, `D4=19.45`)
  - **`Supplementary Fig.25` (newly highlighted)**: **`33 / 93 = 35.48%`**, `p = 8.04e-14` (`C3=-42.34`, `F3=-41.45`, `G3=-47.23`, `F8=173.23`)
  - `Supplementary Fig.14`: **`18 / 60 = 30.00%`**, `p = 6.19e-7`
- **Benign Instrument-Axis Alerts Rejected (0% FP Gate)**:
  - `Supplementary Fig.2` `exact_col_clone` (`ppm` NMR x-axis), `affine_pair` (`ppm` vs `Wavenumber (cm-1)` linear grids), `midpoint_cluster` (spectral x-axis steps).
  - `Supplementary Fig.24` `fixed_delta_shift` (`-0.005 mT` EPR `Magnetic field (mT)` x-axis shift).

#### B. `10.1038/s41467-025-62248-1` (`PMC12297473`, 2025, *Nat Commun*, last author)
- **File**: `41467_2025_62248_MOESM4_ESM.xlsx` (`35,279,890 B`, `SHA256 c8207686c211c094`, `55` sheets, `0` comments)
- **Formulas separated**: `workbook_total_formulas = 12` (**all 12 in `Supplementary Table 1`**); all target data sheets have **`<f> = 0`**. (Corrects the shorthand `<f>=0` wording in the prior ledger summary.)
- **Metadata**: `creator = Microsoft Office User`, `lastModifiedBy = Administrator` (`2025-03-28` → `2025-05-14`).
- **Confirmed Investigation-Priority Anomaly**:
  - Non-zero 4-digit tail **`'9283'`**: **`32 / 10,845`** non-formula 5-decimal cells (expected `1.0845`, **`29.5×` enrichment**, binomial `p = 1.71e-35`).
  - Cross-sheet verbatim 5-decimal repeats:
    - `1.09283` (`8` occurrences across `5` sheets: `Supp Fig. 5`, `Supp Fig. 8`, `Supp Fig. 11`, etc.)
    - `0.49283` (`6` occurrences across `5` sheets: `Supp Fig. 7`, `Supp Fig. 9`, `Supp Fig. 14`, `Supp Fig. 16`, `Supp Fig. 30`)
    - `1.12938` (`5` occurrences across `5` sheets: `Supp Fig. 6`, `Supp Fig. 11`, `Supp Fig. 14`, `Supp Fig. 28`, `Supp Fig. 29`)
    - `0.60918` (`4` occurrences across `4` sheets: `Supp Fig. 7`, `Supp Fig. 11`, `Supp Fig. 16`, `Fig. 4`)
- **Benign Rounding Tails Excluded**: Trailing-zero 4-digit tails (`0900`, `2300`, `8700`, `9400`) were excluded conservatively.

### Net-New Excel Result
- **Net-new `.xlsx`/`.xls`/`.zip` workbooks in S3**: `0` (`0` new Excel hits, `0` clean new workbooks).

---

## 4. Calibrated Forensic Note
All numerical anomalies above establish **reproducible quantitative anomalies and Priority Investigation status** from raw published OOXML artifacts without claiming intent. Raw instrument files, lab notebooks, and author responses are required for any definitive attribution.
