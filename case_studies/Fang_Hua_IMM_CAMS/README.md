**[简体中文](../../具体案例/花芳_中国医学科学院药物研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Fang Hua (Institute of Materia Medica, CAMS & PUMC): Full-Career Integrity Audit & Attribution Dossier

**ORCID:** `0000-0001-6214-1384` · **Institution:** Institute of Materia Medica, Chinese Academy of Medical Sciences & Peking Union Medical College (IMM, CAMS & PUMC) · **Disambiguated Corpus:** `69` primary articles (2008–2026) · **Last Updated:** 2026-12-23

> **At a Glance:** Once `65` homonyms are stripped from the record, Fang Hua's publication history divides cleanly into two chapters. Her **collaborative phase with Zhuo-Wei Hu (`n = 56`, 2008–2024)** accounts for one middle-author retraction (`PMID 19654875`, *PLoS One* 2009, retracted 18 June 2025), four standard corrections or errata, and a middle-author role on an unretracted *Nature Communications* paper (`PMID 33298911`) marked by extensive cross-cohort cloning—attributed primarily to corresponding author Zhuo-Wei Hu. Her **independent phase without Zhuo-Wei Hu (`n = 13`, 2013–2026)** carries zero retractions and zero expressions of concern, yet presents a stark contrast between two *Nature Communications* papers: a 2023 study on which she served as last/co-corresponding author (`PMID 37996458`) contains severe, unaddressed tumor-volume cloning and ascending digit-pair endings in its Source Data workbook despite a February 2026 correction that patched only a photograph, whereas her 2026 paper as **sole last and corresponding author** (`PMID 42436164`) passes Source Data inspection cleanly with no fabrication signal.

![Fang Hua Full-Career Publication & Source Data Audit Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Disambiguation & Fair Attribution Framework

In scientific integrity reviews, two errors routinely distort conclusions: conflating same-name researchers, and assigning identical responsibility to middle authors and corresponding authors. This dossier anchors authorship to institutional affiliations, co-author networks, and ORCID `0000-0001-6214-1384`, then stratifies every record strictly by **co-authorship with vs. without Zhuo-Wei Hu**.

- **Homonyms purged:** **`65` total**, including `4` post-audit confirmed homonyms from outside units—`PMID 23532670` and `23912783` (PUMC Basic Medical Sciences / Wei He Vδ1 T-cell group) and `PMID 27543908` and `28643854` (PUMCH Rheumatology).
- **Rescued retraction & verified external collaboration:** `PMID 19654875` (*PLoS One* 2009, retracted 2025-06-18) was restored to the primary article denominator after initially being bucketed as a notice record. `PMID 33627378` (*Cancer Discov* 2021, University of Michigan) was confirmed to belong to the same researcher via ORCID `0000-0001-6214-1384`.
- **Official notice coverage:** PubMed `PublicationType` and `CommentsCorrectionsList` covered `69/69` articles (`100%`). Shared-IP throttling caused Crossref API `HTTP 429` responses on `26/72` requests.

| Cohort | Articles | Years | Last | First / Co-First | Middle | Corr-like | XML Audited | OA Excel | Retractions | EOC | Corrections / Errata |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Fang Hua (Total)** | **69** | 2008–2026 | 8 | 12 | 49 | 7 | 22 | 5 | **1** | 0 | **5** |
| ↳ **Independent (`WITHOUT` Z.-W. Hu)** | **13** | 2013–2026 | 6 | 2 | 5 | 3 | — | — | **0** | 0 | **1** (`37996458`) |
| ↳ **Collaborative (`WITH` Z.-W. Hu)** | **56** | 2008–2024 | 2 | 10 | 44 | 4 | — | — | **1** (`19654875`) | 0 | **4** (`26799652`, `31471107`, `31931029`, `34407391`) |

> Underlying ledgers: [career_ledger_69.csv](../../具体案例/花芳_中国医学科学院药物研究所/tables/career_ledger_69.csv) · [official_notices_6.csv](../../具体案例/花芳_中国医学科学院药物研究所/tables/official_notices_6.csv) · [verified_anomalies_summary.csv](../../具体案例/花芳_中国医学科学院药物研究所/tables/verified_anomalies_summary.csv).

---

## 2. Independent Laboratory Phase (`WITHOUT` Zhuo-Wei Hu, n = 13)

After separating from Zhuo-Wei Hu's authorship group, Fang Hua stepped into senior authorship on nearly half of her independent output (`6` last-author papers, `3` carrying a corresponding-author marker). Two *Nature Communications* studies from this phase illustrate why case-by-case evidence matters more than blanket labels.

### A. Unretracted Priority Finding: `PMID 37996458` (*Nature Communications*, 2023)

- **DOI / PMC:** `10.1038/s41467-023-43548-w` / `PMC10667515`
- **Role:** **Last / Co-Corresponding Author (`21/21`), WITHOUT Zhuo-Wei Hu**
- **Source Data Workbook:** `41467_2023_43548_MOESM4_ESM.xlsx` (`workbook_total_formulas = 2`, `shared_formulas = 2`, **`target_range_formulas = 0`**)

Inspection of the raw OOXML `<v>` and `<f>` layers uncovered two independent anomalies that cannot be dismissed as formula linkage or transcription drift:

1. **Cross-group tumor-volume cloning (`Fig. 5n`):** On the `Fig.5` sheet, two distinct experimental groups—`Id1f/f-SerpinB2kd+Ccl4Kd` (`F:G`) and `Id1Lyz-KO-SerpinB2kd+Ccl4Kd` (`I:J`)—share **`13` of `14` exact 7–9 significant-figure floating-point values**: `R31 G == I = 82.82531`, plus `12/12` identical floats across `R32:R37`. Zero formulas reference these cells.
2. **Ascending two-decimal digit-pair endings:** Under a uniform random null, consecutive ascending two-decimal endings occur at **`8.0%`**. Across `MOESM4`, the rate reaches **`131/698` (`18.77%`, `p = 8.477e-20`)**, driven heavily by three supplementary figure sheets:
   - **`Fig.6S`:** `29/79` (**`36.71%`**, `p = 9.30e-13`)
   - **`Fig.5S`:** `11/37` (**`29.73%`**, `p = 1.03e-04`)
   - **`Fig.7S`:** `19/85` (**`22.35%`**, `p = 3.47e-05`)

**The half-patched correction:** On 9 February 2026, *Nature Communications* issued an Author Correction (`PMID 41663431`, `PMC12887014`, `10.1038/s41467-026-69408-x`). Its text amends **only the `Fig. 5p` bioluminescence photograph and its accompanying statistical analysis**. Both the `Fig. 5n` cloned tumor-volume block and the `Fig. 5S/6S/7S` ascending digit-pair defects remain **100% unaddressed**.

### B. Clean Control: `PMID 42436164` (*Nature Communications*, 2026)

- **DOI / PMC:** `10.1038/s41467-026-74713-6` / `PMC13388672`
- **Role:** **Sole Last & Corresponding Author (`11/11`), WITHOUT Zhuo-Wei Hu**
- **Source Data Workbook:** `41467_2026_74713_MOESM4_ESM.xlsx` (`target_range_formulas = 0`)

Subjected to the exact same forensic screen, Fang Hua's 2026 paper as sole corresponding author is **acquitted clean**:
- **Benign quantization collision:** The single overlapping sequence (`Fig.2!I` vs `L`: `99.1111`, `100.4444`, `100.8889`, `101.3333`) arises naturally from two `Trib3f/f` mice sharing a `22.5 g` baseline weight measured on a `0.1 g` scale (yielding exact `4/9%` steps).
- **Digit endings match null:** Ascending two-decimal pairs occur in **`31/309` (`10.03%`, `p = 0.1149`)**, fully consistent with the `8.0%` uniform expectation. **Verdict: no fabrication signal.**

---

## 3. Collaborative Phase (`WITH` Zhuo-Wei Hu, n = 56)

Across the `56` articles co-authored with Zhuo-Wei Hu (2008–2024), Fang Hua appeared primarily as a middle author (`44`) or early-career first author (`10`). Under fair attribution standards, laboratory-wide anomalies on papers led by another corresponding author are attributed primarily to that corresponding author rather than generalized to junior or middle co-authors.

| PMID | Journal (Year) | Fang Hua Role | Status | Key Verified Evidence & Attribution |
|---|---|---|---|---|
| `19654875` | *PLoS One* (2009) | Middle (`7/15`) | **Retracted** (2025-06-18) | Retraction notice `PLoS One 20(6):e0326513` (`PMID 40531849`, `PMC12176209`) cites overlapping panels in `Fig. 1E` and `Fig. 2F` and unresolved concerns after review of replacement images. Last/corresponding author: Zhuo-Wei Hu (`15/15`). |
| `33298911` | *Nat Commun* (2020) | Middle (`9/17`) | **Unretracted Priority Finding** | `41467_2020_20107_MOESM4_ESM.xlsx` (`workbook_total_formulas = 29`, `shared_formulas = 5`, `target_range_formulas = 0` on both blocks) shows two clusters: (1) `Fig 1.data`: WT Spleen (`J`) == WT Lymph Nodes (`Q`) across `6/7` four-decimal values plus `6/6` tenth-gram offsets in `MycEmCrelckTrib3F/+` (`L` vs `S`); (2) `Fig 7 and 8.data` (`Fig. 8 Tumor weight (g)`, all uncalculated values): cross-PDX cloning and exact `±0.1/0.2/0.3 g` decimal-preserving shifts across **3 independent PDX cohorts** (`DLBCLT64` `AD:AG` → `FLT151` `BF:BI`; `FLT174` `AT,AV,AW` → `TCLT3` `BN,BP,BQ`) spanning all 4 treatment arms (`PCON`, `PCM4`, `DOX`, `DOX+PCM4`), e.g., `PCON 0.4061 → 0.3061`, `DOX+PCM4 0.1798 → 0.2798`. Ascending two-decimal pairs: `Fig 7 and 8.data` **`92/660` (`13.94%`, `p = 1.779e-07`)**; workbook total **`106/879` (`12.06%`, `p = 1.952e-05`)**. **Attributed primarily to corresponding author Zhuo-Wei Hu (`17/17`).** |
| `32694521` | *Nat Commun* (2020) | Middle (`16/17`, corr-marked) | **Excel Acquitted / ICLAC L2** | `41467_2020_17385_MOESM4_ESM.xlsx` (`0` formulas) is **acquitted clean** (shared LUAD cohort in `Fig.1/S1`; `log10` 2-fold dilution grid in `Fig.8/S6/S9`; ascending two-decimal pairs `80/961 = 8.32%`, `p = 0.372`). Body-text XML flagged verified use of misidentified cell line **`NCI-H157` (`CVCL_0463`, `PMC7374170`)**—an L2 authenticity note, not L1 fabrication. |
| `31844113` | *Nat Commun* (2019) | Middle (`5/20`) | **Within-Sheet Excel Acquitted** | Symmetric `±0.1/±0.2/±0.6` offsets in `Fig.6 Data` and `Fig.3 Data` of `41467_2019_13700_MOESM3_ESM.xlsx` (`0` formulas) are pasted `Mean`, `Mean+SD`, and `Mean−SD` summary columns (`16/292 = 5.48%`, `p = 0.9612`). Cross-sheet comparison is handled in Zhuo-Wei Hu's dossier. |
| `26799652`, `31471107`, `31931029`, `34407391` | *Autophagy*, *Immunity*, *Cancer Lett* (2016–2021) | 3 middle, 1 last (`31931029`) | **Standard Corrections** | Published corrections/errata; full identifiers in [official_notices_6.csv](../../具体案例/花芳_中国医学科学院药物研究所/tables/official_notices_6.csv). |

---

## 4. PMC JATS XML Full-Text Screen (22 XMLs)

Full-text screening across all `22` open-access PMC JATS XML articles (`149` unique candidate nucleotide strings extracted; full `460`-entry ICLAC v14 Table-1 scan; closed-form confidence-interval checks):

- **ICLAC v14 Table-1 cell lines:** **`1` verified L2 hit**—`NCI-H157` (`CVCL_0463`) in `PMC7374170` (`PMID 32694521`). Two raw hits were rejected as gene symbols (`CCL3` in `PMC10667515`, `KAT5` in `PMC9797573`).
- **Closed-form `OR/HR/RR` outside-95%-CI violations:** **`0`**.

---

## 5. Independent-Phase Open-Access Image Screen (`n = 13`, `WITHOUT` Zhuo-Wei Hu)

To close the final unexamined modality on Fang Hua's independent phase, we ran a strictly legal open-access image screen across her `13` articles published without Zhuo-Wei Hu (no paywall or `HTTP 403` bypassing). Embedded raster images extracted directly from publisher OA PDFs underwent intra-image, intra-paper, and cross-paper RootSIFT (original and horizontally flipped) and DCT pHash (original, flipped, and rotated) matching, followed by visual inspection of all `24` top candidate difference-map plates. Her `56` collaborative papers with Zhuo-Wei Hu were covered separately under `CAMS-HU-3` (`22` legal OA PDFs scanned, `369` embedded images extracted, `0` unretracted visual duplications).

| Metric (Independent Phase, `n = 13`) | Count | Detail |
|---|---:|---|
| Papers with PMCID | **8** | Remaining `5` lack a PMCID and are paywalled |
| Legal publisher OA PDFs retrieved | **4** | `PMC4546427` (*PLoS One* 2015), `PMC9797573` (*STTT* 2022 review), `PMC10667515` (*Nat Commun* 2023), `PMC13388672` (*Nat Commun* 2026) |
| PMCID papers with XML only (no legal PDF) | **4** | `PMC8292167`, `PMC10686180`, `PMC10150180`, `PMC11544271` (`UNVERIFIABLE_NO_RAW_ARTIFACT`) |
| Embedded images / inter-image pairs screened | **35 / 595** | `29` raw candidates (`10` intra-image, `14` intra-paper, `5` cross-paper) |
| Top candidate diffmap plates visually checked | **24** | All dismissed (journal headers, repeated text labels, chart axes, or schematic mouse/Transwell icons) |
| **New unretracted, uncorrected image duplications** | **0** | **`3` clean**; `1` already corrected (`37996458`); `9` unverifiable without legal raw PDF |

**Bottom line:** Across the `4` legally retrievable OA PDFs, **zero** new unretracted, uncorrected image duplications were found. Fang Hua's 2026 sole-last-author *Nature Communications* paper (`PMID 42436164` / `PMC13388672`) passes all `7` main figures cleanly. On `PMID 37996458` (`PMC10667515`), the current published PDF shows no additional figure duplication, and verbatim reading of its 9 February 2026 Author Correction (`PMID 41663431` / `PMC12887014`) confirms that only the `Fig. 5p` bioluminescence photograph and its accompanying analysis were amended—leaving the `Fig. 5n` cloned values and `Fig. 5S/6S/7S` ascending digit-pair endings unaddressed.

---

## 6. Reproducible Data Tables

- [career_ledger_69.csv](../../具体案例/花芳_中国医学科学院药物研究所/tables/career_ledger_69.csv) — Full `69`-article disambiguated career ledger
- [official_notices_6.csv](../../具体案例/花芳_中国医学科学院药物研究所/tables/official_notices_6.csv) — Complete register of `6` official retraction and correction notices
- [verified_anomalies_summary.csv](../../具体案例/花芳_中国医学科学院药物研究所/tables/verified_anomalies_summary.csv) — Summary metrics across all `5` open-access *Nature Communications* Source Data workbooks

---

*Compiled exclusively from PubMed, PMC JATS XML, and publisher-hosted open-access Source Data attachments. Contains no personal contact details. Every figure and table is independently verifiable.*
