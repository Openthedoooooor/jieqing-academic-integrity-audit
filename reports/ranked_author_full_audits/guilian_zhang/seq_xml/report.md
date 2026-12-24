# Modality 2 Audit Report — Rank 103: Guilian Zhang (`张桂莲`)

- **Institution**: Department of Neurology, Second Affiliated Hospital of Xi'an Jiaotong University
- **ORCID**: `0000-0002-9682-093X` | **OpenAlex**: `A5062617303`
- **Seed DOIs**: `10.1002/advs.202411873` (`PMC12463099`, 2025, last); `10.1038/s41598-024-53788-5` (`PMC10859379`, 2024, last)
- **Modality**: Primer/siRNA/sgRNA local BLAST + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 & Clinical/ML Math
- **Overall Verdict**: **CLEAN (0 L1, 0 L2; 1 L3 minor percentage typo in PMC12230216 Table 1)**

## 1. Disambiguation & Exact Clean Denominators

| Metric | Value |
|---|---:|
| Raw candidate records (EuropePMC + PubMed) | 87 |
| Homonyms / unrelated purged | 30 |
| Verified kept papers | **57** |
| Papers with PMCID | **27** |
| OA PMC JATS XMLs downloaded & scanned | **27 / 27 (100%)** |
| Legal OA ESM `.docx` files downloaded & scanned | **2** |
| Papers containing oligo sequences | 2 (`PMC10522625`, `PMC7547440`) |
| Unique oligonucleotides BLASTed (Human + Mouse) | **72** |
| ICLAC v14 entries loaded (Table 1 / Table 2) | **608** (560 / 48) |
| `statcheck` tests with `df` | 0 |
| Inline `k/n (%)` expressions checked | 10 |
| Clinical table `n (%)` cells checked vs header `N` | **370** |
| `OR/HR/RR` 95% CI triplets checked | **60** |

## 2. Final Verified Findings (0% FP Raw-Evidence Gate)

- **`L1` (Hard Integrity Violations)**: **0**
- **`L2` (Undisclosed ICLAC v14 Table-1 Cell Lines / Secondary Defects)**: **0**
- **`L3` (Minor Informational Reporting Typo)**: **1**

### `L3-01` — `PMC12230216` (`10.1136/svn-2024-003355`, *Stroke and Vascular Neurology*, 2025)
- **Authorship Role**: Last / Corresponding author (`corresp='yes'`)
- **Live Crossref / PubMed Status**: UNRETRACTED (HTTP 200, `updated-by=[]`, `Journal Article`)
- **Location**: Table 1, row `Internal capsule`, column `Poor outcome (n=30)`
- **Reported**: `14 (36.7)` vs **Exact**: `14 (46.7)` (`46.67%`, diff = `-9.97` percentage points)
- **Calibration Note**: Row sum is exact (`18 + 14 = 32`, matching Total `32 (37.2%)` and Table 3 `17 + 15 = 32`). The published uncorrected Pearson chi-square P value (`0.184`) matches the exact recomputed value for `18/56` vs `14/30` (`chi2 = 1.764`, `P = 0.184`). This is classified strictly as a benign **L3 typographical error** in the percentage display, not data manipulation.

## 3. Raw Automated Alerts Cleared as Benign False Positives (`7/7`)

1. **Oligo BLAST Aliases (3 alerts)**: `PMC10522625` (`β-actin` F & R → mouse `Actb`), `PMC7547440` (`IL-12` → mouse `Il12b`).
2. **OR/HR/RR CI Regex FP (2 alerts)**: `PMC13143744` `(OR = 0.819, 0.149, 0.394; p = 0.027, 0.042, 0.004)` lists three separate predictor ORs rather than a single OR with a 95% CI.
3. **Clinical Subgroup Denominator (2 alerts)**: `PMC13143744` Table 1 `Clopidogrel resistance, n (%)`: `23 (46.0%)` and `47 (40.5%)` reflect the CYP2C19-genotyped subgroup denominators (`23/50 = 46.0%`, `47/116 = 40.52%`, summing to `166` after excluding 8 progressive-stroke patients as explicitly documented in body text).

## 4. Access Notes & Limitations

- OpenAlex returned HTTP 429 during discovery; corpus discovery anchored on EuropePMC (ORCID + XJTU) and PubMed E-utilities (ORCID + Second Affiliated Hospital / Neurology).
- Upstream publisher CDNs returned transient HTTP 502/503 or PMC/EuropePMC HTML/403 stubs for several ESM attachments (`PMC12463099`, `PMC10859379`, `PMC13191958`, `PMC11169690`, `PMC10249607`, `PMC7838126`). All **27/27** OA PMC JATS XMLs and **2** downloaded Springer ESM `.docx` files (`PMC10522625`) were fully scanned.
- Both oligo-bearing papers (`PMC10522625`, `PMC7547440`) used mouse primers verified cleanly against the local mouse transcript BLAST DB (`0` cross-species/wrong-target/NC-hijack/F==R defects).

## 5. Hygiene Confirmation

- Local synced deliverables: `summary.json`, `seq_xml_verdicts.json`, `report.md` only.
- Verified zero server home-directory path leaks and zero raw email addresses.
