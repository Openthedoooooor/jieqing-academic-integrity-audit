"""
Maarten van Kampen-style PDF Vector Graphics Forensic Engine.

Directly parses PDF vector drawing primitives via PyMuPDF (page.get_drawings()) to:
1. Reconstruct spectral polylines / curves (XRD, FTIR, Raman, XPS, NMR, TGA, CV/EIS):
   - Stitches fragmented path strokes sharing color/width; splits CV return branches;
     handles reversed axes (e.g. FTIR wavenumber, NMR ppm).
   - Resamples onto uniform x-grid, removes low-frequency macroscopic peaks via
     Savitzky-Golay filter, and extracts high-frequency physical noise residuals.
   - Runs FFT lag alignment + sliding-window cross-correlation (NCC) across all curve
     pairs within a page, across pages, and across multiple PDFs.
   - Multi-metric anti-ringing verification (Pearson r, Spearman rho, MAD-Winsorized r,
     zero-crossing rate) to eliminate false positives from shared sharp substrate peaks
     while flagging shared high-frequency noise (r > 0.90 on >= 30 pts) as L1.
   - Detects mirrored noise segments, vertically inverted noise, and dead-flat
     zero-noise artificial segments embedded inside noisy curves.
2. Reconstruct vector scatter plot markers (scatter/dot plots, UMAP, volcano plots):
   - Extracts marker centroids per color/shape/axis-panel (deduplicating fill+stroke pairs).
   - Detects exact and translation-shifted (2D Hough + cKDTree) point-cloud overlaps
     across distinct groups or panels (L1).
3. Generates crisp side-by-side overlay PNG evidence plots for every L1/L2 finding.
"""

from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import correlate, savgol_filter
from scipy.spatial import cKDTree
from scipy.stats import pearsonr, spearmanr

try:
    import pymupdf
except ImportError:  # pragma: no cover
    import fitz as pymupdf  # type: ignore[no-redef]

if __package__ in (None, ""):
    import sys as _sys

    _sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "vector_excel"

from .schema import ForensicFinding, sort_findings, summarize_findings

ENGINE_NAME = "pdf_vector_spectra"


@dataclass
class ExtractedCurve:
    curve_id: str
    pdf_name: str
    page_num: int  # 1-indexed
    x: np.ndarray  # strictly increasing PDF x coords (pt)
    y: np.ndarray  # upward-positive PDF y coords (page_height - raw_y)
    color: Tuple[float, float, float]
    width: float
    bbox: Tuple[float, float, float, float]  # (x0, y0, x1, y1) in plot coords
    n_raw_vertices: int

    @property
    def x_span(self) -> float:
        return float(self.x[-1] - self.x[0])

    @property
    def y_span(self) -> float:
        return float(np.ptp(self.y))

    @property
    def color_hex(self) -> str:
        r, g, b = (int(round(max(0.0, min(1.0, c)) * 255)) for c in self.color)
        return f"#{r:02x}{g:02x}{b:02x}"


@dataclass
class ScatterGroup:
    group_id: str
    pdf_name: str
    page_num: int
    panel_id: int
    color_key: str
    shape_class: str
    points: np.ndarray  # shape (N, 2) in plot coords (x, y_up)


# ---------------------------------------------------------------------------
# Geometry & Path Parsing Helpers
# ---------------------------------------------------------------------------


def _rgb_tuple(col: Any) -> Optional[Tuple[float, float, float]]:
    if col is None:
        return None
    if isinstance(col, (tuple, list)):
        if len(col) == 3:
            return (round(float(col[0]), 3), round(float(col[1]), 3), round(float(col[2]), 3))
        if len(col) == 1:
            g = round(float(col[0]), 3)
            return (g, g, g)
    return None


def _rgb_to_hex(col: Optional[Tuple[float, float, float]]) -> str:
    if col is None:
        return "none"
    r, g, b = (int(round(max(0.0, min(1.0, c)) * 255)) for c in col)
    return f"#{r:02x}{g:02x}{b:02x}"


def _sample_cubic_bezier(p1: Any, p2: Any, p3: Any, p4: Any, steps: int = 6) -> List[Tuple[float, float]]:
    pts: List[Tuple[float, float]] = []
    x1, y1 = float(p1.x), float(p1.y)
    x2, y2 = float(p2.x), float(p2.y)
    x3, y3 = float(p3.x), float(p3.y)
    x4, y4 = float(p4.x), float(p4.y)
    for k in range(1, steps + 1):
        t = k / float(steps)
        mt = 1.0 - t
        bx = (mt**3) * x1 + 3 * (mt**2) * t * x2 + 3 * mt * (t**2) * x3 + (t**3) * x4
        by = (mt**3) * y1 + 3 * (mt**2) * t * y2 + 3 * mt * (t**2) * y3 + (t**3) * y4
        pts.append((bx, by))
    return pts


