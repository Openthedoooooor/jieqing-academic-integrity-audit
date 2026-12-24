# Rank 83 — Rong-Rong He (何蓉蓉, Jinan University) Modality 1 Audit Report

**Scope**: Full-career disambiguation (ORCID + EuropePMC + PubMed E-utilities + Crossref), Official Notices audit, and Legal OA Source Data Excel raw OOXML forensics.
**ORCID**: `0000-0001-5505-5672` | **OpenAlex**: `A5040189982` (HTTP 200 verified, 442 raw works)
**Affiliation Timeline (ORCID)**: Jinan University College of Pharmacy (`2009–2011`, `2015–present`), Sun Yat-sen University (`2011–2012`), University of Pittsburgh Free Radical & Antioxidant Research Center (`2013–2014`, `2016`), City University of Macau (`present`).

---

## 1. Career Disambiguation Summary

| Metric | Count |
|---|---:|
| Raw ORCID works | 174 |
| Raw EuropePMC records | 341 |
| Raw PubMed broad hits (XML fetched for 333 unique PMIDs) | 205 |
| Unified deduplicated candidates (after DOI prefix normalization) | 367 |
| **Purged homonyms / misattributions** | **114** |
| — `homonym_or_unrelated` | 96 |
| — `orcid_misattribution_Rui-Rui_He` (SYSU, incl. `10.1038/s41467-020-19922-3`) | 16 |
| — `orcid_misattribution_Ru-Ru_He` | 2 |
| **Kept Career Total (deduplicated)** | **253** |
| — Primary published works | 247 |
| — Preprint records | 1 |
| — Official notice records | 5 |

### Role Breakdown (Kept Career Total / Primary Works)
- `corresponding_last`: 88 (86 primary)
- `co_corresponding`: 30 (28 primary)
- `first`: 9 (9 primary)
- `middle`: 98 (98 primary)
- `unknown` (missing PubMed author list / non-indexed Chinese or ORCID-only records): 28 (26 primary)

### Seed Retention
- `10.1038/s41467-020-15324-7` (2020 *Nature Communications*, `corresponding_last` 18/18): **Retained**
- `10.1038/s41467-023-40794-w` (2023 *Nature Communications*, `co_corresponding` 6/7): **Retained**
- `10.1038/s41401-023-01095-6` (2023 *Acta Pharmacologica Sinica*, `co_corresponding` 13/14, master ledger `QUALIFIED_ALTERNATIVE_POSSIBLE` Primer/shRNA BLAST): **Retained**

---

## 2. Official Notices Audit (Full Clean Career)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrections / Corrigenda / Errata**: **5 unique primary papers (6 published notice records)**

| Primary DOI | Year | Journal | Role | Notice DOI / Source |
|---|---:|---|---|---|
| `10.1172/jci165228` | 2023 | *J Clin Invest* | `corresponding_last` (22/22) | `10.1172/jci173110` (2023 Erratum) |
| `10.1016/j.phymed.2024.155475` | 2024 | *Phytomedicine* | `corresponding_last` (16/16) | `10.1016/j.phymed.2024.156207` (2025 Corrigendum) |
| `10.1016/j.jep.2020.112824` | 2020 | *J Ethnopharmacol* | `co_corresponding` (11/12) | `10.1016/j.jep.2026.122456` & `10.1016/j.jep.2026.122501` (2 Corrigenda) |
| `10.1080/15548627.2015.1100356` | 2016 | *Autophagy* | `middle` (807/2467, guidelines) | `10.1080/15548627.2016.1147886` (2016 Erratum) |
| `10.1371/journal.pone.0034278` | 2012 | *PLoS One* | `middle` (5/8) | Erratum (Crossref `updated-by` / PubMed `ErratumIn`) |

> **Purged ORCID Misattribution**: `10.1038/s41467-020-19922-3` (*Nature Communications*, 2020, erratum-linked) lists **Rui-Rui He** (9/13, School of Life Science, Sun Yat-sen University) — NOT Rong-Rong He. Properly excluded from all counts.

---

## 3. OA Source Data Excel OOXML Forensics (`N = 5` DOIs, `39` Workbooks)

Harvest coverage: `20` Nature `10.1038/*` DOIs, `2` *JCI* `10.1172/*` DOIs, and `76` additional PMC OA articles scanned. (`2` PMC `.zip` links from `10.1002/advs.76875` and `10.1126/sciadv.adt8800` were 1,817-byte HTML redirect stubs and were excluded as non-archives.)

