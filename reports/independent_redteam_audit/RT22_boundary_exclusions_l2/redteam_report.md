# RT-22 Reverse-Direction Boundary Audit Report

**Scope**:
- **(A) All 73 unique purged DOIs** in `retracted_fp_exclusions.json` (`62` `retracted_fp_dois` + `3` `notice_dois` + `8` `non_mainland_leaks` + `1` `demote_l1_to_l2_dois` = `74` entries, `1` overlap: `10.3389/fimmu.2024.1476479`).
- **(B) Stratified Reverse-Audit of `1,083` Pure L2 Papers**: `65` ICLAC L2 (`57` live NCBI JATS XMLs fetched on R2), `25` Excel L2, `15` Statcheck L2, and `12/12` (100% census) Image L2.

**Compute**: R2 (`104` CPUs, `<=6` threads) for live Crossref, EuropePMC, NCBI E-utilities `efetch`, and iProX ProXI API verification.

---

## Executive Verdict Summary

| Audit Track | N | Sound / Verified | Confirmed FP | Missed-L1 / Over-Demoted / Borderline | Key Finding |
|---|---:|---:|---:|---:|---|
| **(A) Purged DOIs (All)** | **73** | **71 (97.3%)** | — | **1 cross-modal conflict + 1 borderline** | `Nature 2025` (`40011786`) demoted by ADV-4 (Excel) but **confirmed L1 by ADV-5 (BLAST)**! |
| **(B1) ICLAC L2 (XML)** | **65** (`54` matched) | **53/54 (98.1%)** | **1/54 (1.9%)** | `1` disclosed ICLAC citation (`PMC9569201`) | `10.1038/s41598-026-55196-3` (`PMC13470208`) is a classic single Intro-only `MKN28` mention FP! |
| **(B2) Excel L2** | **25** | **13** (`+6` blank summary) | **2 benign traps** | **4 missed-L1 candidates (16.0%)** | `10.1038/s41589-026-02195-0` (*Nat Chem Biol* 2026) has exact `(Rep1+Rep2)/2` IEEE-754 half-sum artifacts parked in L2! |
| **(B3) Image L2 (100% Census)** | **12** | **5** (`+3` blank summary) | `1` meta-note misfile | **3 missed-L1 candidates (25.0%)** | Undisclosed triple GAPDH reuse, same-row hflip, and vertical-flipped DAPI half-patched corrigendum all parked in L2! |
| **(B4) Statcheck L2** | **15** | **4** (`+10` blank summary) | `0` | `1` double decision-error borderline | Properly conservative L2 grading overall (`10/15` blank summaries). |

---

## Part A: All 73 Unique Purged DOIs

### Verified Sound Purges (71/73 = 97.3%)
- **`ADV-12` (34 M13 closed-form FPs)**: Sound (`21` `z_labeled_as_Wald`, `5` `profile_likelihood_CI`, `4` column shifts, `2` `chi2_labeled_as_Z`, `1` double-hyphen `--`, `1` `linear_beta_as_OR`).
- **`ADV-13` (13 M2 ML/diagnostic FPs)**: Sound under 0%-FP policy (`7` benign tie/saturation, `3` P-value/review table, `2` multiclass merged cell, `1` CV fold averaging).
- **`ADV-11` (8 iProX mirror-lag FPs)**: **Re-verified live on R2** via `https://www.iprox.cn/proxi/datasets/{PXD}`: **6/8 HTTP 200 with full ProteomeXchange accession & metadata** (`PXD044955`, `PXD059700`, `PXD065595`, `PXD052275`, `PXD035912`, `PXD056832`); negative control `PXD99999999` returned `accession=null`; `2/8` (`PXD059071`, `PXD058892`) had transient timeout (`-1`, previously HTTP 200 in ADV-11).
- **`ADV-18` (8 `non_mainland_leaks`)**: **100% (8/8) re-verified live on R2 via EuropePMC**: `7/8` confirmed `has_cn_aff=False` (`1` HK/TW/MO+USA: `10.1038/s41590-023-01640-9`; `6` pure US/UK/CH); `1/8` (`10.3389/fimmu.2024.1476479`) confirmed Crossref `404` / EuropePMC not found (ghost/mismatched DOI).
- **`ADV-17`/`ADV-18` (3 `notice_dois`)**: **100% (3/3) re-verified live on R2 via Crossref/EuropePMC**: all 3 titles start with `"Author Correction"`.
- **`ADV-14` (2 closed-form FPs)**, **`ADV-1` (1, also 2026 Correction `10.1186/s12943-026-02719-1`)**, **`ADV-7` (1 CV fold averaging)**, **`ADV-16` (1 Neuron modality mislabel, 0 open Excel files)**: All confirmed sound.

