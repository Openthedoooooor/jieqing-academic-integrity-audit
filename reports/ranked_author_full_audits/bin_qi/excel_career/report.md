# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel OOXML Audit: Bin Qi (祁斌)

- **Canonical Name**: Bin Qi (祁斌)
- **ORCID**: `0000-0003-2261-1550`
- **OpenAlex ID**: `A5101737901`
- **Institution**: Yunnan University (Center for Life Sciences, School of Life Sciences)
- **Ranking Note**: Assigned prompt label Rank #28 (Batch 6); `author_ranking_batches_of_5.csv` lists `overall_rank=29, batch_number=5`.

---

## 1. Career Disambiguation Summary (`career_ledger.csv`)

| Metric | Count |
|---|---:|
| Raw merged candidates (OpenAlex + PubMed) | 250 |
| Homonyms purged (incl. OpenAlex `A5102908901` Qibin Sun, etc.) | 216 |
| **True disambiguated records (2010–2026)** | **34** |
| — Peer-reviewed articles / reviews / protocols | 24 |
| — `bioRxiv` preprints | 3 |
| — `eLife` peer-review Author Response records | 7 |
| Exact ORCID match (`0000-0003-2261-1550`) | **34 / 34 (100%)** |
| Authorship roles (all 34): first / last / penultimate / middle | 4 / 19 / 5 / 6 |

All 34 records belong unambiguously to Bin Qi across his PhD (*Arabidopsis* gravity/KNAT1/EIN2, 2010–2017/2021), postdoc (Min Han lab, *C. elegans*, 2017–2018), and independent PI group at Yunnan University (*C. elegans* host-microbe / nutrition / lysosomal biology, 2022–2026).

---

## 2. Official Notice Census (`official_notices.csv`)

- **Crossref checked**: `34 / 34` DOIs (+ PubMed XML `CommentsCorrectionsList` & `PublicationTypeList`).
- **Official Retractions**: **0**
- **Official Expressions of Concern (EOC)**: **0**
- **Official Author/Publisher Corrections / Errata / Corrigenda**: **0**
- **Benign version / preprint links logged**: **9** (5 PubMed `UpdateOf`/`UpdateIn` preprint↔published links + 4 Crossref `new_version` publisher links on `pbio.3004016` and `pbio.3003685`).

---

## 3. Legal OA Source Data Excel OOXML Audit (`excel_verdicts.json`)

**93 verified, valid OOXML `.xlsx` workbooks** (+ **1 legacy `.xls`**) across **7 papers** were downloaded from legal OA publisher CDNs and parsed directly from raw `xl/worksheets/*.xml`. Four `eLife` papers (46 `.xlsx` links listed on PMC) returned PMC HTML anti-bot stubs (`1.8 KB` / `21 KB`) and `elifesciences.org` HTTP `406`, and are excluded from clean-control counts as `UNAUDITED_PMC_HTML_STUB`.

| DOI | Year | Journal | Role | Valid `.xlsx` | Formulas | `kb6` hits | Verdict |
|---|---:|---|---|---:|---:|---:|---|
| `10.1371/journal.pbio.3004016` | 2026 | *PLoS Biology* | last\* | 6 | 2,970 | **55** | **CONFIRMED_PRIORITY_L1** (seed re-verified verbatim) |
| `10.1038/s41467-025-63712-8` | 2025 | *Nature Communications* | last\* | 19 | 1,594 | **25** | **CONFIRMED_PRIORITY_L1** (seed re-verified; nuance noted) |
| `10.1038/s41467-024-47530-y` | 2024 | *Nature Communications* | last\* | 14 | 12,759 | 0 | **CONFIRMED_PRIORITY_L1** (prior RT04 reproduced: 14 wbs, 12,759 formulas) |
| `10.1371/journal.pbio.3003685` | 2026 | *PLoS Biology* | penult.\* | 2 | 8,686 | 2 | **QUALIFIED_ALTERNATIVE_POSSIBLE** (re-verified verbatim) |
| `10.1038/s44321-026-00548-9` | 2026 | *EMBO Mol. Med.* | penult.\* | 33 (+1 `.xls`) | 75 | 3 | **CLEAN_CONTROL** (false-positive traps ruled out) |
| `10.1038/s41467-024-55013-3` | 2024 | *Nature Communications* | last\* | 15 | 597 | 1 | **CLEAN_CONTROL** (single hit is exact `37/81`) |
| `10.1038/ncomms13018` | 2016 | *Nature Communications* | middle | 4 | 20 | 1 | **CLEAN_CONTROL** (sorted ChIP/RNA-seq p/q-values) |

