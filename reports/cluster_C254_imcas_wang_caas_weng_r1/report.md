# Cluster C254 — Ring-1 Same-PI Escalation (`Weishan Wang`, IMCAS & `Changjiang Weng`, HVRI-CAAS) + HVRI-CAAS Ring-2 Control

- **Compute Node**: R2 (`~/audit_C254_imcas_wang_caas_weng_r1/`)
- **Download Channel**: AWS Open Data `pmc-oa-opendata` S3 (direct `.xlsx`/`.xls`/`.zip` binary retrieval + recursive archive unpacking) with Springer Nature CDN fallback.
- **Seed Exclusions (Zero Double-Counting)**: Strictly excluded `C251` seed papers `PMC11847002` (`10.1038/s41467-025-57073-5`, `PMID 39987186`) and `PMC13507083` (`10.1038/s41467-026-75900-1`, `PMID 42642414`).
- **Post-Hoc Overlap Check**: **1 / 22** background papers overlapped a prior cluster (`Weishan_Wang_R1` `PMC10551041` ↔ `audit_C225_c219_ecust_scnu_njtech_r1`), retained honestly to preserve zero-pre-subtraction denominators. **0** hit overlaps.
- **Adversarial Guardrails (`SKILL.md` Section 5)**: Live Crossref `updated-by` check executed across all 22 unique DOIs; separate `workbook_total_formulas` vs `target_range_formulas` tracking; verbatim row/column headers inspected on every flagged file; partial-group `>=70%` delta check enabled; precision-aware midpoint & rounding null enforced.

## 1. Exact Clean Denominators & Results

| Cohort | Scope | EuropePMC Raw | Affiliated OA | Papers Scanned (w/ Excel) | Workbooks Scanned | Auto-Flagged (Raw) | 🔴 L1 New | 🟠 L2 New | Clean (`%`) | Post-Hoc Overlap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Weishan_Wang_R1** | Weishan Wang (IMCAS, Beijing, 2019-2026 OA, excl seed PMC11847002) | 43 | 18 | 6 | 27 | 0 | 0 | 0 | 6/6 (100.0%) | 1 |
| **Changjiang_Weng_R1** | Changjiang Weng (HVRI-CAAS, 2019-2026 OA, excl seed PMC13507083) | 34 | 32 | 3 | 24 | 1 | 0 | 0 | 3/3 (100.0%) | 0 |
| **HVRI_CAAS_R2** | HVRI-CAAS Ring-2 Control (distinct non-Weng last authors, 2022-2026 OA) | 121 | 25 | 13 | 32 | 4 | 0 | 0 | 13/13 (100.0%) | 0 |
| **Total** | — | — | — | **22** | **83** | **5** | **0** | **0** | **22/22 (100.0%)** | **1** |

> **Sampling Note**: Under strict HVRI-CAAS last-author affiliation + full XML author-name disambiguation + exclusion of `Changjiang Weng` (both as last author and co-author, removing `PMC12543117`) + verified AWS S3 Excel availability, `HVRI_CAAS_R2` achieved **`13 / 15`** distinct non-Weng last authors (never padded with adjunct/external-led papers).

## 2. Zero-FP Adjudication of All 5 Automated Flags

All 5 automated flags were verified directly against raw workbook cells and verbatim headers and adjudicated **100% BENIGN**:

- **`Changjiang_Weng_R1` | `PMC10914938` (`10.3389/fimmu.2024.1339510`)** — *PARTIAL_GROUP_FIXED_DELTA (13 .xls files)*: Raw ABI StepOnePlus/QuantStudio 96-well qPCR exports (Block Type: Fast 96-Well Block (0.1mL)); col S (Delta Ct) -> col U (Delta-Delta Ct = Delta Ct - calibrator constant).
- **`HVRI_CAAS_R2` | `PMC12827466` (`10.1038/s41467-025-67550-6`)** — *PARTIAL_OR_EXACT_COL_CLONE (49 flags)*: SPR/BLI sensorgram 'Time' x-axis columns (-37.9, -37.8, -37.7...) below ELISA OD table (Fig. 1 r15='Time'; Fig. 2 r15='Time') and SEC elution volume ('ml') x-axis columns (Supplementary Fig. 1).
- **`HVRI_CAAS_R2` | `PMC13340040` (`10.1128/spectrum.01201-26`)** — *PARTIAL_OR_EXACT_COL_CLONE (12 flags)*: Identical duplicated metabolomics table block inside same sheet with identical headers (WT1<=>WT1, M1<=>M1, cols B:M vs AF:AQ; 1,942 metabolites).
- **`HVRI_CAAS_R2` | `PMC13096511` (`10.1038/s41467-026-70430-x`)** — *CONST_RATIO_COL (2 flags)*: Standard KEGG enrichment output (Fig. S8B) where FoldEnrichment = RichFactor * (9199/147) (exact constant ratio 62.57823129...).
- **`HVRI_CAAS_R2` | `PMC13660984` (`10.1371/journal.ppat.1014675`)** — *SINGLE_EXACT_MIDPOINT_6DP (2 flags)*: Log10-transformed integer viral titers (FFU/mL): {40000, 30000, 22500} and {25000, 20000, 16000} happen to form exact geometric triples (30000=sqrt(40000*22500), 20000=sqrt(25000*16000)).

## 3. Interpretation & Escalation Conclusion

- **`Weishan Wang` (IMCAS, Beijing, R1)**: **0 / 6** non-seed Source Data Excel papers (27 workbooks) showed any fabrication/cloning anomaly (`6/6 = 100.0% CLEAN`). The `C251` hit `PMC11847002` (*Nat Commun* 2025) remains an **isolated single-paper priority anomaly** within currently available OA Source Data workbooks.
- **`Changjiang Weng` (HVRI-CAAS, R1)**: **0 / 3** non-seed Source Data Excel papers (24 workbooks) showed any fabrication/cloning anomaly (`3/3 = 100.0% CLEAN`; the 13 flagged `.xls` files in `PMC10914938` are raw ABI StepOnePlus qPCR `ΔCt → ΔΔCt` instrument exports). The `C251` hit `PMC13507083` (*Nat Commun* 2026) remains an **isolated single-paper priority anomaly** within available OA Source Data workbooks.
- **`HVRI-CAAS` Ring-2 Control (`N = 13` distinct non-Weng last authors)**: **0 / 13** papers (32 workbooks) showed any anomaly (`13/13 = 100.0% CLEAN`), providing no evidence of systemic Excel-level clustering at HVRI-CAAS in 2022–2026 OA Source Data.

*Forensic Language Note*: Without access to laboratory notebooks, raw instrument files, or author replies, these findings reflect **reproducible OOXML screening outcomes on legally accessible open-access Source Data workbooks**, not conclusions regarding unpublished or paywalled papers.
