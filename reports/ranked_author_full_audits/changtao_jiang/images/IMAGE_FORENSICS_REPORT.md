# Modality 3 Report: Legal OA Image Forensics — Changtao Jiang (姜长涛, Rank 56)

**Institution**: Peking University Health Science Center  
**ORCID**: `0000-0002-5206-2372` | **OpenAlex**: `A5004463159`  
**Audit Standard**: 2-Stage CV (`8-dihedral HP-NCC` + `RootSIFT/RANSAC` + `LSH`) + Native-DPI Evidence Plates + Mandatory `read_file` Visual Verification Gate (`MediaResolution="high"`)

---

## 1. Exact Clean Denominators

| Stage | Count | Notes |
|---|---:|---|
| Raw merged records (ORCID + EuropePMC + PubMed) | 800 | ORCID=145, EuropePMC=796, PubMed efetch=792 |
| **Disambiguated primary articles** | **164** | 636 rejected/notice records; **0 retracted**, **8 PubMed `ErratumIn` notices** |
| Primary role breakdown | first=`6`, last=`42`, middle=`110`, unknown=`6` | Strictly separated by author position |
| Articles with PMCID | **93** | Pre-Proofig (2010–2021)=`61`, Post-Proofig (2022–2026)=`32` |
| **Legally OA figure packages downloaded (AWS `pmc-oa-opendata` S3)** | **51 / 93** | 24 absent from S3; 18 XML/metadata-only; 3/4 PMCID erratum papers downloaded |
| Native-DPI figures extracted | **357** | Publisher-native JPG/PNG/TIF |
| Atomic sub-panels segmented & screened | **2,491** | `histology_color=335`, `western_blot=488`, `fluorescence=68`, `chart_or_other=1,600` |
| Cross-paper raw CV alerts | **4** | All 4 visually inspected → **0 confirmed duplicates** |
| Intra-paper raw CV alerts | **778** | Top 18 distinct `(pmcid, fig_a, fig_b)` pairs visually inspected |
| **Evidence plates visually inspected via `read_file`** | **22 / 22** | `MediaResolution="high"` on every plate |
| **New unretracted `L1` / `L2` image hits** | **0 / 51** | **`51 / 51` (`100.0%` CLEAN) of new unretracted image duplication** |
| Existing Journal Notice / Ground-Truth Recall (`BLUE`) | **1** | `PMC11628856` (*APSB* 2024, middle author — already corrected by Erratum `PMC12069109`) |

---

## 2. Visual Verification Results (All 22 Plates Inspected)

### Existing Journal Notice (Ground-Truth Recall — NOT a New Unretracted Hit)
- **`INTRA #01` — `PMC11628856`** (`PMID 39664433`, `10.1016/j.apsb.2024.09.010`, *Acta Pharmaceutica Sinica B* 2024, **middle author**):  
  - Pair: `PMC11628856_gr5.jpg` (Figure 5) vs `PMC11628856_gr7.jpg` (Figure 7) — **100% pixel-identical** (`inliers=421`, `HP-NCC=1.000`, `Raw-NCC=1.000`, pure solid-black 4× Inferno diffmap).  
  - Live status check: **March 2025 Erratum `PMC12069109` (`PMID 40370555`, `10.1016/j.apsb.2024.12.022`)** formally documents that Figure 5 was incorrectly delivered in the HTML version (and updates a representative liver staining image for `aADM2-tg` in both HTML and PDF).  
  - **Classification**: `BLUE — Existing Journal Notice (Ground-Truth Recall)`, excluded from new unretracted `L1` counts. Serves as positive internal recall validation for the 2-stage CV pipeline.  
  - Plate: [plate_intra_01_PMC11628856_vs_PMC11628856.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/changtao_jiang/images/plates/plate_intra_01_PMC11628856_vs_PMC11628856.jpg)

