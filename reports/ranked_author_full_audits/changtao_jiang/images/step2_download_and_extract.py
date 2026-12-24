#!/usr/bin/env python3
"""Step 2: Download legally accessible OA figures/PDFs directly from official AWS pmc-oa-opendata S3 bucket, extract captions, and segment sub-panels."""
import io
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import cv2
import numpy as np
import pymupdf
from PIL import Image

cv2.setNumThreads(1)
Image.MAX_IMAGE_PIXELS = 120_000_000

WORKDIR = Path("[REDACTED_HOME]/10T3/ranked_audit_changtao_jiang/images")
TMP_DL = WORKDIR / "tmp_dl"
FIGS_DIR = WORKDIR / "figures"
PANELS_DIR = WORKDIR / "panels"
for d in (TMP_DL, FIGS_DIR, PANELS_DIR):
    d.mkdir(parents=True, exist_ok=True)

S3_BASE = "https://pmc-oa-opendata.s3.amazonaws.com"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (legal-oa-research)"}
MAX_PAPERS = int(os.environ.get("MAX_PAPERS", "95"))
MAX_WORKERS = int(os.environ.get("DL_WORKERS", "4"))


def http_get_bytes(url, timeout=45, max_bytes=100_000_000, retries=2):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                chunks = []
                total = 0
                while True:
                    buf = resp.read(65536)
                    if not buf:
                        break
                    total += len(buf)
                    if total > max_bytes:
                        raise ValueError(f"Exceeded max_bytes {max_bytes}")
                    chunks.append(buf)
                return b"".join(chunks), resp.headers.get("Content-Type", "")
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(0.8 * (attempt + 1))


def list_s3_keys(pmcid):
    """List all objects under PMCxxxx.v/ in official pmc-oa-opendata S3 bucket."""
    url = f"{S3_BASE}/?list-type=2&prefix={urllib.parse.quote(pmcid + '.')}&max-keys=1000"
    try:
        raw, _ = http_get_bytes(url, timeout=20, max_bytes=2_000_000)
        root = ET.fromstring(raw)
        ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
        keys = []
        for c in root.findall("s3:Contents", ns):
            k = c.findtext("s3:Key", "", ns)
            sz = int(c.findtext("s3:Size", "0", ns) or "0")
            if k:
                keys.append((k, sz))
        return keys
    except Exception:
        return []


def parse_captions_from_xml(xml_bytes):
    captions = {}
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return captions
    for fig in root.iter():
        if fig.tag.endswith("fig"):
            fid = fig.attrib.get("id", "")
            label = ""
            cap_text = ""
            hrefs = []
            for ch in fig.iter():
                if ch.tag.endswith("label") and not label:
                    label = "".join(ch.itertext()).strip()
                elif ch.tag.endswith("caption") and not cap_text:
                    cap_text = " ".join("".join(ch.itertext()).split())
                elif ch.tag.endswith("graphic"):
                    for k, v in ch.attrib.items():
                        if k.endswith("href"):
                            hrefs.append(v)
            entry = {"fig_id": fid, "label": label, "caption": cap_text[:1200], "hrefs": hrefs}
            if fid:
                captions[fid] = entry
            for h in hrefs:
                stem = Path(h).stem
                captions[stem] = entry
    return captions


def classify_panel(img_bgr):
    h, w = img_bgr.shape[:2]
    if h == 0 or w == 0:
        return "chart_or_other"
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    s_mean = float(np.mean(hsv[:, :, 1]))
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    white_frac = float(np.mean(gray > 235))
    dark_frac = float(np.mean(gray < 40))

    if white_frac > 0.72 and s_mean < 35:
        return "chart_or_other"
    if dark_frac > 0.42 and s_mean > 22:
        return "fluorescence"
    if s_mean >= 24 and white_frac < 0.65:
        return "histology_color"
    if s_mean < 24 and (w / max(h, 1) >= 1.3 or white_frac < 0.68):
        return "western_blot"
    return "chart_or_other"


