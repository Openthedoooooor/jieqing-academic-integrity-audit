# Rank 107 — Hongjie Yao (`姚红杰`) Modality 1 Audit Report

**Scope**: Full-Career Disambiguation + Official Notices Audit + Legal OA Source Data Excel OOXML Forensics  
**Identifiers**: ORCID `0000-0003-2144-0147` | OpenAlex `A5051729484`  
**Affiliations**: First Affiliated Hospital of Guangzhou Medical University / Guangzhou National Laboratory; formerly GIBH CAS & NIH/NIDDK (Gary Felsenfeld lab)

---

## 1. Career Disambiguation & Exact Denominators

- **Total ledger rows**: `50` (**`48` primary papers** + `2` self-notice erratum/corrigendum rows), spanning **`2008–2027`**.
- **Era breakdown (primary, `n=48`)**:
  - `Guangzhou_China`: **`44`**
  - `NIH_US`: **`4`** (2008 *JBC* ×2, 2010 *Genes Dev* first-author w/ Felsenfeld, 2012 *BBA* review w/ Felsenfeld)
  - `US_China_collab`: **`0`**
- **Authorship role breakdown (primary, `n=48`)**:
  - `corresponding`: **`23`**
  - `last_non_corr`: **`11`**
  - `middle`: **`12`**
  - `first`: **`2`**
- **Seed & same-institute verification**:
  - `10.1038/s41392-026-02696-3` (*STTT* 2026, `PMID 42143069`, `PMC13179957`): **CONFIRMED** (last/corresponding author, `Guangzhou_China`, in master ledger).
  - `10.1038/s44318-024-00086-5` (*EMBO J* 2024, `PMID 38605224`, `PMC11099042`): **CONFIRMED** (last/corresponding author, `Guangzhou_China`, in master ledger).
  - `10.1038/s41467-025-68104-6` (*Nat Commun* 2026, `PMID 41501017`, `PMC12873431`, `cluster_C12_gzlab_yao`): **CONFIRMED NOT authored by Hongjie Yao** (`0` matching author entries in PubMed XML; same-institute paper only).

---

## 2. Official Notices Audit (`n=48` primary papers)

- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Distinct corrected primary papers**: **`3`** (`12` deduplicated notice rows in `official_notices.csv`):
  1. `10.1038/ncb3193` (2015, *Nat Cell Biol*, `middle`, `Guangzhou_China`) — Corrigendum `10.1038/ncb3235`
  2. `10.1016/j.stem.2016.12.002` (2017, *Cell Stem Cell*, `corresponding`, `Guangzhou_China`) — Erratum `10.1016/j.stem.2017.03.014`
  3. `10.1111/febs.14615` (2018, *FEBS J*, `middle`, `Guangzhou_China`) — Correction `10.1111/febs.70448`
- **Both seed papers (`10.1038/s41392-026-02696-3`, `10.1038/s44318-024-00086-5`)**: **0 official notices** (unretracted & unflagged).

---

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP Gate)

- **Springer Nature / EMBO / Nature Portfolio OA targets checked**: **`14`** (with PMCID).
- **MOESM Excel/ZIP files discovered on legal OA PMC pages**: **`48`** across `9` papers (`5` papers had no MOESM `.xlsx/.xls/.zip` in PMC).
- **Valid `.xlsx` files successfully downloaded & OOXML-scanned this run**: **`8`** across **`2`** papers (`40/48` remaining files hit transient **HTTP 502/503 Varnish** on `static-content.springer.com` during this run; cleanly skipped without bypass).

### Paper-Level Verdicts (Calibrated Forensic Language)

1. **`10.1038/s41392-026-02696-3`** (*STTT* 2026, `corresponding`, Seed 1) — **🔴 Priority Investigation (Reproduced Directly from Raw OOXML)**
   - File: `41392_2026_2696_MOESM2_ESM.xlsx` (`26` sheets, `workbook_total_formulas=0`, `creator="wang juehan"`, `lastModifiedBy="hannah wang"`).
   - Sheet `Supplementary Fig.11` (`sheet_formulas=0`): **`102/4,480`** numeric cells contain strict `>=6`-digit cyclic ascending/descending decimal sequences inside MST binding curves (e.g., `AE69=-0.145123456`, `AF69=-0.148765432`, `AH69=-0.152345678`, `AI69=-0.156789012`, `AK69=-0.182345678`, `AN69=-0.172345678`).
   - Droplet-area `0.001 um^2` coincidences in `Fig.4`/`Supplementary Fig.10` were rejected as benign quantization/rounding.
2. **`10.1038/s41467-024-49684-1`** (*Nat Commun* 2024, `corresponding`, **Net-New**) — **🟢 CLEAN (`7/9` valid `.xlsx` audited)**
   - All automated OOXML alerts (`MOESM4`, `MOESM5`, `MOESM6`, `MOESM8`, `MOESM11`, `MOESM13`) were inspected against raw headers and **rejected as benign FPs**:
     - `p_val` vs `p_val_adj` (`pvalue` vs `padj`) `< 1e-9` tolerance collapse on extreme Seurat/DESeq2 p-values.
     - `MOESM5` (`heter vs wt`) duplicate rows share identical Ensembl IDs mapped to canonical + read-through/`LOC` aliases (e.g., `ENSG00000158747`: `NBL1` & `MICOS10-NBL1`).
     - `MOESM5` (`homo vs wt`) `8/69,588` 6-digit sequential runs match uniform random expectation.
     - `MOESM13` (`Supplementary Fig. 8`, `E vs M`, `5` matches at `R39-R55`) reflects a stacked ChIP-qPCR sub-panel.
3. **`10.1038/s44318-024-00086-5`** (*EMBO J* 2024, `corresponding`, Seed 2) — **Prior Master-Ledger Anomaly (`15/15` MOESM files blocked by Springer CDN HTTP 502/503 this run)**
   - Confirmed in master ledger (`Dataset EV2`, `44318_2024_86_MOESM9_ESM.xlsx`: 4 housekeeping genes `Eef1a1`, `Hsp90ab1`, `Atp5b`, `Hsp90aa1` identical across 6 DESeq2 columns to 16 digits). Re-download pending CDN recovery.
4. **Remaining `6` papers with discovered MOESM Excel/ZIP files** (`s41467-026-70237-1`, `s41467-024-53822-0`, `s41467-023-42507-9`, `s13619-022-00131-w`, `s41467-019-08949-w`, `s41467-018-03781-0`): blocked by transient Springer CDN HTTP 502/503 Varnish; pending follow-up harvest once CDN clears.

---

## 4. Hygiene & Security Verification

- Checked all 5 deliverables (`summary.json`, `career_ledger.csv`, `official_notices.csv`, `excel_verdicts.json`, `report.md`) for absolute server-home path leaks and raw email addresses (`0` found in both checks).
- Deleted temporary bulky download directories (`downloads/`, `downloads_v2/`) from R2 before completion.
