**[简体中文](../../具体案例/康乐_中国科学院动物研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Le Kang (Institute of Zoology, CAS / Hebei University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0003-4262-2329` · **OpenAlex:** `A5049091907` · **Primary Affiliations:** State Key Laboratory of Integrated Management of Pest Insects and Rodents, Institute of Zoology, Chinese Academy of Sciences (IOZ CAS) / Hebei University / Beijing Institutes of Life Science, CAS · **Disambiguated Primary Corpus:** `457` papers (`273` homonyms & duplicate sub-DOIs purged; `305` corresponding-last / co-corresponding roles) · **Last Updated:** 2026-12-24

> **At a Glance:** After strictly purging `273` homonyms, mismatched affiliations, and duplicate *eLife* `.saN` sub-DOIs, Le Kang's disambiguated career bibliography (`n = 457` unique papers) records **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`4` genuine errata/corrections** (`0.9%`). Across three legally open-access forensic modalities, confirmed anomalies concentrate **exclusively in the OOXML Source Data Excel numeric layer**, while oligo sequences, cell lines, statistical math, and legally harvested images are **100.0% clean**. Of **`17` unique papers with legally accessible Source Data Excel workbooks**, **`5/17` (`29.4%`)** exhibit confirmed formula-free numeric anomalies (**`5/14 = 35.7%`** among corresponding/co-corresponding papers; **`3/3 = 100.0%`** clean among first/middle roles)—comprising verbatim re-verification of **`3` seed papers** (*Nature* 2025, *Nature Communications* 2024, *eLife* 2022 `elife.74554`) plus **`2` major net-new discoveries**: (1) the flagship ***Nature* 2020 4VA aggregation pheromone paper** (`10.1038/s41586-020-2610-4`, `corresponding_last`, `Figure 1h`: **8 consecutive paired rows, `16/16` cells**, `E5:F12` byte-for-byte identical in exact order to `E25:F32`, exact `+20`-row offset, `0.01 s` precision, $P < 10^{-30}$); and (2) ***eLife* 2022** (`10.7554/elife.74581`, `co_corresponding`, double formula-free anomaly, $P < 10^{-40}$: `13/13` consecutive 6-dp values identical between `FIG 1D S♂` and `FIG 1E G♂`, plus `10/10` consecutive 6-dp values duplicated inside `5–6 days`). Meanwhile, **`11/17` (`64.7%`)** Source Data papers are **audited clean** (explicitly excluding benign `edgeR::glmQLFTest` shared `logCPM` columns in *Nature Ecology & Evolution* 2023), alongside `1` qualified secondary benchmark-overlap item (*BMC Genomics* 2021). Across **`132` identity-verified PMC JATS XMLs** (`108` full-body, `181` oligos), **insect-safe oligo screening yields `0` anomalies (`100%` clean)**, **`0/132` misidentified mammalian cell lines** (whitelisting `S2`/`Sf9`/`C6/36`/`Aag2`/`SL2`), and **`0/132` closed-form math/statcheck errors**. Across **`118` legally harvested OA image papers** (`108` with `2,768` atomic panels; `32/32` plates visually inspected), **`0/108` (`100.0%` clean)** show confirmed image duplication (byte-identical Expanded View JPEGs in *The EMBO Journal* 2025 `PMC12084303` were verified via MD5 & XML as a benign PMC repository packaging artifact, NOT author reuse).

![Le Kang Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation & Official Notice Census

To prevent cross-discipline homonym contamination, disambiguation anchored **ORCID `0000-0003-4262-2329`** and **OpenAlex `A5049091907`**, cross-checked against Crossref, PubMed, and EuropePMC across two strict filtering stages to purge non-IOZ medical/cardiology/materials homonyms and duplicate sub-DOIs.

### A. Disambiguation Funnel & Authorship Breakdown

| Metric | Count | Verification Basis |
|---|---:|---|
| Purged homonyms & duplicate sub-DOIs | `273` | `218` initial + `48` medical/materials homonyms + `7` duplicate *eLife* `.saN` sub-DOIs |
| **Retained unique career corpus** | **`457`** | All `3/3` seed papers retained; `156` with PMCID, `191` OA-flagged |
| — `corresponding_last` | **`269`** | `58.9%` of retained corpus |
| — `co_corresponding` | **`36`** | `7.9%` of retained corpus (**`305` senior/corresponding roles = `66.7%`**) |
| — `first` | **`28`** | `6.1%` of retained corpus |
| — `middle` | **`119`** | `26.0%` of retained corpus |
| — `unknown` | **`5`** | `1.1%` of retained corpus |

### B. Official Notice Census (Crossref + PubMed + EuropePMC)

Complete online notice polling across all `457` retained papers records **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`4` genuine errata/corrections** (`0.9%`):

| Year | Journal | Primary DOI | Role | Notice Type | Notice DOI / Citation |
|---|---|---|---|---|---|
| 2021 | *Protein & Cell* | `10.1007/s13238-021-00822-1` | `middle` | Correction | `10.1007/s13238-021-00854-7` |
| 2019 | *Protein & Cell* | `10.1007/s13238-019-0648-6` | `corresponding_last` | Correction | `10.1007/s13238-019-00688-4` |
| 2012 | *J Econ Entomol* | `10.1603/ec11289` | `corresponding_last` | Erratum | Aug 2012 issue (`105(4):v`) |
| 2010 | *Protein & Cell* | `10.1007/s13238-010-0143-6` | `corresponding_last` | Erratum | `10.1007/s13238-011-1031-4` |

> **False-positive exclusion:** `5` *PLOS* Crossref `NEW_VERSION` records are standard metadata version updates (not errata/corrections), and `4` cardiology/oncology homonym notices were cleanly purged.

---

## 2. Modality I: OA Source Data Excel Forensics (`5/17` Flagged; `2` Net-New; `11/17` Clean)

Probing `242` OA/PMCID candidate papers yielded **`17` unique papers with legally accessible Source Data Excel workbooks**, parsed directly at the raw `xl/worksheets/*.xml` `<v>` and `<f>` layer. Every confirmed numeric anomaly occurs in **corresponding/co-corresponding papers (`5/14 = 35.7%`)**, while **first/middle papers are `3/3` (`100.0%`) clean**:

| Cohort | Unique Papers w/ Source Data | Audited Clean | Confirmed Numeric Anomalies | Qualified Secondary | Anomaly Rate |
|---|---:|---:|---:|---:|---:|
| **All Career (deduped)** | **`17`** | **`11` (`64.7%`)** | **`5` (`3` seeds + `2` NEW)** | **`1`** | **`29.41%`** |
| **Corresponding / Co-Corresponding** | **`14`** | **`8` (`57.1%`)** | **`5`** | **`1`** | **`35.71%`** |
| **First / Middle** | **`3`** | **`3` (`100.0%`)** | **`0`** | **`0`** | **`0.00%`** |

### A. Net-New Discovery #1 — Flagship *Nature* 2020 4VA Pheromone Paper (`10.1038/s41586-020-2610-4`, `corresponding_last`)

- **Title:** *4-Vinylanisole is an aggregation pheromone in locusts*
- **Workbook:** `41586_2020_2610_MOESM4_ESM.xlsx`, sheet **`Figure 1h`** (**`<f>=0` on this sheet**, `86` formulas elsewhere in the workbook; `0.5 ng/μl` cohort, `n = 36` paired dual-choice arena times `E5:F40`).
- **Finding:** ALL **8 consecutive paired rows (`16/16` cells)** `E5:F12` are byte-for-byte identical in exact order to `E25:F32` (exact **`+20`-row offset**, `0.01 s` precision, $P < 10^{-30}$):

| Original Row (`E5:F12`) | Duplicated Row (`E25:F32`, +20) | Arena Side 1 (s) | Arena Side 2 (s) |
|---|---|---:|---:|
| `E5:F5` | `E25:F25` | **`2.8`** | **`569.6`** |
| `E6:F6` | `E26:F26` | **`2.36`** | **`586.16`** |
| `E7:F7` | `E27:F27` | **`436.84`** | **`35.88`** |
| `E8:F8` | `E28:F28` | **`4.8`** | **`566.8`** |
| `E9:F9` | `E29:F29` | **`2.24`** | **`579.76`** |
| `E10:F10` | `E30:F30` | **`0.8`** | **`579.56`** |
| `E11:F11` | `E31:F31` | **`0.76`** | **`564.56`** |
| `E12:F12` | `E32:F32` | **`3.04`** | **`551.92`** |

> **Benign exclusion:** In the same paper's `MOESM6_ESM.xlsx::Figure 3a`, `D43:D49 === G56:G62` was rigorously ruled out as **benign** (same `OR35 × 4VA` experimental pair displayed across orthogonal matrix slices).

### B. Net-New Discovery #2 — *eLife* 2022 (`10.7554/elife.74581`, `co_corresponding`, Double Formula-Free Anomaly)

- **Title:** *Aggregation pheromone 4-vinylanisole promotes the synchrony of sexual maturation in female locusts*
- **Parameters:** `13` Source Data workbooks parsed, **`<f>=0`** throughout, **two independent exact-duplication blocks ($P < 10^{-40}$)**:
  1. **`elife-74581-fig1-data1-v1.xlsx` (`Sheet1`):** `13/13` consecutive 6-decimal values in **`FIG 1D / S♂`** (`Q63:Q75`, solitary males) are 100% identical to **`FIG 1E / G♂`** (`T63:T75`, gregarious males; rows `T38:T62` are blank immediately above the mirrored block):
     `0.520173, 0.833611, 0.653551, 0.448483, 0.473491, 0.421807, 0.346782, 0.255085, 0.303434, 0.291764, 0.286762, 0.278426, 0.195065`.
  2. **`elife-74581-fig3-figsupp1-data1-v1.xlsx` (`Sheet1`):** `10/10` consecutive 6-decimal values duplicated verbatim inside column `E` (`5–6 days`, `E11:E20 === E31:E40`):
     `0.516616, 0.527211, 0.838176, 0.754375, 0.475357, 0.720501, 0.694172, 0.637341, 0.545031, 0.583721`.

### C. Verbatim Re-Verified Seed Papers (`3` Papers, All `corresponding_last`)

1. ***Nature* 2025 (`10.1038/s41586-025-09110-y`, `corresponding_last`, `12` workbooks, `<f>=0`):**
   In `MOESM6_ESM.xlsx::Figure 3a`, ALL **`42/42` cells** across 6 columns of two chemically distinct biosynthetic intermediates—**`CA` (`H5:M12`)** and **`4VP` (`V5:AA12`)**—are 100% byte-for-byte identical (e.g., `H5:H12 === V5:V12`: `1.357859, 1.445903, 4.938726, 1.800257, 3.098733, 1.467124`). Repeated control blocks also appear in `MOESM9_ESM.xlsx::Fig 6a` (`A4:A8 === D4:D8`; `J4:J9 === M4:M9`) and `MOESM15_ESM.xlsx::ED Fig 8d` (`A5:A10 === D6:D11`).

2. ***Nature Communications* 2024 (`10.1038/s41467-024-48658-7`, `corresponding_last`, `4` workbooks, `<f>=2` overall):**
   In `MOESM8_ESM.xlsx`: (1) sheet `Fig. 2` (`<f>=0` on copied blocks): `10/10` values of `pre-miR-276` (`AB3:AC7`: `dsGfp` & `dshnRNP M`) are identical to 9–10 significant digits to mature `miR-276` (`AQ3:AR7`, e.g., `AC3:AC7`: `0.904726736, 0.420974889, 0.720088626, 1.11521418, 0.620384047`); (2) sheet `Supplementary Fig. 14`: `V3:V7` (`dsPtpb1+agomir-NC`) vs `Q4:Q8` (`miR-276 dsHEPH`) obey exact constant scaling **`k = 0.27199259`** (`max_rel_dev = 2.04e-16`).

3. ***eLife* 2022 (`10.7554/elife.74554`, `corresponding_last`, `10` workbooks, `<f>=0`):**
   In `elife-74554-fig2-figsupp1-data1-v1.xlsx` (`Sheet1`, `<f>=0`): `BNIP3 dsGFP` (`G4:G8`: `60.96883, 29.04061, 54.94819, 25.45717, 60.54769`) == **`8.000000×`** `PDK dsGFP` (`A4:A8`: `7.621104, 3.630077, 6.868524, 3.182146, 7.568461`, `max_rel_dev = 1.74e-7`), and `BNIP3 dsHif-1α1` (`H4:H8`) == **`8.000000×`** `PDK dsHif-1α2` (`C4:C8`, `max_rel_dev = 7.94e-8`). Also `fig2-data1-v1.xlsx`: `W6:W10` (Normoxia `dsHif-1α1`) === `AC34:AC38` (Hypoxia `dsHif-1α1`).

### D. Clean Denominators & Honest Nuance (`11/17` Clean + `1` Qualified Secondary)

| Year | Journal | DOI | Role | Workbooks | Verdict & Notes |
|---|---|---|---|---:|---|
| 2021 | *BMC Genomics* | `10.1186/s12864-021-08172-2` | `corresponding_last` | `8` | **Qualified secondary**: overlapping `D1` vs `D3` `LeafCutter Bin100` benchmark subset in `MOESM6 :: Table S5-1`; not classified as primary anomaly |
| 2023 | *Nature Ecology & Evolution* | `10.1038/s41559-023-02059-z` | `middle` | `15` | **Clean (benign excluded)**: `edgeR::glmQLFTest` outputs the same overall average `logCPM` column across pairwise contrasts (`15,920` genes) |
| 2025 | *The EMBO Journal* | `10.1038/s44318-025-00428-x` | `corresponding_last` | `4` | **Clean** (`<f>=0`) |
| 2023 | *Microbiome* | `10.1186/s40168-023-01556-4` | `co_corresponding` | `4` | **Clean** (`<f>=0`) |
| 2021 | *BMC Genomics* | `10.1186/s12864-021-07585-3` | `middle` | `7` | **Clean** (`<f>=0`) |
| 2021 | *eLife* | `10.7554/elife.65279` | `co_corresponding` | `7` | **Clean** (`<f>=613`) |
| 2019 | *Protein & Cell* | `10.1007/s13238-019-0648-6` | `corresponding_last` | `1` | **Clean** (`<f>=1`) |
| 2019 | *eLife* | `10.7554/elife.41362` | `corresponding_last` | `7` | **Clean** (`<f>=0`) |
| 2018 | *Nature Communications* | `10.1038/s41467-018-03437-z` | `corresponding_last` | `2` | **Clean** (`<f>=5`) |
| 2017 | *eLife* | `10.7554/elife.22526` | `corresponding_last` | `5` | **Clean** (`<f>=0`) |
| 2017 | *eLife* | `10.7554/elife.26591` | `co_corresponding` | `4` | **Clean** (`<f>=0`) |
| 2014 | *BMC Genomics* | `10.1186/1471-2164-15-1156` | `middle` | `3` | **Clean** (`<f>=0`) |

---

## 3. Modality II: Insect-Safe Oligo & PMC JATS XML Forensics (`100.0%` Clean)

Given Le Kang's domain (insect biology: *Locusta migratoria*, leafminers, planthoppers, insect-virus/microbe interactions), non-mammalian primers were **never** checked against human/mouse RefSeq, and insect cell lines (`S2`: `74`, `Sf9`: `4`, `C6/36`: `2`, `Aag2`: `1`, `SL2`: `1`) were explicitly whitelisted:

- **Identity-pinned denominator:** `158` raw PMC JATS XMLs downloaded → `26` homonym XMLs purged (e.g., Fudan Zhongshan Hospital, Jiangnan Univ., Dalian Medical) → **`132` verified Le Kang XMLs** (**`108`** with body > 1,000 chars).
- **Oligos audited (zero double-counting):** **`181` oligos** (`140` table + `41` inline) across `22` XMLs → **`0` confirmed oligo anomalies (`100.0%` clean)**.
- **Targeted NCBI QBLAST spot-check (`core_nt`, `RID: JT6211SC014`):**
  - `PMC9006988` `JAK qPCR`: top hit *Locusta migratoria* `hopscotch` (`MT012948`, **`21/21`**).
  - `PMC4515600` `CSN7A`: both primers hit *Locusta migratoria* `CSN7A` (`KM396884`, **`22/22`** and **`21/21`**).
- **Cleared benign candidates (0% false positives):** `PMC4515600` (`GTTCACCTTGATGCCGTTC` is the `GFP` negative-control reverse primer below a merged rowspan cell); `PMC9006988` (`JAK qPCR` & `JAK RNAi` share the same reverse primer targeting the **same gene** `JAK`); `PMC6324882` (`GAPDH` table+inline double-parse artifact resolved).
- **Cell lines & statistical math:** **`0/132`** misidentified mammalian cell lines (`ICLAC v14 Table 1`); **`0/132`** closed-form math / statcheck errors (`12` stat tests checked).

---

## 4. Modality III: Legal OA Image Forensics (`0/108` Duplications; `100.0%` Clean)

Strictly using legal open-access sources (AWS S3 `pmc-oa-opendata` native figures, HTTP-200 publisher OA PDFs, and *eLife* direct OA PDFs; **zero** paywall/403 bypasses):

- **Coverage & extraction:** From `314` identity-pinned records (`167` OA candidates), **`118` legal OA papers** were harvested (`70.7%` of OA candidates: `62` S3 native figure sets = `469` lossless figures, `51` publisher HTTP-200 OA PDFs, `3` *eLife* direct, `2` S3 PDFs). **`2,768` atomic panels** were extracted across **`108` papers** (`2,744` with SIFT descriptors).
- **Bounded matching & visual inspection:** `46,797` exhaustive intra-paper pairs + `2,000` cross-paper BoVW-shortlisted pairs; **`32/32` rendered candidate plates** (`2.46 MB` total) visually inspected.
- **Outcome:** **`0`** confirmed image duplications and **`0`** author-attributable reuses (**`108/108 = 100.0%` clean**).
- **Verified non-author packaging / repository artifacts (excluded as benign):**
  1. **`PMC12084303` (*The EMBO Journal* 2025, `10.1038/s44318-025-00428-x`):** EuropePMC JATS XML and S3 MD5 verification confirm 3 Expanded View figure slots carry byte-identical JPEGs to main figures (`EV1 == Fig2`, MD5 `018551b10c58`; `EV2 == Fig4`, MD5 `166fed9d3c03`; `EV3 == Fig6`, MD5 `06d7abb640c7`). This is a **benign PMC repository packaging artifact, NOT author reuse**.
  2. **`PMC13521185` (*Advanced Science*, `10.1002/advs.77421`):** All 6 Early View assets (`ADVS-9999-*`) are byte-identical MD5 duplicates of issue-paginated assets (`ADVS-13-*`).
  3. **`10.1007/s13238-021-00822-1` vs `10.1007/s13238-021-00854-7`:** Crossref confirms the official Correction notice reprinting corrected figures.
  4. **`10.1126/science.ade6155` vs `10.21203/rs.3.rs-1799688/v1`:** Exact figure match between published *Science* paper and its Research Square preprint.
  - Remaining `18` plates: print B&W vs online color copies, publisher logos, same-brain fluorescence channel splits, paired pathway cartoons, and distinct blot/bar/grid templates.

---

## 5. Scope, Fairness & Deliverables

All conclusions derive solely from publicly available records and legally accessible open-access files (PubMed, Crossref, OpenAlex, EuropePMC, AWS S3 `pmc-oa-opendata`, and HTTP-200 publisher OA supplements/PDFs), with zero paywall bypasses, zero raw PDFs copied into this dossier, and zero personal contact information. Because `PMC12084303` and all other inspected plates were confirmed benign, **no rejected benign image plates are copied into `figures/`**.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/康乐_中国科学院动物研究所/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/康乐_中国科学院动物研究所/figures/fig1_career_and_audit_profile.png)
