#!/usr/bin/env python3
"""Download ALL 8/8 JCI / JCI Insight raw Source Data workbooks straight from CloudFront."""
import json, os, re, urllib.request, zipfile

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"}

def try_dl(u, dest):
    try:
        req = urllib.request.Request(u, headers=H)
        with urllib.request.urlopen(req, timeout=35) as r:
            d = r.read()
            if len(d) > 2000 and (d[:4] == b"PK\x03\x04" or d[:4] == b"\xd0\xcf\x11\xe0"):
                open(dest, "wb").write(d)
                return len(d)
    except Exception:
        pass
    return 0

got = 0
for rec in BIB:
    doi = rec["doi"]
    if not doi.startswith("10.1172/"):
        continue
    idx = rec["idx"]
    m = re.search(r"(\d+)$", doi)
    aid = m.group(1)
    bucket = (int(aid) // 1000) * 1000
    is_ins = "insight" in doi
    pdir = os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    os.makedirs(pdir, exist_ok=True)
    cands = []
    if is_ins:
        cands += [
            f"https://dm5migu4zj3pb.cloudfront.net/manuscripts/{bucket}/{aid}/JCIINSIGHT{aid}.sdval.xlsx",
            f"https://dm5migu4zj3pb.cloudfront.net/manuscripts/{bucket}/{aid}/jciinsight-{aid}.sdval.xlsx",
            f"https://dm5migu4zj3pb.cloudfront.net/manuscripts/{bucket}/{aid}/JCI{aid}.sdval.xlsx",
        ]
    else:
        cands += [
            f"https://dm5migu4zj3pb.cloudfront.net/manuscripts/{bucket}/{aid}/JCI{aid}.sdval.xlsx",
            f"https://dm5migu4zj3pb.cloudfront.net/manuscripts/{bucket}/{aid}/JCI{aid}.sdval.xls",
        ]
    ok = False
    for u in cands:
        dest = os.path.join(pdir, os.path.basename(u))
        sz = try_dl(u, dest)
        if sz > 0:
            print(f"[{idx:2d}] {doi:28s} | OK {os.path.basename(u)} ({sz:,} B)", flush=True)
            ok = True
            got += 1
            break
    if not ok:
        # fallback: /sd/2 HTML
        base_j = "https://insight.jci.org" if is_ins else "https://www.jci.org"
        for sdn in (1, 2, 3):
            try:
                html = urllib.request.urlopen(urllib.request.Request(f"{base_j}/articles/view/{aid}/sd/{sdn}", headers=H), timeout=20).read().decode("utf-8", errors="ignore")
                found = re.findall(r"(?:https?:)?//dm5migu4zj3pb\.cloudfront\.net/[^\s\"'<>]+\.(?:xlsx|xls|zip)", html, re.I)
                for fu in dict.fromkeys(found):
                    if fu.startswith("//"):
                        fu = "https:" + fu
                    dest = os.path.join(pdir, os.path.basename(fu))
                    sz = try_dl(fu, dest)
                    if sz > 0:
                        print(f"[{idx:2d}] {doi:28s} | OK(sd/{sdn}) {os.path.basename(fu)} ({sz:,} B)", flush=True)
                        ok = True
                        got += 1
                        break
                if ok:
                    break
            except Exception:
                pass
    if not ok:
        print(f"[{idx:2d}] {doi:28s} | STILL_MISSING", flush=True)

print(f"\nJCI downloaded: {got}/8")

# Also unpack any zips in raw/26_* (EMMM202317601)
for root_d in os.listdir(RAW):
    if root_d.startswith(("26_", "27_", "30_")):
        pdir = os.path.join(RAW, root_d)
        for fn in list(os.listdir(pdir)):
            if fn.lower().endswith(".zip"):
                sub = os.path.join(pdir, "unpacked_" + fn[:-4])
                if not os.path.exists(sub):
                    try:
                        with zipfile.ZipFile(os.path.join(pdir, fn), "r") as z:
                            z.extractall(sub)
                    except Exception:
                        pass
# Remove the 1817-byte HTML stubs from 37/38/40
for idx_s in ("37_", "38_", "40_"):
    for d in os.listdir(RAW):
        if d.startswith(idx_s):
            fp = os.path.join(RAW, d, "mmc2.xlsx")
            if os.path.exists(fp) and os.path.getsize(fp) < 5000:
                os.remove(fp)
                print(f"Removed 1817B HTML stub: {fp}")

# Retry [11] PLOS Biology 3002961 s010
p11 = os.path.join(RAW, "11_10.1371_journal.pbio.3002961", "pbio.3002961.s010.xlsx")
if not os.path.exists(p11):
    os.makedirs(os.path.dirname(p11), exist_ok=True)
    sz = try_dl("https://journals.plos.org/plosbiology/article/file?type=supplementary&id=info:doi/10.1371/journal.pbio.3002961.s010", p11)
    print(f"[11] pbio.3002961.s010.xlsx retry -> {sz:,} B", flush=True)
