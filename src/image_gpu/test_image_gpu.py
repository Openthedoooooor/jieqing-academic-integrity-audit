"""End-to-end GPU verification test suite for src/image_gpu on RTX 5060."""

from __future__ import annotations

import json
import shutil
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

# Ensure package imports work whether run as script or module
_THIS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _THIS_DIR.parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from src.image_gpu.runtime_config import (  # noqa: E402
    apply_env_guardrails,
    clear_cuda_cache,
    configure_runtime,
    get_vram_stats_mb,
    imwrite_unicode,
    reset_peak_vram,
)

apply_env_guardrails()

import cv2  # noqa: E402
import kornia  # noqa: E402
import numpy as np  # noqa: E402
import PIL  # noqa: E402
import pymupdf  # noqa: E402
import scipy  # noqa: E402
import skimage  # noqa: E402
import timm  # noqa: E402
import torch  # noqa: E402
import torch.nn.functional as F  # noqa: E402
import torchvision  # noqa: E402

from src.image_gpu.audit_images import run_image_audit  # noqa: E402
from src.image_gpu.geometric_matcher import GPUGeometricMatcher  # noqa: E402
from src.image_gpu.gpu_embed_search import DINOv2GPUExtractor, apply_dihedral_np  # noqa: E402
from src.image_gpu.panel_extractor import extract_panels_from_pdf  # noqa: E402


# ---------------------------------------------------------------------------
# Realistic Synthetic Scientific Image Generators
# ---------------------------------------------------------------------------


