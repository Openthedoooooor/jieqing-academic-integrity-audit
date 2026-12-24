# Modality 2 Forensic Audit Report: Ceng Luo (`罗层`, AFMU/FMMU)

- **Rank**: 148 (`overall_rank 150`)
- **ORCID**: `0000-0003-3742-7713` | **OpenAlex**: `A5020886964`
- **Primary Affiliation**: Air Force Medical University (AFMU / Fourth Military Medical University, FMMU), Xi'an — Dept. of Neurobiology (early Heidelberg/Germany neurobiology/pain era verified)
- **Seed Papers**: `10.1038/s12276-026-01857-2` (`PMC13737150`), `10.1038/s41467-022-28429-y` (`PMC8821657`)
- **Compute Server**: Remote R1 (`blastn -task blastn-short -num_threads 4`, zero heavy local compute)

## 1. Corpus Disambiguation & Homonym Firewall

| Metric | Count |
|---|---:|
| Candidate PMIDs fetched (PubMed + EuropePMC + OpenAlex + Seeds) | 100 |
| Accepted verified papers (incl. notices) | 61 |
| Excluded notices (`Correction` `PMID 37639184` for `PMID 37523099`) | 1 |
| **Non-notice verified corpus** | **60** |
| Rejected homonyms/noise (incl. manual purge of `PMID 37292203`, Dept. of Immunology AFMU) | 39 |
| Year range | 1998-2026 |
| Retracted / Existing Erratum | 0 / 1 (`PMID 37523099`) |

- **Era Geography (60 non-notice)**: `{"AFMU_FMMU_China": 46, "Other_collab": 4, "Heidelberg_Germany": 4, "Germany_China_collab": 6}`
- **Author Role (60 non-notice)**: `{"first": 5, "middle": 36, "corresponding_last": 19}`

## 2. Scan Denominators

- **PMCID non-notice attempted**: 38
- **Full-text JATS XML scanned**: 29 (era: `{"AFMU_FMMU_China": 25, "Germany_China_collab": 4}`; role: `{"middle": 18, "corresponding_last": 10, "first": 1}`)
- **ESM `.docx/.xlsx/.zip`**: 2 papers fetched (`PMC12404743`: 2 `.xlsx` scanned; `PMC8821657`: 20.5 MB archive non-zip/corrupt). Note: Springer `static-content.springer.com` CDN returned `HTTP 503 Backend is unhealthy` during the harvest window, so `PMC13737150`'s `12276_2026_1857_MOESM2_ESM.xlsx` could not be downloaded.
- **Oligos extracted & BLASTed**: **77** unique `(pmcid, seq)` oligos across **10** papers (`PMC10245038, PMC10582564, PMC11267773, PMC11600220, PMC11786554, PMC13335541, PMC13604457, PMC4403379, PMC7035653, PMC8821657`) against human (254,118 transcripts) and mouse (142,395 transcripts) RefSeq/Ensembl DBs, plus targeted full-locus genomic checks across mouse (`NC_000068.8`), human (`NC_000011.10`), and rat (`NC_086021.1`) *Bdnf/BDNF* loci.
- **ICLAC v14**: **0** verified Table-1 hits (29/29 XMLs CLEAN; **5/5** raw hits rejected at 0% FP gate).
- **`statcheck` / Inline Table Math**: 25/29 XMLs contain p-values; **4/4** APA-format F-tests (`PMC5796110`, *Int J Mol Sci* 2018) are **100% EXACT CLEAN** (max `|p_rep - p_calc| = 0.000121`).

## 3. Verified L1 Oligo Defects (2 Flagship `corresponding_last` Papers)

> [!IMPORTANT]
> Both verified L1 defects occur in **`corresponding_last`**, **`Germany_China_collab`** papers that remain **unretracted with no erratum**, and both independently concern claimed **`BDNF-specific shRNA`** sequences.

