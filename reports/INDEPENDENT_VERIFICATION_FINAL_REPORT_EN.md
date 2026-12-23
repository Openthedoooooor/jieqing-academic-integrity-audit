**[简体中文](independent_redteam_audit/INDEPENDENT_REDTEAM_FINAL_REPORT.md) | English**

# Independent 40-Track Cross-Verification and Falsification Audit — Final Master Verdict

**Audit Scope:** Verification Tracks `V01`–`V40`  
**Audit Date:** December 21, 2026  
**Primary Corpus:** 1,539 unique papers in the master Tier-1 (*L1*, high-certainty objective anomaly) ledger

- **Verification Scale:** **40 independent cross-verification and falsification tracks (`V01`–`V40`)**, with all computationally intensive tasks executed on two dedicated remote Linux compute clusters (48-thread / 250 GiB RAM and 104-thread / 503 GiB RAM). Collectively, the audit re-examined **more than 100,000 cached and live open-access spreadsheets**, PMC JATS XML full-text records, full-resolution forensic figure plates, RefSeq/genomic DNA BLAST alignments, and live OpenAlex, Crossref, and PubMed metadata APIs for all 1,539 papers.
- **Per-Paper Coverage:** **`1,539 / 1,539` (100%)** underwent live API, metadata, and provenance verification. Of these, **`1,533 / 1,539` (99.61%)** completed independent paper-by-paper verification across tracks `V01`–`V40`, including all `714` previously unverified `API_LOCKED_UNFLAGGED` Source Data Excel papers, `3` previously skipped image papers, all `254` closed-form clinical/ML papers, `202` primer/shRNA BLAST papers, `42` image-forensics papers, `27` *Nature* flagship papers, `162` *Nature* portfolio sub-journal papers, `31` abbreviated `Nat*` sub-journal papers, `14` Statcheck papers, `2` PDF-vector papers, `60` full-text editorial notices, and `208` omics-tagged papers.
- **Key Machine-Readable Outputs** *(archived in the master verification directory)*:
  - Full 1,539-paper reconciled verdict table: `master_redteam_reconciled_1539.csv`
  - Aggregate statistical summary JSON: `master_redteam_summary.json`
  - Actionable purge, quarantine, and downgrade manifest: `redteam_actionable_patch_manifest.json`
  - Master reconciliation compiler script: `compile_40agent_master_redteam.py`

> **Evidence-Tier Definitions (used throughout this report):**
> - **Tier 1 (`L1`, Primary Evidentiary Anomaly):** A mathematically, physically, molecularly, or pixel-level objective discrepancy with extremely low probability under normal experimental variation (for example, transformed image duplication, high-frequency spectral noise correlation, constant-offset spreadsheet block copying, or mistargeted primer sequences).
> - **Tier 2 (`L2`, Suspected Technical Anomaly):** A notable discrepancy that may reflect unintentional error, rounding, formatting, or an alternative benign explanation requiring raw-data inspection.
> - **Tier 3 (`L3`, Triage / Risk-Priority Signal):** Weak statistical or bibliometric signals used solely to prioritize deeper inspection, never as standalone evidence of misconduct.

---

## 1. Executive Verdict: Resilient Forensic Core, Material Errors in v3 Headline Claims

