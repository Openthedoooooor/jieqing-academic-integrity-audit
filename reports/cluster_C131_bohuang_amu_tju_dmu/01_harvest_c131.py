#!/usr/bin/env python3
"""
Cluster C131 Phase-1 Harvester (Runs on R2).
  Arm 1: 7 C107 New L1 Labs Full Career Disambiguated Portfolios (excl. C107 seeds & C1-C130)
         - Bo Huang* (CAMS IBMS / early HUST Tongji Med)
         - AMU 6 Labs: Shiming Yang*, Yinghui Huang*, Yong He*, Yi Tian*, Jianxiang Zhang*, Wenyue Xu*
  Arm 2: Tianjin University (TJU) LifeSci / Pharmacy / BiomedEng Ring-3 Baseline (n=20 distinct last/corr PIs, excl. Xiao-Dong Zhang)
  Arm 3: Dalian Medical University (DMU & 1st/2nd Affil Hosps) Ring-3 Baseline (n=20 distinct last/corr PIs, excl. Deyu Fang)

Strict rules:
  - Uses ./PubmedData/ArticleIdList/ArticleId + ELocationID ONLY (never .//ArticleId)
  - 0% overlap with C1-C130 shield (73,278 PMIDs, 74,440 DOIs)
  - Unpacks ALL .zip / .rar / .7z SI archives cleanly
  - Direct nature.com ESM + Springer/BMC + NCBI oa.fcgi + PMC efetch XML
"""

import csv
import gzip
import json
import os
import re
import shutil
import subprocess
import tarfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

BASE = "/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu"
XLSX_DIR = f"{BASE}/xlsx"
XML_DIR = f"{BASE}/xml"
os.makedirs(XLSX_DIR, exist_ok=True)
os.makedirs(XML_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}

shield = json.load(open(f"{BASE}/c131_exclusions.json"))
EX_PMIDS = set(str(x) for x in shield["pmids"])
EX_DOIS = set(str(x).lower().strip() for x in shield["dois"])

# Explicit seeds & exclusions
EX_PMIDS.update(["41826762", "40819131", "42811043", "35197546", "41102557", "40715133", "41882012"])
EX_DOIS.update([
    "10.1038/s41589-026-02161-w", "10.1038/s41467-025-62956-8", "10.1038/s41467-026-77325-2",
    "10.1038/s42003-022-03111-7", "10.1038/s41551-025-01514-5", "10.1038/s41467-025-62248-1",
    "10.1038/s41467-026-70966-3",
])

MAX_WB_BYTES = 45 * 1024 * 1024


def http_get(url, timeout=16, retries=1, max_bytes=45 * 1024 * 1024, max_total_sec=22):
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            t_start = time.time()
            with urllib.request.urlopen(req, timeout=timeout) as r:
                cl = r.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return None
                chunks = []
                total = 0
                while True:
                    if time.time() - t_start > max_total_sec:
                        return None
                    buf = r.read(65536)
                    if not buf:
                        break
                    total += len(buf)
                    if total > max_bytes:
                        return None
                    chunks.append(buf)
                return b"".join(chunks)
        except Exception:
            if i < retries:
                time.sleep(0.4 * (i + 1))
    return None


def esearch_pmids(term, retmax=500):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        f"db=pubmed&retmode=json&retmax={retmax}&sort=pub+date&term=" + urllib.parse.quote(term)
    )
    raw = http_get(url, timeout=20, retries=3)
    if not raw:
        return []
    try:
        return json.loads(raw.decode("utf-8", "ignore")).get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def efetch_pubmed_batch(pmids):
    out = []
    for i in range(0, len(pmids), 150):
        chunk = pmids[i:i + 150]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id={','.join(chunk)}"
        raw = http_get(url, timeout=30, retries=3)
        time.sleep(0.35)
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext("./MedlineCitation/PMID") or "").strip()
            if not pmid:
                continue
            pub_types = [pt.text.strip() for pt in art.findall("./MedlineCitation/Article/PublicationTypeList/PublicationType") if pt.text]
            pt_l = " | ".join(pub_types).lower()
            is_ret = ("retracted publication" in pt_l) or ("retraction of publication" in pt_l)
            is_err = ("published erratum" in pt_l) or ("erratum" in pt_l)
            is_rev = ("review" in pt_l) and ("systematic review" not in pt_l or True)

            # STRICT XPath: NEVER .//ArticleId!
            doi = ""
            pmcid = ""
            for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
                tp = aid.attrib.get("IdType", "")
                val = (aid.text or "").strip()
                if tp == "doi" and val:
                    doi = val.lower()
                elif tp == "pmc" and val:
                    pmcid = val if val.startswith("PMC") else f"PMC{val}"
            if not doi:
                for el in art.findall("./MedlineCitation/Article/ELocationID"):
                    if el.attrib.get("EIdType") == "doi" and el.text:
                        doi = el.text.strip().lower()
                        break

            # Year
            yr = None
            for yp in [
                "./MedlineCitation/Article/Journal/JournalIssue/PubDate/Year",
                "./MedlineCitation/Article/ArticleDate/Year",
                "./MedlineCitation/Article/Journal/JournalIssue/PubDate/MedlineDate",
            ]:
                v = art.findtext(yp)
                if v:
                    m = re.search(r"(19|20)\d{2}", v)
                    if m:
                        yr = int(m.group(0))
                        break

            journal = (art.findtext("./MedlineCitation/Article/Journal/Title") or "").strip()
            ta = (art.findtext("./MedlineCitation/MedlineJournalInfo/MedlineTA") or "").strip()
            title = "".join(art.find("./MedlineCitation/Article/ArticleTitle").itertext()).strip() if art.find("./MedlineCitation/Article/ArticleTitle") is not None else ""
            abstract = " ".join("".join(ab.itertext()) for ab in art.findall("./MedlineCitation/Article/Abstract/AbstractText"))

            has_erratum_link = False
            for cc in art.findall("./MedlineCitation/CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if rt in ("ErratumIn", "UpdateIn"):
                    has_erratum_link = True
                if rt == "RetractionIn":
                    is_ret = True

            authors = []
            for au in art.findall("./MedlineCitation/Article/AuthorList/Author"):
                last = (au.findtext("LastName") or "").strip()
                fore = (au.findtext("ForeName") or "").strip()
                init = (au.findtext("Initials") or "").strip()
                affs = [(a.text or "").strip() for a in au.findall("./AffiliationInfo/Affiliation") if a.text]
                authors.append({"last": last, "fore": fore, "init": init, "name": f"{fore} {last}".strip(), "affs": affs})

            out.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "pub_year": yr,
                "journal": journal,
                "ta": ta,
                "title": title,
                "abstract": abstract[:1500],
                "pub_types": pub_types,
                "is_retracted": is_ret,
                "is_erratum_record": is_err,
                "is_review": ("review" in pt_l) or ("editorial" in pt_l) or ("letter" in pt_l) or ("comment" in pt_l),
                "has_erratum": has_erratum_link,
                "authors": authors,
            })
    return out


