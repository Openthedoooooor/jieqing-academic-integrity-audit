# Full-Career Integrity Audit — Rank 99: Cliff Y. Yang (杨克礼)

## 1. Verified Identity & Career Trajectory
- **Official Name**: Cliff Y. Yang (**杨克礼**)
- **Verification Source**: Official Sun Yat-sen University Zhongshan School of Medicine profile (`sysu.edu.cn`)
- **Current Affiliation**: Professor, Zhongshan School of Medicine, Sun Yat-sen University (中山大学中山医学院)
- **Identifiers**: ORCID `0000-0002-2162-2912` | OpenAlex `A5035657151`
- **Career Arc**: UC Berkeley (B.S. 2006) → UC San Diego, Ananda W. Goldrath lab (Ph.D. 2012) → Columbia University Medical Center (Postdoc) → Sun Yat-sen University (Professor)
- **Seed DOIs Verified**: `10.1038/s41467-021-24352-w` (PMID `34215755`), `10.1038/s41467-026-69959-z` (PMID `41730908`)

## 2. Clean Career Denominators & Homonym Firewall
- **PubMed Candidates Screened**: `288` (`276` homonyms rejected programmatically)
- **Additional Edge-Case Homonyms Manually Checked & Rejected**: `22`
  - `PMID 40555465` (*Gut* 2025, `Cliff Y Yang`): Healthgen Biotech, Wuhan (not SYSU)
  - `PMID 40422969` (*J. Org. Chem.* 2025, `Cliff Yang`): Chemistry, Michigan State University
  - `PMID 33719193` (*ANZ J. Surg.* 2021, `Cliff Yang`): Surgery, Waikato DHB, New Zealand
  - `19` papers by `Keli Yang` at SYSU Sixth Affiliated Hospital (colorectal surgery) / SYSUCC (hepatobiliary surgery)
- **Verified Career PubMed Papers (2010–2026)**: **`12`** (`0` notice records)
- **Era / Geography Breakdown**: `{"SYSU_China": 4, "US_China_collab": 2, "Columbia_US": 1, "US_other": 4, "UCSD_US": 1}`
- **Authorship Role Breakdown**: `{"corresponding_last": 4, "co_corresponding": 1, "middle": 6, "first": 1}`

## 3. Official Notices Audit (PubMed XML + Crossref)
- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Author Corrections / Errata**: `0`
- All 12 verified career papers are currently **UNRETRACTED** with zero linked journal notices in PubMed XML or Crossref.

## 4. Legal OA Source Data Excel OOXML Forensics (`3/3` *Nature Communications* Papers)
| PMID | DOI | Year | Role | Era | Excel File | Workbook `<f>` | Target `<f>` | Verdict |
|---|---|---:|---|---|---|---:|---:|---|
| `41730908` | `10.1038/s41467-026-69959-z` | 2026 | `corresponding_last` (11/11) | `SYSU_China` | `41467_2026_69959_MOESM4_ESM.xlsx` | `1` (`Fig 2!R7C5`) | `0` | **SEED RECONFIRMED** (Priority) |
| `38169466` | `10.1038/s41467-023-43650-z` | 2024 | `co_corresponding` (9/10) | `SYSU_China` | `Source data.xlsx` | `0` | `0` | **NET-NEW HIT** (Priority) |
| `34215755` | `10.1038/s41467-021-24352-w` | 2021 | `corresponding_last` (14/14) | `SYSU_China` | `41467_2021_24352_MOESM3_ESM.xlsx` | `0` | `0` | **SEED RECONFIRMED** (Priority) |

