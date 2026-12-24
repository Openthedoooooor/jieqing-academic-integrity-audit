# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Kun Huang (黄昆)

**Rank**: 71 | **ORCID**: `0000-0002-0808-2325` | **OpenAlex**: `A5000945121`  
**Affiliation**: School of Pharmacy, Tongji Medical College, Huazhong University of Science and Technology (华中科技大学同济医学院药学院)  
**Deliverables**: `career_ledger.csv` | `official_notices.csv` | `excel_verdicts.json` | `summary.json`

---

## 1. Strict Zero-Homonym Disambiguation & Shared-Lab Stratification

- **Sources**: ORCID Public API (`95` works / `94` DOIs), EuropePMC `AUTHORID:"0000-0002-0808-2325"` (`98` works), PubMed E-utilities (`771` unique candidate XML records parsed across targeted HUST/Pharmacy/Ling Zheng/name queries), Crossref (`125/145` DOIs checked OK). *(Note: OpenAlex API returned HTTP 429 shared-IP daily quota limit on R2; author identity anchored strictly on ORCID + PubMed XML + EuropePMC + Crossref.)*
- **Homonyms & non-papers purged**: **`626`**
  - `no_exact_kun_huang`: **`443`** (including massive **Kai Huang / 黄恺**, Union Hospital HUST cardiology pollution, plus Kexin/Kang/Ke Huang)
  - `unverified_affiliation`: **`126`**
  - `homonym_other_inst`: **`42`** (including Indiana Univ / OSU computational pathology homonyms, non-HUST institutions)
  - `notice_record`: **`15`** (standalone Erratum/Correction notices excluded from main corpus denominator and tracked separately)
