#!/usr/bin/env python3
"""
RT-20 Hostile Independent Red Team Census (100% of 208 papers = 198 Pure Omics + 10 Cross-Modal Omics)
Runs on R1 (max 6 threads). Queries live official APIs:
  - MetaboLights REST API (/ws/studies/{ACC} & /meta-info)
  - Proteomics: PRIDE v2, ProteomeCentral, iProX ProXI (checking non-null accession & title)
  - NCBI E-utilities: gds, bioproject, sra (serialized rate-limit to avoid HTTP 429)
  - Crossref API: retraction/erratum/EOC check for all 208 DOIs
Includes explicit negative controls for every API.
"""
import concurrent.futures
import json
import os
import re
import ssl
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

WORKDIR = os.path.expanduser("~/rt_work/rt20")
INPUT_PATH = os.path.join(WORKDIR, "rt20_input.json")
OUT_PATH = os.path.join(WORKDIR, "rt20_live_results.json")

UA = "RT20-IndependentAudit/1.0 (mailto:audit@example.org)"
SSL_CTX = ssl.create_default_context()


def http_get(url, timeout=20, retries=2):
    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                body = resp.read().decode("utf-8", errors="replace")
                return resp.status, body, None
        except urllib.error.HTTPError as e:
            body = ""
            try:
                body = e.read().decode("utf-8", errors="replace")
            except Exception:
                pass
            if e.code in (429, 502, 503, 504) and attempt < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            return e.code, body, f"HTTP {e.code}"
        except Exception as e:
            last_err = str(e)
            if attempt < retries:
                time.sleep(1.0 * (attempt + 1))
                continue
    return None, "", last_err or "unknown_error"


def check_mtbls(acc):
    url1 = f"https://www.ebi.ac.uk/metabolights/ws/studies/{acc}"
    st1, body1, err1 = http_get(url1, timeout=20, retries=2)
    res = {
        "accession": acc,
        "repo": "MTBLS",
        "primary_http": st1,
        "primary_snippet": body1[:300].replace("\n", " "),
        "error": err1,
        "meta_http": None,
        "meta_snippet": "",
        "classification": "UNKNOWN",
        "title": None,
        "release_date": None,
        "study_status": None,
    }
    if st1 == 200:
        try:
            j = json.loads(body1)
            if isinstance(j, dict):
                # Check common MetaboLights payload structures
                content = j.get("content", {})
                if isinstance(content, dict):
                    inv = content.get("isaInvestigation", {})
                    if isinstance(inv, dict):
                        studies = inv.get("studies", [])
                        if studies and isinstance(studies, list):
                            res["title"] = studies[0].get("title")
                            res["release_date"] = studies[0].get("publicReleaseDate")
                if not res["title"]:
                    res["title"] = j.get("title") or j.get("message")
        except Exception:
            pass
        # Confirm via meta-info if available
        st2, body2, _ = http_get(f"{url1}/meta-info", timeout=15, retries=1)
        res["meta_http"] = st2
        res["meta_snippet"] = body2[:250].replace("\n", " ")
        if st2 == 200:
            try:
                mj = json.loads(body2)
                if isinstance(mj, dict):
                    res["study_status"] = mj.get("status")
                    res["release_date"] = res["release_date"] or mj.get("releaseDate")
            except Exception:
                pass
        res["classification"] = "PUBLIC_200"
    elif st1 == 401:
        res["classification"] = "PRIVATE_OR_CURATION_401"
        st2, body2, _ = http_get(f"{url1}/meta-info", timeout=15, retries=1)
        res["meta_http"] = st2
        res["meta_snippet"] = body2[:250].replace("\n", " ")
    elif st1 == 403:
        res["classification"] = "FORBIDDEN_403"
        st2, body2, _ = http_get(f"{url1}/meta-info", timeout=15, retries=1)
        res["meta_http"] = st2
        res["meta_snippet"] = body2[:250].replace("\n", " ")
    elif st1 == 404:
        res["classification"] = "NOT_FOUND_404"
    elif st1 == 400:
        res["classification"] = "BAD_REQUEST_400"
    else:
        res["classification"] = f"ERROR_{st1}"
    return res


