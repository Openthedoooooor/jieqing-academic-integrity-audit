#!/usr/bin/env python3
"""
Cluster C163 Harvester — CAMS IBMS & IMM Full-Institute Deep Escalation
Arms:
  1. Ring-1 Escalation of C145's 5 Confirmed CAMS IBMS/IMM L1 PIs (2019-2026, all non-seed OA Excel papers)
     - Yanni Ma (马艳妮, IBMS)
     - Sen Zhang (张森, IMM)
     - Yiqun Geng (耿轶群, IBMS/IMM)
     - Yao Ma (马瑶, IMM)
     - Bing Cui (崔冰, IMM)
  2. Expanded CAMS IBMS + IMM Ring-3 (target 22-25 distinct new last-author PIs, strict 1 paper/PI)
  3. Sister CAMS Institutes Ring-3 (target 18-21 distinct new last-author PIs across IMB, IHS/IHB, IRM)

Uses batched NCBI E-utilities (esearch/efetch db=pmc) + direct Springer-Nature / PMC OA Source Data.
Runs on R2 with max 6 threads.
"""

import html as html_lib
import json
import os
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

import requests

BASE = os.path.expanduser("~/audit_C163_cams_escalation")
DL_DIR = os.path.join(BASE, "downloads")
XML_DIR = os.path.join(BASE, "xmls")
EXCL_JSON = os.path.join(BASE, "global_exclusion_c163.json")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
MAX_WORKERS = 6

HEADERS = {
    "User-Agent": "AcademicIntegrityAudit/1.0 (mailto:research-integrity-audit@example.org)",
    "Accept": "*/*",
}

NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

# Journals with high OA Source Data Excel availability (Springer-Nature / Nature Portfolio / BMC)
EXCEL_JOURNALS = (
    '("Nature Communications"[Journal] OR "Nature Cell Biology"[Journal] OR '
    '"Nature Immunology"[Journal] OR "Nature Metabolism"[Journal] OR '
    '"Nature Medicine"[Journal] OR "Nature Cancer"[Journal] OR '
    '"Nature Chemical Biology"[Journal] OR "Nature Aging"[Journal] OR '
    '"Nature Microbiology"[Journal] OR "Nature Genetics"[Journal] OR '
    '"Nature Structural & Molecular Biology"[Journal] OR '
    '"Nature Biotechnology"[Journal] OR "Nature Biomedical Engineering"[Journal] OR '
    '"Communications Biology"[Journal] OR "Communications Medicine"[Journal] OR '
    '"Signal Transduction and Targeted Therapy"[Journal] OR '
    '"Cell Death & Disease"[Journal] OR "Cell Discovery"[Journal] OR '
    '"Cell Research"[Journal] OR "Molecular Cancer"[Journal] OR '
    '"Journal of Experimental & Clinical Cancer Research"[Journal] OR '
    '"Experimental & Molecular Medicine"[Journal] OR '
    '"Acta Pharmacologica Sinica"[Journal] OR "Bone Research"[Journal] OR '
    '"NPJ Precision Oncology"[Journal] OR "npj Regenerative Medicine"[Journal] OR '
    '"BMC Medicine"[Journal] OR "Military Medical Research"[Journal] OR '
    '"Genome Biology"[Journal] OR "Genome Medicine"[Journal] OR '
    '"Leukemia"[Journal] OR "Blood Cancer Journal"[Journal] OR '
    '"Oncogene"[Journal] OR "Cell Death and Differentiation"[Journal] OR '
    '"Cellular & Molecular Immunology"[Journal] OR '
    '"Scientific Reports"[Journal])'
)

