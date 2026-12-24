# Modality 2 Audit Report — Rank 102: Guangshuo Ou (`欧光朔`)

- **Affiliation**: Tsinghua University / Center for Life Sciences
- **ORCID**: `0000-0003-1512-7824` | **OpenAlex**: `A5084028363`
- **Seeds**: `10.1038/s41467-026-78399-8` (`PMC13771016`, 2026, `last/corresponding`), `10.1371/journal.pbio.3000369` (`PMC6655744`, 2019, `last/corresponding`)
- **Overall Verdict**: **CLEAN (`0` L1 hits, `0` L2 hits across all 48 full-text JATS XMLs)**

## 1. Corpus & Denominators

- **PubMed broad candidates**: `143` (`103` strictly verified to Guangshuo Ou; `40` homonym collisions rejected)
- **Verified papers with PMCID**: `65`
- **Full-text JATS XMLs scanned**: **`48 / 65`** (`16` abstract/no-body, `1` unavailable)
- **ESM links in XML**: `116` (`0` direct binary downloads via EuropePMC/PMC `/bin/`; all XML-embedded table/methods oligos were audited directly)
- **PubMed bibliographic notices**: `0` retractions; `3` prior publisher Errata (`PMC11879458` 2025 *NAR* [middle], `PMC9525525` 2022 *Cell Regen* [last/corresponding], `PMC7298308` 2020 *EMBO J* [last/corresponding])

### Era & Role Split
- **Verified corpus (`n=103`)**:
  - Role: `last/corresponding`: `69`, `middle`: `30`, `first`: `4`
  - Era: `2009-2016`: `25`, `2017-2021`: `22`, `2022-2026`: `56`
- **Full-text XMLs audited (`n=48`)**:
  - Role: `last/corresponding`: `30`, `middle`: `16`, `first`: `2`
  - Era: `2009-2016`: `7`, `2017-2021`: `3`, `2022-2026`: `38`
  - Organism split: `c_elegans`: `39`, `mammalian`: `7`, `other_or_mixed`: `2`

## 2. Verification Results (0% FP Gate)

| Sub-Modality | Clean Denominator | Raw Alerts | Verified Hits | Notes |
|---|---:|---:|---:|---|
| **ICLAC v14** (`608` records / `610` hyphen-norm patterns) | `48 / 48 (100.0%)` | `12` | **`0`** | All 12 cleared as FP traps: `HEK`→`HEK-293T`/`293F` (3), `NCI`→`NCI-N87` (1), surnames `Cole`/`Yap`/`Yamada` (4), proteins/domains `EB3`/`SH3`/`YAP` (3), color `Grey` (1) |
| ***C. elegans*-safe oligos** | `8 / 8 papers (100.0%)` | `0` | **`0`** | `72` unique oligos strictly segregated from human/mouse BLAST; `0` same-row `F==R` duplicates; `0` homopolymer garbage; `6` reused across `PMC12776066`/`PMC13319838` |
| **Mammalian oligos (`blastn-short`)** | `4 / 4 papers (100.0%)` | `14` | **`0`** | `45` oligos blasted (`-num_threads 4`): `30` exact human, `1` exact mouse, `4` `pLKO-EFNA1` shRNA hairpins (`21/21` exact `EFNA1` stem), `9` zebrafish MOs/primers (`PMC12635215`), `1` Illumina `Tn5ME-A` adapter (`PMC13168523`) |
| **`statcheck` / `frac-pct` / CI math** | `48 / 48 (100.0%)` | `0` | **`0`** | `0` `statcheck` discrepancies, `0` fraction-pct mismatches (`>1.5 pp`), `0` OR/HR/RR CI containment errors |

## 3. Live Crossref Check
Checked all 4 mammalian-oligo papers (`10.1002/advs.202400569`, `10.1038/s44318-025-00363-x`, `10.1038/s44319-025-00597-0`, `10.1038/s41419-026-08678-1`) plus both seeds (`10.1038/s41467-026-78399-8`, `10.1371/journal.pbio.3000369`): **0 retractions, 0 new errata** (`10.1371/journal.pbio.3000369` has only a `new_version` publisher metadata update dated `2019-07-24`).

## 4. Hygiene & Scope Note
- `0` server home-path leaks and `0` raw emails in all synced deliverables.
- Bulky temporary files (`xmls/`, `esm/`, `blast_*.tsv`, `mm_oligos.fa`) cleaned on R1.
- Note: Direct ESM `.docx`/`.xlsx` binary attachments could not be retrieved via EuropePMC/PMC `/bin/` URLs; findings apply strictly to the `48` full-text JATS XMLs audited.
