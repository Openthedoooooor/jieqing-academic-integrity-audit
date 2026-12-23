**[简体中文](../../具体案例/马艳妮_中国医学科学院基础医学研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Yanni Ma (IBMS, CAMS & PUMC): Full-Career Scientific Integrity Audit Dossier

> **Subject**: Yanni Ma (ORCID: `0000-0003-2737-4347`)  
> **Affiliation**: Institute of Basic Medical Sciences, Chinese Academy of Medical Sciences & Peking Union Medical College (IBMS, CAMS & PUMC)  
> **Audit cutoff**: 23 December 2026  
> **Access scope**: Legal open-access sources only (Crossref, PubMed, Europe PMC, and publisher open-access supplementary files)  
> **Privacy & method note**: No personal emails, phone numbers, workbook creator metadata, or internal server identifiers appear in this dossier. Every positive finding survived statistical null tests and active exoneration checks; author role is distinguished throughout.

![Full-Career Scientific Integrity Profile: Yanni Ma, IBMS/CAMS (2005–2026)](figures/fig1_career_and_audit_profile_en.png)

> **Companion data tables**: [70-Paper Career Ledger (`career_ledger_70.csv`)](../../具体案例/马艳妮_中国医学科学院基础医学研究所/tables/career_ledger_70.csv) · [9 Official Notices (`official_notices_9.csv`)](../../具体案例/马艳妮_中国医学科学院基础医学研究所/tables/official_notices_9.csv) · [Verified Anomalies & Clean Controls (`verified_anomalies_summary.csv`)](../../具体案例/马艳妮_中国医学科学院基础医学研究所/tables/verified_anomalies_summary.csv)

---

## 1. Executive Summary & Career Denominator

Auditing a prolific biomedical researcher begins with a mundane but unforgiving task: removing namesakes. Screening OpenAlex and PubMed for `Yanni Ma`, `Ma Yanni`, and the IBMS/CAMS collaboration network returned **361** candidate records. Strict disambiguation purged **287** homonyms from other institutions—including a 2025 *Cell Reports Medicine* article (`10.1016/j.xcrm.2025.102284`) from Central South University erroneously merged by OpenAlex—and separated **4** standalone notice documents from primary research outputs.

The resulting verified career denominator is **70 primary research articles and reviews** published between **2005 and 2026**. By authorship position, Yanni Ma served as **first author on 8**, **last corresponding author on 6**, **co-corresponding author on 9** (15 corresponding or co-corresponding in total), and **middle coauthor on 47**.

Across four independent open-access audit modalities, the record splits sharply by authorship role and evidence type:

1. **Official publication record (70/70 checked)**: **9 of 70 papers (12.86%)** carry a formal post-publication notice—**4 retractions** (**5.71%**, 95% Wilson CI `2.24%–13.79%`, all for image reuse and all in middle-coauthor positions), **1 Editor's Note** (1.43%, middle coauthor), and **4 corrections or errata** (5.71%, including **2 first-author papers**).
2. **Open-access Source Data Excel forensics (8 papers, 67 unique workbooks)**: **3 of 8 papers (37.50%**, 95% Wilson CI `13.68%–69.43%`) exhibit reproducible, high-priority anomalies in static workbooks containing **zero formulas**. All three appeared in *Nature*-portfolio journals, all three remain **unretracted with zero errata**, and **two of the three are 2025 corresponding- or co-corresponding-author papers** (*Nature Cell Biology* `22/22`, *Nature Communications* `6/7`). Equally important, **5 of 8 (62.50%)** Excel source-data sets are **completely clean**.
3. **Primer, siRNA, and sgRNA BLAST plus XML audit (31 OA JATS XMLs, 325 unique oligos)**: After individual review acquitted all **52** automated screening flags, **0 of 325 oligos (0.0%)** showed a genuine sequence error or fabrication defect. Closed-form arithmetic checks on **3** XMLs with `<table-wrap>` data tables likewise returned **0 anomalies**. Full-text screening against ICLAC v14 Table 1 identified **4** papers using misidentified cell lines; after reconciling **2** that are already retracted, **2 live unretracted papers** carry a Level 2 cell-line warning.

| Audit modality | Sample / Denominator | Positive / Anomaly findings | Negative / Clean controls | Key methodological note |
|---|---:|---|---|---|
| Career disambiguation | 361 candidate records | 70 primary papers | 287 homonyms + 4 notice docs purged | Verified against ORCID `0000-0003-2737-4347` |
| Official post-publication notices | 70 primary papers | **9 (12.86%)**: 4 retractions, 1 Editor's Note, 4 corrections/errata | 61 (87.14%) with no notice | Live Crossref, PubMed, and Europe PMC checks |
| OA Source Data Excel forensics | 8 papers (67 unique workbooks) | **3 (37.50%)** priority anomalies (all *Nature*-portfolio, 0 formulas, unretracted) | **5 (62.50%)** clean workbooks | Remaining 62 lack OA Excel source files |
| Oligonucleotide BLAST audit | 31 OA XMLs (7 with sequences; 325 unique oligos) | **0** confirmed errors | **325 / 325 (100%)** clean (52 flags acquitted) | RefSeq RNA + hg38 genomic/chrM alignment |
| Closed-form XML table math | 3 XMLs with `<table-wrap>` | **0** arithmetic errors | **3 / 3 (100%)** clean | Totals, means, and percentage checks |
| ICLAC v14 misidentified cell lines | 31 OA XML full texts | **2 live unretracted** (Level 2) | 27 clean; 2 already retracted excluded | `PMC6599845` reconciled as retracted 2022-12-01 |

---

## 2. Official Publication Record (9 / 70 Papers, 12.86%)

Cross-referencing Crossref `updated-by` metadata, PubMed `CommentsCorrections` and `PublicationType` tags, and full-text Europe PMC notices confirms **9 primary articles** with official post-publication actions. A clear structural divide emerges: **all 4 retractions are earlier (2013–2019) middle-coauthor papers** flagged retroactively between 2022 and 2026 for image duplication or cross-article reuse, whereas **2 of the 4 corrections/errata attach to first-author papers**.

| Notice type | Year | Journal | Primary DOI (PMCID) | YM role | Notice DOI / Date | Verified reason (publisher / PMC text) |
|---|---:|---|---|---|---|---|
| **Retraction** | 2013 | *PLoS One* | `10.1371/journal.pone.0060369` (`PMC3634036`) | Middle (8/13) | `10.1371/journal.pone.0282980` (2023-03-29) | Image similarities (Figs 2C/3B) across articles; peer-review and authorship concerns. Author agreed. |
| **Retraction** | 2014 | *PLoS One* | `10.1371/journal.pone.0088057` (`PMC3909310`) | Middle (14/18) | `10.1371/journal.pone.0283120` (2023-03-29) | Image similarities (Fig 5B) across two other articles; peer-review and authorship concerns. Author agreed. |
| **Retraction** | 2016 | *PLoS Genet* | `10.1371/journal.pgen.1006259` (`PMC5019412`) | Middle (10/13) | `10.1371/journal.pgen.1012224` (2026-07-09) | Cross-paper and intra-paper Western blot duplication (Figs 4C, 6A, S3). |
| **Retraction** | 2019 | *Mol Oncol* | `10.1002/1878-0261.12527` (`PMC6599845`) | Middle (5/12) | `10.1002/1878-0261.13331` (2022-12-01) | Reuse of Figs 3 and 4 in at least 6 other publications (2 same group, 4 other groups). |
| **Editor's Note** | 2014 | *Nucleic Acids Res* | `10.1093/nar/gkt848` (`PMC3874166`) | Middle (10/17) | `10.1093/nar/gkaf208` (2025-02-27) | Three image-duplication concerns flagged Dec 2024 (Figs 1J/5A, 1I/5B, 5F/6C). |
| **Correction** | 2015 | *Gastric Cancer* | `10.1007/s10120-014-0340-8` | Middle (6/12) | `10.1007/s10120-022-01341-6` (2022-09-22) | Published correction. |
| **Author Correction** | 2015 | *EMBO J* | `10.15252/embj.201489957` (`PMC4339122`) | **First (1/16)** | `10.1038/s44318-026-00863-4` (2026-07-17 / `PMID:42469446`) | Visually verified correction: Supp Fig 6E overlap fixed; duplicate KO teratoma H&E tile removed from Supp Fig 8B (`10 → 9` tiles); Supp Figs S3/S4/S8 legends updated to disclose intentional reuse from Figs 2D/2E/2F/7G/7H. |
| **Erratum** | 2021 | *Dev Cell* | `10.1016/j.devcel.2020.12.019` | **First (1/36)** | `10.1016/j.devcel.2025.05.021` (2025-06-23) | Published erratum. |
| **Correction** | 2022 | *J Exp Med* | `10.1084/jem.20211688` (`PMC8943841`) | Middle (22/29) | `10.1084/jem.2021168803262025c` (2025-04-04) | Fig 9E beta-actin blot erroneously replicated from Fig 8H. |

**Attribution discipline**: Under standard publishing ethics, a retraction or correction issued on a multi-author paper does not by itself assign image-manipulation responsibility to an individual middle coauthor. Still, the chronological clustering is notable: publishers retracted four middle-coauthor papers between December 2022 and **9 July 2026** (*PLoS Genetics*), while an Editor's Note was appended to a 2014 *Nucleic Acids Research* article in February 2025.

---

## 3. OA Source Data Excel Deep Forensics (3 / 8 Priority Anomalies)

Of the 70 career papers, **8** provide legally accessible open-access Excel Source Data supplements (**67** unique workbooks in total). Formula-absence checks, exact decimal-ending tests, and arithmetic-midpoint scans identify **3 unretracted *Nature*-portfolio papers** with stark numerical anomalies.

### 3.1 Priority Anomaly Papers

#### (1) *Nature Cell Biology* (2025): `10.1038/s41556-024-01607-4` — Last Corresponding Author (22/22)
- **Primary artifact**: `41556_2024_1607_MOESM20_ESM.xls` (BIFF8 `.xls`, `General` format; **0 formulas** in workbook, **0 formulas** in target range).
- **Exact coordinates**: `Fig.7g` (rows `R6`, `R9`) and `Fig.7h` (rows `R3–R16`).
- **Statistical evidence**:
  - Among **141** exact two-decimal values (`122` unique entries; minimum step `0.01`, ruling out discrete pixel-grid quantization), **47 / 141 (33.33%)** end in consecutive-ascending digit pairs `{.12, .23, .34, .45, .56, .67, .78, .89}`.
  - Against a naive `8/100` null, binomial `p = 8.94 × 10⁻¹⁸`. Against the stricter **exact `8/90` null** (which accounts for Excel's `General` format dropping trailing `.x0` zeros), the result remains overwhelmingly unlikely at **`p = 5.20 × 10⁻¹⁶`**.
  - Breakdown by pair: `12` (14), `23` (5), `34` (8), `45` (5), `56` (5), `67` (3), `78` (2), `89` (5).
  - **Built-in negative control**: Consecutive-*descending* pairs in the exact same cells occur just **13 / 141 times (9.22%)**, indistinguishable from the `8/90` (`8.89%`) expectation (`p = 0.488`).
  - **Digit-distribution skew**: Hundredths digits `1–9` yield `χ² = 32.30` (`p = 8.24 × 10⁻⁵`); tenths digits yield `χ² = 46.16` (`p = 5.62 × 10⁻⁷`). `Fig.7h` alone contains **35 / 111 (31.53%)** ascending pairs (`p = 7.94 × 10⁻¹³`), and `Fig.7g` row `R6` displays **10 / 15** ascending pairs.
- **Conservative exclusion**: A separate secondary midpoint alert raised in preliminary screening of other workbooks in this paper did not reproduce cleanly and has been dropped.

#### (2) *Nature Communications* (2025): `10.1038/s41467-025-63700-y` (`PMC12480842`) — Co-Corresponding Author (6/7)
- **Primary artifacts**: `41467_2025_63700_MOESM7_ESM.xlsx` (`Fig.2e`) and `41467_2025_63700_MOESM11_ESM.xlsx` (`Fig.6l`). Both workbooks contain **0 formulas** globally and in the target ranges.
- **Forensic pattern**: Across two independent Source Data workbooks, **4 distinct genes** contain hardcoded values consistent with undisclosed **`n = 2 → n = 3` arithmetic-midpoint imputation**—and **3 of the 4** exhibit impossible **7th- or 8th-decimal `...5` parity leaks** (an extra half-unit trailing digit left behind when averaging two numbers of different decimal lengths):

| Workbook & Sheet | Row | Gene | Group | Value A | Value B | Stored 3rd value C = (A+B)/2 | Decimal length change | Parity leak |
|---|---:|---|---|---:|---:|---:|---|---|
| `MOESM7 :: Fig.2e` | R11 | `GSTCD` | `NC` | `1.105814` | `0.9897311` | **`1.04777255`** | `6, 7 → 8` | **Yes** (`...55`) |
| `MOESM7 :: Fig.2e` | R12 | `HIST1H4H` | `NC` | `1.018541` | `0.9838451` | **`1.00119305`** | `6, 7 → 8` | **Yes** (`...05`) |
| `MOESM7 :: Fig.2e` | R8 | `MDFI` | `FXR1 KD-1` | `8.296195` | `9.136099` | **`8.716147`** | `6, 6 → 6` | No |
| `MOESM11 :: Fig.6l` | R31 | `AHCTF1` | Experimental | `4.242751` | `5.04551` | **`4.6441305`** | `6, 5 → 7` | **Yes** (`...05`) |

- **Additional observation**: `MOESM7 :: Fig.2e` row `R7` (`MRPS23`, `FXR1 KD-1`) also sits one rounding step off a midpoint: `(2.141058 + 2.195817) / 2 = 2.1684375`, stored as `2.168437`.
- **Ruling out `mean(NC) = 1.0` normalization**: `GSTCD` (`1.047773`) and `HIST1H4H` (`1.001193`) do not equal `1.0`, while `MDFI` (`8.716147`) and `AHCTF1` (`4.6441305`) are non-control experimental groups.
- **Cross-modal balance**: All **84** primer/oligonucleotide sequences published in this very paper passed BLAST verification with **0 errors**, indicating that the numerical concern lies in downstream spreadsheet assembly rather than reagent design.

#### (3) *Nature Cell Biology* (2022): `10.1038/s41556-022-00968-y` — Middle Coauthor (20/25)
- **Primary artifact**: `41556_2022_968_MOESM12_ESM.xlsx` (`Fig.6f`; **0 formulas** in workbook and target range).
- **Forensic pattern**: Across **7 out of 7 consecutive 9-decimal columns** spanning both `MGC-803` and `HGC-27` panels, Row 3 (`R3`) equals the exact arithmetic mean `(R1 + R2) / 2` to 9 decimal places (difference `= 0.0` on 6/7 columns and `5×10⁻¹⁰` on 1/7):

| Cell-line panel | Column | R1 | R2 | R3 (stored) | `\|R3 − (R1+R2)/2\|` |
|---|---|---:|---:|---:|---:|
| `MGC-803` | `SETD1A-IgG` | `0.96007612` | `1.041584078` | `1.000830099` | `0.0` |
| `MGC-803` | `SETD1A-m6A` | `1.123226049` | `0.990577469` | `1.056901759` | `0.0` |
| `MGC-803` | `SETD1B-IgG` | `0.975686905` | `1.041960664` | `1.008823785` | `0.0` |
| `MGC-803` | `SETD1B-m6A` | `1.016480379` | `1.016530267` | `1.016505323` | `0.0` |
| `HGC-27` | `SETD1A-IgG` | `0.957797799` | `1.044061702` | `1.00092975` | `5×10⁻¹⁰` |
| `HGC-27` | `SETD1A-m6A` | `0.97763562` | `0.806518306` | `0.892076963` | `0.0` |
| `HGC-27` | `SETD1B-IgG` | `1.08119733` | `0.924900545` | `1.003048938` | `0.0` |

- **Contextual caveat**: The pattern affects experimental `m6A` columns as well as `IgG` controls, and the panel uses `MGC-803` (an ICLAC v14 Table 1 HeLa-contaminated line). Crucially, Yanni Ma is a **middle coauthor (20/25)** on this study, a distinct level of oversight responsibility from the two 2025 corresponding-author papers above.

### 3.2 Clean Controls: 5 / 8 OA Excel Workbooks Without Verified Anomalies

Equally stringent review cleared the remaining **5 of 8 (62.50%)** open-access Excel Source Data sets:

| Year | Journal | DOI | YM role | Workbooks | Verdict & exoneration basis |
|---:|---|---|---|---:|---|
| 2024 | *Nat Methods* | `10.1038/s41592-024-02360-0` | Middle (9/12) | 3 | Clean; zero alerts. |
| 2021 | *Genome Biol* | `10.1186/s13059-021-02508-7` | Middle (14/17) | 9 | All alerts acquitted: `MOESM3` (`n = 71,775`) shows 8.59% ascending and 9.28% descending pairs (both near the `8.89%` null); remaining flags reflect `p.adjust/qvalue` ratios and GO p-value floors. |
| 2019 | *Nat Commun* | `10.1038/s41467-019-12292-5` | Co-corr. (13/14) | 5 | Excel workbooks clean: flagged values are discrete public TCGA miRNA RPM counts scaled by sample factors (e.g., `0.402065`). A separate ICLAC cell-line warning stands (Section 4). |
| 2017 | *Nat Commun* | `10.1038/s41467-017-01425-3` | Middle | 7 | Clean; zero alerts. |
| 2013 | *Mol Cell Biochem* | `10.1007/s11010-013-1726-3` | First (1/7) | 3 | All alerts acquitted: flagged columns are explicitly labeled `Average of NC` and `Average of KE`. |

---

## 4. Sequence BLAST & OA XML Full-Text Audit

All **31** legally accessible OA JATS XML full texts containing a `<body>` section underwent three parallel checks:

### 4.1 Primer / siRNA / sgRNA BLAST (0 / 325 Errors)
Across the **7** papers publishing explicit sequences, **325 unique `(PMCID, sequence)` oligonucleotides** were aligned against RefSeq RNA and hg38 genomic/mitochondrial references.
- **Raw screen**: `243 RNA_EXACT`, `2 RNA_1MM`, `27 GDNA_EXACT`, `2 GDNA_1MM`, `51 NO_EXACT_OR_1MM`, and `1` gene-label mismatch alert (**52 raw flags** total).
- **Manual review outcome**: **52 / 52 flags were cleanly acquitted**, leaving **0 / 325 (0.0%) confirmed oligo errors**:
  - `PMC5681548` (*Nat Commun* 2017, 158 oligos): All 29 unmapped oligos carry restriction-cloning overhangs (SgfI/MluI/SpeI/HindIII/EcoRI/NotI) or site-directed mutations; the lone gene-label flag (`si-KSRP`: `GATCAACCGGAGAGCAAGA`) is an NCBI synonym collision (`KSRP = KHSRP`, **0-mismatch exact hit** to human `KHSRP`).
  - `PMC12480842` (*Nat Commun* 2025, 84 oligos): **100% clean** (`79 RNA_EXACT`, `5 GDNA_EXACT`, `0` unmapped).
  - `PMC6764945` (*Nat Commun* 2019, 62 oligos): All 15 unmapped oligos are cloning overhangs, `miR-574` mutants, `cel-miR-67` negative-control mimic, or `GAPDH` with a 3-bp trailing `GCT` (100% identity across 24/27 bp on `NM_002046.7`).
  - The remaining 4 papers (`PMC5363596` 12, `PMC4950576` 5, `PMC4700416` 2, `PMC5589672` 2) contain only valid cloning/mature-miRNA primers, commercial scramble controls, or exact matches.

### 4.2 Closed-Form XML Table Math (0 / 3 Errors)
Three OA XMLs contained `<table-wrap>` data tables. Closed-form arithmetic consistency checks found **0 anomalies**.

### 4.3 ICLAC v14 Misidentified Cell Lines & Retraction Reconciliation (2 Live Papers)
Scanning 31 OA full texts against ICLAC v14 Table 1 identified **4** papers reporting wet-lab use of HeLa-contaminated lines (`MGC-803` and `SGC-7901`). Cross-checking against the official notice census removes **2 already-retracted papers**, leaving **2 live unretracted Level 2 findings**:

| PMCID | Year | Journal | DOI | YM role | Cell line(s) | ATCC source claim | Reconciled status |
|---|---:|---|---|---|---|---|---|
| `PMC6764945` | 2019 | *Nat Commun* | `10.1038/s41467-019-12292-5` | 13/14 (co-corr. in career ledger; middle slot in XML scan) | **`MGC-803`** (32 mentions) | **Yes** (`obtained from the ATCC`) | **Live unretracted — Level 2** (Excel and 62 oligos clean) |
| `PMC4700416` | 2016 | *Sci Rep* | `10.1038/srep18824` | Middle (12/15) | **`MGC-803` (26) + `SGC-7901` (5)** | No | **Live unretracted — Level 2** (2 oligos clean) |
| `PMC6599845` | 2019 | *Mol Oncol* | `10.1002/1878-0261.12527` | Middle (5/12) | `MGC-803` (31; plus `SGC7091` typo) | Yes (`obtained from the ATCC`) | **Excluded: Retracted 2022-12-01** (`PMC10373912`) |
| `PMC3909310` | 2014 | *PLoS One* | `10.1371/journal.pone.0088057` | Middle (14/18) | `MGC-803` (31) + `SGC-7901` (8) | No | **Excluded: Retracted 2023-03-29** (`PMC10057734`) |

> **Reconciliation note**: An automated XML metadata pass initially listed `PMC6599845` as live; cross-verification against the publisher notice record confirms it was formally retracted on **1 December 2022** (`10.1002/1878-0261.13331`) for figure reuse across at least six other publications. The live unretracted ICLAC Level 2 count is therefore **2**, not 3.

---

## 5. Full-Career OA Image & Western Blot Forensics (`0 / 14` New Unaddressed Anomalies)

A dedicated PubMed and Europe PMC disambiguation pass for the image-forensics corpus screened **203** candidate records and excluded **138** homonyms or unrelated institutions (including `PMID:38740543`, *J Gastroenterol Hepatol* 2024), leaving **65** disambiguated records (**58** original research articles, **4** reviews, and **3** standalone erratum/correction notices). Under a strict legal-access-only policy—never bypassing HTTP 403 walls or publisher paywalls—**20 open-access PDFs** were harvested and screened:

- **14** unretracted original research OA PDFs (the core screen for new, unaddressed anomalies)
- **3** already-retracted original research OA PDFs (retained for notice-watermark verification)
- **3** published correction-notice PDFs
- **19** original research articles available as PMC XML only (publisher PDF endpoints returned HTTP 403 and were not bypassed) and **22** closed/non-OA articles—meaning **41 of 58** original research articles could not be screened by PDF image forensics.

### 5.1 Computer-Vision Screening & Visual Plate Review

Across all **20 OA PDFs**, **364** valid raster figure objects were extracted (stripping journal headers and boilerplate icons) and screened via exact MD5 hashing, 64×64 normalized cross-correlation (original, horizontal flip, vertical flip, and 180° rotation), intra-figure SIFT clone detection, and cross-figure/cross-paper SIFT feature matching. All **28 top-ranked candidate comparison plates** (with `|A − B|` diffmaps), **4 published correction-notice pages**, and **4 full-page context renders** were inspected directly by eye.

**Headline finding: Zero new, unretracted, unaddressed image duplications or splices were confirmed across the 14 unretracted original research OA PDFs (`0 / 14`).** Every automated hit resolved as a benign typesetting, illustration, or microscopy artifact:

| Candidate category | Plates inspected | Visual verdict | Typical benign cause |
|---|---:|---|---|
| Cross-figure / cross-page SIFT | 10 | 10 / 10 acquitted | Repeated axis labels (`Relative expression`, `Normalized fold expression of miR-148a-3p`), ChIPseeker legend text (`Promoter / 5' UTR / ... / Distal Intergenic`); underlying blots and flow plots clearly distinct |
| Cross-paper SIFT | 6 | 6 / 6 acquitted | Shared plot headers (`H&E / Ki-67`, `Relative expression of`); distinct Western blots (`c-Myc` in `26729612` vs `CTDSPL2` in `20932329`) |
| Intra-figure clone SIFT | 12 | 12 / 12 acquitted | Periodic bar/stacked-bar chart geometry (`31562301`, `29127290`), schematic clipart icons (petri dish and mouse in `29127290`), and same-field multi-channel immunofluorescence splits (`29127290` p. 10, `34388251` p. 9) |
| Exact MD5 duplicates | 1 group | Acquitted (boilerplate) | PLoS page-1 journal header / OA logo shared across three PLoS papers |
| **New unretracted anomalies** | **28** | **`0` confirmed** | Strict zero-false-positive visual verification applied |

### 5.2 Reconciliation Against the Official Notice Census & Visual Proof

Cross-checking the image-forensics quarantine against Section 2 confirms that **all 3 retracted OA PDFs** and **all 5 corrected/annotated papers** (`PMID:25519956`, `PMID:35315911`, `PMID:33476555`, `PMID:24049083`, `PMID:24481854`) were **already accounted for inside `official_notices_9.csv`**. There is no 10th notice: the reconciled official notice count remains **`9 / 70` (12.86%: 4 retractions, 1 *NAR* Editor's Note, and 4 corrections/errata)**. What the PDF inspection adds is direct visual confirmation of the publisher notices themselves:

- **Red retraction watermarks verified on both *PLoS One* PDFs**: `PMID:23637748` (2013, `10.1371/journal.pone.0060369`) and `PMID:24498243` (2014, `10.1371/journal.pone.0088057`) visibly carry red **`RETRACTED`** watermarks across their article pages (see [2013 p. 5 render](../../reports/cams_full_career_audits/yanni_ma/images/plates/ctx_23637748_p5.jpg) and [2014 p. 5 render](../../reports/cams_full_career_audits/yanni_ma/images/plates/ctx_24498243_p5.jpg)). A third retracted OA PDF, **`PMID:27617961`** (*PLoS Genet* 2016, `10.1371/journal.pgen.1006259`), was formally retracted on **9 July 2026** (`PMID:42424268`).
- ***EMBO J* 2015 first-author Author Correction visually verified (`PMID:25519956` → `PMID:42469446`)**: Already logged in `official_notices_9.csv` (online 17 July 2026; print issue Aug 2026, `45(16):5976–5978`). Inspection of [notice p. 2](../../reports/cams_full_career_audits/yanni_ma/images/plates/notice_42469446_p2.jpg) and [notice p. 3](../../reports/cams_full_career_audits/yanni_ma/images/plates/notice_42469446_p3.jpg) confirms the exact amendments: Supp Fig 6E overlap corrected; duplicate KO teratoma H&E tile removed from Supp Fig 8B (`10 → 9` tiles); and Supp Figs S3/S4/S8 legends updated to disclose intentional reuse from Figs 2D/2E/2F/7G/7H.
- ***J Exp Med* 2022 Correction visually verified (`PMID:35315911` → `PMID:40184279`)**: Inspection of [notice p. 2](../../reports/cams_full_career_audits/yanni_ma/images/plates/notice_40184279_p2.jpg) and [notice p. 3](../../reports/cams_full_career_audits/yanni_ma/images/plates/notice_40184279_p3.jpg) confirms Fig 9 stamped **`CORRECTED 28 MAY 2025`**. The remaining reconciled entries—`PMID:33476555` (*Dev Cell* 2021 first-author Erratum `PMID:40485187`, non-OA), `PMID:24049083` (*NAR* 2014 Editor's Note `PMID:40087890` / `PMC11904777`, no new unaddressed image duplication found in screened PDF), and `PMID:24481854` (*Gastric Cancer* 2015 Correction `PMID:36136226`)—remain cleanly quarantined.

### 5.3 Editorial Takeaway

Set alongside Section 3, the image-forensics audit sharpens the central contrast of this dossier. **Historical image anomalies across Yanni Ma's coauthored record have largely been dealt with on the public ledger through four retractions and five post-publication notices**, and the 14 unretracted OA research PDFs legally accessible for screening yield **zero new image duplications (`0 / 14`)**. By contrast, the **`3 / 8` unretracted OA Source Data Excel anomalies**—including both **2025 *Nature*-portfolio papers** on which Yanni Ma serves as last-corresponding or co-corresponding author—remain **completely unaddressed** in the published literature. Those two 2025 spreadsheets, rather than the already-retracted older literature, represent the most urgent priority for raw-record verification.

> *Note: Comparison plates and visually verified notice pages are archived at [`reports/cams_full_career_audits/yanni_ma/images/plates/`](../../reports/cams_full_career_audits/yanni_ma/images/plates/). This screening covers the 20 legally accessible OA PDFs only and cannot rule out unscreened anomalies in the 41 original research articles lacking legal PDF access.*

---

## 6. Balanced Attribution & Institutional Verification Recommendations

### 6.1 Fair Attribution
1. **Role separation**: All **4 retractions** and the **2022 *Nature Cell Biology* Excel anomaly** sit in middle-coauthor positions, where day-to-day responsibility for primary data curation is typically shared or delegated. By contrast, Yanni Ma holds **last-corresponding (`22/22`)** and **co-corresponding (`6/7`)** roles on the **two 2025 *Nature*-portfolio Excel anomaly papers**, and **first-author** roles on **two corrected/erratum-bearing papers** (*EMBO J* 2015 `1/16`; *Dev Cell* 2021 `1/36`).
2. **Scope and negative controls**: Only **8 of 70** career papers expose open-access Excel Source Data; the remaining **62** predate mandates or sit behind paywalls and cannot be audited numerically from public files. Within the audited sample, **5 of 8 Excel sets are clean**, **all 325 BLASTed oligos are error-free**, and **all 3 XML tables pass arithmetic checks**.
3. **Evidence standard**: Reproducible statistical skews and hardcoded arithmetic midpoints do not, by themselves, establish intent or misconduct. Only raw instrument exports, lab notebooks, and file-revision histories reviewed by journals or institutional research-integrity offices can distinguish error, undocumented imputation, or fabrication.

### 6.2 Recommended Next Steps
- **Priority 1 — Raw data review (2025 corresponding-author papers)**: Request original instrument exports, analysis scripts, and complete biological-replicate records for *Nature Cell Biology* (`10.1038/s41556-024-01607-4`, `MOESM20` `Fig.7g/7h`, ascending pairs `p = 5.20 × 10⁻¹⁶`) and *Nature Communications* (`10.1038/s41467-025-63700-y`, `MOESM7` `Fig.2e` and `MOESM11` `Fig.6l`, `n = 2 → n = 3` midpoints with `...5` parity leaks).
- **Priority 2 — Collaborator inquiry (2022 middle-coauthor paper)**: Confirm with the corresponding group of *Nature Cell Biology* (`10.1038/s41556-022-00968-y`, `MOESM12` `Fig.6f`) how 7/7 consecutive 9-decimal columns came to store exact `(R1 + R2) / 2` values as a third replicate.
- **Priority 3 — Cell-line provenance disclosure**: Document STR authentication records and actual vendor provenance for `MGC-803` and `SGC-7901` in the two live papers (`PMC6764945` and `PMC4700416`), paying particular attention to the `"obtained from the ATCC"` statement in `PMC6764945`.
