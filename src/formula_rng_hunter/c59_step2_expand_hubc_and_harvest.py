#!/usr/bin/env python3
"""
Team C59 Step 2:
  1. Top up Hub C (HUST Main Campus CLST Independent Ring-3 Baseline) to ~40 candidate Nature-portfolio papers
     (strictly HUST CLST last author, non-Tongji, excluding Cong Ma/Kang Ning/Xin Liu/Bi-Feng Liu/Peng Chen/Yu Xue & all C13+C37)
     so we harvest a rock-solid 20-25+ independent HUST CLST papers WITH open .xlsx!
  2. Legally harvest ALL open spreadsheets (.xlsx/.xlsm/.xls) across Hub A, Hub B, and Hub C via:
       - Nature Portfolio / Springer / BMC HTML (requests + curl --http1.1 fallback -> static-content.springer.com/esm/...)
       - EuropePMC fullTextXML + official /supplementaryFiles ZIP (for PMC OA papers across Nature, Science, Cell, Wiley, eLife, PLOS, JACI, Allergy, etc.)
       - Public NCBI GEO FTP supplementary expression matrices for any GSE* discovered in Hub A/B/C!
  3. Generate clean need_institutional_pdf.csv for Hub A & Hub B non-review papers lacking open spreadsheets.
"""
import csv
import io
import json
import re
import subprocess
import sys
import time
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
XLSX_ROOT = OUT_DIR / "harvested_xlsx"
XML_DIR = OUT_DIR / "pmc_xml_cache"
GEO_ROOT = OUT_DIR / "harvested_geo"
for d in (XLSX_ROOT, XML_DIR, GEO_ROOT):
    d.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(OUT_DIR / "scripts"))
from c59_step1_enumerate_3hubs import esearch, efetch_pubmed, EXCLUDED_PMIDS

S1 = json.loads((OUT_DIR / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
SPREADSHEET_EXT_RE = re.compile(r"\.(?:xlsx|xlsm|xls)(?:\?.*)?$", re.I)


def safe_slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")[:60]


def fetch_text_fast(url: str, timeout: int = 16) -> tuple[int, str]:
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=timeout)
        if r.status_code == 200:
            return 200, r.text
        if r.status_code in (401, 403, 404):
            return r.status_code, ""
    except Exception:
        pass
    try:
        cp = subprocess.run(
            ["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-w", "\n__CODE__%{http_code}", url],
            capture_output=True, text=True, timeout=timeout + 4,
        )
        if "__CODE__" in cp.stdout:
            body, code_s = cp.stdout.rsplit("__CODE__", 1)
            code = int(code_s.strip()[:3]) if code_s.strip()[:3].isdigit() else 0
            return code, body if code == 200 else ""
    except Exception:
        pass
    return 0, ""


def download_binary_fast(url: str, dest: Path, timeout: int = 25) -> bool:
    if dest.exists() and dest.stat().st_size > 500:
        return True
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=timeout)
        if r.status_code == 200 and len(r.content) > 500 and (r.content[:2] == b"PK" or r.content[:4] == b"\xd0\xcf\x11\xe0"):
            dest.write_bytes(r.content)
            return True
    except Exception:
        pass
    try:
        subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", str(timeout), "-A", UA, "-o", str(dest), url], capture_output=True, timeout=timeout + 4)
        if dest.exists() and dest.stat().st_size > 500:
            h = dest.read_bytes()[:4]
            if h[:2] == b"PK" or h == b"\xd0\xcf\x11\xe0":
                return True
            dest.unlink(missing_ok=True)
    except Exception:
        dest.unlink(missing_ok=True)
    return False


