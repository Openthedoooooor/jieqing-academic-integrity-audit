# Modality 3 — Legal OA Image Forensics Report: Rank 75 Wei Li (李卫)

- **Target Author**: Wei Li (`李卫`), ORCID `0000-0002-6235-0749`
- **Career Trajectory**: Institute of Zoology, CAS (Beijing, 2009–2021) → Guangzhou Women and Children's Medical Center / GSPGH, Guangzhou Medical University (2021–present)
- **Research Domain**: Ubiquitin, autophagy, meiosis, spermatogenesis, sperm flagellum / cilia
- **Identity Guardrail**: Strictly anchored to Modality 1's verified 119-paper clean ledger (`career_ledger.csv`). All same-institute homonym **Wei Li (`李伟`, Qi Zhou lab / CRISPR / haploid ESCs)** papers and 129 non-`李卫` cached asset directories were **purged** before final CV screening. Note also that OpenAlex ID `A5100318238` is heavily polluted with non-IOZ homonyms across unrelated Chinese institutions and was **not** used unfiltered.

---

## 1. Clean Corpus & Screening Denominators

| Metric | Count |
|---|---:|
| Clean verified Wei Li (`李卫`) papers (113 peer-reviewed + 6 preprints) | **119** |
| — `IOZ_CAS_PI_era` / `GWCMC_GSPGH_PI_era` / `Lanzhou_edu_era` | 66 / 52 / 1 |
| — `corresponding_last` / `co_corresponding` / `middle` / `first` | 67 / 16 / 34 / 2 |
| OA candidates with PMCIDs (paywalled/no OA link: 38) | **81** |
| Legally harvested from NCBI PMC OA S3 bucket (56 native figs + 1 PDF) | **57** |
| — `s3_not_found` / `s3_xml_only_no_figs_pdf` | 23 / 1 |
| Native-DPI figure files downloaded (+ 1 PDF; 192.3 MB temp on R2, cleaned) | **428** |
| Papers CV-scanned | **56** |
| Total panels extracted (426 full + 2,078 sub; 1,946 bio-like + 558 plot-like) | **2,504** |
| Panels RootSIFT-indexed | **2,464** |
| Exact cross-paper / cross-figure MD5 hits | **0** |
| Intra-paper pairs evaluated → raw hits (306 cross-fig + 379 same-fig) | **67,104 → 685** |
| Cross-paper shortlisted pairs evaluated → raw hits (4 bio-like) | **2,000 → 5** |
| Deduplicated 300-DPI evidence plates rendered & inspected via `read_file` (`high`) | **25** (3.06 MB) |
| **Visually verified suspicious image duplications / manipulations** | **0** |

---

## 2. Live Errata, Corrections & Retractions Check

EuropePMC live screening across **all 119** verified Wei Li (`李卫`) DOIs/PMIDs returned:
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Primary Author/Publisher Corrections**: **0**
- **Consortium Errata**: **1** — *Autophagy* 2016, `"Guidelines for the use and interpretation of assays for monitoring autophagy (3rd edition)"` (`doi:10.1080/15548627.2015.1100356`, Erratum: `Autophagy 2016;12(2):443`, `doi:10.1080/15548627.2016.1147886`). Wei Li is middle author #1,202 / 2,474.

*(Note: Broad name-based searches in EuropePMC also surface retractions/corrections for unrelated `Wei Li` homonyms — e.g., Nankai University *Nature Cancer* 2026 retraction, Kunming IOZ *BMC Bioinformatics* 2020 correction, Fudan *Nature Communications* 2019 correction — and for the Beijing IOZ-CAS same-institute homonym `李伟`. None of those belong to Wei Li `李卫`.)*

---

## 3. Visual Verification Gate — All 25 Plates Classified

Every rendered evidence plate was visually inspected locally via `read_file` (`MediaResolution="high"`). **All 25/25 are benign false positives (0 true positives):**

