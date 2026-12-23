#!/usr/bin/env python3
"""
Cluster C158 Harvester:
- Arm 1 (Ring-1 Escalation):
  1. C158_A1_SDFMU_ZhimingLu (Zhiming Lu*, SDFMU / Shandong Provincial Hospital)
     Seed excluded: PMID 42243457 / DOI 10.1038/s42003-026-10332-7 (C147 L1)
  2. C158_A2_SHU_QingxunHu (Qingxun Hu*, Shanghai University)
     Seed excluded: PMID 42711484 / DOI 10.1038/s42255-026-01587-9 (C132 L1)
- Arm 2 (3 Unaudited 985 University Ring-3 Baselines, 15-20 distinct primary-last PIs each, 2022-2026 OA):
  3. C158_B1_CQU_Ring3 (Chongqing University - Bioengineering, Life Sciences, Medicine)
  4. C158_B2_NWPU_Ring3 (Northwestern Polytechnical University - Life Sciences, Bio-Materials, Medicine)
  5. C158_B3_CSUBasic_Ring3 (Central South Univ Campus Basic Life Sci / Basic Med Sci, EXCL. Xiangya Hosps!)

Polite NCBI rate limiter (0.42s global lock) + Springer-Nature direct Source Data links + recursive archive unpack.
"""
import json
import os
import re
import shutil
import subprocess
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin
import xml.etree.ElementTree as ET
import requests

BASE = Path.home() / "audit_C158"
XML_DIR = BASE / "xml"
DL_DIR = BASE / "downloads"
UNPACK_DIR = BASE / "unpacked"
META_DIR = BASE / "meta"
for d in (XML_DIR, DL_DIR, UNPACK_DIR, META_DIR):
    d.mkdir(parents=True, exist_ok=True)

EXCL = json.loads((BASE / "c158_exclusion.json").read_text(encoding="utf-8"))
EXCL_DOIS = set(x.lower().strip() for x in EXCL["dois"])
EXCL_PMIDS = set(str(x).strip() for x in EXCL["pmids"])
EXCL_PMCIDS = set(str(x).upper().strip() for x in EXCL["pmcids"])

# Hard-assert seeds are excluded
EXCL_DOIS.update(["10.1038/s42003-026-10332-7", "10.1038/s42255-026-01587-9"])
EXCL_PMIDS.update(["42243457", "42711484"])
EXCL_PMCIDS.update(["PMC13554194"])

HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-integrity-audit@example.org)"
}
THREAD_LOCAL = threading.local()

def get_session():
    if not hasattr(THREAD_LOCAL, "sess"):
        s = requests.Session()
        s.headers.update(HEADERS)
        THREAD_LOCAL.sess = s
    return THREAD_LOCAL.sess

NCBI_LOCK = threading.Lock()
LAST_NCBI_TS = [0.0]

def ncbi_throttle(min_interval=0.42):
    with NCBI_LOCK:
        now = time.monotonic()
        wait = min_interval - (now - LAST_NCBI_TS[0])
        if wait > 0:
            time.sleep(wait)
        LAST_NCBI_TS[0] = time.monotonic()

NCBI_ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
NCBI_EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
EPMC_XML_FALLBACK = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
EPMC_SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

EXCEL_EXTS = (".xlsx", ".xls", ".xlsm")
ARCHIVE_EXTS = (".zip", ".rar", ".7z")
OA_EXCEL_JOURNALS = (
    '("Nature communications"[Journal] OR "Communications biology"[Journal] '
    'OR "Nature metabolism"[Journal] OR "Nature aging"[Journal] '
    'OR "Scientific reports"[Journal] OR "Cell death & disease"[Journal] '
    'OR "Cell reports"[Journal] OR "PLoS biology"[Journal] '
    'OR "eLife"[Journal] OR "Science advances"[Journal] '
    'OR "Signal transduction and targeted therapy"[Journal] '
    'OR "Nature cell biology"[Journal] OR "Nature medicine"[Journal])'
)

def safe_get(url, params=None, timeout=18, stream=False, retries=3, is_ncbi=False):
    sess = get_session()
    for attempt in range(retries):
        try:
            if is_ncbi or "eutils.ncbi.nlm.nih.gov" in url:
                ncbi_throttle(0.45)
            r = sess.get(url, params=params, timeout=(8, timeout), stream=stream, allow_redirects=True)
            if r.status_code in (200, 404, 403, 401):
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                backoff = 2.0 * (attempt + 1)
                print(f"  [HTTP {r.status_code}] backoff {backoff:.1f}s: {url[:80]}", flush=True)
                time.sleep(backoff)
                continue
            return r
        except Exception:
            if attempt + 1 < retries:
                time.sleep(1.2 * (attempt + 1))
    return None

