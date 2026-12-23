"""Lossless PDF image extraction and compound-figure sub-panel splitting."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from .runtime_config import (
    PanelRecord,
    apply_env_guardrails,
    compute_pixel_sha256,
    imread_unicode,
    imwrite_unicode,
)

apply_env_guardrails()

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import pymupdf  # noqa: E402

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}


def _sanitize_id(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "_", text).strip("_")
    return cleaned[:80] if cleaned else "item"


def _detect_uniform_canvas(gray: np.ndarray) -> Optional[Tuple[float, float]]:
    """Detect whether the image sits on a flat uniform white/black figure canvas.

    Returns ``(bg_value, max_tol)`` if the border is strongly uniform, else ``None``.
    """
    h, w = gray.shape[:2]
    if h < 64 or w < 64:
        return None

    border_px = np.concatenate(
        [
            gray[0, :],
            gray[-1, :],
            gray[:, 0],
            gray[:, -1],
            gray[min(2, h - 1), :],
            gray[max(0, h - 3), :],
        ]
    )
    med = float(np.median(border_px))
    mad = float(np.median(np.abs(border_px.astype(np.float32) - med)))

    # Pure white scientific figure canvas (typical PDF multi-panel layout)
    if med >= 246.0 and mad <= 2.0:
        return (255.0, 9.0)
    # Pure flat black canvas (e.g., stitched black-gutter fluorescence composite)
    if med <= 2.0 and mad <= 0.5:
        return (0.0, 2.0)
    return None


def _find_gutter_runs(
    is_gutter_line: np.ndarray,
    min_gutter_px: int,
    min_segment_px: int,
) -> List[Tuple[int, int]]:
    """Find interior gutter runs (start, end_exclusive) that split a 1D axis cleanly."""
    n = len(is_gutter_line)
    runs: List[Tuple[int, int]] = []
    in_run = False
    start = 0

    for i, flag in enumerate(is_gutter_line):
        if flag and not in_run:
            in_run = True
            start = i
        elif not flag and in_run:
            in_run = False
            if (i - start) >= min_gutter_px:
                runs.append((start, i))
    if in_run and (n - start) >= min_gutter_px:
        runs.append((start, n))

    # Keep only interior gutters that leave valid segments on both sides
    interior: List[Tuple[int, int]] = []
    for s, e in runs:
        if s >= min_segment_px and (n - e) >= min_segment_px:
            interior.append((s, e))
    return interior


def _has_facs_dot_cloud(gray: np.ndarray) -> bool:
    """Return True if a white-canvas plot contains a scattered FACS dot cloud (many tiny isolated dots)."""
    h, w = gray.shape[:2]
    if min(h, w) < 150:
        return False
    # Crop interior away from axes/labels
    ix0, iy0 = int(w * 0.16), int(h * 0.12)
    ix1, iy1 = int(w * 0.90), int(h * 0.82)
    interior = gray[iy0:iy1, ix0:ix1]
    if interior.size == 0:
        return False
    dark = (interior < 210).astype(np.uint8)
    num_labels, _, stats, _ = cv2.connectedComponentsWithStats(dark, connectivity=8)
    if num_labels <= 1:
        return False
    areas = stats[1:, cv2.CC_STAT_AREA]
    # FACS scatter plots have dozens/hundreds of tiny isolated 1-25 px dot events
    tiny_dots = int(np.sum((areas >= 1) & (areas <= 25)))
    return tiny_dots >= 45


def _is_non_data_graphic(img_bgr: np.ndarray) -> bool:
    """Reject blank bitmaps, bar/line charts, text legends, and flat vector graphics.

    Preserves Western blots, gels, microscopy, fluorescence, histology, TEM/SEM, and FACS dot plots.
    """
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY) if img_bgr.ndim == 3 else img_bgr
    if float(np.std(gray)) < 4.5:
        return True
    white_frac = float(np.mean(gray >= 244))
    black_frac = float(np.mean(gray <= 45))
    midtone_frac = float(np.mean((gray > 50) & (gray < 236)))

    # Pure white-canvas text/table bitmap with virtually no photographic midtones
    if white_frac >= 0.90 and midtone_frac < 0.025:
        return True

    # White-canvas bar chart, line plot, legend box, or schematic diagram:
    # >= 52% pure white AND bimodal/flat (low photographic midtones < 18%) AND NOT a FACS dot cloud!
    if white_frac >= 0.52 and midtone_frac < 0.18:
        if not _has_facs_dot_cloud(gray):
            return True

    # Flat quantized-color schematic/colored bar chart on white background
    if white_frac >= 0.55 and img_bgr.ndim == 3 and not _has_facs_dot_cloud(gray):
        q = (img_bgr[::2, ::2] // 32).astype(np.int32)
        codes = q[:, :, 0] * 64 + q[:, :, 1] * 8 + q[:, :, 2]
        counts = np.bincount(codes.ravel(), minlength=512)
        top6_frac = float(np.sort(counts)[-6:].sum()) / max(float(codes.size), 1.0)
        if top6_frac >= 0.93:
            return True

    # Flat vector illustration / BioRender cartoon / Venn diagram on white background:
    # Real photography & Western blots have continuous film/sensor noise; cartoons are >= 80% zero-gradient flat fills.
    if white_frac >= 0.25 and not _has_facs_dot_cloud(gray):
        gx = cv2.Sobel(gray.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3)
        gy = cv2.Sobel(gray.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3)
        gmag = np.sqrt(gx * gx + gy * gy)
        flat_frac = float(np.mean(gmag <= 1.5))
        if flat_frac >= 0.80:
            return True

    return False


def _strip_white_text_banners(
    gray: np.ndarray,
    box: Tuple[int, int, int, int],
    min_dim: int,
) -> Tuple[int, int, int, int]:
    """Strip pure-white outer text header/footer strips (e.g. 'mTor', 'α-syn') glued to dark/photo panels."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    w = x1 - x0
    if h < min_dim + 20 or w < min_dim:
        return box

    crop = gray[y0:y1, x0:x1]
    row_white_frac = (crop >= 244).mean(axis=1)
    # Only strip when the main interior body is NOT a pure-white chart/canvas
    core_white = float(row_white_frac[int(h * 0.25) : int(h * 0.75)].mean())
    if core_white >= 0.50:
        return box

    max_strip = int(h * 0.26)
    new_y0, new_y1 = y0, y1

    # Top white banner: starts with white text rows (>= 0.62 white) ending at a crisp transition to photo (< 0.35 white)
    if float(row_white_frac[: max(8, int(h * 0.08))].mean()) >= 0.65:
        non_white = np.where(row_white_frac[:max_strip] < 0.35)[0]
        if len(non_white) > 0:
            cut = int(non_white[0])
            if 10 <= cut <= max_strip and (y1 - (y0 + cut)) >= min_dim:
                new_y0 = y0 + cut

    # Bottom white banner
    if float(row_white_frac[h - max(8, int(h * 0.08)) :].mean()) >= 0.65:
        tail = row_white_frac[h - max_strip :]
        non_white = np.where(tail < 0.35)[0]
        if len(non_white) > 0:
            cut_from_top = (h - max_strip) + int(non_white[-1]) + 1
            if 10 <= (h - cut_from_top) <= max_strip and ((y0 + cut_from_top) - new_y0) >= min_dim:
                new_y1 = y0 + cut_from_top

    return (x0, new_y0, x1, new_y1)


