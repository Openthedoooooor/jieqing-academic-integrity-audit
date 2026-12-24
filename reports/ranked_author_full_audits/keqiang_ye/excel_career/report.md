# Modality 1 Audit Report — Rank 115: Keqiang Ye (叶克强)

- **ORCID**: `0000-0002-7657-8154` | **OpenAlex**: `A5073266870` (note: OpenAlex API returned an error from R2; corpus anchored on ORCID + PubMed E-utilities/XML + EuropePMC + Crossref)
- **Career Trajectory**: Longtime senior neuroscientist/biochemist at **Emory University School of Medicine (Atlanta, USA)** before relocating to **SIAT CAS / SUAT (Shenzhen, China)**.
- **Audit Scope**: Full-career disambiguation (`2002–2026`), official journal notices audit (`Crossref updated-by` on `262` DOIs + PubMed `CommentsCorrectionsList`), and legal OA Source Data Excel OOXML forensics via **AWS S3 `pmc-oa-opendata.s3.amazonaws.com`** (Nature CDN returned HTTP 503; EuropePMC `supplementaryFiles` timed out).

## 1. Full-Career Disambiguation & Era / Role Breakdown

- **Candidate PMIDs**: `273` | **Purged homonyms/irrelevant**: `6` | **Verified unique papers**: **`263`** (`206` with PMCID)

| Geography / Era | Papers | % of Career | `corresponding_last` | `co_corresponding` | `first` | `middle` |
|---|---:|---:|---:|---:|---:|---:|
| `Emory_US` | 166 | 63.1% | 103 | 3 | 8 | 52 |
| `SIAT_CAS_China` | 46 | 17.5% | 24 | 0 | 1 | 21 |
| `US_China_collab` | 30 | 11.4% | 27 | 0 | 0 | 3 |
| `Other_US_training` | 11 | 4.2% | 1 | 0 | 1 | 9 |
| `Unknown` | 7 | 2.7% | 1 | 0 | 0 | 6 |
| `Other_China` | 3 | 1.1% | 0 | 0 | 0 | 3 |
| **Total** | **263** | **100.0%** | **156** | **3** | **10** | **94** |

## 2. Official Notices Audit (Split by Era)

- **Retractions**: **`0`** | **Expressions of Concern**: **`0`**
- **Corrections / Errata / Corrigenda**: **`10` unique papers** (`16` deduplicated API notice records)
  - **`Emory_US` (7 unique papers — 5 `corresponding_last`, 2 `middle`)**: `10.1073/pnas.0809824105` (2009), `10.1074/jbc.m111.247387` (2011), `10.1038/aps.2013.40` (2013), `10.1073/pnas.1604519113` (2016, middle), `10.1002/jnr.23863` (2017), `10.1073/pnas.1800498115` (2018, middle), `10.1038/s41419-019-1452-1` (2019).
  - **`US_China_collab` (2 unique papers — both `corresponding_last`)**: `10.1038/s41467-018-04120-z` (2018), `10.1073/pnas.1815915115` (2018).
  - **`SIAT_CAS_China` (1 unique paper — `corresponding_last`)**: `10.1016/j.neuron.2024.08.003` (2024).

## 3. Seed Verification

1. **`10.1038/s41467-026-76209-9`** (*Nature Communications* 2026, PMID `42722647`, `PMC13562552`, `SIAT_CAS_China`, `corresponding_last` 17/17): Present in master ledger (`Source Data Excel L1`). **Independently reproduced** directly from AWS S3 `41467_2026_76209_MOESM4_ESM.xlsx` (`88` sheets, `workbook_total_formulas=0`).
2. **`10.1016/j.isci.2026.117990`** (*iScience* 2026, PMC `PMC13720683`, PMID `42964811`, `SIAT_CAS_China`, `corresponding_last` 6/6): Present in master ledger (`Primer/shRNA BLAST L1`). No `.xlsx`/`.xls`/`.zip` Source Data file present on AWS S3 `pmc-oa-opendata`.

## 4. Legal OA Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)

