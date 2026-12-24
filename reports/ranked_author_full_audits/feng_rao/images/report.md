# Modality 3: Legal OA Image Forensics — Rank 101: Feng Rao (`饶枫`)

- **ORCID**: `0000-0002-6038-6406`
- **Affiliation**: School of Life Sciences, SUSTech (formerly Johns Hopkins University / Duke University)
- **Seed DOIs**: `10.1038/s41467-021-22941-3`; `10.1038/s41589-025-02005-z`
- **Compute**: Remote server **R2** (`OMP_NUM_THREADS=4`, `timeout <= 25s`), local high-res visual gate (`MediaResolution="high"`).
- **Overall Verdict**: **CLEAN (0 `L1` / 0 `L2` image duplication or manipulation hits across `21/21` screened legal OA papers; 1 `L3` informational note)**.

## 1. Disambiguation & Homonym Firewall
- Total PubMed/ORCID candidate PMIDs: **48** -> Accepted: **42** | Purged homonyms: **6** (including Shenzhen Univ phase-change-memory homonym `PMID 30697996`).
- Accepted career era split: `JHU_Duke_US` = **21**, `SUSTech_China` = **19**, `US_China_collab` = **2**.
- Accepted authorship role split: `first` = **12**, `senior_co_last` = **11**, `middle` = **10**, `last` = **9**.

## 2. Legal OA Figure Harvest & Exact Denominators
- Target papers attempted (non-notice OA PMCIDs + seeds): **31**
- Papers yielding legal OA figures (AWS S3 `pmc-oa-opendata.s3.amazonaws.com` + HTTP-200 PMC CDN): **21 / 31** (**130** figures extracted; **125** usable indexed figures)
- Skipped cleanly without bypass: **7** `pmc_blocked_gate` (anti-bot gate respected) + **3** `nature_http_err` (paywalled/HTTP-503 non-PMC Nature-family papers, including seed `10.1038/s41589-025-02005-z`).
- Screened era split: `{'JHU_Duke_US': 13, 'US_China_collab': 1, 'SUSTech_China': 7}`
- Screened role split: `{'first': 6, 'middle': 6, 'senior_co_last': 5, 'last': 4}`

## 3. 2-Stage CV Screening & Mandatory Local Visual Gate
- Intra-paper cross-figure pairs screened: **346**
- Cross-paper within-lab pairs screened: **7,404**
- Raw CV candidates flagged & rendered to native-DPI plates: **11** (ALL **11/11** visually inspected at high resolution locally).
- **Verified `L1` / `L2` hits**: **0**
- **Benign false positives rejected**: **10/11** (split-channel fluorescence `Cand #11`, graphical abstract icon `Cand #03`, NMR structure recoloring `Cand #06`, repeated chart/axis text labels `Cand #04, #05, #08, #10`, SPR grid `Cand #02`, distinct Western blot co-IPs with shared header `Cand #07`, distinct adjacent bar+dot plots `Cand #09`).

## 4. Informational `L3` Note (1 item) & Live Crossref Check
- **`Cand #01` (`plates/cand_01_33911083_self.jpg`) — `PMID:33911083` / `PMC8080631` / `10.1038/s41467-021-22941-3` (*Nat Commun* 2021, SUSTech, `last` author)**:
  - `Fig. 1c` (`feeding`, WT vs Het insulin, *n*=5, `p = 4 × 10⁻⁵`) and `Fig. 1h` (`- STZ`, WT vs Het serum insulin, *n*=5, `p = 4 × 10⁻⁵`) are **pixel-identical** (`HP-NCC = 0.963`, `Raw-NCC = 0.967`).
  - **Caption check**: This represents the untreated baseline control group re-plotted for STZ comparison — **NOT** fabricated or deceptive independent-group reuse (`L1`/`L2` = 0). However, the published Figure 1 caption omits an explicit disclosure that the `- STZ` baseline bars are reused from Fig. 1c (`feeding`), and also swaps panel letters `g` ↔ `h`.
  - **Live Crossref status**: Unretracted, no correction (`updated-by: []`).
- **Other Crossref checks**:
  - `10.1038/s41589-025-02005-z` (seed): Unretracted, no correction (`updated-by: []`).
  - `10.1038/s41467-024-48173-9`: Has published Author Correction `10.1038/s41467-024-49330-w` (2024-06-10).
