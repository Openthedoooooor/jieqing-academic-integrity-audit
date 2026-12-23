#!/usr/bin/env python3
"""
Cluster C144 — Script 1: Global Cross-Repository Omics Governance RCT
- Arm 1A: MetaboLights (MTBLS*) US/EU Top-12 Control (N=100, >=12m post-pub, 2023-2025 OA)
- Arm 1B: PRIDE / ProteomeXchange (PXD*) China (N=100) vs US/EU Top-12 (N=100)
Strict dual/triple-API anti-FP check: PRIDE v2 + ProteomeCentral JSON + iProX ProXI.
"""
import concurrent.futures
import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from scipy.stats import fisher_exact

WORK = Path.home() / "audit_C144"
WORK.mkdir(parents=True, exist_ok=True)
EX_PATH = WORK / "exclusion.json"
OUT_JSON = WORK / "omics_rct_results.json"

CUTOFF_DATE = datetime(2025, 12, 19, tzinfo=timezone.utc)
REF_DATE = datetime(2026, 12, 20, tzinfo=timezone.utc)
MAX_THREADS = 6
HDR = {"User-Agent": "ScientificIntegrityAudit/1.0 (academic-research)"}

# Load exclusion registry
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
    r"\bfrancis crick\b", r"\bsanger institute\b"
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

MIRROR_PATTERNS = [
    (re.compile(r"10\.6084/m9\.figshare\.\d+|figshare\.com/[^\s<\"']+", re.I), "figshare"),
    (re.compile(r"10\.5281/zenodo\.\d+|zenodo\.org/record[s]?/\d+", re.I), "zenodo"),
    (re.compile(r"\bOMIX\d{6}\b"), "OMIX"),
    (re.compile(r"\bST\d{6}\b"), "MetabolomicsWorkbench"),
    (re.compile(r"\bMSV\d{9}\b"), "MassIVE"),
    (re.compile(r"\bJPST\d{6}\b"), "jPOST"),
    (re.compile(r"sciencedb\.cn", re.I), "ScienceDB"),
    (re.compile(r"github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", re.I), "GitHub"),
    (re.compile(r"\b10\.17632/[A-Za-z0-9.]+\b"), "MendeleyData"),
    (re.compile(r"\bosf\.io/[A-Za-z0-9]+\b", re.I), "OSF"),
]

MTBLS_RE = re.compile(r"\bMTBLS\d{2,6}\b")
PXD_RE = re.compile(r"\bPXD\d{6}\b")
IPX_RE = re.compile(r"\bIPX\d{7,10}\b")

THIRD_PARTY_KW = re.compile(
    r"previously (?:published|deposited|reported|generated|acquired)|"
    r"re-?analy[sz]ed from|downloaded from|obtained from.*?(?:study|dataset|cohort)|"
    r"publicly available (?:dataset|data|metabolomics|proteomics)\s+(?:under|with|from)",
    re.I
)