def norm_author_key(au):
    last = re.sub(r"[^a-z]", "", (au.get("last") or "").lower())
    fore = re.sub(r"[^a-z]", "", (au.get("fore") or "").lower())
    return f"{last}_{fore}"


def unpack_archive_excels(arch_path, dest_dir, prefix):
    """Unpack .zip / .rar / .7z and return list of extracted .xlsx/.xls paths."""
    found = []
    lo = arch_path.lower()
    tmp_dir = arch_path + "_unpack"
    os.makedirs(tmp_dir, exist_ok=True)
    try:
        if lo.endswith(".zip"):
            with zipfile.ZipFile(arch_path) as zf:
                for info in zf.infolist():
                    if info.is_dir() or info.file_size > MAX_WB_BYTES:
                        continue
                    bn = os.path.basename(info.filename)
                    if bn.startswith("._") or "__MACOSX" in info.filename:
                        continue
                    if bn.lower().endswith((".xlsx", ".xls")):
                        safe_bn = re.sub(r"[^\w.\-]", "_", bn)
                        out_p = os.path.join(dest_dir, f"{prefix}__{safe_bn}")
                        with zf.open(info) as src, open(out_p, "wb") as dst:
                            shutil.copyfileobj(src, dst)
                        found.append(out_p)
        elif lo.endswith((".rar", ".7z")):
            cmd = ["7z", "x", "-y", f"-o{tmp_dir}", arch_path] if shutil.which("7z") else (
                ["unrar", "x", "-o+", arch_path, tmp_dir] if (lo.endswith(".rar") and shutil.which("unrar")) else None
            )
            if cmd:
                subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=25)
                for r, _, fs in os.walk(tmp_dir):
                    for f in fs:
                        if f.startswith("._") or "__MACOSX" in r:
                            continue
                        if f.lower().endswith((".xlsx", ".xls")):
                            src = os.path.join(r, f)
                            if os.path.getsize(src) <= MAX_WB_BYTES:
                                safe_bn = re.sub(r"[^\w.\-]", "_", f)
                                out_p = os.path.join(dest_dir, f"{prefix}__{safe_bn}")
                                shutil.copy2(src, out_p)
                                found.append(out_p)
    except Exception:
        pass
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        try:
            os.remove(arch_path)
        except Exception:
            pass
    return found