> [!IMPORTANT]
> **Overall Verdict: `CONDITIONAL PASS ON CORE FORENSICS / FAIL ON v3 HEADLINE CLAIMS & PIPELINE HYGIENE`**
>
> 1. **The evidentiary foundation withstood adversarial testing.** Across the 1,539-paper master ledger, **pure forensic false positives (`RETRACT_CLAIM_FP`) totaled just `11` papers (`0.71%`)**, **residual retracted papers totaled `0` (`0.00%`)**, and **directly confirmed priority Tier-1 anomalies reached `1,228` papers** (`1,234` including 6 API-verified inherited records, or **`80.18%`**). Crucially, the study's central cross-national finding — the **global mechanism bifurcation** (purely Western *Nature* papers: `0/240` synthetic-type anomalies vs. `3.33%` exact `1.0×` copying; Singapore NUS/A*STAR: `2/20` synthetic-type; 10-year clinical regression XML comparison: `p = 0.00385`; 17-year primer BLAST flatline vs. a fivefold drop in misidentified ICLAC cell lines) — **survived intact** after re-scanning 1,228 workbooks with `.xls` support and updated offset rules.
> 2. **Several prominent v3 headline claims were falsified or lost statistical significance:**
>    - **"Top-10 comprehensive flagship hospitals: `0/300 (0.00%)`" is factually wrong (falsified).** The actual combined sample was `240` papers (`239` unique), containing **`4/240 (1.67%)`** Tier-1 anomalies. The v3 report mistakenly substituted deduplicated new discoveries (`novel_l1 = 0`) for the prevalence rate.
>    - **"Elite life-science institutions: `0/153`" and "CAS 16 institutes: `4/290` zero-pre-subtraction net denominator" are invalid.** Those cohorts pre-excluded **43,000 to 143,000 prior DOIs** (pre-subtraction bias), yielding residual rates rather than unbiased prevalence estimates.
>    - **Three headline significance tests collapsed to non-significance (`NS`):** Harbin Medical University pharmacy (`27.3% vs. 0%, p = 0.0367*`) fell to **`1/7 vs. 0/20 (p = 0.259, NS)`** after removing two discovery seeds; *Nature Chemistry* (`4/40, p = 0.0195*`) fell to **`3/39 (p = 0.0665, NS)`** after quarantining one Hong Kong University paper; cardiac-cohort `C7` (`p = 0.0439*`) fell to **`2/13 vs. 2/60 (p = 0.143, NS)`** after removing a non-corresponding middle author; and the `M16+M21` three-era temporal trend fell to **`p = 0.0669 (NS)`** after removing two non-Mainland / dual-corresponding papers.
>    - **"Top-100 true anomaly precision: `99.0% (98/99)`" was materially overstated.** Among ranks 31–100, unresolved Mainland priority Tier-1 papers accounted for **`42/70 (60.0%)`**, and the range contained **5 non-Mainland leaks**, **3 previously corrected or Expression-of-Concern (EOC) papers**, and **2 pure false positives** — including a newly identified failure mode, **FP-13 (discrete cell-count / field-of-view area quantization midpoint artifact)** at rank `#87` (*Nature Metabolism*, 2025).
>    - **Mandatory ledger hygiene removals total `100` papers (`6.50%`), alongside `195` (`12.67%`) `QUALIFIED` entries separated from the priority count.** The audit also uncovered **18 confirmed Chinese homonym author-collision groups**, **1 mismatched DOI standing in for a UK *Immunity* paper**, **38 mismatched PMCIDs**, **31 unsynchronized live corrigenda**, **464 blank `evidence_brief` fields**, and **10 core source-code defects**.

---

## 2. Full 1,539-Paper Reconciliation Matrix

| Final Verification Verdict | Papers | Share | Required Governance Action |
|---|---:|---:|---|
| **`CONFIRMED_PRIORITY_L1`** *(verified against primary artifacts)* | **1,228** | 79.79% | **Retain:** Confirmed unresolved Mainland priority Tier-1 |
| **`INHERITED_ADV_PRIORITY_API_VERIFIED`** *(full API/metadata check)* | **6** | 0.39% | **Retain:** Combined priority Tier-1 = **`1,234` (`80.18%`)** |
| **`QUALIFIED_L1_ALT_POSSIBLE`** *(plausible benign/alternative explanation)* | **195** | 12.67% | **Segregate in separate column:** Do not merge into unambiguous count |
| **`DEMOTE_TO_L2`** *(actually Tier 2 or self-labeled L2 erroneously promoted)* | **34** | 2.21% | **Remove from Tier 1 → Tier 2** |
| **`NON_MAINLAND_LEAK`** *(FP-10 non-Mainland corresponding authorship)* | **28** | 1.82% | **Remove from Mainland ledger → international/HK/Macau quarantine** |
| **`ALREADY_CORRECTED_OR_EOC`** *(FP-9 targeted Corrigendum or EOC)* | **27** | 1.75% | **Move from unresolved Tier 1 → corrected/EOC archive** |
| **`RETRACT_CLAIM_FP`** *(pure false positive)* | **11** | 0.71% | **Purge permanently** |
| **`ALREADY_RETRACTED`** *(residual retracted paper)* | **0** | 0.00% | **Pass (zero residual)** |
| **`UNVERIFIABLE_NO_RAW_ARTIFACT`** *(no public or cached primary file)* | **10** | 0.65% | **Hold pending artifact** *(down from 65 via cross-cluster recovery, −84.6%)* |
| **Total (`live_unique_l1_papers_master.csv`)** | **1,539** | **100.00%** | **Mandatory removals: `100` (`6.50%`); active Mainland Tier 1: `1,234` priority + `195` qualified** |

