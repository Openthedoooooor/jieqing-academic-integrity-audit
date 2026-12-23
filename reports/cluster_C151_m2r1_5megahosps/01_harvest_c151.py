#!/usr/bin/env python3
"""
Cluster C151 Harvester (NCBI E-utilities batched esearch/efetch db=pmc, max 6 threads)
Arm 1: Ring-1 Escalation of M2's Top 6 Medical-AI L1 Hubs (2021-2026 OA, excluding seeds & prior audits)
Arm 2: 5 Chinese Clinical Mega-Hospital Ring-3 Baselines (2022-2026 OA, strict 1 paper / distinct PI)
Downloads JATS XML + supplementary Excel/zip/rar/7z archives (with recursive unpacking).
"""
import concurrent.futures as cf
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path.home() / "audit_C151"
XML_DIR = BASE_DIR / "xml"
XLSX_DIR = BASE_DIR / "xlsx"
UNPACK_DIR = BASE_DIR / "unpacked"
OUT_DIR = BASE_DIR / "out"
for d in (XML_DIR, XLSX_DIR, UNPACK_DIR, OUT_DIR):
    d.mkdir(parents=True, exist_ok=True)

EXCL_PATH = BASE_DIR / "global_exclusion_c151.json"
MANIFEST_PATH = BASE_DIR / "harvest_manifest.json"
HEADERS = {"User-Agent": "ScientificIntegrityAuditC151/1.0 (academic-forensics; polite)"}
NCBI_LOCK = threading.Lock()
LAST_NCBI_TS = [0.0]

def ncbi_get(url, timeout=40, retries=4):
    for attempt in range(retries):
        with NCBI_LOCK:
            now = time.time()
            wait = 0.36 - (now - LAST_NCBI_TS[0])
            if wait > 0:
                time.sleep(wait)
            LAST_NCBI_TS[0] = time.time()
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep((2 ** attempt) + random.uniform(0.3, 1.0))
                continue
            return None
        except Exception:
            time.sleep((2 ** attempt) + random.uniform(0.3, 1.0))
    return None

def esearch_pmc(query, retmax=200):
    q = urllib.parse.quote(query)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pmc&term={q}&retmax={retmax}&retmode=json&sort=pub+date"
    data = ncbi_get(url)
    if not data:
        return []
    try:
        j = json.loads(data.decode("utf-8", errors="ignore"))
        return [f"PMC{x}" if not str(x).startswith("PMC") else str(x) for x in j.get("esearchresult", {}).get("idlist", [])]
    except Exception:
        return []

def efetch_pmc_batch(pmcids):
    ids = ",".join(p.replace("PMC", "") for p in pmcids)
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={ids}&retmode=xml"
    data = ncbi_get(url, timeout=60)
    if not data:
        return {}
    out = {}
    try:
        root = ET.fromstring(data)
    except Exception:
        return {}
    for art in root.findall(".//article"):
        pmcid = ""
        for aid in art.findall(".//article-meta/article-id"):
            t = aid.attrib.get("pub-id-type", "")
            if t in ("pmc", "pmcid") and aid.text:
                v = aid.text.strip().upper()
                pmcid = v if v.startswith("PMC") else f"PMC{v}"
                break
        if pmcid:
            out[pmcid] = ET.tostring(art, encoding="unicode")
    return out

def norm_name(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())

def fore_matches(given_names, target_first_tokens):
    g = re.sub(r"[^a-z\s\-]", " ", (given_names or "").lower()).strip()
    g_compact = re.sub(r"[^a-z]", "", g)
    for tok in target_first_tokens:
        tc = re.sub(r"[^a-z]", "", tok.lower())
        if len(tc) >= 2 and (tc == g_compact or tc in g.split()):
            return True
    return False

