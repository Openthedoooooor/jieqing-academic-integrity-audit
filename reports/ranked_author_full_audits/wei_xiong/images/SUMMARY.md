# Modality 3: Legal OA Image Forensics — Rank 85: Wei Xiong (熊伟, USTC)

- **ORCID**: `0000-0002-1585-3749` | **OpenAlex**: `A5079895756`
- **Affiliation Anchor**: Division of Life Sciences and Medicine, University of Science and Technology of China (USTC), Hefei (neurobiology, single-cell mass spectrometry/metabolomics, glycine/cannabinoid receptors, pain/memory/aging).
- **Homonym Guardrail**: Purged **90** non-target/ambiguous records (including Tsinghua `Wei Xiong` / `熊巍`, CSU/Xiangya `Wei Xiong` / `熊炜`, and engineering/materials homonyms).

## Clean Denominators
| Metric | Count |
| --- | ---: |
| Clean disambiguated corpus | 67 |
| With PMCID | 32 |
| Legal OA papers retrieved from AWS `pmc-oa-opendata` S3 (native figures) | 18 |
| Raw figure files downloaded | 122 |
| Valid full figures indexed | 121 |
| Segmented rich sub-panels indexed | 445 |
| Total CV candidates (intra-fig / intra-paper / cross-paper) | 83 |
| Evidence plates rendered (top 18 + all 6 cross-paper hits) | 24 |
| Visually inspected locally via `read_file` (high resolution) | 24 / 24 |
| **Visually verified image-manipulation / duplication hits** | **0** |
| Benign publisher/PMC packaging duplicate assets | 1 (`PMC12635961`) |

## Visual Verification Outcome
All 24 rendered candidate plates (`plates/plate_01_...jpg` through `plates/plate_24_...jpg`) were inspected individually at high resolution:
- **0 confirmed image duplications or manipulations** (0% false positive rate enforced).
- **Plates 01, 02, 18** (`PMC12635961`, *Bioconjugate Chemistry* 2025): Same full figure stored under distinct ACS/PMC asset filenames (`bc5c00418_0001/0007/0009.jpg`) — benign repository packaging duplicate.
- **Plates 03, 13** (`PMC13010135`, *NAR* 2026): Rotated y-axis label match / bar-chart style template with distinct data.
- **Plates 04, 05, 07, 10, 11** (`PMC11938157`, *JBC* 2025): Repeated workflow schematics and plot templates comparing distinct conditions (POD3 vs POD14, Sham vs SNI, PtdCho vs ChoP).
- **Plates 06, 08, 09, 16** (`PMC8568936`, *Nat Commun* 2021): Reused cartoon mouse icons, repeated IF grid labels/arrows, and multi-channel `Glutamate` vs `Merged` overlay.
- **Plates 12, 14** (`PMC11106304`, *Cell Discovery* 2024): Rotated x-axis label and RIP-qPCR bar-chart template across `NEAT1` vs `18S` controls.
- **Plate 15** (`PMC7803741`, *Nat Commun* 2021): Legitimate structural superimposition view of `GABARAPL1/γ2-GIM`.
- **Plate 17** (`PMC11452707`, *Nat Commun* 2024): Reused cartoon mouse schematic icon.
- **Plates 19–24** (`PMC10248534` *JBC* 2023 vs `PMC11938157` *JBC* 2025): All 6 cross-paper SIFT matches driven by *JBC* panel-letter typography (`A–F`) and standard mouse clipart.

## Live Errata / Retractions Check (Crossref, 67 Clean DOIs)
Four verified **Wei Xiong (USTC)** publication clusters carry publisher post-publication notices:
1. **RETRACTION + ERRATUM** — `10.1016/j.bja.2019.06.024` (*British Journal of Anaesthesia*, 2019; *Dou M, ..., Zou G, ..., Xiong W, He S, Zhang Y*, Key Laboratory of Brain Function and Disease, USTC): Retraction (`2019-10-01`) and Erratum `10.1016/j.bja.2026.08.003` (`2026-09-01`).
2. **AUTHOR CORRECTION** — `10.1038/s42255-022-00633-6` (*Nature Metabolism*, 2022; *Zou G, ..., Zhang L, Xiong W*, ORCID-linked USTC): Correction `10.1038/s42255-026-01602-z` (`2026-09-04`).
3. **TWO AUTHOR CORRECTIONS** — `10.1038/s41589-023-01528-7` (*Nature Chemical Biology*, 2024; ORCID-linked co-author): Corrections `10.1038/s41589-024-01566-9` (`2024-02-05`) and `10.1038/s41589-026-02146-9` (`2026-01-26`).
4. **AUTHOR CORRECTION** — `10.1038/s43018-025-00984-5` (*Nature Cancer*, 2025; First Affiliated Hospital of USTC): Correction `10.1038/s43018-025-01043-9` (`2025-08-04`).

## Hygiene
- All bulky temporary raw figures/PDFs/XML/panel crops removed from R2 (`8.3 MB` remaining).
- All local JSON/MD reports verified free of remote home-directory paths and raw email addresses.
