# Modality 1 Forensic Report — Rank 105: Guoliang Qing (`卿国良`)

- **ORCID**: `0000-0002-7892-2860` | **OpenAlex**: `A5086942958`
- **Affiliations**: Medical Research Institute, Wuhan University (formerly School of Pharmacy, Tongji Medical College, HUST; formerly Abramson Family Cancer Research Institute, University of Pennsylvania — Celeste Simon lab; earlier Gutian Xiao lab)
- **Seed DOIs**: `10.1038/s41467-021-27609-6` (PMID `35013218`, PMC `PMC8748958`, 2022) and `10.1038/s41467-024-46572-6` (PMID `38493213`, PMC `PMC10944511`, 2024)

## 1. Full-Career Disambiguation & Clean Denominator

- **Raw PubMed XML candidates evaluated**: `111` (plus HUST/Tongji targeted query recovering `1` additional genuine paper, PMID `25637050`)
- **Verified career papers**: **`55`** (`2004–2026`)
- **Rejected homonyms**: **`56`** (notably `Guangyan Qing` chiral chemistry/nanomaterials, `Gong Qing`, `Guangming Qing`, `Gao Qing`, and the UMDNJ Inouye-lab prokaryotic cold-shock/MazF `Guoliang Qing` of 2003–2004)
- **Master ledger cross-check (`live_unique_l1_papers_master.csv`)**: **Only the 2 seed DOIs** matched; `0` other career papers appeared in the master ledger.

### Era & Authorship Role Breakdown (`n = 55`)

| Era | Papers | % | Notes |
|---|---:|---:|---|
| `WHU_China` | 35 | 63.6% | Includes Wuhan University MRI & transitional HUST/Tongji-era Wuhan papers |
| `UPenn_US` | 14 | 25.5% | US training/postdoc era (2004–2013; Xiao & Simon labs) |
| `US_China_collab` | 6 | 10.9% | Joint US–China co-authored publications (2014–2025) |

| Authorship Role | Papers | % |
|---|---:|---:|
| `middle` | 26 | 47.3% |
| `last_non_corr` | 10 | 18.2% |
| `first` | 9 | 16.4% |
| `corresponding_last` | 8 | 14.5% |
| `co_corresponding` | 2 | 3.6% |

## 2. Official Notices Audit (`n = 55`, PubMed XML + Crossref API)

- **Unflagged**: **`52 / 55`** (`94.5%`)
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Errata / Corrigenda**: **`3`**
  1. PMID `37192910` (`10.1016/j.cellin.2022.100075`, 2023, *Cell Insight*, `middle`) — Multi-article publisher erratum `10.1016/j.cellin.2024.100148` (2024-01-30; missing declaration of interests).
  2. PMID `33206174` (`10.1093/carcin/bgaa119`, 2021, *Carcinogenesis*, `middle`) — Correction `10.1093/carcin/bgag057` (2026-12-04; PMID `43138062`).
  3. PMID `25142020` (`10.1002/path.4429`, 2015, *J Pathol*, `last_non_corr`) — Corrigendum `10.1002/path.4570` (2015-09; PMID `26252908`).

## 3. Legal OA Source Data Excel OOXML Forensics (`0%` FP Raw-Header Gate)

- **Audited denominator**: **`5` papers / `31` Excel workbooks** (`.xlsx`/`.xls`)
- **Verdict summary**:
  - **CLEAN**: **`3 / 5` papers (`29 / 31` workbooks)** — `0` confirmed anomalies.
  - **Priority Investigation (Seeds Reproduced)**: **`2 / 5` papers (`2 / 31` workbooks)** — both previously known seed DOIs reproduced verbatim directly from raw OOXML/sheet headers.
  - **Net-New Confirmed Anomalies**: **`0`**.
- **Access/coverage limitation**: R2 outbound HTTP proxy returned `HTTP 502` on `static-content.springer.com` and `www.nature.com`, and timed out on EuropePMC XML/supplementary endpoints; a PMC HTML probe across `16` additional `2018–2026` OA papers returned `HTTP 200` with `0` embedded Excel links. Accordingly, Excel verdicts cover the `5` papers with legally accessible cached workbooks (`31` files), and additional publisher-hosted `.xlsx` supplements (e.g., *Oncogene*, *Leukemia*, *Sci Adv*, *PNAS*) require a future clean-egress pass.

