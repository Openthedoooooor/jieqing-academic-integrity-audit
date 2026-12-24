# Modality 1 Forensic Report — Rank 59: Jinsong Liu (刘劲松)

- **Institution (Anchored)**: Guangzhou Institutes of Biomedicine and Health (GIBH), Chinese Academy of Sciences (2005–present); prior Amgen (2004–2005), Tularik Inc (2000–2004); USTC affiliations
- **ORCID**: `0000-0003-2317-0558`
- **OpenAlex**: `A5100611766` (**heavily polluted** with 311 works mixing GIBH/CAS/USTC/Amgen with MD Anderson, Chongqing, Jiangsu, Wenzhou, Nanjing Univ TCM, Jilin, etc. — **NOT** used blindly)
- **Known Seeds**: `10.1038/s41467-024-55481-7` (middle), `10.1038/s42003-024-06820-3` (middle), `10.1038/s42003-025-07854-x` (last/corresponding)

## 1. Career Disambiguation & Homonym Purge
| Metric | Count |
|---|---:|
| Verified clean career papers (`career_ledger.csv`) | **80** |
| — `last_or_corresponding` | **20** |
| — `middle` | **60** |
| — `first` | **0** |
| MD Anderson / HUST / Union Hospital homonyms explicitly excluded (EuropePMC) | **235** |
| Unanchored pre-2015 / preprint candidates excluded from strict denominator | **17** |
| Seeds verified in clean ledger | **3 / 3** |
| Homonym contamination in clean ledger | **0%** |

## 2. Official Notices Audit (Full Career — Crossref + PubMed CCS)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Author Corrections / Corrigenda / Errata**: **6 unique papers** (1 `last_or_corresponding`, 5 `middle`; 14 notice edges in `official_notices.csv`):
  1. `10.1073/pnas.2206737119` (PNAS 2022, `last_or_corresponding`) → Correction `10.1073/pnas.2302616120` (2023)
  2. `10.1016/j.canlet.2024.216929` (Cancer Letters 2024, `middle`) → Corrigendum `10.1016/j.canlet.2026.218793` (2026)
  3. `10.1038/s41594-021-00671-w` (Nat Struct Mol Biol 2021, `middle`) → Author Correction `10.1038/s41594-021-00705-3` (2021)
  4. `10.1016/j.antiviral.2023.105607` (Antiviral Research 2023, `middle`) → Corrigendum `10.1016/j.antiviral.2024.106025` (2024)
  5. `10.1002/cmdc.202100778` (ChemMedChem 2022, `middle`) → Corrigendum `10.1002/cmdc.202500625` (2025)
  6. `10.1002/hep.30200` (Hepatology 2019, `middle`) → Correction `10.1002/hep.31192` (2020)

## 3. Legal OA Source Data Excel OOXML Forensics
- **Papers checked**: **80**
- **Papers with downloadable Excel Source Data**: **10**
- **`.xlsx` workbooks audited (raw OOXML)**: **59** (+ **1** legacy `.xls`)
- **Total workbook `<f>` formulas inspected**: **4,091**
- **Author comments (`xl/comments*.xml`)**: **0**
- **Raw flags inspected and disposed (0% FP)**:
  - 4 raw constant-offset formulas → expanded to **60 live constant-offset formulas** in `10.1038/s42003-024-06820-3` (**VERIFIED**)
  - 16 raw duplicate numeric rows → **10 rows (144/144 multiset cells!)** in `10.1038/s42003-025-07854-x` (**VERIFIED**); 1 row in `s41564-024-01618-9` (`Fig.4e` discrete 1/6-log virus titres) and 5 rows in `s41392-025-02378-6` (`Table S14` rounded GO p-values/q=1.0) **EXCLUDED as benign**
  - 299 error cells → **184 `#DIV/0!`** (LC-MS BLQ), **112 `#N/A`** (missing lookup metadata), **3 `#REF!`** (`s41594-021-00671-w`, Ext Data Fig 2 `2e`, broken reference — benign)

### Verified Critical Findings (2 / 2 Seeds Confirmed, 0% FP)

1. **`10.1038/s42003-025-07854-x` (*Communications Biology*, 2025, `last_or_corresponding`) — Complete Replicate Block Duplication**
   - File: `Supplementary Data 1` (`10.1038_s42003-025-07854-x_0.xlsx`), sheet `figure 4B`.
   - Block 2 (*"Data for the results of the second replicate experiment"*, rows 22–33) and Block 3 (*"Data for the results of the third replicate"*, rows 39–50) share **144 / 144 (100.0%) identical numeric values as multisets** across all 12 constructs × 4 treatments × 3 technical replicates (**139/144 exact position matches**; **10/12 exact full-row matches**).
   - The only 5 positional differences are pure within-group permutations:
     - `R24` vs `R41` (`SRC1+FXR-RXRα`, `9cRA+GW4064`): `[68.04344, 70.65368, 68.50186]` vs `[68.50186, 68.04344, 70.65368]` (exact 3-cycle)
     - `R32` vs `R49` (`SRC1+FXR/MH12-RXRα/MH12`, `9cRA`): `[14.15263, 13.31848]` vs `[13.31848, 14.15263]` (exact 2-swap)

2. **`10.1038/s42003-024-06820-3` (*Communications Biology*, 2024, `middle`) — Hardcoded Constant-Offset Formula Fabrication (60 Formulas)**
   - File: `10.1038_s42003-024-06820-3_0.xlsx`, sheet `Fig5G` (FRAP bleach-recovery curves: `ROI.01`, `ROI.02`, `ROI.03`).
   - Pre-bleach rows `R4:R7`: `ROI.02` is shifted from `ROI.01` by exactly `-0.01`.
   - Post-bleach rows `R9:R38` (30 timepoints):
     - **`F9:F38` (`ROI.02`)** = `=C9+0.08` … `=C38+0.08` (**30 live formulas**)
     - **`I9:I38` (`ROI.03`)** = `=C9-0.09` … `=C38-0.09` (**30 live formulas**), producing **physically impossible negative normalized fluorescence** (`I9 = -0.081446`, `I10 = -0.016879`).

3. **`10.1038/s41467-024-55481-7` (*Nature Communications*, 2025, `middle`) — Clean in OOXML Audit**
   - 4 Source Data `.xlsx` files, 2,785 formulas, 0 suspicious formulas, 0 comments, 0 error cells, 0 duplicate numeric blocks.

*Note on harvest limits*: EuropePMC `supplementaryFiles` endpoint timed out on 26 requests; all 13 Nature Portfolio and 1 PLOS articles were fetched directly.
