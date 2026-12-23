# RT-10 Independent Hostile Red Team Report: *Nature* Flagship Sub-Journals (N = 162)

**Verdict on v3 / ADV-9 / ADV-17 Claim ("0% analytical FP across 163 *Nature* flagship sub-journals"):** **PARTIALLY FALSIFIED / MISLEADING FRAMING.**
While genuine **analytical zero-formula cloning** is pervasive in *Nature* flagship sub-journals (we found **0 retractions** and **0 pure math-FP closures** among the verified workbook anomalies), bundling all **163** papers as clean, unaddressed Mainland China L1 hits at "0% FP" **obscures four concrete defects**:

1. **8 `NON_MAINLAND_LEAK` papers (4.9%)** — 2 with **zero** Mainland China authors at all, and 6 with **no** Mainland China corresponding author.
2. **3 `ALREADY_CORRECTED_OR_EOC` papers (1.9%)** — already addressed by published Author Corrections revising flagged Source Data.
3. **28 `QUALIFIED_L1_ALT_POSSIBLE` papers (17.3%)** — 11 inherited `QUALIFIED` (minus 1 leak), 1 internal comment leak (`s41556-026-01907-x`), 11 papers returning **0** anomalies on both ADV-17 and RT-10 column-aligned OOXML scans, and 5 `API_LOCKED_UNFLAGGED` papers not auto-reproduced in column-aligned scans.
4. **Severe v3 journal-matching bug (`162` vs `163` vs `194`)**: `build_grand_trends_report_v3.py` line 109 used `r["journal"].startswith("Nature ") and r["journal"] != "Nature Communications"`, which matched `Nature protocols` (+1 = 163) **but silently dropped 31 abbreviated `Nat ...` flagship rows** in `live_unique_l1_papers_master.csv` (true total = **194**, a **16.0% undercount**, missing 2 additional `ALREADY_CORRECTED_OR_EOC` and 3 `QUALIFIED` rows!).

---

## 1. RT-10 Verdict Distribution (N = 162)

| Standardized Verdict | Count | Share (%) | 95% Wilson CI |
| :--- | :---: | :---: | :---: |
| `CONFIRMED_PRIORITY_L1` | **123** | **75.9%** | [68.8, 81.9] |
| `QUALIFIED_L1_ALT_POSSIBLE` | **28** | **17.3%** | [12.2, 23.8] |
| `ALREADY_CORRECTED_OR_EOC` | **3** | **1.9%** | [0.6, 5.3] |
| `NON_MAINLAND_LEAK` | **8** | **4.9%** | [2.5, 9.4] |
| `ALREADY_RETRACTED` | **0** | **0.0%** | [0.0, 2.3] |
| `RETRACT_CLAIM_FP` | **0** | **0.0%** | [0.0, 2.3] |
| **Total** | **162** | **100.0%** | — |

- **Strictly excluded from "clean unaddressed Mainland China L1":** **`11/162` (`6.8%`)** (`8` Non-Mainland leaks + `3` already corrected).
- **Zero-retraction verified live** across **156/156** PubMed PMIDs (`0` missing after slow retry).

---

## 2. Critical Finding A: 8 FP-10 `NON_MAINLAND_LEAK` Papers

