# Full-Career Legal OA Seq/XML Forensics Audit: Jianbo Tian (田剑波)

- **Target Author**: Jianbo Tian (田剑波), Wuhan University School of Public Health (formerly HUST Tongji Medical College)
- **ORCID**: `0000-0001-9493-694X` | **OpenAlex ID**: `A5011075675`
- **Compute Environment**: Remote compute server R1 (`blastn-short`, max 4 threads, `OMP_NUM_THREADS=1`)
- **Access Hygiene**: 100% legal OA PMC JATS XML & OA ESM supplements only; zero PDFs stored; zero PII; zero server credentials.

## Executive Verdict Summary

| Audit Modality | Denominator Scanned | Confirmed `L1` | Confirmed `L2` | FP / Benign Acquittals |
|---|---:|---:|---:|---:|
| **Oligo BLAST (`hm_refseq_rna` + `hg38` + `chrM` + `HBV`)** | `39` unique oligos (`47` XMLs + `142` ESM files) | **`0`** | **`0`** | `11` (`1` indel allele, `2` `siControl`, `8` mouse transgenic/mutant genotyping primers) |
| **ICLAC v14 Table-1 Cell-Line Body Scan** | `47` OA full-text XMLs (`560` Table-1 entries) | — | **`0`** | `0` |
| **Closed-Form `OR/HR/RR` vs 95% CI Math Audit** | `682` cells across `36` table-bearing XMLs | **`0`** | **`2`** | `3` papers (`49` header-negated betas, `2` linear betas, `1` parser-column diff) |
| **FP-9 Live Notice Check (PubMed/OpenAlex)** | `120` disambiguated career papers | — | — | **`1` Retracted** (*Nat Cancer* 2025) + **`3` Author Corrections** |

## 1. Strict Disambiguation & Legal OA Corpus Harvest

