#!/usr/bin/env python3
"""
RT-34 Stage-2: Cell-coordinate-level verification of:
1. Positive control 10.1038/s42255-025-01379-7 (MOESM9::Fig. 3g)
2. 10.1038/s41467-024-52585-y (check exact <f> formulas on Supplementary Fig. 15)
3. 10.1038/s41467-025-57245-3 (check whether the 409 <f> formulas hit the midpoint cells)
4. 10.1038/s41467-025-63341-1 (check whether the 116 <f> formulas hit the midpoint cells)
5. 10.1038/s41467-025-55973-0 (CONT=0, FP13=16/16!)
6. 10.1038/s42003-026-09513-1 (CONT=0, FP1=9, f=109!)
7. 10.7554/elife.109297 (sole midpoint: check exact fig4-figsupp1-data1 + fig4-data3)
8. 10.1038/s42255-021-00421-8 (CONT=1, FP13=238, FP4=68!)
9. 10.1371/journal.pbio.3003649 (sole midpoint, brief is just filename!)
10. 10.1038/s41589-024-01689-z (sole midpoint, brief is empty!)
"""
import json, math, os, re, zipfile
import xml.etree.ElementTree as ET
import sys
sys.path.insert(0, os.path.expanduser("~/rt_work/rt34"))
import rt34_scan


def dump_formulas(path, sheet_substr=None, max_show=15):
    hits = []
    with zipfile.ZipFile(path, "r") as zf:
        nmap = rt34_scan.read_sheet_names(zf)
        for sp in sorted(p for p in zf.namelist() if p.startswith("xl/worksheets/sheet") and p.endswith(".xml")):
            sn = nmap.get(sp, os.path.basename(sp))
            if sheet_substr and sheet_substr.lower() not in sn.lower():
                continue
            root = ET.fromstring(zf.read(sp))
            for c in root.iter():
                if not (c.tag.endswith("}c") or c.tag == "c"):
                    continue
                f_txt = None
                v_txt = None
                for ch in c:
                    if ch.tag.endswith("}f") or ch.tag == "f":
                        f_txt = ch.text or "<shared>"
                    elif ch.tag.endswith("}v") or ch.tag == "v":
                        v_txt = ch.text
                if f_txt is not None:
                    hits.append((sn, c.attrib.get("r", ""), f_txt, v_txt))
                    if len(hits) >= max_show:
                        return hits
    return hits


def find_wbs(doi_substr):
    out = []
    # Check oa_wbs first
    oa_dir = os.path.expanduser("~/rt_work/rt34/oa_wbs")
    if os.path.isdir(oa_dir):
        for d in os.listdir(oa_dir):
            if doi_substr.lower() in d.lower():
                dp = os.path.join(oa_dir, d)
                for fn in sorted(os.listdir(dp)):
                    if fn.endswith(".xlsx"):
                        out.append(os.path.join(dp, fn))
    # Also check R2 paper_audit if not found
    if not out:
        for root, _, fns in os.walk("/home/auditor/10T3/paper_audit"):
            for fn in fns:
                if fn.endswith(".xlsx") and doi_substr.lower() in fn.lower():
                    out.append(os.path.join(root, fn))
    return out


def check_pos_control():
    print("=== [POS_CTRL] 10.1038/s42255-025-01379-7 (MOESM9::Fig. 3g) ===")
    wbs = [p for p in find_wbs("s42255-025-01379-7") if "MOESM9" in p]
    if not wbs:
        print("  MOESM9 not found")
        return
    sheets, fcnt, _ = rt34_scan.parse_workbook_ooxml(wbs[0])
    print(f"  {os.path.basename(wbs[0])}: formulas={fcnt}, sheets={list(sheets.keys())}")
    for sn, sd in sheets.items():
        trips = rt34_scan.analyze_sheet(sn, sd, os.path.basename(wbs[0]), fcnt)
        if trips:
            print(f"  Sheet {sn}: {len(trips)} triplets")
            for tr in trips[:6]:
                lat = tr["lattice"]
                print(f"    {tr['loc']} [{tr['tclass']}] vals={tr['vals']} delta={lat.get('delta')} inv_d={lat.get('inv_delta')} ks={lat.get('triplet_ks')}")


