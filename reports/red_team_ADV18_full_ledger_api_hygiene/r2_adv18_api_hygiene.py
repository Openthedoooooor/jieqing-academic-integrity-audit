#!/usr/bin/env python3
import concurrent.futures
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

WORK_DIR = "/tmp/adv18_full_hygiene"
MANIFEST_PATH = os.path.join(WORK_DIR, "adv18_manifest.json")
OUT_JSON = os.path.join(WORK_DIR, "adv18_r2_results.json")

HEADERS = {
    "User-Agent": "ScientificIntegrityForensicsAudit/1.0 (mailto:integrity.audit.adv18@gmail.com)"
}

NOTICE_TITLE_RE = re.compile(
    r"^\s*(author\s+correction|publisher\s+correction|correction\s+to|correction|erratum\s+to|erratum|corrigendum\s+to|corrigendum|retraction\s+note|retraction\s+of|retraction|retracted\s+article|expression\s+of\s+concern|editorial\s+expression\s+of\s+concern|addendum|withdrawal\s+notice)\s*[:\-\—]?",
    re.I,
)
STRICT_NOTICE_TITLE_RE = re.compile(
    r"^\s*(author\s+correction|publisher\s+correction|correction|erratum|corrigendum|retraction\s+note|expression\s+of\s+concern|editorial\s+expression\s+of\s+concern)\s*:",
    re.I,
)

NON_MAINLAND_RE = re.compile(
    r"\b(hong\s*kong|macao|macau|taiwan|taipei|kaohsiung|taichung|tainan|hsinchu|taoyuan|new\s+taipei)\b",
    re.I,
)

MAINLAND_CITY_INST_RE = re.compile(
    r"\b(p\.?\s*r\.?\s*china|people'?s\s+republic\s+of\s+china|mainland\s+china|"
    r"beijing|shanghai|guangzhou|shenzhen|wuhan|chengdu|hangzhou|nanjing|xi'?an|tianjin|chongqing|"
    r"changsha|hefei|harbin|suzhou|qingdao|xiamen|fuzhou|kunming|zhengzhou|jinan|dalian|shenyang|"
    r"changchun|lanzhou|nanning|guiyang|nanchang|taiyuan|shijiazhuang|wuxi|ningbo|zhuhai|foshan|"
    r"dongguan|wenzhou|haikou|hohhot|urumqi|xining|yinchuan|lhasa|guilin|yangzhou|zhenjiang|"
    r"changzhou|nantong|xuzhou|taizhou|shaoxing|jiaxing|huzhou|jinhua|yantai|weifang|zibo|linyi|"
    r"luoyang|kaifeng|yichang|xiangyang|zhuzhou|xiangtan|hengyang|guangdong|zhejiang|jiangsu|"
    r"shandong|sichuan|hubei|hunan|henan|hebei|fujian|anhui|liaoning|jilin|heilongjiang|"
    r"shaanxi|shanxi|gansu|qinghai|jiangxi|yunnan|guizhou|guangxi|xinjiang|inner\s+mongolia|hainan|"
    r"tsinghua|peking\s+university|fudan\s+university|zhejiang\s+university|shanghai\s+jiao\s+tong|"
    r"chinese\s+academy\s+of\s+sciences|chinese\s+academy\s+of\s+medical|chinese\s+academy\s+of\s+agricultural|"
    r"huazhong|sun\s+yat[\-\s]sen|nanjing\s+university|university\s+of\s+science\s+and\s+technology\s+of\s+china|"
    r"ustc|sichuan\s+university|central\s+south\s+university|tongji\s+university|wuhan\s+university|"
    r"xiamen\s+university|shandong\s+university|jilin\s+university|nankai\s+university|beihang|"
    r"renmin\s+university|east\s+china\s+normal|south\s+china\s+university|southern\s+medical\s+university|"
    r"capital\s+medical\s+university|air\s+force\s+medical|army\s+medical|naval\s+medical|westlake\s+university|"
    r"sustech|southern\s+university\s+of\s+science|harbin\s+institute\s+of\s+technology|xi'?an\s+jiaotong|"
    r"beijing\s+normal|fujian\s+medical|soochow\s+university|tianjin\s+medical|dalian\s+medical|"
    r"china\s+medical\s+university|peking\s+union\s+medical|pumc|ruijin|zhongshan\s+hospital|huashan|"
    r"union\s+hospital|west\s+china\s+hospital|xiangya|qilu\s+hospital|nanfang\s+hospital|first\s+affiliated\s+hospital|"
    r"shenzhen\s+institutes\s+of\s+advanced|bgi|beijing\s+genomics)\b",
    re.I,
)