### Key Verbatim XML Verification Notes

1. **`10.1371/journal.pbio.3004016` (CONFIRMED L1 — Smoking Gun)**:
   - `pbio.3004016.s027.xlsx::Fig 7C` (`xl/worksheets/sheet34.xml`, workbook `formulas=1,473`, sheet `formulas=0`):
     - Rows `3–101` (`n=1..99`): genuine 15-digit high-precision floats (e.g., `B3=16.284692115234254`, `E3=52.655410780829897`).
     - Rows `102–152` (`n=100..150`): abrupt shift to blatant manual keyboard-walk sequences (`E102=34.567890120000001`, `E111=21.09876543`, `E112=58.432109760000003`, `E113=13.45678901`, `E115=29.876543210000001`, `E116=52.109876540000002`, `E117=44.321987649999997`, `E118=10.987654320000001`).
   - Additional `>=6`-digit sequential hits in the same workbook: `Fig 2E!B3=1.2345600000000001`, `Fig 2E!B25=1.2345699999999999`, `Fig 2G!B83=134.20987654320999`.
2. **`10.1038/s41467-025-63712-8` (CONFIRMED L1 seed — fair-attribution nuance)**:
   - All 6 prior RT06 `kb_runs` cells reproduced verbatim (`MOESM3::food vs no food up!I116`, `H157`; `MOESM4::SS vs NGM up!C279`, `D283`; `MOESM5::MS!K179`, `J230`).
   - However, `MOESM5::MS!R/S/T` duplicates are standard MaxQuant peptide counts, and the 4–6 digit substrings lie inside large omics/proteomics tables rather than an isolated manual row-block like `pbio.3004016::Fig 7C`.
3. **`10.1038/s41467-024-47530-y` (CONFIRMED L1 seed — prior RT04 inventory matched)**:
   - Exact match to RT04 workbook count (`14` valid `.xlsx` files from `41467_2024_47530_MOESM4_ESM.zip`) and `total_formulas=12,759`.
   - Under our strict filter, `0` `kb6` hits / `0` non-formula `exact_dup` / `0` `midpoints` / `0` `formula_gaps`.
4. **`10.1371/journal.pbio.3003685` (QUALIFIED)**:
   - `pbio.3003685.s011.xlsx::Fig.1E!E5:E10` (`LB`) == `Fig.2C!B5:B10` (`LB-K12`): identical block `[21.708, 13.743, 21.239, 19.512, 19.978, 17.592]`. Legitimate reuse of a shared wild-type LB control cohort is plausible.
   - `S9B.Fig!N17:N24` (`Mean Diff.`) shows an exact `+1.00` sequence (`22.27..29.27`), likely an accidental Excel drag-fill artifact.

### Clean Controls Summary
- **Non-seed, non-qualified valid Excel controls**: **`3 / 3`** clean (`s44321-026-00548-9`, `s41467-024-55013-3`, `ncomms13018`).
- **Overall valid Excel controls**: **`3 / 7`** clean (`3` confirmed L1 seeds, `1` qualified Excel seed, `3` clean controls).
- **New L1 Excel papers discovered beyond seeds**: **0**.
