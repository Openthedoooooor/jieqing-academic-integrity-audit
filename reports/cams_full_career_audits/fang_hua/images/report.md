# Legal OA Image Forensics Report — Fang Hua (Independent Phase, `WITHOUT` Zhuo-Wei Hu)

- **Scope:** `13` independent-phase primary articles (`with_zhuowei_hu == False`) from Fang Hua's disambiguated `69`-article career ledger (ORCID `0000-0001-6214-1384`, IMM, CAMS & PUMC). Her `56` collaborative papers *with* Zhuo-Wei Hu are covered separately by `CAMS-HU-3` (`22` legal OA PDFs scanned, `369` embedded images extracted, `0` unretracted L1 visual duplications).
- **Method:** Strictly legal open-access publisher PDF retrieval (no bypassing of HTTP 403 or paywalls), native raster extraction via PyMuPDF, and intra-image / intra-paper / cross-paper RootSIFT (`orig` + `hflip`) + DCT pHash (`orig` + `hflip` + `rot90/180/270`) screening with self-overlap suppression (`IoA >= 0.35`). Heavy compute ran on a remote Linux server (4-thread cap); all top `24` candidate diffmap plates (`2.0 MB` total) were visually verified locally.

## 1. Denominator & Legal OA Coverage

| Metric | Count |
|---|---:|
| Independent-phase papers (`WITHOUT` Zhuo-Wei Hu) | **13** |
| Papers with PMCID | **8** |
| Legal publisher OA PDFs downloaded (HTTP 200) | **4** (`PMC4546427`, `PMC9797573`, `PMC10667515`, `PMC13388672`) |
| PMCID papers with XML only (no legal direct PDF / HTTP 403) | **4** (`PMC8292167`, `PMC10686180`, `PMC10150180`, `PMC11544271`) |
| Non-PMCID paywalled papers | **5** (`23684935`, `26301745`, `34985967`, `38091408`, `42911706`) |
| Embedded raster images extracted & screened | **35** |
| All-pairs inter-image comparisons | **595** |
| Raw CV candidates (`intra-image / intra-paper / cross-paper`) | **29** (`10 / 14 / 5`) |
| Top candidate diffmap plates visually verified | **24** (`2.0 MB`) |

## 2. Final Verdicts (0% Visual False Positives)

- **`CONFIRMED_PRIORITY_L1` (unretracted, uncorrected visual duplication):** **`0`**
- **`QUALIFIED_L1_ALT_POSSIBLE`:** **`0`**
- **`ALREADY_RETRACTED`:** **`0`**
- **`ALREADY_CORRECTED_OR_EOC`:** **`1`** — `PMID 37996458` / `PMC10667515` (*Nature Communications*, 2023). All `7` extracted main figures in the current published PDF show **zero** new visual duplications (every CV hit was a reused Transwell/mouse schematic icon or inverted mask pair). The **9 February 2026 Author Correction (`PMID 41663431` / `PMC12887014`, `10.1038/s41467-026-69408-x`)** explicitly amends **only the `Fig. 5p` bioluminescence photograph** and its accompanying statistical analysis/source data; it does not address the previously documented `Fig. 5n` tumor-volume cloning or `Fig. 5S/6S/7S` ascending digit-pair anomalies in `MOESM4`.
- **`CLEAN_UNFLAGGED_IMAGE_PAPERS`:** **`3`** — `PMID 26295572` (`PMC4546427`, *PLoS One* 2015), `PMID 36577755` (`PMC9797573`, *Signal Transduct Target Ther* 2022 review), and `PMID 42436164` (`PMC13388672`, *Nature Communications* 2026, sole last/corresponding author).
- **`UNVERIFIABLE_NO_RAW_ARTIFACT`:** **`9`** (`4` PMCID XML-only + `5` non-PMCID paywalled). Neither accused nor acquitted.

## 3. Resolution of Candidate Plates

All **`24/24`** visually inspected plates (`C01`–`C24`) and all `5` remaining lower-ranked raw candidates (`C25`–`C29`, NCC ≤ `0.071` or inverted mask `-0.636`) were resolved as **`RETRACT_CLAIM_FP`**:
- **Journal chrome / text labels:** `C01` (`"Published online:"`), `C05`, `C08`, `C11`, `C14`, `C18`
- **Reused schematic icons:** `C04` (Transwell diagram), `C07`, `C09`, `C10`, `C13`, `C15`, `C17`, `C19`, `C20` (mouse icons)
- **Chart axes / panel templates:** `C02`, `C03`, `C06`, `C12`, `C16`, `C21`–`C24`

## 4. Files

- [summary.json](summary.json)
- [image_verdicts.json](image_verdicts.json)
- Candidate plates directory: [plates/](plates/)
