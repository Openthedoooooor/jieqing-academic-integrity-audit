# Cluster C189 — M26 Flagship Ring-1 Escalations & Westlake University Ring-3 Baseline

> **Strictly Zero-Overlap (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`), Raw OOXML Verified, Live Crossref/PubMed Checked**
> - **Seeds Excluded (`3/3` caught & purged)**: `10.1038/s41590-025-02330-4` (Chen Dong), `10.1038/s41590-024-01834-9` (Min Peng), `10.1038/s43018-025-00928-z` (Jun Qin).
> - **Total Audited**: **`47` papers with open Excel Source Data / `240` Excel workbooks + `10` PMC XMLs** across 4 arms (incl. +30 uncapped *Nat Immunol* MOESM top-up workbooks).
> - **Verified Novel Findings**: **`2` brand-new, unretracted `L1` papers (`4.26%`, 95% Wilson CI `1.17–14.25%`)**, **`0` `L2`**.

## 1. Per-Arm Clean Denominators & Prevalence

| Arm | PubMed Hits | Homonyms / Non-Research Purged | Seed Excl. | Overlap Excl. | Manifest Papers | Papers w/ Excel | Excel Workbooks | XMLs | Distinct PIs | L1 | L2 | L1 % (95% Wilson CI) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_Westlake_THU_ChenDong` | 313 | 208 | 1 | 12 | 92 | **7** | **52** | 3 | 1 | **0** | 0 | 0.00% (0.00–35.43%) |
| `R1_THU_MinPeng` | 37 | 24 | 1 | 1 | 11 | **1** | **1** | 0 | 1 | **0** | 0 | 0.00% (0.00–79.35%) |
| `R1_CAS_SINH_JunQin` | 84 | 15 | 1 | 17 | 51 | **11** | **59** | 4 | 1 | **1** | 0 | 9.09% (1.62–37.74%) |
| `R3_Westlake_LifeSci` | 300 | 180 | 0 | 19 | 28 | **28** | **128** | 3 | 20 | **1** | 0 | 3.57% (0.63–17.71%) |
| **Pooled C189** | 734 | 427 | 3 | 49 | 182 | **47** | **240** | **10** | 23 | **2** | **0** | **4.26% (1.17–14.25%)** |

## 2. Verified Novel L1 Hits (Raw OOXML & Live Retraction Verified)

| Arm | Grade | Journal | Year | DOI | PMID | Mechanism | Retraction Status | Fair Attribution |
|---|---|---|---:|---|---|---|---|---|
| `R1_CAS_SINH_JunQin` | **L1** | *Nat Cell Biol* | 2019 | `10.1038/s41556-019-0352-z` | `31332347` | `longitudinal_integer_shift_decimal_tail_lock` | `UNRETRACTED_CLEAN` | **Middle author `Jun Qin [11/17]`**; primary senior/lead lab: **`Pinglong Xu [17/17]` & `Jian Zou [16/17]` (Zhejiang Univ)** |
| `R3_Westlake_LifeSci` | **L1** | *Commun Biol* | 2026 | `10.1038/s42003-026-10253-5` | `42129486` | `mass_gapdh_drag_fill_plus_live_backcalculation_formulas` | `UNRETRACTED_CLEAN` | **`Hongkai Shang` (last) & `Qiaoping Xu` (co-corr.)**, Affiliated Hangzhou First People's Hospital / School of Medicine, Westlake Univ & ZJU |

### Detailed Forensic Evidence
1. **`10.1038/s41556-019-0352-z` (*Nature Cell Biology* 2019, `PMID 31332347`, `UNRETRACTED_CLEAN`)**
   - File: `00_41556_2019_352_MOESM3_ESM.xlsx`, sheet `Figure 7` (`7C` tumor growth curves, **0 formulas in sheet**, raw typed floats):
     - **`R26` vs `R27` (`R281Q` mice #4 vs #5)**: exact integer deltas across **5 consecutive days (days 12–16)** preserving 6–7 decimal digits (`15.201376 vs 14.201376 [+1.000000]`, `17.6256 vs 15.6256 [+2.000000]`, `21.280896 vs 18.280896 [+3.000000]`, `25.9475585 vs 22.9475585 [+3.0000000]`, `30.537216 vs 27.537216 [+3.000000]`).
     - **`R34` (`HER2+R281Q` mouse #3)**: exact integer shifts preserving `.272256` across **4 consecutive days (days 9–12)** (`18.272256 → 19.272256 → 20.272256 → 26.272256`, deltas `+1, +1, +6`).
     - **`R35` (`HER2+R281Q` mouse #4)**: days 9–10 exact `+4.00000` (`19.36396 → 23.36396`).
   - **Fair Attribution**: `Jun Qin` is **middle author `[11/17]`** (CAS SINH). Last/corresponding authors are `Pinglong Xu` (`[17/17]`, Zhejiang Univ Life Sciences Institute) and `Jian Zou` (`[16/17]`, Zhejiang Univ Second Affiliated Hospital). **Do NOT attribute primary fault to Jun Qin for this paper.**

2. **`10.1038/s42003-026-10253-5` (*Communications Biology* 2026, `PMID 42129486`, `UNRETRACTED_CLEAN`)**
   - File: `00_42003_2026_10253_MOESM3_ESM.xlsx` (`docProps/core.xml`: `creator='HJ'`, `lastModifiedBy='Chen'`, `modified='2026-04-16T08:31:26Z'`):
     - **50 separate `(+1 mod 10)` integer drag-fill `GAPDH`/`input` loading-control rows** across `figure 3`, `figure 4`, `figure 5`, and `figure 6` (up to **12/12 consecutive lanes**, e.g. `figure 4` R32 `[5273, 5074, 4975, 5376, 4877, 5078, 5479, 4880, 5081, 5312, 5073, 4884]`, `figure 3` R46 `[5139, 5440, 4841, 5142, 5043, 4744]`, `figure 3` R56 `[5167, 4868, 5369, 4670, 5271, 5072, 4773, 5274, 4975]`).
     - **63 live back-calculation formula rows (`=X*Y`)** multiplying fabricated `GAPDH` values by target ratios (`=B46*B47`, `=C46*C47`, ...).
     - **Live magic-multiplier rows** (`figure 3E`: `=B51*0.9871`; `figure 3J`: `=B106*0.9736`).
     - **4x exact cloned `GAPDH` rows** (`figure 5` `R52 ≡ R56 ≡ R60 ≡ R66`).
   - **Campus Distinction**: Primary affiliation is **Affiliated Hangzhou First People's Hospital (Westlake Univ School of Medicine / Zhejiang Univ School of Medicine)**. Core campus Westlake School of Life Sciences PIs: **`0/19` L1/L2**.

## 3. Key Ring-1 Clean Escalation Result & Zero-FP Rejections
- **Academician `Chen Dong` (non-seed)**: **`0/7` papers / `52` workbooks** (incl. *Nat Immunol* 2022, 2024, 2026 & *Nat Commun* 2025 & *Cell Mol Immunol* 2024). **No additional L1/L2 detected** beyond M26 seed `s41590-025-02330-4`.
- **`Min Peng` (non-seed)**: **`0/1` paper / `1` workbook** (*Nat Commun* 2025; other 10 non-seed papers are non-Excel publishers JEM/Cell Rep/Hlife/Sci Adv/JCI). **No additional L1/L2 detected** beyond M26 seed `s41590-024-01834-9`.
- **`Jun Qin` (non-seed senior/first-last papers)**: **`0/10` other Excel papers** (*Nat Immunol* 2024 & 2025, *Nat Commun* 2021/2023/2025, *JCI* 2024, *Oncogene* 2025, etc.) showed ironclad L1 fabrication after 0.0% FP gate. Only collaborative paper `10.1038/s41556-019-0352-z` (*Nat Cell Biol* 2019, middle author `[11/17]`) is verified L1.
- **0.0% FP Rejections**:
  - `10.1038/s41590-025-02126-6` (*Nat Immunol* 2025, Jun Qin): `S-Fig 10g/10k` are benign correlation scatter plots re-plotting `S-Fig 10e/f` and `10i/j`.
  - `10.1038/s41467-023-37247-9` (*Nat Commun* 2023, Jun Qin): `TOTAL-Mean` `R284–R290` are `TAG` lipid isomers sharing identical MS1 intensity.
  - `10.1007/s10067-025-07640-4` (*Clin Rheumatol* 2025, Chen Dong): LLM benchmark (`DeepSeek/ChatGPT/Grok/Gemini`) Likert score table.
  - `10.1038/s41467-026-78058-y` (*Nat Commun* 2026, Peiguo Yang): constitutional isomers (`L-Glutamic acid` / `N-Acetyl-DL-serine`, `m/z 147.0532`, `RT 6.11`).
  - `10.1038/s42003-024-06892-1` (*Commun Biol* 2024, Feng Ju): `efrA`/`efrB` ABC transporter heterodimer subunits mapped to identical contig read count.
  - `10.1038/s41467-026-78437-5` (*Nat Commun* 2026, Mingxuan Wu): Proteome Discoverer raw/normalized ratios & q-value offsets.
