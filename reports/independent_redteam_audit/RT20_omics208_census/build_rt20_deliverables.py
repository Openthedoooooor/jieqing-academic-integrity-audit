#!/usr/bin/env python3
import json
from collections import Counter
from datetime import datetime, timezone

BASE = r"d:\coding\论文审查\reports\independent_redteam_audit\RT20_omics208_census"

with open(f"{BASE}\\rt20_input.json", encoding="utf-8") as f:
    papers = json.load(f)
with open(f"{BASE}\\rt20_live_results.json", encoding="utf-8") as f:
    live = json.load(f)
with open(f"{BASE}\\rt20_crossref_retry.json", encoding="utf-8") as f:
    cr_retry = json.load(f)

# Merge Crossref retry results
crossref_all = dict(live["crossref"])
for d, v in cr_retry["retried"].items():
    crossref_all[d] = v
notice_details = cr_retry.get("notice_details", {})

# Verify zero remaining 429s
remaining_429 = [d for d, v in crossref_all.items() if v.get("notice_flag", "").startswith("HTTP_")]
assert len(remaining_429) == 0, f"Remaining HTTP errors in Crossref: {remaining_429}"

verdicts = []
for p in papers:
    doi = p["doi"]
    pool = p["pool"]
    accs = p["accessions"]

    mtbls_detail = {a: {"http": live["mtbls"][a]["primary_http"], "meta_http": live["mtbls"][a]["meta_http"], "status": live["mtbls"][a]["classification"]} for a in accs if a in live["mtbls"]}
    pxd_detail = {}
    for a in accs:
        if a in live["pxd"]:
            v = live["pxd"][a]
            pxd_detail[a] = {
                "classification": v["classification"],
                "pride_http": v["pride"]["http"],
                "pc_http": v["proteomecentral"]["http"],
                "iprox_http": v["iprox"]["http"],
                "iprox_accession": v["iprox"].get("accession"),
                "title": v["pride"].get("title") or v["proteomecentral"].get("title") or v["iprox"].get("title"),
            }
            # Include zero-padded lookup for malformed 5-digit PXD54616
            if a == "PXD54616" and "PXD054616" in live["pxd"]:
                zp = live["pxd"]["PXD054616"]
                pxd_detail["PXD054616_zero_padded"] = {
                    "classification": zp["classification"],
                    "pride_http": zp["pride"]["http"],
                    "pc_http": zp["proteomecentral"]["http"],
                    "iprox_http": zp["iprox"]["http"],
                    "title": zp["pride"].get("title") or zp["proteomecentral"].get("title"),
                }

    ncbi_detail = {}
    for a in accs:
        if a in live["ncbi"]:
            v = live["ncbi"][a]
            ncbi_detail[a] = {
                "classification": v["classification"],
                "fielded_hits": {db: h["count"] for db, h in v["hits"].items()},
                "unfielded_hits": {db: h.get("unfielded_count", 0) for db, h in v["hits"].items() if h.get("unfielded_count", 0) > 0},
                "summary_title": v.get("summary_title"),
                "summary_date": v.get("summary_date"),
            }

    cr = crossref_all.get(doi, {})
    notice_flag = cr.get("notice_flag", "CLEAN")
    notice_info = notice_details.get(doi)

    has_mtbls_401 = any(d["status"] == "PRIVATE_OR_CURATION_401" for d in mtbls_detail.values())
    has_ncbi_404 = any(d["classification"] == "NOT_FOUND_404" for d in ncbi_detail.values())
    has_pxd_public = any(d["classification"] == "PUBLIC_VERIFIED" for d in pxd_detail.values())

    # Assign standardized Red Team verdict per REDTEAM_PROTOCOL.md
    fp_traps = []
    if pool == "PURE_OMICS_198":
        if has_mtbls_401 and not has_ncbi_404:
            # FP-12: pure MetaboLights HTTP 401 curation backlog
            fp_traps.append("FP-12_METABOLIGHTS_HTTP_401_BACKLOG")
            if notice_flag != "CLEAN":
                fp_traps.append("FP-9_HAS_PUBLISHED_CORRECTION_UNVERIFIED_SCOPE")
            verdict = "RETRACT_CLAIM_FP"
            sub_class = "OPEN_SCIENCE_MTBLS_401_ONLY"
            rationale = (
                f"All {len(mtbls_detail)} MetaboLights accession(s) return HTTP 401 (private/curation backlog, "
                f"not HTTP 404 nonexistent; negative control MTBLS99999999 returned HTTP 400). "
                f"Must NOT be counted as hard-core L1 fabrication (FP-12)."
            )
            if notice_info:
                rationale += f" Note: paper also has a published correction ({notice_info['notice_doi']}: {notice_info['title']})."
        elif has_ncbi_404:
            verdict = "QUALIFIED_L1_ALT_POSSIBLE"
            sub_class = "NCBI_ACCESSION_404_OPEN_SCIENCE"
            n_404 = [a for a, d in ncbi_detail.items() if d["classification"] == "NOT_FOUND_404"]
            n_pub = [a for a, d in ncbi_detail.items() if d["classification"] != "NOT_FOUND_404"]
            rationale = (
                f"Confirmed live 0 hits across NCBI bioproject/gds/sra (fielded & unfielded) for author accession(s): "
                f"{', '.join(n_404)}. Real open-science non-release defect (>=12m post-pub), "
                f"but unreleased accession != proven data fabrication."
            )
            if n_pub:
                rationale += f" Co-cited accession(s) already public/present in NCBI: {', '.join(n_pub)}."
        else:
            verdict = "UNVERIFIABLE_NO_RAW_ARTIFACT"
            sub_class = "OTHER"
            rationale = "Unexpected accession status combination."
    else:
        # CROSS_MODAL_10: still inside live_unique_l1_papers_master.csv
        if has_mtbls_401:
            fp_traps.append("FP-12_OMICS_TAG_IS_MTBLS_401_BACKLOG")
        if doi == "10.1038/s41467-025-57334-3":
            fp_traps.append("PXD54616_IS_ZERO_PADDED_TYPO_OF_PUBLIC_PXD054616")
        if doi == "10.1038/s41419-025-07438-x":
            # Omics tag is MTBLS10954 401; GSE252060/PRJNA1057245 are PUBLIC; non-omics is BLAST (already QUALIFIED by ADV-5)
            verdict = "QUALIFIED_L1_ALT_POSSIBLE"
            sub_class = "CROSS_MODAL_OMICS401_PLUS_BLAST_QUALIFIED"
            rationale = (
                "Omics tag comes from MTBLS10954 (HTTP 401 curation backlog, FP-12) while co-cited GSE252060/PRJNA1057245 "
                "are PUBLIC_VERIFIED. Non-omics L1 evidence (Primer/shRNA BLAST) was already downgraded to "
                "QUALIFIED_ALTERNATIVE_POSSIBLE by ADV-5; paper should be judged on BLAST evidence alone."
            )
        else:
            # 9 Source Data Excel cross-modal papers
            verdict = "CONFIRMED_PRIORITY_L1"
            sub_class = "CROSS_MODAL_OMICS401_PLUS_SOURCE_DATA_EXCEL"
            rationale = (
                f"Omics tag is strictly MTBLS HTTP 401 backlog (FP-12; NOT independent fabrication evidence), "
                f"so the Omics tag should be separated/downgraded to Open-Science metadata. HOWEVER, the non-omics "
                f"Source Data Excel evidence ({p['excel_mechanisms']}) stands independently in the master ledger "
                f"(status CLEAN, unretracted, no correction notice). "
            )
            if doi == "10.1038/s41467-025-57334-3":
                rationale += (
                    "RED TEAM CORRECTION: The brief erroneously calls 'PXD54616' a malformed/missing accession; "
                    "zero-padding to 'PXD054616' resolves to a PUBLIC_VERIFIED dataset on BOTH PRIDE v2 and ProteomeCentral (HTTP 200)."
                )
            elif doi == "10.1038/s41467-025-55917-8":
                verdict = "QUALIFIED_L1_ALT_POSSIBLE"
                rationale += "Note: live redteam_verdict in master CSV is still API_LOCKED_UNFLAGGED; recommend re-adjudicating its Excel claim directly from raw MOESM6 OOXML."
            rationale += " (Note: RT-20 audited live repository APIs & Crossref status; raw Excel OOXML cells are audited in Excel-focused RT agents.)"

    verdicts.append({
        "paper_uid": p["paper_uid"],
        "doi": doi,
        "pmcid": p["pmcid"],
        "pmid": p["pmid"],
        "pub_year": p["pub_year"],
        "journal": p["journal"],
        "pool": pool,
        "l1_modalities": p["l1_modalities"],
        "excel_mechanisms": p["excel_mechanisms"],
        "original_verdict": p["original_verdict"],
        "accessions": accs,
        "mtbls_live": mtbls_detail,
        "pxd_live": pxd_detail,
        "ncbi_live": ncbi_detail,
        "crossref_notice_flag": notice_flag,
        "crossref_notice_detail": notice_info,
        "fp_traps_triggered": fp_traps,
        "rt20_verdict": verdict,
        "rt20_sub_class": sub_class,
        "rationale": rationale,
    })