### Critical Reverse-Audit Findings in Part A (2/73)
1. **`OVER_DEMOTED_CROSS_MODAL_CONFLICT` — `10.1038/s41586-025-08656-1` (PMID `40011786`, *Nature* 2025)**:
   - `ADV-4` placed this DOI in `demote_l1_to_l2_dois` solely because its **Excel** finding (`=1-E4/D4`) was a benign drag-formula typo.
   - **However, `ADV-5` (`BLAST Top-50`, #09) independently graded the *exact same paper* `PRIORITY_CONFIRMED_MISMATCH`** (`NC` non-target control siRNA microinjected into mouse zygotes matches mouse `Bbx`, `NM_027444.3`, at **0/23 mm**!).
   - *Code-level note*: `build_live_meta_analysis.py` only purges `retracted_fp_dois | notice_dois | non_mainland_leaks` (NOT `demote_l1_to_l2_dois`), so the paper was not deleted — but the manifest conflates **Excel-level demotion** with **paper-level demotion**.
2. **`QUALIFIED_BORDERLINE_PURGE` — `10.1038/s41467-025-62448-9` (`ADV-10`, *Nat Commun* 2025)**:
   - `TPM/FPKM` constant ratio and `GO_result` repeats are legitimate FPs, but `ADV-10` admits the original `MOESM8 Figure3 Col I` anomaly (249 formulas) was *not* reproduced in its quick-scan and provisionally purged the paper pending manual `MOESM8` check.

---

## Part B: Reverse-Direction Audit of Pure L2 Papers (`1,083` Pool)

### 1. ICLAC Misidentified Cell Lines L2 (`331` total; `65` sampled; `57` live NCBI JATS XMLs)
- **53/54 (98.1%) matched papers genuinely used the ICLAC Table-1 cell line in Methods/Results/Figures**:
  - `52` `CONFIRMED_METHODS_RESULTS_USE` (0 false exclusion statements!).
  - `1` `OTHER_SECTION_ONLY_CHECK` (`10.3389/fphar.2024.1438819` / `PMC11637861`, genuine `SMMC7721` clonogenic survival assay).
- **1/54 (1.9%) CONFIRMED Classic Intro-Only Regex FP (`RETRACT_CLAIM_FP`)**:
  - **`10.1038/s41598-026-55196-3` (`PMC13470208`, *Scientific Reports* 2026)**: `MKN28` appears **exactly once**, in the **Introduction**, citing prior literature on `SERPINI1`. Zero hits in Methods, Results, Figures, or Tables!
- **1 Notable Disclosed-Use Edge Case**:
  - `10.1155/2022/1315677` (`PMC9569201`, 2022): Uses `BGC-823` in 6 Methods + 3 Results + 2 Fig/Table hits **while explicitly citing `http://iclac.org/`** in Methods.
- **Residual**: `3` `NO_KNOWN_ICLAC_HIT_IN_XML` (rarer lines outside our 49-alias regex, e.g., `EPC`), `5` `NO_PMCID`, `1` `NO_FULLTEXT_XML`, `2` `TARGET_TERM_UNSPECIFIED_IN_SUMMARY`.
- **Documentation debt**: `23/65` (`35.4%`) sampled ICLAC rows had empty `summaries` (`[]`).

### 2. Source Data Excel L2 (`291` total; `25` sampled)
- **4/25 (16.0%) Potential Missed-L1 / Under-Graded Candidates**:
  1. **`10.1038/s41589-026-02195-0`** (*Nat Chem Biol* 2026): **0 formulas across all 12 MOESM files; `Fig. 3l` `WT Rep 3 == (Rep 1 + Rep 2)/2` EXACTLY across 9/9 concentrations retaining IEEE-754 half-sum artifacts (`6.300000000000001`, `99.85499999999999`).** Classic hard-core L1 synthetic-midpoint signature parked in L2!
  2. **`10.1371/journal.pgen.1007993`** (`PMC6438577`, *PLoS Genet* 2019): 3 cross-gene, cross-figure 4-cell qPCR Cq exact clones (`DFR Col-0 High light == LDOX Col-0 Control`, `LDOX == MYB75`).
  3. **`10.1038/s41467-023-41833-2`** (`PMC10539295`, *Nat Commun* 2023): 114 consecutive 15-digit paired float duplicates (`GL`/`GW` wheat grain).
  4. **`10.1038/s41467-020-15920-7`** (*Nat Commun* 2020): Two duplicated multi-point control curves (`Fig. 2i` 5-pt + `Fig. 4g` 7-pt).
- **2/25 (8.0%) Benign FP-Trap Candidates inside L2**:
  - `10.1038/s41467-023-36736-1`: Erroneous live `=AVERAGE(...)` formula bug (`FP-1`).
  - `10.1038/s41467-026-71941-8`: `"Likely legitimate shared in vivo baseline animals"` (`FP-2`).
- **6/25 (24.0%)** had blank `summaries`.

### 3. Image Forensics L2 (`12/12` — 100% Census)
- **3/12 (25.0%) Clear Borderline / Under-Graded Missed-L1 Candidates**:
  1. **`10.3390/microorganisms14081852`** (`PMC13515712`, 2026): `INTRA_PAPER_UNDISCLOSED_TRIPLE_GAPDH_REUSE_ALL_3_WB_FIGS`.
  2. **`10.1002/advs.202409744`** (`PMC11792037`, 2025): `intra_paper_intra_figure_same_row_hflip_merge_vs_single_channels`.
  3. **`10.3389/fcell.2020.00569`** (`PMC7358314`, 2020): Half-patched corrigendum with **vertically flipped DAPI** in Fig. 2C (`263/273` inliers = `96.3%`, NCC = `0.9330`).
- **1/12 (8.3%) Ledger Meta-Row Misfile**: `10.1038/s41467-021-26871-y` stores a 3-paper Jing Liu correction summary inside one DOI row.
- **3/12 (25.0%)** had blank `summaries`.

### 4. Statcheck L2 (`34` total; `15` sampled)
- Grading is properly conservative overall (single-digit typos, non-decision mismatches, GG-correction offsets).
- `1/15` notable boundary case: `10.3389/fpsyg.2015.00979` (`PMC4496554`) contains **two** repeated-measures ANOVA decision errors (`P > 0.05` despite `p=0.0065` and `p=0.0028`) with mismatched `eta_p^2`.

---

## Actionable Recommendations
1. **Fix `retracted_fp_exclusions.json` schema**: tag `demote_l1_to_l2_dois` entries by **modality** (`10.1038/s41586-025-08656-1` is L2 in Excel, **L1 in BLAST**).
2. **Manually re-inspect `MOESM8 Figure3 Col I`** in `10.1038/s41467-025-62448-9` before making its ADV-10 purge permanent.
3. **Add a Methods/Results section filter to the ICLAC scanner** to eliminate Intro-only mentions like `10.1038/s41598-026-55196-3` (~`1.9%` estimated FP rate).
4. **Promote-review queue**: inspect the `7` under-graded L2 papers (`4` Excel, especially `10.1038/s41589-026-02195-0`, + `3` Image) and clean up the `1` meta-note row (`10.1038/s41467-021-26871-y`).
5. **Backfill blank L2 summaries** (`66.7%` Statcheck, `35.4%` ICLAC, `25.0%` Image, `24.0%` Excel) using the same pipeline ADV-18 used for L1.
