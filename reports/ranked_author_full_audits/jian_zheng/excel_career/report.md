# Full-Career Disambiguation, Official Notices & Source Data Excel OOXML Audit — Jian Zheng (郑健)

- **Batch / Rank:** Batch 9 #5 — R45
- **ORCID:** `0000-0001-9831-7038`
- **OpenAlex Primary ID:** `A5036905517` *(note: OpenAlex API returned HTTP 429 during this run; complete career reconstructed via ORCID API + EuropePMC + PubMed `efetch` XML)*
- **Affiliations:** State Key Laboratory of Oncology in South China, Sun Yat-sen University Cancer Center (SYSUCC, Guangzhou); earlier CHCAMS Beijing (Dongxin Lin lab)
- **Audit Scope:** Full-career disambiguation, PubMed + Crossref official notices sweep, and legal OA Source Data Excel raw OOXML (`xl/worksheets/sheet*.xml`) audit with strict 0%-false-positive verification

---

## 1. Career Disambiguation & Fair Attribution Stratification

- **True disambiguated peer-reviewed articles:** **88** (2010-2026)
- **ORCID supplementary/figshare datasets separated:** **38**
- **Homonyms purged:** **125**
- **Master Ledger Seed DOIs retained:** **3/3** (`10.1038/s41467-019-09712-x`, `10.1038/s41467-021-23904-4`, `10.1038/s41588-022-01173-1`)
- **Stratification by Dongxin Lin (Rank #24) Overlap:**
  - `shared_with_Dongxin_Lin`: **42** *(closely aligns with Dongxin Lin's ledger count of 41 co-authored works)*
  - `independent_of_Dongxin_Lin`: **46**
- **Stratification by Authorship Role:**
  - `corresponding_last`: **12**
  - `co_corresponding`: **7**
  - `first`: **8**
  - `last_non_corr`: **3**
  - `middle`: **56**
  - `unknown`: **2**

---

## 2. Full-Career Official Notices Sweep (PubMed + Crossref)

- **Coverage:** **87/87** PMIDs resolved via PubMed `efetch`; **82/88** DOIs resolved via Crossref API.
- **Retractions:** **0**
- **Expressions of Concern (EOC):** **0**
- **Corrected Articles:** **6** (**13** total notice rows)

---

## 3. Legal OA Source Data Excel Raw OOXML Audit

- **Discovery:** **77** candidate scans (**16/16** Nature Portfolio `10.1038/` papers fetched directly via `nature.com`); **21** papers had discoverable Excel/ESM links (**9** with labeled Source Data workbooks).
- **Audited:** **84/96** workbooks parsed directly from raw `xl/worksheets/sheet*.xml` across **13** unique Nature Portfolio papers (*1 oversized workbook skipped: `10.1038/s41467-023-41861-y` `MOESM8` > 40 MB; 10 non-Nature EuropePMC links returned HTTP 404*).
- **New confirmed Excel L1 anomalies:** **0** (both shared and independent strata)
- **Clean papers:** **10/13**

### Stratified Clean Denominators

| Stratum | Audited Papers | Seed L1 (Shared) | New L1 | Clean |
| :--- | :---: | :---: | :---: | :---: |
| `shared_with_Dongxin_Lin` | 9 | 3 | 0 | 6 |
| `independent_of_Dongxin_Lin` | 4 | 0 | 0 | 4 |
| Role: `corresponding_or_last` | 7 | 3 | 0 | 4 |
| Role: `first` | 1 | 0 | 0 | 1 |
| Role: `middle` | 5 | 0 | 0 | 5 |

### A. Seed Excel L1s — 3/3 Verbatim Re-Verified (ALL `shared_with_Dongxin_Lin`, 0 Formulas)

| Seed DOI | Year / Journal | Role & Overlap | Workbook | Verbatim Raw XML Proof |
| :--- | :--- | :--- | :--- | :--- |
| `10.1038/s41467-019-09712-x` | 2019 *Nat Commun* | `co_corresponding`; `shared_with_Dongxin_Lin` | `41467_2019_9712_MOESM9_ESM.xlsx` (`sheet6.xml`, `has_formula=False`) | Exact 4-dp integer-shifted tails: `D6=1.8568`, `G11=4.8567999999999998`, `D37=0.85680000000000001`; `H7/F27/G38=3.4889000000000001`; `J9/H29/H40=2.2458`; `E17=2.6314000000000002`, `L28/L39=1.6314`. |
| `10.1038/s41467-021-23904-4` | 2021 *Nat Commun* | `corresponding_last`; `shared_with_Dongxin_Lin` | `41467_2021_23904_MOESM7_ESM.xlsx` (`creator=X-Ice man`, `formulas=0`) | Exact keyboard-sequence constant offsets: `Fig 2!K73=11.512409999999999 -> Fig S10!P22=14.635820000000001` (`+3.12341`), `L73=18.984310000000001 -> Q22=14.749750000000001` (`-4.23456`), `M73=19.568519999999999 -> R22=16.333960000000001` (`-3.23456`); `Fig S9!Q34=212.434 -> Fig S10!T6=227.77959999999999` (`+15.3456`), `R34=201.56270000000001 -> U6=212.9083` (`+11.3456`), `S34=179.179 -> V6=200.52459999999999` (`+21.3456`); `Fig S12!H78:H79 -> I78:I79` (`+40/+60`). |
| `10.1038/s41588-022-01173-1` | 2022 *Nat Genet* | `corresponding_last`; `shared_with_Dongxin_Lin` | `MOESM10` & `MOESM15` (`sheet4.xml`) | Exact 16-digit float verbatim across two separate workbooks: `MOESM10 sheet4.xml I18`: `<c r="I18" s="7"><v>8.315431360282975E-5</v></c>` == `MOESM15 sheet4.xml I4`: `<c r="I4" s="7"><v>8.315431360282975E-5</v></c>`. |

### B. Non-Seed Audited Papers — 10/10 Clean (0% False-Positive Verification)

- **`10.1038/s41590-026-02708-y`** (2026 *Nature immunology*, `shared_with_Dongxin_Lin`, `corresponding_last`, 14 wb) — CLEAN: All 14/14 Source Data workbooks clean across every check.
- **`10.1038/s41556-025-01667-0`** (2025 *Nature cell biology*, `shared_with_Dongxin_Lin`, `corresponding_last`, 22 wb) — CLEAN (0% FP): MOESM5 contains 988 live formulas; MOESM13 Fig 3h/3i share the same ALKBH5 Z-score vector (binned H-score 1.517377109 vs 1.254170108, diff=-0.26321) plotted against beta3-tubulin vs TH; MOESM31 integer/2059 normalization previously verified clean.
- **`10.1038/s41467-024-52153-4`** (2024 *Nature communications*, `independent_of_Dongxin_Lin`, `middle`, 8 wb) — CLEAN (0% FP): MOESM5/MOESM6 flags are 3-dp FindAllMarkers P-values & BCR tables; full 53-sheet MOESM12 (678,928 numeric cells, 0 formulas) checked: cross-sheet matches are 2/7, 1/267, and legitimate reuse of the same Stereo-seq cohort signature scores between Fig1e (C12..C173) and Fig7f (C9575..C9736, row offset +9563).
- **`10.1038/s41467-023-41861-y`** (2023 *Nature communications*, `shared_with_Dongxin_Lin`, `middle`, 4 wb) — CLEAN (0% FP): MOESM3-6 are peak/gene QC & differential expression tables (MOESM8 > 40 MB skipped per download cap); 0 fabricated shifts or duplicates.
- **`10.1038/s41588-023-01568-8`** (2023 *Nature genetics*, `shared_with_Dongxin_Lin`, `corresponding_last`, 11 wb) — CLEAN (0% FP): Constant offset 0.0033/0.0066 in MOESM20 Extended Data Fig 7e is uniform x-axis grid spacing (9.9e-3, 13.2e-3, 16.5e-3, 19.8e-3, 23.1e-3).
- **`10.1038/s41388-022-02186-0`** (2022 *Oncogene*, `independent_of_Dongxin_Lin`, `middle`, 1 wb) — CLEAN: 1/1 workbook clean across every check.
- **`10.1038/s41388-022-02229-6`** (2022 *Oncogene*, `independent_of_Dongxin_Lin`, `middle`, 2 wb) — CLEAN: 2/2 workbooks clean across every check.
- **`10.1038/s41467-022-35096-6`** (2022 *Nature communications*, `independent_of_Dongxin_Lin`, `middle`, 1 wb) — CLEAN (0% FP): All 14 cross-sheet 'high-precision' flags are 3-decimal IEEE-754 floats (0.096, 0.087, 0.091, 0.099, 0.009, 0.097).
- **`10.1038/s41388-021-01978-0`** (2021 *Oncogene*, `shared_with_Dongxin_Lin`, `corresponding_last`, 2 wb) — CLEAN (0% FP): MOESM2 (28,402-cell m5C differential methylation table) shows rational fractions (denominators 600/700) in Tumor vs Normal columns and T-N difference column.
- **`10.1038/ng.3568`** (2016 *Nature genetics*, `shared_with_Dongxin_Lin`, `first`, 1 wb) — CLEAN: 1/1 workbook clean across every check.

---

## 4. Deliverables

- `career_ledger.csv` — 88 disambiguated peer-reviewed articles with Dongxin Lin overlap & authorship role tags
- `official_notices.csv` — 13 official notice records (0 retractions, 0 EOCs, 6 corrected articles)
- `excel_verdicts.json` — compact workbook-level raw OOXML verdicts & stratified clean denominators
- `summary.json` — structured machine-readable summary with verbatim seed XML proof
- `report.md` — this report
