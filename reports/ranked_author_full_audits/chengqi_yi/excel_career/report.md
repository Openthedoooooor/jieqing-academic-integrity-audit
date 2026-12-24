# Rank 58 Full-Career Audit (Modality 1) — Chengqi Yi (伊成器)

## 1. Identity Disambiguation
- **Canonical Name**: Chengqi Yi (伊成器), School of Life Sciences / Peking-Tsinghua Center for Life Sciences (CLS), Peking University
- **Earlier Training**: University of Chicago, Chuan He lab (`15` early UChicago-era papers tagged separately; `6` later PKU–Chuan He collaborations tagged separately)
- **ORCID**: `0000-0003-2540-9729` | **OpenAlex**: `A5014470638` *(OpenAlex API returned HTTP 429 from R2 IP; disambiguation completed via ORCID Public API + EuropePMC + PubMed E-utilities + Crossref + Nature HTML)*
- **Raw Records**: ORCID `46` | EuropePMC `177` | PubMed `171` | Merged Unique `194`
- **Kept Records**: **`150`** (`143` primary papers + `7` official notice items)
- **Purged Homonyms / Non-Targets / Preprints**: **`44`** (unrelated orthopaedics, plant genetics, 2D magnets, Max Planck MOF, Tongji Med Univ, Autophagy Cong Yi, plus preprints whose published versions are retained)
- **Known Seeds Retained**: **`3/3`** (`10.1038/s41587-025-02956-7`, `10.1038/s41590-024-02047-w`, `10.1038/s41467-021-26718-6`)
- **Primary Paper Authorship Roles (`N=143`)** *(upgraded via Nature HTML `Correspondence to`)*:
  - `corresponding_last`: **63** | `co_corresponding`: **24** | `last_non_corr`: **2** | `first`: **8** | `middle`: **44** | `unknown`: **2**
- **Career Stages (`N=143`)**:
  - `pku_independent`: **72** | `pku_shared_collab`: **45** | `uchicago_chuan_he_lab`: **15** | `pku_collab_chuan_he`: **6** | `pku_independent_seed`: **1** | `shared_seed`: **2** | `other_early`: **2**

## 2. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Author Corrections / Errata**: **`8`**
  1. `10.1038/s41587-024-02165-8` (*Nature Biotechnology* 2025, sole corr Chengqi Yi) -> `10.1038/s41587-026-03436-2` (**Published 2026-12-21**)
  2. `10.1038/s41586-025-09165-x` (*Nature* 2025, co-corr Chengqi Yi & Peng R. Chen) -> `10.1038/s41586-025-09464-3` (2025-09)
  3. `10.1038/s41587-022-01532-7` (*Nature Biotechnology* 2023, co-corr Chengqi Yi, Mingyao Liu & Dali Li) -> `10.1038/s41587-024-02252-w` (2024-06)
  4. `10.1038/s41589-022-01163-8` (*Nature Chemical Biology* 2023, middle) -> `10.1038/s41589-024-01622-4` (2024-08)
  5. `10.1038/s41421-021-00248-3` (*Cell Discovery* 2021) -> `10.1038/s41421-022-00448-5` (2022-08)
  6. `10.1101/cshperspect.a012575` (*Cold Spring Harb Perspect Biol*) -> `a023440` (2014-04)
  7. `10.1038/nchembio.687` (*Nature Chemical Biology* 2011, UChicago Chuan He lab) -> `10.1038/nchembio1212-1008a` (2012-12)
  8. `10.1038/embor.2010.96` (*EMBO Reports* 2010, UChicago Chuan He lab) -> `10.1038/embor.2010.129` (2010-09)

## 3. Legal OA Source Data Excel OOXML Audit Denominators
| Scope | `papers_with_parsed_xlsx` | `confirmed_l1` | `qualified_l2` | `audited_clean` | `L1 rate` | `L1+L2 rate` |
|---|---:|---:|---:|---:|---:|---:|
| **All career** | **32** (226 `.xlsx`; +4 non-xlsx/unparsed) | **3** | **1** | **28** | **3/32 (9.4%)** | **4/32 (12.5%)** |
| **Corresponding / Last** | **29** | **3** | **1** | **25** | **3/29 (10.3%)** | **4/29 (13.8%)** |
| **Middle / Other** | **3** | **0** | **0** | **3** | **0/3 (0.0%)** | **0/3 (0.0%)** |

