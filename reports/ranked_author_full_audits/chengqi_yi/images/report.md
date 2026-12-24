# Modality 3: Legal OA Image Forensics — Chengqi Yi (伊成器)

- **Rank / Target**: Rank 58 — Chengqi Yi (伊成器), School of Life Sciences / Peking-Tsinghua Center for Life Sciences (CLS), Peking University (formerly University of Chicago, Chuan He lab)
- **Identifiers**: ORCID `0000-0003-2540-9729` | OpenAlex `A5014470638`
- **Career Span**: 2008–2026
- **Headline Verdict**: **0 / 50 (0.00%)** unretracted image duplications in clean legal OA scanned papers (**50/50 = 100.0% CLEAN**; 0 `L1`, 0 `L2`).

## 1. Corpus Disambiguation & Homonym Purge

| Metric | Count | Notes |
|---|---:|---|
| EuropePMC merged unique raw records | 238 | ORCID + full-name + PKU/UChicago institution queries |
| Excluded homonyms — Stage 1 (affiliation/name filter) | 63 | Non-matching institutions / unrelated fields |
| Excluded homonyms — Post-visual purge (PKU dental/ortho) | 14 | `PMC9694847`, `PMC10913533`, `PMC13881065`, `PMC6718973`, etc. (another `Yi C` at PKU Stomatology / Third Hospital) |
| **Total excluded homonyms** | **77** | Zero cross-contamination into clean denominator |
| **Verified research articles (clean)** | **153** | `67` with PMCID; `duplicate_dois == 0`, `duplicate_pmcids == 0`, `duplicate_pmids == 0` |
| Notices / Errata / Corrections (FP9 separated) | 6 | Includes 2022 *Cell Discov*, 2024 *Nat Chem Biol*, 2024 *Nat Biotechnol*, 2025 *Nature*, 2026 *Nat Biotechnol*, 2010 *EMBO Rep* |
| Preprints excluded | 2 | Excluded from published article denominator |
| Retracted articles | 0 | Verified via PubMed `esummary` |

## 2. Legal OA Asset Harvest

- **Raw harvested papers**: 61 (52 S3 PMC native figures, 3 S3 PMC PDFs, 6 direct OA PDFs)
- **Clean Chengqi Yi harvested papers**: **54** (`45` S3 PMC native figures = **219 native figures**, `3` S3 PMC PDFs, `6` direct OA PDFs = **9 PDFs**)
- **Skipped cleanly (zero bypass)**: 22 HTTP 403, 1 non-PDF HTML stub

## 3. 2-Stage CV Screening (R2, `OMP_NUM_THREADS=4`)

- **Method**: RootSIFT + BoVW TF-IDF (`K=512`, top-2,000 cross-paper shortlist) + RANSAC partial-affine + interior HP-NCC / NCC / Grad-NCC + `IoA >= 0.35` self-overlap suppression + exact MD5 hash check.
- **Clean papers scanned**: **50** (57 raw minus 7 dental/ortho homonyms with extracted images)
- **Clean panels indexed**: **775** (`254` full, `521` subpanels, `326` bio-like)
- **Exact MD5 cross-paper hits**: **0**
- **Intra-paper pairs checked (raw)**: 11,030 (`278` clean intra hits, mostly channel splits, schematic icons, shared templates)
- **Cross-paper shortlist evaluated**: 2,000 (`2` raw/clean cross-paper hits, `1` bio-like)

## 4. Visual `read_file` Gate (`MediaResolution="high"`)

All **24 / 24** deduplicated 300-DPI-equivalent evidence plates (2.49 MB total) were visually inspected locally via `read_file`:

- **15 clean Chengqi Yi plates**:
  - **Plate #01 (`cross_paper`, `PMC9906272` ↔ `PMC11197720`)**: Author biography headshot portrait of Chengqi Yi reused between an *RSC Chemical Biology* editorial introduction and a *Fundamental Research* review (`BENIGN`).
  - **Plate #02 (`cross_paper`, `PMC8409474` ↔ `PMC4564277`)**: Generic HPLC retention-time x-axis tick alignment between unrelated chromatograms (`NCC 0.324`, `HP-NCC 0.195`; `FP_REJECTED`).
  - **Plate #04 (`cross_figure_intra`, `PMC8341011`)**: Figure 1 schematic reused verbatim as Graphical Abstract (`BENIGN`).
  - **Plate #10, #14 (`cross_figure_intra`, `PMC4564277`)**: Shared concentration-wedge label template and rotated `'2EBS-'` text (`BENIGN` / `FP_REJECTED`).
  - **Plate #13, #15, #16, #22 (`PMID_26825949`)**: Nucleobase chemical structure schematics (`5mC`, `5fC`, `5caC`, `C`, `U`; `BENIGN`).
  - **Plate #17 (`PMC8257757`)**: hNEIL1 crystal structures with distinct ligands `5-OHU` vs `(S)-Gh` (`BENIGN`).
  - **Plate #18 (`PMC8563902`)**: Shared Kaplan-Meier survival axis layout (`FP_REJECTED`).
  - **Plate #19 (`PMID_36997645`)**: Fluorescence channel split — GFP green vs merged DAPI+GFP (`scale=1.000, rot=0.0`; `BENIGN`).
  - **Plate #20 (`PMC9555108`)**: Two distinct Venn diagrams with different counts (`BENIGN`).
  - **Plate #23 (`PMC3392526`)**: AlkB protein crystal structure comparison (`BENIGN`).
  - **Plate #24 (`PMID_36385591`)**: Two visibly distinct *Arabidopsis* plants (`acl5 san1` vs `acl5 san2`; `FP_REJECTED`).
- **9 purged PKU dental/ortho homonym plates**: `#03`, `#05`, `#06`, `#07`, `#08`, `#09`, `#11`, `#12`, `#21`.

## 5. Hygiene & Cleanup

- Bulky intermediate directories on R2 (`raw_assets/`, `panels_cache/`) removed; R2 directory footprint reduced to **3.8 MB**.
- Zero server home-directory paths and zero raw email addresses present in synced JSON/MD deliverables.
