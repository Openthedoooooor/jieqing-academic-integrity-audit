#!/usr/bin/env python3
"""Download & audit the 24 PMC-XML-discovered .zip/.xlsx/.xls supplements for C25,
AND finish pending verifications (37069246 Fig S10, 38832035 all-sheet overlap,
all 325 XML statcheck DEC_ERR, 32796851 horiz offsets, 41565615 raw_t1)."""
import hashlib
import json
import math
import re
import socket
import sys
import urllib.parse
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path
import openpyxl
from openpyxl.utils import get_column_letter

sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
from excel_forensics import _parse_xlsx_xml, audit_excel_files

_orig = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, t=0, pr=0, fl=0: _orig(h, p, socket.AF_INET, t, pr, fl)

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
XLSX_ROOT = BASE / "downloads/xlsx"
XML_ROOT = BASE / "downloads/xml"
EXTRA_ROOT = BASE / "downloads/xlsx_extra24"
EXTRA_ROOT.mkdir(parents=True, exist_ok=True)


def try_download(urls, dest: Path, max_mb=30):
    if dest.exists() and dest.stat().st_size > 500:
        return True
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; AcademicIntegrityAudit/1.0)"})
            with urllib.request.urlopen(req, timeout=18) as resp:
                data = resp.read(max_mb * 1024 * 1024 + 1)
            if len(data) > max_mb * 1024 * 1024 or len(data) < 500:
                continue
            # Validate magic bytes (ZIP/XLSX starts with PK, XLS starts with D0 CF)
            if data[:2] == b"PK" or data[:2] == b"\xd0\xcf":
                dest.write_bytes(data)
                return True
        except Exception:
            continue
    return False


def real_dp(v):
    s = f"{float(v):.10f}".rstrip("0").rstrip(".")
    return len(s.split(".")[1]) if "." in s else 0


def scan_taillock_01_clean(fp: Path):
    hits = []
    try:
        with zipfile.ZipFile(fp) as zf:
            if sum(i.file_size for i in zf.infolist() if "worksheets/sheet" in i.filename) > 8 * 1024 * 1024:
                return hits
        wb = _parse_xlsx_xml(fp)
    except Exception:
        return hits
    for sh in wb["sheets"]:
        by_col = defaultdict(list)
        for rec in sh["cells"].values():
            if rec.float_value is not None and rec.formula is None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e9:
                by_col[rec.col].append(rec)
        col_maps = {}
        for ci, crecs in sorted(by_col.items()):
            crecs.sort(key=lambda r: r.row)
            if len(crecs) < 4 or len(crecs) > 400:
                continue
            col_maps[ci] = {r.row: (r.float_value, real_dp(r.float_value)) for r in crecs}
        cids = sorted(col_maps.keys())
        for i in range(len(cids)):
            c1, m1 = cids[i], col_maps[cids[i]]
            for j in range(i + 1, min(len(cids), i + 12)):
                c2, m2 = cids[j], col_maps[cids[j]]
                common = sorted(set(m1.keys()) & set(m2.keys()))
                if len(common) < 4:
                    continue
                matched = []
                for rr in common:
                    v1, d1 = m1[rr]
                    v2, d2 = m2[rr]
                    if d1 >= 4 and d2 >= 4:
                        diff = v2 - v1
                        if abs(diff) >= 0.09 and abs(diff * 10.0 - round(diff * 10.0)) <= 1e-5:
                            matched.append((rr, round(diff, 4), v1, v2))
                if len(matched) >= 4:
                    hits.append((fp.name, sh["name"], get_column_letter(c1), get_column_letter(c2), len(matched), matched[:4]))
    return hits