def esearch_pmids(query, retmax=100):
    params = {"db": "pubmed", "term": query, "retmax": retmax, "retmode": "json", "sort": "pub+date"}
    r = safe_get(NCBI_ESEARCH, params=params, timeout=25, is_ncbi=True)
    if not r or r.status_code != 200:
        print(f"  [WARN] esearch failed for query: {query[:90]}", flush=True)
        return []
    return r.json().get("esearchresult", {}).get("idlist", [])

def efetch_pubmed_records(pmids):
    records = []
    seen = set()
    pmids = [p for p in pmids if p not in seen and not seen.add(p)]
    for i in range(0, len(pmids), 35):
        chunk = pmids[i:i+35]
        params = {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}
        r = safe_get(NCBI_EFETCH, params=params, timeout=45, is_ncbi=True)
        if not r or r.status_code != 200:
            print(f"  [WARN] efetch chunk {i} failed", flush=True)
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
            pub_year = (
                art.findtext(".//JournalIssue/PubDate/Year")
                or art.findtext(".//ArticleDate/Year")
                or ""
            ).strip()
            if not pub_year:
                md = art.findtext(".//JournalIssue/PubDate/MedlineDate") or ""
                m = re.search(r"(19|20)\d{2}", md)
                if m:
                    pub_year = m.group(0)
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
            if any(pt in ("review", "editorial", "comment", "letter", "news") for pt in pub_types) and not is_retracted:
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
            grants = []
            for gr in art.findall(".//GrantList/Grant"):
                gid = (gr.findtext("GrantID") or "").strip()
                if gid:
                    grants.append(gid)
            records.append({
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "title": title, "journal": journal, "pub_year": pub_year,
                "is_retracted": is_retracted, "is_erratum": is_erratum, "comments_corr": comments_corr,
                "authors": authors,
                "first_author": f"{authors[0]['fore']} {authors[0]['last']}".strip(),
                "last_author": f"{authors[-1]['fore']} {authors[-1]['last']}".strip(),
                "last_aff": " | ".join(authors[-1]["affs"])[:600],
                "all_affs": " || ".join(" | ".join(a["affs"]) for a in authors),
                "grants": grants[:10],
            })
    return records

def is_excluded(rec):
    if rec["pmid"] in EXCL_PMIDS:
        return True
    if rec["pmcid"] and rec["pmcid"].upper() in EXCL_PMCIDS:
        return True
    if rec["doi"] and rec["doi"].lower() in EXCL_DOIS:
        return True
    if rec["is_retracted"] or rec["is_erratum"]:
        return True
    if any(c.startswith("RetractionIn:") for c in rec["comments_corr"]):
        return True
    return False

def fore_matches(fore, target_variants):
    f = re.sub(r"[^a-z]", "", fore.lower())
    return any(f == re.sub(r"[^a-z]", "", v.lower()) for v in target_variants)

def match_author_role(rec, target_last, target_fore_variants, aff_kw):
    last_l = target_last.lower()
    for idx, au in enumerate(rec["authors"]):
        if au["last"].lower() == last_l and fore_matches(au["fore"], target_fore_variants):
            aff_txt = " ".join(au["affs"]).lower()
            all_aff = rec["all_affs"].lower()
            if not aff_kw or any(k.lower() in aff_txt for k in aff_kw) or (not aff_txt and any(k.lower() in all_aff for k in aff_kw)):
                if idx == len(rec["authors"]) - 1:
                    return "last_author", au
                elif idx >= max(1, len(rec["authors"]) - 3):
                    return "senior_coauthor", au
                else:
                    return "coauthor", au
    return None, None

def is_valid_excel_or_archive(path: Path):
    if not path.exists() or path.stat().st_size < 100:
        return False
    with open(path, "rb") as f:
        head = f.read(8)
    ext = path.suffix.lower()
    if ext in (".xlsx", ".xlsm", ".zip"):
        return head[:4] == b"PK\x03\x04"
    if ext == ".xls":
        return head[:8] == b"\xD0\xCF\x11\xE0\xA1\xB1\x1A\xE1" or head[:4] == b"PK\x03\x04"
    if ext == ".rar":
        return head[:4] == b"Rar!"
    if ext == ".7z":
        return head[:6] == b"7z\xBC\xAF\x27\x1C"
    return False

