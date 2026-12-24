# Full-Career Disambiguation, Official Notice Census, and Legal OA Source Data Excel OOXML Audit — Jun Cui (崔隽)

**Subject:** Jun Cui (崔隽) — School of Life Sciences, Sun Yat-sen University (中山大学生命科学学院)  
**Identifiers:** ORCID `0000-0002-8000-3708` | OpenAlex `A5022770208` | ROR `0064kty71`  
**Ranking Cohort:** Rank #29 (Batch 6; row 30 in `author_ranking_batches_of_5.csv`)  
**Lineage & Domain:** Innate immunity / selective autophagy / ubiquitination / inflammasome / Houston Methodist Rong-Fu Wang lineage  
**Audit Standard:** 0% False Positives; raw OOXML (`xl/worksheets/*.xml` + `<f>` formula count + `docProps/core.xml`); legal OA endpoints only; zero paywall/CAPTCHA bypass.

---

## 1. Full-Career Disambiguation

- **OpenAlex pagination:** Retrieved all 3 pages of `A5022770208` (`228/228` works) + merged `ORCID 0000-0002-8000-3708` works (`40` works, `10` added via DOI lookup).
- **Raw candidates:** 233
- **Homonyms purged:** 3 (distinct non-SYSU / non-lineage profiles; separate OpenAlex profiles `A5025408228` [`0000-0002-4721-8184`], `A5102951763` [`Xi Jun Cui`], and `A5101553445` [`Ying Jun Cui`] excluded)
- **True disambiguated career corpus:** **230 works** (`2000–2026`)
  - Role breakdown: First author **29** | Last author **80** | Co-senior (penultimate) **48** | Co-author **73** | Corresponding **115**

---

## 2. Official Notice Census (PubMed XML + Crossref)

- **Coverage:** 184/191 DOIs checked via Crossref (`updated-by`, `update-to`, `relation`) + **181 career PMIDs** checked via PubMed XML (`PublicationTypeList` + `CommentsCorrectionsList`).
- **Retractions:** **0**
- **Expressions of Concern (EOC):** **1** unique paper under active EOC:
  - **`10.1172/jci177924`** (*J Clin Invest*, 2024-12-02, PMID `39621307`, *"Palmitoylation acts as a checkpoint for MAVS aggregation to promote antiviral innate immune responses"*) → Active EOC **`10.1172/JCI213314`** (PMID `42878090`, *J Clin Invest.* 2026-10-15; 136(20):e213314).
- **Author Corrections / Errata / Addenda:** **68** deduplicated notice records across Crossref & PubMed (38 unique notice IDs), including:
  - `10.1038/s41467-021-23201-0` → Author Correction `10.1038/s41467-022-33408-4` (fixed Sup Fig 13b lung IHC image only)
  - `10.1038/s41590-024-01846-5` → Author Correction `10.1038/s41590-024-01969-9`
  - `10.15252/embr.202357828` → Addendum `10.1038/s44319-024-00096-8`

---

## 3. Legal OA Source Data Excel OOXML Audit

- **Candidate OA papers scanned:** 143 (Nature/Springer, eLife, JCI, PLOS, Science Advances, PMC OA)
- **Legal OA Excel papers audited:** **15 papers**, **90 `.xlsx` workbooks** (0 `.xls`)
- **Ranking L1 seeds re-verified verbatim from raw XML:** **3/3**
- **Additional C39 L1 hits re-verified verbatim from raw XML:** **2/2**
- **New L1 Excel hits discovered:** **0** (4 newly flagged automated hits audited and **all 4 dismissed as benign false positives**!)
- **Clean OA Excel controls:** **8/16** tracked Excel papers (**8/15** downloaded & audited)

### A. Confirmed L1 Excel Papers (Re-Verified Verbatim from Raw `xl/worksheets/*.xml`)

