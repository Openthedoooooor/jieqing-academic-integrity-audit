# Full-Career Multi-Modal Integrity Audit: Fang Hua (CAMS IMM)

- **Agent ID**: `CAMS-FH-1`
- **Audit Date (UTC)**: `2026-12-23`
- **Protocol**: Legal OA only, 0% FP standard, raw OOXML `<v>`/`<f>` and PMC JATS XML verification, strict homonym purging, explicit **WITH vs WITHOUT Zhuo-Wei Hu** stratification, zero personal contact details.

## 1. Disambiguated Career Denominators & Official Notice Census

| Cohort | Articles | Years | Last | First/Co-First | Middle | Corr-like | XML Audited | OA Excel | Retractions | EOC | Errata/Corrections |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Fang Hua** (CAMS IMM, total) | **69** | 2008–2026 | 8 | 12 | 49 | 7 | 22 | 5 | **1** | 0 | **5** |
| ↳ **WITH** Zhuo-Wei Hu | **56** | 2008–2024 | 2 | 10 | 44 | 4 | — | — | **1** (`19654875`) | 0 | **4** (`26799652`, `31471107`, `31931029`, `34407391`) |
| ↳ **WITHOUT** Zhuo-Wei Hu | **13** | 2013–2026 | 6 | 2 | 5 | 3 | — | — | **0** | 0 | **1** (`37996458`) |

- **Homonyms purged**: **65** total (61 initial + 4 post-audit confirmed homonyms: `23532670` & `23912783` PUMC Basic Med / Wei He Vδ1 T-cell group, `27543908` & `28643854` PUMCH Rheumatology).
- **Retracted paper rescued**: `PMID 19654875` (`PLoS One` 2009, retracted 2025-06-18) was restored into the true career denominator after initially being classified as a notice record.
- **ORCID-verified non-CAMS collaboration**: `PMID 33627378` (`Cancer Discov` 2021, Univ. of Michigan) confirmed identical researcher via ORCID `0000-0001-6214-1384`.
- **Official Notices Note**: PubMed `PublicationType` + `CommentsCorrectionsList` covered 100% (69/69) of the corpus; Crossref API returned `HTTP 429` on 26/72 requests due to shared IP throttling.
- **PMC JATS XML Forensics (22 XMLs, 149 unique candidate nucleotide strings extracted)**: **1 verified ICLAC v14 Table-1 hit** (`NCI-H157` / `CVCL_0463` in `PMC7374170`, `PMID 32694521`, L2 cell-line authenticity; 2 raw gene-symbol FPs rejected: `CCL3`, `KAT5`) and **0** closed-form `OR/HR/RR` outside-95%-CI violations.

---

## 2. Independently Verified Findings (Zero-FP Verified)

### A. Confirmed Priority L1 (Unretracted, Unaddressed) — 2 Papers

1. **`PMID 37996458`** (`10.1038/s41467-023-43548-w`, 2023 *Nat Commun*) — **Fang Hua* Last/Co-Corr (`21/21`), WITHOUT Zhuo-Wei Hu**
   - `41467_2023_43548_MOESM4_ESM.xlsx` (`workbook_total_formulas = 2`, `shared_formulas = 2`, `target_range_formulas = 0`):
     - **`Fig.5` (`Fig. 5n` tumor volumes)**: `Id1f/f-SerpinB2kd+Ccl4Kd` (`F:G`) == `Id1Lyz-KO-SerpinB2kd+Ccl4Kd` (`I:J`) across **13/14 cloned cells** (`R31 G==I = 82.82531` + `R32:R37` 12/12 exact 7–9 sig-digit floats).
     - **Ascending 2-dp keyboard-walk endings vs 8% uniform null**: Workbook total **131/698 (18.77%, `p = 8.477e-20`)**; `Fig.6S` **29/79 (36.71%, `p = 9.298e-13`)**, `Fig.5S` **11/37 (29.73%, `p = 1.030e-04`)**, `Fig. 7S` **19/85 (22.35%, `p = 3.471e-05`)**.
     - **Half-Patched Erratum (`PMC12887014`, `PMID 41663431`, 2026-02-09)**: Verbatim `<body>` amends **ONLY** the `Fig. 5p` bioluminescence photo and its statistical analysis. **`Fig. 5n` and `Fig. 5S/6S/7S` Excel defects remain 100% UNADDRESSED.**

