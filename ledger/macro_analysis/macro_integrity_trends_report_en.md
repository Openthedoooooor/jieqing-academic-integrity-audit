**[简体中文](macro_integrity_trends_report.md) | English** · [Main Report](../../README.en.md)

# Macro Trends in Research Integrity, Evolving Misconduct Modalities, and Institutional Profiles in China

> **Data source**: Crossref's official Retraction Watch Live SQLite database (**74,615** records, 175,708 institutional affiliations; data cutoff **2026-11-27**). All figures are deterministic empirical calculations directly from SQLite—no fabrication, no extrapolation.

## 1. Executive Summary

1. **Global Scale and China's Share**: Across all **74,615** records worldwide (69,130 retractions, 3,747 expressions of concern, 1,571 corrections, and 167 reinstatements), Chinese institutions appear in **39,421 records (52.83%)**. Within the biomedical and life sciences `(BLS)+(HSC)`, China accounts for **18,272 of 39,214** global records (**46.6%**). Even after excluding all Hindawi titles (including 344 records migrated under Wiley) and IEEE, mainstream biomedical journals still account for **11,917** cumulative Chinese records.
2. **Two Historical Surges and a Decade-Long Organic Climb**: The 2010–2011 wave was driven by **mass IEEE conference retractions** (8,057 of 8,331 Chinese records, or 96.7%). The 2023 peak stemmed from the **collapse of Hindawi special issues**, pushing China's annual total to **10,780** (**78.57%** of the global total), of which Hindawi titles accounted for 8,629 (80.0%). Indexed by original publication year, Chinese biomedical retractions climbed uninterrupted for a decade—from 177 in 2012 to **4,409** in the 2022 cohort. Lower counts in the 2024–2026 cohorts (554 → 197 → 58) reflect right-censoring due to retraction lag.
3. **A Two-Speed Retraction Lag**: After removing records with unknown dates, bulk purges of Hindawi, paper-mill, and AI-generated content compressed China's overall 2021–2026 biomedical median retraction lag to **1.88 years** (and just 1.40 years for AI-generated papers). Excluding Hindawi and IEEE, however, the median lag in mainstream biomedical journals rose to **2.95 years** (P75: 4.91 years)—and in **top-tier and flagship journals it reached 3.37 years** (P75: 5.87 years; P90: 9.7 years; 30.3% exceeding 5 years).
4. **Migration of Misconduct Modalities (2010–2026)**:
   - *All Chinese biomedical records*: Paper-mill and fake-peer-review detections surged from 10.04% in 2010–2015 to **65.8%** in 2021–2026, while AI/computer-generated content jumped from 0.06% to **19.94%** (2,782 papers).
   - *Mainstream Chinese biomedical journals (excluding Hindawi and IEEE)*: **Image duplication and manipulation** has remained the dominant forensic modality (28.26% in 2016–2020, rising to **43.11%** in 2021–2026). **Missing raw data or original images** climbed to **14.99%**—and co-occurs with image anomalies in **68.6%** of cases, versus just 0.7% co-occurrence with fake peer review.
5. **Three-Tier Institutional Stratification and the Campus–Hospital Divide**:
   - Within comprehensive C9 and Project 985 universities (biomedical, 2015–2026), affiliated teaching hospitals generate the vast majority of retractions: Shanghai Jiao Tong University (88.6%), Fudan University (86.4%), Sun Yat-sen University (88.1%), Jilin University (93.1%), Shandong University (85.8%), and Zhengzhou University (90.2%). By contrast, the Chinese Academy of Sciences (CAS) system is only 18.4% hospital-linked.
   - **Archetype I (C9 University Campuses + CAS Basic Research)**: Highest share of top-tier and flagship journals (C9 campuses **10.9%**, CAS **11.5%**; pure C9+CAS 10.57% vs. independent hospitals 1.34%, OR = **8.726**, p = 7.32e-36), lowest explicit paper-mill share (**14.1%–13.4%** vs. independent hospitals 40.4%, OR = 0.221, p = 2.26e-25), and highest share of honest errors/self-corrections (18.3%–21.1% vs. independent hospitals 6.6%).
   - **Archetype II (C9/985 Affiliated Clinical Hospitals, n = 3,674)**: China's primary epicenter for **image duplication and manipulation (36.8%** vs. independent hospitals 26.6%, OR = **1.774**, p = 6.31e-30), paired with high raw-data unavailability (11.6%) and the longest median retraction lag (2.32 years).
   - **Archetype III (Independent Clinical Hospitals, n = 5,987 & Provincial Universities, n = 4,542)**: The core epicenter of industrialized paper mills (independent hospitals: **40.4%** explicit paper mills, **65.8%** paper-mill/fake-review family), Hindawi titles (37.5%), and AI-generated content (provincial university campuses **22.1%**, independent hospitals 18.0%), with only 1.3% in top-tier journals.

