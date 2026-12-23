**[简体中文](../../具体案例/黄波_中国医学科学院基础医学研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Investigative Report on Scientific Data and Image Integrity (Bo Huang · Institute of Basic Medical Sciences, CAMS)

> **Subject of review**: **317** peer-reviewed papers bearing the authorship of Bo Huang (Institute of Basic Medical Sciences, Chinese Academy of Medical Sciences / Peking Union Medical College), published 2002–2026  
> **Source basis**: Faithful English translation of the complete 119-page investigative report PDF, preserving every chapter, numerical recomputation table, image-comparison finding, and all 39 core visual plates. All decimal-point formatting artifacts from Chinese PDF extraction have been verified directly against the underlying read-only source spreadsheets where applicable. For the complete 317-paper bibliography, publication-status ledger, and raw verification files, see [`tables/`](../../具体案例/黄波_中国医学科学院基础医学研究所/tables/) and [`原始数据与复核材料/`](../../具体案例/黄波_中国医学科学院基础医学研究所/原始数据与复核材料/).

---

## Page 2 · Executive Overview

### Assessment of Serious Concerns and Suspected Fabrication

This investigation covers the bibliographic and publication records of 317 papers. Of these, 21 underwent dedicated image forensics review, and 5 simultaneously underwent source-data recomputation. Deduplicated by paper, **9 papers** fall into the three priority review categories below.

- **9 papers** — Priority review (deduplicated total)
- **5 papers** — Questionable data-generation patterns (source data)
- **4 papers** — Image reuse (including 2 with conflicting experimental conditions)

### Three Priority Issue Categories and Evidence

| Issue Category | Papers | Primary Basis and Assessment |
| --- | ---: | --- |
| Anomalous data patterns suggestive of computational generation | 5 | Papers 01–05. Source spreadsheets show uniform group-wide shifts, exact midpoints, or fixed differences. In Papers 01 and 02 in particular, the basis for independent measurement is seriously called into question. |
| Image reuse with conflicting experimental conditions | 2 | Papers 06 and 11. Images from the same source are labeled as mutually exclusive feeding states or distinct observation time points. Whether the images faithfully represent the stated experiments is seriously called into question. |
| Clear image reuse; nature undetermined | 2 | Papers 07 and 08. Shared controls or identical electron microscopy fields appear in multiple panels. Existing legends do not establish sample provenance; experimental design may permit reuse. |

### Specific Basis for Suspected Fabrication

In **Paper 01**, all eight columns of tumor volume increase by exactly 90 mm³. In **Paper 02**, all 28 triplets across two expression figures satisfy an exact midpoint relationship. Both anomalies occur at the source-data layer and cannot be explained by inadvertently selecting the wrong image. If computed values were reported as independent empirical measurements, replicate counts, within-group variance, and statistical inference would all be directly affected.

In **Papers 06 and 11**, images align over large areas under a single spatial transformation while the published labels denote mutually exclusive experimental conditions. The corresponding photographs are insufficient to establish two independent observations. Paper 11 carries an Editorial Expression of Concern; the underlying evidence and the editorial notice are counted together as a single paper.

The total of 9 papers aggregates all three categories. Whether fabrication can be formally established depends on original raw measurements, computational processing steps, and sample provenance. Available evidence neither classifies all 9 papers as fabrication nor establishes individual intent.

### Separately Listed Items

- **Papers 09 and 10** exhibit only localized similarity and are **not** included in the 9-paper priority count.
- The remaining **10 papers** of the 21-paper batch are excluded from both groups; 1 of them (**Paper 12**) has a published correction for a mislabeled image.
- Across **210 cross-paper pairs**, no confirmed shared experimental field of view was found.
- The remaining **296 papers** of the 317-paper bibliography were not subjected to equivalent depth of review.

---

## Page 3 · Executive Overview

### Nine Priority Review Papers and Two Local-Similarity Comparators

Priority review covers Papers 01–08 and 11. Papers 09 and 10 are retained strictly for comparison. Paper 11 carries a published Editorial Expression of Concern and is presented separately in the final chapter while retaining a Level I risk classification.

| Paper | Research Topic | Key Finding | Report Pages |
| --- | --- | --- | --- |
| 01 | Lithium carbonate and T cells | All 8 tumor-volume columns increase by 90 mm³; two additional intervals each show 7 columns with identical or near-identical increments. | 4–5 |
| 02 | AHR and tumor chemoresistance | All 28 triplets satisfy a midpoint relationship; 7 of 14 significance markers disagree with recomputation. | 6–9 |
| 03 | IDO1 and ROS rhythm | All 132 pairwise differences between KO and WT are integers; WT forms arithmetic progressions across 9 of 11 rows. | 10–13 |
| 04 | Succinate microparticles and macrophages | 100 of 120 triplets lie close to a midpoint; an additional near-constant offset appears across groups. | 14–17 |
| 05 | Ammonia detoxification and memory T cells | Six rows across two metabolites differ by an exact 3 percentage points; calibration cannot be excluded. | 18–21 |
| 06 | Dexamethasone and hepatocarcinoma | Histological images from distinct feeding groups overlap extensively. | 23–30 |
| 07 | Exosomes and lung metastasis | Comparisons across different genotypes share a wild-type control image. | 31 |
| 08 | Ammonia and effector T cells | The same electron microscopy field is used to illustrate multiple readouts. | 32 |
| 09 | Lung cancer microparticles and macrophages | Two single-cell contours appear similar, lacking background landmarks. | 33 |
| 10 | Hypoxia and breast cancer glycogen metabolism | Western blot bands from different cell lines appear similar; shared membrane unconfirmed. | 34 |
| 11 | Microparticle-mediated chemotherapy delivery | Cell micrographs at distinct time points correspond strongly; journal issued an Editorial Expression of Concern. | 105–116 |

### Why Data Anomalies Are Presented Before Image Issues

Image mis-selection cannot explain recurring nonzero increments or exact midpoint relationships in source spreadsheets. Copying an entire row verbatim produces zero differences. By contrast, batch calculations, imputation, or mislabeled summary columns can produce such regularities; adjudication depends on what experimental unit each column represents and how it was processed.

Page 22 details numerical recomputation methods. Page 52 maps report paper numbers to original archive IDs. Full titles, DOIs, and figure indices appear on Pages 54–73 and 114. The consolidated investigative opinion appears on Page 119.

---

## Page 4 · Numerical Audit / Paper 01 · *Nature Immunology*

### Fig. 4f Column-by-Column Recomputation of Tumor Volumes

`10.1038/s41590-023-01738-0` · `PMID 38263463` · `MOESM8` / `Fig. 4f` `C:J`, volume in mm³

Main text PDF p. 7 (Fig. 4d–f) describes OVA-B16 tumor monitoring; the legend for panel f specifies `n = 8` mice, mean ± s.e.m. The vertical axis is plotted in `10³ mm³`. The tables below retain the source spreadsheet scale. `C:J` reflects spreadsheet column order; whether each column consistently tracks the same mouse requires the randomization/grouping sheet.

#### Vehicle: Day 7 → Day 9 (`C4:J4` minus `C3:J3`)

| Column | Earlier Value | Later Value | Column Increment |
| --- | ---: | ---: | ---: |
| C | 83.1009375 | 173.1009375 | 90 |
| D | 77.69682 | 167.69682 | 90 |
| E | 62.054874 | 152.054874 | 90 |
| F | 74.613992 | 164.613992 | 90 |
| G | 67.3038765 | 157.3038765 | 90 |
| H | 53.18784 | 143.18784 | 90 |
| I | 34.47384 | 124.47384 | 90 |
| J | 65.4139125 | 155.4139125 | 90 |

#### LC: Day 15 → Day 17 (`C16:J16` minus `C15:J15`)

| Column | Earlier Value | Later Value | Column Increment |
| --- | ---: | ---: | ---: |
| C | 598.993056 | 898.993056 | 300 |
| D | 839.3934825 | 1139.393483 | 300.0000005 |
| E | 668.602469 | 968.602469 | 300 |
| F | 1041.22991 | 1341.22991 | 300 |
| G | 961.16832 | 923.896576 | -37.271744 |
| H | 711.63972 | 1011.63972 | 300 |
| I | 870.9682955 | 1170.968296 | 300.0000005 |
| J | 753.716016 | 1053.716016 | 300 |

In **Vehicle**, 8/8 columns increase by exactly `90`, meaning the between-column standard deviation is identical across both time points. In **LC**, 5 columns increase by exactly `300`, columns D and I exceed `300` by `0.0000005`, and column G drops by `37.271744`. Only at a tolerance of `0.000001` does LC yield 7/8 matching columns.

Repeated measurement of the same animals explains numerical correlation over time. Identical absolute increments, however, preserve every pairwise difference between columns—a far stricter constraint than merely exhibiting "similar curve trends."

---

## Page 5 · Numerical Audit / Paper 01 · *Nature Immunology*

### Full-Sheet Screen Identifies a Third Fixed-Increment Interval

`10.1038/s41590-023-01738-0` · `PMID 38263463` · 4 groups × 5 adjacent day pairs × 8 columns = 160 differences

#### CD8⁺ T + LC: Day 9 → Day 11 (`C29:J29` minus `C28:J28`)

| Column | Earlier Value | Later Value | Column Increment |
| --- | ---: | ---: | ---: |
| C | 145.994708 | 205.994708 | 60 |
| D | 62.468924 | 122.468924 | 60 |
| E | 57.486724 | 117.486724 | 60 |
| F | 116.279183 | 114.589876 | -1.689307 |
| G | 131.6574 | 191.6574 | 60 |
| H | 171.5047095 | 231.5047095 | 60 |
| I | 109.17248 | 169.17248 | 60 |
| J | 175.143749 | 235.143749 | 60 |

Except for column F, all 7 remaining columns increase by exactly `60`. Scanning all 20 adjacent-day intervals for the maximum number of columns lying within `0.000001` of a single integer yields the summary below. Dashes indicate intervals where fewer than two columns cluster near the same integer.

| Group | Day 7→9 | Day 9→11 | Day 11→13 | Day 13→15 | Day 15→17 |
| --- | :---: | :---: | :---: | :---: | :---: |
| Vehicle | `90 × 8` | — | — | — | — |
| LC | — | — | — | — | `300 × 7` |
| CD8⁺ T + Vehicle | — | — | — | — | — |
| CD8⁺ T + LC | — | `60 × 7` | — | — | — |

Three of the four groups exhibit one interval dominated by fixed or near-fixed integer increments. The published plot displays only group means and error bars, concealing individual-mouse trajectories.

- **Sorting by magnitude**: Sorting every row independently by size can break animal correspondence across days. Neither Day 7 nor Day 9 of Vehicle is monotonically ordered, so simple row-wise sorting cannot explain those two rows.
- **Measurement precision and imputation**: Fixed caliper increments can yield repeated trailing digits. Uniformly adding a value after missing measurements, applying a group-wide shift, or using a template conversion can also generate fixed differences, but neither the figure legend nor the methods section reviewed documents any such procedure.
- **How to resolve**: Audit raw length and width measurements, recording dates, volume formulas, and missing-data flags for each mouse—especially column G in LC and column F in CD8⁺ T + LC.

This is a *post hoc* screen targeting adjacent-day integer increments. It neither clears the remaining 17 intervals nor estimates the probability of intentional conduct.

![Annotated published Fig. 4f from Nature Immunology 2024 (Paper 01) paired with the three fixed-increment intervals](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_005.jpg)
*Figure 1 (Report p. 5): Published Fig. 4f from Paper 01 (`PMID 38263463`) alongside highlights of the three adjacent-day intervals exhibiting fixed or near-fixed integer increments (`+90`, `+300`, and `+60`).*

---

## Page 6 · Numerical Audit / Paper 02 · *Journal of Clinical Investigation*

### Twenty-Eight Triplets Across Two Expression Figures

`10.1172/JCI170753` · `PMID 38099490` · `Figure 5` `C3:H9` and `Supplementary Figure 5` `D4:I10`

Main PDF pp. 10–11 and Supplement pp. 11–12 report PPP1R3 family expression under DDP and 5-FU conditions, respectively. Both legends specify `n = 3`, mean ± SD, and two-tailed unpaired Student's *t*-test. The rightmost column reports `(value 3 − mean(value 1, value 2)) × 10⁹`.

| Fig. | Gene | Group | Range | Value 1 | Value 2 | Value 3 | Diff × 10⁹ |
| --- | :---: | --- | --- | ---: | ---: | ---: | ---: |
| 5B | A | Ctrl | C3:E3 | 0.917394502 | 1.090043594 | 1.003719048 | 0 |
| 5B | A | DDP | F3:H3 | 0.77261058 | 0.806182553 | 0.789396567 | 0.5 |
| 5B | B | Ctrl | C4:E4 | 3.044157201 | 3.904669456 | 3.474413328 | -0.5 |
| 5B | B | DDP | F4:H4 | 4.024038488 | 4.003047217 | 4.013542853 | 0.5 |
| 5B | C | Ctrl | C5:E5 | 4.057126318 | 5.28919978 | 4.673163049 | 0 |
| 5B | C | DDP | F5:H5 | 6.909946522 | 7.227560392 | 7.068753457 | 0 |
| 5B | D | Ctrl | C6:E6 | 0.633486108 | 0.676566708 | 0.655026408 | 0 |
| 5B | D | DDP | F6:H6 | 0.569604382 | 0.75899253 | 0.664298456 | 0 |
| 5B | E | Ctrl | C7:E7 | 0.707689431 | 0.680813511 | 0.694251471 | 0 |
| 5B | E | DDP | F7:H7 | 0.669473432 | 0.704585331 | 0.687029382 | 0.5 |
| 5B | F | Ctrl | C8:E8 | 0.603843801 | 0.308017563 | 0.455930682 | 0 |
| 5B | F | DDP | F8:H8 | 0.688895265 | 0.699184726 | 0.694039996 | 0.5 |
| 5B | G | Ctrl | C9:E9 | 0.042385887 | 0.052039062 | 0.047212474 | -0.5 |
| 5B | G | DDP | F9:H9 | 0.175876866 | 0.145416575 | 0.16064672 | -0.5 |
| S5B | A | Ctrl | D4:F4 | 0.923060228 | 1.083352928 | 1.003206578 | 0 |
| S5B | A | 5-FU | G4:I4 | 1.007772109 | 1.112414267 | 1.060093188 | 0 |
| S5B | B | Ctrl | D5:F5 | 3.053121888 | 3.777044262 | 3.415083075 | 0 |
| S5B | B | 5-FU | G5:I5 | 4.298837827 | 4.327114294 | 4.31297606 | -0.5 |
| S5B | C | Ctrl | D6:F6 | 6.406273186 | 8.265914573 | 7.33609388 | 0.5 |
| S5B | C | 5-FU | G6:I6 | 1.308907545 | 1.346358115 | 1.32763283 | 0 |
| S5B | D | Ctrl | D7:F7 | 1.544138805 | 2.094656 | 1.819397402 | -0.5 |
| S5B | D | 5-FU | G7:I7 | 1.140292177 | 1.33833629 | 1.239314234 | 0.5 |
| S5B | E | Ctrl | D8:F8 | 1.725177818 | 1.970960689 | 1.848069254 | 0.5 |
| S5B | E | 5-FU | G8:I8 | 1.886921884 | 1.968127666 | 1.927524775 | 0 |
| S5B | F | Ctrl | D9:F9 | 0.722864632 | 0.923967396 | 0.823416014 | 0 |
| S5B | F | 5-FU | G9:I9 | 0.875248175 | 0.829598917 | 0.852423546 | 0 |
| S5B | G | Ctrl | D10:F10 | 0.073972047 | 0.096029614 | 0.08500083 | -0.5 |
| S5B | G | 5-FU | G10:I10 | 0.012241745 | 0.029496917 | 0.020869331 | 0 |

For all **28/28 triplets**, the absolute residual does not exceed `0.0000000005`. The spreadsheet does not label the third column as a summary. Either two measurements plus their mean, or a mean flanked by symmetric endpoints, would generate this structure; ordering alone cannot establish which entry was computed. Because the published figures plot three individual dots and state `n = 3`, independent experimental records for each plotted dot—and which data entered the statistical tests—must be verified.

---

## Page 7 · Numerical Audit / Paper 02 · *Journal of Clinical Investigation*

### Significance Recomputation Against Published Figure Legends

`10.1172/JCI170753` · `PMID 38099490` · Gene C marked `***`, all others marked `NS` · Tested separately per figure

Two-tailed equal-variance unpaired Student's *t*-tests (`df = 4`) were computed on the listed source-table scale. Thresholds follow standard convention: `***` denotes `P < 0.001`; `NS` denotes `P ≥ 0.05`. "Mismatch" indicates a different significance tier.

| Fig. | Gene | Published Label | 3-Col *P* | Check | First-2-Col *P* | 3-Col *P* × 7 |
| --- | :---: | :---: | ---: | :---: | ---: | ---: |
| 5B | A | NS | 0.013465 | Mismatch | 0.135076 | 0.094253 |
| 5B | B | NS | 0.095843 | Match | 0.336941 | 0.670904 |
| 5B | C | `***` | 0.002854 | Mismatch | 0.063844 | 0.019975 |
| 5B | D | NS | 0.876674 | Match | 0.932641 | 1.000000 |
| 5B | E | NS | 0.601762 | Match | 0.774939 | 1.000000 |
| 5B | F | NS | 0.049486 | Mismatch | 0.248928 | 0.346401 |
| 5B | G | NS | 0.000251 | Mismatch | 0.019266 | 0.001758 |
| S5B | A | NS | 0.361447 | Match | 0.612558 | 1.000000 |
| S5B | B | NS | 0.012713 | Mismatch | 0.131423 | 0.088989 |
| S5B | C | `***` | 0.000410 | Match | 0.024560 | 0.002869 |
| S5B | D | NS | 0.026423 | Mismatch | 0.185837 | 0.184959 |
| S5B | E | NS | 0.347567 | Match | 0.601800 | 1.000000 |
| S5B | F | NS | 0.651563 | Match | 0.804894 | 1.000000 |
| S5B | G | NS | 0.001367 | Mismatch | 0.044513 | 0.009569 |

Using all three listed columns, **7/14** labels disagree with recomputation. In Fig. 5B, gene C yields `P = 0.002854` (still `< 0.01`, but above the published `0.001` threshold). Gene G yields `P = 0.000251` in Fig. 5B and `P = 0.001367` in Fig. S5B, yet both are labeled `NS`.

- **Alternative tests**: Applying a Bonferroni correction across 7 genes per panel (capped at `1.0`), gene G remains below `0.05` in both figures. The first-two-column column represents a sensitivity check assuming the third entry is a mean—not a recommendation to discard a data point.
- **Unresolved points**: If the authors ran tests on pre-normalized values, a different scale, or another multiplicity adjustment, *P*-values could differ. Original replicate files and statistical project files are unavailable. Welch and log-transformed checks are archived separately.

![Published Fig. 5B and Fig. S5B from JCI 2023 (Paper 02) showing PPP1R3 expression and significance labels](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_007.jpg)
*Figure 2 (Report p. 7): Published Fig. 5B (left) and Fig. S5B (right) from Paper 02 (`PMID 38099490`), compared against three-column Student's t-test recomputations.*

---

## Page 8 · Numerical Audit / Paper 02 · *Journal of Clinical Investigation*

### What Resetting the Time Axis Explains in Fig. S7L and S7M

`10.1172/JCI170753` · `PMID 38099490` · `Supplementary Figure 7` · `Ctrl` vs `R-DDP`

Main text p. 11 describes the chemoresistance model: after roughly 30 days of treatment, tumors resume growth and the authors compare growth kinetics of treated versus untreated groups. Supplement pp. 16–17 specify `n = 5` per group for S7L and S7M. Aligning the start of distinct phases has a legitimate experimental-design rationale.

#### First Block: S7L `Ctrl` vs S7M Header `R-DDP`

| L Row / M Row | Day L / M | D = N | E = O | F = P | G = Q | H = R |
| --- | :---: | ---: | ---: | ---: | ---: | ---: |
| 255 / 275 | 8 / 0 | 347.5666625 | 274.443904 | 325.33875 | 255.190824 | 238.887153 |
| 256 / 276 | 10 / 2 | 439.418296 | 349.091332 | 410.436477 | 325.550204 | 336.5690625 |
| 257 / 277 | 12 / 4 | 546.533728 | 483.380051 | 522.484256 | 438.436384 | 460.185264 |
| 258 / 278 | 14 / 6 | 707.098034 | 615.7160415 | 620.332208 | 583.938237 | 584.156346 |
| 259 / 279 | 16 / 8 | 759.085132 | 742.652064 | 725.0539225 | 665.7663375 | 684.699675 |
| 260 / 280 | 18 / 10 | 918.218182 | 858.95682 | 856.183666 | 805.406404 | 796.938254 |
| 261 / 281 | 20 / 12 | 1051.072 | 951.385 | 990.404 | 968.578884 | 851.1874125 |
| 262 / 282 | 22 / 14 | 1243.648469 | 1030.602496 | 1131.216987 | 1082.879928 | 981.393408 |
| 263 / 283 | 24 / 16 | 1314.802854 | 1238.105824 | 1298.267616 | 1287.565312 | 1138.793792 |
| 264 / 284 | 26 / 18 | 1536.195712 | 1448.299639 | 1651.913438 | 1453.743374 | 1330.339402 |
| 265 / 285 | 28 / 20 | 1845.106484 | 1698.617813 | 1933.54452 | 1606.545738 | 1216.714614 |

All **55/55** values in `D255:H265` and `N275:R285` are identical cell by cell (merged above). Days 8–28 in S7L map exactly to Days 0–20 in S7M; shifting the time origin reproduces the entire block.

What remains unresolved is the **group label**: on paper, `Ctrl` and `R-DDP` denote different treatments. If group headers or column order were swapped in S7M, a typesetting explanation may apply; original legends must be checked before treating the two plots as independent experiments.

![Published Supplementary Fig. 7L and 7M from JCI 2023 (Paper 02) showing overlapping tumor-volume curves](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_008.jpg)
*Figure 3 (Report p. 8): Published Supplementary Figures 7L and 7M from Paper 02 (`PMID 38099490`), used to verify the curve alignment and group labels against source-table coordinates.*

---

## Page 9 · Numerical Audit / Paper 02 · *Journal of Clinical Investigation*

### Five Differences in the Second Curve Block Cannot Be Explained by Date Shifting

`10.1172/JCI170753` · `PMID 38099490` · `Supplementary Figure 7` · `DDP` vs `Non-R`

`I266:M270` in S7L covers Days 30–38; `D275:H279` in S7M covers Days 0–8. The five columns pair `I/D`, `J/E`, `K/F`, `L/G`, and `M/H`.

| Fig. / Row | Day | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 |
| --- | :---: | ---: | ---: | ---: | ---: | ---: |
| L266 | 30 | 391.25025 | 198.368352 | 144.91602 | 125 | 399.757743 |
| M275 | 0 | 391.25025 | 198.368352 | 144.91602 | 125 | 399.757743 |
| L267 | 32 | 373.86135 | 257.941504 | 195.383477 | 197.10956 | 477.108144 |
| M276 | 2 | 373.86135 | 257.941504 | 195.383477 | 197.10956 | 477.108144 |
| **L268** | **34** | **548.4201984** | **263.723472** | **469.459288** | **241.818048** | **444.8832** |
| **M277** | **4** | **448.4201984** | **363.723472** | **369.459288** | **341.818048** | **344.8832** |
| L269 | 36 | 698.346063 | 487.623798 | 623.428421 | 439.961504 | 465.874982 |
| M278 | 6 | 698.346063 | 487.623798 | 623.428421 | 439.961504 | 465.874982 |
| L270 | 38 | 879.289583 | 552.524553 | 575.375518 | 729.8619 | 613.030542 |
| M279 | 8 | 879.289583 | 552.524553 | 575.375518 | 729.8619 | 613.030542 |

Twenty of the 25 values are identical. Subtracting S7L Day 34 from S7M Day 4 yields **`−100, +100, −100, +100, −100`** (mean shift `−20`). Resetting the time origin cannot alter any individual mouse's volume, and no single constant offset can produce alternating signs.

#### Cross-Check of Figure Legend Against Three-Group Source Means (`10³ mm³`)

| M Day | D:H (`Non-R`) | I:M (`R-Ctrl`) | N:R (`R-DDP`) |
| ---: | ---: | ---: | ---: |
| 0 | 0.252 | 0.240 | 0.288 |
| 2 | 0.300 | 0.317 | 0.372 |
| 4 | 0.374 | 0.381 | 0.490 |
| 6 | 0.543 | 0.516 | 0.622 |
| 8 | 0.670 | 0.664 | 0.715 |
| 10 | 0.877 | 0.858 | 0.847 |
| 12 | 1.031 | 1.014 | 0.963 |
| 14 | 1.211 | 1.252 | 1.094 |
| 16 | 1.420 | 1.447 | 1.256 |
| 18 | 1.594 | 1.591 | 1.484 |
| 20 | 1.738 | 1.788 | 1.660 |

- **Possible swapped headers**: In the figure on Page 8, the black `Non-R` marker sits near `0.49` on Day 4 and `1.66` on Day 20—closer to columns `N:R`. This visual read cannot substitute for the original plotting file.
- **Group attribution**: Even swapping `D:H` and `N:R` leaves the five ±100 differences unresolved. Original Day 34 records, animal IDs, plotting files, and correction history are unavailable.

---

## Page 10 · Numerical Audit / Paper 03 · *Nature Chemical Biology*

### How the Six Columns of Fig. 6b Vary

`10.1038/s41589-026-02161-w` · `PMID 41826762` · `MOESM11` / `Figure 6b` `B3:T13`

The publisher legend for Fig. 6b describes tumor growth comparing WT and IDO1-knockout cells (mean ± s.d., `n = 5` mice per group). In the source spreadsheet, WT occupies `C:H`, KO1 `I:N`, and KO2 `O:T`—six numeric columns per group, without animal IDs.

#### WT — All 11 Time Points (Source-Table Values)

| Row | Day | C | D | E | F | G | H |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 0 | 171.942 | 196.945 | 121.948 | 146.951 | 271.954 | 196.957 |
| 4 | 2 | 232.579 | 266.582 | 199.585 | 233.588 | 267.591 | 301.594 |
| 5 | 4 | 219.364 | 264.367 | 309.37 | 354.373 | 399.376 | 444.379 |
| 6 | 6 | 251.658 | 296.661 | 341.664 | 386.667 | 431.67 | 476.673 |
| 7 | 8 | 478.909 | 523.912 | 568.915 | 613.918 | 658.921 | 703.924 |
| 8 | 10 | 582.838 | 637.841 | 692.844 | 747.847 | 802.85 | 857.853 |
| 9 | 12 | 660.165 | 715.168 | 770.171 | 825.174 | 880.177 | 935.18 |
| 10 | 14 | 606.698 | 661.701 | 716.704 | 771.707 | 826.71 | 881.713 |
| 11 | 16 | 787.728 | 842.731 | 897.734 | 952.737 | 1007.74 | 1062.743 |
| 12 | 18 | 942 | 997.003 | 1052.006 | 1107.009 | 1162.012 | 1217.015 |
| 13 | 20 | 1015.165 | 1070.168 | 1125.171 | 1180.174 | 1235.177 | 1290.18 |

#### Adjacent Column Differences Within the Same Row

| Row | Day | D − C | E − D | F − E | G − F | H − G |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 0 | 25.003 | -74.997 | 25.003 | 125.003 | -74.997 |
| 4 | 2 | 34.003 | -66.997 | 34.003 | 34.003 | 34.003 |
| 5 | 4 | 45.003 | 45.003 | 45.003 | 45.003 | 45.003 |
| 6 | 6 | 45.003 | 45.003 | 45.003 | 45.003 | 45.003 |
| 7 | 8 | 45.003 | 45.003 | 45.003 | 45.003 | 45.003 |
| 8 | 10 | 55.003 | 55.003 | 55.003 | 55.003 | 55.003 |
| 9 | 12 | 55.003 | 55.003 | 55.003 | 55.003 | 55.003 |
| 10 | 14 | 55.003 | 55.003 | 55.003 | 55.003 | 55.003 |
| 11 | 16 | 55.003 | 55.003 | 55.003 | 55.003 | 55.003 |
| 12 | 18 | 55.003 | 55.003 | 55.003 | 55.003 | 55.003 |
| 13 | 20 | 55.003 | 55.003 | 55.003 | 55.003 | 55.003 |

Every adjacent difference in rows 5–7 is exactly **`45.003`**, and in rows 8–13 exactly **`55.003`**. Rows 3 and 4 show sign reversals. The earlier characterization "arithmetic progression on every day" should be narrowed to **9/11 rows**. Notably, the constant spacing runs across *columns on the same date*, not along a single mouse's trajectory over time.

Column H equals the mean of columns C–G on **0/11** rows, ruling out the simple explanation that the sixth column is always a summary mean of the first five. Whether an extra animal or excluded column is present remains unconfirmed.

---

## Page 11 · Numerical Audit / Paper 03 · *Nature Chemical Biology*

### Uniform Shifts Across Genotypes and Drug Groups

`10.1038/s41589-026-02161-w` · `PMID 41826762` · `MOESM11` / Fig. 6b rows 3–13 vs same-row Fig. 6a control

Each group's 6 columns are paired left-to-right with WT. `× 6` indicates that all 6 column differences are identical. Columns `Y:AD` of Fig. 6a report `1-MT 50 mg/kg`, starting on Day 1 (one day later than the same row in Fig. 6b). Pairing tests spreadsheet structure, not individual animal correspondence.

| Row | 6b Day | KO1 − WT | KO2 − WT | 6a: 1-MT − WT |
| ---: | ---: | --- | --- | --- |
| 3 | 0 | 0 / 0 / 0 / 0 / -100 / 0 | 0 / -100 / 0 / 0 / -100 / 0 | 0 / 200 / 300 / 0 / -100 / 100 |
| 4 | 2 | 100 / -100 / 100 / 0 / 0 / 0 | 100 / 100 / 0 / 0 / 100 / 0 | 0 / 0 / 300 / 200 / 300 / -100 |
| 5 | 4 | 200 / 0 / 0 / 0 / 0 / 0 | 200 / 200 / 0 / 100 / 200 / 0 | 0 / 200 / 100 / 100 / 200 / -100 |
| 6 | 6 | `200 × 6` | `300 × 6` | `300 × 6` |
| 7 | 8 | `100 × 6` | `200 × 6` | `100 × 6` |
| 8 | 10 | `240 × 6` | `180 × 6` | `100 × 6` |
| 9 | 12 | `380 × 6` | `500 × 6` | `100 × 6` |
| 10 | 14 | `540 × 6` | `720 × 6` | `300 × 6` |
| 11 | 16 | `490 × 6` | `840 × 6` | `300 × 6` |
| 12 | 18 | `580 × 6` | `800 × 6` | `300 × 6` |
| 13 | 20 | `660 × 6` | `880 × 6` | `300 × 6` |

#### Spot Check: Row 8 (Fig. 6b Day 10 and Fig. 6a Day 11)

| Col Index | WT | KO1 | KO2 | 1-MT | Three Diffs |
| :---: | ---: | ---: | ---: | ---: | :---: |
| 1 | 582.838 | 822.838 | 762.838 | 682.838 | 240 / 180 / 100 |
| 2 | 637.841 | 877.841 | 817.841 | 737.841 | 240 / 180 / 100 |
| 3 | 692.844 | 932.844 | 872.844 | 792.844 | 240 / 180 / 100 |
| 4 | 747.847 | 987.847 | 927.847 | 847.847 | 240 / 180 / 100 |
| 5 | 802.85 | 1042.85 | 982.85 | 902.85 | 240 / 180 / 100 |
| 6 | 857.853 | 1097.853 | 1037.853 | 957.853 | 240 / 180 / 100 |

All **132** paired differences across KO1 and KO2 are exact integers (22 equal zero). In rows 6–13, every group maintains a constant offset from WT across all 6 columns, forcing identical within-row deviations and standard deviations across all groups. All **66** differences for 1-MT are also exact integers.

- **Shared controls or cohort**: The legends describe separate drug and genotype comparisons. Even if WT were shared, no explanation is provided for why two KO lines and one drug-treated group preserve identical between-column offsets.
- **Sorting, unit conversion, and rounding**: Sorting yields monotonic order and scaling alters magnitude; neither forces six values to be equally spaced with identical fractional digits.
- **Preset templates or illustrative values**: Such regularity could arise if columns were generated from summary statistics as plotting aids, but no record links individual measurements to the plotting file.

Column inclusion flags, animal IDs, raw measurements, and error-bar formulas are unavailable. Six columns alone do not prove six mice entered the statistical test.

---

## Page 12 · Numerical Audit / Paper 03 · *Nature Chemical Biology*

### Checking Whether Any of the Six Columns Is a Summary Value

`10.1038/s41589-026-02161-w` · `PMID 41826762` · Supplemental check · Reporting Summary p. 2 and Figs. 6a, 6b

The Reporting Summary states that sample sizes were informed by pilot studies, no data were excluded, mice were randomized, and *in vivo* experiments were performed blinded. It also notes that experiments were generally performed at least three times independently unless otherwise stated in figure legends. The `n = 5` stated for Fig. 6b should be read accordingly.

#### Check 1: Can Any Column Equal the Mean of the Other Five?

Leaving out each column in turn at every time point (tolerance `0.001` to cover three-decimal rounding), **0/66** comparisons matched for WT, **0/66** for KO1, **0/66** for KO2, and **0/66** for Fig. 6a `1-MT 50 mg/kg`. Comparisons are correlated and are not treated as independent probability tests.

#### Check 2: Would Choosing Any Five Columns Change the Conclusion?

Taking Row 13 as an example, the table lists the min–max range of means and sample SDs across all six 5-column subsets (without assuming any animal was actually dropped).

| Group | 6-Col Mean | 6-Col SD | 5-Col Mean Range | 5-Col SD Range |
| --- | ---: | ---: | :---: | :---: |
| WT | 1152.6725 | 102.901 | 1125.171–1180.174 | 86.967–114.057 |
| KO1 | 1812.6725 | 102.901 | 1785.171–1840.174 | 86.967–114.057 |
| KO2 | 2032.6725 | 102.901 | 2005.171–2060.174 | 86.967–114.057 |
| 1-MT | 1452.6725 | 102.901 | 1425.171–1480.174 | 86.967–114.057 |

If the same five column positions are chosen for each group, the constant inter-group offsets and identical SDs persist across rows 6–13. Choosing different subsets per group would alter error bars, so published plots cannot be reconstructed from the six spreadsheet columns alone.

- **No-exclusion statement**: If all six columns represent independent included observations and one was dropped *post hoc*, that would conflict with the Reporting Summary's no-exclusion statement. Plotting aids, mislabeled `n`, or export version differences would not require exclusion.
- **Extended Data Fig. 9g ratio**: Cell synchronization aligns oscillation phase, not amplitude ratios. Calibration of the same channel could explain `H ≈ 1.154 × F`, though the Reporting Summary specifies no channel mapping.

All 264 leave-one-out checks are archived. The full subscription main text was not retrieved; conclusions are restricted to accessible legends, Reporting Summary, and source tables.

---

## Page 13 · Numerical Audit / Paper 03 · *Nature Chemical Biology*

### Could the Fixed Ratio in Extended Data Fig. 9g Reflect Calibration?

`10.1038/s41589-026-02161-w` · `PMID 41826762` · `MOESM27` / `Extended data Fig.9g` `F3:H27`

The legend describes fluorescence recordings in synchronized cells across 3 independent biological experiments. Columns `F:H` sit under label `2` with no column-level description of how the three columns were produced. The table tests `H = 1.154 × F` while listing `G` as recorded.

| Row | Hour | F | G | H | 1.154 × F | H − Predicted |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 0 | 3380.796 | 3528.497 | 3901.439 | 3901.438584 | 0.000416 |
| 4 | 2 | 3825.325 | 4033.676 | 4414.425 | 4414.42505 | -0.00005 |
| 5 | 4 | 4010.129 | 4022.259 | 4627.689 | 4627.688866 | 0.000134 |
| 6 | 6 | 4248.448 | 4159.257 | 4902.709 | 4902.708992 | 0.000008 |
| 7 | 8 | 4390.441 | 4389.014 | 5066.569 | 5066.568914 | 0.000086 |
| 8 | 10 | 4730.795 | 4737.93 | 5459.337 | 5459.33743 | -0.00043 |
| 9 | 12 | 5124.663 | 4914.885 | 5913.861 | 5913.861102 | -0.000102 |
| 10 | 14 | 4961.265 | 4843.532 | 5725.299 | 5725.29981 | -0.00081 |
| 11 | 16 | 4872.073 | 4712.956 | 5622.373 | 5622.372242 | 0.000758 |
| 12 | 18 | 4730.795 | 4610.922 | 5459.337 | 5459.33743 | -0.00043 |
| 13 | 20 | 5124.663 | 4602.359 | 5913.861 | 5913.861102 | -0.000102 |
| 14 | 22 | 4336.926 | 4159.257 | 5004.813 | 5004.812604 | 0.000396 |
| 15 | 24 | 3795.357 | 3931.641 | 4379.842 | 4379.841978 | 0.000022 |
| 16 | 26 | 3539.2 | 3601.99 | 4084.237 | 4084.2368 | 0.0002 |
| 17 | 28 | 4090.758 | 3765.389 | 4720.735 | 4720.734732 | 0.000268 |
| 18 | 30 | 4638.749 | 4245.594 | 5353.117 | 5353.116346 | 0.000654 |
| 19 | 32 | 4638.749 | 4123.581 | 5353.117 | 5353.116346 | 0.000654 |
| 20 | 34 | 4874.214 | 4907.75 | 5624.843 | 5624.842956 | 0.000044 |
| 21 | 36 | 5031.191 | 5123.949 | 5805.994 | 5805.994414 | -0.000414 |
| 22 | 38 | 5038.326 | 5271.65 | 5814.228 | 5814.228204 | -0.000204 |
| 23 | 40 | 4809.996 | 4908.463 | 5550.736 | 5550.735384 | 0.000616 |
| 24 | 42 | 4494.616 | 4720.805 | 5186.787 | 5186.786864 | 0.000136 |
| 25 | 44 | 4194.22 | 4096.467 | 4840.13 | 4840.12988 | 0.00012 |
| 26 | 46 | 3932.355 | 3738.275 | 4537.937 | 4537.93767 | -0.00067 |
| 27 | 48 | 3460.712 | 3534.205 | 3993.661 | 3993.661648 | -0.000648 |

- **Scale and precision**: All 25 rows carry tiny residuals. The largest absolute residual is `0.00081`; the largest deviation of `H / F` from `1.154` is approximately `1.87 × 10⁻⁷`.
- **Possible calibration**: Constant calibration of a single channel or two unit conversions/normalizations of the same trace would generate this relationship. It remains unclear whether F and H represent independent samples or both contributed to error bars.
- **Additional note**: In Figure 6a Vehicle `C9:G10`, two rows terminate at two decimal places. Precision changes can result from export formatting or rounding and do not alone establish data entry method.

---

## Page 14 · Numerical Audit / Paper 04 · *Science Translational Medicine*

### Are All Three Columns of Fig. 5E Empirical Measurements?

`10.1126/scitranslmed.adr4458` · `PMID 40203081` · `Data File S1` / `Fig5` `D:O`

Supplementary Methods p. 17 states that ECAR and OCR were measured on a Seahorse XF24 analyzer. Each time point contains four groups (`Ctrl`, `MP`, `Succ`, `SMP`) with three columns each, without well labels or "mean" headers. Supplement p. 44 describes Data File S1 as individual-level data. The complete legend for main Fig. 5E remains to be checked.

#### Midpoint Test: Residual `e = col 3 − (col 1 + col 2) / 2`

Column blocks are `D:F`, `G:I`, `J:L`, and `M:O`: 15 ECAR time points and 15 OCR time points per group (120 triplets total).

| Absolute Tolerance | Ctrl | MP | Succ | SMP | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 14 | 10 | 14 | 5 | 43 |
| 0.000005 | 21 | 26 | 25 | 7 | 79 |
| 0.00005 | 30 | 29 | 30 | 11 | 100 |
| 0.0001 | 30 | 29 | 30 | 11 | 100 |

#### Midpoint Hits by Assay (Tolerance `0.00005`)

| Readout | Rows | Ctrl | MP | Succ | SMP | Total |
| --- | :---: | ---: | ---: | ---: | ---: | ---: |
| ECAR | 3–17 | 15 | 15 | 15 | 0 | 45 |
| OCR | 20–34 | 15 | 14 | 15 | 11 | 55 |

#### Row 3: First ECAR Time Point

| Group | Col 1 | Col 2 | Col 3 | Mean(1, 2) | Residual |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ctrl | 26.49803 | 28.46222 | 27.48013 | 27.480125 | 0.000005 |
| MP | 25.86262 | 26.77248 | 26.31755 | 26.31755 | 0 |
| Succ | 20.60219 | 24.18051 | 22.39135 | 22.39135 | 0 |
| SMP | 37.48013 | 40.58207 | 38.42365 | 39.0311 | -0.60745 |

- **Summary-column hypothesis**: Explains most triplets but fails uniformly for SMP ECAR and one MP OCR point.
- **Repeated instrument readings**: Successive readings of the same well correlate over time, so 15 rows cannot be treated as 15 independent trials—yet correlation alone does not require a third trace to equal the midpoint of the first two.
- **Statistical impact**: Treating the mean of two observations as a third independent replicate preserves the mean while shrinking the sample SD by a factor of `1/√2`. Whether this occurred in the published analysis remains unverified.

Raw instrument exports, well-to-column maps, blank-subtraction rules, and normalization settings are unavailable. The entire S1 workbook contains only two formulas (in `Fig4`); none were detected in the examined `Fig5` range.

---

## Page 15 · Numerical Audit / Paper 04 · *Science Translational Medicine*

### Two ECAR Traces Maintain a Near-Constant Offset Across All 15 Time Points

`10.1126/scitranslmed.adr4458` · `PMID 40203081` · `Ctrl` column `F` vs `SMP` column `M` · `C3:O17`

Comparing values row by row, `M − F` stays near `10` across all 15 ECAR time points. Column `C` gives elapsed minutes; the final column shows `M − F − 10`.

| Row | Min | D | E | F | M | M − F | Residual |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1.445343 | 26.49803 | 28.46222 | 27.48013 | 37.48013 | 10 | 0 |
| 4 | 10.10934 | 21.89357 | 24.03911 | 22.96634 | 32.96634 | 10 | 0 |
| 5 | 18.86459 | 20.53434 | 22.86502 | 21.69968 | 31.69968 | 10 | 0 |
| 6 | 27.72021 | 67.01692 | 77.42144 | 72.21918 | 82.21918 | 10 | 0 |
| 7 | 36.38134 | 70.75185 | 81.80025 | 76.27605 | 86.27605 | 10 | 0 |
| 8 | 45.15246 | 69.56027 | 79.57113 | 74.5657 | 84.5657 | 10 | 0 |
| 9 | 53.85858 | 67.66812 | 77.17783 | 72.42298 | 82.42298 | 10 | 0 |
| 10 | 62.76749 | 87.16655 | 104.5033 | 95.83491 | 105.8349 | 9.99999 | -0.00001 |
| 11 | 71.51651 | 87.15019 | 103.9742 | 95.56221 | 105.5622 | 9.99999 | -0.00001 |
| 12 | 80.27332 | 89.54808 | 105.8743 | 97.71121 | 107.7112 | 9.99999 | -0.00001 |
| 13 | 89.02988 | 90.78109 | 107.0544 | 98.91776 | 108.9178 | 10.00004 | 0.00004 |
| 14 | 97.89563 | 14.15462 | 16.95515 | 15.55489 | 25.55489 | 10 | 0 |
| 15 | 106.6501 | 10.6423 | 12.97711 | 11.80971 | 21.80971 | 10 | 0 |
| 16 | 115.4129 | 9.953972 | 12.16356 | 11.05876 | 21.05876 | 10 | 0 |
| 17 | 124.1814 | 9.39367 | 11.60891 | 10.50129 | 20.50129 | 10 | 0 |

#### Other Groups at the Same ECAR Time Points

| Group | Col 3 Relative to Cols 1 & 2 | Max Abs Deviation |
| --- | --- | ---: |
| Ctrl | 15/15 near midpoint | 0.00002 |
| MP | 15/15 near midpoint | 0.000005 |
| Succ | 15/15 near midpoint | 0.000005 |
| SMP | 0/15 near midpoint | 0.70002 |

Subtracting a common blank leaves inter-group differences unchanged. If `M` and `F` derive from the same raw trace with different additive offsets, a constant difference arises mathematically. The maximum residual (`0.00004`) is consistent with export rounding. Because `F` varies widely over time, `M / F` is non-constant, ruling out simple multiplicative scaling.

Crucially, `M` is the **first column of SMP** while `F` is the **third column of Ctrl**. Even if `F` were a Ctrl mean, no explanation is given for why another group's first replicate differs from it by a fixed constant.

---

## Page 16 · Numerical Audit / Paper 04 · *Science Translational Medicine*

### Five OCR Triplets Departing From the Midpoint

`10.1126/scitranslmed.adr4458` · `PMID 40203081` · `Fig5` rows 20–34 · All 60 residuals

Signed residuals (`col 3 − mean(col 1, col 2)`) preserve rounding precision rather than collapsing near-integers to exact integers.

| Row | Min | Ctrl | MP | Succ | SMP |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 1.445343 | 0 | **1** | 0.00005 | 0 |
| 21 | 10.109338 | -0.00005 | 0 | 0.00005 | -0.00003 |
| 22 | 18.864593 | -0.00005 | 0 | 0.00005 | 0 |
| 23 | 27.720209 | 0 | 0.000005 | -0.000005 | 0 |
| 24 | 36.381344 | -0.000005 | 0 | 0 | 0 |
| 25 | 45.152459 | -0.000005 | 0.000005 | 0 | 0.000005 |
| 26 | 53.858575 | 0 | -0.000005 | -0.000005 | 0 |
| 27 | 62.76749 | 0 | 0.00005 | 0 | 0.00001 |
| 28 | 71.516506 | 0.00005 | -0.00005 | 0.00005 | 0.000025 |
| 29 | 80.273321 | 0.00005 | 0 | -0.00005 | -0.00003 |
| 30 | 89.029876 | 0 | -0.00005 | 0 | -0.000005 |
| 31 | 97.895632 | 0 | 0 | 0.000005 | **1.999995** |
| 32 | 106.650107 | 0 | 0 | 0.000005 | **-1.999995** |
| 33 | 115.412903 | 0 | -0.000005 | -0.000005 | **-3** |
| 34 | 124.181418 | 0.000005 | -0.000005 | -0.000005 | **-2** |

#### All Five Records Exceeding `0.00005`

| Range | Col 1 | Col 2 | Col 3 | Mean(1, 2) | Residual |
| --- | ---: | ---: | ---: | ---: | ---: |
| G20:I20 | 123.0592 | 131.8284 | 128.4438 | 127.4438 | 1 |
| M31:O31 | 51.10973 | 50.68564 | 52.89768 | 50.897685 | 1.999995 |
| M32:O32 | 24.15559 | 23.65452 | 21.90506 | 23.905055 | -1.999995 |
| M33:O33 | 25.68884 | 22.89096 | 21.2899 | 24.2899 | -3 |
| M34:O34 | 24.2492 | 23.4652 | 21.8572 | 23.8572 | -2 |

These deviations of `1` to `3` units exceed typical final-digit rounding by orders of magnitude. Four cluster in the final four SMP time points, though without raw instrument exports it cannot be determined whether a column, formula, or separate correction changed across the assay phase.

---

## Page 17 · Numerical Audit / Paper 04 · *Science Translational Medicine*

### How the Definition of "Individual-Level Data" Shapes Interpretation

`10.1126/scitranslmed.adr4458` · `PMID 40203081` · Supplement pp. 17, 44 and MDAR checklist pp. 3–4

Supplement p. 44 states that `Data File S1` provides individual-level data for figures with `n < 20`. The MDAR checklist refers readers to the Methods section for replicate definitions; the spreadsheet itself does not define the identity of each Fig. 5E column.

#### Breakdown by Group (Denominator = 15 Time Points per Cell)

| Group | ECAR Exact | ECAR Within Tol. | OCR Exact | OCR Within Tol. |
| --- | ---: | ---: | ---: | ---: |
| Ctrl | 6 | 15 | 8 | 15 |
| MP | 4 | 15 | 6 | 14 |
| Succ | 10 | 15 | 4 | 15 |
| SMP | 0 | 0 | 5 | 11 |

On stored workbook values, **43/120** triplets match the midpoint exactly, **57** lie within `0.00005`, and **20** exceed that tolerance. Accordingly, describing "100 exact midpoints" would be inaccurate.

#### Competing Testable Explanations

1. **Two wells plus a mean in every group**: Fits Ctrl and Succ, but fails all 15 SMP ECAR rows, 4 SMP OCR rows, and 1 MP OCR row.
2. **Mixed individual and summary columns**: General file descriptions do not prohibit summary columns, yet without column labels it is impossible to verify which columns entered statistical calculations or what `n` represents.
3. **Shared signal with different baseline offsets**: Mathematically accounts for `M − F ≈ 10`, though why SMP's first column would share a signal with Ctrl's third column requires verification from plate maps and correction scripts.

Without the complete Fig. 5E legend, neither sample-size inflation nor software-formula generation can be confirmed.

---

## Page 18 · Numerical Audit / Paper 05 · *Nature Immunology*

### Why Do Two Metabolites in Extended Data Fig. 5b Differ by Exactly 3 Percentage Points?

`10.1038/s41590-022-01365-1` · `PMID 36471170` · `MOESM21` / `5b` `B3:G14`

The legend states that isotope-labeling percentages are reported for Control and L-NMMA groups (`n = 3` independent experiments). Differences below are taken across same-row entries without assuming one-to-one experimental pairing.

| Row | Metabolite | Ctrl D (%) | Treated G (%) | G − D (pp) |
| ---: | --- | ---: | ---: | ---: |
| 3 | Cit | 4.895439377 | 7.895439377 | 3 |
| 4 | Cit | 5.849068181 | 8.849068181 | 3 |
| 5 | Cit | 5.064482477 | 8.064482477 | 3 |
| 6 | Arg-succ | 7.768071181 | 10.768071181 | 3 |
| 7 | Arg-succ | 7.490293965 | 10.490293965 | 3 |
| 8 | Arg-succ | 8.293752273 | 11.293752273 | 3 |
| 9 | Arg | 3.278101908 | 8.854559993 | 5.576458085 |
| 10 | Arg | 3.268659211 | 8.415092892 | 5.146433681 |
| 11 | Arg | 3.159128144 | 8.219619124 | 5.06049098 |
| 12 | Urea | 3.281345341 | 4.781345341 | 1.5 |
| 13 | Urea | 3.462319032 | 4.862319032 | 1.4 |
| 14 | Urea | 3.633960886 | 4.633960886 | 1 |

#### Corresponding Integer Peak Areas in the Same Sheet

| Row | Ctrl M+1 | Ctrl M+0 | Treated M+1 | Treated M+0 |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 240,277 | 4,667,897 | 399,029 | 4,654,894 |
| 4 | 256,450 | 4,128,014 | 207,419 | 2,136,549 |
| 5 | 314,299 | 5,891,650 | 311,310 | 3,548,954 |
| 6 | 65,784 | 781,064 | 102,157 | 846,543 |
| 7 | 58,219 | 719,043 | 80,614 | 687,845 |
| 8 | 58,741 | 649,519 | 86,843 | 682,108 |
| 9 | 4,289,858 | 126,574,219 | 22,427,391 | 230,858,945 |
| 10 | 6,412,921 | 189,781,322 | 32,884,133 | 357,891,511 |
| 11 | 8,766,029 | 268,716,513 | 21,110,568 | 235,720,897 |
| 12 | 27,588,828 | 813,189,123 | 43,006,167 | 856,451,291 |
| 13 | 24,933,809 | 695,213,830 | 39,893,396 | 780,566,875 |
| 14 | 27,298,044 | 723,894,531 | 37,313,033 | 767,895,159 |

Recomputing `M+1` from `percentage × (M+1 + M+0) / 100` reproduces all 24 integer peak areas to within `0.5` units. Thus peak areas and percentages are mutually compatible; trailing digits alone cannot show which was generated first. A uniform sheet-wide `+3` rule fails because Arg does not match and Urea differs by `1.5`, `1.4`, and `1.0` pp. No metabolite-specific background correction or fixed-offset step is documented in the legend.

---

## Page 19 · Numerical Audit / Paper 05 · *Nature Immunology*

### Do the Integer Peak Areas Reproduce the Exact 3-Point Difference?

`10.1038/s41590-022-01365-1` · `PMID 36471170` · Supplemental check · Reporting Summary p. 2 and Extended Data Figs. 5b, 5c

The Reporting Summary notes no data exclusions, randomization and blinding *in vivo*, and lack of equivalent blinding for other assays. It does not define per-metabolite background correction, area rounding, or sample pairing.

#### Independent Recomputation From Integer Peak Areas (`100 × M+1 / (M+1 + M+0)`)

| Row | Metabolite | Source-Table Diff (pp) | Area-Recomputed Diff (pp) | Residual (pp) |
| ---: | --- | ---: | ---: | ---: |
| 3 | Cit | 3.000000000 | 2.999985094 | -0.000014906 |
| 4 | Cit | 3.000000000 | 2.999992658 | -0.000007342 |
| 5 | Cit | 3.000000000 | 2.999995087 | -0.000004913 |
| 6 | Arg-succ | 3.000000000 | 3.000003660 | 0.000003660 |
| 7 | Arg-succ | 3.000000000 | 3.000077846 | 0.000077846 |
| 8 | Arg-succ | 3.000000000 | 2.999991816 | -0.000008184 |
| 9 | Arg | 5.576458085 | 5.576458104 | 0.000000019 |
| 10 | Arg | 5.146433681 | 5.146433667 | -0.000000014 |
| 11 | Arg | 5.060490980 | 5.060490925 | -0.000000055 |
| 12 | Urea | 1.500000000 | 1.499999985 | -0.000000015 |
| 13 | Urea | 1.400000000 | 1.399999979 | -0.000000021 |
| 14 | Urea | 1.000000000 | 1.000000088 | 0.000000088 |

While source-table percentage differences in rows 3–8 equal `3` exactly, **none** recompute to exact `3` from the integer peak areas—the near-constant offset persists with a maximum deviation of ~`0.000078` pp. All 24 implied `M+1` values fall within half an area unit of the integer entries, so unrounded integration followed by integer export is mathematically compatible. Unrounded peak tables and conversion scripts are required to explain why the two percentages stay so closely aligned.

Extended Data Fig. 5c appropriately reuses peak areas to compute alternative isotopologue ratios; patterns in 5b should not be extrapolated to claims that raw instrument signals were altered.

---

## Page 20 · Numerical Audit / Paper 05 · *Nature Immunology*

### Fig. 6d Comparisons Across Metabolites and Treatment Groups

`10.1038/s41590-022-01365-1` · `PMID 36471170` · `MOESM12` / `6d` `C:H`, unit `ng/mg protein`

Fig. 6d compares `Ctrl` (`C:E`) and `OE-Cps1` (`F:H`). Legacy `.xls` values are displayed to 10 decimal places to suppress binary floating-point tails.

| Col | Group | Protein Conc. (µg/µL) | Orn (Row 10) | Urea (Row 14) | Urea − Orn |
| :---: | --- | ---: | ---: | ---: | ---: |
| C | Ctrl | 10.25 | 80.32991159 | 73.32991159 | -7 |
| D | Ctrl | 10.31 | 65.63996693 | 75.63996693 | 10 |
| E | Ctrl | 10.58 | 66.17712196 | 68.17712196 | 2 |
| F | OE-Cps1 | 11.26 | 143.32991159 | 130.32991159 | -13 |
| G | OE-Cps1 | 11.58 | 137.63996693 | 123.63996693 | -14 |
| H | OE-Cps1 | 11.35 | 163.17712196 | 138.17712196 | -25 |

#### Cross-Group Differences for All Six Metabolites

| Row | Metabolite | F − C | G − D | H − E |
| ---: | --- | ---: | ---: | ---: |
| 9 | CP | 71.1 | 71.5 | 70.4 |
| 10 | Orn | 63 | 72 | 97 |
| 11 | Cit | 38 | 43 | 42 |
| 12 | Arg-succ | 36 | 38 | 29 |
| 13 | Arg | 230 | 370 | 350 |
| 14 | Urea | 57 | 48 | 70 |

Apart from the three CP entries, all remaining **15** cross-group differences are integers within `10⁻⁸`. Because cross-group column positions lack individual pairing documentation, these numbers describe spreadsheet layout only and do not justify paired statistical tests.

#### Can a Shared Protein Denominator Automatically Produce Integer Differences?

| Col | Orn Peak Area | Urea Peak Area | Protein Conc. (µg/µL) |
| :---: | ---: | ---: | ---: |
| C | 14,111,841 | 459,421,386 | 10.25 |
| D | 11,640,040 | 476,228,354 | 10.31 |
| E | 12,034,593 | 441,362,864 | 10.58 |
| F | 27,437,522 | 885,832,925 | 11.26 |
| G | 27,099,978 | 864,530,321 | 11.58 |
| H | 31,452,279 | 945,871,178 | 11.35 |

Normalizing two metabolites to the same protein quantity is standard practice, yet a shared denominator does not force identical fractional digits across distinct metabolites with separate calibration curves. Without raw integrations, standard curves, and unit-conversion sheets, concentration errors cannot be established from peak areas alone.

---

## Page 21 · Numerical Audit / Paper 05 · *Nature Immunology*

### Can a Shared Control Explain the Trailing Digits Between Fig. 1i and Fig. 1j?

`10.1038/s41590-022-01365-1` · `PMID 36471170` · `MOESM3` / `1-i` col `G` vs `1-j` col `D`

Main Fig. 1 legend notes that 1i compares two cell states while 1j applies a treatment in one of them. Because the experimental backgrounds overlap, shared controls must be considered when comparing `1i IL-15` and `1j Ctrl`.

| Row | Metabolite | 1i G (%) | 1j D (%) | Diff (pp) |
| ---: | --- | ---: | ---: | ---: |
| 3 | CP | 2.417867012 | 2.517867012 | 0.1 |
| 4 | CP | 2.743916992 | 2.843916992 | 0.1 |
| 5 | CP | 2.621578141 | 2.621578141 | 0 |
| 6 | Cit | 3.255152676 | 3.455152676 | 0.2 |
| 7 | Cit | 3.54920436 | 3.64920436 | 0.1 |
| 8 | Cit | 3.151805897 | 3.951805897 | 0.8 |
| 9 | Arg-succ | 5.35784176 | 6.35784176 | 1 |
| 10 | Arg-succ | 5.319592791 | 5.419592791 | 0.1 |
| 11 | Arg-succ | 6.118836154 | 7.118836154 | 1 |
| 12 | Arg | 5.808023254 | 6.808023254 | 1 |
| 13 | Arg | 5.703891105 | 5.803891105 | 0.1 |
| 14 | Arg | 5.542079227 | 5.842079227 | 0.3 |
| 15 | Urea | 1.115268951 | 1.315268951 | 0.2 |
| 16 | Urea | 1.106560207 | 1.406560207 | 0.3 |
| 17 | Urea | 1.080396727 | 1.580396727 | 0.5 |

All **15** differences are exact integer multiples of `0.1` pp (range `0` to `1.0`, one equal to `0`). High-precision fractional tails match identically even though the underlying peak areas differ—for example, Row 3 reports `1,235,327 / 49,856,314` in 1i versus `895,091 / 34,654,512` in 1j (`M+1 / M+0`).

Verbatim reuse of one measurement would yield zero differences across all rows, failing to cover the 14 nonzero offsets. All 60 percentages multiplied by total area exceed the listed `M+1` integer by less than 1 unit (compatible with truncation/flooring), which does not by itself explain the `0.1`-pp step pattern across figures. Sample-sharing manifests, unrounded peak tables, and calibration scripts remain required.

In summary, Paper 05 separates four lines of evidence: reuse in Extended Data Fig. 5c has a reasonable explanation, whereas the numerical correspondences in Extended Data Fig. 5b, Fig. 6d, and Figs. 1i/1j remain open for verification.

---

## Page 22 · Numerical Audit / Methodology

### Scope of Materials, Recomputation Rules, and Evidentiary Boundaries

Audit performed on read-only copies of eight local source workbooks.

| Paper | Workbooks and Supporting Files | Evidentiary Boundary |
| :---: | --- | --- |
| 01 | `MOESM8`; main PDF p. 7 (Fig. 4 and Methods). | No per-animal raw caliper readings or missing-value logs. |
| 02 | `JCI170753.sdval`; main pp. 10–11, 17; supplement pp. 11–12, 16–17. | Listed values verified; exact column order or statistical software input unconfirmed. |
| 03 | `MOESM11`, `MOESM27`; publisher Fig. 6 and Extended Data Fig. 9. | Legends, web pages, and source tables reviewed; full subscription Methods not obtained. |
| 04 | `DataFileS1`; Supplementary Methods p. 17. | Archive PMID corrected via DOI to `40203081`; full main-figure legend absent. |
| 05 | `MOESM3`, `MOESM12`, `MOESM21`; Figs. 1, 6, Extended Data Fig. 5. | Full Methods, raw integrations, calibration, and batch records unavailable. |

- **Extraction tooling**: PDF page numbers count from page 1 of each file. `.xlsx` files were parsed with `openpyxl` (scanning target ranges for formulas); `.xls` files were parsed with `xlrd` (scanning BIFF formula records). In Paper 05 `MOESM12`, all 15 formulas reside in sheet `6h`. Verification reflects archived copies rather than byte-for-byte comparison with current publisher versions.
- **Tolerances and statistics**: Differences use shortest decimal representations after removing trailing zeros. Integer/tenth checks in Paper 05 use `10⁻⁸`; separate tolerances are stated for Papers 01 and 04. Paper 02 hypothesis tests used `SciPy` without assuming independence of the three columns.
- **Reproducibility archive**: Raw cell dumps, SHA-256 hashes, per-row CSV recomputations, and scripts accompany this report. Because these five papers were selected on pre-existing leads, match rates cannot estimate population prevalence or subjective intent.

---

## Page 23 · Chapter 1 · Major Image Forensics Findings

### Summary Assessment: Paper 06

Paper 06 presents extensively overlapping hepatocarcinoma tissue micrographs labeled separately as normally fed and fasted for 24 hours. Although the sampling conditions are mutually exclusive, the published images preserve identical nuclear clusters and interstitial tissue spaces. Under a single translation, the overlapping region covers **71.7%** of the right-hand panel, with structures outside the annotated circles also aligning simultaneously. Cross-panel associations among four hepatocarcinoma micrographs further weaken their reliability as independent group-level histological proof.

| Assessment Item | Paper 06 · Hepatocarcinoma Tissue Sections |
| --- | --- |
| Title | *Switch of glycolysis to gluconeogenesis by dexamethasone for treatment of hepatocarcinoma.* |
| Journal & Year | *Nature Communications* · 2013 |
| Figures Involved | Fig. 1c, Fig. 2c |
| Nature of Anomaly | Extensive overlap between hepatocarcinoma micrographs from distinct feeding conditions. |
| Core Evidence | Co-translated nuclear clusters and tissue gaps; primary pair covers 71.7% of right panel. |
| Logical Conflict | A single tissue sample cannot simultaneously represent normally fed and 24-h fasted states. |
| Scientific Impact | Weakens independent histological support for the two experimental groups. |
| Severity Tier | **Level I · Major Research Integrity Risk** |
| Publication Status | No linked editorial notice detected at time of review. |

Among the 21 papers with detailed image-review files in the 317-paper ledger, only Paper 06 reaches Level I without an existing editorial notice. A separate Level I paper carrying a published Editorial Expression of Concern (Paper 11) is detailed on Pages 105–116. This finding concerns image attribution only and cannot alone prove quantitative data fabrication or individual intent.

---

## Page 24 · Chapter 1 · Major Image Forensics Findings

### Separating Severity From Evidentiary Confidence

Chapters 1–4 order five findings by evidentiary strength. Paper 06 displays mutually exclusive experimental labels. Papers 07 and 08 show clear image correspondence, though experimental designs may permit reusing a control or field across comparisons. Papers 09 and 10 exhibit only localized similarity.

| Tier | Classification Criterion | Items in This Batch |
| --- | --- | --- |
| **Level I** — Major Risk | Strong image-homology evidence involving mutually exclusive conditions or attribution of key results. | Paper 06 (plus 1 paper with published notice; see Ch. 7). |
| **Level II** — Serious Risk | Obvious duplication or manipulation materially impairing independence, below Level I conflict. | None independently classified at Level II. |
| **Level III** — Notable Anomaly | Clear image correspondence; unresolved whether separate display requires independence. | Paper 07 (WT control), Paper 08 (EM). High homology confidence; violation status undetermined. |
| **Level IV** — Suspicious Lead | Localized similarity lacking sufficiently distinctive structure or full provenance. | Paper 09 (single cell), Paper 10 (blot bands). Limited homology confidence. |
| **Level V** — No Substantive Anomaly | For the specific pair examined, documented purpose or minor layout/gating explanation. | Gating examples, raw blot displays, templates (see Ch. 6). |

Spatial correspondence, mislabeling, quantitative error, and individual intent each require distinct evidence. Risk tiers evaluate only the impact of the first two on scientific support. Journal notices are recorded as independent facts without altering image measurements. Counts apply strictly to the 21 reviewed papers and cannot be extrapolated to the remaining 296 papers.

---

## Page 25 · Chapter 2 · Experimental Group Conflict in Paper 06

### Extensive Tissue Overlap Between Distinct Treatment Groups

**Paper 06** · *Nat Commun* 2013 · `10.1038/ncomms3508`  
*Switch of glycolysis to gluconeogenesis by dexamethasone for treatment of hepatocarcinoma.*

In the PEPCK row of Fig. 1c, two adjacent hepatocarcinoma panels are labeled as normally fed (`−`) and 24-hour fasted (`+`). Both panels are faintly stained, yet the empty gaps and dense nuclear clusters follow an identical spatial arrangement.

The study compares gluconeogenesis in normal BALB/c mice and H22 tumor-bearing mice, reporting low tumor expression of PEPCK and G6Pase regardless of fasting. While Fig. 1a and 1b show molecular readouts, Fig. 1c anchors that comparison in histology. Similar expression levels can explain similar staining intensity, but not identical coordinates, density gradients, or gap boundaries of nuclear clusters.

![Published Fig. 1 from Nature Communications 2013 (Paper 06) locating the hepatocarcinoma panels in Fig. 1c](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_025.jpg)
*Figure 4 (Report p. 25): Published Fig. 1 (source PDF p. 2) from Paper 06 (`PMID 24149070`). Left half of panel c shows hepatocarcinoma; right half shows normal liver. The primary pair sits in the upper-left PEPCK cells labeled `−` and `+`.*

---

## Page 26 · Chapter 2 · Experimental Group Conflict in Paper 06

### Dispersed Nuclear Clusters Retain Identical Relative Positions

Crop A (`PEPCK`, normally fed) and Crop B (`PEPCK`, fasted 24 h) preserve their original panel boundaries. Three numbered landmarks—position 1 on the right, position 2 on the left, and position 3 lower and between them—match not only in internal nuclear density and pale gaps, but also in mutual distance and orientation.

![Unannotated grayscale crops and numbered landmark enlargements comparing PEPCK normally fed vs 24-h fasted panels in Paper 06 Fig. 1c](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_026.jpg)
*Figure 5 (Report p. 26): Unannotated grayscale crops (top) and matched-circle enlargements without overlay lines (bottom) for PEPCK normally fed (A) and 24-h fasted (B) in Paper 06 Fig. 1c.*

---

## Page 27 · Chapter 2 · Experimental Group Conflict in Paper 06

### A Single Translation Aligns Structures Inside and Outside the Circles

Translating Crop A approximately **3 pixels left** and **79 pixels down** with essentially unchanged scale (`1.0001`) aligns **965 of 978** initial feature matches (not 965 independent samples) across a valid overlap covering **71.7%** of Crop B (fasted). Continuous tissue texture outside the annotated circles aligns simultaneously.

Shifting the registered alignment by 8 pixels in each of the four cardinal directions collapses high-pass detail correlation from **0.795** to at most ~**0.022**, confirming sharp positional specificity characteristic of identical underlying imaging structure.

![Registration overlay, red-cyan anaglyph, and 5× amplified difference map for Paper 06 Fig. 1c PEPCK panels](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_027.jpg)
*Figure 6 (Report p. 27): Coordinate registration (top) and red-cyan anaglyph plus 5× amplified grayscale difference map (bottom) for Paper 06 Fig. 1c PEPCK panels. Neutral gray indicates high positional and intensity agreement.*

---

## Page 28 · Chapter 2 · Experimental Group Conflict in Paper 06

### Four Hepatocarcinoma Panels Form One Interconnected Cluster

Extending comparisons to **Fig. 1c G6Pase** (non-fasted) and **Fig. 2c 11β-HSD1** (hepatocarcinoma) links four panels into one spatial-overlap group:

- **Fig. 1c G6Pase (non-fasted) vs Fig. 1c PEPCK (fasted)**: largest overlap, covering ~**84.9%** of the G6Pase panel across both distinct antibodies and distinct feeding states.
- **Fig. 2c 11β-HSD1 (hepatocarcinoma)**: matches at scale ~**0.883** with overlap areas of ~**13.5%**, **36.1%**, and **45.3%** against the three Fig. 1c panels. Because the legend does not specify its feeding state, the fourth panel cannot independently establish a separate group-label error.

Although four images generate six pairwise comparisons, they reinforce a single source-provenance link rather than constituting six independent violations.

![Published Fig. 2 from Nature Communications 2013 (Paper 06) locating the overlapping 11β-HSD1 hepatocarcinoma panel in Fig. 2c](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_028.jpg)
*Figure 7 (Report p. 28): Published Fig. 2 (source PDF p. 3) from Paper 06 (`PMID 24149070`). The 11β-HSD1 hepatocarcinoma panel in Fig. 2c overlaps spatially with all three hepatocarcinoma panels in Fig. 1c.*

---

## Page 29 · Chapter 2 · Experimental Group Conflict in Paper 06

### Mutual Exclusivity of the Two Nutritional States

Even when multiple antibodies probe the same specimen, normally fed and 24-hour fasted remain mutually exclusive pre-harvest conditions. If both PEPCK panels derive from the same imaged field, at least one cannot represent its published experimental group.

- **Factors explaining localized similarity**: Similar histology can account for comparable cell size and background; adjacent sections or restaining can preserve vessel outlines (such as the two edge overlaps in normal liver). Neither can assign two different feeding histories to the same specimen. Unlike a labeled reference image, the two panels occupy opposing experimental comparison slots without disclosure of reuse.
- **Technical artifacts and evidentiary scope**: JPEG compression and low contrast affect individual keypoints. Re-running registration from alternate crop boundaries changed primary-pair grayscale correlation only marginally (`0.8885` → `0.8867`) with stable displacement, ruling out boundary-artifact sensitivity.
- **Impact on scientific conclusions**: Fig. 1c can no longer serve as reliable visual evidence of independently harvested feeding groups. Molecular assays in Fig. 1a (PCR), 1b (immunoblots), and 1d (lactate) provide separate clues and are not invalidated by image overlap alone; whether they shared the same sample-labeling chain cannot be determined from published materials.

---

## Page 30 · Chapter 2 · Experimental Group Conflict in Paper 06

### Investigative Determination: Group-Attribution Conflict in Histology

| Assessment Item | Investigative Finding |
| --- | --- |
| Nature of Anomaly | Extensive overlap of tissue micrographs across distinct feeding treatments, accompanied by cross-antibody and cross-figure links. |
| Confirmed Facts | Two Fig. 1c PEPCK hepatocarcinoma panels carry mutually exclusive labels; dispersed nuclear clusters and surrounding texture co-align. |
| Key Evidence | Primary pair covers **71.7%** of panel B. The same cluster includes non-fasted G6Pase and Fig. 2c hepatocarcinoma 11β-HSD1. |
| Experimental Conflict | One imaged field cannot originate from two nutritional states; under shared provenance, at least one label is incorrect. |
| Confidence in Homology | High for spatial homology; specific original specimen, error stage, and raw-slide identity remain unconfirmed. |
| Scientific Impact | Histological comparison lacks reliable independent provenance; impact on molecular assays and overall therapeutic claims undetermined. |
| Unresolved Questions | Which panel reflects the true group; whether raw slides were reused; whether quantitative assays shared the same labeling chain. |
| Risk Classification | **Level I · Major Research Integrity Risk** \| No linked editorial notice detected. |
| Overall Determination | Available evidence raises substantive doubt as to whether Fig. 1c faithfully depicts two experimental groups. It does not determine cause, personal responsibility, or intent—none of which resolves the contradiction between images and labels. |

---

## Page 31 · Chapter 3 · Clear Correspondence, Undetermined Nature

### Shared Wild-Type Control Across Two Genotype Comparisons

**Paper 07** · *Cancer Cell* 2016 · `10.1016/j.ccell.2016.06.021`  
*Tumor Exosomal RNAs Promote Lung Pre-metastatic Niche Formation by Activating Alveolar Epithelial TLR3 to Recruit Neutrophils.*

The main figure compares *Tlr3*-deficient vs WT mice; Supplementary Fig. S1C compares *Tlr4*- and *Tlr9*-deficient vs WT mice. Both rows of WT lungs (LLC top, B16/F10 bottom) match in nodule distribution and tissue contour (`39` local inliers, grayscale correlation `0.987`).

Sharing contemporaneous littermate controls across comparisons can be legitimate. Whether the images legitimately represent both cohorts depends on animal provenance and batch timing. Published panels neither prove two independent WT cohorts nor prove that two separate control cohorts were required.

**Tier**: **Level III · Notable Anomaly.** Strong image-reuse evidence; appropriateness of shared controls undetermined.

![Comparison and registration overlay of WT lung panels from Fig. 1A and Fig. S1C in Cancer Cell 2016 (Paper 07)](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_031.jpg)
*Figure 8 (Report p. 31): WT lung panels from Paper 07 (`PMID 27505671`), Fig. 1A vs Fig. S1C (LLC top, B16/F10 bottom), with aligned crops and overlay below.*

---

## Page 32 · Chapter 3 · Clear Correspondence, Undetermined Nature

### Same Electron Microscopy Field Linked to Multiple Readouts

**Paper 08** · *Nat Cell Biol* 2024 · `10.1038/s41556-024-01503-x`  
*Ammonia-induced lysosomal and mitochondrial damage causes cell death of effector CD8⁺ T cells.*

The center **D12** cell in Fig. 5a matches the **Control** cell in Extended Data Fig. 4f in nuclear outline and intranuclear dark structure (`17` local inliers, NCC `0.749`). The right panel (**JHU083**) in Fig. 5g matches the cytoplasmic region of **JHU083** in Extended Data Fig. 4f (`21` local inliers, NCC `0.883`), including mitochondrial distribution adjacent to a vacuole.

Both legends involve murine splenic OT-I effector T cells. Main figures examine mitophagy/autolysosomes, whereas the extended figure compares mitochondrial counts under JHU083 or PBS. One EM negative can legitimately support distinct morphological metrics, and D12 vs PBS control are not inherently contradictory—though legends alone do not confirm identical sample identity.

**Tier**: **Level III · Notable Anomaly.** High confidence in field correspondence; does not establish double-counting of cells or improper reuse.

![Electron microscopy comparison linking Fig. 5a, Fig. 5g, and Extended Data Fig. 4f in Nature Cell Biology 2024 (Paper 08)](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_032.jpg)
*Figure 9 (Report p. 32): Paper 08 (`PMID 39261719`) EM panels: Fig. 5a (D4, D12, CCCP), Fig. 5g (D12, Control, JHU083), and Extended Data Fig. 4f (Control, JHU083). Cyan circles mark matching regions with registered crops below.*

---

## Page 33 · Chapter 4 · Limited-Evidence Image Leads

### Evidentiary Limits of Single-Cell Contour Similarity

**Paper 09** · *Cell Mol Immunol* 2020 · `10.1038/s41423-019-0313-2`  
*Macrophages reprogrammed by lung cancer microparticles promote tumor development via release of IL-1β.*

In Fig. 6i, `Con` and `IgG` panels at culture Day 1 occupy columns 1 and 4. Because animals were treated prior to cell isolation and plating, Day 1 does not represent a shared experimental starting point. Dark rims and bright spots align across the two frames, but keypoints cluster on a single nearly circular object without surrounding cells or distinctive background landmarks.

**Tier**: **Level IV · Suspicious Lead.** Limited evidence for single-cell homology; does not establish duplicate colony measurement.

![Fig. 6i comparison of Con and IgG Day 1 single-cell contours in Cellular & Molecular Immunology 2020 (Paper 09)](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_033.jpg)
*Figure 10 (Report p. 33): Paper 09 (`PMID 31649305`) Fig. 6i comparing Con (col. 1) and IgG (col. 4) at Day 1, with circle-removed enlargements below.*

---

## Page 34 · Chapter 4 · Limited-Evidence Image Leads

### Cross-Cell-Line Blots Lack Membrane-Specific Landmarks

**Paper 10** · *Cancer Res* 2021 · `10.1158/0008-5472.can-21-0753`  
*Hypoxia Promotes Breast Cancer Cell Growth by Activating a Glycogen Metabolic Program.*

Comparing **Fig. 2B** (MCF7) and **Fig. S2D** (T47D) for PCK1 (circle 1) and FBP1 (circle 2) under 5-day normoxia/hypoxia (bulk vs TRC), lane order and relative band intensities look broadly similar. After cropping borders and resizing, grayscale correlation reaches ~`0.92` and `0.94`.

Matching lane layouts and concordant expression trends can generate high global correlation. Closer inspection reveals differences in band edges without irregular background specks or scratches linking both strips to a single original membrane.

**Tier**: **Level IV · Suspicious Lead.** Limited specificity; cannot confirm identical membranes across cell lines.

![Comparison of PCK1 and FBP1 Western blot bands between MCF7 (Fig. 2B) and T47D (Fig. S2D) in Cancer Research 2021 (Paper 10)](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_034.jpg)
*Figure 11 (Report p. 34): Paper 10 (`PMID 34348966`), Fig. 2B (MCF7, left) vs Fig. S2D (T47D, right). Orange circles highlight PCK1 (1) and FBP1 (2).*

---

## Page 35 · Chapter 5 · Forensic Methods & Audit Records / Scope & Materials

### Reconstruction of the 317-Paper Ledger and Authorship Boundaries

The bibliography was reconstructed from retained search scripts, seed lists, and notice tables using original institutional and co-author rules. Totals match historical summaries, though the historical full row-level ledger was not supplied alongside the 21-paper packet, precluding line-by-line identity proof.

| Step | Documented Record |
| --- | --- |
| Search merge | Five queries across author name, affiliation, co-authors, and notice types merged with 239 local seed PMIDs yielded 709 distinct candidates and 708 retrieved PubMed records. |
| Author screening | Name, affiliation, and co-author rules yielded 316 primary-article candidates plus 16 standalone notices; reverse lookup from notices added 1 primary paper, totaling **317 unique PMIDs**. |
| Identity boundary | 23 early records list initials only; reverse-added `PMID 41258122` lists Bo Huang at a Nanchang University–affiliated unit (attribution unresolved; retained in count without attribution of findings). Residual homonym risk remains. |
| Material dedup | 14 main PDFs in this batch overlap by 5 with another 35-PDF archive (44 unique main PDFs). Supplements are deduplicated by paper. |
| Batch relation | All 21 papers belong to the dedicated audit list, not pre-selected by registration score. Findings do not extrapolate to the other 296 papers. |

---

## Page 36 · Chapter 5 · Forensic Methods & Audit Records / Scope & Materials

### Material Coverage and Evidence Counts

| Audit Stage | Verifiable Output and Boundary |
| --- | --- |
| Master ledger | 317 records (306 with DOIs; 23 initials-only; 1 affiliation requiring verification). |
| Full text & supplements | Across combined archives, ≥44 unique main PDFs and ≥26 standalone/bound supplements (overlapping sets). |
| Source of 21-paper batch | Original leads spanned images (Papers 09, 06, 11) and numerical/sequence signals (remaining 18); entire batch was re-screened for images. |
| Batch materials | 14 main PDFs, 5 publisher figure sets, 2 supplement-only (Papers 04, 12); 19 papers include supplements. |
| Screening units | 150 files → 791 pages/embedded units → 571 screened → 10,166 candidate crops (distinct experimental photos not individually enumerated). |
| Similarity & review | Region appearance retained 20,395 pairs; local geometry 14,060 groups (137 cross-paper groups visually inspected as thumbnails; no confirmed cross-paper experimental reuse). |
| Issue roll-up | 4 papers with image reuse (2 Level I), 2 local-similarity comparators, 1 corrected (Paper 12). Historical notice ledger lists 16 papers linked to 19 notice DOIs. |

---

## Page 37 · Chapter 5 · Forensic Methods & Audit Records / Registration Methods

### From Source Files to Comparable Regions

Examined 76 PDFs, 73 publisher standalone figures, and 1 workbook containing 22 embedded image objects. PDFs were rendered at `2.5×` (longest edge capped at `1,800 px`), prioritizing pages with sufficiently large raster images or ≥20 vector primitives. The remaining 220 unscreened units were visually checked via thumbnails.

| Retrieval Route | Parameters and Output Meaning |
| --- | --- |
| Pixel tiles | `24 × 24` grayscale blocks (stride 0/12), variance-filtered, 128-bit BLAKE2b hashes: 14,738 hits (1,351 cross-paper). Detects fixed-grid repeats only; sensitive to compression/shifts. |
| Region appearance | 10,166 crops resized to `36 × 36`, zero-mean normalized across 8 dihedral orientations; top-14 neighbors with correlation ≥`0.82`, plus 3-px border-trimmed high-pass rescore >`0.72`. |
| Local texture | SIFT/RootSIFT keypoints (up to 3,700 per page intra-paper; 1,050 per image cross-unit → 539,358 query points across 569 units; 2 units in Paper 01 yielded no valid points). |
| Candidate geometry | Normal & mirrored matching (`v > 0.87` and `(1 − v) < 0.68 × d₂`, or `v > 0.986`), RANSAC similarity transform (3-px tolerance) filtered by spatial span and unique points. |

Local geometry retained **12,956** intra-unit, **967** intra-paper cross-unit, and **137** cross-paper candidate groups (routes overlap; counts are non-additive).

---

## Page 38 · Chapter 5 · Forensic Methods & Audit Records / Registration Methods

### Recomputation Parameters for Three Priority Figure Groups

Paper 06 tested 8 Fig. 1c panels + 4 Fig. 2c panels (66 pairs); Paper 09 tested 12 Fig. 6i panels (66 pairs); Paper 11 tested 4 Fig. 1e + 3 Fig. 1f + 4 Fig. 5a panels (55 pairs) — **187 pairs** total. Papers 06 and 09 were rendered at `6×` from publisher PDFs; Paper 11 decoded embedded objects 13, 14, and 48 directly (`3×` upsampled for feature detection, transforms mapped back to native pixels). SIFT ratio `< 0.78`; RANSAC similarity fit (`3 px` tolerance for 06/09, `1.5 px` for 11).

| Panel Pair | Inliers / Init. | NCC | Coverage of B | Scale | Shift (x, y px) |
| --- | :---: | ---: | ---: | ---: | ---: |
| 06 `1→2` | 965 / 978 | 0.8867 | 71.7% | 1.0001 | -2.8684, 78.7096 |
| 06 `1→5` | 607 / 616 | 0.8780 | 59.9% | 1.0001 | -32.573, 97.1426 |
| 06 `1→9` | 84 / 97 | 0.8649 | 13.5% | 0.8835 | -58.959, 212.1252 |
| 06 `2→5` | 927 / 936 | 0.9077 | 84.9% | 0.9996 | -29.6039, 18.4959 |
| 06 `2→9` | 302 / 316 | 0.8510 | 36.1% | 0.8829 | -56.2232, 142.3961 |
| 06 `3→7` | 28 / 41 | 0.8301 | 9.9% | 0.9987 | 327.5261, -14.9718 |
| 06 `4→8` | 171 / 183 | 0.8218 | 18.5% | 0.9987 | -126.3528, 208.9383 |
| 06 `5→9` | 369 / 377 | 0.8605 | 45.3% | 0.8833 | -30.0515, 126.0983 |
| 09 `1→4` | 20 / 38 | 0.9594 | 100.0% | 1.1160 | -65.655, -70.156 |
| 11 `3→9` | 108 / 198 | 0.5971 | 66.7% | 1.7240 | -308.107, -591.791 |
| 11 `5→8` | 189 / 371 | 0.6702 | 50.8% | 1.4760 | 71.28, 654.753 |

Coverage of B measures the fraction of B covered by the eroded (`7 × 7` kernel) warped mask of A; NCC is Pearson correlation within that mask. `100.0%` denotes geometric overlap, not identical pixel values.

---

## Page 39 · Chapter 5 · Forensic Methods & Audit Records / Registration Methods

### Perturbation Control: Shifting Registered Alignments by 8 Pixels

High-pass residuals (grayscale minus `σ = 1.6 px` Gaussian blur) were correlated at the registered position and at 8-pixel shifts in all four cardinal directions (excluding boundary pixels).

| Group & Pair | Registered | Right (+8) | Left (−8) | Down (+8) | Up (−8) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 09 `1→4` | 0.7120 | -0.0523 | -0.0260 | -0.0921 | -0.0504 |
| 06 `1→2` | 0.7949 | 0.0009 | -0.0029 | 0.0223 | 0.0214 |
| 06 `1→5` | 0.7619 | -0.0046 | -0.0091 | 0.0214 | 0.0286 |
| 06 `1→9` | 0.7683 | 0.0338 | 0.0366 | -0.0119 | 0.0159 |
| 06 `2→5` | 0.7899 | 0.0062 | 0.0030 | 0.0201 | 0.0215 |
| 06 `2→9` | 0.7683 | 0.0350 | 0.0247 | 0.0007 | 0.0066 |
| 06 `3→7` | 0.7367 | 0.0362 | 0.0379 | 0.0003 | -0.0267 |
| 06 `4→8` | 0.6807 | 0.0058 | 0.0084 | 0.0205 | 0.0175 |
| 06 `5→9` | 0.7716 | 0.0283 | 0.0268 | 0.0108 | 0.0025 |
| 11 `3→9` | 0.4617 | 0.0074 | -0.0019 | 0.0209 | -0.0043 |
| 11 `5→8` | 0.4425 | -0.0099 | 0.0050 | 0.0105 | 0.0174 |

Both Paper 06 `1→2` and the single cell in Paper 09 show sharp peaks at the registered coordinates—demonstrating that perturbation checks verify *positional alignment*, not provenance uniqueness. No blinded review, ground-truth calibration set, independent lab replication, or library-wide false-positive rate estimation was conducted; splicing, cloning/erasure, localized contrast edits, and generative imagery were not systematically screened.

---

## Pages 40–48 · Chapter 5 · Registration Diagnostic Plates

### Page 40 · Paper 06, Panels `1 → 2` (Primary Treatment Conflict)

Same antibody (`PEPCK`), mutually exclusive feeding states: A = Fig. 1c PEPCK hepatocarcinoma `−`; B = Fig. 1c PEPCK hepatocarcinoma `+`. Circles: `1` A `(286, 94)` / B `(283, 173)`; `2` A `(70, 88)` / B `(67, 167)`; `3` A `(178, 166)` / B `(175, 245)`. **965/978** inliers · NCC **0.8867** · Coverage **71.7%** · Scale **1.0001** · Shift `(−2.8684, 78.7096)` px.

![Registration diagnostic plate for Paper 06 panels 1 to 2: Fig. 1c PEPCK hepatocarcinoma minus vs plus](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_040.jpg)
*Figure 12 (Report p. 40): Unannotated A, B, red-cyan overlay, and pseudocolor difference map for Paper 06 panels `1 → 2`.*

### Page 41 · Paper 06, Panels `2 → 5` (Cross-Antibody & Cross-Feeding Conflict)

A = Fig. 1c PEPCK hepatocarcinoma `+`; B = Fig. 1c G6Pase hepatocarcinoma `−`. Circles: `1` A `(169, 37)` / B `(139, 55)`; `2` A `(305, 166)` / B `(275, 184)`; `3` A `(56, 177)` / B `(26, 195)`. **927/936** inliers · NCC **0.9077** · Coverage **84.9%** · Scale **0.9996** · Shift `(−29.6039, 18.4959)` px.

![Registration diagnostic plate for Paper 06 panels 2 to 5: Fig. 1c PEPCK plus vs G6Pase minus](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_041.jpg)
*Figure 13 (Report p. 41): Registration plate for Paper 06 panels `2 → 5` (84.9% coverage).*

### Page 42 · Paper 06, Panels `1 → 5` (Same Feeding State, Different Antibodies)

A = Fig. 1c PEPCK hepatocarcinoma `−`; B = Fig. 1c G6Pase hepatocarcinoma `−`. Circles: `1` A `(287, 102)` / B `(254, 199)`; `2` A `(59, 98)` / B `(26, 195)`; `3` A `(172, 40)` / B `(139, 137)`. **607/616** inliers · NCC **0.8780** · Coverage **59.9%** · Scale **1.0001** · Shift `(−32.573, 97.1426)` px.

![Registration diagnostic plate for Paper 06 panels 1 to 5: Fig. 1c PEPCK minus vs G6Pase minus](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_042.jpg)
*Figure 14 (Report p. 42): Registration plate for Paper 06 panels `1 → 5` (59.9% coverage).*

### Page 43 · Paper 06, Panels `1 → 9` (Cross-Figure Narrow-Band Overlap)

A = Fig. 1c PEPCK hepatocarcinoma `−`; B = Fig. 2c 11β-HSD1 hepatocarcinoma. Circles: `1` A `(329, 21)` / B `(232, 231)`; `2` A `(124, 23)` / B `(51, 232)`; `3` A `(226, 19)` / B `(141, 229)`. **84/97** inliers · NCC **0.8649** · Coverage **13.5%** · Scale **0.8835** · Shift `(−58.959, 212.1252)` px.

![Registration diagnostic plate for Paper 06 panels 1 to 9: Fig. 1c PEPCK minus vs Fig. 2c 11β-HSD1](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_043.jpg)
*Figure 15 (Report p. 43): Cross-figure narrow-band overlap linking Paper 06 Fig. 1c and Fig. 2c (`1 → 9`).*

### Page 44 · Paper 06, Panels `2 → 9` (Cross-Figure Overlap With Scale Change)

A = Fig. 1c PEPCK hepatocarcinoma `+`; B = Fig. 2c 11β-HSD1 hepatocarcinoma. Circles: `1` A `(148, 38)` / B `(74, 176)`; `2` A `(315, 80)` / B `(222, 213)`; `3` A `(223, 98)` / B `(141, 229)`. **302/316** inliers · NCC **0.8510** · Coverage **36.1%** · Scale **0.8829** · Shift `(−56.2232, 142.3961)` px.

![Registration diagnostic plate for Paper 06 panels 2 to 9: Fig. 1c PEPCK plus vs Fig. 2c 11β-HSD1](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_044.jpg)
*Figure 16 (Report p. 44): Cross-figure overlap with ~0.883× scaling linking Paper 06 panels `2 → 9`.*

### Page 45 · Paper 06, Panels `5 → 9` (Cross-Figure Tissue Detail)

A = Fig. 1c G6Pase hepatocarcinoma `−`; B = Fig. 2c 11β-HSD1 hepatocarcinoma. Circles: `1` A `(133, 67)` / B `(87, 185)`; `2` A `(317, 55)` / B `(250, 175)`; `3` A `(225, 34)` / B `(169, 156)`. **369/377** inliers · NCC **0.8605** · Coverage **45.3%** · Scale **0.8833** · Shift `(−30.0515, 126.0983)` px.

![Registration diagnostic plate for Paper 06 panels 5 to 9: Fig. 1c G6Pase minus vs Fig. 2c 11β-HSD1](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_045.jpg)
*Figure 17 (Report p. 45): Cross-figure overlap linking Paper 06 panels `5 → 9` (45.3% coverage).*

### Page 46 · Paper 06, Panels `3 → 7` (Normal Liver Non-Fasted Edge Strip)

A = Fig. 1c PEPCK normal liver `−`; B = Fig. 1c G6Pase normal liver `−`. Circles: `1` A `(18, 136)` / B `(346, 121)`; `2` A `(17, 261)` / B `(345, 246)`. **28/41** inliers · NCC **0.8301** · Coverage **9.9%** · Scale **0.9987** · Shift `(327.5261, −14.9718)` px.

![Registration diagnostic plate for Paper 06 panels 3 to 7: normal liver non-fasted edge overlap](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_046.jpg)
*Figure 18 (Report p. 46): Normal-liver non-fasted narrow edge overlap in Paper 06 (`3 → 7`).*

### Page 47 · Paper 06, Panels `4 → 8` (Normal Liver Fasted Edge Overlap)

A = Fig. 1c PEPCK normal liver `+`; B = Fig. 1c G6Pase normal liver `+`. Circles: `1` A `(335, 31)` / B `(208, 240)`; `2` A `(200, 42)` / B `(73, 251)`; `3` A `(267, 29)` / B `(140, 238)`. **171/183** inliers · NCC **0.8218** · Coverage **18.5%** · Scale **0.9987** · Shift `(−126.3528, 208.9383)` px.

![Registration diagnostic plate for Paper 06 panels 4 to 8: normal liver fasted edge overlap](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_047.jpg)
*Figure 19 (Report p. 47): Normal-liver fasted edge overlap in Paper 06 (`4 → 8`).*

### Page 48 · Paper 09, Panels `1 → 4` (Single-Cell Similarity, No Background Reference)

A = Fig. 6i `Con` Day 1; B = Fig. 6i `IgG` Day 1. Circle `1`: A `(55, 66)` / B `(58, 64)`. **20/38** inliers · NCC **0.9594** · Coverage **100.0%** · Scale **1.1160** · Shift `(−65.655, −70.156)` px.

![Registration diagnostic plate for Paper 09 Fig. 6i Con vs IgG Day 1 single-cell contour](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_048.jpg)
*Figure 20 (Report p. 48): Localized single-cell similarity in Paper 09 Fig. 6i (`1 → 4`), lacking background landmarks.*

---

## Pages 49–51 · Chapter 5 · Full Published Plates

### Page 49 · Paper 06, Full Published Fig. 1 (Fed vs Fasted)

![Full published Fig. 1 from Paper 06, Nature Communications 2013](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_049.jpg)
*Figure 21 (Report p. 49): Full published Fig. 1 from Paper 06 (`PMID 24149070`).*

### Page 50 · Paper 06, Full Published Fig. 2 (Hepatocarcinoma vs Normal Liver)

![Full published Fig. 2 from Paper 06, Nature Communications 2013](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_050.jpg)
*Figure 22 (Report p. 50): Full published Fig. 2 from Paper 06 (`PMID 24149070`).*

### Page 51 · Paper 09, Full Published Fig. 6 (Groups and Colony Culture)

![Full published Fig. 6 from Paper 09, Cellular & Molecular Immunology 2020](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_051.jpg)
*Figure 23 (Report p. 51): Full published Fig. 6 from Paper 09 (`PMID 31649305`).*

---

## Page 52 · Archive Crosswalk

### Mapping of the 21 Reviewed Papers (Report ID vs Archive ID)

Report text uses sequential Report IDs (`01–21`). Raw filenames, cross-paper matrices, recomputation CSVs, and the offline viewer retain Archive IDs. Both map unambiguously via `PMID`.

| Report ID | Archive ID | Research Topic | PMID | Ledger Row | Index Page |
| :---: | :---: | --- | ---: | ---: | ---: |
| 01 | 07 | Lithium carbonate and T cells | 38263463 | 64 | 54 |
| 02 | 08 | AHR and tumor chemoresistance | 38099490 | 69 | 55 |
| 03 | 02 | IDO1 and ROS rhythm | 41826762 | 13 | 56 |
| 04 | 04 | Succinate microparticles and macrophages | 40203081 | 37 | 57 |
| 05 | 09 | Ammonia detoxification and memory T cells | 36471170 | 85 | 58 |
| 06 | 20 | Dexamethasone and hepatocarcinoma gluconeogenesis | 24149070 | 255 | 59 |
| 07 | 19 | Exosomes and lung pre-metastatic niche | 27505671 | 225 | 60 |
| 08 | 06 | Ammonia and effector T cells | 39261719 | 45 | 61 |
| 09 | 15 | Lung cancer microparticles and macrophages | 31649305 | 174 | 62 |
| 10 | 13 | Hypoxia and breast cancer glycogen metabolism | 34348966 | 124 | 63 |
| 11 | 21 | Microparticle-mediated chemotherapy delivery | 23250412 | 263 | 114 |
| 12 | 17 | Lung fibrosis and A20 | 31471107 | 183 | 64 |
| 13 | 01 | Erythrocyte microparticles and dendritic cells | 42919905 | 3 | 65 |
| 14 | 03 | Lysosomal signaling in medulloblastoma | 41259014 | 19 | 66 |
| 15 | 05 | β2 integrin and T cells | 40782798 | 25 | 67 |
| 16 | 10 | Kynurenine and megakaryocytic differentiation | 37919525 | 71 | 68 |
| 17 | 11 | GSDME and pancreatic cancer | 35292781 | 112 | 69 |
| 18 | 12 | IL-2 and T-cell exhaustion | 33432230 | 144 | 70 |
| 19 | 14 | Glycogen metabolism and inflammation | 32286295 | 167 | 71 |
| 20 | 16 | TRIB3 and breast cancer stemness | 31844113 | 177 | 72 |
| 21 | 18 | Fibrin stiffness and dormancy | 29764867 | 197 | 73 |

---

## Page 53 · Chapter 5 · Per-Paper Records

### Source-File Index and Recomputation Guide

| Resource | File and Usage |
| --- | --- |
| Master ledger | `317`-paper CSV: reconstructed row number, PMID, DOI, title, authorship verification flag, archive ID, and bidirectional notice links. |
| Source files | `sources.csv` (file keys, paths, SHA-256); `index.csv` (all screening units); `main.csv` and `online.csv` (publisher links and legend excerpts; Archive 03 full text is `PMC13161473`). |
| Priority evidence | `controls.csv` (keyed by paper and A/B ID); circle-coordinate CSV (crop top-left origin); displacement-retest CSV (full 2D transform coefficients). |
| All candidates | `geo.csv` (group 0 = cross-paper, 1 = intra-paper cross-page, 2 = intra-page); `pan.csv`, `tiles.csv`, `inner0`, `inner1`, and `matrix.csv`. |
| Recomputation | Verify source hashes first, then run `controls.py`, `recover.py`, `spots.py`, and `perturb.py` on copies. Annotated and clean originals are stored separately. |

---

## Pages 54–58 · Chapter 5 · Per-Paper Screening Unit Indices (Papers 01–05)

*Prefix codes denote Archive ID; `P` = local PDF, `F` = publisher figure sequence (main followed by extended data), `PMC` = retrieved full text, `S` = supplementary file, `X` = embedded workbook image; suffix = page or media index.*

### Page 54 · Paper 01 · Lithium Carbonate and T Cells

- **Ledger row 64** · *Nat Immunol* 2024 · No linked editorial notice detected  
- *Lithium carbonate revitalizes tumor-reactive CD8⁺ T cells by shunting lactic acid into mitochondria.*  
- `10.1038/s41590-023-01738-0` · `42` units · `482` candidate regions
- Notes: Main PDF with Extended Data plus source images. `P0` p. 17 and `S12` p. 1 both cover Extended Data Fig. 3a (MCT1 and isotype). Exact matches with Papers 10 and 11 correspond to open-access badges and reporting templates.
- Unit IDs: `07P0_001`–`002`, `004`–`005`, `007`–`008`, `015`–`029`; `07S05_001`–`004`; `07S07_001`–`003`; `07S10_001`–`002`; `07S11_001`; `07S12_001`–`004`; `07S13_001`–`002`; `07S19_001`–`002`; `07S21_001`; `07S25_001`–`002`.

![Thumbnail contact sheet of all 42 screened units for Paper 01, Nature Immunology 2024](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_054.jpg)
*Figure 24 (Report p. 54): Contact sheet of all 42 screening units for Paper 01 (`PMID 38263463`).*

### Page 55 · Paper 02 · AHR and Tumor Chemoresistance

- **Ledger row 69** · *J Clin Invest* 2023 · No linked editorial notice detected  
- *Aryl hydrocarbon receptor sulfenylation promotes glycogenolysis and rescues cancer chemoresistance.*  
- `10.1172/jci170753` · `31` units · `527` candidate regions
- Notes: Main text and supplement. Immunoprecipitation panel on `P1` p. 13 maps locally to uncropped blot on p. 31; full mapping between uncropped bands and group labels remains undetermined. Similar cross-paper chart badges do not indicate shared data.
- Unit IDs: `08P0_003`, `005`–`006`, `008`, `010`, `012`, `014`; `08P1_001`, `003`, `005`, `007`, `009`–`011`, `013`–`014`, `016`, `018`, `020`–`032`.

![Thumbnail contact sheet of all 31 screened units for Paper 02, JCI 2023](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_055.jpg)
*Figure 25 (Report p. 55): Contact sheet of all 31 screening units for Paper 02 (`PMID 38099490`).*

### Page 56 · Paper 03 · IDO1 and ROS Rhythm

- **Ledger row 13** · *Nat Chem Biol* 2026 · No linked editorial notice detected  
- *IDO1 regulating ROS rhythm reveals glycogenolysis/PPP as a cancer treatment target.*  
- `10.1038/s41589-026-02161-w` · `44` units · `1,277` candidate regions
- Notes: Publisher Figs. 1–6, Extended Data Figs. 1–10, and supplements. Similar bands between `F11` and `S21` p. 1 match source-blot-to-figure correspondence. Loading controls from distinct subcellular fractions cannot be deemed identical by band shape alone.
- Unit IDs: `02F01_001`–`02F16_001`; `02S01_002`–`016`; `02S05_001`, `07`, `10`, `12`, `14`, `16`, `18`, `20`, `21`, `23`, `25`, `28`, `30`.

### Page 57 · Paper 04 · Succinate Microparticles and Macrophages

- **Ledger row 37** · *Sci Transl Med* 2025 · No linked editorial notice detected  
- *Succinate-loaded tumor cell-derived microparticles reprogram tumor-associated macrophage metabolism.*  
- `10.1126/scitranslmed.adr4458` · `25` units · `395` candidate regions
- Notes: Main figures absent. `P0` is Data File S3; `P1` is Supplementary Materials. `P0` p. 5 labels S8B/D/F matching glycolysis and succinylation immunoblots in the supplement; these files cannot substitute for final main figures.
- Unit IDs: `04P0_001`–`007`; `04P1_001`, `019`–`021`, `024`, `026`–`027`, `029`, `031`, `033`, `035`, `037`–`043`.

### Page 58 · Paper 05 · Ammonia Detoxification and Memory T Cells

- **Ledger row 85** · *Nat Immunol* 2023 · No linked editorial notice detected  
- *Ammonia detoxification promotes CD8⁺ T cell memory development by urea and citrulline cycles.*  
- `10.1038/s41590-022-01365-1` · `21` units · `392` candidate regions
- Notes: Publisher Figs. 1–7, Extended Data Figs. 1–7, and source images. Gating workflows for Tetramer, CD45.1, and GFP reuse scatterplots from corresponding result figures; legends explicitly disclose this illustrative use.
- Unit IDs: `09F01_001`–`09F14_001`; `09S05_001`, `07`, `09`, `11`, `14`, `17`, `19`.

---

### Page 59 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 06 · Dexamethasone and Hepatocarcinoma Gluconeogenesis**

Ledger Row 255 · *Nat Commun* 2013 · No linked editorial action notice detected · *Switch of glycolysis to gluconeogenesis by dexamethasone for treatment of hepatocarcinoma.*

`10.1038/ncomms3508` / 37 screening units / 247 candidate regions

Main article and supplementary file. Four hepatocarcinoma panels in Fig. 1c and Fig. 2c exhibit strong spatial overlap, alongside edge overlap between two pairs of normal liver panels. Sample-harvesting attribution under differing nutritional conditions remains unresolved.

`20P0_001` `20P0_002` `20P0_003` `20P0_004` `20P0_005` `20P0_006`
`20P0_007` `20P0_008` `20P0_009` `20S343_001` `20S343_002` `20S343_003`
`20S343_004` `20S343_005` `20S343_006` `20S343_007` `20S343_008` `20S343_009`
`20S343_010` `20S343_011` `20S343_012` `20S343_013` `20S343_014` `20S343_015`
`20S343_016` `20S343_017` `20S343_018` `20S343_019` `20S343_020` `20S343_021`
`20S343_022` `20S343_023` `20S343_024` `20S343_025` `20S343_026` `20S343_028`
`20S343_029`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 60 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 07 · Exosomes and the Lung Pre-Metastatic Niche**

Ledger Row 225 · *Cancer Cell* 2016 · No linked editorial action notice detected · *Tumor Exosomal RNAs Promote Lung Pre-metastatic Niche Formation by Activating Alveolar Epithelial TLR3 to Recruit Neutrophils.*

`10.1016/j.ccell.2016.06.021` / 25 screening units / 170 candidate regions

Combined main-text PDF and separate supplementary figures. No animal IDs corroborate whether the WT column represents same-batch littermate controls. Overlap between Fig. 4C and Fig. S4D can be explained as an expanded display of the same epithelial cell population. Duplicate file inclusions have been itemized separately.

| | | | | |
| --- | --- | --- | --- | --- |
| `19P0_001` | `19P0_002` | `19P0_004` | `19P0_005` | `19P0_007` |
| `19P0_009` | `19P0_010` | `19P0_011` | `19P0_012` | `19P0_017` |
| `19P0_018` | `19P0_020` | `19P0_021` | `19P0_022` | `19P0_023` |
| `19P0_024` | `19P0_025` | `19P1_002` | `19P1_003` | `19P1_005` |
| `19P1_006` | `19P1_007` | `19P1_008` | `19P1_009` | `19P1_010` |

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 61 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 08 · Ammonia and Effector T Cells**

Ledger Row 45 · *Nat Cell Biol* 2024 · No linked editorial action notice detected · *Ammonia-induced lysosomal and mitochondrial damage causes cell death of effector CD8+ T cells.*

`10.1038/s41556-024-01503-x` / 12 screening units / 220 candidate regions

Publisher main Figs. 1–6 and Extended Data Figs. 1–6. Fig. 5a, Fig. 5g, and Extended Data Fig. 4f share homologous fields of view (see the electron microscopy pages). Audit priority focuses on multi-metric measurements from the same condition and deduplication of counts.

`06F01_001` `06F02_001` `06F03_001` `06F04_001`
`06F05_001` `06F06_001` `06F07_001` `06F08_001`
`06F09_001` `06F10_001` `06F11_001` `06F12_001`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 62 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 09 · Lung Cancer Microparticles and Macrophages**

Ledger Row 174 · *Cell Mol Immunol* 2020 · No linked editorial action notice detected · *Macrophages reprogrammed by lung cancer microparticles promote tumor development via release of IL-1β.*

`10.1038/s41423-019-0313-2` / 24 screening units / 254 candidate regions

Main article and supplementary figures. Single-cell similarity in Fig. 6i remains pending verification. Single-channel and merged images on pages 5 and 7 of `P0` may legitimately share cell localization, distinct from brightfield images across different treatment conditions.

`15P0_001` `15P0_004` `15P0_005` `15P0_006` `15P0_007`
`15P0_009` `15P0_010` `15P0_012` `15S01_001` `15S01_002`
`15S01_003` `15S01_004` `15S01_005` `15S01_006` `15S01_007`
`15S01_008` `15S01_009` `15S01_010` `15S01_011` `15S01_012`
`15S01_013` `15S01_014` `15S01_015` `15S01_016`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 63 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 10 · Hypoxia and Breast Cancer Glycogen Metabolism**

Ledger Row 124 · *Cancer Res* 2021 · No linked editorial action notice detected · *Hypoxia Promotes Breast Cancer Cell Growth by Activating a Glycogen Metabolic Program.*

`10.1158/0008-5472.can-21-0753` / 17 screening units / 193 candidate regions

Main article, methods, and supplementary figures. PCK1 and FBP1 lanes from different cell lines in Fig. 2B and Fig. S2D show similar band profiles; original blot membrane attribution remains undetermined. Similarity between a β-actin band and one in Paper 15 is only a weak match.

`13P0_001` `13P0_005` `13P0_006` `13P0_007` `13P0_008`
`13P0_010` `13P0_011` `13P0_012` `13P1_002` `13P2_002`
`13P2_003` `13P2_004` `13P2_005` `13P2_006` `13P2_008`
`13P2_009` `13P2_010`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 64 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 12 · Lung Fibrosis and A20**

Ledger Row 183 · *Immunity* 2019 · Corrected · *Targeting Degradation of the Transcription Factor C/EBPβ Reduces Lung Fibrosis by Restoring Activity of the Ubiquitin-Editing Enzyme A20 in Macrophages.*

`10.1016/j.immuni.2019.06.014` / 9 screening units / 192 candidate regions

Main figures unavailable; only a 17-page supplementary PDF was retrieved. The misplaced injection-group image in the original Fig. S7J has been formally corrected (see the correction page). Page 14 of the local PDF cannot substitute for a direct side-by-side comparison between the original and corrected versions.

`17P0_002` `17P0_004` `17P0_006` `17P0_008`
`17P0_010` `17P0_012` `17P0_014` `17P0_016`
`17P0_017`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 65 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 13 · Erythrocyte Microparticles and Dendritic Cells**

Ledger Row 3 · *Nat Biomed Eng* 2026 · No linked editorial action notice detected · *Autologous erythrocyte microparticles drive antitumour T cell immunity via haem-mediated dendritic cell activation.*

`10.1038/s41551-026-01795-4` / 54 screening units / 531 candidate regions

Publisher main Figs. 1–8, Extended Data Figs. 1–9, and supplementary files. Electron micrographs in main Fig. 1b and Extended Data Fig. 8b match the correspondingly labeled source images on `S10` page 1 and `S19` page 8, representing expected main-figure-to-source-image correspondence.

`01F01_001` `01F02_001` `01F03_001` `01F04_001` `01F05_001` `01F06_001` `01F07_001`
`01F08_001` `01F09_001` `01F10_001` `01F11_001` `01F12_001` `01F13_001` `01F14_001`
`01F15_001` `01F16_001` `01F17_001` `01S01_003` `01S01_004` `01S01_005` `01S01_006`
`01S01_007` `01S01_008` `01S01_009` `01S01_010` `01S01_011` `01S01_012` `01S01_013`
`01S10_001` `01S10_002` `01S10_003` `01S10_004` `01S10_005` `01S10_006` `01S10_007`
`01S10_008` `01S10_009` `01S10_010` `01S10_011` `01S10_012` `01S10_013` `01S10_014`
`01S10_015` `01S10_016` `01S10_017` `01S10_018` `01S19_001` `01S19_002` `01S19_003`
`01S19_004` `01S19_005` `01S19_006` `01S19_007` `01S19_008`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 66 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 14 · Lysosomal Signaling in Medulloblastoma**

Ledger Row 19 · *Protein Cell* 2026 · No linked editorial action notice detected · *AhR-Siglec-15 axis regulates lysosomal Ca2+ release for sonic hedgehog medulloblastoma growth via TRPML1.*

`10.1093/procel/pwaf100` / 17 screening units / 337 candidate regions

`PMC13161473` full text and supplementary PDF. Several bands and layout blocks in the knockdown and combination-treatment groups of Fig. 2 appear visually similar (see the blot-band comparison page). Available evidence is insufficient to establish relabeling of the same membrane.

`03PMC_003` `03PMC_005` `03PMC_007` `03PMC_008` `03PMC_009`
`03PMC_011` `03P0_009` `03P0_011` `03P0_014` `03P0_016`
`03P0_018` `03P0_020` `03P0_022` `03P0_023` `03P0_024`
`03P0_025` `03P0_026`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 67 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 15 · β2 Integrin and T Cells**

Ledger Row 25 · *Immunity* 2025 · No linked editorial action notice detected · *Mechanical signaling via β2 integrin decouples T cell proliferation and differentiation for generating stem cell-like CAR T cells.*

`10.1016/j.immuni.2025.07.018` / 25 screening units / 881 candidate regions

Combined main text and supplementary figures. Dish icons in schematics, flow-cytometry axis templates, and table layouts repeat. Reuse of standard schematic icons is benign; independence of reported flow-cytometry percentages requires raw FCS files.

`05P0_001` `05P0_002` `05P0_003` `05P0_004` `05P0_006`
`05P0_008` `05P0_010` `05P0_012` `05P0_014` `05P0_018`
`05P0_019` `05P0_020` `05P0_021` `05P0_022` `05P0_023`
`05P0_029` `05P0_031` `05P0_033` `05P0_035` `05P0_037`
`05P0_039` `05P0_041` `05P0_043` `05P0_044` `05P0_046`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 68 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 16 · Kynurenine and Megakaryocytic Differentiation**

Ledger Row 71 · *Nat Immunol* 2023 · Publisher Correction · *Tumor cell-released kynurenine biases MEP differentiation into megakaryocytes in individuals with cancer by activating AhR-RUNX1.*

`10.1038/s41590-023-01662-3` / 20 screening units / 357 candidate regions

Main article including Extended Data figures. The 2023 correction (`10.1038/s41590-023-01699-4`) addresses LK / LSK labels in Fig. 1c and Fig. 2d; the corrected version supersedes the original. Label corrections are not counted as image duplication.

`10P0_001` `10P0_003` `10P0_004` `10P0_005` `10P0_006`
`10P0_007` `10P0_008` `10P0_009` `10P0_015` `10P0_017`
`10P0_018` `10P0_019` `10P0_020` `10P0_021` `10P0_022`
`10P0_024` `10P0_025` `10P0_026` `10P0_027` `10P0_028`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 69 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 17 · GSDME and Pancreatic Adenocarcinoma**

Ledger Row 112 · *Nat Cell Biol* 2022 · No linked editorial action notice detected · *Gasdermin E mediates resistance of pancreatic adenocarcinoma to enzymatic digestion through a YBX1-mucin pathway.*

`10.1038/s41556-022-00857-4` / 26 screening units / 584 candidate regions

Main article, Extended Data figures, and multiple source-image files. Protein names such as YBX1 and MUC1 and red bounding boxes recur across blots. Exact block matches with Paper 07 originate from standard journal reporting forms and were excluded as experimental-image evidence.

`11P0_001` `11P0_002` `11P0_003` `11P0_004` `11P0_005` `11P0_006`
`11P0_007` `11P0_013` `11P0_015` `11P0_016` `11P0_018` `11P0_020`
`11P0_022` `11P0_023` `11P0_024` `11P0_025` `11P0_026` `11S04_001`
`11S07_001` `11S09_001` `11S11_001` `11S14_001` `11S16_001` `11S18_001`
`11S20_001` `11S22_001`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 70 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 18 · IL-2 and T Cell Exhaustion**

Ledger Row 144 · *Nat Immunol* 2021 · No linked editorial action notice detected · *IL-2 regulates tumor-reactive CD8+ T cell exhaustion by activating the aryl hydrocarbon receptor.*

`10.1038/s41590-020-00850-9` / 20 screening units / 684 candidate regions

Publisher main Figs. 1–7, Extended Data Figs. 1–7, and source files. Nuclear fluorescence positions in `F11` match `S17` page 2; retention of identical structure between single-channel and merged images is expected.

`12F01_001` `12F02_001` `12F03_001` `12F04_001` `12F05_001`
`12F06_001` `12F07_001` `12F08_001` `12F09_001` `12F10_001`
`12F11_001` `12F12_001` `12F13_001` `12F14_001` `12S06_001`
`12S08_001` `12S14_001` `12S17_001` `12S17_002` `12S21_001`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 71 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 19 · Glycogen Metabolism and Inflammation**

Ledger Row 167 · *Nat Commun* 2020 · No linked editorial action notice detected · *Glycogen metabolism regulates macrophage-mediated acute inflammatory responses.*

`10.1038/s41467-020-15636-8` / 31 screening units / 508 candidate regions

Main article and supplementary PDF. Comparisons between p-JNK bands and source membranes involve differing exposures and antibodies. All 295 exact matching blocks with Paper 16 originate from the title page and cannot be used to infer shared biological samples.

`14P0_001` `14P0_003` `14P0_004` `14P0_005` `14P0_006` `14P0_008`
`14P0_009` `14P0_010` `14P0_012` `14P0_014` `14P0_015` `14S01_002`
`14S01_003` `14S01_004` `14S01_005` `14S01_007` `14S01_008` `14S01_009`
`14S01_010` `14S01_011` `14S01_012` `14S01_013` `14S01_014` `14S01_015`
`14S01_016` `14S01_017` `14S01_018` `14S01_019` `14S01_020` `14S01_021`
`14S01_022`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 72 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 20 · TRIB3 and Breast Cancer Stemness**

Ledger Row 177 · *Nat Commun* 2019 · No linked editorial action notice detected · *TRIB3 supports breast cancer stemness by suppressing FOXO1 degradation and enhancing SOX2 transcription.*

`10.1038/s41467-019-13700-6` / 54 screening units / 1,402 candidate regions

Main article, two supplementary PDFs, and 22 embedded images from the Source Data workbook. Fig. 5 on `P0` page 7 shares corresponding membrane texture with `X0` embedded image 7. Workbook media indices reflect ZIP archive reading order only.

| | | | | | | |
| --- | --- | --- | --- | --- | --- | --- |
| `16P0_001` | `16P0_003` | `16P0_004` | `16P0_005` | `16P0_006` | `16P0_007` | `16P0_008` |
| `16P0_010` | `16P0_011` | `16P0_014` | `16S01_002` | `16S01_003` | `16S01_004` | `16S01_006` |
| `16S01_008` | `16S01_010` | `16S01_011` | `16S01_013` | `16S01_014` | `16S01_015` | `16S01_016` |
| `16S01_017` | `16S01_018` | `16S01_020` | `16S01_021` | `16S01_022` | `16S01_023` | `16S02_001` |
| `16S02_002` | `16S02_003` | `16S02_006` | `16S02_015` | `16X0_001` | `16X0_002` | `16X0_003` |
| `16X0_004` | `16X0_005` | `16X0_006` | `16X0_007` | `16X0_008` | `16X0_009` | `16X0_010` |
| `16X0_011` | `16X0_012` | `16X0_013` | `16X0_014` | `16X0_015` | `16X0_016` | `16X0_017` |
| `16X0_018` | `16X0_019` | `16X0_020` | `16X0_021` | `16X0_022` | | |

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

### Page 73 · Chapter 5 Forensic Methods and Audit Records / Individual Paper Records

**Paper 21 · Fibrin Stiffness and Dormancy**

Ledger Row 197 · *Cancer Res* 2018 · No linked editorial action notice detected · *Fibrin Stiffness Mediates Dormancy of Tumor-Repopulating Cells via a Cdc42-Driven Tet2 Epigenetic Program.*

`10.1158/0008-5472.can-17-3719` / 15 screening units / 422 candidate regions

Main article and supplementary figures. Cdc42, DAPI, and Merge panels in Fig. 4 share structural features consistent with multichannel fluorescence imaging. Distinguishing separate channels of the same field from different treatments requires raw multichannel image stacks.

`18P0_001` `18P0_003` `18P0_004` `18P0_005`
`18P0_006` `18P0_008` `18P0_010` `18P1_001`
`18P1_003` `18P1_005` `18P1_008` `18P1_009`
`18P1_011` `18P1_013` `18P1_014`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

---

## Appendix: Complete 317-Paper Career Investigation Ledger (Original Pages 74–88)

The career-wide bibliographic ledger spans **317 PubMed-indexed papers (1994–2026)** bearing the candidate name *Bo Huang* or *B Huang* within the institutional and co-authorship screening window:

- **Identity-hint breakdown**: 293 candidate full-name attributions (`Bo Huang`), 23 abbreviated-name records pending disambiguation (`B Huang`), and 1 record with an unverified institutional match (`PMID 41258122`, noted on Page 89).
- **Targeted image-audit subset**: 21 papers included in the deep multimodal image audit; 296 papers outside the 21-paper subset (none of which should be treated as cleared of risk).
- **Linked editorial-action records**: 16 original papers linked to 19 DOI-bearing publisher notices (see Pages 89–90 and 105).

> **Note on personal contact data**: Contact email strings present in raw PubMed affiliation metadata have been omitted from public-facing English summaries.

The complete machine-readable ledger is archived in [`tables/317篇调查台账.csv`](../../具体案例/黄波_中国医学科学院基础医学研究所/tables/317篇调查台账.csv) (original Chinese column headers) with English column schema documented below:

<details>
<summary>Expand English Column Schema for the 317-Paper Career Investigation Ledger (317 rows)</summary>

| No. | PMID | DOI | Year | Journal | Title | Identity Hint | Author Name | Affiliation (cleaned) | Inclusion Basis | Image-Audit ID | Main-Text PDF | Separate / Combined Supplement | Verified Notice DOI | Early Image Flag | Publication Type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1–317 | Full PubMed IDs | Full DOIs (where assigned) | 1994–2026 | Full journal title | Article title | Candidate attribution / Abbreviated name pending review / Institution pending review | Bo Huang / B Huang | Institutional affiliation (contact emails omitted) | `POS_INST`, `CORE_CO`, or `POS_INST+CORE_CO` | `01`–`21` or Not included in 21-paper subset | Full text / Per-figure / Not counted | Available / Not counted | Verified publisher notice DOI (16 unique papers) | `main` / `supp` / blank | PubMed publication type tags |

*For the full 317-row table, open [`tables/317篇调查台账.csv`](../../具体案例/黄波_中国医学科学院基础医学研究所/tables/317篇调查台账.csv) directly. Key papers cited in the narrative (Papers 06–21 and all 16 papers with verified editorial notices) have their exact DOIs and PMIDs verified in Pages 59–73, 89–90, and 105 of this report.*

</details>

---

### Page 89 · Chapter 6 Historical Actions, Cross-Paper Screening, and Exclusions / Historical Publication Records

**Distinguishing Correction Records from Image Anomalies**

| Original Paper DOI | Notice DOI | Year | Category |
| --- | --- | --- | --- |
| `10.1038/s41467-025-65259-0` | `10.1038/s41467-026-80180-w` | 2026 | Correction |
| `10.1038/s41590-023-01662-3` | `10.1038/s41590-023-01699-4` | 2023 | Correction |
| `10.1186/s13045-022-01315-2` | `10.1186/s13045-022-01323-2` | 2022 | Correction |
| `10.1038/s41551-019-0405-4` | `10.1038/s41551-021-00694-0` | 2021 | Correction |
| `10.1038/s41551-019-0405-4` | `10.1038/s41551-026-01752-1` | 2026 | Correction |
| `10.1016/j.immuni.2019.06.014` | `10.1016/j.immuni.2025.06.015` | 2025 | Correction |

Paper 16 received a Publisher Correction addressing cell-population labels in Fig. 1c and Fig. 2d; this item is not counted as image duplication. Paper 12's mislabeled original figure is itemized separately. Paper 11 carries an Editorial Expression of Concern and is excluded from the correction category on this page.

For `PMID 41258122`, the correspondence between the listed institutional affiliation and the subject of this investigation remains unclear. While the paper is genuinely linked to the listed notice, attribution to this investigator remains unresolved.

*Source: Bidirectional Europe PMC linkage between original articles and editorial notices; DOIs resolve to the publishers. Full titles and notice PMIDs are recorded in [`tables/公告核验.csv`](../../具体案例/黄波_中国医学科学院基础医学研究所/tables/公告核验.csv). Absence of a linked notice applies strictly to the records checked as of this audit.*

---

### Page 90 · Chapter 6 Historical Actions, Cross-Paper Screening, and Exclusions / Historical Publication Records

**Additional Corrections and Retracted Papers**

| Original Paper DOI | Notice DOI | Year | Category |
| --- | --- | --- | --- |
| `10.1038/s41590-019-0542-7` | `10.1038/s41590-020-0630-8` | 2020 | Correction |
| `10.1038/s41467-018-03225-9` | `10.1038/s41467-018-04169-w` | 2018 | Correction |
| `10.1016/j.biomaterials.2016.02.025` | `10.1016/j.biomaterials.2020.120372` | 2020 | Correction |
| `10.1016/j.biomaterials.2016.02.025` | `10.1016/j.biomaterials.2020.120619` | 2021 | Correction |
| `10.3892/ijo.2013.2065` | `10.3892/ijo.2020.5161` | 2021 | Correction |
| `10.1038/nmat3361` | `10.1038/s41563-021-01032-0` | 2021 | Correction |
| `10.1038/ncomms15207` | `10.1038/s41467-025-64654-x` | 2025 | Retraction |
| `10.1038/cddis.2017.407` | `10.1038/s41419-019-1482-8` | 2019 | Retraction |
| `10.1074/jbc.m113.473397` | `10.1016/j.jbc.2021.100756` | 2021 | Retraction |

Where an article first received an Expression of Concern and was subsequently retracted, it is counted once as a retracted paper. Two original papers each received two corrections. Classified by final editorial status, the historical table comprises **3 retractions**, **1 formal Editorial Expression of Concern**, **2 Editor's Notes**, and **10 corrected papers** (16 unique original papers linked to 19 DOI-bearing notices).

An additional 2005 authorship-addition erratum is recorded for `PMID 15958541` (*Cancer Research* 65(19):9108). Because the linkage field lists no notice PMID, it is excluded from the 19 DOI-bearing notices above.

*Source: Bidirectional Europe PMC linkage between original articles and editorial notices; DOIs resolve to the publishers. Full titles and notice PMIDs are recorded in [`tables/公告核验.csv`](../../具体案例/黄波_中国医学科学院基础医学研究所/tables/公告核验.csv). Absence of a linked notice applies strictly to the records checked as of this audit.*

---

### Page 91 · Chapter 6 Historical Actions, Cross-Paper Screening, and Exclusions / Historical Publication Records

**Paper 12 · Fig. S7 Cell Metastasis and Lung Tissue**

![Original Report Page 91 — Paper 12 Fig. S7 lung tissue and cell metastasis panels](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_091.jpg)
*Figure (Original Page 91): Paper 12 (`10.1016/j.immuni.2019.06.014`) Fig. S7 lung tissue and metastasis panels from the supplementary PDF, annotated for comparison with the 2025 correction record (`10.1016/j.immuni.2025.06.015`).*

### Chapter 6 Cross-Paper Local Matching Screening Atlas (Original Pages 92–100)

> Original pages 92–100 present the thumbnail screening atlas of 137 automated candidate local-match pairs across all 210 cross-paper combinations of the 21-paper audit set (corresponding to group 0 of `geo.csv`). Upon individual manual review, **no confirmed cross-paper image reuse was identified**. Detailed geometric coordinates and review parameters are archived in [`tables/controls.csv`](../../具体案例/黄波_中国医学科学院基础医学研究所/tables/controls.csv) and [`tables/位移复验.csv`](../../具体案例/黄波_中国医学科学院基础医学研究所/tables/位移复验.csv).

---

### Page 101 · Chapter 6 Historical Actions, Cross-Paper Screening, and Exclusions / Legitimate Reuse and False Positives

**Source-Image Correspondence and Similar Regions · Part 2**

Circles mark the actual anchor locations of local matches. Crops are taken directly from original pages while preserving surrounding context. Cyan circles denote explainable similarities; orange circles denote insufficient evidence. Source files can be referenced via the dossier IDs below.

- **Paper 01 · Extended Data Fig. 3a and MCT1 source image** — `07P0_017 ↔ 07S12_001` · 11 local inliers | `geo.csv` group 1 / row 50
- **Paper 02 · Immunoprecipitation blot and supplementary membrane** — `08P1_013 ↔ 08P1_031` · 32 local inliers | `geo.csv` group 1 / row 21
- **Paper 17 · "MUC1" text label across different source images** — `11S07_001 ↔ 11S18_001` · 7 local inliers | `geo.csv` group 1 / row 103
- **Paper 18 · Fluorescence image and source-file cell positions** — `12F11_001 ↔ 12S17_002` · 13 local inliers | `geo.csv` group 1 / row 106

![Original Report Page 101 — Source-image correspondence and similar regions, Part 2](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_101.jpg)
*Figure (Original Page 101): Local-match verification crops for Papers 01, 02, 17, and 18. Cyan circles indicate explainable correspondence (source-image traceability or text labels); orange circles indicate insufficient evidence.*

---

### Page 102 · Chapter 6 Historical Actions, Cross-Paper Screening, and Exclusions / Legitimate Reuse and False Positives

**Source-Image Correspondence and Similar Regions · Part 3**

Circles mark the actual anchor locations of local matches. Crops are taken directly from original pages while preserving surrounding context. Cyan circles denote explainable similarities; orange circles denote insufficient evidence. Source files can be referenced via the dossier IDs below.

- **Paper 19 · p-JNK bands and source-membrane region** — `14S01_008 ↔ 14S01_021` · 13 local inliers | `geo.csv` group 1 / row 133
- **Paper 09 · Cell localization between single-channel and merged images** — `15P0_005 ↔ 15P0_005` · 47 local inliers | `geo.csv` group 2 / row 12
- **Paper 09 · Additional fluorescence-channel correspondence** — `15P0_007 ↔ 15P0_007` · 20 local inliers | `geo.csv` group 2 / row 64
- **Paper 20 · Main Fig. 5 and embedded workbook image 7** — `16P0_007 ↔ 16X0_007` · 27 local inliers | `geo.csv` group 1 / row 20

![Original Report Page 102 — Source-image correspondence and similar regions, Part 3](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_102.jpg)
*Figure (Original Page 102): Local-match verification crops for Papers 19, 09, and 20 illustrating expected single-channel/merged alignment and workbook-to-figure correspondence.*

---

### Page 103 · Chapter 6 Historical Actions, Cross-Paper Screening, and Exclusions / Legitimate Reuse and False Positives

**Source-Image Correspondence and Similar Regions · Part 4**

Circles mark the actual anchor locations of local matches. Crops are taken directly from original pages while preserving surrounding context. Cyan circles denote explainable similarities; orange circles denote insufficient evidence. Source files can be referenced via the dossier IDs below.

- **Paper 21 · Shared structure across Cdc42, DAPI, and Merge panels** — `18P0_006 ↔ 18P0_006` · 36 local inliers | `geo.csv` group 2 / row 53
- **Paper 07 · Duplicate inclusion across combined PDF and separate supplement** — `19P0_017 ↔ 19P1_002` · 755 local inliers | `geo.csv` group 1 / row 3
- **Paper 05 · Scatter-plot positions between GFP gating and result panels** — `09F13_001 ↔ 09F13_001` · 33 local inliers | `geo.csv` group 2 / row 65
- **Papers 10 and 09 · Similar loading-control bands; same-membrane origin unconfirmed** — `13P2_008 ↔ 15S01_009` · 9 local inliers | `geo.csv` group 0 / row 46

![Original Report Page 103 — Source-image correspondence and similar regions, Part 4](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_103.jpg)
*Figure (Original Page 103): Local-match verification crops for Papers 21, 07, 05, and the weak cross-paper loading-control match between Papers 10 and 09.*

---

### Page 104 · Chapter 6 Historical Actions, Cross-Paper Screening, and Exclusions / Legitimate Reuse and False Positives

**Paper 20 · Raw Membrane Image in the Fig. 5 Source Data Worksheet**

`41467_2019_13700_MOESM3_ESM.xlsx` | Worksheet `Fig.5` | Embedded image `image7.jpeg`

Cyan circle 1 maps to the band region in the lower portion of Fig. 5h (compare with the bottom row of Page 102). Local correspondence between the embedded workbook image and the published figure fulfills the purpose of Source Data provision. Correspondence alone, however, cannot verify the identity of every individual lane.

*Exported in read-only mode in Excel displaying row/column headers and gridlines. Only print margins were cropped; cell contents were unaltered. Embedded-image provenance was verified via internal file hash.*

![Original Report Page 104 — Paper 20 Fig. 5 Source Data workbook raw membrane image](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_104.jpg)
*Figure (Original Page 104): Read-only Excel export of worksheet `Fig.5` in Paper 20's Source Data workbook (`41467_2019_13700_MOESM3_ESM.xlsx`), highlighting embedded membrane image `image7.jpeg` (cyan circle 1).*

---

### Page 105 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Notice Records

**Separate Accounting of Expressions of Concern and Editor's Notes**

The Expression of Concern for Paper 11 and the independent findings of this investigation point to the exact same two pairs of images. These two sources corroborate one another and must not be double-counted as separate events.

| Original Paper | Publication Record | Relationship to This Investigation |
| --- | --- | --- |
| `10.1038/ncomms2282` | 2025 Editorial Expression of Concern (`10.1038/s41467-025-62941-1`) | Paper 11. Involves Fig. 1e, Fig. 1f, and Fig. 5a. The contradiction in reported treatment duration remains unresolved. |
| `10.1158/0008-5472.can-06-4067` | 2019 Editor's Note (`10.1158/0008-5472.can-19-1891`) | Titled *Editor's Note*; categorized as an Editor's Note. Not included in this 21-paper audit set. |
| `10.1158/0008-5472.can-05-0784` | 2019 Editor's Note (`10.1158/0008-5472.can-19-1889`) | Titled *Editor's Note*; categorized as an Editor's Note. An earlier authorship-addition record also exists. |
| `10.1074/jbc.m113.473397` | 2020 Preceding Expression of Concern (`10.1074/jbc.ec120.014572`) | This article was subsequently retracted (`10.1016/j.jbc.2021.100756`); final status is counted as retracted. |

**Relationship Between Editorial Notices and Independent Evidence**

The August 15, 2025 Editorial Expression of Concern specifies the two pairs of images and relays the authors' statement attributing the overlap to image-selection error while reporting that original data are no longer available. That notice confirms the existence of the dispute without reconstructing actual acquisition timestamps. Spatial measurements in this chapter are derived directly from the published figures.

The two Editor's Notes appear as erratum-linked records in bibliographic databases, but their published titles explicitly designate them as Editor's Notes. They are tabulated separately from formal Expressions of Concern. Historical notices do not automatically flag other co-authored papers as image anomalies in this batch.

Accounting uses the original article as the unit, with individual notices listed separately. The 19 DOI-bearing notices in the historical table map to 16 unique original articles, 3 of which belong to this 21-paper audit set.

---

### Page 106 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Paper 11

**High Spatial Correspondence Between Cell Images Labeled with Different Observation Endpoints**

Paper 11 · *Nat Commun* 2012 · `10.1038/ncomms2282`
*Delivery of chemotherapeutic drugs in tumour cell-derived microparticles.*

**Tier I / 2025 Editorial Expression of Concern / Temporal attribution unresolved**

- **FIG 15**: Published figure (page 3, Fig. 1). Note the two MTX–MP conditions in the right half of panel e; only the third tile is labeled `72 h`.
- **FIG 16**: Published figure (page 6, Fig. 5). `First` in panel a denotes first-generation drug-loaded microparticles. Incubation duration is specified in the caption.

Fig. 1e evaluates the cytotoxicity of methotrexate-loaded microparticles on H22 cells. Fig. 5a compares the effects of first-generation and subsequent microparticle generations. Although the third tile of Fig. 1e and the second tile of Fig. 5a appear to differ in density, relative distances and contours of multiple adjacent cell clusters align under a single uniform scaling transform.

![Original Report Page 106 — Paper 11 published Fig. 1 and Fig. 5](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_106.jpg)
*Figure (Original Page 106): Published Fig. 1 (FIG 15) and Fig. 5 (FIG 16) from Paper 11 (`10.1038/ncomms2282`), showing the compared MTX–MP 72 h tile (Fig. 1e) and First-generation 48 h tile (Fig. 5a).*

---

### Page 107 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Paper 11

**Treatment Labels and Actual Observation Durations Must Be Verified Together**

- **A**: Fig. 1e MTX–MP, `72 h`
- **B**: Fig. 5a First, `48 h`

- **FIG 17**: Unannotated grayscale crops. The `72 h` label in A appears directly on the figure panel; `First` denotes microparticle generation, and the `48 h` duration for B comes from the figure caption.
- **FIG 18**: Analytical overlay. Circles with matching numbers indicate corresponding local regions. The lower row displays A (left) and B (right) enlarged without circle annotations for visual verification.

The small adjacent cells in circle 1, the cell cluster on the right of circle 2, and the intercellular gap in circle 3 preserve their relative geometry across both panels. Scaling alters apparent cell size, and local brightness differs, yet all three regions align simultaneously without independent displacement.

![Original Report Page 107 — Paper 11 grayscale crops and numbered landmark correspondences](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_107.jpg)
*Figure (Original Page 107): Unannotated grayscale crops (FIG 17) and numbered landmark verification (FIG 18) comparing Fig. 1e MTX–MP (`72 h`, A) and Fig. 5a First (`48 h`, B).*

---

### Page 108 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Paper 11

**A Single Scaling Transform Preserves the Arrangement of Multiple Cell Clusters**

- **Left**: A transformed into B's coordinate frame (dark-blue area lies outside A's boundary).
- **Right**: Equal-weight transparent overlay (50% opacity A overlaid on B; non-overlapping region retains B).
- **Bottom**: Comparisons restricted to the valid overlapping region — red/cyan overlay (red from A, cyan from B; higher positional and intensity agreement approaches neutral gray) and 5× amplified pseudo-color grayscale difference map (brighter tones indicate larger discrepancies; black masks denote non-comparable regions).

