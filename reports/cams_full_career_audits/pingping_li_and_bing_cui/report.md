# Full-Career Multi-Modal Integrity Audit: Pingping Li & Bing Cui (CAMS IMM)

- **Agent ID**: `CAMS-PL-1`
- **Audit Date (UTC)**: `2026-12-23`
- **Protocol**: Legal OA only, 0% FP standard, raw OOXML `<v>`/`<f>` and PMC JATS XML verification, strict Last/Corresponding vs Middle separation, explicit stratification of **Bing Cui WITH vs WITHOUT Zhuo-Wei Hu**.

## 1. Disambiguated Career Denominators & Official Notice Census

| Cohort | Articles | Years | Last/Sole | Corr-like | PMCID | XML Audited | OA Excel Papers (Files) | Retractions | EOC | Errata/Corrections |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Pingping Li** (CAMS IMM, disambiguated) | **68** | 2005–2026 | 11 | 16 | 39 | 33 | 8 (9) | **0** | 0 | **6** (`24893984`, `31471107`, `31814879`, `32565730`, `34407391`, `37996458`) |
| **Bing Cui** (CAMS IMM, total career) | **55** | 2008–2026 | 3 | 8 | 34 | 30 | 9 (12) | **1** (`19654875`) | 0 | **4** (`31471107`, `31931029`, `34407391`, `37996458`) |
| ↳ Bing Cui **WITH** Zhuo-Wei Hu | **34** | 2008–2024 | 3 | 5 | 19 | 17 | 4 (5) | **1** (`19654875`) | 0 | **3** (`31471107`, `31931029`, `34407391`) |
| ↳ Bing Cui **WITHOUT** Zhuo-Wei Hu | **21** | 2016–2026 | **0** | 3 | 15 | 13 | 5 (7) | **0** | 0 | **1** (`37996458`) |

- **Homonyms excluded** from Pingping Li: `30946966` (PKU Cancer Hospital), `32787764` & `33053441` (China National Center for Biotechnology Development).
- **Typo rescued** for Bing Cui: `18819492` (2008 Chinese review, spelled *"Institute of Meteria Medica"*, non-OA).
- **XML ICLAC v14 & Closed-Form CI Screen**: **0** ICLAC Table-1 cell-line hits and **0** closed-form `OR/HR/RR` outside-95%-CI errors across all 48 unique audited PMC XMLs.

---

## 2. Independently Verified Findings (Zero-FP Verified)

### A. Confirmed Priority L1 (Unretracted, Unaddressed) — 5 Papers

1. **`PMID 38693121`** (`10.1038/s41467-024-47959-1`, 2024 *Nat Commun*, prior `C90-L1-04`) — **Pingping Li SOLE Last/Corr (`16/16`)** | Bing Cui middle (`14/16`), **WITHOUT Zhuo-Wei Hu**
   - `41467_2024_47959_MOESM4_ESM.xlsx` (`workbook_total_formulas = 1`, `target_range_formulas = 0`):
     - `Fig3c` (`WT` vs `Gal3+/-`, 0–60 min) → `Fig4c` (`Con` vs `Clodronate`, 0–120 min): verbatim **72/72-cell** copy-paste with both group labels and time axes rewritten.
     - `Fig6o`: **900/900** exact cells duplicated verbatim (`R4:R23` Time 1–20 s == `R24:R43` Time 21–40 s).
2. **`PMID 38172124`** (`10.1038/s41467-023-44270-3`, 2024 *Nat Commun*, prior `C148`) — **Bing Cui Last & Co-Corr (`20/20`)**, **WITH Zhuo-Wei Hu (`17/20`)**
   - `41467_2023_44270_MOESM6_ESM.xlsx` (`workbook_total_formulas = 0`):
     - `Supplementary Fig. 5 graphs` (`Fig. 5b` plasma CXCL16 ELISA): `R20C2 = 94.567891` (`IgG1`) and `R22C3 = 34.567891` (`Anti-IL-17A`) — verified exact identical 6-dp keyboard-walk tail `.567891`.
     - `Fig. 5 graphs` (`Fig. 5c` SupB15 CCL-19, `rhIL-17A`): `R6C10 = 6.543216468` (literal `654321` walk).
