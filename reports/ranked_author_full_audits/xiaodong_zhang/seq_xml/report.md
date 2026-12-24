# R48 Xiaodong Zhang (Tianjin University) — Full-Career Legal OA Seq/XML Audit Report

- **Author**: Xiaodong Zhang (张晓东 / Xiao-Dong Zhang)
- **ORCID**: `0000-0002-7212-0138` | **OpenAlex**: `A5077277862`
- **Institutional Anchor**: Department of Physics, School of Science, Tianjin University (and Institute of Radiation Medicine CAMS)
- **Overall Verdict**: **CLEAN** — **0 confirmed BLAST L1**, **0 confirmed ICLAC L2**, **0 closed-form math/statcheck errors**

## 1. Identity Disambiguation & Homonym Purge Summary

Extreme homonym controls were enforced to exclude **Nankai University** (liver cancer/oncology), **USTC**, **Tianjin University of Science and Technology (TUST)**, **Tianjin University of Traditional Chinese Medicine (TUTCM)**, and other unanchored namesakes.

| Stage | Count | Details |
|---|---:|---|
| OpenAlex author profile `works_count` | 241 | API `/works` filter returned 0; primary harvest used ORCID + EuropePMC |
| EuropePMC unique works | 228 | ORCID query + TJU/IRM + nanocluster/nanozyme/NIR-II |
| ORCID works (`0000-0002-7212-0138`) | 232 | Canonical ORCID publication list |
| Metadata-level purged homonyms | 31 | `purged_nankai_homonym=2`, `purged_other_inst_homonym=5`, `purged_unanchored=24` |
| Additional TUST homonyms (metadata-only) | 14 | Flagged & excluded (no ORCID, no TJU Physics/IRM anchor) |
| Candidate PMCIDs / Downloaded XMLs | 78 / 76 | 71 EuropePMC + 5 NCBI E-utilities; 2 unavailable |
| Post-XML strict homonym purge | 9 | `purged_tust_homonym=6`, `purged_tutcm_homonym=1`, `purged_other_unanchored=2` |
| **Total purged homonyms logged** | **54** | 31 metadata + 9 XML + 14 TUST metadata-only |
| **Verified Tianjin Univ PMC JATS XML denominator** | **67** | `orcid_verified=44`, `strict_tju_irm_verified=23` |

## 2. Primer / siRNA / shRNA / sgRNA BLAST Forensics

