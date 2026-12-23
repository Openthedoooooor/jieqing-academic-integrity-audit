---
name: scientific-integrity-forensics
description: >-
  Comprehensive multi-modal scientific data integrity audit playbook for LLMs and
  autonomous research-agent fleets. Use whenever the user asks to detect, verify,
  reproduce, or systematically screen academic papers for data fabrication,
  Source Data Excel manipulation, image/Western-blot duplication, faulty
  primer/shRNA/sgRNA sequences, misidentified ICLAC cell lines, statistical
  reporting errors (statcheck), or unavailable omics depositions — while strictly
  enforcing 0% false positives, fair attribution, anti-confirmation-bias controls,
  and optimal compute/quota efficiency.
---

# Scientific Integrity Forensics (LLM Multi-Modal Audit Playbook)

This skill distills the operational architecture, mathematical detectors, zero-false-positive (0% FP) verification gates, and anti-bias governance rules proven across **115 completed audit clusters, 170 cohorts, 3,009 visually audited image papers, 4,674 BLAST-audited papers, 38,951 OOXML workbooks, and 1,720 strictly deduplicated unretracted anomalies at 0.0% FP**.

---

## 1. The Five Iron Laws (Non-Negotiable Guardrails)

1. **Zero-False-Positive Raw-Evidence Gate**: NEVER elevate an automated alert to a confirmed finding (`L1`/`L2`) without inspecting the **raw underlying artifact**:
   - *Excel*: raw OOXML (`sheet*.xml` `<f>` tags, `sharedStrings.xml`, `xl/comments*.xml`, `docProps/core.xml`), figure captions, and live PubMed/Crossref errata/retraction status.
   - *Images*: lossless native-DPI original PDF extraction + 400–600% CLAHE / Inferno diffmap + **mandatory human-eye/vision inspection** of every evidence plate.
   - *Oligonucleotides*: full NCBI BLAST verification against both declared species and human/mouse/rat RefSeq (`0` mismatches vs alternative gene; rule out isoforms/paralogs/reverse-complement conventions).
   - *Omics*: live API verification across BOTH primary and regional mirror APIs (e.g., ProteomeCentral AND iProX ProXI API to eliminate sync-lag FPs).
2. **Honest Clean Denominators & Zero Guilt-by-Association**: Always publish the **exact CLEAN denominator** (e.g., `18/20 = 90.0% CLEAN`) alongside hits. Strictly separate `corresponding/last author` vs `middle co-author` roles; run independent non-overlapping checks on collaborators before implying shared responsibility.
3. **Anti-Confirmation-Bias Controls**: Never declare a risk factor causal without a **matched negative control arm** (e.g., our within-MetaboLights Locked-401 vs Public-200 trial falsified our own naive HTTP-401 fraud hypothesis, revealing a systemic platform curation failure instead). Always benchmark institutions/regions against matched external controls (e.g., US/EU Top-12, APAC, pure basic-science campuses).
4. **Strict Quarantine of External Controls**: When auditing external/international comparison cohorts, NEVER save their hits to `verified*.csv` or merge them into target-country counters. Use dedicated quarantined filenames (e.g., `intl_control_hits.csv`) and assert zero cross-contamination programmatically.
5. **100% Legal Access & Ethical Hygiene**: Only audit legally accessible open-access sources (PMC/EuropePMC/publisher OA/official TDM APIs/user-supplied licensed PDFs). NEVER bypass paywalls, CAPTCHAs, Cloudflare challenges, or anti-bot gates. Immediately anonymize any clinical patient PII discovered in supplementary spreadsheets.

---

## 2. Modality ROI Decision Tree (Where to Spend Compute & Tokens First)

Choose the audit modality based on **publication era**, **available artifacts**, and **empirical yield**:

