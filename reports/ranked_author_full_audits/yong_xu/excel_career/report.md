# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Yong Xu (徐涌)

- **Subject**: Yong Xu (徐涌), Nanjing Medical University (Dept. of Pathophysiology, 2008–2025) / Liaocheng University (2018–2026) / China Pharmaceutical University & State Key Laboratory of Natural Medicine (2015–2026); earlier training at Boston University (2003–2011)
- **Identifiers**: ORCID `0000-0003-1470-9371`; OpenAlex `A5005324730`
- **Scope**: Full-career disambiguation + official notice census (PubMed + Crossref) + legal OA Source Data Excel raw OOXML / `.xls` forensics
- **Seed Count (from ranking CSV)**: **4** confirmed L1 (`3` Primer/shRNA BLAST + `1` Image Forensics; **0** Excel seeds) — DOIs: `10.1002/advs.202101957`, `10.1016/j.redox.2021.102079`, `10.3389/fcell.2020.00340`, `10.3389/fcell.2021.705302`

---

## 1. Full-Career Disambiguation (Zero-Homonym Protocol)

| Metric | Count | Notes |
|---|---|---|
| Raw candidates (`A5005324730`) | **210** | Split candidate OpenAlex IDs checked and excluded via conflicting ORCIDs (`A5010154803`, `A5003235062`, `A5109035016`, `A5133467647`) |
| Homonyms / stubs purged | **3** | `10.1016/j.ijom.2025.04.254` (*Int J Oral Maxillofac Surg* 2025, periodontal OMSCs) + 2 blank-DOI/PMID stubs (2013, 2016) |
| Baylor / UT Southwestern neuro homonym hits | **0** | Zero contamination inside `A5005324730` |
| **True career corpus (total records)** | **207** | **2003–2026** |
| Primary / review articles | **198** | Excludes 9 standalone published notice records |
| Standalone notice records | **9** | Published errata/corrigenda/corrections |

**Author Role Breakdown (Primary/Review, `n = 198`):**
- `last_and_corr`: **81**
- `middle`: **47**
- `last_only`: **36**
- `co_corr_nonlast`: **22**
- `first`: **11**
- `first_and_corr`: **1**

---

## 2. Official Notice Census (PubMed + Crossref)

- **Coverage**: **202 / 202** PMIDs checked via PubMed (`100%` after retrying batch 150–202); **199 / 208** DOIs checked via Crossref (9 transient API errors).
- **Retractions**: **0 / 198**
- **Expressions of Concern (EOC)**: **0 / 198**
- **Corrected Primary Papers**: **12 / 198** (70 raw PubMed/Crossref linkage rows):
  1. `10.1002/advs.202101957` (*Adv Sci*, 2021; **seed L1**) → Erratum `10.1002/advs.202201652` (May 2022)
  2. `10.1371/journal.pone.0083895` (*PLoS ONE*, 2014) → Correction `10.1371/journal.pone.0350157` (May 2026)
  3. `10.1038/s44321-026-00444-2` (*EMBO Mol Med*, 2026) → Publisher Correction `10.1038/s44321-026-00505-6` (Sep 2026)
  4. `10.1093/jleuko/qiac012` (*J Leukoc Biol*, 2023) → Erratum `10.1093/jleuko/qiad013` (Mar 2023)
  5. `10.1096/fj.202200597r` (*FASEB J*, 2022) → Erratum `10.1096/fsb2.22860` (Mar 2023)
  6. `10.3389/fcell.2020.00484` (*Front Cell Dev Biol*, 2020) → **2** Corrigenda (`650002`, `657122`, Jan–Feb 2021)
  7. `10.3389/fcell.2020.00569` (*Front Cell Dev Biol*, 2020) → Corrigendum `10.3389/fcell.2021.650029` (Jan 2021)
  8. `10.3389/fcell.2020.00794` (*Front Cell Dev Biol*, 2020) → Corrigendum `10.3389/fcell.2021.657085` (Feb 2021)
  9. `10.3389/fcell.2020.00839` (*Front Cell Dev Biol*, 2020) → Corrigendum `10.3389/fcell.2021.711764` (Jun 2021)
  10. `10.3389/fcell.2021.664375` (*Front Cell Dev Biol*, 2021) → Corrigendum `10.3389/fcell.2021.729416` (Jul 2021)
  11. `10.1016/j.bbrc.2016.10.071` (*BBRC*, 2017) → Corrigendum `10.1016/j.bbrc.2020.04.016` (Sep 2020)
  12. `10.1038/srep28432` (*Sci Rep*, 2016) → Corrigendum `10.1038/srep30513` (Jul 2016)

*(See [official_notices.csv](official_notices.csv) for all 70 raw linkage rows.)*

---

## 3. Legal OA Source Data Excel Forensics (3 Papers, 77 Workbooks Parsed)

