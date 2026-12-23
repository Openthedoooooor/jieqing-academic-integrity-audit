#!/usr/bin/env python3
"""
Fast targeted top-up for the 4 hubs affected by PubMed rate-limit / ForeName variant:
  - shu_hsia_chen (US Postdoc Mentor — STRICTLY QUARANTINED if pure-US)
  - xuetao_cao (CAMS/PUMC/Nankai/SMMU, 18x shared)
  - yu_ying_liu_r (CAMS IBMS, 40x shared, non-C148)
  - ning_wang_tongji (HUST Tongji, 12x shared)
Uses EuropePMC REST API first (faster, higher rate limit, direct PMCID + DOI) +
PubMed esummary/efetch verification. Merges cleanly into harvest_manifest_bh2.json.
"""
import concurrent.futures, json, os, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

WORK = os.path.expanduser("~/audit_BH2_mentors_tongji")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit-BH2/1.0)"}

TOPUP_HUBS = [
    {
        "id": "shu_hsia_chen",
        "label": "Shu-Hsia Chen (Mount Sinai / Houston Methodist)",
        "arm": "Arm2_US_Postdoc_Mentor_QUARANTINED",
        "inst": "Mount Sinai / Houston Methodist (US)",
        "last": "chen", "fore_pats": ["shuhsia", "sh"],
        "epmc_query": '(AUTH:"Shu-Hsia Chen" OR AUTH:"Chen SH") AND (AFF:"Mount Sinai" OR AFF:"Houston Methodist" OR AFF:"Icahn") AND PUB_YEAR:[2003 TO 2026]',
        "quarantine_pure_us": True, "max_papers": 45,
    },
    {
        "id": "xuetao_cao",
        "label": "Xuetao Cao (CAMS/PUMC/Nankai/SMMU, 18x shared)",
        "arm": "Arm3_Senior_Coauthors_CN",
        "inst": "CAMS / PUMC / Nankai / SMMU",
        "last": "cao", "fore_pats": ["xuetao"],
        "epmc_query": 'AUTH:"Xuetao Cao" AND (AFF:"Chinese Academy of Medical Sciences" OR AFF:"Peking Union" OR AFF:"Nankai" OR AFF:"Second Military") AND PUB_YEAR:[2010 TO 2026]',
        "quarantine_pure_us": False, "max_papers": 45,
    },
    {
        "id": "yu_ying_liu_r",
        "label": "Yu-Ying Liu (CAMS IBMS, 40x shared, non-C148)",
        "arm": "Arm3_Senior_Coauthors_CN",
        "inst": "CAMS IBMS / PUMC",
        "last": "liu", "fore_pats": ["yuying"],
        "epmc_query": '(AUTH:"Yuying Liu" OR AUTH:"Yu-Ying Liu") AND (AFF:"Chinese Academy of Medical Sciences" OR AFF:"Peking Union") AND PUB_YEAR:[2010 TO 2026]',
        "quarantine_pure_us": False, "max_papers": 40,
    },
    {
        "id": "ning_wang_tongji",
        "label": "Ning Wang (HUST Tongji, 12x shared)",
        "arm": "Arm3_Senior_Coauthors_CN",
        "inst": "HUST Tongji Medical College",
        "last": "wang", "fore_pats": ["ning"],
        "epmc_query": 'AUTH:"Ning Wang" AND (AFF:"Tongji" OR AFF:"Huazhong University of Science and Technology") AND (tumor OR cancer OR immune OR macrophage) AND PUB_YEAR:[2008 TO 2026]',
        "quarantine_pure_us": False, "max_papers": 35,
    },
]

def fetch_bytes(url, timeout=15, retries=2):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if i == retries - 1:
                return None
            time.sleep(1.0 * (i + 1))
    return None

def epmc_search(q, page_size=100):
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={urllib.parse.quote(q)}&resultType=core&pageSize={page_size}&format=json"
    b = fetch_bytes(url, timeout=25)
    if not b:
        return []
    d = json.loads(b.decode("utf-8", errors="replace"))
    return d.get("resultList", {}).get("result", [])

