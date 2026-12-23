#!/usr/bin/env python3
"""
Team C13 Step 3:
  1. Complete deep verification of PMC12823430's affine 10.09x lock & cross-sheet sorted-row shifts
     (including Extended Data Fig. 2b vs 2c & MOESM14 Fig. 7c / MOESM17 Fig. 3h-i header verification).
  2. Enumerate Ring 1 (2016-2026 strictly disambiguated portfolio of Youming Lu, Ling-Qiang Zhu,
     NSFC grants 82325017/82430044/32421003/82271486, and HUST co-first authors Aodi He, Yuhang Shen,
     plus co-authored papers of Yue Wang & Zhiqiang Dong).
  3. Enumerate Ring 2 (top core HUST Tongji Medical College senior collaborators appearing on >=3 Ring 1 papers).
  4. Enumerate Ring 3 (HUST Tongji Medical College / School of Basic Medicine 2019-2026 baseline:
     full Retraction Watch SQLite audit + 40-50 OTHER-lab Nature Portfolio/Springer papers for xlsx harvest).
  5. Cross-check ALL Ring 1, Ring 2, and Ring 3 papers against retraction_watch.sqlite + PubMed Errata/Retractions.
"""
import csv
import json
import math
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import openpyxl
import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
SEED_DIR = OUT_DIR / "seed_pmc12823430"
RW_DB = Path("/home/auditor/10T3/paper_audit/text_citation/data/retraction_watch.sqlite")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
}

def esearch(term: str, retmax: int = 500):
    for attempt in range(1, 7):
        time.sleep(0.55)
        r = requests.get(
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi",
            params={"db": "pubmed", "term": term, "retmode": "json", "retmax": retmax},
            timeout=45,
        )
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(1.5 * attempt)
            continue
        r.raise_for_status()
        js = r.json().get("esearchresult", {})
        return js.get("idlist", []), int(js.get("count", 0))
    r.raise_for_status()

