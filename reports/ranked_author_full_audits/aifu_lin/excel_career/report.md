# Modality 1 Audit Report — Rank 93: Aifu Lin (林爱福)

- **Affiliation**: College of Life Sciences / First Affiliated Hospital, Zhejiang University (`浙江大学生命科学学院 / 浙大一院`)
- **Identifiers**: ORCID `0000-0002-3968-3617` | OpenAlex `A5040388557`
- **Seeds Retained & Reproduced**: `10.1038/s42255-020-00325-z` (`PMID 33398195`), `10.1038/s42255-022-00616-7` (`PMID 35995997`)

## 1. Full-Career Disambiguation (`n = 103` Verified PubMed Papers)
- **ORCID Public API**: Returned HTTP 200 with `0` public works/employments; anchored on PubMed E-utilities + EuropePMC + Crossref (`1` false-match rejected: `PMID 23851496`).
- **Dual-Track Career Note**: PubMed XML co-authorship confirms Aifu Lin transitioned from Jian-Zhong Shao's zebrafish immunology lab at ZJU (`2009–2014`) → MD Anderson postdoc with Liuqing Yang / Chunru Lin (`2014–2017`) → PI at ZJU College of Life Sciences (`2017–2026`), continuing collaborations with Jian-Zhong Shao on **both** cancer/lncRNA papers (*Mol Cell* 2018 `30220561`, *PNAS* 2023 `36795754`, *Mol Cell* 2025 `40513568`) and zebrafish immunology (`middle` author). Both tracks are retained and explicitly tagged via `subtrack`.
- **Geography / Era**: `ZJU_China = 86`, `US_China_collab = 16`, `MD_Anderson_US = 1`.
- **Subtracks**: `lncRNA_cancer_metabolism = 53`, `zebrafish_immunology_collab = 28`, `other_biomed_collab = 22`.
- **Authorship Roles**: `corresponding_last = 33`, `co_corresponding = 3`, `first = 4`, `middle = 63`.

## 2. Official Notices (`4` Unique Papers, `0` Retractions, `0` EoCs)
| PMID | DOI | Year | Journal | Era | Role | Notice |
|---|---|---|---|---|---|---|
| 39794466 | `10.1038/s41422-024-01059-3` | 2025 | *Cell Res* | `ZJU_China` | `corresponding_last` | Correction (2025-03-10, `PMID 40065135`) |
| 36376293 | `10.1038/s41467-022-34346-x` | 2022 | *Nat Commun* | `US_China_collab` | `corresponding_last` | Correction (2024-12-10, `PMID 39658552`) |
| 35995997 | `10.1038/s42255-022-00616-7` | 2022 | *Nat Metab* | `US_China_collab` | `corresponding_last` | Correction (2022-09-06, `PMID 36068349`) |
| 30220561 | `10.1016/j.molcel.2018.08.014` | 2018 | *Mol Cell* | `US_China_collab` | `corresponding_last` | Erratum (2018-11-01, `PMID 30388414`) |

## 3. Legal OA Source Data Excel OOXML Forensics (`13/17 = 76.5% CLEAN`, `127` Workbooks)
- **🔴 Priority Investigation (`3` papers: `2` seeds + `1` net-new, all `corresponding_last`, `US_China_collab`)**:
  1. **SEED — `PMID 33398195` (`10.1038/s42255-020-00325-z`, *Nat Metab* 2021, no notice)**: `MOESM17` `ED Fig. 3f` (`shGAS5#1` vs `shGAS5#2` identical on `6/12` timepoints / `12/12` replicate cells), `MOESM21` `ED Fig. 6f EV rep2 − ED Fig. 3f shScr rep1 = [+100,-10,0,0,0,0,+100,+100,+100,0,0,0]`, `ED Fig. 6f EV rep3 / ED Fig. 3f shScr rep2 = 1.200000` on `11/12` timepoints, and `ED Fig. 6v (FH) Malignant − ED Fig. 6u (MDH2) Malignant = +5` exact on `23/23` rows.
  2. **SEED — `PMID 35995997` (`10.1038/s42255-022-00616-7`, *Nat Metab* 2022, Correction 2022)**: `MOESM7` `Figure 4!E8:E26` (`Cholesterol +`) == `D8:D26` (`Cholesterol -`) `+ 0.200000` exact on `19/20` rows (row 7: `0.334 → 0.634`, `+0.300000`), `wb_formulas = 0`.
  3. **NET-NEW — `PMID 37080959` (`10.1038/s41467-023-37871-5`, *Nat Commun* 2023, no notice)**: `MOESM4` (`wb_formulas = 0`, `xml_f = 0`) **`Figure 6e`: `TFR1` Normal (`Z5:Z36`) == `DMT1` Normal (`AC5:AC36`) across `32/32` consecutive 8-decimal values** between two distinct genes (`TFR1` vs `DMT1`).
- **🟠 Qualified Observation (`1` paper, `middle` author)**:
  - `PMID 35701426` (`10.1038/s41467-022-31141-6`, *Nat Commun* 2022, `ZJU_China`, `middle`): `MOESM6` `Supp Fig 3` has exact duplicate adjacent replicate columns (`S14:S25 == T14:T25`, `V14:V25 == W14:W25`, etc.). External-lab collaboration (`middle` author); NOT attributed to Aifu Lin as PI.
- **Clean (`13/17 = 76.5%`)**:
  - `PMID 36376293` (*Nat Commun* 2022, legitimate tumor-cohort replotting), `PMID 28218907` (*Nat Cell Biol* 2017, `Fold Change` vs `FC (abs)`), `PMID 28114269` (*Nat Cell Biol* 2017, cohort stage stratification), `PMID 26751287` (*Nat Cell Biol* 2016, `pep_calc_mr` peptide mass), plus `9` Nature Portfolio papers with zero candidate hits (`42869906`, `41922305`, `41083602`, `39794466`, `38253667`, `34518510`, `34267352`, `33420426`, `31160797`).

*Calibration Note*: Forensic OOXML screening establishes reproducible quantitative anomalies and investigation priority tiers — not definitive proof of intent without raw instrument files, lab notebooks, and author responses.
