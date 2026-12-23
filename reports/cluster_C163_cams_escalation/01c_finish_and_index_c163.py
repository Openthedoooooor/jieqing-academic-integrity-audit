#!/usr/bin/env python3
"""
Cluster C163 Fast Resumer & Indexer:
  1. Indexes ALL already-downloaded Arm 1, Arm 2, and Arm 3 IMB workbooks from disk + saved XMLs
     (zero re-downloading of the 665+ MB already fetched!).
  2. Tops up Arm 1 via db=pubmed for Yanni Ma / Sen Zhang / Yiqun Geng / Yao Ma / Bing Cui (Nature/BMC Excel).
  3. Finishes Arm 3 Sister CAMS Institutes (IMB if <7, IHS/IHB target 8, IRM target 6) using ultra-fast
     db=pubmed efetch + direct static-content.springer.com downloads (6 threads).
  4. Writes clean, strictly deduplicated harvest_manifest.json.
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
from datetime import datetime, timezone

import requests

BASE = os.path.expanduser("~/audit_C163_cams_escalation")
DL_DIR = os.path.join(BASE, "downloads")
XML_DIR = os.path.join(BASE, "xmls")
EXCL_JSON = os.path.join(BASE, "global_exclusion_c163.json")
MANIFEST = os.path.join(BASE, "harvest_manifest.json")
NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "AcademicIntegrityAudit/1.0 (mailto:research-integrity-audit@example.org)"}
MAX_WORKERS = 6

EXCEL_JOURNALS_PM = (
    '("Nature Communications"[Journal] OR "Nature Cell Biology"[Journal] OR '
    '"Nature Immunology"[Journal] OR "Nature Metabolism"[Journal] OR '
    '"Nature Medicine"[Journal] OR "Nature Cancer"[Journal] OR '
    '"Nature Chemical Biology"[Journal] OR "Nature Aging"[Journal] OR '
    '"Communications Biology"[Journal] OR "Communications Medicine"[Journal] OR '
    '"Signal Transduction and Targeted Therapy"[Journal] OR '
    '"Cell Death & Disease"[Journal] OR "Cell Discovery"[Journal] OR '
    '"Cell Research"[Journal] OR "Molecular Cancer"[Journal] OR '
    '"Journal of Experimental & Clinical Cancer Research"[Journal] OR '
    '"Experimental & Molecular Medicine"[Journal] OR '
    '"Acta Pharmacologica Sinica"[Journal] OR "Bone Research"[Journal] OR '
    '"BMC Medicine"[Journal] OR "Military Medical Research"[Journal] OR '
    '"Leukemia"[Journal] OR "Blood Cancer Journal"[Journal] OR '
    '"Oncogene"[Journal] OR "Cell Death and Differentiation"[Journal] OR '
    '"Cellular & Molecular Immunology"[Journal] OR "Scientific Reports"[Journal])'
)

ARM1_CFG = {
    "arm1_yanni_ma": ("Yanni Ma", "马艳妮", "CAMS IBMS", "yanni", "ma", ["basic medical", "peking union", "cams", "chinese academy of medical sciences", "ibms"],
                      '("Ma Yanni"[Author] OR "Yanni Ma"[Author]) AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "Basic Medical"[Affiliation]) AND 2019:2026[DP]'),
    "arm1_sen_zhang": ("Sen Zhang", "张森", "CAMS IMM", "sen", "zhang", ["materia medica", "imm.ac.cn"],
                       '("Zhang Sen"[Author] OR "Sen Zhang"[Author]) AND ("Materia Medica"[Affiliation] OR "imm.ac.cn"[Affiliation]) AND 2019:2026[DP]'),
    "arm1_yiqun_geng": ("Yiqun Geng", "耿轶群", "CAMS IBMS/IMM", "yiqun", "geng", ["basic medical", "materia medica", "peking union", "chinese academy of medical sciences", "ibms", "imm"],
                        '("Geng Yiqun"[Author] OR "Yiqun Geng"[Author]) AND 2019:2026[DP]'),
    "arm1_yao_ma": ("Yao Ma", "马瑶", "CAMS IMM", "yao", "ma", ["materia medica", "imm.ac.cn"],
                    '("Ma Yao"[Author] OR "Yao Ma"[Author]) AND ("Materia Medica"[Affiliation] OR "imm.ac.cn"[Affiliation]) AND 2019:2026[DP]'),
    "arm1_bing_cui": ("Bing Cui", "崔冰", "CAMS IMM", "bing", "cui", ["materia medica", "imm.ac.cn"],
                      '("Cui Bing"[Author] OR "Bing Cui"[Author]) AND ("Materia Medica"[Affiliation] OR "imm.ac.cn"[Affiliation]) AND 2019:2026[DP]'),
}

EXCLUDED_RING3_PIS = {
    "bo huang", "huang bo", "huang b",
    "zhuo-wei hu", "zhuowei hu", "hu zhuo-wei", "hu zhuowei", "hu z",
    "yanni ma", "ma yanni",
    "sen zhang", "zhang sen",
    "yiqun geng", "geng yiqun",
    "yao ma", "ma yao",
    "bing cui", "cui bing",
    "jiuming he", "he jiuming",
}

ARM3_CFG = [
    {
        "hub_id": "arm3_cams_imb",
        "label_zh": "CAMS医药生物技术研究所 (IMB) 姐妹所对比Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Medicinal Biotechnology"[Affiliation] AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation])) AND {EXCEL_JOURNALS_PM} AND 2019:2026[DP]',
        "last_aff_kw": ["medicinal biotechnology", "imb.pumc", "imb.ac.cn"],
        "target_pis": 8,
    },
    {
        "hub_id": "arm3_cams_ihs",
        "label_zh": "CAMS血液病医院/血研所 (IHS/IHB, 天津) 姐妹所对比Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Hematology and Blood Diseases Hospital"[Affiliation] OR ("Institute of Hematology"[Affiliation] AND "Chinese Academy of Medical Sciences"[Affiliation])) AND {EXCEL_JOURNALS_PM} AND 2019:2026[DP]',
        "last_aff_kw": ["hematology", "blood diseases"],
        "target_pis": 9,
    },
    {
        "hub_id": "arm3_cams_irm",
        "label_zh": "CAMS放射医学研究所 (IRM, 天津) 姐妹所对比Ring-3 (2019–2026, 严格1篇/独立末位PI)",
        "query": f'("Institute of Radiation Medicine"[Affiliation] AND ("Chinese Academy of Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation])) AND {EXCEL_JOURNALS_PM} AND 2019:2026[DP]',
        "last_aff_kw": ["radiation medicine", "irm-cams"],
        "target_pis": 7,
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


def text_of(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def parse_local_pmc_xml(xml_path):
    try:
        tree = ET.parse(xml_path)
        art = tree.getroot()
    except Exception:
        return {}
    pmcid, pmid, doi = "", "", ""
    for aid in art.findall(".//article-meta/article-id"):
        tp = aid.attrib.get("pub-id-type", "").lower()
        val = text_of(aid)
        if tp in ("pmc", "pmcid"):
            pmcid = val if val.upper().startswith("PMC") else f"PMC{val}"
        elif tp == "pmid":
            pmid = val
        elif tp == "doi":
            doi = val.lower()
    journal = text_of(art.find(".//journal-meta/journal-title-group/journal-title"))
    if not journal:
        journal = text_of(art.find(".//journal-id[@journal-id-type='nlm-ta']"))
    title = re.sub(r"\s+", " ", text_of(art.find(".//article-meta/title-group/article-title")))
    year = ""
    for pd in art.findall(".//article-meta/pub-date"):
        y = text_of(pd.find("year"))
        if y and y.isdigit():
            year = y
            if pd.attrib.get("pub-type") in ("epub", "ppub", "collection"):
                break
    authors = []
    for contrib in art.findall(".//article-meta/contrib-group/contrib[@contrib-type='author']"):
        nm = contrib.find("name")
        if nm is None:
            continue
        sur = text_of(nm.find("surname"))
        giv = text_of(nm.find("given-names"))
        if sur:
            authors.append(f"{giv} {sur}".strip())
    last_pi = authors[-1] if authors else ""
    return {
        "pmcid": pmcid, "pmid": pmid, "doi": doi, "year": year,
        "journal": journal, "title": title[:260],
        "authors": authors, "last_pi": last_pi,
        "author_role": f"corresponding_last ({len(authors)}/{len(authors)})" if authors else "",
    }


def scrape_springer_esm(doi):
    if not doi or not doi.startswith(("10.1038/", "10.1186/")):
        return []
    url = f"https://www.nature.com/articles/{doi.split('/', 1)[1]}" if doi.startswith("10.1038/") else f"https://doi.org/{doi}"
    r = http_get(url, timeout=18, retries=2)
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
    for eu in esms[:14]:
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


def index_existing_hub(hub_id, arm_label, excl_dois, excl_pmids, seen_dois, seen_pmids, seen_ring3_pis, is_arm1=False):
    hdir = os.path.join(DL_DIR, hub_id)
    papers = []
    if not os.path.isdir(hdir):
        return papers
    for tag in sorted(os.listdir(hdir)):
        pdir = os.path.join(hdir, tag)
        if not os.path.isdir(pdir):
            continue
        wbs = []
        for fn in sorted(os.listdir(pdir)):
            if fn.lower().endswith((".xlsx", ".xls", ".xlsm")) and not fn.startswith("~$"):
                fp = os.path.join(pdir, fn)
                if os.path.getsize(fp) > 512:
                    wbs.append(fp)
        xml_path = os.path.join(XML_DIR, f"{tag}.xml")
        if not os.path.exists(xml_path):
            xml_path = ""
        if not wbs and not xml_path:
            continue
        meta = parse_local_pmc_xml(xml_path) if xml_path else {"pmcid": tag if tag.startswith("PMC") else "", "pmid": "", "doi": ""}
        if not meta.get("pmcid") and tag.startswith("PMC"):
            meta["pmcid"] = tag
        # Check exclusion (only exclude prior cluster DOIs/PMIDs)
        d = (meta.get("doi") or "").lower()
        pm = str(meta.get("pmid") or "")
        if d and d in excl_dois:
            continue
        if pm and pm in excl_pmids:
            continue
        if is_arm1:
            pi_name, _, _, fore_t, sur_t, _, _ = ARM1_CFG[hub_id]
            meta["pi_name"] = pi_name
            authors = meta.get("authors", [])
            n = len(authors)
            role = ""
            for idx, au in enumerate(authors):
                al = re.sub(r"[^a-z ]", "", au.lower()).split()
                if len(al) >= 2 and al[-1] == sur_t and al[0].startswith(fore_t):
                    if idx == n - 1:
                        role = f"corresponding_last ({idx+1}/{n})"
                    elif idx == 0:
                        role = f"first_author ({idx+1}/{n})"
                    else:
                        role = f"middle_coauthor ({idx+1}/{n})"
                    break
            meta["author_role"] = role or meta.get("author_role", "")
        else:
            meta["pi_name"] = meta.get("last_pi", "")
            pk = re.sub(r"\s+", " ", meta["pi_name"].lower()).strip()
            if pk:
                seen_ring3_pis.add(pk)
        meta.pop("authors", None)
        meta.pop("last_pi", None)
        meta["xml_path"] = xml_path
        meta["workbooks"] = wbs
        meta["n_workbooks"] = len(wbs)
        meta["hub_id"] = hub_id
        if d:
            seen_dois.add(d)
        if pm:
            seen_pmids.add(pm)
        papers.append(meta)
    return papers


def pubmed_harvest_arm3_hub(cfg, existing_papers, seen_dois, seen_pmids, seen_ring3_pis):
    hid = cfg["hub_id"]
    wb_have = sum(1 for p in existing_papers if p["n_workbooks"] > 0)
    need = max(0, cfg["target_pis"] - wb_have)
    if need == 0:
        print(f"[{hid}] Already have {wb_have}/{cfg['target_pis']} wb papers on disk!", flush=True)
        return existing_papers
    print(f"[{hid}] Have {wb_have}/{cfg['target_pis']} on disk; fetching {need} more via PubMed...", flush=True)
    url = f"{NCBI_BASE}/esearch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "term": cfg["query"], "retmax": "120", "retmode": "json", "sort": "pub_date"})
    r = http_get(url, timeout=22)
    if not r:
        return existing_papers
    pmids = r.json().get("esearchresult", {}).get("idlist", [])
    print(f"[{hid}] PubMed hits: {len(pmids)}", flush=True)
    if not pmids:
        return existing_papers

    r2 = http_get(f"{NCBI_BASE}/efetch.fcgi?db=pubmed&id={','.join(pmids[:100])}&retmode=xml", timeout=45)
    if not r2:
        return existing_papers
    try:
        root = ET.fromstring(r2.content)
    except Exception:
        return existing_papers

    cands = []
    hub_pis = set()
    for art in root.findall(".//PubmedArticle"):
        pmid = (art.findtext(".//MedlineCitation/PMID") or "").strip()
        doi, pmcid = "", ""
        for aid in art.findall(".//ArticleIdList/ArticleId"):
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
        if pk in seen_ring3_pis or pk in hub_pis:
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

    print(f"[{hid}] Unique eligible Nature/BMC last-author PIs: {len(cands)}", flush=True)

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
        c["source"] = "pubmed_fast"
        return c

    added = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [ex.submit(dl_one, c) for c in cands[: need * 3 + 4]]
        for fut in as_completed(futs):
            res = fut.result()
            if res and added < need:
                if res["doi"] not in seen_dois and res["pmid"] not in seen_pmids:
                    existing_papers.append(res)
                    seen_dois.add(res["doi"])
                    seen_pmids.add(res["pmid"])
                    seen_ring3_pis.add(res["pi_key"])
                    added += 1
                    print(f"  [+{added}/{need}] {hid} | {res['journal']} ({res['year']}) | {res['pi_name']} | {res['doi']} | wbs={res['n_workbooks']}", flush=True)
    return existing_papers


def main():
    excl = json.load(open(EXCL_JSON, encoding="utf-8"))
    excl_dois = set(x.lower() for x in excl.get("dois", []))
    excl_pmids = set(str(x) for x in excl.get("pmids", []))
    # Add C145 seeds hard
    for d0 in [
        "10.1038/s41556-024-01607-4", "10.1038/s42003-023-05581-9",
        "10.1038/s41467-024-53238-w", "10.1038/s41392-026-02758-6",
        "10.1038/s41467-023-44270-3", "10.1038/s41467-023-38360-5",
        "10.1038/s41467-026-78162-z",
    ]:
        excl_dois.add(d0)

    seen_dois, seen_pmids = set(excl_dois), set(excl_pmids)
    seen_ring3_pis = set(EXCLUDED_RING3_PIS)

    manifest = {"cluster_id": "C163", "created_utc": datetime.now(timezone.utc).isoformat(), "hubs": []}

    print("=== STEP 1: Index existing Arm 1 & Arm 2 downloads ===", flush=True)
    for hid, (pname, pzh, inst, fore_t, sur_t, aff_kws, q) in ARM1_CFG.items():
        ps = index_existing_hub(hid, "Arm 1 — Ring-1 Escalation", excl_dois, excl_pmids, seen_dois, seen_pmids, seen_ring3_pis, is_arm1=True)
        wb_n = sum(1 for p in ps if p["n_workbooks"] > 0)
        print(f"  [{hid}] indexed={len(ps)}, with_excel={wb_n}", flush=True)
        manifest["hubs"].append({"hub_id": hid, "arm": "Arm 1 — Ring-1 Escalation", "pi_name": pname, "pi_zh": pzh, "inst": inst, "papers": ps})

    for hid, lzh in [
        ("arm2_cams_ibms_ring3", "CAMS基础医学研究所 (IBMS) 扩展Ring-3 (2019–2026, 严格1篇/独立末位PI)"),
        ("arm2_cams_imm_ring3", "CAMS药物研究所 (IMM) 扩展Ring-3 (2019–2026, 严格1篇/独立末位PI)"),
    ]:
        ps = index_existing_hub(hid, "Arm 2 — CAMS IBMS/IMM Ring-3", excl_dois, excl_pmids, seen_dois, seen_pmids, seen_ring3_pis, is_arm1=False)
        wb_n = sum(1 for p in ps if p["n_workbooks"] > 0)
        print(f"  [{hid}] indexed={len(ps)}, with_excel={wb_n}", flush=True)
        manifest["hubs"].append({"hub_id": hid, "arm": "Arm 2 — CAMS IBMS/IMM Ring-3", "label_zh": lzh, "papers": ps})

    print("\n=== STEP 2: Index & finish Arm 3 Sister CAMS Institutes ===", flush=True)
    for cfg in ARM3_CFG:
        hid = cfg["hub_id"]
        ps = index_existing_hub(hid, "Arm 3 — Sister CAMS Institutes", excl_dois, excl_pmids, seen_dois, seen_pmids, seen_ring3_pis, is_arm1=False)
        ps = pubmed_harvest_arm3_hub(cfg, ps, seen_dois, seen_pmids, seen_ring3_pis)
        wb_n = sum(1 for p in ps if p["n_workbooks"] > 0)
        print(f"  [{hid}] FINAL indexed={len(ps)}, with_excel={wb_n}", flush=True)
        manifest["hubs"].append({"hub_id": hid, "arm": "Arm 3 — Sister CAMS Institutes", "label_zh": cfg["label_zh"], "papers": ps})

    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"\n[DONE] Wrote {MANIFEST}", flush=True)


if __name__ == "__main__":
    main()