| Priority | Modality | Typical Unretracted Yield | Best Target Era / Journals | Compute Profile & Token Efficiency |
|---:|---|---:|---|---|
| **P0** | **Source Data Excel (`.xlsx`/`.xls`/`.zip`)** | **10%–20%** (hotspots) / **1%–3%** (clean & US/EU) | 2019–2026 mandatory-Excel journals (*Nat Commun*, *Nature* family, *JCI*, *PLOS Biol*, *eLife*, *Sci Adv*) — **note: *EMBO Press* drops to ~1.7% due to pre-pub curation** | Very high ROI; run Python OOXML scanner locally/on server first; LLM inspects only top mathematical anomalies |
| **P1** | **Primer / shRNA / sgRNA BLAST + ESM `.docx/.xlsx` Harvester** | **6.5%–9.7%** per seq-paper (vs **~1.6%** US/EU) | Any era (2010–2026) wet-lab biomedical OA papers; **~67–79% of L1 units hide inside ESM `.docx/.xlsx` tables**, NOT main-text XML! | High ROI on multi-core CPU (`blastn` local RefSeq DB); 100% deterministic verification |
| **P2** | **Image Forensics (2-Stage CV / GPU + Full-DPI PDF Gate)** | **2%–5%** (Pre-Proofig 2013–2020) / **<1%** (Post-Proofig 2022–2026) | **Prioritize Pre-Proofig 2013–2020** & **Half-Patched Erratum/Corrigendum papers** (where an earlier erratum fixed Panel A while missing Panel B!) | Heavy compute (server CPU or local GPU); mandatory 300-DPI/4K diffmap gate to avoid 80%+ automated CV FPs |
| **P3** | **ICLAC v14 Misidentified Cell Lines (Harmonize as `L2`)** | **2%–15%** (cancer/GI/hepatoma) | Full-text OA XMLs; high-value signal when paired with false `"no ICLAC lines / ATCC / STR verified"` declarations | Ultra-cheap regex/NLP over JATS XML; strictly harmonize as `L2` (never inflate `L1` fabrication counts) |
| **P4** | **Biomedical `statcheck` & Raw-Table Recomputation** | **0.5%–2%** (`L2`, rare `L1`) | Full-text XMLs + raw Excel ANOVA/t-test recomputation | Ultra-cheap auxiliary check; always check Bonferroni/FDR adjustment before flagging |
| **P5** | **Live Omics Repository Availability** | **0%** (GEO) / **8–10%** (SRA/PRIDE) / **~60%** (MetaboLights) | `>=12m` post-pub OA papers; **report separately from hard data fabrication** (MetaboLights 401 is largely EBI platform curation backlog) | Cheap API probe; verify secondary mirrors (Figshare/Zenodo/OMIX) & iProX ProXI |

---

## 3. End-to-End 6-Step Audit Procedure

### Step 1 — Define Cohort Architecture & Zero-Overlap Assertions
- Separate **Hypothesis-Generating / Snowball Escalations** (`Ring-1` full-career PI audit, `Ring-2` same-department collaborators) from **Unbiased Institutional Baselines** (`Ring-3`: strict **`1 paper / distinct primary-last PI`**, `n >= 15–30`, explicitly purging adjunct/external-led papers).
- Before downloading a single file, build a **global exclusion set** of all previously audited DOIs, PMIDs, PMCIDs, plus Retraction Watch retractions (`doi_overlap == 0`, `pmid_overlap == 0` programmatically asserted in summary JSON).
- Enforce **strict author disambiguation** (require multi-character `ForeName` matching via `fore_matches()` + institutional/department/email verification; NEVER fall back to first-initial matching on common names).

### Step 2 — Mandatory Archive & Legacy Format Unpacking
- **CRITICAL**: **25%–40% of high-severity Excel L1 hits hide inside `.zip`/`.rar`/`.7z` SI bundles or legacy `.xls` files!**
- Always unpack all archive SI attachments recursively and convert legacy `.xls` (BIFF8) via `xlrd` before scanning. Reject HTML redirect stubs masquerading as `.xlsx` (verify ZIP magic header `PK\x03\x04` or OLE2 magic `\xD0\xCF\x11\xE0`).

### Step 3 — Run Deterministic Scripted Triage (Never Read Raw Tables in LLM Context!)
- **Token-Efficiency Rule**: LLMs must **NEVER** paste raw multi-thousand-row spreadsheets into chat context. Write/execute deterministic Python triage scripts on your compute server and surface only **ranked, statistically quantified candidate anomalies** (`p-value`, exact cell coordinates, raw `<f>` status, sheet names).
- For quick single-folder OOXML screening, run the bundled helper script:
  `python .agents/skills/scientific-integrity-forensics/scripts/quick_ooxml_triage.py <folder_path> --out triage.json`
- Consult the detailed modality playbooks on demand:
  - **Source Data Excel 12-Detector & 10-FP-Trap Manual**: [excel_forensics_playbook.md](./references/excel_forensics_playbook.md)
  - **CV/GPU Image, BLAST+ESM, ICLAC v14 & Omics Manual**: [multimodal_cv_blast_omics_playbook.md](./references/multimodal_cv_blast_omics_playbook.md)
  - **Multi-Agent Scaling, Ring-1/2/3 Design & Anti-Bias Governance**: [orchestration_and_bias_guardrails.md](./references/orchestration_and_bias_guardrails.md)

