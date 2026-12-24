# Modality 3 Legal OA Image Forensics Report — Rank 124: Shujuan Liu (`刘淑娟`)

- **Affiliation**: Department of Obstetrics & Gynecology, Xijing Hospital, Fourth Military Medical University / Air Force Medical University (Xi'an, China)
- **ORCID**: `0000-0003-0211-627X` | **OpenAlex**: `A5100740506`
- **Seeds**: `10.1038/s41419-019-2221-x` (`PMC6957524`, 2020 *Cell Death & Disease*) & `10.1038/s41419-024-07311-3` (`PMC11668853`, 2024 *Cell Death & Disease*)
- **Overall Verdict**: **CLEAN (`0` confirmed `L1`/`L2`/`L3` duplications, `0%` FP)**
- **Crossref Retraction/Erratum Notices**: `0` across all 23 PMCID papers

## 1. Strict Homonym Firewall & Clean Denominators
- **Verified corpus**: `45` papers (`pre-2022`: `27`, `2022–2026`: `17`, `unknown`: `1`; `last/corr`: `14`).
- **Rejected PubMed homonyms**: **`8`** unrelated `Shujuan Liu` records purged (e.g., China Astronaut Research and Training Center space medicine miRNA-214 papers, electroacupuncture, Lhermitte-Duclos neuroimages, missing-affiliation homonyms).
- **Excluded Royal Society reviewer lists**: `2` (`PMC7115178` *Reviewers in 2019*, `PMC8059578` *Reviewers in 2020*) — not authored articles (`0` figures anyway).
- **Clean authored PMCID denominator**: **`21`** (`pre-2022`: `11`, `2022–2026`: `10`; `last/corr`: `9`, `middle`: `11`, `first`: `1`).
- *Note*: OpenAlex `A5100740506` returned HTTP `429` during bulk enrichment (shared rate limit); initial probe confirmed `A5100740506` mixes Xijing Hospital with unrelated homonyms (CAAS Crop Sciences, Jinan Univ, SMMU, Wuhan Union). All kept papers are strictly verified via ORCID `0000-0003-0211-627X`, PubMed EFetch XML, and EuropePMC.

## 2. AWS S3 Legal OA Harvest & 2-Stage CV Screening (R2)
- **Papers harvested (`s3_native_figs`)**: `16` / `23` (including **BOTH** *Cell Death & Disease* seeds: `PMC6957524` = `10` figs / `92` panels; `PMC11668853` = `7` figs / `45` panels)
- **Total native figures / panels**: **`107` native figures**, **`442` extracted panels** (`441` feature-extracted, `1` skipped low-texture)
- **Pairs screened**: `9,476` intra-paper pairs + `97,020` Stage-1 cross-paper pairs (`170` Stage-2 checked)
- **CV candidates**: `72` (`64` `intra_figure`, `8` `intra_paper_cross_fig`, **`0` cross-paper**)

## 3. Mandatory High-Res `read_file` Visual Gate (`20` Plates Inspected)
Every single one of the **`8` `intra_paper_cross_fig` hits**, `10` representative/wet-lab `intra_figure` hits, and **`3` native-resolution verification plates** (`PMC7086264` Fig 3 vs Fig 5 Western blot; `PMC6957524` Fig 3 & Fig 2 Western blots) were inspected locally with `read_file(MediaResolution="high")`:
- **`0` confirmed `L1`/`L2`/`L3` duplications**.
- All `20` inspected candidates were verified false positives explained by shared text headers (`Ctrl`, `TGF-β1`), chart/axis/ROC/table templates, panel-splitter overlap, distinct cell lines (`A2780` vs `ES2`, `HEY` vs `OVCAR3`), serial/different histological stains (`H.E.` vs `APN` / `Sirius red`), or legitimate same-experiment control blot reuse within the same figure (`PMC7086264` Fig 5A/5C & Fig 5B/5D).

### Minor Non-Integrity Copyediting Typos Noted (Not Integrity Flags)
1. `PMC7821038` (`10.1016/j.tranon.2021.101023`) Fig 3 y-axis typo: `expressioon`.
2. `PMC10775184` (`10.1002/ctm2.1523`) Fig 2A legend typo: `mtCTR` repeated instead of `mtCDR`.

## 4. Key Plates Synced Locally
All `26` CV plates + `3` native verification plates are stored in `plates/` (each `<=200 KB`).