def harvest_paper_assets(rec, lab_id, fetch_xml=True):
    """Download open Excel workbooks (incl. unpacking .zip/.rar/.7z) + PMC XML."""
    pmid = rec["pmid"]
    pmcid = rec.get("pmcid", "")
    doi = rec.get("doi", "")
    dest_dir = os.path.join(XLSX_DIR, lab_id, f"PMID_{pmid}")
    xml_sub = os.path.join(XML_DIR, lab_id)
    os.makedirs(xml_sub, exist_ok=True)

    xlsx_files = []
    channels = []

    # Resume check: if already downloaded in dest_dir, reuse immediately!
    if os.path.isdir(dest_dir):
        existing = sorted(
            os.path.join(dest_dir, f) for f in os.listdir(dest_dir)
            if f.lower().endswith((".xlsx", ".xls")) and os.path.getsize(os.path.join(dest_dir, f)) > 500
        )
        if existing:
            xlsx_files = existing
            channels.append("cached_xlsx")

    # Channel 1: Direct Nature / Springer / BMC article HTML ESM scraping
    esm_urls = []
    if (not xlsx_files) and doi.startswith("10.1038/"):
        suf = doi.split("/", 1)[1]
        raw_h = http_get(f"https://www.nature.com/articles/{suf}", timeout=14, retries=1, max_bytes=8*1024*1024, max_total_sec=16)
        if raw_h:
            h = raw_h.decode("utf-8", "ignore")
            # Check live retraction on publisher page (STRICT banner/meta check — NEVER match random reference citations!)
            if re.search(r'<title>[^<]*Retraction Note|This article (has been|was) retracted|c-article-status[^>]*retract', h, re.I):
                return {"retracted_live": True, "xlsx_files": [], "xml_path": "", "channels": []}
            links = re.findall(r'(?:https?:)?//static-content\.springer\.com/esm/[^"\'\s<>]+|(?:https?:)?//media\.springernature\.com/original/springer-static/[^"\'\s<>]+', h)
            for u in links:
                u = u.replace("&amp;", "&")
                if u.startswith("//"):
                    u = "https:" + u
                if re.search(r"\.(xlsx|xls|zip|rar|7z)(\?|$)", u, re.I):
                    if u not in esm_urls:
                        esm_urls.append(u)
            if esm_urls:
                channels.append("nature_esm")
    elif (not xlsx_files) and doi.startswith(("10.1186/", "10.1007/")):
        raw_h = http_get(f"https://doi.org/{doi}", timeout=14, retries=1, max_bytes=8*1024*1024, max_total_sec=16)
        if raw_h:
            h = raw_h.decode("utf-8", "ignore")
            if re.search(r'<title>[^<]*Retraction Note|This article (has been|was) retracted|c-article-status[^>]*retract', h, re.I):
                return {"retracted_live": True, "xlsx_files": [], "xml_path": "", "channels": []}
            links = re.findall(r'(?:https?:)?//static-content\.springer\.com/esm/[^"\'\s<>]+', h)
            for u in links:
                u = u.replace("&amp;", "&")
                if u.startswith("//"):
                    u = "https:" + u
                if re.search(r"\.(xlsx|xls|zip|rar|7z)(\?|$)", u, re.I) and u not in esm_urls:
                    esm_urls.append(u)
            if esm_urls:
                channels.append("springer_bmc_esm")

    # Download ESM links
    if esm_urls:
        os.makedirs(dest_dir, exist_ok=True)
        for idx, u in enumerate(esm_urls[:24]):
            bn = os.path.basename(urllib.parse.urlparse(u).path)
            bn = re.sub(r"[^\w.\-]", "_", bn)
            if not bn:
                bn = f"esm_{idx}.xlsx"
            data = http_get(u, timeout=16, retries=1, max_bytes=MAX_WB_BYTES, max_total_sec=22)
            if not data or len(data) > MAX_WB_BYTES or len(data) < 512:
                continue
            out_p = os.path.join(dest_dir, bn)
            with open(out_p, "wb") as f:
                f.write(data)
            if bn.lower().endswith((".zip", ".rar", ".7z")):
                prefix = os.path.splitext(bn)[0]
                xlsx_files.extend(unpack_archive_excels(out_p, dest_dir, prefix))
            elif bn.lower().endswith((".xlsx", ".xls")):
                xlsx_files.append(out_p)

    # Channel 2: Fast NCBI oa.fcgi package fallback (ONLY non-Nature OA journals known to ship Excel Source Data, capped 25 MB & 18s!)
    ta_l = (rec.get("ta") or "").lower()
    is_sd_oa_journal = any(k in ta_l for k in [
        "elife", "plos biol", "embo", "j clin invest", "sci adv", "sci transl", "cell rep",
        "mol cell", "immunity", "cell metab", "cancer cell", "dev cell", "cell host",
        "j exp med", "j exp clin", "mol cancer", "j transl med", "bmc", "cell death",
        "cell biosci", "theranostics", "adv sci", "proc natl acad", "nucleic acids", "clin transl"
    ])
    if (not xlsx_files) and pmcid and (not doi.startswith("10.1038/")) and is_sd_oa_journal:
        oa_raw = http_get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}", timeout=10, retries=0, max_bytes=2*1024*1024, max_total_sec=12)
        if oa_raw:
            oa_txt = oa_raw.decode("utf-8", "ignore")
            m = re.search(r'href="(ftp://[^"]+\.tar\.gz|https://[^"]+\.tar\.gz)"', oa_txt)
            if m:
                turl = m.group(1).replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
                tdata = http_get(turl, timeout=14, retries=0, max_bytes=25 * 1024 * 1024, max_total_sec=18)
                if tdata and len(tdata) < 25 * 1024 * 1024:
                    os.makedirs(dest_dir, exist_ok=True)
                    tp = os.path.join(dest_dir, f"{pmcid}.tar.gz")
                    with open(tp, "wb") as f:
                        f.write(tdata)
                    try:
                        with tarfile.open(tp, "r:gz") as tf:
                            for mem in tf.getmembers():
                                if not mem.isfile() or mem.size > MAX_WB_BYTES:
                                    continue
                                mbn = os.path.basename(mem.name)
                                if mbn.lower().endswith((".xlsx", ".xls", ".zip", ".rar", ".7z")):
                                    safe_bn = re.sub(r"[^\w.\-]", "_", mbn)
                                    out_p = os.path.join(dest_dir, safe_bn)
                                    ef = tf.extractfile(mem)
                                    if ef:
                                        with open(out_p, "wb") as dst:
                                            shutil.copyfileobj(ef, dst)
                                        if safe_bn.lower().endswith((".zip", ".rar", ".7z")):
                                            xlsx_files.extend(unpack_archive_excels(out_p, dest_dir, os.path.splitext(safe_bn)[0]))
                                        else:
                                            xlsx_files.append(out_p)
                        if xlsx_files:
                            channels.append("pmc_oa_targz")
                    except Exception:
                        pass
                    finally:
                        try:
                            os.remove(tp)
                        except Exception:
                            pass

    # Channel 3: PMC OA XML via NCBI efetch
    xml_path = ""
    if fetch_xml and pmcid:
        xp = os.path.join(xml_sub, f"PMID_{pmid}_{pmcid}.xml")
        if os.path.exists(xp) and os.path.getsize(xp) > 1000:
            xml_path = xp
        else:
            xraw = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml", timeout=18, retries=1)
            if xraw and b"<article" in xraw[:4000] and len(xraw) > 2000:
                with open(xp, "wb") as f:
                    f.write(xraw)
                xml_path = xp
                channels.append("pmc_xml")

    # Deduplicate xlsx paths & clean empty dir
    xlsx_files = sorted(set(x for x in xlsx_files if os.path.exists(x) and os.path.getsize(x) > 500))
    if not xlsx_files and os.path.isdir(dest_dir):
        shutil.rmtree(dest_dir, ignore_errors=True)

    return {"retracted_live": False, "xlsx_files": xlsx_files, "xml_path": xml_path, "channels": channels}


