import os, re, json, csv, hashlib, collections
import fitz  # PyMuPDF
import numpy as np
from PIL import Image
import io

WORKDIR = os.path.expanduser("~/audit_BH9_primers_w2_moesm/moesm")
OUTDIR = os.path.expanduser("~/audit_BH9_primers_w2_moesm/out")
os.makedirs(OUTDIR, exist_ok=True)
os.makedirs(os.path.join(OUTDIR, "evidence"), exist_ok=True)

def dhash(pil_img, hash_size=8):
    g = pil_img.convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS)
    arr = np.asarray(g)
    diff = arr[:, 1:] > arr[:, :-1]
    return diff.flatten()

def hamming(h1, h2):
    return int(np.sum(h1 != h2))

def analyze_pdf(fn):
    path = os.path.join(WORKDIR, fn)
    if not os.path.exists(path) or os.path.getsize(path) < 1000:
        return {"file": fn, "status": "MISSING_OR_EMPTY"}
    doc = fitz.open(path)
    meta = doc.metadata or {}
    oligos = []
    img_records = []
    seen_xref = {}
    dup_xrefs = []
    exact_hash_dups = collections.defaultdict(list)
    near_dups = []
    n_vector_rects = 0

    for pno in range(len(doc)):
        pg = doc[pno]
        txt = pg.get_text("text")
        # Extract oligo sequences
        seqs = re.findall(r"\b[ACGTUacgtu]{15,65}\b", txt)
        for s in seqs:
            su = s.upper().replace("U", "T")
            if len(set(su)) >= 3:
                idx = txt.find(s)
                ctx = re.sub(r"\s+", " ", txt[max(0, idx-120):min(len(txt), idx+len(s)+120)])
                oligos.append({"file": fn, "page": pno+1, "seq": su, "context": ctx})
        spaced = re.findall(r"5['′’]?\s*[-–—]?\s*([ACGTUacgtu\s]{16,80}?)\s*[-–—]?\s*3['′’]", txt)
        for sp in spaced:
            clean = re.sub(r"\s+", "", sp).upper().replace("U", "T")
            if 15 <= len(clean) <= 65 and set(clean) <= set("ACGT") and len(set(clean)) >= 3:
                if not any(x["seq"] == clean and x["page"] == pno+1 for x in oligos):
                    idx = txt.find(sp)
                    ctx = re.sub(r"\s+", " ", txt[max(0, idx-120):min(len(txt), idx+len(sp)+120)])
                    oligos.append({"file": fn, "page": pno+1, "seq": clean, "context": ctx})

        # Count vector drawings (potential opaque cover-up boxes / splice lines)
        drawings = pg.get_drawings()
        for d in drawings:
            r = d.get("rect")
            fill = d.get("fill")
            if r and fill and all(c > 0.96 for c in fill[:3]) and r.width > 12 and r.height > 12:
                n_vector_rects += 1

        # Extract embedded images
        imgs = pg.get_images(full=True)
        for im in imgs:
            xref = im[0]
            w, h = im[2], im[3]
            if w < 64 or h < 64:
                continue
            if xref in seen_xref:
                dup_xrefs.append({"xref": xref, "page1": seen_xref[xref], "page2": pno+1, "w": w, "h": h})
                continue
            seen_xref[xref] = pno + 1
            try:
                base = doc.extract_image(xref)
                raw = base["image"]
                md5 = hashlib.md5(raw).hexdigest()
                pil = Image.open(io.BytesIO(raw))
                # Skip uniform/blank images
                arr = np.asarray(pil.convert("L"))
                if float(np.std(arr)) < 5.0:
                    continue
                dh = dhash(pil)
                dh_h = dhash(pil.transpose(Image.Transpose.FLIP_LEFT_RIGHT))
                dh_v = dhash(pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM))
                dh_180 = dhash(pil.rotate(180))
                rec = {
                    "file": fn, "page": pno+1, "xref": xref, "w": w, "h": h,
                    "ext": base.get("ext", ""), "md5": md5,
                    "dhash": dh, "dhash_h": dh_h, "dhash_v": dh_v, "dhash_180": dh_180,
                    "mean": round(float(np.mean(arr)), 1), "std": round(float(np.std(arr)), 1),
                }
                exact_hash_dups[md5].append((pno+1, xref, w, h))
                img_records.append(rec)
            except Exception as e:
                pass

    # Pairwise dhash check within PDF (including flip/180!)
    n_img = len(img_records)
    for i in range(n_img):
        for j in range(i+1, n_img):
            a, b = img_records[i], img_records[j]
            # ignore tiny icons / vastly different aspect ratios
            ar_a = a["w"] / max(1, a["h"])
            ar_b = b["w"] / max(1, b["h"])
            if max(ar_a/ar_b, ar_b/ar_a) > 1.35:
                continue
            d0 = hamming(a["dhash"], b["dhash"])
            dh = hamming(a["dhash"], b["dhash_h"])
            dv = hamming(a["dhash"], b["dhash_v"])
            d180 = hamming(a["dhash"], b["dhash_180"])
            dmin = min(d0, dh, dv, d180)
            if dmin <= 4:
                orient = "SAME" if d0 == dmin else ("FLIP_H" if dh == dmin else ("FLIP_V" if dv == dmin else "ROT180"))
                near_dups.append({
                    "p1": a["page"], "x1": a["xref"], "s1": f"{a['w']}x{a['h']}",
                    "p2": b["page"], "x2": b["xref"], "s2": f"{b['w']}x{b['h']}",
                    "dmin": dmin, "orient": orient,
                    "same_md5": a["md5"] == b["md5"],
                })

    # Render thumbnails for 2019 Nat Immunol MOESM3 & MOESM4 (Source Data blots!)
    if fn in ("41590_2019_542_MOESM3_ESM.pdf", "41590_2019_542_MOESM4_ESM.pdf"):
        for pno in range(min(len(doc), 12)):
            pix = doc[pno].get_pixmap(dpi=120)
            out_img = os.path.join(OUTDIR, "evidence", f"{fn.replace('.pdf','')}_p{pno+1}.png")
            pix.save(out_img)

    md5_dups = [{"md5": k, "hits": v} for k, v in exact_hash_dups.items() if len(v) > 1]
    return {
        "file": fn,
        "status": "OK",
        "size": os.path.getsize(path),
        "n_pages": len(doc),
        "creator": meta.get("creator", ""),
        "producer": meta.get("producer", ""),
        "creationDate": meta.get("creationDate", ""),
        "n_oligos": len(oligos),
        "oligos": oligos,
        "n_embedded_imgs": n_img,
        "n_white_cover_rects": n_vector_rects,
        "dup_xrefs": dup_xrefs,
        "md5_dups": md5_dups,
        "near_dups_dhash_le4": near_dups[:50],
        "n_near_dups": len(near_dups),
    }

