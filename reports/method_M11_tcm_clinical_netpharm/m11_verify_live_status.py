#!/usr/bin/env python3
"""
Live PubMed esummary status check for ALL M11 flagged PMIDs
(closed-form + row cloning + cross-paper collisions + ICLAC v14 Table-1).
Segregates retracted & erratum-linked papers!
"""
import json
import time
from pathlib import Path
import requests

WORK_DIR = Path.home() / "audit_M11_tcm_clinical_netpharm"
EUTILS_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM11/1.0 (mailto:tcm-audit-research@example.org)"}

def check_pubmed_batch(pmids):
    res = {}
    for i in range(0, len(pmids), 100):
        chunk = pmids[i:i+100]
        try:
            r = requests.get(f"{EUTILS_BASE}/esummary.fcgi", params={
                "db": "pubmed",
                "id": ",".join(chunk),
                "retmode": "json",
            }, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                data = r.json().get("result", {})
                for pid in chunk:
                    info = data.get(pid, {})
                    pt = [x.lower() for x in (info.get("pubtype") or [])]
                    refs = info.get("references") or []
                    has_ret = any("retract" in x for x in pt) or any(
                        "retraction" in (rf.get("reftype", "").lower()) for rf in refs
                    )
                    has_err = any("erratum" in x or "corrigendum" in x for x in pt) or any(
                        "erratum" in (rf.get("reftype", "").lower()) or "correction" in (rf.get("reftype", "").lower())
                        for rf in refs
                    )
                    res[pid] = {
                        "pubtype": pt,
                        "has_retraction": has_ret,
                        "has_erratum": has_err,
                        "title": info.get("title", ""),
                        "erratum_refs": [
                            rf.get("refsource", "") for rf in refs
                            if any(w in rf.get("reftype", "").lower() for w in ("erratum", "retract", "correction"))
                        ],
                    }
        except Exception as e:
            print(f"[WARN] esummary chunk err: {e}", flush=True)
        time.sleep(0.5)
    return res

def main():
    per_paper = json.loads((WORK_DIR / "m11_per_paper.json").read_text(encoding="utf-8"))
    by_pmc = {}
    for p in per_paper:
        if p["n_raw_findings"] > 0 or p["n_iclac_t1"] > 0 or p["n_iclac_t2"] > 0:
            by_pmc[p["pmcid"]] = {"pmid": p.get("pmid", ""), "doi": p.get("doi", "")}

    # Also include cross-paper collision PMCIDs
    cc_path = WORK_DIR / "m11_cross_collisions.json"
    if cc_path.exists():
        meta_map = {p["pmcid"]: p for p in per_paper}
        for cc in json.loads(cc_path.read_text(encoding="utf-8")):
            for pr in cc.get("papers", []):
                pmc = pr["pmcid"]
                if pmc not in by_pmc and pmc in meta_map:
                    by_pmc[pmc] = {"pmid": meta_map[pmc].get("pmid", ""), "doi": meta_map[pmc].get("doi", "")}

    pmids = sorted({v["pmid"] for v in by_pmc.values() if v["pmid"]})
    print(f"Checking live PubMed status for {len(pmids)} unique PMIDs across {len(by_pmc)} candidate PMCIDs...", flush=True)
    pmid_status = check_pubmed_batch(pmids)

    out = {}
    for pmc, meta in by_pmc.items():
        st = pmid_status.get(meta["pmid"], {"pubtype": [], "has_retraction": False, "has_erratum": False, "erratum_refs": []})
        out[pmc] = {**meta, **st}

    (WORK_DIR / "live_status_map.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    n_ret = sum(1 for v in out.values() if v.get("has_retraction"))
    n_err = sum(1 for v in out.values() if v.get("has_erratum"))
    print(f"DONE: {len(out)} checked | retracted={n_ret} | erratum_linked={n_err}", flush=True)

if __name__ == "__main__":
    main()
