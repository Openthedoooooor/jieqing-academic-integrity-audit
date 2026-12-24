# Modality 3 Image Forensics Report — Rank 146 (`overall_rank 148`): Bin Xue (`薛斌`, Nanjing Medical University)

## 1. Executive Summary
- **Target**: Bin Xue (`薛斌`), Nanjing Medical University (Core Laboratory, Sir Run Run Hospital; Collaborative Innovation Center for Cancer Personalized Medicine) / formerly Model Animal Research Center, Nanjing University (`OpenAlex A5012375412`; seeds `10.1038/s41467-020-14450-6` & `10.1186/s13041-023-01010-4`).
- **Critical Homonym Firewall Catch**: Official ORCID API verification revealed that **`0000-0002-5472-1300` belongs to a different Bin Xue** (Stony Brook → Cold Spring Harbor Lab → UC Berkeley → Cypre. Inc), **mis-merged by OpenAlex into `A5012375412`**. All **9** CSHL/UC Berkeley/Cypre records, **23** NJU Physics/Hydrogel (`Yi Cao / Wei Wang`) records, and **13** other unverified/conflict records were purged (**45 total homonyms rejected**). Because OpenAlex free IP quota returned HTTP 429, the clean corpus was built strictly from anchored **EuropePMC + PubMed ESearch/EFetch XML** queries (never unfiltered `"Bin Xue"`).
- **Headline Result**: **0 `L1`**, **1 confirmed `L2`** (`PMC9421584`, **middle author** — verbatim copy-paste of Fig. 8C `WT-PN+MK 2206` liver TG plot into Fig. 12C `WT-PN+GSK621` with unedited x-axis label still visible), **1 `L3` undisclosed shared control** (`PMC9684557`, last/corr — identical 24 h `CCl4` `WT/Cre−` flow cytometry plot across Fig. 1C and Fig. 4A), **1 benign shared `β-actin` loading control** (`PMC9923931`, last/corr seed paper — `MOESM2` S2B and `MOESM4` S4B), and **0 cross-paper duplications**.

## 2. Clean Denominators
| Stage | Total | `pre-2022` | `2022–2026` | `last/corr` | `first` | `middle` |
|---|---:|---:|---:|---:|---:|---:|
| Verified research papers (excl. 3 correction notices) | 79 | 40 | 39 | 27 | 1 | 51 |
| Legal OA PMCID targets | 49 | 22 | 27 | 20 | 0 | 29 |
| Screened with readable figures (AWS S3 `pmc-oa-opendata`) | 37 | 10 | 27 | 16 | 0 | 21 |

- **Harvested Assets**: **232 native-resolution figures**, **1,044 indexed subpanels** (**1,026** feature-extracted; 18 low-texture skipped).
- **2-Stage CV Scope**: **24,351** exhaustive intra-paper pairs + **525,825** cross-paper Stage-1 pairs (**560** Stage-2 RANSAC checks) → **90** CV candidates (**18** intra-paper cross-fig, **72** intra-figure, **0** cross-paper) → **26** compact plates rendered & visually gated locally with `read_file(MediaResolution="high")`.

## 3. Verified Visual Findings (Post-Caption & High-Res `read_file` Gate)

### 3.1 `L2` — `PMC9421584` (`10.1016/j.jcmgh.2022.05.008`, *CMGH* 2022, **middle author**)
- **Finding**: Figure 12 presents the AMPK activator **`GSK621`** (`WT-PN` vs `WT-PN+GSK621`; panels A, B, D, E, F, G all labeled `WT-PN+GSK621`). However, **panel 12C (`TG in liver (mg/g)`) is a verbatim duplicate of Figure 8C (`WT-PN` vs `WT-PN+MK 2206`, Akt2 inhibitor)** — retaining the unedited **`WT-PN+MK 2206`** x-axis label directly beside `WT-PN+GSK621` panels. Additionally, the `WT-PN` control H&E and Oil-Red-O micrographs in Fig. 12A duplicate Fig. 8A `WT-PN` (shared vehicle control; note `WT-PN` serum TBIL/ALT/AST bars differ between 8D–F and 12D–F).
- **Attribution**: Bin Xue is a **middle author** on this paper. Consistent with an inadvertent figure-assembly copy-paste error warranting a publisher correction with the actual GSK621 liver TG data.
- **Evidence**: `plates/plate_15_intra_paper_cross_fig_PMC9421584_PMC9421584.jpg`, `plates/PMC9421584_gr8.jpg`, `plates/PMC9421584_gr12.jpg`.

### 3.2 `L3` — `PMC9684557` (`10.1038/s41419-022-05353-z`, *Cell Death & Disease* 2022, **last/corr**)
- **Finding**: Fig. 1C (`WT`, `24 h CCl4`) and Fig. 4A (`Cre−`, `24 h CCl4`) show the identical Annexin V/PI flow cytometry dot-plot (`0.32 | 20.4 | 15.4 | 63.9`). Both represent the same biological control condition, though reuse is not explicitly cross-referenced in the Fig. 4A caption.
- **Evidence**: `plates/plate_18_intra_paper_cross_fig_PMC9684557_PMC9684557.jpg`.

### 3.3 Benign Shared Loading Control — `PMC9923931` (`10.1186/s13041-023-01010-4`, *Molecular Brain* 2023, **last/corr, Seed**)
- **Finding**: `MOESM2` (Fig. S2B) and `MOESM4` (Fig. S4B) both contain the same 8-lane `WT/cKO` uncropped `β-actin` loading control blot (`hp_ncc=0.993, raw_ncc=0.999`). Both files honestly label the blot `β-actin` for the same cerebellar sample cohort probed for `Ggpps` (Fig. 1) and `p21` (Fig. 7).
- **Evidence**: `plates/plate_01_intra_paper_cross_fig_PMC9923931_PMC9923931.jpg`, `plates/PMC9923931_MOESM2.jpg`, `plates/PMC9923931_MOESM4.jpg`.

### 3.4 Cleared False Positives
- `PMC13701784` (`plate_23`, `PMC13701784_antioxidants-15-01330-g003.jpg`): sequential time-lapse photos of the same mouse liver hemorrhage model progressing to hemostasis.
- Graphical abstracts matching main figures (`PMC13562405`, `PMC11407911`), conceptual schematics (`PMC13616314`, `PMC13847309`), molecular docking overlays (`PMC6735373`), IF channel/merge pairs (`PMC11151005`), and distinct bar/box plots sharing axis style (`PMC13562405`, `PMC12324063`, `PMC13701784`).

## 4. Live PubMed Retraction / Erratum Check
Checked **48 PMIDs** live: **0 retractions**, **0 expressions of concern**, **4 errata/corrections**:
1. `10.3389/fphar.2022.1062249` (`PMC9795195`, last/corr) → Corrigendum `10.3389/fphar.2022.1133686` (`PMC9878703`, 2023)
2. `10.1038/s41467-023-36775-8` (`PMC10038990`, middle) → Author Correction `10.1038/s41467-026-75641-1` (`PMC13369192`, 2026)
3. `10.1186/s12889-024-18129-1` (`PMC10941454`, last/corr) → Publisher Correction `10.1186/s12889-024-18406-z` (`PMC10967186`, 2024)
4. `10.1177/03000605261492991` (`PMC13890014`, middle) → Erratum `10.1177/03000605261516576` (2026)