def http_get_json(url, timeout=20, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, None
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return e.code, None
        except Exception:
            time.sleep(1.0 * (attempt + 1))
    return -1, None

def http_get_text(url, timeout=30, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, ""
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(2.0 * (attempt + 1))
                continue
            return e.code, ""
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return -1, ""

def query_crossref(doi):
    enc = urllib.parse.quote(doi, safe="")
    url = f"https://api.crossref.org/works/{enc}?mailto=integrity.audit.adv18@gmail.com"
    status, data = http_get_json(url, timeout=20, retries=3)
    if status != 200 or not data:
        return {"cr_status": status}
    msg = data.get("message", {})
    titles = msg.get("title") or []
    title = re.sub(r"\s+", " ", titles[0]).strip() if titles else ""
    cr_type = msg.get("type", "")
    # Extract author affiliations
    affs = []
    for a in (msg.get("author") or []):
        for af in (a.get("affiliation") or []):
            name = (af.get("name") or "").strip()
            if name:
                affs.append(name)
    # Extract update-to (if THIS DOI is a correction/retraction notice pointing to another paper)
    update_to = []
    for u in (msg.get("update-to") or []):
        update_to.append({
            "type": u.get("type", ""),
            "label": u.get("label", ""),
            "doi": u.get("DOI", ""),
            "updated": (u.get("updated") or {}).get("date-parts", []),
        })
    # Extract updated-by (if another notice updates THIS paper)
    updated_by = []
    for u in (msg.get("updated-by") or []):
        updated_by.append({
            "type": u.get("type", ""),
            "label": u.get("label", ""),
            "doi": u.get("DOI", ""),
            "updated": (u.get("updated") or {}).get("date-parts", []),
        })
    # Extract relation
    rel = msg.get("relation") or {}
    rel_clean = {}
    for k, v in rel.items():
        if v:
            rel_clean[k] = v
    # Published year
    pub_year = ""
    for dk in ("published-print", "published-online", "issued", "created"):
        dp = (msg.get(dk) or {}).get("date-parts")
        if dp and dp[0]:
            pub_year = str(dp[0][0])
            break
    ct = msg.get("container-title") or []
    return {
        "cr_status": 200,
        "cr_title": title[:300],
        "cr_type": cr_type,
        "cr_journal": ct[0] if ct else "",
        "cr_year": pub_year,
        "cr_affs": affs[:40],
        "cr_update_to": update_to,
        "cr_updated_by": updated_by,
        "cr_relation": rel_clean,
    }

def query_epmc(doi):
    q = urllib.parse.quote(f'DOI:"{doi}"', safe="")
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={q}&format=json&resultType=lite&pageSize=3"
    status, data = http_get_json(url, timeout=20, retries=3)
    if status != 200 or not data:
        return {"epmc_status": status}
    res_list = ((data.get("resultList") or {}).get("result") or [])
    if not res_list:
        return {"epmc_status": 200, "epmc_found": False}
    # Match exact DOI if multiple
    chosen = res_list[0]
    for r in res_list:
        if (r.get("doi") or "").strip().lower() == doi.lower():
            chosen = r
            break
    pub_types = (chosen.get("pubTypeList") or {}).get("pubType") or []
    return {
        "epmc_status": 200,
        "epmc_found": True,
        "epmc_pmid": str(chosen.get("pmid") or "").strip(),
        "epmc_pmcid": str(chosen.get("pmcid") or "").strip(),
        "epmc_title": (chosen.get("title") or "").strip()[:300],
        "epmc_pub_types": pub_types if isinstance(pub_types, list) else [str(pub_types)],
        "epmc_pub_year": str(chosen.get("pubYear") or ""),
        "epmc_journal": str(chosen.get("journalTitle") or ""),
        "epmc_doi": str(chosen.get("doi") or "").strip().lower(),
    }

def pubmed_esearch_doi(doi):
    term = urllib.parse.quote(f'"{doi}"[AID]', safe="")
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={term}&retmode=json&tool=adv18&email=integrity.audit.adv18@gmail.com"
    status, data = http_get_json(url, timeout=20, retries=3)
    if status != 200 or not data:
        return ""
    ids = ((data.get("esearchresult") or {}).get("idlist") or [])
    return ids[0] if len(ids) == 1 else (ids[0] if ids else "")

def check_mainland(affs):
    if not affs:
        return "AFFIL_UNAVAILABLE"
    has_mainland = False
    has_hk_tw_mo = False
    for af in affs:
        if not af:
            continue
        if MAINLAND_CITY_INST_RE.search(af):
            has_mainland = True
            break
        if NON_MAINLAND_RE.search(af):
            has_hk_tw_mo = True
            # Still check if "china" appears alongside non-mainland without city/province
            continue
        if re.search(r"\bchina\b", af, re.I):
            has_mainland = True
            break
    if has_mainland:
        return "MAINLAND_OK"
    if has_hk_tw_mo:
        return "NON_MAINLAND_HK_TW_MO_ONLY"
    return "NON_MAINLAND_FOREIGN_ONLY"

def main():
    t0 = time.time()
    with open(MANIFEST_PATH, encoding="utf-8") as f:
        manifest = json.load(f)
    print(f"Loaded {len(manifest)} target rows from manifest", flush=True)

    # Step 1: Crossref (concurrent 10 workers)
    t1 = time.time()
    cr_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        fut_map = {ex.submit(query_crossref, m["doi"]): m["doi"] for m in manifest}
        done = 0
        for fut in concurrent.futures.as_completed(fut_map):
            d = fut_map[fut]
            try:
                cr_map[d] = fut.result()
            except Exception as e:
                cr_map[d] = {"cr_status": -2, "err": str(e)}
            done += 1
            if done % 150 == 0 or done == len(manifest):
                print(f"Crossref progress: {done}/{len(manifest)} ({time.time()-t1:.1f}s)", flush=True)

    cr_ok = sum(1 for v in cr_map.values() if v.get("cr_status") == 200)
    print(f"Crossref 200 OK: {cr_ok}/{len(manifest)}", flush=True)

    # Step 2: EuropePMC (concurrent 10 workers)
    t2 = time.time()
    epmc_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        fut_map = {ex.submit(query_epmc, m["doi"]): m["doi"] for m in manifest}
        done = 0
        for fut in concurrent.futures.as_completed(fut_map):
            d = fut_map[fut]
            try:
                epmc_map[d] = fut.result()
            except Exception as e:
                epmc_map[d] = {"epmc_status": -2, "err": str(e)}
            done += 1
            if done % 150 == 0 or done == len(manifest):
                print(f"EuropePMC progress: {done}/{len(manifest)} ({time.time()-t2:.1f}s)", flush=True)

    epmc_found = sum(1 for v in epmc_map.values() if v.get("epmc_found"))
    print(f"EuropePMC found: {epmc_found}/{len(manifest)}", flush=True)

    # Step 3: PubMed esearch for any row still missing PMID (rate-limited ~3 req/s polite)
    need_esearch = []
    for m in manifest:
        d = m["doi"]
        ep_pmid = (epmc_map.get(d) or {}).get("epmc_pmid", "")
        if not ep_pmid:
            need_esearch.append(d)
    print(f"Need PubMed esearch for {len(need_esearch)} DOIs without EuropePMC PMID", flush=True)
    esearch_map = {}
    for i, d in enumerate(need_esearch):
        esearch_map[d] = pubmed_esearch_doi(d)
        time.sleep(0.35)
        if (i + 1) % 25 == 0 or (i + 1) == len(need_esearch):
            print(f"  esearch progress: {i+1}/{len(need_esearch)}", flush=True)

    # Collect all verified PMIDs + old PMIDs for batched PubMed efetch XML
    all_pmids = set()
    for m in manifest:
        d = m["doi"]
        ep_pmid = (epmc_map.get(d) or {}).get("epmc_pmid", "")
        es_pmid = esearch_map.get(d, "")
        old_pmid = (m.get("old_pmid") or "").strip()
        for p in (ep_pmid, es_pmid, old_pmid):
            if p and p.isdigit():
                all_pmids.add(p)

    # Step 4: Batched PubMed efetch XML (100 PMIDs/batch) for exact CommentsCorrections, PubTypes, Affiliations, DOI cross-check
    pmid_list = sorted(all_pmids)
    pm_xml_map = {}
    print(f"Fetching PubMed efetch XML for {len(pmid_list)} unique PMIDs...", flush=True)
    for i in range(0, len(pmid_list), 100):
        batch = pmid_list[i:i+100]
        url = (
            f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
            f"?db=pubmed&id={','.join(batch)}&retmode=xml&tool=adv18&email=integrity.audit.adv18@gmail.com"
        )
        status, xml_txt = http_get_text(url, timeout=45, retries=3)
        if status == 200 and xml_txt:
            try:
                root = ET.fromstring(xml_txt)
                for art in root.findall(".//PubmedArticle"):
                    pmid_el = art.find(".//MedlineCitation/PMID")
                    if pmid_el is None or not pmid_el.text:
                        continue
                    pmid = pmid_el.text.strip()
                    title_el = art.find(".//Article/ArticleTitle")
                    title = "".join(title_el.itertext()).strip() if title_el is not None else ""
                    pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
                    affs = [af.text.strip() for af in art.findall(".//AuthorList/Author/AffiliationInfo/Affiliation") if af.text]
                    # ArticleIds (doi)
                    pm_doi = ""
                    for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                        if aid.attrib.get("IdType") == "doi" and aid.text:
                            pm_doi = aid.text.strip().lower()
                            break
                    # CommentsCorrections
                    cc_list = []
                    for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                        ref_type = cc.attrib.get("RefType", "")
                        ref_src = cc.findtext("RefSource") or ""
                        ref_pmid = cc.findtext("PMID") or ""
                        cc_list.append({"ref_type": ref_type, "ref_src": ref_src, "ref_pmid": ref_pmid})
                    pm_xml_map[pmid] = {
                        "pm_title": title[:300],
                        "pm_doi": pm_doi,
                        "pm_pub_types": pub_types,
                        "pm_affs": affs[:60],
                        "pm_cc": cc_list,
                    }
            except Exception as e:
                print(f"  XML parse err batch {i}: {e}", flush=True)
        time.sleep(0.5)
    print(f"PubMed XML parsed: {len(pm_xml_map)}/{len(pmid_list)}", flush=True)

    # Also fetch DOI of any RetractionIn / ExpressionOfConcernIn / ErratumIn PMIDs via batched efetch
    notice_pmids = set()
    for pdata in pm_xml_map.values():
        for cc in pdata.get("pm_cc") or []:
            if cc["ref_type"] in ("RetractionIn", "ExpressionOfConcernIn", "ErratumIn") and cc["ref_pmid"].isdigit():
                notice_pmids.add(cc["ref_pmid"])
    notice_doi_map = {}
    if notice_pmids:
        np_list = sorted(notice_pmids)
        print(f"Resolving {len(np_list)} PubMed notice PMIDs to DOIs...", flush=True)
        for i in range(0, len(np_list), 100):
            batch = np_list[i:i+100]
            url = (
                f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
                f"?db=pubmed&id={','.join(batch)}&retmode=xml&tool=adv18&email=integrity.audit.adv18@gmail.com"
            )
            status, xml_txt = http_get_text(url, timeout=45, retries=3)
            if status == 200 and xml_txt:
                try:
                    root = ET.fromstring(xml_txt)
                    for art in root.findall(".//PubmedArticle"):
                        pmid_el = art.find(".//MedlineCitation/PMID")
                        if pmid_el is None or not pmid_el.text:
                            continue
                        pmid = pmid_el.text.strip()
                        ndoi = ""
                        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                            if aid.attrib.get("IdType") == "doi" and aid.text:
                                ndoi = aid.text.strip().lower()
                                break
                        ntitle_el = art.find(".//Article/ArticleTitle")
                        ntitle = "".join(ntitle_el.itertext()).strip() if ntitle_el is not None else ""
                        notice_doi_map[pmid] = {"doi": ndoi, "title": ntitle[:200]}
                except Exception:
                    pass
            time.sleep(0.5)

    # Step 5: Synthesize verdicts for all 766 rows
    results = []
    for m in manifest:
        d = m["doi"]
        old_pmid = (m.get("old_pmid") or "").strip()
        cr = cr_map.get(d) or {}
        ep = epmc_map.get(d) or {}
        ep_pmid = ep.get("epmc_pmid", "")
        es_pmid = esearch_map.get(d, "")

        verified_pmid = ep_pmid or es_pmid
        if not verified_pmid and old_pmid and old_pmid in pm_xml_map:
            if pm_xml_map[old_pmid].get("pm_doi") == d:
                verified_pmid = old_pmid

        pmid_status = "MATCH"
        if not old_pmid and verified_pmid:
            pmid_status = "FILLED"
        elif old_pmid and verified_pmid and old_pmid != verified_pmid:
            pmid_status = "FIXED"
        elif not old_pmid and not verified_pmid:
            pmid_status = "STILL_BLANK"
        elif old_pmid and not verified_pmid:
            pmid_status = "UNVERIFIED_OLD"

        pm = pm_xml_map.get(verified_pmid or old_pmid) or {}

        title = cr.get("cr_title") or pm.get("pm_title") or ep.get("epmc_title") or m.get("title") or ""
        cr_type = (cr.get("cr_type") or "").lower()
        pm_types = [t.lower() for t in (pm.get("pm_pub_types") or [])]
        ep_types = [t.lower() for t in (ep.get("epmc_pub_types") or [])]
        all_types = set(pm_types + ep_types)

        # Check if THIS DOI itself is a Notice DOI (Author Correction / Erratum / Corrigendum / Retraction Note / EOC)
        is_notice_doi = False
        notice_reason = ""
        if cr_type in ("erratum", "corrigendum", "retraction", "expression-of-concern"):
            is_notice_doi = True
            notice_reason = f"crossref_type={cr_type}"
        elif "published erratum" in all_types or "retraction of publication" in all_types:
            is_notice_doi = True
            notice_reason = f"pubmed_type={list(all_types)}"
        elif STRICT_NOTICE_TITLE_RE.search(title):
            is_notice_doi = True
            notice_reason = f"title_prefix={title[:60]}"
        elif cr.get("cr_update_to"):
            ut_types = [str(u.get("type", "")).lower() for u in cr.get("cr_update_to")]
            if any(t in ("correction", "erratum", "corrigendum", "retraction", "expression_of_concern", "expression-of-concern") for t in ut_types):
                is_notice_doi = True
                notice_reason = f"cr_update_to={ut_types}"

        # Check live Retraction / EOC / Correction status from Crossref updated-by + relation + PubMed CommentsCorrections + PubTypes
        live_status = "CLEAN"
        corr_ret_dois = []
        corr_ret_notes = []

        # PubMed Retracted / EOC
        if "retracted publication" in all_types:
            live_status = "RETRACTED"
            corr_ret_notes.append("PubMed:Retracted Publication")
        for cc in (pm.get("pm_cc") or []):
            rt = cc["ref_type"]
            rp = cc["ref_pmid"]
            nd = notice_doi_map.get(rp, {})
            if rt == "RetractionIn":
                live_status = "RETRACTED"
                corr_ret_dois.append(nd.get("doi") or f"PMID:{rp}")
                corr_ret_notes.append(f"RetractionIn:{cc['ref_src']}")
            elif rt == "ExpressionOfConcernIn":
                if live_status != "RETRACTED":
                    live_status = "EOC"
                corr_ret_dois.append(nd.get("doi") or f"PMID:{rp}")
                corr_ret_notes.append(f"ExpressionOfConcernIn:{cc['ref_src']}")
            elif rt == "ErratumIn":
                if live_status not in ("RETRACTED", "EOC"):
                    live_status = "CORRECTION"
                corr_ret_dois.append(nd.get("doi") or f"PMID:{rp}")
                corr_ret_notes.append(f"ErratumIn:{cc['ref_src']}")

        # Crossref updated-by
        for u in (cr.get("cr_updated_by") or []):
            ut = (u.get("type") or "").lower()
            ul = (u.get("label") or "").lower()
            udoi = (u.get("doi") or "").lower()
            if "retract" in ut or "retract" in ul:
                live_status = "RETRACTED"
                if udoi:
                    corr_ret_dois.append(udoi)
                corr_ret_notes.append(f"CR_updated_by:{u.get('type')}/{u.get('label')}")
            elif "concern" in ut or "concern" in ul:
                if live_status != "RETRACTED":
                    live_status = "EOC"
                if udoi:
                    corr_ret_dois.append(udoi)
                corr_ret_notes.append(f"CR_updated_by:{u.get('type')}/{u.get('label')}")
            elif "correct" in ut or "errat" in ut or "corrigend" in ut or "correct" in ul or "errat" in ul:
                if live_status not in ("RETRACTED", "EOC"):
                    live_status = "CORRECTION"
                if udoi:
                    corr_ret_dois.append(udoi)
                corr_ret_notes.append(f"CR_updated_by:{u.get('type')}/{u.get('label')}")

        if is_notice_doi:
            live_status = "PURGE_NOTICE_DOI"

        # Deduplicate corr_ret_dois preserving order
        seen = set()
        uniq_dois = []
        for x in corr_ret_dois:
            if x and x not in seen:
                seen.add(x)
                uniq_dois.append(x)

        # Mainland China affiliation check (combine Crossref + PubMed affs)
        combined_affs = (pm.get("pm_affs") or []) + (cr.get("cr_affs") or [])
        non_mainland_flag = check_mainland(combined_affs)

        results.append({
            "doi": d,
            "old_pmid": old_pmid,
            "verified_pmid": verified_pmid,
            "pmid_status": pmid_status,
            "cr_status": cr.get("cr_status"),
            "cr_type": cr.get("cr_type", ""),
            "epmc_found": ep.get("epmc_found", False),
            "title": title,
            "journal": cr.get("cr_journal") or ep.get("epmc_journal") or m.get("journal", ""),
            "pub_year": cr.get("cr_year") or ep.get("epmc_pub_year") or m.get("pub_year", ""),
            "live_status": live_status,
            "is_notice_doi": is_notice_doi,
            "notice_reason": notice_reason,
            "correction_or_retraction_doi": ";".join(uniq_dois),
            "correction_or_retraction_notes": " | ".join(corr_ret_notes[:5]),
            "non_mainland_flag": non_mainland_flag,
            "affs_sample": combined_affs[:3],
            "existing_brief": m.get("existing_brief", ""),
            "backfilled_brief": m.get("backfilled_brief", ""),
            "brief_source": m.get("brief_source", ""),
            "cr_update_to": cr.get("cr_update_to") or [],
        })

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n=== ADV-18 R2 SWEEP DONE in {time.time()-t0:.1f}s ===", flush=True)
    print("live_status:", dict(Counter(r["live_status"] for r in results)), flush=True)
    print("pmid_status:", dict(Counter(r["pmid_status"] for r in results)), flush=True)
    print("is_notice_doi:", dict(Counter(r["is_notice_doi"] for r in results)), flush=True)
    print("non_mainland_flag:", dict(Counter(r["non_mainland_flag"] for r in results)), flush=True)
    print("cr_status:", dict(Counter(r["cr_status"] for r in results)), flush=True)

if __name__ == "__main__":
    main()
