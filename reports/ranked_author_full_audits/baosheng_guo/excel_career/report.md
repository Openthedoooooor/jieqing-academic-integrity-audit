# Batch 7 #5 (R35) Full-Career Audit — Baosheng Guo

## 1. Identity Disambiguation
- **Canonical Name**: Baosheng Guo (Nanjing Drum Tower Hospital, Affiliated Hospital of Medical School, Nanjing University; earlier Hong Kong Baptist University training)
- **ORCID**: `0000-0002-4510-5418`
- **OpenAlex IDs**: `A5080047229` (primary, 108 works, ORCID-linked) + `A5132894846` (split profile, 1 work, Nanjing Drum Tower Hospital)
- **Raw Records**: ORCID `110` | OpenAlex `109` | PubMed `84` | EuropePMC `88` | Merged Unique `141`
- **Kept Career Papers**: **`124`**
- **Purged Homonyms**: **`17`** (strictly removed unrelated researchers including Hebei Academy of Agriculture and Forestry Sciences cotton genetics homonym `10.1038/s41467-026-74024-w` *Nat Commun* 2026, *Plant Biotechnol J*, *BMC Genomics*, *Echocardiography*, *JACC*, etc.)
- **Seed DOIs Retained**: **`3/3`** (`10.1038/s41467-025-59861-5`, `10.1038/s42255-024-00989-x`, `10.1038/s43587-026-01075-5`)
- **Authorship Roles (124 kept)**: `corresponding_last`: 17 | `co_corresponding`: 16 | `first`: 11 | `middle`: 61 | `unknown`: 19

## 2. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **1 Retraction**:
  - `10.1038/s41467-017-01565-6` (*Nature Communications*, 2017; `middle`, 15/26) — Retracted `2026-03-27` (`10.1038/s41467-026-71302-5`).
- **5 Author Corrections / Corrigenda**:
  - `10.1038/s43587-026-01075-5` (*Nature Aging*, 2026; `corresponding_last`, 24/24) -> `10.1038/s43587-026-01156-5` (2026-06-12; **residual L1 persists in online MOESM16_ESM.xlsx**).
  - `10.1038/ncomms10872` (*Nature Communications*, 2016; `middle`, 3/34) -> `10.1038/s41467-025-61082-9` (2025-06-19).
  - `10.1126/sciadv.adk6084` (*Science Advances*, 2024; `middle`, 6/11) -> `10.1126/sciadv.adr4798` (2024-07-19).
  - `10.1038/s41467-019-12163-z` (*Nature Communications*, 2019; `middle`, 11/18) -> `10.1038/s41467-020-16901-6` (2020-06-22).
  - `10.1016/j.ebiom.2019.02.009` (*EBioMedicine*, 2019; `middle`, HKBU era) -> `10.1016/j.ebiom.2020.102669` (2020-02).

## 3. Legal OA Source Data Excel OOXML Audit Denominators
| Scope | `total_with_source_data` | `confirmed_l1` | `qualified_l2` | `audited_clean` | Notes |
|---|---:|---:|---:|---:|---|
| **All career** | **4** (32 `.xlsx`) | **3** | **0** | **1** | 124 career papers scanned |
| **Corresponding / Last** | **3** | **3** | **0** | **0** | 3/3 = 100.0% L1 rate |
| **Middle** | **1** | **0** | **0** | **1** | `s41467-019-12163-z` CLEAN |

*Note*: PMC HTML returned HTTP 403 for several Wiley/AAAS/PNAS/PLOS pages; no Springer Nature or accessible OA Source Data Excel files were missed.

## 4. Confirmed Hard L1 Evidence (Raw OOXML, `<f>=0`, Benign FP Traps Excluded)
1. **`10.1038/s43587-026-01075-5` (*Nature Aging* 2026, `corresponding_last` 24/24, RESIDUAL L1 POST-CORRECTION)**
   - Workbook: `43587_2026_1075_MOESM16_ESM.xlsx` (`core.xml` modified `2026-05-29T18:16:47Z`, `<f>=0`).
   - Exact cells: `Sheet1!AJ182:AJ187` (`Normal-ST`) vs `Sheet1!AK182:AK187` (`PLX5622-ST`) — **6/6 exact float match** (`log10P = -34.2`, `<f>=0`): `1.1415938`, `1.1972089`, `1.2196108`, `1.2199548`, `1.2691248`, `1.2495492`.
2. **`10.1038/s41467-025-59861-5` (*Nature Communications* 2025, `corresponding_last`)**
   - Workbook: `41467_2025_59861_MOESM4_ESM.xlsx` (`core.xml` modified `2025-04-11T16:08:55Z`, `<f>=0`).
   - Exact cells: `Supplementary Figure 10` (`Figure S10G`), `Sox9` (`C26:F30`) vs `Acan` (`H25:K29`) — **19/20 exact match shifted up 1 row across all 4 groups** (`log10P = -40.3`, `<f>=0`; only `C29=62.3` vs `H28=92.5` differs). Plus `Sox9` Row 31 (`D31:F31 = 88.6, 36.4, 16.2`) copies Row 25 verbatim.
3. **`10.1038/s42255-024-00989-x` (*Nature Metabolism* 2024, `corresponding_last`)**
   - Workbook: `42255_2024_989_MOESM6_ESM.xlsx` (`core.xml` modified `2023-12-23T06:00:38Z`, `<f>=0`).
   - Exact cells: `Figure 3 S!G5:G74` vs `Figure 3 S!H5:H74` — two adjacent biological-replicate columns inside `rAAV-DSS-Nter-Ctrl` (`C4:J4`, n=8) are **70/70 exact 6-digit decimal identical** (`log10P = -343.75`, `<f>=0`). First 5: `108.4037`, `99.25455`, `85.67311`, `103.827`, `109.0452`; last 5: `107.7625`, `100.0328`, `89.48352`, `103.1592`, `80.43503`.

### Benign FP Traps Explicitly Excluded
- `s41467-019-12163-z`: `Fig. 1` `CRPH 12 M` CRP/TRAP repeated in `Fig. 1f` and `Supplementary Fig. 1c` (same 120-patient cohort replotted in correlation scatter panels).
- `s42255-024-00989-x` `MOESM9`: `Figure 6 C/D/E/F/G` (same 24-patient AD cohort split into AD-L vs AD-H).
- `s41467-025-59861-5`: `Figure 2!B3:B308` vs `M3:M308` (arithmetic X-axis `2.5, 7.5, 12.5, ...`).
- `s43587-026-01075-5` `MOESM16`: `B191:B230` vs `Z191:Z230` (integer indices `11, 12, ...`).
