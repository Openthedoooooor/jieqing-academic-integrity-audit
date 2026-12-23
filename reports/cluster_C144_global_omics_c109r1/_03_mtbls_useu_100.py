#!/usr/bin/env python3
"""
Cluster C144 — Script 3: Full N=100 US/EU MetaboLights (MTBLS*) Governance Control
Uses EuropePMC search (country AFF filter for US/EU, excluding China) +
EuropePMC Accession Numbers Annotations API (HTTP 200) +
live EBI MetaboLights API (https://www.ebi.ac.uk/metabolights/ws/studies/{acc}).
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
OUT_JSON = WORK / "mtbls_useu_100.json"

CUTOFF_DATE = datetime(2025, 12, 19, tzinfo=timezone.utc)
REF_DATE = datetime(2026, 12, 20, tzinfo=timezone.utc)
MAX_THREADS = 6
HDR = {"User-Agent": "ScientificIntegrityAudit/1.0"}

ex_data = json.loads(EX_PATH.read_text(encoding="utf-8")) if EX_PATH.exists() else {"pmids": [], "dois": [], "pmcids": []}
EX_PMIDS = set(ex_data.get("pmids", []))
EX_DOIS = set(d.lower() for d in ex_data.get("dois", []))
EX_PMCIDS = set(p.upper() for p in ex_data.get("pmcids", []))

USEU_COUNTRY_RE = re.compile(
    r"\b(united states|usa|u\.s\.a\.|united kingdom|\buk\b|england|scotland|germany|france|"
    r"switzerland|sweden|netherlands|denmark|italy|spain|belgium|austria|norway|finland|"
    r"ireland|portugal|poland|czech|hungary|greece|harvard|stanford|mit|oxford|cambridge|"
    r"yale|columbia|berkeley|ucsf|johns hopkins|nih|karolinska|eth zurich|max planck|embl|"
    r"imperial college|ucl|pasteur|crick|sanger)\b", re.I
)
TOP12_RE = re.compile(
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
MTBLS_RE = re.compile(r"^MTBLS\d{2,6}$")
THIRD_PARTY_KW = re.compile(
    r"previously (?:published|deposited|reported|generated|acquired)|"
    r"re-?analy[sz]ed from|downloaded from", re.I
)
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

def search_epmc(query, page_size=100, max_pages=10):
    results = []
    cursor = "*"
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    for _ in range(max_pages):
        ok = False
        for attempt in range(3):
            try:
                r = requests.get(url, params={
                    "query": query, "format": "json", "pageSize": page_size,
                    "resultType": "core", "cursorMark": cursor
                }, timeout=30, headers=HDR)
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
            except Exception:
                time.sleep(1.0)
        if not ok:
            break
    return results

def fetch_annotations_batch(pmcids):
    out = {}
    url = "https://www.ebi.ac.uk/europepmc/annotations_api/annotationsByArticleIds"
    for i in range(0, len(pmcids), 8):
        chunk = pmcids[i:i+8]
        ids_param = ",".join(f"PMC:{p}" for p in chunk)
        try:
            r = requests.get(url, params={
                "articleIds": ids_param, "type": "Accession Numbers", "format": "JSON"
            }, timeout=20, headers=HDR)
            if r.status_code == 200:
                for entry in r.json():
                    pc = (entry.get("pmcid") or "").upper()
                    if pc:
                        out[pc] = entry.get("annotations", [])
        except Exception:
            pass
    return out

def probe_mtbls(acc):
    url = f"https://www.ebi.ac.uk/metabolights/ws/studies/{acc}"
    for attempt in range(2):
        try:
            r = requests.get(url, timeout=14, headers=HDR)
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
            if attempt == 1:
                return {"acc": acc, "http": 0, "state": "API_ERROR", "detail": str(e)[:60]}
            time.sleep(0.5)

def main():
    t0 = time.time()
    print("=== C144 US/EU MetaboLights N=100 Control Starting ===")
    raw = []
    # Query all 2023-2025 OA MetaboLights papers (~1,567 total, or narrower 2023-2025 US/EU)
    for yr in (2023, 2024, 2025):
        q = f'"MetaboLights" AND OPEN_ACCESS:Y AND PUB_YEAR:{yr} AND NOT AFF:China'
        b = search_epmc(q, page_size=100, max_pages=8)
        print(f"[MTBLS] yr={yr} hits={len(b)}")
        raw.extend(b)

    # Filter strictly: pure US/EU, NO China anywhere in affiliations, >=12m post-pub, zero overlap
    pool_top12 = []
    pool_other = []
    seen = set()
    for it in raw:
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
        authors = it.get("authorList", {}).get("author", [])
        aff_top = it.get("affiliation", "") or ""
        all_affs = [aff_top]
        last_aff = ""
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
        if CHINA_RE.search(joined):
            continue
        if not USEU_COUNTRY_RE.search(last_aff):
            continue
        seen.add(pmid)
        is_t12 = bool(TOP12_RE.search(last_aff))
        entry = (it, pdate, last_aff, is_t12)
        if is_t12:
            pool_top12.append(entry)
        else:
            pool_other.append(entry)

    # Prioritize Top-12 first, then broader US/EU to reach N=100 clean resolved papers
    combined = pool_top12 + pool_other
    print(f"[MTBLS] Clean US/EU pool={len(combined)} (Top12={len(pool_top12)}, Other_USEU={len(pool_other)})")

    pmcids = [str(it.get("pmcid")).strip().upper() for it, _, _, _ in combined]
    annot_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
        futs = [ex.submit(fetch_annotations_batch, pmcids[i:i+8]) for i in range(0, len(pmcids), 8)]
        for fut in concurrent.futures.as_completed(futs):
            try:
                annot_map.update(fut.result())
            except Exception:
                pass
    print(f"[MTBLS] Annotations fetched: {len(annot_map)}/{len(pmcids)}")

    to_probe = []
    for it, pdate, last_aff, is_t12 in combined:
        pmcid = str(it.get("pmcid")).strip().upper()
        annots = annot_map.get(pmcid, [])
        accs = set()
        mirrors = set()
        has_any = False
        for a in annots:
            exact = (a.get("exact") or "").strip().upper()
            sub = (a.get("subType") or "").lower()
            ctx = (a.get("prefix") or "") + " " + exact + " " + (a.get("postfix") or "")
            if any(ms in sub for ms in MIRROR_SUBTYPES) or exact.startswith(("OMIX", "MSV", "JPST", "ST00")):
                mirrors.add(f"{sub or 'mirror'}:{exact}")
            if MTBLS_RE.match(exact):
                has_any = True
                if THIRD_PARTY_KW.search(ctx) and not re.search(r"deposit|submit|generat|this study", ctx, re.I):
                    continue
                accs.add(exact)
        if not accs or (has_any and not accs):
            continue
        to_probe.append((it, pdate, last_aff, is_t12, sorted(accs)[:4], sorted(mirrors)[:4]))

    print(f"[MTBLS] Candidate papers with author-gen MTBLS*: {len(to_probe)}")

    def probe_one(entry):
        it, pdate, last_aff, is_t12, accs, mirrors = entry
        probes = [probe_mtbls(a) for a in accs]
        states = [p["state"] for p in probes]
        if any(s == "LOCKED" for s in states):
            ps = "LOCKED_401"
        elif any(s == "NOT_FOUND" for s in states) and not any(s == "PUBLIC" for s in states):
            ps = "NOT_FOUND_404"
        elif any(s == "PUBLIC" for s in states):
            ps = "PUBLIC_200"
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
            "institution": last_aff,
            "is_top12": is_t12,
            "region": "USEU_TOP12" if is_t12 else "USEU_OTHER",
            "accessions": accs, "mirrors": mirrors, "probes": probes, "paper_state": ps,
        }

    records = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
        futs = [ex.submit(probe_one, e) for e in to_probe[:180]]
        for fut in concurrent.futures.as_completed(futs):
            try:
                rec = fut.result()
            except Exception:
                rec = None
            if rec:
                records.append(rec)
                if len(records) % 20 == 0:
                    print(f"[MTBLS] Probed {len(records)}/100")

    # Take up to N=100 (Top-12 prioritized)
    records.sort(key=lambda r: (not r["is_top12"], r["pub_date"]))
    rec100 = records[:100]

    def stats_block(rs):
        n = len(rs)
        lp = sum(1 for r in rs if r["paper_state"] in ("LOCKED_401", "NOT_FOUND_404"))
        l401 = sum(1 for r in rs if r["paper_state"] == "LOCKED_401")
        l404 = sum(1 for r in rs if r["paper_state"] == "NOT_FOUND_404")
        ex_l = sum(1 for r in rs if r["paper_state"] in ("LOCKED_401", "NOT_FOUND_404") and not r["mirrors"])
        mi_l = sum(1 for r in rs if r["paper_state"] in ("LOCKED_401", "NOT_FOUND_404") and r["mirrors"])
        acc_t = sum(1 for r in rs for p in r["probes"] if p["state"] != "API_ERROR")
        acc_l = sum(1 for r in rs for p in r["probes"] if p["state"] in ("LOCKED", "NOT_FOUND"))
        acc_401 = sum(1 for r in rs for p in r["probes"] if p["state"] == "LOCKED")
        by_y = {}
        for r in rs:
            y = str(r["pub_year"])
            by_y.setdefault(y, {"total": 0, "locked": 0})
            by_y[y]["total"] += 1
            if r["paper_state"] in ("LOCKED_401", "NOT_FOUND_404"):
                by_y[y]["locked"] += 1
        return {
            "n_papers": n, "locked_papers": lp, "locked_401": l401, "not_found_404": l404,
            "public_papers": n - lp,
            "paper_lockout_rate_pct": round(100.0 * lp / n, 2) if n else 0.0,
            "exclusive_locked_L1": ex_l, "mirror_backed_locked_L2": mi_l,
            "acc_total": acc_t, "acc_locked": acc_l, "acc_401": acc_401,
            "acc_lockout_rate_pct": round(100.0 * acc_l / acc_t, 2) if acc_t else 0.0,
            "by_year": by_y,
        }

    s_all = stats_block(rec100)
    s_t12 = stats_block([r for r in rec100 if r["is_top12"]])
    s_oth = stats_block([r for r in rec100 if not r["is_top12"]])

    # Compare vs C109 China (177/278 papers, 194/310 accessions)
    or_p, p_p = fisher_exact([[177, 101], [s_all["locked_papers"], s_all["public_papers"]]], "two-sided")
    or_a, p_a = fisher_exact([[194, 116], [s_all["acc_locked"], s_all["acc_total"] - s_all["acc_locked"]]], "two-sided")
    or_p401, p_p401 = fisher_exact([[177, 101], [s_all["locked_401"], s_all["n_papers"] - s_all["locked_401"]]], "two-sided")

    out = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_resolved_available": len(records),
        "summary_useu_100": s_all,
        "summary_top12_subset": s_t12,
        "summary_other_useu_subset": s_oth,
        "fisher_vs_c109_china": {
            "paper_any_lock_vs_cn": {"odds_ratio": round(float(or_p), 4), "p_value": float(p_p)},
            "paper_401_only_vs_cn": {"odds_ratio": round(float(or_p401), 4), "p_value": float(p_p401)},
            "acc_any_lock_vs_cn": {"odds_ratio": round(float(or_a), 4), "p_value": float(p_a)},
        },
        "records": rec100,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("=== MTBLS US/EU DONE ===")
    print(json.dumps({
        "summary_useu_100": s_all,
        "summary_top12_subset": s_t12,
        "fisher_vs_c109_china": out["fisher_vs_c109_china"],
    }, indent=2))

if __name__ == "__main__":
    main()
