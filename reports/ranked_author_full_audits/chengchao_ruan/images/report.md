# Rank 98: Cheng-Chao Ruan (`阮承超`) — Modality 3 Legal OA Image Forensics Report

- **ORCID**: `0000-0001-5229-9428` | **OpenAlex**: `A5005379148`
- **Affiliations**: Department of Physiology and Pathophysiology, School of Basic Medical Sciences, Fudan University; formerly Shanghai Institute of Hypertension, Ruijin Hospital, SJTU (Ping-Jin Gao lab)
- **Seed DOIs**: `10.1038/s41467-024-46357-x` (`PMC10914760`), `10.1038/s41590-026-02454-1`
- **Verdict**: **CLEAN (`23/23 = 100.0% CLEAN` — `0` confirmed image duplications, `0` manipulated panels)**

## 1. Clean Denominators & Harvest Provenance
- **Clean career corpus assembled**: `53` papers (`28` with PMCID; EuropePMC ORCID + strict name/affiliation + PubMed E-utilities augmentation; OpenAlex returned HTTP 429 during collection).
- **Legal OA papers harvested & screened**: `23` papers / `147` figures / `1,024` segmented photo, blot, IF, and chart panels:
  - AWS S3 `pmc-oa-opendata` (direct per-figure keys): `22` papers
  - Legal HTTP-200 Nature OA article figure URLs (`10.1038/s41590-026-02454-1`): `1` paper
- **Shared-with-R66 (`Yan Lu`) vs Independent Breakdown**:
  - `shared_with_R66_Yan_Lu = true`: `1` screened (`10.1038/s41590-026-02454-1`, 2026, `last_senior`, `Both_Fudan_Ruijin`) — **CLEAN**
  - `shared_with_R66_Yan_Lu = false` (independent): `22` screened — **ALL CLEAN**
- **Institution Era Breakdown (Screened OA Corpus)**:
  - `Fudan_Univ`: `11` (+ `1` `Fudan_Univ_inferred_by_year`)
  - `Ruijin_SJTU`: `8` (including 2016 *Oncotarget* `PMC5356522` & 2021 *JEM* `PMC8273546`)
  - `Both_Fudan_Ruijin`: `3`

## 2. Two-Stage CV Screening & Mandatory Local Visual Gate
All CV computation ran remotely on R2 (`OMP_NUM_THREADS=4`, 4 workers):
- **Pass 1 (Full intra- + cross-paper RootSIFT + RANSAC + Bio-HP-NCC + ECC)**:
  - Intra-paper pairs checked: `30,741` -> `2,240` Stage-1 hits
  - Cross-paper pairs prefiltered: `1,350` -> `0` Stage-1 hits
  - Stage-2 native-DPI verified: top `80` (`25` plates rendered)
- **Pass 2 (Exhaustive cross-figure + priority-era sweep covering R66-shared, seeds, and pre-2022 `Ruijin_SJTU`)**:
  - Cross-figure pairs checked: `26,297` + priority same-figure pairs: `2,235` -> `2,014` Stage-1 hits
  - Stage-2 high-confidence shortlisted: `15` (`12` plates rendered)
- **Mandatory Local High-Resolution Visual Gate (`read_file`, `MediaResolution="high"`)**:
  - `15` distinct comparison plates visually inspected locally across `PMC13664892`, `PMC13026631`, `PMC13619604`, `PMC9602750`, `PMC9375493`, `PMC8335869`, `PMC8273546`, `PMC8242582`, and `PMC5356522`.
  - **Every single inspected candidate (`15/15`) was confirmed benign** (split-channel IF overlays, identical label/border layout templates, or vector bar/line charts with distinct data and significance markers).

## 3. Live Crossref Notice Check (Seed DOIs)
- `10.1038/s41467-024-46357-x`: Existing publisher **Correction** (`10.1038/s41467-024-49969-5`, published 2024-07-03); **no retraction**, and `0` image duplications detected in `PMC10914760`.
- `10.1038/s41590-026-02454-1`: `0` Crossref update/correction/retraction notices.

## 4. Hygiene & Cleanup
- `0` home-directory path leaks and `0` raw email addresses across `summary.json`, `image_verdicts.json`, and `report.md`.
- Raw downloaded figures (`32M`) and temporary plate directories deleted from R2 after syncing compact deliverables and verified plates locally.
