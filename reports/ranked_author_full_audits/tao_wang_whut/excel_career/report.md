# Modality 1 Audit Report — Rank 125: Tao Wang (Wuhan University of Technology)

## 1. Identity & Homonym Firewall
- **PI**: **Tao Wang** (prompt-supplied CJK name `王涛`; no CJK string present in public ORCID or PMC XML records)
- **ORCID**: `0000-0002-5887-534X` (ResearcherID: `G-6241-2011`, OpenAlex: `A5100453558`)
- **Current Affiliation**: Professor, **School of Materials Science and Engineering, Wuhan University of Technology (WHUT)** (2015–present)
- **Prior Career (from ORCID)**:
  - PhD, Physics, University of Surrey (2005–2009)
  - Post-doc research associate, Physics, University of Surrey (2009)
  - Post-doc research associate, Physics and Astronomy, University of Sheffield (2009–2015)
- **Domain**: Organic solar cells (OSCs) / organic photovoltaics (OPVs), perovskite solar cells, polymer thin-film morphology & photophysics
- **Homonym Firewall**: Anchored strictly on ORCID `0000-0002-5887-534X` plus exact full-name (`Tao Wang`) + WHUT affiliation + domain/co-author verification in EuropePMC/PubMed (`1` non-domain homonym rejected).

## 2. Full-Career Corpus Summary
- **Total verified papers**: **201** (`2004-2026`)
- **Source split**: ORCID `192`, EuropePMC net-new verified `9`
- **Crossref enriched**: **`197/201`** (`98.0%`)
- **Indexed coverage**: `57` with PMID, `12` with OA PMCID (materials/chemistry PIs publish primarily in Wiley/ACS/RSC/Elsevier venues outside PubMed)
- **Era breakdown**:
  - `pre_2010_Surrey_PhD_earlier`: `13`
  - `2010_2014_Sheffield_Postdoc`: `21`
  - `2015_2026_WHUT_Professor`: `167`
- **Author role breakdown** (Crossref + PMC XML `corresp` confirmation where available):
  - `{"middle": 40, "last": 104, "penultimate_or_co_last": 28, "corresponding_last": 3, "unknown": 6, "co_corresponding": 2, "first": 18}`

## 3. Official Retraction / Correction Notices
- **Retractions**: **`0`**
- **Expressions of Concern**: **`0`**
- **Corrections / Errata**: **`1`**
  - `10.1039/c9ta07238a` (*Journal of Materials Chemistry A*, 2019) — *"An effective surface modification strategy with high reproducibility for simultaneously improving efficiency and stability of inverted MA-free perovskite solar cells"* → **Correction** `10.1039/d0ta90011g` (`2020-01-15`, Crossref `updated-by`).

## 4. Legal OA Source Data Excel OOXML Forensics
- **Access Channel & Transparency**:
  - All `8` `10.1038/*` article pages on `www.nature.com` returned **HTTP 503 (`Backend is unhealthy`)**; no CAPTCHA or anti-bot gate was bypassed.
  - Both *Nature Communications* seed Source Data Excel workbooks and companion ZIP archive were legally retrieved via **AWS S3 `pmc-oa-opendata.s3.amazonaws.com`**.
  - Across the `10` other OA PMCIDs (`PMC12648560`, `PMC8748545`, `PMC7610334`, `PMC5431063`, `PMC4989462`, `PMC4746663`, `PMC13337997`, `PMC10724388`, `PMC6096983`, `PMC7229212`), zero `.xlsx/.xls/.zip` Source Data files were listed in PMC OA XML.
- **Clean Denominator**: **`0/2 = 0.0% CLEAN`** (`2` Priority Investigation — reconciled 2026-12-24 via verbatim R2 AWS S3 cell-level verification against `C226`, `C235`, and `live_unique_l1_papers_master.csv`)

| Seed | DOI | PMCID | Workbook | Sheets | `workbook_total_formulas` | Comments | Verdict | Key Reconciled Evidence (Verbatim R2 Verification) |
|---|---|---|---|---:|---:|---:|---|---|
| Seed 1 | `10.1038/s41467-023-42071-2` | `PMC10562425` | `41467_2023_42071_MOESM4_ESM.xlsx` | 25 | 0 | 0 | **PRIORITY_INVESTIGATION** | **`Supplementary Fig. 15`** (`R1` M=`'electron mobility'`, `0` formulas): **`93/93` cells (`31/31` rows × `3` cols)** bit-for-bit identical (`max \|Δ\| = 0.0`) between distinct acceptors **`PM6/C5-16` & `PM6+INMB-F/C5-16` (`M3:O33`)** and **`PM6/L8-BO` & `PM6+INMB-F/L8-BO` (`P3:R33`)** (e.g., R3 `[4.50052, 1.98996, 2.22426]`, R18 `[3.00028, 1.57415, 1.77837]`, R33 `[1.5001, 1.04565, 1.1834]`). Earlier general scan cleared `Supp. Fig. 11/16` x-axes and `Fig. 2/4` reference curves but missed cross-material SCLC columns on `Supp. Fig. 15`. |
| Seed 2 | `10.1038/s41467-024-51359-w` | `PMC11316771` | `41467_2024_51359_MOESM6_ESM.xlsx` | 25 | 0 | 0 | **PRIORITY_INVESTIGATION** | **`Supplementary Fig. 10`** (electron mobility SCLC curves, SI p.7 visually verified, `0` formulas): non-adjacent columns **`F` (`'L8-BO'`)** and **`H` (`'L8-BO + 20% L8-ThCl'`)** satisfy **`H/F = 1.400000`** across **`61/61` rows** (`median=1.400000`, `mean=1.399968`, `std=2.551e-04`, `min=1.398010`, `max=1.400033`; e.g., R3 `0.0866→0.12124`, R4 `0.13055→0.18277`, R60 `2.75435→3.85609`, non-monotonic tick R61→R62 `2.74916→2.79246` scaled to `3.84883→3.90945`). Companion `41467_2024_51359_MOESM4_ESM.zip` contained only `8` GROMACS `.gro` MD files + `dft-coordinates.txt` (`0` Excel files). Earlier general scan missed this non-adjacent `1.400000×` ratio pair. |

*Privacy note*: `docProps/core.xml` third-party creator/modifier usernames are withheld; automated container flags confirmed `openpyxl=False` and `openai_container=False` for both workbooks.
