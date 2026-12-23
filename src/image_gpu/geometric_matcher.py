"""GPU geometric verification (Kornia DISK + LightGlue across all 8 D4 orientations),
RANSAC homography validation, overlap NCC, and FACS axis-border cropping."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from .gpu_embed_search import DIHEDRAL_NAMES, apply_dihedral_np
from .runtime_config import apply_env_guardrails, clear_cuda_cache, configure_runtime

apply_env_guardrails()

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402


def _pearson_ncc(a: np.ndarray, b: np.ndarray) -> float:
    """Compute Pearson normalized cross-correlation (invariant to affine brightness/contrast)."""
    if a.size < 16 or b.size < 16:
        return 0.0
    a_f = a.astype(np.float64)
    b_f = b.astype(np.float64)
    a_c = a_f - a_f.mean()
    b_c = b_f - b_f.mean()
    denom = float(np.sqrt(np.sum(a_c * a_c) * np.sum(b_c * b_c)))
    if denom < 1e-8:
        return 0.0
    return float(np.clip(np.sum(a_c * b_c) / denom, -1.0, 1.0))


def _highpass_residual(gray: np.ndarray, sigma: float = 3.0) -> np.ndarray:
    """Extract fine high-frequency texture/noise residual invariant to smooth illumination."""
    g = gray.astype(np.float32)
    low = cv2.GaussianBlur(g, (0, 0), sigmaX=sigma, sigmaY=sigma)
    return g - low


def extract_channel_gray(img_rgb: np.ndarray, channel: str = "rgb") -> np.ndarray:
    """Extract 2D uint8 intensity image for a given channel label."""
    if img_rgb.ndim == 2:
        return img_rgb
    if channel == "ch_R":
        return img_rgb[:, :, 0]
    if channel == "ch_G":
        return img_rgb[:, :, 1]
    if channel == "ch_B":
        return img_rgb[:, :, 2]
    return cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)


def extract_channel_rgb3(img_rgb: np.ndarray, channel: str = "rgb") -> np.ndarray:
    """Extract 3-channel uint8 view suitable for GPU keypoint extractors (DISK)."""
    if channel == "rgb":
        return img_rgb
    g = extract_channel_gray(img_rgb, channel)
    # Robust contrast stretch so dim fluorescence channels expose crisp keypoints
    arr = g.astype(np.float32)
    lo, hi = float(np.percentile(arr, 0.5)), float(np.percentile(arr, 99.5))
    if hi - lo > 1e-3:
        g = np.clip((arr - lo) / (hi - lo) * 255.0, 0, 255).astype(np.uint8)
    return np.repeat(g[:, :, None], 3, axis=2)


def map_point_from_dihedral(
    x: float, y: float, orig_w: int, orig_h: int, orientation: str
) -> Tuple[float, float]:
    """Map pixel coordinate ``(x, y)`` from ``apply_dihedral_np(img, orientation)`` back to original img."""
    # Inverse of numpy row/col transforms:
    # row = y, col = x; orig shape (H, W)
    if orientation == "orig":
        return x, y
    if orientation == "rot90":
        # rot90(k=1): (r', c') = (W - 1 - c, r) => c = W - 1 - r', r = c'
        return float(orig_w - 1 - y), float(x)
    if orientation == "rot180":
        return float(orig_w - 1 - x), float(orig_h - 1 - y)
    if orientation == "rot270":
        # rot90(k=3): (r', c') = (c, H - 1 - r) => c = r', r = H - 1 - c'
        return float(y), float(orig_h - 1 - x)
    if orientation == "hflip":
        return float(orig_w - 1 - x), float(y)
    if orientation == "vflip":
        return float(x), float(orig_h - 1 - y)
    if orientation == "transpose":
        return float(y), float(x)
    if orientation == "anti_transpose":
        # rot90(flipud(img), k=1): flipud (r->H-1-r), then rot90 k=1 (r' = W-1-c, c' = H-1-r)
        # => c = W - 1 - r', r = H - 1 - c'
        return float(orig_w - 1 - y), float(orig_h - 1 - x)
    raise ValueError(f"Unknown orientation: {orientation}")


def is_likely_facs_plot(img_rgb: np.ndarray) -> bool:
    """Heuristically identify flow cytometry (FACS) scatter plots with white background & dark axes."""
    h, w = img_rgb.shape[:2]
    if min(h, w) < 120:
        return False
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY) if img_rgb.ndim == 3 else img_rgb

    # FACS plots have a predominantly bright white canvas (>= 55% bright pixels) and bright outer margin
    white_frac = float(np.mean(gray >= 235))
    if white_frac < 0.50:
        return False

    border = np.concatenate([gray[0, :], gray[-1, :], gray[:, 0], gray[:, -1]])
    if float(np.median(border)) < 235.0:
        return False

    # Look for a long straight horizontal dark axis line AND a long straight vertical dark axis line
    dark = (gray < 120).astype(np.uint8)
    row_dark_frac = dark.mean(axis=1)
    col_dark_frac = dark.mean(axis=0)

    has_h_axis = bool(np.any(row_dark_frac[int(h * 0.55) : int(h * 0.96)] >= 0.45))
    has_v_axis = bool(np.any(col_dark_frac[int(w * 0.04) : int(w * 0.45)] >= 0.45))
    return has_h_axis and has_v_axis


def crop_facs_plot_interior(
    img_rgb: np.ndarray,
    inset_px: int = 8,
    suppress_crosshairs: bool = True,
) -> Tuple[np.ndarray, Tuple[int, int, int, int]]:
    """Strip FACS coordinate axes, tick marks, labels, and optional quadrant crosshairs.

    Returns ``(cropped_rgb, (x0, y0, x1, y1))`` where the box is in original image coords.
    """
    h, w = img_rgb.shape[:2]
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY) if img_rgb.ndim == 3 else img_rgb
    dark = (gray < 120).astype(np.uint8)

    row_frac = dark.mean(axis=1)
    col_frac = dark.mean(axis=0)

    # Locate left vertical axis (in left 40% of width) and optional right border
    left_region = col_frac[: int(w * 0.42)]
    left_cands = np.where(left_region >= 0.42)[0]
    x0 = int(left_cands[-1]) + inset_px if len(left_cands) > 0 else int(w * 0.14)

    right_region = col_frac[int(w * 0.65) :]
    right_cands = np.where(right_region >= 0.42)[0]
    x1 = (int(w * 0.65) + int(right_cands[0]) - inset_px) if len(right_cands) > 0 else int(w * 0.95)

    # Locate bottom horizontal axis (in bottom 40% of height) and optional top border
    bot_region = row_frac[int(h * 0.58) :]
    bot_cands = np.where(bot_region >= 0.42)[0]
    y1 = (int(h * 0.58) + int(bot_cands[0]) - inset_px) if len(bot_cands) > 0 else int(h * 0.86)

    top_region = row_frac[: int(h * 0.35)]
    top_cands = np.where(top_region >= 0.42)[0]
    y0 = (int(top_cands[-1]) + inset_px) if len(top_cands) > 0 else int(h * 0.06)

    # Fallback safe interior box if axis detection collapses
    if (x1 - x0) < max(64, int(w * 0.35)) or (y1 - y0) < max(64, int(h * 0.35)):
        x0, y0 = int(w * 0.16), int(h * 0.10)
        x1, y1 = int(w * 0.92), int(h * 0.84)

    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(w, x1), min(h, y1)
    crop = img_rgb[y0:y1, x0:x1].copy()

    if suppress_crosshairs and crop.size > 0:
        c_gray = cv2.cvtColor(crop, cv2.COLOR_RGB2GRAY)
        c_dark = (c_gray < 140).astype(np.uint8)
        ch, cw = c_gray.shape
        # Suppress full-span straight quadrant crosshair lines (>= 78% continuous dark)
        h_lines = np.where(c_dark.mean(axis=1) >= 0.78)[0]
        v_lines = np.where(c_dark.mean(axis=0) >= 0.78)[0]
        bg_color = np.median(crop.reshape(-1, 3), axis=0).astype(np.uint8)
        for r in h_lines:
            r0, r1 = max(0, r - 2), min(ch, r + 3)
            crop[r0:r1, :] = bg_color
        for c in v_lines:
            c0, c1 = max(0, c - 2), min(cw, c + 3)
            crop[:, c0:c1] = bg_color

    return crop, (x0, y0, x1, y1)


def _validate_homography(
    H: np.ndarray,
    w_a: int,
    h_a: int,
    w_b: int,
    h_b: int,
    max_aspect_ratio: float = 2.2,
    min_scale: float = 0.25,
    max_scale: float = 4.0,
) -> Tuple[bool, Dict[str, float]]:
    """Reject degenerate, mirrored, heavily sheared, or non-convex homographies."""
    if H is None or H.shape != (3, 3) or not np.all(np.isfinite(H)):
        return False, {}
    if abs(float(H[2, 2])) < 1e-6:
        return False, {}
    Hn = H / H[2, 2]

    # Warp corners of B into A
    corners_b = np.array(
        [[[0.0, 0.0]], [[w_b - 1.0, 0.0]], [[w_b - 1.0, h_b - 1.0]], [[0.0, h_b - 1.0]]],
        dtype=np.float32,
    )
    warped = cv2.perspectiveTransform(corners_b, Hn).reshape(4, 2)
    if not np.all(np.isfinite(warped)):
        return False, {}

    # Require positive signed area (orientation-preserving; flips are tested via D4 explicitly)
    x = warped[:, 0]
    y = warped[:, 1]
    signed_area = 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))
    if signed_area <= 100.0:
        return False, {}

    if not cv2.isContourConvex(warped.astype(np.float32)):
        return False, {}

    # Local Jacobian singular values at center of image B
    cx, cy = w_b * 0.5, h_b * 0.5
    denom = Hn[2, 0] * cx + Hn[2, 1] * cy + 1.0
    if abs(denom) < 1e-4:
        return False, {}
    u = (Hn[0, 0] * cx + Hn[0, 1] * cy + Hn[0, 2]) / denom
    v = (Hn[1, 0] * cx + Hn[1, 1] * cy + Hn[1, 2]) / denom
    J = np.array(
        [
            [(Hn[0, 0] - Hn[2, 0] * u) / denom, (Hn[0, 1] - Hn[2, 1] * u) / denom],
            [(Hn[1, 0] - Hn[2, 0] * v) / denom, (Hn[1, 1] - Hn[2, 1] * v) / denom],
        ],
        dtype=np.float64,
    )
    det_j = float(np.linalg.det(J))
    if det_j <= 0.0:
        return False, {}
    sv = np.linalg.svd(J, compute_uv=False)
    s_max, s_min = float(sv[0]), float(sv[1])
    if s_min < min_scale or s_max > max_scale:
        return False, {}
    anisotropy = s_max / max(s_min, 1e-6)
    if anisotropy > max_aspect_ratio:
        return False, {}

    return True, {
        "scale_min": round(s_min, 4),
        "scale_max": round(s_max, 4),
        "anisotropy": round(anisotropy, 4),
        "det_jacobian": round(det_j, 4),
    }


@dataclass
class GeometricMatchResult:
    """Result of GPU geometric verification across all 8 dihedral orientations."""

    matched: bool
    backend: str
    orientation: str
    inliers: int
    total_matches: int
    inlier_ratio: float
    overlap_ncc: float
    highpass_ncc: float
    overlap_area_px: int
    overlap_ratio_min: float
    inlier_spread_ratio: float
    homography: Optional[List[List[float]]] = None
    bbox_a: Optional[List[int]] = None  # [x0, y0, x1, y1] in original image A
    bbox_b: Optional[List[int]] = None  # [x0, y0, x1, y1] in original image B
    inlier_pts_a: List[List[float]] = field(default_factory=list)
    inlier_pts_b: List[List[float]] = field(default_factory=list)
    facs_cropped: bool = False
    extra: Dict = field(default_factory=dict)


class GPUGeometricMatcher:
    """High-precision geometric verifier using Kornia GPU DISK + LightGlue (with SIFT fallback)."""

    def __init__(
        self,
        device: str = "cuda",
        max_side: int = 480,
        max_keypoints: int = 512,
        prefer_kornia: bool = True,
    ) -> None:
        self.device = configure_runtime(device=device)
        self.max_side = int(max_side)
        self.max_keypoints = int(max_keypoints)
        self.backend = "opencv_sift"
        self.disk = None
        self.lightglue = None

        if prefer_kornia and self.device.type == "cuda":
            try:
                import kornia.feature as KF

                self.disk = KF.DISK.from_pretrained("depth").to(self.device).eval()
                self.lightglue = KF.LightGlue("disk").to(self.device).eval()
                self.backend = "kornia_disk_lightglue"
            except Exception as exc:
                self.disk = None
                self.lightglue = None
                self.backend = f"opencv_sift_fallback({type(exc).__name__})"

        self._sift = cv2.SIFT_create(nfeatures=self.max_keypoints) if hasattr(cv2, "SIFT_create") else None
        self._akaze = cv2.AKAZE_create() if hasattr(cv2, "AKAZE_create") else (
            cv2.ORB_create(nfeatures=self.max_keypoints) if hasattr(cv2, "ORB_create") else None
        )
        # Lightweight CPU feature cache for DISK keypoints/descriptors to avoid redundant GPU extraction
        self._disk_cache: Dict[Tuple[str, str], Tuple[np.ndarray, np.ndarray, int, int]] = {}
        self._disk_cache_max = 600

    def clear_feature_cache(self) -> None:
        self._disk_cache.clear()

    def _resize_for_matching(self, img_rgb: np.ndarray) -> Tuple[np.ndarray, float]:
        h, w = img_rgb.shape[:2]
        longest = max(h, w)
        if longest <= self.max_side:
            return img_rgb, 1.0
        scale = self.max_side / float(longest)
        nw = max(32, int(round(w * scale)))
        nh = max(32, int(round(h * scale)))
        resized = cv2.resize(img_rgb, (nw, nh), interpolation=cv2.INTER_AREA)
        return resized, scale

    @staticmethod
    def _pad_to_multiple16(img_rgb: np.ndarray) -> Tuple[torch.Tensor, int, int]:
        h, w = img_rgb.shape[:2]
        ph = ((h + 15) // 16) * 16 - h
        pw = ((w + 15) // 16) * 16 - w
        if ph > 0 or pw > 0:
            padded = cv2.copyMakeBorder(img_rgb, 0, ph, 0, pw, cv2.BORDER_CONSTANT, value=(0, 0, 0))
        else:
            padded = img_rgb
        t = torch.from_numpy(np.ascontiguousarray(padded)).permute(2, 0, 1).float() / 255.0
        return t, h, w

    @torch.inference_mode()
    def _extract_disk_batch(
        self, imgs_rgb: List[np.ndarray]
    ) -> List[Tuple[torch.Tensor, torch.Tensor, int, int]]:
        """Run Kornia GPU DISK on a batch of identically sized RGB images."""
        tensors: List[torch.Tensor] = []
        dims: List[Tuple[int, int]] = []
        for im in imgs_rgb:
            t, h, w = self._pad_to_multiple16(im)
            tensors.append(t)
            dims.append((h, w))

        batch = torch.stack(tensors, dim=0).to(self.device)
        feats_list = self.disk(batch, self.max_keypoints, pad_if_not_divisible=False)
        out: List[Tuple[torch.Tensor, torch.Tensor, int, int]] = []
        for feat, (h, w) in zip(feats_list, dims):
            kpts = feat.keypoints  # (K, 2) [x, y]
            desc = feat.descriptors  # (K, 128)
            # Filter out any keypoint inside right/bottom padding
            valid = (kpts[:, 0] < float(w)) & (kpts[:, 1] < float(h))
            out.append((kpts[valid], desc[valid], h, w))
        del batch
        return out

    @torch.inference_mode()
    def _match_lightglue(
        self,
        kpts0: torch.Tensor,
        desc0: torch.Tensor,
        hw0: Tuple[int, int],
        kpts1: torch.Tensor,
        desc1: torch.Tensor,
        hw1: Tuple[int, int],
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Match two DISK feature sets with Kornia GPU LightGlue."""
        if kpts0.shape[0] < 6 or kpts1.shape[0] < 6:
            return np.zeros((0, 2), dtype=np.float32), np.zeros((0, 2), dtype=np.float32)

        h0, w0 = hw0
        h1, w1 = hw1
        inp = {
            "image0": {
                "keypoints": kpts0.unsqueeze(0),
                "descriptors": desc0.unsqueeze(0),
                "image_size": torch.tensor([[w0, h0]], device=self.device, dtype=torch.float32),
            },
            "image1": {
                "keypoints": kpts1.unsqueeze(0),
                "descriptors": desc1.unsqueeze(0),
                "image_size": torch.tensor([[w1, h1]], device=self.device, dtype=torch.float32),
            },
        }
        res = self.lightglue(inp)
        matches = res["matches"][0]  # (M, 2) indices into kpts0, kpts1
        if matches.numel() == 0:
            return np.zeros((0, 2), dtype=np.float32), np.zeros((0, 2), dtype=np.float32)

        pts0 = kpts0[matches[:, 0]].detach().cpu().numpy().astype(np.float32)
        pts1 = kpts1[matches[:, 1]].detach().cpu().numpy().astype(np.float32)
        return pts0, pts1

    def _match_opencv_sift(
        self, img_a_rgb: np.ndarray, img_b_rgb: np.ndarray
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Fallback local keypoint matching using OpenCV RootSIFT + Lowe ratio test."""
        ga = cv2.cvtColor(img_a_rgb, cv2.COLOR_RGB2GRAY)
        gb = cv2.cvtColor(img_b_rgb, cv2.COLOR_RGB2GRAY)
        kpa, desa = self._sift.detectAndCompute(ga, None)
        kpb, desb = self._sift.detectAndCompute(gb, None)
        if desa is None or desb is None or len(kpa) < 6 or len(kpb) < 6:
            return np.zeros((0, 2), dtype=np.float32), np.zeros((0, 2), dtype=np.float32)

        # RootSIFT normalization
        desa = np.sqrt(desa / (desa.sum(axis=1, keepdims=True) + 1e-7))
        desb = np.sqrt(desb / (desb.sum(axis=1, keepdims=True) + 1e-7))

        bf = cv2.BFMatcher(cv2.NORM_L2)
        knn = bf.knnMatch(desa, desb, k=2)
        pts_a, pts_b = [], []
        for pair in knn:
            if len(pair) == 2 and pair[0].distance < 0.78 * pair[1].distance:
                pts_a.append(kpa[pair[0].queryIdx].pt)
                pts_b.append(kpb[pair[0].trainIdx].pt)
        if not pts_a:
            return np.zeros((0, 2), dtype=np.float32), np.zeros((0, 2), dtype=np.float32)
        return np.array(pts_a, dtype=np.float32), np.array(pts_b, dtype=np.float32)

    def _evaluate_correspondences(
        self,
        pts_a_orig: np.ndarray,
        pts_b_ori_orig: np.ndarray,
        gray_a: np.ndarray,
        gray_b_ori: np.ndarray,
        orig_w_b: int,
        orig_h_b: int,
        orientation: str,
        offset_a: Tuple[int, int] = (0, 0),
        offset_b: Tuple[int, int] = (0, 0),
        reproj_thresh: float = 4.5,
    ) -> Optional[GeometricMatchResult]:
        """Estimate RANSAC homography, validate geometry, and compute overlap NCC & high-pass NCC."""
        if len(pts_a_orig) < 6:
            return None

        method = getattr(cv2, "USAC_MAGSAC", cv2.RANSAC)
        H, mask = cv2.findHomography(
            pts_b_ori_orig.reshape(-1, 1, 2),
            pts_a_orig.reshape(-1, 1, 2),
            method,
            ransacReprojThreshold=reproj_thresh,
            maxIters=2000,
            confidence=0.995,
        )
        if H is None or mask is None:
            return None

        h_a, w_a = gray_a.shape[:2]
        h_b, w_b = gray_b_ori.shape[:2]
        ok_h, h_stats = _validate_homography(H, w_a, h_a, w_b, h_b)
        if not ok_h:
            return None

        inlier_mask = mask.ravel().astype(bool)
        n_inliers = int(inlier_mask.sum())
        if n_inliers < 8:
            return None

        in_a = pts_a_orig[inlier_mask]
        in_b_ori = pts_b_ori_orig[inlier_mask]

        # Ensure inliers are spatially distributed (prevents corner label / scale-bar false hits)
        span_ax = float(in_a[:, 0].max() - in_a[:, 0].min())
        span_ay = float(in_a[:, 1].max() - in_a[:, 1].min())
        span_bx = float(in_b_ori[:, 0].max() - in_b_ori[:, 0].min())
        span_by = float(in_b_ori[:, 1].max() - in_b_ori[:, 1].min())
        if min(span_ax, span_ay, span_bx, span_by) < 20.0:
            return None

        spread_ratio = min(
            (span_ax * span_ay) / max(float(w_a * h_a), 1.0),
            (span_bx * span_by) / max(float(w_b * h_b), 1.0),
        )

        # Warp B_ori into A's canvas and compute overlap NCC + high-pass NCC
        warped_b = cv2.warpPerspective(gray_b_ori, H, (w_a, h_a), flags=cv2.INTER_LINEAR)
        ones_b = np.full((h_b, w_b), 255, dtype=np.uint8)
        warped_mask = cv2.warpPerspective(ones_b, H, (w_a, h_a), flags=cv2.INTER_NEAREST)
        kernel = np.ones((5, 5), np.uint8)
        valid_mask = cv2.erode((warped_mask > 200).astype(np.uint8), kernel, iterations=1) > 0

        overlap_area = int(valid_mask.sum())
        min_img_area = float(min(w_a * h_a, w_b * h_b))
        overlap_ratio = overlap_area / max(min_img_area, 1.0)
        if overlap_area < 1200 or overlap_ratio < 0.06:
            return None

        # Compute tight overlap bounding boxes in A and original (un-rotated) B
        ys_a, xs_a = np.where(valid_mask)
        ax0, ay0, ax1, ay1 = int(xs_a.min()), int(ys_a.min()), int(xs_a.max()), int(ys_a.max())
        ov_w = max(1, ax1 - ax0 + 1)
        ov_h = max(1, ay1 - ay0 + 1)

        # Anti-text-header & anti-banner hardening (critical for real published PDFs):
        # Mask out white text-banner rows (e.g., "LC3-GFP α-syn" where >= 38% of pixels in BOTH A and
        # warped B are pure white >= 242 while the main body below is dark/textured microscopy!).
        eval_mask = valid_mask.copy()
        ov_a = gray_a[ay0 : ay1 + 1, ax0 : ax1 + 1]
        ov_b = warped_b[ay0 : ay1 + 1, ax0 : ax1 + 1]
        ov_m = valid_mask[ay0 : ay1 + 1, ax0 : ax1 + 1]
        row_cnt = np.maximum(ov_m.sum(axis=1), 1)
        row_wa = ((ov_a >= 242) & ov_m).sum(axis=1) / row_cnt
        row_wb = ((ov_b >= 242) & ov_m).sum(axis=1) / row_cnt
        body_white_a = float(np.median(row_wa))
        body_white_b = float(np.median(row_wb))
        # Use tighter 0.38 threshold when the main panel body is dark/textured (< 0.25 white), else 0.72
        row_thresh = 0.38 if (body_white_a < 0.25 and body_white_b < 0.25) else 0.72
        banner_rows = (row_wa >= row_thresh) & (row_wb >= row_thresh)
        non_banner_frac = float(1.0 - banner_rows.mean())
        if 0.22 <= non_banner_frac < 0.96:
            keep_mask = np.ones_like(ov_m, dtype=bool)
            keep_mask[banner_rows, :] = False
            eval_mask[ay0 : ay1 + 1, ax0 : ax1 + 1] &= keep_mask

        # Also reject if inliers are overwhelmingly concentrated on pure-white text-banner rows
        in_x_idx = np.clip(np.round(in_a[:, 0]).astype(int), 0, w_a - 1)
        in_y_idx = np.clip(np.round(in_a[:, 1]).astype(int), 0, h_a - 1)
        non_banner_inliers = int(eval_mask[in_y_idx, in_x_idx].sum())
        if int(eval_mask.sum()) < 900:
            eval_mask = valid_mask
            non_banner_inliers = n_inliers

        # Reject matches where nearly all inliers came from stripped text banners
        if non_banner_inliers < 10 or (non_banner_inliers / max(float(n_inliers), 1.0)) < 0.35:
            return None

        # Require real textured content inside evaluated overlap (reject blank white/black rectangles)
        if float(np.std(gray_a[eval_mask])) < 8.5 or float(np.std(warped_b[eval_mask])) < 8.5:
            return None

        raw_ncc = _pearson_ncc(gray_a[eval_mask], warped_b[eval_mask])
        hp_a = _highpass_residual(gray_a, sigma=3.0)
        hp_b = _highpass_residual(warped_b, sigma=3.0)
        hp_ncc = _pearson_ncc(hp_a[eval_mask], hp_b[eval_mask])

        # Also evaluate interior core (excluding outer 12% margin of overlap box) to eliminate corner
        # letters ("A", "B") and scale-bar borders from driving false similarity on unrelated panels.
        core_ncc = raw_ncc
        core_hp_ncc = hp_ncc
        if ov_w >= 110 and ov_h >= 110:
            mx = max(8, int(round(ov_w * 0.12)))
            my = max(8, int(round(ov_h * 0.12)))
            cmask = np.zeros_like(eval_mask, dtype=bool)
            cmask[ay0 + my : ay1 - my + 1, ax0 + mx : ax1 - mx + 1] = True
            cmask &= eval_mask
            if int(cmask.sum()) >= 800 and float(np.std(gray_a[cmask])) >= 7.0 and float(np.std(warped_b[cmask])) >= 7.0:
                core_ncc = _pearson_ncc(gray_a[cmask], warped_b[cmask])
                core_hp_ncc = _pearson_ncc(hp_a[cmask], hp_b[cmask])

        # Check inlier vertical/horizontal coverage of NON-BANNER inliers relative to overlap box
        nb_pts = in_a[eval_mask[in_y_idx, in_x_idx]]
        nb_span_x = float(nb_pts[:, 0].max() - nb_pts[:, 0].min()) if len(nb_pts) >= 2 else 0.0
        nb_span_y = float(nb_pts[:, 1].max() - nb_pts[:, 1].min()) if len(nb_pts) >= 2 else 0.0
        in_ov_span_y = nb_span_y / float(ov_h)
        in_ov_span_x = nb_span_x / float(ov_w)
        edge_packed = (in_ov_span_y < 0.22 or in_ov_span_x < 0.22) and (core_ncc < 0.88 or core_hp_ncc < 0.62)
        if edge_packed:
            return None

        # Use conservative min of full-eval and interior-core NCC to block text-header artifacts
        eff_ncc = min(raw_ncc, core_ncc)
        eff_hp_ncc = min(hp_ncc, core_hp_ncc)

        # Project overlap mask back into B_ori using H^-1
        try:
            H_inv = np.linalg.inv(H)
            mask_in_b = cv2.warpPerspective(
                valid_mask.astype(np.uint8) * 255, H_inv, (w_b, h_b), flags=cv2.INTER_NEAREST
            )
            ys_b, xs_b = np.where(mask_in_b > 127)
            if len(xs_b) > 0:
                bx0_o, by0_o, bx1_o, by1_o = (
                    int(xs_b.min()),
                    int(ys_b.min()),
                    int(xs_b.max()),
                    int(ys_b.max()),
                )
            else:
                bx0_o, by0_o = int(in_b_ori[:, 0].min()), int(in_b_ori[:, 1].min())
                bx1_o, by1_o = int(in_b_ori[:, 0].max()), int(in_b_ori[:, 1].max())
        except np.linalg.LinAlgError:
            bx0_o, by0_o = int(in_b_ori[:, 0].min()), int(in_b_ori[:, 1].min())
            bx1_o, by1_o = int(in_b_ori[:, 0].max()), int(in_b_ori[:, 1].max())

        # Map B_ori box corners back to original un-oriented B (plus FACS crop offset)
        b_corners_orig = [
            map_point_from_dihedral(cx, cy, orig_w_b, orig_h_b, orientation)
            for cx, cy in ((bx0_o, by0_o), (bx1_o, by0_o), (bx1_o, by1_o), (bx0_o, by1_o))
        ]
        ox_a, oy_a = offset_a
        ox_b, oy_b = offset_b

        bbox_a = [ax0 + ox_a, ay0 + oy_a, ax1 + ox_a, ay1 + oy_a]
        bbox_b = [
            int(round(min(p[0] for p in b_corners_orig))) + ox_b,
            int(round(min(p[1] for p in b_corners_orig))) + oy_b,
            int(round(max(p[0] for p in b_corners_orig))) + ox_b,
            int(round(max(p[1] for p in b_corners_orig))) + oy_b,
        ]

        # Map sample of up to 80 inlier points to original coordinates for visual overlay
        step = max(1, len(in_a) // 80)
        pts_a_vis = [[round(float(p[0] + ox_a), 1), round(float(p[1] + oy_a), 1)] for p in in_a[::step]]
        pts_b_vis = []
        for p in in_b_ori[::step]:
            ux, uy = map_point_from_dihedral(float(p[0]), float(p[1]), orig_w_b, orig_h_b, orientation)
            pts_b_vis.append([round(ux + ox_b, 1), round(uy + oy_b, 1)])

        # Strong verification criteria using banner-free interior core NCC + high-pass texture NCC
        is_verified = (
            (non_banner_inliers >= 18 and eff_ncc >= 0.78 and eff_hp_ncc >= 0.50)
            or (non_banner_inliers >= 12 and eff_ncc >= 0.88 and eff_hp_ncc >= 0.65)
            or (non_banner_inliers >= 35 and eff_ncc >= 0.70 and eff_hp_ncc >= 0.42)
        )

        h_stats["core_ncc"] = round(core_ncc, 5)
        h_stats["core_hp_ncc"] = round(core_hp_ncc, 5)
        h_stats["non_banner_inliers"] = non_banner_inliers

        return GeometricMatchResult(
            matched=is_verified,
            backend=self.backend,
            orientation=orientation,
            inliers=non_banner_inliers,
            total_matches=int(len(pts_a_orig)),
            inlier_ratio=round(non_banner_inliers / max(len(pts_a_orig), 1), 4),
            overlap_ncc=round(eff_ncc, 5),
            highpass_ncc=round(eff_hp_ncc, 5),
            overlap_area_px=overlap_area,
            overlap_ratio_min=round(overlap_ratio, 4),
            inlier_spread_ratio=round(spread_ratio, 4),
            homography=[[round(float(v), 6) for v in row] for row in (H / H[2, 2]).tolist()],
            bbox_a=bbox_a,
            bbox_b=bbox_b,
            inlier_pts_a=pts_a_vis,
            inlier_pts_b=pts_b_vis,
            extra=h_stats,
        )

    def _direct_fullframe_dihedral_check(
        self,
        gray_a: np.ndarray,
        gray_b: np.ndarray,
        offset_a: Tuple[int, int] = (0, 0),
        offset_b: Tuple[int, int] = (0, 0),
    ) -> Optional[GeometricMatchResult]:
        """Check full-frame same-aspect alignment across all 8 D4 orientations (catches sparse/smooth exact copies)."""
        # Guard against matching nearly-blank dark/white channels with 0 keypoints
        if float(np.std(gray_a)) < 14.0 or float(np.std(gray_b)) < 14.0:
            return None
        med_a, med_b = float(np.median(gray_a)), float(np.median(gray_b))
        act_a = float(np.mean(np.abs(gray_a.astype(np.float32) - med_a) > 15.0))
        act_b = float(np.mean(np.abs(gray_b.astype(np.float32) - med_b) > 15.0))
        if act_a < 0.025 or act_b < 0.025:
            return None

        h_a, w_a = gray_a.shape[:2]
        h_b, w_b = gray_b.shape[:2]
        best: Optional[GeometricMatchResult] = None
        best_score = -1.0

        hp_a = _highpass_residual(gray_a, sigma=3.0)
        for ori in DIHEDRAL_NAMES:
            gb = apply_dihedral_np(gray_b, ori)
            hb, wb = gb.shape[:2]
            aspect_a = w_a / max(float(h_a), 1.0)
            aspect_b = wb / max(float(hb), 1.0)
            if max(aspect_a / aspect_b, aspect_b / aspect_a) > 1.08:
                continue
            gb_res = gb if (hb == h_a and wb == w_a) else cv2.resize(gb, (w_a, h_a), interpolation=cv2.INTER_AREA)
            raw_ncc = _pearson_ncc(gray_a, gb_res)
            if raw_ncc < 0.95:
                continue
            hp_b = _highpass_residual(gb_res, sigma=3.0)
            hp_ncc = _pearson_ncc(hp_a, hp_b)
            if hp_ncc < 0.82:
                continue
            score = raw_ncc + hp_ncc
            if score > best_score:
                best_score = score
                sx, sy = w_a / max(float(wb), 1.0), h_a / max(float(hb), 1.0)
                ox_a, oy_a = offset_a
                ox_b, oy_b = offset_b
                best = GeometricMatchResult(
                    matched=True,
                    backend="direct_dihedral_ncc",
                    orientation=ori,
                    inliers=0,
                    total_matches=0,
                    inlier_ratio=1.0,
                    overlap_ncc=round(raw_ncc, 5),
                    highpass_ncc=round(hp_ncc, 5),
                    overlap_area_px=int(h_a * w_a),
                    overlap_ratio_min=1.0,
                    inlier_spread_ratio=1.0,
                    homography=[[round(sx, 6), 0.0, 0.0], [0.0, round(sy, 6), 0.0], [0.0, 0.0, 1.0]],
                    bbox_a=[ox_a, oy_a, ox_a + w_a - 1, oy_a + h_a - 1],
                    bbox_b=[ox_b, oy_b, ox_b + w_b - 1, oy_b + h_b - 1],
                    extra={"fullframe_exact_like": True},
                )
        return best

    def _get_or_extract_disk(
        self,
        cache_key: Optional[str],
        small_img: np.ndarray,
        orientations: Tuple[str, ...],
    ) -> Dict[str, Tuple[torch.Tensor, torch.Tensor, int, int]]:
        """Retrieve cached DISK keypoints/descriptors or compute missing orientations on GPU."""
        out: Dict[str, Tuple[torch.Tensor, torch.Tensor, int, int]] = {}
        missing_same: List[str] = []
        missing_trans: List[str] = []
        same_set = {"orig", "rot180", "hflip", "vflip"}

        for ori in orientations:
            ck = (cache_key, ori) if cache_key is not None else None
            if ck is not None and ck in self._disk_cache:
                k_np, d_np, h_s, w_s = self._disk_cache[ck]
                out[ori] = (
                    torch.from_numpy(k_np).to(self.device),
                    torch.from_numpy(d_np).to(self.device),
                    h_s,
                    w_s,
                )
            else:
                if ori in same_set:
                    missing_same.append(ori)
                else:
                    missing_trans.append(ori)

        for grp in (missing_same, missing_trans):
            if not grp:
                continue
            grp_imgs = [apply_dihedral_np(small_img, o) for o in grp]
            grp_feats = self._extract_disk_batch(grp_imgs)
            for o, ft in zip(grp, grp_feats):
                out[o] = ft
                if cache_key is not None:
                    if len(self._disk_cache) >= self._disk_cache_max:
                        # Evict oldest quarter
                        for drop_k in list(self._disk_cache.keys())[: self._disk_cache_max // 4]:
                            self._disk_cache.pop(drop_k, None)
                    self._disk_cache[(cache_key, o)] = (
                        ft[0].detach().cpu().numpy(),
                        ft[1].detach().cpu().numpy(),
                        ft[2],
                        ft[3],
                    )
        return out

    def verify_pair(
        self,
        img_a_rgb: np.ndarray,
        img_b_rgb: np.ndarray,
        channel_a: str = "rgb",
        channel_b: str = "rgb",
        facs_mode: str = "auto",
        hint_orientation: Optional[str] = None,
        exhaustive_d4: bool = False,
        allow_direct_fullframe: bool = True,
        cache_key_a: Optional[str] = None,
        cache_key_b: Optional[str] = None,
    ) -> GeometricMatchResult:
        """Verify geometric correspondence between two panels across dihedral orientations."""
        facs_applied = False
        offset_a = (0, 0)
        offset_b = (0, 0)

        work_a = img_a_rgb
        work_b = img_b_rgb

        if facs_mode == "force" or (
            facs_mode == "auto" and is_likely_facs_plot(img_a_rgb) and is_likely_facs_plot(img_b_rgb)
        ):
            work_a, box_a = crop_facs_plot_interior(img_a_rgb)
            work_b, box_b = crop_facs_plot_interior(img_b_rgb)
            offset_a = (box_a[0], box_a[1])
            offset_b = (box_b[0], box_b[1])
            facs_applied = True

        gray_a = extract_channel_gray(work_a, channel_a)
        gray_b = extract_channel_gray(work_b, channel_b)
        view_a = extract_channel_rgb3(work_a, channel_a)
        view_b = extract_channel_rgb3(work_b, channel_b)

        # Resize copies for keypoint matching while keeping exact scale factors back to full-res
        small_a, scale_a = self._resize_for_matching(view_a)
        small_b, scale_b = self._resize_for_matching(view_b)

        orig_h_b, orig_w_b = gray_b.shape[:2]

        # Build prioritized orientation list: test hint + orig first for fast early exit!
        inv_map = {"rot90": "rot270", "rot270": "rot90"}
        priority_oris: List[str] = ["orig"]
        if hint_orientation and hint_orientation in DIHEDRAL_NAMES:
            for cand_o in (hint_orientation, inv_map.get(hint_orientation, hint_orientation)):
                if cand_o not in priority_oris:
                    priority_oris.append(cand_o)
        if exhaustive_d4:
            for o in DIHEDRAL_NAMES:
                if o not in priority_oris:
                    priority_oris.append(o)
        test_oris = tuple(priority_oris)

        ck_a = f"{cache_key_a}|{channel_a}|f{int(facs_applied)}" if cache_key_a else None
        ck_b = f"{cache_key_b}|{channel_b}|f{int(facs_applied)}" if cache_key_b else None

        candidates: List[GeometricMatchResult] = []

        if self.disk is not None and self.lightglue is not None:
            feat_a = self._get_or_extract_disk(ck_a, small_a, ("orig",))["orig"]
            kpts_a, desc_a, ha_s, wa_s = feat_a

            ori_features = self._get_or_extract_disk(ck_b, small_b, test_oris)

            for ori in test_oris:
                kpts_b, desc_b, hb_s, wb_s = ori_features[ori]
                pts_a_s, pts_b_s = self._match_lightglue(
                    kpts_a, desc_a, (ha_s, wa_s), kpts_b, desc_b, (hb_s, wb_s)
                )
                if len(pts_a_s) < 6:
                    continue
                pts_a_orig = pts_a_s / scale_a
                pts_b_orig = pts_b_s / scale_b
                gb_ori = apply_dihedral_np(gray_b, ori)
                res = self._evaluate_correspondences(
                    pts_a_orig=pts_a_orig,
                    pts_b_ori_orig=pts_b_orig,
                    gray_a=gray_a,
                    gray_b_ori=gb_ori,
                    orig_w_b=orig_w_b,
                    orig_h_b=orig_h_b,
                    orientation=ori,
                    offset_a=offset_a,
                    offset_b=offset_b,
                )
                if res is not None:
                    res.facs_cropped = facs_applied
                    candidates.append(res)
                    # Early exit once a high-confidence match is confirmed
                    if res.matched and res.inliers >= 35 and res.overlap_ncc >= 0.90 and res.highpass_ncc >= 0.72:
                        break

            del feat_a, ori_features
        else:
            for ori in test_oris:
                sb_ori = apply_dihedral_np(small_b, ori)
                pts_a_s, pts_b_s = self._match_opencv_sift(small_a, sb_ori)
                if len(pts_a_s) < 6:
                    continue
                pts_a_orig = pts_a_s / scale_a
                pts_b_orig = pts_b_s / scale_b
                gb_ori = apply_dihedral_np(gray_b, ori)
                res = self._evaluate_correspondences(
                    pts_a_orig=pts_a_orig,
                    pts_b_ori_orig=pts_b_orig,
                    gray_a=gray_a,
                    gray_b_ori=gb_ori,
                    orig_w_b=orig_w_b,
                    orig_h_b=orig_h_b,
                    orientation=ori,
                    offset_a=offset_a,
                    offset_b=offset_b,
                )
                if res is not None:
                    res.facs_cropped = facs_applied
                    candidates.append(res)
                    if res.matched and res.inliers >= 35 and res.overlap_ncc >= 0.90 and res.highpass_ncc >= 0.72:
                        break

        # Also check direct full-frame dihedral alignment if no verified keypoint match succeeded
        verified_cands = [c for c in candidates if c.matched]
        if verified_cands:
            best = max(
                verified_cands,
                key=lambda c: (c.overlap_ncc + 0.8 * c.highpass_ncc + 0.004 * min(c.inliers, 200)),
            )
            return best

        if allow_direct_fullframe:
            direct = self._direct_fullframe_dihedral_check(
                gray_a, gray_b, offset_a=offset_a, offset_b=offset_b
            )
            if direct is not None:
                direct.facs_cropped = facs_applied
                return direct

        if candidates:
            best_unverified = max(candidates, key=lambda c: (c.inliers, c.overlap_ncc))
            return best_unverified

        return GeometricMatchResult(
            matched=False,
            backend=self.backend,
            orientation="none",
            inliers=0,
            total_matches=0,
            inlier_ratio=0.0,
            overlap_ncc=0.0,
            highpass_ncc=0.0,
            overlap_area_px=0,
            overlap_ratio_min=0.0,
            inlier_spread_ratio=0.0,
            facs_cropped=facs_applied,
        )
