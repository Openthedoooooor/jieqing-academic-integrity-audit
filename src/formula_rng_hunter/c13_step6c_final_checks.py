#!/usr/bin/env python3
"""
Team C13 Step 6C: Final Disambiguation & Loose-End Verification Script:
  1. Complete inspection of Ring 1 PMID 40210897 (Fig 1c vs 1d full diff, Fig 4k vs SFig 15d exact affine check,
     plus check ALL other sheets of 40210897 for hidden/additional clones or SEM locks).
  2. Check Ring 1 PMID 33771994 & PMID 41254283 docProps + verify no missed L1 in them.
  3. Disambiguate EXACT department/PI affiliation of ALL 12 Ring 2 papers (separating true Tongji Neuro/Pathophys
     collaborators from HUST name homonyms like Dan Liu @ CLST / Hao Li @ Optoelectronics!).
  4. Retry fetching Nature Fig. 5 caption for PMID 41781710 (s41590-026-02456-z) + all 11 Ring 1 Errata notices
     with robust SSL/429 retry.
  5. Check MOESM6 Fig 1a headers in PMID 39134903 & MOESM5/10 headers in PMID 42722888.
"""
import json
import math
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import numpy as np
import openpyxl
import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
STEP3 = json.loads((OUT_DIR / "step3_rings_enumerated.json").read_text(encoding="utf-8"))
STEP4 = json.loads((OUT_DIR / "step4_harvest_manifest.json").read_text(encoding="utf-8"))
STEP5 = json.loads((OUT_DIR / "step5_sweep_results.json").read_text(encoding="utf-8"))

META = {}
for k in ("ring1_papers", "ring2_papers", "ring3_papers"):
    for p in STEP3.get(k, []):
        META[str(p["pmid"])] = p

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"}

def robust_get(url, params=None, tries=5):
    for i in range(1, tries + 1):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=35)
            if r.status_code == 200:
                return r
            time.sleep(1.5 * i)
        except Exception as e:
            if i == tries:
                raise e
            time.sleep(2.0 * i)
    return None

