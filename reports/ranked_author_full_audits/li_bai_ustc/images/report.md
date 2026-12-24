# Modality 3 Legal OA Image Forensics Report — Rank 117: Li Bai (`白丽`, USTC / formerly UChicago)

- **ORCID**: `0000-0002-9028-1920`
- **OpenAlex**: `A5017258526`
- **Seeds**: `10.1038/s41467-020-14332-x` (`PMC6978340`, 2020), `10.1038/s41467-024-45208-z` (`PMC10853287`, 2024)
- **Overall Verdict**: **CLEAN (`24/24 = 100.0% CLEAN`, 0 confirmed `L1` / `L2` image duplications)**

## 1. Corpus Disambiguation, Homonym Firewall & Era Split

- **Total verified papers**: **56** (2007–2026)
- **Purged homonyms**: **182** (non-USTC / non-UChicago / unrelated `Li Bai` records excluded via strict affiliation + immunology/iNKT/CD1d topic firewall)
- **Era split (all 56 verified papers)**:
  - `USTC_China`: 46
  - `UChicago_US`: 6
  - `US_China_collab`: 4
- **Authorship roles (all 56 verified papers)**:
  - `corresponding_last`: 21
  - `co_corresponding`: 2
  - `first`: 4
  - `middle`: 29

## 2. Legal OA Figure Harvesting Denominators

- **Legal OA candidate targets** (valid PMCID or `10.1038/` OA DOI): **33**
- **Papers harvested with high-res legal OA figures**: **24 / 33**
  - AWS S3 `pmc-oa-opendata.s3.amazonaws.com`: **15 papers**
  - Legal HTTP-200 PMC CDN HTML fallback: **9 papers**
  - Blocked/anti-bot gates halted (never bypassed): `PMC3875342`, `PMC3966715`
- **Total high-res figures harvested**: **168** (`165` usable after blank/tiny filtering)
- **Era split of 24 visually audited papers**:
  - `USTC_China`: 16
  - `UChicago_US`: 6
  - `US_China_collab`: 2

## 3. Two-Stage CV Screen & Mandatory Local Visual Gate (0% FP)

- **Pipeline**: RootSIFT + RANSAC (affine/rigid + flip/rotation) + Bio-HP-NCC (`OMP_NUM_THREADS=4`, 4 workers on R2) across intra-figure self-panels, intra-paper cross-figure pairs, and all cross-paper pairs.
- **Automated candidates**: **25 total** (`14` intra-figure, `11` intra-paper, `0` cross-paper)
- **High-res comparison plates rendered & visually inspected locally (`read_file`, `MediaResolution="high"`)**: **19 / 19**
- **Confirmed genuine cross-condition raster duplications**: **0**
- **Visual FP breakdown (all 19 plates verified benign)**:
  - `S3_DUPLICATE_DEPOSIT`: 3 (`PMC7192838` Fig. 1/3/4 deposited twice in S3 bucket)
  - `AXIS_LABEL_TEXT`: 5 (`PMC5670109`, `PMC4304831`, `PMC4248284`)
  - `GRAPH_TEMPLATE`: 4 (`PMC6199378`, `PMC3311697`, `PMC5544706`, `PMC5670109`)
  - `LEGEND_BOX_REUSE` / `LEGEND_TEXT_SUBSTRING`: 3 (`PMC4248284`, `PMC6199378`, `PMC4304831`)
  - `FLOW_CYTOMETRY_TEMPLATE`: 2 (`PMC5099575`, `PMC3311697`)
  - `LAYOUT_TEMPLATE`: 1 (`PMC9892639`)
  - `SELF_OVERLAP_SAME_STRIP`: 1 (`PMC2118556` Fig. 3A horizontal shift self-match on the same RT-PCR strip; distinct `mttp` and `gapdh` bands verified in 5x Inferno diffmap)

## 4. Live Crossref Notice Check

- **DOIs checked**: **24 / 24**
- **Retractions**: **0**
- **Existing Errata**: **1**
  - `10.1038/ncomms13839` (`PMC5227332`, 2017, `USTC_China`, `middle` author) — Erratum `10.1038/ncomms15265` (2017-04-06)

## 5. Hygiene & Cleanup

- Bulky temporary `figures/` directory on R2 was deleted.
- Automated scan confirmed `0` server home-directory path leaks and `0` raw email addresses across all synced JSON/MD deliverables.
