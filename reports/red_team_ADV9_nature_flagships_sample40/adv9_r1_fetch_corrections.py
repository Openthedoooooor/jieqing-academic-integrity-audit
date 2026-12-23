#!/usr/bin/env python3
"""Fetch exact text of Correction/Erratum notices for the 8 papers flagged by Crossref/PubMed."""
import json, re, urllib.request, urllib.parse
from pathlib import Path

BASE = Path.home() / "adv9_nature_flagships"
fetch = json.loads((BASE / "work" / "adv9_fetch_results.json").read_text(encoding="utf-8"))
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"}

out = {}
for x in fetch:
    if x["cr_status"] == "CLEAN" and x["pm_status"] in ("CLEAN", "NO_PMID"):
        continue
    aid = x["adv9_id"]
    c_dois = [u.get("DOI") for u in x.get("cr_updates", []) if u.get("DOI")]
    c_texts = []
    for cd in c_dois:
        slug = cd.split("/", 1)[1]
        url = f"https://www.nature.com/articles/{slug}"
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as resp:
                html = resp.read().decode("utf-8", errors="replace")
            # strip tags inside article body
            m = re.search(r'<div[^>]*class="[^"]*c-article-body[^"]*"[^>]*>(.*?)</div>\s*</section>', html, re.S)
            if not m:
                m = re.search(r'<div[^>]*data-title="Correction"[^>]*>(.*?)</div>', html, re.S)
            if not m:
                m = re.search(r'<meta\s+name="dc\.description"\s+content="([^"]+)"', html, re.I)
            txt = m.group(1) if m else html[:1000]
            txt = re.sub(r"<[^>]+>", " ", txt)
            txt = re.sub(r"\s+", " ", txt).strip()
            c_texts.append({"corr_doi": cd, "url": url, "text": txt[:2000]})
        except Exception as e:
            c_texts.append({"corr_doi": cd, "url": url, "error": str(e)})
    out[aid] = {
        "paper_doi": x["doi"],
        "journal": x["ledger_journal"],
        "cr_status": x["cr_status"],
        "pm_status": x["pm_status"],
        "pm_errata": x["pm_errata"],
        "corrections": c_texts,
    }
    print(f"{aid} {x['doi']} -> {len(c_texts)} correction(s) fetched", flush=True)

(BASE / "work" / "adv9_corrections_text.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("Saved adv9_corrections_text.json")