| # | Plate | Scope | Visual Verdict | Explanation |
|---|---|---|---|---|
| 01 | `plates/plate_01_cross_paper_PMC8981650_PMC8047140.jpg` | `cross_paper` | BENIGN_FP | Scale-bar text match (`10 μm` vs `1 μm`) across unrelated testis section & DAPI nuclei |
| 02 | `plates/plate_02_cross_paper_PMC8981650_PMC13711846.jpg` | `cross_paper` | BENIGN_FP | Scale-bar text match (`10 μm` vs `2 μm`) across unrelated testis section & sperm head |
| 03 | `plates/plate_03_cross_paper_PMC8047140_PMC13711846.jpg` | `cross_paper` | BENIGN_FP | Scale-bar text match (`1 μm` vs `2 μm`) across unrelated DAPI nuclei & sperm head |
| 04–08 | `plates/plate_04_...` to `plates/plate_08_...` (`PMC9450966`) | `cross_figure_intra` | BENIGN_FP | Publisher (*Autophagy*, T&F) archives dual Online Color (`_OC`) and Print B&W (`_PB`) renditions of identical figures |
| 09 | `plates/plate_09_cross_figure_intra_PMC11670705_PMC11670705.jpg` | `cross_figure_intra` | BENIGN_FP | Graphical abstract (`ga1`) vs schematic summary figure (`gr7`) |
| 10 | `plates/plate_10_cross_figure_intra_PMC13842929_PMC13842929.jpg` | `cross_figure_intra` | BENIGN_FP | Genotype text label match (`Wtap^flox/flox; GDF9-Cre`) between Fig 1 ovary header & Fig 3 bar-chart axis |
| 11 | `plates/plate_11_cross_figure_intra_PMC8047140_PMC8047140.jpg` | `cross_figure_intra` | BENIGN_FP | Scale-bar text match (`1 μm`) between distinct nuclear fields |
| 12 | `plates/plate_12_cross_figure_intra_PMC7314539_PMC7314539.jpg` | `cross_figure_intra` | BENIGN_FP | Label match (`Zygotene`) between distinct chromosome spreads |
| 13 | `plates/plate_13_cross_figure_intra_PMC13711846_PMC13711846.jpg` | `cross_figure_intra` | BENIGN_FP | Label match (`Step 9-10`) between distinct spermatid IF images |
| 14 | `plates/plate_14_cross_figure_intra_PMC5988695_PMC5988695.jpg` | `cross_figure_intra` | BENIGN_FP | Genotype text match (`Stra8-Trf1-/-`) between Fig 2 histology & Fig 5 WB/IF |
| 15 | `plates/plate_15_cross_figure_intra_PMC7314539_PMC7314539.jpg` | `cross_figure_intra` | BENIGN_FP | Label/scale match (`Pachytene-like`, `5 μm`) between distinct chromosome spreads |
| 16 | `plates/plate_16_cross_figure_intra_PMC5175339_PMC5175339.jpg` | `cross_figure_intra` | BENIGN_FP | Genotype/stage label match between distinct spreads |
| 17 | `plates/plate_17_cross_figure_intra_PMC12956812_PMC12956812.jpg` | `cross_figure_intra` | BENIGN_FP | Stacked bar-chart template match with distinct values (32%/68%, 87%/13% vs 79%/21%, 80%/20%) |
| 18 | `plates/plate_18_same_figure_PMC11891003_PMC11891003.jpg` | `same_figure` | BENIGN_FP | Legitimate 2× zoom inset (`50 μm` → `25 μm`, scale 0.500) |
| 19 | `plates/plate_19_same_figure_PMC8349662_PMC8349662.jpg` | `same_figure` | BENIGN_FP | Legitimate split-channel (red) vs merged RGB view |
| 20 | `plates/plate_20_same_figure_PMC8724571_PMC8724571.jpg` | `same_figure` | BENIGN_FP | Legitimate zoom inset (`200 μm` → `50 μm`, scale 0.420) |
| 21 | `plates/plate_21_same_figure_PMC13842929_PMC13842929.jpg` | `same_figure` | BENIGN_FP | Legitimate zoom inset (`50 μm` → `20 μm`, scale 0.636) |
| 22 | `plates/plate_22_same_figure_PMC10117269_PMC10117269.jpg` | `same_figure` | BENIGN_FP | Legitimate zoom inset (scale 0.398) |
| 23 | `plates/plate_23_same_figure_PMC8724571_PMC8724571.jpg` | `same_figure` | BENIGN_FP | Legitimate zoom inset (scale 0.421) |
| 24 | `plates/plate_24_same_figure_PMC10415156_PMC10415156.jpg` | `same_figure` | BENIGN_FP | Legitimate split-channel (green) vs merged RGB view |
| 25 | `plates/plate_25_same_figure_PMC13842929_PMC13842929.jpg` | `same_figure` | BENIGN_FP | Legitimate split-channel (red) vs merged RGB view |

---

## 4. Conclusion

**CLEAN (0 confirmed image integrity findings)** across the 56 legally accessible OA papers (2,504 extracted panels, 67,104 intra-paper pairs + 2,000 cross-paper shortlisted pairs) strictly attributed to **Wei Li (`李卫`, ORCID `0000-0002-6235-0749`)**. No retractions, no expressions of concern, and no primary corrections were identified in the 119-paper verified corpus.
