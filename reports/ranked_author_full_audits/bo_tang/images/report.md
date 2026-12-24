# Modality 3 Image Forensics Report — Rank 96: Bo Tang (`唐波`)

- **Institution**: College of Chemistry, Chemical Engineering and Materials Science, Shandong Normal University / Laoshan Laboratory
- **ORCID**: `0000-0002-8712-7025` | **OpenAlex**: `A5100679233`
- **Seed DOIs**: `10.1038/s41467-025-63749-9` (`PMC12485038`, 2025, `last (8/8)`, 7 figs) and `10.1038/s41467-026-71350-x` (`PMC13237280`, 2026, `last (12/12)`, 5 figs)
- **Overall Verdict**: **CLEAN (0 confirmed cross-group or cross-paper image duplications)** across **121/121** harvested legal OA papers (**1,167 figures**, **4,780 segmented panels**, **2,192 experimental-data panels**, **36/36 shortlisted comparison plates visually verified locally at high resolution**).

## 1. Corpus Discovery & Homonym Firewall

- Anchored strictly via EuropePMC `AUTHORID:"0000-0002-8712-7025"` (**471 records**) and verified `Bo Tang` + `Shandong Normal University` / `Laoshan Laboratory` queries (**846 records**, **121 OA**). OpenAlex returned HTTP 429 during discovery and was not relied upon for unverified matching.
- **Accepted verified papers**: `847` (`126` with PMCID).
- **AWS S3 `pmc-oa-opendata` legal OA hits (`ListObjectsV2` prefix `PMC*.`)**: `124 / 126` PMCIDs (`121` yielded standalone or PDF-extracted figures, total `1,167` figures spanning `2014–2026`).
- **Rejected homonyms**: `1` (`PMC4623302`, `10.4161/15384047.2014.955728`, no ORCID or SDNU/Laoshan affiliation match).

## 2. Two-Pass CV Screening & Bioimaging Visual Gate (0% FP)

All downloading, segmentation, ORB/dHash screening, and plate rendering ran strictly on **R2** (`OMP_NUM_THREADS=4`, 4 workers). No CAPTCHA/Cloudflare/paywall gates were bypassed.

| Pass | Scope | Papers | Panels | Raw Candidates | Visually Verified Locally | Confirmed Hits |
|---|---|---:|---:|---:|---:|---:|
| **Pass 1 (General)** | Intra-figure ORB copy-move, intra-paper panel dHash, cross-paper dHash | 124 (121 w/ figs) | 4,780 | 641 (36 cross-paper) | 20 (`plates/plate_01..20.jpg`) | **0** |
| **Pass 2 (Targeted Experimental Data)** | Primary research papers only (excluding `-ga`, `-s*`, `fx1`/`gr1`, author portraits `-p*`, bar charts, and 5 review articles) | 119 | 2,192 | 97 | 16 (`data_plates/data_plate_01..16.jpg`) | **0** |

### Representative Visual Gate Adjudications (All 36 Benign)
- **Graphical abstract / TOC repeats** (`plate_01`–`05`, `07`–`10`, `12`, `15`, `16`, `18`, `19`): standard RSC/ACS/Cell Press graphical abstract (`-ga`/`fx1`/`gr1`) repeating Scheme 1 or Figure 1.
- **Split-channel confocal & time-lapse fluorescence** (`plate_11`, `data_plate_02`, `data_plate_06`, `data_plate_07`, `data_plate_13`, `data_plate_16`): expected Green/Red/DAPI/Merge pairs of the same field or `0 h → 4 h/6 h` turn-on probe imaging.
- **Distinct IVIS mouse imaging** (`plate_13`, `data_plate_08`): `PMC8148380` (`10.1039/c9sc05765j`, `HPC-3` vs `HPC-7`) and review `PMC11181996` (`60 min` vs `90 min`) show widespread fluorescence map and posture differences in the 4× Inferno diffmap.
- **Dark negative controls with shared scale bars** (`data_plate_01`, `03`, `05`, `09`, `10`, `12`, `14`, `15`): matched `0 μm 100` scale bars over blank or distinct low-signal cell fields.
- **Author headshot / text / bar-chart FPs** (`plate_06`, `14`, `17`, `20`, `data_plate_04`, `11`): RSC author biography portrait reused across two papers (`PMC11181996` / `PMC13224051`), repeated `NOD565` label, bar pairs of similar height, and flow-cytometry axis templates (`HPC-7` vs `HPC-8`).

## 3. Hygiene & Cleanup

- Bulky downloaded raw figures, PDFs, and XMLs on R2 were deleted immediately after syncing compact outputs and the 36 verified JPEG plates.
- Verified `0` server home-directory path leaks and `0` raw email addresses in `summary.json`, `image_verdicts.json`, and `report.md`.
