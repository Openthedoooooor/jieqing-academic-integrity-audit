import json, urllib.request, urllib.parse, ssl, xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ctx = ssl.create_default_context()
UA = {"User-Agent": "RT11-RedTeam-Audit/1.0 (mailto:rt11@example.org)"}

def fetch_bytes(url, timeout=10):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
        return r.read()

def fetch_json(url, timeout=10):
    return json.loads(fetch_bytes(url, timeout).decode("utf-8", errors="replace"))

def check_one(item):
    i, rec = item
    doi = rec["doi"]
    pmid = rec.get("pmid", "").strip()
    pmcid = rec.get("pmcid", "").strip()
    entry = {
        "idx": i, "doi": doi, "pmid": pmid, "pmcid": pmcid,
        "crossref_ok": False, "crossref_title": "", "crossref_updated_by": [],
        "crossref_relations": {}, "crossref_last_affs": [],
        "pubmed_ok": False, "pubmed_pubtypes": [], "pubmed_refs": [],
        "pubmed_affs_last3": [], "pubmed_affs_all_countries": [],
        "notice_flag": "CLEAN",
    }
    # 1. Crossref
    try:
        cr = fetch_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}")
        msg = cr.get("message", {})
        entry["crossref_ok"] = True
        entry["crossref_title"] = (msg.get("title") or [""])[0]
        entry["crossref_relations"] = msg.get("relation", {}) or {}
        entry["crossref_updated_by"] = msg.get("updated-by", []) or []
        for u in entry["crossref_updated_by"]:
            ut = (u.get("type") or "").lower()
            ul = (u.get("label") or "").lower()
            if "retract" in ut or "retract" in ul:
                entry["notice_flag"] = "RETRACTED"
            elif "concern" in ut or "concern" in ul:
                if entry["notice_flag"] == "CLEAN":
                    entry["notice_flag"] = "EOC"
            elif any(k in ut or k in ul for k in ("corrig", "errat", "correct")):
                if entry["notice_flag"] == "CLEAN":
                    entry["notice_flag"] = "CORRECTION"
        authors = msg.get("author") or []
        for a in authors[-3:]:
            afs = [x.get("name", "") for x in (a.get("affiliation") or [])]
            if afs:
                entry["crossref_last_affs"].append(f"{a.get('given','')} {a.get('family','')}: {'; '.join(afs)}")
    except Exception as e:
        entry["crossref_err"] = str(e)[:120]

    # 2. PubMed esearch if missing PMID
    try:
        if not pmid:
            sr = fetch_json(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term={urllib.parse.quote(doi+'[doi]')}")
            ids = sr.get("esearchresult", {}).get("idlist", [])
            if ids:
                pmid = ids[0]
                entry["pmid"] = pmid
        if pmid:
            raw_xml = fetch_bytes(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id={pmid}")
            root = ET.fromstring(raw_xml)
            entry["pubmed_ok"] = True
            entry["pubmed_pubtypes"] = [el.text for el in root.findall(".//PublicationType") if el.text]
            for cc in root.findall(".//CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                src = cc.findtext("RefSource", "")
                pmid_ref = cc.findtext("PMID", "")
                entry["pubmed_refs"].append({"reftype": rt, "source": src, "pmid": pmid_ref})
                rtl = rt.lower()
                if "retraction" in rtl or "retracted" in rtl:
                    entry["notice_flag"] = "RETRACTED"
                elif "expressionofconcern" in rtl:
                    if entry["notice_flag"] == "CLEAN":
                        entry["notice_flag"] = "EOC"
                elif "erratum" in rtl or "corrigendum" in rtl:
                    if entry["notice_flag"] == "CLEAN":
                        entry["notice_flag"] = "CORRECTION"
            for pt in entry["pubmed_pubtypes"]:
                ptl = pt.lower()
                if "retracted publication" in ptl:
                    entry["notice_flag"] = "RETRACTED"
                elif "expression of concern" in ptl and entry["notice_flag"] == "CLEAN":
                    entry["notice_flag"] = "EOC"
            authors_xml = root.findall(".//AuthorList/Author")
            for a in authors_xml[-3:]:
                ln = a.findtext("LastName", "")
                fn = a.findtext("ForeName", "")
                afs = [el.text for el in a.findall("AffiliationInfo/Affiliation") if el.text]
                if afs:
                    entry["pubmed_affs_last3"].append(f"{fn} {ln}: {' | '.join(afs)}")
    except Exception as e:
        entry["pubmed_err"] = str(e)[:120]

    return entry

with open(r"d:\coding\论文审查\reports\independent_redteam_audit\manifests\images_42.json", encoding="utf-8") as f:
    papers = json.load(f)

results = {}
with ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(check_one, (i, r)) for i, r in enumerate(papers, 1)]
    for fut in as_completed(futs):
        e = fut.result()
        results[e["doi"]] = e
        last_aff = (e["pubmed_affs_last3"][-1][:90] if e["pubmed_affs_last3"] else (e["crossref_last_affs"][-1][:90] if e["crossref_last_affs"] else "NO_AFF"))
        print(f"{e['idx']:2d}. {e['doi']:30s} | pmid={e['pmid']:9s} | {e['notice_flag']:10s} | upd={len(e['crossref_updated_by'])} ref={len(e['pubmed_refs'])} | {last_aff}", flush=True)

ordered = {r["doi"]: results[r["doi"]] for r in papers}
out = Path(r"d:\coding\论文审查\reports\independent_redteam_audit\RT11_visual_images42\_live_api_check.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(ordered, f, indent=2, ensure_ascii=False)
print("DONE! Saved:", out, flush=True)
