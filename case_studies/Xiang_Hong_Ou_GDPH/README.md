**[简体中文](../../具体案例/欧湘红_广东省人民医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xiang-Hong Ou (Guangdong Provincial People's Hospital / Guangdong Second Provincial General Hospital): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0001-9047-1612` · **OpenAlex:** `A5057799757` · **Verified Institutional Trajectory:** Institute of Zoology, Chinese Academy of Sciences (Qing-Yuan Sun lab) → Guangdong Second Provincial General Hospital / Jinan University / Southern Medical University → Guangdong Provincial People's Hospital · **Disambiguated Primary Corpus:** `110` primary works (`112` total records including `2` official notices; `33` homonyms purged) · **Last Updated:** 2026-12-24

> **At a Glance:** Anchored to **ORCID `0000-0001-9047-1612`** and **OpenAlex `A5057799757`** with **`33` homonyms purged**, Xiang-Hong Ou's retained career bibliography (`110` primary research articles + `2` official correction notices = `112` records, exactly matching OpenAlex `works_count=112`, with **`55/112`** co-authored with Qing-Yuan Sun) records **`0` Retractions**, **`0` Expressions of Concern**, and **`2` routine Author Corrections** (*Nature Medicine*, Dec 2025; *PLOS One*, Jan 2022 — both as middle author). Across three legally open-access forensic modalities, this dossier transparently reconciles **all three co-corresponding seed DOIs** alongside **one confirmed non-seed exact-duplicate paper**: **(1)** On the **three seed DOIs** (`10.1038/s41467-020-18680-6`, `10.1038/s41467-024-50731-0`, and `10.1038/s41467-026-70492-2`), Modality I's strict unaltered exact-block screener (`>= 10` consecutive identical non-zero values) returned clean, **yet the master ledger separately documented non-exact numeric signatures**—namely IEEE-754 decimal-tail locking with tenth-place edits, 6-digit random-tail locking with integer/tenth offsets, and an exact `+0.2 g` body-weight step-size plus 6-point GTT curves with a single nudged 15-min peak. Both sets of evidence are reported side by side without omitting verified findings. **(2)** Modality I independently confirmed **`1` exact-duplicate paper** (*Nature Communications* 2022, `10.1038/s41467-022-34990-3`, `Fig6.f`: `TJP1 ML221` == `GJA1 Control`, **`40/40` exact values**, $P \ll 10^{-40}$), with **fair role attribution strictly enforced**: Xiang-Hong Ou is a **middle author (`16/19`)**, NOT a corresponding author (corresponding authors: **Shuan Rao, Zhaoting Liu, and Xiao-Yang Zhao**, Southern Medical University). Across the other two modalities, results are completely clean: **`43/43` (`100.0%`) oligo BLAST / PMC JATS XML clean** (`0` sequence defects, `0` ICLAC v14 hits, `0` math/statcheck errors) and **`47/47` (`100.0%`) legal OA images clean** (`340` native figures, `1,760` panels, `22/22` evidence plates visually inspected).

![Xiang-Hong Ou Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Institutional Trajectory & Official Notice Census

### A. Disambiguation Funnel & Collaboration Profile

Cross-source identity anchoring combined `ORCID`, `EuropePMC`, `PubMed`, and `OpenAlex` (`145` candidate PubMed XML records fetched):

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw candidate pool | `145` | ORCID API `6` · EuropePMC ORCID `16`/name `155` · PubMed ORCID `12`/broad `123` |
| **Purged homonyms** | **`33`** | Filtered on reproductive biology domain, affiliations, and co-author network |
| **Retained career records (matches OpenAlex `112`)** | **`112`** | **`110` primary works + `2` official notices** (`3,160` citations) |
| Co-authored with Qing-Yuan Sun | **`55`** | `49.1%` of career records (`33` tagged co-senior) |
| Authorship role distribution (`112` records) | — | `middle`: `58` · `corresponding_last`: `29` · `co_senior_with_qys`: `12` · `co_corresponding`: `8` · `first`: `5` |
| Institutional era distribution (`112` records) | — | GD2H PI era `93` · IOZ CAS (Sun lab) `9` · GD2H/Jinan/SMU `3` · Other `7` |

### B. Official Notice Census (`0` Retractions / `0` EOCs / `2` Routine Corrections)

| Date | Journal | Notice DOI / PMID | Parent Paper DOI | Ou's Role | Summary |
|---|---|---|---|---|---|
| 2025-12 | *Nature Medicine* | `10.1038/s41591-025-04113-8` (PMID `41266686`) | `10.1038/s41591-025-03984-1` | Middle (`27/30`) | Routine consortium Author Correction (data-driven PCOS subtypes) |
| 2022-01 | *PLOS One* | `10.1371/journal.pone.0263099` (PMID `35061847`) | `10.1371/journal.pone.0259518` | Middle (`8/9`) | Routine Correction (chromosomal microarray variants in spontaneous abortion) |

---

## 2. Modality I: OOXML Source Data Excel Forensics & Seed DOI Reconciliation

Across `14` primary `10.1038/*` articles and `49` non-Nature OA PMC articles, **`11` papers containing legally accessible Source Data Excel files (`37` `.xlsx` workbooks)** were parsed directly at the raw `xl/worksheets/*.xml` level (`<v>` numeric values and `<f>` formulas). Of `28` initial automated candidate flags, **`27` were cleared as benign** (`0%` false-positive gate) and **`1` was independently confirmed as an exact block duplication** (middle author).

### A. Breakdown by Authorship Role (`n = 11` papers, `37` workbooks)

| Authorship Role | Papers w/ Source Data | M1 Exact-Dup Confirmed | Master-Ledger Non-Exact Reconciled | Fully Clean |
|---|---:|---:|---:|---:|
| **Corresponding / Co-corresponding / Last** | **`9`** | **`0/9`** | **`3`** (all 3 seed DOIs) | **`6`** |
| **Middle Author (non-corresponding)** | **`2`** | **`1/2`** (*Nat Commun* 2022) | `0` | **`1`** |
| **Total** | **`11`** | **`1/11` (`9.1%`)** | **`3/11` (`27.3%`)** | **`7/11` (`63.6%`)** |

### B. Mandatory Seed DOI Reconciliation (Exact-Block Screener vs. Master Ledger)

Modality I's automated screener requires **`>= 10` consecutive, unaltered, exact non-zero duplicates** across rows or columns. Consequently, **decimal-tail-locked offsets**, **fixed step-size increments (`+0.2 g`)**, and **shorter 6-point curves with one nudged peak** do not fire that automated threshold. To maintain full transparency without suppressing verified master-ledger evidence, both findings are presented side by side:

| Seed DOI | Journal / Year | Ou's Role | Master-Ledger Finding (Non-Exact Pattern) | Why Modality I Exact-Dup Returned Clean |
|---|---|---|---|---|
| `10.1038/s41467-026-70492-2` | *Nat Commun* 2026 | Last/Co-corr (`19/19`) | (1) **Fixed step:** `14/20` mice (`9/10` HFD, `7/7` consecutive `HFD-4..10`) gained exactly **`+0.2 g`** from Week 7 to Week 8 ($P < 10^{-12}$); (2) **6-point GTT:** `HFD-5 == HFD-3` `[8.9, _, 27.9, 13.7, 9.7, 7.9]` and `HFD-6 == HFD-4` `[7.7, _, 31.7, 12.0, 12.6, 7.3]` (`10/12` exact cells; only 15-min peak nudged) | `MOESM4/5/7` passed the `>= 10` contiguous identical non-zero threshold (lipidomics values at `~1e-9` cleared under `1e-6` relative tolerance); `+0.2 g` step-size and `5/6`-cell GTT pairs lie below the exact-block rule |
| `10.1038/s41467-024-50731-0` | *Nat Commun* 2024 | Co-corr (`14/16`) | `Fig. 1b` (`6` embryonic stages P300 qPCR, `Group 1..5`, `R19:R23`): replicates `Group 4` & `Group 5` (`12/12` cells) copied from `Group 1/2/3` with manual integer/tenth edits while **locking 6-digit random decimal tails** (e.g., 1-cell `1.025741 → 1.225741 [+0.2]`, `1.004632 → 0.804632 [-0.2]`; 2-cell `1.42405 → 1.22405 [-0.2]`, `1.536875 → 1.736875 [+0.2]`; 4-cell `7.638733 → 10.538733 [+2.9]`, `7.533568 → 9.533568 [+2.0]`; 8-cell `6.5317 → 7.5317 [+1.0]`) | `MOESM4/6` returned `0` hits under pure exact equality because integer/tenth digits were manually offset |
| `10.1038/s41467-020-18680-6` | *Nat Commun* 2020 | Co-corr (`8/9`) | `table S4`: all **`8/8` patients** of `tead4` (`E4:L4`) copied from `MYC` (`E3:L3`) with first-decimal edits **preserving 14–15 IEEE-754 trailing digits** (`+0.4, +0.2, -0.1, +0.4, +0.2, -0.1, +0.1`) plus a digit-insertion typo `L3=0.56189972553642 → L4=0.146189972553642` | `MOESM4` returned `0` hits under pure exact equality because the leading decimal place was modified |

> **Fairness note:** All three seed papers currently display `CLEAN` journal notice status (`0` retractions, `0` corrections). Modality I's `0/9` reflects specifically the absence of unaltered `>= 10`-cell exact block duplicates and does **not** erase the master-ledger decimal-tail, step-size, or GTT observations summarized above.

### C. Independently Confirmed Exact Duplicate — `10.1038/s41467-022-34990-3` (*Nat Commun* 2022, Middle Author `16/19`)

- **Title:** *Targeting APLN/APJ restores blood-testis barrier and improves spermatogenesis in murine and human diabetic models* (PMID `36443325`)
- **Fair Role Attribution (No Guilt-by-Association):** Xiang-Hong Ou is strictly a **middle author (`16/19`)**, **NOT** a corresponding author. Corresponding authors are **Shuan Rao, Zhaoting Liu, and Xiao-Yang Zhao** (Southern Medical University; OOXML `core.xml` `lastModifiedBy` carries the handle corresponding to first author Ke Song). No responsibility is attributed to the Ou laboratory.
- **Forensic Finding (`41467_2022_34990_MOESM6_ESM.xlsx :: Fig6.f`, `53` sheets):**
  - Target range has **`0` formulas (`<f>=0`)**; the entire workbook contains only `2` `TTEST` formulas (`sheet53.xml [S15.a,b]`) and `0` comments.
  - Quantitative immunofluorescence (`n = 40` cells/group): **Column B (`TJP1`, `ML221`-treated, `B8:B47`)** and **Column G (`GJA1`, `Control`, `G8:G47`)** are **`40/40` (`100.0%`) exact value-for-value duplicates in identical row order** (first 5: `15.8, 23.4, 16.7, 5, 16.9`; last 3: `8.3, 9.7, 27.8`; random probability $P \ll 10^{-40}$).
  - **Independent Statistical Verification:** `TJP1` (`Ctrl` vs `ML221`) `t = -2.9505, df = 78, P = 0.004187` (matches embedded Prism output `t=2.950, df=78, P=0.0042`); `GJA1` (`Ctrl` vs `ML221`) `t = 3.4083, df = 78, P = 0.001037` (matches embedded Prism output `t=3.408, df=78, P=0.001`).
  - **Live Errata Check:** `HTTP 200` on `nature.com/articles/s41467-022-34990-3` — `0` Corrections, `0` Retractions, `0` Expressions of Concern.

### D. Notable Benign Clearances & Clean Workbooks (`7` fully clean)

- `10.1038/s44318-026-00728-w` (*EMBO J* 2026, last/co-corr `17/17`): **`10/10` `.xlsx` workbooks** retrieved via `link.springer.com` audited clean (`MOESM9 Dataset EV4` raw flags are strictly genomic BED start/end coordinates of B2 repeats).
- `10.1038/s42003-026-11336-z` (*Commun Biol* 2026, middle `8/11`): `MOESM3` (`1,762` live formulas) — standard ImageJ Western blot ROI `Area` and mean formulas.
- `10.1038/s41551-022-00881-7` (*Nat Biomed Eng* 2022, co-corr `21/22`): `MOESM6` live formula `=100*H53/I53` (`mtDNA heteroplasmy %`); `MOESM7` `Velocity = Distance / 600 s`.
- `10.1038/s42003-025-08277-4` (*Commun Biol* 2025, co-corr `6/7`): `MOESM4` `p_val == p_val_adj` strictly at float64 underflow `0.0` (`3,497/8,092` rows).
- Remaining zero-flag clean papers: `10.1038/s41467-020-20242-9` (*Nat Commun* 2020), `10.1038/s41421-026-00908-2` (*Cell Discov* 2026, `6` workbooks), and `10.1038/s41418-024-01384-5` (*Cell Death Differ* 2025, `2` workbooks).

---

## 3. Modality II: Oligo BLAST & PMC JATS XML Forensics (`43/43 = 100.0%` Clean)

Strict Guangdong affiliation/ORCID filtering yielded **`88` verified works** (`107` screened, `19` excluded), with **`43` full-body PMC JATS XML articles** retrieved and audited (`53` with PMCID, `46` OA; `48` external supplementary table hrefs across `18` XMLs could not be downloaded without bypassing PMC HTML gates / HTTP 403 / EBI timeouts and were respected untouched):

- **Primer / siRNA / Morpholino BLASTn (human + mouse transcriptomes):** `62` oligo mentions harvested across `15` papers (**`56` unique sequences**). All initial automated flags (`21` mismatch candidates, `5` near-offtarget reviews, `1` shared sequence) were manually checked against exact XML context and ruled **clean** (`0` verified sequence defects; includes standard GenePharma scramble siRNA `TTCTCCGAACGTGTCACGTTT` and official symbol mapping `Cdh1` → `FZR1`).
- **ICLAC v14 Table-1 cell-line scan (`684` patterns):** **`0` verified hits** (all `5` raw regex hits were false positives: fatty acid `C16:0`, isotope standards `d11`/`d17`, citation volume `Cell 183`, and `BTB` = Blood–Testis Barrier).
- **Clinical/ML math & inline statcheck:** **`0` APA `statcheck` errors** and **`0` closed-form `OR/RR/HR (95% CI)` inconsistencies** (`2` expressions checked).

---

## 4. Modality III: Legal OA Image Forensics (`47/47 = 100.0%` Clean)

Two-stage computer vision (D4 dihedral dHash + multi-scale ORB + RANSAC) paired with native-DPI verification and mandatory high-resolution visual inspection (`OpenAlex /works` returned HTTP 429 during harvesting, so disambiguation used ORCID + EuropePMC + PubMed to merge `123` records and `97` primary research articles):

- **Legal OA coverage:** `56` articles with PMCID; `58` OA candidates tried; `10` publisher HTTP-403 links skipped cleanly (zero bypass); **`47` papers harvested**, yielding **`340` native full-resolution figures** and **`1,760` non-trivial panels** (`1,726` with valid ORB descriptors).
- **Visual inspection gate:** `664` dHash candidate pairs produced `27` raw CV matches (`26` intra-paper, `1` cross-paper), consolidated into **`22` deduplicated evidence plates—all `22/22` visually inspected at high resolution** and ruled **benign / template false positives** (including native-DPI full-figure verification of `PMC7429721` `Fig. 3D` `1 µM NS-8593` vs `Fig. 4D` `5 µM Mibefradil`: clearly distinct oocytes matched solely on the `Tub+H2B` text label and black-grid layout).
- **Result:** **`0/47` (`0.00%`) verified image integrity violations (`47/47 = 100.0%` clean)**; Crossref live check confirmed **`0` retractions**.

---

## 5. Scope, Fairness & Deliverables

All findings rely exclusively on legally accessible public metadata and Open Access files (ORCID, OpenAlex, Crossref, PubMed, NCBI/EuropePMC OA, and HTTP-200 publisher supplements), with zero paywall bypasses, fair separation of corresponding versus middle-author roles, zero PDFs or internal logs, and zero personal contact information.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary, pure English)
- **Chinese Dossier:** [README.md](../../具体案例/欧湘红_广东省人民医院/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/欧湘红_广东省人民医院/figures/fig1_career_and_audit_profile.png)
