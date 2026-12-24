# Modality 3 Image Forensics Report — Rank 132: Xiao Hong Yu (GDAMS / GDPH)

- **Target Author**: Xiao Hong Yu (publishes in PubMed as **Xiao Yu**)
- **Institution**: Guangdong Provincial People's Hospital (Guangdong Academy of Medical Sciences), Southern Medical University (prior affiliation: Center for Inflammation and Epigenetics, Houston Methodist Research Institute)
- **ORCID**: `0000-0003-2491-9110` | **OpenAlex**: `A5022636146`
- **Seed DOIs**: `10.1371/journal.pbio.3002961` (*PLoS Biology*, 2025, `PMC11790156`) & `10.7554/elife.87935` (*eLife*, 2024, `PMC11398866`)
- **Overall Image Forensics Verdict**: **CLEAN — 0 confirmed image duplications (`L1`/`L2`/`L3`), 0 retractions/errata (`0%` false-positive rate)**

## 1. Strict Disambiguation & Homonym Firewall

PubMed EFetch XML verification on both seed papers confirmed that ORCID `0000-0003-2491-9110` publishes as **`Yu, Xiao`**. Out of **93** unique candidate PMIDs pooled from EuropePMC (`AUTHORID:"0000-0003-2491-9110"` + name/affiliation/co-author queries) and PubMed ESearch:

- **Verified**: **36** papers (**29** with PMCIDs)
- **Rejected**: **57** papers:
  - `41` `no_target_yu_author`
  - `13` `homonym_aff_topic_mismatch`
  - `2` `homonym_shenzhen_hospital_smu` — explicitly caught and purged two papers by an unrelated **Xiao-Hong Yu / Xiaohong Yu** at *Shenzhen Hospital, Southern Medical University* working on atherosclerosis (`PMID 38438579` / `PMC11130237`, *Acta Pharmacol Sin* 2024; `PMID 35444551` / `PMC9014170`, *Front Pharmacol* 2022)
  - `1` `conflicting_orcid`

## 2. Clean Legal OA Denominators

Figures were harvested legally via **AWS S3 `pmc-oa-opendata`** (HTTP 200):

| Metric | Count |
|---|---:|
| Verified corpus (total / with PMCID) | 36 / 29 |
| Screened OA papers with figures | **22** |
| OA PMCIDs absent from S3 or 0 figures | 7 (`PMC12881556`, `PMC12949226`, `PMC10761048`, `PMC8192480`, `PMC7368286`, `PMC6877338`, `PMC3910569`) |
| Screened `2022–2026` / `pre-2022` | **13** / **9** |
| Screened `last/corr` / `middle` | **13** / **9** |
| Screened `2022–2026` (`last/corr` / `middle`) | 10 / 3 |
| Screened `pre-2022` (`last/corr` / `middle`) | 3 / 6 |
| Readable figures harvested & screened | **156** (`0` unreadable) |
| Subpanels indexed | **1,448** (`403` small/blank skipped) |

Both OA seed papers were fully screened:
- `PMC11790156` (*PLoS Biol* 2025, `last/corr`): **8** figures screened → **CLEAN**
- `PMC11398866` (*eLife* 2024, `last/corr`): **15** figures screened → **CLEAN**

## 3. Two-Stage CV Screen & Mandatory High-Res Visual Gate

All **1,448** subpanels were screened on R2 (`OMP_NUM_THREADS=4`) using D4-invariant perceptual `dHash`, `RootSIFT + RANSAC`, and `Bio-HP-NCC`:

- **Intra-figure pairs checked**: `8,240` (`225` raw hits)
- **Intra-paper cross-figure pairs checked**: `53,666` (`56` raw hits)
- **Cross-paper pairs checked**: `985,722` (`768` dHash ≤ 10 prefiltered → **`0` verified hits**)

The **14** highest-priority candidate plates (all low-white-fraction photographic/blot intra-paper hits, duplicate schematic controls, top diverse intra-figure photographic hits, and top candidates from both seeds) were rendered as compact (`<=200 KB` JPG) side-by-side + 4× Inferno diffmap + CLAHE plates and **visually inspected locally at high resolution** (`MediaResolution="high"`). Every single plate was cleared as **BENIGN** (`0` `L1`/`L2`/`L3` issues):

- `plate_01_ip_photo_PMC11348266.jpg` (*Adv Sci* 2024): duplicate graphical-abstract schematic asset in S3 archive (not experimental data).
- `plate_02`–`plate_04` (*mBio* 2022 `PMC9765454`): pathway schematic vs rotated bar-chart axes/text strokes (NCC 0.028–0.085).
- `plate_05` (*J Cell Mol Med* 2020 `PMC7576308`): bar chart vs rotated phase heatmap (NCC 0.026).
- `plate_06` (*Autophagy Rep* 2023 `PMC12005438`): color vs grayscale export of the same schematic diagram.
- `plate_07` & `plate_12` (*J Cell Mol Med* 2020 `PMC7576308`): distinct mathematical correlation matrices / phase diagrams.
- `plate_08` (*mBio* 2017 `PMC5210502`): expected multi-channel immunofluorescence (green vs cyan/DAPI) of the same cell field.
- `plate_09` (*J Cell Mol Med* 2021 `PMC8278075`): distinct IHC markers (`ColX` vs `MMP13`) with distinct bar graphs.
- `plate_10` (*eLife* 2024 `PMC11398866`, seed): expected single-channel green vs merged green+DAPI of the same field.
- `plate_11` (*mBio* 2017 `PMC5210502`): distinct bar charts sharing axis template.
- `plate_13` (*PLoS Biol* 2025 `PMC11790156`, seed): distinct Western blot strips (`78 kDa` vs `60 kDa`, visibly distinct bands).
- `plate_14` (*eLife* 2024 `PMC11398866`, seed): distinct dot plots sharing grid template (matched under flip).

## 4. Crossref & PubMed Retraction / Erratum Check

All **36** verified DOIs were queried live against Crossref (`updated-by` & `relation`) and checked against PubMed XML publication types:
- **Retractions**: `0`
- **Errata / Corrections / Expressions of Concern**: `0`

## 5. Hygiene

- All temporary directories (`raw_figs/`, `panels/`, `pdfs/`, `xmls/`) were deleted from R2.
- All synced JSON/MD deliverables in this directory were verified to contain **`0` server home-directory path leaks** and **`0` raw email leaks**.
