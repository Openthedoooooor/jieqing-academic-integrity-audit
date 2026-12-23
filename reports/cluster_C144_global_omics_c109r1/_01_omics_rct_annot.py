#!/usr/bin/env python3
"""
Cluster C144 — Script 1 (Annotations API): Global Cross-Repository Omics Governance RCT
Uses EuropePMC Accession Numbers Annotations API (HTTP 200, fast, structured) instead of
fullTextXML (currently HTTP 500 on EPMC).
- Arm 1A: MetaboLights (MTBLS*) US/EU Top-12 Control (N=100, >=12m post-pub, 2023-2025 OA)
- Arm 1B: PRIDE / ProteomeXchange (PXD*) China (N=100) vs US/EU Top-12 (N=100)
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
OUT_JSON = WORK / "omics_rct_results.json"

CUTOFF_DATE = datetime(2025, 12, 19, tzinfo=timezone.utc)
REF_DATE = datetime(2026, 12, 20, tzinfo=timezone.utc)
MAX_THREADS = 6
HDR = {"User-Agent": "ScientificIntegrityAudit/1.0"}

ex_data = json.loads(EX_PATH.read_text(encoding="utf-8")) if EX_PATH.exists() else {"pmids": [], "dois": [], "pmcids": []}
EX_PMIDS = set(ex_data.get("pmids", []))
EX_DOIS = set(d.lower() for d in ex_data.get("dois", []))
EX_PMCIDS = set(p.upper() for p in ex_data.get("pmcids", []))

USEU_TOP12_KW = [
    r"\bharvard\b", r"\bmassachusetts institute of technology\b", r"\bmit\b",
    r"\bstanford\b", r"\bjohns hopkins\b", r"\bucsf\b", r"\buniversity of california,?\s*san francisco\b",
    r"\bnational institutes of health\b", r"\bnih\b", r"\bbroad institute\b",
    r"\byale\b", r"\bcolumbia university\b", r"\buniversity of oxford\b", r"\boxford\b",
    r"\buniversity of cambridge\b", r"\bcambridge\b", r"\bkarolinska\b",
    r"\beth zurich\b", r"\beth zürich\b", r"\bmax planck\b", r"\bembl\b",
    r"\beuropean molecular biology laboratory\b", r"\bimperial college\b",
    r"\buniversity college london\b", r"\bucl\b", r"\binstitut pasteur\b",
    r"\bfrancis crick\b", r"\bsanger institute\b",
]
USEU_TOP12_RE = re.compile("|".join(USEU_TOP12_KW), re.I)

CHINA_RE = re.compile(
    r"\bchina\b|\bchinese\b|\bpr china\b|\bp\.r\. china\b|\bbeijing\b|\bshanghai\b|"
    r"\bguangzhou\b|\bshenzhen\b|\bwuhan\b|\bchengdu\b|\bnanjing\b|\bhangzhou\b|"
    r"\bxi'?an\b|\bchongqing\b|\btianjin\b|\bjinan\b|\bchangsha\b|\bnanchang\b|"
    r"\bharbin\b|\bhefei\b|\bsuzhou\b|\bqingdao\b|\bxiamen\b|\bfuzhou\b|"
    r"\bhong kong\b|\bmacau\b|\bmacao\b|\btaiwan\b",
    re.I
)

THIRD_PARTY_KW = re.compile(
    r"previously (?:published|deposited|reported|generated|acquired)|"
    r"re-?analy[sz]ed from|downloaded from",
    re.I
)

MTBLS_RE = re.compile(r"^MTBLS\d{2,6}$")
PXD_RE = re.compile(r"^PXD\d{6}$")
MIRROR_SUBTYPES = {"figshare", "zenodo", "omix", "massive", "jpost", "metabolomics workbench", "mendeley"}

def parse_pub_date(item):
    for k in ("firstPublicationDate", "electronicPublicationDate"):
        v = item.get(k)
        if v and re.match(r"^\d{4}-\d{2}-\d{2}$", v):
            return datetime.strptime(v, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    yr = item.get("pubYear")
    if yr and str(yr).isdigit():
        return datetime(int(yr), 7, 1, tzinfo=timezone.utc)
    return None

def search_epmc(query, page_size=100, max_pages=6):
    results = []
    cursor = "*"
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    for page in range(max_pages):
        params = {"query": query, "format": "json", "pageSize": page_size, "resultType": "core", "cursorMark": cursor}
        ok = False
        for attempt in range(3):
            try:
                r = requests.get(url, params=params, timeout=30, headers=HDR)
                if r.status_code == 200:
                    data = r.json()
                    batch = data.get("resultList", {}).get("result", [])
                    if not batch:
                        return results
                    results.extend(batch)
                    nxt = data.get("nextCursorMark")
                    if not nxt or nxt == cursor:
                        return results
                    cursor = nxt
                    ok = True
                    break
            except Exception as e:
                time.sleep(1.0)
        if not ok:
            break
    return results

def classify_region(item):
    authors = item.get("authorList", {}).get("author", [])
    aff_top = item.get("affiliation", "") or ""
    last_aff = ""
    all_affs = [aff_top]
    if authors:
        for a in authors:
            det = a.get("authorAffiliationDetailsList", {}).get("authorAffiliation", [])
            for d in det:
                if d.get("affiliation"):
                    all_affs.append(d["affiliation"])
        last = authors[-1]
        det = last.get("authorAffiliationDetailsList", {}).get("authorAffiliation", [])
        last_aff = " | ".join(d.get("affiliation", "") for d in det if d.get("affiliation"))
    if not last_aff:
        last_aff = aff_top
    joined = " | ".join(all_affs)
    is_cn_last = bool(CHINA_RE.search(last_aff))
    is_cn_any = bool(CHINA_RE.search(joined))
    is_useu_last = bool(USEU_TOP12_RE.search(last_aff))
    if is_useu_last and not is_cn_any:
        return "USEU_TOP12", last_aff[:250]
    if is_cn_last and not is_useu_last:
        return "CHINA", last_aff[:250]
    return "OTHER_OR_MIXED", last_aff[:250]

def fetch_annotations_batch(pmcids):
    """Batch query EuropePMC Accession Numbers Annotations API (up to 8 per call)."""
    out = {}
    url = "https://www.ebi.ac.uk/europepmc/annotations_api/annotationsByArticleIds"
    for i in range(0, len(pmcids), 8):
        chunk = pmcids[i:i+8]
        ids_param = ",".join(f"PMC:{p}" for p in chunk)
        try:
            r = requests.get(
                url,
                params={"articleIds": ids_param, "type": "Accession Numbers", "format": "JSON"},
                timeout=20, headers=HDR
            )
            if r.status_code == 200:
                arr = r.json()
                for entry in arr:
                    pc = (entry.get("pmcid") or "").upper()
                    if pc:
                        out[pc] = entry.get("annotations", [])
        except Exception:
            pass
    return out

def extract_accs_from_annots(annots, acc_re):
    accs = set()
    mirrors = set()
    ipx = set()
    has_any_match = False
    for a in annots:
        exact = (a.get("exact") or "").strip().upper()
        ctx = ((a.get("prefix") or "") + " " + exact + " " + (a.get("postfix") or ""))
        sub = (a.get("subType") or "").lower()
        if exact.startswith("IPX") and re.match(r"^IPX\d{7,10}$", exact):
            ipx.add(exact)
        if exact.startswith("OMIX") or exact.startswith("MSV") or exact.startswith("JPST") or exact.startswith("ST00"):
            mirrors.add(f"{sub or 'mirror'}:{exact}")
        if any(ms in sub for ms in MIRROR_SUBTYPES):
            mirrors.add(f"{sub}:{exact}")
        if acc_re.match(exact):
            has_any_match = True
            if THIRD_PARTY_KW.search(ctx) and not re.search(r"deposit|submit|generat|this study", ctx, re.I):
                continue
            accs.add(exact)
    return sorted(accs)[:4], sorted(mirrors)[:5], sorted(ipx)[:4], (has_any_match and not accs)

def probe_mtbls(acc):
    url = f"https://www.ebi.ac.uk/metabolights/ws/studies/{acc}"
    try:
        r = requests.get(url, timeout=12, headers=HDR)
        if r.status_code == 200:
            st = "Public"
            try:
                st = r.json().get("mtblsStudy", {}).get("studyStatus", "Public")
            except Exception:
                pass
            return {"acc": acc, "http": 200, "state": "PUBLIC", "detail": st}
        elif r.status_code in (401, 403):
            return {"acc": acc, "http": r.status_code, "state": "LOCKED", "detail": f"HTTP_{r.status_code}"}
        elif r.status_code == 404:
            return {"acc": acc, "http": 404, "state": "NOT_FOUND", "detail": "HTTP_404"}
        return {"acc": acc, "http": r.status_code, "state": "API_ERROR", "detail": f"HTTP_{r.status_code}"}
    except Exception as e:
        return {"acc": acc, "http": 0, "state": "API_ERROR", "detail": str(e)[:60]}

def probe_pxd_triple_api(acc):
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
        r = requests.get(
            f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON",
            timeout=10, headers=HDR
        )
        res["pc_http"] = r.status_code
        if r.status_code == 200 and ("datasetIdentifier" in r.text or "fullDatasetLinks" in r.text or "identifiers" in r.text):
            res["pc_public"] = True
            if not res["repo"]:
                low = r.text.lower()
                for k, label in (("iprox", "iProX"), ("massive", "MassIVE"), ("jpost", "jPOST"), ("pride", "PRIDE")):
                    if k in low:
                        res["repo"] = label
                        break
                if not res["repo"]:
                    res["repo"] = "ProteomeXchange"
        elif r.status_code == 200 and ("invalid" in r.text.lower() or "not found" in r.text.lower() or "error" in r.text.lower()):
            res["pc_http"] = 404  # logical not-found inside HTTP 200
    except Exception:
        res["pc_http"] = 0

    # Mandatory iProX ProXI check whenever PRIDE & ProteomeCentral do not confirm PUBLIC
    if not (res["pride_public"] or res["pc_public"]):
        try:
            r = requests.get(f"https://www.iprox.cn/proxi/datasets/{acc}", timeout=6, headers=HDR)
            res["iprox_http"] = r.status_code
            if r.status_code == 200 and ("accession" in r.text.lower() or "title" in r.text.lower()):
                try:
                    j = r.json()
                    if (isinstance(j, dict) and (j.get("identifiers") or j.get("title") or j.get("accession"))) or (isinstance(j, list) and len(j) > 0):
                        res["iprox_public"] = True
                        res["repo"] = "iProX"
                        res["sync_lag_save"] = True
                except Exception:
                    pass
        except Exception:
            res["iprox_http"] = 0

    if res["pride_public"] or res["pc_public"] or res["iprox_public"]:
        res["state"] = "PUBLIC"
        res["detail"] = "SAVED_BY_IPROX_PROXI" if res["sync_lag_save"] else f"PUBLIC_{res['repo']}"
    elif res["pride_http"] in (401, 403, 404) and res["pc_http"] in (401, 403, 404) and res["iprox_http"] in (401, 403, 404):
        res["state"] = "LOCKED_OR_UNAVAILABLE"
        res["detail"] = f"UNAVAILABLE(PRIDE={res['pride_http']},PC={res['pc_http']},iProX={res['iprox_http']})"
    elif res["pride_http"] in (401, 403, 404) and res["pc_http"] in (401, 403, 404) and res["iprox_http"] == 0:
        # Strict 0% FP rule: NEVER mark locked if iProX timed out!
        res["state"] = "IPROX_TIMEOUT_PENDING"
        res["detail"] = f"UNVERIFIED_IPROX_TIMEOUT(PRIDE={res['pride_http']},PC={res['pc_http']})"
    else:
        res["state"] = "API_ERROR"
        res["detail"] = f"ERR(PRIDE={res['pride_http']},PC={res['pc_http']},iProX={res['iprox_http']})"
    return res

def prefilter(items, target_region):
    out = []
    seen = set()
    for it in items:
        pmid = str(it.get("pmid", "")).strip()
        pmcid = str(it.get("pmcid", "")).strip().upper()
        doi = str(it.get("doi", "")).strip().lower()
        if not pmcid or not pmid or pmid in seen:
            continue
        if pmid in EX_PMIDS or doi in EX_DOIS or pmcid in EX_PMCIDS:
            continue
        pdate = parse_pub_date(it)
        if not pdate or pdate > CUTOFF_DATE:
            continue
        region, last_aff = classify_region(it)
        if region != target_region:
            continue
        seen.add(pmid)
        out.append((it, pdate, last_aff))
    return out

def process_arm(filtered, acc_re, probe_fn, region_label, target_n, is_mtbls=False):
    print(f"[{region_label}_{'MTBLS' if is_mtbls else 'PXD'}] Filtered pool={len(filtered)}, target N={target_n}")
    # Batch fetch annotations in groups of 8
    pmcids = [str(it.get("pmcid")).strip().upper() for it, _, _ in filtered]
    annot_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
        futs = [ex.submit(fetch_annotations_batch, pmcids[i:i+8]) for i in range(0, len(pmcids), 8)]
        for fut in concurrent.futures.as_completed(futs):
            try:
                annot_map.update(fut.result())
            except Exception:
                pass
    print(f"[{region_label}_{'MTBLS' if is_mtbls else 'PXD'}] Annotations fetched for {len(annot_map)}/{len(pmcids)} papers")

    # Select papers with author-generated target accessions
    to_probe = []
    for it, pdate, last_aff in filtered:
        pmcid = str(it.get("pmcid")).strip().upper()
        annots = annot_map.get(pmcid, [])
        if not annots:
            continue
        accs, mirrors, ipx, tp_only = extract_accs_from_annots(annots, acc_re)
        if not accs or tp_only:
            continue
        to_probe.append((it, pdate, last_aff, accs, mirrors, ipx))
        if len(to_probe) >= int(target_n * 1.4):
            break
    print(f"[{region_label}_{'MTBLS' if is_mtbls else 'PXD'}] Papers with author-gen accessions: {len(to_probe)}")

    def probe_paper(entry):
        it, pdate, last_aff, accs, mirrors, ipx = entry
        probes = [probe_fn(a) for a in accs]
        states = [p["state"] for p in probes]
        if is_mtbls:
            if any(s == "LOCKED" for s in states):
                ps = "LOCKED_401"
            elif any(s == "NOT_FOUND" for s in states) and not any(s == "PUBLIC" for s in states):
                ps = "NOT_FOUND_404"
            elif any(s == "PUBLIC" for s in states):
                ps = "PUBLIC_200"
            else:
                return None
        else:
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
            "pmid": str(it.get("pmid")), "pmcid": str(it.get("pmcid")).strip().upper(),
            "doi": str(it.get("doi", "")).lower(),
            "pub_year": int(it.get("pubYear", pdate.year)),
            "pub_date": pdate.strftime("%Y-%m-%d"),
            "months_elapsed": round((REF_DATE - pdate).days / 30.44, 1),
            "journal": it.get("journalTitle", ""),
            "pi_senior": authors[-1].get("fullName", "") if authors else "",
            "institution": last_aff, "region": region_label,
            "accessions": accs, "ipx_accessions": ipx,
            "mirrors": mirrors, "probes": probes, "paper_state": ps,
        }

    records = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
        futs = [ex.submit(probe_paper, e) for e in to_probe]
        for fut in concurrent.futures.as_completed(futs):
            try:
                rec = fut.result()
            except Exception:
                rec = None
            if rec:
                records.append(rec)
                if len(records) % 20 == 0:
                    print(f"[{region_label}_{'MTBLS' if is_mtbls else 'PXD'}] Probed {len(records)}/{target_n}")
    # Keep resolved papers first (excluding IPROX_TIMEOUT_PENDING from clean N=100 denominator if possible)
    clean = [r for r in records if r["paper_state"] != "IPROX_TIMEOUT_PENDING"]
    pending = [r for r in records if r["paper_state"] == "IPROX_TIMEOUT_PENDING"]
    return clean[:target_n], pending

def summarize(records, pending_count=0):
    locked_s = ("LOCKED_401", "LOCKED_UNAVAILABLE", "NOT_FOUND_404")
    n = len(records)
    lp = sum(1 for r in records if r["paper_state"] in locked_s)
    ex_l = sum(1 for r in records if r["paper_state"] in locked_s and not r["mirrors"])
    mi_l = sum(1 for r in records if r["paper_state"] in locked_s and r["mirrors"])
    saves = sum(1 for r in records for p in r["probes"] if p.get("sync_lag_save"))
    acc_t = sum(1 for r in records for p in r["probes"] if p["state"] not in ("API_ERROR", "IPROX_TIMEOUT_PENDING"))
    acc_l = sum(1 for r in records for p in r["probes"] if p["state"] in ("LOCKED", "NOT_FOUND", "LOCKED_OR_UNAVAILABLE"))
    by_y = {}
    for r in records:
        y = str(r["pub_year"])
        by_y.setdefault(y, {"total": 0, "locked": 0})
        by_y[y]["total"] += 1
        if r["paper_state"] in locked_s:
            by_y[y]["locked"] += 1
    return {
        "n_papers": n, "locked_papers": lp, "public_papers": n - lp,
        "paper_lockout_rate_pct": round(100.0 * lp / n, 2) if n else 0.0,
        "exclusive_locked_L1": ex_l, "mirror_backed_locked_L2": mi_l,
        "acc_total": acc_t, "acc_locked": acc_l,
        "acc_lockout_rate_pct": round(100.0 * acc_l / acc_t, 2) if acc_t else 0.0,
        "iprox_proxi_sync_lag_saves": saves,
        "iprox_timeout_pending_excluded": pending_count,
        "by_year": by_y,
    }

def main():
    t0 = time.time()
    print("=== C144 Annotations-API Omics RCT Starting ===")
    # Broad US/EU Top-12 filter (includes major biomedical campuses)
    USEU_AFF = '(AFF:Harvard OR AFF:Stanford OR AFF:MIT OR AFF:Oxford OR AFF:Cambridge OR AFF:UCSF OR AFF:"Johns Hopkins" OR AFF:NIH OR AFF:Yale OR AFF:Columbia OR AFF:Karolinska OR AFF:"ETH Zurich" OR AFF:"Max Planck" OR AFF:EMBL OR AFF:"Imperial College" OR AFF:UCL OR AFF:Pasteur OR AFF:"Francis Crick" OR AFF:Sanger)'
    CN_AFF = '(AFF:China)'

    # 1. MetaboLights US/EU Top-12
    mtbls_raw = []
    for yr in (2023, 2024, 2025):
        b = search_epmc(f'"MetaboLights" AND {USEU_AFF} AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}', page_size=100, max_pages=5)
        print(f"[MTBLS_USEU] search yr={yr} hits={len(b)}")
        mtbls_raw.extend(b)
    # If pool < 120, widen to broader US/EU Top institutions
    mtbls_filt = prefilter(mtbls_raw, "USEU_TOP12")
    if len(mtbls_filt) < 160:
        for yr in (2023, 2024, 2025):
            b = search_epmc(f'"MetaboLights" AND (AFF:University OR AFF:Institute) AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}', page_size=100, max_pages=4)
            mtbls_raw.extend(b)
        mtbls_filt = prefilter(mtbls_raw, "USEU_TOP12")
    mtbls_useu, _ = process_arm(mtbls_filt, MTBLS_RE, probe_mtbls, "USEU_TOP12", 100, is_mtbls=True)
    mtbls_sum = summarize(mtbls_useu)
    print(f"[MTBLS_USEU] DONE: {mtbls_sum}")

    # 2. PRIDE/PXD US/EU Top-12
    pxd_useu_raw = []
    for yr in (2023, 2024, 2025):
        b = search_epmc(f'"ProteomeXchange" AND {USEU_AFF} AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}', page_size=100, max_pages=3)
        print(f"[PXD_USEU] search yr={yr} hits={len(b)}")
        pxd_useu_raw.extend(b)
    pxd_useu_filt = prefilter(pxd_useu_raw, "USEU_TOP12")
    pxd_useu, pxd_useu_pend = process_arm(pxd_useu_filt, PXD_RE, probe_pxd_triple_api, "USEU_TOP12", 100, is_mtbls=False)
    pxd_useu_sum = summarize(pxd_useu, len(pxd_useu_pend))
    print(f"[PXD_USEU] DONE: {pxd_useu_sum}")

    # 3. PRIDE/PXD China
    pxd_cn_raw = []
    for yr in (2023, 2024, 2025):
        b = search_epmc(f'"ProteomeXchange" AND {CN_AFF} AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}', page_size=100, max_pages=3)
        print(f"[PXD_CHINA] search yr={yr} hits={len(b)}")
        pxd_cn_raw.extend(b)
    pxd_cn_filt = prefilter(pxd_cn_raw, "CHINA")
    pxd_cn, pxd_cn_pend = process_arm(pxd_cn_filt, PXD_RE, probe_pxd_triple_api, "CHINA", 100, is_mtbls=False)
    pxd_cn_sum = summarize(pxd_cn, len(pxd_cn_pend))
    print(f"[PXD_CHINA] DONE: {pxd_cn_sum}")

    # Fisher exact tests (two-sided)
    or_mp, p_mp = fisher_exact([[177, 101], [mtbls_sum["locked_papers"], mtbls_sum["public_papers"]]], "two-sided") if mtbls_sum["n_papers"] else (0, 1)
    or_ma, p_ma = fisher_exact([[194, 116], [mtbls_sum["acc_locked"], mtbls_sum["acc_total"] - mtbls_sum["acc_locked"]]], "two-sided") if mtbls_sum["acc_total"] else (0, 1)
    or_pp, p_pp = fisher_exact([[pxd_cn_sum["locked_papers"], pxd_cn_sum["public_papers"]], [pxd_useu_sum["locked_papers"], pxd_useu_sum["public_papers"]]], "two-sided") if (pxd_cn_sum["n_papers"] and pxd_useu_sum["n_papers"]) else (0, 1)
    or_pa, p_pa = fisher_exact([[pxd_cn_sum["acc_locked"], pxd_cn_sum["acc_total"] - pxd_cn_sum["acc_locked"]], [pxd_useu_sum["acc_locked"], pxd_useu_sum["acc_total"] - pxd_useu_sum["acc_locked"]]], "two-sided") if (pxd_cn_sum["acc_total"] and pxd_useu_sum["acc_total"]) else (0, 1)

    out = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "cutoff_date": CUTOFF_DATE.strftime("%Y-%m-%d"),
        "c109_china_mtbls_baseline": {"paper_locked": 177, "paper_total": 278, "paper_rate_pct": 63.67, "acc_locked": 194, "acc_total": 310, "acc_rate_pct": 62.58},
        "summaries": {"mtbls_useu": mtbls_sum, "pxd_china": pxd_cn_sum, "pxd_useu": pxd_useu_sum},
        "fisher_exact_tests": {
            "mtbls_cn_vs_useu_paper": {"odds_ratio": round(float(or_mp), 4), "p_value": float(p_mp)},
            "mtbls_cn_vs_useu_acc": {"odds_ratio": round(float(or_ma), 4), "p_value": float(p_ma)},
            "pxd_cn_vs_useu_paper": {"odds_ratio": round(float(or_pp), 4), "p_value": float(p_pp)},
            "pxd_cn_vs_useu_acc": {"odds_ratio": round(float(or_pa), 4), "p_value": float(p_pa)},
        },
        "records": {
            "mtbls_useu": mtbls_useu,
            "pxd_china": pxd_cn,
            "pxd_useu": pxd_useu,
            "pxd_china_iprox_pending": pxd_cn_pend,
            "pxd_useu_iprox_pending": pxd_useu_pend,
        },
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("=== ALL OMICS RCT DONE ===")
    print(json.dumps({"summaries": out["summaries"], "fisher_exact_tests": out["fisher_exact_tests"]}, indent=2))

if __name__ == "__main__":
    main()