def parse_article_meta(xml_str):
    try:
        art = ET.fromstring(xml_str)
    except Exception:
        return None
    pmcid, pmid, doi = "", "", ""
    for aid in art.findall(".//article-meta/article-id"):
        t = aid.attrib.get("pub-id-type", "").lower()
        val = (aid.text or "").strip()
        if t in ("pmc", "pmcid") and not pmcid:
            pmcid = val.upper() if val.upper().startswith("PMC") else f"PMC{val}"
        elif t == "pmid" and not pmid:
            pmid = val
        elif t == "doi" and not doi:
            doi = val.lower()
    year = ""
    for pd in art.findall(".//article-meta/pub-date"):
        y = pd.findtext("year")
        if y and y.strip().isdigit():
            year = y.strip()
            if pd.attrib.get("pub-type") in ("epub", "collection", "ppub"):
                break
    journal = (art.findtext(".//journal-meta//journal-title") or "").strip()
    title_el = art.find(".//article-meta//article-title")
    title = " ".join("".join(title_el.itertext()).split()) if title_el is not None else ""
    affs = [" ".join("".join(a.itertext()).split()) for a in art.findall(".//aff")]
    aff_blob = " | ".join(affs)
    emails = sorted({(e.text or "").strip().lower() for e in art.findall(".//email") if e.text})

    authors = []
    corresp_authors = []
    for c in art.findall(".//contrib-group/contrib[@contrib-type='author']"):
        sn = (c.findtext(".//name/surname") or "").strip()
        gn = (c.findtext(".//name/given-names") or "").strip()
        if not sn and not gn:
            continue
        is_corresp = (c.attrib.get("corresp") == "yes")
        full = f"{gn} {sn}".strip()
        authors.append((gn, sn, full, is_corresp))
        if is_corresp:
            corresp_authors.append((gn, sn, full))
    last_author = authors[-1] if authors else ("", "", "", False)
    lead_pi = corresp_authors[-1][2] if corresp_authors else last_author[2]

    # Collect supplementary file links (xlsx, xls, zip, rar, 7z)
    supps = []
    xlink_ns = "{http://www.w3.org/1999/xlink}href"
    for el in art.findall(".//supplementary-material") + art.findall(".//media"):
        href = el.attrib.get(xlink_ns, "") or el.attrib.get("href", "")
        if not href:
            for ch in el.findall(".//media"):
                href = ch.attrib.get(xlink_ns, "") or ch.attrib.get("href", "")
                if href:
                    break
        if href and re.search(r"\.(xlsx?|xlsm|zip|rar|7z)(\?.*)?$", href, re.I):
            supps.append(href.split("?")[0])
    supps = sorted(set(supps))

    # Count table-wrap elements
    n_tables = len(art.findall(".//table-wrap"))
    return {
        "pmcid": pmcid, "pmid": pmid, "doi": doi, "year": year,
        "journal": journal, "title": title[:240],
        "authors": [{"gn": a[0], "sn": a[1], "full": a[2], "corresp": a[3]} for a in authors],
        "corresp_authors": [a[2] for a in corresp_authors],
        "last_author": last_author[2],
        "lead_pi": lead_pi,
        "lead_pi_key": norm_name(lead_pi),
        "aff_blob": aff_blob[:1200],
        "emails": emails,
        "supps": supps,
        "n_tables": n_tables,
    }

def is_valid_excel_or_archive(path):
    try:
        head = path.read_bytes()[:8]
    except Exception:
        return False
    if head.startswith(b"PK\x03\x04"):  # xlsx / zip
        return True
    if head.startswith(b"\xD0\xCF\x11\xE0"):  # legacy xls OLE2
        return True
    if head.startswith(b"Rar!"):
        return True
    if head.startswith(b"7z\xBC\xAF\x27\x1C"):
        return True
    return False

def download_supp(pmcid, cohort, href):
    out_dir = XLSX_DIR / cohort / pmcid
    out_dir.mkdir(parents=True, exist_ok=True)
    fname = re.sub(r"[^A-Za-z0-9._\-]", "_", Path(href).name)
    if not fname:
        return []
    dest = out_dir / fname
    if dest.exists() and dest.stat().st_size > 200 and is_valid_excel_or_archive(dest):
        return [str(dest)]
    # Candidate PMC download URLs
    urls = []
    if href.startswith("http"):
        urls.append(href)
    else:
        urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid.replace('PMC','')}/bin/{href}")
        urls.append(f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{href}")
        urls.append(f"https://europepmc.org/articles/{pmcid}/bin/{href}")
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; ScientificAuditC151/1.0)"})
            with urllib.request.urlopen(req, timeout=25) as r:
                raw = r.read(35 * 1024 * 1024)  # cap 35MB
            if len(raw) < 200:
                continue
            head = raw[:8]
            if not (head.startswith(b"PK\x03\x04") or head.startswith(b"\xD0\xCF\x11\xE0") or head.startswith(b"Rar!") or head.startswith(b"7z\xBC\xAF")):
                continue
            dest.write_bytes(raw)
            return unpack_if_archive(dest, cohort, pmcid)
        except Exception:
            continue
    return []