def main():
    out = {}

    print("=== 1. DEEP AUDIT OF RING 1 PMID 40210897 (Youming Lu + Aodi He, Nat Commun 2025) ===")
    p402 = OUT_DIR / "ring1_xlsx/40210897_10.1038_s41467-025-58591-y/41467_2025_58591_MOESM6_ESM.xlsx"
    wb = openpyxl.load_workbook(p402, data_only=True, read_only=True)
    # (a) Fig 1c vs Fig 1d full comparison (Groups 1, 2, 3)
    ws1 = wb["Figure 1"]
    m1 = [list(r) for r in ws1.iter_rows(min_row=1, max_row=120, max_col=6, values_only=True)]
    g1_1c = [m1[r][0] for r in range(35, 48)]
    g2_1c = [m1[r][1] for r in range(35, 59)]
    g3_1c = [m1[r][2] for r in range(35, 48)]
    g_1d_x = [m1[r][0] for r in range(62, 112)]
    g_1d_y = [m1[r][1] for r in range(62, 112)]
    print(f"  Fig.1c counts: G1={len(g1_1c)}, G2={len(g2_1c)}, G3={len(g3_1c)} (sum={len(g1_1c)+len(g2_1c)+len(g3_1c)}) | Fig.1d len={len(g_1d_y)}")
    c_concat = g1_1c + g2_1c + g3_1c
    diffs_1cd = []
    for idx, (a, b) in enumerate(zip(c_concat, g_1d_y)):
        if a is not None and b is not None:
            d = round(float(b) - float(a), 6)
            if abs(d) > 1e-6:
                diffs_1cd.append((idx + 1, round(float(g_1d_x[idx]), 4) if g_1d_x[idx] is not None else None, round(float(a), 4), round(float(b), 4), d))
    print(f"  Fig.1c vs Fig.1d exact matches: {len(c_concat) - len(diffs_1cd)}/{len(c_concat)} | MODIFIED points: {len(diffs_1cd)}")
    for item in diffs_1cd:
        print(f"    pt#{item[0]:2d} (X={item[1]}): Fig.1c={item[2]} -> Fig.1d={item[3]} (delta={item[4]:+.4f})")

    # (b) Fig 4k ACSF (A22:A31) vs S Fig 15d CMS (B23:B34)
    ws4 = wb["Figure 4"]
    m4 = [list(r) for r in ws4.iter_rows(min_row=20, max_row=34, max_col=5, values_only=True)]
    acsf_4k = [float(m4[r][0]) for r in range(2, 12)]  # R22..R31
    ws15 = wb["Supplementary Figure 15"]
    m15 = [list(r) for r in ws15.iter_rows(min_row=21, max_row=36, max_col=5, values_only=True)]
    cms_15d = [float(m15[r][1]) for r in range(2, 14)]  # R23..R34
    print("\n  Fig.4k ACSF (A22:A29) vs S Fig.15d CMS (B27:B34) exact affine test (0.60 * x + 5.0):")
    for k in range(8):
        x = acsf_4k[k]
        y = cms_15d[k + 4]
        pred = 0.60 * x + 5.0
        print(f"    k={k+1}: A{22+k}={x:.4f} -> 0.60*x+5 = {pred:.4f} | actual B{27+k}={y:.2f} | err={y - pred:+.4f}")

    # (c) Check ALL sheets of 40210897 for ANY OTHER Mean/SEM columns (including case/spaces)
    print("\n  Checking ALL sheets of 40210897 for Mean/SEM ratio:")
    for sn in wb.sheetnames:
        ws = wb[sn]
        mat = [list(r) for r in ws.iter_rows(min_row=1, max_row=250, max_col=25, values_only=True)]
        for ri, row in enumerate(mat[:20]):
            for ci, val in enumerate(row):
                if isinstance(val, str) and "mean" in val.strip().lower() and ci + 1 < len(row) and isinstance(row[ci + 1], str) and "sem" in row[ci + 1].strip().lower():
                    pts = []
                    for rr in range(ri + 1, len(mat)):
                        if ci + 1 < len(mat[rr]):
                            mv, sv = mat[rr][ci], mat[rr][ci + 1]
                            if isinstance(mv, (int, float)) and isinstance(sv, (int, float)) and abs(mv) > 1e-6 and sv > 1e-9:
                                pts.append(abs(mv) / sv)
                    if len(pts) >= 5:
                        arr = np.array(pts)
                        print(f"    {sn} R{ri+1}C{ci+1}: n={len(pts)}, min={arr.min():.4f}, median={np.median(arr):.4f}, max={arr.max():.4f}, std={arr.std():.5f}")
    wb.close()

    # Check docProps of 40210897 and 41254283
    for label, fp in [
        ("40210897_MOESM6", p402),
        ("41254283_MOESM6", OUT_DIR / "ring1_xlsx/41254283_10.1038_s41593-025-02137-4/41593_2025_2137_MOESM6_ESM.xlsx"),
        ("41254283_MOESM5", OUT_DIR / "ring1_xlsx/41254283_10.1038_s41593-025-02137-4/41593_2025_2137_MOESM5_ESM.xlsx"),
        ("33771994_MOESM5", OUT_DIR / "ring1_xlsx/33771994_10.1038_s41467-021-22196-y/41467_2021_22196_MOESM5_ESM.xlsx"),
    ]:
        if fp.exists():
            dp = {}
            with zipfile.ZipFile(fp, "r") as zf:
                if "docProps/core.xml" in zf.namelist():
                    root = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in root.iter():
                        t = el.tag.split("}")[-1]
                        if t in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                            dp[t] = el.text.strip()
            print(f"  docProps [{label}]: {dp}")

    print("\n=== 2. CHECK 33771994 (Nat Commun 2021) LARGEST VE DUPLICATES (NON-S3/S6) ===")
    for rec in STEP5["records"]:
        if rec["pmid"] == "33771994":
            non_replot = []
            for h in rec["ve_hits"]:
                title = h.get("title", "")
                if ("Figure 3!" in title and "Figure S3!" in title) or ("Figure 6!" in title and "Figure S6!" in title):
                    continue
                if h.get("category") == "excel_tier1_exact_duplicate":
                    non_replot.append(title)
            print(f"  33771994 non-(Fig3/S3, Fig6/S6) Tier-1 hits: {len(non_replot)}")
            for t in non_replot[:15]:
                print("   ", t)

    print("\n=== 3. DISAMBIGUATE ALL 12 HARVESTED RING 2 PAPERS (TRUE TONGJI COLLAB VS HOMONYM) ===")
    r2_pmids = sorted({r["pmid"] for r in STEP5["records"] if r["ring"] == "Ring2"})
    r2_disambig = []
    for pmid in r2_pmids:
        m = META.get(pmid, {})
        collabs = m.get("ring2_collaborators", [])
        collab_affs = []
        for au in m.get("authors", []):
            if au["full_name"] in collabs:
                collab_affs.append((au["full_name"], au["affs"]))
        last_au = m["authors"][-1] if m.get("authors") else {"full_name": "", "affs": []}
        print(f"  R2 PMID={pmid} | {m.get('year')} {m.get('journal_iso')} | DOI={m.get('doi')}")
        print(f"     Last={last_au['full_name']} | {last_au['affs'][:1]}")
        for cn, caff in collab_affs:
            print(f"     Matched '{cn}': {caff[:2]}")
        r2_disambig.append({"pmid": pmid, "doi": m.get("doi"), "year": m.get("year"), "journal": m.get("journal_iso"), "last_author": last_au["full_name"], "last_aff": last_au["affs"][:1], "matched_collabs": collab_affs})
    out["ring2_disambiguation"] = r2_disambig

    print("\n=== 4. CHECK MOESM6 Fig 1a HEADERS IN PMID 39134903 (Nat Metab 2024) ===")
    p391_6 = OUT_DIR / "ring2_xlsx/39134903_10.1038_s42255-024-01093-w/42255_2024_1093_MOESM6_ESM.xlsx"
    if p391_6.exists():
        wb = openpyxl.load_workbook(p391_6, data_only=True, read_only=True)
        ws = wb["Fig 1a"]
        for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=15, min_col=35, max_col=58, values_only=True), 1):
            if any(x is not None for x in row):
                print(f"  R{ri:2d} (C35..C58): {list(row)}")
        wb.close()

    print("\n=== 5. RETRY NATURE FIG. 5 CAPTION FOR PMID 41781710 (s41590-026-02456-z) ===")
    try:
        r = robust_get("https://www.nature.com/articles/s41590-026-02456-z")
        if r:
            # Find Fig. 5 caption
            m_cap = re.search(r"Fig\.\s*5:.*?</figcaption>", r.text, re.S)
            if not m_cap:
                m_cap = re.search(r"id=\"Fig5\".*?</figure>", r.text, re.S)
            if m_cap:
                txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m_cap.group(0))).strip()
                print("  Fig. 5 Caption:", txt[:1500])
                out["pmid_41781710_fig5_caption"] = txt[:1500]
            else:
                print("  Fig. 5 caption pattern not found in HTML (len=", len(r.text), ")")
    except Exception as e:
        print("  41781710 Nature fetch failed:", e)

    print("\n=== 6. RETRY ALL 11 RING 1 ERRATA DETAILS (PUBMED + NATURE HTML) ===")
    err_items = [
        ("41254283", "42386951", "10.1038/s41593-026-02356-3"),
        ("39160208", "40087265", "10.1038/s41421-025-00782-4"),
        ("34702328", "37189202", "10.1186/s13024-023-00607-6"),
        ("33398092", "38575681", "10.1038/s41418-024-01290-w"),
        ("33068460", "39945592", "10.1111/acel.70006"),
        ("32222058", "33725427", "10.1111/acel.13327"),
        ("31959917", "33707743", "10.1038/s41422-021-00492-y"),
        ("28597200", "28688002", "10.1007/s12035-017-0672-6"),
        ("27955702", "28279228", "10.1186/s40478-017-0423-y"),
        ("40549156", "41236543", "10.1007/s00018-025-05914-3"),
        ("38086513", "39971677", "10.1016/j.jep.2025.119505"),
    ]
    err_details = []
    for orig_p, err_p, err_doi in err_items:
        rec = {"orig_pmid": orig_p, "err_pmid": err_p, "err_doi": err_doi, "snippet": ""}
        try:
            if err_doi.startswith("10.1038/"):
                slug = err_doi.split("10.1038/", 1)[1]
                rr = robust_get(f"https://www.nature.com/articles/{slug}", tries=3)
                if rr:
                    ps = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p)).strip() for p in re.findall(r"<p[^>]*>(.*?)</p>", rr.text, re.S)]
                    rel = [p for p in ps if len(p) > 40 and not p.startswith(("Thank you", "You have full", "Sign up", "By submitting", "Get the most"))]
                    rec["snippet"] = " | ".join(rel[:4])[:600]
            elif err_doi.startswith(("10.1186/", "10.1007/")):
                rr = robust_get(f"https://link.springer.com/article/{err_doi}", tries=3)
                if rr:
                    ps = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p)).strip() for p in re.findall(r"<p[^>]*>(.*?)</p>", rr.text, re.S)]
                    rel = [p for p in ps if len(p) > 40 and ("error" in p.lower() or "fig" in p.lower() or "image" in p.lower() or "correct" in p.lower() or "author" in p.lower() or "replace" in p.lower() or "funding" in p.lower() or "grant" in p.lower())]
                    rec["snippet"] = " | ".join(rel[:3])[:500]
            else:
                # PubMed efetch single
                rr = robust_get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pubmed", "id": err_p, "retmode": "xml"}, tries=3)
                if rr:
                    root = ET.fromstring(rr.text)
                    ab = " ".join("".join(x.itertext()) for x in root.findall(".//AbstractText"))
                    ti = "".join(root.find(".//ArticleTitle").itertext()) if root.find(".//ArticleTitle") is not None else ""
                    rec["snippet"] = (ti + " | " + ab)[:500]
        except Exception as e:
            rec["snippet"] = f"fetch_err: {type(e).__name__}"
        err_details.append(rec)
        print(f"  orig={orig_p} err={err_p} ({err_doi}): {rec['snippet'][:180]}")
    out["ring1_errata_details"] = err_details

    # Also check ALL 32 Ring 3 papers' distinct last authors & clean status!
    r3_pmids = sorted({r["pmid"] for r in STEP5["records"] if r["ring"] == "Ring3_OtherLab"})
    r3_list = []
    for pmid in r3_pmids:
        m = META.get(pmid, {})
        la = m["authors"][-1]["full_name"] if m.get("authors") else ""
        la_aff = m["authors"][-1]["affs"][0] if (m.get("authors") and m["authors"][-1]["affs"]) else ""
        r3_list.append({"pmid": pmid, "doi": m.get("doi"), "year": m.get("year"), "journal": m.get("journal_iso"), "last_author": la, "last_aff": la_aff})
    out["ring3_audited_papers"] = r3_list

    (OUT_DIR / "step6c_final_checks.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nSaved step6c_final_checks.json")

if __name__ == "__main__":
    main()