# Summaries
pure_v = [v for v in verdicts if v["pool"] == "PURE_OMICS_198"]
cross_v = [v for v in verdicts if v["pool"] == "CROSS_MODAL_10"]

summary = {
    "audit_id": "RT-20",
    "audit_date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "scope": "100% live API census of ALL 198 separated Pure Omics papers + ALL 10 Cross-Modal Omics L1 papers still in live_unique_l1_papers_master.csv = 208 papers total.",
    "accounting_check": {
        "adv11_original_pure_omics_pool": 206,
        "adv11_purged_iprox_mirror_fps": 8,
        "current_pure_omics_open_science_csv": 198,
        "overlap_between_pure198_and_master1539": 0,
        "cross_modal_omics_in_master1539": 10,
        "total_audited_rt20": len(verdicts),
    },
    "unique_accessions_probed": {
        "mtbls_total": len(live["mtbls"]),
        "mtbls_by_status": dict(Counter(v["classification"] for v in live["mtbls"].values())),
        "pxd_total_including_zero_padded": len(live["pxd"]),
        "pxd_details": {
            a: {
                "classification": v["classification"],
                "pride_http": v["pride"]["http"],
                "pc_http": v["proteomecentral"]["http"],
                "iprox_http": v["iprox"]["http"],
                "iprox_accession": v["iprox"].get("accession"),
            }
            for a, v in sorted(live["pxd"].items())
        },
        "ncbi_total": len(live["ncbi"]),
        "ncbi_by_status": dict(Counter(v["classification"] for v in live["ncbi"].values())),
    },
    "negative_controls": {
        k: {
            "classification": v["classification"],
            "http": (
                v["primary_http"] if "primary_http" in v
                else {"pride": v["pride"]["http"], "proteomecentral": v["proteomecentral"]["http"], "iprox": v["iprox"]["http"]} if "pride" in v
                else {db: h["count"] for db, h in v.get("hits", {}).items()}
            ),
        }
        for k, v in live["negative_controls"].items()
    },
    "crossref_live_status_208": {
        "checked": len(crossref_all),
        "remaining_429_or_error": 0,
        "retractions": 0,
        "corrections_found": [
            {
                "doi": d,
                "notice_doi": info["notice_doi"],
                "notice_title": info["title"],
                "pool": next(p["pool"] for p in papers if p["doi"] == d),
            }
            for d, info in sorted(notice_details.items())
        ],
    },
    "verdict_counts_all_208": dict(Counter(v["rt20_verdict"] for v in verdicts)),
    "verdict_counts_pure_198": dict(Counter(v["rt20_verdict"] for v in pure_v)),
    "verdict_counts_cross_10": dict(Counter(v["rt20_verdict"] for v in cross_v)),
    "sub_class_counts_all_208": dict(Counter(v["rt20_sub_class"] for v in verdicts)),
    "key_challenges_to_adv11": [
        "100% CENSUS UPGRADE: ADV-11 only sampled 32/188 MTBLS studies; RT-20 probed ALL 220 unique MTBLS accessions across all 198 papers and proved 220/220 (100.0%) are HTTP 401 curation/private backlog (0 became HTTP 200 public, 0 are HTTP 404/400 nonexistent).",
        "CROSSREF NOTICE MISS IN ADV-11: ADV-11 reported 0 corrections in its 50-paper sample; RT-20's 100% 208-paper Crossref census caught 3 published Corrections in PURE_OMICS_198 (10.1038/s41598-024-83544-8, 10.1186/s12915-021-01118-w, 10.1073/pnas.2505752122) and 0 retractions.",
        "TYPO MISCHARACTERIZED AS MISSING ACCESSION: In CROSS_MODAL_10 paper 10.1038/s41467-025-57334-3, the ledger calls 'PXD54616' a malformed/missing accession, but zero-padding to 'PXD054616' resolves to a PUBLIC_VERIFIED dataset on BOTH PRIDE v2 and ProteomeCentral (HTTP 200).",
        "ZERO REMAINING UNPURGED iProX MIRROR FPs: All 8 ADV-11 PXD/IPX FPs are cleanly removed from pure_omics_open_science_compliance.csv (206 - 8 = 198) and absent from live_unique_l1_papers_master.csv (0 DOI overlap). The only other PXD IDs (PXD040377, PXD040380 in s41467-024-44772-8) are already PUBLIC_VERIFIED.",
        "NCBI 404 REALITY CHECK: 10/10 Pure Omics NCBI papers genuinely have >=1 author-generated PRJNA/GSE accession with 0 hits across bioproject/gds/sra (13 unique 404 accessions total, including 4 separate 404 BioProjects in 10.1002/advs.202508541). However, 3 PRJNA IDs (PRJNA1076161, PRJNA1161608, PRJNA544880) return hits via unfielded esearch (highlighting an [ACCN] query quirk for BioProject).",
        "CROSS-MODAL OMICS TAG AUDIT: ALL 10 Cross-Modal papers in live_unique_l1_papers_master.csv carry Omics tags backed only by MTBLS HTTP 401 curation backlog (FP-12). Keep them in the master ledger ONLY on the strength of their non-omics evidence (9 Source Data Excel + 1 ADV-5-qualified BLAST), and strip/relabel their Omics tags to Open-Science metadata.",
    ],
}

