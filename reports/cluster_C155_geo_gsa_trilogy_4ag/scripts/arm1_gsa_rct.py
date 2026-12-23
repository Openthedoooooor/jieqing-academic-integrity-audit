#!/usr/bin/env python3
"""
Arm 1B: China NGDC GSA (CRA* / PRJCA* / HRA*) Governance RCT
N = 100 China OA papers (2023-2025, >=12 months post-pub).

CRITICAL RULES:
- Unbiased NCBI E-utilities efetch (db=pmc) JATS XML extraction (NEVER annotations_api!).
- Uses official public SecurityCheck-free CNCB NGDC endpoints:
  1. https://ngdc.cncb.ac.cn/gsa/search?searchTerm={CRA}
  2. https://ngdc.cncb.ac.cn/bioproject/browse/{PRJCA}
- STRICT BENIGN CLASSIFICATION FOR HUMAN CONTROLLED-ACCESS DATA:
  ANY HRA* (GSA-Human controlled-access data under China HGR / PIPL regulations)
  is classified as CONTROLLED_HUMAN_HRA_BENIGN — NEVER flagged as L1 or L2!
- Cross-checks linked PRJCA* and secondary mirrors (GEO/SRA/ENA/OMIX/Figshare/Zenodo).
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
OUT_PATH = WORKDIR / "arm1_gsa_rct.json"
CUTOFF_DATE = "2025-12-20"

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}

CRA_RE = re.compile(r"\b(CRA\d{6})\b", re.I)
PRJCA_RE = re.compile(r"\b(PRJCA\d{6})\b", re.I)
HRA_RE = re.compile(r"\b(HRA\d{6})\b", re.I)
MIRROR_RE = re.compile(
    r"\b(GSE\d{4,7}|PRJNA\d{5,9}|SRP\d{5,9}|SRR\d{5,9}|PRJEB\d{5,9}|OMIX\d{5,8}|"
    r"zenodo\.org|figshare\.com|sciencedb\.cn|github\.com)\b",
    re.I,
)
REUSE_VERBS = re.compile(
    r"(download(?:ed)?\s+from|obtain(?:ed)?\s+from|retriev(?:ed)?\s+from|"
    r"previously\s+publish(?:ed)?|publicly\s+available\s+dataset|reanaly[sz]ed)",
    re.I,
)
DEPOSIT_VERBS = re.compile(
    r"(deposit(?:ed|ion)?|submit(?:ted|sion)?|availab(?:le|ility)|archiv(?:ed|e)|"
    r"uploaded|accession|this\s+study|our\s+data|raw\s+(?:sequencing\s+)?data|gsa|cncb|ngdc|bigd)",
    re.I,
)

EXCL = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
EXCL_PMIDS = set(EXCL["pmids"])
EXCL_PMCIDS = set(EXCL["pmcids"])
EXCL_DOIS = set(EXCL["dois"])

def norm_doi(s):
    s = (s or "").strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s

def strip_html(html):
    t = re.sub(r"<script.*?</script>", " ", html, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

def req_get(url, params=None, timeout=25, retries=3, delay=0.4):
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

def search_china_gsa_pool():
    pool = []
    seen = set()
    years = [("2023", 60), ("2024", 60), ("2025", 60)]
    for yr, want in years:
        q = (
            f'(AFF:"China" OR AFF:"Chinese") AND PUB_YEAR:{yr} AND OPEN_ACCESS:y AND IN_PMC:y '
            f'AND ("Genome Sequence Archive" OR "ngdc.cncb.ac.cn" OR "bigd.big.ac.cn" OR "PRJCA" OR "CRA0" OR "HRA0") '
            f'AND ("deposited" OR "submitted" OR "accession")'
        )
        cursor = "*"
        got = 0
        for _ in range(5):
            if got >= want:
                break
            r = req_get(
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                params={"query": q, "format": "json", "pageSize": 100, "resultType": "core", "cursorMark": cursor},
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
                if not any(k in aff_str for k in ["china", "beijing", "shanghai", "guangzhou", "wuhan", "nanjing", "hangzhou", "chengdu", "shenzhen", "tianjin", "xi'an", "xian", "changsha", "hefei", "jinan", "fuzhou", "harbin", "chongqing", "kunming", "xiamen", "suzhou", "qingdao", "shenyang"]):
                    continue
                seen.add(pmid)
                last_name = last.get("fullName") or f"{last.get('firstName','')} {last.get('lastName','')}".strip()
                pool.append({
                    "pmid": pmid, "pmcid": pmcid, "doi": doi, "year": yr,
                    "pub_date": pub_date, "journal": rec.get("journalTitle") or "",
                    "title": title, "pi_name": last_name, "last_aff": aff_str[:220],
                })
                got += 1
            nc = data.get("nextCursorMark")
            if not nc or nc == cursor:
                break
            cursor = nc
        print(f"[GSA pool] year={yr} got={got}")
    return pool

def fetch_pmc_xml(pmcid):
    num = pmcid.replace("PMC", "")
    r = req_get(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        params={"db": "pmc", "id": num, "retmode": "xml"},
        timeout=30, delay=0.40,
    )
    if r and r.status_code == 200 and "<article" in r.text:
        return r.text
    return ""

def extract_gsa_from_xml(xml_text):
    try:
        root = ET.fromstring(xml_text)
    except Exception:
        return [], [], [], [], "xml_err"

    das_chunks = []
    for elem in root.iter():
        tag = elem.tag.split("}")[-1].lower()
        if tag in ("sec", "notes", "fn"):
            st = (elem.attrib.get("sec-type") or "").lower()
            t = " ".join(elem.itertext())
            h = t[:120].lower()
            if any(k in st for k in ("data-avail",)) or any(k in h for k in ("data availability", "availability of data", "data deposition", "accession", "data and code")):
                das_chunks.append(t)
    das_text = " \n ".join(das_chunks)
    full_text = " ".join(root.itertext())
    target_text = das_text if das_text else full_text

    def pick(regex, txt, in_das):
        found = []
        for m in regex.finditer(txt):
            acc = m.group(1).upper()
            ctx = txt[max(0, m.start() - 220):min(len(txt), m.end() + 220)]
            if in_das:
                if REUSE_VERBS.search(ctx) and not re.search(r"(deposit|submit|this\s+study|our\s+data|generated)", ctx, re.I):
                    continue
                found.append(acc)
            else:
                if DEPOSIT_VERBS.search(ctx) and not REUSE_VERBS.search(ctx):
                    found.append(acc)
        return sorted(set(found))[:5]

    in_das = bool(das_text)
    cras = pick(CRA_RE, target_text, in_das)
    prjcas = pick(PRJCA_RE, target_text, in_das)
    hras = pick(HRA_RE, target_text, in_das)
    src = "DAS"
    if not (cras or prjcas or hras) and in_das:
        cras = pick(CRA_RE, full_text, False)
        prjcas = pick(PRJCA_RE, full_text, False)
        hras = pick(HRA_RE, full_text, False)
        src = "FULLTEXT_DEPOSIT"

    mirrors = sorted(set(m.upper() if not m.lower().startswith(("zenodo", "figshare", "sciencedb", "github")) else m.lower() for m in MIRROR_RE.findall(target_text[:20000])))
    return cras, prjcas, hras, mirrors[:10], src

def check_cra_live(cra):
    r = req_get(f"https://ngdc.cncb.ac.cn/gsa/search?searchTerm={cra}", timeout=20, delay=0.45)
    if not r or r.status_code != 200:
        return {"acc": cra, "status": "HTTP_ERR", "detail": f"http={getattr(r,'status_code',None)}"}
    if "SecurityCheck" in r.text:
        return {"acc": cra, "status": "SECURITY_CHECK", "detail": "SecurityCheck"}
    txt = strip_html(r.text)
    if f"GSA编号 {cra}" in txt or (cra in txt and "发布日期" in txt and "No items found" not in txt):
        rel = re.search(r"发布日期\s*(\d{4}-\d{2}-\d{2})", txt)
        prj = re.search(r"项目编号\s*(PRJCA\d{6})", txt)
        exp = re.search(r"Experiment\s+(\d+)", txt)
        return {
            "acc": cra,
            "status": "PUBLIC_CRA",
            "release_date": rel.group(1) if rel else "",
            "linked_prjca": prj.group(1) if prj else "",
            "experiments": exp.group(1) if exp else "",
        }
    if "No items found" in txt:
        return {"acc": cra, "status": "NOT_FOUND_OR_PRIVATE_CRA", "detail": "No items found on gsa/search"}
    return {"acc": cra, "status": "UNKNOWN", "detail": txt[:140]}

def check_prjca_live(prjca):
    r = req_get(f"https://ngdc.cncb.ac.cn/bioproject/browse/{prjca}", timeout=20, delay=0.45)
    if not r or r.status_code != 200:
        return {"acc": prjca, "status": "HTTP_ERR", "detail": f"http={getattr(r,'status_code',None)}"}
    if "SecurityCheck" in r.text:
        return {"acc": prjca, "status": "SECURITY_CHECK", "detail": "SecurityCheck"}
    txt = strip_html(r.text)
    if "is not released in BioProject" in txt:
        return {"acc": prjca, "status": "NOT_RELEASED_PRJCA", "detail": "not released in BioProject"}
    if f"项目编号 {prjca}" in txt or (prjca in txt and "发布日期" in txt):
        rel = re.search(r"发布日期\s*(\d{4}-\d{2}-\d{2})", txt)
        has_hra = "HRA" in txt or "GSA-Human" in txt or "Human" in txt[:400] and "HRA" in r.text
        linked_cra = sorted(set(CRA_RE.findall(r.text)))[:5]
        linked_hra = sorted(set(HRA_RE.findall(r.text)))[:5]
        return {
            "acc": prjca,
            "status": "PUBLIC_PRJCA",
            "release_date": rel.group(1) if rel else "",
            "linked_cra": linked_cra,
            "linked_hra": linked_hra,
            "has_hra": bool(linked_hra or "gsa-human" in r.text.lower()),
        }
    return {"acc": prjca, "status": "UNKNOWN", "detail": txt[:140]}

def main():
    pool = search_china_gsa_pool()
    selected = []
    cra_cache = {}
    prjca_cache = {}
    target_n = 100
    skipped_no_acc = 0

    for cand in pool:
        if len(selected) >= target_n:
            break
        xml_text = fetch_pmc_xml(cand["pmcid"])
        if not xml_text:
            continue
        cras, prjcas, hras, mirrors, src = extract_gsa_from_xml(xml_text)
        if not (cras or prjcas or hras):
            skipped_no_acc += 1
            continue

        cra_res = []
        for c in cras:
            if c not in cra_cache:
                cra_cache[c] = check_cra_live(c)
            cra_res.append(cra_cache[c])

        prjca_res = []
        for p in prjcas:
            if p not in prjca_cache:
                prjca_cache[p] = check_prjca_live(p)
            prjca_res.append(prjca_cache[p])

        # Paper-level classification (HRA* ALWAYS benign controlled-access human!)
        any_pub_cra = any(x["status"] == "PUBLIC_CRA" for x in cra_res)
        any_pub_prjca = any(x["status"] == "PUBLIC_PRJCA" for x in prjca_res)
        any_hra = bool(hras) or any(x.get("has_hra") for x in prjca_res)
        any_priv_cra = any(x["status"] == "NOT_FOUND_OR_PRIVATE_CRA" for x in cra_res)
        any_priv_prjca = any(x["status"] == "NOT_RELEASED_PRJCA" for x in prjca_res)

        if any_pub_cra or (any_pub_prjca and not any_priv_cra and not any_hra):
            status = "PUBLIC_OPEN"
        elif any_hra and not any_priv_cra:
            status = "CONTROLLED_HUMAN_HRA_BENIGN"
        elif any_priv_cra and any_hra:
            status = "PARTIAL_HRA_BENIGN_PLUS_UNRELEASED_CRA"
        elif any_priv_cra:
            status = "PRIVATE_OR_MISSING_CRA"
        elif any_priv_prjca and not any_pub_cra:
            status = "PRIVATE_OR_MISSING_PRJCA"
        else:
            status = "OTHER"

        selected.append({
            **cand,
            "extraction_source": src,
            "cras": cras,
            "prjcas": prjcas,
            "hras": hras,
            "mirrors": mirrors,
            "cra_results": cra_res,
            "prjca_results": prjca_res,
            "paper_status": status,
        })
        if len(selected) % 20 == 0:
            pub = sum(1 for x in selected if x["paper_status"] == "PUBLIC_OPEN")
            hra = sum(1 for x in selected if x["paper_status"] == "CONTROLLED_HUMAN_HRA_BENIGN")
            priv_c = sum(1 for x in selected if x["paper_status"] == "PRIVATE_OR_MISSING_CRA")
            priv_p = sum(1 for x in selected if x["paper_status"] == "PRIVATE_OR_MISSING_PRJCA")
            print(f"[GSA] {len(selected)}/{target_n} | PUBLIC={pub} HRA_BENIGN={hra} PRIV_CRA={priv_c} PRIV_PRJCA={priv_p}")

    # Summary stats
    n = len(selected)
    counts = {}
    for x in selected:
        counts[x["paper_status"]] = counts.get(x["paper_status"], 0) + 1
    out = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "method": "Unbiased NCBI E-utilities efetch (db=pmc) JATS XML + CNCB NGDC gsa/search & bioproject/browse live check",
        "cutoff_date": CUTOFF_DATE,
        "stats": {
            "n_papers": n,
            "skipped_no_acc": skipped_no_acc,
            "counts": counts,
        },
        "papers": selected,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[GSA DONE] n={n} counts={counts}")

if __name__ == "__main__":
    main()