**FIG 19**: Analytical registration diagnostic.

A is scaled by approximately **1.724×**, shifted approximately **31 pixels left** and **59 pixels up**, with a slight rotation. Of **198 initial feature matches**, **108 inliers** conform to this single transform; the comparable overlap region covers **66.7%** of B. Detail correlation drops from **0.462** to a maximum of approximately **0.021** under four-direction shift controls.

Residual red/cyan fringes remain in the overlay, and the difference map shows localized brightness shifts. The evidence supports a shared spatial origin, but cannot establish that the two files are byte-identical or determine actual acquisition timestamps.

![Original Report Page 108 — Paper 11 transform registration and difference map](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_108.jpg)
*Figure (Original Page 108): Transform registration, red/cyan overlay, and 5× pseudo-color difference map (FIG 19) for Paper 11 Fig. 1e MTX–MP 72 h (A) vs. Fig. 5a First 48 h (B) (`108 / 198` inliers, `66.7%` coverage of B).*

---

### Page 109 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Paper 11

**Control Overlap and Treatment Overlap Carry Different Evidentiary Weight**

- **Fig. 1f Control**: Stability-experiment control
- **Fig. 5a Control**: Generation-comparison control

- **FIG 20**: Both control panels are labeled *Control*. The panel stably corresponding to the Fig. 5a control is **Fig. 1f**, not Fig. 1e's control.
- **FIG 21**: Analytical comparison of A (Fig. 1f) and B (Fig. 5a). Matching circle numbers mark corresponding local regions; enlarged lower-row crops remove circle outlines for verification.

