#!/usr/bin/env python3
"""
Cluster C148 Harvester (runs on R2, max_workers=6, ~/audit_C148/).
Targets:
  Arm 1: CAMS IMM Zhuo-Wei Hu (Ring-1 full non-seed OA audit, excl. PMID 31844113 & all prior)
  Arm 2: Bo Huang Ring-2 Core Collaborators (INDEPENDENT papers WITHOUT Bo Huang!):
         - Ke Tang (HUST Tongji)
         - Huafeng Zhang (HUST Tongji)
         - Jingwei Ma (HUST Tongji)
         - Jiadi Lv (CAMS IBMS)
         - Yuying Liu (CAMS IBMS)
  Arm 3: Ring-1 Escalation of C131's 3 Other L1 Hubs:
         - Jianxiang Zhang (AMU Pharmacy)
         - Yanhua Gong (TJU)
         - Yang Chen (DMU)
  Arm 4: Shenyang Pharmaceutical University (SYPU) Ring-3 Baseline
         (target: 20 distinct last-author PIs, 2021-2026, OA Source Data Excel!)
"""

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

BASE = os.path.expanduser("~/audit_C148")
XLSX_DIR = os.path.join(BASE, "xlsx")
XML_DIR = os.path.join(BASE, "xml")
os.makedirs(XLSX_DIR, exist_ok=True)
os.makedirs(XML_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}
MAX_WB_BYTES = 45 * 1024 * 1024
MAX_WORKERS = 6

# ---------- Build Global Exclusion Set ----------
EX_PMIDS = set()
EX_DOIS = set()
EX_PMCIDS = set()

def load_excl_file(path):
    if not os.path.exists(path):
        print(f"[excl] skip missing: {path}")
        return
    try:
        d = json.load(open(path, encoding="utf-8", errors="ignore"))
        if isinstance(d, dict):
            for x in d.get("pmids", []):
                if x: EX_PMIDS.add(str(x).strip())
            for x in d.get("dois", []):
                if x: EX_DOIS.add(str(x).strip().lower())
            for x in d.get("pmcids", []):
                if x: EX_PMCIDS.add(str(x).strip().upper())
            # manifest style
            for k in ("papers", "records", "items"):
                if isinstance(d.get(k), list):
                    for r in d[k]:
                        if isinstance(r, dict):
                            if r.get("pmid"): EX_PMIDS.add(str(r["pmid"]).strip())
                            if r.get("doi"): EX_DOIS.add(str(r["doi"]).strip().lower())
                            if r.get("pmcid"): EX_PMCIDS.add(str(r["pmcid"]).strip().upper())
        elif isinstance(d, list):
            for r in d:
                if isinstance(r, dict):
                    if r.get("pmid"): EX_PMIDS.add(str(r["pmid"]).strip())
                    if r.get("doi"): EX_DOIS.add(str(r["doi"]).strip().lower())
                    if r.get("pmcid"): EX_PMCIDS.add(str(r["pmcid"]).strip().upper())
        print(f"[excl] loaded {path} -> pmids={len(EX_PMIDS)} dois={len(EX_DOIS)} pmcids={len(EX_PMCIDS)}")
    except Exception as e:
        print(f"[excl] error {path}: {e}")

load_excl_file(os.path.join(BASE, "global_exclusion_c148.json"))
load_excl_file("/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu/c131_exclusions.json")
load_excl_file("/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu/harvest_manifest.json")
load_excl_file("/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu/tju_topup_6.json")
load_excl_file("/home/auditor/audit_C145/global_exclusion_local.json")

