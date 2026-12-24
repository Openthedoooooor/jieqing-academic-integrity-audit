# Legal OA Image Forensics Audit — R48 Xiaodong Zhang (Tianjin University)

- **Target Identity**: Xiaodong Zhang (张晓东), Department of Physics, Tianjin University (earlier Institute of Radiation Medicine, CAMS)
- **ORCID**: `0000-0002-7212-0138`
- **OpenAlex Author ID**: `A5077277862` (author works_count: `241`; works endpoint temporarily HTTP 429 during harvest, so bibliography was pinned directly via ORCID public API `232` works / `227` DOIs + EuropePMC `201` raw works)
- **Audit Scope**: Strictly legal Open Access PDFs and figures only; zero paywall bypasses. All heavy downloads, raster/sub-panel extraction, RootSIFT/BoVW matching, and Inferno diffmap plate rendering executed on remote compute server.

## 1. Identity-Pinned Denominator & Legal OA Coverage

| Metric | Count |
|---|---:|
| Identity-pinned main papers (`2007–2026`) | **244** |
| Homonyms purged (incl. Nankai Univ HBx oncology homonym) | **55** |
| Papers with PMCID / OA PDF URL / OA flag attempted | **57** |
| Papers without OA URL (non-OA / subscription) | **187** |
| **Legally harvested OA PDFs (`oa_harvested`)** | **25** |
| Paywalled or HTTP 403 (`paywalled_or_403`) | **30** |
| Failed or non-PDF response (`failed_or_non_pdf`) | **2** |
| Retracted notices flagged in corpus metadata | **0** |

**OA harvest source breakdown**: `direct_oa_pdf` (19), `springer_nature_oa` (4), `bmc_oa` (1), `frontiers_oa` (1).

## 2. Panel Extraction & Bounded Scalable Matching

| Metric | Count |
|---|---:|
| Harvested PDFs processed (errors: `0`) | **25** |
| Unique embedded rasters extracted | **302** |
| Valid atomic sub-panels indexed | **575** (`301` non-plot bio/materials, `274` likely plots) |
| RootSIFT keypoints extracted | **147,906** |
| Intra-paper exhaustive pairs checked (`25` papers) | **9,333** |
| Cross-paper BoVW + pHash shortlist pairs verified (cap `2,000`) | **2,000** |
| Raw CV hits (intra: `348`, cross: `79`) | **427** |
| Scored hits (`bio_priority`: `54`) | **394** |
| 300-DPI Inferno diffmap plates rendered & synced | **30** (`1.99 MB` total) |
| **Plates visually inspected** | **30 / 30** |

## 3. Adjudicated Verdicts (0% False-Positive Standard)

- **Confirmed L1 Image Duplications**: **0**
- **Confirmed L2 Image Duplications**: **0**

Every one of the 30 rendered plates was visually inspected side-by-side with its aligned Inferno difference map:

| Adjudication Category | Plates | Examples |
|---|---:|---|
| `REJECT_PLOT_OR_SIMULATION_TEMPLATE` | 10 | Wavefront contour maps (#04–06), DFT band/DOS plots (#09–11), gene expression bar charts (#13, #15), UV-Vis/DLS/Hb spectra (#29–30) |
| `REJECT_SCHEMATIC_OR_CHEM_STRUCTURE` | 7 | 3D device schematics (#07–08, #12), reaction/dye chemical structures (#22, #27–28), microbial cartoon (#23) |
| `REJECT_TEXT_OR_LABEL_MATCH` | 7 | Unrelated fluorescence/histology/comet/colony/blot panels matched solely on text labels such as `Control`, `Rad`, `Rad+Ag14` (#02–03, #14, #17–18, #20–21) |
| `REJECT_LEGITIMATE_SAME_FIGURE_ZOOM_OR_MODEL_GRID` | 3 | Same-paper vessel detail vs red-box overview (#16), same-page NIR-II crop vs composite (#24), GradCAM CNN comparison grid (#19) |
| `REJECT_PREPRINT_PUBLISHED_PAIR` | 2 | Identical figures between `10.1186/s12951-021-01071-4` and its own Research Square preprint `10.21203/rs.3.rs-624731/v1` (#25–26) |
| `REJECT_PUBLISHER_LOGO` | 1 | ACS AuthorChoice vs ACS Editors' Choice badge (#01) |

## 4. Limitations & Homonym Hygiene Notes

- **Subscription coverage gap**: Because Xiaodong Zhang (Tianjin University) publishes predominantly in subscription ACS/Wiley/Elsevier journals (`Nano Letters`, `ACS Nano`, `Advanced Materials`, `ACS AMI`, `Advanced Healthcare Materials`), only `25 / 244` (`10.2%`) career papers yielded legally downloadable OA PDFs (`30` additional OA candidates returned HTTP 403 from EuropePMC/publishers). Therefore, this negative result (`0` confirmed L1/L2 hits) applies **strictly to the 25 legally accessible OA papers** and cannot rule out image anomalies in the remaining `219` paywalled/403 papers.
- **Residual homonym note**: One Frontiers paper (`10.3389/fmed.2024.1391184`, `PMC11301748`, chest X-ray GradCAM, Plate #19) entered via the EuropePMC name query and is likely an unrelated homonym rather than Tianjin University nanomedicine work; it shows no image manipulation.
- **Zero local PDF retention & zero PII**: Only `summary.json`, `image_verdicts.json`, `report.md`, pipeline summary JSONs, and 30 compact JPEG plates (`1.99 MB`) are stored locally.
