#!/usr/bin/env python3
"""
Cluster C114 Step 4b: Deep Raw-OOXML Cell-by-Cell + Live Publisher Correction/Attribution Inspector
Inspects ALL shortlisted candidate hits across Arm 1 (ShanghaiTech, WIV CAS) and Arm 2 (5 Escalated Hubs)
so we enforce 0% FP with 100% mathematical & biological precision!
"""
import json
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path
import openpyxl
import xlrd

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1 = json.loads((OUT_DIR / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c114_harvest_manifest.json").read_text(encoding="utf-8"))
S3 = json.loads((OUT_DIR / "step3_c114_sweep_results.json").read_text(encoding="utf-8"))

PM_META = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

# All shortlisted papers to inspect deeply (every paper with non-trivial exact/offset/linear/formula/hidden/ICLAC flags)
TARGETS = [
    # Arm 1 ShanghaiTech
    "40701178", "41492065", "41702947", "41730905", "41951736", "41965334", "41980941",
    "42032162", "42115176", "42178306", "42248902", "42271059", "42286270", "42850284",
    "43079083", "43161475",
    # Arm 1 WIV CAS
    "34373446", "35637330", "38216565", "39122688", "41330908", "41387733", "41430329", "42270942",
    # Arm 2 Escalations
    "38342927",  # CAMS Pingping Li
    "28429786", "32968147", "34465742", "37233799", "37903783", "38071238", "40043709", "42849444",  # AHMU Gangqiao Zhou
    "30425250", "35864541", "36050503", "36936413", "38319415", "42230551",  # Fudan Duojiao Wu / Yan Lu
    "31358756", "34887590", "35418686", "37157031", "40550877", "40790267", "42498883",  # ION Zhen Liu / Qiang Sun
    "31924799", "42903897",  # WIV Min-Hua Luo
]

def load_wb_any(fp: Path):
    if fp.suffix.lower() == ".xls":
        book = xlrd.open_workbook(str(fp))
        out = {}
        for sh in book.sheets():
            mat = []
            for r in range(min(sh.nrows, 600)):
                mat.append([sh.cell_value(r, c) for c in range(min(sh.ncols, 80))])
            out[sh.name] = mat
        return out
    wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
    out = {}
    for sn in wb.sheetnames[:60]:
        ws = wb[sn]
        out[sn] = [list(r) for r in ws.iter_rows(min_row=1, max_row=600, max_col=80, values_only=True)]
    wb.close()
    return out

def col_to_idx(col_str):
    idx = 0
    for ch in col_str:
        idx = idx * 26 + (ord(ch.upper()) - ord('A') + 1)
    return idx - 1

def parse_range(rng):
    # e.g. 'Fig. 1!B3:B17' or 'Fig. 1!B3:E3'
    if "!" not in rng:
        return None
    sn, cells = rng.rsplit("!", 1)
    if "::" in sn:
        sn = sn.split("::", 1)[1]
    m = re.match(r"([A-Z]+)(\d+):([A-Z]+)(\d+)", cells)
    if not m:
        return None
    return sn, col_to_idx(m.group(1)), int(m.group(2)) - 1, col_to_idx(m.group(3)), int(m.group(4)) - 1

def slice_context(mat, c1, r1, c2, r2):
    """Print headers (rows above & cols left) + exact values of range."""
    nrows = len(mat)
    if r1 >= nrows:
        return "OUT_OF_RANGE"
    # Vertical vs horizontal
    if c1 == c2:
        hdrs = [str(mat[r][c1])[:28] for r in range(max(0, r1 - 4), r1) if c1 < len(mat[r]) and mat[r][c1] is not None]
        if not hdrs:
            hdrs = [str(mat[r][c1])[:28] for r in range(min(4, r1)) if c1 < len(mat[r]) and mat[r][c1] is not None]
        left_lbls = [str(mat[r][0])[:20] for r in range(r1, min(r2 + 1, nrows, r1 + 6)) if len(mat[r]) > 0 and mat[r][0] is not None]
        vals = [mat[r][c1] for r in range(r1, min(r2 + 1, nrows)) if c1 < len(mat[r])]
        return f"hdr={hdrs[:3]} | row0={left_lbls[:4]} | n={len(vals)} | vals={[round(v,6) if isinstance(v,float) else v for v in vals[:8]]}"
    else:
        left = [str(mat[r1][c])[:28] for c in range(max(0, c1 - 4), c1) if c < len(mat[r1]) and mat[r1][c] is not None]
        top_hdrs = [str(mat[0][c])[:18] for c in range(c1, min(c2 + 1, len(mat[0]), c1 + 6)) if mat[0][c] is not None] if nrows > 0 else []
        vals = [mat[r1][c] for c in range(c1, min(c2 + 1, len(mat[r1])))]
        return f"left={left[:3]} | col0={top_hdrs[:4]} | n={len(vals)} | vals={[round(v,6) if isinstance(v,float) else v for v in vals[:8]]}"

def extract_raw_xml_cells(fp: Path, sheet_name: str, cells_list: list):
    """Read raw <v> and <f> strings directly from xl/worksheets/sheet*.xml for exact precision check."""
    if fp.suffix.lower() not in (".xlsx", ".xlsm") or not zipfile.is_zipfile(fp):
        return {}
    out = {}
    try:
        with zipfile.ZipFile(fp) as zf:
            wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
            rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {r.attrib["Id"]: r.attrib["Target"] for r in rels_root if "Id" in r.attrib}
            target_part = None
            for sh in wb_root.iter():
                if sh.tag.endswith("}sheet") and sh.attrib.get("name") == sheet_name:
                    for k, v in sh.attrib.items():
                        if k.endswith("}id"):
                            t = rmap.get(v, "").lstrip("/")
                            target_part = t if t.startswith("xl/") else "xl/" + t
            if not target_part or target_part not in zf.namelist():
                return {}
            want = set(cells_list)
            sroot = ET.fromstring(zf.read(target_part))
            for c in sroot.iter():
                if c.tag.endswith("}c"):
                    ref = c.attrib.get("r")
                    if ref in want:
                        f_el = next((ch for ch in c if ch.tag.endswith("}f")), None)
                        v_el = next((ch for ch in c if ch.tag.endswith("}v")), None)
                        out[ref] = {"f": f_el.text if f_el is not None else None, "v": v_el.text if v_el is not None else None}
    except Exception:
        pass
    return out

def check_live_corr_and_notices(pmid, doi):
    """Check PMC XML for corresponding authors & live publisher HTML for Author Correction / Retraction."""
    info = {"corr_authors": [], "notices": []}
    if pmid in S2.get("pmc_xmls", {}):
        xp = Path(S2["pmc_xmls"][pmid]["path"])
        if xp.exists():
            txt = xp.read_text(encoding="utf-8", errors="ignore")
            for m in re.findall(r"<corresp[^>]*>(.*?)</corresp>", txt, re.S):
                clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m)).strip()
                info["corr_authors"].append(clean[:180])
            if not info["corr_authors"]:
                # Check contrib corresp="yes"
                for m in re.findall(r'<contrib[^>]*corresp="yes"[^>]*>(.*?)</contrib>', txt, re.S):
                    clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m)).strip()
                    info["corr_authors"].append(clean[:120])
    # Quick live HTML check for Nature/Springer/BMC/Cell/PLOS notices
    if doi and doi.startswith(("10.1038/", "10.1186/", "10.1007/", "10.1371/")):
        r = subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", "12", "-A", UA, f"https://doi.org/{doi}"], capture_output=True, text=True)
        html = r.stdout or ""
        for pat in (r"Author Correction[^<]{0,200}", r"Publisher Correction[^<]{0,200}", r"Retraction Note[^<]{0,200}", r"Expression of Concern[^<]{0,200}", r"This article has been retracted"):
            for m in re.findall(pat, html, re.I):
                s = re.sub(r"\s+", " ", m).strip()
                if s and s not in info["notices"]:
                    info["notices"].append(s[:160])
    return info

