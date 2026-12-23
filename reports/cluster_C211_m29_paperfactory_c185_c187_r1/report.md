# Cluster C211 — M29 Paper-Factory Serial Hub Escalation & C185/C186/C187 Ring-1 Audit

**Date**: 2026-12-21 (UTC) | **Server**: R2 (104 CPUs) | **Policy**: 0.0% False-Positive Forensic Verification

## Executive Summary

| Arm | Non-Seed Papers Scanned | Excel Papers / Workbooks | Verified L1 | Verified L2 | Clean | L1 Conv. Rate | L2 Conv. Rate |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Arm 1 — M29 GBD/NHANES/FAERS Hubs** | **72** (`72/72` XML) | 0 / 0 | **0** | **3** | **69** | **0.00%** | **4.17%** |
| ↳ *3 Cross-Entity Clone Hubs* (`Zheng Wang`, `Song Li`, `Xiaolong Hu`) | 30 | 0 / 0 | 0 | 1 | 29 | 0.00% | 3.33% |
| ↳ *7 Other M29 CN L1 Hubs* (`Xian-Yan Tang` 0 non-seed) | 42 | 0 / 0 | 0 | 2 | 40 | 0.00% | 4.76% |
| **Arm 2 — C185/C186/C187 Ring-1 (excl. C185/186/187/192/197)** | **17** (`17/17` XML) | **6 / 13** (*Nat Commun*) | **0** | **1** | **16** | **0.00%** | **5.88%** (`16.67%` of Excel) |
| **Total C211** | **89** | **6 / 13** | **0** | **4** | **85** | **0.00%** | **4.49%** |

### Key Scientific Takeaways
1. **No Systematic Serial Cloning in M29 Hubs (Strong Null Result)**: Across **72** non-seed 2023–2026 PMC OA papers from the exact corresponding-author hubs behind M29's CN L1 hits (including **30** papers from the 3 cross-entity clone hubs: `PMC12454160` `HAP===APM`, `PMC12486567` `Pakistan===Philippines` & `MENA===France`, `PMC12834830` `NLR===SIRI`), **0/72 (0.00%)** exhibited L1 cross-entity cloning or fabrication. This indicates those 3 dramatic M29 clone papers are likely **isolated manuscript-level copy-paste/template failures**, not systematic serial-cloning paper-factory lines.
2. **No Repeat `xinyu`/`小时` Keyboard-Mash Signature in C185/C186/C187 Ring-1**: After strictly excluding all **816** prior seed/manifest PMCIDs (`C185`, `C186`, `C187`, `C192`, `C197`), we harvested and audited **6 brand-new *Nature Communications* Source Data Excel papers (13 workbooks)** across `Lian-Wen Qi / Minjian Qin` (5 papers, 12 workbooks) and `Xuegang Lu` (1 paper, 1 workbook). **0/6** showed L1 keyboard-mash or FTIR-clone fabrication.
3. **4 Novel Unretracted L2 Findings** (live Crossref `updated-by=None` confirmed):
   - **`PMC13175857`** (*Front Cardiovasc Med* 2026, `Zheng Wang / WCH`): Table 1 `Cyclophosphamide 13 (20.97%)` vs `n=80` (`16.25%`, +4.72 pp) + `Diastolic BP 1,119.57 ± 16.14` (stray `1,` digit + swapped SBP/DBP labels).
   - **`PMC12869257`** (*J Adv Res* 2026, `Weiping Liu / Jinlei Qi PKU-CDC`): Table 1 `Female Age-standardized YLL 96.59 (95.28 to 96.21)` (point estimate strictly outside 95% CI, gap `+0.38`).
   - **`PMC13741552`** (*BMC Neurol* 2026, `Shenju Gou / Ping Fu WCH`): Table 1 `Albuminuria` columns swapped verbatim between `n=147` and `n=437` + `Hypertension Yes 127 (86.4%)` duplicated across both columns (true `Other dementia Yes = 313 (71.6%)`).
   - **`PMC6754499`** (*Nat Commun* 2019, `Lian-Wen Qi / CPU`, `41467_2019_12351_MOESM4_ESM.xlsx`, `f=0`, `creator=Fiona Gillespie`): Undisclosed 6/6 `NS` control column reuse (`9.133837, 9.133837, 10.41408, 9.581923, 8.68575, 9.325874/3`) between **Figure 2f** (p52 siRNA) and **Figure 5f** (metformin gavage) while `Glucagon` positive controls differ completely.

