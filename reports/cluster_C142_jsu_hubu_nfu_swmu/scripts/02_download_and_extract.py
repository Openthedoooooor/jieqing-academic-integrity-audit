import concurrent.futures
import json
import os
import re
import subprocess
import time
import zipfile
import requests
from xml.etree import ElementTree as ET

WORK_DIR = os.path.expanduser("~/audit_C142")
WB_ROOT = os.path.join(WORK_DIR, "workbooks")
XML_ROOT = os.path.join(WORK_DIR, "xmls")
os.makedirs(WB_ROOT, exist_ok=True)
os.makedirs(XML_ROOT, exist_ok=True)

with open(os.path.join(WORK_DIR, "01_manifest.json"), "r", encoding="utf-8") as f:
    MANIFEST = json.load(f)

HEADERS = {"User-Agent": "ScientificIntegrityAudit/C142 (academic research)"}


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


def unpack_archives_recursive(folder, max_depth=3):
    excel_files = []
    for _ in range(max_depth):
        found_archive = False
        for root, _, files in os.walk(folder):
            for fn in files:
                fp = os.path.join(root, fn)
                fl = fn.lower()
                marker = fp + ".unpacked"
                if os.path.exists(marker):
                    continue
                if fl.endswith(".zip") and is_zip_magic(fp):
                    out_d = fp + "_ext"
                    os.makedirs(out_d, exist_ok=True)
                    try:
                        with zipfile.ZipFile(fp, "r") as zf:
                            # Skip extraction if this is actually an xlsx (has [Content_Types].xml)
                            names = zf.namelist()
                            if "[Content_Types].xml" in names:
                                continue
                            for member in names:
                                # Zip-slip guard
                                if ".." in member or member.startswith("/"):
                                    continue
                                target = os.path.join(out_d, member)
                                os.makedirs(os.path.dirname(target), exist_ok=True)
                                if not member.endswith("/"):
                                    with zf.open(member) as src, open(target, "wb") as dst:
                                        dst.write(src.read())
                        open(marker, "w").close()
                        found_archive = True
                    except Exception:
                        pass
                elif fl.endswith((".rar", ".7z")):
                    out_d = fp + "_ext"
                    os.makedirs(out_d, exist_ok=True)
                    try:
                        subprocess.run(
                            ["7z", "x", "-y", f"-o{out_d}", fp],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                            timeout=60,
                        )
                        open(marker, "w").close()
                        found_archive = True
                    except Exception:
                        pass
        if not found_archive:
            break

    for root, _, files in os.walk(folder):
        for fn in files:
            fp = os.path.join(root, fn)
            fl = fn.lower()
            if fl.startswith("~$") or fl.endswith(".unpacked"):
                continue
            if fl.endswith(".xlsx") and is_zip_magic(fp):
                excel_files.append(fp)
            elif fl.endswith(".xls") and is_ole2_magic(fp):
                excel_files.append(fp)
    return sorted(set(excel_files))


def fetch_xml(pmcid, sess):
    xml_path = os.path.join(XML_ROOT, f"{pmcid}.xml")
    if os.path.exists(xml_path) and os.path.getsize(xml_path) > 500:
        return xml_path
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    try:
        r = sess.get(url, timeout=30)
        if r.status_code == 200 and len(r.content) > 500 and b"<article" in r.content[:2000]:
            with open(xml_path, "wb") as f:
                f.write(r.content)
            return xml_path
    except Exception:
        pass
    return None


def download_springer_source_data(doi, paper_dir, sess):
    # Only for Nature / Springer OA articles where MOESM links appear in XML or standard URL
    return []


def fetch_supp_from_epmc(pmcid, paper_dir, sess):
    zip_path = os.path.join(paper_dir, f"{pmcid}_supp.zip")
    if not os.path.exists(zip_path) or os.path.getsize(zip_path) < 100:
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles"
        try:
            r = sess.get(url, timeout=90, stream=True)
            if r.status_code == 200:
                ct = (r.headers.get("Content-Type") or "").lower()
                if "zip" in ct or "octet-stream" in ct or "application/" in ct:
                    size = 0
                    with open(zip_path, "wb") as f:
                        for chunk in r.iter_content(chunk_size=65536):
                            size += len(chunk)
                            if size > 120 * 1024 * 1024:  # 120 MB safety cap
                                break
                            f.write(chunk)
                    if not is_zip_magic(zip_path):
                        os.remove(zip_path)
        except Exception:
            if os.path.exists(zip_path) and not is_zip_magic(zip_path):
                try:
                    os.remove(zip_path)
                except Exception:
                    pass
    return unpack_archives_recursive(paper_dir)