The control pair yields **189 matching features** conforming to a single transform, covering approximately **50.8%** of the right panel. Fig. 1f compares fresh versus 7-day-stored microparticles, whereas Fig. 5a compares microparticle generations. Untreated cells may serve as a shared reference, though whether they originated from the same batch remains unclear.

Shared controls can plausibly account for the correspondence between the two *Control* panels, but **cannot explain** the overlap between two treatment photographs labeled with different incubation durations.

![Original Report Page 109 — Paper 11 Fig. 1f Control vs. Fig. 5a Control comparison](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_109.jpg)
*Figure (Original Page 109): Comparison of Paper 11 Fig. 1f Control (A) and Fig. 5a Control (B) (FIG 20–FIG 21), showing `189` inliers conforming to a single transform covering `50.8%` of B.*

---

### Page 110 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Paper 11

**Two Time Labels Place Mutually Exclusive Demands on the Same Exposure**

The same culture well can be imaged at two distinct time points, but each observation must have its own acquisition timestamp; a single photograph cannot represent two separate endpoint records.

**The Time Discrepancy Comes from the Caption, Not from Generation Terminology**

The third tile of Fig. 1e is labeled `MTX–MP 1 μg/ml, 72 h`. The caption for Fig. 5a explicitly states that the three generations of drug-loaded microparticles were incubated with recipient H22 cells for `48 h`. `First` denotes first-generation microparticles—not day 1. The two stated observation windows differ by **24 hours**.

