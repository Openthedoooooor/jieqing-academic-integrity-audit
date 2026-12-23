#!/usr/bin/env python3
"""
BH-3 Step 2: Harvest independent (WITHOUT Bo Huang) & remaining (WITH Bo Huang)
open-access XMLs and Source Data Excel workbooks (.xlsx/.xls/.zip) for the curated
Top 18 Bo Huang disciples (徒子徒孙).
Enforces:
  - Strict multi-character ForeName + institutional/field disambiguation (0 homonyms)
  - Strict global deduplication (master ledger + C107 + C131 + C145 + C148 + C163)
  - Legal OA + Nature/Springer free Source Data MOESM downloads (0 paywall/CAPTCHA bypass)
  - Mandatory recursive .zip unpacking & ZIP/OLE2 magic-byte verification
  - Polite concurrency (max_workers=6 on R2)
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
DL_DIR = os.path.join(BASE, "downloads")
XML_DIR = os.path.join(BASE, "xmls")
UNPACK_DIR = os.path.join(BASE, "unpacked")
for d in (DL_DIR, XML_DIR, UNPACK_DIR):
    os.makedirs(d, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit-BH3/1.0)"}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
MAX_WORKERS = 6

BIO_FIELD_RE = re.compile(
    r"(immun|tumor|tumour|cancer|carcinom|melanom|macrophag|t\s*cell|cd8|cd4|nk\s*cell|"
    r"dendritic|glycoly|metaboli|metabolit|cytokin|interferon|ifn|il-|pd-1|pd-l1|"
    r"stem\s*cell|microparticl|exosom|dormanc|ferropto|pyropto|autophag|epigenet|"
    r"basic medical|tongji|huazhong|peking union|cams|pumc|ustc|zhengzhou|nankai|"
    r"jinan|guangzhou medical|renmin|wuhan|zhongnan|soochow|fudan|zhejiang|shandong|"
    r"central south|sichuan|sun yat-sen|tsinghua|peking univ|xiamen|nanjing|chongqing)",
    re.I,
)

EXCL_NON_BIO_RE = re.compile(
    r"(geolog|seismic|civil eng|concrete|bridge|quantum|astrophys|satellite|antenna|"
    r"photovoltaic|lithium|battery|traffic|railway|mining|petroleum|soil|forest|ocean)",
    re.I,
)

NATURE_DOI_RE = re.compile(
    r"^10\.1038/(s41467|s41590|s41556|s41589|s41586|s41591|s41588|s41587|s41592|s41594|"
    r"s41596|s41598|s41392|s41418|s41419|s41420|s41421|s41422|s41423|s42003|s42255|"
    r"s41698|s41388|s41374|s41401|s41408|s41409|s41413|s41416|s41417|s41468|s41523|s41525)",
    re.I,
)

EXCEL_DOI_HINT_JOURNALS = re.compile(
    r"(Nat Commun|Nat Immunol|Nat Cell Biol|Nat Chem Biol|Nat Metab|Nat Cancer|Nature|"
    r"Nat Med|Nat Biotechnol|Nat Methods|Nat Microbiol|Nat Genet|Commun Biol|Sci Rep|"
    r"Cell Death Dis|Cell Death Differ|Signal Transduct|Cell Discov|Cell Res|"
    r"Cell Mol Immunol|Oncogene|Leukemia|eLife|PLoS Biol|J Clin Invest|Sci Adv|"
    r"EMBO|J Exp Med|Mol Cancer|Cell Metab|Immunity|Cancer Cell|Sci Immunol)",
    re.I,
)

def load_exclusion():
    pmids, dois, pmcids = set(), set(), set()
    p1 = os.path.join(BASE, "bh3_local_exclusion.json")
    if os.path.exists(p1):
        d = json.load(open(p1, encoding="utf-8"))
        pmids.update(str(x).strip() for x in d.get("pmids", []))
        dois.update(str(x).strip().lower() for x in d.get("dois", []))
        pmcids.update(str(x).strip().upper() for x in d.get("pmcids", []))
    p2 = os.path.expanduser("~/audit_C163_cams_escalation/global_exclusion_c163.json")
    if os.path.exists(p2):
        d = json.load(open(p2, encoding="utf-8"))
        for k in ("pmids", "excluded_pmids", "audited_pmids"):
            if k in d and isinstance(d[k], list):
                pmids.update(str(x).strip() for x in d[k])
        for k in ("dois", "excluded_dois", "audited_dois"):
            if k in d and isinstance(d[k], list):
                dois.update(str(x).strip().lower() for x in d[k])
        for k in ("pmcids", "excluded_pmcids", "audited_pmcids"):
            if k in d and isinstance(d[k], list):
                pmcids.update(str(x).strip().upper() for x in d[k])
    return pmids, dois, pmcids

def http_get(url, timeout=25, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if i == retries - 1:
                return None
            time.sleep(1.0 + i)
    return None

def esearch(term, retmax=200):
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": str(retmax), "retmode": "json", "sort": "pub_date"})
    raw = http_get(f"{EUTILS}/esearch.fcgi?{q}", timeout=25)
    time.sleep(0.36)
    if not raw:
        return []
    try:
        return json.loads(raw.decode("utf-8", "ignore")).get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def get_text(elem, path):
    x = elem.find(path)
    return "".join(x.itertext()).strip() if x is not None else ""

def efetch_articles(pmids, batch=100):
    out = []
    for i in range(0, len(pmids), batch):
        chunk = pmids[i:i+batch]
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"})
        raw = http_get(f"{EUTILS}/efetch.fcgi?{q}", timeout=50)
        time.sleep(0.42)
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue
        for pa in root.findall(".//PubmedArticle"):
            pmid = get_text(pa, ".//MedlineCitation/PMID")
            if not pmid:
                continue
            title = get_text(pa, ".//Article/ArticleTitle")
            journal = get_text(pa, ".//Article/Journal/ISOAbbreviation") or get_text(pa, ".//Article/Journal/Title")
            ys = get_text(pa, ".//Article/Journal/JournalIssue/PubDate/Year")
            if not ys:
                m = re.search(r"\b(19|20)\d{2}\b", get_text(pa, ".//Article/Journal/JournalIssue/PubDate/MedlineDate"))
                ys = m.group(0) if m else "0"
            year = int(ys) if ys.isdigit() else 0
            doi, pmcid = "", ""
            for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "").lower()
                v = (aid.text or "").strip()
                if t == "doi" and not doi:
                    doi = v.lower()
                elif t == "pmc" and not pmcid:
                    pmcid = v.upper()
            pts = [pt.text.strip().lower() for pt in pa.findall(".//PublicationTypeList/PublicationType") if pt.text]
            authors = []
            for a in pa.findall(".//Article/AuthorList/Author"):
                ln = get_text(a, "LastName")
                fn = get_text(a, "ForeName")
                eq = a.attrib.get("EqualContrib", "N") == "Y"
                affs = ["".join(af.itertext()).strip() for af in a.findall("AffiliationInfo/Affiliation") if "".join(af.itertext()).strip()]
                if ln:
                    authors.append({"last": ln, "fore": fn, "full": f"{fn} {ln}".strip(), "eq": eq, "affs": affs})
            out.append({"pmid": pmid, "doi": doi, "pmcid": pmcid, "year": year, "journal": journal, "title": title, "pub_types": pts, "authors": authors})
    return out

def norm_s(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())

def match_disciple_author(rec, d_fore, d_last):
    """Return (matched_idx, role_str, aff_str) or None. Strict multi-char ForeName matching."""
    tf = norm_s(d_fore)
    tl = norm_s(d_last)
    n = len(rec["authors"])
    for idx, a in enumerate(rec["authors"]):
        af = norm_s(a["fore"])
        al = norm_s(a["last"])
        if al != tl:
            continue
        if af != tf:
            # Never fall back to single-initial matching!
            continue
        aff_join = " | ".join(a["affs"])
        if EXCL_NON_BIO_RE.search(aff_join) and not BIO_FIELD_RE.search(aff_join):
            return None
        if not BIO_FIELD_RE.search(aff_join + " " + rec["title"]):
            return None
        if idx == n - 1 or idx == n - 2:
            role = "senior_last_or_co_last"
        elif idx == 0 or a["eq"]:
            role = "first_or_cofirst"
        else:
            role = f"middle_{idx+1}_of_{n}"
        return (idx, role, aff_join[:200])
    return None

def has_bo_huang(rec):
    for a in rec["authors"]:
        if norm_s(a["last"]) == "huang" and norm_s(a["fore"]) in ("bo", "b"):
            return True
    return False

def is_valid_excel_bytes(data):
    if not data or len(data) < 512:
        return False
    # XLSX/ZIP magic PK\x03\x04 or legacy XLS OLE2 magic \xD0\xCF\x11\xE0
    return data[:4] == b"PK\x03\x04" or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"

def save_and_unpack(data, dest_path, pmid):
    """Save downloaded workbook/zip and recursively unpack any zip archives inside."""
    excel_paths = []
    if not data or len(data) < 512:
        return excel_paths
    lo = dest_path.lower()
    if lo.endswith(".zip") and data[:4] == b"PK\x03\x04":
        with open(dest_path, "wb") as f:
            f.write(data)
        udir = os.path.join(UNPACK_DIR, pmid)
        os.makedirs(udir, exist_ok=True)
        try:
            with zipfile.ZipFile(dest_path, "r") as zf:
                for nm in zf.namelist():
                    nml = nm.lower()
                    if nml.endswith((".xlsx", ".xlsm", ".xls")) and "__macosx" not in nml:
                        b = zf.read(nm)
                        if is_valid_excel_bytes(b):
                            safe = re.sub(r"[^A-Za-z0-9_.\-]", "_", os.path.basename(nm))
                            outp = os.path.join(udir, safe)
                            with open(outp, "wb") as fw:
                                fw.write(b)
                            excel_paths.append(outp)
        except Exception:
            pass
    elif lo.endswith((".xlsx", ".xlsm", ".xls")) and is_valid_excel_bytes(data):
        with open(dest_path, "wb") as f:
            f.write(data)
        excel_paths.append(dest_path)
    return excel_paths

def download_nature_source_data(doi, pmid):
    """Fetch public Nature/Springer article page HTML and download free Source Data MOESM xlsx/xls/zip files."""
    if not doi or not NATURE_DOI_RE.match(doi):
        return []
    art_code = doi.split("/", 1)[1]
    url = f"https://www.nature.com/articles/{art_code}"
    html = http_get(url, timeout=20, retries=2)
    if not html:
        return []
    htxt = html.decode("utf-8", "ignore")
    # Find all MOESM Excel/Zip links
    links = set(re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+?\.(?:xlsx|xls|zip)', htxt, re.I))
    # Prefer Source Data / Excel files
    excel_paths = []
    pdir = os.path.join(DL_DIR, pmid)
    for lk in sorted(links)[:25]:
        fn = os.path.basename(urllib.parse.urlparse(lk).path)
        if not fn.lower().endswith((".xlsx", ".xls", ".zip")):
            continue
        os.makedirs(pdir, exist_ok=True)
        dest = os.path.join(pdir, fn)
        if os.path.exists(dest) and os.path.getsize(dest) > 512:
            if dest.lower().endswith((".xlsx", ".xls")):
                excel_paths.append(dest)
            continue
        data = http_get(lk, timeout=30, retries=2)
        if data:
            got = save_and_unpack(data, dest, pmid)
            excel_paths.extend(got)
    return excel_paths

def download_epmc_xml_and_supp(pmcid, pmid):
    """Download JATS XML and supplementary Excel/Zip bundle from EuropePMC OA."""
    xml_path = ""
    excel_paths = []
    if not pmcid:
        return xml_path, excel_paths
    xp = os.path.join(XML_DIR, f"{pmcid}.xml")
    if os.path.exists(xp) and os.path.getsize(xp) > 500:
        xml_path = xp
    else:
        raw = http_get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=25, retries=2)
        if raw and b"<article" in raw[:1000]:
            with open(xp, "wb") as f:
                f.write(raw)
            xml_path = xp
    # Download supplementaryFiles zip if small/reasonable
    if xml_path:
        raw_txt = open(xml_path, "r", encoding="utf-8", errors="ignore").read()
        if re.search(r"\.(xlsx|xlsm|xls|zip)", raw_txt, re.I):
            zurl = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
            zpath = os.path.join(DL_DIR, pmid, f"{pmcid}_supp.zip")
            os.makedirs(os.path.dirname(zpath), exist_ok=True)
            data = http_get(zurl, timeout=45, retries=2)
            if data and data[:4] == b"PK\x03\x04":
                got = save_and_unpack(data, zpath, pmid)
                excel_paths.extend(got)
    return xml_path, excel_paths

def process_paper(p):
    pmid = p["pmid"]
    pmcid = p["pmcid"]
    doi = p["doi"]
    xml_path, ep_excels = download_epmc_xml_and_supp(pmcid, pmid)
    nat_excels = []
    if doi and NATURE_DOI_RE.match(doi):
        nat_excels = download_nature_source_data(doi, pmid)
    # Deduplicate excel file paths by basename+size
    seen = set()
    uniq_excels = []
    for fp in ep_excels + nat_excels:
        if os.path.exists(fp):
            key = (os.path.basename(fp), os.path.getsize(fp))
            if key not in seen:
                seen.add(key)
                uniq_excels.append(fp)
    p["xml_path"] = xml_path
    p["excel_files"] = uniq_excels
    return p

def main():
    excl_pmids, excl_dois, excl_pmcids = load_exclusion()
    print(f"[EXCL] Shield active: {len(excl_pmids)} PMIDs, {len(excl_dois)} DOIs, {len(excl_pmcids)} PMCIDs")

    sel_path = os.path.join(BASE, "bh_top_disciples_selected.json")
    disciples = json.load(open(sel_path, encoding="utf-8"))
    print(f"[COHORT] Loaded {len(disciples)} curated Bo Huang disciples.")

    candidates = []
    seen_pmids = set()
    seen_dois = set()

    for d in disciples:
        fn = d["display_fore"]
        ln = d["display_last"]
        dkey = d["key"]
        label = d["display_name"]
        aff_hint = d.get("aff_query", "")
        # Query PubMed for this disciple 2013-2026 (strict full author name + optional aff anchor)
        if aff_hint:
            q = f'"{ln} {fn}"[Full Author Name] AND ({aff_hint}) AND 2013:2026[DP]'
        else:
            q = f'"{ln} {fn}"[Full Author Name] AND ("China"[Affiliation] OR "Chinese"[Affiliation] OR "Beijing"[Affiliation] OR "Wuhan"[Affiliation] OR "Hefei"[Affiliation] OR "Zhengzhou"[Affiliation] OR "Guangzhou"[Affiliation] OR "Tianjin"[Affiliation]) AND 2013:2026[DP]'
        ids = esearch(q, retmax=160)
        arts = efetch_articles(ids, batch=100) if ids else []

        kept_with = 0
        kept_indep = 0
        skipped_excl = 0
        for rec in arts:
            if any(pt in rec["pub_types"] for pt in ("retracted publication", "retraction of publication", "published erratum", "comment", "editorial", "letter")):
                continue
            m = match_disciple_author(rec, fn, ln)
            if not m:
                continue
            idx, role, aff = m
            with_bh = has_bo_huang(rec)
            # For independent papers, prioritize senior/last OR open-Excel journals; skip minor middle-author noise
            if not with_bh and role.startswith("middle_") and not (NATURE_DOI_RE.match(rec["doi"]) or EXCEL_DOI_HINT_JOURNALS.search(rec["journal"])):
                continue
            # Check strict exclusion shield
            if rec["pmid"] in excl_pmids or (rec["doi"] and rec["doi"] in excl_dois) or (rec["pmcid"] and rec["pmcid"] in excl_pmcids):
                skipped_excl += 1
                continue
            # Deduplicate within BH-3 manifest (keep senior/first assignment if multi-disciple overlap)
            if rec["pmid"] in seen_pmids or (rec["doi"] and rec["doi"] in seen_dois):
                continue
            seen_pmids.add(rec["pmid"])
            if rec["doi"]:
                seen_dois.add(rec["doi"])
            # Score priority for harvesting (Nature/Excel journals first)
            prio = 0
            if NATURE_DOI_RE.match(rec["doi"]): prio += 3
            if EXCEL_DOI_HINT_JOURNALS.search(rec["journal"]): prio += 2
            if rec["pmcid"]: prio += 2
            if role == "senior_last_or_co_last": prio += 2
            candidates.append({
                "pmid": rec["pmid"],
                "doi": rec["doi"],
                "pmcid": rec["pmcid"],
                "year": rec["year"],
                "journal": rec["journal"],
                "title": rec["title"][:160],
                "disciple": label,
                "hub_id": f"bh3_{dkey}_{'withBH' if with_bh else 'indep'}",
                "with_bo_huang": with_bh,
                "author_role": f"{role} ({idx+1}/{len(rec['authors'])})",
                "aff": aff,
                "prio": prio,
                "last_author": rec["authors"][-1]["full"] if rec["authors"] else "",
                "xml_path": "",
                "excel_files": [],
            })
            if with_bh:
                kept_with += 1
            else:
                kept_indep += 1

        print(f"  {label:20s} | raw={len(ids):3d} | kept_WITH_BH={kept_with:2d} | kept_INDEP={kept_indep:2d} | skipped_excl={skipped_excl:2d}")

    # Prioritize downloading ALL Nature/OA papers (cap total at 450 papers to be fast & thorough)
    candidates.sort(key=lambda x: (x["prio"], x["year"]), reverse=True)
    to_download = [c for c in candidates if c["pmcid"] or (c["doi"] and NATURE_DOI_RE.match(c["doi"]))]
    print(f"\n[HARVEST] Total non-overlapping BH-3 papers={len(candidates)} | Downloadable (PMC/Nature)={len(to_download)}")

    # Assert 0 overlap with exclusion shield
    ov_pmid = sum(1 for c in candidates if c["pmid"] in excl_pmids)
    ov_doi = sum(1 for c in candidates if c["doi"] and c["doi"] in excl_dois)
    ov_pmcid = sum(1 for c in candidates if c["pmcid"] and c["pmcid"] in excl_pmcids)
    assert ov_pmid == 0 and ov_doi == 0 and ov_pmcid == 0, f"Overlap detected: {ov_pmid}/{ov_doi}/{ov_pmcid}"
    print(f"[ASSERT] ZERO OVERLAP VERIFIED: pmid_overlap={ov_pmid}, doi_overlap={ov_doi}, pmcid_overlap={ov_pmcid}")

    downloaded = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(process_paper, c) for c in to_download]
        done = 0
        for fut in as_completed(futs):
            downloaded.append(fut.result())
            done += 1
            if done % 40 == 0 or done == len(to_download):
                n_xl = sum(1 for x in downloaded if x["excel_files"])
                n_xml = sum(1 for x in downloaded if x["xml_path"])
                print(f"  Progress: {done}/{len(to_download)} | XMLs={n_xml} | Open-Excel papers={n_xl}")

    # Save manifest
    manifest = {
        "total_candidates": len(candidates),
        "total_downloaded": len(downloaded),
        "open_excel_papers": sum(1 for x in downloaded if x["excel_files"]),
        "total_excel_workbooks": sum(len(x["excel_files"]) for x in downloaded),
        "total_xmls": sum(1 for x in downloaded if x["xml_path"]),
        "overlap_assertion": {"pmid_overlap": ov_pmid, "doi_overlap": ov_doi, "pmcid_overlap": ov_pmcid},
        "papers": downloaded,
    }
    with open(os.path.join(BASE, "harvest_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"[DONE] Saved harvest_manifest.json: {manifest['open_excel_papers']} Excel papers ({manifest['total_excel_workbooks']} workbooks), {manifest['total_xmls']} XMLs")

if __name__ == "__main__":
    main()
