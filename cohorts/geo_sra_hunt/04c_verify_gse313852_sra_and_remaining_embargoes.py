#!/usr/bin/env python3
"""Stage 4c:
  1. Raw FASTQ verification of PRJNA1381679 (GSE313852: 6 SRR runs) via ENA stream + sourmash k=31.
  2. Audit ALL remaining unlinked PMC-only PRJNA*/SRP* and un-audited GSE* accessions for
     404 / non-existent or still-private (>6 mo overdue) violations!
  3. Fetch full PubMed author/grant/abstract details for all confirmed embargo/dead-accession flags.
"""

from __future__ import annotations

import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional
from xml.etree import ElementTree as ET

import requests
import sourmash

sys.path.insert(0, "/home/auditor/10T3/paper_audit/omics_r2")
sys.path.insert(0, "/home/auditor/10T3/paper_audit/cohort_geo_hunt/scripts")
import fastq_forensics as ff  # noqa: E402
from importlib import import_module

wave2_mod = import_module("03_wave2_sra_fastq_sourmash")

BASE_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt")
META_DIR = BASE_DIR / "metadata"
RES_DIR = BASE_DIR / "results"
FQ_DIR = BASE_DIR / "sra" / "fastq_samples"
SIG_DIR = BASE_DIR / "sra" / "sourmash_sigs"
VDB_TMP = BASE_DIR / "sra" / "vdb_tmp"

HEADERS = {"User-Agent": "JieqingGeoSraAudit/1.0 (scientific-integrity-research)"}
AUDIT_DATE = datetime(2026, 12, 15)
SESSION = requests.Session()
SESSION.headers.update(HEADERS)


def http_get_retry(url: str, params: Optional[Dict[str, Any]] = None, timeout: int = 30, retries: int = 6) -> requests.Response:
    global SESSION
    for attempt in range(retries):
        time.sleep(0.45 if attempt == 0 else min(4.0, 1.0 + attempt))
        try:
            r = SESSION.get(url, params=params, timeout=timeout)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return r
        except Exception:
            SESSION = requests.Session()
            SESSION.headers.update(HEADERS)
            if attempt == retries - 1:
                raise
    raise RuntimeError(f"Failed GET: {url}")


def paper_age_months(pub_date: str, pub_year: str) -> Optional[float]:
    if not pub_year or not str(pub_year).isdigit():
        return None
    yr = int(pub_year)
    mon, day = 6, 15
    month_map = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
                 "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
    parts = [p for p in re.split(r"[\-\s/]+", pub_date or "") if p]
    if len(parts) >= 2:
        p1 = parts[1].lower()[:3]
        if p1 in month_map:
            mon = month_map[p1]
        elif parts[1].isdigit() and 1 <= int(parts[1]) <= 12:
            mon = int(parts[1])
    if len(parts) >= 3 and parts[2].isdigit() and 1 <= int(parts[2]) <= 31:
        day = int(parts[2])
    try:
        return round((AUDIT_DATE - datetime(yr, mon, day)).days / 30.44, 1)
    except ValueError:
        return round((AUDIT_DATE.year - yr) * 12.0, 1)


