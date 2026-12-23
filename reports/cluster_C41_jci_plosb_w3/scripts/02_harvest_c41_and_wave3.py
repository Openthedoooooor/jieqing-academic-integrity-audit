#!/usr/bin/env python3
"""Step 2: Harvest ALL legal open Source Data (.xlsx/.xls) + PMC XML for:
  - Part 1: Cluster C41 (all 4 labs, 169 papers) via AWS S3 pmc-oa-opendata + Nature Portfolio open ESM HTML
  - Part 2: Wave-3 JCI (target 60) + PLOS Biology (target 60) strictly untouched unflagged Chinese papers via AWS S3
Also generates need_institutional_pdf.csv for Part-1 paywalled/no-open-data papers.
"""

import concurrent.futures
import csv
import json
import os
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
S3_BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com"
MAX_FILE_BYTES = 45 * 1024 * 1024  # 45 MB cap per xlsx

def s3_list_pmcid(pmcid: str) -> list[dict]:
    """List files in AWS S3 pmc-oa-opendata for a PMCID using curl (fast & reliable on R2)."""
    url = f"{S3_BUCKET}/?list-type=2&prefix={pmcid}."
    res = subprocess.run(
        ["curl", "-sS", "--max-time", "18", url],
        capture_output=True, text=True, check=False
    )
    if res.returncode != 0 or "<ListBucketResult" not in res.stdout:
        return []
    out = []
    try:
        root = ET.fromstring(res.stdout)
        ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
        for c in root.findall("s3:Contents", ns):
            k = c.findtext("s3:Key", "", ns)
            sz = int(c.findtext("s3:Size", "0", ns) or 0)
            if k:
                out.append({"key": k, "size": sz})
    except ET.ParseError:
        pass
    return out

def curl_download(url: str, dest: Path, timeout: int = 45) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 100:
        return True
    tmp = dest.with_suffix(dest.suffix + ".part")
    res = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(timeout), "-o", str(tmp), "-w", "%{http_code}", url],
        capture_output=True, text=True, check=False
    )
    code = res.stdout.strip()
    if res.returncode == 0 and code == "200" and tmp.exists() and tmp.stat().st_size > 100:
        tmp.rename(dest)
        return True
    if tmp.exists():
        tmp.unlink()
    return False

def fetch_nature_esm_urls(doi: str) -> list[str]:
    """For 10.1038/* DOIs, fetch open article HTML and extract static-content.springer.com/esm/*.xlsx|.xls URLs."""
    if not doi or not doi.lower().startswith("10.1038/"):
        return []
    slug = doi.split("/", 1)[1].strip()
    url = f"https://www.nature.com/articles/{slug}"
    res = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", "20", "-A", "Mozilla/5.0 (compatible; AcademicAudit/1.0)", url],
        capture_output=True, text=True, check=False
    )
    if res.returncode != 0 or not res.stdout:
        return []
    html = res.stdout
    urls = re.findall(r'https://static-content\.springer\.com/esm/[^"\'\s<>]+\.(?:xlsx|xls)', html, re.I)
    # Deduplicate preserving order
    seen, out = set(), []
    for u in urls:
        u_clean = u.replace("&amp;", "&")
        if u_clean not in seen:
            seen.add(u_clean)
            out.append(u_clean)
    return out