## 2. Empirical Comparison of Nine Institutional Tiers in China (Biomedical, 2015–2026)

| Institutional Tier | All Disciplines (15–26) | Biomedical (15–26) | Image Manip. % | Missing Raw Data % | Explicit Paper Mill % | Paper-Mill / Fake-Review Family % | AI-Gen. % | Honest Error % | Top-Tier Flagship % | Hindawi Family % | Median Lag (yrs) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C9 Elite Universities (main campus / non-affiliated hospitals) | 1,045 | 531 | 26.7% | 6.4% | 14.1% | 38.8% | 10.0% | 18.3% | 10.9% | 15.1% | 2.22 |
| Chinese Academy of Sciences (CAS / UCAS & institutes) | 446 | 261 | 28.4% | 10.0% | 13.4% | 32.2% | 10.3% | 21.1% | 11.5% | 18.8% | 1.87 |
| Other Project 985 Universities (main campus / non-hospital) | 2,373 | 938 | 27.7% | 6.2% | 19.7% | 49.1% | 11.5% | 14.3% | 6.5% | 19.3% | 2.03 |
| CAMS / PUMC, CAAS, and AMMS | 223 | 220 | 31.8% | 5.9% | 20.0% | 45.9% | 8.2% | 24.1% | 11.4% | 18.6% | 1.95 |
| C9 / 985 Affiliated Clinical Hospitals | 3,691 | 3,674 | 36.8% | 11.6% | 30.5% | 48.1% | 9.9% | 12.1% | 4.8% | 19.9% | 2.32 |
| Independent Medical Universities & Affiliated Hospitals (incl. military / TCM) | 5,858 | 5,665 | 31.3% | 10.2% | 30.9% | 54.2% | 15.0% | 10.0% | 4.2% | 29.8% | 1.92 |
| Non-985 Comprehensive Univ. Affiliated Hospitals (e.g., Zhengzhou, Soochow, Qingdao) | 2,001 | 1,995 | 33.4% | 11.9% | 36.8% | 56.4% | 14.3% | 9.7% | 3.3% | 30.1% | 2.04 |
| Independent Clinical Hospitals (provincial / municipal / county general & central hospitals) | 6,025 | 5,987 | 26.6% | 10.3% | 40.4% | 65.8% | 18.0% | 6.6% | 1.3% | 37.5% | 1.73 |
| Other Project 211 & Provincial Comprehensive / STEM Univ. (main campus) | 16,061 | 4,542 | 19.0% | 6.2% | 31.5% | 65.0% | 22.1% | 8.7% | 2.7% | 33.4% | 1.63 |
| *[Sensitivity]* Pure C9 Main Campus (excl. all hospital co-authors) | 754 | 246 | 22.4% | 4.5% | 13.0% | 45.5% | 13.0% | 15.4% | 10.2% | 15.0% | 2.10 |
| *[Sensitivity]* Pure CAS System (excl. all hospital co-authors) | 328 | 144 | 25.7% | 10.4% | 13.2% | 29.2% | 9.0% | 22.2% | 12.5% | 12.5% | 1.79 |
| *[Sensitivity]* Pure C9 Main Campus + CAS (no hospital co-authors) | 1,043 | 369 | 23.6% | 6.8% | 13.0% | 39.8% | 11.7% | 17.6% | 10.6% | 14.1% | 2.00 |
| *[Sensitivity]* Pure C9 / 985 Main Campus + CAS (no hospital co-authors) | 2,836 | 825 | 20.5% | 5.2% | 14.6% | 48.9% | 13.1% | 14.4% | 6.8% | 17.6% | 1.79 |
| *[Aggregate]* All Clinical Hospitals & Medical University Systems | 13,548 | 13,301 | 30.6% | 10.5% | 35.5% | 58.4% | 15.2% | 8.9% | 3.0% | 31.4% | 1.89 |

## 3. Forensic Profiles Across Four Journal Tiers (Chinese Biomedical, 2015–2026)

| Journal Tier | Retractions (Share) | Image Manip. % | Hard-Data Fabr. % | Image or Hard Data % | Explicit Paper Mill % | Fake Review % | AI-Gen. % | Honest Error % | Median Lag (yrs) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Top-Tier / High-Impact Flagships (CNS / Nature sub-journals / PNAS / JBC / Oncogene, etc.) | 502 (3.0%) | **67.5%** | 29.3% | **71.3%** | 9.6% | 0.0% | 0.4% | 23.1% | 3.37 |
| Mainstream Publishers (Elsevier / Springer / non-Hindawi Wiley, etc.) | 7,782 (47.1%) | **31.1%** | 20.5% | **39.0%** | 20.2% | 24.5% | 2.2% | 12.3% | 2.23 |
| High-Volume OA / Mega-Journals (PLoS One / Sci Rep / Spandidos / MDPI, etc.) | 3,050 (18.4%) | **55.6%** | 40.7% | **71.8%** | 23.9% | 6.3% | 0.2% | 11.9% | 3.76 |
| Hindawi / Wiley-Hindawi & IEEE Bulk-Purged Titles | 5,195 (31.4%) | **1.1%** | 0.5% | **1.3%** | 63.2% | 97.7% | 50.2% | 0.7% | 1.34 |

