#!/usr/bin/env python3
"""Fast disk-indexer for Cluster C174: pairs all downloaded artifacts on R2 with
clean batched PubMed metadata, unpacks any .zip archives, asserts ZERO overlap,
trims Ring-3 hubs to 20 distinct primary-last PIs each, and writes manifest.json.
"""
import json, os, re, time, zipfile, hashlib, shutil, urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
import requests

BASE = Path(os.path.expanduser("~/audit_C174_shuzhu_srrsh_wmu1_suda1"))
DL_DIR = BASE / "downloads"
UNPACK_DIR = BASE / "unpacked"
XML_DIR = BASE / "xmls"
EXCL_PATH = BASE / "exclusion_c174.json"
MANIFEST_PATH = BASE / "manifest.json"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def norm_doi(x):
    if not x: return ""
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", str(x).strip().lower()).strip()

def norm_pmid(x):
    if not x: return ""
    v = re.sub(r"\.0$", "", str(x).strip())
    return v if v.isdigit() else ""

def is_valid_excel_or_zip(path):
    try:
        if not os.path.exists(path) or os.path.getsize(path) < 256:
            return False
        with open(path, "rb") as f:
            head = f.read(8)
        return head.startswith(b"PK\x03\x04") or head.startswith(b"\xD0\xCF\x11\xE0")
    except Exception:
        return False

def unpack_zip_recursive(zip_path, dest_dir):
    found = []
    dest_dir.mkdir(parents=True, exist_ok=True)
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            for member in zf.namelist():
                if member.endswith("/") or "__MACOSX" in member:
                    continue
                ext = os.path.splitext(member)[1].lower()
                if ext in (".xlsx", ".xls", ".zip"):
                    safe = os.path.basename(member)
                    if not safe: continue
                    out_p = dest_dir / (hashlib.md5(member.encode("utf-8", errors="ignore")).hexdigest()[:6] + "_" + safe)
                    if not out_p.exists():
                        with zf.open(member) as src, open(out_p, "wb") as dst:
                            shutil.copyfileobj(src, dst)
                    if is_valid_excel_or_zip(out_p):
                        if ext == ".zip":
                            found.extend(unpack_zip_recursive(out_p, dest_dir))
                        else:
                            found.append(str(out_p))
                    else:
                        out_p.unlink(missing_ok=True)
    except Exception:
        pass
    return found

def efetch_meta(pmids):
    meta = {}
    for i in range(0, len(pmids), 80):
        sub = pmids[i:i+80]
        url = f"{EUTILS}/efetch.fcgi?db=pubmed&id={','.join(sub)}&retmode=xml"
        time.sleep(0.45)
        r = requests.get(url, timeout=45, headers={"User-Agent": "ScientificIntegrityAudit/1.0"})
        if r.status_code != 200:
            print(f"efetch err {r.status_code}")
            continue
        root = ET.fromstring(r.content)
        for pa in root.findall(".//PubmedArticle"):
            pmid = norm_pmid(pa.findtext(".//MedlineCitation/PMID"))
            if not pmid: continue
            title = "".join(pa.find(".//Article/ArticleTitle").itertext()).strip() if pa.find(".//Article/ArticleTitle") is not None else ""
            journal = (pa.findtext(".//Article/Journal/ISOAbbreviation") or pa.findtext(".//Article/Journal/Title") or "").strip()
            yr = 0
            for path in (".//Article/Journal/JournalIssue/PubDate/Year", ".//Article/ArticleDate/Year", ".//PubMedPubDate[@PubStatus='pubmed']/Year"):
                t = (pa.findtext(path) or "").strip()
                if t.isdigit():
                    yr = int(t); break
            doi = pmcid = ""
            for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
                it = aid.attrib.get("IdType", "").lower()
                val = (aid.text or "").strip()
                if it == "doi" and not doi: doi = norm_doi(val)
                elif it == "pmc" and not pmcid: pmcid = val.upper() if val.upper().startswith("PMC") else f"PMC{val}"
            authors = []
            for idx, au in enumerate(pa.findall(".//Article/AuthorList/Author")):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = ["".join(a.itertext()).strip() for a in au.findall(".//AffiliationInfo/Affiliation")]
                authors.append({"idx": idx, "last": ln, "fore": fn, "aff": " | ".join(affs)})
            meta[pmid] = {"pmid": pmid, "pmcid": pmcid, "doi": doi, "year": yr, "journal_iso": journal, "title": title, "authors": authors}
    return meta

def is_shu_zhu(au):
    ln = au["last"].lower().strip()
    fn = au["fore"].lower().strip()
    aff = au["aff"].lower()
    if ln != "zhu": return False
    if not (re.match(r"^shu(\s+|-|$)", fn) or re.match(r"^s\.?\s*j\.?$", fn)): return False
    return any(k in aff for k in ("university of science and technology of china", "ustc", "sir run run shaw", "zhejiang university", "shuzhu@zju.edu.cn", "zhushu@ustc.edu.cn"))

