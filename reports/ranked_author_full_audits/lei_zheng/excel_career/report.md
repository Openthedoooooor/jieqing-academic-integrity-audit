# Rank 60 — Lei Zheng (郑磊, Nanfang Hospital, Southern Medical University)
## Modality 1: Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Forensics

- **ORCID**: `0000-0003-2576-8780`
- **OpenAlex ID**: `A5087284408` *(heavily polluted across 11 unrelated Chinese institutions; strictly filtered)*
- **Seeds verified**: `10.1002/jev2.70152` (middle author, 11/13), `10.1016/j.jpha.2024.101041` (last/corresponding, 9/10), `10.1038/s41467-026-77551-8` (last/corresponding, 10/13)
- **Emails**: Redacted (`[REDACTED_EMAIL]`)

## 1. Clean Career Denominators & Homonym Guardrail

| Metric | Count |
|---|---:|
| Raw ORCID `0000-0003-2576-8780` works | 51 |
| Raw EuropePMC unique records | 392 |
| Raw PubMed unique PMIDs | 620 |
| Unified candidate pool | 652 |
| **Purged total** (non-SMU homonyms + unverified affs) | **230** (36 explicit non-SMU + 194 unverified) |
| **Disambiguated SMU/Nanfang career (KEPT)** | **422** (2000-2027) |
| — `last/corresponding` | 148 |
| — `first` | 28 |
| — `middle` | 233 |
| — `unknown` | 13 |
| Kept with DOI / PMID / PMCID | 405 / 406 / 220 |
| Crossref metadata resolved | 387 / 405 |
| Open Access / EuropePMC `hasSuppl=Y` | 157 / 103 |

### OpenAlex `A5087284408` Homonym Pollution Warning
OpenAlex author record `A5087284408` reports **589 works** and merges at least 11 institutions including unrelated groups: Shandong University, Dalian Medical University, Nanjing Children's Hospital, Second Affiliated Hospital of Dalian Medical University, Nanfang Hospital, Shandong Provincial Hospital, Second Affiliated Hospital of Nanjing Medical University, Hangzhou Medical College, Sichuan College of Traditional Chinese Medicine, Southern Medical University, Beihang University. Additionally, the famous Johns Hopkins University / UT Health San Antonio pancreatic oncologist `Lei Zheng` was strictly excluded throughout all queries. The 36 explicitly purged non-SMU institutional homonyms include Sun Yat-sen University, Peking University, Nanjing University (Jinling Hospital), Sichuan University, Shanghai Jiao Tong University, Wuhan University, Tongji University, Huazhong University of Science and Technology, and Jilin University.

## 2. Verified Official Notices (Retractions & Corrections)

### Retractions (ZERO homonym doubt — ALL `last/corresponding` author, Nanfang Hospital, SMU)
- **2 retracted original research articles + 1 retracted corrigendum = 3 retracted PubMed/DOI items**:

| Year | Role | Journal | Article DOI (PMID) | Retraction Notice DOI (PMID) | Date | Verification |
|---:|---|---|---|---|---|---|
| 2022 | last/corresponding (8/8) | *Comput Math Methods Med* | `10.1155/2022/5075569` (`36213583`) | `10.1155/2023/9837874` (`38094450`) | 2023-12-06 | Exact `ORCID:0000-0003-2576-8780` + SMU Nanfang; PubMed `RetractionIn` + Crossref `retraction-watch` |
| 2019 | last/corresponding (5/5) | *Front Oncol* | `10.3389/fonc.2019.00477` (`31249806`) | `10.3389/fonc.2021.744978` (`34490129`) | 2021-08-18 | Dept Lab Medicine, Nanfang Hospital, SMU; PubMed `RetractionIn` + Crossref `retraction-watch` + `relation:retraction` |
| 2021 | last/corresponding | *Front Oncol* (Corrigendum) | `10.3389/fonc.2021.685219` (`34084751`) | `10.3389/fonc.2021.744980` (`34490130`) | 2021-08-18 | Retracted corrigendum of `10.3389/fonc.2019.00477`; PubMed `RetractionIn` + Crossref publisher retraction |

### Non-Retracted Errata / Corrigenda / Author Corrections
- **Distinct corrected articles**: **13** (roles: `last/corresponding`=4, `middle`=9, `first`=0).
- Full machine-readable cross-referenced ledger saved in `official_notices.csv` (58 raw notice rows across PubMed + Crossref).

