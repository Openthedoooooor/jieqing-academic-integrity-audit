# Rank 80 — Lingqiang Zhang (张令强): Modality 3 Legal OA Image Forensics Report

- **ORCID**: `0000-0002-9795-2141` | **OpenAlex**: `A5036670052`
- **Affiliations**: State Key Laboratory of Proteomics, Beijing Proteome Research Center, National Center for Protein Sciences (Beijing) [NCPSB], Beijing Institute of Lifeomics / Academy of Military Medical Sciences (AMMS)
- **Compute**: Remote server **R2** (`OMP_NUM_THREADS=4`, `max_workers=4`); bulky raw assets & panel caches removed after visual gate.
- **Result**: **`0` confirmed `L1` image duplications / `0` `L2` image defects** across **`71/71` (100.0% CLEAN)** legally harvested & CV-screened OA papers (`1,717` panels, `24,574` intra-paper pairs, `2,000` BoVW cross-paper shortlisted pairs).

---

## 1. Corpus Disambiguation & Live Status Denominators

| Metric | Count |
|---|---:|
| Raw merged records (EuropePMC ORCID/full-name/inst+topic + PubMed) | 309 |
| Excluded homonyms | 123 |
| **Verified unique research articles (`2003–2026`)** | **177** |
| — Corresponding / last author | 70 |
| — Middle author | 103 |
| — First author | 3 |
| — Role unresolved | 1 |
| Duplicate DOIs / PMCIDs / PMIDs asserted zero | YES (0) |
| Verified articles with PMCID (legal OA harvest candidates) | 100 |
| Legally harvested OA papers (`71` PMC S3 native figs + `1` PMC S3 PDF) | 72 |
| — `487` native high-res figures + `1` PDF (`92.87 MB`) | — |
| Papers scanned by 2-stage CV (RootSIFT + BoVW TF-IDF + RANSAC + HP-NCC) | **71** |
| Total extracted panels (`bio_like` / `plot_like`) | 1,717 (`1,153` / `564`) |
| Intra-paper pairs evaluated | 24,574 |
| Cross-paper BoVW TF-IDF (`K=512`) shortlisted pairs evaluated | 2,000 |
| Raw automated CV alerts (`cross_paper` / `cross_figure_intra` / `same_figure`) | `0` / `54` / `80` |
| Deduplicated evidence plates rendered & **visually inspected at high res** | **22 / 22** |
| **Confirmed `L1` / `L2` image anomalies after Visual Gate** | **`0` / `0`** |
| **Confirmed `L3` publisher packaging artifacts** | **1** (`PMC11319715`) |
| Live PubMed retracted articles | **0** |
| Live PubMed `Erratum in`-flagged articles in 177-paper corpus | **17** (`9.6%`) |

*(Note: OpenAlex API returned HTTP 429 shared-IP daily quota limit on R2; corpus disambiguation relied on EuropePMC ORCID + full `firstName`/`lastName` matching + PubMed E-utilities live status verification.)*

---

## 2. Visual Gate Disposition of All 22 Evidence Plates

Every single deduplicated candidate plate (`22/22`) was visually inspected locally via `read_file` (`MediaResolution="high"`). **Zero** plates represent image manipulation or experimental data reuse:

