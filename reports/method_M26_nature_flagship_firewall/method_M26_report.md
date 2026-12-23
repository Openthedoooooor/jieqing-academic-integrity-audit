# Method Wave M26 — Does High Impact Factor Alone Stop Source Data Fabrication?

> **Strictly Zero-Pre-Subtraction, Blinded, Exact 1:1 Journal-Matched *Nature* Flagship Sub-Journals (`IF 20–60`, 2023–2026, `N = 200`, `891` Excel workbooks, `3,960` worksheets, `seed = 20261223`)**
> - **Blinding Lock**: `blind_grades_locked.json` sealed BEFORE unblinding (`SHA-256 = c3f033666f0cc927...`).
> - **Key Verdict**: High Impact Factor (`IF 20–60`) **WITHOUT** active EMBO-style Excel/pixel curators produces **`3/200 (1.5%)`** verified `L1` (**`3/100 (3.0%)`** Mainland China vs **`0/100 (0.0%)`** US/EU; Fisher **`p = 0.2462`**) and **`4/200 (2.0%)`** `L1+L2`.

## 1. Unbiased Prevalence vs Benchmark Suites

| Cohort | Audited | Workbooks | Sheets | L1 | L1 % (95% Wilson CI) | L2 | L1+L2 % (95% CI) | Overlap Master | Overlap `audit.science` | Novel |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **M26 *Nature* Flagship — Mainland China (`IF 20–60`)** | 100 | 455 | 1992 | 3 | 3.00% (1.03–8.45%) | 0 | 3.00% (1.03–8.45%) | 0 | 0 | 3 |
| **M26 *Nature* Flagship — US/EU (`IF 20–60`)** | 100 | 436 | 1968 | 0 | 0.00% (0.00–3.70%) | 1 | 1.00% (0.18–5.45%) | 0 | 0 | 0 |
| **M26 *Nature* Flagship — Pooled** | 200 | 891 | 3960 | 3 | 1.50% (0.51–4.32%) | 1 | 2.00% (0.78–5.03%) | 0 | 0 | 3 |
| *Comparator:* M16 *Nat Commun* 2025–2026 (CN, Excel-only) | 80 | 204 | 1739 | 7 | 8.75% (4.30–16.98%) | 0 | 8.75% | 2 | 6 | 1 |
| *Comparator:* M16 *Nat Commun* 2023–2024 (CN, Excel-only) | 80 | 209 | 1599 | 5 | 6.25% (2.70–13.81%) | 0 | 6.25% | 3 | 3 | 0 |
| *Comparator:* *EMBO Press* (Active Excel/pixel curation) | 60 | — | — | 1 | 1.67% | 0 | 1.67% | — | — | — |
| *Comparator:* Uncurated Baseline (pre-EMBO benchmark) | 89 | — | — | 11 | 12.36% | 0 | 12.36% | — | — | — |

### Two-Sided Fisher Exact Tests
- **CN vs US/EU (`IF 20–60`, L1 only)**: `p = 0.2462` (`L1+L2`: `p = 0.6212`)
- **CN *Nature* Flagship vs M16 *Nat Commun* 2025–2026 (`7/80 = 8.75%`)**: `p = 0.1116`
- **CN *Nature* Flagship vs M16 *Nat Commun* 2023–2024 (`5/80 = 6.25%`)**: `p = 0.4693`
- **Pooled *Nature* Flagship vs M16 *Nat Commun* 2025–2026 (`7/80 = 8.75%`)**: `p = 0.0069`
- **CN *Nature* Flagship vs *EMBO Press* (`1/60 = 1.67%`)**: `p = 1.0000` (Pooled vs EMBO: `p = 1.0000`)
- **CN *Nature* Flagship vs Uncurated Baseline (`11/89 = 12.36%`)**: `p = 0.0231` (Pooled vs Baseline: `p = 0.0002`)

## 2. Complete Verified Hits Table (Post-Hoc Unblinded & Tagged)

| Blind ID | Grade | Region | Journal | Year | DOI | Mechanism | Retraction | Master | `audit.science` |
|---|---|---|---|---:|---|---|---|---|---|
| `M26-051` | **L1** | Mainland China (CN) | *Nat Cancer* | 2025 | `10.1038/s43018-025-00928-z` | `cross_shRNA_and_gene_clone_plus_hand_offset` | `UNRETRACTED_CLEAN` | NO | NO |
| `M26-007` | **L1** | Mainland China (CN) | *Nat Immunol* | 2024 | `10.1038/s41590-024-01834-9` | `dual_cross_condition_exact_row_clone` | `UNRETRACTED_CLEAN` | NO | NO |
| `M26-052` | **L1** | Mainland China (CN) | *Nat Immunol* | 2025 | `10.1038/s41590-025-02330-4` | `const_ratio_sequencing_qc_synthesis` | `UNRETRACTED_CLEAN` | NO | NO |
| `M26-145` | **L2** | US/EU (US) | *Nat Metab* | 2023 | `10.1038/s42255-023-00919-3` | `cross_metabolite_block_copy_ambiguous` | `UNRETRACTED_CLEAN` | NO | NO |

