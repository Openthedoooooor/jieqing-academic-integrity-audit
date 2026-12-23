#!/usr/bin/env python3
"""
Downloads published main PDF / MOESM1_ESM.pdf for C177 top visual-check candidates
and renders crisp 200 DPI JPEG pages for visual 0% FP verification.
"""
import json, re, time
from pathlib import Path
import requests
import fitz  # PyMuPDF

BASE = Path.home() / "audit_C177_chem_wave2"
PDF_DIR = BASE / "pdfs"
EV_DIR = BASE / "evidence"
PDF_DIR.mkdir(exist_ok=True)
EV_DIR.mkdir(exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"}

TARGETS = [
    {"doi": "10.1038/s41467-026-72337-4", "tag": "72337_FigS11_S12", "pdf_kind": "esm", "search": ["Supplementary Fig. 11", "Supplementary Fig. 12", "Figure S11", "Figure S12", "PTeSiO-C8"]},
    {"doi": "10.1038/s41467-026-72337-4", "tag": "72337_FigS13_S14", "pdf_kind": "esm", "search": ["Supplementary Fig. 13", "Supplementary Fig. 14", "Figure S13", "Figure S14", "PTeSiO-C12"]},
    {"doi": "10.1038/s41467-026-72518-1", "tag": "72518_FigS4", "pdf_kind": "esm", "search": ["Supplementary Fig. 4", "Supplementary Figure 4", "Figure S4", "LiOH+CH3OH"]},
    {"doi": "10.1038/s41467-026-72518-1", "tag": "72518_FigS15", "pdf_kind": "esm", "search": ["Supplementary Fig. 15", "Supplementary Figure 15", "Figure S15", "LiOH"]},
    {"doi": "10.1038/s41467-025-59069-7", "tag": "59069_FigS35", "pdf_kind": "esm", "search": ["Supplementary Fig. 35", "Supplementary Fig.35", "Figure S35"]},
    {"doi": "10.1038/s41467-025-59069-7", "tag": "59069_FigS36", "pdf_kind": "esm", "search": ["Supplementary Fig. 36", "Supplementary Fig.36", "Figure S36"]},
    {"doi": "10.1038/s41467-026-75847-3", "tag": "75847_FigS9", "pdf_kind": "esm", "search": ["Supplementary Fig. 9", "Supplementary Fig.9", "Figure S9"]},
    {"doi": "10.1038/s41467-026-75847-3", "tag": "75847_FigS35", "pdf_kind": "esm", "search": ["Supplementary Fig. 35", "Supplementary Fig.35", "Figure S35"]},
    {"doi": "10.1038/s41467-026-72309-8", "tag": "72309_Fig4", "pdf_kind": "main", "search": ["Fig. 4", "Weight loss", "TGA"]},
    {"doi": "10.1038/s41467-026-79390-z", "tag": "79390_Fig2_Fig4", "pdf_kind": "main", "search": ["Fig. 2", "Fig. 4", "LiMn2O4"]},
]

def safe_slug(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def download_pdf(doi, kind):
    slug = safe_slug(doi)
    suffix = doi.split("/", 1)[-1]
    if kind == "main":
        dest = PDF_DIR / f"{slug}_main.pdf"
        if dest.exists() and dest.stat().st_size > 10000:
            return dest
        url = f"https://www.nature.com/articles/{suffix}.pdf"
        try:
            r = requests.get(url, headers=HEADERS, timeout=45)
            if r.status_code == 200 and r.content[:4] == b"%PDF":
                dest.write_bytes(r.content)
                return dest
        except Exception as e:
            print(f"  [ERR] main pdf {doi}: {e}")
        return None
    else:
        dest = PDF_DIR / f"{slug}_esm.pdf"
        if dest.exists() and dest.stat().st_size > 10000:
            return dest
        try:
            r = requests.get(f"https://www.nature.com/articles/{suffix}", headers=HEADERS, timeout=25)
            links = re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+_MOESM1_ESM\.pdf', r.text, re.I)
            if not links:
                links = re.findall(r'https?://static-content\.springer\.com/esm/[^"\'>\s]+_ESM\.pdf', r.text, re.I)
            for u in links[:2]:
                rr = requests.get(u, headers=HEADERS, timeout=60)
                if rr.status_code == 200 and rr.content[:4] == b"%PDF":
                    dest.write_bytes(rr.content)
                    return dest
        except Exception as e:
            print(f"  [ERR] esm pdf {doi}: {e}")
        return None

def render_matching_page(pdf_path, search_terms, out_jpg):
    doc = fitz.open(pdf_path)
    best_page = -1
    best_score = 0
    for i, page in enumerate(doc):
        txt = page.get_text("text")
        score = sum(1 for t in search_terms if t.lower() in txt.lower())
        if score > best_score:
            best_score = score
            best_page = i
    if best_page < 0:
        doc.close()
        return -1, 0, ""
    page = doc[best_page]
    mat = fitz.Matrix(2.0, 2.0)
    pix = page.get_pixmap(matrix=mat, alpha=False)
    pix.save(str(out_jpg), jpg_quality=75)
    snippet = page.get_text("text")[:400].replace("\n", " ")
    doc.close()
    return best_page + 1, out_jpg.stat().st_size, snippet

def main():
    meta_out = []
    for t in TARGETS:
        print(f"\n[TARGET] {t['tag']} | {t['doi']} ({t['pdf_kind']})", flush=True)
        pdf = download_pdf(t["doi"], t["pdf_kind"])
        if not pdf:
            print("  [MISS] PDF unavailable", flush=True)
            meta_out.append({**t, "status": "pdf_unavailable"})
            continue
        out_jpg = EV_DIR / f"ev_{t['tag']}.jpg"
        pg, sz, snip = render_matching_page(pdf, t["search"], out_jpg)
        if pg < 0:
            print(f"  [MISS] search terms not found in {pdf.name}", flush=True)
            meta_out.append({**t, "status": "term_not_found"})
            continue
        print(f"  Rendered p.{pg} -> {out_jpg.name} ({sz/1024:.1f} KB)", flush=True)
        meta_out.append({**t, "status": "rendered", "page": pg, "jpg": out_jpg.name, "bytes": sz, "snippet": snip[:250]})
    with open(BASE / "evidence_render_meta.json", "w", encoding="utf-8") as f:
        json.dump(meta_out, f, indent=2, ensure_ascii=False)
    print("\n[DONE] Rendered evidence pages.", flush=True)

if __name__ == "__main__":
    main()
