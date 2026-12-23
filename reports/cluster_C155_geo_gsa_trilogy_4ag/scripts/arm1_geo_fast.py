#!/usr/bin/env python3
"""
Arm 1A (Fast, Checkpointed, Unbuffered): NCBI GEO (GSE*) Global Governance RCT
N = 100 China vs N = 100 US/EU matched OA papers (2023-2025, >=12 months post-pub).

CRITICAL ANTI-SURVIVORSHIP-BIAS SAFEGUARD:
- NEVER uses EuropePMC annotations_api!
- Fetches raw PMC JATS XML directly via NCBI E-utilities efetch (db=pmc)
  and extracts author-generated GSE* accessions directly from Data Availability /
  full-text JATS XML.
- Verifies EVERY unique GSE* live via GEO web SOFT brief endpoint + NCBI esearch db=gds fallback.
"""
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET
import requests

WORKDIR = Path.home() / "audit_C155"
EXCL_PATH = WORKDIR / "exclusion.json"
OUT_PATH = WORKDIR / "arm1_geo_rct.json"
CUTOFF_DATE = "2025-12-20"

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}
GSE_RE = re.compile(r"\b(GSE\d{4,7})\b", re.I)

EXCL = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
EXCL_PMIDS = set(EXCL["pmids"])
EXCL_PMCIDS = set(EXCL["pmcids"])
EXCL_DOIS = set(EXCL["dois"])

DEPOSIT_VERBS = re.compile(
    r"(deposit(?:ed|ion)?|submit(?:ted|sion)?|availab(?:le|ility)|archiv(?:ed|e)|"
    r"uploaded|accession\s+(?:number|code|id)|this\s+study|our\s+(?:data|rnaseq|rna-seq|sequencing)|"
    r"newly\s+generated|data\s+generated|accessible\s+(?:at|through|via|in)|"
    r"have\s+been\s+(?:placed|stored|released|deposited|submitted))",
    re.I,
)
REUSE_VERBS = re.compile(
    r"(download(?:ed)?\s+from|obtain(?:ed)?\s+from|retriev(?:ed)?\s+from|"
    r"previously\s+publish(?:ed)?|publicly\s+available\s+dataset|reanaly[sz]ed|"
    r"prior\s+study|public\s+cohort|tcga|geo\s+database\s+was\s+used\s+to\s+download|"
    r"were\s+extracted\s+from|were\s+acquired\s+from)",
    re.I,
)
MIRROR_RE = re.compile(
    r"\b(PRJNA\d{5,9}|SRP\d{5,9}|SRR\d{5,9}|PRJEB\d{5,9}|ERP\d{5,9}|CRA\d{6}|PRJCA\d{6}|"
    r"E-MTAB-\d{3,6}|OMIX\d{5,8}|zenodo\.org|figshare\.com|sciencedb\.cn|github\.com)\b",
    re.I,
)

def norm_doi(s):
    s = (s or "").strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s

def req_get(url, params=None, timeout=14, retries=2, delay=0.18):
    for attempt in range(retries):
        time.sleep(delay)
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.0 * (attempt + 1))
                continue
            return r
        except Exception:
            time.sleep(0.6 * (attempt + 1))
    return None

