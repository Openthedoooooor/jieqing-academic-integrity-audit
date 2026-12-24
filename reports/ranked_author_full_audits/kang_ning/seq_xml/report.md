# Rank 114 — Kang Ning (`宁康`) — Modality 2 Audit Report (Seq / ESM / ICLAC v14 / XML Stats & ML Math)

- **Affiliation**: College of Life Science and Technology, Huazhong University of Science and Technology (HUST) *(earlier training/employment: CAS QIBEBT Qingdao; PhD/postdoc NUS & UMich)*
- **Domain**: Microbiome / Metagenomics / Bioinformatics
- **ORCID**: `0000-0003-3325-5387` | **OpenAlex**: `A5076346443`
- **Seed DOIs**: `10.1038/s41564-026-02351-1`; `10.1186/s12915-021-01070-9`
- **Overall Verdict**: **CLEAN** — **`0` L1, `0` L2, `0` L3** across **97 strictly disambiguated OA JATS XMLs**

## 1. Strict Author Disambiguation & Denominators

| Stage | Count | Notes |
|---|---:|---|
| EuropePMC ORCID + Name+HUST candidates (deduplicated) | 222 | 18 purged in Step 1 |
| Papers with PMCID | 142 | Both seed DOIs recovered |
| OA JATS XMLs fetched (non-retraction/non-correction) | 108 | Median text length 54,434 chars (`107/108 > 10k`) |
| Name collisions purged (Step 5 strict front-matter check) | **11** | 4 Univ. of Kansas Med Ctr virology, 6 Beijing/Zhejiang plant science, 1 China Med Univ. epi |
| **Strictly verified Kang Ning OA JATS XMLs** | **97** | HUST: `76`, QIBEBT/CAS: `17`, ORCID/Seed: `0`, NUS/UMich training: `4` |

- **Author role split (97 XMLs)**: `last=64`, `middle=27`, `first=6`.
- **Domain confirmation across 97 XMLs**: `16S/ITS/metagenom*` in **72/97** papers; `primer*` in **32/97**; `F1/AUC/AUROC` in **27/97**; inline `p`-values in **38/97** (`t(df)=..., p=...` in **2/97**).

## 2. Sub-Modality Results (Microbiome / Bioinformatics-Safe, 0% FP)

| Sub-Modality | Clean Denominator | Hits (L1 / L2 / L3) | Notes |
|---|---:|---:|---|
| **ICLAC v14** (bioinformatics/strain-filtered `472` entries) | **97 / 97 CLEAN (100.0%)** | `0 / 0 / 0` | Active wet-lab mammalian culture context required; bacterial strain codes & software/tool/cluster names excluded |
| **Primer / siRNA / shRNA / sgRNA BLAST + ESM** | **97 / 97 XML + 1 ESM CLEAN** | `0 / 0 / 0` | `17` bacterial `Nag` operon primers (`PMC3474725`, middle) segregated from human/mouse RefSeq (`0` `F==R`, `0` garbage/homopolymer). `0` genuine mammalian host oligos required BLAST |
| **`statcheck`** (`t`, `F`, `chi2`, multiple-testing filtered) | **97 / 97 CLEAN (100.0%)** | `0 / 0 / 0` | `38` papers report inline `p`-values |
| **Fraction–Percentage Consistency** (`> 2.0 pp`) | **97 / 97 CLEAN (100.0%)** | `0 / 0 / 0` | Rounding-aware threshold |
| **Clinical / ML Math** (`OR/HR/RR` vs 95% CI, `F1` vs P/R, `Acc` vs Sens/Spec) | **97 / 97 CLEAN (100.0%)** | `0 / 0 / 0` | CV-mean/SD contexts excluded; `27` papers report F1/AUC |

## 3. Live Crossref Seed Check

- `10.1038/s41564-026-02351-1`: HTTP `200`, `is_retracted=False`, `updated_by_count=0` — *Sulfated bile acid produced by a human gut commensal alleviates paediatric sepsis in mice*
- `10.1186/s12915-021-01070-9`: HTTP `200`, `is_retracted=False`, `updated_by_count=0` — *An engineered genetic circuit for lactose intolerance alleviation*

## 4. Upstream ESM Access Limitation

- During this scan window, `static-content.springer.com` returned transient HTTP `502`/`503` on `39/40` Springer/BMC/Nature ESM `.docx/.xlsx/.xls` download requests from R1 (`1` ESM `.docx` file downloaded and parsed cleanly). Consequently, supplementary-only primer tables hosted on Springer CDN were not fully harvested; no negative integrity inference is drawn from upstream HTTP errors.

## 5. Hygiene Verification

- `[REDACTED_PATH] path leaks: **0**
- Raw email addresses: **0**
- Bulky raw XML/ESM directories scheduled for cleanup on R1 after sync.
