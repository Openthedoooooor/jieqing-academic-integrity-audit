#!/usr/bin/env python3
"""
Cluster C163 Arm 3 Sister CAMS Institutes Top-Up (IMB / IHS-IHB / IRM).
Target: 18-22 distinct new independent last-author PIs with valid OA Excel Source Data!
Broadens affiliation phrasing & includes ALL Springer-Nature / BMC / PLOS / Nature Portfolio journals
(2018-2026), strictly excluding all prior cluster DOIs/PMIDs and C163 Arm 1/2 PIs.
"""

import html as html_lib
import json
import os
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

BASE = os.path.expanduser("~/audit_C163_cams_escalation")
DL_DIR = os.path.join(BASE, "downloads")
EXCL_JSON = os.path.join(BASE, "global_exclusion_c163.json")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "AcademicIntegrityAudit/1.0 (mailto:research-integrity-audit@example.org)"}
MAX_WORKERS = 6

BROAD_JOURNALS = (
    '("Nature Communications"[Journal] OR "Nature Cell Biology"[Journal] OR '
    '"Nature Immunology"[Journal] OR "Nature Metabolism"[Journal] OR '
    '"Nature Medicine"[Journal] OR "Nature Cancer"[Journal] OR '
    '"Nature Chemical Biology"[Journal] OR "Nature Aging"[Journal] OR '
    '"Nature Genetics"[Journal] OR "Nature Biotechnology"[Journal] OR '
    '"Nature Microbiology"[Journal] OR "Nature Structural & Molecular Biology"[Journal] OR '
    '"Communications Biology"[Journal] OR "Communications Medicine"[Journal] OR '
    '"Communications Chemistry"[Journal] OR "Communications Materials"[Journal] OR '
    '"Signal Transduction and Targeted Therapy"[Journal] OR '
    '"Cell Death & Disease"[Journal] OR "Cell Discovery"[Journal] OR '
    '"Cell Research"[Journal] OR "Molecular Cancer"[Journal] OR '
    '"Journal of Experimental & Clinical Cancer Research"[Journal] OR '
    '"Experimental & Molecular Medicine"[Journal] OR '
    '"Acta Pharmacologica Sinica"[Journal] OR "Bone Research"[Journal] OR '
    '"NPJ Precision Oncology"[Journal] OR "npj Regenerative Medicine"[Journal] OR '
    '"BMC Medicine"[Journal] OR "BMC Biology"[Journal] OR "BMC Cancer"[Journal] OR '
    '"Military Medical Research"[Journal] OR "Genome Biology"[Journal] OR '
    '"Genome Medicine"[Journal] OR "Leukemia"[Journal] OR "Blood Cancer Journal"[Journal] OR '
    '"Oncogene"[Journal] OR "Cell Death and Differentiation"[Journal] OR '
    '"Cellular & Molecular Immunology"[Journal] OR "Cell Communication and Signaling"[Journal] OR '
    '"Journal of Hematology & Oncology"[Journal] OR "Stem Cell Research & Therapy"[Journal] OR '
    '"Scientific Reports"[Journal] OR "Microbiome"[Journal] OR '
    '"Journal of Nanobiotechnology"[Journal] OR "Cell & Bioscience"[Journal])'
)

SISTER_CFG = [
    {
        "hub_id": "arm3_cams_imb",
        "target_total_wb": 7,
        "query": f'("Institute of Medicinal Biotechnology"[Affiliation] OR "imb.pumc"[Affiliation]) AND 2018:2026[DP] AND {BROAD_JOURNALS}',
        "last_aff_kw": ["medicinal biotechnology", "imb.pumc", "imb.ac.cn"],
    },
    {
        "hub_id": "arm3_cams_ihs",
        "target_total_wb": 9,
        "query": f'("State Key Laboratory of Experimental Hematology"[Affiliation] OR "Blood Diseases Hospital"[Affiliation] OR "Institute of Hematology and Blood"[Affiliation]) AND ("Tianjin"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]) AND 2018:2026[DP] AND {BROAD_JOURNALS}',
        "last_aff_kw": ["hematology", "blood diseases", "ihb", "blood"],
    },
    {
        "hub_id": "arm3_cams_irm",
        "target_total_wb": 6,
        "query": f'("Institute of Radiation Medicine"[Affiliation] AND ("Tianjin"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "irm-cams"[Affiliation])) AND 2018:2026[DP] AND {BROAD_JOURNALS}',
        "last_aff_kw": ["radiation medicine", "irm-cams", "irm"],
    },
]


