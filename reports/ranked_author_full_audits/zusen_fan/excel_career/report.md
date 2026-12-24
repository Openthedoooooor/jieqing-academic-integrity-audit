# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel OOXML Audit: **Zusen Fan (范祖森)**

## 1. Author Disambiguation & Career Corpus
- **Name**: Zusen Fan (范祖森) — Institute of Biophysics, Chinese Academy of Sciences / University of Chinese Academy of Sciences (former Harvard CBR Institute postdoc, Judy Lieberman lab).
- **ORCID**: `0000-0002-7866-8217`
- **Primary OpenAlex Author ID**: `https://openalex.org/A5090352464` (130 raw works)
- **Secondary Split Profile**: `https://openalex.org/A5113821551` (2 non-article entries: 1 blank 2016 entry, 1 ScienceDB 2026 dataset)
- **Raw Candidates Screened**: `185` (130 OA main + 2 OA split + 53 additional PubMed candidates)
- **Recovered from PubMed (missed by OpenAlex)**: `2` classic *Cell Death & Differentiation* granzyme papers:
  - `PMID 19644510` (2009, `10.1038/cdd.2009.101`, *Granzyme F induces a novel death pathway...*, `L Shi, L Wu, S Wang, Z Fan`)
  - `PMID 21979465` (2012, `10.1038/cdd.2011.130`, *FADD cleavage by NK cell granzyme M...*, `S Wang, P Xia, L Shi, Z Fan`)
- **Purged Homonyms & Non-Articles**: `54` (51 extra PubMed homonyms/notices + 1 plant-biology homonym inside `A5090352464` [`Sinorhizobium meliloti` salt tolerance, 2001] + 2 ScienceDB dataset depositions)
- **Notice Records Separated from Career Count**: `4`
- **True Career Corpus (`true_career_corpus_n`)**: **`125`** papers (articles + reviews + letters + conference abstract)
- **Author Role Breakdown**: **9 first**, **91 last**, **25 middle**, **90 corresponding**

## 2. Official Notices Census (100% PubMed + Crossref)
- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Confirmed Errata / Corrections**: **4** (see `official_notices.csv`):
  1. `10.1016/s0092-8674(03)00808-0` (*Cell* 2003-10-17, erratum to `10.1016/s0092-8674(03)00150-8` / `PMID 12628186`, Harvard CBR postdoc paper)
  2. `10.1038/ni0416-469e` (*Nat Immunol* 2016-02-29, minor Figure 1 legend-title typo on `10.1038/ni.3356` / `PMID 26829768`)
  3. `10.1038/s41422-020-0352-3` (*Cell Res* 2020-07, author-information correction on `10.1038/s41422-020-0312-y` / `PMID 32367039`)
  4. `10.1038/s41422-022-00734-7` (*Cell Res* 2022-11-04, **Author Correction** on `10.1038/s41422-022-00645-7` / `PMID 35379903`: original Fig. 1c `lacZ/SPF` and Fig. 1e `SPF` Day 0/Day 5 colon panels inconsistent with raw data; Source Data `MOESM9–11` audited CLEAN)
- **PubMed Mislink Caught & Excluded (0% FP)**: PubMed linked `10.1038/s41422-020-0339-0` (`PMID 32451456`) to `PMID 32367039`, but Nature.com confirms it actually corrects an unrelated paper (`10.1038/s41422-020-0317-6`).

## 3. Full-Career Legal OA Source Data Excel OOXML Audit
- **Files Downloaded (R1)**: `55 / 55` (`.xlsx`/`.xls`/`.zip` across 16 papers; EMBO & CDD ZIPs contained non-Excel raw blot/image source files)
- **Excel Workbooks Audited**: **`45`** (`42` OOXML `.xlsx` parsed via raw `xl/worksheets/*.xml`, `3` legacy non-OOXML `.xls` unparsed) across **`12` papers** (**`10` OOXML-auditable papers**)
- **Summary Outcome**: **`5 / 10` (50.0%)** OOXML-auditable papers contain **confirmed L1 raw-data anomalies** (**4/4 seed Excel L1 re-verified verbatim + 1 BRAND-NEW 2024 *Nature Communications* L1 uncovered**), across **4 distinct first authors** (`Pingping Zhu`, `Yanying Wang`, `Nian Liu` ×2, `Yang Gu`).

### A. NEW L1 Discovery (Not Previously Flagged in Excel)
1. **`10.1038/s41467-024-50987-6`** (*Nature Communications* 2024, `PMID 39112443`, `PMC11306581`, **UNRETRACTED / 0 notices**)
   - **Title**: *SNORD88B-mediated WRN nucleolar trafficking drives self-renewal in liver cancer initiating cells and hepatocarcinogenesis*
   - **First Author / Senior**: Yang Gu (`谷洋`) / Zusen Fan (Last & Corresponding)
   - **Workbook**: `41467_2024_50987_MOESM8_ESM.xlsx` (`0` formulas across 14 sheets; `core.xml`: `creator=谷洋`, `lastModifiedBy=洋 谷`, `modified=2024-07-21T16:20:10Z`)
   - **Verbatim Raw XML Evidence (`12/12` bit-for-bit identical 10-dp floats across 4 distinct samples & 2 figures)**:
     - `Fig.6!C20:E20` (`Fig. 6c`, **`Hep3B`**, `Non-CSC`) = `['0.91706042180000003', '0.88069145250000003', '1.2022481255999999']`
     - `Fig.S1!C33:E33` (`Fig. S1f`, **`PLC`**, `Non-Sphere`) = `['0.91706042180000003', '0.88069145250000003', '1.2022481255999999']`
     - `Fig.S1!C35:E35` (`Fig. S1f`, **Patient `#4`**, `Non-Sphere`) = `['0.91706042180000003', '0.88069145250000003', '1.2022481255999999']`
     - `Fig.S1!C36:E36` (`Fig. S1f`, **Patient `#6`**, `Non-Sphere`) = `['0.91706042180000003', '0.88069145250000003', '1.2022481255999999']`
     - Plus exact replicate tie within `Fig. 6c`: `Fig.6!G21 == H21 = 0.4470550794` (Patient `#4` CSC).

