# Full-Career Legal OA Image Forensics Audit — Bo Zhong (钟波)

**Target**: Bo Zhong (钟波), Wuhan University (Medical Research Institute / College of Life Sciences / Zhongnan Hospital / Renmin Hospital; formerly UT MD Anderson Cancer Center)  
**Identifiers**: ORCID `0000-0002-3832-2895` | OpenAlex `A5000618507`  
**Career Span**: 2006–2026  
**Audit Date**: 2026-12-24 (UTC)

## 1. Headline Verdict

- **Confirmed unretracted L1 image duplications**: **0 / 47** (`0.00%` of scanned legal OA articles)
- **Confirmed L2 image concerns**: **0**
- **Visually inspected top candidates**: **26 / 26** 300-DPI Inferno diffmap plates (`1.61 MB` total) — **26 BENIGN**
- **Prior published correction notices (FP9, excluded from unretracted L1)**: **4**

## 2. Disambiguation & Homonym Purge

Strict disambiguation combined exact ORCID `0000-0002-3832-2895`, OpenAlex `A5000618507`, Wuhan University / MD Anderson affiliation verification, and innate-immunity topic consistency:

- Raw Europe PMC records: `111` | OpenAlex works: `113`
- Verified research articles (after homonym purge): **108**
- Duplicate PMCIDs / DOIs: **0** (asserted)
- Verified notices only (FP9): **4**
  - `[2020]` PMID `32632253` | `10.1038/s41422-020-0368-8` (*Cell Research*) — Author Correction: USP29 maintains the stability of cGAS...
  - `[2026]` PMID `42177107` | `10.1016/j.virol.2026.110958` (*Virology*) — Corrigendum to "Kobuvirus VP3 protein restricts the IFN-beta-triggered signaling pathway..."
  - `[2020]` PMID `32650272` | `10.1016/j.ebiom.2020.102874` (*EBioMedicine*) — Corrigendum to 'Cyclic AMP-Responsive element-binding protein (CREB) is critical in autoimmunity...'
  - `[2018]` PMID `29873323` | `10.1038/s41421-018-0031-4` (*Cell Discovery*) — Erratum: Author Correction to: TRIM29 negatively controls antiviral immune response...
- Excluded homonyms (**6**):
  - `2023` PMID `36099850` (*Journal of colloid and interface science*) — materials electrochemistry homonym
  - `2022` PMID `35147015` (*Geospatial health*) — Sichuan CDC spatial epidemiology homonym
  - `2024` PMID `38992721` (*Virology journal*) — Second Affiliated Hospital of Xi'an Jiaotong University pediatrics homonym
  - `2020` `10.18520/cs/v118/i6/892-900` (*Current Science*) — verified homonym from Second Affiliated Hospital of Xi'an Jiaotong University (purged prior to final counts & plate rendering)
  - `2016` `10.1016/j.geog.2016.04.007` (*Geodesy and Geodynamics*) — Wuhan University geodesy homonym
  - `2015` `10.1016/j.geog.2015.07.004` (*Geodesy and Geodynamics*) — Wuhan University geodesy homonym

## 3. Legal OA Harvest & Forensic Scan Summary

- **OA candidates evaluated**: `85` (`72` PMC with PMCID + `13` non-PMC direct PDF URLs)
- **Clean OA papers with harvested images**: **47** (`44` S3 `pmc-oa-opendata` native publisher figures, `2` S3 PMC PDF fallback, `1` direct HTTP-200 OA PDF)
- **Strict legal compliance**: `16` HTTP 403 URLs skipped with zero bypass; `17` HTTP 200 non-PDF landing pages skipped; `4` S3 XML-only/not-found/empty PDF
- **Panels extracted**: `1,990` clean panels (`2,058` raw before purging the 68 panels from the excluded *Current Science* homonym; `1,666` subpanels, `392` full figures, `1,440` bio-like)
- **Algorithm**: RootSIFT descriptors (up to 450/panel) + `orig` & `hflip` + rotation-invariant RANSAC partial-affine + interior `NCC` / `HP-NCC` / `Grad-NCC` + `IoA >= 0.35` self-overlap suppression
- **Exhaustive intra-paper scan**: `54,074` pairs screened (`610` clean hits after homonym purge)
- **Cross-paper BoVW scan** (`K = 512`, top-`2,000` TF-IDF pairs): `2` clean hits (`0` bio-like × bio-like)
- **Exact MD5 duplicates**: `0`

## 4. Visual Inspection of All 26 Diffmap Plates

Every rendered 300-DPI Inferno diffmap plate (`plates/`, `1.61 MB` total) was visually inspected:

| # | Type | Paper A vs Paper B | NCC | HP-NCC | Grad-NCC | Flip/Rot | Verdict | Visual Note |
|---|---|---|---|---|---|---|---|---|
| 01 | cross | PMC12047801 vs PMC10810452 | 0.731 | 0.561 | 0.718 | F / 0.0° | BENIGN | Shared text label (`FLAG-K-RTA`) only |
| 02 | cross | PMC12047801 vs PMC10810452 | 0.581 | 0.240 | 0.511 | F / 89.6° | BENIGN | Axis/tick text label only |
| 03 | intra_samefig | PMC9731701 | 0.947 | 0.776 | 0.856 | F / 0.0° | BENIGN | Same FRAP template; distinct cell fluorescence |
| 04 | intra_samefig | PMC12047801 | 0.843 | 0.848 | 0.847 | F / 0.1° | BENIGN | Bar charts (`ORF72` vs `ORF71`), distinct heights |
| 05 | intra_samefig | PMC6464240 | 0.898 | 0.800 | 0.828 | F / 0.0° | BENIGN | Same Western layout; distinct band intensities/shapes |
| 06 | intra_samefig | PMC6464240 | 0.918 | 0.784 | 0.814 | F / -0.1° | BENIGN | Western blot panels (`USP49`/`MITA`), distinct bands |
| 07 | intra_samefig | PMC9731701 | 0.941 | 0.740 | 0.825 | F / 0.1° | BENIGN | Same FRAP template; distinct fluorescence |
| 08 | intra_samefig | PMC7606512 | 0.930 | 0.903 | 0.877 | F / -0.2° | BENIGN | BMDCs vs MLFs blot frames; all band rows distinct |
| 09 | intra_samefig | PMC7863878 | 0.922 | 0.661 | 0.788 | F / 0.0° | BENIGN | Repeated scale bar (`2 nA`, `50 ms`) |
| 10 | intra_samefig | PMC7863878 | 0.790 | 0.765 | 0.768 | F / 0.0° | BENIGN | Cartoon domain schematic (`Kvbeta1`) |
| 11 | intra_samefig | PMC12047801 | 0.805 | 0.795 | 0.800 | F / -0.1° | BENIGN | Bar charts with distinct heights/dots |
| 12 | intra_samefig | PMC9165487 | 0.844 | 0.825 | 0.859 | F / -0.1° | BENIGN | Confocal IF grids (`Mock` vs `CpG 1h`), distinct cells |
| 13 | intra_samefig | PMC7704643 | 0.814 | 0.689 | 0.835 | F / -0.1° | BENIGN | FACS plots (`KP` vs `KP7`), distinct populations |
| 14 | intra_samefig | PMC12857359 | 0.869 | 0.724 | 0.792 | F / -0.1° | BENIGN | Legitimate channel-split vs merged+profile row |
| 15 | intra_xfig | PMC10120320 | 0.748 | 0.632 | 0.763 | F / 0.0° | BENIGN | FACS plots (`gr4` vs `gr6`), distinct gates/clouds |
| 16 | intra_xfig | PMC10810452 | 0.687 | 0.677 | 0.686 | F / 0.0° | BENIGN | Distinct Western strips (5-lane input vs 4-lane IP) |
| 17 | intra_xfig | PMC7201923 | 0.813 | 0.753 | 0.799 | F / 1.6° | BENIGN | Shared text label (`Cre-ER Usp22fl/fl`) |
| 18 | intra_xfig | PMC7201923 | 0.748 | 0.512 | 0.699 | F / -0.1° | BENIGN | Same truncation schematic; distinct Co-IP bands |
| 19 | intra_xfig | PMC9731701 | 0.900 | 0.549 | 0.656 | F / -0.3° | BENIGN | Same FRAP template (`Fig 7` vs `Fig 8`), distinct data |
| 20 | intra_xfig | PMC5595311 | 0.751 | 0.488 | 0.678 | F / -0.1° | BENIGN | Same Co-IP frame (`Fig 4` vs `Fig 5`), distinct bands |
| 21 | intra_xfig | PMC12047801 | 0.701 | 0.763 | 0.729 | F / 0.1° | BENIGN | Bar charts with distinct bar heights |
| 22 | intra_xfig | PMC10810452 | 0.762 | 0.484 | 0.621 | F / 0.2° | BENIGN | Bar charts (`sh-OTUD4` vs `sh-USP7`), distinct data |
| 23 | intra_fliprot | PMC10120320 | 0.566 | 0.608 | 0.698 | T / 0.1° | BENIGN | H&E colon sections (`Fig 1` vs `Fig 6`), distinct tissue |
| 24 | intra_fliprot | PMC8498869 | 0.643 | 0.496 | 0.580 | T / 180.0° | BENIGN | Confocal IF grids, distinct nuclei/puncta |
| 25 | intra_fliprot | PMC7606512 | 0.785 | 0.367 | 0.451 | T / 179.8° | BENIGN | FACS+brightfield+GFP (`Fig 3` vs `Fig 5`), distinct data |
| 26 | intra_fliprot | PMC4012617 | 0.473 | 0.420 | 0.508 | T / 0.2° | BENIGN | FACS axis label (`CXCR5`) alignment only |

## 5. Limitations

- This audit covers the **legal OA subset** (`47/108` verified research articles with retrievable S3 PMC figures or direct HTTP-200 OA PDFs); paywalled or HTTP-403-gated articles were strictly excluded.
- Cross-paper matching evaluated the top `2,000` BoVW TF-IDF candidate pairs across all harvested panels.
- Four prior publisher/author correction notices (FP9) exist in the author's publication record and are documented separately above.