| Plates | PMCID (Year, Journal) | Automated Tag | Visual Gate Verdict | Explanation |
|---|---|---|---|---|
| `plates/plate_01_cross_figure_intra_PMC11319715_PMC11319715.jpg` – `plate_03` | `PMC11319715` (2024, *EMBO Mol Med*, middle author) | `cross_figure_intra` (`ncc=1.0, hp=1.0`) | **L3 Benign Publisher Packaging Bug** | Confirmed via S3 XML: `Fig2`/`Fig6`/`Fig8` (`Figure EV1/EV2/EV3`) collided with `Fig3`/`Fig9`/`Fig13` (`Figure 2/6/8`) filenames during PMC S3 ingestion, serving identical figure renders under different slots. |
| `plates/plate_04_cross_figure_intra_PMC8577461_PMC8577461.jpg` | `PMC8577461` (2021, *Redox Biol*) | `cross_figure_intra` (`ncc=0.984`) | Benign | Graphical abstract (`ga1`) mirrors the summary model schematic (`gr6`). |
| `plates/plate_05_cross_figure_intra_PMC11062382_PMC11062382.jpg` – `plate_10` | `PMC11062382` (2024, *Autophagy*) | `cross_figure_intra` | Benign | Reused `SMURF1/LGALS3/TFEB/PPP3CB` domain-architecture schematic template across sequential model figures. |
| `plates/plate_11_cross_figure_intra_PMC7127102_PMC7127102.jpg`, `plate_15` | `PMC7127102` (2009, *Gastroenterology*) | `cross_figure_intra` / `same_figure` | Benign | Bar-chart axis template match (histology panels visibly distinct) & `LSECtin` font-label match between distinct IF fields. |
| `plates/plate_12_cross_figure_intra_PMC7175249_PMC7175249.jpg` | `PMC7175249` (2020, *Adv Sci*) | `cross_figure_intra` | Benign | Schematic inset (`OTUD6B/Cullin 2`) zoomed out into graphical summary diagram. |
| `plates/plate_13_cross_figure_intra_PMC6488588_PMC6488588.jpg`, `plate_16` | `PMC6488588` (2019, *Nat Commun*) | `cross_figure_intra` / `same_figure` | Benign | Distinct bar charts sharing layout template (`Ub` vs `p62`); declared EM zoom-in ROI inset with white dashed zoom lines. |
| `plates/plate_14_cross_figure_intra_PMC12622456_PMC12622456.jpg` | `PMC12622456` (2025, *Adv Sci*) | `cross_figure_intra` | Benign | Distinct `shSLC1A5` vs `Gln` experiments sharing multi-panel grid layout. |
| `plates/plate_17_same_figure_PMC5412569_PMC5412569.jpg` | `PMC5412569` (2017, *J Cell Biol*) | `same_figure` | Benign *(prior erratum logged)* | Bar-chart template match (distinct axes/heights). Paper carries a live PubMed `Erratum in` notice. |
| `plates/plate_18_same_figure_PMC6606649_PMC6606649.jpg` | `PMC6606649` (2019, *Nat Commun*) | `same_figure` | Benign | Paired `H1299` vs `A549` blot/colony/bar panels with distinct experimental data. |
| `plates/plate_19_same_figure_PMC10238178_PMC10238178.jpg` | `PMC10238178` (2023, *Adv Sci*) | `same_figure` | Benign | Paired `IP: β-TrCP` blots sharing antibody/kDa labels; diffmap confirms distinct bands. |
| `plates/plate_20_same_figure_PMC11584597_PMC11584597.jpg` | `PMC11584597` (2024, *Mol Cell Proteomics*) | `same_figure` | Benign | Same-figure MW ladder frame/header match; distinct blot intensities. |
| `plates/plate_21_same_figure_PMC12302577_PMC12302577.jpg` | `PMC12302577` (2025, *Adv Sci*) | `same_figure` | Benign | Distinct `Sh#HOIP-2` vs `Sh#OTULIN-2` panels (`K` vs `L`) sharing layout template. |
| `plates/plate_22_same_figure_PMC11096359_PMC11096359.jpg` | `PMC11096359` (2024, *Nat Commun*) | `same_figure` | Benign | Same-figure vertical column template match (`G3BP1/2 | TRIM25`); distinct microscopy and plots. |

---

## 3. Erratum-Flagged Articles in Corpus (Prior Notices — Segregated)

17 of 177 verified research articles (`9.6%`) carry live PubMed `Erratum in` links (including *Nature* 2024, *Cell Reports* 2024, *Cell Death & Disease* 2022, *Cell Death Differ* 2020/2022, *Cell Research* 2018/2021, *Nat Commun* 2018/2019, *J Cell Biol* 2017, *STTT* 2016, *Oncogene* 2014, *EMBO J* 2011, *Nat Cell Biol* 2008). None of the 71 legally harvested OA papers showed any new, uncorrected image duplication in this CV + visual audit.
