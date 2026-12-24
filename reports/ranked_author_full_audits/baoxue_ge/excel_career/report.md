# Rank 78: Baoxue Ge (戈宝学) — Modality 1 Audit Report

**Institution**: School of Medicine / Shanghai Pulmonary Hospital, Tongji University (同济大学医学院附属上海市肺科医院); earlier SIBS CAS  
**ORCID**: `0000-0002-4086-8299` | **OpenAlex**: `A5067986549`  
**Scope**: Full-career disambiguation + Crossref/PubMed official notices + legal OA Source Data Excel OOXML forensics (0% FP enforced).

## 1. Exact Clean Denominators

| Metric | Count | Notes |
| --- | ---: | --- |
| Unified candidate records (ORCID + OpenAlex + PubMed + EuropePMC) | `206` | Deduplicated by DOI/PMID |
| Homonyms purged by strict forename check | `33` | e.g., `Bujun Ge`, `Beihai Ge`, `Beilei Ge`, `Baixue Ge`, `Bingchen Ge`, `Binghui Ge` |
| **Clean career ledger (excl. notice rows)** | **`94`** | `96` total rows incl. `2` linked notice records; span `2002–2026` |
| Exact match basis | `11` ORCID + `85` exact `Baoxue Ge`/`Bao-Xue Ge` | **`0`** ambiguous `B Ge` initials retained |
| Authorship roles (94 non-notice papers) | `33` last/corr · `24` co-corr · `12` co-corr cand · `2` first · `23` middle | `69/94` senior/corresponding-family |
| Crossref / PubMed official notices checked | `96` DOIs (`91` OK) / `96` PMIDs | **`0` Retractions · `0` EOCs · `5` Author Corrections/Errata** |
| Papers with legally harvested OA Source Data Excel | **`11`** | `25` Nature Portfolio DOIs + `43` non-Nature PMCIDs checked |
| Total Excel workbooks scanned | **`80`** | `79` `.xlsx` (raw OOXML) + `1` `.xls` (`xlrd`) |
| **Confirmed Excel L1 papers** | **`3 / 11 (27.27%)`** | **`3 / 94 (3.19%)` of career** — all raw OOXML `<f>=0` verified |

## 2. Official Notices (Zero Homonym Contamination)

- **Retractions**: **`0`** *(Note: `10.1155/2022/8100325` [Retracted Publication, *CMMD* 2022] was verified to belong to homonym **Bujun Ge**, NOT Baoxue Ge, and strictly excluded.)*
- **Expressions of Concern (EOC)**: **`0`**
- **Author Corrections / Published Errata (`5` papers)**:
  1. `10.1038/s41564-025-02140-2` (*Nature Microbiology* 2025, co-corr, ORCID) → Author Correction `10.1038/s41564-025-02232-z` (2026-01, PMID `41326739`): H&E histopathology image mix-up in ED Fig. 6e.
  2. `10.1016/j.celrep.2020.107974` (*Cell Reports* 2020) → Published Erratum `10.1016/j.celrep.2020.108058` (2020-08, PMID `32814055`).
  3. `10.1016/j.cellsig.2006.07.010` (*Cellular Signalling* 2007) → ErratumIn `Cell Signal. 2007 Nov;19(11):2414`.
  4. `10.1016/j.cellsig.2005.08.020` (*Cellular Signalling* 2006) → ErratumIn `Cell Signal. 2007 Nov;19(11):2413`.
  5. `10.1016/j.cellsig.2005.05.013` (*Cellular Signalling* 2006) → ErratumIn `Cell Signal. 2007 Nov;19(11):2415`.

## 3. Confirmed Excel L1 Findings (3/3 Raw OOXML `<f>=0` Verified)