## 3. Exact Evidence Summaries
- **`M26-051` / `10.1038/s43018-025-00928-z` (*Nat Cancer* 2025, Mainland China, `L1`)**: 00_43018_2025_928_MOESM3_ESM.xlsx (sheet 'Fig 1f', <f>=0): (1) R11 (shSox2) === R12 (shSmarca4) across 9/9 values covering 3 genes x 3 replicates (SYP: -1.80009, -2.27193, -2.06101; CHGA: -1.85674, -2.03588, -1.97131; NCAM1: -1.73624, -1.69265, -1.73945); (2) R03 (EV) SYP === NCAM1 (5.934, -9.340, 1.220); (3) R09 (shOnecut2) NCAM1 = SYP + [-0.20000, +0.40000, 0.00000].
- **`M26-007` / `10.1038/s41590-024-01834-9` (*Nat Immunol* 2024, Mainland China, `L1`)**: 00_41590_2024_1834_MOESM4_ESM.xlsx (<f>=0): (1) sheet 'ED Fig.7' (ED Fig 7b): R13 (IL17) === R25 (IL10) across 12/12 data columns (0 differences, 7-digit floats e.g. 14.20177, 11.75804, 11.19591, 12.04037, 17.29901, 9.707939); (2) sheet 'Fig.3': R28 (Fig 3i) === R32 (Fig 3j) across 12/12 data columns (1.5, 2, 1.25, 0.72, 125.5876, 96.35283, 116.7734, 108.5228, 96.81616...).
- **`M26-052` / `10.1038/s41590-025-02330-4` (*Nat Immunol* 2025, Mainland China, `L1`)**: 05_41590_2025_2330_MOESM3_ESM.xlsx (sheet 'Hi-C', Table S1, <f>=0): ALL 30 non-zero integer sequencing QC metrics of Tumor_Pro_lib2 (col O) equal round(1.13396080 * Naive_lib1 [col B]), CV = 2.13e-5 (total_R1 841,739,975->954,500,139; mapped_R1; global/local R1 & R2; Unmapped_pairs; Low_qual_pairs; Unique_paired_alignments; Valid_interaction_pairs; FF/RR/RF/FR; Dangling_end; Religation; Self_Cycle; Filtered; Dumped 2,625->2,977; rmdup; trans; cis short/longRange).
- **`M26-145` / `10.1038/s42255-023-00919-3` (*Nat Metab* 2023, US/EU, `L2`)**: 01_42255_2023_919_MOESM4_ESM.xlsx (sheet '2C', <f>=0): UDP-GLCNAc (R14-R15) and UDP-Gal (R17-R18) share identical isotopologue values for both shScram (21.5083, 21.7532, 21.5792, 49.9187...) and shAldh18a1 (7.5995, 7.6064, 7.0381, 44.1554...). Conservatively graded L2 pending raw LC-MS peak check.

## 4. Exact 1:1 Journal-Matched Sample (`per_hub_stats.csv`)

| Journal | Mainland China (`n`, L1/L2) | US/EU (`n`, L1/L2) |
|---|---:|---:|
| *Nat Biomed Eng* | 8 (0 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Cancer* | 8 (1 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Cell Biol* | 8 (0 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Chem* | 8 (0 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Chem Biol* | 8 (0 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Genet* | 8 (0 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Immunol* | 8 (2 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Mater* | 8 (0 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Med* | 8 (0 L1, 0 L2) | 8 (0 L1, 0 L2) |
| *Nat Metab* | 7 (0 L1, 0 L2) | 7 (0 L1, 1 L2) |
| *Nat Microbiol* | 7 (0 L1, 0 L2) | 7 (0 L1, 0 L2) |
| *Nat Nanotechnol* | 7 (0 L1, 0 L2) | 7 (0 L1, 0 L2) |
| *Nat Neurosci* | 7 (0 L1, 0 L2) | 7 (0 L1, 0 L2) |

## 5. Key Zero-False-Positive Rejections (0.0% FP Gate)
- `M26-087` (*Nat Cancer* 2025): Live formula `Z31-1.72` = benign qPCR `ΔΔCt = ΔCt − control_mean(1.72)`.
- `M26-163` (*Nat Genet* 2025): Live formula `B5-21` = benign hexaploid wheat gap count (`contigs − 21 chromosomes`).
- `M26-018` (*Nat Nanotechnol* 2026): Row clone `kx=-2` ≡ `kx=+2` = benign band-structure inversion symmetry `E(-k)=E(+k)`.
- `M26-138` (*Nat Microbiol* 2024): Row clone `d=1` ≡ `d=26` across 400 cols = benign circular cell-perimeter wrap-around (`0° ≡ 360°`).
- `M26-041` (*Nat Cell Biol* 2024): Affine `r=1.0` (`nCas9` vs `BE4max`) = single-outlier leverage from `total-read` row (`641,769` vs `2,013,554`); remaining 50 rows are independent integer counts.
- `M26-075` (*Nat Med* 2025): Row clone `ARF1` ≡ `ARF3` = classic proteomics shared razor/unique intensity group.
- `M26-180` (*Nat Metab* 2024): Row clone `IN_GLC` ≡ `hk` = stoichiometric metabolic flux mass balance.
- `M26-189` (*Nat Mater* 2026): Keyboard walk `p_asc=4.1e-95` = `k/36` rounding quantization.
- `M26-023` (*Nat Mater* 2026): Keyboard walk `p_asc=2.8e-233` = `k/41` integer-count quantization.
- `M26-191` (*Nat Cell Biol* 2026): Keyboard walk `p_asc=2.5e-31` = even-hundredth (`k/50`) quantization.