ARM1_PIS = [
    {
        "hub_id": "arm1_yanni_ma",
        "pi_name": "Yanni Ma",
        "pi_zh": "马艳妮",
        "inst": "CAMS IBMS",
        "query": '("Ma Yanni"[Author] OR "Yanni Ma"[Author]) AND ("Institute of Basic Medical Sciences"[Affiliation] OR "Basic Medical Sciences"[Affiliation] OR "Peking Union Medical College"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation]) AND 2019:2026[DP]',
        "fore_target": "yanni",
        "sur_target": "ma",
        "aff_kw": ["basic medical", "peking union", "cams", "chinese academy of medical sciences", "ibms"],
        "max_papers": 12,
        "exclude_dois": {"10.1038/s41556-024-01607-4"},
    },
    {
        "hub_id": "arm1_sen_zhang",
        "pi_name": "Sen Zhang",
        "pi_zh": "张森",
        "inst": "CAMS IMM",
        "query": '("Zhang Sen"[Author] OR "Sen Zhang"[Author]) AND ("Institute of Materia Medica"[Affiliation] OR "Materia Medica"[Affiliation]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) AND 2019:2026[DP]',
        "fore_target": "sen",
        "sur_target": "zhang",
        "aff_kw": ["materia medica", "imm.ac.cn"],
        "max_papers": 12,
        "exclude_dois": {"10.1038/s42003-023-05581-9"},
    },
    {
        "hub_id": "arm1_yiqun_geng",
        "pi_name": "Yiqun Geng",
        "pi_zh": "耿轶群",
        "inst": "CAMS IBMS/IMM",
        "query": '("Geng Yiqun"[Author] OR "Yiqun Geng"[Author]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "Materia Medica"[Affiliation] OR "Basic Medical"[Affiliation]) AND 2019:2026[DP]',
        "fore_target": "yiqun",
        "sur_target": "geng",
        "aff_kw": ["chinese academy of medical sciences", "peking union", "materia medica", "basic medical", "ibms", "imm"],
        "max_papers": 12,
        "exclude_dois": {"10.1038/s41467-024-53238-w"},
    },
    {
        "hub_id": "arm1_yao_ma",
        "pi_name": "Yao Ma",
        "pi_zh": "马瑶",
        "inst": "CAMS IMM",
        "query": '("Ma Yao"[Author] OR "Yao Ma"[Author]) AND ("Institute of Materia Medica"[Affiliation] OR "Materia Medica"[Affiliation]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) AND 2019:2026[DP]',
        "fore_target": "yao",
        "sur_target": "ma",
        "aff_kw": ["materia medica", "imm.ac.cn"],
        "max_papers": 12,
        "exclude_dois": {"10.1038/s41392-026-02758-6"},
    },
    {
        "hub_id": "arm1_bing_cui",
        "pi_name": "Bing Cui",
        "pi_zh": "崔冰",
        "inst": "CAMS IMM",
        "query": '("Cui Bing"[Author] OR "Bing Cui"[Author]) AND ("Institute of Materia Medica"[Affiliation] OR "Materia Medica"[Affiliation]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) AND 2019:2026[DP]',
        "fore_target": "bing",
        "sur_target": "cui",
        "aff_kw": ["materia medica", "imm.ac.cn"],
        "max_papers": 12,
        "exclude_dois": {"10.1038/s41467-023-44270-3"},
    },
]

# Known prior/Arm-1 PIs to strictly exclude from Ring-3 Arm 2 so it is 100% unbiased
EXCLUDED_RING3_PIS = {
    "bo huang", "huang bo", "huang b",
    "zhuo-wei hu", "zhuowei hu", "hu zhuo-wei", "hu zhuowei", "hu z",
    "yanni ma", "ma yanni",
    "sen zhang", "zhang sen",
    "yiqun geng", "geng yiqun",
    "yao ma", "ma yao",
    "bing cui", "cui bing",
    "jiuming he", "he jiuming",
    # Also C145 audited IBMS/IMM PIs (from DOI/PMID exclusion, plus name safety)
}

ARM2_RING3 = [
    {
        "hub_id": "arm2_cams_ibms_ring3",
        "label_zh": "CAMS基础医学研究所 (IBMS) 扩展Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Basic Medical Sciences"[Affiliation] AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation])) AND {EXCEL_JOURNALS} AND 2019:2026[DP]',
        "last_aff_kw": ["basic medical sciences", "ibms"],
        "target_pis": 14,
    },
    {
        "hub_id": "arm2_cams_imm_ring3",
        "label_zh": "CAMS药物研究所 (IMM) 扩展Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Materia Medica"[Affiliation] AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation])) AND {EXCEL_JOURNALS} AND 2019:2026[DP]',
        "last_aff_kw": ["materia medica", "imm.ac.cn"],
        "target_pis": 14,
    },
]

