# Rank 52: Xuliang Deng (邓旭亮) — Modality 1 Audit Report
**Institution**: School & Hospital of Stomatology, Peking University (Beijing, China)  
**ORCID**: `0000-0003-1838-6274` | **OpenAlex**: `A5083899273` (429 fallback to ORCID + EuropePMC + PubMed + Crossref)  
**Known Seeds**: `10.1038/s41392-026-02912-0` (BLAST seed), `10.1038/s41467-023-39744-3` (Excel seed, shared w/ R22 Lili Chen), `10.1038/s41467-024-54576-5` (Excel seed)

## 1. Career Disambiguation & Clean Denominators
- **Raw unique candidates**: `354` (ORCID Public API: `259`, EuropePMC: `164/210/175`, PubMed E-utilities: `188` union, `241` PubMed XML records fetched)
- **Homonyms purged**: `19` (strict ORCID / PKU Stomatology affiliation filter)
- **Standalone notice records separated**: `4`
- **True career corpus (`N`)**: **`331`**
- **Author role breakdown**:
  - `corresponding_last`: `25`
  - `corresponding`: `13`
  - `last_non_corr`: `79`
  - `first`: `6`
  - `middle`: `208`
- **Shared papers with R22 Lili Chen (`陈莉莉`)**: **`21`** (including Excel seed `10.1038/s41467-023-39744-3` and `10.1038/s41392-025-02251-6`, `10.1002/advs.78628`, `10.1016/j.bioactmat.2024.05.016`, `10.1002/adma.202306292`, etc.)
- **All 3 known seeds verified in career corpus**: `True`

## 2. Official Notices Audit (Crossref + PubMed)
- **Crossref pass-2 resolution**: `267/283` resolved (`16` non-Crossref CNKI 404s, `0` errors)
- **Retractions**: **`0`**
- **Expressions of Concern (EOCs)**: **`0`**
- **Papers with Errata / Author Corrections**: **`6`** (`10` total notice records incl. `4` standalone notice records separated from corpus)
  - `10.1016/j.bioactmat.2025.12.057`
  - `10.1039/d2tb02054h`
  - `10.1016/j.bioactmat.2020.12.020`
  - `10.1089/ten.tea.2014.0395`
  - `10.1016/j.biomaterials.2013.08.024`
  - `10.1088/1748-6041/6/5/055008`

## 3. Legal OA Source Data Excel & Raw OOXML Forensics
- **OA publisher/PMC targets probed**: `231`
- **Papers with legally harvested valid `.xlsx` workbooks**: **`8`**
- **Total valid `.xlsx` archives scanned**: **`36`** (`11` HTML challenge stubs excluded)
- **Unretracted Excel anomaly prevalence**: **`2/8 (25.0%)`** — **`2/2` seed L1 re-verified, `0/6` new non-seed anomalies**

### Verified L1 Re-verifications (0% FP, `<f>=0` Verified in Raw OOXML)
1. **`10.1038/s41467-023-39744-3` (2023 *Nature Communications*, shared w/ R22 Lili Chen)**
   - Workbook: `41467_2023_39744_MOESM4_ESM.xlsx` (`total_<f>=0`, `comment_files=0`, `core.xml` `lastModifiedBy`: `菡子`, `modified`: `2023-03-11T01:53:47Z`)
   - Sheet `Fig. S10d` (`ALRS-21d-Absorbance at 562 nm (8 groups)`, `n=9`):
     - `PVDF-M` (R10) = **`0.9423 × CCM-M` (R9)**, `max_rel_err = 1.18e-16`
     - `PVDF` (R14) = **`0.9744 × PVDF-M` (R10)**, `max_rel_err = 2.28e-16`
     - `PVDF` (R14) = **`0.91817712 × CCM-M` (R9)**, `max_rel_err = 1.21e-16` (12 hardcoded decimal digits)
2. **`10.1038/s41467-024-54576-5` (2024 *Nature Communications*)**
   - Workbook: `41467_2024_54576_MOESM4_ESM.xlsx` (`total_<f>=0`, `comment_files=0`, `core.xml` `creator`: `大龙猫爱绿毛龟`, `lastModifiedBy`: `Junfeng Lu`, `modified`: `2024-10-31T07:27:00Z`)
   - `Fig.2a` `contact depth (nm)` (`n=12`, 5 decimal places) → `Supplementary Fig. 12a-b`:
     - `tip-200nm`: **`k = 0.85207349`**, `max_rel_err = 3.44e-8`
     - `tip-500nm`: **`k = 0.77054805`**, `max_rel_err = 4.40e-8`
     - `tip-1um`: **`k = 0.69739481`**, `max_rel_err = 3.68e-8`
   - Exact `1.0×` reuse of `contact depth (nm)` across `Fig.2a–d`, `Supp. Fig. 9b–d`, `Supp. Fig. 11a–b`, and `Supp. Fig. 12a–b`.
   - `Supplementary Fig. 12a-b` `hardness (GPa)` (`n=12`) exhibits exact decimal shifts and shared trailing digits across all 4 nanoindenter tips (e.g., R4: `3.81044` vs `3.49044`, `-0.32000`; R5: `3.9364` vs `3.3364`, `-0.6000`; R13: `3.92934` vs `3.47934`, `-0.45000`; R14: `3.97146` vs `3.39146`, `-0.58000`; R15: `3.82178` vs `3.56178`, `-0.26000`; R11: all four end in `...79`).

### Clean Controls (`6/8` Papers, `34/36` Workbooks)
- `10.1038/s41586-024-08067-8` (*Nature* 2024, 1 xlsx, `<f>=0`) — Clean
- `10.1038/s41467-025-68038-z` (*Nat Commun* 2026, 1 xlsx, `<f>=0`) — Clean
- `10.1038/s41467-025-56858-y` (*Nat Commun* 2025, 2 xlsx, `<f>=0`) — Clean (1 raw hit ruled out as benign `Time (min)` axis `[1.31, 7.77, 14.23, 20.79, 27.25, 33.71]` shared between `Fig. 6` and `Extended Data Fig. 8`)
- `10.1038/s41413-024-00325-9` (*Bone Research* 2024, 2 xlsx, `<f>=0`) — Clean
- `10.1038/s41467-022-32132-3` (*Nat Commun* 2022, 23 xlsx, `<f>=0`) — Clean
- `10.1038/s41467-022-34885-3` (*Nat Commun* 2022, 5 xlsx, `<f>=0`) — Clean
