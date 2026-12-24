# Full-Career Legal OA Image Forensics Audit — Jian Zheng (郑健, R45)

- **Identifiers**: ORCID `0000-0001-9831-7038` | OpenAlex `A5036905517` (SYSUCC; earlier CHCAMS Beijing Dongxin Lin lab)
- **Corpus Source Note**: OpenAlex works API returned HTTP 429 (shared-IP daily quota exhausted). Identity-pinned corpus was constructed directly from **ORCID + PubMed E-utilities XML + EuropePMC**.
- **Primary Corpus**: **83** papers (2010–2026); **6** homonyms purged; **88** Figshare supplementary table/data stubs removed from ORCID.
- **Dongxin Lin Overlap**: **38** `shared_with_Dongxin_Lin` | **45** `independent_of_Dongxin_Lin`.
- **Legal OA Coverage**: **32 / 83** harvested (`31` AWS S3 `pmc-oa-opendata` native figures + `1` publisher HTTP-200 OA PDF) | **5** PMCID papers `paywalled_or_403` | **46** `no_oa_url` (never bypassed).
- **Panel Extraction**: **1389** panels (**174** full figures + **1215** atomic sub-panels) across **32** papers.
- **Bounded Matching**: **1185** feature-indexed atomic panels | **30,458** intra-paper pairs checked | **2,000** cross-paper shortlisted pairs verified (from `31,149` raw voted pairs) | **337** geometric candidate hits.
- **Visual Verification**: **32 / 32** rendered 300-DPI side-by-side + Inferno diffmap plates (`2.7 MB` total) visually inspected.

## Headline Verdict (0% False-Positive Standard)

- **Confirmed L1 Image Duplications**: **0** (`0` shared with Dongxin Lin, `0` independent)
- **Confirmed L2 Image Duplications**: **0** (`0` shared with Dongxin Lin, `0` independent)
- **All 32 inspected plates** were adjudicated as **BENIGN / FP**: bar chart templates, forest plots, GSEA plots, genome browser annotation tracks, graphical abstracts reusing main schematics, multiplex IF channel splits (`PMC11375053 Fig7`: CD8/CD20/CXCL13/PD1/TIM3 over shared DAPI field), distinct xenograft tumors on shared yellow mat (`PMC9662857`), distinct TMA histology stains in shared zoom frames (`PMC9662857`), and distinct histology grid rows (`PMC8219694`).
- **Prior Official Notice (not counted as a new image hit)**:
  - `2026` | *Molecular Cancer* | `10.1186/s12943-026-02780-w` (`shared_with_Dongxin_Lin=True`): *Correction: METTL3 facilitates tumor progression via an m6A-IGF2BP2-dependent mechanism...*

## Visually Inspected Candidate Plates (32/32)