def _trim_uniform_margin(
    gray: np.ndarray,
    box: Tuple[int, int, int, int],
    bg_val: float,
    tol: float,
) -> Tuple[int, int, int, int]:
    """Tightly trim uniform canvas margins around a candidate sub-panel box."""
    x0, y0, x1, y1 = box
    crop = gray[y0:y1, x0:x1]
    if crop.size == 0:
        return box
    fg = np.abs(crop.astype(np.float32) - bg_val) > tol
    ys = np.where(fg.any(axis=1))[0]
    xs = np.where(fg.any(axis=0))[0]
    if len(ys) == 0 or len(xs) == 0:
        return box
    return (
        x0 + int(xs[0]),
        y0 + int(ys[0]),
        x0 + int(xs[-1]) + 1,
        y0 + int(ys[-1]) + 1,
    )


def _is_valid_subpanel(
    gray: np.ndarray,
    box: Tuple[int, int, int, int],
    bg_val: float,
    tol: float,
    min_dim: int,
) -> bool:
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    if w < min_dim or h < min_dim:
        return False
    crop = gray[y0:y1, x0:x1]
    if float(np.std(crop)) < 5.5:
        return False
    fg_frac = float(np.mean(np.abs(crop.astype(np.float32) - bg_val) > tol))
    if fg_frac < 0.06:
        return False
    # Reject ultra-thin strips (e.g., standalone colorbars or text headers)
    aspect = max(w / max(h, 1), h / max(w, 1))
    if aspect > 9.0:
        return False
    return True


