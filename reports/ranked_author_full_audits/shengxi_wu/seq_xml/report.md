# Modality 2 Audit Report — Shengxi Wu (武胜昔, Rank 63)

- **Author**: Shengxi Wu (`ORCID: 0000-0002-3210-9567`, `OpenAlex: A5100770373`)
- **Affiliation**: Air Force Medical University / Fourth Military Medical University
- **Scope**: Primer/siRNA/sgRNA BLAST (Human + Mouse + Rat RefSeq RNA) + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 & Clinical/ML Math (`statcheck`)

## 1. Clean Denominators
| Metric | Count |
|---|---:|
| Raw candidates (EuropePMC ORCID + AFMU/FMMU) | 260 |
| Verified papers | 241 |
| Papers with PMCID (OA candidates) | 130 |
| JATS XML fetched & audited | 100 |
| ESM `.docx/.xlsx` files downloaded & parsed | 29 (across 12 papers) |
| Papers with extracted oligos | 26 |
| Unique `(pmcid, seq)` oligos BLASTed | 269 |
| RefSeq RNA DBs used | human, mouse, rat (167,574 *Rattus norvegicus* transcripts) |
| ICLAC v14 register scanned | 560 Table-1 + 48 Table-2 entries |
| Test statistics checked (`statcheck`) | 50 |
| OR/HR/RR 95% CIs checked | 0 |

*Species mentions in audited XMLs*: mouse (`87`), human (`74`), rat (`63`).

*Note on author-role breakdown (`n=100` audited XMLs)*: `co_corresponding`: 34, `corresponding_last`: 21, `middle`: 38, `first`: 1, `unknown`: 6.

## 2. Verified Findings

### A. Sequence / Primer BLAST (`L2` — 1 corresponding-author paper, 2 mislabelled primer pairs / 4 primers)
1. **`PMC13644509`** (*Fundamental Research*, 2025, DOI `10.1016/j.fmre.2025.09.011`, Shengxi Wu = **corresponding author, 12/13**)
   - **Pair 1 (`SW-SEQ-001`, `L2`)**: Section 2.8 labels `5′-CCGGGATTGGTTGGCTTCAA-3′` (F) / `5′-AATGCTGCGAAACTTTGGTTTT-3′` (R) as **`for Sytl4`** (second occurrence in the same sentence). Local `blastn` maps **both** primers with **0 mismatches** to mouse **`Pde1a`** (and 1 mm to rat `Pde1a` `XM_087654613.1`/`XM_087654612.1`), **not** `Sytl4`. (The first `Sytl4` pair earlier in the sentence genuinely matches mouse `Sytl4`.)
   - **Pair 2 (`SW-SEQ-002`, `L2`)**: Section 2.8 labels `5′-ACCAGTACCCCTTCACAGGA-3′` (F) / `5′-TTGCTGAATTGAACGTGTACC-3′` (R) as **`for Gria1`** (second occurrence in the same sentence). Local `blastn` maps these primers to mouse **`Homer1`** (0 mm F+, 1 mm R-; 0 mm rat `Homer1` `XM_006231775.6`), **not** `Gria1`. (The first `Gria1` pair earlier in the sentence genuinely matches `Gria1`.)
   - *Fair attribution*: Consistent with copy-paste / editorial mislabelling errors when compiling the primer list (both gene names appear twice in the same paragraph).

### B. ICLAC v14 Misidentified Cell Lines (`L2` — 0 verified hits)
- **Table 1 (`no_authentic_stock`, `L2`)**: **0 / 100** verified hits.
- **Table 2 (`authentic_stock_known`)**: **0 / 100** verified hits (2 raw regex matches on token `207` were `[207]` citation number in `PMC10529758` and `207.7 ± 28.16 cells/mm2` density measurement in `PMC5562971`, both eliminated).

### C. Clinical / ML Math & `statcheck` (`L3` — 1 middle-author paper, 2 gross inconsistencies)
1. **`PMC2763217`** (*PLoS ONE*, 2009, Shengxi Wu = **middle author**)
   - **`SW-STAT-001` (`L3`)**: Reported *"no significant effects of treatment [F (6, 280) = 2.473, p>0.05]"* → exact upper-tail **`p = 0.02396`** (`< 0.05`).
   - **`SW-STAT-002` (`L3`)**: Reported *"interaction between treatment and day [F(12, 160) = 7.092, p>0.05]"* → exact upper-tail **`p = 2.84e-10`** (`< 0.0001`). Note also denominator df `160` differs from `280` in the same two-way ANOVA.
   - *Minor inconsistencies*: `0 / 50`. *OR/HR/RR CI errors*: `0`.

## 3. False-Positive Exclusions (0% FP Control)
- Bacterial 16S rRNA primers (`PMC11411162` × 2, `PMC13200307` × 1) and sequencing adapter (`PMC13748661` × 1) excluded as non-mammalian/non-RefSeq.
- Valid gene aliases confirmed (`BKCa`=`Kcnma1`/`Kcnmb1-4`, `iNOS`=`Nos2`, `Cd206`=`Mrc1`, `tuj1`=`Tubb3`, `GPR43`=`Ffar2`, `GPR109`=`Hcar2`, `IL-1β`=`Il1b`, minor typo `Wn9a`=`Wnt9a`).
- 2 ICLAC regex matches on `207` excluded (citation/density measurement).