**Can Same-Well Time-Lapse Tracking Rule Out the Conflict?**

Sequential imaging of the same field can preserve partial structure. Here, however, multiple cell clusters align simultaneously under a single rigid/similarity transform, and the figure caption does not describe these panels as sequential same-well tracking. Without a timestamped image series, two independent exposures cannot be verified—nor can sequential capture be completely ruled out from published figures alone.

The journal notice relays the authors' attribution of the selection error to morphological similarity and reports that experiments were replicated. That explanation is consistent with inadvertent mis-selection, but does not identify which panel retains the true observation time. Newly performed experiments do not provide temporal provenance for historical images.

**Impact on Cytotoxicity and Generational Comparisons**

The evidentiary weight of Fig. 1e's third tile for 72-hour cellular morphology is substantially weakened, as is Fig. 5a's first-generation panel serving as the baseline for subsequent generations. Doxorubicin fluorescence in Fig. 5b provides drug-loading evidence, and Fig. 2 provides *in vivo* results; neither can reconstruct these two MTX observation endpoints.

Unverifiable temporal attribution directly undermines the reliability of both panels as independent endpoint observations.

---

### Page 111 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Paper 11

**Investigation Determination: Endpoint Images Do Not Substantiate Two Independent Observations**

| Assessment Dimension | Investigation Conclusion |
| --- | --- |
| Nature of anomaly | High spatial correspondence between treatment panels labeled with different observation durations, accompanied by an overlapping control pair. |
| Confirmed facts | Panel label and figure caption state `72 h` and `48 h`, respectively. The Editorial Expression of Concern identifies both the treatment and control image pairs. |
| Key evidence | Multiple cell clusters in the treatment panels align under a single scaling transform; the comparable overlap spans roughly two-thirds of the right panel. The control pair is also independently reproducible. |
| Experimental-logic conflict | A single exposure cannot simultaneously represent two time points. Sequential imaging of the same culture well remains theoretically possible, but lacks timestamped sequence evidence. |
| Evidentiary confidence | Confidence in multi-cluster spatial correspondence is high. Whether the images derive from the exact same exposure, and their true acquisition times, remain undetermined. |
| Impact on scientific conclusions | Weakens the 72-hour morphological observation and the first-generation microparticle baseline. Cannot be extrapolated to all experiments or numerical results in the paper. |
| Unresolved key questions | The publisher notice states that raw data are no longer available. Existing materials cannot establish true timestamps, well identities, or the exact scope of error. |
| Research-integrity risk tier | **Tier I — Major research-integrity risk** \| Editorial Expression of Concern: `10.1038/s41467-025-62941-1` |
| Comprehensive determination | The independence of the two temporal endpoints is substantially called into question. The Editorial Expression of Concern publicly documents this dispute without resolving the identity of the historical images or establishing individual intent. |

