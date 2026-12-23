#!/usr/bin/env python3
"""
Cluster C107 Phase 1 Harvester (Runs exclusively on R2).
- Arm 1A (PKU HSC Basic Med 4 L1 Labs, full career 2014-2026):
    1. Ying Wang (yw@bjmu.edu.cn, Dept. of Immunology, PKU HSC; strictly excl. Microbiology Ying Wang!)
    2. Weijuan Yao (Dept. of Physiology & Pathophysiology, PKU HSC)
    3. Kai Wang (kai.wang88@pku.edu.cn, Dept. of Physiology & Pathophysiology, PKU HSC)
    4. Lemin Zheng (zhengl@bjmu.edu.cn, Inst. of Cardiovascular Sciences, PKU HSC / Tiantan)
- Arm 1B (CCMU 3-Hospital 5 L1 Labs, full career 2015-2026; strictly excl. C78 & C106 Yaou Liu / Yulin Li / Jie Du!):
    5. Zhenzhen Chen (Beijing Anzhen Hospital, CCMU)
    6. Junwei Hao (Xuanwu Hospital, CCMU / Tianjin Med Univ)
    7. Ming Li (Xuanwu Hospital, CCMU, Neuroscience / Geriatrics)
    8. Yonggen Jia (Beijing Friendship Hospital, CCMU, Tropical Medicine)
    9. Yongde Xu (Beijing Friendship Hospital, CCMU, Urology)
- Arm 2A: CAMS / PUMC Basic Medical & Pharmaceutical Institutes Ring-3 Baseline (n=20 distinct senior PIs, 1 paper/PI; strictly excl. PUMCH/Cancer/Fuwai/Hematology!)
- Arm 2B: Army Medical University (AMU) Non-Southwest Units Ring-3 Baseline (n=18 distinct senior PIs, 1 paper/PI: Xinqiao + Daping + AMU Basic Med; strictly excl. Southwest Hospital!)

Mandatory .zip & .rar recursive unpacking (depth <= 2), strict RW SQLite + live C1-C106 zero-overlap shield.
"""

import csv
import io
import json
import os
import re
import sqlite3
import subprocess
import time
import urllib.parse
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C107_pku_basic_ccmu_cams_amu")
RW_DB = "/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite"
HDR = {"User-Agent": "Mozilla/5.0 (AcademicIntegrityAudit/1.0; mailto:audit@example.org)"}

XLSX_DIR = BASE / "xlsx"
XML_DIR = BASE / "xml"
XLSX_DIR.mkdir(parents=True, exist_ok=True)
XML_DIR.mkdir(parents=True, exist_ok=True)


def http_get(url: str, timeout: int = 12, retries: int = 1, max_bytes: int = 80 * 1024 * 1024):
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=HDR)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                cl = resp.headers.get("Content-Length")
                if cl and int(cl) > max_bytes:
                    return None
                chunks, tot = [], 0
                while True:
                    chunk = resp.read(262144)
                    if not chunk:
                        break
                    tot += len(chunk)
                    if tot > max_bytes:
                        return None
                    chunks.append(chunk)
                return b"".join(chunks)
        except Exception as e:
            if "429" in str(e) and i < retries:
                time.sleep(1.2 * (i + 1))
            elif i < retries:
                time.sleep(0.5 * (i + 1))
    return None


def esearch_ids(query: str, retmax: int = 250) -> list:
    time.sleep(0.38)
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        f"?db=pubmed&retmode=json&retmax={retmax}&term=" + urllib.parse.quote(query)
    )
    b = http_get(url, timeout=25, retries=3)
    if not b:
        return []
    try:
        return json.loads(b.decode("utf-8"))["esearchresult"]["idlist"]
    except Exception:
        return []


def efetch_batch(pmids: list) -> dict:
    out = {}
    for i in range(0, len(pmids), 100):
        chunk = pmids[i : i + 100]
        time.sleep(0.4)
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=" + ",".join(chunk)
        b = http_get(url, timeout=45, retries=3)
        if not b:
            continue
        try:
            root = ET.fromstring(b)
        except Exception:
            continue
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            if not pmid:
                continue
            ptypes = [pt.text.lower() for pt in art.findall(".//PublicationType") if pt.text]
            doi, pmcid = "", ""
            for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi" and aid.text:
                    doi = aid.text.strip().lower()
                elif t == "pmc" and aid.text:
                    pmcid = aid.text.strip()
            if not doi:
                for el in art.findall("./MedlineCitation/Article/ELocationID"):
                    if el.attrib.get("EIdType", "") == "doi" and el.text:
                        doi = el.text.strip().lower()
                        break
            yr_s = (
                art.findtext(".//Journal/JournalIssue/PubDate/Year")
                or art.findtext(".//ArticleDate/Year")
                or (art.findtext(".//Journal/JournalIssue/PubDate/MedlineDate") or "")[:4]
            )
            try:
                yr = int(re.sub(r"\D", "", yr_s)[:4])
            except Exception:
                yr = 0
            journal = (art.findtext(".//Journal/Title") or "").strip()
            title_el = art.find(".//ArticleTitle")
            title = "".join(title_el.itertext()).strip() if title_el is not None else ""
            has_err = any(
                c.attrib.get("RefType", "").lower() in ("erratumin", "correctedandrepublishedin")
                for c in art.findall(".//CommentsCorrections")
            )
            has_ret_pt = any(x in ptypes for x in ["retracted publication", "retraction of publication"])
            is_non_orig = any(
                x in ptypes
                for x in [
                    "review", "editorial", "comment", "letter", "published erratum",
                    "news", "biography", "autobiography", "retraction of publication",
                    "retracted publication", "correction", "expression of concern",
                ]
            )
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = [af.text.strip() for af in au.findall(".//Affiliation") if af.text]
                if ln:
                    authors.append({"last": ln, "fore": fn, "affs": affs})
            out[pmid] = {
                "pmid": pmid, "pmcid": pmcid, "doi": doi, "pub_year": yr,
                "journal": journal, "title": title, "ptypes": ptypes,
                "has_erratum": has_err, "has_ret_pt": has_ret_pt,
                "is_non_orig": is_non_orig, "authors": authors,
            }
    return out