def harvest_part1_paper(item: tuple[str, dict]) -> dict:
    lab_id, rec = item
    pmid = rec["pmid"]
    pmcid = rec.get("pmcid", "")
    doi = rec.get("doi", "")
    out_dir = BASE / "xlsx_part1" / lab_id / (pmcid if pmcid else f"PMID_{pmid}")
    xml_dir = BASE / "pmc_xml_part1" / lab_id

    downloaded_xlsx = []
    skipped_large = []
    s3_xml_path = ""
    s3_has_any = False

    # 1. Try AWS S3 if PMCID exists
    if pmcid:
        objs = s3_list_pmcid(pmcid)
        if objs:
            s3_has_any = True
            # Download PMC XML for statcheck
            xml_objs = [o for o in objs if o["key"].lower().endswith(".xml")]
            if xml_objs:
                xml_key = xml_objs[0]["key"]
                xml_dest = xml_dir / f"{pmcid}.xml"
                if curl_download(f"{S3_BUCKET}/{xml_key}", xml_dest, timeout=30):
                    s3_xml_path = str(xml_dest)
            # Download Excel files
            for o in objs:
                k = o["key"]
                low = k.lower()
                if low.endswith(".xlsx") or low.endswith(".xls"):
                    fname = Path(k).name
                    if o["size"] > MAX_FILE_BYTES:
                        skipped_large.append({"file": fname, "size": o["size"], "source": "s3"})
                        continue
                    dest = out_dir / fname
                    if curl_download(f"{S3_BUCKET}/{k}", dest, timeout=50):
                        downloaded_xlsx.append({
                            "file": fname, "path": str(dest),
                            "size": dest.stat().st_size, "source": "s3"
                        })

    # 2. Try Nature Portfolio legal open ESM HTML if DOI is 10.1038/* (catches non-PMCID & Nature Source Data!)
    nature_esm_found = []
    if doi.lower().startswith("10.1038/"):
        time.sleep(0.35)
        esm_urls = fetch_nature_esm_urls(doi)
        nature_esm_found = esm_urls
        existing_names = {d["file"].lower() for d in downloaded_xlsx}
        for u in esm_urls:
            fname = Path(u.split("?")[0]).name
            if fname.lower() in existing_names:
                continue
            dest = out_dir / fname
            if curl_download(u, dest, timeout=50):
                sz = dest.stat().st_size
                if sz > MAX_FILE_BYTES:
                    dest.unlink()
                    skipped_large.append({"file": fname, "size": sz, "source": "nature_esm"})
                else:
                    downloaded_xlsx.append({
                        "file": fname, "path": str(dest),
                        "size": sz, "source": "nature_esm"
                    })
                    existing_names.add(fname.lower())

    # 3. If PMCID exists but S3 had no XML, try NCBI efetch db=pmc for statcheck (legal OA full text only)
    if pmcid and not s3_xml_path:
        xml_dest = xml_dir / f"{pmcid}.xml"
        if not xml_dest.exists():
            time.sleep(0.45)
            url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml"
            res = subprocess.run(["curl", "-sS", "-L", "--max-time", "25", url], capture_output=True, text=True, check=False)
            if res.returncode == 0 and "<body" in res.stdout and "does not allow downloading of the full text" not in res.stdout:
                xml_dir.mkdir(parents=True, exist_ok=True)
                xml_dest.write_text(res.stdout, encoding="utf-8")
                s3_xml_path = str(xml_dest)
        else:
            s3_xml_path = str(xml_dest)

    # Determine access status
    if downloaded_xlsx:
        access_status = "OPEN_EXCEL_HARVESTED"
    elif s3_xml_path:
        access_status = "OA_FULLTEXT_NO_EXCEL"
    elif pmcid:
        access_status = "PMCID_NO_OA_FULLTEXT_OR_EXCEL"
    else:
        access_status = "PAYWALLED_NO_PMCID_NO_OPEN_ESM"

    return {
        "lab_id": lab_id,
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "journal": rec["medline_ta"],
        "year": rec["year"],
        "title": rec["title"],
        "is_senior_pos": rec["pi_match"]["is_senior_pos"],
        "matched_by": rec["pi_match"]["matched_by"],
        "s3_has_any": s3_has_any,
        "xml_path": s3_xml_path,
        "nature_esm_urls_count": len(nature_esm_found),
        "xlsx_files": downloaded_xlsx,
        "skipped_large": skipped_large,
        "access_status": access_status,
        "has_errata": bool(rec.get("comments_corrections")),
    }

def probe_s3_part2(rec: dict) -> dict:
    pmcid = rec["pmcid"]
    objs = s3_list_pmcid(pmcid)
    xlsx_objs = [
        o for o in objs
        if (o["key"].lower().endswith(".xlsx") or o["key"].lower().endswith(".xls"))
        and o["size"] <= MAX_FILE_BYTES
    ]
    # Also avoid downloading pure huge gene-list-only if possible? No, keep ALL <=45MB Excel files honestly!
    return {"rec": rec, "xlsx_objs": xlsx_objs, "s3_total_objs": len(objs)}

def download_part2_paper(jkey: str, item: dict) -> dict:
    rec = item["rec"]
    pmcid = rec["pmcid"]
    out_dir = BASE / "xlsx_part2" / jkey / pmcid
    downloaded = []
    for o in item["xlsx_objs"]:
        fname = Path(o["key"]).name
        dest = out_dir / fname
        if curl_download(f"{S3_BUCKET}/{o['key']}", dest, timeout=50):
            downloaded.append({
                "file": fname, "path": str(dest),
                "size": dest.stat().st_size, "source": "s3"
            })
    return {
        "journal_bucket": jkey,
        "pmid": rec["pmid"],
        "pmcid": pmcid,
        "doi": rec["doi"],
        "journal": rec["medline_ta"],
        "year": rec["year"],
        "title": rec["title"],
        "last_authors": rec["last_authors"],
        "last_aff": rec["last_aff"],
        "china_last": rec["china_last"],
        "jieqing_grants": rec["jieqing_grants"],
        "grants": rec["grants"],
        "xlsx_files": downloaded,
    }

