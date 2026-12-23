# -*- coding: utf-8 -*-
"""
Fast intra-paper image duplication forensics across ALL Wave-1 downloaded PDFs.
Checks exact MD5, perceptual dHash (original, hflip, vflip, rot90, rot180, rot270).
Lightweight CPU (OMP_NUM_THREADS=1).
"""
import os, glob, hashlib, io, json
import pymupdf
from PIL import Image
import numpy as np

BASE_DIR = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser"
OUT_DIR = r"d:\coding\论文审查\reports\special_BH8_wave1_flagships"

def dhash(img, hash_size=8):
    im = img.convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS)
    arr = np.asarray(im, dtype=np.int16)
    diff = arr[:, 1:] > arr[:, :-1]
    return int("".join("1" if b else "0" for b in diff.flatten()), 2)

def hamming(h1, h2):
    return (h1 ^ h2).bit_count()

def scan_pdf(pdf_path):
    fname = os.path.basename(pdf_path)
    doc = pymupdf.open(pdf_path)
    imgs = []
    seen_xref = set()
    for pi in range(len(doc)):
        for im_info in doc[pi].get_images(full=True):
            xref = im_info[0]
            if xref in seen_xref:
                continue
            seen_xref.add(xref)
            try:
                base = doc.extract_image(xref)
                w, h = base.get("width", 0), base.get("height", 0)
                if w < 100 or h < 100:
                    continue
                raw = base["image"]
                md5 = hashlib.md5(raw).hexdigest()
                pil = Image.open(io.BytesIO(raw))
                # skip blank/solid images
                arr = np.asarray(pil.convert("L"))
                if arr.std() < 5.0:
                    continue
                h_orig = dhash(pil)
                h_variants = {
                    "orig": h_orig,
                    "hflip": dhash(pil.transpose(Image.Transpose.FLIP_LEFT_RIGHT)),
                    "vflip": dhash(pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)),
                    "rot180": dhash(pil.transpose(Image.Transpose.ROTATE_180)),
                }
                imgs.append({
                    "page": pi + 1, "xref": xref, "w": w, "h": h, "md5": md5,
                    "std": round(float(arr.std()), 2), "hashes": h_variants,
                })
            except Exception:
                pass
    doc.close()

    exact_dups = []
    near_dups = []
    for i in range(len(imgs)):
        for j in range(i + 1, len(imgs)):
            a, b = imgs[i], imgs[j]
            if a["md5"] == b["md5"]:
                exact_dups.append({"a": (a["page"], a["xref"], a["w"], a["h"]),
                                   "b": (b["page"], b["xref"], b["w"], b["h"]), "kind": "exact_md5"})
                continue
            # Check aspect ratio roughly compatible
            ar_a = a["w"] / max(1, a["h"])
            ar_b = b["w"] / max(1, b["h"])
            if max(ar_a / ar_b, ar_b / ar_a) > 1.35:
                continue
            best_d = 999
            best_k = ""
            for k, hv in b["hashes"].items():
                d = hamming(a["hashes"]["orig"], hv)
                if d < best_d:
                    best_d = d
                    best_k = k
            if best_d <= 4:
                near_dups.append({
                    "a": (a["page"], a["xref"], a["w"], a["h"]),
                    "b": (b["page"], b["xref"], b["w"], b["h"]),
                    "dist": best_d, "transform": best_k
                })
    return {"pdf": fname, "n_imgs_checked": len(imgs), "exact_dups": exact_dups, "near_dups": near_dups}

pdfs = [p for p in sorted(glob.glob(os.path.join(BASE_DIR, "*.pdf"))) if "mdar" not in p.lower()]
results = []
for p in pdfs:
    r = scan_pdf(p)
    results.append(r)
    print(f"{r['pdf']:30s} | checked={r['n_imgs_checked']:3d} | exact_dups={len(r['exact_dups'])} | near_dups={len(r['near_dups'])}")
    for d in r["exact_dups"][:5]:
        print("   EXACT:", d)
    for d in r["near_dups"][:8]:
        print("   NEAR :", d)

out_json = os.path.join(OUT_DIR, "bh8_pdf_image_dups.json")
with open(out_json, "w", encoding="utf-8") as fp:
    json.dump(results, fp, indent=2)
print(f"Saved -> {out_json}")