ARM3_SISTER = [
    {
        "hub_id": "arm3_cams_imb",
        "label_zh": "CAMS医药生物技术研究所 (IMB) 姐妹所对比Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Medicinal Biotechnology"[Affiliation] AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation])) AND {EXCEL_JOURNALS} AND 2019:2026[DP]',
        "last_aff_kw": ["medicinal biotechnology", "imb.pumc", "imb.ac.cn"],
        "target_pis": 8,
    },
    {
        "hub_id": "arm3_cams_ihs",
        "label_zh": "CAMS血液病医院/血研所 (IHS/IHB, 天津) 姐妹所对比Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Hematology and Blood Diseases Hospital"[Affiliation] OR ("Institute of Hematology"[Affiliation] AND "Chinese Academy of Medical Sciences"[Affiliation])) AND {EXCEL_JOURNALS} AND 2019:2026[DP]',
        "last_aff_kw": ["hematology", "blood diseases"],
        "target_pis": 9,
    },
    {
        "hub_id": "arm3_cams_irm",
        "label_zh": "CAMS放射医学研究所 (IRM, 天津) 姐妹所对比Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Radiation Medicine"[Affiliation] AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation])) AND {EXCEL_JOURNALS} AND 2019:2026[DP]',
        "last_aff_kw": ["radiation medicine", "irm-cams"],
        "target_pis": 7,
    },
]


def load_exclusions():
    dois, pmids, pmcids = set(), set(), set()
    if os.path.exists(EXCL_JSON):
        d = json.load(open(EXCL_JSON, encoding="utf-8"))
        dois.update(x.lower() for x in d.get("dois", []) if x)
        pmids.update(str(x) for x in d.get("pmids", []) if x)
        pmcids.update(str(x).upper() for x in d.get("pmcids", []) if x)
    # Merge any extra R2-only master files if present
    for extra in [
        "~/audit_C145/manifest.json",
        "~/audit_C145/global_exclusion.json",
        "~/master_dedup/live_unique_l1_papers_master.csv",
        "~/audit_science_data/findings_all_dedup.csv",
    ]:
        p = os.path.expanduser(extra)
        if not os.path.exists(p):
            continue
        try:
            if p.endswith(".json"):
                obj = json.load(open(p, encoding="utf-8"))
                if isinstance(obj, dict):
                    for x in obj.get("dois", []):
                        dois.add(str(x).lower())
                    for x in obj.get("pmids", []):
                        pmids.add(str(x))
            elif p.endswith(".csv"):
                import csv
                with open(p, encoding="utf-8-sig", errors="ignore") as f:
                    for row in csv.DictReader(f):
                        for k, v in row.items():
                            kl = (k or "").lower()
                            v = (v or "").strip()
                            if not v:
                                continue
                            if "doi" in kl and v.startswith("10."):
                                dois.add(v.lower())
                            elif "pmid" in kl and v.isdigit():
                                pmids.add(v)
                            elif "pmcid" in kl and v.upper().startswith("PMC"):
                                pmcids.add(v.upper())
        except Exception:
            pass
    # Hard-add the 5 C145 seed DOIs + 2 L2s from C145 just in case
    for d0 in [
        "10.1038/s41556-024-01607-4",
        "10.1038/s42003-023-05581-9",
        "10.1038/s41467-024-53238-w",
        "10.1038/s41392-026-02758-6",
        "10.1038/s41467-023-44270-3",
        "10.1038/s41467-023-38360-5",
        "10.1038/s41467-026-78162-z",
    ]:
        dois.add(d0.lower())
    print(f"[EXCL] Loaded {len(dois)} DOIs, {len(pmids)} PMIDs, {len(pmcids)} PMCIDs", flush=True)
    return dois, pmids, pmcids


def http_get(url, timeout=25, retries=3, stream=False):
    for i in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout, stream=stream, allow_redirects=True)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(1.2 * (i + 1))
    return None