def unpack_archives(pdir: Path, depth: int = 0):
    if depth > 2:
        return
    for fp in list(pdir.iterdir()):
        if not fp.is_file():
            continue
        ext = fp.suffix.lower()
        if ext == ".zip":
            try:
                with zipfile.ZipFile(fp) as zf:
                    for m in zf.namelist():
                        if m.endswith("/") or "__MACOSX" in m:
                            continue
                        if m.lower().endswith((".xlsx", ".xls", ".zip", ".rar")):
                            out = pdir / (fp.stem + "__" + Path(m).name)
                            if not out.exists():
                                out.write_bytes(zf.read(m))
                fp.unlink(missing_ok=True)
                unpack_archives(pdir, depth + 1)
            except Exception:
                pass
        elif ext == ".rar":
            try:
                tmp = pdir / (fp.stem + "_rar")
                tmp.mkdir(exist_ok=True)
                subprocess.run(
                    ["7z", "x", "-y", f"-o{tmp}", str(fp)],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=25,
                )
                for sub in tmp.rglob("*"):
                    if sub.is_file() and sub.suffix.lower() in (".xlsx", ".xls"):
                        out = pdir / (fp.stem + "__" + sub.name)
                        if not out.exists():
                            out.write_bytes(sub.read_bytes())
                subprocess.run(["rm", "-rf", str(tmp)], timeout=10)
                fp.unlink(missing_ok=True)
            except Exception:
                pass


def is_valid_spreadsheet_bytes(b: bytes) -> tuple:
    if not b or len(b) < 512:
        return False, ""
    if b[:4] == b"\xd0\xcf\x11\xe0":
        return True, ".xls"
    if b[:4] == b"PK\x03\x04":
        try:
            with zipfile.ZipFile(io.BytesIO(b)) as zf:
                names = zf.namelist()
                if any(n.startswith("xl/") for n in names):
                    return True, ".xlsx"
                if any(n.lower().endswith((".xlsx", ".xls", ".zip", ".rar")) for n in names):
                    return True, ".zip"
        except Exception:
            return False, ""
    if b[:4] == b"Rar!":
        return True, ".rar"
    return False, ""


