# Modality 1 Forensic Audit Report — Rank 134: Xinhua Zhang (张新华)

- **Target Investigator**: Xinhua Zhang (`张新华`)
- **Primary Affiliation**: Department of Urology, Zhongnan Hospital of Wuhan University, Wuhan, China
- **ORCID**: `0000-0003-0267-428X` | **OpenAlex**: `A5100380936`
- **Seed Papers**: `10.1038/s41419-022-04522-4` (PMID `35075122`, PMC `PMC8786955`, *Cell Death Dis* 2022) & `10.3389/fonc.2021.630706` (PMID `33968730`, PMC `PMC8103545`, *Front Oncol* 2021)
- **Modality 1 Overall Verdict**: **CLEAN** — **0** retractions, **0** expressions of concern, **1** historical erratum (2006), **0** net-new actionable L1/L2 Excel anomalies (1 automated bioinformatics float-table FP trap dismissed).

## 1. Full-Career Disambiguation & Homonym Firewall

Because `Xinhua Zhang` is a very common name in China, we applied a strict evidence-based homonym firewall across PubMed EFetch XML (`"Zhang, Xinhua"`, `"Zhang, Xin-Hua"`, `0000-0003-0267-428X[auid]`, and targeted urology/co-author queries) and EuropePMC:

- **Raw unique candidate PMIDs fetched & inspected**: **763**
- **Verified Xinhua Zhang (`张新华`) career corpus**: **82** papers (`2002–2027`)
- **Purged homonyms / unrelated records**: **681** (including large unrelated pools from Guangzhou [98], Beijing [37], Nanjing [10, Jinling 1], Harbin [9], Zhejiang [6], Chengdu/Sichuan [5/4], plus Wuhan non-urology homonyms such as Hubei Cancer Hospital, Wuhan General Hospital of Guangzhou Military, Huazhong Agricultural University veterinary medicine, Tongji GI surgery, Wuhan Central Hospital neurology, and General Hospital of Central Theater Command).
- **Uncertain initial-only exclusion**: PMID `27389996` (*Andrology* 2016, `X Zhang` without `Xinhua` forename or `DiSanto` anchor) was excluded conservatively to avoid misattribution.

### Verified Career Eras / Geography Split

| Era / Verified Affiliation | Papers |
|---|---:|
| Zhongnan Hospital of Wuhan University (CN) | 60 |
| Albert Einstein College of Medicine, Bronx NY (US) | 5 |
| Zhongnan / Affiliated Collaboration | 4 |
| University of Florence, Andrology Unit (IT) | 4 |
| Albert Einstein / Early US Era (US) | 4 |
| University of Florence (IT) | 3 |
| Cooper Medical School / Rowan Univ (US collab) | 2 |

### Authorship Role Split

| Role | Papers |
|---|---:|
| `last` | 54 |
| `middle` | 17 |
| `first` | 11 |

- Explicit corresponding-author email verified (redacted in all deliverables): **16** papers; `last` author position: **54** papers; `first`: **11**; `middle`: **17**.

### Disambiguation Anchor Breakdown

| Anchor Rule | Papers |
|---|---:|
| `ZHONGNAN_URO_EXACT` | 32 |
| `ORCID_MATCH` | 18 |
| `CORR_EMAIL_MATCH` | 10 |
| `EMPTY_AFFIL_COAUTHOR_ANCHOR` | 6 |
| `EINSTEIN_BRONX_URO` | 5 |
| `FLORENCE_ANDROLOGY` | 4 |
| `EXACT_NAME_DISANTO_COAUTHOR` | 4 |
| `ROWAN_COOPER_DISANTO` | 2 |
| `ZHONGNAN_OTHER_URO_EXACT` | 1 |

## 2. Official Notices (PubMed XML & Crossref)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Errata / Corrections**: **1**
  - **PMID `16490018`** (`10.1111/j.1743-6109.2006.00207.x`, *J Sex Med* 2006): *Testosterone restores diabetes-induced erectile dysfunction and sildenafil responsiveness in two distinct animal models of chemical diabetes.* — `ErratumIn`: `J Sex Med. 2006 May;3(3):573`.
