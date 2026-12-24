# Batch 10 #2 — R47 Xia Zhu (朱霞, USTC) Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit

## 1. Author Identity & Disambiguation Summary
- **Canonical Name**: Xia Zhu (朱霞)
- **ORCID**: `0000-0001-6732-9570`
- **OpenAlex ID**: `A5021264172` *(Note: OpenAlex conflated 92 works across multiple unrelated institutions including Sun Yat-sen University, Gansu Agricultural University, Xuzhou Medical College, and Suzhou Municipal Hospital; strict PubMed/ORCID/USTC-neuroscience filtering purged all homonyms.)*
- **Affiliation**: Division of Life Sciences and Medicine / First Affiliated Hospital of USTC, University of Science and Technology of China (Hefei)
- **Candidates Screened**: 188 unique works (ORCID + PubMed E-utilities + seed DOIs)
- **Purged Homonyms / Non-Matches**: **167** (166 automated homonyms/non-matches including 61 other-institution homonyms, 6 USTC non-neuro homonyms, 11 non-USTC homonyms, 88 without Xia Zhu author match + **1 manually purged USTC polymer chemistry homonym**: `10.1021/acsami.2c13339`)
- **Verified Career Corpus**: **21 total records** (2019–2026)
  - **18 peer-reviewed primary research papers** (all **18/18 shared with Zhi Zhang**, 0 independent non-Zhi-Zhang primary papers found)
  - **1 preprint** (`10.21203/rs.3.rs-4473024/v1`, Research Square preprint of `10.1016/j.celrep.2025.116734`, also shared with Zhi Zhang)
  - **2 standalone correction notices** (`10.1038/s42255-026-01648-z`, `10.1038/s41593-019-0522-0`)
- **Seed Retention**: **3/3** retained (`10.1038/s41467-025-57050-y`, `10.1038/s41467-025-68057-w`, `10.1038/s42255-022-00688-5`)

### Authorship Role Breakdown (18 peer-reviewed primary papers)
| Role | Count |
|---|---:|
| `corresponding_last` (publisher-verified) | 2 |
| `co_corresponding` (publisher-verified) | 1 |
| `first` | 3 |
| `middle` | 12 |

---

## 2. Official Notices Sweep (Crossref + PubMed)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrected Primary Papers**: **3**
  1. `10.1038/s42255-023-00866-z` (*Nat Metab* 2023) — Author Correction `10.1038/s42255-026-01648-z` (Nov 2026)
  2. `10.1016/j.celrep.2025.116734` (*Cell Rep* 2026) — Erratum `10.1016/j.celrep.2026.117070` (Feb 2026)
  3. `10.1038/s41593-019-0468-2` (*Nat Neurosci* 2019) — Publisher Correction `10.1038/s41593-019-0522-0` (Nov 2019)

---

## 3. Full-Career Legal OA Source Data Excel OOXML Audit
Raw OOXML (`xl/worksheets/sheet*.xml`) was parsed directly on **32 valid `.xlsx` workbooks (210 sheets)** across **4 OA Source Data papers**. One supplementary file (`10.1016/j.celrep.2019.11.003`, `NIHMS1068444-supplement-Supplemental_Table_S1.xlsx`) returned a non-ZIP payload and is excluded from the clean denominator.

### Stratified Denominators
| Stratum | Audited | Confirmed L1 | Dismissed FP-Trap (Non-L1) | Clean |
|---|---:|---:|---:|---:|
| **Shared with Zhi Zhang** | 4 | **3** | 1 | 0 |
| **Independent of Zhi Zhang** | 0 | 0 | 0 | 0 |
| **Corresponding / Co-corresponding** | 3 | **3** | 0 | 0 |
| **Middle (non-corresponding)** | 1 | 0 | 1 | 0 |

### Paper-by-Paper Raw OOXML Verdicts
1. **`10.1038/s41467-025-68057-w`** (*Nat Commun* 2026, Seed, `corresponding_last` 14/14, `shared_with_Zhi_Zhang=True`) — **CONFIRMED L1** (`<f>=0`, 1 xlsx / 17 sheets, `P < 1e-30`)
   - `41467_2025_68057_MOESM7_ESM.xlsx`, sheet `ED Fig. 13`:
     - `mCherry` `C11:C15` == `C18:C22`: `0.773331, 0.786771, 0.735212, 0.763064, 0.770349`
     - `hM4Di-mCherry` `D11:D15` == `D18:D22`: `0.841829, 0.744789, 0.836679, 0.733613, 0.781161`
