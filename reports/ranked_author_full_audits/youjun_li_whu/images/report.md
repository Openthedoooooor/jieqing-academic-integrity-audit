# Modality 3: Legal OA Image Forensics Report
**Author:** Youjun Li (李友军, Wuhan University — College of Life Sciences / Medical Research Institute / Zhongnan Hospital)  
**Rank:** 137 (`overall_rank 139`) | **ORCID:** `0000-0003-0133-1277` | **OpenAlex:** `A5079847742`  
**Seeds:** `10.1002/advs.202403629` (`PMC11578309`), `10.1038/s41467-024-50138-x` (`PMC11239938`)

## 1. Executive Summary
- **Overall Status:** **CLEAN in audited legal OA scope** (`0` L1, `0` L2, `0` L3 confirmed image integrity findings; `0%` false positives after mandatory local high-res `read_file` visual verification + JATS caption checks).
- **Crossref Notice Check:** `44/44` verified DOIs checked — `0` retractions, `0` expressions of concern, `1` historical **2007 PNAS correction** (`10.1073/pnas.0702407104`) on middle-author Pittsburgh-era paper `10.1073/pnas.0610163104` (PMID `17360671`).

## 2. Strict Homonym Firewall & Clean Denominators
Queried ORCID `0000-0003-0133-1277`, OpenAlex `A5079847742`, and PubMed ESearch (`"Li, Youjun"[Author] OR "Li, You-Jun"[Author]`), inspecting **158** candidate PubMed XML records:
- **Verified papers:** **44** (`31` pre-2022, `13` 2022–2026; `30` last/corr, `14` middle)
  - Acceptance rules: `whu_target_aff` (26), `pittsburgh_prior_era` (5), `pubmed_xml_orcid` (4), `pittsburgh_pre2014_shared_aff` (3), `orcid_record_doi` (3), `seed_doi` (2), `whu_shared_aff_domain` (1).
- **Rejected homonyms/unverified:** **114** (`75` other-institution explicit affiliation, `22` missing unverified affiliation, `17` non-WHU explicit affiliation).
- **Legal OA PMCID corpus targeted:** **28** (`18` pre-2022, `10` 2022–2026; `16` last/corr, `12` middle).
- **AWS S3 `pmc-oa-opendata` figures harvested:** **17/28** papers (**111** native figures, **535** subpanels; `8` pre-2022, `9` 2022–2026; `10` last/corr, `7` middle). The remaining `11/28` PMCIDs were unavailable in the AWS S3 open-data bucket (e.g., author-manuscript / closed-PDF deposits).

## 3. 2-Stage CV Screening & Mandatory Visual Gate
- **Features extracted:** `517` of `535` subpanels (`18` skipped as low-texture).
- **Pairs screened:** `11,095` intra-paper pairs (exhaustive) + `133,386` cross-paper Stage-1 pairs (`192` passed to Stage-2 RootSIFT/RANSAC/Bio-HP-NCC).
- **CV candidates:** `46` total (`41` `intra_figure`, `5` `intra_paper_cross_fig`, **`0` cross-paper**).
- **Visual verification:** All **26/26** rendered comparison plates (`plates/plate_01_*.jpg` – `plate_26_*.jpg`, all <= 200 KB) plus full-figure overview `plates/check_PMC5039385_fig3.jpg` were inspected locally at `MediaResolution="high"`.
  - **26/26 cleared as `BENIGN_FP`:**
    - `PMC9422141` (`plate_01`): Review schematic module intentionally reused across Fig 3 and Fig 4.
    - `PMC8855812` (`plate_02`, `03`, `05`): Distinct gut-microbiome Z-score heatmaps sharing taxonomy labels.
    - `PMC2876040` (`plate_04`, `06`–`11`, `22`): Legitimate single-channel vs merged IF views (`s001`) and distinct bar charts (`g001/g005`, `s003`).
    - `PMC5039385` (`plate_15`, `23`–`25`, plus `check_PMC5039385_fig3.jpg`): Middle-author live time-lapse imaging series (`t=0, 10, 20, 40 min`) of the same cell per JATS caption.
    - `PMC6109048` (`plate_12`, `17`, `19`): Distinct IF experiments, distinct Western blots, and distinct xenograft mouse cohorts.
    - `PMC10353994` (`plate_13`, `14`, `18`): Distinct Annexin V/7-AAD FACS plots.
    - `PMC5550856` (`plate_16`), `PMC5562309` (`plate_20`), `PMC5924753` (`plate_21`), `PMC4941324` (`plate_26`): Distinct bar charts, Venn diagrams, and growth curves.

## 4. Scope Limitations
- Non-OA papers (`16/44` without PMCID) and `11/28` PMCIDs absent from the AWS S3 `pmc-oa-opendata` bucket were outside legal OA S3 image screening.
