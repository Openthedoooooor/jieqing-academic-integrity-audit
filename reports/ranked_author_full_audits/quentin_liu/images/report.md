# Full-Career Legal OA Image Forensics Audit — Quentin Liu (刘强)

- **ORCID**: `0000-0002-0999-9805`
- **Primary Institutions**: Sun Yat-sen University Cancer Center (SYSUCC) / State Key Laboratory of Oncology in South China / Dalian Medical University (DMU)
- **Audit Date (UTC)**: `2026-12-24`
- **Data Sources**: Strictly legal OA (`pmc-oa-opendata` public HTTPS S3 bucket + direct HTTP-200 OA publisher PDFs; zero paywall/403 bypass)

## 1. Corpus & Screening Summary

| Metric | Value |
|---|---:|
| Career total unique records (2006–2026) | **224** |
| Disambiguated homonyms purged | **0** |
| Excluded non-research entries (datasets / paratext / abstracts) | **9** |
| Already-corrected erratum/correction notices (FP-9, logged separately) | **12** |
| Retracted papers | **0** |
| Auditable papers | **203** |
| Papers with PMCID | **138** |
| Legal OA papers harvested (`112` S3 native fig papers = `779` files + `8` OA PDFs) | **120** |
| Paywalled / unverifiable papers (not accessed) | **83** |
| Atomic sub-panels extracted & screened | **7,200** |
| Intra-paper non-overlap pairs scanned (`IoA >= 0.35` suppressed) | **299,260** (top **12,000** RANSAC-verified) |
| Cross-paper BoVW/cosine top-K pairs verified | **2,000** |
| Raw hits (`intra` / `cross`) | **744** / **1** |
| Visually inspected Inferno diffmap plates (`plates/`) | **26** (+ **8** full-parent context crops, **2.25 MB** total) |

## 2. Verdict Summary (0% Visual False Positives)

- **Confirmed Cross-Paper Image Duplications**: **0**
- **Confirmed Raw Microscopy / Western Blot Image Duplications or Splices**: **0**
- **Confirmed Intra-Paper Quantification Bar-Chart Duplication**: **1** (`C05`, middle author)
- **Confirmed Publisher/PMC Upload Figure-File Substitution**: **1** (`C15`, production error — **not** fabrication)
- **Suspected Low-Severity Bar-Chart Anomalies (pending source data)**: **2** (`C11`, `C12`)
- **Inspected & Acquitted (FP-8 / Visual)**: **22**

## 3. Confirmed Findings (Fair Attribution)

### 3.1 `C05` — Confirmed Intra-Paper Bar-Chart Duplication (*Oncogene* 2021)
- **Paper**: `PMC7892343` | `PMID:33420374` | DOI: `10.1038/s41388-020-01617-0` | *PRMT1 enhances oncogenic arginine methylation of NONO in colorectal cancer*
- **Author role**: **middle** (`is_corresponding: false`)
- **Evidence**: `41388_2020_1617_Fig5_HTML.jpg` (`[216,769,361,915]` vs `[562,769,711,915]`), `orig`, `inliers=102`, `NCC=0.9892`, `HP_NCC=0.9734`.
- **Observation**: In Figure 5 (`plates/context/CTX_C05_PMC7892343_Fig5.jpg`), two adjacent transwell quantification bar charts (`EV` vs `PRMT1-OE`, `Migration` and `Invasion`; left cell line vs right `HCT8`) are pixel-identical, including identical error bars and significance brackets. The accompanying transwell micrographs are distinct. Because this involves a duplicated quantification chart on a middle-author paper, it is classified as a moderate figure-assembly/copy-paste error rather than raw image manipulation.

