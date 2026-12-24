# Rank 127 Modality 1 Audit: Wei Kong (`孔炜`, PKU HSC)

**ORCID**: `0000-0001-6720-6810` | **OpenAlex**: `A5032109161`  
**Primary Institution**: Department of Physiology and Pathophysiology, School of Basic Medical Sciences, Peking University Health Science Center (PKU HSC), Beijing, China  
**Verified Career Eras (ORCID Public API)**:
- 1990–1995: Bachelor, Huazhong University of Science and Technology (Wuhan, CN)
- 1995–2000: PhD, Huazhong University of Science and Technology Tongji Medical College (Wuhan, CN)
- 2001–2003: Postdoc, University of Washington (Seattle, US)
- 2003–2005: Postdoc, New York University (New York, US)
- 2005–present: Peking University Health Science Center, Dept. of Physiology and Pathophysiology (Beijing, CN)

---

## 1. Extreme Homonym Firewall & Clean Career Denominators

Because `"Wei Kong"` is a high-frequency homonym (**814** unfiltered PubMed records, including **218** papers from the unrelated **Jilin University / Changchun** vaccine/virology `Wei Kong`), **NO unfiltered name query was executed**. Harvesting combined ORCID `0000-0001-6720-6810`, EuropePMC `AUTHORID`, and anchored PubMed ESearch + EFetch XML author-level verification.

- **Anchored candidates fetched**: `176`
- **Purged homonyms / unverified records from candidate pool**: **`8`** (including Jilin Univ `PMID 29354064`, Jilin/College of Life Sciences `PMID 28705936`, Westlake Univ Engineering `PMID 39556668`, Chengde Medical Univ `PMID 23837070`, UW Pharmaceutics `PMID 14661925` & `14965251`, and affiliation-less records `PMID 22052376` & `24642842`)
- **Total verified papers**: **`168`** (Year span: **`2006–2026`**, with PMCID: **`68`**)
- **Era split**: `2005-present_PKU_HSC`: `162` | `2005-present_PKU_HSC_collab`: `3` | `2003-2005_NYU_postdoc`: `2` | `2001-2003_UW_postdoc`: `1`
- **Authorship role split**: `corresponding_last`: `61` | `corresponding_last_or_senior`: `2` | `co_corresponding`: `11` | `first`: `1` | `middle`: `93`

---

## 2. Official Notices (PubMed XML + Crossref Live Audit)

- **Retractions**: **`0`**
- **Expressions of Concern (EoC)**: **`1`** (**MAJOR FINDING**)
  - **`PMID 26867148`** (`10.1002/stem.2328`, *Stem Cells* 2016) — *"Hyaluronan Is Crucial for Stem Cell Differentiation into Smooth Muscle Lineage."* — Wei Kong `[7/9]`, Dept. of Physiology and Pathophysiology, PKU HSC.
  - Notice: *Stem Cells* 2026 Sep 22;44(10):sxag050, `doi:10.1093/stmcls/sxag050` [`PMID:42768829`].
- **Author Corrections / Errata** (deduplicated across PubMed & Crossref): **`5`**
  1. `PMID 39196139` (`10.1038/s44161-023-00364-1`, *Nat Cardiovasc Res* 2023 — **Seed 2**), Wei Kong `[19/19]` corresponding → Erratum Sep 2025 (`10.1038/s44161-025-00720-3`, `PMID 40890368`).
  2. `PMID 39761974` (`10.1152/ajpcell.00448.2024`, *Am J Physiol Cell Physiol* 2025), Wei Kong `[11/11]` last → Erratum Aug 2026 (`10.1152/ajpcell.00448.2024_COR`, `PMID 42507848`).
  3. `PMID 29089350` (`10.1161/circresaha.117.311450`, *Circulation Research* 2017), Wei Kong `[10/10]` corresponding → Erratum Mar 2018 (`10.1161/RES.0000000000000204`, `PMID 29599281`).
  4. `PMID 29393851` (`10.7554/elife.33432`, *eLife* 2018), Wei Kong `[15/28]` middle → Erratum Feb 2026 (`10.7554/eLife.110882`, `PMID 41641812`).
  5. `PMID 25450370` (`10.1016/j.bbrc.2014.10.053`, *BBRC* 2014), Wei Kong `[5/7]` middle → Erratum May 2015 (*BBRC* 460(3):887).

---

## 3. Seed Verification & Master Ledger Cross-Check

