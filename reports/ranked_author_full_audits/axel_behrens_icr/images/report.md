# Modality 3: Legal OA Image Forensics — Axel Behrens (Rank 143 / Overall 145)

- **Subject**: Axel Behrens (The Institute of Cancer Research [ICR] London & Imperial College London; formerly The Francis Crick Institute & CRUK LRI)
- **Identifiers**: ORCID `0000-0002-1557-1143`, OpenAlex `A5047482056`
- **Seeds**: `10.1038/s41586-024-07620-9` (*Nature* 2024, `PMC11254748`, `UK_SYSU_China_collab`, `middle`), `10.1038/s41586-025-09574-y` (*Nature* 2025, `PMC12675285`, `UK_SYSU_China_collab`, `last_or_corr`)
- **Result**: **`0` confirmed unflagged duplications/manipulations (`L1=0`, `L2=0`, `L3=0`)**.

## 1. Clean Denominators & Disambiguation
EuropePMC core JSON (`AUTHORID` ORCID + affiliation + `pubType` + `authorList`) yielded 148 unique records (OpenAlex & PubMed EFetch returned HTTP 429 on shared R2 exit):
- **Verified non-notice articles**: **129** (`UK_ICR_Crick_CRUK_solo`: 107; `UK_SYSU_China_collab`: 9; `UK_other_China_collab`: 4; `IMP_Vienna_Early`: 9)
- **Verified PMCID OA articles**: **86** (`UK_ICR_Crick_CRUK_solo`: 73; `UK_SYSU_China_collab`: 6; `UK_other_China_collab`: 3; `IMP_Vienna_Early`: 4)
  - By year stratum: `2022–2026`: 16 | `pre-2022`: 70
  - By author role: `middle`: 44 | `last_or_corr`: 37 | `first`: 5
- **Rejected homonyms/unanchored**: **12**
- **Publisher notices in EuropePMC**: **7** records (1 Retraction Note + 1 Retracted Publication pair + 5 Published Errata; details below)

## 2. AWS S3 Legal OA Harvest & 2-Stage CV Screening (R2)
- **Papers attempted**: 55 prioritized PMCID papers
- **Papers with harvested figures**: 39 (38 `s3_native_fig`, 1 `s3_pdf_raster`) — **342 native-res OA figures**
- **Papers with extracted panels**: 38 (`UK_ICR_Crick_CRUK_solo`: 32; `UK_SYSU_China_collab`: 4; `UK_other_China_collab`: 2; `2022–2026`: 11; `pre-2022`: 27; `middle`: 23; `last_or_corr`: 15)
- **Subpanels extracted**: 1,682 (1,515 bio-image panels input; **1,421 bio panels with RootSIFT features** across 37 screened papers)
- **Seeds harvested**:
  - `PMC11254748` (*Nature* 2024): 14 native figures / 69 subpanels
  - `PMC12675285` (*Nature* 2025): 15 native figures / 167 subpanels
- **Pairs screened**: 41,228 intra-paper pairs + 537 cross-paper shortlisted pairs (dHash + dihedral + HP-NCC -> RootSIFT + RANSAC homography)
- **CV candidates flagged**: 134 (`intra_figure`: 108; `intra_paper_cross_fig`: 23; `cross_paper`: 3; by arm A: `UK_ICR_Crick_CRUK_solo`: 101, `UK_SYSU_China_collab`: 21, `UK_other_China_collab`: 12)

## 3. Mandatory High-Res Local `read_file` Visual Gate (`24/24` Plates Inspected)
All **24** top diagnostic plates (covering **all 3** `cross_paper`, top **8** `intra_paper_cross_fig`, and top **13** `intra_figure` candidates including both *Nature* seeds) were inspected via local high-res `read_file`:
- **Cross-paper (#1–#3)**: All 3 have `0` SIFT inliers and represent unrelated assay grids (`HP-NCC` grid-line false positives).
- **Intra-paper cross-fig (#4–#11)**: Graphical abstract duplicates (`PMC4877566`, `PMC8577827`), shared mouse-genetics construct schematic templates (`PMC5668631`), and distinct dose-response bar charts (`PMC8553340`, `0` inliers).
- **Intra-figure (#12–#24)**: Declared split-channel immunofluorescence overlays (`PMC8577827`, `PMC4136739`, `PMC12675285` *Nature* 2025), structural comparisons (`PMC6541627` HIV Env trimers; `PMC11254748` *Nature* 2024 Acetyl-CoA vs Lactyl-CoA docking), and distinct bar-plot rows (`PMC8553340`).

**Confirmed unflagged image issues**: `0` (`L1=0`, `L2=0`, `L3=0`).

## 4. Known Publisher Notices (Already Flagged in EuropePMC)
| Year | Journal | Notice DOI | Type | Arm | Behrens Role |
|---|---|---|---|---|---|
| 2026 | *Nature* | `10.1038/s41586-026-10104-7` | Retraction Note (for `10.1038/s41586-023-05771-9`) | `UK_ICR_Crick_CRUK_solo` | middle (36/51) |
| 2026 | *Oncogene* | `10.1038/s41388-026-03883-w` | Published Erratum | `UK_ICR_Crick_CRUK_solo` | middle (11/15) |
| 2025 | *Front. Cell Dev. Biol.* | `10.3389/fcell.2025.1672461` | Published Erratum | `UK_SYSU_China_collab` | middle (13/15) |
| 2022 | *Hum. Mol. Genet.* | `10.1093/hmg/ddac044` | Published Erratum | `UK_ICR_Crick_CRUK_solo` | middle (4/6) |
| 2019 | *Acta Neuropathol. Commun.* | `10.1186/s40478-019-0835-y` | Published Erratum | `UK_ICR_Crick_CRUK_solo` | middle (15/16) |
| 2016 | *Oncogene* | `10.1038/onc.2015.500` | Published Erratum | `UK_ICR_Crick_CRUK_solo` | last_or_corr (14/14) |