### 3.2 `C15` — Publisher/PMC Figure-File Substitution (*BMC Cancer* 2010)
- **Paper**: `PMC2837014` | `PMID:20181293` | DOI: `10.1186/1471-2407-10-68` | *Pluripotency-associated genes in human nasopharyngeal carcinoma CNE-2 cells are reactivated by a unique epigenetic sub-microenvironment*
- **Author role**: **last + corresponding**
- **Evidence**: `1471-2407-10-68-1.jpg` (36,085 bytes) vs `1471-2407-10-68-2.jpg` (36,225 bytes); `mean_abs_diff = 0.0473/255` (`max = 9.0/255`); IF sub-panel `NCC=0.9997`, `HP_NCC=0.9995`.
- **Observation**: EuropePMC full-text XML confirms Figure 1's caption describes *Hoechst 33342 SP FACS in CNE-2 cells*, whereas Figure 2's caption describes *CD133-PE FACS and CD133/DAPI immunofluorescence in SK-N-CH cells*. Both S3 JPEG files display Figure 2's image (`plates/context/CTX_C15a_PMC2837014_Fig1.jpg` and `CTX_C15b_PMC2837014_Fig2.jpg`). This is a clear **figure-file upload/packaging substitution**, **not** evidence of data fabrication.

## 4. Suspected Low-Severity Bar-Chart Anomalies

- **`C11` (`PMC5109251`, `PMID:27845389`, *Scientific Reports* 2016, middle author)**: Figure 3F (`srep37052-f3.jpg`, `NCC=0.9580`, `HP_NCC=0.8797`, `inliers=78`) shows nearly identical 6-bar cell-viability plots for `BEL7402` and `HepG2`. Raw source data is required to distinguish an accidental bar-chart copy-paste from genuinely similar viability percentages.
- **`C12` (`PMC6214949`, `PMID:30389909`, *Cell Death and Disease* 2018, middle + corresponding)**: The normalized ~100% mutant negative-control bars (`psi-ESR2-Mut`) in Fig 4c and Fig 4d (`NCC=0.9972`, `HP_NCC=0.9916`, `inliers=41`) appear visually indistinguishable, while the experimental `psi-ESR2-WT` bars differ strongly in opposite directions.

## 5. Already-Corrected Notices (FP-9, 0 Retractions)

Twelve published correction/corrigendum notices (2021–2026) were identified in the disambiguated corpus and excluded from primary image matching: *Journal of Oncology* (2021, `PMC7935607`), *Molecular Cancer Therapeutics* (2022, `PMID:35506259`), *Molecular Cancer* (2023, `PMC10474616`), *Cell Death and Disease* (2024, `PMC11349888`), *Nature Aging* (2025, `PMID:41028500`), *STTT* (2025, `PMC12405508`), *Cell Death and Disease* (2025, `PMC12511391`), *Nature Communications* (2025, `PMC12706085`), *Nature Communications* (2026, `PMC12923848`), *Cell Communication and Signaling* (2026, `PMC13371667`), *Apoptosis* (2026, `PMID:42693215`), and *Oncotarget* (2026, `PMC13637959`).

## 6. Key Acquitted Plates (FP-8 & Visual Controls)

- **`C01` (sole cross-paper hit, `PMC7360234` vs `PMC7969267`)**: Shared Cochrane risk-of-bias text header in *Medicine*.
- **`C08` (`PMC6281615`, *Cell Death and Disease* 2018)**: Confirmed via full Fig 3d context to be a legitimate split-channel `DAPI` vs `H3S10p` Merge overlay.
- **`C10`, `C17`**: Split-channel multi-fluorescence overlays.
- **`C20` (`PMC8971511`, *STTT* 2022)**: Visually distinct RT-PCR gel bands (`AURKA`, `METTL3`/`YTHDC1`, `RBM4-FL`, `RBM4-S`, `ACTB`).
- **`C26` (`PMC4741858`, *Oncotarget* 2015)**: Confirmed via full Fig 2H and Fig 4B context to be the same labeled meta-analysis subgroup legitimately republished in a summary figure.
- Remaining plates (`C02`–`C04`, `C06`, `C07`, `C09`, `C13`, `C14`, `C16`, `C18`, `C19`, `C21`–`C25`) acquitted as schematic icons, world-map/bar/forest-plot templates, t-SNE/UMAP recolorings, shared baseline controls, pyrosequencing templates, or repeated text legends. See `image_verdicts.json` for complete per-plate records.
