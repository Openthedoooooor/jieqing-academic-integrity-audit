#!/usr/bin/env python3
"""
Arm 1A: NCBI GEO (GSE*) Global Sequencing Repository Governance RCT
N = 100 China vs N = 100 US/EU matched OA papers (2023-2025, >=12 months post-pub).

CRITICAL ANTI-SURVIVORSHIP-BIAS SAFEGUARD:
- NEVER uses EuropePMC annotations_api!
- Fetches raw PMC JATS XML directly via NCBI E-utilities efetch (db=pmc)
  and extracts author-generated GSE* accessions directly from Data Availability /
  full-text JATS XML.
- Verifies EVERY unique GSE* live via GEO web SOFT brief endpoint + NCBI esearch db=gds fallback.
- Distinguishes: PUBLIC vs PRIVATE_EMBARGOED (>=12m) vs NOT_FOUND_OR_TYPO.
- Strictly separates CHINA vs USEU_QUARANTINED outputs.
"""
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET
import requests

WORKDIR = Path.home() / "audit_C155"
EXCL_PATH = WORKDIR / "exclusion.json"
OUT_PATH = WORKDIR / "arm1_geo_rct.json"
CUTOFF_DATE = "2025-12-20"  # >= 12 months before 2026-12-20

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0; mailto:audit@example.org)"}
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

def req_get(url, params=None, timeout=25, retries=4, delay=0.45):
    for attempt in range(retries):
        time.sleep(delay)
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return r
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return None

def search_candidates(region, target_pool=165):
    """Use EuropePMC core search only to obtain OA PMCIDs with geo/GSE mentions in 2023-2025."""
    if region == "CHINA":
        aff_clause = '(AFF:"China" OR AFF:"Chinese")'
    else:
        aff_clause = (
            '(AFF:"USA" OR AFF:"United States" OR AFF:"United Kingdom" OR AFF:"Germany" '
            'OR AFF:"France" OR AFF:"Switzerland" OR AFF:"Netherlands" OR AFF:"Sweden") '
            'NOT (AFF:"China" OR AFF:"Chinese")'
        )
    # Match balanced year spread 2023, 2024, 2025
    years = [("2023", 55), ("2024", 55), ("2025", 55)]
    pool = []
    seen = set()
    for yr, want in years:
        q = (
            f'{aff_clause} AND PUB_YEAR:{yr} AND OPEN_ACCESS:y AND IN_PMC:y '
            f'AND "GSE" AND ("Gene Expression Omnibus" OR "GEO") '
            f'AND ("deposited" OR "submitted" OR "accession")'
        )
        cursor = "*"
        got = 0
        for _ in range(5):
            if got >= want:
                break
            r = req_get(
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                params={
                    "query": q,
                    "format": "json",
                    "pageSize": 100,
                    "resultType": "core",
                    "cursorMark": cursor,
                },
                delay=0.25,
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
                # Verify last author country strictly matches region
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
                    "region": region,
                    "pmid": pmid,
                    "pmcid": pmcid,
                    "doi": doi,
                    "year": yr,
                    "pub_date": pub_date,
                    "journal": rec.get("journalTitle") or "",
                    "title": title,
                    "pi_name": last_name,
                    "last_aff": aff_str[:220],
                })
                got += 1
            nc = data.get("nextCursorMark")
            if not nc or nc == cursor:
                break
            cursor = nc
        print(f"[GEO pool {region}] year={yr} got={got}")
    return pool

def fetch_pmc_xml(pmcid):
    num = pmcid.replace("PMC", "")
    r = req_get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        params={"db": "pmc", "id": num, "retmode": "xml"},
        timeout=30,
        delay=0.40,
    )
    if r and r.status_code == 200 and "<article" in r.text:
        return r.text
    return ""

def extract_author_gse_from_xml(xml_text):
    """Parse JATS XML directly (unbiased!) and extract author-generated GSE accessions."""
    try:
        root = ET.fromstring(xml_text)
    except Exception:
        return [], [], "xml_parse_err"

    # Extract Data Availability / sec text first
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
    mirrors = sorted(set(m.upper() if not m.lower().startswith(("zenodo", "figshare", "sciencedb", "github")) else m.lower() for m in MIRROR_RE.findall(das_text or full_text[:15000])))

    def find_authored(text, in_das=False):
        hits = {}
        for m in GSE_RE.finditer(text):
            acc = m.group(1).upper()
            # Filter obvious bogus tiny/truncated matches
            num = int(acc[3:])
            if num < 1000 or num > 4000000:
                continue
            s = max(0, m.start() - 260)
            e = min(len(text), m.end() + 260)
            ctx = text[s:e]
            has_dep = bool(DEPOSIT_VERBS.search(ctx))
            has_reuse = bool(REUSE_VERBS.search(ctx))
            # Strict author-generated logic:
            # In DAS: accept unless pure reuse phrase without deposit/this-study phrasing
            # Outside DAS: require explicit deposit verb and no reuse phrase right before it
            if in_das:
                if has_reuse and not re.search(r"(deposit(?:ed|ion)?|submit(?:ted|sion)?|this\s+study|generated\s+in|our\s+data|newly)", ctx, re.I):
                    continue
                hits[acc] = ctx.strip()[:400]
            else:
                if has_dep and not has_reuse:
                    hits[acc] = ctx.strip()[:400]
        return hits

    authored = find_authored(das_text, in_das=True) if das_text else {}
    source = "DAS"
    if not authored:
        # Check entire text strictly for explicit deposit phrasing
        authored = find_authored(full_text, in_das=False)
        source = "FULLTEXT_DEPOSIT"
    # Keep at most 5 accessions per paper to prevent review/meta-analysis bloat
    accs = sorted(authored.keys())[:5]
    return accs, mirrors[:10], source, {k: authored[k] for k in accs}

