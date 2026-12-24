# Modality 3: Legal OA Image Forensics — Rank 73: Tao Xu (徐涛)

- **Target**: Tao Xu (Guangzhou Laboratory / Institute of Biophysics, CAS)
- **ORCID Anchor**: `0000-0002-8260-9754`
- **OpenAlex IDs**: `A5024998766; A5111325612` *(rate-limited HTTP 429 during harvest; corpus built via ORCID + EuropePMC + PubMed XML)*
- **Homonym Guardrail**: `0` Anhui Medical University pharmacology homonyms (`56` ORCID/email-verified + `50` IBP CAS / Guangzhou Laboratory affiliation-verified; `7` unverified, `4` erratum notices, and `17` non-Tao-Xu entries purged).
- **Shared Lab Tagging**: Cross-referenced against `huisheng_liu_ledger.csv` (`64` DOIs/PMIDs, `51` PMCIDs): `14` verified articles (`12` harvested & scanned) tagged `shared_with_huisheng_liu=true`.

## Exact Clean Denominators

| Stage | Count | Notes |
|---|---:|---|
| Raw candidates (ORCID + EuropePMC union) | 136 | 2014–2026 |
| Verified articles (PubMed XML checked) | 106 | `senior_penultimate`: 47, `middle_coauthor`: 34, `last_author`: 24, `first_author`: 1 |
| With PMCID (legal OA) | 95 | 11 non-PMC/paywalled skipped |
| Harvested from PMC OA S3 | 83 | 81 native S3 figures (537 images) + 2 S3 PDFs (131.84 MB); 12 HTTP-403 skipped |
| **Scanned (extractable panels)** | **81** | 2 PDFs (`PMC10089881`, `PMC4762125`) had 0 extractable rasters ≥ 140×140 |
| Scanned papers `shared_with_huisheng_liu` | 12 | — |
| Panels extracted & indexed | 4,289 | 523 full + 3,766 sub (`1,192` bio-like, `3,097` plot-like); 4,284 RootSIFT-indexed |
| Intra-paper pairs checked | 135,787 | 330 cross-figure + 299 same-figure CV alerts |
| Cross-paper shortlist evaluated | 2,500 | 0 exact 64×64 MD5 cross-paper hits; 1 CV alert |
| 300-DPI evidence plates rendered & inspected | 25 (+1 full-fig) | **ALL 26 images visually inspected at high resolution via `read_file`** |

## Headline Result

- **`L1` (Hard Verified Data Fabrication / Cross-Condition Image Reuse)**: **0 / 81**
- **`L2` (Confirmed Mislabeling / Significant Defect)**: **0 / 81**
- **`L3` (Informational / Non-Fabrication Notes)**: **2 / 81**
- **Benign / False-Positive Plates Visually Cleared**: **23 / 25** (including the sole cross-paper CV alert)
- **Live Retractions / Expressions of Concern**: **0** (`3` published journal corrections documented below)

## Detailed Verification of Key Plates

### 1. Sole Cross-Paper CV Alert — CLEARED (False Positive)
- **Plate #01**: [plate_01_cross_paper_PMC5094852_PMC8219167.jpg](plates/plate_01_cross_paper_PMC5094852_PMC8219167.jpg)
- `PMC5094852` (2016 *eLife*, `last_author`, `shared_HL=false`) vs `PMC8219167` (2021 *PLoS genetics*, `senior_penultimate`, `shared_HL=false`)
- Metrics: `inliers=16`, `NCC=0.79`, `HP-NCC=0.0169`, `Grad-NCC=0.2569`
- **Verdict**: **False Positive** — completely different species and assays (pancreatic β-cell `Insulin-EGFP / Chga-Alexa 555` vs *C. elegans* `MIG-14-GFP / LMP-1-RFP`); matched solely on generic black panel grid borders and text header geometry.

### 2. `L3` Note — Publisher/PMC-XML Asset Packaging Duplication (`shared_with_huisheng_liu=true`)
- **Plate #02**: [plate_02_cross_figure_intra_PMC12402336_PMC12402336.jpg](plates/plate_02_cross_figure_intra_PMC12402336_PMC12402336.jpg)
- `PMC12402336` (*The EMBO journal* 2025, `10.1038/s44318-025-00515-z`, `PMID:40721684`, `senior_penultimate`, `shared_with_huisheng_liu=true`)
- Raw S3 MD5 verification revealed **3 byte-identical duplicate `Fig*_HTML.jpg` pairs** in the PMC OA export:
  - `44318_2025_515_Fig2_HTML.jpg` == `44318_2025_515_Fig3_HTML.jpg` (`173,812 bytes`, `md5=86cdb56f84e1`)
  - `44318_2025_515_Fig5_HTML.jpg` == `44318_2025_515_Fig8_HTML.jpg` (`223,712 bytes`, `md5=eb689871f936`)
  - `44318_2025_515_Fig7_HTML.jpg` == `44318_2025_515_Fig12_HTML.jpg` (`132,298 bytes`, `md5=3959732c7d1e`)