def verify_gse313852_raw_sra() -> Dict[str, Any]:
    print("[1/3] Sampling 50k reads for all 6 SRR runs of PRJNA1381679 (GSE313852)...", flush=True)
    runs = wave2_mod.fetch_ena_runs("PRJNA1381679")
    print(f"  -> ENA returned {len(runs)} runs for PRJNA1381679", flush=True)

    def _one(rmeta: Dict[str, Any]):
        srr = rmeta["run_accession"]
        out_fq = FQ_DIR / f"{srr}_sample_50000.fastq.gz"
        if out_fq.exists() and out_fq.stat().st_size > 1000:
            dl = {"accession": srr, "method": "cached", "output_fastq": str(out_fq), "elapsed_sec": 0.0}
        else:
            dl = None
            for att in range(3):
                try:
                    dl = ff.sample_sra_via_ena_stream(srr, FQ_DIR, max_reads=50000, timeout=45)
                    break
                except Exception:
                    time.sleep(2 * (att + 1))
            if dl is None:
                dl = ff.sample_sra_via_sratoolkit(srr, FQ_DIR, max_reads=50000, tmp_dir=str(VDB_TMP))
        prof, rids, seqs, sig = wave2_mod.analyze_fastq_deep(Path(dl["output_fastq"]), srr, max_reads=50000)
        prof["experiment_title"] = rmeta.get("experiment_title", "")
        prof["read_count_ena"] = rmeta.get("read_count", "")
        prof["download_info"] = dl
        return prof, rids, seqs, sig

    profs, rids_map, seqs_map, sigs_map = [], {}, {}, {}
    with ThreadPoolExecutor(max_workers=4) as ex:
        for fut in as_completed([ex.submit(_one, r) for r in runs]):
            prof, rids, seqs, sig = fut.result()
            srr = prof["sample_id"]
            profs.append(prof)
            rids_map[srr] = rids
            seqs_map[srr] = seqs
            sigs_map[srr] = sig
            print(
                f"  -> {srr} ({prof['experiment_title'][-45:]}) | Q={prof['phred_mean']} decay={prof['phred_5_to_3_decay']} | "
                f"GC={prof['gc_content']} | hashes={prof['sourmash_num_hashes']} | fc={list(prof['flowcell_lanes'].keys())[:1]}",
                flush=True,
            )

    profs.sort(key=lambda x: x["sample_id"])
    pairs = []
    for i in range(len(profs)):
        for j in range(i + 1, len(profs)):
            a, b = profs[i]["sample_id"], profs[j]["sample_id"]
            sa, sb = sigs_map[a], sigs_map[b]
            mc = max(float(sa.contained_by(sb)), float(sb.contained_by(sa)))
            jac = float(sa.jaccard(sb))
            rid_ov = len(rids_map[a] & rids_map[b])
            seq_ov = len(seqs_map[a] & seqs_map[b]) / max(1, min(len(seqs_map[a]), len(seqs_map[b])))
            pairs.append({
                "srr_a": a, "srr_b": b,
                "title_a": profs[i]["experiment_title"],
                "title_b": profs[j]["experiment_title"],
                "sourmash_max_containment": round(mc, 5),
                "sourmash_jaccard": round(jac, 5),
                "shared_read_ids": rid_ov,
                "complex_seq_overlap_frac": round(seq_ov, 5),
            })
    pairs.sort(key=lambda x: -x["sourmash_max_containment"])
    print(f"  -> PRJNA1381679 max pairwise sourmash containment = {pairs[0]['sourmash_max_containment'] if pairs else 0}, max shared_rids = {max((p['shared_read_ids'] for p in pairs), default=0)}", flush=True)
    return {"bioproject": "PRJNA1381679", "gse": "GSE313852", "runs": profs, "pairwise": pairs}


def audit_unlinked_bioprojects_and_srps() -> Dict[str, Any]:
    """Audit all unlinked PMC-only PRJNA* and SRP* accessions for 404/non-existent or zero-public-runs!"""
    catalog = json.loads((META_DIR / "jieqing_geo_sra_catalog.json").read_text(encoding="utf-8"))
    accs = catalog["accessions"]

    unlinked_bp = [
        (acc, rec) for acc, rec in accs.items()
        if rec["type"] in ("PRJNA", "SRP", "PRJEB")
        and not any(s.startswith("elink_") for s in rec["sources"])
        and rec["best_role"] in ("DEPOSITED_LIKELY", "AMBIGUOUS")
    ]
    print(f"\n[2/3] Auditing {len(unlinked_bp)} unlinked PMC-only BioProject/SRP accessions via NCBI E-utilities + ENA...", flush=True)

    # Batch check PRJNA* via NCBI esearch db=bioproject? Better: check each via ENA + NCBI esearch in batches of 20!
    bp_results: List[Dict[str, Any]] = []
    missing_or_empty_flags: List[Dict[str, Any]] = []

    for idx, (acc, rec) in enumerate(unlinked_bp, 1):
        dep_papers = [p for p in rec["linked_papers"] if p["role"] in ("DEPOSITED_LIKELY", "DEPOSITED_CONFIRMED_ELINK")]
        target_papers = dep_papers if dep_papers else rec["linked_papers"]
        ages = [paper_age_months(p.get("pub_date", ""), p.get("pub_year", "")) for p in target_papers]
        valid_ages = [a for a in ages if a is not None]
        max_age = max(valid_ages) if valid_ages else None

        # Check ENA read_run count AND NCBI bioproject/sra esearch count
        ena_runs = 0
        ncbi_bp_count = -1
        ncbi_sra_count = -1
        try:
            r_ena = http_get_retry(
                "https://www.ebi.ac.uk/ena/portal/api/filereport",
                params={"accession": acc, "result": "read_run", "fields": "run_accession", "format": "json"},
                timeout=20,
            )
            if r_ena.status_code == 200 and r_ena.text.strip().startswith("["):
                ena_runs = len(r_ena.json())
        except Exception:
            pass

        if ena_runs == 0:
            # Verify directly on NCBI E-utilities!
            try:
                if acc.startswith("PRJ"):
                    r_nb = http_get_retry(
                        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                        params={"db": "bioproject", "term": f"{acc}[PRJA]", "retmode": "json"},
                    )
                    ncbi_bp_count = int(r_nb.json().get("esearchresult", {}).get("count", "0"))
                r_ns = http_get_retry(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
                    params={"db": "sra", "term": acc, "retmode": "json"},
                )
                ncbi_sra_count = int(r_ns.json().get("esearchresult", {}).get("count", "0"))
            except Exception:
                pass

        item = {
            "accession": acc,
            "type": rec["type"],
            "best_role": rec["best_role"],
            "max_paper_age_months": max_age,
            "ena_run_count": ena_runs,
            "ncbi_bioproject_count": ncbi_bp_count,
            "ncbi_sra_count": ncbi_sra_count,
            "papers": target_papers[:2],
        }
        bp_results.append(item)

        if ena_runs == 0 and ncbi_bp_count <= 0 and ncbi_sra_count <= 0 and dep_papers and (max_age is None or max_age >= 6.0):
            missing_or_empty_flags.append({
                "severity": "L2_CANDIDATE",
                "issue": "BIOPROJECT_OR_SRP_NOT_PUBLIC_OR_404",
                **item,
            })
            print(f"  [FLAG L2] {acc} | ena=0, ncbi_bp={ncbi_bp_count}, ncbi_sra={ncbi_sra_count} | age={max_age}mo | PMID={dep_papers[0]['pmid']} | ctx={dep_papers[0]['context'][:110]}", flush=True)
        elif ena_runs == 0 and ncbi_bp_count > 0 and ncbi_sra_count == 0 and dep_papers and (max_age is None or max_age >= 6.0):
            missing_or_empty_flags.append({
                "severity": "L2_CANDIDATE",
                "issue": "BIOPROJECT_PUBLIC_BUT_ZERO_SRA_RUNS",
                **item,
            })
            print(f"  [FLAG EMPTY] {acc} | ncbi_bp={ncbi_bp_count} BUT ena=0, ncbi_sra=0 | age={max_age}mo | PMID={dep_papers[0]['pmid']}", flush=True)

        if idx % 20 == 0 or idx == len(unlinked_bp):
            print(f"  -> Checked {idx}/{len(unlinked_bp)} unlinked PRJNA/SRP | flags={len(missing_or_empty_flags)}", flush=True)

    return {
        "total_unlinked_bp_srp_audited": len(bp_results),
        "flags_count": len(missing_or_empty_flags),
        "flags": missing_or_empty_flags,
        "all_results": bp_results,
    }


