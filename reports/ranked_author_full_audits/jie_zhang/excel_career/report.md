# Full-Career Disambiguation, Official Notice Census & Legal OA Excel OOXML Audit

**Target (Rank #11, Batch 3):** **Jie Zhang (张杰)** — School of Medicine / Institute of Neuroscience, Xiamen University (厦门大学医学院)  
**ORCID:** `0000-0003-1040-5848` | **OpenAlex Primary ID:** `A5100436845`  
**Audit Date:** 2026-12-24 | **Access Mode:** 100% Legal Open Access (Zero paywall/CAPTCHA bypass)

---

## 1. Zero-Homonym Disambiguation Summary

- **Raw unified candidates:** `139` (ORCID + OpenAlex `A5100436845` + PubMed `0000-0003-1040-5848[auid]` + `"Zhang J"[au] AND "Xiamen University"[ad]` neuroscience query)
- **PubMed initial collisions (`NON_JIE_ZHANG`):** `66`
- **Homonyms purged (`HOMONYM_PURGED`):** `13` (including **6 contaminations inside `A5100436845` itself**: 1996 Washington Univ St. Louis, 2016 Shanghai Univ TCM, 2018 Army Medical Univ, 2020 First Affiliated Hospital of Nanchang Univ, 2020 Kunming Univ Sci Tech, 2026 Shandong Univ; plus 2 borderline non-neuro/tox papers: `10.1002/chem.201403024`, `10.1016/j.scitotenv.2022.153325`)
- **Non-article / empty records:** `1`
- **Separated notice record:** `1` (`10.1038/s42255-022-00682-x`)
- **True Career Corpus (`true_career_corpus_n`):** **`58`** primary articles/reviews (2008–2026; Rutgers Univ Karl Herrup lab → Xiamen University, with recent joint FMU/HMU affiliations)
- **OpenAlex Split Recovery:** Recovered unlinked genuine Xiamen University papers absent from `A5100436845` (e.g., *Neuron* 2018 `10.1016/j.neuron.2018.08.031`, *Brain Behav Immun* 2024 `10.1016/j.bbi.2024.01.009`, *Dev Cell* 2025 `10.1016/j.devcel.2025.09.012`).

| Author Role (`n = 58`) | Count | Share |
|---|---:|---:|
| `last_and_corr` | 24 | 41.4% |
| `co_corr_nonlast` | 15 | 25.9% |
| `middle` | 14 | 24.1% |
| `first` | 3 | 5.2% |
| `last_non_corr` | 2 | 3.4% |

OA coverage: `41/58` Open Access (`31/58` with PMCID).

---

## 2. Official Notices Census (PubMed + Crossref)

- **Crossref checked:** **`58 / 58` (0 errors)**
- **Retractions:** **`0`**
- **Expressions of Concern:** **`0`**
- **Errata / Corrections:** **`4`** (+ 1 non-erratum `new_version` self-update on `10.1371/journal.pbio.3003259`, 2025-07-07)

| Target DOI | Notice Type | Notice DOI | Notice Date | Scope Note |
|---|---|---|---|---|
| `10.1073/pnas.1402627111` | correction | `10.1073/pnas.1510490112` | 2015-06-04 | PNAS correction |
| `10.1016/j.biopsych.2019.11.013` | erratum | `10.1016/j.biopsych.2024.03.010` | 2024-05-15 | Biological Psychiatry erratum |
| `10.1038/s42255-022-00643-4` | correction | `10.1038/s42255-022-00682-x` | 2022-10-14 | **Extended Data Fig. 2 legend text ONLY** (does **not** cover E3f) |
| `10.1080/15548627.2026.2615978` | correction | `10.1080/15548627.2026.2622231` | 2026-01-24 | Autophagy correction |

---

## 3. Legal OA Source Data Excel OOXML Audit

- **Papers with legally downloaded OA Excel workbooks:** **`7`** (all **5** confirmed seeds + **2** new career discoveries)
- **Total workbooks scanned:** **`47`** (`0` download failures; all magic-byte validated)
- **L1 Priority Investigation papers:** **`2 / 7`** (`28.6%`) — **both `last_and_corr = True`!**
- **Clean / benign controls:** **`5 / 7`** (`71.4%`)

### Finding JZ-EX-01 — 🔴 Priority Investigation (`L1`)
- **Paper:** *Nature Aging* 2025 — `10.1038/s43587-025-01026-6` (*CDK3 induces neuronal death and brain atrophy in Alzheimer’s disease*)
- **Role:** `last_and_corr` (`is_corresponding=True`) | **Official Notice:** None
- **Artifact:** `43587_2025_1026_MOESM9_ESM.xlsx` (`wb_total_formulas = 4`), sheet **`ExData Fig. 3`** (`xl/worksheets/sheet10.xml`, `sheet_formulas = 0`, `range_formulas = 0`)
- **Anomaly (`DECIMAL_TAIL_LOCKED_INT_SHIFT`):** **All `23/23` paired cells** between **`ExData Fig.3k` (`G53:J58`)** and **`ExData Fig.3m` (`L53:O58`)** preserve **exact 5–6 decimal-place mantissas** while differing by **exact integers (`-1, 0, +2, +4, +6, +7, +8, +9, +10, +20, +30, +40, +60`)**, with zero formulas (`<f> = None`).
  - `hCDK3-cOE GFP` (`G` vs `L`): `G53=7.142857 / L53=7.142857 (+0)`, `G54=8.5 / L54=12.5 (+4)`, `G55=3.26761 / L55=11.26761 (+8)`, `G56=10.7561 / L56=9.756098 (-1.000002)`, `G57=6.82051 / L57=12.82051 (+6)`
  - `hCDK3-cOE Cre` (`H` vs `M`): `H53:H56 == M53:M56` (`32.30769`, `30.64516`, `35.8209`, `37.14286`, all `+0`), `H57=34.92754 / M57=44.92754 (+10)`, `H58=23.49206 / M58=63.49206 (+40)`
  - `APP/PS1;hCDK3-cOE GFP` (`I` vs `N`): `I53=14.66667 / N53=14.66667 (+0)`, `I54=5.28571 / N54=14.28571 (+9)`, `I55=13 / N55=20 (+7)`, `I56=11.58025 / N56=13.58025 (+2)`, `I57=6.66667 / N57=16.66667 (+10)`, `I58=16.90141 / N58=16.90141 (+0)`
  - `APP/PS1;hCDK3-cOE Cre` (`J` vs `O`): `J53=38.92857 / O53=58.92857 (+20)`, `J54=39.45946 / O54=59.45946 (+20)`, `J55=51.05264 / O55=71.05264 (+20)`, `J56=40 / O56=70 (+30)`, `J57=37.14286 / O57=97.14286 (+60)`, `J58=52.30769 / O58=92.30769 (+40)`
- **FP Controls Purged:** `MOESM5`/`MOESM6` `m/z` midpoint hits were verified as benign mass-spectrometry PTM mass differences (`+5.331638 = +15.9949/3 Da`, methionine oxidation). `Fig. 1` `P/U/Y`, `AF/AJ`, `AN/AR` duplicates are shared human-cohort CDK3 axes.
- **Secondary Note:** `ExData Fig. 8` row 4 (`BMX-330`) contains an exact arithmetic progression (`L4:N4 = 24.82857, 25.62857, 26.42857`, step `+0.8`) and an exact symmetric midpoint (`Y4:AA4 = 4.991492, 4.424277, 5.558707`, `mid_err = 0.0`).

### Finding JZ-EX-02 — 🔴 Priority Investigation (`L1`)
- **Paper:** *Nature Metabolism* 2022 — `10.1038/s42255-022-00643-4` (*Microglial hexokinase 2 deficiency increases ATP generation through lipid metabolism leading to β-amyloid clearance*)
- **Role:** `last_and_corr` (`is_corresponding=True`) | **Official Notice:** Author Correction `10.1038/s42255-022-00682-x` (2022-10-14) — **only corrected the Extended Data Fig. 2 legend text; does NOT address Extended Data Fig. 3f.**
- **Artifact:** `42255_2022_643_MOESM25_ESM.xlsx` (`wb_total_formulas = 0`), sheet **`E3f`** (`xl/worksheets/sheet4.xml`, `sheet_formulas = 0`, `range_formulas = 0`)
- **Anomaly (`EXACT_HIGH_PREC_CLONE`):** Panel **`TNF-α`** (*Real-time PCR in the primary microglia after giving HK2 inhibition*): **`C22:C25` (`Control+Lonidamine`)** and **`D22:D25` (`Aβ+Lonidamine`)** are **`4/4` bit-identical 6-decimal-place floats** (`max |diff| = 0.00e+00`, `<f> = None`):
  - `C22 = D22 = 0.89371`
  - `C23 = D23 = 0.92773600000000001`
  - `C24 = D24 = 1.4630840000000001`
  - `C25 = D25 = 1.5705769999999999`
  - Both groups yield identical `mean = 1.213777, sd = 0.352951` (vs `Aβ` `mean = 2.908018, sd = 0.569384`).
- **FP Controls Purged:** `MOESM8` sheet `1m` (`B5:B70`) showed quantized lattice spacing (`~8.0602537`, integer-count area normalization); `MOESM3`/`MOESM4`/`MOESM27` omics floor-imputed repeats ruled benign.

### Clean / Benign Controls (`5 / 7`)
| DOI | Year | Journal | Role | Workbooks | Verdict |
|---|---:|---|---|---:|---|
| `10.1038/s41380-025-03217-4` | 2025 | Molecular Psychiatry | `last_and_corr` | 3 | Benign proteomics matrices (`wb_f=145,200` & `19,184`) |
| `10.1038/s41593-026-02317-w` | 2026 | Nature Neuroscience | `co_corr_nonlast` | 14 | Benign IEEE-754 2-dp FPKM rounding & `FC`/`FC-FINAL` copy |
| `10.1371/journal.pbio.3002033` | 2023 | PLOS Biology | `last_and_corr` | 3 | Benign / Clean |
| `10.1371/journal.pbio.3003259` | 2025 | PLOS Biology | `last_and_corr` | 1 | Clean (0 HIGH, 0 REVIEW) |
| `10.1186/s13024-026-01006-3` | 2026 | Molecular Neurodegeneration | `last_and_corr` | 1 | Benign IP-MS matrix (0 HIGH) |
