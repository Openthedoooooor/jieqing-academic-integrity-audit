#!/usr/bin/env python3
"""ADV-16 Step 1: API Bibliographic Lock (Crossref + PubMed) + Live Status + Raw Artifact Discovery/Download on R1."""
import json, os, re, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)
MANIFEST = json.load(open(os.path.join(BASE, "adv16_manifest.json"), encoding="utf-8"))
PAPERS = MANIFEST["papers"]

HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

def http_get(url, timeout=25, binary=False, retries=3):
    for att in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                return data if binary else data.decode("utf-8", errors="ignore")
        except Exception as e:
            if att == retries - 1:
                raise
            time.sleep(1.5 * (att + 1))

def check_crossref(doi):
    out = {"ok": False, "title": "", "journal": "", "year": "", "updated_by": [], "relation": {}, "notices": [], "link_count": 0, "first_author": "", "last_author": ""}
    try:
        url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
        j = json.loads(http_get(url, timeout=20))
        msg = j.get("message", {})
        out["ok"] = True
        out["title"] = (msg.get("title") or [""])[0]
        out["journal"] = (msg.get("container-title") or [""])[0]
        for dk in ("published-print", "published-online", "issued", "created"):
            if dk in msg and msg[dk].get("date-parts"):
                out["year"] = str(msg[dk]["date-parts"][0][0])
                break
        authors = msg.get("author") or []
        if authors:
            out["first_author"] = f"{authors[0].get('given','')} {authors[0].get('family','')}".strip()
            out["last_author"] = f"{authors[-1].get('given','')} {authors[-1].get('family','')}".strip()
        upd = msg.get("updated-by") or []
        for u in upd:
            ut = u.get("type", "")
            udoi = u.get("DOI", "")
            out["updated_by"].append({"type": ut, "label": u.get("label", ""), "doi": udoi})
            if re.search(r"retract|errat|corrigend|correct|expression|concern|withdraw|amend", ut + " " + u.get("label", ""), re.I):
                out["notices"].append(f"{ut}: {udoi}")
        # Also check update-to (if this paper itself is a notice)
        rel = msg.get("relation") or {}
        out["relation"] = list(rel.keys())
        out["link_count"] = len(msg.get("link") or [])
    except Exception as e:
        out["error"] = str(e)[:120]
    return out