def match_arm1_author(rec, target_last, target_fore_re, aff_allow_re, aff_deny_re=None):
    """Strict author-level affiliation disambiguation."""
    authors = rec.get("authors", [])
    n = len(authors)
    for idx, au in enumerate(authors):
        if (au.get("last") or "").strip().lower() != target_last.lower():
            continue
        fore = (au.get("fore") or "").strip()
        if not re.match(target_fore_re, fore, re.I):
            continue
        aff_str = " | ".join(au.get("affs", []))
        # If individual author affs are empty (older PubMed records), check article-level affs
        if not aff_str:
            aff_str = " | ".join(a for x in authors for a in x.get("affs", []))
        if aff_deny_re and re.search(aff_deny_re, aff_str, re.I):
            continue
        if re.search(aff_allow_re, aff_str, re.I):
            is_corr = (idx == n - 1) or (idx >= max(0, n - 3) and ("@" in aff_str))
            return True, f"{idx+1}/{n}", is_corr, au["name"]
    return False, "", False, ""


def is_biomedical_tju(rec):
    """Ensure TJU Ring-3 papers are life sciences / pharmacy / biomedical / bio-materials (not pure batteries/photovoltaics)."""
    ta = (rec.get("ta") or "").lower()
    if any(j in ta for j in ["nat med", "nat cell biol", "nat metab", "nat immunol", "nat chem biol",
                             "nat biomed eng", "nat cancer", "nat plants", "nat struct mol biol",
                             "nat microbiol", "nat aging", "nat neurosci", "nat genet", "commun biol",
                             "signal transduct", "cell discov"]):
        return True
    txt = (rec.get("title", "") + " " + rec.get("abstract", "")).lower()
    bio_kw = r"\b(cell|cells|tumor|tumour|cancer|mice|mouse|murine|protein|enzyme|rna|dna|gene|genes|bacteria|bacterial|virus|viral|immune|immun|therapy|therapeutic|drug|pharm|clinical|patient|tissue|organ|bone|neural|neuron|brain|liver|kidney|heart|lung|gut|microbiota|antibiot|peptide|antibody|vaccine|biosensor|hydrogel|wound|inflamm|metabol|biosynth|synthetic biology|yeast|e\. coli|crispr|stem cell|mitochondr|apoptosis|ferroptosis|autophagy|macrophage|t cell)\b"
    nonbio_kw = r"\b(lithium[- ]ion|sodium[- ]ion|zinc[- ]ion|battery|batteries|photovoltaic|solar cell|perovskite solar|supercapacitor|electrocatalys|hydrogen evolution|co2 reduction|thermoelectric|semiconductor transistor|5g|antenna|metamaterial)\b"
    if re.search(nonbio_kw, txt) and not re.search(r"\b(tumor|cancer|mice|cell line|in vivo|therapy|patient|bacterial|biosensor|wound)\b", txt):
        return False
    return bool(re.search(bio_kw, txt))


