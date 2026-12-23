# Cluster C169 Audit Report — HNU, NEU, BUCT & NJTech (Ring-3 Unbiased Baselines)

- **Generated (UTC)**: `2026-12-20T13:45:02.787085+00:00`
- **Compute Server**: R2 (`max 6 threads`, `~/audit_C169_hnu_neu_buct_njtech/`)
- **Global Deduplication Exclusion Set**: `37,959` DOIs / `28,586` PMIDs / `13,153` PMCIDs (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`)
- **Design**: Strict Ring-3 (`1 paper / distinct primary-last/corresponding PI`, 2022–2026 OA Source Data via NCBI E-utilities)

## Executive Summary

- **Total Audited Cohort**: **80 papers / 80 distinct primary-last PIs** (**20 each** across HNU, NEU, BUCT, NJTech), **236 OOXML/BIFF8 spreadsheets** (including `.zip/.rar` unpacked bundles), and **29 XML tables**.
- **Verified Unretracted Hits (`0%` FP Gate)**: **`0` L1 / `0` L2** (`80/80 = 100.0% CLEAN`).
- **ICLAC v14 Table-1 (guarded against `WISH` hybridization collision)**: **`0/80`** misidentified cell lines.
- **Closed-Form 8-Filter XML Table Consistency**: **`0/29`** tables flagged.
- **Live PubMed Status Check**: **`3`** retraction/erratum/corrigendum flags across 80 PMIDs.

## Exact Per-University Clean Denominators

| Hub | University | PMC Screened | Audited Papers | Distinct PIs | Spreadsheets | XML Tables | L1 | L2 | CLEAN Denominator | PubMed Flags |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **HNU** | Hunan University (湖南大学, 985) | 450 | 20 | 20 | 22 | 3 | 0 | 0 | **20/20 (100.0%)** | 0 |
| **NEU** | Northeastern University (东北大学, 985) | 317 | 20 | 20 | 86 | 16 | 0 | 0 | **20/20 (100.0%)** | 2 |
| **BUCT** | Beijing University of Chemical Technology (北京化工大学) | 367 | 20 | 20 | 86 | 3 | 0 | 0 | **20/20 (100.0%)** | 1 |
| **NJTech** | Nanjing Tech University (南京工业大学) | 341 | 20 | 20 | 42 | 7 | 0 | 0 | **20/20 (100.0%)** | 0 |

## Year & Journal Distribution

- **Years**: `2024`: 2, `2025`: 19, `2026`: 59
- **Top Journals**: *Nature Communications* (74), *Scientific Reports* (4), *Communications Biology* (2)

## Key Raw-Evidence Clean Exonerations (Zero-FP Gate)

Automated screening flagged `153/236` spreadsheets across `70/80` papers (dominated by benign uniform `x`-axis wavelength/`2Theta` stepping and stacked spectroscopy reference curves). Direct OOXML inspection (`<f>`, headers, unit quantization, instrument averaging, and live formulas) cleanly exonerated every high-priority mathematical alert:

| Hub | PMCID | DOI | PI | Triggered Detector | Raw-Evidence Exoneration |
|---|---|---|---|---|---|
| NJTech | `PMC13136414` | `10.1038/s41467-026-70738-z` | Wei Zhou | `live_formula_constant` | Benign live Excel averages (`=E2/112`, `=J2/124`, `=P2/59`) computing mean Co-O bond lengths over exact bond counts (112, 124, 59). |
| NJTech | `PMC13129103` | `10.1038/s41467-026-70549-2` | Xuehong Gu | `decimal_tail_lock` | Benign 7-scan integer-averaged Raman counts (`k/7`: `.571, .286, .714, .429, .143, .857`), yielding integer deltas whenever residues match mod 7. |
| NJTech | `PMC13328721` | `10.1038/s41467-026-72523-4` | Hong Xu | `any_position_midpoint` | Benign instrument/dilution quantization step (`0.000625 = 1/1600`) in Supplementary Fig. 8c ABA content (`0.28, 0.2725, 0.233125, 0.19375, 0.206875`). |
| NJTech | `PMC13381932` | `10.1038/s41467-026-73466-6` | Wanqin Jin | `exact_const_offset` | Benign GC retention-time axis offset (`+0.0005 min`) between Feed and Permeate chromatograms in Figure 6a. |
| BUCT | `PMC12855986` | `10.1038/s41467-025-67878-z` | Zhenyu Sun | `any_position_midpoint` | Benign UV-Vis Beer-Lambert concentration series (`0.1, 0.2, 0.3... mM` Fe-DTPA) with `n=2` duplicate averaging (`.00005` half-step). |
| BUCT | `PMC12905375` | `10.1038/s41467-026-68326-2` | Xue Duan | `exact_const_offset` | Benign stacked-curve plotting offset (`-0.5` vertical shift) adjacent to raw `LDO+As/Cd` spectrum in Fig. 4c. |
| BUCT | `PMC13454444` | `10.1038/s41467-026-74878-0` | Xiaoming Sun | `exact_const_offset` | Benign 2D symmetric simulation/potential grid (`c1=1..73`, `R1=1..73`, exact `+36.0` degree/angle step) in Sheet S5. |
| NEU | `PMC13522509` | `10.1038/s41467-026-76023-3` | Hong-bin Sun | `exact_const_offset` | Benign XRD `2Theta` horizontal display offset (`+2.0°`) for visual separation of `DCNQ` vs `DMF-DCNQ` in Figure 1c. |
| NEU | `PMC13424325` | `10.1038/s41467-026-75746-7` | Zhangrun Xu | `any_position_midpoint` | Benign live summary formula `=AVERAGE(B27:E27)` producing `0.0945` in Fig. 3 row 27. |
| NEU | `PMC13714256` | `10.1038/s41467-026-77648-0` | Peng Zhang | `seeded_stream_affine` | Benign uniform cyclic-voltammetry voltage sweep step axis in Figure 2. |
| HNU | `PMC13458526` | `10.1038/s41467-026-75018-4` | Xidong Duan | `exact_block_clone` | Benign shared `Wavelength (nm)` x-axis (`990.45612, 990.42108...`) for `Br-PL` vs `I-PL`; intensity columns are completely distinct. |
| HNU | `PMC13194868` | `10.1038/s41467-026-71149-w` | Libo Gao | `seeded_stream_affine` | Benign Arrhenius linear `Fitting line` column in Fig 3b and cross-column AFM scan coincidence in Fig 2b. |

## Methodology & Zero-FP Notes

1. **Discovery**: Batched NCBI E-utilities (`esearch`/`efetch` `db=pmc`, polite `0.4s` backoff), strictly filtering affiliations to exclude homonym/rival universities (e.g., Hunan Normal/Agricultural/CSU, Northeastern University Boston/USA, Nanjing Univ. of Science & Tech).
2. **Forensic Battery**: Full 12-detector OOXML/BIFF8 Excel suite (`<f>`, `xl/comments*.xml`, `docProps/core.xml`, exact cloning, constant-offset/decimal-tail lock, constant-ratio/1D affine, `seeded_stream_affine`, `any_position_midpoint`, calibrated keyboard-walk `p<1e-10`, `fractional_tail_null_scored`, ImageJ `IntDen/RawIntDen`) + 8-filter XML table consistency + ICLAC v14 Table-1 with strict acronym collision guards.
3. **Spectroscopy/Materials Calibration**: High-rate raw alerts on modern 2025–2026 *Nature Communications* chemistry/materials Source Data arise overwhelmingly from uniform instrument axes (`2Theta`, `Wavelength`, `Retention time`), 7-scan integer averaging (`k/7`), Beer-Lambert linear concentration series, and vertical plotting offsets for stacked XRD/Raman figures. Direct raw OOXML inspection eliminated 100% of these false positives.
