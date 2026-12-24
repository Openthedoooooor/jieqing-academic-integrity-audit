# Modality 3 Image Forensics Report — Rank 135: Yan Jin (USTC)

- **Author**: Yan Jin (University of Science and Technology of China / USTC)
- **ORCID**: `0000-0002-9250-2766` | **OpenAlex**: `A5101888973`
- **Seeds**: `10.1038/s41467-024-44704-6` (`PMC10781988`, 2024, *Nature Communications*, `last/corr`) and `10.3389/fncel.2022.898346` (`PMC9337222`, 2022, *Frontiers in Cellular Neuroscience*, `last/corr`) — **both verified present and screened**.
- **Overall Image Forensics Verdict**: **CLEAN (`0` L1 / `0` L2 / `0` L3 confirmed image duplications)**.

## 1. Extreme Homonym Firewall (USTC Neuroscience vs FMMU Stomatology `金岩` & Other Homonyms)

- **Unfiltered `"Yan Jin"` queries run**: `0`
- **Anchored queries used**: ORCID `0000-0002-9250-2766` (ORCID API, EuropePMC, PubMed `[auid]`), exact full-name + USTC affiliation / `Zhi Zhang` / `Wenjuan Tao` co-author anchor, and exact seed DOIs.
- **Unique candidate PMIDs verified via PubMed EFetch XML**: `65`
- **Verified USTC Neuroscience papers**: `38` (`21` with PMCIDs)
- **Rejected homonyms purged**: `27`
  - `USTC_NON_NEURO_HOMONYM`: `10`
  - `NOT_EXACT_YAN_JIN_NAME`: `8`
  - `NO_USTC_NEURO_OR_ORCID_ANCHOR`: `8`
  - `FMMU_STOMATOLOGY_OR_DENTAL_HOMONYM`: `1`

## 2. Clean Denominators

| Subset | `pre-2022` | `2022–2026` | `last/corr` | `first` | `middle` | Total |
|---|---:|---:|---:|---:|---:|---:|
| Verified corpus | 16 | 22 | 13 | 4 | 21 | **38** |
| With PMCID | 8 | 13 | 6 | 3 | 12 | **21** |
| Harvested OA figures screened | 6 | 10 | 5 | 3 | 8 | **16** |

> 5 verified PMCIDs (`PMC10310783`, `PMC12644522`, `PMC13389610`, `PMC5563751`, `PMC7020652`) had no accessible native figure images or embedded PDFs harvested in the AWS S3 pass (embargoed/non-OA-media) and are transparently excluded from the image-screened denominator.

## 3. 2-Stage CV Screening & Mandatory High-Res Visual Gate

- **Panels indexed**: `681` (`679` feature-extracted, `2` skipped low texture)
- **Exhaustive intra-paper pairs checked**: `16639`
- **Cross-paper pairs screened (Stage 1 dihedral dHash + Bio-HP-NCC)**: `230181` (`232` Stage 2 RootSIFT/RANSAC verified)
- **CV candidates flagged**: `77` (`32` `intra_paper_cross_fig`, `45` `intra_figure`, `0` `cross_paper`)
- **Comparison plates rendered & visually inspected locally via `read_file` (`MediaResolution=high`)**: **`26` / `26`**
- **Confirmed findings**: **`0` L1 / `0` L2 / `0` L3**

## 4. Noteworthy Benign Observations (0% FP Control)

1. **`PMC9754001` (`10.1172/jci158742`, JCI 2022, `first` author, Plate 01)**: CV scored `0.988` (`173` inliers) between `jci-132-158742-g152` and `jci-132-158742-g157`. JATS XML confirms `g152` is the `<fig>` summary schematic in `<floats-group>` and `g157` is the `<abstract abstract-type="graphical">` graphical abstract export of the same schematic diagram (**benign publisher export duplication**).
2. **`PMC8219131` (`10.1371/journal.pbio.3001297`, PLOS Biol 2021, `first` author, Plate 23)**: CV scored `0.820` (`195` inliers) between `pbio.3001297.s004_s1` and `s2`. Visual gate confirms a **legitimate split-channel vs merge overlay** (`EGFP` green vs `EGFP + DAPI` merge).
3. **`PMC8367090` (`10.1016/j.pneurobio.2020.101790`, *Prog Neurobiol* 2020, `middle` author, Plates 11 & 16)**: Underlying cortical slices and zoomed-in cells are completely distinct (diffmap bright everywhere, **no duplication**). Minor benign labeling observation: Fig 4 `AAV-MeCP2` displays swapped color labels relative to Fig 3 (`MeCP2` blue / `DAPI` green vs `MeCP2` green / `DAPI` blue).
4. **All remaining plates (`02–10, 12–15, 17–22, 24–26`)**: Standard mouse brain atlas/viral-injection schematic templates (`PMC13123803`, `PMC11430459`), distinct plots/bar charts/scatterplots (`PMC9879607`, `PMC8367090`, `PMC9341061`, `PMC9734469`, `PMC4828664`), or distinct immunofluorescence fields with matching grid labels (`PMC9734469`).

## 5. Live Crossref Notice Check

- Checked all **16** harvested OA papers against Crossref API: **`0` retractions, `0` errata, `0` expressions of concern**. (`PMC8219131` has a benign `new_version` publisher metadata update dated `2021-06-22` on the same DOI.)
