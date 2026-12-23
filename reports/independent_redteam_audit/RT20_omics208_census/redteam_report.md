# RT-20 Independent Hostile Red Team Report: 100% Live API Census of All 208 Omics Papers

- **Audit Date**: `2026-12-21T05:06:00Z`
- **Compute Node**: `R1` (`Lu-1`, max 6 threads; NCBI serialized; Crossref retry cleared 100% of HTTP 429s)
- **Scope**: **198** separated Pure Omics papers (`pure_omics_open_science_compliance.csv`) + **10** Cross-Modal Omics L1 papers still in `live_unique_l1_papers_master.csv` = **208 papers (100% census, 0 missing accessions)**
- **Accounting Verified**: `206` (ADV-11 original pool) `− 8` (purged ADV-11 `PXD/IPX` iProX mirror FPs) `= 198`, with **`0` DOI overlap** against `live_unique_l1_papers_master.csv` (`1,539` rows).

## 1. Live Repository Census Results (247 Unique Accession Probes)

| Repository / API | Probed | Live Result | Negative Control |
|---|---:|---|---|
| **MetaboLights** (`MTBLS*`) | `220` | **`220 / 220 (100.0%)` `PRIVATE_OR_CURATION_401`** · `0` public HTTP 200 · `0` HTTP 404/400 | `MTBLS99999999` → `HTTP 400 BAD_REQUEST_400` |
| **Proteomics** (`PXD*` across PRIDE v2, ProteomeCentral, iProX ProXI) | `4` | **`3` `PUBLIC_VERIFIED`** (`PXD040377`, `PXD040380`, **`PXD054616`**) · `1` `NOT_FOUND` (`PXD54616`, missing leading `0`) | `PXD99999999` → `PRIDE 404 / PC 404 / iProX 200 null` |
| **NCBI** (`GSE*`/`PRJNA*` via `bioproject`/`gds`/`sra`) | `23` | **`13` `NOT_FOUND_404`** (across 10 papers) · **`7` `PUBLIC_VERIFIED`** · **`3` `UNFIELDED_MENTION_ONLY`** (`PRJNA1076161`, `PRJNA1161608`, `PRJNA544880`) | `PRJNA99999999` & `GSE99999999` → `0 hits` |
| **Crossref Notices** (`208/208`, 0 HTTP 429s) | `208` | **`205` `CLEAN`** · **`0` Retractions** · **`3` Published Corrections** (`1.44%`, all in Pure Omics 198) | — |

## 2. Verdict Distribution (`verdicts.json`)

| Pool | `CONFIRMED_PRIORITY_L1` | `QUALIFIED_L1_ALT_POSSIBLE` | `RETRACT_CLAIM_FP` (FP-12) | Total |
|---|---:|---:|---:|---:|
| **`PURE_OMICS_198`** | `0` | `10` (NCBI 404) | `188` (MTBLS 401) | **`198`** |
| **`CROSS_MODAL_10`** | `8` (Excel-backed, Omics=401) | `2` (`s41419-025-07438-x` BLAST + `s41467-025-55917-8` unverified Excel) | `0` | **`10`** |
| **All 208** | **`8`** | **`12`** | **`188`** | **`208`** |

> **Important Distinction**: The `8` `CONFIRMED_PRIORITY_L1` and `2` `QUALIFIED_L1_ALT_POSSIBLE` inside `CROSS_MODAL_10` are **NOT** confirmed by their Omics tag (all 10 carry `MTBLS HTTP 401` curation backlog = `FP-12`); they remain in `live_unique_l1_papers_master.csv` solely on the strength of their non-omics evidence (`Source Data Excel` / `BLAST`). Raw Excel OOXML re-verification for those 9 Excel papers belongs to the Excel-focused Red Team agents.

## 3. Six Critical Challenges & New Findings Beyond ADV-11

1. **100% Census Upgrades ADV-11's Sample**: ADV-11 probed only `32/188` `MTBLS` papers (`17.0%`). RT-20 probed **ALL `220/220` unique `MTBLS*` accessions** across all 198+10 papers: **`100.0%` remain `HTTP 401` private/curation backlog** (`0` resolved to HTTP 200 public; `0` fake/nonexistent HTTP 404/400).
2. **3 Published Corrections Missed by ADV-11**: Full `208/208` Crossref check (with polite retry clearing all `69` initial HTTP 429s) caught **3 Corrections** (`0` retractions) in `PURE_OMICS_198`:
   - `10.1038/s41598-024-83544-8` → Author Correction `10.1038/s41598-025-89175-x`
   - `10.1186/s12915-021-01118-w` → Publisher Correction `10.1186/s12915-021-01175-1`
   - `10.1073/pnas.2505752122` → Correction `10.1073/pnas.2536034123`
3. **Zero-Padding Typo Misreported as Missing Dataset**: In `CROSS_MODAL_10` paper `10.1038/s41467-025-57334-3`, the ledger brief labels `PXD54616` a malformed/missing accession. Zero-padding to **`PXD054616`** resolves to a **`PUBLIC_VERIFIED` dataset (`HTTP 200`) on BOTH PRIDE v2 AND ProteomeCentral** (*"Using proximity labeling by turboID (biotin ligase) fused with PAICS..."*). Correct that brief immediately.
4. **Zero Remaining Unpurged iProX Mirror FPs**: All `8` ADV-11 `PXD/IPX` FPs are confirmed removed (`206 − 8 = 198`, `0` overlap with master). The only other `PXD*` IDs (`PXD040377`, `PXD040380` in `10.1038/s41467-024-44772-8`) are already `PUBLIC_VERIFIED`.
5. **All 10 Pure Omics `GSE/PRJNA` Papers Still 404 (13 Unique Missing Accessions)**: All `10/10` papers genuinely have at least 1 author-generated accession returning `0` hits across NCBI `bioproject`, `gds`, and `sra` (even unfielded), including **4 separate `PRJNA` 404 accessions** in `10.1002/advs.202508541` (`PRJNA1124845`, `PRJNA1126087`, `PRJNA1126437`, `PRJNA1205343`). Note scanner quirk: NCBI `esearch` with `[ACCN]` misses `PRJNA` BioProjects (`PRJNA1076161`, `PRJNA1161608`, `PRJNA544880` only showed up unfielded).
6. **Clean Up the 10 Cross-Modal Omics Tags**: All `10` papers in `CROSS_MODAL_10` have Omics tags driven exclusively by `MTBLS HTTP 401` curation backlog (`FP-12`). Keep them in the master ledger solely under their non-omics modalities (`Source Data Excel` / `BLAST`) and strip/downgrade the Omics tag to Open-Science metadata.

## 4. Deliverables
- `verdicts.json` (208 paper-level structured verdicts)
- `summary.json` (machine-readable census & Crossref summary)
- `redteam_report.md` (this memo)
- Raw caches: `rt20_live_results.json`, `rt20_crossref_retry.json`, `rt20_input.json`
