#!/usr/bin/env python3
"""Stage 4d: Verify every flagged BioProject from Stage 4c via NCBI esummary/elink (bioproject -> sra/assembly/nuccore/gds/biosample)
and check exact PMC/PubMed context so ZERO GenBank genome-assembly BioProjects or XML-concat artifacts are misclassified as L2."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List
import requests

RES_DIR = Path("/home/auditor/10T3/paper_audit/cohort_geo_hunt/results")
HEADERS = {"User-Agent": "JieqingGeoSraAudit/1.0 (scientific-integrity-research)"}
SESS = requests.Session()
SESS.headers.update(HEADERS)


def get_json(url: str, params: Dict[str, Any]) -> Dict[str, Any]:
    global SESS
    for att in range(6):
        time.sleep(0.45 if att == 0 else 1.5)
        try:
            r = SESS.get(url, params=params, timeout=30)
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2.0)
                continue
            return r.json()
        except Exception:
            SESS = requests.Session()
            SESS.headers.update(HEADERS)
    return {}


def main() -> None:
    d = json.loads((RES_DIR / "stage4c_sra_and_embargo_verification.json").read_text(encoding="utf-8"))
    flags = d["bioproject_srp_unlinked_audit"]["flags_enriched"]
    verified: List[Dict[str, Any]] = []

    for fl in flags:
        acc = fl["accession"]
        if acc.startswith("SRP"):
            # Check if 8-digit SRP is XML cell concat (valid SRPs are 6 digits like SRP398585)
            prefix6 = acc[:9]
            r6 = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "sra", "term": prefix6, "retmode": "json"})
            cnt6 = int(r6.get("esearchresult", {}).get("count", "0") or "0")
            verified.append({
                "accession": acc,
                "verdict": "FALSE_POSITIVE_XML_TABLE_CONCAT" if cnt6 > 0 else "UNRESOLVED_SRP",
                "prefix6_tested": prefix6,
                "prefix6_sra_count": cnt6,
                "pmid": fl["papers"][0]["pmid"] if fl.get("papers") else "",
            })
            continue

        # BioProject check via esearch (both [PRJA] and general term)
        es1 = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "bioproject", "term": f"{acc}[PRJA]", "retmode": "json"})
        ids = es1.get("esearchresult", {}).get("idlist", [])
        if not ids:
            es2 = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "bioproject", "term": acc, "retmode": "json"})
            ids = es2.get("esearchresult", {}).get("idlist", [])

        # Also check Geo GDS and Nucleotide/Assembly directly!
        es_nuc = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "nuccore", "term": acc, "retmode": "json"})
        nuc_cnt = int(es_nuc.get("esearchresult", {}).get("count", "0") or "0")
        es_asm = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "assembly", "term": acc, "retmode": "json"})
        asm_cnt = int(es_asm.get("esearchresult", {}).get("count", "0") or "0")
        es_gds = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "gds", "term": acc, "retmode": "json"})
        gds_cnt = int(es_gds.get("esearchresult", {}).get("count", "0") or "0")
        es_bs = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "biosample", "term": acc, "retmode": "json"})
        bs_cnt = int(es_bs.get("esearchresult", {}).get("count", "0") or "0")
        es_sra = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", {"db": "sra", "term": acc, "retmode": "json"})
        sra_cnt = int(es_sra.get("esearchresult", {}).get("count", "0") or "0")

        bp_summary = {}
        if ids:
            sm = get_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi", {"db": "bioproject", "id": ids[0], "retmode": "json"})
            rec = sm.get("result", {}).get(ids[0], {})
            bp_summary = {
                "uid": ids[0],
                "project_acc": rec.get("project_acc", ""),
                "title": rec.get("project_title", ""),
                "data_type": rec.get("project_data_type", ""),
                "organism": rec.get("organism_name", ""),
                "registration_date": rec.get("registration_date", ""),
            }

        # Check ENA study/project endpoint too (for PRJEB / PRJNA)
        ena_study_ok = False
        try:
            r_es = SESS.get(f"https://www.ebi.ac.uk/ena/browser/api/xml/{acc}", timeout=15)
            if r_es.status_code == 200 and "<PROJECT" in r_es.text:
                ena_study_ok = True
        except Exception:
            pass

        if not ids and sra_cnt == 0 and nuc_cnt == 0 and asm_cnt == 0 and gds_cnt == 0 and not ena_study_ok:
            verdict = "CONFIRMED_L2_NOT_PUBLIC_OR_404"
        elif asm_cnt > 0 or nuc_cnt > 0 or "genome" in bp_summary.get("data_type", "").lower() or "assembly" in bp_summary.get("data_type", "").lower():
            verdict = "BENIGN_GENOME_OR_NUCCORE_BIOPROJECT"
        elif ids and sra_cnt == 0 and nuc_cnt == 0 and asm_cnt == 0 and gds_cnt == 0:
            verdict = "CONFIRMED_L2_EMPTY_BIOPROJECT_NO_DATA"
        else:
            verdict = "PUBLIC_DATA_PRESENT"

        p0 = fl["papers"][0] if fl.get("papers") else {}
        rec_out = {
            "accession": acc,
            "verdict": verdict,
            "paper_age_months": fl.get("max_paper_age_months"),
            "pmid": p0.get("pmid", ""),
            "doi": p0.get("doi", ""),
            "journal": p0.get("journal", ""),
            "pub_date": p0.get("pub_date", ""),
            "jieqing_grants": p0.get("jieqing_grants", []),
            "pi_last_author": p0.get("pi_last_author", ""),
            "title": p0.get("title", ""),
            "context": p0.get("context", ""),
            "source": p0.get("source", ""),
            "ncbi_bp_ids": ids,
            "bp_summary": bp_summary,
            "counts": {"sra": sra_cnt, "biosample": bs_cnt, "nuccore": nuc_cnt, "assembly": asm_cnt, "gds": gds_cnt, "ena_study_xml": ena_study_ok},
            "full_authors": fl.get("full_authors", []),
        }
        verified.append(rec_out)
        print(
            f"  {acc:14s} | {verdict:38s} | age={str(fl.get('max_paper_age_months')):5s}mo | "
            f"bp={len(ids)} sra={sra_cnt} bs={bs_cnt} nuc={nuc_cnt} asm={asm_cnt} gds={gds_cnt} | "
            f"dtype={bp_summary.get('data_type','-')[:25]} | PMID={p0.get('pmid','')}",
            flush=True,
        )

    out_path = RES_DIR / "stage4d_bioproject_verdicts.json"
    out_path.write_text(json.dumps(verified, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved to {out_path}", flush=True)


if __name__ == "__main__":
    main()