- In the PMC XML, `id=Fig2` carries the `Figure EV1` caption while referencing Figure 2's graphic file.
- **Verdict**: **`L3` Publisher/PMC export packaging artifact** — NOT author data fabrication.

### 3. `L3` Note — Same-Condition Cell Across Figures (Unreferenced Cross-Show)
- **Plate #13**: [plate_13_cross_figure_intra_PMC9441717_PMC9441717.jpg](plates/plate_13_cross_figure_intra_PMC9441717_PMC9441717.jpg)
- **Full-Figure Comparison**: [verify_PMC9441717_Fig5_vs_FigS3.jpg](plates/verify_PMC9441717_Fig5_vs_FigS3.jpg)
- `PMC9441717` (*The Journal of cell biology* 2022, `10.1083/jcb.202110164`, `PMID:36053215`, `senior_penultimate`, `shared_with_huisheng_liu=false`)
- Both `Fig 5D` and `Fig S3A` explicitly describe the same experimental condition (`INS-1` cells transfected with `EGFP-VAMP4` + `mCherry-(pro)insulin` for 48 h, live-cell imaging): `Fig 5D` enlarges a budding/sorting event over time (`68.0s–90.5s`), while `Fig S3A` displays the Golgi (`G`) and peripheral (`P`) subregions.
- **Verdict**: **`L3` Benign same-condition cross-figure presentation** (no explicit `"same cell as Fig. 5D"` cross-reference noted in caption).

### 4. Other Visually Cleared Plates (`#03–#12`, `#14–#25`)
- **Plate #03** (`PMC9238112`, `shared_HL=true`): Graphical abstract (`Figa_HTML`) matching `Fig1`.
- **Plate #04** (`PMC10185487`): Correlative light/EM workflow overview (`Fig 2G`) zoomed in `Fig 3B`.
- **Plates #05, #06, #08, #09, #11** (`PMC10514215`): *STAR protocols* Amira 3D GUI tutorial screenshots sharing menu bars.
- **Plates #07, #12** (`PMC5385610`): Distinct fluorescence panels matching on grid/stage labels (`Prophase`, `Metaphase`, `Anaphase`, `TRX/EGFP/...`).
- **Plate #10** (`PMC7192838`): Distinct DIC/PLA cells matching on template labels (`αGC acC8`, `2 h`, `4 h`).
- **Plate #14** (`PMC12130564`): Study-design schematic reused across `Fig 1` and `Fig 3`.
- **Plate #15** (`PMC9361564`): Distinct EM micrographs matching on `"EM image"` text/texture.
- **Plate #16** (`PMC13493954`, `shared_HL=true`): Distinct organoid immunofluorescence panels (`SCGB3A2/SCGB1A1` vs `SFTPB/SFTPC/AGER`).
- **Plate #17** (`PMC8340566`): Distinct PLA microscopy panels (`ASC-GSH` vs `ASC-GSTO1`).
- **Plates #18, #20, #21, #22, #23** (`PMC5094852`, `PMC9361564`, `PMC9441717`, `PMC8872754`): Same-figure split-channel/merge or raw/annotated zoom insets.
- **Plates #19, #24, #25** (`PMC4476042`, `PMC10097659`, `PMC10235903`): Same-figure schematics (mAChR domains, AP-1 vs AP-2 core) or same-dataset stacked-bar breakdown (`Period` vs `Type`).

## Live Errata & Retractions Check

| PMID | PMCID | Year | Journal | Role | `shared_HL` | Notice Status |
|---|---|---:|---|---|---|---|
| `28955036` | `PMC5617831` | 2017 | *Scientific reports* | `last_author` | false | Author Correction (`PMID:29679029`, 2018) + Publisher Correction (`PMID:29892021`, 2018) |
| `39663494` | `PMC12933382` | 2024 | *Nature* | `middle_coauthor` | false | Author Correction (`PMID:39715925`, 2025) |
| `31501551` | *(non-PMC)* | 2019 | *Nature methods* | `senior_penultimate` | false | Author Correction (`PMID:31641286`, 2019) |

Retractions: **0**. Expressions of Concern: **0**.