def split_subpanels(img_bgr):
    h, w = img_bgr.shape[:2]
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    def trim_box(x0, y0, x1, y1):
        sub = gray[y0:y1, x0:x1]
        if sub.size == 0:
            return None
        row_nonwhite = np.mean(sub < 243, axis=1) > 0.015
        col_nonwhite = np.mean(sub < 243, axis=0) > 0.015
        if not row_nonwhite.any() or not col_nonwhite.any():
            return None
        ry = np.where(row_nonwhite)[0]
        cx = np.where(col_nonwhite)[0]
        return (x0 + int(cx[0]), y0 + int(ry[0]), x0 + int(cx[-1]) + 1, y0 + int(ry[-1]) + 1)

    def find_splits(mask_1d, min_gap=8, min_seg=70):
        n = len(mask_1d)
        segs = []
        in_seg = False
        start = 0
        gap_start = 0
        in_gap = False
        for i in range(n):
            if not mask_1d[i]:
                if not in_seg:
                    start = i
                    in_seg = True
                in_gap = False
            else:
                if in_seg and not in_gap:
                    gap_start = i
                    in_gap = True
                if in_seg and in_gap and (i - gap_start + 1) >= min_gap:
                    if gap_start - start >= min_seg:
                        segs.append((start, gap_start))
                    in_seg = False
                    in_gap = False
        if in_seg:
            end = gap_start if in_gap else n
            if end - start >= min_seg:
                segs.append((start, end))
        return segs

    boxes = []

    def recurse(x0, y0, x1, y1, depth=0):
        t = trim_box(x0, y0, x1, y1)
        if t is None:
            return
        x0, y0, x1, y1 = t
        bw, bh = x1 - x0, y1 - y0
        if bw < 95 or bh < 70:
            return
        sub = gray[y0:y1, x0:x1]
        if depth >= 4:
            boxes.append((x0, y0, x1, y1))
            return
        row_gap = np.mean(sub > 240, axis=1) > 0.98
        col_gap = np.mean(sub > 240, axis=0) > 0.98
        min_gap_r = max(6, int(min(h, w) * 0.004))
        min_gap_c = max(6, int(min(h, w) * 0.004))
        r_segs = find_splits(row_gap, min_gap=min_gap_r, min_seg=70)
        c_segs = find_splits(col_gap, min_gap=min_gap_c, min_seg=85)

        if len(r_segs) >= 2:
            for a, b in r_segs:
                recurse(x0, y0 + a, x1, y0 + b, depth + 1)
        elif len(c_segs) >= 2:
            for a, b in c_segs:
                recurse(x0 + a, y0, x0 + b, y1, depth + 1)
        else:
            if max(bw, bh) > 700 and depth < 3:
                row_gap2 = np.mean(sub > 232, axis=1) > 0.985
                col_gap2 = np.mean(sub > 232, axis=0) > 0.985
                r2 = find_splits(row_gap2, min_gap=4, min_seg=80)
                c2 = find_splits(col_gap2, min_gap=4, min_seg=90)
                if len(r2) >= 2:
                    for a, b in r2:
                        recurse(x0, y0 + a, x1, y0 + b, depth + 1)
                    return
                if len(c2) >= 2:
                    for a, b in c2:
                        recurse(x0 + a, y0, x0 + b, y1, depth + 1)
                    return
            boxes.append((x0, y0, x1, y1))

    recurse(0, 0, w, h, 0)

    valid = []
    for (x0, y0, x1, y1) in boxes:
        bw, bh = x1 - x0, y1 - y0
        if bw < 105 or bh < 75:
            continue
        ar = bw / max(bh, 1)
        if ar < 0.14 or ar > 8.5:
            continue
        crop = img_bgr[y0:y1, x0:x1]
        if float(np.std(crop)) < 9.0:
            continue
        valid.append((x0, y0, x1, y1))

    if not valid and w >= 200 and h >= 150:
        valid = [(0, 0, w, h)]
    return valid


