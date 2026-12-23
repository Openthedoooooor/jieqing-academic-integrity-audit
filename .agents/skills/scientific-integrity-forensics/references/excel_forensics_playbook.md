# Source Data Excel Forensics Playbook (12 Detectors & 10 FP Traps)

This reference documents the exact mathematical detectors and false-positive rejection rules proven across **38,951+ OOXML workbooks and 838 strictly deduplicated unretracted Excel L1 papers at 0.0% FP**.

---

## Part A: The 12 Proven Source Data Excel Detectors

### 1. Exact Cross-Group / Cross-Figure / Cross-Organ Block Cloning (`85.2%` of Excel L1s)
- **Mechanism**: Copying an intact vector or block (`>= 4` continuous multi-decimal floats, or `>= 10` moderate-precision values) across supposedly independent genes, cell lines, mouse cohorts, treatments, or figures.
- **High-Precision Signature**: Matching `>= 5` consecutive floats with `>= 4` decimal places (probability of coincidental IEEE-754 collision `< 10^-20`), especially when paired assays in the same figure differ completely.
- **Verification**: Confirm `<f> == None` and check figure legends to rule out shared control panels (e.g., same `Vehicle` curve plotted across two panels for visual reference).

### 2. Constant-Offset Shift & Decimal-Tail Lock (`25.8%` of Excel L1s)
- **Mechanism**: Creating a new experimental group by adding/subtracting round integers or fixed constants (`+10, -20, +0.5, -1.000000, +1000`) to an existing group while preserving all trailing high-precision digits (`4–15` decimal places).
- **Math Rule**: Compute pairwise column/row differences `Δ_i = y_i - x_i`. Flag when:
  - All `Δ_i` equal the exact same constant `c` (`max|Δ_i - c| < 1e-9`) across `>= 4` high-precision (`>= 4 dp`) rows; OR
  - Heterogeneous round-number edits (`Δ_i ∈ Z` or multiples of `0.1 / 0.01 / 10 / 100`) preserve exact trailing fractional mantissas (`frac(y_i) == frac(x_i)` to `>= 4 dp`) across `>= 5` cells (`p < 10^-20`).
- **Hall-of-Fame Archetypes**: Hand-deleting tens digits (`42.707 -> 32.707`, `59.01634 -> 9.01634`), or `+10M / -40M / +1M` peak-area shifts preserving 14 IEEE-754 digits.

### 3. Zero-Formula Constant-Ratio (`B = k × A`) & 1D Affine Synthesis (`y = a x + b`) (`11.5%` of Excel L1s)
- **Mechanism**: Synthesizing an entire mutant/drug/replicate series by multiplying or affinely transforming another series, then pasting values (`<f> == None`).
- **Math Rule**: For pairs of non-identical series (`n >= 6`), test `CV(y_i / x_i) < 1e-4` (constant ratio) or linear regression `|r| > 0.99999` with `max_residual < 1e-4 * std(y)` across distinct biological groups/replicates.
- **Devastating Check**: Test if `t < 0` **pre-injection baseline noise** (e.g., SPR/DRIFTS/electrochemistry) ALSO obeys `B = k × A` with `r = 1.000000000` — physically impossible under real instrument noise!

### 4. Hardcoded Symmetric Midpoints (`[M - δ, M, M + δ]`) & Dyadic Replicate Inflation (`7.0%` of Excel L1s)
- **Mechanism**: Inflating `n = 2 -> 3` or `n = 3 -> 6` by inserting exact arithmetic midpoints `r_3 = (r_1 + r_2) / 2` or dyadic fractions (`±0.5d, ±0.25d, ±0.125d`) with `<f> == None`.
- **Precision Tell ("Half-Unit Parity Leak")**: When original balance/instrument readings have `k` decimal places (e.g., `0.01 g` weights or integer GC-MS counts), synthetic midpoints expose impossible `k+1`-th decimal `...5` half-units ONLY in the fabricated replicate or timepoint (e.g., `.xxx5` follicle lengths, `.5` GC-MS peak areas, `.xx5 g` Week-1 mouse weights).
- **Significance Impact**: Always recompute the published t-test/ANOVA after deleting the synthetic midpoints; frequently collapses published `p < 0.01` straight to `NS (p > 0.05)`.

