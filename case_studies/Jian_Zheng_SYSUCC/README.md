**[简体中文](../../具体案例/郑健_中山大学肿瘤防治中心/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Jian Zheng (Sun Yat-sen University Cancer Center): Disambiguated Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0001-9831-7038` · **OpenAlex:** `A5036905517` · **Verified Institutional Trajectory:** Cancer Hospital, Chinese Academy of Medical Sciences (CHCAMS, Beijing; early Dongxin Lin lab) → State Key Laboratory of Oncology in South China, Sun Yat-sen University Cancer Center (SYSUCC, Guangzhou) · **Core Disambiguated Ledger:** `88` articles (`2010–2026`; `125` homonyms purged; `38` ORCID Figshare dataset stubs separated; `19` corresponding/last roles) · **Long-Term Collaborator Cross-Reference:** Dongxin Lin (Rank #24, [Dossier](../Dongxin_Lin_SYSUCC/README.md) · [Full-Career Excel Report](../../reports/ranked_author_full_audits/dongxin_lin/excel_career/report.md)) · **Last Updated:** 2026-12-24

> **At a Glance:** Fair assessment of Jian Zheng (SYSUCC) requires **two strict guardrails**. First, **rigorous disambiguation and notice reconciliation**: **`125`** homonyms or non-JZ records were purged and **`38`** ORCID Figshare supplementary dataset stubs were separated to isolate **`88`** true peer-reviewed articles (**`42`** `shared_with_Dongxin_Lin` vs **`46`** `independent_of_Dongxin_Lin`), carrying **`0` Retractions, `0` Expressions of Concern (EOCs), and `6` corrected-article notice entries** (`13` total notice rows). Second, **fair collaboration attribution without double-counting**: across **`13`** audited Nature Portfolio Source Data Excel papers (**`84`** raw OOXML workbooks parsed), **100% of high-severity Excel anomalies (`3/3`: `s41467-021-23904-4`, `s41467-019-09712-x`, `s41588-022-01173-1`) are prior records shared with Dongxin Lin (`0` new Excel anomalies)**. By sharp contrast, Jian Zheng's **independent** output shows a remarkably clean record: **`4/4` (`100.0%`)** independent OA Source Data Excel papers are **clean**, **all `10/10` (`100.0%`)** oligo-bearing papers (`152` unique sequences) pass **BLAST** with **`0` sequence errors**, and **all `32/32` (`100.0%`)** visually inspected legal OA image plates (`1,389` extracted panels) are **clean**. The only secondary/methodological findings are **`3`** papers reporting `ICLAC v14` misidentified (`HeLa`-contaminated) cell lines (`2` shared, `1` independent middle-author) and **`2`** independent retrospective clinical studies containing Cox regression table reporting/typesetting errors (`PMC6603411`, `PMC6909492`).

![Jian Zheng Disambiguated Career and Stratified Three-Modality Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Disambiguation, Collaboration Stratification & Authorship Roles

Because "Jian Zheng" is a common biomedical name, career reconstruction anchored **ORCID `0000-0001-9831-7038`**, **OpenAlex `A5036905517`**, institutional trajectory (CHCAMS Beijing → SYSUCC Guangzhou), research domain (cancer genetics, epitranscriptomics, GI oncology), and co-authorship networks across ORCID API, EuropePMC, and PubMed `efetch` XML *(note: OpenAlex works API returned HTTP 429 shared-IP daily quota exhaustion during harvest)*.

| Metric | Count | Share / Basis |
|---|---:|---|
| Homonyms / non-JZ records purged | **`125`** | Purged via ORCID and institutional anchors |
| ORCID Figshare dataset stubs separated | **`38`** | Excluded from peer-reviewed denominator |
| **Core disambiguated peer-reviewed articles (`n`)** | **`88`** | `2010–2026` (all `3/3` prior Excel target DOIs retained) |
| — `shared_with_Dongxin_Lin` | **`42`** | `47.7%` (aligns with Dongxin Lin's ledger count of `41`) |
| — `independent_of_Dongxin_Lin` | **`46`** | `52.3%` |
| — `corresponding_last` | `12` | `13.6%` |
| — `co_corresponding` | `7` | `8.0%` (**`19` corresponding roles = `21.6%`**) |
| — `first` | `8` | `9.1%` |
| — `last_non_corr` | `3` | `3.4%` |
| — `middle` | `56` | `63.6%` |
| — `unknown` | `2` | `2.3%` |

---

## 2. Full-Career Official Notices Census

Cross-checking **`87/87`** PMIDs via PubMed `efetch` and **`82/88`** DOIs via the Crossref API yields:

- **Retractions:** **`0`**
- **Expressions of Concern (EOC):** **`0`**
- **Corrected Articles:** **`6`** (`13` total notice rows across `4` primary articles plus `2` published erratum-article PMIDs)

| Year | Journal | Primary DOI / PMID | Attribution | Role | Official Notice & Date |
|---|---|---|---|---|---|
| 2017 | *Gastroenterology* | `10.1053/j.gastro.2017.02.006` / `28209530` | Shared w/ Dongxin Lin | `middle` | Erratum `10.1053/j.gastro.2021.04.016` (PMID `33865806`, `2021-05`) |
| 2019 | *Molecular Cancer* | `10.1186/s12943-019-1038-7` / `31230592` | Shared w/ Dongxin Lin | `middle` | Correction `10.1186/s12943-026-02780-w` (PMID `42701193`, `2026-09`) |
| 2021 | *J Immunother Cancer* | `10.1136/jitc-2020-001498` / `33782107` | Independent | `middle` | Correction `10.1136/jitc-2020-001498corr1` (PMID `34344726`, `2021-08`) |
| 2025 | *J Gastroenterol* | `10.1007/s00535-025-02252-w` / `40285860` | Independent | `co_corresponding` | Correction `10.1007/s00535-025-02274-4` (PMID `40576785`, `2025-06`) |

---

## 3. Modality I: Legal OA Source Data Excel OOXML Audit (`10/13` Clean; `4/4` Independent Clean)

Out of `77` candidates scanned (`16/16` Nature Portfolio `10.1038/` articles fetched directly), **`84/96`** workbooks were parsed directly from raw `xl/worksheets/sheet*.xml` across **`13`** unique Nature Portfolio papers *(one oversized workbook `10.1038/s41467-023-41861-y` `MOESM8` > 40 MB was skipped; `10` non-Nature EuropePMC links returned HTTP 404)*.

### A. Stratified Clean Denominators (Zero Double-Counting)

| Stratum | Audited Papers | Prior Shared Anomalies | New Anomalies | Clean |
|---|---:|---:|---:|---:|
| **`shared_with_Dongxin_Lin`** | `9` | **`3`** (`3/3` prior shared) | **`0`** | **`6 / 9`** (`66.7%`) |
| **`independent_of_Dongxin_Lin`** | `4` | **`0`** | **`0`** | **`4 / 4`** (**`100.0%`**) |
| `corresponding_or_last` | `7` | `3` | `0` | `4 / 7` (`57.1%`) |
| `first` | `1` | `0` | `0` | `1 / 1` (`100.0%`) |
| `middle` | `5` | `0` | `0` | `5 / 5` (`100.0%`) |
| **Total** | **`13`** | **`3`** | **`0`** | **`10 / 13` (`76.9%`)** |

### B. Three Re-Verified High-Severity Excel Anomalies (`3/3` Shared w/ Dongxin Lin; `<f>=0`)

1. ***Nature Communications* 2021 (`10.1038/s41467-021-23904-4`, `corresponding_last`, shared w/ Dongxin Lin)**
   `41467_2021_23904_MOESM7_ESM.xlsx` (metadata creator `X-Ice man`, `<f>=0`): `159` hardcoded Seahorse metabolic cells shifted by exact keyboard-sequence offsets. Verbatim raw XML examples:
   - `Fig 2!K73 = 11.512409999999999` → `Fig S10!P22 = 14.635820000000001` (exact **`+3.12341`**)
   - `Fig 2!L73 = 18.984310000000001` → `Fig S10!Q22 = 14.749750000000001` (exact **`-4.23456`**)
   - `Fig 2!M73 = 19.568519999999999` → `Fig S10!R22 = 16.333960000000001` (exact **`-3.23456`**)
   - `Fig S9!Q34 = 212.434` → `Fig S10!T6 = 227.77959999999999` (exact **`+15.3456`**)
   - `Fig S9!R34 = 201.56270000000001` → `Fig S10!U6 = 212.9083` (exact **`+11.3456`**)
   - `Fig S9!S34 = 179.179` → `Fig S10!V6 = 200.52459999999999` (exact **`+21.3456`**)
   - `Fig S12!H78:H79` → `I78:I79` (exact **`+40` / `+60`** offsets)
2. ***Nature Communications* 2019 (`10.1038/s41467-019-09712-x`, `co_corresponding`, shared w/ Dongxin Lin)**
   `41467_2019_9712_MOESM9_ESM.xlsx` (`sheet6.xml` / `Fig 6`, `<f>=0`): integer-shifted 4-decimal tails and exact duplicates:
   - `.8568` tail: `D6 = 1.8568`, `G11 = 4.8567999999999998`, `D37 = 0.85680000000000001`
   - `.4889` tail: `H7 = F27 = G38 = 3.4889000000000001`
   - `.2458` tail: `J9 = H29 = H40 = 2.2458`
   - `.6314` tail: `E17 = 2.6314000000000002`, `L28 = L39 = 1.6314`
3. ***Nature Genetics* 2022 (`10.1038/s41588-022-01173-1`, `corresponding_last`, shared w/ Dongxin Lin)**
   Verbatim 16-digit float duplicated across two separate workbooks (`<f>=0`):
   - `41588_2022_1173_MOESM10_ESM.xlsx` (`sheet4.xml` `Ex_Fig.3p!I18`): `<v>8.315431360282975E-5</v>`
   - `41588_2022_1173_MOESM15_ESM.xlsx` (`sheet4.xml` `Ex_Fig.6p!I4`): `<v>8.315431360282975E-5</v>`

### C. Non-Seed Audited Papers (`10/10` Clean — Zero False Positives)

- **Independent clean papers (`4/4` = `100.0%`):**
  - `10.1038/s41388-022-02186-0` (*Oncogene* 2022, `middle`, `1` wb) — Clean.
  - `10.1038/s41388-022-02229-6` (*Oncogene* 2022, `middle`, `2` wb) — Clean.
  - `10.1038/s41467-022-35096-6` (*Nat Commun* 2022, `middle`, `1` wb) — `14` cross-sheet flags are 3-decimal IEEE-754 floats (`0.096`, `0.087`, `0.091`, etc.); benign.
  - `10.1038/s41467-024-52153-4` (*Nat Commun* 2024, `middle`, `8` wb) — Full 53-sheet `MOESM12` (`678,928` numeric cells) verified: cross-sheet matches represent legitimate reuse of Stereo-seq cohort signature scores (`Fig1e` vs `Fig7f`, row offset `+9563`) and 3-dp `FindAllMarkers` P-values; benign.
- **Shared clean papers (`6/6`):** `s41590-026-02708-y` (*Nat Immunol* 2026, `corresponding_last`, `14/14` wb clean), `s41556-025-01667-0` (*Nat Cell Biol* 2025, `corresponding_last`, `22` wb incl. `988` live formulas, clean), `s41467-023-41861-y` (*Nat Commun* 2023, `middle`, `4` wb clean), `s41588-023-01568-8` (*Nat Genet* 2023, `corresponding_last`, `11` wb; `0.0033` step is uniform x-axis grid spacing, clean), `s41388-021-01978-0` (*Oncogene* 2021, `corresponding_last`, `2` wb clean), and `ng.3568` (*Nat Genet* 2016, `first`, `1` wb clean).

---

## 4. Modality II: Primer/BLAST, ICLAC Cell Lines & PMC JATS XML Forensics

Across **`71` legal OA PMC JATS XMLs** (**`61` full-body XMLs**), after excluding `9,216` non-oligo rows (BCR repertoire sequences and TF binding motifs), three deterministic audits were executed:

1. **Primer / siRNA / shRNA / sgRNA BLAST (`10` papers / `187` rows / `152` unique oligos):** **`0` BLAST sequence anomalies (`100.0%` clean)** and `0` non-trivial `F==R` duplicates (`113` exact RefSeq RNA matches, `9` exact genomic-only matches, `65` deterministically acquitted cloning overhangs, stem-loop RT primers, circRNA back-splice junction primers, and universal negative controls).
2. **`ICLAC v14` Misidentified Cell Lines (`71` XMLs vs `560` Table-1 entries):** **`3` papers (`6` cell-line instances)** confirmed, with `15` raw non-cell-line alias matches (`SH-2`/`SH-3` protein domains, `McCoy` medium, etc.) acquitted:

| PMCID | Year | Attribution | Role | ICLAC ID | Claimed Line | Actual Contaminant | Body Mentions |
|---|---:|---|---|---|---|---|---:|
| `PMC4039483` | 2014 | Independent | `middle` | `ICLAC-00625` | `BCaP-37` | `HeLa` | 24 |
| `PMC7392023` | 2020 | Shared w/ Dongxin Lin | `co_corresponding` | `ICLAC-00549` / `00550` / `00577` / `00554` | `BEL-7402`, `BEL-7404`, `SGC-7901`, `SMMC-7721` | `HeLa` (`BEL-7402` also `HCT 8`) | 1 each |
| `PMC8025027` | 2021 | Shared w/ Dongxin Lin | `middle` | `ICLAC-00474` | `CNE-2` | `HeLa` | 3 |

   *(`Eca-109`/`EC109` is not listed in `ICLAC v14` Table-1 and is therefore not counted.)*
3. **Closed-Form Clinical Table Math (`322` `OR/HR/RR/CI` cells):** **`2` independent papers (`3` row-level reporting errors)** confirmed, with `5` non-ratio median (IQR) / percentage alerts acquitted:

| PMCID | Year | Attribution | Role | Table & Row | Reported | Closed-Form Recomputed | Error Type |
|---|---:|---|---|---|---|---|---|
| `PMC6603411` | 2019 | Independent | **`corresponding_last`** | Table 4 (Multivariate Cox) — `MMP-9 (> 1.5 vs <= 1.5)` | `HR = 2.86 (0.85–9.65), P = 0.91` | `geom_mid = 2.864`, `SE = 0.6200`, `z = 1.6948`, Wald two-sided **`P = 0.090`** | **Missing leading zero** (`0.09` → `0.91`) |
| `PMC6909492` | 2019 | Independent | `middle` | Table 2 (Univariate Cox) — `>= 12 months` | `HR = 0.618 (0.450~3.829), P = 0.618` | `geom_mid = 1.313`; Wald z-test using `HR = 1.313` gives **`P = 0.618`** (exact 3-dp match) | **Column paste shift** (`P = 0.618` pasted over true `HR ~ 1.313`) |
| `PMC6909492` | 2019 | Independent | `middle` | Table 2 (Multivariate Cox) — `Tumor size > 5 cm` | `HR = 2.713 (0.883~8.331), P = 0.262` | `geom_mid = 2.712` (consistent); `SE = 0.573`, `z = 1.743`, Wald two-sided **`P = 0.081`** vs `0.262` | **P-value / CI Wald inconsistency** (author verification warranted) |

---

## 5. Modality III: Legal OA Image Forensics (`0/32` Clean — `100.0%`)

Strictly honoring legal open-access boundaries (`0` paywall/403 bypasses), **`32 / 83`** papers were harvested (`31` AWS S3 `pmc-oa-opendata` native figures + `1` publisher HTTP-200 OA PDF; `5` PMCID papers were `paywalled_or_403` and `46` had `no_oa_url`).

- **Screening scale:** **`1,389` extracted panels** (`174` full figures + `1,215` atomic sub-panels), `1,185` feature-indexed panels, **`30,458`** intra-paper pairs checked, **`2,000`** bounded cross-paper pairs verified (from `31,149` raw voted pairs), and **`32/32`** rendered diffmap plates visually inspected (`2.7 MB` total).
- **Verdict:**
  - **High-severity image duplications:** **`0/32` (`0` shared, `0` independent)**.
  - **Lower-priority image duplications:** **`0/32` (`0` shared, `0` independent)**.
  - **All `32/32` plates rejected as benign:** bar-chart/forest-plot/GSEA templates, shared genome-browser annotation tracks, graphical abstracts reusing main schematics, multiplex IF channel splits (`PMC11375053 Fig. 7`), distinct xenograft tumor sets on a shared yellow mat (`PMC9662857`), serial TMA histology stains in shared zoom frames, and distinct histology grid rows. No rejected benign plates are copied into this dossier.

---

## 6. Scope, Fairness & Deliverables

All findings derive exclusively from legally accessible public records and open-access files (ORCID, PubMed, Crossref, EuropePMC, PMC JATS XML, and HTTP-200 publisher supplementary files/PDFs), enforcing strict homonym purging, fair collaboration stratification, zero PDF storage in this dossier, and zero personal contact information.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/郑健_中山大学肿瘤防治中心/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/郑健_中山大学肿瘤防治中心/figures/fig1_career_and_audit_profile.png)
- **Collaborator Dossier:** Dongxin Lin (Rank #24, [English Dossier](../Dongxin_Lin_SYSUCC/README.md) · [中文档案](../../具体案例/林东昕_中山大学肿瘤防治中心/README.md) · [Full-Career Excel Report](../../reports/ranked_author_full_audits/dongxin_lin/excel_career/report.md))
