import json, urllib.request, urllib.parse, ssl, re, time, os

ctx = ssl.create_default_context()
UA = "ScientificIntegrityRedTeam/1.0 (mailto:audit@research.org)"

def fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))

def fetch_text(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
        return resp.read().decode("utf-8", errors="replace")

with open(os.path.expanduser("~/adv1_top30/top30_input.json"), encoding="utf-8") as f:
    top30 = json.load(f)

results = []
for row in top30:
    rank = int(row["rank"])
    doi = row["doi"].strip()
    old_pmid = (row.get("pmid") or "").strip()
    rec = {
        "rank": rank,
        "doi": doi,
        "csv_pmid": old_pmid,
        "csv_pmcid": (row.get("pmcid") or "").strip(),
        "csv_title": (row.get("title") or "").strip(),
        "csv_journal": (row.get("journal") or "").strip(),
        "csv_pub_year": (row.get("pub_year") or "").strip(),
        "l1_modalities": row.get("l1_modalities", ""),
        "cr_status": "ERROR",
        "cr_title": "",
        "cr_journal": "",
        "cr_year": "",
        "cr_last_author": "",
        "cr_retracted": False,
        "cr_eoc": False,
        "cr_correction": False,
        "cr_updates": [],
        "pm_pmid": "",
        "pm_pmcid": "",
        "pm_title": "",
        "pm_pubtypes": [],
        "pm_retracted": False,
        "pm_eoc": False,
        "pm_correction": False,
        "pmid_match": None,
        "epmc_is_oa": None,
        "esm_links": [],
        "notes": []
    }
    # 1. Crossref
    try:
        cr = fetch_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}")["message"]
        rec["cr_status"] = "OK"
        rec["cr_title"] = (cr.get("title") or [""])[0]
        rec["cr_journal"] = (cr.get("container-title") or [""])[0]
        dp = cr.get("published-print") or cr.get("published-online") or cr.get("issued") or {}
        rec["cr_year"] = str(dp.get("date-parts", [[""]])[0][0])
        auths = cr.get("author") or []
        if auths:
            la = auths[-1]
            rec["cr_last_author"] = f"{la.get('given','')} {la.get('family','')}".strip()
        for u in (cr.get("updated-by") or []):
            utype = str(u.get("type", "")).lower()
            ulab = str(u.get("label", "")).lower()
            udoi = str(u.get("DOI", ""))
            rec["cr_updates"].append({"type": utype, "label": ulab, "doi": udoi})
            if "retract" in utype or "retract" in ulab:
                rec["cr_retracted"] = True
            if "expression" in utype or "concern" in utype or "concern" in ulab:
                rec["cr_eoc"] = True
            if any(k in utype or k in ulab for k in ("corrigend", "errat", "correction")):
                rec["cr_correction"] = True
        for rel_k in (cr.get("relation") or {}):
            if "retract" in rel_k.lower() or "concern" in rel_k.lower():
                rec["notes"].append(f"cr_relation:{rel_k}")
    except Exception as e:
        rec["notes"].append(f"cr_err:{str(e)[:80]}")

    # 2. PubMed esearch by DOI -> esummary
    try:
        es = fetch_json(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&term={urllib.parse.quote(doi + '[DOI]')}")
        ids = es.get("esearchresult", {}).get("idlist", [])
        if ids:
            pmid = ids[0]
            rec["pm_pmid"] = pmid
            sm = fetch_json(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id={pmid}")["result"][pmid]
            rec["pm_title"] = sm.get("title", "")
            rec["pm_pubtypes"] = sm.get("pubtype", [])
            for aid in sm.get("articleids", []):
                if aid.get("idtype") == "pmc":
                    rec["pm_pmcid"] = aid.get("value", "")
            for rt in sm.get("references", []):
                rt_type = str(rt.get("reftype", "")).lower()
                if "retraction in" in rt_type or "retracted" in rt_type:
                    rec["pm_retracted"] = True
                if "expression of concern in" in rt_type:
                    rec["pm_eoc"] = True
                if "erratum in" in rt_type or "correction in" in rt_type or "corrigendum in" in rt_type:
                    rec["pm_correction"] = True
            if any("retracted publication" in pt.lower() for pt in rec["pm_pubtypes"]):
                rec["pm_retracted"] = True
            if any("expression of concern" in pt.lower() for pt in rec["pm_pubtypes"]):
                rec["pm_eoc"] = True
            if old_pmid:
                rec["pmid_match"] = (old_pmid == pmid)
                if old_pmid != pmid:
                    rec["notes"].append(f"PMID_MISMATCH: csv={old_pmid} vs api={pmid}")
            else:
                rec["pmid_match"] = "CSV_BLANK_FILLED"
        else:
            rec["notes"].append("pm_not_found_by_doi")
    except Exception as e:
        rec["notes"].append(f"pm_err:{str(e)[:80]}")

    # 3. EuropePMC check for PMCID & OA
    try:
        ep = fetch_json(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:{urllib.parse.quote(doi)}&format=json&pageSize=1")
        rlist = ep.get("resultList", {}).get("result", [])
        if rlist:
            e0 = rlist[0]
            rec["epmc_is_oa"] = e0.get("isOpenAccess")
            if not rec["pm_pmcid"] and e0.get("pmcid"):
                rec["pm_pmcid"] = e0.get("pmcid")
    except Exception as e:
        rec["notes"].append(f"epmc_err:{str(e)[:60]}")

    # 4. If Nature/Springer DOI, check publisher article page for Source Data / ESM links & live banner
    if doi.startswith("10.1038/") or doi.startswith("10.1186/"):
        host = "https://www.nature.com/articles/" if doi.startswith("10.1038/") else "https://molecular-cancer.biomedcentral.com/articles/"
        slug = doi.split("/", 1)[1]
        url = f"{host}{slug}"
        try:
            html = fetch_text(url, timeout=20)
            links = sorted(set(re.findall(r"https://static-content\.springer\.com/esm/[^\s\"<>]+\.(?:xlsx|xls|zip|docx|pdf)", html, re.I)))
            rec["esm_links"] = links
            head = html[:80000]
            if re.search(r"This article has been retracted|Retraction Note", head, re.I):
                rec["notes"].append("html_retraction_hint")
            if re.search(r"Author Correction|Publisher Correction|Correction to:", head, re.I):
                rec["notes"].append("html_correction_hint")
            if re.search(r"Expression of Concern", head, re.I):
                rec["notes"].append("html_eoc_hint")
            if re.search(r"Editor.s Note", head, re.I):
                rec["notes"].append("html_editors_note_hint")
        except Exception as e:
            rec["notes"].append(f"html_err:{str(e)[:60]}")

    results.append(rec)
    ret = rec["cr_retracted"] or rec["pm_retracted"]
    eoc = rec["cr_eoc"] or rec["pm_eoc"]
    corr = rec["cr_correction"] or rec["pm_correction"]
    print(f"#{rank:2d} {doi} | pmid={rec['pm_pmid']} (match={rec['pmid_match']}) | pmc={rec['pm_pmcid']} | ret={ret} | eoc={eoc} | corr={corr} | esm={len(rec['esm_links'])} | notes={rec['notes']}", flush=True)
    time.sleep(0.12)

with open(os.path.expanduser("~/adv1_top30/step1_bib_lock.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("DONE step1_bib_lock.py")
