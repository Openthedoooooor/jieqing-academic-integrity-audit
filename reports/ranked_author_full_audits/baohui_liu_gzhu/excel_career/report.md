# Modality 1 Audit Report: Baohui Liu (`刘宝辉`)

- **Rank**: Rank 144 (`overall_rank 146` in CSV)
- **Institution**: School of Life Sciences, Guangzhou University (formerly Northeast Institute of Geography and Agroecology, CAS; training at Hokkaido University)
- **Research Field**: Soybean (*Glycine max*) genetics, photoperiod flowering, circadian clock, and latitudinal adaptation
- **Identifiers**: ORCID `0000-0003-3491-8293` | OpenAlex `A5055177100`
- **Seeds**: `10.1038/s41467-021-25800-3` (*Nat Commun* 2021, `PMC8440769`) & `10.1038/s41467-024-50623-3` (*Nat Commun* 2024, `PMC11263555`)
- **Audit Scope**: Full-career disambiguation + live official retraction/correction notices + legal OA Source Data Excel OOXML forensics (12 detectors + 11 plant/soybean-safe FP traps)

---

## 1. Career Disambiguation Summary

| Metric | Count |
|---|---:|
| Total parsed candidate records (PubMed EFetch XML + EuropePMC ORCID/seed) | **1,970** |
| **Verified career corpus** (`2004–2026`) | **144** |
| Borderline (held out) | **0** |
| **Purged homonyms / non-matches (total)** | **1,826** |
| &nbsp;&nbsp;↳ `wuhan_neurosurgery_medical_homonym` (Wuhan Univ Renmin Hosp `刘宝辉`!) | **144** |
| &nbsp;&nbsp;↳ `other_medical_hospital_homonym` (incl. GZHU TCM/pharmacology/cardio/oncology `B Liu`) | **1,264** |
| &nbsp;&nbsp;↳ `non_bio_engineering_homonym` | **237** |
| &nbsp;&nbsp;↳ `other_homonym` | **118** |
| &nbsp;&nbsp;↳ `other_non_match` | **63** |
| Verified papers with PMCID (AWS S3 OA candidates) | **80** |

### Era & Authorship Role Breakdown (`n = 144`)

| Era | Papers | Authorship Role | Papers |
|---|---:|---|---:|
| `Guangzhou_Univ` | 115 | `corresponding_last` | 13 |
| `Guangzhou_Univ_inferred` | 1 | `co_corresponding` | 16 |
| `NEIGAE_CAS` | 16 | `first` | 4 |
| `NEIGAE_CAS_inferred` | 5 | `middle` | 111 |
| `Japan_Hokkaido_training` | 5 | | |
| `Japan_Hokkaido_training_inferred` | 2 | | |

---

## 2. Official Retraction, Expression of Concern & Correction Notices

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Published Corrections / Errata**: **1 unique article** (3 linked PubMed notice entries in `official_notices.csv`):
  - `PMID:36312442` (`10.1007/s42994-022-00074-5`, *aBIOTECH* 2022) ↔ Published Erratum `PMID:38974860` (`10.1007/s42994-024-00161-9`, *aBIOTECH* 2024).
- **Homonym Notice Trap Properly Purged**: Live PubMed ESearch also returned `PMID:36579671` (`10.3892/or.2022.8473`, *Oncol Rep* 2023 glioma corrigendum), which belongs to the Wuhan University Renmin Hospital neurosurgery `Baohui Liu` homonym and was **strictly purged**.

---

## 3. Legal OA Source Data Excel OOXML Forensics

- **AWS S3 `pmc-oa-opendata` PMCIDs probed**: **80**
- **PMCIDs present on AWS S3**: **67**
- **Papers with ≥1 valid Excel workbook**: **39**
- **Total valid Excel workbooks scanned**: **95**
- **Double-upload alerts**: **0**
- **Confirmed L1 Critical Papers**: **2** (both Seeds 1 & 2 reproduced 100%)
- **Confirmed L2 Moderate Papers**: **0**
- **Net-New L1/L2 Papers (beyond seeds)**: **0**

### Seed Reproduction

#### Seed 1: `10.1038/s41467-021-25800-3` (`PMC8440769`, `PMID:34521854`, *Nat Commun* 2021, `corresponding_last`) — **L1 CRITICAL CONFIRMED**
- **Workbook**: `41467_2021_25800_MOESM8_ESM.xlsx`
- **Formula Accounting (Guardrail)**: `workbook_total_formulas = 16` (all 16 in sheet `Fig 2e`); **`target_range_formulas = 0`** in `Supplementary Fig. 17` and **`target_range_formulas = 0`** in `Supplementary Fig. 19`.
- **Finding 1A — Complete 21/21-cell Duplicate Genotype Block (`Supplementary Fig. 19`)**:
  - Verbatim title: `Expressions of E1 in Harosoy and lhy mutants under LD conditions`
  - `LHY2a2b` (`O27:Q33`, repeat 1–3, all 7 timepoints `0h–24h`) is **21/21 cells identical** (hardcoded 6–7 sig-fig floats, 0 formulas) to `LHY1a1b2a` (`U27:W33`, repeat 1–3, all 7 timepoints `0h–24h`):
    - `0h`: `0.006346 / 0.008912 / 0.005119` == `0.006346 / 0.008912 / 0.005119`
    - `4h`: `0.013048 / 0.013985 / 0.012691` == `0.013048 / 0.013985 / 0.012691`
    - `8h`: `0.000585 / 0.00286 / 0.001677` == `0.000585 / 0.00286 / 0.001677`
    - `12h`: `0.050766 / 0.052922 / 0.046714` == `0.050766 / 0.052922 / 0.046714`
    - `16h`: `0.0852986 / 0.0843586 / 0.0845753` == `0.0852986 / 0.0843586 / 0.0845753`
    - `20h`: `0.00028 / 0.000263 / 0.000288` == `0.00028 / 0.000263 / 0.000288`
    - `24h`: `0.007705 / 0.007442 / 0.007139` == `0.007705 / 0.007442 / 0.007139`
