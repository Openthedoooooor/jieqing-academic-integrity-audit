#!/usr/bin/env python3
"""
Cluster C165 Harvester — Batched NCBI E-utilities (NO EuropePMC) + Direct OA Source Data
Arm 1 (C156 Ring-1 Escalation, 2020-2026):
  - Fudan / Shanghai Inst Cardio: Xiangdong Yang (杨向东)
  - Xuzhou Medical Univ: Cheng Xiao (肖诚)
Arm 2 (3 Major Unaudited Regional Flagship Hospitals, Ring-3 Baselines, 2022-2026):
  - First Affiliated Hospital of Anhui Medical University (安医大一附院)
  - Third Xiangya Hospital of Central South University (中南大学湘雅三医院)
  - First Affiliated Hospital of Nanchang University (南昌大学一附院)
Max threads: 6
"""

import json
import os
import re
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

BASE_DIR = Path.home() / "audit_C165"
DL_DIR = BASE_DIR / "downloads"
XML_DIR = BASE_DIR / "xmls"
RES_DIR = BASE_DIR / "results"
for d in (DL_DIR, XML_DIR, RES_DIR):
    d.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0; mailto:audit@example.org)"
}

EUTILS_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
MIN_INTERVAL = 0.36  # respect NCBI 3 req/s without key
_last_req = 0.0


def rate_wait():
    global _last_req
    now = time.time()
    wait = MIN_INTERVAL - (now - _last_req)
    if wait > 0:
        time.sleep(wait)
    _last_req = time.time()


def http_get(url, timeout=30, stream=False, allow_redirects=True):
    for attempt in range(3):
        try:
            r = requests.get(
                url, headers=HEADERS, timeout=timeout, stream=stream, allow_redirects=allow_redirects
            )
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            return r
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return None


def load_exclusions():
    dois, pmids, pmcids = set(), set(), set()
    for p in (
        BASE_DIR / "global_exclusion_c165_local.json",
        Path.home() / "audit_C163_cams_escalation" / "global_exclusion_c163.json",
    ):
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8", errors="ignore"))
            for x in d.get("dois", []):
                dois.add(str(x).lower().strip())
            for x in d.get("pmids", []):
                pmids.add(str(x).strip())
            for x in d.get("pmcids", []):
                pmcids.add(str(x).upper().strip())
    # Explicitly add C156 seed IDs
    dois.update([
        "10.1172/jci.insight.188904",
        "10.1371/journal.pbio.3003923",
        "10.7554/elife.109206",
    ])
    pmids.update(["41059571", "42545964", "42187013"])
    pmcids.update(["PMC12513489", "PMC13432146", "PMC13211875"])
    out = {"dois": sorted(dois), "pmids": sorted(pmids), "pmcids": sorted(pmcids)}
    (BASE_DIR / "global_exclusion_c165.json").write_text(json.dumps(out), encoding="utf-8")
    print(f"[EXCL] Merged: {len(dois)} DOIs, {len(pmids)} PMIDs, {len(pmcids)} PMCIDs", flush=True)
    return dois, pmids, pmcids


def esearch_pmc(term, retmax=300):
    rate_wait()
    params = urllib.parse.urlencode({
        "db": "pmc",
        "term": term,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    })
    r = http_get(f"{EUTILS_BASE}/esearch.fcgi?{params}", timeout=30)
    if not r or r.status_code != 200:
        return [], 0
    data = r.json().get("esearchresult", {})
    ids = [f"PMC{x}" if not str(x).upper().startswith("PMC") else str(x).upper() for x in data.get("idlist", [])]
    count = int(data.get("count", 0))
    return ids, count


def efetch_pmc_xml_batch(pmcids):
    """Fetch batch of PMC XMLs via efetch (up to 15 at a time)."""
    clean_ids = [re.sub(r"^PMC", "", x, flags=re.I) for x in pmcids]
    rate_wait()
    url = f"{EUTILS_BASE}/efetch.fcgi?db=pmc&id={','.join(clean_ids)}&retmode=xml"
    r = http_get(url, timeout=90)
    if not r or r.status_code != 200:
        return {}
    out = {}
    try:
        root = ET.fromstring(r.content)
        for art in root.findall(".//article"):
            pmcid = ""
            for aid in art.findall(".//article-meta/article-id"):
                if aid.get("pub-id-type") in ("pmcid", "pmc"):
                    v = (aid.text or "").strip()
                    pmcid = v.upper() if v.upper().startswith("PMC") else f"PMC{v}"
                    break
            if pmcid:
                out[pmcid] = ET.tostring(art, encoding="utf-8", xml_declaration=True)
    except Exception as e:
        print(f"  [WARN] batch XML parse error ({len(pmcids)}): {e}", flush=True)
    return out


