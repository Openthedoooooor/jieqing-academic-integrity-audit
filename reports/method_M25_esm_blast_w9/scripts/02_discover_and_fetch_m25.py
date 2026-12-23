#!/usr/bin/env python3
"""
M25 Arm 1: Discover & fetch >=480 fresh Chinese OA papers (2023-2026) across:
  - Signal Transduction and Targeted Therapy (STTT) 2024-2026: 100
  - Journal of Hematology & Oncology (JHO) 2023-2026: 80
  - Cancer Communications 2023-2026: 80
  - Cell Death & Disease 2023-2024 (non-overlapping w/ M10/M20 2025-2026): 120
  - Theranostics / Molecular Therapy / Cancer Letters 2024-2026: 100 total (split per journal)
Strict zero-overlap against global_exclusion_m25.json.
"""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9"
EXCL_PATH = BASE / "global_exclusion_m25.json"
DL_DIR = BASE / "downloads"
DL_DIR.mkdir(parents=True, exist_ok=True)
MANIFEST_PATH = BASE / "manifest_m25.json"

TARGET_JOURNALS = [
    ("STTT", '"Signal Transduction and Targeted Therapy"[Journal]', ("2024", "2026"), 100),
    ("JHO", '"Journal of Hematology & Oncology"[Journal]', ("2023", "2026"), 80),
    ("Cancer Commun", '"Cancer Communications"[Journal]', ("2023", "2026"), 80),
    ("Cell Death Dis", '"Cell Death & Disease"[Journal]', ("2023", "2024"), 120),
    ("Theranostics", '"Theranostics"[Journal]', ("2024", "2026"), 50),
    ("Mol Ther", '"Molecular Therapy"[Journal]', ("2024", "2026"), 30),
    ("Cancer Lett", '"Cancer Letters"[Journal]', ("2024", "2026"), 25),
]

HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

CN_KW = re.compile(
    r"\b(China|P\.?\s*R\.?\s*China|Beijing|Shanghai|Guangzhou|Shenzhen|Wuhan|Chengdu|Nanjing|Hangzhou|"
    r"Xi'an|Xian|Changsha|Chongqing|Tianjin|Suzhou|Jinan|Harbin|Shenyang|Zhengzhou|Hefei|Kunming|"
    r"Fuzhou|Xiamen|Dalian|Qingdao|Nanning|Taiyuan|Lanzhou|Nanchang|Guiyang|Urumqi|Hong Kong|Macau|"
    r"Tsinghua|Peking University|Fudan|Zhejiang University|SJTU|Shanghai Jiao Tong|Sun Yat-sen|"
    r"Huazhong University|HUST|Central South University|Sichuan University|Xiangya|Tongji|"
    r"Chinese Academy of Sciences|CAS|Westlake|Southern Medical|Nanjing Medical|Fourth Military|"
    r"Second Military|Third Military|PLA General|PUMC|CAMS)\b",
    re.I,
)


def fetch_url(url, retries=5, timeout=50):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as e:
            wait = min(2 ** attempt * 1.5, 20)
            print(f"  [retry {attempt+1}/{retries}] {e} (sleep {wait:.1f}s)", flush=True)
            time.sleep(wait)
    return None


def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;)]}")


