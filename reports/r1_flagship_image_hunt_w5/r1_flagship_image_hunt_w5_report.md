# R1 Flagship Image Hunt — Wave-5 Audit Report

**Audit Date:** 2026-12-20  
**Compute Host:** R1 (`<REMOTE_HOST>:<R1_PORT>`, max 8 threads; raw files kept on server)  
**Zero-Overlap Verification:** `true` — strictly excluded **`7,361`** unique prior audited papers (Waves 1–4 `80 + 122 + 204 + 574`, local GPU/report runs `2,986`, `cpu_hunter_agent17` `370`, `c47_image` `234`, `subpanel_w4/w5/w6` `225 / 5,261 / 3,000`) plus **`114,572` Retraction Watch DOIs** and **`63,935` Retraction Watch PMIDs**.  
**Master L1 Ledger Deduplication:** Zero overlap on image hits against `live_unique_l1_papers_master.csv`. *(Cross-modality note: `PMC11409972` / `PMID 39292786` already exists in the master ledger under Source Data Excel `exact_block_copy`; its low-res image alert `W5_194` was rejected/held and NOT counted as an image hit.)*

---

## 1. Executive Summary & Clean Denominators

| Cohort / Subpool | New Papers Audited | Figures Scanned | Pairs Checked | New `L1` | New `L2` | Erratum-Patched Recalls (Segregated) | Clean (no new L1/L2) | Clean (no new L1) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Subpool A** (`pku_hsc_xian_wang` & homonyms)* | 50 | 400 | 1,023,069 | **1** | **1** | 0 | 48/50 (96.0%) | 49/50 (98.0%) |
| **Subpool B** (8 labs × 10 papers, C87–C105) | 80 | 594 | *(in main)* | **0** | **0** | 0 | 80/80 (100.0%) | 80/80 (100.0%) |
| **Subpool C** (`half_patched_erratum_w5`: *Nat Commun* 22, *Mol Cancer* 20, *Theranostics* 16, *STTT* 7) | 65 | 471 | *(in main)* | **2** | **1** | 3 | 62/65 (95.4%) | 63/65 (96.9%) |
| **TOTAL (Wave-5 New)** | **195** | **1,465** | **3,255,147** | **3** | **2** | **3** | **190/195 (97.4%)** | **192/195 (98.5%)** |

*\*Excludes 1 anchor paper from the new Subpool A denominator. Main B+C checked `2,232,078` pairs across `145` papers (`1,065` figures).*

> **Key Takeaway:** Consistent with the Pre- vs Post-Proofig Migration Law, the **80 recent/flagship papers across 8 C87–C105 labs (Subpool B)** yielded **`0/80` new image L1/L2 findings (`100.0%` CLEAN)**, whereas **`Half-Patched Erratum` targeting (Subpool C)** yielded **2 brand-new uncorrected `L1` duplications + 1 conservative `L2`**, and the **PKU HSC targeted escalation (Subpool A)** yielded **1 new `L1` transpose duplication in *Redox Biology* (2026)** from the exact same PI pair (`Juan Feng*`, `Xian Wang*`) flagged in Wave-4 *STTT* `PMC10008839`!

---

## 2. Verified NEW `L1` Findings (3 Papers — 0.0% FP, Unretracted & Uncorrected)

### W5-L1-01 — `PMC13264288` (*Redox Biology* 2026)
- **Identifiers:** PMID `42251786` | DOI `10.1016/j.redox.2026.104250`
- **Subpool / Attribution:** Subpool A — Peking University Health Science Center, Dept. of Physiology (Lulu Han, Xing Du, **Juan Feng\***, **Xian Wang\***; NSFC `82070462` — same PI pair as Wave-4 *STTT* `PMC10008839`).
- **Live PubMed Status:** Unretracted, 0 Errata.
- **Defect:** **Fig. 4G `Fenofibrate 0 μM` vs `Fenofibrate 5 μM`** — exact **transpose (90° rotation + flip)** duplication of the same fluorescent platelet field (`inliers=164/172 = 95.3%`, `reproj_err=0.48 px`, `Green-NCC=0.9573`, `RGB-NCC=0.9569`, `overlap=91.2%`, `residual angle=-0.07°`). Paired with quantitative bar+dot plot claiming a distinct shift in platelet area (`PLT Aera`) between 0 μM and 5 μM.
- **Evidence Plate:** [L1_01_PMC13264288_RedoxBiol2026_JuanFeng_XianWang_Fig4G_0uM_vs_5uM_AntiTranspose.jpg](evidence/L1_01_PMC13264288_RedoxBiol2026_JuanFeng_XianWang_Fig4G_0uM_vs_5uM_AntiTranspose.jpg)