| DOI | Year | Journal | Role | Workbooks | Workbook `<f>` | Comments | Verdict |
|---|---:|---|---|---:|---:|---:|---|
| `10.1038/s41467-020-15324-7` | 2020 | *Nat Commun* | `corresponding_last` (18/18) | 1 | 19 (0 in flagged cols) | 0 | **CONFIRMED L1** (seed) |
| `10.1038/s41467-023-40794-w` | 2023 | *Nat Commun* | `co_corresponding` (6/7) | 1 (58 sheets) | 16 (0 in flagged block) | 0 | **CONFIRMED L1** (seed) |
| `10.1038/s41590-026-02584-6` | 2026 | *Nat Immunol* | `corresponding_last` (21/21) | 19 | 0 | 0 | **QUALIFIED L2** (new non-seed) |
| `10.1038/s41589-024-01612-6` | 2024 | *Nat Chem Biol* | `middle` (12/16) | 17 | 0 | 0 | **AUDITED CLEAN** |
| `10.1038/s41467-025-55929-4` | 2025 | *Nat Commun* | `co_corresponding` (20/21) | 1 (97 sheets) | 0 | 0 | **AUDITED CLEAN** |

### Role-Stratified Prevalence
- **`corresponding_last`**: `1/2` L1 (`50%`), `1/2` Qualified L2 (`50%`), `0/2` Clean
- **`co_corresponding`**: `1/2` L1 (`50%`), `0/2` Qualified L2, `1/2` Clean (`50%`)
- **`middle`**: `0/1` L1 (`0%`), `0/1` Qualified L2, `1/1` Clean (`100%`)

### Key Verified Findings & 0% FP Controls
1. **`10.1038/s41467-020-15324-7` (CONFIRMED L1 — seed, re-verified)**: Sheet `figure 3b`, `F14:F22` (`Ct of GAPDH`, `0` formulas) is **9/9 cell-for-cell identical** to `G5:G13` (`Ct of CkTcS`, `0` formulas): `[19.69, 19.71, 19.77, 16.69, 16.41, 16.39, 16.68, 16.73, 16.57]`. Live notice status: `CLEAN`.
2. **`10.1038/s41467-023-40794-w` (CONFIRMED L1 — seed, re-verified)**: Sheet `Fig 6b` (`Body weight`), 96-cell block `N4:Y11` (`X-ray + HNTs` & `X-ray + VE`) vs `Z4:AK11` (`X-ray + DFP` & `X-ray + CeO2`): **`32/96 (33.3%)` exact**, **`62/96 (64.6%)` within ±0.3 g**, day-demeaned **Pearson `r = 0.8193, p = 1.936e-24`**. Benign curves excluded on other sheets: `Fig 3e` (`CeO2`/`CeO2@HNTs` Shirley linear XPS background exported twice), `Fig 3f`/`S11b` (shared `CeO2` TGA reference curve), `Fig 5a`/`S9`/`S17`/`S18` (shared concentration axes). Live notice status: `CLEAN`.
3. **`10.1038/s41590-026-02584-6` (QUALIFIED L2 — new non-seed)**: In `41590_2026_2584_MOESM37_ESM.xlsx` (`Extended Fig.10a`, `Body weight`, 40 mouse columns × 8 days, 780 pairs), column `T5:T12` (`songorine-L`: `[21.6, 22.6, 23.7, 23.6, 23.7, 23.9, 24.9, 25.2]`) vs `AN5:AN12` (`SAR`: `[22.7, 22.6, 23.7, 23.6, 23.8, 23.9, 24.8, 25.6]`) is the **top pair out of 780** (`4/8` exact vs baseline `1.94%`, binomial `P = 9.298e-6`, Bonferroni `×780 = 7.252e-3`; `6/8` within `±0.1 g` vs baseline `5.13%`, binomial `P = 4.655e-7`, Bonferroni `×780 = 3.631e-4`; day-demeaned `r = 0.4828`). Because it is an **isolated single mouse column** (no multi-column block shift) with Bonferroni exact `p = 7.25e-3 > 1e-6`, strictly calibrated as **QUALIFIED L2** (not L1) pending raw animal-room weight logs. Live notice status: `CLEAN`.
4. **`10.1038/s41589-024-01612-6` (AUDITED CLEAN — FP trap ruled out)**: Single automated match (`Extended Fig.1i!A4:A12` vs `1j!A4:A12`: `[10, 100, 500, 1000, 2000, 10000, 25000, 50000, 100000]`) is a benign shared x-axis cell-count titration column.
5. **`10.1038/s41467-025-55929-4` (AUDITED CLEAN)**: 0 exact/offset/scale/high-match hits, 0 formulas, 0 comments across all 97 sheets.
