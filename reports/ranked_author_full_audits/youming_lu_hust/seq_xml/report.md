# Modality 2 Audit Report — Rank 138 (`overall_rank 140`): Youming Lu (`鲁友明`)

- **Institution**: Tongji Medical College, Huazhong University of Science and Technology (formerly LSU Health Sciences Center, University of Central Florida, University of Calgary)
- **ORCID**: `0000-0002-6754-4411` | **OpenAlex**: `A5033478356`
- **Seeds (Crossref live check)**:
  - `10.1038/s41467-025-58591-y` (PMID `40210897`) — `UNRETRACTED_NO_CORRECTION`
  - `10.1038/s43587-025-01028-4` (PMID `41419665`) — `UNRETRACTED_NO_CORRECTION`

## 1. Disambiguated Career Denominators & Era Split

| Metric | Count |
|---|---:|
| OpenAlex `works_count` metadata | 111 |
| EuropePMC ORCID hits | 20 |
| PubMed unique XML fetched (`Lu, Youming` + `Lu, You-Ming` + `Lu Y/YM`) | 315 |
| **Accepted disambiguated papers** | **199** |
| **Rejected homonyms** | **116** |
| Era: `HUST_China` | 180 |
| Era: `US_Canada` (LSUHSC / UCF / Calgary) | 17 |
| Era: `Transition_Both` | 2 |
| Unique PMCIDs in corpus | 122 |
| Legal OA PMC JATS XMLs downloaded | **60** |
| ESM `.docx/.xlsx` references found / downloaded | 38 / **7** (3 Nature/Springer papers) |
| Deduplicated oligos extracted (`pmcids_with_oligos`) | 88 (12 PMCIDs) |
| Evaluable oligos / unique sequences BLASTed (human + mouse + rat) | 70 / **69** |
| ICLAC v14 entries loaded / active patterns | 618 / 562 |
| `statcheck` statistical expressions scanned | 76 |
| PubMed Retractions / EoCs / Erratum pairs | 0 / 0 / 10 |

**Homonym rejection breakdown**: `homonym_unrelated_domain`: 56, `homonym_unrelated_institution`: 53, `conflicting_orcid_homonym`: 5, `no_lu_author_entry`: 2.

## 2. Confirmed L1 Sequence Finding (0% FP Verified)

### `PMC11433904` — *Neural Regeneration Research* (2025), DOI `10.4103/nrr.nrr-d-23-01446`, PMID `38886955`
- **Title**: *Repetitive traumatic brain injury-induced complement C1-related inflammation impairs long-term hippocampal neurogenesis.*
- **Era**: `HUST_China` | **Role**: Co-author (10th of 12 authors) | **Live notice status**: `UNRETRACTED_NO_CORRECTION`
- **Finding (Double verbatim F==R identical primer copy-paste in the same Methods sentence + human/mouse mismatch)**:
  1. **`IL-1β`**: Both Forward and Reverse printed verbatim as `5′-CTG AAA GCT CTC CAC CTC CA-3′` (`20 nt`). Cannot PCR-amplify. BLAST (`blastn-short`): **100.0% (20/20 nt, 0 mm)** to **human** `IL1B` (`ENST00000263341.7`, plus strand, `511–530`, E=`0.001`), vs **18/20 nt** to **mouse** `Il1b` (`ENSMUST00000028881`, plus strand, `514–531`, E=`0.015`) in a stated mouse hippocampal RNA assay.
  2. **`β-actin` (housekeeping normalizer)**: Both Forward and Reverse printed verbatim as `5′-AGA GGG AAA TCG TGC GTG AC-3′` (`20 nt`). Cannot PCR-amplify. BLAST (`blastn-short`): Gm15725 `ENSMUST00000119947` (100.0%, 20/20 nt, plus strand, `585-604`) and human ACTBP15 `ENST00000423293.1` (100.0%, 17/20 nt).

*(All 7 initial automated gene-mismatch flags and 1 shared-sequence flag were manually inspected and cleanly ruled out as regex truncation / gene synonym `tPA`=`PLAT` / universal miRNA qPCR reverse adapter `GCTGTCAACGATACGCTACG`.)*

## 3. ICLAC v14 Cell Line Screen

- **618** ICLAC v14 records/variants loaded (**562** active regex patterns), excluding `<ref-list>`.
- **3** raw hits, **0 confirmed L1/L2**:
  - `PMC13864735`: `BT-B` (FP — `"BTB domain-containing proteins"`)
  - `PMC13864735`: `ND-1` (FP — `"CC BY-NC-ND 1 Introduction"`)
  - `PMC7200256`: `U-87 MG` (Table 2 `authentic_stock_known`, `L3` review-article citation only)

## 4. `statcheck` & Clinical/ML Math

- **0** ML out-of-bounds metrics (`AUC`/`accuracy`/`F1` > 1.0 or > 100%).
- **2 candidate `statcheck` decision-error papers** (`UNRETRACTED_NO_CORRECTION`, one-sided right-tail F-test):
  1. **`PMC5794875`** (*Molecular Psychiatry*, 2018, DOI `10.1038/mp.2016.151`, `HUST_China`): Five two-way ANOVA F-tests printed as `P < 0.001`:
     - `F(3, 41) = 2.26; P < 0.001` -> exact **`p = 0.0958`** (non-significant at α=0.05)
     - `F(3, 41) = 2.33; P < 0.001` -> exact **`p = 0.0884`** (non-significant at α=0.05)
     - `F(3, 41) = 2.15; P < 0.001` -> exact **`p = 0.1086`** (non-significant at α=0.05)
     - `F(3, 68) = 4.66; P < 0.001` -> exact `p = 0.0051` (5.1x higher than 0.001)
     - `F(2, 42) = 5.91; P < 0.001` -> exact `p = 0.0055` (5.5x higher than 0.001)
  2. **`PMC12865327`** (*CNS Neurosci. Ther.*, 2026, DOI `10.1002/cns.70773`, `HUST_China`): Raw XML reads `F(1,36) = 3.727, p = 0.0.15` (double-decimal typo); exact one-sided `F(1,36) = 3.727` gives **`p = 0.0614`** (non-significant at α=0.05).
- **1 `INFO` non-decision discrepancy**: `PMC10580352` (`10.1111/cns.14259`, 2023): `F(1, 70) = 17.36, p = 0.016` -> exact `p = 8.7e-05`.
