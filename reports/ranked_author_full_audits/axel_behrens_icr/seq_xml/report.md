# Modality 2 Audit Report — Rank 143 (`overall_rank 145`): Axel Behrens

- **Author**: Axel Behrens (ICR London & Imperial College London; formerly The Francis Crick Institute & CRUK LRI; early career IMP Vienna)
- **ORCID**: `0000-0002-1557-1143` | **OpenAlex**: `A5047482056`
- **Seeds**: `10.1038/s41586-024-07620-9` (*Nature* 2024, `PMC11254748`, `UK_SYSU_China_collab`, `middle(17/19)`) & `10.1038/s41586-025-09574-y` (*Nature* 2025, `PMC12675285`, `UK_SYSU_China_collab`, `last_senior`)
- **Modality**: Modality 2 — Primer/siRNA/sgRNA BLASTn (`blastn-short`, human & mouse transcripts) + AWS S3 ESM `.docx/.xlsx` Harvester + PMC JATS XML ICLAC v14 (`608` entries) & `statcheck` + Live Crossref/PubMed Notice Status

---

## 1. Clean Corpus & Collaboration Arm Denominators

- **Disambiguation**: `155` candidate PMIDs fetched via PubMed EFetch XML (anchored on ORCID `97` DOIs, EuropePMC, and PubMed) -> **`141` retained** (`136` non-notice, `115` primary research, `100` with PMCID) and **`14` rejected** (homonyms such as Anna-Janina / Annika / Anja Behrens, pure notice PMIDs, and empty-affiliation unverified records). OpenAlex reports `188` total works (pagination hit HTTP 429).
- **Modality 2 Coverage**: **`85/100`** non-notice PMC JATS XMLs fetched and scanned (`81` NCBI EFetch, `4` EuropePMC; `15` embargoed/unavailable), **`65/85`** PMCIDs matched in AWS S3 `pmc-oa-opendata`, **`64` ESM files** (`.xlsx/.docx/.csv/.tsv`) harvested & scanned across `20` PMCIDs (including `1` ESM file for Seed 1 `PMC11254748` and `16` `.xlsx` ESM files for Seed 2 `PMC12675285`).
- **Oligos & Screening**: **`525`** oligo records extracted (`509` unique sequences BLASTed against `human_transcripts` & `mouse_transcripts`; `56` non-transcript assays & `11` controls segregated), **`608`** ICLAC v14 entries checked (`578` strict variant regexes, excluding `<ref-list>`), **`0`** statcheck-extractable test statistics (`t/F/r/chi2` with exact `p`).

| Collaboration Arm | Non-Notice Papers | Primary Research | With PMCID | XML Scanned | L1 BLAST | L2 ICLAC | L3 Label Error | Retracted | Erratum |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `UK_ICR_Crick_CRUK_solo` | 114 | 95 | 86 | 75 | 0 | 0 | 1 | 1 | 10 |
| `UK_SYSU_China_collab` | 9 | 8 | 6 | 5 | 0 | 1 | 0 | 0 | 1 |
| `UK_other_China_collab` | 7 | 6 | 6 | 5 | 0 | 0 | 0 | 0 | 1 |
| `IMP_Vienna_Early` | 6 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |

---

## 2. Summary of Findings (`0%` False Positives)

- **Hard-Core `L1` (BLAST / Statcheck)**: **`0 / 85` (`0.00%`)**
- **ICLAC v14 Table-1 `L2` (Active Primary Use)**: **`1 / 85` (`1.18%`)** — exclusively in **`UK_SYSU_China_collab`** Seed 1 (`PMC11254748`).
- **`L3` Reagent Table / Paralog-Receptor Mislabeling**: **`1 / 85`** (`PMC5598544`, `UK_ICR_Crick_CRUK_solo`, `middle(39/53)`).
- **Benign 1-Letter Gene Typo**: **`1`** (`PMC3392945`, `Psph` vs `Pspn` / Persephin).
- **External Retractions (API-Locked)**: **`1`** (`10.1038/s41586-023-05771-9`, *Nature* 2023, `UK_ICR_Crick_CRUK_solo`, `middle(36/51)`, retracted `2026-01-14` via `10.1038/s41586-026-10104-7`).