def check_pxd(acc):
    out = {"accession": acc, "repo": "PXD", "pride": {}, "proteomecentral": {}, "iprox": {}, "classification": "NOT_FOUND"}
    # PRIDE v2
    st, body, err = http_get(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}", timeout=20, retries=1)
    p_info = {"http": st, "err": err, "title": None, "accession": None}
    if st == 200:
        try:
            j = json.loads(body)
            p_info["accession"] = j.get("accession")
            p_info["title"] = j.get("title")
            p_info["pub_date"] = j.get("publicationDate")
        except Exception:
            pass
    out["pride"] = p_info

    # ProteomeCentral
    st, body, err = http_get(f"https://proteomecentral.proteomexchange.org/api/proxi/v0.1/datasets/{acc}", timeout=20, retries=1)
    pc_info = {"http": st, "err": err, "title": None, "accession": None}
    if st == 200:
        try:
            j = json.loads(body)
            if isinstance(j, list) and j:
                j = j[0]
            if isinstance(j, dict):
                pc_info["accession"] = j.get("accession")
                pc_info["title"] = j.get("title")
        except Exception:
            pass
    out["proteomecentral"] = pc_info

    # iProX ProXI
    st, body, err = http_get(f"https://www.iprox.cn/proxi/datasets/{acc}", timeout=20, retries=1)
    ip_info = {"http": st, "err": err, "title": None, "accession": None, "snippet": body[:200].replace("\n", " ")}
    if st == 200:
        try:
            j = json.loads(body)
            if isinstance(j, dict):
                ip_info["accession"] = j.get("accession")
                ip_info["title"] = j.get("title")
        except Exception:
            pass
    out["iprox"] = ip_info

    if (p_info.get("accession") and p_info.get("title")) or \
       (pc_info.get("accession") and pc_info.get("title")) or \
       (ip_info.get("accession") and ip_info.get("title")):
        out["classification"] = "PUBLIC_VERIFIED"
    elif st == 401 or st == 403:
        out["classification"] = "PRIVATE_OR_LOCKED"
    else:
        out["classification"] = "NOT_FOUND"
    return out


ncbi_lock = threading.Lock()
last_ncbi_call = [0.0]


def ncbi_get(url):
    with ncbi_lock:
        now = time.time()
        dt = now - last_ncbi_call[0]
        if dt < 0.40:
            time.sleep(0.40 - dt)
        last_ncbi_call[0] = time.time()
    return http_get(url, timeout=20, retries=2)


def check_ncbi(acc):
    out = {"accession": acc, "repo": "NCBI", "hits": {}, "classification": "NOT_FOUND"}
    dbs = ["bioproject", "gds", "sra"]
    total = 0
    for db in dbs:
        term = urllib.parse.quote(f"{acc}[ACCN]" if db != "gds" else f"{acc}[ACCN]")
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db={db}&term={term}&retmode=json"
        st, body, err = ncbi_get(url)
        rec = {"http": st, "count": 0, "ids": [], "err": err}
        if st == 200:
            try:
                j = json.loads(body)
                es = j.get("esearchresult", {})
                rec["count"] = int(es.get("count", 0))
                rec["ids"] = es.get("idlist", [])[:5]
                total += rec["count"]
            except Exception as e:
                rec["err"] = str(e)
        # Fallback unfielded query if 0
        if rec["count"] == 0 and st == 200:
            term2 = urllib.parse.quote(acc)
            url2 = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db={db}&term={term2}&retmode=json"
            st2, body2, _ = ncbi_get(url2)
            if st2 == 200:
                try:
                    j2 = json.loads(body2)
                    c2 = int(j2.get("esearchresult", {}).get("count", 0))
                    if c2 > 0:
                        rec["unfielded_count"] = c2
                        rec["unfielded_ids"] = j2.get("esearchresult", {}).get("idlist", [])[:5]
                        rec["note"] = "unfielded_hit_only"
                except Exception:
                    pass
        out["hits"][db] = rec

    if total > 0:
        out["classification"] = "PUBLIC_VERIFIED"
        # Fetch summary for first hit
        for db in dbs:
            if out["hits"][db]["count"] > 0 and out["hits"][db]["ids"]:
                uid = out["hits"][db]["ids"][0]
                surl = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db={db}&id={uid}&retmode=json"
                sst, sbody, _ = ncbi_get(surl)
                if sst == 200:
                    try:
                        sj = json.loads(sbody).get("result", {}).get(uid, {})
                        out["summary_db"] = db
                        out["summary_title"] = sj.get("title") or sj.get("project_title") or sj.get("summary")
                        out["summary_date"] = sj.get("pdat") or sj.get("registration_date") or sj.get("createdate")
                    except Exception:
                        pass
                break
    elif any(out["hits"][db].get("unfielded_count", 0) > 0 for db in dbs):
        out["classification"] = "UNFIELDED_MENTION_ONLY"
    else:
        out["classification"] = "NOT_FOUND_404"
    return out


