# RT-35 Independent Raw OOXML & Authorship Audit: All `C3 / C5 / C11` Ring-3 Hospital L1 Hits

- **Date**: 2026-12-21
- **Compute**: R2 (`~/rt_work/rt35/`) — **11/11 unique OA `.xlsx` workbooks** downloaded directly from Springer/Nature static-content + full PubMed XML + live Crossref JSON.
- **Bottom Line**: **0 quantitative false positives (`11/11 = 100%` reproduced directly from raw OOXML; `0` retractions; `0` Ring-3 corrections; `target_range_formulas = 0` on every single file).** **HOWEVER**, our audit uncovered **2 serious attribution/deduplication defects**, **3 `workbook_total_formulas` misreports**, and **1 minor cell-count error (`9/18` vs `12/18`)** that shrink the headline `ZZU1H` (`5/32 → 3/30`) and `0/58 vs 9/98` margin to razor-thin significance (`p = 0.0454`).

---

## 1. Per-Paper Raw OOXML & Authorship Verification Table

| ID | Cluster | DOI / PMCID | WB Total `<f>` (shared) | Target `<f>` | Raw Reproduction | Live Notices | Lead / Corr Author Affiliation | Status |
|---|---|---|---:|---:|---|---|---|---|
| `C3-L1-02` | `C3` XJTU1H | `10.1038/s41418-026-01927-y` / `PMC13786416` | 0 (0) | 0 | **8/8 exact 16-dp** (`RAD51===TXNDC5`) + dual sort break | None | 1st `Zhen Yang` & Last/Corr `Peng Hou` (**XJTU1H**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C3-L1-03` | `C3` XJTU1H | `10.1038/s41467-026-72821-x` / `PMC13365428` | **109 (104)** ⚠️ | 0 | **174/174** (`Fig. 3j`) + **19/19** (`Fig. S4i`) | None | Last/Co-Corr `Ning Huang` (dual **XJTU1H** / XJTU) + PKU | ✅ `CONFIRMED_PRIORITY_L1` |
| `C5-L1-05` | `C5` Nanfang | `10.1038/s41467-026-78662-y` / `PMC13771049` | 0 (0) | 0 | **9/18 exact 2.0×** *(CSV said 12/18)* + `'concenreations'` | None | 1st `Yangshuai Gao` & Corr `Jiajia Xu`/`Zhongmin Zhang` (**Nanfang**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C5-L1-06` | `C5` Nanfang | `10.1038/s41467-025-60958-0` / `PMC12216989` | 0 (0) | 0 | Ratios **2.41/2.60/1.55/1.80** + **7/8** cross-strain exact | None | 1st `Yuechen Liu` & Corr `Haijun Deng` (**Nanfang**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C5-L1-07` | `C5` Sister GDPH | `10.1038/s41467-025-56520-7` / `PMC11794619` | **273 (128)** ⚠️ | 0 | **24/24 exact integer diffs** (`Fig 6`) | None | Last/Corr `Hui Zeng` (**GDPH, SMU**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C5-L1-08` == `C11-R3-3` | **BOTH** `C5` Sister + `C11` ZZU1H | `10.1038/s42003-026-09518-w` / `PMC12905121` | 0 (0) | 0 | **6/6** (`3F`) + **27/27** (`7F`) + **13/18** (`7F/9D`) | None | 1st `Zhinan Ren` (ZZU1H); **ALL 3 Corr = SMU3H / 2nd Xiangya** | ⚠️ **DOUBLE-COUNTED** |
| `C5-L1-09` | `C5` Sister SMU SPH | `10.1038/s42003-026-09869-4` / `PMC13187033` | **140 (97)** ⚠️ | 0 | **60/72 exact** (`100%` numeric cells, `FXR===CAR`) | None | 1st `Wanwen Huang` & Corr `Hongying Fan` (**SMU SPH**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C11-R3-1` | `C11` ZZU1H | `10.1038/s42003-026-09888-1` / `PMC13168382` | 0 (0) | 0 | **-0.578725 / -0.526055** ×5 + **5/5** (`B504===B537`) | None | 1st `Zheng Qi` & Last/Corr `Jian-Jun Yang` (**ZZU1H**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C11-R3-2` | `C11` ZZU1H | `10.1038/s42003-025-09497-4` / `PMC12901983` | 0 (0) | 0 | **12/12 + 12/12** swap + **15/15** (`Fig2===Fig4`) | None | 1st `Qian Jiang` & Corr `Ting Sun`/`Jiao Zhao` (**ZZU1H**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C11-R3-4` | `C11` ZZU1H | `10.1038/s42003-025-09000-z` / `PMC12623720` | 0 (0) | 0 | Integer shifts **-14/-20/-30/-10/-1/0** + **M4=(M2+M3)/2** | None | 1st `Jicun Zhu` & Co-Corrs `Lie Yu`/`Chenxi Gu` (**ZZU1H**) | ✅ `CONFIRMED_PRIORITY_L1` |
| `C11-R3-5` | `C11` ZZU1H | `10.1038/s41467-026-70492-2` / `PMC13212896` | 0 (0) | 0 | **14/20 exact +0.2g** + GTT **5/6 & 5/6** | None | **ALL 4 Corr = GD2H / IOZ CAS**; ZZU1H only #2 tertiary affil | ⚠️ **MISATTRIBUTED** |

*Side note on `C5-L1-02` (`10.1002/advs.202512494`, `PMC13045418`): Confirmed live **Correction** on Crossref (`10.1002/advs.76534`, `2026-08-06`) and PubMed (`ErratumIn`, `PMID 42559670`). However, it belongs to **`C5 Ring-1B`**, NOT Ring-3 (`9/98` or `12/104`).*

---

## 2. Exact Two-Sided Fisher Recomputations

| Scenario | Comparison | Exact Two-Sided *p* |
|---|---|---:|
| Unfiltered headline (primary) | `0/58` vs `9/98 (9.18%)` | `0.026857` |
| Unfiltered headline + sister (double-counted) | `0/58` vs `12/104 (11.54%)` | `0.004524` |
| Drop misattributed `C11-R3-5` (`PMC13212896`, GD2H-led) | `0/58` vs `8/97 (8.25%)` | `0.025536` |
| **Strict same-hospital corresponding author ONLY** (drop `PMC13212896` & `PMC12905121` from primary) | `0/58` vs **`7/96 (7.29%)`** | **`0.045377`** *(marginal!)* |
| **Deduplicated primary + sister union** (drop `PMC13212896`, dedup `PMC12905121`) | `0/58` vs **`10/102 (9.80%)`** | **`0.014209`** |
| `ZZU1H` Ring-3 vs Biomed *Nature* (`4/228`) — unfiltered | `5/32 (15.62%)` vs `4/228` | `0.001840` |
| `ZZU1H` Ring-3 vs Biomed *Nature* — drop `PMC13212896` | `4/31 (12.90%)` vs `4/228` | `0.008442` |
| `ZZU1H` Ring-3 vs Biomed *Nature* — corr-author only | **`3/30 (10.00%)`** vs `4/228` | **`0.036128`** |

---

## 3. Required Corrections for Grand Report v4

1. **Deduplicate `10.1038/s42003-026-09518-w` (`PMC12905121`)**: Do NOT count it in both `C5` sister (`3/6`) and `C11` primary (`5/32`). Assign it to **`SMU 3rd Hospital`** (all 3 corresponding authors are SMU 3rd Hosp / 2nd Xiangya CSU).
2. **Quarantine `10.1038/s41467-026-70492-2` (`PMC13212896`) out of `ZZU1H`**: Reassign to `GD2H` (`Xiang-Hong Ou*`). Update `ZZU1H` Ring-3 from `5/32 (15.62%)` to **`3/30 (10.00%)` corr-author-only** (or `4/31` if counting `PMC12905121` as first-author ZZU1H).
3. **Update the headline Campus vs Hospital test** to **`0/58` vs `7/96 (7.29%, p = 0.0454)`** (strict corr-author primary) or **`10/102 (9.80%, p = 0.0142)`** (deduplicated primary + sister) — and clearly note its post-hoc pooling caveat (RT-18).
4. **Fix the 3 `workbook_total_formulas` omissions/misreports** (`C3-L1-03`: `109`, `C5-L1-07`: `273`, `C5-L1-09`: `140`) and `C5-L1-05` exact-2× count (`9/18`, not `12/18`).
