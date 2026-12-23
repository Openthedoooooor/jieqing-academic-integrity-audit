#!/usr/bin/env python3
"""
Cluster C147 Harvester:
- Arm A: Ring-1 Escalation of C132's 4 Newly Exposed L1 Hubs (5 PI sub-hubs)
  1. C147_A1_XJTU2_GuilianZhang (Guilian Zhang*, XJTU 2nd Affiliated Hosp; zero Shengxi Wu/FMMU)
  2. C147_A2_SHU_QingxunHu (Qingxun Hu*, Shanghai University)
  3. C147_A3_NNU_ChenWang_YaQianLan (Chen Wang* / Ya-Qian Lan*, NNU/SCNU)
  4. C147_A4_NNU_XiaomanSun_HeHuang (Xiaoman Sun* / He Huang, NNU)
  5. C147_A5_QDU_YuZhou (Yu Zhou*, QDU / UHRS)
- Arm B: Provincial Medical University Ring-3 Baselines (15-20 distinct last PIs each, 2021-2026 OA)
  6. C147_B1_SDFMU_Ring3 (Shandong First Medical University)
  7. C147_B2_HEBMU_Ring3 (Hebei Medical University)
"""
import json
import os
import re
import shutil
import subprocess
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin
import xml.etree.ElementTree as ET
import requests

BASE = Path.home() / "audit_C147"
XML_DIR = BASE / "xml"
DL_DIR = BASE / "downloads"
UNPACK_DIR = BASE / "unpacked"
META_DIR = BASE / "meta"
for d in (XML_DIR, DL_DIR, UNPACK_DIR, META_DIR):
    d.mkdir(parents=True, exist_ok=True)

EXCL = json.loads((BASE / "c147_exclusion.json").read_text(encoding="utf-8"))
EXCL_DOIS = set(x.lower().strip() for x in EXCL["dois"])
EXCL_PMIDS = set(str(x).strip() for x in EXCL["pmids"])
EXCL_PMCIDS = set(str(x).upper().strip() for x in EXCL["pmcids"])

HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-integrity-audit@example.org)"
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)

EPMC_SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
EPMC_XML = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}"
EPMC_XML_FALLBACK = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
NCBI_ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
NCBI_EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
NCBI_ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"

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

def safe_get(url, params=None, timeout=15, stream=False, retries=2):
    for attempt in range(retries):
        try:
            r = SESSION.get(url, params=params, timeout=(6, timeout), stream=stream, allow_redirects=True)
            if r.status_code == 200:
                return r
            if r.status_code in (404, 403, 401):
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.0 * (attempt + 1))
                continue
            return r
        except Exception:
            if attempt + 1 < retries:
                time.sleep(0.8)
    return None

def esearch_pmids(query, retmax=80):
    params = {"db": "pubmed", "term": query, "retmax": retmax, "retmode": "json", "sort": "pub+date"}
    r = safe_get(NCBI_ESEARCH, params=params, timeout=25)
    if not r or r.status_code != 200:
        return []
    return r.json().get("esearchresult", {}).get("idlist", [])

def efetch_pubmed_records(pmids):
    records = []
    for i in range(0, len(pmids), 40):
        chunk = pmids[i:i+40]
        params = {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}
        r = safe_get(NCBI_EFETCH, params=params, timeout=40)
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
            pmcid = ""
            doi = ""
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
            if any("review" == pt or "editorial" == pt or "comment" == pt or "letter" == pt for pt in pub_types):
                if is_retracted:
                    pass
                else:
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
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "journal": journal,
                "pub_year": pub_year,
                "is_retracted": is_retracted,
                "is_erratum": is_erratum,
                "comments_corr": comments_corr,
                "authors": authors,
                "first_author": f"{authors[0]['fore']} {authors[0]['last']}".strip(),
                "last_author": f"{authors[-1]['fore']} {authors[-1]['last']}".strip(),
                "last_aff": " | ".join(authors[-1]["affs"])[:500],
                "all_affs": " || ".join(" | ".join(a["affs"]) for a in authors),
                "grants": grants[:10],
            })
        time.sleep(0.35)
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
    """Return ('corresponding_last'|'corresponding_like'|'coauthor', matched_author_dict) or (None, None)."""
    last_l = target_last.lower()
    aff_matched = False
    for idx, au in enumerate(rec["authors"]):
        if au["last"].lower() == last_l and fore_matches(au["fore"], target_fore_variants):
            aff_txt = " ".join(au["affs"]).lower()
            if not aff_kw or any(k.lower() in aff_txt for k in aff_kw) or any(k.lower() in rec["all_affs"].lower() for k in aff_kw):
                if idx == len(rec["authors"]) - 1:
                    return "last_author", au
                elif idx >= max(1, len(rec["authors"]) - 3):
                    return "senior_coauthor", au
                else:
                    return "coauthor", au
    return None, None

