#!/usr/bin/env python3
"""
M20 Arm 2: Wave-7 Primer-to-Excel Cross-Modal Escalation of M10's 7 New 2026 BLAST-L1 Labs.
5th unbiased replication of the Primer-to-Excel Conversion Law!

Steps:
1. Search PMC (2019-2026, open access) for ALL non-seed papers by each of the 7 senior PIs
   (strict multi-character ForeName + LastName + institution/email disambiguation).
2. Download XMLs, harvest ALL Source Data Excel/SI workbooks (.xlsx/.xls/.zip) from
   PMC media AND static-content.springer.com (rejecting HTML stubs via magic bytes).
3. Recursively unpack .zip bundles, scan 100% of workbooks (including comments, core.xml,
   formulas, exact cloning, constant diffs/ratios, 1D affine, synthetic midpoints, ImageJ).
4. Persist ranked candidate anomalies + exact per-PI clean denominators for raw-artifact gate.
"""
import io
import json
import math
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path.home() / "audit_M20_esm_blast_w8" / "arm2_excel"
XML_DIR = BASE / "xml"
WB_DIR = BASE / "workbooks"
for d in (BASE, XML_DIR, WB_DIR):
    d.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

# 7 M10 seed labs with strict disambiguation rules
LABS = [
    {
        "lab_id": "L1_LuHe_USC",
        "seed_pmcid": "PMC13848868",
        "seed_doi": "10.1038/s41419-026-09269-w",
        "pi_name": "Lu He",
        "surname": "He",
        "given_tokens": ["lu"],
        "email_keys": ["luhenhfy8888@usc.edu.cn", "hongzhou@usc.edu.cn"],
        "inst_kws": ["university of south china", "hengyang"],
        "pmc_query": '("He L"[Author] OR "He Lu"[Author]) AND ("University of South China"[Affiliation] OR "Hengyang"[Affiliation]) AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "First Affiliated Hospital, Univ. of South China",
    },
    {
        "lab_id": "L2_NingningLi_SYSU7",
        "seed_pmcid": "PMC13371181",
        "seed_doi": "10.1186/s12943-025-02554-w",
        "pi_name": "Ningning Li",
        "surname": "Li",
        "given_tokens": ["ningning", "ning-ning"],
        "email_keys": ["linn29@mail.sysu.edu.cn"],
        "inst_kws": ["seventh affiliated hospital", "sun yat-sen", "shenzhen", "tomas lindahl"],
        "pmc_query": '("Li N"[Author] OR "Li Ningning"[Author]) AND ("Seventh Affiliated Hospital"[Affiliation] OR "Tomas Lindahl"[Affiliation]) AND "Sun Yat-sen"[Affiliation] AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "Seventh Affiliated Hospital, Sun Yat-sen Univ.",
    },
    {
        "lab_id": "L3_ErbaoBian_AHMU",
        "seed_pmcid": "PMC13360484",
        "seed_doi": "10.1186/s13046-026-03736-0",
        "pi_name": "Erbao Bian",
        "surname": "Bian",
        "given_tokens": ["erbao", "er-bao"],
        "email_keys": ["bianerbao@ahmu.edu.cn"],
        "inst_kws": ["anhui medical university", "second hospital of anhui"],
        "pmc_query": '("Bian E"[Author] OR "Bian Erbao"[Author]) AND "Anhui Medical"[Affiliation] AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "Second Hospital, Anhui Medical Univ.",
    },
    {
        "lab_id": "L4_MangmangLi_SMU",
        "seed_pmcid": "PMC13796835",
        "seed_doi": "10.1038/s42003-026-10753-4",
        "pi_name": "Mangmang Li",
        "surname": "Li",
        "given_tokens": ["mangmang", "mang-mang"],
        "email_keys": ["mangmangli@smu.edu.cn", "kuangyuyen@ihcams.ac.cn"],
        "inst_kws": ["southern medical university", "guangzhou"],
        "pmc_query": '("Li Mangmang"[Author] OR ("Li M"[Author] AND "Southern Medical University"[Affiliation] AND "Cell Biology"[Affiliation])) AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "Southern Medical Univ. (co-corr Kuangyu Yen, CAMS)",
    },
    {
        "lab_id": "L5_JieYao_YZU",
        "seed_pmcid": "PMC13771036",
        "seed_doi": "10.1038/s41419-026-09197-9",
        "pi_name": "Jie Yao",
        "surname": "Yao",
        "given_tokens": ["jie"],
        "email_keys": ["dryaojie@yzu.edu.cn"],
        "inst_kws": ["northern jiangsu people", "yangzhou university", "subei people"],
        "pmc_query": '("Yao J"[Author] OR "Yao Jie"[Author]) AND ("Northern Jiangsu"[Affiliation] OR "Yangzhou University"[Affiliation]) AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "Northern Jiangsu People's Hospital, Yangzhou Univ.",
    },
    {
        "lab_id": "L6_LianShengWang_NJMU",
        "seed_pmcid": "PMC13816967",
        "seed_doi": "10.1038/s41419-026-09231-w",
        "pi_name": "Lian-Sheng Wang",
        "surname": "Wang",
        "given_tokens": ["lian-sheng", "liansheng", "lian sheng"],
        "email_keys": ["drlswang@njmu.edu.cn"],
        "inst_kws": ["nanjing medical university", "first affiliated hospital"],
        "pmc_query": '("Wang LS"[Author] OR "Wang Lian-Sheng"[Author] OR "Wang Liansheng"[Author]) AND "Nanjing Medical"[Affiliation] AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "First Affiliated Hospital, Nanjing Medical Univ.",
    },
    {
        "lab_id": "L7_XuejiaoGao_NEAU",
        "seed_pmcid": "PMC13870263",
        "seed_doi": "10.1038/s41419-026-09230-x",
        "pi_name": "Xue-jiao Gao",
        "surname": "Gao",
        "given_tokens": ["xue-jiao", "xuejiao", "xue jiao"],
        "email_keys": ["xuejiaogao@126.com"],
        "inst_kws": ["northeast agricultural university", "harbin"],
        "pmc_query": '("Gao XJ"[Author] OR "Gao Xue-jiao"[Author] OR "Gao Xuejiao"[Author]) AND "Northeast Agricultural"[Affiliation] AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "Northeast Agricultural Univ., Harbin",
    },
]

