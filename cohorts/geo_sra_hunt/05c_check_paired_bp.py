#!/usr/bin/env python3
import time, requests
S = requests.Session()
S.headers.update({"User-Agent": "JieqingGeoSraAudit/1.0"})
for acc in ["PRJNA823855", "PRJNA827505", "PRJNA1019695", "PRJNA1019696", "PRJNA827447", "PRJNA824204", "PRJNA1193680", "PRJNA1231219", "PRJNA1232059"]:
    res = {}
    for db in ("bioproject", "sra", "assembly", "nuccore", "gds"):
        time.sleep(0.45)
        try:
            r = S.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": db, "term": acc, "retmode": "json"}, timeout=20)
            res[db] = int(r.json().get("esearchresult", {}).get("count", "0") or "0")
        except Exception as e:
            res[db] = f"err"
    print(f"{acc:14s} -> {res}", flush=True)
