# Full-Career Integrity & Source Data Excel OOXML Audit — R38 Ji Li (李吉)

## 1. Author Identity & Disambiguation
- **Canonical Author**: Ji Li (李吉)
- **ORCID**: `0000-0003-0931-5562` (note: OpenAlex splits ORCID across `A5089118003`, `A5123525269`, `A5135073679`, with `A5089118003` heavily polluted by homonyms)
- **Affiliation Anchor**: Department of Dermatology / Hunan Key Laboratory of Aging Biology / National Clinical Research Center for Geriatric Disorders, Xiangya Hospital, Central South University (Changsha)
- **Total Candidates Screened**: 1,293 (OpenAlex + PubMed + EuropePMC)
- **Strictly Kept Career Papers**: **248** (2004–2026)
  - `corresponding_last`: **104**
  - `co_corresponding`: **25**
  - `first`: **6**
  - `middle`: **113**
- **Purged Homonyms / Non-Matching**: **1,038**
  - `no_ji_li_author`: 768
  - `purged_openalex_polluted_homonym`: 225 (e.g., Mitsubishi Kasei glycosphingolipids, Amgen bone Wnt, USC Keck `10.1038/jid.2012.206`, Peking Union pathology)
  - `homonym_non_xiangya_purged`: 44
  - `xiangya_non_derm_ambiguous_purged`: 1
- **Master Ledger Seeds Retained**: **3/3** (`10.1002/ctm2.1660`, `10.1038/s41467-024-50970-1`, `10.1038/s41467-026-70153-4`)

## 2. Official Notices Sweep (Strict Career Only)
- **9** strict notice records (1 Retraction + 7 ErratumIn/Correction links across **7 unique papers**):
  - **RETRACTION (`corresponding_last`)**: `10.1155/2022/3514984` (PMID `36276288`, *Journal of Oncology* 2022, verified Xiangya Hospital Dept of Dermatology & Hunan Key Lab of Aging Biology)
  - **Errata / Corrections**:
    - `10.1038/cddis.2017.75` (PMID `28277545`, *Cell Death & Disease* 2017, `corresponding_last`) — **2 separate Corrections** (2019 `10.1038/s41419-019-2097-9` & 2025 `10.1038/s41419-025-08184-w`)
    - `10.2196/23415` (PMID `33720027`, *JMIR Med Inform* 2021, `corresponding_last`) — Correction `10.2196/57654` (2024)
    - `10.1002/mco2.70205` (PMID `40636284`, *MedComm* 2025, `corresponding_last`) — ErratumIn
    - `10.1111/1346-8138.17798` (*J Dermatol* 2025, `corresponding_last`) — ErratumIn
    - `10.1039/d4fo03083d` (PMID `39143863`, *Food & Function* 2024, `middle`/co-corr) — Correction `10.1039/d5fo90087e` (2025)
    - `10.1080/09546634.2026.2771734` (*J Dermatolog Treat* 2026, `middle`) — ErratumIn

## 3. Full-Career Legal OA Source Data Excel OOXML Audit
- **Total Papers with Legal OA Source Data `.xlsx`**: **7** (58 `.xlsx` files, 337 sheets, 591,149 numeric cells parsed via raw OOXML)
  - **Confirmed L1**: **3** (2 seeds + **1 NEW discovery!**) — ALL 3 `corresponding_last` in *Nature Communications*!
  - **Qualified L2**: **1** (`corresponding_last`)
  - **Audited Clean**: **3** (1 `corresponding_last`, 2 `middle`)
- **Split by Authorship Role**:
  - `corresponding_last`: **5** with Source Data -> **3 L1** (60.0%; **100% of 2024–2026 *Nat Commun*!**), **1 L2**, **1 Clean**
  - `middle`: **2** with Source Data -> **0 L1**, **0 L2**, **2 Clean**

