# Modality 3 Image Forensics Report — Rank 126: Wei Jiang (`蒋卫`, Medical Research Institute, Wuhan University)

- **ORCID**: `0000-0002-6463-7356`
- **OpenAlex**: `A5100698474`
- **Seed DOIs**: `10.1038/s41467-022-32295-z` (`PMC9357003`, 2022, last) & `10.1038/s41467-024-54151-y` (`PMC11557932`, 2024, last)
- **Overall Verdict**: **CLEAN** — **`0` confirmed `L1` / `L2` / `L3` image integrity findings** across **38 readable legal OA papers** (**216 native figures**, **1,148 extracted subpanels**).

## 1. Strict Homonym Firewall & Clean Denominators
Because `Wei Jiang` is ultra-common, OpenAlex `A5100698474` contains severe homonym contamination (150 merged records spanning unrelated agricultural, oceanography, electrical engineering, and military medical institutions). Discovery was anchored strictly on **ORCID `0000-0002-6463-7356` + PubMed EFetch XML + EuropePMC** requiring exact full name AND verified Wuhan University Medical Research Institute / Zhongnan Hospital stem cell/epigenetics affiliation (or verified prior Harvard/Boston Children's/Peking Univ eras).

- **Total strictly verified papers**: **70** (`2022–2026`: 35 | `pre-2022`: 35; `last`: 33 | `middle`: 31 | `first`: 6)
- **Verified with PMCID (legal OA candidate set)**: **42** (`2022–2026`: 23 | `pre-2022`: 19; `last`: 22 | `middle`: 17 | `first`: 3)
- **Rejected homonyms purged**: **19** (`16` PubMed strict firewall, `1` EuropePMC strict firewall, `2` manual WHU-other-hospital homonyms: `PMC12660722` Renmin Hospital & `PMC8943319` Wuhan Third/Tongren Hospital Cardiology)

## 2. AWS S3 Legal OA Harvest & 2-Stage CV Screening (Executed on R2)
- **Readable OA papers harvested via AWS S3 `pmc-oa-opendata`**: **38 / 42** (**4 unavailable**: `PMC9395553` [Correction notice], `PMC7469518`, `PMC7721200`, `PMC3541667`)
- **Figures / subpanels**: **216** native figures -> **1,148** subpanels indexed (**1,121** feature-extracted, **27** low-texture skipped)
- **CV comparisons**:
  - Intra-paper pairs checked: **25,007**
  - Cross-paper pairs screened (Stage 1 vectorized dHash + HP-NCC): **627,760** (**986** Stage-2 pairs)
- **CV candidates**: **69** (`62` `intra_figure`, `7` `intra_paper_cross_fig`, `0` `cross_paper`)

## 3. High-Resolution Visual Gate (`read_file`, `MediaResolution="high"`)
All **26 rendered comparison plates** (`plate_01`–`plate_26`, including **all 7 `intra_paper_cross_fig`** pairs and the **top 19 `intra_figure`** pairs) were inspected locally at high resolution:
- **Cross-figure (`plate_01`–`plate_07`)**:
  - `PMC11915503` (6 plates): Legitimate reuse of vector/schematic m6A editing mechanism diagrams across Graphical Abstract, Fig 1, Fig 4, and Fig 5.
  - `PMC11367998` (1 plate): Distinct immunofluorescence fields (`Fig 1` vs `Fig 3 HG`) matching only on the shared 2x3 `DAPI`/`CDX2`/`FOXA1`/`Merge` layout template.
- **Intra-figure (`plate_08`–`plate_26`)**:
  - `PMC8802056` (12 plates), `PMC8854419` (3 plates), `PMC2792146` (2 plates): Legitimate same-FOV multi-channel fluorescence splits (single green/red/DAPI channel vs Merge).
  - `PMC13571237` (1 plate): Two distinct iPSC colonies sharing `SOX2`/`NANOG`/`MERGE` 3-panel layout.
  - `PMC5560147` (1 plate): Two distinct cell cycle flow cytometry panels (`UM-UC-3` vs `EJ` cell lines).
- **Result**: **26 / 26 BENIGN** -> **`0` `L1` / `L2` / `L3` findings**.

## 4. Live Crossref / Published Correction Check
- `10.1038/s41467-022-32295-z` (Seed 1): `updated-by: None` (no retraction, EoC, or correction).
- `10.1038/s41467-024-54151-y` (Seed 2): `updated-by: None` (no retraction, EoC, or correction).
- Corpus metadata note: `PMC9339430` (`10.1186/s13619-022-00125-8`) has a published Correction `PMC9395553` (`10.1186/s13619-022-00134-7`).
