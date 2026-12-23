#!/usr/bin/env python3
import json, os, re, time, urllib.request, urllib.parse, urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "/tmp/adv7_closedform_statcheck"
XML_DIR = os.path.join(BASE, "xml")
os.makedirs(XML_DIR, exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityADV7/1.0 (mailto:audit@example.org)"}

def http_get(url, timeout=30, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (404, 400):
                return e.code, b""
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return e.code, b""
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return 0, b""

def get_text(elem):
    if elem is None:
        return ""
    return re.sub(r"\s+", " ", "".join(elem.itertext())).strip()

def parse_html_table(table_el):
    """Parse JATS <table> handling rowspan & colspan properly."""
    grid = {}
    rows = []
    # Collect thead, tbody, tfoot rows in order
    tr_list = []
    for sec_name in ("thead", "tbody", "tfoot"):
        for sec in table_el.findall(sec_name):
            tr_list.extend([(sec_name, tr) for tr in sec.findall("tr")])
    if not tr_list:
        tr_list = [("tbody", tr) for tr in table_el.findall(".//tr")]

    max_col = 0
    for r_idx, (sec_name, tr) in enumerate(tr_list):
        c_idx = 0
        for cell in list(tr):
            if cell.tag not in ("th", "td"):
                continue
            while (r_idx, c_idx) in grid:
                c_idx += 1
            rs = 1
            cs = 1
            try:
                rs = int(re.sub(r"\D", "", cell.attrib.get("rowspan", "1")) or "1")
            except Exception:
                rs = 1
            try:
                cs = int(re.sub(r"\D", "", cell.attrib.get("colspan", "1")) or "1")
            except Exception:
                cs = 1
            rs = max(1, min(rs, 50))
            cs = max(1, min(cs, 30))
            txt = get_text(cell)
            for dr in range(rs):
                for dc in range(cs):
                    grid[(r_idx + dr, c_idx + dc)] = txt
            c_idx += cs
            if c_idx > max_col:
                max_col = c_idx

    for r_idx, (sec_name, _) in enumerate(tr_list):
        row = [grid.get((r_idx, c), "") for c in range(max_col)]
        rows.append({"sec": sec_name, "cells": row})
    return rows

def fetch_crossref(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    st, data = http_get(url, timeout=20)
    if st != 200 or not data:
        return {"status": st}
    try:
        msg = json.loads(data).get("message", {})
        updates = []
        for u in msg.get("update-to", []) or []:
            updates.append({"type": u.get("type"), "label": u.get("label"), "doi": u.get("DOI"), "date": u.get("updated", {}).get("date-time", "")})
        updated_by = []
        for u in msg.get("updated-by", []) or []:
            updated_by.append({"type": u.get("type"), "label": u.get("label"), "doi": u.get("DOI"), "date": u.get("updated", {}).get("date-time", "")})
        rel = msg.get("relation", {}) or {}
        rel_keys = {k: [x.get("id") for x in v[:5]] for k, v in rel.items() if v}
        return {
            "status": 200,
            "title": (msg.get("title") or [""])[0],
            "container": (msg.get("container-title") or [""])[0],
            "publisher": msg.get("publisher", ""),
            "is_referenced_by_count": msg.get("is-referenced-by-count", 0),
            "published_year": (msg.get("issued", {}).get("date-parts") or [[None]])[0][0],
            "update_to": updates,
            "updated_by": updated_by,
            "relation": rel_keys,
        }
    except Exception as e:
        return {"status": st, "error": str(e)}

def fetch_pubmed(pmid):
    if not pmid:
        return {"status": 0}
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json"
    st, data = http_get(url, timeout=20)
    if st != 200 or not data:
        return {"status": st}
    try:
        res = json.loads(data).get("result", {}).get(str(pmid), {})
        aids = {x.get("idtype"): x.get("value") for x in res.get("articleids", []) if isinstance(x, dict)}
        return {
            "status": 200,
            "title": res.get("title", ""),
            "pubdate": res.get("pubdate", ""),
            "journal": res.get("fulljournalname", ""),
            "pubtype": res.get("pubtype", []),
            "pmcid": aids.get("pmc", ""),
            "doi": aids.get("doi", ""),
            "has_retraction_ref": any("retract" in str(pt).lower() for pt in res.get("pubtype", [])),
            "has_erratum_ref": any("errat" in str(pt).lower() or "corrig" in str(pt).lower() for pt in res.get("pubtype", [])),
        }
    except Exception as e:
        return {"status": st, "error": str(e)}

def fetch_epmc_meta(doi):
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(f'DOI:"{doi}"', safe="") + "&format=json&resultType=core"
    st, data = http_get(url, timeout=20)
    if st != 200 or not data:
        return {"status": st}
    try:
        rl = json.loads(data).get("resultList", {}).get("result", [])
        if not rl:
            return {"status": 200, "found": False}
        r = rl[0]
        return {
            "status": 200,
            "found": True,
            "pmcid": r.get("pmcid", ""),
            "pmid": r.get("pmid", ""),
            "title": r.get("title", ""),
            "isOpenAccess": r.get("isOpenAccess", ""),
            "inPMC": r.get("inPMC", ""),
            "pubType": r.get("pubTypeList", {}).get("pubType", []),
            "commentCorrectionList": r.get("commentCorrectionList", {}).get("commentCorrection", []),
        }
    except Exception as e:
        return {"status": st, "error": str(e)}

def fetch_pmc_xml(pmcid):
    if not pmcid:
        return "", "NO_PMCID"
    pmcid = pmcid.strip()
    if not pmcid.startswith("PMC"):
        pmcid = "PMC" + pmcid
    fp = os.path.join(XML_DIR, f"{pmcid}.xml")
    if os.path.exists(fp) and os.path.getsize(fp) > 2000:
        return fp, "CACHED"
    # Try EuropePMC first (fast, generous rate limit), then NCBI efetch
    for src, url in [
        ("EPMC_XML", f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"),
        ("NCBI_EFETCH", f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml"),
    ]:
        st, data = http_get(url, timeout=40)
        if st == 200 and data and len(data) > 2000 and b"<body" in data:
            with open(fp, "wb") as f:
                f.write(data)
            return fp, src
    return "", "XML_NOT_AVAILABLE"

def process_one(item):
    doi = item["doi"].strip()
    pmid = str(item.get("pmid", "")).strip()
    # Grab pmcid from source_records if present
    src_pmcid = ""
    for sr in item.get("source_records", []):
        r = sr.get("row", {})
        if r.get("pmcid"):
            src_pmcid = r["pmcid"].strip()
            break

    cr = fetch_crossref(doi)
    pm = fetch_pubmed(pmid)
    epmc = fetch_epmc_meta(doi)
    pmcid = src_pmcid or pm.get("pmcid", "") or epmc.get("pmcid", "")
    xml_path, xml_src = fetch_pmc_xml(pmcid)

    # Flags for Retraction / EOC / Correction
    notice_flags = []
    for u in (cr.get("updated_by") or []) + (cr.get("update_to") or []):
        lbl = f"{u.get('type','')}|{u.get('label','')}"
        if any(k in lbl.lower() for k in ("retract", "errat", "corrig", "correct", "concern", "withdraw")):
            notice_flags.append(f"CR:{lbl}:{u.get('doi','')}")
    for cc in (epmc.get("commentCorrectionList") or []):
        ctype = str(cc.get("type", ""))
        if any(k in ctype.lower() for k in ("retract", "errat", "corrig", "correct", "concern", "withdraw")):
            notice_flags.append(f"EPMC:{ctype}:{cc.get('id','')}")
    if pm.get("has_retraction_ref"):
        notice_flags.append("PM:retraction_pubtype")
    if pm.get("has_erratum_ref"):
        notice_flags.append("PM:erratum_pubtype")

    # Parse XML if available
    tables = []
    stat_flags = {}
    body_len = 0
    xml_title = ""
    if xml_path and os.path.exists(xml_path):
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            t_el = root.find(".//article-title")
            xml_title = get_text(t_el)
            body = root.find(".//body")
            body_text = get_text(body) if body is not None else ""
            body_len = len(body_text)
            bt_low = body_text.lower()
            stat_flags = {
                "has_cv": bool(re.search(r"cross[- ]validation|\d+[- ]fold", bt_low)),
                "has_bootstrap": "bootstrap" in bt_low,
                "has_multiclass": bool(re.search(r"multi[- ]?class|macro[- ]average|micro[- ]average|weighted[- ]average", bt_low)),
                "has_bonferroni_fdr": bool(re.search(r"bonferroni|benjamini|fdr|false discovery rate|holm|tukey|dunn", bt_low)),
                "has_one_tailed": bool(re.search(r"one[- ]tailed|one[- ]sided", bt_low)),
                "has_exact_test": bool(re.search(r"fisher'?s exact|permutation|exact test", bt_low)),
                "has_missing_data": bool(re.search(r"missing data|missing value|complete case|imput", bt_low)),
                "has_itt_pp": bool(re.search(r"intention[- ]to[- ]treat|per[- ]protocol", bt_low)),
                "has_gbd": "gbd" in bt_low or "uncertainty interval" in bt_low,
            }
            for tw in root.findall(".//table-wrap"):
                tid = tw.attrib.get("id", "")
                label = get_text(tw.find("label"))
                caption = get_text(tw.find("caption"))
                foot = get_text(tw.find("table-wrap-foot"))
                tbl = tw.find(".//table")
                rows = parse_html_table(tbl) if tbl is not None else []
                tables.append({
                    "id": tid,
                    "label": label,
                    "caption": caption[:600],
                    "foot": foot[:1000],
                    "n_rows": len(rows),
                    "rows": rows,
                })
        except Exception as e:
            xml_src = f"{xml_src}_PARSE_ERR:{e}"

    return {
        "group": item["group"],
        "rank_in_group": item["rank_in_group"],
        "doi": doi,
        "pmid": pmid,
        "pmcid": pmcid,
        "journal": item["journal"],
        "pub_year": item["pub_year"],
        "impact_tier": item["impact_tier"],
        "harm_impact_score": item["harm_impact_score"],
        "crossref": cr,
        "pubmed": pm,
        "epmc": epmc,
        "notice_flags": notice_flags,
        "xml_src": xml_src,
        "xml_path": xml_path,
        "xml_title": xml_title,
        "body_len": body_len,
        "stat_flags": stat_flags,
        "n_tables": len(tables),
        "tables": tables,
        "source_records": item["source_records"],
    }

def main():
    with open(os.path.join(BASE, "adv7_targets_input.json"), encoding="utf-8") as f:
        targets = json.load(f)
    print(f"Processing {len(targets)} targets on R2...")
    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(process_one, t): t for t in targets}
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            print(f"  [{len(results):02d}/{len(targets)}] {res['group'][:2]}#{res['rank_in_group']:02d} {res['doi']} pmcid={res['pmcid']} xml={res['xml_src']} tbls={res['n_tables']} notices={len(res['notice_flags'])}", flush=True)

    results.sort(key=lambda x: (0 if x["group"] == "STATCHECK" else 1, x["rank_in_group"]))
    out_p = os.path.join(BASE, "fetched_meta_and_tables.json")
    with open(out_p, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False)

    n_xml = sum(1 for r in results if r["xml_path"])
    n_not = sum(1 for r in results if r["notice_flags"])
    print(f"\nDONE! Total={len(results)}, XML_fetched={n_xml}, Notice_flags={n_not}")
    # Write a lightweight overview (no full table rows)
    ov = []
    for r in results:
        ov.append({
            "group": r["group"],
            "rank": r["rank_in_group"],
            "doi": r["doi"],
            "pmid": r["pmid"],
            "pmcid": r["pmcid"],
            "journal": r["journal"],
            "pub_year": r["pub_year"],
            "score": r["harm_impact_score"],
            "xml_src": r["xml_src"],
            "n_tables": r["n_tables"],
            "body_len": r["body_len"],
            "notice_flags": r["notice_flags"],
            "stat_flags": r["stat_flags"],
            "cr_title": r["crossref"].get("title", "")[:120],
            "pm_title": r["pubmed"].get("title", "")[:120],
        })
    with open(os.path.join(BASE, "overview.json"), "w", encoding="utf-8") as f:
        json.dump(ov, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
