# Rank 111: Jing Yuan (`袁晶`) — Modality 3 Legal OA Image Forensics Report

- **Author**: Jing Yuan (`袁晶`), School of Life Sciences, Xiamen University (formerly NIH/NIAID Laboratory of Malaria and Vector Research, Xin-zhuan Su lab)
- **Identifiers**: ORCID `0000-0002-8907-9143` | OpenAlex `A5043219268`
- **Seeds**: `10.1038/s41467-023-38516-3` (`PMC10199041`, 2023) & `10.1038/s41467-025-64158-8` (`PMC12528437`, 2025)
- **Overall Image Forensics Verdict**: **CLEAN (`0/21` L1/L2 unretracted cross-condition image duplications; `1` L3 informational same-strain representative image reuse)**

## 1. Homonym Firewall & Legal OA Denominators

| Metric | Count |
|---|---:|
| Total candidate PubMed records fetched | 343 |
| Purged homonyms (incl. 6 Shenzhen Third People's Hospital & 2 other infectious-disease homonyms) | 309 |
| Verified PubMed papers (`career_ledger.csv`) | 34 |
| Primary legal OA papers with native-DPI figures (AWS S3 `pmc-oa-opendata`) | **21** |
| Non-OA / no PMCID / no S3 figures (`no_pmcid`: 6, `oa_no_s3_figs`: 4, `unavailable_non_oa`: 3 incl. 1 erratum) | 13 |
| Native-DPI figures harvested & screened | **215** |
| Non-schematic sub-panels extracted | **1,394** |
| Intra-paper sub-panel pairs checked | **63,187** |
| Cross-paper sub-panel pairs pHash-screened (ORB-verified) | **907,734** (`65`) |
| Comparison plates rendered (32 main + 13 extra cross-figure) | **45** |
| Plates visually verified locally at high resolution (`MediaResolution=high`) | **39** (100% of non-duplicate/non-same-row-IF) |

### Era & Authorship Role Split (21 Screened Primary OA Papers)
- **Era**: `XMU_China`: **12** | `US_China_collab`: **6** | `NIH_NIAID_US`: **3**
- **Role**: `corresponding_or_last`: **13** | `middle`: **7** | `first_or_co_first`: **1**

## 2. Live Crossref Notice Verification (21 OA Papers)

- **19/21** screened primary OA papers have **no** publisher correction/erratum/retraction notices.
- **2/21** have pre-existing publisher notices (verified live via Crossref API):
  1. `PMC4517878` (`10.1371/journal.pone.0133478`, *PLoS One* 2015, middle author) — Correction `10.1371/journal.pone.0137490` (2015-08-28).
  2. `PMC7327484` (`10.15252/embj.2019104168`, *EMBO J* 2020, corresponding/last) — Erratum `10.15252/embj.2021109070` (2021-09-01). No uncorrected duplications were found in the remaining OA figures of `PMC7327484`.

## 3. Findings Summary

- **L1 (Hard cross-condition raster duplication)**: **0**
- **L2 (Secondary / mitigated image defect)**: **0**
- **Cross-paper image duplication**: **0** (across 907,734 pairs)
- **L3 (Informational note)**: **1**
  - `PMC11885453` (`10.1038/s41467-025-57517-y`, *Nat Commun* 2025, corresponding/last): `extra_13` identified the same mature *Plasmodium* ookinete micrograph appearing in **Fig. 1** (`sir2a::6HA`, Ookinete) and **Fig. 4F** (`sir2a::6HA`, Ookinete). Because **both panels depict the identical tagged strain and developmental stage (`sir2a::6HA` ookinete)**, this represents a benign same-condition representative image reuse rather than a cross-condition manipulation.

## 4. Visual FP Categories Ruled Out (Zero-FP Gate)

1. **Archive/manuscript duplicates** (`PMC11194499` EuropePMC manuscript vs PNAS publisher figures; `PMC9293000` eLife author-response copy `sa2-fig1`).
2. **Split-channel immunofluorescence overlays** (`PMC6561023`, `PMC9719560`, `PMC11452633`).
3. **Multi-panel IF/blot/sensor grid & bar-chart axis templates** (`PMC5727417`, `PMC7145802`, `PMC7327484`, `PMC9293000`, `PMC10899652`, `PMC11144265`, `PMC11885453`, `PMC12528437`).
4. **Metabolic pathway schematic diagrams** (`PMC6561023` Fig. 9).

## 5. Hygiene Confirmation

- Raw downloaded figures and XMLs removed from R2 after plate generation and verification.
- Zero server home-directory path leaks and zero raw email addresses across all synced JSON/MD deliverables.
