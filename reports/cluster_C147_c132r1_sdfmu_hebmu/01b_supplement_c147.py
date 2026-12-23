#!/usr/bin/env python3
"""
Cluster C147 Supplement Harvester:
1. Recovers A2 (Qingxun Hu*, SHU) & A3 (Chen Wang*/Ya-Qian Lan*, NNU/SCNU) if missing from manifest.json.
2. For ALL 10.1038/* papers in C147 (and any paper with n_excel==0), fetches the exact
   official OA article HTML page (nature.com/articles/...) or Springer Nature MOESM .xlsx/.zip
   links directly so we get near-100% Source Data Excel coverage (including .zip/.rar bundles!).
3. Unpacks all .zip/.rar/.7z archives recursively and updates ~/audit_C147/meta/manifest.json.
"""
import json
import re
import subprocess
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import xml.etree.ElementTree as ET
import requests

BASE = Path.home() / "audit_C147"
XML_DIR = BASE / "xml"
DL_DIR = BASE / "downloads"
UNPACK_DIR = BASE / "unpacked"
META_DIR = BASE / "meta"
MANIFEST_PATH = META_DIR / "manifest.json"

EXCL = json.loads((BASE / "c147_exclusion.json").read_text(encoding="utf-8"))
EXCL_DOIS = set(x.lower().strip() for x in EXCL["dois"])
EXCL_PMIDS = set(str(x).strip() for x in EXCL["pmids"])
EXCL_PMCIDS = set(str(x).upper().strip() for x in EXCL["pmcids"])

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)

NCBI_ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
NCBI_EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
EXCEL_EXTS = (".xlsx", ".xls", ".xlsm")
ARCHIVE_EXTS = (".zip", ".rar", ".7z")

def safe_get(url, params=None, timeout=15, retries=2):
    for attempt in range(retries):
        try:
            r = SESSION.get(url, params=params, timeout=(6, timeout), allow_redirects=True)
            if r.status_code in (200, 404, 403, 401):
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
        except Exception:
            time.sleep(0.8)
    return None

def esearch_pmids(query, retmax=60):
    for attempt in range(3):
        r = safe_get(NCBI_ESEARCH, params={"db": "pubmed", "term": query, "retmax": retmax, "retmode": "json", "sort": "pub+date"}, timeout=20)
        if r and r.status_code == 200:
            return r.json().get("esearchresult", {}).get("idlist", [])
        time.sleep(2.0 * (attempt + 1))
    return []

