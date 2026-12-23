# Multi-Agent Orchestration, Cohort Architecture & Anti-Bias Governance

This reference distills the systems-engineering and epidemiological lessons from orchestrating **171 audit iterations and 32 concurrent agents** across local Windows GPU + dual Linux compute servers (`R1`, `R2`).

---

## 1. Cohort Design: Never Confuse Snowball Escalations with Unbiased Baselines

Always tag every sub-cohort explicitly with one of four designs and NEVER pool snowball yields into institutional prevalence estimates:

1. **`Ring-1` (PI Full-Career Escalation)**: Triggered after a verified `L1` seed. Audits ALL other non-overlapping open-Excel / OA papers of that PI. Must explicitly **exclude the trigger seed** from the Ring-1 recurrence rate (`non-seed L1 / non-seed N`) while transparently reporting combined career rate separately.
2. **`Ring-2` (Collaborator / Department Independence Test)**: Audits non-overlapping papers of co-authors or department colleagues **strictly excluding the trigger PI**. Designed to distinguish isolated single-lab problems from lab-to-lab/departmental clusters (and fairly exonerate innocent collaborators!).
3. **`Ring-3` (Unbiased Institutional Baseline)**: Strict **`1 paper / distinct primary-last senior PI`** (`n >= 15–30`, recent uniform time window e.g. 2022–2026).
   - **Purity Audit**: Inspect every last-author affiliation string (`aff[0]` primary appointment) and actively purge external adjunct PIs (e.g., cross-city university PIs holding honorary hospital/provincial titles).
   - **Paired Campus-vs-Hospital & Intra-Institution Designs**: Whenever auditing a university with affiliated hospitals, sample **Main Life-Sciences Campus** and **Affiliated Hospitals** as separate `Ring-3` arms to avoid confounding.
4. **External Control Benchmarks (Strictly Quarantined)**:
   - Match publication years, publisher/journal tier (e.g., 2025–2026 Nature Portfolio open-Excel), and pure home-country senior authorship (`0` target-country co-corresponding authors).
   - **Quarantine Naming Rule**: NEVER write external control hits into any file matching `verified*.csv`! Write exclusively to `intl_control_hits_*.csv` or `<region>_benchmark_hits.csv`, and assert `0` cross-contamination in the master ledger aggregator.

---

## 2. Author Disambiguation & Zero-Overlap Invariants

### Zero-Leak Name Disambiguation
Chinese and East Asian Romanized names (e.g., `Yong Xu`, `Jian Zhang`, `Wei Wang`, `Li Zhang`, `Bo Liu`) suffer 50%–95% homonym noise on PubMed/EuropePMC.
- **Hard Rule (`fore_matches()`)**: Never fall back to first-initial matching whenever PubMed records a multi-character `ForeName`.
- **Tri-Anchor Lock**: Require agreement on at least 2 of 3 independent anchors: (1) exact institutional + department string, (2) verified correspondence email domain/address in JATS XML, (3) known co-author / grant-ID network.
- **Transparent Disambiguation**: When a homonym paper turns out to contain genuine fraud (e.g., `PMC13266783` NMU Jiangning Hospital `Yong Xu` ≠ NSFC Jieqing `81725001`), document the finding transparently under the **true author/hospital** and explicitly clear the target PI.

### Programmatic Global Zero-Overlap Gate
- Before downloading, scan ALL prior cluster directories (`reports/`, R2 archive) to compile `excluded_dois`, `excluded_pmids`, `excluded_pmcids`, plus Retraction Watch SQLite.
- Write programmatic assertions into every cluster's `summary.json`:
  `{"doi_overlap": 0, "pmid_overlap": 0, "pmcid_overlap": 0, "rw_retracted_overlap": 0}`
- At project aggregation time, always run **Union-Find connected-component deduplication across `(DOI, PMCID, PMID)`** so any paper caught independently by Excel, BLAST, Image, or Omics streams is counted **EXACTLY ONCE** in unique-paper totals and cleanly tagged as a **`Cross-Modal Multi-Hit`**!

---

## 3. Fair Attribution & Scientific Integrity Standards

1. **Stratify Dual-Appointed & International-Migration Careers**: For PIs who moved between institutions (e.g., US -> China, CAS -> provincial university, mentor -> mentee), stratify hits strictly by **institution/era of execution** (and inspect `docProps/core.xml` `creator`/`lastModifiedBy` to trace who built the workbook).
2. **Role Separation**: Every row in `verified_new_hits.csv` must distinguish `author_role ∈ {sole_or_last_corr, co_corr, first_author, middle_coauthor}`. Never attribute a middle-author collaboration hit to an exonerated PI's own lab.
3. **Zero-Bias Hypothesis Falsification**: When a controlled test contradicts an earlier pattern (e.g., C109 falsifying naive MetaboLights HTTP-401 fraud causation; Harvard `Wenyi Wei` pure-US `33.3%` showing no China-axis specificity; `OpenAI/Codex` metadata appearing in 100% clean papers), highlight the falsification prominently — it multiplies the scientific credibility of every positive finding.

---

## 4. Compute, Bandwidth & LLM Quota Optimization Blueprint

To maximize discoveries per unit of LLM quota and prevent 429 exhaustion or hardware overload:

1. **Push 99% of Work Out of LLM Context Into Deterministic Scripts**:
   - One Python script on a Linux server can parse 500 workbooks (`5M+` cells) in `< 15 seconds` for **0 LLM tokens**.
   - Reserve LLM reasoning strictly for: (a) cohort design, (b) writing/debugging targeted Python audit scripts, (c) verifying the final ~10–25 shortlisted anomalies against figure captions/XML, and (d) writing concise quantitative syntheses.
2. **Quota-Optimal Concurrency**:
   - **Sweet Spot**: `6–12` concurrent well-scoped subagents (each owning an entire 3-arm cluster end-to-end) delivers high throughput while staying well inside per-window API quota limits.
   - Only burst to `24–32` agents when explicitly requested AND when every agent writes **disk-persisted step checkpoints** (`01_manifest.json` -> `02_downloaded/` -> `03_triage.json` -> `04_verified.json` -> `05_deliverables/`) so a 429 pause loses **zero** compute and resumes in 1 turn.
3. **Hardware & Low-Bandwidth Guardrails**:
   - **Local Machine**: Strictly `OMP_NUM_THREADS=1` or `2`; never run multi-core CPU sweeps locally; assign local GPU exclusively to 1 GPU image agent (`<= 5.5 GiB` VRAM).
   - **Remote Servers**: Cap shared multi-core tools explicitly (`--threads 10..12` on 48-core server when 2–3 agents share it).
   - **Zero-Mirror Compact Sync**: Keep all raw `.xlsx`/`.pdf`/`.zip`/`.jpg` caches on remote disks; transfer ONLY `< 2 MB` summary JSON/CSV/MD/HTML + compact JPEG evidence plates (`< 400 KB`/plate) to ONE canonical local directory per cluster.
4. **CSV & Cross-Platform Hygiene**:
   - On Windows PowerShell 5.1, avoid nested quotes/backslashes or unquoted `|` inside `python -c`; write standalone `.py` scripts instead.
   - Never embed unquoted raw commas inside ledger CSV text fields (use `;` or `/`, or write via Python `csv.writer` with automated column-count verification).
