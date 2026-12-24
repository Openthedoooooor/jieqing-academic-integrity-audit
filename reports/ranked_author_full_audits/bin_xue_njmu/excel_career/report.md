# Modality 1 Audit Report — Rank 146 (`overall_rank 148`): Bin Xue (`薛斌`, NJMU / NJU MARC)

## 1. Executive Summary
- **Target PI**: **Bin Xue (`薛斌`)** — Core Laboratory, Sir Run Run Hospital & Translational Medicine Research Center, Children's Hospital of **Nanjing Medical University**; formerly **Model Animal Research Center / Medical School of Nanjing University**, **China Pharmaceutical University**, and **Nanjing Normal University** (long-term **Chaojun Li** `0000-0001-9474-7321` collaborator network: GGPP/GGPPS/Egr-1/liver/metabolism).
- **Critical Identity Finding (OpenAlex ORCID Conflation)**: The provided OpenAlex profile (`A5012375412`) **erroneously conflates** at least three distinct researchers, binding ORCID **`0000-0002-5472-1300`** onto NJMU Bin Xue's profile. Live ORCID Public API inspection shows `0000-0002-5472-1300` belongs to a **separate Bin Xue** (NJU undergrad -> Stony Brook / Cold Spring Harbor Lab PhD 2006–2013 -> UC Berkeley MCB Postdoc 2013–2020 -> **Cypre. Inc Scientist, 2018–present**). In addition, `A5012375412` merges 1982–1986 NYU/Merck/Columbia records. We **refused to trust ORCID `0000-0002-5472-1300`** blindly and audited strictly via PubMed EFetch XML author/affiliation/co-author verification.
- **Clean Career Denominator**: **`96` verified target research papers** (`2004–2027`; `92` with DOI, `51` with PMCID), with **`4` standalone correction notice PMIDs** excluded from the research-paper denominator.
- **Homonym Firewall Purge Total**: **`350` non-target / homonym PMIDs purged** from `450` unique candidate PubMed records.
- **Official Notices**: **`0` retractions**, **`0` expressions of concern**, **`6` papers with published Errata/Corrigenda** (including *Nat Commun* 2023 `10.1038/s41467-023-36775-8`, corrected July 2026 via `PMID 42448685`).
- **Source Data Excel OOXML Audit**: **`51` OA/PMCID/seed papers probed** via AWS S3 `pmc-oa-opendata` (plus Springer Nature direct check; 14 publisher landing pages returned HTTP 503). **After Step 0 verbatim raw OOXML reconciliation on R2, `2/2` seed workbooks (`PMC7002740` and `PMC9923931`) are confirmed `L1` exact block duplications (`0` formulas, `0` comments)**, while **`5/5` net-new complete readable papers (`13/13` workbooks) are `CLEAN` (`0` net-new L1, `0` L2; `3` automated alerts rigorously rejected as benign FPs)**. Two S3 `.xlsx` files failed to complete within egress timeout (`126.7 MB` and `3.02 MB`) and are transparently recorded as skipped.
- **Both Seeds Reconciled & Reproduced Verbatim (`2/2` `L1`)**:
  - `10.1038/s41467-020-14450-6` (`PMC7002740`, *Nat Commun* 2020, `41467_2020_14450_MOESM6_ESM.xlsx`, 15 sheets, `workbook_total_formulas=0`, `target_range_formulas=0`, `comments=0`): **`Fig. 1!A21:F26` (`iWAT DNA (μg)`) === `Fig. 1!H21:M26` (`eWAT DNA (μg)`)** — **`36/36` cells bit-for-bit identical** across `HFD 0h / 6h / 12h / 24h / 48h / 1w` × 6 mice. Additional observation: in **`Supp. Fig. 4`** (`rows 3–5`), the 2-decimal fractional suffixes of `body weight (g)` (`D3:G5`) are permuted across `iWAT total DNA (μg)` (`I3:L5`) and `eWAT total DNA (μg)` (`N3:Q5`).
  - `10.1186/s13041-023-01010-4` (`PMC9923931`, *Mol Brain* 2023, `13041_2023_1010_MOESM5_ESM.xlsx`, 7 sheets, `workbook_total_formulas=0`, `target_range_formulas=0`, `comments=0`): **`Fig.1!B12:P12` (`Fig.1E`: `Relative mRNA level of Ggps1`) === `Fig. 5!B8:P8` (`Fig. 5F`: `Relative mRNA level of Pax6`)** — **`15/15` cells (up to 9 decimals) bit-for-bit identical** across WT (`n=8`) and cKO (`n=7`).

---