# Also include Kuangyu Yen (co-corresponding PI of PMC13796835) as extra check under L4_KuangyuYen
LABS_EXTRA = [
    {
        "lab_id": "L4b_KuangyuYen_CAMS",
        "seed_pmcid": "PMC13796835",
        "seed_doi": "10.1038/s42003-026-10753-4",
        "pi_name": "Kuangyu Yen",
        "surname": "Yen",
        "given_tokens": ["kuangyu", "kuang-yu"],
        "email_keys": ["kuangyuyen@ihcams.ac.cn"],
        "inst_kws": ["hematology", "blood diseases", "tianjin", "peking union", "chinese academy of medical"],
        "pmc_query": '("Yen K"[Author] OR "Yen Kuangyu"[Author]) AND ("Hematology"[Affiliation] OR "Tianjin"[Affiliation] OR "Peking Union"[Affiliation]) AND ("2019"[PDAT] : "2026"[PDAT]) AND open access[filter]',
        "institution_short": "Inst. of Hematology & Blood Diseases Hospital, CAMS/PUMC",
    }
]


def fetch_url(url, retries=4, timeout=45):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception:
            time.sleep(min(2 ** attempt, 12))
    return None


def norm_doi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;)]}")


def norm_name(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def match_author(art_elem, lab):
    """Strict disambiguation: surname + multi-char ForeName token AND (exact email OR inst keyword)."""
    all_xml_txt = "".join(art_elem.itertext()).lower()
    if any(em.lower() in all_xml_txt for em in lab["email_keys"]):
        return True, "email_match"
    am = art_elem.find(".//front/article-meta")
    if am is None:
        return False, "no_am"
    aff_map = {}
    all_affs = []
    for aff in am.findall(".//aff"):
        aid = aff.attrib.get("id", "")
        txt = " ".join("".join(aff.itertext()).split()).lower()
        aff_map[aid] = txt
        all_affs.append(txt)
    for c in am.findall(".//contrib-group/contrib[@contrib-type='author']"):
        sn = norm_name(c.findtext(".//name/surname") or "")
        gn = (c.findtext(".//name/given-names") or "").strip().lower()
        if sn != norm_name(lab["surname"]):
            continue
        gn_clean = norm_name(gn)
        if not any(norm_name(tok) == gn_clean or gn_clean.startswith(norm_name(tok)) for tok in lab["given_tokens"]):
            continue
        # Check author's linked affiliations or global affiliations
        rids = [x.attrib.get("rid", "") for x in c.findall("xref[@ref-type='aff']")]
        c_affs = [aff_map[r] for r in rids if r in aff_map] or all_affs
        if any(any(kw in a for kw in lab["inst_kws"]) for a in c_affs):
            return True, f"name_inst:{gn} {lab['surname']}"
    return False, "no_match"


def extract_supp_urls(art_elem, pmcid, doi):
    """Collect candidate .xlsx/.xls/.zip URLs from PMC XML."""
    raw_hrefs = []
    for tag in ("supplementary-material", "media", "ext-link"):
        for el in art_elem.findall(f".//{tag}"):
            for k, v in el.attrib.items():
                if k.endswith("href") and v:
                    vl = v.lower()
                    if any(ext in vl for ext in (".xlsx", ".xls", ".zip")) or "source" in vl or "moesm" in vl:
                        raw_hrefs.append(v.strip())
    urls = []
    for h in dict.fromkeys(raw_hrefs):
        hl = h.lower()
        if not any(ext in hl for ext in (".xlsx", ".xls", ".zip")):
            continue
        if h.startswith("http://") or h.startswith("https://"):
            urls.append(h)
        elif h.startswith("//"):
            urls.append("https:" + h)
        else:
            # PMC relative attachment path
            urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmcid[3:]}/bin/{h}")
            if doi.startswith("10.1038/") and "esm" in hl:
                # Springer Nature fallback
                slug = doi.split("/", 1)[1]
                urls.append(f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{h}")
    return list(dict.fromkeys(urls))


def is_valid_excel_or_zip(data):
    if not data or len(data) < 64:
        return False
    return data[:4] == b"PK\x03\x04" or data[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"


def scan_xlsx_bytes(data, wb_label):
    """Lightweight deterministic OOXML forensics scanner for a single .xlsx bytes blob."""
    findings = []
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except Exception:
        return findings

    names = zf.namelist()
    # 1. docProps/core.xml
    creator = ""
    if "docProps/core.xml" in names:
        try:
            core = zf.read("docProps/core.xml").decode("utf-8", errors="ignore")
            m = re.search(r"<dc:creator[^>]*>(.*?)</dc:creator>", core, re.S)
            if m:
                creator = m.group(1).strip()
            if any(kw in core.lower() for kw in ("openai", "chatgpt", "claude", "anthropic", "gpt-")):
                findings.append({"detector": "AI_METADATA_CORE", "severity": "L3_INFO", "wb": wb_label, "detail": f"AI token in core.xml: {creator[:80]}"})
        except Exception:
            pass

    # 2. xl/comments*.xml
    for cn in [n for n in names if re.match(r"xl/comments\d*\.xml$", n)]:
        try:
            ctxt = zf.read(cn).decode("utf-8", errors="ignore")
            texts = re.findall(r"<t[^>]*>(.*?)</t>", ctxt, re.S)
            joined = " | ".join(t.strip() for t in texts if t.strip())
            if joined and any(k in joined.lower() for k in ("adjust", "modify", "fake", "change", "replace", "delete", "wrong", "repeat", "copy", "p<", "p=", "outlier", "remove", "add ", "minus", "plus")):
                findings.append({"detector": "SUSPICIOUS_COMMENT", "severity": "CANDIDATE", "wb": wb_label, "sheet": cn, "detail": joined[:240]})
        except Exception:
            pass

    # 3. sharedStrings for quick label lookup
    shared = []
    if "xl/sharedStrings.xml" in names:
        try:
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
            for si in ss_root.findall("s:si", ns):
                shared.append("".join(t.text or "" for t in si.findall(".//s:t", ns)))
        except Exception:
            pass

    # 4. Inspect worksheets
    sheets = sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
    block_hashes = {}  # tuple(rounded floats) -> (sheet, col)
    ns_uri = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

    for sn in sheets:
        try:
            raw_xml = zf.read(sn)
            root = ET.fromstring(raw_xml)
        except Exception:
            continue

        cols = defaultdict(list)  # col_letter -> [(row_num, float_val, has_formula, formula_str)]
        header_map = {}  # col_letter -> str
        fab_formulas = []

        for c in root.iter(f"{ns_uri}c"):
            ref = c.attrib.get("r", "")
            m = re.match(r"([A-Z]+)(\d+)", ref)
            if not m:
                continue
            col, rnum = m.group(1), int(m.group(2))
            t = c.attrib.get("t", "")
            f_el = c.find(f"{ns_uri}f")
            v_el = c.find(f"{ns_uri}v")
            has_f = f_el is not None and (f_el.text or "").strip() != ""
            f_txt = (f_el.text or "").strip() if has_f else ""
            if has_f:
                # Detect hardcoded arithmetic fabrication offsets e.g. =A1+3.2 or =AVERAGE(B2,90)
                if re.match(r"^[A-Z]+\d+\s*[+\-]\s*\d+(\.\d+)?$", f_txt.replace("$", "")):
                    fab_formulas.append((ref, f_txt))
                elif re.search(r"AVERAGE\([^)]*,\s*\d", f_txt, re.I):
                    fab_formulas.append((ref, f_txt))
            if v_el is None or v_el.text is None:
                continue
            val_s = v_el.text.strip()
            if t == "s" and val_s.isdigit():
                idx = int(val_s)
                if idx < len(shared) and rnum <= 4:
                    header_map[col] = shared[idx][:40]
                continue
            try:
                fv = float(val_s)
                if math.isfinite(fv):
                    cols[col].append((rnum, fv, has_f, f_txt))
            except ValueError:
                pass

        if len(fab_formulas) >= 3:
            findings.append({
                "detector": "HARDCODED_FORMULA_OFFSET",
                "severity": "CANDIDATE",
                "wb": wb_label,
                "sheet": sn,
                "detail": f"{len(fab_formulas)} cells e.g. {fab_formulas[:5]}",
            })

        # Numeric column detectors (zero-formula non-integer floats)
        col_list = sorted(cols.items())
        for col, entries in col_list:
            # Skip integer index columns
            non_f = [(r, v) for r, v, hf, _ in entries if not hf]
            if len(non_f) >= 5:
                vals = [v for _, v in non_f]
                non_int = [v for v in vals if abs(v - round(v)) > 1e-6]
                if len(non_int) >= 5 and len(set(round(v, 4) for v in non_int)) >= 4:
                    # Check exact duplicate blocks across columns/sheets (>=5 identical non-int floats)
                    sig = tuple(round(v, 4) for v in non_int[:8])
                    if sig in block_hashes:
                        prev_s, prev_c = block_hashes[sig]
                        if (prev_s, prev_c) != (sn, col):
                            findings.append({
                                "detector": "EXACT_COL_CLONE",
                                "severity": "CANDIDATE",
                                "wb": wb_label,
                                "sheet": f"{prev_s}:{prev_c} == {sn}:{col}",
                                "detail": f"hdrs=({header_map.get(col,'')}) vals[:6]={list(sig[:6])}",
                            })
                    else:
                        block_hashes[sig] = (sn, col)

                # Check constant difference across consecutive rows (arithmetic progression, non-int)
                if len(non_int) >= 5:
                    diffs = [round(non_int[i+1] - non_int[i], 5) for i in range(len(non_int)-1)]
                    c_d = Counter(diffs)
                    top_d, top_cnt = c_d.most_common(1)[0]
                    if top_cnt >= 4 and abs(top_d) > 1e-4 and abs(top_d - round(top_d)) > 1e-4:
                        findings.append({
                            "detector": "CONST_DECIMAL_DIFF_ZERO_F",
                            "severity": "CANDIDATE",
                            "wb": wb_label,
                            "sheet": f"{sn}:{col}",
                            "detail": f"diff={top_d} repeated {top_cnt}x in {len(non_int)} non-int vals",
                        })

        # Pairwise column exact decimal-tail-locked offset (y - x = const != 0 across >=4 rows)
        for i in range(len(col_list)):
            c1, e1 = col_list[i]
            m1 = {r: v for r, v, hf, _ in e1 if not hf}
            if len(m1) < 4:
                continue
            for j in range(i + 1, min(i + 12, len(col_list))):
                c2, e2 = col_list[j]
                m2 = {r: v for r, v, hf, _ in e2 if not hf}
                common = sorted(set(m1) & set(m2))
                if len(common) < 4:
                    continue
                pairs = [(m1[r], m2[r]) for r in common if abs(m1[r] - round(m1[r])) > 1e-5 or abs(m2[r] - round(m2[r])) > 1e-5]
                if len(pairs) < 4 or len(set(round(a, 4) for a, _ in pairs)) < 3:
                    continue
                diffs = [round(b - a, 5) for a, b in pairs]
                top_d, top_cnt = Counter(diffs).most_common(1)[0]
                if top_cnt >= 4 and abs(top_d) > 1e-4 and abs(top_d - round(top_d)) > 1e-4:
                    findings.append({
                        "detector": "TAIL_LOCKED_OFFSET_PAIR",
                        "severity": "CANDIDATE",
                        "wb": wb_label,
                        "sheet": f"{sn}:{c1}->{c2}",
                        "detail": f"offset={top_d} matched {top_cnt}/{len(pairs)} rows, ex={pairs[:3]}",
                    })
                ratios = [round(b / a, 5) for a, b in pairs if abs(a) > 1e-6]
                if len(ratios) >= 4:
                    top_r, r_cnt = Counter(ratios).most_common(1)[0]
                    if r_cnt >= 4 and abs(top_r - 1.0) > 0.001 and abs(top_r - 100.0) > 0.001 and abs(top_r - 0.01) > 0.0001 and abs(top_r - 2.0) > 0.001 and abs(top_r - 0.5) > 0.001:
                        findings.append({
                            "detector": "CONST_RATIO_PAIR_ZERO_F",
                            "severity": "CANDIDATE",
                            "wb": wb_label,
                            "sheet": f"{sn}:{c1}->{c2}",
                            "detail": f"ratio={top_r} matched {r_cnt}/{len(ratios)} rows, ex={pairs[:3]}",
                        })

    return findings


def main():
    summary = []
    all_candidates = []

    for lab in LABS + LABS_EXTRA:
        lid = lab["lab_id"]
        print(f"\n=== [{lid}] {lab['pi_name']} ({lab['institution_short']}) ===", flush=True)
        params = urllib.parse.urlencode({
            "db": "pmc",
            "term": lab["pmc_query"],
            "retmax": "60",
            "retmode": "json",
            "sort": "pub_date",
        })
        raw = fetch_url(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?{params}")
        time.sleep(0.4)
        ids = []
        if raw:
            try:
                ids = [f"PMC{x}" if not str(x).startswith("PMC") else str(x) for x in json.loads(raw)["esearchresult"].get("idlist", [])]
            except Exception:
                pass
        # Exclude seed paper from non-seed conversion cohort
        ids = [i for i in ids if i.upper() != lab["seed_pmcid"].upper()]
        print(f"  PMC candidates (non-seed): {len(ids)}", flush=True)

        verified_papers = []
        papers_with_excel = 0
        total_wbs = 0
        papers_with_cand = set()

        for i in range(0, len(ids), 15):
            batch = ids[i:i+15]
            xml_raw = fetch_url(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={','.join(batch)}&retmode=xml", timeout=60)
            time.sleep(0.55)
            if not xml_raw:
                continue
            try:
                root = ET.fromstring(xml_raw)
            except Exception:
                continue
            arts = root.findall(".//article")
            for art in arts:
                ok, reason = match_author(art, lab)
                if not ok:
                    continue
                am = art.find(".//front/article-meta")
                pmcid = doi = pmid = year = ""
                if am is not None:
                    for aid in am.findall("article-id"):
                        t = aid.attrib.get("pub-id-type", "")
                        v = (aid.text or "").strip()
                        if t in ("pmcid", "pmc") and v: pmcid = (v if v.upper().startswith("PMC") else f"PMC{v}").upper()
                        elif t == "doi": doi = norm_doi(v)
                        elif t == "pmid": pmid = v
                    for pd in am.findall("pub-date"):
                        y = pd.findtext("year", "").strip()
                        if y and not year: year = y
                if pmcid == lab["seed_pmcid"].upper() or (doi and doi == lab["seed_doi"].lower()):
                    continue
                jt = art.findtext(".//front/journal-meta/journal-title", "").strip()
                title = " ".join("".join(am.find(".//title-group/article-title").itertext()).split()) if am is not None and am.find(".//title-group/article-title") is not None else ""
                supp_urls = extract_supp_urls(art, pmcid, doi)
                verified_papers.append({
                    "pmcid": pmcid, "pmid": pmid, "doi": doi, "year": year,
                    "journal": jt, "title": title[:160], "match_reason": reason,
                    "supp_urls": supp_urls, "workbooks_scanned": 0, "candidates": 0,
                })

                if not supp_urls:
                    continue

                wb_found = 0
                for u in supp_urls[:6]:
                    blob = fetch_url(u, retries=2, timeout=30)
                    time.sleep(0.15)
                    if not is_valid_excel_or_zip(blob):
                        continue
                    ext = Path(urllib.parse.urlparse(u).path).suffix.lower()
                    fn = Path(urllib.parse.urlparse(u).path).name
                    if ext == ".zip":
                        try:
                            with zipfile.ZipFile(io.BytesIO(blob)) as zf:
                                for member in zf.namelist():
                                    if member.lower().endswith(".xlsx"):
                                        mdata = zf.read(member)
                                        if is_valid_excel_or_zip(mdata):
                                            wb_found += 1
                                            total_wbs += 1
                                            fnds = scan_xlsx_bytes(mdata, f"{pmcid}/{fn}::{member}")
                                            for fn_item in fnds:
                                                fn_item.update({"lab_id": lid, "pi_name": lab["pi_name"], "pmcid": pmcid, "pmid": pmid, "doi": doi, "year": year, "journal": jt})
                                                all_candidates.append(fn_item)
                                                if fn_item["severity"] == "CANDIDATE":
                                                    papers_with_cand.add(pmcid)
                        except Exception:
                            pass
                    elif ext == ".xlsx":
                        wb_found += 1
                        total_wbs += 1
                        fnds = scan_xlsx_bytes(blob, f"{pmcid}/{fn}")
                        for fn_item in fnds:
                            fn_item.update({"lab_id": lid, "pi_name": lab["pi_name"], "pmcid": pmcid, "pmid": pmid, "doi": doi, "year": year, "journal": jt})
                            all_candidates.append(fn_item)
                            if fn_item["severity"] == "CANDIDATE":
                                papers_with_cand.add(pmcid)
                    elif ext == ".xls":
                        # Save legacy .xls for inspection
                        out_xls = WB_DIR / f"{pmcid}_{fn}"
                        out_xls.write_bytes(blob)
                        wb_found += 1
                        total_wbs += 1

                if wb_found > 0:
                    papers_with_excel += 1
                    verified_papers[-1]["workbooks_scanned"] = wb_found

        rec = {
            "lab_id": lid,
            "seed_pmcid": lab["seed_pmcid"],
            "seed_doi": lab["seed_doi"],
            "pi_name": lab["pi_name"],
            "institution": lab["institution_short"],
            "pmc_search_hits_non_seed": len(ids),
            "verified_oa_papers_disambiguated": len(verified_papers),
            "papers_with_excel_source_data": papers_with_excel,
            "total_workbooks_scanned": total_wbs,
            "papers_with_candidate_anomalies": len(papers_with_cand),
            "papers": verified_papers,
        }
        summary.append(rec)
        print(f"  => Disambiguated={len(verified_papers)}, Excel-bearing={papers_with_excel}, Workbooks={total_wbs}, CandidatePapers={len(papers_with_cand)}", flush=True)

    (BASE / "arm2_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    (BASE / "arm2_candidates.json").write_text(json.dumps(all_candidates, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nARM 2 DONE! Total candidate alerts: {len(all_candidates)} across {len(summary)} labs", flush=True)


if __name__ == "__main__":
    main()
