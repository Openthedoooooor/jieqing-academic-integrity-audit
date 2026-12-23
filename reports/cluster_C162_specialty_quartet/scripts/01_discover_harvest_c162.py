#!/usr/bin/env python3
"""Cluster C162 Step 1: Discovery, Ring-3 PI Deduplication & Harvesting via NCBI E-utilities.

4 National #1 Specialty Flagship Hospitals (2021-2026 OA):
  H1: West China Hospital of Stomatology, Sichuan University (WCHS_SCU)
  H2: Shanghai Ninth People's Hospital, SJTU School of Medicine (SH9H_SJTU)
  H3: Beijing Jishuitan Hospital (BJST_ORTHO)
  H4: Beijing Children's Hospital, Capital Medical University (BCH_CCMU)

Strict rules:
- Batched NCBI E-utilities (esearch / efetch db=pmc) with >=0.4s polite backoff (NO EuropePMC).
- Direct Springer-Nature (static-content.springer.com), PLOS, BMC, and PMC OA supplement downloads.
- Strict exclusion against local_exclusion_c162.json + C146 + M15 exclusion sets.
- Strict Ring-3: 1 paper per distinct primary-last PI whose affiliation matches the target hospital.
- Verify ZIP magic (PK\\x03\\x04) / OLE2 magic (\\xD0\\xCF\\x11\\xE0) and unpack .zip recursively.
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import requests

WORK = Path.home() / "audit_C162_specialty_quartet"
XML_DIR = WORK / "xml_raw"
DL_DIR = WORK / "downloads"
WORK.mkdir(parents=True, exist_ok=True)
XML_DIR.mkdir(parents=True, exist_ok=True)
DL_DIR.mkdir(parents=True, exist_ok=True)

EUTILS_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/1.0 (mailto:audit-research@example.org)"
}

TARGET_EXCEL_PIS_PER_HUB = 20
TARGET_TOTAL_XML_PER_HUB = 35  # Includes Excel-targeted + additional clinical XML papers

HUBS: List[Dict[str, Any]] = [
    {
        "hub_id": "WCHS_SCU",
        "name_en": "West China Hospital of Stomatology, Sichuan University",
        "name_zh": "四川大学华西口腔医院",
        "specialty": "Stomatology / Oral Medicine",
        "esearch_query": (
            '("West China Hospital of Stomatology"[Affiliation] OR '
            '"West China School of Stomatology"[Affiliation] OR '
            '"State Key Laboratory of Oral Diseases"[Affiliation]) '
            'AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]'
        ),
        "affil_re": re.compile(
            r"West\s+China\s+(?:Hospital|School)\s+of\s+Stomatology|"
            r"State\s+Key\s+Laboratory\s+of\s+Oral\s+Diseases",
            re.I,
        ),
    },
    {
        "hub_id": "SH9H_SJTU",
        "name_en": "Shanghai Ninth People's Hospital, SJTU School of Medicine",
        "name_zh": "上海交通大学医学院附属第九人民医院",
        "specialty": "Oral/Maxillofacial, Plastic Surgery & Orthopedics",
        "esearch_query": (
            '("Shanghai Ninth People\'s Hospital"[Affiliation] OR '
            '"Ninth People\'s Hospital, Shanghai Jiao Tong"[Affiliation] OR '
            '"Shanghai 9th People\'s Hospital"[Affiliation]) '
            'AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]'
        ),
        "affil_re": re.compile(
            r"(?:Shanghai\s+)?(?:Ninth|9th)\s+People['’]?s\s+Hospital.*?(?:Shanghai|Jiao\s*Tong|SJTU)|"
            r"Shanghai\s+(?:Ninth|9th)\s+People['’]?s\s+Hospital",
            re.I | re.S,
        ),
    },
    {
        "hub_id": "BJST_ORTHO",
        "name_en": "Beijing Jishuitan Hospital",
        "name_zh": "北京积水潭医院",
        "specialty": "Orthopedics & Traumatology",
        "esearch_query": (
            '("Beijing Jishuitan Hospital"[Affiliation] OR '
            '"Jishuitan Hospital"[Affiliation]) '
            'AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]'
        ),
        "affil_re": re.compile(r"(?:Beijing\s+)?Jishuitan\s+Hospital", re.I),
    },
    {
        "hub_id": "BCH_CCMU",
        "name_en": "Beijing Children's Hospital, Capital Medical University",
        "name_zh": "首都医科大学附属北京儿童医院",
        "specialty": "Pediatrics",
        "esearch_query": (
            '("Beijing Children\'s Hospital"[Affiliation] AND '
            '("Capital Medical University"[Affiliation] OR "National Center for Children\'s Health"[Affiliation])) '
            'AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]'
        ),
        "affil_re": re.compile(r"Beijing\s+Children['’]?s\s+Hospital", re.I),
    },
]

# Source-data-rich OA journal boost query (Nature family, BMC, PLOS, eLife, Bone Res, IJOS, STTT)
SOURCE_DATA_JOURNAL_FILTER = (
    'AND ("Nature communications"[Journal] OR "Communications biology"[Journal] OR '
    '"Scientific reports"[Journal] OR "Bone research"[Journal] OR '
    '"International journal of oral science"[Journal] OR '
    '"Signal transduction and targeted therapy"[Journal] OR '
    '"Cell discovery"[Journal] OR "Nature aging"[Journal] OR '
    '"Journal of orthopaedic translation"[Journal] OR '
    '"Bioactive materials"[Journal] OR "Military Medical Research"[Journal] OR '
    '"Experimental & molecular medicine"[Journal] OR '
    '"PLoS biology"[Journal] OR "PLoS medicine"[Journal] OR '
    '"BMC medicine"[Journal] OR "eLife"[Journal])'
)

SESSION = requests.Session()
SESSION.headers.update(HEADERS)


def polite_get(url: str, params: Optional[dict] = None, timeout: int = 30, retries: int = 3) -> Optional[requests.Response]:
    for attempt in range(retries):
        try:
            time.sleep(0.42 + random.uniform(0.05, 0.15))
            r = SESSION.get(url, params=params, timeout=timeout, allow_redirects=True)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return r
        except Exception:
            time.sleep(1.2 * (attempt + 1))
    return None


def norm_doi(s: str) -> str:
    if not s:
        return ""
    v = s.strip().lower()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if v.startswith(p):
            v = v[len(p):].strip()
    return v if v.startswith("10.") else ""


def norm_pmcid(s: str) -> str:
    m = re.search(r"(PMC\d{5,9})", str(s or ""), re.I)
    return m.group(1).upper() if m else ""


def norm_pmid(s: str) -> str:
    m = re.search(r"(\d{6,9})", str(s or ""))
    return m.group(1) if m else ""


def load_merged_exclusion() -> Tuple[Set[str], Set[str], Set[str]]:
    dois, pmids, pmcids = set(), set(), set()
    sources = [
        WORK / "local_exclusion_c162.json",
        Path.home() / "audit_C146" / "exclusion_set.json",
        Path.home() / "audit_M15_global_excel_4region" / "global_exclusion_m15.json",
        Path.home() / "audit_C143" / "global_exclusion.json",
    ]
    loaded = []
    for p in sources:
        if not p.exists():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8", errors="replace"))
            loaded.append(p.name)
            for k in ("dois", "doi", "excluded_dois"):
                if isinstance(data.get(k), list):
                    for x in data[k]:
                        nd = norm_doi(str(x))
                        if nd:
                            dois.add(nd)
            for k in ("pmids", "pmid", "excluded_pmids"):
                if isinstance(data.get(k), list):
                    for x in data[k]:
                        np = norm_pmid(str(x))
                        if np:
                            pmids.add(np)
            for k in ("pmcids", "pmcid", "excluded_pmcids"):
                if isinstance(data.get(k), list):
                    for x in data[k]:
                        nc = norm_pmcid(str(x))
                        if nc:
                            pmcids.add(nc)
        except Exception as e:
            print(f"[WARN] Could not parse {p}: {e}")
    merged_path = WORK / "merged_exclusion_c162.json"
    merged_path.write_text(
        json.dumps(
            {
                "sources": loaded,
                "dois": sorted(dois),
                "pmids": sorted(pmids),
                "pmcids": sorted(pmcids),
            }
        ),
        encoding="utf-8",
    )
    print(f"[EXCL] Merged {loaded}: DOIs={len(dois)}, PMIDs={len(pmids)}, PMCIDs={len(pmcids)}")
    return dois, pmids, pmcids


def esearch_pmc(query: str, retmax: int = 120) -> List[str]:
    r = polite_get(
        f"{EUTILS_BASE}/esearch.fcgi",
        params={
            "db": "pmc",
            "term": query,
            "retmax": str(retmax),
            "sort": "pub+date",
            "retmode": "json",
        },
        timeout=30,
    )
    if not r or r.status_code != 200:
        return []
    try:
        ids = r.json().get("esearchresult", {}).get("idlist", [])
        return [f"PMC{x}" if not str(x).upper().startswith("PMC") else str(x).upper() for x in ids]
    except Exception:
        return []


def efetch_pmc_batch(pmcids: List[str]) -> Dict[str, str]:
    """Fetch full-text JATS XML in batches of 10 via NCBI efetch."""
    out: Dict[str, str] = {}
    batch_size = 10
    for i in range(0, len(pmcids), batch_size):
        chunk = [c.replace("PMC", "") for c in pmcids[i : i + batch_size]]
        r = polite_get(
            f"{EUTILS_BASE}/efetch.fcgi",
            params={"db": "pmc", "id": ",".join(chunk), "retmode": "xml"},
            timeout=60,
        )
        if not r or r.status_code != 200:
            continue
        raw = r.text
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue
        for art in root.findall(".//article"):
            pmcid = ""
            for aid in art.findall(".//front/article-meta/article-id"):
                if aid.get("pub-id-type") in ("pmc", "pmcid"):
                    pmcid = norm_pmcid(aid.text or "")
                    break
            if pmcid:
                out[pmcid] = ET.tostring(art, encoding="unicode")
    return out


def parse_article_meta(xml_str: str, affil_re: re.Pattern) -> Dict[str, Any]:
    meta: Dict[str, Any] = {
        "pmcid": "",
        "pmid": "",
        "doi": "",
        "title": "",
        "journal": "",
        "year": "",
        "last_author": "",
        "last_author_affil": "",
        "last_author_matches_hub": False,
        "has_table_wrap": False,
        "n_table_wraps": 0,
        "supp_links": [],
        "is_retracted_meta": False,
    }
    try:
        root = ET.fromstring(xml_str)
    except Exception:
        return meta

    art_meta = root.find(".//front/article-meta")
    if art_meta is None:
        return meta

    for aid in art_meta.findall("article-id"):
        t = aid.get("pub-id-type")
        txt = (aid.text or "").strip()
        if t in ("pmc", "pmcid"):
            meta["pmcid"] = norm_pmcid(txt)
        elif t == "pmid":
            meta["pmid"] = norm_pmid(txt)
        elif t == "doi":
            meta["doi"] = norm_doi(txt)

    jtitle = root.find(".//front/journal-meta/journal-title-group/journal-title")
    if jtitle is not None:
        meta["journal"] = "".join(jtitle.itertext()).strip()

    atitle = art_meta.find("title-group/article-title")
    if atitle is not None:
        meta["title"] = " ".join("".join(atitle.itertext()).split())
        if re.search(r"^(?:retracted|retraction|withdrawn|corrigendum|erratum|expression of concern)\b", meta["title"], re.I):
            meta["is_retracted_meta"] = True

    for pdate in art_meta.findall("pub-date"):
        y = pdate.find("year")
        if y is not None and y.text and re.match(r"^20\d\d$", y.text.strip()):
            meta["year"] = y.text.strip()
            break

    # Build affiliation lookup map
    aff_map: Dict[str, str] = {}
    for aff in root.findall(".//front/article-meta//aff"):
        aid = aff.get("id") or ""
        txt = " ".join("".join(aff.itertext()).split())
        if aid:
            aff_map[aid] = txt

    # Extract authors (prefer last author / corresponding author)
    authors = []
    for c in art_meta.findall(".//contrib-group/contrib[@contrib-type='author']"):
        sn = c.find("name/surname")
        gn = c.find("name/given-names")
        surname = (sn.text or "").strip() if sn is not None else ""
        given = (gn.text or "").strip() if gn is not None else ""
        full = f"{given} {surname}".strip()
        if not full:
            continue
        aff_txts = []
        for xref in c.findall("xref[@ref-type='aff']"):
            rid = xref.get("rid") or ""
            for rpart in rid.split():
                if rpart in aff_map:
                    aff_txts.append(aff_map[rpart])
        for inline_aff in c.findall("aff"):
            aff_txts.append(" ".join("".join(inline_aff.itertext()).split()))
        is_corr = c.get("corresp") == "yes" or any(x.get("ref-type") == "corresp" for x in c.findall("xref"))
        authors.append({"name": full, "surname": surname, "given": given, "aff": " | ".join(aff_txts), "is_corr": is_corr})

    if authors:
        # Strict Ring-3: last author MUST match hub affiliation
        last = authors[-1]
        meta["last_author"] = last["name"]
        meta["last_author_affil"] = last["aff"]
        # Also allow fallback if aff map was empty on contrib but document has only 1 affiliation
        aff_to_check = last["aff"]
        if not aff_to_check and len(aff_map) == 1:
            aff_to_check = next(iter(aff_map.values()))
        meta["last_author_matches_hub"] = bool(affil_re.search(aff_to_check))
        meta["n_authors"] = len(authors)

    # Tables
    tws = root.findall(".//table-wrap")
    meta["n_table_wraps"] = len(tws)
    meta["has_table_wrap"] = len(tws) > 0

    # Supplementary material links
    xlink_ns = "{http://www.w3.org/1999/xlink}href"
    supp_files: List[Dict[str, str]] = []
    seen_href: Set[str] = set()
    for sm in root.findall(".//supplementary-material"):
        label = " ".join("".join((sm.find("label") or ET.Element("x")).itertext()).split())
        cap = " ".join("".join((sm.find("caption") or ET.Element("x")).itertext()).split())[:200]
        for med in sm.findall(".//media"):
            href = (med.get(xlink_ns) or "").strip()
            if not href or href in seen_href:
                continue
            low = href.lower()
            if any(low.endswith(ext) for ext in (".xlsx", ".xls", ".zip", ".rar")):
                seen_href.add(href)
                supp_files.append({"href": href, "label": label, "caption": cap})
    meta["supp_links"] = supp_files
    return meta


def build_download_urls(meta: Dict[str, Any], href: str) -> List[str]:
    urls: List[str] = []
    if href.startswith("http"):
        urls.append(href)
    else:
        pmcid = meta["pmcid"]
        # PMC OA bin URL
        urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{href}")
        urls.append(f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{href}")
        # Direct Springer-Nature / BMC static-content URL if DOI is 10.1038 / 10.1186 / 10.1007
        doi = meta.get("doi", "")
        if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
            art_id = doi.split("/", 1)[1]
            urls.append(f"https://static-content.springer.com/esm/art%3A10.{doi.split('/',1)[0][3:]}%2F{urllib.parse.quote(art_id, safe='')}/MediaObjects/{href}")
    return urls


def fetch_springer_nature_moesm_links(doi: str) -> List[str]:
    """Fetch Source Data links directly from nature.com / springer.com HTML for 10.1038/10.1186."""
    if not doi.startswith(("10.1038/", "10.1186/")):
        return []
    art_id = doi.split("/", 1)[1]
    if doi.startswith("10.1038/"):
        page_url = f"https://www.nature.com/articles/{art_id}"
    else:
        page_url = f"https://doi.org/{doi}"
    r = polite_get(page_url, timeout=25, retries=2)
    if not r or r.status_code != 200:
        return []
    html = r.text
    # Extract static-content.springer.com / media.springernature.com xlsx/xls/zip/rar links
    links = re.findall(
        r'https://(?:static-content\.springer\.com|media\.springernature\.com)/[^\s"\'<>]+?\.(?:xlsx|xls|zip|rar)',
        html,
        re.I,
    )
    # Deduplicate preserving order; prefer MOESM / Source Data
    seen = set()
    out = []
    for u in links:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def is_valid_excel_or_archive(data: bytes) -> Optional[str]:
    if len(data) < 512:
        return None
    if data[:4] == b"PK\x03\x04":
        return "zip_or_xlsx"
    if data[:8] == b"\xD0\xCF\x11\xE0\xA1\xB1\x1A\xE1":
        return "ole2_xls"
    if data[:6] in (b"Rar!\x1a\x07",):
        return "rar"
    return None


def download_and_unpack(url_candidates: List[str], dest_dir: Path, fname_hint: str) -> List[str]:
    saved_paths: List[str] = []
    clean_name = re.sub(r"[^A-Za-z0-9._\-]", "_", fname_hint)[:120]
    if not clean_name:
        clean_name = hashlib.md5(url_candidates[0].encode()).hexdigest()[:12] + ".xlsx"
    for url in url_candidates:
        r = polite_get(url, timeout=40, retries=2)
        if not r or r.status_code != 200:
            continue
        data = r.content
        kind = is_valid_excel_or_archive(data)
        if not kind:
            continue
        dest_dir.mkdir(parents=True, exist_ok=True)
        out_path = dest_dir / clean_name
        out_path.write_bytes(data)
        if clean_name.lower().endswith(".zip"):
            try:
                unpack_dir = dest_dir / (out_path.stem + "_unpacked")
                unpack_dir.mkdir(parents=True, exist_ok=True)
                with zipfile.ZipFile(out_path, "r") as zf:
                    for member in zf.namelist():
                        mlow = member.lower()
                        if mlow.endswith((".xlsx", ".xls", ".zip")) and "__macosx" not in mlow:
                            base_m = Path(member).name
                            if not base_m:
                                continue
                            m_bytes = zf.read(member)
                            mk = is_valid_excel_or_archive(m_bytes)
                            if mk:
                                mp = unpack_dir / re.sub(r"[^A-Za-z0-9._\-]", "_", base_m)[:120]
                                mp.write_bytes(m_bytes)
                                saved_paths.append(str(mp))
                saved_paths.append(str(out_path))
                return saved_paths
            except Exception:
                pass
        saved_paths.append(str(out_path))
        return saved_paths
    return saved_paths


def norm_pi_key(name: str) -> str:
    return re.sub(r"[^a-z]", "", (name or "").lower())


def process_hub(hub: Dict[str, Any], excl_dois: Set[str], excl_pmids: Set[str], excl_pmcids: Set[str]) -> Dict[str, Any]:
    hid = hub["hub_id"]
    print(f"\n=== Discovering {hid}: {hub['name_en']} ===")
    hub_xml_dir = XML_DIR / hid
    hub_dl_dir = DL_DIR / hid
    hub_xml_dir.mkdir(parents=True, exist_ok=True)
    hub_dl_dir.mkdir(parents=True, exist_ok=True)

    # Query 1: Source-data-rich journals first
    q_sd = f"{hub['esearch_query']} {SOURCE_DATA_JOURNAL_FILTER}"
    sd_ids = esearch_pmc(q_sd, retmax=100)
    # Query 2: General OA papers (for clinical XML table rules & backup)
    gen_ids = esearch_pmc(hub["esearch_query"], retmax=80)

    seen_q = set()
    ordered_ids = []
    for pid in sd_ids + gen_ids:
        if pid in excl_pmcids or pid in seen_q:
            continue
        seen_q.add(pid)
        ordered_ids.append(pid)

    print(f"[{hid}] esearch: sd={len(sd_ids)}, gen={len(gen_ids)}, candidate_non_excl={len(ordered_ids)}")

    # Fetch XML in batches up to 90 candidates (enough to get 20+ distinct primary-last PIs)
    fetch_ids = ordered_ids[:90]
    xml_map = efetch_pmc_batch(fetch_ids)
    print(f"[{hid}] efetch returned {len(xml_map)} full-text JATS XMLs")

    selected_papers: List[Dict[str, Any]] = []
    seen_pi: Set[str] = set()
    seen_doi: Set[str] = set()
    seen_pmid: Set[str] = set()
    skipped_excl = 0
    skipped_affil = 0
    skipped_dup_pi = 0
    skipped_retracted = 0

    for pmcid in fetch_ids:
        xml_str = xml_map.get(pmcid)
        if not xml_str:
            continue
        meta = parse_article_meta(xml_str, hub["affil_re"])
        if not meta["pmcid"]:
            meta["pmcid"] = pmcid
        if meta["is_retracted_meta"]:
            skipped_retracted += 1
            continue
        if meta["doi"] in excl_dois or meta["pmid"] in excl_pmids or meta["pmcid"] in excl_pmcids:
            skipped_excl += 1
            continue
        if meta["doi"] and meta["doi"] in seen_doi:
            continue
        if meta["pmid"] and meta["pmid"] in seen_pmid:
            continue
        if not meta["last_author_matches_hub"]:
            skipped_affil += 1
            continue
        pik = norm_pi_key(meta["last_author"])
        if not pik or pik in seen_pi:
            skipped_dup_pi += 1
            continue

        # Save XML
        xml_path = hub_xml_dir / f"{meta['pmcid']}.xml"
        xml_path.write_text(xml_str, encoding="utf-8")
        meta["hub_id"] = hid
        meta["xml_path"] = str(xml_path)
        meta["downloaded_files"] = []
        meta["excel_source"] = "none"

        seen_pi.add(pik)
        if meta["doi"]:
            seen_doi.add(meta["doi"])
        if meta["pmid"]:
            seen_pmid.add(meta["pmid"])
        selected_papers.append(meta)

        if len(selected_papers) >= TARGET_TOTAL_XML_PER_HUB:
            break

    print(
        f"[{hid}] Ring-3 distinct PIs selected={len(selected_papers)} "
        f"(skipped: excl={skipped_excl}, affil={skipped_affil}, dup_pi={skipped_dup_pi}, retract_meta={skipped_retracted})"
    )

    # Download Source Data Excel/ZIP/RAR for up to TARGET_EXCEL_PIS_PER_HUB (prioritizing Springer-Nature & PMC supp links)
    excel_papers_ok = 0
    for meta in selected_papers:
        if excel_papers_ok >= TARGET_EXCEL_PIS_PER_HUB:
            break
        pdir = hub_dl_dir / meta["pmcid"]
        dl_files: List[str] = []

        # 1) Direct Springer-Nature / BMC MOESM links (fast, reliable, has Source Data)
        if meta["doi"].startswith(("10.1038/", "10.1186/")):
            sn_links = fetch_springer_nature_moesm_links(meta["doi"])
            # Prefer Source Data / MOESM files (max 5 files per paper to stay polite & fast)
            prioritized = sorted(
                sn_links,
                key=lambda u: (0 if "source" in u.lower() else 1, 0 if u.lower().endswith(".xlsx") else 1, u),
            )[:5]
            for u in prioritized:
                fname = urllib.parse.unquote(u.split("/")[-1].split("?")[0])
                got = download_and_unpack([u], pdir, fname)
                if got:
                    dl_files.extend(got)
                    meta["excel_source"] = "springer_nature_direct"

        # 2) Fallback: PMC supplementary material links
        if not dl_files and meta["supp_links"]:
            prioritized_supp = sorted(
                meta["supp_links"],
                key=lambda s: (0 if "source" in (s["label"] + " " + s["caption"] + " " + s["href"]).lower() else 1,
                               0 if s["href"].lower().endswith(".xlsx") else 1),
            )[:5]
            for s in prioritized_supp:
                urls = build_download_urls(meta, s["href"])
                fname = Path(s["href"]).name
                got = download_and_unpack(urls, pdir, fname)
                if got:
                    dl_files.extend(got)
                    meta["excel_source"] = "pmc_supp"

        if dl_files:
            meta["downloaded_files"] = sorted(set(dl_files))
            excel_papers_ok += 1

    print(f"[{hid}] Downloaded valid Excel/Archive Source Data for {excel_papers_ok}/{len(selected_papers)} distinct PI papers")
    return {
        "hub_id": hid,
        "name_en": hub["name_en"],
        "name_zh": hub["name_zh"],
        "specialty": hub["specialty"],
        "esearch_sd_count": len(sd_ids),
        "esearch_gen_count": len(gen_ids),
        "efetch_xml_count": len(xml_map),
        "selected_ring3_papers": len(selected_papers),
        "excel_papers_downloaded": excel_papers_ok,
        "skipped": {
            "excl": skipped_excl,
            "affil_mismatch": skipped_affil,
            "dup_pi": skipped_dup_pi,
            "retract_meta": skipped_retracted,
        },
        "papers": selected_papers,
    }


def main():
    excl_dois, excl_pmids, excl_pmcids = load_merged_exclusion()
    hub_results = []
    # Run sequentially across 4 hubs so NCBI E-utilities stays strictly polite (~2 req/s)
    for hub in HUBS:
        res = process_hub(hub, excl_dois, excl_pmids, excl_pmcids)
        hub_results.append(res)

    # Zero-overlap assertion
    all_dois, all_pmids, all_pmcids = set(), set(), set()
    for hr in hub_results:
        for p in hr["papers"]:
            if p["doi"]:
                all_dois.add(p["doi"])
            if p["pmid"]:
                all_pmids.add(p["pmid"])
            if p["pmcid"]:
                all_pmcids.add(p["pmcid"])

    doi_ov = len(all_dois & excl_dois)
    pmid_ov = len(all_pmids & excl_pmids)
    pmcid_ov = len(all_pmcids & excl_pmcids)
    assert doi_ov == 0 and pmid_ov == 0 and pmcid_ov == 0, f"OVERLAP DETECTED: doi={doi_ov}, pmid={pmid_ov}, pmcid={pmcid_ov}"

    manifest = {
        "cluster_id": "C162",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "zero_overlap_assertions": {
            "doi_overlap": doi_ov,
            "pmid_overlap": pmid_ov,
            "pmcid_overlap": pmcid_ov,
        },
        "totals": {
            "ring3_papers_total": sum(h["selected_ring3_papers"] for h in hub_results),
            "excel_papers_downloaded": sum(h["excel_papers_downloaded"] for h in hub_results),
            "workbooks_downloaded": sum(
                len([f for f in p["downloaded_files"] if f.lower().endswith((".xlsx", ".xls"))])
                for h in hub_results
                for p in h["papers"]
            ),
        },
        "hubs": hub_results,
    }
    out_path = WORK / "manifest_c162.json"
    out_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[DONE] Saved {out_path}")
    print(json.dumps(manifest["totals"], indent=2))
    print(json.dumps(manifest["zero_overlap_assertions"], indent=2))


if __name__ == "__main__":
    main()