### 5. Calibrated Keyboard-Walk / Numpad Adjacency (`SEQ6` & `|d1-d2| <= 1`) (`9.5%` of Excel L1s)
- **Mechanism**: Typing fake numbers directly on a QWERTY top row (`123456`, `654321`, `9283`, `2145`) or numeric keypad (`|d_1 - d_2| <= 1`, Manhattan distance `<= 1`, or `.12/.23/.34/.45/.56/.67/.78/.89` ascending decimal endings).
- **Calibration Rule**: Under uniform decimal digits, `{.12, .23, .34, .45, .56, .67, .78, .89}` has exact null probability **`8%`**, and adjacent digit pairs `|d_1 - d_2| <= 1` have exact null probability **`28%`**. Require strict binomial significance **`p < 10^-10`** across `>= 25` independent cells AND confirm absence of instrument quantization.

### 6. Clinical Patient Cohort Duplication & Excel Drag-Fill (`8.4%` of Excel L1s)
- **Mechanism**: Cloning patient rows across multiple continuous lab panels (e.g., 9 blood-biochemistry analytes or 69 whole-slide pathomics features) under different patient IDs/sexes/ages, OR accidentally dragging a row down in Excel causing consecutive **`+1.00`** increments across every lab column (`c107 -> c108 -> c109`).
- **Privacy Rule**: If patient names/hospital IDs appear in supplementary tables, **immediately redact/anonymize PII** in all logs and reports.

### 7. Live OOXML Fabrication Formulas (`<f>`) (`2.3%` combined w/ comments)
- **Mechanism**: Authors forget to paste-values, leaving live formulas inside `sheet*.xml` such as `=AH81+6`, `=E14*1.1211`, `=AVERAGE(I5,90)`, or `=F16*1.003187` inside raw biological replicate columns.
- **Filter**: Exclude benign statistical summary rows (`SUM`, `AVERAGE(full_group)`, `STDEV`, fold-change `=B2/$B$2`, unit conversion `=E3*0.1296`). Flag formulas that add/multiply hardcoded magic constants to another treatment group or average a cell with a hardcoded literal.

### 8. `xl/comments*.xml` & `xl/threadedComments/*.xml` Forensics
- **Mechanism**: Unremoved author/AI review notes left inside Excel comment XMLs (e.g., `"教学用途合成值...重算 p_fdr=0.0500"`, `"异常数据，改用均值"`, `"这张图和图B的顺序不一样"`).
- **Empirical Calibration (`38,951` workbooks audited)**: Explicit fabrication confessions are ultra-rare (`~0.003%`) but ultra-high-specificity (`~100%` precision once manually triaged). Always inspect all comments; most (~95%) are benign instrument/Metascape tooltips or valid clinical annotations.

### 9. `docProps/core.xml` Metadata Forensics (`creator`, `lastModifiedBy`, `openpyxl`)
- **Use Properly**:
  - Cross-paper author attribution (identifying the exact trainee who created/edited workbooks across a multi-year lab series).
  - Detecting programmatic Python synthesis (`<dc:creator>openpyxl</dc:creator>` paired with 17 exact affine pairs across unrelated assays).
  - **CRITICAL GUARDRAIL**: Clean AI container metadata (`<dc:creator>OpenAI</dc:creator>` or `OpenAI Codex`) was empirically proven to occur in **100% numerically clean papers** — NEVER flag metadata alone without independent numerical fabrication!

