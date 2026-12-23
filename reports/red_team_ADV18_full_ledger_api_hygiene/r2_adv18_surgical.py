#!/usr/bin/env python3
import json, re, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET

HEADERS = {"User-Agent": "ScientificIntegrityForensicsAudit/1.0 (mailto:integrity.audit.adv18@gmail.com)"}

def get_json(url):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status, json.loads(r.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, None
            time.sleep(1.5 * (i + 1))
        except Exception:
            time.sleep(1.5 * (i + 1))
    return -1, None

def get_text(url):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except Exception:
            time.sleep(1.5 * (i + 1))
    return -1, ""

with open("/tmp/adv18_full_hygiene/adv18_r2_results.json", encoding="utf-8") as f:
    res = json.load(f)

# 1. Retry 5 CR=-1 timeouts
cr_retry = {}
for r in res:
    if r["cr_status"] == -1:
        enc = urllib.parse.quote(r["doi"], safe="")
        st, data = get_json(f"https://api.crossref.org/works/{enc}?mailto=integrity.audit.adv18@gmail.com")
        info = {"status": st}
        if st == 200 and data:
            msg = data.get("message", {})
            info["type"] = msg.get("type", "")
            info["title"] = (msg.get("title") or [""])[0][:150]
            info["updated_by"] = msg.get("updated-by") or []
            info["update_to"] = msg.get("update-to") or []
        cr_retry[r["doi"]] = info
        print("CR RETRY:", r["doi"], st, info.get("type"), "updated_by:", len(info.get("updated_by", [])), "update_to:", len(info.get("update_to", [])), flush=True)
        time.sleep(0.3)

# 2. Check the 3 CR=404 DOIs via old_pmid PubMed XML
old_404 = [r for r in res if r["cr_status"] == 404]
pm_404 = {}
pmids_404 = [r["old_pmid"] for r in old_404 if r["old_pmid"].isdigit()]
if pmids_404:
    st, xml_txt = get_text(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(pmids_404)}&retmode=xml&tool=adv18&email=integrity.audit.adv18@gmail.com")
    if st == 200 and xml_txt:
        root = ET.fromstring(xml_txt)
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//MedlineCitation/PMID") or ""
            doi = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                if aid.attrib.get("IdType") == "doi" and aid.text:
                    doi = aid.text.strip().lower()
            title = "".join((art.find(".//Article/ArticleTitle")).itertext()).strip()
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            cc = [{"ref_type": c.attrib.get("RefType",""), "ref_src": c.findtext("RefSource") or "", "ref_pmid": c.findtext("PMID") or ""} for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections")]
            pm_404[pmid] = {"real_doi": doi, "title": title[:160], "pub_types": pub_types, "cc": cc}
            print("404 REAL DOI:", pmid, "->", doi, "|", pub_types, "|", title[:90], flush=True)

# 3. Full affiliation dump check for all 8 non-mainland flagged papers
nm_rows = [r for r in res if r["non_mainland_flag"] in ("NON_MAINLAND_FOREIGN_ONLY", "NON_MAINLAND_HK_TW_MO_ONLY")]
nm_check = {}
nm_pmids = [r["verified_pmid"] for r in nm_rows if r["verified_pmid"].isdigit()]
full_affs = {}
if nm_pmids:
    st, xml_txt = get_text(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(nm_pmids)}&retmode=xml&tool=adv18&email=integrity.audit.adv18@gmail.com")
    if st == 200 and xml_txt:
        root = ET.fromstring(xml_txt)
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//MedlineCitation/PMID") or ""
            affs = [a.text.strip() for a in art.findall(".//AuthorList/Author/AffiliationInfo/Affiliation") if a.text]
            full_affs[pmid] = affs

for r in nm_rows:
    pmid = r["verified_pmid"]
    affs = full_affs.get(pmid, [])
    # Also check Crossref full affs just in case
    if not affs:
        enc = urllib.parse.quote(r["doi"], safe="")
        st, data = get_json(f"https://api.crossref.org/works/{enc}?mailto=integrity.audit.adv18@gmail.com")
        if st == 200 and data:
            for a in (data.get("message", {}).get("author") or []):
                for af in (a.get("affiliation") or []):
                    if af.get("name"):
                        affs.append(af["name"].strip())
    has_china_word = [a for a in affs if re.search(r"china|beijing|shanghai|guangzhou|shenzhen|wuhan|chengdu|hangzhou|nanjing|tianjin|chongqing|xi'?an|changsha|hefei|harbin|suzhou|tsinghua|peking|fudan|zhejiang|sichuan|hubei|guangdong|jiangsu|shandong|cas\b|academy of sciences", a, re.I)]
    nm_check[r["doi"]] = {
        "pmid": pmid,
        "journal": r["journal"],
        "n_affs": len(affs),
        "china_hits": has_china_word[:5],
        "first_2_affs": affs[:2],
        "title": r["title"][:120],
    }
    print(f"NM CHECK: {r['doi']} | n_affs={len(affs)} | china_hits={len(has_china_word)} | {r['journal']} | {r['title'][:70]}", flush=True)
    if has_china_word:
        print("  CHINA HIT:", has_china_word[0][:140], flush=True)

# 4. Verify the 4 STILL_BLANK titles/dates
for r in res:
    if r["pmid_status"] == "STILL_BLANK":
        print("STILL_BLANK:", r["doi"], "| CR=", r["cr_status"], "| year=", r["pub_year"], "|", r["title"][:100], flush=True)

# 5. Also verify the 1 PURGE_NOTICE_DOI Crossref update-to (original paper DOI)
for r in res:
    if r["is_notice_doi"]:
        print("NOTICE DOI:", r["doi"], "| update_to=", r.get("cr_update_to"), "| verified_pmid=", r["verified_pmid"], flush=True)

with open("/tmp/adv18_full_hygiene/adv18_surgical.json", "w", encoding="utf-8") as f:
    json.dump({"cr_retry": cr_retry, "pm_404": pm_404, "nm_check": nm_check}, f, ensure_ascii=False, indent=2)
print("SAVED /tmp/adv18_full_hygiene/adv18_surgical.json", flush=True)
