# Modality 3: Legal OA Image Forensics — Rank 70: Hui Xie (谢辉)

- **Affiliation**: Xiangya Hospital, Central South University (中南大学湘雅医院)
- **Anchors**: ORCID `0000-0002-8526-2637`, OpenAlex `A5100625912`
- **Audit Date**: 2026-12-24
- **Compute**: Remote server R2 (`OMP_NUM_THREADS=4`, 4-worker cap)

## 1. Corpus Disambiguation & Homonym Guardrail

- EuropePMC `AUTHORID:"0000-0002-8526-2637"`: **149** works returned.
- Strict CSU/Xiangya affiliation filter: **139** anchored works retained; **10** non-CSU/Xiangya homonyms purged.
- **Prior notices (segregated & excluded from new-hit denominators)**:
  - **1 Retracted paper** (+ Retraction Note): *Nature Communications* 2022 (`10.1038/s41467-022-29191-x` / `PMC8933454`, last author) — retracted in 2026 (`10.1038/s41467-026-77218-4` / `PMC13522574`).
  - **1 Erratum**: *Theranostics* 2021 (`10.7150/thno.67227` / `PMC8581425`, middle author) for `10.7150/thno.47408` / `PMC7797673`.

## 2. Exact Clean Denominators

| Metric | Count |
|---|---:|
| Unique non-retracted / non-erratum PMCID papers | **61** (`28` last, `3` first, `30` middle) |
| Legal OA PDFs downloaded & screened (100% of EuropePMC OA subset) | **56 / 61 (91.8%)** |
| Native-DPI embedded PDF images extracted | **567** |
| Sub-panels segmented | **3,644** (`2,308` continuous-tone photo panels) |
| Stage 1 D4 pHash + 16×16 patch cosine + intra-paper SIFT candidates | **1,502** |
| Stage 2 verified CV pairs (all modes) | **1,012** |
| Clean non-overlapping SIFT-RANSAC pairs | **718** |
| Cross-paper non-logo SIFT-RANSAC hits | **0** |
| Evidence plates rendered & visually inspected (`read_file`, high-res) | **34 / 34** |
| **New unretracted verified image duplication hits (`L1`/`L2`)** | **0 / 56** |
| **Clean rate** | **56 / 56 = 100.0% CLEAN** |

## 3. Visual Adjudication of All 34 Candidate Plates (0% FP Gate)

All 34 rendered evidence plates (`plates/plate_01_*.jpg` – `plates/plate_34_*.jpg`) were visually inspected locally at high resolution via `read_file`:

- **Publisher covers/logos (2 plates)**: `plate_23` (*Bioactive Materials* cover), `plate_30` (*Theranostics* Ivyspring logo).
- **MDPI PDF page-continuation artifact (2 plates)**: `plate_01`, `plate_02` (`PMC9687324` — verified via PyMuPDF that the PDF repeats identical full-figure image objects across page breaks on pages 7/8, 9/10, 11/12, 14/15, 15/16).
- **Split-channel IF / EDX elemental mapping (5 plates)**: `plate_16`, `plate_24` (Ti vs Ba EDX), `plate_25`, `plate_26`, `plate_29`.
- **Schematics, graphical abstracts, arrows, & 3D renders (7 plates)**: `plate_03`, `plate_04`, `plate_17`, `plate_19`, `plate_22`, `plate_31`, `plate_32`.
- **Text-label SIFT matches on distinct images (7 plates)**: `plate_05`, `plate_06`, `plate_07`, `plate_08`, `plate_14`, `plate_18`, `plate_20`.
- **Bar-chart axes / legend boxes with distinct data (10 plates)**: `plate_09`, `plate_10`, `plate_12`, `plate_13`, `plate_15`, `plate_21`, `plate_27`, `plate_28`, `plate_33`, `plate_34`.
- **Multi-panel layout grid (1 plate)**: `plate_11` (`PMC9189667`, distinct microscopy images inside identical layout grid).

**Total**: `2 + 2 + 5 + 7 + 7 + 10 + 1 = 34` plates inspected — **0 verified new image manipulations or duplications**.

## 4. Notes

- This audit covers the legally accessible open-access subset (`56/61` PMCIDs; `5` non-OA PMCIDs were not bypassed).
- The 2022 *Nature Communications* retraction (`PMC8933454`) is segregated as a prior journal notice and is not counted as a new discovery.
