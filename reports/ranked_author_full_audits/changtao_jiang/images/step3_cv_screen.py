#!/usr/bin/env python3
"""Step 3: 2-Stage CV Screening (Dihedral HP-NCC + RootSIFT/RANSAC with HFlip) intra-paper and cross-paper."""
import json
import os
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import cv2
import numpy as np

os.environ["OMP_NUM_THREADS"] = "4"
cv2.setNumThreads(1)

WORKDIR = Path("[REDACTED_HOME]/10T3/ranked_audit_changtao_jiang/images")
PANELS_DIR = WORKDIR / "panels"
MAX_WORKERS = int(os.environ.get("CV_WORKERS", "4"))


def load_panel_gray_and_bgr(p, max_dim=640):
    path = PANELS_DIR / p["pmcid"] / p["panel_file"]
    img = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if img is None:
        return None, None, 1.0
    h, w = img.shape[:2]
    scale = 1.0
    if max(h, w) > max_dim:
        scale = max_dim / float(max(h, w))
        img = cv2.resize(img, (max(1, int(w * scale)), max(1, int(h * scale))), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return img, gray, scale


def highpass_vec(gray, size=24):
    """Create unit-norm high-pass thumbnail vector for brightness-invariant dihedral matching."""
    sm = cv2.resize(gray, (size, size), interpolation=cv2.INTER_AREA).astype(np.float32)
    # Trim 2px outer border to reduce black frame / white margin bias
    inner = sm[2:-2, 2:-2]
    blur = cv2.GaussianBlur(inner, (5, 5), 1.5)
    hp = inner - blur
    v = hp.reshape(-1)
    n = np.linalg.norm(v)
    if n < 1e-5:
        return None
    return v / n


def dihedral_vecs(gray, size=24):
    """Return 8 unit-norm dihedral variants (4 rotations x 2 flips)."""
    out = []
    cur = gray
    for flip in (False, True):
        base = cv2.flip(cur, 1) if flip else cur
        for k in range(4):
            rot = np.rot90(base, k)
            v = highpass_vec(rot, size)
            if v is not None:
                out.append((f"{'HFlip_' if flip else ''}Rot{k*90}", v))
    return out


def rootsift_extract(gray, nfeatures=450):
    sift = cv2.SIFT_create(nfeatures=nfeatures, contrastThreshold=0.03, edgeThreshold=12)
    kp, des = sift.detectAndCompute(gray, None)
    if des is None or len(kp) < 8:
        return None, None
    # Convert to RootSIFT
    des = des.astype(np.float32)
    des /= (des.sum(axis=1, keepdims=True) + 1e-7)
    des = np.sqrt(des)
    pts = np.array([k.pt for k in kp], dtype=np.float32)
    return pts, des


def match_pair_verify(gray_a, pts_a, des_a, gray_b, pts_b, des_b, flipped_label="Orig"):
    """Lowe's ratio test + RANSAC partial affine + Bio-HP-NCC + spatial spread."""
    if des_a is None or des_b is None or len(des_a) < 8 or len(des_b) < 8:
        return None
    # Use BFMatcher L2 (RootSIFT Euclidean == Hellinger)
    bf = cv2.BFMatcher(cv2.NORM_L2)
    matches = bf.knnMatch(des_a, des_b, k=2)
    good = []
    for m_n in matches:
        if len(m_n) < 2:
            continue
        m, n = m_n
        if m.distance < 0.72 * n.distance:
            good.append(m)
    if len(good) < 8:
        return None
    src = np.float32([pts_a[m.queryIdx] for m in good])
    dst = np.float32([pts_b[m.trainIdx] for m in good])
    M, mask = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=4.0, maxIters=1500)
    if M is None or mask is None:
        return None
    inl = mask.ravel().astype(bool)
    n_inl = int(inl.sum())
    if n_inl < 8:
        return None

    # Determinant / scale check
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    det = a * d - b * c
    scale = float(np.sqrt(max(abs(det), 1e-9)))
    if scale < 0.45 or scale > 2.25:
        return None

    # Inlier spatial spread in B
    in_dst = dst[inl]
    hb, wb = gray_b.shape[:2]
    ha, wa = gray_a.shape[:2]
    x_span = (in_dst[:, 0].max() - in_dst[:, 0].min()) / max(wb, 1)
    y_span = (in_dst[:, 1].max() - in_dst[:, 1].min()) / max(hb, 1)
    spread = float(x_span * y_span)
    if spread < 0.03 and n_inl < 20:
        return None

    # Warp A to B and compute Bio-HP-NCC + raw NCC on interior overlap
    warped = cv2.warpAffine(gray_a, M, (wb, hb), flags=cv2.INTER_LINEAR, borderValue=0)
    ones = np.full((ha, wa), 255, dtype=np.uint8)
    wmask = cv2.warpAffine(ones, M, (wb, hb), flags=cv2.INTER_NEAREST, borderValue=0) > 127
    # Exclude 8% border of B
    my = max(2, int(hb * 0.08))
    mx = max(2, int(wb * 0.08))
    inner = np.zeros_like(wmask)
    inner[my:hb - my, mx:wb - mx] = True
    ov = wmask & inner
    ov_px = int(ov.sum())
    min_area = max(1, min(ha * wa, hb * hb))
    ov_frac = float(ov_px) / max(1.0, float(min(ha * wa, hb * wb)))
    if ov_px < 1200:
        return None

    va = warped[ov].astype(np.float32)
    vb = gray_b[ov].astype(np.float32)
    sa = float(np.std(va))
    sb = float(np.std(vb))
    if sa < 3.0 or sb < 3.0:
        return None
    raw_ncc = float(np.corrcoef(va, vb)[0, 1])

    # High-pass NCC
    hp_a = warped.astype(np.float32) - cv2.GaussianBlur(warped.astype(np.float32), (11, 11), 3.0)
    hp_b = gray_b.astype(np.float32) - cv2.GaussianBlur(gray_b.astype(np.float32), (11, 11), 3.0)
    hva = hp_a[ov]
    hvb = hp_b[ov]
    hsa = float(np.std(hva))
    hsb = float(np.std(hvb))
    hp_ncc = float(np.corrcoef(hva, hvb)[0, 1]) if (hsa > 0.5 and hsb > 0.5) else 0.0

    # Angle estimate
    angle = float(np.degrees(np.arctan2(c, a)))

    # Strict quality gate: require strong correlation or very high inliers
    if hp_ncc < 0.45 and raw_ncc < 0.72 and n_inl < 22:
        return None
    # Reject pure blank/flat background matches
    if hp_ncc < 0.25 and raw_ncc < 0.65:
        return None

    return {
        "transform": f"{flipped_label}_rot{angle:.1f}_s{scale:.2f}",
        "inliers": n_inl,
        "good_matches": len(good),
        "raw_ncc": round(raw_ncc, 4),
        "hp_ncc": round(hp_ncc, 4),
        "scale": round(scale, 3),
        "angle_deg": round(angle, 1),
        "overlap_frac": round(ov_frac, 3),
        "inlier_spread": round(spread, 3),
        "matrix": [[round(float(v), 5) for v in row] for row in M],
    }