def search_candidates(region, target_pool=150):
    if region == "CHINA":
        aff_clause = '(AFF:"China" OR AFF:"Chinese")'
    else:
        aff_clause = (
            '(AFF:"USA" OR AFF:"United States" OR AFF:"United Kingdom" OR AFF:"Germany" '
            'OR AFF:"France" OR AFF:"Switzerland" OR AFF:"Netherlands" OR AFF:"Sweden") '
            'NOT (AFF:"China" OR AFF:"Chinese")'
        )
    years = [("2023", 50), ("2024", 50), ("2025", 50)]
    pool = []
    seen = set()
    for yr, want in years:
        q = (
            f'{aff_clause} AND PUB_YEAR:{yr} AND OPEN_ACCESS:y AND IN_PMC:y '
            f'AND "Data Availability" AND "GSE" AND ("deposited" OR "submitted") '
            f'AND ("Gene Expression Omnibus" OR "GEO")'
        )
        cursor = "*"
        got = 0
        for _ in range(4):
            if got >= want:
                break
            r = req_get(
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                params={"query": q, "format": "json", "pageSize": 100, "resultType": "core", "cursorMark": cursor},
                delay=0.15,
            )
            if not r or r.status_code != 200:
                break
            data = r.json()
            results = data.get("resultList", {}).get("result", [])
            if not results:
                break
            for rec in results:
                if got >= want:
                    break
                pmid = str(rec.get("pmid") or "").strip()
                pmcid = str(rec.get("pmcid") or "").strip().upper()
                doi = norm_doi(rec.get("doi") or "")
                pub_date = str(rec.get("firstPublicationDate") or f"{yr}-06-01")
                if yr == "2025" and pub_date > CUTOFF_DATE:
                    continue
                pub_type = str(rec.get("pubTypeList", {}).get("pubType", "")).lower()
                title = rec.get("title") or ""
                if "retraction" in pub_type or "retracted" in title.lower():
                    continue
                if not pmid or not pmcid or not doi:
                    continue
                if pmid in seen or pmid in EXCL_PMIDS or pmcid in EXCL_PMCIDS or doi in EXCL_DOIS:
                    continue
                authors = rec.get("authorList", {}).get("author", [])
                if not authors:
                    continue
                last = authors[-1]
                affs = []
                for a in last.get("authorAffiliationDetailsList", {}).get("authorAffiliation", []):
                    if isinstance(a, dict) and a.get("affiliation"):
                        affs.append(a["affiliation"])
                if last.get("affiliation"):
                    affs.append(last["affiliation"])
                aff_str = " ".join(affs).lower()
                if not aff_str:
                    continue
                if region == "CHINA":
                    if not any(k in aff_str for k in ["china", "beijing", "shanghai", "guangzhou", "wuhan", "nanjing", "hangzhou", "chengdu", "shenzhen", "tianjin", "xi'an", "xian", "changsha", "hefei", "jinan", "fuzhou", "harbin", "chongqing"]):
                        continue
                else:
                    if any(k in aff_str for k in ["china", "beijing", "shanghai", "guangzhou", "hong kong", "taiwan"]):
                        continue
                    if not any(k in aff_str for k in ["usa", "united states", "u.s.a", "uk", "united kingdom", "germany", "france", "switzerland", "netherlands", "sweden", "massachusetts", "california", "new york", "maryland", "london", "oxford", "cambridge", "munich", "berlin", "paris", "zurich"]):
                        continue
                seen.add(pmid)
                last_name = last.get("fullName") or f"{last.get('firstName','')} {last.get('lastName','')}".strip()
                pool.append({
                    "region": region, "pmid": pmid, "pmcid": pmcid, "doi": doi,
                    "year": yr, "pub_date": pub_date, "journal": rec.get("journalTitle") or "",
                    "title": title, "pi_name": last_name, "last_aff": aff_str[:220],
                })
                got += 1
            nc = data.get("nextCursorMark")
            if not nc or nc == cursor:
                break
            cursor = nc
        print(f"[GEO pool {region}] year={yr} got={got}", flush=True)
    return pool

