# Task Force BH-2 Forensic Audit Report — Bo Huang's Mentors, HUST Tongji Originating Lineage & Frequent Senior Co-Authors

- **Generated (UTC)**: `2026-12-20T14:25:38Z`
- **Server**: R2 (`~/audit_BH2_mentors_tongji/`, `max_workers=6`, `.zip/.rar/.7z` unpacked — **10 archives**, **253 valid workbooks scanned**, **37 OA PMC XMLs**)
- **Strict Zero-Overlap Shield**: `33,361` PMIDs / `33,514` DOIs / `14,803` PMCIDs (Master Ledger + C1–C148 + C163) → **`pmid_overlap = 0`**, **`doi_overlap = 0`**, **`quarantine_leak = 0`**
- **Strict `fore_matches()` Disambiguation**: Caught & purged `Zunyong Feng` / `Zhao Feng` / `Zihao Feng` homonyms before scoring.

---

## 1. Executive Comparison: `WITH Bo Huang` vs `WITHOUT Bo Huang` (100% Zero Guilt-by-Association)

| Cohort Slice (excl. quarantined pure-US) | OA Excel Papers | Verified `L1` Hits | Clean Excel Rate | `L1` Yield |
|---|---:|---:|---:|---:|
| **Papers `WITH Bo Huang` on author list** | **9** | **2** | **7/9 (77.8%)** | **22.2%** |
| **Papers `WITHOUT Bo Huang` (independent mentors & co-authors)** | **17** | **0** | **17/17 (100.0%)** | **0.0%** |
| **Quarantined Pure-US Postdoc Mentor (`Shu-Hsia Chen`)** | **4** (13 WBs) | **0** (quarantined) | **4/4 (100.0%)** | **0.0%** |

> **Key Forensic Finding**: **100% of verified `L1` Source Data Excel fabrication hits (`2/2`) occurred on papers `WITH Bo Huang` as `last_author` (`27/27`, `16/16`)**. Independent OA Excel papers by Bo Huang's PhD mentor (`Zuo-Hua Feng`), Tongji colleagues (`Lei Jin`, `Xiu Nie`, `Hua-Feng Zhang`), senior co-author (`Xuetao Cao`), and US postdoc mentor (`Shu-Hsia Chen`) are **`100.0% CLEAN` (`0/` across all independent non-Bo-Huang papers)** — providing **zero evidence of upward mentor-to-mentee or lateral independent-lab transmission**.

---

## 2. Per-Hub Audit Statistics & Exact Clean Denominators

