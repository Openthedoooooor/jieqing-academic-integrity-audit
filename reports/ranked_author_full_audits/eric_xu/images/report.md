# Full-Career Legal OA Image Forensics Audit — H. Eric Xu (Batch 9 #3, R43)

- **Target Author**: H. Eric Xu (Huaqiang Eric Xu / 徐华强)
- **Identity Pins**: ORCID `0000-0002-6829-8144` | OpenAlex `A5052217844`
- **Affiliations**: Shanghai Institute of Materia Medica, CAS (SIMM CAS) / Nanjing University of Chinese Medicine (NJUCM) / Van Andel Research Institute (historical)
- **Legal OA Policy**: Strictly public legal Open Access only (`pmc-oa-opendata` AWS S3, EuropePMC OA, direct HTTP-200 publisher OA PDFs). Paywalls / HTTP-403 skipped (`26` skipped).

## Corpus & Harvest Coverage

| Metric | Count |
|---|---:|
| ORCID-verified career corpus (1995–2026) | **362** |
| Papers with PMCID | 253 |
| Legal OA candidates | 303 |
| Purged homonyms (ORCID-pinned EuropePMC corpus) | 0 |
| Seed Source Data DOIs included (`s41467-022-33851-3`, `s41467-026-71455-3`, `s41594-026-01806-7`) | 3 / 3 |
| Bounded legal OA harvest attempted | 120 |
| **Papers legally harvested** | **74** |
| — Papers with AWS S3 native figures | 62 |
| — Papers with legal OA PDF | 72 |
| — Direct Nature HTTP-200 OA PDFs | 3 |
| — HTTP-403 strictly skipped | 26 |

## Extraction & Matching Summary

| Metric | Count |
|---|---:|
| Papers extracted | 74 |
| Total panels extracted (white-gutter split + PDF rasters) | **1,567** |
| — `ribbon_or_diagram` | 700 |
| — `mixed_photo` | 359 |
| — `plot_or_fsc` | 298 |
| — `wet_lab_gray` | 188 |
| — `fluor_microscopy` | 17 |
| — `cryo_em_grid` | 5 |
| Intra-paper pairs checked (RootSIFT + RANSAC + NCC) | 23,109 |
| Intra-paper raw hits | 152 |
| Cross-paper BoVW shortlist checked (`K <= 2,000`) | 2,000 |
| Cross-paper raw hits | 18 |
| **Total raw hits** | **170** |
| **Top prioritized plates rendered & visually inspected** | **32 / 32** |

## Visual Adjudication (0% False Positive Structural Biology Guardrail)

Every single one of the **32 rendered side-by-side + Inferno diffmap plates** was visually inspected prior to adjudication:

- **Confirmed L1 image duplication / manipulation hits**: **0**
- **Confirmed L2 image concerns**: **0**
- **Benign / structural-biology false positives filtered**: **32 / 32**
  - **23** structural biology 3D ribbon models, binding-pocket surface views, electron/cryo-EM density maps, overview-vs-zoom crops, and schematic construct diagrams
  - **4** plot / dose-response / legend template overlaps (`PMC5656587`, `PMC11021478`, `PMC4822341`)
  - **2** longitudinal infrared thermal time-course captures of the same living plants (`PMC5662759`: 1 d vs 2 d vs 3 d)
  - **2** same-figure microscopy channel/stain splits of the exact same field of view (`PMC5270246`, `srep41487-f4`)
  - **1** distinct wet-lab SDS-PAGE uncropped gel pair (`PMC8604728`: `CCKAR-Gq` MOESM3 vs `CCKAR-Gi` MOESM5 — matched solely on shared MW ladder bands and `CCKAR-G` header label; distinct gel lanes, band profiles, and backgrounds)

## Limitations

- This audit covers the **74 legally harvested OA papers** (62 with native S3 figures, 72 with OA PDFs) prioritized from the 362-paper ORCID-verified career corpus. Closed-access papers (`103` non-OA) and HTTP-403 publisher endpoints (`26`) were strictly skipped in compliance with legal-OA rules.
- All heavy downloads, panel extractions, SIFT/BoVW matching, and plate rendering ran exclusively on remote compute; only compact JSON summaries, markdown report, and 32 compressed JPEG plates (`2.07 MB` total) were synced locally.
