# Modality 2 Audit Report: Lige Leng (冷历歌) — Rank 61

- **ORCID**: `0000-0002-4288-4743`
- **OpenAlex**: `A5041284688`
- **Institution**: Institute of Neuroscience, School of Medicine, Xiamen University
- **Audit Arm**: Modality 2 (`seq_xml`: Primer/siRNA/sgRNA BLASTN + ESM `.docx/.xlsx` + ICLAC v14 Table 1 + Clinical/ML Math & `statcheck`)
- **Audit Date**: `2026-12-24`
- **Known Overlap**: **R11 Jie Zhang (张杰, Xiamen University, ORCID `0000-0003-1040-5848`)**

## 1. Executive Summary & Clean Denominators

| Metric | Count | Notes |
|---|---:|---|
| Verified papers (after homonym purging) | **23** | 14 homonyms purged; 0 missed in EPMC `AUTH:"Leng L" AND AFF:"Xiamen"` |
| — **Shared w/ Jie Zhang (R11)** | **21** | 91.3% of verified corpus |
| — **Independent** | **2** | `29165744` (JTN 2018 meta-analysis), `PMC10791098` (Med Educ Online 2024) |
| Papers with PMCID | **12** | 11 Shared w/ JZ, 1 Independent |
| JATS XMLs downloaded & scanned | **10 / 12** | Unavailable: `PMC9751129`, `PMC13020865` |
| Nature-family DOIs checked for public ESMs | **6 / 5** | 42 valid ESM files downloaded & scanned (`.xlsx`/`.docx`) |
| Papers with extracted oligos | **4** | `PMC10019680`, `PMC11884605`, `PMC10837338`, `PMC12436194` (all Shared w/ JZ) |
| Oligo occurrences verified (incl. rowspan fix) | **42** | 33 unique sequences screened via local `blastn-short` (`-num_threads 4`) |
| RefSeq RNA databases scanned | **2** | Human (254,065 tx) + Mouse (142,361 tx); no local rat DB on R1 |
| **L1 Sequence BLAST Papers (Total)** | **1** | **0 Independent; 1 Shared w/ Jie Zhang (R11)** |
| ICLAC v14 Table-1 entries / patterns scanned | **571 / 864** | Body-only (excl. `<ref-list/>`) |
| **ICLAC v14 Demote-to-L2 Papers** | **0** | 0 false STR authentication claims |
| Closed-form OR/HR/RR 95% CI rows checked | **0** | 0 flagged |
| APA `statcheck` (`t`/`F`/`r`) tests checked | **0** | 0 flagged |

> **Zero new independent L1 or L2 hits** were identified in Lige Leng's corpus. The single verified **L1_HARD** hit (`PMC10019680`) is **shared with R11 Jie Zhang (`JZ-SEQ-L1-001`)**. Both of Jie Zhang's other sequence/ICLAC hits (`PMC12602357` and `PMC6610961`) were explicitly verified **NOT** to list Lige Leng as an author.

## 2. Verified Findings

### 2.1 L1_HARD Sequence BLAST (`SHARED w/ Jie Zhang R11`)

- **`LL-SEQ-L1-001`** (linked: `JZ-SEQ-L1-001`) — **WRONG_GENE_TARGET** (`qPCR_primer_pair`)
  - Paper: *Hypothalamic Menin regulates systemic aging and cognitive decline.* (*PLoS Biology* 2023, DOI `10.1371/journal.pbio.3002033`, `PMC10019680`, PMID `36928253`).
  - Lige Leng position/role: **`1/16`** (`first` author, verified from EuropePMC author list).
  - Location: Main-text Table 2 (`pbio.3002033.t002`), row `Menin`.
  - Claimed target: Mouse `Menin` (`Men1`).
  - Forward: `5′-TGCCATGCGGCTCTCTGATG-3′` → **20/20 exact `mouse:Hk1`** (0 hit to `Men1`/`MEN1`).
  - Reverse: `5′-CTTGACGGAGGCCGTTGGGTT-3′` → **21/21 exact `mouse:Hk1`** (0 hit to `Men1`/`MEN1`).
  - Attribution: **Shared with R11 Jie Zhang** (16/16, last & corresponding author). Do not double-count across authors.

### 2.2 ICLAC v14 Table-1 Misidentified Cell Lines (`L2`)

- **0 hits** across all 10 scanned JATS XML bodies (`571` Table-1 entries, `864` strict regex patterns).
- Cross-check: R11 Jie Zhang's ICLAC L2 paper `PMC6610961` (`10.1186/s13046-019-1297-6`, `SMMC-7721` / `QGY-7701`) does **NOT** include Lige Leng in the author list.

### 2.3 Closed-Form Clinical/ML Math & `statcheck`

- **0** OR/HR/RR 95% CI regression table rows and **0** inline APA `t(df)/F(df1,df2)/r(df)` tuples detected in the 10 scanned JATS XML bodies.
- Note: One existing Author Correction exists in the shared corpus: `10.1038/s42255-022-00643-4` (*Nature Metabolism* 2022; Erratum `10.1038/s42255-022-00682-x`).