def _recursive_projection_split(
    gray: np.ndarray,
    box: Tuple[int, int, int, int],
    bg_val: float,
    tol: float,
    min_dim: int,
    min_gutter_px: int,
    depth: int,
    max_depth: int,
) -> List[Tuple[int, int, int, int]]:
    """Recursively split a compound figure along uniform whitespace/black gutters."""
    box = _trim_uniform_margin(gray, box, bg_val, tol)
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    if depth >= max_depth or (w < 2 * min_dim + min_gutter_px and h < 2 * min_dim + min_gutter_px):
        return [box]

    crop = gray[y0:y1, x0:x1].astype(np.float32)
    is_bg = np.abs(crop - bg_val) <= tol

    # A gutter row/col must be >= 96% uniform canvas color AND have tiny std
    row_bg_frac = is_bg.mean(axis=1)
    row_std = crop.std(axis=1)
    is_h_gutter = (row_bg_frac >= 0.96) & (row_std <= max(2.5, tol * 0.45))

    col_bg_frac = is_bg.mean(axis=0)
    col_std = crop.std(axis=0)
    is_v_gutter = (col_bg_frac >= 0.96) & (col_std <= max(2.5, tol * 0.45))

    h_runs = _find_gutter_runs(is_h_gutter, min_gutter_px, min_dim)
    v_runs = _find_gutter_runs(is_v_gutter, min_gutter_px, min_dim)

    if not h_runs and not v_runs:
        return [box]

    # Prefer the axis with the wider/clearer gutter separation
    best_h = max((e - s for s, e in h_runs), default=0)
    best_v = max((e - s for s, e in v_runs), default=0)

    children: List[Tuple[int, int, int, int]] = []
    if best_h >= best_v and h_runs:
        prev = 0
        cuts = h_runs + [(h, h)]
        for s, e in cuts:
            if s - prev >= min_dim:
                cand = (x0, y0 + prev, x1, y0 + s)
                cand = _trim_uniform_margin(gray, cand, bg_val, tol)
                if _is_valid_subpanel(gray, cand, bg_val, tol, min_dim):
                    children.append(cand)
            prev = e
    elif v_runs:
        prev = 0
        cuts = v_runs + [(w, w)]
        for s, e in cuts:
            if s - prev >= min_dim:
                cand = (x0 + prev, y0, x0 + s, y1)
                cand = _trim_uniform_margin(gray, cand, bg_val, tol)
                if _is_valid_subpanel(gray, cand, bg_val, tol, min_dim):
                    children.append(cand)
            prev = e

    if len(children) < 2:
        return [box]

    result: List[Tuple[int, int, int, int]] = []
    for child in children:
        result.extend(
            _recursive_projection_split(
                gray,
                child,
                bg_val=bg_val,
                tol=tol,
                min_dim=min_dim,
                min_gutter_px=min_gutter_px,
                depth=depth + 1,
                max_depth=max_depth,
            )
        )
    return result


