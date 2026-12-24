# Modality 3 Image Forensics Report — Bin Zhang (`张兵`, Tianjin University)

- **Rank**: 95
- **Identity Anchor**: ORCID `0000-0003-0542-1819` | OpenAlex `A5100667648` | Department of Chemistry / Institute of Molecular Plus, Tianjin University (`天津大学理学院化学系`)
- **Seed DOIs**: `10.1038/s41467-025-65333-7` (`PMC12644465`), `10.1038/s41467-026-71016-8` (`PMC13187258`)
- **Overall Verdict**: **CLEAN (`0` confirmed L1/L2 image duplications or manipulations across `22/22` legal OA papers)**

## Exact Clean Denominators

| Metric | Count |
|---|---:|
| ORCID-anchored career DOIs inspected | 142 |
| Biomedical / clinical / Mount Sinai / Jiangsu Univ homonyms admitted | 0 |
| Legal OA papers harvested & screened (`PMCID`-anchored, 2017–2026) | **22 / 22 (100.0%)** |
| Raw figure files downloaded (legal Nature HTTP-200 + AWS S3 `pmc-oa-opendata`) | 168 |
| Nature HTML related-article sidebar thumbnails purged | 44 |
| **Clean own-article figures screened** | **124** |
| Micrograph-classified sub-panels extracted | 173 |
| Panel pairs compared (RootSIFT + RANSAC + HP-NCC + ECC + pHash) | **14,878** (`864` intra-paper, `14,014` cross-paper) |
| Raw automated CV candidates | 30 (`3` sidebar hits purged, `6` EDS-like auto-flagged) |
| **Own-article candidate plates visually verified locally (`read_file`, `high`)** | **21 / 21** |
| Confirmed L1 / L2 image integrity violations | **0** |

### Journal Breakdown (22 Legal OA Papers)
- *Nature Communications*: 16 (including both seed papers `PMC12644465` and `PMC13187258`)
- *National Science Review*: 2 (`PMC8288891`, `PMC8291439`)
- *PNAS*: 1 (`PMC10193929`)
- *ACS Central Science*: 1 (`PMC10823507`)
- *Science Advances*: 1 (`PMC8865775`)
- *Chemical Science*: 1 (`PMC5426437`)

## Visual Verification Summary (`0%` FP Gate)

Every single shortlisted own-article plate (`21/21`) was inspected locally at high resolution (`ImageOptions.MediaResolution="high"`):

- **Cross-paper candidate (`plate_024_cross_paper.jpg`)**: `PMC13187258` Fig. 6 vs `PMC12644465` Fig. 6 — **BENIGN**. Distinct vector electrolyzer schematics (`Cathode / Redox reservoir / Anode` vs `Anode / Cathode` stack) matched on vertical lines and text labels.
- **Same-figure copy-move (`plate_003`, `plate_004`)**: **BENIGN**. Repeated word `"Substrate"` (`PMC7343827` Fig. 1) and repeated hydrated `K+` cartoon (`PMC8865775` Fig. 5).
- **Same-figure overlapping SEM (`plate_006`)**: **BENIGN (segmenter self-overlap)**. Both crops point to the exact same single `"After 65 hours"` SEM micrograph in `PMC11986004` Fig. 2 (`[973,612,277,208]` vs `[982,612,266,208]`, 96% bbox overlap).
- **Remaining 17 same-figure plates (`plate_007`–`023`)**: **BENIGN**. Repeated 3D crystal-slab schematics (`PMC11986004` Fig. 1), DFT charge-density/adsorption models (`PMC12644465` Fig. 2, `PMC11246534` Fig. 6, `PMC9458668` Fig. 1), contour plot slice (`PMC12215402` Fig. 3), flow-channel schematic (`PMC9481544` Fig. 4), charge/discharge redox diagram (`PMC13187258` Fig. 6), mismatched scale-bar micrographs (`50 nm` TEM vs `500 nm` SEM in `PMC9458668` Fig. 1), and a legitimate `0 h` vs `5 h` electrolysis time-series photograph (`PMC8288891` Fig. 4).

## Live Crossref Notice Check (22 DOIs)
- **Retractions / Expressions of Concern**: **0**
- **Existing Publisher Correction**: **1** — `10.1038/s41467-025-65333-7` (`PMC12644465`) has a published Correction `10.1038/s41467-026-78134-3` dated `2026-09-25`.