def _pt_dist(a: Tuple[float, float], b: Tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _extract_subpaths_from_drawing(drawing: Dict[str, Any]) -> List[List[Tuple[float, float]]]:
    """Split a PyMuPDF drawing's items into contiguous polyline subpaths."""
    items = drawing.get("items") or []
    subpaths: List[List[Tuple[float, float]]] = []
    cur: List[Tuple[float, float]] = []

    for item in items:
        op = item[0]
        if op == "l":
            p1 = (float(item[1].x), float(item[1].y))
            p2 = (float(item[2].x), float(item[2].y))
            if not cur:
                cur = [p1, p2]
            elif _pt_dist(cur[-1], p1) <= 1.5:
                cur.append(p2)
            else:
                if len(cur) >= 2:
                    subpaths.append(cur)
                cur = [p1, p2]
        elif op == "c":
            p1 = (float(item[1].x), float(item[1].y))
            sampled = _sample_cubic_bezier(item[1], item[2], item[3], item[4], steps=6)
            if not cur:
                cur = [p1] + sampled
            elif _pt_dist(cur[-1], p1) <= 1.5:
                cur.extend(sampled)
            else:
                if len(cur) >= 2:
                    subpaths.append(cur)
                cur = [p1] + sampled
        else:
            # rect / quad breaks a polyline stroke
            if len(cur) >= 2:
                subpaths.append(cur)
            cur = []

    if len(cur) >= 2:
        subpaths.append(cur)
    return subpaths


def _stitch_subpaths(subpaths: List[List[Tuple[float, float]]], tol: float = 1.0) -> List[List[Tuple[float, float]]]:
    """Greedily stitch polyline fragments sharing endpoints within tol pt."""
    if len(subpaths) <= 1:
        return subpaths
    chains: List[List[Tuple[float, float]]] = [list(sp) for sp in subpaths]
    merged = True
    while merged:
        merged = False
        new_chains: List[List[Tuple[float, float]]] = []
        used = [False] * len(chains)
        for i in range(len(chains)):
            if used[i]:
                continue
            cur = chains[i]
            used[i] = True
            extended = True
            while extended:
                extended = False
                for j in range(len(chains)):
                    if used[j]:
                        continue
                    other = chains[j]
                    if _pt_dist(cur[-1], other[0]) <= tol:
                        cur.extend(other[1:])
                        used[j] = True
                        extended = True
                        merged = True
                    elif _pt_dist(cur[-1], other[-1]) <= tol:
                        cur.extend(reversed(other[:-1]))
                        used[j] = True
                        extended = True
                        merged = True
                    elif _pt_dist(other[-1], cur[0]) <= tol:
                        cur = other[:-1] + cur
                        used[j] = True
                        extended = True
                        merged = True
                    elif _pt_dist(other[0], cur[0]) <= tol:
                        cur = list(reversed(other[1:])) + cur
                        used[j] = True
                        extended = True
                        merged = True
            new_chains.append(cur)
        chains = new_chains
    return chains


def _split_cv_branches(pts: np.ndarray, min_pts: int) -> List[np.ndarray]:
    """
    If a polyline reverses x-direction substantially (e.g. Cyclic Voltammetry loop),
    split into monotonic-x branches so each branch can be analyzed cleanly.
    """
    xs = pts[:, 0]
    x_span = float(np.ptp(xs))
    if x_span <= 1e-6 or len(pts) < min_pts:
        return [pts]

    dx = np.diff(xs)
    pos_frac = float(np.mean(dx >= -0.25))
    neg_frac = float(np.mean(dx <= 0.25))
    if pos_frac >= 0.85 or neg_frac >= 0.85:
        return [pts]

    # Look for a major turning point (extreme x index)
    i_min = int(np.argmin(xs))
    i_max = int(np.argmax(xs))
    cut_candidates = sorted({i for i in (i_min, i_max) if min_pts // 2 <= i <= len(pts) - min_pts // 2})
    if not cut_candidates:
        return [pts]

    branches: List[np.ndarray] = []
    prev = 0
    for cut in cut_candidates:
        seg = pts[prev : cut + 1]
        if len(seg) >= min_pts:
            branches.append(seg)
        prev = cut
    tail = pts[prev:]
    if len(tail) >= min_pts:
        branches.append(tail)
    return branches if branches else [pts]


def _clean_curve_xy(pts: np.ndarray, min_pts: int, min_x_span: float) -> Optional[Tuple[np.ndarray, np.ndarray]]:
    """Validate single-valued x-ordered spectral curve and collapse duplicate x."""
    if len(pts) < min_pts:
        return None
    xs = pts[:, 0]
    ys = pts[:, 1]
    x_span = float(np.ptp(xs))
    y_span = float(np.ptp(ys))
    if x_span < min_x_span or y_span < 0.5:
        return None

    # Reverse if right-to-left (FTIR wavenumber / NMR ppm)
    dx = np.diff(xs)
    if float(np.mean(dx < 0)) > 0.70:
        xs = xs[::-1]
        ys = ys[::-1]
        dx = np.diff(xs)

    # Must be predominantly single-valued in x (excludes circles, glyphs, shapes)
    if float(np.mean(dx >= -0.5)) < 0.85:
        return None

    # Exclude gridlines / pure two-level square waves (e.g. axis tick combs)
    if len(np.unique(np.round(ys, 2))) < 5:
        return None

    # Sort by x and average any coincident x within 1e-4 pt
    order = np.argsort(xs, kind="mergesort")
    xs = xs[order]
    ys = ys[order]

    ux: List[float] = []
    uy: List[float] = []
    i = 0
    n = len(xs)
    while i < n:
        j = i + 1
        while j < n and (xs[j] - xs[i]) <= 1e-4:
            j += 1
        ux.append(float(np.mean(xs[i:j])))
        uy.append(float(np.mean(ys[i:j])))
        i = j

    if len(ux) < min_pts:
        return None
    return np.asarray(ux, dtype=np.float64), np.asarray(uy, dtype=np.float64)


# ---------------------------------------------------------------------------
# PDF Page Vector Extraction (Curves + Scatter Markers)
# ---------------------------------------------------------------------------


def extract_vectors_from_pdf(
    pdf_path: Path,
    min_curve_points: int = 25,
    min_x_span_pt: float = 25.0,
) -> Tuple[List[ExtractedCurve], List[ScatterGroup], Dict[str, Any]]:
    """Extract spectral polylines and discrete scatter marker clouds from every page."""
    doc = pymupdf.open(str(pdf_path))
    pdf_name = pdf_path.name
    all_curves: List[ExtractedCurve] = []
    all_scatter_groups: List[ScatterGroup] = []
    page_stats: List[Dict[str, Any]] = []

    curve_counter = 0
    group_counter = 0

    for page_idx in range(len(doc)):
        page = doc[page_idx]
        page_num = page_idx + 1
        page_h = float(page.rect.height)
        drawings = page.get_drawings()

        # 1. Detect large axis/panel bounding rectangles for grouping scatter subplots
        panel_rects: List[Tuple[float, float, float, float]] = []
        for d in drawings:
            r = d.get("rect")
            if r is None:
                continue
            w, h = float(r.width), float(r.height)
            items = d.get("items") or []
            is_frame = (len(items) <= 6) and (w >= 60.0 and h >= 50.0) and (w <= page.rect.width * 0.95)
            if is_frame:
                # Convert to plot coords (y_up)
                y0_up = page_h - float(r.y1)
                y1_up = page_h - float(r.y0)
                panel_rects.append((float(r.x0), y0_up, float(r.x1), y1_up))
        # Deduplicate nearly identical panel rects (prefer smallest enclosing box)
        unique_panels: List[Tuple[float, float, float, float]] = []
        for pr in sorted(panel_rects, key=lambda b: (b[2] - b[0]) * (b[3] - b[1])):
            if not any(
                abs(pr[0] - up[0]) < 4 and abs(pr[1] - up[1]) < 4 and abs(pr[2] - up[2]) < 4 and abs(pr[3] - up[3]) < 4
                for up in unique_panels
            ):
                unique_panels.append(pr)

        # 2. Group stroked polyline subpaths by (stroke_color, rounded_width)
        stroke_groups: Dict[Tuple[Tuple[float, float, float], float], List[List[Tuple[float, float]]]] = defaultdict(list)
        raw_markers: List[Dict[str, Any]] = []

        for d in drawings:
            stroke_col = _rgb_tuple(d.get("color"))
            fill_col = _rgb_tuple(d.get("fill"))
            width = float(d.get("width") or 0.0)
            items = d.get("items") or []
            rect = d.get("rect")

            # Candidate scatter marker detection (small compact closed path/rect/circle)
            if rect is not None and (fill_col is not None or stroke_col is not None):
                rw, rh = float(rect.width), float(rect.height)
                if 1.0 <= rw <= 14.0 and 1.0 <= rh <= 14.0 and 0.55 <= (rw / max(rh, 1e-6)) <= 1.8:
                    ops = [it[0] for it in items]
                    is_marker_shape = (
                        (len(items) == 1 and ops[0] == "re")
                        or (bool(d.get("closePath")) and 2 <= len(items) <= 40)
                        or (all(op == "c" for op in ops) and 2 <= len(items) <= 12)
                        or (all(op == "l" for op in ops) and 3 <= len(items) <= 36 and fill_col is not None)
                    )
                    if is_marker_shape:
                        cx = 0.5 * (float(rect.x0) + float(rect.x1))
                        cy = page_h - 0.5 * (float(rect.y0) + float(rect.y1))
                        if "re" in ops:
                            shape_cls = "square"
                        elif "c" in ops:
                            shape_cls = "circle"
                        elif len(items) == 3:
                            shape_cls = "triangle"
                        elif len(items) == 4:
                            shape_cls = "diamond_or_quad"
                        else:
                            shape_cls = "polygon"
                        raw_markers.append(
                            {
                                "cx": cx,
                                "cy": cy,
                                "fill": fill_col,
                                "stroke": stroke_col,
                                "shape": shape_cls,
                                "size": round(0.5 * (rw + rh), 1),
                            }
                        )

            # Candidate spectral polyline strokes
            if stroke_col is not None and items:
                subpaths = _extract_subpaths_from_drawing(d)
                if subpaths:
                    key = (stroke_col, round(width, 1))
                    stroke_groups[key].extend(subpaths)

        # Stitch subpaths & build ExtractedCurves
        page_curves = 0
        for (scol, swidth), subpaths in stroke_groups.items():
            # Skip huge sets of tiny 2-point hatching/grid/tree segments
            if len(subpaths) > 300:
                long_sp = [sp for sp in subpaths if len(sp) >= 6]
                if not long_sp or len(long_sp) > 300:
                    continue
                subpaths = long_sp
            stitched = _stitch_subpaths(subpaths, tol=1.0)
            for chain in stitched:
                if len(chain) < min_curve_points:
                    continue
                arr = np.asarray(chain, dtype=np.float64)
                # Convert PDF y-down to upward plot coordinates
                arr[:, 1] = page_h - arr[:, 1]
                for branch in _split_cv_branches(arr, min_pts=min_curve_points):
                    cleaned = _clean_curve_xy(branch, min_pts=min_curve_points, min_x_span=min_x_span_pt)
                    if cleaned is None:
                        continue
                    ux, uy = cleaned
                    curve_counter += 1
                    page_curves += 1
                    all_curves.append(
                        ExtractedCurve(
                            curve_id=f"P{page_num}_C{curve_counter:03d}",
                            pdf_name=pdf_name,
                            page_num=page_num,
                            x=ux,
                            y=uy,
                            color=scol,
                            width=swidth,
                            bbox=(float(ux[0]), float(np.min(uy)), float(ux[-1]), float(np.max(uy))),
                            n_raw_vertices=len(branch),
                        )
                    )

        # Deduplicate coincident fill+stroke markers (within 0.15 pt)
        dedup_markers: List[Dict[str, Any]] = []
        if raw_markers and len(raw_markers) <= 25000:
            # Sort by (cx, cy) for fast spatial deduplication
            raw_markers.sort(key=lambda m: (round(m["cx"], 1), round(m["cy"], 1)))
            for m in raw_markers:
                merged = False
                for prev in reversed(dedup_markers[-20:]):
                    if abs(prev["cx"] - m["cx"]) <= 0.15 and abs(prev["cy"] - m["cy"]) <= 0.15:
                        if prev["fill"] is None and m["fill"] is not None:
                            prev["fill"] = m["fill"]
                        if prev["stroke"] is None and m["stroke"] is not None:
                            prev["stroke"] = m["stroke"]
                        merged = True
                        break
                if not merged:
                    dedup_markers.append(dict(m))

        # Assign markers to smallest enclosing panel box (if any) and group by (panel, color, shape)
        grouped_pts: Dict[Tuple[int, str, str], List[Tuple[float, float]]] = defaultdict(list)
        for m in dedup_markers:
            cx, cy = m["cx"], m["cy"]
            pid = 0
            for idx_p, (px0, py0, px1, py1) in enumerate(unique_panels, start=1):
                if (px0 - 2.0) <= cx <= (px1 + 2.0) and (py0 - 2.0) <= cy <= (py1 + 2.0):
                    pid = idx_p
                    break
            # Primary visual color prefers fill, falls back to stroke
            ckey = f"fill:{_rgb_to_hex(m['fill'])}|stroke:{_rgb_to_hex(m['stroke'])}"
            grouped_pts[(pid, ckey, m["shape"])].append((cx, cy))

        page_scatter_groups = 0
        for (pid, ckey, shape_cls), pts_list in grouped_pts.items():
            if len(pts_list) < 8:
                continue
            pts_arr = np.asarray(pts_list, dtype=np.float64)
            # Exclude 1D collinear rows (e.g. legend icons, tick markers, horizontal borders)
            if float(np.std(pts_arr[:, 0])) < 3.0 or float(np.std(pts_arr[:, 1])) < 3.0:
                continue
            if len(np.unique(np.round(pts_arr[:, 0], 0))) <= 2 or len(np.unique(np.round(pts_arr[:, 1], 0))) <= 2:
                continue
            group_counter += 1
            page_scatter_groups += 1
            all_scatter_groups.append(
                ScatterGroup(
                    group_id=f"P{page_num}_G{group_counter:03d}",
                    pdf_name=pdf_name,
                    page_num=page_num,
                    panel_id=pid,
                    color_key=ckey,
                    shape_class=shape_cls,
                    points=pts_arr,
                )
            )

        page_stats.append(
            {
                "page_num": page_num,
                "total_drawings": len(drawings),
                "curves_extracted": page_curves,
                "scatter_markers_dedup": len(dedup_markers),
                "scatter_groups": page_scatter_groups,
            }
        )

    doc.close()
    meta = {
        "pdf_name": pdf_name,
        "pdf_path": str(pdf_path),
        "num_pages": len(page_stats),
        "total_curves": len(all_curves),
        "total_scatter_groups": len(all_scatter_groups),
        "pages": page_stats,
    }
    return all_curves, all_scatter_groups, meta


# ---------------------------------------------------------------------------
# Savitzky-Golay High-Frequency Noise Residual & Sliding-Window NCC
# ---------------------------------------------------------------------------


def _resample_and_extract_residual(
    curve: ExtractedCurve,
    x_grid: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    """Interpolate curve onto uniform x_grid and extract Savitzky-Golay high-frequency residual."""
    y_u = np.interp(x_grid, curve.x, curve.y)
    n = len(y_u)
    wl = min(21, max(11, (n // 25) | 1))
    if wl >= n - 4:
        wl = max(5, (n - 5) | 1)
    poly = min(3, wl - 2)
    baseline = savgol_filter(y_u, window_length=wl, polyorder=poly)
    residual = y_u - baseline
    trim = wl // 2
    return y_u, baseline, residual, trim


def _winsorize_mad(arr: np.ndarray, k: float = 3.5) -> np.ndarray:
    med = float(np.median(arr))
    mad = float(np.median(np.abs(arr - med))) * 1.4826
    if mad <= 1e-12:
        return arr
    return np.clip(arr, med - k * mad, med + k * mad)


def _zero_crossing_rate(arr: np.ndarray) -> float:
    if len(arr) < 3:
        return 0.0
    centered = arr - float(np.median(arr))
    signs = np.sign(centered)
    nonzero = signs[signs != 0]
    if len(nonzero) < 3:
        return 0.0
    return float(np.mean(nonzero[1:] != nonzero[:-1]))


def _spectral_entropy(arr: np.ndarray) -> float:
    """Normalized Shannon entropy of the non-DC FFT power spectrum in [0, 1].
    Genuine broadband physical noise has high entropy (~0.80-0.96); smooth spline
    leakage, periodic ticks, or low-freq ringing concentrates power in few bins (<0.75).
    """
    n = len(arr)
    if n < 8:
        return 0.0
    x = arr - float(np.mean(arr))
    pwr = np.abs(np.fft.rfft(x)) ** 2
    pwr = pwr[1:]  # exclude DC
    tot = float(np.sum(pwr))
    if tot <= 1e-24 or len(pwr) < 2:
        return 0.0
    p = pwr / tot
    p_nz = p[p > 0.0]
    return float(-np.sum(p_nz * np.log2(p_nz)) / math.log2(len(pwr)))


def _lag1_autocorr(arr: np.ndarray) -> float:
    """Lag-1 autocorrelation of a 1D residual array."""
    if len(arr) < 4:
        return 1.0
    a, b = arr[:-1], arr[1:]
    sa, sb = float(np.std(a)), float(np.std(b))
    if sa <= 1e-12 or sb <= 1e-12:
        return 1.0
    r = float(np.corrcoef(a, b)[0, 1])
    return r if math.isfinite(r) else 1.0


def _robust_kurtosis_proxy(arr: np.ndarray) -> float:
    """Ratio std / (1.4826 * MAD): ~1.0 for Gaussian noise, >>5.0 for isolated peak-ringing spikes."""
    if len(arr) < 6:
        return 999.0
    std = float(np.std(arr))
    mad = float(np.median(np.abs(arr - float(np.median(arr))))) * 1.4826
    if mad <= 1e-12:
        return 999.0
    return std / mad


def _fast_sliding_pearson(a: np.ndarray, b: np.ndarray, win: int) -> np.ndarray:
    """Exact O(N) sliding-window Pearson correlation via cumulative sums."""
    n = len(a)
    if n < win:
        return np.empty(0, dtype=np.float64)
    ca = np.concatenate(([0.0], np.cumsum(a)))
    cb = np.concatenate(([0.0], np.cumsum(b)))
    ca2 = np.concatenate(([0.0], np.cumsum(a * a)))
    cb2 = np.concatenate(([0.0], np.cumsum(b * b)))
    cab = np.concatenate(([0.0], np.cumsum(a * b)))

    sa = ca[win:] - ca[:-win]
    sb = cb[win:] - cb[:-win]
    sa2 = ca2[win:] - ca2[:-win]
    sb2 = cb2[win:] - cb2[:-win]
    sab = cab[win:] - cab[:-win]

    num = win * sab - sa * sb
    da = np.maximum(0.0, win * sa2 - sa * sa)
    db = np.maximum(0.0, win * sb2 - sb * sb)
    denom = np.sqrt(da * db)
    out = np.zeros_like(num)
    valid = denom > 1e-12
    out[valid] = num[valid] / denom[valid]
    return np.clip(out, -1.0, 1.0)


def _evaluate_alignment(
    r1: np.ndarray,
    r2_in: np.ndarray,
    lag: int,
    win_size: int,
    min_r_l2: float = 0.86,
    is_mirrored: bool = False,
) -> Optional[Dict[str, Any]]:
    """
    Evaluate sliding-window residual correlation at a specific integer lag.
    lag > 0 means r1[lag:] aligns with r2_in[:len-lag].
    lag < 0 means r1[:len+lag] aligns with r2_in[-lag:].
    """
    n1, n2 = len(r1), len(r2_in)
    if lag >= 0:
        ov = min(n1 - lag, n2)
        if ov < win_size:
            return None
        s1, s2 = lag, 0
    else:
        ov = min(n1, n2 + lag)
        if ov < win_size:
            return None
        s1, s2 = 0, -lag

    a = r1[s1 : s1 + ov]
    b = r2_in[s2 : s2 + ov]

    slide_r = _fast_sliding_pearson(a, b, win_size)
    if len(slide_r) == 0:
        return None
    abs_sr = np.abs(slide_r)
    peak_idx = int(np.argmax(abs_sr))
    max_win_r = float(abs_sr[peak_idx])
    if max_win_r < min_r_l2:
        return None

    sign_dir = 1.0 if slide_r[peak_idx] >= 0 else -1.0
    # Expand contiguous high-correlation span around peak_idx using 0.80 bridge threshold
    # (bridges minor local SG dips at shifted peak apexes), then enforce strict final bar below
    expand_thresh = min(0.80, min_r_l2)
    left = peak_idx
    right = peak_idx
    while left > 0 and (slide_r[left - 1] * sign_dir) >= expand_thresh:
        left -= 1
    while right < len(slide_r) - 1 and (slide_r[right + 1] * sign_dir) >= expand_thresh:
        right += 1

    seg_start = left
    seg_end = right + win_size  # exclusive in aligned arrays a, b
    seg_a = a[seg_start:seg_end]
    seg_b = b[seg_start:seg_end]
    seg_len = len(seg_a)
    if seg_len < win_size:
        return None

    if float(np.std(seg_a)) <= 1e-12 or float(np.std(seg_b)) <= 1e-12:
        return None

    pr = float(pearsonr(seg_a, seg_b).statistic)
    sr = float(spearmanr(seg_a, seg_b).statistic)
    wa = _winsorize_mad(seg_a, k=3.5)
    wb = _winsorize_mad(seg_b, k=3.5)
    wr = float(pearsonr(wa, wb).statistic) if (float(np.std(wa)) > 1e-12 and float(np.std(wb)) > 1e-12) else 0.0
    zcr_a = _zero_crossing_rate(seg_a)
    zcr_b = _zero_crossing_rate(seg_b)
    zcr_min = min(zcr_a, zcr_b)

    if not (math.isfinite(pr) and math.isfinite(sr) and math.isfinite(wr)):
        return None

    # Require genuine high-frequency oscillatory broadband noise (v1.1 calibration):
    # rejects smooth theoretical fits, Savitzky-Golay curvature ringing, and low-DOF chance matches
    if zcr_min < 0.24:
        return None
    if abs(pr) < min_r_l2 or abs(wr) < (min_r_l2 - 0.04) or abs(sr) < (min_r_l2 - 0.05):
        return None

    se_a = _spectral_entropy(seg_a)
    se_b = _spectral_entropy(seg_b)
    se_min = min(se_a, se_b)
    if se_min < 0.76:
        return None

    ac1_a = _lag1_autocorr(seg_a)
    ac1_b = _lag1_autocorr(seg_b)
    ac1_max = max(ac1_a, ac1_b)
    if ac1_max > 0.58:
        return None

    # Reject isolated sharp-peak SG ringing spikes (Gaussian noise has std/(1.4826*MAD) ~ 1.0)
    if max(_robust_kurtosis_proxy(seg_a), _robust_kurtosis_proxy(seg_b)) > 5.5:
        return None

    # Bartlett effective sample size for autocorrelated residuals (prevents multiple-testing FPs)
    rho_prod = max(0.0, ac1_a) * max(0.0, ac1_b)
    n_eff = float(seg_len) * (1.0 - rho_prod) / max(1e-6, 1.0 + rho_prod)
    if n_eff < 24.0:
        return None

    # Arbitrary non-zero lag / mirrored / inverted matches undergo heavy multiple testing -> stricter bar
    if (lag != 0 or is_mirrored or pr < 0) and (abs(pr) < 0.89 or n_eff < 28.0):
        return None

    # Amplitude scaling slope: seg_b ≈ scale * seg_a + shift
    var_a = float(np.var(seg_a))
    scale = float(np.cov(seg_a, seg_b, ddof=0)[0, 1] / var_a) if var_a > 1e-15 else 1.0

    return {
        "lag": lag,
        "s1_start": s1 + seg_start,
        "s1_end": s1 + seg_end,
        "s2_start": s2 + seg_start,
        "s2_end": s2 + seg_end,
        "seg_len": seg_len,
        "n_eff": round(n_eff, 2),
        "spectral_entropy_min": round(se_min, 4),
        "ac1_max": round(ac1_max, 4),
        "pearson_r": pr,
        "spearman_r": sr,
        "winsorized_r": wr,
        "max_window_r": max_win_r,
        "zcr_min": zcr_min,
        "scale": scale,
        "is_inverted": pr < 0,
    }


def _find_candidate_lags(z1: np.ndarray, z2: np.ndarray, max_lag: int, top_k: int = 8) -> List[int]:
    """FFT cross-correlation to find candidate integer lags."""
    n1, n2 = len(z1), len(z2)
    corr = correlate(z1, z2, mode="full", method="fft")
    # Lag index convention: idx = lag + (n2 - 1) -> lag = idx - (n2 - 1)
    lags = np.arange(-(n2 - 1), n1)
    overlaps = np.minimum(n1, n2 + lags) - np.maximum(0, lags)
    valid = (overlaps >= 40) & (np.abs(lags) <= max_lag)
    if not np.any(valid):
        return [0]
    ncc = np.zeros_like(corr)
    ncc[valid] = np.abs(corr[valid]) / np.maximum(1.0, overlaps[valid])

    order = np.argsort(ncc)[::-1]
    selected: List[int] = [0]
    for idx in order:
        if not valid[idx]:
            continue
        lg = int(lags[idx])
        if all(abs(lg - s) >= 5 for s in selected):
            selected.append(lg)
            if len(selected) >= top_k + 1:
                break
    return selected


def _compare_curve_pair(
    c1: ExtractedCurve,
    c2: ExtractedCurve,
    win_size: int = 30,
) -> Optional[Dict[str, Any]]:
    """Compare two extracted spectral curves for shared/mirrored/inverted high-freq noise."""
    n1, n2 = len(c1.x), len(c2.x)
    # v1.1 calibration: require genuine dense experimental curve (>= 80 raw vertices);
    # prevents upsampling smooth 40-70 vertex analytical/spline curves into synthetic SG kinks
    if min(n1, n2) < 80:
        return None
    span1, span2 = c1.x_span, c2.x_span
    same_scale = abs(span1 - span2) / max(span1, span2, 1e-6) <= 0.12

    if same_scale:
        dx = max(span1 / max(1, n1 - 1), span2 / max(1, n2 - 1))
        # Clamp grid length without upsampling past native raw vertex counts
        max_n = min(1200, n1, n2)
        target_n1 = int(round(span1 / max(dx, 1e-6))) + 1
        if target_n1 > max_n:
            dx = span1 / float(max(60, max_n - 1))
        n_g1 = max(60, min(n1, 1200, int(round(span1 / max(dx, 1e-6))) + 1))
        n_g2 = max(60, min(n2, 1200, int(round(span2 / max(dx, 1e-6))) + 1))
        xg1 = np.linspace(c1.x[0], c1.x[-1], n_g1)
        xg2 = np.linspace(c2.x[0], c2.x[-1], n_g2)
    else:
        n_g = max(80, min(1000, n1, n2))
        xg1 = np.linspace(c1.x[0], c1.x[-1], n_g)
        xg2 = np.linspace(c2.x[0], c2.x[-1], n_g)
        dx = span1 / max(1, n_g - 1)

    y1, _, res1, trim1 = _resample_and_extract_residual(c1, xg1)
    y2, _, res2, trim2 = _resample_and_extract_residual(c2, xg2)

    if len(res1) <= 2 * trim1 + win_size or len(res2) <= 2 * trim2 + win_size:
        return None

    r1 = res1[trim1:-trim1]
    r2 = res2[trim2:-trim2]
    x1_t = xg1[trim1:-trim1]
    x2_t = xg2[trim2:-trim2]
    y1_t = y1[trim1:-trim1]
    y2_t = y2[trim2:-trim2]

    std1, std2 = float(np.std(r1)), float(np.std(r2))
    if std1 <= 1e-6 * max(1.0, c1.y_span) or std2 <= 1e-6 * max(1.0, c2.y_span):
        return None

    z1 = (r1 - float(np.mean(r1))) / std1
    z2 = (r2 - float(np.mean(r2))) / std2

    max_lag = int(0.35 * min(len(z1), len(z2)))
    best: Optional[Dict[str, Any]] = None

    # Check normal alignment and mirrored (horizontally flipped) alignment
    for is_mirrored, r2_use, z2_use in ((False, r2, z2), (True, r2[::-1], z2[::-1])):
        lags = _find_candidate_lags(z1, z2_use, max_lag=max_lag, top_k=8)
        for lg in lags:
            ev = _evaluate_alignment(r1, r2_use, lag=lg, win_size=win_size, min_r_l2=0.86, is_mirrored=is_mirrored)
            if ev is None:
                continue
            ev["is_mirrored"] = is_mirrored
            score = abs(ev["pearson_r"]) * math.log1p(ev["seg_len"])
            if best is None or score > best["_score"]:
                ev["_score"] = score
                ev["dx_pt"] = dx
                ev["x1_t"] = x1_t
                ev["y1_t"] = y1_t
                ev["r1_t"] = r1
                ev["x2_t"] = x2_t
                ev["y2_t"] = y2_t
                ev["r2_t"] = r2_use
                best = ev

    return best


def _detect_flat_zero_noise_segments(curve: ExtractedCurve) -> Optional[Dict[str, Any]]:
    """
    Detect artificial dead-flat zero-noise straight-line stretches embedded inside an
    otherwise noisy spectral curve. Handles BOTH:
    (A) Unsimplified collinear vertex runs (>= 15 vertices, >= 5% x_span, zero curvature);
    (B) PDF path-simplified straight chords (e.g. Matplotlib/Origin/Illustrator collapsing
        collinear zero-noise points into a single segment spanning >= 12 * median_dx and
        >= 5% of x_span).
    """
    n = len(curve.x)
    # v1.1 calibration: require dense curve (>=80 vertices) and genuine vertical amplitude (>=5 pt)
    if n < 80 or curve.y_span < 5.0 or curve.x_span <= 1e-6:
        return None

    # Verify the curve as a whole has genuine broadband physical noise (not a smooth spline / step function)
    xg_chk = np.linspace(curve.x[0], curve.x[-1], min(n, 400))
    _, _, res_chk, trim_chk = _resample_and_extract_residual(curve, xg_chk)
    r_chk = res_chk[trim_chk:-trim_chk] if len(res_chk) > 2 * trim_chk + 20 else res_chk
    # Evaluate noise complexity on the non-zero-residual portion
    nz_mask = np.abs(r_chk) > 1e-6 * curve.y_span
    if int(np.sum(nz_mask)) < 30:
        return None
    r_nz = r_chk[nz_mask]
    if _zero_crossing_rate(r_nz) < 0.28 or _lag1_autocorr(r_nz) > 0.55 or _robust_kurtosis_proxy(r_nz) > 6.5:
        return None

    # Second-order linear interpolation deviation at each interior vertex
    dx1 = curve.x[1:-1] - curve.x[:-2]
    dx2 = curve.x[2:] - curve.x[:-2]
    t = np.divide(dx1, dx2, out=np.full_like(dx1, 0.5), where=dx2 > 1e-12)
    y_interp = curve.y[:-2] + t * (curve.y[2:] - curve.y[:-2])
    signed_dev = curve.y[1:-1] - y_interp
    dev = np.abs(signed_dev)

    # Require oscillatory high-frequency noise (rejects smooth analytical IC50/Hill/sigmoid fits
    # whose curvature has non-zero |d2y| but near-zero sign-change rate!).
    nz_signed = signed_dev[dev > 1e-6 * curve.y_span]
    if len(nz_signed) < 15 or _zero_crossing_rate(nz_signed) < 0.25:
        return None

    q75 = float(np.percentile(dev, 75))
    if q75 < 5e-4 * curve.y_span:
        # Smooth analytical / synthetic noiseless curve overall (not a noisy spectrum)
        return None

    # Mode A: Unsimplified collinear flat runs
    flat_tol = 1e-6 * curve.y_span
    is_flat = dev <= flat_tol
    best_len = 0
    best_range = (0, 0)
    cur_start = -1
    for i, flag in enumerate(is_flat):
        if flag:
            if cur_start == -1:
                cur_start = i
        else:
            if cur_start != -1:
                run_len = i - cur_start
                if run_len > best_len:
                    best_len = run_len
                    best_range = (cur_start + 1, i + 1)
                cur_start = -1
    if cur_start != -1:
        run_len = len(is_flat) - cur_start
        if run_len > best_len:
            best_len = run_len
            best_range = (cur_start + 1, len(is_flat) + 1)

    if best_len >= 15:
        i0, i1 = best_range
        flat_x_span = float(curve.x[min(i1, n - 1)] - curve.x[i0])
        span_frac = flat_x_span / max(curve.x_span, 1e-6)
        non_flat_devs = dev[~is_flat]
        if span_frac >= 0.05 and len(non_flat_devs) >= 10:
            non_flat_med = float(np.median(non_flat_devs))
            flat_max = float(np.max(dev[i0 - 1 : i1 - 1]))
            contrast = non_flat_med / max(flat_max, 1e-12)
            if non_flat_med >= 2e-4 * curve.y_span and contrast >= 20.0:
                return {
                    "mode": "collinear_vertices",
                    "start_idx": i0,
                    "end_idx": i1,
                    "flat_vertices": best_len,
                    "equivalent_missing_steps": best_len,
                    "x_start": float(curve.x[i0]),
                    "x_end": float(curve.x[min(i1, n - 1)]),
                    "x_span_fraction": round(span_frac, 4),
                    "non_flat_median_dev": non_flat_med,
                    "flat_max_dev": flat_max,
                    "roughness_contrast": round(min(contrast, 1e9), 2),
                }

    # Mode B: PDF path-simplified dead-flat straight chord (huge dx jump inside dense noisy curve)
    dxs = np.diff(curve.x)
    pos_dxs = dxs[dxs > 1e-6]
    if len(pos_dxs) >= 30:
        med_dx = float(np.median(pos_dxs))
        max_idx = int(np.argmax(dxs))
        max_dx = float(dxs[max_idx])
        step_ratio = max_dx / max(med_dx, 1e-9)
        span_frac = max_dx / max(curve.x_span, 1e-6)
        dy_chord = abs(float(curve.y[max_idx + 1] - curve.y[max_idx]))
        if step_ratio >= 18.0 and span_frac >= 0.08 and dy_chord <= 0.25 * curve.y_span:
            non_flat_med = float(np.median(dev))
            if non_flat_med >= 3e-4 * curve.y_span:
                return {
                    "mode": "simplified_straight_chord",
                    "start_idx": max_idx,
                    "end_idx": max_idx + 2,  # inclusive slice [max_idx : max_idx+2]
                    "flat_vertices": int(round(step_ratio)),
                    "equivalent_missing_steps": int(round(step_ratio)),
                    "x_start": float(curve.x[max_idx]),
                    "x_end": float(curve.x[max_idx + 1]),
                    "x_span_fraction": round(span_frac, 4),
                    "chord_dx_pt": round(max_dx, 3),
                    "median_dx_pt": round(med_dx, 3),
                    "dx_step_ratio": round(step_ratio, 2),
                    "non_flat_median_dev": non_flat_med,
                    "flat_max_dev": 0.0,
                    "roughness_contrast": 1e9,
                }

    return None


# ---------------------------------------------------------------------------
# Vector Scatter Point-Cloud Exact / Translation-Shifted Overlap Detector
# ---------------------------------------------------------------------------


def _is_periodic_lattice(pts: np.ndarray, tol_pt: float = 0.35) -> bool:
    """
    Detect crystal-structure ball-and-stick schematics, regular grids, or repeated icon arrays
    by checking for strong non-zero self-translational symmetry (a single lattice vector maps
    >= 38% of a group's points onto itself). Random experimental scatter clouds have ~0% self-overlap.
    """
    n = len(pts)
    if n < 8:
        return False
    sub = pts if n <= 120 else pts[np.linspace(0, n - 1, 120, dtype=int)]
    diff = sub[None, :, :] - sub[:, None, :]
    shifts = diff.reshape(-1, 2)
    dists = np.hypot(shifts[:, 0], shifts[:, 1])
    shifts = shifts[dists >= 1.5]
    if len(shifts) < 6:
        return False
    q = np.floor(shifts / 0.5 + 0.5).astype(np.int64)
    uniq_q, counts = np.unique(q, axis=0, return_counts=True)
    top_idx = int(np.argmax(counts))
    if int(counts[top_idx]) < max(5, int(0.30 * len(sub))):
        return False
    q0 = uniq_q[top_idx]
    near = (np.abs(q[:, 0] - q0[0]) <= 1) & (np.abs(q[:, 1] - q0[1]) <= 1)
    dx, dy = float(np.median(shifts[near, 0])), float(np.median(shifts[near, 1]))
    tree = cKDTree(pts)
    d_self, _ = tree.query(pts + np.array([dx, dy]), distance_upper_bound=tol_pt)
    self_frac = float(np.mean(np.isfinite(d_self)))
    return self_frac >= 0.38 and int(np.sum(np.isfinite(d_self))) >= 6


def _detect_scatter_overlap(
    ga: ScatterGroup,
    gb: ScatterGroup,
    tol_pt: float = 0.30,
    min_matches: int = 12,
    min_ratio: float = 0.70,
) -> Optional[Dict[str, Any]]:
    """Detect exact or translation-shifted point-cloud overlaps between two scatter groups."""
    A = ga.points
    B = gb.points
    na, nb = len(A), len(B)
    # Require stricter match count when both groups lie outside any detected plot axis box
    # (filters molecular schematics / crystal diagrams in materials science PDFs)
    unframed = (ga.panel_id == 0 and gb.panel_id == 0)
    eff_min_matches = max(min_matches, 16) if unframed else min_matches
    if min(na, nb) < eff_min_matches:
        return None

    # Reject periodic crystal lattices / regular icon grids
    if _is_periodic_lattice(A) or _is_periodic_lattice(B):
        return None

    # 1. Exact overlap (dx=0, dy=0)
    tree_b = cKDTree(B)
    dists_0, idx_0 = tree_b.query(A, distance_upper_bound=tol_pt)
    valid_0 = np.isfinite(dists_0)
    # Enforce 1-to-1 unique matching in B
    matched_b_0 = len(set(idx_0[valid_0].tolist()))
    matched_a_0 = int(np.sum(valid_0))
    exact_matches = min(matched_a_0, matched_b_0)
    ratio_0 = exact_matches / float(min(na, nb))

    best_match: Optional[Dict[str, Any]] = None
    if exact_matches >= eff_min_matches and ratio_0 >= min_ratio:
        rms_0 = float(np.sqrt(np.mean(dists_0[valid_0] ** 2)))
        if not unframed or rms_0 <= 0.15:
            best_match = {
                "dx": 0.0,
                "dy": 0.0,
                "is_exact": True,
                "matched_count": exact_matches,
                "match_ratio": ratio_0,
                "rms_residual_pt": rms_0,
            }

    # 2. Translation-shifted overlap via 2D Hough voting
    a_sub = A if na <= 150 else A[np.linspace(0, na - 1, 150, dtype=int)]
    b_sub = B if nb <= 150 else B[np.linspace(0, nb - 1, 150, dtype=int)]
    # Pairwise shifts: (len(a_sub) * len(b_sub), 2)
    diff = b_sub[None, :, :] - a_sub[:, None, :]
    shifts = diff.reshape(-1, 2)
    bin_size = 0.5
    q = np.floor(shifts / bin_size + 0.5).astype(np.int64)
    # Count 2D bins
    uniq_q, counts = np.unique(q, axis=0, return_counts=True)
    top_order = np.argsort(counts)[::-1][:5]

    for top_i in top_order:
        if counts[top_i] < max(5, eff_min_matches // 2):
            break
        q0 = uniq_q[top_i]
        # Gather shifts within 3x3 neighborhood of top bin to compute refined median shift
        near = (np.abs(q[:, 0] - q0[0]) <= 1) & (np.abs(q[:, 1] - q0[1]) <= 1)
        cand_dx, cand_dy = float(np.median(shifts[near, 0])), float(np.median(shifts[near, 1]))
        if math.hypot(cand_dx, cand_dy) <= 0.25 and best_match is not None:
            continue
        A_shifted = A + np.array([cand_dx, cand_dy])
        dists, idxs = tree_b.query(A_shifted, distance_upper_bound=tol_pt)
        valid = np.isfinite(dists)
        if int(np.sum(valid)) < eff_min_matches:
            continue
        # Refine shift with exact matched inliers
        inlier_deltas = B[idxs[valid]] - A[valid]
        ref_dx, ref_dy = float(np.median(inlier_deltas[:, 0])), float(np.median(inlier_deltas[:, 1]))
        A_ref = A + np.array([ref_dx, ref_dy])
        dists_r, idxs_r = tree_b.query(A_ref, distance_upper_bound=tol_pt)
        valid_r = np.isfinite(dists_r)
        m_cnt = min(int(np.sum(valid_r)), len(set(idxs_r[valid_r].tolist())))
        ratio_r = m_cnt / float(min(na, nb))
        if m_cnt >= eff_min_matches and ratio_r >= min_ratio:
            rms_r = float(np.sqrt(np.mean(dists_r[valid_r] ** 2)))
            if unframed and rms_r > 0.15:
                continue
            if best_match is None or m_cnt > best_match["matched_count"]:
                best_match = {
                    "dx": ref_dx,
                    "dy": ref_dy,
                    "is_exact": math.hypot(ref_dx, ref_dy) <= 0.25,
                    "matched_count": m_cnt,
                    "match_ratio": ratio_r,
                    "rms_residual_pt": rms_r,
                }
            break

    # Reject concentric 3D-ball highlight / drop-shadow rendering layers on the same page & panel
    # (e.g., OriginLab/Illustrator draws sphere highlight circle shifted by 0.3-1.5 pt over base circle)
    if best_match is not None:
        shift_mag = math.hypot(best_match["dx"], best_match["dy"])
        same_panel = (ga.pdf_name == gb.pdf_name and ga.page_num == gb.page_num and ga.panel_id == gb.panel_id)
        if same_panel and 0.05 < shift_mag < 2.0:
            return None

    return best_match


# ---------------------------------------------------------------------------
# Forensic Overlay Plot Generation
# ---------------------------------------------------------------------------


def _plot_spectral_match(
    c1: ExtractedCurve,
    c2: ExtractedCurve,
    match: Dict[str, Any],
    out_path: Path,
) -> str:
    """Generate side-by-side forensic PNG: original curves + aligned noise residual overlay."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(12.5, 5.4), dpi=150)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.1, 1.2], height_ratios=[1.25, 0.85], wspace=0.25, hspace=0.32)

    ax_orig = fig.add_subplot(gs[:, 0])
    ax_res = fig.add_subplot(gs[0, 1])
    ax_diff = fig.add_subplot(gs[1, 1], sharex=ax_res)

    # Left panel: original vector curves
    ax_orig.plot(c1.x, c1.y, color="#1f77b4", lw=1.2, label=f"{c1.curve_id} (p.{c1.page_num}, {c1.color_hex})")
    ax_orig.plot(c2.x, c2.y, color="#d62728", lw=1.2, label=f"{c2.curve_id} (p.{c2.page_num}, {c2.color_hex})")
    x1_t = match["x1_t"]
    s1_s, s1_e = match["s1_start"], match["s1_end"]
    ax_orig.axvspan(x1_t[s1_s], x1_t[s1_e - 1], color="#ffd54f", alpha=0.28, label="Matched noise window")
    ax_orig.set_title("Original Extracted PDF Vector Curves", fontsize=10.5, fontweight="bold")
    ax_orig.set_xlabel("PDF X coordinate (pt)")
    ax_orig.set_ylabel("PDF Y coordinate (pt, up)")
    ax_orig.legend(fontsize=8, loc="best")
    ax_orig.grid(alpha=0.25)

    # Right top panel: aligned high-frequency noise residuals
    seg_r1 = match["r1_t"][s1_s:s1_e]
    seg_r2 = match["r2_t"][match["s2_start"] : match["s2_end"]]
    idx = np.arange(len(seg_r1))
    scale = match["scale"] if abs(match["scale"]) > 1e-9 else 1.0
    seg_r1_scaled = seg_r1 * scale

    mode_tags: List[str] = []
    if match["is_mirrored"]:
        mode_tags.append("MIRRORED")
    if match["is_inverted"]:
        mode_tags.append("INVERTED")
    mode_str = f" [{'+'.join(mode_tags)}]" if mode_tags else ""

    ax_res.plot(idx, seg_r1_scaled, color="#1f77b4", lw=1.1, alpha=0.9, label=f"{c1.curve_id} residual (scaled)")
    ax_res.plot(idx, seg_r2, color="#d62728", lw=1.0, ls="--", alpha=0.85, label=f"{c2.curve_id} residual (aligned)")
    ax_res.set_title(
        f"Aligned High-Freq Noise Overlay{mode_str}\n"
        f"Pearson r={match['pearson_r']:.4f} | Spearman rho={match['spearman_r']:.4f} | "
        f"Winsor r={match['winsorized_r']:.4f} | Lag={match['lag']} pts (N={match['seg_len']})",
        fontsize=9.5,
        fontweight="bold",
    )
    ax_res.set_ylabel("SG Residual (pt)")
    ax_res.legend(fontsize=8, loc="best")
    ax_res.grid(alpha=0.25)

    # Right bottom panel: difference of aligned residuals
    diff_res = seg_r2 - seg_r1_scaled
    ax_diff.plot(idx, diff_res, color="#2ca02c", lw=0.9, label="Residual difference (B - scale*A)")
    ax_diff.axhline(0.0, color="#666666", lw=0.7, ls=":")
    ax_diff.set_xlabel("Aligned sample index inside matched window")
    ax_diff.set_ylabel("Delta (pt)")
    ax_diff.legend(fontsize=8, loc="best")
    ax_diff.grid(alpha=0.25)

    fig.suptitle(f"PDF Vector Spectral Noise Forensics: {c1.curve_id} vs {c2.curve_id}", fontsize=11.5, fontweight="bold")
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return str(out_path)


def _plot_flat_segment(curve: ExtractedCurve, info: Dict[str, Any], out_path: Path) -> str:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=150)
    ax.plot(curve.x, curve.y, color="#1f77b4", lw=1.1, label=f"{curve.curve_id} (p.{curve.page_num})")
    i0, i1 = info["start_idx"], info["end_idx"]
    ax.plot(curve.x[i0:i1], curve.y[i0:i1], color="#d62728", lw=2.2, label="Dead-flat zero-noise segment")
    ax.axvspan(info["x_start"], info["x_end"], color="#ff9800", alpha=0.22)
    ax.set_title(
        f"Artificial Flat Zero-Noise Segment: {curve.curve_id} "
        f"({info['flat_vertices']} pts, {info['x_span_fraction']*100:.1f}% span, contrast={info['roughness_contrast']:.1f}x)",
        fontsize=9.5,
        fontweight="bold",
    )
    ax.set_xlabel("PDF X coordinate (pt)")
    ax.set_ylabel("PDF Y coordinate (pt, up)")
    ax.legend(fontsize=8.5)
    ax.grid(alpha=0.25)
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return str(out_path)


def _plot_scatter_overlap(ga: ScatterGroup, gb: ScatterGroup, info: Dict[str, Any], out_path: Path) -> str:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8), dpi=150)

    ax1.scatter(ga.points[:, 0], ga.points[:, 1], s=26, alpha=0.75, color="#1f77b4", label=f"{ga.group_id} (n={len(ga.points)})")
    ax1.scatter(gb.points[:, 0], gb.points[:, 1], s=26, alpha=0.75, color="#d62728", marker="^", label=f"{gb.group_id} (n={len(gb.points)})")
    ax1.set_title("Original Extracted Vector Scatter Markers", fontsize=10, fontweight="bold")
    ax1.set_xlabel("PDF X (pt)")
    ax1.set_ylabel("PDF Y (pt, up)")
    ax1.legend(fontsize=8)
    ax1.grid(alpha=0.25)

    shifted_b = gb.points - np.array([info["dx"], info["dy"]])
    ax2.scatter(ga.points[:, 0], ga.points[:, 1], s=42, facecolors="none", edgecolors="#1f77b4", lw=1.3, label=f"{ga.group_id}")
    ax2.scatter(shifted_b[:, 0], shifted_b[:, 1], s=18, color="#d62728", marker="x", lw=1.2, label=f"{gb.group_id} - (dx,dy)")
    ax2.set_title(
        f"Aligned Point-Cloud Overlay\n"
        f"Matched={info['matched_count']} ({info['match_ratio']*100:.1f}%) | "
        f"Shift=({info['dx']:.2f}, {info['dy']:.2f}) pt | RMS={info['rms_residual_pt']:.3f} pt",
        fontsize=9.5,
        fontweight="bold",
    )
    ax2.set_xlabel("Aligned X (pt)")
    ax2.set_ylabel("Aligned Y (pt)")
    ax2.legend(fontsize=8)
    ax2.grid(alpha=0.25)

    fig.suptitle(f"PDF Vector Scatter Point-Cloud Overlap: {ga.group_id} vs {gb.group_id}", fontsize=11, fontweight="bold")
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    return str(out_path)


# ---------------------------------------------------------------------------
# Public Entry Point
# ---------------------------------------------------------------------------


def audit_pdf_vectors(
    pdf_paths: Sequence[str | Path] | str | Path,
    plots_dir: Optional[str | Path] = None,
    min_curve_points: int = 25,
    window_size: int = 30,
    l1_r_thresh: float = 0.90,
) -> Dict[str, Any]:
    """
    Audit one or more PDFs for vector spectral high-frequency noise duplication,
    mirrored/inverted noise, artificial flat zero-noise segments, and scatter plot
    point-cloud overlaps. Generates overlay PNGs in plots_dir for every L1/L2 hit.
    """
    if isinstance(pdf_paths, (str, Path)):
        paths = [Path(pdf_paths)]
    else:
        paths = [Path(p) for p in pdf_paths]

    p_dir = Path(plots_dir) if plots_dir is not None else None
    all_curves: List[ExtractedCurve] = []
    all_scatter: List[ScatterGroup] = []
    pdf_metas: List[Dict[str, Any]] = []
    parse_errors: List[Dict[str, str]] = []

    for fp in paths:
        if not fp.exists():
            parse_errors.append({"file": str(fp), "error": "File not found"})
            continue
        try:
            curves, scatters, meta = extract_vectors_from_pdf(fp, min_curve_points=min_curve_points)
            all_curves.extend(curves)
            all_scatter.extend(scatters)
            pdf_metas.append(meta)
        except Exception as exc:
            parse_errors.append({"file": str(fp), "error": str(exc)})

    findings: List[ForensicFinding] = []
    f_idx = 0

    def _next_id(prefix: str) -> str:
        nonlocal f_idx
        f_idx += 1
        return f"VEC-{prefix}-{f_idx:03d}"

    # 1. Pairwise spectral high-frequency noise comparison (intra-page, cross-page, cross-PDF)
    # Guard against runaway O(N^2) comparisons on pathological diagram PDFs (>100 curves)
    compare_curves = all_curves
    if len(compare_curves) > 120:
        compare_curves = sorted(all_curves, key=lambda c: (-len(c.x), c.page_num))[:120]
    n_curves = len(compare_curves)
    same_page_only = n_curves > 60
    for i in range(n_curves):
        c1 = compare_curves[i]
        for j in range(i + 1, n_curves):
            c2 = compare_curves[j]
            if same_page_only and (c1.pdf_name == c2.pdf_name) and (c1.page_num != c2.page_num):
                continue
            match = _compare_curve_pair(c1, c2, win_size=window_size)
            if match is None:
                continue

            abs_pr = abs(match["pearson_r"])
            abs_wr = abs(match["winsorized_r"])
            abs_sr = abs(match["spearman_r"])
            seg_len = int(match["seg_len"])

            is_l1 = (
                seg_len >= window_size
                and (abs_pr > l1_r_thresh or (match["max_window_r"] > l1_r_thresh + 0.02 and abs_pr > l1_r_thresh - 0.02))
                and abs_wr > (l1_r_thresh - 0.04)
                and abs_sr > (l1_r_thresh - 0.06)
            )
            tier = "L1" if is_l1 else "L2"

            if match["is_mirrored"]:
                cat = "vector_mirrored_noise_duplicate"
                mode_zh = "水平镜像高频噪声复用"
            elif match["is_inverted"]:
                cat = "vector_inverted_noise_duplicate"
                mode_zh = "垂直翻转高频噪声复用"
            else:
                cat = "vector_shared_noise_fingerprint"
                mode_zh = "共享高频随机噪声指纹"

            fid = _next_id("SPEC")
            plot_path_str: Optional[str] = None
            if p_dir is not None:
                plot_file = p_dir / f"{fid}_{c1.curve_id}_vs_{c2.curve_id}.png"
                plot_path_str = _plot_spectral_match(c1, c2, match, plot_file)

            x1_s = float(match["x1_t"][match["s1_start"]])
            x1_e = float(match["x1_t"][match["s1_end"] - 1])
            findings.append(
                ForensicFinding(
                    finding_id=fid,
                    tier=tier,
                    engine=ENGINE_NAME,
                    category=cat,
                    title=f"Spectral {cat}: {c1.curve_id} vs {c2.curve_id} (r={match['pearson_r']:.4f}, N={seg_len})",
                    summary_zh=(
                        f"在 PDF 矢量曲线 {c1.pdf_name} 第 {c1.page_num} 页 {c1.curve_id}（颜色 {c1.color_hex}）与 "
                        f"{c2.pdf_name} 第 {c2.page_num} 页 {c2.curve_id}（颜色 {c2.color_hex}）之间检测到"
                        f"「{mode_zh}」：经 Savitzky-Golay 剥离宏观峰形后，连续 {seg_len} 个采样点"
                        f"（滞后 lag={match['lag']} pts）的高频噪声残差皮尔逊相关系数 r = {match['pearson_r']:.4f}"
                        f"（Spearman ρ = {match['spearman_r']:.4f}，抗异常值 Winsorized r = {match['winsorized_r']:.4f}）。"
                    ),
                    location={
                        "curve_a": {
                            "curve_id": c1.curve_id,
                            "pdf": c1.pdf_name,
                            "page": c1.page_num,
                            "color": c1.color_hex,
                            "matched_x_range_pt": [round(x1_s, 2), round(x1_e, 2)],
                        },
                        "curve_b": {
                            "curve_id": c2.curve_id,
                            "pdf": c2.pdf_name,
                            "page": c2.page_num,
                            "color": c2.color_hex,
                        },
                        "cross_page": c1.page_num != c2.page_num,
                        "cross_pdf": c1.pdf_name != c2.pdf_name,
                    },
                    metrics={
                        "pearson_r": round(match["pearson_r"], 6),
                        "spearman_r": round(match["spearman_r"], 6),
                        "winsorized_r": round(match["winsorized_r"], 6),
                        "max_window_r": round(match["max_window_r"], 6),
                        "zero_crossing_rate_min": round(match["zcr_min"], 4),
                        "segment_n_points": seg_len,
                        "lag_points": int(match["lag"]),
                        "lag_dx_pt": round(float(match["lag"] * match["dx_pt"]), 3),
                        "amplitude_scale": round(float(match["scale"]), 4),
                        "is_mirrored": bool(match["is_mirrored"]),
                        "is_inverted": bool(match["is_inverted"]),
                    },
                    evidence_plot=plot_path_str,
                )
            )

    # 2. Artificial dead-flat zero-noise segment detection inside noisy curves
    for c in all_curves:
        flat_info = _detect_flat_zero_noise_segments(c)
        if flat_info is None:
            continue
        fid = _next_id("FLAT")
        tier = "L1" if (flat_info["roughness_contrast"] >= 100.0 and flat_info["x_span_fraction"] >= 0.10) else "L2"
        plot_path_str = None
        if p_dir is not None:
            plot_file = p_dir / f"{fid}_{c.curve_id}_flat.png"
            plot_path_str = _plot_flat_segment(c, flat_info, plot_file)
        findings.append(
            ForensicFinding(
                finding_id=fid,
                tier=tier,
                engine=ENGINE_NAME,
                category="vector_flat_zero_noise_segment",
                title=f"Dead-flat zero-noise segment in {c.curve_id} ({flat_info['flat_vertices']} vertices)",
                summary_zh=(
                    f"矢量谱图曲线 {c.pdf_name} 第 {c.page_num} 页 {c.curve_id}（颜色 {c.color_hex}）"
                    f"在 X ∈ [{flat_info['x_start']:.1f}, {flat_info['x_end']:.1f}] pt 区间存在连续 "
                    f"{flat_info['flat_vertices']} 个顶点的完全零噪声死平直线段（占总宽 "
                    f"{flat_info['x_span_fraction']*100:.1f}%），而曲线其余区段噪声幅度为其 "
                    f"{flat_info['roughness_contrast']:.1f} 倍，疑似人工抹平或直线拼接。"
                ),
                location={
                    "curve_id": c.curve_id,
                    "pdf": c.pdf_name,
                    "page": c.page_num,
                    "color": c.color_hex,
                    "x_range_pt": [round(flat_info["x_start"], 2), round(flat_info["x_end"], 2)],
                },
                metrics=flat_info,
                evidence_plot=plot_path_str,
            )
        )

    # 3. Vector scatter plot point-cloud exact & translation-shifted overlap detection
    n_sc = len(all_scatter)
    sc_same_page_only = n_sc > 50
    for i in range(n_sc):
        ga = all_scatter[i]
        for j in range(i + 1, n_sc):
            gb = all_scatter[j]
            if sc_same_page_only and (ga.pdf_name == gb.pdf_name) and (ga.page_num != gb.page_num):
                continue
            ov = _detect_scatter_overlap(ga, gb)
            if ov is None:
                continue
            fid = _next_id("SCAT")
            plot_path_str = None
            if p_dir is not None:
                plot_file = p_dir / f"{fid}_{ga.group_id}_vs_{gb.group_id}.png"
                plot_path_str = _plot_scatter_overlap(ga, gb, ov, plot_file)
            shift_desc = (
                "坐标完全重合"
                if ov["is_exact"]
                else f"经刚体平移 ({ov['dx']:.2f}, {ov['dy']:.2f}) pt 后点云高度重合"
            )
            findings.append(
                ForensicFinding(
                    finding_id=fid,
                    tier="L1",
                    engine=ENGINE_NAME,
                    category="vector_scatter_point_cloud_overlap",
                    title=f"Scatter point-cloud overlap: {ga.group_id} vs {gb.group_id} ({ov['matched_count']} pts)",
                    summary_zh=(
                        f"在矢量散点图分组 {ga.pdf_name} 第 {ga.page_num} 页 {ga.group_id}（{ga.color_key}，n={len(ga.points)}）与 "
                        f"{gb.pdf_name} 第 {gb.page_num} 页 {gb.group_id}（{gb.color_key}，n={len(gb.points)}）之间检测到"
                        f"{shift_desc}：共精确匹配 {ov['matched_count']} 个散点（占较小分组 "
                        f"{ov['match_ratio']*100:.1f}%，RMS 残差仅 {ov['rms_residual_pt']:.3f} pt）。"
                    ),
                    location={
                        "group_a": {
                            "group_id": ga.group_id,
                            "pdf": ga.pdf_name,
                            "page": ga.page_num,
                            "panel_id": ga.panel_id,
                            "color_key": ga.color_key,
                            "n_points": len(ga.points),
                        },
                        "group_b": {
                            "group_id": gb.group_id,
                            "pdf": gb.pdf_name,
                            "page": gb.page_num,
                            "panel_id": gb.panel_id,
                            "color_key": gb.color_key,
                            "n_points": len(gb.points),
                        },
                    },
                    metrics={
                        "dx_pt": round(ov["dx"], 4),
                        "dy_pt": round(ov["dy"], 4),
                        "is_exact_overlap": bool(ov["is_exact"]),
                        "matched_count": int(ov["matched_count"]),
                        "match_ratio": round(ov["match_ratio"], 4),
                        "rms_residual_pt": round(ov["rms_residual_pt"], 4),
                    },
                    evidence_plot=plot_path_str,
                )
            )

    findings = sort_findings(findings)
    return {
        "engine": ENGINE_NAME,
        "pdfs_audited": [m["pdf_name"] for m in pdf_metas],
        "parse_errors": parse_errors,
        "pdf_summaries": pdf_metas,
        "curve_inventory": [
            {
                "curve_id": c.curve_id,
                "pdf": c.pdf_name,
                "page": c.page_num,
                "color": c.color_hex,
                "n_vertices": len(c.x),
                "x_span_pt": round(c.x_span, 2),
                "y_span_pt": round(c.y_span, 2),
            }
            for c in all_curves
        ],
        "scatter_inventory": [
            {
                "group_id": g.group_id,
                "pdf": g.pdf_name,
                "page": g.page_num,
                "panel_id": g.panel_id,
                "color_key": g.color_key,
                "shape": g.shape_class,
                "n_points": len(g.points),
            }
            for g in all_scatter
        ],
        "summary": summarize_findings(findings),
        "findings": [f.to_dict() for f in findings],
        "_finding_objects": findings,
    }


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="PDF Vector Spectral & Scatter Forensic Engine")
    parser.add_argument("pdfs", nargs="+", help="One or more PDF files")
    parser.add_argument("--plots-dir", default=None, help="Output directory for forensic overlay PNGs")
    parser.add_argument("--out-json", default=None, help="Optional JSON output path")
    args = parser.parse_args()

    res = audit_pdf_vectors(args.pdfs, plots_dir=args.plots_dir)
    res.pop("_finding_objects", None)
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        print(json.dumps(res["summary"], ensure_ascii=False, indent=2))
