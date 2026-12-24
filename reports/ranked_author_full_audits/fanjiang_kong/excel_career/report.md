# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Fanjiang Kong (孔凡江)

- **Subject**: Fanjiang Kong (孔凡江), School of Life Sciences, Guangzhou University / Northeast Institute of Geography and Agroecology, Chinese Academy of Sciences (CAS)
- **Identifiers**: ORCID `0000-0001-7138-1478`; OpenAlex `A5081419044` (plus unmerged alias `A5001697426` and 1-work alias `A5163816630`)
- **Seed Count (from ranking CSV, overall rank 26)**: **4** confirmed L1 (all 4 *Nature Communications* Source Data Excel, 2021–2024; `l=0` last-author count)
- **Audit Scope**: Full-career zero-homonym disambiguation + 100% official notice census (PubMed + Crossref) + legal OA Source Data Excel raw OOXML forensics (`xl/worksheets/*.xml`)

---

## 1. Full-Career Disambiguation (Zero-Homonym Protocol)

| Metric | Count | Notes |
|---|---:|---|
| Raw unified candidates | **435** | ORCID (`135` DOIs) + OpenAlex `A5081419044` (`209`) + aliases `A5001697426`/`A5163816630` (`+8`) + PubMed (`387` XML records) |
| Homonyms / non-matches purged | **211** | `141` initial-only unverified (`F. Kong`) + `70` bad-affiliation homonyms (e.g., medical/clinical/Shandong Agricultural Univ `Kong Fan`) |
| **True career corpus (total records)** | **224** | **2003–2026** |
| Primary / review articles | **221** | Excludes 3 standalone published correction/erratum notice records |
| Standalone notice records | **3** | `10.1007/s42994-024-00161-9`, `10.1016/j.cj.2024.01.003`, `10.1016/j.ncrops.2025.100070` |

**Author Role Breakdown (Primary/Review, `n = 221`):**
- `middle`: **101**
- `corr_nonlast`: **60** (from OpenAlex `is_corresponding=true` without publisher HTML co-corr split)
- `last_and_corr`: **31**
- `co_corr_nonlast`: **8** (verified directly from Nature Portfolio publisher HTML)
- `first`: **6**
- `unknown`: **6**
- `first_and_corr`: **5**
- `last_and_co_corr`: **2** (`10.1038/ng.3819`, `10.1038/s41588-020-0604-7`, verified from Nature HTML)
- `last_only`: **2**

> **Fair-Attribution Finding on Seed Authorship:** On **all 4** confirmed seed L1 *Nature Communications* papers (2021–2024), Fanjiang Kong is **non-last co-corresponding author** (`20/21`, `16/17`, `29/31`, `14/15`), sharing correspondence with 2–4 co-corresponding authors per paper (including Baohui Liu, Sijia Lu, Zhixi Tian, Li-juan Qiu, Bin Liu, and James L. Weller).

---

## 2. Official Notice Census (PubMed + Crossref, 100% Career Coverage)

- **Retractions**: **0 / 221**
- **Expressions of Concern (EOC)**: **0 / 221**
- **Corrected / Erratum Primary Papers**: **3 / 221**
  1. `10.1007/s42994-022-00074-5` (2022 *aBIOTECH*, PMID `36312442`) → Erratum `10.1007/s42994-024-00161-9` (PMID `38974860`, PubMed `ErratumIn`/`ErratumFor`)
  2. `10.1016/j.cj.2023.08.001` (2023 *The Crop Journal*) → Erratum `10.1016/j.cj.2024.01.003` (Crossref `updated-by`)
  3. `10.1016/j.ncrops.2023.07.001` (2023 *New Crops*) → Erratum `10.1016/j.ncrops.2025.100070` (Crossref `updated-by`)

*(See [official_notices.csv](official_notices.csv) for all 6 raw linkage rows.)*

---

## 3. Legal OA Source Data Excel Forensics (23 Papers Harvested, 92 Workbooks Parsed)

**74** OA/publisher candidates were screened across Nature Portfolio, BMC, Genome Biology, PLoS, and Springer journals; **23** papers yielded **92** downloadable Excel Source Data workbooks, all parsed directly from raw `xl/worksheets/*.xml`.

### A. Confirmed L1 Raw OOXML Findings (4/4 Seed Papers Re-Verified; 0 New L1s Discovered)