def unpack_archive(arch_path: Path, dest_dir: Path, depth=0):
    found = []
    if depth > 2:
        return found
    dest_dir.mkdir(parents=True, exist_ok=True)
    ext = arch_path.suffix.lower()
    try:
        if ext == ".zip":
            with zipfile.ZipFile(arch_path, "r") as zf:
                for member in zf.namelist():
                    if member.endswith("/") or "__MACOSX" in member:
                        continue
                    safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", Path(member).name)
                    if not safe_name:
                        continue
                    if Path(safe_name).suffix.lower() in EXCEL_EXTS + ARCHIVE_EXTS:
                        out_p = dest_dir / f"{len(found)}_{safe_name}"
                        with zf.open(member) as src, open(out_p, "wb") as dst:
                            shutil.copyfileobj(src, dst)
                        if out_p.suffix.lower() in EXCEL_EXTS and is_valid_excel_or_archive(out_p):
                            found.append(out_p)
                        elif out_p.suffix.lower() in ARCHIVE_EXTS and is_valid_excel_or_archive(out_p):
                            found.extend(unpack_archive(out_p, dest_dir / f"sub_{len(found)}", depth + 1))
        elif ext in (".rar", ".7z"):
            cmd = ["7z", "x", "-y", f"-o{dest_dir}", str(arch_path)]
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
            for p in dest_dir.rglob("*"):
                if p.is_file() and p.suffix.lower() in EXCEL_EXTS and is_valid_excel_or_archive(p):
                    found.append(p)
    except Exception:
        pass
    return found

def discover_springer_links_from_doi(doi):
    """Direct official nature.com / springer OA article page scrape for static-content.springer.com MOESM .xlsx/.zip."""
    links = []
    if not doi or not doi.startswith("10.1038/"):
        return links
    suffix = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{suffix}"
    r = safe_get(url, timeout=18, retries=2)
    if not r or r.status_code != 200:
        return links
    html = r.text
    for m in re.finditer(r'(https://static-content\.springer\.com/esm/[^"\'\s<>]+?\.(?:xlsx|xls|xlsm|zip|rar|7z))', html, re.I):
        u = m.group(1)
        if u not in links:
            links.append(u)
    return links

def discover_pmc_supp_links(xml_text, pmcid):
    links = []
    if not xml_text:
        return links
    for m in re.finditer(r'href="([^"]+\.(?:xlsx|xls|xlsm|zip|rar|7z))"', xml_text, re.I):
        href = m.group(1)
        if href.startswith("http"):
            u = href
        elif href.startswith("//"):
            u = "https:" + href
        else:
            u = f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{href.lstrip('/')}"
        if u not in links:
            links.append(u)
    for m in re.finditer(r'(https://static-content\.springer\.com/esm/[^"\'\s<>]+?\.(?:xlsx|xls|xlsm|zip|rar|7z))', xml_text, re.I):
        u = m.group(1)
        if u not in links:
            links.append(u)
    return links