### Breakdown by Original Detection Modality (Post-Arbitration, `V01`–`V40`)

| Original Modality Label | Total | Confirmed Priority | API Inherited | Qualified | Demote to L2 | Non-Mainland Leak | Corrected / EOC | Pure FP | Unverifiable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Source Data Excel | 1,016 | 836 | 6 | 116 | 10 | **22** | 17 | 4 | 5 |
| Closed-Form Clinical / ML | 254 | 183 | 0 | 37 | **19** | 1 | 2 | **7** | 5 |
| Primer/shRNA BLAST | 190 | 150 | 0 | 29 | 3 | 2 | 6 | **0** | 0 |
| Image Forensics (CV / GPU) | 42 | 31 | 0 | 7 | 0 | 2 | 2 | **0** | 0 |
| Biomedical Statcheck *(12/14 actually M8)* | 13 | 9 | 0 | 3 | 1 | 0 | 0 | **0** | 0 |
| BLAST + Excel (dual modality) | 11 | 10 | 0 | 1 | 0 | 0 | 0 | **0** | 0 |
| Omics + Excel *(all Omics tags are FP-12)* | 9 | 7 | 0 | 1 | 0 | 1 | 0 | **0** | 0 |
| PDF-Vector *(1/2 actually Excel)* | 2 | 2 | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Statcheck + Excel | 1 | 0 | 0 | 0 | 1 | 0 | 0 | **0** | 0 |
| Omics + BLAST *(Omics tag is FP-12)* | 1 | 0 | 0 | 1 | 0 | 0 | 0 | **0** | 0 |

---

## 3. Complete List of 11 Purged False Positives and 28 Non-Mainland Quarantines

### 3.1 Eleven Pure False Positives (`RETRACT_CLAIM_FP`, Permanently Removed)

All 11 papers had passed earlier internal screening (`ADV-1` through `ADV-18`) undetected:

1. **`10.1038/s42255-025-01379-7`** (*Nature Metabolism*, 2025; Top-100 rank `#87`; `V27`/`V34`): **New failure mode FP-13 — discrete count / microscopy field-of-view area quantization midpoint artifact.** In `MOESM9::Fig. 3g`, all `35/35` apparent midpoints are exact integer cell counts divided by the field-of-view area `0.0774349 mm²` (`Δ = 12.91407249`), not 16-digit IEEE-754 synthetic midpoints.
2. **`10.1038/s41467-024-45101-9`** (*Nature Communications*, 2024; Top-100 rank `#54`; `V27`): **FP-2 shared baseline.** `SFig 5b` explicitly labels a shared `'0 min'` zero-point baseline across series.
3. **`10.1371/journal.ppat.1013481`** (*PLOS Pathogens*, 2025; `V26`): **FP-4 rounding / arithmetic step grid.** The 143 flagged duplicates reflect `[5e-6, 5e-6, 6e-6]` rounding and a `+0.06` step grid (`[0.06, 0.12, 0.18]`).
4. **`10.1038/s41419-023-05814-z`** (*Cell Death & Disease*, 2023; `V01`/`V24`): **FP-12 omics-only record mislabeled as Excel.** No Excel anomaly exists; the record actually concerns private GEO accession `GSE154395` (and was already labeled `L2-Omics Excluded from Excel L1 Rate` in its source table).
5. **Seven closed-form clinical/ML false positives (`FP-6`, `V13`):**
   - `10.1186/s12877-026-07277-1` (Z-score mislabeled as β; 6/6 rows satisfy `B² = Wald`)
   - `10.21037/tp-2026-0587` (5-fold cross-validation mean)
   - `10.3389/fmed.2025.1603472` (5-fold cross-validation mean)
   - `10.3389/fonc.2025.1485393` (5-fold cross-validation + 3-class setting)
   - `10.1186/s12885-024-11995-3` (overlapping decision thresholds)
   - `10.1007/s12672-023-00837-6` (small-sample single-false-positive ceiling overlap)
   - `10.21037/jgo-23-587` (pixel-level segmentation metric definition)

