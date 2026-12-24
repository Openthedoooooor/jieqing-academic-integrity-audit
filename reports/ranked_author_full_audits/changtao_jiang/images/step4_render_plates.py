#!/usr/bin/env python3
"""Step 4: Generate compact 300-DPI-native evidence plates for top intra-paper and cross-paper CV candidates."""
import json
import os
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

cv2.setNumThreads(1)
Image.MAX_IMAGE_PIXELS = 120_000_000

WORKDIR = Path("[REDACTED_HOME]/10T3/ranked_audit_changtao_jiang/images")
FIGS_DIR = WORKDIR / "figures"
PANELS_DIR = WORKDIR / "panels"
PLATES_DIR = WORKDIR / "plates"
PLATES_DIR.mkdir(parents=True, exist_ok=True)


def load_orig_crop(panel):
    """Load native-DPI crop directly from the original extracted figure image."""
    fig_path = FIGS_DIR / panel["pmcid"] / panel["fig_file"]
    if not fig_path.exists():
        # fallback to panel jpg
        pp = PANELS_DIR / panel["pmcid"] / panel["panel_file"]
        return cv2.imread(str(pp)), None
    pil = Image.open(fig_path).convert("RGB")
    full_bgr = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    x0, y0, x1, y1 = panel["orig_bbox"]
    h, w = full_bgr.shape[:2]
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(w, x1), min(h, y1)
    if x1 <= x0 or y1 <= y0:
        return full_bgr, full_bgr
    # Small context box on full figure
    ctx = full_bgr.copy()
    thick = max(4, int(max(w, h) / 220))
    cv2.rectangle(ctx, (x0, y0), (x1, y1), (0, 0, 255), thick)
    crop = full_bgr[y0:y1, x0:x1].copy()
    return crop, ctx


def fit_tile(img_bgr, tw, th, bg=(245, 245, 245)):
    h, w = img_bgr.shape[:2]
    scale = min(tw / max(w, 1), th / max(h, 1))
    nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
    resized = cv2.resize(img_bgr, (nw, nh), interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC)
    canvas = np.full((th, tw, 3), bg, dtype=np.uint8)
    ox = (tw - nw) // 2
    oy = (th - nh) // 2
    canvas[oy:oy + nh, ox:ox + nw] = resized
    return canvas


def align_a_to_b(crop_a, crop_b, transform_str):
    """Best-effort native-res alignment using dihedral transform or RootSIFT affine."""
    ha, wa = crop_a.shape[:2]
    hb, wb = crop_b.shape[:2]
    # Try exact dihedral first if global method
    if "global" in transform_str:
        flip = transform_str.startswith("HFlip_")
        k_rot = 0
        for kr in (90, 180, 270):
            if f"Rot{kr}" in transform_str:
                k_rot = kr // 90
        a_t = np.rot90(cv2.flip(crop_a, 1) if flip else crop_a, k_rot)
        return cv2.resize(a_t, (wb, hb), interpolation=cv2.INTER_CUBIC)

    # Otherwise re-estimate at higher resolution (max 900px) with RootSIFT
    flip = transform_str.startswith("HFlip")
    a_work = cv2.flip(crop_a, 1) if flip else crop_a
    s_a = min(1.0, 900.0 / max(a_work.shape[:2]))
    s_b = min(1.0, 900.0 / max(crop_b.shape[:2]))
    ga = cv2.cvtColor(cv2.resize(a_work, (max(1, int(a_work.shape[1] * s_a)), max(1, int(a_work.shape[0] * s_a)))), cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor(cv2.resize(crop_b, (max(1, int(crop_b.shape[1] * s_b)), max(1, int(crop_b.shape[0] * s_b)))), cv2.COLOR_BGR2GRAY)
    sift = cv2.SIFT_create(nfeatures=800)
    kpa, desa = sift.detectAndCompute(ga, None)
    kpb, desb = sift.detectAndCompute(gb, None)
    if desa is not None and desb is not None and len(kpa) >= 8 and len(kpb) >= 8:
        desa = np.sqrt(desa / (desa.sum(axis=1, keepdims=True) + 1e-7))
        desb = np.sqrt(desb / (desb.sum(axis=1, keepdims=True) + 1e-7))
        bf = cv2.BFMatcher(cv2.NORM_L2)
        matches = bf.knnMatch(desa, desb, k=2)
        good = [m for mn in matches if len(mn) == 2 for m, n in [mn] if m.distance < 0.75 * n.distance]
        if len(good) >= 6:
            src = np.float32([kpa[m.queryIdx].pt for m in good]) / s_a
            dst = np.float32([kpb[m.trainIdx].pt for m in good]) / s_b
            M, _ = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=5.0)
            if M is not None:
                return cv2.warpAffine(a_work, M, (wb, hb), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0))
    return cv2.resize(a_work, (wb, hb), interpolation=cv2.INTER_CUBIC)