2. **`PMID 33298911`** (`10.1038/s41467-020-20107-1`, 2020 *Nat Commun*) — **Fang Hua middle, WITH Zhuo-Wei Hu* (`17/17`, Last/Corr)**
   - `41467_2020_20107_MOESM4_ESM.xlsx` (`workbook_total_formulas = 29`, `shared_formulas = 5`, `target_range_formulas = 0` on both `Fig 1` and `Fig 8` blocks):
     - **`Fig 1.data` (previously documented)**: WT Spleen (`J`) == WT Lymph Nodes (`Q`) across **6/7** 4-dp values + **6/6** `MycEmCrelckTrib3F/+` (`L` vs `S`) tenth-gram offsets preserving 3–4 trailing digits.
     - **NEW — `Fig 7 and 8.data` (`Fig. 8 Tumor weight (g)`, ALL `NO_F`)**: Systematic cross-PDX cloning & exact `±0.1 / ±0.2 / ±0.3 g` decimal-preserving edits across **3 independent PDX cohorts** (`DLBCLT64` `AD:AG` → `FLT151` `BF:BI`, and `FLT174` `AT,AV,AW` → `TCLT3` `BN,BP,BQ`) spanning all 4 treatment arms (`PCON`, `PCM4`, `DOX`, `DOX+PCM4`). Example exact shifts: `PCON 0.4061 → 0.3061 (-0.1)`, `0.5464 → 0.3464 (-0.2)`, `0.8552 → 0.5552 (-0.3)`; `DOX+PCM4 0.1798 → 0.2798 (+0.1)`, `0.0942 → 0.2942 (+0.2)`, `0.0881 → 0.2881 (+0.2)`.
     - **NEW — Ascending 2-dp keyboard-walk endings**: `Fig 7 and 8.data` **92/660 (13.94%, `p = 1.779e-07`)**; workbook total **106/879 (12.06%, `p = 1.952e-05`)**.

### B. Already Retracted — 1 Paper
- **`PMID 19654875`** (`10.1371/journal.pone.0006520`, 2009 *PLoS One*) — **Fang Hua middle (`7/15`), WITH Zhuo-Wei Hu* (`15/15`, Last/Corr)**. Retracted **2025-06-18** (`PLoS One 20(6):e0326513`, `PMID 40531849`, `PMC12176209`) citing overlapping panels in `Fig. 1E` and `Fig. 2F`.

---

## 3. Benign False-Positive Acquittals (3/5 OA Excel Workbooks Acquitted)

| PMID | Journal (Year) | FH Role | ZWH? | Raw Findings & Acquittal Reason |
|---|---|---|---|---|
| `31844113` | *Nat Commun* (2019) | Middle | Yes | **FP-4 acquitted**: Symmetric `±0.1/±0.2/±0.6` offsets in `Fig.6 Data` & `Fig.3 Data` are pasted `Mean`, `Mean+SD`, `Mean−SD` summary columns (`asc2dp = 16/292, p = 0.9612`). |
| `32694521` | *Nat Commun* (2020) | Middle | Yes | **Excel FP-2 acquitted** (`Fig.1/S1` shared LUAD cohort; `Fig.8/S6/S9` `log10` 2-fold dilution grid; `asc2dp = 80/961, p = 0.372`). **L2 XML note**: uses ICLAC v14 Table-1 misidentified line `NCI-H157` (`CVCL_0463`, `PMC7374170`). |
| **`42436164`** | ***Nat Commun* (2026)** | **SOLE Last/Corr (`11/11`)** | **No** | **FP-4 acquitted**: Single overlap (`Fig.2!I` vs `L`: `99.1111, 100.4444, 100.8889, 101.3333`) = two `Trib3f/f` mice sharing a `22.5 g` baseline weight (`0.1 g` balance steps = `4/9%`). `asc2dp = 31/309 (p = 0.1149)`. **No fabrication signal.** |

---

## 4. Bottom-Line Attribution Summary
- **WITHOUT Zhuo-Wei Hu (13 papers, 2013–2026)**: **1 unretracted L1** as Last/Co-Corr (`37996458`, *Nat Commun* 2023, half-patched 2026-02 erratum leaving Excel defects unaddressed) and **1 clean 2026 *Nat Commun*** as SOLE Last/Corr (`42436164`, FP-4 acquitted). **0** retractions.
- **WITH Zhuo-Wei Hu (56 papers, 2008–2024)**: **1 retracted middle-author paper** (`19654875`), **1 unretracted middle-author L1** (`33298911`, now expanded with **NEW `Fig. 8` cross-PDX cloning & decimal-preserving shifts + `p = 1.78e-07` keyboard walk**), and **4 corrections/errata** (`26799652`, `31471107`, `31931029`, `34407391`).
