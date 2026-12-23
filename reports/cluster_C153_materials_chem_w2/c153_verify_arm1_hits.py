import json, re, urllib.request
from pathlib import Path
import numpy as np
import openpyxl
import requests
import fitz

BASE = Path.home() / "audit_C153_materials_chem_w2"
DATA = BASE / "data"
EV = BASE / "evidence"
EV.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0"}

def check_crossref(doi):
    url = f"https://api.crossref.org/works/{doi}"
    r = requests.get(url, headers=HEADERS, timeout=20)
    m = r.json()["message"]
    print(f"CROSSREF {doi}:")
    print("  title:", (m.get("title") or [""])[0])
    print("  published:", m.get("published-online", m.get("issued", {})))
    print("  updated-by:", m.get("updated-by"))
    auths = m.get("author", [])
    print(f"  n_authors={len(auths)}")
    print("  first 3:", [f"{a.get('given','')} {a.get('family','')}" for a in auths[:3]])
    print("  last 3:", [f"{a.get('given','')} {a.get('family','')}" for a in auths[-3:]])

# 1) Full stats on 10.1038/s41467-026-80194-4 Fig. 4j + check ALL sheets for ratio/offset/clone!
doi1 = "10.1038/s41467-026-80194-4"
check_crossref(doi1)
p1 = DATA / "10.1038_s41467-026-80194-4" / "41467_2026_80194_MOESM6_ESM.xlsx"
wb = openpyxl.load_workbook(p1, read_only=True, data_only=True)
ws = wb["Fig. 4j"]
rows = list(ws.iter_rows(values_only=True))
vals_1000, vals_2000, vals_3000, pots = [], [], [], []
for r in rows[2:]:
    if r[0] is not None and r[1] is not None and r[2] is not None:
        try:
            pots.append(float(r[0]))
            vals_1000.append(float(r[1]))
            vals_2000.append(float(r[2]))
            vals_3000.append(float(r[3]) if len(r) > 3 and r[3] is not None else np.nan)
        except Exception:
            pass
a = np.array(vals_1000)
b = np.array(vals_2000)
c = np.array(vals_3000)
ratio = a / b
ratio_inv = b / a
print(f"\nFig. 4j EXACT STATS (n={len(a)}, pot={pots[0]}..{pots[-1]} V):")
print(f"  1000Hz / 2000Hz: mean={ratio.mean():.10f}, std={ratio.std():.3e}, min={ratio.min():.10f}, max={ratio.max():.10f}, CV={ratio.std()/ratio.mean():.3e}")
print(f"  2000Hz / 1000Hz: mean={ratio_inv.mean():.10f}, std={ratio_inv.std():.3e}, CV={ratio_inv.std()/ratio_inv.mean():.3e}")
print(f"  1000Hz == round(0.88 * 2000Hz, -3): {np.sum(np.abs(a - np.round(0.88*b, -3)) < 1e-3)}/{len(a)} rows!")
print(f"  3000Hz / 2000Hz: mean={np.nanmean(c/b):.6f}, std={np.nanstd(c/b):.6f}, CV={np.nanstd(c/b)/np.nanmean(c/b):.4f}")
print(f"  Last 3 rows: pot={pots[-3:]} | 1k={a[-3:].tolist()} | 2k={b[-3:].tolist()} | 3k={c[-3:].tolist()}")
wb.close()

# Fetch PDF and locate Fig. 4j page
m1 = requests.get(f"https://www.nature.com/articles/{doi1.split('/')[1]}", headers=HEADERS, timeout=20).text
m_corr = re.findall(r'Correspondence to\s*(?:<[^>]+>)*([^<]+)', m1, re.I)
print("  corresp:", m_corr[:5])
m_aff = re.findall(r'<p class="c-article-author-affiliation__address">([^<]+)</p>', m1)
print("  affils:", m_aff[:6])
m_pdf = re.search(r'meta name="citation_pdf_url" content="([^"]+)"', m1)
if m_pdf:
    pdf_path = DATA / "10.1038_s41467-026-80194-4" / "article.pdf"
    if not pdf_path.exists():
        pr = requests.get(m_pdf.group(1), headers=HEADERS, timeout=45)
        pdf_path.write_bytes(pr.content)
    doc = fitz.open(str(pdf_path))
    for pi in range(len(doc)):
        txt = doc[pi].get_text()
        if "Fig. 4" in txt and ("Mott" in txt or "Co3O4" in txt or "1000 Hz" in txt or "2000 Hz" in txt):
            print(f"  Found Fig. 4 on PDF page {pi+1}")
            pix = doc[pi].get_pixmap(dpi=220)
            out_img = EV / f"evidence_80194_Fig4_p{pi+1}.jpg"
            pix.save(str(out_img), jpg_quality=88)
            print(f"  Saved {out_img} ({out_img.stat().st_size} bytes)")
            break
    doc.close()

# 2) Check 10.1038/s41467-025-64955-1 S22b!
doi2 = "10.1038/s41467-025-64955-1"
print("\n" + "="*60)
check_crossref(doi2)
p2 = list((DATA / "10.1038_s41467-025-64955-1").glob("*MOESM6*.xlsx"))[0]
wb2 = openpyxl.load_workbook(p2, read_only=True, data_only=True)
ws2 = wb2["S22"]
rows2 = list(ws2.iter_rows(values_only=True))
col11, col12, wl2 = [], [], []
for r in rows2[3:]:
    if len(r) >= 12 and r[10] is not None and r[11] is not None:
        try:
            wl2.append(float(r[7]))
            col11.append(float(r[10]))
            col12.append(float(r[11]))
        except Exception:
            pass
a2, b2 = np.array(col11), np.array(col12)
print(f"S22b After cycling Bleached vs Colored: n={len(a2)}, wl={wl2[0]}..{wl2[-1]} nm, exact_match={np.sum(a2==b2)}/{len(a2)}, max_abs_diff={np.max(np.abs(a2-b2))}")
print(f"  sample max={a2.max()}, min={a2.min()}, first5={a2[:5].tolist()}, mid5={a2[len(a2)//2:len(a2)//2+5].tolist()}")
wb2.close()

# Download SI PDF for 64955-1 and render S22 page
m2 = requests.get(f"https://www.nature.com/articles/{doi2.split('/')[1]}", headers=HEADERS, timeout=20).text
si_links = [lk.replace("&amp;", "&") for lk in re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+MOESM1_ESM\.pdf', m2)]
if si_links:
    si_path = DATA / "10.1038_s41467-025-64955-1" / "MOESM1_ESM.pdf"
    if not si_path.exists():
        pr = requests.get(si_links[0], headers=HEADERS, timeout=45)
        si_path.write_bytes(pr.content)
    doc = fitz.open(str(si_path))
    for pi in range(len(doc)):
        txt = doc[pi].get_text()
        if re.search(r"(Supplementary Fig(ure|\.)\s*22\b|Fig\.\s*S22\b)", txt, re.I):
            print(f"  Found Fig. S22 on SI PDF page {pi+1}")
            pix = doc[pi].get_pixmap(dpi=200)
            out_img = EV / f"evidence_64955_FigS22_p{pi+1}.jpg"
            pix.save(str(out_img), jpg_quality=85)
            print(f"  Saved {out_img} ({out_img.stat().st_size} bytes)")
            break
    doc.close()