def is_figure_key(key, size):
    low = Path(key).name.lower()
    if size < 15_000:
        return False
    if any(skip in low for skip in ("thumb", "icon", "logo", "equation", "formula", "ga.", "graphical", "toc", "cover")):
        return False
    return any(low.endswith(ext) for ext in (".jpg", ".jpeg", ".png", ".tif", ".tiff"))


def extract_from_pdf_bytes(pdf_bytes, out_fig_dir, pmcid):
    saved = []
    try:
        doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    except Exception as e:
        return saved, str(e)
    seen_xrefs = set()
    for page_no in range(len(doc)):
        page = doc[page_no]
        for im in page.get_images(full=True):
            xref = im[0]
            if xref in seen_xrefs:
                continue
            seen_xrefs.add(xref)
            try:
                base = doc.extract_image(xref)
                w, h = base.get("width", 0), base.get("height", 0)
                if w < 220 or h < 160 or max(w, h) / max(min(w, h), 1) > 10:
                    continue
                ext = base.get("ext", "png").lower()
                if ext not in ("png", "jpg", "jpeg"):
                    pil = Image.open(io.BytesIO(base["image"])).convert("RGB")
                    fpath = out_fig_dir / f"{pmcid}_p{page_no+1}_x{xref}.png"
                    pil.save(fpath, "PNG")
                else:
                    fpath = out_fig_dir / f"{pmcid}_p{page_no+1}_x{xref}.{ext}"
                    fpath.write_bytes(base["image"])
                saved.append(fpath)
            except Exception:
                continue
    if len(saved) < 2 and len(doc) <= 35:
        for page_no in range(len(doc)):
            page = doc[page_no]
            if len(page.get_images()) == 0 and len(page.get_drawings()) < 30:
                continue
            try:
                pix = page.get_pixmap(dpi=180, colorspace=pymupdf.csRGB)
                fpath = out_fig_dir / f"{pmcid}_page{page_no+1}.png"
                pix.save(str(fpath))
                saved.append(fpath)
            except Exception:
                continue
    doc.close()
    return saved, ""