def fetch_excel_from_xml_links(pmcid, xml_path, paper_dir, sess):
    if not xml_path or not os.path.exists(xml_path):
        return []
    try:
        with open(xml_path, "rb") as f:
            raw = f.read().decode("utf-8", errors="ignore")
    except Exception:
        return []
    hrefs = set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', raw, re.I))
    hrefs.update(re.findall(r'href="(https?://[^"]+\.(?:xlsx|xls|zip))"', raw, re.I))
    for href in sorted(hrefs):
        if any(skip in href.lower() for skip in ["reporting-summary", "peer-review", "transparent"]):
            continue
        urls = []
        if href.startswith("http"):
            urls.append(href)
        else:
            fn = os.path.basename(href)
            urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{fn}")
            urls.append(f"https://europepmc.org/articles/{pmcid}/bin/{fn}")
        fn = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(href.split("?")[0]))
        out_fp = os.path.join(paper_dir, fn)
        if os.path.exists(out_fp) and (is_zip_magic(out_fp) or is_ole2_magic(out_fp)):
            continue
        for u in urls:
            try:
                r = sess.get(u, timeout=45, stream=True)
                if r.status_code == 200:
                    size = 0
                    with open(out_fp, "wb") as f:
                        for ch in r.iter_content(65536):
                            size += len(ch)
                            if size > 80 * 1024 * 1024:
                                break
                            f.write(ch)
                    if is_zip_magic(out_fp) or is_ole2_magic(out_fp):
                        break
                    else:
                        os.remove(out_fp)
            except Exception:
                pass
    return unpack_archives_recursive(paper_dir)


def process_one(rec):
    sess = requests.Session()
    sess.headers.update(HEADERS)
    pmcid = rec["pmcid"]
    cohort = rec["cohort"]
    paper_dir = os.path.join(WB_ROOT, cohort, pmcid)
    os.makedirs(paper_dir, exist_ok=True)
    xml_path = fetch_xml(pmcid, sess)
    excels = fetch_supp_from_epmc(pmcid, paper_dir, sess)
    if not excels and xml_path:
        excels = fetch_excel_from_xml_links(pmcid, xml_path, paper_dir, sess)
    # Remove giant supp.zip only if already unpacked to save disk
    zip_p = os.path.join(paper_dir, f"{pmcid}_supp.zip")
    if os.path.exists(zip_p) and os.path.exists(zip_p + ".unpacked"):
        try:
            os.remove(zip_p)
        except Exception:
            pass
    out = dict(rec)
    out["xml_path"] = xml_path or ""
    out["excel_files"] = excels
    out["n_excels"] = len(excels)
    return out


# Target selection: all Ring-1 + Defu Zeng, and up to 45 per Ring-3 to hit 15-20+ Excel papers each
jobs = []
for c in ["JSU_Zhongqun_Wang", "JSU_Xiaolan_Zhu", "JSU_Pengwei_Huo_Yan_Yan", "Defu_Zeng_US_ONLY", "Defu_Zeng_CHINA_COAUTH"]:
    jobs.extend(MANIFEST.get(c, []))
for c in ["HUBU_R3", "NFU_R3", "SWMU_R3"]:
    jobs.extend(MANIFEST.get(c, [])[:55])

print(f"Total jobs to download & unpack: {len(jobs)}", flush=True)
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for i, res in enumerate(ex.map(process_one, jobs), 1):
        results.append(res)
        if i % 20 == 0 or i == len(jobs):
            n_xl = sum(1 for r in results if r["n_excels"] > 0)
            print(f"Progress {i}/{len(jobs)} | papers w/ Excel: {n_xl}", flush=True)

out_path = os.path.join(WORK_DIR, "02_workbooks_manifest.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

# Print summary by cohort
from collections import Counter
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
print("=== DOWNLOAD SUMMARY ===", flush=True)
for c in sorted(by_c):
    print(f"  {c:26s} | screened={by_c[c]:3d} | xml={by_c_xml[c]:3d} | excel_papers={by_c_xl[c]:3d} | workbooks={by_c_wb[c]:4d}", flush=True)
