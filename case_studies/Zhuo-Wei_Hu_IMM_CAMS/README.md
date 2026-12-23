**[简体中文](../../具体案例/胡卓伟_中国医学科学院药物研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Zhuo-Wei Hu (IMM, CAMS & PUMC): Full-Career Data Integrity Dossier

**Institution**: Institute of Materia Medica, Chinese Academy of Medical Sciences & Peking Union Medical College (IMM, CAMS & PUMC), Beijing  
**Identifiers**: ORCID `0000-0001-8559-9371` · OpenAlex `A5064402983`  
**Scope**: **165** disambiguated primary research articles published 1983–2024 (notices tracked through 2026)  
**Supporting Data**: [career_ledger_165.csv](../../具体案例/胡卓伟_中国医学科学院药物研究所/tables/career_ledger_165.csv) · [official_notices.csv](../../具体案例/胡卓伟_中国医学科学院药物研究所/tables/official_notices.csv) · [verified_anomalies_summary.csv](../../具体案例/胡卓伟_中国医学科学院药物研究所/tables/verified_anomalies_summary.csv)

---

## 1. Executive Summary and Full-Career Denominator

Auditing a researcher by starting from known blemishes invites selection bias. This dossier takes the opposite route: it builds a disambiguated full-career denominator first, then applies uniform forensic checks across every legally accessible artifact—recording clean controls and acquitted false positives alongside confirmed defects.

Anchoring on ORCID `0000-0001-8559-9371` and OpenAlex `A5064402983`, **182** merged PubMed and OpenAlex records were audited. Ten homonymous records inside the pool were purged, seven separately indexed notice records were linked to their parent papers, and a major external homonym—a researcher at Capital Normal University (OpenAlex `A5103111526`, **62** works, ORCID `0000-0001-9569-1016`, plus split profiles)—was excluded outright. The resulting primary corpus comprises **165** articles (1983–2024; official notices checked through 2026): **101** as last author, **45** as middle co-author, **15** as first author, and **4** as corresponding author at another position. Seventy-two are open access (OA), **55** carry a PMCID, and **17** sit under `10.1038/*` imprints.

| Modality | Verified Denominator | Headline Outcome |
|---|---|---|
| Career bibliography | **165** primary articles (`62` CNU homonyms excluded) | **101** last-author papers; **72** OA; **55** with PMCID |
| Official notice census | PubMed + Crossref (`131/134` DOIs HTTP 200) | **2** retractions (both in 2025); **0** EOCs; **8** corrections/errata across **7** papers |
| OA Source Data Excel | **75** papers probed → **4** papers / **5** workbooks | **3/4** OA workbooks carry confirmed anomalies (`PMID 31844113`, `33298911`, `38172124`); **1/4** clean control (`PMID 32694521`) |
| Sequence BLAST & XML audit | **36** OA full texts (`29` XML + `7` PDF); **169** unique oligos BLASTed | **34/36** OA full texts clean; `TGFB1 → BMP7` primer swap confirmed in non-OA Table S2 of `PMID 31471107` (*Immunity* 2019); ICLAC v14: `1` undisclosed, `1` disclosed, `3/5` regex FPs acquitted |
| Full-career OA image forensics | **24** legal publisher OA PDFs; **22** image-bearing papers (**369** images) | Positive control re-detected in retracted `PMC5436221` Fig. 3e (`NCC = 0.824`, `r = 0.701`); **0** new duplications across all **17** unretracted/uncorrected image-bearing OA PDFs |

![Zhuo-Wei Hu full-career publication and audit profile](figures/fig1_career_and_audit_profile_en.png)

*Figure 1: Full-career disambiguated publication record (1983–2024; notices tracked through 2026), author-role distribution, and audit outcomes across official notices, OA Source Data Excel files, sequence BLAST, and OA image forensics. Source tables: [career_ledger_165.csv](../../具体案例/胡卓伟_中国医学科学院药物研究所/tables/career_ledger_165.csv), [official_notices.csv](../../具体案例/胡卓伟_中国医学科学院药物研究所/tables/official_notices.csv), [verified_anomalies_summary.csv](../../具体案例/胡卓伟_中国医学科学院药物研究所/tables/verified_anomalies_summary.csv).*

---

## 2. Official Publication Record: Retractions and Corrections

Cross-checking PubMed `CommentsCorrectionsList` against Crossref `updated-by` and `relation` metadata (`131/134` DOIs returning HTTP 200; **100% agreement** between both registries) yields **2 retractions**, **0 expressions of concern**, **0 editor’s notes**, and **8 corrections, errata, or corrigenda** across **7 distinct papers** (one 2016 *Biomaterials* article carries two corrigenda).

Both retractions appeared in **2025**, yet they carry different authorship weights. Hu is **last author** on the retracted 2009 *PLoS One* article (`PMID 19654875`), but a **middle co-author (18/21)** on the retracted 2017 *Nature Communications* paper (`PMID 28488695`), which originated from a separate corresponding laboratory.

| Type | Year | Parent PMID | Parent DOI | Journal | Hu Role | Notice Date | Notice DOI / PMID | Verified Note |
|---|---:|---|---|---|---|---|---|---|
| **Retraction** | 2009 | `19654875` | `10.1371/journal.pone.0006520` | *PLoS One* | Last author (15/15) | 2025-06-18 | `10.1371/journal.pone.0326513` (`PMID 40531849`) | Official PLOS One retraction; verified on PubMed and Crossref |
| **Retraction** | 2017 | `28488695` | `10.1038/ncomms15207` | *Nature Communications* | Middle co-author (18/21) | 2025-10-07 | `10.1038/s41467-025-64654-x` (`PMID 41057331`) | Editors cited multiple image duplications/overlaps across Fig. 1b, Fig. 3d, Fig. S2b/c/e, Fig. S5, and western blots |
| Erratum | 2011 | `21841134` | `10.4049/jimmunol.1004081` | *Journal of Immunology* | Last author (10/10) | 2014-11-15 | *J Immunol* 2014;193(10):5345-6 | Published erratum (no notice DOI indexed) |
| Correction | 2012 | `22808256` | `10.1371/journal.pone.0040763` | *PLoS One* | Last author (12/12) | 2012-10-11 | `10.1371/annotation/e82f77a8-3d29-44be-a9ef-7abc6c7e584a` | Author-name spelling correction (`Fan, Guochang` → `Fan, Guo-Chang`) |
| Erratum | 2016 | `26799652` | `10.1080/15548627.2015.1100356` | *Autophagy* | Middle co-author (848/2467) | 2016-02-22 | `10.1080/15548627.2016.1147886` (`PMID 26902590`) | Author-name spelling correction in consortium guidelines (`Selliez` → `Seiliez`) |
| Corrigendum | 2016 | `26950165` | `10.1016/j.biomaterials.2016.02.025` | *Biomaterials* | Middle co-author (17/19) | 2020-12-01 | `10.1016/j.biomaterials.2020.120372` (`PMID 32949834`) | Corrigendum #1 (paywalled notice body) |
| Corrigendum | 2016 | `26950165` | `10.1016/j.biomaterials.2016.02.025` | *Biomaterials* | Middle co-author (17/19) | 2021-02-01 | `10.1016/j.biomaterials.2020.120619` (`PMID 33388154`) | Corrigendum #2 (paywalled notice body) |
| Erratum | 2019 | `31471107` | `10.1016/j.immuni.2019.06.014` | *Immunity* | Last author (21/21) | 2025-07-08 | `10.1016/j.immuni.2025.06.015` (`PMID 40562039`) | *Immunity* 58(7):1869 erratum; did not patch Table S2 primer sequence (Section 4) |
| Corrigendum | 2020 | `31931029` | `10.1016/j.canlet.2020.01.004` | *Cancer Letters* | Corresponding, other pos (16/17) | 2025-02-28 | `10.1016/j.canlet.2024.217434` (`PMID 39742989`) | *Cancer Lett* 611:217434 corrigendum (paywalled notice body) |
| Erratum | 2021 | `34407391` | `10.1016/j.immuni.2021.06.008` | *Immunity* | Last author (17/17) | 2021-10-12 | `10.1016/j.immuni.2021.09.009` (`PMID 34644559`) | *Immunity* 54(10):2433–2435 erratum (paywalled notice body) |

---

## 3. Open-Access Source Data Excel Forensics

Probing **75** OA, PMC, and Springer Nature candidates yielded **4** papers carrying Source Data Excel files (**5** workbooks, **20,622** numeric cells). Other `10.1038/*` publications (*Nature Metabolism* 2022 `10.1038/s42255-022-00634-5`, *Oncogene* 2018, *STTT* 2020, *Nature Communications* 2015, and the retracted 2017 *Nature Communications* paper) supply PDF, DOCX, or AVI files only.

### 1. Hardcoded Keyboard Walks: `PMID 38172124` (*Nature Communications* 2024, middle co-author 17/20)

Hu is a **middle co-author (17/20)** on this article (`10.1038/s41467-023-44270-3`, `PMC10764960`), where Bing Cui serves as last and co-corresponding author (`20/20`). Of its two Excel workbooks:

- **`MOESM4`** (110 numeric cells) is **clean**.
- **`MOESM6`** (13 sheets, 3,432 numeric cells, zero formulas) contains hardcoded keyboard-walk decimal tails:
  - `Supplementary Fig. 5 graphs!B20` (IgG1) = **`94.567891`** and `C22` (Anti-IL-17A) = **`34.567891`** share the identical six-decimal ascending tail **`.567891`** across separate experimental groups, alongside `B18 = 128.145675` and `B19 = 108.76589`.
  - `Fig. 5 graphs!J6` = **`6.543216468`** embeds the descending five-digit run **`54321`**.
  - Across the workbook, five-or-more-digit keyboard runs occur **3** times against an expected **0.502** (Poisson `p = 0.01452`).
- **False-positive control**: Shared `CON` values across sub-panels of `Fig. 5` reflect legitimate reuse of a single control group and were excluded. The paper remains unretracted with no erratum.

### 2. Honest Clean Control: `PMID 32694521` (*Nature Communications* 2020, last author 17/17)

One of the four OA Excel papers (**25.0%**) passes every numerical check cleanly. `MOESM4` (`10.1038/s41467-020-17385-0`, `PMC7374170`; 29 sheets, 9,746 numeric cells, zero formulas) exhibits **zero** cross-sheet clones, **zero** row/column clones, **zero** synthetic midpoints, and **zero** constant-offset or ratio transformations. Five-or-more-digit runs (`1` observed vs `0.482` expected, Poisson `p = 0.3826`) fall within chance on a smooth spectral curve. Repeating decimals in `Fig. 8 Data` arise from a genuine `log10(2)` dilution grid, and `Fig. 1`/`Fig. S1` simply display the same cohort shifted by one row. *(Separately, the paper uses one undisclosed ICLAC Table-1 cell line, `NCI-H157`; see Section 4.)*

### 3. Reconciled Cell-by-Cell Evidence: `PMID 31844113` & `PMID 33298911`

Both *Nature Communications* workbooks below (on which Hu is **last and corresponding author**) were verified directly against raw OOXML `<v>`/`<f>` XML tags and EuropePMC / PMC JATS XML figure legends. Every targeted cell block contains **zero formulas** (`target_range_formulas = 0`).

#### (a) Exact Cross-Sheet 7-Significant-Digit Clone: `PMID 31844113` (*Nature Communications* 2019, last author 20/20)

- **Identifiers & Workbook**: DOI `10.1038/s41467-019-13700-6` · `PMC6915745` · `41467_2019_13700_MOESM3_ESM.xlsx` (33 sheets; SHA-256 `a4d4c782...ca22ebcf`; `workbook_total_formulas = 0`; `target_range_formulas = 0`).
- **Acquitted Background Checks**: Within-sheet `Mean / Mean±SD` summary columns (`Fig.3 Data!F:H`, `Fig.6 Data!C:K`), `n=2` replicate-plus-mean triplets (`Fig.8 Data`), and ascending 2-dp tail counts (`16/292`, `p = 0.9612`) were all ruled benign.
- **Confirmed Defect (Exact 6/6-Cell Cross-Sheet Clone)**: Across all 33 sheets, the following six floating-point values appear **exclusively** in `Fig.3 Data!B52:C54` and `Fig.S10 Data!C35:D37`:

| Source Sheet & Panel (`Fig.3 Data`, `Fig.3f`) | Verbatim `<v>` (`<f> = None`) | Target Sheet & Panel (`Fig.S10 Data`, `Data2` MCF7) | Verbatim `<v>` (`<f> = None`) |
|---|---|---|---|
| `B52` (`CTRL-shRNA`) | `1.06003` | `C35` (`Pep2-con`) | `1.06003` |
| `B53` (`CTRL-shRNA`) | `1.009687` | `C36` (`Pep2-con`) | `1.009687` |
| `B54` (`CTRL-shRNA`) | `0.9302831` | `C37` (`Pep2-con`) | `0.9302831` |
| `C52` (`TRIB3-shRNA1`) | `0.6620616` | `D35` (`Pep2-Ae`) | `0.6620616` |
| `C53` (`TRIB3-shRNA1`) | `0.6409814` | `D36` (`Pep2-Ae`) | `0.6409814` |
| `C54` (`TRIB3-shRNA1`) | `0.581623` | `D37` (`Pep2-Ae`) | `0.581623` |

- **PMC JATS XML Legend Verification (`PMC6915745`)**: **Fig. 3f** measures SOX2 luciferase reporter activity in MCF7 cells under genetic knockdown (`TRIB3-shRNA1` vs `CTRL-shRNA`), whereas **Supplementary Fig. 10c** tests a synthetic fused cell-penetrating peptide interrupting the TRIB3/AKT1 interaction (`Pep2-Ae` vs `Pep2-con`). These are two distinct perturbations; even a hypothetical shared control cannot explain **identical 7-significant-digit replicates across both treatment arms** (`TRIB3-shRNA1 == Pep2-Ae`).

#### (b) Four Independent Cloning and Tenth-Gram Offset Defects: `PMID 33298911` (*Nature Communications* 2020, last author 17/17)

- **Identifiers & Workbook**: DOI `10.1038/s41467-020-20107-1` · `PMC7725785` · `41467_2020_20107_MOESM4_ESM.xlsx` (26 sheets; SHA-256 `1bf2ed0d...c4bdf276`; `workbook_total_formulas = 29`—all `TTEST(...)` cells outside target blocks; `shared_formulas = 5`; **`target_range_formulas = 0`** across all four defect blocks).

**Defect (i): `Fig 1.data` WT Spleen (`J`) vs WT Lymph Nodes (`Q`) — 6/7 Exact 4-dp Clone & Within-Column Shifts**

| Row | WT Spleen (`Fig 1g`, col `J`) | WT LN (`Fig 1h`, col `Q`) | Difference (`J − Q`) |
|---:|---|---|---|
| `R4` | `0.0906` | `0.0906` | `0.0000` |
| `R6` | `0.0211` | `0.0211` | `0.0000` |
| `R7` | `0.0944` | `0.0944` | `0.0000` |
| `R8` | `0.0865` | `0.0865` | `0.0000` |
| `R9` | `0.0496` | `0.0496` | `0.0000` |
| `R10` | `0.0965` | `0.0965` | `0.0000` |

Within-column shifts also appear immediately below: `J11:J13` (`0.1865, 0.1496, 0.1765`) equal `J8:J10` + `[+0.1000, +0.1000, +0.0800]`.

**Defect (ii): `Fig 1.data` `MycEmCrelckTrib3F/+` Spleen (`L5:L10`) vs LN (`S5:S10`) — 6/6 Exact Tenth-Gram Offsets**

| Row | Spleen (col `L`) | LN (col `S`) | Exact Offset (`L − S`) | Preserved Tail |
|---:|---|---|---|---|
| `R5` | `0.9412` | `0.2412` | `+0.7000` | `.x412` |
| `R6` | `0.8780` | `0.1780` | `+0.7000` | `.x780` |
| `R7` | `0.1651` | `0.2651` | `-0.1000` | `.x651` |
| `R8` | `0.5710` | `0.2710` | `+0.3000` | `.x710` |
| `R9` | `1.1312` | `0.2312` | `+0.9000` | `.x312` |
| `R10` | `0.7478` | `0.1478` | `+0.6000` | `.x478` |

Additional within-column shifts: `L11 = 0.871` (`L8 + 0.3000`) and `L12 = 1.2312` (`L9 + 0.1000`).

**Defect (iii): `Fig 1h` LN (`Fig 1.data!R4:R6`) Cloned to `Fig 7c` `PCON` (`Fig 7 and 8.data!F4:F9`)**

| Slot | `Fig 1.data!R4:R6` (`MycEm` LN) | `Fig 7 and 8.data!F4:F6` (`PCON`) | `Fig 7 and 8.data!F7:F9` (`PCON`) |
|---|---|---|---|
| 1 | `0.1005` | `0.1005` (exact clone) | `0.2005` (single-digit edit `1 → 2`) |
| 2 | `0.1179` | `0.1179` (exact clone) | `0.1179` (exact clone) |
| 3 | `0.1493` | `0.1493` (exact clone) | `0.1493` (exact clone) |

**Defect (iv): `Fig 7 and 8.data` (`Fig. 8 Tumor weight (g)`, `R82:R87`) — Cross-PDX Cloning & Exact `±0.1/0.2/0.3 g` Decimal-Preserving Edits**

Across all four treatment arms (`PCON`, `PCM4`, `DOX`, `DOX+PCM4`) and four distinct patient-derived lymphoma xenograft models (`DLBCLT64 → FLT151`, `FLT174 → TCLT3`), values repeat verbatim or shift by exact tenths of a gram while preserving 3–4 trailing decimals:

| Cross-PDX Pair & Arm | `R82` | `R83` | `R84` | `R85` | `R86` | `R87` |
|---|---|---|---|---|---|---|
| `DLBCLT64 → FLT151` · `PCON` (`AD→BF`) | `0.2991→0.2991` | `0.4061→0.3061` (`-0.1`) | `0.3464→0.3464` | `0.4284→0.4284` | `0.2177→0.2177` | `0.5464→0.3464` (`-0.2`) |
| `DLBCLT64 → FLT151` · `PCM4` (`AE→BG`) | `0.2413→0.2413` | `0.1157→0.3357` (`+0.22`) | `0.3246→0.3246` | `0.2210→0.2210` | `0.2580→0.2580` | `0.2442→0.1442` (`-0.1`) |
| `DLBCLT64 → FLT151` · `DOX` (`AF→BH`) | `0.2610→0.2610` | `0.3008→0.2008` (`-0.1`) | `0.2577→0.2577` | `0.3598→0.2598` (`-0.1`) | `0.1610→0.1610` | `0.1008→0.1008` |
| `DLBCLT64 → FLT151` · `DOX+PCM4` (`AG→BI`) | `0.1798→0.2798` (`+0.1`) | `0.1984→0.1984` | `0.0942→0.2942` (`+0.2`) | `0.2250→0.2250` | `0.0798→0.1798` (`+0.1`) | `0.1984→0.1984` |
| `FLT174 → TCLT3` · `PCON` (`AT→BN`) | `0.0672→0.2672` (`+0.2`) | `0.3500→0.3500` | `0.8552→0.5552` (`-0.3`) | `0.4270→0.4270` | `0.2177→0.2177` | `0.5464→0.4464` (`-0.1`) |
| `FLT174 → TCLT3` · `PCM4` (`AU→BO`) | `0.2336→0.2336` | `0.4451→0.4451` | `0→0.3` (`+0.3`) | `0.2019→0.2019` | `0.6584→0.2584` (`-0.4`) | `0.1442→0.3442` (`+0.2`) |
| `FLT174 → TCLT3` · `DOX` (`AV→BP`) | `0.7124→0.1240` (digit drop) | `0.4697→0.2697` (`-0.2`) | `0.3947→0.1947` (`-0.2`) | `0→0.1` (`+0.1`) | `0.1610→0.2610` (`+0.1`) | `0.1008→0.1008` |
| `FLT174 → TCLT3` · `DOX+PCM4` (`AW→BQ`) | `0.0881→0.2881` (`+0.2`) | `0.0403→0.1403` (`+0.1`) | `0→0.2` (`+0.2`) | `0.0462→0.0462` | `0.0798→0.0798` | `0.0984→0.1984` (`+0.1`) |

- **Ascending 2-dp Check**: Across `Fig 7 and 8.data`, every filter definition sits well above the 8% uniform null (exact 2-dp: **`81/587 = 13.80%`**; rounded non-integer 2-dp: `117/1009 = 11.60%`; stripped trailing-zero last two digits: `90/898 = 10.02%`, `p = 0.0172`; first two post-decimal digits: `104/898 = 11.58%`, `p = 1.13e-4`).
- **PMC JATS XML Legend Verification (`PMC7725785`)**: **Fig. 1g, h** (4.5-month-old mice) report distinct anatomical organs (spleen vs lymph nodes); **Fig. 7b, c** (5-month-old mice, `n = 7`) involve a separate age cohort and cannot explain `F7:F9` repeating `F4:F6` inside the same `PCON` column; **Fig. 8d–h** (`DLBCLT64`, `FLT174`, `FLT151`, `TCLT3`) are separate PDX models derived from distinct patients and lymphoma subtypes (DLBCL, FL, TCL). Shared tissue controls are biologically ruled out.

---

## 4. Sequence BLAST, XML Table Math, and ICLAC v14 Cell-Line Audit

Within the disambiguated EuropePMC subset (**113** papers spanning 2008–2025; **49** PMC records, excluding **12** publisher-restricted stubs lacking full text and PDF plus one retraction notice), **36** legal OA full texts (**29** JATS XMLs + **7** additional OA PDFs; **27** last-author, **5** second-last, **4** middle) and **18** supplementary files were scanned. In total, **180** oligonucleotides were extracted (**169** unique sequences independently BLASTed against human and mouse transcripts plus `hg38` genomic DNA), and **6** XML `<table-wrap>` tables were checked for arithmetic consistency.

- **OA full-text outcome**: **34/36** scanned OA full texts are clean (**0** new OA gene swaps, **0** `F == R` errors, **0** `chrM` off-target hits, **0** XML table-math errors).
- **Verified clean sequence controls**: `PMC4897183` (*Cell Research* 2016; `3/3` human dynein siRNAs match `DYNC1H1` at `19/19`, 0 mismatches) and `PMC4011158` (*Acta Pharmacol Sin* 2012; `4` reconstructed rat primer pairs show no gene swaps).

### 1. Confirmed Non-OA Table S2 Primer Swap: `PMID 31471107` (*Immunity* 2019, last author 21/21)

Independent re-BLASTing of the `Human TGFB1` primers listed in the non-OA Key Resources Table / Table S2 (`mmc1_2.pdf`, p. 17) of `10.1016/j.immuni.2019.06.014` (`PMID 31471107`—also correcting earlier ledger typos citing DOI `10.1016/j.immuni.2019.09.006` and PMID `31315035`) reveals an unambiguous target mismatch:

- **Claimed target**: `Human TGFB1` (`chr19q13.2`)
  - Forward (22 nt): `ACGCCGCCTACTACTGTGAGGG`
  - Reverse (25 nt): `AGGACGGAGATGGCATTGAGCTGCG`
- **Actual BLAST target**: **`Homo sapiens BMP7`** (`ENST00000395863.8` / `BMP7-201`, `chr20q13.31`)
  - **F** matches `BMP7-201` nt `1580..1601`: **22/22 (100.0%, 0 mismatches, `e = 1.39e-04`)**
  - **R** matches `BMP7-201` nt `1739..1715`: **25/25 (100.0%, 0 mismatches, `e = 3.39e-06`)**
  - **Amplicon**: **160 bp** exon-spanning mature mRNA product (`2,251 bp` in `hg38` gDNA); **0 hits** on `TGFB1`.
- **No paralogue escape**: `BMP7` and `TGFB1` sit on different chromosomes and act antagonistically in fibrosis; full-length 0-mismatch exon-spanning alignment rules out cross-hybridisation.
- **Erratum gap**: The journal’s July 2025 erratum (`10.1016/j.immuni.2025.06.015`, `PMID 40562039`, June 2025 DOI stamp) addressed Masson-stained photo panels only and **did not correct the Table S2 primer sequences**.

### 2. ICLAC v14 Misidentified Cell Lines

| Paper | Hu Role | Cell Line (ICLAC ID) | Disclosure Status | Wet-Lab Use & Classification |
|---|---|---|---|---|
| `PMID 32694521` / `PMC7374170` (*Nat Commun* 2020) | Last author (17/17) | **`NCI-H157`** (`ICLAC-00412`, Table 1; synonymous with `NCI-H1264`) | **Undisclosed** | Used in Fig. 1a EGFR stability comparison, half-life (3.7 h), CCK-8 proliferation, and invasion assays; same-tissue NSCLC line of unknown donor origin (secondary note) |
| `PMID 31844113` / `PMC6915745` (*Nat Commun* 2019) | Last author (20/20) | **`MDA-MB-435S`** (`ICLAC-00565`, Table 1; M14 melanoma) | **Explicitly disclosed** | Identified in Methods as the sole ICLAC line and used only for TRIB3 expression detection in Fig. 1c (informational note) |

- **Regex false positives cleared**: Zero ICLAC Table-2 hits. Three of five automated regex hits (`PMC7725785`, `PMC7374170`, `PMC5436221`) matched the substring `HEK` inside authentic **`HEK 293T` / `HEK-293T`** lines rather than historical HeLa-contaminated `HEK` (`CVCL_M624`); all three were acquitted.

---

## 5. Full-Career Open-Access Image Forensics

From the **113** disambiguated EuropePMC papers (**49** PMCIDs), **24** PDFs were retrieved directly from legal publisher OA endpoints (no access-control bypass). Screening **22** image-bearing OA papers yielded **369** native embedded raster images (**363** passed the texture/keypoint gate for SIFT + pHash screening; **272** entered all-pairs cross-paper FLANN SIFT).

- **Positive control independently re-detected**: In retracted **`PMC5436221`** (*Nature Communications* 2017, `10.1038/ncomms15207`, retracted 2025-10-07), automated screening independently flagged **Fig. 3e `PBS` vs `Kyn` flow-cytometry dot plots** (`p05_x411` vs `p05_x473`, two distinct embedded objects; SIFT `inliers = 18`, **`NCC = 0.824`**, full-image Pearson **`r = 0.7010`**, `MAE = 7.26/255`), despite divergent printed percentages (`S:42%, G0/G1:49%` vs `S:21%, G0/G1:65%`).
- **Unretracted OA corpus**: Across all **17** unretracted, uncorrected image-bearing OA PDFs, visual inspection of the remaining **152** automated candidates produced **0 new unretracted image duplications**. The second already-retracted paper, `PMC2716531` (*PLoS One* 2009), is recorded under official retractions.
- **Textbook acquittal (periodic gel self-overlap)**: In `PMC6915745` (*Nature Communications* 2019) **Fig. 5g `Input: His`** (`p07_x307`, `inliers = 17`, `NCC = 0.934`), cropped previews looked suspiciously alike. Bounding-box verification on the full 244 px wide image showed `box1 = [49, 284, 240, 554]` and `box2 = [0, 285, 194, 552]`—a **145 px self-overlap caused by a one-lane horizontal shift (`dx = 49 px`)** across the same periodic five-lane gel. Properly acquitted as a false positive.
- **Coverage boundary**: Twenty-five of 49 PMCID papers (chiefly in *Autophagy*, *Oncotarget*, *APSB*, and *JAHA*) and 64 non-PMCID papers lacked legal direct OA PDFs and are logged strictly as unverifiable—neither accused nor cleared.

---

## 6. Fair Attribution and Verification Recommendations

1. **Authorship weight matters**: Hu is a **middle co-author** on both the retracted 2017 *Nature Communications* paper (`PMID 28488695`, 18/21) and the 2024 *Nature Communications* workbook containing hardcoded keyboard walks (`PMID 38172124`, 17/20). Primary custodial inquiries there belong first with the corresponding laboratories. By contrast, Hu is **last author** on the retracted 2009 *PLoS One* paper (`PMID 19654875`), the 2019 *Immunity* primer swap (`PMID 31471107`), the undisclosed `NCI-H157` paper (`PMID 32694521`), and both `PMID 31844113` and `33298911`.
2. **Targeted verification steps**: For `PMID 38172124`, editors should request raw instrument exports backing `Supplementary Fig. 5` and `Fig. 5`. For `PMID 31471107`, original qPCR primer-order logs and melt curves should clarify whether the `TGFB1 → BMP7` swap reflects a table-paste error or a wet-lab mismatch, warranting a supplementary correction to Table S2.
3. **Scope transparency**: Only legally accessible public artifacts were examined. Closed-access supplements, unindexed Chinese-language papers, and raw blot scans remain outside this dossier; the absence of a finding is not an acquittal, and an anomaly alone does not establish intent.

---

*All counts and coordinates trace directly to the structured ledgers in `具体案例/胡卓伟_中国医学科学院药物研究所/tables/` and linked public publisher records.*
