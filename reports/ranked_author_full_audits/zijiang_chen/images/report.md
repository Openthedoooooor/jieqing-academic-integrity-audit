# Modality 3: Legal OA Image Forensics Report — Rank 92: Zi-Jiang Chen

- **Target**: Zi-Jiang Chen (Center for Reproductive Medicine, Shandong University)
- **ORCID**: `0000-0001-6637-6631`
- **OpenAlex**: `A5108064842`
- **Seed DOIs**: `10.1038/s41467-026-70932-z` (`PMC13187295`), `10.1038/s43587-025-00927-w` (`PMC12350179`)
- **Final Modality 3 Verdict**: **CLEAN (0 confirmed L1/L2 image duplications)**

## 1. Clean Career Corpus & Legal OA Harvest Denominators

| Metric | Count |
|---|---:|
| Clean ORCID/affiliation-disambiguated OA corpus papers | 207 |
| Purged unrelated homonyms | 13 |
| Legal OA papers harvested & screened | **130** |
| Native-resolution figures screened | **675** |
| Informative sub-panels extracted | **4,317** (3,573 photo/blot/IF) |
| Total pairs screened (RootSIFT + RANSAC affine) | **279,981** |
| — Intra-paper pairs checked | 133,772 |
| — Cross-paper photo pairs checked | 146,209 (**0 raw matches**) |
| Unique figure-pair geometric matches | 474 |
| Candidate plates visually verified locally (high-res) | **26** (Top 20 + 6 extra pre-Proofig/cross-fig/seed) |
| Confirmed L1 / L2 cross-condition duplications | **0 / 0** |

**Harvest Sources (100% legal OA, 0 CAPTCHA/Cloudflare bypasses)**:
- `aws_s3_pmc_oa_opendata` (`pmc-oa-opendata.s3.amazonaws.com`): 88 papers
- `nature_oa_static` (`media.springernature.com`): 31 papers
- `plos_oa` (`journals.plos.org`): 11 papers

**Seed DOI Coverage**:
- `10.1038/s41467-026-70932-z` (`PMC13187295`, *Nature Communications*, 2026, 6 figures): **CLEAN** — `Fig5` high-scoring intra-paper match visually verified as a legitimate FRAP time-lapse bleach/recovery series of the same nucleus (`verify_extra_47_PMC13187295.jpg`).
- `10.1038/s43587-025-00927-w` (`PMC12350179`, *Nature Aging*, 2025, 6 figures): **CLEAN** — 0 candidate matches.

## 2. Visual Verification Summary (26 / 26 Plates Cleared Benign)

All 26 shortlisted diagnostic plates (full context + aligned native ROI + Cyan/Red overlay + 4.5x Inferno diffmap + CLAHE micro-grain comparison) were inspected locally at high resolution:
- **EMBO Press S3 duplicate-numbering artifacts (5 plates)**: `PMC11549291` (`#01`–`#02`) and `PMC11251167` (`#03`–`#05`) where PMC S3 stores byte/pixel-identical duplicate whole-figure files under distinct `FigN_HTML.jpg` names (zero Inferno diffmap signal).
- **Split-channel fluorescence overlays of the same field (5 plates)**: `PMC12279960` (`#09`, `#11`), `PMC5833760` (`#12`), `PMC8195676` (`#16`), and `PMC7314539` (`#17`) — all verified as DAPI/Hoechst/Green single-channel vs Merge of the identical cell/tubule.
- **Shared vector plot axes/text labels/bar-chart templates (11 plates)**: `PMC13776581` (`#07`), `PMC10011383` (`#08`), `PMC13642358` (`#10`, `#13`), `PMC7040211` (`#14`), `PMC10329655` (`#18`–`#20`), `PMC5256277` (`#22`), `PMC5833760` (`#30`), and `PMC5685683` (`#31`). Every pair shows distinct underlying data values/bar heights.
- **Same-dataset omics/spatial visualizations (2 plates)**: `PMC13751297` (`#06`, spatial transcriptomics embryo section across distinct genes) and `PMC10300321` (`#32`, scRNA-seq UMAP embedding shown by cluster vs gene expression).
- **Repeated vector cartoon schematics (2 plates)**: `PMC11219934` (`#15`, PAIso-seq oocyte icon) and `PMC6242890` (`#48`, follicle schematic icon).
- **FRAP time-lapse series (1 plate)**: `PMC13187295` (`#47`, seed DOI *Nat Commun* 2026).

## 3. Operational Hygiene

- `0` server-home path leaks and `0` raw email addresses in `summary.json`, `image_verdicts.json`, and `report.md`.
- Bulky raw figure downloads (`extracted_figs/`, `verify_plates/`) deleted on R2 after syncing compact deliverables and verified plates locally.