2. **`10.1038/s41467-025-57050-y`** (*Nat Commun* 2025, Seed, `corresponding_last` 12/12, `shared_with_Zhi_Zhang=True`) — **CONFIRMED L1** (`<f>=0`, 1 xlsx / 16 sheets, `P < 1e-40`)
   - `41467_2025_57050_MOESM14_ESM.xlsx`:
     - **Constant offset `+2.57` (8/8 pairs)**: `Supplementary Figure 1` `S33:S40` (`Hot plate test/Control`: `42.34, 33.70, 25.89, 29.86, 36.92, 30.33, 40.12, 38.34`) + `2.57` == `Supplementary Figure 2` `S20:S27` (`Hot plate test/Saline/BL`: `44.91, 36.27, 28.46, 32.43, 39.49, 32.90, 42.69, 40.91`).
     - **Constant offset `+0.85` (8/8 pairs)**: `Supplementary Figure 1` `X19:X26` (`18.24, 17.13, 15.93, 17.65, 16.43, 15.48, 18.23, 16.58`) + `0.85` == `Supplementary Figure 2` `X6:X13` (`19.09, 17.98, 16.78, 18.50, 17.28, 16.33, 19.08, 17.43`).
     - **Exact block copy (8/8 pairs)**: `Fig.1` `AH17:AH24` (`Saline BL`) == `AI17:AI24` (`Saline CFA`): `0, 0.333333, 0.666667, 0, 1, 0.333333, 0.333333, 0.333333`; and `Supplementary Figure 1` `O6:O13` == `Supplementary Figure 3` `W19:W26` (`40.66, 40.55, 32.36, 30.55, 28.12, 38.58, 40.18, 38.52`).
3. **`10.1038/s42255-022-00688-5`** (*Nat Metab* 2022, Seed, `co_corresponding` 10/11, `shared_with_Zhi_Zhang=True`) — **CONFIRMED L1** (`<f>=0` in affected sheets, `<f>=3` total benign formulas in MOESM6, 15 xlsx / 95 sheets, `P < 1e-40`)
   - `42255_2022_688_MOESM7_ESM.xlsx`, sheet `Fig. 2b`: `E4:E17` == `Q4:Q17` (14/14 consecutive floats separated by 12 columns: `7.613333, 9.283333, 16.86333, 4.21, 3.703333, 8.93, 14.21, 4.716667, 3.96, 14.93, 4, 10.46667, 9.036667, 1.223333`).
   - `42255_2022_688_MOESM19_ESM.xlsx`, sheet `E Fig. 10c`: `H6:H11` == `M3:M8` (6/6 6-dec floats: `4.71, 3.496667, 1.686667, 1.686667, 1.766667, 3.286667`).
4. **`10.1038/s42255-023-00866-z`** (*Nat Metab* 2023, **NEWLY AUDITED**, `middle` 2/14, `shared_with_Zhi_Zhang=True`, has Nov 2026 Author Correction) — **DISMISSED AS QUANTIZATION FP TRAP (NON-L1)** (`<f>=0`, 15 xlsx / 82 sheets)
   - Both automated 5-cell matches (`MOESM12 Fig. 5d AD3:AD7 == MOESM19 E Fig. 8d S4:S8`: `0, 0.6666667, 6.666667, 12, 14.66667`; `MOESM15 E Fig. 3k J3:J7 == K3:K7`: `0, 4.666667, 16.66667, 26, 32`) are monotonic curves quantized to exact integer multiples of `2/3` that immediately diverge at subsequent rows. **Not escalated to L1.**

---

## 4. Shared-Group Attribution Note
All 18 verified peer-reviewed primary papers and all 3 confirmed L1 Excel papers belong to the shared **Zhi Zhang / Xia Zhu (USTC)** laboratory cluster (zero double-counting with Batch 2 Zhi Zhang). Xia Zhu holds **publisher-verified co-corresponding authorship** on all **3/3** confirmed L1 papers (`2` last+co-corresponding, `1` co-corresponding).
