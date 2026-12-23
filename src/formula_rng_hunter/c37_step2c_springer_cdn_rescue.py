#!/usr/bin/env python3
"""Fast (<30s) rescue of Lab 1-4 Springer CDN files (via cached XML + fast 3s probe on MOESM3..12 .xlsx) + GEO matrices."""
import csv
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C37_hust_tongji_escalation")
S1 = json.loads((OUT_DIR / "step1_4labs_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_harvest_manifest.json").read_text(encoding="utf-8"))
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
GEO_ROOT.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"


def safe_slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:60]


def springer_prefix_from_doi(doi: str) -> str:
    m = re.match(r"^10\.(?:1038|1007|1186)/s(\d+)-(\d{3,4})-0*(\d+)-[0-9a-zA-Z]+$", doi.strip(), re.I)
    if m:
        jnum, yr, art = m.group(1), m.group(2), m.group(3)
        if len(yr) == 3:
            yr = "2" + yr
        elif len(yr) == 2:
            yr = "20" + yr
        return f"{jnum}_{yr}_{art}"
    return ""


def rescue_one(paper: dict) -> dict:
    pmid = paper["pmid"]
    lab = paper["lab"]
    doi = (paper.get("doi") or "").strip()
    pmcid = (paper.get("pmcid") or "").strip()
    pdir = XLSX_ROOT / lab / f"{pmid}_{safe_slug(doi or pmcid or pmid)}"
    if pdir.exists() and list(pdir.glob("*.xls*")):
        return {"pmid": pmid, "lab": lab, "rescued": 0}

    sess = requests.Session()
    sess.headers.update({"User-Agent": UA})
    cand_urls = []
    doi_enc = quote(doi, safe="")

    # 1. Cached XML exact xlsx filenames
    xml_path = XML_DIR / f"{pmcid}.xml" if pmcid else None
    if xml_path and xml_path.exists():
        txt = xml_path.read_text(encoding="utf-8", errors="ignore")
        hrefs = sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xlsm|xls))"', txt, re.I)))
        if hrefs and doi.lower().startswith(("10.1038/", "10.1007/", "10.1186/")):
            for h in hrefs:
                fn = Path(h).name
                cand_urls.append(f"https://static-content.springer.com/esm/art%3A{doi_enc}/MediaObjects/{fn}")

    # 2. Fast probe MOESM3..10_ESM.xlsx (3s timeout!) for 10.1038 papers (2019+)
    if not cand_urls and doi.lower().startswith("10.1038/") and (paper.get("year") or "0") >= "2019":
        pref = springer_prefix_from_doi(doi)
        if pref:
            base = f"https://static-content.springer.com/esm/art%3A{doi_enc}/MediaObjects/"
            for k in range(3, 12):
                u = f"{base}{pref}_MOESM{k}_ESM.xlsx"
                try:
                    r = sess.head(u, timeout=3)
                    if r.status_code == 200:
                        cand_urls.append(u)
                except Exception:
                    break  # bail out fast on network error

    saved = []
    if cand_urls:
        pdir.mkdir(parents=True, exist_ok=True)
        for u in cand_urls[:20]:
            fname = safe_slug(u.split("/")[-1])
            dest = pdir / fname
            try:
                r = sess.get(u, timeout=15)
                if r.status_code == 200 and len(r.content) > 500 and (r.content[:2] == b"PK" or r.content[:4] == b"\xd0\xcf\x11\xe0"):
                    dest.write_bytes(r.content)
                    saved.append(str(dest))
            except Exception:
                pass
        if not saved:
            try:
                pdir.rmdir()
            except Exception:
                pass
    return {"pmid": pmid, "lab": lab, "rescued": len(saved), "files": saved}


def fetch_geo(gse: str, pmid: str, lab: str) -> dict:
    stub = gse[:-3] + "nnn" if len(gse) > 5 else "GSEnnn"
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{stub}/{gse}/suppl/"
    out = {"gse": gse, "pmid": pmid, "lab": lab, "files_listed": [], "downloaded": []}
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=10)
        if r.status_code == 200:
            hrefs = re.findall(r'href="([^"]+)"', r.text)
            tab_files = [h for h in hrefs if re.search(r"\.(?:tsv|txt|csv|xlsx|xls)(?:\.gz)?$", h, re.I) and "filelist" not in h.lower()]
            out["files_listed"] = tab_files
            gdir = GEO_ROOT / f"{lab}_{pmid}_{gse}"
            for fn in tab_files[:3]:
                fu = url + fn
                hr = requests.head(fu, headers={"User-Agent": UA}, timeout=6)
                sz = int(hr.headers.get("Content-Length", "0") or 0)
                if 1000 < sz < 12 * 1024 * 1024:
                    gdir.mkdir(parents=True, exist_ok=True)
                    dr = requests.get(fu, headers={"User-Agent": UA}, timeout=20)
                    if dr.status_code == 200:
                        dp = gdir / safe_slug(fn)
                        dp.write_bytes(dr.content)
                        out["downloaded"].append(str(dp))
    except Exception as e:
        out["err"] = type(e).__name__
    return out