pdfs = sorted(f for f in os.listdir(WORKDIR) if f.endswith(".pdf"))
print(f"Found {len(pdfs)} PDFs in {WORKDIR}")
all_oligos = []
summaries = []
for fn in pdfs:
    res = analyze_pdf(fn)
    print(f"[{fn}] pages={res.get('n_pages')} imgs={res.get('n_embedded_imgs')} oligos={res.get('n_oligos')} "
          f"dup_xrefs={len(res.get('dup_xrefs',[]))} md5_dups={len(res.get('md5_dups',[]))} "
          f"near_dups={res.get('n_near_dups',0)} white_rects={res.get('n_white_cover_rects',0)} "
          f"creator={res.get('creator','')[:35]}")
    for nd in res.get("near_dups_dhash_le4", [])[:10]:
        print(f"   NEAR_DUP: p{nd['p1']}({nd['s1']}) vs p{nd['p2']}({nd['s2']}) d={nd['dmin']} {nd['orient']} md5={nd['same_md5']}")
    all_oligos.extend(res.pop("oligos", []))
    summaries.append(res)

with open(os.path.join(OUTDIR, "armC_moesm_summary.json"), "w") as f:
    json.dump(summaries, f, indent=2)
with open(os.path.join(WORKDIR, "..", "armC_moesm_oligos.json"), "w") as f:
    json.dump(all_oligos, f, indent=2)
print(f"TOTAL MOESM OLIGOS EXTRACTED: {len(all_oligos)}")