def download_paper_assets(rec: dict) -> dict:
    lab_id = rec["lab_id"]
    pmid = rec["pmid"]
    pmcid = rec["pmcid"]
    doi = rec["doi"]
    pdir = XLSX_DIR / lab_id / f"PMID_{pmid}"
    xdir = XML_DIR / lab_id
    xdir.mkdir(parents=True, exist_ok=True)

    channels = []
    got_files = []

    # Reuse already-downloaded workbooks from disk if present!
    if pdir.exists():
        existing_xls = [fp for fp in sorted(pdir.glob("*.xls*")) if fp.is_file() and fp.stat().st_size > 512]
        if existing_xls:
            got_files = existing_xls
            channels.append("cached_local")

    # 1) Springer / Nature / BMC / EMBO-Springer ESM links (DIRECT nature.com skips doi.org hop!)
    if not got_files and doi.startswith(("10.1038/", "10.1186/", "10.1007/", "10.15252/")):
        art_url = f"https://www.nature.com/articles/{doi.split('10.1038/', 1)[1]}" if doi.startswith("10.1038/") else f"https://doi.org/{doi}"
        hb = http_get(art_url, timeout=20, retries=1)
        if hb:
            txt = hb.decode("utf-8", errors="ignore")
            links = sorted(set(re.findall(
                r'https?://(?:static-content\.springer\.com/esm|media\.springernature\.com|www\.embopress\.org)[^\s"\'<>]+?\.(?:xlsx|xls|zip|rar)',
                txt, re.I,
            )))
            for lk in links[:18]:
                b = http_get(lk, timeout=22, retries=1, max_bytes=60 * 1024 * 1024)
                ok, ext = is_valid_spreadsheet_bytes(b)
                if ok:
                    pdir.mkdir(parents=True, exist_ok=True)
                    nm = Path(urllib.parse.urlparse(lk).path).name
                    if not nm.lower().endswith((".xlsx", ".xls", ".zip", ".rar")):
                        nm += ext
                    fn = pdir / nm
                    if not fn.exists():
                        fn.write_bytes(b)
                    got_files.append(fn)
            if got_files:
                channels.append("springer_nature_esm")

    # 2) Direct eLife / PLOS
    if not got_files and doi.startswith("10.7554/elife."):
        elife_id = doi.split("elife.")[-1].split(".")[0]
        hb = http_get(f"https://elifesciences.org/articles/{elife_id}", timeout=18, retries=1)
        if hb:
            txt = hb.decode("utf-8", errors="ignore")
            links = sorted(set(re.findall(r'https://cdn\.elifesciences\.org/articles/[^\s"\'<>]+?\.(?:xlsx|xls|zip)', txt, re.I)))
            for lk in links[:20]:
                b = http_get(lk, timeout=20, retries=1, max_bytes=60 * 1024 * 1024)
                ok, ext = is_valid_spreadsheet_bytes(b)
                if ok:
                    pdir.mkdir(parents=True, exist_ok=True)
                    fn = pdir / Path(urllib.parse.urlparse(lk).path).name
                    if not fn.exists():
                        fn.write_bytes(b)
                    got_files.append(fn)
            if got_files:
                channels.append("elife_cdn")

    # 3) Direct NCBI PMC supplementary links (1-2s, far faster than throttled ebi.ac.uk!)
    if not got_files and pmcid:
        ph = http_get(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/", timeout=12, retries=0, max_bytes=10 * 1024 * 1024)
        if ph:
            ptxt = ph.decode("utf-8", errors="ignore")
            plinks = sorted(set(re.findall(r'https?://[^\s"\'<>]+?/bin/[^\s"\'<>]+?\.(?:xlsx|xls|zip|rar)', ptxt, re.I)))
            # Also relative /articles/instance/.../bin/... links
            for rel in sorted(set(re.findall(r'/articles/instance/\d+/bin/[^\s"\'<>]+?\.(?:xlsx|xls|zip|rar)', ptxt, re.I))):
                plinks.append("https://pmc.ncbi.nlm.nih.gov" + rel)
            for lk in plinks[:15]:
                b = http_get(lk, timeout=16, retries=0, max_bytes=50 * 1024 * 1024)
                ok, ext = is_valid_spreadsheet_bytes(b)
                if ok:
                    pdir.mkdir(parents=True, exist_ok=True)
                    fn = pdir / Path(urllib.parse.urlparse(lk).path).name
                    if not fn.exists():
                        fn.write_bytes(b)
                    got_files.append(fn)
            if got_files:
                channels.append("ncbi_pmc_bin")

    # 4) Download OA XML via NCBI PMC EFetch (1.2s fast & reliable!)
    xml_path = ""
    if pmcid:
        xp = xdir / f"PMID_{pmid}_{pmcid}.xml"
        if xp.exists() and xp.stat().st_size > 1000:
            xml_path = str(xp)
        else:
            xb = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}", timeout=15, retries=1, max_bytes=20 * 1024 * 1024)
            if xb and b"<article" in xb[:2500]:
                xp.write_bytes(xb)
                xml_path = str(xp)
                channels.append("ncbi_pmc_xml")

    # Mandatory recursive .zip / .rar unpacking
    xlsx_entries = []
    if pdir.exists():
        unpack_archives(pdir, depth=0)
        for fp in sorted(pdir.glob("*.xls*")):
            if fp.is_file() and fp.stat().st_size > 512:
                xlsx_entries.append({
                    "path": str(fp),
                    "filename": fp.name,
                    "size_bytes": fp.stat().st_size,
                    "channel": channels[0] if channels else "archive",
                })

    rec["xml_path"] = xml_path
    rec["xlsx_files"] = xlsx_entries
    rec["channels"] = sorted(set(channels))
    return rec


def check_pi_match(meta: dict, cfg: dict):
    """Strict ForeName + Affiliation + Exclusion disambiguation for Arm 1 labs."""
    aus = meta.get("authors", [])
    if not aus:
        return None
    # Global co-author exclusions (e.g. C106 Yaou Liu / Yulin Li / Jie Du in CCMU Arm 1B)
    all_au_str = " | ".join(f"{a['last']}, {a['fore']}".lower() for a in aus)
    for bad in cfg.get("exclude_coauthors", []):
        if bad in all_au_str:
            return None

    for idx, a in enumerate(aus):
        ln = a["last"].lower().strip()
        fn = a["fore"].lower().strip()
        if ln != cfg["last"]:
            continue
        if not any(fn == f or fn.startswith(f + " ") or fn.replace("-", " ") == f for f in cfg["fores"]):
            continue
        aff = " ".join(a.get("affs", [])).lower()
        # Fallback: check paper-wide affiliations if author-level aff missing
        paper_aff = " ".join(" ".join(x.get("affs", [])) for x in aus).lower()
        target_aff = aff if aff.strip() else paper_aff
        if any(bad_aff in target_aff for bad_aff in cfg.get("exclude_affs", [])):
            continue
        if not any(req in target_aff for req in cfg["req_affs"]):
            continue
        # Determine if senior/corresponding
        has_email = "@" in aff
        is_last = idx == len(aus) - 1
        is_near_last = idx >= max(0, len(aus) - 3) and (has_email or is_last)
        return {
            "pi_matched": f"{a['fore']} {a['last']}",
            "pi_pos": f"{idx+1}/{len(aus)}",
            "pi_is_corr": bool(is_last or has_email or is_near_last),
            "last_author_key": f"{aus[-1]['last'].lower()}_{aus[-1]['fore'].lower().split()[0] if aus[-1]['fore'] else ''}",
        }
    return None


