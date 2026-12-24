# Modality 2 Audit Report — Rank 109: Jianqing Wu (`吴剑卿`)

- **Institution**: Jiangsu Province Hospital (First Affiliated Hospital of Nanjing Medical University)
- **ORCID**: `0000-0003-0030-201X` | **OpenAlex**: `A5101646809`
- **Seeds**: `10.1038/s41419-019-1519-z` (`PMC6433914`, `corresponding_last` 12/12, 2019); `10.1038/s41467-025-56002-w` (`PMC11729894`, `corresponding_last` 14/14, 2025)

## 1. Disambiguation & Clean Denominators

- **PubMed E-utilities screened**: `122` unique PMIDs (strictly matching `ForeName == Jianqing` or ORCID `0000-0003-0030-201X` + NJMU / Jiangsu Province Hospital affiliation).
- **Kept (disambiguated)**: **`72`** papers (`50` unrelated homonyms / non-NJMU records purged).
- **Authorship roles (`kept = 72`)**: `last_author`: `32`, `corresponding_last`: `16`, `corresponding_mid`: `4`, `middle_coauthor`: `17`, `first_author`: `3`.
- **OA PMC XML coverage**: **`31 / 56`** PMCID papers successfully downloaded and scanned (`25` unavailable via EuropePMC/NCBI E-utilities OA XML endpoints).
- **ESM `.docx/.xlsx/.zip` limitation (transparent disclosure)**: `20` supplementary `.docx/.xlsx/.zip` links were identified across `7` XMLs (including `41467_2025_56002_MOESM4_ESM.xlsx` for the 2025 seed). Direct retrieval from the remote compute node returned `HTTP 502/503` on Springer static-content and empty `text/html` stubs on PMC binary instance URLs, so **0 ESM binaries** were parsed in this pass.

## 2. Modality 2 Results (Zero-FP Verified)

| Sub-modality | Denominator | Raw Alerts | Verified Hits | Clean Rate |
|---|---:|---:|---:|---:|
| **Primer / siRNA / shRNA BLAST** (`blastn-short`, human & mouse RefSeq + `gene_aliases.sqlite`) | `5` oligo-bearing XML papers (`45` unique seqs) | `21` | **`0` (`L1`)** | **`5/5` (`45/45` seqs) = 100.0% CLEAN** |
| **Broken pairs (`F == R` / `F == revcomp(R)`)** | `5` oligo-bearing XML papers | `0` | **`0` (`L1`)** | **100.0% CLEAN** |
| **ICLAC v14 (`608` entries: `560` T1, `48` T2)** | `31` OA XML papers | `2` | **`1` (`L2`)** | **`30/31` = 96.8% CLEAN** (`100.0%` on corresponding/last) |
| **Clinical / ML / Statistical Math (`statcheck`, fraction-pct, OR/HR/RR 95% CI)** | `31` OA XML papers (`14` fracs, `4` CIs) | `0` | **`0` (`L1/L2`)** | **`31/31` = 100.0% CLEAN** |

## 3. Verified `L2` Finding (ICLAC v14 Table 1)

- **`PMC10177531` | DOI: `10.3390/cancers15092427` | PMID: `37173894` | *Cancers* (2023)**
  - **Title**: *High-Dosage NMN Promotes Ferroptosis to Suppress Lung Adenocarcinoma Growth through the NAM-Mediated SIRT1–AMPK–ACC Signaling*
  - **Jianqing Wu Authorship Role**: **`middle_coauthor` (`10/11`)** *(NOT corresponding/last author)*.
  - **Cell Line**: **`SPC-A1` (written as `SPCA1`, `RRID: CVCL_6955`)** — **`ICLAC-00608`**, **Table 1 (`no_authentic_stock`)**, cross-contaminated (**HeLa**).
  - **Active Use & Disclosure Check**: `73` mentions including Section 2.1 *Cell Culture and Reagents*; `HeLa`: `0`, `ICLAC`: `0`, `misidentif`: `0`, `contaminat`: `0` (undisclosed).
  - **Aggravating Context**: Section 2.1 states verbatim that *"The A549 (Shanghai Biowing Biotechnology Application, Shanghai, China) and **SPCA1 (KeyGEN BioTECH, Shanghai, China) cell lines were verified via STR analysis.**"*
  - **Live Crossref Status**: Unretracted (`updated-by: 0`).

### Cleared False Positives (0% FP Gate)
- **ICLAC (`PMC6945242`, `10.1016/j.ebiom.2019.10.040`, `corresponding_last` 11/11)**: `KB-3-1` (`ICLAC-00372`) appears once as a passing literature citation (`[41]`) and was NOT cultured. **CLEARED.**
- **Oligo BLAST (`21` raw alerts across `5` papers)**: All `21` flagged inline sequences were manually inspected against their full Methods context and verified to match their intended human/mouse genes (`GATA4`, `WWTR1`/`TAZ`, `TEAD1/3/4`, `GAPDH`, `AREG`, `RAB8A`, `CCND1`, `MYC`, `KL`, `Rplp0`/`Arpppo`, `PTEN`). **CLEARED.**

## 4. Seed Verification
- **`10.1038/s41419-019-1519-z` (`PMC6433914`, *Cell Death & Disease* 2019, `corresponding_last` 12/12)**: Unretracted (`updated-by: 0`). **CLEAN** (all inline shRNA/qPCR primers match exact human targets).
- **`10.1038/s41467-025-56002-w` (`PMC11729894`, *Nature Communications* 2025, `corresponding_last` 14/14)**: Unretracted (`updated-by: 0`). **CLEAN on XML** (`MOESM4_ESM.xlsx` could not be fetched due to HTTP 502 on Springer static-content).

## 5. Calibrated Forensic Summary
Across `31` scannable OA PMC JATS XMLs from Jianqing Wu's strictly disambiguated NJMU corpus (`72` papers), **zero `L1` oligonucleotide/BLAST anomalies**, **zero statistical/math inconsistencies**, and **zero `corresponding/last`-author ICLAC violations** were detected. One **`L2` ICLAC v14 Table 1** finding (`SPC-A1` / `SPCA1`, `CVCL_6955`, HeLa-contaminated, with an STR-verification statement) was verified in a `2023` *Cancers* paper where Jianqing Wu is a **`middle_coauthor` (`10/11`)**.