### 3.1 NEW L1 Discovery: `10.1038/s41467-024-52946-7` (*Nature Communications* 2024, `corresponding_last`)
- **File**: `41467_2024_52946_MOESM16_ESM.xlsx` (`xl/worksheets/sheet11.xml`, sheet **`Figure S7`**, `<f>=0`, `lastModifiedBy='邓智利'`)
- **Signature**: Hardcoded `n=2 -> n=3` exact arithmetic mean padding (`IFNγ` Rep3 == `(Rep1 + Rep2) / 2` to 7 decimal places across **5/5 consecutive genes**, `P < 1e-28`) — **identical lab MO** to both *Nat Commun* seeds!
  - `CLDN1`: `B19=0.7566515`, `B20=0.8062416` -> mean `0.78144655` -> **`B21=0.7814466`** (`diff=+5.00e-08`, `<f>=0`)
  - `CLDN4`: `B24=0.858741`, `B25=0.77657` -> mean `0.81765550` -> **`B26=0.8176555`** (`diff=0.00e+00`, `<f>=0`)
  - `CLDN23`: `B29=0.6524295`, `B30=0.803472` -> mean `0.72795075` -> **`B31=0.7279507`** (`diff=-5.00e-08`, `<f>=0`)
  - `TJP1`: `B34=0.7451795`, `B35=0.7164693` -> mean `0.73082440` -> **`B36=0.7308244`** (`diff=+1.11e-16`, `<f>=0`)
  - `TJP2`: `B39=0.6630631`, `B40=0.7250932` -> mean `0.69407815` -> **`B41=0.6940782`** (`diff=+5.00e-08`, `<f>=0`)
- Note: `Control` Rep3 values for `CLDN4`, `CLDN23`, `TJP1`, and `TJP2` are also hardcoded `1`.

### 3.2 Reproduced Seed L1s
1. **`10.1038/s41467-024-50970-1`** (PMID `39179539`, *Nat Commun* 2024, `corresponding_last`, `MOESM6_ESM.xlsx`, `lastModifiedBy='yiya zhang'`, `<f>=0`):
   - `fig S1d`: 16/16 exact copy between two different genes (`B13:I13 == B18:I18` PBS; `B14:I14 == B19:I19` LL37).
   - `fig S7`: 16/16 hardcoded exact `(Rep1+Rep2)/2` midpoints across 8 neuropeptide genes.
2. **`10.1038/s41467-026-70153-4`** (PMID `41748637`, *Nat Commun* 2026, `corresponding_last`, `MOESM24_ESM.xlsx`, `lastModifiedBy='邓智利'`, `<f>=0`):
   - `Fig.S15b` & `Fig.S15c`: 21/69 consecutive hair follicles (`AB:AO` 14 consecutive + `BG:BM` 7 consecutive) have `D4 == (D2+D6)/2` with 9 impossible 4-decimal `.xxx5` half-thousandths (`AB=1.2495`, `AF=1.3415`, `AH=1.1805`, `AK=1.1125`, `AL=1.4355`, `AO=1.1145`, `BI=0.7835`, `BK=0.7545`, `BL=0.8415`).

### 3.3 Qualified L2 / Benign FP Exclusions
- **`10.1038/s41467-023-39761-2`** (*Nat Commun* 2023, `corresponding_last`, `MOESM10_ESM.xlsx`, `lastModifiedBy='Dzl'`, `<f>=0`): `QUALIFIED_L2` — `Figure 4d` (`A22:A84 == E22:E84 == I22:I84`) is a benign shared `Vector` baseline control across 3 genes; `Figure 4a/b` and `Figure S3` reuse identical normalized `Vector` 4-tuples (mean = 1.0); `MOESM5` midpoints are benign `k/N` quantization.
- **`10.1038/s41586-023-06172-8`** (*Nature* 2023, `middle`, `lastModifiedBy='Maksim Plikus'`): `AUDITED_CLEAN` — raw GO `%` and scRNA-seq `%` hits are benign `k/N` quantization and 2-decimal rounding.
- **`10.1038/s42003-021-02906-4`** (*Commun Biol* 2021, `middle`): `AUDITED_CLEAN` — zero hits.
- **`10.1186/s12920-024-02008-0`** (*BMC Med Genomics* 2024, `corresponding_last`): `AUDITED_CLEAN` — zero hits.