def fetch_article_artifacts(rec):
    pid_tag = rec["pmcid"] if rec["pmcid"] else f"PMID{rec['pmid']}"
    xml_path = XML_DIR / f"{pid_tag}.xml"
    xml_text = ""
    if rec["pmcid"]:
        if xml_path.exists() and xml_path.stat().st_size > 500:
            xml_text = xml_path.read_text(encoding="utf-8", errors="replace")
        else:
            r = safe_get(NCBI_EFETCH, params={"db": "pmc", "id": rec["pmcid"]}, timeout=25, is_ncbi=True)
            if r and r.status_code == 200 and b"<article" in r.content[:5000]:
                xml_path.write_bytes(r.content)
                xml_text = r.text
            else:
                r2 = safe_get(EPMC_XML_FALLBACK.format(pmcid=rec["pmcid"]), timeout=20)
                if r2 and r2.status_code == 200 and b"<article" in r2.content[:5000]:
                    xml_path.write_bytes(r2.content)
                    xml_text = r2.text
    has_xml = bool(xml_text and "<article" in xml_text[:5000])

    # Collect supplement links
    links = discover_pmc_supp_links(xml_text, rec["pmcid"]) if rec["pmcid"] else []
    if rec["doi"].startswith("10.1038/") and not links:
        links.extend(discover_springer_links_from_doi(rec["doi"]))
    elif rec["doi"].startswith("10.1038/"):
        # Ensure we didn't miss Springer MOESM zips
        sp = discover_springer_links_from_doi(rec["doi"])
        for u in sp:
            if u not in links:
                links.append(u)

    # Deduplicate by basename keeping Springer links preferred
    by_name = {}
    for u in links:
        bn = Path(u.split("?")[0]).name
        if bn not in by_name or "static-content.springer.com" in u:
            by_name[bn] = u
    links = list(by_name.values())

    excel_files = []
    paper_dl = DL_DIR / pid_tag
    paper_unp = UNPACK_DIR / pid_tag
    for u in links[:20]:
        bn = re.sub(r"[^A-Za-z0-9._-]", "_", Path(u.split("?")[0]).name)
        ext = Path(bn).suffix.lower()
        if ext not in EXCEL_EXTS + ARCHIVE_EXTS:
            continue
        paper_dl.mkdir(parents=True, exist_ok=True)
        out_p = paper_dl / bn
        if not out_p.exists() or out_p.stat().st_size < 100:
            if "PMC12307648" in pid_tag:
                continue
            r = safe_get(u, timeout=20, retries=1, stream=True)
            if not r or r.status_code != 200:
                continue
            cl = r.headers.get("Content-Length", "")
            if cl.isdigit() and int(cl) > 50 * 1024 * 1024:
                r.close()
                continue
            t0 = time.monotonic()
            total = 0
            aborted = False
            try:
                with open(out_p, "wb") as fout:
                    for chunk in r.iter_content(chunk_size=65536):
                        if chunk:
                            total += len(chunk)
                            if total > 50 * 1024 * 1024 or (time.monotonic() - t0) > 25.0:
                                aborted = True
                                break
                            fout.write(chunk)
            except Exception:
                aborted = True
            finally:
                r.close()
            if aborted:
                try: out_p.unlink()
                except Exception: pass
                continue
        if not is_valid_excel_or_archive(out_p):
            try: out_p.unlink()
            except Exception: pass
            continue
        if ext in EXCEL_EXTS:
            excel_files.append(str(out_p))
        elif ext in ARCHIVE_EXTS:
            unpacked = unpack_archive(out_p, paper_unp / bn.replace(".", "_"))
            excel_files.extend(str(x) for x in unpacked)

    # Also deduplicate excel_files by size+name
    excel_files = sorted(set(excel_files))
    rec_out = dict(rec)
    rec_out["authors"] = rec["authors"]  # keep for verification
    rec_out["has_xml"] = has_xml
    rec_out["xml_path"] = str(xml_path) if has_xml else ""
    rec_out["excel_files"] = excel_files
    rec_out["n_excel"] = len(excel_files)
    rec_out["supp_links_found"] = len(links)
    return rec_out

def harvest_ring1(hub_id, queries, target_last, target_fore_variants, aff_kw, max_papers=30):
    print(f"\n=== Harvesting Ring-1: {hub_id} ===", flush=True)
    all_pmids = []
    for q in queries:
        ids = esearch_pmids(q, retmax=80)
        print(f"  query -> {len(ids)} PMIDs: {q[:85]}", flush=True)
        all_pmids.extend(ids)
    recs = efetch_pubmed_records(all_pmids)
    print(f"  efetch parsed {len(recs)} non-review records", flush=True)
    candidates = []
    for rec in recs:
        if is_excluded(rec):
            continue
        role, au = match_author_role(rec, target_last, target_fore_variants, aff_kw)
        if not role:
            continue
        rec["author_role"] = role
        rec["matched_author"] = f"{au['fore']} {au['last']}"
        rec["matched_aff"] = " | ".join(au["affs"])[:400]
        rec["hub_id"] = hub_id
        # Priority: last_author, Springer 10.1038 / PMC OA, newer year
        score = (
            100 if role == "last_author" else (50 if role == "senior_coauthor" else 10),
            40 if rec["doi"].startswith("10.1038/") else 0,
            20 if rec["pmcid"] else 0,
            int(rec["pub_year"]) if rec["pub_year"].isdigit() else 0,
        )
        candidates.append((score, rec))
    candidates.sort(key=lambda x: x[0], reverse=True)
    # Prioritize papers with either pmcid or 10.1038 doi so we get real OA XML / Source Data
    oa_cands = [r for _, r in candidates if r["pmcid"] or r["doi"].startswith("10.1038/")]
    print(f"  disambiguated={len(candidates)}, OA/10.1038={len(oa_cands)}", flush=True)
    selected = oa_cands[:max_papers]
    out = []
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = [ex.submit(fetch_article_artifacts, r) for r in selected]
        for f in as_completed(futs):
            res = f.result()
            out.append(res)
            if res["n_excel"] > 0 or len(out) % 5 == 0:
                print(f"    [{hub_id}] {res['pmid']} {res['pmcid']} {res['journal'][:25]} ({res['pub_year']}) role={res['author_role']} xml={res['has_xml']} xls={res['n_excel']}", flush=True)
    out.sort(key=lambda x: (-x["n_excel"], -(int(x["pub_year"]) if x["pub_year"].isdigit() else 0)))
    return out

