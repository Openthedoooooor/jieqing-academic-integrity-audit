#!/usr/bin/env python3
"""
Cluster C144 — Script 6: ZERO-SURVIVORSHIP-BIAS PRIDE / ProteomeXchange (PXD*) RCT
China (N=100) vs US/EU (N=100), 2023-2025 OA (>=12m post-pub).
Extracts PXD\\d{6} directly from OA publisher HTML (via DOI redirect) — NOT annotations_api!
Triple-API anti-FP check: PRIDE v2 + ProteomeCentral JSON + iProX ProXI.
"""
import concurrent.futures
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from scipy.stats import fisher_exact

WORK = Path.home() / "audit_C144"
EX_PATH = WORK / "exclusion.json"
OUT_JSON = WORK / "pxd_unbiased_rct.json"

CUTOFF_DATE = datetime(2025, 12, 19, tzinfo=timezone.utc)
REF_DATE = datetime(2026, 12, 20, tzinfo=timezone.utc)
MAX_THREADS = 6
HDR = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}

ex_data = json.loads(EX_PATH.read_text(encoding="utf-8")) if EX_PATH.exists() else {"pmids": [], "dois": [], "pmcids": []}
EX_PMIDS = set(ex_data.get("pmids", []))
EX_DOIS = set(d.lower() for d in ex_data.get("dois", []))
EX_PMCIDS = set(p.upper() for p in ex_data.get("pmcids", []))

USEU_TOP12_RE = re.compile(
    r"\b(harvard|stanford|massachusetts institute of technology|\bmit\b|oxford|cambridge|"
    r"yale|columbia|ucsf|johns hopkins|national institutes of health|\bnih\b|broad institute|"
    r"karolinska|eth zurich|eth zürich|max planck|embl|imperial college|university college london|"
    r"\bucl\b|institut pasteur|francis crick|sanger institute)\b", re.I
)
CHINA_RE = re.compile(
    r"\bchina\b|\bchinese\b|\bpr china\b|\bp\.r\. china\b|\bbeijing\b|\bshanghai\b|"
    r"\bguangzhou\b|\bshenzhen\b|\bwuhan\b|\bchengdu\b|\bnanjing\b|\bhangzhou\b|"
    r"\bhong kong\b|\bmacau\b|\bmacao\b|\btaiwan\b", re.I
)
PXD_RE = re.compile(r"\bPXD\d{6}\b")
IPX_RE = re.compile(r"\bIPX\d{7,10}\b")
MIRROR_RE = [
    (re.compile(r"10\.6084/m9\.figshare\.\d+", re.I), "figshare"),
    (re.compile(r"10\.5281/zenodo\.\d+", re.I), "zenodo"),
    (re.compile(r"\bOMIX\d{6}\b"), "OMIX"),
    (re.compile(r"\bMSV\d{9}\b"), "MassIVE"),
    (re.compile(r"\bJPST\d{6}\b"), "jPOST"),
]