### W5-L1-02 — `PMC10564720` (*Signal Transduction and Targeted Therapy* 2023) — Half-Patched Erratum
- **Identifiers:** PMID `37816708` | DOI `10.1038/s41392-023-01634-x`
- **Subpool / Attribution:** Subpool C — Capital Medical University, Beijing (Xia Xu, Tao Yu, ..., **Ke Huang\***, **Zhihua Chen\***, **Chen Wang\***; NSFC `81970036`).
- **Live PubMed Status:** Unretracted. Prior Erratum **`PMC10682371`** (`PMID 38012133`, Nov 2023) **only fixed `Fig. 5f` (`Fig. 7a` pasted into `5f`) and added a frame around `Fig. 7e`**.
- **Defect:** **Fig. 1b `Control` (VB elastase staining, PBS-treated healthy lung)** vs **Fig. 5a `Anti-IL5` (VB staining, PPE + anti-IL-5 mAb treated lung)** — exact same pulmonary alveolar histological field (`inliers=198/200 = 99.0%`, `det=0.997`, `HP-NCC=0.932`, `OV-NCC=0.988`) with a shifted/expanded crop box. Completely missed by the Nov 2023 erratum.
- **Evidence Plate:** [L1_02_PMC10564720_STTT2023_HalfPatched_Fig1bControl_vs_Fig5aAntiIL5.jpg](evidence/L1_02_PMC10564720_STTT2023_HalfPatched_Fig1bControl_vs_Fig5aAntiIL5.jpg)

### W5-L1-03 — `PMC6531301` (*Theranostics* 2019) — Half-Patched Erratum
- **Identifiers:** PMID `31149039` | DOI `10.7150/thno.30726`
- **Subpool / Attribution:** Subpool C — Shanghai Tongji Hospital, Tongji University School of Medicine (Ping Ji, ..., **Dong Li\***, **Zujun Sun\***).
- **Live PubMed Status:** Unretracted. Prior Erratum **`PMC10334840`** (`PMID 37441606`, 2023) **only disclosed and corrected `Ki-67` (bottom row of Fig. 6A: `10 μg LL-37` vs `10 μg LL-37 + XAV939`)** — segregated below as `ground_truth_recall` (`W5_160`).
- **Defect (`W5_198`):** Right above the disclosed `Ki-67` row, in the **`PCNA` IHC row (middle row of Fig. 6A)**, **`XAV939` alone (col 2)** and **`5 μg LL-37 + XAV939` (col 5)** share an exact overlapping IHC tissue region (`inliers=46/47 = 97.9%`, `det=1.026`, `HP-NCC=0.925`, `OV-NCC=0.956`) across two distinct treatment groups. Not disclosed in the 2023 erratum text.
- **Evidence Plate:** [L1_03_PMC6531301_Theranostics2019_HalfPatched_Fig6A_PCNA_XAV939_vs_LL37_XAV939.jpg](evidence/L1_03_PMC6531301_Theranostics2019_HalfPatched_Fig6A_PCNA_XAV939_vs_LL37_XAV939.jpg)

---

## 3. Verified NEW `L2` Findings (2 Papers — Conservative Same-Condition Reuse)

### W5-L2-01 — `PMC10847917` (*Heliyon* 2024)
- **Identifiers:** PMID `38327434` | DOI `10.1016/j.heliyon.2024.e25458`
- **Subpool / Attribution:** Subpool A — Guizhou Medical University (**Liming Gui\***; co-author Xian Wang is a **HOMONYM, NOT PKU HSC!**).
- **Live PubMed Status:** Unretracted, 0 Errata.
- **Defect:** **Fig. 2C `Control` vs Fig. 6H `Control`** — undisclosed shifted/zoomed (`1.09×`) overlap of the exact same Oil Red O slide (`inliers=477/487 = 97.9%`, `det=1.185`, `err=0.30 px`, `overlap=26.6%`, `RGB-NCC=0.9822`). Same nominal condition (`Control` vs `Control`), hence conservatively graded **`L2`**.
- **Evidence Plate:** [L2_01_PMC10847917_Heliyon2024_GuizhouHomonym_Fig2C_vs_Fig6H_Control_ORO_Overlap.jpg](evidence/L2_01_PMC10847917_Heliyon2024_GuizhouHomonym_Fig2C_vs_Fig6H_Control_ORO_Overlap.jpg)

