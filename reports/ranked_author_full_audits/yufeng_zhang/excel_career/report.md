# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit

**Target Author**: **Yufeng Zhang (张玉峰)**  
**Institution**: School & Hospital of Stomatology, Wuhan University (`ROR: 033vjfk17`)  
**ORCID**: `0000-0001-8702-5291`  
**OpenAlex IDs (ORCID-matched)**: `A5080798239`, `A5100459676` (heavily conflated), `A5121073998`, `A5130817637`, `A5137660780`  
**Cohort**: Rank #21 (Batch 5) — `author_ranking_batches_of_5.csv` row #22 (4 confirmed L1 seeds)  

---

## 1. Executive Summary

| Metric | Value |
|---|---:|
| Raw candidate records (ORCID API + OpenAlex + PubMed) | **607** |
| Homonyms purged (strict multi-signal filter) | **266** |
| **True career corpus (`2006–2026`)** | **341** |
| Author role breakdown (`first` / `last` / `corr`) | **29** / **146** / **155** |
| Confirmed L1 seed papers retained | **4 / 4** (`100%`) |
| Crossref checked / resolved | **337** / **292** |
| PubMed checked | **303** |
| Official notice records (deduplicated) | **79** |
| **Official Retractions / EOC / Removals** | **0 / 0 / 0** |
| Original papers with published Corrections / Errata | **22** (+14 self-notice DOIs) |
| Legal OA targets probed | **152** |
| Legal OA Excel papers discovered / audited / unavailable | **3 / 3 / 0** (`100%`) |
| Total workbooks audited (`.xlsx` / `.xls` / sheets) | **2** / **1** / **76** |
| **New unretracted L1 Excel papers discovered** | **0** |
| **Clean non-seed unretracted Excel controls** | **1 / 1** (`100% CLEAN`) |
| **Clean non-Excel seed table controls** | **1 / 1** (`100% CLEAN`) |
| **Excel L1 seed re-verified verbatim (`BIFF8 .xls`)** | **1 / 1** (`10.1038/s41467-020-18267-1`) |

---

## 2. Strict Disambiguation Accounting (`607` → `341`)

OpenAlex profile `A5100459676` (`559` raw works) heavily conflates multiple namesakes named `Yufeng Zhang`, including **three separate homonyms at Wuhan University alone**:
- School of Information Management / Center of Studies of Information Resources (IEEE/LNCS/information science papers)
- Zhongnan Hospital of Wuhan University, Department of Spine Surgery & Musculoskeletal Tumor (carrying conflicting ORCID `0000-0003-3610-5229`)
- Zhongnan Hospital Department of Infectious Diseases & College of Life Sciences / State Key Lab of Virology

**Kept breakdown (`n = 341`, 2006–2026)**:
- `WHU_STOM_AFF`: **204**
- `PM_EXACT_ORCID`: **102**
- `OA_EXACT_ORCID_DOMAIN`: **25**
- `CONFIRMED_SEED`: **4**
- `ORCID_PUBLIC_API`: **4**
- `STOM_AFF_NO_COMPETING_UNIV`: **2**

**Purged breakdown (`n = 266`)**:
- `PURGED_NON_WHU_HOMONYM`: **223**
- `PURGED_NON_STOM_WHU_OR_EXT_HOMONYM`: **21**
- `PURGED_HOMONYM_DOMAIN`: **8**
- `PURGED_OA_NO_STOM_DOMAIN`: **6**
- `PURGED_NON_STOM_AFF_HOMONYM`: **4**
- `PURGED_CONFLICTING_ORCID`: **3** (`0000-0003-3610-5229`)
- `PURGED_NAME_MISMATCH`: **1**

### Confirmed L1 Seeds (4 / 4 Found)
1. `10.1038/s41467-020-18267-1` (*Nat Commun* 2020, PMID `32901012`, PMCID `PMC7479592`) — **Source Data Excel** (last + corr, 9/9) — **Re-verified verbatim below**
2. `10.1038/s41368-023-00225-4` (*Int J Oral Sci* 2023, PMID `37198150`, PMCID `PMC10192316`) — Primer/shRNA BLAST (R1) (last + corr, 9/9; no OA Excel)
3. `10.1038/s41368-023-00270-z` (*Int J Oral Sci* 2024, PMID `38418808`, PMCID `PMC10902347`) — Primer/shRNA BLAST (R1) (last + corr, 14/14; no OA Excel)
4. `10.1038/s41368-026-00443-6` (*Int J Oral Sci* 2026, PMID `42156740`, PMCID `PMC13187029`) — Primer/shRNA BLAST (R1) (last + corr, 10/10; supplementary `.xlsx` is a non-numeric proteomics protein ID table)

---

## 3. Official Notice Census (Crossref + PubMed)

- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Publisher Removals**: **0**
- **Original career papers with published Corrections / Errata / Corrigenda**: **22** (plus **14** standalone correction-notice DOIs segregated to avoid double-counting; **79** total notice rows in `official_notices.csv`).

---

## 4. Legal OA Source Data Excel Audit (`3 / 3` Audited, `76` Sheets)