def http_get(url, timeout=22, retries=2):
    for i in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (i + 1))
                continue
            return r
        except Exception:
            time.sleep(1.0 * (i + 1))
    return None


def is_valid_magic(data):
    return len(data) >= 8 and (data[:4] == b"PK\x03\x04" or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1")


def scrape_springer_esm(doi):
    if not doi or not doi.startswith(("10.1038/", "10.1186/")):
        return []
    url = f"https://www.nature.com/articles/{doi.split('/', 1)[1]}" if doi.startswith("10.1038/") else f"https://doi.org/{doi}"
    r = http_get(url, timeout=20, retries=2)
    if not r or r.status_code != 200:
        return []
    txt = r.text
    u1 = re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip)', txt, re.I)
    u2 = ["https:" + u for u in re.findall(r'//static-content\.springer\.com/esm/[^"\'>\s]+\.(?:xlsx|xls|xlsm|zip)', txt, re.I)]
    seen, out = set(), []
    for u in u1 + u2:
        u = html_lib.unescape(u)
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def fetch_esm_files(esms, pdir):
    os.makedirs(pdir, exist_ok=True)
    saved = []
    # Prioritize MOESM xlsx/xls/zip (especially smaller Source Data files first if many)
    for eu in esms[:16]:
        fn = re.sub(r"[^\w\.\-]", "_", os.path.basename(urllib.parse.urlparse(eu).path))
        if not fn:
            continue
        dest = os.path.join(pdir, fn)
        rr = http_get(eu, timeout=28, retries=2)
        if not rr or rr.status_code != 200:
            continue
        if fn.lower().endswith(".zip") and rr.content[:4] == b"PK\x03\x04":
            with open(dest, "wb") as f:
                f.write(rr.content)
            try:
                with zipfile.ZipFile(dest, "r") as zf:
                    for nm in zf.namelist():
                        if nm.lower().endswith((".xlsx", ".xls", ".xlsm")) and "__MACOSX" not in nm:
                            b = os.path.basename(nm)
                            if not b or b.startswith("~$"):
                                continue
                            d2 = os.path.join(pdir, "unz_" + re.sub(r"[^\w\.\-]", "_", b))
                            data = zf.read(nm)
                            if is_valid_magic(data):
                                with open(d2, "wb") as f:
                                    f.write(data)
                                saved.append(d2)
            except Exception:
                pass
        elif is_valid_magic(rr.content):
            with open(dest, "wb") as f:
                f.write(rr.content)
            saved.append(dest)
    return sorted(set(saved))


