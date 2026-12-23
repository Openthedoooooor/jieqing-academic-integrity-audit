# CAMS-YM-3: Full-Career OA Image Forensics Report — Yanni Ma (CAMS IBMS / PUMC)

- **Audit Date:** 2026-12-24
- **Protocol:** `REDTEAM_PROTOCOL.md` (0% false-positive bar, 100% legal OA only, visual verification via `read_file`)
- **Bottom Line:** **0 new unretracted, unaddressed image duplications/manipulations (`CONFIRMED_PRIORITY_L1 = 0`)** were confirmed across the **14 unretracted original research OA PDFs** harvested and CV-screened. However, live PubMed/Crossref provenance checks surfaced **3 already-retracted papers** (including a **July 2026 retraction**) and **5 papers with published Corrections/Errata** (FP-9), all quarantined cleanly from any new claims.

---

## 1. Strict Disambiguation & Legal OA Denominator

- **Total candidate PubMed records fetched:** 203 (EuropePMC + PubMed E-utilities union)
- **Excluded (other person / other institution / name collision):** 138 (including `PMID:38740543`, *J Gastroenterol Hepatol* 2024, `Yi-Nan Ma`)
- **Final disambiguated career corpus:** **65** records
  - **58** original research articles
  - **4** review articles
  - **3** published erratum / correction notice records
- **Legal OA Asset Coverage:**
  - **20 PDFs harvested & CV-screened:** `17` original research articles (`14` unretracted + `3` already retracted) + `3` published correction notices
  - **19** original research articles: PMC XML available, PDF URLs returned HTTP 403 (not bypassed)
  - **22** original research articles: closed/non-OA (no legal PDF or PMC XML)
  - **364** valid raster figure/image objects extracted and indexed (excluding publisher logos/icons)

---

## 2. CV Screening & Visual Verification (`read_file`)

All CV screening ran remotely on the compute server (`<= 4` threads): exact MD5 hashing, normalized 64×64 correlation (`orig`, `hflip`, `vflip`, `rot180`), SIFT intra-figure clone detection, and SIFT cross-figure/cross-paper matching. All **28 top candidate comparison plates** (with Inferno `|A − B|` diffmaps), **4 published correction notice pages**, and **4 full-page context renders** were directly inspected via `read_file`:

| Category | Plates Inspected | Visual Outcome | Typical Benign Cause |
|---|---:|---|---|
| Diff-page cross-figure SIFT | 10 | 10 / 10 Benign FP | Repeated Y-axis text (`Relative expression`, `Normalized fold expression of miR-148a-3p`), ChIPseeker legend (`Promoter / 5' UTR / ... / Distal Intergenic`), distinct blots/flow data |
| Cross-paper SIFT | 6 | 6 / 6 Benign FP | Shared plot labels (`H&E / Ki-67`, `Relative expression of`), distinct Western blots (`c-Myc` in `26729612` vs `CTDSPL2` in `20932329`) |
| Intra-figure clone SIFT | 12 | 12 / 12 Benign FP | Periodic bar/stacked-bar chart motifs (`31562301`, `29127290`), clipart diagram icons (petri dish & mouse in `29127290`), **FP-8** same-field multi-channel IF splits (`29127290` p10, `34388251` p9) |
| Exact MD5 duplicates | 1 group | Benign Boilerplate | PLoS page-1 header/OA logo shared across `27617961`, `24498243`, `23637748` |
| **Total new unretracted L1** | **28** | **0 Confirmed** | **0% FP enforced via visual plate inspection** |

Plates are stored locally in [plates/](file:///d:/coding/论文审查/reports/cams_full_career_audits/yanni_ma/images/plates/).

---

## 3. FP-9 Quarantine: Already-Retracted & Already-Corrected Career Record

### Already Retracted (3 Papers, All PDFs Harvested)
1. **`PMID:27617961`** (*PLoS Genet* 2016, `10.1371/journal.pgen.1006259`, author pos `10/13`) — **Retracted Jul 9, 2026** (`PMID:42424268`).
2. **`PMID:24498243`** (*PLoS One* 2014, `10.1371/journal.pone.0088057`, author pos `14/18`) — **Retracted Mar 29, 2023** (`PMID:36989263`). Red `RETRACTED` watermark verified visually in [ctx_24498243_p5.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/yanni_ma/images/plates/ctx_24498243_p5.jpg).
3. **`PMID:23637748`** (*PLoS One* 2013, `10.1371/journal.pone.0060369`, author pos `8/13`) — **Retracted Mar 29, 2023** (`PMID:36989265`). Red `RETRACTED` watermark verified visually in [ctx_23637748_p5.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/yanni_ma/images/plates/ctx_23637748_p5.jpg).

### Published Corrections / Errata (5 Papers)
1. **`PMID:25519956`** (*EMBO J* 2015, first author `1/16`) → Author Correction **`PMID:42469446`** (Aug 2026, `45(16):5976-5978`). Visually verified in [notice_42469446_p2.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/yanni_ma/images/plates/notice_42469446_p2.jpg) & [notice_42469446_p3.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/yanni_ma/images/plates/notice_42469446_p3.jpg): Supp Fig 6E overlap corrected; Supp Fig 8B duplicate KO teratoma H&E tile removed (`10 → 9` tiles); Supp Figs S3/S4/S8 legends updated to disclose intentional reuse from Figs 2D/2E/2F/7G/7H.
2. **`PMID:35315911`** (*J Exp Med* 2022, author pos `22/29`) → Correction **`PMID:40184279`** (May 2025). Visually verified in [notice_40184279_p2.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/yanni_ma/images/plates/notice_40184279_p2.jpg) & [notice_40184279_p3.jpg](file:///d:/coding/论文审查/reports/cams_full_career_audits/yanni_ma/images/plates/notice_40184279_p3.jpg): Fig 9 stamped `CORRECTED 28 MAY 2025`.
3. **`PMID:33476555`** (*Dev Cell* 2021, first author `1/36`) → Erratum **`PMID:40485187`** (Jun 2025; non-OA, PDF unavailable).
4. **`PMID:24049083`** (*Nucleic Acids Res* 2014, author pos `10/17`) → Erratum **`PMID:40087890`** (Feb 2025). No new unaddressed image duplication found in screened PDF.
5. **`PMID:24481854`** (*Gastric Cancer* 2015, author pos `6/12`) → Correction **`PMID:36136226`** (2022).

---

## 4. Limitations & Open Gaps

- 41/58 original research articles had no legally retrievable OA PDF (`19` PMC XML-only with HTTP 403 on PDF endpoints; `22` closed/non-OA). Image forensics **cannot** rule out unscreened anomalies in those 41 papers without legal PDF/image access.
- All outputs contain zero researcher personal contact information and zero infrastructure identifiers.