### Clean Denominator
- **OA Source Data Excel Papers Audited**: `3` (`3` workbooks, `41` total sheets scanned)
- **Seed Priority Hits Reconfirmed**: `2 / 2`
- **Net-New Priority Hits**: **`1`** (`10.1038/s41467-023-43650-z`, absent from `live_unique_l1_papers_master.csv`)
- **Clean Excel Papers**: `0 / 3` (`0.0%`)
- Note: All 3 Source Data Excel anomalies occur in **2021–2026 `SYSU_China` *Nature Communications* papers** where Cliff Y. Yang is **corresponding_last** or **co_corresponding**. None of the pre-SYSU US papers (`UCSD_US` / `Columbia_US` / `US_other`) had downloadable OA Source Data Excel files.

### Key Evidence Details
#### A. NET-NEW — `PMID 38169466` (`10.1038/s41467-023-43650-z`, *Nat. Commun.* 2024, `co_corresponding`)
- **84/84 exact bit-for-bit duplicate cells** across distinct biological cell lineages and units (`<f>=0` across entire 14-sheet workbook):
  1. **`Figure 2`**: `Fig2.I` (`D242:G248`, `CD44+ CD62L- CD4+ T cells (%) / (x10^7)`) == `Fig2.K` (`D272:G278`, `CXCR3+ MHC II+ B cells (%) / (x10^6)`) — **28/28 exact matches** (`n=7` × 4 columns).
  2. **`Supplementary Fig. 2`**: `SFig2.A` (`D6:G12`, `D18:G24`, `T cells / B cells (%) & (x10^7)`) == `SFig2.D` (`D63:G69`, `D75:G81`, `Immature B cells / Mature B cells (%) & (x10^7)`) — **56/56 exact matches** (`n=7` × 4 columns × 2 blocks).
- **Calibrated Interpretation**: Because these are full-block copies across panels, accidental Source Data paste-over during compilation is an alternative explanation that must be tested against raw flow-cytometry FCS files and the plotted figure panels.
- **Neutral Metadata Note**: `docProps/core.xml` shares the exact creation timestamp (`2015-06-05T18:19:34Z`, `creator: Bo Liu`) with `34215755` (*Nat. Commun.* 2021), consistent with reusing a lab Excel template (informational only, not evidence of misconduct).

#### B. SEED — `PMID 41730908` (`10.1038/s41467-026-69959-z`, *Nat. Commun.* 2026, `corresponding_last`)
- **`Figure 5` (`Fig. 5f`, `Cd200`, `D16:E21`, `n=6` mice, target `<f>=0`)**: All **6/6** `Ehf fl/fl ÷ Ehf ΔCD11C` ratios equal **`4.200000`** (`mean = 4.19999948`, `CV = 2.17e-7`). Partial exact ratios also verified in `Ccr7` (`R05`, `R10`: `4.650000`) and `Cd274` (`R27`, `R29`: `5.120000`).
- **Workbook vs Target Formula Separation**: Total workbook `<f>=1` (`Figure 2!R7C5 = "=0.59*100000"`); target `Figure 5` range `<f>=0`.
- **0% FP Exclusion**: `Figure 3` (`Fig. 3a`) contains an identically labeled `'LPS'` column twice (`E15:E21` == `H15:H21`); excluded as benign duplicate column header.

#### C. SEED — `PMID 34215755` (`10.1038/s41467-021-24352-w`, *Nat. Commun.* 2021, `corresponding_last`)
- **`Figure 8` (`Fig. 8d`, `I68:K73` vs `L68:N73`, `<f>=0` across 15 sheets)**: **18/18 exact bit-for-bit duplicate** 7-significant-digit luciferase RLU values between `Zc3h12c-3UTR (1272~2541bp)` and `Zc3h12c-3UTR (2542~3794bp)` across `Vehicle`, `Regnase-1-WT`, and `Regnase-1-D141N`.

## 5. Hygiene & Verification
- Synced deliverables: `summary.json`, `career_ledger.csv`, `official_notices.csv`, `excel_verdicts.json`, `report.md`.
- Verified `0` `<REMOTE_HOME>/` path leaks and `0` raw email addresses across all 5 files.
- Bulky temporary downloads deleted on R2.