## Prior Ring-1 Context (Non-Overlapping)
- `R1_CPU_LianWenQi_MinjianQin` (prior `C192`): 2 Excel papers (9 workbooks) + 27 XML-only -> `0` L1, `1` L2 (`PMC7396229` ICLAC `SMMC-7721`). Combined with C211: **7 non-seed Excel papers (21 workbooks) -> 0 L1, 1 Excel L2 (`PMC6754499`)**.
- `R1_JS1H_JianqingWu` (prior `C197`): 1 Excel paper (12 workbooks) + 39 XML-only -> `0` L1 Excel, `1` L1 ICLAC false-STR (`PMC10177531`), `2` L2 ICLAC. Combined with C211: **44 non-seed papers -> 0 L1 Excel**.
- `R1_XJTU_XuegangLu` (prior `C186`): seed only (`PMC13150026`). C211 adds 3 non-seed papers (1 *Nat Commun* Excel paper `PMC12274461`, benign x-axis match) -> **0 L1, 0 L2**.

## Strict FP-Rejection Audit Log (0.0% FP)
- **Arm 1 XML traps rejected**: `PMC13783702` (`Heterogeneity p-value` column misread as association p), `PMC10810669` (missing-data denominator `2277 - 782 = 1495`, `125/1495 = 8.36% ≈ 8.4%`), `PMC13687803` (XML colspan + fused superscript `3.60 3(3.18–4.07)`), `PMC12870877` & `PMC13296068` (small-integer ML confusion-matrix rounding at distinct 15-decimal thresholds).
- **Arm 2 Excel traps rejected**: `PMC10043283 MOESM3` (MaxQuant LFQ intensity IEEE float formatting), `PMC10043283 MOESM7` (shared `Neu1` mRNA reference panel + line-scan distance), `PMC8770464 Source_Data.xlsx` (12-bit ADC quantization step `1/2048 ≈ 0.000488`), `PMC12886963 MOESM3` (proteomics left-censored LOD fill `0.011743`), `PMC12274461 MOESM9` (shared wavelength nm x-axis cols G/I/K with distinct y-axis intensities).

## Per-Hub Denominators
| Arm | Hub ID | Seed | Raw | Matched | Scanned | Excel Papers (WBs) | L1 | L2 | Clean | L1% | L2% |
| :--- | :--- | :--- | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: |
| Arm1_M29_PaperFactory_R1 | `M29_CLONE1_ZhengWang_WCH` | `PMC12454160` | 230 | 55 | 10 | 0 (0) | 0 | 1 | 9 | 0.0% | 10.0% |
| Arm1_M29_PaperFactory_R1 | `M29_CLONE2_SongLi_Kaifeng155` | `PMC12486567` | 25 | 22 | 10 | 0 (0) | 0 | 0 | 10 | 0.0% | 0.0% |
| Arm1_M29_PaperFactory_R1 | `M29_CLONE3_XiaolongHu_Nanfang` | `PMC12834830` | 43 | 41 | 10 | 0 (0) | 0 | 0 | 10 | 0.0% | 0.0% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_XianYanTang_GXMU` | `PMC11362682` | 3 | 0 | 0 | 0 (0) | 0 | 0 | 0 | 0.0% | 0.0% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_MinghuanLi_SDU` | `PMC12207875` | 6 | 5 | 5 | 0 (0) | 0 | 0 | 5 | 0.0% | 0.0% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_WeipingLiu_JinleiQi_PKUCDC` | `PMC12678264` | 31 | 35 | 8 | 0 (0) | 0 | 1 | 7 | 0.0% | 12.5% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_PeierdunMijiti_XJMU` | `PMC11826808` | 9 | 5 | 5 | 0 (0) | 0 | 0 | 5 | 0.0% | 0.0% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_ShenjuGou_PingFu_WCH` | `PMC13412478` | 47 | 46 | 8 | 0 (0) | 0 | 1 | 7 | 0.0% | 12.5% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_SuhongWu_Zhongshan` | `PMC12708145` | 3 | 2 | 2 | 0 (0) | 0 | 0 | 2 | 0.0% | 0.0% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_YongquanGu_Xuanwu` | `PMC12084323` | 29 | 28 | 8 | 0 (0) | 0 | 0 | 8 | 0.0% | 0.0% |
| Arm1_M29_PaperFactory_R1 | `M29_L1_JiangXie_Chengdu3` | `PMC11720436` | 7 | 6 | 6 | 0 (0) | 0 | 0 | 6 | 0.0% | 0.0% |
| Arm2_C185_C187_R1 | `R1_CPU_LianWenQi_MinjianQin` | `PMC13454174` | 42 | 14 | 10 | 5 (12) | 0 | 1 | 9 | 0.0% | 10.0% |
| Arm2_C185_C187_R1 | `R1_XJTU_XuegangLu` | `PMC13150026` | 4 | 3 | 3 | 1 (1) | 0 | 0 | 3 | 0.0% | 0.0% |
| Arm2_C185_C187_R1 | `R1_JS1H_JianqingWu` | `PMC11729894` | 39 | 4 | 4 | 0 (0) | 0 | 0 | 4 | 0.0% | 0.0% |
