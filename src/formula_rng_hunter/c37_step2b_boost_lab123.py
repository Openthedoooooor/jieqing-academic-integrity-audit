#!/usr/bin/env python3
"""
Team C37 Step 2B: Targeted Second-Pass Legal OA Rescue for Labs 1, 2, 3 + GEO Supplement Check!
Inspects why Lab 1/2/3 Nat/Spr/BMC/PMC papers had 0 xlsx in Step 2, retries via:
  1. NCBI PMC efetch XML (db=pmc) + PMC OA API (oa.fcgi) -> official NCBI FTP/HTTPS tarball xlsx extraction!
  2. Nature/Springer curl retry with --tlsv1.2 / --http1.1 for remaining 10.1038/10.1007/10.1186 Lab 1/2/3 papers.
  3. GEO supplementary files listing for all GSE accessions discovered in Labs 1-4.
"""
import io
import json
import re
import subprocess
import tarfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_harvest_manifest.json").read_text(encoding="utf-8"))
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
GEO_ROOT = OUT_DIR / "harvested_geo"
GEO_ROOT.mkdir(exist_ok=True)

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"
SPREADSHEET_EXT_RE = re.compile(r"\.(?:xlsx|xlsm|xls)(?:\?.*)?$", re.I)

RES_MAP = {r["pmid"]: r for r in S2["results"]}


def safe_slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:60]


def curl_get(url: str, timeout: int = 25) -> tuple[int, bytes]:
    try:
        cp = subprocess.run(
            ["curl", "-sSL", "--http1.1", "--retry", "2", "--retry-delay", "1", "--max-time", str(timeout), "-A", UA, "-w", "\n__CODE__%{http_code}", url],
            capture_output=True, timeout=timeout + 10,
        )
        raw = cp.stdout
        if b"__CODE__" in raw:
            body, code_b = raw.rsplit(b"__CODE__", 1)
            code = int(code_b.strip()[:3]) if code_b.strip()[:3].isdigit() else 0
            return code, body if code == 200 else b""
    except Exception:
        pass
    return 0, b""


def rescue_paper(paper: dict) -> dict:
    pmid = paper["pmid"]
    lab = paper["lab"]
    doi = (paper.get("doi") or "").strip()
    doi_low = doi.lower()
    pmcid = (paper.get("pmcid") or "").strip()
    pdir = XLSX_ROOT / lab / f"{pmid}_{safe_slug(doi or pmcid or pmid)}"

    if pdir.exists() and list(pdir.glob("*.xls*")):
        return {"pmid": pmid, "lab": lab, "rescued": 0, "status": "already_had"}

    urls = []
    method = "none"

    # 1. Nature / Springer / BMC direct curl retry
    if doi_low.startswith("10.1038/"):
        slug = doi_low.split("10.1038/", 1)[1]
        code, body = curl_get(f"https://www.nature.com/articles/{slug}", timeout=25)
        if code == 200 and body:
            txt = body.decode("utf-8", errors="ignore")
            urls = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt) if SPREADSHEET_EXT_RE.search(u)))
            if urls:
                method = "nature_curl_rescue"
    elif doi_low.startswith(("10.1007/", "10.1186/")):
        code, body = curl_get(f"https://link.springer.com/article/{doi}", timeout=25)
        if code == 200 and body:
            txt = body.decode("utf-8", errors="ignore")
            urls = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt) if SPREADSHEET_EXT_RE.search(u)))
            if urls:
                method = "springer_curl_rescue"

    # 2. If still none and PMCID present, try official NCBI PMC OA API (oa.fcgi -> HTTPS tarball!)
    if not urls and pmcid:
        code, oa_xml = curl_get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}", timeout=18)
        if code == 200 and b"format=\"tgz\"" in oa_xml:
            m = re.search(rb'format="tgz"\s+href="([^"]+)"', oa_xml)
            if m:
                tgz_url = m.group(1).decode("utf-8").replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
                c2, tgz_bytes = curl_get(tgz_url, timeout=45)
                if c2 == 200 and len(tgz_bytes) > 1000:
                    try:
                        saved = []
                        with tarfile.open(fileobj=io.BytesIO(tgz_bytes), mode="r:gz") as tf:
                            for mem in tf.getmembers():
                                if mem.isfile() and SPREADSHEET_EXT_RE.search(mem.name):
                                    fobj = tf.extractfile(mem)
                                    if fobj:
                                        data = fobj.read()
                                        if len(data) > 500 and (data[:2] == b"PK" or data[:4] == b"\xd0\xcf\x11\xe0"):
                                            pdir.mkdir(parents=True, exist_ok=True)
                                            out_p = pdir / safe_slug(Path(mem.name).name)
                                            out_p.write_bytes(data)
                                            saved.append(str(out_p))
                                    if len(saved) >= 20:
                                        break
                        if saved:
                            return {"pmid": pmid, "lab": lab, "rescued": len(saved), "files": saved, "status": "ncbi_oa_tgz"}
                    except Exception:
                        pass

    saved = []
    if urls:
        pdir.mkdir(parents=True, exist_ok=True)
        for u in urls[:20]:
            fname = safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
            if not SPREADSHEET_EXT_RE.search(fname):
                fname += ".xlsx"
            dest = pdir / fname
            c, data = curl_get(u, timeout=30)
            if c == 200 and len(data) > 500 and (data[:2] == b"PK" or data[:4] == b"\xd0\xcf\x11\xe0"):
                dest.write_bytes(data)
                saved.append(str(dest))
        if not saved:
            try:
                pdir.rmdir()
            except Exception:
                pass

    return {"pmid": pmid, "lab": lab, "rescued": len(saved), "files": saved, "status": method if saved else "still_no_xlsx"}


