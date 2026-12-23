#!/usr/bin/env python3
"""Wave-1 Live Hunt Stage 1: Fetch 250-300 Real NSFC Life Sciences & Medicine Jieqing PMC OA XMLs + Supplementary Primer Tables on R1."""

from __future__ import annotations

import argparse
import json
import os
import re
import time
import zipfile
from io import BytesIO
from typing import Any, Dict, List, Optional, Set, Tuple

import requests
from lxml import etree

ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
EFETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
BIOC_SUPPL_URL = "https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list"
EPMC_SUPPL_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"

HEADERS = {
    "User-Agent": "PaperIntegrityAudit/1.0 (Academic Research Integrity Tool; mailto:audit@example.org)"
}

# Verified NSFC Jieqing grant number patterns:
# Life Sciences: 31525xxx .. 32525xxx
# Medicine:      81925xxx .. 82525xxx
JIEQING_GRANT_RE = re.compile(r"(?<!\d)((?:31[5-9]|32[0-5]|819|82[0-5])25\d{3})(?!\d)")

PRIMER_SUPP_MENTION_RE = re.compile(
    r"(?:supplementary|additional|supporting|extended\s+data)\s+(?:table|file|data|material|information)"
    r"[^\.\n]{0,120}(?:primer|oligo|siRNA|shRNA|sgRNA|gRNA|sequence|qPCR|RT-qPCR|RT-PCR)"
    r"|(?:primer|oligo|siRNA|shRNA|sgRNA|gRNA)\s+(?:sequences?|list)[^\.\n]{0,100}"
    r"(?:supplementary|additional|supporting|Table\s*S\d+)",
    re.I,
)

SUPP_FILENAME_PRIMER_HINT_RE = re.compile(
    r"(?:primer|oligo|seq|sirna|shrna|sgrna|table|tab|supp|data|s\d+)", re.I
)


def request_with_backoff(
    session: requests.Session,
    url: str,
    params: Optional[Dict[str, Any]] = None,
    timeout: int = 30,
    max_retries: int = 5,
    base_delay: float = 0.7,
) -> Optional[requests.Response]:
    for attempt in range(max_retries):
        try:
            r = session.get(url, params=params, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 502, 503, 504):
                wait = base_delay * (2 ** attempt)
                print(f"  [retry {attempt+1}/{max_retries}] HTTP {r.status_code} on {url[:75]} -> sleep {wait:.1f}s", flush=True)
                time.sleep(wait)
                continue
            return r
        except Exception as e:
            wait = base_delay * (2 ** attempt)
            print(f"  [retry {attempt+1}/{max_retries}] ERR {e} on {url[:75]} -> sleep {wait:.1f}s", flush=True)
            time.sleep(wait)
    return None


