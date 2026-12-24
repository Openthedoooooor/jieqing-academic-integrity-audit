# Full-Career Integrity Audit — R34 Xiao Yu (于晓)

- **ORCID**: `0000-0003-1119-8334`
- **OpenAlex ID**: `A5045686444`
- **Affiliation**: Key Laboratory of Experimental Teratology (MOE), Department of Physiology, School of Basic Medical Sciences, Cheeloo College of Medicine, Shandong University (Jinan)
- **Batch**: Batch 7 #4 (R34)

## 1. Identity Disambiguation & Critical Homonym Purging

- **True career corpus**: **149** non-notice papers (`2002-2026`)
- **Separated notice records**: `4`
- **Purged homonyms**: **8** total (`6` from OpenAlex lacking SDU/JPS/ORCID/bio anchor + **2 critical master-ledger homonyms**)
  - **CRITICAL HOMONYM CATCH**: Master-ledger entries `10.7554/elife.87935` (*eLife* 2024) and `10.1371/journal.pbio.3002961` (*PLoS Biology* 2025) listed `Xiao Yu` as corresponding author, but OpenAlex/ORCID verification confirmed they belong to **Xiao Hong Yu** (`ORCID 0000-0003-2491-9110`, `A5022636146`, Southern Medical University / Guangdong Academy of Medical Sciences, co-author Xiaochun Bai), **NOT** Xiao Yu (Shandong University). Both were strictly purged to preserve 0% false attribution.
