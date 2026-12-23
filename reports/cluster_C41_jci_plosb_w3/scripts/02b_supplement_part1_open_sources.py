#!/usr/bin/env python3
"""Step 2b: Check Part-1 papers from open-Source-Data publishers (Nature 10.1038/*, JCI 10.1172/JCI*,
PLOS 10.1371/*, eLife 10.7554/*) that had 0 Excel files in Step 2, and legally harvest any
additional open Source Data .xlsx/.xls (e.g. JCI OA supporting data on cloudfront, Nature ESM
on static-content.springer.com or media.springernature.com, or PLOS figshare/pone/pbio)."""

import csv
import json
import re
import subprocess
import time
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
MAX_FILE_BYTES = 45 * 1024 * 1024

def curl_text(url: str, timeout: int = 20) -> str:
    res = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(timeout),
         "-A", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0", url],
        capture_output=True, text=True, check=False
    )
    return res.stdout if res.returncode == 0 else ""

def curl_download(url: str, dest: Path, timeout: int = 45) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 100:
        return True
    tmp = dest.with_suffix(dest.suffix + ".part")
    res = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", str(timeout),
         "-A", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0",
         "-o", str(tmp), "-w", "%{http_code}", url],
        capture_output=True, text=True, check=False
    )
    if res.returncode == 0 and res.stdout.strip() == "200" and tmp.exists() and tmp.stat().st_size > 100:
        # Check it's not an HTML error page
        head = tmp.read_bytes()[:64]
        if head.startswith(b"PK") or head.startswith(b"\xd0\xcf\x11\xe0"):
            tmp.rename(dest)
            return True
    if tmp.exists():
        tmp.unlink()
    return False

def find_open_excel_links(rec: dict) -> list[tuple[str, str]]:
    doi = (rec.get("doi") or "").strip()
    journal = rec.get("journal", "")
    links = []

    if doi.lower().startswith("10.1038/"):
        slug = doi.split("/", 1)[1]
        html = curl_text(f"https://www.nature.com/articles/{slug}")
        if html:
            for u in re.findall(r'https://(?:static-content\.springer\.com|media\.springernature\.com)/[^"\'\s<>]+\.(?:xlsx|xls)', html, re.I):
                links.append((u.replace("&amp;", "&"), "nature_esm_v2"))

    elif doi.lower().startswith("10.1172/jci"):
        m = re.search(r"jci(\d+)", doi, re.I)
        if m:
            jci_id = m.group(1)
            html = curl_text(f"https://www.jci.org/articles/view/{jci_id}")
            if html:
                # JCI supplementary/supporting data links: /articles/view/{id}/sd/{k} or cloudfront .xlsx
                for u in re.findall(r'https://[^"\'\s<>]+\.(?:xlsx|xls)', html, re.I):
                    links.append((u.replace("&amp;", "&"), "jci_open"))
                for rel in re.findall(r'/articles/view/\d+/sd/\d+', html):
                    links.append((f"https://www.jci.org{rel}", "jci_sd"))

    elif doi.lower().startswith("10.7554/elife."):
        m = re.search(r"elife\.(\d+)", doi, re.I)
        if m:
            eid = m.group(1)
            html = curl_text(f"https://elifesciences.org/articles/{eid}")
            if html:
                for u in re.findall(r'https://[^"\'\s<>]+\.(?:xlsx|xls)', html, re.I):
                    links.append((u.replace("&amp;", "&"), "elife_open"))

    # deduplicate
    seen, out = set(), []
    for u, src in links:
        if u not in seen:
            seen.add(u)
            out.append((u, src))
    return out

def main():
    mp = BASE / "metadata/part1_harvest_manifest.json"
    rows = json.loads(mp.read_text(encoding="utf-8"))
    checked = 0
    newly_added_papers = 0
    newly_added_files = 0

    print("=== CHECKING PART-1 NATURE / JCI / ELIFE PAPERS WITH 0 EXCEL IN STEP 2 ===")
    for x in rows:
        if x["xlsx_files"]:
            continue
        doi = (x.get("doi") or "").lower()
        if not (doi.startswith("10.1038/") or doi.startswith("10.1172/jci") or doi.startswith("10.7554/elife.")):
            continue
        checked += 1
        time.sleep(0.4)
        urls = find_open_excel_links(x)
        out_dir = BASE / "xlsx_part1" / x["lab_id"] / (x["pmcid"] if x["pmcid"] else f"PMID_{x['pmid']}")
        added = []
        for idx, (u, src) in enumerate(urls):
            raw_name = Path(u.split("?")[0]).name
            if not (raw_name.lower().endswith(".xlsx") or raw_name.lower().endswith(".xls")):
                raw_name = f"{src}_{idx+1}.xlsx"
            dest = out_dir / raw_name
            if curl_download(u, dest):
                sz = dest.stat().st_size
                if sz <= MAX_FILE_BYTES:
                    added.append({"file": raw_name, "path": str(dest), "size": sz, "source": src})
                else:
                    dest.unlink()
        if added:
            x["xlsx_files"].extend(added)
            x["access_status"] = "OPEN_EXCEL_HARVESTED"
            newly_added_papers += 1
            newly_added_files += len(added)
            print(f"  + [{x['lab_id']}] {x['year']} {x['journal']} PMID={x['pmid']} ({x['doi']}): +{len(added)} xlsx!")
        else:
            print(f"  - [{x['lab_id']}] {x['year']} {x['journal']} PMID={x['pmid']} ({x['doi']}): 0 open xlsx (urls_seen={len(urls)})")

    print(f"\nChecked {checked} papers -> newly recovered {newly_added_papers} papers / {newly_added_files} workbooks!")

    # Re-save manifest & need_institutional_pdf.csv
    mp.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    need_inst = [
        r for r in rows
        if r["access_status"] in {"PAYWALLED_NO_PMCID_NO_OPEN_ESM", "PMCID_NO_OA_FULLTEXT_OR_EXCEL"}
    ]
    need_csv = BASE / "results/need_institutional_pdf.csv"
    with need_csv.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["lab_id", "pmid", "pmcid", "doi", "year", "journal", "is_senior_pos", "access_status", "has_errata", "title"])
        for x in sorted(need_inst, key=lambda z: (z["lab_id"], -int(z["year"] or 0), z["pmid"])):
            w.writerow([
                x["lab_id"], x["pmid"], x["pmcid"], x["doi"], x["year"], x["journal"],
                x["is_senior_pos"], x["access_status"], x["has_errata"], x["title"]
            ])

    # Print updated per-lab totals
    print("\n=== UPDATED PART-1 HARVEST TOTALS ===")
    by_lab = {}
    for r in rows:
        by_lab.setdefault(r["lab_id"], []).append(r)
    for lid, grp in sorted(by_lab.items()):
        np_xl = sum(1 for r in grp if r["xlsx_files"])
        nf_xl = sum(len(r["xlsx_files"]) for r in grp)
        n_xml = sum(1 for r in grp if r["xml_path"])
        print(f"  {lid}: total={len(grp)} | open_excel_papers={np_xl} ({nf_xl} workbooks) | oa_xml={n_xml}")

if __name__ == "__main__":
    main()
