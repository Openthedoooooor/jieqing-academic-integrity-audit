# Modality 2 Forensic Audit Report — Rank 108: Jiang Wei Wu (`吴江维`)

- **Institution**: College of Animal Science and Technology, Northwest A&F University (Yangling, Shaanxi, China)
- **Identifiers**: ORCID `0000-0002-6183-6368` | OpenAlex `A5108608848`
- **Seed DOIs**: `10.1371/journal.pbio.3003581` (`PMC12851441`, **L1 hit**); `10.1371/journal.pbio.3004061` (`PMC13686457`, CLEAN)
- **Audit Scope**: Pig/Livestock-Safe Primer/siRNA/sgRNA BLAST + ESM `.docx/.xlsx/.zip` Harvester + PMC JATS XML ICLAC v14 (`608` entries) & Closed-Form Math Checks

---

## 1. Executive Summary & Clean Denominators

| Metric | Value | Notes |
|---|---:|---|
| Disambiguated OA PMCID papers audited (unretracted) | **23** | `23/23` JATS XML parsed; `23/23` live Crossref checked |
| Era split (`<=2018` / `2019–2021` / `2022–2026`) | **3 / 6 / 14** | Majority recent flagella/PLOS/Nature-family OA |
| Role split (`corr/last` / `first` / `middle`) | **19 / 0 / 4** | `PMC5432192` first+corr counted under `corr/last` |
| ESM files downloaded (`10` papers) | **45** | Note: `22` Springer/Nature/EMBO ESM links hit temporary HTTP 502/503 CDN errors |
| Total oligonucleotides extracted (XML + ESM) | **250** | Across `7` oligo-bearing papers (`212` checked in deep `F==R` pair pass) |
| Human/mouse oligos BLASTed (`blastn-short`) | **144** | `64` human + `16` initial mouse + `64` recovered mouse-model oligos (`5` papers) |
| Livestock/porcine oligos strictly segregated | **90** | `PMC13637308` (`32` *sus-* primers) + `PMC8584755` (`58` pig primers); **0% cross-species FP** |
| **Verified `L1` Unretracted Finding** | **1** | **1/23 papers** (`22/23 = 95.7% CLEAN`); **1/7 oligo papers** (`85.7% CLEAN`); **1/5 BLASTed h/m papers** (`80.0% CLEAN`) |
| **Verified `L2` ICLAC v14 Misidentified Cell Lines** | **0** | `0/23` (`100.0% CLEAN`); authentic lines `3T3-L1` (4), `C2C12` (5), `HEK293T` (2), `HEK293` (1), `HeLa` (1), `HepG2` (2) cleared |
| **Verified XML Math Errors** (`statcheck`, `%`, `OR/HR/RR CI`) | **0** | `0/23` (`stat_expr=0`, `frac_pct=0`, `or_hr_rr_ci=0` in body text) |
| **Live Crossref Notices (23 audited OA DOIs)** | **0** | 0 retractions, 0 expressions of concern, 0 errata (`7` PLOS `new_version` metadata tags) |

> **Prior Retracted Background Context (Excluded from Unretracted Modality-2 Counts)**:
> Europe PMC corpus disambiguation identified 1 prior retraction outside the 23 OA PMCID papers:
> *Mol Cell Biochem* (2010) `10.1007/s11010-010-0558-7` (PMID `20683642`), *"SOCS3 inhibits insulin signaling in porcine primary adipocytes"*, retracted via `10.1007/s11010-023-04894-x` (PMID `37946014`, 2024; `Wu JW` affiliated with College of Animal Science and Technology, Northwest A&F University).

---

## 2. Verified `L1` Finding (🔴 Priority Investigation — Chimeric Wrong-Target Primer Pair)

