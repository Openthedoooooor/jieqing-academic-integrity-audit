**[简体中文](../../具体案例/黄斌_南方医科大学第三附属医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Bin Huang (Third Affiliated Hospital of Southern Medical University, Orthopedics): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0001-6295-6647` · **OpenAlex:** `A5087113049` · **Verified Affiliation:** Academy of Orthopedics / Department of Orthopedics, The Third Affiliated Hospital of Southern Medical University (SMU), Guangzhou, China (`黄斌`) · **Disambiguated Career Corpus:** **`26` verified primary papers** (`2014–2026`; **`46` unrelated homonyms purged**, including Nanfang Hospital urology Bin Huang) · **Last Updated:** 2026-12-24

> **At a Glance (`1` Independent Retraction + `4` Corrections across `3` Papers · `2` Net-New Uncorrected Independent Findings + `1` L2/L3 Reuse · Zero Double-Counting with Shared Lab):** Strict disambiguation across an extreme collision name places Bin Huang's `26` verified SMU Orthopedics papers into a sharp **role- and lab-overlap structure**: `22/26` (`84.6%`) are middle-author collaborations, with **`18/26` (`69.2%`)** co-authored with **[Xiaochun Bai](../Xiaochun_Bai_SMU/README.md)** and **`9/26` (`34.6%`)** with **[R113 Kai Li](../Kai_Li_SMU_3rd_Hosp/README.md)**. All shared-lab papers are cross-referenced explicitly and **never double-counted**:
> 1. **Official Notice Census (`1` Retraction + `4` Corrections across `3` Papers · `0` EOCs):**
>    - **`1` Retraction (non-Bai / non-Kai Li):** *Drug Des Devel Ther* 2019 (`PMC6689118`, `middle 3/7`) retracted `2023-03-28` (`10.2147/DDDT.S414031`) for Oil Red O image duplication (`Fig 4C Ctrl = Fig 6D OG+ICG-001`).
>    - **`4` Corrections across `3` papers:** *Nat Commun* 2016 (`first 1/17`, `2023-10-19` shifted-field image correction), *Bone Res* 2022 (`last 15/15`, `2023-07-20` micro-CT paste correction), and **two Author Corrections** on Seed #2 *Nat Aging* 2022 (`last 14/14`, Aug 2023 & Aug 2026).
> 2. **Modality I — Source Data Excel (`2` Shared Seeds + `2/2` Net-New OA Papers Clean):** Seed #1 *Nat Commun* 2026 (`PMC12909930`, `middle 14/16`, **shared w/ R113 Kai Li & Xiaochun Bai — do not double-count**) is confirmed live and uncorrected via AWS S3: `Supp Fig 10g` exhibits `row_shift = -2` copying across both `IL-36Ra fl/fl` and `cKO` with **`9/12` pairs showing 9-decimal-place precision truncation** (`<f>=0`). Seed #2 *Nat Aging* 2022 (`last 14/14`, **shared**) remains master-ledger verified (`Fig 5o` vs `Fig 5j` tail lock); live `www.nature.com` HTTP 503 prevented checking whether the Aug 2026 Author Correction replaced the workbook (transparently noted, no bypass). Both **`2/2` net-new legal OA Excel papers (`7` workbooks)** audited **CLEAN** (`5` ProteinPilot iTRAQ/float32 false positives rejected).
> 3. **Modality II — Oligo BLAST, ICLAC v14 & Math (`1` Net-New `L1` Paper · `0` ICLAC · `0` Math Errors):** *Drug Des Devel Ther* 2015 (`PMC4572734`, **fairly attributed `middle 8/12`**) carries net-new **`BH-SMU-M2-001`**: Table 1 Row 2 claimed mouse `Alpl` primers hit mouse `Sox9` (`20/20 nt`, exact `157 bp` amplicon), and Row 5 claimed mouse `Col1α1` primers hit human `COL1A1` (`20/20 nt`, exact `170 bp`, zero mouse hit on reverse primer). Shared *Bone Res* 2024 (`PMC11374990`, `13/16`) is cross-referenced to [R113 Kai Li](../Kai_Li_SMU_3rd_Hosp/README.md) without double-counting (**zero patient PII reproduced**). `6/8` oligo-bearing papers clean; `0` ICLAC v14 (`608` entries) and `0` `statcheck` alerts.
> 4. **Modality III — Legal OA Image Forensics (`15` Papers / `720` Panels · `1` Net-New `L1` + `1` Net-New `L2/L3`):**
>    - **`BH-M3-01` (🔴 Priority Investigation / Uncorrected `L1`, `middle 11/12`):** *Cancer Med* 2019 (`PMC6382712`) `Fig 2F` HOS `0h` wound-healing assay: `up-ctrl` vs `sh-RNA2` shifted duplication (**`158` SIFT inliers**, pixel-identical cell monolayers and scratch debris in 4× Inferno diffmap, cropped scale bar).
>    - **`BH-M3-02` (🟠 Qualified / Uncorrected `L2/L3`, `middle 7/10`):** *Clin Interv Aging* 2020 (`PMC7381095`) undisclosed `Sham` TRAP micrograph reuse across `Fig 1C` (captioned **distal femur**) and `Fig 4A` (captioned **tibia sections**, `37` SIFT inliers).
>    - Remaining **`13/15` OA image papers clean** (including Seed #1 `PMC12909930`).

![Bin Huang Full-Career Three-Modality Audit Profile](figures/career_audit_overview_en.png)

---

## 1. Extreme Homonym Firewall, Shared-Lab Overlap & Official Notices

Because **"Bin Huang" (`黄斌`)** is an ultra-common Chinese name, **no unfiltered name query was used**. Every candidate record was anchored strictly on **ORCID `0000-0001-6295-6647`**, **OpenAlex `A5087113049`** (profile confirmed `works_count=76`; `/works` endpoint returned HTTP 429 on shared IP), and verbatim affiliation to **Academy of Orthopedics / The Third Affiliated Hospital of Southern Medical University (SMU)**.

### A. Disambiguated Career Corpus & Role Breakdown (`n = 26`)

| Metric | Count | Notes |
|---|---:|---|
| Candidate PMIDs EFetched & inspected | `76` | Verified individually via PubMed EFetch XML |
| **Purged homonyms** | **`46`** | Unrelated departments/institutions, incl. Nanfang Hospital urology/prostate cancer Bin Huang |
| **Verified primary career papers (`2014–2026`)** | **`26`** | Era: `pre-2019` **`12`** · `2019–2022` **`11`** · `2023–2026` **`3`** |
| Valid `PMCID` / ORCID-linked papers | `16` / `9` | Legal OA coverage: `16/26 = 61.5%` |
| **Authorship roles** | `middle`: **`22`** (`84.6%`)<br>`first`: **`2`** (`7.7%`)<br>`last/corr`: **`2`** (`7.7%`) | First: `PMID: 27966526`, `26241748`<br>Last/corr: `PMID: 37118283`, `35256591` |
| **Shared-lab overlap (non-double-counting)** | Xiaochun Bai: **`18/26` (`69.2%`)**<br>R113 Kai Li: **`9/26` (`34.6%`)**<br>Both Bai & Kai Li: **`9/26` (`34.6%`)** | Non-Bai / non-Kai Li independent papers: `8/26` (`30.8%`) |

### B. Official Notice Census (`🔵 Existing Journal Notice`: `1` Retraction + `4` Corrections across `3` Papers)

Cross-verified via PubMed XML and live Crossref notices (`0` Expressions of Concern):

| Status | Journal (Year) · PMID / DOI | Bin Huang Role | Shared Bai / Kai Li | Official Notice & Date | Summary |
|---|---|---|:---:|---|---|
| **🔵 Retraction** | *Drug Des Devel Ther* (2019)<br>`31496649` · `10.2147/dddt.s208458` | `middle (3/7)` | **No / No** | `10.2147/DDDT.S414031`<br>`PMC10066626` · `2023-03-28` | Duplicated **Oil Red O** image (`Fig 4C Ctrl` = `Fig 6D OG+ICG-001`). Authors cooperated but could not explain duplication; agreed to retract. |
| **🔵 Author Correction ×2** | *Nature Aging* (2022) *(Seed #2)*<br>`37118283` · `10.1038/s43587-022-00285-x` | **`last/corr (14/14)`** | **Yes / Yes** | #1 `s43587-023-00458-2` (`2023-06-26`)<br>#2 `s43587-026-01199-8` (`2026-07-28`) | *Nat Aging* `2023;3(8):1037` and `2026;6(8):1735`. Live `www.nature.com` HTTP 503 prevented checking Aug 2026 notice text/workbook. |
| **🔵 Correction ×1** | *Bone Research* (2022)<br>`35256591` · `10.1038/s41413-022-00204-1` | **`last/corr (15/15)`** | **Yes / Yes** | `10.1038/s41413-023-00276-7`<br>`PMC10359267` · `2023-07-20` | *Bone Res* `2023;11(1):38`; corrected mistakenly pasted micro-CT images (`Fig 1a, 6k, 2d, 3b`) plus axis/label errors. |
| **🔵 Author Correction ×1** | *Nature Communications* (2016)<br>`27966526` · `10.1038/ncomms13885` | **`first (1/17)`** | **Yes / No** | `10.1038/s41467-023-42299-y`<br>`PMC10587127` · `2023-10-19` | Corrected **shifted-field image duplications** in `Fig 5b` (`ΔR` = shifted `ΔT+Ab`; `ΔR+Cxcl9` = shifted `ΔT`), `Fig 7a` (`Cxcl9+VEGF` = shifted `VEGF` from `Fig 6a`), and `Supp Fig 8a` (`Cxcl9+NBI` = shifted `Cxcl9`). |

### C. Key Career Ledger & Cross-Dossier De-Duplication Matrix

| Year | Journal | PMID / PMCID | Role | Shared Bai / Kai Li | M1 Excel | M2 BLAST/XML | M3 OA Images | Notice / Cross-Reference |
|---:|---|---|---|:---:|---|---|---|---|
| 2026 | *Nat Commun* | `41530151` / `PMC12909930` | `middle (14/16)` | Yes / Yes | **🔴 Seed #1 (Live Uncorr.)** | Clean (0 oligos) | Clean | Cross-ref [Kai Li](../Kai_Li_SMU_3rd_Hosp/README.md) & [Xiaochun Bai](../Xiaochun_Bai_SMU/README.md) (no dbl-cnt) |
| 2024 | *Nat Commun* | `39389988` / `PMC11466963` | `middle (14/16)` | No / No | **Clean (4 WBs)** | Clean | Clean | Independent paper |
| 2024 | *Bone Res* | `39231936` / `PMC11374990` | `middle (13/16)` | Yes / Yes | **Clean (3 WBs; 5 FP rej.)** | **🟠 Shared `m-Sox9→Dcn`** | Clean | Cross-ref [R113 Kai Li](../Kai_Li_SMU_3rd_Hosp/README.md) (no dbl-cnt; 0 PII) |
| 2022 | *Nat Aging* | `37118283` / non-OA | **`last (14/14)`** | Yes / Yes | **🔴 Seed #2 (HTTP 503)** | Non-OA | Non-OA | **🔵 2× Author Corrections** (Aug 2023 & Aug 2026) |
| 2022 | *Bone Res* | `35256591` / `PMC8901653` | **`last (15/15)`** | Yes / Yes | HTTP 503 | Clean | Clean | **🔵 1× Correction** (`2023-07-20`) |
| 2020 | *Clin Interv Aging* | `32764906` / `PMC7381095` | `middle (7/10)` | No / No | No `.xlsx` | Clean | **🟠 New L2/L3** | **`BH-M3-02`** uncorrected |
| 2019 | *Drug Des Devel Ther* | `31496649` / `PMC6689118` | `middle (3/7)` | No / No | No `.xlsx` | Retr. (excl.) | No S3 figs | **🔵 Retracted** (`2023-03-28`) |
| 2019 | *Cancer Med* | `30652414` / `PMC6382712` | `middle (11/12)` | No / No | No `.xlsx` | Clean | **🔴 New L1** | **`BH-M3-01`** uncorrected |
| 2016 | *Nat Commun* | `27966526` / `PMC5171795` | **`first (1/17)`** | Yes / No | HTTP 503 | Clean | Clean | **🔵 1× Author Correction** (`2023-10-19`) |
| 2015 | *Drug Des Devel Ther* | `26392752` / `PMC4572734` | `middle (8/12)` | No / No | No `.xlsx` | **🔴 New L1** | Clean | **`BH-SMU-M2-001`** uncorrected |

---

## 2. Modality I: Source Data Excel Forensics (`2` Shared Seeds + `2/2` Net-New OA Papers Clean)

### A. Seed #1 — *Nat Commun* 2026 (`PMC12909930`, Live Confirmed Uncorrected `L1` · Do Not Double-Count)

- **Origin & Formula Audit:** Downloaded live from AWS S3 `pmc-oa-opendata` (`41467_2026_68399_MOESM4_ESM.xlsx`, 6.7 MB, 19 sheets); **`workbook_total_formulas = 0`**, target range formulas **`0`**.
- **Mechanism (`Supplementary Figure 10`, header: `von Fery assay Paw withdrawal threshold (0-4)`):**
  - Across **both** `OA-8 week IL-36Ra fl/fl` (`Q8:Q13 → R6:R11`) and `OA-8 week IL-36Ra cKO` (`T8:T13 → U6:U11`), **`6/8` mice** in `sh IL-36R (i.a)` are shifted-up (`row_shift = -2`) copies of `mIL-36Ra (i.a)` (**`12/16` mice** across two non-adjacent blocks; extra rows `R12:R13` & `U12:U13` carry distinct values, ruling out whole-column paste).
  - **Digital fingerprint:** **`9/12` copied pairs show 9-decimal-place precision truncation** between 16-digit float source cells (e.g., `Q8 = 2.2266666666666666`) and truncated destinations (`R6 = 2.2266666669999999`; `Q10 = 1.4433333333333334` vs `R8 = 1.443333333`; `T13 = 1.2633333333333334` vs `U11 = 1.2633333330000001`).
- **Attribution:** Shared with [R113 Kai Li (last+corr)](../Kai_Li_SMU_3rd_Hosp/README.md) and [Xiaochun Bai](../Xiaochun_Bai_SMU/README.md); Bin Huang is middle author (`14/16`). **Do not double-count.**

### B. Seed #2 — *Nat Aging* 2022 (`10.1038/s43587-022-00285-x`, `last 14/14` · Transparent HTTP 503 Caveat)

- **Master-Ledger Status (`🔴 Priority Investigation`):** All **`18/18`** P1NP ELISA values (`Fig 5o E6:G11`, ng/ml) are derived from bone-marrow Csta ELISA (`Fig 5j E6:G11`, μg/ml) by prepending integer/tenths digits while preserving 3–4 decimal tails.
- **Live Re-Check Limitation:** No PMC OA copy exists, and `www.nature.com` returned **`HTTP 503 Backend is unhealthy`** (affecting 5 older/subscription Nature Portfolio DOIs in total). Consequently, we could **not** verify live whether the **2026-07-28 Author Correction (`10.1038/s43587-026-01199-8`)** replaced the Fig 5o Source Data workbook. No paywall or anti-bot bypass was attempted.

### C. Net-New Legal OA Source Data Workbooks (`2/2` Papers · `7/7` Workbooks Clean)

| Paper (DOI / PMCID) | Workbooks & Formulas | Raw Hits | Verdict |
|---|---|---:|---|
| *Nat Commun* 2024 (`PMC11466963`, `10.1038/s41467-024-53119-2`) | `4` (`MOESM6` + `Supp Data 1–3`, `18` sheets, `<f>=0`) | `0` | **CLEAN** |
| *Bone Res* 2024 (`PMC11374990`, `10.1038/s41413-024-00357-1`) | `3` (`MOESM4/5/6`, `7` sheets; `MOESM4` `<f>=2118` in `All proteins`, target range `<f>=0`) | `5` | **CLEAN after FP rejection:** `3` `All proteins` hits = IEEE-754 float32 rounding / pigeonhole collisions across 2,084–2,092 rows; `2` `1.5-fold changed proteins` hits = **ProteinPilot iTRAQ/TMT `0.004`-log10 quantization grid** (e.g., $10^{0.096} = 1.247383$, $10^{0.116} = 1.306171$). |

---

## 3. Modality II: Primer/sgRNA BLAST, ICLAC v14 & Statistical Consistency

After strict homonym filtering (`47` raw candidates, `16` purged), **`15/15` active OA PMC JATS XMLs** and **`10` ESM files** were retrieved legally from AWS S3 `pmc-oa-opendata`, auditing **`8` oligo-bearing papers** (`65` structured rows / `61` unique seqs + `35` extra raw `[ACGT]{16,35}` XML sequences) via `blastn-short`.

### A. Net-New Uncorrected `L1` Finding (`BH-SMU-M2-001` · Fairly Attributed `middle 8/12`)

- **Paper:** *Regulation of bone formation by baicalein via the mTORC1 pathway.* (*Drug Des Devel Ther* 2015; `PMC4572734`, `PMID: 26392752`, `10.2147/dddt.s81578`; live Crossref `updated-by: []` — **UNRETRACTED**).
- **Location:** Main-text JATS XML **Table 1** (*"Primer sequences used in RT-PCR and quantitative PCR"*).

| Row & Declared Target | Reported Sequences (5′→3′) | Actual `blastn-short` Match | Amplicon (Actual / Reported) | Defect Type |
|---|---|---|---|---|
| **Row 2 · `ALP`**<br>(cited mouse `Alpl` `XM_006538500.1`) | F: `TCCCCGCAACAGATCTCCTA`<br>R: `AGGTGGAGTAGAGCCCTGAG` | Mouse **`Sox9`** (`ENSMUST00000000579`)<br>F: `1595–1614 (+)` **`20/20 nt, 0 mm`**<br>R: `1751–1732 (-)` **`20/20 nt, 0 mm`** | **`157 bp` / `157 bp`** (exact) | **Wrong target gene** (zero hit to `Alpl`) |
| **Row 5 · `Col1α1`**<br>(cited human `COL1A1` `NM_000088.3`) | F: `AGTGGTTTGGATGGTGCCAA`<br>R: `GCACCATCATTTCCACGAGC` | Human **`COL1A1`** (`ENST00000225964.10`)<br>F: `929–948 (+)` **`20/20 nt, 0 mm`** (mouse-conserved)<br>R: `1098–1079 (-)` **`20/20 nt, 0 mm`** (**no mouse hit**) | **`170 bp` / `170 bp`** (exact) | **Species mismatch** (human primers in mouse MC3T3-E1 / OVX study) |

*Additional hygiene note:* Row 1 (`GAPDH`) cites *Rattus norvegicus* `Gapdh` accession `NM_017008.4` in a mouse study (rat RefSeq not locally indexed). Because Bin Huang is a **middle co-author (`8/12`)**, attribution remains strictly proportionate.

### B. Cross-Referenced Shared Findings & Cleared Checks

- **Cross-Reference (Do Not Double-Count):** *Bone Res* 2024 (`PMC11374990`, Bin Huang `13/16`) Supp. Table S5 `m-Sox9 → Dcn` duplication and Supp. Table S4 clinical de-identification note are audited under **[R113 Kai Li](../Kai_Li_SMU_3rd_Hosp/README.md)**; **zero patient PII is copied or reproduced here**.
- **Clean Oligo Papers:** `6/8` oligo-bearing papers clean (`PMC4524707`, `PMC5171795`, `PMC6382712`, `PMC6544986`, `PMC7381095`, `PMC8901653`; Seed #1 `PMC12909930` also carried 0 oligos).
- **`ICLAC v14` (`608` entries) & `statcheck`:** **`0` verified hits**. Two raw string hits (`DAPT` gamma-secretase inhibitor in `PMC4524707`; author citation surname `Yamada` in `PMC9510634`) were cleanly rejected as benign false positives.

---

## 4. Modality III: Legal OA Image Forensics (`15` Papers / `720` Panels)

From public AWS S3 `pmc-oa-opendata`, **`15/16` OA targets** were harvested (`PMC6689118`, retracted in 2023, had only 3 non-figure metadata keys in S3), yielding **`134` native figures** and **`720` segmented sub-panels** (`694` feature-extracted). Two-stage CV screening (`18,315` intra-paper pairs; `240,471` cross-paper Stage-1 pairs, `350` Stage-2 checked) rejected `34` false positives (axis/text templates, distinct fluorescence channels, flow-cytometry plots, bar charts, magnification inset) and confirmed **`2` uncorrected new findings**, with the remaining **`13/15` OA papers clean** (including Seed #1 `PMC12909930`).

### A. `BH-M3-01` — 🔴 Priority Investigation / Uncorrected `L1`: *Cancer Med* 2019 `Fig 2F` `0h` Shifted Duplication (`middle 11/12`)

- **Paper:** *Long noncoding RNA DNAJC3-AS1 promotes osteosarcoma progression via its sense-cognate gene DNAJC3.* (*Cancer Med* 2019; `PMC6382712`, `PMID: 30652414`, `10.1002/cam4.1955`; live PubMed & Crossref: **uncorrected / unretracted**).
- **Location:** **Figure 2F** (`CAM4-8-761-s002.tif`, native `4961×2411`, HOS wound-healing `0h` row) — **`up-ctrl` (0h)** (`x=12, y=1323`) vs **`sh-RNA2` (0h)** (`x=1827, y=1323`).
- **Verification:** Two distinct experimental conditions (overexpression control vs knockdown `sh-RNA2`) display **pixel-identical cell monolayers and floating scratch debris** in the 4× Inferno diffmap (pure dark purple/black across both cell margins; **`158` SIFT inliers**, `hp_ncc = 0.382`). Only the slightly shifted black vertical scratch lines and the cropped-out scale bar light up bright orange.

![PMC6382712 Fig 2F up-ctrl 0h vs sh-RNA2 0h shifted duplication plate](figures/PMC6382712_Fig2F_wound_clone.jpg)

### B. `BH-M3-02` — 🟠 Qualified / Uncorrected `L2/L3`: *Clin Interv Aging* 2020 Undisclosed `Sham` Reuse with Femur-vs-Tibia Caption Mismatch (`middle 7/10`)

- **Paper:** *Increased Osteoblastic Cxcl9 Contributes to the Uncoupled Bone Formation and Resorption in Postmenopausal Osteoporosis.* (*Clin Interv Aging* 2020; `PMC7381095`, `PMID: 32764906`, `10.2147/cia.s254885`; live PubMed & Crossref: **uncorrected / unretracted**).
- **Location:** **Figure 1C `Sham`** (caption: *"TRAP staining of **distal femur** from Sham and OVX mice"*) vs **Figure 4A `Sham`** (caption: *"TRAP staining of **tibia sections** from OVX mice..."*).
- **Verification:** Exact same representative `Sham` micrograph reused with a wider left marrow crop in Fig 4A (**`37` SIFT inliers**, `hp_ncc = 0.805`, `raw_ncc = 0.694`). Quantitative bar charts Fig 1D and Fig 4B share the same `Sham` value (~15.5 N.OC/B.Pm), so this reflects **undisclosed reuse of a shared control image combined with an inconsistent anatomical-site caption** (femur vs tibia). `OVX` (Fig 1C) and `OVX+Veh` (Fig 4A) are distinct images.

---

## 5. Fair Attribution, Privacy Hygiene & Limitations

1. **Proportionate Middle-Author Attribution:** All three newly identified uncorrected findings — `BH-SMU-M2-001` (`middle 8/12`), `BH-M3-01` (`middle 11/12`), and `BH-M3-02` (`middle 7/10`) — occurred in multi-author collaborations where Bin Huang served as a **middle co-author**. No finding should be attributed individually to a single middle author without raw-data provenance review.
2. **Zero Double-Counting:** Shared-lab overlap with [Xiaochun Bai](../Xiaochun_Bai_SMU/README.md) (`18/26`) and [R113 Kai Li](../Kai_Li_SMU_3rd_Hosp/README.md) (`9/26`) is disclosed explicitly; `PMC12909930` (Seed #1), `PMC11374990` (`m-Sox9→Dcn`), and *Nat Aging* 2022 (Seed #2) are cross-referenced without double-counting.
3. **Legal Access & Privacy Hygiene:** All screening used sanctioned public sources (AWS S3 `pmc-oa-opendata`, ORCID, EuropePMC, Crossref). Five Nature Portfolio DOIs returning `HTTP 503` are documented transparently with zero bypass attempts. Automated QA verified **zero local/server paths, zero raw email addresses, zero patient PII, and zero non-author metadata usernames**.

---

**Related Dossiers:** [R113 Kai Li (SMU 3rd Hosp)](../Kai_Li_SMU_3rd_Hosp/README.md) · [Xiaochun Bai (SMU)](../Xiaochun_Bai_SMU/README.md) · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)
