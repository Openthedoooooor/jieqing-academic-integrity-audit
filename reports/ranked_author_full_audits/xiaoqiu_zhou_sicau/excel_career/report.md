# Modality 1 Forensic Audit Report — Rank 133: Xiao-Qiu Zhou (`周小秋`)

- **Institution**: Animal Nutrition Institute, Sichuan Agricultural University (`四川农业大学动物营养研究所`), Chengdu / Ya'an, China
- **ORCID**: `0000-0001-5266-0041` (profile live, `0` works listed in ORCID record; `7` PubMed/EuropePMC records linked by ORCID)
- **OpenAlex**: `A5027278305` (`415` works, `17465` citations — includes non-PubMed aquaculture journals)
- **Seeds**:
  - `10.1016/j.aninu.2025.03.018` (*Animal Nutrition* 2025, `PMID=40896493`, `PMCID=PMC12391779`, BLAST seed)
  - `10.1186/s40104-025-01224-7` (*Journal of Animal Science and Biotechnology* 2025, `PMID=40682111`, `PMCID=PMC12275285`, BLAST seed)
- **Compute Placement**: All harvesting, AWS S3 `pmc-oa-opendata` downloads, archive unpacking, and OOXML forensic scanning ran strictly on remote server **R2**. No third-party Excel `docProps/core.xml` creator/modifier usernames were extracted or printed.

---

## 1. Strict Full-Career Disambiguation (PubMed + EuropePMC + ORCID)

- **Candidate PMIDs EFetch-parsed**: `320`
- **Purged records**: **`67`** (`17` unrelated homonyms — pathology/skin/ovarian/psychiatry/Dongying/Wenzhou/Beihua/Moutai — plus `50` co-author/keyword hits lacking Xiao-Qiu Zhou as author)
- **Verified PubMed records**: **`253`** (`252` primary research/review articles + `1` Published Erratum document)
- **Primary article year span**: **`2010–2027`** (note: `2027` reflects advance issue-date assignment on an epub-ahead-of-print record)
- **OA PMCID count**: **`83`** / `252` (`32.9%`)

### Era Distribution (Primary Articles, N = 252)
| Era | Papers |
|---|---|
| 2010–2015 | 48 |
| 2016–2020 | 100 |
| 2021–2023 | 37 |
| 2024–2027 | 67 |

### Authorship Role Split (Primary Articles, N = 252)
| Role | Count | Share |
|---|---:|---:|
| `corresponding_last` | 118 | 46.8% |
| `co_corresponding` | 50 | 19.8% |
| `first` | 0 | 0.0% |
| `middle` | 84 | 33.3% |

### Top Journals (Primary Articles)
| Journal | Count |
|---|---:|
| Fish Shellfish Immunol | 98 |
| Anim Nutr | 34 |
| Fish Physiol Biochem | 17 |
| J Anim Sci Biotechnol | 16 |
| Br J Nutr | 10 |
| PLoS One | 9 |
| Aquat Toxicol | 8 |
| Food Chem | 7 |
| Front Immunol | 5 |
| Free Radic Biol Med | 4 |
| Ecotoxicol Environ Saf | 4 |
| Food Chem X | 4 |

---

## 2. Official Notices Check (PubMed + Crossref `253/253` HTTP 200)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Published Errata / Corrigenda**: **`1`**
  - Original: `PMID=32800984`, `DOI=10.1016/j.fsi.2020.08.008` (*Fish Shellfish Immunol* 2020 Nov;106:393–403, Xiao-Qiu Zhou `corresponding_last` 9/9)
  - Corrigendum: `PMID=39613705`, `DOI=10.1016/j.fsi.2024.110040` (*Fish Shellfish Immunol* 2025 Jan;156:110040)
  - Confirmed symmetrically via both PubMed (`ErratumIn`/`ErratumFor`) and Crossref (`updated-by`/`update-to`).

---

## 3. Legal OA Source Data Excel OOXML Forensics (Clean Denominators)

