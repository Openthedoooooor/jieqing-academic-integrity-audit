# Rank 101 — Feng Rao (饶枫) — Modality 1 Audit Report

**Target**: Feng Rao (`饶枫`), School of Life Sciences, Southern University of Science and Technology (SUSTech); formerly Johns Hopkins University (Solomon Snyder lab), Duke University, and Nanyang Technological University (PhD).  
**ORCID**: `0000-0002-6038-6406`  
**Audit Date (UTC)**: `2026-12-24`  
**Seeds Verified in `live_unique_l1_papers_master.csv`**: `10.1038/s41467-021-22941-3` (`PMID=33911083`), `10.1038/s41589-025-02005-z` (`PMID=40858937`).

---

## 1. Full-Career Disambiguation & Clean Denominators

- **Total accepted bio-career PMIDs** (including erratum notice documents): **43**
- **Erratum notice documents segregated from article counts**: **2** (`10.1016/j.molcel.2020.07.021`, `10.1038/s41467-024-49330-w`)
- **Total unique non-notice articles** (original research + reviews + editorials): **41**
- **Rejected homonyms / noise**: **15** (including 4 Shenzhen University semiconductor / phase-change memory *Science* / *ACS AMI* papers by an unrelated `Feng Rao`)
- **ORCID coverage**: 28 work groups (`25` DOIs) queried live via `Accept: application/json`; **1** non-PubMed review noted (`10.1007/s42764-021-00044-z`, *Genome Instability & Disease*, 2021) and **1** ORCID record without DOI matched to PubMed `PMID=21547060`.
- **Nature Portfolio (`10.1038/*`) non-notice papers**: **9**
- **Papers with PMCID**: **29**

### Era Breakdown (`n = 41` non-notice articles)
| Era | Count |
|---|---:|
| `SUSTech_China` | 18 |
| `NTU_Singapore_PhD` | 12 |
| `JHU_Duke_US` | 9 |
| `US_China_collab` | 2 |

### Authorship Role Breakdown (`n = 41` non-notice articles)
| Role | Count |
|---|---:|
| `middle` | 18 |
| `first` | 12 |
| `corresponding_last` | 9 |
| `co_corresponding` | 2 |

---

## 2. Official Notices Audit (PubMed XML + Crossref)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Distinct papers with published Errata / Author Corrections**: **5** (`10` deduplicated notice rows in `official_notices.csv`)

| Year | DOI | Era | Role | Notice Type | Reference Notice |
|---:|---|---|---|---|---|
| 2014 | `10.1016/j.molcel.2014.02.020` | `JHU_Duke_US` | `first` | `ErratumIn` | `Mol Cell. 2020 Aug 20;79(4):702. doi: 10.1016/j.molcel.2020.07.021.` |
| 2024 | `10.1038/s41467-024-48173-9` | `SUSTech_China` | `co_corresponding` | `ErratumIn` | `Nat Commun. 2024 Jun 10;15(1):4936. doi: 10.1038/s41467-024-49330-w.` |
| 2015 | `10.1073/pnas.1424642112` | `JHU_Duke_US` | `first` | `ErratumIn` | `Proc Natl Acad Sci U S A. 2020 Nov 10;117(45):28526-28527. doi: 10.1073/pnas.2019638117.` |
| 2010 | `10.1074/jbc.m109.040238` | `NTU_Singapore_PhD` | `first` | `ErratumIn` | `J Biol Chem. 2011 Aug 19;286(33):29441` |
| 2013 | `10.1126/scisignal.2003405` | `JHU_Duke_US` | `middle` | `ErratumIn` | `Sci Signal. 2013 Apr 30;6(273):er1` |

---

## 3. Master Ledger Cross-Match & Seed Verification

All 3 papers below are **already verified** in `ledger/macro_analysis/live_unique_l1_papers_master.csv` (all currently `CLEAN` with zero retraction/erratum notice on the paper itself):