def efetch_pubmed_records(pmids):
    records = []
    for i in range(0, len(pmids), 30):
        chunk = pmids[i:i+30]
        r = safe_get(NCBI_EFETCH, params={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}, timeout=30, retries=3)
        if not r or r.status_code != 200:
            continue
        try:
            root = ET.fromstring(r.content)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title_el = art.find(".//ArticleTitle")
            title = "".join(title_el.itertext()).strip() if title_el is not None else ""
            journal = (art.findtext(".//Journal/Title") or art.findtext(".//MedlineJournalInfo/MedlineTA") or "").strip()
            pub_year = (art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//ArticleDate/Year") or "").strip()
            if not pub_year:
                md = art.findtext(".//JournalIssue/PubDate/MedlineDate") or ""
                m = re.search(r"(19|20)\d{2}", md)
                if m: pub_year = m.group(0)
            pmcid, doi = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                idtype = aid.attrib.get("IdType", "").lower()
                txt = (aid.text or "").strip()
                if idtype == "pmc" and txt:
                    pmcid = txt.upper() if txt.upper().startswith("PMC") else "PMC" + txt
                elif idtype == "doi" and txt:
                    doi = txt.lower()
            pub_types = [pt.text.strip().lower() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            is_retracted = any("retracted publication" in pt or "retraction of publication" in pt for pt in pub_types)
            is_erratum = any("published erratum" in pt for pt in pub_types)
            if any(pt in ("review", "editorial", "comment", "letter") for pt in pub_types) and not is_retracted:
                continue
            comments_corr = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                ref_type = cc.attrib.get("RefType", "")
                if ref_type in ("RetractionIn", "ErratumIn", "ExpressionOfConcernIn", "PartialRetractionIn"):
                    comments_corr.append(f"{ref_type}:{cc.findtext('RefSource') or ''}")
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                last = (au.findtext("LastName") or "").strip()
                fore = (au.findtext("ForeName") or "").strip()
                affs = [a.text.strip() for a in au.findall("AffiliationInfo/Affiliation") if a.text]
                authors.append({"last": last, "fore": fore, "affs": affs})
            if not authors:
                continue
            grants = [(gr.findtext("GrantID") or "").strip() for gr in art.findall(".//GrantList/Grant") if (gr.findtext("GrantID") or "").strip()]
            records.append({
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "title": title, "journal": journal, "pub_year": pub_year,
                "is_retracted": is_retracted, "is_erratum": is_erratum, "comments_corr": comments_corr,
                "authors": authors,
                "first_author": f"{authors[0]['fore']} {authors[0]['last']}".strip(),
                "last_author": f"{authors[-1]['fore']} {authors[-1]['last']}".strip(),
                "last_aff": " | ".join(authors[-1]["affs"])[:500],
                "all_affs": " || ".join(" | ".join(a["affs"]) for a in authors),
                "grants": grants[:10],
            })
        time.sleep(0.7)
    return records

def is_excluded(rec):
    if rec["pmid"] in EXCL_PMIDS: return True
    if rec["pmcid"] and rec["pmcid"].upper() in EXCL_PMCIDS: return True
    if rec["doi"] and rec["doi"].lower() in EXCL_DOIS: return True
    if rec["is_retracted"] or rec["is_erratum"]: return True
    if any(c.startswith("RetractionIn:") for c in rec["comments_corr"]): return True
    return False

def fore_matches(fore, variants):
    f = re.sub(r"[^a-z]", "", fore.lower())
    return any(f == re.sub(r"[^a-z]", "", v.lower()) for v in variants)

def match_author_role(rec, target_last, target_fore_variants, aff_kw):
    last_l = target_last.lower()
    for idx, au in enumerate(rec["authors"]):
        if au["last"].lower() == last_l and fore_matches(au["fore"], target_fore_variants):
            aff_txt = (" ".join(au["affs"]) + " " + rec["all_affs"]).lower()
            if not aff_kw or any(k.lower() in aff_txt for k in aff_kw):
                if idx == len(rec["authors"]) - 1:
                    return "last_author"
                elif idx >= max(1, len(rec["authors"]) - 3):
                    return "senior_coauthor"
                else:
                    return "coauthor"
    return None

def is_valid_file(path):
    if not path.exists() or path.stat().st_size < 200:
        return False
    magic = path.read_bytes()[:8]
    return magic.startswith((b"PK\x03\x04", b"\xd0\xcf\x11\xe0", b"Rar!", b"7z\xbc\xaf\x27\x1c"))

def unpack_recursive(archive_path, out_dir, depth=0):
    extracted = []
    if depth > 2: return extracted
    out_dir.mkdir(parents=True, exist_ok=True)
    nl = archive_path.name.lower()
    try:
        if nl.endswith(".zip"):
            with zipfile.ZipFile(archive_path, "r") as zf:
                zf.extractall(out_dir)
        else:
            subprocess.run(["7z", "x", "-y", f"-o{out_dir}", str(archive_path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
    except Exception:
        try:
            subprocess.run(["7z", "x", "-y", f"-o{out_dir}", str(archive_path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
        except Exception:
            return extracted
    for p in out_dir.rglob("*"):
        if not p.is_file(): continue
        pl = p.name.lower()
        if pl.startswith("~$") or "__macosx" in str(p).lower(): continue
        if pl.endswith(EXCEL_EXTS) and is_valid_file(p):
            extracted.append(str(p))
        elif pl.endswith(ARCHIVE_EXTS) and p != archive_path:
            extracted.extend(unpack_recursive(p, p.parent / (p.stem + "_u"), depth + 1))
    return extracted

def nature_html_moesm_links(doi):
    """Fetch exact static-content.springer.com ESM links (.xlsx/.xls/.zip/.rar) from nature.com OA page."""
    if not doi or not doi.startswith("10.1038/"):
        return []
    slug = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{slug}"
    r = safe_get(url, timeout=15, retries=1)
    if not r or r.status_code != 200:
        return []
    html = r.text
    found = re.findall(r'https://static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip|rar|7z)', html, re.I)
    # Also relative protocol URLs
    rel = re.findall(r'//static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip|rar|7z)', html, re.I)
    all_u = []
    seen = set()
    for u in found + ["https:" + x for x in rel]:
        if u not in seen:
            seen.add(u)
            fname = u.split("/")[-1].split("?")[0]
            all_u.append((fname, u))
    return all_u

def enrich_paper(rec):
    pmcid = rec.get("pmcid", "")
    tag = pmcid or f"PMID{rec['pmid']}"
    xml_path = XML_DIR / f"{tag}.xml"
    p_dl = DL_DIR / tag
    p_un = UNPACK_DIR / tag
    p_dl.mkdir(parents=True, exist_ok=True)

    # Fetch XML if missing
    if pmcid and (not xml_path.exists() or xml_path.stat().st_size < 1000):
        r = safe_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}", timeout=18, retries=2)
        if r and r.status_code == 200 and len(r.content) > 1000 and b"<article" in r.content[:4000]:
            xml_path.write_bytes(r.content)
            rec["has_xml"] = True
            rec["xml_path"] = str(xml_path)
    elif xml_path.exists() and xml_path.stat().st_size > 1000:
        rec["has_xml"] = True
        rec["xml_path"] = str(xml_path)
    else:
        rec.setdefault("has_xml", False)
        rec.setdefault("xml_path", "")

    downloaded = list(rec.get("downloaded_files", []))
    seen_fnames = set(Path(x).name for x in downloaded)

    # Exact Nature OA HTML scraping for all 10.1038/* papers that have 0 excel files so far
    if rec.get("doi", "").startswith("10.1038/") and rec.get("n_excel", 0) == 0:
        links = nature_html_moesm_links(rec["doi"])
        for fname, url in links:
            safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", fname)[:120]
            if safe_name in seen_fnames:
                continue
            dest = p_dl / safe_name
            if dest.exists() and is_valid_file(dest):
                downloaded.append(str(dest))
                seen_fnames.add(safe_name)
                continue
            r = safe_get(url, timeout=25, retries=2)
            if r and r.status_code == 200 and len(r.content) > 200:
                dest.write_bytes(r.content)
                if is_valid_file(dest):
                    downloaded.append(str(dest))
                    seen_fnames.add(safe_name)
                else:
                    dest.unlink(missing_ok=True)

    # Rebuild excel list including unpacked archives
    excel_files = []
    for fp in sorted(set(downloaded)):
        p = Path(fp)
        if not p.exists(): continue
        pl = p.name.lower()
        if pl.endswith(EXCEL_EXTS) and is_valid_file(p):
            excel_files.append(str(p))
        elif pl.endswith(ARCHIVE_EXTS) and is_valid_file(p):
            excel_files.extend(unpack_recursive(p, p_un / p.stem))

    rec["downloaded_files"] = sorted(set(downloaded))
    rec["excel_files"] = sorted(set(excel_files))
    rec["n_excel"] = len(rec["excel_files"])
    return rec

def main():
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        papers = manifest["papers"]
    else:
        papers = []

    present_hubs = set(p["hub_id"] for p in papers)
    seen_pmids = set(p["pmid"] for p in papers)

    OA_EXCEL_JOURNALS = (
        '("Nature communications"[Journal] OR "Communications biology"[Journal] '
        'OR "Nature metabolism"[Journal] OR "Nature aging"[Journal] '
        'OR "Scientific reports"[Journal] OR "Cell death & disease"[Journal] '
        'OR "Cell reports"[Journal] OR "PLoS biology"[Journal] '
        'OR "eLife"[Journal] OR "Science advances"[Journal] '
        'OR "Signal transduction and targeted therapy"[Journal] '
        'OR "Nature cell biology"[Journal] OR "Nature medicine"[Journal])'
    )

    def add_hub(hid, query, retmax, fn):
        if hid in present_hubs:
            return
        recs = efetch_pubmed_records(esearch_pmids(query, retmax=retmax))
        added = 0
        for r in recs:
            if is_excluded(r) or r["pmid"] in seen_pmids or not r["pmcid"]:
                continue
            item = fn(r)
            if item is not None:
                papers.append(item)
                seen_pmids.add(item["pmid"])
                added += 1
        print(f"Selected {hid}: found={len(recs)} added={added}", flush=True)
        time.sleep(1.0)

    def _a1(r):
        if re.search(r"shengxi\s+wu", " ".join(f"{a['fore']} {a['last']}" for a in r["authors"]), re.I): return None
        if re.search(r"fourth military medical|air force medical", r["all_affs"], re.I): return None
        role = match_author_role(r, "Zhang", ["Guilian", "Gui-Lian", "Gui Lian"], ["xi'an jiaotong", "xian jiaotong", "zhgl_2006", "second affiliated"])
        if role in ("last_author", "senior_coauthor"):
            r.update({"hub_id":"C147_A1_XJTU2_GuilianZhang","stratum":"Ring1_C132_H01_XJTU2","pi_name":"Guilian Zhang","institution":"Second Affiliated Hospital of Xi'an Jiaotong University","author_role":role})
            return r
        return None
    add_hub("C147_A1_XJTU2_GuilianZhang", '(Zhang, Guilian[Author]) AND ("Xi\'an Jiaotong"[Affiliation] OR "Second Affiliated Hospital"[Affiliation] OR "zhgl_2006"[Affiliation]) AND 2016:2026[DP]', 60, _a1)

    def _a4(r):
        r_xs = match_author_role(r, "Sun", ["Xiaoman", "Xiao-Man"], ["nanjing normal"])
        r_hh = match_author_role(r, "Huang", ["He"], ["nanjing normal"])
        if r_xs in ("last_author", "senior_coauthor"): pi, role = "Xiaoman Sun", r_xs
        elif r_hh in ("last_author", "senior_coauthor"): pi, role = "He Huang", r_hh
        elif r_xs == "coauthor": pi, role = "Xiaoman Sun", r_xs
        else: return None
        r.update({"hub_id":"C147_A4_NNU_XiaomanSun_HeHuang","stratum":"Ring1_C132_H05_NNU","pi_name":pi,"institution":"Nanjing Normal University","author_role":role})
        return r
    add_hub("C147_A4_NNU_XiaomanSun_HeHuang", '((Sun, Xiaoman[Author] OR Huang, He[Author]) AND "Nanjing Normal University"[Affiliation]) AND 2021:2026[DP]', 60, _a4)

    def _a5(r):
        role = match_author_role(r, "Zhou", ["Yu"], ["qingdao university", "health and rehabilitation", "yuzhou@uhrs"])
        if role in ("last_author", "senior_coauthor"):
            r.update({"hub_id":"C147_A5_QDU_YuZhou","stratum":"Ring1_C132_H02_QDU","pi_name":"Yu Zhou","institution":"Qingdao University / UHRS","author_role":role})
            return r
        return None
    add_hub("C147_A5_QDU_YuZhou", '(Zhou, Yu[Author]) AND ("Qingdao University"[Affiliation] OR "University of Health and Rehabilitation Sciences"[Affiliation] OR "yuzhou@uhrs.edu.cn"[Affiliation]) AND 2018:2026[DP]', 60, _a5)

    for hid, strat, inst, kw in [
        ("C147_B1_SDFMU_Ring3", "Ring3_Baseline_SDFMU", "Shandong First Medical University", r"shandong first medical university|sdfmu"),
        ("C147_B2_HEBMU_Ring3", "Ring3_Baseline_HEBMU", "Hebei Medical University", r"hebei medical university|hebmu"),
    ]:
        if hid not in present_hubs:
            q = f'("{inst}"[Affiliation]) AND {OA_EXCEL_JOURNALS} AND 2021:2026[DP]'
            recs = efetch_pubmed_records(esearch_pmids(q, retmax=120))
            seen_pis = set()
            added = 0
            for r in recs:
                if is_excluded(r) or r["pmid"] in seen_pmids or not r["pmcid"]: continue
                if not re.search(kw, r["last_aff"], re.I): continue
                pk = re.sub(r"\s+", " ", r["last_author"].lower()).strip()
                if not pk or pk in seen_pis: continue
                seen_pis.add(pk)
                r.update({"hub_id":hid,"stratum":strat,"pi_name":r["last_author"],"institution":inst,"author_role":"last_author"})
                papers.append(r); seen_pmids.add(r["pmid"]); added += 1
                if added >= 20: break
            print(f"Selected {hid}: found={len(recs)} added={added}", flush=True)
            time.sleep(1.0)

    # Cap A4/A5 to 18 each if needed
    trimmed = []
    counts = {}
    for p in papers:
        h = p["hub_id"]
        cap = 20 if h.startswith("C147_B") else 18
        if counts.get(h, 0) < cap:
            trimmed.append(p)
            counts[h] = counts.get(h, 0) + 1
    papers = trimmed

    # Recover A2 Qingxun Hu*
    if "C147_A2_SHU_QingxunHu" not in present_hubs:
        q_a2 = '(Hu, Qingxun[Author]) AND ("Shanghai University"[Affiliation] OR "qingxh@shu.edu.cn"[Affiliation] OR "Fudan"[Affiliation] OR "Shanghai"[Affiliation]) AND 2018:2026[DP]'
        recs = efetch_pubmed_records(esearch_pmids(q_a2, retmax=50))
        added = 0
        for r in recs:
            if is_excluded(r) or r["pmid"] in seen_pmids or not r["pmcid"]: continue
            role = match_author_role(r, "Hu", ["Qingxun", "Qing-Xun"], ["shanghai university", "qingxh@shu", "shu.edu.cn", "shanghai"])
            if role:
                r["hub_id"] = "C147_A2_SHU_QingxunHu"
                r["stratum"] = "Ring1_C132_H03_SHU"
                r["pi_name"] = "Qingxun Hu"
                r["institution"] = "Shanghai University"
                r["author_role"] = role
                papers.append(r)
                seen_pmids.add(r["pmid"])
                added += 1
        print(f"Recovered A2 Qingxun Hu*: {added} papers", flush=True)

    # Recover A3 Chen Wang* / Ya-Qian Lan*
    if "C147_A3_NNU_ChenWang_YaQianLan" not in present_hubs:
        q_a3 = '((Wang, Chen[Author] AND "Nanjing Normal University"[Affiliation]) OR (Lan, Ya-Qian[Author] AND ("Nanjing Normal University"[Affiliation] OR "South China Normal University"[Affiliation]))) AND ("Nature communications"[Journal] OR "Nature"[Journal] OR "Science advances"[Journal] OR "Communications"[Journal] OR "Scientific reports"[Journal]) AND 2021:2026[DP]'
        recs = efetch_pubmed_records(esearch_pmids(q_a3, retmax=60))
        added = 0
        for r in recs:
            if is_excluded(r) or r["pmid"] in seen_pmids or not r["pmcid"]: continue
            r_cw = match_author_role(r, "Wang", ["Chen"], ["nanjing normal"])
            r_yl = match_author_role(r, "Lan", ["Ya-Qian", "Yaqian", "Ya Qian"], ["nanjing normal", "south china normal"])
            if r_cw in ("last_author", "senior_coauthor"):
                pi, role = "Chen Wang", r_cw
            elif r_yl in ("last_author", "senior_coauthor"):
                pi, role = "Ya-Qian Lan", r_yl
            else:
                continue
            r["hub_id"] = "C147_A3_NNU_ChenWang_YaQianLan"
            r["stratum"] = "Ring1_C132_H04_NNU_SCNU"
            r["pi_name"] = pi
            r["institution"] = "Nanjing Normal University / South China Normal University"
            r["author_role"] = role
            papers.append(r)
            seen_pmids.add(r["pmid"])
            added += 1
            if added >= 15: break
        print(f"Recovered A3 Chen Wang*/Ya-Qian Lan*: {added} papers", flush=True)

    print(f"Enriching {len(papers)} total papers via Nature OA HTML + .zip/.rar unpacking...", flush=True)
    enriched = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(enrich_paper, p): p for p in papers}
        done = 0
        for fut in as_completed(futs):
            done += 1
            try:
                enriched.append(fut.result())
            except Exception as e:
                print(f"  enrich ERR: {e}", flush=True)
            if done % 20 == 0 or done == len(papers):
                print(f"  enrich {done}/{len(papers)} | xml={sum(1 for x in enriched if x.get('has_xml'))} | with_excel={sum(1 for x in enriched if x.get('n_excel',0)>0)} | total_excel={sum(x.get('n_excel',0) for x in enriched)}", flush=True)

    # Assert zero overlap against exclusion set
    doi_ov = sum(1 for x in enriched if x.get("doi","").lower() in EXCL_DOIS)
    pmid_ov = sum(1 for x in enriched if x.get("pmid","") in EXCL_PMIDS)
    assert doi_ov == 0 and pmid_ov == 0, f"Overlap detected! doi={doi_ov} pmid={pmid_ov}"

    manifest = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "exclusion_counts": {k: len(v) for k, v in EXCL.items()},
        "doi_overlap": doi_ov,
        "pmid_overlap": pmid_ov,
        "total_papers": len(enriched),
        "papers_with_xml": sum(1 for x in enriched if x.get("has_xml")),
        "papers_with_excel": sum(1 for x in enriched if x.get("n_excel", 0) > 0),
        "total_excel_files": sum(x.get("n_excel", 0) for x in enriched),
        "papers": enriched,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"DONE: papers={manifest['total_papers']} xml={manifest['papers_with_xml']} with_excel={manifest['papers_with_excel']} total_excel={manifest['total_excel_files']} doi_ov={doi_ov} pmid_ov={pmid_ov}", flush=True)

if __name__ == "__main__":
    main()