| Hub | Arm | Screened (W/No BH) | Excel Papers (W/No BH) | WBs | XMLs | `L1` (WITH BH) | `L1` (NO BH) | Clean Excel (NO BH) | PubMed Errata History |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Zuo-Hua Feng (冯作化)** | Arm1_HUST_Tongji_Mentors | 45 (14/31) | 1 (0/1) | 9 | 3 | **0** | **0** | 1/1 (100.0%) | 6 |
| **Gui-Mei Zhang (张桂梅)** | Arm1_HUST_Tongji_Mentors | 1 (0/1) | 0 (0/0) | 0 | 0 | **0** | **0** | 0/0 (N/A) | 3 |
| **Lei Jin (HUST Tongji, 47x shared)** | Arm1_HUST_Tongji_Mentors | 35 (19/16) | 4 (0/4) | 20 | 4 | **0** | **0** | 4/4 (100.0%) | 3 |
| **Xiu Nie (HUST Tongji, 24x shared)** | Arm1_HUST_Tongji_Mentors | 35 (16/19) | 1 (0/1) | 1 | 8 | **0** | **0** | 1/1 (100.0%) | 7 |
| **Jun Fan (HUST Tongji, 22x shared)** | Arm1_HUST_Tongji_Mentors | 35 (0/35) | 0 (0/0) | 0 | 5 | **0** | **0** | 0/0 (N/A) | 3 |
| **Ke Tang (HUST Tongji, 70x shared, non-C148)** | Arm1_HUST_Tongji_Mentors | 35 (31/4) | 9 (9/0) | 83 | 0 | **2** | **0** | 0/0 (N/A) | 15 |
| **Hua-Feng Zhang (HUST Tongji, 71x shared, non-C148)** | Arm1_HUST_Tongji_Mentors | 14 (7/7) | 1 (0/1) | 14 | 4 | **0** | **0** | 1/1 (100.0%) | 12 |
| **Jingwei Ma (HUST Tongji, 62x shared, non-C148)** | Arm1_HUST_Tongji_Mentors | 10 (2/8) | 0 (0/0) | 0 | 0 | **0** | **0** | 0/0 (N/A) | 10 |
| **Shu-Hsia Chen (Mount Sinai / Houston Methodist)** *(QUARANTINED)* | Arm2_US_Postdoc_Mentor_QUARANTINED | 54 (2/52) | 4 (0/4) | 13 | 0 | **0** | **0** | 4/4 (100.0%) | 1 |
| **Xuetao Cao (CAMS/PUMC/Nankai/SMMU, 18x shared)** | Arm3_Senior_Coauthors_CN | 45 (2/43) | 10 (0/10) | 41 | 7 | **0** | **0** | 10/10 (100.0%) | 0 |
| **Zhuo-Wei Hu (CAMS IMM, 19x shared, non-C131/C148)** | Arm3_Senior_Coauthors_CN | 35 (3/32) | 0 (0/0) | 0 | 1 | **0** | **0** | 0/0 (N/A) | 12 |
| **Yu-Ying Liu (CAMS IBMS, 40x shared, non-C148)** | Arm3_Senior_Coauthors_CN | 31 (20/11) | 0 (0/0) | 0 | 0 | **0** | **0** | 0/0 (N/A) | 0 |
| **Ning Wang (HUST Tongji, 12x shared)** | Arm3_Senior_Coauthors_CN | 35 (0/35) | 0 (0/0) | 0 | 0 | **0** | **0** | 0/0 (N/A) | 0 |

> *Note on `Gui-Mei Zhang (张桂梅)`*: `64/68` PubMed papers verified by strict `fore_matches()` (`3` errata flags); `63/64` overlap with `Zuo-Hua Feng (冯作化)`'s joint HUST Tongji publications and were deduplicated under `zuo_hua_feng` so zero papers are double-counted.

---

## 3. Verified `L1` Source Data Excel Findings (2 Unique Unretracted Papers, 0.0% FP)

| # | PMID | DOI | Year | Journal | Authors / Role | `with_bo_huang` | Workbook Meta | Evidence Summary (`<f>=0`) |
|---:|---|---|---:|---|---|---|---|---|
| 1 | `33432230` | `10.1038/s41590-020-00850-9` | 2021 | *Nature Immunology* | Bo Huang (last 27/27); first=Yuying Liu; Ke Tang (middle 17/27) | `True` | `LXY / admin (2020-11-15/16)` | Zero-formula (<f>=0) manual keyboard-walk fabrication and tail-locked shift across MOESM18 (figure 5h/5i) and MOESM10 (Figure 6g): mouse tumor-size entries show P11=1136.54321 (654321), P14=2039.65432 and P18=2639.65432 (exact +600.00000 shift preserving .65432), J9=1035.65421 / P9=823.65421 / U15=1365.65421 (3 distinct mice ending .65421), O13=1203.654 copied verbatim to Figure 6g W9=1203.654, plus 1687.654, 2790.654, 354.321, 823.654, 721.654, 1623.6541, 689.321, 1234.574. |
| 2 | `39261719` | `10.1038/s41556-024-01503-x` | 2024 | *Nature Cell Biology* | Bo Huang (last 16/16); first=Huafeng Zhang; Ke Tang (middle 15/16) | `True` | `zhang huafeng / zhang huafeng (2024-08-14)` | Zero-formula (<f>=0) systemic symmetric-midpoint triplicate synthesis ([M-d, M, M+d]): 122/1607 (7.59%) exact row-wise symmetric midpoints across ALL 8 Source Data workbooks (MOESM2 Fig 1b, MOESM3 Fig 2b, MOESM4 Fig 3a, MOESM5 Fig 4a, MOESM7 Fig 6b, MOESM10/11/12 Extended Data Figs); exact binomial p = 8.15e-35 vs generous 2.0% 2-dp rounding null. Matches the exact [M-d, M, M+d] signature seen in C131 Bo Huang L1 papers PMID 32286295 (39 hits) and PMID 31844113 (119 hits). |

