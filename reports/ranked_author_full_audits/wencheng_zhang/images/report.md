# Full-Career Legal OA Image Forensics Audit — R30 Wencheng Zhang (张文成)

- **Target**: Wencheng Zhang (`ORCID: 0000-0002-9416-6540`, `OpenAlex: A5101841324`)
- **Primary Institutions**: Qilu Hospital of Shandong University / CAMS Key Laboratory of Cardiovascular Remodeling and Function Research / State Key Laboratory for Innovation and Transformation of Luobing Theory
- **Verdict**: **CLEAN AFTER VISUAL VERIFICATION (`0` L1, `0` L2)**
- **Published Retractions**: `0`
- **Official Corrections / Errata Identified**: `3` (see below)

## 1. Identity-Pinned Corpus & Legal OA Coverage

| Metric | Count |
|---|---:|
| OpenAlex raw works (`A5101841324` / ORCID) | 118 |
| EuropePMC raw works (ORCID / name+affiliation) | 37 / 148 |
| Total merged unique records before disambiguation | 209 |
| **Purged homonyms & unrelated records** | **121** |
| **Clean identity-pinned works (incl. 3 errata notices)** | **88** |
| Clean research/review articles scanned pool (excl. errata) | 85 |
| Year span (clean corpus) | 2002–2026 |
| **Legal OA PDFs harvested (`oa_harvested`)** | **41** |
| OA records not retrievable (`oa_failed`) | 11 |
| Paywalled / closed (`paywalled_uncovered`) | 33 |
| Harvested PDFs yielding atomic sub-panels | 37 |

- **Harvest sources** (100% legal OA only): AWS S3 `pmc-oa-opendata` HTTPS (`21`), direct publisher OA PDF (`13`), Nature OA PDF (`5`), Springer OA PDF (`2`).
- **Homonym purge note**: Disambiguation removed a large radiation-oncology homonym cluster (`Wencheng Zhang`, Department of Radiation Oncology, National Cancer Center / Cancer Hospital, CAMS) plus unrelated non-biomedical works.

## 2. Image Forensics Scan Metrics

| Metric | Value |
|---|---:|
| Total atomic sub-panels extracted | 3,512 |
| Valid feature panels (≥ 8 RootSIFT keypoints) | 3,438 |
| Intra-paper pairs exhaustively verified (`IoA < 0.35`) | 99,047 |
| Cross-paper shortlist pool (pHash bands + RootSIFT LSH) | 368,178 |
| Cross-paper pairs verified (bounded cap `K = 2,000`) | 2,000 |
| Total raw mathematical hits | 1,216 |
| Strong hits (`NCC >= 0.72` and `inliers >= 10` or `pHash <= 6`) | 815 (799 intra, 16 cross) |
| Auto-tagged artifacts (`plot_or_text_template` / logos / channel / inset) | 408 / 23 / 11 / 16 (+1 small icon) |
| **Side-by-side + Inferno diffmap plates rendered & visually inspected** | **30 / 30** (1.48 MB total) |

## 3. Visual Inspection Adjudication (30 / 30 Plates)

All 30 top-ranked candidate plates were visually inspected individually with `read_file`:

- **Confirmed L1 (unmistakable biological duplication)**: **0**
- **Confirmed L2 (suspicious requiring follow-up)**: **0**
- **Rejected benign / false-positive breakdown (30/30)**:
  - Same-figure immunofluorescence channel splits / merges: **13** (`#09–#16`, `#18`, `#21`, `#24`, `#28`, `#29`)
  - Same-figure overlapping crop/channel split: **1** (`#17`)
  - Generic bar charts / confusion matrices / plot templates: **7** (`#03–#05`, `#23`, `#25`, `#26`, `#30`)
  - Cross-paper dark-background + white scale-bar artifacts: **3** (`#06–#08`)
  - Journal cover / publisher logo branding (*Redox Biology* / Elsevier): **2** (`#01–#02`)
  - Text / axis-label artifacts: **2** (`#22`, `#27`)
  - Same-paper graphical abstract previewing own main plot: **1** (`#20`)
  - Same-paper distinct multi-panel layout template: **1** (`#19`)

## 4. Official Errata / Corrections in Clean Corpus

1. **2026** — `10.1038/s41467-026-79109-0` (`PMC13737080`): *Author Correction: Adipose HuR protects against diet-induced obesity and insulin resistance*
2. **2023** — `10.1038/s41467-023-38092-6` (`PMC10130048`): *Author Correction: Angiotensin-converting enzyme inhibitor promotes angiogenesis through Sp1/Sp3-mediated inhibition of notch signaling in male mice*
3. **2021** — `10.1016/j.yjmcc.2021.11.012`: *Corrigendum to “Lethal giant larvae 1 inhibits smooth muscle calcification via high mobility group box 1” [J Mol Cell Cardiol. 2020;142:39–52]*

## 5. Limitations & Hygiene

- Coverage is strictly limited to legally accessible Open Access publications (`41 / 85` research/review articles harvested; `33` paywalled and `11` OA-failed records remain uncovered).
- Zero original PDFs were synced locally. Only compact JSON summaries, markdown report, and 30 rendered JPEG plates (`1.48 MB`) reside in this directory.
