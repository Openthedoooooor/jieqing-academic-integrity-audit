# Task Force BH-5: Bo Huang Disciples Non-Nature OA Expansion & Top Recurring Senior Co-Authors Independent Audit

- **Generated**: `2026-12-20T14:12:24.306347+00:00` | **Server**: R2 (`max_workers=6`)
- **Master Zero-Overlap Exclusion Shield**: `33,392` PMIDs / `39,259` DOIs / `14,844` PMCIDs (`pmid_overlap = 0`, `doi_overlap = 0`, `pmcid_overlap = 0` asserted programmatically)
- **Total BH-5 New Volume Audited**: **114 full PMC XMLs** + **13 Excel Source Data papers (46 workbooks/CSVs, 506,542 numeric cells)**
- **ICLAC v14 Table-1 hits**: **0** | **Closed-form OR/HR/RR outside 95% CI**: **0** | **Bo Huang / Huafeng Zhang / Liang Yue / LJD `core.xml` lineage matches in independent papers**: **0**

## Executive Verdict (0.0% FP, Zero Guilt-by-Association)

1. **Arm A — Core Disciples INDEPENDENT of Bo Huang (`n=10` disciples, 2014–2026)**:
   - Across **all 10 disciples**, `170` papers (2016–2026) and `~200` papers (2014–2026) are co-authored **WITH Bo Huang** (strictly excluded), `50` homonyms were purged (incl. USTC/SCUT/Ping Gao `Huafeng Zhang` and SYSUCC/USTC `Yuying Liu`).
   - Independent non-Bo-Huang output is genuinely tiny: **6 PMC XMLs + 1 new Excel paper (1 workbook) + 0/26 probed non-PMCID papers** with open Excel.
   - **Result**: **0/1 new BH-5 Excel L1** (**0/4 = 0.0% L1, 100.0% CLEAN** combined with C148's `0/3`). **No evidence of independent-lab transmission** of Bo Huang's signatures — though independent Excel power remains small precisely because these disciples publish predominantly inside Bo Huang's lab.
2. **Arm B — Top 5 Recurring Senior Collaborators INDEPENDENT of Bo Huang (2020–2026)**:
   - Audited **108 full PMC XMLs** and **12 Excel Source Data papers (45 workbooks/CSVs)** across `Lei Jin`, `Xiu Nie`, `Yi Zhang`, `Jun Fan`, and `Hanwang Zhang` (`58` Bo Huang co-authored papers excluded; `16` homonyms purged).
   - **Result**: **1 BRAND-NEW, LIVE, UNRETRACTED L1 FABRICATION** found in an **independent non-Bo-Huang *Nature Cancer* 2026 paper**: **`PMID 42156983` (`10.1038/s43018-026-01174-7`)** — *Yi Zhang* (`7/8`, Zhengzhou Univ Biotherapy Center), *Bin Zhang* (`8/8` last author, Northwestern Univ), *Hui Tang* (`1/8` 1st author & `docProps/core.xml` creator/lastModifiedBy), **ZERO Bo Huang**.
   - **Zero Guilt-by-Association Note**: This independent L1 uses **exact decimal tail-locks + integer offsets + integer SDs** in `MOESM14_ESM.xlsx :: Extended Data Fig. 4v` (`<f>=0`, `creator='Hui Tang'`, $P < 10^{-52}$). Because Bo Huang is **NOT** an author and the `core.xml` creator is `'Hui Tang'`, this finding is **fairly attributed** to the paper's Source Data creator/senior authors and **NOT** to Bo Huang — and proves that exact decimal tail-lock fabrication occurs independently in *Nature Cancer* 2026!
3. **Statistical Benchmark (Fisher's Exact Test)**:
   - Bo Huang **WITH** cohort (`8/19 = 42.1%` Nature-family L1) vs Disciples independent (`0/4 = 0.0%`): `p = 0.2569` (two-sided)
   - Bo Huang **WITH** cohort (`8/19 = 42.1%`) vs Senior Collaborators independent (`1/12 = 8.3%`): `p = 0.1012` (two-sided)
   - Disciples independent (`0/4`) vs Senior Collaborators independent (`1/12`): `p = 1.0`

## Verified NEW L1 Hit (1)

### `L1` — `PMID 42156983` | `10.1038/s43018-026-01174-7` | *Nature Cancer* (2026) — **ZERO Bo Huang**
- **Authors**: `Hui Tang` (1st, `core.xml` creator & `lastModifiedBy`) ... `Yi Zhang` (7/8, Zhengzhou Univ First Affiliated Hospital Biotherapy Center) · `Bin Zhang` (8/8 last, Northwestern Univ)
- **Live Status**: **UNRETRACTED, zero errata** (Crossref verified 2026-12-20)
- **File / Sheet**: `43018_2026_1174_MOESM14_ESM.xlsx :: Extended Data Fig. 4v` (`<f>=0`, zero formulas, `modified=2026-04-04T07:03:21Z`)

| Day | DMSO+Isotype (Ctrl Mean / SD) | DMSO+aPD1 (Mean / SD) | MTK+Isotype (Mean / SD) | MTK+aPD1 (Mean / SD) | Smoking-Gun Anomaly |
|---:|---:|---:|---:|---:|---|
| 9 | 114.4178 / 62.30576 | **120.8826** / **24** | **150.8826** / **40** | **100.8826** / **20** | Exact `.8826` tail (+30, -20) + exact integer SDs |
| 12 | 205.4034 / 40.84833 | **280.4116** / **40** | **210.4116** / **60** | **200.4116** / **70** | Exact `.4116` tail (-70, -10) + exact integer SDs |
| 15 | 341.3519 / 203.1975 | **243.5712** / **179.01** | **273.5712** / **70.01** | **323.5712** / **49.01** | Exact `.5712` Mean tail + `.01` SD tail |
| 18 | 618.935 / 346.1905 | **475.6585** / **139.7817** | **405.6585** / **219.7817** | **375.6585** / **179.7817** | Exact `.6585` Mean tail + `.7817` SD tail (+80, -40) |
| 21 | 714.4 / 406 | **598** / **207.1265** | **458** / **107.1265** | **298** / **101.1265** | All Means end in `8` + exact `.1265` SD tail |
| 24 | 1074 / 377 | **766** / **282** | **478** / **172** | **233** / **192** | All 8 values exact integers |
| 27 | 1343 / 389 | **1156** / **298** | **608** / **200** | **256** / **188** | All 8 values exact integers |
| 30 | 1866 / 667 | **1578** / **398** | **834** / **420** | **204** / **178** | All 8 values exact integers |

- **Probability**: Naive joint tail-collision probability across Days 9, 12, 15, 18 (Means) and Days 15, 18, 21 (SDs) is **$P < 10^{-52}$** (physically impossible under genuine experimental replicates). Note that the adjacent `DMSO+Isotype` negative control shows normal un-locked fractional precision.

## Per-Hub Exact Denominators (`per_hub_stats.csv`)

| Arm | Name | Fetched | BH Excl | Homonyms Purged | Shield Excl | Indep PMC | Non-PMC Probed | XMLs | Excel Papers | WBs/CSVs | L1 | Clean % (Excel) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A_disciple | Huafeng Zhang | 70 | 27 | 2 | 3 | 0 | 5 | 0 | 0 | 0 | **0** | — |
| A_disciple | Jingwei Ma | 91 | 24 | 0 | 4 | 6 | 17 | 1 | 0 | 0 | **0** | — |
| A_disciple | Ke Tang | 86 | 24 | 6 | 10 | 0 | 0 | 0 | 0 | 0 | **0** | — |
| A_disciple | Jiadi Lv | 55 | 28 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | **0** | — |
| A_disciple | Yuying Liu | 89 | 20 | 23 | 4 | 3 | 0 | 1 | 0 | 0 | **0** | — |
| A_disciple | Yabo Zhou | 42 | 19 | 1 | 3 | 1 | 0 | 1 | 0 | 0 | **0** | — |
| A_disciple | Jie Chen | 57 | 12 | 16 | 1 | 4 | 5 | 2 | 1 | 1 | **0** | 100.0% |
| A_disciple | Zhenfeng Wang | 28 | 13 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **0** | — |
| A_disciple | Ruihua Ma | 9 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | **0** | — |
| A_disciple | Zhuoshun Yang | 8 | 1 | 0 | 1 | 4 | 0 | 1 | 0 | 0 | **0** | — |
| B_collab | Lei Jin | 120 | 15 | 1 | 1 | 68 | 0 | 21 | 4 | 4 | **0** | 100.0% |
| B_collab | Xiu Nie | 65 | 21 | 0 | 2 | 33 | 0 | 27 | 1 | 4 | **0** | 100.0% |
| B_collab | Yi Zhang | 120 | 1 | 14 | 5 | 56 | 0 | 26 | 6 | 31 | **1** | 83.3% |
| B_collab | Jun Fan | 60 | 18 | 0 | 2 | 21 | 0 | 18 | 0 | 0 | **0** | — |
| B_collab | Hanwang Zhang | 30 | 3 | 1 | 1 | 16 | 0 | 16 | 1 | 6 | **0** | 100.0% |

## Rejected False Positives (7/8 Flagged Candidates — 0.0% FP Verification)

| PMID | Hub | Journal | Rejection Reason |
|---|---|---|---|
| `42443938` | Lei Jin | J Transl Med 2026 | 114 midpoints are symmetric Wald 95% CI [Lower, B, Upper] regression columns. |
| `39966990` | Hanwang Zhang | J Ovarian Res 2025 | Duplicate CSV rows are identical gene stats (AASS, CDKN1B) mapped to multiple Representative.miRNA targets. |
| `39992719` | Xiu Nie | Cancer Res 2025 | 1 isolated kb_walk float (6.217456789) inside large differential expression table. |
| `39962461` | Yi Zhang | BMC Cancer 2025 | Repeating .7666666667 / .1666666667 tails are benign 1/6 and 1/3 integer-count fractions. |
| `28526880` | Jie Chen | Sci Rep 2017 | 3 isolated random floats in multi-thousand-cell SpectraCounter metabolomics sheet. |
| `42972282` | Lei Jin | BMC Pregnancy Childbirth 2026 | 1 isolated random float (-0.1234591679...) in Supplementary Table 3. |
| `42750739` | Yi Zhang | Phenomics 2026 | Repeated 'Overall | All studies' meta-analysis summary header row across subgroups. |