def efetch_batch(pmids):
    """Fetch PubMed XML in chunks of 100 with 429 retry."""
    articles = []
    pmids = list(dict.fromkeys(str(p) for p in pmids if p))
    for i in range(0, len(pmids), 100):
        chunk = pmids[i:i + 100]
        r = None
        for attempt in range(1, 7):
            time.sleep(0.6)
            r = requests.get(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                params={"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"},
                timeout=60,
            )
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(1.8 * attempt)
                continue
            r.raise_for_status()
            break
        root = ET.fromstring(r.text)
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//MedlineCitation/PMID", "")
            title = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
            journal = art.findtext(".//Journal/Title", "")
            journal_iso = art.findtext(".//Journal/ISOAbbreviation", "") or art.findtext(".//MedlineJournalInfo/MedlineTA", "")
            pub_year = art.findtext(".//JournalIssue/PubDate/Year") or ""
            if not pub_year:
                md = art.findtext(".//JournalIssue/PubDate/MedlineDate", "")
                m = re.search(r"(19|20)\d{2}", md)
                pub_year = m.group(0) if m else ""
            doi = ""
            pmcid = ""
            for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
                t = aid.attrib.get("IdType")
                if t == "doi":
                    doi = (aid.text or "").strip().lower()
                elif t == "pmc":
                    pmcid = (aid.text or "").strip()
            authors = []
            for au in art.findall(".//AuthorList/Author"):
                last = (au.findtext("LastName") or "").strip()
                fore = (au.findtext("ForeName") or "").strip()
                init = (au.findtext("Initials") or "").strip()
                affs = [a.text.strip() for a in au.findall("AffiliationInfo/Affiliation") if a.text and a.text.strip()]
                if last:
                    authors.append({
                        "full_name": f"{fore} {last}".strip(),
                        "last": last,
                        "fore": fore,
                        "initials": init,
                        "affs": affs,
                    })
            grants = [g.findtext("GrantID", "").strip() for g in art.findall(".//GrantList/Grant") if g.findtext("GrantID")]
            pub_types = [pt.text.strip() for pt in art.findall(".//PublicationTypeList/PublicationType") if pt.text]
            cc_list = []
            for cc in art.findall(".//CommentsCorrectionsList/CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if rt in ("ErratumIn", "RetractionIn", "ExpressionOfConcernIn", "PartialRetractionIn", "CorrectedandRepublishedIn"):
                    cc_list.append({
                        "ref_type": rt,
                        "ref_source": cc.findtext("RefSource", ""),
                        "pmid": cc.findtext("PMID", ""),
                    })
            articles.append({
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "journal": journal,
                "journal_iso": journal_iso,
                "year": int(pub_year) if pub_year.isdigit() else 0,
                "pub_types": pub_types,
                "authors": authors,
                "grants": grants,
                "corrections": cc_list,
            })
    return articles

def verify_pmc12823430_extra():
    """
    Quickly verify:
      1) Exact count of rows in PMC12823430 obeying Distance = 10.09 * Latency (+ const) across ALL 13 workbooks!
      2) Exact verification of MOESM16 Extended Data Fig. 2b vs 2c sorted-row constant shifts.
      3) Exact headers of MOESM17 Extended Data Fig. 3h-i Col 10 vs Col 11 (ratio=0.5) & MOESM14 Fig. 7c Col D vs E (+0.122731).
      4) Exact full text of Erratum 2 (Nature Neuroscience 10.1038/s41593-026-02356-3).
    """
    res = {}
    # 1) Full text of Nature Neurosci 2026 correction
    try:
        r = requests.get("https://www.nature.com/articles/s41593-026-02356-3", headers=HEADERS, timeout=40)
        html = r.text
        ps = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p)).strip() for p in re.findall(r"<p[^>]*>(.*?)</p>", html, re.S)]
        rel = [p for p in ps if ("Source Data" in p or "clerical" in p or "Fig." in p or "Correction to:" in p) and len(p) > 25]
        res["nat_neurosci_erratum_full"] = " || ".join(rel[:10])
    except Exception as e:
        res["nat_neurosci_erratum_full"] = f"err: {e}"

    # 2) Check affine 10.09x across ALL sheets of MOESM15, MOESM16, MOESM21 (and all other MOESM)
    affine_1009_hits = []
    for xp in sorted(SEED_DIR.glob("*.xlsx")):
        wb = openpyxl.load_workbook(xp, data_only=True, read_only=True)
        for sname in wb.sheetnames:
            ws = wb[sname]
            mat = [list(row) for row in ws.iter_rows(min_row=1, max_row=120, max_col=40, values_only=True)]
            # Find numeric rows
            row_map = {}
            for ri, row in enumerate(mat):
                nums = [(ci, float(v)) for ci, v in enumerate(row) if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))]
                if len(nums) >= 8:
                    lbl = " ".join(str(x).strip() for x in row[:3] if isinstance(x, str) and x.strip())[:40]
                    row_map[ri + 1] = (lbl, {c: v for c, v in nums})
            rkeys = sorted(row_map.keys())
            for i in range(len(rkeys)):
                r1 = rkeys[i]
                l1, d1 = row_map[r1]
                for j in range(i + 1, len(rkeys)):
                    r2 = rkeys[j]
                    l2, d2 = row_map[r2]
                    cc = sorted(set(d1.keys()) & set(d2.keys()))
                    if len(cc) < 8:
                        continue
                    v1 = np.array([d1[c] for c in cc])
                    v2 = np.array([d2[c] for c in cc])
                    if np.std(v1) < 1e-3 or np.std(v2) < 1e-3:
                        continue
                    # Test exact v2 - 10.09 * v1 == const
                    resid = np.round(v2 - 10.09 * v1, 4)
                    cnt = Counter(resid)
                    mode_c, n_m = cnt.most_common(1)[0]
                    if n_m >= 8 and n_m / len(cc) >= 0.75:
                        affine_1009_hits.append({
                            "file": xp.name,
                            "sheet": sname,
                            "row_latency": int(r1),
                            "lbl_latency": l1,
                            "row_dist": int(r2),
                            "lbl_dist": l2,
                            "same_day_pair": bool(l1 == l2 and (r2 - r1) == 31),
                            "n_match": int(n_m),
                            "n_total": int(len(cc)),
                            "intercept_c": float(mode_c),
                            "exact_zero_intercept": bool(abs(float(mode_c)) < 1e-4),
                        })
        wb.close()
    res["affine_1009_total_pairs"] = len(affine_1009_hits)
    direct_pairs = [h for h in affine_1009_hits if h["same_day_pair"]]
    res["affine_1009_direct_same_row_pairs"] = len(direct_pairs)
    by_sh = Counter((h["file"], h["sheet"]) for h in direct_pairs)
    res["affine_1009_direct_by_sheet"] = {f"{k[0]}::{k[1]}": v for k, v in sorted(by_sh.items())}
    res["affine_1009_zero_intercept_direct"] = sum(1 for h in direct_pairs if h["exact_zero_intercept"])
    res["affine_1009_nonzero_intercept_direct"] = sum(1 for h in direct_pairs if not h["exact_zero_intercept"])
    res["affine_1009_sample"] = direct_pairs[:30]

    # 3) Verify MOESM16 Extended Data Fig. 2b vs 2c sorted-row constant shifts
    p16 = SEED_DIR / "43587_2025_1028_MOESM16_ESM.xlsx"
    if p16.exists():
        wb = openpyxl.load_workbook(p16, data_only=True, read_only=True)
        def get_rows(shname):
            ws = wb[shname]
            out = {}
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=80, max_col=25, values_only=True), start=1):
                nums = [float(v) for v in row if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))]
                if len(nums) >= 8:
                    lbl = " ".join(str(x).strip() for x in row[:3] if isinstance(x, str) and x.strip())[:40]
                    # Only keep first 11 mouse data cols (exclude mean/SD/SEM at right if 14 cols)
                    # Let's inspect column headers to be exact!
                    out[ri] = (lbl, nums)
            return out
        # Read header rows of 2b and 2c
        hdr_2b = [list(r) for r in wb["Extended Data Fig. 2b"].iter_rows(min_row=1, max_row=5, max_col=20, values_only=True)]
        hdr_2c = [list(r) for r in wb["Extended Data Fig. 2c"].iter_rows(min_row=1, max_row=5, max_col=20, values_only=True)]
        res["moesm16_2b_headers"] = hdr_2b
        res["moesm16_2c_headers"] = hdr_2c
        # Mouse columns are cols 2..12 (11 mice) - verify by matching numeric length 11 before mean/SD/SEM
        r2b = get_rows("Extended Data Fig. 2b")
        r2c = get_rows("Extended Data Fig. 2c")
        shifts_2b_2c = []
        for rnum in sorted(set(r2b.keys()) & set(r2c.keys())):
            l1, n1 = r2b[rnum]
            l2, n2 = r2c[rnum]
            # take first 11 mouse values (skip mean/SD/SEM)
            if len(n1) >= 11 and len(n2) >= 11:
                a1 = np.sort(np.array(n1[:11]))
                a2 = np.sort(np.array(n2[:11]))
                ds = np.round(a2 - a1, 4)
                mode_d, nm = Counter(ds).most_common(1)[0]
                if nm >= 9:
                    shifts_2b_2c.append({
                        "row": rnum, "lbl_2b": l1, "lbl_2c": l2,
                        "n_match": nm, "n_mice": 11, "delta_sorted": float(mode_d),
                        "in_order_match": int(np.sum(np.abs((np.array(n2[:11]) - np.array(n1[:11])) - mode_d) < 1e-3)),
                    })
        res["moesm16_2b_vs_2c_sorted_shifts_count"] = len(shifts_2b_2c)
        res["moesm16_2b_vs_2c_sorted_shifts_sample"] = shifts_2b_2c[:15]
        wb.close()

    # 4) Inspect headers of MOESM17 Extended Data Fig. 3h-i and MOESM14 Fig. 7c
    p17 = SEED_DIR / "43587_2025_1028_MOESM17_ESM.xlsx"
    if p17.exists():
        wb = openpyxl.load_workbook(p17, data_only=True, read_only=True)
        ws = wb["Extended Data Fig. 3h-i"]
        res["moesm17_3hi_top"] = [list(r) for r in ws.iter_rows(min_row=1, max_row=40, max_col=16, values_only=True)]
        wb.close()

    p14 = SEED_DIR / "43587_2025_1028_MOESM14_ESM.xlsx"
    if p14.exists():
        wb = openpyxl.load_workbook(p14, data_only=True, read_only=True)
        ws = wb["Fig. 7c"]
        res["moesm14_7c_top"] = [list(r) for r in ws.iter_rows(min_row=1, max_row=20, max_col=12, values_only=True)]
        wb.close()

    return res