3. **`PMID 37996458`** (`10.1038/s41467-023-43548-w`, 2023 *Nat Commun*, prior `C163-H01`) — **Bing Cui middle (`17/21`) & Pingping Li middle (`18/21`)** | Lead Corr/Last: **Fang Hua*** (`21/21`, CAMS IMM), **WITHOUT Zhuo-Wei Hu**
   - `41467_2023_43548_MOESM4_ESM.xlsx` (exact live `workbook_total_formulas = 2`, `target_range_formulas = 0`; correcting prior C163's `0`):
     - `Fig.5` (`Fig. 5n` tumor volumes): `Id1f/f-SerpinB2kd+Ccl4Kd` (`F:G`) == `Id1Lyz-KO-SerpinB2kd+Ccl4Kd` (`I:J`) across **13/14 cells** (`R31` col G==I `82.82531` + `R32:R37` 12/12 exact 7–9 sig-digit values).
     - Ascending 2-dp keyboard-walk endings vs 8% uniform null: `Fig.6S` **29/79 (36.7%, `p = 9.30e-13`)**, `Fig.5S` **11/37 (29.7%, `p = 1.03e-04`)**, `Fig. 7S` **19/85 (22.4%, `p = 3.47e-05`)**, Total **131/698 (18.77%, `p = 8.48e-20`)**.
     - **Notice check (`PMC12887014`, 2026-02-09 Author Correction)**: ONLY amended the **Fig. 5p** bioluminescence photo; **Fig. 5n** and **Fig. 6S/5S/7S** Excel defects remain **UNADDRESSED**.
4. **`PMID 33298911`** (`10.1038/s41467-020-20107-1`, 2020 *Nat Commun*, prior `C163-H02`) — **Bing Cui middle (`8/17`)**, **WITH Zhuo-Wei Hu* (`17/17`, Last & Corr)**
   - `41467_2020_20107_MOESM4_ESM.xlsx` (exact live `workbook_total_formulas = 29`, `target_range_formulas = 0`; correcting prior C163's `0`):
     - `Fig 1.data` WT Spleen (`col J`) == WT Lymph Nodes (`col Q`) across **6/7** 4-dp values (`R4, R6:R10`: `0.0906, 0.0211, 0.0944, 0.0865, 0.0496, 0.0965`).
     - **NEW additional smoking gun**: ALL **6/6** `MycEmCrelckTrib3F/+` pairs (`R5:R10`, `col L` vs `col S`) differ by exact tenth-gram offsets (`+0.7, +0.7, -0.1, +0.3, +0.9, +0.6`) preserving all 3–4 trailing decimal digits verbatim, plus within-column shifts (`WT R11:R13` `+0.10/+0.10/+0.08`; `MycEmCrelckTrib3F/+ R11` `+0.30`, `R12` `+0.10`).
5. **`PMID 38342927`** (`10.1038/s41467-024-45520-8`, 2024 *Nat Commun*, prior `C114-L1-05`) — **Pingping Li middle (`7/11`)** | Lead Corr/Last: **Xiaojun Xu*** (China Pharmaceutical University), **WITHOUT Zhuo-Wei Hu**
   - `41467_2024_45520_MOESM4_ESM.xlsx` (`workbook_total_formulas = 0`):
     - `Figure S7c` (`Hsp90α`) == `Figure S7d` (`Hsp90β`) verbatim across 6-dp qPCR readings; `Figure S1` HFFC HDL-c == `Figure S5` Vehicle HDL-c across 5/8 mice.

### B. Demoted to L2 — 1 Paper
- **`PMID 38514666`** (`10.1038/s41467-024-46829-0`, 2024 *Nat Commun*, prior `C90-L2-02`) — **Pingping Li SOLE Last/Corr (`18/18`)** | Bing Cui middle (`17/18`), **WITHOUT Zhuo-Wei Hu**. Entire `Figure 1j` tab overwritten verbatim by `Figure 1b` (`12/12` cells, retaining `'db/db'` label; `workbook_total_formulas = 0`).

### C. Already Retracted — 1 Paper
- **`PMID 19654875`** (`10.1371/journal.pone.0006520`, 2009 *PLoS One*) — **Bing Cui co-first (`2/15`)**, **WITH Zhuo-Wei Hu* (`15/15`)**.
  - **Retracted 2025-06-18** (`PLoS One 20(6):e0326513`, `PMID 40531849`, `PMC12176209`) citing overlapping panels in Fig. 1E and Fig. 2F and unresolved concerns after review of replacement/repeat images provided by *"co-first author BC"*.

---

## 3. Benign False-Positive Acquittals (3 New Automated Hits Rejected)
- **`PMID 31844113`** (`MOESM3`, `Fig.8 Data`): 3 flagged "midpoints" are legitimate `n=2` replicate pairs + pasted arithmetic **mean** column (**FP-4 acquitted**).
- **`PMID 32694521`** (`MOESM4`, `Fig.1 Data`): 20 flagged column overlaps are legitimate same-cohort re-plots across `Fig.1e` & `Fig.1f` (**FP-2 acquitted**).
- **`PMID 34907199`** (`MOESM4`, `Fig.S10`): 1 five-step trace overlap reflects discrete quantization (~`0.00078`/`0.00391` steps) (**FP-4 acquitted**).

---

## 4. Bottom-Line Attribution Summary
- **Pingping Li (CAMS IMM)**: Clear independent lab signal — **1 unretracted L1 (`38693121`) + 1 L2 (`38514666`)** as **SOLE Last/Corresponding author** (both 2024 *Nat Commun*, no Zhuo-Wei Hu).
- **Bing Cui (CAMS IMM)**: Strongly stratified by Zhuo-Wei Hu co-authorship:
  - **WITH Zhuo-Wei Hu (34 papers)**: **1 Retracted co-first (`19654875`)**, **1 Last/Co-Corr L1 (`38172124`)**, **1 Middle L1 (`33298911`)**.
  - **WITHOUT Zhuo-Wei Hu (21 papers, 0 Last/Sole)**: Appears only as **middle co-author** on 2 L1s (`37996458` Fang Hua*, `38693121` Pingping Li*) and 1 L2 (`38514666` Pingping Li*). **Zero** independent Last/Corr L1s without Zhuo-Wei Hu.
