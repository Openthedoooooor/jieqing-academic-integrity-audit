# Rank 73 Tao Xu (徐涛) — Modality 2 Audit (BLAST + ESM + PMC JATS XML ICLAC v14 & Math)

- **Author**: Tao Xu (徐涛) — Guangzhou Laboratory / Institute of Biophysics, CAS / Bioland Laboratory / UCAS
- **ORCID**: `0000-0002-8260-9754` | **OpenAlex**: `A5024998766` (verified ORCID, homonyms purged); `A5111325612` (Hebei North Univ, no ORCID — excluded)
- **Audit Date**: `2026-12-24`

## Clean Denominators & Disambiguation

| Metric | Value |
|---|---|
| Raw unique EuropePMC records collected | **230** |
| Homonyms / unverified records purged | **20** (`11` AHMU / Shandong First Med / negative affil, `3` different ORCID, `6` unverified affil) |
| Verified genuine Tao Xu papers (`2002-2026`) | **210** (`126` with PMCID) |
| Full-body PMC JATS XMLs audited | **124 / 126** (`15` shared w/ R44 Huisheng Liu, `109` independent) |
| OA supplementary files downloaded & parsed | **74** (across `22` PMCIDs; `123` links found) |
| Species guardrails | **`12` *C. elegans*-safe** (incl. seed `PMC8219167`), **`112` mammalian** |
| Total oligos / pairs extracted | **357 oligos / 133 pairs** (`318` unique mammalian seqs blasted) |
| **Confirmed BLAST `L1` papers** | **3** (**all 3 shared w/ R44 Huisheng Liu**; **0 independent**) |
| **Confirmed ICLAC v14 Table-1 `L2` papers** | **1** (**independent of Huisheng Liu** — `PMC11970400`, `SGC-7901`) |
| **Confirmed `statcheck` / closed-form math `L1` papers** | **0** (`0` — 2 viral-load `log10` AUCs in `PMC7442803` rejected as non-ROC-AUC) |

## Confirmed Findings — Separated by Shared vs Independent

### A. Shared with R44 Huisheng Liu (`刘会生`) — 3 BLAST `L1` Papers

1. **`PMC11039711`** — *Signal Transduction and Targeted Therapy* (2024), DOI `10.1038/s41392-024-01790-8` — **[SEED RE-VERIFIED `L1`]**
   - Tao Xu role: `middle_17/18` (`shared_with_huisheng_liu=true`)
   - Source: `41392_2024_1790_MOESM1_ESM.docx#Table3`
   - **1 `L1` pair**: `h-INS` `SAME_STRAND_PAIR` (`ENST00000356578.8` / `INS-IGF2`, `plus 29-48` & `plus 126-146`, 0 mm)

2. **`PMC11283558`** — *Nature Communications* (2024), DOI `10.1038/s41467-024-50611-7` — **[SEED RE-VERIFIED `L1`]**
   - Tao Xu role: `middle_11/12` (`shared_with_huisheng_liu=true`)
   - Source: `41467_2024_50611_MOESM7_ESM.xlsx#Sheet1`
   - **4 `L1` pairs**:
     - `PDX1`: `SAME_STRAND_PAIR` (`ENST00000381033.5`, `plus 481-500` & `plus 2186-2209`, 0 mm)
     - `NKX6.1`: `SAME_STRAND_PAIR_F_EQ_R` (`GGGCTCGTTTGGCCTATTCGTT`)
     - `NGN3`: `SAME_STRAND_PAIR_F_EQ_R` (`GGCTGTGGGTGCTAAGGGTAAG`)
     - `INS`: `SAME_STRAND_PAIR` (`ENST00000356578.8`, `plus 29-48` & `plus 126-146`, 0 mm)

3. **`PMC12830896`** — *Nature Communications* (2025), DOI `10.1038/s41467-025-67635-2` — **[CONFIRMED `L1`, SHARED WITH R44]**
   - Title: *Restoration of PKM1 improves functional maturation of human stem-cell derived-β cells*
   - Tao Xu role: `middle_17/20` (exact ORCID `0000-0002-8260-9754`, `shared_with_huisheng_liu=true`)
   - Source: `41467_2025_67635_MOESM9_ESM.xlsx#Sheet1`
   - **5 `L1` pairs**: Byte-for-byte copy (including mixed curly/straight quote fingerprints `5‘-...-3'` and `5’-...-3’`) of all 4 unamplifiable pairs from `PMC11283558` (`PDX1`, `NKX6.1`, `NGN3`, `INS`), plus a 5th `SAME_STRAND_PAIR` (`MAFB`, `ENST00000373313.3`, `plus 2200-2219` & `plus 608-626`, 0 mm, F 1.6 kb downstream of R).
   - *Attribution note*: Same paper previously identified as net-new L1 in R44 Huisheng Liu's audit; attributed accurately to the shared Huisheng Liu / Tao Xu collaboration rather than counted independently twice.

### B. Independent of R44 Huisheng Liu — 1 ICLAC v14 `L2` Paper, 0 BLAST `L1`

1. **`PMC11970400`** — *Cell Reports Medicine* (2025), DOI `10.1016/j.xcrm.2025.101997` — **[CONFIRMED `L2`]**
   - Title: *siRNA-AGO2 complex inhibits bacterial gene translation: A promising therapeutic strategy for superbug infection.*
   - Tao Xu role: `middle_17/22` (exact affiliation: *Institute of Biophysics, Chinese Academy of Sciences*)
   - Finding: **`ICLAC-00577` (`SGC-7901`, Table 1 `no_authentic_stock`, contaminated with `HeLa`)** — listed in Key Resources Table as `Stem Cell Bank, Chinese Academy of Sciences TCHu 46`, purchased from China Cell Culture Center (Shanghai), and cultured for exosome secretion assays (Figure S1F).

### C. *C. elegans* Seed & 0% False-Positive Exclusions

- **`PMC8219167`** (*PLoS Genetics*, `10.1371/journal.pgen.1009607`, Tao Xu `middle_8/9`, independent of Huisheng Liu): Cleanly classified as `celegans_safe` (43 *C. elegans* mentions; 8 inline worm primers for `snx-3`, `tba-1`, `hTAC`). **ZERO** human/mouse RefSeq mismatch flags issued.
- **`PMC11283558` `FGFR1 siRNA 2` (row 63)**: Rejected as siRNA target/sense duplex notation with 3' `TT` overhang, NOT a PCR primer pair.

- **`PMC7442803` viral AUC (`2.7` / `6.1 log10`)**: Non-ROC viral-load AUC in `log10` units; `10^(6.1 - 2.7) = 2512 ≈ 2500`-fold reported.
