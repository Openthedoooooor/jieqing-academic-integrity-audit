#!/usr/bin/env python3
"""
BH-3 Step 2B (Turbo Harvester): Fast, timeout-hardened downloader + strict anti-homonym filter.
Reuses all already-downloaded XMLs/Excels on R2; hits Nature/Springer MOESM directly
and EuropePMC with strict 12s timeout (0 hung threads). Saves harvest_manifest.json.
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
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

# Strict institution anchors to prevent homonym contamination (esp. Tianzhen Zhang, Jing Liu, Jie Chen, Xiaoyu Liang)
CORE_INST_RE = re.compile(
    r"(Tongji Medical College|Huazhong University of Science and Technology|\bHUST\b|"
    r"Institute of Basic Medical Sciences|Chinese Academy of Medical Sciences|\bCAMS\b|"
    r"Peking Union Medical College|\bPUMC\b|University of Science and Technology of China|\bUSTC\b|"
    r"Zhengzhou University|First Affiliated Hospital of Zhengzhou|Jinan University|"
    r"Guangzhou Medical University|Nankai University|Wuhan University|Tongji Hospital|"
    r"Union Hospital.*Wuhan|Renmin Hospital.*Wuhan|Zhongnan Hospital)",
    re.I,
)

# For uncommon disciples (unique names), broader bio/immunology field match is allowed
COMMON_NAMES = {"jing_liu", "jie_chen", "tianzhen_zhang", "xiaoyu_liang", "liang_tang"}

BIO_FIELD_RE = re.compile(
    r"(immun|tumor|tumour|cancer|carcinom|melanom|macrophag|t\s*cell|cd8|cd4|nk\s*cell|"
    r"dendritic|glycoly|metaboli|metabolit|cytokin|interferon|ifn|il-|pd-1|pd-l1|"
    r"stem\s*cell|microparticl|exosom|dormanc|ferropto|pyropto|autophag|epigenet|cell\s*death)",
    re.I,
)

NATURE_DOI_RE = re.compile(
    r"^10\.1038/(s41467|s41590|s41556|s41589|s41586|s41591|s41588|s41587|s41592|s41594|"
    r"s41596|s41598|s41392|s41418|s41419|s41420|s41421|s41422|s41423|s42003|s42255|"
    r"s41698|s41388|s41374|s41401|s41408|s41409|s41413|s41416|s41417|s41468|s41523|s41525)",
    re.I,
)

EXCEL_HINT_RE = re.compile(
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
            if k in d and isinstance(d[k], list): pmids.update(str(x).strip() for x in d[k])
        for k in ("dois", "excluded_dois", "audited_dois"):
            if k in d and isinstance(d[k], list): dois.update(str(x).strip().lower() for x in d[k])
        for k in ("pmcids", "excluded_pmcids", "audited_pmcids"):
            if k in d and isinstance(d[k], list): pmcids.update(str(x).strip().upper() for x in d[k])
    return pmids, dois, pmcids

def http_get(url, timeout=14, retries=1):
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if i == retries:
                return None
            time.sleep(0.6)
    return None

def esearch(term, retmax=160):
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": str(retmax), "retmode": "json", "sort": "pub_date"})
    raw = http_get(f"{EUTILS}/esearch.fcgi?{q}", timeout=20, retries=2)
    time.sleep(0.35)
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
        raw = http_get(f"{EUTILS}/efetch.fcgi?{q}", timeout=35, retries=2)
        time.sleep(0.38)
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
                if t == "doi" and not doi: doi = v.lower()
                elif t == "pmc" and not pmcid: pmcid = v.upper()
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

def has_bo_huang(rec):
    return any(norm_s(a["last"]) == "huang" and norm_s(a["fore"]) in ("bo", "b") for a in rec["authors"])

def match_disciple(rec, d_key, d_fore, d_last):
    tf, tl = norm_s(d_fore), norm_s(d_last)
    n = len(rec["authors"])
    for idx, a in enumerate(rec["authors"]):
        if norm_s(a["last"]) != tl or norm_s(a["fore"]) != tf:
            continue
        aff = " | ".join(a["affs"])
        if d_key in COMMON_NAMES:
            # Strict institutional anchor to eliminate homonyms!
            if not CORE_INST_RE.search(aff):
                return None
            if not BIO_FIELD_RE.search(aff + " " + rec["title"]):
                return None
        else:
            if not (CORE_INST_RE.search(aff) or BIO_FIELD_RE.search(aff + " " + rec["title"])):
                return None
        if idx == n - 1 or idx == n - 2:
            role = "senior_last_or_co_last"
        elif idx == 0 or a["eq"]:
            role = "first_or_cofirst"
        else:
            role = f"middle_{idx+1}_of_{n}"
        return (idx, role, aff[:200])
    return None

def is_valid_excel_bytes(data):
    return bool(data and len(data) >= 512 and (data[:4] == b"PK\x03\x04" or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"))

def existing_excels_for_pmid(pmid):
    found = []
    for root_d in (os.path.join(DL_DIR, pmid), os.path.join(UNPACK_DIR, pmid)):
        if os.path.isdir(root_d):
            for fn in os.listdir(root_d):
                if fn.lower().endswith((".xlsx", ".xlsm", ".xls")):
                    fp = os.path.join(root_d, fn)
                    if os.path.getsize(fp) >= 512:
                        found.append(fp)
    return found

def save_and_unpack(data, dest_path, pmid):
    out = []
    if not data or len(data) < 512:
        return out
    if dest_path.lower().endswith(".zip") and data[:4] == b"PK\x03\x04":
        with open(dest_path, "wb") as f:
            f.write(data)
        udir = os.path.join(UNPACK_DIR, pmid)
        os.makedirs(udir, exist_ok=True)
        try:
            with zipfile.ZipFile(dest_path, "r") as zf:
                for nm in zf.namelist():
                    if nm.lower().endswith((".xlsx", ".xlsm", ".xls")) and "__macosx" not in nm.lower():
                        b = zf.read(nm)
                        if is_valid_excel_bytes(b):
                            safe = re.sub(r"[^A-Za-z0-9_.\-]", "_", os.path.basename(nm))
                            outp = os.path.join(udir, safe)
                            with open(outp, "wb") as fw:
                                fw.write(b)
                            out.append(outp)
        except Exception:
            pass
    elif is_valid_excel_bytes(data):
        with open(dest_path, "wb") as f:
            f.write(data)
        out.append(dest_path)
    return out

def process_paper(p):
    pmid, pmcid, doi = p["pmid"], p["pmcid"], p["doi"]
    excels = existing_excels_for_pmid(pmid)
    xml_path = ""
    if pmcid:
        xp = os.path.join(XML_DIR, f"{pmcid}.xml")
        if os.path.exists(xp) and os.path.getsize(xp) > 500:
            xml_path = xp
        else:
            raw = http_get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=14, retries=1)
            if raw and b"<article" in raw[:1000]:
                with open(xp, "wb") as f:
                    f.write(raw)
                xml_path = xp

    # If Nature DOI and we don't already have MOESM excels on disk, fetch article HTML + Source Data directly
    if doi and NATURE_DOI_RE.match(doi) and not excels:
        art_code = doi.split("/", 1)[1]
        html = http_get(f"https://www.nature.com/articles/{art_code}", timeout=12, retries=1)
        if html:
            htxt = html.decode("utf-8", "ignore")
            links = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+?\.(?:xlsx|xls|zip)', htxt, re.I)))
            pdir = os.path.join(DL_DIR, pmid)
            for lk in links[:20]:
                fn = os.path.basename(urllib.parse.urlparse(lk).path)
                os.makedirs(pdir, exist_ok=True)
                dest = os.path.join(pdir, fn)
                if os.path.exists(dest) and os.path.getsize(dest) >= 512:
                    if dest.lower().endswith((".xlsx", ".xls")): excels.append(dest)
                    continue
                data = http_get(lk, timeout=18, retries=0)
                if data:
                    excels.extend(save_and_unpack(data, dest, pmid))

    # For non-Nature PMC papers with XML mentioning .xlsx/.xls/.zip and no excels yet, single fast EPMC supp try
    if xml_path and not excels and not (doi and NATURE_DOI_RE.match(doi)):
        txt = open(xml_path, "r", encoding="utf-8", errors="ignore").read()
        if re.search(r"\.(xlsx|xlsm|xls|zip)", txt, re.I):
            zpath = os.path.join(DL_DIR, pmid, f"{pmcid}_supp.zip")
            os.makedirs(os.path.dirname(zpath), exist_ok=True)
            data = http_get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles", timeout=15, retries=0)
            if data and data[:4] == b"PK\x03\x04":
                excels.extend(save_and_unpack(data, zpath, pmid))

    # Deduplicate by (basename, size)
    seen = set()
    uniq = []
    for fp in excels:
        if os.path.exists(fp):
            k = (os.path.basename(fp), os.path.getsize(fp))
            if k not in seen:
                seen.add(k)
                uniq.append(fp)
    p["xml_path"] = xml_path
    p["excel_files"] = uniq
    return p

def main():
    t0 = time.time()
    excl_pmids, excl_dois, excl_pmcids = load_exclusion()
    disciples = json.load(open(os.path.join(BASE, "bh_top_disciples_selected.json"), encoding="utf-8"))
    print(f"[EXCL] {len(excl_pmids)} PMIDs / {len(excl_dois)} DOIs / {len(excl_pmcids)} PMCIDs | Disciples={len(disciples)}")

    candidates = []
    seen_p, seen_d = set(), set()

    for d in disciples:
        fn, ln, dkey, label = d["display_fore"], d["display_last"], d["key"], d["display_name"]
        aff_q = d.get("aff_query", "")
        if aff_q:
            q = f'"{ln} {fn}"[Full Author Name] AND ({aff_q}) AND 2013:2026[DP]'
        else:
            q = f'"{ln} {fn}"[Full Author Name] AND ("China"[Affiliation] OR "Beijing"[Affiliation] OR "Wuhan"[Affiliation] OR "Hefei"[Affiliation] OR "Zhengzhou"[Affiliation] OR "Guangzhou"[Affiliation] OR "Tianjin"[Affiliation]) AND 2013:2026[DP]'
        ids = esearch(q, retmax=160)
        arts = efetch_articles(ids, batch=100) if ids else []
        kw, ki, sk = 0, 0, 0
        for rec in arts:
            if any(pt in rec["pub_types"] for pt in ("retracted publication", "retraction of publication", "published erratum", "comment", "editorial", "letter")):
                continue
            m = match_disciple(rec, dkey, fn, ln)
            if not m:
                continue
            idx, role, aff = m
            with_bh = has_bo_huang(rec)
            # For independent papers keep senior/first OR open-Excel journals
            if not with_bh and role.startswith("middle_") and not (NATURE_DOI_RE.match(rec["doi"]) or EXCEL_HINT_RE.search(rec["journal"])):
                continue
            if rec["pmid"] in excl_pmids or (rec["doi"] and rec["doi"] in excl_dois) or (rec["pmcid"] and rec["pmcid"] in excl_pmcids):
                sk += 1
                continue
            if rec["pmid"] in seen_p or (rec["doi"] and rec["doi"] in seen_d):
                continue
            seen_p.add(rec["pmid"])
            if rec["doi"]: seen_d.add(rec["doi"])
            prio = 0
            if NATURE_DOI_RE.match(rec["doi"]): prio += 4
            if EXCEL_HINT_RE.search(rec["journal"]): prio += 2
            if rec["pmcid"]: prio += 2
            if role == "senior_last_or_co_last": prio += 2
            candidates.append({
                "pmid": rec["pmid"], "doi": rec["doi"], "pmcid": rec["pmcid"],
                "year": rec["year"], "journal": rec["journal"], "title": rec["title"][:160],
                "disciple": label, "disciple_key": dkey,
                "hub_id": f"bh3_{dkey}_{'withBH' if with_bh else 'indep'}",
                "with_bo_huang": with_bh,
                "author_role": f"{role} ({idx+1}/{len(rec['authors'])})",
                "aff": aff, "prio": prio,
                "last_author": rec["authors"][-1]["full"] if rec["authors"] else "",
                "xml_path": "", "excel_files": [],
            })
            if with_bh: kw += 1
            else: ki += 1
        print(f"  {label:18s} | WITH_BH={kw:2d} | INDEP={ki:2d} | excl={sk:2d}")

    ov_p = sum(1 for c in candidates if c["pmid"] in excl_pmids)
    ov_d = sum(1 for c in candidates if c["doi"] and c["doi"] in excl_dois)
    ov_c = sum(1 for c in candidates if c["pmcid"] and c["pmcid"] in excl_pmcids)
    assert ov_p == 0 and ov_d == 0 and ov_c == 0, f"Overlap {ov_p}/{ov_d}/{ov_c}"

    # Download ALL downloadable Nature/PMC papers (prioritize Nature + senior independent + WITH BH)
    dl_targets = [c for c in candidates if c["pmcid"] or (c["doi"] and NATURE_DOI_RE.match(c["doi"]))]
    dl_targets.sort(key=lambda x: (x["prio"], x["year"]), reverse=True)
    print(f"[TURBO-DL] Candidates={len(candidates)} | Targets={len(dl_targets)} | Overlap=0/0/0")

    downloaded = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(process_paper, c) for c in dl_targets]
        done = 0
        for fut in as_completed(futs):
            downloaded.append(fut.result())
            done += 1
            if done % 25 == 0 or done == len(dl_targets):
                n_xl = sum(1 for x in downloaded if x["excel_files"])
                n_wb = sum(len(x["excel_files"]) for x in downloaded)
                n_xml = sum(1 for x in downloaded if x["xml_path"])
                print(f"  [{time.time()-t0:5.1f}s] {done}/{len(dl_targets)} | XMLs={n_xml} | Excel papers={n_xl} ({n_wb} wbs)")

    manifest = {
        "total_candidates": len(candidates),
        "total_downloaded": len(downloaded),
        "open_excel_papers": sum(1 for x in downloaded if x["excel_files"]),
        "total_excel_workbooks": sum(len(x["excel_files"]) for x in downloaded),
        "total_xmls": sum(1 for x in downloaded if x["xml_path"]),
        "overlap_assertion": {"pmid_overlap": ov_p, "doi_overlap": ov_d, "pmcid_overlap": ov_c},
        "papers": downloaded,
    }
    with open(os.path.join(BASE, "harvest_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"[DONE] {manifest['open_excel_papers']} Excel papers ({manifest['total_excel_workbooks']} wbs), {manifest['total_xmls']} XMLs in {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
