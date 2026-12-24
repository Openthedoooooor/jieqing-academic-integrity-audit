# Modality 1 Forensic Audit Report — Rank 100: Feifan Guo (`郭非凡`)

## 1. Executive Summary
- **Target**: Feifan Guo (`郭非凡`), Institute of Translational Brain Research / Zhongshan Hospital, Fudan University (formerly SINH / INS, SIBS, CAS; Penn State Univ; Beth Israel Deaconess Medical Center / Harvard Medical School).
- **Identifiers**: ORCID `0000-0001-6628-7647` (`0` public works listed); OpenAlex `A5084253854` (`works_count=42`, `/works` endpoint returned HTTP 429; anchored strictly on PubMed E-utilities/XML + EuropePMC + Crossref).
- **Verified Career Denominator**: **`92` records** (`90` research/review/editorial papers spanning `2004-2026`, plus `2` standalone notice records), purged **`225`** unrelated homonyms/unverified records.
- **Official Notices**: **`0` Retractions**, **`0` Expressions of Concern**, **`4` Corrections/Errata** (including 1 pure publisher volume-number correction).
- **Legal OA Source Data Excel Forensics**: **`10` unique papers** (`40` valid `.xlsx`/`.xls` workbooks including `.zip`-extracted files) audited across **`49`** target OA/publisher papers:
  - **Clean Papers**: **`7/10 (70.0%) CLEAN`** (including 2 automated alerts manually ruled out as benign arithmetic/protocol artifacts).
  - **Seed Priority Investigation (`corresponding_last`)**: **`2/2` reproduced** (`PMID 35778545`, `PMID 41963339`).
  - **Net-New Priority Investigation (`corresponding_last`)**: **`0`** additional papers detected.
  - **Net-New Priority Investigation (`middle` co-author)**: **`1`** paper (`PMID 36280666`, *Nat Commun* 2022, pos `19/23`).

> [!IMPORTANT]
> **Calibrated Interpretation & Fair Attribution**: Without lab notebooks, raw instrument files, and author replies, these findings represent **reproducible quantitative anomalies warranting priority investigation**, not conclusions of intent. Both seed anomalies occur on **`corresponding_last`** papers led by Feifan Guo, whereas the sole net-new anomaly (`PMID 36280666`) occurs on a **`middle` co-author (`pos 19/23`)** collaboration where responsibility should NOT be imputed without independent verification.

## 2. Career Disambiguation, Era & Authorship Role Breakdown
- **Era Breakdown (`90` research/review/editorial papers)**:
  - `SINH_SIBS_CAS` (2007–2021): `61`
  - `Fudan_Univ` (~2021–present): `26`
  - `Penn_State_US` (Research Assistant Professor, Cavener lab): `2`
  - `Harvard_BIDMC_US` (Postdoc, 2002–2005, `PMID 14764630`): `1`
- **Authorship Role Breakdown (`90` research/review/editorial papers)**:
  - `corresponding_last`: `58`
  - `middle`: `28`
  - `co_corresponding`: `2`
  - `first`: `2`
- **Purged Homonyms (Examples)**: Unrelated `Feifan Guo` authors in polyoxometalate electrocatalysis, liquid metal tilt sensors, pulp/papermaking, colorectal surgery, public health, and ecotoxicology (`225` total purged from `318` PubMed XML records inspected).
- **Early-Career Companion Note**: `PMID 16567410` (2006 *J Biochem*, PC12D Ca2+ influx) shares co-authors with verified `PMID 16567411` (2006 *J Biochem*, PC12D TRPC6) but lacks an affiliation string in PubMed XML and is noted separately without inflating the primary denominator.

## 3. Official Notices Audit (`official_notices.csv`)
| Type | Original PMID | Original DOI | Year / Journal | Role | Notice PMID / DOI | Notes |
|---|---|---|---|---|---|---|
| Correction/Erratum | `27993927` | `10.2337/db16-0954` | 2017 *Diabetes* | `corresponding_last` | `28982653` / `10.2337/db17-er12a` | Erratum (ATF4 in AgRP neurons) |
| Correction/Erratum | `36881790` | `10.1093/ecco-jcc/jjad041` | 2023 *J Crohns Colitis* | `corresponding_last` | `37207690` / `10.1093/ecco-jcc/jjad081` | Erratum (CIS in intestinal epithelial cells) |
| Correction/Erratum | `37697166` | `10.1038/s43587-023-00479-x` | 2023 *Nat Aging* | `middle` | `38200274` / `10.1038/s43587-024-00571-w` | Publisher Correction (microglial aging) |
| Correction/Erratum | `41089668` | `10.1093/lifemedi/lnaf027` | 2025 *Life Med* | `corresponding_last` | `42819661` / `10.1093/lifemedi/lnag031` | Batch publisher volume-number correction (8 papers) |