def _contour_panel_fallback(
    gray: np.ndarray,
    bg_val: float,
    tol: float,
    min_dim: int,
) -> List[Tuple[int, int, int, int]]:
    """Fallback contour splitter for staggered compound figures without full-span gutters."""
    h, w = gray.shape[:2]
    fg = (np.abs(gray.astype(np.float32) - bg_val) > max(tol + 3.0, 12.0)).astype(np.uint8) * 255
    # Light closing joins nearby internal elements inside a panel without bridging panel gutters
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    closed = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boxes: List[Tuple[int, int, int, int]] = []
    total_fg = float(np.count_nonzero(fg)) + 1e-6

    covered_fg = 0.0
    for cnt in contours:
        x, y, cw, ch = cv2.boundingRect(cnt)
        cand = (x, y, x + cw, y + ch)
        if not _is_valid_subpanel(gray, cand, bg_val, tol, min_dim):
            continue
        # Ensure panel is reasonably rectangular/filled (avoid splitting sparse dots into blobs)
        rect_area = float(cw * ch)
        if rect_area > 0.90 * float(w * h):
            continue
        fill_ratio = float(cv2.contourArea(cnt)) / max(rect_area, 1.0)
        if fill_ratio < 0.45:
            continue
        boxes.append(cand)
        covered_fg += float(np.count_nonzero(fg[y : y + ch, x : x + cw]))

    if len(boxes) < 2 or (covered_fg / total_fg) < 0.35:
        return []
    return boxes


def _sort_reading_order(boxes: Sequence[Tuple[int, int, int, int]]) -> List[Tuple[int, int, int, int]]:
    """Sort bounding boxes top-to-bottom by row band, then left-to-right."""
    if not boxes:
        return []
    heights = [b[3] - b[1] for b in boxes]
    row_tol = max(20.0, float(np.median(heights)) * 0.45)
    sorted_y = sorted(boxes, key=lambda b: (b[1], b[0]))
    rows: List[List[Tuple[int, int, int, int]]] = []
    for box in sorted_y:
        if not rows:
            rows.append([box])
            continue
        ref_y = float(np.mean([b[1] for b in rows[-1]]))
        if abs(box[1] - ref_y) <= row_tol:
            rows[-1].append(box)
        else:
            rows.append([box])
    ordered: List[Tuple[int, int, int, int]] = []
    for row in rows:
        ordered.extend(sorted(row, key=lambda b: b[0]))
    return ordered


def split_compound_figure(
    img_bgr: np.ndarray,
    min_subpanel_dim: int = 96,
    min_gutter_px: int = 2,
    max_depth: int = 4,
    enable_contour_fallback: bool = True,
) -> List[Tuple[int, int, int, int]]:
    """Detect and split a compound scientific figure into sub-panel bounding boxes.

    Returns a list of ``(x0, y0, x1, y1)`` pixel bounding boxes. If the image is a
    single standalone panel (no valid gutters), returns an empty list (caller keeps whole).
    """
    h, w = img_bgr.shape[:2]
    if max(h, w) < 2 * min_subpanel_dim + min_gutter_px:
        return []

    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY) if img_bgr.ndim == 3 else img_bgr
    canvas = _detect_uniform_canvas(gray)
    if canvas is None:
        return []

    bg_val, tol = canvas
    boxes = _recursive_projection_split(
        gray,
        box=(0, 0, w, h),
        bg_val=bg_val,
        tol=tol,
        min_dim=min_subpanel_dim,
        min_gutter_px=min_gutter_px,
        depth=0,
        max_depth=max_depth,
    )

    if len(boxes) < 2 and enable_contour_fallback and bg_val >= 245.0:
        boxes = _contour_panel_fallback(gray, bg_val=bg_val, tol=tol, min_dim=min_subpanel_dim)

    if len(boxes) < 2:
        return []

    cleaned: List[Tuple[int, int, int, int]] = []
    for b in boxes:
        sb = _strip_white_text_banners(gray, b, min_dim=min_subpanel_dim)
        if _is_valid_subpanel(gray, sb, bg_val=bg_val, tol=tol, min_dim=min_subpanel_dim):
            cleaned.append(sb)
    if len(cleaned) < 2:
        return []
    return _sort_reading_order(cleaned)