| Rank | Kind | Paper A vs B | DL Overlap | Inliers | NCC | Verdict | Visual Note |
|---:|---|---|---|---:|---:|---|---|
| 1 | `cross` | `PMC6330501` vs `PMC6276099` | `share/share` | 12 | 0.507 | **BENIGN_FP** | Bar chart template across two papers (y-axis 0-3 vs 0-15, distinct colors/HCT116 & LoVo data). |
| 2 | `intra_xfig` | `PMC12807762` vs `PMC12807762` | `indep/indep` | 63 | 0.927 | **BENIGN_FP** | Legitimate graphical abstract (gkaf1064figgra1) reusing central theRNA schematic box from Fig. 1. |
| 3 | `intra_xfig` | `PMC6589893` vs `PMC6589893` | `share/share` | 18 | 0.709 | **BENIGN_FP** | Bar chart template (shNC/shMETTL3#1 4-group vs siNC/shMETTL3#1 3-group, distinct values). |
| 4 | `intra_xfig` | `PMC6589893` vs `PMC6589893` | `share/share` | 12 | 0.706 | **BENIGN_FP** | Bar chart template (shNC/shMETTL3#1 vs siNC/siIGF2BP2#1, distinct values). |
| 5 | `intra_xfig` | `PMC8899599` vs `PMC8899599` | `share/share` | 42 | 0.571 | **BENIGN_FP** | Legitimate graphical abstract (fx1) matching main mechanism schematic (gr7). |
| 6 | `intra_xfig` | `PMC2958938` vs `PMC2958938` | `indep/indep` | 47 | 0.743 | **BENIGN_FP** | Meta-analysis forest plot template with distinct study rows/pooled ORs. |
| 7 | `intra_xfig` | `PMC6330501` vs `PMC6330501` | `share/share` | 10 | 0.622 | **BENIGN_FP** | Bar chart template (y-axis 0-2.5 vs 0-1.5e4, distinct data). |
| 8 | `intra_xfig` | `PMC2958938` vs `PMC2958938` | `indep/indep` | 56 | 0.680 | **BENIGN_FP** | Meta-analysis forest plot template with distinct study subgroups. |
| 9 | `intra_fliprot` | `PMC6276099` vs `PMC6276099` | `share/share` | 10 | 0.599 | **BENIGN_FP** | Flipped bar chart template (y-axis 0-150 6-bar vs 0-30 4-bar, distinct data). |
| 10 | `intra_xfig` | `PMC6330501` vs `PMC6330501` | `share/share` | 11 | 0.461 | **BENIGN_FP** | Bar chart template (y-axis 0-2.5 vs 0-400, distinct data). |
| 11 | `intra_fliprot` | `PMC6589893` vs `PMC6589893` | `share/share` | 11 | 0.537 | **BENIGN_FP** | Flipped bar chart template (shNC/shMETTL3#1 vs siNC/shMETTL3#1, distinct data). |
| 12 | `intra_xfig` | `PMC6330501` vs `PMC6330501` | `share/share` | 10 | 0.453 | **BENIGN_FP** | Bar chart template (y-axis 0-2.5 vs 0-600, distinct data). |
| 13 | `intra_xfig` | `PMC8025027` vs `PMC8025027` | `share/share` | 39 | 0.614 | **BENIGN_FP** | Shared genome browser gene annotation track across adjacent IGV panels (EMBR-22-e50128). |
| 14 | `intra_xfig` | `PMC8219694` vs `PMC8219694` | `share/share` | 10 | 0.406 | **BENIGN_FP** | Stacked vs colored bar chart template (identical x-axis condition labels, distinct assays/values). |
| 15 | `intra_xfig` | `PMC6330501` vs `PMC6330501` | `share/share` | 12 | 0.474 | **BENIGN_FP** | Bar chart template (y-axis 0-400 vs 0-1.5e4, distinct data). |
| 16 | `intra_samefig` | `PMC6010980` vs `PMC6010980` | `share/share` | 80 | 0.905 | **BENIGN_FP** | Same-figure ChIP-qPCR + gel panels for EN2 with different bar heights and shifted gel band profiles (likely two distinct cell lines; zero cloning evidence). |
| 17 | `intra_samefig` | `PMC11375053` vs `PMC11375053` | `indep/indep` | 24 | 0.904 | **BENIGN_FP** | Same-figure multiplex immunofluorescence channel split (CXCL13 vs PD1 over shared DAPI field). |
| 18 | `intra_samefig` | `PMC11375053` vs `PMC11375053` | `indep/indep` | 14 | 0.917 | **BENIGN_FP** | Same-figure multiplex immunofluorescence channel split (TIM3 vs PD1 over shared DAPI field). |
| 19 | `intra_samefig` | `PMC11375053` vs `PMC11375053` | `indep/indep` | 24 | 0.902 | **BENIGN_FP** | Same-figure multiplex immunofluorescence channel split (TIM3 vs CD8 over shared DAPI field). |
| 20 | `intra_samefig` | `PMC8009229` vs `PMC8009229` | `indep/indep` | 27 | 0.886 | **BENIGN_FP** | Bar chart template (distinct bar heights and significance brackets). |
| 21 | `intra_samefig` | `PMC11375053` vs `PMC11375053` | `indep/indep` | 29 | 0.886 | **BENIGN_FP** | Same-figure multiplex immunofluorescence channel split (CD8 vs CXCL13 over shared DAPI field). |
| 22 | `intra_samefig` | `PMC9662857` vs `PMC9662857` | `share/share` | 83 | 0.805 | **BENIGN_FP** | Distinct xenograft tumor sets photographed on identical yellow mat + ruler template. |
| 23 | `intra_samefig` | `PMC10354418` vs `PMC10354418` | `share/share` | 37 | 0.793 | **BENIGN_FP** | Mechanism table/schematic template (Apoptosis vs Ferroptosis pathways). |
| 24 | `intra_samefig` | `PMC9662857` vs `PMC9662857` | `share/share` | 41 | 0.794 | **BENIGN_FP** | Distinct serial TMA histology stains using identical black zoom-inset frame layout. |
| 25 | `intra_samefig` | `PMC11375053` vs `PMC11375053` | `indep/indep` | 13 | 0.857 | **BENIGN_FP** | Same-figure multiplex immunofluorescence channel split (CD20 vs CXCL13 over shared DAPI field). |
| 26 | `intra_samefig` | `PMC11375053` vs `PMC11375053` | `indep/indep` | 27 | 0.881 | **BENIGN_FP** | Same-figure multiplex immunofluorescence channel split (TIM3 vs CXCL13 over shared DAPI field). |
| 27 | `intra_samefig` | `PMC11375053` vs `PMC11375053` | `indep/indep` | 10 | 0.865 | **BENIGN_FP** | Same-figure multiplex immunofluorescence channel split (CD20 vs PD1 over shared DAPI field). |
| 28 | `intra_samefig` | `PMC6330501` vs `PMC6330501` | `share/share` | 43 | 0.823 | **BENIGN_FP** | Bar chart template (distinct bar heights/error bars/significance brackets). |
| 29 | `intra_samefig` | `PMC6330501` vs `PMC6330501` | `share/share` | 30 | 0.960 | **BENIGN_FP** | Identical rotated x-axis label text crop (OE/DNA-SEPW1P/OE+pcDNA-SEPW1). |
| 30 | `intra_samefig` | `PMC8899599` vs `PMC8899599` | `share/share` | 63 | 0.752 | **BENIGN_FP** | Overlapping sub-panel crop of same TNFR1 IGV track figure (annotation/legend crop artifact). |
| 31 | `intra_samefig` | `PMC8219694` vs `PMC8219694` | `share/share` | 28 | 0.691 | **BENIGN_FP** | Two distinct histology/xenograft grid rows sharing identical condition row labels (Control, LINC-OE, KD control, LINC-KD-1/2). |
| 32 | `intra_samefig` | `PMC6488113` vs `PMC6488113` | `indep/indep` | 198 | 0.890 | **BENIGN_FP** | Two distinct GSEA plots (NES -1.637 vs -1.665, Zero score 11301 vs 11018). |
