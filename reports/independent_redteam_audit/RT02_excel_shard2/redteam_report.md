# RT-02 Independent Hostile Red Team Report — Source Data Excel Shard 2 (`n = 90`)

**Audit Date**: 2026-12-21 | **Compute Node**: R2 (`104 cores`, max 6 threads) | **Live PubMed Coverage**: `90/90 (100.0%)` | **Raw OOXML Workbooks Audited**: `76/90 (84.4%)`

## 1. Verdict Breakdown (Standardized Taxonomy)

| Verdict | Count | % of 90 |
|---|---:|---:|
| `CONFIRMED_PRIORITY_L1` | **71** | 78.9% |
| `QUALIFIED_L1_ALT_POSSIBLE` | **4** | 4.4% |
| `DEMOTE_TO_L2` | **1** | 1.1% |
| `ALREADY_CORRECTED_OR_EOC` | **2** | 2.2% |
| `ALREADY_RETRACTED` | **0** | 0.0% |
| `RETRACT_CLAIM_FP` | **0** | 0.0% |
| `NON_MAINLAND_LEAK` | **2** | 2.2% |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | **10** | 11.1% |
| **TOTAL** | **90** | **100.0%** |

- **Confirmed Priority L1 Precision (among verifiable papers `n = 80`)**: `71/80 = 88.8%`
- **Non-Mainland Leak Rate (FP-10)**: `2/90 = 2.2%`
- **Live Retracted**: `0/90` | **Live EOC**: `2/90` | **Manifest Notice Mismatch (`CLEAN` → live Erratum)**: `1/90`
- **Modality Misclassified as 'Source Data Excel'**: `5/90`

## 2. Critical Red Team Catches (Errors, Leaks & Downgrades in AI Master Table)

### A. `NON_MAINLAND_LEAK` (FP-10 — MUST Quarantine from Mainland China L1 Count)
1. **`10.1038/s44321-026-00469-7`** (*EMBO Mol Med* 2026, `PMC13470223`, `PMID 42373888`): Corresponding/last author is **Rafael J Argüello** / **Philippe Pierre** (*Aix Marseille Université, CNRS, INSERM, CIML, Marseille, France*; `FR_LEAD_CN_COLLAB`). **DOUBLE ERROR**: also NOT Source Data Excel — it is a `DNAJC3`/`ATF6A` primer copy-paste inside the PMC XML Reagents & tools table.
2. **`10.1038/s41467-025-67816-z`** (*Nat Commun* 2026, `PMID 41547848`): Originating `cluster_C90` report itself states all corresponding authors are US/NIH/UMD (`Dingyin Tao*`, `Ganesha Rai*`, `Mark J. Henderson*`, `Shengyun Fang*`, University of Maryland). Mainland author Hua Wang (AHMU) is merely **middle co-author #26/30**.

### B. `ALREADY_CORRECTED_OR_EOC` & Manifest Notice Bugs (FP-9)
1. **`10.1172/jci177924`** (`PMID 39621307`): Live **Expression of Concern** (`10.1172/JCI213314`, `PMID 42878090`, 2026-10-15) — must NOT be counted as unflagged unretracted L1.
2. **`10.1172/jci196094`** (`PMID 41805887`): Live **Expression of Concern** (`10.1172/JCI214632`, `PMID 43037063`, 2026-11-16, `PMC13767629`).
3. **`10.1038/s41556-025-01829-0`** (`PMID 41398051`, *Nat Cell Biol* 2026): **MANIFEST BUG** — labeled `CLEAN` in Shard 2 manifest, but live PubMed/Crossref/EuropePMC show an **Author Correction** (`10.1038/s41556-026-02017-4`, `PMID 42303820`, 2026-06-16). **HOWEVER**, that correction only fixes `Fig. 1j` ('Luc-i' bar) and Affiliation 1; we independently verified directly in `41556_2025_1829_MOESM10_ESM.xlsx` that `Ext Data Fig. 6k` (`S45:S59==T45:T59`, 15/15 exact, `f=0`) and `Ext Data Fig. 8i` (`Q47:Q61==R47:R61`, 15/15 exact, `f=0`) remain **unaddressed** (`CONFIRMED_PRIORITY_L1` with notice flag).
4. **`10.1038/s41467-025-60080-1`** (`PMID 40419467`, *Nat Commun* 2025): Live Author Correction (`10.1038/s41467-025-64121-7`, `PMID 40968116`, 2025-09-18) fixes `Fig. 3j` & `Supplementary Fig. 5c–f` patch-clamp data only; `SF1!R18` vs `SF6h!R98` (`f=0`) remains **unaddressed** (`CONFIRMED_PRIORITY_L1` with notice flag).

