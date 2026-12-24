**[简体中文](../../具体案例/魏海明_中国科学技术大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Haiming Wei (USTC): Full-Career Multi-Modal Scientific Data Integrity Dossier

> **Subject**: Haiming Wei (魏海明), Division of Life Sciences and Medicine, University of Science and Technology of China (USTC) / First Affiliated Hospital of USTC (Immunology)  
> **Identifier**: ORCID `0000-0002-1675-6502` (manually purged homonym contamination from OpenAlex `A5012198733` and `A5124152151`)  
> **Audit Date**: 2026-12-24 · **Access Boundary**: 100% legal open-access (raw Springer Nature OOXML/`.xls` Source Data, PMC JATS XML, AWS S3 `pmc-oa-opendata` figures, and direct HTTP-200 OA PDFs; **zero restricted PDFs, zero personal data**)

---

## Executive Summary

Assessing a prolific scientist's data integrity invites two classic errors. The first is sloppy disambiguation—attributing someone else's retraction to a target researcher simply because they share a romanised surname. The second is tunnel vision—magnifying a handful of anomalous spreadsheets without setting them beside the clean workbooks, images, and sequences across the rest of a three-decade career. This full-career, three-modality audit of **Haiming Wei**, an immunologist at the University of Science and Technology of China (USTC), avoids both traps and delivers a **sharply bounded, strictly fair-attributed** ledger of public evidence.

Zero-homonym disambiguation screened `361` candidate records and purged **`32` homonyms and non-matches**. The single most consequential safeguard caught a database error in OpenAlex cluster `A5012198733`, which had erroneously merged a **Johns Hopkins University `H. Wei`** *Oncogene* 2023 **Retraction Note (`10.1038/s41388-023-02720-8`)** and its 2021 Correction (`10.1038/s41388-020-01618-z`) into Wei's profile. Both Baltimore papers were purged before analysis. Across the resulting **`322` verified primary career papers (1994–2026)**, the official publication record shows **`0` Retractions, `0` Expressions of Concern (EOCs), and `9` Corrections/Errata (2.8%)**.

Across the three forensic modalities, findings separate cleanly:

1. **Three Nature-Portfolio Source Data Excel Anomalies Re-Verified Verbatim**: All `3/3` legally harvested Nature-portfolio seed papers—*Nature Communications* 2021 (`10.1038/s41467-021-24412-1`, last + co-corresponding `14/14`), *Nature Communications* 2026 (`10.1038/s41467-026-69620-9`, co-corresponding non-last `6/7`), and *Nature Immunology* 2025 (`10.1038/s41590-025-02178-8`, co-corresponding non-last `9/10`)—reproduced exact cell-level contradictions directly from raw OOXML or legacy `.xls` binaries (1-day-shifted 15-day clones across patient groups, 9 consecutive fetal lengths duplicated inside the same `DMEM` column, and 7 identical `Annexin V+ K562 (%)` values plotted against incompatible `Green/Red` X-coordinates). Two non-Nature master-ledger seeds (*Cell Reports Medicine* 2024 and *Frontiers in Immunology* 2025) were blocked by publisher JS/bot-check gates and were not bypassed; they are retained transparently as prior seed records rather than counted as newly re-harvested verifications.
2. **All Seven Newly Audited OA Excel Control Papers Are Clean (`7/7`, 100.0%)**: Spanning `4/4` senior/co-corresponding papers and `3/3` middle-author papers (`31` workbooks total), **zero new unflagged Source Data anomalies** were detected outside the prior seed list.
3. **Sequence BLAST (`30/30`) and Closed-Form Table Math (`142/142`) Are 100% Clean**: Across `142` legal OA PMC JATS XML articles—including `30` oligonucleotide papers (`299` entries, `260` unique sequences)—`blastn-short` acquitted all `31/31` automated mismatch flags verbatim against HGNC aliases, cloning/adapter sequences, and XML context (`0` confirmed defects). All `142/142` papers passed closed-form `OR/HR/RR` table arithmetic checks (`0` errors).
4. **Cell-Line Screening Flags Only Three Pre-2017 Historical Tier-2 (HeLa) Papers (`139/142`, 97.9% Clean)**: Three older articles used `HEp-2` (and in 2008 also `HO-8910`) without disclosing their well-known HeLa-contaminated origin in ICLAC v14 Table 1. None post-date 2016.
5. **Full-Career Legal OA Image Forensics Are 100% Clean (`115/115`)**: Across `115` legally harvested OA papers (`5,708` atomic sub-panels, `257,226` pairs tested, and `24/24` visually inspected 300-DPI Inferno diffmap plates), **zero image duplications or manipulations** were confirmed. As a scope disclosure, `190/305` paywalled or embargoed papers lie outside the legal OA image-audit boundary and are not extrapolated.

> **Neutral Framing**: This dossier renders neither administrative verdicts nor moral judgments. Without laboratory notebooks, raw instrument exports, or formal author responses, it serves as a reproducible ledger of public evidence—pinpointing the exact spreadsheets that warrant technical clarification while crediting the author's clean record across images, sequences, table arithmetic, recent cell-line reporting, and all newly audited companion workbooks.

![Haiming Wei (USTC): Full-Career Authorship Profile & Multi-Modal Audit](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Zero-Homonym Disambiguation & Critical Safeguard

Romanised names such as `H. Wei` and `Haiming Wei` collide frequently across Chinese and international biomedical databases. Anchoring records to ORCID `0000-0002-1675-6502`, OpenAlex clusters (`A5012198733`, `A5124152151`), and explicit USTC / First Affiliated Hospital of USTC / Anhui Provincial Hospital affiliations yielded a strictly disambiguated career corpus.

| Metric | Excel / Career Ledger | Seq / XML Ledger | Image Audit Ledger | Scope Note |
|---|---:|---:|---:|---|
| Raw candidate records | 361 | 523 | 416 | Modality-specific retrieval windows |
| Homonyms / non-matches purged | **32** | 221 | 111 | Verified via affiliation, co-authors, and topic |
| **Verified primary articles** | **322** (1994–2026) | 302 (2002–2026) | 305 (2002–2026) | Master career ledger extends back to 1994 |
| Standalone notice records | 7 | 3 (in-corpus notices) | 5 | Excluded from primary denominators |
| **Retractions** | **0** | **0** | **0** | Live PubMed + Crossref check |
| **Expressions of Concern (EOCs)** | **0** | **0** | **0** | Live PubMed + Crossref check |
| **Corrected / erratum primary papers** | **9** | 4 (OA subset) | — | Full list in Section 2 |

> **Critical Homonym Safeguard (Preventing a False Retraction Attribution)**  
> OpenAlex `A5012198733` erroneously merged **Johns Hopkins University `H. Wei`**'s *Oncogene* 2023 Retraction Note (`10.1038/s41388-023-02720-8`) and 2021 Correction (`10.1038/s41388-020-01618-z`). Both were verified as Baltimore records and **permanently purged**. Additional purged homonyms include Guangxi People's Hospital pathology `Hai-Ming Wei` (`10.1097/md.0000000000009799`, `10.1371/journal.pone.0178692`, `10.1016/j.ultrasmedbio.2019.05.013`), Yangtze University `H Wei` (`eurrev_202004_20816`, `eurrev_201810_16036`), and Weifang TCM `H Wei` (`eurrev_201807_15355`).

**Authorship role breakdown across the `322` primary career articles** (sanitized table: [`career_ledger_322.csv`](../../具体案例/魏海明_中国科学技术大学/tables/career_ledger_322.csv)):
- **Last + co-corresponding**: `85` (26.4%)
- **Co-corresponding (non-last)**: `26` (8.1%)
- **Last only**: `10` (3.1%)
- **First author**: `9` (2.8%)
- **Middle author**: `185` (57.5%)
- **Unknown role**: `7` (2.2%)

---

## 2. Official Editorial Notice Census (0 Retractions · 0 EOCs · 9 Corrections/Errata)

Dual-source verification via PubMed `CommentsCorrections` and Crossref `updated-by` linkages confirms **zero retractions and zero expressions of concern**, with **9 corrected primary papers (2.8%)** across 1994–2026 (machine-readable table: [`official_notices_9.csv`](../../具体案例/魏海明_中国科学技术大学/tables/official_notices_9.csv)):

| Year | Journal | Primary DOI (PMID) | Role | Notice Type | Notice DOI (PMID) |
|---:|---|---|---|---|---|
| 2007 | *Hepatology* | `10.1002/hep.21872` (`17626270`) | — | Erratum | *Hepatology* 2007;46(4):1314 |
| 2011 | *Hepatology* | `10.1002/hep.23983` (`21140473`) | — | Erratum | *Hepatology* 2011;53(2):720 |
| 2014 | *J Exp Med* | `10.1084/jem.20140625` (`25366965`) | middle | Correction | `10.1084/jem.2014062511242014c` |
| 2017 | *Nat Commun* | `10.1038/ncomms13839` (`28067223`) | middle | Erratum | `10.1038/ncomms15265` (`28382974`) |
| 2018 | *Nat Commun* | `10.1038/s41467-018-07405-5` (`30451860`) | middle | Author Correction | `10.1038/s41467-018-07854-y` (`30622268`) |
| 2018 | *Cancer Res* | `10.1158/0008-5472.can-18-1049` (`30232222`) | — | Correction | `10.1158/0008-5472.can-19-0630` (`30936078`) |
| 2022 | *Bone Res* | `10.1038/s41413-022-00232-x` (`36289197`) | — | Correction | `10.1038/s41413-022-00238-5` (`36376272`) |
| 2022 | *Blood* | `10.1182/blood.2022015474` (`35981475`) | last + co-corr | Erratum | `10.1182/blood.2023020134` (`37052937`) |
| 2025 | *Br J Cancer* | `10.1038/s41416-025-03065-7` (`40437020`) | co-corr (non-last) | Correction | `10.1038/s41416-025-03220-0` (`41053164`) |

---

## 3. Legal OA Source Data Excel Forensics (10 Downloaded Papers / 36 Workbooks)

All downloaded workbooks were parsed directly from raw OOXML (`xl/worksheets/*.xml`) or legacy `.xls` (`xlrd`) binaries—never from rendered screenshots (full ledger: [`verified_anomalies_and_controls.csv`](../../具体案例/魏海明_中国科学技术大学/tables/verified_anomalies_and_controls.csv)).

### 3.1 Seed Paper Re-Verification (3 Nature-Portfolio Confirmed · 2 Non-Nature Gate-Blocked)

| DOI (Year / Journal) | Pos / N | Role (Co-Corresponding) | WBs / Formulas | Verdict | Key Verbatim Evidence |
|---|---:|---|---:|---|---|
| `10.1038/s41467-021-24412-1`<br>(2021 *Nat Commun*) | **14 / 14** | **Last + co-corr**<br>(Zimin Sun; Zhigang Tian; **Haiming Wei**) | 1 / 0 | **Confirmed Tier-1** (raw OOXML) | `MOESM4` sheet `Figure 2g` (`R366:R381`): multiple **1-day-shifted exact 15-day clones** across **PES and Non-PES patient groups** — `B366:B380 == N367:N381` `[1.3, 1.17, 0.82, 0.27, 0.09, 0, 0, 0, 0, 0, 0.1, 0.25, 0.47, 0.75, 1.11]`; `C366:C380 == G367:G381` `[0.28, 0.31, 0.15, 0.1, 0, 0, 0, 0.02, 0, 0, 0.02, 0.04, 0.06, 0.12, 0.28]`; `F366:F380 == H367:H381` `[0.63, 0.57, 0.34, 0.1, 0, 0, 0, 0, 0, 0, 0.07, 0.22, 0.53, 0.93, 1.87]`. Same 1-day shifts recur in `Figure 2f` (`C:G`, `F:H`, `B:N`, `L:O`). |
| `10.1038/s41467-026-69620-9`<br>(2026 *Nat Commun*) | 6 / 7 | **Co-corr (non-last)**<br>(**H. Wei**; Binqing Fu) | 1 / 2,889* | **Confirmed Tier-1** (raw OOXML) | `MOESM4` sheet `Fig7e`: **9 consecutive fetal lengths duplicated inside the same `DMEM` column** — `A3:A11 == A12:A20 = [8.35, 8.53, 8.76, 8.18, 8.27, 7.76, 8.26, 8.3, 8.87]` mm. Also `Fig7e!F17:F25 == Fig S9g!E20:E28` (`MHV` fetal weights g: `[0.0526, 0.0455, 0.0567, 0.0591, 0.0563, 0.0485, 0.0464, 0.0549, 0.0597]`). *All 2,889 formulas are benign `=VLOOKUP()` links.* |
| `10.1038/s41590-025-02178-8`<br>(2025 *Nat Immunol*) | 9 / 10 | **Co-corr (non-last)**<br>(Dongyao Wang; Chen Ding; **Haiming Wei**; Yi Wang) | 2 / 0 | **Confirmed Tier-1** (raw `.xls`) | `MOESM5` (`xlrd`): `Fig.1q` (`R278:R291`) vs `Fig.2j` (`R159:R172`) plot the **identical 7 `Annexin V+ K562 (%)` values** (`6.62, 7.45, 8.07, 9.96, 13.45, 16.17, 17.85`) against **incompatible `Green/Red` X-coordinates** — rows `+1..+4` agree on both X and Y, while rows `+5..+7` retain identical X (`0.953216, 0.955951, 0.974644`) yet diverge on Y (`[13.45, 16.17, 17.85]` vs `[11.28, 12.12, 13.45]`), shifting `13.45/16.17/17.85` to X=`[0.974644, 1.061774, 1.090935]` in `Fig.2j`. |
| `10.1016/j.xcrm.2024.101476`<br>(2024 *Cell Rep Med*) | 12 / 12 | **Last + co-corr**<br>(Weidong Zhao; Binqing Fu; **Haiming Wei**) | 0 / — | Gate-blocked (prior seed) | `PMC10983113` returned an automated-access challenge page; Europe PMC supplementary stream timed out. Not bypassed; retained transparently as a prior master-ledger seed. |
| `10.3389/fimmu.2025.1565797`<br>(2025 *Front Immunol*) | 11 / 11 | **Last + co-corr**<br>(**Haiming Wei**) | 0 / — | Gate-blocked (prior seed) | Frontiers supplementary files are JS-rendered; `PMC11994419` returned a challenge page. Not bypassed; retained transparently as a prior master-ledger seed. |

### 3.2 Seven Newly Audited OA Excel Control Papers (7 / 7 Clean)

Every newly downloaded OA Excel paper outside the seed list (`31` workbooks) passed cleanly with **zero new unflagged anomalies**:

- **Senior / Co-Corresponding Controls (`4/4` Clean)**:
  - `10.1038/s41590-023-01462-9` (2023 *Nat Immunol*, `14/14` last + co-corr, `14` WBs, `21` benign formulas): cross-sheet match in `MOESM24` is a benign plotting copy of the same Seahorse kinetic table.
  - `10.1186/s13073-022-01049-3` (2022 *Genome Med*, `11/13` co-corr non-last, `1` WB, `142` benign formulas): `Table S3` holds DESeq-normalized bulk RNA-seq counts (40k+ genes), where repeated floats reflect low integer reads multiplied by a shared size factor.
  - `10.1038/s41390-026-04994-6` (2026 *Pediatr Res*, `10/10` last + co-corr, `1` WB, `0` formulas, `0` duplicate vectors).
  - `10.1186/s12967-024-05829-w` (2024 *J Transl Med*, `8/8` last + co-corr, `1` WB, `0` formulas, `0` duplicate vectors).
- **Middle-Author Controls (`3/3` Clean)**:
  - `10.1038/s41421-020-00236-z` (2021 *Cell Discov*, `19/20` middle, `3` WBs, `0` formulas, `0` duplicate vectors).
  - `10.1038/s41467-020-17834-w` (2020 *Nat Commun*, `21/24` middle, `11` WBs, `0` formulas, `0` duplicate vectors).
  - `10.1038/s41467-021-25803-0` (2021 *Nat Commun*, `11/14` middle, `1` WB, `0` formulas, `0` duplicate vectors).

---

## 4. Sequence BLAST, Closed-Form Math & Cell-Line Screening (142 OA PMC JATS XMLs)

- **Oligonucleotide `blastn-short` (`30/30 = 100.0%` Clean)**: Across `142` valid PMC JATS XML papers, `30` contained extractable oligonucleotide sequences (`299` entries, `260` unique sequences). Searched against local `hg38`/`mm39`/`rat` references and remote NCBI `nt`, the corpus yielded **`0` verbatim `F == R` duplicates** and **`0` negative-control target hijacks**. All **`31/31` automated mismatch flags** were acquitted verbatim against official HGNC gene aliases (`IL8→CXCL8`, `B7-H6→NCR3LG1`, etc.), XML neighbor-row parsing offsets, pLKO hairpins, `CACCG` sgRNA overhangs, Nextera adapters, and microbial/viral primers.
- **Closed-Form `OR/HR/RR` Table Math (`142/142 = 100.0%` Clean)**: One automated alert (`PMC4742128`, 2015 *Oncotarget*) was acquitted verbatim as three separate point hazard ratios (`HR: 0.43, 0.71, 0.17, respectively; P = 0.0004, 0.049, < 0.0001; Table 2`), leaving zero true arithmetic errors.
- **ICLAC v14 Table-1 Cell Lines (`139/142 = 97.9%` Clean; 3 Pre-2017 Tier-2 Papers)**: After clearing `19` acronym and media false hits (`CHB`, `CCL3`, `McCoy's 5a`, `T-1`, and a `HEK 239T` typo), **three historical pre-2017 papers** showed undisclosed HeLa-contaminated lines:
  1. `PMC2242792` (2008 *BMC Cancer*, `10.1186/1471-2407-8-12`, middle): `HO-8910` (written `HO8910`) and `HEp-2` (written `Hep2`).
  2. `PMC4363902` (2015 *PLoS ONE*, `10.1371/journal.pone.0121258`, last + co-corr): `HEp-2` (used for RSV propagation).
  3. `PMC4749330` (2016 *PLoS ONE*, `10.1371/journal.pone.0149075`, middle): `HEp-2` (xenograft tumor model).

---

## 5. Full-Career Legal OA Image Forensics (115 / 115 Clean)

Using AWS S3 `pmc-oa-opendata` (`111` papers) and direct legal OA PDFs (`4` papers), the image audit covered **`115` papers** (`680` native figures, **`5,708` atomic sub-panels and rasters**):

- **Pairwise Screening**: `233,116` intra-paper pairs + `24,110` cross-paper pairs = **`257,226` total pairs tested**.
- **Visual Verification**: `0` cross-paper dual-fluorescence geometric hits occurred. All `24/24` top-scoring diverse 300-DPI Inferno diffmap plates were visually inspected and cleared as benign (reusable pathway schematics, bar/table templates, multi-channel fluorescence splits, overview/subset t-SNE views, and axis-label matches).
- **Verdict**: **`0` confirmed image duplications or manipulations (`115/115 = 100.0%` clean)**.
- **Scope Boundary**: `190/305` (62.3%) disambiguated career papers were paywalled or embargoed without legal OA access and are excluded from image-audit extrapolation.

---

## Companion Machine-Readable Tables

- [`career_ledger_322.csv`](../../具体案例/魏海明_中国科学技术大学/tables/career_ledger_322.csv) — Zero-homonym 322-paper primary career ledger (1994–2026, sanitized, zero PII)
- [`official_notices_9.csv`](../../具体案例/魏海明_中国科学技术大学/tables/official_notices_9.csv) — All 9 corrected/erratum primary papers linked to official notices (0 retractions, 0 EOCs)
- [`verified_anomalies_and_controls.csv`](../../具体案例/魏海明_中国科学技术大学/tables/verified_anomalies_and_controls.csv) — All 12 Excel seed/control papers, 3 pre-2017 Tier-2 cell-line records, and clean modality denominators
