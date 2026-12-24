**[简体中文](../../具体案例/王艳_中国医学科学院肿瘤医院_低异常对照/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Contrast Control Dossier: Yan Wang (Cancer Hospital, CAMS & PUMC · SKLMO)

> **Dossier Classification: Full-Career Clean / Low-Anomaly Contrast Control**  
> **Subject:** Yan Wang, State Key Laboratory of Molecular Oncology (SKLMO) / Key Laboratory of Cancer and Microbiome, National Cancer Center / Cancer Hospital, Chinese Academy of Medical Sciences & Peking Union Medical College (CAMS & PUMC)  
> **Primary Identity Anchor:** ORCID `0000-0003-2563-255X` (epigenetics, chromatin remodeling, and histone modifiers: `SETDB1`, `KDM5B`, `PRMT6`, `CARM1`, `CRL4B`, `USP7`, `JAB1`, `NuRD`)  
> **Bottom Line:** Under strict ORCID disambiguation and a 0%-false-positive adjudication gate, **OA Source Data Excel (`0/11` L1), OA Image Forensics (`0/29` L1 across 165 full-resolution figures, 1,813 atomic tiles, 100,472 evaluated pairs, and 41/41 visually inspected plates), closed-form XML table math (`0/16` L1), and the official retraction/EOC census (`0/116`) all returned zero confirmed anomalies.** Across the entire audited record, only **1** minor copy-paste primer error (`GAPDH F == R`), **1** qualified cross-species primer row-label anomaly, and **2** historical ICLAC cell-line records (`L2`) were identified.

---

## 1. Why a Serious Integrity Investigation Must Publish Clean Controls

Selection bias is the quietest failure mode in investigative forensics. If an audit publishes only high-risk or anomalous records while hiding researchers from the **exact same institutional ecosystem** who passed the **exact same automated checks** cleanly, readers have no way to tell whether the pipeline detects real problems or merely manufactures false alarms.

Publishing Yan Wang's full-career dossier serves three essential calibration purposes:

1. **Demonstrating a 0% false-positive rate on clean data.** Across Excel, images, oligonucleotide BLAST, and XML table arithmetic, raw automated scripts fired **290 initial alerts** (3 Excel, 239 image pairs, 39 BLAST flags, 9 table-math alerts). After disciplined verification and false-positive screening (FP-2, FP-6, split-channel fluorescence exclusion rules, published-notice verification rules), **288 of 290** were systematically acquitted—yielding **0.0% confirmed L1** in both the OA Excel and OA image pipelines.
2. **Showing why name-based aggregation fails without ORCID disambiguation.** "Yan Wang" is an extraordinarily common name. Inside **CAMS Cancer Hospital alone**, PubMed per-author affiliations and ORCIDs separate **at least three distinct researchers** sharing that name. Relying on uncurated aggregator profiles would contaminate a basic epigenetics laboratory with unrelated clinical lung-cancer and nursing systematic reviews.
3. **Separating mundane clerical slips from systemic fabrication.** Even in a thoroughly clean publication record, occasional low-grade hygiene slips—a duplicated `GAPDH` primer string, a possible mouse/human row-label swap, or legacy HeLa-derived cell lines (`L2`)—do occur. Recording them candidly reinforces, rather than weakens, the overall finding of zero retractions, zero Excel manipulation, and zero image duplication.

![Yan Wang full-career low-anomaly contrast control profile](figures/fig1_clean_control_profile_en.png)

---

## 2. Homonym Disambiguation & Corpus Boundaries

In OpenAlex, author profile `A5100322938` merges **979 works** across unrelated institutions and cannot be used raw. This audit enforced a three-anchor filter (**ORCID + institutional/SKLMO affiliation + epigenetics research lineage**) to quarantine homonyms strictly:

| Identity Class | ORCID | Affiliation / Research Domain | Action |
|---|---|---|---|
| **Target PI: Yan Wang** | `0000-0003-2563-255X` | SKL Molecular Oncology (epigenetics, `CRL4B`, `KDM5B`, `SETDB1`, `NuRD`) | **Included** |
| Excluded Homonym #1 | `0000-0002-1743-6383` | Dept. of Medical Oncology (clinical lung cancer, `KRAS`, `EGFR-TKI`, immunotherapy) | **Quarantined** (incl. `PMID:36068203` / *STTT* 2022; 25 records purged in seq audit) |
| Excluded Homonym #2 | `0000-0002-1582-1317` | Dept. of Medical Oncology (nursing, cognitive frailty, VTE reviews) | **Quarantined** |
| Excluded Homonym #3 | `0000-0002-8302-3704` | Separate esophageal-cancer lineage (13 works flagged in image search) | **Quarantined** |

* **Primary Career Ledger (Excel & Official Notice Census):** From 1,688 candidate PMIDs, **120 strictly verified records** were retained (**116 original articles/reviews** + 4 linked erratum notice records; 122 non-matching PMIDs quarantined), spanning 2006–2027 (including ahead-of-print/issue dates).
  * **Career Eras (116 original articles):** `CAMS_SKL` **95** (81.9%), Tianjin Medical University (`TMU`) **9** (7.8%), Peking University (`PKU`) **8** (6.9%), Capital Medical University (`CMU`) **4** (3.4%).
  * **Authorship Roles (116 original articles):** `LAST` **35** (30.2%), `CO_CORR` **5** (4.3%), `FIRST` **3** (2.6%), `MIDDLE` **73** (62.9%).
  * **Denominator Transparency:** Because each of the three forensic tracks ran independent legal-OA API snapshots with slightly different expansion rules (the primary ledger included coauthor-anchored records, while the sequence and image pipelines tightened directly on exact ORCID + SKLMO terms), their working denominators differ slightly: **55 papers** in primer/XML (40 PMCIDs, 37 full-body XMLs) and **56 records** in OA images (52 ORCID-verified + 4 flagged `NO_ORCID` SKLMO epigenetics candidates, of which 29 carried downloadable PMC OA figures). The sanitized 116-article ledger is available at [career_ledger_116.csv](../../具体案例/王艳_中国医学科学院肿瘤医院_低异常对照/tables/career_ledger_116.csv).

---

## 3. Multi-Modal Forensic Audit Summary

| Forensic Modality | Papers Audited | Fine-Grained Units Checked | Raw Alerts | FP Acquitted | Confirmed L1 | Qualified L1 | Demoted L2 | Clean Rate |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| **Official Retractions / EOC** | 116 | 120 DOIs (PubMed + Crossref) | 0 | 0 | **0** | 0 | 0 | **100.0%** |
| **OA Source Data Excel (OOXML)** | 11 | 33 workbooks (LAST:2, FIRST:1, MIDDLE:8) | 3 | 3 | **0** | 0 | 0 | **100.0%** |
| **OA Image Forensics (RootSIFT+USAC)** | 29 | 165 figs, 1,813 tiles, 100,472 pairs, 41 plates | 239 | 239 | **0** | 0 | 0 | **100.0%** |
| **Closed-Form Table Math (XML)** | 16 | 16 papers with structured XML tables | 9 | 9 | **0** | 0 | 0 | **100.0%** |
| **ICLAC v14 Cell Lines** | 37 | 37 full-body JATS XMLs (0 Table-2 hits) | 2 | 0 | **0** | 0 | 2 | **94.6%** |
| **Primer / Oligo BLAST** | 10 | 782 rows, 2,984 oligos, 1,195 unique seqs | 39 | 37 | **1** | 1 | 0 | **80.0%** |

Machine-readable summary: [multimodal_audit_summary.csv](../../具体案例/王艳_中国医学科学院肿瘤医院_低异常对照/tables/multimodal_audit_summary.csv).

---

## 4. Evidence & False-Positive Adjudication by Modality

### 1. Official Retraction, EOC, and Correction Census (0 Retractions / 0 EOCs)

Checking all 120 primary DOIs (after correcting 50 XML-parsed DOIs from cited-reference nodes to primary `<PubmedData>` nodes) across both PubMed and Crossref returned **0 retractions** and **0 Expressions of Concern**.

**Six** distinct original papers carry published corrections or errata—**all six (`6/6`) are `MIDDLE`-author collaborations**, with **zero** official notices on any `LAST`, `CO_CORR`, or `FIRST`-author paper:

* `PMID:19509332` (*Proc Natl Acad Sci U S A*, 2009, `MIDDLE`) — Correction `10.1073/pnas.2426753122` (2025-02-06)
* `PMID:27557628` (*Nat Commun*, 2016, `MIDDLE`) — Correction `10.1038/ncomms13462` (2016-11-04; Figure 1 formatting/presentation)
* `PMID:30131072` (*Mol Cancer*, 2018, `MIDDLE`) — Correction `10.1186/s12943-026-02586-w` (2026-02-09)
* `PMID:30714292` (*Mol Oncol*, 2019, `MIDDLE`) — Correction `10.1002/1878-0261.12784` (2020-09-10; detected via Crossref)
* `PMID:30876762` (*EBioMedicine*, 2019, `MIDDLE`) — 2 Errata: `10.1016/j.ebiom.2019.05.001` & `10.1016/j.ebiom.2020.103041`
* `PMID:30975989` (*Nat Commun*, 2019, `MIDDLE`) — Author Correction `10.1038/s41467-020-19641-9` (2020-11-12)

### 2. Legal OA Source Data Excel Audit (0/11 Confirmed L1)

Legal OA harvesting via Springer Nature static endpoints and EuropePMC yielded **11 papers / 33 Excel workbooks** (`LAST`: 2, `FIRST`: 1, `MIDDLE`: 8). **Eight** papers (including both `LAST`-author studies, `PMID:31685800` and `PMID:33953349`) raised zero automated alerts. All **three** raw-flagged papers were refuted as textbook benign artifacts:

1. **`PMID:30975989`** (*Nat Commun*, 2019, `MIDDLE`, already corrected): 8 subvector matches reflect identically labeled `Signature.3` / `ESCC508_signature3` cohort vectors shared between Main Fig 4c and Supp Figs 8 & 9a (**FP-2 / published-notice verification rules**).
2. **`PMID:37723144`** (*Cell Discov*, 2023, `FIRST`): 1 `CONST_RATIO_PAIR` alert in `TableS7` compares `qvalue` vs `p.adjust`, producing a constant ratio of `0.903646`—the exact mathematical scaling factor $\hat{\pi}_0 = 0.903646$ between Storey's `qvalue` and Benjamini-Hochberg `p.adjust` (**FP-6**).
3. **`PMID:40925909`** (*Signal Transduct Target Ther*, 2025, `MIDDLE`): 7 subvector hits compare the master sheet `mutated genes` against its filtered subset `mutated genes (mutsigcv<0.05)` (**FP-2**).

### 3. Full-Career OA Image Forensics (0/29 Confirmed L1)

Across **29 OA papers** with downloadable full-resolution PMC figures, the pipeline extracted **165 figures** and **1,813 atomic tight-grid tiles** (`photo_microscopy`: 856, `wb_membrane`: 541, `facs`: 299, `fluorescence_rgb`: 117) and verified **100,472 tile pairs** (77,897 exhaustive intra-paper + 22,575 cross-paper global FLANN `orig`/`hflip`).

Raw RootSIFT/USAC_MAGSAC returned **239 hits**. After suppressing 59 nested self-overlaps (`IoA >= 0.35`) and 34 aligned same-figure split-channel fluorescence matches, **146 priority candidates** remained (`A_cross_paper`: 6, `B_diff_fig`: 4, `C_flipped_rot`: 0, `E_nonaligned_fluor`: 9, `D_samefig_nonfluor`: 127). Visual inspection of **41/41** priority and representative Inferno diffmap plates acquitted every single candidate:

* **Cross-paper (`6/6`):** Border and label-font collisions (`CUL4B`, `DDB1`, `ROC1`) across distinct assays (`GST-pull-down` vs `IP`) with non-matching band morphology.
* **Different-figure fluorescence (`4/4`):** SIFT locked onto vertical text labels (`Flag-GPER-V375A`), scale bars, or white grid borders; cell count and morphology differ clearly.
* **Same-figure non-aligned fluorescence (`9/9`):** Textbook **split-channel fluorescence exclusion rules benign channel overlay** in `PMC5342396` (single green `Flag` channel vs merged `Flag/NHERF1/DAPI`) plus grid-template collisions.
* **Circadian loading-strip cluster (`PMC10190619` Fig 6):** Shared 0–24 h light/dark vector axis bars drove elevated similarity scores; band-only NCC and plate inspection confirmed distinct band shapes, widths, and spacing across all lanes.

### 4. Primer BLAST & Historical ICLAC Cell Lines (Minor Findings Only)

Among 10 sequence-bearing papers (782 rows, 2,984 sequences, 1,195 unique oligos BLASTed via `blastn-short` against Human+Mouse RefSeq RNA), **8/10 (`80.0%`)** were completely clean and **37 of 39** raw flags were benign aliases, typos, or column shifts. Two minor items are documented candidly:

| Verdict | Paper | Role | Finding |
|---|---|---|---|
| **Confirmed L1 (Minor Clerical)** | `10.3389/fonc.2023.1112020` (`PMC10183566`, *Front Oncol* 2023) | Last / Corr | Verbatim identical `GAPDH` primer pair in Table 1 (`F = R = GTCAACGGATTTGGTCGTAT`, incapable of exponential PCR). Classic copy-paste slip; the other 13 rows are clean. |
| **Qualified L1 (Species Label?)** | `10.1038/s41418-022-01010-2` (`PMC9613664`, *Cell Death Differ* 2022) | Last / Corr | Supplementary row labeled `Mouse Actin` (`GTACGCCAACACAGTGCT` / `CGTCATACTCCTGCTTGCTG`) matches **Human `ACTB`** (`0/0` mm) while showing 4-nt/5-nt 5′ mismatches vs Mouse `Actb`. Conservatively rated Qualified because both species are used in the study. |

Across **37 full-body JATS XMLs**, **35/37 (`94.6%`)** had zero ICLAC Table-1 hits (and `0/37` Table-2 hits). Two papers used legacy misidentified lines (harmonized strictly as **`L2`**, historical reagent risk rather than fabrication):

* `10.3389/fphar.2024.1445321` (`PMC11341457`, *Front Pharmacol* 2024, Last/Corr): `BGC-823`, `MGC-803`, `SGC-7901` (HeLa-contaminated backgrounds, no STR/ICLAC disclosure).
* `10.7150/thno.48314` (`PMC7797697`, *Theranostics* 2021, Last/Corr): `SMMC-7721` (HeLa-contaminated background; sourced from CAS cell bank, not claimed as ATCC).

### 5. Closed-Form XML Table Arithmetic (0/16 Confirmed Errors)

All **9** raw `fraction_pct_mismatch` alerts (located in `PMC10098217`, a middle-author clinical study) were acquitted as automated XML `colspan` header-shift artifacts, plus one minor printed column-header typo (`n=44` vs PSM arm size `n=42`).

---

## 5. Limitations & Scope

* **Legal OA Coverage:** Several recent `LAST`-author *Nature*-portfolio papers (*Cell Death Differ*, *Cell Death Dis*, *Oncogene*, 2024–2026) do not expose standalone `.xlsx` Source Data files on legal OA endpoints, leaving an audited `LAST`/`CO_CORR` Excel denominator of **2 papers (3 workbooks)**. In image forensics, 7 `xml_only` PMC records lacked downloadable figures and 20 `no_pmcid` records fell outside legal PMC OA access.
* **No Extrapolation:** Findings apply strictly to the publicly accessible, audited sample and make no claims about unpublished raw notebooks or paywalled supplements.

---

## Data Tables & Figure

* [career_ledger_116.csv](../../具体案例/王艳_中国医学科学院肿瘤医院_低异常对照/tables/career_ledger_116.csv) — Sanitized zero-PII ledger of 116 disambiguated original articles (2006–2027)
* [multimodal_audit_summary.csv](../../具体案例/王艳_中国医学科学院肿瘤医院_低异常对照/tables/multimodal_audit_summary.csv) — Multi-modal denominators, raw flags, FP acquittals, and final verdicts
* [fig1_clean_control_profile_en.png](figures/fig1_clean_control_profile_en.png) — 300-DPI summary profile chart
