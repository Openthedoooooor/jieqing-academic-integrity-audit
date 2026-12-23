#!/usr/bin/env python3
"""
Cluster C169 Step 1: Discover 2022-2026 OA Source Data papers for 4 unaudited universities:
  1. HNU    - Hunan University (985)
  2. NEU    - Northeastern University, Shenyang China (985)
  3. BUCT   - Beijing University of Chemical Technology
  4. NJTech - Nanjing Tech University (formerly Nanjing University of Technology)

Uses batched NCBI E-utilities (esearch/efetch db=pmc) with polite 0.4s backoff.
Enforces strict 1 paper / distinct primary-last PI, strict affiliation matching,
and zero overlap against global exclusion set (excl.json).
Downloads JATS XML + Source Data (.xlsx/.xls/.zip/.rar) via direct Springer-Nature,
PLOS, BMC, eLife, and PMC instance URLs.
"""
import argparse
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

HEADERS = {
    "User-Agent": "ScientificIntegrityAudit/2.0 (mailto:audit-research@example.org)"
}

EUTILS_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

HUB_QUERIES = {
    "HNU": (
        '("Hunan University"[Affiliation] NOT "Hunan Normal University"[Affiliation] '
        'NOT "Hunan Agricultural University"[Affiliation] NOT "Hunan University of Chinese Medicine"[Affiliation] '
        'NOT "Hunan University of Science and Technology"[Affiliation] NOT "Hunan University of Technology"[Affiliation] '
        'NOT "Central South University"[Affiliation] NOT "South China University of Technology"[Affiliation])'
    ),
    "NEU": (
        '("Northeastern University"[Affiliation] AND ("Shenyang"[Affiliation] OR "Liaoning"[Affiliation] OR "China"[Affiliation]) '
        'NOT "Boston"[Affiliation] NOT "Massachusetts"[Affiliation] NOT "Huntington"[Affiliation])'
    ),
    "BUCT": '("Beijing University of Chemical Technology"[Affiliation])',
    "NJTech": (
        '("Nanjing Tech University"[Affiliation] OR ("Nanjing University of Technology"[Affiliation] '
        'NOT "Nanjing University of Science and Technology"[Affiliation] '
        'NOT "Nanjing University of Information Science and Technology"[Affiliation] '
        'NOT "Nanjing University of Aeronautics"[Affiliation] '
        'NOT "Nanjing University of Posts"[Affiliation]))'
    ),
}

HIGH_YIELD_JOURNALS = (
    '("Nature Communications"[Journal] OR "Communications Biology"[Journal] OR '
    '"Communications Chemistry"[Journal] OR "Communications Materials"[Journal] OR '
    '"Communications Medicine"[Journal] OR "Scientific Reports"[Journal] OR '
    '"Nature Chemical Biology"[Journal] OR "Nature Chemistry"[Journal] OR '
    '"Nature Materials"[Journal] OR "Nature Nanotechnology"[Journal] OR '
    '"Nature Catalysis"[Journal] OR "Nature Synthesis"[Journal] OR '
    '"Nature Energy"[Journal] OR "Nature Sustainability"[Journal] OR '
    '"Nature Biotechnology"[Journal] OR "Nature Biomedical Engineering"[Journal] OR '
    '"Nature Cell Biology"[Journal] OR "Nature Cancer"[Journal] OR '
    '"Nature Metabolism"[Journal] OR "Nature Immunology"[Journal] OR '
    '"Nature Aging"[Journal] OR "Nature Plants"[Journal] OR '
    '"Nature Microbiology"[Journal] OR "Nature Genetics"[Journal] OR '
    '"Nature Ecology & Evolution"[Journal] OR "Nature Geoscience"[Journal] OR '
    '"npj Computational Materials"[Journal] OR "npj Biofilms and Microbiomes"[Journal] OR '
    '"npj Materials Degradation"[Journal] OR "npj Regenerative Medicine"[Journal] OR '
    '"npj Precision Oncology"[Journal] OR "npj Clean Water"[Journal] OR '
    '"PLoS Biology"[Journal] OR "eLife"[Journal] OR '
    '"Cell Discovery"[Journal] OR "Signal Transduction and Targeted Therapy"[Journal] OR '
    '"Cell Research"[Journal] OR "Bone Research"[Journal] OR '
    '"BMC Biology"[Journal] OR "BMC Medicine"[Journal] OR "Genome Biology"[Journal] OR '
    '"Science Advances"[Journal] OR "Journal of Clinical Investigation"[Journal] OR '
    '"Microbial Cell Factories"[Journal] OR "Biotechnology for Biofuels and Bioproducts"[Journal] OR '
    '"Biomaterials Research"[Journal] OR "Journal of Nanobiotechnology"[Journal] OR '
    '"Molecular Cancer"[Journal] OR "Theranostics"[Journal] OR '
    '"Journal of Hematology & Oncology"[Journal] OR "Nucleic Acids Research"[Journal] OR '
    '"Environmental Science and Ecotechnology"[Journal] OR "Bioactive Materials"[Journal])'
)