def esearch_stratified(
    session: requests.Session,
    term: str,
    target_n: int,
    label: str,
) -> List[str]:
    """Fetch PMCIDs stratified across publication eras (newest, mid, older) to avoid single-year bias."""
    r = request_with_backoff(
        session,
        ESEARCH_URL,
        params={"db": "pmc", "term": term, "retmax": 1, "retmode": "json"},
    )
    if not r or r.status_code != 200:
        print(f"[ERROR] esearch failed for {label}", flush=True)
        return []
    total = int(r.json()["esearchresult"]["count"])
    print(f"[{label}] total matching PMC OA articles = {total}", flush=True)
    if total == 0:
        return []

    # Sample in 3 strata across [0, min(total, 1400)] so we span multiple publication years!
    collected: List[str] = []
    seen: Set[str] = set()
    if total <= target_n:
        offsets = [(0, total)]
    else:
        per_bin = (target_n + 2) // 3
        max_span = min(total - per_bin, 1200)
        mid = max(per_bin, max_span // 2)
        offsets = [
            (0, per_bin),
            (mid, per_bin),
            (max(mid + per_bin, max_span), per_bin + 10),
        ]

    for start, count in offsets:
        time.sleep(0.65)
        r2 = request_with_backoff(
            session,
            ESEARCH_URL,
            params={"db": "pmc", "term": term, "retstart": start, "retmax": count, "retmode": "json"},
        )
        if not r2 or r2.status_code != 200:
            continue
        ids = r2.json()["esearchresult"].get("idlist", [])
        for pid in ids:
            pmcid = pid if pid.startswith("PMC") else f"PMC{pid}"
            if pmcid not in seen:
                seen.add(pmcid)
                collected.append(pmcid)
        print(f"  [{label}] stratum retstart={start} fetched {len(ids)} (cumulative unique={len(collected)})", flush=True)
        if len(collected) >= target_n:
            break
    return collected[:target_n]


def fetch_xml_batches(
    session: requests.Session,
    pmcids: List[str],
    xml_dir: str,
    batch_size: int = 20,
) -> Dict[str, str]:
    """Batch-fetch JATS full-text XML via efetch db=pmc and save individual PMC*.xml files."""
    os.makedirs(xml_dir, exist_ok=True)
    saved: Dict[str, str] = {}
    todo: List[str] = []
    for p in pmcids:
        fp = os.path.join(xml_dir, f"{p}.xml")
        if os.path.isfile(fp) and os.path.getsize(fp) > 1000:
            saved[p] = fp
        else:
            todo.append(p)

    print(f"[efetch] {len(saved)} already cached, {len(todo)} to fetch in batches of {batch_size}", flush=True)

    for i in range(0, len(todo), batch_size):
        batch = todo[i:i + batch_size]
        ids_param = ",".join(p.replace("PMC", "") for p in batch)
        time.sleep(0.7)
        r = request_with_backoff(
            session,
            EFETCH_URL,
            params={"db": "pmc", "id": ids_param, "retmode": "xml"},
            timeout=60,
        )
        if not r or r.status_code != 200:
            print(f"  [WARN] batch {i//batch_size + 1} failed", flush=True)
            continue
        try:
            parser = etree.XMLParser(recover=True, huge_tree=True)
            root = etree.fromstring(r.content, parser=parser)
            articles = root.findall(".//article")
            n_ok = 0
            for art in articles:
                pmcid_val = None
                for aid in art.findall(".//front//article-id"):
                    id_type = (aid.get("pub-id-type") or "").lower()
                    if id_type in ("pmc", "pmcid") and aid.text:
                        t = aid.text.strip()
                        pmcid_val = t if t.startswith("PMC") else f"PMC{t}"
                        break
                if not pmcid_val:
                    continue
                out_fp = os.path.join(xml_dir, f"{pmcid_val}.xml")
                xml_bytes = etree.tostring(art, encoding="utf-8", xml_declaration=True)
                with open(out_fp, "wb") as f:
                    f.write(xml_bytes)
                saved[pmcid_val] = out_fp
                n_ok += 1
            print(f"  [efetch] batch {i//batch_size + 1}/{(len(todo)+batch_size-1)//batch_size}: saved {n_ok}/{len(batch)} XMLs (total={len(saved)})", flush=True)
        except Exception as e:
            print(f"  [WARN] XML parse error on batch {i//batch_size + 1}: {e}", flush=True)
    return saved


def _elem_text(el: Optional[etree._Element]) -> str:
    if el is None:
        return ""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def parse_xml_manifest_entry(xml_path: str) -> Optional[Dict[str, Any]]:
    """Extract metadata, verify NSFC Jieqing grant numbers, and list supplementary files from JATS XML."""
    try:
        parser = etree.XMLParser(recover=True, huge_tree=True)
        tree = etree.parse(xml_path, parser=parser)
        root = tree.getroot()
    except Exception:
        return None

    pmcid = os.path.splitext(os.path.basename(xml_path))[0]
    doi = None
    pmid = None
    for aid in root.findall(".//front//article-id"):
        t = (aid.get("pub-id-type") or "").lower()
        val = (aid.text or "").strip()
        if t == "doi" and val:
            doi = val
        elif t == "pmid" and val:
            pmid = val
        elif t in ("pmc", "pmcid") and val:
            pmcid = val if val.startswith("PMC") else f"PMC{val}"

    title = _elem_text(root.find(".//front//article-title"))
    journal = _elem_text(root.find(".//front//journal-title"))

    # Publication year (prefer epub or ppub or collection)
    year = None
    for pdate in root.findall(".//front//pub-date"):
        y_el = pdate.find("year")
        if y_el is not None and y_el.text and re.fullmatch(r"\d{4}", y_el.text.strip()):
            y_val = int(y_el.text.strip())
            if year is None or (pdate.get("pub-type") in ("epub", "ppub") and y_val < year):
                year = y_val

    # Corresponding author(s) & affiliations
    affs: List[str] = []
    for aff in root.findall(".//front//aff"):
        # remove label child text if present
        txt = _elem_text(aff)
        txt = re.sub(r"^\d+\s*", "", txt).strip()
        if txt and txt not in affs:
            affs.append(txt[:220])

    corr_authors: List[str] = []
    for c in root.findall(".//front//contrib[@contrib-type='author']"):
        is_corr = c.get("corresp") == "yes" or any(
            (x.get("ref-type") == "corresp") for x in c.findall(".//xref")
        )
        if is_corr:
            sn = _elem_text(c.find(".//surname"))
            gn = _elem_text(c.find(".//given-names"))
            nm = f"{gn} {sn}".strip()
            if nm:
                corr_authors.append(nm)
    if not corr_authors:
        # Fallback: last author
        all_auths = root.findall(".//front//contrib[@contrib-type='author']")
        if all_auths:
            sn = _elem_text(all_auths[-1].find(".//surname"))
            gn = _elem_text(all_auths[-1].find(".//given-names"))
            nm = f"{gn} {sn}".strip()
            if nm:
                corr_authors.append(nm + " (last author)")

    # Verify NSFC Jieqing grants specifically in funding-group, award-id, ack, notes, or back-matter funding
    funding_chunks: List[str] = []
    for xpath in (
        ".//funding-group",
        ".//award-id",
        ".//ack",
        ".//notes",
        ".//fn-group",
    ):
        for el in root.findall(xpath):
            funding_chunks.append(_elem_text(el))
    # Also check any sec whose title mentions fund/grant/acknowl
    for sec in root.findall(".//sec"):
        st = _elem_text(sec.find("title")).lower()
        if any(k in st for k in ("fund", "grant", "acknowl", "support")):
            funding_chunks.append(_elem_text(sec))
    funding_text = "\n".join(funding_chunks)
    grants = sorted(set(JIEQING_GRANT_RE.findall(funding_text)))

    # Fallback: check full text ONLY if adjacent to NSFC / National Natural Science / grant / No.
    if not grants:
        full_txt = _elem_text(root)
        for m in JIEQING_GRANT_RE.finditer(full_txt):
            ctx = full_txt[max(0, m.start() - 120):min(len(full_txt), m.end() + 80)]
            if re.search(r"(?:NSFC|National\s+Natural\s+Science|Distinguished\s+Young|grant|fund|No\.|award)", ctx, re.I):
                grants.append(m.group(1))
        grants = sorted(set(grants))

    # Classify domain from grant prefix
    domains = sorted(set(
        "Medicine" if g.startswith("8") else "Life_Sciences"
        for g in grants
    ))

    # Check body text for supplementary primer table mentions & list <supplementary-material> hrefs
    body_text = _elem_text(root.find(".//body"))
    has_supp_primer_mention = bool(PRIMER_SUPP_MENTION_RE.search(body_text))

    supp_hrefs: List[Dict[str, str]] = []
    for sm in root.findall(".//supplementary-material") + root.findall(".//media"):
        href = sm.get("{http://www.w3.org/1999/xlink}href") or sm.get("href") or ""
        if not href:
            for ch in sm.findall(".//media") + sm.findall(".//ext-link"):
                h2 = ch.get("{http://www.w3.org/1999/xlink}href") or ch.get("href") or ""
                if h2:
                    href = h2
                    break
        if href and re.search(r"\.(?:xlsx|xls|docx|doc|pdf|csv|tsv)$", href, re.I):
            cap = _elem_text(sm)[:240]
            supp_hrefs.append({"href": href, "caption": cap})

    return {
        "pmcid": pmcid,
        "doi": doi,
        "pmid": pmid,
        "title": title,
        "journal": journal,
        "year": year,
        "corresponding_authors": corr_authors,
        "affiliations": affs[:5],
        "nsfc_jieqing_grants": grants,
        "domains": domains,
        "has_verified_jieqing_grant": bool(grants),
        "has_supp_primer_mention": has_supp_primer_mention,
        "supp_hrefs": supp_hrefs,
        "xml_path": xml_path,
    }


def download_supp_primer_tables(
    session: requests.Session,
    manifest: List[Dict[str, Any]],
    supp_dir: str,
    max_papers: int = 35,
) -> Dict[str, List[str]]:
    """Download supplementary primer/oligo tables via official NCBI BioC Supplementary Materials API."""
    os.makedirs(supp_dir, exist_ok=True)
    downloaded_map: Dict[str, List[str]] = {}

    # Prioritize verified Jieqing papers whose XML explicitly mentions supplementary primer/oligo/siRNA tables
    # Prefer papers with xlsx/docx/csv supplementary materials listed in XML
    candidates = [
        m for m in manifest
        if m["has_verified_jieqing_grant"] and (
            m["has_supp_primer_mention"]
            or any(re.search(r"primer|oligo|sirna|shrna|sgrna", s.get("caption", ""), re.I) for s in m["supp_hrefs"])
        )
    ]
    candidates.sort(
        key=lambda m: (
            0 if any(re.search(r"\.(xlsx|xls|docx|doc|csv|tsv)$", s["href"], re.I) for s in m["supp_hrefs"]) else 1,
            0 if m["has_supp_primer_mention"] else 1,
            m["pmcid"],
        )
    )
    print(f"[supp] {len(candidates)} verified Jieqing papers cite supplementary primer/oligo tables (checking up to {max_papers} via BioC API)", flush=True)

    n_tried = 0
    for m in candidates:
        if n_tried >= max_papers:
            break
        pmcid = m["pmcid"]
        p_dir = os.path.join(supp_dir, pmcid)
        existing = []
        if os.path.isdir(p_dir):
            existing = [
                os.path.join(p_dir, fn) for fn in sorted(os.listdir(p_dir))
                if fn.endswith(".bioc.json") or os.path.splitext(fn)[1].lower() in (".xlsx", ".docx", ".pdf", ".csv", ".tsv")
            ]
        if existing:
            downloaded_map[pmcid] = existing
            continue

        n_tried += 1
        time.sleep(1.8)
        r = request_with_backoff(
            session,
            BIOC_SUPPL_URL.format(pmcid=pmcid),
            timeout=15,
            max_retries=3,
            base_delay=2.0,
        )
        if not r or r.status_code != 200:
            continue
        try:
            items = r.json()
        except Exception:
            continue
        if not isinstance(items, list) or not items:
            continue

        # Select up to 3 tabular/doc supplementary files per paper (prefer xlsx/docx/csv over huge figure PDFs)
        ranked = sorted(
            items,
            key=lambda it: (
                0 if re.search(r"\.(xlsx|xls|csv|tsv)$", str(it.get("original_file", "")), re.I) else
                (1 if re.search(r"\.(docx|doc)$", str(it.get("original_file", "")), re.I) else 2),
                0 if re.search(r"primer|oligo|seq|table|tab|s\d+|moesm|mmc", str(it.get("original_file", "")), re.I) else 1,
            ),
        )
        saved_files: List[str] = []
        for it in ranked[:3]:
            bioc_url = it.get("bioc_file")
            orig = str(it.get("original_file", ""))
            if not bioc_url:
                continue
            if not re.search(r"\.(xlsx|xls|docx|doc|pdf|csv|tsv)$", orig, re.I):
                continue
            time.sleep(1.8)
            rf = request_with_backoff(session, bioc_url, timeout=20, max_retries=3, base_delay=2.0)
            if not rf or rf.status_code != 200 or len(rf.content) < 50:
                continue
            # Quick check: make sure valid JSON
            try:
                rf.json()
            except Exception:
                continue
            os.makedirs(p_dir, exist_ok=True)
            base_orig = re.sub(r"[^A-Za-z0-9._\-]", "_", os.path.basename(orig) or f"supp_{it.get('num', '1')}")
            out_fp = os.path.join(p_dir, f"{base_orig}.bioc.json")
            with open(out_fp, "wb") as fout:
                fout.write(rf.content)
            saved_files.append(out_fp)

        if saved_files:
            downloaded_map[pmcid] = saved_files
            print(f"  [supp] {pmcid}: BioC saved {len(saved_files)} file(s): {[os.path.basename(x) for x in saved_files]}", flush=True)

    return downloaded_map


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch 250-300 NSFC Jieqing PMC OA XMLs + supplementary tables.")
    parser.add_argument("--work-dir", default="/home/auditor/data4/paper_audit/sweep_seq_jieqing")
    parser.add_argument("--med-n", type=int, default=150, help="Target Medicine Jieqing PMC articles.")
    parser.add_argument("--life-n", type=int, default=150, help="Target Life Sciences Jieqing PMC articles.")
    parser.add_argument("--max-supp-papers", type=int, default=35, help="Max papers for supplementary file download.")
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    xml_dir = os.path.join(args.work_dir, "pmc_xml")
    supp_dir = os.path.join(args.work_dir, "supp_files")

    med_grants = " OR ".join([f"{y}25*[Text Word]" for y in range(819, 826)])
    life_grants = " OR ".join([f"{y}25*[Text Word]" for y in range(315, 326)])
    mol_terms = '("primer"[Text Word] OR "primers"[Text Word] OR "siRNA"[Text Word] OR "shRNA"[Text Word] OR "qPCR"[Text Word] OR "RT-qPCR"[Text Word] OR "RT-PCR"[Text Word] OR "cell line"[Text Word])'
    hm_terms = '("human"[Text Word] OR "mouse"[Text Word] OR "mice"[Text Word] OR "HeLa"[Text Word] OR "HepG2"[Text Word] OR "HEK293"[Text Word] OR "carcinoma"[Text Word] OR "cancer"[Text Word] OR "tumor"[Text Word])'
    exclude_non_hm = 'NOT ("Arabidopsis"[Title] OR "rice"[Title] OR "Oryza"[Title] OR "wheat"[Title] OR "maize"[Title] OR "Zea mays"[Title] OR "soybean"[Title] OR "tomato"[Title] OR "cotton"[Title] OR "yeast"[Title] OR "Escherichia"[Title] OR "Drosophila"[Title] OR "zebrafish"[Title] OR "Caenorhabditis"[Title] OR "plant"[Title])'

    med_query = f"({med_grants}) AND open access[filter] AND {mol_terms} AND {hm_terms} {exclude_non_hm}"
    life_query = f"({life_grants}) AND open access[filter] AND {mol_terms} AND {hm_terms} {exclude_non_hm}"

    session = requests.Session()
    med_ids = esearch_stratified(session, med_query, args.med_n, "Medicine_Jieqing")
    life_ids = esearch_stratified(session, life_query, args.life_n, "LifeSci_Jieqing")

    all_ids: List[str] = []
    seen: Set[str] = set()
    for p in med_ids + life_ids:
        if p not in seen:
            seen.add(p)
            all_ids.append(p)
    print(f"[fetch_jieqing_pmc] Total unique PMCIDs queued: {len(all_ids)} (med={len(med_ids)}, life={len(life_ids)})", flush=True)

    saved_map = fetch_xml_batches(session, all_ids, xml_dir, batch_size=20)
    print(f"[fetch_jieqing_pmc] Total XMLs saved: {len(saved_map)}", flush=True)

    manifest: List[Dict[str, Any]] = []
    for pmcid, xfp in sorted(saved_map.items()):
        entry = parse_xml_manifest_entry(xfp)
        if entry:
            manifest.append(entry)

    n_verified = sum(1 for m in manifest if m["has_verified_jieqing_grant"])
    print(f"[fetch_jieqing_pmc] Parsed {len(manifest)} XMLs; {n_verified} have verified NSFC Jieqing grant IDs", flush=True)

    supp_map = download_supp_primer_tables(session, manifest, supp_dir, max_papers=args.max_supp_papers)
    for m in manifest:
        m["downloaded_supp_files"] = supp_map.get(m["pmcid"], [])

    manifest_path = os.path.join(args.work_dir, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "total_xmls": len(manifest),
                "verified_jieqing_papers": n_verified,
                "papers_with_supp_files": len(supp_map),
                "total_supp_files": sum(len(v) for v in supp_map.values()),
                "records": manifest,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )
    print(f"[fetch_jieqing_pmc] COMPLETE -> {manifest_path}", flush=True)


if __name__ == "__main__":
    main()
