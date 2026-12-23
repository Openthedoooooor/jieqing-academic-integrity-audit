#!/usr/bin/env python3
"""Fast Stage 2b: Re-reads m30_raw_hits_ckpt.json (100% blind, NO manifest_region_key!),
renders crisp side-by-side comparison montages + 2x2 contact sheets using OpenCV cv2.imwrite
(avoiding PIL libjpeg 62 vs 90 mismatch!).
Also saves blind_candidates_index.json with anonymized figure labels & captions.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

import importlib.util
import json
import math
import time
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

cv2.setNumThreads(1)

BASE = Path.home() / "audit_M30_global_image_cn_vs_useu"
TILES_DIR = BASE / "tiles_blind"
EVID_DIR = BASE / "evidence_cands_blind"
CS_DIR = BASE / "contact_sheets_blind"
RES_DIR = BASE / "results_blind"
for d in (EVID_DIR, CS_DIR, RES_DIR):
    d.mkdir(parents=True, exist_ok=True)


def imread_rgb(p):
    arr = cv2.imread(str(p), cv2.IMREAD_COLOR)
    if arr is None:
        return None
    return arr  # BGR for cv2


def fit_bgr(img, mw, mh):
    if img is None or img.size == 0:
        return np.full((mh, mw, 3), 235, dtype=np.uint8)
    h, w = img.shape[:2]
    s = min(mw / float(max(w, 1)), mh / float(max(h, 1)))
    nw, nh = max(1, int(round(w * s))), max(1, int(round(h * s)))
    res = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    canvas = np.full((mh, mw, 3), 245, dtype=np.uint8)
    oy = (mh - nh) // 2
    ox = (mw - nw) // 2
    canvas[oy:oy+nh, ox:ox+nw] = res
    return canvas


def load_crop(img_cache, path, box, pad=18):
    if path not in img_cache:
        img_cache[path] = imread_rgb(path)
    im = img_cache[path]
    if im is None:
        return np.full((180, 180, 3), 230, dtype=np.uint8)
    H, W = im.shape[:2]
    x1, y1, x2, y2 = [int(v) for v in box]
    x1p = max(0, x1 - pad)
    y1p = max(0, y1 - pad)
    x2p = min(W, x2 + pad)
    y2p = min(H, y2 + pad)
    crop = im[y1p:y2p, x1p:x2p].copy()
    # draw thin red box around atomic panel
    rx1, ry1, rx2, ry2 = x1 - x1p, y1 - y1p, x2 - x1p, y2 - y1p
    cv2.rectangle(crop, (rx1, ry1), (max(rx1+1, rx2-1), max(ry1+1, ry2-1)), (40, 40, 220), 2)
    return crop


def transform_orient(img, orient):
    o = (orient or "orig").lower()
    if o == "fliph":
        return cv2.flip(img, 1)
    if o == "flipv":
        return cv2.flip(img, 0)
    if o == "rot90":
        return cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    if o == "rot180":
        return cv2.rotate(img, cv2.ROTATE_180)
    if o == "rot270":
        return cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
    if "hflip" in o and "180" in o:
        return cv2.flip(cv2.rotate(img, cv2.ROTATE_180), 1)
    if "hflip" in o and "90" in o:
        return cv2.flip(cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE), 1)
    if "hflip" in o and "270" in o:
        return cv2.flip(cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE), 1)
    if "hflip" in o:
        return cv2.flip(img, 1)
    return img


def draw_label(canvas, text, x, y, scale=0.52, color=(20, 25, 35), thickness=1):
    cv2.putText(canvas, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness, cv2.LINE_AA)


def save_jpg_under(img_bgr, out_path, max_bytes=238000):
    for q in (88, 82, 76, 70, 62, 54):
        cv2.imwrite(str(out_path), img_bgr, [int(cv2.IMWRITE_JPEG_QUALITY), q])
        if out_path.stat().st_size <= max_bytes:
            return out_path.stat().st_size
    return out_path.stat().st_size


def main():
    t0 = time.time()
    ckpt = json.loads((RES_DIR / "m30_raw_hits_ckpt.json").read_text(encoding="utf-8"))
    raw_hits = ckpt["raw_hits"]

    # Build tile lookup directly from tiles_blind/*/manifest.json
    tmap = {}
    for mf in sorted(TILES_DIR.glob("*/tiles_meta.json")):
        for t in json.loads(mf.read_text(encoding="utf-8")).get("tiles", []):
            tmap[t["panel_id"]] = t
    if not tmap:
        # fallback: use m2c extract_or_reuse_paper_tiles metadata
        W3 = Path("/home/auditor/data4/paper_audit/r1_flagship_image_hunt_w3/scripts")
        s2c = importlib.util.spec_from_file_location("m2c", str(W3 / "02c_fast_exact_tight_grid.py"))
        m2c = importlib.util.module_from_spec(s2c)
        s2c.loader.exec_module(m2c)
        m2c.TILES_DIR = TILES_DIR
        bman = json.loads((BASE / "blind_manifest.json").read_text(encoding="utf-8"))
        for rec in bman:
            paper = {
                "pmcid": rec["blind_id"],
                "is_prior_anchor": False,
                "lab_id": "BLIND",
                "jieqing_grants": [],
                "institution_tier": "BLIND",
                "downloaded_images": [
                    {
                        "filename": f["filename"],
                        "path": f["image_path"],
                        "size_bytes": f.get("bytes", 0),
                        "fig_id": f.get("fig_id", f["filename"]),
                        "fig_label": f.get("fig_label", f["filename"]),
                        "caption": f.get("caption", ""),
                        "wetlab_keywords": [],
                    }
                    for f in rec.get("figs", [])
                ],
            }
            for t in m2c.extract_or_reuse_paper_tiles(paper)["tiles"]:
                tmap[t["panel_id"]] = t
    print(f"[M30 2b] Loaded tmap={len(tmap)} tiles, raw_hits={len(raw_hits)}", flush=True)

    # Re-bucket identically to Stage 2
    def _is_aligned_same_fig_fluor_orig(h, pa, pb):
        if pa["pmcid"] != pb["pmcid"] or pa["fig_id"] != pb["fig_id"]:
            return False
        if h.get("orientation") != "orig":
            return False
        if pa["modality"] != "fluorescence_rgb" or pb["modality"] != "fluorescence_rgb":
            return False
        sc = math.sqrt(max(h.get("det_j", 1.0), 1e-6))
        if not (0.82 <= sc <= 1.22):
            return False
        ba, bb = pa["parent_box"], pb["parent_box"]
        y_ov = max(0, min(ba[3], bb[3]) - max(ba[1], bb[1])) / float(max(min(ba[3] - ba[1], bb[3] - bb[1]), 1))
        x_ov = max(0, min(ba[2], bb[2]) - max(ba[0], bb[0])) / float(max(min(ba[2] - ba[0], bb[2] - bb[0]), 1))
        return (y_ov >= 0.65 or x_ov >= 0.65)

    aligned_fluor = []
    buckets = {"B_diff_fig": [], "C_flipped_rot": [], "E_nonaligned_fluor": [], "D_samefig_nonfluor": []}
    for h in raw_hits:
        pa, pb = tmap[h["panel_a_id"]], tmap[h["panel_b_id"]]
        h["blind_id"] = pa["pmcid"]
        h["same_figure"] = (pa["fig_id"] == pb["fig_id"])
        h["fig_label_a"] = pa["fig_label"]
        h["fig_label_b"] = pb["fig_label"]
        h["modality_a"] = pa["modality"]
        h["modality_b"] = pb["modality"]
        h["score"] = round(
            h["highpass_ncc"] * math.log1p(h["inliers"])
            * (1.45 if not h["same_figure"] else 1.0)
            * (1.35 if h["orientation"] != "orig" else 1.0),
            3,
        )
        if _is_aligned_same_fig_fluor_orig(h, pa, pb):
            aligned_fluor.append(h)
        elif not h["same_figure"]:
            buckets["B_diff_fig"].append(h)
        elif h["orientation"] != "orig":
            buckets["C_flipped_rot"].append(h)
        elif pa["modality"] != "fluorescence_rgb":
            buckets["D_samefig_nonfluor"].append(h)
        else:
            buckets["E_nonaligned_fluor"].append(h)

    all_cands = []
    for bk in ("B_diff_fig", "C_flipped_rot", "E_nonaligned_fluor", "D_samefig_nonfluor"):
        buckets[bk].sort(key=lambda x: x["score"], reverse=True)
        for h in buckets[bk]:
            h["bucket"] = bk
            all_cands.append(h)

    # Render crisp side-by-side cards (Panel A | Panel B) for ALL 147 candidates
    # and group into 2x2 contact sheets prioritized by bucket!
    img_cache = {}
    rendered = []
    for i, h in enumerate(all_cands, 1):
        pa, pb = tmap[h["panel_a_id"]], tmap[h["panel_b_id"]]
        ca = load_crop(img_cache, pa["parent_image_path"], pa["parent_box"], pad=28)
        cb = load_crop(img_cache, pb["parent_image_path"], pb["parent_box"], pad=28)
        # Keep memory bounded
        if len(img_cache) > 40:
            img_cache.clear()

        card = np.full((460, 700, 3), 252, dtype=np.uint8)
        cv2.rectangle(card, (0, 0), (699, 459), (180, 188, 200), 1)
        # Header
        cv2.rectangle(card, (1, 1), (698, 52), (26, 35, 52), -1)
        hdr1 = f"C{i:03d} [{h['bucket']}] {h['blind_id']}  orient={h['orientation']}  score={h['score']:.2f}"
        hdr2 = f"A:{pa['fig_label']} ({pa['modality'][:5]}) vs B:{pb['fig_label']} ({pb['modality'][:5]}) | inl={h['inliers']} ncc={h['highpass_ncc']:.3f}"
        draw_label(card, hdr1[:72], 10, 21, scale=0.49, color=(255, 255, 255), thickness=1)
        draw_label(card, hdr2[:80], 10, 42, scale=0.43, color=(190, 215, 255), thickness=1)

        fa = fit_bgr(ca, 336, 382)
        fb = fit_bgr(cb, 336, 382)
        card[60:442, 8:344] = fa
        card[60:442, 356:692] = fb
        draw_label(card, f"A: {Path(pa['parent_image_path']).name} {pa['parent_box']}", 10, 454, scale=0.35, color=(60, 70, 85))
        draw_label(card, f"B: {Path(pb['parent_image_path']).name} {pb['parent_box']}", 358, 454, scale=0.35, color=(60, 70, 85))

        outp = EVID_DIR / f"card_{i:03d}_{h['blind_id']}_{h['bucket']}.jpg"
        cv2.imwrite(str(outp), card, [int(cv2.IMWRITE_JPEG_QUALITY), 88])
        h_rec = {
            "cand_id": f"C{i:03d}",
            "cand_idx": i,
            "blind_id": h["blind_id"],
            "bucket": h["bucket"],
            "same_figure": h["same_figure"],
            "orientation": h["orientation"],
            "inliers": h["inliers"],
            "highpass_ncc": h["highpass_ncc"],
            "raw_ncc": h.get("raw_ncc", 0.0),
            "det_j": h.get("det_j", 1.0),
            "score": h["score"],
            "fig_label_a": pa["fig_label"],
            "fig_label_b": pb["fig_label"],
            "file_a": Path(pa["parent_image_path"]).name,
            "file_b": Path(pb["parent_image_path"]).name,
            "box_a": list(pa["parent_box"]),
            "box_b": list(pb["parent_box"]),
            "modality_a": pa["modality"],
            "modality_b": pb["modality"],
            "caption_a": (pa.get("caption") or "")[:320],
            "caption_b": (pb.get("caption") or "")[:320],
            "card_path": str(outp),
        }
        rendered.append(h_rec)

    # Pack into 2x2 contact sheets (first 45 = ALL B_diff_fig (18) + ALL C_flipped_rot (4) + ALL E_nonaligned_fluor (23);
    # then top 40 D_samefig_nonfluor; total 85 -> 22 compact sheets; also save full index of 147!)
    sheets = []
    # 1. PRIORITY sheets: ALL B_diff_fig + C_flipped_rot + E_nonaligned_fluor (45 cands -> 12 sheets)
    prio = [r for r in rendered if r["bucket"] in ("B_diff_fig", "C_flipped_rot", "E_nonaligned_fluor")]
    # 2. D_samefig_nonfluor sheets: ALL 102 -> 26 sheets (we'll inspect top ones and check any high-score!)
    dsame = [r for r in rendered if r["bucket"] == "D_samefig_nonfluor"]

    def build_sheets(items, prefix):
        s_out = []
        for si in range(0, len(items), 4):
            chunk = items[si:si+4]
            sh = np.full((940, 1420, 3), 235, dtype=np.uint8)
            for j, rec in enumerate(chunk):
                im = cv2.imread(rec["card_path"])
                if im is None:
                    continue
                x0 = 6 + (j % 2) * 706
                y0 = 6 + (j // 2) * 466
                sh[y0:y0+460, x0:x0+700] = im
            outp = CS_DIR / f"{prefix}_{si//4+1:02d}.jpg"
            sz = save_jpg_under(sh, outp, max_bytes=238000)
            s_out.append({"sheet": outp.name, "bytes": sz, "cands": [r["cand_id"] for r in chunk]})
        return s_out

    prio_sheets = build_sheets(prio, "prio")
    dsame_sheets = build_sheets(dsame[:40], "dsame_top40")

    idx_out = {
        "total_raw": len(raw_hits),
        "aligned_fluor_suppressed": len(aligned_fluor),
        "bucket_counts": {k: len(v) for k, v in buckets.items()},
        "prio_count": len(prio),
        "prio_sheets": prio_sheets,
        "dsame_sheets": dsame_sheets,
        "candidates": rendered,
        "elapsed_s": round(time.time() - t0, 1),
    }
    (RES_DIR / "blind_candidates_index.json").write_text(json.dumps(idx_out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[M30 2b DONE] rendered={len(rendered)}, prio={len(prio)} ({len(prio_sheets)} sheets), dsame_top40={min(40, len(dsame))} ({len(dsame_sheets)} sheets), elapsed={idx_out['elapsed_s']}s", flush=True)


if __name__ == "__main__":
    main()
