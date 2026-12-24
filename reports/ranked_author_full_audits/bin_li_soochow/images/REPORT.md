# Modality 3: Legal OA Image Forensics Report — Rank 89 Bin Li (Orthopedic Institute, Soochow University)

- **Target PI**: Bin Li (李斌), Orthopedic Institute, Medical College, Soochow University (Suzhou, China)
- **ORCID**: `0000-0001-8516-9953` | **OpenAlex**: `A5100365127`
- **Strict Homonym Purge**: Anchored exclusively on ORCID `0000-0001-8516-9953` + Soochow Orthopedic Institute. Excluded SJTU/Tongji immunologist Bin Li (`0000-0002-7640-8884`) and non-Soochow homonyms. XML verification confirmed `89` Soochow XML-anchored papers, `17` ORCID-in-XML papers, `2` earlier-career ORCID-anchored papers (*J Biomech* 2008–2009), and **`0` homonym leaks**.
- **Data Source**: Legal OA figures & JATS XML fetched directly from NCBI PMC OA S3 (`pmc-oa-opendata.s3.amazonaws.com`). Live status checked via PubMed `esummary` and Crossref REST API.

---

## 1. Exact Clean Denominators

| Metric | Count |
|---|---:|
| Disambiguated merged unique works | 225 |
| PMC OA records attempted | 110 |
| **Papers with native OA figures screened** | **94** |
| Papers in S3 without extractable figure images | 14 |
| Papers not in S3 bucket | 2 |
| Native OA figures downloaded & analyzed | 789 |
| Atomic sub-panels indexed (non-chart SIFT-ready) | 5,055 (4,728) |
| Raw CV intra-paper / cross-paper / copy-move candidates | 2,601 / 3 / 170 |
| 300-DPI evidence plates rendered & inspected | 31 (+ 11 deep-filtered intra) |
| Live PubMed retracted / erratum records | 0 / 0 |
| **`L1` Hard Verified Data/Image Fabrication** | **0 / 94 (0.0%)** |
| **`L2` Minor Undisclosed Protocol-Figure Reuse** | **1 paper pair (PLOS ONE 2014 `Figure S1`)** |
| **Clean Denominator (no `L1` fabrication)** | **94 / 94 (100.0% CLEAN)** |

---

## 2. Visually Verified Finding (`L2` — Non-Fabrication Protocol-Figure Reuse)

### `BL-IMG-L2-001` — Identical Supplementary Dissection Protocol `Figure S1` Across Two *PLOS ONE* 2014 Papers

- **Paper A (earlier, Mar 2014)**: `PMC3951500` | PMID `24622282` | DOI `10.1371/journal.pone.0091799`
  - *Title*: *Regional Variations in the Cellular, Biochemical, and Biomechanical Characteristics of Rabbit Annulus Fibrosus*
  - *Bin Li role*: Last author (`5/5`)
  - *Figure*: Supporting Information `Figure S1` (`pone.0091799.s001`: `"Harvest of rabbit IVD tissues. (A) A portion of spinal column from T10 through L5. (B) IVD harvesting. (C) A whole rabbit IVD."`)
- **Paper B (later, Sep 2014)**: `PMC4178129` | PMID `25259600` | DOI `10.1371/journal.pone.0108239`
  - *Title*: *Identification of Rabbit Annulus Fibrosus-Derived Stem Cells*
  - *Bin Li role*: 6th of 7 authors (last: Huilin Yang; shared lab authors with Paper A: Jun Li, Chen Liu, Qianping Guo, Huilin Yang, Bin Li)
  - *Figure*: Supporting Information `Figure S1` (`pone.0108239.s001`: `"Harvest of rabbit AF tissues. (A) A segment of spinal column containing IVDs from T10 through L5 vertebra. (B) IVD harvesting. (C) A whole rabbit IVD..."`)
- **CV Metrics & Evidence Plates** (visually verified at high resolution):
  - **Panel C**: `HP-NCC = 0.9874`, `Raw-NCC = 0.9985`, `inliers = 292`, `angle = 0.0°`, `flip = False` — [CROSS_01](plates/CROSS_01_PMC4178129_vs_PMC3951500.jpg)
  - **Panel A**: `HP-NCC = 0.9871`, `Raw-NCC = 0.9968`, `inliers = 228`, `angle = 0.0°`, `flip = False` — [CROSS_02](plates/CROSS_02_PMC4178129_vs_PMC3951500.jpg)
  - **Panel B**: `HP-NCC = 0.9842`, `Raw-NCC = 0.9999`, `inliers = 94`, `angle = 0.0°`, `flip = False` — [CROSS_03](plates/CROSS_03_PMC4178129_vs_PMC3951500.jpg)
- **Live Errata / Retraction Status**: Crossref returns `update-to: None`, `updated-by: None` for both DOIs; zero PubMed retraction/erratum notices.
- **Fair Calibration**: Paper B **cites Paper A (`10.1371/journal.pone.0091799`)** in its reference list, and both are CC-BY *PLOS ONE* papers from the same laboratory. The reused composite photograph illustrates **tissue harvesting protocol** rather than any quantitative measurement or experimental group comparison. It is therefore classified strictly as **`L2` (minor undisclosed cross-paper reuse of a supplementary protocol figure without explicit caption attribution)** — **not** `L1` fabrication.

---

## 3. Benign False-Positive Categories Visually Ruled Out

All top intra-paper and copy-move alerts inspected via high-resolution `read_file` plates were confirmed benign:
1. **Graphical Abstract vs Figure/Scheme reuse within the same paper** (`PMC13196466`, `PMC9108517`, `PMC12757467`, `PMC13311797`, `PMC12219003`, `PMC5935790`, `PMC9063423`).
2. **Single-channel fluorescence vs Merge panels of the same field** (`PMC13677967`, `PMC5712306`, `PMC12757467`, `PMC10225820`, `PMC11325007`).
3. **Shared bar-chart x-axis text label templates** (`PMC13741620`, `PMC11904992`).
4. **Duplicate asset packaging in PMC OA S3** (e.g., Frontiers `PMC5712306` `Image_2..Image_9` mirroring `fnmol-10-00391-g001..g008`; Springer `PMC13741620` `Fig1_HTML` vs `Figa_HTML`).