1. **`10.1038/s41467-025-65012-7`** (*Nature Communications* 2025, `PMC12623739`, `PMID 41249793`, **co-corresponding**, ORCID) — `41467_2025_65012_MOESM3_ESM.xlsx` (`Proteins`, `<f>=0`, `comments=0`, `core.creator=wyt`, `core.lastModifiedBy=chang`):
   - **Global constant-multiplier proteomics synthesis across `1,236` proteins**:
     - `NC1 -> NC2`: `k = 1.13525000` (`99.92%` within `1e-3`).
     - `NC1 -> NC3`: `k = 1.28879256` (`= 1.13525^2`, `99.84%`).
     - `NC2 -> NC3`: `k = 1.13525000` (`99.84%`).
     - `TNF/5Z-7-1 -> 2`: `k = 0.80876703` (`100.00%`, `1,236/1,236`).
     - `TNF/5Z-7-1 -> 3`: `k = 0.77007190` (`100.00%`, `1,236/1,236`).
     - `TNF/5Z-7-2 -> 3`: `k = 0.95215540` (`100.00%`, `1,236/1,236`).
   - **`# Peptides` (col E)**: `1,231 / 1,236` non-integer values (multiples of `0.83125`, e.g., `4.9875 = 6*0.83125`, `5.81875 = 7*0.83125`, `12.49375`).
   - **`calc. pI` (col J)**: Row 6 `Q9BVS4` (`RIOK2`, the study's central bait protein) lists **`calc. pI = 17.18`** (chemically impossible; protein pI <= 14.0).

2. **`10.1038/s41564-024-01701-1`** (*Nature Microbiology* 2024, `PMC11222154`, `PMID 38806671`, **co-corresponding**, ORCID) — `41564_2024_1701_MOESM10_ESM.xlsx` (`Source Data for ED_Fig.1o`, `<f>=0`, `comments=0`, `core.lastModifiedBy=hua yang`):
   - **Three exact 10-metabolite replicate column duplications (30/30 values identical at 6 dp)**:
     - `F4:F13 == G4:G13` (`Rv0884c_cKDTet` group; e.g., Serine `2.678338`, Lactic acid `1.901576`, L-Alanine `2.631463`).
     - `K4:K13 == M4:M13` (`Rv0884c_cKDTet +ATc` group; e.g., Serine `0.184747`, Lactic acid `1.041299`, L-Alanine `3.075489`).
     - `L4:L13 == N4:N13` (`Rv0884c_cKDTet +ATc` group, stray `N3='+a'` header; e.g., Serine `-0.28106`, Lactic acid `2.441228`, L-Alanine `2.825986`).

3. **`10.1038/s42255-022-00547-3`** (*Nature Metabolism* 2022, `PMID 35288721`, **co-corresponding candidate**, ORCID; multi-PI with Xinchun Chen, Zheng W Chen, Gucheng Zeng) — `42255_2022_547_MOESM17_ESM.xlsx` (`Extended Data Fig.6`, `<f>=0`):
   - **Integer-shift offset tail lock (6–8 decimal digits preserved)** between `ED Fig.6c` (`Medium`, `B..H`) and `ED Fig.6e` (`M.tb lysates+BHI`, `X..AC`):
     - `IL-2` (`R3`): `B3=19.029002 -> X3=19.029002 (+0)`, `C3=18.027943 -> Y3=19.027943 (+1)`, `D3=17.028296 -> Z3=18.028296 (+1)`, `E3=15.028649 -> AA3=20.028649 (+5)`, `G3=18.029355 -> AC3=18.029355 (+0)`.
     - `IL-4` (`R4`): `B4=15.186624 -> X4=16.186624 (+1)`, `C4=14.187025 -> Y4=14.187025 (+0)`, `D4=12.185822 -> Z4=15.185822 (+3)`, `E4=14.185421 -> AA4=14.185421 (+0)`.
     - `IL-10` (`R8`): `B8=12.59978619 -> X8=10.59978619 (-2)`, `C8=9.56986875 -> Y8=9.56986875 (+0)`, `D8=7.56823264 -> Z8=10.56823264 (+3)`, `E8=9.56666331 -> AA8=9.56666331 (+0)`, `H8=20.59471091 -> AC8=9.59471091 (-11)`.

## 4. Benign / FP Traps Explicitly Ruled Out (`0%` FP)

- `10.1038/s41467-025-65012-7` `MOESM4_ESM.xlsx`: `70,720` live `-LOG10(C*)` shared formulas — **BENIGN**.
- `10.1038/s41564-024-01701-1` `MOESM8_ESM.xlsx`: Seahorse XFe `Time (minutes)` axis shared between ECAR (`Fig.5k`) and OCR (`Fig.5l`) — **BENIGN**.
- `10.1038/s41564-025-02140-2` `MOESM10_ESM.xlsx`: `20–38 / 80,136` CRISPR-screen rows with 1-dp coincidence — **BENIGN** (separate image Author Correction noted above).
- `10.1038/s42255-022-00547-3` `MOESM14_ESM.xlsx` & `MOESM4_ESM.xlsx`: same patient cohort X-axis (`B. vulgatus` / `AKK` abundance) plotted against 3 cytokines — **BENIGN**.