| DOI | PMID | Journal (Year) | Last / Corresponding Author & Affiliation | Leak Type |
| :--- | :---: | :--- | :--- | :--- |
| `10.1038/s41590-020-0730-5` | `32690950` | *Nat Immunol* (2020) | Søren R Paludan (Aarhus Univ, **Denmark**) | **ZERO China authors** |
| `10.1038/s42255-020-00289-0` | `33020662` | *Nat Metab* (2020) | Zu-Hang Sheng (NINDS/NIH, **USA**) | **ZERO China authors** |
| `10.1038/s43018-025-01093-z` | `41507538` | *Nat Cancer* (2026) | Markus Müschen (Yale Univ, **USA**) | Sole non-Mainland corr |
| `10.1038/s43018-026-01174-7` | `42156983` | *Nat Cancer* (2026) | Bin Zhang (Northwestern Univ, **USA**) | Sole non-Mainland corr |
| `10.1038/s41593-025-02117-8` | `41286452` | *Nat Neurosci* (2026) | Peng Jiang (Rutgers Univ, **USA**) | Sole non-Mainland corr |
| `10.1038/s42255-021-00357-z` | `33758417` | *Nat Metab* (2021) | Li Zhang (NIAAA/NIH, **USA**) | Sole non-Mainland corr |
| `10.1038/s41556-020-0485-0` | `32203417` | *Nat Cell Biol* (2020) | Kunxin Luo (UC Berkeley, **USA**) | Sole non-Mainland corr |
| `10.1038/s41556-020-0562-4` | `32839551` | *Nat Cell Biol* (2020) | Wenyi Wei / Sicinski / Miki (Harvard/DFCI/**Tokyo**) | No China corr author |

*Fair attribution note:* 5 additional papers have a non-Mainland last author **but DO have a Mainland China co-corresponding author** (`s41590-024-02042-1`, `s41556-024-01496-7`, `s41556-023-01170-4`, `s41556-022-00872-5`, `s42255-021-00421-8`) and are therefore retained.

---

## 3. Critical Finding B: Live PubMed `ErratumIn` Gap (31 Notices vs 10 Flagged)

- Live PubMed XML (156/156 PMIDs) detected **31 `ErratumIn` notices across 29 unique papers** (2 papers have 2 ErratumIn notices each: `s41589-023-01528-7`, `s43587-022-00285-x`).
- Yet `nature_flagships.json` (`journal_notice_status`) flagged only **`7 CORRECTION + 3 ALREADY_CORRECTED_OR_EOC = 10` papers** — leaving **`19` papers with published ErratumIn notices stamped `CLEAN`** in the manifest! (Most were verified unrelated/half-patched in ADV-9/ADV-17 text reports, but the master CSV status column is out of sync.)
- Good news: The 2 ADV-17 purged Author Correction notice rows (`10.1038/s43587-025-00994-z` and `10.1038/s41590-023-01734-4`) and `ADV9-02` (`10.1038/s41587-026-03054-y`, already corrected) are confirmed **absent** from the 162 manifest.

---

## 4. Critical Finding C: ADV-17 Automation & Boilerplate Rubber-Stamping

Inspecting `adv17_verdicts.csv` (110 rows) directly exposed a serious QA weakness:
- **90 / 110 rows (81.8%)** carry the identical boilerplate string: `"No benign trap explains pattern; target range 0-formula hardcoded"`.
- **24 / 110 rows (21.8%)** had `r2_auto_anoms == 0` in ADV-17's own R2 verifier — yet **21 of those 24** were still stamped `PRIORITY_INVESTIGATION`.
- Our independent raw OOXML sweep on R2 checked **38/39** high-risk papers (`11 API_LOCKED_UNFLAGGED`, `11/12 QUALIFIED`, `16/16 ADV17_ZERO_AUTO_REPRO`):
  - **6/11** `API_LOCKED_UNFLAGGED` papers independently auto-reproduced on raw OOXML (`s41557-024-01476-2`: 15 hits, `s44160-024-00731-1`: 12, `s41557-026-02233-3`: 7, `s41556-022-00857-4`: 6, `s41589-026-02161-w`: 3, `s41551-026-01795-4`: 3).
  - **3/16** `ADV17_ZERO_AUTO_REPRO` papers independently auto-reproduced (`s41565-026-02355-2`: 6 hits, `s41589-024-01690-6`: 3, `s43587-025-00927-w`: 1), and **1/16** (`s41551-025-01522-5`) was cell-level XML verified (`41551_2025_1522_MOESM3_ESM.xlsx::Fig. 3f`, `<f>=0`, `F5:F7 == G5:G7` bit-for-bit: `33.68729006, 60.77581536, 72.9114747`).
  - **12/16** (minus 1 leak `s42255-021-00357-z` = **`11`**) returned 0 on **both** column-aligned scanners and are downgraded to `QUALIFIED_L1_ALT_POSSIBLE` pending manual row/cross-sheet verification.
  - On `10.1038/s41557-026-02283-7` (`QUALIFIED`), raw OOXML confirmed **7,176 live formulas** (`7,116` in `MOESM2_ESM.xlsx`, `0` in `MOESM3_ESM.xlsx`).
  - On `10.1038/s41556-020-0562-4` (also a `NON_MAINLAND_LEAK`), our own FP-1 check flagged `target_formulas=7..9` inside `Fig. 7b/7c` (live Excel normalization formulas).

---

## 5. Critical Finding D: `162` vs `163` vs `194` Journal-Matching Bug in v3

In `d:\coding\论文审查\src\collectoruild_grand_trends_report_v3.py` line 109:
```python
nature_flagships = sum(1 for r in l1_rows if r["journal"].startswith("Nature ") and r["journal"] != "Nature Communications")
```
- `162` (`nature_flagships.json`) + `1` (`Nature protocols`, `10.1038/s41596-026-01433-y`) = **`163`** (explaining v3's headline number).
- **HOWEVER**, `live_unique_l1_papers_master.csv` contains **31 additional abbreviated `Nat ...` flagship sub-journal rows** (`Nat Immunol: 5`, `Nat Methods: 5`, `Nat Cancer: 3`, `Nat Cell Biol: 3`, `Nat Metab: 3`, `Nat Biotechnol: 2`, `Nat Neurosci: 2`, `Nat Med: 1`, `Nat Microbiol: 1`, `Nat Plants: 1`, `Nat Aging: 1`, `Nat Genet: 1`, `Nat Struct Mol Biol: 1`, `Nat Biomed Eng: 1`, `Nat Chem Biol: 1`).
- **True *Nature* flagship sub-journal total = `194`** — v3 silently undercounted by **31 papers (16.0%)** due to unnormalized journal names (also casing mismatch `Nature Biomedical Engineering: 4` vs `Nature biomedical engineering: 2`).

---

## 6. Recommended Immediate Corrections
1. **Quarantine the 8 `NON_MAINLAND_LEAK` papers** out of the Mainland China *Nature* flagship L1 count (especially `s41590-020-0730-5` and `s42255-020-00289-0` with zero China authors).
2. **Quarantine the 3 `ALREADY_CORRECTED_OR_EOC` papers** out of "unaddressed unretracted L1" counts, and sync the `19` missing `ErratumIn` notices back into `live_unique_l1_papers_master.csv`.
3. **Normalize journal names** (e.g., `Nat Metab` → `Nature Metabolism`, `Nature biomedical engineering` → `Nature Biomedical Engineering`) before computing v4 KPIs (`194` vs `163`).
4. **Stop bundling `QUALIFIED_L1_ALT_POSSIBLE` (28) and `API_LOCKED_UNFLAGGED` zero-auto-repro papers** into "0% FP confirmed fabrication".
