# Modality 1 Full-Career Integrity Audit 鈥?Rank 148 (`overall_rank 150`): Ceng Luo (`缃楀眰`)

## 1. Identity & Disambiguation Summary
- **Canonical Name**: Ceng Luo (`缃楀眰`)
- **ORCID**: `0000-0003-3742-7713` | **OpenAlex**: `A5020886964` (`works_count = 80`)
- **Primary Affiliation**: Department of Neurobiology, School of Basic Medicine, Air Force Medical University (formerly Fourth Military Medical University, AFMU/FMMU), Xi'an, China
- **Career Trajectory (ORCID-Verified)**:
  - `1992鈥?996`: Shaanxi Normal University, Dept of Biology
  - `1996鈥?002`: FMMU, Dept of Human Anatomy (`1996鈥?999`) & Dept of Neurobiology (`1999鈥?002`)
  - `2000鈥?001`: Saga University, Dept of Physiology (Japan)
  - `2005鈥?008`: University of Heidelberg, Institute of Pharmacology (Germany)
  - `2002鈥損resent`: AFMU/FMMU, Dept of Neurobiology & Collaborative Innovation Center for Brain Science

### Homonym Firewall Counts
- **Records Harvested (Before Firewall)**: `124` (union of PubMed, EuropePMC, OpenAlex, ORCID)
- **Clean Verified Corpus (After Firewall)**: **`63`** papers (`1998-2026`; `39` with PMCID)
- **Purged Homonyms / Non-Matches**: `61`
- **Era Breakdown (Clean)**: `AFMU_FMMU_China`: `52`, `Heidelberg_Germany`: `4`, `AFMU_and_Heidelberg_Joint`: `2`, `Saga_Japan`: `2`, `Other_China_or_Unspecified`: `3`
- **Authorship Roles (Clean)**: `middle`: `39`, `corresponding_last`: `19`, `first`: `5`
- **Shared-Lab Co-Author Overlaps (Clean)**:
  - Rou-Gang Xie: `37`
  - Sheng-Xi Wu: `31`
  - Rohini Kuner: `8`
  - Jun Chen: `3`
  - Megumu Yoshimura / Hidemasa Furue: `2` / `2`

## 2. Official Notices (PubMed XML + Live Crossref `updated-by`)
- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Errata / Corrigenda**: **`1`**
  - `PMID 37523099` (`10.1007/s12264-023-01083-0`, *Neurosci Bull* 2023, Ceng Luo = `middle`) 鈫?Erratum `PMID 37639184` (`10.1007/s12264-023-01105-x`)

## 3. Source Data Excel OOXML Forensics (`6` Unique Verified Binary Workbooks / `5` Papers)

### A. Priority Investigation 鈥?Seed Papers (Both 100% Verbatim Reproduced + Net-New Findings)

1. **`10.1038/s12276-026-01857-2` (`PMID 42834110` / `PMC13737150`, *Exp Mol Med* 2026, role = `middle`)**
   - File: `12276_2026_1857_MOESM2_ESM.xlsx` (`15` sheets, **`workbook_total_formulas = 1,011`**, `SFig 6` sheet formulas = `24` [Mean/SEM rows only], **`target_range_formulas = 0`**).
   - **Seed Verified (`SFig 6` Mito area, perimeter, circularity)**:
     - `b. Mito area (渭m虏)`: `Sham` `C9:C13` == `SCI+rTMS` `E19:E23` (`[0.131, 0.107, 0.128, 0.228, 0.137]`); `SCI` `D29:D33` == `SCI+rTMS` `E9:E13` (`[0.039, 0.111, 0.022, 0.087, 0.083]`).
     - `c. Mito perimeter (渭m)`: `Sham` `H11:H15` == `SCI+rTMS` `J19:J23` (`[1.307, 1.198, 1.288, 1.915, 1.338]`); `SCI` `I29:I33` == `SCI+rTMS` `J9:J13` (`[0.734, 1.211, 0.552, 1.071, 1.041]`).
     - `e. Mito circularity`: `Sham` `R11:R15` == `SCI+rTMS` `T19:T23` (`[0.963, 0.933, 0.969, 0.782, 0.963]`).
   - **Net-New Intra-Workbook Anomaly (`Fig 7` vs `SFig 8` 鈥?Opposite Treatments!)**:
     - `Fig 7!AC9:AC26` (`d. Mito area`, **`SCI+OE`**) === `SFig 8!AB9:AB26` (`d. Mito area`, **`SCI+vehicle`**): **`18` consecutive exact values** (`f=0` in both), plus `3` more contiguous blocks (`AC40:AC49` == `AB42:AB51` [len=10], `AC52:AC62` == `AB53:AB63` [len=11], `AC64:AC73` == `AB64:AB73` [len=10]), totaling **`49+` matched values** between Drp1 overexpression and vehicle control.
   - **Qualified Secondary Finding (`SFig 8` vs `sFig 9` 鈥?Hindlimb Label Swap)**:
     - `SFig 8!J72:J79` (`LH`, `SCI+vehicle`) == `sFig 9!AY17:AY24` (`RH`, `SCI`) and `SFig 8!O72:O79` (`RH`, `SCI+vehicle`) == `sFig 9!AT17:AT24` (`LH`, `SCI`). Control reuse may be legitimate, but `LH`/`RH` labels are transposed.