### Cross-Paper Candidates (4 / 4 Benign False Positives)
| Plate | Pair | Transform / Score | Visual Verdict |
|---|---|---|---|
| `CROSS #01` | `PMC5708799` (2017) vs `PMC11070703` (2024) | `HFlip_Rot270`, `HP-NCC=0.785` | **BENIGN FP** — solid black bar column (`FC`) vs dark colonoscopy lumen |
| `CROSS #02` | `PMC11199146` (2024) vs `PMC5986769` (2018) | `HFlip_Rot90`, `HP-NCC=0.678` | **BENIGN FP** — distinct IF assays (cardiomyocyte fibers vs JC-1 dots), matched on dark 2×2 grid |
| `CROSS #03` | `PMC5708799` (2017) vs `PMC12709717` (2025) | `Orig`, `HP-NCC=0.207` | **BENIGN FP** — black bar column (`FC`) vs 4-panel IF strip |
| `CROSS #04` | `PMC5708799` (2017) vs `PMC7298042` (2020) | `Rot180`, `HP-NCC=0.105` | **BENIGN FP** — black bar column (`FC`) vs liver H&E |

### Remaining Intra-Paper Candidates (`INTRA #02`–`#18`: 17 / 17 Benign)
- `INTRA #02` (`PMC9136617`, *APSB* 2022): Graphical abstract (`ga1`) intentionally reusing Figure 8 schematic.
- `INTRA #03` (`PMC9970020`, *Hepatology* 2023): Graphical abstract (`g001`) intentionally reusing Figure 8F schematic.
- `INTRA #04`, `#13`, `#14` (`PMC6013933`, *EBioMedicine* 2018, **last author**): Distinct Lyso-PC bar charts and distinct Western blots (`CASP1`/`IL1β`/`β-actin`) sharing identical protein/x-axis labels; band shapes and background specks clearly differ on zoom/diffmap.
- `INTRA #05`, `#07` (`PMC7559542`, *Redox Biol* 2020, **last author**): Distinct bar charts with different bar heights/cohorts sharing labels (`Liver weight/BW`, `Hif1a fl/fl + Veh/HHcy`).
- `INTRA #06` (`PMC7298042`, *Nat Commun* 2020): Distinct mRNA bar+dot charts (`Fig 2c` vs `Fig 5c`, different data points).
- `INTRA #08` (`PMC9276920`, *Front Endocrinol* 2022): Shared `"DR"` text box in mediation diagrams (Fig 4 vs Fig 5).
- `INTRA #09` (`PMC5512213`, *Redox Biol* 2017): Distinct ceramide bar charts (`Saline/PM2.5` vs `Con/BaP`).
- `INTRA #10` (`PMC9226200`, *Protein & Cell* 2022): `Fig 1a` t-SNE embedded inside `Fig 2p` summary schematic.
- `INTRA #11` (`PMC5986769`, *Cell Death Dis* 2018): Matched on text `"prohibitin 2"`.
- `INTRA #12`, `#16` (`PMC7977473`, *Theranostics* 2021): Distinct bar+dot charts & distinct Western blots (`Ad-Ctrl/Ad-MAFG` vs `Floxed/LivKI`) sharing CYP gene labels.
- `INTRA #15`, `#17` (`PMC10427379`, *Adv Sci* 2023): Review article reusing the same colon anatomy schematic template.
- `INTRA #18` (`PMC11199146`, *Nat Metab* 2024): Distinct uncropped `IB: Strep (palm)` blots (`Fig 5d` vs `Extended Data Fig 8a`), matched on label and `kDa` ticks.

---

## 3. Scope Caveats
- 42 of 93 PMCID papers did not expose loose native figures or PDFs in official AWS `pmc-oa-opendata` S3 (24 absent; 18 XML/metadata-only).
- 71 of 164 career articles lack PMCIDs (subscription-only journals).
- Findings apply strictly to the **51 legally accessible OA S3 figure packages** (357 native figures, 2,491 sub-panels).
