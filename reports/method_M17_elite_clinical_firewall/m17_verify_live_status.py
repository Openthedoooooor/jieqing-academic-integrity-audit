#!/usr/bin/env python3
"""
Check live PubMed esummary status for ALL verified/candidate M17 hits.
Segregates any retracted / erratum / expression-of-concern papers!
"""
import json
import sys
import time
import requests
from pathlib import Path

WORK_DIR = Path.home() / "audit_M17_elite_clinical_firewall"
CAND_PATH = WORK_DIR / "m17_raw_candidates.json"
OUT_PATH = WORK_DIR / "live_status_map_m17.json"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "ScientificIntegrityAuditM17/1.0 (mailto:integrity-audit-m17@example.org)"}

def main():
    pmids = []
    if len(sys.argv) > 1:
        pmids = [p.strip() for p in sys.argv[1:] if p.strip().isdigit()]
    else:
        data = json.loads(CAND_PATH.read_text(encoding="utf-8"))
        for flist in data.get("by_paper", {}).values():
            p = str(flist[0].get("pmid", "")).strip()
            if p.isdigit():
                pmids.append(p)
    pmids = sorted(set(pmids))
    print(f"[STATUS] Checking live PubMed esummary for {len(pmids)} PMIDs...", flush=True)

    status_map = {}
    bs = 100
    for i in range(0, len(pmids), bs):
        chunk = pmids[i:i+bs]
        try:
            r = requests.get(
                f"{EUTILS}/esummary.fcgi",
                params={"db": "pubmed", "id": ",".join(chunk), "retmode": "json"},
                headers=HEADERS,
                timeout=35,
            )
            time.sleep(0.4)
            if r.status_code != 200:
                print(f"[WARN] HTTP {r.status_code} on chunk {i}", flush=True)
                continue
            res = r.json().get("result", {})
            for pid in chunk:
                rec = res.get(pid, {})
                if not isinstance(rec, dict) or "error" in rec:
                    status_map[pid] = {"status": "not_found", "pubtype": [], "errata": []}
                    continue
                pubtype = rec.get("pubtype", []) or []
                refs = rec.get("references", []) or []
                retracted = any("retract" in pt.lower() for pt in pubtype)
                errata = []
                for ref in refs:
                    rt = str(ref.get("reftype", "")).lower()
                    if any(k in rt for k in ("retract", "erratum", "corrigend", "expression of concern", "update in")):
                        errata.append({"reftype": ref.get("reftype", ""), "refsource": ref.get("refsource", "")})
                        if "retraction in" in rt or "retracted" in rt:
                            retracted = True
                status = "RETRACTED" if retracted else ("HAS_ERRATUM_OR_UPDATE" if errata else "LIVE_UNRETRACTED")
                status_map[pid] = {
                    "status": status,
                    "pubtype": pubtype,
                    "errata": errata,
                    "title": rec.get("title", "")[:160],
                }
        except Exception as e:
            print(f"[WARN] err {e}", flush=True)

    OUT_PATH.write_text(json.dumps(status_map, ensure_ascii=False, indent=2), encoding="utf-8")
    counts = {}
    for v in status_map.values():
        counts[v["status"]] = counts.get(v["status"], 0) + 1
    print(f"[DONE] Saved {OUT_PATH}: {counts}", flush=True)

if __name__ == "__main__":
    main()
