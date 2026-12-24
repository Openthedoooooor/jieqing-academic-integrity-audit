# Rank 96 — Bo Tang (`唐波`, Shandong Normal University / Laoshan Laboratory)
## Modality 2 Audit: Primer/siRNA/sgRNA BLAST + ESM + PMC JATS XML ICLAC v14 & Math

- **ORCID**: `0000-0002-8712-7025` | **OpenAlex**: `A5100679233`
- **Seeds**: `10.1038/s41467-025-63749-9` (`PMC12485038`, 2025, CLEAN) | `10.1038/s41467-026-71350-x` (`PMC13237280`, 2026, CLEAN)
- **Corpus Firewall**: `849` EPMC candidates -> **`174` homonyms purged** -> `4` errata/correction notices skipped -> `671` verified non-notice publications -> **`121` verified OA PMC JATS XMLs** (`22` ESM files downloaded across `11` papers; `0` XML fetch failures).

### Executive Summary (Calibrated, 0% FP Gate)

| Modality | Scanned Denominator | Verified Findings | Clean Denominator | Tier |
|---|---:|---:|---:|---|
| Biological Primer/siRNA/sgRNA BLAST | `121` XML + `22` ESM (`2` bio oligos; `9` synthetic nanoprobes firewalled) | **`0`** wrong-target / `F==R` | **`121/121` (100.0% CLEAN)** | `L1` |
| Clinical/ML Math & `statcheck` | `121` XML (`1/121` contains inline `p`-value; `0` APA `t/F/chi2/OR/HR/RR`) | **`0`** errors | **`121/121` (100.0% CLEAN)** | `L2` |
| ICLAC v14 Misidentified Cell Lines | `121` XML (`608` register entries: `560` T1, `48` T2; `38` raw hits -> `18` FP/citation/review purged) | **`16` unique primary papers** (`20` pairs; `15` last/2nd-last, `1` middle; `0` false STR claims) | **`105/121` (86.8% CLEAN)** | `L2` |

### Biological Primer Verification (CLEAN)
- Only 1 paper (`PMC6613566`, 2019) contained explicit biological gene-targeting primers: `HOTTIP` forward (`CCTAAAGCCACGCTTCTTTG`) and reverse (`TGCAGGCTGGAGATCCTACT`). Both matched human `HOTTIP` (`ENSG00000243766.8`, lncRNA; `HOTTIP` referenced 54× in XML). **0 L1 hits.**
- **Chemistry/Bioimaging Firewall**: `9` synthetic DNA nanoprobe / aptamer / hairpin / biosensor strands were explicitly segregated and NOT misclassified as wrong-target RT-qPCR primers.

### Verified Primary Wet-Lab ICLAC v14 Table-1 Cell-Line Uses (`L2`, Not `L1` Fabrication)
Across `121` OA PMC papers, **`16` unique primary experimental papers** (`20` cell-line-paper pairs) used ICLAC v14 Table-1 misidentified cell lines (primarily `HL-7702`/`L-02`/`L02` as putative 'normal human hepatocytes', plus `SMMC-7721` and `BGC-823`). **Zero** papers contained false `'no misidentified / STR-authenticated'` declarations. Harmonized strictly as **`L2`** (common historical hepatoma/gastric-cancer cell-line sourcing defect in Chinese bioimaging literature, NOT evidence of data fabrication).

| Year | PMCID | DOI | Role | ICLAC ID | Cell Line (`canonical`) | Matched Token | Count |
|---|---|---|---|---|---|---|---:|
| 2025 | `PMC12406947` | `10.1039/d5sc04436g` | last | `ICLAC-00554` | `SMMC-7721` | `SMMC-7721` | 2 |
| 2024 | `PMC11575585` | `10.1039/d4sc04962d` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2024 | `PMC10755098` | `10.1016/j.redox.2023.102969` | last | `ICLAC-00575` | `L-02` | `L-02` | 3 |
| 2023 | `PMC10510312` | `10.1021/jacs.3c04303` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2022 | `PMC9354259` | `10.1021/jacs.2c03832` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 2 |
| 2022 | `PMC8759067` | `10.1021/jacs.1c07954` | middle | `ICLAC-00575` | `L-02` | `HL-7702` | 11 |
| 2021 | `PMC8179478` | `10.1039/d0sc05937d` | second_last | `ICLAC-00575` | `L-02` | `HL-7702` | 4 |
| 2020 | `PMC8163019` | `10.1039/d0sc02922j` | last | `ICLAC-00554` | `SMMC-7721` | `SMMC-7721` | 3 |
| 2020 | `PMC8163019` | `10.1039/d0sc02922j` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 7 |
| 2020 | `PMC7164213` | `10.1186/s12951-020-00617-2` | last | `ICLAC-00570` | `BGC-823` | `BGC-823` | 4 |
| 2020 | `PMC7164213` | `10.1186/s12951-020-00617-2` | last | `ICLAC-00575` | `L-02` | `L02` | 4 |
| 2019 | `PMC7066677` | `10.1039/c9sc04384e` | last | `ICLAC-00554` | `SMMC-7721` | `SMMC7721` | 4 |
| 2019 | `PMC7066677` | `10.1039/c9sc04384e` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2019 | `PMC6735366` | `10.7150/thno.34837` | last | `ICLAC-00570` | `BGC-823` | `BGC-823` | 2 |
| 2019 | `PMC6735366` | `10.7150/thno.34837` | last | `ICLAC-00575` | `L-02` | `L02` | 23 |
| 2019 | `PMC6592181` | `10.7150/thno.33783` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 7 |
| 2018 | `PMC5869990` | `10.1039/c7sc03878j` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2017 | `PMC5642195` | `10.1039/c7sc02330h` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 6 |
| 2017 | `PMC5427680` | `10.1039/c6sc04293g` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 2 |
| 2016 | `PMC5964966` | `10.1039/c5sc04099j` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 3 |

### Purged False Positives & Non-Primary Citations (`18` Raw Hits Excluded)
- **Journal DOI collision (`2`)**: `cac2` (`10.1002/cac2.*`, *Cancer Communications*).
- **Author surname collision (`7`)**: `McCoy` (`4`), `Yamada` (`3`) in bibliography.
- **Review / reference-only mentions (`9`)**: `MDA-MB-435S` (`PMC12536447`), `SMMC-7721` (`PMC11503663`, `PMC6585876`), `BCap-37`/`BEL7402`/`HL-7702` (`PMC11177268` *Chem. Rev.*), `LO2` (`PMC8442704` review), `SGC-7901`/`L02` (`PMC8163445` review).

### Skipped Notices / Errata (`4`)
- `2025` `10.1038/s41467-025-61100-w` (Author Correction)
- `2021` `10.7150/thno.56023` (Erratum)
- `2018` `10.1039/c8sc90012d` (Correction)
- `2021` `10.1039/d1cc90224e` (Correction)