### L1-1. `PMC8821657` (`Nat Commun` 2022, `PMID 35132099`, `10.1038/s41467-022-28429-y`) — **SEED PAPER**
- **Role / Era**: `corresponding_last` (`21/21`), `Germany_China_collab`
- **Status**: `UNRETRACTED, NO ERRATUM`
- **Published Sequence (Methods)**: `BDNF-specific shRNA` — sense: `GCATGAAGGCGGCCGCCGGAG` (21 nt), antisense: `CTCCGGCGGCCGCCTTCATGC` (21 nt)
- **Verification**:
  - **0 exact/1-mm hits** in mouse (142,395 transcripts) or human (254,118 transcripts) transcriptomes (top partial hits: `Sntb2` 16/21, `FOXA2` 17/21).
  - **Full mouse *Bdnf* genomic locus (`NC_000068.8:109500045-109562388`, 62.3 kb)**: best match has **6 mismatches** (`GCATGAAGGCGGCCGCCGGAG` vs `GCATGAAGGCGGCGCCCATGA` — a 13-nt identical prefix followed by 6 mismatches across positions 14–21, incorporating a `GCGGCCGC` *NotI* restriction site).
  - **Human *BDNF* (`NC_000011.10`, 77.1 kb)**: `best_mm = 6`. **Rat *Bdnf* (`NC_086021.1`, 60.6 kb)**: `best_mm = 7`.
  - **Reversed / complement**: `best_mm = 8–9`.
- **Fair Assessment**: Cannot mediate canonical 21-nt RNAi knockdown of mouse *Bdnf* as printed; consistent with either a reporting/cloning-oligo typo (retaining a *NotI* site) or a non-functional sequence.

### L1-2. `PMC11600220` (`Adv Sci` 2024, `PMID 39340833`, `10.1002/advs.202404342`)
- **Role / Era**: `corresponding_last` (`24/24`), `Germany_China_collab`
- **Status**: `UNRETRACTED, NO ERRATUM`
- **Published Sequence (Methods)**: `BDNF-specific shRNA` — sense: `GCCCGACTACGCCGGTGCACC` (21 nt), antisense: `GGTGCACCGGCGTAGTCGGGC` (21 nt)
- **Internal Positive Controls (same sentence)**:
  - `TRPC3-specific shRNA` `GCCACTCAAGGTCTAGGATCA` → mouse `Trpc3` (**21/21, mm=0, plus**).
  - `TRPC6-specific shRNA` `GCAACAGCTCCTGTCCATATG` → mouse `Trpc6` (**21/21, mm=0, plus**).
- **Verification**:
  - **0 exact/near-exact hits** in mouse or human transcriptomes (top partial hits: `Exosc10` 14/21, `FZD8` 14/21).
  - **Full genomic loci**: mouse *Bdnf* `best_mm = 10` (sense) / `9` (revcomp); human *BDNF* `best_mm = 8`; rat *Bdnf* `best_mm = 8`.
  - **Reversed / complement**: `best_mm = 8–9`.
- **Fair Assessment**: Completely non-matching sequence that cannot target mouse, human, or rat *Bdnf/BDNF* as published.

## 4. L2 Findings & 0% False-Positive Gate

- **ICLAC v14 Table-1**: **0 verified papers** (5/5 raw hits rejected: `EPC-10` amplifier in `PMC11786554` & `PMC13604457`, `white/grey matter` in `PMC5112517`, `McCoy's 5A medium` in `PMC7035653`, and review mention of `HEK` cells in `PMC7115173`).
- **`statcheck` / Inline Table Math**: **0 alerts** (4/4 APA F-tests in `PMC5796110` exact within `0.000121`).
- **BLAST False-Positive Rejections (9)**: Overlapping opposite-strand genes for `5-HT2BR` (`Htr2b`/`Psmd1`) and `5-HT1BR` (`Htr1b`/`D430036J16Rik`) in `PMC11267773`; canonical `Gapdh`/`GAPDH` pseudogene hits (`PMC10582564`, `PMC11600220`, `PMC13604457`, `PMC7035653`); transgenic genotyping flanking primers (`PMC13335541`); intronic CRISPR sequencing primer (`PMC10245038`); and 56-nt `Rac1` hairpin oligo (`PMC4403379`).

## 5. Clean Denominator Summary

- **Oligo papers**: **8/10 (80.0%) CLEAN**; **2/10 (`PMC8821657`, `PMC11600220`)** carry verified L1 `BDNF-specific shRNA` sequence defects.
- **ICLAC v14**: **29/29 (100.0%) CLEAN**.
- **`statcheck` / Math**: **29/29 (100.0%) CLEAN** (4/4 exact tests verified).