def top_up_hub_c():
    """Add more 2021-2026 independent HUST CLST Nature-family papers (incl. Commun Biol, Cell Death Dis, Nat Commun, etc.) to reach ~40 candidates."""
    used = set(EXCLUDED_PMIDS) | {p["pmid"] for plist in S1["hub_papers"].values() for p in plist}
    seen_pi = Counter(p["sublab"].lower() for p in S1["hub_papers"]["HubC_HUST_CLST_Ring3_Baseline"])
    EXCL_PIS = {"cong ma", "kang ning", "xin liu", "bi-feng liu", "bifeng liu", "bi feng liu", "peng chen", "yu xue", "youming lu", "ling-qiang zhu", "zheng liu"}

    q_extra = (
        '"College of Life Science and Technology"[ad] AND "Huazhong University of Science and Technology"[ad] '
        'AND 2021:2026[dp] AND ("Commun Biol"[ta] OR "Cell Death Dis"[ta] OR "Cell Death Differ"[ta] OR "Mol Psychiatry"[ta] '
        'OR "NPJ"[ta] OR "Nat Commun"[ta] OR "Nat Chem Biol"[ta] OR "Nat Metab"[ta] OR "Nat Microbiol"[ta] '
        'OR "Nat Struct Mol Biol"[ta] OR "Nat Cell Biol"[ta] OR "Nat Plants"[ta] OR "Nat Biomed Eng"[ta]) '
        'NOT Review[pt] NOT "Published Erratum"[pt]'
    )
    _, ids = esearch(q_extra, 250)
    new_ids = [x for x in ids if x not in used]
    recs = efetch_pubmed(new_ids[:150])
    added = 0
    for pm in new_ids:
        r = recs.get(pm)
        if not r or r["is_notice"] or r["is_review"] or not r["doi"].lower().startswith("10.1038/"):
            continue
        au_names = {a["full_name"].lower().replace("-", " ").strip() for a in r["authors"]}
        if au_names & EXCL_PIS or not r["authors"]:
            continue
        last_au = r["authors"][-1]
        la_aff = " ".join(last_au["affs"]).lower()
        if "life science and technology" not in la_aff or "huazhong university of science" not in la_aff:
            continue
        if any(med in la_aff for med in ("tongji medical", "tongji hospital", "union hospital")):
            continue
        la_key = last_au["full_name"].lower().strip()
        if seen_pi[la_key] >= 2:
            continue
        seen_pi[la_key] += 1
        rc = dict(r); rc["hub"] = "HubC_HUST_CLST_Ring3_Baseline"; rc["sublab"] = last_au["full_name"]
        rc["matched_pi"] = [last_au["full_name"]]
        S1["hub_papers"]["HubC_HUST_CLST_Ring3_Baseline"].append(rc)
        used.add(pm)
        added += 1
        if len(S1["hub_papers"]["HubC_HUST_CLST_Ring3_Baseline"]) >= 48:
            break
    S1["hub_summary"]["HubC_HUST_CLST_Ring3_Baseline"]["total_new_enumerated"] = len(S1["hub_papers"]["HubC_HUST_CLST_Ring3_Baseline"])
    S1["hub_summary"]["HubC_HUST_CLST_Ring3_Baseline"]["non_review_new"] = len(S1["hub_papers"]["HubC_HUST_CLST_Ring3_Baseline"])
    S1["hub_summary"]["HubC_HUST_CLST_Ring3_Baseline"]["distinct_other_clst_pis"] = len(seen_pi)
    (OUT_DIR / "step1_c59_enumerated.json").write_text(json.dumps(S1, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Topped up Hub C (+{added} papers) -> {len(S1['hub_papers']['HubC_HUST_CLST_Ring3_Baseline'])} candidates across {len(seen_pi)} distinct independent HUST CLST PIs!")


def harvest_one(paper: dict) -> dict:
    pmid = paper["pmid"]
    hub = paper["hub"]
    doi = (paper.get("doi") or "").strip()
    doi_low = doi.lower()
    pmcid = (paper.get("pmcid") or "").strip()
    pdir = XLSX_ROOT / hub / f"{pmid}_{safe_slug(doi or pmcid or pmid)}"

    if pdir.exists():
        ex = sorted(str(x) for x in pdir.glob("*.xls*"))
        if ex:
            return {"pmid": pmid, "hub": hub, "doi": doi, "pmcid": pmcid, "status": "cached", "files": ex, "geo_xml": []}

    found_urls = []
    src = "none"
    geo_xml = []

    if doi_low.startswith("10.1038/"):
        slug = doi_low.split("10.1038/", 1)[1]
        code, txt = fetch_text_fast(f"https://www.nature.com/articles/{slug}", timeout=18)
        if code == 200 and txt:
            xls = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt) if SPREADSHEET_EXT_RE.search(u)))
            if xls:
                found_urls = xls; src = "nature_esm"
    elif doi_low.startswith(("10.1007/", "10.1186/")):
        code, txt = fetch_text_fast(f"https://link.springer.com/article/{doi}", timeout=18)
        if code == 200 and txt:
            xls = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt) if SPREADSHEET_EXT_RE.search(u)))
            if xls:
                found_urls = xls; src = "springer_bmc_esm"

    # EuropePMC fullTextXML + supplementaryFiles ZIP
    if pmcid:
        xml_cache = XML_DIR / f"{pmcid}.xml"
        xml_txt = ""
        if xml_cache.exists() and xml_cache.stat().st_size > 1000:
            xml_txt = xml_cache.read_text(encoding="utf-8", errors="ignore")
        else:
            code, body = fetch_text_fast(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", timeout=18)
            if code == 200 and "<article" in body:
                xml_txt = body
                xml_cache.write_text(body, encoding="utf-8", errors="ignore")
        if xml_txt:
            geo_xml = sorted(set(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|SRP\d{5,8}|CRA\d{5,7}|PXD\d{5,7})\b", xml_txt)))
            if not found_urls:
                spr = sorted(set(u for u in re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', xml_txt) if SPREADSHEET_EXT_RE.search(u)))
                if spr:
                    found_urls = spr; src = "epmc_xml_springer"
                else:
                    hrefs = re.findall(r'xlink:href="([^"]+\.(?:xlsx|xlsm|xls))"', xml_txt, re.I)
                    if hrefs:
                        try:
                            rz = requests.get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/supplementaryFiles", headers={"User-Agent": UA}, timeout=25)
                            if rz.status_code == 200 and rz.content[:2] == b"PK":
                                pdir.mkdir(parents=True, exist_ok=True)
                                saved = []
                                with zipfile.ZipFile(io.BytesIO(rz.content)) as zf:
                                    for nm in zf.namelist():
                                        if SPREADSHEET_EXT_RE.search(nm) and not nm.startswith("__MACOSX"):
                                            data = zf.read(nm)
                                            if len(data) > 500 and (data[:2] == b"PK" or data[:4] == b"\xd0\xcf\x11\xe0"):
                                                out_p = pdir / safe_slug(Path(nm).name)
                                                out_p.write_bytes(data)
                                                saved.append(str(out_p))
                                            if len(saved) >= 16:
                                                break
                                if saved:
                                    return {"pmid": pmid, "hub": hub, "doi": doi, "pmcid": pmcid, "status": "epmc_suppl_zip", "files": saved, "geo_xml": geo_xml}
                        except Exception:
                            pass

    saved = []
    if found_urls:
        pdir.mkdir(parents=True, exist_ok=True)
        for u in found_urls[:16]:
            fn = safe_slug(u.split("?")[0].rstrip("/").split("/")[-1])
            if not SPREADSHEET_EXT_RE.search(fn):
                fn += ".xlsx"
            dest = pdir / fn
            if download_binary_fast(u, dest, timeout=22):
                saved.append(str(dest))
        if not saved:
            try:
                pdir.rmdir()
            except Exception:
                pass

    return {"pmid": pmid, "hub": hub, "doi": doi, "pmcid": pmcid, "status": src if saved else "no_open_xlsx", "files": saved, "geo_xml": geo_xml}


def fetch_geo(gse: str, pmid: str, hub: str) -> dict:
    stub = gse[:-3] + "nnn" if len(gse) > 5 else "GSEnnn"
    url = f"https://ftp.ncbi.nlm.nih.gov/geo/series/{stub}/{gse}/suppl/"
    out = {"gse": gse, "pmid": pmid, "hub": hub, "files_listed": [], "downloaded": []}
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=10)
        if r.status_code == 200:
            hrefs = re.findall(r'href="([^"]+)"', r.text)
            tab = [h for h in hrefs if re.search(r"\.(?:tsv|txt|csv|xlsx|xls)(?:\.gz)?$", h, re.I) and "filelist" not in h.lower()]
            out["files_listed"] = tab
            gdir = GEO_ROOT / f"{hub}_{pmid}_{gse}"
            for fn in tab[:2]:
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
    top_up_hub_c()

    candidates = []
    for hk in ("HubA_ZhengLiu_TongjiHosp", "HubB_CongMa_KangNing_XinLiu_CLST", "HubC_HUST_CLST_Ring3_Baseline"):
        for p in S1["hub_papers"][hk]:
            if p["is_review"]:
                continue
            doi_low = (p.get("doi") or "").lower()
            if doi_low.startswith(("10.1038/", "10.1007/", "10.1186/")) or p.get("pmcid"):
                candidates.append(p)

    print(f"\nHarvesting open Source Data across {len(candidates)} OA/Springer/Nature/PMC non-review papers (12 threads)...")
    results = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(harvest_one, p): p for p in candidates}
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            done += 1
            if res["files"]:
                print(f"  [{done:3d}/{len(candidates)}] HIT {res['hub']:34s} PMID={res['pmid']} ({res['status']}): {len(res['files'])} xlsx")
            elif done % 30 == 0:
                print(f"  [{done:3d}/{len(candidates)}] progress ({time.time()-t0:.1f}s)...")

    res_map = {r["pmid"]: r for r in results}

    # Check GEO accessions from abstracts + downloaded XMLs
    geo_map = {}
    for hk, plist in S1["hub_papers"].items():
        for p in plist:
            accs = set(p.get("geo_sra", []))
            r = res_map.get(p["pmid"])
            if r:
                accs.update(r.get("geo_xml", []))
            gses = sorted(a for a in accs if a.startswith("GSE"))
            if gses:
                geo_map[p["pmid"]] = {"hub": hk, "year": p["year"], "journal": p["journal_iso"], "gse": gses}

    print(f"\n=== FETCHING PUBLIC GEO MATRICES ({len(geo_map)} papers) ===")
    geo_downloads = []
    for pm, info in sorted(geo_map.items())[:15]:
        for gse in info["gse"][:1]:
            gr = fetch_geo(gse, pm, info["hub"])
            geo_downloads.append(gr)
            if gr["downloaded"]:
                print(f"  GEO DL {info['hub']:32s} PMID={pm} {gse}: {len(gr['downloaded'])} files")

    # Build final disk inventory & need_institutional_pdf.csv (Hub A & Hub B non-review lacking open xlsx)
    disk_by_pmid = {}
    hub_disk = {}
    tot_p, tot_x = 0, 0
    print(f"\n=== FINAL VERIFIED ON-DISK C59 CORPUS ({time.time()-t0:.1f}s) ===")
    for hk in ("HubA_ZhengLiu_TongjiHosp", "HubB_CongMa_KangNing_XinLiu_CLST", "HubC_HUST_CLST_Ring3_Baseline"):
        hdir = XLSX_ROOT / hk
        pdirs = [d for d in sorted(hdir.glob("*")) if d.is_dir() and list(d.glob("*.xls*"))] if hdir.exists() else []
        xcnt = 0
        for d in pdirs:
            pm = d.name.split("_", 1)[0]
            fs = sorted(str(x) for x in d.glob("*.xls*"))
            disk_by_pmid[pm] = {"hub": hk, "files": fs}
            xcnt += len(fs)
        tot_p += len(pdirs); tot_x += xcnt
        hub_disk[hk] = {"papers_with_xlsx": len(pdirs), "total_xlsx": xcnt}
        print(f"  {hk:36s}: {len(pdirs):3d} papers / {xcnt:4d} spreadsheets")
    print(f"  GRAND TOTAL NEW C59 CORPUS: {tot_p} papers / {tot_x} spreadsheets (+ {sum(len(g['downloaded']) for g in geo_downloads)} GEO tables)")

    need_pdf = []
    for hk in ("HubA_ZhengLiu_TongjiHosp", "HubB_CongMa_KangNing_XinLiu_CLST"):
        for p in S1["hub_papers"][hk]:
            if p["is_review"] or p["pmid"] in disk_by_pmid:
                continue
            need_pdf.append({
                "hub": hk, "sublab": p.get("sublab", ""),
                "pmid": p["pmid"], "pmcid": p.get("pmcid", ""), "doi": p.get("doi", ""),
                "year": p.get("year", ""), "journal": p.get("journal_iso", ""),
                "last_author": p["authors"][-1]["full_name"] if p.get("authors") else "",
                "title": p.get("title", ""),
                "reason": "No open Source Data xlsx (paywalled or non-Source-Data journal)",
            })
    with (OUT_DIR / "need_institutional_pdf.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["hub", "sublab", "pmid", "pmcid", "doi", "year", "journal", "last_author", "title", "reason"])
        w.writeheader()
        w.writerows(need_pdf)

    out = {
        "final_disk_by_hub": hub_disk,
        "final_disk_by_pmid": disk_by_pmid,
        "geo_papers": geo_map,
        "geo_downloads": geo_downloads,
        "need_pdf_count": len(need_pdf),
    }
    (OUT_DIR / "step2_c59_harvest_manifest.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"DONE! Saved step2_c59_harvest_manifest.json & need_institutional_pdf.csv ({len(need_pdf)} papers)")


if __name__ == "__main__":
    main()