- **PMCIDs checked on AWS S3 `pmc-oa-opendata`**: **`83`** (`82/83` listed in S3; `PMC10679820` / `10.1016/j.aninu.2023.07.005` absent from S3 bucket)
- **Springer/BMC/Nature PMCIDs additionally checked via PMC XML**: **`18`** (`0` extra `.xlsx/.xls/.zip` supplementary files found)
- **PMCIDs with `.xlsx/.xls/.xlsm/.zip` archives**: **`6`** (`3` `.zip` archives unpacked into `4` non-Excel files — `2` TIFs + `2` PDFs; **`3` `.xlsx` workbooks** scanned with all 12 OOXML detectors + 11 FP traps)
- **Workbook Verdicts (`3` scanned)**:
  - **`1` Priority Investigation (`L1`)**: `PMC8963965` / `Table_3.xlsx` (**middle author `8/9`**, NOT last/corresponding!)
  - **`1` Qualified / Minor (`L2`)**: `PMC9513311` / `DataSheet_1.xlsx` (`corresponding_last` `11/11`; shared `β-actin` controls ruled benign)
  - **`1` Clean**: `PMC8202958` / `NIHMS1706266-supplement-2.xlsx` (text-only primer table, 0 numeric cells)

### 3.1 Priority Investigation (`L1`): `PMC8963965` — `Table_3.xlsx` (`10.3389/fimmu.2022.770969`)
- **Paper**: *Novel Insight Into Nutritional Regulation in Enhancement of Immune Status and Mediation of Inflammation Dynamics Integrated Study In Vivo and In Vitro of Teleost Grass Carp (Ctenopharyngodon idella): Administration of Threonine*, *Frontiers in Immunology* 2022 (`PMID=35359991`).
- **Authorship Attribution (Fairness Rule)**: **Xiao-Qiu Zhou is `middle` author (`8/9`)**. First author: Yu-Wen Dong (`1/9`); last author: Lin Feng (`9/9`).
- **Formula Audit**: `workbook_total_formulas = 0`, `target_range_formulas = 0` (all values stored as hardcoded IEEE-754 floats), `0` hidden sheets, `0` comments.
- **Finding**: Across the `36` independent fish rows (`rows 2–37`, 6 dietary Thr levels) of `2^(-ΔΔCt)` qPCR data, **`Spleen`** exhibits **`37`** distinct-gene pairs with exact machine-epsilon constant ratios (`spread = 2.22e-16` to `5.33e-15`), and **`Head Kidney`** exhibits **`16`** such pairs.
  - Raw `log2(P[r]/P[2])` values are **continuous/non-quantized** (only `1/36` falls on a `0.1`-unit lattice), confirming housekeeping Ct decimals are present.
  - When computing inter-gene `log2(Q/P)` (`IL-4/13B` vs `IL-4/13A`), continuous housekeeping Ct decimals cancel and **all `36/36` rows** fall on a strict `0.1`-Ct lattice shifted by `+0.016667` (`+0.1/6`), with **`27/36` (`75.0%`) independent fish locked to the exact same single constant** and the remaining 9 rows deviating by discrete jumps (`-0.6` to `+0.8` Ct).
  - *Calibrated assessment*: Raw qPCR instrument files (`.eds`/`.pcrd`/Ct exports) are required to definitively distinguish selective `Ct` copy-shift editing from an extreme `0.1`-Ct quantization artifact across co-expressed genes.

