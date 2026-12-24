# Rank 109: Jianqing Wu (`吴剑卿`) — Modality 1 Full-Career, Official Notices & OA Excel Forensics Report

- **Institution**: Department of Geriatrics, Jiangsu Province Hospital / First Affiliated Hospital of Nanjing Medical University
- **ORCID**: `0000-0003-0030-201X` | **OpenAlex**: `A5101646809`
- **Seeds**: `10.1038/s41419-019-1519-z` (Image seed, *Cell Death Dis* 2019, PMID `30911072`, `PMC6433914`, `last_author`); `10.1038/s41467-025-56002-w` (Excel seed, *Nat Commun* 2025, PMID `39805872`, `PMC11729894`, `last_author`)

## 1. Full-Career Disambiguation Denominators
- **Candidate Pool (PubMed + EuropePMC)**: `100` unique PMIDs (note: OpenAlex returned HTTP 429 during this run; PubMed `esearch` returned 97–98 Nanjing-affiliated records).
- **Verified Research Articles**: **`97`** (`64` with PMCID; `87` last/co-senior; `1` first/co-first).
- **Excluded / Purged (`3`)**:
  - **True Homonyms Purged (`2`)**: PMID `37152135` (*Front Plant Sci* 2023, Nanjing Agricultural University, cucumber salt tolerance); PMID `16828834` (*Virology* 2006, University of Florida).
  - **Consortium/Affiliation Text Mention (`1`)**: PMID `37997729` (*J Nutr Health Aging* 2023, `10.1007/s12603-023-2031-9`) — lists `Jianqing Wu` inside a collaborator affiliation block rather than standard `LastName`/`ForeName` author XML.

## 2. Official Notices Audit (PubMed XML + Crossref)
- **Crossref-checked DOIs**: `96/97` (4 older Chinese-journal `10.3779/*` DOIs returned Crossref 404).
- **Retractions**: **`0`** | **Expressions of Concern (EOC)**: **`0`** | **Errata / Corrections**: **`1`**
  - `10.1111/nep.12490` (PMID `25907000`, *Nephrology (Carlton)* 2015, `co_senior_second_last`) — Erratum/Correction published April 2016: `10.1111/nep.12755` (PMID `27028420`).
- **Both Seed DOIs**: **`CLEAN`** (unretracted, no EOC, no erratum/correction on PubMed or Crossref).

## 3. Legal OA Source Data Excel OOXML Forensics
- **Targeted OA Papers**: `28` (Nature, BMC, PLoS, Frontiers + confirmed Excel-link PMCIDs).
- **Audited Valid `.xlsx` Workbooks**: **`3`** across **`2`** distinct papers (`0` legacy `.xls`).
- **Network Access Note (Strict Legal Compliance, No Bypass)**: `static-content.springer.com` returned HTTP `502` from R2 during this run, and EuropePMC `supplementaryFiles` timed out / returned HTTP `500` on 4 other confirmed-Excel papers (`PMC9764587`, `PMC6843868`, `PMC10177531`, `PMC13896866`). Those remain pending legal re-harvest when CDN/EBI endpoints recover.

### Paper-Level Verdicts
1. **Priority Investigation — Seed Reproduced** | `10.1038/s41467-025-56002-w` (PMID `39805872`, `PMC11729894`, *Nat Commun* 2025, `last_author`): `41467_2025_56002_MOESM4_ESM.xlsx` (`120` sheets, `workbook_total_formulas = 0`, `creator = 最远心`, `lastModifiedBy = 佳华 崔`, `comments = 0`).
   - **`S-Fig8D`** (`target_sheet_formulas = 0`): Over `75` numeric rows across columns E/F/G/H, `Col G == Col E` exactly on **`75/75`** rows, `Col H == Col F` exactly on **`32/75`** rows, `Col H == 1.12 × Col F` (to `< 1e-6` relative) on **`7`** rows, and decimal-tail-locked integer shifts (`Col H - Col F ∈ Z`) on **`8`** rows preserving 14–15 floating-point decimal digits.
   - **Additional Anomaly Inside Seed — `S-Fig7E`** (`target_sheet_formulas = 0`): Automated detector flagged **`6`** decimal-tail-locked integer shifts between `Col J` and `Col Q` (`-33, +3, +37, -5, +310, +12`) preserving trailing fractional digits; logged as a **qualified secondary verification item** pending full legend/normalization review.
   - **Benign Clone Note**: `Score` vs `Final-Score` exact matches (`21/46` rows) reflect a downstream ranking table and are not counted as manipulation.
2. **CLEAN — Net-New** | `10.1186/s12879-025-12161-1` (PMID `41444534`, `PMC12729144`, *BMC Infect Dis* 2025, `last_author`): `12879_2025_12161_MOESM2_ESM.xlsx` & `12879_2025_12161_MOESM3_ESM.xlsx` (`0` anomalies across all OOXML detectors).

## 4. Calibrated Interpretation & Hygiene
- All findings reflect **reproducible quantitative anomalies** verified against raw OOXML artifacts without imputing intent (requiring raw lab records/author response for causal determination).
- Bulky temporary download folders and caches on R2 have been deleted. Deliverables were scanned programmatically for **`0` remote home-path leaks** and **`0` raw email addresses**.
