# Rank 73 — Tao Xu (徐涛): Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit

## 1. Author Identity & Disambiguation
- **Canonical Name**: Tao Xu (徐涛)
- **ORCID**: `0000-0002-8260-9754`
- **OpenAlex IDs**: `A5024998766` (396 works, heavily homonym-contaminated); `A5111325612` (11 works, heavily homonym-contaminated)
- **Canonical Affiliations**: Guangzhou Laboratory / Bioland Laboratory (2021–present); Institute of Biophysics, Chinese Academy of Sciences / UCAS (2003–present); formerly Huazhong University of Science and Technology (1992/2000–2003), University of Washington (1999), Max Planck Institute for Biophysical Chemistry (1996–1999)
- **Retained Career Records**: **238** (233 primary articles + 5 correction notice records; 139 OA, 139 PMC)
- **Purged Homonyms / Collisions**: **108** (`homonym_no_affil_no_corroboration`=50, `homonym_hust_other_dept`=21, `homonym_xu_t_initial_collision`=17, `homonym_neg_affil`=13, `homonym_unrelated_affil`=6, `homonym_cas_unrelated_topic`=1)
- **Shared-Lab Split (vs R44 Huisheng Liu)**: **Shared** = **24** | **Independent** = **214**
- **Authorship Role Split (238 retained)**: `middle`=108, `last_non_corr`=59, `co_corresponding`=50, `co_corresponding_last`=16, `first`=3, `unknown`=1, `corresponding_last`=1
- **Seed Retention & Role Verification (3/3 retained)**:
  - `10.1038/s41467-024-50611-7` (*Nat Commun* 2024, `PMC11283558`): `co_corresponding` (11/12) — **Shared w/ R44 Huisheng Liu** — Excel + BLAST seed
  - `10.1038/s41392-024-01790-8` (*STTT* 2024, `PMC11039711`): `co_corresponding` (17/18) — **Shared w/ R44 Huisheng Liu** — BLAST-only seed (0 published `.xlsx` Source Data)
  - `10.1371/journal.pgen.1009607` (*PLOS Genet* 2021, `PMC8219167`): `middle` (8/9) — **Independent of Huisheng Liu** — seed (0 published `.xlsx` Source Data)
- *API Coverage Note*: ORCID Public API (24 work groups) + PubMed XML (`efetch`, 345 PMIDs) + EuropePMC (early-career query returned 121 works; 2 EPMC queries timed out) + Crossref (192/233 DOIs checked). OpenAlex returned HTTP 429 from the server IP and was gracefully skipped fail-fast.

## 2. Official Notices Sweep (Crossref + PubMed XML)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrected Primary Papers**: **4** (5 Author/Publisher Correction notices — **ALL 4 independent of Huisheng Liu**):
  - `10.1038/s41586-024-08280-5` (*Nature* 2024) → `10.1038/s41586-024-08555-x` (*Nature* 2025 Jan;637(8046):E22)
  - `10.1038/s41551-021-00704-1` (*Nat Biomed Eng* 2021) → `10.1038/s41551-021-00787-w` (*Nat Biomed Eng* 2021 Aug;5(8):943)
  - `10.1038/s41592-019-0544-2` (*Nat Methods* 2019) → `10.1038/s41592-019-0655-9` (*Nat Methods* 2019 Nov;16(11):1193)
  - `10.1038/s41598-017-12365-9` (*Sci Rep* 2017) → `10.1038/s41598-018-24790-5` (*Sci Rep* 2018 Apr;8(1):6499) & `10.1038/s41598-018-27562-3` (*Sci Rep* 2018 Jun;8(1):9160)
- *(Crossref Self-Update)*: `10.1371/journal.pgen.1009607` carries a `New version` link to itself.

## 3. Legal OA Source Data Excel OOXML Audit Denominators
| Stratum | `total_with_source_data` | `.xlsx` Files | Sheets | `<f>` Formulas | `confirmed_l1` | `qualified_l2` | `audited_clean` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Shared w/ R44 Huisheng Liu** | 4 | 33 | 205 | 5928 | **1** | 0 | 3 |
| **Independent of Huisheng Liu** | 13 | 24 | 196 | 460 | **0** | 0 | 13 |
| **Total** | **17** | **57** | **401** | **6388** | **1** | **0** | **16** |

