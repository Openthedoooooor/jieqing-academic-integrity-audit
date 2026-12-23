# RT-37 Red Team Audit: Pre-Subtraction Bias, False-Zero Claims & RT-17 FN Verification

**Audit Date:** 2026-12-21  
**Scope:** 13 institutional cohorts in `scientific_integrity_grand_trends_report_v3.html` & `audit-project-memory/SKILL.md` + deep OOXML/caption audit of RT-17's 2 newly flagged False Negatives (`PMID 39462094` & `PMID 42337255`).

---

## 1. Cohort-by-Cohort Pre-Subtraction & Denominator Audit

| Cohort | v3 Claim | Pre-Excluded Prior DOIs? | Exclusion Pool Size | Unique DOIs / Denominator Check | Verdict |
|---|---|---:|---|---|---|
| **`C248` PKU/THU Phys/Eng** | `0/40 (0.00%)` | **NO** (Arm 2) | None (Arm 1 excl. only 3 seeds) | `58/58` unique (`PKU 20, THU 20, CAS_IOP 17, R1 1`) | **Cherry-picked subset** — omits `CAS_IOP 1/17 (5.88%)` |
| **`C252` Top-4 Cancer** | `1/78 (1.28%)` | **NO** | None (`zero_pre_sub=True`) | `78/78` unique (`FUSCC 20, SYSUCC 20, TMUCIH 20, CHCAMS 18`) | **CONFIRMED CLEAN** (disclose `41193425` WMU dual-aff `fangh@wmu.edu.cn`) |
| **`C257` Top-4 Specialty** | `1/58 (1.72%)` | **NO** | None (`pre_subtraction=False`) | **`58/58` unique in `c257_all58_meta.json`** (`manifest=54` stale!) | **CONFIRMED ZERO-PRE-SUB** (`manifest` desync resolved below) |
| **`CAS 16 Insts`** (`C145+176+181+200+244`) | `4/290 (1.38%)` (*"零预扣净分母"*) | **YES (MIXED!)** | **`C181`: 77,482 DOIs; `C200`: 50,663 DOIs** (`C244`: 0) | `C244: 64/64`; `C200: 51/51` | **PRE-SUBTRACTION BIAS** — `108/290 (37.2%)` used 50k–77k shields! |
| **`C214` Top-4 TCM/Pharm** | `0/80 (0.00%)` | **NO** | Only 3 Author Corrections skipped | `80/80` unique, **BUT `31/80 (38.8%)` middle co-authors!** | **ROLE DILUTION** — strict senior/corresp = `0/49`, not `0/80` |
| **`C259` NWPU/BIT** | `0/30 (0.00%)` | **NO** | `known_master_l1.json` post-hoc only | `60/60` unique (`all last_author`) | **Cherry-picked subset** — omits `XJTU 2/15`, `UESTC 1/15` (`3/60=5.0%`) |
| **`C206` HIT/XJTU/NWPU/BIT** | Support eng control | **NO** | None (`zero_pre_subtraction=True`) | `80` slots → **`77` unique** (3 cross-campus dupes) | **Confirmed** — use `77`, not `80` (`HIT 1/77 = 1.30%`) |
| **`C208` Top-4 Comp. Hosp** | *Omitted from v3* | **NO** | None (`pre_subtraction=False`) | `80/80` unique (`SRRSH 1/20 L1`, `Renji 1/20 L2`) | **Confirmed & OMITTED from v3 Top-18** |
| **`C251` CAAS+CAS Plant/Micro/Ocean** | `2/75 (2.67%)` | **NO** | Aff-regex only | `75/75` unique (`all last_author`) | **CONFIRMED CLEAN** |
| **`C183` Top-4 BasicMed** | `1/48 (2.08%)` | **YES** | **`43,057` DOIs / `8,359` PMIDs / `22,250` PMCIDs** | `51/51` unique (`48` parsed) | **Residual rate only** (NOT unbiased prevalence) |
| **`C190` 4 Major 985 Campuses** | `1/76 (1.32%)` | **YES** | **`49,439` DOIs / `22,535` PMIDs / `27,793` PMCIDs** | `76/76` unique (`TJU 1/20 L1`) | **Residual rate only** |
| **`C200` CAS 3 Bio-Insts** | `1/48 (2.08%)` | **YES** | **`50,663` DOIs / `44,094` PMIDs / `28,910` PMCIDs** | `51/51` unique (skipped `78` BIG, `17` SIII/IPS, `30` KIZ) | **Residual rate only** (contaminates CAS 16 Insts!) |
| **`C201` CAS IMR/SIC/DICP** | `0/21 (0.00%)` | **YES** | **`143,491` DOIs / `251,545` PMIDs / `92,233` PMCIDs** | `58/58` DOIs (`29/58` PMCIDs) | **Residual rate only** (largest shield audited!) |