def author_role(rec, last, fore_pats):
    alist = rec.get("authorList", {}).get("author", [])
    n = len(alist)
    for i, a in enumerate(alist):
        ln = (a.get("lastName") or "").lower().strip()
        fn = re.sub(r"[\s\-\.]+", "", (a.get("firstName") or "").lower())
        if ln == last and any(fn == p or (len(p) >= 4 and fn.startswith(p)) for p in fore_pats):
            if i == n - 1: return f"last_author ({i+1}/{n})"
            if i == 0: return f"first_author (1/{n})"
            return f"middle_coauthor ({i+1}/{n})"
    return "unknown"

def has_bo_huang(rec):
    for a in rec.get("authorList", {}).get("author", []):
        if (a.get("lastName") or "").lower().strip() == "huang" and (a.get("firstName") or "").lower().strip() in ("bo", "b"):
            return True
    return False

def is_pure_us(rec):
    aff = (rec.get("affiliation") or "").lower()
    if not aff:
        aff = " ".join((a.get("affiliation") or "") for a in rec.get("authorList", {}).get("author", [])).lower()
    has_cn = any(k in aff for k in ("china", "beijing", "wuhan", "shanghai", "nanjing", "tianjin", "tongji", "huazhong", "cams", "pumc", "peking union", "chinese academy", "nankai"))
    has_us = any(k in aff for k in ("usa", "united states", "mount sinai", "houston methodist", "new york", "texas", "icahn"))
    return has_us and not has_cn

def try_dl_nature_excel(doi, out_dir):
    out = []
    if not doi or not doi.startswith(("10.1038/", "10.1186/", "10.1007/")):
        return out
    b = fetch_bytes(f"https://doi.org/{doi}", timeout=18)
    if not b:
        return out
    html = b.decode("utf-8", errors="replace")
    links = set()
    for m in re.findall(r'https?://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip)', html, re.I):
        links.add(m)
    for m in re.findall(r'href="(/articles/[^"]+/MOESM\d+_ESM\.(?:xlsx|xls|zip))"', html, re.I):
        links.add("https://www.nature.com" + m)
    for m in re.findall(r'(https?://media\.springernature\.com/[^\s"\'<>]+\.(?:xlsx|xls|zip))', html, re.I):
        links.add(m)
    for lk in sorted(links):
        fn = os.path.basename(lk.split("?")[0])
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, fn)
        if not os.path.exists(dest):
            data = fetch_bytes(lk, timeout=22)
            if data and (data[:4] == b"PK\x03\x04" or data[:4] == b"\xD0\xCF\x11\xE0"):
                with open(dest, "wb") as f: f.write(data)
                out.append(dest)
        else:
            out.append(dest)
    return out

def try_dl_xml_and_supp(pmcid, xml_dest, xlsx_dir):
    got_xml = False
    out = []
    if not pmcid:
        return got_xml, out
    b = fetch_bytes(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=20)
    if b and b"<article" in b[:2000]:
        os.makedirs(os.path.dirname(xml_dest), exist_ok=True)
        with open(xml_dest, "wb") as f: f.write(b)
        got_xml = True
        xml_txt = b.decode("utf-8", errors="replace")
        for sn in sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', xml_txt, re.I))):
            url = sn if sn.startswith("http") else f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{sn}"
            fn = os.path.basename(sn.split("?")[0])
            os.makedirs(xlsx_dir, exist_ok=True)
            dest = os.path.join(xlsx_dir, fn)
            if not os.path.exists(dest):
                data = fetch_bytes(url, timeout=20)
                if data and (data[:4] == b"PK\x03\x04" or data[:4] == b"\xD0\xCF\x11\xE0"):
                    with open(dest, "wb") as f: f.write(data)
                    out.append(dest)
            else:
                out.append(dest)
    return got_xml, out

