**[简体中文](../../具体案例/宁康_华中科技大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Kang Ning (Huazhong University of Science and Technology [HUST] & formerly QIBEBT CAS): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0003-3325-5387` · **OpenAlex:** `A5076346443` · **Verified Affiliations:** College of Life Science and Technology, Huazhong University of Science and Technology (HUST), Wuhan, China (`宁康`; Key Laboratory of Molecular Biophysics of the Ministry of Education, Department of Bioinformatics and Systems Biology); formerly Qingdao Institute of Bioenergy and Bioprocess Technology, Chinese Academy of Sciences (QIBEBT CAS, Qingdao); earlier training at the University of Michigan (UMich) and National University of Singapore (NUS) · **Disambiguated Career Corpus:** **`172` verified works** (`2005–2026`; **`32` homonyms purged**; official notices: `0` retractions / `0` EOCs / `0` errata) · **Last Updated:** 2026-12-24

> **At a Glance (`99.2%–100.0%` Clean Baselines Across Microbiome/Bioinformatics Corpus · Zero Retractions or Errata · 3 Focused Last-Author Items):** Across **`172` strictly disambiguated publications**, Kang Ning (`宁康`) records **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`0` published corrections or errata** (all `4` raw notice records returned by unfiltered ORCID queries belonged exclusively to purged homonyms at the University of Kansas Medical Center and China Agricultural University). Screening across three legal open-access (OA) forensic modalities reveals a **remarkably clean high-scale baseline paired with three specific last-author items** warranting targeted verification:
> 1. **Modality I — Source Data Excel (AWS S3 `pmc-oa-opendata`: `33` papers / `111` workbooks):** **`32/32` (`100.0%`) net-new S3 OA Excel papers audit CLEAN** (all `11` automated alerts dismissed as benign after raw-header inspection). The two pre-existing last-author seed papers:
>    - **🔴 Priority Investigation (Seed #1, live S3 re-verified):** *BMC Biology* (2021) `10.1186/s12915-021-01070-9` (`PMC8259030`), `Table S2`, retains **`20` live OOXML back-calculation formulas** (e.g., `=B53*3-B47-C47`) solving replicate #3 directly from hardcoded target mean cells.
>    - **🔴 Priority Investigation (Seed #2, master-ledger confirmed):** *Nature Microbiology* (2026) `10.1038/s41564-026-02351-1` (`PMID 42067625`) is recorded in the master ledger as `exact_block_copy` (no PMCID; Nature Varnish CDN returned `HTTP 503` during the audit window, precluding live re-fetch).
> 2. **Modality II — OA JATS XMLs (`97/97 = 100.0%` CLEAN):** Zero confirmed issues across `ICLAC v14` (`472` bioinformatics/strain-safe entries), oligonucleotide primers (`17` bacterial/fungal `Nag` operon primers safely segregated from human/mouse RefSeq), `statcheck` (`38` papers with inline `p`-values), fraction–percentage consistency, and clinical/ML bounds (`27` papers reporting F1/AUC).
> 3. **Modality III — Legal OA Image Forensics (`128` papers / `777` figures / `26` high-res visual plates):** **`0/128` raster microscopy, histology, blot, or gel duplications**; overall **`127/128` (`99.22%`) CLEAN**. The sole hit is a **byte-for-byte duplicate statistical boxplot upload** in **`PMC4512773`** (*PeerJ* 2015, `last` author `4/4`, QIBEBT CAS, unretracted, no erratum): `Fig. 7` (`synthetic dataset S3`) and `Fig. 9` (`oral dataset1`) are identical files (`24,349` bytes, SHA-256 `00889e78...`, `HP-NCC=1.0000`). This dossier classifies it conservatively as **🟠 Qualified (Accidental Upload vs Reuse Pending Verification)**, clearly distinct from wet-lab image manipulation.

![Kang Ning Full-Career Three-Modality Integrity Profile](figures/career_audit_overview_en.png)

---

## 1. Career Profile, Homonym Firewall & Official Notice Census

Kang Ning's research centers on microbiome analysis, metagenomics, and bioinformatics algorithms, spanning training at NUS and the University of Michigan, independent research at QIBEBT CAS in Qingdao, and leadership at the College of Life Science and Technology, Huazhong University of Science and Technology (HUST).

### A. Disambiguation & Homonym Firewall (`204 → 172` Works)

Anchored on **ORCID `0000-0003-3325-5387`** and **OpenAlex `A5076346443`** (`works_count=317` on profile; the OpenAlex works endpoint returned `HTTP 429` during bulk harvesting, so the ledger was constructed from EuropePMC ORCID + PubMed E-utilities XML + Crossref across **`204` unique candidate works**, with full PubMed XML parsed for `167` PMIDs). Strict disambiguation yielded:

| Category | Count | Share / Notes |
|---|---:|---|
| **Verified Kang Ning (HUST / QIBEBT / UMich / NUS)** | **`172`** | `126` affiliation-verified + `44` empty-aff domain-verified + `2` seeds |
| — Huazhong University of Science and Technology (HUST) | `102` | Core `2014–2026` publication output |
| — Empty affiliation (microbiome/bioinformatics domain-verified) | `45` | Predominantly conference/preprint/abstract records |
| — QIBEBT CAS (Qingdao) | `15` | Primarily `2010–2016` period |
| — UMich / NUS | `10` | Early doctoral and postdoctoral training |
| **Purged homonyms / unverified** | **`32`** | `22` affiliation homonyms + `1` title homonym + `9` unverified empty-aff |

> **Major Purged Homonym Clusters:** (1) University of Kansas Medical Center (Dept. of Microbiology, Molecular Genetics & Immunology — bocavirus, AAV, SARS-CoV-2); (2) China Agricultural University (Dept. of Vegetable Sciences — cucumber/plant biology); (3) minor clusters at China Jiliang University, Liaoning Disease Prevention, Shandong First Medical University, and ECUST.  
> **Supplemental OA Note:** Modality III added `12` OA PMCIDs via a full-name + HUST/QIBEBT query beyond the `204` ORCID records; *PeerJ* 2015 (`PMC4512773`) originates from that supplemental set and is verified as Kang Ning's last-author QIBEBT CAS publication.

### B. Official Notice Census (`0` Retractions, `0` EOCs, `0` Errata)

Dual checks across PubMed XML and live Crossref API confirm that across all **`172` verified works**:
- **Retractions:** **`0 / 172`**
- **Expressions of Concern (EOCs):** **`0 / 172`**
- **Corrections / Errata:** **`0 / 172`**
- **Quarantined Homonym Notices:** All **`4` raw notice records** returned by unfiltered ORCID queries belonged strictly to purged KUMC and CAU homonyms and were excluded from the verified notice ledger.

---

## 2. Modality I: OA Source Data Excel OOXML Forensics (`32/32` Net-New Clean)

> **Access Transparency:** Because Springer/Nature CDN edges returned `HTTP 502/503` during the collection window, all OA Excel scanning used the legal **AWS S3 `pmc-oa-opendata`** public bucket exclusively. In total, **`116` verified papers** (with PMCID or seed status) were probed, yielding **`33` papers / `111` unique workbooks** scanned (`1` seed + `32` net-new papers).

### A. Priority Seed Status

| Tier | Journal (Year) · Identifiers | Role | Verified Raw-Evidence & Access Status | Official Notice |
|---|---|---|---|---|
| **🔴 Priority Investigation (Seed #1 · Live S3)** | *BMC Biology* (2021)<br>`10.1186/s12915-021-01070-9`<br>`PMID 34225711` · `PMC8259030` | `last`<br>(`17/17`) | Workbook `12915_2021_1070_MOESM1_ESM.xlsx` (`workbook_total_formulas = 24`, `target_range_formulas = 20`). Sheet **`Table S2`** retains **`20` live OOXML back-calculation formulas** (`D47:D51` `=B53*3-B47-C47`, `G47:G51` `=E53*3-E47-F47`, `V47:V51` `=T53*3-T47-U47`, `Y47:Y51` `=W53*3-W47-X47`) solving replicate #3 directly from hardcoded target mean cells (`B53:B57`, `E53:E57`, `T53:T57`, `W53:W57`). | None (unretracted) |
| **🔴 Priority Investigation (Seed #2 · Master Ledger)** | *Nature Microbiology* (2026)<br>`10.1038/s41564-026-02351-1`<br>`PMID 42067625` | `last`<br>(`15/15`) | Confirmed in master ledger: `exact_block_copy` (`PRIORITY_INVESTIGATION`, `cluster_C37_hust_tongji_crf`). Title: *Sulfated bile acid produced by a human gut commensal alleviates paediatric sepsis in mice.* No PMCID on PubMed and **Nature Varnish CDN returned `HTTP 503`** during the harvest window; live re-fetch was therefore unavailable and is disclosed candidly. | None (unretracted) |

### B. Net-New S3 Audit Clean Denominator (`32/32 = 100.0%`)

Automated detectors flagged **`12` papers** total; aside from Seed #1, **all `11` net-new alerts were dismissed as benign** after inspecting raw headers and mathematical identities:

| Paper (DOI / PMCID / Year) | Automated Trigger | Raw-Header Dismissal Rationale |
|---|---|---|
| `10.1038/s41467-026-77510-3` / `PMC13714309` (2026) | `mixed_precision_blocks` | `FigureS8_ttest` compares integer sample sizes (`n_1, n_2 = 10`) against float `t_statistic`/`p_value` |
| `10.1038/s42003-023-04753-x` / `PMC10085995` (2023) | `exact_triplet_midpoint` | 3 coincidental 2-decimal rounded triplets (e.g., `0.32, 0.44, 0.56`) in Soil/Gut enrichment table |
| `10.1128/msystems.00259-23` / `PMC10470055` (2023) | Duplicate/equality flags | `p.adj` vs `p.format` display, BH-FDR ceiling, `Mean=SEM=x/n` single-obs identity, LDA Dirichlet floor, `~1e-5` relative abundances |
| `10.1016/j.isci.2023.108715` / `PMC10788220` (2024) | Exact metric equality | Multi-class single-label algebraic identity: Micro Precision = Micro Recall = Micro F1 = Accuracy |
| `10.1128/spectrum.02349-22` / `PMC9769594` (2022) | Repeated rows / `p==q` | Cross-stratified identical subgroups (`Han∩HTN`, `Yugur∩HTN`) + BH-FDR ceiling at `p>0.91` |
| `10.1186/s13059-019-1823-z` / `PMC6825341` (2019) | Equal columns | `UniRef100 == TaraProtein+UniRef100` strictly where `Nf fraction = 0` |
| `10.1016/j.gpb.2020.06.011` / `PMC8377022` (2020) | `p == q` | Kruskal-Wallis BH-FDR ceiling at `p > 0.71` |
| `10.1186/s13068-018-1201-1` / `PMC6048853` (2018) | `mixed_precision_blocks` | Integer gene counts vs float percentages (`% Clustered`, `% Core`) |
| `10.1038/srep05454` / `PMC5154493` (2014) | Repeated values | 4-decimal TF integer ratios + PFM Dirichlet pseudocount `0.032608696` |
| `10.1186/s13073-022-01047-5` / `PMC9040266` (2022) | Equal columns | Hierarchical taxonomy columns sharing values for single-representative clades |
| `10.1016/j.gpb.2018.04.008` / `PMC6520916` (2019) | Precision / small floats | `mmc19` integer read counts vs Shannon/Chao1 indices; `mmc22` `~1e-5` OTU abundances |

> **Clean Denominators:** Net-new S3 OA Excel papers **`32/32 = 100.0%` CLEAN**; overall S3 OA Excel denominator including Seed #1 is **`32/33 = 97.0%` CLEAN**.

---

## 3. Modality II: Microbiome/Bioinformatics-Safe OA JATS XMLs (`97/97 = 100.0%` Clean)

After purging `11` front-matter name collisions (`4` KUMC virology, `6` Beijing/Zhejiang plant science, `1` China Medical University epidemiology), Modality II audited **`97` strictly disambiguated OA JATS XMLs** (HUST `76`, QIBEBT CAS `17`, NUS/UMich `4`; author roles: `last=64`, `middle=27`, `first=6`). Domain prevalence confirmed `16S/ITS/metagenom*` in **`72/97`**, `primer*` in **`32/97`**, inline `p`-values in **`38/97`**, and `F1/AUC/AUROC` in **`27/97`**.

| Sub-Modality | Clean Denominator | Hits | Clean Rate | Notes |
|---|---:|---:|---:|---|
| **`ICLAC v14` (`472` bioinfo/strain-safe entries)** | `97` XMLs | `0` | **`100.0%`** | Requires wet-lab mammalian culture context; bacterial strains & software names excluded |
| **Primers / siRNA / shRNA / sgRNA** | `97` XMLs + `1` ESM `.docx` | `0` | **`100.0%`** | `17` bacterial/fungal `Nag` operon primers (`PMC3474725`) segregated from human/mouse RefSeq; `0` `F==R` or homopolymer errors |
| **`statcheck` (`t`, `F`, `chi2`)** | `97` XMLs (`38` with `p`) | `0` | **`100.0%`** | Zero reporting inconsistencies |
| **Fraction–Percentage Consistency (`> 2.0 pp`)** | `97` XMLs | `0` | **`100.0%`** | Rounding-aware threshold; zero hits |
| **Clinical / ML Math Bounds** | `97` XMLs (`27` F1/AUC) | `0` | **`100.0%`** | Zero `OR/HR/RR` CI, `F1`, or Sens/Spec contradictions |

> **Upstream ESM Access Note:** During the scan window, `static-content.springer.com` returned transient `HTTP 502/503` on `39/40` supplementary ESM download requests (`1` `.docx` ESM file on `PMC12751615` downloaded and parsed cleanly). No negative integrity inference is drawn from upstream HTTP errors.

---

## 4. Modality III: Legal OA Image Forensics (`127/128 = 99.22%` Clean, `0` Raster Duplications)

Harvesting exclusively from the public AWS S3 `pmc-oa-opendata` bucket (zero paywall, CAPTCHA, or anti-bot bypasses), Modality III downloaded and SHA-256-hashed **`128` OA papers / `777` figures**, running 2-stage SIFT/RANSAC and Bio-HP-NCC across **`762` valid figures** (`618` raster-rich), **`2,517` intra-paper cross-figure pairs**, and **`22` cross-paper candidates** (`0` cross-paper hits). All **`26` rendered comparison plates** underwent high-resolution local visual inspection.

- **Raster microscopy / histology / blot / gel duplications:** **`0 / 128`** (**`100.0%` CLEAN**)
- **Benign visual dismissals:** **`25 / 26`** plates confirmed benign (single-channel/brightfield vs Merge fluorescence, online color `_OC` vs print grayscale `_PB` publisher pairs, graphical abstract reuse, bioinformatics workflow templates, and axis/table/gel-lane text labels).
- **Sole verified finding (`1 / 128`):** **🟠 `PMC4512773`** (*PeerJ* 2015, `10.7717/peerj.993`) — byte-for-byte duplicate statistical boxplot upload.

### 🟠 Qualified Item: `PMC4512773` (*PeerJ* 2015) — Byte-for-Byte Identical `Fig. 7` vs `Fig. 9`

- **Paper:** *MetaBoot: a machine learning framework of taxonomical biomarker discovery for different microbial communities based on metagenomic data.* (`DOI: 10.7717/peerj.993` · `PMID: 26213658` · `PMCID: PMC4512773`)
- **Authors & Affiliation:** Xiaojun Wang, Xiaoquan Su, Xinping Cui, **Kang Ning** (**last / senior author, `4/4`**, QIBEBT CAS)
- **Live Crossref Status:** **UNRETRACTED** (`updated-by: None`, no erratum/corrigendum)
- **Raw File Forensics:**
  - `peerj-03-993-g007.jpg`: **`24,349` bytes**, SHA-256 `00889e78a8fe7ede3260c4e0b483bf7b41761d9469fcd1ca65b331fa2d339bfe`
  - `peerj-03-993-g009.jpg`: **`24,349` bytes**, SHA-256 `00889e78a8fe7ede3260c4e0b483bf7b41761d9469fcd1ca65b331fa2d339bfe`
  - CV verification: `275` RANSAC inliers, **`HP-NCC = 1.0000`**, 4× Inferno diffmap = solid pitch black (`0` pixel difference)
- **Caption Discrepancy (JATS XML):** `Fig. 7` claims to display classification accuracies on **`synthetic dataset S3`**, whereas `Fig. 9` claims to display accuracies on **`oral dataset1`**; both are cited separately in Results as independent evaluations.

![PMC4512773 Figure 7 vs Figure 9 byte-identical boxplot plate](figures/PMC4512773_Fig7_vs_Fig9.jpg)

> **Calibrated Assessment (`🟠 Qualified`):** These two published JPEGs are demonstrably **byte-for-byte copies of the same statistical boxplot file**—a fundamentally different phenomenon from splicing, rotating, or cloning wet-lab microscopy or Western blot panels. From public files alone, it cannot be determined whether this reflects an **accidental mis-upload during submission/production or intentional reuse**. Clarification and replacement with the true `oral dataset1` plot (if mis-uploaded) via author/editorial correspondence is the proportionate resolution.

---

## 5. Cross-Modal Synthesis & Proportionate Next Steps

| Modality | Clean Denominator & Rate | Key Takeaway |
|---|---|---|
| **Official Notices** | **`172` verified works · `0` retractions / `0` EOCs / `0` errata** | All `4` raw API notices quarantined as purged KUMC / CAU homonyms |
| **M1 Source Data Excel** | **Net-new `32/32` (`100.0%`) · Overall `32/33` (`97.0%`)** | Seed #1 *BMC Biol* 2021 `Table S2` has `20` live back-calc formulas; Seed #2 *Nat Microbiol* 2026 confirmed in master ledger (Nature CDN `503`) |
| **M2 OA JATS XMLs** | **`97/97` (`100.0%`) clean** | `ICLAC v14`, `17` bacterial primers segregated, `statcheck`, and `27` F1/AUC papers all clean |
| **M3 Legal OA Images** | **Raster `128/128` (`100.0%`) · All figs `127/128` (`99.22%`)** | Sole hit: *PeerJ* 2015 `Fig. 7 ≡ Fig. 9` byte-identical boxplot upload (qualified) |

Overall, Kang Ning's open-access record establishes **exceptionally clean baselines** across large-scale microbiome and bioinformatics outputs (`100.0%` net-new Excel, `100.0%` OA XMLs, `100.0%` raster microscopy/blots, and zero retractions or errata). Proportionate follow-up should focus strictly on the **three last-author items**: (1) requesting the raw Synergy H1 plate-reader export explaining the `20` live back-calculation formulas in *BMC Biol* 2021 (`PMC8259030`, `Table S2`); (2) re-verifying *Nat Microbiol* 2026 (`10.1038/s41564-026-02351-1`) live once Nature CDN access stabilizes; and (3) checking the original plotting script and dataset for *PeerJ* 2015 (`PMC4512773`) `Fig. 7` vs `Fig. 9` to confirm whether an erratum replacing the duplicated boxplot file is warranted.