def parse_pub_date(item):
    for k in ("firstPublicationDate", "electronicPublicationDate"):
        v = item.get(k)
        if v and re.match(r"^\d{4}-\d{2}-\d{2}$", v):
            return datetime.strptime(v, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    yr = item.get("pubYear")
    if yr and str(yr).isdigit():
        return datetime(int(yr), 7, 1, tzinfo=timezone.utc)
    return None

def search_epmc(query, page_size=100, max_pages=10):
    results = []
    cursor = "*"
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    for page in range(max_pages):
        params = {
            "query": query,
            "format": "json",
            "pageSize": page_size,
            "resultType": "core",
            "cursorMark": cursor,
        }
        ok = False
        for attempt in range(3):
            try:
                r = requests.get(url, params=params, timeout=40, headers=HDR)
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
                else:
                    print(f"[EPMC] HTTP {r.status_code} p{page} a{attempt}")
            except Exception as e:
                print(f"[EPMC] ERR p{page} a{attempt}: {e}")
                time.sleep(1.5 * (attempt + 1))
        if not ok:
            break
        time.sleep(0.3)
    return results

def classify_region(item):
    """Strict region classification using last author + full affiliation text."""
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

def fetch_xml(pmcid):
    if not pmcid:
        return ""
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    for attempt in range(2):
        try:
            r = requests.get(url, timeout=25, headers=HDR)
            if r.status_code == 200 and len(r.text) > 500:
                return r.text
        except Exception:
            time.sleep(0.5)
    return ""

def extract_mirrors(xml_text):
    found = []
    seen = set()
    for pat, label in MIRROR_PATTERNS:
        for m in pat.finditer(xml_text):
            val = m.group(0)
            key = f"{label}:{val}"
            if key not in seen:
                seen.add(key)
                found.append(key)
                if len(found) >= 8:
                    return found
    return found

def extract_author_accessions(xml_text, acc_re):
    """Extract accessions likely author-generated (preferring Data Availability section)."""
    if not xml_text:
        return [], False
    # Strip tags for context checking
    plain = re.sub(r"<[^>]+>", " ", xml_text)
    plain = re.sub(r"\s+", " ", plain)

    # Identify Data Availability / Accession / Data Deposition sections
    das_chunks = []
    for m in re.finditer(
        r"(?:data availability|availability of data|data deposition|data sharing|depositing data|accession (?:code|number)s?)",
        plain, re.I
    ):
        start = max(0, m.start() - 100)
        end = min(len(plain), m.end() + 1800)
        das_chunks.append(plain[start:end])

    das_text = " || ".join(das_chunks)
    accs_das = sorted(set(acc_re.findall(das_text))) if das_text else []
    target_text = das_text if accs_das else plain
    candidates = accs_das if accs_das else sorted(set(acc_re.findall(plain)))

    author_accs = []
    third_party_only = False
    for acc in candidates[:10]:
        # Inspect local window around accession
        m = re.search(rf".{{0,180}}\b{re.escape(acc)}\b.{{0,120}}", target_text)
        ctx = m.group(0) if m else ""
        if THIRD_PARTY_KW.search(ctx) and not re.search(r"deposited|submitted|generated|our data|this study", ctx, re.I):
            continue
        author_accs.append(acc)

    if candidates and not author_accs:
        third_party_only = True
    return author_accs, third_party_only

def probe_mtbls(acc):
    url = f"https://www.ebi.ac.uk/metabolights/ws/studies/{acc}"
    for attempt in range(2):
        try:
            r = requests.get(url, timeout=15, headers=HDR)
            if r.status_code == 200:
                status = "Public"
                try:
                    j = r.json()
                    status = j.get("mtblsStudy", {}).get("studyStatus", "Public")
                except Exception:
                    pass
                return {"acc": acc, "http": 200, "state": "PUBLIC", "detail": status}
            elif r.status_code in (401, 403):
                return {"acc": acc, "http": r.status_code, "state": "LOCKED", "detail": f"HTTP_{r.status_code}"}
            elif r.status_code == 404:
                return {"acc": acc, "http": 404, "state": "NOT_FOUND", "detail": "HTTP_404"}
            else:
                return {"acc": acc, "http": r.status_code, "state": "API_ERROR", "detail": f"HTTP_{r.status_code}"}
        except Exception as e:
            if attempt == 1:
                return {"acc": acc, "http": 0, "state": "API_ERROR", "detail": str(e)[:80]}
            time.sleep(0.5)

def probe_pxd_triple_api(acc):
    """Triple-API check: PRIDE REST v2 + ProteomeCentral JSON + iProX ProXI."""
    res = {
        "acc": acc,
        "pride_http": None, "pride_public": False,
        "pc_http": None, "pc_public": False,
        "iprox_http": None, "iprox_public": False,
        "repo": None,
        "state": "API_ERROR",
        "sync_lag_save": False,
        "detail": ""
    }
    errors = 0

    # 1. PRIDE REST v2
    try:
        r = requests.get(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}", timeout=12, headers=HDR)
        res["pride_http"] = r.status_code
        if r.status_code == 200 and '"accession"' in r.text:
            res["pride_public"] = True
            res["repo"] = "PRIDE"
    except Exception:
        res["pride_http"] = 0
        errors += 1

    # 2. ProteomeCentral JSON
    try:
        r = requests.get(
            f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={acc}&outputMode=JSON",
            timeout=12, headers=HDR
        )
        res["pc_http"] = r.status_code
        if r.status_code == 200:
            txt = r.text
            if "datasetIdentifier" in txt or "fullDatasetLinks" in txt or "identifiers" in txt:
                res["pc_public"] = True
                # Detect host repo
                if not res["repo"]:
                    if "iprox" in txt.lower():
                        res["repo"] = "iProX"
                    elif "massive" in txt.lower():
                        res["repo"] = "MassIVE"
                    elif "jpost" in txt.lower():
                        res["repo"] = "jPOST"
                    elif "pride" in txt.lower():
                        res["repo"] = "PRIDE"
                    else:
                        res["repo"] = "ProteomeXchange"
    except Exception:
        res["pc_http"] = 0
        errors += 1

    # 3. iProX ProXI (mandatory if not already confirmed public on PRIDE/PC!)
    if not (res["pride_public"] or res["pc_public"]):
        try:
            r = requests.get(f"https://www.iprox.cn/proxi/datasets/{acc}", timeout=14, headers=HDR)
            res["iprox_http"] = r.status_code
            if r.status_code == 200 and ("accession" in r.text.lower() or "title" in r.text.lower()):
                try:
                    j = r.json()
                    if isinstance(j, dict) and (j.get("identifiers") or j.get("title") or j.get("accession")):
                        res["iprox_public"] = True
                        res["repo"] = "iProX"
                        res["sync_lag_save"] = True
                    elif isinstance(j, list) and len(j) > 0:
                        res["iprox_public"] = True
                        res["repo"] = "iProX"
                        res["sync_lag_save"] = True
                except Exception:
                    pass
        except Exception:
            res["iprox_http"] = 0
            errors += 1

    if res["pride_public"] or res["pc_public"] or res["iprox_public"]:
        res["state"] = "PUBLIC"
        if res["sync_lag_save"]:
            res["detail"] = f"SAVED_BY_IPROX_PROXI (PRIDE={res['pride_http']}, PC={res['pc_http']}, iProX=200)"
        else:
            res["detail"] = f"PUBLIC ({res['repo']}: PRIDE={res['pride_http']}, PC={res['pc_http']})"
    elif errors == 0 and res["pride_http"] in (401, 403, 404) and res["pc_http"] in (200, 401, 403, 404) and res["iprox_http"] in (200, 401, 403, 404):
        res["state"] = "LOCKED_OR_UNAVAILABLE"
        res["detail"] = f"UNAVAILABLE (PRIDE={res['pride_http']}, PC={res['pc_http']}, iProX={res['iprox_http']})"
    else:
        res["state"] = "API_ERROR"
        res["detail"] = f"TRANSIENT_ERR (PRIDE={res['pride_http']}, PC={res['pc_http']}, iProX={res['iprox_http']})"
    return res

def process_mtbls_candidate(item):
    pmid = str(item.get("pmid", "")).strip()
    pmcid = str(item.get("pmcid", "")).strip().upper()
    doi = str(item.get("doi", "")).strip().lower()
    if not pmcid or not pmid:
        return None
    if pmid in EX_PMIDS or doi in EX_DOIS or pmcid in EX_PMCIDS:
        return None
    pdate = parse_pub_date(item)
    if not pdate or pdate > CUTOFF_DATE:
        return None
    region, last_aff = classify_region(item)
    if region != "USEU_TOP12":
        return None
    xml = fetch_xml(pmcid)
    if not xml:
        return None
    accs, tp_only = extract_author_accessions(xml, MTBLS_RE)
    if not accs or tp_only:
        return None
    mirrors = extract_mirrors(xml)
    probes = [probe_mtbls(a) for a in accs[:5]]
    states = [p["state"] for p in probes]
    if all(s == "API_ERROR" for s in states):
        paper_state = "API_ERROR"
    elif any(s == "LOCKED" for s in states):
        paper_state = "LOCKED_401"
    elif any(s == "NOT_FOUND" for s in states) and not any(s == "PUBLIC" for s in states):
        paper_state = "NOT_FOUND_404"
    elif any(s == "PUBLIC" for s in states):
        paper_state = "PUBLIC_200"
    else:
        paper_state = "API_ERROR"
    months_elapsed = round((REF_DATE - pdate).days / 30.44, 1)
    authors = item.get("authorList", {}).get("author", [])
    pi = authors[-1].get("fullName", "") if authors else ""
    return {
        "pmid": pmid, "pmcid": pmcid, "doi": doi,
        "pub_year": int(item.get("pubYear", pdate.year)),
        "pub_date": pdate.strftime("%Y-%m-%d"),
        "months_elapsed": months_elapsed,
        "journal": item.get("journalTitle", ""),
        "pi_senior": pi,
        "institution": last_aff,
        "region": region,
        "accessions": accs[:5],
        "mirrors": mirrors,
        "probes": probes,
        "paper_state": paper_state,
    }

def process_pxd_candidate(item, target_region):
    pmid = str(item.get("pmid", "")).strip()
    pmcid = str(item.get("pmcid", "")).strip().upper()
    doi = str(item.get("doi", "")).strip().lower()
    if not pmcid or not pmid:
        return None
    if pmid in EX_PMIDS or doi in EX_DOIS or pmcid in EX_PMCIDS:
        return None
    pdate = parse_pub_date(item)
    if not pdate or pdate > CUTOFF_DATE:
        return None
    region, last_aff = classify_region(item)
    if region != target_region:
        return None
    xml = fetch_xml(pmcid)
    if not xml:
        return None
    accs, tp_only = extract_author_accessions(xml, PXD_RE)
    if not accs or tp_only:
        return None
    ipx_accs = sorted(set(IPX_RE.findall(xml)))[:5]
    mirrors = extract_mirrors(xml)
    probes = [probe_pxd_triple_api(a) for a in accs[:5]]
    states = [p["state"] for p in probes]
    if all(s == "API_ERROR" for s in states):
        paper_state = "API_ERROR"
    elif any(s == "LOCKED_OR_UNAVAILABLE" for s in states):
        paper_state = "LOCKED_UNAVAILABLE"
    elif any(s == "PUBLIC" for s in states):
        paper_state = "PUBLIC"
    else:
        paper_state = "API_ERROR"
    months_elapsed = round((REF_DATE - pdate).days / 30.44, 1)
    authors = item.get("authorList", {}).get("author", [])
    pi = authors[-1].get("fullName", "") if authors else ""
    return {
        "pmid": pmid, "pmcid": pmcid, "doi": doi,
        "pub_year": int(item.get("pubYear", pdate.year)),
        "pub_date": pdate.strftime("%Y-%m-%d"),
        "months_elapsed": months_elapsed,
        "journal": item.get("journalTitle", ""),
        "pi_senior": pi,
        "institution": last_aff,
        "region": region,
        "accessions": accs[:5],
        "ipx_accessions": ipx_accs,
        "mirrors": mirrors,
        "probes": probes,
        "paper_state": paper_state,
    }

def collect_arm(candidates, fn, target_n=100, label="arm"):
    collected = []
    seen_pmids = set()
    print(f"[{label}] Processing {len(candidates)} candidates for target N={target_n}...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
        # Process in chunks to stop cleanly at target_n
        idx = 0
        while len(collected) < target_n and idx < len(candidates):
            chunk = candidates[idx:idx + 24]
            idx += 24
            futs = [ex.submit(fn, c) for c in chunk]
            for fut in concurrent.futures.as_completed(futs):
                try:
                    rec = fut.result()
                except Exception as e:
                    continue
                if not rec or rec["pmid"] in seen_pmids:
                    continue
                if rec["paper_state"] == "API_ERROR":
                    continue
                seen_pmids.add(rec["pmid"])
                collected.append(rec)
                if len(collected) % 20 == 0 or len(collected) == target_n:
                    print(f"[{label}] Progress: {len(collected)}/{target_n} resolved")
                if len(collected) >= target_n:
                    break
    return collected[:target_n]

def summarize_arm(records, locked_states=("LOCKED_401", "LOCKED_UNAVAILABLE", "NOT_FOUND_404")):
    n_papers = len(records)
    locked_papers = sum(1 for r in records if r["paper_state"] in locked_states)
    excl_locked = sum(1 for r in records if r["paper_state"] in locked_states and not r["mirrors"])
    mirror_locked = sum(1 for r in records if r["paper_state"] in locked_states and r["mirrors"])
    sync_saves = sum(1 for r in records for p in r["probes"] if p.get("sync_lag_save"))
    acc_total = 0
    acc_locked = 0
    by_year = {}
    for r in records:
        y = str(r["pub_year"])
        by_year.setdefault(y, {"total": 0, "locked": 0})
        by_year[y]["total"] += 1
        if r["paper_state"] in locked_states:
            by_year[y]["locked"] += 1
        for p in r["probes"]:
            if p["state"] != "API_ERROR":
                acc_total += 1
                if p["state"] in ("LOCKED", "NOT_FOUND", "LOCKED_OR_UNAVAILABLE"):
                    acc_locked += 1
    return {
        "n_papers": n_papers,
        "locked_papers": locked_papers,
        "public_papers": n_papers - locked_papers,
        "paper_lockout_rate_pct": round(100.0 * locked_papers / n_papers, 2) if n_papers else 0.0,
        "exclusive_locked_L1": excl_locked,
        "mirror_backed_locked_L2": mirror_locked,
        "acc_total": acc_total,
        "acc_locked": acc_locked,
        "acc_lockout_rate_pct": round(100.0 * acc_locked / acc_total, 2) if acc_total else 0.0,
        "iprox_proxi_sync_lag_saves": sync_saves,
        "by_year": by_year,
    }

def main():
    t0 = time.time()
    print("=== C144 Omics RCT Starting ===")

    # 1. Search MTBLS US/EU (avoid slow leading/trailing wildcard queries)
    print("[MTBLS] Searching EuropePMC 2023-2025 OA...")
    mtbls_raw = []
    for yr in (2023, 2024, 2025):
        q = f'"MetaboLights" AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}'
        batch = search_epmc(q, page_size=100, max_pages=8)
        print(f"[MTBLS] year={yr} hits={len(batch)}")
        mtbls_raw.extend(batch)
    print(f"[MTBLS] Total raw hits: {len(mtbls_raw)}")
    # Interleave years so N=100 is balanced across 2023-2025
    by_yr = {}
    for it in mtbls_raw:
        y = str(it.get("pubYear", "0"))
        by_yr.setdefault(y, []).append(it)
    interleaved_mtbls = []
    max_len = max((len(v) for v in by_yr.values()), default=0)
    for i in range(max_len):
        for y in ("2023", "2024", "2025"):
            if i < len(by_yr.get(y, [])):
                interleaved_mtbls.append(by_yr[y][i])
    mtbls_useu = collect_arm(interleaved_mtbls, process_mtbls_candidate, target_n=100, label="MTBLS_USEU")
    mtbls_useu_sum = summarize_arm(mtbls_useu)

    # 2. Search PXD (both China and US/EU)
    print("[PXD] Searching EuropePMC 2023-2025 OA...")
    pxd_raw = []
    for yr in (2023, 2024, 2025):
        q = f'"ProteomeXchange" AND OPEN_ACCESS:Y AND PUB_YEAR:{yr}'
        batch = search_epmc(q, page_size=100, max_pages=8)
        print(f"[PXD] year={yr} hits={len(batch)}")
        pxd_raw.extend(batch)
    print(f"[PXD] Total raw hits: {len(pxd_raw)}")
    by_yr_p = {}
    for it in pxd_raw:
        y = str(it.get("pubYear", "0"))
        by_yr_p.setdefault(y, []).append(it)
    interleaved_pxd = []
    max_len_p = max((len(v) for v in by_yr_p.values()), default=0)
    for i in range(max_len_p):
        for y in ("2023", "2024", "2025"):
            if i < len(by_yr_p.get(y, [])):
                interleaved_pxd.append(by_yr_p[y][i])
    pxd_cn = collect_arm(interleaved_pxd, lambda x: process_pxd_candidate(x, "CHINA"), target_n=100, label="PXD_CHINA")
    pxd_useu = collect_arm(interleaved_pxd, lambda x: process_pxd_candidate(x, "USEU_TOP12"), target_n=100, label="PXD_USEU")
    pxd_cn_sum = summarize_arm(pxd_cn)
    pxd_useu_sum = summarize_arm(pxd_useu)

    # 3. Statistical tests (Fisher exact, two-sided)
    # MetaboLights: C109 China (177/278 papers, 194/310 accs) vs C144 US/EU
    cn_mtbls_locked_p, cn_mtbls_pub_p = 177, 101
    useu_mtbls_locked_p = mtbls_useu_sum["locked_papers"]
    useu_mtbls_pub_p = mtbls_useu_sum["public_papers"]
    or_mtbls_p, p_mtbls_p = fisher_exact(
        [[cn_mtbls_locked_p, cn_mtbls_pub_p], [useu_mtbls_locked_p, useu_mtbls_pub_p]],
        alternative="two-sided"
    )

    cn_mtbls_locked_a, cn_mtbls_pub_a = 194, 116
    useu_mtbls_locked_a = mtbls_useu_sum["acc_locked"]
    useu_mtbls_pub_a = mtbls_useu_sum["acc_total"] - mtbls_useu_sum["acc_locked"]
    or_mtbls_a, p_mtbls_a = fisher_exact(
        [[cn_mtbls_locked_a, cn_mtbls_pub_a], [useu_mtbls_locked_a, useu_mtbls_pub_a]],
        alternative="two-sided"
    )

    # PRIDE/PXD: C144 China vs US/EU
    or_pxd_p, p_pxd_p = fisher_exact(
        [[pxd_cn_sum["locked_papers"], pxd_cn_sum["public_papers"]],
         [pxd_useu_sum["locked_papers"], pxd_useu_sum["public_papers"]]],
        alternative="two-sided"
    )
    or_pxd_a, p_pxd_a = fisher_exact(
        [[pxd_cn_sum["acc_locked"], pxd_cn_sum["acc_total"] - pxd_cn_sum["acc_locked"]],
         [pxd_useu_sum["acc_locked"], pxd_useu_sum["acc_total"] - pxd_useu_sum["acc_locked"]]],
        alternative="two-sided"
    )

    output = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "cutoff_date": CUTOFF_DATE.strftime("%Y-%m-%d"),
        "c109_china_mtbls_baseline": {
            "paper_locked": 177, "paper_total": 278, "paper_rate_pct": 63.67,
            "acc_locked": 194, "acc_total": 310, "acc_rate_pct": 62.58,
        },
        "summaries": {
            "mtbls_useu": mtbls_useu_sum,
            "pxd_china": pxd_cn_sum,
            "pxd_useu": pxd_useu_sum,
        },
        "fisher_exact_tests": {
            "mtbls_cn_vs_useu_paper": {"odds_ratio": round(float(or_mtbls_p), 4), "p_value": float(p_mtbls_p)},
            "mtbls_cn_vs_useu_acc": {"odds_ratio": round(float(or_mtbls_a), 4), "p_value": float(p_mtbls_a)},
            "pxd_cn_vs_useu_paper": {"odds_ratio": round(float(or_pxd_p), 4), "p_value": float(p_pxd_p)},
            "pxd_cn_vs_useu_acc": {"odds_ratio": round(float(or_pxd_a), 4), "p_value": float(p_pxd_a)},
        },
        "records": {
            "mtbls_useu": mtbls_useu,
            "pxd_china": pxd_cn,
            "pxd_useu": pxd_useu,
        },
    }
    OUT_JSON.write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")
    print("=== DONE ===")
    print(json.dumps({
        "summaries": output["summaries"],
        "fisher_exact_tests": output["fisher_exact_tests"],
    }, indent=2))

if __name__ == "__main__":
    main()