## 4. Empirical Targeting Priorities for Premier Life-Sciences Laboratories

Based on the cohort of Chinese biomedical retractions in top-tier and flagship journals (2015–2026, n = 502):

- **Highest-Yield Forensic Modalities**: **Image duplication and manipulation (67.5%)** and **core data fabrication or missing raw data (29.3%)** together cover **71.3%** of flagship retractions, whereas fake peer review stands at **0.0%** and AI-generated text at just **0.4%**. Deep audits of premier life-sciences laboratories (including Distinguished Young Scholar-tier groups) should therefore allocate over 75% of audit effort to **multi-panel experimental image forensics (Western blots, flow cytometry, fluorescence microscopy, histology, and colony-formation assays)** alongside **Source Data Excel statistical-distribution, duplicated-column, and raw-image consistency checks**, supplemented by primer and cell-line BLAST verification.
- **Prime Unexamined Window**: Because the median retraction lag in top-tier flagship journals is **3.37 years** (IQR: 1.9–5.87 years; P90: 9.7 years), **papers published between 2019 and 2024** represent the largest stock of potentially unflagged issues not yet screened by PubPeer or journal editors.
- **Top 10 High-Frequency Flagship Journals (Chinese Biomedical, 2015–2026)**:

| Rank | Journal Title | Primary Publisher | Retractions | Image Issues % | Missing Raw Data % | Explicit Paper Mill % | Median Lag (yrs) |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | Molecular Therapy - Nucleic Acids | Elsevier - Cell Press | 76 | **78.9%** | 17.1% | 36.8% | 2.51 |
| 2 | Journal of Experimental & Clinical Cancer Research: (CR) | Springer - Biomed Central (BMC) | 69 | **76.8%** | 14.5% | 14.5% | 2.82 |
| 3 | Cell Death & Disease | Springer - Nature Publishing Group | 57 | **82.5%** | 5.3% | 10.5% | 3.65 |
| 4 | The Journal of Biological Chemistry | American Society for Biochemistry and Molecular Biology (ASBMB) | 54 | **57.4%** | 18.5% | 0.0% | 7.94 |
| 5 | Molecular Cancer | Springer - Biomed Central (BMC) | 32 | **87.5%** | 3.1% | 6.2% | 4.30 |
| 6 | Oncogene | Springer - Nature Publishing Group | 24 | **83.3%** | 16.7% | 0.0% | 4.75 |
| 7 | Molecular Therapy | Elsevier - Cell Press | 22 | **90.9%** | 0.0% | 4.5% | 4.59 |
| 8 | Nature Communications | Springer - Nature Publishing Group | 19 | **73.7%** | 0.0% | 0.0% | 4.53 |
| 9 | Cancer Research | American Association for Cancer Research | 16 | **62.5%** | 6.2% | 0.0% | 11.02 |
| 10 | The Journal of Clinical Investigation (JCI) | American Society for Clinical Investigation | 11 | **18.2%** | 0.0% | 0.0% | 7.76 |

## 5. Methodology and Limitations

- **Detection Bias**: Retraction Watch captures only detected and publicly acted-upon retractions, expressions of concern, and corrections; it does not measure the true underlying rate of misconduct.
- **Right-Censoring**: The 2024–2026 publication cohorts are heavily right-censored by retraction lag (2.95 years median in mainstream biomedical journals; 3.37 years in top-tier flagships).
- **Institutional and Publisher Cleaning**: Hindawi titles migrated to Wiley are dynamically consolidated; foreign, Hong Kong, Macao, and Taiwan affiliations in international collaborations are filtered record by record; and pure main-campus sensitivity checks confirm the robustness of core conclusions.

## 6. Output Artifacts

- `china_yearly_trends.csv`
- `method_evolution_yearly.csv`
- `china_institution_profiles.csv`
- `institution_tier_comparison.csv`
- `retraction_lag_stats.csv`
- `tier_top_journals.csv`
- `journal_tier_forensic_profiles.csv`
- `elite_c9_cas_targeting_matrix.csv`
- `macro_integrity_trends_report.html`
- `macro_integrity_trends_report.md`
- `macro_integrity_trends_report_en.md`