---

### Page 112 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Registration Plate

**Paper 11 · Panels 3 → 9 | Treatment-Group Correspondence**

`23250412_main.pdf` · Pages 3 & 6 · Panels 3 → 9

**Identical Cell Arrangement; Labeled Time Difference of 24 Hours**

- **A**: Fig. 1e MTX–MP `72 h`
- **B**: Fig. 5a First `48 h`

Matching circle numbers mark corresponding locations on this page only. The bottom row compares square patches centered on each landmark in original unannotated grayscale:

- **● 1**: A `(30, 75)` · B `(22, 69)`
- **● 2**: A `(120, 104)` · B `(178, 118)`
- **● 3**: A `(74, 82)` · B `(98, 82)`

| Inliers / Initial Matches | Registration-Region NCC | Coverage of B | Scale (A→B) | Translation Δx, Δy (px) |
| --- | --- | --- | --- | --- |
| `108 / 198` | `0.5971` | `66.7%` | `1.724` | `-30.8107, -59.1791` |

*From left to right: unannotated A, B, red/cyan overlay, and pseudo-color difference map. Black regions are non-comparable. Coordinates use the upper-left corner of each crop as the origin. Circles highlight illustrative landmarks; metrics are computed over the entire valid overlapping region.*

![Original Report Page 112 — Paper 11 treatment-pair registration plate](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_112.jpg)
*Figure (Original Page 112): Registration plate for Paper 11 treatment panels 3 → 9 (Fig. 1e MTX–MP 72 h vs. Fig. 5a First 48 h; `108/198` inliers, NCC `0.5971`, coverage `66.7%`, scale `1.724`).*