def check_formulas_case(label, doi_tok, sheet_sub=None):
    print(f"\n=== {label} ({doi_tok}) ===")
    wbs = find_wbs(doi_tok)
    print(f"  Found {len(wbs)} wbs")
    for wp in wbs[:5]:
        fs = dump_formulas(wp, sheet_sub, max_show=10)
        if fs:
            print(f"  {os.path.basename(wp)} formulas (sample {len(fs)}):")
            for sn, ref, ft, vt in fs:
                print(f"    {sn}!{ref}: ={ft}  (val={vt})")


def check_elife_109297():
    print("\n=== eLife 109297 (sole midpoint) ===")
    wbs = find_wbs("109297")
    print(f"  Found {len(wbs)} wbs: {[os.path.basename(w) for w in wbs]}")
    for wp in wbs:
        sheets, fcnt, _ = rt34_scan.parse_workbook_ooxml(wp)
        for sn, sd in sheets.items():
            trips = rt34_scan.analyze_sheet(sn, sd, os.path.basename(wp), fcnt)
            cont = [t for t in trips if t["tclass"] == "TRUE_CONTINUOUS_MIDPOINT"]
            fp13 = [t for t in trips if t["tclass"].startswith("FP13")]
            if cont or len(fp13) >= 3:
                print(f"  {os.path.basename(wp)}::{sn} f={fcnt} total={len(trips)} FP13={len(fp13)} CONT={len(cont)}")
                for t in cont[:3]:
                    print(f"    [CONT] {t['loc']} vals={t['vals']}")
                for t in fp13[:2]:
                    print(f"    [FP13] {t['loc']} vals={t['vals']} kind={t['lattice'].get('kind')} delta={t['lattice'].get('delta')} ks={t['lattice'].get('triplet_ks')}")


def check_55973():
    print("\n=== 10.1038/s41467-025-55973-0 (CONT=0, FP13=16/16) ===")
    wbs = find_wbs("s41467-025-55973-0")
    for wp in wbs:
        sheets, fcnt, _ = rt34_scan.parse_workbook_ooxml(wp)
        print(f"  {os.path.basename(wp)}: f={fcnt}")
        for sn, sd in sheets.items():
            trips = rt34_scan.analyze_sheet(sn, sd, os.path.basename(wp), fcnt)
            if trips:
                print(f"    {sn}: {len(trips)} trips")
                for t in trips[:4]:
                    print(f"      {t['loc']} [{t['tclass']}] vals={t['vals']} delta={t['lattice'].get('delta')} ks={t['lattice'].get('triplet_ks')}")


def check_00421():
    print("\n=== 10.1038/s42255-021-00421-8 (CONT=1, FP13=238, FP4=68) ===")
    wbs = find_wbs("s42255-021-00421-8")
    for wp in wbs:
        sheets, fcnt, _ = rt34_scan.parse_workbook_ooxml(wp)
        for sn, sd in sheets.items():
            trips = rt34_scan.analyze_sheet(sn, sd, os.path.basename(wp), fcnt)
            cont = [t for t in trips if t["tclass"] == "TRUE_CONTINUOUS_MIDPOINT"]
            if cont:
                print(f"  [CONT] {os.path.basename(wp)}::{sn} {cont[0]['loc']} vals={cont[0]['vals']}")
            if len(trips) >= 15 and any(t["tclass"] == "FP13_LATTICE_QUANTUM" for t in trips):
                sample = [t for t in trips if t["tclass"] == "FP13_LATTICE_QUANTUM"][0]
                print(f"  [FP13] {os.path.basename(wp)}::{sn} n={len(trips)} sample={sample['vals']} delta={sample['lattice'].get('delta')} ks={sample['lattice'].get('triplet_ks')}")


def main():
    check_pos_control()
    check_formulas_case("10.1038/s41467-024-52585-y", "52585", "15")
    check_formulas_case("10.1038/s41467-025-57245-3", "s41467-025-57245-3")
    check_formulas_case("10.1038/s41467-025-63341-1", "63341")
    check_formulas_case("10.1038/s42003-026-09513-1", "09513")
    check_elife_109297()
    check_55973()
    check_00421()


if __name__ == "__main__":
    main()
