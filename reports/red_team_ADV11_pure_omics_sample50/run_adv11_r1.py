#!/usr/bin/env python3
"""ADV-11 Red-Team Live Audit of Stratified Sample (N=50) Pure Omics L1 Papers.
Runs on R1 (Lu-1) only. Saves adv11_raw_results.json and prints summary.
"""
import concurrent.futures
import datetime
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

WORKDIR = os.path.dirname(os.path.abspath(__file__))
INPUT_JSON = os.path.join(WORKDIR, "sample50_input.json")
OUTPUT_JSON = os.path.join(WORKDIR, "adv11_raw_results.json")

HEADERS = {
    "User-Agent": "ADV11-Forensic-RedTeam/1.0 (mailto:research-audit@example.org)",
    "Accept": "application/json, text/xml, */*",
}

ACC_RE = re.compile(
    r"\b(MTBLS\d+|PXD\d+|IPX\d+|GSE\d+|PRJNA\d+|PRJEB\d+|PRJDB\d+|PRJCA\d+|[SED]RP\d+|[SED]RR\d+|CRA\d+|HRA\d+|OMIX\d+|ST\d{6}|MSV\d+)\b",
    re.I,
)

TODAY = datetime.date(2026, 12, 21)

SSL_CTX = ssl.create_default_context()


def http_get(url, timeout=25, retries=2):
    last_err = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                body = resp.read()
                return resp.status, body.decode("utf-8", errors="replace"), dict(resp.headers)
        except urllib.error.HTTPError as e:
            body = ""
            try:
                body = e.read().decode("utf-8", errors="replace")[:2000]
            except Exception:
                pass
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            return e.code, body, dict(e.headers) if e.headers else {}
        except Exception as e:
            last_err = str(e)
            if attempt < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            return -1, last_err, {}
    return -1, str(last_err), {}


def fetch_metabolights_public_set():
    """Fetch official list of ALL public MetaboLights studies."""
    status, body, _ = http_get("https://www.ebi.ac.uk/metabolights/ws/studies/public", timeout=45, retries=2)
    if status == 200:
        try:
            data = json.loads(body)
            content = data.get("content", data) if isinstance(data, dict) else data
            pub_set = set()
            if isinstance(content, list):
                for item in content:
                    if isinstance(item, str):
                        pub_set.add(item.upper())
                    elif isinstance(item, dict) and "studyIdentifier" in item:
                        pub_set.add(item["studyIdentifier"].upper())
            return status, pub_set
        except Exception as e:
            return status, set()
    return status, set()


def check_crossref(doi):
    if not doi:
        return {"status": "no_doi"}
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    code, body, _ = http_get(url, timeout=20)
    if code != 200:
        return {"http": code, "error": body[:300]}
    try:
        msg = json.loads(body)["message"]
        title = (msg.get("title") or [""])[0]
        updated_by = msg.get("updated-by") or []
        update_to = msg.get("update-to") or []
        rel = msg.get("relation") or {}
        pub_parts = None
        for k in ("published-online", "published-print", "published", "issued", "created"):
            if k in msg and msg[k].get("date-parts"):
                pub_parts = msg[k]["date-parts"][0]
                break
        pub_date = ""
        if pub_parts:
            y = pub_parts[0]
            m = pub_parts[1] if len(pub_parts) >= 2 else 1
            d = pub_parts[2] if len(pub_parts) >= 3 else 1
            pub_date = f"{y:04d}-{m:02d}-{d:02d}"
        notices = []
        for u in updated_by:
            notices.append({
                "type": u.get("type", ""),
                "label": u.get("label", ""),
                "doi": u.get("DOI", ""),
            })
        return {
            "http": 200,
            "title": title,
            "pub_date": pub_date,
            "updated_by": notices,
            "update_to": update_to[:3],
            "has_retraction_rel": "is-retracted-by" in rel or any("retract" in str(n).lower() for n in notices),
            "has_correction_rel": any(x in str(notices).lower() for x in ("correct", "errat", "corrigend")),
        }
    except Exception as e:
        return {"http": code, "parse_error": str(e)}