def main():
    print("=== INSPECTING LAB 1, 2, 3 MISSING HARVEST CANDIDATES ===")
    targets = []
    for lab in ("Lab1_QiubaiLi_AnbinHuang", "Lab2_PingLiu", "Lab3_NingWu"):
        for p in S1["lab_papers"][lab]:
            if p["is_review"]:
                continue
            r = RES_MAP.get(p["pmid"])
            if r and r.get("files"):
                continue
            doi_low = (p.get("doi") or "").lower()
            if doi_low.startswith(("10.1038/", "10.1007/", "10.1186/")) or p.get("pmcid"):
                targets.append(p)
                if doi_low.startswith(("10.1038/", "10.1007/", "10.1186/")):
                    print(f"  RETRY {lab:24s} PMID={p['pmid']} ({p['year']} {p['journal_iso']}) DOI={p['doi']} PMC={p['pmcid']} prev={r['status'] if r else 'none'}")

    print(f"\nRunning targeted OA rescue on {len(targets)} Lab 1/2/3 papers (8 threads)...")
    t0 = time.time()
    rescued_list = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(rescue_paper, p): p for p in targets}
        for fut in as_completed(futs):
            res = fut.result()
            if res["rescued"] > 0:
                rescued_list.append(res)
                print(f"  RESCUED {res['lab']:24s} PMID={res['pmid']} ({res['status']}): +{res['rescued']} xlsx")

    # Update step2_harvest_manifest.json with rescued files!
    for res in rescued_list:
        pm = res["pmid"]
        if pm in RES_MAP:
            RES_MAP[pm]["files"] = res["files"]
            RES_MAP[pm]["status"] = res["status"]
        else:
            S2["results"].append({"pmid": pm, "lab": res["lab"], "doi": "", "pmcid": "", "status": res["status"], "files": res["files"], "geo_xml": []})

    # Recompute totals on disk across all 4 labs
    print(f"\n=== FINAL DISK TOTALS ACROSS ALL 4 LABS ({time.time()-t0:.1f}s) ===")
    tot_p = 0
    tot_x = 0
    for lab in ("Lab1_QiubaiLi_AnbinHuang", "Lab2_PingLiu", "Lab3_NingWu", "Lab4_BiFengLiu_PengChen_YuXue"):
        ldir = XLSX_ROOT / lab
        pdirs = [d for d in sorted(ldir.glob("*")) if d.is_dir() and list(d.glob("*.xls*"))] if ldir.exists() else []
        xcnt = sum(len(list(d.glob("*.xls*"))) for d in pdirs)
        tot_p += len(pdirs)
        tot_x += xcnt
        print(f"  {lab:32s}: {len(pdirs):3d} papers / {xcnt:4d} spreadsheets")
    print(f"  GRAND TOTAL NEW C37 CORPUS: {tot_p} papers / {tot_x} spreadsheets")

    # Also collect ALL unique GSE accessions found across step1 abstracts + step2 XMLs!
    gse_map = {}
    for lab, plist in S1["lab_papers"].items():
        for p in plist:
            accs = set(p.get("geo_sra", []))
            r = RES_MAP.get(p["pmid"])
            if r:
                accs.update(r.get("geo_xml", []))
            gses = sorted(a for a in accs if a.startswith("GSE"))
            if gses:
                gse_map[p["pmid"]] = {"lab": lab, "year": p["year"], "journal": p["journal_iso"], "gse": gses}
    print(f"\n=== GEO ACCESSIONS DISCOVERED ACROSS ALL 4 LABS ({len(gse_map)} papers) ===")
    for pm, info in sorted(gse_map.items()):
        print(f"  {info['lab']:30s} PMID={pm} ({info['year']} {info['journal']}): {info['gse']}")

    S2["geo_papers"] = gse_map
    (OUT_DIR / "step2_harvest_manifest.json").write_text(json.dumps(S2, indent=2, ensure_ascii=False), encoding="utf-8")
    print("DONE! Updated step2_harvest_manifest.json")


if __name__ == "__main__":
    main()
