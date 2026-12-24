# Modality 1 Audit Report — Rank 114: Kang Ning (`宁康`, HUST)

## 1. Identity & Strict Homonym Disambiguation
- **Target**: Kang Ning (`宁康`), College of Life Science and Technology, Huazhong University of Science and Technology (HUST) — formerly QIBEBT CAS (Qingdao), University of Michigan, and National University of Singapore (NUS).
- **Identifiers**: ORCID `0000-0003-3325-5387`, OpenAlex `A5076346443` (`works_count=317` on profile; OpenAlex works endpoint returned HTTP 429 during bulk pull).
- **Disambiguation Result**:
  - Raw EuropePMC ORCID + PubMed E-utilities + Crossref pull: **204 unique works** (167 PMIDs parsed via PubMed XML).
  - **172 verified Kang Ning (HUST / QIBEBT / UMich / NUS)** works (`126` affiliation-verified, `44` empty-aff domain-verified microbiome/bioinformatics, `2` seed-verified).
  - **32 excluded homonyms / unverified** (`22` affiliation homonyms, `1` title homonym, `9` unverified empty-aff).
  - Major excluded homonym clusters detected on the same ORCID/EuropePMC query:
    - University of Kansas Medical Center (Dept. of Microbiology, Molecular Genetics & Immunology — human bocavirus 1, AAV, SARS-CoV-2).
    - China Agricultural University (Dept. of Vegetable Sciences — cucumber/plant biology).
    - Minor clusters: China Jiliang University, Liaoning Disease Prevention, Shandong First Medical University, ECUST.

## 2. Official Notices Audit (`n = 172` Verified Works)
- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Corrections / Errata**: **0**
- *(Note: 4 raw notice entries returned by EuropePMC/Crossref under the unfiltered ORCID query belonged strictly to excluded KUMC/CAU homonyms and were quarantined out of `official_notices.csv`.)*

## 3. Seed DOI Verification
1. **`10.1186/s12915-021-01070-9`** (PMID `34225711`, PMCID `PMC8259030`, 2021 *BMC Biol*, author pos `17/17` last):
   - **RECONFIRMED LIVE via AWS S3 `pmc-oa-opendata` — `PRIORITY_INVESTIGATION`**.
   - Workbook: `12915_2021_1070_MOESM1_ESM.xlsx` (`workbook_total_formulas = 24`, `target_range_formulas = 20`).
   - Sheet `Table S2`: 20 live OOXML back-calculation formulas (`D47:D51` `=B53*3-B47-C47`, `G47:G51` `=E53*3-E47-F47`, `V47:V51` `=T53*3-T47-U47`, `Y47:Y51` `=W53*3-W47-X47`, rows 47–51) solving replicate #3 directly from hardcoded target mean cells (`B53:B57`, `E53:E57`, `T53:T57`, `W53:W57`).
   - Official notices: **0** (unretracted).
2. **`10.1038/s41564-026-02351-1`** (PMID `42067625`, 2026 *Nat Microbiol*, author pos `15/15` last):
   - Confirmed in `live_unique_l1_papers_master.csv` (`PRIORITY_INVESTIGATION`, `ADV-9`, `exact_block_copy`, `cluster_C37_hust_tongji_crf`).
   - No PMCID on PubMed and Nature Varnish CDN returned HTTP 503 from R2; live re-fetch unavailable.
   - Official notices: **0** (unretracted).

## 4. Legal OA Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)
- Springer/Nature CDN edges returned HTTP 502/503 from R2; all OA scanning used legal AWS S3 `pmc-oa-opendata` (`prefix=PMCxxxxxxx`).
- **Probed**: `116` verified Kang Ning papers with PMCID (plus both seeds).
- **Scanned**: **`33` papers (`111` unique workbooks)** — `1` seed + `32` net-new papers.
- **Automated alerts**: `12` papers flagged -> **all `11` net-new alerts dismissed as benign after raw-header verification**:
  - `10.1038/s41467-026-77510-3` (`PMC13714309`): integer `n_1`/`n_2` vs float `t_statistic`/`p_value`.
  - `10.1038/s42003-023-04753-x` (`PMC10085995`): 3 coincidental 2-decimal rounded triplets in Soil/Gut score matrix.
  - `10.1128/msystems.00259-23` (`PMC10470055`): `p.adj` vs `p.format`, BH-FDR ceiling, `Mean=SEM=x/n` single-observation identity, LDA Dirichlet floor, tiny `~1e-5` relative abundances.
  - `10.1016/j.isci.2023.108715` (`PMC10788220`): algebraic identity Micro Precision = Micro Recall = Micro F1 = Accuracy.
  - `10.1128/spectrum.02349-22` (`PMC9769594`): cross-stratified identical subgroups (`Han∩HTN`, etc.) + BH-FDR ceiling.
  - `10.1186/s13059-019-1823-z` (`PMC6825341`): `UniRef100 == TaraProtein+UniRef100` where `Nf fraction = 0`.
  - `10.1016/j.gpb.2020.06.011` (`PMC8377022`): Kruskal-Wallis `p == q` at `p > 0.71`.
  - `10.1186/s13068-018-1201-1` (`PMC6048853`): integer gene counts vs float percentages.
  - `10.1038/srep05454` (`PMC5154493`): 4dp TF count ratios + PFM Dirichlet pseudocount `0.032608696`.
  - `10.1186/s13073-022-01047-5` (`PMC9040266`): hierarchical taxonomy single-representative clades.
  - `10.1016/j.gpb.2018.04.008` (`PMC6520916`): integer read counts vs Shannon/Chao1 + tiny `~1e-5` OTU abundances.
- **Clean Denominators**:
  - **Net-new S3-audited OA Excel papers**: **`32/32 = 100.0% CLEAN`** (`0` net-new confirmed anomalies).
  - **Total S3-audited OA Excel papers (incl. seed)**: **`32/33 = 97.0% CLEAN`** (`1/33` seed recall: `10.1186/s12915-021-01070-9`).

## 5. Hygiene & Deliverables
- Bulky temporary Excel folders on R2 deleted.
- Synced deliverables in `reports/ranked_author_full_audits/kang_ning/excel_career/`:
  - `summary.json`
  - `career_ledger.csv` (172 disambiguated HUST-verified works)
  - `official_notices.csv` (0 clean notices)
  - `excel_verdicts.json` (2 seeds + 11 dismissed benign alerts)
  - `report.md`
- Language note: This report documents reproducible quantitative anomalies and investigation priority tiers based strictly on publicly accessible open-access artifacts.
