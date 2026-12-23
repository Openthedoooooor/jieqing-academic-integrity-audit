#!/usr/bin/env python3
"""
Cluster C168 Harvester (R2, max 6 threads)
Arm 1 — C161 Ring-1 Escalation (2020-2026):
  - Jianzhong Su (WMU Eye State Key Lab, excl. seed PMID 41402528 / PMC12823404)
  - Yunlong Ma   (WMU Eye State Key Lab, excl. seed PMID 41402528 / PMC12823404)
Arm 2 — National Top-2 Cardiovascular Flagships Ring-3 (2021-2026, 1 paper / distinct primary-last PI):
  - Fuwai_Hospital (Fuwai Hospital, CAMS & PUMC, Beijing)
  - Beijing_Anzhen (Beijing Anzhen Hospital, Capital Medical University, zero overlap w/ C78)
Arm 3 — National Top-2 Psychiatry Flagships Ring-3 (2021-2026, 1 paper / distinct primary-last PI):
  - PKU_Sixth (Peking University Sixth Hospital / Institute of Mental Health)
  - SMHC_SJTU (Shanghai Mental Health Center, SJTU School of Medicine)

Uses batched NCBI E-utilities (esearch/efetch db=pmc) with 0.4s backoff + direct
Springer-Nature / PLOS / BMC / eLife / PMC OA Source Data links. Avoids EuropePMC 503s.
"""
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import threading
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

BASE = Path("/home/auditor/audit_C168_cardio_psych")
EXCL_FILE = BASE / "global_exclusions.json"
DL_DIR = BASE / "downloads"
UNPACK_DIR = BASE / "unpacked"
XML_DIR = BASE / "xmls"
RES_DIR = BASE / "results"
for d in (DL_DIR, UNPACK_DIR, XML_DIR, RES_DIR):
    d.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityAudit-C168/1.0 (mailto:research-audit@local)"}
MAX_THREADS = 6
NCBI_LOCK = threading.Lock()
LAST_NCBI_T = [0.0]

def log(msg):
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] {msg}", flush=True)

def norm_doi(s):
    s = (s or "").strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s if s.startswith("10.") else ""

def norm_pmid(s):
    m = re.search(r"(\d{5,9})", str(s or ""))
    return m.group(1) if m else ""

def norm_pmcid(s):
    m = re.search(r"(PMC\d+)", str(s or "").upper())
    return m.group(1) if m else ""

def load_exclusions():
    d = json.load(open(EXCL_FILE, encoding="utf-8"))
    dois = {norm_doi(x) for x in d.get("dois", []) if norm_doi(x)}
    pmids = {norm_pmid(x) for x in d.get("pmids", []) if norm_pmid(x)}
    pmcids = {norm_pmcid(x) for x in d.get("pmcids", []) if norm_pmcid(x)}
    # Explicitly guarantee C161 seed & C78 Anzhen hits are excluded
    dois.update({
        "10.1038/s43587-025-01027-5",
        "10.1038/s41467-026-74048-2",
        "10.1038/s41467-025-61226-x",
    })
    pmids.update({"41402528", "42236713", "40670375"})
    pmcids.update({"PMC12823404", "PMC12255879"})
    return dois, pmids, pmcids

EXCL_DOIS, EXCL_PMIDS, EXCL_PMCIDS = load_exclusions()
log(f"Loaded exclusions: {len(EXCL_DOIS)} dois, {len(EXCL_PMIDS)} pmids, {len(EXCL_PMCIDS)} pmcids")

def ncbi_get(url, retries=4, timeout=45):
    for attempt in range(retries):
        with NCBI_LOCK:
            now = time.time()
            wait = 0.42 - (now - LAST_NCBI_T[0])
            if wait > 0:
                time.sleep(wait)
            LAST_NCBI_T[0] = time.time()
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            if attempt == retries - 1:
                log(f"NCBI FAIL {url[:110]}: {e}")
                return b""
            time.sleep(1.5 * (attempt + 1))
    return b""