## 4. Source Data Excel OOXML / BIFF8 Verdicts (`excel_verdicts.json`)
### Priority Investigation (`L1`)
1. **`PMID 35778545`** (`10.1038/s42003-022-03609-0`, 2022 *Commun Biol*, **SEED 1**, **`corresponding_last` pos 8/8**):
   - Legacy `.xls` (`MOESM4_ESM.xls`, `wb_formulas=0`).
   - `Fig. 2` (`Fig. 2D` Small Intestine): `10/10` `Ace2` values (`R31`) preserve exact 4–5 decimal tails of `Gcn2` (`R30`) with manual integer shifts `[0, -12, -20, -20, 0]` (`Con`, `C..G`) and `[+30, +60, +60, +90, +80]` (`Gcn2 IKO`, `J..N`).
   - `Fig. 4` (`Fig. 4F` vs `Fig. 4G`, `ACE2` `R30` vs `R37`): `siNC + Con` (`C..H`, `6/6`) identical; `siNC + (-)LEU` (`J..O`, `6/6`) has `4/6` identical and `K` shifted by exact `-10.00000000` (`97.10137094→87.10137094`) and `N` shifted by exact `+10.00000000` (`144.7054015→154.7054015`).
   - `Fig. S11` (`Fig. S11A` `R5` vs `Fig. S11C` `R18`, `siNC` `ACE2` `C..G`, `5/5`): identical, classified as benign/qualified potential shared control.
2. **`PMID 41963339`** (`10.1038/s41467-026-71581-y`, 2026 *Nat Commun*, **SEED 2**, **`corresponding_last` pos 14/14**):
   - `MOESM4_ESM.xlsx` (`wb_formulas=71`, `target_range_formulas=0` in `B12:F12` & `B20:F20`).
   - `Figure2E` (`-AAV-shAUH`, `n=5` mice `B..F`): `R20` (`[120.1708, 128.5705, 119.5626, 116.2165, 126.7736]`) equals `R12` (`[150.1708, 158.5705, 149.5626, 136.2165, 146.7736]`) plus exact `[-30, -30, -30, -20, -20]`, preserving all 4 decimal digits across `5/5` mice.
3. **`PMID 36280666`** (`10.1038/s41467-022-33932-3`, 2022 *Nat Commun*, **NET-NEW**, **`middle` pos 19/23**):
   - `MOESM4_ESM.xlsx` (`wb_formulas=0`, `target_range_formulas=0`).
   - `Extended Data Figure 4c`: ALL `7/7` values in **`Cortex D4` (`C3:C9`)** and **`Olfactory bulb D2` (`J3:J9`)** are bit-for-bit identical (`max_diff = 0.0`): `[12.1428571, 19, 12.7922078, 15.6862745, 16.6666667, 18.2857143, 20.5405405]`.
   - Two-sided unpaired *t*-tests: `OlfBulb CD vs D2` gives `t = -7.337, p = 9.01e-06`; `OlfBulb D2 vs D4` gives `t = 3.594, p = 3.69e-03`.
   - Fair attribution: middle co-author collaboration (`pos 19/23`), NOT led by Feifan Guo.

### Clean Workbooks (Including Ruled-Out Benign Automated Alerts)
- **`PMID 36641530`** (2023 *Commun Biol*, `corresponding_last` pos 9/9): **CLEAN** — `Fig. 1C` `% Original bodyweight` alert caused by two mice both weighing `30.0 g` baseline (`0.1 g` scale resolution → `.000/.333/.667` fractions).
- **`PMID 36456724`** (2022 *Nat Metab*, `middle` pos 16/17): **CLEAN** — baseline pre-switch curve, `~1e-12` distinct p-values, and pair-feeding fixed quotas.
- **`PMID 32504036`, `35697700`, `37130842`, `39261456`, `37697166`**: **CLEAN** — zero mathematical anomalies across all scanned sheets.