Across 107 OA candidate papers, 15 Nature/Springer/BMC papers were verified directly to carry **no** Excel Source Data (PDF/DOC/DOCX/TIF only; most of Yong Xu's career corpus predates 2022 Nature Portfolio Source Data Excel mandates). All 3 *EMBO Molecular Medicine* papers bundle Source Data inside `.zip`/`.rar` archives; we extracted and parsed **77** `.xlsx`/`.xls` workbooks:

| DOI | Year | Journal | Role (Co-Corresponding) | WBs | `<f>` | Verdict | Key Raw OOXML Evidence |
|---|---|---|---|---:|---:|---|---|
| **`10.15252/emmm.202216592`** | 2023 | *EMBO Mol Med* | **LAST + CO-CORR** (`Zilong Li; Zhiwen Fan; Yong Xu`) | **61** | 6,293 | **CONFIRMED_L1_NEW_RAW_OOXML** | **Cross-model cloning + exact `+0.50` Ct shift** between `MOESM4_ESM.zip::Figure 1/Fig.1B.xlsx` and `Figure 1/Fig.1F.xlsx` (`Brg1 mRNA`, see verbatim table below). |
| `10.1038/s44321-025-00305-4` | 2025 | *EMBO Mol Med* | `middle` | 7 | 632 | **CLEAN_CONTROL_PARTIAL_RAR** | 0 non-housekeeping 5-cell float duplicates, 0 random functions across the 2 complete `.rar` archives (`MOESM6`, `MOESM8`). Remaining 6 blot+data `.rar` archives exceeded 40 MB download cap. |
| `10.1038/s44321-026-00444-2` | 2026 | *EMBO Mol Med* | **CO-CORR (non-last)** | 9 | 3,878 | **CLEAN_CONTROL_PARTIAL_RAR** | 0 fabrication anomalies across `MOESM6` & `MOESM10`. Cross-workbook match `Figure 4N.xlsx` (`Figure 7A-7D`, `Healthy 1–3 / HF 1–4`) == `Figure 8A 8C 8D.xlsx` (`Sheet1`, `Normal 1–3 / HF 1–4`) is the same `Human heart tissue IRF7` qPCR dataset (benign copy). Paper has Sep 2026 Correction `10.1038/s44321-026-00505-6`. |

### Verbatim Raw XML Evidence — NEW L1 Discovery: `10.15252/emmm.202216592`

*Title*: *Targetable Brg1‐CXCL14 axis contributes to alcoholic liver injury by driving neutrophil trafficking* (*EMBO Mol Med*, 2023; **Yong Xu last & co-corresponding author**, **NOT** in the 4 prior seed DOIs).

**A. Byte-for-byte control sample cloning (`Fig.1B.xlsx` vs `Fig.1F.xlsx`, `Brg1 mRNA`)**

| `Fig.1B.xlsx` (Labeled `saline`) | `Fig.1F.xlsx` (Labeled `pair-fed`) | Target Ct (`B`) | 18S Ct (`C`) | Difference |
|---|---|---|---|---|
| `saline 1` (`R3:R4`) | `pair-fed 1` (`R3:R4`) | `[25.44, 25.64]` | `[6.06, 6.06]` | **EXACT (0.00)** |
| `saline 2` (`R5:R6`) | `pair-fed 2` (`R5:R6`) | `[25.01, 24.85]` | `[5.44, 5.24]` | **EXACT (0.00)** |
| `saline 3` (`R7:R8`) | `pair-fed 3` (`R7:R8`) | `[25.07, 25.03]` | `[5.49, 5.47]` | **EXACT (0.00)** |
| `saline 5` (`R11:R12`) | `pair-fed 4` (`R9:R10`) | `[25.18, 25.19]` | `[5.26, 5.25]` | **EXACT (0.00)** |

**B. Exact `+0.50` Ct constant-offset shift on target Ct with IDENTICAL 18S Ct (`Fig.1B.xlsx` vs `Fig.1F.xlsx`)**

| `Fig.1B.xlsx` (Labeled `ethanol`) | `Fig.1F.xlsx` (Labeled `NIAAA`) | `Fig.1B` Target Ct | `Fig.1F` Target Ct | Δ Target Ct | 18S Ct (`C`, both files) |
|---|---|---|---|---|---|
| `ethanol 1` (`R13:R14`) | `NIAAA 1` (`R13:R14`) | `[23.86, 23.89]` | `[24.36, 24.39]` | **`+0.50 / +0.50`** | `[5.37, 5.54]` **IDENTICAL** |
| `ethanol 2` (`R15:R16`) | `NIAAA 2` (`R15:R16`) | `[24.09, 23.97]` | `[24.59, 24.47]` | **`+0.50 / +0.50`** | `[5.65, 5.47]` **IDENTICAL** |
| `ethanol 3` (`R17:R18`) | `NIAAA 3` (`R17:R18`) | `[24.56, 24.54]` | `[25.06, 25.04]` | **`+0.50 / +0.50`** | `[6.01, 6.04]` **IDENTICAL** |
| `ethanol 6` (`R21:R22`) | `NIAAA 5` (`R21:R22`) | `[24.08, 24.01]` | `[24.58, 24.51]` | **`+0.50 / +0.50`** | `[5.52, 5.50]` **IDENTICAL** |

*Benign bookkeeping note (NOT L1)*: `MOESM8_ESM.zip::Figure 5/Fig.5F.xlsx` repeats rows `R47:R68` at `R70:R91`, both labeled `Tnfa` (`AAV-GFP 1–5 / AAV-CXCL14 1–5`).

---

## 4. Summary & Fair Attribution

- **New Raw-OOXML Excel L1 Discovered**: **1** (`10.15252/emmm.202216592`, *EMBO Mol Med* 2023, Yong Xu **last & co-corresponding author**, sharing corresponding authorship with Zilong Li and Zhiwen Fan) — expanding Yong Xu's confirmed L1 count beyond his 4 prior non-Excel seeds to **5**.
- **Clean Controls**: **2/2** partial-`.rar` *EMBO Mol Med* cohorts (`s44321-025-00305-4` `7/7` `.xlsx` clean; `s44321-026-00444-2` `9/9` `.xlsx` clean).
- **Official Notices**: **0** retractions, **0** expressions of concern, **12** corrected primary papers (including seed L1 `10.1002/advs.202101957` and 2026 notices `10.1371/journal.pone.0350157` & `10.1038/s44321-026-00505-6`).
- **Artifacts**: [career_ledger.csv](career_ledger.csv), [official_notices.csv](official_notices.csv), [excel_verdicts.json](excel_verdicts.json), [summary.json](summary.json).
