"""Unified GPU image forensic audit CLI & HTML/JSON visual evidence reporter."""

from __future__ import annotations

import argparse
import base64
import html
import json
import time
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from .geometric_matcher import (
    GPUGeometricMatcher,
    GeometricMatchResult,
    _pearson_ncc,
    extract_channel_gray,
)
from .gpu_embed_search import (
    DINOv2GPUExtractor,
    PanelVectorIndex,
    RetrievalCandidate,
    apply_dihedral_np,
    is_channel_informative,
)
from .panel_extractor import extract_panels_from_path
from .runtime_config import (
    AnomalyCategory,
    EvidenceTier,
    ForensicFinding,
    PanelRecord,
    apply_env_guardrails,
    clear_cuda_cache,
    configure_runtime,
    get_vram_stats_mb,
    imwrite_unicode,
    load_rgb_image,
    reset_peak_vram,
)
from .splice_clone_detector import (
    GPUCopyMoveDetector,
    IntraPanelAnalysisResult,
    analyze_intra_panel,
)

apply_env_guardrails()

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402


def _resize_height(img_rgb: np.ndarray, target_h: int) -> Tuple[np.ndarray, float]:
    h, w = img_rgb.shape[:2]
    if h == target_h:
        return img_rgb.copy(), 1.0
    scale = target_h / float(max(h, 1))
    nw = max(16, int(round(w * scale)))
    interp = cv2.INTER_AREA if scale < 1.0 else cv2.INTER_LINEAR
    return cv2.resize(img_rgb, (nw, target_h), interpolation=interp), scale


def _add_banner(img_rgb: np.ndarray, title: str, bg_color=(28, 34, 46)) -> np.ndarray:
    h, w = img_rgb.shape[:2]
    bar_h = 28
    canvas = np.zeros((h + bar_h, w, 3), dtype=np.uint8)
    canvas[:bar_h, :] = bg_color
    canvas[bar_h:, :] = img_rgb
    cv2.putText(
        canvas,
        title[:68],
        (8, 19),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.50,
        (240, 244, 248),
        1,
        cv2.LINE_AA,
    )
    return canvas


def _render_cross_panel_evidence(
    img_a_rgb: np.ndarray,
    img_b_rgb: np.ndarray,
    match: GeometricMatchResult,
    label_a: str,
    label_b: str,
    channel_a: str,
    channel_b: str,
    out_path: Path,
) -> None:
    """Create side-by-side annotated visual evidence with red boxes, keypoints, and overlap overlay."""
    target_h = 340
    vis_a, sa = _resize_height(img_a_rgb, target_h)
    vis_b, sb = _resize_height(img_b_rgb, target_h)

    # Draw red bounding boxes around verified matching regions
    if match.bbox_a:
        x0, y0, x1, y1 = [int(round(v * sa)) for v in match.bbox_a]
        cv2.rectangle(vis_a, (x0, y0), (x1, y1), (255, 35, 35), 3)
    if match.bbox_b:
        x0, y0, x1, y1 = [int(round(v * sb)) for v in match.bbox_b]
        cv2.rectangle(vis_b, (x0, y0), (x1, y1), (255, 35, 35), 3)

    gap = 18
    ha, wa = vis_a.shape[:2]
    hb, wb = vis_b.shape[:2]

    # Build 3rd diagnostic tile: warped overlay (R=A, G=Warped B) or single-channel comparison
    diag_tile = None
    if match.homography is not None:
        H = np.array(match.homography, dtype=np.float64)
        gb = extract_channel_gray(img_b_rgb, channel_b)
        ga = extract_channel_gray(img_a_rgb, channel_a)
        gb_ori = apply_dihedral_np(gb, match.orientation if match.orientation != "none" else "orig")
        warped_b = cv2.warpPerspective(gb_ori, H, (ga.shape[1], ga.shape[0]), flags=cv2.INTER_LINEAR)
        # Cyan/Magenta false-color overlay: matching pixels look neutral gray/white; mismatch looks cyan/magenta
        overlay = np.stack([ga, warped_b, warped_b], axis=2)
        diag_tile, _ = _resize_height(overlay, target_h)
        diag_label = f"Aligned Overlay ({channel_a}/{channel_b}, {match.orientation})"
    else:
        diag_label = "Direct Pixel Comparison"

    # Assemble A + B canvas to draw cross-image green keypoint match lines
    pair_canvas = np.full((target_h, wa + gap + wb, 3), 20, dtype=np.uint8)
    pair_canvas[:, :wa] = vis_a
    pair_canvas[:, wa + gap : wa + gap + wb] = vis_b

    for pt_a, pt_b in zip(match.inlier_pts_a[:50], match.inlier_pts_b[:50]):
        xa, ya = int(round(pt_a[0] * sa)), int(round(pt_a[1] * sa))
        xb, yb = int(round(pt_b[0] * sb)) + wa + gap, int(round(pt_b[1] * sb))
        if 0 <= xa < wa and 0 <= ya < target_h and wa + gap <= xb < wa + gap + wb and 0 <= yb < target_h:
            cv2.circle(pair_canvas, (xa, ya), 3, (0, 235, 90), -1)
            cv2.circle(pair_canvas, (xb, yb), 3, (0, 235, 90), -1)
            cv2.line(pair_canvas, (xa, ya), (xb, yb), (0, 220, 110), 1, cv2.LINE_AA)

    banner_pair = _add_banner(pair_canvas, f"A: {label_a}   |   B: {label_b}")

    if diag_tile is not None:
        banner_diag = _add_banner(diag_tile, diag_label, bg_color=(42, 30, 52))
        sep = np.full((banner_pair.shape[0], 10, 3), 240, dtype=np.uint8)
        full = np.concatenate([banner_pair, sep, banner_diag], axis=1)
    else:
        full = banner_pair

    imwrite_unicode(out_path, cv2.cvtColor(full, cv2.COLOR_RGB2BGR))