def process_paper(paper):
    pmcid = paper["pmcid"]
    res = {
        "pmcid": pmcid,
        "pmid": paper.get("pmid", ""),
        "doi": paper.get("doi", ""),
        "year": paper.get("year", ""),
        "journal": paper.get("journal", ""),
        "title": paper.get("title", "")[:200],
        "author_role": paper.get("author_role", ""),
        "has_notice": bool(paper.get("notices")),
        "notices": paper.get("notices", []),
        "download_source": "",
        "s3_key_count": 0,
        "status": "skipped",
        "figures_extracted": 0,
        "panels_extracted": 0,
        "panels": [],
        "captions": {},
    }

    p_fig_dir = FIGS_DIR / pmcid
    p_panel_dir = PANELS_DIR / pmcid
    p_fig_dir.mkdir(parents=True, exist_ok=True)
    p_panel_dir.mkdir(parents=True, exist_ok=True)

    keys = list_s3_keys(pmcid)
    res["s3_key_count"] = len(keys)
    fig_files = []
    captions = {}

    if keys:
        # Grab XML if present in S3
        xml_keys = [k for k, sz in keys if k.lower().endswith(".xml") and sz < 15_000_000]
        if xml_keys:
            try:
                xb, _ = http_get_bytes(f"{S3_BASE}/{urllib.parse.quote(xml_keys[0])}", timeout=25)
                captions = parse_captions_from_xml(xb)
            except Exception:
                pass

        # Prefer direct native figure images (JPG/PNG/TIF), skip thumbnails
        img_keys = [(k, sz) for k, sz in keys if is_figure_key(k, sz)]
        # Sort main figures first (Fig1..Fig9 before ESM/MOESM/SF)
        def fig_sort(kv):
            nm = Path(kv[0]).name.lower()
            is_supp = 1 if any(s in nm for s in ("esm", "moesm", "supp", "sf", "_s")) else 0
            return (is_supp, nm)
        img_keys.sort(key=fig_sort)
        img_keys = img_keys[:30]

        if img_keys:
            for k, sz in img_keys:
                try:
                    data, _ = http_get_bytes(f"{S3_BASE}/{urllib.parse.quote(k)}", timeout=45, max_bytes=40_000_000)
                    bname = Path(k).name
                    low = bname.lower()
                    if low.endswith((".tif", ".tiff")):
                        pil = Image.open(io.BytesIO(data)).convert("RGB")
                        if pil.size[0] < 220 or pil.size[1] < 160:
                            continue
                        out_path = p_fig_dir / f"{pmcid}_{Path(bname).stem}.png"
                        pil.save(out_path, "PNG")
                    else:
                        pil = Image.open(io.BytesIO(data))
                        if pil.size[0] < 220 or pil.size[1] < 160:
                            continue
                        out_path = p_fig_dir / f"{pmcid}_{bname}"
                        out_path.write_bytes(data)
                    fig_files.append(out_path)
                except Exception:
                    continue
            if fig_files:
                res["download_source"] = "pmc_oa_s3_figures"

        # If no loose figure images, try PDF in S3
        if not fig_files:
            pdf_keys = [(k, sz) for k, sz in keys if k.lower().endswith(".pdf") and sz < 80_000_000]
            if pdf_keys:
                pdf_keys.sort(key=lambda x: -x[1])
                try:
                    raw_pdf, _ = http_get_bytes(f"{S3_BASE}/{urllib.parse.quote(pdf_keys[0][0])}", timeout=60, max_bytes=80_000_000)
                    if raw_pdf[:5] == b"%PDF-":
                        (TMP_DL / f"{pmcid}.pdf").write_bytes(raw_pdf)
                        fig_files, perr = extract_from_pdf_bytes(raw_pdf, p_fig_dir, pmcid)
                        res["download_source"] = "pmc_oa_s3_pdf"
                        if perr:
                            res["pdf_err"] = perr[:120]
                except Exception as e:
                    res["pdf_dl_err"] = str(e)[:120]

    # Fetch captions via NCBI efetch XML if missing and we got figures
    if not captions and fig_files:
        try:
            xb, _ = http_get_bytes(
                f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&retmode=xml",
                timeout=20, max_bytes=15_000_000,
            )
            captions = parse_captions_from_xml(xb)
        except Exception:
            pass

    if not fig_files:
        res["status"] = "not_in_pmc_oa_s3" if not keys else "s3_no_figures"
        return res

    fig_files = sorted(fig_files)[:30]
    panels = []
    for fpath in fig_files:
        try:
            pil = Image.open(fpath).convert("RGB")
            w0, h0 = pil.size
            if w0 < 220 or h0 < 160:
                continue
            scale = 1.0
            if max(w0, h0) > 3200:
                scale = 3200.0 / max(w0, h0)
                pil_seg = pil.resize((int(w0 * scale), int(h0 * scale)), Image.Resampling.LANCZOS)
            else:
                pil_seg = pil
            img_bgr = cv2.cvtColor(np.array(pil_seg), cv2.COLOR_RGB2BGR)
            boxes = split_subpanels(img_bgr)
            stem = fpath.stem
            cap_info = {}
            for k, v in captions.items():
                if k and (k in stem or stem.endswith(k)):
                    cap_info = v
                    break

            for idx, (x0, y0, x1, y1) in enumerate(boxes[:40]):
                crop = img_bgr[y0:y1, x0:x1]
                ch, cw = crop.shape[:2]
                ptype = classify_panel(crop)
                p_name = f"{stem}__p{idx:02d}.jpg"
                cv2.imwrite(str(p_panel_dir / p_name), crop, [int(cv2.IMWRITE_JPEG_QUALITY), 92])
                orig_box = [int(x0 / scale), int(y0 / scale), int(x1 / scale), int(y1 / scale)]
                panels.append({
                    "id": f"{pmcid}__{stem}__p{idx:02d}",
                    "pmcid": pmcid,
                    "pmid": res["pmid"],
                    "doi": res["doi"],
                    "year": res["year"],
                    "journal": res["journal"],
                    "author_role": res["author_role"],
                    "has_notice": res["has_notice"],
                    "fig_file": fpath.name,
                    "fig_label": cap_info.get("label", ""),
                    "fig_caption": cap_info.get("caption", "")[:350],
                    "panel_file": p_name,
                    "panel_type": ptype,
                    "w": cw,
                    "h": ch,
                    "orig_bbox": orig_box,
                    "orig_size": [w0, h0],
                    "seg_scale": scale,
                })
        except Exception:
            continue

    res["status"] = "ok"
    res["figures_extracted"] = len(fig_files)
    res["panels_extracted"] = len(panels)
    res["panels"] = panels
    compact_caps = {}
    for v in captions.values():
        k = v.get("label") or v.get("fig_id") or ""
        if k and k not in compact_caps:
            compact_caps[k] = v.get("caption", "")[:800]
    res["captions"] = compact_caps
    return res