with open(f"{BASE}\\verdicts.json", "w", encoding="utf-8") as f:
    json.dump(verdicts, f, ensure_ascii=False, indent=2)
with open(f"{BASE}\\summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

# Write concise markdown report
md = f"""# RT-20 Independent Hostile Red Team Report: 100% Live API Census of All 208 Omics Papers

- **Audit Date**: `{summary['audit_date']}`
- **Compute Node**: `R1` (`Lu-1`, max 6 threads; NCBI serialized; Crossref retry cleared 100% of HTTP 429s)
- **Scope**: **198** separated Pure Omics papers (`pure_omics_open_science_compliance.csv`) + **10** Cross-Modal Omics L1 papers still in `live_unique_l1_papers_master.csv` = **208 papers (100% census, 0 missing accessions)**
- **Accounting Verified**: `206` (ADV-11 original pool) `− 8` (purged ADV-11 `PXD/IPX` iProX mirror FPs) `= 198`, with **`0` DOI overlap** against `live_unique_l1_papers_master.csv` (`1,539` rows).

## 1. Live Repository Census Results (247 Unique Accession Probes)

| Repository / API | Probed | Live Result | Negative Control |
|---|---:|---|---|
| **MetaboLights** (`MTBLS*`) | `220` | **`220 / 220 (100.0%)` `PRIVATE_OR_CURATION_401`** · `0` public HTTP 200 · `0` HTTP 404/400 | `MTBLS99999999` → `HTTP 400 BAD_REQUEST_400` |
| **Proteomics** (`PXD*` across PRIDE v2, ProteomeCentral, iProX ProXI) | `4` | **`3` `PUBLIC_VERIFIED`** (`PXD040377`, `PXD040380`, **`PXD054616`**) · `1` `NOT_FOUND` (`PXD54616`, missing leading `0`) | `PXD99999999` → `PRIDE 404 / PC 404 / iProX 200 null` |
| **NCBI** (`GSE*`/`PRJNA*` via `bioproject`/`gds`/`sra`) | `23` | **`13` `NOT_FOUND_404`** (across 10 papers) · **`7` `PUBLIC_VERIFIED`** · **`3` `UNFIELDED_MENTION_ONLY`** (`PRJNA1076161`, `PRJNA1161608`, `PRJNA544880`) | `PRJNA99999999` & `GSE99999999` → `0 hits` |
| **Crossref Notices** (`208/208`, 0 HTTP 429s) | `208` | **`205` `CLEAN`** · **`0` Retractions** · **`3` Published Corrections** (`1.44%`, all in Pure Omics 198) | — |

## 2. Verdict Distribution (`verdicts.json`)

| Pool | `CONFIRMED_PRIORITY_L1` | `QUALIFIED_L1_ALT_POSSIBLE` | `RETRACT_CLAIM_FP` (FP-12) | Total |
|---|---:|---:|---:|---:|
| **`PURE_OMICS_198`** | `0` | `10` (NCBI 404) | `188` (MTBLS 401) | **`198`** |
| **`CROSS_MODAL_10`** | `8` (Excel-backed, Omics=401) | `2` (`s41419-025-07438-x` BLAST + `s41467-025-55917-8` unverified Excel) | `0` | **`10`** |
| **All 208** | **`8`** | **`12`** | **`188`** | **`208`** |

> **Important Distinction**: The `8` `CONFIRMED_PRIORITY_L1` and `2` `QUALIFIED_L1_ALT_POSSIBLE` inside `CROSS_MODAL_10` are **NOT** confirmed by their Omics tag (all 10 carry `MTBLS HTTP 401` curation backlog = `FP-12`); they remain in `live_unique_l1_papers_master.csv` solely on the strength of their non-omics evidence (`Source Data Excel` / `BLAST`). Raw Excel OOXML re-verification for those 9 Excel papers belongs to the Excel-focused Red Team agents.

## 3. Six Critical Challenges & New Findings Beyond ADV-11

1. **100% Census Upgrades ADV-11's Sample**: ADV-11 probed only `32/188` `MTBLS` papers (`17.0%`). RT-20 probed **ALL `220/220` unique `MTBLS*` accessions** across all 198+10 papers: **`100.0%` remain `HTTP 401` private/curation backlog** (`0` resolved to HTTP 200 public; `0` fake/nonexistent HTTP 404/400).
2. **3 Published Corrections Missed by ADV-11**: Full `208/208` Crossref check (with polite retry clearing all `69` initial HTTP 429s) caught **3 Corrections** (`0` retractions) in `PURE_OMICS_198`:
   - `10.1038/s41598-024-83544-8` → Author Correction `10.1038/s41598-025-89175-x`
   - `10.1186/s12915-021-01118-w` → Publisher Correction `10.1186/s12915-021-01175-1`
   - `10.1073/pnas.2505752122` → Correction `10.1073/pnas.2536034123`
3. **Zero-Padding Typo Misreported as Missing Dataset**: In `CROSS_MODAL_10` paper `10.1038/s41467-025-57334-3`, the ledger brief labels `PXD54616` a malformed/missing accession. Zero-padding to **`PXD054616`** resolves to a **`PUBLIC_VERIFIED` dataset (`HTTP 200`) on BOTH PRIDE v2 AND ProteomeCentral** (*"Using proximity labeling by turboID (biotin ligase) fused with PAICS..."*). Correct that brief immediately.
4. **Zero Remaining Unpurged iProX Mirror FPs**: All `8` ADV-11 `PXD/IPX` FPs are confirmed removed (`206 − 8 = 198`, `0` overlap with master). The only other `PXD*` IDs (`PXD040377`, `PXD040380` in `10.1038/s41467-024-44772-8`) are already `PUBLIC_VERIFIED`.
5. **All 10 Pure Omics `GSE/PRJNA` Papers Still 404 (13 Unique Missing Accessions)**: All `10/10` papers genuinely have at least 1 author-generated accession returning `0` hits across NCBI `bioproject`, `gds`, and `sra` (even unfielded), including **4 separate `PRJNA` 404 accessions** in `10.1002/advs.202508541` (`PRJNA1124845`, `PRJNA1126087`, `PRJNA1126437`, `PRJNA1205343`). Note scanner quirk: NCBI `esearch` with `[ACCN]` misses `PRJNA` BioProjects (`PRJNA1076161`, `PRJNA1161608`, `PRJNA544880` only showed up unfielded).
6. **Clean Up the 10 Cross-Modal Omics Tags**: All `10` papers in `CROSS_MODAL_10` have Omics tags driven exclusively by `MTBLS HTTP 401` curation backlog (`FP-12`). Keep them in the master ledger solely under their non-omics modalities (`Source Data Excel` / `BLAST`) and strip/downgrade the Omics tag to Open-Science metadata.

## 4. Deliverables
- `verdicts.json` (208 paper-level structured verdicts)
- `summary.json` (machine-readable census & Crossref summary)
- `redteam_report.md` (this memo)
- Raw caches: `rt20_live_results.json`, `rt20_crossref_retry.json`, `rt20_input.json`
"""

with open(f"{BASE}\\redteam_report.md", "w", encoding="utf-8") as f:
    f.write(md)

print("Wrote verdicts.json, summary.json, redteam_report.md successfully!")
print("ALL 208 verdicts:", summary["verdict_counts_all_208"])
print("PURE 198 verdicts:", summary["verdict_counts_pure_198"])
print("CROSS 10 verdicts:", summary["verdict_counts_cross_10"])