def check_pubmed(doi, pmid):
    out = {"ok": False, "pmid": pmid, "pmcid": "", "title": "", "journal": "", "pubtype": [], "status": "UNKNOWN", "comments_corrections": [], "doi_from_pm": ""}
    try:
        # Resolve PMID by DOI if missing
        target_pmid = pmid.strip() if pmid else ""
        if not target_pmid:
            term = urllib.parse.quote(f'"{doi}"[DOI]')
            es = json.loads(http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={term}&retmode=json", timeout=20))
            ids = es.get("esearchresult", {}).get("idlist", [])
            if ids:
                target_pmid = ids[0]
        if not target_pmid:
            out["error"] = "PMID not found"
            return out
        out["pmid"] = target_pmid
        xml_txt = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={target_pmid}&retmode=xml", timeout=25)
        root = ET.fromstring(xml_txt)
        art = root.find(".//PubmedArticle")
        if art is None:
            out["error"] = "No PubmedArticle"
            return out
        out["ok"] = True
        out["title"] = "".join(art.findtext(".//ArticleTitle", "") or "")
        t_el = art.find(".//ArticleTitle")
        if t_el is not None:
            out["title"] = "".join(t_el.itertext()).strip()
        out["journal"] = art.findtext(".//Journal/Title", "") or ""
        for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
            it = aid.attrib.get("IdType", "")
            if it == "pmc" and aid.text:
                out["pmcid"] = aid.text.strip()
            if it == "doi" and aid.text:
                out["doi_from_pm"] = aid.text.strip().lower()
        for pt in art.findall(".//PublicationTypeList/PublicationType"):
            if pt.text:
                out["pubtype"].append(pt.text.strip())
        for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
            rt = cc.attrib.get("RefType", "")
            rs = cc.findtext("RefSource", "") or ""
            pmid_ref = cc.findtext("PMID", "") or ""
            out["comments_corrections"].append({"type": rt, "source": rs, "pmid": pmid_ref})
        # Classify status
        joined = " ".join(out["pubtype"] + [c["type"] for c in out["comments_corrections"]]).lower()
        if "retracted publication" in joined or "retractionin" in joined or "withdrawn" in joined:
            out["status"] = "RETRACTED"
        elif "expressionofconcern" in joined or "expression of concern" in joined:
            out["status"] = "EOC"
        elif "erratumin" in joined or "corrigendumin" in joined or "erratum" in joined:
            out["status"] = "CORRECTION"
        else:
            out["status"] = "CLEAN"
    except Exception as e:
        out["error"] = str(e)[:120]
    return out

def check_epmc_files(pmcid, doi):
    """Query EuropePMC REST API for full-text/supplementary files & OA status."""
    out = {"pmcid": pmcid, "is_oa": "", "supp_files": [], "epmc_status": ""}
    try:
        q = f'EXT_ID:{pmcid}' if pmcid else f'DOI:"{doi}"'
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={urllib.parse.quote(q)}&format=json&resultType=core"
        j = json.loads(http_get(url, timeout=20))
        res = (j.get("resultList") or {}).get("result") or []
        if not res:
            return out
        r = res[0]
        if not out["pmcid"] and r.get("pmcid"):
            out["pmcid"] = r["pmcid"]
        out["is_oa"] = r.get("isOpenAccess", "")
        out["in_epmc"] = r.get("inEPMC", "")
        out["in_pmc"] = r.get("inPMC", "")
        # Check supplementary file list via EuropePMC supplementaryFiles endpoint / PMC OA FTP
        if out["pmcid"]:
            s_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{out['pmcid']}/supplementaryFiles"
            out["epmc_supp_url"] = s_url
            oa_url = f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={out['pmcid']}"
            try:
                oa_xml = http_get(oa_url, timeout=15)
                links = re.findall(r'href="([^"]+)"', oa_xml)
                out["pmc_oa_links"] = links
            except Exception:
                pass
    except Exception as e:
        out["error"] = str(e)[:120]
    return out

def process_one(p):
    idx = p["idx"]
    doi = (p["doi"] or "").strip()
    pmid = (p["pmid"] or "").strip()
    pmcid = (p["pmcid"] or "").strip()
    cr = check_crossref(doi) if doi else {}
    pm = check_pubmed(doi, pmid)
    eff_pmcid = pmcid or pm.get("pmcid", "")
    epmc = check_epmc_files(eff_pmcid, doi)
    eff_pmcid = eff_pmcid or epmc.get("pmcid", "")
    # Determine combined live status
    status = pm.get("status", "UNKNOWN")
    if cr.get("notices"):
        nt = " ".join(cr["notices"]).lower()
        if "retract" in nt:
            status = "RETRACTED"
        elif "concern" in nt and status != "RETRACTED":
            status = "EOC"
        elif status == "CLEAN":
            status = "CORRECTION"
    doi_pmid_match = (pm.get("doi_from_pm", "") == doi.lower()) if (pm.get("doi_from_pm") and doi) else None
    return {
        "idx": idx,
        "doi": doi,
        "pub_group": p["pub_group"],
        "pub_subgroup": p.get("pub_subgroup", ""),
        "stratum": p["stratum"],
        "ledger_pmid": pmid,
        "api_pmid": pm.get("pmid", ""),
        "ledger_pmcid": pmcid,
        "api_pmcid": eff_pmcid,
        "doi_pmid_exact_match": doi_pmid_match,
        "live_status": status,
        "crossref": cr,
        "pubmed": pm,
        "epmc": epmc,
    }

results = []
with ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(process_one, p) for p in PAPERS]
    for fut in as_completed(futs):
        r = fut.result()
        results.append(r)
        print(f"[{r['idx']:2d}] {r['doi']:30s} | pmid={r['api_pmid']:9s} | pmc={r['api_pmcid']:11s} | match={str(r['doi_pmid_exact_match']):5s} | status={r['live_status']:10s} | cr_upd={len(r['crossref'].get('notices',[]))}", flush=True)

results.sort(key=lambda x: x["idx"])
out_path = os.path.join(BASE, "adv16_bib_lock.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print(f"\nSaved {len(results)} records to {out_path}")