- **True disambiguated career corpus**: **`146` papers** (`2007-2027`, **`3/3` seed L1s present**, **`85/85` valid PMIDs** cross-checked from R18 Ling Zheng's ledger)
  - **Shared with Ling Zheng (`郑凌`)**: **`87 / 146` (`59.6%`)** — includes **all `3/3` known seeds**
  - **Independent of Ling Zheng**: **`59 / 146` (`40.4%`)**
  - **Author role breakdown**:
    - `last_corresponding`: **`18`**
    - `last_author`: **`44`**
    - `co_corresponding`: **`31`**
    - `middle`: **`53`**
  - **OA full-text candidates (`PMCID`)**: **`59`**

---

## 2. Official Notice Census (PubMed + Crossref)

| Status | Count | Details | Shared w/ Ling Zheng |
|---|---:|---|---|
| **Retraction** | **0** | None detected | — |
| **Removal** | **0** | None detected | — |
| **Expression of Concern** | **0** | None detected | — |
| **Author Correction / Erratum** | **4** | (1) *Diabetes* 2007 `10.2337/db06-0789` (`ErratumIn`, *Diabetes* 56(5):1486)<br>(2) *Nat Commun* 2018 `10.1038/s41467-018-06136-x` (`ErratumIn`, *Nat Commun* 2025 Apr 11;16(1):3455, `10.1038/s41467-025-58613-9`)<br>(3) *Mol Immunol* 2019 `10.1016/j.molimm.2019.02.004` (`ErratumIn`, *Mol Immunol* 2021 Sep;137:41, `10.1016/j.molimm.2021.03.013`)<br>(4) *MedComm* 2025 `10.1002/mco2.70064` (`ErratumIn`, *MedComm* 2025 Dec 9;6(12):e70552, `10.1002/mco2.70552`) | (1) **Yes**<br>(2) **No**<br>(3) **No**<br>(4) **No** |

*(Notable: 3 of 4 official Errata/Author Corrections are on papers **independent of Ling Zheng**, including a 2025 Author Correction on a 2018 Nature Communications paper.)*

---

## 3. Legal OA Source Data Excel OOXML Audit (`5` *Nat Commun* workbooks, `0` `.xls`)

### A. **NEW** Unretracted L1 Hit — **Independent of Ling Zheng**

- **`10.1038/s41467-025-60123-7`** (*Nat Commun* 2025, `PMC12130335`, `PMID: 40456736`, **`41467_2025_60123_MOESM4_ESM.xlsx`**, `21` sheets, `wb_f=0`, `comments=0`, `core.xml lastModifiedBy='kzy'`)
  - **Shared with Ling Zheng?**: **NO** (independent of Ling Zheng)
  - **Kun Huang Role & Fair Attribution**: **Middle author (`17/29`)**, explicitly affiliated `School of Pharmacy, Tongji Medical College, Huazhong University of Science and Technology, Wuhan, China`. First author is Zhenyu Kang (consistent with `lastModifiedBy='kzy'`); corresponding/senior authors are Desheng Hu (Union Hospital, Tongji Medical College, HUST) and Andreas J R Habenicht (LMU Munich).
  - **Official status**: Unretracted, no erratum/correction on PubMed or Crossref.
  - **Three distinct raw-OOXML forensic findings (hardcoded floats, `0` formulas)**:
    1. **Cross-protein exact float duplication + exact `-0.200000` offset** — `FIG6!R67` (**`JNK`**) vs `SFIG9!R25` (**`ERK`**): **8/24** data cells (`D, E, F, G, H, I, L, N`) are bit-for-bit identical 16-digit IEEE floats (`0.9896584`, `1.165567`, `1.056787`, `1.036261`, `1.064476`, `1.069137`, `1.112817`, `1.106346`). Column `M` (`WT-Infarct area D:Y2`) differs by **exact `-0.200000`** (`1.274652` vs `1.074652`).
    2. **Systematic single-digit editing across different treatments/constructs** — `FIG2!R54` (`fig 2 e`, `infact size`, `NC-sh` & `MAVS-sh-IR`) vs `SFIG11!R32` (`sfig 11 d`, `infact size`, `WT-IR` & `wt+sp600125`): **8/8** consecutive 6-decimal floats preserve trailing 4 digits with exact 1st/2nd-decimal shifts: `A:Y2` (`0.164228` vs `0.064228`, `-0.10`), `A:Y3` (`0.064601` vs `0.044601`, `-0.02`), `A:Y4` (`0.126652` vs `0.106652`, `-0.02`), `A:Y5` (`0.114383` vs `0.124383`, `+0.01`), `A:Y6` (`0.092547` vs `0.052547`, `-0.04`), `A:Y7` (`0.067654` vs `0.067654`, `0.00`), `B:Y1` (`0.02368` vs `0.03368`, `+0.01`), `B:Y2` (`0.040045` vs `0.060045`, `+0.02`).
    3. **Cross-condition duplication (genetic KO vs drug inhibitor) + offsets** — `FIG1!R146` (`fig 1 n`, `TUNEL`, `WT-IR` & `MAVS-KO`) vs `FIG8!R130` (`fig8 h`, `TUNEL+ CELLS %`, `WT-IR` & `WT+AS601245-IR`): exact 6-decimal copies (`MAVS-KO B:Y1=0.005721` == `WT+AS601245-IR B:Y2=0.005721`; `MAVS-KO B:Y2=0.005656` == `WT+AS601245-IR B:Y3=0.005656`) plus trailing-digit-preserved offsets in `WT-IR` (`0.026316` vs `0.010316`; `0.022831` vs `0.012831`; `0.01849` vs `0.01649`).
  - **0% FP benign exclusions**: `FIG6` `R135/R153` vs `R185` (Seahorse OCR `non-mitochondrial respiration` derived from final `t=73.5698 min` timepoint) and `Creatine kinase isoenzym` quantized clinical values (`91.9614`, `58.5209`, `41.8006`, step `~8.3601`) were excluded as benign.

### B. Shared with Ling Zheng (`郑凌`) — `4` Downloaded Workbooks + `2` Non-Downloaded Seeds

| DOI | Journal (Year) | Shared LZ | `wb_f` | Verdict |
|---|---|---|---|---|
| `10.1038/s41467-023-40036-z` | *Nat Commun* (2023) | Yes | `37` | **SEED L1** (`Fig. 5f` `Cas9+Cis` == `KIM1 KO+Cis`, `6/6` exact 16-digit floats) |
| `10.1038/s41467-023-39713-w` | *Nat Commun* (2023) | Yes | `338` | **Prior Confirmed L1** (`Fig. 5` `C/EBPa` == `Cidec`; `Fig. 8` vs `Fig. S14` `90/90` cells) |
| `10.1038/s41467-022-31476-0` | *Nat Commun* (2022) | Yes | `31` | **CLEAN** (same-cohort/genotype reuse) |
| `10.1038/s41467-024-53086-8` | *Nat Commun* (2024) | Yes | `4970` | **CLEAN** (same-condition `E46K` & Raman shift axes) |
| `10.1002/advs.202416401` | *Adv Sci* (2025) | Yes | — | Seed L1 (Wiley Source Data; not mirrored on PMC OA) |
| `10.1038/s41419-026-08944-2` | *Cell Death Dis* (2026) | Yes | — | Seed L1 (primer/shRNA BLAST modality; `0` OA Excel files) |

---

*Prepared under strict 0% FP and fair-attribution standards: raw OOXML anomalies document reproducible quantitative discrepancies warranting primary lab-notebook/instrument-file inspection and author response. Zero emails, zero server paths, zero PDFs.*