# Also load any manifest.json inside C131 if nested by hub
c131_man = "/home/auditor/10T3/paper_audit/cluster_C131_bohuang_amu_tju_dmu/harvest_manifest.json"
if os.path.exists(c131_man):
    try:
        cm = json.load(open(c131_man, encoding="utf-8", errors="ignore"))
        if isinstance(cm, dict):
            for v in cm.values():
                if isinstance(v, list):
                    for r in v:
                        if isinstance(r, dict):
                            if r.get("pmid"): EX_PMIDS.add(str(r["pmid"]).strip())
                            if r.get("doi"): EX_DOIS.add(str(r["doi"]).strip().lower())
                            if r.get("pmcid"): EX_PMCIDS.add(str(r["pmcid"]).strip().upper())
                elif isinstance(v, dict):
                    for r in v.get("papers", []):
                        if isinstance(r, dict):
                            if r.get("pmid"): EX_PMIDS.add(str(r["pmid"]).strip())
                            if r.get("doi"): EX_DOIS.add(str(r["doi"]).strip().lower())
                            if r.get("pmcid"): EX_PMCIDS.add(str(r["pmcid"]).strip().upper())
    except Exception:
        pass

# Explicit C131 hit seeds
EX_PMIDS.update([
    "36471170", "38263463", "35292781", "32286295", "31844113",
    "36418325", "39865095", "42800805", "30054483", "31320813",
])
EX_DOIS.update([
    "10.1038/s41590-022-01365-1", "10.1038/s41590-023-01738-0",
    "10.1038/s41556-022-00857-4", "10.1038/s41467-020-15636-8",
    "10.1038/s41467-019-13700-6", "10.1038/s41467-022-34878-2",
    "10.1038/s41467-025-56353-4", "10.1038/s42003-026-10793-w",
    "10.1038/s41467-018-05437-5", "10.3906/biy-1807-196",
])
print(f"[excl] FINAL shield: {len(EX_PMIDS)} PMIDs, {len(EX_DOIS)} DOIs, {len(EX_PMCIDS)} PMCIDs")


def http_get(url, timeout=16, retries=1, max_bytes=MAX_WB_BYTES, max_total_sec=24):
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            t0 = time.time()
            with urllib.request.urlopen(req, timeout=timeout) as r:
                cl = r.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return None
                chunks = []
                total = 0
                while True:
                    if time.time() - t0 > max_total_sec:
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


def esearch_pmids(term, retmax=400):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        f"db=pubmed&retmode=json&retmax={retmax}&sort=pub+date&term="
        + urllib.parse.quote(term)
    )
    raw = http_get(url, timeout=20, retries=2)
    if not raw:
        return []
    try:
        return json.loads(raw.decode("utf-8", "ignore")).get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def norm_name(fn, ln):
    s = f"{fn} {ln}".lower()
    s = re.sub(r"[^a-z\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def fore_matches(fn_obs, fn_targets):
    f = re.sub(r"[^a-z]", "", (fn_obs or "").lower())
    if len(f) < 2:
        return False
    return f in {re.sub(r"[^a-z]", "", t.lower()) for t in fn_targets}


def efetch_pubmed_batch(pmids):
    out = []
    for i in range(0, len(pmids), 150):
        chunk = pmids[i:i + 150]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id={','.join(chunk)}"
        raw = http_get(url, timeout=30, retries=2)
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
            pub_types = [
                pt.text.strip()
                for pt in art.findall("./MedlineCitation/Article/PublicationTypeList/PublicationType")
                if pt.text
            ]
            pt_l = " | ".join(pub_types).lower()
            if any(k in pt_l for k in ("retracted publication", "retraction of publication", "published erratum", "erratum")):
                continue
            if "review" in pt_l and "systematic review" not in pt_l:
                continue

            # Primary article IDs ONLY (never .//ArticleId)
            doi = ""
            pmcid = ""
            for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
                t = aid.get("IdType", "")
                val = (aid.text or "").strip()
                if t == "doi" and not doi:
                    doi = val.lower()
                elif t == "pmc" and not pmcid:
                    pmcid = val.upper()
            if not doi:
                for eloc in art.findall("./MedlineCitation/Article/ELocationID"):
                    if eloc.get("EIdType") == "doi" and eloc.text:
                        doi = eloc.text.strip().lower()
                        break

            # Year
            year = art.findtext("./MedlineCitation/Article/Journal/JournalIssue/PubDate/Year")
            if not year:
                md = art.findtext("./MedlineCitation/Article/Journal/JournalIssue/PubDate/MedlineDate") or ""
                m = re.search(r"(19|20)\d{2}", md)
                year = m.group(0) if m else ""
            try:
                year_i = int(year) if year else 0
            except Exception:
                year_i = 0

            journal = (art.findtext("./MedlineCitation/Article/Journal/Title") or "").strip()
            title_el = art.find("./MedlineCitation/Article/ArticleTitle")
            title = "".join(title_el.itertext()).strip() if title_el is not None else ""

            authors = []
            for idx, au in enumerate(art.findall("./MedlineCitation/Article/AuthorList/Author"), 1):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                affs = [a.text.strip() for a in au.findall(".//AffiliationInfo/Affiliation") if a.text]
                authors.append({
                    "idx": idx,
                    "fore": fn,
                    "last": ln,
                    "full": f"{fn} {ln}".strip(),
                    "affs": affs,
                })

            out.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "year": year_i,
                "journal": journal,
                "title": title,
                "pub_types": pub_types,
                "authors": authors,
            })
    return out


