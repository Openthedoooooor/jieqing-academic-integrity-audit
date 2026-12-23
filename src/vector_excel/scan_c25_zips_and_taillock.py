#!/usr/bin/env python3
"""Scan all remaining C25 Nature 10.1038 papers for .zip/.xls ESMs, unpack & audit them,
AND run 0.1-multiple tail-preserving shift scan across ALL C25 .xlsx files."""
import hashlib
import json
import math
import re
import socket
import sys
import urllib.request
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from openpyxl.utils import get_column_letter

sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
from excel_forensics import _parse_xlsx_xml, audit_excel_files

_orig = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, t=0, pr=0, fl=0: _orig(h, p, socket.AF_INET, t, pr, fl)

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C25_ibp_sysucc_zzu")
p1 = json.loads((BASE / "c25_phase1_portfolio.json").read_text())
p2 = json.loads((BASE / "c25_phase2_audit_complete.json").read_text())


def fetch_esm_links(item):
    lab_id, r = item
    art_id = r["doi"].split("/", 1)[1]
    url = f"https://www.nature.com/articles/{art_id}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=8).read().decode("utf-8", errors="replace")
        links = list(dict.fromkeys(re.findall(
            r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:zip|xls|xlsx)', html, re.I
        )))
        # Keep only .zip or .xls (not already-fetched .xlsx unless missed)
        zlinks = [u for u in links if u.lower().endswith((".zip", ".xls", ".xlsx"))]
        return (lab_id, r, zlinks, None)
    except Exception as e:
        return (lab_id, r, [], str(e)[:80])


def dp_cnt(s):
    if "e" in s.lower():
        return 4
    if "." not in s:
        return 0
    return len(s.split(".", 1)[1].rstrip("0"))


OMICS_RE = re.compile(
    r"(p[\._-]?val|padj|fdr|log2?fc|count|depth|peptide|score|fpr|tpr|auc|position|start|end|1000g|gnomad|af$|chr|coord|upstream|downstream|exon)",
    re.I,
)


def scan_taillock_01(fp: Path):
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
            if rec.float_value is not None and rec.formula is None and math.isfinite(rec.float_value) and abs(rec.float_value) < 1e12:
                by_col[rec.col].append(rec)
        col_maps = {}
        col_hdrs = {}
        for ci in sorted(by_col.keys()):
            crecs = sorted(by_col[ci], key=lambda r: r.row)
            if len(crecs) < 4 or len(crecs) > 400:
                continue
            r0 = crecs[0].row
            hdr = " | ".join(
                sh["cells"][(hr, ci)].text_value.strip()
                for hr in range(max(1, r0 - 3), r0)
                if (hr, ci) in sh["cells"] and sh["cells"][(hr, ci)].text_value
            )
            if OMICS_RE.search(hdr):
                continue
            col_maps[ci] = {
                r.row: (r.float_value, r.raw_value_str or repr(r.float_value), dp_cnt(r.raw_value_str or repr(r.float_value)))
                for r in crecs
            }
            col_hdrs[ci] = hdr
        cids = sorted(col_maps.keys())
        for i in range(len(cids)):
            c1 = cids[i]
            m1 = col_maps[c1]
            for j in range(i + 1, min(len(cids), i + 12)):
                c2 = cids[j]
                m2 = col_maps[c2]
                common_r = sorted(set(m1.keys()) & set(m2.keys()))
                if len(common_r) < 4:
                    continue
                matched = []
                diffs = set()
                for rr in common_r:
                    v1, s1, d1 = m1[rr]
                    v2, s2, d2 = m2[rr]
                    if d1 >= 4 and d2 >= 4:
                        diff = v2 - v1
                        # Exclude tiny 0 diffs; allow 0.1-multiple shifts (including integer shifts!)
                        if abs(diff) >= 0.09 and abs(diff * 10.0 - round(diff * 10.0)) <= 1e-5:
                            rd = round(diff, 4)
                            matched.append((rr, rd, s1, s2))
                            diffs.add(rd)
                if len(matched) >= 4:
                    hits.append({
                        "file": fp.name,
                        "sheet": sh["name"],
                        "col1": f"{get_column_letter(c1)}({col_hdrs[c1][:24]})",
                        "col2": f"{get_column_letter(c2)}({col_hdrs[c2][:24]})",
                        "n_rows": len(matched),
                        "n_distinct_diffs": len(diffs),
                        "samples": matched[:6],
                    })
    return hits


