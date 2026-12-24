# Modality 3: Legal OA Image Forensics — Rank 105: Guoliang Qing (`卿国良`)

- **ORCID**: `0000-0002-7892-2860` | **OpenAlex**: `A5086942958`
- **Institution**: Medical Research Institute, Wuhan University (formerly University of Pennsylvania)
- **Seed DOIs**: `10.1038/s41467-021-27609-6` (`PMC8748958`, 2022, WHU_China, last/corresponding), `10.1038/s41467-024-46572-6` (`PMC10944511`, 2024, WHU_China, last/corresponding)
- **Final Image Forensics Verdict**: **CLEAN** (`17/17 = 100.0% CLEAN`)

## 1. Corpus & Era/Role Breakdown

| Metric | Count |
|---|---:|
| Verified career corpus (EuropePMC core + ORCID + seed lock) | 53 |
| Papers with PMCID (`inEPMC=Y`) | 30 |
| Legally Open Access (`isOpenAccess=Y` in EuropePMC) | 17 |
| Harvested via `pmc-oa-opendata.s3.amazonaws.com` (`list-type=2`) | **17 papers / 105 native-DPI images** |
| Remaining non-OA / author-manuscript / embargoed (not bypassed) | 20 |

- **Corpus Era Split**: `{"WHU_China": 37, "Other_China": 3, "UPenn_US": 4, "UPenn_US_inferred": 9}`
- **Corpus Role Split**: `{"last_corresponding": 17, "middle": 15, "co_senior": 12, "first_author": 9}`
- **Audited OA Era Split (n=17)**: `{"WHU_China": 17}` (all 13 UPenn/non-OA PMCIDs were not in `pmc-oa-opendata` and were not bypassed)
- **Audited OA Role Split (n=17)**: `{"last_corresponding": 9, "co_senior": 5, "middle": 3}`
- **Audited OA Year Split (n=17)**: `{"2015": 1, "2016": 1, "2017": 1, "2018": 2, "2020": 1, "2021": 2, "2022": 1, "2023": 4, "2024": 2, "2025": 2}`

## 2. Two-Stage CV Screening Summary

- **Stage 1A (Within-figure & cross-figure ORB + native-DPI template NCC)**:
  - Scanned: **17 papers / 105 images**
  - Candidates (`NCC >= 0.85`): 23
  - Textured high-NCC plates rendered & inspected (`NCC >= 0.88`, `white_frac < 0.80`): **11**
- **Stage 1B (Cross-paper SIFT + within-figure rotation/scale-invariant SIFT + flip/180° NCC)**:
  - Cross-paper hits: 2 (both low-NCC `< 0.41` chart/text artifacts, `0` plates triggered)
  - Within-figure SIFT hits: 63 (`3` plates rendered at `NCC >= 0.80`)
- **Stage 2 (Mandatory Local High-Res Visual Gate, `MediaResolution="high"`)**:
  - **14 / 14** rendered comparison plates visually inspected locally via `read_file`.
  - **Confirmed `L1` raster duplications**: **0**
  - **Confirmed `L2` image anomalies**: **0**
  - **Live Crossref `updated-by` notices among 17 audited papers**: **1**

## 3. Visually Inspected Plates (All 14 Ruled `BENIGN_FP`)