### Per-Paper Excel Verdicts

| PMID | DOI | Year | Journal | Era | Role | Seed | Workbooks | Verdict |
|---|---|---:|---|---|---|---|---:|---|
| `35013218` | `10.1038/s41467-021-27609-6` | 2022 | *Nat Commun* | `WHU_China` | `corresponding_last` | Yes | 3 | **Priority Investigation (Seed Reproduced)** |
| `38493213` | `10.1038/s41467-024-46572-6` | 2024 | *Nat Commun* | `WHU_China` | `corresponding_last` | Yes | 4 | **Priority Investigation (Seed Reproduced)** |
| `41225152` | `10.1038/s41422-025-01186-5` | 2025 | *Cell Res* | `US_China_collab` | `middle` | No | 4 | **CLEAN** |
| `30323192` | `10.1038/s41467-018-06523-4` | 2018 | *Nat Commun* | `US_China_collab` | `middle` | No | 1 | **CLEAN** |
| `41507536` | `10.1038/s43018-025-01100-3` | 2026 | *Nat Cancer* | `WHU_China` | `middle` | No | 19 | **CLEAN** (3 raw alerts rejected as `Concentration (μM)` ladder) |

### Key Verified Seed Findings (Calibrated Language)

1. **`10.1038/s41467-021-27609-6` (`MOESM7`, 73 sheets, `wb_total_formulas = 253`, target sheets `sheet_formulas = 0`)**:
   - Verbatim values from `Figure S2d` (`SK-N-BE2`, `MYCN`): `Ctrl` = `[1.028114, 1.057018, 0.920188]`, `EZH2 sh#1` = `[1.021012, 1.006956, 1.06437]`, `EZH2 sh#2` = `[0.937135, 0.807107, 0.892555]`.
   - Reused in `Figure S3a` (`SK-N-BE2`, `sg#1`/`sg#2` swapped) and again with exact `-0.2 / -0.1 / -0.2` shifts preserving 6 decimal places (`[0.737135, 0.707107, 0.692555]`) in `Figure S3a` (`SH-SY5Y`, `sg#1`) and `Figure S7a` (`Daudi` Burkitt lymphoma, `sg#2`).
   - Also confirmed in `Figure 2e`: `PRMT5` (`R9`: `[0.831238, 1.104454, 1.089249]` | `[0.345449, 0.371989, 0.348548]`) vs `ODC` (`R10`: `[0.831238, 1.104454, 1.089249]` | `[0.445449, 0.371989, 0.448548]`, exact `3/3` verbatim match in first triplet and exact `+0.1 / 0.0 / +0.1` shifts preserving 6 decimal places in second triplet).
   - Automated alert on `Figure S3c` (`=LOG(...,2)`) was verified against raw formulas and rejected as benign.
2. **`10.1038/s41467-024-46572-6` (`MOESM8`, 70 sheets, `wb_total_formulas = 437`, `figureS2f` `sheet_formulas = 0`)**:
   - All `12/12` rows of `'independently repeat-2'` (`D6:D17`, `NOX4`) match `'independently repeat-1'` (`C6:C17`) to `14–15` decimal places: exact identity at `0h` and `8h` (`ratio = 1.000000000000000`) and exact constant multipliers at `4h` (`0.81085121287157`) and `12h` (`0.80926101388307`).
   - Automated alerts on `figure5k` (`=COUNT/=AVERAGE/=STDEV/=CV%` PK summary) and `figureS2a` (`=H5/$I$3` normalization) were verified against raw headers/formulas and rejected as benign.

## 4. Hygiene & Verification
- Deliverables checked programmatically for `0` server-home path leaks and `0` raw email addresses.
- Note: Forensic audit identifies reproducible quantitative anomalies requiring investigation (not legal findings of intentional misconduct without raw instrument files and author responses).