### 10. ImageJ / Fiji Internal Consistency Contradictions (`IntDen` vs `RawIntDen` vs `Area × Mean`)
- **Mechanism**: ImageJ exports uncalibrated intensity tables where `IntDen === RawIntDen` and `Area × Mean ≈ IntDen` on every authentic row. Hand-editing `IntDen` (e.g., changing `20,760,484` to `27,760,484`, exact `+7,000,000`) to shrink SD or inflate significance leaves `RawIntDen` untouched!
- **Rule**: Flag any ImageJ sheet where `>= 80%` of rows satisfy `IntDen === RawIntDen` (within `1e-4`), yet `1–5` isolated rows break abruptly and feed directly into downstream normalization formulas.

### 11. Before-and-After Peer-Review Double-Upload Workbook Diff
- **Mechanism**: Authors accidentally upload BOTH an earlier pre-revision workbook (`MOESM1`) and a post-revision workbook (`MOESM4`) sharing identical `created` timestamps and `lastModifiedBy`.
- **Rule**: When a paper contains `>= 2` `.xlsx` files sharing `>= 50%` bit-identical multi-decimal cells (including sibling replicates inside the exact same `n=3` groups, ruling out genuine re-experiments!), test whether the selectively altered `1%–20%` of cells move **strictly unidirectionally** toward statistical significance (binomial test `p = 2^-k`) and flip non-significant tests (`p > 0.05`) into significance (`p < 0.05`).

### 12. Raw-GEO / Public-Omics vs Source-Data Machine-Epsilon Verification & `0-mod-3` qPCR
- **Raw GEO Cross-Check**: Download the paper's own public GEO/SRA processed matrix and align samples to the Excel Source Data (`<= 1e-14` IEEE-754 match on unaltered rows) to pinpoint single-sample overwrites that flip p-values (`P = 0.065 -> 0.0049`).
- **Physical/Mathematical Impossibilities**: `SEM > Mean` on non-negative counts/rates, `Simpson index == Shannon index` violating `Simpson <= 1`, `calc. pI = 17.18` (> 14!), `# Peptides > # PSMs`, `2^-ΔΔCt` mismatch by `27×–46×`, or `0-mod-3` qPCR triplet back-generation.

---

## Part B: The 10 Most Dangerous Benign False-Positive Traps (ALWAYS Reject!)

1. **Shared Control Curves / Pre-Treatment Baselines**: Same `Vehicle`, `WT`, or `Day-0` control plotted across two adjacent sub-figures for reader comparison.
2. **Multiplicative Dilution Grids / Plate Standards**: Exact ratios `1:2, 1:3, 1:10` or integer multiples of a `0.003` serum-dilution step.
3. **Currency / Physical Unit Conversions**: Live formulas like `=E3*0.1296` (CNY -> EUR), `=1000*I/D` (FPKM/RPKM gene-length normalization), or `=Area(Day7)/mean(Day3)*100%`.
4. **Instrument Quantization / Scanner Saturation**: 16-bit microarray ceiling (`65535`), flow-cytometry `0.00%` floor, or metagenomic `k/3, k/6` small-integer fractions.
5. **1D Geometry / Algorithmic Identities**: Triangle identities `|a - c_1| ± |a - c_2| = const`, RL `cummax` policies, `Carc = 100 - sum(other%)`, or symmetric protein-protein interaction (`PPI`) matrices.
6. **Benign `=AVERAGE` / `=SUM` / `=STDEV` Summary Columns**: Standard Excel summary formulas (always check whether the formula covers the full replicate range vs secretly dropping 1/3 replicates!).
7. **Duplicate File Uploads by Publishers**: Identical `MOESM6` and `MOESM7` binary uploads (at most packaging note, NEVER L1 fabrication).
8. **Overlapping Patient Subgroups**: Comorbid clinical subgroups deliberately stratified from the same declared cohort (`Subject_ID` matches explicitly).
9. **Paralogous / Segmental-Duplication Genomic Loci**: Tight tracking between two off-target genomic sites (`OT103`/`OT108`) with near-identical sequence homology.
10. **Clean AI-Generated Excel Containers**: `<dc:creator>OpenAI</dc:creator>` or `openpyxl` with 100% authentic, non-cloned experimental numbers.