def main():
    p1 = json.loads((BASE / "c25_phase1_portfolio.json").read_text())
    p2 = json.loads((BASE / "c25_phase2_audit_complete.json").read_text())
    got_xlsx = {str(pr["pmid"]) for pr in p2["paper_results"] if pr["xlsx_audited"]}
    meta_by_pmid = {}
    for lab, rows in p1["lab_portfolios"].items():
        for r in rows:
            meta_by_pmid[str(r["pmid"])] = (lab, r)

    # =========================================================================
    # PART A: Harvest & audit the 24 extra PMC-XML zip/xlsx papers!
    # =========================================================================
    print("=== PART A: HARVEST & AUDIT EXTRA PMC-XML .ZIP/.XLSX PAPERS ===", flush=True)
    extra_results = []
    for xp in sorted(XML_ROOT.glob("*.xml")):
        pmid = xp.stem
        if pmid in got_xlsx:
            continue
        txt = xp.read_text(encoding="utf-8", errors="replace")
        hrefs = list(dict.fromkeys(re.findall(r'xlink:href="([^"]+\.(?:zip|xlsx))"', txt, re.I)))
        if not hrefs:
            continue
        lab, r = meta_by_pmid.get(pmid, ("?", {}))
        pmcid = r.get("pmcid", "")
        pmc_num = pmcid.replace("PMC", "")
        doi = r.get("doi", "")
        out_d = EXTRA_ROOT / lab / pmid
        out_d.mkdir(parents=True, exist_ok=True)
        extracted = []
        for hf in hrefs[:6]:
            fname = Path(hf).name
            urls = []
            if "MOESM" in fname and doi:
                urls.append(f"https://static-content.springer.com/esm/art%3A{urllib.parse.quote(doi, safe='')}/MediaObjects/{fname}")
            if pmc_num:
                urls.append(f"https://pmc.ncbi.nlm.nih.gov/articles/instance/{pmc_num}/bin/{fname}")
                urls.append(f"https://europepmc.org/articles/{pmcid}/bin/{fname}")
            dest = out_d / fname
            ok = try_download(urls, dest)
            if not ok:
                continue
            if fname.lower().endswith(".zip"):
                try:
                    with zipfile.ZipFile(dest) as zf:
                        for m in zf.namelist():
                            if m.lower().endswith(".xlsx") and "__MACOSX" not in m and not Path(m).name.startswith("._"):
                                safe = re.sub(r"[^A-Za-z0-9._-]+", "_", Path(m).name)
                                ef = out_d / f"uz_{safe}"
                                ef.write_bytes(zf.read(m))
                                extracted.append(ef)
                except Exception as e:
                    print(f"  ZIP unpack err {pmid} {fname}: {e}", flush=True)
            elif fname.lower().endswith(".xlsx"):
                extracted.append(dest)
        # Deduplicate extracted xlsx
        seen = set()
        uniq = []
        for ef in extracted:
            try:
                h = hashlib.sha256(ef.read_bytes()).hexdigest()
                if h not in seen:
                    seen.add(h)
                    uniq.append(ef)
            except Exception:
                pass
        if uniq:
            print(f"  AUDITING [{lab[:10]}] PMID {pmid} ({r.get('pub_year')} {r.get('iso_journal')}): {len(uniq)} xlsx -> {[f.name for f in uniq[:4]]}", flush=True)
            try:
                res = audit_excel_files([str(f) for f in uniq])
                t1 = res.get("tier1_exact_duplicates", [])
                t2 = res.get("tier2_offset_duplicates", [])
                t3 = res.get("tier3_linear_duplicates", [])
                hid = res.get("hidden_sheets", [])
                tl01 = []
                for ef in uniq:
                    tl01.extend(scan_taillock_01_clean(ef))
                print(f"    -> T1={len(t1)} T2={len(t2)} T3={len(t3)} hidden={len(hid)} tl01={len(tl01)}", flush=True)
                for h in t2[:4]:
                    print("      T2:", h, flush=True)
                for h in t1[:4]:
                    if h.get("length", 0) >= 4:
                        print("      T1:", h.get("length"), h.get("loc_a"), "==", h.get("loc_b"), h.get("sample_a", [])[:4], flush=True)
                for h in tl01[:4]:
                    print("      TL01:", h, flush=True)
                extra_results.append({
                    "lab_id": lab, "pmid": pmid, "pmcid": pmcid, "year": r.get("pub_year"),
                    "journal": r.get("iso_journal"), "doi": doi, "title": r.get("title"),
                    "n_files": len(uniq), "files": [f.name for f in uniq],
                    "n_t1": len(t1), "n_t2": len(t2), "n_t3": len(t3), "n_hidden": len(hid), "n_tl01": len(tl01),
                    "t1_top": t1[:10], "t2_top": t2[:10], "t3_top": t3[:10], "hidden": hid, "tl01": tl01[:10],
                })
            except Exception as e:
                print(f"    AUDIT ERR {pmid}: {e}", flush=True)
    (BASE / "c25_extra24_audit.json").write_text(json.dumps(extra_results, indent=2, ensure_ascii=False))
    print(f"Total extra papers with usable .xlsx audited: {len(extra_results)}", flush=True)

    # =========================================================================
    # PART B: Deep inspection of 37069246 Fig. S10 (G166:G205 == Z52:Z91)
    # =========================================================================
    print("\n=== PART B: PMID 37069246 Fig. S10 (E vs G vs Z) ===", flush=True)
    fp37 = XLSX_ROOT / "C25C1_JianJunYang_ZZU_Anesth/37069246/41467_2023_37968_MOESM3_ESM.xlsx"
    wb = openpyxl.load_workbook(fp37, data_only=True)
    ws = wb["Fig. S10"]
    # Count how many rows in E2:E229 vs G2:G229 have G > E, G < E, G == E
    n_inc, n_dec, n_eq = 0, 0, 0
    inc_diffs, dec_diffs = [], []
    for r in range(2, ws.max_row + 1):
        ve, vg = ws.cell(r, 5).value, ws.cell(r, 7).value
        if isinstance(ve, (int, float)) and isinstance(vg, (int, float)):
            if vg > ve + 1e-9:
                n_inc += 1
                inc_diffs.append((r, ve, vg, round(vg - ve, 4)))
            elif vg < ve - 1e-9:
                n_dec += 1
                dec_diffs.append((r, ve, vg, round(vg - ve, 4)))
            else:
                n_eq += 1
    print(f"  Fig.S10C (E=SNI, G=SNI+light): total={n_inc+n_dec+n_eq}, G>E={n_inc}, G<E={n_dec}, G==E={n_eq}")
    # Check ALL values in Z2:Z91 (Fig. S10G SNI)! Where do Z2:Z51 and Z52:Z91 come from?!
    z_vals = [(r, ws.cell(r, 26).value) for r in range(2, 100) if isinstance(ws.cell(r, 26).value, (int, float))]
    print(f"  Fig.S10G Z (SNI) count: {len(z_vals)}, first 10={z_vals[:10]}, rows 48-58={z_vals[46:56]}")
    # Check if Z2:Z51 matches G-E for rows 2..something, OR matches E, OR matches G!
    g_vals = [ws.cell(r, 7).value for r in range(2, ws.max_row + 1) if isinstance(ws.cell(r, 7).value, (int, float))]
    e_vals = [ws.cell(r, 5).value for r in range(2, ws.max_row + 1) if isinstance(ws.cell(r, 5).value, (int, float))]
    diff_ge = [round(g - e, 6) for g, e in zip(g_vals, e_vals)]
    # Check if Z2:Z91 == abs(G-E) or G-E!
    print("  First 10 (r, E, G, G-E) in rows 160-175:")
    for r in range(160, 175):
        ve, vg = ws.cell(r, 5).value, ws.cell(r, 7).value
        print(f"    R{r}: E={ve}, G={vg}, G-E={round(vg-ve, 4) if isinstance(ve,(int,float)) and isinstance(vg,(int,float)) else None}")
    # Check if Z2:Z51 matches anything in Fig. S10C (D, E, F, G) or G-E!
    z_only = [v for _, v in z_vals]
    # Check rows 1..165 of G vs Z2:Z51
    match_g_ge = 0
    for zv in z_only[:50]:
        if any(abs(zv - d) < 1e-5 for d in diff_ge):
            match_g_ge += 1
    print(f"  Z2:Z51 values found in (G-E): {match_g_ge}/50")
    # Check exact rows of G166:G205 vs E166:E205: why did G166:G205 have float noise like 2.200000000000001?!
    # Check openpyxl data_only=False on Fig. S10!
    wbf = openpyxl.load_workbook(fp37, data_only=False)
    wsf = wbf["Fig. S10"]
    print("  Check formulas in Fig. S10 G165:G172 and Z50:Z56:")
    for r in range(165, 173):
        print(f"    G{r}: val={repr(ws.cell(r,7).value)} raw={repr(wsf.cell(r,7).value)}")
    for r in range(50, 57):
        print(f"    Z{r}: val={repr(ws.cell(r,26).value)} raw={repr(wsf.cell(r,26).value)}")

    # =========================================================================
    # PART C: ALL-sheet overlap on 38832035 (by exact 13dp fractional AGE alone!)
    # =========================================================================
    print("\n=== PART C: PMID 38832035 ALL-SHEET EXACT FRACTIONAL-AGE OVERLAP ===", flush=True)
    fp38 = XLSX_ROOT / "C25C3_LieYu_ChenxiGu_JianxiangShi_ZZU/38832035/peerj-12-17494-s004.xlsx"
    wb38 = openpyxl.load_workbook(fp38, data_only=True)
    age_sets = {}
    for sn in wb38.sheetnames:
        ws38 = wb38[sn]
        hdrs = [ws38.cell(1, c).value for c in range(1, min(12, ws38.max_column + 1))]
        age_c = next((i for i, h in enumerate(hdrs, 1) if h and "AGE" in str(h).upper()), None)
        ages = {}
        if age_c:
            for r in range(2, ws38.max_row + 1):
                a = ws38.cell(r, age_c).value
                if isinstance(a, (int, float)) and abs(a - round(a)) > 1e-4:
                    ages[round(float(a), 6)] = r
        age_sets[sn] = ages
        print(f"  {sn}: fractional-age rows = {len(ages)}")
    snames = list(age_sets.keys())
    for i in range(len(snames)):
        for j in range(i + 1, len(snames)):
            ov = set(age_sets[snames[i]].keys()) & set(age_sets[snames[j]].keys())
            if ov:
                print(f"  OVERLAP '{snames[i]}' <-> '{snames[j]}': {len(ov)} exact fractional ages!")
    # Check authors of 38832035 in XML (is Jianxiang Shi an author?!)
    xp38 = XML_ROOT / "38832035.xml"
    if xp38.exists():
        m = re.search(r"<contrib-group>.*?</contrib-group>", xp38.read_text(encoding="utf-8", errors="replace"), re.S)
        if m:
            print("  38832035 authors:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0)))[:800])

    # =========================================================================
    # PART D: ALL statcheck DEC_ERR across ALL 325 C25 XMLs + 32796851/41565615 details!
    # =========================================================================
    print("\n=== PART D: ALL STATCHECK & REMAINING PAPER KEYS IN c25_phase2_audit_complete.json ===", flush=True)
    print("  paper_results[0] keys:", list(p2["paper_results"][0].keys()))
    for pr in p2["paper_results"]:
        sc = pr.get("statcheck") or pr.get("xml_statcheck") or {}
        if not isinstance(sc, dict):
            continue
        dec = sc.get("decision_errors") or sc.get("n_decision_errors") or 0
        inc = sc.get("inconsistencies") or sc.get("n_inconsistencies") or sc.get("n_inconsistent") or 0
        if dec > 0 or inc >= 5:
            lab, r = meta_by_pmid.get(str(pr["pmid"]), ("?", {}))
            print(f"  [{lab[:10]}] PMID {pr['pmid']} ({r.get('pub_year')} {r.get('iso_journal')}): { {k: v for k, v in sc.items() if not isinstance(v, list)} }")
            for k, v in sc.items():
                if isinstance(v, list):
                    for item in v:
                        if isinstance(item, dict) and (item.get("decision_error") or item.get("tier") == "L1" or str(pr["pmid"]) == "36906561"):
                            print("    ITEM:", item)

    for pmid in ("32796851", "41565615", "42778550", "30224759"):
        for pr in p2["paper_results"]:
            if str(pr["pmid"]) == pmid:
                print(f"\n  [DETAIL PMID {pmid}]:")
                for k, v in pr.items():
                    if k in ("xlsx_audited", "n_xlsx_files", "n_t1", "n_t2", "n_t3", "n_horiz_exact", "n_horiz_offset"):
                        print(f"    {k}={v}")
                    elif isinstance(v, list) and v and k != "geo_results":
                        print(f"    {k} (len={len(v)}): {v[:3]}")


if __name__ == "__main__":
    main()
