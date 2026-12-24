# Rank 75 — Wei Li (李卫) Career Disambiguation, Official Notices & Legal OA Source Data Excel Forensics

- **ORCID**: `0000-0002-6235-0749`
- **Canonical Identity**: **Wei Li (李卫)** — Institute of Reproductive Health and Perinatology, Guangzhou Women and Children's Medical Center (GWCMC), Guangzhou Medical University (2021–present); previously PI at State Key Laboratory of Stem Cell and Reproductive Biology, **Institute of Zoology, Chinese Academy of Sciences (IOZ CAS, 2009–2021)**; PostDoc at NIDDK (2005–2009) & Tsinghua University (2003–2005); Education at Lanzhou University (1994).
- **Email anchor (redacted)**: `[REDACTED_EMAIL]`
- **Audit date (UTC)**: `2026-12-24`

> **CRITICAL HOMONYM RESOLUTION**: Both prompt seeds (`10.1038/s41467-021-25227-w`, `10.1083/jcb.202108015`) explicitly carry ORCID `0000-0002-6235-0749` (**Wei Li / 李卫**, meiosis/spermatogenesis/autophagy/ubiquitin/cilia; ex-IOZ CAS, now GWCMC). The prompt header conflated this researcher with a **same-institute homonym** (**Wei Li / 李伟**, `[REDACTED_EMAIL]`, haploid ESCs/CRISPR/synthetic reproduction, Qi Zhou lab at IOZ CAS SKL of Stem Cell & Reproductive Biology). We strictly anchored on ORCID `0000-0002-6235-0749` + `[REDACTED_EMAIL]` and purged **all** IOZ `李伟` homonyms and unrelated GWCMC `Wei Li` pediatric/public-health homonyms.

---

## 1. Career Disambiguation Denominators

- **OpenAlex warning**:
  - `A5100318238` (HTTP 200, `works_count=366`) severely conflates 14+ unrelated Chinese institutions (Sun Yat-sen Univ, Jinan Univ, Shenzhen Univ, SUSTech, Tarim Univ, etc.) — **NOT trusted**.
  - `A5122022732` (HTTP 200, `works_count=3`) is a clean partial ORCID-linked record.
- **Raw API harvests**:
  - ORCID Public API works: **45** (all DOIs)
  - EuropePMC: ORCID **61**, email anchor **89**, IOZ domain/collab **205**
  - PubMed broad `Li W[au] AND "Institute of Zoology"[ad]`: **621** (including **172** explicit `CRISPR/haploid/Qi Zhou` homonym papers)
  - PubMed broad `Li W[au] AND GWCMC`: **332** (heavy pediatrician/public-health homonym pollution)
- **Merged candidate pool (v2)**: **318**
- **Strict v3 kept primary works**: **119** (`0` official notice records)
  - Tier 1 anchored (`ORCID 0000-0002-6235-0749` = **61**, `[REDACTED_EMAIL]` = **26**): **87**
  - Tier 2 strict (`Chao Liu` + domain = **17**, IOZ strict domain = **10**, GWCMC Inst Reprod Health / GSPGH = **3**, IOZ rare collab + domain = **2**): **32**
- **Purged from merged candidate pool**: **199** (`88` other `Wei Li` homonyms, `44` IOZ `李伟` topic/coauthor homonyms, `21` IOZ `李伟` email homonyms, `20` GWCMC other `Wei Li` homonyms, `15` unrelated `Chao Liu`/IOZ `李伟` coauthor homonyms, `7` ambiguous IOZ homonyms, `4` no matching `Wei Li` author)
- **Era breakdown (primary `n=119`)**: IOZ CAS PI era **66**, GWCMC/GSPGH PI era **52**, Lanzhou edu era **1**
- **Role breakdown (primary `n=119`)**: `corresponding_last` **67**, `co_corresponding` **16**, `middle` **34**, `first` **2**
- **Seed retention**: `10.1038/s41467-021-25227-w` (`True`), `10.1083/jcb.202108015` (`True`)

---

## 2. Official Notices Audit (Crossref + PubMed + EuropePMC)

| Category | Count | Sources Checked |
|---|---:|---|
| Retractions | **0** | Crossref `updated-by`/`relation`, PubMed `CommentsCorrectionsList`, EuropePMC ORCID/email queries |
| Expressions of Concern | **0** | Same |
| Corrections / Corrigenda | **0** | Same |

---

## 3. Legal OA Source Data Excel & Raw OOXML Forensics

- **Candidate OA/Nature/PMCID papers scanned**: **83**
- **Papers with downloadable OA Excel workbooks directly audited**: **11** (**28** workbooks total)
- **Confirmed L1 (0% FP, raw OOXML/cell-level verified)**: **5 / 11** (**3/6** corresponding/co-corresponding; **2/5** middle author)
- **Audited Clean**: **6 / 11** (including seed `10.1038/s41467-021-25227-w` and brand-new *Cell Research* 2026 `10.1038/s41422-026-01320-x`)
- **NEW non-C10 L1 discovery**: **1**

