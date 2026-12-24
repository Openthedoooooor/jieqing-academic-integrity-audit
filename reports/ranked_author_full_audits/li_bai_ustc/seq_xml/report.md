# Rank 117 — Li Bai (`白丽`, USTC / formerly UChicago Albert Bendelac lab): Modality 2 Audit

- **ORCID**: `0000-0002-9028-1920` | **OpenAlex**: `A5017258526`
- **Seeds**: `10.1038/s41467-020-14332-x`, `10.1038/s41467-024-45208-z`
- **Overall Verdict**: **CLEAN (`0` L1, `0` L2, `0` L3)**

## 1. Corpus Disambiguation & Homonym Firewall
- **Verified career papers**: `58` (2007–2026; `10` co-authored with Albert Bendelac)
- **Purged homonyms / unverified**: `3` (`10.1111/cei.12907`, `10.1016/j.esmoop.2021.100341`, `10.1158/1541-7786.mcr-24-0499`)
- **Era split**: `USTC_China = 47`, `UChicago_US = 6`, `US_China_collab = 5`
- **Authorship role split**: `first = 6`, `corresponding = 2`, `last = 19`, `middle = 31`

## 2. Clean Denominators & Modality Coverage
- **PMCID candidates**: `30/58`
- **PMC JATS XMLs fetched & audited**: **`22/30`** (`21` EuropePMC/NCBI + `1` AWS S3 `pmc-oa-opendata`)
- **Non-PDF OA ESM files scanned**: **`5`** (all fetched via AWS S3 `pmc-oa-opendata`; Springer CDN returned HTTP 503)
- **Oligo / BLAST (`blastn-short`, Human/Mouse/Rat RefSeq)**: **`7`** papers with harvestable oligos, **`49`** oligo instances (**`49`** unique seqs blasted) → **`7/7 CLEAN`**
- **ICLAC v14 (`608` entries: T1=`560`, T2=`48`)**: **`22/22 CLEAN`**
- **Clinical/ML Math (`statcheck`, fraction-pct, OR/HR/RR CI)**: `0` raw flags (`statcheck_tested=0`, `frac_tested=0`, `ci_tested=0`)

## 3. Raw Alert Triage (14/14 Cleared as Benign FPs)
- **Wrong-target raw alerts (10 → 0 verified)**:
  - `PMC2118556` (1): `CTCTGGAAAGCTGTGGCGTGATGG` matches *Rattus norvegicus* `Gapdh` (`XR_015675015.1`, 24/24, 0 mm).
  - `PMC3743557` (5): Inline labels `(Vδ1)`, `(Cδ)`, `(Vγ3)`, `(Vγ9)`, `(Cγ)` appeared *after* sequences; all 5 match `TRDV1`, `TRDC`, `TRGV3`, `TRGV9`, `TRGC1/2` at 100%.
  - `PMC5670109` (2): Unicode `β-actin` primers; both match mouse `Actb` at 100%.
  - `PMC7552397` (2): `actin` primers; both match human `ACTB` at 100%.
- **Cross-species raw alerts (1 → 0 verified)**:
  - `PMC2118556` (1): Rat `mttp` siRNA `CCTCTGGAACCACCAATGA`; `Mttp` is absent from the local rat DB while matching conserved human `MTTP` (18/18, 100%).
- **NC-hijack raw alerts (1 → 0 verified)**:
  - `PMC6199378` (1): `drd1 F` (`GGATGTGCATCGAGGTGAATG`, 100% mouse `Drd1`); preceding sentence mentioned 'internal control gene' for Actin.
- **ICLAC v14 raw alerts (2 → 0 verified)**:
  - `PMC2118556`: `MDS` = `MDS Nordion` (Gammacell 40 cesium irradiator manufacturer).
  - `PMC5227332`: `T-1` = `γδT-1` (IFN-γ–producing γδ T-cell subset).

## 4. Live Crossref Status Check
- Checked 10 key DOIs (both seed DOIs, all 7 oligo-bearing papers, and `10.1038/s41467-026-69000-3`): **0 retractions**.
- Existing publisher notice: `10.1038/ncomms13839` (`PMC5227332`, middle author) has erratum `10.1038/ncomms15265`.
