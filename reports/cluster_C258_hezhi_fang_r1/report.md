# Cluster C258 — Ring-1 Same-PI Escalation on `C252` Hit `Hezhi Fang` (`方合志`, WMU / CHCAMS)

- **Seed Paper Strictly Excluded**: `PMC12589638` (`PMID 41193425`, `10.1038/s41467-025-64734-y`, *Nature Communications* 2025, `core.creator = 'e13170'`, `271/737 = 36.8%` adjacent keyboard-walk decimals, `p = 1.61e-42`) — programmatically verified **`0` occurrence** in Ring-1 cohort.
- **Ring-1 Cohort (2018–2026)**: **`65`** non-notice OA/indexed papers (`68` merged − `1` seed − `2` published notices).
  - **Affiliation**: `42` WMU-only + `23` CHCAMS/Dual = `65`
  - **Author Role**: `12` last/corresponding + `30` corresponding/co-last + `23` middle co-author
  - **Full-Text XML Audited (ICLAC v14, body/methods only)**: `29 / 65` papers
  - **Source Data Excel Audited (hardened OOXML D1–D9 + keyboard-walk binomial)**: `8 / 65` papers (**`27 / 27`** workbooks parsed, `0` failed; all `8/8` are corresponding/last/co-last roles)
  - **Post-Hoc Prior-Cluster Overlap**: **`0 / 65`** DOIs, **`0 / 65`** PMIDs
  - **Live Status (PubMed `esummary` + Crossref API)**: **`0`** retracted, **`3`** papers with published errata/corrections (`PMID 42728345`, `36961412`, `30140060`)

## Verdict & Clean Denominators

| Hub | Years | N Papers | XML | Excel Papers (Workbooks) | Excel L1 | Excel L2 | ICLAC T1 (`L2`) | Retracted | Errata | Clean Excel | Clean Total | Post-hoc Overlap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `WMU_only` | 2018–2026 | 42 | 14 | 3 (4) | 0 | 0 | 0 | 0 | 2 | **3/3 (100.0%)** | **42/42 (100.0%)** | 0 |
| `CHCAMS_dual` | 2018–2026 | 23 | 15 | 5 (23) | 0 | 0 | 0 | 0 | 1 | **5/5 (100.0%)** | **23/23 (100.0%)** | 0 |
| **TOTAL** | **2018–2026** | **65** | **29** | **8 (27)** | **0** | **0** | **0** | **0** | **3** | **8/8 (100.0%)** | **65/65 (100.0%)** | **0** |

## Key Forensic Finding: Zero Repeat of `e13170` or Keyboard-Mashing Anomaly

1. **`core.creator = 'e13170'` fingerprint**: **`0 / 27`** Ring-1 workbooks match `e13170`.
2. **Keyboard-mashing adjacent-digit decimal test (exact 90-bucket uniform null `16/90 = 17.78%` for `adj`, `8/90 = 8.89%` for `asc`/`desc`)**: **`0`** hot sheets (`>=25% adj` or `>=16% asc/desc` at `p < 1e-4`) across all `27` parsed Excel workbooks.
3. **Important Calibration Finding**: Large-N tables triggered `p < 1e-40` under the naive `16.0%` 100-bucket null solely because omitting `.x0` trailing zeros shrinks the denominator from 100 to 90 digit pairs (`16/90 = 17.78%`). Example: `PMC13392447` (`MOESM10`, `Supplementary Fig. 1 a`, `n=65,230`) measured **`17.95%`** — indistinguishable from uniform noise (`+0.17%`), in stark contrast to seed `PMC12589638` (`36.8%` pooled, `50.4%` in `Fig. 2`, `42.1%` in `Supp Fig. 15`).
4. **Calibrated Attribution**: Under our anti-guilt-by-association rule, **`C258` finds zero repeat fabrication/keyboard-mashing evidence** in Hezhi Fang's other 2018–2026 Source Data workbooks. The `PMC12589638` anomaly appears **localized to that specific paper / creator metadata (`e13170`)** rather than a lab-wide systematic pattern.

## Adversarial FP-Gate Rejections (100% Verified Raw Artifacts)

- **`PMID 34552920` (XML ICLAC)**: `'ACC2'` matched gene isoform *acetyl-CoA carboxylase 2* (`two tissue-specific isoforms (ACC1 and ACC2)`), NOT the ICLAC cell line.
- **`PMID 42988808` / `PMC13740305` (*Nat Commun* 2026, `MOESM5 del_NC_Proteins` & `Source Data sfig2C`)**: `E2:E822 ('P_value_adjust') == G2:G822 ('P')` (`n=821`). Independent Benjamini-Hochberg recomputation from `D ('P_value')` confirmed `max|E - BH(D)| = 1.7208e-15` — legitimate FDR values duplicated in a display column.
- **`PMID 42988808` / `PMC13740305` (`MOESM9 Clinic PMD vs DC` & `sfig4B`)**: `dp3p_trailing 58.14%` (`n=43`) is caused by IEEE-754 representation of tied ML score `0.95905666178007798` ending in `98` repeated `20` times.
- **`PMID 42988808` / `PMC13740305` (`D3 RichFactor vs FoldEnrichment`)**: standard GO enrichment ratio (`background / foreground`).
- **`PMID 42218147` / `PMC13392447` (*Nat Commun* 2026, `MOESM10 Supp Fig. 1a`)**: `17.95%` adj decimals (`n=65,230`) matches true 90-bucket uniform null (`16/90 = 17.78%`).
- **`PMID 42218147` / `PMC13392447` (`MOESM10 Fig. 1b & Fig. 4 c-top panel`)**: standard bioinformatics winsorization (`[-5, +5]`) and floor imputation (`1e-10/ln(2)` and `1`).
- **`PMID 39891086` (*BMC Cancer* 2025, `Table S7`, `18.89%`) & `PMID 37488138` (*Cell Discov* 2023, `ds2`, `18.55%`)**: uniform 90-bucket trailing digit noise.

## Per-Paper Excel Coverage (`8` Papers, `27` Workbooks, All Clean)

| Year | PMID | PMCID | Role | Journal | Workbooks | Pooled 2-dp `n` | Adj % | Creator(s) |
|---:|---|---|---|---|---:|---:|---:|---|
| 2026 | 42988808 | PMC13740305 | corr/co-last | *Nature Communications* | 10 | 31,570 | 15.6% | `admin`, `lenovo`, `朱若玮`, `yuwei zhou` |
| 2026 | 42728345 | — | last/corr | *Oncogene* (has 2026 Erratum) | 5 | 127 | 18.1% | `虞炜东`, `pangbs1`, `旭浩 胡` |
| 2026 | 42218147 | PMC13392447 | corr/co-last | *Nature Communications* | 6 | 66,609 | 17.9% | `xiaoying lou`, `linka`, `魏晶晶`, `cjy` |
| 2026 | 40997931 | PMC13680086 | corr/co-last | *Cancer Res Treat* | 1 | 60 | 18.3% | `pangbs1`, `onbest` |
| 2025 | 39891086 | PMC11786447 | last/corr | *BMC Cancer* | 1 | — | — | `m2022`, `结结弦弦` |
| 2024 | 38753040 | — | corr/co-last | *J Mol Med* | 2 | — | — | `wy`, `Administrator`, `ya` |
| 2023 | 37488138 | PMC10366194 | corr/co-last | *Cell Discovery* | 1 | — | — | (empty) |
| 2020 | 32415061 | PMC7229118 | corr/co-last | *Oncogenesis* | 1 | — | — | (empty) |
