# RT-28 Hostile Raw-Workbook Audit: All 5 Headline "Structural Hotspots" in Grand Report v3

- **Date**: 2026-12-21
- **Compute**: R1 (C238/C247 raw OOXML), R2 (C219/C226/C227/C240/C242/C250/C253 raw OOXML + live Crossref/EuropePMC API)
- **Bottom Line**: **0 quantitative false positives (`RETRACT_CLAIM_FP = 0`)** among the cached raw workbooks — every reproduced exact clone, scalar ratio, and midpoint triplet is mathematically real, and **0 papers are retracted or corrected** on Crossref/EuropePMC. **HOWEVER, our hostile audit uncovered 4 serious denominator/attribution/reporting defects** that overturn or deflate **3 of the 5 headline p-values/claims** in Grand Report v3.

---

## 1. Scorecard: Claimed vs Independently Audited

| # | Structural Hotspot | Grand Report v3 Claim | RT-28 Audited Reality | Exact Fisher *p* (vs Biomed `4/228` or Control) | Critical Finding |
|---:|---|---|---|---|---|
| 1 | **ZZU1H (`C11 Ring-3`)** | `5/32 (15.62%)` | **`5/32 (15.62%)`** *(caveat)* | `OR=10.37, p=0.0018` | All 5 unretracted on Crossref/EPMC, **but** raw workbooks not cached in `~/audit_C11*` on R1/R2; `PMC13212896` has Guangdong 2nd Prov. Hosp. last author (`Ou XH`, collaborator). |
| 2 | **ZZU Chem/Mat (`C250+C253`)** | `4/39 (10.26%)` | **`3/29 (10.34%)`** | `p=0.0333` (vs biomed) / `p=0.4328` (vs 211) | **9 duplicate clean papers** double-counted across `C250.ZZU_Campus` (20) & `C253.ZZU_ChemMat_R2` (19) (`20+19-9=30`), **PLUS 1 wrong-university leak**: `PMC9256667` (`Miao Du`) is **ZZU of Light Industry (ZZULI)** + Tianjin Normal Univ, NOT ZZU! |
| 3 | ***Nature Chemistry* (`C238+C247`)** | `4/40 (10.00%, p=0.0195*)` | **`3/39 (7.69%)`** | **`p=0.0665` (NOT *p* < 0.05!)** | **FP-10 `NON_MAINLAND_LEAK`**: `10.1038/s41557-026-02233-3` (`Jian He`, `jianhe@hku.hk`) is **The University of Hong Kong (HKU)**! Removing it destroys statistical significance (`p=0.0192` exact → **`p=0.0665`**). |
| 4 | **C9 (`C240+C242`) vs 211 (`C219+C226`)** | `11/160 (6.88%)` vs `10/156 (6.41%)`, `p=1.00` | **`10/158 (6.33%)` vs `10/156 (6.41%)`** *(or `11/160` vs `9/154`)* | `p=1.00` *(or `p=0.8186`)* | **2 cross-cohort duplicates**: `PMC12749790` (**L1 hit!** `Guangming Tao`) is double-counted in **BOTH** `C226` (CCNU/211) AND `C242` (HUST/C9)! `PMC12953597` (`Wei Huang`) is in both `C219` & `C242`. Conclusion ("C9 ≈ 211") survives. |
| 5 | **HMU Pharmacology (`C227`)** | `3/11 (27.27%) vs 0/20, p=0.0367*` | **Non-seed: `1/7 (14.29%) vs 0/20`** | **`p=0.2593` (NOT *p* < 0.05!)** | **Seed-inclusion bias**: Grand Report v3 headline pools **2 prior trigger seeds** (`PMC13473089`, `PMC11439048`) back into the `3/11` numerator/denominator. Only `1` new non-seed L1 (`PMC11790877`, `Benzhi Cai*`, `fig7c!G5:G9 == fig7d!F6:F10` 5/5 exact) was discovered. |

---

## 2. Detailed Red-Team Findings