def _decode_pdf_image_lossless(
    doc: pymupdf.Document,
    xref: int,
    smask: int,
) -> Tuple[Optional[np.ndarray], str, str]:
    """Extract an embedded PDF raster image losslessly as BGR uint8 numpy array.

    Returns ``(img_bgr, original_ext, raw_bytes_sha256)``.
    """
    raw_info = doc.extract_image(xref)
    if not raw_info or "image" not in raw_info:
        return None, "", ""

    raw_bytes: bytes = raw_info["image"]
    ext = str(raw_info.get("ext", "png")).lower()
    raw_sha256 = hashlib.sha256(raw_bytes).hexdigest()

    # If there is an alpha soft-mask or CMYK/special colorspace, use PyMuPDF Pixmap
    cs_name = str(raw_info.get("colorspace", "")).lower()
    if smask and smask > 0:
        base_pix = pymupdf.Pixmap(doc, xref)
        mask_pix = pymupdf.Pixmap(doc, smask)
        if base_pix.n - base_pix.alpha != 3:
            base_pix = pymupdf.Pixmap(pymupdf.csRGB, base_pix)
        rgba_pix = pymupdf.Pixmap(base_pix, mask_pix)
        arr = np.frombuffer(rgba_pix.samples, dtype=np.uint8).reshape(rgba_pix.height, rgba_pix.width, rgba_pix.n)
        rgb = arr[:, :, :3].astype(np.float32)
        alpha = (arr[:, :, 3:4].astype(np.float32)) / 255.0
        comp = np.clip(rgb * alpha + 255.0 * (1.0 - alpha), 0, 255).astype(np.uint8)
        return cv2.cvtColor(comp, cv2.COLOR_RGB2BGR), ext, raw_sha256

    if "cmyk" in cs_name:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.Pixmap(doc, xref))
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
        return cv2.cvtColor(arr[:, :, :3], cv2.COLOR_RGB2BGR), ext, raw_sha256

    buf = np.frombuffer(raw_bytes, dtype=np.uint8)
    img_bgr = cv2.imdecode(buf, cv2.IMREAD_COLOR)
    if img_bgr is None:
        # Fallback to PyMuPDF Pixmap decoder (handles JBIG2 / CCITT / JPX etc.)
        pix = pymupdf.Pixmap(doc, xref)
        if pix.n not in (1, 3, 4):
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
        if pix.n == 1:
            img_bgr = cv2.cvtColor(arr[:, :, 0], cv2.COLOR_GRAY2BGR)
        elif pix.n == 3:
            img_bgr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
        else:
            img_bgr = cv2.cvtColor(arr[:, :, :3], cv2.COLOR_RGB2BGR)

    return img_bgr, ext, raw_sha256


