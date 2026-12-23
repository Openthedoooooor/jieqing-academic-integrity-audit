# Full-Career Integrity & OA Source Data Excel Audit: Yan Wang (CAMS-YW-1)

**Target Identity:** Yan Wang (State Key Laboratory of Molecular Oncology / Key Laboratory of Cancer and Microbiome, Cancer Hospital CAMS & PUMC) — primary ORCID `0000-0003-2563-255X`.

## 1. Ultra-Strict Homonym Disambiguation
- **Critical Homonym Finding:** OpenAlex author record `A5100322938` (`979` works) is **severely conflated** across unrelated institutions and cannot be used raw.
- Even within **CAMS Cancer Hospital itself**, PubMed per-author affiliations and ORCIDs separate **at least 3 distinct `Yan Wang` researchers**:
  1. **Target (`0000-0003-2563-255X`):** SKL Molecular Oncology / Key Laboratory of Cancer and Microbiome — epigenetics, chromatin remodeling, histone modifiers (`SETDB1`, `KDM5B`, `PRMT6`, `CARM1`, `CRL4B`, `USP7`, `JAB1`).
  2. **Excluded Homonym #1 (`0000-0002-1743-6383`):** Department of Medical Oncology — lung cancer / KRAS / EGFR-TKI / immunotherapy.
  3. **Excluded Homonym #2 (`0000-0002-1582-1317`):** Department of Medical Oncology — nursing / cognitive frailty / VTE systematic reviews.
- **Multi-anchor screen:** Pooled **1,688** unique candidate PMIDs across PubMed + EuropePMC -> **120 strictly verified records** (**116 original articles** + 4 linked erratum/correction notice articles; **122** non-matching/homonym PMIDs quarantined).
- **Career Era Breakdown (116 original articles):** `CAMS_SKL`: 95, `TMU`: 9, `PKU`: 8, `CMU`: 4.
- **Authorship Role Breakdown (116 original articles):** `LAST`: 35, `CO_CORR`: 5, `FIRST`: 3, `MIDDLE`: 73.
- **Minor Data Hygiene Note:** During PubMed XML parsing, 50 DOIs were corrected from cited-reference `<ArticleIdList>` nodes to primary `<PubmedData><ArticleIdList>` nodes before running the final Crossref census.

## 2. Official Retraction / EOC / Correction Census (PubMed + Crossref, 120/120 DOIs, 0 errors)
- **Retractions:** **0**
- **Expressions of Concern (EOC):** **0**
- **Distinct Original Papers with Published Correction/Erratum:** **6** (all **6/6** are `MIDDLE`-author papers; **0** `LAST`/`CO_CORR`/`FIRST`-author papers have any official notice):
  - `PMID:19509332` (`Proc Natl Acad Sci U S A`, 2009, `MIDDLE`, `10.1073/pnas.0901864106`) — Correction `10.1073/pnas.2426753122` (2025-02-06)
  - `PMID:27557628` (`Nat Commun`, 2016, `MIDDLE`, `10.1038/ncomms12648`) — Correction `10.1038/ncomms13462` (2016-11-04)
  - `PMID:30131072` (`Mol Cancer`, 2018, `MIDDLE`, `10.1186/s12943-018-0871-4`) — Correction `10.1186/s12943-026-02586-w` (`PMID:41656277`, 2026-02-09)
  - `PMID:30714292` (`Mol Oncol`, 2019, `MIDDLE`, `10.1002/1878-0261.12466`) — Correction `10.1002/1878-0261.12784` (2020-09-10; caught by Crossref, absent from PubMed links)
  - `PMID:30876762` (`EBioMedicine`, 2019, `MIDDLE`, `10.1016/j.ebiom.2019.02.012`) — 2 Errata: `10.1016/j.ebiom.2019.05.001` (`PMID:31097408`) & `10.1016/j.ebiom.2020.103041` (`PMID:33418498`)
  - `PMID:30975989` (`Nat Commun`, 2019, `MIDDLE`, `10.1038/s41467-019-09255-1`) — Author Correction `10.1038/s41467-020-19641-9` (`PMID:33184292`, 2020-11-12)

## 3. Complete Legal OA Source Data Excel Forensic Audit (OOXML + 13 FP Traps)
- **Harvest Coverage:** Screened all 116 original research articles via Springer Nature OA static-content + EuropePMC official OA APIs (100% legal OA, zero bypasses). Downloaded and audited **11 papers / 33 Excel workbooks** (`LAST`: 2, `FIRST`: 1, `MIDDLE`: 8).
- **Bottom Line (Strict 0% FP Standard):**
  - **`CONFIRMED_PRIORITY_L1`: 0 / 11 (0.0%)** — (`LAST`/`CO_CORR`: **0/2**, `FIRST`: **0/1**, `MIDDLE`: **0/8**)
  - **`QUALIFIED_L1_ALT_POSSIBLE`: 0 / 11**
  - **`DEMOTE_TO_L2`: 0 / 11**
  - **`CLEAN_NO_ANOMALY`: 8 / 11** (including both `LAST`-author workbooks: `PMID:31685800` and `PMID:33953349`)
  - **`RETRACT_CLAIM_FP`: 3 / 11** (every single raw automated hit falsified as benign):
    1. `PMID:30975989` (`Nat Commun` 2019, `MIDDLE`, already corrected): 8 raw subvector hits match identically labeled `Signature.3` / `ESCC508_signature3` cohort vectors reused between Main Fig 4c and Supp Fig 8 & 9a (**FP-2 / FP-9**).
    2. `PMID:37723144` (`Cell Discov` 2023, `FIRST`): 1 `CONST_RATIO_PAIR` hit in `TableS7` comparing `p.adjust` vs `qvalue` (Exact TableS7 H/G (qvalue/p.adjust) ratios rows 3..14: [0.903646, 0.903646, 0.903646, 0.903646, 0.903646, 0.903646] (constant pi0_hat = 0.903646)) — exact mathematical identity of Storey's `qvalue` vs BH `p.adjust` (**FP-6**).
    3. `PMID:40925909` (`Signal Transduct Target Ther` 2025, `MIDDLE`): 7 raw subvector hits match master sheet `mutated genes` vs filtered subset sheet `mutated genes (mutsigcv<0.05)` (**FP-2**).

## 4. Key Limitation & Transparency Note
- The majority of Yan Wang's recent `LAST`-author Nature-portfolio papers (`Cell Death Differ`, `Cell Death Dis`, `Oncogene`, 2024–2026) either do not publish separate `.xlsx` Source Data files on legal OA endpoints or are behind publisher paywalls without PMC full-text OA spreadsheets, so the OA Excel denominator for `LAST`/`CO_CORR` is **2 papers (3 workbooks)** — reported transparently without extrapolating beyond the audited sample.
- **Zero** fabricated or suspicious Excel anomalies were found in any audited workbook.