def load_rw_lookup():
    con = sqlite3.connect(f"file:{RW_DB}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    by_pmid = defaultdict(list)
    by_doi = defaultdict(list)
    total_rw = cur.execute("SELECT COUNT(*) FROM retractions").fetchone()[0]
    for row in cur.execute("SELECT record_id, title, journal, author, institution, retraction_date_iso, original_date_iso, original_doi_norm, original_pmid, retraction_nature, reason FROM retractions"):
        d = dict(row)
        p = (d["original_pmid"] or "").strip()
        if p and p != "0":
            by_pmid[p].append(d)
        doi = (d["original_doi_norm"] or "").strip().lower()
        if doi:
            by_doi[doi].append(d)

    # Full HUST / Tongji Medical College Retraction Watch audit
    hust_rows = [dict(r) for r in cur.execute("""
        SELECT record_id, title, subject, journal, author, institution, retraction_date_iso, original_date_iso,
               original_doi_norm, original_pmid, retraction_nature, reason
        FROM retractions
        WHERE lower(institution) LIKE '%huazhong university of science%'
           OR lower(institution) LIKE '%tongji medical college%'
           OR lower(institution) LIKE '%tongji hospital%wuhan%'
           OR lower(institution) LIKE '%union hospital%tongji%'
    """)]
    con.close()
    return total_rw, by_pmid, by_doi, hust_rows

def is_hust_aff(aff_list):
    s = " ".join(aff_list).lower()
    return ("huazhong university of science" in s or "tongji medical college" in s or "hust" in s)

def is_neuro_tongji_aff(aff_list):
    s = " ".join(aff_list).lower()
    kws = ["tongji", "pathophysiology", "neurobiology", "physiology", "brain", "anatomy", "basic medicine",
           "pharmacology", "neurology", "lym@hust.edu.cn", "neuroscience", "histology", "medical"]
    return any(k in s for k in kws)

def main():
    print("[1/5] Deep verification of PMC12823430 affine 10.09x lock & 2b-vs-2c shifts...")
    seed_extra = verify_pmc12823430_extra()
    print(f"  Direct same-group/same-day (r_dist = r_lat + 31) pairs obeying Distance = 10.09*Latency (+c): {seed_extra['affine_1009_direct_same_row_pairs']} (exact c=0: {seed_extra['affine_1009_zero_intercept_direct']}, nonzero c: {seed_extra['affine_1009_nonzero_intercept_direct']}; all cross-day pairs: {seed_extra['affine_1009_total_pairs']})")
    for k, v in seed_extra["affine_1009_direct_by_sheet"].items():
        print(f"    - {k}: {v} direct latency-distance row pairs")
    print(f"  MOESM16 2b vs 2c sorted-row constant shifts: {seed_extra.get('moesm16_2b_vs_2c_sorted_shifts_count', 0)}")
    print(f"  Nat Neurosci 2026 erratum text: {seed_extra['nat_neurosci_erratum_full'][:500]}")
    print(f"  MOESM17 3h-i ALL non-empty rows:")
    for ri, row in enumerate(seed_extra.get("moesm17_3hi_top", []), 1):
        if any(x is not None for x in row):
            print(f"    R{ri:2d}: {row[:15]}")
    print(f"  MOESM14 7c top 4 rows: {seed_extra.get('moesm14_7c_top', [])[:4]}")

    print("\n[2/5] Loading Retraction Watch SQLite & running HUST / Tongji Medical College audit...")
    total_rw, rw_by_pmid, rw_by_doi, hust_rw = load_rw_lookup()
    print(f"  RW total records: {total_rw} | HUST/Tongji RW records: {len(hust_rw)}")

    # Classify HUST retractions
    hust_medical = 0
    hust_biomed_total = 0
    hust_biomed_med = 0
    hust_basic_med = 0
    hust_pathophys_neuro = 0
    hust_2019_2026 = 0
    hust_med_2019_2026 = 0
    hust_reasons = Counter()
    ring1_name_rw_hits = []
    for r in hust_rw:
        inst = (r["institution"] or "").lower()
        subj = (r["subject"] or "").lower()
        auth = (r["author"] or "").lower()
        rdate = (r["retraction_date_iso"] or "")
        yr = int(rdate[:4]) if len(rdate) >= 4 and rdate[:4].isdigit() else 0
        is_med = any(k in inst for k in ["tongji medical", "tongji hospital", "union hospital", "school of basic medicine",
                                         "affiliated", "hospital", "medicine", "medical", "pharmacy", "nursing", "stomatology", "public health"])
        is_biomed = "(bls)" in subj or "(hsc)" in subj
        is_basic = any(k in inst for k in ["school of basic medicine", "basic medical sciences", "pathophysiology", "neurobiology", "anatomy", "pharmacology", "histology", "physiology"])
        is_pn = any(k in inst for k in ["pathophysiology", "neurobiology", "brain"])
        if is_med:
            hust_medical += 1
        if is_biomed:
            hust_biomed_total += 1
            if is_med:
                hust_biomed_med += 1
        if is_basic:
            hust_basic_med += 1
        if is_pn:
            hust_pathophys_neuro += 1
        if 2019 <= yr <= 2026:
            hust_2019_2026 += 1
            if is_med:
                hust_med_2019_2026 += 1
        for reason in (r["reason"] or "").split(";"):
            reason = reason.strip().lstrip("+")
            if reason:
                hust_reasons[reason] += 1
        if any(nm in auth for nm in ["youming lu", "you-ming lu", "lu, youming", "ling-qiang zhu", "lingqiang zhu", "zhu, ling-qiang", "zhu, lingqiang", "aodi he", "yuhang shen"]):
            ring1_name_rw_hits.append(r)

    print(f"  HUST All-Discipline Medical/Clinical units: {hust_medical}/{len(hust_rw)} ({100*hust_medical/max(1,len(hust_rw)):.1f}%)")
    print(f"  HUST Biomedical (BLS/HSC) Medical/Clinical units: {hust_biomed_med}/{hust_biomed_total} ({100*hust_biomed_med/max(1,hust_biomed_total):.1f}%)")
    print(f"  HUST School of Basic Medicine/preclinical: {hust_basic_med} | Pathophys/Neuro/Brain: {hust_pathophys_neuro}")
    print(f"  HUST 2019-2026 retractions: {hust_2019_2026} (Medical: {hust_med_2019_2026})")
    print(f"  Ring 1 core PI/co-first matches in HUST RW: {len(ring1_name_rw_hits)}")

    print("\n[3/5] Enumerating Ring 1 (2016-2026) via PubMed E-utilities (non-truncated full queries)...")
    q_lu_full, c_lu_full = esearch('("Lu, Youming"[au] OR "Lu, You-Ming"[au]) AND ("2016"[dp]:"2026"[dp])', 500)
    q_lu_init, c_lu_init = esearch('"Lu Y"[au] AND ("Tongji Medical College"[ad] OR "School of Basic Medicine"[ad]) AND ("Brain"[tiab] OR "Alzheimer"[tiab] OR "Tau"[tiab] OR "Neuron"[tiab] OR "Synap"[tiab] OR "Pathophysiology"[ad] OR "lym@hust.edu.cn"[ad]) AND ("2016"[dp]:"2026"[dp])', 300)
    q_zhu, c_zhu = esearch('("Zhu, Ling-Qiang"[au] OR "Zhu, Lingqiang"[au] OR "Zhu LQ"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "Tongji Medical College"[ad]) AND ("2016"[dp]:"2026"[dp])', 500)
    q_gr1, c_gr1 = esearch('82325017[gr] OR 82430044[gr] OR 32421003[gr] OR 82271486[gr]', 200)
    q_he, c_he = esearch('("He, Aodi"[au] OR "He A"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "Tongji Medical College"[ad]) AND ("2016"[dp]:"2026"[dp])', 100)
    q_shen, c_shen = esearch('("Shen, Yuhang"[au] OR "Shen, Yu-Hang"[au]) AND ("Huazhong University of Science and Technology"[ad] OR "Tongji Medical College"[ad]) AND ("2016"[dp]:"2026"[dp])', 100)
    q_dong, c_dong = esearch('"Dong, Zhiqiang"[au] AND ("Huazhong Agricultural"[ad] OR "Huazhong University"[ad]) AND ("2016"[dp]:"2026"[dp])', 100)

    print(f"  Raw PubMed counts: Lu_full={c_lu_full}, Lu_init_neuro={c_lu_init}, Zhu={c_zhu}, Grants={c_gr1}, AodiHe={c_he}, YuhangShen={c_shen}, ZhiqiangDong={c_dong}")

    raw_r1_pmids = list(dict.fromkeys(q_lu_full + q_lu_init + q_zhu + q_gr1 + q_he + q_shen + q_dong))
    print(f"  Fetching PubMed XML for {len(raw_r1_pmids)} candidate Ring 1 PMIDs...")
    r1_all = efetch_batch(raw_r1_pmids)

    # Strictly disambiguate Ring 1!
    ring1_papers = []
    ring1_pmids = set()
    coauthor_counter = Counter()
    coauthor_last_counter = Counter()

    for a in r1_all:
        if a["year"] < 2016 or a["year"] > 2026:
            # keep if grant 82325017
            if "82325017" not in a["grants"]:
                continue
        tags = []
        has_lu = False
        has_zhu = False
        has_he = False
        has_shen = False
        has_dong = False
        for au in a["authors"]:
            ln = au["last"].lower()
            fn = au["fore"].lower()
            affs = au["affs"]
            if ln == "lu" and (fn in ("youming", "you-ming", "you ming") or (fn in ("y", "y.") and is_hust_aff(affs) and is_neuro_tongji_aff(affs))):
                if is_hust_aff(affs) or not affs or "lym@hust.edu.cn" in " ".join(affs).lower():
                    has_lu = True
            if ln == "zhu" and (fn in ("ling-qiang", "lingqiang", "ling qiang", "l-q", "lq", "l q")):
                if is_hust_aff(affs) or not affs:
                    has_zhu = True
            if ln == "he" and fn in ("aodi", "ao-di"):
                has_he = True
            if ln == "shen" and fn in ("yuhang", "yu-hang") and is_hust_aff(affs):
                has_shen = True
            if ln == "dong" and fn in ("zhiqiang", "zhi-qiang"):
                has_dong = True

        matched_grants = [g for g in a["grants"] if g in ("82325017", "82430044", "32421003", "82271486")]
        if has_lu:
            tags.append("Youming_Lu")
        if has_zhu:
            tags.append("LingQiang_Zhu")
        if matched_grants:
            tags.append("Grants:" + ",".join(matched_grants))
        if has_he:
            tags.append("Aodi_He")
        if has_shen:
            tags.append("Yuhang_Shen")
        if has_dong and (has_lu or has_zhu or "alzheimer" in a["title"].lower() or "brain" in a["title"].lower() or "neuro" in a["title"].lower()):
            tags.append("Zhiqiang_Dong_HZAU")

        if not tags:
            continue
        # Exclude pure Erratum/Correction notices from main paper count (track separately!)
        is_notice = any(pt in ("Published Erratum", "Retraction of Publication", "Expression of Concern") for pt in a["pub_types"])

        rw_hits = rw_by_pmid.get(a["pmid"], []) + rw_by_doi.get(a["doi"], [])
        a["ring"] = "Ring1_Notice" if is_notice else "Ring1"
        a["ring1_tags"] = tags
        a["rw_hits"] = rw_hits
        ring1_papers.append(a)
        ring1_pmids.add(a["pmid"])

        if not is_notice and (has_lu or has_zhu):
            for idx_au, au in enumerate(a["authors"]):
                nm = au["full_name"]
                if nm.lower() in ("youming lu", "you-ming lu", "ling-qiang zhu", "lingqiang zhu", "aodi he", "yuhang shen", "zhiqiang dong", "qifa zhang"):
                    continue
                if is_hust_aff(au["affs"]):
                    coauthor_counter[nm] += 1
                    if idx_au >= len(a["authors"]) - 2:
                        coauthor_last_counter[nm] += 1

    r1_orig = [p for p in ring1_papers if p["ring"] == "Ring1"]
    r1_lu = [p for p in r1_orig if "Youming_Lu" in p["ring1_tags"]]
    r1_zhu = [p for p in r1_orig if "LingQiang_Zhu" in p["ring1_tags"]]
    r1_both = [p for p in r1_orig if "Youming_Lu" in p["ring1_tags"] and "LingQiang_Zhu" in p["ring1_tags"]]
    r1_errata = [p for p in r1_orig if p["corrections"]]
    r1_rw = [p for p in r1_orig if p["rw_hits"]]
    print(f"  Disambiguated Ring 1 original papers (2016-2026): {len(r1_orig)} (Youming Lu={len(r1_lu)}, Ling-Qiang Zhu={len(r1_zhu)}, Joint={len(r1_both)})")
    print(f"  Ring 1 papers with PubMed Errata/Retractions: {len(r1_errata)} | RW hits: {len(r1_rw)}")
    for p in r1_errata:
        print(f"    R1 ERRATUM: PMID={p['pmid']} ({p['year']} {p['journal_iso']}) DOI={p['doi']} tags={p['ring1_tags']} corr={p['corrections']}")

    # Top co-authors for Ring 2
    print("\n[4/5] Identifying Ring 2 Core HUST Collaborators & Enumerating their OTHER papers...")
    top_co = [(nm, cnt, coauthor_last_counter[nm]) for nm, cnt in coauthor_counter.most_common(30)]
    for nm, cnt, lcnt in top_co[:18]:
        print(f"    Co-author: {nm:22s} | total_R1={cnt:3d} | senior_on_R1={lcnt:2d}")

    # Pick top HUST faculty collaborators (excluding generic ambiguous names unless full name matches & HUST Tongji)
    # Prioritize senior faculty with >=4 joint papers with Lu/Zhu who run active HUST labs
    ring2_targets = [nm for nm, cnt, _ in top_co if cnt >= 5 and len(nm.split()) == 2 and len(nm.split()[0]) >= 3][:10]
    print("  Selected Ring 2 core collaborator targets:", ring2_targets)

    r2_candidate_pmids = []
    for nm in ring2_targets:
        parts = nm.split()
        q = f'"{parts[-1]}, {parts[0]}"[au] AND ("Huazhong University of Science and Technology"[ad] OR "Tongji Medical College"[ad]) AND ("2016"[dp]:"2026"[dp]) AND (Nature[ta] OR "Nat Commun"[ta] OR "Nat Neurosci"[ta] OR "Nat Aging"[ta] OR "Nat Med"[ta] OR "Nat Cell Biol"[ta] OR "Nat Metab"[ta] OR "Cell Discov"[ta] OR "Mol Psychiatry"[ta] OR "Signal Transduct Target Ther"[ta] OR "Mol Neurodegener"[ta] OR "Cell Death Differ"[ta] OR "Cell Death Dis"[ta] OR "Transl Psychiatry"[ta] OR "Alzheimers Res Ther"[ta] OR "J Neuroinflammation"[ta] OR "NPJ"[ta] OR "Commun Biol"[ta] OR "Sci Adv"[ta] OR "Adv Sci"[ta])'
        ids, cnt = esearch(q, 100)
        print(f"    Ring 2 query {nm}: {cnt} hits (fetched {len(ids)})")
        r2_candidate_pmids.extend(ids)

    r2_candidate_pmids = [p for p in dict.fromkeys(r2_candidate_pmids) if p not in ring1_pmids]
    print(f"  Fetching PubMed XML for {len(r2_candidate_pmids)} Ring 2 candidate PMIDs...")
    r2_fetched = efetch_batch(r2_candidate_pmids)
    ring2_papers = []
    ring2_pmids = set()
    r2_target_set = {nm.lower() for nm in ring2_targets}
    for a in r2_fetched:
        is_notice = any(pt in ("Published Erratum", "Retraction of Publication", "Expression of Concern") for pt in a["pub_types"])
        if is_notice:
            continue
        matched = [au["full_name"] for au in a["authors"] if au["full_name"].lower() in r2_target_set and is_hust_aff(au["affs"])]
        if not matched:
            continue
        a["ring"] = "Ring2"
        a["ring2_collaborators"] = matched
        a["rw_hits"] = rw_by_pmid.get(a["pmid"], []) + rw_by_doi.get(a["doi"], [])
        ring2_papers.append(a)
        ring2_pmids.add(a["pmid"])

    print(f"  Verified Ring 2 (non-Ring-1) Nature/Springer/OA papers: {len(ring2_papers)} | Errata: {sum(1 for p in ring2_papers if p['corrections'])} | RW: {sum(1 for p in ring2_papers if p['rw_hits'])}")
    for p in ring2_papers:
        if p["corrections"] or p["rw_hits"]:
            print(f"    R2 SIGNAL: PMID={p['pmid']} ({p['year']} {p['journal_iso']}) collabs={p['ring2_collaborators']} corr={p['corrections']} rw={len(p['rw_hits'])}")

    print("\n[5/5] Enumerating Ring 3 (HUST Tongji Medical College / School of Basic Medicine, 2019-2026 OTHER-Lab Baseline)...")
    q_r3 = '("Tongji Medical College"[ad] OR "School of Basic Medicine"[ad]) AND "Huazhong University of Science and Technology"[ad] AND ("2019"[dp]:"2026"[dp]) AND ("Nat Commun"[ta] OR "Nature"[ta] OR "Nat Aging"[ta] OR "Nat Neurosci"[ta] OR "Nat Med"[ta] OR "Nat Cell Biol"[ta] OR "Nat Metab"[ta] OR "Nat Immunol"[ta] OR "Nat Chem Biol"[ta] OR "Nat Struct Mol Biol"[ta] OR "Nat Biomed Eng"[ta] OR "Nat Cancer"[ta] OR "Nat Cardiovasc Res"[ta] OR "Cell Discov"[ta]) NOT Review[pt] NOT "Published Erratum"[pt]'
    r3_ids, r3_total_count = esearch(q_r3, 200)
    print(f"  Ring 3 PubMed Nature Portfolio total (2019-2026): {r3_total_count} (fetched {len(r3_ids)})")
    r3_cand_ids = [p for p in r3_ids if p not in ring1_pmids and p not in ring2_pmids]
    # Sample across the list (take first 90 to ensure >= 35 distinct OTHER-lab PIs with downloadable Source Data .xlsx)
    r3_fetched = efetch_batch(r3_cand_ids[:90])

    # Strictly exclude ANY paper where Youming Lu, Ling-Qiang Zhu, or Ring 2 targets appear, AND diversify across last authors!
    excluded_last_full = {"youming lu", "you-ming lu", "ling-qiang zhu", "lingqiang zhu", "aodi he", "yuhang shen"} | r2_target_set
    ring3_papers = []
    seen_last_authors = Counter()
    for a in r3_fetched:
        if any(pt in ("Published Erratum", "Retraction of Publication", "Review") for pt in a["pub_types"]):
            continue
        au_names = {au["full_name"].lower() for au in a["authors"]}
        if au_names & excluded_last_full:
            continue
        if not a["doi"].startswith("10.1038/"):
            continue
        # Ensure last author is affiliated with HUST Tongji Medical College (true HUST-led lab, not peripheral collaboration!)
        if not a["authors"]:
            continue
        last_au = a["authors"][-1]
        if not is_hust_aff(last_au["affs"]):
            continue
        # Cap at 2 papers per OTHER PI to maximize lab diversity (target 30-45 papers across 25-35 distinct OTHER labs!)
        la_key = last_au["full_name"].lower()
        if seen_last_authors[la_key] >= 2:
            continue
        seen_last_authors[la_key] += 1
        a["ring"] = "Ring3_OtherLab"
        a["last_author"] = last_au["full_name"]
        a["rw_hits"] = rw_by_pmid.get(a["pmid"], []) + rw_by_doi.get(a["doi"], [])
        ring3_papers.append(a)
        if len(ring3_papers) >= 45:
            break

    print(f"  Selected Ring 3 OTHER-lab HUST Tongji papers: {len(ring3_papers)} across {len(seen_last_authors)} distinct OTHER PIs!")
    print(f"  Ring 3 Errata: {sum(1 for p in ring3_papers if p['corrections'])} | RW: {sum(1 for p in ring3_papers if p['rw_hits'])}")

    # Check how many Ring 1 papers are in Springer Nature (10.1038 / 10.1186 / 10.1007) vs Wiley/Elsevier/Other
    r1_doi_prefix = Counter(p["doi"].split("/")[0] if "/" in p["doi"] else "none" for p in r1_orig)
    print("\n  Ring 1 DOI prefix breakdown:", dict(r1_doi_prefix))

    out_data = {
        "seed_extra_verification": seed_extra,
        "rw_hust_summary": {
            "rw_total_db": total_rw,
            "hust_total_retractions": len(hust_rw),
            "hust_medical_clinical_retractions": hust_medical,
            "hust_medical_share_pct": round(100.0 * hust_medical / max(1, len(hust_rw)), 2),
            "hust_biomed_total_retractions": hust_biomed_total,
            "hust_biomed_medical_retractions": hust_biomed_med,
            "hust_biomed_medical_share_pct": round(100.0 * hust_biomed_med / max(1, hust_biomed_total), 2),
            "hust_basic_medicine_retractions": hust_basic_med,
            "hust_pathophys_neuro_brain_retractions": hust_pathophys_neuro,
            "hust_2019_2026_retractions": hust_2019_2026,
            "hust_medical_2019_2026_retractions": hust_med_2019_2026,
            "top_reasons": hust_reasons.most_common(15),
            "ring1_core_rw_hits": ring1_name_rw_hits,
        },
        "ring1_counts": {
            "total_original_2016_2026": len(r1_orig),
            "youming_lu": len(r1_lu),
            "lingqiang_zhu": len(r1_zhu),
            "joint_lu_zhu": len(r1_both),
            "errata_count": len(r1_errata),
            "rw_count": len(r1_rw),
            "doi_prefixes": dict(r1_doi_prefix),
        },
        "ring2_targets": ring2_targets,
        "ring2_count": len(ring2_papers),
        "ring3_pubmed_total_2019_2026": r3_total_count,
        "ring3_selected_papers": len(ring3_papers),
        "ring3_distinct_other_pis": len(seen_last_authors),
        "ring1_papers": ring1_papers,
        "ring2_papers": ring2_papers,
        "ring3_papers": ring3_papers,
    }
    out_path = OUT_DIR / "step3_rings_enumerated.json"
    out_path.write_text(json.dumps(out_data, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"\nSaved {out_path}")

    # Print Ring 1 Springer/Nature/BMC/PMC OA papers list
    print("\n================ RING 1 NATURE / SPRINGER / BMC / ADV SCI PAPERS (2016-2026) ================")
    for p in sorted(r1_orig, key=lambda x: (-x["year"], x["pmid"])):
        if p["doi"].startswith(("10.1038/", "10.1186/", "10.1007/")) or p["pmcid"]:
            corr_flag = f" [ERRATUM:{len(p['corrections'])}]" if p["corrections"] else ""
            print(f"  {p['year']} | {p['pmid']} | {p['pmcid']:11s} | {p['doi']:34s} | {p['journal_iso']:22s} | {','.join(p['ring1_tags'])}{corr_flag}")

if __name__ == "__main__":
    main()
