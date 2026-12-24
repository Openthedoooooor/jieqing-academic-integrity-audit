# Batch 9 #5 — R45 Jian Zheng: Full-Career Legal OA Primer/Oligo BLAST & PMC JATS XML Audit

- **Canonical Name**: Jian Zheng
- **ORCID**: `0000-0001-9831-7038`
- **OpenAlex ID**: `A5036905517`
- **Institution**: State Key Laboratory of Oncology in South China, Sun Yat-sen University Cancer Center (SYSUCC); earlier CHCAMS Beijing
- **Attribution Policy**: Stratified explicitly by `shared_with_Dongxin_Lin` vs `independent_of_Dongxin_Lin` and Jian Zheng's exact authorship role.

## Executive Summary

- **Disambiguated Career Corpus**: **161 accepted papers** (44 homonyms purged; `shared_with_Dongxin_Lin=42`, `independent_of_Dongxin_Lin=119`).
- **Legal OA PMC JATS XML Denominator**: **61 full-body XMLs** (71 total XMLs downloaded out of 76 accepted PMCIDs; OpenAlex API returned transient HTTP 429 during harvest, so corpus was anchored via ORCID API + EuropePMC ORCID/name+affiliation queries).
- **Primer/siRNA/shRNA/sgRNA BLAST Audit**: **187 real oligo rows (152 unique sequences) across 10 papers** screened via local `blastn -task blastn-short` against `hg38_rna_chrM`, `mm39_rna_chrM`, `hg38_db`, and `mm39_db`. Excluded 9,216 non-oligo rows confirmed to be BCR repertoire sequences (`PMC11375053`, 8,202 rows) and TF binding motifs (`PMC8219694`, 1,014 rows).
  - **Confirmed BLAST L1 Hits**: **0** (`0` shared with Dongxin Lin, `0` independent of Dongxin Lin).
  - **Non-trivial F==R duplicates**: **0**.
  - Breakdown: `113` exact RefSeq RNA, `9` exact genomic-only, `65` deterministically acquitted (cloning XhoI/NotI overhangs, stem-loop RT primers + universal reverse primer, circRNA back-splice junction primers, universal negative controls, and verified `MYC`/`SELENOW` overhang constructs).
- **ICLAC v14 Table-1 Cell Line Audit**: Scanned all **71 XMLs** against **560 ICLAC v14 Table-1 entries** (595 guarded regex patterns).
  - **Confirmed Experimental L2 Papers**: **3 papers (6 cell-line instances)** (`2` shared with Dongxin Lin, `1` independent); **15 raw hits** deterministically acquitted as false positives.
- **Closed-Form Clinical Table Math Audit**: Checked **322 OR/HR/RR/CI cells** across 71 XMLs.
  - **Verified L2 Papers**: **2 papers (3 row-level table errors)**, both `independent_of_Dongxin_Lin`; **0 L1 math hits**; **5 alerts** in `PMC7392023` acquitted as non-ratio median (IQR) / percentage (95% CI) columns.

## Confirmed ICLAC v14 Table-1 L2 Findings

| PMCID | Year | Dongxin Lin Overlap | Role | ICLAC ID | Claimed Line | Actual Contaminant | Body Mentions |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `PMC4039483` | 2014 | `independent_of_Dongxin_Lin` | `middle` | `ICLAC-00625` | `BCaP-37` | HeLa | 24 |
| `PMC7392023` | 2020 | `shared_with_Dongxin_Lin` | `co_corresponding` | `ICLAC-00549` | `BEL-7402` | HeLa / HCT 8 | 1 |
| `PMC7392023` | 2020 | `shared_with_Dongxin_Lin` | `co_corresponding` | `ICLAC-00550` | `BEL-7404` | HeLa | 1 |
| `PMC7392023` | 2020 | `shared_with_Dongxin_Lin` | `co_corresponding` | `ICLAC-00577` | `SGC-7901` | HeLa | 1 |
| `PMC7392023` | 2020 | `shared_with_Dongxin_Lin` | `co_corresponding` | `ICLAC-00554` | `SMMC-7721` | HeLa | 1 |
| `PMC8025027` | 2021 | `shared_with_Dongxin_Lin` | `middle` | `ICLAC-00474` | `CNE-2` | HeLa | 3 |

> **Footnote**: `Eca-109`/`EC109` appears in `PMC4467417`, `PMC8484015`, and `PMC8899599`. It is not listed in ICLAC v14 Table-1 and is therefore not counted as an ICLAC v14 L2 hit.

## Confirmed Closed-Form Clinical Table Math L2 Findings

| PMCID | Year | Dongxin Lin Overlap | Role | Table & Row | Reported | Closed-Form Recomputed | Classification |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `PMC6603411` | 2019 | `independent_of_Dongxin_Lin` | `corresponding_last` | Table 4 (Multivariate Cox proportional-hazards, IC/RT) — MMP-9 (> 1.5 vs <= 1.5) | HR = 2.86 (0.85 to 9.65), P = 0.91 | SE = 0.6200, z = 1.6948, Wald two-sided P = 0.090 (geom_mid = 2.864) | Missing leading zero / decimal-place typo (0.09 -> 0.91) |
| `PMC6909492` | 2019 | `independent_of_Dongxin_Lin` | `middle` | Table 2 (Univariate & multivariate Cox regression for RFS) — >= 12 months (univariate) | HR = 0.618 (0.450~3.829), P = 0.618 | geom_mid([0.450, 3.829]) = 1.313; Wald z-test using HR=1.313 gives P = 0.618 (exact 3-decimal match) | Adjacent P-value (0.618) pasted into HR column over true HR ~ 1.313 |
| `PMC6909492` | 2019 | `independent_of_Dongxin_Lin` | `middle` | Table 2 (Multivariate Cox regression for RFS) — Tumor size > 5 cm (multivariate) | HR = 2.713 (0.883~8.331), P = 0.262 | geom_mid = 2.712 (consistent); SE = 0.573, z = 1.743, Wald two-sided P = 0.081 vs reported P = 0.262 | P-value / CI Wald inconsistency (author verification warranted) |

## Real Oligo Papers Audited (BLAST Summary)

| PMCID | Year | Dongxin Lin Overlap | Role | Oligo Rows | Exact RNA | Genomic Only | L1 Hits |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| `PMC10570032` | 2023 | `independent_of_Dongxin_Lin` | `middle` | 1 | 1 | 0 | 0 |
| `PMC11670111` | 2024 | `independent_of_Dongxin_Lin` | `middle` | 6 | 5 | 1 | 0 |
| `PMC3680922` | 2012 | `independent_of_Dongxin_Lin` | `middle` | 2 | 0 | 0 | 0 |
| `PMC4039483` | 2014 | `independent_of_Dongxin_Lin` | `middle` | 4 | 1 | 1 | 0 |
| `PMC4467417` | 2015 | `independent_of_Dongxin_Lin` | `middle` | 14 | 11 | 1 | 0 |
| `PMC6330501` | 2019 | `shared_with_Dongxin_Lin` | `middle` | 107 | 43 | 6 | 0 |
| `PMC6589893` | 2019 | `shared_with_Dongxin_Lin` | `middle` | 49 | 48 | 0 | 0 |
| `PMC6909492` | 2019 | `independent_of_Dongxin_Lin` | `middle` | 1 | 1 | 0 | 0 |
| `PMC9381602` | 2022 | `independent_of_Dongxin_Lin` | `middle` | 1 | 1 | 0 | 0 |
| `PMC9622906` | 2022 | `independent_of_Dongxin_Lin` | `middle` | 2 | 2 | 0 | 0 |
