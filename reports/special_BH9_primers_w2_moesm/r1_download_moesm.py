import os, re, json, urllib.request

WORKDIR = os.path.expanduser("~/audit_BH9_primers_w2_moesm/moesm")
os.makedirs(WORKDIR, exist_ok=True)

URLS = [
    ("41551_2020_583_MOESM1_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41551-020-0583-0/MediaObjects/41551_2020_583_MOESM1_ESM.pdf"),
    ("41551_2020_583_MOESM2_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41551-020-0583-0/MediaObjects/41551_2020_583_MOESM2_ESM.pdf"),
    ("41551_2020_583_MOESM3_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41551-020-0583-0/MediaObjects/41551_2020_583_MOESM3_ESM.pdf"),
    ("41551_2020_583_MOESM4_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41551-020-0583-0/MediaObjects/41551_2020_583_MOESM4_ESM.pdf"),
    ("41590_2019_542_MOESM1_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41590-019-0542-7/MediaObjects/41590_2019_542_MOESM1_ESM.pdf"),
    ("41590_2019_542_MOESM2_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41590-019-0542-7/MediaObjects/41590_2019_542_MOESM2_ESM.pdf"),
    ("41590_2019_542_MOESM3_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41590-019-0542-7/MediaObjects/41590_2019_542_MOESM3_ESM.pdf"),
    ("41590_2019_542_MOESM4_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41590-019-0542-7/MediaObjects/41590_2019_542_MOESM4_ESM.pdf"),
    ("41563_2012_BFnmat3361_MOESM13_ESM.pdf", "https://static-content.springer.com/esm/art%3A10.1038%2Fnmat3361/MediaObjects/41563_2012_BFnmat3361_MOESM13_ESM.pdf"),
]

HDRS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}

dl_status = []
for fn, url in URLS:
    dest = os.path.join(WORKDIR, fn)
    try:
        req = urllib.request.Request(url, headers=HDRS)
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
        is_pdf = data[:5] == b"%PDF-"
        with open(dest, "wb") as f:
            f.write(data)
        dl_status.append({"file": fn, "url": url, "size": len(data), "is_pdf": is_pdf, "status": "OK" if is_pdf else "NOT_PDF"})
        print(f"DL {fn}: {len(data)} bytes, is_pdf={is_pdf}")
    except Exception as e:
        dl_status.append({"file": fn, "url": url, "size": 0, "is_pdf": False, "status": f"ERR: {e}"})
        print(f"DL {fn}: ERR {e}")

# Scrape nature.com for any extra MOESM/xlsx links
extra_links = {}
for slug in ["s41551-020-0583-0", "s41590-019-0542-7", "nmat3361", "s41563-021-01032-0"]:
    try:
        req = urllib.request.Request(f"https://www.nature.com/articles/{slug}", headers=HDRS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            html = resp.read().decode("utf-8", errors="replace")
        links = sorted(set(re.findall(r"https?://static-content\.springer\.com/esm/[^\"'<> ]+", html)))
        extra_links[slug] = links
        print(f"PAGE {slug}: {len(links)} ESM links")
        for lk in links:
            print(f"   {lk}")
    except Exception as e:
        extra_links[slug] = [f"ERR: {e}"]
        print(f"PAGE {slug}: ERR {e}")

with open(os.path.join(WORKDIR, "download_manifest.json"), "w") as f:
    json.dump({"downloads": dl_status, "nature_esm_links": extra_links}, f, indent=2)