---

### Page 113 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Registration Plate

**Paper 11 · Panels 5 → 8 | Corroborating Evidence**

`23250412_main.pdf` · Pages 3 & 6 · Panels 5 → 8

**Control Fields Across Two Experiments**

- **A**: Fig. 1f Control
- **B**: Fig. 5a Control

Matching circle numbers mark corresponding locations on this page only. The bottom row compares square patches centered on each landmark in original unannotated grayscale:

- **● 1**: A `(77, 45)` · B `(185, 133)`
- **● 2**: A `(18, 109)` · B `(97, 226)`
- **● 3**: A `(43, 72)` · B `(134, 173)`

| Inliers / Initial Matches | Registration-Region NCC | Coverage of B | Scale (A→B) | Translation Δx, Δy (px) |
| --- | --- | --- | --- | --- |
| `189 / 371` | `0.6702` | `50.8%` | `1.476` | `71.28, 65.4753` |

*From left to right: unannotated A, B, red/cyan overlay, and pseudo-color difference map. Black regions are non-comparable. Coordinates use the upper-left corner of each crop as the origin. Circles highlight illustrative landmarks; metrics are computed over the entire valid overlapping region.*

![Original Report Page 113 — Paper 11 control-pair registration plate](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_113.jpg)
*Figure (Original Page 113): Registration plate for Paper 11 control panels 5 → 8 (Fig. 1f Control vs. Fig. 5a Control; `189/371` inliers, NCC `0.6702`, coverage `50.8%`, scale `1.476`).*