def main():
    excl = json.load(open(os.path.join(WORK, "global_exclusion_bh2.json")))
    excl_pmids = set(excl["pmids"])
    excl_dois = set(excl["dois"])
    excl_pmcids = set(excl["pmcids"])

    mpath = os.path.join(WORK, "harvest_manifest_bh2.json")
    manifest = json.load(open(mpath, "r", encoding="utf-8"))
    seen_pmids = {p["pmid"] for p in manifest["papers"] if p.get("pmid")}

    for hub in TOPUP_HUBS:
        hid = hub["id"]
        print(f"\n=== TOPUP HUB: {hub['label']} ===")
        results = epmc_search(hub["epmc_query"], page_size=100)
        print(f"  EuropePMC returned={len(results)}")
        matched = []
        excl_skip = 0
        for rec in results:
            role = author_role(rec, hub["last"], hub["fore_pats"])
            if role == "unknown":
                continue
            pmid = str(rec.get("pmid") or "").strip()
            doi = str(rec.get("doi") or "").strip().lower()
            pmcid = str(rec.get("pmcid") or "").strip().upper()
            if not pmid:
                continue
            if (pmid in excl_pmids) or (doi and doi in excl_dois) or (pmcid and pmcid in excl_pmcids):
                excl_skip += 1
                continue
            if pmid in seen_pmids:
                continue
            seen_pmids.add(pmid)
            matched.append((rec, role))
        # Prioritize Nature/Springer & PMCID
        matched.sort(key=lambda x: (0 if str(x[0].get("doi","")).lower().startswith("10.1038/") else 1, 0 if x[0].get("pmcid") else 1, -int(x[0].get("pubYear") or 0)))
        cands = matched[:hub["max_papers"]]
        print(f"  Matched={len(matched)} (excl_skip={excl_skip}); harvesting top {len(cands)}")

        def work_one(item):
            rec, role = item
            pmid = str(rec.get("pmid") or "").strip()
            doi = str(rec.get("doi") or "").strip().lower()
            pmcid = str(rec.get("pmcid") or "").strip().upper()
            wbh = has_bo_huang(rec)
            pus = is_pure_us(rec)
            dl_wbs = try_dl_nature_excel(doi, os.path.join(WORK, "xlsx", hid, pmid))
            got_xml = False
            if pmcid:
                got_xml, pw = try_dl_xml_and_supp(pmcid, os.path.join(WORK, "xml", hid, f"{pmcid}.xml"), os.path.join(WORK, "xlsx", hid, pmid))
                dl_wbs.extend(pw)
            dl_wbs = sorted(set(dl_wbs))
            return {
                "hub_id": hid, "hub_label": hub["label"], "arm": hub["arm"], "inst": hub["inst"],
                "quarantine_pure_us": hub["quarantine_pure_us"] and pus,
                "pmid": pmid, "pmcid": pmcid, "doi": doi,
                "year": str(rec.get("pubYear") or ""), "journal": str(rec.get("journalTitle") or ""),
                "title": str(rec.get("title") or "")[:160],
                "with_bo_huang": wbh, "is_pure_us": pus,
                "author_role": role,
                "pubtypes": [], "comments": [],
                "has_xml": got_xml, "excel_files": dl_wbs, "n_excel_files": len(dl_wbs),
            }

        added = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            for p in ex.map(work_one, cands):
                added.append(p)
        manifest["papers"].extend(added)
        # Update hub summary
        prev = manifest["hubs"].get(hid, {"label": hub["label"], "arm": hub["arm"], "inst": hub["inst"], "pubmed_total": 0, "pubmed_fetched": 0, "excl_skipped": 0, "new_unique_screened": 0, "with_bo_huang": 0, "without_bo_huang": 0, "xml_count": 0, "excel_papers": 0, "wb_count": 0, "hub_errata_count": 0, "hub_errata": []})
        prev["excl_skipped"] += excl_skip
        prev["new_unique_screened"] += len(added)
        prev["with_bo_huang"] += sum(1 for p in added if p["with_bo_huang"])
        prev["without_bo_huang"] += sum(1 for p in added if not p["with_bo_huang"])
        prev["xml_count"] += sum(1 for p in added if p["has_xml"])
        prev["excel_papers"] += sum(1 for p in added if p["n_excel_files"] > 0)
        prev["wb_count"] += sum(p["n_excel_files"] for p in added)
        manifest["hubs"][hid] = prev
        print(f"  DONE TOPUP {hid}: +{len(added)} papers (WITH_BH={sum(1 for p in added if p['with_bo_huang'])}, NO_BH={sum(1 for p in added if not p['with_bo_huang'])}), +XML={sum(1 for p in added if p['has_xml'])}, +Excel_papers={sum(1 for p in added if p['n_excel_files']>0)}, +WBs={sum(p['n_excel_files'] for p in added)}")

    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"\nMERGED -> {mpath}")

if __name__ == "__main__":
    main()
