# Task Force BH-GPU-Image — Bo Huang Non-OA / Paywalled PDF Visual Image Forensics Report

**Generated:** `2026-12-20T23:33:19` | **Hardware:** RTX 5060 (`peak VRAM 2189.2 MB`, `OMP_NUM_THREADS=1`) | **Runtime:** `1178.05 s`

## Executive Summary

- **Corpus audited:** **51** unique-MD5 PDFs (**40** unique studies across *Science*, *Sci Transl Med*, *Sci Immunol*, *Immunity*, *Molecular Cell*, *Cancer Cell*, *Nat Commun*, *CMI*, *STTT*, *Cell Res*, *Cell Discov*, *Oncogene*, *JCI* main+supp, *Protein & Cell*, etc.).
- **Panels extracted & screened:** **732** raw figures → **2,842** photo panels + **3,026** chart/FACS panels → **2,352** photo pairs + **400** chart pairs geometrically verified on GPU (DINOv2 + D4 dihedral + RGB/channel splits + RANSAC homography).
- **Raw GPU hits triaged (635 total):**
  - `516` `SAMEPAPER_CROSSDOC`: Expected Cell Press dual-embedding mirrors (Supplemental Figures embedded both inside Main PDF and standalone Supp PDF).
  - `1` `CROSSPAPER`: Manually **REJECTED** (two distinct generic brightfield single cells, anti-transpose artifact).
  - `10` `CROSSFIG`: **3 REAL** (2 papers: `PMID 24149070` [2 links], `PMID 23250412` [1 link]) + **7 BENIGN/FP** (Graphical Abstract thumbnails, split GFP/RFP or FITC/Cy3 channels, clipart icons, text-only labels).
  - `108` `SAMEFIG`: **4 REAL** (2 papers: `PMID 24149070` [3 links forming a 4-way clique with the 2 CROSSFIG links], `PMID 31649305` [1 link]) + **104 BENIGN/FP** (split fluorescence/DIC channels, Venn diagrams, symmetric correlation matrices, icons).
- **Verified 0.0%-FP Findings:** **3 distinct papers with L1 image duplication** (**2 `NEW_UNCORRECTED`** + **1 `EXPRESSION_OF_CONCERN_ACTIVE`**), **0** confirmed cross-paper duplications across the 40-study corpus.
- **Flagship Top-Journal Clean Status:** Zero verified duplications found in *Science* 2024, *Sci Transl Med* 2025/2023 (including raw blot PDFs), *Sci Immunol* 2020, *Immunity* 2024 & 2019 (2025 erratum), *Molecular Cell* 2022, *Cancer Cell* 2018/2017/2016, *JCI* 2023 (main + 18.5 MB supp), *Cell Res*, *Cell Discov*, *STTT*, *Oncogene*, and *CMI* 2026.

## Verified L1 Findings

| ID | Status | Paper (Journal, Year) | DOI / PMID | Duplicated Panels | GPU Metrics |
|---|---|---|---|---|---|
| `BH-NONOA-L1-01` | **NEW_UNCORRECTED** | Nature Communications (2013) | `10.1038/ncomms3508` / `24149070` | Fig. 1c PEPCK (Liver cancer, Fasting -) | Fig. 1c PEPCK (Liver cancer, Fasting +) | Fig. 1c G6Pase (Liver cancer, Fasting -) | Fig. 2c 11beta-HSD1 (Hepatoma) | 5 pairwise matches: inliers=114..382, NCC=0.752..0.839, HP=0.665..0.783 (ori=orig, shifted crops) |
| `BH-NONOA-L1-02` | **EXPRESSION_OF_CONCERN_ACTIVE** | Nature Communications (2012) | `10.1038/ncomms2282` / `23250412` | Fig. 1e Control (H22 cells, 72 h assay, p.3) vs Fig. 5a Control (H22 cells, 48 h MP-generation assay, p.6) | inliers=127, NCC=0.8392, HP=0.7202 (ori=orig, shifted crop) |
| `BH-NONOA-L1-03` | **NEW_UNCORRECTED** | Cellular & Molecular Immunology (2020) | `10.1038/s41423-019-0313-2` / `31649305` | Fig. 6i day 1 Con (col 1) vs IgG (col 4) (p.9) | inliers=66, NCC=0.9858, HP=0.8800 (ori=orig, ~1.08x rescaled & shifted) |

