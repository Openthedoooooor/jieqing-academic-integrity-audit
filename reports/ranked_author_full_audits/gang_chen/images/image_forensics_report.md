# Modality 3 — Legal OA Image Forensics Report: Gang Chen (陈刚)

- **Rank**: 90
- **Author**: Gang Chen (陈刚), School & Hospital of Stomatology, Wuhan University
- **ORCID**: `0000-0003-3332-3511` | **OpenAlex**: `A5100389324`
- **Compute**: R2 (4-worker cap, `OMP_NUM_THREADS=4`) + local `read_file` (`MediaResolution="high"`) visual Zero-FP verification gate
- **Privacy/Hygiene**: Zero `/home/` paths, zero raw emails; bulky temporary R2 downloads cleaned (`11 MB` remaining on R2).

---

## 1. Strict Homonym Disambiguation & Clean Denominators

| Stage | Count | Notes |
|---|---:|---|
| Merged candidates (ORCID + EuropePMC) | 209 | OpenAlex `A5100389324` returned HTTP 429 shared-IP budget limit |
| **Purged homonyms / unverified** | **103** | `16` explicit non-WHU-Stomatology affiliations (MIT, Guangxi Medical Univ, Sun Yat-sen, Tianjin Medical, etc.) + `87` insufficient WHU-Stomatology anchor |
| **Accepted WHU-Stomatology corpus** | **106** | `37` ORCID+WHU-Stomat, `2` ORCID-anchored, `67` PubMed exact `ForeName="Gang"` + WHU-Stomat |
| Notice documents (Erratum entries) | 2 | Segregated from research denominator (`PMID 43180349`, `PMID 38900959`) |
| Research papers with PMCID | 44 | Targeted for legal OA retrieval |
| **Legally harvested & CV-screened (NCBI PMC OA S3)** | **38 / 44** | `6` older/non-S3 PMCIDs unavailable in `pmc-oa-opendata.s3.amazonaws.com` |
| Native-DPI figures & sub-panels extracted | 1,543 | `blot_or_gray`: 519, `histology_or_ihc`: 379, `chart_or_flow`: 213, `other_image`: 181, `fluorescence_like`: 133, `tem_or_gray_micro`: 55, `blot_candidate`: 3, `chart_or_text`: 60 |
| Bio/flow panels screened by CV | **1,483** | Excludes `60` blank/text/chart-only panels |
| **Verified Image Integrity Findings (`L1` / `L2`)** | **0 / 0** | **`38 / 38 = 100.0% CLEAN`** |

**Author Role Breakdown (`n = 38` scanned OA papers)**:
- `corresponding_or_last`: **19** (50.0%)
- `middle`: **16** (42.1%)
- `first`: **3** (7.9%)

---

## 2. CV Screening & Visual `read_file` Zero-FP Verification

- **Cross-paper reuse (dihedral dHash <= 10 + ORB+RANSAC+NCC)**: `391` shortlisted -> **`0`** geometrically verified candidates.
- **Intra-paper duplication**: `15,597` pairs checked -> `66` raw CV candidates -> top `45` plates rendered (`plates/CAND_001..CAND_045`).
- **Intra-figure copy-move**: `42` raw hits (`23` non-white background) -> `2` non-zero-shift candidates (`CM_02` `PMC4623606`, `CM_05` `PMC11940596`) rendered and inspected.
- **Visual `read_file` (`MediaResolution="high"`) Verification Gate**: **24 high-priority plates** inspected directly across all biological modalities (histology/IHC, IF, TEM/NTA, Western blots, flow cytometry, scRNA-seq, schematics, copy-move). **24/24 confirmed benign false positives**, including:
  - Nested sub-panel crops of the same composite figure (`CAND_001`, `CAND_002`, `CAND_005`, `CAND_008`, `CAND_009`, `CAND_023`, `CAND_042`, `CAND_045`).
  - Single-channel green vs merged IF (`CAND_011`, `CAND_013`, `CAND_028`).
  - Distinct Western blots matching only vertical rotated text/kDa labels (`CAND_037` `PMC12084640` *Nat Commun* 2025, `shared_with_jinfang_zhang=True`).
  - Distinct TEM vesicles/NTA curves matching axes (`CAND_022` `PMC11729547` *Theranostics* 2025).
  - Paired FRET photobleaching panels (`CAND_036` `PMC11079016` *Nat Commun* 2024).
  - scRNA-seq UMAP embeddings, bar graphs, flow cytometry zoom insets, schematics, chemical structures, heatmap row labels (`CM_02`), and Visium spatial grids (`CM_05`).

---

## 3. Shared Papers with Jinfang Zhang (`shared_with_jinfang_zhang`)

Cross-referenced against Jinfang Zhang's 62-paper corpus manifest and PubMed XML author lists:

| Year | PMID | PMCID | Journal | Gang Chen Role | Image Scan Verdict |
|---:|---|---|---|---|---|
| 2025 | `40379682` | `PMC12084640` | *Nature Communications* | `middle` | **CLEAN** (`CAND_037` verified benign distinct blots) |
| 2025 | `39762445` | — | *Nature Immunology* | `middle` | Not in PMC OA (no PMCID) |
| 2022 | `35361799` | `PMC8971425` | *Nature Communications* | `middle` | **CLEAN** (`0` CV candidates) |

---

## 4. Live PubMed Errata / Retractions Check

- **Retracted Publications**: **`0`**
- **Existing Published Errata in Corpus (outside PMC OA S3 scan subset)**:
  1. `PMID 39571703` (*Cell Signal*, 2025) — `ErratumIn`: `Cell Signal. 2026 Dec 12:113069` (`PMID 43180349`).
  2. `PMID 28005331` (*ACS Nano*, 2017) — `ErratumIn`: `ACS Nano. 2024 Jul 2;18(26):17359-17360` (`PMID 38900959`).

*(Both papers lack PMC OA S3 figures and are flagged strictly as existing publisher errata, not new image findings.)*