### 3.1 Confirmed L1 Findings (Directly Verified This Run)

1. **[NEW] `10.1038/s41467-019-09955-8` (`PMC6488588`, *Nature Communications* 2019, `middle 12/16`, UNRETRACTED)**
   - File: `41467_2019_9955_MOESM7_ESM.xlsx` → `Supp. Fig. 5` (`Supplementary Fig. 5a`, Row 10 `WT Mtb 24h` vs Row 16 `ΔRv1468c 24h`).
   - **4/4 `Ct (16S rRNA)` replicates** (Cols C–F) are bit-exact duplicates across 14–16 digits (`24.62845230102539`, `24.613433837890625`, `24.5782947540283`, `24.54526710510254`; Δ = `0.000000000000`).
   - **4/4 `Ct (Rv1468c)` replicates** (Cols G–J) differ by **exact single-tenth-digit manual offsets** preserving all 12 trailing decimal digits: **`+4.700000000000`**, **`+4.600000000000`**, **`+4.700000000000`**, **`+4.800000000000`**.
   - `ΔCt` (Cols K–M) inherits exact **`+4.7 / +4.6 / +4.7`** offsets.
   - *Fair attribution*: Wei Li is a middle co-author (12/16), not corresponding author.
   - *Note*: `Figure 7` symmetric midpoint flag was cleared as benign normalization of small integer counts (`23/21*100`, `19/21*100`, `27/21*100`).

2. **`10.15252/embj.2020106864` (`PMC8246067`, *The EMBO Journal* 2021, `co_corresponding`, UNRETRACTED)** — *Re-verified*
   - `MOESM6::Fig EV1B!E4:E8` contains live erroneous formulas `=D4-C4`..`=D8-C8` outputting **17.05–29.01 g** mouse testis weights (~200× normal ~0.08 g).
   - `MOESM6::Fig 5K` Chr 8 vs Chr 10 reports identical single-copy sperm counts (`828, 827, 854, 849`) with mismatched row totals.

3. **`10.1111/cpr.13080` (`PMC8349662`, *Cell Proliferation* 2021, `corresponding_last 12/12`, UNRETRACTED)** — *Re-verified*
   - `CPR-54-e13080-s003.xlsx::Table S3!H5` contains live hardcoded scaling formula **`=G5*0.7184`** (`20524443.760379519`). `core.xml` `creator='leways'`, `lastModifiedBy='wangliying'`.

4. **`10.1083/jcb.202108015` (`PMC9184850`, *JCB* 2022, `corresponding_last 24/24`, SEED, UNRETRACTED)** — *Re-verified*
   - `JCB_202108015_DataS1.xlsx::Fig 5F` vs `Fig 5H` share bit-exact densitometry and Remaining (%) series (`[100, 60.84060571459641, 29.963570127504553]` & `[100, 53.530496061251775, 30.24948908177822]`) and identical `GAPDH [782, 819, 786]`.

5. **`10.1073/pnas.2517398123` (`PMC12890856`, *PNAS* 2026, `middle 15/16`, UNRETRACTED)** — *Re-verified*
   - `pnas.2517398123.sd02.xlsx::WT(Chr XV)-1` vs `ufd2△(Chr XV)-1`: 6+ rows of 16-digit bit-exact float duplicates. *Fair attribution*: Wei Li is middle co-author (15/16).

### 3.2 Audited Clean (0% FP Clearance)

- `10.1038/s41422-026-01320-x` (*Cell Research* 2026, `corresponding_last 15/15`, 7 xlsx) — tied Fisher/binomial DMR statistics for identical integer counts.
- `10.1038/s41467-024-51984-5` (`PMC11358518`, *Nat Commun* 2024, `co_corresponding 11/12`, 1 xlsx) — shared `time (s)` axes & smooth kymograph profiles.
- `10.1016/j.fmre.2022.10.006` (`PMC11670705`, *Fundamental Research* 2024, `middle 5/7`, 1 xlsx) — standard control-normalization formulas (`=D4/C4`).
- `10.1038/s41467-021-25227-w` (`PMC8363609`, *Nat Commun* 2021, `co_corresponding 5/6`, SEED, 1 xlsx) — 0 flags.
- `10.1111/cpr.13000` (`PMC8088469`, *Cell Prolif* 2021, `middle`, 1 xlsx) — 0 flags.
- `10.1038/s41467-019-12573-z` (`PMC6787222`, *Nat Commun* 2019, `middle 6/8`, 1 xlsx) — `Figure S5k` shared `BRG1` x-axis paired against 3 distinct genes (`ATG16L1`, `WIPI2`, `AMBRA1`).

### 3.3 Prior Ledger Note

- `10.1002/advs.201900739` (`PMC7029635`, *Advanced Science* 2020, Cluster C10 L1) could not be re-downloaded automatically in this run due to Wiley/EuropePMC timeout and is transparently **excluded** from our 11-paper directly re-audited denominator.
