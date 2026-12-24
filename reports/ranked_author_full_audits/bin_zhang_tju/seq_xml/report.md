# Rank 95: Bin Zhang (`张兵`, Tianjin University) — Modality 2 Chemistry-Safe PMC JATS XML Audit

- **Anchor Identity**: ORCID `0000-0003-0542-1819` | OpenAlex `A5100667648` | Dept. of Chemistry / Institute of Molecular Plus, Tianjin University
- **Seeds**: `10.1038/s41467-025-65333-7, 10.1038/s41467-026-71016-8`
- **Homonym Firewall**: `155` raw candidates → **`135` verified TJU Chemistry papers**, **`20` purged homonyms/non-TJU records**
- **Purged Breakdown**: `{'ambiguous_or_non_chem': 19, 'non_tju_aff': 1}`
- **OA JATS XML Cohort**: `31` / `36` PMCID papers successfully parsed (`esm_office_scanned = 1`)

## Seed Paper Status

| DOI | PMCID | PMID | Year | Journal | Role | XML Status |
|---|---|---|---|---|---|---|
| `10.1038/s41467-025-65333-7` | `PMC12644465` | `41286262` | 2025 | Nature communications | corresponding_or_last | downloaded |
| `10.1038/s41467-026-71016-8` | `PMC13187258` | `41896244` | 2026 | Nature communications | corresponding_or_last | downloaded |

## Modality 2 Screening Results (Chemistry-Safe, 0% FP Guardrails)

| Sub-check | Denominator / Checked | Raw / Suppressed FPs | Verified / Flagged |
|---|---:|---:|---:|
| **ICLAC v14 Cell Lines** (`608` entries: T1=560, T2=48) | `31` XMLs | `635` raw / `635` suppressed | **`0`** |
| **Oligo / Primer BLAST** (`blastn-short`, human+mouse RefSeq) | `31` XMLs + `1` ESM Office | — | **`0` oligos extracted / 0H + 0M hits** |
| **Closed-form `statcheck`** (t, F, r, chi2) | `0` tests | — | **`0`** |
| **Fraction / Percentage Consistency** | `0` pairs | — | **`0`** |
| **Faradaic Efficiency (>101.5% w/ error bar)** | `0` mentions | — | **`0`** |
| **Crossref Notices (Retraction/Erratum/Corrigendum)** | `31` XMLs | — | **`1`** |

## Clean Denominator (Pre-Manual Review)
- **Strictly Clean**: `31 / 31` (`100.0%`)
- **L2 Review Candidates**: `0`
- **L3 / Manual Triage Candidates**: `0`