| DOI | Year | Journal | Pos / N | Role & Co-Corresponding Authors | WB / `<f>` | Status | Exact Raw OOXML Coordinates & Verbatim Evidence |
|---|---|---|---|---|---|---|---|
| `10.1038/s41467-021-25800-3` | 2021 | *Nat Commun* | 20/21 | **CO-CORR (non-last)** (`James L. Weller, Sijia Lu, Fanjiang Kong, Baohui Liu`) | `MOESM8_ESM.xlsx` (`wb_<f>=16`) | **SEED L1 RE-VERIFIED** | `Fig 1f` (`sheet3.xml`, `f=0`): 4-dp fractional tail-lock editing across samples (`C4=45.2648`, `D4=56.1848`, `C6=46.2648`, `C10=48.2648`, `D10=58.1848`; `D6=58.6814`, `D9=62.6414`, `D12=60.7514`, `D13=61.1314`). `Fig 2e` (`sheet9.xml`, `f=16`): 87 tail-lock clusters in workbook (`C5=45.2648`, `D5=54.1848`, `E5=48.7976`, `J7=90.7676`, `M10=52.8776`). *(Separately noted: `Fig 3f!D6:O6==D12:O12` and `SFig 20a!C5:H5==C11:H11` show 0h==24h, which may reflect standard diurnal re-plotting and is not treated as a standalone primary L1.)* |
| `10.1038/s41467-022-34153-4` | 2022 | *Nat Commun* | 16/17 | **CO-CORR (non-last)** (`Fanjiang Kong, Zhixi Tian`) | `MOESM7_ESM.xlsx` (`wb_<f>=0`) | **SEED L1 RE-VERIFIED** | `Fig 2g` (`sheet8.xml`, `f=0`, flowering time): `Dt2OE1 B3:B11 == Dt2OE2 C3:C11` (9 plants `[28,29,27,30,28,28,28,28,28]`); `Dt2CR1 D3:D11 == Dt2CR2 E4:E12` (9 plants shifted by 1 row `[39,41,40,40,41,40,39,38,42]`). `SFig 5c` (`sheet14.xml`, `f=0`, maturity days, 5/5 genotypes): `Dt2CR1 D3:D15 == Dt2CR2 E3:E15` (13 plants `[118,119,118,118,120,117,117,118,119,120,118,117,116]`); `DN50 A24:A33==A3:A12` (10-plant self-copy); `Dt2OE1 B3:B11==B12:B20` (9-plant); `Dt2OE2 C3:C11==C12:C20` (9-plant); `Dt2CR1 D9:D15==D16:D22` (7-plant); `Dt2CR2 E7:E14==E16:E23` (8-plant). |
| `10.1038/s41467-023-42608-5` | 2023 | *Nat Commun* | 29/31 | **CO-CORR (non-last)** (`Fanjiang Kong, Li-juan Qiu, Bin Liu`) | `MOESM13_ESM.xlsx` (`wb_<f>=86`) | **SEED L1 RE-VERIFIED** | `SFig. 17c` (`sheet32.xml`, `f=0`, β-gal Miller units): `BD+AD-GmCOP1b (D3:D5)` copies `AD-GmCOP1b+BD (C3:C5)` 3/3 reps with 6–8 digit exact tails after 1–2 digit lead edits (`0.655457395→0.555457395 [-0.10]`, `0.441721288→0.481721288 [+0.04]`, `0.48446851→0.51446851 [+0.03]`); `AD+BD (B3:B5)` is an exact arithmetic progression (`0.800256082, 0.816261204, 0.832266325`, step `1/62.48`). `SFig. 33g` (`sheet70.xml`, `f=0`, *Pods per plant*) `==` `SFig. 33h` (`sheet71.xml`, `f=0`, *Grain yield per plant*): **75/75** identical cells (3-dp weights such as `3.604, 16.152, 23.855, 10.001` as pod counts). `SFig. 33h` vs `Fig. 5e!N4:P23` (`sheet10.xml`, `f=0`): 49/60 identical, 11 cells slightly altered (`16.152↔16.012`, `13↔13.123`, `5.032↔5.123`, `15.064↔15.014`, `3↔3.123`, `2↔2.147`, `14↔14.013`, `10.001↔10.000`, `4.016↔4.173`, `6.012↔6.103`, `8.9↔8.902`). *(Benign note: `Fig. 4h` constant ratios are explicit `Normalized` ratios of `STF1/2/HSP70`.)* |
| `10.1038/s41467-024-50623-3` | 2024 | *Nat Commun* | 14/15 | **CO-CORR (non-last)** (`Baohui Liu, Fanjiang Kong, Sijia Lu`) | `MOESM10_ESM.xlsx` (`wb_<f>=2`) | **SEED L1 RE-VERIFIED** | `Fig 2e` (`sheet10.xml`, `f=0`) `B3:I12` `==` `SFig 8e` (`sheet35.xml`, `f=0`) `B3:I12` `==` `SFig 8f` (`sheet36.xml`, `f=0`, *promoter of E1Lb*) `B3:I10`: **80/80** identical ChIP-qPCR IP+Input Ct values copied across distinct promoters (`P4` renamed `P4(N)` in `SFig 8e`). Intra-sheet `SFig 8f`: `P5(N)-Wm82` & `P5(N)-E1Lb-3xFLAG` (`B11:I12`) `==` negative control `ELF1B-Wm82` & `ELF1B-E1Lb-3xFLAG` (`B13:I14`), **16/16** verbatim cells (`29.59, 28.4, 28.17, 28.59, 18.74, 19.04, 18.93, 19.02` / `30.92, 30.21, 31.25, 30.21, 21.52, 21.65, 21.92, 22.03`); `ELF1B` rows are also reused verbatim in `SFig 8g` (`sheet37.xml`, `B13:I14`). |