### Step 4 — Execute Mandatory Zero-FP Verification Gate
For every candidate ranked by Step 3:
1. **Excel**: Inspect raw XML `<f>` formulas (confirm `<f> == None` for zero-formula synthesis, or extract exact fabrication formula like `=AH81+6` / `=AVERAGE(I5,90)`), inspect `xl/comments*.xml` & `docProps/core.xml`, read the exact figure legend in PMC XML/HTML to rule out shared controls/baseline panels/dilution grids, and recompute published t-test/ANOVA p-values via `scipy.stats` to quantify whether removing cloned/fabricated cells flips significance.
2. **Live Status Check**: Query PubMed `esummary` + Crossref `updated-by` / publisher HTML banner to confirm the paper is **UNRETRACTED** and whether an existing Erratum/Corrigendum already fixed the exact panel (if already fixed -> segregate as `ground_truth_recall`, NEVER count as a new hit; if erratum fixed Panel A while missing Panel B -> tag as **`Half-Patched Erratum`**!).
3. **Images**: Extract lossless full-DPI PDF rasters, render side-by-side + Cyan/Red overlay + 4–5× Inferno diffmap + 400% CLAHE crop, and **visually inspect the composite image** with a vision-capable model AND human reviewer.

### Step 5 — Apply Standardized Severity Grading & Schema
Use strict, uniform tiers across all modalities:
- **`L1` (Hard Verified Integrity Violation)**: Irrefutable zero-formula data synthesis (decimal-tail-locked offsets, constant-ratio/1D affine, synthetic midpoints, keyboard walks `p < 1e-10`, live fabrication formulas/confession comments, ImageJ `IntDen != RawIntDen`, before/after peer-review double-upload tampering, multi-cell cross-condition/patient cloning), confirmed full-DPI image manipulation/reuse across independent groups, or BLAST-confirmed wrong-target/cross-species/NC-hijack/broken `F==R` oligonucleotides.
- **`L2` (Conservative / Mitigated / Secondary Integrity Defect)**: Packaging/sheet overwrite with intact downstream stats, minor single-panel label swap, hidden columns or undisclosed outlier omission (`AVERAGE()` skipping 1/3 replicates), `statcheck` decision error without raw-data fabrication, **ALL undisclosed ICLAC v14 Table-1 misidentified cell lines (harmonized strictly as `L2`)**, or omics lockout with public secondary mirror.
- **`L3` (Informational / Triage)**: ICLAC Table-2 lines (e.g., `U-87 MG`), benign minor typos, or clean AI-container metadata (`<dc:creator>OpenAI</dc:creator>` with 100% clean data — NEVER accuse on metadata alone!).

Standard CSV columns required for automated Union-Find cross-DOI/PMCID/PMID deduplication:
`tier,modality,pmid,pmcid,doi,year,journal,pi_name,institution,author_role,summary_zh_or_en`

### Step 6 — Hardware, Bandwidth, Model Cost & LLM Quota Discipline
- **Model Cost Split (HARD RULE)**: Keep the Coordinator on **Neon High**, and pin **ALL worker subagents strictly to `Gemini Helium (Medium)`** (`Model: "Gemini Helium (Medium)"`) to maximize throughput per quota unit — NEVER assign Neon to worker subagents.
- **High-Precision Closed-Form & Vector Additions (v2, Benchmark-Derived)**: Prioritize `65%–81%` precision closed-form clinical/ML/epidemiology XML checks (`youden_mismatch`, `arm_sum_mismatch`, `fraction_pct_mismatch`, `effect_outside_ci`, `regression_exp_beta`, `f1_exceeds_harmonic_bound`, `accuracy_outside_sens_spec`, `tp_fp_tn_fn_rate_mismatch`, `pooled_outside_subgroups`, `seeded_stream_affine`, `any_position_midpoint`) and **PDF Form XObject / normalized vector polyline curve duplication (`pdf-vector`)** with 300-DPI visual confirmation — ALWAYS recording **100% exact clean denominators** alongside hits (never denominator-free prevalence claims).
- **Compute Split**: Keep local workstation CPU light (`OMP_NUM_THREADS=1..2`); dedicate heavy Excel/BLAST/CV batches to remote multi-core servers (with explicit `--threads 6..12` caps when sharing servers) or a single dedicated local GPU owner (`<= 5.5 GiB` VRAM).
- **Low-Bandwidth Transfer**: Keep raw `.xlsx`, `.pdf`, `.zip`, and full-res figures on compute servers; sync ONLY lightweight reports, verified CSVs, and compact JPEG evidence plates (`<= 2 MB` per cluster) into a **single canonical local directory** (never duplicate mirror folders).
- **Quota-Resilient Wave Pacing**: Maintain steady parallel Helium Medium waves (`10–24` agents, max `32`, replenishing before active count drops below `10`) with disk-persisted intermediate checkpoints (`manifest.json`, `audit_raw.json`, `summary.json`) so interrupted waves resume with zero wasted downloads or tokens.