- Local fast `blastn -task blastn-short` run against RefSeq RNA (`human` + `mouse`, `hm_refseq_rna`) and genomic `hg38` (never local `nt`).
- Across all **67** strictly verified Tianjin University JATS XMLs, **1 paper** (`PMC8580303`, *Science Advances* 2021, `10.1126/sciadv.abk1210`) contained oligo sequences (**8 qPCR primers**, 4 pairs). An independent regex sweep across the remaining **66** verified XMLs found **0** additional 17–32 nt oligo sequences.
- (12 additional oligos initially extracted from `PMC9427247`, `PMC12300386`, `PMC12467908`, and `PMC5352681` belonged to purged **TUST** homonym papers and were excluded from R48's denominator.)

| Oligo ID | Paper | Declared Gene | Dir | Sequence (5'→3') | Top RefSeq RNA Hit | Identity | Verdict |
|---|---|---|---|---|---|---|---|
| `O00005_PMC8580303` | `PMC8580303` | Nrf2 | F | `TCCCATTTGTAGATGACCATGAG` | `Mus musculus Nfe2l2` (`NM_010902.5`) | 23/23 (100%, 0 mm) | CLEAN (alias) |
| `O00006_PMC8580303` | `PMC8580303` | Nrf2 | R | `CCATGTCCTGCTCTATGCTG` | `Mus musculus Nfe2l2` (`NM_010902.5`) | 20/20 (100%, 0 mm) | CLEAN (alias) |
| `O00007_PMC8580303` | `PMC8580303` | HO-1 | F | `ACAGAGGAACACAAAGACCAG` | `Mus musculus Hmox1` (`NM_010442.2`) | 21/21 (100%, 0 mm) | CLEAN (alias) |
| `O00008_PMC8580303` | `PMC8580303` | HO-1 | R | `GTGTCTGGGATGAGCTAGTG` | `Mus musculus Hmox1` (`NM_010442.2`) | 20/20 (100%, 0 mm) | CLEAN (alias) |
| `O00009_PMC8580303` | `PMC8580303` | NQO-1 | F | `ACGACAACGGTCCTTTCCAGA` | `Mus musculus Nqo1` (`NM_008706.5`) | 21/21 (100%, 0 mm) | CLEAN |
| `O00010_PMC8580303` | `PMC8580303` | NQO-1 | R | `CAGAAACGCAGGATGCCACT` | `Mus musculus Nqo1` (`NM_008706.5`) | 20/20 (100%, 0 mm) | CLEAN |
| `O00011_PMC8580303` | `PMC8580303` | beta-actin | F | `GACAGGATGCAGAAGGAGATTACT` | `Mus musculus Actb` (`NM_007393.5`) | 24/24 (100%, 0 mm) | CLEAN |
| `O00012_PMC8580303` | `PMC8580303` | beta-actin | R | `TGATCCACATCTGCTGGAAGGT` | `Mus musculus Actb` (`NM_007393.5`) | 22/22 (100%, 0 mm) | CLEAN |

- **Confirmed BLAST L1s**: **0 / 8**. No targeted online NCBI QBLAST escalation was required because every primer matched its exact declared mouse RefSeq mRNA target at 100% identity with 0 mismatches and 0 gaps.

## 3. ICLAC v14 Table-1 Cell Line Audit

Screened all **67** verified XMLs against 529 ICLAC v14 Table-1 patterns:
- `PMC11436958` (*Nature Communications*, 2024, `10.1038/s41467-024-52684-w`): `McCoy` (`ICLAC-00079`) — **REJECTED FALSE POSITIVE** (matched culture medium `McCoy’s 5A (Gibco)` used for NCM460 cells).
- `PMC8716450` (*Frontiers in Chemistry*, 2021, `10.3389/fchem.2021.786354`): `CNE-2` (`ICLAC-00474`) — **REJECTED FALSE POSITIVE** (mentioned in a review summary table citing *Lyu et al. (2019)*, not an experimental cell line used by the authors).
- **Confirmed ICLAC L2s**: **0**.

## 4. Closed-Form Clinical / Statcheck Math Audit

- Screened all **67** verified XMLs with `scipy.stats` statcheck (`t`, `F`, `chi2`, `r`, `z`) and clinical OR/HR/RR/CI table consistency checks.
- **Confirmed errors**: **0**.

## 5. Key Purged XML Homonyms (Sample)

| PMCID | Year | DOI | Reason | Title |
|---|---:|---|---|---|
| `PMC9427247` | 2022 | `10.1155/2022/5025237` | `purged_tust_homonym` | Hepatoprotective Mechanism of Ginsenoside Rg1... |
| `PMC12300386` | 2025 | `10.3390/microorganisms13071611` | `purged_tust_homonym` | Salinity Gradients Override Hydraulic Connectivity... |
| `PMC12467908` | 2025 | `10.3390/biology14091291` | `purged_tust_homonym` | Contrasting Assembly and Network Roles... |
| `PMC5352681` | 2017 | `10.3389/fmicb.2017.00415` | `purged_tust_homonym` | Archaea Dominate the Ammonia-Oxidizing Community... |
| `PMC12655300` | 2025 | `10.3390/molecules30224332` | `purged_tutcm_homonym` | Aptamer-Based Biosensors for Rapid Detection... |
| `PMC13707603` | 2026 | `10.3390/molecules31203774` | `purged_tust_homonym` | Molecular-Level Insights into the Spatial Distribution... |
| `PMC9780972` | 2022 | `10.3390/ijms232415839` | `purged_tust_homonym` | Changes in the Phytochemical and Bioactive Compounds... |