def extract_panel_features(p):
    """Worker: extract global dihedral vecs + RootSIFT (orig & HFlip) for one panel."""
    _, gray, scale = load_panel_gray_and_bgr(p, max_dim=560)
    if gray is None:
        return None
    # Global orig vec (24x24 -> 20x20 = 400 dims)
    orig_vec = highpass_vec(gray, 24)
    if orig_vec is None:
        return None
    pts_o, des_o = rootsift_extract(gray, nfeatures=380)
    gray_f = cv2.flip(gray, 1)
    pts_f, des_f = rootsift_extract(gray_f, nfeatures=380)
    return {
        "id": p["id"],
        "orig_vec": orig_vec,
        "pts_o": pts_o,
        "des_o": des_o,
        "pts_f": pts_f,
        "des_f": des_f,
        "shape": gray.shape[:2],
        "scale": scale,
    }


def check_intra_paper_batch(args):
    """Worker: run intra-paper RootSIFT+RANSAC verification for a single paper."""
    pmcid, p_list = args
    # Load grays and features
    feats = {}
    grays = {}
    for p in p_list:
        _, gray, _ = load_panel_gray_and_bgr(p, max_dim=560)
        if gray is None:
            continue
        pts_o, des_o = rootsift_extract(gray, nfeatures=420)
        gray_f = cv2.flip(gray, 1)
        pts_f, des_f = rootsift_extract(gray_f, nfeatures=420)
        grays[p["id"]] = (gray, gray_f)
        feats[p["id"]] = (pts_o, des_o, pts_f, des_f)

    hits = []
    ids = [p["id"] for p in p_list if p["id"] in feats]
    by_id = {p["id"]: p for p in p_list}

    for i in range(len(ids)):
        id_a = ids[i]
        pa = by_id[id_a]
        # Skip chart-vs-chart unless identical global thumbnail (handled in global stage)
        ga, ga_f = grays[id_a]
        pts_ao, des_ao, pts_af, des_af = feats[id_a]
        for j in range(i + 1, len(ids)):
            id_b = ids[j]
            pb = by_id[id_b]
            if pa["panel_type"] == "chart_or_other" and pb["panel_type"] == "chart_or_other":
                continue
            gb, _ = grays[id_b]
            pts_bo, des_bo, _, _ = feats[id_b]
            best = None
            m1 = match_pair_verify(ga, pts_ao, des_ao, gb, pts_bo, des_bo, "Orig")
            if m1:
                best = m1
            m2 = match_pair_verify(ga_f, pts_af, des_af, gb, pts_bo, des_bo, "HFlip")
            if m2 and (best is None or (m2["hp_ncc"], m2["inliers"]) > (best["hp_ncc"], best["inliers"])):
                best = m2
            if best:
                hits.append({
                    "scope": "intra_paper",
                    "panel_a": pa,
                    "panel_b": pb,
                    **best,
                    "same_fig": pa["fig_file"] == pb["fig_file"],
                })
    return hits