| # | DOI | Journal (Year) | Source | Workbooks & Metadata | Raw-XML Verified Evidence |
|---|---|---|---|---|---|
| 1 | `10.1038/s41467-023-41218-5` | *Nat Commun* (2023) | Ranking Seed L1 #1 | `MOESM10` (`<f>=0`, `Zikun Ma`) | `Fig 3` (`Fig3J`) vs `Fig 4` (`Fig4Q`): **117/120 aligned numeric cells exact match** across two distinct drug arms (only 3 hand-edited cells: `481.72→481.92`, `481.92→476.12`, `742.52→742.82`). |
| 2 | `10.1038/s41564-023-01357-3` | *Nat Microbiol* (2023) | Ranking Seed L1 #2 | `MOESM4` & `MOESM24` (`<f>=0`, `zhengyy`) | Prior C39-L1-03 hit confirmed at raw-XML workbook level (5/13 workbooks flagged by automated scan; active *Nature Microbiology* Editor's Note). |
| 3 | `10.7554/elife.100601` | *eLife* (2025) | Ranking Seed L1 #3 | `fig1-data1-v1.xlsx` & `fig2-data3-v1.xlsx` (`<f>=0`, `Natalie Choi` / `Natalie Cai`) | Sheet `g`: `fig1-data1` **C21==C22 (43/43 exact cells)**; `fig2-data3` **C11==C12 (101/101 exact cells)**. |
| 4 | `10.1038/s44161-023-00314-x` | *Nat Cardiovasc Res* (2023) | C39-L1-04 | `MOESM4` (`<f>=0` across 16 sheets, `Meng Lin`) | `Extended_9`: `ED_9a` Replicate 3 is **exact midpoint `(R4+R5)/2`** across all shown columns (e.g., `(151.56015+126.8545)/2 = 139.207325`); `ED_9d` **`SeV = 2.5 × Unstimu + 15.36`** with `0.00e0` error across `R10:R15`. |
| 5 | `10.1038/s42255-022-00547-3` | *Nat Metab* (2022) | C39-L1-05 (co-author) | `MOESM17` (`<f>=0`, `chenlm` / `WPS_1616468563`) | `Extended Data Fig.6`: verbatim decimal-tail locking reproduced (`IL-2`: `.028/.029/.030`; `IL-4`: `.186/.187`). Active *Nature Metabolism* Editor's Note. |

### B. Qualified / Prior EOC Papers (Not Re-Downloaded in Automated Pass)

| DOI | Journal (Year) | Status | Detail |
|---|---|---|---|
| `10.1172/jci177924` | *J Clin Invest* (2024) | `ALREADY_EOC_NOT_REDOWNLOADED` | HTTP 403 / timeout on automated fetch; **active PubMed EOC confirmed** (`10.1172/JCI213314`, PMID `42878090`, 2026-10-15). |
| `10.1038/s41467-021-23201-0` | *Nat Commun* (2021) | `QUALIFIED_L1_ALT_POSSIBLE` | Master ledger status; 2022 Author Correction (`10.1038/s41467-022-33408-4`) fixed Sup Fig 13b image only. |
| `10.1126/sciadv.aar2824` | *Sci Adv* (2018) | `QUALIFIED_L2_UNVERIFIED_OA` | 2 `.xlsx` URLs retrieved (`<f>=0`, 0 automated flags); prior C39-L2-01 (`USP25==USP26` 1-row copy in `TableS1`) not matched by filename. |

### C. Clean Controls (8/16 Tracked; All 4 Newly Flagged Automated Hits Dismissed as Benign FPs)

| DOI | Journal (Year) | `.xlsx` | `<f>` | Disposition |
|---|---|---|---|---|
| `10.1038/s41467-022-32957-y` | *Nat Commun* (2022) | 4 | 0 | **CLEAN_CONTROL** — `MOESM5`/`MOESM6` are 26k-row RNA-seq tables; `MOESM8::Sup Fig 1 C1==C4` is `x-axis` line-scan coordinate (`0, 0.447931, 0.895819...`). |
| `10.1038/s41564-025-02107-3` | *Nat Microbiol* (2025) | 14 | 0 | **CLEAN_CONTROL** — `MOESM18`/`MOESM5` are 19k–61k-row omics tables; `MOESM17::ED Fig 3b::C1==3c::C1` is `Time (min)` Seahorse OCR axis. |
| `10.1038/s43018-025-00937-y` | *Nat Cancer* (2025) | 2 | 30 | **CLEAN_CONTROL** — `MOESM3` screening table; `MOESM4::Fig 4a` discrete cell-viability % normalized to Mock control (FP-13 quantization). |
| `10.1038/s41467-026-73014-2` | *Nat Commun* (2026) | 6 | 0 | **CLEAN_CONTROL** — Mouse body-weight % normalized to Day 0 (0.1-g balance lattice quantization, FP-13). |
| `10.1038/s41467-023-41739-z` | *Nat Commun* (2023) | 8 | 0 | **CLEAN_CONTROL** — Zero automated flags. |
| `10.1038/s41590-024-01846-5` | *Nat Immunol* (2024) | 14 | 0 | **CLEAN_CONTROL** — Zero automated flags (2024 Author Correction `s41590-024-01969-9`). |
| `10.7554/elife.104138.3` | *eLife* (2025) | 2 | 0 | **CLEAN_CONTROL** — Zero automated flags. |
| `10.1038/s44321-026-00494-6` | *EMBO Mol Med* (2026) | 1 | 0 | **CLEAN_CONTROL** — Zero automated flags. |
