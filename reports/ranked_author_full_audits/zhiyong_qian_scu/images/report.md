# Modality 3: Legal OA Image Forensics — Zhiyong Qian (`钱志勇`)

- **Rank**: 142 (`overall_rank 144`)
- **Affiliation**: State Key Laboratory of Biotherapy, West China Hospital, Sichuan University
- **ORCID**: `0000-0003-2992-6424` | **OpenAlex**: `A5025816379`
- **Seeds**: `10.7150/thno.19680` (*Theranostics* 2017, `PMC5558560` — **Image Seed**); `10.1038/s41467-025-56507-4` (*Nature Communications* 2025, `PMC11790874` — Excel Seed)

## 1. Disambiguation & Clean Denominators

EuropePMC was queried across ORCID `0000-0003-2992-6424` and **both** `"Zhiyong Qian"` and `"Zhi-Yong Qian"` (plus reversed orders), anchored to `Sichuan University` / `West China Hospital` / `State Key Laboratory of Biotherapy`.

- **Candidates screened**: `541`
- **Accepted total**: `363` (`99` ORCID-exact, `262` SCU/WCH affiliation, `2` seed DOIs)
- **Homonyms / non-matching purged**: `178` (`106` other institutions, `71` missing SCU/WCH affil & ORCID, `1` no exact name match)
- **PMCID papers targeted (AWS S3 `pmc-oa-opendata`)**: `127`
- **Readable papers with extracted panels**: **`116`** (`113` S3 native figures, `3` S3 PDF-embedded; `11` unavailable on S3; span `2008–2027`)
  - **Total native figures**: `1,005`
  - **Total extracted panels**: `3,631` (`3,561` feature-extracted; `70` skipped low-texture)
  - **Era breakdown (`readable=116`)**: `pre-2022` = **`64`**, `2022–2026` = **`52`**
  - **Author position (`readable=116`)**: `last_or_corr` = **`70`**, `middle` = **`46`**
  - **Era × Position**: `pre-2022 / last_or_corr` = `35`, `pre-2022 / middle` = `29`, `2022–2026 / last_or_corr` = `35`, `2022–2026 / middle` = `17`

## 2. Priority Image Seed Re-Verification (`10.7150/thno.19680` / `PMC5558560`)

- **Verdict**: **`CONFIRMED_L1` — Shifted & 1.17× Magnified TEM Duplication with 17.2% Scale-Bar Mismatch**
- **Crossref / Notice Status**: **CLEAN / UNCORRECTED** (`updated_by=0`, `update_to=0`).
- **Source**: Official OA PDF `PMC5558560.1.pdf`, page 10, `xref=21` (**native `1196×874` JPEG**, higher resolution than the `755×551` web JPG).
- **Figure 3C TEM Comparison (Panel 2 `'Self-assembled'` vs Panel 3 `'Re-dissolved'`)**:
  - **RootSIFT + RANSAC inliers**: **`341 / 364` (`93.7%` inlier ratio)**
  - **Median reprojection error**: **`0.95 px`**
  - **Transform**: Magnification **`1.1712×`** (`scale_B_to_A = 0.8538`), rotation **`0.119°`**, shift `(-98.89, -15.27) px`
  - **Overlap fraction of Panel 2**: **`47.0%`**
  - **Correlation on overlap**: **`raw_ncc = 0.9134`**, **`hp_ncc = 0.7466`**
  - **Scale bar (`"100 nm"`)**: Panel 2 = **`60 px`**, Panel 3 = **`60 px`**. At `1.1712×` magnification, Panel 3's `"100 nm"` bar should measure **`70.3 px`** → **`17.2%` scale-bar mismatch**.
  - **Negative controls**: `P1 vs P2` = `3/21` inliers (`raw_ncc=-0.0165`, `hp_ncc=0.0011`); `P1 vs P3` = `2/30` inliers (`raw_ncc=-0.1480`, `hp_ncc=-0.0156`).
- **Visual Plate**: [seed_pmc5558560_fig3_tem.jpg](plates/seed_pmc5558560_fig3_tem.jpg) — inspected at high resolution; red-cyan anaglyph overlay and 4× Inferno diffmap show pixel-for-pixel identity of micelles, dark voids, and grain across the overlap region.

## 3. Full-Career 2-Stage CV Screening (`0%` FP Gate)

- **Pairs screened**: `83,973` intra-paper pairs + **`6,338,580` cross-paper Stage-1 pairs** (`8,867` cross-paper Stage-2 pairs)
- **CV candidates**: `493` (`356` intra-figure, `136` intra-paper cross-figure, `1` cross-paper; `3` rotated)
- **Triage & Visual Gate (`read_file`, `MediaResolution=high`)**:
  - Benign Graphical Abstract ↔ Scheme 1 self-duplicates (`ga1`/`fx1`/`Figa_HTML` ↔ `sc1`/`gr1`/`Fig1_HTML`) excluded from priority list.
  - All **`16` non-GA priority candidates** (including the single cross-paper hit, rotated hits, intra-paper cross-figure micrographs, and top intra-figure pairs) were inspected visually at high resolution:
    - **Net-new confirmed L1 image duplications**: **`0`**
    - **Benign illustrative re-display (fair attribution)**: **`1`** — `PMC4426702` (*Scientific Reports* 2015, `10.1038/srep09879`): Figure 2 overview embeds the intraoperative scaffold-implantation photo from Figure 8A (center panel).
    - **False positives rejected by visual gate**: **`15`** (bar-chart style/axis matches, repeated legends, single-channel vs brightfield-merged fluorescence pairs, distinct DAPI nuclei fields sharing `"Merge"`/`"50 µm"` labels, and shared figure layouts).

## 4. Live PubMed / Crossref Notices (126 PMIDs Checked)

- **Retractions**: **`0`**
- **Published Errata / Corrigenda**: **`6` unique articles** (plus 3 standalone erratum records):
  1. `10.1111/j.1582-4934.2009.00693.x` (*J Cell Mol Med* 2009) — ErratumIn `13(9B):4084`
  2. `10.7150/thno.21693` (*Theranostics* 2018) — ErratumIn `10.7150/thno.37524`
  3. `10.1038/s41401-020-0372-z` (*Acta Pharmacol Sin* 2020) — ErratumIn `10.1038/s41401-020-0464-9`
  4. `10.1016/j.bioactmat.2020.04.002` (*Bioact Mater* 2020) — **2 errata**: `10.1016/j.bioactmat.2020.05.005` & `10.1016/j.bioactmat.2024.06.006`
  5. `10.1016/j.bioactmat.2024.10.021` (*Bioact Mater* 2024) — Corrigendum `10.1016/j.bioactmat.2026.05.032`
  6. `10.1016/j.bioactmat.2025.02.014` (*Bioact Mater* 2025) — ErratumIn `10.1016/j.bioactmat.2026.02.007` (22-page corrigendum)

- **Note on Seed `10.7150/thno.19680` in automated CV**: The automated subpanel splitter merged Figure 3C's three tightly abutted TEM panels (`1`, `2`, `3`) into a single strip, which is why the dedicated native-PDF re-verification script was essential to split on the 1–3 px white dividers and re-confirm the L1 match at full `1196×874` PDF resolution.