- **OpenAlex works** (`orcid` / `A5011075675`): `120` unique works.
- **PubMed union** (`[auid]` + affiliation-filtered + broad `Tian, Jianbo[Author]`): `121` candidate PMIDs.
- **Accepted**: **`120`** (`OPENALEX_ID_OR_ORCID`: `87`, `ORCID_EXACT`: `23`, `FORENAME_PLUS_WHU_HUST_AFF`: `10`).
- **Purged homonyms**: **`1`** (`PMID 41828257`, *Materials (Basel)* 2026, Xi'an University of Technology — FFRP-Timber interface).
- **Author role split**: `first = 13`, `last = 13`, `middle = 92`, `unknown = 2`.
- **Legal OA full-text harvest**: `55` papers with PMCID → **`47`** legal OA PMC JATS XMLs downloaded (`8` non-OA/no-body, `65` no PMCID).
- **Supplementary ESM harvest**: `255` `.xlsx/.docx/.pdf` OA candidates discovered across 46 XMLs → **`142`** downloaded (`113` failed/unavailable).

## 2. Oligonucleotide BLAST Verification (`39` Unique Oligos — `0` `L1`, `0` `L2`)

- **Exact `hm_refseq_rna` matches (`0` mm)**: **`28 / 39`** (`PMC7545368`: `ABTB2` F/R; `PMC9433068`: `RFWD3` F/R & `GAPDH` F/R; `PMC11424096`: mouse `Apc`, `Lgr5`; `PMC6134090`: `PKN1` siRNA1–3; `PMC13087138`: `siSLC6A20` ×6, `siBHLHE40` ×6, `SLC6A20` F/R, `GAPDH` F/R; plus `PMC10689443`: `17:43975360_ATTACTGTATAAGCTGCTTATAT_A*` — **FP-7 indel allele**, not an oligo).
- **Exact `hg38` gDNA match (`0` mm)**: **`1 / 39`** (`PMC13087138`: `sgRNA-rs9869609` 23/23 nt exact `chr3`).
- **FP-7 Benign Acquittals (`10 / 39` non-RefSeq-exact)**:
  - `PMC13087138` (`2`): `UUCUCCGAACGUGUCACGUTT` / `ACGUGACACGUUCGGAGAATT` — standard universal non-targeting **`siControl`** duplex.
  - `PMC11424096` (*eLife* 2024, `8`): verbatim Materials & Methods genotyping primers for transgenic/mutant mouse lines (`BAT-Gal`/`H11i.enh`/`H11hi.enh` 315 bp, `Ctnnb1Δi.enh` 482/867 bp, `APCMin/+` 340 bp, and `Lgr5-EGFP-IRES-CreERT2` 386/119 bp incl. EGFP reverse primer).
- **NCBI `nt` note**: The secondary `blastn-short -db nt` run over the 8 unmapped queries was halted after ~11 min due to 3-way shared disk I/O contention on R1 (`757 GB` DB); all 8/8 queries are already 100% deterministically acquitted by verbatim XML evidence above.

## 3. ICLAC v14 Table-1 Body-Only Scan (`DEMOTE_TO_L2`)

- Loaded **`560`** official ICLAC v14 Table-1 (`no_authentic_stock`) entries (`529` guarded regex patterns).
- Result across **`47`** full-text OA XMLs: **`0` hits**.

## 4. Closed-Form `OR/HR/RR` vs 95% CI Table Math Audit (`682` Cells)

| Paper | Role | Location | Published Value | Verdict | Forensic Assessment |
|---|---|---|---|---|---|
| `PMC11170922` (`10.1186/s13073-024-01355-y`, *Genome Med* 2024) | **First** | Table 2, row 26 (`Advanced neoplasm vs NAA and normal`) | `1.78 (0.99–1.55), P = 3.88 × 10−13` | **`L2`** | **Copy-paste CI / OR outside CI**: `(0.99–1.55)` is copied verbatim from Table 2 row 12 (`Advanced neoplasm vs NAA: 1.24 (0.99–1.55), P = 0.0588`). `1.78` lies strictly outside `[0.99, 1.55]`, and `P = 3.88e-13` is incompatible with a CI crossing `1.0`. Typesetting/copy-paste error; no evidence of raw-data fabrication. |
| `PMC5482636` (`10.18632/oncotarget.16422`, *Oncotarget* 2017) | Middle | Table 3, row 13 (`AG`) | `1.25 (1.92–1.71), P = 0.1534` | **`L2`** | **Single-digit typo (`1.92` for `0.92`)**: `sqrt(0.92 × 1.71) = 1.254` (rounds to `1.25`) and implied Wald `P = 0.158` (matches published `0.1534`). |
| `PMC9433068` (`10.1097/cm9.0000000000002180`, *Chin Med J* 2022) | Middle | Table 2, row 6 (Discovery, Recessive) | `2.02 (0.96–4.25), P = 0.0370` | Clean Note | Implied Wald `P = 0.0640` vs Cox `P = 0.0370` (parser also misread Replication-stage `0.0030`); compatible with LR/score test vs Wald CI or rounding. |
| `PMC9983269` (`10.1186/s13073-023-01163-w`, *Genome Med* 2023) | Last | Table 1 (`Beta (-95% CI)`, 49 rows) | e.g., `−0.60 (0.86-0.32)` | **Acquitted FP** | Column header carries the minus sign for the CI; all 49 rows are valid negative betas (`−0.86 < −0.60 < −0.32`). |
| `PMC10197149` (`10.3389/fpubh.2023.1163965`, *Front Public Health* 2023) | Middle | Table 4, rows 4 & 6 | `0.06 (0.01, 0.11)`, `0.11 (0.05, 0.18)` | **Acquitted FP** | Linear-scale regression betas with symmetric arithmetic CIs (`±0.05`, `±0.065`). |

## 5. FP-9 Live Notice Check (Retractions & Author Corrections)

- **RETRACTED (`1` paper)**:
  - **`PMID 40854986`** (*Nat Cancer* 2025;6(11):1777–1799, `10.1038/s43018-025-01031-z`) — *Characterization of cis-regulatory elements and functional variants in colorectal...* → **Retracted Dec 8, 2026** (`PMID 43155190`, `10.1038/s43018-026-01317-w`). *(Not OA XML in PMC; flagged via live PubMed FP-9 check.)*
- **Author Corrections / Errata (`3` papers)**:
  1. `PMID 30206226` / `PMC6134090` (*Nat Commun* 2018, `10.1038/s41467-018-06136-x`) → Correction Apr 11, 2025 (`PMID 40216770` / `PMC11992044`).
  2. `PMID 39223350` (*Nat Immunol* 2024, `10.1038/s41590-024-01945-3`) → Correction Aug 2026 (`PMID 42409950`).
  3. `PMID 39320349` / `PMC11424096` (*eLife* 2024, `10.7554/eLife.98238`) → Correction Oct 14, 2026 (`PMID 42873657` / `PMC13668116`).

## 6. Calibrated Conclusion

Across **Jianbo Tian's entire legally accessible OA PMC JATS XML & ESM career corpus** (`47` full-text XMLs, `142` OA ESM files, `39` unique oligos, `682` `OR/HR/RR` CI cells, `560` ICLAC v14 Table-1 entries), this audit finds **`0` `L1` sequence/oligo violations**, **`0` `L1` math violations**, **`0` ICLAC v14 Table-1 cell-line hits**, and **`2` minor `L2` table copy-paste/typographical reporting errors** (`PMC11170922` first author; `PMC5482636` middle author). Separately, live FP-9 notice screening flagged **`1` retracted *Nature Cancer* 2025 paper** (`PMID 40854986`, retracted Dec 8, 2026) and **`3` Author Corrections** (*Nat Commun* 2018, *Nat Immunol* 2024, *eLife* 2024) — all outside our OA seq/XML `L1` counts.
