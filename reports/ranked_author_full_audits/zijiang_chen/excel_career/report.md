# Modality 1 Audit Report — Rank 92: Zi-Jiang Chen (`0000-0001-6637-6631`)

> **Scope**: Full-career PubMed/ORCID/EuropePMC disambiguation, official notices audit (Retractions, Expressions of Concern, Errata/Corrigenda), and legal OA Source Data Excel OOXML forensics.
> **Forensic Calibration**: Quantitative anomalies represent **reproducible mathematical discrepancies and investigation priority tiers** pending raw instrument files, lab notebooks, and author responses.

## 1. Full-Career Disambiguation & Official Notices
- **Target**: Zi-Jiang Chen (`陈子江`), Center for Reproductive Medicine, Shandong University — ORCID `0000-0001-6637-6631` (OpenAlex `A5108064842` cross-checked cautiously; ORCID Public API returned `428` works / `368` DOIs).
- **Candidate Pool Parsed (PubMed XML)**: `2,718` unique PMIDs.
- **Verified Career Denominator**: **`677`** total records (**`670`** primary/review/other papers + **`7`** author-present `Published Erratum` notice documents), spanning `1991–2026`.
- **Purged / Excluded**: `1,885` lacking target author, `155` purged homonyms (`82` `initials_zj`, `72` `initial_z`, `1` `fullname_other`), `1` held (`review_fullname_empty_aff`).
- **Authorship Role Breakdown (`670` primary papers)**: `corresponding_last: 342`, `co_corresponding_likely: 157`, `co_corresponding: 42`, `middle: 100`, `first: 24`, `single_corresponding: 5`.
- **Seed Retention**: Both seed DOIs (`10.1038/s41467-026-70932-z`, `10.1038/s43587-025-00927-w`) verified and retained.
- **Official Notices**: **`0` Retractions**, **`0` Expressions of Concern**, **`7`** author-present `Published Erratum` / Corrigendum notices, **`13`** verified primary papers linked via PubMed `CommentsCorrections` (`ErratumIn`). Note: `PMID:27959589` (`10.1056/NEJMx160029`) is indexed under an unrelated title (typical multi-article NEJM correction page).

## 2. Legal OA Source Data Excel OOXML Forensics
- **Probed**: `195` OA/Nature/eLife/PLoS/BMC/JCI/SciAdv/PMCID papers.
- **Valid Excel Harvest**: **`28` Nature Portfolio papers**, **`156` audited workbooks** (ZIP/OLE2 magic verified; no anti-bot bypasses).
- **Auto-Flagged → Raw-Sheet 0%-FP Gate**: `12` auto-flagged → **`8` benign FPs cleanly excluded**, **`2` seed `L1` confirmed**, **`1` net-new `L1` (`middle` author)**, **`1` net-new `L2` (`corresponding_last`)**.
- **Clean Denominator**: **`24 / 28` (`85.7%`) CLEAN** (or **`25 / 28` = `89.3%`** free of `L1` anomalies).

### Non-Clean Verdicts
| Tier | Status | DOI / PMID | Journal (Year) | Zi-Jiang Chen Role | Key Quantitative Anomaly |
|---|---|---|---|---|---|
| **`L1`** | Seed Confirmed (`PRIORITY_INVESTIGATION`) | `10.1038/s41467-026-70932-z` (`41888129`) | *Nat Commun* (2026) | `co_corresponding` (14/16; last: Hongbin Liu) | `MOESM8_ESM.xlsx` (`wb_formulas=2`): `Fig.7H` exact 6-cell periodic scaling (`None` `B9:B14/B3:B8` mean=`0.9216784`, `rel_std=3.55e-7`; `GFP-NPM1WT` `D9:D14/D3:D8` mean=`0.9216782`, `rel_std=7.67e-7`). `Fig.1E` `II-III` vs `DIP` exact block copy. |
| **`L1`** | Seed Confirmed (`PRIORITY_INVESTIGATION`) | `10.1038/s43587-025-00927-w` (`40745099`) | *Nat Aging* (2025) | `co_corresponding` (20/22; last: Xue Jiao) | `MOESM4_ESM.xlsx` (`wb_formulas=0`): `Extend Data Fig.8h` (N7 mRNA-LNP, 5–7 d.p. with keyboard-like tails) vs `8c` (rapamycin, fixed 3 d.p.): `171` non-zero pairs, `r=0.99143739`, `135/171` ratios in `[0.77, 0.79]`, `125/171` in `[0.778, 0.783]`. |
| **`L1`** | **Net-New** (`PRIORITY_INVESTIGATION`) | `10.1038/s41594-024-01471-8` (`39820605`) | *Nat Struct Mol Biol* (2025) | `middle` (27/39; last: Chengqi Lin) | `MOESM13_ESM.xlsx` (`wb_formulas=0`): `Fig.5i` has an **8/8 exact 9-d.p. cross-protein, cross-condition clone** — `ELL3/TUB | Ctrl` (`B19:B26`) == `KIF11/TUB | Tpx2 KD` (`F23:F30`) (`[0.940305681, 1.207817966, 0.918935097, 1.329066101, 1.104929768, 0.784820245, 1.038148299, 1.155232694]`). Dropping `F23:F30` changes KIF11 *t*-test from `p=0.1848` (`n=28`) to `p=0.2339` (`n=20`; qualitatively unchanged). **Fair attribution**: Zi-Jiang Chen is a **middle author**. |
| **`L2`** | **Net-New** (`QUALIFIED_COLUMN_COPY`) | `10.1038/s42255-026-01654-1` (`43045854`) | *Nat Metab* (2026) | `corresponding_last` (17/17) | `MOESM6_ESM.xlsx` (`wb_formulas=0`): `Fig. 1e` has **10/10 exact duplicates** between `TC` (col `D`) and `NonHDL` (col `G`) in both correlation coefficients (`D5:D14 == G5:G14`, up to 15 d.p.) and adjusted *P*-values (`D18:D27 == G18:G27`). Likely column-assembly/copy error (`NonHDL = TC - HDL`). |

### Benign False-Positive Exclusions (`8/12` Auto-Flagged Papers)
- `10.1038/s41556-026-02128-y`: zero-count scRNA-seq z-scores (`FGF5–FGF8`).
- `10.1038/s41467-025-67560-4`: `Prepared ATP standard (μM)` calibration curve x-axis.
- `10.1038/s41588-026-02764-y` & `10.1038/s41588-025-02393-x`: GWAS `CHR`/`BP`/`Threshold` columns.
- `10.1038/s41467-025-61992-8`: legitimate shared healthy-control cohort (`F1 I` subset of `F1 J` and `F2`).
- `10.1038/s41522-023-00415-2`: sorted `GSEA_GO` NES column (ratio ~`0.9995`).
- `10.1038/s41467-023-36680-0`: shared `Time` axis.
- `10.1038/s41594-022-00908-2`: shared poly(A) `Total` summary column (`58,968` workbook formulas).

## 3. Hygiene
- Verified `0` `[server-path-redacted] path leaks and `0` raw email addresses across all 5 deliverables.
- Bulky temporary downloads deleted on remote server after audit completion.
