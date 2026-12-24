# Modality 1 Full-Career Integrity Audit — Rank 122: Qionghai Dai (`戴琼海`)

## 1. Canonical Institution & Identity Verification
- **ORCID**: `0000-0001-7043-3061` | **OpenAlex**: `A5080722708`
- **Canonical Primary Institution (Verified via ORCID + PubMed XML)**: **Tsinghua University (`清华大学`)**
  - ORCID Employments: **Dean**, School of Information Science and Technology; **Professor**, Department of Automation (Beijing, CN).
  - PubMed XML author-affiliation counts across Qionghai Dai's own records:
    - **Tsinghua University**: **130** papers (`Dept. of Automation`: **121**; `Institute for Brain & Cognitive Sciences / IDG/McGovern`: **77**; `BNRist`: **49**; `Shenzhen / TBSI`: **5**)
    - **Fudan University (secondary co-affiliation ONLY, always alongside Tsinghua)**: **3** papers (`PMID=41339572` *Nat Commun* 2025, `PMID=38374085` *Nat Commun* 2024 **Seed 1**, `PMID=37992510` *Neural Netw* 2024).
  - *Note*: `author_ranking_batches_of_5.csv` listed `Fudan University` from OpenAlex's last-known co-affiliation; direct ORCID + PubMed XML verification definitively corrects the primary affiliation to **Tsinghua University**.

## 2. Full-Career Corpus & Disambiguation
- **ORCID `0000-0001-7043-3061` works groups**: **`140`** (`3` DOIs registered inside ORCID). Many IEEE/ACM optics & engineering papers are outside PubMed.
- **PubMed / EuropePMC Biomedical & Computational-Optics Corpus**:
  - Total unique PubMed records checked: **`263`** (`"Dai Qionghai"[Author]` = 263; `"Dai Qiong-Hai"[Author]` = 0; `"Qiong-Hai Dai"[Full Author Name]` = 0; `0000-0001-7043-3061[auid]` = 63 subset).
  - **Primary verified papers**: **`260`** (`245` auto-matched + `15` manually verified no-affiliation IEEE TPAMI/TIP/TCyb/TCBB & *Nature* News & Views records) + **`3`** standalone official notice items = **`263/263`**.
  - **Rejected name collisions**: **`0`**
  - **PMC-indexed primary papers**: **`94`**
  - **Role breakdown** (primary papers): `corresponding_last`: `163`, `middle`: `81`, `first`: `1`, `unverified_pos_no_xml_aff`: `15`.
  - **Subtrack breakdown**: `bioimaging_microscopy`: `146`, `optical_computing_photonics`: `53`, `other_engineering_biomed`: `61`.

## 3. Official Retraction / Correction Notices (`official_notices.csv`)
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Errata / Publisher Corrections**: **`4` unique papers** (`10` linked notice rows in PubMed XML; Crossref live check confirmed no notices on either seed or any newly flagged paper):
  1. `PMID=35725824` | `10.1016/s2589-7500(22)00090-5` (*Lancet Digit Health* 2022) → Erratum `10.1016/S2589-7500(22)00126-1`
  2. `PMID=35347329` | `10.1038/s41587-022-01251-z` (*Nat Biotechnol* 2022) → Publisher Correction `10.1038/s41587-022-01340-z` (`PMID=35505109`)
  3. `PMID=29904173` | `10.1038/s41598-018-27467-1` (*Sci Rep* 2018) → Publisher Correction `10.1038/s41598-018-28652-y` (`PMID=29973696`)
  4. `PMID=28368820` | `10.1109/tvcg.2017.2688331` (*IEEE Trans Vis Comput Graph* 2018) → Errata `10.1109/TVCG.2018.2826859` (`PMID=29813022`)
- *Disambiguation note*: `PMID=28113676` (*IEEE/ACM TCBB* 2018, "ACID: Association Correction for Imbalanced Data in GWAS") is a primary article containing "Correction" in its title, not an erratum.

## 4. Legal OA Source Data Excel OOXML Forensics
- **Primary Download Mirror**: AWS S3 `pmc-oa-opendata` (HTTP `200` in `0.72s`). Direct Springer CDN (`static-content.springer.com`) returned HTTP `503` during probe and was skipped transparently.
- **Exact Denominators**:
  - Papers with legal OA Excel files: **`30`**
  - Total unpacked Excel files: **`113`** (`85` `.xlsx` fully OOXML-scanned; `26` legacy `.xls` non-OOXML skipped; `1` `>40 MB` `.xlsx` skipped [`PMID=39095360`, `41467_2024_50837_MOESM4_ESM.xlsx`]; `1` malformed non-zip `.xlsx` [`PMID=42056115`, `41467_2026_72454_MOESM9_ESM.xlsx`])
  - **`PRIORITY_INVESTIGATION`**: **`3`** papers (`2` seeds reproduced + **`1` net-new**)
  - **`QUALIFIED_OBSERVATION`**: **`2`** papers (both `middle` author)
  - **`CLEAN` (incl. explicit FP-trap rejections)**: **`25`** papers (**`83.3%`**)