### `PMC12851441` — *PLoS Biology* (2026) | `10.1371/journal.pbio.3003581` (Seed #1)
- **Author Role**: Jiang Wei Wu (`Wu JW`), **corresponding / last author (`11/11`)**
- **Live Status**: **UNRETRACTED**; no erratum/corrigendum on Crossref (only PLOS `new_version` tag dated `2026-01-28`)
- **Raw Artifact**: `pbio.3003581.s007.docx` — *S1 Table. Primers used in this study*, **Row 4** (under *"Primers for qPCR analysis used"*)
- **Published Row (Verbatim)**: `['MuRF-1', 'TGCCTGGAGATGTTTACCAAGC', 'CCATGAGCGCATCGCAATC']`
- **Local `blastn-short` Verification**:
  - **Forward (`TGCCTGGAGATGTTTACCAAGC`, 22 nt)**: Exact **100.0% (22/22, `0` mm, `0` gap, `+` strand, `e = 8.88e-05`)** match to mouse **`Trim63` (`MuRF-1`)** (`ENSMUST00000030638`, `ENSMUST00000105875`, `ENSMUST00000134164`; also human `TRIM63` 22/22). **CORRECT.**
  - **Reverse (`CCATGAGCGCATCGCAATC`, 19 nt)**: Exact **100.0% (19/19, `0` mm, `0` gap, `-` strand, `e = 0.003`)** match to mouse **`Cdkn1a` (`p21`)** (`ENSMUST00000023829` s=216..198, `ENSMUST00000119901`, `ENSMUST00000122348`, `ENSMUST00000233296`). **ZERO alignments to `Trim63` (`MuRF-1`)** in either mouse or human!
- **Main-Text Context**: `MuRF-1` is mentioned **14 times** in the article body; `Cdkn1a` / `p21` is mentioned **0 times**.
- **Assessment (Calibrated Forensic Language)**: Because the forward primer anneals to `Trim63` (mouse chr4) and the reverse primer anneals to `Cdkn1a` (mouse chr17), **exponential RT-qPCR amplification of *MuRF-1* mRNA using the published pair is physically impossible.** This is a reproducible reagent/primer-table anomaly warranting author verification against original primer-order logs and raw qPCR melt curves.

---

## 3. Raw Candidates Cleared as Benign (`0.0%` FP Gate)

All other raw alerts (`2` cross-gene duplicates + `10` initial BLAST alerts + `8` recovered mouse alias alerts) were inspected against raw tables and cleared:
- `PMC12851441` (`2` cross-gene dups): Legitimate plasmid cloning reverse primers shared by differently tagged constructs of the same gene (`HA/EGFP-mOptn` & `HA-mOptn[410-585]`; `FLAG/Tdtomato-mJup`).
- `PMC13648969` (`6` BLAST alerts): Exact human mitochondrial gene aliases on `NC_012920.1` (`ND1→MT-ND1`, `ND2→MT-ND2`, `ND3→MT-ND3`, `COX1→MT-CO1`, `COX2→MT-CO2`, `COX3→MT-CO3`).
- `PMC13648969` (`2` BLAST alerts): Human `BDNF` siRNA SS/AS oligos match `BDNF`/`BDNF-AS` exactly (parser kept `"HUMAN"` prefix).
- `PMC13686457` (`2` BLAST alerts): Mouse `Igf2` (`NM_001122737.2`) matches mouse `IGF2` exactly; `GDF15` row explicitly lists human RefSeq `NM_004864.4` and matches human `GDF15` 100%.
- `PMC9084533` (`8` alias alerts across `s009.docx` & `s010.docx`): `CyclinE→CCNE1` (`NM_007633.2`) and `CyclinD→CCND1` (`NM_001379248.1`).

---

## 4. Full Per-Paper Audit Ledger (23 Unretracted OA PMCID Papers)