def parse_article_meta(xml_bytes, pmcid):
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return None
    meta = {
        "pmcid": pmcid,
        "pmid": "",
        "doi": "",
        "title": "",
        "journal": "",
        "year": "",
        "article_type": root.get("article-type", ""),
        "authors": [],
        "last_author": "",
        "last_aff": "",
        "supp_links": [],
        "is_retracted": False,
    }
    for aid in root.findall(".//article-meta/article-id"):
        t = aid.get("pub-id-type", "")
        v = (aid.text or "").strip()
        if t == "pmid" and not meta["pmid"]:
            meta["pmid"] = v
        elif t == "doi" and not meta["doi"]:
            meta["doi"] = v.lower()
    t_el = root.find(".//article-meta/title-group/article-title")
    if t_el is not None:
        meta["title"] = "".join(t_el.itertext()).strip()
    j_el = root.find(".//journal-meta/journal-title-group/journal-title")
    if j_el is not None:
        meta["journal"] = "".join(j_el.itertext()).strip()
    for pd in root.findall(".//article-meta/pub-date"):
        y = pd.findtext("year")
        if y and re.match(r"20\d\d", y.strip()):
            meta["year"] = y.strip()[:4]
            break

    # Detect retraction notice
    t_low = meta["title"].lower()
    if any(k in t_low for k in ("retracted", "retraction note", "retraction:", "expression of concern", "withdrawn")):
        if meta["article_type"] in ("retraction", "editorial", "correction") or t_low.startswith(("retraction", "withdrawn")):
            meta["is_retracted"] = True

    # Build affiliation map
    aff_map = {}
    for aff in root.findall(".//aff"):
        aid = aff.get("id", "")
        txt = " ".join("".join(aff.itertext()).split())
        if aid:
            aff_map[aid] = txt

    contribs = root.findall(".//article-meta/contrib-group/contrib[@contrib-type='author']")
    for c in contribs:
        sn = (c.findtext(".//name/surname") or "").strip()
        gn = (c.findtext(".//name/given-names") or "").strip()
        full = f"{gn} {sn}".strip()
        if not full:
            continue
        affs = []
        for xr in c.findall("xref[@ref-type='aff']"):
            rid = xr.get("rid", "")
            for rpart in rid.split():
                if rpart in aff_map:
                    affs.append(aff_map[rpart])
        for inline_aff in c.findall("aff"):
            affs.append(" ".join("".join(inline_aff.itertext()).split()))
        meta["authors"].append({"name": full, "surname": sn, "given": gn, "aff": " | ".join(affs)})
    if meta["authors"]:
        meta["last_author"] = meta["authors"][-1]["name"]
        meta["last_aff"] = meta["authors"][-1]["aff"]
        if not meta["last_aff"] and aff_map:
            meta["last_aff"] = " | ".join(list(aff_map.values())[-2:])

    # Collect supplementary Excel/archive links
    XLINK = "{http://www.w3.org/1999/xlink}href"
    seen_href = set()
    for tag in ("supplementary-material", "media"):
        for el in root.findall(f".//{tag}"):
            href = (el.get(XLINK) or "").strip()
            if not href:
                for m in el.findall(".//media"):
                    h2 = (m.get(XLINK) or "").strip()
                    if h2:
                        href = h2
                        break
            if not href or href in seen_href:
                continue
            hl = href.lower()
            if any(hl.endswith(ext) or (ext + "?") in hl for ext in (".xlsx", ".xls", ".zip", ".rar", ".7z")):
                seen_href.add(href)
                meta["supp_links"].append(href)
    # Also scan ext-link for direct excel/zip
    for el in root.findall(".//ext-link"):
        href = (el.get(XLINK) or "").strip()
        hl = href.lower()
        if href and href not in seen_href and any(hl.endswith(ext) for ext in (".xlsx", ".xls", ".zip", ".rar")):
            seen_href.add(href)
            meta["supp_links"].append(href)

    return meta