- **Jin-Peng Sun (Rank #15/16) Overlap Stratification**:
  - `shared_with_JinPeng_Sun`: **110** / 149 (73.8%)
  - `independent_of_JinPeng_Sun`: **39** / 149 (26.2%)
- **Authorship Role Breakdown**: `co_corresponding`=49, `corresponding_last`=4, `corresponding`=1, `last_non_corr`=3, `first`=5, `middle`=84, `unknown`=3.

## 2. Official Notices Sweep (Crossref + PubMed)

- Checked **149** papers (`144` DOIs via Crossref, `133` PMIDs via PubMed `efetch`).
- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Corrections / Errata**: **6** unique target papers (`10` notice rows in [official_notices.csv](official_notices.csv)).

## 3. Legal OA Source Data Excel OOXML Audit

- **OA Candidates Probed**: `109`
- **Papers with Legal OA Excel Workbooks Audited**: **10** (`42` `.xlsx` workbooks, `278` sheets)
- **Seed Reproduction**: **3/3 L1 seeds** + **1/1 qualified seed** reproduced directly from raw OOXML.
- **New Unflagged L1 Discovered**: **0**

### Stratified Denominators (Fair Attribution — Zero Double-Counting)

| Stratum | Audited Papers | Confirmed L1 | Qualified L1 (Alt Possible) | Qualified L2 | Clean |
|---|---:|---:|---:|---:|---:|
| **All Audited** | 10 | 4 | 1 | 1 | 4 |
| `shared_with_JinPeng_Sun` | 9 | 4 | 1 | 1 | 3 |
| `independent_of_JinPeng_Sun` | 1 | 0 | 0 | 0 | 1 |
| Role: `corresponding / co_corresponding` | 7 | 3 | 1 | 1 | 2 |
| Role: `middle` | 3 | 1 | 0 | 0 | 2 |

## 4. Exact Cell-Level OOXML Proof (All Flagged Papers Shared w/ Jin-Peng Sun)

1. **`10.1038/s41589-023-01456-6` (*Nat Chem Biol* 2023, `co_corresponding`, `shared_with_JinPeng_Sun=True`) — CONFIRMED L1 (Seed)**
   - Workbook/Sheet: `41589_2023_1456_MOESM13_ESM.xlsx` | `ED_Fig. 9b` (`xl/worksheets/sheet2.xml`, `<f>=0`)
   - Exact affine transformation `y = 0.4 * x - 1.078` with column permutation across 24 mice (`C6:C11 -> J6:J11` 6/6 exact; `D6:D11 -> H6:H11` 5/6 exact + `H10:+1.0`; `E6:E11 -> G6:G11` 5/6 exact + `G10:+1.0`; `F6:F11 -> I6:I11` 5/6 exact + `I11:+0.9`).
   - Verbatim: `C6=7.969672 -> J6=2.109869`, `C7=6.834780 -> J7=1.655912`, `C8=7.000110 -> J8=1.722044`, `C9=8.458380 -> J9=2.305352`, `C10=7.453200 -> J10=1.903280`, `C11=7.607200 -> J11=1.964880`.
2. **`10.1038/s41589-022-01084-6` (*Nat Chem Biol* 2022, `co_corresponding`, `shared_with_JinPeng_Sun=True`) — CONFIRMED L1 (Seed)**
   - Workbook/Sheet: `41589_2022_1084_MOESM8_ESM.xlsx` | `Extended Fig. 6a` (`xl/worksheets/sheet1.xml`, `<f>=0`)
   - `Dihydrotestosterone` (`R20`) vs `DHEA` (`R22`): 5/6 exact (`0.019427, 0.024187, 0.001, -0.01038, -0.00919`), only `J` altered `0.0013 -> 0.0015`.
   - `Aldosterone` (`R6`) vs `5α-Androstan-17b-ol-3one` (`R8`): 4/6 exact, `E` decimal-shifted `-0.00076 -> -0.0076`, `I` prepended digit `1` (`0.0043124 -> 0.00143124`).
3. **`10.1038/s41467-022-33851-3` (*Nat Commun* 2022, `co_corresponding` w/ H. Eric Xu, `shared_with_JinPeng_Sun=True`) — CONFIRMED L1 (Seed)**
   - Workbook/Sheet: `41467_2022_33851_MOESM6_ESM.xlsx` | `figure4f` (`xl/worksheets/sheet1.xml`, `<f>=0`)
   - Full 24-cell WT replicate block `C6:E13` (2 decimals) identically matches rounded `H6:J13` (3–4 decimals): e.g., `C6=100.03 == H6=100.03`, `D6=100.26 == I6=100.26`, `E6=99.72 ≈ J6=99.716`, `C7=93.88 ≈ H7=93.884`, `D7=107.21 == I7=107.21`, `E7=79.41 ≈ J7=79.412`.
4. **`10.1038/s41467-024-54305-y` (*Nat Commun* 2024, `middle`, `shared_with_JinPeng_Sun=True`) — CONFIRMED L1 (Shared)**
   - Workbook/Sheet: `41467_2024_54305_MOESM6_ESM.xlsx` | `Figure 9` (`xl/worksheets/sheet7.xml`, `<f>=0`)
   - `I5:I11 vs K5:K11` (`C285W`): 6/7 5-decimal doses bit-exact (`9.73626, 9.56701, 9.30671, 9.68885, 9.77193, 11.71101`) + single inserted digit `3` on row 10 (`I10=10.5865 -> K10=10.53865`).
5. **`10.1038/s42255-023-00899-4` (*Nat Metab* 2023, `co_corresponding`, `shared_with_JinPeng_Sun=True`) — QUALIFIED L1 (Alt Possible, Seed Q)**
   - Cross-workbook `42255_2023_899_MOESM11_ESM.xlsx` (`figure8`, `<f>=88` solely `T.TEST`) `D2:M10` vs `42255_2023_899_MOESM7_ESM.xlsx` (`figure2`, `<f>=32` solely `T.TEST`) `N20:W28`: exact `-2.00 g` offset across 9 weeks (`25.1->23.1, 24.1->22.1, 25.06->23.06, 24.84->22.84, 23.89->21.89, 24.12->22.12`).
6. **`10.1038/s41467-026-71834-w` (*Nat Commun* 2026, `co_corresponding`, `shared_with_JinPeng_Sun=True`) — QUALIFIED L2 (Shared)**
   - Workbook/Sheet: `41467_2026_71834_MOESM4_ESM.xlsx` | `Supplementary Fig1` (`xl/worksheets/sheet7.xml`, `<f>=0`)
   - `D40:F44` (`SI1g J093-0968`): 5/6 exact `-0.0005` offset (`D vs F`), 4/6 exact `-0.0004` offset (`D vs E`); conservative L2 on `0.0001` OD lattice.