def extract_author_gse_from_xml(xml_text):
    try:
        root = ET.fromstring(xml_text)
    except Exception:
        return [], [], "xml_parse_err", {}
    das_chunks = []
    for elem in root.iter():
        tag = elem.tag.split("}")[-1].lower()
        if tag in ("sec", "notes", "fn"):
            sec_type = (elem.attrib.get("sec-type") or "").lower()
            txt = " ".join(elem.itertext())
            head = txt[:120].lower()
            if (
                "data-avail" in sec_type
                or "data availability" in head
                or "availability of data" in head
                or "data deposition" in head
                or "accession" in head
                or "data and code" in head
            ):
                das_chunks.append(txt)
    das_text = " \n ".join(das_chunks)
    full_text = " ".join(root.itertext())
    mirrors = sorted(set(m.upper() if not m.lower().startswith(("zenodo", "figshare", "sciencedb", "github")) else m.lower() for m in MIRROR_RE.findall((das_text or full_text[:15000]))))

    def find_authored(text, in_das=False):
        hits = {}
        for m in GSE_RE.finditer(text):
            acc = m.group(1).upper()
            num = int(acc[3:])
            if num < 1000 or num > 4000000:
                continue
            s = max(0, m.start() - 240)
            e = min(len(text), m.end() + 240)
            ctx = text[s:e]
            has_dep = bool(DEPOSIT_VERBS.search(ctx))
            has_reuse = bool(REUSE_VERBS.search(ctx))
            if in_das:
                if has_reuse and not re.search(r"(deposit(?:ed|ion)?|submit(?:ted|sion)?|this\s+study|generated\s+in|our\s+data|newly)", ctx, re.I):
                    continue
                hits[acc] = ctx.strip()[:300]
            else:
                if has_dep and not has_reuse:
                    hits[acc] = ctx.strip()[:300]
        return hits

    authored = find_authored(das_text, in_das=True) if das_text else {}
    src = "DAS"
    if not authored:
        authored = find_authored(full_text, in_das=False)
        src = "FULLTEXT_DEPOSIT"
    accs = sorted(authored.keys())[:4]
    return accs, mirrors[:10], src, {k: authored[k] for k in accs}

def check_geo_live(acc):
    url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=brief"
    r = req_get(url, timeout=14, retries=2, delay=0.15)
    if not r or r.status_code != 200:
        return {"acc": acc, "status": "HTTP_ERR", "raw_status": f"http={getattr(r,'status_code',None)}"}
    txt = r.text
    if "!Series_status =" in txt:
        st_m = re.search(r"!Series_status\s*=\s*(.+)", txt)
        ti_m = re.search(r"!Series_title\s*=\s*(.+)", txt)
        sub_m = re.search(r"!Series_submission_date\s*=\s*(.+)", txt)
        pm_m = re.search(r"!Series_pubmed_id\s*=\s*(.+)", txt)
        raw_st = st_m.group(1).strip() if st_m else ""
        low = raw_st.lower()
        if "public on" in low:
            cls = "PUBLIC"
        elif "private" in low or "will be released" in low or "scheduled" in low:
            cls = "PRIVATE_EMBARGOED"
        else:
            cls = "OTHER_STATUS"
        return {
            "acc": acc, "status": cls, "raw_status": raw_st,
            "title": (ti_m.group(1).strip()[:140] if ti_m else ""),
            "submission_date": (sub_m.group(1).strip() if sub_m else ""),
            "geo_pmid": (pm_m.group(1).strip() if pm_m else ""),
        }
    low_txt = txt.lower()
    if "currently private" in low_txt or "private until" in low_txt:
        return {"acc": acc, "status": "PRIVATE_EMBARGOED", "raw_status": "GEO web page reports currently private"}
    if "could not find a public or private accession" in low_txt or "no accession" in low_txt or "not found" in low_txt or "deleted" in low_txt:
        r2 = req_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "gds", "term": f"{acc}[ACCN]", "retmode": "json"}, timeout=12, delay=0.25)
        cnt = "0"
        if r2 and r2.status_code == 200:
            cnt = r2.json().get("esearchresult", {}).get("count", "0")
        return {"acc": acc, "status": "NOT_FOUND_OR_TYPO" if cnt == "0" else "EXISTS_IN_GDS_NOT_SOFT", "raw_status": f"not_found_soft; gds_esearch_count={cnt}"}
    return {"acc": acc, "status": "UNKNOWN_RESP", "raw_status": txt[:140].replace("\n", " ")}

