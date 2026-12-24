# Modality 3: Legal OA Image Forensics — Yihai Cao (曹义海)

- **Institution**: Karolinska Institutet, Stockholm, Sweden (`Rank 82`)
- **ORCID**: `0000-0003-1308-0065` | **OpenAlex**: `A5073365279`
- **Audit Date**: `2026-12-24`
- **Final Verdict**: **`0` confirmed L1 image duplication/manipulation hits, `0` confirmed L2 unpatched image-reuse hits** (`82/82 = 100.0%` clean on legally harvested PMC OA figures; `1` publisher/PMC deposit file-swap artifact noted separately).

## 1. Clean Corpus Denominators

| Metric | Count |
|---|---:|
| PubMed + EuropePMC candidate PMIDs checked | `640` |
| Strictly excluded by `ForeName` + affiliation disambiguation | `378` |
| Verified Yihai Cao works (`0` retracted) | `262` (`247` non-notice) |
| Legal PMC OA (`PMCID` non-notice, 2002–2026) attempted | `154` |
| Harvested from NCBI PMC OA S3 (`s3_figs` = `81`, `s3_pdf` = `1`) | **`82`** (`75` original research + `7` reviews with figures) |
| Skipped (`not_in_s3_oa` non-CC-BY manuscripts + `1` PDF fail) | `72` |
| Raw high-res figures harvested | `582` |
| Extracted sub-panels CV-screened (intra- & cross-paper) | **`3,515`** |

*Note*: OpenAlex free-tier IP daily budget returned HTTP `429` on R2 during Step 1; corpus was assembled authoritatively from PubMed `esearch`/`efetch` XML + EuropePMC with strict `ForeName`/affiliation disambiguation and exact `./PubmedData/ArticleIdList/ArticleId` PMCID locking.

## 2. Overseas Attribution & Author-Role Breakdown (`n = 82` Scanned Papers)

| Geography Bucket | Scanned Papers | Author Role | Scanned Papers |
|---|---:|---|---:|
| `Sweden_China_collab` | `56` | `middle` | `54` |
| `Sweden_EU_only` | `24` | `last_or_senior` | `26` |
| `China_no_Sweden_listed` | `1` | `first` | `2` |
| `other_intl` | `1` | | |

## 3. CV Screening Summary

- **Cross-paper CV screening** (`dhash` + rotation/flip + vectorized cosine `>= 0.87` + ORB/RANSAC + NCC): `925` candidate pairs checked → **`0` hits**.
- **Intra-paper CV screening**: `379` raw hits → `215` clean hits after removing publisher `_lrg` / S3 duplicate-file pairs across `32` unique papers.
- **High-res visual verification gate (`read_file`, `MediaResolution="high"`)**: `16` rendered evidence plates across `11` unique papers inspected directly. Every single candidate resolved cleanly as benign:
  - **Notable publisher/PMC deposit artifact (`NOT` author fraud)**: `PMC11982252` (*EMBO Molecular Medicine* 2025, `10.1038/s44321-025-00210-w`, `Sweden_EU_only`, `middle`) — Springer Nature/PMC S3 deposited byte-for-byte identical JPEGs under distinct XML figure labels (`Fig1_HTML.jpg` / `Fig2_HTML.jpg` both `122,740 bytes` for `Figure EV1` vs `Figure 1`; `Fig4_HTML.jpg` / `Fig7_HTML.jpg` both `197,762 bytes` for `Figure EV2` vs `Figure 4`). See `plates/YC-IMG-11_PMC11982252_PMC11982252.jpg` and `plates/YC-IMG-13_PMC11982252_PMC11982252.jpg`.
  - **All other inspected plates**: publisher S3 duplicate filenames (`PMC9236906` *Nat Metab* 2022, which also has an existing 2022 erratum; `PMC8653011`; `PMC8141733`), distinct zebrafish embryos sharing layout (`PMC8564439`, `PMC12964018`), chart/legend/axis templates (`PMC13655177`, `PMC7926252`, `PMC10861878`, `PMC12846826`), scRNA-seq t-SNE recolorings (`PMC8807987`), graphical abstract/ToC copy (`PMC7740089`), and single-channel vs merged fluorescence (`PMC7161290`, `PMC13189207`).

## 4. Existing PubMed `ErratumIn` Notices (NOT Counted as New Hits)

| PMID | PMCID | Year | Geography | Role | Erratum Reference |
|---|---|---:|---|---|---|
| `12730369` | `PMC156321` | `2003` | `Sweden_EU_only` | `last_or_senior` | *PNAS* 2007 Feb 13;104(7):2554 |
| `15192038` | — | `2004` | `Sweden_EU_only` | `last_or_senior` | *Circ Res* 2004 Nov 12;95(10):e83-4 |
| `15488757` | — | `2004` | `Sweden_EU_only` | `last_or_senior` | *Cancer Cell* 2006 Mar;9(3):239 |
| `24487586` | `PMC3934176` | `2014` | `other_intl` | `middle` | *J Clin Invest* 2025 Dec 1;135(23):e201379 |
| `27457520` | — | `2016` | `Sweden_EU_only` | `middle` | *Cancer Res* 2019 Oct 15;79(20):5458 |
| `28622289` | `PMC5520447` | `2017` | `Sweden_China_collab` | `middle` | *Cell Death Differ* 2017 Nov;24(11):1990 |
| `29305395` | `PMC5789413` | `2018` | `Sweden_China_collab` | `last_or_senior` | *J Exp Med* 2020 Sep 7;217(9):e2017101208112020c |
| `35760869` | `PMC9236906` | `2022` | `Sweden_China_collab` | `middle` | *Nat Metab* 2022 Oct;4(10):1421 |