### Resolution of `C257` `54` vs `58` Discrepancy
- `harvest_manifest.json` stopped at **54** papers (`ZOC_SYSU`: 15, `SH9H_SJTU`: 15, `WCHS_SCU`: 15, **`BCH_CCMU`: 9**).
- `results/c257_all58_meta.json` and `downloads/BCH_CCMU/` contain **58 unique DOIs/PMIDs** (`BCH_CCMU`: **13**): the 4 extra BCH papers (`39953476/PMC11827416`, `39961946/PMC11832963`, `42402552/PMC13613753`, `42406787/PMC13336194`) were fetched by top-up scripts (`bch_extra3/5/6.json`), have valid `.xlsx` files on disk, and were scanned in `ooxml_extra_bch.json` without being merged back into `harvest_manifest.json`.

### Key Pre-Subtraction Master-CSV Cross-Check
`live_unique_l1_papers_master.csv` (`1,539` rows) contains known L1 hits at several of the pre-excluded institutions:
- `C183`: HUST Tongji BasicMed (**13**), SYSU ZSSOM (**2**)
- `C181`: CAS_IMCAS (**1**), CAS_CEMPS_SIPPE (**8**), CAS_SIMM (**1**)
- `C200`: CAS_SIII_IPS (**3**)
- `C190`: NKU (**9**), TJU (**10**), SCU (**9**), SDU (**13**)
- `C248`: PKU_main (**17**), THU_main (**15**), CAS_IOP (**1**)
- `C259`: XJTU (**13**), BIT (**1**), UESTC (**1**)

---

## 2. Deep OOXML & Caption Audit of RT-17's 2 False Negatives

### `RT17-FN-01` — `C216` / `Xiangya` / PMID `39462094` (`Fig.6D`) → **`RETRACT_CLAIM_FP` (100% Benign!)**
- Raw OOXML (`42003_2024_7118_MOESM3_ESM.xlsx`, sheet `Fig.6D`, `<f>=0`) contains the raw MTT OD490/570 block `F5:I11` (`NC`, `YL109`, `CP`, `YL109+CP`) immediately adjacent to `B2:C8` (`CP`, `YL109CP`).
- Exact arithmetic verification:
  - `mean(NC = F6:F11)` = **`0.387166666666667`** → `max |H/mean(NC) - B| = 4.44e-16` (IEEE-754 machine epsilon!)
  - `mean(YL109 = G6:G11)` = **`0.404100000000000`** → `max |I/mean(YL109) - C| = 5.55e-16` (IEEE-754 machine epsilon!)
- **Verdict:** **FALSE POSITIVE.** The two distinct multipliers flagged by RT-17 are literally the **control-group means** used to compute normalized cell viability (`CP / mean(NC)` and `(YL109+CP) / mean(YL109)`), pasted as values.

### `RT17-FN-02` — `C216` / `FAH-USTC` / PMID `42337255` (`Figure5d`) → **`QUALIFIED_L1_ALT_POSSIBLE`**
- Raw OOXML (`41467_2026_74367_MOESM4_ESM.zip::DATA Source/DATA Source-manuscript.xlsx`, sheet `Figure5d`, `<f>=0`) shows:
  - `D4` (`EED-LOMT`, `t=0`) = **`0.05736`** (note: RT-17 misread this as `5.736`!).
  - `E4:E9` (`PSA-LOMT`) − `D4:D9` (`EED-LOMT`) = **`+1.45888 kWh` EXACTLY across all 6/6 timepoints** (`t = 0, 4, 8, 12, 16, 20 d`) in both `Bar-Y` and `Line-Y` blocks (`12/12` pairs, zero variance).
- Live Nature OA HTML (`10.1038/s41467-026-74367-4`) confirms `Figure 5d` plots cumulative energy consumption (refrigeration + O₂ removal) and `Figure 5e` plots time-dependent cumulative energy-consumption difference relative to `LT`.
- **Verdict:** **`QUALIFIED_L1_ALT_POSSIBLE`** — because the `+1.45888 kWh` offset is present already at `t=0` (when `LT = 0`), it could be a fixed initial startup/regeneration modeling overhead rather than wet-lab fabrication; do **not** promote to `CONFIRMED_PRIORITY_L1` without author verification.

---

## 3. Bottom-Line Fixes Required for v4
1. **Remove `"零预扣净分母"` label** from `CAS 16 Institutes (4/290)` — `C181` & `C200` (108/290 = 37.2%) used `77k`/`50k` DOI pre-exclusion shields.
2. **Label `C181`, `C183`, `C190`, `C200`, `C201`** explicitly as **residual/novel discovery rates**, never unbiased prevalence rates.
3. **De-cherry-pick `C248` and `C259`**: report full cluster denominators (`C248 Arm 2 = 1/57`, `C259 = 3/60`), not just the zero-hit hubs (`PKU/THU 0/40`, `NWPU/BIT 0/30`).
4. **Report `C214` senior/corresponding-author rate (`0/49`)** alongside total (`0/80`) to disclose the `38.8%` middle co-author dilution.
5. **Reconcile `C257/harvest_manifest.json`** (merge the 4 extra `BCH_CCMU` top-up papers so disk manifest matches `c257_all58_meta.json`).
6. **Do NOT add Xiangya `PMID 39462094` (`RT17-FN-01`)** to any L1 table — it is a verified benign control-mean normalization FP.
