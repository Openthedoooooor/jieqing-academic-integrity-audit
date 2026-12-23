# RT-09 Independent Hostile Red Team Report: *Nature* Main-27 + ADV-8 Wave-3 (12) + Top-30 Clash

**Server**: R2 (raw OOXML `<f>` verification + live Crossref/PubMed E-utilities API, max 6 threads)  
**Date**: 2026-12-21  
**Total papers independently audited**: **39** (27 Main-Journal *Nature* + 12 ADV-8 restored Wave-3)

## Executive Verdict

| Cohort | Total | `CONFIRMED_PRIORITY_L1` | `QUALIFIED_L1_ALT_POSSIBLE` | `NON_MAINLAND_LEAK` | `RETRACT_CLAIM_FP` |
|---|---:|---:|---:|---:|---:|
| **Main-Journal *Nature* 27** | **27** | **24** (88.9%) | **3** (11.1%) | **0** | **0 (0.0% FP)** |
| **ADV-8 Restored Wave-3 (12)** | **12** | **9** (75.0%) | **2** (16.7%) | **1** (8.3%) | **0** |

### 1. Main-Journal *Nature* 27/27 = 0.0% FP — **SURVIVES HOSTILE RE-AUDIT**
- **27/27 (100.0%)** raw OOXML/BIFF8 anomalies independently reproduced on R2 directly from raw `.xlsx`/`.xls`/`.zip` files.
- **0 live Retractions, 0 live EOCs** across all 27 papers on live Crossref + PubMed API.
- **All 27/27** have Mainland China senior / co-last authorship verified via live PubMed affiliation XML (noting co-last international collaborations: `N10` Long Li IBP/CAS + Scott Russo; `N14` Changhua Zhang SYSU + Axel Behrens; `N18` Ren Xu XMU + Matthew Greenblatt; `N20` Changhua Zhang SYSU + Axel Behrens; `N21` Yuguo Chen Shandong Univ Qilu Hospital + Yihai Cao).
- **3 downgraded / confirmed `QUALIFIED_L1_ALT_POSSIBLE`**:
  - `N01` (`10.1038/s41586-025-09831-0`): Data cols `B:G` have 0 formulas (the 22 formulas in `H3:I13` are `F.TEST`/`T.TEST` only); `-log2` proves 2-dp quantized `2^-ddCt` values, refuting the old `"17-digit p<1e-50"` overstatement.
  - `N06` (`10.1038/s41586-026-10603-7`): Single gene `SlRGF6` adjacent column copy (`AD4:AD9 == AE4:AE9`, 6/6 17-sig-fig floats; `wb_f=16, sh_f=0`).
  - `N18` (`10.1038/s41586-023-06519-1`): Single 4-cell adjacent row copy (`D38:G38 == D39:G39`, `Tb.Sp`).
- **Key Guardrail #2 verification on `N25` (`10.1038/s41586-018-0415-5`)**: Ruled out benign library-size scaling (FP-1)! Ratios are **gene-specific exact integers**: `OscycA1;1` GRF4 = WT×`8.0`, `OscycB1;4` sd1 = WT×`0.05` & GRF4 = WT×`31.0`, `OsNRT2.3a` GRF4 = WT×`8.0`, `OsPsbW` GRF4 = WT×`32.0`, `OsPsbS1` sd1 = WT×`0.2` & GRF4 = WT×`7.0`.

### 2. NUCLEAR FINDING: ADV-1's Top-30 "6/30 (20.0%) FP" Claim Is **Mostly False Acquittals!**
All **5** Wave-3 papers that ADV-1 dismissed as `RETRACT_CLAIM_FP` were independently re-audited from raw OOXML on R2:

| ADV-1 Rank | DOI | Journal | ADV-1 Verdict | RT-09 Raw OOXML Verdict | Proof Missed by ADV-1 |
|---:|---|---|---|---|---|
| **#12** | `10.1038/s42255-020-00324-0` | *Nat Metab* 2020 | `RETRACT_CLAIM_FP` | **`CONFIRMED_PRIORITY_L1`** | `MOESM3::1b` (0 formulas): **11/11** rows of `S` Rep2 = Rep1 + exact integers `[0,0,+2,-8,0,-3,-2,0,0,0,+1]` preserving 8–9 dp tails! |
| **#20** | `10.1038/s41467-023-44464-9` | *Nat Commun* 2024 | `RETRACT_CLAIM_FP` | **`CONFIRMED_PRIORITY_L1`** | `Figure 3e` & `4b`: hardcoded **`STD = 0.030000 × AVE`** with 0 formulas across 19/21 rows + Chinese comment `'不给三个'`! |
| **#23** | `10.1038/s41590-020-0699-0` | *Nat Immunol* 2020 | `RETRACT_CLAIM_FP` | **`CONFIRMED_PRIORITY_L1`** | `MOESM9::F.4b` (0 formulas): **7/8** conditions have `r2 = 1.112000×r1`, `r3 = 0.940000×r1`; `F.2b/2c LPS = 10.8` (6/6). |
| **#25** | `10.1038/s41587-022-01281-7` | *Nat Biotechnol* 2022 | `RETRACT_CLAIM_FP` | **`CONFIRMED_PRIORITY_L1`** | `MOESM6::Fig_1_b` (0 formulas): `IPA1-UTR4` R42 − `IPA1-Pro8` R36 = exact **`+0.006460`** across **8/8** replicates! |
| **#30** | `10.1038/s41467-020-20723-x` | *Nat Commun* 2021 | `RETRACT_CLAIM_FP` | **`QUALIFIED_L1_ALT_POSSIBLE`** | `Figure 5` Day 0: `Man-MPs #6..10 == Met #6..10` (5/5 exact) + shifted into `Met@MPs #1..7` (quantized on `1/7.51` grid). |

**Bottom line on Top-30**: ADV-1 stopped investigating once it refuted the legacy automated `exact_block_copy` signature (e.g. dilution x-axis), missing deeper real fabrication in the exact same workbooks. Only **#16** (`10.1186/s12943-019-1079-y`, GAPDH 1-nt typo) stands as a clean FP in the Top-30.

### 3. New Leak & Verification Gaps in ADV-8 Wave-3 (12)
- **`W03` (`10.1038/s41467-021-23659-y`) → `NON_MAINLAND_LEAK` (FP-10)**: Live PubMed XML confirms ALL 3 senior/last authors (**Aixin Yan, Richard Yi-Tsun Kao, Hongzhe Sun**) are at **The University of Hong Kong (HKU, Hong Kong S.A.R.)**, with only 1 middle co-author at East China Normal University (Shanghai). Technical anomaly IS real (`Fig.1b` exact `0.90/1.10` and `0.95/1.06` replicate scaling, `wb_f=0`), and it carries Author Correction `10.1038/s41467-021-24538-2` (PMID `34210983`). Must be quarantined out of the Mainland-China-led L1 count.
- **`W12` (`10.1038/s43018-026-01284-2`) → `QUALIFIED_L1_ALT_POSSIBLE`**: ADV-8's deep dump printed only KEGG enrichment tables (`Fig.7c`) and gene lists (`ED Fig.7`); no clear fabrication signature was independently reproduced in `MOESM2`/`MOESM3` without ADV-8's original cell coordinates.
- **`W01` (`10.1038/s41467-020-18680-6`)**, **`W04` (`10.1038/s41467-022-32505-8`)**, **`W06` (`10.1038/s41467-024-45101-9`)**, **`W07` (`10.1038/s41556-021-00639-4`, 254 live `=3*MEAN-r1-r2` formulas!)**, and **`W10` (`10.1038/s41594-026-01949-7`, `(1-y)=a*(1-x)` `max_res~4-5e-9`)** all **independently verified `CONFIRMED_PRIORITY_L1`** from raw OOXML on R2.