def _render_intra_panel_evidence(
    img_rgb: np.ndarray,
    intra: IntraPanelAnalysisResult,
    panel_label: str,
    out_path: Path,
) -> None:
    """Create 3-tile annotated intra-panel evidence: boxes/splices + contrast falsecolor + heatmap."""
    target_h = 320
    annot = img_rgb.copy()
    h, w = annot.shape[:2]

    # Draw detected splice seams in bright red dashed/solid lines
    for s in intra.splices:
        color = (255, 25, 25) if s.tier == "L1" else (255, 145, 0)
        if s.axis == "vertical":
            cv2.line(annot, (s.position, 0), (s.position, h - 1), color, 2)
            cv2.putText(
                annot,
                f"SPLICE x={s.position} ({s.tier})",
                (min(w - 140, max(4, s.position + 4)), 22),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.48,
                color,
                1,
                cv2.LINE_AA,
            )
        else:
            cv2.line(annot, (0, s.position), (w - 1, s.position), color, 2)
            cv2.putText(
                annot,
                f"SPLICE y={s.position} ({s.tier})",
                (8, min(h - 8, max(20, s.position - 6))),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.48,
                color,
                1,
                cv2.LINE_AA,
            )

    # Draw copy-move clone pairs (red source, cyan target, yellow linking arrow)
    for idx, cm in enumerate(intra.copy_moves, start=1):
        sx0, sy0, sx1, sy1 = cm.src_bbox
        dx0, dy0, dx1, dy1 = cm.dst_bbox
        cv2.rectangle(annot, (sx0, sy0), (sx1, sy1), (255, 30, 30), 2)
        cv2.rectangle(annot, (dx0, dy0), (dx1, dy1), (0, 220, 255), 2)
        c_src = ((sx0 + sx1) // 2, (sy0 + sy1) // 2)
        c_dst = ((dx0 + dx1) // 2, (dy0 + dy1) // 2)
        cv2.arrowedLine(annot, c_src, c_dst, (255, 230, 0), 2, tipLength=0.14)
        cv2.putText(
            annot,
            f"C{idx}",
            (sx0 + 2, max(14, sy0 - 4)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            (255, 30, 30),
            1,
            cv2.LINE_AA,
        )

    tile1, _ = _resize_height(annot, target_h)
    tile1 = _add_banner(tile1, f"Annotated: {panel_label}")

    fc = intra.falsecolor_contrast_rgb if intra.falsecolor_contrast_rgb is not None else img_rgb
    tile2, _ = _resize_height(fc, target_h)
    tile2 = _add_banner(tile2, "Extreme Contrast False-Color (TURBO)", bg_color=(45, 26, 48))

    if intra.copy_moves and intra.selfsim_heatmap_rgb is not None:
        hm = intra.selfsim_heatmap_rgb
        hm_title = "GPU DINOv2 Dense Self-Similarity Map"
    elif intra.lni_heatmap_rgb is not None:
        hm = intra.lni_heatmap_rgb
        hm_title = "Local Noise Inconsistency (SRM) Map"
    else:
        hm = intra.ela_heatmap_rgb if intra.ela_heatmap_rgb is not None else img_rgb
        hm_title = "Error Level Analysis (ELA) Map"

    tile3, _ = _resize_height(hm, target_h)
    tile3 = _add_banner(tile3, hm_title, bg_color=(24, 48, 42))

    sep = np.full((tile1.shape[0], 8, 3), 235, dtype=np.uint8)
    full = np.concatenate([tile1, sep, tile2, sep, tile3], axis=1)
    imwrite_unicode(out_path, cv2.cvtColor(full, cv2.COLOR_RGB2BGR))


def _check_channel_breakdown(
    img_a_rgb: np.ndarray,
    img_b_rgb: np.ndarray,
    match: GeometricMatchResult,
) -> Dict[str, float]:
    """Compute warped overlap NCC independently for each informative R/G/B channel."""
    if match.homography is None or img_a_rgb.ndim != 3 or img_b_rgb.ndim != 3:
        return {}
    H = np.array(match.homography, dtype=np.float64)
    ha, wa = img_a_rgb.shape[:2]
    ori = match.orientation if match.orientation != "none" else "orig"
    b_ori = apply_dihedral_np(img_b_rgb, ori)
    hb, wb = b_ori.shape[:2]

    ones = np.full((hb, wb), 255, dtype=np.uint8)
    wmask = cv2.warpPerspective(ones, H, (wa, ha), flags=cv2.INTER_NEAREST)
    valid = cv2.erode((wmask > 200).astype(np.uint8), np.ones((5, 5), np.uint8), iterations=1) > 0
    if int(valid.sum()) < 400:
        return {}

    breakdown: Dict[str, float] = {}
    for idx, cname in enumerate(("ch_R", "ch_G", "ch_B")):
        ca = img_a_rgb[:, :, idx]
        cb = b_ori[:, :, idx]
        if not (is_channel_informative(ca) and is_channel_informative(cb)):
            continue
        wb_ch = cv2.warpPerspective(cb, H, (wa, ha), flags=cv2.INTER_LINEAR)
        breakdown[cname] = round(_pearson_ncc(ca[valid], wb_ch[valid]), 4)
    return breakdown


def _active_fluorescence_channels(img_rgb: np.ndarray) -> set:
    """Return active color channels on a dark-background fluorescence image (ignoring white letters/arrows)."""
    if img_rgb.ndim != 3:
        return set()
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    if float(np.median(gray)) > 55.0:
        return set()

    r = img_rgb[:, :, 0].astype(np.int16)
    g = img_rgb[:, :, 1].astype(np.int16)
    b = img_rgb[:, :, 2].astype(np.int16)
    # Exclude neutral white/gray text labels ("E", "Q") and white arrows where R≈G≈B!
    chroma = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)
    colored_mask = chroma >= 24
    colored_count = int(colored_mask.sum())
    if colored_count < 120:
        return set()

    # Check which color channels actually carry significant chromatic signal (not white text)
    active = set()
    total_px = float(gray.size)
    for name, ch, others in (
        ("ch_R", r, np.minimum(g, b)),
        ("ch_G", g, np.minimum(r, b)),
        ("ch_B", b, np.minimum(r, g)),
    ):
        # Pixels where this channel contributes chromatically (exceeds min channel by >= 24 and intensity >= 40)
        contrib = colored_mask & ((ch - others) >= 24) & (ch >= 40)
        if int(contrib.sum()) >= max(80, int(0.0025 * total_px)) and (
            int(contrib.sum()) / float(colored_count) >= 0.03
        ):
            active.add(name)
    return active


def _is_dark_grayscale_single_channel(crop_rgb: np.ndarray) -> bool:
    """Detect colorblind-safe grayscale dark-background single-channel fluorescence panel."""
    if crop_rgb.ndim != 3:
        return True
    gray = cv2.cvtColor(crop_rgb, cv2.COLOR_RGB2GRAY)
    if float(np.median(gray)) > 60.0:
        return False
    r, g, b = crop_rgb[:, :, 0].astype(np.int16), crop_rgb[:, :, 1].astype(np.int16), crop_rgb[:, :, 2].astype(np.int16)
    chroma = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)
    return float(np.mean(chroma)) < 8.0 and float(np.percentile(chroma, 98.0)) < 22.0


def _is_legitimate_single_channel_vs_merge(
    img_a_rgb: np.ndarray,
    img_b_rgb: np.ndarray,
    rec_a: PanelRecord,
    rec_b: PanelRecord,
    match: GeometricMatchResult,
    ch_breakdown: Dict[str, float],
) -> bool:
    """Detect legitimate IF single/subset-channel (or grayscale single-channel) panel beside its Merge."""
    if rec_a.paper_id != rec_b.paper_id:
        return False
    same_figure = (
        (rec_a.parent_panel_id is not None and rec_a.parent_panel_id == rec_b.parent_panel_id)
        or (rec_a.page > 0 and rec_a.page == rec_b.page)
    )
    if not same_figure or match.orientation != "orig" or match.overlap_ratio_min < 0.35:
        return False

    # Inspect the actual matched overlapping sub-regions (handles unsplit [Green|Red] vs Merge!)
    crop_a = img_a_rgb
    crop_b = img_b_rgb
    if match.bbox_a:
        x0, y0, x1, y1 = match.bbox_a
        if (x1 - x0) >= 32 and (y1 - y0) >= 32:
            crop_a = img_a_rgb[max(0, y0) : y1 + 1, max(0, x0) : x1 + 1]
    if match.bbox_b:
        x0, y0, x1, y1 = match.bbox_b
        if (x1 - x0) >= 32 and (y1 - y0) >= 32:
            crop_b = img_b_rgb[max(0, y0) : y1 + 1, max(0, x0) : x1 + 1]

    act_a = _active_fluorescence_channels(crop_a)
    act_b = _active_fluorescence_channels(crop_b)

    # Case 1: Colorblind-safe dark grayscale single-channel beside its multi-channel chromatic Merge
    # (standard in Nature/Cell/PLOS Biol since 2023: grayscale channel + Magenta/Green/Blue Merge).
    gray_a = _is_dark_grayscale_single_channel(crop_a)
    gray_b = _is_dark_grayscale_single_channel(crop_b)
    if gray_a and len(act_b) >= 2:
        if any(ch_breakdown.get(ch, 0.0) >= 0.72 for ch in act_b) or match.overlap_ncc >= 0.72:
            return True
    if gray_b and len(act_a) >= 2:
        if any(ch_breakdown.get(ch, 0.0) >= 0.72 for ch in act_a) or match.overlap_ncc >= 0.72:
            return True

    if not act_a or not act_b:
        return False

    # Case 2: Strict channel subset beside multi-channel Merge (e.g., {R} or {R,G} beside {R,G,B})
    if len(act_a) >= 1 and len(act_b) > len(act_a) and act_a.issubset(act_b):
        return all(ch_breakdown.get(ch, match.overlap_ncc) >= 0.70 for ch in act_a)
    if len(act_b) >= 1 and len(act_a) > len(act_b) and act_b.issubset(act_a):
        return all(ch_breakdown.get(ch, match.overlap_ncc) >= 0.70 for ch in act_b)
    return False


def _file_to_data_uri(path: Path) -> str:
    data = path.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/png;base64,{b64}"


def generate_html_report(
    report_path: Path,
    findings: Sequence[ForensicFinding],
    panels: Sequence[PanelRecord],
    telemetry: Dict,
    embed_images: bool = True,
) -> None:
    """Generate a self-contained annotated HTML visual evidence report."""
    tier_counts = {"L1": 0, "L2": 0, "L3": 0}
    for f in findings:
        tier_counts[f.tier] = tier_counts.get(f.tier, 0) + 1

    panel_map = {p.panel_id: p for p in panels}
    cards_html: List[str] = []

    for f in findings:
        tier_cls = f"tier-{f.tier.lower()}"
        pa = panel_map.get(f.panel_a_id)
        pb = panel_map.get(f.panel_b_id) if f.panel_b_id else None

        loc_a = f"{Path(pa.source_file).name} (p.{pa.page}, {pa.width}x{pa.height})" if pa else f.panel_a_id
        loc_b = f"{Path(pb.source_file).name} (p.{pb.page}, {pb.width}x{pb.height})" if pb else "Intra-panel"

        img_html = ""
        if f.evidence_image_path and Path(f.evidence_image_path).exists():
            ep = Path(f.evidence_image_path)
            src = _file_to_data_uri(ep) if embed_images else ep.name
            img_html = f'<div class="evidence-img-wrap"><img src="{src}" alt="Evidence {html.escape(f.finding_id)}" /></div>'

        metrics_rows = "".join(
            f"<tr><td>{html.escape(str(k))}</td><td><code>{html.escape(str(v))}</code></td></tr>"
            for k, v in f.metrics.items()
        )

        cards_html.append(
            f"""
            <article class="finding-card {tier_cls}" data-tier="{html.escape(f.tier)}">
              <div class="card-header">
                <span class="badge {tier_cls}">{html.escape(f.tier)}</span>
                <span class="cat-badge">{html.escape(f.category)}</span>
                <span class="fid">{html.escape(f.finding_id)}</span>
                <span class="meta-chip">Channel: {html.escape(f.channel)}</span>
                {f'<span class="meta-chip">Transform: {html.escape(f.orientation)}</span>' if f.orientation else ''}
              </div>
              <p class="summary">{html.escape(f.summary)}</p>
              <div class="locations">
                <div><strong>Panel A:</strong> <code>{html.escape(f.panel_a_id)}</code> &mdash; {html.escape(loc_a)}</div>
                {f'<div><strong>Panel B:</strong> <code>{html.escape(f.panel_b_id)}</code> &mdash; {html.escape(loc_b)}</div>' if f.panel_b_id else ''}
              </div>
              {img_html}
              <details>
                <summary>Quantitative Verification Metrics &amp; Coordinates</summary>
                <table class="metrics-table">
                  <thead><tr><th>Metric</th><th>Value</th></tr></thead>
                  <tbody>
                    {metrics_rows}
                    <tr><td>boxes_a</td><td><code>{html.escape(json.dumps(f.boxes_a))}</code></td></tr>
                    <tr><td>boxes_b</td><td><code>{html.escape(json.dumps(f.boxes_b))}</code></td></tr>
                  </tbody>
                </table>
              </details>
            </article>
            """
        )

    if not cards_html:
        cards_html.append(
            '<div class="empty-state">No L1/L2/L3 image anomalies detected above verification thresholds.</div>'
        )

    doc_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>GPU Scientific Image Forensic Audit Report</title>
  <style>
    :root {{
      --bg: #0f141d;
      --card: #171f2e;
      --border: #2a354b;
      --text: #e6edf7;
      --muted: #93a3bd;
      --l1: #ff4757;
      --l2: #ffa502;
      --l3: #3b82f6;
      --ok: #2ed573;
    }}
    body {{
      margin: 0; padding: 24px;
      background: var(--bg); color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      line-height: 1.5;
    }}
    .container {{ max-width: 1420px; margin: 0 auto; }}
    header {{ border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 20px; }}
    h1 {{ margin: 0 0 6px 0; font-size: 24px; }}
    .disclaimer {{
      background: #1d2739; border-left: 4px solid var(--l3); padding: 10px 14px;
      border-radius: 6px; color: #c7d5eb; font-size: 13px; margin: 12px 0 18px 0;
    }}
    .stats-grid {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 12px; margin-bottom: 20px;
    }}
    .stat-box {{
      background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px;
    }}
    .stat-label {{ font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
    .stat-val {{ font-size: 26px; font-weight: 700; margin-top: 4px; }}
    .filters {{ display: flex; gap: 8px; margin-bottom: 18px; flex-wrap: wrap; }}
    .filter-btn {{
      background: var(--card); color: var(--text); border: 1px solid var(--border);
      padding: 6px 14px; border-radius: 999px; cursor: pointer; font-size: 13px;
    }}
    .filter-btn.active {{ background: #2d4369; border-color: #60a5fa; }}
    .finding-card {{
      background: var(--card); border: 1px solid var(--border); border-left: 5px solid var(--border);
      border-radius: 10px; padding: 16px; margin-bottom: 18px;
    }}
    .finding-card.tier-l1 {{ border-left-color: var(--l1); }}
    .finding-card.tier-l2 {{ border-left-color: var(--l2); }}
    .finding-card.tier-l3 {{ border-left-color: var(--l3); }}
    .card-header {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 8px; }}
    .badge {{
      padding: 3px 10px; border-radius: 999px; font-weight: 700; font-size: 12px; color: #fff;
    }}
    .badge.tier-l1 {{ background: var(--l1); }}
    .badge.tier-l2 {{ background: var(--l2); color: #111; }}
    .badge.tier-l3 {{ background: var(--l3); }}
    .cat-badge {{
      background: #24324a; color: #dbeafe; padding: 3px 10px; border-radius: 6px; font-size: 12px; font-weight: 600;
    }}
    .meta-chip {{ background: #1e293b; color: #cbd5e1; padding: 2px 8px; border-radius: 6px; font-size: 12px; }}
    .fid {{ color: var(--muted); font-family: monospace; font-size: 12px; margin-left: auto; }}
    .summary {{ margin: 8px 0 10px 0; font-size: 15px; }}
    .locations {{ font-size: 13px; color: var(--muted); margin-bottom: 12px; }}
    .evidence-img-wrap {{
      background: #0b0f17; border: 1px solid var(--border); border-radius: 8px; padding: 8px;
      overflow-x: auto; margin-bottom: 12px;
    }}
    .evidence-img-wrap img {{ max-width: 100%; height: auto; display: block; border-radius: 4px; }}
    details {{ font-size: 13px; color: var(--muted); }}
    summary {{ cursor: pointer; color: #93c5fd; margin-bottom: 8px; }}
    .metrics-table {{ width: 100%; border-collapse: collapse; margin-top: 6px; font-size: 12px; }}
    .metrics-table th, .metrics-table td {{
      border: 1px solid var(--border); padding: 6px 10px; text-align: left;
    }}
    .metrics-table th {{ background: #111827; color: var(--text); }}
    .empty-state {{
      background: var(--card); border: 1px solid var(--ok); color: var(--ok);
      padding: 24px; border-radius: 10px; text-align: center; font-weight: 600;
    }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>GPU Scientific Image Forensic Audit Report</h1>
      <div style="color: var(--muted); font-size: 13px;">
        Device: <code>{html.escape(str(telemetry.get("gpu_name", "CPU")))}</code> |
        Backbone: <code>{html.escape(str(telemetry.get("dino_model", "")))}</code> |
        Matcher: <code>{html.escape(str(telemetry.get("matcher_backend", "")))}</code>
      </div>
      <div class="disclaimer">
        <strong>Forensic Compliance Notice:</strong> Automated detections represent verifiable, objective technical
        anomalies or pixel-level similarities (L1/L2/L3) rather than determinations of intent. All flagged findings
        require independent human review and cross-checking against original raw data / full uncropped membranes.
      </div>
    </header>

    <section class="stats-grid">
      <div class="stat-box"><div class="stat-label">Panels Audited</div><div class="stat-val">{len(panels)}</div></div>
      <div class="stat-box"><div class="stat-label">L1 High-Certainty</div><div class="stat-val" style="color:var(--l1)">{tier_counts['L1']}</div></div>
      <div class="stat-box"><div class="stat-label">L2 Suspicious</div><div class="stat-val" style="color:var(--l2)">{tier_counts['L2']}</div></div>
      <div class="stat-box"><div class="stat-label">L3 Triage</div><div class="stat-val" style="color:var(--l3)">{tier_counts['L3']}</div></div>
      <div class="stat-box"><div class="stat-label">Peak GPU VRAM</div><div class="stat-val">{telemetry.get("vram_peak_allocated_mb", 0)} <span style="font-size:14px">MiB</span></div></div>
      <div class="stat-box"><div class="stat-label">Throughput</div><div class="stat-val">{telemetry.get("ms_per_panel", 0)} <span style="font-size:14px">ms/img</span></div></div>
    </section>

    <div class="filters">
      <button class="filter-btn active" onclick="filterTier('ALL', this)">All ({len(findings)})</button>
      <button class="filter-btn" onclick="filterTier('L1', this)">L1 ({tier_counts['L1']})</button>
      <button class="filter-btn" onclick="filterTier('L2', this)">L2 ({tier_counts['L2']})</button>
      <button class="filter-btn" onclick="filterTier('L3', this)">L3 ({tier_counts['L3']})</button>
    </div>

    <main id="findings-list">
      {''.join(cards_html)}
    </main>
  </div>
  <script>
    function filterTier(tier, btn) {{
      document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('.finding-card').forEach(card => {{
        card.style.display = (tier === 'ALL' || card.dataset.tier === tier) ? '' : 'none';
      }});
    }}
  </script>
</body>
</html>
"""
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(doc_html, encoding="utf-8")


def run_image_audit(
    input_path: str | Path,
    output_dir: str | Path,
    cohort_index_dir: Optional[str | Path] = None,
    save_index_dir: Optional[str | Path] = None,
    model_name: str = "vit_base_patch14_dinov2.lvd142m",
    device: str = "cuda",
    batch_size: int = 16,
    split_compound: bool = True,
    run_intra_panel: bool = True,
    facs_mode: str = "auto",
    rgb_threshold: float = 0.68,
    channel_threshold: float = 0.75,
    embed_html_images: bool = True,
    extractor: Optional[DINOv2GPUExtractor] = None,
    matcher: Optional[GPUGeometricMatcher] = None,
) -> Dict:
    """Run the full end-to-end GPU image forensic audit pipeline."""
    dev = configure_runtime(device=device)
    reset_peak_vram()
    t_total_start = time.perf_counter()

    out_dir = Path(output_dir).resolve()
    evidence_dir = out_dir / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)

    # 1) Panel Extraction
    t_ext = time.perf_counter()
    panels = extract_panels_from_path(
        input_path=input_path,
        output_dir=out_dir / "extracted",
        split_compound=split_compound,
        save_manifest=True,
    )
    ext_sec = time.perf_counter() - t_ext
    panel_map: Dict[str, PanelRecord] = {p.panel_id: p for p in panels}

    # 2) GPU DINOv2 Embedding & Candidate Retrieval
    if extractor is None:
        extractor = DINOv2GPUExtractor(
            model_name=model_name,
            device=device,
            batch_size=batch_size,
            use_fp16=(dev.type == "cuda"),
        )
    index = PanelVectorIndex()
    embed_stats = index.build_from_panels(
        panels=panels,
        extractor=extractor,
        include_channel_splits=True,
        compute_d4_views=True,
    )
    if save_index_dir is not None:
        index.save(save_index_dir)

    candidates: List[RetrievalCandidate] = index.search_pairs(
        gallery=None,
        device=dev,
        rgb_threshold=rgb_threshold,
        channel_threshold=channel_threshold,
        cross_paper_only=False,
    )

    if cohort_index_dir is not None and Path(cohort_index_dir).exists():
        cohort_idx = PanelVectorIndex.load(cohort_index_dir)
        cross_cands = index.search_pairs(
            gallery=cohort_idx,
            device=dev,
            rgb_threshold=rgb_threshold,
            channel_threshold=channel_threshold,
            cross_paper_only=True,
        )
        candidates.extend(cross_cands)

    # 3) Geometric Verification (Kornia GPU DISK + LightGlue across all 8 D4 orientations)
    if matcher is None:
        matcher = GPUGeometricMatcher(device=device)
    else:
        matcher.clear_feature_cache()

    findings: List[ForensicFinding] = []
    finding_counter = 0

    # Group candidates by unordered panel pair so RGB & single-channel views are reconciled cleanly
    pair_candidates: Dict[Tuple[str, str], List[RetrievalCandidate]] = {}
    for cand in candidates:
        pair_key = (min(cand.panel_a_id, cand.panel_b_id), max(cand.panel_a_id, cand.panel_b_id))
        pair_candidates.setdefault(pair_key, []).append(cand)

    img_cache: Dict[str, np.ndarray] = {}

    def _get_img(pid: str) -> np.ndarray:
        if pid not in img_cache:
            img_cache[pid] = load_rgb_image(panel_map[pid].image_path)
        return img_cache[pid]

    # Sort unordered pairs by highest similarity first and cap verification count for large PDFs
    ordered_pairs = sorted(
        pair_candidates.items(),
        key=lambda kv: (
            1 if any(c.exact_sha256_match for c in kv[1]) else 0,
            max(c.cosine_sim for c in kv[1]),
        ),
        reverse=True,
    )
    max_verify_pairs = max(120, min(240, len(panels) * 3))
    ordered_pairs = ordered_pairs[:max_verify_pairs]

    for pair_idx, ((pa_id, pb_id), cands) in enumerate(ordered_pairs):
        if pair_idx > 0 and pair_idx % 32 == 0:
            clear_cuda_cache()
        if pa_id not in panel_map or pb_id not in panel_map:
            continue
        img_a = _get_img(pa_id)
        img_b = _get_img(pb_id)

        # Prioritize exact SHA256, then rgb, then specific channels (ch_B, ch_G, ch_R, gray)
        exact_cand = next((c for c in cands if c.exact_sha256_match), None)
        if exact_cand is not None:
            ha, wa = img_a.shape[:2]
            hb, wb = img_b.shape[:2]
            match_res = GeometricMatchResult(
                matched=True,
                backend="sha256_exact",
                orientation="orig",
                inliers=0,
                total_matches=0,
                inlier_ratio=1.0,
                overlap_ncc=1.0,
                highpass_ncc=1.0,
                overlap_area_px=ha * wa,
                overlap_ratio_min=1.0,
                inlier_spread_ratio=1.0,
                homography=[[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
                bbox_a=[0, 0, wa - 1, ha - 1],
                bbox_b=[0, 0, wb - 1, hb - 1],
            )
            finding_counter += 1
            fid = f"IMG-{finding_counter:04d}"
            ev_path = evidence_dir / f"{fid}_exact.png"
            _render_cross_panel_evidence(img_a, img_b, match_res, pa_id, pb_id, "rgb", "rgb", ev_path)
            findings.append(
                ForensicFinding(
                    finding_id=fid,
                    tier=EvidenceTier.L1.value,
                    category=AnomalyCategory.CAT_I_EXACT.value,
                    summary=f"Exact pixel-identical duplication detected (SHA-256 match) between {pa_id} and {pb_id}.",
                    panel_a_id=pa_id,
                    panel_b_id=pb_id,
                    channel="rgb",
                    orientation="orig",
                    metrics={
                        "sha256": panel_map[pa_id].sha256,
                        "cosine_sim": 1.0,
                        "overlap_ncc": 1.0,
                        "highpass_ncc": 1.0,
                        "backend": "sha256_exact",
                    },
                    boxes_a=[match_res.bbox_a] if match_res.bbox_a else [],
                    boxes_b=[match_res.bbox_b] if match_res.bbox_b else [],
                    evidence_image_path=str(ev_path),
                )
            )
            continue

        # Sort candidate channels: try rgb first, then individual channels by cosine_sim desc
        def _chan_priority(c: RetrievalCandidate) -> Tuple[int, float]:
            p = 0 if (c.channel_a == "rgb" and c.channel_b == "rgb") else (
                1 if c.channel_a.startswith("ch_") else 2
            )
            return (p, -c.cosine_sim)

        cands_sorted = sorted(cands, key=_chan_priority)
        verified_hits: List[Tuple[RetrievalCandidate, GeometricMatchResult]] = []

        # Avoid redundant LightGlue runs: always check rgb if present, skip gray when rgb already ran,
        # and evaluate at most the top 2 highest-similarity single-channel candidates per panel pair.
        tried_rgb = False
        single_ch_checks = 0
        for cand in cands_sorted:
            if cand.panel_a_id == pa_id:
                ca, cb = cand.channel_a, cand.channel_b
            else:
                ca, cb = cand.channel_b, cand.channel_a

            if ca == "gray" and cb == "gray" and tried_rgb:
                continue
            if ca.startswith("ch_") or cb.startswith("ch_"):
                if single_ch_checks >= 2:
                    continue
                single_ch_checks += 1
            if ca == "rgb" and cb == "rgb":
                tried_rgb = True

            mres = matcher.verify_pair(
                img_a,
                img_b,
                channel_a=ca,
                channel_b=cb,
                facs_mode=facs_mode,
                hint_orientation=cand.best_dihedral_hint,
                exhaustive_d4=(cand.cosine_sim >= 0.90),
                allow_direct_fullframe=(cand.cosine_sim >= 0.86),
                cache_key_a=pa_id,
                cache_key_b=pb_id,
            )
            if mres.matched:
                verified_hits.append((cand, mres))
                if ca == "rgb" and cb == "rgb":
                    break

        if not verified_hits:
            continue

        # Pick strongest verified hit
        best_cand, best_m = max(
            verified_hits,
            key=lambda pair: (pair[1].overlap_ncc + 0.8 * pair[1].highpass_ncc + 0.003 * min(pair[1].inliers, 200)),
        )
        ca = best_cand.channel_a if best_cand.panel_a_id == pa_id else best_cand.channel_b
        cb = best_cand.channel_b if best_cand.panel_a_id == pa_id else best_cand.channel_a
        chan_label = ca if ca == cb else f"{ca}->{cb}"

        # Per-channel NCC breakdown detects single-channel fluorescence reuse even when RGB also matched
        ch_breakdown = _check_channel_breakdown(img_a, img_b, best_m)

        # Suppress legitimate single-channel vs multi-channel Merge display within the same figure/page
        if _is_legitimate_single_channel_vs_merge(
            img_a, img_b, panel_map[pa_id], panel_map[pb_id], best_m, ch_breakdown
        ):
            continue

        # Downgrade same-figure pure magnified inset (scale >= 1.75x or <= 0.57x, orig orientation) to L2
        scale_min = float(best_m.extra.get("scale_min", 1.0))
        scale_max = float(best_m.extra.get("scale_max", 1.0))
        same_fig_zoom_inset = (
            panel_map[pa_id].paper_id == panel_map[pb_id].paper_id
            and (
                (panel_map[pa_id].parent_panel_id is not None and panel_map[pa_id].parent_panel_id == panel_map[pb_id].parent_panel_id)
                or (panel_map[pa_id].page > 0 and panel_map[pa_id].page == panel_map[pb_id].page)
            )
            and best_m.orientation == "orig"
            and (scale_max >= 1.75 or scale_min <= 0.57)
        )

        single_channel_reuse = False
        reused_ch_name = chan_label
        if ca.startswith("ch_") or cb.startswith("ch_"):
            single_channel_reuse = True
        elif len(ch_breakdown) >= 2:
            hi_chs = [k for k, v in ch_breakdown.items() if v >= 0.88]
            lo_chs = [k for k, v in ch_breakdown.items() if v < 0.35]
            if len(hi_chs) >= 1 and len(lo_chs) >= 1:
                single_channel_reuse = True
                reused_ch_name = ",".join(hi_chs)

        # Assign category & tier
        if best_m.facs_cropped:
            category = AnomalyCategory.CAT_II_FACS_REUSE.value
            tier = (
                EvidenceTier.L1.value
                if ((best_m.overlap_ncc >= 0.85 and best_m.highpass_ncc >= 0.65) or best_m.inliers >= 25)
                else EvidenceTier.L2.value
            )
            summary = (
                f"FACS interior point-cloud reuse detected between {pa_id} and {pb_id} "
                f"(axis-cropped, orientation={best_m.orientation}, inliers={best_m.inliers}, NCC={best_m.overlap_ncc:.3f})."
            )
        elif single_channel_reuse:
            category = AnomalyCategory.CAT_II_CHANNEL_REUSE.value
            tier = (
                EvidenceTier.L1.value
                if (
                    (best_m.overlap_ncc >= 0.88 and best_m.highpass_ncc >= 0.65)
                    or best_m.inliers >= 18
                )
                else EvidenceTier.L2.value
            )
            chan_label = reused_ch_name
            summary = (
                f"Immunofluorescence single-channel reuse ({reused_ch_name}) detected between {pa_id} and {pb_id} "
                f"(orientation={best_m.orientation}, inliers={best_m.inliers}, NCC={best_m.overlap_ncc:.3f}, "
                f"high-pass NCC={best_m.highpass_ncc:.3f})."
            )
        elif (
            best_m.orientation == "orig"
            and best_m.overlap_ratio_min >= 0.94
            and best_m.overlap_ncc >= 0.992
            and best_m.highpass_ncc >= 0.96
        ):
            category = AnomalyCategory.CAT_I_EXACT.value
            tier = EvidenceTier.L1.value
            summary = (
                f"Near-exact full-panel duplication between {pa_id} and {pb_id} "
                f"(NCC={best_m.overlap_ncc:.4f}, high-pass NCC={best_m.highpass_ncc:.4f})."
            )
        else:
            category = AnomalyCategory.CAT_II_TRANSFORMED.value
            tier = (
                EvidenceTier.L1.value
                if (
                    (best_m.inliers >= 18 and best_m.overlap_ncc >= 0.82 and best_m.highpass_ncc >= 0.55)
                    or (best_m.inliers >= 12 and best_m.overlap_ncc >= 0.90 and best_m.highpass_ncc >= 0.70)
                    or (best_m.overlap_ncc >= 0.95 and best_m.highpass_ncc >= 0.85)
                )
                else EvidenceTier.L2.value
            )
            summary = (
                f"Transformed/overlapping FOV reuse between {pa_id} and {pb_id} "
                f"(orientation={best_m.orientation}, inliers={best_m.inliers}, overlap={best_m.overlap_ratio_min:.1%}, "
                f"NCC={best_m.overlap_ncc:.3f}, high-pass NCC={best_m.highpass_ncc:.3f})."
            )
            if same_fig_zoom_inset:
                tier = EvidenceTier.L2.value
                summary = f"[Possible Magnified Inset] {summary}"

        finding_counter += 1
        fid = f"IMG-{finding_counter:04d}"
        ev_path = evidence_dir / f"{fid}_match.png"
        vis_ca = reused_ch_name.split(",")[0] if single_channel_reuse and reused_ch_name.startswith("ch_") else ca
        vis_cb = vis_ca if single_channel_reuse and cb == "rgb" else cb
        _render_cross_panel_evidence(img_a, img_b, best_m, pa_id, pb_id, vis_ca, vis_cb, ev_path)

        metrics = {
            "cosine_sim": best_cand.cosine_sim,
            "backend": best_m.backend,
            "orientation": best_m.orientation,
            "inliers": best_m.inliers,
            "total_matches": best_m.total_matches,
            "inlier_ratio": best_m.inlier_ratio,
            "overlap_ncc": best_m.overlap_ncc,
            "highpass_ncc": best_m.highpass_ncc,
            "overlap_area_px": best_m.overlap_area_px,
            "overlap_ratio_min": best_m.overlap_ratio_min,
            "facs_cropped": best_m.facs_cropped,
        }
        if ch_breakdown:
            metrics["channel_ncc_breakdown"] = ch_breakdown
        if best_m.homography is not None:
            metrics["homography"] = best_m.homography

        findings.append(
            ForensicFinding(
                finding_id=fid,
                tier=tier,
                category=category,
                summary=summary,
                panel_a_id=pa_id,
                panel_b_id=pb_id,
                channel=chan_label,
                orientation=best_m.orientation,
                metrics=metrics,
                boxes_a=[best_m.bbox_a] if best_m.bbox_a else [],
                boxes_b=[best_m.bbox_b] if best_m.bbox_b else [],
                evidence_image_path=str(ev_path),
            )
        )

    # 4) Intra-Panel Splice (CSTD) & Copy-Move (GPU DINOv2 Dense Self-Similarity)
    if run_intra_panel:
        cm_detector = GPUCopyMoveDetector(extractor=extractor)
        for rec in panels:
            img_rgb = _get_img(rec.panel_id)
            intra = analyze_intra_panel(img_rgb, copy_move_detector=cm_detector, generate_visuals=True)

            if intra.splices or intra.copy_moves:
                ev_shared = evidence_dir / f"INTRA_{rec.panel_id}.png"
                _render_intra_panel_evidence(img_rgb, intra, rec.panel_id, ev_shared)

                for seam in intra.splices:
                    finding_counter += 1
                    fid = f"IMG-{finding_counter:04d}"
                    box = (
                        [max(0, seam.position - 3), 0, min(rec.width - 1, seam.position + 3), rec.height - 1]
                        if seam.axis == "vertical"
                        else [0, max(0, seam.position - 3), rec.width - 1, min(rec.height - 1, seam.position + 3)]
                    )
                    findings.append(
                        ForensicFinding(
                            finding_id=fid,
                            tier=seam.tier,
                            category=AnomalyCategory.CAT_III_SPLICE.value,
                            summary=(
                                f"Sharp {seam.axis} splice discontinuity (CSTD) detected in {rec.panel_id} at "
                                f"{'x' if seam.axis == 'vertical' else 'y'}={seam.position} px "
                                f"(grad_z={seam.gradient_zscore:.2f}, sharpness={seam.sharpness_ratio:.2f}, "
                                f"step={seam.mean_step:.1f}, noise_ratio={seam.noise_var_ratio:.2f})."
                            ),
                            panel_a_id=rec.panel_id,
                            panel_b_id=None,
                            channel="gray",
                            orientation=seam.axis,
                            metrics={
                                "axis": seam.axis,
                                "position_px": seam.position,
                                "gradient_zscore": seam.gradient_zscore,
                                "sharpness_ratio": seam.sharpness_ratio,
                                "mean_step": seam.mean_step,
                                "sign_consistency": seam.sign_consistency,
                                "noise_var_ratio": seam.noise_var_ratio,
                                "bg_support_frac": seam.bg_support_frac,
                                **intra.ela_metrics,
                                **intra.lni_metrics,
                            },
                            boxes_a=[box],
                            boxes_b=[],
                            evidence_image_path=str(ev_shared),
                        )
                    )

                for cm in intra.copy_moves:
                    finding_counter += 1
                    fid = f"IMG-{finding_counter:04d}"
                    findings.append(
                        ForensicFinding(
                            finding_id=fid,
                            tier=cm.tier,
                            category=AnomalyCategory.CAT_III_COPY_MOVE.value,
                            summary=(
                                f"Intra-panel copy-move cloned region detected in {rec.panel_id} "
                                f"(orientation={cm.orientation}, DINO_sim={cm.dino_patch_sim:.3f}, "
                                f"pixel_NCC={cm.pixel_ncc:.4f}, high-pass_NCC={cm.highpass_ncc:.4f})."
                            ),
                            panel_a_id=rec.panel_id,
                            panel_b_id=rec.panel_id,
                            channel="gray",
                            orientation=cm.orientation,
                            metrics={
                                "dino_patch_sim": cm.dino_patch_sim,
                                "cluster_patches": cm.cluster_patches,
                                "pixel_ncc": cm.pixel_ncc,
                                "highpass_ncc": cm.highpass_ncc,
                                "orientation": cm.orientation,
                                **intra.ela_metrics,
                                **intra.lni_metrics,
                            },
                            boxes_a=[cm.src_bbox],
                            boxes_b=[cm.dst_bbox],
                            evidence_image_path=str(ev_shared),
                        )
                    )

    clear_cuda_cache()
    total_sec = time.perf_counter() - t_total_start
    vram = get_vram_stats_mb()
    gpu_name = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU"

    # Sort findings by severity tier (L1 -> L2 -> L3)
    tier_order = {"L1": 0, "L2": 1, "L3": 2}
    findings.sort(key=lambda f: (tier_order.get(f.tier, 9), f.category, f.finding_id))

    telemetry = {
        "gpu_name": gpu_name,
        "device": str(dev),
        "dino_model": model_name,
        "matcher_backend": matcher.backend,
        "num_panels": len(panels),
        "num_retrieval_candidates": len(candidates),
        "num_findings": len(findings),
        "tier_counts": {
            "L1": sum(1 for f in findings if f.tier == "L1"),
            "L2": sum(1 for f in findings if f.tier == "L2"),
            "L3": sum(1 for f in findings if f.tier == "L3"),
        },
        "extraction_sec": round(ext_sec, 4),
        "embedding_stats": embed_stats,
        "total_elapsed_sec": round(total_sec, 4),
        "ms_per_panel": round((total_sec * 1000.0) / max(len(panels), 1), 2),
        "panels_per_sec": round(len(panels) / max(total_sec, 1e-6), 2),
        "vram_peak_allocated_mb": vram["peak_allocated_mb"],
        "vram_peak_reserved_mb": vram["peak_reserved_mb"],
    }

    payload = {
        "telemetry": telemetry,
        "panels": [p.to_dict() for p in panels],
        "findings": [f.to_dict() for f in findings],
    }

    json_path = out_dir / "findings.json"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    html_path = out_dir / "report.html"
    generate_html_report(
        report_path=html_path,
        findings=findings,
        panels=panels,
        telemetry=telemetry,
        embed_images=embed_html_images,
    )

    payload["findings_json_path"] = str(json_path)
    payload["report_html_path"] = str(html_path)
    return payload


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="GPU Scientific Image Forensic Audit Pipeline (RTX 5060)")
    parser.add_argument("--input", "-i", required=True, help="Input image, PDF, or directory of images/PDFs")
    parser.add_argument("--output", "-o", required=True, help="Output directory for JSON + HTML report")
    parser.add_argument("--cohort-index", default=None, help="Optional existing author-cohort vector index dir")
    parser.add_argument("--save-index", default=None, help="Optional path to save built panel vector index")
    parser.add_argument("--model", default="vit_base_patch14_dinov2.lvd142m", help="timm DINOv2 model name")
    parser.add_argument("--device", default="cuda", choices=["cuda", "cpu"], help="Execution device")
    parser.add_argument("--batch-size", type=int, default=16, help="GPU batch size for DINOv2")
    parser.add_argument("--no-split", action="store_true", help="Disable compound-figure sub-panel splitting")
    parser.add_argument("--no-intra", action="store_true", help="Skip intra-panel splice/copy-move analysis")
    parser.add_argument("--facs-mode", default="auto", choices=["auto", "force", "off"])
    parser.add_argument("--rgb-thresh", type=float, default=0.68, help="Cosine similarity threshold for RGB")
    parser.add_argument("--channel-thresh", type=float, default=0.75, help="Cosine threshold for R/G/B/Gray")
    args = parser.parse_args(argv)

    result = run_image_audit(
        input_path=args.input,
        output_dir=args.output,
        cohort_index_dir=args.cohort_index,
        save_index_dir=args.save_index,
        model_name=args.model,
        device=args.device,
        batch_size=args.batch_size,
        split_compound=not args.no_split,
        run_intra_panel=not args.no_intra,
        facs_mode=args.facs_mode,
        rgb_threshold=args.rgb_thresh,
        channel_threshold=args.channel_thresh,
    )
    tel = result["telemetry"]
    print(
        f"[AUDIT COMPLETE] panels={tel['num_panels']} findings={tel['num_findings']} "
        f"(L1={tel['tier_counts']['L1']}, L2={tel['tier_counts']['L2']}, L3={tel['tier_counts']['L3']}) "
        f"vram_peak={tel['vram_peak_allocated_mb']} MiB elapsed={tel['total_elapsed_sec']}s"
    )
    print(f"JSON: {result['findings_json_path']}")
    print(f"HTML: {result['report_html_path']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
