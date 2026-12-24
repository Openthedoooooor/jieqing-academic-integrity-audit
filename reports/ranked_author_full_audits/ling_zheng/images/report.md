# Full-Career Legal OA Image Forensics Audit — Ling Zheng (郑凌)

- **Author:** Ling Zheng (郑凌), Wuhan University
- **ORCID:** `0000-0002-6545-4180` | **OpenAlex:** `A5100626162`
- **Verified Career Span:** 2007-2026
- **Audit Timestamp (UTC):** 2026-12-24T03:19:38Z
- **Final Image Verdict:** **0 confirmed L1 unretracted image duplications**, **0 L2**, **18/18 rendered candidate plates visually inspected and ruled BENIGN** (`0/26 = 0.00%` across scanned legal OA papers; `0/10 = 0.00%` in first/last-author scanned subset).

## 1. Strict Disambiguation
- Strictly verified **108 research articles** (2007–2026) with Wuhan University / Cell Homeostasis / Medical Research Institute affiliation, verified ORCID, or verified WHU/metabolism co-author network.
- Excluded **446 merged OpenAlex homonyms, ambiguous records, and non-articles** (including a 1994–2006 Melbourne/Monash bronchoalveolar lavage / lung allograft homonym and an IEEE computer science homonym merged into OpenAlex `A5100626162`).
- Deduplication asserted: **0 duplicate PMCIDs**, **0 duplicate DOIs**.
- Verified retracted publications: **0**.

## 2. Legal OA Asset Harvest
- Candidate OA articles evaluated: **56** (**47** with PMCID).
- Papers with harvested legal OA figures/images (HTTP 200 only; zero paywall/403 bypass): **26** (**274** raw assets).
- Skipped (no direct HTTP-200 OA tarball/PDF available): **30**.

## 3. Forensic CV Scan
- **Panels indexed:** 1672 (484 bio-like, 1607 segmented sub-panels, 65 full panels).
- **Exhaustive intra-paper pairs screened:** 39272 -> **57** deduplicated hits (**36** bio-like).
- **Cross-paper BoVW TF-IDF shortlist (`K <= 2,000`):** 2000 pairs -> **2** deduplicated hits (**2** bio-like).
- **Method:** RootSIFT + BoVW TF-IDF inverted index (K<=2000) + RANSAC partial-affine (orig + hflip; rotation-invariant) + interior HP-NCC/NCC/Grad-NCC + IoA>=0.35 self-overlap suppression.
- **Plates rendered:** **18** compact 300-DPI Inferno diffmap plates (**1.811 MB** total, strictly `< 4.5 MB`).

## 4. Visual Inspection Table (All 18 Plates)

