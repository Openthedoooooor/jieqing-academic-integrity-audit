# Modality 2 Audit Report — Rank 93: Aifu Lin (林爱福)

- **ORCID**: `0000-0002-3968-3617` | **OpenAlex**: `A5040388557`
- **Affiliations**: First Affiliated Hospital / College of Life Sciences, Zhejiang University (formerly MD Anderson Cancer Center)
- **Seed DOIs**: `10.1038/s42255-020-00325-z`, `10.1038/s42255-022-00616-7`
- **Modality**: Primer/siRNA/sgRNA BLAST (`human_transcripts` & `mouse_transcripts` Ensembl/GENCODE incl. lncRNAs) + OA ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 (`608` entries) + `statcheck`/clinical math checks

## 1. Corpus Disambiguation & Clean Denominators

| Subset | N | Era / Geography | Authorship Role |
|---|---:|---|---|
| **Verified Non-Notice Corpus (2009–2026)** | **103** (+3 notices, 29 rejected homonyms, 0 retracted, 4 with existing Erratum/Correction) | `ZJU_China`: 97, `MD_Anderson_US`: 5, `US_China_collab`: 1 | `middle`: 64, `corresponding_last`: 33, `first`: 4, `co_corresponding`: 2 |
| **Full-Text JATS XML Scanned** | **53** (of 67 PMCID papers) | `ZJU_China`: 47, `MD_Anderson_US`: 5, `US_China_collab`: 1 | `middle`: 35, `corresponding_last`: 13, `first`: 3, `co_corresponding`: 2 |
| **OA ESM Files Scanned** | **30** files across 8 Springer Nature OA papers (`.xlsx`/`.docx`) | — | — |
| **Oligos Extracted & BLASTed** | **1,386 rows / 1,384 unique seqs** across 5 papers (`40` coding/gene matched OK, `528` lncRNA/noncoding pending genomic check, `0` same-row `F==R` duplicates) | — | — |
| **ICLAC v14 Entries Loaded** | **608** (`560` Table 1 + `48` Table 2) | — | — |
| **`statcheck` / Fraction-% / OR-HR-RR CI** | `38/53` XMLs contain `p`-values; `0` strict `t/F/r/χ2/z(df)=x, p=...` reports, `0` alerts | — | — |

## 2. Verified Findings (Post Raw-Evidence 0%-FP Gate)

> **Key Attribution Finding**: **100% of verified `L1` and `L2` hits occur strictly in `middle` co-author papers (`ZJU_China`)**. Zero verified Modality-2 defects were found in Aifu Lin's `corresponding_last`, `co_corresponding`, `first`, or `MD_Anderson_US` / `US_China_collab` papers.

### A. `L1` — Verified Wrong-Gene RT-qPCR Primers (1/5 oligo papers; `4/5 = 80.0% CLEAN`)

- **Paper**: *Cell Death Discov* (2021) — *"Mesenchymal stem cells attenuate liver fibrosis by targeting Ly6Chi/lo macrophages through activating the cytokine-paracrine and apoptotic pathways"*
  - **PMID**: `34518510` | **PMCID**: `PMC8437974` | **DOI**: `10.1038/s41420-021-00584-z`
  - **Era / Role**: `ZJU_China` | **`middle` author (`6/8`)** | **Live PubMed Status**: UNRETRACTED, no Erratum
  - **Source**: `41420_2021_584_MOESM10_ESM.xlsx`, sheet `Table S1`
  - **Two independently verified primer-pair defects**:
    1. **Rows R4–R5 — Claimed `α-SMA` (Murine, *Acta2*) — Non-functional chimeric F/R pair**:
       - F (`R4`): `5'-GGGACACGGACTGGGAGGCTG-3'` (21 nt) → **exact 0-mm match to mouse `Fgf2` (`protein_coding`, plus strand)**; `0` hits to `Acta2`. (`Fgf2` has `0` mentions in body text; `α-SMA` has `9`.)
       - R (`R5`): `5'-GGCAGTAGTCACGAAGGAATAG-3'` (22 nt) → **exact 0-mm match to mouse `Acta2` (`protein_coding`, minus strand)**; `0` hits to `Fgf2`.
    2. **Rows R8–R9 — Claimed `IL1β` (Murine, *Il1b*) — Both F and R target `Il1rn` (IL-1Ra)**:
       - F (`R8`): `5'-GCTCATTGCTGGGTACTTACAA-3'` (22 nt) → **exact 0-mm match to mouse `Il1rn` (`protein_coding`, plus strand)**; `0` hits to `Il1b`.
       - R (`R9`): `5'-CCAGACTTGGCACAAGACAGG-3'` (21 nt) → **exact 0-mm match to mouse `Il1rn` (`protein_coding`, minus strand)**; `0` hits to `Il1b`.
       - Note: `Il1rn` (anti-inflammatory receptor antagonist) is functionally opposite to `Il1b` (pro-inflammatory cytokine). A *separate* valid `Il1rn` pair is listed at rows `R48–R49` (`GACCCTGCAAGATGCAAGCC` / `GAGCGGATGAAGGTAAAGCG`).