### W5-L2-02 — `PMC7738876` (*Theranostics* 2021) — Half-Patched Erratum
- **Identifiers:** PMID `33391521` | DOI `10.7150/thno.44364`
- **Subpool / Attribution:** Subpool C — Zhongshan School of Medicine, Sun Yat-sen University, Guangzhou (Chun-Lin Mai, ..., **Li-Jun Zhou\***).
- **Live PubMed Status:** Unretracted. Prior Erratum **`PMC10750265`** (`PMID 38149300`, 2023) **only fixed `Fig. 7E` (GFAP)**.
- **Defect (`W5_103`):** **Fig. 2C `Sh` (`CD68/PECAM-1/DAPI`, magenta `PECAM-1`)** vs **Fig. 6I `Sh` (`CXCL12/PECAM-1`, green `PECAM-1`)** — undisclosed cross-figure reuse of the exact same `Sh` (Sham) hippocampal endothelial vascular field (recolored magenta → green, cropped/zoomed; `inliers=35/37 = 94.6%`, `det=1.936`, `HP-NCC=0.783`, `OV-NCC=0.8927`). Because BOTH panels are nominally **`Sh` (Sham)**, conservatively graded **`L2`** (NOT `L1`).
- **Evidence Plate:** [L2_02_PMC7738876_Theranostics2021_HalfPatched_Fig2C_vs_Fig6I_Sh_PECAM1.jpg](evidence/L2_02_PMC7738876_Theranostics2021_HalfPatched_Fig2C_vs_Fig6I_Sh_PECAM1.jpg)

---

## 4. Segregated Erratum-Already-Patched Recalls (NOT Counted as New Hits)

| PMCID | Journal (Year) | Alert ID | Prior Erratum | Status |
|---|---|---|---|---|
| `PMC8638185` | *Molecular Cancer* (2021) | `W5_123` / `W5_127` | `PMC12924337` (Feb 2026) | `ground_truth_recall` — Erratum fixed `Fig. 6B` DAPI+merge reuse. |
| `PMC6531301` | *Theranostics* (2019) | `W5_160` | `PMC10334840` (2023) | `ground_truth_recall` — Erratum fixed `Fig. 6A Ki-67` row. *(Separate `PCNA` `W5_198` IS counted as `W5-L1-03`.)* |
| `PMC9434883` | *Molecular Cancer* (2022) | `W5_063` | `PMC10591373` (Oct 2023) | `erratum_patched_partial_recall` — `Fig. 4J` C4-2 `sh-nc` Invasion matched `Fig. 5M` C4-2 `sh-nc` Migration (`108/108`), but erratum explicitly replaced `Fig. 4J` C4-2 images. |

---

## 5. Cleanly Rejected / Benign CV False Positives

- **`PMC7265647`** (*Mol Cancer* 2020, `W5_094`): FlowJo quadrant overlay artifact (`5.23% / 92.56%` vs `6.20% / 91.50%` — distinct dots & percentages).
- **`PMC11409972`** (*Sci Adv* 2024, `W5_194`): `Fig. 4E` `IB: ACSL6` (`111×42` HTML strip) — insufficient resolution for pixel-exact cloning claim beyond uniform loading-band appearance; held/rejected on image. *(Already in `live_unique_l1_papers_master.csv` under Source Data Excel `exact_block_copy`.)*
- **`PMC8568048`** (*Front Cell Dev Biol* 2021, `W5_234`): `Fig. 3F` vs `Fig. 3B` `Gapdh` — header-text match (`WT / Arg506*/Arg506*`) with visibly shifted lane heights.
- **`PMC12678686`** (*JIPB* 2025, `W5_075`): Captionless `JIPB-67-3167-g006.jpg` duplicate XML export of `Figure 3`.

---

## 6. Per-Hub Clean Denominators

See [per_hub_stats.csv](per_hub_stats.csv) for exact per-lab breakdowns across all 8 Subpool B hubs (`10` papers each, `80/80 = 100.0%` CLEAN), Subpool A (`48/50 = 96.0%` CLEAN), and Subpool C (`62/65 = 95.4%` free of new `L1`/`L2`).
