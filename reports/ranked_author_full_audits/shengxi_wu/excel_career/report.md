# Modality 1 Audit Report: Shengxi Wu (武胜昔) — Rank 63

- **Affiliation**: Department of Neurobiology, Air Force Medical University / Fourth Military Medical University, Xi'an, China
- **ORCID**: `0000-0002-3210-9567` | **OpenAlex**: `A5100770373`
- **Known Seeds**: `10.1038/s41467-021-25353-5`, `10.1038/s41467-022-28429-y`, `10.1038/s41467-025-59473-z`
- **Overall Verdict**: **CLEAN — 0 retractions, 0 expressions of concern, 0 verified Source Data Excel OOXML manipulation hits**

## 1. Career Disambiguation Summary
| Metric | Count |
|---|---:|
| ORCID Public API DOIs | 13 |
| OpenAlex API DOIs | 0 (0 returned / rate-limited; covered by EuropePMC+PubMed) |
| EuropePMC unique works | 256 |
| PubMed E-utilities matched works | 251 |
| **Total Disambiguated Unique Works** | **257** |
| Excluded homonyms | 0 |
| Works with DOI | 247 |
| Works with PMCID | 142 |
| Open Access works | 115 |
| Role: `last_or_corresponding` | 64 |
| Role: `first_only` | 5 |
| Role: `middle` | 187 |
| Role: `unknown` | 1 |

## 2. Official Notices (Retractions / EoCs / Corrections)
- **Crossref DOIs verified (HTTP 200)**: 142 / 247 (all 251 PubMed PMIDs also checked via `CommentsCorrectionsList`).
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Author Corrections / Errata / Corrigenda**: **4 unique original-paper pairs** (1 `last_or_corresponding`, 3 `middle`):
  1. `10.1093/cercor/bhx117` (2018, *Cerebral Cortex*, `last_or_corresponding`) — Corrigendum `10.1093/cercor/bhy147` (PMID `29982541`, 2019)
  2. `10.1007/s00018-019-03385-x` (2020, *Cell Mol Life Sci*, `middle`) — Correction `10.1007/s00018-021-03870-2` (PMID `34156491`, 2021)
  3. `10.1007/s12264-023-01083-0` (2023, *Neurosci Bull*, `middle`) — Correction `10.1007/s12264-023-01105-x` (PMID `37639184`, 2023)
  4. `10.1016/j.neuron.2024.08.003` (2024, *Neuron*, `middle`) — Erratum `10.1016/j.neuron.2025.09.015` (PMID `40992370`, 2025)

## 3. Legal OA Source Data Excel OOXML Forensics
- **Springer/Nature DOIs scanned**: 64
- **EuropePMC OA PMCIDs probed**: 109
- **Unique papers with `.xlsx` Source Data**: **15** (including all 3 known seeds)
- **Total `.xlsx` workbooks inspected**: **31**
- **Workbook-total `<f>` formulas**: **0** (verified both via XML parse and raw regex `<(?:ns:)?f(?:\s|>)` on all seed & flagged workbooks; all published sheets contain flattened values)
- **`xl/comments*.xml` / threaded comments**: **0**
- **Hardcoded adjustment formulas / asymmetric range anomalies**: **0**
- **Verified hits (0% FP enforced)**: **0**

### False-Positive Elimination Log
1. **`10.1038/s41467-025-59473-z` (`41467_2025_59473_MOESM4_ESM.xlsx`, 48 `#N/A` cells)**: Located at rows 45+ directly below the marker-gene table ending at row 44 (`Pvalb`, `Tac1`). Benign missing-value placeholders; **0 anomalies**.
2. **`10.1038/s41467-025-59473-z` (`41467_2025_59473_MOESM13_ESM.xlsx`, 244 sheets, 56 exact duplicate column groups)**: Initial raw OOXML scan mapped `sheetN.xml` numbers sequentially to `workbook.xml` without resolving `xl/_rels/workbook.xml.rels`, producing spurious cross-condition sheet labels. Full re-verification using pure `openpyxl` confirmed all 56 duplicate groups (37 cross-figure, 19 same-figure) correspond to legitimately re-plotted cohorts / derived metrics (e.g., `Fig. 1n (left) SST-Cre` == `Fig. 1n (right) AUC` == `Supplementary Fig. 1h Social`; `Fig. 2h Pre` == `Supplementary Fig. 2a (left) PV`). Live Nature article page shows **no correction/retraction notices**. **0 verified anomalies**.
3. **`10.1038/s41467-026-79022-6` (`41467_2026_79022_MOESM8_ESM.xlsx`, 202 sheets, 46 exact duplicate column groups)**: Pure `openpyxl` re-verification confirmed all 4 cross-figure groups (`Fig2x` vs `FigS6c`: `PV alignment WT/KO`, `Endpoint alignment WT/KO`) and 42 same-figure groups (e.g., `Fig5n` vs `Fig5n_Left/Mid/Right`, `Fig2j` vs `Fig2u`) are identically labeled re-plots/decompositions. **0 verified anomalies**.

### Papers with `.xlsx` Workbooks Audited (15)
- `10.1007/s00213-020-05604-x`
- `10.1007/s12035-023-03431-7`
- `10.1007/s12264-025-01384-6`
- `10.1007/s12264-025-01422-3`
- `10.1007/s12264-026-01648-9`
- `10.1007/s12264-026-01672-9`
- `10.1038/nature25752`
- `10.1038/s12276-025-01425-0`
- `10.1038/s41467-021-25353-5`
- `10.1038/s41467-022-28429-y`
- `10.1038/s41467-025-59473-z`
- `10.1038/s41467-026-79022-6`
- `10.1038/s41593-019-0445-9`
- `10.1186/s13229-026-00704-5`
- `10.1186/s40168-026-02469-8`
