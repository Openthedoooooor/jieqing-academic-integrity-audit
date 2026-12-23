#!/usr/bin/env python3
"""Check live PubMed retraction/erratum status via esummary for all M22 candidate PMIDs."""
import json
import time
from pathlib import Path
import requests

WORK_DIR = Path.home() / "audit_M22_global_reg_closure"
CAND_PATH = WORK_DIR / "m22_raw_candidates.json"
M1_CAND_PATH = WORK_DIR / "m22_m1_raw_candidates.json"
OUT_PATH = WORK_DIR / "live_status_map_m22.json"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM22/1.0 (mailto:integrity-audit-m22@example.org)"}

def main():
    pmids = set()
    for p in (CAND_PATH, M1_CAND_PATH):
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            for flist in d.get("by_paper", {}).values():
                if flist and flist[0].get("pmid"):
                    pmids.add(str(flist[0]["pmid"]).strip())

    pmid_list = sorted(pmids)
    print(f"[STATUS] Checking {len(pmid_list)} unique candidate PMIDs on PubMed esummary...", flush=True)
    status_map = {}

    for i in range(0, len(pmid_list), 100):
        batch = pmid_list[i : i + 100]
        params = {"db": "pubmed", "id": ",".join(batch), "retmode": "json"}
        for attempt in range(4):
            try:
                r = requests.get(EUTILS, params=params, headers=HEADERS, timeout=45)
                if r.status_code == 200:
                    res = r.json().get("result", {})
                    for pid in batch:
                        rec = res.get(pid, {})
                        pubtypes = [x.lower() for x in rec.get("pubtype", [])]
                        title = str(rec.get("title", "")).lower()
                        refs = rec.get("references", [])
                        errata = []
                        is_ret = ("retracted publication" in pubtypes) or title.startswith("retracted:") or title.startswith("retraction:")
                        for rf in refs:
                            rt = str(rf.get("reftype", "")).lower()
                            if "retraction" in rt or "retracted" in rt:
                                is_ret = True
                                errata.append(f"{rt}:{rf.get('pmid','')}")
                            elif "erratum" in rt or "corrigendum" in rt or "update" in rt or "expression of concern" in rt:
                                errata.append(f"{rt}:{rf.get('pmid','')}")
                        if is_ret:
                            st = "RETRACTED"
                        elif errata:
                            st = "HAS_ERRATUM_OR_UPDATE"
                        else:
                            st = "LIVE_UNRETRACTED"
                        status_map[pid] = {"status": st, "errata": errata}
                    break
            except Exception as e:
                time.sleep(2 ** (attempt + 1))
        time.sleep(0.35)

    OUT_PATH.write_text(json.dumps(status_map, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("[STATUS DONE]", dict(Counter(v["status"] for v in status_map.values())), flush=True)

if __name__ == "__main__":
    main()
