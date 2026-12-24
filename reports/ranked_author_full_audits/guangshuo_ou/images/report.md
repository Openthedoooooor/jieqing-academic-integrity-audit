# Modality 3 Image Forensics Report — Rank 102: Guangshuo Ou (`欧光朔`)

- **Institution**: Tsinghua University / Tsinghua-Peking Center for Life Sciences
- **ORCID**: `0000-0003-1512-7824` | **OpenAlex**: `A5084028363`
- **Seeds**: `10.1038/s41467-026-78399-8` (`PMID 43035471`, `PMC13771016`, 2026 *Nat Commun*, `last/corresponding`) and `10.1371/journal.pbio.3000369` (`PMID 31299042`, `PMC6655744`, 2019 *PLoS Biol*, `last/corresponding`) — **both legally harvested and screened at native resolution.**
- **Overall Verdict**: **`CLEAN`** (**0** confirmed `L1` image duplications, **0** confirmed `L2` image defects; **1** minor `L3` caption-transparency note on a reused `wild-type` reference control array).

## 1. Exact Clean Denominators & Era Split

| Metric | Count |
|---|---:|
| Total strictly disambiguated works (2004–2026) | **114** |
| Primary research articles with PMCID | **71** (+1 published erratum excluded) |
| **Legal AWS S3 OA papers harvested with native-DPI figures** | **50** (21 S3 unavailable) |
| Full native-DPI figures screened | **374** |
| Atomic sub-panels indexed / RootSIFT feature-valid | **2,227** / **2,107** |
| Intra-paper pairs checked | **67,975** |
| Cross-paper Stage-1 shortlisted pairs | **1,202** |
| Raw CV candidates (intra / cross) | **304** (289 / 15) |
| Deduplicated evidence plates rendered | **108** |
| Shortlisted plates visually verified locally (`MediaResolution=high`) | **22** (+2 native-res context crops) |

**Era Split**:
- PMCID primary research (`n=71`): `<=2020`: **29**, `2021`: **2**, `>=2022`: **40**
- Harvested S3 OA (`n=50`): `<=2020`: **12**, `2021`: **1**, `>=2022`: **37**

**Author Role Split (Harvested S3 OA, `n=50`)**: `last/corresponding`: **29**, `co-last/middle`: **11**, `middle`: **10**

## 2. Key Visual-Gate Outcomes (0% FP)

1. **Preprint ↔ Published Pairs (Benign)**: `PMC13319838` (2026 *Nat Commun*) ↔ `PMC12776066` (2025 bioRxiv); `PMC12667813` (2025 bioRxiv) ↔ `PMC13784607` (2026 *PLoS Genet*).
2. **Cross-Paper CV Candidate (`plate_11`)**: `PMC12663925` (2025 *PNAS*) ↔ `PMC11361732` (2024 *PLoS Biol*), `hp_ncc=0.8784` — **100% benign CV text-label FP** (`"OSM-3::GFP"` vs `"OSM-6::GFP"`).
3. **EMBO/Springer S3 Asset Numbering Collisions (`plate_13..32`)**: `PMC12635215` (*EMBO Rep* 2025), `PMC11876641` (*EMBO J* 2025), and `PMC11217292` (*EMBO J* 2024) all contain `hp_ncc=1.0` byte-for-byte duplicate entire composite figure assets resulting from Springer Nature's `Figure EV*` vs `Figure *` HTML asset numbering in PMC OA S3. Verified via JATS XML captions; **not** author reuse.
4. **Shared `wild-type` Reference Control (`L3` Note — `plate_33`)**: In `PMC11194586` (2024 *PNAS*, `10.1073/pnas.2321228121`, Crossref `updated-by=0`), **Fig. 2A col 1** and **Fig. 6B col 1** reuse the exact same *C. elegans* `wild-type` (`hsp-4p::GFP`) baseline array image (`hp_ncc=0.9069`, `raw_ncc=0.993`). Native-resolution context crops (`4717×3535` and `4164×3780`) confirmed **both** are labeled `wild-type`, while every mutant/rescue panel (including `osm-3(p802)`) is a distinct image.
5. **All Remaining Shortlisted Cross-Fig & Same-Fig Plates**: Confirmed benign (text labels, Rosetta energy heatmaps, stacked bar charts, QR/QL neuroblast lineage/migration schematics, declared time-lapse figure supplement in `PMC11245309`, distinct Western blots in `PMC12635215`, distinct dose-response curves in `PMC13784607`).

## 3. Existing Notices & Errata Tracked
- `PMID 40037706` (2025 *Nucleic Acids Res*, `ErratumIn 43006242`), `PMID 36180752` (2022 *Cell Regen*, `ErratumIn 36350425`), `PMID 32338401` (2020 *EMBO J*, `ErratumIn 33433002`), `PMID 16492809` (2006 *J Cell Biol*, `ErratumIn`), plus two bioRxiv preprint `UpdateIn` records (`41509278`→`42082483`, `41332585`→`43056352`).

## 4. Hygiene & Cleanup
- `home_path_leaks`: **0**
- `raw_emails`: **0**
- R2 bulky temp directories (`tmp_raw_figs`, `tmp_panels`, `tmp_xml`) deleted cleanly.