| Paper | Journal (Year) | Wei Kong Role | Master Ledger Status | Live OA / Download Status |
|---|---|---|---|---|
| `10.1038/s41586-025-08792-8` (`PMID 40049228`) | *Nature* (2025) | `corresponding_last` (`26/26`) | **CONFIRMED** (`PRIORITY_INVESTIGATION`, `ADV-4`, line 640: 5 `<f>=0` exact block-copy/tampering anomalies in SI_Fig.3 ZIP) | Not in PMC OA; `static-content.springer.com` returned **HTTP 503** (skipped, no bypass) |
| `10.1038/s44161-023-00364-1` (`PMID 39196139`) | *Nat Cardiovasc Res* (2023) | `corresponding_last` (`19/19`) | **CONFIRMED** (`PRIORITY_INVESTIGATION`, `ADV-17`, line 1158: `<f>=0` ED Fig. 1f affine ratio `B=1.765943*A`, `r=1.00000000`) | Not in PMC OA; `static-content.springer.com` returned **HTTP 503** (skipped, no bypass) |
| `10.1038/s41392-023-01313-x` (`PMID 36907919`, `PMC10008839`) | *STTT* (2023) | `middle` (`15/17`) | **CONFIRMED** (`PRIORITY_INVESTIGATION`, `ADV-6`, line 1230: Image Forensics Fig. 1b vs Fig. 7b clone) | **Downloaded via AWS S3** (`MOESM2–4.xlsx`): OOXML **CLEAN** (FP leading-zero trap cleared) |
| `10.1038/s41467-020-19691-z` (`PMID 33219235`, `PMC7679402`) | *Nat Commun* (2020) | `middle` (`20/23`) | **CONFIRMED** (`API_LOCKED_UNFLAGGED`, `ADV-18/Live`, line 1459: Figure 5b exact block copy, `<f>=0`) | **LIVE REPRODUCED via AWS S3** (`MOESM4.zip` unpacked, `Figure 5` `E/F/G` vs `S/T/U` exact clone) |

---

## 4. Legal OA Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)

- **PMCIDs probed via AWS S3 + EuropePMC `fullTextXML`**: `68` (`59` found in versioned `pmc-oa-opendata` `{PMCID}.1/`)
- **Spreadsheets downloaded & discovered**: **`32`** files across **`11`** unique papers (`1` ZIP unpacked: `MOESM4_ESM.zip`)
- **Spreadsheets scanned with 12 OOXML detectors**: **`30`** (`0` errors; `2` bulk >25 MB files skipped cleanly: `PMC12495022/MOESM15` 30.8 MB, `PMC13370026/MOESM4` 90.4 MB)
- **Springer CDN direct ESM probes**: `418` attempts returned **HTTP 503** (transparently logged; no Cloudflare/CAPTCHA bypass)
- **Raw detector flags**: **`5`** workbooks → **Red-Team Adjudication**:
  - **`1` CONFIRMED L1 (Known Master Ledger, reproduced live from AWS S3)**: `PMID 33219235` / `PMC7679402` (`10.1038/s41467-020-19691-z`, *Nat Commun* 2020, `083020 NCOMMS-19-1158189B Source Data.xlsx`, `workbook_total_formulas=0`, `target_range_formulas=0`, sheet `Figure 5`): 3 exact block-copied columns copying `WT Adv-FAM3D Ctrl` (`E/F/G`) to `WT Adv-FAM3D DSS` (`S/T/U`). (Note: master ledger lists `PMC7680119`; live PubMed XML confirms `PMC7679402`.)
  - **`0` Net-New L1/L2 Excel Findings**
  - **`4` Cleared False-Positive Traps**:
    1. `PMC7519161` (`10.1038/s41467-020-18433-5`, `MOESM15`, `Figure S23`): `A9="A8+1"`, `A10="A9+1"` — benign row index counter (`461`, `462`).
    2. `PMC12495022` (`10.1038/s41467-025-63876-z`, `MOESM7`, `Data 5_ATAC-seq_down`): `p.adjust` vs `qvalue` (`n=320`, `r=1.0`, `slope=0.81542391`) — standard R `clusterProfiler`/`qvalue` mathematical identity `qvalue = pi0 * p.adjust`.
    3. `PMC10928436` (`mmc2.xlsx`, `Table S2`): 14-digit floating-point computational exports with uniform decimal pairs (`97`, `38`, `07`, `58`) — not a keyboard walk.
    4. `PMC10008839` (`41392_2023_1313_MOESM4_ESM.xlsx`, `细胞脂质组学结果`): LC-MS values near `0.002–0.003` with leading zeros (`'00'`: 1519, `'01'`: 436) — not a keyboard walk.

---

## 5. Privacy & Hygiene

- Non-author third-party Excel `docProps/core.xml` creator/modifier usernames: **omitted** from this report.
- Verified **`0` `[REDACTED_PATH] leaks** and **`0` raw email leaks** across all synced deliverables.