## 3. Acquitted Oligos & Quality Control

- **`PMC10019680` (*PLoS Biology* 2023, Shared w/ JZ)**: `PHGDH`, `PSAT`, `PSPH`, `SSR` (minor spelling variant of mouse `Srr`), and `β-actin` (`Actb`; reverse also matches `Lrrc58`/`Gm15725` — benign) all hit their intended mouse targets.
- **`PMC11884605` (*Advanced Science* 2025, Shared w/ JZ)**: `BACE1`, `Ncstn`, `Actin` (`Actb`) F/R all exact on-target mouse hits.
- **`PMC10837338` (*Advanced Science* 2024, Shared w/ JZ)**: `Men1` gRNA1 (`TTGGACAAGGGCCCGGGCTCAGG`) exact 23/23 `mouse:Men1`.
- **`PMC12436194` (*Molecular Psychiatry* 2025, Shared w/ JZ)**: `Men1` gRNA1 exact 23/23 `mouse:Men1`; `MOESM1_ESM.docx` (22 oligos) contains exact mouse `Men1`, `Gapdh`, `Slc6a1/11/12/13` primers plus genomic promoter/ChIP/cloning primers (not expected to match RefSeq RNA).

## 4. Complete Disambiguated Corpus (23 Papers: 21 Shared w/ JZ, 2 Independent)

| Year | Overlap | PMCID | PMID | DOI | Journal | XML Role |
|---:|---|---|---|---|---|---|
| 2018 | Shared w/ JZ | `PMC6434950` | `30021166` | `10.1016/j.celrep.2018.06.055` | Cell reports | 3/19 (middle) |
| 2018 | Shared w/ JZ | `—` | `30220511` | `10.1016/j.neuron.2018.08.031` | Neuron | — |
| 2018 | **Independent** | `—` | `29165744` | `10.5137/1019-5149.jtn.19696-16.2` | Turkish neurosurgery | — |
| 2020 | Shared w/ JZ | `—` | `31955914` | `10.1016/j.biopsych.2019.11.013` | Biological psychiatry | — |
| 2020 | Shared w/ JZ | `—` | `33099342` | `10.1016/j.jocn.2020.08.013` | Journal of clinical neuroscience : official journal of the Neurosurgical Society of Australasia | — |
| 2022 | Shared w/ JZ | `PMC9751129` | `35732922` | `10.1038/s41418-022-01027-7` | Cell death and differentiation | — |
| 2022 | Shared w/ JZ | `—` | `36203054` | `10.1038/s42255-022-00643-4` | Nature metabolism | — |
| 2022 | Shared w/ JZ | `—` | `36241712` | `10.1038/s42255-022-00682-x` | Nature metabolism | — |
| 2023 | Shared w/ JZ | `PMC9804080` | `36193573` | `10.1111/cns.13982` | CNS neuroscience & therapeutics | 7/7 (last) |
| 2023 | Shared w/ JZ | `PMC10019680` | `36928253` | `10.1371/journal.pbio.3002033` | PLoS biology | 1/16 (first) |
| 2023 | Shared w/ JZ | `PMC10233783` | `36926714` | `10.4103/1673-5374.367842` | Neural regeneration research | 1/2 (first) |
| 2024 | Shared w/ JZ | `PMC10837338` | `38044302` | `10.1002/advs.202305659` | Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 1/18 (first) |
| 2024 | Shared w/ JZ | `PMC11200012` | `38582517` | `10.1002/advs.202307953` | Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 2/17 (middle) |
| 2024 | Shared w/ JZ | `—` | `38215888` | `10.1016/j.bbi.2024.01.009` | Brain, behavior, and immunity | — |
| 2024 | Shared w/ JZ | `PMC11167441` | `38868202` | `10.1016/j.isci.2024.110006` | iScience | 14/22 (middle) |
| 2024 | **Independent** | `PMC10791098` | `38217884` | `10.1080/10872981.2024.2304973` | Medical education online | 1/1 (first) |
| 2025 | Shared w/ JZ | `PMC11884605` | `39807036` | `10.1002/advs.202409105` | Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 9/10 (co_corr_nonlast) |
| 2025 | Shared w/ JZ | `PMC12436194` | `40425852` | `10.1038/s41380-025-03061-6` | Molecular psychiatry | 3/12 (co_corr_nonlast) |
| 2026 | Shared w/ JZ | `—` | `41935525` | `10.1016/j.cmet.2026.03.006` | Cell metabolism | — |
| 2026 | Shared w/ JZ | `—` | `41072413` | `10.1016/j.devcel.2025.09.012` | Developmental cell | — |
| 2026 | Shared w/ JZ | `—` | `42192197` | `10.1038/s41593-026-02317-w` | Nature neuroscience | — |
| 2026 | Shared w/ JZ | `—` | `41419666` | `10.1038/s43587-025-01026-6` | Nature aging | — |
| 2026 | Shared w/ JZ | `PMC13020865` | `41518198` | `10.1080/15548627.2026.2615978` | Autophagy | — |