## 2. Extreme Homonym Firewall Breakdown (`450` Candidates -> `96` Verified)

| Bucket | Count | Status | Notes |
|---|---:|---|---|
| **Verified target research papers** | **96** | **KEEP (Denominator)** | NJMU / NJU MARC / Med School / CPU / NNU biomedical |
| Standalone correction notice PMIDs | 4 | EXCLUDED from denom. | Logged in `official_notices.csv` |
| `NON_BIN_INITIAL_ONLY` | 137 | PURGED | `Xue B` matched non-`Bin` given names (`Bo`, `Biao`, `Bing`, etc.) |
| `NJU_PHYSICS_HYDROGEL` | **100** | PURGED | Nanjing Univ Physics/Hydrogel (`Yi Cao / Wei Wang` lab `薛斌`) |
| `USF_BIOINFORMATICS` | **44** | PURGED | Univ. of South Florida / Vladimir Uversky bioinformatics `Bin Xue` |
| `NIGLAS_LAKE_SCIENCE_HOMONYM` | **32** | PURGED | CAS Nanjing Institute of Geography & Limnology (`Lake Science`) |
| `US_CSHL_BERKELEY_CYPRE_ORCID` | **16** | PURGED | ORCID `0000-0002-5472-1300` (CSHL/Stony Brook/UC Berkeley/Cypre. Inc) |
| `NO_AFFIL_AMBIGUOUS_OR_HOMONYM` | 11 | PURGED | Empty PubMed affiliation without Chaojun Li / NRAGE anchor |
| `OTHER_HOMONYM` | 5 | PURGED | Misc. non-target institutions |
| `TONGJI_HEMATOLOGY_HOMONYM` | 3 | PURGED | Shanghai Tongji Hospital hematology/CAR-T |
| `SEU_MATERIALS_HOMONYM` | 2 | PURGED | Southeast University materials science |
| **Total Purged** | **350** | — | — |

---

## 3. Career Corpus Split (`n = 96`, `2004–2027`)

### By Era / Primary Institution
| Era / Institution | Papers |
|---|---:|
| `NJMU_SirRunRun_2017_present` | 31 |
| `NJU_MARC_MedSchool_2011_2020` | 21 |
| `NJMU_Childrens_TMRC_2024_present` | 19 |
| `NNU_Early_2004_2012` | 16 |
| `CPU_NJU_Transition_2017_2020` | 6 |
| `Other_Target_Era` | 3 |

### By Authorship Role
| Role | Papers |
|---|---:|
| `middle` | 54 |
| `corresponding_last` | 29 |
| `co_corresponding` | 12 |
| `first` | 1 |

---

## 4. Official Retraction / Correction Notices (Live PubMed + Crossref `updated-by`)
- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Crossref `updated-by` checked**: `92/92` DOI papers (`4` matched updates)
- **Papers with Published Erratum / Corrigendum**: **`6`** (see [official_notices.csv](official_notices.csv)):
  1. `PMID 30566039` (*Circ Res* 2019) — Erratum `PMID 31804910` (`10.1161/RES.0000000000000312`)
  2. `PMID 32192773` (*Biochem Biophys Res Commun* 2020) — Corrigendum `PMID 32771360`
  3. `PMID 36588724` (*Front Pharmacol* 2022) — Corrigendum `PMID 36712692` (`10.3389/fphar.2022.1133686`)
  4. `PMID 36964140` (*Nat Commun* 2023, `10.1038/s41467-023-36775-8`) — Author Correction `PMID 42448685` (`10.1038/s41467-026-75641-1`, July 2026)
  5. `PMID 38486191` (*BMC Public Health* 2024) — Publisher Correction `PMID 38532392` (`10.1186/s12889-024-18406-z`)
  6. `PMID 42844567` (*J Int Med Res* 2026) — Erratum `PMID 43173352` (`10.1177/03000605261516576`)

---

## 5. Source Data Excel OOXML Forensics (`51` OA/PMCID/Seed Papers Probed)

### Seed Reproduction (Step 0 Verbatim Raw OOXML Reconciliation on R2)
| Seed DOI | PMCID / Journal | Workbook | Sheets | `workbook_total_formulas` | Comments | Step 0 Verbatim OOXML Verdict |
|---|---|---|---:|---:|---:|---|
| `10.1038/s41467-020-14450-6` | `PMC7002740` (*Nat Commun* 2020) | `41467_2020_14450_MOESM6_ESM.xlsx` | 15 | 0 | 0 | **L1 REPRODUCED (`36/36` exact)** — `Fig. 1!A21:F26` (`iWAT DNA`) === `Fig. 1!H21:M26` (`eWAT DNA`), plus `Supp. Fig. 4` rows 3–5 fractional suffix permutation (`body weight` ↔ `iWAT`/`eWAT total DNA`). |
| `10.1186/s13041-023-01010-4` | `PMC9923931` (*Mol Brain* 2023) | `13041_2023_1010_MOESM5_ESM.xlsx` | 7 | 0 | 0 | **L1 REPRODUCED (`15/15` exact)** — `Fig.1!B12:P12` (`Ggps1` mRNA) === `Fig. 5!B8:P8` (`Pax6` mRNA), up to 9 decimals. |