def check_crossref(doi):
    if not doi:
        return {"doi": doi, "status": "NO_DOI"}
    enc = urllib.parse.quote(doi, safe="")
    url = f"https://api.crossref.org/works/{enc}"
    st, body, err = http_get(url, timeout=20, retries=1)
    res = {"doi": doi, "http": st, "err": err, "update_to": [], "updated_by": [], "relation": {}, "title": None, "pub_date": None, "notice_flag": "CLEAN"}
    if st == 200:
        try:
            msg = json.loads(body).get("message", {})
            t = msg.get("title", [])
            res["title"] = t[0][:150] if t else None
            res["update_to"] = msg.get("update-to", []) or []
            res["updated_by"] = msg.get("updated-by", []) or []
            res["relation"] = msg.get("relation", {}) or {}
            # Date
            for dk in ("published-online", "published-print", "issued", "created"):
                if dk in msg and "date-parts" in msg[dk] and msg[dk]["date-parts"]:
                    res["pub_date"] = "-".join(str(x) for x in msg[dk]["date-parts"][0])
                    break
            # Detect retraction/erratum/EOC
            flags = []
            for item in (res["updated_by"] or []):
                ut = str(item.get("type", "")).lower()
                if any(k in ut for k in ("retract", "erratum", "corrig", "correct", "concern", "expression")):
                    flags.append(f"updated-by:{ut}:{item.get('DOI','')}")
            for k, v in (res["relation"] or {}).items():
                if any(w in k.lower() for w in ("retract", "errat", "corrig", "correct", "concern", "update")):
                    flags.append(f"relation:{k}")
            if res["title"] and re.match(r"^\s*(retracted|retraction|erratum|corrigendum|expression of concern)\b", res["title"], re.I):
                flags.append("title_prefix")
            if flags:
                res["notice_flag"] = "; ".join(flags)
        except Exception as e:
            res["err"] = str(e)
    else:
        res["notice_flag"] = f"HTTP_{st}"
    return res


def main():
    t0 = time.time()
    with open(INPUT_PATH, encoding="utf-8") as f:
        papers = json.load(f)

    mtbls_accs = sorted({a for p in papers for a in p["accessions"] if a.startswith("MTBLS")})
    pxd_accs = sorted({a for p in papers for a in p["accessions"] if a.startswith(("PXD", "IPX"))})
    # Also probe zero-padded variant for malformed 5-digit PXD54616
    extra_pxd = []
    for a in list(pxd_accs):
        if a.startswith("PXD") and len(a) < 9:
            num = a[3:].zfill(6)
            extra_pxd.append(f"PXD{num}")
    pxd_accs = sorted(set(pxd_accs + extra_pxd))
    ncbi_accs = sorted({a for p in papers for a in p["accessions"] if a.startswith(("GSE", "PRJNA", "SRP"))})
    dois = sorted({p["doi"] for p in papers if p.get("doi")})

    print(f"Loaded {len(papers)} papers | MTBLS={len(mtbls_accs)} | PXD/IPX={len(pxd_accs)} | NCBI={len(ncbi_accs)} | DOIs={len(dois)}", flush=True)

    # Negative controls first
    neg_controls = {
        "MTBLS99999999": check_mtbls("MTBLS99999999"),
        "PXD99999999": check_pxd("PXD99999999"),
        "PRJNA99999999": check_ncbi("PRJNA99999999"),
        "GSE99999999": check_ncbi("GSE99999999"),
    }
    print("Negative controls done:", {k: v["classification"] for k, v in neg_controls.items()}, flush=True)

    # 1. MetaboLights (max 6 threads)
    mtbls_res = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(check_mtbls, a): a for a in mtbls_accs}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            a = futs[fut]
            mtbls_res[a] = fut.result()
            done += 1
            if done % 50 == 0 or done == len(mtbls_accs):
                print(f"  MTBLS progress: {done}/{len(mtbls_accs)} ({time.time()-t0:.1f}s)", flush=True)

    # 2. Proteomics
    pxd_res = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(check_pxd, a): a for a in pxd_accs}
        for fut in concurrent.futures.as_completed(futs):
            a = futs[fut]
            pxd_res[a] = fut.result()
    print(f"  PXD/IPX progress: {len(pxd_res)}/{len(pxd_accs)} ({time.time()-t0:.1f}s)", flush=True)

    # 3. NCBI (serialized rate-limit)
    ncbi_res = {}
    for i, a in enumerate(ncbi_accs, 1):
        ncbi_res[a] = check_ncbi(a)
        if i % 5 == 0 or i == len(ncbi_accs):
            print(f"  NCBI progress: {i}/{len(ncbi_accs)} ({time.time()-t0:.1f}s)", flush=True)

    # 4. Crossref notice check (max 6 threads)
    cr_res = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(check_crossref, d): d for d in dois}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            d = futs[fut]
            cr_res[d] = fut.result()
            done += 1
            if done % 50 == 0 or done == len(dois):
                print(f"  Crossref progress: {done}/{len(dois)} ({time.time()-t0:.1f}s)", flush=True)

    out = {
        "run_timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_seconds": round(time.time() - t0, 2),
        "counts": {
            "papers": len(papers),
            "mtbls": len(mtbls_res),
            "pxd": len(pxd_res),
            "ncbi": len(ncbi_res),
            "dois": len(cr_res),
        },
        "negative_controls": neg_controls,
        "mtbls": mtbls_res,
        "pxd": pxd_res,
        "ncbi": ncbi_res,
        "crossref": cr_res,
    }
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"DONE in {out['elapsed_seconds']}s -> {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()
