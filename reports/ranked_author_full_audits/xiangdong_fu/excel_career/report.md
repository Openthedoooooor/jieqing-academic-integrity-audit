# Modality 1 Audit Report — Rank 81: Xiangdong Fu (傅向东)

- **Affiliation**: Institute of Genetics and Developmental Biology, Chinese Academy of Sciences (IGDB, CAS)
- **ORCID**: `0000-0001-9285-7543` | **OpenAlex**: `A5069625727`
- **Scope**: Career disambiguation + Official Notices (Retractions / EOC / Author Corrections) + Legal OA Source Data Excel OOXML forensics
- **Overall Verdict**: **CLEAN** — **0** verified official notices; **0** verified Source Data Excel OOXML anomalies

## 1. Career Disambiguation & Homonym Purge

- **Total merged candidate records** (ORCID + EuropePMC + PubMed XML): **404**
- **Purged `Xiang-Dong Fu` (付向东, UCSD / Westlake University, RNA splicing / PTB / reprogramming)**: **226**
- **Purged other unrelated homonyms**: **17**
- **Purged IGDB other-`X. Fu` colleagues** (e.g. `Xiaoyi Fu`, `Xing Fu`, `Xiqin Fu`, `Xiaokang Fu`, `Xingxue Fu`, `Xueling Fu`, `Xinhui Fu`, `Xijia Fu`): **22**
- **Purged ORCID/IGDB non-plant noise** (ex-AMBIGUOUS + `10.1128/mbio.00272-23` manual purge): **16**
- **Total purged**: **281**
- **Final clean verified career works**: **123**

| Author Role | Count |
|---|---|
| `last_corresponding` | 26 |
| `co_corresponding` | 25 |
| `first` | 6 |
| `middle` | 66 |
| `unknown` | 0 |

### Seed Verification
- `10.1038/s41586-018-0415-5` (*Nature* 2018, rice `GRF4` nitrogen use efficiency): **KEEP_TARGET** (`last_corresponding`, PMID `30111841`, PMCID `PMC6155485`)
- `10.1038/s41588-025-02376-y` (*Nature Genetics* 2025, chromatin loop extrusion): **KEEP_TARGET** (`last_corresponding`, PMID `41162789`)

> **OpenAlex Note**: The OpenAlex API returned connection reset/unreachable from the remote audit server during this run; career disambiguation was executed via ORCID Public API, EuropePMC REST API, PubMed E-utilities (search + full XML `efetch`), and Crossref REST API.

## 2. Official Notices Audit (0% FP Guardrail)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Author Corrections / Errata** (on verified clean career): **0**

### Prevented False-Positive Erratum Attributions
Two Errata initially surfaced under the broad `AUTH:"Fu X"` + IGDB affiliation query were **strictly excluded** after second-pass PubMed XML author-name verification proved Xiangdong Fu is **not** an author:
- `10.1016/j.molp.2023.12.008` (*Molecular Plant*, 2024; ErratumIn PMID `40318627`) — authored by **Xiaokang Fu**, not Xiangdong Fu.
- `10.1073/pnas.2417526122` (*PNAS*, 2025; ErratumIn PMID `40279396`) — authored by **Xingxue Fu** & **Chenjian Fu**, not Xiangdong Fu.

## 3. Legal OA Source Data Excel OOXML Forensics

- **Nature Portfolio (`10.1038/*`) pages checked**: **20**
- **PMCID papers checked**: **50** (42 PMC download requests returned HTML anti-bot challenge pages and were strictly skipped without bypassing)
- **Unique papers with real downloadable Excel Source Data**: **10**
- **Unique real Excel workbooks scanned**: **34** (**33** `.xlsx` + **1** genuine OLE2 `.xls`)
- **Total `.xlsx` sheets inspected**: **344**
- **Total raw `<f>` formula tags inspected**: **3252**
- **Total comments (`xl/comments*.xml` & `threadedComments`)**: **0**
- **Formula error values (`#REF!`, `#DIV/0!`, `#VALUE!`, etc.)**: **0**
- **External workbook links**: **0**
- **Hidden sheets**: **0**
- **Exact non-trivial duplicate numeric vectors**: **0**
- **Verified anomalies**: **0**

### Per-Paper Excel OOXML Summary

| Year | Journal | DOI | Role | Workbooks | Sheets (`.xlsx`) | `<f>` Formulas | Comments | Verdict |
|---|---|---|---|---:|---:|---:|---:|---|
| 2018 | Nature communications | `10.1038/s41467-018-03047-9` | `last_corresponding` | 3 | 3 | 0 | 0 | **CLEAN** |
| 2018 | Nature | `10.1038/s41586-018-0415-5` | `last_corresponding` | 1 | 10 | 1517 | 0 | **CLEAN** |
| 2022 | Nature communications | `10.1038/s41467-022-32364-3` | `middle` | 2 | 23 | 97 | 0 | **CLEAN** |
| 2023 | Nature communications | `10.1038/s41467-023-44003-6` | `middle` | 2 | 2 | 0 | 0 | **CLEAN** |
| 2023 | Nature plants | `10.1038/s41477-023-01367-3` | `middle` | 1 | 31 | 1 | 0 | **CLEAN** |
| 2023 | Nature plants | `10.1038/s41477-023-01556-0` | `middle` | 2 | 13 | 151 | 0 | **CLEAN** |
| 2025 | Nature communications | `10.1038/s41467-024-55809-3` | `middle` | 1 | 168 | 0 | 0 | **CLEAN** |
| 2025 | Nature genetics | `10.1038/s41588-025-02376-y` | `last_corresponding` | 2 | 39 | 713 | 0 | **CLEAN** |
| 2026 | Nature communications | `10.1038/s41467-026-74682-w` | `co_corresponding` | 17 | 35 | 85 | 0 | **CLEAN** |
| 2026 | Nature plants | `10.1038/s41477-026-02384-8` | `middle` | 3 | 20 | 688 | 0 | **CLEAN** |

### Benign Context Verification (0% FP)
- `10.1038/s41477-026-02384-8` (*Nature Plants* 2026, `middle`, `MOESM9_ESM.xlsx`, sheet `Fig. 1`): `TTEST(N6:N37,O6:O592,2,2)` was verified directly against cell counts (`n=32` vs `n=587` non-empty observations) — legitimate unequal-sample comparison.

## 4. Deliverable Integrity
- All email addresses redacted to `[REDACTED_EMAIL]`.
- Phone-number-like document creator metadata redacted to `[REDACTED_ID]`.
- Zero remote filesystem paths included in synced outputs.