def is_excluded(rec):
    if rec["pmid"] in EX_PMIDS:
        return True
    if rec["doi"] and rec["doi"] in EX_DOIS:
        return True
    if rec["pmcid"] and rec["pmcid"] in EX_PMCIDS:
        return True
    return False


def has_bo_huang(rec):
    for a in rec["authors"]:
        nn = norm_name(a["fore"], a["last"])
        if nn in ("bo huang", "huang bo"):
            return True
    return False


def author_match(rec, last_targets, fore_targets, aff_keywords):
    ln_set = {x.lower() for x in last_targets}
    for a in rec["authors"]:
        if a["last"].lower() in ln_set and fore_matches(a["fore"], fore_targets):
            aff_blob = " ".join(a["affs"]).lower()
            if not aff_keywords or any(kw in aff_blob for kw in aff_keywords):
                n = len(rec["authors"])
                if a["idx"] == n:
                    role = f"corresponding_last ({a['idx']}/{n})"
                elif a["idx"] >= max(1, n - 1):
                    role = f"senior_near_last ({a['idx']}/{n})"
                elif a["idx"] <= 2:
                    role = f"first_coauthor ({a['idx']}/{n})"
                else:
                    role = f"middle_coauthor ({a['idx']}/{n})"
                return True, role, a["full"]
    return False, "", ""


def is_excel_journal_priority(rec):
    j = rec["journal"].lower()
    d = rec["doi"].lower()
    if any(k in d for k in ("10.1038/", "10.1186/", "10.1007/", "10.1371/journal.pbio", "10.7554/elife")):
        return 0
    if any(k in j for k in ("nature ", "communications ", "scientific reports", "cell death", "bmc ", "plos biology", "elife")):
        return 1
    if rec["pmcid"]:
        return 2
    return 3


# ---------- Unpacking & Magic Verification ----------
def is_valid_wb(path):
    if not os.path.exists(path) or os.path.getsize(path) < 1024:
        return False
    try:
        with open(path, "rb") as f:
            hdr = f.read(8)
        if hdr.startswith(b"PK\x03\x04"):
            return True
        if hdr.startswith(b"\xD0\xCF\x11\xE0"):
            return True
    except Exception:
        return False
    return False


