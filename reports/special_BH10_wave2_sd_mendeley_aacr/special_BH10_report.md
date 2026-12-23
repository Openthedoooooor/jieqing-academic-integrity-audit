# Task Force BH-10 — Bo Huang Wave-2 Non-OA Deep Forensic Audit

- **Generated (UTC)**: `2026-12-20T15:29:29Z`
- **Compute Node**: R1 (`<REMOTE_HOST>`, OpenCV 4.10.0, BLAST+ `hm_refseq_rna`, `max_workers=6`)
- **Local Policy**: 0% heavy local compute; compact deliverables synced only
- **False-Positive Gate**: **0.0%** — all 5 verified hits confirmed by direct NCBI RefSeq alignment; all top image candidates visually inspected via side-by-side montages

## Executive Summary

- **9 papers tracked** (8 deeply audited across PDF/DOCX/Mendeley/Figshare; 1 Crossref-only `2019 Gastroenterology`). All **9/9** are **non-retracted** (`retracted=False`).
- **164 unique oligos BLASTed** (`84` from 2025 *Immunity* + 2025 *Mol Cell*; `80` from AACR Figshare). **5 verified primer integrity hits** across **3 papers** (`2025 Immunity`, `2021 Cancer Research`, `2018 Cancer Research`).
- **264 images forensically scanned** (`236` across 2025 *Immunity*, 2025 *Mol Cell* incl. unprocessed WB/IF, and 2022 *Mol Cell* 56 raw `.Tif` blots + `28` across AACR Figshare). **0 verified image duplications** after visual verification.
  - Notable visual-verification rejection: `molcel2022_tif:S6M_IB-Rac1.Tif` vs `S6M_IB-Ras.Tif` (85/94 RootSIFT inliers) is **benign** — identical handwritten plastic label strip (`0 15 30 60 29s`) imaged alongside two separate blots.
  - Notable cross-Figshare rejections: `CAN-17-3719 Fig S8` vs `CAN-21-0753 Fig S2` (37/38 inliers) and `CAN-17-3719 Fig S7` vs `CIR-17-0716 Fig S1` (39/68 inliers) are **benign** — axis/box-frame text matching.
- **Excel/CSV 12-Detector Suite**: `txt83yhs6t_PLPP1_sh.csv` (485×15, 2024 *Immunity*) = **0 dup rows, 0 cross-column clones, 0 synthetic flags**. `CAR-PLPP1.zip` contains 11 genuine raw `.mzML` MS files.
- **Omics Deposition Audit (2025 *Molecular Cell*)**:
  - `PXD063702` (ProteomeXchange → iProX `IPX0011894000`, 12 files): **PUBLIC & RELEASED**
  - `ST003914` (Metabolomics Workbench): **PUBLIC & RELEASED**
  - `CRA025433` (NGDC GSA): returned SecurityCheck / Preview HTML (bot-check gated; not bypassed)

## Verified New Hits (0.0% FP, Direct RefSeq Confirmed)

| ID | Severity | Paper (DOI) | Category | Source | Labeled Target | Direct RefSeq Verification |
|---|---|---|---|---|---|---|
| `BH10-HIT-01` | **HIGH** | *Immunity* 2025 (`10.1016/j.immuni.2025.07.018`) | `PRIMER_WRONG_GENE` | immuni2025_mmc4.pdf p.21 (Key Resources Table p.e4) | human NANOG (RT-qPCR) | Intended: F: 9 mm (pos 382+), R: 7 mm (pos 4841-), amplicon=None · **Actual: NM_001145465.1 (Homo sapiens NANOGNB) (F: 0 mm (pos 379+), R: 0 mm (pos 434-), amplicon=76 bp)** |
| `BH10-HIT-02` | **HIGH** | *Immunity* 2025 (`10.1016/j.immuni.2025.07.018`) | `PRIMER_SPECIES_AND_ISOFORM_MISMATCH` | immuni2025_mmc4.pdf p.20 (Key Resources Table p.e3) | human Gapdh (RT-qPCR) | Intended: F: 4 mm (pos 101+), R: 9 mm (pos 296-), amplicon=None · **Actual: NM_008085.2 (Mus musculus Gapdhs, spermatogenic) (F: 0 mm (pos 382+), R: 0 mm (pos 574-), amplicon=213 bp)** |
| `BH10-HIT-03` | **HIGH** | *Cancer Research* 2021 (`10.1158/0008-5472.CAN-21-0753`) | `PRIMER_SYSTEMIC_SPECIES_MISMATCH_5_GENES` | Figshare 6513639 (00085472can210753 Supplemental Methods p.3) | mouse Aldh1a1, Sox2, Nanog, Oct3/4, Klf4 (5 RT-qPCR pairs) | Intended: Aldh1a1 F2/R4 no amp; Sox2 F1/R0 135bp; Nanog F4/R5 no amp; Oct3/4 F1/R4 no amp; Klf4 F0/R6 no amp · **Actual: Human NM_000689.5/NM_003106.4/NM_024865.4/NM_002701.6/NM_004235.6 (ALL 5/5 pairs F=0 mm, R=0 mm (amplicons: 147, 135, 115, 106, 156 bp))** |
| `BH10-HIT-04` | **HIGH** | *Cancer Research* 2018 (`10.1158/0008-5472.CAN-17-3719`) | `PRIMER_IDENTICAL_FWD_REV_COPYPASTE` | Figshare 6510669 (00085472can173719 Supp Exp Proc p.15) | Itgb3 (RT-qPCR) | Intended: Identical sense and antisense primer sequence (copy-paste error) · **Actual: N/A (non-functional primer pair) (Cannot amplify target transcript with identical sense/antisense oligo)** |
| `BH10-HIT-05` | **MEDIUM** | *Cancer Research* 2018 (`10.1158/0008-5472.CAN-17-3719`) | `PRIMER_WRONG_ISOFORM` | Figshare 6510669 (00085472can173719 Supp Exp Proc p.15) | GAPDH (human RT-qPCR) | Intended: F: 5 mm (pos 91+), R: 5 mm (pos 188-), amplicon=None · **Actual: NM_014364.5 (Homo sapiens GAPDHS, spermatogenic) (F: 0 mm (pos 303+), R: 0 mm (pos 397-), amplicon=116 bp)** |