### 4.1 Re-verified L1 Seed — `10.1038/s41467-020-18267-1` (*Nature Communications* 2020)
- **Title**: *Graphdiyne-modified TiO2 nanofibers with osteoinductive and enhanced photocatalytic antibacterial activities to prevent implant infection*
- **Role**: Last & corresponding author (position 9/9)
- **File**: `41467_2020_18267_MOESM3_ESM.xls` (legacy BIFF8 `.xls`, **41 sheets**, parsed via `xlrd 2.0.2`; LibreOffice unavailable on server so no OOXML `<f>` AST conversion)
- **Status**: **UNRETRACTED**; no correction/erratum recorded.
- **Primary Verbatim Finding — Sheet `ATP-Supplementary Fig. 9b` (`B2:M4`, 36/36 numeric cells)**:
  All four independent treatment groups (`PBS`, `TiO2/GDY`, `PBS+UV`, `TiO2/GDY+UV`) across three timepoints (`0min`, `30min`, `60min`) and three replicates (`n = 3`) are **decimal-tail-locked to identical 6–7 decimal mantissas**, differing strictly by exact multiples of `0.005` or `0.010` (with one `-0.004` offset at `M2`):
  - **`PBS` (`B2:D4`, 9/9 cells share `...35404` / `...35405`)**: `B2=0.1435405`, `C2=0.1635405`, `D2=0.1585404`, `B3=0.2085405`, `C3=0.2135404`, `D3=0.2135404`, `B4=0.2135404`, `C4=0.2635404`, `D4=0.2535405`
  - **`TiO2/GDY` (`E2:G4`, 9/9 cells share `...29764` / `...29765`)**: `E2=0.1429764`, `F2=0.1679765`, `G2=0.1579764`, `E3=0.2129765`, `F3=0.2229764`, `G3=0.2129765`, `E4=0.2179765`, `F4=0.2529764`, `G4=0.2379764`
  - **`PBS+UV` (`H2:J4`, 9/9 cells share `...70809`)**: `H2=0.0970809`, `I2=0.1170809`, `J2=0.1070809`, `H3=0.1670809`, `I3=0.1770809`, `J3=0.1570809`, `H4=0.1670809`, `I4=0.207081`, `J4=0.1870809`
  - **`TiO2/GDY+UV` (`K2:M4`, 9/9 cells share `...97645`)**: `K2=0.04797645`, `L2=0.04797645`, `M2=0.04397645`, `K3=0.07297645`, `L3=0.07797645`, `M3=0.08297645`, `K4=0.07797645`, `L4=0.09797645`, `M4=0.08297645`
  - Note: `TiO2/GDY` and `TiO2/GDY+UV` also share the identical last 5 decimal digits (`...97645`).
- **Secondary Finding — Sheet `Dex-Figure. 4d` (`H5:J5`, `A5=10.0`, `TG1.5`)**: Exact midpoint `J5 = 0.808855` matches `(H5 + I5)/2 = (0.7292956 + 0.888415)/2 = 0.8088553` to 6 decimal places.
- **Benign controls cleared inside the same workbook**:
  - `d1/d3/d5-cck8-Supplementary Fig. 5` (`B2:D4`): shared untreated control repeated across dose rows (`10`, `20`, `30`).
  - `ESR-*-Figure. 1f` column A: identical magnetic-field x-axis coordinates across scans.

### 4.2 Clean Non-Seed Source Data Control — `10.1038/s41467-019-10761-5` (*Nature Communications* 2019)
- **Title**: *Bioinspired extracellular vesicles embedded with black phosphorus for molecular recognition-guided biomineralization*
- **Role**: Corresponding author (position 9/10)
- **File**: `41467_2019_10761_MOESM3_ESM.xlsx` (**34 sheets**, `workbook_total_formulas = 0`, `comments = 0`)
- **Automated alerts cleared (0% FP)**:
  1. `Figure 2f` (`xl/worksheets/sheet5.xml`, `D3_CONSTANT_RATIO_NO_FORMULA`, ratio `0.99676`): Columns `A` (`"Line 1"`), `C` (`"Line 2"`), `E` (`"Line 3"`) are evenly spaced spatial x-axis coordinates of line-profile scans with slightly different total scan lengths (`6.754` vs `6.732` step). **Benign.**
  2. `Figure S6` (`xl/worksheets/sheet20.xml`, `D1_EXACT_FLOAT_CLONE`, `4/1,201` rows): Columns `C` (`"20 ppm"`) and `D` (`"40 ppm"`) are UV-Vis spectra where `4/1,201` tail points coincide at 3-decimal rounding (`0.156, 0.126, 0.106, 0.074`). **Benign.**
- **Verdict**: **CLEAN (`1/1` non-seed unretracted Excel controls clean).**

### 4.3 Non-Numeric Supplementary Table — `10.1038/s41368-026-00443-6` (*IJOS* 2026)
- **File**: `41368_2026_443_MOESM2_ESM.xlsx` (**1 sheet**, `795` rows, `0` numeric cells, `0` formulas)
- **Contents**: MaxQuant proteomics protein identification table (`Protein IDs`, `Majority protein IDs`, `Protein names`, `Gene names`, `Fasta headers`, `Number of proteins`, `Peptides`, `Razor + unique peptides`).
- **Verdict**: **CLEAN** on Excel (note: remains a seed under `Primer/shRNA BLAST (R1)`).

### 4.4 Non-Excel ZIP Archive Excluded
- `10.1186/s12903-020-01299-w` (*BMC Oral Health* 2020): `12903_2020_1299_MOESM1_ESM.zip` contains **only 3 TIFF supplementary figures** (`new supp. Fig.1R3.tif`–`3R3.tif`) and zero Excel files.

---

## 5. Deliverables & Hygiene Note

All deliverables are stored in `excel_career/` with **zero owner PII, zero SSH host/port details, zero server home paths, and zero PDFs**:
- `career_ledger.csv` (341 rows)
- `official_notices.csv` (79 rows)
- `excel_verdicts.json`
- `summary.json`
- `report.md`

*Calibrated forensic note*: Quantitative anomalies reported above identify reproducible numerical patterns requiring independent examination of original raw instrument files and laboratory records; they do not by themselves establish intent.
