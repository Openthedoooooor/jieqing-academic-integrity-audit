"""Intra-panel forensic detectors:
(a) Western blot vertical/horizontal Cut/Sharp-Transition Detection (CSTD) + false-color stretch
(b) GPU DINOv2 dense patch self-similarity intra-image Copy-Move detector
(c) Error Level Analysis (ELA) & Local Noise Inconsistency (LNI) heatmap helpers.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from .geometric_matcher import is_likely_facs_plot
from .gpu_embed_search import DINOv2GPUExtractor, apply_dihedral_np
from .runtime_config import apply_env_guardrails, clear_cuda_cache

apply_env_guardrails()

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402


def _pearson_ncc(a: np.ndarray, b: np.ndarray) -> float:
    if a.size < 16 or b.size < 16:
        return 0.0
    af = a.astype(np.float64)
    bf = b.astype(np.float64)
    ac = af - af.mean()
    bc = bf - bf.mean()
    denom = float(np.sqrt(np.sum(ac * ac) * np.sum(bc * bc)))
    if denom < 1e-8:
        return 0.0
    return float(np.clip(np.sum(ac * bc) / denom, -1.0, 1.0))


def _highpass(gray: np.ndarray, sigma: float = 2.0) -> np.ndarray:
    g = gray.astype(np.float32)
    return g - cv2.GaussianBlur(g, (0, 0), sigmaX=sigma, sigmaY=sigma)


@dataclass
class SpliceSeam:
    """Detected vertical or horizontal sharp splice discontinuity (CSTD)."""

    axis: str  # "vertical" (column x) | "horizontal" (row y)
    position: int
    gradient_zscore: float
    sharpness_ratio: float
    mean_step: float
    sign_consistency: float
    noise_var_ratio: float
    bg_support_frac: float
    tier: str  # "L1" | "L2"


@dataclass
class CopyMoveRegionPair:
    """Detected intra-image copy-move cloned region pair."""

    src_bbox: List[int]  # [x0, y0, x1, y1]
    dst_bbox: List[int]  # [x0, y0, x1, y1]
    orientation: str  # "orig" | "hflip" | "vflip" | "rot180"
    dino_patch_sim: float
    cluster_patches: int
    pixel_ncc: float
    highpass_ncc: float
    tier: str  # "L1" | "L2"


@dataclass
class IntraPanelAnalysisResult:
    """Combined intra-panel forensic output for a single image."""

    splices: List[SpliceSeam] = field(default_factory=list)
    copy_moves: List[CopyMoveRegionPair] = field(default_factory=list)
    ela_metrics: Dict[str, float] = field(default_factory=dict)
    lni_metrics: Dict[str, float] = field(default_factory=dict)
    # Diagnostic visual arrays (RGB uint8) created on demand
    falsecolor_contrast_rgb: Optional[np.ndarray] = None
    selfsim_heatmap_rgb: Optional[np.ndarray] = None
    ela_heatmap_rgb: Optional[np.ndarray] = None
    lni_heatmap_rgb: Optional[np.ndarray] = None


def generate_contrast_falsecolor(img_rgb: np.ndarray) -> np.ndarray:
    """Generate extreme contrast-stretched false-color visualization for Western blot audit.

    Amplifies subtle background discontinuities, pasted rectangular patches, and erased bands.
    """
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY) if img_rgb.ndim == 3 else img_rgb.copy()
    # Combine CLAHE + background-centered extreme linear stretch
    clahe = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(8, 8))
    cl = clahe.apply(gray).astype(np.float32)

    med = float(np.median(gray))
    mad = max(float(np.median(np.abs(gray.astype(np.float32) - med))), 2.0)
    bg_amp = np.clip(128.0 + (gray.astype(np.float32) - med) * (36.0 / mad), 0.0, 255.0)

    blended = np.clip(0.45 * cl + 0.55 * bg_amp, 0.0, 255.0).astype(np.uint8)
    bgr_fc = cv2.applyColorMap(blended, cv2.COLORMAP_TURBO)
    return cv2.cvtColor(bgr_fc, cv2.COLOR_BGR2RGB)


def _detect_axis_splices(
    gray: np.ndarray,
    axis: str = "vertical",
    min_margin_frac: float = 0.10,
    nms_radius: int = 12,
) -> List[SpliceSeam]:
    """Detect sharp full-span vertical (axis='vertical') or horizontal (axis='horizontal') seams."""
    work = gray if axis == "vertical" else gray.T
    h, w = work.shape
    if h < 48 or w < 64:
        return []
    # Skip predominantly pure-white chart/diagram/table canvases (real WB membranes are soft gray < 245)
    if float(np.mean(work >= 249)) >= 0.52:
        return []

    g = work.astype(np.float32)
    # Column-to-column step D[y, x] = g[y, x+1] - g[y, x]
    diff = g[:, 1:] - g[:, :-1]  # (H, W-1)
    abs_diff = np.abs(diff)
    n_cols = diff.shape[1]

    # Identify background pixels (exclude dark protein bands or bright localized spots)
    global_med = float(np.median(g))
    global_mad = max(1.4826 * float(np.median(np.abs(g - global_med))), 2.5)
    is_bg = np.abs(g - global_med) <= (2.8 * global_mad + 10.0)
    bg_pair = is_bg[:, 1:] & is_bg[:, :-1]

    # High-pass noise residual for noise variance step across candidate seam
    hp = g - cv2.GaussianBlur(g, (5, 5), sigmaX=1.0, sigmaY=1.0)

    col_abs_mean = abs_diff.mean(axis=0)
    col_abs_med = np.median(abs_diff, axis=0)

    margin = max(14, int(round(w * min_margin_frac)))
    strip_w = min(14, max(8, w // 24))
    candidates: List[SpliceSeam] = []

    for x in range(margin, n_cols - margin):
        # Local flanking neighborhood (exclude immediate +-2 px around x)
        l0, l1 = max(2, x - 18), max(2, x - 3)
        r0, r1 = min(n_cols - 2, x + 4), min(n_cols - 2, x + 19)
        neigh_abs = np.concatenate([col_abs_mean[l0:l1], col_abs_mean[r0:r1]])
        if neigh_abs.size < 6:
            continue

        loc_med = float(np.median(neigh_abs))
        loc_mad = max(1.4826 * float(np.median(np.abs(neigh_abs - loc_med))), 0.12)
        grad_z = (float(col_abs_mean[x]) - loc_med) / loc_mad

        # Peak sharpness: a true splice is a 1-2 px jump, not a wide smooth band slope
        flank2 = 0.5 * (float(col_abs_mean[x - 2]) + float(col_abs_mean[x + 2]))
        sharpness = float(col_abs_mean[x]) / max(flank2, 0.15)

        if grad_z < 4.5 or sharpness < 1.55:
            continue

        # Anti-drawn-line check: a thin dark/bright line has equal opposite jumps at x-1 / x+1
        # Check sustained mean intensity difference between flanking strips [x-strip:x] vs [x+1:x+1+strip]
        sl0 = max(0, x - strip_w + 1)
        sr1 = min(w, x + 1 + strip_w)
        left_strip = g[:, sl0 : x + 1]
        right_strip = g[:, x + 1 : sr1]

        bg_rows = bg_pair[:, x]
        bg_frac = float(bg_rows.mean())

        # Compute step across background rows when sufficient background exists, else all rows
        eval_rows = bg_rows if bg_frac >= 0.30 else np.ones(h, dtype=bool)
        d_col = diff[eval_rows, x]
        pos_frac = float(np.mean(d_col > 0.5))
        neg_frac = float(np.mean(d_col < -0.5))
        sign_cons = max(pos_frac, neg_frac)

        left_bg_med = float(np.median(left_strip[eval_rows]))
        right_bg_med = float(np.median(right_strip[eval_rows]))
        sustained_mean_step = abs(right_bg_med - left_bg_med)

        # Reject white layout divider / panel frame transitions where either side is pure white page canvas
        left_p75 = float(np.percentile(left_strip[eval_rows], 75))
        right_p75 = float(np.percentile(right_strip[eval_rows], 75))
        if left_bg_med >= 246.0 or right_bg_med >= 246.0 or left_p75 >= 248.0 or right_p75 >= 248.0:
            continue
        # Reject pure-black border/divider strips inside multi-panel dark microscopy composites
        if left_bg_med <= 4.0 and right_bg_med <= 4.0:
            continue
        # Reject drawn straight dark rectangular frame borders (e.g. black 1-2px box around a WB panel)
        seam_band_col_means = g[eval_rows, max(0, x - 2) : min(w, x + 4)].mean(axis=0)
        if max(left_bg_med, right_bg_med) >= 150.0 and float(np.min(seam_band_col_means)) < 110.0:
            continue
        # Reject thin bright white divider lines (e.g., 2-4px white gutter separating 2x2 dark microscopy panels)
        if min(left_bg_med, right_bg_med) <= 185.0 and float(np.max(seam_band_col_means)) >= 230.0:
            continue

        # Reject 1-2px thin drawn axis/border line where flanking strips have same level & dipole cancels
        col_signed = float(np.median(diff[eval_rows, x]))
        prev_signed = float(np.median(diff[eval_rows, x - 1]))
        next_signed = float(np.median(diff[eval_rows, x + 1]))
        is_thin_dipole = (
            sustained_mean_step < 2.2
            and abs(col_signed) > 6.0
            and (
                (col_signed * prev_signed < -15.0)
                or (col_signed * next_signed < -15.0)
            )
        )
        if is_thin_dipole:
            continue

        # Check local noise variance step across the seam (in background rows)
        hp_l = hp[eval_rows, sl0 : x + 1]
        hp_r = hp[eval_rows, x + 1 : sr1]
        std_l = float(np.std(hp_l))
        std_r = float(np.std(hp_r))
        noise_ratio = max(std_l, std_r) / max(min(std_l, std_r), 0.25)

        # Verify vertical persistence: a real splice persists across most rows, not 1 small blob
        row_neigh_med = np.median(
            np.concatenate([abs_diff[:, l0:l1], abs_diff[:, r0:r1]], axis=1), axis=1
        )
        row_support = float(np.mean(abs_diff[:, x] > (row_neigh_med * 1.45 + 1.2)))

        # Require genuine sustained step OR clear noise variance discontinuity + vertical persistence
        has_level_step = (sustained_mean_step >= 4.0) and (sign_cons >= 0.62) and (row_support >= 0.45)
        has_noise_step = (noise_ratio >= 1.45) and (grad_z >= 5.5) and (row_support >= 0.40)
        has_extreme_cut = (grad_z >= 9.0) and (sharpness >= 2.2) and (row_support >= 0.58) and (
            float(col_abs_med[x]) >= 3.5
        )

        if not (has_level_step or has_noise_step or has_extreme_cut):
            continue

        # Assign L1 vs L2 tier
        if (
            (grad_z >= 7.5 and sharpness >= 1.9 and has_level_step and (noise_ratio >= 1.30 or sustained_mean_step >= 7.0))
            or (grad_z >= 10.0 and sharpness >= 2.4 and row_support >= 0.60 and sustained_mean_step >= 5.0)
        ):
            tier = "L1"
        else:
            tier = "L2"

        candidates.append(
            SpliceSeam(
                axis=axis,
                position=int(x),
                gradient_zscore=round(grad_z, 3),
                sharpness_ratio=round(sharpness, 3),
                mean_step=round(sustained_mean_step, 3),
                sign_consistency=round(sign_cons, 4),
                noise_var_ratio=round(noise_ratio, 3),
                bg_support_frac=round(row_support, 4),
                tier=tier,
            )
        )

    # Non-maximum suppression within +-nms_radius pixels
    candidates.sort(key=lambda s: (1 if s.tier == "L1" else 0, s.gradient_zscore * s.sharpness_ratio), reverse=True)
    kept: List[SpliceSeam] = []
    for cand in candidates:
        if all(abs(cand.position - k.position) > nms_radius for k in kept):
            kept.append(cand)
    return kept


def _is_digital_graphic_or_heatmap(img_rgb: np.ndarray) -> bool:
    """Detect digitally rendered heatmaps, charts, and flat vector cartoons (zero sensor grain)."""
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY) if img_rgb.ndim == 3 else img_rgb
    gx = np.abs(cv2.Sobel(gray.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3))
    gy = np.abs(cv2.Sobel(gray.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3))
    flat_frac = float(np.mean((gx + gy) < 3.0))
    if flat_frac >= 0.72:
        return True
    # Check 2nd-order SRM noise floor: real micrographs/WBs always have sensor/film grain (>0.15)
    srm_k = np.array([[-1.0, 2.0, -1.0], [2.0, -4.0, 2.0], [-1.0, 2.0, -1.0]], dtype=np.float32) / 4.0
    resid = np.abs(cv2.filter2D(gray.astype(np.float32), cv2.CV_32F, srm_k))
    med_noise = float(np.median(resid))
    if med_noise < 0.12 and flat_frac >= 0.45:
        return True
    # Colorful grid heatmaps (solid colored cells with sharp black gridlines)
    if img_rgb.ndim == 3:
        hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)
        mean_sat = float(np.mean(hsv[:, :, 1]))
        if mean_sat >= 42.0 and flat_frac >= 0.52 and med_noise < 0.25:
            return True
    return False


def detect_western_blot_splices(img_rgb: np.ndarray) -> List[SpliceSeam]:
    """Run vertical & horizontal CSTD splice discontinuity detection (gel/blot images only)."""
    if is_likely_facs_plot(img_rgb) or _is_digital_graphic_or_heatmap(img_rgb):
        return []
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY) if img_rgb.ndim == 3 else img_rgb
    # CSTD targets bright/mid-tone grayscale Western blots / gels; skip dark fluorescence images
    # (which frequently contain intentional dashed inset boxes) and highly colorful heatmaps/plots.
    if float(np.median(gray)) < 85.0:
        return []
    if img_rgb.ndim == 3:
        hsv = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2HSV)
        if float(np.mean(hsv[:, :, 1])) > 32.0:
            return []
    v_seams = _detect_axis_splices(gray, axis="vertical")
    h_seams = _detect_axis_splices(gray, axis="horizontal")
    return v_seams + h_seams


def compute_ela_map(
    img_rgb: np.ndarray,
    jpeg_quality: int = 92,
    block_size: int = 16,
) -> Tuple[Dict[str, float], np.ndarray]:
    """Compute Error Level Analysis (ELA) metrics and false-color heatmap (RGB uint8)."""
    bgr = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)
    ok, enc = cv2.imencode(".jpg", bgr, [int(cv2.IMWRITE_JPEG_QUALITY), int(jpeg_quality)])
    if not ok:
        h, w = img_rgb.shape[:2]
        return {"ela_mean": 0.0, "ela_max_z": 0.0, "ela_high_frac": 0.0}, np.zeros((h, w, 3), dtype=np.uint8)

    recomp = cv2.imdecode(enc, cv2.IMREAD_COLOR)
    diff = np.abs(bgr.astype(np.float32) - recomp.astype(np.float32)).mean(axis=2)

    h, w = diff.shape
    bh = max(1, h // block_size)
    bw = max(1, w // block_size)
    block_map = cv2.resize(diff, (bw, bh), interpolation=cv2.INTER_AREA)

    med = float(np.median(block_map))
    mad = max(1.4826 * float(np.median(np.abs(block_map - med))), 0.25)
    z_map = (block_map - med) / mad

    max_z = float(np.max(z_map))
    high_frac = float(np.mean(z_map > 4.5))

    # Enhanced visualization heatmap
    scale = max(float(np.percentile(diff, 99.5)), 5.0)
    norm_u8 = np.clip((diff / scale) * 255.0, 0, 255).astype(np.uint8)
    heat_bgr = cv2.applyColorMap(norm_u8, cv2.COLORMAP_INFERNO)
    heat_rgb = cv2.cvtColor(heat_bgr, cv2.COLOR_BGR2RGB)

    return {
        "ela_mean": round(float(diff.mean()), 4),
        "ela_max_z": round(max_z, 3),
        "ela_high_frac": round(high_frac, 4),
    }, heat_rgb


def compute_local_noise_inconsistency(
    img_rgb: np.ndarray,
    window: int = 17,
) -> Tuple[Dict[str, float], np.ndarray]:
    """Estimate local high-frequency noise inconsistency heatmap (lightweight SRM residual)."""
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    # 2nd-order SRM-style residual suppresses linear shading while isolating sensor/film noise
    srm_kernel = np.array(
        [[-1.0, 2.0, -1.0], [2.0, -4.0, 2.0], [-1.0, 2.0, -1.0]],
        dtype=np.float32,
    ) / 4.0
    resid = cv2.filter2D(gray, cv2.CV_32F, srm_kernel)

    # Down-weight strong structural edges so real biological borders aren't mistaken for noise jumps
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    grad_mag = np.sqrt(gx * gx + gy * gy)
    edge_thresh = float(np.percentile(grad_mag, 80.0)) + 10.0
    non_edge = (grad_mag <= edge_thresh).astype(np.float32)

    k = max(9, int(window) | 1)
    num = cv2.GaussianBlur(np.abs(resid) * non_edge, (k, k), sigmaX=k / 3.0)
    den = cv2.GaussianBlur(non_edge, (k, k), sigmaX=k / 3.0) + 1e-4
    noise_map = num / den

    med = float(np.median(noise_map))
    mad = max(1.4826 * float(np.median(np.abs(noise_map - med))), 0.15)
    z_map = np.abs(noise_map - med) / mad

    p99 = float(np.percentile(z_map, 99.0))
    high_frac = float(np.mean(z_map > 4.0))

    vis = np.clip((z_map / max(p99, 4.0)) * 255.0, 0, 255).astype(np.uint8)
    heat_bgr = cv2.applyColorMap(vis, cv2.COLORMAP_TURBO)
    heat_rgb = cv2.cvtColor(heat_bgr, cv2.COLOR_BGR2RGB)

    return {
        "lni_median_noise": round(med, 4),
        "lni_p99_z": round(p99, 3),
        "lni_high_frac": round(high_frac, 4),
    }, heat_rgb


def _box_iou(a: List[int], b: List[int]) -> float:
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0, ix1 - ix0) * max(0, iy1 - iy0)
    if inter <= 0:
        return 0.0
    area_a = max(1, (a[2] - a[0]) * (a[3] - a[1]))
    area_b = max(1, (b[2] - b[0]) * (b[3] - b[1]))
    return inter / float(area_a + area_b - inter)


class GPUCopyMoveDetector:
    """GPU DINOv2 dense patch self-similarity intra-image Copy-Move detector with pixel verification."""

    def __init__(
        self,
        extractor: DINOv2GPUExtractor,
        dense_size: int = 448,
        min_grid_dist: int = 3,
        patch_sim_thresh: float = 0.84,
        min_cluster_patches: int = 3,
    ) -> None:
        self.extractor = extractor
        self.dense_size = int(dense_size)
        self.min_grid_dist = max(2, int(min_grid_dist))
        self.patch_sim_thresh = float(patch_sim_thresh)
        self.min_cluster_patches = max(2, int(min_cluster_patches))

    def _refine_and_verify_clone_pair(
        self,
        gray_orig: np.ndarray,
        hp_orig: np.ndarray,
        fine_hp_orig: np.ndarray,
        src_box: List[int],
        dst_box: List[int],
        dino_sim: float,
        n_patches: int,
    ) -> Optional[CopyMoveRegionPair]:
        """Pixel-level alignment, region expansion, & fine-grain NCC verification of a candidate clone."""
        h, w = gray_orig.shape
        sx0, sy0, sx1, sy1 = src_box
        dx0, dy0, dx1, dy1 = dst_box

        # Expand tiny tight DINOv2 boxes slightly to capture full band/cell neighborhood if available
        bw = max(28, min(sx1 - sx0, dx1 - dx0))
        bh = max(28, min(sy1 - sy0, dy1 - dy0))
        cx_s0, cy_s0 = (sx0 + sx1) // 2, (sy0 + sy1) // 2
        cx_d0, cy_d0 = (dx0 + dx1) // 2, (dy0 + dy1) // 2
        sx0 = max(0, min(w - bw, cx_s0 - bw // 2))
        sy0 = max(0, min(h - bh, cy_s0 - bh // 2))
        sx1, sy1 = min(w, sx0 + bw), min(h, sy0 + bh)
        dx0 = max(0, min(w - bw, cx_d0 - bw // 2))
        dy0 = max(0, min(h - bh, cy_d0 - bh // 2))

        bw, bh = sx1 - sx0, sy1 - sy0
        if bw < 26 or bh < 26 or (bw * bh) < 780:
            return None

        src_crop = gray_orig[sy0:sy1, sx0:sx1]
        src_hp = hp_orig[sy0:sy1, sx0:sx1]
        src_fine = fine_hp_orig[sy0:sy1, sx0:sx1]

        # Reject uniform/low-texture patches AND 1D straight frame-border lines (e.g., black box borders
        # around Western blot panels, which have huge vertical gradient but near-zero horizontal gradient!)
        if float(np.std(src_crop)) < 8.0 or float(np.std(src_hp)) < 1.5 or float(np.std(src_fine)) < 0.8:
            return None
        gx_s = cv2.Sobel(src_crop.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3)
        gy_s = cv2.Sobel(src_crop.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3)
        ex, ey = float(np.mean(np.abs(gx_s))), float(np.mean(np.abs(gy_s)))
        isotropy = min(ex, ey) / max(ex, ey, 1e-4)
        if isotropy < 0.22:
            return None
        # Reject patches sitting right on a pure-white outer page margin or straddling an internal white
        # gutter divider line (e.g., 2-4px white crosshairs separating stacked WBs or 2x2 IF sub-panels)
        if float(np.mean(src_crop >= 247)) >= 0.45:
            return None
        if float(np.max(src_crop.mean(axis=1))) >= 242.0 or float(np.max(src_crop.mean(axis=0))) >= 242.0:
            return None

        # Search in a padded window around dst_box to lock exact pixel alignment
        pad = max(16, int(round(0.32 * max(bw, bh))))
        wx0 = max(0, dx0 - pad)
        wy0 = max(0, dy0 - pad)
        wx1 = min(w, dx0 + bw + pad)
        wy1 = min(h, dy0 + bh + pad)
        if (wx1 - wx0) < bw or (wy1 - wy0) < bh:
            return None

        search_win = gray_orig[wy0:wy1, wx0:wx1]

        best_pair: Optional[CopyMoveRegionPair] = None
        best_score = -1.0

        # Test direct translation first, plus flipped/180-rotated band/cell clones (with stricter gates)
        for ori in ("orig", "hflip", "vflip", "rot180"):
            tpl = apply_dihedral_np(src_crop, ori)
            tpl_hp = apply_dihedral_np(src_hp, ori)
            tpl_fine = apply_dihedral_np(src_fine, ori)
            if tpl.shape[0] > search_win.shape[0] or tpl.shape[1] > search_win.shape[1]:
                continue

            res = cv2.matchTemplate(search_win.astype(np.float32), tpl.astype(np.float32), cv2.TM_CCOEFF_NORMED)
            _, max_val, _, max_loc = cv2.minMaxLoc(res)
            if max_val < 0.88:
                continue

            rx0 = wx0 + int(max_loc[0])
            ry0 = wy0 + int(max_loc[1])
            rx1 = rx0 + bw
            ry1 = ry0 + bh

            # For direct translation ('orig'), grow box outward while pixel + fine-grain NCC stays very high
            cur_sx0, cur_sy0, cur_sx1, cur_sy1 = sx0, sy0, sx1, sy1
            cur_rx0, cur_ry0, cur_rx1, cur_ry1 = rx0, ry0, rx1, ry1
            if ori == "orig":
                shift_x = rx0 - sx0
                shift_y = ry0 - sy0
                for step in (12, 8, 4):
                    for d_l, d_t, d_r, d_b in (
                        (-step, 0, 0, 0),
                        (0, 0, step, 0),
                        (0, -step, 0, 0),
                        (0, 0, 0, step),
                    ):
                        nsx0, nsy0 = cur_sx0 + d_l, cur_sy0 + d_t
                        nsx1, nsy1 = cur_sx1 + d_r, cur_sy1 + d_b
                        nrx0, nry0 = nsx0 + shift_x, nsy0 + shift_y
                        nrx1, nry1 = nsx1 + shift_x, nsy1 + shift_y
                        if nsx0 < 0 or nsy0 < 0 or nsx1 > w or nsy1 > h:
                            continue
                        if nrx0 < 0 or nry0 < 0 or nrx1 > w or nry1 > h:
                            continue
                        if _box_iou([nsx0, nsy0, nsx1, nsy1], [nrx0, nry0, nrx1, nry1]) > 0.02:
                            continue
                        # Verify newly added strip itself correlates strongly (prevents growing into background)
                        c_s = gray_orig[nsy0:nsy1, nsx0:nsx1]
                        c_d = gray_orig[nry0:nry1, nrx0:nrx1]
                        f_s = fine_hp_orig[nsy0:nsy1, nsx0:nsx1]
                        f_d = fine_hp_orig[nry0:nry1, nrx0:nrx1]
                        if _pearson_ncc(c_s, c_d) >= 0.94 and _pearson_ncc(f_s, f_d) >= 0.80:
                            cur_sx0, cur_sy0, cur_sx1, cur_sy1 = nsx0, nsy0, nsx1, nsy1
                            cur_rx0, cur_ry0, cur_rx1, cur_ry1 = nrx0, nry0, nrx1, nry1

            cand_src = [int(cur_sx0), int(cur_sy0), int(cur_sx1), int(cur_sy1)]
            cand_dst = [int(cur_rx0), int(cur_ry0), int(cur_rx1), int(cur_ry1)]
            cur_bw = cur_sx1 - cur_sx0
            cur_bh = cur_sy1 - cur_sy0

            # Enforce non-overlapping distinct spatial regions + 2D texture isotropy on final grown crop
            if _box_iou(cand_src, cand_dst) > 0.05:
                continue
            cx_s, cy_s = 0.5 * (cur_sx0 + cur_sx1), 0.5 * (cur_sy0 + cur_sy1)
            cx_d, cy_d = 0.5 * (cur_rx0 + cur_rx1), 0.5 * (cur_ry0 + cur_ry1)
            dist_px = float(np.hypot(cx_d - cx_s, cy_d - cy_s))
            if dist_px < 0.72 * max(cur_bw, cur_bh):
                continue

            # Reject matches glued to outer 5px panel frame borders (e.g., 1px white PDF crop edge
            # sitting directly above dark blue DAPI microscopy causes artificial 0.97 fine-grain NCC!)
            border_guard = 5
            if (
                cur_sy0 < border_guard
                or cur_ry0 < border_guard
                or cur_sy1 > h - border_guard
                or cur_ry1 > h - border_guard
                or cur_sx0 < border_guard
                or cur_rx0 < border_guard
                or cur_sx1 > w - border_guard
                or cur_rx1 > w - border_guard
            ):
                if ori != "orig":
                    continue
                # Trim outer frame edge symmetrically for translation matches before evaluating texture & NCC
                trim_t = max(0, border_guard - min(cur_sy0, cur_ry0))
                trim_b = max(0, max(cur_sy1, cur_ry1) - (h - border_guard))
                trim_l = max(0, border_guard - min(cur_sx0, cur_rx0))
                trim_r = max(0, max(cur_sx1, cur_rx1) - (w - border_guard))
                cur_sy0 += trim_t
                cur_ry0 += trim_t
                cur_sy1 -= trim_b
                cur_ry1 -= trim_b
                cur_sx0 += trim_l
                cur_rx0 += trim_l
                cur_sx1 -= trim_r
                cur_rx1 -= trim_r
                cur_bw = cur_sx1 - cur_sx0
                cur_bh = cur_sy1 - cur_sy0
                if cur_bw < 26 or cur_bh < 26:
                    continue
                cand_src = [int(cur_sx0), int(cur_sy0), int(cur_sx1), int(cur_sy1)]
                cand_dst = [int(cur_rx0), int(cur_ry0), int(cur_rx1), int(cur_ry1)]

            edge_pad_y = max(4, int(round(h * 0.04)))
            edge_pad_x = max(4, int(round(w * 0.04)))
            both_on_h_edge = (
                (cur_sy0 <= edge_pad_y and cur_ry0 <= edge_pad_y)
                or (cur_sy1 >= h - edge_pad_y and cur_ry1 >= h - edge_pad_y)
            )
            both_on_v_edge = (
                (cur_sx0 <= edge_pad_x and cur_rx0 <= edge_pad_x)
                or (cur_sx1 >= w - edge_pad_x and cur_rx1 >= w - edge_pad_x)
            )

            s_g = apply_dihedral_np(gray_orig[cur_sy0:cur_sy1, cur_sx0:cur_sx1], ori)
            d_g = gray_orig[cur_ry0:cur_ry1, cur_rx0:cur_rx1]
            # Verify final region is genuinely 2D textured (not a straight frame line or flat fill)
            fgx = cv2.Sobel(s_g.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3)
            fgy = cv2.Sobel(s_g.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3)
            if float(np.mean((np.abs(fgx) + np.abs(fgy)) < 3.0)) >= 0.65:
                continue
            fex, fey = float(np.mean(np.abs(fgx))), float(np.mean(np.abs(fgy)))
            if (min(fex, fey) / max(fex, fey, 1e-4)) < 0.24:
                continue
            if (both_on_h_edge or both_on_v_edge) and (min(fex, fey) / max(fex, fey, 1e-4)) < 0.42:
                continue
            if float(np.mean(s_g >= 247)) >= 0.45 or float(np.mean(d_g >= 247)) >= 0.45:
                continue
            if (
                float(np.max(s_g.mean(axis=1))) >= 242.0
                or float(np.max(s_g.mean(axis=0))) >= 242.0
                or float(np.max(d_g.mean(axis=1))) >= 242.0
                or float(np.max(d_g.mean(axis=0))) >= 242.0
            ):
                continue
            s_hp = apply_dihedral_np(hp_orig[cur_sy0:cur_sy1, cur_sx0:cur_sx1], ori)
            d_hp = hp_orig[cur_ry0:cur_ry1, cur_rx0:cur_rx1]
            s_fn = apply_dihedral_np(fine_hp_orig[cur_sy0:cur_sy1, cur_sx0:cur_sx1], ori)
            d_fn = fine_hp_orig[cur_ry0:cur_ry1, cur_rx0:cur_rx1]

            pix_ncc = _pearson_ncc(s_g, d_g)
            hp_ncc = _pearson_ncc(s_hp, d_hp)
            fine_ncc = _pearson_ncc(s_fn, d_fn)

            # Fine-grain (sigma=1.0) micro-texture NCC cleanly separates real pixel copy-move
            # from naturally symmetric cells/bands (which have independent pixel noise/grain).
            min_area = 900 if ori == "orig" else 1150
            min_pix = 0.91 if ori == "orig" else 0.945
            min_hp = 0.72 if ori == "orig" else 0.82
            min_fine = 0.65 if ori == "orig" else 0.78

            if (cur_bw * cur_bh) < min_area or pix_ncc < min_pix or hp_ncc < min_hp or fine_ncc < min_fine:
                continue

            tier = "L1" if (pix_ncc >= 0.945 and hp_ncc >= 0.82 and fine_ncc >= 0.78) else "L2"
            score = pix_ncc + hp_ncc + fine_ncc
            if score > best_score:
                best_score = score
                best_pair = CopyMoveRegionPair(
                    src_bbox=cand_src,
                    dst_bbox=cand_dst,
                    orientation=ori,
                    dino_patch_sim=round(dino_sim, 4),
                    cluster_patches=int(n_patches),
                    pixel_ncc=round(pix_ncc, 5),
                    highpass_ncc=round(fine_ncc, 5),
                    tier=tier,
                )

        return best_pair

    @torch.inference_mode()
    def detect(
        self,
        img_rgb: np.ndarray,
        return_heatmap: bool = True,
    ) -> Tuple[List[CopyMoveRegionPair], Optional[np.ndarray]]:
        """Run GPU DINOv2 dense self-similarity copy-move detection with spatial distance masking."""
        h_orig, w_orig = img_rgb.shape[:2]
        if min(h_orig, w_orig) < 64 or is_likely_facs_plot(img_rgb) or _is_digital_graphic_or_heatmap(img_rgb):
            return [], None

        gray_orig = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
        # Skip white-canvas charts/bar graphs/schematics (identical bar/icon patterns cause non-photo FPs)
        if float(np.mean(gray_orig >= 248)) >= 0.65:
            return [], None
        # For dark-background fluorescence images (e.g. pure blue DAPI), max(R,G,B) preserves full dynamic range
        if img_rgb.ndim == 3 and float(np.median(gray_orig)) < 45.0:
            gray_orig = np.max(img_rgb, axis=2)

        # 1) Extract L2-normalized dense patch tokens on RTX 5060
        patches, hp_grid, wp_grid = self.extractor.extract_dense_patches(img_rgb, target_size=self.dense_size)
        n_patches = hp_grid * wp_grid
        dev = patches.device

        # 2) Identify textured foreground patches (mask out flat WB/IF background patches)
        hp_orig = _highpass(gray_orig, sigma=2.0)
        fine_hp_orig = _highpass(gray_orig, sigma=1.0)

        gray_grid_img = cv2.resize(
            gray_orig,
            (wp_grid * self.extractor.patch_size, hp_grid * self.extractor.patch_size),
            interpolation=cv2.INTER_AREA,
        )
        ps = self.extractor.patch_size
        gx = cv2.Sobel(gray_grid_img.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3)
        gy = cv2.Sobel(gray_grid_img.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3)
        gmag = np.sqrt(gx * gx + gy * gy)

        blocks_g = gray_grid_img.reshape(hp_grid, ps, wp_grid, ps).transpose(0, 2, 1, 3)
        blocks_grad = gmag.reshape(hp_grid, ps, wp_grid, ps).transpose(0, 2, 1, 3)
        patch_std = blocks_g.std(axis=(2, 3)).reshape(-1)
        patch_grad = blocks_grad.mean(axis=(2, 3)).reshape(-1)

        # Adaptive foreground threshold (keeps bands, cells, particles; drops flat canvas)
        std_thresh = max(5.0, float(np.percentile(patch_std, 45.0)) * 0.65)
        grad_thresh = max(4.0, float(np.percentile(patch_grad, 45.0)) * 0.65)
        fg_mask_np = (patch_std >= std_thresh) | (patch_grad >= grad_thresh)

        # 3) Compute NxN self-similarity matrix S on GPU with minimum spatial distance masking
        sim_mat = torch.matmul(patches, patches.T)  # (N, N)
        coords = torch.stack(
            torch.meshgrid(
                torch.arange(hp_grid, device=dev),
                torch.arange(wp_grid, device=dev),
                indexing="ij",
            ),
            dim=-1,
        ).reshape(n_patches, 2).float()
        dist_mat = torch.cdist(coords, coords, p=2)

        # Mask out outer 1-patch border ring (prevents straight black/white panel frames from self-matching)
        border_mask = (
            (coords[:, 0] == 0)
            | (coords[:, 0] == hp_grid - 1)
            | (coords[:, 1] == 0)
            | (coords[:, 1] == wp_grid - 1)
        )
        min_dist = max(float(self.min_grid_dist), 0.10 * min(hp_grid, wp_grid))
        fg_t = torch.from_numpy(fg_mask_np).to(dev) & (~border_mask)
        invalid_mask = (dist_mat < min_dist) | (~fg_t.unsqueeze(0)) | (~fg_t.unsqueeze(1))
        sim_masked = sim_mat.masked_fill(invalid_mask, -1.0)

        # Build visual self-similarity heatmap (max valid distant similarity per patch)
        heatmap_rgb: Optional[np.ndarray] = None
        max_sim_per_patch, argmax_per_patch = sim_masked.max(dim=1)
        if return_heatmap:
            hm = max_sim_per_patch.clamp(min=0.0, max=1.0).detach().cpu().numpy().reshape(hp_grid, wp_grid)
            hm_u8 = np.clip(((hm - 0.55) / 0.45) * 255.0, 0, 255).astype(np.uint8)
            hm_up = cv2.resize(hm_u8, (w_orig, h_orig), interpolation=cv2.INTER_CUBIC)
            heatmap_rgb = cv2.cvtColor(cv2.applyColorMap(hm_up, cv2.COLORMAP_JET), cv2.COLOR_BGR2RGB)

        # 4) Gather high-similarity patch pairs (top-6 per patch so multi-lane blots don't crowd out clones)
        k_top = min(6, n_patches)
        top_vals, top_idxs = torch.topk(sim_masked, k=k_top, dim=1)
        top_vals_np = top_vals.detach().cpu().numpy()
        top_idxs_np = top_idxs.detach().cpu().numpy()

        del patches, sim_mat, sim_masked, coords, dist_mat, max_sim_per_patch, argmax_per_patch, top_vals, top_idxs
        clear_cuda_cache()

        # Group directed matches (i -> j) with i < j by quantized displacement (dr, dc)
        offset_bins: Dict[Tuple[int, int], List[Tuple[int, int, int, int, float]]] = {}
        for i in range(n_patches):
            r1, c1 = divmod(i, wp_grid)
            for k in range(k_top):
                val = float(top_vals_np[i, k])
                if val < self.patch_sim_thresh:
                    continue
                j = int(top_idxs_np[i, k])
                if j <= i:
                    continue
                r2, c2 = divmod(j, wp_grid)
                # Quantize offset to 2-patch bins so slight sub-patch shifts cluster together
                key = (int(round((r2 - r1) / 2.0)), int(round((c2 - c1) / 2.0)))
                offset_bins.setdefault(key, []).append((r1, c1, r2, c2, val))

        scale_x = w_orig / float(wp_grid)
        scale_y = h_orig / float(hp_grid)

        # Evaluate up to 48 strongest displacement bins (prevents 1D splice edges from crowding out band clones)
        sorted_bins = sorted(
            offset_bins.items(),
            key=lambda kv: (len(kv[1]), float(np.mean([p[4] for p in kv[1]]))),
            reverse=True,
        )

        verified_pairs: List[CopyMoveRegionPair] = []
        for _, pairs in sorted_bins[:48]:
            if len(pairs) < self.min_cluster_patches:
                continue

            # Connected-component clustering in source patch grid so disjoint patches aren't lumped
            src_pts = {(p[0], p[1]): p for p in pairs}
            visited = set()
            for seed in src_pts:
                if seed in visited:
                    continue
                comp = []
                stack = [seed]
                visited.add(seed)
                while stack:
                    cur = stack.pop()
                    comp.append(src_pts[cur])
                    for dr in (-2, -1, 0, 1, 2):
                        for dc in (-2, -1, 0, 1, 2):
                            nb = (cur[0] + dr, cur[1] + dc)
                            if nb in src_pts and nb not in visited:
                                visited.add(nb)
                                stack.append(nb)

                if len(comp) < self.min_cluster_patches:
                    continue

                sr_min = min(p[0] for p in comp)
                sr_max = max(p[0] for p in comp) + 1
                sc_min = min(p[1] for p in comp)
                sc_max = max(p[1] for p in comp) + 1
                dr_min = min(p[2] for p in comp)
                dr_max = max(p[2] for p in comp) + 1
                dc_min = min(p[3] for p in comp)
                dc_max = max(p[3] for p in comp) + 1
                mean_sim = float(np.mean([p[4] for p in comp]))

                src_box = [
                    max(0, int(round(sc_min * scale_x))),
                    max(0, int(round(sr_min * scale_y))),
                    min(w_orig, int(round(sc_max * scale_x))),
                    min(h_orig, int(round(sr_max * scale_y))),
                ]
                dst_box = [
                    max(0, int(round(dc_min * scale_x))),
                    max(0, int(round(dr_min * scale_y))),
                    min(w_orig, int(round(dc_max * scale_x))),
                    min(h_orig, int(round(dr_max * scale_y))),
                ]

                verified = self._refine_and_verify_clone_pair(
                    gray_orig=gray_orig,
                    hp_orig=hp_orig,
                    fine_hp_orig=fine_hp_orig,
                    src_box=src_box,
                    dst_box=dst_box,
                    dino_sim=mean_sim,
                    n_patches=len(comp),
                )
                if verified is None:
                    continue

                # Deduplicate overlapping detections
                dup = False
                for ex in verified_pairs:
                    same_dir = (_box_iou(verified.src_bbox, ex.src_bbox) > 0.35 and _box_iou(verified.dst_bbox, ex.dst_bbox) > 0.35)
                    swap_dir = (_box_iou(verified.src_bbox, ex.dst_bbox) > 0.35 and _box_iou(verified.dst_bbox, ex.src_bbox) > 0.35)
                    if same_dir or swap_dir:
                        dup = True
                        break
                if not dup:
                    verified_pairs.append(verified)

        verified_pairs.sort(key=lambda c: (1 if c.tier == "L1" else 0, c.pixel_ncc + c.highpass_ncc), reverse=True)
        return verified_pairs[:4], heatmap_rgb


def analyze_intra_panel(
    img_rgb: np.ndarray,
    copy_move_detector: Optional[GPUCopyMoveDetector] = None,
    generate_visuals: bool = True,
) -> IntraPanelAnalysisResult:
    """Run full intra-panel forensic suite: CSTD splice + GPU DINOv2 Copy-Move + ELA + LNI."""
    splices = detect_western_blot_splices(img_rgb)

    copy_moves: List[CopyMoveRegionPair] = []
    selfsim_hm: Optional[np.ndarray] = None
    if copy_move_detector is not None:
        copy_moves, selfsim_hm = copy_move_detector.detect(img_rgb, return_heatmap=generate_visuals)

    ela_metrics, ela_hm = compute_ela_map(img_rgb)
    lni_metrics, lni_hm = compute_local_noise_inconsistency(img_rgb)
    falsecolor = generate_contrast_falsecolor(img_rgb) if generate_visuals else None

    return IntraPanelAnalysisResult(
        splices=splices,
        copy_moves=copy_moves,
        ela_metrics=ela_metrics,
        lni_metrics=lni_metrics,
        falsecolor_contrast_rgb=falsecolor,
        selfsim_heatmap_rgb=selfsim_hm,
        ela_heatmap_rgb=ela_hm if generate_visuals else None,
        lni_heatmap_rgb=lni_hm if generate_visuals else None,
    )
