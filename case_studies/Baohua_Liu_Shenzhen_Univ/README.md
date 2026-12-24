**[简体中文](../../具体案例/刘宝华_深圳大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Baohua Liu (Shenzhen University Health Science Center): Full-Career Three-Modality Research Integrity Dossier

**ORCID:** `0000-0002-1599-8059` · **OpenAlex:** `A5100700999` · **Verified Institutional Trajectory:** Peking University (B.S., 1995–1999) → University of Hong Kong, Zhongjun Zhou Lab (PhD/Postdoc, 2003–2013) → Shenzhen University Health Science Center (PI, 2014–present) · **Disambiguated Primary Corpus:** `139` primary works (`143` deduplicated records incl. `4` official notice records; `152–180` homonyms purged across modalities) · **Last Updated:** 2026-12-24

> **At a Glance:** Anchored to **ORCID `0000-0002-1599-8059`** and **OpenAlex `A5100700999`** with **`152–180` unrelated homonyms purged**, Baohua Liu's retained career bibliography (primary Excel/notices track: **`139` primary works / `143` deduplicated records**) records **`0` Retractions**, **`0` Expressions of Concern**, and **`5` Author Corrections/Corrigenda** (2020–2026). Across three legally open-access forensic modalities, the evidence reveals a stark **cross-modality divergence**: **(1) Source Data Excel OOXML forensics** across **`17` papers (`77` `.xlsx` workbooks)** confirms **`4/17` (`23.5%`)** with severe, formula-free (`<f>=0`) exact numeric duplications—including **`2` brand-new `corresponding_last` *Nature Communications* 2026 discoveries**, **`1` half-patched *Nature Metabolism* 2025 post-correction residual**, and **`1` dual-modality *Nature Communications* 2026 seed**—alongside **`1` secondary-review paper** and **`12/17` (`70.6%`)** verified clean controls. **(2) Oligo BLAST & PMC JATS XML forensics** across **`67` full-body XMLs** and **`28` oligo-bearing papers (`668` entries)** uncovers **`1` brand-new `corresponding_last` *Nature Aging* 2023 `P21` `F == R` non-amplifying primer pair** (left unpatched by its Dec 2023 GEO Correction), adds a **second-modality `siCK2α-2` copy-pasted antisense / off-target sense hit** on seed `PMC13582914`, and flags **`1` `corresponding_last` *Communications Biology* 2021 paper** describing HeLa-contaminated **`LO2`** cells as *"noncancerous"* normal controls *"obtained from ATCC"* (secondary review), with **`0/67` (`100.0%` clean)** closed-form math / `statcheck` errors. **(3) Legal OA image forensics** across **`65` papers / `3,831` atomic sub-panels** returned **`0/65` (`100.0%` clean)** after native-DPI checks and visual inspection of **`23/23` high-resolution plates**.

![Baohua Liu Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Institutional Trajectory & Official Notice Census

### A. Cross-Database Disambiguation Funnel & Dual-Affiliation Verification

Because `"Baohua Liu"` collides heavily with unrelated scholars in materials science, colorectal surgery, and institutions such as Yanshan University, Jiangsu Normal University, and Hong Kong Polytechnic University, every record was anchored to **ORCID `0000-0002-1599-8059`** and verified HKU/SZU affiliation trajectories, purging **`152–180` exact-name homonyms** across tracks. One dual-affiliation paper (`10.1016/j.dci.2016.08.010` and its 2025 corrigendum, *Dev Comp Immunol*, planarian lectin) was verified via raw PubMed XML as genuine Baohua Liu (Shandong University of Technology Anti-Aging & Regenerative Medicine Research Institution + Shenzhen University Health Science Center) and retained.

| Metric | Count | Verification Basis |
|---|---:|---|
| Retained primary works (Excel / notices track) | **`139`** | **`143`** deduplicated records incl. `4` official notice records (ORCID `101`, EuropePMC `135`, PubMed exact `281`) |
| Purged exact-name homonyms | **`152`** | Image track independently purged **`180`** homonyms under strict affiliation/topic filters |
| Career era split (`143` records) | — | SZU PI era: `115` · HKU Zhou lab era: `23` · Other: `5` |
| Authorship role split (`143` records) | — | `corresponding_last`: `31` · `first`: `10` · `middle`: `88` · `unknown`: `14` |
| **Audited Source Data Excel papers / workbooks** | **`17` / `77`** | **`4/17` (`23.5%`)** confirmed severe; **`1/17`** secondary review; **`12/17` (`70.6%`)** clean |
| — Corresponding / Last author | `9` | **`2` severe / `0` secondary / `7` clean** |
| — Middle author | `8` | **`2` severe / `1` secondary / `5` clean** |

> **Per-modality denominator transparency:** Because the OpenAlex bulk `/works` endpoint hit shared-IP HTTP 429 rate limits during parallel harvesting, each track pinned independently via ORCID, EuropePMC, and PubMed: Excel/notices retained **`143` deduplicated records** (`139` primary works + `4` notices); Oligo/XML retained **`142` verified works** (`2002–2026`, `12` excluded, `74` with PMCID, **`67` full-body XMLs** audited); Legal OA images retained **`129` disambiguated works** (`180` homonyms purged, `75` with PMCID, **`65` papers / `3,831` atomic panels** screened from AWS S3 `pmc-oa-opendata`). Seed `10.1093/cvr/cvae011` (`PMC10981524`) is transparently reconciled in Section 3B.

### B. Official Notice Census (`0` Retractions / `0` EOCs / `5` Author Corrections/Corrigenda)

| Date | Journal | Notice DOI / PMID | Parent Paper DOI | Role & Summary |
|---|---|---|---|---|
| 2026-11-26 | *Nature Metabolism* | `10.1038/s42255-026-01686-7` (PMID `43099168`) | `10.1038/s42255-024-01184-8` | `middle` (`15/17`): Patched `Fig. 4c` copy-paste error (*Interorigin distance*) only; **left `ED Fig. 5b` untouched** |
| 2025-08 | *Dev Comp Immunol* | `10.1016/j.dci.2025.105402` (PMID `40628547`) | `10.1016/j.dci.2016.08.010` | `corresponding_last` (dual SDUT/SZU affil.): Corrigendum on planarian C-type lectin innate immunity |
| 2024-01 | *Nature Aging* | `10.1038/s43587-023-00543-6` (PMID `38081994`) | `10.1038/s43587-023-00512-z` | `corresponding_last` (`10/10`): Amended GEO/ArrayExpress accessions only; **left `P21` `F == R` primer pair unpatched** |
| 2022-11-23 | *Nature Communications* | `10.1038/s41467-022-35058-y` (PMID `36418323`) | `10.1038/s41467-020-16443-x` | `middle` (`14/17`): Author Correction on BRD-9 and RAD51-RAD54 complex formation |
| 2020-10-08 | *Scientific Reports* | `10.1038/s41598-020-73528-9` (PMID `33033312`) | `10.1038/srep14080` | `middle`: Author Correction on GPR120 in osteogenic differentiation |

---

## 2. Modality I: OOXML Source Data Excel Forensics (`4/17 = 23.5%` Confirmed Severe, `12/17 = 70.6%` Clean)

Across `33` scanned Springer Nature DOIs, **`19` carried MOESM archives (`79` files downloaded)**, yielding **`17` papers (`77` `.xlsx` workbooks)** inspected via raw `xl/worksheets/*.xml` `<v>` values and `<f>` formula tags. All **`4` confirmed severe papers** exhibit formula-free (`<f>=0`) exact numeric duplication across distinct cohorts, panels, or metabolites—including **`2` brand-new `corresponding_last` *Nature Communications* 2026 discoveries**.

### A. Brand-New Non-Seed Discoveries (`2` `corresponding_last` *Nature Communications* 2026 Papers)

1. ***Nature Communications* 2026 (`10.1038/s41467-026-71857-3`, `corresponding_last` `15/15`)**
   - **Workbook:** `41467_2026_71857_MOESM4_ESM.xlsx` (`core.xml` creator `Tan Xiaoqing` [Chinese metadata], lastModifiedBy `Wen Su`, modified `2026-04-11T09:52:10Z`, **`<f>=0`**).
   - **Exact coordinates:** Sheet `Figure 3`, panel `Figure 3.e` (weekly body weight, weeks 9–65+): **7+ full mouse columns copied verbatim** between control `Lmnaf/f` (`F29:P84`) and knockout `Lmnaf/f;AC` (`T29:AD84`), shifted **+14 columns** (`42–51` consecutive identical rows per column; e.g., `F↔T`, `G↔U`, `H↔V`, `I↔W`, `L↔Z`, `N↔AB`, `P↔AD`).

2. ***Nature Communications* 2026 (`10.1038/s41467-026-73710-z`, `corresponding_last` `14/14`)**
   - **Workbook:** `41467_2026_73710_MOESM4_ESM.xlsx` (`core.xml` creator `WANG Ziming`, lastModifiedBy `Renlei Yang`, modified `2026-05-15T09:03:02Z`, **`<f>=0`**).
   - **Exact coordinates:** MSC-specific conditional KO (`Fig. 4`, Female `Rras2f/f` & `RPKO` [`Prx1-Cre`]) vs global KO (`Fig. S3`, `Rras2+/+` & `Rras2-/-`) share identical and slightly perturbed 5-mouse cohorts across **3 separate bone morphometry panels**:
     - **`Figure 4b!F6:F10` vs `Figure S3b!D5:D9` (BMD):** **`5/5` exact** (`0.192, 0.174, 0.169, 0.154, 0.166`); `E` vs `C` shifted **`−0.001`** on 2 values.
     - **`Figure 4c!F5:F9` vs `Figure S3c!D5:D9` (BV/TV):** **`5/5` exact** (`7.3, 6.6, 7.9, 8.5, 7.1`); `E` vs `C` shifted **`±0.1`** on 3 values.
     - **`Figure 4d!E5:E9` vs `Figure S3d!C5:C9` (Tb.N):** **`5/5` exact** (`1.33, 1.41, 1.36, 1.27, 1.29`); `F` vs `D` shifted **`+0.01`** on 2 values.

### B. Half-Patched Erratum Residual & Dual-Modality Seed (`2` Middle-Author Papers)

3. ***Nature Metabolism* 2025 (`10.1038/s42255-024-01184-8`, seed, `middle` `15/17` — Half-Patched Correction Residual)**
   - **Erratum check:** Live Author Correction `10.1038/s42255-026-01686-7` (2026-11-26) patched **`Fig. 4c`** only (*Interorigin distance*; corresponding workbook `MOESM8_ESM.xlsx` shows `core.xml` modified `2026-10-01T06:35:56Z`).
   - **Untouched residual evidence:** Workbook `42255_2024_1184_MOESM16_ESM.xlsx` remains dated **`2024-06-23T07:48:15Z`** (creator/lastModifiedBy `linyuan Peng`, **`<f>=0`**). On sheet `ED Fig. 5b`, **`dGMP` (`A16:L19`)** and **`Uridine` (`N25:Y28`)** are **`48/48` exact cell-value identical** across all **6 circadian timepoints (`ZT0–20`)** and both genotypes (`WT` & `BKO`, `n=4`/timepoint), unmentioned by the Nov 2026 Correction.

4. ***Nature Communications* 2026 (`10.1038/s41467-026-76351-4` / `PMC13582914`, seed, `middle` `9/11` — Dual-Modality Hit)**
   - **Excel evidence:** `41467_2026_76351_MOESM4_ESM.xlsx` (`core.xml` modified `2026-07-05T06:42:31Z`, **`<f>=0`**), sheet `Figure 6 b,c`: Mouse `#14` (`S25:S43`) and Mouse `#25` (`AD25:AD43`) share **`19/19` consecutive identical 2-decimal body weights** (`31.62, 31.59, 30.92, 31.43, 32.88, 32.30, 33.09, ...`), plus `#13` (`R5:R21`) vs `#16` (`AU5:AU21`) (**`17/17` exact**) and `U54:U67` vs `X98:X111` (**`14/14` exact**).
   - **Benign exclusion:** `Figure S6d,e,g` (`A19:C56` vs `E19:G56`) was excluded as a shared `Lamin A` reference line profile. The same article carries a **second-modality sequence anomaly** in Section 3A.

### C. Secondary Review (`1` Paper) & Clean Control Denominator (`12/17 = 70.6%` Clean)

- **Secondary review (pending visual figure confirmation):** `10.1038/s41594-023-01107-3` (*Nature Structural & Molecular Biology* 2023, `middle` `12/14`) — `MOESM12` (`Fig. 4`, labeled `WT`) and `MOESM23` (`ED Fig. 3`, labeled `shNC`) share `61/61` exact rows across 8+ columns (`R1..R7`), possibly representing a reused untreated/control baseline curve; held conservatively for secondary review.
- **Explicit benign exclusions (counted in `12/17` clean):** `10.1038/s41467-021-25274-3` (`corresponding_last` `10/10`, `Fig. 7o` regroups `Fig. 7m/n` mice), `10.1038/s43587-023-00512-z` (`corresponding_last` `10/10`, GraphPad Prism ANOVA/Tukey/Sidak summary vs `Test details`), `10.1038/s41589-023-01456-6` (shared `A397C-mBBr+I133W` reference curve in `Supp Fig. 5c`), and `10.1038/s41467-020-16443-x` (formula-backed normalized survival curves, `566` formulas). The remaining zero-hit clean papers are `ncb3172`, `s41388-018-0370-5`, `s41419-025-07379-5`, `s41467-017-00396-9`, `s41467-020-18900-z`, `s41467-026-72481-x`, `s42003-021-02906-4`, and `s42255-019-0136-6`.

---

## 3. Modality II: Oligo BLAST, ICLAC Cell-Line & Closed-Form Math Forensics

Across **`67/72` fetched PMC JATS XMLs** and **`32/70` downloaded OA supplementary files** (`10` papers: `22 .xlsx`, `6 .docx`, `4 .csv`), **`28` papers yielded `668` oligo entries** (`646` unique sequences blasted via local `blastn-short` against human + mouse RefSeq):

- **Oligo BLAST outcome:** **`2/28` confirmed severe** (**`26/28 = 92.9%` clean**; `421` exact matches, `32` 1-mm, `82` 2–3 mm, `126` cloning/ChIP/mutagenesis/sgRNA overhangs with no H/M RefSeq hit, `7` controls).
- **ICLAC v14 Table-1 cell-line scan:** `15/16` raw alerts ruled benign (`EPC` endothelial progenitor cells, `DAPT` inhibitor, citation `[222]`, `McCoy's 5A` medium, `HEK` prefix on `HEK293/293T`, `YAP` protein); **`1/67` secondary review** (`66/67 = 98.5%` clean).
- **Closed-form `OR/HR/RR` CI & `statcheck` math:** **`0/67` (`100.0%` clean)**.

### A. Confirmed Sequence & Cell-Line Findings

1. **`PMC10645602` / `10.1038/s43587-023-00512-z` (*Nature Aging* 2023, `corresponding_last` `10/10` — New & Unpatched)**
   - Location: `43587_2023_512_MOESM3_ESM.xlsx`, sheet `table2`, row `8`.
   - Verbatim row: `P21 | CCTGGTGATGTCCGACCTG | CCTGGTGATGTCCGACCTG`.
   - Finding: `19/19` exact match to `Cdkn1a`, with **strictly identical Forward and Reverse primers (`F == R`)**, rendering exponential qRT-PCR amplification physically impossible. All 7 other pairs in `table2` (`Tspo`, `Anxa1`, `FDPS`, `Ceacam1`, `Prominin-1`, `Ki67`, `Ccnd1`) are distinct. Author Correction `PMC10798879` / `10.1038/s43587-023-00543-6` (2023-12-11) amended GEO/ArrayExpress accessions only and did **not** patch `P21`.

2. **`PMC13582914` / `10.1038/s41467-026-76351-4` (*Nature Communications* 2026, `middle` `9/11` — Dual-Modality Hit)**
   - Location: Main-text JATS XML Methods.
   - Verbatim sequences: `siCK2α-2` sense `5'-UAGGUCAAUAACUUCAUCUUU-3'`, antisense `5'-AUAUCGAAGCAGCUUGUCCA-3'`.
   - Finding: The reported **`siCK2α-2` antisense strand is copy-pasted verbatim from `siCK2α-1` antisense** (expected reverse complement of `siCK2α-2` sense is `AAAGAUGAAGUUAUUGACCUA`), and **`siCK2α-2` sense (`21 nt`) has zero exact, 1-mm, or 2-mm hits to mouse `Csnk2a1`** (closest H/M RefSeq hit: mouse `Mepe`, `3 mm`). By contrast, both mouse `siCK2α-1` strands and all 4 human `CSNK2A1` siRNA strands match with `0 mm`.

3. **`PMC8668973` / `10.1038/s42003-021-02906-4` (*Communications Biology* 2021, `corresponding_last` `12/12` — ICLAC Secondary Review)**
   - Line: **`LO2`** (`ICLAC-00575` / `CVCL_6926`, ICLAC v14 Table 1: no authentic stock; HeLa-contaminated / derived).
   - Finding: Described as *"noncancerous cells"* in the `Fig. 1h` toxicity control and stated in Methods as *"obtained from ATCC"*, with no STR or ICLAC authentication disclosed.

### B. Transparent Reconciliation of Seed `10.1093/cvr/cvae011` (`PMC10981524`)

Prior master-ledger verification of **`10.1093/cvr/cvae011`** (*Cardiovascular Research* 2024; co-authors Deming Gou, John Y J Shyy, Baohua Liu; NSFC `82125012`) documented two physically non-amplifying primer swaps in its supplementary table:
- Declared human `CCN2`/`CTGF`: `F` matches `CCN2`/`CTGF` (`20/20`, `0 mm`), while paired `R` matches mouse `Ctnnb1` (`0 mm`) / human `CTNNB1` (`1 mm`) with zero match to `CTGF`;
- Declared mouse `Edn1`: `F` matches mouse `Fgfr3` (`19/19`, `0 mm`), while paired `R` matches mouse `Edn1` (`20/20`, `0 mm`).

During this fresh automated career sweep, `cvae011_supplementary_data.docx` failed download on the PMC/EPMC CDN (and the Oxford Academic page yielded no `.xlsx` Source Data files), so main-text XML alone returned clean. We report this limitation explicitly—neither dismissing the prior verified ledger entry nor double-counting it as a newly discovered finding.

---

## 4. Modality III: Legal OA Image Forensics (`0/65 = 100.0%` Clean)

Strictly sourced from NIH/NLM PMC Open Data AWS S3 (`pmc-oa-opendata`, zero paywall bypasses): **`66/75` PMCID papers** held legal S3 assets; after excluding `140` Wiley Early-View (`ADVS-9999`) duplicate panels from `PMC13336054`, **`65` papers / `3,831` atomic sub-panels** (`478` raw full-resolution figures) were screened across two stages:

- **Stage 1 (D4 patch-cosine + SIFT BoW):** `2,304` cross-paper + `773` intra-paper candidates.
- **Stage 2 (native-DPI Bio-HP-NCC + SIFT affine + R↔G channel swap):** Top `800` candidates verified (`400` cross-paper + `400` intra-paper); **`0` cross-paper hits**, `82` intra-paper native-DPI hits.
- **High-resolution visual plate gate:** **`23/23` rendered evidence plates** across `PMC13582914`, `PMC10645602`, `PMC10115486`, `PMC3674265`, `PMC7324161`, `PMC8718147`, `PMC13336054`, `PMC7251110`, `PMC6868394`, `PMC13392147`, and `PMC6283862` were visually inspected and ruled **benign** (same-row fluorescence channels, frame/header-matched `CDH5/CD31` and `tdTomato` panels, symmetric schematics, blank wells, repeated text labels). All 3 candidate pairs flagged inside the corrected *Nature Aging* paper (`PMC10645602`) were visually confirmed benign.
- **Final image verdict:** **`0/65` confirmed image duplications (`100.0%` clean)**. Scope boundary: covers the `65` legally accessible PMC S3 OA papers out of `129` disambiguated works; paywalled/non-S3 figures lie outside legal visual coverage.

---

## 5. Scope, Fairness & Deliverables

All findings derive exclusively from legally accessible public records and Open Access files (ORCID, OpenAlex, Crossref, PubMed, NCBI OA, and AWS S3 `pmc-oa-opendata`), with zero paywall bypasses, rigorous homonym removal, fair separation of `corresponding_last` versus `middle`-author roles, zero PDFs or rejected image plates copied into `figures/`, and zero personal contact information.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary, pure English)
- **Chinese Dossier:** [README.md](../../具体案例/刘宝华_深圳大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/刘宝华_深圳大学/figures/fig1_career_and_audit_profile.png)