def esearch_pmc(term, retmax=250):
    params = urllib.parse.urlencode({
        "db": "pmc",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub+date",
    })
    data = ncbi_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?{params}")
    if not data:
        return []
    try:
        j = json.loads(data)
        ids = j.get("esearchresult", {}).get("idlist", [])
        cnt = j.get("esearchresult", {}).get("count", "?")
        log(f"esearch PMC count={cnt}, got={len(ids)} | {term[:85]}")
        return [f"PMC{x}" if not str(x).upper().startswith("PMC") else str(x).upper() for x in ids]
    except Exception as e:
        log(f"esearch parse fail: {e}")
        return []

def efetch_pmc_xml_batch(pmcids, batch_size=15):
    missing = [p for p in pmcids if not (XML_DIR / f"{p}.xml").exists()]
    for i in range(0, len(missing), batch_size):
        chunk = missing[i:i + batch_size]
        ids_str = ",".join([c.replace("PMC", "") for c in chunk])
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={ids_str}&retmode=xml"
        raw = ncbi_get(url, retries=4, timeout=90)
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except Exception as e:
            log(f"XML batch parse err (size={len(chunk)}): {e}")
            continue
        for art in root.findall(".//article"):
            pc = ""
            for aid in art.findall(".//article-meta/article-id"):
                if aid.get("pub-id-type") in ("pmc", "pmcid"):
                    pc = norm_pmcid(aid.text or "")
                    break
            if not pc:
                continue
            out = XML_DIR / f"{pc}.xml"
            if not out.exists():
                out.write_bytes(ET.tostring(art, encoding="utf-8"))

def get_text(el):
    if el is None:
        return ""
    return " ".join("".join(el.itertext()).split())

def parse_pmc_metadata(pmcid):
    xml_path = XML_DIR / f"{pmcid}.xml"
    if not xml_path.exists():
        return None
    try:
        art = ET.fromstring(xml_path.read_bytes())
    except Exception:
        return None
    meta = {
        "pmcid": pmcid,
        "pmid": "",
        "doi": "",
        "year": "",
        "journal": "",
        "title": "",
        "authors": [],
        "last_author": "",
        "last_affs": [],
        "all_affs": [],
        "corr_authors": [],
        "supp_links": [],
        "has_source_data_hint": False,
    }
    am = art.find(".//article-meta")
    if am is None:
        return None
    for aid in am.findall("article-id"):
        t = aid.get("pub-id-type", "")
        if t == "pmid":
            meta["pmid"] = norm_pmid(aid.text)
        elif t == "doi":
            meta["doi"] = norm_doi(aid.text)
    meta["journal"] = get_text(art.find(".//journal-meta/journal-title-group/journal-title"))
    meta["title"] = get_text(am.find(".//title-group/article-title"))
    for pd in am.findall("pub-date"):
        y = pd.findtext("year", "").strip()
        if y.isdigit() and 1990 <= int(y) <= 2027:
            if pd.get("pub-type") in ("epub", "collection", "ppub") or not meta["year"]:
                meta["year"] = y
                if pd.get("pub-type") == "epub":
                    break
    aff_map = {}
    for aff in am.findall(".//aff"):
        aid = aff.get("id", "")
        txt = get_text(aff)
        if aid:
            aff_map[aid] = txt
        if txt:
            meta["all_affs"].append(txt)
    contribs = am.findall(".//contrib-group/contrib[@contrib-type='author']")
    for c in contribs:
        sn = get_text(c.find(".//name/surname"))
        gn = get_text(c.find(".//name/given-names"))
        full = f"{gn} {sn}".strip()
        if not full:
            continue
        is_corr = c.get("corresp") == "yes"
        affs = []
        for xr in c.findall("xref[@ref-type='aff']"):
            for r in xr.get("rid", "").split():
                if r in aff_map:
                    affs.append(aff_map[r])
        for xr in c.findall("xref[@ref-type='corresp']"):
            is_corr = True
        for af in c.findall("aff"):
            affs.append(get_text(af))
        emails = [get_text(e) for e in c.findall(".//email")]
        meta["authors"].append({
            "given": gn,
            "surname": sn,
            "full": full,
            "affs": affs,
            "emails": emails,
            "corresp": is_corr,
        })
        if is_corr:
            meta["corr_authors"].append(full)
    if meta["authors"]:
        meta["last_author"] = meta["authors"][-1]["full"]
        meta["last_affs"] = meta["authors"][-1]["affs"] or meta["all_affs"][-1:]
    xlink_ns = "{http://www.w3.org/1999/xlink}href"
    seen_hrefs = set()
    for sm in art.iter():
        tag = sm.tag.split("}")[-1]
        if tag in ("supplementary-material", "media", "ext-link"):
            href = sm.get(xlink_ns, "") or sm.get("href", "")
            if not href:
                continue
            hl = href.lower()
            if any(ext in hl for ext in (".xlsx", ".xls", ".zip", ".rar", ".7z", "moesm", "source_data", "sourcedata", "mmc")):
                cap = get_text(sm)
                if href not in seen_hrefs:
                    seen_hrefs.add(href)
                    meta["supp_links"].append({"href": href, "label": cap[:120]})
                    if any(ext in hl for ext in (".xlsx", ".xls", ".zip", ".rar", ".7z")):
                        meta["has_source_data_hint"] = True
    if not meta["supp_links"] and meta["doi"].startswith(("10.1038/", "10.1186/")):
        raw = xml_path.read_text(encoding="utf-8", errors="ignore")
        for m in re.findall(r'https?://static-content\.springer\.com/esm/[^\s"<>]+?\.(?:xlsx|xls|zip|rar)', raw, re.I):
            if m not in seen_hrefs:
                seen_hrefs.add(m)
                meta["supp_links"].append({"href": m, "label": "springer_esm"})
                meta["has_source_data_hint"] = True
    return meta