### B. Verified Clean Controls (19/23 Harvested Papers: 5 Senior/Co-Corr + 14 Middle)

**Co-Corresponding / Senior Clean Controls (`5/9 = 55.6%`):**
- `10.1038/ng.3819` (2017 *Nat Genet*, `21/21` last+co-corr, 12 WBs) — **CLEAN_CONTROL_VERIFIED**
- `10.1038/s41467-023-41824-3` (2023 *Nat Commun*, `15/16` co-corr, 3 WBs) — **CLEAN_CONTROL_VERIFIED** (discrete `20%` = `k/5` germination counts)
- `10.1038/s41467-023-42991-z` (2023 *Nat Commun*, `17/18` co-corr, 1 WB) — **CLEAN_CONTROL_VERIFIED** (`Fig 5e` multiples of `1/21` g; `Fig 1d` multiples of `1/13..1/18`)
- `10.1038/s41477-024-01696-x` (2024 *Nat Plants*, `16/18` co-corr, 2 WBs) — **CLEAN_CONTROL_VERIFIED**
- `10.1038/s41467-026-79322-x` (2026 *Nat Commun*, `30/31` co-corr, 5 WBs) — **CLEAN_CONTROL_VERIFIED** (panel indices `1..16`; rational fractions `k/18..k/33`)

**Middle-Author Clean Controls (`14/14 = 100.0%`):**
- `10.1038/s41467-023-40392-w` (2023 *Nat Commun*, 1 WB) — **CLEAN_CONTROL_VERIFIED** (`Fig 4b` spectrophotometric quantization step `1/138.4 = 0.0072254335`)
- `10.1038/s41467-025-63582-0` (2025 *Nat Commun*, 5 WBs) — **CLEAN_CONTROL_VERIFIED**
- `10.1038/s41477-023-01350-y` (2023 *Nat Plants*, 15 WBs) — **CLEAN_CONTROL_VERIFIED** (IEEE-754 3-dp rounding noise + 1 isolated 5-digit tail match in 168 cells)
- `10.1038/s41588-018-0229-2` (2018 *Nat Genet*, 4 WBs) — **CLEAN_CONTROL_VERIFIED**
- `10.1186/s13059-017-1289-9` (2017 *Genome Biol*, 10 WBs), `10.1186/s12870-021-03301-1` (2021 *BMC Plant Biol*, 1 WB), `10.1186/s12870-025-06312-4` (2025 *BMC Plant Biol*, 1 WB) — **CLEAN_CONTROL_VERIFIED**
- 7 *Molecular Breeding* papers (`10.1007/s11032-*`, 2021–2024, 9 WBs) — **CLEAN_CONTROL_VERIFIED** (genomic SNP/marker coordinate repeats only)

---

## 4. Clean Control Rates & Fair Attribution Summary

- **Senior / Co-Corresponding OA Excel Papers (`n = 9`)**: **4/9 (44.4%)** confirmed L1 raw OOXML (all 4 are non-last co-corresponding seed papers); **5/9 (55.6%)** verified clean controls.
- **Middle-Author OA Excel Papers (`n = 14`)**: **0/14 (0.0%)** L1; **14/14 (100.0%)** verified clean controls.
- **Overall Harvested OA Excel Papers (`n = 23`, 92 workbooks)**: **4/23 (17.4%)** confirmed L1; **19/23 (82.6%)** verified clean controls.
- **Official Notice Census (`n = 221` primary)**: **0 retractions**, **0 EOC**, **3 corrections/errata** (`aBIOTECH`, *The Crop Journal*, *New Crops*).

## Deliverables
- [career_ledger.csv](career_ledger.csv)
- [official_notices.csv](official_notices.csv)
- [excel_verdicts.json](excel_verdicts.json)
- [summary.json](summary.json)
- [report.md](report.md)