def main():
    t0 = time.time()
    print("=== C107 PHASE 1: LOADING LIVE C1-C106 SHIELD & RW SQLITE ===", flush=True)
    excl = json.load(open(BASE / "c107_exclusions.json"))
    excl_p = set(excl["pmids"]) | {"38693121", "38514666"}  # Explicit C90 Pingping Li exclusion!
    excl_d = set(excl["dois"]) | {"10.1038/s41467-026-79269-z", "10.1038/s41467-021-23787-5"}  # C87/C106 explicit exclusion!

    con = sqlite3.connect(RW_DB)
    rw_dois = {r[0].strip().lower() for r in con.execute("SELECT original_doi_norm FROM retractions WHERE original_doi_norm IS NOT NULL AND original_doi_norm != ''")}
    rw_pmids = {str(r[0]).strip() for r in con.execute("SELECT original_pmid FROM retractions WHERE original_pmid IS NOT NULL AND original_pmid != ''")}
    con.close()
    print(f"Shield: {len(excl_p)} PMIDs, {len(excl_d)} DOIs | RW: {len(rw_dois)} DOIs, {len(rw_pmids)} PMIDs", flush=True)

    # ---------------- ARM 1: 9 C78 L1 Labs Full-Career Escalations ----------------
    ARM1_LABS = [
        # Arm 1A: PKU HSC Basic Med 4 L1 Labs (2014-2026)
        {
            "lab_id": "pku_ying_wang_immunol", "sub_label": "Ying Wang (王应, PKU HSC Dept. of Immunology)",
            "last": "wang", "fores": ["ying"],
            "req_affs": ["immunology", "yw@bjmu.edu.cn"],
            "exclude_affs": ["microbiology", "infectious disease", "college of chemistry"],
            "query": '("Wang, Ying"[Author]) AND ("Peking University"[Affiliation] OR "bjmu.edu.cn"[Affiliation]) AND ("Immunology"[Affiliation] OR "yw@bjmu.edu.cn"[Affiliation]) AND ("2014/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        {
            "lab_id": "pku_weijuan_yao_physiol", "sub_label": "Weijuan Yao (姚伟娟, PKU HSC Dept. of Physiology)",
            "last": "yao", "fores": ["weijuan", "wei-juan"],
            "req_affs": ["peking university", "bjmu"],
            "query": '("Yao, Weijuan"[Author] OR "Yao, Wei-Juan"[Author]) AND ("Peking University"[Affiliation] OR "bjmu"[Affiliation]) AND ("2014/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        {
            "lab_id": "pku_kai_wang_physiol", "sub_label": "Kai Wang (王凯, PKU HSC Dept. of Physiology)",
            "last": "wang", "fores": ["kai"],
            "req_affs": ["physiology and pathophysiology", "kai.wang88@pku.edu.cn", "vascular homeostasis"],
            "query": '("Wang, Kai"[Author]) AND ("Peking University"[Affiliation] AND ("Physiology"[Affiliation] OR "Vascular"[Affiliation] OR "kai.wang88@pku.edu.cn"[Affiliation])) AND ("2014/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        {
            "lab_id": "pku_lemin_zheng_cardiovasc", "sub_label": "Lemin Zheng (郑乐民, PKU HSC Inst. of Cardiovascular Sciences)",
            "last": "zheng", "fores": ["lemin", "le-min"],
            "req_affs": ["peking university", "bjmu", "tiantan", "cardiovascular", "zhengl@bjmu.edu.cn"],
            "query": '("Zheng, Lemin"[Author] OR "Zheng, Le-Min"[Author]) AND ("Peking University"[Affiliation] OR "Capital Medical"[Affiliation] OR "bjmu"[Affiliation]) AND ("2014/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        # Arm 1B: CCMU 3-Hospital 5 L1 Labs (2015-2026, strictly excl. C106 Yaou Liu & Yulin Li / Jie Du!)
        {
            "lab_id": "ccmu_anzhen_zhenzhen_chen", "sub_label": "Zhenzhen Chen (陈真真, Beijing Anzhen Hospital, CCMU)",
            "last": "chen", "fores": ["zhenzhen", "zhen-zhen"],
            "req_affs": ["anzhen", "capital medical", "chenzhenzhen@bjmu.edu.cn", "heart lung and blood vessel"],
            "exclude_coauthors": ["li, yulin", "du, jie", "liu, yaou", "liu, ya-ou"],
            "query": '("Chen, Zhenzhen"[Author] OR "Chen, Zhen-Zhen"[Author]) AND ("Anzhen"[Affiliation] OR "Capital Medical"[Affiliation] OR "chenzhenzhen@bjmu"[Affiliation]) AND ("2015/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        {
            "lab_id": "ccmu_xuanwu_junwei_hao", "sub_label": "Junwei Hao (郝峻巍, Xuanwu Hospital, CCMU)",
            "last": "hao", "fores": ["junwei", "jun-wei"],
            "req_affs": ["xuanwu", "capital medical", "tianjin medical", "haojunwei"],
            "exclude_coauthors": ["liu, yaou", "liu, ya-ou", "li, yulin", "du, jie"],
            "query": '("Hao, Junwei"[Author] OR "Hao, Jun-Wei"[Author]) AND ("Xuanwu"[Affiliation] OR "Capital Medical"[Affiliation] OR "Tianjin Medical"[Affiliation]) AND ("2015/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        {
            "lab_id": "ccmu_xuanwu_ming_li", "sub_label": "Ming Li (李明, Xuanwu Hospital, CCMU)",
            "last": "li", "fores": ["ming"],
            "req_affs": ["xuanwu", "liming@xwhosp.org", "china-america institute of neuroscience", "geriatrics"],
            "exclude_coauthors": ["liu, yaou", "liu, ya-ou", "li, yulin", "du, jie"],
            "query": '("Li, Ming"[Author]) AND ("Xuanwu Hospital"[Affiliation] OR "liming@xwhosp.org"[Affiliation]) AND ("2015/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        {
            "lab_id": "ccmu_friendship_yonggen_jia", "sub_label": "Yonggen Jia (贾永根, Beijing Friendship Hospital, CCMU)",
            "last": "jia", "fores": ["yonggen", "yong-gen"],
            "req_affs": ["friendship", "capital medical", "tropical medicine", "jarregon"],
            "exclude_coauthors": ["liu, yaou", "liu, ya-ou", "li, yulin", "du, jie"],
            "query": '("Jia, Yonggen"[Author] OR "Jia, Yong-Gen"[Author]) AND ("2015/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
        {
            "lab_id": "ccmu_friendship_yongde_xu", "sub_label": "Yongde Xu (许永德, Beijing Friendship Hospital, CCMU)",
            "last": "xu", "fores": ["yongde", "yong-de"],
            "req_affs": ["friendship", "capital medical", "urology", "xyongd"],
            "exclude_coauthors": ["liu, yaou", "liu, ya-ou", "li, yulin", "du, jie"],
            "query": '("Xu, Yongde"[Author] OR "Xu, Yong-De"[Author]) AND ("2015/01/01"[PDAT]:"2026/12/31"[PDAT])',
        },
    ]

    # ---------------- ARM 2: Dual Institutional Ring-3 Baselines ----------------
    ELITE_J = (
        '("Nature"[Journal] OR "Nat Commun"[Journal] OR "Nat Med"[Journal] OR "Nat Metab"[Journal] '
        'OR "Nat Cardiovasc Res"[Journal] OR "Nat Aging"[Journal] OR "Nat Genet"[Journal] OR "Nat Immunol"[Journal] '
        'OR "Nat Cell Biol"[Journal] OR "Nat Neurosci"[Journal] OR "Nat Biomed Eng"[Journal] OR "Nat Microbiol"[Journal] '
        'OR "Nat Struct Mol Biol"[Journal] OR "Nat Chem Biol"[Journal] OR "Nat Cancer"[Journal] OR "Nat Plants"[Journal] '
        'OR "Cell Discov"[Journal] OR "Signal Transduct Target Ther"[Journal] OR "EMBO Mol Med"[Journal] '
        'OR "EMBO J"[Journal] OR "eLife"[Journal] OR "Commun Biol"[Journal])'
    )
    Q_CAMS = (
        '(("Institute of Basic Medical Sciences"[Affiliation] OR "Institute of Materia Medica"[Affiliation] '
        'OR "Institute of Medical Biotechnology"[Affiliation] OR "Institute of Pathogen Biology"[Affiliation] '
        'OR "Institute of Medical Biology"[Affiliation] OR "Institute of Laboratory Animal Sciences"[Affiliation]) '
        'AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union Medical College"[Affiliation])) '
        f'NOT "Peking Union Medical College Hospital"[Affiliation] AND {ELITE_J} AND ("2019/01/01"[PDAT]:"2026/12/31"[PDAT])'
    )
    Q_AMU_XQ = f'("Xinqiao Hospital"[Affiliation] OR ("Second Affiliated Hospital"[Affiliation] AND "Army Medical University"[Affiliation])) NOT "Southwest Hospital"[Affiliation] AND {ELITE_J} AND ("2020/01/01"[PDAT]:"2026/12/31"[PDAT])'
    Q_AMU_DP = f'("Daping Hospital"[Affiliation] OR "Army Medical Center of PLA"[Affiliation]) NOT "Southwest Hospital"[Affiliation] AND {ELITE_J} AND ("2020/01/01"[PDAT]:"2026/12/31"[PDAT])'
    Q_AMU_BM = f'(("Army Medical University"[Affiliation] OR "Third Military Medical University"[Affiliation]) NOT "Southwest Hospital"[Affiliation] NOT "Xinqiao Hospital"[Affiliation] NOT "Daping Hospital"[Affiliation]) AND {ELITE_J} AND ("2020/01/01"[PDAT]:"2026/12/31"[PDAT])'

    raw_ids_by_lab = {}
    all_raw_ids = set()
    for cfg in ARM1_LABS:
        ids = esearch_ids(cfg["query"], retmax=250)
        raw_ids_by_lab[cfg["lab_id"]] = ids
        all_raw_ids.update(ids)
        print(f"  ESearch [Arm1 {cfg['lab_id']:28s}]: {len(ids)} raw PMIDs", flush=True)

    cams_ids = esearch_ids(Q_CAMS, retmax=250)
    amu_xq_ids = esearch_ids(Q_AMU_XQ, retmax=120)
    amu_dp_ids = esearch_ids(Q_AMU_DP, retmax=120)
    amu_bm_ids = esearch_ids(Q_AMU_BM, retmax=150)
    all_raw_ids.update(cams_ids + amu_xq_ids + amu_dp_ids + amu_bm_ids)
    print(f"  ESearch [Arm2 CAMS Basic]: {len(cams_ids)} | [Arm2 AMU]: XQ={len(amu_xq_ids)}, DP={len(amu_dp_ids)}, BM={len(amu_bm_ids)}", flush=True)

    # Filter out already-excluded / RW PMIDs before efetch to save time
    fetch_ids = sorted(p for p in all_raw_ids if p not in excl_p and p not in rw_pmids)
    # Reuse cached pubmed_raw_meta.json if already fetched!
    cache_raw = BASE / "pubmed_raw_meta.json"
    raw_meta = json.load(open(cache_raw)) if cache_raw.exists() else {}
    missing_ids = [p for p in fetch_ids if p not in raw_meta]
    if missing_ids:
        print(f"Fetching PubMed XML metadata for {len(missing_ids)} missing PMIDs (cached={len(raw_meta)})...", flush=True)
        raw_meta.update(efetch_batch(missing_ids))
        json.dump(raw_meta, open(cache_raw, "w"), indent=2, ensure_ascii=False)
    else:
        print(f"Reused cached pubmed_raw_meta.json ({len(raw_meta)} records)!", flush=True)

    # Filter Arm 1 candidates cleanly (deduplicating across the 9 labs)
    arm1_oa_queue = []
    paywall_queue = []
    seen_c107_p, seen_c107_d = set(), set()

    for cfg in ARM1_LABS:
        lid = cfg["lab_id"]
        st = {"raw": len(raw_ids_by_lab[lid]), "prior_or_rw": 0, "hom": 0, "non_orig": 0, "kept_oa": 0, "paywall": 0}
        for pmid in raw_ids_by_lab[lid]:
            if pmid in excl_p or pmid in rw_pmids or pmid in seen_c107_p:
                st["prior_or_rw"] += 1
                continue
            meta = raw_meta.get(pmid)
            if not meta:
                continue
            doi = meta["doi"]
            if doi and (doi in excl_d or doi in rw_dois or doi in seen_c107_d):
                st["prior_or_rw"] += 1
                continue
            if meta["is_non_orig"] or meta["has_ret_pt"]:
                st["non_orig"] += 1
                continue
            m = check_pi_match(meta, cfg)
            if not m:
                st["hom"] += 1
                continue
            seen_c107_p.add(pmid)
            if doi:
                seen_c107_d.add(doi)
            # Check if OA/Springer/eLife/PMC (open Excel/XML potential) vs paywalled
            is_open_channel = bool(meta["pmcid"]) or doi.startswith(("10.1038/", "10.1186/", "10.15252/", "10.7554/", "10.1371/", "10.3389/", "10.34133/"))
            if is_open_channel:
                st["kept_oa"] += 1
                arm1_oa_queue.append({
                    "arm": "Arm1_C78_Escalations",
                    "lab_id": lid, "sub_label": cfg["sub_label"],
                    "pi_matched": m["pi_matched"], "pi_pos": m["pi_pos"], "pi_is_corr": m["pi_is_corr"],
                    "last_author_key": m["last_author_key"],
                    "pmid": pmid, "pmcid": meta["pmcid"], "doi": doi,
                    "pub_year": meta["pub_year"], "journal": meta["journal"],
                    "title": meta["title"], "has_erratum": meta["has_erratum"],
                })
            else:
                st["paywall"] += 1
                paywall_queue.append({
                    "cluster_id": "C107", "lab_id": lid, "sub_label": cfg["sub_label"],
                    "priority": "P1" if meta["pub_year"] >= 2020 else "P2",
                    "pmid": pmid, "doi": doi, "pub_year": meta["pub_year"],
                    "journal": meta["journal"], "title": meta["title"][:160],
                })
        print(f"  FILTER [Arm1 {lid:28s}]: {st}", flush=True)

    # Filter Arm 2A (CAMS Basic Institutes, target n=20 distinct senior PIs!)
    CAMS_INST_MAP = [
        ("Institute of Basic Medical Sciences", "basic medical sciences"),
        ("Institute of Materia Medica", "materia medica"),
        ("Institute of Medical Biotechnology", "medical biotechnology"),
        ("Institute of Pathogen Biology", "pathogen biology"),
        ("Institute of Medical Biology", "medical biology"),
        ("Institute of Laboratory Animal Sciences", "laboratory animal sciences"),
    ]
    cams_cands = []
    cams_used_pis = set()
    for pmid in cams_ids:
        if pmid in excl_p or pmid in rw_pmids or pmid in seen_c107_p:
            continue
        meta = raw_meta.get(pmid)
        if not meta or meta["is_non_orig"] or meta["has_ret_pt"]:
            continue
        doi = meta["doi"]
        if doi and (doi in excl_d or doi in rw_dois or doi in seen_c107_d):
            continue
        aus = meta["authors"]
        if not aus:
            continue
        la = aus[-1]
        laff = " ".join(la.get("affs", [])).lower()
        # STRICTLY exclude PUMCH Hospital, Cancer Hospital, Fuwai Hospital, Institute of Hematology
        if any(bad in laff for bad in ["peking union medical college hospital", "cancer hospital", "fuwai", "hematology", "blood diseases"]):
            continue
        if not ("chinese academy of medical sciences" in laff or "peking union medical college" in laff):
            continue
        inst_lbl = None
        for nm, kw in CAMS_INST_MAP:
            if kw in laff:
                inst_lbl = nm
                break
        if not inst_lbl:
            continue
        lkey = f"{la['last'].lower()}_{la['fore'].lower().split()[0] if la['fore'] else ''}"
        # Explicit C90/C114 exclusion: Pingping Li (IMM)
        if lkey == "li_pingping" or "pingping li" in " ".join(f"{x['fore']} {x['last']}".lower() for x in aus):
            continue
        if lkey in cams_used_pis:
            continue
        cams_used_pis.add(lkey)
        cams_cands.append({
            "arm": "Arm2A_CAMS_Basic_Ring3",
            "lab_id": "cams_pumc_basic_institutes_ring3", "sub_label": f"CAMS {inst_lbl}",
            "pi_matched": f"{la['fore']} {la['last']}", "pi_pos": f"{len(aus)}/{len(aus)}", "pi_is_corr": True,
            "last_author_key": lkey,
            "pmid": pmid, "pmcid": meta["pmcid"], "doi": doi,
            "pub_year": meta["pub_year"], "journal": meta["journal"],
            "title": meta["title"], "has_erratum": meta["has_erratum"],
        })
    print(f"  FILTER [Arm2A CAMS Basic distinct-PI candidates]: {len(cams_cands)} ({Counter(c['sub_label'] for c in cams_cands)})", flush=True)

    # Filter Arm 2B (AMU Non-Southwest: Xinqiao + Daping + AMU Basic Med, target n=18 distinct senior PIs!)
    amu_cands_by_unit = {"AMU Xinqiao Hospital": [], "AMU Daping Hospital": [], "AMU Basic Med / Pharmacy": []}
    amu_used_pis = set()
    for unit_lbl, id_list, req_kws in [
        ("AMU Xinqiao Hospital", amu_xq_ids, ["xinqiao", "second affiliated hospital"]),
        ("AMU Daping Hospital", amu_dp_ids, ["daping", "army medical center"]),
        ("AMU Basic Med / Pharmacy", amu_bm_ids, ["army medical university", "third military medical university"]),
    ]:
        for pmid in id_list:
            if pmid in excl_p or pmid in rw_pmids or pmid in seen_c107_p:
                continue
            meta = raw_meta.get(pmid)
            if not meta or meta["is_non_orig"] or meta["has_ret_pt"]:
                continue
            doi = meta["doi"]
            if doi and (doi in excl_d or doi in rw_dois or doi in seen_c107_d):
                continue
            aus = meta["authors"]
            if not aus:
                continue
            la = aus[-1]
            laff = " ".join(la.get("affs", [])).lower()
            # STRICTLY exclude Southwest Hospital anywhere on the senior author's affiliation!
            if "southwest hospital" in laff or "first affiliated hospital" in laff:
                continue
            if not any(kw in laff for kw in req_kws):
                continue
            if unit_lbl == "AMU Basic Med / Pharmacy" and ("xinqiao" in laff or "daping" in laff or "army medical center" in laff):
                continue
            lkey = f"{la['last'].lower()}_{la['fore'].lower().split()[0] if la['fore'] else ''}"
            if lkey in amu_used_pis:
                continue
            amu_used_pis.add(lkey)
            amu_cands_by_unit[unit_lbl].append({
                "arm": "Arm2B_AMU_NonSW_Ring3",
                "lab_id": "amu_non_southwest_ring3", "sub_label": unit_lbl,
                "pi_matched": f"{la['fore']} {la['last']}", "pi_pos": f"{len(aus)}/{len(aus)}", "pi_is_corr": True,
                "last_author_key": lkey,
                "pmid": pmid, "pmcid": meta["pmcid"], "doi": doi,
                "pub_year": meta["pub_year"], "journal": meta["journal"],
                "title": meta["title"], "has_erratum": meta["has_erratum"],
            })
    print(f"  FILTER [Arm2B AMU Non-SW distinct-PI candidates]: { {k: len(v) for k, v in amu_cands_by_unit.items()} }", flush=True)

    # ---------------- DOWNLOAD ARM 1 (Parallel, max_workers=8) ----------------
    print(f"\n=== DOWNLOADING ARM 1 ({len(arm1_oa_queue)} OA/ESM papers) ===", flush=True)
    manifest = []
    done_cnt = 0
    ox_cnt = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(download_paper_assets, rec) for rec in arm1_oa_queue]
        for fut in as_completed(futs):
            r = fut.result()
            manifest.append(r)
            done_cnt += 1
            if r["xlsx_files"]:
                ox_cnt += 1
            if done_cnt % 25 == 0 or done_cnt == len(arm1_oa_queue):
                print(f"  Arm 1 progress: {done_cnt}/{len(arm1_oa_queue)} (open_excel={ox_cnt}, {time.time()-t0:.1f}s)", flush=True)

    # ---------------- DOWNLOAD ARM 2A: CAMS Basic Institutes (Target n=20 distinct-PI open-Excel) ----------------
    print("\n=== DOWNLOADING ARM 2A CAMS BASIC INSTITUTES (Target 20 distinct-PI open-Excel) ===", flush=True)
    # Round-robin across institutes so no single institute dominates!
    by_inst = {}
    for c in cams_cands:
        by_inst.setdefault(c["sub_label"], []).append(c)
    rr_cams = []
    max_len = max((len(v) for v in by_inst.values()), default=0)
    for i in range(max_len):
        for k in sorted(by_inst.keys()):
            if i < len(by_inst[k]):
                rr_cams.append(by_inst[k][i])

    cams_got = []
    cams_pis = set()
    for batch_start in range(0, len(rr_cams), 8):
        if len(cams_got) >= 20:
            break
        batch = rr_cams[batch_start : batch_start + 8]
        with ThreadPoolExecutor(max_workers=8) as ex:
            for r in ex.map(download_paper_assets, batch):
                if len(cams_got) >= 20:
                    continue
                if r["xlsx_files"] and r["last_author_key"] not in cams_pis and r["pmid"] not in seen_c107_p:
                    cams_got.append(r)
                    cams_pis.add(r["last_author_key"])
                    seen_c107_p.add(r["pmid"])
                    if r["doi"]:
                        seen_c107_d.add(r["doi"])
                elif not r["xlsx_files"]:
                    paywall_queue.append({
                        "cluster_id": "C107", "lab_id": r["lab_id"], "sub_label": r["sub_label"],
                        "priority": "P1", "pmid": r["pmid"], "doi": r["doi"],
                        "pub_year": r["pub_year"], "journal": r["journal"], "title": r["title"][:160],
                    })
        print(f"  CAMS Basic open-Excel: {len(cams_got)}/20 -> {dict(Counter(x['sub_label'] for x in cams_got))}", flush=True)
    manifest.extend(cams_got)

    # ---------------- DOWNLOAD ARM 2B: AMU Non-Southwest (Target n=18 distinct-PI open-Excel) ----------------
    print("\n=== DOWNLOADING ARM 2B AMU NON-SOUTHWEST (Target 18 distinct-PI open-Excel, balanced XQ/DP/BM) ===", flush=True)
    rr_amu = []
    max_a = max((len(v) for v in amu_cands_by_unit.values()), default=0)
    for i in range(max_a):
        for k in ["AMU Xinqiao Hospital", "AMU Daping Hospital", "AMU Basic Med / Pharmacy"]:
            if i < len(amu_cands_by_unit[k]):
                rr_amu.append(amu_cands_by_unit[k][i])

    amu_got = []
    amu_pis = set()
    unit_cap = Counter()
    for batch_start in range(0, len(rr_amu), 8):
        if len(amu_got) >= 18:
            break
        batch = rr_amu[batch_start : batch_start + 8]
        with ThreadPoolExecutor(max_workers=8) as ex:
            for r in ex.map(download_paper_assets, batch):
                if len(amu_got) >= 18:
                    continue
                if r["xlsx_files"] and r["last_author_key"] not in amu_pis and r["pmid"] not in seen_c107_p and unit_cap[r["sub_label"]] < 8:
                    amu_got.append(r)
                    amu_pis.add(r["last_author_key"])
                    unit_cap[r["sub_label"]] += 1
                    seen_c107_p.add(r["pmid"])
                    if r["doi"]:
                        seen_c107_d.add(r["doi"])
                elif not r["xlsx_files"]:
                    paywall_queue.append({
                        "cluster_id": "C107", "lab_id": r["lab_id"], "sub_label": r["sub_label"],
                        "priority": "P1", "pmid": r["pmid"], "doi": r["doi"],
                        "pub_year": r["pub_year"], "journal": r["journal"], "title": r["title"][:160],
                    })
        print(f"  AMU Non-SW open-Excel: {len(amu_got)}/18 -> {dict(Counter(x['sub_label'] for x in amu_got))}", flush=True)
    manifest.extend(amu_got)

    # Final strict zero-overlap assertion
    all_p = {r["pmid"] for r in manifest}
    all_d = {r["doi"].lower() for r in manifest if r.get("doi")}
    ov_p = len(all_p & excl_p)
    ov_d = len(all_d & excl_d)
    assert ov_p == 0 and ov_d == 0, f"Overlap detected: p={ov_p}, d={ov_d}"

    json.dump(
        {
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "elapsed_sec": round(time.time() - t0, 1),
            "overlap_assertion": {"pmid_overlap": ov_p, "doi_overlap": ov_d},
            "manifest": manifest,
        },
        open(BASE / "harvest_manifest.json", "w"),
        indent=2,
        ensure_ascii=False,
    )

    with open(BASE / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
        if paywall_queue:
            w = csv.DictWriter(f, fieldnames=list(paywall_queue[0].keys()))
            w.writeheader()
            w.writerows(paywall_queue)

    print(f"\n[SUCCESS] C107 Phase 1 complete in {time.time()-t0:.1f}s! overlap=({ov_p},{ov_d}), paywall={len(paywall_queue)}", flush=True)
    for lid in [c["lab_id"] for c in ARM1_LABS] + ["cams_pumc_basic_institutes_ring3", "amu_non_southwest_ring3"]:
        rs = [r for r in manifest if r["lab_id"] == lid]
        ox = [r for r in rs if r["xlsx_files"]]
        print(f"  {lid:34s}: man={len(rs):3d}, open_excel={len(ox):2d}, wbs={sum(len(r['xlsx_files']) for r in ox):3d}, xml={sum(1 for r in rs if r.get('xml_path')):3d}", flush=True)


if __name__ == "__main__":
    main()