### By Authorship Role
| Role Stratum | Papers | Files | `confirmed_l1` | `audited_clean` |
|---|---:|---:|---:|---:|
| Corresponding / Co-corresponding | 13 | 36 | **1** | 12 |
| Last (non-corr) | 1 | 3 | **0** | 1 |
| Middle / Other | 3 | 18 | **0** | 3 |

## 4. Confirmed Hard L1 Proof (Cell-Level Verbatim)

### 4.1 `10.1038/s41467-024-50611-7` (*Nature Communications* 2024 — **Shared w/ R44 Huisheng Liu**, Tao Xu `co_corresponding` 11/12)
File: `41467_2024_50611_MOESM10_ESM.xlsx` (`docProps/core.xml`: creator/lastModifiedBy=`LIHUA CHEN`, modified `2024-07-06T03:16:12Z`; workbook total `<f>=3,035`).
1. **`Fig. 1` (Seed Reproduced — Live Hardcoded Constant-Offset qPCR `Cq` Formulas)**: **173** live arithmetic constant-offset formulas (`-0.335` n=13, `+0.5` n=12, `-0.5324` n=12, `-1.2` n=12, `-0.2254` n=12, `-1.3` n=12, `+0.142` n=12, `-1.253` n=12, `+0.157` n=12, `-2.334` n=12). Example: `BY3: =CB3+0.5 → 25.5852967745911`, `CE3: =CB3-0.5324 → 24.552896774591101`.
2. **`Fig. 2` (Reproduced — Value-Level Constant-Offset Lock)**: **125** hardcoded qPCR `Cq` values shifting by **`-1.053` exactly to 12–13 decimal places** (`M->T`: 42/92, `N->U`: 41/92, `O->V`: 42/69; `ex1e-9=42, 41, 42`).
3. **`Fig. 3` (Reproduced — Value-Level Constant-Offset Lock, rows R177–R207)**: `D->Z` (`-0.385`, 9/15), `E->AA` (`-0.445`, 9/15), `G->AB` (`-1.024`, 7/15), `G->AC` (`-0.834`, 10/15) — all exact to 12–13 decimal places.

> **Attribution Note**: All **13 independent-of-Huisheng-Liu** Source Data Excel papers audited in Tao Xu's career are **100% AUDITED_CLEAN** (`0` confirmed L1, `0` qualified L2). The sole confirmed Excel L1 hit (`10.1038/s41467-024-50611-7`) is a known **shared paper with R44 Huisheng Liu** (who is the last/corresponding author `12/12`, Tao Xu `co_corresponding` `11/12`).

## 5. False-Positive Eliminations (4 Raw-Hit Papers Cleared → 16/17 Clean)
- `10.1038/s41467-025-67635-2` (*Nat Commun* 2025, `co_corresponding`, shared w/ HL): Seurat scRNA-seq DEG tables + 40 benign Metascape GO annotation comments (`xl/comments2.xml`). **CLEAN**.
- `10.1038/s42255-023-00962-0` (*Nat Metab* 2024, `middle`, shared w/ HL): Integer-fraction quantization of islet counts, timestamp frame offset, Voronoi mean/SEM near zero. **CLEAN**.
- `10.1038/s10038-024-01313-x` (*J Hum Genet* 2025, `co_corresponding`, **independent**): GWAS table where col `E` is p-value `~1e-6` and col `M` holds repeated constant `0.018` (`ex1e-9=0`). **CLEAN**.
- `10.1038/s41467-023-40893-8` (*Nat Commun* 2023, `co_corresponding_last`, **independent**): All 4 MOESM files (`MOESM5/6/7/8`) are Seurat scRNA-seq DEG tables (`p_val`, 3-decimal `pct.1/pct.2`, `p_val_adj`). **CLEAN**.
- Remaining 12 papers (including `10.1038/s41467-026-75663-9` shared w/ HL and 11 independent papers): Zero raw OOXML anomalies. **CLEAN**.
