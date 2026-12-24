# Modality 1 Audit Report — Rank 117: Li Bai (`白丽`, USTC / formerly Univ. of Chicago)

- **ORCID**: `0000-0002-9028-1920`
- **OpenAlex**: `A5017258526` (metadata confirmed `works_count=75`; works endpoint HTTP 429 shared-IP limit — career rebuilt via PubMed + EuropePMC ORCID + Bendelac/iNKT/USTC queries)
- **Primary Affiliation**: Division of Life Sciences and Medicine / School of Basic Medical Sciences, University of Science and Technology of China (USTC), Hefei, China
- **Former Affiliation**: University of Chicago (Albert Bendelac lab)
- **Seed DOIs**: `10.1038/s41467-020-14332-x` (PMID `31974378`, `PMC6978340`) & `10.1038/s41467-024-45208-z` (PMID `38332012`, `PMC10853287`) — **both verified** in `live_unique_l1_papers_master.csv` and in the disambiguated career ledger.

## 1. Full-Career Disambiguation & Homonym Firewall

| Metric | Count |
|---|---:|
| Total candidate PubMed records screened | **237** |
| **Verified Li Bai (USTC / UChicago) career papers** | **56** (2007–2026) |
| **Purged homonyms / non-matching records** | **181** |
| Papers with valid `PMC` ID | **28** |
| Nature Portfolio (`10.1038/*`) papers | **13** |

### Homonym Firewall Purge Breakdown
- `no_li_bai_author` (different forename e.g. `Liang/Lei/Lin/Lu Bai`): **123**
- `homonym_TMMU_respiratory` (Third Military Medical Univ. / Xinqiao Hospital respiratory `Li Bai`): **37**
- `non_immunology_topic` (unrelated pulmonary/structural topics): **11**
- `unverified_aff` (incl. PLA General Hospital oncology `Li Bai` PMIDs `30764882`, `33971141`, and Erratum notice `28382974`): **9**
- `homonym_other_inst` (Sichuan Univ. West China Hospital `L Bai` PMID `31357778`): **1**

### Era Breakdown (`n = 56`)
- `USTC_China`: **46**
- `UChicago_US`: **6** (2007–2012, Bendelac lab)
- `US_China_collab`: **4** (2012–2014, transition/collaboration)

### Authorship Role Breakdown (`n = 56`)
- `corresponding_last`: **21**
- `co_corresponding`: **2**
- `first`: **4**
- `middle`: **29**

## 2. Official Notices Audit (`56/56` DOIs/PMIDs via PubMed XML + Crossref)

- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Errata / Corrigenda**: **2** (both on `middle`-author papers, NOT `corresponding_last`):
  1. `PMID 27891589` (`10.1111/cei.12907`, 2017 *Clin Exp Immunol*, `middle`, `USTC_China`) → `ErratumIn` `10.1111/cei.13209` (`PMID 30417323`, 2018).
  2. `PMID 28067223` (`10.1038/ncomms13839`, 2017 *Nat Commun*, `middle`, `USTC_China`) → `ErratumIn` `10.1038/ncomms15265` (`PMID 28382974`, 2017).

## 3. Legal OA Source Data Excel OOXML Forensics

Harvest source: AWS S3 `pmc-oa-opendata.s3.amazonaws.com` (Nature/Springer CDN returned HTTP 502/503; skipped cleanly without bypassing). All **12** other 2015–2026 PMC XMLs (`PMC13128890`, `PMC8609641`, `PMC8340566`, `PMC8115052`, `PMC7192838`, `PMC6068179`, `PMC5544706`, `PMC5227332`, `PMC9892639`, `PMC6199378`, `PMC5670109`, `PMC4304831`) contained `0` supplementary Excel/zip attachments.

| Paper | Role / Era | Status | Workbook | Verdict | Key Raw-Evidence Detail |
|---|---|---|---|---|---|
| `10.1038/s41467-020-14332-x` (`PMID 31974378`, 2020 *Nat Commun*, **Seed #1**) | `corresponding_last` / `USTC_China` | Live S3 re-downloaded & OOXML verified | `41467_2020_14332_MOESM4_ESM.xlsx` (743,567 B, 108 sheets, `workbook_total_formulas = 0`, `comments = 0`) | **L1 (Priority Investigation)** | (1) `fig4o` (all 8 cols: `g.V.`, `PLZF.V.`, `g.V.+PLZF.V.`, `g1+PLZF.V.`, `g2+PLZF.V.`, `PLZF+g.V.`, `g1+PLZF`, `g2+PLZF`): **`R4 == R2 + 14` and `R5 == R3 + 14`** across **16/16 cells** (`target_range_formulas = 0`). (2) `fig4l` Col C (`Activated+T007`): **`C2:C66 == C67:C131`** (**65/65** consecutive floats duplicated verbatim back-to-back). |
| `10.1038/s41467-024-45208-z` (`PMID 38332012`, 2024 *Nat Commun*, **Seed #2**) | `corresponding_last` / `USTC_China` | Prior master ledger confirmed; live S3 key verified (`32.5 MB`), partial re-download (~12 MB) due to S3 throttling | `41467_2024_45208_MOESM11_ESM.zip` (32,502,463 B on S3) | **L1 (Priority Investigation)** | Verified in `live_unique_l1_papers_master.csv` (`cluster_C90_libai_cas_ion_ahmu`): 5 main-figure panels across 4 workbooks (e.g., `Fig.1_source_data::v (Periphery) A112:A151 == A152:A191`, 40 consecutive floats; `Fig.3_source_data::j B70:B84 == B93:B107`, 15 floats). |
| `10.1038/s41467-026-69000-3` (`PMID 41620436`, 2026 *Nat Commun*, **Net-New**) | `corresponding_last` / `USTC_China` | Live S3 downloaded & deep OOXML audited | `41467_2026_69000_MOESM4_ESM.xlsx` (3,296,254 B, 82 sheets, 333 numeric vectors, `workbook_total_formulas = 0`, `comments = 0`, `creator = Mint`) | **CLEAN** | **0** exact block clones (`len >= 3`), **0** constant-offset shifts, **0** partial-group (`>= 70%`) shifts, **0** symmetric 3-dp midpoints. |

### Clean Denominators
- **Net-new OA Source Data Excel papers**: **`1/1 = 100.0% CLEAN`** (`0` net-new L1 hits).
- **All OA Source Data Excel papers (including both seeds)**: **`1/3 = 33.3% CLEAN`** (`2/3` Priority Investigation — both pre-identified seeds).

> Note: Per calibrated forensic standards, quantitative anomalies designate **Priority Investigation** tiers pending original lab notebooks, raw instrument exports, and author responses; they do not independently establish intentionality.

## 4. Hygiene Check
- `home` directory path leaks across deliverables: **0**
- Raw email leaks across deliverables: **0**
- Bulky temporary downloads removed from R2 prior to closeout.
