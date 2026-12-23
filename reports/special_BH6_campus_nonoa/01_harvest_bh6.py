#!/usr/bin/env python3
"""BH-6 Polite Campus-IP Harvester (strictly respects 403/Cloudflare/CAPTCHA).

Downloads sanctioned non-CAPTCHA publisher PDFs and Source Data (.xlsx/.xls/.zip/.csv)
for the 121 disambiguated true-Immunologist Bo Huang papers.
"""
import csv
import json
import os
import re
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

MANIFEST_CSV = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa\true_bohuang_non_oa_manifest.csv"
OUT_ROOT = r"d:\coding\论文审查\data\bohuang_campus_downloads"
REPORT_DIR = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa"
SLEEP_SEC = 0.85

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

os.makedirs(OUT_ROOT, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

session = requests.Session()
session.headers.update(HEADERS)

BLOCKED_HOSTS = set()
HOST_BLOCK_REASON = {}

def is_cloudflare_or_captcha(resp):
    if resp.status_code in (403, 429, 503):
        txt = (resp.text or "")[:4000].lower()
        if any(k in txt for k in ("cloudflare", "cf-turnstile", "turnstile", "captcha", "just a moment", "attention required", "challenge-platform")):
            return f"HTTP_{resp.status_code}_CLOUDFLARE_OR_CAPTCHA"
        return f"HTTP_{resp.status_code}"
    if "text/html" in (resp.headers.get("Content-Type") or "").lower():
        txt = (resp.text or "")[:6000].lower()
        if any(k in txt for k in ("just a moment...", "cf-turnstile", "verify you are human", "challenge-platform", "recaptcha")):
            return f"HTTP_{resp.status_code}_CAPTCHA_GATE"
    return None

def polite_get(url, stream=False, timeout=25, allow_redirects=True):
    host = urlparse(url).netloc.lower()
    if host in BLOCKED_HOSTS:
        return None, HOST_BLOCK_REASON.get(host, "HOST_BLOCKED")
    time.sleep(SLEEP_SEC)
    try:
        r = session.get(url, stream=stream, timeout=timeout, allow_redirects=allow_redirects)
    except Exception as e:
        return None, f"CONN_ERR:{type(e).__name__}"
    final_host = urlparse(r.url).netloc.lower()
    if final_host in BLOCKED_HOSTS:
        return None, HOST_BLOCK_REASON.get(final_host, "HOST_BLOCKED")
    reason = is_cloudflare_or_captcha(r)
    if reason:
        # Block host immediately so we never hammer or bypass
        if "403" in reason or "CAPTCHA" in reason or "CLOUDFLARE" in reason:
            BLOCKED_HOSTS.add(final_host)
            HOST_BLOCK_REASON[final_host] = reason
            if host != final_host and ("403" in reason or "CAPTCHA" in reason):
                BLOCKED_HOSTS.add(host)
                HOST_BLOCK_REASON[host] = reason
        return r, reason
    return r, None

def safe_fname(name, max_len=120):
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", name)
    name = re.sub(r"_+", "_", name).strip(" ._")
    if len(name) > max_len:
        base, ext = os.path.splitext(name)
        name = base[: max_len - len(ext)] + ext
    return name or "file.bin"

def download_file(url, dest_path, expect_pdf=False):
    if os.path.exists(dest_path) and os.path.getsize(dest_path) > 1000:
        with open(dest_path, "rb") as f:
            head = f.read(8)
        if expect_pdf and not head.startswith(b"%PDF"):
            os.remove(dest_path)
        else:
            return {"status": "cached", "bytes": os.path.getsize(dest_path), "path": dest_path}
    r, err = polite_get(url, stream=True, timeout=40)
    if r is None:
        return {"status": "blocked_or_err", "error": err}
    if err:
        return {"status": "blocked", "error": err, "http": r.status_code}
    if r.status_code != 200:
        return {"status": "http_err", "http": r.status_code}
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    tmp = dest_path + ".part"
    total = 0
    first_chunk = b""
    try:
        with open(tmp, "wb") as f:
            for chunk in r.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                if not first_chunk:
                    first_chunk = chunk[:16]
                total += len(chunk)
                if total > 60 * 1024 * 1024:  # 60 MB safety cap
                    f.close()
                    os.remove(tmp)
                    return {"status": "too_large", "bytes": total}
                f.write(chunk)
    except Exception as e:
        if os.path.exists(tmp):
            os.remove(tmp)
        return {"status": "dl_err", "error": str(e)}
    if expect_pdf and not first_chunk.startswith(b"%PDF"):
        os.remove(tmp)
        return {"status": "not_pdf_paywall", "http": r.status_code, "bytes": total}
    if dest_path.lower().endswith((".xlsx", ".zip", ".docx")):
        if not first_chunk.startswith(b"PK"):
            os.remove(tmp)
            return {"status": "not_ooxml_zip", "http": r.status_code, "bytes": total}
    if dest_path.lower().endswith(".xls"):
        if not first_chunk.startswith(b"\xd0\xcf\x11\xe0"):
            os.remove(tmp)
            return {"status": "not_ole_xls", "http": r.status_code, "bytes": total}
    if os.path.exists(dest_path):
        os.remove(dest_path)
    os.rename(tmp, dest_path)
    return {"status": "downloaded", "bytes": total, "path": dest_path}

def extract_jci_links(pmid, doi, html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    data_links = []
    pdf_links = []
    seen = set()
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        full = urljoin(base_url, href)
        txt = (a.get_text(" ", strip=True) or "").lower()
        low = full.lower()
        if full in seen:
            continue
        if any(ext in low for ext in (".xlsx", ".xls", ".zip", ".csv")) or "sd/" in low or "sd_file" in low or "supporting data" in txt:
            if any(k in low for k in (".xlsx", ".xls", ".zip", ".csv", "file/sd", "supplemental", "sd_")):
                seen.add(full)
                data_links.append((full, txt[:80]))
        elif low.endswith(".pdf") or "/pdf" in low:
            if "jci.org" in low and ("articles/view" in low or "content/pdf" in low or "/pdf/" in low):
                seen.add(full)
                pdf_links.append((full, txt[:80]))
    # Canonical JCI PDF pattern
    m = re.search(r"jci(\d+)", doi, re.I)
    if m:
        art_id = m.group(1)
        canon_pdf = f"https://www.jci.org/articles/view/{art_id}/pdf"
        if canon_pdf not in seen:
            pdf_links.insert(0, (canon_pdf, "canonical_jci_pdf"))
    return pdf_links, data_links

def extract_springer_nature_links(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    data_links = []
    pdf_links = []
    seen = set()
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        full = urljoin(base_url, href)
        low = full.lower().split("?")[0]
        txt = (a.get_text(" ", strip=True) or "").lower()
        if full in seen:
            continue
        if ("moesm" in low or "esm" in low or "source_data" in low or "sourcedata" in low or "static-content.springer.com" in low or "media.springernature.com" in low) and any(
            low.endswith(ext) for ext in (".xlsx", ".xls", ".zip", ".csv")
        ):
            seen.add(full)
            data_links.append((full, txt[:80]))
        elif any(low.endswith(ext) for ext in (".xlsx", ".xls", ".csv")):
            seen.add(full)
            data_links.append((full, txt[:80]))
        elif low.endswith(".pdf") and ("article" in low or "content/pdf" in low or "articles/" in low):
            if "moesm" not in low and "esm" not in low:
                seen.add(full)
                pdf_links.append((full, txt[:80]))
    # Also scan meta citation_pdf_url
    for meta in soup.find_all("meta", attrs={"name": "citation_pdf_url"}):
        u = meta.get("content", "").strip()
        if u and u not in seen:
            seen.add(u)
            pdf_links.insert(0, (u, "meta_citation_pdf_url"))
    # Regex fallback for static-content.springer.com MOESM xlsx/xls/zip
    for m in re.findall(r'https?://(?:static-content\.springer\.com|media\.springernature\.com)/esm/[^\s"\'<>]+\.(?:xlsx|xls|zip|csv)', html, re.I):
        if m not in seen:
            seen.add(m)
            data_links.append((m, "regex_esm"))
    return pdf_links, data_links

def extract_generic_links(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    data_links = []
    pdf_links = []
    seen = set()
    for meta in soup.find_all("meta", attrs={"name": "citation_pdf_url"}):
        u = meta.get("content", "").strip()
        if u and u not in seen:
            seen.add(u)
            pdf_links.append((u, "meta_citation_pdf_url"))
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        full = urljoin(base_url, href)
        low = full.lower().split("?")[0]
        if full in seen:
            continue
        if any(low.endswith(ext) for ext in (".xlsx", ".xls", ".zip", ".csv")):
            seen.add(full)
            data_links.append((full, (a.get_text(" ", strip=True) or "")[:80]))
        elif low.endswith(".pdf") and any(k in low for k in ("pdf", "article", "content", "download")):
            seen.add(full)
            pdf_links.append((full, (a.get_text(" ", strip=True) or "")[:80]))
    return pdf_links, data_links

def doi_to_direct_url(doi):
    d = doi.strip()
    dl = d.lower()
    if dl.startswith("10.1172/jci"):
        art_id = re.sub(r"[^0-9]", "", dl.split("jci", 1)[1])
        return f"https://www.jci.org/articles/view/{art_id}"
    if dl.startswith("10.1038/"):
        slug = d.split("/", 1)[1]
        return f"https://www.nature.com/articles/{slug}"
    if dl.startswith("10.1007/"):
        return f"https://link.springer.com/article/{d}"
    if dl.startswith("10.1186/"):
        return f"https://link.springer.com/article/{d}"
    return f"https://doi.org/{d}"

def classify_group(doi):
    dl = doi.lower()
    if dl.startswith("10.1172/"):
        return "tier1_jci"
    if dl.startswith("10.1038/"):
        return "tier1_nature"
    if dl.startswith("10.1007/") or dl.startswith("10.1186/"):
        return "tier1_springer_bmc"
    if dl.startswith("10.34133/"):
        return "tier2_research"
    if dl.startswith("10.3389/"):
        return "tier2_frontiers"
    if dl.startswith("10.3390/"):
        return "tier2_mdpi"
    if dl.startswith("10.1097/"):
        return "tier2_cmj_lww"
    if dl.startswith("10.1002/") or dl.startswith("10.1111/"):
        return "tier3_wiley"
    if dl.startswith("10.1080/"):
        return "tier3_tandf"
    if dl.startswith("10.15252/"):
        return "tier3_embo"
    if dl.startswith("10.1016/") or dl.startswith("10.1053/"):
        return "tier4_elsevier"
    if dl.startswith("10.1158/"):
        return "tier4_aacr"
    if dl.startswith("10.1126/"):
        return "tier4_science"
    if dl.startswith("10.1073/"):
        return "tier4_pnas"
    if dl.startswith("10.1084/"):
        return "tier4_rup"
    if dl.startswith("10.1093/"):
        return "tier4_oup"
    if dl.startswith("10.4049/"):
        return "tier4_jimmunol"
    if dl.startswith("10.1182/"):
        return "tier4_ash"
    if dl.startswith("10.1021/"):
        return "tier4_acs"
    if dl.startswith("10.1177/"):
        return "tier4_sage"
    return "tier4_other"

def main():
    rows = list(csv.DictReader(open(MANIFEST_CSV, encoding="utf-8-sig")))
    # Prioritize Tier 1 -> Tier 2 -> Tier 3 -> Tier 4
    order = {"tier1_jci": 0, "tier1_nature": 1, "tier1_springer_bmc": 2,
             "tier2_research": 3, "tier2_frontiers": 4, "tier2_mdpi": 5, "tier2_cmj_lww": 6,
             "tier3_embo": 7, "tier3_wiley": 8, "tier3_tandf": 9}
    rows.sort(key=lambda r: (order.get(classify_group(r["doi"]), 20), -int(r["year"] or 0)))

    results = []
    blocked_rows = []
    # For Tier 3/4 hosts we only probe carefully; if host blocks once, rest are logged immediately
    for idx, row in enumerate(rows, 1):
        pmid = row["pmid"].strip()
        doi = row["doi"].strip()
        year = row["year"].strip()
        journal = row["journal"].strip()
        grp = classify_group(doi)
        target_url = doi_to_direct_url(doi)
        paper_dir = os.path.join(OUT_ROOT, f"{pmid}_{safe_fname(doi.replace('/', '_'), 50)}")

        rec = {
            "pmid": pmid, "pmcid": row.get("pmcid", ""), "doi": doi, "year": year,
            "journal": journal, "bh_role": row.get("bh_role", ""), "group": grp,
            "title": row.get("title", ""), "target_url": target_url,
            "http_status": None, "final_url": "", "access_status": "",
            "pdf_files": [], "data_files": [], "errors": []
        }

        print(f"[{idx}/{len(rows)}] {grp:20s} PMID={pmid} ({year}) {doi}", flush=True)

        # Resolve article HTML
        r, err = polite_get(target_url, timeout=25)
        if r is None:
            rec["access_status"] = "blocked"
            rec["errors"].append(err)
            blocked_rows.append({
                "pmid": pmid, "pmcid": row.get("pmcid", ""), "doi": doi, "year": year,
                "journal": journal, "bh_role": row.get("bh_role", ""), "group": grp,
                "host": urlparse(target_url).netloc, "reason": err, "title": row.get("title", "")
            })
            print(f"    -> BLOCKED/SKIP: {err}", flush=True)
            results.append(rec)
            continue

        rec["http_status"] = r.status_code
        rec["final_url"] = r.url
        if err:
            rec["access_status"] = "blocked"
            rec["errors"].append(err)
            blocked_rows.append({
                "pmid": pmid, "pmcid": row.get("pmcid", ""), "doi": doi, "year": year,
                "journal": journal, "bh_role": row.get("bh_role", ""), "group": grp,
                "host": urlparse(r.url).netloc, "reason": err, "title": row.get("title", "")
            })
            print(f"    -> BLOCKED ({r.status_code}): {err} @ {urlparse(r.url).netloc}", flush=True)
            results.append(rec)
            continue

        if r.status_code != 200:
            rec["access_status"] = f"http_{r.status_code}"
            print(f"    -> HTTP {r.status_code}", flush=True)
            results.append(rec)
            continue

        html = r.text
        if grp == "tier1_jci":
            pdf_links, data_links = extract_jci_links(pmid, doi, html, r.url)
        elif grp in ("tier1_nature", "tier1_springer_bmc"):
            pdf_links, data_links = extract_springer_nature_links(html, r.url)
        else:
            pdf_links, data_links = extract_generic_links(html, r.url)

        # Download main PDF (first 1 that succeeds)
        os.makedirs(paper_dir, exist_ok=True)
        for purl, label in pdf_links[:3]:
            fname = safe_fname(f"{pmid}_main.pdf")
            outp = os.path.join(paper_dir, fname)
            dl = download_file(purl, outp, expect_pdf=True)
            if dl["status"] in ("downloaded", "cached"):
                rec["pdf_files"].append({"url": purl, "path": outp, "bytes": dl["bytes"], "status": dl["status"]})
                print(f"    PDF OK: {dl['bytes']:,} bytes ({dl['status']})", flush=True)
                break
            else:
                rec["errors"].append(f"pdf:{dl['status']}:{dl.get('error', dl.get('http',''))}")

        # Download ALL Source Data / Excel / ZIP files
        for d_i, (durl, label) in enumerate(data_links, 1):
            parsed_name = os.path.basename(urlparse(durl).path)
            if not any(parsed_name.lower().endswith(e) for e in (".xlsx", ".xls", ".zip", ".csv")):
                ext = ".xlsx" if "sd" in durl.lower() else ".bin"
                parsed_name = f"data_{d_i}{ext}"
            fname = safe_fname(parsed_name)
            outp = os.path.join(paper_dir, fname)
            dl = download_file(durl, outp, expect_pdf=False)
            if dl["status"] in ("downloaded", "cached"):
                rec["data_files"].append({"url": durl, "label": label, "path": outp, "bytes": dl["bytes"], "status": dl["status"]})
                print(f"    DATA OK: {fname} ({dl['bytes']:,} bytes)", flush=True)
            else:
                rec["errors"].append(f"data:{fname}:{dl['status']}:{dl.get('error', dl.get('http',''))}")

        # Fallback: direct Springer Nature PDF pattern if none found
        if not rec["pdf_files"] and grp == "tier1_nature":
            slug = doi.split("/", 1)[1]
            canon_pdf = f"https://www.nature.com/articles/{slug}.pdf"
            outp = os.path.join(paper_dir, f"{pmid}_main.pdf")
            dl = download_file(canon_pdf, outp, expect_pdf=True)
            if dl["status"] in ("downloaded", "cached"):
                rec["pdf_files"].append({"url": canon_pdf, "path": outp, "bytes": dl["bytes"], "status": dl["status"]})
                print(f"    PDF(canon) OK: {dl['bytes']:,} bytes", flush=True)

        if rec["pdf_files"] or rec["data_files"]:
            rec["access_status"] = "unlocked"
        else:
            rec["access_status"] = "html_200_no_files"
            print(f"    -> HTML 200 but 0 PDF/data downloaded (pdf_cand={len(pdf_links)}, data_cand={len(data_links)})", flush=True)

        # Save progress incrementally
        results.append(rec)
        if idx % 10 == 0:
            with open(os.path.join(REPORT_DIR, "download_manifest.json"), "w", encoding="utf-8") as f:
                json.dump(results, f, indent=2, ensure_ascii=False)

    # Final writes
    with open(os.path.join(REPORT_DIR, "download_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    with open(os.path.join(REPORT_DIR, "blocked_by_cloudflare_403.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["pmid", "pmcid", "doi", "year", "journal", "bh_role", "group", "host", "reason", "title"])
        w.writeheader()
        w.writerows(blocked_rows)

    # Per-hub stats
    hub_stats = {}
    for rec in results:
        g = rec["group"]
        s = hub_stats.setdefault(g, {"group": g, "total_papers": 0, "unlocked_papers": 0, "blocked_403": 0, "html_200_no_files": 0, "pdfs_downloaded": 0, "data_files_downloaded": 0})
        s["total_papers"] += 1
        if rec["access_status"] == "unlocked":
            s["unlocked_papers"] += 1
        elif rec["access_status"] == "blocked":
            s["blocked_403"] += 1
        elif rec["access_status"] == "html_200_no_files":
            s["html_200_no_files"] += 1
        s["pdfs_downloaded"] += len(rec["pdf_files"])
        s["data_files_downloaded"] += len(rec["data_files"])

    with open(os.path.join(REPORT_DIR, "per_hub_stats.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["group", "total_papers", "unlocked_papers", "blocked_403", "html_200_no_files", "pdfs_downloaded", "data_files_downloaded"])
        w.writeheader()
        for g in sorted(hub_stats):
            w.writerow(hub_stats[g])

    print("\n=== HARVEST COMPLETE ===", flush=True)
    for g in sorted(hub_stats):
        print(hub_stats[g], flush=True)
    print(f"Blocked hosts: {HOST_BLOCK_REASON}", flush=True)

if __name__ == "__main__":
    main()
