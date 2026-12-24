# Modality 1 Audit Report — Rank 131: Wenjie Zheng (`郑文洁`)

## 1. Verified Identity & Official Affiliation
- **Name**: Wenjie Zheng (`郑文洁`)
- **Official Title & Department**: Chief Physician, Professor, Doctoral Supervisor, Department of Rheumatology and Clinical Immunology, **Peking Union Medical College Hospital (PUMCH)**, Chinese Academy of Medical Sciences & Peking Union Medical College (CAMS & PUMC), Beijing, China
- **ORCID**: `0000-0002-3165-8185` (public employment: PUMCH Dept. of Rheumatology, 1995–present; 0 works populated directly on ORCID, so publisher-linked ORCIDs + PubMed EFetch XML author-level affiliations were required)
- **OpenAlex**: `A5008382096`
- **Seed DOIs**:
  - `10.1038/s41467-024-53528-3` (PMID `39461948`, `PMC11513106`, *Nature Communications*, 2024)
  - `10.1038/s41467-025-63348-8` (PMID `40897707`, `PMC12405474`, *Nature Communications*, 2025)

## 2. Full-Career Disambiguation & Homonym Firewall (`0` Leaks)
- **Total PubMedArticle XML records fetched & audited**: **`816`** (harvested via ORCID, EuropePMC, PubMed ESearch `"Zheng, Wenjie"`/`"Zheng, Wen-Jie"`/`"Zheng W"`/`"Zheng WJ"`, notice queries, and explicit Jinan Univ/selenium homonym probe)
- **Verified Career Corpus**: **`142` papers** (`2003–2026`; `55` with PMCID, `128` with DOI)
  - **Era / Institution Split**: `PUMCH_CAMS` = **141**, `MULTICENTER_COLLAB` = **1** (PMID `26710910`, 2015, *Zhonghua Yi Xue Za Zhi*)
  - **Authorship Role Split**:
    - `corresponding_last`: **41**
    - `co_corresponding`: **9**
    - `first`: **9**
    - `middle`: **83**
- **Purged Homonyms & Non-Target Records**: **`671` records rejected**
  - `wrong_forename` (e.g., `Wei`, `Wen`, `Weiyang`, `Wenxin`, `Wenqi`, `Weiwei`, etc.): **505**
  - `jinan_univ_selenium_chem` (direct Jinan Univ / selenium nanomedicine `郑文杰` tag): **87** *(Note: ALL `110` records from the Jinan Univ / selenium probe were purged — 87 tagged directly as `jinan_univ_selenium_chem` and 23 under `missing_aff_insufficient_anchor` / `other_institution_homonym` / `wrong_forename`, yielding **0 leaks**)*
  - `missing_aff_insufficient_anchor`: **30**
  - `other_institution_homonym` (incl. Nantong Univ Affiliated Hospital & Wenzhou Med Univ Pediatric Rheumatology `Wenjie Zheng` homonyms!): **27**
  - `no_zheng_author`: **21**
  - `wenzhou_med_univ_pediatric_rheum` (manual post-disambiguation purge of `PMID 41692116` / `10.1016/j.jaci.2026.02.002`!): **1**

> [!IMPORTANT]
> **Critical Homonym Firewall Catch (`PMID 41692116`)**: `10.1016/j.jaci.2026.02.002` (*J Allergy Clin Immunol*, retracted 2026-06-01, 136 authors) initially matched `multicenter_exact_coauthor` because PUMCH coauthors participated in the consortium. Direct PubMed XML author-level verification proved **Author #93 `Wenjie Zheng` belongs to Department of Pediatric Rheumatology, The Second Affiliated Hospital and Yuying Children's Hospital of Wenzhou Medical University** — NOT PUMCH Wenjie Zheng (`郑文洁`). It was permanently purged before finalizing counts.

## 3. Official Retraction, EOC & Correction Notices
- **Verified Retractions**: **`0`**
- **Verified Expressions of Concern**: **`0`**
- **Verified Errata / Corrections**: **`3`**
  1. `10.1007/s10067-020-05026-2` (PMID `32394216`, 2020, *Clin Rheumatol*, `corresponding_last`) → Correction `10.1007/s10067-020-05206-0` (PMID `32519047`, 2020-06-09)
  2. `10.1186/s13075-022-02938-z` (PMID `36333776`, 2022, *Arthritis Res Ther*, `corresponding_last`) → Correction `10.1186/s13075-022-02962-z` (PMID `36527058`, 2022-12-16)
  3. `10.1038/s41467-024-53528-3` (PMID `39461948`, 2024, *Nat Commun*, **Seed 1**, `corresponding_last`) → Author Correction `10.1038/s41467-024-55702-z` (PMID `39753557`, 2025-01-03) — **does NOT address the Source Data Excel errors reproduced below**

*API note*: PubMed `CommentsCorrectionsList` was audited for `100%` of the 142 verified papers. On Crossref live checks, 5 Chinese domestic DOIs (CMA/PKU-JM) returned HTTP 404 (not registered in Crossref) and 6 returned transient HTTP 429 during retry.