def main():
    t0 = time.time()
    panels = json.loads((WORKDIR / "panels_index.json").read_text(encoding="utf-8"))
    print(f"Loaded {len(panels)} panels for 2-stage CV screening")

    # Group by paper
    by_paper = defaultdict(list)
    for p in panels:
        by_paper[p["pmcid"]].append(p)

    # ---- STAGE 1: Global Dihedral HP-NCC Matrix (Fast: catches exact/rotated/flipped full panels across ALL papers) ----
    print("[Stage 1] Computing global dihedral high-pass thumbnails...")
    bio_panels = [p for p in panels if p["panel_type"] in ("histology_color", "fluorescence", "western_blot")]
    print(f"  Bio-image panels (histology/IF/WB): {len(bio_panels)} | Chart/other: {len(panels) - len(bio_panels)}")

    # Compute 20x20 HP vectors for ALL panels (for exact dup/dihedral)
    panel_vecs = []
    panel_meta = []
    panel_grays_cache = {}
    for p in panels:
        _, gray, _ = load_panel_gray_and_bgr(p, max_dim=480)
        if gray is None:
            continue
        v = highpass_vec(gray, 24)
        if v is None:
            continue
        panel_vecs.append(v)
        panel_meta.append(p)

    V = np.vstack(panel_vecs).astype(np.float32)  # (N, 400)
    N = len(panel_meta)
    print(f"  Indexed {N} valid thumbnail vectors; running 8-dihedral matrix screening...")

    # Precompute 8 dihedral matrices for query comparisons (only bio panels for rotated cross-paper, all for orig)
    global_cands = {}
    def record_cand(i, j, score, tname):
        a, b = (i, j) if i < j else (j, i)
        key = (a, b)
        if key not in global_cands or score > global_cands[key][0]:
            global_cands[key] = (float(score), tname)

    # Chunked matrix multiply for Orig (all N x N)
    chunk = 512
    for s in range(0, N, chunk):
        Q = V[s:s + chunk]
        S = Q @ V.T
        for ri in range(S.shape[0]):
            gi = s + ri
            row = S[ri]
            # Threshold slightly lower for same paper, higher for cross paper
            idxs = np.where(row >= 0.78)[0]
            for gj in idxs:
                if gj == gi:
                    continue
                same_p = panel_meta[gi]["pmcid"] == panel_meta[gj]["pmcid"]
                thr = 0.78 if same_p else 0.80
                if row[gj] >= thr:
                    record_cand(gi, int(gj), row[gj], "Orig_global")

    # Now dihedral rotated/flipped matrix for bio_panels (histology/IF/WB)
    bio_idx = [i for i, p in enumerate(panel_meta) if p["panel_type"] in ("histology_color", "fluorescence", "western_blot")]
    if bio_idx:
        Vb = V[bio_idx]
        # Reshape each vector back to 20x20 to generate 7 non-identity dihedral transforms cheaply!
        mats = Vb.reshape(-1, 20, 20)
        for flip in (False, True):
            for k in range(4):
                if not flip and k == 0:
                    continue
                tname = f"{'HFlip_' if flip else ''}Rot{k*90}_global"
                M_t = np.array([
                    np.rot90(np.fliplr(m) if flip else m, k).reshape(-1)
                    for m in mats
                ], dtype=np.float32)
                for s in range(0, len(bio_idx), 512):
                    Q = M_t[s:s + 512]
                    S = Q @ Vb.T
                    ii, jj = np.where(S >= 0.80)
                    for r, c in zip(ii, jj):
                        gi = bio_idx[s + int(r)]
                        gj = bio_idx[int(c)]
                        if gi != gj:
                            record_cand(gi, gj, S[r, c], tname)

    print(f"  Global dihedral pre-screen found {len(global_cands)} candidate pairs in {time.time()-t0:.1f}s")

    # Verify top global candidates with exact pixel-level RootSIFT / aligned HP-NCC
    t1 = time.time()
    cross_hits = []
    intra_global_hits = []
    # Sort global candidates by score desc and verify up to top 2500
    sorted_gc = sorted(global_cands.items(), key=lambda kv: -kv[1][0])[:2500]
    for (i, j), (gscore, tname) in sorted_gc:
        pa, pb = panel_meta[i], panel_meta[j]
        same_paper = (pa["pmcid"] == pb["pmcid"])
        # Load grays
        if pa["id"] not in panel_grays_cache:
            _, ga, _ = load_panel_gray_and_bgr(pa, max_dim=560)
            panel_grays_cache[pa["id"]] = ga
        if pb["id"] not in panel_grays_cache:
            _, gb, _ = load_panel_gray_and_bgr(pb, max_dim=560)
            panel_grays_cache[pb["id"]] = gb
        ga = panel_grays_cache[pa["id"]]
        gb = panel_grays_cache[pb["id"]]
        if ga is None or gb is None:
            continue

        # Also check exact resized correlation for the matching dihedral transform
        flip = tname.startswith("HFlip_")
        k_rot = 0
        for kr in (90, 180, 270):
            if f"Rot{kr}" in tname:
                k_rot = kr // 90
        ga_t = np.rot90(cv2.flip(ga, 1) if flip else ga, k_rot)
        # Resize ga_t to gb shape and check raw + HP NCC
        hb, wb = gb.shape[:2]
        ga_r = cv2.resize(ga_t, (wb, hb), interpolation=cv2.INTER_LINEAR)
        my, mx = max(2, int(hb * 0.08)), max(2, int(wb * 0.08))
        va = ga_r[my:hb - my, mx:wb - mx].astype(np.float32)
        vb = gb[my:hb - my, mx:wb - mx].astype(np.float32)
        if va.size < 400 or np.std(va) < 3 or np.std(vb) < 3:
            continue
        raw_ncc = float(np.corrcoef(va.ravel(), vb.ravel())[0, 1])
        hpa = va - cv2.GaussianBlur(va, (11, 11), 3.0)
        hpb = vb - cv2.GaussianBlur(vb, (11, 11), 3.0)
        hp_ncc = float(np.corrcoef(hpa.ravel(), hpb.ravel())[0, 1]) if (np.std(hpa) > 0.5 and np.std(hpb) > 0.5) else 0.0

        # Skip pure bar-chart template false positives with low hp_ncc
        if pa["panel_type"] == "chart_or_other" and pb["panel_type"] == "chart_or_other":
            if hp_ncc < 0.88 and raw_ncc < 0.94:
                continue
        if hp_ncc < 0.52 and raw_ncc < 0.80:
            continue

        rec = {
            "scope": "intra_paper" if same_paper else "cross_paper",
            "method": "global_dihedral",
            "panel_a": pa,
            "panel_b": pb,
            "transform": tname,
            "global_score": round(gscore, 4),
            "inliers": 0,
            "raw_ncc": round(raw_ncc, 4),
            "hp_ncc": round(hp_ncc, 4),
            "same_fig": pa["fig_file"] == pb["fig_file"],
        }
        if same_paper:
            intra_global_hits.append(rec)
        else:
            cross_hits.append(rec)
    print(f"  Global verification done in {time.time()-t1:.1f}s: cross={len(cross_hits)}, intra_global={len(intra_global_hits)}")

    # ---- STAGE 2: Exhaustive Intra-Paper RootSIFT + RANSAC (catches partial overlaps, crops, shifts, flips) ----
    t2 = time.time()
    print(f"[Stage 2] Running intra-paper RootSIFT+RANSAC across {len(by_paper)} papers (workers={MAX_WORKERS})...")
    intra_sift_hits = []
    tasks = [(pmcid, plist) for pmcid, plist in by_paper.items() if len(plist) >= 2]
    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = {ex.submit(check_intra_paper_batch, t): t[0] for t in tasks}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                hits = fut.result()
                for h in hits:
                    h["method"] = "rootsift_ransac"
                intra_sift_hits.extend(hits)
            except Exception:
                continue
            if i % 15 == 0 or i == len(tasks):
                print(f"  [{i}/{len(tasks)}] intra_sift_hits={len(intra_sift_hits)}")
    print(f"  Stage 2 done in {time.time()-t2:.1f}s")

    # ---- STAGE 3: Cross-Paper Partial-Overlap RootSIFT Screening on Histology/IF/WB via Binary LSH ----
    # Fast cross-paper partial-crop detector: extract top 120 RootSIFT descriptors per bio panel,
    # project to 32-bit random hyperplane hash to find pairs sharing >= 6 exact buckets, then verify with RANSAC!
    t3 = time.time()
    print("[Stage 3] Cross-paper partial-overlap RootSIFT LSH screening (histology/IF/WB)...")
    bio_list = [p for p in panels if p["panel_type"] in ("histology_color", "fluorescence", "western_blot")]
    rng = np.random.default_rng(42)
    proj = rng.standard_normal((128, 22)).astype(np.float32)

    buckets = defaultdict(list)
    bio_des = {}
    bio_by_id = {}
    for p in bio_list:
        _, gray, _ = load_panel_gray_and_bgr(p, max_dim=480)
        if gray is None:
            continue
        pts_o, des_o = rootsift_extract(gray, nfeatures=140)
        if des_o is None:
            continue
        # Only index strong descriptors (first 120 from SIFT response order)
        des_idx = des_o[:120]
        bits = (des_idx @ proj) > 0
        # Pack into uint32 keys
        weights = (1 << np.arange(22, dtype=np.uint32))
        keys = bits.dot(weights)
        pid = p["id"]
        bio_by_id[pid] = p
        bio_des[pid] = (pts_o, des_o)
        for k in np.unique(keys):
            buckets[int(k)].append(pid)

    pair_votes = defaultdict(int)
    for k, pids in buckets.items():
        if len(pids) < 2 or len(pids) > 35:  # skip noisy ubiquitous visual words
            continue
        for i in range(len(pids)):
            pa = bio_by_id[pids[i]]
            for j in range(i + 1, len(pids)):
                pb = bio_by_id[pids[j]]
                if pa["pmcid"] == pb["pmcid"]:
                    continue
                key = (pids[i], pids[j]) if pids[i] < pids[j] else (pids[j], pids[i])
                pair_votes[key] += 1

    top_lsh = sorted(((v, k) for k, v in pair_votes.items() if v >= 4), reverse=True)[:1200]
    print(f"  LSH cross-paper pairs to RANSAC-verify: {len(top_lsh)}")
    cross_sift_hits = []
    for votes, (ida, idb) in top_lsh:
        pa, pb = bio_by_id[ida], bio_by_id[idb]
        _, ga, _ = load_panel_gray_and_bgr(pa, max_dim=560)
        _, gb, _ = load_panel_gray_and_bgr(pb, max_dim=560)
        if ga is None or gb is None:
            continue
        pts_ao, des_ao = bio_des[ida]
        pts_bo, des_bo = bio_des[idb]
        m = match_pair_verify(ga, pts_ao, des_ao, gb, pts_bo, des_bo, "Orig")
        if m:
            cross_sift_hits.append({
                "scope": "cross_paper",
                "method": "rootsift_lsh_ransac",
                "lsh_votes": votes,
                "panel_a": pa,
                "panel_b": pb,
                **m,
                "same_fig": False,
            })
        else:
            # Try HFlip
            gaf = cv2.flip(ga, 1)
            pts_af, des_af = rootsift_extract(gaf, nfeatures=300)
            m2 = match_pair_verify(gaf, pts_af, des_af, gb, pts_bo, des_bo, "HFlip")
            if m2:
                cross_sift_hits.append({
                    "scope": "cross_paper",
                    "method": "rootsift_lsh_ransac",
                    "lsh_votes": votes,
                    "panel_a": pa,
                    "panel_b": pb,
                    **m2,
                    "same_fig": False,
                })
    print(f"  Stage 3 done in {time.time()-t3:.1f}s: cross_sift_hits={len(cross_sift_hits)}")

    # Deduplicate pairs, keep highest-scoring hit per (id_a, id_b)
    def dedup(hits):
        best = {}
        for h in hits:
            ida, idb = h["panel_a"]["id"], h["panel_b"]["id"]
            key = (ida, idb) if ida < idb else (idb, ida)
            score = (h.get("hp_ncc", 0) * 1.5 + h.get("raw_ncc", 0) * 0.5 + min(h.get("inliers", 0), 60) * 0.01)
            if key not in best or score > best[key][0]:
                best[key] = (score, h)
        out = [v[1] for v in sorted(best.values(), key=lambda x: -x[0])]
        return out

    all_intra = dedup(intra_sift_hits + intra_global_hits)
    all_cross = dedup(cross_sift_hits + cross_hits)

    # Separate suspicious cross-figure / non-IF-same-row from likely same-figure fluorescence single-channel vs merge
    def priority_rank(h):
        pa, pb = h["panel_a"], h["panel_b"]
        is_bio = int(pa["panel_type"] != "chart_or_other" or pb["panel_type"] != "chart_or_other")
        diff_fig = int(not h.get("same_fig", False))
        # Downrank same-figure identical-size fluorescence/chart slightly (often single-channel vs Merge)
        not_same_if = int(not (h.get("same_fig") and pa["panel_type"] == "fluorescence" and pb["panel_type"] == "fluorescence"))
        return (is_bio, not_same_if, diff_fig, round(h.get("hp_ncc", 0) + min(h.get("inliers", 0), 50) * 0.012, 3))

    all_intra.sort(key=priority_rank, reverse=True)
    all_cross.sort(key=priority_rank, reverse=True)

    # Save compact candidate records (strip huge captions)
    def slim(h):
        def sp(p):
            return {
                "id": p["id"], "pmcid": p["pmcid"], "pmid": p["pmid"], "doi": p["doi"],
                "year": p["year"], "journal": p["journal"], "author_role": p["author_role"],
                "has_notice": p["has_notice"], "fig_file": p["fig_file"], "fig_label": p.get("fig_label", ""),
                "panel_file": p["panel_file"], "panel_type": p["panel_type"],
                "orig_bbox": p["orig_bbox"], "orig_size": p["orig_size"], "w": p["w"], "h": p["h"],
            }
        return {k: (sp(v) if k in ("panel_a", "panel_b") else v) for k, v in h.items()}

    out = {
        "total_panels_screened": len(panels),
        "bio_panels_screened": len(bio_panels),
        "intra_paper_hits_total": len(all_intra),
        "cross_paper_hits_total": len(all_cross),
        "runtime_sec": round(time.time() - t0, 1),
        "intra_paper_top": [slim(h) for h in all_intra[:120]],
        "cross_paper_top": [slim(h) for h in all_cross[:120]],
    }
    (WORKDIR / "cv_candidates.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        "total_panels_screened": out["total_panels_screened"],
        "bio_panels_screened": out["bio_panels_screened"],
        "intra_paper_hits_total": out["intra_paper_hits_total"],
        "cross_paper_hits_total": out["cross_paper_hits_total"],
        "runtime_sec": out["runtime_sec"],
    }, indent=2))


if __name__ == "__main__":
    main()