def load_exclusion():
    with open(EXCL_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return (
        {norm_doi(x) for x in data.get("dois", []) if x},
        {str(x).strip() for x in data.get("pmids", []) if x},
        {str(x).strip().upper() for x in data.get("pmcids", []) if x},
    )


def esearch_pmc(query, retmax=600):
    params = urllib.parse.urlencode({
        "db": "pmc",
        "term": query,
        "retmax": str(retmax),
        "retmode": "json",
        "sort": "pub_date",
    })
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?{params}"
    raw = fetch_url(url)
    if not raw:
        return []
    try:
        j = json.loads(raw.decode("utf-8", errors="ignore"))
        return [f"PMC{x}" if not str(x).startswith("PMC") else str(x) for x in j["esearchresult"].get("idlist", [])]
    except Exception as e:
        print(f"  esearch parse err: {e}", flush=True)
        return []


def parse_article_meta(art_elem, fallback_journal=""):
    meta = {
        "pmcid": "",
        "pmid": "",
        "doi": "",
        "title": "",
        "journal": fallback_journal,
        "year": "",
        "pub_date": "",
        "corresponding_author": "",
        "last_author": "",
        "institution": "",
        "all_affiliations": [],
        "is_china": False,
        "supp_files": [],
    }
    am = art_elem.find(".//front/article-meta")
    jm = art_elem.find(".//front/journal-meta")
    if jm is not None:
        jt = jm.find(".//journal-title")
        if jt is not None and jt.text:
            meta["journal"] = " ".join(jt.text.split())

    if am is not None:
        for aid in am.findall("article-id"):
            t = aid.attrib.get("pub-id-type", "")
            val = (aid.text or "").strip()
            if t in ("pmcid", "pmc") and val:
                meta["pmcid"] = (val if val.upper().startswith("PMC") else f"PMC{val}").upper()
            elif t == "pmid" and val:
                meta["pmid"] = val
            elif t == "doi" and val:
                meta["doi"] = norm_doi(val)

        tt = am.find(".//title-group/article-title")
        if tt is not None:
            meta["title"] = " ".join("".join(tt.itertext()).split())

        for pd in am.findall("pub-date"):
            y = pd.findtext("year", "").strip()
            m = pd.findtext("month", "").strip()
            d = pd.findtext("day", "").strip()
            if y and not meta["year"]:
                meta["year"] = y
                meta["pub_date"] = f"{y}-{m.zfill(2) if m.isdigit() else '01'}-{d.zfill(2) if d.isdigit() else '01'}"

        aff_map = {}
        for aff in am.findall(".//aff"):
            aid = aff.attrib.get("id", "")
            txt = " ".join("".join(aff.itertext()).split())
            if txt:
                aff_map[aid] = txt
                meta["all_affiliations"].append(txt)

        contribs = am.findall(".//contrib-group/contrib[@contrib-type='author']")
        last_name_str = ""
        corr_names = []
        last_affs = []
        for idx, c in enumerate(contribs):
            sn = (c.findtext(".//name/surname") or "").strip()
            gn = (c.findtext(".//name/given-names") or "").strip()
            full = f"{gn} {sn}".strip()
            if idx == len(contribs) - 1:
                last_name_str = full
                for xr in c.findall("xref[@ref-type='aff']"):
                    rid = xr.attrib.get("rid", "")
                    if rid in aff_map:
                        last_affs.append(aff_map[rid])
            if c.attrib.get("corresp") == "yes" or c.find("xref[@ref-type='corresp']") is not None:
                if full:
                    corr_names.append(full)
                for xr in c.findall("xref[@ref-type='aff']"):
                    rid = xr.attrib.get("rid", "")
                    if rid in aff_map:
                        last_affs.append(aff_map[rid])

        meta["last_author"] = last_name_str
        meta["corresponding_author"] = "; ".join(dict.fromkeys(corr_names)) if corr_names else last_name_str
        if last_affs:
            meta["institution"] = last_affs[0]
            if any(CN_KW.search(a) for a in last_affs):
                meta["is_china"] = True
        elif meta["all_affiliations"]:
            meta["institution"] = meta["all_affiliations"][-1]
            if any(CN_KW.search(a) for a in meta["all_affiliations"]):
                meta["is_china"] = True

        meta["institution"] = re.sub(r"^\s*\d+\s+(?:[0-9a-f]+\s+)*", "", meta["institution"]).strip()

    for sm in art_elem.findall(".//supplementary-material"):
        for k, v in sm.attrib.items():
            if k.endswith("href") and v:
                meta["supp_files"].append(v)
        for m in sm.findall(".//media"):
            for k, v in m.attrib.items():
                if k.endswith("href") and v:
                    meta["supp_files"].append(v)
    for el in art_elem.findall(".//ext-link"):
        for k, v in el.attrib.items():
            if k.endswith("href") and v and any(ext in v.lower() for ext in (".xlsx", ".xls", ".docx", ".doc", ".pdf")):
                meta["supp_files"].append(v)
    meta["supp_files"] = list(dict.fromkeys(meta["supp_files"]))
    return meta


def main():
    excl_dois, excl_pmids, excl_pmcids = load_exclusion()
    print(f"Loaded exclusion: {len(excl_dois)} DOIs, {len(excl_pmids)} PMIDs, {len(excl_pmcids)} PMCIDs", flush=True)

    manifest = []
    seen_pmc, seen_doi, seen_pmid = set(), set(), set()
    if MANIFEST_PATH.exists():
        with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
            manifest = json.load(f)
        for m in manifest:
            if m.get("pmcid"):
                seen_pmc.add(m["pmcid"].upper())
            if m.get("doi"):
                seen_doi.add(norm_doi(m["doi"]))
            if m.get("pmid"):
                seen_pmid.add(str(m["pmid"]))
        print(f"Resuming with {len(manifest)} existing papers", flush=True)

    journal_counts = {}
    for m in manifest:
        j = m.get("journal_key", "other")
        journal_counts[j] = journal_counts.get(j, 0) + 1

    for jkey, jquery, (y0, y1), target in TARGET_JOURNALS:
        have = journal_counts.get(jkey, 0)
        if have >= target:
            print(f"[{jkey}] already have {have}/{target}, skipping", flush=True)
            continue
        allowed_years = {str(y) for y in range(int(y0), int(y1) + 1)}
        query = (
            f'{jquery} AND "China"[Affiliation] AND ("{y0}"[PDAT] : "{y1}"[PDAT]) '
            f'AND open access[filter] AND ("primer"[All Fields] OR "primers"[All Fields] '
            f'OR "shRNA"[All Fields] OR "siRNA"[All Fields] OR "sgRNA"[All Fields] OR "RT-qPCR"[All Fields])'
        )
        print(f"[{jkey}] Searching PMC {y0}-{y1} (target {target})...", flush=True)
        cand_ids = esearch_pmc(query, retmax=min(800, target * 5))
        time.sleep(0.4)
        filtered = [c for c in cand_ids if c.upper() not in excl_pmcids and c.upper() not in seen_pmc]
        print(f"  found {len(cand_ids)} raw, {len(filtered)} fresh after PMCID exclusion", flush=True)

        needed = target - have
        added = 0
        for i in range(0, len(filtered), 20):
            if added >= needed:
                break
            batch = filtered[i : i + 20]
            ids_str = ",".join(batch)
            url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={ids_str}&retmode=xml"
            raw = fetch_url(url, retries=4, timeout=60)
            time.sleep(0.55)
            if not raw:
                continue
            try:
                root = ET.fromstring(raw)
            except Exception as e:
                print(f"  XML parse err batch {i}: {e}", flush=True)
                continue
            articles = root.findall(".//article")
            if not articles and root.tag == "article":
                articles = [root]
            for art in articles:
                if added >= needed:
                    break
                meta = parse_article_meta(art, fallback_journal=jkey)
                pmcid = meta["pmcid"]
                doi = meta["doi"]
                pmid = meta["pmid"]
                if not pmcid:
                    continue
                if pmcid in excl_pmcids or pmcid in seen_pmc:
                    continue
                if doi and (doi in excl_dois or doi in seen_doi):
                    continue
                if pmid and (pmid in excl_pmids or pmid in seen_pmid):
                    continue
                if not meta["is_china"]:
                    continue
                if meta["year"] not in allowed_years:
                    continue
                meta["journal_key"] = jkey
                xml_path = DL_DIR / f"{pmcid}.xml"
                xml_bytes = ET.tostring(art, encoding="utf-8", xml_declaration=True)
                with open(xml_path, "wb") as xf:
                    xf.write(xml_bytes)
                meta["xml_path"] = str(xml_path)
                meta["xml_bytes"] = len(xml_bytes)
                manifest.append(meta)
                seen_pmc.add(pmcid)
                if doi:
                    seen_doi.add(doi)
                if pmid:
                    seen_pmid.add(pmid)
                added += 1

        journal_counts[jkey] = have + added
        print(f"  [{jkey}] added {added} (total {journal_counts[jkey]}/{target})", flush=True)
        with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=1)

    # Zero-overlap assertion
    m_dois = {norm_doi(m.get("doi", "")) for m in manifest if m.get("doi")}
    m_pmids = {str(m.get("pmid", "")) for m in manifest if m.get("pmid")}
    m_pmcids = {str(m.get("pmcid", "")).upper() for m in manifest if m.get("pmcid")}
    assert len(m_dois & excl_dois) == 0, f"DOI overlap: {m_dois & excl_dois}"
    assert len(m_pmids & excl_pmids) == 0, f"PMID overlap: {m_pmids & excl_pmids}"
    assert len(m_pmcids & excl_pmcids) == 0, f"PMCID overlap: {m_pmcids & excl_pmcids}"

    print(f"\nDONE! Total fresh 2023-2026 Chinese OA papers fetched: {len(manifest)}", flush=True)
    for jkey, _, (y0, y1), target in TARGET_JOURNALS:
        print(f"  {jkey} ({y0}-{y1}): {journal_counts.get(jkey, 0)}/{target}", flush=True)


if __name__ == "__main__":
    main()