def candidate_urls(href, pmcid, doi, journal):
    urls = []
    if href.startswith("http"):
        urls.append(href)
        return urls
    # PMC direct bin URLs (try both old and new formats)
    urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{href}")
    urls.append(f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/bin/{href}")
    jl = (journal or "").lower()
    if doi.startswith("10.1038/") or "nature" in jl or "scientific reports" in jl or "cell death" in jl:
        if "MOESM" in href.upper():
            urls.append(f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{href}")
    if doi.startswith("10.1186/") or "bmc" in jl or "journal of translational medicine" in jl or "molecular cancer" in jl:
        if "MOESM" in href.upper():
            urls.append(f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{href}")
    if doi.startswith("10.1371/"):
        urls.append(f"https://journals.plos.org/plosbiology/article/file?type=supplementary&id={href}")
        urls.append(f"https://journals.plos.org/plosone/article/file?type=supplementary&id={href}")
    if doi.startswith("10.1172/"):
        urls.append(f"https://dm5migu4zj3pb.cloudfront.net/manuscripts/{href}")
    return urls


def is_valid_binary(data, filename):
    if len(data) < 512:
        return False
    fl = filename.lower()
    if fl.endswith((".xlsx", ".zip")):
        return data[:4] == b"PK\x03\x04"
    if fl.endswith(".xls"):
        return data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" or data[:4] == b"PK\x03\x04"
    if fl.endswith(".rar"):
        return data[:4] == b"Rar!"
    if fl.endswith(".7z"):
        return data[:6] == b"7z\xbc\xaf\x27\x1c"
    return data[:4] == b"PK\x03\x04"


def download_paper_supps(hub_id, meta):
    pmcid = meta["pmcid"]
    doi = meta["doi"]
    journal = meta["journal"]
    out_dir = DL_DIR / hub_id / pmcid
    downloaded = []
    for href in meta["supp_links"][:18]:  # cap 18 files per paper
        fname = os.path.basename(urllib.parse.urlparse(href).path)
        if not fname or len(fname) > 120:
            continue
        out_path = out_dir / fname
        if out_path.exists() and out_path.stat().st_size > 512:
            raw = out_path.read_bytes()[:16]
            if is_valid_binary(raw + b"\x00" * 600, fname):
                downloaded.append(str(out_path))
                continue
        for url in candidate_urls(href, pmcid, doi, journal):
            r = http_get(url, timeout=35)
            if r and r.status_code == 200 and is_valid_binary(r.content, fname):
                out_dir.mkdir(parents=True, exist_ok=True)
                out_path.write_bytes(r.content)
                downloaded.append(str(out_path))
                break
    return downloaded


def match_arm1_pi(meta, pi_key):
    """Strict ForeName + institution verification to prevent homonyms."""
    authors = meta["authors"]
    if not authors:
        return False, "no_authors"
    target_aff_re = (
        r"fudan|zhongshan|shanghai institute of cardiovascular|cardiovascular diseases.*shanghai"
        if pi_key == "xyang"
        else r"xuzhou medical|xuzhou med"
    )
    target_gn = "xiangdong" if pi_key == "xyang" else "cheng"
    target_sn = "yang" if pi_key == "xyang" else "xiao"
    for idx, a in enumerate(authors):
        sn = a["surname"].lower().strip()
        gn = a["given"].lower().strip()
        if sn == target_sn and (target_gn in gn or gn.replace("-", "").replace(" ", "") == target_gn):
            aff_l = (a["aff"] + " " + meta["last_aff"]).lower()
            if re.search(target_aff_re, aff_l):
                role = "corresponding/last" if idx >= len(authors) - 2 else "co-author"
                return True, role
    return False, "no_match"


def match_arm2_hosp(meta, hub_id):
    """Strict Ring-3 primary-last affiliation check (exclude sibling Xiangya hospitals)."""
    aff = (meta["last_aff"] or "").lower()
    if not aff:
        return False
    if hub_id == "arm2_ahmu1":
        return bool(re.search(r"first affiliated hospital of anhui medical", aff))
    if hub_id == "arm2_xy3":
        if "third xiangya" not in aff:
            return False
        # Avoid papers whose last affiliation is actually First or Second Xiangya
        if ("first xiangya" in aff or "second xiangya" in aff) and "third xiangya" not in aff.split("|")[-1]:
            return False
        return True
    if hub_id == "arm2_ncu1":
        return bool(re.search(r"first affiliated hospital of nanchang", aff))
    return False


def main():
    excl_dois, excl_pmids, excl_pmcids = load_exclusions()

    hubs = [
        {
            "id": "arm1_fudan_xyang",
            "arm": "Arm 1: C156 Ring-1",
            "label": "Fudan / Shanghai Inst Cardio — Xiangdong Yang* (杨向东)",
            "query": '("Yang X"[Author] AND "Xiangdong"[Author] OR "Yang, Xiangdong"[Author]) AND ("Fudan"[Affiliation] OR "Zhongshan Hospital"[Affiliation] OR "Shanghai Institute of Cardiovascular"[Affiliation]) AND 2020:2026[DP] AND open access[filter]',
            "type": "arm1",
            "pi_key": "xyang",
            "retmax": 120,
            "target_excel_papers": 999,
            "target_xml_papers": 120,
        },
        {
            "id": "arm1_xzhmu_cxiao",
            "arm": "Arm 1: C156 Ring-1",
            "label": "Xuzhou Medical Univ — Cheng Xiao* (肖诚)",
            "query": '("Xiao C"[Author] AND "Cheng"[Author] OR "Xiao, Cheng"[Author]) AND "Xuzhou Medical"[Affiliation] AND 2020:2026[DP] AND open access[filter]',
            "type": "arm1",
            "pi_key": "cxiao",
            "retmax": 120,
            "target_excel_papers": 999,
            "target_xml_papers": 120,
        },
        {
            "id": "arm2_ahmu1",
            "arm": "Arm 2: Regional Hospital Ring-3",
            "label": "First Affiliated Hospital of Anhui Medical University (安医大一附院)",
            "query": '"First Affiliated Hospital of Anhui Medical University"[Affiliation] AND ("Source Data"[Text Word] OR "xlsx"[Text Word] OR "supplementary"[Text Word]) AND 2022:2026[DP] AND ("Nature Communications"[Journal] OR "Scientific Reports"[Journal] OR "PLoS Biology"[Journal] OR "eLife"[Journal] OR "BMC"[Journal] OR "JCI"[Journal] OR "Cell Death"[Journal] OR "Journal of Translational Medicine"[Journal] OR "Signal Transduction"[Journal] OR "Frontiers"[Journal]) AND open access[filter]',
            "type": "arm2",
            "retmax": 220,
            "target_excel_papers": 20,
            "target_xml_papers": 65,
        },
        {
            "id": "arm2_xy3",
            "arm": "Arm 2: Regional Hospital Ring-3",
            "label": "Third Xiangya Hospital of Central South University (中南大学湘雅三医院)",
            "query": '"Third Xiangya Hospital"[Affiliation] AND ("Source Data"[Text Word] OR "xlsx"[Text Word] OR "supplementary"[Text Word]) AND 2022:2026[DP] AND ("Nature Communications"[Journal] OR "Scientific Reports"[Journal] OR "PLoS Biology"[Journal] OR "eLife"[Journal] OR "BMC"[Journal] OR "JCI"[Journal] OR "Cell Death"[Journal] OR "Journal of Translational Medicine"[Journal] OR "Signal Transduction"[Journal] OR "Frontiers"[Journal]) AND open access[filter]',
            "type": "arm2",
            "retmax": 220,
            "target_excel_papers": 20,
            "target_xml_papers": 65,
        },
        {
            "id": "arm2_ncu1",
            "arm": "Arm 2: Regional Hospital Ring-3",
            "label": "First Affiliated Hospital of Nanchang University (南昌大学一附院)",
            "query": '"First Affiliated Hospital of Nanchang University"[Affiliation] AND ("Source Data"[Text Word] OR "xlsx"[Text Word] OR "supplementary"[Text Word]) AND 2022:2026[DP] AND ("Nature Communications"[Journal] OR "Scientific Reports"[Journal] OR "PLoS Biology"[Journal] OR "eLife"[Journal] OR "BMC"[Journal] OR "JCI"[Journal] OR "Cell Death"[Journal] OR "Journal of Translational Medicine"[Journal] OR "Signal Transduction"[Journal] OR "Frontiers"[Journal]) AND open access[filter]',
            "type": "arm2",
            "retmax": 220,
            "target_excel_papers": 20,
            "target_xml_papers": 65,
        },
    ]

    manifest = {"hubs": {}, "papers": []}
    for h in hubs:
        hid = h["id"]
        print(f"\n=== [{hid}] {h['label']} ===", flush=True)
        raw_ids, total_count = esearch_pmc(h["query"], retmax=h["retmax"])
        # Filter excluded PMCIDs immediately
        kept_ids = [x for x in raw_ids if x.upper() not in excl_pmcids]
        print(f"  PMC esearch count={total_count}, returned={len(raw_ids)}, after PMCID excl={len(kept_ids)}", flush=True)

        # Fetch XMLs in batches of 15
        metas = []
        for i in range(0, len(kept_ids), 15):
            if h["type"] == "arm2" and len(metas) >= h["target_xml_papers"] and sum(1 for m in metas if m["supp_links"]) >= h["target_excel_papers"] + 15:
                break
            batch = kept_ids[i : i + 15]
            xml_map = efetch_pmc_xml_batch(batch)
            for pmcid, xbytes in xml_map.items():
                meta = parse_article_meta(xbytes, pmcid)
                if not meta or meta["is_retracted"]:
                    continue
                if meta["doi"] in excl_dois or (meta["pmid"] and meta["pmid"] in excl_pmids):
                    continue
                if h["type"] == "arm1":
                    ok, role = match_arm1_pi(meta, h["pi_key"])
                    if not ok:
                        continue
                    meta["pi_role"] = role
                else:
                    if not match_arm2_hosp(meta, hid):
                        continue
                    meta["pi_role"] = "corresponding/last"
                meta["hub_id"] = hid
                meta["arm"] = h["arm"]
                meta["hub_label"] = h["label"]
                (XML_DIR / f"{pmcid}.xml").write_bytes(xbytes)
                metas.append(meta)

        print(f"  Parsed {len(metas)} strictly clean & verified XMLs ({sum(1 for m in metas if m['supp_links'])} have supp Excel/zip links)", flush=True)

        # Select papers to download supps (for Arm 2: strict 1 paper / distinct primary-last PI)
        to_dl = []
        seen_pis = set()
        # Sort papers with supp links first, preferring xlsx/zip
        metas_with_supp = sorted(
            [m for m in metas if m["supp_links"]],
            key=lambda m: sum(1 for u in m["supp_links"] if ".xlsx" in u.lower() or ".zip" in u.lower()),
            reverse=True,
        )
        for m in metas_with_supp:
            if h["type"] == "arm2":
                pi_norm = re.sub(r"[^a-z]", "", m["last_author"].lower())
                if not pi_norm or pi_norm in seen_pis:
                    continue
                seen_pis.add(pi_norm)
                to_dl.append(m)
                if len(to_dl) >= h["target_excel_papers"] + 15:
                    break
            else:
                to_dl.append(m)

        # Download supps concurrently (max 6 threads)
        excel_ok = []
        seen_excel_pis = set()
        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = {ex.submit(download_paper_supps, hid, m): m for m in to_dl}
            for fut in as_completed(futs):
                m = futs[fut]
                files = fut.result()
                if files:
                    m["downloaded_files"] = files
                    if h["type"] == "arm2":
                        pi_norm = re.sub(r"[^a-z]", "", m["last_author"].lower())
                        if pi_norm not in seen_excel_pis and len(excel_ok) < h["target_excel_papers"]:
                            seen_excel_pis.add(pi_norm)
                            excel_ok.append(m["pmcid"])
                            m["in_ring3_excel"] = True
                        else:
                            m["in_ring3_excel"] = False
                    else:
                        excel_ok.append(m["pmcid"])
                        m["in_ring3_excel"] = True
                else:
                    m["downloaded_files"] = []
                    m["in_ring3_excel"] = False

        # Save hub summary
        xml_cap = metas[: h["target_xml_papers"]] if h["type"] == "arm2" else metas
        # Ensure all excel_ok are in xml_cap
        cap_ids = {m["pmcid"] for m in xml_cap}
        for m in metas:
            if m["pmcid"] in excel_ok and m["pmcid"] not in cap_ids:
                xml_cap.append(m)
                cap_ids.add(m["pmcid"])

        manifest["hubs"][hid] = {
            "label": h["label"],
            "arm": h["arm"],
            "esearch_total": total_count,
            "esearch_returned": len(raw_ids),
            "after_pmcid_excl": len(kept_ids),
            "xml_audited": len(xml_cap),
            "open_excel_papers": len(excel_ok),
            "total_files_downloaded": sum(len(m["downloaded_files"]) for m in xml_cap if m.get("in_ring3_excel")),
        }
        manifest["papers"].extend(xml_cap)
        print(
            f"  [DONE {hid}] xml_audited={len(xml_cap)}, open_excel_papers={len(excel_ok)}, "
            f"files={manifest['hubs'][hid]['total_files_downloaded']}",
            flush=True,
        )

    out_path = BASE_DIR / "manifest_c165.json"
    out_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[SAVED] {out_path} ({len(manifest['papers'])} total papers)", flush=True)


if __name__ == "__main__":
    main()
