# Modality 3: Legal OA Image Forensics — Rank 97 Cheng Xiao (肖诚)

- **ORCID**: `0000-0001-9649-7450` | **OpenAlex**: `A5067786455`
- **Current Affiliation**: Jiangsu Province Key Laboratory of Anesthesiology / School of Anesthesiology, Xuzhou Medical University
- **Seeds**: `10.1038/s41467-025-59857-1`; `10.1371/journal.pbio.3003923`
- **Homonym Firewall**: Strictly purged 7 PubMed off-topic/homonym hits and 6 JATS XML non-Cheng-Xiao mismatches (`0` China-Japan Friendship Hospital immunology/rheumatology leaks).

## 1. Exact Clean Denominators & Legal OA Harvest

| Metric | Count |
|---|---:|
| Clean ORCID/seed/PubMed-verified catalog | 63 papers |
| Legal OA papers harvested & CV-screened (`2014–2026`) | **18 papers** |
| Total figures + native-DPI supplementary PDF rasters | **341 images** |
| — AWS S3 `pmc-oa-opendata` main figures | 131 |
| — Legal HTTP-200 Nature/Springer Nature OA figures | 52 |
| — AWS S3 `MOESM1`/supp PDF extracted native-DPI rasters | 158 |
| Photo-like atomic sub-panels extracted | **1,061** |
| Stage 1A intra-paper pairs tested (`orig` + `HFlip`) | **57,885** |
| Stage 1B cross-paper pruned pairs tested | **17,862** |
| Raw SIFT/RANSAC hits (`inliers >= 12`) | 546 |
| Candidate plates visually verified locally (`read_file`, high-res) | **17 plates** |
| Clean papers (no confirmed duplication) | **15 / 18 (83.3%)** |
| Papers with confirmed findings (all unretracted, `updates=0`) | **3 / 18 (1 `L1`, 2 `L2`)** |

*Skipped 403 source (zero bypass)*: `10.1523/jneurosci.2062-23.2024` (HTTP 403).

### Era & Authorship Role Split (18 Screened OA Papers)
- **Era**: `Xuzhou_Med_China`: **16** | `US_China_collab`: **1** | `US_Caltech_Rutgers`: **1**
- **Role**: `corresponding` / `last_corr`: **11** | `first` / `first_corr`: **2** | `second_last`: **2** | `middle`: **3**

## 2. Confirmed Findings (All Corresponding Author, `Xuzhou_Med_China`, Unretracted)

### 1. `CX-IMG-01` — **`L1` (Priority Investigation)**: Cross-Modality GCaMP6s Heatmap Duplication in `S4 Fig`
- **Paper**: `PMC10883538` | `10.1371/journal.pbio.3002518` | *PLOS Biology* (2024) | Role: **corresponding** | Crossref `updates=0`
- **Finding**: In `S4 Fig` (`pbio.3002518.s004.tiff`, `4961×7016`), **four (4) fiber-photometry calcium-imaging heatmap panels** from **`0.16 g von Frey` mechanical stimulation** are identically duplicated into the **`48 °C` thermal stimulation** rows:
  - **Row `A`** (`mCherry (Saline)` n=18, `mCherry (CNO)` n=17) **== Row `M`** (`mCherry (saline)` n=18, `mCherry (CNO)` n=17) — `HP-NCC = 0.715`, `grad-NCC = 0.645`, `inliers = 417`.
  - **Row `D`** (`hM4Di (Saline)` n=15, `hM4Di (CNO)` n=24) **== Row `P`** (`hM4Di (saline)` n=15, `hM4Di (CNO)` n=24) — `HP-NCC = 0.938`, `grad-NCC = 0.907`, `inliers = 473`, `RGB NCC = [0.830, 0.967, 0.988]`.
- **Why significant**: The published `S4 Fig` caption reports **different statistical results** between these two modalities (`C`: `t = 0.21, P = 0.84` vs `O`: `t = 1.24, P = 0.22`; `F`: `t = 2.69, P = 0.01` vs `R`: `t = 3.16, P = 0.00027`). Header capitalization differs (`Saline` vs `saline`), consistent with copying the mechanical heatmap rasters directly into the thermal rows.
- **Verified Plates**: [plate_02](plates/plate_02_PMC10883538_PMC10883538.jpg), [plate_05](plates/plate_05_PMC10883538_PMC10883538.jpg), [deep_AD_vs_MP](plates/deep_PMC10883538_s004_AD_vs_MP.jpg), [deep_RowD_vs_RowP](plates/deep_PMC10883538_s004_RowD_vs_RowP.jpg), [deep_RowA_vs_RowM](plates/deep_PMC10883538_s004_RowA_vs_RowM.jpg).