def unpack_if_archive(dest, cohort, pmcid):
    ext = dest.suffix.lower()
    if ext in (".xlsx", ".xls", ".xlsm"):
        return [str(dest)]
    u_dir = UNPACK_DIR / cohort / pmcid / dest.stem
    u_dir.mkdir(parents=True, exist_ok=True)
    found = []
    if ext == ".zip":
        try:
            with zipfile.ZipFile(dest) as zf:
                for member in zf.namelist():
                    if re.search(r"\.(xlsx?|xlsm)$", member, re.I) and "__MACOSX" not in member:
                        out_f = u_dir / re.sub(r"[^A-Za-z0-9._\-]", "_", Path(member).name)
                        if not out_f.exists():
                            out_f.write_bytes(zf.read(member))
                        if is_valid_excel_or_archive(out_f):
                            found.append(str(out_f))
        except Exception:
            pass
    elif ext in (".7z", ".rar"):
        try:
            subprocess.run(["7z", "x", "-y", f"-o{u_dir}", str(dest)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
            for p in u_dir.rglob("*"):
                if p.suffix.lower() in (".xlsx", ".xls", ".xlsm") and is_valid_excel_or_archive(p):
                    found.append(str(p))
        except Exception:
            pass
    return found

# ---- Cohort definitions ----
ARM1_HUBS = [
    {
        "cohort": "M2R1_MingZeng",
        "seed_pmcid": "PMC13399127",
        "queries": [
            '("Zeng M"[Author] OR "Zeng Ming"[Author]) AND ("Tongji Hospital"[Affiliation] AND "Huazhong"[Affiliation]) AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "surname": "zeng",
        "fore_tokens": ["ming"],
        "aff_kws": ["tongji", "otolaryngology", "allergy", "rhinitis", "sinus"],
        "email_match": "zmsx77@163.com",
        "max_papers": 60,
    },
    {
        "cohort": "M2R1_NingYao",
        "seed_pmcid": "PMC13456936",
        "queries": [
            '("Mengcheng First People"[Affiliation] OR "Mengcheng County"[Affiliation] OR "Mengcheng"[Affiliation]) AND ("Yao"[Author] OR "Zhang"[Author]) AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]',
            '"yaoning0411@163.com"[All Fields] AND open access[filter]',
        ],
        "surname": "yao",
        "alt_surname": "zhang",
        "fore_tokens": ["ning", "keke", "ke"],
        "aff_kws": ["mengcheng"],
        "email_match": "yaoning0411@163.com",
        "max_papers": 40,
    },
    {
        "cohort": "M2R1_YanliNiu",
        "seed_pmcid": "PMC11796439",
        "queries": [
            '("Niu Y"[Author] OR "Niu Yanli"[Author]) AND ("Henan University"[Affiliation] OR "Huaihe Hospital"[Affiliation] OR "Zhengzhou Orthopaedic"[Affiliation]) AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "surname": "niu",
        "fore_tokens": ["yanli"],
        "aff_kws": ["henan", "huaihe", "orthopaedic", "zhengzhou"],
        "email_match": "",
        "max_papers": 40,
    },
    {
        "cohort": "M2R1_WeiMeng",
        "seed_pmcid": "PMC12825770",
        "queries": [
            '("Meng W"[Author] OR "Meng Wei"[Author]) AND ("Harbin Medical University Cancer Hospital"[Affiliation] OR ("Harbin Medical University"[Affiliation] AND "Radiology"[Affiliation])) AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "surname": "meng",
        "fore_tokens": ["wei"],
        "aff_kws": ["harbin", "cancer hospital", "radiology"],
        "email_match": "articlemengwei@163.com",
        "max_papers": 50,
    },
    {
        "cohort": "M2R1_FengWang",
        "seed_pmcid": "PMC11802816",
        "queries": [
            '("Wang F"[Author] OR "Wang Feng"[Author]) AND ("First Affiliated Hospital of Dalian Medical University"[Affiliation] OR ("Dalian Medical University"[Affiliation] AND "Interventional"[Affiliation])) AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "surname": "wang",
        "fore_tokens": ["feng"],
        "aff_kws": ["dalian", "interventional"],
        "email_match": "cjr.wangfeng@vip.163.com",
        "max_papers": 50,
    },
    {
        "cohort": "M2R1_HongGangZheng",
        "seed_pmcid": "PMC12635783",
        "queries": [
            '("Zheng HG"[Author] OR "Zheng Hong-Gang"[Author] OR "Zheng Honggang"[Author]) AND ("Guang\'anmen"[Affiliation] OR "Guanganmen"[Affiliation] OR "China Academy of Chinese Medical Sciences"[Affiliation]) AND ("2021"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "surname": "zheng",
        "fore_tokens": ["honggang", "hong-gang", "hong"],
        "aff_kws": ["guang", "chinese medical sciences", "oncology"],
        "email_match": "",
        "max_papers": 50,
    },
]

ARM2_HOSPS = [
    {
        "cohort": "HOSP_ZZU_1st",
        "label": "First Affiliated Hospital of Zhengzhou University",
        "aff_check": "zhengzhou",
        "queries": [
            '"First Affiliated Hospital of Zhengzhou University"[Affiliation] AND ("machine learning"[Title/Abstract] OR "radiomics"[Title/Abstract] OR "nomogram"[Title/Abstract] OR "sensitivity"[Title/Abstract]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
            '"First Affiliated Hospital of Zhengzhou University"[Affiliation] AND ("Nat Commun"[Journal] OR "Sci Rep"[Journal] OR "BMC"[Journal] OR "PLoS One"[Journal] OR "Front"[Journal]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "target_pis": 40,
    },
    {
        "cohort": "HOSP_CMU_1st",
        "label": "First Hospital of China Medical University",
        "aff_check": "china medical university",
        "queries": [
            '("First Hospital of China Medical University"[Affiliation] OR "First Affiliated Hospital of China Medical University"[Affiliation]) AND ("machine learning"[Title/Abstract] OR "radiomics"[Title/Abstract] OR "nomogram"[Title/Abstract] OR "sensitivity"[Title/Abstract]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
            '("First Hospital of China Medical University"[Affiliation] OR "First Affiliated Hospital of China Medical University"[Affiliation]) AND ("Nat Commun"[Journal] OR "Sci Rep"[Journal] OR "BMC"[Journal] OR "PLoS One"[Journal] OR "Front"[Journal]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "target_pis": 40,
    },
    {
        "cohort": "HOSP_HMU_2nd",
        "label": "Second Affiliated Hospital of Harbin Medical University",
        "aff_check": "harbin medical university",
        "queries": [
            '"Second Affiliated Hospital of Harbin Medical University"[Affiliation] AND ("machine learning"[Title/Abstract] OR "radiomics"[Title/Abstract] OR "nomogram"[Title/Abstract] OR "sensitivity"[Title/Abstract]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
            '"Second Affiliated Hospital of Harbin Medical University"[Affiliation] AND ("Nat Commun"[Journal] OR "Sci Rep"[Journal] OR "BMC"[Journal] OR "PLoS One"[Journal] OR "Front"[Journal]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "target_pis": 40,
    },
    {
        "cohort": "HOSP_CQMU_1st",
        "label": "First Affiliated Hospital of Chongqing Medical University",
        "aff_check": "chongqing medical university",
        "queries": [
            '"First Affiliated Hospital of Chongqing Medical University"[Affiliation] AND ("machine learning"[Title/Abstract] OR "radiomics"[Title/Abstract] OR "nomogram"[Title/Abstract] OR "sensitivity"[Title/Abstract]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
            '"First Affiliated Hospital of Chongqing Medical University"[Affiliation] AND ("Nat Commun"[Journal] OR "Sci Rep"[Journal] OR "BMC"[Journal] OR "PLoS One"[Journal] OR "Front"[Journal]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "target_pis": 40,
    },
    {
        "cohort": "HOSP_SEU_Zhongda",
        "label": "Zhongda Hospital, Southeast University",
        "aff_check": "zhongda",
        "queries": [
            '("Zhongda Hospital"[Affiliation] AND "Southeast University"[Affiliation]) AND ("machine learning"[Title/Abstract] OR "radiomics"[Title/Abstract] OR "nomogram"[Title/Abstract] OR "sensitivity"[Title/Abstract]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
            '("Zhongda Hospital"[Affiliation] AND "Southeast University"[Affiliation]) AND ("Nat Commun"[Journal] OR "Sci Rep"[Journal] OR "BMC"[Journal] OR "PLoS One"[Journal] OR "Front"[Journal]) AND ("2022"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        ],
        "target_pis": 40,
    },
]

def matches_arm1_pi(meta, spec):
    if spec["email_match"] and spec["email_match"].lower() in meta["emails"]:
        return True
    aff_l = meta["aff_blob"].lower()
    if not any(kw in aff_l for kw in spec["aff_kws"]):
        return False
    for a in meta["authors"]:
        sn = norm_name(a["sn"])
        if sn == spec["surname"] or (spec.get("alt_surname") and sn == spec["alt_surname"]):
            if fore_matches(a["gn"], spec["fore_tokens"]):
                return True
    return False

def main():
    excl = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
    excl_dois = set(d.lower() for d in excl["dois"])
    excl_pmids = set(str(p) for p in excl["pmids"])
    excl_pmcids = set(p.upper() for p in excl["pmcids"])
    print(f"[EXCLUSION] DOIs={len(excl_dois)} PMIDs={len(excl_pmids)} PMCIDs={len(excl_pmcids)}", flush=True)

    manifest = {"arm1": {}, "arm2": {}, "records": []}
    used_pmcids = set()

    # ---- ARM 1 ----
    print("\n=== ARM 1: M2 Ring-1 Escalations ===", flush=True)
    for spec in ARM1_HUBS:
        cohort = spec["cohort"]
        c_xml_dir = XML_DIR / cohort
        c_xml_dir.mkdir(parents=True, exist_ok=True)
        cand_ids = []
        for q in spec["queries"]:
            cand_ids.extend(esearch_pmc(q, retmax=160))
        # Deduplicate preserving order, exclude known
        seen = set()
        filtered = []
        for pid in cand_ids:
            if pid in seen or pid in excl_pmcids or pid in used_pmcids or pid == spec["seed_pmcid"]:
                continue
            seen.add(pid)
            filtered.append(pid)
        print(f"  [{cohort}] esearch candidates={len(cand_ids)} after excl={len(filtered)}", flush=True)

        accepted = []
        for i in range(0, len(filtered), 20):
            if len(accepted) >= spec["max_papers"]:
                break
            batch = filtered[i:i+20]
            xml_map = efetch_pmc_batch(batch)
            for pid, xml_str in xml_map.items():
                if pid in excl_pmcids or pid in used_pmcids:
                    continue
                meta = parse_article_meta(xml_str)
                if not meta:
                    continue
                if meta["doi"] and meta["doi"].lower() in excl_dois:
                    continue
                if meta["pmid"] and str(meta["pmid"]) in excl_pmids:
                    continue
                if not meta["year"] or not (2021 <= int(meta["year"]) <= 2026):
                    continue
                if not matches_arm1_pi(meta, spec):
                    continue
                # Determine author role
                role = "middle"
                for idx, a in enumerate(meta["authors"]):
                    if norm_name(a["sn"]) == spec["surname"] and fore_matches(a["gn"], spec["fore_tokens"]):
                        if a["corresp"] or idx == len(meta["authors"]) - 1:
                            role = "corresponding/last"
                        break
                (c_xml_dir / f"{pid}.xml").write_text(xml_str, encoding="utf-8")
                meta["cohort"] = cohort
                meta["arm"] = "Arm1_M2_R1"
                meta["pi_role"] = role
                meta["seed_pmcid"] = spec["seed_pmcid"]
                accepted.append(meta)
                used_pmcids.add(pid)
                if len(accepted) >= spec["max_papers"]:
                    break
        print(f"  [{cohort}] ACCEPTED={len(accepted)} (with_supps={sum(1 for m in accepted if m['supps'])})", flush=True)
        manifest["arm1"][cohort] = len(accepted)
        manifest["records"].extend(accepted)

    # ---- ARM 2 ----
    print("\n=== ARM 2: 5 Chinese Mega-Hospital Ring-3 Baselines ===", flush=True)
    for spec in ARM2_HOSPS:
        cohort = spec["cohort"]
        c_xml_dir = XML_DIR / cohort
        c_xml_dir.mkdir(parents=True, exist_ok=True)
        cand_ids = []
        # Interleave both sub-queries for balanced clinical+ML & Source-Data coverage
        q_lists = [esearch_pmc(q, retmax=120) for q in spec["queries"]]
        max_len = max((len(x) for x in q_lists), default=0)
        for j in range(max_len):
            for ql in q_lists:
                if j < len(ql):
                    cand_ids.append(ql[j])
        seen = set()
        filtered = []
        for pid in cand_ids:
            if pid in seen or pid in excl_pmcids or pid in used_pmcids:
                continue
            seen.add(pid)
            filtered.append(pid)
        print(f"  [{cohort}] esearch candidates={len(cand_ids)} after excl={len(filtered)}", flush=True)

        accepted = []
        seen_pis = set()
        for i in range(0, len(filtered), 20):
            if len(accepted) >= spec["target_pis"]:
                break
            batch = filtered[i:i+20]
            xml_map = efetch_pmc_batch(batch)
            for pid, xml_str in xml_map.items():
                if pid in excl_pmcids or pid in used_pmcids:
                    continue
                meta = parse_article_meta(xml_str)
                if not meta or not meta["lead_pi_key"]:
                    continue
                if meta["doi"] and meta["doi"].lower() in excl_dois:
                    continue
                if meta["pmid"] and str(meta["pmid"]) in excl_pmids:
                    continue
                if not meta["year"] or not (2022 <= int(meta["year"]) <= 2026):
                    continue
                if spec["aff_check"] not in meta["aff_blob"].lower():
                    continue
                # Strict Ring-3: 1 paper per distinct last/corresp PI
                if meta["lead_pi_key"] in seen_pis:
                    continue
                seen_pis.add(meta["lead_pi_key"])
                (c_xml_dir / f"{pid}.xml").write_text(xml_str, encoding="utf-8")
                meta["cohort"] = cohort
                meta["arm"] = "Arm2_MegaHosp_R3"
                meta["pi_role"] = "corresponding/last"
                meta["hosp_label"] = spec["label"]
                accepted.append(meta)
                used_pmcids.add(pid)
                if len(accepted) >= spec["target_pis"]:
                    break
        print(f"  [{cohort}] ACCEPTED={len(accepted)} unique PIs={len(seen_pis)} (with_supps={sum(1 for m in accepted if m['supps'])})", flush=True)
        manifest["arm2"][cohort] = len(accepted)
        manifest["records"].extend(accepted)

    # ---- Download supplementary Excel/archives in parallel (max 6 threads) ----
    supp_tasks = []
    for rec in manifest["records"]:
        for href in rec["supps"][:6]:  # cap 6 archive/excel links per paper
            supp_tasks.append((rec, href))
    print(f"\n=== Downloading {len(supp_tasks)} supplementary Excel/archive links (6 threads) ===", flush=True)
    rec_files = defaultdict(list)
    def _dl(task):
        rec, href = task
        return rec["pmcid"], download_supp(rec["pmcid"], rec["cohort"], href)

    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for pmcid, files in ex.map(_dl, supp_tasks):
            if files:
                rec_files[pmcid].extend(files)

    total_xlsx = 0
    for rec in manifest["records"]:
        flist = sorted(set(rec_files.get(rec["pmcid"], [])))
        rec["excel_files"] = flist
        total_xlsx += len(flist)

    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[DONE] Total papers={len(manifest['records'])} | Papers w/ Excel={sum(1 for r in manifest['records'] if r['excel_files'])} | Total Excel files={total_xlsx}", flush=True)

if __name__ == "__main__":
    main()
