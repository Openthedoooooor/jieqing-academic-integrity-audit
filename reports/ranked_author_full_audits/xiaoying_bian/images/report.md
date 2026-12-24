# Full-Career Legal OA Image Forensics Audit — R50 Xiaoying Bian (卞小莹)

- **Target**: Xiaoying Bian (`ORCID 0000-0002-1356-3211`, `OpenAlex A5036716997`)
- **Affiliation**: State Key Laboratory of Microbial Technology, Shandong University (prior: Helmholtz Institute for Pharmaceutical Research Saarland / HIPS, Saarland University, Rolf Müller lab)
- **Batch**: Batch 10 #5 (R50)
- **Final Image Verdicts**: **0 confirmed L1**, **0 confirmed L2** (32/32 rendered plates visually inspected and rejected as false positives / legitimate templates).

## 1. Corpus Disambiguation & Legal OA Coverage

| Metric | Count | Notes |
| --- | ---: | --- |
| Raw records merged | 542 | ORCID (97) + EuropePMC (272) + PubMed (173); OpenAlex returned HTTP 429 (shared IP budget exhausted) |
| Unique before purge | 200 | Deduplicated by DOI → PMID → PMCID → normalized title |
| Initial purged homonyms | 86 | Strict affiliation/collaborator/topic filtering |
| Post-inspection purged homonyms | 3 | `10.3389/fnmol.2022.822129`, `10.3389/fped.2021.800677`, `10.1002/jsfa.11645` (flagged during plate inspection) |
| **Clean identity-pinned corpus** | **111** | 114 raw pipeline papers minus 3 post-inspection homonyms |
| Papers with PMCID / flagged OA | 44 | 113 with DOI, 102 with PMID, 0 flagged retracted |
| **OA harvested (S3 native PMCID)** | **41** (38 verified identity) | Direct AWS S3 `pmc-oa-opendata` native figures; **93.2% of PMCIDs** |
| Paywalled / HTTP 403 | 3 | Strictly respected; no bypass attempted |
| Non-OA skipped | 70 | Subscription papers outside legal OA scope |

## 2. Extraction & Bounded Matching Summary

- **Panels extracted**: **792** total (**244** native S3 figures + **548** atomic sub-panels) across 41 S3-harvested papers.
- **Intra-paper matching**: Exhaustive (`IoA < 0.35`, skipping parent/child overlaps; **0** papers exceeded 250 panels), **10,022** pairs verified.
- **Cross-paper matching**: BoVW (`k=256`) + pHash shortlist (`3,817` raw → **`K=2,000`** capped), **2,000** pairs verified.
- **Candidate hits**: 1,312 raw → 452 deduplicated root pairs (369 intra, 83 cross, 193 photo-like).
- **Zero high-score unrendered misses**: Verified `0` unrendered exact-SHA or high-confidence photographic candidates (`inliers >= 50`, `NCC >= 0.90`, `photo >= 0.50`) outside the 32 rendered plates.
- **Rendered plates**: **32** compact side-by-side + Inferno diffmap JPEG plates (**2.187 MB** total).

## 3. Visual Adjudication Outcome (32/32 Plates Inspected)

Every rendered plate was visually inspected via `read_file` with strict 0% false-positive discipline:
- **Plates #01–#12 (Cross-paper)**: All 12 were degenerate SIFT affine matches (`NCC=0.000`) between completely unrelated micrographs, agarose gels, chemical structures, bar charts, or docking renders. (Visual inspection also surfaced and purged 3 `X./Z. Bian` homonyms: `P044`, `P054`, `P065`.)
- **Plates #13–#32 (Intra-paper)**: All 20 were legitimate figures/templates: comparative COG bar charts (`P021`), BGC/gene-cluster arrow diagrams (`P021`, `P056`), plasmid backbone schematics (`P005`), CRISPR locus diagrams (`P005`), distinct flow cytometry plots (`P021`), antibiotic disk-diffusion plates with clearly different inhibition halos (`P046`), sequence-similarity/clustering heatmaps (`P026`), explicitly repeated labeled control bars `H7029-1`/`H7029-2` (`P070`), Fresh Weight vs. Shoot Fresh Weight bar charts (`P073`), and legitimate multi-channel fluorescence splits (`P044`, homonym).

Detailed plate-by-plate verdicts are recorded in [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xiaoying_bian/images/image_verdicts.json).