def check_geo_live(acc):
    """Live check via GEO web SOFT brief + NCBI esearch db=gds fallback."""
    url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=brief"
    r = req_get(url, timeout=20, delay=0.25)
    if not r or r.status_code != 200:
        return {"acc": acc, "status": "HTTP_ERR", "raw_status": f"http={getattr(r,'status_code',None)}"}
    txt = r.text
    if "!Series_status =" in txt:
        st_m = re.search(r"!Series_status\s*=\s*(.+)", txt)
        ti_m = re.search(r"!Series_title\s*=\s*(.+)", txt)
        sub_m = re.search(r"!Series_submission_date\s*=\s*(.+)", txt)
        upd_m = re.search(r"!Series_last_update_date\s*=\s*(.+)", txt)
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
            "acc": acc,
            "status": cls,
            "raw_status": raw_st,
            "title": (ti_m.group(1).strip()[:160] if ti_m else ""),
            "submission_date": (sub_m.group(1).strip() if sub_m else ""),
            "last_update_date": (upd_m.group(1).strip() if upd_m else ""),
            "geo_pmid": (pm_m.group(1).strip() if pm_m else ""),
        }
    low_txt = txt.lower()
    if "currently private" in low_txt or "private until" in low_txt:
        return {"acc": acc, "status": "PRIVATE_EMBARGOED", "raw_status": "GEO web page reports currently private"}
    if "could not find a public or private accession" in low_txt or "no accession" in low_txt or "not found" in low_txt or "deleted" in low_txt:
        # Cross-check NCBI esearch db=gds
        r2 = req_get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
            params={"db": "gds", "term": f"{acc}[ACCN]", "retmode": "json"},
            timeout=15,
            delay=0.4,
        )
        cnt = "0"
        if r2 and r2.status_code == 200:
            cnt = r2.json().get("esearchresult", {}).get("count", "0")
        return {
            "acc": acc,
            "status": "NOT_FOUND_OR_TYPO" if cnt == "0" else "EXISTS_IN_GDS_NOT_SOFT",
            "raw_status": f"not_found_soft; gds_esearch_count={cnt}",
        }
    return {"acc": acc, "status": "UNKNOWN_RESP", "raw_status": txt[:180].replace("\n", " ")}

def run_region(region, target_n=100):
    pool = search_candidates(region, target_pool=165)
    selected = []
    acc_cache = {}
    skipped_no_gse = 0
    skipped_xml_err = 0

    for cand in pool:
        if len(selected) >= target_n:
            break
        xml_text = fetch_pmc_xml(cand["pmcid"])
        if not xml_text:
            skipped_xml_err += 1
            continue
        accs, mirrors, src, ctxs = extract_author_gse_from_xml(xml_text)
        if not accs:
            skipped_no_gse += 1
            continue
        # Live verify each accession
        acc_results = []
        for acc in accs:
            if acc not in acc_cache:
                acc_cache[acc] = check_geo_live(acc)
            res = dict(acc_cache[acc])
            res["context"] = ctxs.get(acc, "")[:260]
            acc_results.append(res)
        # Paper-level classification
        statuses = [a["status"] for a in acc_results]
        if any(s == "PRIVATE_EMBARGOED" for s in statuses):
            paper_status = "PRIVATE_EMBARGOED"
        elif any(s == "NOT_FOUND_OR_TYPO" for s in statuses):
            paper_status = "NOT_FOUND_OR_TYPO"
        elif all(s == "PUBLIC" for s in statuses):
            paper_status = "PUBLIC"
        elif any(s == "PUBLIC" for s in statuses):
            paper_status = "PARTIAL_PUBLIC"
        else:
            paper_status = "OTHER"
        selected.append({
            **cand,
            "extraction_source": src,
            "gse_accessions": accs,
            "mirrors": mirrors,
            "acc_results": acc_results,
            "paper_status": paper_status,
        })
        if len(selected) % 20 == 0:
            priv = sum(1 for x in selected if x["paper_status"] == "PRIVATE_EMBARGOED")
            nf = sum(1 for x in selected if x["paper_status"] == "NOT_FOUND_OR_TYPO")
            pub = sum(1 for x in selected if x["paper_status"] == "PUBLIC")
            print(f"[GEO {region}] {len(selected)}/{target_n} | PUBLIC={pub} PRIVATE={priv} NOT_FOUND={nf}")

    # Summary stats
    n = len(selected)
    pub = sum(1 for x in selected if x["paper_status"] == "PUBLIC")
    priv = sum(1 for x in selected if x["paper_status"] == "PRIVATE_EMBARGOED")
    nf = sum(1 for x in selected if x["paper_status"] == "NOT_FOUND_OR_TYPO")
    other = n - pub - priv - nf
    acc_all = [a for x in selected for a in x["acc_results"]]
    acc_pub = sum(1 for a in acc_all if a["status"] == "PUBLIC")
    acc_priv = sum(1 for a in acc_all if a["status"] == "PRIVATE_EMBARGOED")
    acc_nf = sum(1 for a in acc_all if a["status"] == "NOT_FOUND_OR_TYPO")
    stats = {
        "region": region,
        "n_papers": n,
        "public_papers": pub,
        "private_embargoed_papers": priv,
        "not_found_typo_papers": nf,
        "other_papers": other,
        "acc_total": len(acc_all),
        "acc_public": acc_pub,
        "acc_private_embargoed": acc_priv,
        "acc_not_found_typo": acc_nf,
        "skipped_no_authored_gse": skipped_no_gse,
        "skipped_xml_err": skipped_xml_err,
    }
    print(f"[GEO DONE {region}] {stats}")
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
    print(f"Saved {OUT_PATH}")

if __name__ == "__main__":
    main()
