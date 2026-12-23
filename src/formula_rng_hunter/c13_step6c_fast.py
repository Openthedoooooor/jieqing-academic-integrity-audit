#!/usr/bin/env python3
"""
Team C13 Step 6C-Fast: Complete Offline Cell-by-Cell Verification + Fast NCBI/EuropePMC Metadata Fetch.
Zero nature.com TLS hangs!
"""
import json
import math
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import numpy as np
from scipy import stats
import openpyxl
import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
STEP3 = json.loads((OUT_DIR / "step3_rings_enumerated.json").read_text(encoding="utf-8"))
STEP5 = json.loads((OUT_DIR / "step5_sweep_results.json").read_text(encoding="utf-8"))

META = {}
for k in ("ring1_papers", "ring2_papers", "ring3_papers"):
    for p in STEP3.get(k, []):
        META[str(p["pmid"])] = p


def get_docprops(fp: Path) -> dict:
    dp = {}
    if not fp.exists():
        return dp
    with zipfile.ZipFile(fp, "r") as zf:
        if "docProps/core.xml" in zf.namelist():
            root = ET.fromstring(zf.read("docProps/core.xml"))
            for el in root.iter():
                t = el.tag.split("}")[-1]
                if t in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                    dp[t] = el.text.strip()
    return dp


