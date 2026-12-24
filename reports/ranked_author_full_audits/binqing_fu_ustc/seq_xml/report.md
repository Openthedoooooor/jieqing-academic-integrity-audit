# Modality 2 Forensic Audit Report — Binqing Fu (`傅斌清`, USTC)

- **Rank / Overall Rank**: 147 / 149
- **Canonical Identity**: Binqing Fu (`傅斌清`), University of Science and Technology of China (USTC — Immunology / NK cells / Reproductive Immunology)
- **ORCID / OpenAlex**: `0000-0002-7713-0001` / `A5008578743`
- **Seeds**:
  - `10.1016/j.xcrm.2024.101476` (`PMC10983113`, PMID `38508138`) — **JATS XML harvested** (`ncbi_efetch`)
  - `10.1038/s41467-026-69620-9` (`PMC13021972`, PMID `41702893`) — **not yet in PMC OA XML**; legal Springer Nature OA page returned HTTP `503` (respected without bypass)
- **Verdict**: **CLEAN in harvested Modality 2 corpus (`0` confirmed L1, `0` confirmed L2)**

---

## 1. Homonym Firewall & Corpus Summary

| Metric | Count |
|---|---:|
| Total candidate records (OpenAlex author confirmed, PubMed `77`, EuropePMC `82`) | **82** |
| Accepted (USTC / ORCID / lab coauthor verified) | **80** |
| Purged (preprints lacking author affiliation metadata) | **2** |
| Accepted with PMCID | **52** |
| Seeds present in accepted corpus | **2 / 2** |

Purged records (strict affiliation firewall; zero unverified homonyms admitted):
- `2023` `10.1101/2023.11.09.566466` — *Single-cell transcriptomic analysis of immune cell...* (no affiliation metadata in preprint record)
- `2020` `10.2139/ssrn.3667681` — *Tocilizumab Ameliorates the Hypoxia in COVID-19...* (no affiliation metadata in preprint record)

---

## 2. Harvesting Coverage

| Artifact | Count |
|---|---:|
| PMC JATS XMLs harvested | **44 / 52** (`43` NCBI EFetch, `1` EuropePMC) |
| PMC JATS XMLs unavailable | **8** (`PMC13021972, PMC13589504, PMC5341928, PMC7720178, PMC7976727, PMC8042594, PMC8245401, PMC9401534`) |
| ESM files harvested (`.xlsx/.docx/.doc`) | **7** across **4** papers |

---

## 3. Oligo / Primer / siRNA / sgRNA BLAST Forensics (`blastn-short`)

- **Databases**: Local `human_transcripts` and `mouse_transcripts` (GENCODE/RefSeq) with HGNC/NCBI/MGI alias & ortholog resolution (`-num_threads 4`).
- **Oligos extracted & BLASTed**: **52** extracted (**50** unique sequences) across **6 papers** (`PMC3586714`, `PMC4408982`, `PMC6711863`, `PMC9485910`, `PMC10236629`, `PMC11994419`).
- **Manual verification**: **50/50** unique oligos (plus 2/2 20-nt CRISPR sgRNA core protospacers in `PMC10236629`) audited individually against BLAST hits and paper context.

| Check | Raw Candidates | Confirmed Findings |
|---|---:|---:|
| `F == R` identical primer pair | 0 | **0** |
| Wrong-gene specificity | 0 | **0** |
| Cross-species mismatch | 0 | **0** |
| NC-hijack (control oligo targeting real gene) | 2 | **0** (2 false positives dismissed) |
| Duplicate sequence across distinct non-paralog genes | 0 | **0** |

### Verified Oligo Panels
- **`PMC3586714`** (human qPCR): `NFIL3`, `ID2`, `PRF1`, `GZMB`, `IFNG`, `IGF1`, `IGF1R`, `IRS1`, `GAPDH` — all on-target human transcripts.
- **`PMC4408982`** (human qPCR): `CYLD` F/R — on-target human `CYLD`.
- **`PMC6711863`** (mouse siRNA): `Il-11rα #1`, `#2` — on-target mouse `Il11ra1/Il11ra2`; `mock` (`UUCUCCGAACGUGUCACGUTT`) — standard negative control with `0` human/mouse hits.
- **`PMC9485910`** (human qPCR/BCR): `IGHV4-34`, `IGHV3-30`, `IGHV1-69D`, `IGHV4-39`, `ACTB` — all on-target human transcripts.
- **`PMC10236629`** (mouse CRISPR sgRNA cloning oligos): `sgPten` core (`AGATCGTTAGCAGAAACAAA`) → `PTEN` `100.0%` (`20/20`, `mm=0`); `sgTp53` core (`CCTCGAGCTCCCTCTGAGCC`) → `TRP53` `100.0%` (`20/20`, `mm=0`).
- **`PMC11994419`** (human qPCR): `ACTB`, `IL1R2`, `IL1B`, `IL6`, `TNF`, `CXCL8 (IL8)`, `MME (CD10)` — all on-target human transcripts.

### Dismissed NC-Hijack False Positives (`0% FP`)
- `PMC3586714` (`CTGCTTTAACGGAAGTGTCAGA` → human `NFIL3`): inline context window captured the preceding phrase `"...internal normalization control..."`.
- `PMC4408982` (`TCAGGCTTATGGAGCCAAGAA` → human `CYLD`): same preceding phrase `"...internal normalization control..."`.

---

## 4. ICLAC v14 Table-1 Misidentified Cell Lines (`L2`)

- **Register**: ICLAC v14 Table 1 (`no_authentic_stock`, **560** raw entries, **494** non-ambiguous regex patterns).
- **Raw hits**: **4** (all `CCL3` in non-Methods Results sections of `PMC11332207`, `PMC5593622`, `PMC7413381`, `PMC8854499`).
- **Disposition**: **4/4 FALSE POSITIVES** — gene-symbol collision with the chemokine *C-C motif chemokine ligand 3* (`CCL3`), not experimental use of a misidentified cell line.
- **Confirmed ICLAC v14 Table-1 `L2` findings**: **0**.

---

## 5. Inline `statcheck` & Clinical/Table Math

| Check | Scanned / Tested | Confirmed Issues |
|---|---:|---:|
| APA-style inline `t`/`F`/`χ²`/`r` triples (`statcheck`) | 0 across 44 XMLs | **0** |
| Impossible inline p-values (`p > 1` or `p = 0.000`) | 44 XMLs | **0** |
| Clinical/table `n (%)` vs header `n=` (>1.0 pp tolerance) | 8 cells | **0** |

---

## 6. Limitations

- `8` of `52` PMCID-bearing papers (including Seed 2 `10.1038/s41467-026-69620-9` / `PMC13021972`, 2026) were not yet available in PMC OA JATS XML; legal Springer Nature OA fetch for Seed 2 returned HTTP `503`.
- Many publisher-hosted supplementary `.docx`/`.xlsx`/`.pdf` files (`mmc*`, `MOESM*`) are not mirrored in PMC/EuropePMC open APIs; `7` ESM files across `4` papers were harvested and scanned cleanly.
