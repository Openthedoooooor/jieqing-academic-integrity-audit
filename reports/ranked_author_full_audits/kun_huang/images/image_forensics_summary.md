# Modality 3: Legal OA Image Forensics Report — Rank 71: Kun Huang (黄昆)

- **Author**: Kun Huang (黄昆)
- **Institution**: School of Pharmacy, Tongji Medical College, Huazhong University of Science and Technology (HUST, Wuhan)
- **Identity Anchors**: ORCID `0000-0002-0808-2325` · OpenAlex `A5000945121`
- **Homonym & Shared-Lab Guardrails**:
  - Strictly anchored on ORCID `0000-0002-0808-2325`, HUST School of Pharmacy / Tongji Medical College, and co-author anchor Ling Zheng (`Zheng L`).
  - Excluded non-HUST homonyms (Indiana Univ / OSU / Purdue) and HUST clinical homonym/correction records:
    - `PMC12237782` (*JTCVS Techniques*, 2025, Thoracic Surgery — **purged**)
    - `PMC11992044` (*Nature Communications*, 2025, Author Correction — **skipped**)
  - Every retained paper is tagged with `shared_with_ling_zheng` and `author_role`.

## Clean Audit Denominators

| Metric | Count |
|---|---:|
| Disambiguated papers in manifest (EuropePMC + ORCID anchor) | 174 |
| Shared with Ling Zheng (total manifest) | 113 |
| Verified PMCID OA papers probed (after purging `PMC12237782` & `PMC11992044`) | 81 |
| Papers with legally downloaded PMC OA S3 high-res figures & extracted panels (clean) | **46** |
| — of which `shared_with_ling_zheng = True` | **26** |
| — of which `shared_with_ling_zheng = False` | **20** |
| Raw sub-panels extracted (clean, excluding purged papers) | **1,127** |
| Biological-image panels screened (after junk/chart filter, Stage 1/2) | **577** (797 in deep cross-paper check) |
| Stage 1 candidate pairs (intra + dihedral cross-paper) | **1,475** (+ 113 deep cross-paper `cos >= 0.84`) |
| Exact cross-paper MD5 matches (all 1,127 panels) | **0** |
| Stage 2 unique figure-pairs flagged by CV | **35** (35 intra, 0 primary cross; + 1 deep cross-paper figure pair `PMC5566321` vs `PMC5130010`) |
| 300-DPI evidence plates rendered & **visually verified via `read_file` (`high`)** | **35** (30 intra + 1 cross full-fig + 4 cross sub-panels) |
| **Visually confirmed duplication / manipulation hits** | **0** |

> **Verdict**: **CLEAN (0 visually confirmed image duplications, splices, or cross-paper reuses)** across all 46 legally harvested PMC OA S3 papers (1,127 clean panels, 577/797 bio-image panels screened, 35 evidence plates visually inspected at high resolution).

## Visual Verification Breakdown (All 35 Plates Inspected)

Every single rendered 300-DPI plate (`plates/plate_001_intra.png` – `plates/plate_030_intra.png` and `plates/plate_cross_001_*.png`) was visually inspected locally via `read_file` (`MediaResolution="high"`):

- **Intra-paper plates (`plates/plate_001_intra.png` – `plates/plate_030_intra.png`) — 30/30 BENIGN**:
  - `plates/plate_001_intra.png` (`PMC12867163`, *JCI* 2026, `lz=False`): Publisher duplicate graphical abstract PNG in PMC S3 (`g079` vs `g085`).
  - `plates/plate_002_intra.png` – `plates/plate_004_intra.png` (`PMC13772838`, *Epigenomics* 2026, `lz=True`): Color (`_OC.webp`) vs print-grayscale (`_PB.webp`) pairs of identical schematic figures.
  - `plates/plate_005_intra.png` (`PMC11909752`, *Redox Biol* 2025, `lz=False`): Graphical abstract (`ga1.jpg`) vs summary diagram (`gr8.jpg`).
  - `plates/plate_007_intra.png` (`PMC11336898`, *Adv Sci* 2024, `lz=False`): Summary schematic vs thumbnail duplicate (`g002` vs `g006`).
  - `plates/plate_006_intra.png`, `008`–`030` (including `PMC5130010`, `PMC3282686`, `PMC3153496`, `PMC4673175`, `PMC5059886`, `PMC4555095`, `PMC4359454`, `PMC13473583`, `PMC6215872`, `PMC6134090`, `PMC4599263`, `PMC5735157`, `PMC3576238`, `PMC11109634`, `PMC3561302`, `PMC5835936`): Distinct biological panels (Western blots, transwell/tube formation, dot blots, ChIP/RT-PCR gels, F4/80 IF, bar charts) matched on shared figure/axis/label templates.
    - Notably, `plates/plate_025_intra.png` (`PMC3561302`, *PLoS One* 2013, Fig 4A vs Fig 5A) was closely inspected: lane order differs (`cyclin D1`/`Ets1` swapped) and the β-actin bands do not align pixel-for-pixel.
- **Deep cross-paper check (`plates/plate_cross_001_fullfigs.png` & `plates/plate_cross_001_sub1.png`–`sub4.png`) — 5/5 BENIGN (Template Match)**:
  - `PMC5566321` (*Scientific Reports* 2017, *miR-584-3p*, MKN-45/AGS, YY1, `lz=True`) vs `PMC5130010` (*Oncotarget* 2016, *miR-337-3p*, MKN-45/SGC-7901, MZF1, `lz=True`): Same research group figure layout & bar-chart styling caused ORB matches on axes/labels (`79/104` inliers), while all microscopy photos, colony plates, and Western blot bands are visually distinct.

## Limitations & Coverage Notes

- Only legally accessible PMC OA S3 figures (46 clean papers with downloadable figures out of 81 probed PMCIDs; remaining PMCIDs were publisher-restricted/non-OA S3 or text-only) were screened. Paywalled papers were **not** scraped or accessed.
- Bulky temporary downloads (`raw_figs/`, `panels/`, `pdfs/`) have been deleted on R2; only compact evidence plates and sanitized JSON/MD summaries remain locally.