---

## 4. Bo Huang PubMed Co-Authorship Network & Errata Landscape (`266` Verified Papers, `26` Errata/Update Flags)

Top recurring co-authors mined directly from Bo Huang's disambiguated PubMed corpus (2003–2026):
- **HUST Tongji Originating Lineage**: `Hua-Feng Zhang` (`71x`), `Ke Tang` (`70x`), `Jingwei Ma` (`62x`), `Lei Jin` (`47x`), `Xiu Nie` (`24x`), `Jun Fan` (`22x`), `Ning Wang` (`12x`).
- **CAMS / PUMC Lineage**: `Jiadi Lv` (`51x`), `Yu-Ying Liu` (`40x`), `Yi Zhang` (`35x`), `Yabo Zhou` (`35x`), `Zhuo-Wei Hu` (`19x`), `Xuetao Cao` (`18x`).

---

## 5. Explicitly Rejected False Positives (0.0% FP Gate)

- **`PMID 29712898`** (`zuo_hua_feng`): ChIP-seq genomic coordinates (chr20:60934567, chr8:123459329) & RNA-seq FPKM values; benign.
- **`PMID 40442320`** (`xiu_nie`): TMT_ROC.xls / PRM_ROC.xls / Gene_Protein_ROC.xls discrete k/261 ROC curve quantization; benign.
- **`PMID 39623050`** (`lei_jin`): matrix_all_submitted_predicted computational benchmark matrix (middle 38/99); benign.
- **`PMID 32367047`** (`hua_feng_zhang_r`): No midpoint/shift_tail_lock/multi-SEQ_KB on deep OOXML check; clean.
- **`PMID 38360940`** (`ke_tang_r`): No midpoint/shift_tail_lock/SEQ_KB on deep OOXML check; clean.
- **`PMID 41927796`** (`ke_tang_r`): No midpoint/shift_tail_lock/SEQ_KB on deep OOXML check; clean.
- **`PMID 42919905`** (`ke_tang_r`): Uniform MS/HPLC mass/time axis grid (delta=0.0036, delta=0.004456); benign.
- **`PMID 29230018`** (`ke_tang_r`): Only 4 scattered 2-dp coincidental midpoints across large sheet; conservatively rejected.
- **`PMID 37919525`** (`ke_tang_r`): 62/2431 (2.55%) row-triplets, p=0.0347 vs 2.0% null (not p<1e-10); conservatively rejected.
- **`PMID 31871320`** (`ke_tang_r`): 18/1896 (0.95%) row-triplets, p=1.00; shift hits on round-100 flow-cytometry counts; rejected.
- **`PMID 31110292`** (`ke_tang_r`): 0 row-triplets; 2 existing PubMed Errata (2021, 2026); rejected.
- **`PMID 38346956`** (`xuetao_cao`): Mixed integer remission counts ([1,0,2], [3,2,4]) + 11/381 (2.89%) 3-dp triplets; conservatively rejected.
- **`PMID 38114488/38287017`** (`xuetao_cao`): PMID 38287017 is Published Erratum for 38114488; random 5-digit substrings in 15-dp floats.
- **`PMID 39948411/40065170`** (`shu_hsia_chen`): Pure-US RNA-seq/DEGs/TableS19 massive float tables (60,800+ rows); benign substring noise.
- **`PMID 37474638/38693116/40604274/41261161/41540067`** (`purged_homonyms`): Purged non-Zuo-Hua Feng homonyms (Zunyong/Zhao/Zihao Feng) caught by strict fore_matches() gate.
