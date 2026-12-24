**[简体中文](../../具体案例/黄昆_华中科技大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Kun Huang (School of Pharmacy, Tongji Medical College, HUST): Full-Career Scientific Data Integrity Dossier

> **Rank & Identifiers**: Rank 71 · ORCID `0000-0002-0808-2325` · OpenAlex `A5000945121` (conflated profile and API quota limit; primary corpus strictly anchored on PubMed XML, ORCID, and EuropePMC)  
> **Verified Affiliation**: School of Pharmacy, Tongji Medical College, Huazhong University of Science and Technology (HUST), Wuhan, China  
> **Audit Status**: Career disambiguation, official notice census, OA Source Data Excel forensics, oligo/XML forensics, and legal OA image forensics **all completed**  
> **Access Boundary**: 100% legal Open Access (Springer Nature raw OOXML/`.xlsx` workbooks, PMC JATS XML, PMC OA S3 figures, PubMed/Crossref official registries; **zero restricted PDFs, zero owner PII**)

---

## Executive Summary

Auditing the twenty-year publication record (2007–2027) of **Kun Huang**, a pharmacology investigator at Huazhong University of Science and Technology's School of Pharmacy, requires clearing two methodological hurdles first: a **massive homonym purge** (**`626`** non-Kun Huang, other-institution, and notice records removed from `771` raw PubMed candidates to yield **`146`** verified HUST papers) and a dense long-term collaboration with **Ling Zheng ([Rank 18 dossier](../Ling_Zheng_WHU/README.md), Wuhan University)** — **`87 / 146` (`59.6%`)** co-authored with Ling Zheng versus **`59 / 146` (`40.4%`)** independent.

Under strict zero-false-positive controls and fair authorship attribution, three legally open-access modalities converge on a sharply stratified picture:

1. **Official Publishing Record (`146` verified papers)**: **`0` Retractions**, **`0` Expressions of Concern**, and **`4` Author Corrections / Errata** (`1` shared with Ling Zheng: *Diabetes* 2007 `10.2337/db06-0789`; `3` independent: *Nat Commun* 2018, *Mol Immunol* 2019, and *MedComm* 2025).
2. **Modality I — Legal OA Source Data Excel Forensics (`5` *Nat Commun* workbooks, `0` `.xls`)**:
   - **Net-new independent unretracted L1 (fair attribution: middle author `17/29`, NOT corresponding)**: *Nat Commun* 2025 ([`10.1038/s41467-025-60123-7`](https://doi.org/10.1038/s41467-025-60123-7), `41467_2025_60123_MOESM4_ESM.xlsx`, **`0` formulas** across 21 sheets) exhibits three distinct OOXML anomalies: (i) **`FIG6!R67 (JNK)` vs `SFIG9!R25 (ERK)`** (`8/24` bit-for-bit identical 16-digit IEEE floats across two different proteins plus an exact **`-0.200000`** offset in Column `M`); (ii) **`FIG2!R54` vs `SFIG11!R32`** (`8/8` consecutive 6-decimal floats sharing identical trailing 4 digits with integer 1st/2nd-decimal shifts); and (iii) **`FIG1!R146` (genetic KO) vs `FIG8!R130` (drug inhibitor)** (cross-condition exact 6-decimal clones and trailing-digit-preserved offsets).
   - **Reconciled shared papers with R18 Ling Zheng**: `10.1038/s41467-023-40036-z` and `10.1038/s41467-023-39713-w` re-verified; `10.1038/s41467-022-31476-0` and `10.1038/s41467-024-53086-8` verified clean controls; two remaining shared seeds — *Adv Sci* 2025 (`10.1002/advs.202416401`, Wiley, not mirrored on PMC OA) and *Cell Death Dis* 2026 (`10.1038/s41419-026-08944-2`, BLAST modality) — remain fully aligned with the [Ling Zheng (WHU) dossier](../Ling_Zheng_WHU/README.md).
3. **Modality II — Oligo BLAST & PMC JATS XML Forensics (`70 / 70` full-body XMLs, `153` unique oligos)**:
   - **`0` L1 and `0` L2** across all **`36 / 70`** papers where Kun Huang is first or corresponding author, and across all **`32 / 70`** XMLs shared with Ling Zheng.
   - **Net-new independent middle-author (`2/14`) BLAST L1**: *PLoS One* 2013 (`PMC3868549`, [`10.1371/journal.pone.0082872`](https://doi.org/10.1371/journal.pone.0082872)) Table 1 qPCR primer pair labeled **`IL-6`** yields an exact **0-mismatch 248-bp amplicon targeting human `PPIL6`** (`0` mentions of `PPIL6` in body text).
   - **Independent middle-author (`4/14`) ICLAC v14 Table-1 L2**: *Cell Death & Disease* 2022 (`PMC9016081`, [`10.1038/s41419-022-04812-x`](https://doi.org/10.1038/s41419-022-04812-x)) reports experimental use of HeLa-contaminated hepatocyte line **`LO2`** (`CVCL_6926`, 21 body mentions) without STR authentication disclosure.
   - **Closed-form `OR/HR/RR` math & `statcheck`**: **`0 / 70`** errors.
4. **Modality III — Legal OA Image Forensics (`46` papers, `1,127` clean panels)**:
   - **`46 / 46` (`100.0%` CLEAN)**: Zero exact cross-paper MD5 matches; all **`35 / 35` rendered 300-DPI evidence plates** were visually inspected at high resolution with **`0` confirmed image duplications, splices, or cross-paper reuses**.

> **Fair Attribution & Scope Note**: This dossier makes no moral judgments or administrative recommendations. Across the audited OA XML and image corpora, Kun Huang's **independent senior/corresponding-author papers** returned zero new high-priority anomalies. Both net-new independent L1 hits (`s41467-025-60123-7` and `PMC3868549`) and the `LO2` cell-line note (`PMC9016081`) occur on **middle-author** collaborations, while previously confirmed seed anomalies concentrate in shared senior-author collaborations with Wuhan University's Ling Zheng. All flagged entries document reproducible spreadsheet or sequence discrepancies awaiting primary laboratory records, instrument exports, and author responses.

![Kun Huang (School of Pharmacy, Tongji Medical College, HUST): Full-Career Multi-Modal Audit Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Zero-Homonym Disambiguation & Official Notice Census

### 1.1 Purging `626` Homonyms and Non-Paper Records

Bibliometric records for "Kun Huang" suffer severe name collision — mixing in computational-pathology homonyms at Indiana University / Ohio State University as well as **same-university** cardiologist **Kai Huang** at HUST Union Hospital.

| Disambiguation Stage | Count | Verification Basis |
|---|---:|---|
| Raw PubMed candidate XML records | **771** | ORCID `0000-0002-0808-2325`, EuropePMC (`98` works), and targeted HUST/Pharmacy/Ling Zheng queries |
| **Homonyms & non-papers purged** | **626** | Sum of the four exclusion classes below |
| ├ Non-exact `Kun Huang` authorship | **443** | Includes HUST Union Hospital **Kai Huang** plus Kexin/Kang/Ke Huang |
| ├ Unverified affiliation | **126** | Lacking confirmed HUST / Tongji Medical College Pharmacy anchor |
| ├ Confirmed other-institution homonyms | **42** | Includes Indiana Univ / OSU computational pathology homonyms |
| └ Standalone Erratum / Correction notices | **15** | Removed from paper denominator and tracked separately |
| **True HUST career corpus** | **146** | Span **2007–2027**; retains **`3 / 3`** known shared seeds |
| ├ Shared with Ling Zheng ([R18](../Ling_Zheng_WHU/README.md)) | **87** (`59.6%`) | Contains all `3 / 3` shared seed L1 papers |
| └ Independent of Ling Zheng | **59** (`40.4%`) | Contains `3 / 4` Author Corrections and both net-new middle-author findings |

- **Authorship role breakdown (`146` papers)**: `last_corresponding` **`18`**, `last_author` **`44`**, `co_corresponding` **`31`**, `middle` **`53`** (`first` author `0`).

### 1.2 Official Publishing Notice Census (`125 / 145` DOIs Checked via Crossref + PubMed)

| Notice Status | Count | Papers & Official Notices | Shared w/ Ling Zheng |
|---|---:|---|---|
| **Retraction** | **0** | None detected | — |
| **Removal** | **0** | None detected | — |
| **Expression of Concern** | **0** | None detected | — |
| **Author Correction / Erratum** | **4** | (1) *Diabetes* 2007 (`10.2337/db06-0789` → *Diabetes* 56(5):1486)<br>(2) *Nat Commun* 2018 (`10.1038/s41467-018-06136-x` → `10.1038/s41467-025-58613-9`, Apr 2025)<br>(3) *Mol Immunol* 2019 (`10.1016/j.molimm.2019.02.004` → `10.1016/j.molimm.2021.03.013`, Sep 2021)<br>(4) *MedComm* 2025 (`10.1002/mco2.70064` → `10.1002/mco2.70552`, Dec 2025) | (1) **Yes**<br>(2) **No**<br>(3) **No**<br>(4) **No** |

---

## 2. Modality I: Legal OA Source Data Excel Forensics (`5` *Nat Commun* Workbooks)

### 2.1 Net-New Independent Discovery (Fair Attribution: Middle Author `17/29`, NOT Corresponding)

- **Paper**: [`10.1038/s41467-025-60123-7`](https://doi.org/10.1038/s41467-025-60123-7) (*Nat Commun* 2025, `PMC12130335`, PMID `40456736`)
- **Title**: *Myocardial mitochondrial antiviral signaling protein promotes heart Ischemia-reperfusion injury via RIG-I signaling in mice.*
- **Workbook**: `41467_2025_60123_MOESM4_ESM.xlsx` (`21` sheets, **`0` formulas**, `0` comments, `core.xml lastModifiedBy='kzy'`)
- **Attribution**: **Independent of Ling Zheng**. Kun Huang is **middle author `17/29`** (School of Pharmacy, Tongji Medical College, HUST). First author is Zhenyu Kang (consistent with metadata `'kzy'`); senior/corresponding authors are Desheng Hu (Union Hospital, HUST) and Andreas J R Habenicht (LMU Munich). Status: **unretracted**, no erratum.

| # | Anomaly Type | Sheet & Row Coordinates | Verbatim Raw-XML Evidence |
|---|---|---|---|
| **1** | Cross-protein exact float clone + exact offset | `FIG6!R67` (**`JNK`**) vs `SFIG9!R25` (**`ERK`**) | **`8 / 24`** cells (`D, E, F, G, H, I, L, N`) are bit-for-bit identical 16-digit IEEE floats across two distinct proteins: `0.9896584`, `1.165567`, `1.056787`, `1.036261`, `1.064476`, `1.069137`, `1.112817`, `1.106346`. Column **`M`** (`WT-Infarct area D:Y2`) shows an exact **`-0.200000`** shift (`1.274652` vs `1.074652`). |
| **2** | Systematic leading-digit editing across conditions | `FIG2!R54` (`NC-sh` / `MAVS-sh-IR`) vs `SFIG11!R32` (`WT-IR` / `wt+sp600125`) | **`8 / 8`** consecutive 6-decimal floats preserve trailing 4 digits with exact 1st/2nd-decimal offsets: `0.164228` vs `0.064228` (`-0.10`), `0.064601` vs `0.044601` (`-0.02`), `0.126652` vs `0.106652` (`-0.02`), `0.114383` vs `0.124383` (`+0.01`), `0.092547` vs `0.052547` (`-0.04`), `0.067654` vs `0.067654` (`0.00`), `0.02368` vs `0.03368` (`+0.01`), `0.040045` vs `0.060045` (`+0.02`). |
| **3** | Cross-condition duplication (genetic KO vs drug inhibitor) | `FIG1!R146` (`TUNEL`, `WT-IR` / `MAVS-KO`) vs `FIG8!R130` (`TUNEL+ %`, `WT-IR` / `WT+AS601245-IR`) | Exact 6-decimal clones (`MAVS-KO B:Y1=0.005721 == WT+AS601245-IR B:Y2=0.005721`; `B:Y2=0.005656 == B:Y3=0.005656`), plus trailing-digit-preserved offsets in `WT-IR` (`0.026316` vs `0.010316`; `0.022831` vs `0.012831`; `0.01849` vs `0.01649`). |

- **Zero-FP benign exclusions**: `FIG6 R135/R153 vs R185` (Seahorse OCR non-mitochondrial respiration at final timepoint `t=73.5698 min`) and quantized clinical creatine kinase isoenzyme values (fixed step `~8.3601`) were excluded as benign.

### 2.2 Reconciled Shared Workbooks & Seeds with R18 Ling Zheng

Numbers match the [Ling Zheng (Wuhan University) dossier](../Ling_Zheng_WHU/README.md) verbatim to prevent double-counting:

| Journal (Year) | DOI | Kun Huang Role | Formula Count (`wb_f`) | Verdict |
|---|---|---|---:|---|
| *Nat Commun* (2023) | [`10.1038/s41467-023-40036-z`](https://doi.org/10.1038/s41467-023-40036-z) | Co-corresponding | `37` | **Shared seed L1 confirmed** (`Fig. 5f` opposite genotypes `Cas9+Cis == KIM1 KO+Cis`, `6/6` identical 16-digit floats) |
| *Nat Commun* (2023) | [`10.1038/s41467-023-39713-w`](https://doi.org/10.1038/s41467-023-39713-w) | Middle | `338` | **Prior confirmed shared L1** (`Fig. 5` `C/EBPa == Cidec`; `Fig. 8` vs `Fig. S14` `90/90` cells) |
| *Nat Commun* (2022) | [`10.1038/s41467-022-31476-0`](https://doi.org/10.1038/s41467-022-31476-0) | Co-corresponding | `31` | **CLEAN** (same-cohort/genotype re-plots) |
| *Nat Commun* (2024) | [`10.1038/s41467-024-53086-8`](https://doi.org/10.1038/s41467-024-53086-8) | Co-corresponding | `4,970` | **CLEAN** (same-condition `E46K` and Raman shift axes) |
| *Adv Sci* (2025) | [`10.1002/advs.202416401`](https://doi.org/10.1002/advs.202416401) | Co-corresponding | — | Shared seed L1 (Wiley Source Data; not mirrored on PMC OA, not re-fetched) |
| *Cell Death Dis* (2026) | [`10.1038/s41419-026-08944-2`](https://doi.org/10.1038/s41419-026-08944-2) | Co-corresponding | — | Shared seed L1 (BLAST primer modality; see [Ling Zheng dossier](../Ling_Zheng_WHU/README.md); `0` OA Excel files) |

---

## 3. Modality II: Oligo BLAST & PMC JATS XML Forensics (`70 / 70` Full-Body XMLs)

All **`70`** verified legal OA PMC JATS XMLs (`2013–2026`, `0` unavailable; **`32`** shared with Ling Zheng, **`38`** independent; **`36`** first/corresponding, **`34`** middle) were screened with local human/mouse/rat RefSeq `blastn`, ICLAC v14, and closed-form `OR/HR/RR` math/`statcheck`.

- **Unique oligos extracted & BLASTed**: **`153`** across `20` papers (`114` exact RefSeq hits, `13` control/synthetic, `1` 1-mm, `5` 2–3 mm, `20` no local RefSeq hit).
- **Shared with R18 Ling Zheng (`32` XMLs)**: **`0` L1, `0` L2** (1 benign naming note: `PMC11149415` labels mouse `Cxcl15` primers as "Murine IL8").
- **Kun Huang first / corresponding subset (`36 / 70` XMLs)**: **`0` L1, `0` L2**.
- **Net-new independent middle-author findings (both unretracted)**:

| Tier | Paper (Year) | Kun Huang Role | Details |
|---|---|---|---|
| **L1 (BLAST wrong-target)** | *PLoS One* 2013 · `PMC3868549` · [`10.1371/journal.pone.0082872`](https://doi.org/10.1371/journal.pone.0082872) | Middle **`2/14`** (Indep.) | Table 1 qPCR pair labeled **`IL-6`** (`F: GAAGAGCGCCGCTGAGAAT`, `R: GTGCAGAGGGTTTAATGTCAACT`) yields an **exact 0-mismatch 248-bp amplicon targeting human `PPIL6`** across three Ensembl isoforms. `IL-6` appears twice in body text; `PPIL6` appears **`0` times**. |
| **L2 (ICLAC v14 Table 1)** | *Cell Death & Disease* 2022 · `PMC9016081` · [`10.1038/s41419-022-04812-x`](https://doi.org/10.1038/s41419-022-04812-x) | Middle **`4/14`** (Indep.) | Uses HeLa-contaminated hepatocyte line **`LO2`** (`ICLAC-00575` / `CVCL_6926`, **`21` body mentions**, incl. `Fig. 5H` and `Supplementary Fig. S4A`) with no STR authentication disclosure. |

- **False-positive purge & math scan**: `8` of `9` raw ICLAC Table-1 alerts purged as false positives (`AKI` acronym in 7 papers, `HEK 293T` in 2, `McCoy's 5A` medium in 1); **`0`** Table-2 hits; **`0 / 70`** closed-form math or `statcheck` errors.
- **Qualified / benign notes (not counted as L1/L2)**: `PMC5102749` (2016, middle `6/7`) `β-Tubulin` reverse primer has no `<=3 mm` local RefSeq hit (pending full `nt` check); `9` publisher-gated ESM papers documented transparently in [`seq_xml/report.md`](../../reports/ranked_author_full_audits/kun_huang/seq_xml/report.md).

---

## 4. Modality III: Legal OA Image Forensics (`46 / 46` CLEAN, `100.0%`)

After purging Union Hospital thoracic-surgery homonym `PMC12237782` and 2025 Author Correction notice `PMC11992044`, `81` OA PMCIDs were probed and **`46` clean papers** yielded legally downloaded PMC OA S3 figures (**`26`** shared with Ling Zheng, **`20`** independent) totaling **`1,127` raw sub-panels** (`577` primary bio-image panels; `797` in deep cross-paper screening).

- **Screening scale**: **`1,475`** intra/dihedral cross-paper candidate pairs (+ `113` deep cross-paper pairs); **`0` exact cross-paper MD5 matches**.
- **High-resolution visual verification**: All **`35 / 35` rendered 300-DPI evidence plates** (`30` intra, `1` cross full-figure, `4` cross sub-panel) were inspected at high resolution and **all cleared as benign** — including duplicate publisher graphical abstract PNGs (`PMC12867163`), color/grayscale print pairs (`PMC13772838`), swapped-lane Western blots with non-matching actin bands (`PMC3561302`), and same-group template matches (`PMC5566321` vs `PMC5130010`).
- **Final image verdict**: **`0 / 46` (`100.0%` CLEAN)** confirmed unauthorized image duplications, splices, or cross-paper reuses.

---

## 5. Cross-Links & Auditable Artifacts

- **Cross-linked dossier**: [Ling Zheng (Wuhan University, Rank 18)](../Ling_Zheng_WHU/README.md) · [Chinese version](../../具体案例/郑凌_武汉大学/README.md)
- **300-DPI four-panel chart**: [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png)
- **Chinese dossier**: [README.md](../../具体案例/黄昆_华中科技大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/黄昆_华中科技大学/figures/fig1_career_and_audit_profile.png)
- **Raw modality summaries**:
  - Modality I (Disambiguation / Notices / Excel): [`report.md`](../../reports/ranked_author_full_audits/kun_huang/excel_career/report.md) · [`summary.json`](../../reports/ranked_author_full_audits/kun_huang/excel_career/summary.json) · [`official_notices.csv`](../../reports/ranked_author_full_audits/kun_huang/excel_career/official_notices.csv)
  - Modality II (BLAST / ICLAC / XML): [`report.md`](../../reports/ranked_author_full_audits/kun_huang/seq_xml/report.md) · [`summary.json`](../../reports/ranked_author_full_audits/kun_huang/seq_xml/summary.json)
  - Modality III (Legal OA Image Forensics): [`image_forensics_summary.md`](../../reports/ranked_author_full_audits/kun_huang/images/image_forensics_summary.md) · [`image_forensics_summary.json`](../../reports/ranked_author_full_audits/kun_huang/images/image_forensics_summary.json)