---

## 4. Verification Checklist Before Closing Any Audit Wave

- [ ] `doi_overlap == 0` and `pmid_overlap == 0` asserted against all prior audited directories and Retraction Watch.
- [ ] All `.zip`/`.rar`/`.7z` archives unpacked, legacy `.xls` converted, and `xl/comments*.xml` + `docProps/core.xml` scanned across 100% of workbooks.
- [ ] Every `L1` / `L2` finding verified against raw artifact + caption + live PubMed/Crossref errata/retraction status (`0%` FP).
- [ ] Exact CLEAN denominator reported per hub/institution; middle-author vs corresponding-author roles explicitly separated.
- [ ] External/international controls quarantined in non-`verified*.csv` files with zero leakage into target counters.
- [ ] Union-Find deduplication rebuilt across DOI/PMCID/PMID so cross-stream overlaps are never double-counted.

---

## 5. Adversarial-Review Hardened Guardrails (6 Permanent Anti-Error Rules, Added 2026-12-21)

Learned directly from independent third-party adversarial review (`BH_review`) of our 21-paper Bo Huang verification bundle — **NEVER violate these 6 rules**:

1. **API-Only Bibliographic Lock (Zero Memory Typing)**: NEVER type a PMID, DOI, author position, or figure panel letter (`Fig. 1e` vs `Fig. 1f`) from memory or prose summaries. Resolve `(DOI ↔ PMID ↔ Title ↔ Authors)` programmatically via live PubMed/Crossref API and assert title match BEFORE saving or packaging any metadata XML.
2. **Workbook-Level vs Target-Range Formula Separation**: ALWAYS report BOTH `workbook_total_formulas` AND `target_range_formulas` separately. NEVER label a paper `<f>=0` at workbook level when formulas exist in other sheets (e.g., Paper 14 `MOESM3` had `2,322` workbook formulas while `Fig. 1n` was hardcoded).
3. **Zero Cell-Coordinate-to-Entity Hallucination**: NEVER convert an Excel cell address (e.g., `P14`, `P18`) into a biological entity (`Patient 14`, `Patient 18`). Always extract and print the verbatim row/column header labels directly from the sheet alongside cell coordinates.
4. **Benign FP Trap #11 — Isotopologue / Multi-Fraction Shared Base-Peak Denominator**: In stable-isotope tracing (`m+0..m+k`), reusing the same raw total/base peak areas to compute distinct isotopologue fractions (`m+2` and `m+3`) is legitimate math — ALWAYS recompute the fractional ratios before calling a peak-area clone!
5. **Precision-Aware Midpoint & Rounding Null**: On 2-decimal-place rounded data, explicitly check exact `0.0` vs rounding tolerance (`0.005`) and test whether a column could be a reordered summary (`Mean ± SD`) before quoting extreme random-collision p-values (`10⁻³⁵`). Also verify the sum of per-sheet counts matches any reported workbook total.
6. **Calibrated Forensic Language & Investigation Tiers**: Without lab notebooks, raw instrument files, and author replies, forensic audits establish **reproducible quantitative anomalies and investigation priority tiers** (`🔴 Priority Investigation` / `🟠 Qualified — Alternative Explanations Possible` / `⚪ Sequence Target Pending External Full-DB Verification` / `🔵 Existing Journal Notice`) — NEVER claim `"100% confirmed intentional fraud"` or `"absolute 0.0% FP"` across an unchallenged multi-paper dossier without independent adversarial verification.
7. **Partial-Group Fixed-Delta Sensitivity (`>= 70%` / `6/8` or `5/6`, Not `100%`)**: Never require 100% of replicates/animals in a group to share a constant integer delta — real partial editing often leaves 1–2 rows untouched (e.g., *Nat Immunol* 2024 `10.1038/s41590-023-01738-0` `CD8+ T + LC` Day 9→11 where `7/8` mice jumped by exact `+60.000000` mm³ while 1 mouse differed by `-1.689307`). Always check consecutive timepoints and cross-group pairs at a `>= 70%` fraction threshold with preserved `>= 4` decimal-place mantissas.
8. **Source-Data Statistical Re-Verification (`SourceData-Statcheck`)**: For Priority Excel anomalies where the published paper/figure is available, recompute the exact statistical test declared in the figure legend (e.g., two-sided unpaired Student's *t*-test / one-way ANOVA) directly on the published Source Data scale and compare against published significance stars (`*`, `**`, `***`, `ns`) and exact *P*-values (e.g., *JCI* 2023 `10.1172/jci170753`, where `7/14` declared *t*-test comparisons disagreed with published significance markers).