def _register_image_with_optional_split(
    img_bgr: np.ndarray,
    base_panel_id: str,
    paper_id: str,
    source_file: str,
    output_dir: Path,
    page: int,
    parent_bbox: Tuple[float, float, float, float],
    split_compound: bool,
    min_subpanel_dim: int,
    pdf_xref: Optional[int] = None,
    extra_meta: Optional[Dict] = None,
) -> List[PanelRecord]:
    """Save whole image or its split sub-panels and emit PanelRecord entries."""
    h, w = img_bgr.shape[:2]
    rgb_full = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    full_sha = compute_pixel_sha256(rgb_full)

    sub_boxes = (
        split_compound_figure(img_bgr, min_subpanel_dim=min_subpanel_dim)
        if split_compound
        else []
    )

    records: List[PanelRecord] = []
    if len(sub_boxes) >= 2:
        # Save parent figure reference for traceability (not indexed as duplicate of its own children)
        parent_out = output_dir / "parents" / f"{base_panel_id}.png"
        imwrite_unicode(parent_out, img_bgr)

        px0, py0, px1, py1 = parent_bbox
        scale_x = (px1 - px0) / max(float(w), 1.0)
        scale_y = (py1 - py0) / max(float(h), 1.0)

        for idx, (x0, y0, x1, y1) in enumerate(sub_boxes, start=1):
            sub_bgr = img_bgr[y0:y1, x0:x1]
            if _is_non_data_graphic(sub_bgr):
                continue
            sub_rgb = cv2.cvtColor(sub_bgr, cv2.COLOR_BGR2RGB)
            sub_id = f"{base_panel_id}_sub{idx:02d}"
            sub_path = output_dir / "panels" / f"{sub_id}.png"
            imwrite_unicode(sub_path, sub_bgr)

            mapped_bbox = (
                round(px0 + x0 * scale_x, 2),
                round(py0 + y0 * scale_y, 2),
                round(px0 + x1 * scale_x, 2),
                round(py0 + y1 * scale_y, 2),
            )
            sub_extra = dict(extra_meta or {})
            sub_extra["subpanel_px_bbox"] = [int(x0), int(y0), int(x1), int(y1)]
            sub_extra["parent_image_path"] = str(parent_out)
            sub_extra["parent_sha256"] = full_sha

            records.append(
                PanelRecord(
                    panel_id=sub_id,
                    paper_id=paper_id,
                    source_file=source_file,
                    image_path=str(sub_path),
                    page=page,
                    bbox=mapped_bbox,
                    width=int(x1 - x0),
                    height=int(y1 - y0),
                    sha256=compute_pixel_sha256(sub_rgb),
                    is_subpanel=True,
                    parent_panel_id=base_panel_id,
                    pdf_xref=pdf_xref,
                    extra=sub_extra,
                )
            )
    else:
        if _is_non_data_graphic(img_bgr):
            return []
        panel_path = output_dir / "panels" / f"{base_panel_id}.png"
        imwrite_unicode(panel_path, img_bgr)
        records.append(
            PanelRecord(
                panel_id=base_panel_id,
                paper_id=paper_id,
                source_file=source_file,
                image_path=str(panel_path),
                page=page,
                bbox=tuple(round(float(v), 2) for v in parent_bbox),
                width=int(w),
                height=int(h),
                sha256=full_sha,
                is_subpanel=False,
                parent_panel_id=None,
                pdf_xref=pdf_xref,
                extra=dict(extra_meta or {}),
            )
        )
    return records


