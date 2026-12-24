# Modality 1 Audit Report: Yulin Li (李玉林, Rank 87)

**Institution**: Beijing Anzhen Hospital, Capital Medical University / Beijing Institute of Heart, Lung and Blood Vessel Diseases  
**ORCID**: `0000-0001-7909-0763` | **OpenAlex**: `A5100413223` (131 reported works; `/works` endpoint HTTP 429 on R2)  
**Seeds**: `10.1038/s41467-021-23787-5` (present), `10.1038/s41467-025-56885-9` (present)

## 1. Career Disambiguation & Homonym Guardrail
- **Upstream homonym purge (EuropePMC `AUTH:"Yulin Li" OR AUTH:"Yu-Lin Li"` = 1146 total hits)**:
  - **Jilin University / Bethune / Changchun** homonym: **177** records excluded upstream.
  - **ECUST (biomaterials)** homonym: **72** records excluded upstream.
  - **Tianjin Medical University (neurology)** homonym: **45** records excluded upstream (+ 7 purged in-pool).
- **In-pool deduplication & strict Anzhen/CMU anchor**:
  - Raw merged pool (ORCID + EuropePMC + PubMed E-utilities): **117** records.
  - Purged non-Anzhen/CMU homonyms in-pool: **11** (7 Tianjin Medical University neurology, 1 Yanbian Univ, 1 Hefei Univ of Technology, 1 Aerospace Center Hospital, 1 Nanjing Drum Tower Hospital).
  - **Clean kept denominator**: **106** records (**105** research articles + **1** Published Erratum notice record `10.1002/adma.201605206`).
- **Role breakdown (105 research articles, Nature corresponding-author verified via HTML)**:
  - `last_corresponding` (verified Nature Portfolio): **4** (`s44161-023-00392-x`, `s41467-024-46973-7`, `s41392-023-01635-w`, `s41467-021-23787-5`)
  - `last` (non-Nature or unverified corr flag): **12** (**16** total last/senior-author articles)
  - `co_corresponding` (verified Nature Portfolio): **3** (`s41467-025-56885-9`, `s41431-021-00857-2`, `s41467-019-11068-1`)
  - `first`: **5**
  - `middle`: **81**

## 2. Official Notices (Crossref + PubMed)
Checked **104/104** DOIs via Crossref API and **117** PMIDs via PubMed XML (`PublicationType` + `CommentsCorrectionsList`):
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Author Corrections / Errata**: **3**

| Year | Target DOI | Journal | Role | Notice DOI (PMID) | Description |
| --- | --- | --- | --- | --- | --- |
| 2025 | `10.1093/eurheartj/ehaf032` | *European Heart Journal* | `middle` | `10.1093/eurheartj/ehaf579` (`40742247`) | Correction to: Scpep1 inhibition attenuates MI-induced dysfunction... |
| 2020 | `10.1002/ctm2.242` | *Clin. Transl. Med.* | `last` | `10.1002/ctm2.302` (`33635006`) | CORRIGENDUM (2021) |
| 2016 | `10.1002/adma.201602319` | *Advanced Materials* | `middle` | `10.1002/adma.201605206` (`27886424`) | Published Erratum (2016) |

## 3. Legal OA Source Data Excel OOXML Forensics
- **Harvest**: Scanned **105** kept research articles -> **63** supplementary links discovered -> **25** valid binary `.xlsx` workbooks downloaded and inspected across **6** papers (validated with `PK\x03\x04` magic bytes; 1.8 KB PMC bot-gate HTML responses strictly skipped without circumvention).
- **Papers with inspected Source Data workbooks**:
  1. `10.1038/s41467-025-56885-9` (*Nature Communications* 2025, `co_corresponding` `13/15`): **1** workbook (`MOESM4_ESM.xlsx`, 3.3 MB) — **1 QUALIFIED HIT**
  2. `10.1038/s44161-023-00392-x` (*Nature Cardiovascular Research* 2024, `last_corresponding` `14/14`): **18** workbooks (`MOESM2`–`MOESM20`, 11.8 MB total) — **CLEAN**
  3. `10.1038/s41467-024-46973-7` (*Nature Communications* 2024, `last_corresponding` `12/12`): **2** workbooks (`MOESM4`, `MOESM6`) — **CLEAN**
  4. `10.1038/s41467-021-23787-5` (*Nature Communications* 2021, `last_corresponding` `14/14`): **2** workbooks (`MOESM4`, `MOESM6`) — **CLEAN**
  5. `10.1038/s41467-019-11068-1` (*Nature Communications* 2019, `co_corresponding` `8/10`): **1** workbook (`MOESM3_ESM.xlsx`, 1.8 MB) — **CLEAN**
  6. `10.1007/s12265-022-10239-8` (*J. Cardiovasc. Transl. Res.* 2022, `middle`): **1** workbook (`MOESM2_ESM.xlsx`, 11 KB) — **CLEAN**

