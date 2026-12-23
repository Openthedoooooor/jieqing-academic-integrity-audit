#!/usr/bin/env python3
"""Wave M30 Stage 2: STRICTLY BLIND Intra-Paper Image Forensics Scanner on R1.
Reuses R1's proven 02b_tight_grid_hunter + 02c_fast_exact_tight_grid pipeline:
  - 1px tight-grid atomic panel slicing
  - Exact RootSIFT SGEMM top-2 ratio test + USAC_MAGSAC RANSAC
  - Full orientation invariance (orig / flipH / flipV / rot90 / 180 / 270 / transpose)
  - Strictly MAX_WORKERS = 6
  - Reads ONLY blind_manifest.json (M30-001..M30-120); NEVER reads manifest_region_key.json!
  - Suppresses obvious aligned same-figure split-channel fluorescence orig matches
  - Renders side-by-side comparison montages + 2x2 contact sheets (<=238 KB) for ALL candidates
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

import importlib.util
import json
import math
import time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import cv2
from PIL import Image

cv2.setNumThreads(1)

W3_SCRIPTS = Path("/home/auditor/data4/paper_audit/r1_flagship_image_hunt_w3/scripts")
BASE = Path.home() / "audit_M30_global_image_cn_vs_useu"
TILES_DIR = BASE / "tiles_blind"
EVID_DIR = BASE / "evidence_cands_blind"
CS_DIR = BASE / "contact_sheets_blind"
RES_DIR = BASE / "results_blind"
for d in (TILES_DIR, EVID_DIR, CS_DIR, RES_DIR):
    d.mkdir(parents=True, exist_ok=True)

_s2b = importlib.util.spec_from_file_location("m2b", str(W3_SCRIPTS / "02b_tight_grid_hunter.py"))
m2b = importlib.util.module_from_spec(_s2b)
_s2b.loader.exec_module(m2b)

_s2c = importlib.util.spec_from_file_location("m2c", str(W3_SCRIPTS / "02c_fast_exact_tight_grid.py"))
m2c = importlib.util.module_from_spec(_s2c)
_s2c.loader.exec_module(m2c)
m2c.TILES_DIR = TILES_DIR

MAX_WORKERS = 6


def _init_w():
    cv2.setNumThreads(1)


def _ext_w(paper):
    m2c.TILES_DIR = TILES_DIR
    return m2c.extract_or_reuse_paper_tiles(paper)


def _match_w(args):
    return m2c.worker_match_2c(args)


def normalize_blind_paper(rec):
    bid = rec["blind_id"]
    dimgs = []
    for f in rec.get("figs", []):
        dimgs.append({
            "filename": f["filename"],
            "path": f["image_path"],
            "size_bytes": f.get("bytes", 0),
            "fig_id": f.get("fig_id", f["filename"]),
            "fig_label": f.get("fig_label", f["filename"]),
            "caption": f.get("caption", ""),
            "wetlab_keywords": [],
        })
    return {
        "pmcid": bid,  # opaque blind ID M30-001..M30-120
        "is_prior_anchor": False,
        "lab_id": "BLIND",
        "jieqing_grants": [],
        "institution_tier": "BLIND",
        "downloaded_images": dimgs,
    }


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


def render_montage_w(args):
    idx, h, pa, pb, pma, pmb = args
    cid = f"C{idx:03d}"
    outp = EVID_DIR / f"cand_{idx:03d}_{pa['pmcid']}_{h['orientation']}.jpg"
    try:
        m2b.render_2b_montage(cid, h, pa, pb, pma, pmb, outp)
        return idx, str(outp)
    except Exception:
        return idx, ""


def make_sheets(cands, out_dir, prefix):
    out = []
    for i in range(0, len(cands), 4):
        chunk = cands[i : i + 4]
        sh = Image.new("RGB", (1440, 960), (240, 242, 246))
        for j, c in enumerate(chunk):
            mp = c.get("montage_path")
            if not mp or not Path(mp).exists():
                continue
            im = Image.open(mp).convert("RGB")
            im.thumbnail((710, 470), Image.Resampling.LANCZOS)
            sh.paste(im, ((j % 2) * 720 + 5, (j // 2) * 480 + 5))
        outp = out_dir / f"{prefix}_{i//4+1:02d}.jpg"
        for q in (84, 78, 72, 65, 58):
            sh.save(str(outp), format="JPEG", quality=q, optimize=True)
            if outp.stat().st_size <= 238000:
                break
        out.append({"sheet": outp.name, "bytes": outp.stat().st_size, "n": len(chunk)})
    return out


def main():
    t0 = time.time()
    bman = json.loads((BASE / "blind_manifest.json").read_text(encoding="utf-8"))
    papers = [normalize_blind_paper(r) for r in bman if r.get("figs")]
    print(f"[M30 Blind Scan] Loaded {len(papers)} blind papers, {sum(len(p['downloaded_images']) for p in papers)} figs (max_workers={MAX_WORKERS})", flush=True)

    # Phase A: Extract 1px tight-grid atomic tiles + RootSIFT descriptors
    all_tiles = []
    tot_filt = Counter()
    with ProcessPoolExecutor(max_workers=MAX_WORKERS, initializer=_init_w) as ex:
        for res in ex.map(_ext_w, papers):
            all_tiles.extend(res["tiles"])
            tot_filt.update(res.get("filtered", {}))
    all_tiles.sort(key=lambda x: x["panel_id"])
    tmap = {t["panel_id"]: t for t in all_tiles}
    mod_cnt = Counter(t["modality"] for t in all_tiles)
    print(f"[M30 Phase A] Extracted {len(all_tiles)} atomic tiles in {time.time()-t0:.1f}s: {dict(mod_cnt)}", flush=True)

    # Phase B: 100% EXHAUSTIVE intra-paper tile pairs across ALL 120 blind papers
    by_bid = defaultdict(list)
    for idx, t in enumerate(all_tiles):
        by_bid[t["pmcid"]].append(idx)

    intra_pairs = []
    for bid, idxs in by_bid.items():
        for i in range(len(idxs)):
            for j in range(i + 1, len(idxs)):
                intra_pairs.append((idxs[i], idxs[j]))

    print(f"[M30 Phase B] Exhaustive intra-paper pairs = {len(intra_pairs)}", flush=True)
    n_chunks = min(len(intra_pairs), MAX_WORKERS * 8) if intra_pairs else 1
    csz = max(1, (len(intra_pairs) + n_chunks - 1) // n_chunks)
    chunks = [intra_pairs[i : i + csz] for i in range(0, len(intra_pairs), csz)]

    raw_hits = []
    tot_rej = Counter()
    tot_chk = 0
    tm = time.time()
    with ProcessPoolExecutor(max_workers=MAX_WORKERS, initializer=_init_w) as ex:
        futs = [ex.submit(_match_w, (ch, all_tiles)) for ch in chunks]
        done = 0
        for fut in as_completed(futs):
            done += 1
            o = fut.result()
            raw_hits.extend(o["hits"])
            tot_rej.update(o["rejections"])
            tot_chk += o["checked"]
            if done % 8 == 0 or done == len(chunks):
                print(f"  [M30 match] {done}/{len(chunks)} | checked={tot_chk}/{len(intra_pairs)} | raw_hits={len(raw_hits)} | elapsed={time.time()-tm:.1f}s", flush=True)

    (RES_DIR / "m30_raw_hits_ckpt.json").write_text(
        json.dumps({"raw_hits": raw_hits, "tot_rej": dict(tot_rej), "tot_chk": tot_chk}, ensure_ascii=False),
        encoding="utf-8",
    )

    # Bucket & prioritize strictly blinded candidates
    aligned_fluor = []
    buckets = {
        "B_diff_fig": [],
        "C_flipped_rot": [],
        "E_nonaligned_fluor": [],
        "D_samefig_nonfluor": [],
    }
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

    all_priority = []
    for bk in ("B_diff_fig", "C_flipped_rot", "E_nonaligned_fluor", "D_samefig_nonfluor"):
        buckets[bk].sort(key=lambda x: x["score"], reverse=True)
        for h in buckets[bk]:
            h["bucket"] = bk
            all_priority.append(h)

    print(
        f"[M30 Buckets] total_raw={len(raw_hits)}, aligned_fluor_suppressed={len(aligned_fluor)}, "
        + ", ".join(f"{k}={len(v)}" for k, v in buckets.items()),
        flush=True,
    )

    # Render ALL priority candidates (up to 120) so we inspect every real candidate visually!
    bmeta_map = {
        p["pmcid"]: {
            "pmcid": p["pmcid"],
            "year": 0,
            "journal": "BLIND",
            "institution_tier": "BLIND",
            "lab_id": "BLIND",
            "pi_name": "BLIND",
            "is_prior_anchor": False,
        }
        for p in papers
    }
    to_render = all_priority[:120]
    if to_render:
        render_args = [
            (
                i + 1,
                h,
                tmap[h["panel_a_id"]],
                tmap[h["panel_b_id"]],
                bmeta_map[tmap[h["panel_a_id"]]["pmcid"]],
                bmeta_map[tmap[h["panel_b_id"]]["pmcid"]],
            )
            for i, h in enumerate(to_render)
        ]
        with ProcessPoolExecutor(max_workers=MAX_WORKERS, initializer=_init_w) as ex:
            for idx, mp in ex.map(render_montage_w, render_args):
                to_render[idx - 1]["cand_idx"] = idx
                to_render[idx - 1]["montage_path"] = mp
        sheets = make_sheets(to_render, CS_DIR, "m30_blind_cand")
        print(f"[M30 Contact Sheets] Rendered {len(to_render)} montages into {len(sheets)} sheets", flush=True)
    else:
        sheets = []

    out = {
        "papers_scanned": len(papers),
        "total_figures": sum(len(p["downloaded_images"]) for p in papers),
        "total_tiles": len(all_tiles),
        "tile_modalities": dict(mod_cnt),
        "intra_pairs": len(intra_pairs),
        "checked_pairs": tot_chk,
        "raw_hits_total": len(raw_hits),
        "aligned_fluor_suppressed": len(aligned_fluor),
        "bucket_counts": {k: len(v) for k, v in buckets.items()},
        "contact_sheets": sheets,
        "top_candidates": to_render,
        "elapsed_s": round(time.time() - t0, 1),
    }
    (RES_DIR / "m30_blind_scan_results.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"[M30 Blind Scan DONE] elapsed={out['elapsed_s']}s", flush=True)


if __name__ == "__main__":
    main()