def is_excluded(meta):
    if meta["doi"] and meta["doi"] in EXCL_DOIS:
        return True
    if meta["pmid"] and meta["pmid"] in EXCL_PMIDS:
        return True
    if meta["pmcid"] and meta["pmcid"] in EXCL_PMCIDS:
        return True
    return False

def match_springer_esm_url(doi, href):
    if not doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        return []
    m = re.search(r"(\d+_\d{4}_\d+_MOESM\d+_ESM\.[A-Za-z0-9]+)", href, re.I)
    urls = []
    if m:
        fn = m.group(1)
        enc = urllib.parse.quote(f"art:{doi}", safe="")
        urls.append(f"https://static-content.springer.com/esm/{enc}/MediaObjects/{fn}")
        urls.append(f"https://media.springernature.com/original/springer-static/esm/{enc}/MediaObjects/{fn}")
    return urls

def build_candidate_urls(meta, href):
    urls = []
    pmcid = meta["pmcid"]
    pmc_num = pmcid.replace("PMC", "")
    doi = meta["doi"]
    if href.startswith("http"):
        urls.append(href)
    urls.extend(match_springer_esm_url(doi, href))
    fn = href.split("/")[-1].split("?")[0]
    if fn and any(fn.lower().endswith(e) for e in (".xlsx", ".xls", ".zip", ".rar", ".7z")):
        urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{fn}")
        urls.append(f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{fn}")
        if doi.startswith("10.1371/"):
            urls.append(f"https://journals.plos.org/plosbiology/article/file?type=supplementary&id={doi}.{fn}")
            urls.append(f"https://journals.plos.org/plosone/article/file?type=supplementary&id={doi}.{fn}")
    out, seen = [], set()
    for u in urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out

def check_magic(path):
    try:
        head = path.read_bytes()[:8]
    except Exception:
        return "err"
    if head.startswith((b"PK\x03\x04", b"PK\x05\x06")):
        return "zip"
    if head.startswith(b"\xd0\xcf\x11\xe0"):
        return "ole"
    if head.startswith(b"Rar!"):
        return "rar"
    if head.startswith(b"7z\xbc\xaf"):
        return "7z"
    if head.lstrip().lower().startswith((b"<!doc", b"<html", b"<?xml")):
        return "html"
    return "other"

def download_file(urls, dest):
    for u in urls:
        try:
            req = urllib.request.Request(u, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=35) as r:
                data = r.read(60 * 1024 * 1024)
            if len(data) < 200:
                continue
            dest.write_bytes(data)
            mg = check_magic(dest)
            if mg in ("zip", "ole", "rar", "7z"):
                return mg, u
            dest.unlink(missing_ok=True)
        except Exception:
            dest.unlink(missing_ok=True)
            continue
    return None, None

def unpack_recursive(src_dir, dst_dir):
    dst_dir.mkdir(parents=True, exist_ok=True)
    excel_files = []
    def handle_file(fp, depth=0):
        if depth > 3:
            return
        ext = fp.suffix.lower()
        mg = check_magic(fp)
        if ext in (".xlsx", ".xlsm") and mg == "zip":
            target = dst_dir / f"{fp.stem}_{len(excel_files)}{ext}"
            shutil.copy2(fp, target)
            excel_files.append(str(target))
        elif ext == ".xls" and mg == "ole":
            target = dst_dir / f"{fp.stem}_{len(excel_files)}.xls"
            shutil.copy2(fp, target)
            excel_files.append(str(target))
        elif ext == ".zip" and mg == "zip":
            sub = dst_dir / f"_uz_{fp.stem}_{depth}"
            sub.mkdir(exist_ok=True)
            try:
                with zipfile.ZipFile(fp) as zf:
                    if "[Content_Types].xml" in zf.namelist():
                        target = dst_dir / f"{fp.stem}_{len(excel_files)}.xlsx"
                        shutil.copy2(fp, target)
                        excel_files.append(str(target))
                        return
                    for member in zf.namelist():
                        if member.endswith("/") or "__MACOSX" in member:
                            continue
                        if member.lower().endswith((".xlsx", ".xlsm", ".xls", ".zip", ".rar", ".7z")):
                            safe_name = os.path.basename(member)
                            if not safe_name:
                                continue
                            out_p = sub / safe_name
                            with zf.open(member) as src, open(out_p, "wb") as out:
                                shutil.copyfileobj(src, out)
                            handle_file(out_p, depth + 1)
            except Exception:
                pass
        elif ext in (".rar", ".7z") and mg in ("rar", "7z"):
            sub = dst_dir / f"_7z_{fp.stem}_{depth}"
            sub.mkdir(exist_ok=True)
            try:
                subprocess.run(["7z", "x", "-y", f"-o{sub}", str(fp)],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=40)
                for p in sub.rglob("*"):
                    if p.is_file() and p.suffix.lower() in (".xlsx", ".xlsm", ".xls", ".zip"):
                        handle_file(p, depth + 1)
            except Exception:
                pass
    for fp in sorted(src_dir.iterdir()):
        if fp.is_file():
            handle_file(fp, 0)
    return excel_files

def download_paper_supps(meta):
    pmcid = meta["pmcid"]
    pdir = DL_DIR / pmcid
    udir = UNPACK_DIR / pmcid
    excel_links = [
        s for s in meta["supp_links"]
        if any(e in s["href"].lower() for e in (".xlsx", ".xls", ".zip", ".rar", ".7z"))
    ]
    if not excel_links:
        return []
    existing = [str(p) for p in udir.rglob("*") if p.is_file() and p.suffix.lower() in (".xlsx", ".xlsm", ".xls") and "_uz_" not in p.name] if udir.exists() else []
    if existing:
        return existing
    pdir.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    for idx, s in enumerate(excel_links[:12]):
        href = s["href"]
        fn = re.sub(r"[^A-Za-z0-9._-]", "_", href.split("/")[-1].split("?")[0])
        if not fn or len(fn) > 100:
            fn = f"supp_{idx}.xlsx"
        dest = pdir / fn
        if dest.exists() and check_magic(dest) in ("zip", "ole", "rar", "7z"):
            downloaded += 1
            continue
        urls = build_candidate_urls(meta, href)
        mg, _ = download_file(urls, dest)
        if mg:
            downloaded += 1
    if downloaded == 0:
        return []
    return unpack_recursive(pdir, udir)

def aff_matches_hub(aff_text, hub_id):
    a = (aff_text or "").lower()
    if hub_id == "Fuwai_Hospital":
        if any(x in a for x in ("shenzhen", "yunnan", "central china", "henan", "qingdao")):
            return False
        return ("fuwai hospital" in a) or ("fu wai hospital" in a) or (
            "national center for cardiovascular diseases" in a and ("chinese academy of medical" in a or "peking union" in a or "beijing" in a)
        )
    if hub_id == "Beijing_Anzhen":
        return ("anzhen hospital" in a) and ("beijing" in a or "capital medical" in a)
    if hub_id == "PKU_Sixth":
        return (
            ("peking university sixth" in a) or
            ("sixth hospital" in a and "peking university" in a) or
            ("institute of mental health" in a and "peking university" in a)
        )
    if hub_id == "SMHC_SJTU":
        return ("shanghai mental health center" in a) or ("shanghai mental health centre" in a)
    return False

def match_ring1_author(meta, target):
    if target == "Jianzhong_Su":
        for i, au in enumerate(meta["authors"]):
            fn, ln = au["given"].lower(), au["surname"].lower()
            if ln == "su" and (fn.startswith("jianzhong") or fn.startswith("jian-zhong") or fn.startswith("jian zhong")):
                aff_s = " ; ".join(au["affs"] + meta["all_affs"]).lower()
                email_s = " ; ".join(au["emails"]).lower()
                if ("sujz@wmu.edu.cn" in email_s or "sujz@" in email_s or
                    "wenzhou medical" in aff_s or "eye hospital" in aff_s or
                    "oujiang laboratory" in aff_s or "state key laboratory of eye" in aff_s):
                    role = "corresponding_last" if (i == len(meta["authors"]) - 1 or au["corresp"]) else "coauthor_middle"
                    return True, role, au["full"]
        return False, "", ""
    if target == "Yunlong_Ma":
        for i, au in enumerate(meta["authors"]):
            fn, ln = au["given"].lower(), au["surname"].lower()
            if ln == "ma" and (fn.startswith("yunlong") or fn.startswith("yun-long") or fn.startswith("yun long")):
                aff_s = " ; ".join(au["affs"] + meta["all_affs"]).lower()
                email_s = " ; ".join(au["emails"]).lower()
                if ("mayunlong@wmu.edu.cn" in email_s or "yunlongma" in email_s or
                    "wenzhou medical" in aff_s or "eye hospital" in aff_s or
                    "oujiang laboratory" in aff_s or "state key laboratory of eye" in aff_s):
                    role = "corresponding_last" if (i == len(meta["authors"]) - 1 or au["corresp"]) else "coauthor_middle"
                    return True, role, au["full"]
        return False, "", ""
    return False, "", ""

def harvest_hub(hub_id, queries, target_excel_papers=20, is_ring1=False, seen_global_pmcids=None):
    if seen_global_pmcids is None:
        seen_global_pmcids = set()
    log(f"=== Harvesting {hub_id} (target_excel={target_excel_papers}, ring1={is_ring1}) ===")
    cand_pmcids = []
    seen = set()
    for q, rmax in queries:
        for pc in esearch_pmc(q, retmax=rmax):
            if pc not in seen and pc not in EXCL_PMCIDS and pc not in seen_global_pmcids:
                seen.add(pc)
                cand_pmcids.append(pc)
    log(f"{hub_id}: {len(cand_pmcids)} unique non-excl PMC candidates to fetch XML")
    efetch_pmc_xml_batch(cand_pmcids, batch_size=15)

    eligible = []
    seen_pis = set()
    stats = {
        "hub_id": hub_id,
        "pmc_candidates": len(cand_pmcids),
        "excluded_overlap": 0,
        "aff_mismatch_or_homonym": 0,
        "duplicate_pi_skipped": 0,
        "xmls_audited": 0,
        "excel_attempted": 0,
        "valid_excel_papers": 0,
        "valid_workbooks": 0,
    }
    for pc in cand_pmcids:
        meta = parse_pmc_metadata(pc)
        if not meta:
            continue
        if is_excluded(meta):
            stats["excluded_overlap"] += 1
            continue
        if meta["year"].isdigit() and int(meta["year"]) < (2020 if is_ring1 else 2021):
            continue
        if is_ring1:
            ok, role, matched_name = match_ring1_author(meta, hub_id)
            if not ok:
                stats["aff_mismatch_or_homonym"] += 1
                continue
            meta["author_role"] = role
            meta["pi_name"] = matched_name
            meta["institution"] = "WMU Eye State Key Lab / Oujiang Lab"
            meta["hub_id"] = hub_id
            meta["arm"] = "Arm1_Ring1_WMU_Eye"
            eligible.append(meta)
        else:
            last_au = meta["authors"][-1] if meta["authors"] else None
            if not last_au:
                continue
            last_aff = " ; ".join(meta["last_affs"])
            if not aff_matches_hub(last_aff, hub_id):
                stats["aff_mismatch_or_homonym"] += 1
                continue
            pi_key = f"{last_au['given'].lower()} {last_au['surname'].lower()}".strip()
            meta["author_role"] = "corresponding_last"
            meta["pi_name"] = last_au["full"]
            meta["pi_key"] = pi_key
            meta["institution"] = hub_id
            meta["hub_id"] = hub_id
            meta["arm"] = "Arm2_Cardio_Ring3" if hub_id in ("Fuwai_Hospital", "Beijing_Anzhen") else "Arm3_Psych_Ring3"
            eligible.append(meta)

    eligible.sort(key=lambda m: (1 if m["has_source_data_hint"] else 0, int(m["year"]) if m["year"].isdigit() else 0), reverse=True)
    log(f"{hub_id}: {len(eligible)} eligible after disambiguation (hints={sum(1 for m in eligible if m['has_source_data_hint'])})")

    selected_records = []
    if is_ring1:
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
            futs = {ex.submit(download_paper_supps, m): m for m in eligible}
            for fut in concurrent.futures.as_completed(futs):
                m = futs[fut]
                files = []
                try:
                    files = fut.result()
                except Exception as e:
                    log(f"DL err {m['pmcid']}: {e}")
                m["excel_files"] = files
                m["excel_count"] = len(files)
                stats["xmls_audited"] += 1
                seen_global_pmcids.add(m["pmcid"])
                if files:
                    stats["valid_excel_papers"] += 1
                    stats["valid_workbooks"] += len(files)
                selected_records.append(m)
    else:
        excel_cands = [m for m in eligible if m["has_source_data_hint"]]
        for m in excel_cands:
            if stats["valid_excel_papers"] >= target_excel_papers:
                break
            pi_key = m["pi_key"]
            if pi_key in seen_pis:
                stats["duplicate_pi_skipped"] += 1
                continue
            stats["excel_attempted"] += 1
            files = download_paper_supps(m)
            if files:
                seen_pis.add(pi_key)
                seen_global_pmcids.add(m["pmcid"])
                m["excel_files"] = files
                m["excel_count"] = len(files)
                stats["valid_excel_papers"] += 1
                stats["valid_workbooks"] += len(files)
                stats["xmls_audited"] += 1
                selected_records.append(m)
                log(f"  [{hub_id}] {stats['valid_excel_papers']}/{target_excel_papers} Excel OK: {m['pmcid']} ({m['year']}) {m['journal']} | {m['pi_name']} | {len(files)} wb")
        # Ensure at least 15-20 distinct PIs with XMLs audited even if fewer valid Excels exist
        if stats["xmls_audited"] < 20:
            for m in eligible:
                if stats["xmls_audited"] >= 20:
                    break
                pi_key = m["pi_key"]
                if pi_key in seen_pis:
                    continue
                seen_pis.add(pi_key)
                seen_global_pmcids.add(m["pmcid"])
                m["excel_files"] = []
                m["excel_count"] = 0
                stats["xmls_audited"] += 1
                selected_records.append(m)

    log(f"DONE {hub_id}: xmls={stats['xmls_audited']}, valid_excel_papers={stats['valid_excel_papers']}, workbooks={stats['valid_workbooks']}")
    return selected_records, stats

def main():
    nc_and_oa = (
        '("Nature Communications"[Journal] OR "Communications Biology"[Journal] OR "Communications Medicine"[Journal] '
        'OR "Nature Medicine"[Journal] OR "Nature Aging"[Journal] OR "Nature Cardiovascular Research"[Journal] '
        'OR "Nature Mental Health"[Journal] OR "Molecular Psychiatry"[Journal] OR "Translational Psychiatry"[Journal] '
        'OR "Journal of Clinical Investigation"[Journal] OR "PLOS Biology"[Journal] OR "eLife"[Journal] '
        'OR "Signal Transduction and Targeted Therapy"[Journal] OR "Cell Discovery"[Journal] OR "Cardiovascular Diabetology"[Journal] '
        'OR "BMC Medicine"[Journal] OR "BMC Psychiatry"[Journal] OR "Scientific Reports"[Journal] OR "NPJ Digital Medicine"[Journal] '
        'OR "Genome Medicine"[Journal] OR "Genome Biology"[Journal] OR "Schizophrenia"[Journal] OR "Circulation Research"[Journal])'
    )

    hubs = [
        ("Jianzhong_Su", [
            ('("Su, Jianzhong"[Author] OR "Jianzhong Su"[Author]) AND ("Wenzhou Medical"[Affiliation] OR "Eye Hospital"[Affiliation] OR "Oujiang"[Affiliation] OR "sujz"[All Fields]) AND ("2020"[PDAT]:"2026"[PDAT])', 150),
        ], 999, True),
        ("Yunlong_Ma", [
            ('("Ma, Yunlong"[Author] OR "Yunlong Ma"[Author]) AND ("Wenzhou Medical"[Affiliation] OR "Eye Hospital"[Affiliation] OR "Oujiang"[Affiliation] OR "mayunlong"[All Fields]) AND ("2020"[PDAT]:"2026"[PDAT])', 150),
        ], 999, True),
        ("Fuwai_Hospital", [
            (f'"Fuwai Hospital"[Affiliation] AND {nc_and_oa} AND ("2021"[PDAT]:"2026"[PDAT])', 150),
            ('"Fuwai Hospital"[Affiliation] AND ("2021"[PDAT]:"2026"[PDAT]) AND ("Source Data"[All Fields] OR "MOESM"[All Fields] OR "xlsx"[All Fields])', 120),
        ], 20, False),
        ("Beijing_Anzhen", [
            (f'"Beijing Anzhen Hospital"[Affiliation] AND {nc_and_oa} AND ("2021"[PDAT]:"2026"[PDAT])', 150),
            ('"Beijing Anzhen Hospital"[Affiliation] AND ("2021"[PDAT]:"2026"[PDAT]) AND ("Source Data"[All Fields] OR "MOESM"[All Fields] OR "xlsx"[All Fields])', 120),
        ], 20, False),
        ("PKU_Sixth", [
            (f'("Peking University Sixth Hospital"[Affiliation] OR ("Institute of Mental Health"[Affiliation] AND "Peking University"[Affiliation])) AND {nc_and_oa} AND ("2021"[PDAT]:"2026"[PDAT])', 150),
            ('("Peking University Sixth Hospital"[Affiliation] OR ("Institute of Mental Health"[Affiliation] AND "Peking University"[Affiliation])) AND ("2021"[PDAT]:"2026"[PDAT]) AND ("Source Data"[All Fields] OR "MOESM"[All Fields] OR "xlsx"[All Fields])', 120),
        ], 20, False),
        ("SMHC_SJTU", [
            (f'"Shanghai Mental Health Center"[Affiliation] AND {nc_and_oa} AND ("2021"[PDAT]:"2026"[PDAT])', 150),
            ('"Shanghai Mental Health Center"[Affiliation] AND ("2021"[PDAT]:"2026"[PDAT]) AND ("Source Data"[All Fields] OR "MOESM"[All Fields] OR "xlsx"[All Fields])', 120),
        ], 20, False),
    ]

    manifest_path = RES_DIR / "manifest.json"
    stats_path = RES_DIR / "harvest_stats.json"
    all_records = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else []
    all_stats = json.loads(stats_path.read_text(encoding="utf-8")) if stats_path.exists() else {}
    seen_global = {r["pmcid"] for r in all_records if r.get("pmcid")}
    if all_stats:
        log(f"Resuming from checkpoint: done_hubs={list(all_stats.keys())}, existing_records={len(all_records)}")
    for hub_id, queries, target, is_r1 in hubs:
        if hub_id in all_stats:
            log(f"SKIP already-completed hub: {hub_id}")
            continue
        recs, st = harvest_hub(hub_id, queries, target_excel_papers=target, is_ring1=is_r1, seen_global_pmcids=seen_global)
        all_records.extend(recs)
        all_stats[hub_id] = st
        manifest_path.write_text(json.dumps(all_records, indent=2, ensure_ascii=False), encoding="utf-8")
        stats_path.write_text(json.dumps(all_stats, indent=2, ensure_ascii=False), encoding="utf-8")

    overlaps = [r for r in all_records if is_excluded(r)]
    log(f"ZERO-OVERLAP ASSERT: overlaps={len(overlaps)}, total_records={len(all_records)}")
    assert len(overlaps) == 0, f"Found overlaps: {[o['pmcid'] for o in overlaps]}"

if __name__ == "__main__":
    main()