def harvest_hub_candidates():
    hubs = {}

    # A1: XJTU-2 Guilian Zhang* (zero Shengxi Wu / zero FMMU)
    q_a1 = '(Zhang, Guilian[Author]) AND ("Xi\'an Jiaotong"[Affiliation] OR "Second Affiliated Hospital"[Affiliation] OR "zhgl_2006"[Affiliation]) AND 2016:2026[DP]'
    recs_a1 = efetch_pubmed_records(esearch_pmids(q_a1, retmax=80))
    sel_a1 = []
    for r in recs_a1:
        if is_excluded(r):
            continue
        if re.search(r"shengxi\s+wu", " ".join(f"{a['fore']} {a['last']}" for a in r["authors"]), re.I):
            continue
        if re.search(r"fourth military medical|air force medical", r["all_affs"], re.I):
            continue
        role, au = match_author_role(r, "Zhang", ["Guilian", "Gui-Lian", "Gui Lian"], ["xi'an jiaotong", "xian jiaotong", "zhgl_2006", "second affiliated"])
        if role in ("last_author", "senior_coauthor") and r["pmcid"]:
            r["hub_id"] = "C147_A1_XJTU2_GuilianZhang"
            r["stratum"] = "Ring1_C132_H01_XJTU2"
            r["pi_name"] = "Guilian Zhang"
            r["institution"] = "Second Affiliated Hospital of Xi'an Jiaotong University"
            r["author_role"] = role
            sel_a1.append(r)
    hubs["C147_A1_XJTU2_GuilianZhang"] = sel_a1[:18]
    print(f"[A1 Guilian Zhang*] found={len(recs_a1)} selected={len(hubs['C147_A1_XJTU2_GuilianZhang'])}", flush=True)

    # A2: SHU Qingxun Hu*
    q_a2 = '(Hu, Qingxun[Author]) AND ("Shanghai University"[Affiliation] OR "qingxh@shu.edu.cn"[Affiliation] OR "Fudan"[Affiliation] OR "Shanghai"[Affiliation]) AND 2018:2026[DP]'
    recs_a2 = efetch_pubmed_records(esearch_pmids(q_a2, retmax=60))
    sel_a2 = []
    for r in recs_a2:
        if is_excluded(r):
            continue
        role, au = match_author_role(r, "Hu", ["Qingxun", "Qing-Xun"], ["shanghai university", "qingxh@shu", "shu.edu.cn", "shanghai"])
        if role and r["pmcid"]:
            r["hub_id"] = "C147_A2_SHU_QingxunHu"
            r["stratum"] = "Ring1_C132_H03_SHU"
            r["pi_name"] = "Qingxun Hu"
            r["institution"] = "Shanghai University"
            r["author_role"] = role
            sel_a2.append(r)
    hubs["C147_A2_SHU_QingxunHu"] = sel_a2[:18]
    print(f"[A2 Qingxun Hu*] found={len(recs_a2)} selected={len(hubs['C147_A2_SHU_QingxunHu'])}", flush=True)

    # A3: NNU Nat Commun 2024 - Chen Wang* & Ya-Qian Lan* (prefer Nature family / OA with Excel)
    q_a3 = '((Wang, Chen[Author] AND "Nanjing Normal University"[Affiliation]) OR (Lan, Ya-Qian[Author] AND ("Nanjing Normal University"[Affiliation] OR "South China Normal University"[Affiliation]))) AND ("Nature communications"[Journal] OR "Nature"[Journal] OR "Science advances"[Journal] OR "Communications"[Journal] OR "Scientific reports"[Journal]) AND 2021:2026[DP]'
    recs_a3 = efetch_pubmed_records(esearch_pmids(q_a3, retmax=80))
    sel_a3 = []
    for r in recs_a3:
        if is_excluded(r) or not r["pmcid"]:
            continue
        r_cw, _ = match_author_role(r, "Wang", ["Chen"], ["nanjing normal"])
        r_yl, _ = match_author_role(r, "Lan", ["Ya-Qian", "Yaqian", "Ya Qian"], ["nanjing normal", "south china normal"])
        if r_cw in ("last_author", "senior_coauthor"):
            pi = "Chen Wang"
            role = r_cw
        elif r_yl in ("last_author", "senior_coauthor"):
            pi = "Ya-Qian Lan"
            role = r_yl
        else:
            continue
        r["hub_id"] = "C147_A3_NNU_ChenWang_YaQianLan"
        r["stratum"] = "Ring1_C132_H04_NNU_SCNU"
        r["pi_name"] = pi
        r["institution"] = "Nanjing Normal University / South China Normal University"
        r["author_role"] = role
        sel_a3.append(r)
    hubs["C147_A3_NNU_ChenWang_YaQianLan"] = sel_a3[:18]
    print(f"[A3 Chen Wang*/Ya-Qian Lan*] found={len(recs_a3)} selected={len(hubs['C147_A3_NNU_ChenWang_YaQianLan'])}", flush=True)

    # A4: NNU Nat Commun 2025 - Xiaoman Sun* & He Huang
    q_a4 = '((Sun, Xiaoman[Author] OR Huang, He[Author]) AND "Nanjing Normal University"[Affiliation]) AND 2021:2026[DP]'
    recs_a4 = efetch_pubmed_records(esearch_pmids(q_a4, retmax=80))
    sel_a4 = []
    seen_a4 = set()
    for r in recs_a4:
        if is_excluded(r) or not r["pmcid"] or r["pmid"] in seen_a4:
            continue
        r_xs, _ = match_author_role(r, "Sun", ["Xiaoman", "Xiao-Man"], ["nanjing normal"])
        r_hh, _ = match_author_role(r, "Huang", ["He"], ["nanjing normal"])
        if r_xs in ("last_author", "senior_coauthor"):
            pi = "Xiaoman Sun"
            role = r_xs
        elif r_hh in ("last_author", "senior_coauthor"):
            pi = "He Huang"
            role = r_hh
        elif r_xs == "coauthor":
            pi = "Xiaoman Sun"
            role = r_xs
        else:
            continue
        # Prioritize Nature/SciAdv/PLOS/Commun journals first
        seen_a4.add(r["pmid"])
        r["hub_id"] = "C147_A4_NNU_XiaomanSun_HeHuang"
        r["stratum"] = "Ring1_C132_H05_NNU"
        r["pi_name"] = pi
        r["institution"] = "Nanjing Normal University"
        r["author_role"] = role
        sel_a4.append(r)
    sel_a4.sort(key=lambda x: (0 if any(j in x["journal"].lower() for j in ("nature", "communications", "science advances", "elife", "plos biology", "scientific reports")) else 1, -(int(x["pub_year"]) if x["pub_year"].isdigit() else 0)))
    hubs["C147_A4_NNU_XiaomanSun_HeHuang"] = sel_a4[:18]
    print(f"[A4 Xiaoman Sun*/He Huang] found={len(recs_a4)} selected={len(hubs['C147_A4_NNU_XiaomanSun_HeHuang'])}", flush=True)

    # A5: QDU Commun Biol 2025 - Yu Zhou*
    q_a5 = '(Zhou, Yu[Author]) AND ("Qingdao University"[Affiliation] OR "University of Health and Rehabilitation Sciences"[Affiliation] OR "yuzhou@uhrs.edu.cn"[Affiliation]) AND 2018:2026[DP]'
    recs_a5 = efetch_pubmed_records(esearch_pmids(q_a5, retmax=80))
    sel_a5 = []
    for r in recs_a5:
        if is_excluded(r) or not r["pmcid"]:
            continue
        role, _ = match_author_role(r, "Zhou", ["Yu"], ["qingdao university", "health and rehabilitation", "yuzhou@uhrs"])
        if role in ("last_author", "senior_coauthor"):
            r["hub_id"] = "C147_A5_QDU_YuZhou"
            r["stratum"] = "Ring1_C132_H02_QDU"
            r["pi_name"] = "Yu Zhou"
            r["institution"] = "Qingdao University / UHRS"
            r["author_role"] = role
            sel_a5.append(r)
    hubs["C147_A5_QDU_YuZhou"] = sel_a5[:18]
    print(f"[A5 Yu Zhou*] found={len(recs_a5)} selected={len(hubs['C147_A5_QDU_YuZhou'])}", flush=True)

    # B1: Shandong First Medical University (SDFMU) Ring-3 (1 paper per distinct last PI, 18-20 PIs, 2021-2026 OA)
    q_b1 = '("Shandong First Medical University"[Affiliation]) AND ' + OA_EXCEL_JOURNALS + ' AND 2021:2026[DP]'
    recs_b1 = efetch_pubmed_records(esearch_pmids(q_b1, retmax=160))
    sel_b1 = []
    seen_pis_b1 = set()
    for r in recs_b1:
        if is_excluded(r) or not r["pmcid"]:
            continue
        # Ensure last author is affiliated with SDFMU (not external lead)
        if not re.search(r"shandong first medical university|sdfmu", r["last_aff"], re.I):
            continue
        pi_key = re.sub(r"\s+", " ", r["last_author"].lower()).strip()
        if not pi_key or pi_key in seen_pis_b1:
            continue
        seen_pis_b1.add(pi_key)
        r["hub_id"] = "C147_B1_SDFMU_Ring3"
        r["stratum"] = "Ring3_Baseline_SDFMU"
        r["pi_name"] = r["last_author"]
        r["institution"] = "Shandong First Medical University"
        r["author_role"] = "last_author"
        sel_b1.append(r)
        if len(sel_b1) >= 20:
            break
    hubs["C147_B1_SDFMU_Ring3"] = sel_b1
    print(f"[B1 SDFMU Ring-3] found={len(recs_b1)} selected={len(sel_b1)} distinct_PIs={len(seen_pis_b1)}", flush=True)

    # B2: Hebei Medical University (HEBMU) Ring-3 (1 paper per distinct last PI, 18-20 PIs, 2021-2026 OA)
    q_b2 = '("Hebei Medical University"[Affiliation]) AND ' + OA_EXCEL_JOURNALS + ' AND 2021:2026[DP]'
    recs_b2 = efetch_pubmed_records(esearch_pmids(q_b2, retmax=160))
    sel_b2 = []
    seen_pis_b2 = set()
    for r in recs_b2:
        if is_excluded(r) or not r["pmcid"]:
            continue
        if not re.search(r"hebei medical university|hebmu", r["last_aff"], re.I):
            continue
        pi_key = re.sub(r"\s+", " ", r["last_author"].lower()).strip()
        if not pi_key or pi_key in seen_pis_b2:
            continue
        seen_pis_b2.add(pi_key)
        r["hub_id"] = "C147_B2_HEBMU_Ring3"
        r["stratum"] = "Ring3_Baseline_HEBMU"
        r["pi_name"] = r["last_author"]
        r["institution"] = "Hebei Medical University"
        r["author_role"] = "last_author"
        sel_b2.append(r)
        if len(sel_b2) >= 20:
            break
    hubs["C147_B2_HEBMU_Ring3"] = sel_b2
    print(f"[B2 HEBMU Ring-3] found={len(recs_b2)} selected={len(sel_b2)} distinct_PIs={len(seen_pis_b2)}", flush=True)

    return hubs