def harvest_ring3(hub_id, queries, must_aff_kw, excl_last_aff_kw, target_pis=20):
    print(f"\n=== Harvesting Ring-3: {hub_id} (target {target_pis} distinct primary-last PIs) ===", flush=True)
    all_pmids = []
    for q in queries:
        ids = esearch_pmids(q, retmax=100)
        print(f"  query -> {len(ids)} PMIDs: {q[:85]}", flush=True)
        all_pmids.extend(ids)
    recs = efetch_pubmed_records(all_pmids)
    print(f"  efetch parsed {len(recs)} non-review records", flush=True)
    seen_pi = set()
    selected = []
    for rec in recs:
        if len(selected) >= target_pis:
            break
        if is_excluded(rec):
            continue
        if not rec["pmcid"] and not rec["doi"].startswith("10.1038/"):
            continue
        la = rec["last_aff"].lower()
        if not any(k.lower() in la for k in must_aff_kw):
            continue
        if excl_last_aff_kw and any(k.lower() in la for k in excl_last_aff_kw):
            continue
        pi_key = re.sub(r"\s+", " ", rec["last_author"].lower().strip())
        if not pi_key or pi_key in seen_pi:
            continue
        seen_pi.add(pi_key)
        rec["author_role"] = "last_author"
        rec["hub_id"] = hub_id
        selected.append(rec)
    print(f"  selected {len(selected)} distinct primary-last PIs", flush=True)
    out = []
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = [ex.submit(fetch_article_artifacts, r) for r in selected]
        for f in as_completed(futs):
            res = f.result()
            out.append(res)
            print(f"    [{hub_id}] {res['pmid']} {res['pmcid']} PI='{res['last_author']}' {res['journal'][:22]} ({res['pub_year']}) xml={res['has_xml']} xls={res['n_excel']}", flush=True)
    out.sort(key=lambda x: (-x["n_excel"], -(int(x["pub_year"]) if x["pub_year"].isdigit() else 0)))
    return out

