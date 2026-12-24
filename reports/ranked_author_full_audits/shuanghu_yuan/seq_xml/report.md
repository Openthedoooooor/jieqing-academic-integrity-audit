# Modality 2 Audit Report — Rank 123: Shuanghu Yuan (`袁双虎`)

- **ORCID**: `0000-0002-8327-2524` | **OpenAlex**: `A5056719999`
- **Affiliations**: Shandong Cancer Hospital and Institute (Shandong First Medical University); The First Affiliated Hospital of USTC / Anhui Provincial Cancer Hospital
- **Audit Date (UTC)**: `2026-12-24T12:15:43Z`

## 1. Clean Denominators & Disambiguation
- **PubMed unique candidates**: `167` (OpenAlex API rate-limited on shared IP; metadata `works_count=240`)
- **Disambiguated verified papers**: **`162`** (`5` homonyms rejected by affiliation/domain mismatch)
- **Verified with PMCID**: **`96`**
- **OA PMC JATS XMLs scanned**: **`89` / `96`** (`83` AWS S3 `pmc-oa-opendata`, `6` EuropePMC, `7` unavailable/non-OA)
- **Tables scanned**: **`235`** | **ICLAC v14 register**: **`608`** entries | **Oligos BLASTed**: **`2`** (`blastn-short`, 4 threads vs human & mouse transcripts)

## 2. Priority Seed Re-Verification (BOTH 100% Confirmed Live, Notice Status `CLEAN`)
> Note: In the master ledger CSV, modality labels between the two seeds were swapped relative to what was actually reproduced live; both seeds are confirmed `L1_CONFIRMED` with zero retraction/erratum notices.

1. **`10.1155/2020/2576563` (`PMC7315287`, PMID `32626736`, 2020, *BioMed Research International*, `CLEAN`)** — Shuanghu Yuan carries exact ORCID `0000-0002-8327-2524`:
   - **`Z = 0.841, P = 0.037`** → Recomputed two-tailed **`p = 0.400348`** (one-tailed `0.200174`) — **DECISION ERROR (`Δp = 0.363`)**.
   - **`Z = 5.133, P = 0.029`** → Recomputed two-tailed **`p = 2.85 × 10⁻⁷`** (`< 0.0001`) — **GROSS INCONSISTENCY (`Δp = 0.029`)**.
2. **`10.3389/fonc.2024.1490348` (`PMC11688372`, PMID `39744008`, 2024, *Frontiers in Oncology*, `CLEAN`)** — Table 3 (`n = 9` closed-form math impossibilities):
   - **Univariate `effect_outside_ci` (3 hits)**: `Female` **`0.93 (0.79–0.90)`** (`P = 0.898`); `>14.1` **`1.37 (1.46–7.80)`** (`P = 0.094`); `>11.3` **`1.33 (1.42–7.81)`** (`P = 0.101`).
   - **Multivariate `regression_exp_beta` (6 hits, incl. SIGN FLIP)**: `>4.0` **`β = −0.44`** (`exp(β) = 0.644`) vs **`OR = 1.75 (1.15–6.33), P = 0.733`**; `>13.3` **`β = 4.22`** (`exp(β) = 68.03`) vs **`OR = 6.23`** (`992%` error); `>0` **`β = 1.54`** (`exp(β) = 4.66`) vs **`OR = 1.47`** (`217%` error); `Left` (`β = 1.22` → `3.39` vs `2.72`); `≥90` (`β = −1.87` → `0.154` vs `0.11`); `Rad-score` (`β = −1.12` → `0.326` vs `0.24`).

## 3. Net-New L1 Confirmed Clinical Table Math Findings (`0%` FP, all `CLEAN`)
1. **`10.1111/1759-7714.15175` (`PMC10788471`, 2024, *Thoracic Cancer*, `CLEAN`)**: TABLE 2 univariate `Age`: **`OR = 1.071 (0.971–1.065)`** (`1.071 > 1.065`).
2. **`10.1186/s12885-023-11809-y` (`PMC10789008`, 2024, *BMC Cancer*, `CLEAN`)**: Table 3 univariate `Mutation`: **`OR = 0.567 (1.148–2.181), P = 0.409`** (`0.567 < 1.148`; matches `P = 0.567` on the row above `IIIB`).
3. **`10.1186/s12931-024-02863-6` (`PMC11184716`, 2024, *Respiratory Research*, `CLEAN`)**: Table 3 univariate `Poor`: **`HR = 0.560 (0.631–2.341)`** (`0.560 < 0.631`).

## 4. Minor Note, ICLAC v14, & Oligo BLAST
- **Minor typo check (`L3`)**: `10.1001/jamanetworkopen.2019.0103` (`PMC6537825`, 2019, *JAMA Network Open*, `CLEAN`) Table 3 row `>6` lists `26 (3.6)` in both before- and after-PSM columns (`6/169 = 3.55%`, likely duplicated cell text).
- **ICLAC v14 (`0` Table-1 `L2` primary lab use)**: 7 raw hits cleared — 2 FPs (`Imc2` radiomics feature in `PMC10127317`; surname `Yamada` in `PMC9139486`), 4 L3 review/discussion mentions (`PMC9977159` citing `BGC823`/`SGC7901`/`CNE-2`; `PMC9459034` citing `U87MG`), and 1 Table-2 advisory primary use (`PMC13456466` `U87MG` / `ICLAC-00535`, authentic stock known).
- **Oligo BLAST (`0` mismatches)**: `PMC13450253` (`10.1186/s40164-026-00789-x`, 2026) — human `CD24` sgRNA (`CGGUGCGCGGCGCGUCUAGC`, 20/20 `E=0.001`) and mouse `Cd24a` sgRNA (`GAAACGGTGCAACAGATGTT`, 20/20 `E=0.001`) are both 100% on-target.
- **Raw `fraction_pct_mismatch` cleared**: `93` automated flags checked against raw XML rows & denominators (e.g., `PMC11890476` Table 1 uses total cohort `n = 987` giving `22/987 = 2.2%`; `PMC12170139` Table 2 uses LNM subset `n = 168` giving `122/168 = 72.62%`).