def main():
    p1_data = json.loads((BASE / "metadata/part1_c41_papers.json").read_text(encoding="utf-8"))
    p2_data = json.loads((BASE / "metadata/part2_jci_plosb_candidates.json").read_text(encoding="utf-8"))

    print("=== HARVESTING PART 1: CLUSTER C41 (ALL 4 LABS) ===")
    p1_tasks = []
    for lid, d in p1_data.items():
        for rec in d["papers"]:
            p1_tasks.append((lid, rec))

    p1_results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(harvest_part1_paper, p1_tasks):
            p1_results.append(res)

    by_lab = {}
    need_inst = []
    for r in p1_results:
        by_lab.setdefault(r["lab_id"], []).append(r)
        if r["access_status"] in {"PAYWALLED_NO_PMCID_NO_OPEN_ESM", "PMCID_NO_OA_FULLTEXT_OR_EXCEL"}:
            need_inst.append(r)

    for lid, rows in sorted(by_lab.items()):
        n_xlsx_papers = sum(1 for x in rows if x["xlsx_files"])
        n_xlsx_files = sum(len(x["xlsx_files"]) for x in rows)
        n_xml = sum(1 for x in rows if x["xml_path"])
        st_cnt = Counter(x["access_status"] for x in rows)
        print(f"  [{lid}] papers={len(rows)} | open_excel_papers={n_xlsx_papers} ({n_xlsx_files} workbooks) | oa_xml={n_xml} | statuses={dict(st_cnt)}")

    (BASE / "metadata/part1_harvest_manifest.json").write_text(
        json.dumps(p1_results, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Write need_institutional_pdf.csv
    need_csv = BASE / "results/need_institutional_pdf.csv"
    with need_csv.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["lab_id", "pmid", "pmcid", "doi", "year", "journal", "is_senior_pos", "access_status", "has_errata", "title"])
        for x in sorted(need_inst, key=lambda z: (z["lab_id"], -int(z["year"] or 0), z["pmid"])):
            w.writerow([
                x["lab_id"], x["pmid"], x["pmcid"], x["doi"], x["year"], x["journal"],
                x["is_senior_pos"], x["access_status"], x["has_errata"], x["title"]
            ])
    print(f"  Wrote {len(need_inst)} paywalled/non-OA Part-1 papers to {need_csv}")

    print("\n=== HARVESTING PART 2: JCI & PLOS BIOLOGY WAVE-3 (TARGET 60 EACH = 120 TOTAL) ===")
    TARGETS = {"JCI": 60, "PLOS_Biology": 60}
    p2_harvested = {}

    for jkey, target_n in TARGETS.items():
        cands = p2_data[jkey]["papers"]
        # Probe in batches of 40 until we hit target_n papers with .xlsx/.xls on S3
        selected = []
        probed_count = 0
        s3_no_xlsx = 0
        batch_sz = 40
        for start in range(0, len(cands), batch_sz):
            if len(selected) >= target_n:
                break
            batch = cands[start:start + batch_sz]
            with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
                probe_res = list(ex.map(probe_s3_part2, batch))
            for pr in probe_res:
                probed_count += 1
                if pr["xlsx_objs"]:
                    selected.append(pr)
                    if len(selected) >= target_n:
                        break
                else:
                    s3_no_xlsx += 1
            print(f"  [{jkey}] probed={probed_count}/{len(cands)} -> found_with_xlsx={len(selected)} (target={target_n})")

        # Download selected workbooks concurrently
        dl_rows = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
            futs = [ex.submit(download_part2_paper, jkey, it) for it in selected]
            for fut in concurrent.futures.as_completed(futs):
                row = fut.result()
                if row["xlsx_files"]:
                    dl_rows.append(row)
        dl_rows.sort(key=lambda x: (x["year"], x["pmcid"]), reverse=True)
        n_wb = sum(len(x["xlsx_files"]) for x in dl_rows)
        print(f"  => [{jkey}] HARVESTED {len(dl_rows)} papers, {n_wb} Excel workbooks (probed {probed_count}, no_xlsx {s3_no_xlsx})")
        p2_harvested[jkey] = {
            "probed_count": probed_count,
            "s3_no_xlsx": s3_no_xlsx,
            "harvested_papers": len(dl_rows),
            "harvested_workbooks": n_wb,
            "papers": dl_rows,
        }

    (BASE / "metadata/part2_harvest_manifest.json").write_text(
        json.dumps(p2_harvested, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\nDONE Step 2!")

if __name__ == "__main__":
    main()