def main():
    t0 = time.time()
    manifest = []
    paywalled = []
    seen_pmids = set(EX_PMIDS)
    seen_dois = set(EX_DOIS)
    raw_meta = {}
    arm_logs = {}

    # =========================================================================
    # ARM 1: 7 C107 NEW L1 LABS FULL CAREER DISAMBIGUATED HARVEST
    # =========================================================================
    ARM1_LABS = [
        {
            "lab_id": "arm1_cams_bo_huang",
            "sub_label": "Bo Huang (黄波, CAMS IBMS & early HUST Tongji Med)",
            "query": '("Bo Huang"[FAU] OR "Huang, Bo"[AU]) AND ("Institute of Basic Medical Sciences"[AD] OR "Chinese Academy of Medical Sciences"[AD] OR "Peking Union Medical College"[AD] OR "Huazhong University of Science and Technology"[AD] OR "Tongji Medical College"[AD]) AND 2014:2026[DP]',
            "last": "Huang", "fore_re": r"^Bo(\s|$)",
            "aff_allow": r"basic medical|medical sciences|peking union|cams|pumc|tongji|huazhong",
            "aff_deny": r"san francisco|ucsf|stanford|harvard|yale|mit|duke",
            "max_xml": 90,
        },
        {
            "lab_id": "arm1_amu_shiming_yang",
            "sub_label": "Shiming Yang (杨仕明, Xinqiao Hospital AMU)",
            "query": '("Shiming Yang"[FAU] OR "Shi-Ming Yang"[FAU] OR "Yang, Shiming"[AU]) AND ("Xinqiao"[AD] OR "Army Medical University"[AD] OR "Third Military Medical University"[AD]) AND 2014:2026[DP]',
            "last": "Yang", "fore_re": r"^Shi[- ]?Ming(\s|$)",
            "aff_allow": r"xinqiao|army medical|third military|chongqing",
            "aff_deny": None,
            "max_xml": 60,
        },
        {
            "lab_id": "arm1_amu_yinghui_huang",
            "sub_label": "Yinghui Huang (黄英辉, Xinqiao Hospital AMU)",
            "query": '("Yinghui Huang"[FAU] OR "Ying-Hui Huang"[FAU] OR "Huang, Yinghui"[AU]) AND ("Xinqiao"[AD] OR "Army Medical University"[AD] OR "Third Military Medical University"[AD]) AND 2014:2026[DP]',
            "last": "Huang", "fore_re": r"^Ying[- ]?Hui(\s|$)",
            "aff_allow": r"xinqiao|army medical|third military|chongqing",
            "aff_deny": None,
            "max_xml": 60,
        },
        {
            "lab_id": "arm1_amu_yong_he",
            "sub_label": "Yong He (何勇, Daping Hospital AMU)",
            "query": '("Yong He"[FAU] OR "He, Yong"[AU]) AND ("Daping"[AD] OR "Army Medical University"[AD] OR "Third Military Medical University"[AD]) AND 2014:2026[DP]',
            "last": "He", "fore_re": r"^Yong(\s|$)",
            "aff_allow": r"daping|army medical|third military|chongqing",
            "aff_deny": None,
            "max_xml": 60,
        },
        {
            "lab_id": "arm1_amu_yi_tian",
            "sub_label": "Yi Tian (田易, Inst. of Immunology / Basic Med AMU)",
            "query": '("Yi Tian"[FAU] OR "Tian, Yi"[AU]) AND ("Army Medical University"[AD] OR "Third Military Medical University"[AD]) AND 2014:2026[DP]',
            "last": "Tian", "fore_re": r"^Yi(\s|$)",
            "aff_allow": r"army medical|third military|chongqing",
            "aff_deny": None,
            "max_xml": 60,
        },
        {
            "lab_id": "arm1_amu_jianxiang_zhang",
            "sub_label": "Jianxiang Zhang (张建祥, College of Pharmacy AMU)",
            "query": '("Jianxiang Zhang"[FAU] OR "Jian-Xiang Zhang"[FAU] OR "Zhang, Jianxiang"[AU]) AND ("Army Medical University"[AD] OR "Third Military Medical University"[AD]) AND 2014:2026[DP]',
            "last": "Zhang", "fore_re": r"^Jian[- ]?Xiang(\s|$)",
            "aff_allow": r"army medical|third military|chongqing|pharmacy",
            "aff_deny": None,
            "max_xml": 60,
        },
        {
            "lab_id": "arm1_amu_wenyue_xu",
            "sub_label": "Wenyue Xu (徐文岳, Dept. of Pathogenic Biology AMU)",
            "query": '("Wenyue Xu"[FAU] OR "Wen-Yue Xu"[FAU] OR "Xu, Wenyue"[AU]) AND ("Army Medical University"[AD] OR "Third Military Medical University"[AD]) AND 2014:2026[DP]',
            "last": "Xu", "fore_re": r"^Wen[- ]?Yue(\s|$)",
            "aff_allow": r"army medical|third military|chongqing",
            "aff_deny": None,
            "max_xml": 60,
        },
    ]

    print("=== PHASE 1A: ARM 1 (7 C107 NEW L1 LABS) ===", flush=True)
    for cfg in ARM1_LABS:
        lid = cfg["lab_id"]
        pmids = esearch_pmids(cfg["query"], retmax=600)
        recs = efetch_pubmed_batch(pmids)
        kept = []
        hom_rej = 0
        ov_rej = 0
        ret_rej = 0
        rev_rej = 0
        for rec in recs:
            raw_meta[rec["pmid"]] = rec
            if rec["is_retracted"] or rec["is_erratum_record"]:
                ret_rej += 1
                continue
            if rec["is_review"]:
                rev_rej += 1
                continue
            if rec["pmid"] in seen_pmids or (rec["doi"] and rec["doi"] in seen_dois):
                ov_rej += 1
                continue
            ok, pos, is_corr, pname = match_arm1_author(rec, cfg["last"], cfg["fore_re"], cfg["aff_allow"], cfg["aff_deny"])
            if not ok:
                hom_rej += 1
                continue
            kept.append((rec, pos, is_corr, pname))

        # Prioritize Nature/Springer/BMC + PMC OA papers for asset harvesting
        oa_candidates = []
        pw_candidates = []
        for rec, pos, is_corr, pname in kept:
            is_esm_host = rec["doi"].startswith(("10.1038/", "10.1186/", "10.1007/"))
            if is_esm_host or rec["pmcid"]:
                oa_candidates.append((rec, pos, is_corr, pname))
            else:
                pw_candidates.append((rec, pos, is_corr, pname))

        # Sort OA candidates: Nature/Springer first, then newest
        oa_candidates.sort(key=lambda t: (0 if t[0]["doi"].startswith("10.1038/") else 1, -(t[0]["pub_year"] or 0)))

        # Parallel asset download (6 workers)
        xl_cnt = 0
        wb_cnt = 0
        xml_cnt = 0
        live_ret = 0
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = {}
            for i_c, (rec, pos, is_corr, pname) in enumerate(oa_candidates):
                futs[ex.submit(harvest_paper_assets, rec, lid, i_c < cfg["max_xml"])] = (rec, pos, is_corr, pname)
            for fut in as_completed(futs):
                rec, pos, is_corr, pname = futs[fut]
                res = fut.result()
                if res["retracted_live"]:
                    live_ret += 1
                    continue
                seen_pmids.add(rec["pmid"])
                if rec["doi"]:
                    seen_dois.add(rec["doi"])
                if res["xlsx_files"] or res["xml_path"]:
                    xl_cnt += (1 if res["xlsx_files"] else 0)
                    wb_cnt += len(res["xlsx_files"])
                    xml_cnt += (1 if res["xml_path"] else 0)
                    last_au = rec["authors"][-1] if rec["authors"] else {}
                    manifest.append({
                        "arm": "Arm1_C107_Escalations",
                        "lab_id": lid,
                        "sub_label": cfg["sub_label"],
                        "pi_matched": pname,
                        "pi_pos": pos,
                        "pi_is_corr": is_corr,
                        "last_author_key": norm_author_key(last_au),
                        "pmid": rec["pmid"],
                        "pmcid": rec["pmcid"],
                        "doi": rec["doi"],
                        "pub_year": rec["pub_year"],
                        "journal": rec["journal"],
                        "title": rec["title"],
                        "has_erratum": rec["has_erratum"],
                        "xml_path": res["xml_path"],
                        "xlsx_files": res["xlsx_files"],
                        "channels": res["channels"],
                    })
                else:
                    pw_candidates.append((rec, pos, is_corr, pname))

        for rec, pos, is_corr, pname in pw_candidates:
            prio = "P0" if rec["doi"].startswith(("10.1038/", "10.1016/j.cell", "10.1126/science", "10.1073/pnas")) else ("P1" if (rec["pub_year"] or 0) >= 2022 else "P2")
            paywalled.append({
                "cluster_id": "C131",
                "lab_id": lid,
                "sub_label": cfg["sub_label"],
                "priority": prio,
                "pmid": rec["pmid"],
                "doi": rec["doi"],
                "pub_year": rec["pub_year"] or "",
                "journal": rec["journal"],
                "title": rec["title"][:180],
            })

        arm_logs[lid] = {
            "raw_pubmed": len(pmids), "homonyms_rejected": hom_rej, "prior_overlap_excluded": ov_rej,
            "retracted_or_errata_excluded": ret_rej + live_ret, "reviews_excluded": rev_rej,
            "kept_nonoverlap_unretracted": len(kept) - live_ret,
            "open_excel_papers": xl_cnt, "open_excel_wbs": wb_cnt, "oa_xmls": xml_cnt,
            "paywalled": len(pw_candidates),
        }
        print(f"  [{lid}] raw={len(pmids)} hom_rej={hom_rej} ov={ov_rej} ret={ret_rej+live_ret} -> Excel={xl_cnt} ({wb_cnt} WBs), XML={xml_cnt}, PW={len(pw_candidates)}", flush=True)

    # =========================================================================
    # ARM 2: TIANJIN UNIVERSITY (TJU) RING-3 BASELINE (n = 20 DISTINCT LAST PIs)
    # =========================================================================
    print("\n=== PHASE 1B: ARM 2 TIANJIN UNIVERSITY (TJU) RING-3 (TARGET n=20) ===", flush=True)
    tju_q = (
        '("Tianjin University"[AD] NOT "Tianjin Medical University"[AD] NOT "Tianjin Normal University"[AD] '
        'NOT "Tianjin University of Technology"[AD] NOT "Tianjin University of Traditional"[AD]) AND '
        '("Nat Commun"[TA] OR "Nature"[TA] OR "Nat Med"[TA] OR "Nat Cell Biol"[TA] OR "Nat Metab"[TA] '
        'OR "Nat Immunol"[TA] OR "Nat Chem Biol"[TA] OR "Nat Biomed Eng"[TA] OR "Nat Cancer"[TA] '
        'OR "Nat Plants"[TA] OR "Nat Struct Mol Biol"[TA] OR "Nat Microbiol"[TA] OR "Nat Aging"[TA] '
        'OR "Nat Neurosci"[TA] OR "Nat Genet"[TA] OR "Commun Biol"[TA] OR "Signal Transduct Target Ther"[TA] '
        'OR "Cell Discov"[TA]) AND 2021:2026[DP]'
    )
    tju_pmids = esearch_pmids(tju_q, retmax=400)
    tju_recs = efetch_pubmed_batch(tju_pmids)
    tju_cands = []
    tju_used_pis = set()
    tju_nonbio_skip = 0
    tju_aff_skip = 0
    tju_ov_skip = 0
    for rec in tju_recs:
        raw_meta[rec["pmid"]] = rec
        if rec["is_retracted"] or rec["is_erratum_record"] or rec["is_review"]:
            continue
        if rec["pmid"] in seen_pmids or (rec["doi"] and rec["doi"] in seen_dois):
            tju_ov_skip += 1
            continue
        if not rec["authors"]:
            continue
        last_au = rec["authors"][-1]
        lkey = norm_author_key(last_au)
        # Exclude Xiao-Dong Zhang (C63/C105)
        if lkey in ("zhang_xiaodong", "zhang_xd"):
            tju_ov_skip += 1
            continue
        laff = " | ".join(last_au.get("affs", []))
        if not re.search(r"Tianjin University", laff, re.I):
            tju_aff_skip += 1
            continue
        if re.search(r"Tianjin Medical University|Tianjin Normal University|Tianjin University of Technology|Tianjin University of Traditional", laff, re.I):
            if not re.search(r"Tianjin University(?![\s]+(?:of Technology|of Traditional|of Commerce|of Finance))", laff, re.I):
                tju_aff_skip += 1
                continue
        if not is_biomedical_tju(rec):
            tju_nonbio_skip += 1
            continue
        if lkey in tju_used_pis:
            continue
        # Classify TJU school/college sub-label
        if re.search(r"Life Sciences|Bioscience", laff, re.I):
            sub_lbl = "TJU School of Life Sciences"
        elif re.search(r"Pharmaceu|Drug|Medicine|Medical|Health", laff, re.I):
            sub_lbl = "TJU School of Pharmaceutical Science & Medicine"
        elif re.search(r"Chemical Engineering|Synthetic Biology|Biotech|Chemistry", laff, re.I):
            sub_lbl = "TJU Chemical Eng / Synthetic Biology"
        else:
            sub_lbl = "TJU Biomedical Eng / Interdisciplinary"
        tju_cands.append((rec, last_au, lkey, sub_lbl))

    tju_kept = 0
    tju_wbs = 0
    tju_xmls = 0
    for rec, last_au, lkey, sub_lbl in tju_cands:
        if tju_kept >= 20:
            break
        if lkey in tju_used_pis:
            continue
        res = harvest_paper_assets(rec, "arm2_tju_ring3", fetch_xml=True)
        if res["retracted_live"] or not res["xlsx_files"]:
            continue
        tju_used_pis.add(lkey)
        seen_pmids.add(rec["pmid"])
        if rec["doi"]:
            seen_dois.add(rec["doi"])
        tju_kept += 1
        tju_wbs += len(res["xlsx_files"])
        tju_xmls += (1 if res["xml_path"] else 0)
        manifest.append({
            "arm": "Arm2_TJU_Ring3",
            "lab_id": "arm2_tju_ring3",
            "sub_label": sub_lbl,
            "pi_matched": last_au["name"],
            "pi_pos": f"{len(rec['authors'])}/{len(rec['authors'])}",
            "pi_is_corr": True,
            "last_author_key": lkey,
            "pmid": rec["pmid"],
            "pmcid": rec["pmcid"],
            "doi": rec["doi"],
            "pub_year": rec["pub_year"],
            "journal": rec["journal"],
            "title": rec["title"],
            "has_erratum": rec["has_erratum"],
            "xml_path": res["xml_path"],
            "xlsx_files": res["xlsx_files"],
            "channels": res["channels"],
        })
    arm_logs["arm2_tju_ring3"] = {
        "raw_pubmed": len(tju_pmids), "ov_skip": tju_ov_skip, "aff_skip": tju_aff_skip,
        "nonbio_skip": tju_nonbio_skip, "distinct_pis_excel": tju_kept, "wbs": tju_wbs, "xmls": tju_xmls,
    }
    print(f"  [arm2_tju_ring3] raw={len(tju_pmids)} -> EXACT {tju_kept}/20 distinct PIs, {tju_wbs} WBs, {tju_xmls} XMLs", flush=True)

    # =========================================================================
    # ARM 3: DALIAN MEDICAL UNIVERSITY (DMU) RING-3 BASELINE (n = 20 DISTINCT LAST PIs)
    # =========================================================================
    print("\n=== PHASE 1C: ARM 3 DALIAN MEDICAL UNIVERSITY (DMU) RING-3 (TARGET n=20) ===", flush=True)
    dmu_q1 = (
        '"Dalian Medical University"[AD] AND '
        '("Nat Commun"[TA] OR "Nature"[TA] OR "Nat Med"[TA] OR "Nat Cell Biol"[TA] OR "Nat Metab"[TA] '
        'OR "Nat Immunol"[TA] OR "Nat Chem Biol"[TA] OR "Nat Biomed Eng"[TA] OR "Nat Cancer"[TA] '
        'OR "Nat Aging"[TA] OR "Nat Neurosci"[TA] OR "Nat Genet"[TA] OR "Nat Microbiol"[TA] '
        'OR "Nat Struct Mol Biol"[TA] OR "Commun Biol"[TA] OR "Signal Transduct Target Ther"[TA] '
        'OR "Cell Discov"[TA] OR "Cell Death Dis"[TA] OR "NPJ"[TA] OR "Sci Rep"[TA] '
        'OR "J Exp Clin Cancer Res"[TA] OR "Mol Cancer"[TA] OR "J Transl Med"[TA] OR "BMC Med"[TA] '
        'OR "Cell Biosci"[TA] OR "Elife"[TA] OR "PLoS Biol"[TA]) AND 2019:2026[DP]'
    )
    dmu_pmids = esearch_pmids(dmu_q1, retmax=450)
    dmu_recs = efetch_pubmed_batch(dmu_pmids)

    # Sort DMU candidates: Nature Portfolio / Commun Biol / STTT first (priority 0), then Springer/BMC (priority 1), then Sci Rep / others (priority 2)
    def dmu_prio(r):
        ta = (r.get("ta") or "").lower()
        if any(x in ta for x in ["nature", "nat ", "commun biol", "signal transduct", "cell discov", "npj"]):
            return (0, -(r.get("pub_year") or 0))
        if any(x in ta for x in ["cell death dis", "mol cancer", "j exp clin", "j transl", "bmc", "elife", "plos biol"]):
            return (1, -(r.get("pub_year") or 0))
        return (2, -(r.get("pub_year") or 0))

    dmu_recs.sort(key=dmu_prio)
    dmu_cands = []
    dmu_used_pis = set()
    dmu_aff_skip = 0
    dmu_ov_skip = 0
    for rec in dmu_recs:
        raw_meta[rec["pmid"]] = rec
        if rec["is_retracted"] or rec["is_erratum_record"] or rec["is_review"]:
            continue
        if rec["pmid"] in seen_pmids or (rec["doi"] and rec["doi"] in seen_dois):
            dmu_ov_skip += 1
            continue
        if not rec["authors"]:
            continue
        last_au = rec["authors"][-1]
        lkey = norm_author_key(last_au)
        # Exclude Deyu Fang (C41 / Wave-3)
        if lkey == "fang_deyu":
            dmu_ov_skip += 1
            continue
        laff = " | ".join(last_au.get("affs", []))
        if not re.search(r"Dalian Medical University", laff, re.I):
            dmu_aff_skip += 1
            continue
        if re.search(r"First Affiliated Hospital", laff, re.I):
            sub_lbl = "DMU First Affiliated Hospital"
        elif re.search(r"Second Affiliated Hospital", laff, re.I):
            sub_lbl = "DMU Second Affiliated Hospital"
        else:
            sub_lbl = "DMU Campus / Basic Med / Cancer Stem Cell Inst"
        dmu_cands.append((rec, last_au, lkey, sub_lbl))

    dmu_kept = 0
    dmu_wbs = 0
    dmu_xmls = 0
    for rec, last_au, lkey, sub_lbl in dmu_cands:
        if dmu_kept >= 20:
            break
        if lkey in dmu_used_pis:
            continue
        res = harvest_paper_assets(rec, "arm3_dmu_ring3", fetch_xml=True)
        if res["retracted_live"] or not res["xlsx_files"]:
            continue
        dmu_used_pis.add(lkey)
        seen_pmids.add(rec["pmid"])
        if rec["doi"]:
            seen_dois.add(rec["doi"])
        dmu_kept += 1
        dmu_wbs += len(res["xlsx_files"])
        dmu_xmls += (1 if res["xml_path"] else 0)
        manifest.append({
            "arm": "Arm3_DMU_Ring3",
            "lab_id": "arm3_dmu_ring3",
            "sub_label": sub_lbl,
            "pi_matched": last_au["name"],
            "pi_pos": f"{len(rec['authors'])}/{len(rec['authors'])}",
            "pi_is_corr": True,
            "last_author_key": lkey,
            "pmid": rec["pmid"],
            "pmcid": rec["pmcid"],
            "doi": rec["doi"],
            "pub_year": rec["pub_year"],
            "journal": rec["journal"],
            "title": rec["title"],
            "has_erratum": rec["has_erratum"],
            "xml_path": res["xml_path"],
            "xlsx_files": res["xlsx_files"],
            "channels": res["channels"],
        })
    arm_logs["arm3_dmu_ring3"] = {
        "raw_pubmed": len(dmu_pmids), "ov_skip": dmu_ov_skip, "aff_skip": dmu_aff_skip,
        "distinct_pis_excel": dmu_kept, "wbs": dmu_wbs, "xmls": dmu_xmls,
    }
    print(f"  [arm3_dmu_ring3] raw={len(dmu_pmids)} -> EXACT {dmu_kept}/20 distinct PIs, {dmu_wbs} WBs, {dmu_xmls} XMLs", flush=True)

    # Assert strict 0% overlap with EX_PMIDS & EX_DOIS!
    m_pmids = {r["pmid"] for r in manifest}
    m_dois = {r["doi"].lower() for r in manifest if r["doi"]}
    ov_p = len(m_pmids & EX_PMIDS)
    ov_d = len(m_dois & EX_DOIS)
    assert ov_p == 0 and ov_d == 0, f"OVERLAP VIOLATION: pmid={ov_p}, doi={ov_d}"

    # Save raw meta, manifest, and need_institutional_pdf.csv
    json.dump(raw_meta, open(f"{BASE}/pubmed_raw_meta.json", "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_sec": round(time.time() - t0, 1),
        "overlap_assertion": {"pmid_overlap": ov_p, "doi_overlap": ov_d},
        "arm_logs": arm_logs,
        "manifest": manifest,
    }, open(f"{BASE}/harvest_manifest.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    with open(f"{BASE}/need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["cluster_id", "lab_id", "sub_label", "priority", "pmid", "doi", "pub_year", "journal", "title"])
        w.writeheader()
        for r in paywalled:
            w.writerow(r)

    tot_ex = sum(1 for r in manifest if r["xlsx_files"])
    tot_wb = sum(len(r["xlsx_files"]) for r in manifest)
    tot_xml = sum(1 for r in manifest if r["xml_path"])
    print(f"\nHARVEST COMPLETE in {time.time()-t0:.1f}s | overlap=(0,0) | manifest={len(manifest)} | open_excel={tot_ex} ({tot_wb} WBs) | xml={tot_xml} | paywalled={len(paywalled)}", flush=True)


if __name__ == "__main__":
    main()