def extract_panels_from_pdf(
    pdf_path: str | Path,
    output_dir: str | Path,
    paper_id: Optional[str] = None,
    split_compound: bool = True,
    min_dim: int = 88,
    min_subpanel_dim: int = 96,
    filter_pdf_boilerplate: bool = True,
) -> List[PanelRecord]:
    """Losslessly extract embedded raster images from a PDF and optionally split panels.

    Automatically filters recurring publisher logos, headers/footers, tiny icons (< 88px or < 28pt),
    and full-page alpha watermarks (e.g., RETRACTED / DRAFT overlays).
    """
    pdf_p = Path(pdf_path).resolve()
    out_p = Path(output_dir).resolve()
    out_p.mkdir(parents=True, exist_ok=True)
    pid = _sanitize_id(paper_id or pdf_p.stem)

    doc = pymupdf.open(str(pdf_p))
    records: List[PanelRecord] = []
    seen_placements = set()
    decoded_cache: Dict[int, Tuple[Optional[np.ndarray], str, str]] = {}

    try:
        # Pre-scan PDF to identify boilerplate xrefs (logos/headers/watermarks repeated across pages)
        boilerplate_xrefs = set()
        if filter_pdf_boilerplate and len(doc) >= 2:
            xref_pages: Dict[int, set] = {}
            xref_rects: Dict[int, List[Tuple[int, float, float, float, float, float, float]]] = {}
            xref_smask: Dict[int, int] = {}
            for p_idx in range(len(doc)):
                page = doc[p_idx]
                pw, ph = max(float(page.rect.width), 1.0), max(float(page.rect.height), 1.0)
                for info in page.get_images(full=True):
                    x = int(info[0])
                    xref_smask[x] = int(info[1])
                    xref_pages.setdefault(x, set()).add(p_idx + 1)
                    for r in page.get_image_rects(x):
                        xref_rects.setdefault(x, []).append(
                            (p_idx + 1, float(r.x0), float(r.y0), float(r.width), float(r.height), pw, ph)
                        )
            for x, pages_set in xref_pages.items():
                if len(pages_set) >= 3:
                    boilerplate_xrefs.add(x)
                    continue
                rects_list = xref_rects.get(x, [])
                # Full-page alpha overlay watermark (e.g., "RETRACTED" banner across entire page)
                if xref_smask.get(x, 0) > 0 and any(
                    (rw / pw >= 0.80 and rh / ph >= 0.80) for _, _, _, rw, rh, pw, ph in rects_list
                ):
                    boilerplate_xrefs.add(x)
                    continue
                # Repeated at identical page coordinates across >= 2 distinct pages (header/footer logo)
                if len(pages_set) >= 2 and len(rects_list) >= 2:
                    same_pos = False
                    for i_r in range(len(rects_list)):
                        for j_r in range(i_r + 1, len(rects_list)):
                            if rects_list[i_r][0] != rects_list[j_r][0]:
                                if (
                                    abs(rects_list[i_r][1] - rects_list[j_r][1]) <= 8.0
                                    and abs(rects_list[i_r][2] - rects_list[j_r][2]) <= 8.0
                                ):
                                    same_pos = True
                                    break
                        if same_pos:
                            break
                    if same_pos:
                        boilerplate_xrefs.add(x)

        for page_idx in range(len(doc)):
            page = doc[page_idx]
            page_num = page_idx + 1
            pw, ph = max(float(page.rect.width), 1.0), max(float(page.rect.height), 1.0)
            img_infos = page.get_images(full=True)

            for img_idx, info in enumerate(img_infos, start=1):
                xref = int(info[0])
                smask = int(info[1])
                if xref in boilerplate_xrefs:
                    continue
                if xref not in decoded_cache:
                    decoded_cache[xref] = _decode_pdf_image_lossless(doc, xref, smask)

                img_bgr, ext, raw_sha = decoded_cache[xref]
                if img_bgr is None:
                    continue
                h, w = img_bgr.shape[:2]
                if w < min_dim or h < min_dim or (w * h) < max(min_dim * min_dim, 10000):
                    continue
                # NOTE: Do NOT run _is_non_data_graphic before split_compound_figure, because
                # multi-panel compound PDF figures have large white gutters around real WBs/photos!

                rects = page.get_image_rects(xref)
                if not rects:
                    rects_tuples = [(0.0, 0.0, float(w), float(h))]
                else:
                    rects_tuples = []
                    for r in rects:
                        # Skip tiny PDF icons/badges (< 36pt; < 56pt on page 1 for CrossMark/journal logos)
                        if filter_pdf_boilerplate:
                            min_pt = 56.0 if page_num == 1 else 36.0
                            if min(float(r.width), float(r.height)) < min_pt:
                                continue
                            if smask > 0 and (float(r.width) / pw >= 0.80 and float(r.height) / ph >= 0.80):
                                continue
                        rects_tuples.append((r.x0, r.y0, r.x1, r.y1))
                    if not rects_tuples:
                        continue

                for rect_idx, rect in enumerate(rects_tuples, start=1):
                    place_key = (
                        page_num,
                        xref,
                        round(rect[0], 1),
                        round(rect[1], 1),
                        round(rect[2], 1),
                        round(rect[3], 1),
                    )
                    if place_key in seen_placements:
                        continue
                    seen_placements.add(place_key)

                    base_id = f"{pid}_p{page_num:02d}_img{img_idx:02d}_x{xref}_r{rect_idx}"
                    extra = {
                        "original_ext": ext,
                        "raw_bytes_sha256": raw_sha,
                        "smask": smask,
                    }
                    recs = _register_image_with_optional_split(
                        img_bgr=img_bgr,
                        base_panel_id=base_id,
                        paper_id=pid,
                        source_file=str(pdf_p),
                        output_dir=out_p,
                        page=page_num,
                        parent_bbox=rect,
                        split_compound=split_compound,
                        min_subpanel_dim=min_subpanel_dim,
                        pdf_xref=xref,
                        extra_meta=extra,
                    )
                    records.extend(recs)
    finally:
        doc.close()

    return records