def ncbi_esearch_pmc(query, retmax=250):
    params = {
        "db": "pmc",
        "term": query,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    }
    url = f"{NCBI_BASE}/esearch.fcgi?" + urllib.parse.urlencode(params)
    r = http_get(url, timeout=25)
    if not r or r.status_code != 200:
        return []
    try:
        j = r.json()
        return j.get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def ncbi_esearch_pubmed(query, retmax=100):
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    }
    url = f"{NCBI_BASE}/esearch.fcgi?" + urllib.parse.urlencode(params)
    r = http_get(url, timeout=25)
    if not r or r.status_code != 200:
        return []
    try:
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def ncbi_efetch_pmc_meta(pmc_ids):
    """Batch-fetch PMC XML metadata (fast, light: extract doi, pmid, year, journal, title, authors, affs, supps)."""
    results = []
    batch_size = 20
    for i in range(0, len(pmc_ids), batch_size):
        chunk = pmc_ids[i : i + batch_size]
        url = f"{NCBI_BASE}/efetch.fcgi?db=pmc&id={','.join(chunk)}&retmode=xml"
        r = http_get(url, timeout=45)
        time.sleep(0.4)
        if not r or r.status_code != 200:
            continue
        try:
            root = ET.fromstring(r.content)
        except Exception:
            continue
        for art in root.findall(".//article"):
            meta = parse_pmc_article(art)
            if meta and meta.get("pmcid"):
                results.append(meta)
    return results


def text_of(el):
    if el is None:
        return ""
    return "".join(el.itertext()).strip()


def parse_pmc_article(art):
    pmcid, pmid, doi = "", "", ""
    for aid in art.findall(".//article-meta/article-id"):
        tp = aid.attrib.get("pub-id-type", "").lower()
        val = text_of(aid).strip()
        if tp in ("pmc", "pmcid"):
            pmcid = val if val.upper().startswith("PMC") else f"PMC{val}"
        elif tp == "pmid":
            pmid = val
        elif tp == "doi":
            doi = val.lower()
    if not pmcid and not doi:
        return None
    journal = text_of(art.find(".//journal-meta/journal-title-group/journal-title"))
    if not journal:
        journal = text_of(art.find(".//journal-id[@journal-id-type='nlm-ta']"))
    title = re.sub(r"\s+", " ", text_of(art.find(".//article-meta/title-group/article-title")))
    # year
    year = ""
    for pd in art.findall(".//article-meta/pub-date"):
        y = text_of(pd.find("year"))
        if y and y.isdigit():
            year = y
            if pd.attrib.get("pub-type") in ("epub", "ppub", "collection"):
                break
    # affiliations map
    aff_map = {}
    for aff in art.findall(".//aff"):
        aid = aff.attrib.get("id", "")
        atxt = re.sub(r"\s+", " ", text_of(aff))
        if aid:
            aff_map[aid] = atxt
    all_aff_text = " | ".join(aff_map.values()).lower()

    # authors
    authors = []
    for contrib in art.findall(".//article-meta/contrib-group/contrib[@contrib-type='author']"):
        nm = contrib.find("name")
        if nm is None:
            continue
        sur = text_of(nm.find("surname"))
        giv = text_of(nm.find("given-names"))
        if not sur:
            continue
        a_affs = []
        for xr in contrib.findall("xref[@ref-type='aff']"):
            rid = xr.attrib.get("rid", "")
            for tok in rid.split():
                if tok in aff_map:
                    a_affs.append(aff_map[tok])
        for inline_aff in contrib.findall("aff"):
            a_affs.append(re.sub(r"\s+", " ", text_of(inline_aff)))
        is_corresp = bool(contrib.attrib.get("corresp") == "yes" or contrib.find("xref[@ref-type='corresp']") is not None)
        authors.append({
            "surname": sur,
            "given": giv,
            "full": f"{giv} {sur}".strip(),
            "aff": " ; ".join(a_affs).lower(),
            "corresp": is_corresp,
        })

    # supplementary materials (Excel / zip / rar / 7z)
    supps = []
    for sm in art.findall(".//{*}supplementary-material") + art.findall(".//supplementary-material"):
        for k, v in sm.attrib.items():
            if "href" in k.lower() and v:
                supps.append(v)
        for med in sm.findall(".//media"):
            for k, v in med.attrib.items():
                if "href" in k.lower() and v:
                    supps.append(v)
    # Also scan <media> directly
    for med in art.findall(".//media"):
        for k, v in med.attrib.items():
            if "href" in k.lower() and v:
                supps.append(v)
    # Deduplicate keeping spreadsheet/archive names
    seen = set()
    clean_supps = []
    for s in supps:
        if s in seen:
            continue
        seen.add(s)
        sl = s.lower()
        if any(ext in sl for ext in (".xlsx", ".xls", ".zip", ".rar", ".7z", ".xlsm")):
            clean_supps.append(s)

    # Check if article XML has body text (for ICLAC / closed-form)
    body = art.find(".//body")
    has_body = body is not None

    return {
        "pmcid": pmcid,
        "pmid": pmid,
        "doi": doi,
        "year": year,
        "journal": journal,
        "title": title[:260],
        "authors": authors,
        "all_aff_text": all_aff_text[:2000],
        "supps_xml": clean_supps,
        "has_body": has_body,
        "raw_xml": ET.tostring(art, encoding="unicode") if has_body else "",
    }