---

### Page 114 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / File Records

**Paper 11 · Delivery of Chemotherapeutic Drugs in Microparticles**

Ledger Row 263 · *Nat Commun* 2012 · Editorial Expression of Concern · *Delivery of chemotherapeutic drugs in tumour cell-derived microparticles.*

`10.1038/ncomms2282` / 22 screening units / 111 candidate regions

Main article and supplementary file. Both pairs register reliably; the treatment-duration conflict and potentially shared controls should be evaluated separately. Exact matching blocks with Paper 20 originate from the journal title page.

`21P0_001` `21P0_003` `21P0_004` `21P0_005` `21P0_006`
`21P0_007` `21P0_008` `21S1514_002` `21S1514_003` `21S1514_004`
`21S1514_005` `21S1514_006` `21S1514_007` `21S1514_008` `21S1514_009`
`21S1514_010` `21S1514_011` `21S1514_012` `21S1514_013` `21S1514_014`
`21S1514_015` `21S1514_016`

*Note: The first two digits identify the source-document dossier. `P` denotes a local PDF; `F`, publisher figure order (main figures followed by Extended Data figures); `PMC`, retrieved PMC full text; `S`, supplementary file; and `X`, embedded spreadsheet image. Digits after the underscore indicate page or media index. Listed entries are screening units and include some tables, text, and layout pages.*