- **PMCIDs probed on S3**: `206` | **With `.xlsx`/`.xls`/`.zip` keys**: `13`
- **Papers with valid Excel workbooks**: **`11`** (`31` unique workbooks)
- **Clean Denominator**: **`8/11`** (`72.7% CLEAN`; includes 1 benign comment FP rejected on `10.1038/s41467-023-41283-w`)
- **Priority Investigation Findings (`L1`)**: **`3` total** (**`1` seed reproduced** + **`2` net-new** across BOTH `SIAT_CAS_China` AND `Emory_US` eras!)

### Detailed `L1` Excel Verdicts

1. **🔴 SEED REPRODUCED — `10.1038/s41467-026-76209-9` (`PMC13562552`, *Nat Commun* 2026, `SIAT_CAS_China`, `corresponding_last` 17/17)**
   - File: `41467_2026_76209_MOESM4_ESM.xlsx` (`workbook_total_formulas=0`, `target_range_formulas=0`).
   - `Figure 3c` (ECAR glycolysis): `Ctrl Rep 6` (Col G) vs `LAP1 Rep 3` (Col J) show exact rational scaling across ALL 12/12 rows (`10/11` = `0.90909x` on R3:R5 & R12:R14; `12/11` = `1.09091x` on R6:R11).
   - `Figure 5e` (`C/EBPβ-KO+LAP2`, Cols N:Q): ALL 4/4 replicates at `12h`, `36h`, and `60h` preserve identical 3-digit decimal tails (`.x601`, `.x397`, `.x373`, `.x822`) with exact integer-tenth offsets.

2. **🔴 NET-NEW `L1` — `10.1172/jci185128` (`PMC12077905`, *JCI* 2025, `SIAT_CAS_China`, `corresponding_last` 12/12)**
   - File: `jci-135-185128-s010.xlsx` (`14` sheets, `workbook_total_formulas=0`, `target_range_formulas=0`).
   - Sheet `Supple Fig.6`, Panel `S6B`: Two distinct readouts — `ORO size (×10³ μm²)` (Cols C:D) vs `AEPAPOE Plaque size (×10³ μm²)` (Cols H:I). The `HFD` columns differ completely (`536.2, 319.8, 312.2, ...` vs `334.5, 303.2, 562.8, ...`), yet **ALL 9/9 values** of the `HFD+#11a` columns (`D5:D13` and `I5:I13`) are **100% identical**: `[387.2, 567.5, 589, 398.5, 467.5, 398.3, 413.2, 468.5, 320.4]`. Unretracted, no journal notice.

3. **🔴 NET-NEW `L1` — `10.7554/elife.65301` (`PMC8139826`, *eLife* 2021, `Emory_US`, `middle` 15/16)**
   - File: `elife-65301-fig4-data1.xlsx` (`1` sheet, `workbook_total_formulas=0`, `target_range_formulas=0`).
   - Header states each column is an independent experiment (*"Cumulative plots and mean values of mEAC amplitude in isolated hippocampal neurons expressing full-length Amph I or its fragments. Each column is an independent experiment."*).
   - Columns `J` (`Full length B:Y3`) vs `K` (`Full length B:Y4`) satisfy `K/J = 1.012578` (±`1e-4`) across **54/56 non-zero CDF bins** (`5.5–32.0 pA`), with bin-by-bin probability increments `dK/dJ` locked at `~1.012578` (e.g., `1.0125777`, `1.0125784`, `1.0125781`, `1.0125783`, `1.0125790`), while Row 123 reports distinct column means (`15.44` vs `12.01 pA`).
   - **Fair Attribution**: Keqiang Ye is **middle co-author (`15/16`)** in the `Emory_US` era, NOT corresponding/last author. Unretracted, no journal notice.

## 5. Hygiene Check
- Raw emails scrubbed (`[REDACTED_EMAIL]`).
- Zero `server-home-path` path leaks inside deliverable JSON/CSV/MD files.
- All temporary downloads removed from R2.
- All conclusions use calibrated forensic language (`Priority Investigation` tier, not claims of intent without raw lab notebooks).