def is_valid_spreadsheet_magic(data):
    if len(data) < 8:
        return False
    if data[:4] == b"PK\x03\x04":
        return True
    if data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        return True
    if data[:4] == b"Rar!":
        return True
    if data[:6] == b"7z\xbc\xaf\x27\x1c":
        return True
    return False


def scrape_springer_esm_urls(doi):
    """For Nature/Springer/BMC DOIs, extract direct static-content.springer.com Source Data / MOESM URLs."""
    if not doi:
        return []
    prefixes = ("10.1038/", "10.1186/", "10.1007/")
    if not doi.startswith(prefixes):
        return []
    if doi.startswith("10.1038/"):
        slug = doi.split("/", 1)[1]
        page_url = f"https://www.nature.com/articles/{slug}"
    else:
        page_url = f"https://doi.org/{doi}"
    r = http_get(page_url, timeout=20, retries=2)
    if not r or r.status_code != 200:
        return []
    txt = r.text
    urls = re.findall(
        r'https?://static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip)',
        txt,
        flags=re.I,
    )
    # Also catch protocol-relative //static-content...
    urls2 = [
        "https:" + u
        for u in re.findall(
            r'//static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip)',
            txt,
            flags=re.I,
        )
    ]
    seen = set()
    out = []
    for u in urls + urls2:
        u = html_lib.unescape(u)
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def download_file(url, dest_path):
    if os.path.exists(dest_path) and os.path.getsize(dest_path) > 1024:
        with open(dest_path, "rb") as f:
            hdr = f.read(8)
        if is_valid_spreadsheet_magic(hdr):
            return True
    r = http_get(url, timeout=35, retries=2)
    if not r or r.status_code != 200:
        return False
    data = r.content
    if len(data) < 512 or not is_valid_spreadsheet_magic(data):
        return False
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "wb") as f:
        f.write(data)
    return True


def unpack_zip_workbooks(zip_path, out_dir):
    extracted = []
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            for nm in zf.namelist():
                if nm.lower().endswith((".xlsx", ".xls", ".xlsm")) and "__MACOSX" not in nm:
                    base = os.path.basename(nm)
                    if not base or base.startswith("~$"):
                        continue
                    safe_base = re.sub(r"[^\w\.\-]", "_", base)
                    dest = os.path.join(out_dir, f"unz_{safe_base}")
                    data = zf.read(nm)
                    if is_valid_spreadsheet_magic(data):
                        with open(dest, "wb") as f:
                            f.write(data)
                        extracted.append(dest)
    except Exception:
        pass
    return extracted


def harvest_paper_artifacts(paper, hub_id):
    """Download XML + all valid Excel/zip workbooks for a single paper."""
    pmcid = paper.get("pmcid", "")
    doi = paper.get("doi", "")
    tag = pmcid if pmcid else re.sub(r"[^\w]", "_", doi)
    pdir = os.path.join(DL_DIR, hub_id, tag)
    os.makedirs(pdir, exist_ok=True)

    # Save XML if available
    xml_path = ""
    raw_xml = paper.pop("raw_xml", "")
    if raw_xml:
        os.makedirs(XML_DIR, exist_ok=True)
        xml_path = os.path.join(XML_DIR, f"{tag}.xml")
        with open(xml_path, "w", encoding="utf-8") as f:
            f.write(raw_xml)

    # Gather candidate URLs
    cand_urls = []
    # 1. PMC direct bin URLs from XML <supplementary-material>
    if pmcid and paper.get("supps_xml"):
        pmc_num = pmcid.replace("PMC", "")
        for s in paper["supps_xml"]:
            if s.startswith("http"):
                cand_urls.append(s)
            else:
                cand_urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{s}")
    # 2. Direct Springer-Nature / BMC ESM scrape (super reliable & fast, bypasses EuropePMC 503!)
    if not cand_urls or doi.startswith(("10.1038/", "10.1186/")):
        sp_urls = scrape_springer_esm_urls(doi)
        # Prioritize Source Data / MOESM xlsx/xls/zip
        cand_urls = sp_urls + [u for u in cand_urls if u not in sp_urls]

    saved_files = []
    seen_names = set()
    for u in cand_urls[:18]:
        fn = os.path.basename(urllib.parse.urlparse(u).path)
        if not fn or not any(fn.lower().endswith(e) for e in (".xlsx", ".xls", ".xlsm", ".zip")):
            continue
        fn = re.sub(r"[^\w\.\-]", "_", fn)
        if fn in seen_names:
            continue
        seen_names.add(fn)
        dest = os.path.join(pdir, fn)
        if download_file(u, dest):
            if fn.lower().endswith(".zip"):
                unz = unpack_zip_workbooks(dest, pdir)
                saved_files.extend(unz)
                if not unz:
                    saved_files.append(dest)
            else:
                saved_files.append(dest)

    paper["xml_path"] = xml_path
    paper["workbooks"] = sorted(set(f for f in saved_files if f.lower().endswith((".xlsx", ".xls", ".xlsm"))))
    paper["n_workbooks"] = len(paper["workbooks"])
    paper["hub_id"] = hub_id
    return paper


