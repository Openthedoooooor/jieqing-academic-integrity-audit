# Rank 93 — Aifu Lin (`林爱福`) Legal OA Image Forensics Report (Modality 3)

- **Target**: Aifu Lin (`林爱福`), First Affiliated Hospital / College of Life Sciences, Zhejiang University (formerly MD Anderson Cancer Center)
- **ORCID**: `0000-0002-3968-3617` | **OpenAlex**: `A5040388557`
- **Seeds**: `10.1038/s42255-020-00325-z`; `10.1038/s42255-022-00616-7`
- **Verdict**: **CLEAN (`0` confirmed image duplications / fabrications across `50` harvested legal OA papers; `1` benign shared-Input co-IP control noted)**

## 1. Exact Clean Denominators
| Metric | Count |
|---|---:|
| Total verified PubMed/EuropePMC records | 107 |
| Primary papers (excluding 3 correction notices) | 104 |
| Primary papers with PMCID | 55 |
| Primary OA papers with AWS S3 media (`pmc-oa-opendata`) | 51 |
| OA papers harvested with >=1 informative figure | **50 / 51** |
| Full figures screened | **417** |
| Atomic sub-panels indexed | **3,745** |
| Intra-paper pairs checked (SIFT + D4 dHash + HP-NCC + ECC) | **197,328** |
| Cross-paper pairs checked (D4 dHash + HP-NCC + SIFT) | **4,836,727** |
| Exact SHA-256 byte-identical figure groups | **0** |
| Candidate plates visually verified locally (`MediaResolution="high"`) | **32** (top 25 ranked + 7 extra raster-only) |
| **Confirmed L1 image duplications / manipulations** | **0** |
| **Benign shared-control notes** | **1** (`PMC10293272` Fig 5C/D Input `MICU2`/`GAPDH`) |

## 2. Geography & Authorship-Role Split (51 S3 OA Papers)
- **Geography / Era**:
  - `ZJU_China`: **47**
  - `MD_Anderson_US`: **3** (`PMC4791069`, `PMC5332298`, `PMC5336186` — *Nat Cell Biol* 2016–2017)
  - `US_China_collab`: **1** (`PMC6619502` — *Nat Immunol* 2019)
- **Authorship Role**:
  - `corresponding_or_last`: **13**
  - `senior_or_co_corr_candidate`: **12**
  - `first_or_cofirst`: **2**
  - `middle_author`: **24**

> **Disambiguation note**: Aifu Lin (`林爱福`) maintains ongoing collaborations with the Jian-Zhong Shao / Li-Xin Xiang zebrafish immunology group (`Key Laboratory for Cell and Gene Engineering of Zhejiang Province`, ZJU College of Life Sciences) alongside his primary cancer/RNA-medicine lab (`MOE Laboratory of Biosystem Homeostasis and Protection` / `Center for RNA Medicine` / First & Fourth Affiliated Hospitals, ZJU). Both streams are included in the legal OA screen and strictly separated by authorship role.

## 3. High-Resolution Local Visual Verification Gate Summary
All **32** shortlisted candidate plates (top `25` ranked + `7` additional low-white-fraction raster/photo/blot candidates below rank 25) were inspected locally via `read_file` at high resolution. **Zero** genuine cross-condition or cross-experiment pixel duplications were found. False-positive categories correctly ruled out at native resolution:
- Single-cell tSNE/UMAP gene-expression or tissue-vs-cluster recolorings (`PMC10948150`, `PMC12092003`, `PMC7791157`)
- Split-channel fluorescence vs merged overlays (`PMC9662282`, `PMC10072453`)
- Graphical abstract / ToC deposit matching the figure schematic (`PMC10933663` Fig 6m vs `g009`)
- Distinct Western blots / IF / spheroids sharing axis/scale-bar/kDa labels (`PMC4791069` Supp Fig 2 & 3, `PMC9814450` Supp Fig 2C, `PMC9198048` Fig 4j/k, `PMC6619502` Fig 4d, `PMC8297594` Fig 4)
- Benign shared co-IP Input loading control (`PMC10293272` Fig 5C/D `Input: MICU2/GAPDH`, probed for `MICU1` vs `MCU`, middle author)

## 4. Existing Publisher/Author Notices Logged Separately
- `2025` *Cell Res* `10.1038/s41422-025-01091-x` (`PMID 40065135`, Publisher Correction for `PMID 39794466`)
- `2024` *Nat Commun* `10.1038/s41467-024-55049-5` (`PMID 39658552`, Author Correction for `PMID 36376293`)
- `2022` *Nat Metab* `10.1038/s42255-022-00650-5` (`PMID 36068349`, Publisher Correction for `PMID 35995997`)
- `2018` *Mol Cell* Erratum (`PMID 30388414` for `PMID 30220561`) — paywalled, outside legal OA image coverage
- `2014` *Oncogene* Erratum (`10.1038/onc.2013.273` / `PMID 23851496`) — paywalled, outside legal OA image coverage

## 5. Coverage Limitations & Hygiene
- Only legally accessible AWS S3 PMC OA (`pmc-oa-opendata`) files were harvested and analyzed; no paywall, Cloudflare, or CAPTCHA bypasses were performed.
- Both seed papers (`10.1038/s42255-020-00325-z`, `10.1038/s42255-022-00616-7`) lack PMCIDs and are outside legal S3 OA image coverage.
- Hygiene verified: `0` server user-directory path leaks and `0` raw email addresses in all deliverables. Bulky raw downloads/tars/panels on R2 have been removed.
