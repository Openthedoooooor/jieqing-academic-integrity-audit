# Modality 1 Full-Career Integrity Audit — Rank 119: Qian Li (李乾)

> **CRITICAL IDENTITY & INSTITUTIONAL CORRECTION**
> - **Verified Identity**: **Dr. Qian Li (李乾)**, Principal Investigator, **Shanghai Jiao Tong University School of Medicine (上海交通大学医学院)** — Department of Anatomy and Physiology / Songjiang Research Institute / Center for Brain Science of Shanghai Children's Medical Center.
> - **Education & Career (ORCID `0000-0003-1300-3377`)**: B.S. USTC (2000–2004); Ph.D. SIBCB/CAS (2004–2009); Research Assistant SIBCB (2009–2010); Postdoctoral Research Fellow, Harvard Medical School Dept. of Cell Biology (2011–2016); PI, SJTU School of Medicine (2016–present).
> - **Why Upstream Prompt Said "Xuzhou Medical University"**: ORCID `0000-0003-1300-3377` and both seed DOIs (`10.1038/s41467-021-23823-4`, `10.1038/s41467-025-66051-w`) belong to SJTU, **not** Xuzhou Medical University. One 2025 review (`10.1002/sen2.70008`, *Sensory Neuroscience*, corresponding author Qian Li) includes a co-author affiliated with Xuzhou Medical College, explaining the upstream label mismatch.
> - **Research Field**: Olfactory neuroscience (trace amine-associated receptors [TAARs], monogenic olfactory receptor expression, TRIM66 epigenetic regulation, innate olfactory & pheromone behavior).

## 1. Career Disambiguation & Homonym Firewall
- **OpenAlex `A5100340653` Collision**: OpenAlex merges **405** works across 40+ unrelated Chinese and US universities into `A5100340653`.
- **Verified Clean Career Corpus**: **`42`** verified papers (2008–2026), anchored strictly on ORCID `0000-0003-1300-3377` + SJTU/Harvard/SIBCB affiliation & olfactory-neuroscience topic firewall.
  - Role breakdown: `corresponding_or_last = 20`, `first = 6`, `middle = 16`.
  - Document types: `article = 35`, `book-chapter = 4`, `review = 2`, `editorial = 1`.
- **Explicitly Purged Homonyms**: **`5`** (including `10.1182/blood-2010-05-283879`, *Blood* 2010, Jackson Laboratory hemoglobin QTL genetics — an ORCID/OpenAlex auto-claim collision from an unrelated Qian Li in Bar Harbor, ME).

## 2. Official Notices Audit (PubMed XML + Crossref + OpenAlex)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrections / Errata**: **1**
  - `10.1093/molbev/msac006` (PMID `35021231`, *Molecular Biology and Evolution* 2022, corresponding author Qian Li, SJTU): Correction notice `10.1093/molbev/msac072` (PMID `35640652`).

## 3. Legal OA Source Data Excel OOXML Forensics (Clean Denominators)
- **OA-capable papers probed**: `24` (via AWS S3 `pmc-oa-opendata`, EuropePMC, and Nature/eLife/MSB)
- **Papers with downloadable Excel Source Data**: **`5`** (**`30`** `.xlsx` workbooks total)
- **Exact clean denominator (all Excel papers)**: **`2 / 5`** papers CLEAN (`22 / 30` workbooks clean; `3 / 5` papers carry >=1 verified `L1`/`L2` anomaly — all 3 are **corresponding/last author** papers!).
- **Exact clean denominator (net-new, excluding 2 seeds)**: **`2 / 3`** papers CLEAN (**`1 / 3` net-new `L1` + `L2`**: `10.7554/elife.67170`).

| Paper | Journal (Year) | Role | Workbooks | Verdict | Summary of Raw-Artifact Findings |
|---|---|---|---:|---|---|
| `10.1038/s41467-021-23823-4` *(Seed #1)* | *Nat Commun* (2021) | `corresponding_or_last` | 2 | **L1 (Reproduced)** | `MOESM6` `Figure 1`: `control` Col B == Col C across **13/13 non-zero (15/15 total)** *Taar* genes vs **0/968** non-zero *Olfr* genes (`f=63` workbook, `f=0` target). Secondary `L2`: `Figure 8` `Taar3` SD duplicated into both `mean` & `s.e.` columns. |
| `10.1038/s41467-025-66051-w` *(Seed #2)* | *Nat Commun* (2025) | `corresponding_or_last` | 3 | **L1 (Reproduced)** | `MOESM7` `Supplementary Fig. 4`: **105 exact `(Col D, Col E)` ROI duplicate pairs (210 rows)** copied from `mask1` into `mask2` (`f=18` workbook, `f=0` target). Automated alerts in `Fig. 6g/6h` (exact `100/205%` CDF step quantization) and `MOESM3/4` ChIP/ATAC ties rejected as benign (0% FP). |
| **`10.7554/elife.67170`** *(Net-New)* | ***eLife* (2021)** | **`corresponding_or_last`** | **18** | **L1 + L2 (Net-New)** | **Priority Investigation (`L1`)**: `elife-67170-fig1-data1.xlsx` (`f=0`), `Fig. 1 F` (`Herm-cond` `ΔF/F` calcium imaging): `Col B == Col C` across **71/71 consecutive frames (`R38–R108`)**; propagated into `Fig. 1 G` (`13.46%` entered twice). **Secondary (`L2`)**: `fig2-figsupp1-data1.xlsx`, `1A Egg` == `1B L1` across **6/6 columns × 13/13 timepoints (78/78 cells)**; `1C L2-L3` == `1D Mid-L4` in 3/3 `Herm-cond` columns. Unretracted, no erratum. |
| `10.1038/s41380-025-03300-w` *(Net-New)* | *Mol Psychiatry* (2025) | `middle` | 3 | **CLEAN** | 0 anomalies, 0 formulas, 0 comments. |
| `10.15252/msb.20156639` *(Net-New)* | *Mol Syst Biol* (2015) | `middle` | 4 | **CLEAN** | 0 anomalies, 0 formulas, 0 comments. |

## 4. Calibrated Interpretation & Hygiene
- Without raw lab notebooks, original microscope/imaging files, and author responses, these findings establish **reproducible quantitative anomalies and Priority Investigation tiers** rather than definitive proof of intentional misconduct.
- All deliverables passed automated hygiene checks: **`0` server home-directory path leaks**, **`0` raw email addresses**.
