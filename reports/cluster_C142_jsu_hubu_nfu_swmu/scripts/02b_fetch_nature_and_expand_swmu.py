import concurrent.futures
import json
import os
import re
import subprocess
import time
import zipfile
from collections import Counter
import requests

WORK_DIR = os.path.expanduser("~/audit_C142")
WB_ROOT = os.path.join(WORK_DIR, "workbooks")
XML_ROOT = os.path.join(WORK_DIR, "xmls")

with open(os.path.join(WORK_DIR, "01_manifest.json"), "r", encoding="utf-8") as f:
    MANIFEST = json.load(f)
with open(os.path.join(WORK_DIR, "excluded_ids.json"), "r", encoding="utf-8") as f:
    EXCL = json.load(f)

EXCL_DOIS = set(d.lower() for d in EXCL["excluded_dois"])
EXCL_PMIDS = set(EXCL["excluded_pmids"])
EXCL_PMCIDS = set(c.upper() for c in EXCL["excluded_pmcids"])

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/C142; academic research)",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}


def is_zip_magic(path):
    try:
        with open(path, "rb") as f:
            return f.read(4) == b"PK\x03\x04"
    except Exception:
        return False


def is_ole2_magic(path):
    try:
        with open(path, "rb") as f:
            return f.read(4) == b"\xD0\xCF\x11\xE0"
    except Exception:
        return False


