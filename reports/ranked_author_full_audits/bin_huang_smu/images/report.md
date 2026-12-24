# Modality 3 Image Forensics Report — Rank 145 (`overall_rank 147`): Bin Huang (`黄斌`, SMU)

- **Institution**: Academy of Orthopedics / Department of Orthopedics, The Third Affiliated Hospital of Southern Medical University (SMU)
- **ORCID**: `0000-0001-6295-6647` | **OpenAlex**: `A5087113049`
- **Seeds**: `10.1038/s41467-026-68399-z` (`PMC12909930`, OA, **clean**) & `10.1038/s43587-022-00285-x` (non-OA, 2 Author Corrections)
- **Headline Verdict**: **POSITIVE (2 uncorrected verified findings + 1 official image-duplication retraction + 2 official image-related author corrections)**

## 1. Extreme Homonym Firewall & Clean Denominators
Because `"Bin Huang"` is ultra-common in China, the corpus was anchored strictly on ORCID `0000-0001-6295-6647` plus PubMed EFetch XML requiring exact full name AND SMU Third Affiliated Hospital / Academy of Orthopedics affiliation (`76` candidates fetched -> **`46` homonyms purged** -> **`26` verified papers**, `2014-2026`).

| Subset | Total | `pre-2022` | `2022-2026` | `last/corr` | `middle/first` |
|---|---:|---:|---:|---:|---:|
| Verified corpus | 26 | 19 | 7 | 2 | 24 |
| Legal OA screened (AWS S3) | 15 | 10 | 5 | 1 | 14 |

- **Harvest**: `16` PMCID papers targeted; **`15` harvested** (`134` native figures, `720` segmented panels, `694` feature-extracted); `1` unavailable (`PMC6689118`, retracted in 2023, only 3 non-figure metadata keys in S3).
- **2-Stage CV Screening (R2, `OMP_NUM_THREADS=4`)**: `18,315` intra-paper pairs + `240,471` cross-paper Stage-1 pairs (`350` Stage-2 checked) -> `129` raw CV candidates -> `26` top plates + `10` targeted microscopy plates + native-DPI full-figure checks inspected locally via high-res `read_file`. `34` false positives rejected (axis/text crops, flow-cytometry templates, different fluorescence channels, bar plots, magnification inset, shared table column).

## 2. Confirmed Uncorrected Findings (`0%` FP Visual Gate)

### `BH-M3-01` — **`L1` Uncorrected Intra-Figure Shifted Duplication** (`PMC6382712`, *Cancer Med* 2019)
- **DOI**: `10.1002/cam4.1955` | **PMID**: `30652414` | **Bin Huang role**: middle author (`11 / 12`)
- **Location**: Figure 2F (`CAM4-8-761-s002.tif`, native `4961x2411`, HOS wound-healing `0h` row)
- **Panels**: **`up-ctrl` (0h)** (`x=12, y=1323`) vs **`sh-RNA2` (0h)** (`x=1827, y=1323`)
- **Visual & Diffmap Verification**: Two distinct experimental groups (overexpression control vs knockdown `sh-RNA2`) show **pixel-identical cell monolayers and scratch debris** in the 4x Inferno diffmap (**`158` SIFT inliers**; pure dark purple/black across both cell margins, only the slightly shifted vertical black boundary lines light up orange), with vertical recrop/translation and the scale bar cropped off `sh-RNA2`.
- **Live Notice Check**: PubMed `CommentsCorrections: []`; Crossref `update-to: None`, `updated-by: None`.
- **Evidence Plates**: `plates/extra_10_PMC6382712_CAM4-8-761-s002_vs_CAM4-8-761-s002.jpg`, `plates/verify_s002_full.jpg`, `plates/verify_s002_bottom.jpg`.

### `BH-M3-02` — **`L2/L3` Undisclosed Cross-Figure Reuse with Anatomical Label Mismatch** (`PMC7381095`, *Clin Interv Aging* 2020)
- **DOI**: `10.2147/cia.s254885` | **PMID**: `32764906` | **Bin Huang role**: middle author (`7 / 10`)
- **Location**: **Figure 1C** (`Sham`, caption: *"TRAP staining of **distal femur** from Sham and OVX mice"*) vs **Figure 4A** (`Sham`, caption: *"TRAP staining of **tibia sections** from OVX mice..."*)
- **Visual & Caption Verification**: Exact same representative `Sham` micrograph reused with wider left marrow crop in Fig 4A (`37` SIFT inliers, `hp_ncc=0.805`). Quantitative bar charts Fig 1D and Fig 4B share the same `Sham` value (~15.5 N.OC/B.Pm), so this reflects undisclosed reuse of a shared control image **combined with an inconsistent anatomical site caption** (femur vs tibia). `OVX` (Fig 1C) and `OVX+Veh` (Fig 4A) are distinct images.
- **Live Notice Check**: PubMed `CommentsCorrections: []`; Crossref `update-to: None`, `updated-by: None`.
- **Evidence Plates**: `plates/plate_05_intra_paper_cross_fig_PMC7381095_PMC7381095.jpg`, `plates/CIA-15-1201-g0001.jpg`, `plates/CIA-15-1201-g0004.jpg`.

## 3. Official Published Image Notices in Verified Corpus
1. **RETRACTED (2023-03-28)** — `10.2147/dddt.s208458` (`PMC6689118`, *Drug Des Devel Ther* 2019; retraction `10.2147/dddt.s414031` / `PMC10066626`): *Figure 4C Oil Red O Ctrl duplicated with Figure 6D Oil Red O OG+ICG-001*.
2. **Author Correction (2023-10-19)** — `10.1038/ncomms13885` (`PMC5171795`, *Nat Commun* 2016; correction `10.1038/s41467-023-42299-y` / `PMC10587127`): shifted field views in Fig 5b, Fig 7a, and Supp Fig 8a.
3. **Correction (2023-07-20)** — `10.1038/s41413-022-00204-1` (`PMC8901653`, *Bone Res* 2022; correction `10.1038/s41413-023-00276-7` / `PMC10359267`): mistakenly pasted representative micro-CT images in Fig 1a, 6k, 2d, 3b plus axis/label errors.
4. **Paywalled Seed** — `10.1038/s43587-022-00285-x` (*Nat Aging* 2022, non-OA): carries 2 published Author Corrections (`10.1038/s43587-023-00458-2`, Aug 2023; `10.1038/s43587-026-01199-8`, Aug 2026).

## 4. Attribution Fairness Note
Both newly identified uncorrected findings (`PMC6382712` pos `11/12`, `PMC7381095` pos `7/10`) and the prior official notices occurred in collaborative multi-author publications where Bin Huang served as a middle co-author (overlapping with the Xiaochun Bai lab at SMU). No finding should be individually attributed to a single middle author without raw-data provenance review.
