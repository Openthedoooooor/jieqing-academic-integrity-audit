#!/usr/bin/env python3
"""
Cluster C160 Harvester (Runs on R2, max 6 threads).
Uses batched NCBI E-utilities (esearch/efetch db=pmc) with polite backoff
+ direct Springer-Nature / BMC / PLOS OA links (NO EuropePMC 503s).
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/audit_C160")
DL_DIR = os.path.join(BASE, "downloads")
XML_DIR = os.path.join(BASE, "xml")
os.makedirs(DL_DIR, exist_ok=True)
os.makedirs(XML_DIR, exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityAudit/2.0 (mailto:research-audit@example.org)"}
NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

def http_get(url, timeout=30, retries=3, backoff=1.2):
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (404, 403, 410):
                return None
            time.sleep(backoff * (2 ** attempt))
        except Exception as e:
            last_err = e
            time.sleep(backoff * (2 ** attempt))
    return None

def esearch_pmc(term, retmax=200):
    params = urllib.parse.urlencode({
        "db": "pmc",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub+date",
    })
    raw = http_get(NCBI_BASE + "esearch.fcgi?" + params, timeout=25)
    if not raw:
        return []
    try:
        j = json.loads(raw.decode("utf-8", "ignore"))
        return [f"PMC{x}" if not str(x).startswith("PMC") else str(x) for x in j.get("esearchresult", {}).get("idlist", [])]
    except Exception:
        return []

def efetch_pmc_batch(pmcids):
    """Fetch full JATS XML for a batch of PMCIDs (max 15 per batch)."""
    if not pmcids:
        return {}
    clean_ids = [p.replace("PMC", "") for p in pmcids]
    params = urllib.parse.urlencode({
        "db": "pmc",
        "id": ",".join(clean_ids),
        "retmode": "xml",
    })
    raw = http_get(NCBI_BASE + "efetch.fcgi?" + params, timeout=60)
    if not raw:
        return {}
    out = {}
    try:
        root = ET.fromstring(raw)
        for art in root.findall(".//article"):
            pmcid = ""
            for aid in art.findall(".//article-meta/article-id"):
                if aid.get("pub-id-type") in ("pmc", "pmcid"):
                    val = (aid.text or "").strip()
                    if val:
                        pmcid = val if val.upper().startswith("PMC") else f"PMC{val}"
                        break
            if pmcid:
                out[pmcid] = ET.tostring(art, encoding="unicode")
    except Exception:
        pass
    return out

def parse_jats_meta(xml_str, fallback_pmcid=""):
    meta = {
        "pmcid": fallback_pmcid,
        "pmid": "",
        "doi": "",
        "title": "",
        "journal": "",
        "year": "",
        "last_author": "",
        "last_aff": "",
        "all_authors": [],
        "all_affs": [],
        "sup_links": [],
        "corr_authors": [],
    }
    try:
        art = ET.fromstring(xml_str)
    except Exception:
        return meta

    for aid in art.findall(".//article-meta/article-id"):
        t = aid.get("pub-id-type")
        val = (aid.text or "").strip()
        if t == "pmid" and val.isdigit():
            meta["pmid"] = val
        elif t == "doi" and val:
            meta["doi"] = val.lower().rstrip(".")
        elif t in ("pmc", "pmcid") and val:
            meta["pmcid"] = val if val.upper().startswith("PMC") else f"PMC{val}"

    jt = art.find(".//journal-title")
    if jt is not None:
        meta["journal"] = "".join(jt.itertext()).strip()
    at = art.find(".//article-title")
    if at is not None:
        meta["title"] = re.sub(r"\s+", " ", "".join(at.itertext())).strip()

    for pd in art.findall(".//article-meta/pub-date"):
        y = pd.find("year")
        if y is not None and (y.text or "").strip().isdigit():
            meta["year"] = (y.text or "").strip()
            if pd.get("pub-type") in ("epub", "collection", "ppub"):
                break

    aff_map = {}
    for aff in art.findall(".//article-meta//aff"):
        aid = aff.get("id", "")
        txt = re.sub(r"\s+", " ", "".join(aff.itertext())).strip()
        if aid:
            aff_map[aid] = txt
        if txt:
            meta["all_affs"].append(txt)

    authors = []
    for c in art.findall(".//contrib-group/contrib[@contrib-type='author']"):
        sn = c.find(".//surname")
        gn = c.find(".//given-names")
        snt = (sn.text or "").strip() if sn is not None else ""
        gnt = (gn.text or "").strip() if gn is not None else ""
        full = f"{gnt} {snt}".strip()
        if not full:
            continue
        c_affs = []
        for xr in c.findall("xref[@ref-type='aff']"):
            rid = xr.get("rid", "")
            for part in rid.split():
                if part in aff_map:
                    c_affs.append(aff_map[part])
        if not c_affs:
            for aff in c.findall("aff"):
                c_affs.append(re.sub(r"\s+", " ", "".join(aff.itertext())).strip())
        is_corr = c.get("corresp") == "yes" or any(xr.get("ref-type") == "corresp" for xr in c.findall("xref"))
        authors.append({"name": full, "surname": snt, "given": gnt, "affs": c_affs, "corresp": is_corr})
        if is_corr:
            meta["corr_authors"].append(full)

    meta["all_authors"] = authors
    if authors:
        meta["last_author"] = authors[-1]["name"]
        meta["last_aff"] = " | ".join(authors[-1]["affs"]) if authors[-1]["affs"] else " | ".join(meta["all_affs"][-2:])

    # Collect supplementary file links from XML
    xlink_ns = "{http://www.w3.org/1999/xlink}href"
    seen_href = set()
    for el in art.findall(".//supplementary-material") + art.findall(".//media"):
        href = el.get(xlink_ns, "").strip()
        if not href:
            for sub in el.findall(".//media"):
                href = sub.get(xlink_ns, "").strip()
                if href:
                    break
        if href and href not in seen_href:
            seen_href.add(href)
            if re.search(r"\.(xlsx?|zip|rar|7z|csv|docx?)($|\?)", href, re.I):
                label = "".join(el.itertext())[:120].replace("\n", " ").strip()
                meta["sup_links"].append({"href": href, "label": label})
    return meta

def build_download_urls(meta, href):
    urls = []
    if href.startswith("http"):
        urls.append(href)
        return urls
    pmcid = meta["pmcid"]
    doi = meta["doi"]
    # Direct Springer-Nature / BMC CDN for MOESM files!
    if "moesm" in href.lower() and doi:
        m = re.match(r"10\.(1038|1186|1007)/([^/]+)$", doi)
        if m:
            prefix, suffix = m.group(1), m.group(2)
            # e.g. s41467-024-49511-7 -> 41467_2024_49511
            sm = re.match(r"s(\d+)-(\d+)-(\d+)-", suffix)
            if sm:
                jcode, yr, artid = sm.group(1), sm.group(2), sm.group(3).lstrip("0")
                urls.append(f"https://static-content.springer.com/esm/art%3A10.{prefix}%2F{suffix}/MediaObjects/{href}")
    # Direct PMC web instance URL
    if pmcid:
        urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid}/bin/{href}")
        urls.append(f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{href}")
    return urls

def is_valid_binary(data, filename):
    if not data or len(data) < 200:
        return False
    # Reject HTML error pages masquerading as xlsx/zip
    head = data[:64].lstrip().lower()
    if head.startswith(b"<!doctype") or head.startswith(b"<html") or head.startswith(b"<?xml"):
        return False
    ext = os.path.splitext(filename)[1].lower()
    if ext in (".xlsx", ".zip", ".docx"):
        return data[:4] == b"PK\x03\x04"
    if ext == ".xls":
        return data[:4] == b"\xd0\xcf\x11\xe0"
    if ext == ".rar":
        return data[:4] == b"Rar!"
    if ext == ".7z":
        return data[:6] == b"7z\xbc\xaf\x27\x1c"
    return True

def download_sup_file(task):
    hub_id, pmcid, meta, sup = task
    href = sup["href"]
    safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(href.split("?")[0]))
    if not safe_name:
        return None
    out_dir = os.path.join(DL_DIR, hub_id, pmcid)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, safe_name)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 200:
        return {"path": out_path, "size": os.path.getsize(out_path), "cached": True}

    urls = build_download_urls(meta, href)
    for u in urls:
        data = http_get(u, timeout=35, retries=2, backoff=1.0)
        if data and is_valid_binary(data, safe_name):
            with open(out_path, "wb") as f:
                f.write(data)
            return {"path": out_path, "size": len(data), "url": u, "cached": False}
    return None

def author_matches(meta, surname, given_keywords, aff_keywords):
    """Strict disambiguation: multi-char given name + institution keyword."""
    all_aff_text = " ".join(meta["all_affs"]).lower()
    for au in meta["all_authors"]:
        sn = au["surname"].lower()
        gn = au["given"].lower()
        if sn != surname.lower():
            continue
        if not any(gk in gn for gk in given_keywords):
            continue
        au_aff = " ".join(au["affs"]).lower() or all_aff_text
        if any(ak in au_aff for ak in aff_keywords):
            role = "last_or_corr" if (au["name"] == meta["last_author"] or au["corresp"]) else "coauthor"
            return True, role, au["name"]
    return False, "", ""

def norm_pi(name):
    return re.sub(r"[^a-z]", "", (name or "").lower())

def main():
    excl = json.load(open(os.path.join(BASE, "c160_exclusion.json")))
    excl_pmids = set(excl["pmids"])
    excl_pmcids = set(excl["pmcids"])
    excl_dois = set(excl["dois"])
    print(f"Loaded exclusion set: {len(excl_pmids)} pmids, {len(excl_pmcids)} pmcids, {len(excl_dois)} dois")

    # Arm 1: Serial Hubs
    arm1_specs = [
        {
            "hub_id": "A1_BoHuang_CAMS",
            "query": '("Huang B"[Author] OR "Bo Huang"[Author]) AND ("Institute of Basic Medical Sciences"[Affiliation] OR "Peking Union Medical College"[Affiliation] OR "Chinese Academy of Medical Sciences"[Affiliation]) AND 2015:2026[dp] AND open access[filter]',
            "retmax": 120,
            "match": ("huang", ["bo"], ["basic medical sciences", "peking union", "chinese academy of medical sciences", "ibms", "cams", "pumc"]),
        },
        {
            "hub_id": "A1_HuoYan_JSU",
            "query": '(("Pengwei Huo"[Author] OR "Huo P"[Author] OR "Yan Yan"[Author]) AND "Jiangsu University"[Affiliation]) AND 2018:2026[dp] AND open access[filter]',
            "retmax": 120,
            "match_any": [
                ("huo", ["pengwei"], ["jiangsu university"]),
                ("yan", ["yan"], ["jiangsu university"]),
            ],
        },
        {
            "hub_id": "A1_YuzhouZhao_ZZU",
            "query": '(("Yuzhou Zhao"[Author] OR "Zhao Y"[Author]) AND ("Affiliated Cancer Hospital of Zhengzhou University"[Affiliation] OR "Henan Cancer Hospital"[Affiliation])) AND 2015:2026[dp] AND open access[filter]',
            "retmax": 80,
            "match": ("zhao", ["yuzhou"], ["zhengzhou", "henan cancer"]),
        },
        {
            "hub_id": "A1_YingweiXue_HMUCH",
            "query": '(("Yingwei Xue"[Author] OR "Xue Y"[Author]) AND ("Harbin Medical University Cancer Hospital"[Affiliation] OR "Cancer Hospital of Harbin Medical University"[Affiliation])) AND 2015:2026[dp] AND open access[filter]',
            "retmax": 80,
            "match": ("xue", ["yingwei"], ["harbin medical university cancer"]),
        },
        {
            "hub_id": "A1_BoYu_Shengjing",
            "query": '(("Bo Yu"[Author] OR "Yu B"[Author]) AND "Shengjing Hospital"[Affiliation]) AND 2015:2026[dp] AND open access[filter]',
            "retmax": 80,
            "match": ("yu", ["bo"], ["shengjing"]),
        },
    ]

    # Arm 2: 4 Unaudited Engineering-to-Biomedicine National Universities Ring-3
    # Target Nature Portfolio / BMC / PLOS OA papers (high Source Data .xlsx density)
    ring3_journals = '("Nature Communications"[Journal] OR "Communications Biology"[Journal] OR "Scientific Reports"[Journal] OR "Nature"[Journal] OR "Cell Death & Disease"[Journal] OR "Journal of Experimental & Clinical Cancer Research"[Journal] OR "NPJ"[Journal] OR "Communications Medicine"[Journal] OR "Communications Chemistry"[Journal] OR "Nature Biomedical Engineering"[Journal] OR "Signal Transduction and Targeted Therapy"[Journal] OR "Bone Research"[Journal])'
    arm2_specs = [
        {
            "hub_id": "A2_BIT_R3",
            "inst_name": "Beijing Institute of Technology (BIT)",
            "query": f'"Beijing Institute of Technology"[Affiliation] AND 2022:2026[dp] AND open access[filter] AND {ring3_journals}',
            "aff_kw": ["beijing institute of technology"],
            "retmax": 180,
            "target_pis": 20,
        },
        {
            "hub_id": "A2_BUAA_R3",
            "inst_name": "Beihang University (BUAA)",
            "query": f'("Beihang University"[Affiliation] OR "Beijing University of Aeronautics and Astronautics"[Affiliation]) AND 2022:2026[dp] AND open access[filter] AND {ring3_journals}',
            "aff_kw": ["beihang university", "aeronautics and astronautics"],
            "retmax": 180,
            "target_pis": 20,
        },
        {
            "hub_id": "A2_USTB_R3",
            "inst_name": "University of Science and Technology Beijing (USTB)",
            "query": f'"University of Science and Technology Beijing"[Affiliation] AND 2022:2026[dp] AND open access[filter] AND {ring3_journals}',
            "aff_kw": ["university of science and technology beijing"],
            "retmax": 180,
            "target_pis": 20,
        },
        {
            "hub_id": "A2_HFUT_R3",
            "inst_name": "Hefei University of Technology (HFUT)",
            "query": f'"Hefei University of Technology"[Affiliation] AND 2022:2026[dp] AND open access[filter] AND {ring3_journals}',
            "aff_kw": ["hefei university of technology"],
            "retmax": 180,
            "target_pis": 20,
        },
    ]

    manifest = {"arm1": {}, "arm2": {}, "download_stats": {}}
    dl_tasks = []

    # ---- HARVEST ARM 1 ----
    for spec in arm1_specs:
        hid = spec["hub_id"]
        print(f"\n[ARM1] Searching {hid} ...")
        cand_ids = esearch_pmc(spec["query"], retmax=spec["retmax"])
        cand_ids = [p for p in cand_ids if p.upper() not in excl_pmcids]
        print(f"  Candidates after PMCID excl: {len(cand_ids)}")
        time.sleep(0.4)
        kept = []
        xml_hub_dir = os.path.join(XML_DIR, hid)
        os.makedirs(xml_hub_dir, exist_ok=True)
        for i in range(0, len(cand_ids), 12):
            batch = cand_ids[i:i+12]
            xml_map = efetch_pmc_batch(batch)
            time.sleep(0.45)
            for pmcid, xstr in xml_map.items():
                meta = parse_jats_meta(xstr, pmcid)
                if meta["pmid"] in excl_pmids or meta["doi"] in excl_dois or meta["pmcid"].upper() in excl_pmcids:
                    continue
                ok, role, matched_name = False, "", ""
                if "match" in spec:
                    ok, role, matched_name = author_matches(meta, *spec["match"])
                else:
                    for mspec in spec["match_any"]:
                        ok, role, matched_name = author_matches(meta, *mspec)
                        if ok:
                            break
                if not ok:
                    continue
                xfile = os.path.join(xml_hub_dir, f"{pmcid}.xml")
                with open(xfile, "w", encoding="utf-8") as f:
                    f.write(xstr)
                rec = {
                    "hub_id": hid,
                    "arm": "Arm1_SerialHub",
                    "pmcid": pmcid,
                    "pmid": meta["pmid"],
                    "doi": meta["doi"],
                    "year": meta["year"],
                    "journal": meta["journal"],
                    "title": meta["title"][:160],
                    "matched_author": matched_name,
                    "author_role": role,
                    "last_author": meta["last_author"],
                    "xml_path": xfile,
                    "sup_files_listed": len(meta["sup_links"]),
                    "sup_downloaded": [],
                }
                kept.append(rec)
                for sup in meta["sup_links"]:
                    if re.search(r"\.(xlsx?|zip|rar|7z)($|\?)", sup["href"], re.I):
                        dl_tasks.append((hid, pmcid, meta, sup))
        print(f"  KEPT {hid}: {len(kept)} non-excluded OA papers")
        manifest["arm1"][hid] = kept

    # ---- HARVEST ARM 2 ----
    for spec in arm2_specs:
        hid = spec["hub_id"]
        print(f"\n[ARM2] Searching {hid} ...")
        cand_ids = esearch_pmc(spec["query"], retmax=spec["retmax"])
        cand_ids = [p for p in cand_ids if p.upper() not in excl_pmcids]
        print(f"  Candidates after PMCID excl: {len(cand_ids)}")
        time.sleep(0.4)
        kept = []
        seen_pis = set()
        xml_hub_dir = os.path.join(XML_DIR, hid)
        os.makedirs(xml_hub_dir, exist_ok=True)
        for i in range(0, len(cand_ids), 12):
            if len(kept) >= spec["target_pis"]:
                break
            batch = cand_ids[i:i+12]
            xml_map = efetch_pmc_batch(batch)
            time.sleep(0.45)
            for pmcid, xstr in xml_map.items():
                if len(kept) >= spec["target_pis"]:
                    break
                meta = parse_jats_meta(xstr, pmcid)
                if meta["pmid"] in excl_pmids or meta["doi"] in excl_dois or meta["pmcid"].upper() in excl_pmcids:
                    continue
                if not meta["last_author"]:
                    continue
                last_aff_low = (meta["last_aff"] or "").lower()
                if not any(ak in last_aff_low for ak in spec["aff_kw"]):
                    continue
                # Must have at least 1 Source Data excel/zip/rar link!
                sd_links = [s for s in meta["sup_links"] if re.search(r"\.(xlsx?|zip|rar|7z)($|\?)", s["href"], re.I)]
                if not sd_links:
                    continue
                pi_key = norm_pi(meta["last_author"])
                if pi_key in seen_pis or len(pi_key) < 4:
                    continue
                seen_pis.add(pi_key)
                xfile = os.path.join(xml_hub_dir, f"{pmcid}.xml")
                with open(xfile, "w", encoding="utf-8") as f:
                    f.write(xstr)
                rec = {
                    "hub_id": hid,
                    "arm": "Arm2_Ring3",
                    "institution": spec["inst_name"],
                    "pmcid": pmcid,
                    "pmid": meta["pmid"],
                    "doi": meta["doi"],
                    "year": meta["year"],
                    "journal": meta["journal"],
                    "title": meta["title"][:160],
                    "last_author": meta["last_author"],
                    "author_role": "primary_last",
                    "xml_path": xfile,
                    "sup_files_listed": len(sd_links),
                    "sup_downloaded": [],
                }
                kept.append(rec)
                for sup in sd_links:
                    dl_tasks.append((hid, pmcid, meta, sup))
        print(f"  KEPT {hid}: {len(kept)} distinct primary-last PIs with Source Data links")
        manifest["arm2"][hid] = kept

    # ---- PARALLEL DOWNLOAD (max 6 threads) ----
    print(f"\n[DL] Downloading {len(dl_tasks)} supplementary files (6 threads)...")
    ok_cnt = 0
    rec_lookup = {}
    for group in (manifest["arm1"], manifest["arm2"]):
        for hid, recs in group.items():
            for r in recs:
                rec_lookup[(hid, r["pmcid"])] = r

    with ThreadPoolExecutor(max_workers=6) as ex:
        fut_map = {ex.submit(download_sup_file, t): t for t in dl_tasks}
        for fut in as_completed(fut_map):
            t = fut_map[fut]
            hid, pmcid = t[0], t[1]
            res = fut.result()
            if res:
                ok_cnt += 1
                rec_lookup[(hid, pmcid)]["sup_downloaded"].append(res["path"])

    manifest["download_stats"] = {"attempted": len(dl_tasks), "succeeded": ok_cnt}
    out_m = os.path.join(BASE, "harvest_manifest.json")
    with open(out_m, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"\nDONE HARVEST: {ok_cnt}/{len(dl_tasks)} files downloaded -> {out_m}")
    for grp_name, grp in (("ARM1", manifest["arm1"]), ("ARM2", manifest["arm2"])):
        for hid, recs in grp.items():
            with_sd = sum(1 for r in recs if r["sup_downloaded"])
            n_files = sum(len(r["sup_downloaded"]) for r in recs)
            print(f"  {grp_name} {hid}: {len(recs)} papers, {with_sd} w/ downloaded SD ({n_files} files)")

if __name__ == "__main__":
    main()
