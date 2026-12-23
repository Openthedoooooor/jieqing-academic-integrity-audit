# CAMS-YW-2: Full-Career Primer/Oligo BLAST & PMC JATS XML Audit — Yan Wang (SKLMO, Cancer Hospital CAMS & PUMC)

## 1. Executive Summary
- **Target Investigator (Strictly Disambiguated)**: Yan Wang, State Key Laboratory of Molecular Oncology (SKLMO) / Key Laboratory of Cancer and Microbiome, National Cancer Center / Cancer Hospital, CAMS & PUMC (ORCID `0000-0003-2563-255X`; OpenAlex `A5100322938`, filtered strictly by raw affiliation because the profile is merged with unrelated homonyms).
- **Major Homonym Quarantine**: Purged **25** `Department of Medical Oncology` (clinical lung cancer) papers belonging to a **different Yan Wang** (ORCID `0000-0002-1743-6383`, OpenAlex `A5115695483`) — including **`10.1038/s41392-022-01127-3` (`PMID 36068203`, *STTT* 2022)**, which is **NOT** an SKLMO Yan Wang paper.
- **Verified Career Corpus & Denominators**:
  - **821** raw candidate PMIDs screened → **754** rejected (624 non-exact `Yan Wang`, 105 non-SKLMO, **25** Medical Oncology homonyms).
  - **55** verified career papers (`2006–2026`): **53** SKLMO CAMS (`1` first, `30` last, `22` middle) + **2** pre-CAMS Shang-group epigenetics papers (`2006` *JBC*, `2009` *Cell* first author).
  - **40 / 40** PMCIDs downloaded as JATS XML → **37** full-body XMLs (`>500` chars `<body>`) + **3** metadata/erratum-only XMLs (`PMC11256667`, `PMC13434701`, `PMC6816095`).
  - **32 / 54** OA ESM supplementary files downloaded (`30` parsed as `.docx`/`.xlsx`/`.csv`/`.zip`; `22` publisher-inaccessible/failed).
  - **10** papers yielded oligonucleotide sequences (**782** rows, **2,984** individual sequences, **1,195** unique oligos BLASTed against local Human+Mouse RefSeq RNA via `blastn-short`, 4 threads).
  - **0** retractions / expressions of concern across all 55 papers (`1` prior erratum pair: `10.1016/j.jncc.2021.11.001` / `10.1016/j.jncc.2022.11.001`).

## 2. Verified Findings (0% FP Gate Applied)

### A. Oligonucleotide / Primer BLAST (`1` Priority L1, `1` Qualified L1, `8/10` Seq Papers CLEAN)
| Verdict | Paper | Role | Raw Artifact | Finding |
|---|---|---|---|---|
| **CONFIRMED_PRIORITY_L1** | `10.3389/fonc.2023.1112020` (`PMID 37197420`, `PMC10183566`, *Front Oncol* 2023) | **Last / Corr** | `PMC10183566.xml` Table 1 | Verbatim identical `F == R` broken pair: `GAPDH` F=`GTCAACGGATTTGGTCGTAT`, R=`GTCAACGGATTTGGTCGTAT` (0/20 mm Human `GAPDH`, same strand; incapable of exponential PCR amplification). Re-verified directly from raw XML (previously flagged in ADV15 #123). Remaining 13 rows distinct/clean. |
| **QUALIFIED_L1_ALT_POSSIBLE** | `10.1038/s41418-022-01010-2` (`PMID 35739234`, `PMC9613664`, *Cell Death Differ* 2022) | **Last / Corr** | `41418_2022_1010_MOESM2_ESM.docx` `tbl2` | **NEW**: Row labeled `Mouse Actin` (`GTACGCCAACACAGTGCT` / `CGTCATACTCCTGCTTGCTG`) amplifies **Human `ACTB` (`NM_001101.5`, 212 bp, 0/0 mm)** while having **4-nt (F) and 5-nt (R) 5′ mismatches vs Mouse `Actb` (`NM_007393.5`)**. Classified conservatively as Qualified because paper uses both human and mouse models (possible species-row mislabel). |
| **EXCLUDED HOMONYM** | `10.1038/s41392-022-01127-3` (`PMID 36068203`, *STTT* 2022) | Middle (Other Yan Wang) | PubMed XML & OpenAlex | Belongs to **Department of Medical Oncology** Yan Wang (`0000-0002-1743-6383`), NOT SKLMO Yan Wang (`0000-0003-2563-255X`). Purged from dossier. |

- **37 / 39** raw BLAST flags were systematically acquitted as benign aliases/typos/parser artifacts (`Vimentin->VIM`, `β-catenin->CTNNB1`, `FAK->PTK2`, `β-Actin->ACTB`, `siGRHL3-1`, `shCULB`, `GAM1->PGAM1`, `CAPS7->CASP7`, `HSPB8->small`, `PMC12420805` column shift).
- **8 / 10 (`80.0%`)** sequence-bearing papers are **CLEAN** (`PMC11330498`, `PMC12420805`, `PMC12604410`, `PMC12894857`, `PMC13247160`, `PMC13713549`, `PMC8408166`, `PMC8630059`).

### B. ICLAC v14 Table-1 Misidentified Cell Lines (Harmonized Strictly as `L2`: `2 / 37` Full-Body XMLs, `4` Lines)
| Verdict | Paper | Role | Lines (`ICLAC v14 Table 1`) | Context & Disclosure |
|---|---|---|---|---|
| **DEMOTE_TO_L2** | `10.3389/fphar.2024.1445321` (`PMC11341457`, *Front Pharmacol* 2024) | **Last / Corr** | **`BGC-823`** (`ICLAC-00570`, HeLa), **`MGC-803`** (`ICLAC-00588`, HeLa hybrid), **`SGC-7901`** (`ICLAC-00577`, HeLa) | Actively cultured/assayed in Methods (2.8) and Results (qPCR). No STR/ICLAC disclosure. |
| **DEMOTE_TO_L2** | `10.7150/thno.48314` (`PMC7797697`, *Theranostics* 2021) | **Last / Corr** | **`SMMC-7721`** (`ICLAC-00554`, HeLa) | Actively cultured in Methods. Obtained from CAS cell bank (not claimed ATCC). No STR/ICLAC disclosure. |

- **35 / 37 (`94.6%`)** full-body XMLs had **0** ICLAC Table-1 hits; **0** ICLAC Table-2 hits across all 37 XMLs.

### C. Closed-Form Table Math (`0` Confirmed Errors)
- **9** raw `fraction_pct_mismatch` alerts (all in `PMC10098217`, `10.3389/fonc.2023.1145303`, middle-author clinical NSCLC study with dual affiliation) were **acquitted (`RETRACT_CLAIM_FP`)**: merged XML `colspan` headers shifted denominators in automated parsing (e.g., Table 6 `10/88 = 11.36%` matches `11.4%`), and Table 5 printed `n=44` in the column header while percentages match Table 2's PSM arm size `n=42` (benign minor header typo, not fabrication).

## 3. Clean Denominators Summary
- **Primer/Oligo BLAST**: `1/10` Priority L1 (`F==R`), `1/10` Qualified L1 (cross-species `Mouse Actin`→Human `ACTB`), **`8/10 (80.0%)` CLEAN**.
- **ICLAC v14 Table 1 (`L2`)**: `2/37` papers (`4` lines), **`35/37 (94.6%)` CLEAN**.
- **Closed-Form Table Math**: `0/16` papers with XML tables flagged after FP adjudication, **`16/16 (100.0%)` CLEAN**.