#### Top Exact-Ratio Pairs — `Spleen` (`PMC8963965 / Table_3.xlsx`)
| Column Pair (Verbatim Header) | Exact Ratio `k` | `log2(k)` | Exact Match Rows | Spread |
|---|---:|---:|---:|---:|
| `P` (IL-4/13A) vs `Q` (IL-4/13B) | `1.0116194403` | `+0.016667` | `27/36` | `2.89e-15` |
| `P` (IL-4/13A) vs `S` (Hepcidin) | `1.0842268703` | `+0.116667` | `24/36` | `2.66e-15` |
| `T` (LEAP-2A) vs `U` (LEAP-2B) | `0.9771599684` | `-0.033333` | `24/36` | `2.55e-15` |
| `S` (Hepcidin) vs `V` (β-defensin1) | `0.9330329915` | `-0.100000` | `23/36` | `2.22e-16` |
| `Q` (IL-4/13B) vs `S` (Hepcidin) | `1.0717734625` | `+0.100000` | `20/36` | `5.33e-15` |
| `K` (IL-6) vs `L` (IL-12P35) | `1.0116194403` | `+0.016667` | `19/36` | `2.66e-15` |
| `P` (IL-4/13A) vs `V` (β-defensin1) | `1.0116194403` | `+0.016667` | `15/36` | `2.66e-15` |
| `H` (TNF-α) vs `M` (IL-12P40) | `1.5559186873` | `+0.637767` | `14/36` | `4.44e-16` |
| `S` (Hepcidin) vs `T` (LEAP-2A) | `1.0842268703` | `+0.116667` | `10/36` | `5.33e-15` |
| `P` (IL-4/13A) vs `T` (LEAP-2A) | `1.1755479063` | `+0.233333` | `8/36` | `2.89e-15` |

- Also observed in `Spleen`: exact value clones `Q (IL-4/13B) == V (β-defensin1)` on `6/36` rows (`rows [8, 22, 25, 26, 27, 32]`).

#### Top Exact-Ratio Pairs — `Head Kidney` (`PMC8963965 / Table_3.xlsx`)
| Column Pair (Verbatim Header) | Exact Ratio `k` | `log2(k)` | Exact Match Rows | Spread |
|---|---:|---:|---:|---:|
| `N` (TGF-β1) vs `P` (IL-4/13A) | `0.7845840979` | `-0.350000` | `14/36` | `2.22e-16` |
| `T` (LEAP-2A) vs `U` (LEAP-2B) | `1.0233738920` | `+0.033333` | `14/36` | `2.66e-15` |
| `S` (Hepcidin) vs `T` (LEAP-2A) | `1.0116194403` | `+0.016667` | `8/36` | `5.33e-15` |
| `J` (IFN-γ2) vs `Z` (IKKβ) | `0.8766057213` | `-0.190000` | `7/36` | `2.33e-15` |
| `J` (IFN-γ2) vs `AA` (IKKγ) | `1.7941908175` | `+0.843333` | `7/36` | `4.66e-15` |

### 3.2 Qualified / Minor (`L2`): `PMC9513311` — `DataSheet_1.xlsx` (`10.3389/fimmu.2022.1010221`)
- **Paper**: *Dietary mannan oligosaccharides strengthens intestinal immune barrier function via multipath...*, *Frontiers in Immunology* 2022 (`PMID=36177013`, Xiao-Qiu Zhou `corresponding_last` `11/11`).
- **Formula Audit**: `workbook_total_formulas = 0`, `target_range_formulas = 0`, `0` hidden sheets, `0` comments.
- **Benign Control Ruled Out**: `Western blot` duplicate `β-actin` columns (`F==K` Proximal, `R==W` Middle, `AD==AI` Distal; all `18/18` exact) are legitimate shared loading controls on the same blot membrane.
- **Minor Signal (`L2`)**: `Gene Expression` (`108` rows) contains 2 minor exact-ratio pairs: `M (IL-4/13A)` vs `N (IL-4/13B)` (`k=0.666350127900`, `7/108 = 6.5%`, `spread=1.11e-16`) and `H (IL-12p40)` vs `Y (S6K1)` (`k=2.226469800400`, `4/108 = 3.7%`, `spread=8.79e-14`). Much lower frequency than `PMC8963965`; conservatively graded `L2 / Qualified`.

### 3.3 Clean Workbook: `PMC8202958` — `NIHMS1706266-supplement-2.xlsx` (`10.1016/j.celrep.2021.109122`)
- Text-only primer/oligonucleotide list (`157` rows, `3` columns, `0` numeric cells, `0` formulas, `0` comments).