*Reconciliation note: The earlier automated 12-detector sweep missed the within-sheet 2-decimal 6×6 block clone in `PMC7002740` and the single-row cross-sheet 15-cell clone in `PMC9923931`, mistakenly labeling both `CLEAN`. Targeted raw OOXML inspection on R2 legally retrieved both workbooks from AWS S3 `pmc-oa-opendata` and reproduced both master-ledger claims verbatim.*

### Net-New OA Source Data Workbooks & FP Rejections
- **Clean, zero-alert workbooks (`12` additional)**:
  - `PMC4028285` (*BMC Cancer* 2014): `1471-2407-14-248-S1.xlsx` (1 sheet) — CLEAN
  - `PMC9421584` (*Cell Mol Gastroenterol Hepatol* 2022): `mmc3.xlsx`, `mmc4.xlsx`, `mmc5.xlsx` — CLEAN
  - `PMC12684490` (*J Am Heart Assoc* 2025): `JAH3-14-e043416-s001.xlsx` (14 sheets) — CLEAN
  - `PMC13847309` (*PLoS One* 2026): `pone.0363918.s009.xlsx` through `s013.xlsx` (5 workbooks) — CLEAN
- **Automated alerts rigorously rejected as Benign FPs (`3` workbooks — `0` L1 / `0` L2)**:
  1. `PMC9421584` / `mmc2.xlsx` (*Cell Mol Gastroenterol Hepatol* 2022, `workbook_total_formulas=0`): Automated `exact_clones` flagged 18 column pairs (`mean_P1..P10` / `mean_C1..C8` vs `ori_P1..P10` / `ori_C1..C8`). Direct inspection confirms `mean_Xi === ori_Xi` across all 998 protein rows — standard vendor proteomics output when 1 technical injection is run per biological sample. **Rejected (FP Trap #6 / benign export formatting).**
  2. `PMC10081785` / `pone.0283934.s004.xlsx` (*PLoS One* 2023, `workbook_total_formulas=0`): `clusterProfiler` GO enrichment table (`ONTOLOGY, ID, Description, GeneRatio, BgRatio, pvalue, p.adjust, qvalue, geneID, Count`; 2,741 up / 4,134 down rows). Automated ascending-decimal flag (`p_asc=1.58e-12`) decomposes by column into `pvalue=0.1117`, `p.adjust=0.0796` (exact uniform null `0.080`), and `qvalue=0.1533` — discrete hypergeometric ties scaled by `pi0`, NOT keyboard walks. `pvalue == p.adjust` (`n=8`) is standard BH adjustment. **Rejected.**
  3. `PMC10081785` / `pone.0283934.s005.xlsx` (*PLoS One* 2023): Automated `affine_ratio` flag (`p.adjust` vs `qvalue`, `r=1.0`, `slope=0.90947`) is exact Storey q-value scaling (`qvalue = pi0 * BH_padj`). **Rejected.**
- **Transparently Logged Incomplete/Skipped Downloads (`2` S3 files) & Publisher CDN Blocks**:
  - `PMC10038990` / `41467_2023_36775_MOESM4_ESM.xlsx` (*Nat Commun* 2023, corrected July 2026 via `PMID 42448685`): **126,667,343 bytes (126.7 MB)**; truncated at 1.20 MB under S3 egress timeout.
  - `PMC10081785` / `pone.0283934.s003.xlsx` (*PLoS One* 2023): **3,023,765 bytes (3.02 MB)**; truncated at 2.04 MB after 120s S3 egress timeout.
  - `14` Springer Nature / BMC article landing pages returned `HTTP 503` (documented in `excel_verdicts.json`); all legal OA Excel files present in AWS S3 `pmc-oa-opendata` were checked directly.

---

## 6. Privacy & Hygiene Verification
- All raw email addresses redacted in processing; **`0` raw email leaks** in synced deliverables.
- All third-party `docProps/core.xml` creator/modifier usernames stripped prior to serialization; **`0` usernames printed**.
- **`0` `remote-home` filesystem paths** in synced deliverables.