1. **`10.1038/s41589-025-02005-z`** (`PMID=40858937`, 2026 *Nature Chemical Biology*, **Seed #2**, `SUSTech_China`, **`corresponding_last` 23/23**) — `L1` / `PRIORITY_INVESTIGATION` (`ADV-17`, `cluster_C53_sustech_ustc_sklmt`). Zero XML `<f>` across 5 affected workbooks; `MOESM12::Fig. 5e` shows 10/10 non-zero OCRL timepoints = exact `1.44000000x` IP6 (`max_rel_dev=1.6e-16`); `MOESM6::Fig. 2e` shows 12 consecutive `IP6K2-/-` cells = exact `(10/9)x` scaled copy (`max |0.9*v2-v1|=5e-7`).
2. **`10.1038/s41467-021-22941-3`** (`PMID=33911083`, 2021 *Nature Communications*, **Seed #1**, `SUSTech_China`, **`corresponding_last` 17/17**) — `L1` / `API_LOCKED_UNFLAGGED` (`ADV-18/Live`, `cluster_C81_sustech_sklmt_sz_siat_bgi`). `Fig 1a` (WT mice, `n=10`): 8/10 consecutive mice shift by exact `+0.4 g` from Week 16 to Week 17 while the other 2/10 shift by exact `+0.2 g`; additional constant-shift pattern in `Fig 3c`.
3. **`10.1038/s41467-026-76209-9`** (`PMID=42722647`, 2026 *Nature Communications*, **Non-Seed**, `SUSTech_China`, **`middle` author 15/17 — Lead PI: Keqiang Ye**) — `L1` / `API_LOCKED_UNFLAGGED` (`ADV-18/Live`, `cluster_C81_sustech_sklmt_sz_siat_bgi`). *Fair Attribution Note*: Feng Rao is a middle co-author (15/17), **not** corresponding author, on this Keqiang Ye-led paper; zero guilt-by-association.

---

## 4. Live Legal OA Source Data Excel Harvest Status

- **Live `.xlsx`/`.xls` files downloaded this run**: **0**
- **Net-new OOXML verdicts this run**: **0**
- **Root cause (strictly verified, zero bypass attempted)**:
  - `www.nature.com` / `static-content.springer.com` (Springer Nature SNPaaS CDN): **HTTP 502 / 503** outage/rate-limit at `2026-12-24T11:47-11:53Z`.
  - `europepmc.org/articles/.../bin/...`: **HTTP 403 `cf-mitigated: challenge`** — skipped cleanly without bypassing.
  - `pmc.ncbi.nlm.nih.gov/articles/instance/.../bin/...`: **1,816-byte HTML stub** — skipped cleanly without bypassing.
  - `www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi` & `ftp.ncbi.nlm.nih.gov/pub/pmc/oa_file_list.txt`: **HTTP 404**.
- **Priority Queue Ready for Immediate Retry once SNPaaS Recovers**:
  - `10.1038/s41467-024-48173-9` (`PMC11096176`, **`co_corresponding`**, 2024 *Nat Commun*, **has existing Author Correction `10.1038/s41467-024-49330-w` — high-priority Half-Patched Erratum check!**): `41467_2024_48173_MOESM4_ESM.xlsx`, `41467_2024_48173_MOESM5_ESM.xlsx`, `41467_2024_48173_MOESM11_ESM.zip`
  - `10.1038/s41467-021-22941-3` (`PMC8080631`, **Seed #1**, `corresponding_last`): `41467_2021_22941_MOESM4_ESM.zip`
  - `10.1038/s41467-026-76209-9` (`PMC13562552`, `middle`, Lead PI: Keqiang Ye): `41467_2026_76209_MOESM4_ESM.xlsx`
  - `10.1038/s41467-026-68375-7` (`PMC12808801`, `middle`, 2026 *Nat Commun*): `41467_2026_68375_MOESM2_ESM.xlsx`, `41467_2026_68375_MOESM5_ESM.xlsx`
  - `10.1038/s42255-021-00468-7` (`corresponding_last`, 2021 *Nat Metab*)
  - `10.1038/s42255-024-01051-6` (`first`, 2024 *Nat Metab*)

---

## 5. Hygiene & Verification

- `server home-path` path leaks across all 5 deliverables: **0**
- Raw email address leaks across all 5 deliverables: **0**
- Bulky temp directories on R2 cleaned before completion.
- Calibrated forensic language maintained throughout (reproducible quantitative anomalies & investigation priority tiers, no unchallenged fraud assertions).
