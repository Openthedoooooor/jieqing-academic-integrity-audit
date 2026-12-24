# Modality 1 Full-Career Integrity Audit — Rank 124: Shujuan Liu (`刘淑娟`)

- **Official CJK Name**: `刘淑娟` (Chief Physician, Associate Professor, M.D./Ph.D., Department of Obstetrics and Gynecology, Xijing Hospital, Fourth Military Medical University / Air Force Medical University, Xi'an, China)
- **ORCID**: `0000-0003-0211-627X` | **OpenAlex**: `A5100740506`
- **Seed DOIs**: `10.1038/s41419-019-2221-x` (PMID `31932581`, *Cell Death Dis* 2020) & `10.1038/s41419-024-07311-3` (PMID `39719444`, *Cell Death Dis* 2024)
- **Status**: Completed on R2 (zero local heavy compute; zero third-party usernames or raw emails disclosed)

---

## 1. Strict Homonym Firewall & Disambiguation

`Shujuan Liu` is a high-frequency name in China (`423` unfiltered PubMed `"Liu, Shujuan"[FAU]` + `77` `"Liu, Shu-Juan"[FAU]`). Anchoring strictly on **ORCID `0000-0003-0211-627X`** + **PubMed EFetch XML** full author names, institutional affiliations, and OB/GYN/collaborator network:

| Metric | Count |
|---|---:|
| Unfiltered PubMed `"Liu, Shujuan"[FAU]` | 423 |
| Unfiltered PubMed `"Liu, Shu-Juan"[FAU]` | 77 |
| Unique candidate PMIDs EFetch-parsed (XML) | 573 |
| **Purged non-target homonyms & non-matching records** | **526** |
| — Explicit non-Xijing homonyms (NJUPT, Harbin, etc.) | 303 |
| — Other-institution homonyms | 149 |
| — No matching author name (from broad initial query) | 71 |
| — Borderline Xijing non-OB/GYN (`14514404` Burns, `23382372` Radiology) | 2 |
| — Initial-only insufficient proof | 1 |
| **Total Verified Career Corpus (`2003–2026`)** | **47** |

### Career Era & Authorship Role Split (`N = 47`)
- **Early Xijing Hospital Era (`2003–2013`)**: `5` papers
- **University of Oxford Era (`2014–2016`, WIMM / Nuffield Dept. OB/GYN, ORCID-verified)**: `3` papers (*Cancer Res* 2014, *Cancer* 2015, *Cancer Cell* 2016)
- **Return to Xijing Hospital / FMMU / AFMU Era (`2014–2026`)**: `39` papers (including collaborative neurosurgical ERAS studies with Bolin Liu confirmed by ORCID `0000-0003-0211-627X` on PMID `35984154` & `37072357`, plus `42135051` resolved in)
- **Authorship Roles**: `corresponding_last`: `9` | `co_corresponding`: `6` | `first`: `3` | `middle`: `29`

---

## 2. Official Notices Sweep (`N = 47` Verified Papers)

Checked live via **PubMed XML** (`PublicationTypeList` + `CommentsCorrectionsList`) AND **Crossref API** (`updated-by`, `update-to`, title notice keywords):
- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Errata / Corrections**: `0`

---

## 3. Legal OA Source Data Excel OOXML Forensics (`AWS S3 pmc-oa-opendata`)

All **`23` PMCIDs** in the verified corpus returned **HTTP 200** directly from AWS S3 `pmc-oa-opendata` (`0` errors; `0` Cloudflare/CAPTCHA bypasses). All archives were unpacked recursively:
- **`2` papers** yielded legal `.xlsx` workbooks (`4` unique SHA-256 workbooks scanned; `PMC12651799` zip and `PMC10124223` zip contained PDFs only).
- **Clean Denominators**: **`1/2` papers (`3/4` workbooks) CLEAN** (`CTM2-14-e1523-s002.xlsx`, `CTM2-14-e1523-s004.xlsx`, and `PMC9091366/Table_1.xlsx`).
- **Net-New Priority Investigation (`🔴 L1`)**: **`1/2` papers (`1/4` workbooks)** — **`PMC10775184` / `10.1002/ctm2.1523`**!

### 🔴 Priority Investigation Finding: `10.1002/ctm2.1523` (PMID `38193640`, *Clin Transl Med* 2024)
- **Title**: *Mutational profiling of mitochondrial DNA reveals an epithelial ovarian cancer-specific evolutionary pattern contributing to high oxidative metabolism*
- **Role**: **Last & Co-Corresponding Author (`14/14`, ORCID `0000-0003-0211-627X`)** alongside co-corresponding author Jinliang Xing.
- **File / Sheet**: `CTM2-14-e1523-s003.xlsx` (*Additional File 3*: `"original sequencing data of somatic mtDNA mutations (VAF > 0.8, n = 16) in private EOC cohort 1"`), Sheet `Private EOC cohort 1` (`16` data rows `R2:R17`).
- **OOXML Formula Audit (Guardrail #2)**: `workbook_total_formulas = 16` (live `=K2+L2 .. =K17+L17` in Column `M` `Site seq depth`); **`target_range_formulas = 0`** in Column `K` (`PBMC`, `Ref read count(N)`).
- **Exact Quantitative Anomaly — Period-9 Cyclic Copy-Paste (`7/7 = 100.0%`)**:
  - Tumor sequencing depths (Column `H`) are `16/16` unique.
  - Matched normal **PBMC `Ref read count(N)` (Column `K`, `K2:K17`)** contains only `9` unique values repeated in **exact consecutive row order starting at Row 11**:
    - Rows `K2:K10`: `[6469, 3160, 7085, 4997, 1187, 1832, 3744, 1202, 5769]`
    - Rows `K11:K17`: **`[6469, 3160, 7085, 4997, 1187, 1832, 3744]`**
  - Affected independent patient / mtDNA locus pairs:

| Row Pair | Patient 1 (mtDNA Pos) | Patient 2 (mtDNA Pos) | Exact Repeated PBMC Depth (`Col K`) |
|---|---|---|---:|
| `K2` vs `K11` | `OC-189` (`15737 G>A`) | `OC-017` (`5913 G>A`) | **`6469`** |
| `K3` vs `K12` | `OC-106` (`12866 T>C`) | `OC-132` (`2896 G>A`) | **`3160`** |
| `K4` vs `K13` | `OC-189` (`5913 G>A`) | `OC-029` (`4232 T>C`) | **`7085`** |
| `K5` vs `K14` | `OC-071` (`12128 T>C`) | `OC-040` (`5801 T>C`) | **`4997`** |
| `K6` vs `K15` | `OC-092` (`1334 G>A`) | `OC-017` (`15737 G>A`) | **`1187`** |
| `K7` vs `K16` | `OC-130` (`13799 T>C`) | `OC-024` (`7998 T>C`) | **`1832`** |
| `K8` vs `K17` | `OC-030` (`16195 T>C`) | `OC-106` (`93 A>G`) | **`3744`** |

  - **Conservative Probability Under Uniform Null**: Over the observed integer range `[1187, 7085]` (`5,899` values), `P = (1 / 5899)^7 ≈ 4.1 × 10⁻²⁷`.
  - **Rejected Benign Sub-Alert**: Automated `D1` flagged `Col K (Ref read count(N)) == Col M (Site seq depth)` — verified **benign** because `Col L (Alt read count(N)) == 0` and `Col M = K+L`.
  - **Secondary Minor Note**: Tumor `VAF` for `OC-030 pos=16195` shows `935 / 1089 = 0.8586` vs reported `0.85` (consistent with `s004.xlsx`, likely minor filtering difference; not primary anomaly).
  - **Calibrated Forensic Assessment**: This pattern is inconsistent with independent empirical sequencing read counts. Without raw BAM/VCF files, it cannot distinguish between (a) unverified/placeholder PBMC read counts pasted cyclically to fill the table or (b) a copy-paste clerical error overwriting `K11:K17`. **Priority clarification (`🔴`)** is warranted from the corresponding authors with original matched-PBMC sequencing pileups.
