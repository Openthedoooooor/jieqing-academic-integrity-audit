# Legal OA Image Forensics Audit — R49 Xiaofeng Fang (方晓峰)

- **Batch / Rank**: Batch 10 #4 — R49
- **Affiliation**: School of Life Sciences, Tsinghua University (prior: John Innes Centre; NIBS Beijing)
- **Identifiers**: ORCID `0000-0003-1161-9186` | OpenAlex `A5044195620`
- **Audit Date**: 2026-12-24
- **Overall Image Integrity Verdict**: **CLEAN — 0 confirmed L1/L2 image duplications or manipulations in the legal Open Access corpus** (strict 0% FP verified visually across all 25 rendered plates).

## 1. Identity-Pinned Corpus & Homonym Purge
- ORCID works: **49**
- EuropePMC (`AUTHORID:0000-0003-1161-9186`) works: **52**
- Strict affiliation-verified EuropePMC extras (Tsinghua / JIC / NIBS / Center for Plant Biology): **4**
- Unrelated clinical/oncology/engineering homonyms purged (`purged_homonyms`): **537**
- **Total identity-pinned corpus**: **58 unique works** (OpenAlex API returned HTTP 429; full disambiguation anchored to ORCID + EuropePMC).

## 2. Legal Open Access Coverage Denominator
- **Harvested (strictly legal OA only)**: **25 / 58 (43.1%)**
  - AWS S3 `pmc-oa-opendata` native high-resolution figures: **17 papers (120 native figures)** — includes *Nature* 2026 (`PMC13421324`), *Nature* 2024 (`PMC11525194`), *EMBO J* 2025 (`PMC11962161`), *Advanced Science* 2026 (`PMC13335883`), *PNAS* 2026 (`PMC12933112`), *Nature Communications* 2025 (`PMC11928522`, `PMC12227672`), *Cell Research* 2025 (`PMC12205081`, `PMC12205064`), *Science Advances* 2025 (`PMC12710719`), *Plant Communications* 2025 (`PMC11897469`), *PNAS* 2020–2024 (`PMC11588071`, `PMC8617408`, `PMC7368280`, `PMC7334503`), *Nature Communications* 2021 (`PMC7979926`), *NAR* 2020 (`PMC7470952`).
  - Unpaywall legal HTTP-200 OA PDFs: **13 papers** (includes 2023/2024 bioRxiv preprints, *Science China Life Sciences*, and overlapping PMC OA PDFs).
- **Paywalled / HTTP 403 / Closed / No Direct PDF**: **33 / 58 (56.9%)**
  - `paywalled_or_403`: 11
  - `paywalled_or_closed`: 14
  - `oa_no_direct_pdf`: 6
  - `oa_failed_other`: 2

No paywalls or 403 responses were bypassed.

## 3. Extraction & Bounded Scalable Matching
- **Atomic sub-panels & embedded rasters extracted**: **1,218** across **23 papers** (2 Author Correction notices yielded 0 figure panels).
- **SIFT features**: average **241.3 keypoints/panel**.
- **Intra-paper exhaustive matching**: **54,747** pairs checked (`IoA < 0.35`, cap 15,000/paper) → **1,983** geometric hits (`intra_diff_fig`: 957; `same_fig`: 1,026).
- **Cross-paper bounded shortlist** (cosine + pHash, cap `K ≤ 2,000`): **943** candidate pairs evaluated → **30** geometric hits:
  - **0** non-companion cross-paper hits
  - **30** legitimate companion/preprint/correction hits (*EMBO J* 2025 ↔ bioRxiv 2024; *Cell Research* 2025 FUST1 article ↔ its Author Correction)

## 4. Visual Verification Summary (25 / 25 Plates Inspected)
All 25 diverse side-by-side + Inferno diffmap plates (`1.81 MB` total) were visually inspected:
- **Confirmed L1 duplications**: **0**
- **Confirmed L2 manipulations**: **0**
- **Legitimate baseline/reference dataset overlays**: **2**
  - `plate_07` (`10_1101_2024_04_06_588283`, bioRxiv 2024): wild-type black scatter baseline re-plotted with red experimental dataset overlay for visual comparison.
  - `plate_10` (`PMC11962161`, *EMBO J* 2025 Fig 1 vs Fig 3): hatched black baseline distribution re-plotted with red experimental histogram overlay.
- **Legitimate companion/preprint/correction positive controls**: **2**
  - `plate_24` (`PMC12205081 ↔ PMC12205064`, *Cell Research* 2025, `inl=240, ph=2`): Author Correction reproducing Fig 5 of parent article.
  - `plate_25` (`PMC11962161 ↔ 10_1101_2024_04_06_588283`, *EMBO J* 2025 ↔ bioRxiv 2024, `inl=161, r=0.63`): published paper matching its own preprint.
- **False positives rejected**: **21** (rotated/axis/row text labels, bar/line/dot plot templates, *Arabidopsis* root grid layouts, header text templates, and vector cartoon schematics).

Full per-plate verdicts are stored in [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xiaofeng_fang/images/image_verdicts.json).

## 5. Live Errata & Retractions Check (EuropePMC)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Published Author Corrections**: **3**
  1. `10.1038/s41477-026-02482-7` (*Nature Plants*, 2026) — Author Correction: *Pathogen-induced condensation of the guard cell RNA-binding protein SAI...* (parent article paywalled/closed; not in OA image corpus)
  2. `10.1038/s41477-026-02479-2` (*Nature Plants*, 2026) — Author Correction: *Liquid-liquid phase separation of TZP promotes PPK-mediated phosphorylation...* (parent article paywalled/closed; not in OA image corpus)
  3. `10.1038/s41422-025-01134-3` (*Cell Research*, 2025, `PMC12205064`) — Author Correction: *A thermosensor FUST1 primes heat-induced stress granule formation...* (correcting `PMC12205081`)

## 6. Limitations
This audit covers strictly legal Open Access figures and PDFs (**25/58, 43.1%** of the pinned career corpus). The remaining **33** paywalled/closed works (including several *Nature Plants*, *Molecular Plant*, *Molecular Cell*, *Nature Chemical Biology*, *Nature Cell Biology*, and *Developmental Cell* articles) could not be legally harvested without bypassing publisher access controls and therefore remain outside the image-screened denominator.