### Confirmed `L2`: `PMC11254748` (`10.1038/s41586-024-07620-9`, *Nature* 2024)
- **Arm & Role**: `UK_SYSU_China_collab` | Axel Behrens **`middle(17/19)`** (fair attribution: gastric cancer cell-line experiments led by SYSU 7th Hospital / Changhua Zhang).
- **Cell Line**: **`MGC-803` (`MGC803-P`, `MGC803-R`)** — **ICLAC v14 Table 1 (`ICLAC-00588`, `no_authentic_stock`, `Hybrid, HeLa / unknown`)**.
- **Usage**: Referenced **`28` times** in `PMC11254748` XML (cisplatin-resistant lines, ECAR, lactate assays, NSG xenografts, survival curves), sourced from SIBCB Cell Bank (Shanghai).
- **Disclosure Gap**: Methods claims *"All cell lines were validated by STR DNA profiling"*, with **zero disclosure** that `MGC-803` is a HeLa-hybrid misidentified line.
- **Seed Notice Status**: Both `10.1038/s41586-024-07620-9` and `10.1038/s41586-025-09574-y` are **CLEAN / LIVE** in Crossref (`update-to=[]`, `updated-by=[]`) and PubMed.

### Confirmed `L3` Label Errors: `PMC5598544` (`10.1016/j.ccell.2017.08.010`, *Cancer Cell* 2017)
- **Arm & Role**: `UK_ICR_Crick_CRUK_solo` | Axel Behrens **`middle(39/53)`**.
- **Details** (exact BLASTn `mm=0`, both Fwd+Rev on opposite strands):
  1. `Murine Trail` (`CGGGCAGATCACTACACCC` / `TGTTACTGGAACAAAGACAGCC`) → matches **`Tnfrsf10b`** (TRAIL-R2/DR5), NOT `Tnfsf10` (TRAIL ligand).
  2. `Murine Rad51` (`CGGGAGTTGGTGGGTTATCC` / `CCGGCACATCTTGGTTTATTTGT`) → matches **`Rad51c`**, NOT `Rad51`.
  3. `Human Rad51` (`TTTGGTGAGTTTCCCGCTGTC` / `AACTTCTTTGCTAAGCTCGGAG`) → matches **`RAD51C`**, NOT `RAD51`.
- **Verdict**: Conserved as **`L3` paralog/receptor table mislabeling**, not `L1` fabrication.

### Benign 1-Letter Typo: `PMC3392945` (`10.1083/jcb.201205025`, *J Cell Biol* 2012)
- `Psph` (`CCTGGACGCCCCATCAG` / `GCTCCACAGTCGGCATGAA`) matches mouse **`Pspn` (Persephin, `mm=0`, +/-)** adjacent to GDNF-family members `Artn` and `GDNF`. Clearly a 1-letter typo (`Psph` vs `Pspn`).

### Rejected ICLAC False Positives (`0%` FP)
- `KAT5` (`ICLAC-00223`) in `PMC11254748` → gene symbol homonym (`TIP60 is encoded by KAT5`).
- `IST1` (`ICLAC-00402`) in `PMC7142149` → ESCRT-III gene symbol homonym.

### Corpus Notice Status (Non-Clean Records: `13` total = `1` Retraction + `12` Errata)
- **Retracted (`1`)**: `10.1038/s41586-023-05771-9` (`PMC10115647`, *Nature* 2023, `UK_ICR_Crick_CRUK_solo`, `middle(36/51)`) — retracted `2026-01-14` (`10.1038/s41586-026-10104-7`, Retraction Watch ID `68986`).
- **Errata/Corrections (`12`)**: Includes `10.3389/fcell.2021.719192` (`UK_SYSU_China_collab`, corrected Aug 2025) and `10.1038/onc.2016.477` (`UK_ICR_Crick_CRUK_solo`, corrected Aug 2026). Full list recorded in `summary.json`.

---

## 3. Hygiene & Placement Verification
- All downloads, XML/ESM parsing, BLASTn-short, ICLAC v14, and `statcheck` executed strictly on **R1**.
- Bulky temporary directories (`xmls/`, `esm/`, `*.fa`, `*.tsv`) cleaned up on R1 after deliverable generation.
- Programmatic leak checks (`0` home-directory path leaks, `0` raw email leaks) passed across all synced deliverables.