### B. `L2` — Verified Undisclosed ICLAC v14 Table-1 Cell Lines (3/53 XMLs; `50/53 = 94.3% CLEAN`)

All 3 papers have **no STR/ICLAC authentication statement** in body text, are **UNRETRACTED with no Erratum**, and Aifu Lin is a **`middle` author (`ZJU_China`)** on all 3:

| Paper (Year, Journal) | PMID / PMCID / DOI | Role | ICLAC v14 Table-1 Line(s) | Contaminant |
|---|---|---|---|---|
| *Cell Res* (2021) | `33420426` / `PMC7791157` / `10.1038/s41422-020-00460-y` | `middle` (`14/20`) | `HL7702` (`L-02`, `ICLAC-00575`) | HeLa |
| *Cancer Commun (Lond)* (2021) | `34110104` / `PMC8286141` / `10.1002/cac2.12164` | `middle` (`14/17`) | `SMMC-7721` (`ICLAC-00554`), `BEL-7402` (`ICLAC-00549`) | HeLa; HeLa / HCT 8 |
| *Exp Mol Med* (2023) | `36797541` / `PMC9981715` / `10.1038/s12276-023-00946-w` | `middle` (`13/16`) | `BGC-823` (`ICLAC-00570`) | HeLa |

## 3. Automated Alerts Rejected at the Raw-Evidence Gate (0% FP)

- **BLAST (`8/10` rejected)**: `6` alerts in `PMC11909191` (*Cell Res* 2025) were noncanonical ORF peptide-encoding lncRNA labels (`pep-nc-*`) falsely matching the `NC` regex (`TBC1D3P1-DHX40P1` hits its own locus); `PMC8437974` `R32` (`GAPDH`) matches canonical *Gapdh* pseudogenes/paralogs; `PMC8437974` `R48` (`IL1Rα`) is the standard alias for `Il1rn`.
- **ICLAC v14 (`4/8` rejected)**: `PMC10901380` `Yamada` (bibliography author surname), `PMC8437974` `CCL3` (chemokine cytokine), `PMC11909191` `GES-1` (not in ICLAC v14), and duplicate `HL-7702` entry in `PMC7791157`.

## 4. Existing Journal Notices (Background Context Only)

Four `corresponding_last` (`ZJU_China`) papers carry prior corrections (not counted as new Modality-2 hits): `10.1038/s41422-024-01059-3` (*Cell Res* 2025, Publisher Correction `10.1038/s41422-025-01091-x`), `10.1038/s41467-022-34346-x` (*Nat Commun* 2022, Author Correction `10.1038/s41467-024-55049-5`), `10.1038/s42255-022-00616-7` (*Nat Metab* 2022, Publisher Correction `10.1038/s42255-022-00650-5`), and `10.1016/j.molcel.2018.08.014` (*Mol Cell* 2018, ErratumIn).

*Note*: Per calibrated forensic standards, reproducible quantitative/sequence discrepancies identify priority investigation targets rather than proving intent. Raw supplementary XML/ESM files and temporary BLAST artifacts were removed from the compute host after verification.