### 2. `CX-IMG-02` — **`L2` (Qualified)**: Unacknowledged Reuse of `eYFP` Open-Field Control Track in `Fig. 7`
- **Paper**: `PMC13186995` | `10.1038/s41467-026-73205-x` | *Nature Communications* (2026) | Role: **corresponding** | Crossref `updates=0`
- **Finding**: In `Fig. 7` (`OFT in SNI mice`), **Panel `h` left (`eYFP`, ChR2 blue-light experiment)** and **Panel `q` right (`eYFP`, Arch yellow-light experiment)** show the exact same red mouse-trajectory track (`HP-NCC = 0.808`, `grad-NCC = 0.746`, `inliers = 35`, `scale = 0.99`, `angle = 0.3°`).
- **Calibrated attribution**: The Fig. 7 caption does not disclose sharing an `eYFP` representative track between the ChR2 and Arch experiments (and reports different CPP stats for `eYFP` in `g`: `t = 1.39, P = 0.21` vs `p`: `t = 0.92, P = 0.39`). Classified conservatively as `L2` pending clarification/source-data check.
- **Verified Plates**: [plate_04](plates/plate_04_PMC13186995_PMC13186995.jpg), [deep_Fig7_h_vs_q](plates/deep_PMC13186995_Fig7_h_vs_q.jpg).

### 3. `CX-IMG-03` — **`L2` (Confirmed Packaging/File Substitution)**: Byte-Identical `S7 Fig` == `S8 Fig` Live on Publisher Site
- **Paper**: `PMC12091829` | `10.1371/journal.pbio.3003170` | *PLOS Biology* (2025) | Role: **corresponding** | Crossref `updates=0`
- **Finding**: `S7 Fig` (`pbio.3003170.s007.tiff`) and `S8 Fig` (`pbio.3003170.s008.tiff`) are **100% byte-for-byte, pixel-for-pixel identical** (`6,459,516` bytes, SHA-256 prefix `7c0a9d29fd01ea67`, `1830×1653×3`, `MAD = 0.0000`) on **both** AWS S3 PMC OA **and** the live `journals.plos.org` server. Both display `S8 Fig` (*vlPAG CaMKII-GCaMP6 / GABA / c-Fos optogenetic inhibition*), completely replacing the intended `S7 Fig` (*female SNI behavioral figure*).
- **Verified Plates**: [plate_01](plates/plate_01_PMC12091829_PMC12091829.jpg), [plate_s007_vs_s008](plates/plate_s007_vs_s008_PMC12091829.jpg).

## 3. Benign False Positives Cleanly Dismissed at Visual Gate (0% FP)
- `PMC9755217` (`10.1038/s41467-022-35474-0`): `Fig. 3c` split-channel `eYFP` vs `Merged` of the same brain slice.
- `PMC12091829` (`10.1371/journal.pbio.3003170`): Allen Mouse Brain Atlas schematic cartoons reused across `S4 Fig A/F`, `Fig. 2/3`, `Fig. 5/7`, `Fig. 6/7`.
- `PMC13187426` (`10.1038/s41467-026-73206-w`): Paxinos superior colliculus stereotaxic schematic cartoons across `Fig. 2/3/6`.
- `PMC10491855` (`10.1016/j.xpro.2023.102551`): Sagittal brain viral-injection schematic cartoons (`Fig. 4 A` vs `D`).
- `PMC7031317` (`10.1016/j.isci.2020.100880`): Same-PDF-page layered raster extraction artifacts in `mmc1.pdf`.
- **Cross-paper duplication check**: `0` confirmed cross-paper duplications across 17,862 pruned pairs.

## 4. Hygiene & Cleanup
- Zero server home-directory path leaks and zero raw email addresses in `summary.json`, `image_verdicts.json`, and `report.md`.
- Bulky `raw_figs/` directory deleted from R2 after local verification and plate sync.