def unpack_dir(folder, max_depth=3):
    for _ in range(max_depth):
        found = False
        for root, _, files in os.walk(folder):
            for fn in files:
                fp = os.path.join(root, fn)
                fl = fn.lower()
                marker = fp + ".unpacked"
                if os.path.exists(marker):
                    continue
                if fl.endswith(".zip") and is_zip_magic(fp):
                    try:
                        with zipfile.ZipFile(fp, "r") as zf:
                            names = zf.namelist()
                            if "[Content_Types].xml" in names:
                                continue
                            out_d = fp + "_ext"
                            os.makedirs(out_d, exist_ok=True)
                            for m in names:
                                if ".." in m or m.startswith("/"):
                                    continue
                                t = os.path.join(out_d, m)
                                os.makedirs(os.path.dirname(t), exist_ok=True)
                                if not m.endswith("/"):
                                    with zf.open(m) as src, open(t, "wb") as dst:
                                        dst.write(src.read())
                        open(marker, "w").close()
                        found = True
                    except Exception:
                        pass
                elif fl.endswith((".rar", ".7z")):
                    out_d = fp + "_ext"
                    os.makedirs(out_d, exist_ok=True)
                    try:
                        subprocess.run(["7z", "x", "-y", f"-o{out_d}", fp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
                        open(marker, "w").close()
                        found = True
                    except Exception:
                        pass
        if not found:
            break
    excels = []
    for root, _, files in os.walk(folder):
        for fn in files:
            fp = os.path.join(root, fn)
            fl = fn.lower()
            if fl.startswith("~$") or fl.endswith(".unpacked"):
                continue
            if fl.endswith(".xlsx") and is_zip_magic(fp):
                excels.append(fp)
            elif fl.endswith(".xls") and is_ole2_magic(fp):
                excels.append(fp)
    return sorted(set(excels))


def norm_doi(d):
    if not d:
        return ""
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", d.strip().lower()).strip().rstrip(".,;")


def epmc_search(query, max_results=300):
    sess = requests.Session()
    sess.headers.update(HEADERS)
    results = []
    cursor = "*"
    while len(results) < max_results:
        try:
            r = sess.get(
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                params={"query": query, "format": "json", "pageSize": 100, "cursorMark": cursor, "resultType": "core", "sort": "P_PDATE_D desc"},
                timeout=35,
            )
            if r.status_code != 200:
                break
            data = r.json()
            hits = data.get("resultList", {}).get("result", [])
            if not hits:
                break
            results.extend(hits)
            nc = data.get("nextCursorMark")
            if not nc or nc == cursor:
                break
            cursor = nc
            time.sleep(0.2)
        except Exception:
            break
    return results


# Step A: Expand SWMU_R3 using broader EuropePMC query (no restrictive ISSN quoting)
def expand_swmu():
    existing = MANIFEST["SWMU_R3"]
    seen_pis = {re.sub(r"\s+", " ", r["pi_name"].lower()).strip() for r in existing}
    seen_pmc = {r["pmcid"] for r in existing}
    q = 'AFF:"Southwest Medical University" AND ("Nature Communications" OR "Communications Biology" OR "Scientific Reports" OR "Science Advances" OR "eLife" OR "BMC" OR "Cell Reports" OR "Signal Transduction" OR "Frontiers") AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:Y AND IN_PMC:Y'
    hits = epmc_search(q, max_results=300)
    print(f"SWMU broader search raw hits: {len(hits)}", flush=True)
    # Also try direct Nature/Springer OA search for SWMU
    q2 = 'AFF:"Southwest Medical University" AND (DOI:10.1038* OR DOI:10.1186* OR DOI:10.1126* OR DOI:10.7554*) AND PUB_YEAR:[2022 TO 2026] AND OPEN_ACCESS:Y'
    hits2 = epmc_search(q2, max_results=300)
    print(f"SWMU DOI-prefix search raw hits: {len(hits2)}", flush=True)

    all_hits = hits2 + hits
    added = 0
    for rec in all_hits:
        if len(existing) >= 35:
            break
        title = (rec.get("title") or "").lower()
        if title.startswith(("retracted:", "retraction:")):
            continue
        doi = norm_doi(rec.get("doi"))
        pmcid = (rec.get("pmcid") or "").upper()
        pmid = str(rec.get("pmid") or "").strip()
        if (doi and doi in EXCL_DOIS) or (pmid and pmid in EXCL_PMIDS) or (pmcid and pmcid in EXCL_PMCIDS):
            continue
        if not doi or not pmcid or pmcid in seen_pmc:
            continue
        authors = rec.get("authorList", {}).get("author", []) or []
        if not authors:
            continue
        la = authors[-1]
        affs = [str(x.get("affiliation") or "") for x in ((la.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or [])]
        if not affs and la.get("affiliation"):
            affs = [str(la["affiliation"])]
        if not affs or not re.search(r"\bsouthwest\s+medical\s+university\b", affs[0], re.I):
            continue
        pi_name = f"{la.get('firstName', '')} {la.get('lastName', '')}".strip() or (la.get("fullName") or "").strip()
        pk = re.sub(r"\s+", " ", pi_name.lower()).strip()
        if not pk or pk in seen_pis:
            continue
        # Prioritize Nature/Springer/SciAdv/eLife
        jl = (rec.get("journalTitle") or "").lower()
        if not any(k in jl for k in ["nat", "commun", "sci rep", "sci adv", "elife", "bmc", "cardiovasc", "cell", "signal", "exp mol", "j transl", "mol cancer", "npJ", "npj", "genome"]):
            continue
        seen_pis.add(pk)
        seen_pmc.add(pmcid)
        existing.append({
            "cohort": "SWMU_R3",
            "doi": doi,
            "pmid": pmid,
            "pmcid": pmcid,
            "year": str(rec.get("pubYear") or ""),
            "journal": rec.get("journalTitle") or "",
            "title": (rec.get("title") or "").strip()[:220],
            "hasSuppl": rec.get("hasSuppl") or "",
            "isOpenAccess": rec.get("isOpenAccess") or "",
            "inPMC": rec.get("inPMC") or "",
            "pi_name": pi_name,
            "author_role": "sole_or_last_corr",
            "primary_aff": affs[0][:220],
        })
        added += 1
    print(f"SWMU_R3 added {added} -> total {len(existing)} distinct PIs", flush=True)


# Step B: Direct Nature / Springer Nature OA Source Data fetcher (super fast & captures 100% of MOESM xlsx/xls/zip!)
def fetch_springer_nature_moesm(rec):
    sess = requests.Session()
    sess.headers.update(HEADERS)
    doi = norm_doi(rec.get("doi"))
    pmcid = rec["pmcid"]
    cohort = rec["cohort"]
    paper_dir = os.path.join(WB_ROOT, cohort, pmcid)
    os.makedirs(paper_dir, exist_ok=True)
    # Check if already have Excel files
    existing_xl = unpack_dir(paper_dir)
    if existing_xl:
        out = dict(rec)
        out["excel_files"] = existing_xl
        out["n_excels"] = len(existing_xl)
        xp = os.path.join(XML_ROOT, f"{pmcid}.xml")
        out["xml_path"] = xp if os.path.exists(xp) else ""
        return out

    # Only fetch Springer/Nature HTML for 10.1038/ or 10.1186/ or 10.1007/
    urls_to_try = []
    if doi.startswith("10.1038/"):
        suf = doi.split("/", 1)[1]
        urls_to_try.append(f"https://www.nature.com/articles/{suf}")
    elif doi.startswith(("10.1186/", "10.1007/")):
        urls_to_try.append(f"https://doi.org/{doi}")

    found_links = set()
    for page_url in urls_to_try:
        try:
            r = sess.get(page_url, timeout=20, allow_redirects=True)
            if r.status_code == 200:
                html = r.text
                for m in re.findall(r'https://static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|zip|rar)', html, re.I):
                    if any(sk in m.lower() for sk in ["reporting_summary", "peer_review", "transparent_peer"]):
                        continue
                    found_links.add(m)
                for m in re.findall(r'href="([^"]*(?:MOESM|SourceData|source_data|Source_Data)[^"]*\.(?:xlsx|xls|zip|rar))"', html, re.I):
                    if m.startswith("//"):
                        found_links.add("https:" + m)
                    elif m.startswith("http"):
                        found_links.add(m)
                if found_links:
                    break
        except Exception:
            pass

    for link in sorted(found_links)[:12]:
        fn = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(link.split("?")[0]))
        out_fp = os.path.join(paper_dir, fn)
        if os.path.exists(out_fp) and (is_zip_magic(out_fp) or is_ole2_magic(out_fp)):
            continue
        try:
            r = sess.get(link, timeout=45, stream=True)
            if r.status_code == 200:
                sz = 0
                with open(out_fp, "wb") as f:
                    for ch in r.iter_content(65536):
                        sz += len(ch)
                        if sz > 80 * 1024 * 1024:
                            break
                        f.write(ch)
                if not (is_zip_magic(out_fp) or is_ole2_magic(out_fp) or out_fp.lower().endswith(".rar")):
                    os.remove(out_fp)
        except Exception:
            pass

    excels = unpack_dir(paper_dir)
    # Also fetch XML if missing
    xp = os.path.join(XML_ROOT, f"{pmcid}.xml")
    if not os.path.exists(xp):
        try:
            r = sess.get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=20)
            if r.status_code == 200 and len(r.content) > 500 and b"<article" in r.content[:2000]:
                with open(xp, "wb") as f:
                    f.write(r.content)
        except Exception:
            pass

    out = dict(rec)
    out["excel_files"] = excels
    out["n_excels"] = len(excels)
    out["xml_path"] = xp if os.path.exists(xp) else ""
    return out


expand_swmu()
with open(os.path.join(WORK_DIR, "01_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(MANIFEST, f, indent=2)

jobs = []
for c in ["JSU_Zhongqun_Wang", "JSU_Xiaolan_Zhu", "JSU_Pengwei_Huo_Yan_Yan", "Defu_Zeng_US_ONLY", "Defu_Zeng_CHINA_COAUTH", "HUBU_R3", "NFU_R3", "SWMU_R3"]:
    jobs.extend(MANIFEST.get(c, []))

print(f"Fetching Springer/Nature MOESM + checking existing across {len(jobs)} papers (6 threads)...", flush=True)
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for i, res in enumerate(ex.map(fetch_springer_nature_moesm, jobs), 1):
        results.append(res)
        if i % 25 == 0 or i == len(jobs):
            n_xl = sum(1 for r in results if r["n_excels"] > 0)
            print(f"Progress {i}/{len(jobs)} | papers w/ Excel: {n_xl}", flush=True)

with open(os.path.join(WORK_DIR, "02_workbooks_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

by_c = Counter()
by_c_xl = Counter()
by_c_wb = Counter()
by_c_xml = Counter()
for r in results:
    c = r["cohort"]
    by_c[c] += 1
    if r["n_excels"] > 0:
        by_c_xl[c] += 1
        by_c_wb[c] += r["n_excels"]
    if r["xml_path"]:
        by_c_xml[c] += 1

print("=== FINAL DOWNLOAD SUMMARY ===", flush=True)
for c in sorted(by_c):
    print(f"  {c:26s} | screened={by_c[c]:3d} | xml={by_c_xml[c]:3d} | excel_papers={by_c_xl[c]:3d} | workbooks={by_c_wb[c]:4d}", flush=True)
