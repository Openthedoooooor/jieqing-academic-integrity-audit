# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Xiaochun Bai (白晓春)

- **ORCID**: `0000-0001-9631-4781`
- **Institution**: Southern Medical University / Third Affiliated Hospital of Southern Medical University
- **Verified OpenAlex IDs**: `A5100636559`, `A5114030385` (`A5103126019` strictly excluded due to different ORCID `0000-0001-9087-1376`)
- **Ranking Seed**: #1 ranked unaudited author (`11` seed confirmed L1s: `10` Source Data Excel + `1` Primer/shRNA BLAST)

## 1. Full-Career Disambiguation Summary

| Metric | Value |
|---|---:|
| Raw candidates (OpenAlex + PubMed) | 472 |
| Notice records separated | 22 |
| Homonyms purged | 177 |
| eLife peer-review/version duplicates removed | 9 |
| **Deduplicated true career corpus (`n`)** | **264** (2001-2026) |
| First author | 8 (incl. 3 also corr) |
| Last and corresponding | 76 |
| Last (not flagged corr) | 14 |
| Corresponding (non-last) | 70 |
| Total last or corresponding | 163 |
| Middle author | 96 |
| Seed confirmed L1 DOIs resolved | **11 / 11** |

## 2. Official Notices Census (100% PubMed + Crossref)

- Checked **264** disambiguated career papers (**239** PMIDs, **264** DOIs): **15** unique papers carry official notices (**19** notice records).
- **1 Retraction** (`last_and_corr`): `10.1016/j.ymthe.2016.12.020` (*Molecular Therapy* 2017) — retracted via `10.1016/j.ymthe.2025.07.035` (2025-Jul-30).
- **1 Expression of Concern** (`middle`): `10.1302/2046-3758.144.bjr-2024-0327.r1` (*Bone & Joint Research* 2025) — EOC `10.1302/2046-3758.151.bjr-2026-00002` (2026-Jan-23) citing α-Tubulin WB duplications/overlaps (Fig. 6a/6b vs Fig. 4m) and statistical graph duplication (Fig. 6b vs 6d).
- **13 Corrected papers (16 correction notices)** — including 3 doubly corrected papers: `10.1038/s41413-018-0041-8` (*Bone Res* 2019, 2019 & 2025 corrections unrelated to primer L1s), `10.1038/s43587-022-00285-x` (*Nature Aging* 2022, 2023 & 2026 corrections not covering MOESM9 Fig. 5j/5o or MOESM7 Fig. 3f/3p), and `10.1093/biolre/ioac104` (*Biol Reprod* 2022, 2023 & 2025 corrections). Full table in [official_notices.csv](official_notices.csv).

## 3. Legal OA Source Data Excel Forensics (Raw OOXML)

- **Deduplicated OA Excel papers audited**: **22** (**113** unique workbooks; **115** career OA candidates probed).
- **Confirmed Source Data Excel anomalies in career**: **14** unique papers (**13** L1 + **1** L2) — comprising **all 10 seed Excel L1s** plus **4 additional confirmed C18-SMU hits** not listed in the 11-seed tally (`10.1038/s43587-022-00285-x`, `10.1038/s41467-019-14186-y`, `10.7554/elife.87935`, `10.7554/elife.89613`). Combined with the 1 seed Primer/shRNA BLAST L1 (`10.1038/s41413-018-0041-8`), Xiaochun Bai's career holds **15 unique confirmed L1/L2 papers**.
- **Clean OA Excel controls**: **`8/22`** deduplicated OA Excel papers clean (`8/22 = 36.4%` clean after 0%-FP clearing of 2 benign scanner alerts).
- **New unflagged L1s discovered**: **0** (2 raw scanner alerts thoroughly inspected and cleared as 0%-FP benign: `10.1038/s41556-023-01232-7` complementary `x - 1.0` ratios; `10.1038/s41467-025-63551-7` 3-decimal IEEE 754 float artifact).

### Confirmed Excel Anomalies Table (`14` papers, verbatim raw OOXML)