## 4. Legal OA Source Data Excel OOXML Forensics
- **Download targets (`PMCID` or `10.1038/*`)**: **`58`** papers
- **Papers with downloadable OA Excel workbooks**: **`5`** papers (**`19`** workbooks scanned across all 12 OOXML detectors + 11 FP traps + Guardrails #2/#3/#5/#7/#8)
- **Summary Verdicts**:
  - **Seeds Reproduced (`L1`)**: **`2 / 2`**
  - **Net-New Excel `L1`**: **`0`**
  - **Net-New Excel `L2`**: **`0`**
  - **Net-New Automated Flags Dismissed as Benign FP Traps**: **`2`**

| Type | DOI | PMCID | Year | Journal | Role | Workbooks | Calibrated Verdict |
|---|---|---|---|---|---|---:|---|
| `NET-NEW` | `10.1186/s12865-021-00403-1` | `PMC7901184` | 2021 | *BMC Immunol* | `middle` | 4 | `CLEAN` |
| `NET-NEW` | `10.1073/pnas.2204289119` | `PMC9245671` | 2022 | *Proc Natl Acad Sci U S A* | `first` | 4 | `CLEAN_FP_TRAP_DISMISSED` |
| `SEED` | `10.1038/s41467-024-53528-3` | `PMC11513106` | 2024 | *Nat Commun* | `corresponding_last` | 1 | `L1_REPRODUCED_SEED` |
| `SEED` | `10.1038/s41467-025-63348-8` | `PMC12405474` | 2025 | *Nat Commun* | `corresponding_last` | 6 | `L1_REPRODUCED_SEED` |
| `NET-NEW` | `10.1186/s13073-026-01686-y` | `PMC13822012` | 2026 | *Genome Med* | `middle` | 4 | `CLEAN_FP_TRAP_DISMISSED` |

### 4.1 Seed Reproduction (`2 / 2` Confirmed `L1`, `XML <f> = 0`)
1. **Seed 1 — `10.1038/s41467-024-53528-3` (`PMC11513106`, *Nature Communications*, 2024)**
   - File: `41467_2024_53528_MOESM4_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`)
   - **Sheet `fig 3F-3K` (Fig.3K, `BDN` group, cols `L:P`, Sample 1–5)**:
     - `R059 ('IL-6')`: `[1.408218, 1.052537, 1.191636, 1.522214, 0.821408]`
     - `R060 ('IL-18')`: `[1.408218, 1.052537, 1.191636, 1.522214, 0.821408]`
     - **5/5 patient samples identical to 6 decimals**, while `HCN`, `HCN + 60 μg/ml FPP`, and `BDN + 60 μg/ml FPP` in the same rows are distinct.
   - **Sheet `fig S7` (Fig.S7B, `"Paired T-test were used"`, `IL-18` PDTC dose-response, cols `P:T`)**:
     - `R023 ('Sample 1') == R025 ('Sample 3')`: `[0.411558289, 1, 0.250353417, 0.568314575, 2.073000341]` (**5/5 doses identical to 9 decimals**)
     - `R024 ('Sample 2') == R026 ('Sample 4')`: `[0.278861698, 1, 4.060608641, 2.43496036, 1.035013306]` (**5/5 doses identical to 9 decimals**)
2. **Seed 2 — `10.1038/s41467-025-63348-8` (`PMC12405474`, *Nature Communications*, 2025)**
   - File: `41467_2025_63348_MOESM10_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`)
   - **Sheet `Fig3` (`IL-6 mRNA expression of LPS-stimulated HMDMs...` vs `TNF mRNA expression of LPS-stimulated HMDMs...`)**:
     - `R035 ('miR-6501-5p')`: `[0.44662285, 0.39163676, 0.53078872, 0.65213914, 0.32941168, 0.50045064]`
     - `R046 ('miR-6501-5p')`: `[0.64662285, 0.79163676, 0.73078872, 0.65213914, 0.72941168, 0.80045064]`
     - **6/6 biological replicates preserve all 7 trailing decimal digits verbatim**, differing **exclusively in the tenths digit** (`+0.2, +0.4, +0.2, +0.0, +0.4, +0.3`).
   - *Dismissed FP traps in Seed 2*: `Fig3` `R149–R188` (`miR122-5p` reused across paired Active/Inactive BD and ESR/CRP correlation plots — same underlying cohort variable) and `MOESM3_ESM.xlsx` (smallRNA-seq discrete count ties with `padj = 0.998264718`).

### 4.2 Net-New Automated Flags Audited & Dismissed as Benign FP Traps (`0` Net-New L1/L2)
- **`10.1073/pnas.2204289119` (`PMC9245671`, *PNAS*, 2022, `first` 1/16)** — `pnas.2204289119.sd05.xlsx` (`<f>=0`): all exact matches between `p.value` and `FDR` are R numeric underflow `0` and `'NA'` strings (`fate1`: `13,470` `'NA'` + `238` `0`; `fate2`: `13,903` `'NA'` + `51` `0`).
- **`10.1186/s13073-026-01686-y` (`PMC13822012`, *Genome Med*, 2026, `middle` 17/22)** — `Table_S5_The_ranking_outcomes_of_drug_prediction.xlsx` (`<f>=0`): `383/1,810` rows (rows `167–1811`) share exact 15-digit float values between `RGES score` and `KS score` (range `[-0.152595, +0.196221]`, 336 positive + 47 negative), consistent with shared Kolmogorov-Smirnov enrichment scoring in CMap/OCTAD-style pipelines (benign algorithmic identity).

### 4.3 Transparent Legal-Access Skips (`springer_http_503`)
- `10.1038/ng.2779` (PMID `24097066`, 2013, *Nat Genet*): `springer_http_503`
- `10.1038/nm.3914` (PMID `26214836`, 2015, *Nat Med*): `springer_http_503`
- `10.1038/cmi.2016.47` (PMID `27665947`, 2017, *Cell Mol Immunol*): `springer_http_503`
- `10.1038/s41598-017-17208-1` (PMID `29208971`, 2017, *Sci Rep*): `springer_http_503`

## 5. Privacy & Hygiene Verification
- Third-party Excel `docProps/core.xml` usernames emitted: **`0`**
- Raw email addresses emitted across deliverables: **`0`**
- Remote home-directory paths emitted across deliverables: **`0`**
- Temporary downloads (`oa_excels/`, `pubmed_xml_batches/`) removed from R2 after deliverable verification.