def check_pubmed(pmid, doi=""):
    res = {"pmid": pmid}
    if not pmid and doi:
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(doi)}[doi]&retmode=json"
        code, body, _ = http_get(url, timeout=20)
        if code == 200:
            try:
                ids = json.loads(body).get("esearchresult", {}).get("idlist", [])
                if ids:
                    pmid = ids[0]
                    res["pmid"] = pmid
            except Exception:
                pass
    if not pmid:
        return {"status": "no_pmid"}
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json"
    code, body, _ = http_get(url, timeout=20)
    if code != 200:
        return {"pmid": pmid, "http": code}
    try:
        item = json.loads(body).get("result", {}).get(str(pmid), {})
        pubtypes = item.get("pubtype") or []
        articleids = {a.get("idtype"): a.get("value") for a in (item.get("articleids") or [])}
        res.update({
            "http": 200,
            "title": item.get("title", ""),
            "pubdate": item.get("pubdate", ""),
            "epubdate": item.get("epubdate", ""),
            "pubtypes": pubtypes,
            "pmcid": articleids.get("pmc", ""),
            "doi": articleids.get("doi", ""),
            "is_retracted": any("retract" in p.lower() for p in pubtypes),
            "has_erratum": any("errat" in p.lower() or "expression of concern" in p.lower() for p in pubtypes),
        })
        return res
    except Exception as e:
        return {"pmid": pmid, "parse_error": str(e)}


def check_europepmc(doi, pmcid=""):
    info = {"pmcid": pmcid}
    if not pmcid and doi:
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:{urllib.parse.quote(doi, safe='')}&format=json&resultType=core"
        code, body, _ = http_get(url, timeout=20)
        if code == 200:
            try:
                hits = json.loads(body).get("resultList", {}).get("result", [])
                if hits:
                    h = hits[0]
                    info["pmcid"] = h.get("pmcid", "")
                    info["isOpenAccess"] = h.get("isOpenAccess", "")
                    info["firstPublicationDate"] = h.get("firstPublicationDate", "")
                    info["title"] = h.get("title", "")
            except Exception:
                pass
    return info


def text_of(elem):
    if elem is None:
        return ""
    return re.sub(r"\s+", " ", "".join(elem.itertext())).strip()


def parse_pmc_xml(pmcid, claimed_accs):
    if not pmcid:
        return {"available": False, "reason": "no_pmcid"}
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    code, xml_text, _ = http_get(url, timeout=30)
    if code != 200 or not xml_text.strip().startswith("<"):
        return {"available": False, "http": code, "reason": "xml_unavailable"}
    try:
        root = ET.fromstring(xml_text)
    except Exception as e:
        return {"available": False, "reason": f"xml_parse_error: {e}"}

    das_texts = []
    methods_texts = []
    ref_texts = []
    body_other_texts = []

    # notes[@notes-type='data-availability']
    for note in root.findall(".//notes"):
        ntype = (note.attrib.get("notes-type") or "").lower()
        t = text_of(note)
        if "data" in ntype or "availab" in ntype or re.search(r"data availability|accession|deposited", t, re.I):
            if len(t) > 10:
                das_texts.append(t)

    # sections
    for sec in root.findall(".//sec"):
        stitle = text_of(sec.find("title"))
        stype = (sec.attrib.get("sec-type") or "").lower()
        full_t = text_of(sec)
        if "data-availability" in stype or re.search(r"data\s+availab|data\s+deposit|accession|availability\s+of\s+data", stitle, re.I):
            das_texts.append(full_t)
        elif "method" in stype or re.search(r"method|experimental|material", stitle, re.I):
            # avoid massive nested duplicates
            if len(full_t) < 60000:
                methods_texts.append(full_t)

    # back / ref-list
    for ref in root.findall(".//ref-list"):
        ref_texts.append(text_of(ref))

    # also check full body text for fallback
    full_body = text_of(root.find(".//body"))
    full_back = text_of(root.find(".//back"))
    full_text_all = full_body + "\n" + full_back

    das_blob = " || ".join(dict.fromkeys(das_texts))
    methods_blob = " || ".join(dict.fromkeys(methods_texts))
    ref_blob = " || ".join(dict.fromkeys(ref_texts))

    # Discover all accessions in DAS and Methods
    das_accs = list(dict.fromkeys(m.upper() for m in ACC_RE.findall(das_blob)))
    methods_accs = list(dict.fromkeys(m.upper() for m in ACC_RE.findall(methods_blob)))
    all_accs = list(dict.fromkeys(m.upper() for m in ACC_RE.findall(full_text_all)))

    # Locate each claimed accession
    acc_locations = {}
    for acc in claimed_accs:
        au = acc.upper()
        pat = re.compile(r"\b" + re.escape(au) + r"\b", re.I)
        in_das = bool(pat.search(das_blob))
        in_methods = bool(pat.search(methods_blob))
        in_ref = bool(pat.search(ref_blob))
        in_body = bool(pat.search(full_body))
        # snippet
        snippet = ""
        search_target = das_blob if in_das else (methods_blob if in_methods else (full_body if in_body else full_back))
        m = pat.search(search_target)
        if m:
            s = max(0, m.start() - 180)
            e = min(len(search_target), m.end() + 180)
            snippet = search_target[s:e]
        acc_locations[au] = {
            "in_das": in_das,
            "in_methods": in_methods,
            "in_body": in_body,
            "in_ref": in_ref,
            "snippet": snippet,
        }

    # Check explicit embargo / controlled access cues in DAS
    das_lower = das_blob.lower()
    mentions_controlled = bool(re.search(r"controlled[- ]access|data access committee|\bdac\b|gsa-human|hra\d+|ethical approval|privacy|restricted access|upon reasonable request|dbgap|ega", das_lower))
    mentions_embargo = bool(re.search(r"embargo|upon publication|after publication|until publication|under review|in preparation|curat", das_lower))

    return {
        "available": True,
        "xml_len": len(xml_text),
        "das_text": das_blob[:4000],
        "das_accs": das_accs[:30],
        "methods_accs": methods_accs[:30],
        "all_accs_sample": all_accs[:40],
        "acc_locations": acc_locations,
        "mentions_controlled_in_das": mentions_controlled,
        "mentions_embargo_in_das": mentions_embargo,
    }