def make_clahe(img_bgr):
    lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.5, tileGridSize=(8, 8))
    l2 = clahe.apply(l)
    return cv2.cvtColor(cv2.merge((l2, a, b)), cv2.COLOR_LAB2BGR)


def make_overlay_and_diff(aligned_a, crop_b):
    ga = cv2.cvtColor(aligned_a, cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor(crop_b, cv2.COLOR_BGR2GRAY)
    # Cyan/Red overlay: A in Cyan (G+B), B in Red (R)
    ov = np.zeros_like(crop_b)
    ov[:, :, 0] = ga  # B
    ov[:, :, 1] = ga  # G
    ov[:, :, 2] = gb  # R
    # 4x Inferno diffmap
    diff = cv2.absdiff(ga, gb).astype(np.float32) * 4.0
    diff = np.clip(diff, 0, 255).astype(np.uint8)
    diff_color = cv2.applyColorMap(diff, cv2.COLORMAP_INFERNO)
    return ov, diff_color


def put_label(canvas, x, y, text, color=(20, 20, 20), scale=0.55, thick=1):
    cv2.putText(canvas, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, scale, color, thick, cv2.LINE_AA)


def render_plate(cand, idx, tag):
    pa, pb = cand["panel_a"], cand["panel_b"]
    crop_a, ctx_a = load_orig_crop(pa)
    crop_b, ctx_b = load_orig_crop(pb)
    aligned_a = align_a_to_b(crop_a, crop_b, cand.get("transform", "Orig"))
    overlay, diffmap = make_overlay_and_diff(aligned_a, crop_b)
    clahe_a = make_clahe(aligned_a)
    clahe_b = make_clahe(crop_b)

    W, H = 1800, 1140
    canvas = np.full((H, W, 3), 255, dtype=np.uint8)
    # Header bar
    cv2.rectangle(canvas, (0, 0), (W, 92), (24, 34, 48), -1)
    title = (
        f"[{tag} #{idx:02d}] {cand['scope'].upper()} | {cand.get('method','')} | "
        f"Transform={cand.get('transform','')} | Inliers={cand.get('inliers',0)} | "
        f"HP-NCC={cand.get('hp_ncc',0):.3f} | Raw-NCC={cand.get('raw_ncc',0):.3f} | "
        f"Types={pa['panel_type']} vs {pb['panel_type']}"
    )
    sub_a = f"A: {pa['pmcid']} (PMID {pa['pmid']}, {pa['year']}, {pa['journal'][:28]}, {pa['author_role']}) | {pa['fig_file']} | bbox={pa['orig_bbox']}"
    sub_b = f"B: {pb['pmcid']} (PMID {pb['pmid']}, {pb['year']}, {pb['journal'][:28]}, {pb['author_role']}) | {pb['fig_file']} | bbox={pb['orig_bbox']}"
    put_label(canvas, 18, 28, title, (255, 255, 255), 0.58, 1)
    put_label(canvas, 18, 55, sub_a, (180, 225, 255), 0.48, 1)
    put_label(canvas, 18, 80, sub_b, (255, 200, 180), 0.48, 1)

    # Row 1: Full context A (left) and B (right)
    y1 = 104
    th1 = 360
    tw1 = 875
    if ctx_a is not None:
        canvas[y1:y1 + th1, 15:15 + tw1] = fit_tile(ctx_a, tw1, th1)
    if ctx_b is not None:
        canvas[y1:y1 + th1, 910:910 + tw1] = fit_tile(ctx_b, tw1, th1)
    put_label(canvas, 22, y1 + 20, "Context A (red box = Panel A)", (0, 0, 180), 0.52, 2)
    put_label(canvas, 917, y1 + 20, "Context B (red box = Panel B)", (0, 0, 180), 0.52, 2)

    # Row 2: Native Panel A | Native Panel B | Aligned A (CLAHE) | Panel B (CLAHE)
    y2 = 480
    th2 = 290
    tw2 = 430
    gap = 16
    tiles2 = [
        (crop_a, "1. Native Panel A"),
        (crop_b, "2. Native Panel B"),
        (clahe_a, "3. Aligned A (CLAHE 3.5)"),
        (clahe_b, "4. Target B (CLAHE 3.5)"),
    ]
    for k, (im, lbl) in enumerate(tiles2):
        x = 15 + k * (tw2 + gap)
        canvas[y2:y2 + th2, x:x + tw2] = fit_tile(im, tw2, th2)
        put_label(canvas, x + 6, y2 + 22, lbl, (20, 20, 20), 0.48, 1)

    # Row 3: Cyan/Red Overlay | 4x Inferno Diffmap | Center 200% Zoom A vs B
    y3 = 790
    th3 = 330
    tw3 = 580
    # Center crop for micro-grain inspection
    ch, cw = crop_b.shape[:2]
    cy0, cy1 = ch // 4, 3 * ch // 4
    cx0, cx1 = cw // 4, 3 * cw // 4
    zoom_side = np.hstack([
        fit_tile(clahe_a[cy0:cy1, cx0:cx1], 286, th3),
        fit_tile(clahe_b[cy0:cy1, cx0:cx1], 286, th3),
    ])
    tiles3 = [
        (overlay, "5. Cyan(A)/Red(B) Overlay (gray = identical)"),
        (diffmap, "6. 4x Inferno |A - B| Diffmap (black = zero diff)"),
        (zoom_side, "7. Center Micro-Grain CLAHE Zoom (Left=A, Right=B)"),
    ]
    for k, (im, lbl) in enumerate(tiles3):
        x = 15 + k * (tw3 + 15)
        canvas[y3:y3 + th3, x:x + tw3] = fit_tile(im, tw3, th3)
        put_label(canvas, x + 8, y3 + 22, lbl, (255, 255, 255) if k == 1 else (20, 20, 20), 0.48, 1)

    fname = f"plate_{tag.lower()}_{idx:02d}_{pa['pmcid']}_vs_{pb['pmcid']}.jpg"
    out_path = PLATES_DIR / fname
    cv2.imwrite(str(out_path), canvas, [int(cv2.IMWRITE_JPEG_QUALITY), 88])
    return fname, out_path.stat().st_size


def main():
    cands = json.loads((WORKDIR / "cv_candidates.json").read_text(encoding="utf-8"))
    intra = cands.get("intra_paper_top", [])
    cross = cands.get("cross_paper_top", [])

    # Select top candidates worth mandatory visual inspection:
    # - Up to 15 top cross-paper hits
    # - Up to 15 top intra-paper hits (prioritize different-fig and non-same-fig-IF)
    def intra_sort(h):
        pa, pb = h["panel_a"], h["panel_b"]
        same_if = int(h.get("same_fig") and pa["panel_type"] == "fluorescence" and pb["panel_type"] == "fluorescence")
        diff_fig = int(not h.get("same_fig", False))
        bio = int(pa["panel_type"] != "chart_or_other" or pb["panel_type"] != "chart_or_other")
        return (-same_if, diff_fig, bio, round(h.get("hp_ncc", 0) + min(h.get("inliers", 0), 50) * 0.015, 3))

    intra_sorted = sorted(intra, key=intra_sort, reverse=True)
    # Deduplicate by (pmcid, fig_a, fig_b) so we visually inspect diverse distinct figure pairs
    seen_fp = set()
    selected_intra = []
    for h in intra_sorted:
        pa, pb = h["panel_a"], h["panel_b"]
        fa, fb = sorted([pa["fig_file"], pb["fig_file"]])
        key = (pa["pmcid"], fa, fb)
        if key in seen_fp:
            continue
        seen_fp.add(key)
        selected_intra.append(h)
        if len(selected_intra) >= 18:
            break
    selected_cross = cross[:4]

    plate_manifest = []
    for i, h in enumerate(selected_cross, 1):
        try:
            fn, sz = render_plate(h, i, "CROSS")
            plate_manifest.append({"plate_file": fn, "size_bytes": sz, "rank_tag": f"CROSS_{i:02d}", **h})
        except Exception as e:
            print(f"[WARN] cross {i} failed: {e}")
    for i, h in enumerate(selected_intra, 1):
        try:
            fn, sz = render_plate(h, i, "INTRA")
            plate_manifest.append({"plate_file": fn, "size_bytes": sz, "rank_tag": f"INTRA_{i:02d}", **h})
        except Exception as e:
            print(f"[WARN] intra {i} failed: {e}")

    (WORKDIR / "plate_manifest.json").write_text(json.dumps(plate_manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Generated {len(plate_manifest)} evidence plates (total {sum(x['size_bytes'] for x in plate_manifest)/1e6:.2f} MB)")


if __name__ == "__main__":
    main()