| Year | PMCID | DOI | Journal | Wu Role | Species Default | ESM Files | Oligos | Verdict |
|---:|---|---|---|---|---|---:|---:|---|
| 2026 | PMC13637308 | `10.1186/s40104-026-01504-w` | J Anim Sci Biotechnol | corresponding | ambiguous_livestock | 0 | 32 | CLEAN |
| 2026 | PMC12851441 | `10.1371/journal.pbio.3003581` | PLoS Biol | corresponding | ambiguous_livestock | 4 | 24 | **L1** (`MuRF-1` R -> `Cdkn1a`) |
| 2026 | PMC13686457 | `10.1371/journal.pbio.3004061` | PLoS Biol | corresponding | ambiguous_livestock | 5 | 26 | CLEAN |
| 2026 | PMC13648969 | `10.1371/journal.pgen.1012329` | PLoS Genet | last_or_senior_epmc | ambiguous_livestock | 12 | 64 | CLEAN |
| 2025 | PMC11695938 | `10.1038/s44318-024-00285-0` | EMBO J | corresponding | ambiguous_livestock | 0 | 0 | CLEAN |
| 2025 | PMC12093822 | `10.1186/s12864-025-11669-9` | BMC Genomics | corresponding | ambiguous_livestock | 0 | 0 | CLEAN |
| 2024 | PMC10924105 | `10.1038/s41467-024-46135-9` | Nat Commun | last_or_senior_epmc | unknown | 0 | 0 | CLEAN |
| 2023 | PMC10582467 | `10.1002/advs.202302298` | Adv Sci (Weinh) | corresponding | ambiguous_livestock | 0 | 0 | CLEAN |
| 2023 | PMC10724408 | `10.1002/advs.202305080` | Adv Sci (Weinh) | middle | ambiguous_livestock | 0 | 0 | CLEAN |
| 2023 | PMC10289655 | `10.1126/sciadv.adf4068` | Sci Adv | middle | ambiguous_livestock | 0 | 0 | CLEAN |
| 2022 | PMC8861110 | `10.1016/j.jbc.2022.101641` | J Biol Chem | corresponding | mouse | 0 | 0 | CLEAN |
| 2022 | PMC9197842 | `10.1038/s41421-022-00416-z` | Cell Discov | corresponding | livestock | 0 | 0 | CLEAN |
| 2022 | PMC8870521 | `10.1371/journal.pbio.3001517` | PLoS Biol | corresponding | unknown | 4 | 10 | CLEAN |
| 2022 | PMC9084533 | `10.1371/journal.pbio.3001619` | PLoS Biol | corresponding | ambiguous_livestock | 3 | 36 | CLEAN |
| 2021 | PMC8321846 | `10.1093/advances/nmaa161` | Adv Nutr | middle | mouse | 0 | 0 | CLEAN |
| 2021 | PMC8577783 | `10.1371/journal.pgen.1009862` | PLoS Genet | corresponding | ambiguous_livestock | 1 | 0 | CLEAN |
| 2021 | PMC8584755 | `10.1371/journal.pgen.1009891` | PLoS Genet | corresponding | livestock | 11 | 58 | CLEAN |
| 2020 | PMC7141696 | `10.1371/journal.pbio.3000688` | PLoS Biol | corresponding | ambiguous_livestock | 3 | 0 | CLEAN |
| 2020 | PMC7072480 | `10.3390/cells9020331` | Cells | corresponding | ambiguous_livestock | 0 | 0 | CLEAN |
| 2019 | PMC6563012 | `10.3390/cells8050395` | Cells | corresponding | unknown | 0 | 0 | CLEAN |
| 2017 | PMC5432192 | `10.1371/journal.pgen.1006716` | PLoS Genet | corresponding | unknown | 1 | 0 | CLEAN |
| 2017 | PMC5741266 | `10.1371/journal.pgen.1007110` | PLoS Genet | corresponding | unknown | 1 | 0 | CLEAN |
| 2016 | PMC5860441 | `10.2337/db16-0136` | Diabetes | middle | mouse | 0 | 0 | CLEAN |
