# Modality 3: Legal OA Image Forensics — Rank 104: Guoliang Cui (崔国梁)

- **ORCID**: `0000-0001-5559-7957` | **OpenAlex**: `A5037980406` (note: OpenAlex returned HTTP 429 shared-IP limit; corpus anchored strictly via EuropePMC ORCID + PubMed `auid` + full-name/affiliation disambiguation)
- **Seeds**: `10.1038/s41467-024-50341-w` (`PMC11258287`, audited CLEAN); `10.1038/s42255-026-01462-7` (`PMID 41862754`, non-OA, no PMCID)
- **Final Result**: **CLEAN — `0` L1 / `0` L2 confirmed image anomalies across `6/6` (100.0%) legally harvestable CC-BY OA papers (`40` native figures, `287` atomic sub-panels, `16,744` CV pairs tested, `9/9` comparison plates visually inspected locally at high resolution).**

## 1. Corpus Denominator, Era Split & Authorship Roles

| Metric | All ORCID Records (`n=27`) | With PMCID (`n=13`) | S3 Legal OA Harvested (`n=6`) |
|---|---:|---:|---:|
| `DKFZ_Germany` | 13 | 5 | 3 |
| `USTC_China` | 7 | 3 | 2 |
| `Germany_China_collab` | 3 | 1 | 1 |
| `US_training` | 4 | 4 | 0 *(restricted author manuscripts)* |
| **Total** | **27** | **13** | **6** |

- **Authorship role split (all 27)**: `last=16`, `middle=7`, `first=4`.
- **Retractions / Corrections**: `0` retractions; `1` live Crossref-verified **Author Correction**: `10.1038/s41590-026-02755-5` (2026, `PMID 43064786`) updating `10.1038/s41590-023-01636-5` (`PMC10602850`, *Nature Immunology* 2023, `DKFZ_Germany`, `last`).

## 2. Harvested Legal OA Papers (`6/6` CLEAN)

| PMCID | DOI | Year | Journal | Era | Role | Figs | Panels | Crossref Status |
|---|---|---:|---|---|---|---:|---:|---|
| `PMC13493952` | `10.1038/s41467-026-75517-4` | 2026 | *Nature Communications* | `USTC_China` | `middle` | 6 | 110 | 0 updates / 0 retractions |
| `PMC11258287` *(seed)* | `10.1038/s41467-024-50341-w` | 2024 | *Nature Communications* | `Germany_China_collab` | `last` | 7 | 18 | 0 updates / 0 retractions |
| `PMC10602850` | `10.1038/s41590-023-01636-5` | 2023 | *Nature Immunology* | `DKFZ_Germany` | `last` | 15 | 137 | 1 Author Correction (`10.1038/s41590-026-02755-5`) |
| `PMC9724228` | `10.20892/j.issn.2095-3941.2022.0381` | 2022 | *Cancer Biol Med* | `DKFZ_Germany` | `last` | 2 | 4 | 0 updates / 0 retractions |
| `PMC7292629` | `10.1126/sciadv.aba3458` | 2020 | *Science Advances* | `DKFZ_Germany` | `last` | 6 | 6 | 0 updates / 0 retractions |
| `PMC3492795` | `10.7150/ijbs.4575` | 2012 | *Int J Biol Sci* | `USTC_China` | `middle` | 4 | 12 | 0 updates / 0 retractions |

The remaining `7/13` PMCIDs (`PMC9273026`, `PMC6531359`, `PMC5703224`, `PMC4567953`, `PMC4704440`, `PMC4270830`, `PMC3026720`) are restricted-license Author Manuscripts in *Cell*, *Immunity*, *Sci Transl Med*, and *JCI* (2011) with no image archives in the public CC-BY AWS S3 bucket (`pmc-oa-opendata`).

## 3. Mandatory Local High-Res Visual Gate (`9/9` Plates Rejected as Benign FPs)

- **CV screening**: `285/287` panels with SIFT features -> `16,744` pairs tested -> `26` raw alerts above threshold (`0` cross-paper, `1` intra-paper cross-figure, `25` intra-paper same-figure).
- **Local `read_file` high-resolution inspection**:
  - `plate_01` (`PMC7292629`, Fig. 3 vs Fig. 4): **Flow cytometry gating templates** — distinct cell clouds and quadrant percentages.
  - `plate_02` (`PMC10602850`, Extended Data Fig. 8): **Repeated mouse tumor cartoon schematic**.
  - `plate_03`, `plate_04`, `plate_08` (`PMC13493952`, Fig. 1): **Repeated y-axis labels and cluster legend text**.
  - `plate_05`, `plate_06`, `plate_07`, `plate_09` (`PMC10602850`, Extended Data Fig. 9): **Distinct bar+dot plots** sharing `2ΔCt (input - IP)` axis template with visibly different data points and error bars.

## 4. Hygiene & Cleanup
- Bulky temporary downloads/panels/XML on R2 deleted; remote directory trimmed to `1.8M`.
- Verified `0` server home-directory path leaks and `0` raw email addresses across synced JSON/MD deliverables.