### 3.2 Twenty-Eight Non-Mainland Leaks (`NON_MAINLAND_LEAK`, FP-10 Quarantine)

- **Four overseas-only papers with zero Mainland-affiliated authors (`V10`/`V12`/`V15`/`V25`/`V26`):**
  - `10.1016/j.immuni.2019.09.006` (**Mismatched DOI standing in for a UK King's College London / University of Birmingham paper, `PMID 31628053`.** The actual immunology dossier Paper 17 is `10.1016/j.immuni.2019.06.014`, which carries a 2025 corrigendum `10.1016/j.immuni.2025.06.015`.)
  - `10.1038/s41590-020-0730-5` (Aarhus University, Denmark; 0 China-affiliated authors)
  - `10.1038/s42255-020-00289-0` (NINDS/NIH, United States; 0 China-affiliated authors)
  - `10.1172/jci.insight.186504` (Boston Children's Hospital / Brigham and Women's Hospital, Harvard, United States; 0 China-affiliated authors)
- **Three *Nature* flagship papers with overseas-only corresponding authors (`V29`/`V32`, verified directly on publisher pages):**
  - `10.1038/s41586-023-06519-1` (Weill Cornell Medicine, United States)
  - `10.1038/s41586-022-04888-7` (Institute of Cancer Research, London, United Kingdom; misclassified by prior check `ADV-4`)
  - `10.1038/s41586-022-05030-3` (Karolinska Institutet, Sweden)
- **Twenty-one additional papers lacking Mainland corresponding authorship:** including groups at Harvard/DFCI/BWH (`s41556-020-0562-4` Top-100 `#9`, `s41467-023-38443-3`, `s41467-020-18379-8`), UC Berkeley (`s41556-020-0485-0` Top-100 `#34`), Yale, Northwestern, Rutgers, NIH, Penn State, UIUC, Tufts, University of Chicago, Amsterdam, Utrecht, Aix-Marseille, and Hong Kong / Macau universities (HKU `s41467-021-23659-y` and `s41557-026-02233-3`, CUHK `s41467-021-27683-w`, HK PolyU `s41467-024-53006-w`, HKUST/Mayo `s41590-023-01640-9`, University of Macau `thno.122009`). *(Full 28-DOI manifest archived in `redteam_actionable_patch_manifest.json`.)*

---

## 4. Verdict on Core v3 Scientific Claims: Survived vs. Falsified

| v3 Headline Claim | Audit Verdict | Independent Recomputation & Primary-Artifact Evidence | Verification Tracks |
|---|---|---|---|
| **Global mechanism bifurcation:** Western *Nature* `0/240` synthetic vs. `8/240 (3.33%)` `1.0×` copy; Singapore `2/20` synthetic | **SURVIVED** *(3 minor fixes)* | Re-scanning all `1,228` workbooks with `.xls`, midpoint, and Rule #7 checks yielded `0` new synthetic false negatives across Western, Japanese, and South Korean controls; `360` papers had zero leakage. Minor fixes: Western workbook count is **`1,035`** (not `>1,060`); the Hawaii *Sci Adv* case spans 7,882 rows and omitted column 5. | `V16` |
| **`M34` 10-year clinical regression XML (`2.14% vs. 0.00%, p = 0.00385**`) & `M22/M23/M24`** | **SURVIVED** *(lag & exposure caveats)* | `M34` confirmed at `15/700 vs. 0/350` (Med-AI corrected to `3/300` after removing 1 prior FP). Despite SPSS exposure asymmetry in `M22/M24`, stripping `C1/C2` and FP-6 leaves **`OR = 4.34–8.36, p < 1e-6`**; `385` papers had zero leakage. | `V18`, `V31` |
| **17-year Young-Investigator BLAST (`9.18%, p = 0.79`) & ICLAC fivefold drop (`8.14% → 1.62%, p = 1.42e-6`)** | **SURVIVED ARITHMETICALLY** *(sparse early era)* | `1,184` papers / `512` with sequences showed zero cross-wave duplicates and zero non-Mainland leaks. ICLAC Tier-2 spot-check confirmed `53/54 (98.1%)` represented actual experimental use (1 introduction-only FP). Live markdown still displayed stale v1 numbers. | `V18`, `V22`, `V39` |
| **Image forensics (42 papers), BLAST (202), and *Nature* flagship (27) pure precision** | **ZERO FORENSIC FP** *(cleanse non-Mainland & notices)* | `0/42` visual FPs, `0/202` off-target BLAST FPs, and `0/27` mathematical FPs in *Nature*. However, the three sets contained `2`, `1`, and `3` non-Mainland leaks respectively plus several corrigenda (strict Mainland *Nature* count: **`24` papers**). | `V09`, `V11`, `V12`, `V32` |
| **21-paper immunology author dossier (`11` priority / `1` blue / `9` downgraded)** | **11/11 REPRODUCED / "CLOSED" CLAIM FAILED** | All 11 priority papers reproduced (0 FP). However, the master ledger still flagged 4 downgraded papers as `PRIORITY`, omitted Paper 17 (wrong DOI standing in, 2025 corrigendum unrecorded), hit HTTP 429 on 5/14 NCBI checks, and left retracted phrasing in summary tables. | `V12`, `V21`, `V25` |
| **Pure Omics 198-paper exclusion (`MTBLS 401` queue artifact)** | **100% CENSUS CONFIRMED** | Full census confirmed **`220/220` MTBLS accessions returned `HTTP 401`**, with `0` missed iProX mirror FPs. However, 10 cross-modal `MTBLS 401` tags persisted in the master ledger, and `live_interim_synthesis_report.md` still printed `Omics L1 = 208`. | `V19`, `V20` |
| **Top-10 comprehensive flagship hospitals: `0/300 (0.00%)`** | **FALSIFIED (major error)** | `C216+C218+C246` contained only **`240` papers (`239` unique)** with **`4/240 (1.67%)` Tier-1 anomalies**, confusing `novel_l1 = 0` with prevalence. `C208 (1/80)` was also omitted. | `V17`, `V37` |
| **Elite life sciences `0/153` & CAS 16 institutes `4/290` "zero pre-subtraction"** | **FALSIFIED (pre-subtraction bias)** | `C193/C194` pre-excluded **50,110 DOIs**, and `C181/C200/C201/C190/C183` pre-excluded **43,000–143,000 DOIs**. `37.2%` of CAS 16 institutes had non-zero pre-subtraction. `PKU/THU 0/40` and `NWPU/BIT 0/30` omitted paired positive arms from the same batch. | `V17`, `V37` |
| **Harbin Medical University pharmacy (`27.3% vs. 0%, p = 0.0367*`)** | **FALSIFIED (seed-inclusion bias)** | `3/11` included 2 discovery seeds. Excluding seeds drops the result to **`1/7 vs. 0/20 (p = 0.259, NS)`**. Additionally, `7/9` Crossref timeouts silently recorded `false`. | `V18`, `V24`, `V28` |
| ***Nature Chemistry* (`4/40, 10.0%, p = 0.0195*`)** | **LOST SIGNIFICANCE (`NS`)** | Removing HKU paper `s41557-026-02233-3` yields **`3/39 (7.69%)`**: **`p = 0.0665 (NS)`** vs. biomedical baseline (`p = 0.0753` vs. Western *Nature*). | `V03`, `V24`, `V28` |
| **Zhengzhou Univ. chemistry/materials (`4/39 = 10.26%`), `C9 vs. 211`, and `ZZU1H` (`15.6%`)** | **CONTAMINATED / SHRUNK** | Re-checked 9 clean papers and removed a misattributed Zhengzhou Univ. of Light Industry paper (calibrated **`3/29 = 10.34%`**). `PMC12749790` appeared in both C9 and 211 (`p = 1.00` deduplicated). `ZZU1H` included 2 non-hospital corresponding papers (calibrated **`3/30 = 10.0%`**); main campus vs. affiliated shrunk to `7/96 (p = 0.0454)`, post-hoc pooled. | `V18`, `V28`, `V35` |
| **Cardiac cohort `C7` (`3/14 vs. 2/60, p = 0.0439*`) & `M16+M21` trend** | **LOST SIGNIFICANCE (`NS`)** | Excluding a non-corresponding middle author drops `C7` to **`2/13 vs. 2/60 (p = 0.143, NS)`**. Removing 2 non-Mainland / dual-corresponding papers drops `M16+M21` to **`p = 0.0669 (NS)`**. | `V32`, `V36` |
| **Top-100 true anomaly precision: `99.0% (98/99)`** | **OVERSTATED** | Among ranks 31–100, unresolved Mainland priority Tier-1 papers were **`42/70 (60.0%)`** (`84.3%` including `QUALIFIED`), with 5 non-Mainland leaks, 3 corrected/EOC papers, and 2 pure FPs (`#54`, `#87`). | `V09`, `V27` |
| ***Nature* flagship sub-journals: `163 papers (0% FP)`** | **UNDERCOUNTED & RUBBER-STAMPED** | Missed 31 abbreviated `Nat ...` titles (true count **`194`**) and mixed in *Nature Protocols*. Prior check `ADV-17` stamped `PRIORITY` on `21/24` papers whose automated reproduction returned zero; set also included 8 non-Mainland leaks. | `V10`, `V26` |

---

## 5. Systemic Engineering Defects, Attribution Risks, and Data Hygiene Debt

1. **Ten core engineering defects (`V19`, `V23`, `V24`):**
   - **`BUG-08` (shared-formula empty-text defect):** `quick_ooxml_triage.py` and 70 scripts across 41 cluster directories checked `f_el.text` instead of `f_el is not None`, miscounting Excel dragged shared-formula child cells (`<f t="shared" si="..."/>`) as "0 formulas." Of 245 papers claiming `<f> = 0`, **`88` (`35.9%`) actually contained `<f>` tags** (targeted verification of 30 sheets found `0/30` pure FP-1 errors, but this violates the formula-inspection rule).
   - **`norm_tier()` and monotonic `max()` escalation:** Regex matching checked `\bL1\b` before `\bL2\b`, promoting records explicitly labeled `'L2 ... Excluded from L1 Rate'` into Tier 1. A monotonic `max()` aggregator also overwrote downstream Tier-2 downgrades (**8 high-confidence L2 leaks**).
   - **Hardcoded reports and broken links:** `build_grand_trends_report_v3.py` hardcoded all 3 SVG charts and headline numbers. `build_live_meta_analysis.py` failed to strip 198 pure-omics entries from `pm_pairs` (leaving `Omics = 208`), broke `151/179` cluster denominators to `X/0 (0.0%)`, and left **464 `evidence_brief` fields blank** (0 true orphans).
   - **In-sample benchmark overfitting (`V39`):** Prior "0% FPR / 100% recall" figures were tuned in-sample on `N = 1–3` clean controls. In live screening, raw-detector false-positive rates reached **`94%–99.4%`**.
2. **Author attribution fairness and homonym risks (`V29`):**
   - The audit uncovered **18 confirmed Chinese homonym collision groups** in the master ledger (for example, merging four distinct researchers sharing the same common romanized surname — including a forestry geneticist merged into medical/orthopedic papers — and merging a US NIH researcher into a Mainland cluster).
   - **Middle-author misattribution:** Several non-corresponding middle authors at major universities and hospitals were displayed in the principal-investigator column (`3/3` papers for one university author; `2/3` for one hospital author).
   - **Short-string matching defect:** `build_p0_campus_shortlist.py` awarded `+50` repeat-offender points on short surname substrings, erroneously linking oncology papers to unrelated crop-genetics academicians.
3. **Metadata hygiene and update lag (`V14`, `V15`, `V25`, `V30`, `V38`):**
   - **38 mismatched `pmcid` records** (e.g., a reproductive-medicine paper linked to a Weddell seal genome) and **10 drifted titles** were all confirmed by `V38` to be **pure metadata pollution (`0/48` wrong-paper forensic audits)**, with 36 true PMCIDs recovered.
   - **31 unsynchronized live corrigenda** (57/88 notices synced), **72/80 missing PMIDs recovered**, **42 fragmented journal spellings**, stale `audit_statistics_master.csv` (frozen at December 16), and **`+44.1%` multi-label inflation** (`+70.5%` in top-tier journals) in `institution_tier_comparison.csv`.
   - **Reverse boundary check (`V22`):** `71/73 (97.3%)` permanent exclusions were valid, but *Nature* 2025 `10.1038/s41586-025-08656-1` had its independent BLAST Tier-1 finding dropped merely because its Excel finding was downgraded to Tier 2. Spot-checks of Tier-2 pools flagged `4/25` Excel L2 papers (including *Nature Chemical Biology* 2026 `s41589-026-02195-0`, 9/9 exact midpoints) and `3/12` image L2 papers as missed Tier-1 candidates.

---

## 6. Mandatory Pre-Release Remediation Roadmap (v4 Release Gate)

1. **Priority 0 — Apply ledger patches (`redteam_actionable_patch_manifest.json`):** Permanently purge **11 `RETRACT_CLAIM_FP`**, quarantine **28 `NON_MAINLAND_LEAK`**, downgrade **34 `DEMOTE_TO_L2`**, archive **27 `ALREADY_CORRECTED_OR_EOC`**, and strictly separate **195 `QUALIFIED`** records from the **`1,234` `PRIORITY`** count. Backfill **72 PMIDs**, repair **38 mismatched PMCIDs**, synchronize **31 live corrigenda**, and replace the mismatched UK *Immunity* DOI with `10.1016/j.immuni.2019.06.014` (flagged with its 2025 corrigendum).
2. **Priority 0 — Retract or rewrite falsified claims:** Withdraw "Top-10 comprehensive hospitals `0/300 (0.00%)`", "elite life sciences `0/153` unbiased zero", "CAS 16 institutes zero pre-subtraction", Harbin Medical University pharmacy `p = 0.0367*`, *Nature Chemistry* `p = 0.0195*`, `C7` `p = 0.0439*`, and "Top-100 `99.0%`", replacing them with the calibrated figures and unbiased denominators in Section 4.
3. **Priority 1 — Refactor core pipeline and disambiguation:** Fix `build_live_meta_analysis.py` (`norm_tier()` regex order, preserve downstream downgrades, strip pure omics from `pm_pairs`, populate `evidence_brief` and 151 cluster denominators, normalize 42 journal names, expand country quarantine rules). Deploy **`f_el is not None` shared-formula parsing and an FP-13 discrete-quantization filter** across all scanners. Replace hardcoded SVGs in `build_grand_trends_report_v3.py` with dynamic generation. Enforce **ORCID / OpenAlex Author ID disambiguation** to eliminate homonym collisions and non-corresponding middle-author attribution.

---

## 7. Index of 40 Independent Verification Tracks (`V01`–`V40`)

All per-track machine-readable verdicts (`verdicts.json`, `summary.json`, and narrative reports) are archived under `reports/independent_redteam_audit/`:

- **Unverified Excel corpus (`714` papers, 8 shards):** `V01`–`V08` (`RT01_excel_shard1` through `RT08_excel_shard8`)
- **Cross-examination of prior modalities:** `V09` *Nature* 27 / Top-30 · `V10` *Nature* Flagships 162 · `V11` Visual Images 42 · `V12` BLAST 202 · `V13` Closed-Form Clinical/ML 254 · `V14` Statcheck / PDF-Vector / 60 Notices · `V15` Full 1,539 API Hygiene & Qualified Entries
- **Macro controls, clean lighthouses, code, and deep dives:** `V16` International Controls & Bifurcation · `V17` Clean-Lighthouse Falsification · `V18` Statistical Consistency · `V19` Codebase Bug Hunt · `V20` Omics 208 Census · `V21` 21-Paper Immunology Dossier Stress Test · `V22` Boundary Exclusions & Tier-2 Leakage
- **Targeted forensic sweeps & arbitration:** `V23` `BUG-08` Shared Formula Hunt · `V24` L2 Leaks & Seed Bias · `V25` Mismatched DOI Census · `V26` Abbreviated `Nat*` 31 & Prior Checks · `V27` Top-100 Ranks 31–100 · `V28` Five Structural Hotspots · `V29` Homonym & Attribution Fairness · `V30` Macro Retraction Watch Audit · `V31` International Waves `M15`–`M32` · `V32` *Nature*-27 & `C1`–`C11` Corresponding-Authorship Arbitration · `V33` Cross-Cluster Artifact Recovery · `V34` FP-13 Midpoint Quantization Hunt · `V35` Ring-3 Hospitals Raw Audit · `V36` Temporal Cohorts `M16`–`M35` · `V37` Pre-Subtraction Bias & False Negatives · `V38` 38 Mismatched PMCIDs · `V39` Benchmarks, GPU & 17-Year Curves · `V40` Cell-Level Arbitration of `V33`
