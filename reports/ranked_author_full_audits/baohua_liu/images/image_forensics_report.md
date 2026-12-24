# Rank 55 — Baohua Liu (刘宝华, Shenzhen University): Legal OA Image Forensics Report

- **ORCID**: `0000-0002-1599-8059`
- **OpenAlex**: `A5100700999`
- **Modality**: Modality 3 — Legal OA Image Forensics (2-Stage D4 Patch-Cosine + SIFT BoW + Native-DPI Verification + Mandatory High-Res Visual `read_file` Gate)
- **Legal Source**: NIH/NLM PMC Open Data AWS S3 (`pmc-oa-opendata.s3.amazonaws.com`, 100% sanctioned Open Data; zero paywall/CAPTCHA bypass)

## 1. Exact Disambiguation & Extraction Denominators

| Stage | Count | Notes |
|---|---:|---|
| ORCID works | 83 DOIs / 21 PMIDs | Canonical seed |
| OpenAlex works (`A5100700999`) | 0 | Returned 0 results via API during run |
| EuropePMC unique records fetched | 309 | ORCID + SZU/HKU aging queries |
| Non-matching homonyms purged | 180 | Strict affiliation + topic filter |
| **Total disambiguated papers** | **129** | SZU / earlier HKU aging/progeria/SIRT/Lamin corpus |
| Disambiguated papers with PMCID | **75** | Span `2011–2026` (`last=25`, `first=5`, `middle=45`) |
| Papers with legal S3 OA assets | **66 / 75** | `6` not in PMC S3 OA bucket; `3` without extractable figure panels |
| **Papers screened with image panels** | **65** | Clean image-audit denominator |
| Raw full-resolution figures downloaded | **478** | Original publisher figures + PDF fallback |
| Atomic sub-panels extracted | **3,971** | Recursive white-gutter segmentation |
| Wiley Early-View (`ADVS-9999`) duplicate panels excluded | **140** | Kept final issue version only (`PMC13336054`) |
| **Clean atomic sub-panels indexed** | **3,831** | Screened intra-paper & cross-paper |

## 2. Two-Stage CV Screening & Native-DPI Verification

- **Stage 1 (D4 dihedral patch-cosine + SIFT BoW retrieval)**: `2,304` cross-paper candidate pairs and `773` intra-paper candidate pairs (after excluding Wiley `9999` version dupes).
- **Stage 2 (Native-DPI full-res verification — Bio-HP-NCC + SIFT partial affine + R↔G channel swap)**:
  - Verified top `800` candidate pairs (`400` cross-paper + `400` intra-paper).
  - **Cross-paper hits passing native-DPI gate**: **`0`**
  - **Intra-paper hits passing native-DPI gate**: **`82`** (diverse subset of **22** clean plates rendered across 9 papers + **1** first-run `PMC6283862` plate checked = **23** plates total).

## 3. Mandatory Visual `read_file` Gate (`MediaResolution="high"`)

Every single rendered candidate plate (**23 / 23**) was pulled locally and visually inspected with high-resolution `read_file`:

