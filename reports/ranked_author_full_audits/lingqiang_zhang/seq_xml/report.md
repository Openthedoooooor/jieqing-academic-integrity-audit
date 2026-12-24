# Modality 2 Audit Report — Rank 80: Lingqiang Zhang (张令强)

- **ORCID**: `0000-0002-9795-2141` | **OpenAlex**: `A5036670052`
- **Primary Affiliation**: State Key Laboratory of (Medical) Proteomics / Beijing Institute of Lifeomics / Beijing Proteome Research Center / National Center for Protein Sciences (Beijing, NCPSB) / Academy of Military Medical Sciences (AMMS)
- **Scope**: Disambiguated career corpus + PMC JATS XML + ESM `.docx/.xlsx/.xls` oligo BLAST (`blastn-short`, `-num_threads 4`, Human & Mouse RefSeq) + ICLAC v14 Table-1/2 register + closed-form clinical/ML math & `statcheck`.

## 1. Clean Denominators
| Metric | Count |
| --- | ---: |
| Raw merged candidates (ORCID/EPMC/PubMed/seeds) | 2,361 |
| Verified career works (2004–2026) | 166 |
| Excluded homonyms / ambiguous `Zhang L` records | 2,195 |
| Verified works with PMCID | 97 |
| PMC JATS XMLs fetched & scanned | **84** (13 unavailable; 4 errata, 5 Mtb papers) |
| Author roles (84 XMLs) | `corresponding_last`: 31, `co_corresponding`: 22, `middle`: 30, `first`: 1 |
| ESM table/doc files downloaded & scanned | **69** (`xlsx`: 54, `docx`: 10, `xls`: 5) across 17 papers (64 gated/failed) |
| Papers with oligos extracted | **30** |
| Paper-unique oligo entries / global unique BLASTed | **688 / 648** |
| **Confirmed L1 oligo/sequence papers** | **1 / 30** (clean: 29/30, 96.7%) |
| **Confirmed L2 ICLAC v14 Table-1 papers** | **2 / 84** (clean: 82/84, 97.6%) |
| **Confirmed Table-2 L3 papers** | **0 / 84** |
| **Closed-form math / `statcheck` error papers** | **0 / 84** (clean: 84/84, 100.0%) |

> [!NOTE]
> OpenAlex returned HTTP 429 during the sweep; coverage was recovered via ORCID (`28`), EuropePMC ORCID (`56`), EuropePMC full-name (`1,228`), EuropePMC affiliation (`1,317`), PubMed (`372`), and both known seeds (`2`).

## 2. Known Seeds Re-Verification
| DOI | PMCID | Year | Journal | Role | Modality 2 Verdict |
| --- | --- | ---: | --- | --- | --- |
| `10.1038/s41467-018-07895-3` | `PMC6347643` | 2019 | *Nature Communications* | `corresponding_last` (15/15) | **CLEAN** (0 oligos in OA XML/ESM; 0 ICLAC v14 hits; 0 math errors; existing correction `PMC8458287`) |
| `10.1038/s41467-019-10824-7` | `PMC6606649` | 2019 | *Nature Communications* | `corresponding_last` (14/14) | **CLEAN** (0 oligos in OA XML/ESM; 0 ICLAC v14 hits; 0 math errors; unretracted) |

## 3. Confirmed Findings (Strict Tiers)

### `LZ-SEQ-L1-001` — Identical `Sense == Antisense` siRNA Pair (`L1`)
- **Paper**: `PMC11319715` / `10.1038/s44321-024-00106-1` (2024, *EMBO Molecular Medicine*)
- **Author Role**: Middle/senior co-author (`14/17`, non-corresponding)
- **Location**: Main-text JATS XML Table 1, row 66 (`SHP1 siRNA-1`, targeting `PTPN6`)
- **Evidence**:
  - Reported Sense (`5′-3′`): `GCAAGAACCGCUACAAGAAUU`
  - Reported Antisense (`5′-3′`): `GCAAGAACCGCUACAAGAAUU` (**literally identical**, 0 reverse complementarity)
  - Core 19 nt matches human `PTPN6` and mouse `Ptpn6` `19/19` (`100%`) on the **plus** strand only.
  - All 7 sibling siRNA pairs in the same table (`ERK1 siRNA-1/2`, `ERK2 siRNA-1/2`, `SHP1 siRNA-2`, `SHP2 siRNA-1/2`) are properly reverse-complemented.
- **Correction Status**: None in EuropePMC.

### `LZ-ICLAC-L2-001` — Misidentified Cell Line `SMMC-7721` with ATCC/STR Claim (`L2`)
- **Paper**: `PMC6018636` / `10.1038/s41467-018-04815-3` (2018, *Nature Communications*)
- **Author Role**: `corresponding_last` (`15/15`, `[REDACTED_EMAIL]`)
- **Register Entry**: `SMMC-7721` — `ICLAC-00554` (`CVCL_0534`), true identity **HeLa** (`CVCL_0030`, human cervical adenocarcinoma; **no authentic stock**, ICLAC v14 Table 1).
- **Evidence**: Methods explicitly states *"A549, H358, HepG2, HeLa, SMMC-7721, MCF7, and HEK293T cells were purchased from ATCC, and authenticated by STR profiling and tested for mycoplasma contamination by GENEWIZ."* `SMMC-7721` is not stocked by ATCC and is known to be HeLa-contaminated.
- **Correction Status**: None in EuropePMC.

### `LZ-ICLAC-L2-002` — Undisclosed Misidentified Cell Line `SMMC7721` (`L2`)
- **Paper**: `PMC7175249` / `10.1002/advs.201902040` (2020, *Advanced Science*)
- **Author Role**: `corresponding_last` (`13/13`, ORCID `0000-0002-9795-2141`)
- **Register Entry**: `SMMC7721` (`SMMC-7721`) — `ICLAC-00554` (`CVCL_0534`), true identity **HeLa** (`CVCL_0030`, no authentic stock, ICLAC v14 Table 1).
- **Evidence**: Used as a core HCC cell line model (Fig. 2F/G `HIF-1α/2α` and target genes; Fig. 3A `pVHL` stabilization by `OTUD6B`) with zero ICLAC/STR/HeLa disclosure.
- **Correction Status**: None in EuropePMC.

## 4. Ruled-Out False Positives & Informational Notes
- **`PMC13045916` (`ECV-304`)**: Appears only in a bibliography reference title — **ruled out**.
- **`PMC5961141` (`McCoy`)**: Refers to `McCoy's 5A` growth medium — **ruled out**.
- **`PMC7584606`**: `AKR1C2` reverse primer (`ATGTCATTCCAATGGTAACATCATG`) matches `AKR1C2` (`ENST00000604428.5`) `18/18` (exon-spanning) paired with `AKR1C2` forward (`23/23`) — **ruled out**. Also uses `U937` (`ICLAC-00168`, ICLAC v14 **Table 2**, authentic stock exists; not Table 1 `L2`).
- **`PMC11464762`**: `mIrf3` forward primer matches mouse `Irf3` `16/16` (pos `5..20`) paired with reverse `20/20` (142 bp) — **ruled out**.
- **`PMC7297794` (`MOESM1_ESM.docx`)**: Informational only — `ALDH1A1` forward hits transcript pos `4..23` while reverse (`CAAACCCGAGTCAAAGCAGA`) has no transcript hit; `KLF4` forward (`GGAGAGTGCGTGGCTTGAA`) has no transcript hit while reverse hits `ENSG00000236064`/`PROSER3`. Retained as unconfirmed genomic/TSS note (not promoted to `L1`).