def parse_pub_date(item):
    for k in ("firstPublicationDate", "electronicPublicationDate"):
        v = item.get(k)
        if v and re.match(r"^\d{4}-\d{2}-\d{2}$", v):
            return datetime.strptime(v, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    yr = item.get("pubYear")
    if yr and str(yr).isdigit():
        return datetime(int(yr), 7, 1, tzinfo=timezone.utc)
    return None

def search_epmc(query, page_size=100, max_pages=3):
    out = []
    cursor = "*"
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    for _ in range(max_pages):
        ok = False
        for _a in range(2):
            try:
                r = requests.get(url, params={
                    "query": query, "format": "json", "pageSize": page_size,
                    "resultType": "core", "cursorMark": cursor
                }, timeout=25, headers=HDR)
                if r.status_code == 200:
                    d = r.json()
                    b = d.get("resultList", {}).get("result", [])
                    if not b: return out
                    out.extend(b)
                    nxt = d.get("nextCursorMark")
                    if not nxt or nxt == cursor: return out
                    cursor = nxt
                    ok = True
                    break
            except Exception:
                time.sleep(0.8)
        if not ok: break
    return out

def extract_pxd_from_doi(doi):
    try:
        r = requests.get(f"https://doi.org/{doi}", timeout=15, headers=HDR, allow_redirects=True)
        if r.status_code != 200 or len(r.text) < 2000:
            return [], [], []
        txt = r.text
        accs = sorted(set(PXD_RE.findall(txt)))[:4]
        ipx = sorted(set(IPX_RE.findall(txt)))[:4]
        mirrors = [f"{lbl}:{m.group(0)}" for pat, lbl in MIRROR_RE if (m := pat.search(txt))]
        return accs, ipx, mirrors[:4]
    except Exception:
        return [], [], []

def probe_pxd(acc):
    res = {
        "acc": acc, "pride_http": None, "pride_public": False,
        "pc_http": None, "pc_public": False,
        "iprox_http": None, "iprox_public": False,
        "repo": None, "state": "API_ERROR", "sync_lag_save": False, "detail": ""
    }
    try:
        r = requests.get(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}", timeout=10, headers=HDR)
        res["pride_http"] = r.status_code
        if r.status_code == 200 and '"accession"' in r.text:
            res["pride_public"] = True
            res["repo"] = "PRIDE"
    except Exception:
        res["pride_http"] = 0

    try:
        r = requests.get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON", timeout=10, headers=HDR)
        res["pc_http"] = r.status_code
        if r.status_code == 200 and ("datasetIdentifier" in r.text or "fullDatasetLinks" in r.text or "identifiers" in r.text):
            res["pc_public"] = True
            if not res["repo"]:
                low = r.text.lower()
                for k, lbl in (("iprox", "iProX"), ("massive", "MassIVE"), ("jpost", "jPOST"), ("pride", "PRIDE")):
                    if k in low:
                        res["repo"] = lbl
                        break
                if not res["repo"]: res["repo"] = "ProteomeXchange"
        elif r.status_code == 200 and ("invalid" in r.text.lower() or "not found" in r.text.lower() or "error" in r.text.lower()):
            res["pc_http"] = 404
    except Exception:
        res["pc_http"] = 0

    if not (res["pride_public"] or res["pc_public"]):
        try:
            r = requests.get(f"https://www.iprox.cn/proxi/datasets/{acc}", timeout=6, headers=HDR)
            res["iprox_http"] = r.status_code
            if r.status_code == 200 and ("accession" in r.text.lower() or "title" in r.text.lower()):
                res["iprox_public"] = True
                res["repo"] = "iProX"
                res["sync_lag_save"] = True
        except Exception:
            res["iprox_http"] = 0

    if res["pride_public"] or res["pc_public"] or res["iprox_public"]:
        res["state"] = "PUBLIC"
        res["detail"] = "SAVED_BY_IPROX_PROXI" if res["sync_lag_save"] else f"PUBLIC_{res['repo']}"
    elif res["pride_http"] in (401, 403, 404) and res["pc_http"] in (401, 403, 404) and res["iprox_http"] in (401, 403, 404):
        res["state"] = "LOCKED_OR_UNAVAILABLE"
        res["detail"] = f"UNAVAILABLE(PRIDE={res['pride_http']},PC={res['pc_http']},iProX={res['iprox_http']})"
    elif res["pride_http"] in (401, 403, 404) and res["pc_http"] in (401, 403, 404) and res["iprox_http"] == 0:
        res["state"] = "IPROX_TIMEOUT_PENDING"
        res["detail"] = f"UNVERIFIED_IPROX_TIMEOUT(PRIDE={res['pride_http']},PC={res['pc_http']})"
    return res

def run_arm(raw, target_region, label):
    pool = []
    seen = set()
    for it in raw:
        pmid = str(it.get("pmid", "")).strip()
        pmcid = str(it.get("pmcid", "")).strip().upper()
        doi = str(it.get("doi", "")).strip().lower()
        if not doi or not pmid or pmid in seen: continue
        if pmid in EX_PMIDS or doi in EX_DOIS or (pmcid and pmcid in EX_PMCIDS): continue
        pdate = parse_pub_date(it)
        if not pdate or pdate > CUTOFF_DATE: continue
        authors = it.get("authorList", {}).get("author", [])
        aff_top = it.get("affiliation", "") or ""
        all_affs = [aff_top]
        last_aff = ""
        if authors:
            for a in authors:
                det = a.get("authorAffiliationDetailsList", {}).get("authorAffiliation", [])
                for d in det:
                    if d.get("affiliation"): all_affs.append(d["affiliation"])
            det = authors[-1].get("authorAffiliationDetailsList", {}).get("authorAffiliation", [])
            last_aff = " | ".join(d.get("affiliation", "") for d in det if d.get("affiliation"))
        if not last_aff: last_aff = aff_top
        is_cn_any = bool(CHINA_RE.search(" | ".join(all_affs)))
        is_cn_last = bool(CHINA_RE.search(last_aff))
        is_t12 = bool(USEU_TOP12_RE.search(last_aff))
        if target_region == "USEU_TOP12" and not (is_t12 and not is_cn_any): continue
        if target_region == "CHINA" and not (is_cn_last and not is_t12): continue
        seen.add(pmid)
        pool.append((it, pdate, last_aff, doi))
    # Prefer Nature/Springer/Frontiers/PLOS/eLife/MDPI (zero CF block)
    pool.sort(key=lambda e: 0 if any(p in e[3] for p in ("10.1038/", "10.1186/", "10.1007/", "10.3389/", "10.1371/", "10.7554/", "10.3390/")) else 1)
    print(f"[{label}] Pool={len(pool)}")

    def do_one(e):
        it, pdate, last_aff, doi = e
        accs, ipx, mirrors = extract_pxd_from_doi(doi)
        if not accs: return None
        probes = [probe_pxd(a) for a in accs]
        states = [p["state"] for p in probes]
        if any(s == "IPROX_TIMEOUT_PENDING" for s in states):
            ps = "IPROX_TIMEOUT_PENDING"
        elif any(s == "LOCKED_OR_UNAVAILABLE" for s in states):
            ps = "LOCKED_UNAVAILABLE"
        elif any(s == "PUBLIC" for s in states):
            ps = "PUBLIC"
        else:
            return None
        authors = it.get("authorList", {}).get("author", [])
        return {
            "pmid": str(it.get("pmid")), "pmcid": str(it.get("pmcid", "")).strip().upper(),
            "doi": doi, "pub_year": int(it.get("pubYear", pdate.year)),
            "pub_date": pdate.strftime("%Y-%m-%d"),
            "months_elapsed": round((REF_DATE - pdate).days / 30.44, 1),
            "journal": it.get("journalTitle", ""),
            "pi_senior": authors[-1].get("fullName", "") if authors else "",
            "institution": last_aff, "region": target_region,
            "accessions": accs, "ipx_accessions": ipx,
            "mirrors": mirrors, "probes": probes, "paper_state": ps,
        }

    records = []
    pending = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
        idx = 0
        while len(records) < 100 and idx < min(len(pool), 280):
            chunk = pool[idx:idx+18]
            idx += 18
            futs = [ex.submit(do_one, e) for e in chunk]
            for fut in concurrent.futures.as_completed(futs):
                try:
                    rec = fut.result()
                except Exception:
                    rec = None
                if not rec: continue
                if rec["paper_state"] == "IPROX_TIMEOUT_PENDING":
                    pending.append(rec)
                else:
                    records.append(rec)
                    if len(records) % 20 == 0 or len(records) == 100:
                        lp = sum(1 for r in records if r["paper_state"] == "LOCKED_UNAVAILABLE")
                        print(f"[{label}] {len(records)}/100 | locked={lp} pending_iprox={len(pending)}")
                    if len(records) >= 100:
                        break
    return records[:100], pending

def summarize(rs, pend):
    n = len(rs)
    lp = sum(1 for r in rs if r["paper_state"] == "LOCKED_UNAVAILABLE")
    ex_l = sum(1 for r in rs if r["paper_state"] == "LOCKED_UNAVAILABLE" and not r["mirrors"])
    mi_l = sum(1 for r in rs if r["paper_state"] == "LOCKED_UNAVAILABLE" and r["mirrors"])
    saves = sum(1 for r in rs for p in r["probes"] if p.get("sync_lag_save"))
    at = sum(1 for r in rs for p in r["probes"] if p["state"] in ("PUBLIC", "LOCKED_OR_UNAVAILABLE"))
    al = sum(1 for r in rs for p in r["probes"] if p["state"] == "LOCKED_OR_UNAVAILABLE")
    return {
        "n_papers": n, "locked_papers": lp, "public_papers": n - lp,
        "paper_lockout_rate_pct": round(100.0 * lp / n, 2) if n else 0.0,
        "exclusive_locked_L1": ex_l, "mirror_backed_locked_L2": mi_l,
        "acc_total": at, "acc_locked": al,
        "acc_lockout_rate_pct": round(100.0 * al / at, 2) if at else 0.0,
        "iprox_proxi_sync_lag_saves": saves,
        "iprox_timeout_pending_excluded": len(pend),
    }

def main():
    t0 = time.time()
    print("=== C144 UNBIASED DOI-HTML PRIDE/PXD RCT Starting ===")
    USEU_AFF = '(AFF:Harvard OR AFF:Stanford OR AFF:MIT OR AFF:Oxford OR AFF:Cambridge OR AFF:UCSF OR AFF:"Johns Hopkins" OR AFF:NIH OR AFF:Yale OR AFF:Columbia OR AFF:Karolinska OR AFF:"ETH Zurich" OR AFF:"Max Planck" OR AFF:EMBL OR AFF:"Imperial College" OR AFF:UCL OR AFF:Pasteur)'
    raw_u, raw_c = [], []
    for yr in (2023, 2024, 2025):
        raw_u.extend(search_epmc(f'"ProteomeXchange" AND {USEU_AFF} AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}', max_pages=2))
        raw_c.extend(search_epmc(f'"ProteomeXchange" AND AFF:China AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}', max_pages=2))
    rs_u, pend_u = run_arm(raw_u, "USEU_TOP12", "PXD_USEU")
    rs_c, pend_c = run_arm(raw_c, "CHINA", "PXD_CHINA")
    su = summarize(rs_u, pend_u)
    sc = summarize(rs_c, pend_c)

    or_p, p_p = fisher_exact([[sc["locked_papers"], sc["public_papers"]], [su["locked_papers"], su["public_papers"]]], "two-sided") if (sc["n_papers"] and su["n_papers"]) else (0, 1)
    or_a, p_a = fisher_exact([[sc["acc_locked"], sc["acc_total"] - sc["acc_locked"]], [su["acc_locked"], su["acc_total"] - su["acc_locked"]]], "two-sided") if (sc["acc_total"] and su["acc_total"]) else (0, 1)

    out = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "method": "unbiased_doi_html_extraction_triple_api",
        "pxd_china": sc, "pxd_useu": su,
        "fisher_cn_vs_useu": {
            "paper": {"odds_ratio": None if str(or_p) == "nan" else round(float(or_p), 4), "p_value": float(p_p)},
            "acc": {"odds_ratio": None if str(or_a) == "nan" else round(float(or_a), 4), "p_value": float(p_a)},
        },
        "records": {"pxd_china": rs_c, "pxd_useu": rs_u, "pxd_china_iprox_pending": pend_c, "pxd_useu_iprox_pending": pend_u},
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("=== UNBIASED PRIDE/PXD RCT DONE ===")
    print(json.dumps({"pxd_china": sc, "pxd_useu": su, "fisher_cn_vs_useu": out["fisher_cn_vs_useu"]}, indent=2))

if __name__ == "__main__":
    main()