def fore_matches(given, target_fore):
    g = re.sub(r"[^a-z]", "", (given or "").lower())
    t = re.sub(r"[^a-z]", "", target_fore.lower())
    if len(g) < len(t):
        return False
    return g == t or g.startswith(t)


def check_arm1_author(paper, cfg):
    """Strict multi-character ForeName + affiliation disambiguation; returns (matched, role)."""
    authors = paper.get("authors", [])
    if not authors:
        return False, ""
    n = len(authors)
    for idx, a in enumerate(authors):
        sur = re.sub(r"[^a-z]", "", (a.get("surname") or "").lower())
        if sur != cfg["sur_target"]:
            continue
        if not fore_matches(a.get("given", ""), cfg["fore_target"]):
            continue
        aff = (a.get("aff") or "") + " " + (paper.get("all_aff_text") or "")
        if any(kw in aff for kw in cfg["aff_kw"]):
            if idx == n - 1 or (idx >= n - 2 and a.get("corresp")):
                role = f"corresponding_last ({idx+1}/{n})"
            elif idx == 0:
                role = f"first_author ({idx+1}/{n})"
            else:
                role = f"middle_coauthor ({idx+1}/{n})"
            return True, role
    return False, ""


def get_valid_last_pi(paper, aff_kws):
    """Return (pi_key, pi_full_name) if last author matches institute affiliation keywords."""
    authors = paper.get("authors", [])
    if not authors:
        return "", ""
    last = authors[-1]
    sur = (last.get("surname") or "").strip()
    giv = (last.get("given") or "").strip()
    if not sur or not giv or len(re.sub(r"[^a-zA-Z]", "", giv)) < 2:
        return "", ""
    aff = last.get("aff") or ""
    # Prefer last-author specific aff; fall back to all_aff only if last author has no aff tag
    check_aff = aff if aff.strip() else paper.get("all_aff_text", "")
    if not any(kw in check_aff for kw in aff_kws):
        return "", ""
    key = f"{giv.lower()} {sur.lower()}".strip()
    key = re.sub(r"\s+", " ", key)
    return key, f"{giv} {sur}".strip()


