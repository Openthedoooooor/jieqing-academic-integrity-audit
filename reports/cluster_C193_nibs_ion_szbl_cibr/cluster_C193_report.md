# Cluster C193 Forensic Audit Report

**Scope**: C182 Ring-1 Escalation (`CAS GIBH: Jinxin Xu / Jinsong Liu`, `2019–2026`, non-seed OA excl. `PMC11387744`) + China's 4 Flagship International-Governance Basic Research Institutes Ring-3 Benchmark (`NIBS`, `CAS CEBSIT/ION`, `SZBL`, `CIBR`, `2021–2026`).

**Zero-Overlap Shield**: `50,110` DOIs / `43,416` PMIDs / `28,426` PMCIDs merged from `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C182`, and all `C100–C192` manifests on R1; **`doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0`**.

## Executive Summary & Clean Denominators

| Hub | Arm | Accepted | Distinct PIs | Excel Papers | Workbooks | XMLs | Numeric Cells | Formulas | Verified Excel Hits | Verified ICLAC Hits | Fisher *p* vs CAMS IBMS/IMM (4/13 = 30.77%) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_CAS_GIBH_XuLiu` | R1 | 18 | 13 | 4 | 26 | 10 | 123,870 | 167 | 0/4 | 1 | `0.133746` |
| `R3_NIBS` | R3 | 18 | 18 | 18 | 158 | 16 | 1,520,693 | 889 | 0/18 | 0 | `0.0227237` |
| `R3_CAS_ION` | R3 | 20 | 20 | 20 | 54 | 17 | 2,708,024 | 357 | 0/20 | 0 | `0.0174731` |
| `R3_SZBL` | R3 | 20 | 20 | 20 | 76 | 18 | 1,294,331 | 384 | 0/20 | 0 | `0.0174731` |
| `R3_CIBR` | R3 | 20 | 20 | 20 | 109 | 10 | 4,808,376 | 55,606 | 0/20 | 0 | `0.0174731` |
| **Combined Ring-3 (4 institutes)** | **R3** | **78** | **78** | **78** | **397** | **61** | **10,331,424** | **57,236** | **0/78 (0.00%)** | **0/61 (0.00%)** | **`0.000267523`** |

### Key Headline Finding
- **Arm 2 (4 International-Governance Basic Research Institutes)**: **`0/78` (`0.00%`)** verified Excel Source Data manipulation hits across **`397` workbooks (`10.33M` numeric cells, `57,236` live formulas)** and **`0/61` (`0.00%`)** body-only official ICLAC v14 Table-1 misidentified cell lines. Compared against the **CAMS IBMS/IMM baseline (`4/13 = 30.77%`)**, the combined difference is stark and highly significant (**two-sided Fisher's exact `p = 0.000267523`**).
- **Arm 1 (`R1_CAS_GIBH_XuLiu`)**: `18` non-seed OA papers audited (`4` Excel / `26` workbooks, `10` XMLs; `0` Excel fraud hits), with **`1` verified, unretracted, undisclosed ICLAC v14 Table-1 hit**:
  - **`PMC9249674`** (*iScience*, July 2022, DOI: `10.1016/j.isci.2022.104591`, last/lead author **Jinsong Liu**, CAS GIBH): reports culturing **`MGC-803`** (`ICLAC-00588`, `CVCL_5334`, Table-1 `no_authentic_stock`: **HeLa somatic hybrid**, `CVCL_0030`) with **zero disclosure** (`authenticat=0`, `misidentif=0`, `ICLAC=0`, `cross-contaminat=0`). Live Crossref status: **Unretracted** (`update-to: None`).

## 0.0% False-Positive Gate Adjudication
- **Live `<f>` formulas (`57,403` total)**: ElementTree scan across all 423 workbooks found only 1 pattern match (`PMC11947274`, `IF(B2<=-0.5,"dependent","independent")` — benign threshold rule). Zero synthetic hardcoded-offset (`=C9+0.08`), `RANDBETWEEN`, or `=0` formulas.
- **`D2_constant_offset_tail_lock` (14 raw hits)**: All inspected and confirmed benign (`RT-qPCR ΔΔCt` in `PMC12170880`, time/voltage axis shifts in `PMC11743212`/`PMC12722237`/`PMC13324190`, background subtraction in `PMC12514245`/`PMC13561862`).
- **`D5b_dragfill_plus1_mod10` (131 raw hits across 3 papers)**: Uniform step grid axes (`PMC12779947`, `PMC13324190`) and FPLC elution volume `ml` axis (`PMC13561862` Extended Data Fig. 8a) — 100% benign.
- **`D3_constant_ratio_zero_f` & `D3_seeded_stream_affine`**: All inspected and confirmed benign (normalized ratios, fold changes, calibrated mass, `p.adjust` vs `qvalue`, complementary fractions summing to 1 or 100%, time/age/elution axes).
- **Closed-form XML stats**: `0` flagged papers across all `71` full-text XMLs.

## Verified Hit Detail

| PMCID | PMID | DOI | Journal | Year | Last Author | Finding | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| `PMC9249674` | `35789855` | `10.1016/j.isci.2022.104591` | *iScience* | 2022 | Jinsong Liu | `ICLAC-00588` **`MGC-803`** (`CVCL_5334`, HeLa somatic hybrid, `no_authentic_stock`, undisclosed) | `eptomycin (HyClone), and GlutaMax (Gibco). A549, H460, H1650, H1299, H358, C4-2B, Du145, LNCaP, 22RV1, Huh-7, MGC-803, MKN-7, and NCI-N87 cells were cultured in Roswell Park Memori` | Unretracted |