def main():
    out = {}

    # 1. RING 1 PMID 40210897: Fig 1c vs 1d Pearson r/p BEFORE vs AFTER edits + Fig 4k/SFig 15d + Fig 8d headers
    print("=== 1. RING 1 PMID 40210897 COMPLETE QUANTITATIVE VERIFICATION ===")
    p402 = OUT_DIR / "ring1_xlsx/40210897_10.1038_s41467-025-58591-y/41467_2025_58591_MOESM6_ESM.xlsx"
    wb = openpyxl.load_workbook(p402, data_only=True, read_only=True)
    ws1 = wb["Figure 1"]
    m1 = [list(r) for r in ws1.iter_rows(min_row=1, max_row=120, max_col=6, values_only=True)]
    print("  Fig 1 header rows R32..R37:", m1[31:37])
    print("  Fig 1d header rows R59..R65:", m1[58:65])
    g1_1c = [float(m1[r][0]) for r in range(35, 48)]
    g2_1c = [float(m1[r][1]) for r in range(35, 59)]
    g3_1c = [float(m1[r][2]) for r in range(35, 48)]
    y_orig = np.array(g1_1c + g2_1c + g3_1c)
    x_1d = np.array([float(m1[r][0]) for r in range(62, 112)])
    y_edit = np.array([float(m1[r][1]) for r in range(62, 112)])
    r_orig, p_orig = stats.pearsonr(x_1d, y_orig)
    r_edit, p_edit = stats.pearsonr(x_1d, y_edit)
    print(f"  Fig.1d Pearson correlation BEFORE edits (using Fig.1c Y): r={r_orig:.6f}, R2={r_orig**2:.6f}, p={p_orig:.3e}")
    print(f"  Fig.1d Pearson correlation AFTER  edits (actual Fig.1d Y): r={r_edit:.6f}, R2={r_edit**2:.6f}, p={p_edit:.3e}")

    ws4 = wb["Figure 4"]
    m4 = [list(r) for r in ws4.iter_rows(min_row=18, max_row=33, max_col=6, values_only=True)]
    print("  Fig 4k rows R18..R32:")
    for idx, row in enumerate(m4, 18):
        if any(x is not None for x in row):
            print(f"    R{idx:2d}: {row}")
    ws15 = wb["Supplementary Figure 15"]
    m15 = [list(r) for r in ws15.iter_rows(min_row=20, max_row=36, max_col=6, values_only=True)]
    print("  S Fig 15d rows R20..R35:")
    for idx, row in enumerate(m15, 20):
        if any(x is not None for x in row):
            print(f"    R{idx:2d}: {row}")
    ws8 = wb["Figure 8"]
    m8 = [list(r) for r in ws8.iter_rows(min_row=1, max_row=12, max_col=12, values_only=True)]
    print("  Fig 8 rows R1..R12:")
    for idx, row in enumerate(m8, 1):
        if any(x is not None for x in row):
            print(f"    R{idx:2d}: {row[:8]}")
    wb.close()
    out["pmid_40210897"] = {
        "docProps": get_docprops(p402),
        "fig1d_pearson_before": {"r": float(r_orig), "r2": float(r_orig**2), "p": float(p_orig)},
        "fig1d_pearson_after": {"r": float(r_edit), "r2": float(r_edit**2), "p": float(p_edit)},
    }

    # 2. RING 1 PMID 33771994 (Nat Commun 2021): CHECK THOSE NON-S3/S6 TIER-1 DUPLICATES!
    print("\n=== 2. RING 1 PMID 33771994 (Nat Commun 2021) VERIFY NON-S3/S6 DUPLICATES ===")
    p337 = OUT_DIR / "ring1_xlsx/33771994_10.1038_s41467-021-22196-y/41467_2021_22196_MOESM5_ESM.xlsx"
    wb = openpyxl.load_workbook(p337, data_only=True, read_only=True)
    for sn, r1, r2, c1, c2 in [
        ("Figure 1", 23, 30, 14, 20),
        ("Figure 5", 19, 31, 1, 28),
        ("Figure 4", 1, 5, 17, 28),
        ("Figure 6", 25, 30, 1, 12),
        ("Figure S7", 1, 5, 1, 12),
        ("Figure S8", 26, 31, 1, 12),
    ]:
        ws = wb[sn]
        print(f"  [{sn} R{r1}..R{r2}, C{c1}..C{c2}]:")
        for ri, row in enumerate(ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True), r1):
            if any(x is not None for x in row):
                print(f"    R{ri:2d}: {[round(x, 4) if isinstance(x, float) else x for x in row[:14]]}")
    wb.close()

    # 3. RING 3 PMID 41781710 (Nature Immunology 2026): Full MOESM12 inspection + PMC13132721 caption via EuropePMC/NCBI
    print("\n=== 3. RING 3 PMID 41781710 (Nat Immunol 2026) MOESM12 + PMC13132721 FIG 5 CAPTION ===")
    p417 = OUT_DIR / "ring3_xlsx/41781710_10.1038_s41590-026-02456-z/41590_2026_2456_MOESM12_ESM.xlsx"
    wb = openpyxl.load_workbook(p417, data_only=True, read_only=True)
    print("  MOESM12 sheets:", wb.sheetnames, "| docProps:", get_docprops(p417))
    for sn in ["5d", "5i"]:
        if sn in wb.sheetnames:
            ws = wb[sn]
            print(f"  Sheet '{sn}':")
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=15, max_col=8, values_only=True), 1):
                if any(x is not None for x in row):
                    print(f"    R{ri:2d}: {list(row)}")
    wb.close()
    # Fetch PMC13132721 XML from EuropePMC or NCBI
    fig5_cap = ""
    for url in [
        "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13132721/fullTextXML",
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13132721",
    ]:
        try:
            r = requests.get(url, timeout=20)
            if r.status_code == 200 and len(r.text) > 5000:
                m = re.search(r"<fig[^>]*id=\"Fig5\"[^>]*>.*?</fig>", r.text, re.S)
                if not m:
                    m = re.search(r"<label>Fig\.\s*5</label>.*?</fig>", r.text, re.S)
                if m:
                    fig5_cap = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip()
                    print("  PMC13132721 Fig.5 XML Caption:", fig5_cap[:1500])
                    break
        except Exception as e:
            print(f"  PMC13132721 fetch {url[:40]} err: {e}")
    out["pmid_41781710"] = {"docProps": get_docprops(p417), "fig5_caption": fig5_cap[:2000]}

    # 4. RING 3 PMID 42722888 (Nature Medicine 2026 SLE Phase 1 Trial): Full MOESM6 + other MOESMs check
    print("\n=== 4. RING 3 PMID 42722888 (Nat Med 2026 SLE Trial) FULL AUDIT ===")
    d427 = OUT_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7"
    for fp in sorted(d427.glob("*.xlsx")):
        print(f"  File: {fp.name} | docProps: {get_docprops(fp)}")
        wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
        print(f"    Sheets: {wb.sheetnames}")
        if fp.name == "41591_2026_4572_MOESM6_ESM.xlsx":
            ws = wb["f Proteinuria"]
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=46, max_col=15, values_only=True), 1):
                if any(x is not None for x in row):
                    print(f"    R{ri:2d}: {[x for x in row if x is not None][:14]}")
        wb.close()

    # 5. RING 3 PMID 42971974 (Nat Commun 2026, HUST CLST + Tongji MCHH): MOESM11 SFig 15f
    print("\n=== 5. RING 3 PMID 42971974 (Nat Commun 2026) MOESM11 SFig 15f ===")
    p429 = OUT_DIR / "ring3_xlsx/42971974_10.1038_s41467-026-77744-1/41467_2026_77744_MOESM11_ESM.xlsx"
    print("  docProps:", get_docprops(p429))
    wb = openpyxl.load_workbook(p429, data_only=True, read_only=True)
    ws = wb["Supplementary Fig. 15f"]
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=22, max_col=10, values_only=True), 1):
        if any(x is not None for x in row):
            print(f"    R{ri:2d}: {list(row)}")
    wb.close()

    # 6. HUST CLST PMID 39134903 (Nat Metab 2024, Yu Xue & Da Jia): MOESM6 Fig 1a & MOESM19 ED Fig 8i
    print("\n=== 6. HUST CLST PMID 39134903 (Nat Metab 2024) MOESM6 Fig 1a + MOESM19 ED Fig 8i ===")
    p391_6 = OUT_DIR / "ring2_xlsx/39134903_10.1038_s42255-024-01093-w/42255_2024_1093_MOESM6_ESM.xlsx"
    p391_19 = OUT_DIR / "ring2_xlsx/39134903_10.1038_s42255-024-01093-w/42255_2024_1093_MOESM19_ESM.xlsx"
    print("  MOESM6 docProps:", get_docprops(p391_6), "| MOESM19 docProps:", get_docprops(p391_19))
    wb = openpyxl.load_workbook(p391_6, data_only=True, read_only=True)
    ws = wb["Fig 1a"]
    print("  MOESM6 Fig 1a R1..R3 C1..C55:")
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=4, min_col=1, max_col=58, values_only=True), 1):
        nonempty = [(ci, v) for ci, v in enumerate(row, 1) if v is not None]
        print(f"    R{ri}: {nonempty[:20]}")
        if len(nonempty) > 20:
            print(f"        ... {nonempty[20:45]}")
    wb.close()
    wb = openpyxl.load_workbook(p391_19, data_only=True, read_only=True)
    ws = wb["Extended Data Fig. 8i"]
    print("  MOESM19 ED Fig. 8i R1..R22 C1..C10:")
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=22, min_col=1, max_col=10, values_only=True), 1):
        if any(x is not None for x in row):
            print(f"    R{ri:2d}: {list(row)}")
    wb.close()

    # 7. RING 2 PMID 41735301 (Hao Li & Ping Liu, HUST Dept. Pathophysiology): docProps of 4 hit workbooks
    print("\n=== 7. RING 2 PMID 41735301 (Hao Li & Ping Liu, HUST Pathophysiology) docProps ===")
    d4173 = OUT_DIR / "ring2_xlsx/41735301_10.1038_s41467-026-69924-w"
    for fn in ["41467_2026_69924_MOESM6_ESM.xlsx", "41467_2026_69924_MOESM7_ESM.xlsx", "41467_2026_69924_MOESM17_ESM.xlsx", "41467_2026_69924_MOESM18_ESM.xlsx"]:
        print(f"  {fn}: {get_docprops(d4173 / fn)}")

    # 8. FAST NCBI PUBMED EFETCH FOR ALL 11 RING 1 ERRATA (Single batch request!)
    print("\n=== 8. ALL 11 RING 1 ERRATA VIA BATCH PUBMED XML + EUROPEPMC ===")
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
    err_pmids = ",".join(x[1] for x in err_items)
    err_map = {}
    try:
        r = requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "pubmed", "id": err_pmids, "retmode": "xml"}, timeout=25)
        if r.status_code == 200:
            root = ET.fromstring(r.text)
            for art in root.findall(".//PubmedArticle"):
                ep = art.findtext(".//MedlineCitation/PMID")
                ti = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
                ab = " ".join("".join(x.itertext()) for x in art.findall(".//AbstractText"))
                pmcid = ""
                for aid in art.findall(".//ArticleId"):
                    if aid.attrib.get("IdType") == "pmc":
                        pmcid = (aid.text or "").strip()
                err_map[ep] = {"title": ti, "abstract": ab, "pmcid": pmcid}
    except Exception as e:
        print("  Batch PubMed err:", e)

    err_results = []
    for orig_p, err_p, err_doi in err_items:
        info = err_map.get(err_p, {})
        pmcid = info.get("pmcid", "")
        full_txt = ""
        if pmcid:
            try:
                re_pmc = requests.get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=15)
                if re_pmc.status_code == 200 and "<body" in re_pmc.text:
                    bm = re.search(r"<body[^>]*>(.*?)</body>", re_pmc.text, re.S)
                    if bm:
                        full_txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", bm.group(1))).strip()
            except Exception:
                pass
        om = META.get(orig_p, {})
        rec = {
            "orig_pmid": orig_p,
            "orig_doi": om.get("doi", ""),
            "orig_year": om.get("year", ""),
            "orig_journal": om.get("journal_iso", ""),
            "orig_title": om.get("title", ""),
            "orig_authors": [a["full_name"] for a in om.get("authors", [])],
            "orig_grants": om.get("grants", []),
            "err_pmid": err_p,
            "err_doi": err_doi,
            "err_pmcid": pmcid,
            "err_title": info.get("title", ""),
            "err_abstract": info.get("abstract", ""),
            "err_body_snippet": full_txt[:700],
        }
        err_results.append(rec)
        snip = (full_txt or info.get("abstract", "") or info.get("title", ""))[:180]
        print(f"  orig={orig_p} ({om.get('year')} {om.get('journal_iso')}) | err={err_p} ({pmcid or 'noPMC'}): {snip}")
    out["ring1_errata"] = err_results

    # 9. Full Ring 3 paper listing (32 audited + reclassified Tongji Ring 2/1 papers)
    r3_pmids = sorted({r["pmid"] for r in STEP5["records"] if r["ring"] == "Ring3_OtherLab"})
    r3_list = []
    for pmid in r3_pmids:
        m = META.get(pmid, {})
        la = m["authors"][-1]["full_name"] if m.get("authors") else ""
        la_aff = m["authors"][-1]["affs"][0] if (m.get("authors") and m["authors"][-1]["affs"]) else ""
        r3_list.append({
            "pmid": pmid,
            "doi": m.get("doi"),
            "year": m.get("year"),
            "journal": m.get("journal_iso"),
            "title": m.get("title"),
            "last_author": la,
            "last_aff": la_aff,
        })
    out["ring3_audited_papers"] = r3_list

    # Also save Ring 1 core metadata for all 10 harvested ring1_xlsx papers
    r1_pmids = sorted({r["pmid"] for r in STEP5["records"] if r["ring"] == "Ring1"})
    r1_list = []
    for pmid in r1_pmids:
        m = META.get(pmid, {})
        aus = [a["full_name"] for a in m.get("authors", [])]
        la = m["authors"][-1]["full_name"] if m.get("authors") else ""
        la_aff = m["authors"][-1]["affs"][0] if (m.get("authors") and m["authors"][-1]["affs"]) else ""
        r1_list.append({
            "pmid": pmid, "doi": m.get("doi"), "year": m.get("year"), "journal": m.get("journal_iso"),
            "title": m.get("title"), "authors": aus, "last_author": la, "last_aff": la_aff,
            "grants": m.get("grants", []),
            "has_lu": any(a in ("Youming Lu", "You-Ming Lu") for a in aus),
            "has_zhu": any(a in ("Ling-Qiang Zhu", "Lingqiang Zhu") for a in aus),
            "has_he_shen": any(a in ("Aodi He", "Yuhang Shen", "Yue Wang") for a in aus),
        })
    out["ring1_audited_papers"] = r1_list

    # And Ring 2 metadata for all 12 harvested ring2_xlsx papers
    r2_pmids = sorted({r["pmid"] for r in STEP5["records"] if r["ring"] == "Ring2"})
    r2_list = []
    for pmid in r2_pmids:
        m = META.get(pmid, {})
        la = m["authors"][-1]["full_name"] if m.get("authors") else ""
        la_aff = m["authors"][-1]["affs"][0] if (m.get("authors") and m["authors"][-1]["affs"]) else ""
        collabs = []
        for au in m.get("authors", []):
            if au["full_name"] in m.get("ring2_collaborators", []):
                collabs.append({"name": au["full_name"], "affs": au["affs"]})
        r2_list.append({
            "pmid": pmid, "doi": m.get("doi"), "year": m.get("year"), "journal": m.get("journal_iso"),
            "title": m.get("title"), "last_author": la, "last_aff": la_aff, "matched_collabs": collabs,
        })
    out["ring2_audited_papers"] = r2_list

    (OUT_DIR / "step6c_final_checks.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nDONE! Saved step6c_final_checks.json")


if __name__ == "__main__":
    main()