### B. Seed L1 Excel Workbooks Re-Verified Verbatim (4 / 4 Confirmed)
| Year | Journal | DOI | 1st Author | `<f>` | Verbatim OOXML Confirmation |
|---|---|---|---|---:|---|
| 2025 | *Nat Immunol* | `10.1038/s41590-025-02081-2` | Nian Liu | 0 | `90/90` bit-for-bit exact matches across 4 workbooks: `MOESM10!C31:E40 == MOESM6!C5:E14` (30/30), `MOESM4!C35:L37 == MOESM5!G5:P7` (30/30), `MOESM5!G29:P31 == MOESM6!C20:L22` (30/30) |
| 2022 | *Nat Commun* | `10.1038/s41467-022-32322-z` | Nian Liu | 0 | `Fig. 4!F3:H12 vs Fig. S1!F29:H38`: `4/30` exact + `29/30` 0.01-tail lock (`F5=0.142925`, `G5=0.105287`, `G10=0.232345`); `Fig. S1!C41:E50 == Fig. S4!C18:E27`: `30/30` bit-for-bit identical `shCtrl` (`C41=1.0456666666666667`) |
| 2021 | *Nat Commun* | `10.1038/s41467-021-26718-6` | Yanying Wang | 0 | `MOESM3_ESM.zip` (`Source data of bar and scatter.xlsx`): `Figure 7a` cols `O/R/U/X/AA` `25/25` exact integer shifts (`+7/+8/+9/+10/+11`) preserving 6-dp mantissa (`O4=1.91298 -> O14=10.91298`, `R4=1.951298 -> R14=11.951298`); `Figure 1c B10:E10 -> Figure S4c D5:E6` 7-dp mantissa lock |
| 2018 | *Nat Cell Biol* | `10.1038/s41556-018-0194-0` | Pingping Zhu | 3 (0 in `Fig.5`) | `MOESM6::Fig.5`: WT `8/10` rows (`R3:R7, R9:R11`) exact `±15.000000000000%` (`Col C = 1.15*B, Col D = 0.85*B`); all groups `28/30` exact midpoint lock to `<= 1e-12` |

*(5th seed DOI `10.1038/s41467-018-03008-2` is a BLAST/primer seed with no Excel Source Data workbooks.)*

### C. Clean Controls & Rigorous False-Positive Exclusions (`5 / 10` OOXML Papers)
| Year | Journal | DOI | Verdict | Key Verification / FP Exclusion Basis |
|---|---|---|---|---|
| 2026 | *Nat Commun* | `10.1038/s41467-026-71620-8` | `CLEAN_FP_EXCLUDED` | `Fig. 1a` Col D (15 integer-shifted 15-dp pairs) mathematically PROVEN benign: `2^x / 2^D3` yields exact integer multiples of `1/3` on `34/34` rows (`13/34` exact integers to `err ≤ 5e-13`, `21/34` exact `x.33333/x.66667` = mean of 3 biological replicate integer read counts!). |
| 2026 | *Nat Commun* | `10.1038/s41467-025-66486-1` | `CLEAN` | 5 workbooks, `198` live formulas in `MOESM9`; `MOESM6` proteomics pulldown (hexose Δ=162); 0 cross-sheet `≥4dp` exact duplications. |
| 2025 | *Nat Commun* | `10.1038/s41467-025-63155-1` | `CLEAN_FP_EXCLUDED` | `MOESM11` (79 sheets, `1,570,448` numeric cells) is a single-cell RNA-seq `log1p` expression matrix; `MOESM3–7` clean. |
| 2022 | *Cell Res* | `10.1038/s41422-022-00645-7` | `CLEAN` (w/ image corr.) | 3 workbooks (`MOESM9–11`), 0 `≥4dp` integer shifts, 0 cross-sheet `≥4dp` exact matches. |
| 2020 | *Nat Commun* | `10.1038/s41467-020-17944-5` | `CLEAN` | 1 workbook (`MOESM3`), 0 `≥4dp` integer shifts, 0 cross-sheet `≥4dp` exact matches. |
| 2024 | *Nat Commun* | `10.1038/s41467-024-50987-6` (`Fig.1H` only) | `FP_EXCLUDED` | `Fig.1H` (78 `+1` shifts) excluded as `log2` low-count sequencing values (`log2(3)=1.584963`). **Paper itself is `NEW_CONFIRMED_L1` due to `Fig. 6c`/`Fig. S1f`!** |
