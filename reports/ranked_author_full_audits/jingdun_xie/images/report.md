# Modality 3: Legal OA Image Forensics — Rank 112: Jingdun Xie (谢敬敦)

- **Affiliation**: Department of Anesthesiology, Sun Yat-sen University Cancer Center (SYSUCC)
- **Identifiers**: ORCID `0000-0002-3820-8435` | OpenAlex `A5077405152`
- **Seeds**: `10.1038/s41467-026-72932-5` (`PMC13376396`, *last/corr*) | `10.1172/jci174847` (`PMC10940092`, *last/corr*)
- **Overall Verdict**: **CLEAN** (`0` confirmed `L1` hits, `0` confirmed `L2` hits; **`31/31 = 100.0% CLEAN`** among legal OA image-bearing papers)

## 1. Corpus & Legal OA Harvest Denominators

| Metric | Value |
|---|---:|
| Disambiguated publications discovered (ORCID + OpenAlex + EuropePMC) | `49` |
| Purged homonyms | `0` |
| Papers with PMCID | `36` |
| Legal OA papers harvested (`pmc-oa-opendata.s3.amazonaws.com` `s3_direct`) | `31` |
| Total raw image files downloaded | `209` |
| Total images indexed in 2-stage CV (≥120 px, non-blank) | `206` |
| Cross-paper shortlisted pairs checked (full SIFT+RANSAC) | `180` |
| Cross-paper CV hits | `0` |
| Intra-image / intra-paper / HFlip CV candidates | `15` |
| High-resolution comparison plates rendered & visually inspected locally | `15 / 15` |
| Confirmed cross-condition raster duplications (`L1` / `L2`) | **`0` / `0`** |
| Benign FP traps rejected at local visual gate | `15 / 15` |

## 2. Live Crossref Notice Verification

- **`10.1038/s41467-026-72932-5`** (Seed 1, *Nat Commun* 2026, `PMC13376396`, `last_or_corr`): Unretracted, `updated-by: 0`, `10` images scanned → **CLEAN** (`3` schematic-template FP traps rejected).
- **`10.1172/jci174847`** (Seed 2, *JCI* 2024, `PMC10940092`, `last_or_corr`): Unretracted, `updated-by: 0`, `11` images scanned → **CLEAN** (`1` split-channel IF FP trap rejected).
- **`10.1038/s42003-025-08552-4`** (`PMC12297221`, `middle`): Live Crossref confirms `Publisher Correction` linked to **`10.1038/s42003-025-08119-3`** (`PMC12065900`, `middle`, `updated-by: 1`, `7` OA images scanned, `0` CV candidates).
- Retractions in corpus: **`0`**.

## 3. Visual Gate Summary (15/15 Rejected as Benign FP Traps)

All `15` CV candidates rendered in `plates/*.jpg` were inspected locally at `MediaResolution="high"` via `read_file`:
- **7 Split-channel IF overlay traps**: `cand_01` (`PMC8426644`), `cand_02` (`PMC10787837`), `cand_03` (`PMC10940092`), `cand_04` (`PMC11791951`), `cand_05` (`PMC10418641`), `cand_06` (`PMC9617371`), `cand_07` (`PMC10418641`).
- **4 Experimental workflow / icon schematic templates**: `cand_08`, `cand_09`, `cand_14` (`PMC13376396` Seed 1), `cand_13` (`PMC13464479`).
- **4 Bar-chart / legend / flowchart template traps**: `cand_10` (`PMC11488646`), `cand_11` (`PMC9626798`), `cand_12` (`PMC13741537`), `cand_15` (`PMC12002127`).

Full per-plate verdicts are stored in [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jingdun_xie/images/image_verdicts.json) and machine-readable metrics in [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jingdun_xie/images/summary.json).

## 4. Hygiene & Cleanup

- Local deliverables contain `0` server home-directory path leaks and `0` raw email addresses.
- Temporary raw image downloads (`raw_imgs/`) on R2 were deleted after syncing the compact deliverables and comparison plates.