### 4.1 Seed Reproduction (`2/2` Reproduced)
1. **Seed 1 — `PMID=38374085` | `10.1038/s41467-024-45745-7` (*Nat Commun* 2024, `corresponding_last`, Fudan + Tsinghua co-aff)**
   - File: `41467_2024_45745_MOESM8_ESM.xlsx` | `workbook_total_formulas=4` (`=AVERAGE(...)` summary rows in `Figure2!D53/E53` & `Figure6!A40/B40`) | `target_range_formulas=0`
   - Finding: Sheet **`Figure6`**, `Static NN` (`A3:A11`) == `MMDN` (`B3:B11`) identically across **9/9 consecutive initial rows** (`12/38` exact matches overall), and rows `3–6` (`99.99307, 99.99307, 99.99336, 99.99395`) repeat cyclically in rows `7–10` before diverging at row `12` (`99.95996` vs `99.996`). No official notice.
2. **Seed 2 — `PMID=38755148` | `10.1038/s41467-024-48575-9` (*Nat Commun* 2024, `corresponding_last`, Tsinghua)**
   - File: `41467_2024_48575_MOESM14_ESM.xlsx` | `workbook_total_formulas=0` | `target_range_formulas=0`
   - Finding: Sheet **`Fig. S23f`** (WF block, `R47:R55`), **`bead #1` (`C49:C55`) == `bead #3` (`E49:E55`)** identically to **15 decimal places** across **7/7** axial positions (`-187.8` to `+187.8 nm`: `0.018348623853211, 0.211009174311927, 0.706422018348624, 1, 0.908256880733945, 0.532110091743119, 0`), while `bead #2` and `#4–#8` all differ. (`Fig. S9b` matches explicitly excluded as benign transposed replotting of the same train/test SNR matrix.) No official notice.

### 4.2 Net-New `PRIORITY_INVESTIGATION` (`1` Paper)
- **`PMID=42373656` | `10.1038/s41467-026-74976-z` (*Nat Commun* 2026, `corresponding_last`, Tsinghua)**
  - File: `41467_2026_74976_MOESM9_ESM.xlsx` | `workbook_total_formulas=0` | `target_range_formulas=0`
  - Finding: Sheet **`Supplementary Figure 5`**, **`Planar` (`F6:F26`) == `Texture-dense` (`G6:G26`)** identically across **21/21 consecutive axial positions** (`100` down to `-100`: `100.22, 90.42, 80.34, 70.49, 60.56, 50.68, 40.79, 30.64, 20.54, 10.91, -0.66, -10.44, -20.22, -30.60, -40.41, -50.30, -60.33, -70.33, -80.22, -90.12, -100.01`), while `Line-like`, `Point-like`, and `Texture-sparse` differ at every axial position. No official notice.
  - *Attribution & fairness*: Cannot distinguish from the Excel alone between an unintended Source Data column copy-paste error during submission compilation versus duplicated underlying measurements; verify against raw data/code and published figure.

### 4.3 Net-New `QUALIFIED_OBSERVATION` (`2` Papers — Both `middle` Author)
- **`PMID=39112621` | `10.1038/s41586-024-07687-4` (*Nature* 2024, `middle`)**: `MOESM4_ESM.xlsx` (`workbook_total_formulas=0`), sheet `suppleFig`: **`Layer3-exp` (col Q) == `Layer3-GT` (col R)** identically to 6 decimals across all 3 blocks (**24/24 paired values**: `R4:R11`, `R22:R29`, `R40:R47`), while `Layer2-exp`/`GT` and `Layer4-exp`/`GT` differ. Possibly unintended GT copy-paste or digital pass-through layer.
- **`PMID=40764616` | `10.1038/s41467-025-62663-4` (*Nat Commun* 2025, `middle`)**: `MOESM4_ESM.xlsx` (`workbook_total_formulas=5493`, `target_range_formulas=0`), sheets `Fig5b_raw` vs `Fig5b_corrected`: **ALL `9,623/9,623` finite cells (`401×24`, `max_abs_diff=0`)** are identical — consistent with a clerical Source Data export error (raw matrix pasted into both tabs).

### 4.4 Explicit Benign / FP-Trap Rejections (`8` Flagged Papers Verified Clean)
- `PMID=42896839` (*Nature* 2026, `MOESM26`): `ED Fig 2e` constant gram offsets (`-0.5, -0.9, -1.6, -1.9, -2.1 g`) are **physical arithmetic** (shared tether-drag curve + fixed microscope mass); `MOESM23` `Fig 4j/k/l` are legitimate replottings.
- `PMID=41285856` (*Nat Commun* 2025): `TrackID` (`1000000000+`) vs `Position` FP trap + replotted `Raw` panel.
- `PMID=41027892` (*Nat Commun* 2025): `3b` vs `supp1j` legitimate replotting of same `fly1-fly8` brain regions.
- `PMID=39746928` (*Nat Commun* 2025): `Figure 1f` vs `Figure S5` legitimate replotting of example `33 ms 10%` FRET trace.
- `PMID=39548098` (*Nat Commun* 2024): `Fig 5d` vs `Fig 5e` replotted `Trial variability` column.
- `PMID=38177722` (*Nat Comput Sci* 2023): `Raw data Input SNR/SSIM == Output SNR/SSIM` is true by definition.
- `PMID=37880362` (*Nature* 2023): shared `Tested exposure power` x-axis across datasets.
- `PMID=33208737` (*Nat Commun* 2020): legitimate replotting of same 24 organelle measurements across `Figure 3c/d/f/g/h`.

## 5. Privacy & Hygiene Verification
- No non-author third-party Excel `docProps/core.xml` creator/modifier usernames inspected or printed.
- All deliverables verified programmatically for `0` local/server absolute path leaks and `0` raw email leaks.
