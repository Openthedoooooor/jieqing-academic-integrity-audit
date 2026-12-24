# Modality 1 Audit Report — Rank 106: Hao Wang (NCNST, CAS)

- **ORCID**: `0000-0002-1961-0787`
- **OpenAlex**: `A5100446107` (verified ORCID link; raw works list **not** ingested due to homonym firewall & HTTP 429 API budget limit)
- **Institution**: National Center for Nanoscience and Technology (NCNST), CAS Key Laboratory for Biomedical Effects of Nanomaterials and Nanosafety, Beijing (historical postdoc labs: UCLA Hsian-Rong Tseng, Würzburg Frank Würthner)
- **Seed DOIs**: `10.1038/s41467-023-44665-2` (PMID `38212623`, `PMC10784468`); `10.1038/s41565-026-02355-2` (PMID `43173258`)

---

## 1. Full-Career Disambiguation & Extreme Homonym Firewall

| Metric | Count |
|---|---:|
| Raw PubMed NCNST candidates probed | 518 |
| Purged homonyms (`NO_ORCID_NO_NCNST_AFFIL`: 278; unrelated engineering/CS: 7) | **285** |
| Added via EuropePMC `AUTHORID:"0000-0002-1961-0787"` | +2 (117 total matched; enriched PMCIDs) |
| Added via verified historical labs (Tseng UCLA / Würthner Würzburg, exact `Hao Wang`) | +19 (23 total exact matches) |
| **Final Verified Career Ledger** | **254** (253 DOI, 254 PMID, 48 PMCID) |
| Role breakdown | `LAST`: 142, `MIDDLE`: 101, `FIRST`: 4, `UNKNOWN`: 7 |
| High-yield publishers | Nature Portfolio (`10.1038/*`): **15**; Wiley (`10.1002/*`): **79**; AAAS/Science (`10.1126/*`): **4** |

Note: Homonym `10.1038/s41419-026-09231-w` (*Cell Death Dis* 2026, The First Affiliated Hospital, Hao Wang; Lian-Sheng Wang) was confirmed unrelated and excluded.

---

## 2. Official Notices Audit (All 254 Verified Papers)

- **DOIs checked via Crossref**: `253` | **PMIDs checked via PubMed XML**: `254`
- **Retractions / Withdrawals**: **0**
- **Expressions of Concern**: **0**
- **Verified Erratum Pairs**: **1**
  - Parent: `10.1021/acsnano.1c00772` (PMID `33957753`, 2021, *ACS Nano*, *"Hybrid Plasmonic Nanodumbbells Engineering for Multi-Intensified Second Near-Infrared Light Induced Photodynamic Therapy."*) — Hao Wang NCNST affiliation verified directly in PubMed XML.
  - Erratum: `10.1021/acsnano.1c04929` (PMID `34142797`, 2021, *ACS Nano* 15(7):12451).
  - Note: Crossref `updated-by` returned `None` on this DOI; the erratum link was caught via PubMed XML `CommentsCorrectionsList`.

---

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP Gate)

- **Harvest source**: Official **PMC OA AWS S3 Open Data** (`pmc-oa-opendata.s3.amazonaws.com`) across **48 verified PMCIDs**.
- **Publisher CDN note**: `www.nature.com` and `static-content.springer.com` returned `HTTP 502` from the R2 SIN CDN edge during harvest. No paywall, Cloudflare, or anti-bot bypass was attempted.
- **Complete Excel papers downloaded & scanned**: **3 papers / 55 Excel workbooks** (`PMC10784468`: 53 `.xlsx`; `PMC8776730`: 1 `.xlsx`; `PMC9363434`: 1 `.xls`).
- **Clean denominator**: **1/3 CLEAN** (`10.1038/s41467-022-32474-y` / `PMC9363434` — 27-sheet 3.4 MB `.xls`; only alert was `Fig.S21` `C1` vs `C12` shared dilution x-axis `[0, 1, 2, 4, 8, 0]`).

