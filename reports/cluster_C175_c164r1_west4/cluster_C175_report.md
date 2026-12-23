# Cluster C175 Report: C164 Ring-1 Escalation + 4 Western/Borderland Double-First-Class Universities Ring-3

- **Server**: R2 (`~/audit_C175_c164r1_west4/`, `max_workers=6`)
- **Exclusion Shield**: `61,682` DOIs / `66,048` PMIDs / `25,865` PMCIDs (merged from `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, all 29 local `M5/C15*/C16*/C17*` folders, and 75 R2 manifests)
- **Zero-Overlap Assertion**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` (**PASSED**)
- **Totals**: `512` non-seed OA XMLs audited | **`72` Excel papers** (`245` workbooks scanned) | `41` auto-flagged | **`0` verified new L1** | **`0` verified new L2** | `0` confirmed closed-form XML | `0` experimental ICLAC v14 Table-1 hits

## Executive Finding
Under strict 0.0% false-positive raw-OOXML and physical-science trap verification, **all 72 non-seed Excel papers (245 workbooks)** across both C164 Ring-1 PI escalations (`10` Excel papers) and the four Western/Borderland Double-First-Class universities (`62` distinct primary-last PIs) are **CLEAN (0/72 verified L1/L2)**.

Crucially, for **Guizhou University (`GZU_R3`)** — previously hit twice in *Nature Communications* 2026 by M5 and C153 — auditing `20` independent primary-last PIs (`60` workbooks) yielded **0/20 L1/L2 (100% clean)**, indicating those prior hits reflect localized PI-group clusters rather than campus-wide systemic prevalence.

## Per-Hub Denominators & Results

| Arm | Hub | Screened OA | Excel Papers | Distinct Last PIs | Workbooks | Auto-Flagged | Verified L1 | Verified L2 | L1 Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Arm1_C164_Escalation` | `LIMIN_WU_R1` | 32 | 6 | 1 | 33 | 5 | 0 | 0 | 0.00% |
| `Arm1_C164_Escalation` | `RUITING_GAO_R1` | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0.00% |
| `Arm1_C164_Escalation` | `LEI_WANG_IMU_R1` | 4 | 1 | 1 | 3 | 1 | 0 | 0 | 0.00% |
| `Arm1_C164_Escalation` | `ZHU_LIU_R1` | 27 | 3 | 1 | 3 | 1 | 0 | 0 | 0.00% |
| `Arm2_Ring3_West4` | `GZU_R3` | 131 | 20 | 20 | 60 | 8 | 0 | 0 | 0.00% |
| `Arm2_Ring3_West4` | `YNU_YNAU_R3` | 59 | 14 | 14 | 21 | 10 | 0 | 0 | 0.00% |
| `Arm2_Ring3_West4` | `NXU_R3` | 107 | 13 | 13 | 74 | 7 | 0 | 0 | 0.00% |
| `Arm2_Ring3_West4` | `QHU_R3` | 149 | 15 | 15 | 51 | 9 | 0 | 0 | 0.00% |
| `Arm1_Subtotal` | `C175_ARM1_SUBTOTAL` | 66 | 10 | 4 | 39 | 7 | 0 | 0 | 0.00% |
| `Arm2_Subtotal` | `C175_ARM2_SUBTOTAL` | 446 | 62 | 62 | 206 | 34 | 0 | 0 | 0.00% |

## Key 0.0% False-Positive Rejections
- **IEEE-754 Binary64 Decimal Noise (`V2_TAIL`)**: `PMC13521955` (*Nat Commun* 2026, Limin Wu), `PMC12006391` (*Nat Commun* 2025, NXU), `PMC13392422`/`PMC12989454`/`PMC12432115`/`PMC13542280`/`PMC12354917` (YNU/YNAU), `PMC13057100` (QHU) — all triggered by 1-dp IEEE-754 tails (e.g. `.4000000000001`, `.8999999999999`).
- **Physical/Bio Trap Rejections**:
  - `PMC13039870` (`LIMIN_WU_R1`, Fig. 5g): uniform voltage-sweep x-axes (`-3.00, -2.95, ...` vs `-3.0, -2.9, ...`).
  - `PMC12804986` (`LIMIN_WU_R1`, a–d cols I–M): discrete bin quantization (`k * 0.5 / 101`).
  - `PMC13044306` (`GZU_R3`, 3e/5e/5f/S29/S33): shifted/uniform x-axes (step `0.7208`, `0.0493`).
  - `PMC13834232` (`YNU_YNAU_R3`, Fig. S25): TDOS spin-down mirror (`slope = -1.0`).
  - `PMC12895662` (`YNU_YNAU_R3`, Table S15): `Flowering rate (%) = (100/30) * count` (`slope = 3.33333333`).
  - `PMC8169923` (`NXU_R3`, S2-F2/F3): 1 Mb genomic sliding windows (`+1,000,000 bp`).
  - `PMC11436862` (`QHU_R3`): Storey `qvalue = pi0 * p.adjust` (`slope = 0.5816`).
- **XML Closed-Form & ICLAC v14 Table-1 Rejections**:
  - `PMC13685987` (`GZU_R3`, Table 3): regex misparsed `Recall: 100%`; true harmonic mean of `P=0.8015, R=1.00` is `0.8898 ≈ 89%`.
  - `PMC11262338` (`LIMIN_WU_R1`, Table 2): homonym clinical meta-analysis (Fudan Zhongshan Hospital, not Materials Prof. Limin Wu); minor arithmetic typo `211/258 (83.4%)` vs `81.78%`.
  - `PMC12218016` (`YNU_YNAU_R3`): `'Hep1, Hep2, and Hep6'` hepatocyte subpopulations (not `HEp-2` cell line).
  - `PMC12311952` (`QHU_R3`): `BGC-823` cited solely from prior literature `[bib18]`, not used experimentally.