### A. FP-10 `NON_MAINLAND_LEAK` — *Nature Chemistry* (`C247`) Loses Significance
- `10.1038/s41557-026-02233-3` (*Nature Chemistry* 2026): anomaly **100% reproduced** (`SF59 D==E`, `141/141` exact, `0` formulas).
- **Live EuropePMC verification** proves last author **`Jian He`** (`jianhe@hku.hk`) is at **`Department of Chemistry, The University of Hong Kong, Hong Kong, China`** & **`State Key Laboratory of Synthetic Chemistry, The University of Hong Kong`**.
- `C247/report.md` omitted `"The University of Hong Kong"` and only wrote `合成化学国家重点实验室 / 能源与生命科学材料创新研究院`.
- Removing this HKU paper flips *Nature Chemistry* vs biomedical *Nature* (`4/228`): **`p = 0.0192` → `p = 0.0665` (non-significant)**, and *Nat Catal + Nat Chem* new (`C238+C247`) from `5/80 (p=0.0542)` → **`4/79 (p=0.2109)`**.

### B. Denominator Duplication + Wrong-University Leak — `ZZU Chem/Mat (C250+C253)`
1. **9 exact duplicate clean papers** overlap between `C250.ZZU_Campus` (`n=20`) and `C253.ZZU_ChemMat_R2` (`n=19`): `PMC13575217`, `PMC13493775`, `PMC13377201`, `PMC13036040`, `PMC12657935`, `PMC12592413`, `PMC12518808`, `PMC11972384`, `PMC11904202`. True deduplicated union is **`30`** (not `39`).
2. **Wrong-university namesake leak**: `10.1038/s41467-022-31561-4` (`PMC9256667`, `Miao Du`, `2d!R==T` 120/120 exact) is listed in `C253` as `Zhengzhou University (College of Chemistry / Materials)`. Live EuropePMC proves `Miao Du`'s affiliations are **Tianjin Normal University** (`hxxydm@tjnu.edu.cn`) and **Zhengzhou University *of Light Industry* (ZZULI)** — a completely different university!
3. Corrected ZZU Chem/Mat rate: **`3/29 (10.34%)`** (`p=0.0333` vs biomed `4/228`, `p=0.4328` vs 211 `10/156`).

### C. Formula-Count Reporting Defects (FP-1 Check Passed, Documentation Failed)
Three cluster reports falsely claimed **`0 formulas`** at the workbook level when raw OOXML `<f>` tags (including `<f t="shared"/>`) actually exist — **none** touch the flagged target range (`target_range_formulas = 0`), so **0 papers are acquitted**, but the reports violated dual-formula reporting:
- `C219` **`PMC12397247`** (`ECUST`): claimed `0` → actual **`116` total (`93` shared)** on `Figure 5a` (28) & `Figure 5b` (88); `0` on target `Fig 3b`/`Supp Fig 4b`.
- `C240` **`PMC13824453`** (`ZJU`): claimed `0` → actual **`67` total (`58` shared)** on `Figure S13`; `0` on target `S12`/`S16`.
- `C242` **`PMC13575235`** (`USTC`): claimed `0` → actual **`20` total (`0` shared)** on `Supp Table 4..7`; `0` on target `Fig. 2`/`Supp Fig. 1`.
- *(Commendation: `C250` `PMC12254247` accurately reported `wb_total=3, target_range=0`.)*

### D. Cross-Cohort Duplicates (`C9` vs `211`)
- **`PMC12749790`** (`10.1038/s41467-025-66489-y`, `Guangming Tao`, L1 `8b!C/B=1.13792341`, `510/510`) is counted as an L1 hit in **BOTH** `C226` (CCNU → 211) AND `C242` (HUST → C9).
- **`PMC12953597`** (`10.1038/s41467-026-68849-8`, `Wei Huang`) appears in both `C219` (NanjingTech) & `C242` (SYSU); **`PMC12603023`** (`Ziyu Wang`) appears in `C242` (WHU), `C250` (ZZU), & `C253` (ZZU_Physics).

### E. Mandatory Corrections for Grand Report v4
1. Remove `p=0.0195*` for *Nature Chemistry*; replace with Mainland-only **`3/39 (7.69%, p=0.0665, NS)`** and note HKU exclusion.
2. Replace HMU Pharmacology headline `3/11, p=0.0367*` with non-seed **`1/7 (14.29%, p=0.2593, NS)`** (keep `3/11` clearly labeled as seed-inclusive exploratory context).
3. Update ZZU Chem/Mat from `4/39 (10.26%)` to deduplicated ZZU-only **`3/29 (10.34%)`**, quarantining ZZULI `PMC9256667`.
4. Deduplicate `PMC12749790` between `C9` and `211` before running the Fisher test.
5. Fix the 3 `workbook_total_formulas` misreports (`PMC12397247`, `PMC13824453`, `PMC13575235`).
