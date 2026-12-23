#!/usr/bin/env python3
"""
Cluster C114 Step 2b:
1. Top up C114_Arm1_WIV_CAS from 9/18 -> EXACT 18/18 distinct pure-internal senior PIs (1 paper/PI!)
   by querying broader 2018-2026 WIV CAS papers with open PMC/Nature/Springer/PLOS/eLife/Frontiers/mBio/SciRep Excels,
   strictly excluding Min-Hua Luo, already-selected 9 WIV PIs, and all C1-C113 prior exclusions (0% overlap!).
2. Rescue PMC/EuropePMC supplementary .xlsx/.xls/.zip files for ALL Arm-2 papers that had PMCIDs
   (using JATS XML <supplementary-material> / EuropePMC supplementaryFiles API / PMC /bin/ links)
   so Pingping Li, Haibo Zhou, Min-Hua Luo, Duojiao Wu/Yan Lu, Gangqiao Zhou, Zongwei Li, Jiajie Tu get maximum coverage!
3. Harvest PMC JATS XMLs for any newly added WIV CAS papers and cleanly update step1 & step2 manifests.
"""
import json
import re
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1_PATH = OUT_DIR / "step1_c114_enumerated.json"
S2_PATH = OUT_DIR / "step2_c114_harvest_manifest.json"
EXCL_PATH = OUT_DIR / "prior_excluded_c1_c113.json"
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_ROOT = OUT_DIR / "pmc_xml_cache"

S1 = json.loads(S1_PATH.read_text(encoding="utf-8"))
S2 = json.loads(S2_PATH.read_text(encoding="utf-8"))
EXCL = json.loads(EXCL_PATH.read_text(encoding="utf-8"))
PRIOR_PMIDS = set(EXCL["pmids"])
PRIOR_DOIS = set(d.lower().strip() for d in EXCL["dois"] if d)

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
EUTILS_UA = "AntigravityForensicAudit/C114b (mailto:audit@example.org)"
ARCHIVE_EXTS = (".zip", ".rar", ".7z")
SPREAD_EXTS = (".xlsx", ".xlsm", ".xls")

def norm_pi(name):
    return re.sub(r"[^a-z]", "", name.lower())

def curl_text(url, timeout=18):
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, url], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""

def curl_download(url, dest: Path, timeout=45):
    tmp = dest.with_suffix(dest.suffix + ".part")
    r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-o", str(tmp), url], capture_output=True)
    if r.returncode == 0 and tmp.exists() and tmp.stat().st_size > 2000:
        head = tmp.read_bytes()[:256]
        if head.lstrip().startswith((b"<!DOCTYPE", b"<html", b"<HTML", b"<?xml", b"{\"error", b"Not Found")):
            tmp.unlink(missing_ok=True)
            return False
        tmp.rename(dest)
        return True
    tmp.unlink(missing_ok=True)
    return False

def is_valid_spreadsheet(fp: Path):
    if not fp.is_file() or fp.stat().st_size < 2000:
        return False
    suf = fp.suffix.lower()
    if suf in (".xlsx", ".xlsm"):
        return zipfile.is_zipfile(fp)
    if suf == ".xls":
        return fp.read_bytes()[:4] == b"\xd0\xcf\x11\xe0"
    return False

