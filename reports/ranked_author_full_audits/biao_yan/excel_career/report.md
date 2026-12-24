# Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit
## R36 — Biao Yan (颜标, Batch 8 #1)

- **ORCID**: `0000-0002-7338-6413`
- **Primary OpenAlex ID**: `A5058567619` (with split profiles `A5106574530` and domain-filtered `A5013379188` merged)
- **Institutional Trajectory**: Affiliated Eye Hospital, Nanjing Medical University -> Eye & ENT Hospital of Fudan University (Shanghai; State Key Laboratory of Medical Neurobiology / Institute for Medical and Engineering Innovation)
- **Career Span**: 2005-2027
- **Disambiguation**: 1130 raw unique candidates -> **270 true career articles** + 5 in-career notice records (**855 homonyms purged**; all **3/3 master ledger seeds retained**).
- **Authorship Roles (n=270)**: `corresponding_last`=118, `co_corresponding`=32, `penultimate_co_senior`=30 (senior total=180), `first`=9, `middle`=70, `unknown`=11.

## 1. Master Ledger Seeds (3/3 Retained)
1. `10.1002/mco2.728` (*MedComm* 2024) — Image Forensics (CROSS_PAPER_INTRA with IOVS 2025)
2. `10.1167/iovs.66.4.26` (*IOVS* 2025) — Image Forensics (CROSS_PAPER_INTRA with MedComm 2024)
3. `10.1186/s12951-024-03079-y` (*J Nanobiotechnology* 2024/2025) — Primer BLAST (`ICAM-1` F copied from `VEGFA` R)

## 2. Official Notices Sweep (257 DOIs via Crossref + PubMed + EuropePMC)
- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Corrigenda / Errata**: **14** notice records across **4 unique original papers** (5 in-career notice records):
  1. `10.15252/emmm.201505725` (*EMBO Molecular Medicine* 2015) — **2 separate Errata**: `10.15252/emmm.201606749` (2016) & `10.15252/emmm.202216660` (2022)
  2. `10.1016/j.bbrc.2016.11.110` (*BBRC* 2016) — Corrigendum `10.1016/j.bbrc.2017.09.160` (2017)
  3. `10.3389/fnins.2021.617175` (*Frontiers in Neuroscience* 2021) — Corrigendum `10.3389/fnins.2021.738004` (2021)
  4. `10.1159/000356654` (*Cell Physiol Biochem* 2014) — Erratum `10.6084/m9.figshare.5241583` (2017)

## 3. Legal OA Source Data Excel OOXML Audit — Exact Clean Denominators
- **Total papers with harvested Excel files**: **9** (8 with `.xlsx` audited, 1 legacy `.xls`-only)
- **Total workbooks**: **26 `.xlsx` parsed via raw OOXML** + **6 legacy `.xls`**
- **Overall `.xlsx` Verdicts (`n=8`)**:
  - **Confirmed Hard L1**: **1 / 8** (`12.5%`)
  - **Qualified L2**: **0 / 8**
  - **Audited Clean (after 0% FP manual adjudication)**: **7 / 8** (`87.5%`)
- **Split by Authorship Role (`.xlsx` audited)**:
  - **Senior / Corresponding / Penultimate (`n=5`)**: Confirmed L1 = **1/5**, L2 = **0**, Clean = **4/5**
  - **Middle co-author (`n=3`)**: Confirmed L1 = **0/3**, L2 = **0**, Clean = **3/3**

### Newly Discovered Hard L1 (Non-Seed!)
- **DOI**: `10.1038/s41551-023-01137-8` (*Nature Biomedical Engineering*, 2023)
- **Title**: *Assessment of visual function in blind mice and monkeys with subretinally implanted nanowire arrays as artificial photoreceptors*
- **Role / Attribution**: **Co-corresponding / penultimate author** (Biao Yan, Eye & ENT Hospital of Fudan University; co-senior with Jiayi Zhang last). Caught via split OpenAlex profile `A5013379188`.
- **Workbook / Sheet**: `41551_2023_1137_MOESM12_ESM.xlsx` :: `Fig.1i Correct rate` (`xl/worksheets/sheet6.xml`)
- **Formula Check**: `<f> = 0` (100% hardcoded static IEEE-754 floats)
- **Verbatim Proof (`20/20` exact 17-digit float matches, `P << 1e-100`)**:
  - Distinct stimulus wavelength blocks **UV** (Rows 1–9) and **Green** (Rows 11–19) contain **bit-for-bit identical 17-digit floats across all 20 cells in all 3 experimental groups** (`Normal`, `Blind+Glass`, `Blind+NW`), whereas **Blue** (Rows 21–29) contains completely different values:
    - `Normal` (`n=6`): `B2:B7` ≡ `B12:B17` (`95.667103546512749`, `93.169202266717633`, `94.917753126618976`, `93.169202266717633`, `92.41995166704767`, `92.41995166704767`)
    - `Blind+Glass` (`n=6`): `C2:C7` ≡ `C12:C17` (`28.226464138087277`, `23.210697533741786`, `19.102296763528905`, `12.430213186051882`, `9.9771311867326737`, `7.4923063562524126`)
    - `Blind+NW` (`n=8`): `D2:D9` ≡ `D12:D19` (`88.178191077868746`, `87.424248927681205`, `87.424248927681205`, `82.407983222216842`, `81.579774825539246`, `81.53725141021016`, `77.427652797312035`, `74.935141809600935`)
- **Benign Note (Fairness)**: Could reflect either a copy-paste assembly error when compiling the `Green` Source Data table from `UV`, or fabricated duplicate data; independent verification against the published Fig. 1i plot panels is recommended before final intent attribution.

### Cleared Candidates (0% FP Discipline)
- `10.1186/s12967-024-05141-7` (*J Transl Med* 2024): Benign feature-selection sheet subsetting (`after ICC+U test` -> `modeling`) and PyRadiomics 2-gray-level mathematical identity (`glcmContrast` ≡ `glcmInverseVariance`).
- `10.1186/s13059-026-04177-w` (*Genome Biol* 2026): Benign bioinformatics enrichment/odds-ratio/FDR table repetitions.
- Within `10.1038/s41551-023-01137-8`: `Fig.1c`/`1d` (`sqrt`/normalized), `Fig.3c` (`SpatialFre` axis), and `Fig.7i left Hit_rate` (quantized step `~19.063`) all ruled out as benign.