def main():
    corpus = json.loads((WORKDIR / "corpus.json").read_text(encoding="utf-8"))
    pmc_papers = [p for p in corpus if p.get("pmcid")]

    def priority_key(p):
        has_notice = 0 if p.get("notices") else 1
        yr = int(p["year"]) if str(p.get("year", "")).isdigit() else 9999
        era = 0 if yr <= 2021 else 1
        role = 0 if p.get("author_role") == "last" or p.get("is_corresponding") else (1 if p.get("author_role") == "first" else 2)
        return (has_notice, era, role, yr)

    pmc_papers.sort(key=priority_key)
    selected = pmc_papers[:MAX_PAPERS]
    print(f"Total corpus with PMCID: {len(pmc_papers)}, querying official pmc-oa-opendata S3 for: {len(selected)}")

    manifest = []
    all_panels = []
    ok_count = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = {ex.submit(process_paper, p): p["pmcid"] for p in selected}
        for i, fut in enumerate(as_completed(futs), 1):
            pmcid = futs[fut]
            try:
                r = fut.result()
            except Exception as e:
                r = {"pmcid": pmcid, "status": "error", "error": str(e)[:120], "panels_extracted": 0, "figures_extracted": 0}
            panels = r.pop("panels", [])
            all_panels.extend(panels)
            manifest.append(r)
            if r["status"] == "ok":
                ok_count += 1
            if i % 10 == 0 or i == len(selected):
                print(f"  [{i}/{len(selected)}] ok={ok_count} total_panels={len(all_panels)}")

    by_type = {}
    for p in all_panels:
        by_type[p["panel_type"]] = by_type.get(p["panel_type"], 0) + 1

    summary = {
        "selected_pmc_papers": len(selected),
        "downloaded_ok_papers": ok_count,
        "not_in_pmc_oa_s3": sum(1 for m in manifest if m["status"] == "not_in_pmc_oa_s3"),
        "s3_no_figures_or_other": sum(1 for m in manifest if m["status"] not in ("ok", "not_in_pmc_oa_s3")),
        "total_figures_extracted": sum(m.get("figures_extracted", 0) for m in manifest),
        "total_panels_extracted": len(all_panels),
        "panels_by_type": by_type,
        "download_sources": {
            s: sum(1 for m in manifest if m.get("download_source") == s)
            for s in {m.get("download_source") for m in manifest if m.get("download_source")}
        },
        "notice_papers_downloaded": sum(1 for m in manifest if m["status"] == "ok" and m.get("has_notice")),
    }
    (WORKDIR / "download_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    (WORKDIR / "panels_index.json").write_text(json.dumps(all_panels, indent=2, ensure_ascii=False), encoding="utf-8")
    (WORKDIR / "download_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
