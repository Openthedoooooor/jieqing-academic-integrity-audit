# Modality 3 — Legal OA Image Forensics Report: Chaojun Li (李朝军)

- **Rank**: 57
- **ORCID**: `0000-0001-9474-7321`
- **OpenAlex ID**: `A5101543927` (`works_count: 200`)
- **Primary Institutions**: Nanjing Medical University (NJMU) / Nanjing University (NJU) (Model Animal Research Center, State Key Laboratory of Reproductive Medicine)
- **Homonym Guardrail**: Strictly excluded McGill University chemist `Chao-Jun Li` (e.g., *J. Org. Chem.* `10.1021/jo900079u`) and non-NJU/NJMU/NNU biomedical homonyms.
- **Access Policy**: Legal OA only (AWS S3 `pmc-oa-opendata` + direct HTTP-200 EuropePMC/PMC OA PDFs; zero paywall/403 bypasses).

## 1. Corpus & Legal OA Harvest Denominators

| Metric | Count |
|---|---:|
| OpenAlex author profile works | 200 |
| EuropePMC `AUTHORID` (ORCID) raw | 116 |
| EuropePMC NJ affiliation raw | 219 |
| PubMed NJ affiliation raw | 214 |
| Merged unique candidate records | 227 |
| **Kept main biomedical papers (1997–2026)** | **219** |
| Notice records separated (2026 Author Corrections) | 2 |
| Purged homonyms / unclear | 6 |
| Kept papers with PMCID | 98 |
| OA targets attempted | 101 |
| **OA papers harvested** (`aws_s3_figs`: 66, `aws_s3_pdf`: 1, `epmc_oa_pdf`: 1) | **68** |
| No OA URL / PMCID not in S3 / Paywalled or 403 / HTTP 202 | 118 / 28 / 4 / 1 |
| Remote OA bytes downloaded (cleaned after audit) | 233.1 MB |

Separated 2026 Author Correction notices:
- `10.1038/s41467-026-75641-1` (PMID `42448685`) — *Nature Communications* Author Correction
- `10.1038/s41556-026-02083-8` (PMID `42749849`) — *Nature Cell Biology* Author Correction

## 2. Two-Stage Computer-Vision Image Screening (R2)

| Metric | Count |
|---|---:|
| OA papers with valid extracted panels | 67 |
| Raw sub-panels extracted | 1,953 |
| Boilerplate panels purged (MD5 across >=3 papers) | 0 |
| Valid sub-panels indexed | 1,819 |
| Full figures scanned with inter-figure ORB+RANSAC | 491 |
| Intra-paper sub-panel pairs checked | 35,875 |
| Intra-paper sub-panel shortlisted / verified hits | 468 / 301 |
| Cross-paper sub-panel shortlisted (cap 2,000) / verified hits | 182 / 6 |
| Intra-paper full-figure ORB+RANSAC hits | 114 |
| Total raw CV hits | 421 |
| 300-DPI evidence plates rendered & visually inspected | **22 / 22** |

## 3. Visually Verified Verdict Summary

- **Confirmed L1 cross-treatment image fabrication**: **0**
- **Qualified L2 undisclosed control reuse**: **0**
- **Benign schematic / graphical-abstract asset reuses**: **2**
  - `PMC13616314` (*Advanced Science* 2026, `10.1002/advs.77875`): Graphical abstract schematic (`g001` vs `g003`) duplicated; **not** experimental data (Plates 07 & 18).
  - `PMC10849791` (*Cell Proliferation* 2024, `10.1111/cpr.13551`): Standalone mechanistic diagram (`g005`) re-embedded as panel H inside summary figure (`g008`); **not** experimental data (Plates 09 & 21).
- **All 6 / 6 cross-paper hits**: **CLEAN / FALSE POSITIVE** (distinct IF layouts, pie charts, Western blots, and bar-chart vs fluorescence strip).
- **Remaining inspected intra-paper hits**: **CLEAN** (distinct IF staining, spatial-transcriptomics hex maps, ROC/bar plots sharing software axes, statistical tables, panel letter `"A"`, and axis text label `"TPN+PDTC"`).

## 4. Hygiene & Cleanup

- Bulky intermediate directories (`raw_oa/`, `panels/`, `panels_v2/`) removed from R2.
- Zero absolute remote home paths and zero raw email addresses in synced JSON/MD artifacts.