## Per-Paper Audit Matrix

| DOI | Journal | Year | BH Role | Retracted | Assets Audited | Status |
|---|---|---|---|---|---|---|
| `10.1016/j.immuni.2025.07.018` | *Immunity* | 2025 | last | False | immuni2025_mmc1.pdf (19p, 9 imgs) + immuni2025_mmc4.pdf (46p, 19 imgs, Full Article+SI) | `VERIFIED_HITS_2` |
| `10.1016/j.molcel.2025.05.019` | *Molecular Cell* | 2025 | last | False | molcel2025_mmc1.pdf (20p, 6 imgs) + molcel2025_mmc2.pdf (46p, 28 imgs) + Mendeley 2b7g2k4nsv.8 (unproc WB 28p/121 imgs + unproc IF 6p/6 imgs) | `CLEAN_ALL_MODALITIES` |
| `10.1016/j.molcel.2022.06.002` | *Molecular Cell* | 2022 | last | False | Mendeley 4pjfz7r77m.2 (56 raw uncropped .Tif Western blots, 20.67 MB) | `CLEAN_RAW_BLOTS` |
| `10.1016/j.immuni.2024.08.003` | *Immunity* | 2024 | second_last_possible_corr | False | Mendeley txt83yhs6t/2: PLPP1 sh.csv (85.9 KB, 485x15) + CAR-PLPP1.zip (8.96 MB, 11 .mzML raw MS files); WT_and_KO_with_OA_AA.zip returned 395B | `CLEAN_CSV_AND_MZML` |
| `10.1158/0008-5472.CAN-21-0753` | *Cancer Research* | 2021 | last | False | Figshare 6513639 (methods PDF 4p + supp PDF 10p, 7 imgs) | `VERIFIED_HITS_1_SYSTEMIC_5_PAIRS` |
| `10.1158/0008-5472.CAN-17-3719` | *Cancer Research* | 2018 | last | False | Figshare 6510669 (supp PDF 22p, 8 imgs) | `VERIFIED_HITS_2` |
| `10.1158/2326-6066.CIR-17-0716` | *Cancer Immunology Research* | 2018 | last | False | Figshare 6549230 (supp DOCX, 3 media imgs, 5,003 chars) | `CLEAN_NO_OLIGOS` |
| `10.1158/2326-6066.CIR-17-0574` | *Cancer Immunology Research* | 2018 | last | False | Figshare 6549223 (supp DOCX, 29.9 MB, 10 media imgs, 19,325 chars) | `CLEAN_NO_OLIGOS` |
| `10.1053/j.gastro.2018.10.031` | *Gastroenterology* | 2019 | last | False | Crossref check only (no SD/Mendeley/Figshare zip present locally) | `CROSSREF_CLEAN_NONRETRACTED` |

## Visually Verified Benign Rejections (Evidence JPGs)

- `evidence/nontriv_sift_01_in85.jpg`: `S6M_IB-Rac1.Tif` vs `S6M_IB-Ras.Tif` (2022 *Mol Cell*) — identical handwritten strip label across distinct blots (BENIGN).
- `evidence/fs_pair1_can17_vs_can21_in37.jpg`: `CAN-17-3719 Fig S8` vs `CAN-21-0753 Fig S2` — axes/borders false positive (BENIGN).
- `evidence/fs_pair2_can17_vs_cir17_in39.jpg`: `CAN-17-3719 Fig S7` vs `CIR-17-0716 Fig S1` — axes/borders false positive (BENIGN).

## Fair Attribution Note

All 5 verified findings are **objective oligonucleotide sequence/labeling errors** in published Methods / Key Resources Tables (wrong gene `NANOG`→`NANOGNB`, wrong species+isoform `human Gapdh`→`mouse Gapdhs`, systemic 5-gene `mouse`→`human` primer table mislabeling, identical `Itgb3` F/R copy-paste typo, and `GAPDH`→`GAPDHS` isoform swap). They are categorized strictly as **reagent/reporting integrity errors** rather than proof of intentional data fabrication.