def unpack_archive_recursive(arc_path, out_dir, depth=0):
    if depth > 2 or not os.path.exists(arc_path):
        return []
    found = []
    ext = os.path.splitext(arc_path)[1].lower()
    sub = os.path.join(out_dir, os.path.basename(arc_path) + "_unpacked")
    os.makedirs(sub, exist_ok=True)
    try:
        if ext == ".zip":
            with zipfile.ZipFile(arc_path, "r") as zf:
                zf.extractall(sub)
        elif ext in (".rar", ".7z"):
            subprocess.run(["7z", "x", "-y", f"-o{sub}", arc_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=40)
        elif ext in (".gz", ".tgz") or arc_path.lower().endswith(".tar.gz"):
            with tarfile.open(arc_path, "r:*") as tf:
                tf.extractall(sub)
    except Exception:
        return []
    for root, _, files in os.walk(sub):
        for fn in files:
            p = os.path.join(root, fn)
            low = fn.lower()
            if low.endswith((".xlsx", ".xls", ".xlsm")) and is_valid_wb(p):
                found.append(p)
            elif low.endswith((".zip", ".rar", ".7z")):
                found.extend(unpack_archive_recursive(p, root, depth + 1))
    return found


def extract_springer_nature_moesm(doi):
    if not doi:
        return []
    if not any(doi.startswith(p) for p in ("10.1038/", "10.1186/", "10.1007/")):
        return []
    url = f"https://doi.org/{doi}"
    raw = http_get(url, timeout=16, retries=1, max_bytes=3 * 1024 * 1024, max_total_sec=20)
    if not raw:
        return []
    html = raw.decode("utf-8", "ignore")
    # Find ESM links (.xlsx, .xls, .zip, .rar)
    urls = set()
    for m in re.findall(r'https?://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls|xlsm|zip|rar|7z)', html, re.I):
        urls.add(m.replace("&amp;", "&"))
    for m in re.findall(r'href="([^"]*MOESM[^"]*\.(?:xlsx|xls|xlsm|zip|rar|7z))"', html, re.I):
        u = m.replace("&amp;", "&")
        if u.startswith("//"):
            u = "https:" + u
        elif u.startswith("/"):
            u = "https://www.nature.com" + u
        urls.add(u)
    # Prioritize Source Data / MOESM xlsx
    return sorted(urls, key=lambda u: (0 if "source" in u.lower() else 1, 0 if u.lower().endswith(".xlsx") else 1, u))[:12]


def download_paper_artifacts(hub_id, rec):
    pmid = rec["pmid"]
    pmcid = rec["pmcid"]
    doi = rec["doi"]
    h_xlsx = os.path.join(XLSX_DIR, hub_id, pmid)
    h_xml = os.path.join(XML_DIR, hub_id)
    os.makedirs(h_xml, exist_ok=True)

    xml_path = os.path.join(h_xml, f"{pmid}.xml")
    has_xml = False
    if os.path.exists(xml_path) and os.path.getsize(xml_path) > 2000:
        has_xml = True
    elif pmcid:
        xraw = http_get(
            f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id={pmcid}",
            timeout=20, retries=1, max_bytes=12 * 1024 * 1024, max_total_sec=22,
        )
        if xraw and b"<article" in xraw[:4000]:
            with open(xml_path, "wb") as f:
                f.write(xraw)
            has_xml = True

    # Collect candidate Excel / archive URLs
    cand_urls = []
    if any(doi.startswith(p) for p in ("10.1038/", "10.1186/", "10.1007/")):
        cand_urls.extend(extract_springer_nature_moesm(doi))

    # Also check PMC XML supplementary-material hrefs
    if has_xml and pmcid:
        try:
            xtxt = open(xml_path, encoding="utf-8", errors="ignore").read()
            hrefs = set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|xlsm|zip|rar|7z))"', xtxt, re.I))
            for h in sorted(hrefs):
                if h.startswith("http"):
                    cand_urls.append(h)
                else:
                    cand_urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{h}")
        except Exception:
            pass

    # Deduplicate
    seen = set()
    uniq_urls = []
    for u in cand_urls:
        if u not in seen:
            seen.add(u)
            uniq_urls.append(u)

    wb_files = []
    if uniq_urls:
        os.makedirs(h_xlsx, exist_ok=True)
        for u in uniq_urls[:12]:
            fname = os.path.basename(urllib.parse.urlparse(u).path) or "esm.bin"
            fname = re.sub(r"[^A-Za-z0-9._-]", "_", fname)[:120]
            out_p = os.path.join(h_xlsx, fname)
            if not os.path.exists(out_p):
                data = http_get(u, timeout=18, retries=1, max_bytes=MAX_WB_BYTES, max_total_sec=22)
                if not data or len(data) < 1024:
                    continue
                if data[:15].lower().startswith((b"<!doctype", b"<html")):
                    continue
                with open(out_p, "wb") as f:
                    f.write(data)
            low = out_p.lower()
            if low.endswith((".xlsx", ".xls", ".xlsm")) and is_valid_wb(out_p):
                wb_files.append(out_p)
            elif low.endswith((".zip", ".rar", ".7z")):
                wb_files.extend(unpack_archive_recursive(out_p, h_xlsx))

    # Deduplicate wb paths
    wb_files = sorted(set(wb_files))
    rec_out = dict(rec)
    rec_out["hub_id"] = hub_id
    rec_out["has_xml"] = has_xml
    rec_out["xml_path"] = xml_path if has_xml else ""
    rec_out["workbooks"] = wb_files
    rec_out["n_workbooks"] = len(wb_files)
    return rec_out