- Crossref API checked all **82** verified DOIs (`updated-by`, `update-to`, `relation`): **0** additional notices.

## 3. Legal OA Source Data Excel OOXML Forensics

- **Verified papers with PMCID**: **48 / 82**
- **PMCIDs present in AWS S3 `pmc-oa-opendata`**: **44 / 48** (4 older/non-OA PMCIDs not hosted in S3: `PMC3197356`, `PMC3328089`, `PMC3340899`, `PMC5616035`)
- **Papers listing spreadsheet/zip supplementary files**: **4**
  - `PMC9820459` (2022 *Int J Mol Sci*): `ijms-24-00056-s001.zip` (downloaded via S3, HTTP 200; contains 1 PDF only, no spreadsheets).
  - `PMC10003121` (2023 *Int J Mol Sci*): `ijms-24-04911-s001.zip` (downloaded via S3, HTTP 200; contains 5 PDFs only, no spreadsheets).
  - `PMC11763014` (2025 *Sci Rep*): 5 `.xlsx` files downloaded via S3 (HTTP 200) and audited.
  - `PMC13434402` (2026 *Cell Death Dis*): 1 `.xlsx` file downloaded via S3 (HTTP 200) and audited.
- **Total files downloaded**: **8** | **Skipped (HTTP errors)**: **0** | **Spreadsheets audited**: **6**

### Per-Workbook Verdict Table (12 OOXML Detectors + 11 FP Traps)

| PMCID | Year / Journal | File | Sheets | `workbook_total_formulas` | `target_range_formulas` | Verdict | Notes |
|---|---|---|---:|---:|---:|---|---|
| `PMC11763014` | 2025 Sci Rep | `41598_2025_86644_MOESM11_ESM.xlsx` | 5 | 0 | 0 | **FP_TRAP_DISMISSED** | Keyboard-walk detector flagged 4 large automated bioinformatics tables (CDH1_pos: 13,410 rows; VIM_neg: 8,237 rows; CDH2_neg: 6,699 rows; DIFF_down: 9,115 rows) containing IEEE-754 ~15-digit floating-point correlation/DESeq2 outputs sorted monotonically. Classified as textbook automated-output FP trap (0 human-typed fabrication signal). |
| `PMC11763014` | 2025 Sci Rep | `41598_2025_86644_MOESM12_ESM.xlsx` | 2 | 0 | 0 | **CLEAN** | 0 OOXML detector alerts; 0 formulas. |
| `PMC11763014` | 2025 Sci Rep | `41598_2025_86644_MOESM13_ESM.xlsx` | 2 | 0 | 0 | **CLEAN** | 0 OOXML detector alerts; 0 formulas. |
| `PMC11763014` | 2025 Sci Rep | `41598_2025_86644_MOESM14_ESM.xlsx` | 1 | 0 | 0 | **CLEAN** | 0 OOXML detector alerts; 0 formulas. |
| `PMC11763014` | 2025 Sci Rep | `41598_2025_86644_MOESM15_ESM.xlsx` | 7 | 0 | 0 | **CLEAN** | 0 OOXML detector alerts; 0 formulas. |
| `PMC13434402` | 2026 Cell Death Dis | `41419_2026_8867_MOESM3_ESM.xlsx` | 2 | 1 | 1 | **CLEAN** | De-identified clinical table (Sheet1, sequential integer IDs 1..104, zero PII) plus Nocturia frequency vs MMP7 table (Sheet2) containing 1 live formula: Sheet2!E15 = =PEARSON(A2:A99,B2:B99). Benign text-typed value "3" at Sheet2!A3 noted as minor formatting quirk. |

## 4. Privacy & Hygiene Verification

- Third-party Excel `docProps/core.xml` creator/lastModifiedBy usernames: **redacted / not emitted**.
- Clinical tables (`PMC13434402` `Sheet1`): de-identified sequential integer IDs (`1..104`), **0** patient PII detected.
- Raw email addresses and absolute server paths: **programmatically verified 0 leaks** across all 5 deliverable files.
- Bulky temporary downloads on R2 deleted after verification.