def main():
    by_pm = defaultdict(list)
    for w in S3["workbooks"]:
        by_pm[w["pmid"]].append(w)

    lines = []
    def log(s=""):
        lines.append(s)

    log("=" * 95)
    log("CLUSTER C114 STEP 4b DEEP CELL-BY-CELL RAW-OOXML & LIVE-NOTICE INSPECTION")
    log("=" * 95)

    for pmid in TARGETS:
        pm = PM_META.get(pmid, {})
        hub = pm.get("hub", S2["final_disk_by_pmid"].get(pmid, {}).get("hub", "?"))
        doi = pm.get("doi", "")
        au_list = [a["full_name"] for a in pm.get("authors", [])]
        live = check_live_corr_and_notices(pmid, doi)

        log("\n" + "#" * 95)
        log(f"PAPER: {hub} | PMID={pmid} | {pm.get('year')} {pm.get('journal_iso')} | DOI={doi}")
        log(f"  Title: {pm.get('title','')}")
        log(f"  Authors (first 3 ... last 3): {au_list[:3]} ... {au_list[-3:]}")
        log(f"  Corr (XML): {live['corr_authors'][:3]}")
        log(f"  PubMed ErrataIn: {pm.get('errata_in')} | Live HTML Notices: {live['notices'][:4]}")

        # Special ICLAC full-context check for PMID 42230551
        if pmid == "42230551":
            xp = Path(S2["pmc_xmls"][pmid]["path"])
            txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xp.read_text(encoding="utf-8", errors="ignore")))
            for m in re.finditer(r"SPC-A1", txt):
                s = max(0, m.start() - 160)
                e = min(len(txt), m.end() + 180)
                log(f"  [ICLAC SPC-A1 CTX]: ...{txt[s:e]}...")
            continue

        wlist = by_pm.get(pmid, [])
        for w in wlist:
            fp = Path(w["path"])
            raw = w["raw_xml"]
            c = w.get("c114", {})
            ve = w.get("ve_hits", [])
            frh = w.get("frh_l1", [])
            if not (ve or frh or c.get("d5_exact_dup_rescue") or c.get("d3_permuted_shift") or c.get("d8_int_or_tail_offset") or raw.get("f_kbmul") or raw.get("f_extref")):
                continue

            # Filter out obvious benigns when printing to keep signal razor sharp!
            log(f"\n  [WB] {w['file']} (F={w['formula_count']}, core={raw.get('core_meta')})")
            mats = None
            def get_mats():
                nonlocal mats
                if mats is None:
                    mats = load_wb_any(fp)
                return mats

            if raw.get("f_kbmul"):
                log(f"    f_kbmul ({len(raw['f_kbmul'])}): {raw['f_kbmul'][:4]}")
                ms = get_mats()
                sn0 = raw["f_kbmul"][0]["sheet"]
                if sn0 in ms:
                    log(f"      sheet '{sn0}' top 5 rows: {[r[:14] for r in ms[sn0][:5]]}")
            if raw.get("f_extref"):
                log(f"    f_extref ({len(raw['f_extref'])}): {raw['f_extref'][:3]} | extLinks={raw.get('external_links')}")

            # Inspect VE_L1: group by sheet/type and show top distinct pairs WITH full headers & values!
            shown_ve = 0
            seen_sig = set()
            for h in ve:
                cat = h.get("category", "")
                title = h.get("title", "")
                loc = h.get("location", {})
                if cat == "excel_hidden_rows_with_data":
                    log(f"    [VE HIDDEN] {title}")
                    ms = get_mats()
                    sn = loc.get("sheet")
                    if sn in ms:
                        for rr in loc.get("rows", [])[:5]:
                            if rr - 1 < len(ms[sn]):
                                log(f"      Row {rr}: {ms[sn][rr-1][:12]}")
                    continue
                ra, rb = loc.get("range_a", ""), loc.get("range_b", "")
                sig = (cat, ra.split("!")[0] if "!" in ra else "", rb.split("!")[0] if "!" in rb else "", title[:45])
                if sig in seen_sig or shown_ve >= 8:
                    continue
                # Skip obvious axis / p-value / coordinate / single-int duplicates in VE_L1 preview if we already saw many
                if any(kw in h.get("summary_zh", "").lower() for kw in ("distance (μm)", "distance (um)", "bregma", "donor size", "log[glutamate]", "energy (ev)", "mAb concentration".lower(), "lobeid", "subclassid", "thred", "no.of mismatches")):
                    continue
                seen_sig.add(sig)
                shown_ve += 1
                log(f"    [VE {cat}] {title}")
                ms = get_mats()
                pa, pb = parse_range(ra), parse_range(rb)
                if pa and pb and pa[0] in ms and pb[0] in ms:
                    log(f"      A ({ra.split('::')[-1]}): {slice_context(ms[pa[0]], pa[1], pa[2], pa[3], pa[4])}")
                    log(f"      B ({rb.split('::')[-1]}): {slice_context(ms[pb[0]], pb[1], pb[2], pb[3], pb[4])}")

            # Inspect D5 exact dup rescues (top 6 non-axis!)
            shown_d5 = 0
            for d in c.get("d5_exact_dup_rescue", []):
                locs = " | ".join(d["locations"])
                if any(kw in locs.lower() for kw in ("log[glutamate]", "concentration", "relative pressure", "distance", "bregma")):
                    continue
                if shown_d5 >= 6:
                    break
                shown_d5 += 1
                log(f"    [D5 len={d['len']} cnt={d['count']}] {d['locations']} | sample4={d['sample4']}")

            # Inspect FRH_L1 (top 4 non-SEQ6-on-10000-row-table)
            shown_frh = 0
            for f in frh:
                det = f.get("detector", "")
                if det == "F5_SEQ6_KEYBOARD_RUN" and "1.2345679" in f.get("summary", ""):
                    continue
                if shown_frh >= 4:
                    break
                shown_frh += 1
                log(f"    [FRH {det}] {f.get('sheet')} | {f.get('location')} | {f.get('summary','')[:220]}")

            # Inspect D3 / D8
            for d in c.get("d3_permuted_shift", [])[:4]:
                log(f"    [D3] {d}")
            for d in c.get("d8_int_or_tail_offset", [])[:4]:
                log(f"    [D8] {d}")

    out_p = OUT_DIR / "step4b_deep_verify.txt"
    out_p.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_p} ({len(lines)} lines, {out_p.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
