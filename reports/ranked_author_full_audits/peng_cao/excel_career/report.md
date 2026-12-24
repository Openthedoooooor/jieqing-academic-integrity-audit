# R46 — Peng Cao (曹鹏, USTC) Full-Career Disambiguation, Official Notices & Source Data Excel OOXML Audit

## 1. Author Identity & Extreme Homonym Exclusion
- **Canonical Name**: Peng Cao (曹鹏)
- **ORCID**: `0009-0001-6712-429X`
- **OpenAlex ID**: `A5101569577`
- **Institution**: University of Science and Technology of China (USTC, Hefei) — First Affiliated Hospital of USTC / Division of Life Sciences and Medicine
- **Raw Candidates Merged**: 225 (ORCID API + OpenAlex + PubMed + EuropePMC)
- **Verified USTC Neurobiology Career Corpus**: **21 primary/review papers** (2019-2026; **20/21 exact ORCID matches** + 1 USTC/Zhi Zhang affiliation-anchored 2026 paper `10.1038/s41401-026-01907-5`)
- **Purged Non-Target / Homonym Candidates**: **204**
  - `PURGED_NO_PENG_CAO_AUTHOR`: 133
  - `PURGED_HOMONYM_OTHER`: 42
  - `PURGED_HOMONYM_NJUCM_TCM`: **21** (Global PubMed NJUCM/TCM homonym context: 237 papers — **excluded**)
  - `PURGED_HOMONYM_NIBS_BEIJING`: **6** (Global PubMed NIBS Beijing homonym context: 46 papers — **excluded**, including master ledger NIBS paper `10.1038/s41467-025-60529-3`)
  - `PURGED_HOMONYM_USTC_NUCLEAR_PHYSICS`: **2** (`10.1063/1.5006346`, `10.1063/1.5054162` — same university USTC, different department/field — **excluded**)

## 2. Zhi Zhang Overlap & Authorship Role Stratification
- **Shared with Zhi Zhang (张智, USTC)**: **20/21** papers
- **Independent of Zhi Zhang**: **1/21** paper (`10.1007/s11481-022-10054-7`, PMC9734469, *J Neuroimmune Pharmacol* 2023, middle author 4/8; only contains `MOESM1_ESM.docx`, no Excel Source Data)
- **Authorship Role Breakdown (n=21)**:
  - `corresponding_last`: 2 (`10.1038/s41467-025-58851-x`, `10.1038/s41467-025-67765-7`)
  - `co_corresponding`: 1 (`10.1038/s41467-024-44704-6`)
  - `first`: 3 (`10.1016/j.neuron.2021.06.012`, `10.1016/j.celrep.2023.112290`, `10.1126/sciadv.adq3874`)
  - `last_only`: 2 (`10.1016/j.celrep.2026.117426`, `10.1016/j.neubiorev.2026.106572`)
  - `middle`: 13

## 3. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **Retractions**: 0
- **Expressions of Concern**: 0
- **Corrigenda / Errata**: 0

## 4. Legal OA Source Data Excel OOXML Audit (All 6 Workbooks, `<f>=0` Formulas)
- **OA papers with PMCID**: 10/21
- **OA papers with legal Excel Source Data**: **3/21** (all 3 are *Nature Communications* seeds shared with Zhi Zhang; **6 `.xlsx` workbooks**, **0 `<f>` formulas total**)
- **New non-seed OA Excel papers discovered**: **0** (`10.1126/sciadv.adq3874` only hosts `movies_s1_to_s5.zip`; `10.1007/s11481-022-10054-7` only hosts `MOESM1_ESM.docx`)
- **Clean Denominators (Stratified by Zhi Zhang Overlap)**:
  - **Shared with Zhi Zhang**: **3 audited** -> **2 confirmed L1 raw OOXML** (`10.1038/s41467-024-44704-6`, `10.1038/s41467-025-67765-7`), **1 L2 qualified shared-cohort Excel / L1 statcheck in master ledger** (`10.1038/s41467-025-58851-x`), **0 clean controls**
  - **Independent of Zhi Zhang**: **0/0** (no independent OA Excel exists)

### Cell-Level Proof of Confirmed L1s (Raw OOXML, `<f>=0`)
1. **`10.1038/s41467-024-44704-6`** (*Nat Commun* 2024, `41467_2024_44704_MOESM8_ESM.xlsx`, 18 sheets, `<f>=0`, `shared_with_Zhi_Zhang=True`, co-corr):
   - **Cross-condition reuse #1 (`P < 1e-18`)**: `Supplementary Figure 15d` (`Control + mCherry`, unstressed) `E12:E17` (`39.9968, 26.73602, 52.0987, 46.5933, 29.7026, 41.1315`) shares **6/7 verbatim 4–5 decimal floats** with `Figure 5i` (`ARS-2h + mCherry`, stressed) `F49:F52, F54:F55` — and `F49:F53` (`39.9968, 26.73602, 52.0987, 46.5933, 13.8439`) also matches `Figure 1e right` (`Control`, 12 h) `C24:F24, H24`.
   - **Cross-condition reuse #2**: `Figure 2` (`ARS+ACSF`, 0.5 h) `C23:F23, I23:K23` (`16.5995, 6.15187, 5.68341, 10.7991, 24.9211, 2.88012, 4.31966`) spliced verbatim (7/7) into `Figure 5h` (`ARS-2h + mCherry`) `F39:F45`.
   - **Cross-condition/timepoint reuse #3**: `Figure 2` (`ARS+mino`, 0.5 h `U23:X23` & 12 h `W24:AB24`) spliced verbatim into `Figure 4` (`ARS-2h + vehicle`, 0.5 h) `C43:L43`.
   - **Constant-ratio scaling**: `Figure 3h` row 22 (`ARS-2h`, 0.5 h) `CE22:DB22` divided by row 23 (`Control`, 12 h) `AE23:BB23` (52-col offset) yields **24/24 consecutive 6-decimal floats scaled by exact ratio `1.017500`** (`min=1.0174972, max=1.0174986`).
2. **`10.1038/s41467-025-67765-7`** (*Nat Commun* 2025, `41467_2025_67765_MOESM8_ESM.xlsx`, 19 sheets, `<f>=0`, `shared_with_Zhi_Zhang=True`, corr-last):
   - **Replicate column duplication (`P < 1e-12`)**: Sheet `Fig1`, `Figure 1b` `Control (Saline)` group: Mouse 9 (`K`) vs Mouse 10 (`L`) have **distinct baselines** (`K3=171.52` vs `L3=182.85`), then **5/5 bit-for-bit identical post-treatment timepoints**: `K4:K8 == L4:L8` (`46.51, 20.69, 66.37, 77.33, 63.235`). All other 8 mice (`C:J`) are distinct.
3. **`10.1038/s41467-025-58851-x`** (*Nat Commun* 2025, `41467_2025_58851_MOESM4_ESM.xlsx`, 26 sheets, `<f>=0`, `shared_with_Zhi_Zhang=True`, corr-last):
   - **Excel OOXML (L2 qualified shared-cohort review)**: `Figure 6l` (`mCherry`) `C27:G34` matches `Supplementary Figure 9` (`mCherry`) `C13:G20`, and `Figure 2` `C6:BI6` matches `Supplementary Figure 7` `C8:BH8` (same-condition labels across main & supp; downgraded from Excel L1 for fairness).
   - **Master Ledger L1 (statcheck)**: Gross significance decision error in `Fig 1i` (exact `P=0.1129` vs published `p=0.0288`) and impossible `F(1,10)=10.10` (`n=5+5 -> df2=8, P=0.0575`).
