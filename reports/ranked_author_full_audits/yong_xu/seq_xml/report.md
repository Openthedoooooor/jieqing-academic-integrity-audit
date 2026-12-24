# Full-Career Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit — Yong Xu (徐涌)

- **ORCID:** `0000-0003-1470-9371` | **OpenAlex:** `A5005324730`
- **Affiliations:** Nanjing Medical University (Key Laboratory of Targeted Intervention of Cardiovascular Disease) / Liaocheng University (Institute of Biomedical Research)
- **Homonym Hygiene:** Strict exclusion applied — **69** homonymous records purged (including Baylor College of Medicine neuroendocrinology homonym and unrelated institutional homonyms).
- **Corpus Coverage:** **287** confirmed high-confidence papers (`137` with PMCID; `134/137` JATS XML full texts downloaded; `133` scanned; `31` supplementary links returned PMC HTML interstitials and were cleanly skipped).
- **Oligo & BLAST Scope:** `64` papers with extracted oligos (`785` occurrences; `580` unique sequences BLASTed on fast local Human+Mouse RefSeq RNA DB with HGNC/MGI alias resolution); `184` unique `(paper, gene, F, R)` primer pairs audited (`6` ChIP skipped, `142` both matched, `0` F==R identical).

## Executive Findings

1. **14 Confirmed `L1_SEQ_BLAST` Wrong-Gene Primer Papers** (**11 last-author**, **3 middle-author**; `13` distinct mislabeled primer pairs across `21` paper-pair occurrences; **0 retracted**, **1 corrected** [`10.3389/fcell.2020.00569` -> `10.3389/fcell.2021.650029`]):
   - **Recurrent `human BRG1 (SMARCA4)` -> `ARL6IP5` (`NM_006407.4`, 117 bp, 0/0 mm, `plus`/`minus`) in 8 separate last-author papers (2020–2021):** `F=TCATGTTGGCGAGCTATTTCC`, `R=GGTTCCGAAGTCTCAACGATG`.
     - `10.3389/fcell.2020.00340` (`PMC7237740`, *seed*)
     - `10.3389/fcell.2020.00569` (`PMC7358314`, *corrected*)
     - `10.1038/s41419-020-02744-y` (`PMC7368857`)
     - `10.3389/fcell.2020.00774` (`PMC7443572`) — also `Pp2ca -> Ppp2cb` (`NM_017374.4`, 98 bp, 0/0 mm)
     - `10.3389/fcell.2020.587502` (`PMC7858674`)
     - `10.3389/fcell.2021.622866` (`PMC7947303`)
     - `10.3389/fcell.2021.617073` (`PMC8012493`)
     - `10.1016/j.redox.2021.102079` (`PMC8406035`, *seed*) — also `Ccl7 -> Ccl9` (`NM_011338.2`, 195 bp, 0/0 mm)
   - **Recurrent Substring-Search Bug (`Ccnb1` -> `Ccnb1ip1`, `Cdk1` -> `Cdk14`, `Cdc25` -> `Ccdc25`, `Il6` -> `Ppil6`, `Tnfa` -> `Tnip3`, `Tbk1` -> `Tbkbp1`):**
     - `10.3389/fcell.2021.705302` (`PMC8377418`, last, *seed*): `mouse Ccnb1 -> Ccnb1ip1` (`NM_001111119.1`, 107 bp, 0/0 mm) + `mouse Cdk1 -> Cdk14` (`NM_011074.4`, 90 bp, 0/0 mm)
     - `10.3389/fcell.2021.745985` (`PMC8517266`, last): `mouse Tbk1 -> Tbkbp1` (`NM_001372527.1`, 217 bp, 0/0 mm) + `mouse Src -> Csk` (`NM_001304761.2`, 130 bp, 0/0 mm)
     - `10.1038/s41389-019-0174-7` (`PMC6834663`, last): `mouse Ccnb1 -> Ccna2` (`NM_009828.3`, 125 bp, 0/0 mm)
     - `10.1016/j.jhepr.2023.100724` (`PMC10206499`, middle): `mouse Il6 -> Ppil6` (`NM_001408002.1`, 101 bp, 0/0 mm) + `mouse Tnfa -> Tnip3` (`NM_001001495.3`, 116 bp, 0/0 mm)
     - `10.1038/s41419-023-05896-9` (`PMC10290656`, middle): `mouse Ccnb1 -> Ccnb1ip1` (`NM_001111119.1`, 107 bp, 0/0 mm)
     - `10.1016/j.apsb.2023.10.011` (`PMC10793099`, middle): `mouse Cdc25 -> Ccdc25` (`NM_145944.5`, 125 bp, 0/0 mm) + `mouse Ccnb1 -> Ccnb1ip1` (`NM_001111119.1`, 107 bp, 0/0 mm) + `human CCNB1 -> CCNB1IP1` (`NM_182849.3`, f_mm=0 21/22nt, r_mm=0 22/22nt) + `mouse Cdk1 -> Cdk14` (`NM_011074.4`, 81 bp, 0/0 mm)
   - **Seed DOI Re-verification:** `3/3` BLAST seed DOIs confirmed L1 (`10.1016/j.redox.2021.102079`, `10.3389/fcell.2020.00340`, `10.3389/fcell.2021.705302`). The 4th seed DOI (`10.1002/advs.202101957`, *CV/Image Forensics seed*, corrected `10.1002/advs.202201652`) is **SEQ CLEAN**.

2. **ICLAC v14 Table-1 Body Scan (`529` guarded patterns): `4` `DEMOTE_TO_L2` papers** (`0` false STR claims; `1` FP acquitted: `CCL3` gene symbol in `PMC5428227`):
   - `10.1186/1756-9966-30-86` (`PMC3193167`, 2011): `SGC-7901` (`ICLAC-00577`, HeLa)
   - `10.18632/oncotarget.3133` (`PMC4466682`, 2015): `BGC-823` (`ICLAC-00570`, HeLa) & `SGC-7901` (`ICLAC-00577`, HeLa)
   - `10.1186/s12885-019-5665-6` (`PMC6521381`, 2019): `SPC-A1` (`ICLAC-00608`, HeLa)
   - `10.1186/s12885-022-10465-y` (`PMC9896811`, 2023, corrected `10.1186/s12885-023-10969-1`): `5-8F` (`ICLAC-00596`, HeLa) & `CNE-2` (`ICLAC-00474`, HeLa)

3. **Closed-Form Table Math Audit:** `58` tables scanned (`16` OR/HR/RR CI checks, `115` `n (%)` checks) -> **`0` confirmed errors** (`1` FP acquitted: `PMC6521381` Table 1 colspan header shift).

4. **Benign Exclusions (0% FP Enforcement):** `MIP1 -> Ccl3` (`NM_011337.2`, alias), `SREBP1A -> SREBF1` (isoform alias), `CGC -> GM26917` (regex artifact on 18S rRNA), and `BNP`/`PDE5A` (rat, out-of-DB species) were all excluded.