HUB_POS_RE = {
    "HNU": re.compile(r"\bhunan\s+university\b", re.I),
    "NEU": re.compile(r"\bnortheastern\s+university\b", re.I),
    "BUCT": re.compile(r"\bbeijing\s+university\s+of\s+chemical\s+technology\b", re.I),
    "NJTech": re.compile(r"\bnanjing\s+(?:tech\s+university|university\s+of\s+technology)\b", re.I),
}

HUB_NEG_RE = {
    "HNU": re.compile(
        r"hunan\s+(?:normal|agricultural|first\s+normal|university\s+of\s+(?:chinese|science|technology|arts|commerce|finance|medicine))"
        r"|central\s+south\s+university|south\s+china\s+university\s+of\s+technology",
        re.I,
    ),
    "NEU": re.compile(r"\bboston\b|\bmassachusetts\b|\bhuntington\b|\b,?\s*ma\s+02115\b|\bnorthwestern\s+university\b", re.I),
    "BUCT": re.compile(r"beijing\s+university\s+of\s+(?:technology|chinese|posts|agriculture)", re.I),
    "NJTech": re.compile(
        r"nanjing\s+university\s+of\s+(?:science|information|aeronautics|posts|chinese|finance|traditional)"
        r"|nanjing\s+(?:normal|agricultural|forestry|medical)\s+university",
        re.I,
    ),
}

_last_eutils = 0.0


def norm_doi(s):
    if not s:
        return ""
    s = str(s).strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s.strip(" .,;")


def polite_get(url, params=None, timeout=30, min_gap=0.4, stream=False, tries=3):
    global _last_eutils
    is_ncbi = "ncbi.nlm.nih.gov" in url
    for attempt in range(tries):
        if is_ncbi:
            now = time.time()
            wait = min_gap - (now - _last_eutils)
            if wait > 0:
                time.sleep(wait)
            _last_eutils = time.time()
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=timeout, stream=stream)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1) + random.uniform(0.1, 0.5))
                continue
            return r
        except Exception:
            if attempt + 1 == tries:
                return None
            time.sleep(1.5 * (attempt + 1))
    return None


def esearch_pmc(query, retmax=300):
    params = {
        "db": "pmc",
        "term": query,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    }
    r = polite_get(f"{EUTILS_BASE}/esearch.fcgi", params=params, timeout=40)
    if not r or r.status_code != 200:
        return []
    data = r.json()
    return data.get("esearchresult", {}).get("idlist", [])