| # | Scope | Paper A (Yr) | Paper B (Yr) | Mode | Inliers | NCC | HP-NCC | Grad-NCC | Verdict | Visual Rationale |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CROSS | PMC10614682 (2023) | PMC13473583 (2026) | hflip | 10/36 | 0.499 | 0.303 | 0.429 | **BENIGN** | Different tissues/experiments (kidney DAPI/Ki67/p-H3 vs myotube MyHC/DAPI); matched on fluorescence grid borders/font. |
| 2 | CROSS | PMC10614682 (2023) | PMC13473583 (2026) | orig | 12/28 | 0.477 | 0.012 | 0.418 | **BENIGN** | Different stains/tissues (DHE/DAPI vs F4/80/DAPI); matched on dark rectangular borders and red/blue channels. |
| 3 | INTRA | PMC10283061 (2023) | PMC10283061 (2023) | orig | 124/152 | 0.608 | 0.663 | 0.795 | **BENIGN** | Different fields/stains (ELA/LTL vs ELA/PNA); matched on repeated labels (ELA, WT, ApelaKsp, MERGE, 100 um). |
| 4 | INTRA | PMC10283061 (2023) | PMC10283061 (2023) | orig | 99/102 | 0.498 | 0.569 | 0.691 | **BENIGN** | Two distinct H&E kidney fields; matched on repeated header text (nor-NOHA+Pari). |
| 5 | INTRA | PMC9253056 (2022) | PMC9253056 (2022) | orig | 62/66 | 0.432 | 0.423 | 0.607 | **BENIGN** | Two distinct H&E fields (kidney glomerulus vs liver central vein); matched on repeated header text (HFD+Ser). |
| 6 | INTRA | PMID28992292 (2017) | PMID28992292 (2017) | orig | 37/41 | 0.646 | 0.56 | 0.799 | **BENIGN** | Two distinct colony/staining panels; matched on repeated header text (shH2A1.1). |
| 7 | INTRA | PMC10614682 (2023) | PMC10614682 (2023) | orig | 57/95 | 0.689 | 0.275 | 0.571 | **BENIGN** | I/R 3D vs UUO fluorescence grids; matched on repeated labels (DAPI, Ki67, p-H3, Merge); bright orange interior diffmap. |
| 8 | INTRA | PMC10614682 (2023) | PMC10614682 (2023) | orig | 48/87 | 0.785 | 0.461 | 0.604 | **BENIGN** | I/R 3D TUNEL/DAPI vs UUO DHE/DAPI; completely different stains matched on rectangular borders. |
| 9 | INTRA | PMC13473583 (2026) | PMC13473583 (2026) | orig | 39/45 | 0.561 | 0.481 | 0.619 | **BENIGN** | Two distinct Saline F4/80 fluorescence fields; matched on repeated header text (Saline). |
| 10 | INTRA | PMC5735157 (2017) | PMC5735157 (2017) | hflip | 9/29 | 0.839 | 0.971 | 0.971 | **BENIGN** | Two distinct Western blot panels aligned along identical 6-row black box frames (inflating HP-NCC/Grad-NCC to 0.971); all interior bands differ completely (bright yellow-orange in Inferno diffmap). |
| 11 | INTRA | PMC9253056 (2022) | PMC9253056 (2022) | orig | 39/58 | 0.585 | 0.239 | 0.512 | **BENIGN** | NC vs HFD adipose/liver H&E grids; matched on repeated header text (UtxKsp KO) and box layout. |
| 12 | INTRA | PMC10614682 (2023) | PMC10614682 (2023) | orig | 38/59 | 0.391 | 0.318 | 0.609 | **BENIGN** | I/R 21D vs UUO H&E panels; matched on repeated labels (H&E, WT/KO). |
| 13 | INTRA | PMC10614682 (2023) | PMC10614682 (2023) | orig | 14/38 | 0.825 | 0.623 | 0.691 | **BENIGN** | DHE/DAPI (WT/KO/KO+Tem) vs WT-UUO/KO-UUO; matched on repeated DHE/DAPI labels and borders. |
| 14 | INTRA | PMC7206029 (2020) | PMC7206029 (2020) | orig | 13/20 | 0.61 | 0.552 | 0.754 | **BENIGN** | H&E vs IHC panels; matched on repeated labels (Vehicle/LPS/LPS+rGSTP1). |
| 15 | INTRA | PMC10614682 (2023) | PMC10614682 (2023) | orig | 14/32 | 0.791 | 0.549 | 0.699 | **BENIGN** | DHE/DAPI vs TUNEL/DAPI; distinct nuclear patterns verified visually in diffmap, matched on borders/labels. |
| 16 | INTRA | PMC9253056 (2022) | PMC9253056 (2022) | orig | 38/84 | 0.136 | 0.411 | 0.609 | **BENIGN** | Gross liver photo vs H&E histology; matched on repeated label (UtxKsp KO+HFD). |
| 17 | INTRA | PMC10614682 (2023) | PMC10614682 (2023) | orig | 25/44 | 0.381 | 0.481 | 0.654 | **BENIGN** | alpha-SMA I/R 21D vs I/R 3D; distinct fields matched on repeated labels (WT-I/R, KO-I/R). |
| 18 | INTRA | PMC7206029 (2020) | PMC7206029 (2020) | orig | 21/41 | 0.525 | 0.448 | 0.713 | **BENIGN** | H&E vs F4/80 IHC; matched on repeated labels (Vehicle/BIX/LPS/BIX+LPS). |

## 5. Key Integrity Control Notes
- **Plate 10 (`PMC5735157`, 2017, `10.1038/s41467-017-02355-w`):** Automated border-driven high `HP-NCC`/`Grad-NCC` (`0.971`) was caused by two distinct Western blot panels sharing identical 6-row black box frames. High-resolution Inferno diffmap inspection confirmed all interior bands are completely distinct (**BENIGN**).
- **All cross-paper hits (Plates 1–2):** Distinct tissues/stains (`PMC10614682` kidney vs `PMC13473583` myotube/macrophage) matched solely on fluorescence box borders/colors (**BENIGN**).
- **Limitations:** Audit covers legal OA papers accessible via public HTTP-200 endpoints (**26/56 OA candidates**, **26/108 verified articles**). Subscription-only and non-200 publisher PDFs were strictly skipped.