## Detailed Evidence

### BH-NONOA-L1-01 — Nature Communications 2013 (`PMID 24149070`, `NEW_UNCORRECTED`)
- **Title:** Switch of glycolysis to gluconeogenesis by dexamethasone for treatment of hepatocarcinoma.
- **DOI:** `10.1038/ncomms3508` | **Publisher notice:** None on PubMed or Crossref (checked 2026-12-20)
- **Panels:** Fig. 1c PEPCK (Liver cancer, Fasting -) | Fig. 1c PEPCK (Liver cancer, Fasting +) | Fig. 1c G6Pase (Liver cancer, Fasting -) | Fig. 2c 11beta-HSD1 (Hepatoma)
- **Assessment:** Four panels claiming two distinct physiological states (Fasting - vs +) and three distinct target proteins (PEPCK, G6Pase, 11beta-HSD1) are overlapping shifted crops of a single original IHC micrograph.
- **Proof Plate:** ![BH-NONOA-L1-01](evidence/plate_01_PMID24149070_4way_IHC.jpg)

### BH-NONOA-L1-02 — Nature Communications 2012 (`PMID 23250412`, `EXPRESSION_OF_CONCERN_ACTIVE`)
- **Title:** Delivery of chemotherapeutic drugs in tumour cell-derived microparticles.
- **DOI:** `10.1038/ncomms2282` | **Publisher notice:** Editorial Expression of Concern published 2025-08-15 (Nat Commun 16:7609; doi:10.1038/s41467-025-62941-1; PMID 40817264)
- **Panels:** Fig. 1e Control (H22 cells, 72 h assay, p.3) vs Fig. 5a Control (H22 cells, 48 h MP-generation assay, p.6)
- **Assessment:** Top-left region of Fig. 1e Control matches bottom-right region of Fig. 5a Control cell-for-cell despite representing separate 72 h vs 48 h assays with no reuse disclosure.
- **Proof Plate:** ![BH-NONOA-L1-02](evidence/plate_02_PMID23250412_Fig1e_vs_Fig5a.jpg)

### BH-NONOA-L1-03 — Cellular & Molecular Immunology 2020 (`PMID 31649305`, `NEW_UNCORRECTED`)
- **Title:** Macrophages reprogrammed by lung cancer microparticles promote tumor development via release of IL-1β.
- **DOI:** `10.1038/s41423-019-0313-2` | **Publisher notice:** None on PubMed or Crossref (checked 2026-12-20)
- **Panels:** Fig. 6i day 1 Con (col 1) vs IgG (col 4) (p.9)
- **Assessment:** Identical single tumor cell and surrounding fibrin-gel hairline fibers (inverted-Y fiber at 12-1 o'clock, pale diagonal fiber at 7 o'clock, rim notch at 5 o'clock) reused between Con and IgG groups at ~1.08x zoom.
- **Proof Plate:** ![BH-NONOA-L1-03](evidence/plate_03_PMID31649305_Fig6i_Con_vs_IgG.jpg)

## Publisher Notices Confirmed in Target Corpus (Live PubMed / Crossref)

- `PMID_23250412` (`10.1038/ncomms2282`): Editorial Expression of Concern (2025-08-15, doi:10.1038/s41467-025-62941-1, PMID 40817264)
- `Immunity_2019_CEBPb` (`10.1016/j.immuni.2019.06.014`): Erratum (2025-07-08, doi:10.1016/j.immuni.2025.06.015, PMID 40562039)
- `PMID_29491374` (`10.1038/s41467-018-03225-9`): Publisher Correction (2018-05-01, Fig. 5n/5o, doi:10.1038/s41467-018-04169-w, PMID 29717137)
- `PMID_35864538` (`10.1186/s13045-022-01315-2`): Correction (2022-07-31, doi:10.1186/s13045-022-01323-2, PMID 35909099)