| Detector | Paper | Fig 1 vs Fig 2 | NCC | Matches | Verdict | Reason |
|---|---|---|---:|---:|---|---|
| `ORB+native_NCC` | `PMC5541711` | `oncsis201759f4.jpg` vs `oncsis201759f4.jpg` | 0.9479 | 134 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC5541711` | `oncsis201759f4.jpg` vs `oncsis201759f4.jpg` | 0.9479 | 115 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC5541711` | `oncsis201759f4.jpg` vs `oncsis201759f4.jpg` | 0.9400 | 63 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC5541711` | `oncsis201759f7.jpg` vs `oncsis201759f7.jpg` | 0.9343 | 117 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC5541711` | `oncsis201759f7.jpg` vs `oncsis201759f7.jpg` | 0.9343 | 114 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC4747359` | `oncotarget-06-40655-g006.jpg` vs `oncotarget-06-40655-g006.jpg` | 0.9295 | 126 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC4747359` | `oncotarget-06-40655-g006.jpg` vs `oncotarget-06-40655-g006.jpg` | 0.9292 | 123 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC5541711` | `oncsis201759f6.jpg` vs `oncsis201759f6.jpg` | 0.9261 | 53 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `ORB+native_NCC` | `PMC12118595` | `sciadv.adq3052-f7.jpg` vs `sciadv.adq3052-f7.jpg` | 0.9124 | 51 | **BENIGN_FP** | Graphical abstract BioRender cartoon schematic icon (identical cell illustration on untreated vs Dac51-treated sides) |
| `ORB+native_NCC` | `PMC12118595` | `sciadv.adq3052-f7.jpg` vs `sciadv.adq3052-f7.jpg` | 0.9091 | 51 | **BENIGN_FP** | Graphical abstract BioRender cartoon schematic icon (identical cell illustration on untreated vs Dac51-treated sides) |
| `ORB+native_NCC` | `PMC4747359` | `oncotarget-06-40655-g002.jpg` vs `oncotarget-06-40655-g002.jpg` | 0.8960 | 18 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or labels |
| `SIFT_rot_scale+NCC` | `PMC10944511` | `41467_2024_46572_Fig2_HTML.jpg` vs `41467_2024_46572_Fig2_HTML.jpg` | 0.8986 | 18 | **BENIGN_FP** | Repeated column header text labels (4-OHT / NAC / OGG1 / DAPI / Avidin) above distinct IF microscopy panels |
| `SIFT_rot_scale+NCC` | `PMC12268560` | `gr3.jpg` vs `gr3.jpg` | 0.8588 | 14 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or individual data points |
| `SIFT_rot_scale+NCC` | `PMC5541711` | `oncsis201759f4.jpg` vs `oncsis201759f4.jpg` | 0.8827 | 34 | **BENIGN_FP** | Vector bar-chart template layout with distinct bar heights, error bars, and/or individual data points |

## 4. Audited OA Paper List (17/17 CLEAN)

| Paper ID | PMID | DOI | Year | Journal | Era | Role | Imgs | Crossref |
|---|---|---|---|---|---|---|---:|---|
| `PMC12268560` | `40677785` | `10.1016/j.cellin.2025.100257` | 2025 | Cell Insight | `WHU_China` | `last_corresponding` | 6 | `checked_clean` |
| `PMC12118595` | `40435251` | `10.1126/sciadv.adq3052` | 2025 | Sci Adv | `WHU_China` | `co_senior` | 7 | `checked_clean` |
| `PMC10944511` | `38493213` | `10.1038/s41467-024-46572-6` | 2024 | Nat Commun | `WHU_China` | `last_corresponding` | 9 | `checked_clean` |
| `PMC10755364` | `38161423` | `10.1016/j.isci.2023.108571` | 2024 | iScience | `WHU_China` | `middle` | 6 | `checked_clean` |
| `PMC10664984` | `` | `` | 2023 | Sci Adv | `WHU_China` | `last_corresponding` | 7 | `no_doi` |
| `PMC10388281` | `36861414` | `10.3324/haematol.2022.282066` | 2023 | Haematologica | `WHU_China` | `middle` | 7 | `checked_clean` |
| `PMC10120304` | `37192910` | `10.1016/j.cellin.2022.100075` | 2023 | Cell Insight | `WHU_China` | `co_senior` | 2 | `has_update` |
| `PMC10058231` | `36989355` | `10.1126/sciadv.adf0005` | 2023 | Sci Adv | `WHU_China` | `last_corresponding` | 7 | `checked_clean` |
| `PMC8748958` | `35013218` | `10.1038/s41467-021-27609-6` | 2022 | Nat Commun | `WHU_China` | `last_corresponding` | 7 | `checked_clean` |
| `PMC8311795` | `34322489` | `10.3389/fcell.2021.703338` | 2021 | Front Cell Dev Biol | `WHU_China` | `co_senior` | 5 | `checked_clean` |
| `PMC8252940` | `31919076` | `10.3324/haematol.2019.231126` | 2021 | Haematologica | `WHU_China` | `co_senior` | 6 | `checked_clean` |
| `PMC7351732` | `32651356` | `10.1038/s41392-020-00235-2` | 2020 | Signal Transduct Target Ther | `WHU_China` | `last_corresponding` | 5 | `checked_clean` |
| `PMC6189109` | `30323192` | `10.1038/s41467-018-06523-4` | 2018 | Nat Commun | `WHU_China` | `middle` | 8 | `checked_clean` |
| `PMC5837124` | `29527331` | `10.1038/s41392-018-0008-7` | 2018 | Signal Transduct Target Ther | `WHU_China` | `last_corresponding` | 4 | `checked_clean` |
| `PMC5541711` | `28692032` | `10.1038/oncsis.2017.59` | 2017 | Oncogenesis | `WHU_China` | `last_corresponding` | 7 | `checked_clean` |
| `PMC4730187` | `26818906` | `10.1038/srep20221` | 2016 | Sci Rep | `WHU_China` | `co_senior` | 5 | `checked_clean` |
| `PMC4747359` | `26528759` | `10.18632/oncotarget.5821` | 2015 | Oncotarget | `WHU_China` | `last_corresponding` | 7 | `checked_clean` |

### Crossref Notice Details
```json
[
  {
    "paper_id": "PMC10120304",
    "doi": "10.1016/j.cellin.2022.100075",
    "notices": [
      {
        "type": "erratum",
        "label": "Erratum",
        "doi": "10.1016/j.cellin.2024.100148"
      }
    ]
  }
]
```