def probe_metabolights(acc, pub_set):
    au = acc.upper()
    in_public_list = au in pub_set
    ws_url = f"https://www.ebi.ac.uk/metabolights/ws/studies/{au}"
    ws_code, ws_body, _ = http_get(ws_url, timeout=20)
    meta_url = f"https://www.ebi.ac.uk/metabolights/ws/studies/{au}/meta-info"
    meta_code, meta_body, _ = http_get(meta_url, timeout=20)

    status = "unknown"
    detail = ""
    if in_public_list or ws_code == 200:
        status = "public"
        detail = f"in_public_list={in_public_list}, ws_code={ws_code}"
    elif ws_code in (401, 403) or meta_code in (401, 403):
        status = "private_or_curation_401"
        detail = f"ws_code={ws_code}, meta_code={meta_code}, msg={ws_body[:160]}"
    elif ws_code == 404:
        # Also check web page just in case
        web_code, web_body, _ = http_get(f"https://www.ebi.ac.uk/metabolights/{au}", timeout=20)
        if web_code == 200 and "public" in web_body.lower() and "not found" not in web_body.lower():
            status = "check_web_200"
        elif web_code == 404:
            status = "not_found_404"
        else:
            status = f"ws_404_web_{web_code}"
        detail = f"ws_code={ws_code}, meta_code={meta_code}, web_code={web_code}"
    else:
        status = f"http_{ws_code}"
        detail = f"ws_code={ws_code}, meta_code={meta_code}, msg={ws_body[:160]}"

    return {
        "accession": au,
        "repo": "MTBLS",
        "in_public_list": in_public_list,
        "ws_code": ws_code,
        "meta_code": meta_code,
        "status": status,
        "detail": detail,
    }