### C. `DEMOTE_TO_L2` (Real Defect, Over-Tiered as Hard-Core L1)
- **`10.1186/s12967-025-06372-y`** (*J Transl Med* 2025, `PMID 40301980`): Real cohort descriptive table copy-paste error in `MOESM5` (`S2`/`S3`, benign ratio/diff formulas `72247/78027`, `C5/B5`, `E6-D6`). Originating report `C32-H03` itself classifies it as descriptive error (`确证数据错误`), not synthetic fabrication.

### D. `QUALIFIED_L1_ALT_POSSIBLE` (Needs Tighter Targeted Verification Before L1 Escalation)
- **`10.1186/s12974-022-02548-1`**: Automated OOXML scan across `MOESM3..10` did not locate the claimed raw photon counts (`379688`/`369688`); check remaining supplementary files manually.
- **`10.1038/s41467-026-69924-w`**: Exact dup blocks reproduced (`f=0`), but targeted regex found `0` literal `+0.03` formulas in downloaded subset.
- **`10.1038/s41522-022-00326-8`** (`341` benign diff formulas `B2-C2` in `Fig.3`) and **`10.1038/s41467-023-42665-w`** (`22,381` benign qPCR formulas `2^(B-C)`, `AVERAGE`): auto-dup hits overlapped formula ranges (FP-1 vigilance required).

### E. Modality Misclassification Audit (`5/90` NOT Source Data Excel)
The Shard 2 manifest labels all 90 papers as `Source Data Excel`, yet 5 are **non-Excel** defects:
- `10.1038/s44321-026-00469-7` (PMC XML primer table copy-paste; also `NON_MAINLAND_LEAK`)
- `10.3389/fimmu.2022.953334`, `10.3389/fneur.2024.1408360`, `10.3389/fonc.2026.1897789` (verified directly in live PMC JATS XML tables)
- `10.2147/dddt.s381048` (PMC XML Table 2 blood-gas Mean±SD clone; no XML/xlsx cached locally/R2)

## 3. Verified Smoking-Gun Survivors (Sample of Raw OOXML Proof)
1. **`10.1038/s41467-023-37809-x`** (`Figure1`, **56 live fabrication formulas**): `I74='I69*1.001199999'`, `J74='J69*1.01454758001199'`, `K74='K69*1.14541199999'`, `L75='L70*0.989843501111115'`.
2. **`10.1038/s41467-024-54882-y`** (`Figure 5`, **24+ live perturbation formulas**): `H5='G5-0.2548'`, `H6='G6-0.2548'`, `Z6='AC6+4.5364'`, `AF6='AF5+0.58741'`, `Q8='P8-0.578'`, `R8='Q8-0.578'`, `X8='W8-4.25245'`.
3. **`10.1172/jci169365`** (`Fig.6B`, `f=0`): Piecewise exact offsets `-0.012991` (`n=1,051`), `+0.027281` (`n=341`), `-0.017192` (`n=316`), `+0.025982` (`n=42`), `+0.001299` (`n=26`), `+0.014290` (`n=18`).
4. **`10.1186/s13041-023-01010-4`** (`Fig.1!B12:P12` vs `Fig. 5!B8:P8`, `f=0`): `Ggps1` == `Pax6` relative mRNA, **15/15 exact 9-decimal floats**.
5. **`10.1038/s41467-025-67373-5`** (`sup fig5` / `Extended Fig 5g`, `f=0`): `UUO+7d region 2 - region 1` = exact **`+4.00`** across 4 consecutive rows (`48.58→52.58`, `45.28→49.28`, `47.44→51.44`, `47.32→51.32`).

## 4. `UNVERIFIABLE_NO_RAW_ARTIFACT` List (Distinct from False Positives)
- `10.2147/dddt.s381048` (`PMC9511707`, `method_M12_5specialties_rct`)
- `10.15252/emmm.202215674` (`PMC10086589`, `cluster_C109_metabolights_w3_rct_lifeomics_r1`)
- `10.1038/s44321-025-00305-4` (`PMC12513999`, `cluster_C54_nmu_yongxu_csu`)
- `10.1038/s44319-025-00573-8` (`PMC12550033`, `cluster_C17_ustc_gzu`)
- `10.1038/s44319-025-00629-9` (`PMC12714712`, `cluster_C109_metabolights_w3_rct_lifeomics_r1`)
- `10.3389/fimmu.2025.1565797` (`PMC11994419`, `cluster_C60_ustc_hosp_hotspots`)
- `10.3389/fnins.2019.00636` (`PMC6608402`, `cluster_C60_ustc_hosp_hotspots`)
- `10.1172/jci170753` (`PMC10721154`, `special_BH6_campus_nonoa`)
- `10.1016/j.jpha.2024.101041` (`PMC11950751`, `cluster_C5_smu_nanfang`)
- `10.1038/s41467-024-45208-z` (`no PMCID`, `cluster_C90_libai_cas_ion_ahmu`)