### A. Seed Papers Status
1. **`10.1038/s41467-023-44665-2`** (PMID `38212623`, `PMC10784468`, *Nat Commun* 2024) — **REPRODUCED FROM RAW OOXML (`🔴 Priority Investigation`)**
   - Unpacked all `53` `.xlsx` files from the complete `23.7 MB` `41467_2023_44665_MOESM4_ESM.zip`.
   - **`Figure_2m.xlsx` `C2 (Fnorm (‰))`** vs **`Supplementary_Figure_19.xlsx` `C2 (Fnorm (‰))`**, rows 3–18 (`0` XML `<f>` formulas in both workbooks):
     - **15/16 rows** differ by exact integers (`+7, +4, -6, -10, -4, 0, -3, 0, 0, 0, +5, +1, -3, -1, -5`) preserving all **7 decimal places** of the MST instrument output (e.g., `946.1881151` vs `953.1881151`; `945.9912992` vs `949.9912992`; `948.0835449` vs `942.0835449`).
     - **Row 17** differs by exact **`-7.0600000`** (`940.4919931` vs `933.4319931`), preserving the last 5 decimal places.
   - Live status: **UNRETRACTED**.
2. **`10.1038/s41565-026-02355-2`** (PMID `43173258`, *Nat Nanotechnol* 2026) — **Prior Master Ledger Confirmed; Not Re-Fetchable (`HTTP 502`)**
   - Confirmed in `live_unique_l1_papers_master.csv` (`cluster_C95_cmu_tmu_ncnst_xiangya1`). No PMCID assigned yet; Springer CDN returned `HTTP 502`. Live Crossref status: **UNRETRACTED**.

### B. Net-New Verified Anomaly (`0%` FP Gate Passed)
- **`10.1038/s41467-021-27932-y`** (PMID `35058435`, `PMC8776730`, *Nat Commun* 2022) — **`🔴 Priority Investigation` (NOT in `live_unique_l1_papers_master.csv`)**
  - Title: *"A bioactivated in vivo assembly nanotechnology fabricated NIR probe for small pancreatic tumor intraoperative imaging."*
  - Authorship (PubMed XML): `#1/10` Han Ren, `#2/10` Xiang-Zhong Zeng, `#8/10` Wan-Hai Xu, **`#9/10` Hao Wang (NCNST, co-senior position)**, `#10/10` Li-Li Li (NCNST).
  - Workbook: `41467_2021_27932_MOESM4_ESM.xlsx` (`24` sheets; `workbook_total_formulas = 240`, **`fig 4b` sheet formulas = `0`**).
  - Finding (`exact_block_copy`): Sheet `fig 4b`, **`C7 (M5+FAP)`** vs **`C8 (M5)`**, rows `3–3603` (`5.0` to `35.0 min`): **`3,601 / 3,601` (100.00%) consecutive HPLC chromatogram detector values are bit-for-bit identical** (`0` differing rows, spanning baseline fluctuations `2554, 2551, 2544, 2535, 2526, 2520, 2516, 2518...` up to `77357`).
  - Paper claim: *"after incubation of FAP-α with M5, there was no change of the retention peak, which double confirmed that the GPA was the FAP-α specific recognized sequence."* Two independent HPLC runs (one containing 50 μM FAP-α + 1 mg/mL BSA buffer) cannot yield zero detector difference across 3,601/3,601 ticks.
  - Benign alerts rejected inside the same workbook: shared `time | min` x-axes, `Fig S25` zero baselines, and shared `R-M3` reference curve (`C4` vs `C9`).
  - Live status: **UNRETRACTED** (`CommentsCorrections: []`, Crossref `updated-by: None`).

---

## 4. Calibrated Interpretation & Next Steps

These findings represent reproducible quantitative anomalies meeting **Priority Investigation** criteria based on legally accessible OA artifacts; definitive determination requires raw instrument files and author responses. Given HTTP 502 on Springer CDN during this run, re-checking the remaining Nature Portfolio papers (`10.1038/*`) once CDN recovers is recommended.