| DOI | Year | Journal | Role (pos) | Tag | Tier | Notices | WB `<f>` / Target | Pattern |
|---|---:|---|---|---|---|---|---|---|
| `10.1038/s41467-021-26302-y` | 2021 | Nature communications | last_and_corr (18/18) | seed | CONFIRMED_PRIORITY_L1 | CORRECTION:10.1038/s41467-025-61622-3 | wb=0 | Prior RT03/ADV-18 confirmed Source Data Excel L1; Author Correction 10.1038/s41467-025-61622-3 exists. Downloa... |
| `10.1038/s41467-023-41858-7` | 2023 | Nature communications | corr (11/12) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | 40/40 cross-experiment table cloning with small manual jitter between S-Fig 10a (B3:U4) and S-Fig 10e (B13:U14... |
| `10.1038/s41467-025-60474-1` | 2025 | Nature communications | corr (17/18) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | Multi-figure exact constant offsets (Fig4!H59:H68 -> Fig7!H4:H13 exact +10.0; Fig1!B82:B87 -> FigS5!B4:B9 exac... |
| `10.1038/s41467-026-68399-z` | 2026 | Nature communications | corr (15/16) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | Prior C18-SMU-L1-10/RT06 confirmed: Supp Fig 10g 2-row shifted 9-decimal exact splicing in both IL-36Ra fl/fl ... |
| `10.1038/s41467-026-78662-y` | 2026 | Nature communications | corr (15/17) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | Supp Fig 4!M39:O44 (IL-1β) vs M69:O74 (IL-4): 12/18 cells exact 2.0000000000x scaling across distinct cytokine... |
| `10.1038/s41593-026-02422-w` | 2026 | Nature neuroscience | last_and_corr (17/17) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | ED Fig 3!B3:D18 (MAP2 IF) vs G3:I18 (Nissl count): 39/46 cells preserve exact 3-decimal tails with integer-onl... |
| `10.1038/s43587-021-00165-w` | 2022 | Nature aging | corr (13/15) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | Fig 3t!L3:L25 (Runx2 Cq) vs R3:R25 (COL10A1 Cq): 15/23 identical to 15 sig figs + 8/23 exact +1.0/+0.3/+0.7 ta... |
| `10.1371/journal.pbio.3002961` | 2025 | PLoS biology | corr (12/13) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | Prior C18-SMU-L1-02/ADV-16 reproduced from pbio.3002961.s010.xlsx: figS7I!E4:E13->G4:G13 exact +29.31630 (10/1... |
| `10.7554/elife.81792` | 2023 | eLife | corr (12/13) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | Prior C18-SMU-L1-06/RT08 confirmed: Fig 5k/5l and Fig 6b/6c/6i/6j exact constant-multiplier scaling across gen... |
| `10.7554/elife.89912` | 2024 | eLife | last_and_corr (14/14) | seed | CONFIRMED_PRIORITY_L1 | None | wb=0 | Fig 2E!I4:N4 (128.0209..139.5163) vs Fig 2I!J5:O5 (76.8125..83.70975): exact 0.600000x constant-multiplier sca... |
| `10.1038/s43587-022-00285-x` | 2022 | Nature aging | middle (12/14) | add'l C18 | CONFIRMED_PRIORITY_L1 | CORRECTION:10.1038/s43587-023-00458-2; CORRECTION:10.1038/s43587-026-01199-8 | wb=0 | MOESM9 Fig 5j (Csta) vs Fig 5o (P1NP): 4-dec tail-preserving leading-digit fabrication (0.3952->31.3952, 0.351... |
| `10.1038/s41467-019-14186-y` | 2020 | Nature communications | middle (4/15) | add'l C18 | CONFIRMED_PRIORITY_L1 | None | wb=3146 | MOESM3 Fig 1d!N26:N30 (20.4139046538102..) vs N82:N86 (20.6615636538102..): exact 13-decimal offset +0.247659 ... |
| `10.7554/elife.87935` | 2024 | eLife | corr (16/17) | add'l C18 | CONFIRMED_PRIORITY_L1 | None | wb=0 | elife-87935-fig1-data2.xlsx Fig1!B29:E29 (0, 517.6536, 579.3021, 492.7734) == B34:E34 verbatim clone across di... |
| `10.7554/elife.89613` | 2024 | eLife | corr (12/13) | add'l C18 | CONFIRMED_L2_SOURCE_DATA_DUP | None | wb=NA | Prior C18-SMU-L2-01 confirmed: Figure_2_Source_Data_1.xlsx B7:M10 (A549 CCK-8) == B17:M20 (NCI-H23 CCK-8), 48/... |

### Clean OA Excel Controls (`k/n`)

`10.1038/s41388-023-02874-5`, `10.1038/s41413-024-00357-1`, `10.1038/s41422-025-01206-4`, `10.1038/s41467-020-19255-1`, `10.1038/s41467-025-63551-7`, `10.1038/s41556-023-01232-7`, `10.1038/s42003-021-01950-4`, `10.1038/s42003-026-10753-4`

> **Forensic Calibration Note**: All findings establish reproducible quantitative anomalies and investigation priority tiers based on legally accessible OA Source Data OOXML and API-locked bibliographic metadata. No claim of intentional fraud is made without access to original laboratory notebooks, raw instrument files, and author responses.

## Deliverables
- `career_ledger.csv`
- `official_notices.csv`
- `excel_verdicts.json`
- `summary.json`
- `report.md`