def enrich_embargo_pubmed(flags: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    print(f"\n[3/3] Fetching full PubMed author/grant details for {len(flags)} flagged papers...", flush=True)
    out = []
    for fl in flags:
        pmid = fl["papers"][0]["pmid"] if fl.get("papers") else ""
        authors, grants = [], []
        if pmid:
            try:
                r = http_get_retry(
                    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                    params={"db": "pubmed", "id": pmid, "retmode": "xml"},
                )
                root = ET.fromstring(r.content)
                for au in root.findall(".//AuthorList/Author"):
                    ln = "".join(au.find("LastName").itertext()) if au.find("LastName") is not None else ""
                    fn = "".join(au.find("ForeName").itertext()) if au.find("ForeName") is not None else ""
                    affs = [" ".join("".join(a.itertext()).split()) for a in au.findall("AffiliationInfo/Affiliation")]
                    authors.append({"name": f"{fn} {ln}".strip(), "affiliations": affs})
                for g in root.findall(".//GrantList/Grant"):
                    gid = "".join(g.find("GrantID").itertext()) if g.find("GrantID") is not None else ""
                    ag = "".join(g.find("Agency").itertext()) if g.find("Agency") is not None else ""
                    grants.append({"id": gid, "agency": ag})
            except Exception:
                pass
        out.append({**fl, "full_authors": authors, "all_grants": grants})
    return out


def main() -> None:
    gse313852_sra = verify_gse313852_raw_sra()
    bp_audit = audit_unlinked_bioprojects_and_srps()

    w1g = json.loads((RES_DIR / "wave1_geo_metadata_audit.json").read_text(encoding="utf-8"))
    geo_flags = enrich_embargo_pubmed(w1g.get("embargo_or_dead_flags", []))
    bp_flags_enriched = enrich_embargo_pubmed(bp_audit["flags"])

    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "gse313852_sra_verification": gse313852_sra,
        "geo_embargo_flags_enriched": geo_flags,
        "bioproject_srp_unlinked_audit": {
            "total_audited": bp_audit["total_unlinked_bp_srp_audited"],
            "flags_count": len(bp_flags_enriched),
            "flags_enriched": bp_flags_enriched,
        },
    }
    out_path = RES_DIR / "stage4c_sra_and_embargo_verification.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved Stage 4c results to {out_path}", flush=True)


if __name__ == "__main__":
    main()