def main():
    t0 = time.time()
    print(f"Cached XML count: {len(list(XML_DIR.glob('*.xml')))}")
    targets = []
    for lab in ("Lab1_QiubaiLi_AnbinHuang", "Lab2_PingLiu", "Lab3_NingWu", "Lab4_BiFengLiu_PengChen_YuXue"):
        for p in S1["lab_papers"][lab]:
            if p["is_review"]:
                continue
            doi = (p.get("doi") or "").strip()
            pmcid = (p.get("pmcid") or "").strip()
            pdir = XLSX_ROOT / lab / f"{p['pmid']}_{safe_slug(doi or pmcid or p['pmid'])}"
            if pdir.exists() and list(pdir.glob("*.xls*")):
                continue
            if doi.lower().startswith(("10.1038/", "10.1007/", "10.1186/")):
                targets.append(p)

    print(f"Fast-probing {len(targets)} Springer/Nature/BMC papers (16 threads, 3s HEAD timeout)...")
    with ThreadPoolExecutor(max_workers=16) as ex:
        for res in ex.map(rescue_one, targets):
            if res["rescued"] > 0:
                print(f"  RESCUED {res['lab']:30s} PMID={res['pmid']}: +{res['rescued']} xlsx")

    print("\n=== GEO SUPPLEMENTARY TABLES ===")
    geo_results = []
    for pm, info in sorted(S2.get("geo_papers", {}).items()):
        for gse in info["gse"][:2]:
            gr = fetch_geo(gse, pm, info["lab"])
            geo_results.append(gr)
            print(f"  {info['lab']:28s} PMID={pm} {gse}: listed={len(gr['files_listed'])}, dl={len(gr['downloaded'])}")

    disk_by_pmid = {}
    lab_disk = {}
    tot_p, tot_x = 0, 0
    print(f"\n=== FINAL ON-DISK C37 CORPUS ({time.time()-t0:.1f}s) ===")
    for lab in ("Lab1_QiubaiLi_AnbinHuang", "Lab2_PingLiu", "Lab3_NingWu", "Lab4_BiFengLiu_PengChen_YuXue"):
        ldir = XLSX_ROOT / lab
        pdirs = [d for d in sorted(ldir.glob("*")) if d.is_dir() and list(d.glob("*.xls*"))] if ldir.exists() else []
        xcnt = 0
        for d in pdirs:
            pm = d.name.split("_", 1)[0]
            fs = sorted(str(x) for x in d.glob("*.xls*"))
            disk_by_pmid[pm] = {"lab": lab, "files": fs}
            xcnt += len(fs)
        tot_p += len(pdirs); tot_x += xcnt
        lab_disk[lab] = {"papers_with_xlsx": len(pdirs), "total_xlsx": xcnt}
        print(f"  {lab:32s}: {len(pdirs):3d} papers / {xcnt:4d} spreadsheets")
    print(f"  GRAND TOTAL: {tot_p} papers / {tot_x} spreadsheets (+ {sum(len(g['downloaded']) for g in geo_results)} GEO tables)")

    need_pdf = []
    for lab in ("Lab1_QiubaiLi_AnbinHuang", "Lab2_PingLiu", "Lab3_NingWu", "Lab4_BiFengLiu_PengChen_YuXue"):
        for p in S1["lab_papers"][lab]:
            if p["is_review"] or p["pmid"] in disk_by_pmid:
                continue
            need_pdf.append({
                "lab": lab, "matched_pi": "; ".join(p.get("matched_pi", [])),
                "pmid": p["pmid"], "pmcid": p.get("pmcid", ""), "doi": p.get("doi", ""),
                "year": p.get("year", ""), "journal": p.get("journal_iso", ""),
                "last_author": p["authors"][-1]["full_name"] if p.get("authors") else "",
                "title": p.get("title", ""), "reason": "No open Source Data xlsx (paywalled or non-Source-Data journal)",
            })
    with (OUT_DIR / "need_institutional_pdf.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["lab", "matched_pi", "pmid", "pmcid", "doi", "year", "journal", "last_author", "title", "reason"])
        w.writeheader()
        w.writerows(need_pdf)

    S2["final_disk_by_lab"] = lab_disk
    S2["final_disk_by_pmid"] = disk_by_pmid
    S2["geo_downloads"] = geo_results
    S2["need_pdf_count"] = len(need_pdf)
    (OUT_DIR / "step2_harvest_manifest.json").write_text(json.dumps(S2, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE! Saved manifest & need_institutional_pdf.csv ({len(need_pdf)} papers)")


if __name__ == "__main__":
    main()
