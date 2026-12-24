# Modality 2 Audit Report — Rank 97: Cheng Xiao (`肖诚`)

- **ORCID**: `0000-0001-9649-7450` | **OpenAlex**: `A5067786455`
- **Affiliations**: Jiangsu Province Key Laboratory of Anesthesiology / School of Anesthesiology, Xuzhou Medical University (formerly Caltech / Rutgers / UMDNJ-NJMS)
- **Seeds**: `10.1038/s41467-025-59857-1` (`PMC12084612`), `10.1371/journal.pbio.3003923` (`PMC13432146`)
- **Disambiguation**: Strict ORCID + PubMed affiliation anchoring (`0` China-Japan Friendship Hospital rheumatology/immunology homonym leakage; `6` ambiguous PubMed homonyms purged).

## 1. Clean Denominators & Era/Role Split

- **Verified career articles**: **67** (`48` with PMCID)
- **OA PMC JATS XMLs parsed**: **45/48** (`43` NCBI + `2` EuropePMC; `3` unavailable)
- **Legal OA ESM files downloaded**: **16/21** (`.docx`/`.xlsx`; `1` docx corrupt central directory noted)
- **Role split (45 XML-parsed)**: `corresponding_last` = 9, `co_corresponding` = 11, `first` = 8, `middle` = 17
- **Era/Geography split (45 XML-parsed)**: `Xuzhou_Med_China` = 23, `US_Caltech_Rutgers` = 21, `US_China_collab` = 1

## 2. Oligonucleotide / BLAST Verification (Human, Mouse, Rat RefSeq)

- **Extracted & BLASTed**: **98** targeting/qPCR oligos (**93** unique sequences) across **3** papers (`PMC13432146`: 36, `PMC13187426`: 4, `PMC11330119`: 58) — **93/93** matched mouse RefSeq (`human=27`, `rat=25`).
- **Same-row `F==R` duplicates**: **0**
- **Clean papers**: **2/3** (`PMC13432146` seed paper: 36/36 on-target CLEAN; `PMC13187426`: 4/4 on-target CLEAN)
- **Flagged paper (`L1` — Priority Investigation): 1/3**

### `PMC11330119` — *Fundamental Research* (2024), `10.1016/j.fmre.2023.05.020`
- **Role / Era**: `co_corresponding` (pos 5/6) | `Xuzhou_Med_China` | **Live Crossref check**: unretracted, `updated-by = 0`, `update-to = 0`
- **Unit 1 (`Cd68` Forward = `Iba-1` Reverse cross-gene copy-paste)**:
  - Table 1, Row 1 (`Iba-1` / `Aif1`): F `GGATTTGCAGGGAGGAAAAG`, R **`TGGGATCATCGAGGAATTG`** (0 mm to mouse `Aif1` `ENSMUSG00000024397`, +/−).
  - Table 1, Row 2 (`Cd68`): F **`TGGGATCATCGAGGAATTG`** (exact duplicate of `Iba-1` Reverse; 0 mm to `Aif1` minus strand, NOT `Cd68`), R `ATTTGAATTTGGGCTTGGAG` (0 mm to `Cd68` `ENSMUSG00000018774`, minus strand). Cannot amplify `Cd68` mRNA.
- **Unit 2 (`Hspb1` → `Hsbp1` wrong-gene primer pair substitution)**:
  - Table 1, Row 14 (declared as `Hspb1` / HSP27): F `GACATGAGCAGTCGGATTGA` and R `GGATGGGGTGTAGGGGTACT` both have **3/3 exact 0-mm hits to mouse `Hsbp1` (`ENSMUSG00000031839`, heat shock factor binding protein 1)** on +/− strands, and **0** hits to `Hspb1`.
- Remaining 27/29 rows in Table 1 are verified on-target (`Ligp1` is a minor uppercase-I OCR variant of `Iigp1`; `Gapdh` uses the universal PrimerBank mouse pair).

## 3. ICLAC v14 Cell Line Screen (`L2`)

- **Register**: **608** entries (`560` Table-1 + `48` Table-2), hyphen/whitespace normalized.
- **Result**: **45/45 CLEAN (0 raw hits, 0 L2 hits)**. Electrophysiology/in vivo circuit neuroscience corpus with no misidentified cell line mentions.

## 4. `statcheck` & Mathematical Reporting Consistency (`L2`)

- **Statistics checked**: **872** `F`-tests, **7** percentage-fraction checks across 45 XMLs (`17` raw alerts; **2** whitespace-regex FPs in `PMC11330119` cleared: `P = 0. 05` and `P = 0. 42`).
- **Decision-flipping `F`-test reporting discrepancies (`L2`, all likely typographical errors; unretracted, `updated-by=0`)**: **3/45 papers** (all `Xuzhou_Med_China`):
  1. `PMC13432146` (*PLOS Biology* 2026, `corresponding_last` 12/12): `F(50, 810) = 1.26, P = 0.011` (`p_calc = 0.1113`, decision flip; likely typo such as `F=1.56`). Also `F(1, 14) = 19.68, P = 0.04` (`p_calc = 0.000564`) and `F(1.901, 11.41) = 5.22, P = 0.006` (`p_calc = 0.0257`).
  2. `PMC12091829` (*PLOS Biology* 2025, `co_corresponding` 6/7): `F(2, 27) = 52, P = 0.60` (`p_calc = 5.5e-10`; almost certainly missing `0.` typo for `F = 0.52`, which gives `P = 0.6004`). Also `F(2, 20) = 3.07, P = 0.04` (`p_calc = 0.0687`).
  3. `PMC9755217` (*Nature Communications* 2022, `co_corresponding` 6/7): `F(1, 8) = 1.69, p = 0.023` (`p_calc = 0.2298`, decision flip; likely digit typo such as `F = 7.69`).
- **US era (`US_Caltech_Rutgers`, n=21 XMLs) & `US_China_collab` (n=1 XML)**: **0 `L1`, 0 `L2`**.

## 5. Summary & Hygiene

- **Verified counts**: **1 `L1` paper (2 units)** + **3 `L2` statcheck-typo papers** + **0 `L2` ICLAC papers**.
- **Hygiene**: `0` absolute server paths, `0` raw email addresses in synced deliverables.