*Note*: `4` additional papers had only legacy `.xls` or unparseable binary attachments and are excluded from the parsed-OOXML denominator.

## 4. Verified Findings (0% FP Enforced)
### Confirmed Hard L1 (3/3 Known Seeds — Independently OOXML-Verified)
1. **`10.1038/s41587-025-02956-7`** (*Nature Biotechnology* 2026, sole `corresponding_last`, pos 15/15, PKU independent seed) — `41587_2025_2956_MOESM3_ESM.xlsx` (`<f>=0`, `core.xml`: `ZHUANG Yuan`, modified `2025-11-10T16:44:33Z`). Fig. 1i vs Fig. 1j: **47/48** flanking off-target/bystander editing cells copied verbatim.
2. **`10.1038/s41590-024-02047-w`** (*Nature Immunology* 2025, `co_corresponding`, pos 18/19, shared seed w/ Gang Chen, Haichuan Wang, Jinfang Zhang) — `41590_2024_2047_MOESM4_ESM.xlsx` (`<f>=0`, `core.xml`: `谢作崧` / `bl xiang`, modified `2024-11-10T09:01:23Z`). Cross-cohort mouse cloning (`Pcif1 KO` mouse B1 vs B4 matching **7/9 days** bit-for-bit, exact `-100.0` reduction on Day 21).
3. **`10.1038/s41467-021-26718-6`** (*Nature Communications* 2021, `co_corresponding`, pos 12/13, shared seed w/ Yanying Wang, Yong Tian, Zusen Fan) — `41467_2021_26718_MOESM3_ESM__Source_data_of_bar_and_scatter.xlsx` (`<f>=0`, `core.xml`: modified `2021-10-14T03:30:23Z`). **66/66** hardcoded cells across 2 figures incl. Fig. 7a exact integer shifts `+7..+11` preserving 4–6dp tails.

### NEW Non-Seed Finding — Qualified L2 (1 Paper, No Live Correction Banner)
4. **`10.1038/s41467-021-25105-5`** (*Nature Communications* 2021, **sole `corresponding_last` Chengqi Yi**) — `41467_2021_25105_MOESM10_ESM.xlsx` (`<f>=0`, `core.xml`: `lastModifiedBy=hanxiao sun`, modified `2021-07-17T13:06:05Z`, **no correction/retraction banner on live Nature HTML**):
   - **`Fig.S2!D4:D103`** (`m7G peak` / `pak density`) vs **`Fig.S3!F6:F105`** (`m6Am` / `peak density`): **100/100 exact matches** (`0.77, 4.79, 8.42, 9.65, 9.35, 8.5, 7.34, ...`), `log10P = -173.6`, `target_formulas = 0`.
   - **`Fig.3!I6:I105`** (`Fig.3b` / `m6Am-seq`) vs **`Fig.S3!B6:B105`** (`Fig.S3a,b` / `5-UTR m6A`): **100/100 exact matches** (`31.46, 21.57, 13.54, 8.93, 7.98, ...`), `log10P = -78.0`, `target_formulas = 0`.
   - *Conservative 0% FP classification*: **`QUALIFIED_L2`** (severe cross-modification Source Data mislabeling/swap; requires figure PDF visual inspection before any consideration of L1).

### Benign FP Traps Explicitly Ruled Out (17 Candidate Papers Audited CLEAN)
- Small-integer read ratios (`nchembio.1836`, `s41587-024-02148-9`, `s41589-021-00889-1`)
- Paralogous genes / transcript isoforms (`nchembio.2040`, `s41589-019-0420-5`, `s41589-023-01304-7`, `s41590-022-01301-3`)
- Instrument X-axes / retention times / injection coordinates (`s41592-025-02680-9`, `s41467-026-75269-1`)
- Shared WT/NTC reference controls or same-patient cohorts replotted across panels (`s41586-022-04836-5`, `s41586-025-09165-x`, `s41586-026-10794-z`, `s41587-022-01532-7`, `s41592-021-01172-w`, `s43018-021-00238-0`, `s43587-023-00556-1`)