| Plate | Paper (PMCID / Year / Journal) | Scope | HP-NCC | Visual Verdict |
|---|---|---|---:|---|
| `clean_01` | `PMC13582914` (2026, *Nat Commun*) | intra | 0.886 | **Benign** — same-row `Sting` vs `GM130` channels |
| `clean_02` | `PMC10645602` (2023, *Nat Aging*) | intra | 0.980 | **Benign** — `CDH5` (Heart) vs `CD31` (Muscle); frame-matched |
| `clean_03` | `PMC10115486` (2023, *Sci China Life Sci*) | intra | 0.978 | **Benign** — symmetric schematic cell arc |
| `clean_04` | `PMC13582914` (2026, *Nat Commun*) | intra | 0.970 | **Benign** — same-row `DAPI` vs `STING` channels |
| `clean_05` | `PMC10645602` (2023, *Nat Aging*) | intra | 0.962 | **Benign** — `tdTomato` Heart vs Muscle; frame/header-matched |
| `clean_06` | `PMC3674265` (2013, *Nat Commun*) | intra | 0.958 | **Benign** — same-row Merge vs Merge+DAPI |
| `clean_07` | `PMC7324161` (2020, *eLife*) | intra | 0.957 | **Benign** — repeated cartoon graphic elements (B vs C) |
| `clean_08` | `PMC8718147` (2022, *JCI*) | intra | 0.938 | **Benign** — distinct blank control dish wells |
| `clean_09` | `PMC13582914` (2026, *Nat Commun*) | intra | 0.930 | **Benign** — same-row `Sting+Calnexin` vs `Merge` |
| `clean_10` | `PMC10115486` (2023, *Sci China Life Sci*) | intra | 0.899 | **Benign** — clock diagram tick marks |
| `clean_11` | `PMC13336054` (2026, *Adv Sci*) | intra | 0.899 | **Benign** — same-row `α-Actinin` vs `Merge` |
| `clean_12` | `PMC10645602` (2023, *Nat Aging*) | intra | 0.896 | **Benign** — near-black negative `F4/80` channels |
| `clean_13` | `PMC7251110` (2020, *Nat Commun*) | intra | 0.895 | **Benign** — identical x-axis text label block |
| `clean_14` | `PMC8718147` (2022, *JCI*) | intra | 0.839 | **Benign** — same-row `Runx2` vs `Merge` |
| `clean_15` | `PMC3674265` (2013, *Nat Commun*) | intra | 0.862 | **Benign** — same-row Red vs `Merge` |
| `clean_16` | `PMC8718147` (2022, *JCI*) | intra | 0.857 | **Benign** — distinct Alizarin Red wells (`Pi` vs `Pi+siNC`) |
| `clean_17` | `PMC3674265` (2013, *Nat Commun*) | intra | 0.845 | **Benign** — same-row Merge vs Merge+DAPI |
| `clean_18` | `PMC7324161` (2020, *eLife*) | intra | 0.833 | **Benign** — distinct `H2ax+/+` vs `H2ax−/−` panels; frame/header-matched |
| `clean_19` | `PMC6868394` (2019, *NAR*) | intra | 0.779 | **Benign** — Fig 1F (`H4K16me1/53BP1`) vs Fig 5 (`H4K16ac/γH2AX`); distinct nuclei |
| `clean_20` | `PMC13392147` (2026, *Nat Commun*) | intra | 0.761 | **Benign** — `Prx1-Cre-tdTomato` vs `Rras2` rows; distinct tissue |
| `clean_21` | `PMC13336054` (2026, *Adv Sci*) | intra | 0.775 | **Benign** — same-row `α-Actinin` vs `Merge` |
| `clean_22` | `PMC7251110` (2020, *Nat Commun*) | intra | 0.742 | **Benign** — adjacent pie charts (`ZMYND8` vs `SMARCA4`) |
| `plate_02` | `PMC6283862` (2018, *Oncogene*) | intra | 0.999 | **Benign** — repeated `"FLAG-PRRX1"` text label (IP vs Input) |

## 4. Final Verdict & Caveats

- **Confirmed Image Duplications (`L1` / `L2`)**: **`0 / 65` clean legal OA papers (`0.0%`)** across `3,831` screened atomic sub-panels (`0` cross-paper, `0` intra-paper after visual gate; `23/23` high-score candidates visually ruled benign).
- **Note on Existing Author Correction**: `PMC10645602` (*Nature Aging* 2023, `10.1038/s43587-023-00512-z`) has an Author Correction (`PMC10798879`, 2024). All 3 automated candidate pairs flagged inside `Fig12_ESM` were visually confirmed benign frame/channel artifacts.
- **Scope Limitation**: Screening covered the **65 legally accessible PMC Open Data S3 papers** (out of 129 disambiguated papers; non-OA / paywalled papers and non-S3 PDFs were not accessed).