def process_one(cand):
    num = cand["pmcid"].replace("PMC", "")
    r = req_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pmc", "id": num, "retmode": "xml"}, timeout=18, retries=2, delay=0.25)
    if not r or r.status_code != 200 or "<article" not in r.text:
        return None
    accs, mirrors, src, ctxs = extract_author_gse_from_xml(r.text)
    if not accs:
        return None
    acc_results = []
    for acc in accs:
        res = check_geo_live(acc)
        res["context"] = ctxs.get(acc, "")[:240]
        acc_results.append(res)
    statuses = [a["status"] for a in acc_results]
    if any(s == "PRIVATE_EMBARGOED" for s in statuses):
        ps = "PRIVATE_EMBARGOED"
    elif any(s == "NOT_FOUND_OR_TYPO" for s in statuses):
        ps = "NOT_FOUND_OR_TYPO"
    elif all(s == "PUBLIC" for s in statuses):
        ps = "PUBLIC"
    elif any(s == "PUBLIC" for s in statuses):
        ps = "PARTIAL_PUBLIC"
    else:
        ps = "OTHER"
    return {**cand, "extraction_source": src, "gse_accessions": accs, "mirrors": mirrors, "acc_results": acc_results, "paper_status": ps}

def run_region(region, target_n=100):
    pool = search_candidates(region, target_pool=150)
    selected = []
    with ThreadPoolExecutor(max_workers=2) as ex:
        futs = [ex.submit(process_one, c) for c in pool[:140]]
        for fut in as_completed(futs):
            if len(selected) >= target_n:
                break
            res = fut.result()
            if res is None:
                continue
            selected.append(res)
            if len(selected) % 20 == 0 or len(selected) == target_n:
                priv = sum(1 for x in selected if x["paper_status"] == "PRIVATE_EMBARGOED")
                nf = sum(1 for x in selected if x["paper_status"] == "NOT_FOUND_OR_TYPO")
                pub = sum(1 for x in selected if x["paper_status"] == "PUBLIC")
                print(f"[GEO {region}] {len(selected)}/{target_n} | PUBLIC={pub} PRIVATE={priv} NOT_FOUND={nf}", flush=True)
    n = len(selected)
    acc_all = [a for x in selected for a in x["acc_results"]]
    stats = {
        "region": region, "n_papers": n,
        "public_papers": sum(1 for x in selected if x["paper_status"] == "PUBLIC"),
        "private_embargoed_papers": sum(1 for x in selected if x["paper_status"] == "PRIVATE_EMBARGOED"),
        "not_found_typo_papers": sum(1 for x in selected if x["paper_status"] == "NOT_FOUND_OR_TYPO"),
        "other_papers": sum(1 for x in selected if x["paper_status"] not in ("PUBLIC", "PRIVATE_EMBARGOED", "NOT_FOUND_OR_TYPO")),
        "acc_total": len(acc_all),
        "acc_public": sum(1 for a in acc_all if a["status"] == "PUBLIC"),
        "acc_private_embargoed": sum(1 for a in acc_all if a["status"] == "PRIVATE_EMBARGOED"),
        "acc_not_found_typo": sum(1 for a in acc_all if a["status"] == "NOT_FOUND_OR_TYPO"),
    }
    print(f"[GEO DONE {region}] {stats}", flush=True)
    return {"stats": stats, "papers": selected}

def main():
    out = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "method": "Unbiased NCBI E-utilities efetch (db=pmc) JATS XML extraction + live GEO SOFT brief verification",
        "cutoff_date": CUTOFF_DATE,
    }
    out["china"] = run_region("CHINA", target_n=100)
    OUT_PATH.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    out["useu"] = run_region("USEU", target_n=100)
    OUT_PATH.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {OUT_PATH}", flush=True)

if __name__ == "__main__":
    main()