def run_harvest():
    os.makedirs(DL_DIR, exist_ok=True)
    os.makedirs(XML_DIR, exist_ok=True)
    ex_dois, ex_pmids, ex_pmcids = load_exclusions()

    manifest = {
        "cluster_id": "C163",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "hubs": [],
    }
    seen_dois = set(ex_dois)
    seen_pmids = set(ex_pmids)
    seen_pmcids = set(ex_pmcids)
    seen_ring3_pis = set(EXCLUDED_RING3_PIS)

    def is_excluded(p):
        d = (p.get("doi") or "").lower()
        pm = str(p.get("pmid") or "")
        pmc = (p.get("pmcid") or "").upper()
        if d and d in seen_dois:
            return True
        if pm and pm in seen_pmids:
            return True
        if pmc and pmc in seen_pmcids:
            return True
        return False

    def mark_seen(p):
        if p.get("doi"):
            seen_dois.add(p["doi"].lower())
        if p.get("pmid"):
            seen_pmids.add(str(p["pmid"]))
        if p.get("pmcid"):
            seen_pmcids.add(p["pmcid"].upper())

    # ---------- ARM 1: Ring-1 Escalation of C145's 5 Confirmed CAMS L1 PIs ----------
    print("\n=== ARM 1: Ring-1 Escalation (5 CAMS IBMS/IMM L1 PIs) ===", flush=True)
    for cfg in ARM1_PIS:
        pmc_ids = ncbi_esearch_pmc(cfg["query"], retmax=80)
        print(f"[{cfg['hub_id']}] esearch PMC hits: {len(pmc_ids)}", flush=True)
        metas = ncbi_efetch_pmc_meta(pmc_ids) if pmc_ids else []
        candidates = []
        excl_cnt = 0
        for m in metas:
            if (m.get("doi") or "").lower() in cfg["exclude_dois"]:
                excl_cnt += 1
                continue
            if is_excluded(m):
                excl_cnt += 1
                continue
            ok, role = check_arm1_author(m, cfg)
            if not ok:
                continue
            m["author_role"] = role
            m["pi_name"] = cfg["pi_name"]
            m["inst"] = cfg["inst"]
            # Prefer papers with Nature/Springer/BMC DOIs or supplementary files
            candidates.append(m)

        # Sort so likely Excel papers come first
        def score_cand(x):
            s = 0
            if x.get("supps_xml"):
                s += 10
            if (x.get("doi") or "").startswith(("10.1038/", "10.1186/")):
                s += 5
            if x.get("year", "").isdigit():
                s += int(x["year"]) - 2018
            return -s
        candidates.sort(key=score_cand)

        selected = []
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            futs = [ex.submit(harvest_paper_artifacts, c, cfg["hub_id"]) for c in candidates[: cfg["max_papers"] + 6]]
            for fut in as_completed(futs):
                try:
                    res = fut.result()
                    if res["n_workbooks"] > 0 or res.get("xml_path"):
                        if not is_excluded(res):
                            selected.append(res)
                            mark_seen(res)
                except Exception:
                    pass
        wb_papers = [p for p in selected if p["n_workbooks"] > 0]
        print(f"[{cfg['hub_id']}] downloaded={len(selected)}, with_excel={len(wb_papers)}, excluded_overlap={excl_cnt}", flush=True)
        manifest["hubs"].append({
            "hub_id": cfg["hub_id"],
            "arm": "Arm 1 — Ring-1 Escalation",
            "pi_name": cfg["pi_name"],
            "pi_zh": cfg["pi_zh"],
            "inst": cfg["inst"],
            "raw_pmc_hits": len(pmc_ids),
            "excluded_overlap": excl_cnt,
            "papers": selected,
        })

    # ---------- ARM 2: Expanded CAMS IBMS + IMM Ring-3 ----------
    print("\n=== ARM 2: Expanded CAMS IBMS + IMM Ring-3 ===", flush=True)
    for cfg in ARM2_RING3:
        pmc_ids = ncbi_esearch_pmc(cfg["query"], retmax=220)
        print(f"[{cfg['hub_id']}] esearch PMC hits: {len(pmc_ids)}", flush=True)
        metas = ncbi_efetch_pmc_meta(pmc_ids[:160]) if pmc_ids else []
        candidates = []
        excl_cnt = 0
        hub_pis = set()
        for m in metas:
            if is_excluded(m):
                excl_cnt += 1
                continue
            pk, pname = get_valid_last_pi(m, cfg["last_aff_kw"])
            if not pk:
                continue
            if pk in seen_ring3_pis or pk in hub_pis:
                continue
            hub_pis.add(pk)
            m["pi_key"] = pk
            m["pi_name"] = pname
            m["author_role"] = f"corresponding_last ({len(m['authors'])}/{len(m['authors'])})"
            candidates.append(m)

        # Prioritize papers that have XML supps or Nature DOI
        candidates.sort(key=lambda x: (-(10 if x.get("supps_xml") else 0) - (5 if (x.get("doi") or "").startswith("10.1038/") else 0), -int(x.get("year") or 0)))

        selected = []
        wb_count = 0
        target = cfg["target_pis"]
        # Download in waves of 10 until we hit target Excel-bearing papers
        idx = 0
        while wb_count < target and idx < len(candidates):
            batch = candidates[idx : idx + 10]
            idx += 10
            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
                futs = [ex.submit(harvest_paper_artifacts, c, cfg["hub_id"]) for c in batch]
                for fut in as_completed(futs):
                    try:
                        res = fut.result()
                        if is_excluded(res):
                            continue
                        if res["n_workbooks"] > 0:
                            if wb_count < target:
                                selected.append(res)
                                mark_seen(res)
                                seen_ring3_pis.add(res["pi_key"])
                                wb_count += 1
                        elif res.get("xml_path") and len(selected) < target + 6:
                            # keep XML-only aux for ICLAC/closed-form tracking separately
                            res["aux_xml_only"] = True
                            selected.append(res)
                            mark_seen(res)
                            seen_ring3_pis.add(res["pi_key"])
                    except Exception:
                        pass
        print(f"[{cfg['hub_id']}] wb_papers={wb_count}/{target}, total_papers={len(selected)}, excl={excl_cnt}", flush=True)
        manifest["hubs"].append({
            "hub_id": cfg["hub_id"],
            "arm": "Arm 2 — CAMS IBMS/IMM Ring-3",
            "label_zh": cfg["label_zh"],
            "raw_pmc_hits": len(pmc_ids),
            "excluded_overlap": excl_cnt,
            "papers": selected,
        })

    # ---------- ARM 3: Sister CAMS Institutes (IMB, IHS/IHB, IRM) ----------
    print("\n=== ARM 3: Sister CAMS Institutes (IMB / IHS / IRM) ===", flush=True)
    for cfg in ARM3_SISTER:
        pmc_ids = ncbi_esearch_pmc(cfg["query"], retmax=200)
        print(f"[{cfg['hub_id']}] esearch PMC hits: {len(pmc_ids)}", flush=True)
        metas = ncbi_efetch_pmc_meta(pmc_ids[:150]) if pmc_ids else []
        candidates = []
        excl_cnt = 0
        hub_pis = set()
        for m in metas:
            if is_excluded(m):
                excl_cnt += 1
                continue
            pk, pname = get_valid_last_pi(m, cfg["last_aff_kw"])
            if not pk:
                continue
            if pk in seen_ring3_pis or pk in hub_pis:
                continue
            hub_pis.add(pk)
            m["pi_key"] = pk
            m["pi_name"] = pname
            m["author_role"] = f"corresponding_last ({len(m['authors'])}/{len(m['authors'])})"
            candidates.append(m)

        candidates.sort(key=lambda x: (-(10 if x.get("supps_xml") else 0) - (5 if (x.get("doi") or "").startswith("10.1038/") else 0), -int(x.get("year") or 0)))

        selected = []
        wb_count = 0
        target = cfg["target_pis"]
        idx = 0
        while wb_count < target and idx < len(candidates):
            batch = candidates[idx : idx + 10]
            idx += 10
            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
                futs = [ex.submit(harvest_paper_artifacts, c, cfg["hub_id"]) for c in batch]
                for fut in as_completed(futs):
                    try:
                        res = fut.result()
                        if is_excluded(res):
                            continue
                        if res["n_workbooks"] > 0:
                            if wb_count < target:
                                selected.append(res)
                                mark_seen(res)
                                seen_ring3_pis.add(res["pi_key"])
                                wb_count += 1
                        elif res.get("xml_path") and len(selected) < target + 5:
                            res["aux_xml_only"] = True
                            selected.append(res)
                            mark_seen(res)
                            seen_ring3_pis.add(res["pi_key"])
                    except Exception:
                        pass
        print(f"[{cfg['hub_id']}] wb_papers={wb_count}/{target}, total_papers={len(selected)}, excl={excl_cnt}", flush=True)
        manifest["hubs"].append({
            "hub_id": cfg["hub_id"],
            "arm": "Arm 3 — Sister CAMS Institutes",
            "label_zh": cfg["label_zh"],
            "raw_pmc_hits": len(pmc_ids),
            "excluded_overlap": excl_cnt,
            "papers": selected,
        })

    # Strip verbose author lists to keep manifest compact
    for h in manifest["hubs"]:
        for p in h["papers"]:
            p.pop("all_aff_text", None)
            p.pop("authors", None)
    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"\n[DONE] Saved manifest to {MANIFEST}", flush=True)


if __name__ == "__main__":
    run_harvest()