def extract_panels_from_path(
    input_path: str | Path,
    output_dir: str | Path,
    split_compound: bool = True,
    min_dim: int = 64,
    min_subpanel_dim: int = 96,
    save_manifest: bool = True,
) -> List[PanelRecord]:
    """Extract panels from a single image/PDF or a folder of images and/or PDFs."""
    inp = Path(input_path).resolve()
    out = Path(output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)

    files: List[Path] = []
    if inp.is_file():
        files = [inp]
    elif inp.is_dir():
        for f in sorted(inp.rglob("*")):
            if f.is_file() and (f.suffix.lower() == ".pdf" or f.suffix.lower() in IMAGE_EXTENSIONS):
                files.append(f)
    else:
        raise FileNotFoundError(f"Input path does not exist: {inp}")

    records: List[PanelRecord] = []
    for idx, f in enumerate(files, start=1):
        suffix = f.suffix.lower()
        if suffix == ".pdf":
            recs = extract_panels_from_pdf(
                pdf_path=f,
                output_dir=out,
                paper_id=f.stem,
                split_compound=split_compound,
                min_dim=min_dim,
                min_subpanel_dim=min_subpanel_dim,
            )
            records.extend(recs)
        elif suffix in IMAGE_EXTENSIONS:
            img_bgr = imread_unicode(f, cv2.IMREAD_COLOR)
            if img_bgr is None:
                continue
            h, w = img_bgr.shape[:2]
            if w < min_dim or h < min_dim:
                continue

            paper_id = _sanitize_id(f.parent.name if inp.is_dir() and f.parent != inp else inp.stem)
            base_id = f"{idx:04d}_{_sanitize_id(f.stem)}"
            raw_sha = hashlib.sha256(f.read_bytes()).hexdigest()
            recs = _register_image_with_optional_split(
                img_bgr=img_bgr,
                base_panel_id=base_id,
                paper_id=paper_id,
                source_file=str(f),
                output_dir=out,
                page=0,
                parent_bbox=(0.0, 0.0, float(w), float(h)),
                split_compound=split_compound,
                min_subpanel_dim=min_subpanel_dim,
                pdf_xref=None,
                extra_meta={"original_ext": suffix.lstrip("."), "raw_bytes_sha256": raw_sha},
            )
            records.extend(recs)

    if save_manifest:
        manifest_path = out / "panels_manifest.json"
        manifest_path.write_text(
            json.dumps([r.to_dict() for r in records], indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    return records