- **Finding 1B — Hardcoded Exact Copies & Cross-Genotype Leading-Digit Prefix Editing (`Supplementary Fig. 17`)**:
  - Verbatim title: `Expressions of E1 in Harosoy and lhy mutants under SD conditions`
  - `LHY1b2a` (`C27:E33`) vs `LHY1b2b` (`I27:K33`): **10/21 exact cell matches** and **19/21 sharing ≥5 identical trailing digits** (e.g., `12h`: `0.0009228914 / 0.0010331202 / 0.00095324386` vs `0.0011328914 / 0.0012331202 / 0.00110324386`).
  - Widespread identical 6–10 digit fractional tails recycled with manual leading-digit edits across `LHY1a1b`, `LHY1a2a`, `LHY1a2b`, `LHY1a`, `LHY1b`, `LHY2b`, `Harosoy`, `LHY1a1b2a`, and `LHY1b2a2b` (`target_range_formulas = 0`).

#### Seed 2: `10.1038/s41467-024-50623-3` (`PMC11263555`, `PMID:39039090`, *Nat Commun* 2024, `co_corresponding`) — **L1 CRITICAL CONFIRMED (Step 0 Targeted OOXML Verification)**
- **Workbook**: `41467_2024_50623_MOESM10_ESM.xlsx` (`46` sheets; `workbook_total_formulas = 2`, both in `SFig 3c`; **`target_range_formulas = 0`** in `Fig 2e`, `SFig 8e`, `SFig 8f`, and `SFig 8g`).
- **Why Initial Automated Scan Missed It**: The initial 12-detector sweep returned `0` alerts because cross-sheet raw Ct matrix copies (`2`-decimal values, `target_range_formulas = 0`) fell outside its automated trigger set. Targeted Step 0 verification against the master ledger (`live_unique_l1_papers_master.csv`) reproduced every single block verbatim:
  - **Cross-sheet / cross-promoter `80/80` exact Ct clone**: `Fig 2e` (`sheet10.xml`, `B3:I12`) `==` `SFig 8e` (`sheet35.xml`, `B3:I12`, `P4` renamed `P4(N)`) `==` `SFig 8f` (`sheet36.xml`, `B3:I12`, titled `promoter of E1Lb`) — all **`80/80`** ChIP-qPCR IP+Input Ct cells identical verbatim.
  - **Within-sheet `16/16` exact copy (`SFig 8f`)**: `P5(N)-Wm82` & `P5(N)-E1Lb-3xFLAG` (`B11:I12`) `==` negative control `ELF1B-Wm82` & `ELF1B-E1Lb-3xFLAG` (`B13:I14`) (**`16/16`** exact cells, e.g., `29.59, 28.4, 28.17, 28.59, 18.74, 19.04, 18.93, 19.02`).
  - **Cross-sheet `16/16` `ELF1B` reuse**: `SFig 8f` `B13:I14` `==` `SFig 8g` (`sheet37.xml`) `B13:I14` (**`16/16`** exact cells).

### FP-Safe Adjudication of Other Automated Alerts (`0` Net-New L1/L2)

| PMCID | DOI | Journal (Year) | Role | Raw Alert(s) | Adjudication |
|---|---|---|---|---|---|
| `PMC10560287` | `10.1038/s41467-023-41824-3` | *Nat Commun* (2023) | `co_corresponding` | 21 `exact_clones` | **BENIGN FP**: Uniform `Δt = 0.0055 min` HPLC/LC-MS `Retention time` x-axis grid across repeats & GA34 standard. |
| `PMC10692089` | `10.1038/s41467-023-42991-z` | *Nat Commun* (2023) | `co_corresponding` | 1 `offset_tail_locks`, 1 `keyboard_walk` | **BENIGN FP**: `Plant height` Guangzhou vs Zhengzhou across 297 accessions; `.6666666666667`/`.3333333333333` repeating thirds from `n=3` plant means. |
| `PMC6443190` | `10.1371/journal.pgen.1007993` | *PLoS Genet* (2019) | `middle` | 4 `midpoint_alerts` | **BENIGN FP**: Only 3–4/24–52 rows of 2-decimal qPCR `Cq1/Cq2/Cq3` technical triplicates. |
| `PMC10579707` | `10.1111/pbi.14133` | *Plant Biotechnol J* (2023) | `middle` | 2 `exact_clones`, 3 `midpoint_alerts`, 1 `keyboard_walk` | **BENIGN FP**: Large RNA-seq `FPKM` matrix (8,042 genes); only 5 low-FPKM overlaps & 3–10 midpoints. |
| `PMC7830220` | `10.3389/fpls.2020.593999` | *Front Plant Sci* (2020) | `middle` | 6 `offset_tail_locks`, 4 `keyboard_walk` | **BENIGN FP**: Large WGBS DMR matrix (10,218–58,445 rows) `MethyLevel` vs `Fold_Change`. |
| 6 others | — | *PBJ/FPS/BMC* (2020–2026) | `middle`/`co_cor` | `keyboard_walk_alerts` only | **BENIGN FP**: Large genomics/supplemental decimal tables. |

---

## 4. Privacy & Hygiene Verification
- All non-author third-party Excel `docProps/core.xml` creator/modifier usernames were excluded from all deliverables.
- All deliverables passed programmatic checks for **zero remote home-directory path leaks** and **zero raw email leaks**.
- Temporary bulky downloads (`downloads_s3`, `pubmed_xml_batches`) removed from R2 after deliverable generation.
