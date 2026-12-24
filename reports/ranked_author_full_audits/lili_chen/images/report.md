# Full-Career Legal OA Image Forensics Audit — Lili Chen (陈莉莉)

- **ORCID**: `0000-0002-9965-8990` | **OpenAlex**: `A5100349900`
- **Affiliation**: Union Hospital, Tongji Medical College, Huazhong University of Science and Technology (HUST)
- **Audit Date**: `2026-12-24` | **Access Policy**: Strictly legal OA only (direct HTTP-200 OA publisher PDFs + NCBI OA API + AWS S3 `pmc-oa-opendata`; **zero** paywall/403 bypasses)

## Executive Summary

| Metric | Value |
|---|---|
| Disambiguated main papers (2008–2026) | **197** (3 homonyms excluded) |
| Official editorial notices logged separately | **8** (all Corrigenda / Author Corrections) |
| Legal OA targets attempted | **121** (39 PDFs harvested, 82 unavailable / HTTP 403) |
| Papers with valid image sub-panels | **38** |
| Valid sub-panels extracted / SIFT-indexed | **700** / **683** (306 boilerplate purged) |
| Exhaustive intra-paper pairs checked | **34,293** (raw hits: 455) |
| Hflip intra-paper pairs checked | **3,000** (raw hits: 0) |
| BoVW cross-paper top-K pairs checked | **1,888** (raw hits: 5) |
| Rendered Inferno diffmap plates inspected | **35** (2.78 MB total) |
| **Confirmed L1 Image Fabrication (in harvested OA corpus)** | **0** |
| **Qualified L2 Undisclosed Reuse (in harvested OA corpus)** | **0** |
| **Suspicious / Unresolved** | **0** |

## Seed DOI Re-Verification Status

| Year | DOI | PMCID | Legal OA PDF Status | Image Forensics Result |
|---|---|---|---|---|
| 2023 | `10.1038/s41467-023-39744-3` | `PMC10333320` | Harvested (HTTP 200) | Screened clean (0 visual duplications) |
| 2024 | `10.1038/s42255-024-01057-0` | — | Harvested (HTTP 200) | Screened clean (8 top hits inspected: bar charts / Extended Data template) |
| 2023 | `10.1111/cpr.13474` | `PMC10542986` | HTTP 403 / bot-gated (not bypassed) | Not re-verifiable via legal OA PDF in this run |
| 2026 | `10.1002/advs.77447` | `PMC13634475` | HTTP 403 / bot-gated (not bypassed) | Not re-verifiable via legal OA PDF in this run |

## Visual Adjudication Breakdown (35 Inspected Plates)

- `BENIGN_NESTED_SUBCROP`: **15**
- `BENIGN_DISTINCT_BAR_CHARTS`: **6**
- `BENIGN_JOURNAL_LOGO`: **5**
- `BENIGN_SHARED_COORDINATES_FEATURE_PLOT`: **3**
- `BENIGN_SCHEMATIC_ICON`: **2**
- `BENIGN_SHARED_LABELS_DISTINCT_IMAGES`: **1**
- `BENIGN_3D_RENDER_VIEW`: **1**
- `BENIGN_CHANNEL_SPLIT_MERGE`: **1**
- `BENIGN_TIMELAPSE_OR_CHANNEL_SERIES`: **1**

All **5** cross-paper hits were publisher logos (`nature portfolio` and `Spandidos Publications`). All **30** top intra-paper hits were benign (distinct bar charts, legitimate magnified ROI insets with zero-shift alignment in `s41556-026-01896-x`, shared UMAP coordinates colored by different features, cartoon schematics, 3D viewing-angle shift, channel split/merge, or live-cell frame sequence).

## Official Editorial Notices (Logged Separately — Not Counted as New L1/L2)

- **2016** | `10.1155/2016/7692306` (`PMC5153508`) | *BioMed Research International* — Corrigendum to “The Effects of Cytokines in Adipose Stem Cell-Conditioned Medium on the Migration and Proliferation of Skin Fibroblasts In Vitro ”
- **2018** | `10.1038/s41598-018-24991-y` (`PMC5931573`) | *Scientific Reports* — Author Correction: Exosomes secreted by human adipose mesenchymal stem cells promote scarless cutaneous repair by regulating extracellular matrix remodelling
- **2019** | `10.1039/c9tb90027f` (`no PMCID`) | *Journal of Materials Chemistry B* — Correction: Bacterial cellulose–hyaluronan nanocomposite biomaterials as wound dressings for severe skin injury repair
- **2020** | `10.1038/s41598-020-63068-7` (`PMC7162983`) | *Scientific Reports* — Author Correction: Exosomes derived from human adipose mensenchymal stem cells accelerates cutaneous wound healing via optimizing the characteristics of fibroblasts
- **2021** | `10.1038/s41598-021-82225-0` (`PMC7851382`) | *Scientific Reports* — Author Correction: Exosomes secreted by human adipose mesenchymal stem cells promote scarless cutaneous repair by regulating extracellular matrix remodelling
- **2025** | `10.1016/j.biomaterials.2024.122752` (`no PMCID`) | ** — Corrigendum to "Bidirectional juxtacrine ephrinB2/Ephs signaling promotes angiogenesis of ECs and maintains self-renewal of MSCs" [Biomaterials 172 (2018) 1-13].
- **2025** | `10.1021/acsami.4c22808` (`PMC11803547`) | *ACS Applied Materials & Interfaces* — Correction to “Acceleration of Oral Wound Healing under Diabetes Mellitus Conditions Using Bioadhesive Hydrogel”
- **2026** | `10.1038/s41598-026-36531-0` (`PMC12824214`) | *Scientific Reports* — Author Correction: Exosomes derived from human adipose mensenchymal stem cells accelerates cutaneous wound healing via optimizing the characteristics of fibroblasts

## Methodology Notes

- Self-overlap suppression: `IoA >= 0.35` on same-page bounding boxes.
- Feature pipeline: RootSIFT (`nfeatures=450`), Lowe ratio `0.72`, RANSAC partial affine (`reproj=4.0 px`), pixel-wise warped NCC verification, explicit horizontal-flip pass, and TF-IDF BoVW top-K cross-paper candidate selection.
- Zero false-positive discipline: Every rendered candidate plate (`plate_01`–`plate_35`, 2.78 MB total) was directly inspected before issuing any verdict.