def probe_proteomics(acc):
    au = acc.upper()
    out = {"accession": au, "repo": "PXD/IPX"}
    # 1. PRIDE v2
    pride_code, pride_body, _ = http_get(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{au}", timeout=20)
    out["pride_code"] = pride_code
    pride_title = ""
    if pride_code == 200:
        try:
            d = json.loads(pride_body)
            pride_title = d.get("title", "")
            out["pride_pub_date"] = d.get("publicationDate", "")
        except Exception:
            pass
    out["pride_title"] = pride_title[:160]

    # 2. ProteomeCentral
    pc_code, pc_body, _ = http_get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={au}&outputMode=JSON", timeout=20)
    out["proteomecentral_code"] = pc_code
    pc_pub = False
    if pc_code == 200 and au in pc_body.upper():
        if "not yet released" in pc_body.lower() or "private" in pc_body.lower() or "no dataset" in pc_body.lower():
            pc_pub = False
            out["pc_note"] = pc_body[:200]
        else:
            pc_pub = True
    out["pc_public"] = pc_pub

    # 3. iProX ProXI (Iron Law #1 mirror check!)
    iprox_code, iprox_body, _ = http_get(f"https://www.iprox.cn/proxi/datasets/{au}", timeout=20)
    out["iprox_code"] = iprox_code
    iprox_pub = False
    if iprox_code == 200 and au in iprox_body.upper() and "error" not in iprox_body[:80].lower():
        iprox_pub = True
        out["iprox_note"] = iprox_body[:200]
    out["iprox_public"] = iprox_pub

    if pride_code == 200 or pc_pub or iprox_pub:
        out["status"] = "public"
    elif pride_code in (401, 403) or (pc_code == 200 and "private" in pc_body.lower()):
        out["status"] = "private_or_embargoed"
    elif pride_code == 404 and not pc_pub and not iprox_pub:
        out["status"] = "not_found_404"
    else:
        out["status"] = f"unreleased_pride{pride_code}_pc{pc_code}_iprox{iprox_code}"
    return out


def probe_ncbi(acc):
    au = acc.upper()
    out = {"accession": au, "repo": "GSE/PRJNA"}
    if au.startswith("GSE"):
        db = "gds"
        term = f"{au}[ACCN]"
    elif au.startswith(("PRJNA", "PRJEB", "PRJDB")):
        db = "bioproject"
        term = f"{au}[PRJA]"
    elif au.startswith(("SRP", "ERP", "DRP", "SRR", "ERR", "DRR")):
        db = "sra"
        term = f"{au}[ACCN]"
    else:
        db = "bioproject"
        term = au

    es_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db={db}&term={urllib.parse.quote(term)}&retmode=json"
    code, body, _ = http_get(es_url, timeout=20)
    out["esearch_code"] = code
    ids = []
    if code == 200:
        try:
            ids = json.loads(body).get("esearchresult", {}).get("idlist", [])
        except Exception:
            pass
    out["count"] = len(ids)
    out["idlist"] = ids[:5]
    if ids:
        sum_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db={db}&id={ids[0]}&retmode=json"
        scode, sbody, _ = http_get(sum_url, timeout=20)
        if scode == 200:
            try:
                it = json.loads(sbody).get("result", {}).get(str(ids[0]), {})
                out["title"] = (it.get("title") or it.get("project_title") or "")[:160]
                out["release_date"] = it.get("pdat") or it.get("registration_date") or it.get("createdate") or ""
            except Exception:
                pass
        out["status"] = "public"
    else:
        # Also try SRA cross-check for BioProject
        if db == "bioproject":
            sra_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term={urllib.parse.quote(au)}[BIOPROJECT]&retmode=json"
            c2, b2, _ = http_get(sra_url, timeout=20)
            if c2 == 200:
                try:
                    ids2 = json.loads(b2).get("esearchresult", {}).get("idlist", [])
                    out["sra_fallback_count"] = len(ids2)
                    if ids2:
                        out["status"] = "public"
                        return out
                except Exception:
                    pass
        out["status"] = "not_found_404" if code == 200 else f"http_{code}"
    return out


def probe_cncb(acc):
    au = acc.upper()
    out = {"accession": au, "repo": "GSA/OMIX"}
    if au.startswith("HRA"):
        url = f"https://ngdc.cncb.ac.cn/gsa-human/browse/{au}"
        out["controlled_type"] = True
    elif au.startswith("OMIX"):
        url = f"https://ngdc.cncb.ac.cn/omix/release/{au}"
    elif au.startswith("PRJCA"):
        url = f"https://ngdc.cncb.ac.cn/bioproject/browse/{au}"
    else:
        url = f"https://ngdc.cncb.ac.cn/gsa/browse/{au}"
    code, body, _ = http_get(url, timeout=20)
    out["http"] = code
    bl = body.lower()
    if code == 200 and au.lower() in bl and "not exist" not in bl and "not found" not in bl and "no record" not in bl:
        if au.startswith("HRA"):
            out["status"] = "controlled_access_hra"
        elif "private" in bl or "not released" in bl or "unreleased" in bl:
            out["status"] = "private_or_embargoed"
        else:
            out["status"] = "public"
    elif code == 404 or "not exist" in bl or "not found" in bl:
        out["status"] = "not_found_404"
    else:
        out["status"] = f"http_{code}"
    return out


def probe_accession(acc, pub_set):
    au = acc.upper()
    if au.startswith("MTBLS"):
        return probe_metabolights(au, pub_set)
    elif au.startswith(("PXD", "IPX", "MSV")):
        return probe_proteomics(au)
    elif au.startswith(("HRA", "CRA", "PRJCA", "OMIX")):
        return probe_cncb(au)
    elif au.startswith(("GSE", "PRJNA", "PRJEB", "PRJDB", "SRP", "ERP", "DRP", "SRR", "ERR", "DRR")):
        return probe_ncbi(au)
    else:
        return {"accession": au, "repo": "OTHER", "status": "skipped_other"}


def audit_one(paper, pub_set):
    doi = paper.get("doi", "")
    pmid = paper.get("pmid", "")
    pmcid = paper.get("pmcid", "")
    claimed = list(paper.get("claimed_accessions", []))

    cr = check_crossref(doi)
    pm = check_pubmed(pmid, doi)
    if not pmcid and pm.get("pmcid"):
        pmcid = pm["pmcid"]
    epmc = check_europepmc(doi, pmcid)
    if not pmcid and epmc.get("pmcid"):
        pmcid = epmc["pmcid"]

    xml_info = parse_pmc_xml(pmcid, claimed)

    # For papers without pre-populated accession IDs (e.g. C82/C64), use DAS-discovered accessions matching repo_group!
    discovered = []
    target_grp = paper.get("repo_group", "")
    if not claimed and xml_info.get("available"):
        cand = xml_info.get("das_accs", []) + xml_info.get("methods_accs", [])
        cand = list(dict.fromkeys(cand))
        for a in cand:
            if target_grp == "MTBLS" and a.startswith("MTBLS"):
                discovered.append(a)
            elif target_grp == "PXD/IPX" and a.startswith(("PXD", "IPX", "MSV")):
                discovered.append(a)
            elif target_grp == "GSE/PRJNA" and a.startswith(("GSE", "PRJNA", "PRJEB", "PRJDB", "SRP", "ERP", "DRP", "SRR", "ERR", "DRR")):
                discovered.append(a)
        if not discovered:
            discovered = cand[:5]
        # Update acc_locations for discovered accessions
        if discovered:
            xml_info2 = parse_pmc_xml(pmcid, discovered)
            xml_info["acc_locations"] = xml_info2.get("acc_locations", {})

    to_probe = list(dict.fromkeys(claimed + discovered))[:8]
    probes = []
    for a in to_probe:
        probes.append(probe_accession(a, pub_set))
        time.sleep(0.15)

    # Compute months since pub
    pub_date_str = cr.get("pub_date") or epmc.get("firstPublicationDate") or ""
    months_since = None
    if pub_date_str and re.match(r"^\d{4}-\d{2}-\d{2}$", pub_date_str):
        try:
            pd = datetime.date.fromisoformat(pub_date_str)
            months_since = round((TODAY - pd).days / 30.4375, 2)
        except Exception:
            pass

    return {
        "paper_uid": paper["paper_uid"],
        "doi": doi,
        "pmid": pm.get("pmid", pmid),
        "pmcid": pmcid,
        "pub_year": paper.get("pub_year", ""),
        "pub_date_live": pub_date_str,
        "months_since_pub": months_since,
        "journal": paper.get("journal", ""),
        "repo_group": target_grp,
        "source_streams": paper.get("source_streams", ""),
        "claimed_accessions": claimed,
        "discovered_accessions": discovered,
        "crossref": cr,
        "pubmed": pm,
        "europepmc": epmc,
        "pmc_xml": xml_info,
        "repo_probes": probes,
    }


def main():
    with open(INPUT_JSON, "r", encoding="utf-8") as f:
        inp = json.load(f)
    papers = inp["papers"]
    print(f"[ADV-11] Loaded {len(papers)} stratified papers (seed={inp['seed']})", flush=True)

    print("[ADV-11] Fetching official MetaboLights public study index...", flush=True)
    ml_code, pub_set = fetch_metabolights_public_set()
    print(f"[ADV-11] MetaboLights public index HTTP={ml_code}, count={len(pub_set)}", flush=True)

    results = []
    # Moderate concurrency (5 workers) so we don't trigger NCBI/EBI rate limits
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        futs = {ex.submit(audit_one, p, pub_set): i for i, p in enumerate(papers)}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            idx = futs[fut]
            try:
                res = fut.result()
            except Exception as e:
                res = {"paper_uid": papers[idx]["paper_uid"], "doi": papers[idx]["doi"], "error": str(e)}
            results.append((idx, res))
            done += 1
            if done % 10 == 0 or done == len(papers):
                print(f"[ADV-11] Progress: {done}/{len(papers)}", flush=True)

    results.sort(key=lambda x: x[0])
    out = {
        "run_date": str(TODAY),
        "seed": inp["seed"],
        "population_counts": inp["population_counts"],
        "sample_counts": inp["sample_counts"],
        "metabolights_public_index_http": ml_code,
        "metabolights_public_index_count": len(pub_set),
        "results": [r for _, r in results],
    }
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"[ADV-11] DONE. Saved {OUTPUT_JSON} ({os.path.getsize(OUTPUT_JSON):,} bytes)", flush=True)


if __name__ == "__main__":
    main()
