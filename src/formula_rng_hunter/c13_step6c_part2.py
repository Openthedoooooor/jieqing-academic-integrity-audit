#!/usr/bin/env python3
"""
Team C13 Step 6C-Part2:
  - Inspect 42722888 MOESM4 (ST13-Kidney Biomarkers, ST17-Data Verification, ST4, ST5, ST6) vs MOESM6 (d, e, f)
  - Inspect 42971974 MOESM11 exact sheet name & SFig 15f full matrix
  - Inspect 39134903 MOESM6 Fig 1a & MOESM19 ED Fig 8i
  - Inspect 41735301 docProps
  - Save full disambiguated Ring 1 / Ring 2 / Ring 3 metadata + 11 Ring 1 errata list
"""
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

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

    print("=== 1. PMID 42722888 (Nat Med 2026 SLE Trial) MOESM4 ST13 & ST17 vs MOESM6 ===")
    d427 = OUT_DIR / "ring3_xlsx/42722888_10.1038_s41591-026-04572-7"
    wb4 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM4_ESM.xlsx", data_only=True, read_only=True)
    for sn in ["ST13-Kidney Biomarkers", "ST17-Data Verification"]:
        if sn in wb4.sheetnames:
            print(f"  [MOESM4 :: {sn}]:")
            ws = wb4[sn]
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=45, max_col=15, values_only=True), 1):
                if any(x is not None for x in row):
                    print(f"    R{ri:2d}: {[x for x in row[:15] if x is not None][:14]}")
    wb4.close()

    wb6 = openpyxl.load_workbook(d427 / "41591_2026_4572_MOESM6_ESM.xlsx", data_only=True, read_only=True)
    for sn in ["d Anti-dsDNA", "e Complement"]:
        if sn in wb6.sheetnames:
            print(f"  [MOESM6 :: {sn}]:")
            ws = wb6[sn]
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=30, max_col=15, values_only=True), 1):
                if any(x is not None for x in row):
                    print(f"    R{ri:2d}: {[x for x in row[:15] if x is not None][:14]}")
    wb6.close()

    print("\n=== 2. PMID 42971974 (Nat Commun 2026) MOESM11 EXACT SHEETS & 15f ===")
    p429 = OUT_DIR / "ring3_xlsx/42971974_10.1038_s41467-026-77744-1/41467_2026_77744_MOESM11_ESM.xlsx"
    wb = openpyxl.load_workbook(p429, data_only=True, read_only=True)
    print("  MOESM11 sheetnames:", wb.sheetnames)
    for sn in wb.sheetnames:
        if "15" in sn:
            ws = wb[sn]
            print(f"  Sheet '{sn}':")
            for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=22, max_col=12, values_only=True), 1):
                if any(x is not None for x in row):
                    print(f"    R{ri:2d}: {list(row)}")
    wb.close()

    print("\n=== 3. PMID 39134903 (Nat Metab 2024, HUST CLST) MOESM6 Fig 1a & MOESM19 ED Fig 8i ===")
    p391_6 = OUT_DIR / "ring2_xlsx/39134903_10.1038_s42255-024-01093-w/42255_2024_1093_MOESM6_ESM.xlsx"
    p391_19 = OUT_DIR / "ring2_xlsx/39134903_10.1038_s42255-024-01093-w/42255_2024_1093_MOESM19_ESM.xlsx"
    print("  MOESM6 docProps:", get_docprops(p391_6), "| MOESM19 docProps:", get_docprops(p391_19))
    wb = openpyxl.load_workbook(p391_6, data_only=True, read_only=True)
    ws = wb["Fig 1a"]
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=4, min_col=1, max_col=58, values_only=True), 1):
        nonempty = [(ci, v) for ci, v in enumerate(row, 1) if v is not None]
        print(f"  Fig 1a R{ri}: {nonempty[:35]}")
    wb.close()
    wb = openpyxl.load_workbook(p391_19, data_only=True, read_only=True)
    ws = wb["Extended Data Fig. 8i"]
    for ri, row in enumerate(ws.iter_rows(min_row=1, max_row=22, min_col=1, max_col=10, values_only=True), 1):
        if any(x is not None for x in row):
            print(f"  ED Fig 8i R{ri:2d}: {list(row)}")
    wb.close()

    print("\n=== 4. PMID 41735301 (Hao Li & Ping Liu, HUST Pathophysiology) docProps ===")
    d4173 = OUT_DIR / "ring2_xlsx/41735301_10.1038_s41467-026-69924-w"
    dp4173 = {}
    for fn in ["41467_2026_69924_MOESM6_ESM.xlsx", "41467_2026_69924_MOESM7_ESM.xlsx", "41467_2026_69924_MOESM17_ESM.xlsx", "41467_2026_69924_MOESM18_ESM.xlsx"]:
        dp4173[fn] = get_docprops(d4173 / fn)
        print(f"  {fn}: {dp4173[fn]}")
    out["pmid_41735301_docprops"] = dp4173

    print("\n=== 5. RING 1 / RING 2 / RING 3 EXACT METADATA & ERRATA SUMMARY ===")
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
    err_results = []
    for orig_p, err_p, err_doi in err_items:
        om = META.get(orig_p, {})
        aus = [a["full_name"] for a in om.get("authors", [])]
        err_results.append({
            "orig_pmid": orig_p,
            "orig_doi": om.get("doi", ""),
            "orig_year": om.get("year", ""),
            "orig_journal": om.get("journal_iso", ""),
            "orig_title": om.get("title", ""),
            "has_lu": any(a in ("Youming Lu", "You-Ming Lu") for a in aus),
            "has_zhu": any(a in ("Ling-Qiang Zhu", "Lingqiang Zhu") for a in aus),
            "has_aodi_he": "Aodi He" in aus,
            "orig_grants": om.get("grants", []),
            "err_pmid": err_p,
            "err_doi": err_doi,
        })
        print(f"  ERR orig={orig_p} ({om.get('year')} {om.get('journal_iso')}) Lu={err_results[-1]['has_lu']} Zhu={err_results[-1]['has_zhu']} He={err_results[-1]['has_aodi_he']} grants={om.get('grants', [])} -> {err_doi}")
    out["ring1_errata"] = err_results

    # Save exact paper tables for all 55 audited papers
    all_papers = {}
    for rec in STEP5["records"]:
        pm = rec["pmid"]
        if pm not in all_papers:
            m = META.get(pm, {})
            aus = [a["full_name"] for a in m.get("authors", [])]
            la = m["authors"][-1]["full_name"] if m.get("authors") else ""
            la_aff = m["authors"][-1]["affs"][0] if (m.get("authors") and m["authors"][-1]["affs"]) else ""
            all_papers[pm] = {
                "pmid": pm,
                "orig_ring": rec["ring"],
                "doi": m.get("doi", ""),
                "year": m.get("year", ""),
                "journal": m.get("journal_iso", ""),
                "title": m.get("title", ""),
                "last_author": la,
                "last_aff": la_aff,
                "authors_count": len(aus),
                "has_lu": any(a in ("Youming Lu", "You-Ming Lu") for a in aus),
                "has_zhu": any(a in ("Ling-Qiang Zhu", "Lingqiang Zhu") for a in aus),
                "has_he_shen": any(a in ("Aodi He", "Yuhang Shen", "Yue Wang") for a in aus),
                "grants": m.get("grants", []),
                "xlsx_count": 0,
            }
        all_papers[pm]["xlsx_count"] += 1
    out["all_audited_papers"] = all_papers
    out["ring1_total_enumerated"] = len(STEP3.get("ring1_papers", []))
    out["ring2_total_enumerated"] = len(STEP3.get("ring2_papers", []))
    out["ring3_total_enumerated"] = len(STEP3.get("ring3_papers", []))

    # Count PURE Ring 1 enumerated (with Lu, Zhu, Aodi He, Yuhang Shen, or 82325017/82430044/82271486, NOT 32421003-only)
    pure_r1 = []
    partner_32421003 = []
    for p in STEP3.get("ring1_papers", []):
        aus = [a["full_name"] for a in p.get("authors", [])]
        gs = set(p.get("grants", []))
        if any(a in ("Youming Lu", "You-Ming Lu", "Ling-Qiang Zhu", "Lingqiang Zhu", "Aodi He", "Yuhang Shen") for a in aus) or ("82325017" in gs):
            pure_r1.append(p["pmid"])
        else:
            partner_32421003.append(p["pmid"])
    out["pure_ring1_enumerated_count"] = len(pure_r1)
    out["partner_32421003_only_count"] = len(partner_32421003)
    print(f"\nPure Ring 1 enumerated papers (Lu/Zhu/He/Shen/82325017): {len(pure_r1)} (32421003-only partner papers excluded from Ring 1 core: {len(partner_32421003)})")

    (OUT_DIR / "step6c_part2.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("DONE! Saved step6c_part2.json")


if __name__ == "__main__":
    main()