def harvest_hub(hub_id, label, arm, candidates, max_excel_papers=25, max_download=80):
    candidates = sorted(candidates, key=lambda r: (is_excel_journal_priority(r), -r["year"]))
    candidates = candidates[:max_download]
    print(f"\n[{hub_id}] harvesting up to {len(candidates)} candidate papers (target excel={max_excel_papers})...")
    results = []
    excel_cnt = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(download_paper_artifacts, hub_id, rec) for rec in candidates]
        for fut in as_completed(futs):
            try:
                r = fut.result()
                results.append(r)
                if r["n_workbooks"] > 0:
                    excel_cnt += 1
            except Exception as e:
                print(f"  [{hub_id}] err: {e}")
    print(f"[{hub_id}] DONE: total_processed={len(results)}, excel_papers={excel_cnt}, xmls={sum(1 for r in results if r['has_xml'])}, wbs={sum(r['n_workbooks'] for r in results)}")
    return {"hub_id": hub_id, "label": label, "arm": arm, "papers": results}


def main():
    t0 = time.time()
    all_hubs = []

    # ===== ARM 1: CAMS IMM Zhuo-Wei Hu =====
    q_zh = '("Hu ZW"[Author] OR "Hu Zhuo-Wei"[Author] OR "Zhuo-Wei Hu"[Author] OR "Zhuowei Hu"[Author]) AND ("Institute of Materia Medica"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation]) AND 2015:2026[dp]'
    pmids_zh = esearch_pmids(q_zh, retmax=250)
    recs_zh = efetch_pubmed_batch(pmids_zh)
    cands_zh = []
    for r in recs_zh:
        if is_excluded(r): continue
        ok, role, matched = author_match(r, ["Hu"], ["zhuowei", "zhuo-wei", "zw"], ["materia medica", "chinese academy of medical sciences", "peking union"])
        if ok:
            r["author_role"] = role
            r["target_pi"] = "Zhuo-Wei Hu"
            r["institution"] = "CAMS Institute of Materia Medica"
            cands_zh.append(r)
    print(f"[arm1_cams_imm_zhuowei_hu] esearch={len(pmids_zh)} -> verified={len(cands_zh)}")
    all_hubs.append(harvest_hub("arm1_cams_imm_zhuowei_hu", "Zhuo-Wei Hu (CAMS IMM)", "Arm 1: C131 Ring-1 Escalation", cands_zh, max_excel_papers=30, max_download=80))

    # ===== ARM 2: Bo Huang Ring-2 Independent Collaborators (WITHOUT Bo Huang!) =====
    r2_specs = [
        ("arm2_r2_ke_tang", "Ke Tang (HUST Tongji, no Bo Huang)", ["Tang"], ["ke"], ["huazhong", "tongji"], "Ke Tang", "HUST Tongji Medical College",
         '"Tang K"[Author] AND ("Huazhong University"[Affiliation] OR "Tongji Medical College"[Affiliation]) NOT "Huang B"[Author] AND 2018:2026[dp]'),
        ("arm2_r2_huafeng_zhang", "Huafeng Zhang (HUST Tongji, no Bo Huang)", ["Zhang"], ["huafeng"], ["huazhong", "tongji"], "Huafeng Zhang", "HUST Tongji Medical College",
         '"Zhang H"[Author] AND ("Huazhong University"[Affiliation] OR "Tongji Medical College"[Affiliation]) AND (metabolism OR tumor OR cancer OR T cell OR immunity OR pathology) NOT "Huang B"[Author] AND 2018:2026[dp]'),
        ("arm2_r2_jingwei_ma", "Jingwei Ma (HUST Tongji, no Bo Huang)", ["Ma"], ["jingwei"], ["huazhong", "tongji"], "Jingwei Ma", "HUST Tongji Medical College",
         '"Ma J"[Author] AND ("Huazhong University"[Affiliation] OR "Tongji Medical College"[Affiliation]) AND (immunology OR tumor OR T cell OR macrophage OR cancer) NOT "Huang B"[Author] AND 2018:2026[dp]'),
        ("arm2_r2_jiadi_lv", "Jiadi Lv (CAMS IBMS, no Bo Huang)", ["Lv", "Lu"], ["jiadi"], ["basic medical sciences", "chinese academy of medical sciences", "peking union", "immunology"], "Jiadi Lv", "CAMS IBMS / PUMC",
         '("Lv J"[Author] OR "Jiadi Lv"[Author]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) NOT "Huang B"[Author] AND 2018:2026[dp]'),
        ("arm2_r2_yuying_liu", "Yuying Liu (CAMS IBMS, no Bo Huang)", ["Liu"], ["yuying"], ["basic medical sciences", "chinese academy of medical sciences", "peking union", "immunology"], "Yuying Liu", "CAMS IBMS / PUMC",
         '("Liu Yuying"[Author] OR "Yuying Liu"[Author]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) NOT "Huang B"[Author] AND 2018:2026[dp]'),
    ]
    for hid, lbl, lns, fns, affs, piname, inst, qry in r2_specs:
        pmids = esearch_pmids(qry, retmax=200)
        recs = efetch_pubmed_batch(pmids)
        cands = []
        for r in recs:
            if is_excluded(r) or has_bo_huang(r):
                continue
            ok, role, _ = author_match(r, lns, fns, affs)
            if ok:
                r["author_role"] = role
                r["target_pi"] = piname
                r["institution"] = inst
                cands.append(r)
        print(f"[{hid}] esearch={len(pmids)} -> independent_no_BoHuang={len(cands)}")
        all_hubs.append(harvest_hub(hid, lbl, "Arm 2: Bo Huang Ring-2 (No Bo Huang)", cands, max_excel_papers=20, max_download=50))

    # ===== ARM 3: C131 Other 3 L1 Hubs (Ring-1 Escalation) =====
    r3_specs = [
        ("arm3_amu_jianxiang_zhang", "Jianxiang Zhang (AMU Pharmacy)", ["Zhang"], ["jianxiang"], ["army medical", "third military medical", "pharmacy", "pharmaceutics"], "Jianxiang Zhang", "Army Medical University (AMU)",
         '("Zhang Jianxiang"[Author] OR "Zhang J"[Author]) AND ("Army Medical University"[Affiliation] OR "Third Military Medical University"[Affiliation]) AND 2018:2026[dp]'),
        ("arm3_tju_yanhua_gong", "Yanhua Gong (TJU)", ["Gong"], ["yanhua"], ["tianjin university"], "Yanhua Gong", "Tianjin University (TJU)",
         '("Gong Yanhua"[Author] OR "Gong Y"[Author]) AND "Tianjin University"[Affiliation] AND 2018:2026[dp]'),
        ("arm3_dmu_yang_chen", "Yang Chen (DMU)", ["Chen"], ["yang"], ["dalian medical university"], "Yang Chen", "Dalian Medical University (DMU)",
         '("Chen Yang"[Author] OR "Yang Chen"[Author]) AND "Dalian Medical University"[Affiliation] AND 2018:2026[dp]'),
    ]
    for hid, lbl, lns, fns, affs, piname, inst, qry in r3_specs:
        pmids = esearch_pmids(qry, retmax=200)
        recs = efetch_pubmed_batch(pmids)
        cands = []
        for r in recs:
            if is_excluded(r):
                continue
            ok, role, _ = author_match(r, lns, fns, affs)
            if ok:
                r["author_role"] = role
                r["target_pi"] = piname
                r["institution"] = inst
                cands.append(r)
        print(f"[{hid}] esearch={len(pmids)} -> verified={len(cands)}")
        all_hubs.append(harvest_hub(hid, lbl, "Arm 3: C131 Other L1 Ring-1", cands, max_excel_papers=25, max_download=60))

    # ===== ARM 4: Shenyang Pharmaceutical University (SYPU) Ring-3 Baseline (20 distinct last-author PIs, 2021-2026) =====
    q_sypu = (
        '"Shenyang Pharmaceutical University"[Affiliation] AND 2021:2026[dp] AND '
        '("Nat Commun"[Journal] OR "Commun Biol"[Journal] OR "Sci Rep"[Journal] OR "Cell Death Dis"[Journal] '
        'OR "BMC"[Journal] OR "PLoS Biol"[Journal] OR "eLife"[Journal] OR "Signal Transduct Target Ther"[Journal] '
        'OR "Acta Pharmacol Sin"[Journal] OR "Mol Cancer"[Journal] OR "J Nanobiotechnology"[Journal] OR "J Transl Med"[Journal] '
        'OR "Cell Commun Signal"[Journal] OR "Exp Mol Med"[Journal] OR "Nat Nanotechnol"[Journal] OR "NPJ"[Journal])'
    )
    pmids_sypu = esearch_pmids(q_sypu, retmax=300)
    recs_sypu = efetch_pubmed_batch(pmids_sypu)
    seen_last_pis = set()
    cands_sypu = []
    # Sort Nature/Springer OA first for highest Excel Source Data yield
    for r in sorted(recs_sypu, key=lambda x: (is_excel_journal_priority(x), -x["year"])):
        if is_excluded(r) or not r["authors"]:
            continue
        last_a = r["authors"][-1]
        aff_blob = " ".join(last_a["affs"]).lower()
        if "shenyang pharmaceutical university" not in aff_blob:
            continue
        pi_key = norm_name(last_a["fore"], last_a["last"])
        if len(pi_key) < 4 or pi_key in seen_last_pis:
            continue
        seen_last_pis.add(pi_key)
        r["author_role"] = f"corresponding_last ({last_a['idx']}/{len(r['authors'])})"
        r["target_pi"] = last_a["full"]
        r["institution"] = "Shenyang Pharmaceutical University (SYPU)"
        cands_sypu.append(r)
        if len(cands_sypu) >= 55:
            break
    print(f"[arm4_sypu_ring3] esearch={len(pmids_sypu)} -> distinct_last_PIs={len(cands_sypu)}")
    all_hubs.append(harvest_hub("arm4_sypu_ring3", "Shenyang Pharmaceutical University (SYPU Ring-3)", "Arm 4: SYPU Ring-3 Baseline", cands_sypu, max_excel_papers=20, max_download=55))

    # Save manifest
    out = {
        "cluster_id": "C148",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "elapsed_sec": round(time.time() - t0, 1),
        "exclusion_counts": {"pmids": len(EX_PMIDS), "dois": len(EX_DOIS), "pmcids": len(EX_PMCIDS)},
        "hubs": all_hubs,
    }
    man_path = os.path.join(BASE, "harvest_manifest.json")
    with open(man_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"\n[DONE] Saved {man_path} in {out['elapsed_sec']}s")
    for h in all_hubs:
        ps = h["papers"]
        ex_p = sum(1 for p in ps if p["n_workbooks"] > 0)
        wbs = sum(p["n_workbooks"] for p in ps)
        xmls = sum(1 for p in ps if p["has_xml"])
        print(f"  {h['hub_id']:28s} | papers={len(ps):3d} | excel_papers={ex_p:2d} | wbs={wbs:3d} | xmls={xmls:2d}")


if __name__ == "__main__":
    main()
