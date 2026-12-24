# Modality 1 Full-Career & Source Data Excel Audit — Rank 129: Wei-Cai Yang (`杨维才`)

- **Subject**: Wei-Cai Yang (`杨维才`), Academician, Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (IGDB CAS)
- **Former Affiliations**: Temasek Life Sciences Laboratory / Institute of Molecular Agrobiology (Singapore), Cold Spring Harbor Laboratory (USA), Wageningen University (Netherlands, PhD 1990–1994)
- **Identifiers**: ORCID `0000-0003-0252-7079` | OpenAlex `A5068046498`
- **Audit Scope**: Modality 1 — Full-career disambiguation, official retraction/correction notices, seed re-verification, and legal OA Source Data Excel OOXML forensics (12 detectors + 11 FP traps + Guardrails #2/#3/#5/#7/#8).
- **Compute Placement**: Executed strictly on remote Linux server **R2**. No Cloudflare/anti-bot bypass attempted.
- **Privacy Note**: Non-author Excel `docProps/core.xml` creator/modifier usernames are omitted.

## 1. Full-Career Disambiguation Denominators

Anchored on ORCID `0000-0003-0252-7079`, PubMed EFetch XML (`"Yang, Wei-Cai"[Author]`, `"Yang, Weicai"[Author]`, initials+plant-domain), EuropePMC, and core co-author network (top anchors: Hong-Ju Li `n=32`, Peng-Fei Jia `n=17`, Dong-Qiao Shi `n=13`, Y. Luo `n=8`, J.-G. Meng `n=7`, S.-Y. Chen `n=7`).

| Metric | Count |
|---|---:|
| Candidate PMIDs fetched via PubMed EFetch XML | **162** |
| **Verified career papers (PubMed-indexed)** | **125** |
| **Purged homonyms (incl. manual review)** | **37** |
| Publication year span | **1992–2026** |
| ORCID works total | **25** (2 recent DOIs not yet indexed in PubMed: `10.1038/s41467-026-79800-2`, `10.3390/agronomy15081971`) |
| PMC-linked papers | **60** (33 flagged OA in EuropePMC) |

**Manual curation precision fixes**:
- **Purged (2 false positives)**: `PMID 40598768` (`Wen-Chao Yang`, Guizhou University, green pesticide) and `PMID 41829311` (`Weicai Yang`, Beijing water conservancy/hydropower polyurea).
- **Restored (2 false negatives)**: `PMID 8980533` (*Plant Mol Biol* 1996, early nodulin `ENOD12` with Wageningen advisor T. Bisseling) and `PMID 15694308` (*Curr Biol* 2005, MYB sperm-cell formation with F. Berger & D. Twell).

**Career Era Split (`n=125`)**:
- `IGDB_CAS_China`: **106**
- `US_EU_training`: **12**
- `Singapore_TLL_IMA`: **7**

**Authorship Role Split (`n=125`)**:
- `corresponding_last`: **64**
- `co_corresponding_or_penultimate`: **11**
- `co_corresponding`: **6**
- `first`: **7**
- `middle`: **37**

## 2. Official Retraction / Correction Notices

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Errata / Corrigenda**: **2 pairs** (4 linked PubMed records):
  1. *Nature* (2016): Corrigendum `10.1038/nature17985` (`PMID 27281212`) for `10.1038/nature16975` (`PMID 26863186`, *"A receptor heteromer mediates the male perception of female attractants in plants."*).
  2. *Journal of Genetics and Genomics* (2022): Erratum `10.1016/j.jgg.2022.02.015` (`PMID 35361371`) for `10.1016/j.jgg.2021.10.002` (`PMID 34699991`, *"Nucleolar histone deacetylases HDT1, HDT2, and HDT3 regulate plant reproductive development."*).

## 3. Seed Verification & Legal OA Source Data Excel Forensics

Probed **62** targets (60 PMC papers + Seed 2 + ORCID-only 2026 *Nat Commun* `10.1038/s41467-026-79800-2`) via AWS S3 `pmc-oa-opendata` (versioned `PMCxxxxxxx.` prefix) plus polite direct `nature.com` checks. Downloaded and OOXML-scanned **32 unique workbooks** across **8 papers**.

### 3.1 Seed Papers

1. **`10.1038/s41467-025-62067-4` (`PMC12311136`, *Nature Communications* 2025) — LIVE RE-CONFIRMED L1 `exact_block_copy`**:
   - Workbook: `41467_2025_62067_MOESM10_ESM.xlsx` | Sheet: **`Fig. S8`**
   - Formula counts (Guardrail #2): `workbook_total_formulas = 0`, `target_range_formulas = 0`
   - Verbatim headers:
     - `Fig. S8h`: `O1="Fig. S8h"`, `P3="Pixel intensity"`, `P4="mChe-2xPHPLC"`, `Q4="mNeonGreen-P4M(DrrA)"`
     - `Fig. S8i`: `S1="Fig. S8i"`, `S3="Pixel intensity"`, `S4="mChe-2xPHPLC"`, `T4="mNeonGreen-P4M(DrrA)"`
   - Finding: **ALL 92/92 intensity values** across `P5:Q50` (46 rows × 2 channels; start `2126.5 / 2979.5`, end `2429.5 / 2637.5`) are **bit-for-bit identical** to `S5:T50` (`Fig. S8i`). Both panels also share the identical probe spelling `mNeonGreen-P4M(DrrA)` (whereas `Fig. S8j–m` spell it `mNeoGreen-P4M(DrrA)`).
   - FP check: 3 raw `affine_ratio_alerts` on `Distance (μm)` columns (`A`, `H`, `O`) are dismissed as benign linear spatial sampling grids.

2. **`10.1038/s41477-020-0599-1` (`PMID 32055051`, *Nature Plants* 2020) — Live CDN Unavailable (HTTP 503)**:
   - No `PMCID` exists in PubMed/EuropePMC. Polite direct request to `nature.com` returned **`HTTP 503`** (no anti-bot bypass attempted). Retained from master ledger as `PRIORITY_INVESTIGATION` (`ADV-17`, `exact_block_copy`, `journal_notice_status = CLEAN`).

### 3.2 Net-New OA Workbooks Scanned (31 non-seed workbooks across 7 papers)

- **Net-new L1/L2 findings**: **0**
- **FP-filtered / dismissed raw alerts (4 papers)**:
  - `PMC10440988` (`10.1111/pbi.14073`, *Plant Biotechnol J* 2023, `PBI-21-1757-s001.xlsx`): 9 raw `exact_clones` hits — **DISMISSED (FP trap)**; metabolomics annotation candidate isomers (`Structure rank 1..5`, `Total score 1..5`) sharing identical molecular formulas naturally receive tied scores.
  - `PMC6677759` (`10.1038/s41467-019-11476-3`, *Nature Communications* 2019, `41467_2019_11476_MOESM5_ESM.xlsx`, `Figure. 3`): 4 raw `affine_ratio_alerts` — **DISMISSED (FP trap)**; LC-MS gibberellin (`GA12`–`GA3`) concentration vs. sample-mass/unit-conversion scaling (`slopes 50.6667, 123.9831, 139.0081, 139.0081`).
  - `PMC5383996` (`10.1186/s12915-017-0365-7`, *BMC Biology* 2017, `MOESM32` & `MOESM39`): 4 comments — **DISMISSED** (germplasm classification notes); 12 `Figure 4e` formulas — **DISMISSED** (explicitly labeled GUS fluorometric background `C22=313.4` subtraction and `t=60 min - Average(t=0 min)`). *Minor non-fabrication transparency note*: `AVERAGE` formulas omit single visual outlier replicates in `LUC` row 4 (`D4`), `GUS NA-0` (`F11`), `NB-0` (`F12`), and `NB-60` (`J12`, `L12`).
  - `PMC3818253` (`10.1371/journal.pone.0080218`, *PLOS ONE* 2013, `pone.0080218.s001.xlsx`): 4 raw `keyboard_walk_alerts` — **DISMISSED (FP trap)**; large-scale transcriptomics decimal-digit distribution artifact.
- **Zero-alert clean workbooks (3 papers)**: `PMC5960304` (*PNAS* 2018, 5 workbooks), `PMC6137978` (*JXB* 2018, 4 workbooks), `PMC13360111` (*Advanced Science* 2026, 5 workbooks).
- **Transparent access limitations**: Direct `nature.com` probes returned `HTTP 503` (no bypass attempted); `PMC10440988` had 1/6 S3 objects skipped and `PMC13210883` had 0/1 S3 object downloaded (timeout/size guard); `10.1038/s41467-026-79800-2` is not yet indexed in PubMed/EuropePMC.

## 4. Deliverables

- `summary.json`, `career_ledger.csv`, `official_notices.csv`, `excel_verdicts.json`, `report.md`
