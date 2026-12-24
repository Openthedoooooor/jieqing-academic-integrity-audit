# Rank 102 — Guangshuo Ou (`欧光朔`) — Modality 1 Career & Source Data Excel Audit

**Target Identifiers**: ORCID `0000-0003-1512-7824` | OpenAlex `A5084028363` | Tsinghua University / Tsinghua-Peking Center for Life Sciences (formerly IBP CAS; UCSF / UC Davis)
**Seed DOIs**: `10.1038/s41467-026-78399-8` (2026 *Nat Commun*, PMID `43035471`) & `10.1371/journal.pbio.3000369` (2019 *PLoS Biol*, PMID `31299042`)

## 1. Full-Career Disambiguation & Exact Denominators
- **Verified PubMed career records**: **124** (`124` unique DOIs, `124` unique PMIDs, `76` unique PMCIDs, `50` flagged OA)
- **Year range**: 2004–2026
- **Era breakdown**: `Tsinghua_CLS_China`: **101** | `UCSF_UCDavis_US`: **14** | `IBP_CAS_China`: **9**
- **Authorship role breakdown**: `last_or_corr`: **74** | `middle`: **41** | `first`: **9**
- **Cross-source note**: ORCID public works = `0`; OpenAlex `works_count = 157` (works list API returned HTTP 429); EuropePMC = `142` candidate hits → `124` strictly disambiguated PubMed records.

## 2. Official Notices Audit (Retractions / EoCs / Errata)
- **Crossref coverage**: `124/124` DOIs checked (+ PubMed XML `PublicationType` & `CommentsCorrectionsList` on `124/124` PMIDs).
- **Retractions**: **0** | **Expressions of Concern**: **0**
- **Published Errata / Corrections**: **4 papers** (plus 2 routine bioRxiv→journal `UpdateIn` notices):
  1. `10.1083/jcb.200509115` (PMID `16492809`, 2006, *J Cell Biol*) — 2× `ErratumIn` (`172(6):949`, `175(5):837`)
  2. `10.15252/embj.2019103955` (PMID `32338401`, 2020, *EMBO J*) — Erratum `10.15252/embj.2020106366` (PMID `33433002`)
  3. `10.1186/s13619-022-00130-x` (PMID `36180752`, 2022, *Cell Regeneration*) — Correction `10.1186/s13619-022-00147-2` (PMID `36350425`)
  4. `10.1093/nar/gkaf148` (PMID `40037706`, 2025, *Nucleic Acids Res*) — Erratum `10.1093/nar/gkag1276` (PMID `43006242`)
- Both seed DOIs (`10.1038/s41467-026-78399-8`, `10.1371/journal.pbio.3000369`) are **unretracted with no official notices**.

## 3. Legal OA Source Data Excel OOXML Forensics
- **Harvested & scanned**: **7 papers** / **28 workbooks** (`.xlsx`/`.xls`) out of `99` targeted OA/PMC/target-journal papers.
- **Overall verdicts**: `1` `FLAGGED_HIGH` (seed) | `0` `FLAGGED_MED_REVIEW` | **`6` `CLEAN_OOXML_SCREEN`**
- **Net-new clean denominator**: **`6/6` (100.0% CLEAN)** across 6 net-new PLoS Biology / PLoS Genetics papers (21 workbooks).

### Seed Findings Verification
- **`10.1371/journal.pbio.3000369` (2019, *PLoS Biology*, PMID `31299042`, `last_or_corr`, `Tsinghua_CLS_China`) — 🔴 Priority Investigation (REPRODUCED)**:
  - Finding: `cross_col_exact_dup` in `s001.xlsx :: Figure 3F` — G vs K rows 4..14: 10/11 exact matches (10 distinct, 9 >=3dp).
  - Raw OOXML formula check: `target_range_formulas = 0` (Col G) / `0` (Col K); `workbook_total_formulas = 103`.
- **`10.1038/s41467-026-78399-8` (2026, *Nature Communications*, PMID `43035471`, `last_or_corr`, `Tsinghua_CLS_China`) — NOT RE-DOWNLOADED FROM R2**:
  - Already logged in `live_unique_l1_papers_master.csv` (`cluster_C4_zju_lin`), but `nature.com` returned `HTTP/2 502` from R2 CDN edge and `PMC13771016` fullTextXML was empty on EuropePMC. Skipped cleanly without bypassing.

### Net-New Audited Papers (All `CLEAN_OOXML_SCREEN`)
| DOI | Year | Journal | Role | Era | Workbooks | Formulas | Verdict |
|---|---:|---|---|---|---:|---:|---|
| `10.1371/journal.pgen.1012385` | 2026 | PLoS genetics | `last_or_corr` | `Tsinghua_CLS_China` | 7 | 0 | `CLEAN_OOXML_SCREEN` |
| `10.1371/journal.pbio.3002615` | 2024 | PLoS biology | `last_or_corr` | `Tsinghua_CLS_China` | 4 | 20 | `CLEAN_OOXML_SCREEN` |
| `10.1371/journal.pgen.1012373` | 2026 | PLoS genetics | `middle` | `Tsinghua_CLS_China` | 3 | 0 | `CLEAN_OOXML_SCREEN` |
| `10.1371/journal.pgen.1011377` | 2024 | PLoS genetics | `last_or_corr` | `Tsinghua_CLS_China` | 3 | 0 | `CLEAN_OOXML_SCREEN` |
| `10.1371/journal.pgen.1010223` | 2022 | PLoS genetics | `last_or_corr` | `Tsinghua_CLS_China` | 3 | 0 | `CLEAN_OOXML_SCREEN` |
| `10.1371/journal.pgen.1003517` | 2013 | PLoS genetics | `middle` | `Tsinghua_CLS_China` | 1 | 0 | `CLEAN_OOXML_SCREEN` |

## 4. Limitations & Calibrated Interpretation
- Consistent with our calibrated forensic language guardrail, the anomaly reproduced in `10.1371/journal.pbio.3000369` is classified as a **reproducible quantitative anomaly warranting priority investigation** (not an assertion of intentional misconduct without lab notebooks/raw kymographs).
- *Nature*/*EMBO*/*eLife* Excel coverage was limited from R2 due to CDN `502` / empty newly-indexed EuropePMC XML / PMC HTML redirects; no access controls were bypassed.
- **Hygiene**: Bulky downloaded workbooks deleted on R2 after verification; deliverables checked for `0` server-home-path leaks and `0` raw email addresses.