def is_valid_excel_or_archive(path):
    if not path.exists() or path.stat().st_size < 100:
        return False
    with open(path, "rb") as f:
        magic = f.read(8)
    if magic.startswith(b"PK\x03\x04"):
        return True
    if magic.startswith(b"\xd0\xcf\x11\xe0"):
        return True
    if magic.startswith(b"Rar!"):
        return True
    if magic.startswith(b"7z\xbc\xaf\x27\x1c"):
        return True
    return False

def unpack_archive_recursive(archive_path, out_dir, depth=0):
    extracted = []
    if depth > 2:
        return extracted
    out_dir.mkdir(parents=True, exist_ok=True)
    name_l = archive_path.name.lower()
    try:
        if name_l.endswith(".zip"):
            with zipfile.ZipFile(archive_path, "r") as zf:
                zf.extractall(out_dir)
        elif name_l.endswith((".rar", ".7z")):
            subprocess.run(["7z", "x", "-y", f"-o{out_dir}", str(archive_path)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    except Exception:
        try:
            subprocess.run(["7z", "x", "-y", f"-o{out_dir}", str(archive_path)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
        except Exception:
            return extracted
    for p in out_dir.rglob("*"):
        if not p.is_file():
            continue
        pl = p.name.lower()
        if pl.startswith("~$") or "__macosx" in str(p).lower():
            continue
        if pl.endswith(EXCEL_EXTS) and is_valid_excel_or_archive(p):
            extracted.append(str(p))
        elif pl.endswith(ARCHIVE_EXTS) and p != archive_path:
            sub = p.parent / (p.stem + "_unpacked")
            extracted.extend(unpack_archive_recursive(p, sub, depth + 1))
    return extracted

def extract_supp_links_from_xml(xml_text, pmcid):
    links = []
    try:
        root = ET.fromstring(xml_text)
    except Exception:
        return links
    seen = set()
    for elem in root.iter():
        tag = elem.tag.split("}")[-1].lower()
        if tag in ("supplementary-material", "media", "ext-link", "self-uri"):
            href = ""
            for k, v in elem.attrib.items():
                if k.endswith("href"):
                    href = v.strip()
                    break
            if not href:
                continue
            hl = href.lower()
            if any(hl.endswith(ext) or (ext + "?") in hl for ext in EXCEL_EXTS + ARCHIVE_EXTS) or "moesm" in hl:
                # Filter out obvious PDF/DOCX/image/movie unless zip/rar/xlsx/xls
                if any(hl.endswith(bad) for bad in (".pdf", ".mp4", ".avi", ".mov", ".tif", ".tiff", ".png", ".jpg", ".jpeg", ".gif")):
                    continue
                if href.startswith("http"):
                    url = href
                else:
                    url = f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{href}"
                if url not in seen:
                    seen.add(url)
                    links.append((href.split("/")[-1].split("?")[0], url))
    return links

def nature_direct_urls(doi):
    """For 10.1038/* DOIs, generate standard Springer Nature MOESM URLs as fallback/supplement."""
    if not doi or not doi.startswith("10.1038/"):
        return []
    m = re.match(r"10\.1038/(s\d+)-(\d+)-(\d+)-", doi.lower())
    if not m:
        return []
    jcode, year, num = m.groups()
    num_trim = num.lstrip("0") or "0"
    urls = []
    for k in range(1, 15):
        fname = f"{jcode[1:]}_{year}_{num_trim}_MOESM{k}_ESM.xlsx"
        url = f"https://static-content.springer.com/esm/art%3A{doi.replace('/', '%2F')}/MediaObjects/{fname}"
        urls.append((fname, url))
    return urls

def download_one_paper(rec):
    pmcid = rec["pmcid"]
    pmid = rec["pmid"]
    tag = pmcid or f"PMID{pmid}"
    xml_path = XML_DIR / f"{tag}.xml"
    p_dl = DL_DIR / tag
    p_un = UNPACK_DIR / tag
    p_dl.mkdir(parents=True, exist_ok=True)

    xml_text = ""
    if pmcid:
        if xml_path.exists() and xml_path.stat().st_size > 1000:
            xml_text = xml_path.read_text(encoding="utf-8", errors="ignore")
        else:
            r = safe_get(EPMC_XML.format(pmcid=pmcid), timeout=20, retries=2)
            if r and r.status_code == 200 and len(r.content) > 1000 and b"<article" in r.content[:4000]:
                xml_path.write_bytes(r.content)
                xml_text = r.content.decode("utf-8", errors="ignore")
            else:
                r2 = safe_get(EPMC_XML_FALLBACK.format(pmcid=pmcid), timeout=12, retries=1)
                if r2 and r2.status_code == 200 and len(r2.content) > 1000 and b"<article" in r2.content[:4000]:
                    xml_path.write_bytes(r2.content)
                    xml_text = r2.content.decode("utf-8", errors="ignore")

    rec["has_xml"] = bool(xml_text)
    rec["xml_path"] = str(xml_path) if xml_text else ""

    # Collect supplementary candidate links
    supp_links = extract_supp_links_from_xml(xml_text, pmcid) if xml_text else []

    # Add EuropePMC/PMC OA alternative link for relative bin names if Nature DOI
    downloaded = []
    excel_files = []
    seen_fnames = set()

    for fname, url in supp_links:
        safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", fname)[:120]
        if not safe_name:
            continue
        if safe_name in seen_fnames:
            continue
        seen_fnames.add(safe_name)
        dest = p_dl / safe_name
        urls_to_try = [url]
        if "pmc.ncbi.nlm.nih.gov" in url and rec["doi"].startswith("10.1038/"):
            urls_to_try.insert(0, f"https://static-content.springer.com/esm/art%3A{rec['doi'].replace('/', '%2F')}/MediaObjects/{fname}")
        if "pmc.ncbi.nlm.nih.gov" in url:
            urls_to_try.append(f"https://europepmc.org/articles/{pmcid}/bin/{fname}")
        if dest.exists() and is_valid_excel_or_archive(dest):
            downloaded.append(str(dest))
        else:
            for u in urls_to_try:
                r = safe_get(u, timeout=35, retries=2)
                if r and r.status_code == 200 and len(r.content) > 100:
                    dest.write_bytes(r.content)
                    if is_valid_excel_or_archive(dest):
                        downloaded.append(str(dest))
                        break
                    else:
                        dest.unlink(missing_ok=True)

    # Check both xlsx and zip for MOESM on Nature journals
    if not downloaded and rec["doi"].startswith("10.1038/"):
        consec_404 = 0
        for fname, url in nature_direct_urls(rec["doi"]):
            dest = p_dl / fname
            r = safe_get(url, timeout=10, retries=1)
            if r and r.status_code == 200 and len(r.content) > 500:
                consec_404 = 0
                dest.write_bytes(r.content)
                if is_valid_excel_or_archive(dest):
                    downloaded.append(str(dest))
                else:
                    dest.unlink(missing_ok=True)
            else:
                consec_404 += 1
                if consec_404 >= 4 and len(downloaded) == 0:
                    break
                if consec_404 >= 3 and len(downloaded) > 0:
                    break

    # Unpack archives & collect all valid Excel files
    for fp in downloaded:
        p = Path(fp)
        pl = p.name.lower()
        if pl.endswith(EXCEL_EXTS):
            excel_files.append(str(p))
        elif pl.endswith(ARCHIVE_EXTS):
            ext_dir = p_un / p.stem
            excel_files.extend(unpack_archive_recursive(p, ext_dir))

    rec["downloaded_files"] = downloaded
    rec["excel_files"] = sorted(set(excel_files))
    rec["n_excel"] = len(rec["excel_files"])
    return rec

def main():
    hubs = harvest_hub_candidates()
    all_papers = []
    seen_pmids = set()
    for hid, recs in hubs.items():
        for r in recs:
            # Avoid duplicate paper across hubs if any
            if r["pmid"] in seen_pmids:
                continue
            seen_pmids.add(r["pmid"])
            all_papers.append(r)

    print(f"Total unique candidate papers to download: {len(all_papers)}", flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(download_one_paper, r): r for r in all_papers}
        done = 0
        for fut in as_completed(futs):
            done += 1
            try:
                res = fut.result()
                results.append(res)
                if done % 10 == 0 or done == len(all_papers):
                    n_xml = sum(1 for x in results if x["has_xml"])
                    n_ex = sum(1 for x in results if x["n_excel"] > 0)
                    print(f"  progress {done}/{len(all_papers)} | xml={n_xml} | papers_with_excel={n_ex}", flush=True)
            except Exception as e:
                print(f"  ERR: {e}", flush=True)

    manifest = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "exclusion_counts": {k: len(v) for k, v in EXCL.items()},
        "total_papers": len(results),
        "papers_with_xml": sum(1 for x in results if x["has_xml"]),
        "papers_with_excel": sum(1 for x in results if x["n_excel"] > 0),
        "total_excel_files": sum(x["n_excel"] for x in results),
        "papers": results,
    }
    (META_DIR / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"DONE: papers={manifest['total_papers']} xml={manifest['papers_with_xml']} with_excel={manifest['papers_with_excel']} total_excel={manifest['total_excel_files']}", flush=True)

if __name__ == "__main__":
    main()