### Verified Qualified Hit (`10.1038/s41467-025-56885-9`)
- **Workbook**: `41467_2025_56885_MOESM4_ESM.xlsx`, sheet **`Figure 8`**, panel **`Figure 8H`** (*OCR, pmol/min/μg protein*, group **`PA+ko-SAT`**)
- **Columns / Rows**: **`Col P` (replicate 4) vs `Col Q` (replicate 5)**, rows **`92–103` (12/12 timepoints)**
- **Workbook `<f>` formulas**: **0** (all values hardcoded floats). **Live erratum/correction on nature.com**: **None (`False`)**.
- **Exact forensic pattern** (the ONLY flagged pair among all 780 column pairs in Figure 8H):

| Rows | Seahorse Phase | Col P (Rep 4) | Col Q (Rep 5) | `Q - P` |
| --- | --- | ---: | ---: | ---: |
| 92 | Basal respiration | `24.45148797` | `27.21421880` | **`+2.76273083`** |
| 93 | Basal respiration | `24.28425821` | `27.04698910` | **`+2.76273089`** |
| 94 | Basal respiration | `24.34187220` | `27.10460310` | **`+2.76273090`** |
| 95 | Oligomycin | `25.17707696` | `22.41434610` | **`-2.76273086`** |
| 96 | Oligomycin | `18.39382867` | `15.63109780` | **`-2.76273087`** |
| 97 | Oligomycin | `16.59616638` | `13.83343550` | **`-2.76273088`** |
| 98 | FCCP | `36.58352578` | `39.34625670` | **`+2.76273092`** |
| 99 | FCCP | `35.89070084` | `35.89070080` | `−0.00000004` (exact copy) |
| 100 | FCCP | `35.13991243` | `35.13991240` | `−0.00000003` (exact copy) |
| 101 | Rotenone & Antimycin | `11.50985204` | `11.50985200` | `−0.00000004` (exact copy) |
| 102 | Rotenone & Antimycin | `11.12735057` | `11.12735060` | `+0.00000003` (exact copy) |
| 103 | Rotenone & Antimycin | `11.14669465` | `11.14669470` | `+0.00000005` (exact copy) |

- **Interpretation & Attribution**: Adding `+2.76273088` to basal respiration (`R92–R94`) and subtracting the exact same magnitude `−2.76273088` from oligomycin (`R95–R97`) artificially increases ATP-linked respiration while keeping `R99–R103` identical to 7 decimal places. In the Maximal Respiration summary block (`R104–R110`), `PA+ko-SAT` replicates 4 and 5 (`D109`, `D110`) are also identical (`23.63006`). Yulin Li is **co-corresponding author** (`13/15`; shared with Xinguang Liu, Fan Wu, and Zhuofeng Lin).

### Benign Candidates Explicitly Cleared (0% FP)
1. `10.1038/s41467-025-56885-9` `Figure 1!E4:E8` vs `I4:I8`: shared `LogFGF21` x-axis column across correlation panels Fig. 1B and 1C.
2. `10.1038/s41467-024-46973-7` `MOESM6_ESM.xlsx`: 18 flagged formulas in `Table 3!Q` are legitimate linear risk score calculations; 13 duplicate blocks are the same patient cohort reused across figures/tables.
3. `10.1038/s41467-021-23787-5` `MOESM6_ESM.xlsx`: 40 duplicate blocks are the same patient cohort (`survival time(m)`, `OPG/TRAIL ratio`, `AAD score`, `OPG`) reused across tables/figures.
4. `10.1038/s41467-019-11068-1` `MOESM3_ESM.xlsx`: duplicate `[570.0..570.8]` block is the shared wavelength (nm) axis in `Figure S3`.
5. `10.1038/s44161-023-00392-x` `MOESM2_ESM.xlsx`: 95-row constant shift in `Supplementary Table 3` is tied MACS2 ChIP-seq peak enrichment scores across distinct genomic loci.
