# R37 Guozhi Xiao (肖国芝) — Full-Career Legal OA Primer/Oligo BLAST & PMC JATS XML Audit

- **Author**: Guozhi Xiao (肖国芝), Southern University of Science and Technology (SUSTech)
- **ORCID**: `0000-0002-4269-2450` | **OpenAlex**: `A5043349197`
- **Shared-Lab Anchor**: Stratified by `shared_with_Xiaochun_Bai` vs `independent_of_Xiaochun_Bai`

## Denominator & Coverage
- **Disambiguated career papers**: `245` (`32` shared with Xiaochun Bai, `213` independent; `0` homonyms added from EuropePMC cross-check)
- **Papers with PMCID**: `164` (`6` newly resolved via EuropePMC)
- **PMC JATS XML downloaded & parsed**: `130` (`98` EuropePMC, `32` NCBI efetch, `34` unavailable; `12` shared with Xiaochun Bai, `118` independent)
- **Supplementary file note**: `94` extension-matched supplementary links were probed across `36` PMC articles, but direct PMC/EuropePMC downloads returned `1.8 KB` HTML redirect pages (`from_supp=0`).

## Summary Verdict
| Dimension | Screened | Confirmed Flags | Shared w/ Xiaochun Bai | Independent |
|---|---:|---:|---:|---:|
| Primer/siRNA/shRNA/sgRNA BLAST (`15–60 nt`) | `1,733` records (`1,572` unique seqs) | **2 L1** wrong-gene primer pairs | `0` | **2** |
| Verbatim `F == R` duplicate primers | `1,733` records | `0` | `0` | `0` |
| ICLAC v14 Table-1 body scan (560 entries) | `130` JATS XMLs (`13` raw hits) | **0 L2** experimental | `0` | `0` |
| Closed-form OR/HR/RR/CI/p & statcheck | `130` JATS XMLs | `0` | `0` | `0` |

## Confirmed BLAST L1 Findings (2 — Both Independent of Xiaochun Bai)

1. **`PMC12164078`** — *Journal of Nanobiotechnology* (2025) | `10.1186/s12951-025-03474-z` | Role: `co_corresponding_mid` | `independent_of_Xiaochun_Bai`
   - **Location**: Table — *Primer sequences used for RT-qPCR*
   - **Declared**: `CS` (Citrate Synthase)
     - F: `CGGCTACCACATCCAAGGAA` (`20 nt`)
     - R: `GCTGGAATTACCGCGGCT` (`18 nt`)
   - **Actual Target**: **18S ribosomal RNA** (`RNA18SN3`/`RNA18SN5`, human `NR_146152.1` pos `450–469` (+) and `636–619` (−), **187 bp amplicon**, 100% / 0 mismatches; identical 187 bp match in rat `Rn45s` `NR_046239.1`). **0 hits to `CS`**. Live NCBI QBLAST confirmed F primer (`RID: JT695DTC014`, 100% 18S ribosomal RNA).
   - **Verdict**: **L1 Confirmed (Wrong-Gene Primer Pair)**.

2. **`PMC13050506`** — *JBMR Plus* (2025) | `10.1093/jbmrpl/ziaf163` | Role: `co_corresponding_mid` | `independent_of_Xiaochun_Bai`
   - **Location**: Table — *PCR primers.*
   - **Declared**: `Integrin α5` (`Itga5`, **Mouse**)
     - F: `CACTTTGGGCTGTGGAATCG` (`20 nt`)
     - R: `TGCCAAGATGATCACCCACA` (`20 nt`)
   - **Actual Target**: **Mouse `Itgav` (Integrin αv)** (`NM_008402.4` pos `2971–2990` (+) and `3271–3252` (−), **301 bp amplicon**, 100% / 0 mismatches; also `NM_001398691.1`). **0 hits to `Itga5`**. Note that a *different* mouse `Integrin αv` primer pair and a human `Integrin α5` (`ITGA5`) primer pair appear separately in the same table.
   - **Verdict**: **L1 Confirmed (Wrong-Gene Primer Pair)**.

## Minor Table Typos (Not L1)
- **`PMC6984599`** (*Autophagy*, 2019, `10.1080/15548627.2019.1606647`, `middle`, `shared_with_Xiaochun_Bai`): Rat primer table lists `Arf6` while both primers (`ATCACCTGCTATTACCAGCTACCAC` / `TGACCTGACAGTCAATCTGCATC`) match rat **`Atf6`** (25/25 & 23/23, 0 mm). Mouse table directly below correctly lists `Atf6`, and the article body mentions `ATF6` 11 times (`ARF6` 0 times outside this table cell). Classified as single-letter typo (`L3`).
- **`PMC6246803`** (*J Cell Physiol*, 2018, `10.1002/jcp.27043`, `middle`, `independent_of_Xiaochun_Bai`): Label reads `Adamtd5, reverse`; sequence matches mouse **`Adamts5`** (22/22, 0 mm). Single-letter typo (`L3`).

## ICLAC v14 Table-1 Triage (0 Confirmed L2)
All `13` raw body matches were manually inspected and excluded as false positives:
- `HEK` (`PMC10646818`, `shared_with_Xiaochun_Bai`): abbreviation for human embryonic kidney (`HEK293`), not ICLAC-00063.
- `HEK-293F` (`PMC12665141`), `NCI-H358` (`PMC6381112`): distinct non-ICLAC lines.
- `BTB` (`PMC10651173`), `YAP` (`PMC5881491`, `PMC7280204`, `PMC9326421`, `PMC12665141`), `AKI` (`PMC13050450`), `CMP` (`PMC7280204`), `NCI` (`PMC3518428`), `MA1-06110` (`PMC12488962`): protein domains/proteins/disease/antibody catalog IDs/reagent source.
- `MDA-MB-435` (`PMC5983729`): single citation inside a `review-article`, not experimental use.

## Closed-Form Math & Statcheck
- `0` OR/HR/RR/CI/p-value inconsistencies and `0` `t`/`F`/`χ²` statcheck mismatches across all `130` JATS XML full texts.