def make_microscopy_field(h: int, w: int, seed: int) -> np.ndarray:
    """Synthesize a realistic textured brightfield/histology microscopy image (RGB uint8)."""
    rng = np.random.default_rng(seed)

    # Multi-scale organic tissue background
    base = np.full((h, w, 3), [228.0, 214.0, 224.0], dtype=np.float32)
    low_noise = rng.normal(0.0, 28.0, (max(8, h // 16), max(8, w // 16), 3)).astype(np.float32)
    low_field = cv2.resize(low_noise, (w, h), interpolation=cv2.INTER_CUBIC)
    mid_noise = rng.normal(0.0, 14.0, (max(16, h // 6), max(16, w // 6), 3)).astype(np.float32)
    mid_field = cv2.resize(mid_noise, (w, h), interpolation=cv2.INTER_CUBIC)
    canvas = np.clip(base + low_field + mid_field, 40, 245).astype(np.uint8)

    # Extracellular fibers / wavy collagen structures
    for _ in range(int((h * w) / 4500)):
        x0 = int(rng.integers(0, w))
        y0 = int(rng.integers(0, h))
        ang = float(rng.uniform(0, 2 * np.pi))
        length = int(rng.integers(25, 80))
        x1 = int(np.clip(x0 + np.cos(ang) * length, 0, w - 1))
        y1 = int(np.clip(y0 + np.sin(ang) * length, 0, h - 1))
        col = tuple(int(c) for c in rng.integers(145, 205, size=3))
        cv2.line(canvas, (x0, y0), (x1, y1), col, int(rng.integers(1, 3)), cv2.LINE_AA)

    # Diverse cells with cytoplasm + dark hematoxylin nuclei + chromatin nucleoli
    n_cells = int((h * w) / 1450)
    for _ in range(n_cells):
        cx = int(rng.integers(14, w - 14))
        cy = int(rng.integers(14, h - 14))
        rx = int(rng.integers(7, 20))
        ry = int(rng.integers(6, 17))
        angle = float(rng.uniform(0, 180))
        cyto_col = (
            int(rng.integers(175, 218)),
            int(rng.integers(130, 175)),
            int(rng.integers(165, 205)),
        )
        cv2.ellipse(canvas, (cx, cy), (rx, ry), angle, 0, 360, cyto_col, -1, cv2.LINE_AA)
        cv2.ellipse(canvas, (cx, cy), (rx, ry), angle, 0, 360, (120, 85, 115), 1, cv2.LINE_AA)

        # Nucleus
        nrx = max(3, int(rx * rng.uniform(0.38, 0.62)))
        nry = max(3, int(ry * rng.uniform(0.38, 0.62)))
        nx = int(np.clip(cx + rng.integers(-3, 4), 4, w - 5))
        ny = int(np.clip(cy + rng.integers(-3, 4), 4, h - 5))
        nuc_col = (
            int(rng.integers(58, 105)),
            int(rng.integers(42, 82)),
            int(rng.integers(95, 145)),
        )
        cv2.ellipse(canvas, (nx, ny), (nrx, nry), angle, 0, 360, nuc_col, -1, cv2.LINE_AA)

        # Chromatin speckles inside nucleus
        for _ in range(int(rng.integers(2, 5))):
            sx = int(np.clip(nx + rng.integers(-nrx, nrx + 1), 0, w - 1))
            sy = int(np.clip(ny + rng.integers(-nry, nry + 1), 0, h - 1))
            cv2.circle(canvas, (sx, sy), 1, (32, 22, 58), -1)

    # Mild optical PSF + realistic camera shot noise
    canvas = cv2.GaussianBlur(canvas, (3, 3), sigmaX=0.65)
    grain = rng.normal(0.0, 3.2, canvas.shape).astype(np.float32)
    out = np.clip(canvas.astype(np.float32) + grain, 0, 255).astype(np.uint8)
    return out


def make_immunofluorescence_channel(
    h: int,
    w: int,
    seed: int,
    mode: str = "nuclei",
) -> np.ndarray:
    """Synthesize a single fluorescence channel (DAPI nuclei or GFP puncta/filaments)."""
    rng = np.random.default_rng(seed)
    ch = np.zeros((h, w), dtype=np.float32)

    if mode == "nuclei":
        n_obj = int((h * w) / 2600)
        for _ in range(n_obj):
            cx = int(rng.integers(16, w - 16))
            cy = int(rng.integers(16, h - 16))
            rx = int(rng.integers(8, 17))
            ry = int(rng.integers(6, 14))
            ang = float(rng.uniform(0, 180))
            val = float(rng.uniform(135, 225))
            mask = np.zeros((h, w), dtype=np.uint8)
            cv2.ellipse(mask, (cx, cy), (rx, ry), ang, 0, 360, 255, -1, cv2.LINE_AA)
            # Chromatin texture inside each nucleus
            tex = rng.normal(1.0, 0.22, (h, w)).astype(np.float32)
            tex = cv2.GaussianBlur(tex, (5, 5), 1.1)
            ch = np.maximum(ch, (mask.astype(np.float32) / 255.0) * val * np.clip(tex, 0.35, 1.35))
            # Distinct bright nucleolar foci
            for _ in range(int(rng.integers(2, 5))):
                fx = int(np.clip(cx + rng.integers(-rx // 2, rx // 2 + 1), 2, w - 3))
                fy = int(np.clip(cy + rng.integers(-ry // 2, ry // 2 + 1), 2, h - 3))
                cv2.circle(ch, (fx, fy), int(rng.integers(1, 3)), float(rng.uniform(210, 255)), -1)
    else:
        # GFP cytoplasmic networks + bright vesicles
        n_fil = int((h * w) / 2200)
        for _ in range(n_fil):
            pts = []
            x = float(rng.integers(10, w - 10))
            y = float(rng.integers(10, h - 10))
            ang = float(rng.uniform(0, 2 * np.pi))
            for _ in range(int(rng.integers(4, 9))):
                pts.append([int(np.clip(x, 0, w - 1)), int(np.clip(y, 0, h - 1))])
                ang += float(rng.uniform(-0.7, 0.7))
                step = float(rng.uniform(8, 22))
                x += np.cos(ang) * step
                y += np.sin(ang) * step
            pts_arr = np.array(pts, dtype=np.int32).reshape(-1, 1, 2)
            cv2.polylines(ch, [pts_arr], False, float(rng.uniform(110, 210)), int(rng.integers(2, 4)), cv2.LINE_AA)
        for _ in range(int((h * w) / 1400)):
            px = int(rng.integers(8, w - 8))
            py = int(rng.integers(8, h - 8))
            cv2.circle(ch, (px, py), int(rng.integers(2, 6)), float(rng.uniform(140, 245)), -1, cv2.LINE_AA)

    ch = cv2.GaussianBlur(ch, (3, 3), sigmaX=0.8)
    # Realistic dark camera offset + Poisson-like shot noise
    bg_noise = rng.normal(6.0, 2.2, (h, w)).astype(np.float32)
    return np.clip(ch + bg_noise, 0, 255).astype(np.uint8)


def make_western_blot(
    h: int = 190,
    w: int = 480,
    n_lanes: int = 6,
    seed: int = 42,
    bg_level: float = 224.0,
    noise_std: float = 3.4,
    add_vertical_splice_x: int | None = None,
    clone_lane_pair: Tuple[int, int] | None = None,
) -> Tuple[np.ndarray, Dict]:
    """Synthesize a realistic Western blot membrane with optional vertical splice and band clone."""
    rng = np.random.default_rng(seed)

    # Smooth membrane shading gradient + fine film grain
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    shading = (
        bg_level
        + 5.5 * np.sin(2 * np.pi * xx / (w * 1.4) + float(rng.uniform(0, 3)))
        + 3.5 * np.cos(2 * np.pi * yy / (h * 1.3) + float(rng.uniform(0, 3)))
    )
    low_mottle = cv2.resize(
        rng.normal(0.0, 3.0, (max(4, h // 24), max(8, w // 24))).astype(np.float32),
        (w, h),
        interpolation=cv2.INTER_CUBIC,
    )
    grain = rng.normal(0.0, noise_std, (h, w)).astype(np.float32)
    membrane = shading + low_mottle + grain

    lane_centers = np.linspace(w * 0.11, w * 0.89, n_lanes)
    band_boxes: List[List[int]] = []

    for lane_idx, cx in enumerate(lane_centers):
        cy = float(h * 0.50 + rng.uniform(-10.0, 10.0))
        bw = float(rng.uniform(22.0, 32.0))
        bh = float(rng.uniform(9.0, 15.0))
        amp = float(rng.uniform(95.0, 155.0))
        skew = float(rng.uniform(-0.18, 0.18))

        # Irregular curved band shape + internal blotch texture
        dx = xx - cx
        dy = (yy - cy) - 0.004 * (dx**2) * float(rng.uniform(-1.0, 1.0))
        shape = np.exp(-0.5 * ((dx / bw) ** 2 + ((dy + skew * dx) / bh) ** 2))
        band_tex = cv2.GaussianBlur(rng.normal(1.0, 0.28, (h, w)).astype(np.float32), (7, 7), 1.6)
        fine_tex = cv2.GaussianBlur(rng.normal(1.0, 0.16, (h, w)).astype(np.float32), (3, 3), 0.7)
        membrane -= amp * shape * np.clip(band_tex * fine_tex, 0.45, 1.55)

        bx0 = max(4, int(round(cx - bw * 1.35)))
        by0 = max(4, int(round(cy - bh * 1.75)))
        bx1 = min(w - 4, int(round(cx + bw * 1.35)))
        by1 = min(h - 4, int(round(cy + bh * 1.75)))
        band_boxes.append([bx0, by0, bx1, by1])

    # Apply mild optical blur like real chemiluminescence imaging
    membrane = cv2.GaussianBlur(membrane, (3, 3), sigmaX=0.55)
    img_gray = np.clip(membrane, 8, 250).astype(np.uint8)

    meta: Dict = {"band_boxes": band_boxes}

    # Optional vertical splice seam (stitch right portion from a different exposure/noise membrane)
    if add_vertical_splice_x is not None:
        sx = int(add_vertical_splice_x)
        rng2 = np.random.default_rng(seed + 9999)
        mem2 = (
            (bg_level - 13.5)
            + 4.0 * np.cos(2 * np.pi * xx / (w * 1.1))
            + rng2.normal(0.0, noise_std * 1.65, (h, w)).astype(np.float32)
        )
        # Re-render bands on right side onto mem2 so right bands look natural on the second membrane
        for lane_idx, cx in enumerate(lane_centers):
            if cx <= sx + 10:
                continue
            cy = float(h * 0.50 + rng2.uniform(-8.0, 8.0))
            bw = float(rng2.uniform(22.0, 30.0))
            bh = float(rng2.uniform(9.0, 14.0))
            amp = float(rng2.uniform(100.0, 148.0))
            dx = xx - cx
            dy = yy - cy
            shape = np.exp(-0.5 * ((dx / bw) ** 2 + (dy / bh) ** 2))
            btex = cv2.GaussianBlur(rng2.normal(1.0, 0.25, (h, w)).astype(np.float32), (5, 5), 1.2)
            mem2 -= amp * shape * np.clip(btex, 0.5, 1.5)
        img2 = np.clip(cv2.GaussianBlur(mem2, (3, 3), 0.55), 8, 250).astype(np.uint8)
        img_gray[:, sx:] = img2[:, sx:]
        meta["splice_x"] = sx

    # Optional intra-panel band Copy-Move clone (paste exact band + texture into another lane)
    if clone_lane_pair is not None:
        src_idx, dst_idx = clone_lane_pair
        sx0, sy0, sx1, sy1 = band_boxes[src_idx]
        bw_c, bh_c = sx1 - sx0, sy1 - sy0
        dst_cx = int(round(lane_centers[dst_idx]))
        dst_cy = int(round((sy0 + sy1) * 0.5))
        dx0 = int(np.clip(dst_cx - bw_c // 2, 4, w - bw_c - 4))
        dy0 = int(np.clip(dst_cy - bh_c // 2, 4, h - bh_c - 4))
        dx1, dy1 = dx0 + bw_c, dy0 + bh_c

        # Clone exact band patch with feather-free copy-paste + tiny +3 brightness offset
        patch = np.clip(img_gray[sy0:sy1, sx0:sx1].astype(np.float32) + 3.0, 0, 255).astype(np.uint8)
        img_gray[dy0:dy1, dx0:dx1] = patch
        meta["clone_src_box"] = [sx0, sy0, sx1, sy1]
        meta["clone_dst_box"] = [dx0, dy0, dx1, dy1]

    img_rgb = np.repeat(img_gray[:, :, None], 3, axis=2)
    return img_rgb, meta


def make_facs_plot(size: int = 380, seed: int = 77) -> np.ndarray:
    """Synthesize a realistic FACS flow cytometry dot plot with identical axes & crosshairs."""
    rng = np.random.default_rng(seed)
    canvas = np.full((size, size, 3), 255, dtype=np.uint8)

    # Identical plot frame (axis borders, ticks, quadrant crosshairs, labels) across samples!
    x0, y0, x1, y1 = 56, 26, size - 24, size - 56
    cv2.rectangle(canvas, (x0, y0), (x1, y1), (20, 20, 20), 2)

    # Tick marks
    for t in np.linspace(x0, x1, 6):
        ti = int(round(t))
        cv2.line(canvas, (ti, y1), (ti, y1 + 6), (20, 20, 20), 1)
    for t in np.linspace(y0, y1, 6):
        ti = int(round(t))
        cv2.line(canvas, (x0 - 6, ti), (x0, ti), (20, 20, 20), 1)

    # Axis labels
    cv2.putText(canvas, "Annexin V-FITC", (size // 2 - 55, size - 16), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (15, 15, 15), 1, cv2.LINE_AA)
    cv2.putText(canvas, "PI-PE", (6, size // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (15, 15, 15), 1, cv2.LINE_AA)

    # Quadrant crosshairs (identical position)
    qx = int(x0 + (x1 - x0) * 0.48)
    qy = int(y0 + (y1 - y0) * 0.52)
    cv2.line(canvas, (qx, y0), (qx, y1), (60, 60, 60), 1)
    cv2.line(canvas, (x0, qy), (x1, qy), (60, 60, 60), 1)

    # Sample-specific random flow cytometry point cloud (3 populations + sparse outliers)
    pw, ph = x1 - x0 - 16, y1 - y0 - 16
    pops = [
        (0.26, 0.76, 0.08, 0.09, 1200, (35, 90, 210)),
        (0.68, 0.72, 0.11, 0.10, 700, (20, 145, 95)),
        (0.72, 0.28, 0.10, 0.11, 450, (200, 45, 55)),
    ]
    for mx, my, sx, sy, n_pts, col in pops:
        xs = rng.normal(x0 + 8 + mx * pw, sx * pw, n_pts)
        ys = rng.normal(y0 + 8 + my * ph, sy * ph, n_pts)
        for px, py in zip(xs, ys):
            ix, iy = int(round(px)), int(round(py))
            if x0 + 4 <= ix <= x1 - 4 and y0 + 4 <= iy <= y1 - 4:
                cv2.circle(canvas, (ix, iy), 1, col, -1)

    # Sparse random outlier events
    ox = rng.integers(x0 + 6, x1 - 6, size=180)
    oy = rng.integers(y0 + 6, y1 - 6, size=180)
    for px, py in zip(ox, oy):
        cv2.circle(canvas, (int(px), int(py)), 1, (30, 30, 30), -1)

    # Quadrant percentage text
    cv2.putText(canvas, "Q1 2.1%", (x0 + 8, y0 + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (20, 20, 20), 1, cv2.LINE_AA)
    cv2.putText(canvas, "Q2 16.4%", (x1 - 74, y0 + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (20, 20, 20), 1, cv2.LINE_AA)
    cv2.putText(canvas, "Q3 53.8%", (x0 + 8, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (20, 20, 20), 1, cv2.LINE_AA)
    cv2.putText(canvas, "Q4 27.7%", (x1 - 74, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (20, 20, 20), 1, cv2.LINE_AA)

    return canvas


def make_synthetic_compound_pdf(pdf_path: Path, panels_rgb: List[np.ndarray]) -> None:
    """Create a synthetic PDF containing a 2x2 white-gutter compound figure to test PDF extraction + splitting."""
    assert len(panels_rgb) == 4
    ph, pw = 240, 240
    gutter = 24
    margin = 20
    canvas = np.full((2 * ph + gutter + 2 * margin, 2 * pw + gutter + 2 * margin, 3), 255, dtype=np.uint8)
    slots = [
        (margin, margin),
        (margin + pw + gutter, margin),
        (margin, margin + ph + gutter),
        (margin + pw + gutter, margin + ph + gutter),
    ]
    for img, (sx, sy) in zip(panels_rgb, slots):
        resized = cv2.resize(img, (pw, ph), interpolation=cv2.INTER_AREA)
        canvas[sy : sy + ph, sx : sx + pw] = resized

    ok, png_buf = cv2.imencode(".png", cv2.cvtColor(canvas, cv2.COLOR_RGB2BGR))
    assert ok
    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    page.insert_text((50, 50), "Synthetic Phase 2 Compound Figure Test (Figure 1A-D)", fontsize=12)
    page.insert_image(pymupdf.Rect(60, 80, 535, 555), stream=png_buf.tobytes())
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(pdf_path))
    doc.close()


# ---------------------------------------------------------------------------
# CUDA sm_120 Kernel Verification
# ---------------------------------------------------------------------------


def verify_cuda_rtx5060() -> Dict:
    """Verify CUDA availability and run actual FP16/FP32 matmul + conv2d kernels on RTX 5060."""
    dev = configure_runtime(device="cuda")
    assert torch.cuda.is_available(), "CUDA is NOT available in .venv_gpu!"

    props = torch.cuda.get_device_properties(0)
    cc = (props.major, props.minor)
    reset_peak_vram()

    # FP32 + FP16 matmul kernel execution
    t0 = time.perf_counter()
    a32 = torch.randn((1024, 1024), device=dev, dtype=torch.float32)
    b32 = torch.randn((1024, 1024), device=dev, dtype=torch.float32)
    c32 = torch.matmul(a32, b32)
    a16 = a32.half()
    b16 = b32.half()
    c16 = torch.matmul(a16, b16)

    # FP16 + FP32 Conv2d kernel execution
    x = torch.randn((4, 32, 128, 128), device=dev, dtype=torch.float32)
    w = torch.randn((64, 32, 3, 3), device=dev, dtype=torch.float32)
    y32 = F.conv2d(x, w, padding=1)
    with torch.amp.autocast("cuda", dtype=torch.float16):
        y16 = F.conv2d(x, w, padding=1)
    torch.cuda.synchronize()
    kernel_ms = (time.perf_counter() - t0) * 1000.0

    assert torch.isfinite(c32).all() and torch.isfinite(c16).all(), "Non-finite CUDA matmul output!"
    assert torch.isfinite(y32).all() and torch.isfinite(y16).all(), "Non-finite CUDA conv2d output!"
    max_diff_matmul = float((c32 - c16.float()).abs().max().item())
    max_diff_conv = float((y32 - y16.float()).abs().max().item())

    del a32, b32, c32, a16, b16, c16, x, w, y32, y16
    clear_cuda_cache()

    return {
        "cuda_available": True,
        "device_name": props.name,
        "compute_capability": f"sm_{cc[0]}{cc[1]}",
        "total_vram_mib": round(props.total_memory / (1024**2), 1),
        "torch_version": torch.__version__,
        "torch_cuda_version": torch.version.cuda,
        "torchvision_version": torchvision.__version__,
        "timm_version": timm.__version__,
        "kornia_version": kornia.__version__,
        "opencv_version": cv2.__version__,
        "pymupdf_version": pymupdf.__version__,
        "skimage_version": skimage.__version__,
        "scipy_version": scipy.__version__,
        "pillow_version": PIL.__version__,
        "numpy_version": np.__version__,
        "kernel_test_ms": round(kernel_ms, 2),
        "fp16_vs_fp32_matmul_max_abs_diff": round(max_diff_matmul, 4),
        "fp16_vs_fp32_conv2d_max_abs_diff": round(max_diff_conv, 4),
    }


# ---------------------------------------------------------------------------
# End-to-End 5-Case Verification Suite
# ---------------------------------------------------------------------------


def run_all_tests() -> Dict:
    print("=" * 74)
    print("PHASE 2 IMAGE GPU FORENSICS — END-TO-END VERIFICATION SUITE (RTX 5060)")
    print("=" * 74)

    env_info = verify_cuda_rtx5060()
    print(
        f"[CUDA OK] {env_info['device_name']} ({env_info['compute_capability']}, "
        f"{env_info['total_vram_mib']} MiB) | torch={env_info['torch_version']} | "
        f"kornia={env_info['kornia_version']} | timm={env_info['timm_version']} | "
        f"matmul+conv2d={env_info['kernel_test_ms']} ms"
    )

    work_dir = _THIS_DIR / "_test_artifacts"
    if work_dir.exists():
        shutil.rmtree(work_dir)
    pos_dir = work_dir / "positive_cases"
    neg_dir = work_dir / "negative_controls"
    pdf_dir = work_dir / "pdf_compound"
    pos_dir.mkdir(parents=True, exist_ok=True)
    neg_dir.mkdir(parents=True, exist_ok=True)
    pdf_dir.mkdir(parents=True, exist_ok=True)

    # Shared GPU models (loaded once, reused across tests)
    t_load = time.perf_counter()
    extractor = DINOv2GPUExtractor(model_name="vit_base_patch14_dinov2.lvd142m", device="cuda", use_fp16=True)
    matcher = GPUGeometricMatcher(device="cuda", prefer_kornia=True)
    load_sec = time.perf_counter() - t_load
    print(
        f"[MODELS READY] DINOv2={extractor.model_name} | Matcher={matcher.backend} | load={load_sec:.2f}s"
    )

    # -----------------------------------------------------------------------
    # Build Synthetic Datasets
    # -----------------------------------------------------------------------

    # Case 1: Exact Cat I duplication
    c1_img = make_microscopy_field(384, 384, seed=1001)
    imwrite_unicode(pos_dir / "case1_ctrl_orig.png", cv2.cvtColor(c1_img, cv2.COLOR_RGB2BGR))
    imwrite_unicode(pos_dir / "case1_treated_dup.png", cv2.cvtColor(c1_img, cv2.COLOR_RGB2BGR))

    # Case 2: Cat II cropped + rotated 180 deg + brightness/contrast shifted FOV overlap
    big_fov = make_microscopy_field(720, 720, seed=2002)
    c2_a = big_fov[0:480, 0:480].copy()
    # Overlapping crop [110:550, 120:560] -> overlap in A is x=[120..480] (360px), y=[110..480] (370px) (~68% of B)
    c2_b_raw = big_fov[110:550, 120:560].copy()
    c2_b_rot = apply_dihedral_np(c2_b_raw, "rot180")
    c2_b_shift = np.clip(c2_b_rot.astype(np.float32) * 1.15 + 18.0, 0, 255).astype(np.uint8)
    imwrite_unicode(pos_dir / "case2_fov_a.png", cv2.cvtColor(c2_a, cv2.COLOR_RGB2BGR))
    imwrite_unicode(pos_dir / "case2_fov_b_rot180_bright.png", cv2.cvtColor(c2_b_shift, cv2.COLOR_RGB2BGR))

    # Case 3: Cat II RGB immunofluorescence single-channel DAPI reuse with DIFFERENT GFP channel
    dapi_shared = make_immunofluorescence_channel(384, 384, seed=3001, mode="nuclei")
    gfp_a = make_immunofluorescence_channel(384, 384, seed=3002, mode="gfp")
    gfp_b = make_immunofluorescence_channel(384, 384, seed=3003, mode="gfp")
    zeros_r = np.zeros((384, 384), dtype=np.uint8)
    c3_a = np.stack([zeros_r, gfp_a, dapi_shared], axis=2)
    # Slight brightness adjustment on reused DAPI channel + totally different GFP
    dapi_reused = np.clip(dapi_shared.astype(np.float32) * 0.92 + 5.0, 0, 255).astype(np.uint8)
    c3_b = np.stack([zeros_r, gfp_b, dapi_reused], axis=2)
    imwrite_unicode(pos_dir / "case3_if_sampleA.png", cv2.cvtColor(c3_a, cv2.COLOR_RGB2BGR))
    imwrite_unicode(pos_dir / "case3_if_sampleB_dapi_reuse.png", cv2.cvtColor(c3_b, cv2.COLOR_RGB2BGR))

    # Case 4: Cat III Western blot vertical splice + intra-panel band copy-move clone
    c4_wb, c4_meta = make_western_blot(
        h=190,
        w=480,
        n_lanes=6,
        seed=4004,
        add_vertical_splice_x=245,
        clone_lane_pair=(0, 3),  # Clone lane 1 band into lane 4
    )
    imwrite_unicode(pos_dir / "case4_wb_splice_and_clone.png", cv2.cvtColor(c4_wb, cv2.COLOR_RGB2BGR))

    # Case 5: Clean distinct negative control panels across ALL modalities
    for idx, seed in enumerate((5001, 5002, 5003), start=1):
        m_img = make_microscopy_field(384, 384, seed=seed)
        imwrite_unicode(neg_dir / f"neg_microscopy_{idx}.png", cv2.cvtColor(m_img, cv2.COLOR_RGB2BGR))

    for idx, (sd, sg) in enumerate(((5101, 5201), (5102, 5202)), start=1):
        d_ch = make_immunofluorescence_channel(384, 384, seed=sd, mode="nuclei")
        g_ch = make_immunofluorescence_channel(384, 384, seed=sg, mode="gfp")
        if_img = np.stack([np.zeros((384, 384), dtype=np.uint8), g_ch, d_ch], axis=2)
        imwrite_unicode(neg_dir / f"neg_if_{idx}.png", cv2.cvtColor(if_img, cv2.COLOR_RGB2BGR))

    for idx, seed in enumerate((5301, 5302), start=1):
        wb_clean, _ = make_western_blot(h=190, w=480, n_lanes=6, seed=seed)
        imwrite_unicode(neg_dir / f"neg_wb_{idx}.png", cv2.cvtColor(wb_clean, cv2.COLOR_RGB2BGR))

    for idx, seed in enumerate((5401, 5402), start=1):
        facs_clean = make_facs_plot(size=380, seed=seed)
        imwrite_unicode(neg_dir / f"neg_facs_{idx}.png", cv2.cvtColor(facs_clean, cv2.COLOR_RGB2BGR))

    # Bonus: Synthetic PDF compound-figure test (2x2 figure with 1 exact duplicate inside PDF!)
    pdf_panels = [
        make_microscopy_field(320, 320, seed=6001),
        make_microscopy_field(320, 320, seed=6002),
        make_microscopy_field(320, 320, seed=6001),  # Exact duplicate of panel 1
        make_microscopy_field(320, 320, seed=6004),
    ]
    pdf_file = pdf_dir / "synthetic_paper.pdf"
    make_synthetic_compound_pdf(pdf_file, pdf_panels)

    # -----------------------------------------------------------------------
    # Execute End-to-End Audits
    # -----------------------------------------------------------------------
    print("\n--- Running Positive Cases Audit (Cases 1-4) ---")
    pos_res = run_image_audit(
        input_path=pos_dir,
        output_dir=work_dir / "out_positive",
        split_compound=False,
        run_intra_panel=True,
        extractor=extractor,
        matcher=matcher,
    )

    print("\n--- Running Negative Control Audit (Case 5: 9 Clean Multi-Modal Panels) ---")
    neg_res = run_image_audit(
        input_path=neg_dir,
        output_dir=work_dir / "out_negative",
        split_compound=False,
        run_intra_panel=True,
        extractor=extractor,
        matcher=matcher,
    )

    print("\n--- Running Synthetic PDF Extraction + Compound Splitting Audit ---")
    pdf_extracted = extract_panels_from_pdf(pdf_file, work_dir / "out_pdf_extract", split_compound=True)
    pdf_res = run_image_audit(
        input_path=pdf_file,
        output_dir=work_dir / "out_pdf_audit",
        split_compound=True,
        run_intra_panel=False,
        extractor=extractor,
        matcher=matcher,
    )

    # -----------------------------------------------------------------------
    # Evaluate Strict Pass/Fail Assertions
    # -----------------------------------------------------------------------
    pos_findings = pos_res["findings"]
    neg_findings = neg_res["findings"]

    # Case 1 check
    c1_hits = [
        f
        for f in pos_findings
        if f["tier"] == "L1"
        and "case1_" in f["panel_a_id"]
        and f["panel_b_id"]
        and "case1_" in f["panel_b_id"]
        and f["category"] == "Cat_I_Exact_Duplication"
    ]
    case1_pass = len(c1_hits) >= 1

    # Case 2 check: L1 + orientation == rot180 + accurate homography
    c2_hits = [
        f
        for f in pos_findings
        if f["tier"] == "L1"
        and "case2_" in f["panel_a_id"]
        and f["panel_b_id"]
        and "case2_" in f["panel_b_id"]
        and f["orientation"] == "rot180"
        and "homography" in f["metrics"]
    ]
    c2_homog_err_px = None
    case2_pass = False
    if c2_hits:
        hit = c2_hits[0]
        H = np.array(hit["metrics"]["homography"], dtype=np.float64)
        # In rot180(c2_b_raw), pixel (0,0) in B_rot180 maps back to c2_b_raw's (0,0) which is (120, 110) in A!
        # Wait: let's verify direction of H (B_ori -> A):
        # B_ori = rot180(c2_b_shift) = c2_b_raw (same orientation as A!), whose top-left (0,0) is at (120, 110) in A!
        if "case2_fov_a" in hit["panel_a_id"]:
            test_pt = np.array([[[0.0, 0.0]], [[300.0, 300.0]]], dtype=np.float32)
            mapped = cv2.perspectiveTransform(test_pt, H).reshape(-1, 2)
            gt = np.array([[120.0, 110.0], [420.0, 410.0]], dtype=np.float32)
        else:
            # If pair order swapped (B is panel_a, A is panel_b), H maps rot180(A) -> B
            test_pt = np.array([[[479.0 - 120.0, 479.0 - 110.0]]], dtype=np.float32)
            mapped = cv2.perspectiveTransform(test_pt, H).reshape(-1, 2)
            gt = np.array([[439.0, 439.0]], dtype=np.float32)
        c2_homog_err_px = round(float(np.linalg.norm(mapped - gt, axis=1).mean()), 3)
        case2_pass = c2_homog_err_px <= 5.0

    # Case 3 check: L1 single-channel Blue (DAPI) reuse
    c3_hits = [
        f
        for f in pos_findings
        if f["tier"] == "L1"
        and "case3_" in f["panel_a_id"]
        and f["panel_b_id"]
        and "case3_" in f["panel_b_id"]
        and f["category"] == "Cat_II_Single_Channel_Reuse"
        and "ch_B" in f["channel"]
    ]
    case3_pass = len(c3_hits) >= 1

    # Case 4a check: Western blot vertical splice near x=245
    c4_splice_hits = [
        f
        for f in pos_findings
        if f["tier"] in ("L1", "L2")
        and "case4_" in f["panel_a_id"]
        and f["category"] == "Cat_III_Splice_Discontinuity"
        and f["metrics"].get("axis") == "vertical"
        and abs(int(f["metrics"].get("position_px", -999)) - 245) <= 6
    ]
    case4a_pass = len(c4_splice_hits) >= 1

    # Case 4b check: Intra-panel band copy-move clone
    c4_clone_hits = [
        f
        for f in pos_findings
        if f["tier"] in ("L1", "L2")
        and "case4_" in f["panel_a_id"]
        and f["category"] == "Cat_III_Intra_Panel_Copy_Move"
    ]
    case4b_pass = len(c4_clone_hits) >= 1

    # Case 5 check: ZERO false positive L1 alerts on all 9 clean multi-modal panels!
    neg_l1 = [f for f in neg_findings if f["tier"] == "L1"]
    neg_l2 = [f for f in neg_findings if f["tier"] == "L2"]
    case5_pass = len(neg_l1) == 0

    # PDF compound split + duplicate detection check
    pdf_l1 = [f for f in pdf_res["findings"] if f["tier"] == "L1"]
    pdf_pass = (len(pdf_extracted) == 4) and (len(pdf_l1) >= 1)

    # Check HTML + JSON output existence
    report_files_ok = (
        Path(pos_res["findings_json_path"]).exists()
        and Path(pos_res["report_html_path"]).exists()
        and Path(pos_res["report_html_path"]).stat().st_size > 2000
    )

    summary = {
        "environment": env_info,
        "cases": {
            "case1_exact_dup_L1": {"passed": case1_pass, "hits": len(c1_hits), "detail": c1_hits[0]["metrics"] if c1_hits else None},
            "case2_crop_rot180_bright_L1": {
                "passed": case2_pass,
                "hits": len(c2_hits),
                "homography_mean_err_px": c2_homog_err_px,
                "detail": {k: v for k, v in c2_hits[0]["metrics"].items() if k != "homography"} if c2_hits else None,
            },
            "case3_if_dapi_channel_reuse_L1": {"passed": case3_pass, "hits": len(c3_hits), "detail": c3_hits[0]["metrics"] if c3_hits else None},
            "case4a_wb_vertical_splice": {"passed": case4a_pass, "hits": len(c4_splice_hits), "detail": c4_splice_hits[0]["metrics"] if c4_splice_hits else None},
            "case4b_wb_band_copymove": {"passed": case4b_pass, "hits": len(c4_clone_hits), "detail": c4_clone_hits[0]["metrics"] if c4_clone_hits else None},
            "case5_clean_negatives_zero_L1": {
                "passed": case5_pass,
                "negative_panels_tested": neg_res["telemetry"]["num_panels"],
                "l1_false_positives": len(neg_l1),
                "l2_alerts": len(neg_l2),
                "unexpected_findings": [f["summary"] for f in neg_findings],
            },
            "bonus_pdf_compound_split": {
                "passed": pdf_pass,
                "extracted_subpanels": len(pdf_extracted),
                "pdf_l1_hits": len(pdf_l1),
            },
            "report_artifacts_generated": report_files_ok,
        },
        "benchmarks": {
            "positive_suite_telemetry": pos_res["telemetry"],
            "negative_suite_telemetry": neg_res["telemetry"],
            "pdf_suite_telemetry": pdf_res["telemetry"],
        },
        "all_passed": all(
            [case1_pass, case2_pass, case3_pass, case4a_pass, case4b_pass, case5_pass, pdf_pass, report_files_ok]
        ),
    }

    summary_path = work_dir / "test_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n" + "=" * 74)
    print("SELF-TEST RESULTS SUMMARY")
    print("=" * 74)
    for k, v in summary["cases"].items():
        if isinstance(v, dict):
            status = "PASS" if v["passed"] else "FAIL"
            print(f"  [{status}] {k}")
        else:
            print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    print("-" * 74)
    print(
        f"Positive Suite: {pos_res['telemetry']['num_panels']} panels | "
        f"{pos_res['telemetry']['ms_per_panel']} ms/panel | "
        f"Peak VRAM allocated={pos_res['telemetry']['vram_peak_allocated_mb']} MiB "
        f"(reserved={pos_res['telemetry']['vram_peak_reserved_mb']} MiB)"
    )
    print(
        f"Negative Suite: {neg_res['telemetry']['num_panels']} panels | "
        f"{neg_res['telemetry']['ms_per_panel']} ms/panel | "
        f"Peak VRAM allocated={neg_res['telemetry']['vram_peak_allocated_mb']} MiB "
        f"(reserved={neg_res['telemetry']['vram_peak_reserved_mb']} MiB)"
    )
    print(f"Summary JSON: {summary_path}")
    print(f"HTML Report:  {pos_res['report_html_path']}")
    print("=" * 74)

    return summary


if __name__ == "__main__":
    res = run_all_tests()
    raise SystemExit(0 if res["all_passed"] else 1)