![Original Report Page 114 — Paper 11 file records and screening units](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_114.jpg)
*Figure (Original Page 114): Source-document inventory and screening-unit overview for Paper 11 (`10.1038/ncomms2282`).*

---

### Page 115 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Published Figure Plates

**Paper 11 · Fig. 1 Microparticle Treatments and Observation Durations**

![Original Report Page 115 — Paper 11 published Fig. 1](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_115.jpg)
*Figure (Original Page 115): Full published plate of Paper 11 Fig. 1 (`10.1038/ncomms2282`) displaying microparticle treatment panels and observation time labels.*

---

### Page 116 · Chapter 7 Major Anomaly Under an Editorial Expression of Concern / Published Figure Plates

**Paper 11 · Fig. 5 Microparticle Generation Comparisons**

![Original Report Page 116 — Paper 11 published Fig. 5](../../具体案例/黄波_中国医学科学院基础医学研究所/figures/page_116.jpg)
*Figure (Original Page 116): Full published plate of Paper 11 Fig. 5 (`10.1038/ncomms2282`) displaying microparticle generation comparisons (`First`, `Second`, `Third`) and associated controls.*

---

### Page 117 · Image Investigation Conclusions

**Authenticity of Representative Images and Reliability of Quantitative Results**

The most serious issue identified in the image audit is that the independent visual evidence required for two experimental comparisons is compromised. The experimental identity of an image cannot be guaranteed by its published label alone.

| Evidentiary Layer | Paper 06 · Nutritional Condition | Paper 11 · Observation Endpoint |
| --- | --- | --- |
| Confirmed | Large-area spatial correspondence between two hepatocarcinoma tissue sections, additionally linked to two other tumor panels. | Multi-cluster cell correspondence between two treatment images, plus one registrable control pair. |
| Direct conflict | The same harvested tissue cannot simultaneously have opposite feeding histories. | The same single exposure cannot simultaneously come from two time points separated by one day. |
| Direct impact | Fig. 1c cannot serve as clearly sourced, independent between-group visual support. | Temporal authenticity of the 72-hour observation and the first-generation baseline is in doubt. |
| Impact boundary | Primary results from PCR, western blotting, and other functional assays were not tested by this registration. | This image pair alone cannot refute other generations, other drug metrics, or all *in vivo* findings. |
| Attribution uncertainties | True attribution of slides and animals, and whether quantitative identifiers are affected. | Whether two separate acquisitions can be distinguished, and true image-to-timestamp mapping. |

**Evidentiary Strength Is Not Determined by Match Count Alone**

The same displacement test also yields a tight single-cell match in Paper 09. However, because that image lacks independent surrounding background structures, it cannot carry the same evidentiary weight as dense tissue nuclear fields. Strong source correspondence in Papers 08 and 07 occurs in experimental designs that allow the same measured object or control to serve multiple display roles.

Severity depends on whether the images share a recognizable common source **and** whether the experimental design permits that source to be shared.

---

### Page 118 · Image Investigation Conclusions

**Comprehensive Assessment of Image Evidence**

Within the 21-paper audit set, **Paper 06 and Paper 11 each present one Tier I major research-integrity risk**. Both directly concern whether representative experimental images faithfully reflect their labeled conditions.

**Confirmed Image Facts**

Nuclear clusters and tissue gaps in hepatocarcinoma sections, and multiple cell clusters in cell-culture assays, align respectively under unified spatial transforms. The similarity goes beyond comparable staining intensity or cell morphology. Available evidence is sufficient to question the reliability of these photographs as independent observations.

**Recurrence and Systematicity**

Image correspondence occurs multiple times within specific papers, and in Paper 06 spans different assay readouts and figure plates. Both cases involve image-to-condition attribution. However, these shared characteristics do not establish a common cross-paper master image, common operator, or uniform processing pipeline. Available materials **do not support a conclusion of systematic fabrication**.

**Nature and Boundaries of Responsibility**

The publisher-confirmed misuse of an original figure in Paper 12 constitutes a historical editorial fact. For all other items, spatial homology, label mismatch, numerical inaccuracy, and subjective intent represent distinct evidentiary tiers. Existing records cannot establish the latter two as facts, nor can individual responsibility be inferred from author-order position.

The fact that the exact underlying mechanism remains undetermined does not diminish the finding that two major anomalies weaken the associated scientific evidence.

*Scope reminder: The 317 papers form the overall career ledger. Within the 21-paper audit set, 4 papers show image reuse prioritized for review, and 2 exhibit only localized similarity. No paper lacking an equivalent depth of audit documentation has been classified as cleared of risk.*

---

### Page 119 · Comprehensive Investigation Conclusions

**Comprehensive Investigation Opinion: Data Provenance and Image Attribution**

This assessment prioritizes **9 papers** for detailed review: **5 papers** exhibit anomalies suggestive of computationally generated or formula-linked data; **2 papers** exhibit image reuse that directly conflicts with labeled experimental conditions; and **2 papers** exhibit clear image reuse whose nature remains undetermined. Papers 09 and 10 show only localized similarity and are accounted for separately.

**1. Numerical Anomalies Directly Implicate the Provenance of Experimental Results**

In **Paper 01**, within-group dispersion is preserved identically across two measurement sets. In **Paper 02**, across two figures, every group of three values can be reconstructed from only two values within reporting precision. Both patterns hold directly inside the published Source Data tables; even if published figure images were replaced, the numerical relationships would persist.

In **Paper 02**, the figure caption reports `n = 3`. If the mean of two measurements is substituted as a third independent observation, the sample mean remains unchanged while the sample standard deviation shrinks to `1/√2` of its original value. Seven published significance markers disagree with recomputations of the specified statistical tests. Existing records cannot establish whether these two phenomena share a causal link.

**2. Different Arithmetic Patterns Carry Differing Evidentiary Weight**

**Paper 03** displays simultaneous cross-group constant shifts and same-day arithmetic progressions, though column counts in the source table differ from sample sizes in the caption. In **Paper 04**, a subset of triplets matches a summary-column structure while 20 groups exceed tolerance. In **Paper 05**, reported ratios are compatible with integer peak areas. Because complete main texts are still lacking for these three papers, the boundaries among independent samples, summary columns, and calibration values directly govern interpretation.

**3. Image Anomalies Are Accounted for Separately**

The harvesting-condition conflict in **Paper 06** and the observation-time conflict in **Paper 11** both weaken the evidentiary weight of the affected photographs as independent observations. Paper 11 already carries a formal Editorial Expression of Concern (`10.1038/s41467-025-62941-1`). Image homology cannot be used to prove that numerical values in other papers were generated by any particular formula.

**4. Formation Mechanisms and Responsibility**

Repeated copy-pasting of unchanged numbers cannot generate non-zero constant increments. Formula-reference errors, batch transformations, mislabeled summary columns, or missing-value imputations can also leave arithmetic signatures. Available materials cannot distinguish these processes from intentional data construction, nor can author order identify the operator responsible.

The strongest finding is that multiple sets of published numbers can be reconstructed item by item via simple arithmetic operations, and several such relationships stand in substantive tension with the independent observations represented in figure captions. Figure-plate misplacement cannot by itself explain these numerical anomalies. Whether underlying raw measurements exist, whether computational processing was legitimate, and whether subjective intent was involved all remain unestablished by the public record.