def unpack_archives_in_dir(d: Path):
    unpacked = 0
    for arch in list(d.glob("*")):
        suf = arch.suffix.lower()
        if suf not in ARCHIVE_EXTS:
            continue
        sub = d / f"_unpacked_{arch.stem[:24]}"
        sub.mkdir(exist_ok=True)
        ok = False
        if suf == ".zip" and zipfile.is_zipfile(arch):
            try:
                with zipfile.ZipFile(arch) as zf:
                    for zi in zf.infolist():
                        bn = Path(zi.filename).name
                        if not bn or bn.startswith(".") or "__MACOSX" in zi.filename:
                            continue
                        if Path(bn).suffix.lower() in SPREAD_EXTS and zi.file_size < 120 * 1024 * 1024:
                            (sub / bn).write_bytes(zf.read(zi))
                            ok = True
            except Exception:
                ok = False
        if not ok and shutil.which("7z"):
            subprocess.run(["7z", "e", "-y", f"-o{sub}", str(arch)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
            ok = True
        if ok:
            unpacked += 1
            for f in list(sub.rglob("*")):
                if f.is_file() and f.suffix.lower() in SPREAD_EXTS and not f.name.startswith("~$") and f.stat().st_size > 2000:
                    tgt = d / f.name
                    if not tgt.exists():
                        shutil.move(str(f), str(tgt))
            shutil.rmtree(sub, ignore_errors=True)
    return unpacked

def extract_all_open_excel_urls(p):
    """Enhanced multi-source Excel discovery: Nature/Springer/BMC/eLife/PLOS + PMC JATS XML + EuropePMC supplementaryFiles."""
    doi = (p.get("doi") or "").strip()
    pmcid = (p.get("pmcid") or "").strip()
    urls = []
    seen = set()

    def add(u):
        u = u.replace("&amp;", "&").strip()
        if u.startswith("//"):
            u = "https:" + u
        if u not in seen and u.startswith("http"):
            seen.add(u)
            urls.append(u)

    # 1. Nature / Springer / BMC direct HTML
    if doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        html = curl_text(f"https://doi.org/{doi}", timeout=16)
        if html:
            if re.search(r"Retraction Note|This article has been retracted|RETRACTED ARTICLE", html, re.I):
                return [], True
            for m in re.findall(r'https?://(?:static-content\.springer\.com/esm|media\.springernature\.com)/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip|rar|7z)', html, re.I):
                add(m)
    elif doi.startswith("10.7554/eLife."):
        html = curl_text(f"https://doi.org/{doi}", timeout=16)
        if html:
            for m in re.findall(r'https?://cdn\.elifesciences\.org/articles/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip)', html, re.I):
                add(m)
    elif doi.startswith("10.1371/"):
        html = curl_text(f"https://doi.org/{doi}", timeout=16)
        if html:
            for m in re.findall(r'https?://journals\.plos\.org/[^"\'<>\s]+file\?id=[^"\'<>\s]+\.(?:xlsx|xls|zip)', html, re.I):
                add(m)

    # 2. Check cached PMC JATS XML (or fetch EuropePMC XML) for <supplementary-material xlink:href="...xlsx/xls/zip">
    if not urls and pmcid:
        xml_fp = XML_ROOT / f"{pmcid}.xml"
        xml_txt = xml_fp.read_text(encoding="utf-8", errors="ignore") if xml_fp.exists() else ""
        if not xml_txt:
            xml_txt = curl_text(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=16)
            if xml_txt and len(xml_txt) > 3000 and "<article" in xml_txt:
                xml_fp.write_text(xml_txt, encoding="utf-8")
        if xml_txt:
            if re.search(r'article-type="retraction"|This article has been retracted', xml_txt, re.I):
                return [], True
            hrefs = re.findall(r'xlink:href="([^"]+\.(?:xlsx|xlsm|xls|zip|rar|7z))"', xml_txt, re.I)
            if hrefs:
                # Try EuropePMC supplementaryFiles zip FIRST (single zip with all SI files, super reliable!)
                add(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles")
                for h in hrefs[:12]:
                    if h.startswith("http"):
                        add(h)
                    else:
                        fn = h.split("/")[-1]
                        add(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/bin/{fn}")
                        add(f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{fn}")
        # Even if XML had no explicit .xlsx href, check PMC HTML for springer/pmc bin/media links
        if not urls:
            pmc_html = curl_text(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/", timeout=15)
            if pmc_html:
                if re.search(r"This article has been retracted|Retracted article", pmc_html, re.I):
                    return [], True
                for m in re.findall(r'https?://[^"\'<>\s]+/bin/[^"\'<>\s]+\.(?:xlsx|xlsm|xls|zip)', pmc_html, re.I):
                    add(m)
                for m in re.findall(r'href="([^"]+\.(?:xlsx|xlsm|xls|zip))"', pmc_html, re.I):
                    if m.startswith("http"):
                        add(m)
                    elif m.startswith("/"):
                        add("https://pmc.ncbi.nlm.nih.gov" + m)

    return urls[:16], False

def harvest_enhanced(p):
    hub = p["hub"]
    pmid = p["pmid"]
    pdir = XLSX_ROOT / f"{hub}_{pmid}"
    if pdir.exists():
        existing = [f for f in pdir.glob("*") if is_valid_spreadsheet(f)]
        if existing:
            return {"pmid": pmid, "hub": hub, "status": "OK_CACHED", "files": [str(f) for f in sorted(existing)], "archives_unpacked": 0, "retracted_live": False}

    urls, retracted_live = extract_all_open_excel_urls(p)
    if retracted_live:
        return {"pmid": pmid, "hub": hub, "status": "SKIPPED_RETRACTED_LIVE", "files": [], "archives_unpacked": 0, "retracted_live": True}
    if not urls:
        return {"pmid": pmid, "hub": hub, "status": "NO_OPEN_EXCEL", "files": [], "archives_unpacked": 0, "retracted_live": False}

    pdir.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    for idx, u in enumerate(urls):
        if u.endswith("/supplementaryFiles"):
            dest = pdir / f"{p.get('pmcid', pmid)}_epmc_supp.zip"
        else:
            bn = re.sub(r"[^A-Za-z0-9._-]+", "_", u.split("?")[0].split("/")[-1])
            if not bn or len(bn) < 5:
                bn = f"supp_{idx}.xlsx"
            dest = pdir / bn
        if not dest.exists():
            if curl_download(u, dest, timeout=45):
                downloaded += 1
                # If EuropePMC supplementaryFiles zip succeeded, unpack right away and see if we already got spreadsheets!
                if dest.name.endswith("_epmc_supp.zip"):
                    unpack_archives_in_dir(pdir)
                    got = [f for f in pdir.glob("*") if is_valid_spreadsheet(f)]
                    if got:
                        break
        if downloaded >= 14:
            break

    unpacked = unpack_archives_in_dir(pdir)
    valid = sorted([f for f in pdir.glob("*") if is_valid_spreadsheet(f)])
    for f in list(pdir.glob("*")):
        if f.is_file() and f not in valid and f.suffix.lower() not in ARCHIVE_EXTS:
            f.unlink(missing_ok=True)
    if not valid:
        shutil.rmtree(pdir, ignore_errors=True)
        return {"pmid": pmid, "hub": hub, "status": "DOWNLOAD_NO_VALID_EXCEL", "files": [], "archives_unpacked": unpacked, "retracted_live": False}
    return {"pmid": pmid, "hub": hub, "status": "OK", "files": [str(f) for f in valid], "archives_unpacked": unpacked, "retracted_live": False}

def esearch(term, retmax=500):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urllib.parse.urlencode({
        "db": "pubmed", "term": term, "retmax": retmax, "retmode": "json", "sort": "pub+date"
    })
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": EUTILS_UA})
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data["esearchresult"]["idlist"], int(data["esearchresult"]["count"])
        except Exception:
            time.sleep(1.5)
    return [], 0

def efetch_batch(pmids):
    papers = []
    for i in range(0, len(pmids), 120):
        chunk = pmids[i:i+120]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        body = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"}).encode()
        xml_bytes = None
        for _ in range(3):
            try:
                req = urllib.request.Request(url, data=body, headers={"User-Agent": EUTILS_UA})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    xml_bytes = resp.read()
                    break
            except Exception:
                time.sleep(1.5)
        if not xml_bytes:
            continue
        root = ET.fromstring(xml_bytes)
        for art in root.findall(".//PubmedArticle"):
            pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
            title = "".join(art.find(".//ArticleTitle").itertext()).strip() if art.find(".//ArticleTitle") is not None else ""
            journal = (art.findtext(".//Journal/ISOAbbreviation") or art.findtext(".//Journal/Title") or "").strip()
            yr = (art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
            doi, pmcid = "", ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType", "")
                if t == "doi":
                    doi = (aid.text or "").strip()
                elif t == "pmc":
                    pmcid = (aid.text or "").strip()
            ptypes = [pt.text or "" for pt in art.findall(".//PublicationTypeList/PublicationType")]
            is_rev = any(x in ptypes for x in ("Review", "Systematic Review", "Meta-Analysis", "Editorial", "Comment", "Letter", "News", "Published Erratum", "Retraction of Publication", "Retracted Publication"))
            is_not = any(x in ptypes for x in ("Published Erratum", "Retraction of Publication", "Expression of Concern"))
            err_in, ret_in = [], []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                ref_pm = (cc.findtext("PMID") or "").strip()
                if rt == "ErratumIn" and ref_pm:
                    err_in.append(ref_pm)
                elif rt == "RetractionIn" and ref_pm:
                    ret_in.append(ref_pm)
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                ln = (au.findtext("LastName") or "").strip()
                fn = (au.findtext("ForeName") or "").strip()
                if not ln:
                    continue
                affs = ["".join(af.itertext()).strip() for af in au.findall(".//AffiliationInfo/Affiliation")]
                authors.append({"full_name": f"{fn} {ln}".strip(), "last_name": ln, "fore_name": fn, "affiliations": affs})
            abs_txt = " ".join("".join(ab.itertext()).strip() for ab in art.findall(".//Abstract/AbstractText"))
            geo_sra = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{6}|PRJCA\d{6}|CRA\d{6})\b", abs_txt)))
            papers.append({
                "pmid": pmid, "doi": doi, "pmcid": pmcid, "year": yr, "journal_iso": journal,
                "title": title, "is_review": is_rev, "is_notice": is_not, "ptypes": ptypes,
                "errata_in": err_in, "retraction_in": ret_in, "authors": authors, "geo_sra": geo_sra,
            })
        time.sleep(0.35)
    return papers

def main():
    t0 = time.time()
    final_disk = S2["final_disk_by_pmid"]
    used_pmids = set(PRIOR_PMIDS) | set(final_disk.keys())
    used_dois = set(PRIOR_DOIS) | {v["doi"].lower().strip() for v in final_disk.values() if v.get("doi")}

    # ==========================================================================
    # PART 1: TOP UP WIV CAS FROM 9/18 -> EXACT 18/18 DISTINCT SENIOR PIs!
    # ==========================================================================
    existing_wiv_pis = {
        v["senior_pi_key"] for pm, v in final_disk.items()
        if v["hub"] == "C114_Arm1_WIV_CAS"
    }
    print(f"[PART 1] WIV CAS currently has {len(existing_wiv_pis)}/18 distinct senior PIs: {sorted(existing_wiv_pis)}")
    need_wiv = 18 - len(existing_wiv_pis)

    if need_wiv > 0:
        # Query broad open-access WIV CAS papers (2018-2026) in PMC / Nature / Springer / PLOS / BMC / ASM / Frontiers / MDPI / Cell / SciAdv
        q = '"Wuhan Institute of Virology"[ad] AND 2018:2026[dp] AND "open access"[filter] NOT "Review"[pt]'
        pmids_q, tot_q = esearch(q, retmax=500)
        print(f"  Broad OA WIV CAS PubMed query returned {len(pmids_q)}/{tot_q} PMIDs")
        # Also query non-OA-filter Springer/Nature/BMC/PLOS 2018-2026 just in case
        q2 = '"Wuhan Institute of Virology"[ad] AND 2018:2026[dp] AND ("Nat"[ta] OR "Commun Biol"[ta] OR "Cell"[ta] OR "PLoS"[ta] OR "BMC"[ta] OR "Elife"[ta] OR "Sci Rep"[ta] OR "mBio"[ta] OR "Microbiome"[ta] OR "npj"[ta] OR "Signal Transduct"[ta] OR "Virol Sin"[ta] OR "Emerg Microbes"[ta]) NOT "Review"[pt]'
        pmids_q2, _ = esearch(q2, retmax=400)
        all_new_pmids = [x for x in dict.fromkeys(pmids_q2 + pmids_q) if x not in used_pmids]
        print(f"  Fetching metadata for {len(all_new_pmids)} unseen WIV CAS candidate PMIDs...")
        fetched = efetch_batch(all_new_pmids)

        # Keep strictly pure-internal WIV CAS senior PIs (last author has "wuhan institute of virology"), excluding Min-Hua Luo & already-selected 9 PIs!
        cand_by_pi = defaultdict(list)
        s1_existing_wiv_pmids = {p["pmid"] for p in S1["hub_papers"].get("C114_Arm1_WIV_CAS", [])}
        # First include any remaining Step-1 WIV PIs that weren't selected yet (maybe PMC/EuropePMC rescues them!)
        for p in S1["hub_papers"].get("C114_Arm1_WIV_CAS", []):
            pk = p.get("senior_pi_key") or norm_pi(p["authors"][-1]["full_name"])
            if pk not in existing_wiv_pis and "luomin" not in pk and p["pmid"] not in used_pmids:
                cand_by_pi[pk].append(p)
        for p in fetched:
            if p["is_review"] or p["is_notice"] or p["retraction_in"] or not p["authors"]:
                continue
            dlow = (p.get("doi") or "").lower().strip()
            if p["pmid"] in used_pmids or (dlow and dlow in used_dois):
                continue
            la = p["authors"][-1]
            aff = " ".join(la.get("affiliations", [])).lower()
            if "wuhan institute of virology" not in aff:
                continue
            pk = norm_pi(la["full_name"])
            if pk in existing_wiv_pis or "luomin" in pk or "minhualuo" in pk:
                continue
            p["hub"] = "C114_Arm1_WIV_CAS"
            p["senior_pi_key"] = pk
            cand_by_pi[pk].append(p)

        def prio(p):
            d = (p.get("doi") or "").lower()
            has_pmc = 0 if p.get("pmcid") else 1
            if d.startswith("10.1038/"): return (0, has_pmc, -int(p.get("year") or 0))
            if d.startswith("10.1186/"): return (1, has_pmc, -int(p.get("year") or 0))
            if d.startswith("10.7554/"): return (2, has_pmc, -int(p.get("year") or 0))
            if d.startswith("10.1371/"): return (3, has_pmc, -int(p.get("year") or 0))
            return (4, has_pmc, -int(p.get("year") or 0))

        pi_order = sorted(cand_by_pi.keys(), key=lambda pk: min(prio(x) for x in cand_by_pi[pk]))
        print(f"  Found {len(pi_order)} distinct unseen pure-internal WIV CAS senior PIs to try for remaining {need_wiv} slots!")

        got_new_wiv = {}
        idx = 0
        while len(got_new_wiv) < need_wiv and idx < len(pi_order):
            rem = need_wiv - len(got_new_wiv)
            batch_pis = pi_order[idx : idx + max(rem + 6, 12)]
            idx += len(batch_pis)
            # Try up to 2 top papers per PI in parallel batches
            first_try = [sorted(cand_by_pi[pk], key=prio)[0] for pk in batch_pis]
            retry_pis = []
            with ThreadPoolExecutor(max_workers=8) as ex:
                futs = {ex.submit(harvest_enhanced, p): p for p in first_try}
                for fut in as_completed(futs):
                    p = futs[fut]
                    pk = p["senior_pi_key"]
                    res = fut.result()
                    if res["files"] and pk not in got_new_wiv:
                        got_new_wiv[pk] = (p, res)
                        print(f"    +WIV PI [{len(existing_wiv_pis)+len(got_new_wiv)}/18] {p['authors'][-1]['full_name']} | PMID={p['pmid']} ({p['year']} {p['journal_iso']}) files={len(res['files'])}")
                    elif len(cand_by_pi[pk]) > 1:
                        retry_pis.append(pk)
            if len(got_new_wiv) < need_wiv and retry_pis:
                sec_try = [sorted(cand_by_pi[pk], key=prio)[1] for pk in retry_pis if pk not in got_new_wiv]
                with ThreadPoolExecutor(max_workers=8) as ex:
                    futs = {ex.submit(harvest_enhanced, p): p for p in sec_try}
                    for fut in as_completed(futs):
                        p = futs[fut]
                        pk = p["senior_pi_key"]
                        res = fut.result()
                        if res["files"] and pk not in got_new_wiv:
                            got_new_wiv[pk] = (p, res)
                            print(f"    +WIV PI [{len(existing_wiv_pis)+len(got_new_wiv)}/18] {p['authors'][-1]['full_name']} | PMID={p['pmid']} ({p['year']} {p['journal_iso']}) files={len(res['files'])}")

        # Keep strictly up to need_wiv new distinct PIs (trim any overshoot)
        chosen_new_pks = sorted(got_new_wiv.keys())[:need_wiv]
        for extra_pk in set(got_new_wiv.keys()) - set(chosen_new_pks):
            ep = got_new_wiv[extra_pk][0]
            shutil.rmtree(XLSX_ROOT / f"C114_Arm1_WIV_CAS_{ep['pmid']}", ignore_errors=True)

        for pk in chosen_new_pks:
            p, res = got_new_wiv[pk]
            final_disk[p["pmid"]] = {
                "hub": "C114_Arm1_WIV_CAS", "senior_pi": p["authors"][-1]["full_name"], "senior_pi_key": pk,
                "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
                "pmcid": p.get("pmcid", ""), "title": p["title"],
            }
            if p["pmid"] not in s1_existing_wiv_pmids:
                S1["hub_papers"]["C114_Arm1_WIV_CAS"].append(p)
                s1_existing_wiv_pmids.add(p["pmid"])
            used_pmids.add(p["pmid"])
            if p.get("doi"):
                used_dois.add(p["doi"].lower().strip())

        total_wiv_now = len({v["senior_pi_key"] for v in final_disk.values() if v["hub"] == "C114_Arm1_WIV_CAS"})
        print(f"  [PART 1 DONE] WIV CAS now has {total_wiv_now}/18 distinct pure-internal senior PIs!")

    # ==========================================================================
    # PART 2: RESCUE PMC / EUROPEPMC SPREADSHEETS FOR ALL ARM-2 PAPERS WITH PMCID!
    # ==========================================================================
    arm2_retry = []
    for hub, plist in S1["hub_papers"].items():
        if not hub.startswith("C114_Arm2_"):
            continue
        for p in plist:
            if p.get("is_review") or p["pmid"] in final_disk:
                continue
            if p.get("pmcid"):
                arm2_retry.append(p)

    print(f"\n[PART 2] Rescuing PMC/EuropePMC supplementary spreadsheets for {len(arm2_retry)} remaining Arm-2 OA papers (8 threads)...")
    rescued_arm2 = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(harvest_enhanced, p): p for p in arm2_retry}
        for fut in as_completed(futs):
            p = futs[fut]
            res = fut.result()
            if res["files"]:
                rescued_arm2 += 1
                final_disk[p["pmid"]] = {
                    "hub": p["hub"],
                    "senior_pi": p["authors"][-1]["full_name"] if p.get("authors") else "",
                    "files": res["files"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"],
                    "pmcid": p.get("pmcid", ""), "title": p["title"],
                }
                print(f"    +RESCUED {p['hub']:32s} | PMID={p['pmid']} ({p['year']} {p['journal_iso']}) files={len(res['files'])}")

    print(f"  [PART 2 DONE] Rescued {rescued_arm2} additional Arm-2 open-Excel papers!")

    # Update XML manifest & omics accessions from any newly fetched XMLs
    xml_by_pmid = S2.get("pmc_xml_by_pmid", {})
    omics_by_pmid = S2.get("omics_discovered_by_pmid", {})
    all_pmids_meta = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
    for pm, info in final_disk.items():
        pmcid = info.get("pmcid", "")
        if pmcid and pm not in xml_by_pmid:
            xf = XML_ROOT / f"{pmcid}.xml"
            if not xf.exists():
                txt = curl_text(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=18)
                if txt and len(txt) > 3000 and "<article" in txt:
                    xf.write_text(txt, encoding="utf-8")
            if xf.exists() and xf.stat().st_size > 2000:
                xml_by_pmid[pm] = {"hub": info["hub"], "pmcid": pmcid, "xml_path": str(xf)}
                txt = xf.read_text(encoding="utf-8", errors="ignore")
                accs = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{6}|PRJCA\d{6}|CRA\d{6})\b", txt)))
                if accs:
                    omics_by_pmid[pm] = {"hub": info["hub"], "pmcid": pmcid, "year": info["year"], "journal": info["journal"], "accessions": accs}

    # Recompute per-hub counts cleanly
    by_hub_counts = defaultdict(lambda: {"papers": 0, "workbooks": 0, "xls_legacy": 0})
    tot_wb = 0
    for pm, v in final_disk.items():
        h = v["hub"]
        by_hub_counts[h]["papers"] += 1
        by_hub_counts[h]["workbooks"] += len(v["files"])
        by_hub_counts[h]["xls_legacy"] += sum(1 for f in v["files"] if f.lower().endswith(".xls"))
        tot_wb += len(v["files"])

    S2["final_disk_by_pmid"] = final_disk
    S2["pmc_xml_by_pmid"] = xml_by_pmid
    S2["omics_discovered_by_pmid"] = omics_by_pmid
    S2["total_open_excel_papers"] = len(final_disk)
    S2["total_workbooks"] = tot_wb
    S2["by_hub_excel"] = dict(by_hub_counts)
    S2["arm1_pi_audit"]["C114_Arm1_WIV_CAS"] = {
        "target_distinct_pis": 18,
        "achieved_distinct_pis": len({v["senior_pi_key"] for v in final_disk.values() if v["hub"] == "C114_Arm1_WIV_CAS"}),
        "distinct_senior_pis": sorted({v["senior_pi"] for v in final_disk.values() if v["hub"] == "C114_Arm1_WIV_CAS"}),
        "workbooks": by_hub_counts["C114_Arm1_WIV_CAS"]["workbooks"],
    }

    S1_PATH.write_text(json.dumps(S1, indent=2, ensure_ascii=False), encoding="utf-8")
    S2_PATH.write_text(json.dumps(S2, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n=== C114 STEP 2b TOP-UP COMPLETE ({time.time()-t0:.1f}s) ===")
    print(f"  Total Open-Excel Papers: {len(final_disk)} | Total Spreadsheets: {tot_wb} | PMC XMLs: {len(xml_by_pmid)}")
    for h in sorted(S1["hub_papers"].keys()):
        c = by_hub_counts[h]
        print(f"    {h:34s}: {c['papers']:2d} Excel papers ({c['workbooks']:3d} workbooks, {c['xls_legacy']} .xls)")

if __name__ == "__main__":
    main()