| Target DOI / PMID | Year | Role | Journal | Notice Ref |
|---|---:|---|---|---|
| `10.1159/000493457` | 2018 | last/corresponding | Cellular physiology and biochemistry : international journal of experimental cellular physiology, biochemistry, and pharmacology | `` |
| `10.1186/s12864-018-5143-6` | 2018 | last/corresponding | BMC genomics | `` |
| `10.1016/j.bios.2021.113205` | 2021 | last/corresponding | Biosensors and Bioelectronics | `` |
| `10.1016/j.atherosclerosis.2023.06.974` | 2023 | last/corresponding | Atherosclerosis | `` |
| `10.1038/srep03963` | 2014 | middle | Scientific reports | `` |
| `pmid:26221267` | 2015 | middle | International journal of clinical and experimental medicine | `` |
| `10.3389/fimmu.2019.03099` | 2019 | middle | Frontiers in immunology | `` |
| `10.1016/j.cbi.2021.109780` | 2022 | middle | Chemico-biological interactions | `` |
| `10.1002/adma.202306616` | 2023 | middle | Advanced Materials | `` |
| `10.1038/s42003-023-04670-z` | 2023 | middle | Communications biology | `` |
| `10.1002/jev2.12404` | 2024 | middle | Journal of extracellular vesicles | `` |
| `10.1002/jev2.12429` | 2024 | middle | Journal of extracellular vesicles | `` |
| `10.1002/advs.202512494` | 2026 | middle | Advanced science (Weinheim, Baden-Wurttemberg, Germany) | `` |

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP Enforced)

- **OA candidates scanned**: 162
- **Papers with downloadable OA Excel**: 8
- **Total workbooks inspected (raw OOXML)**: 19 (`14` CLEAN, `5` initially flagged → **all 5 manually verified BENIGN**, **`0` verified Excel anomalies**)
- **Total `<f>` formulas scanned**: 552
- **Total `xl/comments*.xml` notes found**: 10
- **Download errors / blocked**: 74 (strict legal OA only; zero paywall/anti-bot bypass)

### Manual Verification of All 5 Initially Flagged Workbooks
| DOI | Workbook | Initial Flag | Final Verdict | Verification Basis |
|---|---|---|---|---|
| `10.1038/s41467-024-52458-4` | `41467_2024_52458_MOESM4_ESM.xlsx` | automated | **BENIGN_SHARED_X_AXIS** | Repeated wavenumber/wavelength x-axis columns (449.93... and 599.95...) across Complex 1/2/3/4 spectra. |
| `10.1038/s41467-026-77551-8` | `41467_2026_77551_MOESM4_ESM.xlsx` | automated | **BENIGN_SHARED_X_AXIS** | Repeated instrument x-axis columns (FTIR Wavenumber cm-1, NMR f1 ppm, Displacement mm, rheology Frequency Hz). |
| `10.1038/s41467-024-51489-1` | `41467_2024_51489_MOESM4_ESM.xlsx` | automated | **BENIGN_SOFTWARE_COMMENTS** | 10 standard Metascape GO enrichment column-definition comments in xl/comments1.xml. |
| `10.1038/s41467-024-51489-1` | `41467_2024_51489_MOESM8_ESM.xlsx` | automated | **BENIGN_SHARED_COHORT_TIME** | Identical survival time (months) column (n=208) reused across Figure 1i and Figure 1j for the same patient cohort. |
| `10.1038/s42003-023-04670-z` | `42003_2023_4670_MOESM3_ESM.xlsx` | automated | **BENIGN_CORRELATION_RETABULATION** | Fig. 1c (R45:R86, Cirrhosis1..40) intentionally re-tabulates alpha-SMA Cirrhosis (n=40) values from Fig. 1b (K3:K42) for correlation plotting. |

### Seed Paper Excel Status
- `10.1038/s41467-026-77551-8` (*Nature Communications*, 2026): `41467_2026_77551_MOESM4_ESM.xlsx` inspected — **BENIGN** (shared FTIR/NMR/mechanical/rheology x-axis grids only).
- `10.1016/j.jpha.2024.101041` (*J Pharm Anal*, 2025): EuropePMC XML unavailable; landing page detected 1 link but direct legal download unavailable.
- `10.1002/jev2.70152` (*J Extracell Vesicles*, 2025): Wiley landing page returned HTTP 403; no bypass attempted.

## 4. Key Takeaways
1. **High-signal official retraction record**: **2 distinct retracted original research articles (+ 1 retracted corrigendum)**, ALL with **Lei Zheng (Nanfang Hospital, SMU)** as **last/corresponding author** — including an exact ORCID-verified Hindawi retraction (`10.1155/2022/5075569`) and a Frontiers retraction + retracted corrigendum (`10.3389/fonc.2019.00477` / `10.3389/fonc.2021.685219`).
2. **Clean OA Excel forensics**: Zero verified formula/comment/duplication anomalies across all 19 legally accessible OA Source Data Excel workbooks (552 formulas, 10 Metascape comments, 5/5 automated flags cleared as benign).
3. **Strict homonym hygiene**: Purged 230 non-SMU/unverified records and documented OpenAlex `A5087284408` contamination across 11 institutions.