2. **`10.1038/s41467-022-28429-y` (`PMID 35132099` / `PMC8821657`, *Nat Commun* 2022, role = `corresponding_last`)**
   - File: `NCOMMS-20-19861C Source Data.xlsx` (inside `41467_2022_28429_MOESM4_ESM.zip`, `19` sheets, **`workbook_total_formulas = 0`**, **`target_range_formulas = 0`**).
   - **Seed Verified (`Figure 5d` vs `Figure 5j`, `22/22` values & labels)**:
     - `NR1fl/fl-1st` (`R9` vs `R39`): `[-26, -55.8, -37, -48, -57]` (`5/5`)
     - `NR1fl/fl-2nd` (`R10` vs `R40`): `[-42, -84, -62, -57, -69]` (`5/5`)
     - `SNS-NR1-/--1st` (`R11` vs `R41`): `[-23, -18.6, -18.1, -25.5, -23.7, -18.7]` (`6/6` exact prefix; `R41` adds `-20.3`)
     - `SNS-NR1-/--2nd` (`R12` vs `R42`): `[-30.8, -26.9, -24.4, -31.6, -30.9, -25.6]` (`6/6` exact prefix; `R42` adds `-25.4`)
   - **Qualified Secondary Finding (`Figure 6s`)**: `NR1fl/fl` control vectors (`R9/R10`) also appear in `Figure 6!R49/R51` 鈥?possible shared control baseline requiring figure-level confirmation.

### B. Net-New OA Workbooks 鈥?Clean Denominator (`3/3` Papers, `4/4` Workbooks CLEAN)
- `42159924` (`PMC13335541`, *Adv Sci* 2026, `middle`): `ADVS-9999-e22185-s006.xlsx` (**CLEAN**; MaxQuant `Protein Groups` `Peptides >= Razor >= Unique` holds for `830/830 = 100.0%` rows) & `ADVS-9999-e22185-s016.xlsx` (**CLEAN**).
- `40591414` (`PMC12404743`, *J Clin Invest* 2025, `middle`): `jci-135-190539-s170.xlsx` (**CLEAN**).
- `39340833` (`PMC11600220`, *Adv Sci* 2024, `corresponding_last`): `Supplementary Table 2-1-R-final.xlsx` (**CLEAN**).

## 4. Access Limitations & Hygiene
- Springer CDN returned `HTTP 503` for `12276_2026_1857_MOESM2_ESM.xlsx` (recovered legally via AWS S3 `pmc-oa-opendata`).
- NCBI `oa.fcgi` returned `HTTP 404`; remaining timed-out S3 downloads (`PMC13335541` `s002/s004/s010`, `PMC12404743` `s171`, `PMC11600220` `s002.zip`, `PMC10245038` `s001.zip`) were skipped transparently under `timeout<=20s`.
- Zero emails, zero server home paths, zero Windows paths, and zero raw non-author usernames are present in any deliverable.