def main():
    manifest = {}

    # Arm 1: Ring-1 Escalation
    manifest["C158_A1_SDFMU_ZhimingLu"] = harvest_ring1(
        "C158_A1_SDFMU_ZhimingLu",
        [
            '("Lu Zhiming"[Author] OR "Zhiming Lu"[Author]) AND ("Shandong"[Affiliation] OR "SDFMU"[Affiliation] OR "Provincial Hospital"[Affiliation] OR "Jinan"[Affiliation])',
            '("Zhiming Lu"[Author]) AND ("Shandong First Medical"[Affiliation] OR "Shandong University"[Affiliation])',
        ],
        target_last="Lu",
        target_fore_variants=["Zhiming", "Zhi-Ming", "Zhi Ming"],
        aff_kw=["shandong", "sdfmu", "provincial hospital", "jinan", "sdu.edu.cn"],
        max_papers=30,
    )

    manifest["C158_A2_SHU_QingxunHu"] = harvest_ring1(
        "C158_A2_SHU_QingxunHu",
        [
            '("Hu Qingxun"[Author] OR "Qingxun Hu"[Author]) AND ("Shanghai University"[Affiliation] OR "Shanghai"[Affiliation] OR "SHU"[Affiliation])',
            '("Qingxun Hu"[Author]) AND ("Nature"[Journal] OR "Communications"[Journal] OR "Scientific reports"[Journal] OR "Cell"[Journal] OR "eLife"[Journal] OR "PLoS"[Journal] OR "Metabolism"[Journal])',
            '("Qingxun Hu"[Author])',
        ],
        target_last="Hu",
        target_fore_variants=["Qingxun", "Qing-Xun", "Qing Xun"],
        aff_kw=["shanghai university", "shu.edu.cn", "baoshan", "shanghai"],
        max_papers=30,
    )

    # Arm 2: 3 Unaudited 985 University Ring-3 Baselines (15-20 distinct primary-last PIs each, 2022-2026 OA)
    manifest["C158_B1_CQU_Ring3"] = harvest_ring3(
        "C158_B1_CQU_Ring3",
        [
            f'("Chongqing University"[Affiliation] AND ("Bioengineering"[Affiliation] OR "Life Sciences"[Affiliation] OR "Medicine"[Affiliation] OR "Medical"[Affiliation] OR "Pharmaceutical"[Affiliation] OR "Biological"[Affiliation])) AND ("2022"[PDAT]:"2026"[PDAT]) AND {OA_EXCEL_JOURNALS}',
            f'("Chongqing University"[Affiliation] AND ("2022"[PDAT]:"2026"[PDAT]) AND ("Nature communications"[Journal] OR "Communications biology"[Journal] OR "Scientific reports"[Journal] OR "Cell death & disease"[Journal]))',
        ],
        must_aff_kw=["chongqing university"],
        excl_last_aff_kw=[],
        target_pis=20,
    )

    manifest["C158_B2_NWPU_Ring3"] = harvest_ring3(
        "C158_B2_NWPU_Ring3",
        [
            f'("Northwestern Polytechnical University"[Affiliation] AND ("Life Sciences"[Affiliation] OR "Medicine"[Affiliation] OR "Medical"[Affiliation] OR "Biomedical"[Affiliation] OR "Biomaterials"[Affiliation] OR "Biology"[Affiliation] OR "Ecology"[Affiliation] OR "Pharmaceutical"[Affiliation])) AND ("2022"[PDAT]:"2026"[PDAT]) AND {OA_EXCEL_JOURNALS}',
            f'("Northwestern Polytechnical University"[Affiliation] AND ("2022"[PDAT]:"2026"[PDAT]) AND ("Nature communications"[Journal] OR "Communications biology"[Journal] OR "Scientific reports"[Journal] OR "Cell death & disease"[Journal]))',
        ],
        must_aff_kw=["northwestern polytechnical university"],
        excl_last_aff_kw=[],
        target_pis=20,
    )

    manifest["C158_B3_CSUBasic_Ring3"] = harvest_ring3(
        "C158_B3_CSUBasic_Ring3",
        [
            f'("Central South University"[Affiliation] AND ("School of Life Sciences"[Affiliation] OR "School of Basic Medical Science"[Affiliation] OR "School of Basic Medical Sciences"[Affiliation] OR "Basic Medicine"[Affiliation] OR "Center for Medical Genetics"[Affiliation] OR "College of Life Sciences"[Affiliation])) NOT ("Xiangya Hospital"[Affiliation] OR "Second Xiangya"[Affiliation] OR "Third Xiangya"[Affiliation] OR "First Affiliated Hospital"[Affiliation] OR "Second Affiliated Hospital"[Affiliation] OR "Third Affiliated Hospital"[Affiliation]) AND ("2022"[PDAT]:"2026"[PDAT]) AND {OA_EXCEL_JOURNALS}',
            f'("Central South University"[Affiliation] AND ("School of Life Sciences"[Affiliation] OR "School of Basic Medical"[Affiliation] OR "Center for Medical Genetics"[Affiliation])) AND ("2022"[PDAT]:"2026"[PDAT]) AND ("Nature communications"[Journal] OR "Communications biology"[Journal] OR "Scientific reports"[Journal] OR "Cell death & disease"[Journal] OR "eLife"[Journal] OR "PLoS biology"[Journal])',
        ],
        must_aff_kw=["central south university"],
        excl_last_aff_kw=["xiangya"],
        target_pis=20,
    )

    out_path = META_DIR / "manifest.json"
    out_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== HARVEST SUMMARY ===", flush=True)
    for h, plist in manifest.items():
        n_xml = sum(1 for p in plist if p.get("has_xml"))
        n_xp = sum(1 for p in plist if p.get("n_excel", 0) > 0)
        n_xf = sum(p.get("n_excel", 0) for p in plist)
        print(f"  {h}: total={len(plist)}, xml={n_xml}, excel_papers={n_xp}, excel_files={n_xf}", flush=True)

if __name__ == "__main__":
    main()