def efetch_pmc_xml_batch(pmc_ids):
    """Fetch batch of PMC JATS XMLs; returns dict pmcid -> raw xml bytes."""
    out = {}
    if not pmc_ids:
        return out
    params = {
        "db": "pmc",
        "id": ",".join(str(x) for x in pmc_ids),
        "retmode": "xml",
    }
    r = polite_get(f"{EUTILS_BASE}/efetch.fcgi", params=params, timeout=90, min_gap=0.45)
    if not r or r.status_code != 200:
        return out
    text = r.text
    # Split <article ...> ... </article> safely
    try:
        root = ET.fromstring(r.content)
        if root.tag.endswith("article"):
            articles = [root]
        else:
            articles = [el for el in root if el.tag.endswith("article")]
        for art in articles:
            pmcid = ""
            for aid in art.findall(".//{*}article-id"):
                pt = aid.attrib.get("pub-id-type", "")
                if pt in ("pmc", "pmcid"):
                    val = (aid.text or "").strip()
                    mv = re.search(r"(\d{5,})", val)
                    if mv:
                        pmcid = f"PMC{mv.group(1)}"
                        break
            if pmcid:
                out[pmcid] = ET.tostring(art, encoding="utf-8")
    except Exception:
        # fallback regex split
        for m in re.finditer(rb"(<article\b.*?</article>)", r.content, re.S):
            chunk = m.group(1)
            mid = re.search(rb'pub-id-type="pmc(?:id)?"[^>]*>[^<]*?(\d{5,})', chunk)
            if mid:
                pmcid = "PMC" + mid.group(1).decode()
                out[pmcid] = chunk
    return out


def strip_ns(tag):
    return tag.split("}", 1)[-1] if "}" in tag else tag


def get_text(el):
    if el is None:
        return ""
    return " ".join("".join(el.itertext()).split())