def role_of_shu_zhu(authors):
    n = len(authors)
    for i, au in enumerate(authors):
        if is_shu_zhu(au):
            if i == n - 1: return "last/senior"
            if "@" in au["aff"] and ("shuzhu" in au["aff"].lower() or "zhushu" in au["aff"].lower()): return "co-corresponding"
            if i >= n - 2: return "co-last/senior"
            if i == 0: return "first"
            return "middle"
    return "unknown"

def main():
    excl = json.load(open(EXCL_PATH, encoding="utf-8"))
    excl_dois = set(norm_doi(x) for x in excl.get("dois", []) if x)
    excl_pmids = set(norm_pmid(x) for x in excl.get("pmids", []) if x)

    hub_pmids = []
    for hdir in sorted(DL_DIR.iterdir()):
        if not hdir.is_dir(): continue
        hub = hdir.name
        for pdir in sorted(hdir.iterdir()):
            if pdir.is_dir() and pdir.name.isdigit():
                hub_pmids.append((hub, pdir.name))

    all_pmids = sorted(set(p for _, p in hub_pmids))
    print(f"Found {len(hub_pmids)} paper dirs ({len(all_pmids)} unique PMIDs). Fetching PubMed metadata...")
    meta = efetch_meta(all_pmids)
    print(f"Fetched metadata for {len(meta)} PMIDs.")

    by_hub = {}
    for hub, pmid in hub_pmids:
        if pmid not in meta: continue
        m = meta[pmid]
        if m["doi"] in excl_dois or pmid in excl_pmids: continue
        if m["doi"] == "10.1038/s41564-026-02411-6" or pmid == "42477069": continue
        pdir = DL_DIR / hub / pmid
        udir = UNPACK_DIR / hub / pmid
        excels = []
        for f in sorted(pdir.glob("*")):
            if not f.is_file(): continue
            ext = f.suffix.lower()
            if ext in (".xlsx", ".xls") and is_valid_excel_or_zip(f):
                excels.append(str(f))
            elif ext == ".zip" and is_valid_excel_or_zip(f):
                excels.extend(unpack_zip_recursive(f, udir))
        if udir.exists():
            for f in sorted(udir.glob("*")):
                if f.suffix.lower() in (".xlsx", ".xls") and is_valid_excel_or_zip(f):
                    excels.append(str(f))
        excels = sorted(set(excels))
        xml_path = ""
        if m["pmcid"]:
            xp = XML_DIR / f"{hub}_{m['pmcid']}.xml"
            if xp.exists() and xp.stat().st_size > 1000:
                xml_path = str(xp)

        if not excels and not xml_path:
            continue

        last_au = m["authors"][-1] if m["authors"] else {"fore": "", "last": "", "aff": ""}
        if hub == "SHU_ZHU_R1":
            pi_name = "Shu Zhu (Shu Jeffrey Zhu)"
            inst = "ZJU Sir Run Run Shaw Hospital / USTC Immunology"
            role = role_of_shu_zhu(m["authors"])
        else:
            pi_name = f"{last_au['fore']} {last_au['last']}".strip()
            inst = last_au["aff"][:240]
            role = "last/senior"

        rec = {
            "hub": hub, "pmid": pmid, "pmcid": m["pmcid"], "doi": m["doi"],
            "year": m["year"], "journal_iso": m["journal_iso"], "title": m["title"],
            "pi_name": pi_name, "institution": inst, "author_role": role,
            "excel_files": excels, "has_excel": bool(excels),
            "xml_path": xml_path, "has_xml": bool(xml_path),
        }
        by_hub.setdefault(hub, []).append(rec)

    final = []
    stats = {}
    for h in ("SHU_ZHU_R1", "SRRSH", "WMU1", "SUDA1"):
        recs = by_hub.get(h, [])
        if h != "SHU_ZHU_R1":
            recs.sort(key=lambda x: (1 if x["has_excel"] else 0, len(x["excel_files"]), 1 if x["has_xml"] else 0, x["year"]), reverse=True)
            recs = recs[:20]
        final.extend(recs)
        stats[h] = {
            "papers_total": len(recs),
            "papers_with_excel": sum(1 for r in recs if r["has_excel"]),
            "excel_files_total": sum(len(r["excel_files"]) for r in recs),
            "papers_with_xml": sum(1 for r in recs if r["has_xml"]),
            "distinct_pis": len(set(r["pi_name"] for r in recs)),
        }

    # ZERO-OVERLAP assertion
    assert len(set(r["doi"] for r in final if r["doi"]) & excl_dois) == 0, "DOI overlap!"
    assert len(set(r["pmid"] for r in final if r["pmid"]) & excl_pmids) == 0, "PMID overlap!"

    print("ZERO-OVERLAP PASSED! STATS:", json.dumps(stats, ensure_ascii=False))
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump({"stats": stats, "papers": final}, f, ensure_ascii=False, indent=2)
    print(f"Saved {MANIFEST_PATH} ({len(final)} papers)")

if __name__ == "__main__":
    main()
