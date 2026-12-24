# Modality 3 Image Forensics Report — Rank 115: Keqiang Ye (叶克强)

- **ORCID**: `0000-0002-7657-8154` | **OpenAlex**: `A5073266870`
- **Seeds matched**: `2/2` (`10.1016/j.isci.2026.117990`, `10.1038/s41467-026-76209-9`)
- **Overall Verdict**: **CLEAN** — **0 net-new unretracted confirmed image duplications** across **78 / 210** legal OA PMCID papers (**479 native-DPI figures** harvested via AWS S3 `pmc-oa-opendata.s3.amazonaws.com` and screened with 2-stage RootSIFT+RANSAC + horizontal-flip + high-pass NCC).

## 1. Exact Clean Denominators & Geography / Era Split

| Cohort Slice | Total | `Emory_US` | `US_China_collab` | `SIAT_CAS_China` | `Other_US_training` |
|---|---:|---:|---:|---:|---:|
| Disambiguated clean corpus (6 homonyms purged) | **283** | 160 | 70 | 50 | 3 |
| Legal OA PMCID research papers probed | **210** | 124 | 56 | 30 | 0 |
| Papers with legal OA native-DPI figures scanned | **78** | **28** | **28** | **22** | 0 |

### Authorship Role Split (78 Scanned Papers)
- `corresponding_last`: **49**
- `co_corresponding`: **12**
- `middle`: **17**

### Harvest Source Modes (78 Scanned Papers / 479 Native-DPI Figures)
- `s3_direct_img`: **77** papers
- `s3_pdf_raster`: **1** paper

## 2. 2-Stage CV & Mandatory Local High-Resolution Visual Gate

- **Automated CV candidates generated**: **12** (plus 2 early same-file S3 schematic duplicates removed after adding MD5/filename deduplication)
- **Plates rendered & visually inspected locally via `read_file` (`MediaResolution="high"`)**: **12 / 12**
- **Confirmed net-new unretracted raster duplications**: **0**
- **Benign false positives rejected**: **12 / 12 (100%)**

| Plate | PMCID | DOI | Year | Era | Role | Verdict | Reason |
|---:|---|---|---:|---|---|---|---|
| 01 | `PMC4659940` | `10.1038/ncomms9762` | 2015 | `Emory_US` | `corresponding_last` | `BENIGN_FP` | Cartoon scissors/delta icon reused in APP schematic |
| 02 | `PMC8421018` | `10.1016/j.celrep.2021.109490` | 2021 | `Emory_US` | `middle` | `BENIGN_FP` | Repeated `'PHLPP1/2'` text label in pathway schematic |
| 03 | `PMC7733592` | `10.1038/s41419-020-03270-7` | 2020 | `US_China_collab` | `corresponding_last` | `BENIGN_FP` | Identical bar-chart x-axis labels in Supp Fig 2 |
| 04 | `PMC8139826` | `10.7554/elife.65301` | 2021 | `US_China_collab` | `co_corresponding` | `BENIGN_FP` | Split-channel `AT100` vs `Merge` (`AT100 + DAPI`) of same slice |
| 05 | `PMC8895126` | `10.1002/advs.202103396` | 2022 | `US_China_collab` | `corresponding_last` | `BENIGN_FP` | Legitimate split-marker staining (`Netrin-1`/`N467` + shared `TH`) |
| 06 | `PMC10721279` | `10.1172/jci.insight.165841` | 2023 | `SIAT_CAS_China` | `middle` | `BENIGN_FP` | Split-channel `MAP2` vs `Merge` of same neurons in Panel E |
| 07 | `PMC5936753` | `10.3389/fnmol.2018.00146` | 2018 | `Emory_US` | `co_corresponding` | `BENIGN_FP` | Grid-border & `'Ctr/Aβ/Aβ+TBB'` label match; cells differ |
| 08 | `PMC11438344` | `10.4103/nrr.nrr-d-23-01573` | 2025 | `SIAT_CAS_China` | `middle` | `BENIGN_FP` | Repeated `'Netrin-1 reduction'` text box across schematics |
| 09 | `PMC8569470` | `10.3389/fnagi.2021.760781` | 2021 | `US_China_collab` | `co_corresponding` | `BENIGN_FP` | `'Supplementary Fig.'` header text match across Supp Fig 10 vs 6 |
| 10 | `PMC11449781` | `10.1038/s41380-024-02565-x` | 2024 | `SIAT_CAS_China` | `corresponding_last` | `BENIGN_FP` | PET atlas/grid layout match across Fig 3 vs 5; signals differ |
| 11 | `PMC7811170` | `10.1016/j.molmet.2020.101149` | 2021 | `US_China_collab` | `co_corresponding` | `BENIGN_FP` | Grid border + 100 µm scale-bar match; GFP cells differ |
| 12 | `PMC11831461` | `10.1002/advs.202413451` | 2025 | `SIAT_CAS_China` | `co_corresponding` | `BENIGN_FP` | Split-channel `MAP2` vs `Merge` of same neurons in Panel H |

## 3. Pre-Existing Journal Notices (Segregated Cleanly)

Four correction notices were detected in the corpus and kept strictly separate from net-new findings:
1. `10.1038/s41419-025-07700-2` (*Cell Death & Disease*, 2025, `PMC12162815`, `US_China_collab`, `corresponding_last`) — Correction to PIKE-A phosphorylation paper.
2. `10.1016/j.neuron.2025.09.015` (*Neuron*, 2025, `PMID 40992370`, `SIAT_CAS_China`, `corresponding_last`) — Correction to gut-induced α-Synuclein and Tau propagation paper.
3. `10.1038/s41467-019-13553-z` (*Nature Communications*, 2019, `PMC6879502`, `US_China_collab`, `corresponding_last`) — Author Correction to C/EBPβ regulates delta-secretase paper.
4. `10.1038/s41401-021-00762-w` (*Acta Pharmacologica Sinica*, 2022, `PMC8975914`, `Emory_US`, `corresponding_last`) — Author Correction to noscapine glioblastoma paper.

## 4. Hygiene & Scope Notes

- Bulky temporary raster folders (`figures/`) were deleted on R2 after CV screening and plate rendering.
- Zero server-local absolute home paths and zero raw email addresses appear in the synced deliverables (`summary.json`, `image_verdicts.json`, `report.md`).
- Scope note: **132 / 210** PMCID papers had no downloadable S3/open-access raster assets (primarily older NIHMS author manuscripts without CC-BY image distribution in `pmc-oa-opendata`). No paywall, Cloudflare, or CAPTCHA gates were bypassed.
