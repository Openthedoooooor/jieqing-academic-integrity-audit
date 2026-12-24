**[简体中文](../../具体案例/周军_南开大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Case Study: Jun Zhou — Full-Career Multi-Modal Data Integrity Audit (Nankai University & Shandong Normal University)

> **Scope and Caveat**: This dossier compiles publicly verifiable evidence from publisher metadata, legal open-access (OA) Source Data Excel workbooks (`.xlsx`), and PubMed Central (PMC) JATS XML full texts. It is neither an administrative finding nor an adjudication of misconduct. Without access to primary laboratory notebooks, raw instrument exports, and formal author responses, numerical anomalies are reported strictly as reproducible file-level facts alongside complete clean-control denominators and false-positive acquittals.

---

## Key Takeaways

- **Critical Identity Correction**: An earlier ranking ledger displayed OpenAlex profile `A5060958502` under the homonym-merged label *"Jun Yu Zhou."* Direct verification against the **ORCID API (`0000-0003-3131-7804`)** and **PubMed XML across all five seed DOIs** confirms his exact name is **Jun Zhou (周军)**, dual-appointed at **Nankai University** (College of Life Sciences / State Key Laboratory of Medicinal Chemical Biology / Haihe Laboratory of Cell Ecosystem) and **Shandong Normal University** (Center for Cell Structure and Function / Shandong Provincial Key Laboratory of Animal Resistance Biology).
- **Career Corpus & Official Notices**: Strict disambiguation yields **207 primary papers** (2006–2027), after purging **126 homonym records** and separating **3 notice items**. Publisher records show **0 retractions, 0 expressions of concern, 2 author corrections, and 3 errata** across 5 papers.
- **OA Source Data Excel (Concentrated Risk Layer)**: Across **19 audited papers** (**40 `.xlsx` workbooks**), **5/19 (26.3%)** carry verbatim raw-XML-confirmed Tier-1 numerical anomalies and **14/19 (73.7%)** are **CLEAN**. **All five confirmed anomalies are formula-free (`0` Excel formulas) corresponding- or corresponding-last-author papers published in 2024–2026**: corresponding-author rate **5/12 (41.7%)** versus middle-author rate **0/7 (0.0%)**.
- **Sequence BLAST, Cell Lines & Table Math (100% Clean)**: Across **159/159 legal OA PMC JATS XMLs** (covering all 5 seed DOIs), **oligonucleotide BLAST (34 papers / 237 unique sequences)**, **primary-experiment ICLAC v14 cell lines (159 papers)**, and **closed-form `OR/HR/RR` table math (159 papers)** are all **`100.0%` CLEAN**.
- **OA Image Forensics (100% Clean)**: Across **108 scanned legal OA papers** (111 PDFs downloaded, **7,778 atomic sub-panels**, 2012–2026), geometric matching followed by visual inspection of **24 rendered candidate and full-page context plates** confirms **`0/108` unauthorized image duplications (`100.0%` clean)** — **0** cross-paper experimental reuses and **0** intra-paper experimental duplications.

![Jun Zhou: Disambiguated Career Profile and Multi-Modal Audit Summary](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Identity Disambiguation and Pipeline Denominators

Separating a prolific cell biologist from unrelated namesakes is the prerequisite for fair attribution. OpenAlex cluster `A5060958502` merged numerous non-target authors—spanning orthopedics at Shanghai Sixth People's Hospital, pharmacy at Hubei University of Medicine, Pfizer, immunology at the University of Toronto, and unrelated Harvard Dataverse/Zenodo software entries—even attaching the target ORCID to **47+** non-target records. A secondary ORCID (`0000-0001-7858-8260`) also appears on one verified dual-affiliated *Nature Communications* paper (`10.1038/s41467-025-57823-5`).

To maintain zero homonym contamination, two independent pipelines were run and their denominators are reported side by side:

| Pipeline | Raw Candidates / Homonyms Purged | Confirmed Papers | Year Span | Role Breakdown | Verification Basis |
|---|---:|---:|---|---|---|
| **Career & Excel Ledger** (strict) | 336 / **126** purged (+3 notices separated) | **207** | 2006–2027 | middle 100 · corr.+last 38 · last 36 · corr. 33 | `pubmed_verified_sdnu_nankai_haihe`: 97; `pubmed_orcid_aff`: 74; `pubmed_verified_email`: 34; `oa_verified`: 2 |
| **Sequence & PMC XML Pipeline** (OA coverage) | 349 / **63** purged | **286** | 2000–2027 | middle 161 · last 53 · corr. 35 · corr.+last 28 · first 9 | exact ORCID: 170 (59.4%); name + Nankai/SDNU affiliation: 116 (40.6%); **159/159** valid OA JATS XMLs |

*Note: Both pipelines retain all 5 seed DOIs. Full ledgers are provided in [career_ledger_207.csv](../../具体案例/周军_南开大学/tables/career_ledger_207.csv) and [official_notices_5.csv](../../具体案例/周军_南开大学/tables/official_notices_5.csv).*

---

## 2. Official Notice Census (0 Retractions, 0 EOCs, 5 Corrections/Errata)

Cross-checking the **207** disambiguated career papers via PubMed and live Crossref APIs—alongside **272 unique DOIs** (`162` HTTP 200 responses) in the XML pipeline—reveals **zero retractions** and **zero expressions of concern**. Exactly **5 papers** carry **5 editorial notices**:

| Target Paper | Year | Role | Notice Type | Notice Date | Notice DOI | Notice PMID | Source |
|---|---:|---|---|---|---|---|---|
| *Nature Communications* `10.1038/s41467-025-57823-5` | 2025 | middle | **Author Correction** | 2025-12-19 | `10.1038/s41467-025-67758-6` | `41419487` | PubMed + Crossref |
| *Nature Communications* `10.1038/s41467-024-54377-w` | 2024 | corresponding | **Author Correction** | 2025-02-11 | `10.1038/s41467-025-56837-3` | `39934130` | PubMed + Crossref |
| *J. Mol. Cell Biol.* `10.1093/jmcb/mjab081` | 2022 | corresponding_last | **Erratum** | 2022-05-25 | `10.1093/jmcb/mjac030` | `35639540` | PubMed |
| *EMBO Reports* `10.15252/embr.201846735` | 2019 | middle | **Erratum** | 2020-02-07 | `10.15252/embr.202050018` | `32129001` | PubMed + Crossref |
| *Theranostics* `10.7150/thno.9727` | 2014 | last | **Erratum** | 2020-04-12 | `10.7150/thno.45566` | `32373226` | PubMed |

*Note: `10.1371/journal.pbio.3002940` carries only a benign Crossref `new_version` self-record (2024-12-12), not a correction or erratum.*

---

## 3. Legal OA Source Data Excel Forensics (19 Papers / 40 Workbooks)

After probing **59** OA candidate papers, **19** verified Jun Zhou papers containing **40** legal OA `.xlsx` workbooks were extracted directly from raw `xl/worksheets/*.xml` (preserving exact `<v>` floating-point values). Detectors screened for constant/piecewise additive offsets, piecewise multiplicative scaling, cross-sheet exact float clones, and high-precision non-fraction duplicates, with strict benign filtering for IEEE-754 tails, GraphPad Prism summary tables, ITC `Fit_X`/`NDH_X` axes, proteomics `Fold.Change` summary columns, and qPCR `0.01`-Ct `1/300` quantization grids.

### 3.1 Prevalence by Authorship Role

| Stratum | Audited Papers | Confirmed Tier-1 Anomalies | Clean Controls | Anomaly Rate |
|---|---:|---:|---:|---:|
| All audited OA `.xlsx` papers | 19 (40 workbooks) | **5** (all 5 known seeds) | **14** | **26.3%** |
| Corresponding / corresponding-last | 12 | **5** | **7** | **41.7%** |
| Middle author | 7 | **0** | **7** | **0.0%** |

Zero **new** non-seed Excel anomalies were detected among the 14 additional OA papers. Every confirmed case clusters in **2024–2026** *Nature Communications* (4 papers) and *PLoS Biology* (1 paper), carries **corresponding or corresponding-last authorship**, and contains **zero Excel formulas**.

### 3.2 Verbatim Raw-XML Verification of the 5 Formula-Free Anomalies

| # | Journal (Year) | DOI | Role | Workbook | Exact Raw-XML Signature (`0` Formulas) |
|---:|---|---|---|---|---|
| 1 | *Nature Communications* (2025) | `10.1038/s41467-025-60677-6` | corresponding_last | `41467_2025_60677_MOESM4_ESM.xlsx` | **Piecewise multiplicative scaling + cross-sheet copy**: `Fig. 5f!B2:B31` vs row-shifted `Fig. 5f!A3:A32` / `Fig. 5d!A3:A32` exhibits exact multipliers `1.29×` (×9), `1.45×` (×8 vs `5d!A`, ×7 vs `5f!A`), `1.20×` (×7), and `1.50×` (×3 vs `5f!A`). Example: `B15 = 2.96235 = 1.45 × 2.043` (pre-edit `5d!A16 = 2.043` vs edited `5f!A16 = 1.543`); `B26 = 0.6144 = 1.20 × 0.512`. `Fig. 5f!A2:A31` also duplicates `Fig. 5d!A2:A31` in **25/30 cells (`diff = 0.0`)**. |
| 2 | *Nature Communications* (2026) | `10.1038/s41467-026-68492-3` | corresponding | `41467_2026_68492_MOESM4_ESM.xlsx` | **Cross-sheet 8-decimal float clones**: `Fig. 5!B62:U62` (`Fig. 5J` relative ORO intensity, `shAKT1`) vs `Fig. 6!B47:U47` (`Fig. 6O` relative ORO intensity, `shUFL1#1` — a **different gene**) shares **34 exact 8-decimal cross-sheet float matches** (e.g., `0.98116169499999994`, `0.918367347`, `1.028257457`, `0.10989011`, `0.10204081600000001`, `0.125588697`, `0.13343799100000001`). |
| 3 | *Nature Communications* (2026) | `10.1038/s41467-026-76995-2` | corresponding | `41467_2026_76995_MOESM7_ESM.xlsx` | **Exact constant additive shifts**: `Fig.S12c!D145:D168` (`F5S`) minus `Fig.2k!C127:C150` equals **exact `−0.600`** across **24/24** consecutive 3-decimal cells (residual `0.000000`); `Fig.S12c!E57:E100` (`F2S`) minus `Fig.S12c!B53:B96` (`KO-GFP`) equals **exact `+0.500`** across **44/44** consecutive cells (residual `0.000000`). |
| 4 | *Nature Communications* (2026) | `10.1038/s41467-026-77826-0` | corresponding | `41467_2026_77826_MOESM6_ESM.xlsx` | **High-precision constant offset**: `Fig. 3l!F63:F67` minus `Fig. 3l!E3:E7` equals **exact `−0.231142`** across **5/5** consecutive 6-decimal cells (residual `0.00000000`). *(Benign control: repeating floats in `Supplementary Fig. 4d/4e` were confirmed as `0.01`-Ct triplet qPCR quantization on a `1/300` grid.)* |
| 5 | *PLoS Biology* (2024) | `10.1371/journal.pbio.3002940` | corresponding_last | `10.1371_journal.pbio.3002940.s011.xlsx` | **Piecewise constant + systematic `−0.125` offset**: `Figure 2!J2:J70` minus `I2:I70` shows piecewise exact offsets (`−0.34` ×13, `+0.10` ×10, `−0.22` ×10, `−0.20` ×9, `+0.15` ×6, `+0.35` ×2); `Figure 2!Q` minus `H` (`n = 99`) yields **98/99** cells at exact **`−0.125`** (2dp: `−0.13` ×42, `−0.12` ×41) or integer-shifted **`−(k + 0.125)`** (`−2.13/−2.12` ×10, `−3.13/−3.12` ×3, `−1.13` ×1, `−6.12` ×1). |

### 3.3 Clean Controls and Benign Exclusions

All **19** audited papers are tabulated in [verified_anomalies_and_controls.csv](../../具体案例/周军_南开大学/tables/verified_anomalies_and_controls.csv). Notably, both *Nature Communications* papers carrying author corrections (`10.1038/s41467-024-54377-w`, 3 workbooks; `10.1038/s41467-025-57823-5`, 4 workbooks), two 2026 corresponding-last *Cell Death & Differentiation* papers (`10.1038/s41418-026-01693-x` and `10.1038/s41418-026-01786-7`), the 2025 *Nature Structural & Molecular Biology* paper (`10.1038/s41594-025-01537-1`, benign ITC `Fit_X`/`NDH_X` axes), and all four earlier *Nature Communications* papers (2018–2021, containing `20–297` active Excel formulas) are completely **CLEAN**.

---

## 4. Legal OA XML Audit: Oligo BLAST, Cell Lines & Table Math (100% Clean)

In stark contrast to the static Excel layer, all three independent XML-based screening arms returned **zero confirmed violations** across **159/159 legal OA PMC JATS XMLs** (including all 5 seed DOIs):

| Audit Arm | Denominator | Automated Alerts | Acquitted False Positives / Non-Primary | Confirmed Violations | Clean Rate |
|---|---:|---:|---:|---:|---:|
| **Primer / siRNA / sgRNA `blastn-short`** | 34 papers (257 entries / 237 unique seqs) | 88 mismatch + 2 neg.-ctrl + 76 unmapped | All acquitted verbatim | **0** | **34/34 (100.0%)** |
| **ICLAC v14 Cell Lines (body only)** | 159 papers (560 entries / 687 patterns) | 19 raw + 2 hyphenless hits | 18 acronym/media FPs + 2 citation-only | **0** (primary studies) | **159/159 (100.0%)** |
| **Closed-Form `OR / HR / RR` Table Math** | 159 papers | 3 automated flags | 3 English conjunction `"or"` | **0** | **159/159 (100.0%)** |

Key acquittals:
- **Oligonucleotides**: Screened against local human/mouse RefSeq RNA and `chrM` databases (`19,057` HSPs) plus targeted NCBI `nt` queries. Zero verbatim `F == R` duplicate pairs. Two negative-control alerts were acquitted as an internal-control mouse `Actb` qPCR primer (`PMC4199742`) and an on-target `FOR20`/`CEP20` RNAi sequence (`PMC5583970`). All 88 mismatch alerts traced to parser neighbor-row label grabs, official HGNC aliases (`CCP5→AGBL5`, `Mdp3→MAP7D3`, `FOR20→CEP20`, `ASK1→MAP3K5`, `PRL13A` typo `→RPL13A`), or siRNA 3′ `TT`/`TTT` overhangs. All 76 unmapped non-controls were plasmid cloning primers with restriction overhangs (52), HSV-1/`EGFP`/`Zeo` genotyping/ASOs (10), ChIP promoter primers (4), CDC SARS-CoV-2 `N`-gene primers/probe (3), and standard non-transcriptome constructs.
- **ICLAC v14 cell lines**: After excluding 18 acronym/reagent false positives (`HEK`, `YAP`, `ACN`, `DAPT`, `McCoy`, etc.), only two papers referenced HeLa-contaminated gastric cancer lines—neither as primary experiments: `PMC4778555` (a 2015 review summarizing prior work) and `PMC8390167` (a 2021 A549 lung cancer study citing `SGC-7901` once in the Introduction from reference `[23]`).

---

## 5. Open-Access Image Forensics (108 Papers / 7,778 Atomic Sub-Panels, 100% Clean)

After purging **54 homonym/unrelated records** from OpenAlex cluster `A5060958502` and rescuing approximately **73 genuine OA papers** from EuropePMC anchored on Nankai University and Shandong Normal University, the image forensics pipeline assembled **183 identity-pinned works** (2008–2026). From **147 legal OA candidates**, **111 PDFs** were downloaded strictly via legal HTTP-200 / AWS S3 `pmc-oa-opendata` channels (no paywalled or 403-protected pages were accessed), yielding **108 papers** (2012–2026) with **7,778 atomic sub-panels** (**7,518** valid local-feature panels). Leading venues include *Nature Communications* (1,092 panels), *Advanced Science* (778), *PLoS One* (589), *Theranostics* (467), *Oncotarget* (459), *JMCB* (440), *JCB* (388), and *EMBO Reports* (326).

### 5.1 Screening Scope and Geometric Verification

Sub-panels were extracted via recursive gutter splitting and screened using RootSIFT features, 2D partial-affine RANSAC verification, and overlapping normalized cross-correlation (NCC) plus mean absolute difference (MAD) across five transforms (`orig`, `hflip`, `rot90`, `rot180`, `rot270`), with `IoA ≥ 0.35` self-overlap suppression:

| Image Forensics Metric | Count | Notes |
|---|---:|---|
| Legal OA PDFs downloaded / papers scanned | 111 / **108 papers** | 2012–2026 (30 older/non-commercial PMCIDs lacked PDFs in `pmc-oa-opendata`) |
| Total atomic sub-panels / valid feature panels | **7,778** / 7,518 | Extracted across full-text OA figures |
| Intra-paper pairs verified (from 387,347 raw) | **3,500** | Top-3,500 highest-scoring candidates verified |
| Cross-paper pairs verified | **2,000** | Top-2,000 global cosine/FLANN candidates verified |
| Strong mathematical hits (`NCC ≥ 0.72`, inliers `≥ 10`) | **665** | 419 intra-paper · 246 cross-paper (211 cross-paper hits immediately filtered as publisher logos/headers) |
| Rendered plates visually inspected | **24 plates** (2.34 MB) | Top cross-paper, `hflip`, and distinct-page/xref candidates plus 2 full-page context plates |
| **Confirmed unauthorized image duplications** | **0 / 108 (100.0% clean)** | **0** cross-paper experimental reuse · **0** intra-paper experimental duplication |

### 5.2 Visual Adjudication Summary (Zero Confirmed Violations)

Every top candidate pair (21 indexed entries in `image_verdicts.json` plus 2 full-page context plates and 1 duplicate view, 24 rendered plates total) was visually adjudicated and cleared. Because zero unauthorized duplications were confirmed, no rejected false-positive plates are copied into the case-study `figures/` folder.

| Category | Representative Examples & Basis for Clearance | Verdict |
|---|---|---|
| **Publisher logos / CC-BY badges** (7) | MDPI CC-BY license badge (`10.3390/mi10040222`, `ijms18061267`, `nano9091335`); Wiley *Advanced Science* letter “S” logo (`advs.202303545`, `advs.202400569`, `advs.202105365`) | Benign FP |
| **Reused schematic template** (1) | Intravitreal eye-injection cartoon diagram (`10.1093/jmcb/mjag007` vs `10.1002/advs.202105365`, “Compound-8” vs “Adenovirus”); non-experimental illustration | Benign template reuse |
| **Plot axes / rotated labels / legends** (5) | `siControl/siCYLD` legend (`thno.10844`), `U/mL` unit (`nano9091335`), hatched bar element, rotated `siASK1` / `MCF7` / `GFP-EB1` labels (`oncotarget.21004`, `ijms18061267`, `thno.16356`) | Benign FP |
| **Symmetric cartoon / blot-border `hflip`** (3) | RNA stem-loop schematic (`ctm2.1191`), red icon (`jcb.202212035`), `PARP1` vs `CYLD` blot box borders aligned while band intensities and lane profiles differ (`pnas.2413890121`, `MAD = 34.5`) | Benign FP |
| **Single-channel vs Merge microscopy** (4) | *Nat. Commun.* 2018 Fig. 5g (`s41467-017-02687-7`, full-page context confirms XPC single channel vs Merge); *PNAS* 2025 (`pnas.2501953122`, green vs merged cell); *Protein & Cell* 2014 (`s13238-014-0053-0`, grayscale microtubule vs merge); *Cancer Res. Treat.* 2019 Fig. 5C (`crt.2019.510`, DAPI vs Merge; *note: running header lists first author “Jing Zhou,” flagged for homonym awareness*) | Benign control |
| **Confirmed unauthorized duplications** | None | **0 / 108 Clean** |

*Note: Image screening covers strictly legal OA PDFs (111/147 candidates) and top-2,000 cross-paper similarity pruning; paywalled articles were not accessed. Two published corrections/errata within the scanned OA corpus (`10.1038/s41467-025-67758-6` and `10.7150/thno.45566`) match the official notice census in Section 2, with zero retractions.*

---

## 6. Fair Attribution and Next Steps

Read across all modalities together, Jun Zhou's public record displays a sharply defined profile: **100% clean** across oligonucleotide design, primary-study cell-line authentication, closed-form statistical tables, **open-access image forensics (`0/108` papers / `7,778` sub-panels clean)**, and earlier formula-bearing *Nature Communications* workbooks (2018–2021), with **0 retractions and 0 expressions of concern** across a 207-paper career. Yet inside **five formula-free Source Data Excel workbooks** attached to corresponding-author papers published in **2024–2026**, raw XML inspection documents high-precision constant offsets, piecewise multiplicative ratios, and cross-gene float clones.

Because public supplementary files cannot establish whether those patterns arose during data acquisition, figure assembly, or packaging—nor who handled each workbook—this dossier refrains from inferring intent. The practical, evidence-based verification step for editors and reviewers is straightforward: inspect original instrument exports, unedited spreadsheets, and timestamped lab records for those **five formula-free `.xlsx` files**.

---

## Data Tables

- [career_ledger_207.csv](../../具体案例/周军_南开大学/tables/career_ledger_207.csv) — Strictly disambiguated 207-paper career ledger (2006–2027)
- [official_notices_5.csv](../../具体案例/周军_南开大学/tables/official_notices_5.csv) — All 5 official correction/erratum records (0 retractions / 0 EOCs)
- [verified_anomalies_and_controls.csv](../../具体案例/周军_南开大学/tables/verified_anomalies_and_controls.csv) — All 19 audited OA Excel papers (5 confirmed anomalies + 14 clean controls) plus 2 excluded non-primary cell-line citations
