#!/usr/bin/env python3
"""
BH-3 Step 5:
  Part A: Deep-inspect ALL 66 Source Data workbooks of the 7 REAL WITH-Bo-Huang papers
          (29230018, 31871320, 33432230, 37919525, 38360940, 39261719, 41927796)
          for ALL Bo Huang fingerprints + docProps/core.xml + comments + errata check!
  Part B: Targeted TRUE-DISCIPLE independent-lab harvest (WITHOUT Bo Huang, ZERO homonyms:
          strictly excludes Ping Gao/USTC/NSRL/SYSUCC/chemical catalysis).
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
DL_DIR = os.path.join(BASE, "downloads")
UNPACK_DIR = os.path.join(BASE, "unpacked")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit-BH3/1.0)"}
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

TRUE_WITH_BH_PMIDS = {"29230018", "31871320", "33432230", "37919525", "38360940", "39261719", "41927796"}

def part_a_inspect_wbh():
    print("=== PART A: DEEP INSPECTION OF 7 REAL WITH-BO-HUANG PAPERS (66 WORKBOOKS) ===")
    manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json"), encoding="utf-8"))
    results = json.load(open(os.path.join(BASE, "forensic_results_raw.json"), encoding="utf-8"))
    summary_by_pmid = defaultdict(list)
    for w in results.get("all_workbooks_summary", []):
        if w["pmid"] in TRUE_WITH_BH_PMIDS:
            summary_by_pmid[w["pmid"]].append(w)

    for pm in sorted(TRUE_WITH_BH_PMIDS):
        p = next((x for x in manifest["papers"] if x["pmid"] == pm), None)
        if not p:
            continue
        ws = summary_by_pmid[pm]
        creators = Counter(w["creator"] for w in ws if w["creator"])
        lmbs = Counter(w["lmb"] for w in ws if w["lmb"])
        tot_cells = sum(w["num"] for w in ws)
        tot_forms = sum(w["form"] for w in ws)
        tot_mid = sum(w["mid"] for w in ws)
        tot_off = sum(w["off"] for w in ws)
        tot_tail = sum(w["tail"] for w in ws)
        tot_ap = sum(w["ap"] for w in ws)
        tot_rat = sum(w["rat"] for w in ws)
        tot_clone = sum(w["clone"] for w in ws)
        tot_kb = sum(w["kb"] for w in ws)
        tot_kb6 = sum(w["kb6"] for w in ws)
        print(f"\n[PMID {pm}] {p['year']} {p['journal']} | DOI={p['doi']} | wbs={len(ws)} cells={tot_cells} forms={tot_forms}")
        print(f"  Title: {p['title'][:100]}")
        print(f"  Anom counts: mid={tot_mid} off={tot_off} tail={tot_tail} ap={tot_ap} rat={tot_rat} clone={tot_clone} kb={tot_kb} kb6={tot_kb6}")
        print(f"  core.xml creators: {dict(creators)} | lastModifiedBy: {dict(lmbs)}")
        # Check comments directly inside all .xlsx files
        for wp in p.get("excel_files", []):
            if wp.lower().endswith(".xlsx"):
                try:
                    with zipfile.ZipFile(wp, "r") as zf:
                        for nm in zf.namelist():
                            if "comment" in nm.lower() and nm.lower().endswith(".xml"):
                                txt = zf.read(nm).decode("utf-8", "ignore")
                                ts = re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S)
                                if ts:
                                    print(f"  COMMENT in {os.path.basename(wp)}::{nm}: {' '.join(ts)[:200]}")
                except Exception:
                    pass
        # Print top workbook scores
        top_ws = sorted(ws, key=lambda x: x["score"], reverse=True)[:4]
        for tw in top_ws:
            if tw["score"] >= 30:
                print(f"    wb={tw['wb']} | score={tw['score']} num={tw['num']} form={tw['form']} mid={tw['mid']} off={tw['off']} tail={tw['tail']} ap={tw['ap']} clone={tw['clone']} cmt={tw['comments_n']}")

def http_get(url, timeout=14, retries=1):
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if i == retries:
                return None
            time.sleep(0.5)
    return None

def esearch(term, retmax=100):
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": str(retmax), "retmode": "json", "sort": "pub_date"})
    raw = http_get(f"{EUTILS}/esearch.fcgi?{q}", timeout=20, retries=2)
    time.sleep(0.35)
    if not raw: return []
    try:
        return json.loads(raw.decode("utf-8", "ignore")).get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def efetch(pmids):
    if not pmids: return []
    q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"})
    raw = http_get(f"{EUTILS}/efetch.fcgi?{q}", timeout=35, retries=2)
    time.sleep(0.4)
    if not raw: return []
    root = ET.fromstring(raw)
    out = []
    for pa in root.findall(".//PubmedArticle"):
        pmid = "".join(pa.find(".//MedlineCitation/PMID").itertext()).strip()
        title = "".join(pa.find(".//Article/ArticleTitle").itertext()).strip()
        j = "".join((pa.find(".//Article/Journal/ISOAbbreviation") or pa.find(".//Article/Journal/Title")).itertext()).strip()
        ys = pa.findtext(".//Article/Journal/JournalIssue/PubDate/Year", "0")
        yr = int(ys) if ys.isdigit() else 0
        doi, pmcid = "", ""
        for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
            t = aid.attrib.get("IdType", "").lower()
            v = (aid.text or "").strip()
            if t == "doi" and not doi: doi = v.lower()
            elif t == "pmc" and not pmcid: pmcid = v.upper()
        pts = [p.text.strip().lower() for p in pa.findall(".//PublicationTypeList/PublicationType") if p.text]
        auths = []
        for a in pa.findall(".//Article/AuthorList/Author"):
            ln = a.findtext("LastName", "")
            fn = a.findtext("ForeName", "")
            affs = ["".join(af.itertext()).strip() for af in a.findall("AffiliationInfo/Affiliation")]
            if ln:
                auths.append({"fore": fn, "last": ln, "full": f"{fn} {ln}".strip(), "affs": affs})
        out.append({"pmid": pmid, "doi": doi, "pmcid": pmcid, "year": yr, "journal": j, "title": title, "pub_types": pts, "authors": auths})
    return out

def norm_s(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())

def load_excl():
    pmids, dois = set(), set()
    for p in (os.path.join(BASE, "bh3_local_exclusion.json"), os.path.expanduser("~/audit_C163_cams_escalation/global_exclusion_c163.json")):
        if os.path.exists(p):
            d = json.load(open(p, encoding="utf-8"))
            for k in ("pmids", "excluded_pmids", "audited_pmids"):
                if isinstance(d.get(k), list): pmids.update(str(x).strip() for x in d[k])
            for k in ("dois", "excluded_dois", "audited_dois"):
                if isinstance(d.get(k), list): dois.update(str(x).strip().lower() for x in d[k])
    return pmids, dois

HOMONYM_REJECT_RE = re.compile(
    r"(Ping Gao|pgao2@ustc|University of Science and Technology of China|National Synchrotron|"
    r"Sun Yat-sen University|Anhui Provincial Hospital|Anhui Key Laboratory of Hepatopancreatobiliary|"
    r"South China University of Technology|Guangdong Provincial People's Hospital|"
    r"solar hydrogen|photocathod|uranium|graphdiyne|ammonia synthesis|GaN/Si)",
    re.I,
)

# Strictly verified Bo Huang home/lineage institutions (NO USTC, NO SYSUCC!)
TRUE_BH_INST_RE = re.compile(
    r"(Tongji Medical College|Huazhong University of Science and Technology|"
    r"Institute of Basic Medical Sciences.*(?:Chinese Academy|Peking Union|CAMS|PUMC)|"
    r"Chinese Academy of Medical Sciences.*(?:Immunology|Basic Medical|Medical Molecular)|"
    r"Peking Union Medical College.*(?:Immunology|Basic Medical|Medical Molecular)|"
    r"Cell Architecture Research Center.*Huazhong|"
    r"Beijing Key Laboratory of.*|State Key Laboratory of Common Mechanism|"
    r"National Key Laboratory of Medical Molecular Biology)",
    re.I,
)

NATURE_DOI_RE = re.compile(
    r"^10\.1038/(s41467|s41590|s41556|s41589|s41586|s41591|s41588|s41587|s41592|s41594|"
    r"s41596|s41598|s41392|s41418|s41419|s41420|s41421|s41422|s41423|s42003|s42255|"
    r"s41698|s41388|s41374|s41401|s41408|s41409|s41413|s41416|s41417|s41468|s41523|s41525)",
    re.I,
)

def download_nature_excels(doi, pmid):
    if not doi or not NATURE_DOI_RE.match(doi):
        return []
    art_code = doi.split("/", 1)[1]
    html = http_get(f"https://www.nature.com/articles/{art_code}", timeout=12, retries=1)
    if not html:
        return []
    htxt = html.decode("utf-8", "ignore")
    links = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+?\.(?:xlsx|xls|zip)', htxt, re.I)))
    out = []
    pdir = os.path.join(DL_DIR, pmid)
    for lk in links[:20]:
        fn = os.path.basename(urllib.parse.urlparse(lk).path)
        os.makedirs(pdir, exist_ok=True)
        dest = os.path.join(pdir, fn)
        if os.path.exists(dest) and os.path.getsize(dest) >= 512:
            if dest.lower().endswith((".xlsx", ".xls")): out.append(dest)
            continue
        data = http_get(lk, timeout=18, retries=0)
        if data and len(data) >= 512:
            if dest.lower().endswith(".zip") and data[:4] == b"PK\x03\x04":
                with open(dest, "wb") as f: f.write(data)
                udir = os.path.join(UNPACK_DIR, pmid)
                os.makedirs(udir, exist_ok=True)
                try:
                    with zipfile.ZipFile(dest, "r") as zf:
                        for nm in zf.namelist():
                            if nm.lower().endswith((".xlsx", ".xls")) and "__macosx" not in nm.lower():
                                b = zf.read(nm)
                                if b[:4] == b"PK\x03\x04" or b[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
                                    op = os.path.join(udir, re.sub(r"[^A-Za-z0-9_.\-]", "_", os.path.basename(nm)))
                                    with open(op, "wb") as fw: fw.write(b)
                                    out.append(op)
                except Exception: pass
            elif data[:4] == b"PK\x03\x04" or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
                with open(dest, "wb") as f: f.write(data)
                out.append(dest)
    return out

def part_b_true_independent_harvest():
    print("\n\n=== PART B: TARGETED TRUE-DISCIPLE INDEPENDENT (NO BO HUANG) HARVEST ===")
    excl_pmids, excl_dois = load_excl()

    TARGETS = [
        ("Jingwei Ma", "Jingwei", "Ma"),
        ("Huafeng Zhang", "Huafeng", "Zhang"),
        ("Ke Tang", "Ke", "Tang"),
        ("Yuying Liu", "Yuying", "Liu"),
        ("Jiadi Lv", "Jiadi", "Lv"),
        ("Yabo Zhou", "Yabo", "Zhou"),
        ("Zhenfeng Wang", "Zhenfeng", "Wang"),
        ("Li Zhou", "Li", "Zhou"),
        ("Ruihua Ma", "Ruihua", "Ma"),
        ("Keke Wei", "Keke", "Wei"),
        ("Nannan Zhou", "Nannan", "Zhou"),
        ("Dianheng Wang", "Dianheng", "Wang"),
        ("Jie Chen", "Jie", "Chen"),
        ("Liang Tang", "Liang", "Tang"),
    ]
    # Note: STRICTLY require Nature-family DOI or senior/last at TRUE_BH_INST_RE WITHOUT Bo Huang!
    indep_candidates = []
    seen = set()
    for label, fn, ln in TARGETS:
        # Query ONLY Tongji/HUST/CAMS/IBMS/PUMC + NOT Bo Huang (to directly grab independent papers!)
        q = (
            f'("{ln} {fn}"[Full Author Name]) AND '
            f'("Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] '
            f'OR "Institute of Basic Medical Sciences"[Affiliation] OR "Peking Union Medical College"[Affiliation]) '
            f'NOT "Huang Bo"[Full Author Name] AND 2015:2026[DP]'
        )
        ids = esearch(q, retmax=80)
        arts = efetch(ids)
        nat_cnt = 0
        tot_indep = 0
        for r in arts:
            if any(pt in r["pub_types"] for pt in ("retracted publication", "retraction of publication", "published erratum")):
                continue
            if any(norm_s(a["last"]) == "huang" and norm_s(a["fore"]) in ("bo", "b") for a in r["authors"]):
                continue
            full_text_check = r["title"] + " " + " ".join(af for au in r["authors"] for af in au["affs"])
            if HOMONYM_REJECT_RE.search(full_text_check):
                continue
            # Match exact disciple author + TRUE_BH_INST_RE
            matched = None
            for idx, a in enumerate(r["authors"]):
                if norm_s(a["last"]) == norm_s(ln) and norm_s(a["fore"]) == norm_s(fn):
                    aj = " | ".join(a["affs"])
                    if TRUE_BH_INST_RE.search(aj):
                        matched = (idx, aj)
                        break
            if not matched:
                continue
            if r["pmid"] in excl_pmids or (r["doi"] and r["doi"] in excl_dois):
                continue
            if r["pmid"] in seen:
                continue
            seen.add(r["pmid"])
            tot_indep += 1
            if r["doi"] and NATURE_DOI_RE.match(r["doi"]):
                nat_cnt += 1
                indep_candidates.append({
                    "pmid": r["pmid"], "doi": r["doi"], "pmcid": r["pmcid"],
                    "year": r["year"], "journal": r["journal"], "title": r["title"][:140],
                    "disciple": label, "with_bo_huang": False,
                    "author_role": f"pos_{matched[0]+1}_of_{len(r['authors'])}",
                    "last_author": r["authors"][-1]["full"] if r["authors"] else "",
                    "aff": matched[1][:160],
                })
        print(f"  {label:16s} | TRUE_BH_INST indep(non-excl)={tot_indep:2d} | Nature-DOI={nat_cnt:2d}")

    print(f"\nDownloading Nature Source Data for {len(indep_candidates)} TRUE independent papers...")
    dl_ok = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(download_nature_excels, c["doi"], c["pmid"]): c for c in indep_candidates}
        for fut in as_completed(futs):
            c = futs[fut]
            xls = fut.result()
            c["excel_files"] = xls
            if xls:
                dl_ok.append(c)
                print(f"  [XL OK] PMID={c['pmid']} | {c['disciple']:15s} | {c['year']} {c['journal']} | wbs={len(xls)} | last={c['last_author']} | {c['title'][:60]}")

    json.dump({"indep_nature_candidates": indep_candidates, "indep_excel_papers": dl_ok},
              open(os.path.join(BASE, "true_indep_manifest.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(f"[DONE PART B] {len(dl_ok)}/{len(indep_candidates)} TRUE independent Nature-DOI papers have downloadable Excel workbooks ({sum(len(x['excel_files']) for x in dl_ok)} wbs)!")

if __name__ == "__main__":
    part_a_inspect_wbh()
    part_b_true_independent_harvest()