def parse_article_meta(xml_bytes, hub):
    """Parse DOI, PMID, PMCID, title, journal, year, corresponding/last PI, strict affiliation check, and SI links."""
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return None

    meta = root.find(".//{*}article-meta")
    if meta is None:
        return None

    doi, pmid, pmcid = "", "", ""
    for aid in meta.findall("{*}article-id"):
        t = aid.attrib.get("pub-id-type", "")
        val = (aid.text or "").strip()
        if t == "doi":
            doi = norm_doi(val)
        elif t == "pmid":
            pmid = re.sub(r"\D", "", val)
        elif t in ("pmc", "pmcid"):
            mv = re.search(r"(\d{5,})", val)
            if mv:
                pmcid = f"PMC{mv.group(1)}"

    title = get_text(meta.find(".//{*}article-title"))
    journal = get_text(root.find(".//{*}journal-title"))

    year = 0
    for pd in meta.findall("{*}pub-date"):
        y = pd.find("{*}year")
        if y is not None and (y.text or "").strip().isdigit():
            yv = int(y.text.strip())
            if 2020 <= yv <= 2026:
                year = yv
                break
    if year < 2022:
        return None

    # Build affiliation map
    aff_map = {}
    for aff in meta.findall(".//{*}aff"):
        aid = aff.attrib.get("id", "")
        txt = get_text(aff)
        if aid:
            aff_map[aid] = txt

    # Collect authors in order
    authors = []
    for contrib in meta.findall(".//{*}contrib-group/{*}contrib"):
        if contrib.attrib.get("contrib-type", "") != "author":
            continue
        name_el = contrib.find("{*}name")
        if name_el is None:
            continue
        surname = get_text(name_el.find("{*}surname"))
        given = get_text(name_el.find("{*}given-names"))
        if not surname:
            continue
        is_corresp = contrib.attrib.get("corresp", "").lower() == "yes"
        aff_texts = []
        for xref in contrib.findall("{*}xref"):
            rt = xref.attrib.get("ref-type", "")
            rid = xref.attrib.get("rid", "")
            if rt == "corresp":
                is_corresp = True
            elif rt == "aff" and rid:
                for sub_id in rid.split():
                    if sub_id in aff_map:
                        aff_texts.append(aff_map[sub_id])
        # inline aff inside contrib
        for aff in contrib.findall("{*}aff"):
            aff_texts.append(get_text(aff))
        authors.append({
            "surname": surname,
            "given": given,
            "full": f"{given} {surname}".strip(),
            "is_corresp": is_corresp,
            "affs": aff_texts,
        })

    if not authors:
        return None

    pos_re = HUB_POS_RE[hub]
    neg_re = HUB_NEG_RE[hub]

    def aff_matches_hub(aff_list):
        if not aff_list:
            return False
        for a in aff_list:
            if pos_re.search(a) and not neg_re.search(a):
                if hub == "NEU":
                    if re.search(r"china|shenyang|liaoning", a, re.I):
                        return True
                else:
                    return True
        return False

    # Require last author OR corresponding author (prefer last/primary-last) to belong strictly to hub
    last_author = authors[-1]
    corresp_authors = [a for a in authors if a["is_corresp"]]

    pi_author = None
    author_role = ""
    if aff_matches_hub(last_author["affs"]):
        pi_author = last_author
        author_role = "last_corresp" if last_author["is_corresp"] else "last_author"
    else:
        for ca in reversed(corresp_authors):
            if aff_matches_hub(ca["affs"]):
                pi_author = ca
                author_role = "corresp_author"
                break

    if not pi_author:
        return None

    # Disambiguation key: normalized full name (surname + first token of given name, require >= 2 chars when available)
    given_norm = re.sub(r"[^a-z]", "", pi_author["given"].lower())
    sur_norm = re.sub(r"[^a-z]", "", pi_author["surname"].lower())
    if not sur_norm:
        return None
    pi_key = f"{hub}:{sur_norm}_{given_norm}"

    # Extract supplementary spreadsheet / archive links
    si_links = []
    seen_href = set()
    xlink_ns = "{http://www.w3.org/1999/xlink}href"
    for sm in root.findall(".//{*}supplementary-material") + root.findall(".//{*}media"):
        href = sm.attrib.get(xlink_ns, "") or sm.attrib.get("href", "")
        if not href:
            for ext in sm.findall(".//{*}ext-link"):
                eh = ext.attrib.get(xlink_ns, "") or ext.attrib.get("href", "")
                if eh:
                    href = eh
                    break
        if not href or href in seen_href:
            continue
        low = href.lower()
        caption = get_text(sm)
        if any(low.endswith(ext) or (ext in low) for ext in (".xlsx", ".xls", ".zip", ".rar", ".7z")):
            seen_href.add(href)
            # Construct downloadable URL
            if href.startswith("http"):
                url = href
            else:
                url = f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{href}"
            si_links.append({
                "href": href,
                "url": url,
                "label": caption[:240],
                "is_source_data": bool(re.search(r"source\s*data|raw\s*data|41467_|42003_|42004_|43246_|41598_|41586_|41587_|41589_|41563_|41565_|41556_|41590_|41422_|41392_|41421_|12915_|13059_", caption + " " + href, re.I)),
            })

    # Fallback: check for ext-link pointing directly to static-content.springer.com or plos or elifesciences xlsx/zip
    for ext in root.findall(".//{*}ext-link"):
        href = ext.attrib.get(xlink_ns, "") or ext.attrib.get("href", "")
        if not href or href in seen_href:
            continue
        low = href.lower()
        if any(x in low for x in (".xlsx", ".xls", ".zip", "file?id=")) and any(
            d in low for d in ("static-content.springer.com", "plos.org", "elifesciences.org", "pmc.ncbi.nlm.nih.gov", "nature.com")
        ):
            seen_href.add(href)
            si_links.append({
                "href": href,
                "url": href,
                "label": get_text(ext)[:240],
                "is_source_data": True,
            })

    # Sort source-data spreadsheets first
    si_links.sort(key=lambda x: (0 if x["is_source_data"] else 1, 0 if ".xlsx" in x["href"].lower() else 1))

    # Also build Springer Nature direct MOESM fallback URLs when DOI is 10.1038/* or 10.1186/*
    has_spreadsheet = any(any(e in x["href"].lower() for e in (".xlsx", ".xls", ".zip", ".rar")) for x in si_links)

    return {
        "hub": hub,
        "pmcid": pmcid,
        "pmid": pmid,
        "doi": doi,
        "year": year,
        "journal": journal,
        "title": title,
        "pi_name": pi_author["full"],
        "pi_key": pi_key,
        "pi_aff": pi_author["affs"][0][:260] if pi_author["affs"] else "",
        "author_role": author_role,
        "n_authors": len(authors),
        "si_links": si_links,
        "has_spreadsheet": has_spreadsheet,
    }