def main():
    got = {str(pr["pmid"]) for pr in p2["paper_results"] if pr["xlsx_audited"]}
    cands = []
    for lab_id, rows in p1["lab_portfolios"].items():
        for r in rows:
            if r["doi"].startswith("10.1038/") and str(r["pmid"]) not in got:
                cands.append((lab_id, r))
    print(f"Checking {len(cands)} Nature 10.1038 papers (all 5 labs) for .zip/.xls/.xlsx ESMs...", flush=True)

    found_esms = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(fetch_esm_links, item) for item in cands]
        for fut in as_completed(futs):
            lab_id, r, links, err = fut.result()
            if links:
                found_esms.append({"lab_id": lab_id, "pmid": str(r["pmid"]), "year": r["pub_year"], "journal": r["iso_journal"], "doi": r["doi"], "title": r["title"], "links": links})
                print(f"  FOUND [{lab_id[:10]}] PMID {r['pmid']} ({r['pub_year']} {r['iso_journal']}): {links}", flush=True)

    print(f"Total Nature papers with extra .zip/.xls/.xlsx ESMs: {len(found_esms)}", flush=True)

    # Download & extract .zip / .xlsx ESMs!
    extra_audited = []
    zip_dir = BASE / "downloads/xlsx_from_zip"
    zip_dir.mkdir(parents=True, exist_ok=True)
    for item in found_esms:
        lab_id = item["lab_id"]
        pmid = item["pmid"]
        out_d = zip_dir / lab_id / pmid
        out_d.mkdir(parents=True, exist_ok=True)
        extracted = []
        for url in item["links"]:
            fname = url.split("/")[-1].split("?")[0]
            if fname.lower().endswith(".zip"):
                zpath = out_d / fname
                try:
                    if not zpath.exists():
                        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                        data = urllib.request.urlopen(req, timeout=25).read()
                        if len(data) <= 30 * 1024 * 1024:
                            zpath.write_bytes(data)
                    if zpath.exists():
                        with zipfile.ZipFile(zpath) as zf:
                            for m in zf.namelist():
                                if m.lower().endswith(".xlsx") and "__MACOSX" not in m and not Path(m).name.startswith("._"):
                                    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", Path(m).name)
                                    dest = out_d / f"fromzip_{safe_name}"
                                    dest.write_bytes(zf.read(m))
                                    extracted.append(dest)
                except Exception as e:
                    print(f"    ZIP err {pmid} {fname}: {e}", flush=True)
            elif fname.lower().endswith(".xlsx"):
                dest = out_d / fname
                try:
                    if not dest.exists():
                        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                        data = urllib.request.urlopen(req, timeout=20).read()
                        if len(data) <= 25 * 1024 * 1024:
                            dest.write_bytes(data)
                    if dest.exists():
                        extracted.append(dest)
                except Exception as e:
                    print(f"    XLSX err {pmid} {fname}: {e}", flush=True)
        # Deduplicate by sha256 & audit
        seen_h = set()
        uniq_files = []
        for ef in extracted:
            h = hashlib.sha256(ef.read_bytes()).hexdigest()
            if h not in seen_h:
                seen_h.add(h)
                uniq_files.append(ef)
        if uniq_files:
            print(f"  Auditing {len(uniq_files)} newly unpacked xlsx for [{lab_id[:10]}] PMID {pmid}...", flush=True)
            res = audit_excel_files([str(f) for f in uniq_files])
            extra_audited.append({
                "lab_id": lab_id,
                "pmid": pmid,
                "year": item["year"],
                "journal": item["journal"],
                "doi": item["doi"],
                "title": item["title"],
                "files": [f.name for f in uniq_files],
                "t1": res.get("tier1_exact_duplicates", [])[:15],
                "t2": res.get("tier2_offset_duplicates", [])[:15],
                "t3": res.get("tier3_linear_duplicates", [])[:10],
                "hidden_sheets": res.get("hidden_sheets", []),
                "formula_anomalies": res.get("formula_anomalies", [])[:10],
            })
            print(f"    -> T1={len(res.get('tier1_exact_duplicates', []))} T2={len(res.get('tier2_offset_duplicates', []))} T3={len(res.get('tier3_linear_duplicates', []))} hidden={len(res.get('hidden_sheets', []))}", flush=True)

    # Now run 0.1-multiple tail-lock scan across ALL C25 downloaded xlsx + newly unpacked zip xlsx!
    print("\n=== 0.1-MULTIPLE TAIL-PRESERVING SHIFT SCAN (ALL C25 XLSX) ===", flush=True)
    all_xlsx = sorted(list((BASE / "downloads/xlsx").rglob("*.xlsx")) + list(zip_dir.rglob("*.xlsx")))
    print(f"Scanning {len(all_xlsx)} .xlsx files...", flush=True)
    all_tl01 = []
    for fp in all_xlsx:
        parts = fp.parts
        lab_id, pmid = parts[-3], parts[-2]
        if pmid == "31015415":
            continue  # Exclude C7 bridge from NEW scan
        hs = scan_taillock_01(fp)
        for h in hs:
            h["lab_id"] = lab_id
            h["pmid"] = pmid
            all_tl01.append(h)

    print(f"Total 0.1-multiple tail-lock column pairs found (excl C7 bridge): {len(all_tl01)}", flush=True)
    for h in all_tl01[:40]:
        print(f"  [{h['lab_id'][:10]}] PMID {h['pmid']} | {h['file']}::{h['sheet']} | {h['col1']} vs {h['col2']} | n={h['n_rows']} ndiff={h['n_distinct_diffs']} | {h['samples'][:3]}", flush=True)

    out_path = BASE / "c25_zips_and_taillock.json"
    out_path.write_text(json.dumps({
        "found_esms": found_esms,
        "extra_audited": extra_audited,
        "taillock_01_hits": all_tl01,
    }, indent=2, ensure_ascii=False))
    print(f"\nSaved {out_path}", flush=True)


if __name__ == "__main__":
    main()
