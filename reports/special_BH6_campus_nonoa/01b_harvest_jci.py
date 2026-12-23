#!/usr/bin/env python3
"""Download JCI articles (HTTP 200, non-CAPTCHA) PDFs + Supporting Data Values .xlsx files."""
import json, os, re, time
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup

OUT_ROOT = r"d:\coding\论文审查\data\bohuang_campus_downloads"
REPORT_DIR = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa"
SLEEP_SEC = 0.9

JCI_PAPERS = [
    {"pmid": "38099490", "doi": "10.1172/jci170753", "year": "2023", "art_id": "170753",
     "journal": "The Journal of clinical investigation", "bh_role": "last"},
    {"pmid": "29431732", "doi": "10.1172/jci96329", "year": "2018", "art_id": "96329",
     "journal": "The Journal of clinical investigation", "bh_role": "last"},
]

s = requests.Session()
s.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
})

jci_results = []
for p in JCI_PAPERS:
    art_url = f"https://www.jci.org/articles/view/{p['art_id']}"
    pdir = os.path.join(OUT_ROOT, f"{p['pmid']}_10.1172_jci{p['art_id']}")
    os.makedirs(pdir, exist_ok=True)
    print(f"=== JCI PMID={p['pmid']} ({p['year']}) {art_url} ===", flush=True)
    time.sleep(SLEEP_SEC)
    r = s.get(art_url, timeout=25)
    print(f"  HTML status={r.status_code}, len={len(r.text)}", flush=True)
    soup = BeautifulSoup(r.text, "html.parser")

    rec = {
        "pmid": p["pmid"], "doi": p["doi"], "year": p["year"],
        "journal": p["journal"], "bh_role": p["bh_role"], "group": "tier1_jci",
        "target_url": art_url, "http_status": r.status_code, "final_url": r.url,
        "access_status": "unlocked", "pdf_files": [], "data_files": [], "errors": []
    }

    # Find ALL links mentioning sd/ or xlsx/xls/zip/csv or pdf
    cand_data = []
    seen = set()
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        full = urljoin(r.url, href)
        txt = (a.get_text(" ", strip=True) or "").strip()
        low = full.lower()
        tlow = txt.lower()
        if any(k in low for k in (".xlsx", ".xls", ".zip", ".csv", "/files/sd", "/file/sd")) or "supporting data" in tlow or "sd_" in low:
            if full not in seen and "mailto:" not in low:
                seen.add(full)
                cand_data.append((full, txt[:80]))
    # Also regex search for /files/sd... or .xlsx
    for m in re.findall(r'["\']((?:https?://www\.jci\.org)?/articles/view/' + p["art_id"] + r'/files/[^\s"\'<>]+)["\']', r.text, re.I):
        full = urljoin(r.url, m)
        if full not in seen:
            seen.add(full)
            cand_data.append((full, "regex_jci_file"))
    for m in re.findall(r'https?://[^\s"\'<>]+\.(?:xlsx|xls|zip)', r.text, re.I):
        if m not in seen:
            seen.add(m)
            cand_data.append((m, "regex_ext"))

    print(f"  Found {len(cand_data)} candidate supplementary/data links", flush=True)
    for u, lbl in cand_data:
        print(f"    CAND: {u}  [{lbl}]", flush=True)

    # Download main PDF
    pdf_url = f"https://www.jci.org/articles/view/{p['art_id']}/pdf"
    time.sleep(SLEEP_SEC)
    rp = s.get(pdf_url, timeout=45, stream=True)
    if rp.status_code == 200:
        outp = os.path.join(pdir, f"{p['pmid']}_main.pdf")
        raw_head = b""
        total = 0
        with open(outp + ".part", "wb") as f:
            for ch in rp.iter_content(65536):
                if not raw_head:
                    raw_head = ch[:8]
                f.write(ch)
                total += len(ch)
        if raw_head.startswith(b"%PDF"):
            os.replace(outp + ".part", outp)
            rec["pdf_files"].append({"url": pdf_url, "path": outp, "bytes": total, "status": "downloaded"})
            print(f"  PDF OK: {total:,} bytes", flush=True)
        else:
            os.remove(outp + ".part")
            rec["errors"].append(f"pdf_not_pdf:{total}")
            print(f"  PDF NOT %PDF ({total} bytes)", flush=True)
    else:
        rec["errors"].append(f"pdf_http_{rp.status_code}")

    # Download each data file
    for i, (u, lbl) in enumerate(cand_data, 1):
        time.sleep(SLEEP_SEC)
        try:
            rd = s.get(u, timeout=45, stream=True)
        except Exception as e:
            rec["errors"].append(f"data_err:{u}:{e}")
            continue
        if rd.status_code != 200:
            print(f"    DATA HTTP {rd.status_code}: {u}", flush=True)
            continue
        cd = rd.headers.get("Content-Disposition", "")
        fname = ""
        m_cd = re.search(r'filename="?([^";]+)"?', cd)
        if m_cd:
            fname = m_cd.group(1)
        if not fname:
            fname = os.path.basename(urlparse(u).path) or f"file_{i}"
        ct = (rd.headers.get("Content-Type") or "").lower()
        if not os.path.splitext(fname)[1]:
            if "spreadsheet" in ct or "excel" in ct:
                fname += ".xlsx"
            elif "pdf" in ct:
                fname += ".pdf"
            elif "zip" in ct:
                fname += ".zip"
        fname = re.sub(r'[<>:"/\\|?*]', "_", fname)
        outp = os.path.join(pdir, fname)
        raw_head = b""
        total = 0
        with open(outp + ".part", "wb") as f:
            for ch in rd.iter_content(65536):
                if not raw_head:
                    raw_head = ch[:8]
                f.write(ch)
                total += len(ch)
                if total > 60 * 1024 * 1024:
                    break
        if total > 60 * 1024 * 1024:
            os.remove(outp + ".part")
            continue
        # Detect real extension from magic bytes
        if raw_head.startswith(b"PK") and not outp.lower().endswith((".xlsx", ".zip", ".docx")):
            outp = os.path.splitext(outp)[0] + ".xlsx"
        elif raw_head.startswith(b"%PDF") and not outp.lower().endswith(".pdf"):
            outp = os.path.splitext(outp)[0] + ".pdf"
        elif raw_head.startswith(b"\xd0\xcf\x11\xe0") and not outp.lower().endswith(".xls"):
            outp = os.path.splitext(outp)[0] + ".xls"
        elif b"<html" in raw_head.lower() or b"<!doc" in raw_head.lower():
            os.remove(outp + ".part")
            continue
        os.replace(outp + ".part", outp)
        print(f"    DATA OK: {os.path.basename(outp)} ({total:,} bytes, ct={ct[:35]})", flush=True)
        if outp.lower().endswith(".pdf") and "main" in os.path.basename(outp).lower():
            rec["pdf_files"].append({"url": u, "path": outp, "bytes": total, "status": "downloaded"})
        else:
            rec["data_files"].append({"url": u, "label": lbl, "path": outp, "bytes": total, "status": "downloaded"})
    jci_results.append(rec)

with open(os.path.join(REPORT_DIR, "jci_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(jci_results, f, indent=2, ensure_ascii=False)
print("\nJCI harvest saved to jci_manifest.json", flush=True)