def main():
    man = json.load(open(MANIFEST, encoding="utf-8"))
    excl = json.load(open(EXCL_JSON, encoding="utf-8"))
    seen_dois = set(x.lower() for x in excl.get("dois", []))
    seen_pmids = set(str(x) for x in excl.get("pmids", []))
    seen_pis = set()

    for h in man["hubs"]:
        # Purge any prior arm3_topup entries that may have matched ReferenceList DOIs
        h["papers"] = [p for p in h["papers"] if p.get("source") != "arm3_topup"]
        for p in h["papers"]:
            if p.get("doi"):
                seen_dois.add(p["doi"].lower())
            if p.get("pmid"):
                seen_pmids.add(str(p["pmid"]))
            if p.get("pi_name") and h["hub_id"].startswith(("arm2_", "arm3_")):
                seen_pis.add(re.sub(r"\s+", " ", p["pi_name"].lower()).strip())

    hub_map = {h["hub_id"]: h for h in man["hubs"]}

    for cfg in SISTER_CFG:
        hid = cfg["hub_id"]
        h = hub_map[hid]
        have_wb = sum(1 for p in h["papers"] if p.get("n_workbooks", 0) > 0)
        need = max(0, cfg["target_total_wb"] - have_wb)
        print(f"\n[{hid}] currently {have_wb}/{cfg['target_total_wb']} wb_papers; need={need}", flush=True)
        if need == 0:
            continue
        url = f"{NCBI_BASE}/esearch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "term": cfg["query"], "retmax": "250", "retmode": "json", "sort": "pub_date"})
        r = http_get(url, timeout=25)
        if not r:
            continue
        pmids = r.json().get("esearchresult", {}).get("idlist", [])
        print(f"[{hid}] PubMed esearch hits: {len(pmids)}", flush=True)
        if not pmids:
            continue

        cands = []
        hub_pis = set()
        for i in range(0, min(len(pmids), 200), 50):
            chunk = pmids[i : i + 50]
            r2 = http_get(f"{NCBI_BASE}/efetch.fcgi?db=pubmed&id={','.join(chunk)}&retmode=xml", timeout=40)
            time.sleep(0.35)
            if not r2:
                continue
            try:
                root = ET.fromstring(r2.content)
            except Exception:
                continue
            for art in root.findall(".//PubmedArticle"):
                pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
                doi, pmcid = "", ""
                for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
                    it = aid.attrib.get("IdType", "")
                    if it == "doi":
                        doi = (aid.text or "").strip().lower()
                    elif it == "pmc":
                        pmcid = (aid.text or "").strip().upper()
                if not doi or not doi.startswith(("10.1038/", "10.1186/")):
                    continue
                if pmid in seen_pmids or doi in seen_dois:
                    continue
                authors = art.findall(".//AuthorList/Author")
                if not authors:
                    continue
                last = authors[-1]
                ln = (last.findtext("LastName") or "").strip()
                fn = (last.findtext("ForeName") or "").strip()
                if not ln or len(re.sub(r"[^a-zA-Z]", "", fn)) < 2:
                    continue
                pk = re.sub(r"\s+", " ", f"{fn.lower()} {ln.lower()}").strip()
                if pk in seen_pis or pk in hub_pis:
                    continue
                last_aff = " ".join(x.text or "" for x in last.findall(".//Affiliation")).lower()
                all_aff = " ".join(x.text or "" for x in art.findall(".//Affiliation")).lower()
                chk_aff = last_aff if last_aff.strip() else all_aff
                if not any(k in chk_aff for k in cfg["last_aff_kw"]):
                    continue
                hub_pis.add(pk)
                cands.append({
                    "pmid": pmid, "pmcid": pmcid, "doi": doi,
                    "year": (art.findtext(".//Journal/JournalIssue/PubDate/Year") or "").strip(),
                    "journal": (art.findtext(".//Journal/Title") or "").strip(),
                    "title": re.sub(r"\s+", " ", (art.findtext(".//ArticleTitle") or "").strip())[:260],
                    "pi_name": f"{fn} {ln}", "pi_key": pk,
                    "author_role": f"corresponding_last ({len(authors)}/{len(authors)})",
                })

        # Sort Nature Communications / Nature-family first for high Excel Source Data rate
        def c_score(x):
            j = x["journal"].lower()
            if "nature communications" in j:
                return 0
            if j.startswith("nature "):
                return 1
            if "communications biology" in j or "signal transduction" in j:
                return 2
            if "cell discovery" in j or "bone research" in j or "leukemia" in j:
                return 3
            return 4
        cands.sort(key=c_score)
        print(f"[{hid}] Eligible distinct Nature/BMC last-PI candidates: {len(cands)}", flush=True)

        def dl_one(c):
            esms = scrape_springer_esm(c["doi"])
            if not esms:
                return None
            tag = c["pmcid"] if c["pmcid"] else re.sub(r"[^\w]", "_", c["doi"])
            pdir = os.path.join(DL_DIR, hid, tag)
            wbs = fetch_esm_files(esms, pdir)
            if not wbs:
                return None
            c["xml_path"] = ""
            c["workbooks"] = wbs
            c["n_workbooks"] = len(wbs)
            c["hub_id"] = hid
            c["source"] = "arm3_topup"
            return c

        added = 0
        idx = 0
        while added < need and idx < len(cands):
            batch = cands[idx : idx + 12]
            idx += 12
            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
                futs = [ex.submit(dl_one, c) for c in batch]
                for fut in as_completed(futs):
                    res = fut.result()
                    if res and added < need and res["doi"] not in seen_dois and res["pmid"] not in seen_pmids:
                        h["papers"].append(res)
                        seen_dois.add(res["doi"])
                        seen_pmids.add(res["pmid"])
                        seen_pis.add(res["pi_key"])
                        added += 1
                        print(f"  [+{added}/{need}] {hid} | {res['journal']} ({res['year']}) | {res['pi_name']} | {res['doi']} | wbs={res['n_workbooks']}", flush=True)
        print(f"[{hid}] NEW wb_papers added={added}, total wb_papers={have_wb + added}", flush=True)

    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=2)
    print(f"\n[DONE] Updated {MANIFEST}", flush=True)


if __name__ == "__main__":
    main()