def is_valid_excel_or_archive(path: Path):
    if not path.exists() or path.stat().st_size < 100:
        return None
    with open(path, "rb") as f:
        magic = f.read(8)
    if magic.startswith(b"PK\x03\x04"):
        ext = path.suffix.lower()
        if ext == ".zip":
            return "zip"
        return "xlsx"
    if magic.startswith(b"\xD0\xCF\x11\xE0"):
        return "xls"
    if magic.startswith(b"Rar!\x1a\x07"):
        return "rar"
    if magic.startswith(b"7z\xbc\xaf\x27\x1c"):
        return "7z"
    return None


def unpack_archive(path: Path, out_dir: Path):
    kind = is_valid_excel_or_archive(path)
    extracted = []
    if kind == "zip":
        try:
            with zipfile.ZipFile(path, "r") as zf:
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    bn = os.path.basename(info.filename)
                    if not bn or bn.startswith("._") or "__MACOSX" in info.filename:
                        continue
                    low = bn.lower()
                    if low.endswith((".xlsx", ".xls", ".csv", ".txt", ".zip", ".rar")):
                        # safe extract flat with hash prefix if collision
                        safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", bn)
                        dst = out_dir / f"unz_{safe_name}"
                        if dst.exists():
                            h = hashlib.md5(info.filename.encode()).hexdigest()[:6]
                            dst = out_dir / f"unz_{h}_{safe_name}"
                        with zf.open(info) as src, open(dst, "wb") as out:
                            data = src.read(60 * 1024 * 1024)
                            out.write(data)
                        sub_kind = is_valid_excel_or_archive(dst)
                        if sub_kind in ("xlsx", "xls"):
                            extracted.append(str(dst))
                        elif sub_kind in ("zip", "rar"):
                            extracted.extend(unpack_archive(dst, out_dir))
                        elif low.endswith((".csv",)):
                            extracted.append(str(dst))
                        else:
                            dst.unlink(missing_ok=True)
        except Exception:
            pass
    elif kind == "rar":
        try:
            sub = out_dir / f"rar_{path.stem}"
            sub.mkdir(exist_ok=True)
            subprocess.run(["unrar", "x", "-o+", "-y", str(path), str(sub)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
            for p in sub.rglob("*"):
                if p.is_file() and p.suffix.lower() in (".xlsx", ".xls"):
                    k = is_valid_excel_or_archive(p)
                    if k in ("xlsx", "xls"):
                        extracted.append(str(p))
        except Exception:
            pass
    return extracted


def download_si_for_paper(paper, work_dir: Path, max_files=6):
    pdir = work_dir / "papers" / paper["hub"] / paper["pmcid"]
    pdir.mkdir(parents=True, exist_ok=True)
    saved_excels = []
    downloaded = 0
    for idx, si in enumerate(paper["si_links"]):
        if downloaded >= max_files:
            break
        href = si["href"]
        url = si["url"]
        low = href.lower()
        if not any(e in low for e in (".xlsx", ".xls", ".zip", ".rar")):
            continue
        # avoid gigantic whole-dataset zips if named movie/video/raw_image
        if re.search(r"\.(mp4|avi|mov|tif|tiff|png|jpg|pdf|docx?|pptx?)$", low):
            continue
        bn = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(urllib.parse.urlparse(url).path))
        if not bn or len(bn) < 4:
            bn = f"si_{idx}.xlsx"
        dst = pdir / bn
        if not dst.exists() or dst.stat().st_size < 100:
            # Try Springer static-content URL first if href is MOESM
            urls_to_try = [url]
            if paper["doi"].startswith("10.1038/") and "MOESM" in href and "static-content.springer.com" not in url:
                suffix = paper["doi"].split("/", 1)[1]
                urls_to_try.insert(0, f"https://static-content.springer.com/esm/art%3A10.1038%2F{suffix}/MediaObjects/{os.path.basename(href)}")
            ok = False
            for u in urls_to_try:
                r = polite_get(u, timeout=45, min_gap=0.25, stream=True, tries=2)
                if r and r.status_code == 200:
                    total = 0
                    try:
                        with open(dst, "wb") as f:
                            for chunk in r.iter_content(65536):
                                if chunk:
                                    total += len(chunk)
                                    if total > 45 * 1024 * 1024:
                                        raise ValueError("too_large")
                                    f.write(chunk)
                        if is_valid_excel_or_archive(dst):
                            ok = True
                            break
                        else:
                            dst.unlink(missing_ok=True)
                    except Exception:
                        dst.unlink(missing_ok=True)
            if not ok:
                continue
        kind = is_valid_excel_or_archive(dst)
        if kind in ("xlsx", "xls"):
            saved_excels.append(str(dst))
            downloaded += 1
        elif kind in ("zip", "rar"):
            unz = unpack_archive(dst, pdir)
            saved_excels.extend(unz)
            downloaded += 1
    return sorted(set(saved_excels))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--target-per-hub", type=int, default=20)
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    work_dir = Path(args.work)
    work_dir.mkdir(parents=True, exist_ok=True)
    excl_path = work_dir / "excl.json"
    excl = json.loads(excl_path.read_text(encoding="utf-8")) if excl_path.exists() else {"dois": [], "pmids": [], "pmcids": []}
    excl_dois = set(norm_doi(d) for d in excl.get("dois", []))
    excl_pmids = set(str(p).strip() for p in excl.get("pmids", []))
    excl_pmcids = set(str(c).strip().upper() for c in excl.get("pmcids", []))

    manifest = {"hubs": {}, "papers": [], "counts": {}}

    for hub in ("HNU", "NEU", "BUCT", "NJTech"):
        print(f"\n=== Discovering {hub} ===", flush=True)
        q_base = f'{HUB_QUERIES[hub]} AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND open access[filter]'
        # Pass 1: High-yield Source Data journals
        q1 = f"{q_base} AND {HIGH_YIELD_JOURNALS}"
        ids1 = esearch_pmc(q1, retmax=320)
        print(f"  Pass 1 (high-yield OA journals): {len(ids1)} PMC IDs", flush=True)

        # Pass 2: Broader Source Data mention in PMC
        q2 = f'{q_base} AND ("source data"[Text Word] OR "xlsx"[Text Word] OR "MOESM"[Text Word])'
        ids2 = esearch_pmc(q2, retmax=320)
        print(f"  Pass 2 (source data keyword): {len(ids2)} PMC IDs", flush=True)

        seen_pmc = set()
        all_ids = []
        for pid in ids1 + ids2:
            if pid not in seen_pmc:
                seen_pmc.add(pid)
                pmc_tag = f"PMC{pid}" if not str(pid).startswith("PMC") else str(pid)
                if pmc_tag not in excl_pmcids:
                    all_ids.append(pid)

        print(f"  Unique non-excluded PMC IDs to inspect: {len(all_ids)}", flush=True)

        candidates = []
        seen_pi = set()
        batch_size = 25
        for i in range(0, min(len(all_ids), 450), batch_size):
            batch = all_ids[i:i + batch_size]
            xml_map = efetch_pmc_xml_batch(batch)
            for pmcid, xml_bytes in xml_map.items():
                meta = parse_article_meta(xml_bytes, hub)
                if not meta:
                    continue
                if meta["doi"] and meta["doi"] in excl_dois:
                    continue
                if meta["pmid"] and meta["pmid"] in excl_pmids:
                    continue
                if meta["pmcid"] in excl_pmcids:
                    continue
                if meta["pi_key"] in seen_pi:
                    continue
                if not meta["has_spreadsheet"]:
                    continue
                seen_pi.add(meta["pi_key"])
                # Save XML immediately for closed-form & ICLAC scans
                pdir = work_dir / "papers" / hub / pmcid
                pdir.mkdir(parents=True, exist_ok=True)
                (pdir / "article.xml").write_bytes(xml_bytes)
                candidates.append(meta)
                if len(candidates) >= args.target_per_hub + 12:
                    break
            print(f"    Batch {i // batch_size + 1}: {len(candidates)} distinct-PI spreadsheet candidates", flush=True)
            if len(candidates) >= args.target_per_hub + 12:
                break

        # Download spreadsheets in parallel (capped to threads)
        print(f"  Downloading Source Data for up to {len(candidates)} candidates...", flush=True)
        final_papers = []
        with ThreadPoolExecutor(max_workers=min(args.threads, 6)) as ex:
            futs = {ex.submit(download_si_for_paper, p, work_dir): p for p in candidates}
            for fut in as_completed(futs):
                p = futs[fut]
                try:
                    excels = fut.result()
                except Exception:
                    excels = []
                if excels:
                    p["excel_files"] = excels
                    final_papers.append(p)

        # Keep exact target_per_hub (sorted by is_source_data then year desc)
        final_papers.sort(key=lambda x: (-sum(1 for s in x["si_links"] if s["is_source_data"]), -x["year"], x["pmcid"]))
        selected = final_papers[:args.target_per_hub]

        # Assert strict distinct PI within hub
        pi_set = set(p["pi_key"] for p in selected)
        print(f"  {hub} SELECTED: {len(selected)} papers ({len(pi_set)} distinct PIs), {sum(len(p['excel_files']) for p in selected)} spreadsheets", flush=True)

        manifest["hubs"][hub] = {
            "pass1_hits": len(ids1),
            "pass2_hits": len(ids2),
            "unique_pmc_screened": min(len(all_ids), 450),
            "distinct_pi_candidates": len(candidates),
            "downloaded_ok_papers": len(final_papers),
            "selected_papers": len(selected),
            "distinct_pis": len(pi_set),
            "total_excel_files": sum(len(p["excel_files"]) for p in selected),
        }
        manifest["papers"].extend(selected)

    # Global overlap assertion
    sel_dois = set(p["doi"] for p in manifest["papers"] if p["doi"])
    sel_pmids = set(p["pmid"] for p in manifest["papers"] if p["pmid"])
    sel_pmcids = set(p["pmcid"] for p in manifest["papers"] if p["pmcid"])
    manifest["overlap_check"] = {
        "doi_overlap": len(sel_dois & excl_dois),
        "pmid_overlap": len(sel_pmids & excl_pmids),
        "pmcid_overlap": len(sel_pmcids & excl_pmcids),
    }
    manifest["counts"] = {
        "total_papers": len(manifest["papers"]),
        "total_excel_files": sum(len(p["excel_files"]) for p in manifest["papers"]),
    }

    out_path = work_dir / "manifest.json"
    out_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nDONE manifest -> {out_path}", flush=True)
    print(json.dumps(manifest["counts"], indent=2), flush=True)
    print(json.dumps(manifest["overlap_check"], indent=2), flush=True)


if __name__ == "__main__":
    main()
