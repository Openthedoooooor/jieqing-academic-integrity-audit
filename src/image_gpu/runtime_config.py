"""Runtime configuration and strict low-CPU / GPU VRAM guardrails for image_gpu."""

from __future__ import annotations

import gc
import os
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple

# Enforce strict low-CPU policy BEFORE importing numpy/torch/cv2 when possible.
DEFAULT_CPU_THREADS = 2
DEFAULT_HF_ENDPOINT = "https://hf-mirror.com"
MAX_VRAM_GIB = 5.5


def apply_env_guardrails(
    cpu_threads: int = DEFAULT_CPU_THREADS,
    hf_endpoint: str = DEFAULT_HF_ENDPOINT,
) -> None:
    """Set environment variables to keep CPU usage minimal and use domestic HF mirror."""
    t_str = str(max(1, int(cpu_threads)))
    for var in (
        "OMP_NUM_THREADS",
        "MKL_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "NUMEXPR_NUM_THREADS",
    ):
        os.environ[var] = t_str
    os.environ.setdefault("HF_ENDPOINT", hf_endpoint)
    os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
    if os.name != "nt":
        os.environ.setdefault("PYTORCH_ALLOC_CONF", "expandable_segments:True")


apply_env_guardrails()

import cv2  # noqa: E402
import hashlib  # noqa: E402
from pathlib import Path  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402


def imread_unicode(path: str | Path, flags: int = cv2.IMREAD_COLOR) -> Optional[np.ndarray]:
    """Read an image safely on Windows paths containing non-ASCII (e.g. CJK) characters."""
    p = Path(path)
    if not p.exists():
        return None
    data = np.fromfile(str(p), dtype=np.uint8)
    if data.size == 0:
        return None
    return cv2.imdecode(data, flags)


def imwrite_unicode(path: str | Path, img: np.ndarray, params: Optional[List[int]] = None) -> bool:
    """Write an image safely on Windows paths containing non-ASCII characters."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    ext = p.suffix.lower() or ".png"
    ok, buf = cv2.imencode(ext, img, params or [])
    if not ok:
        return False
    p.write_bytes(buf.tobytes())
    return True


def load_rgb_image(path: str | Path) -> np.ndarray:
    """Load an image as an HxWx3 uint8 RGB numpy array (Unicode-path safe)."""
    bgr = imread_unicode(path, cv2.IMREAD_COLOR)
    if bgr is None:
        raise FileNotFoundError(f"Unable to read image: {path}")
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def compute_pixel_sha256(img: np.ndarray) -> str:
    """Compute a deterministic SHA-256 hash over canonical image shape and raw pixel bytes."""
    arr = np.ascontiguousarray(img)
    h = hashlib.sha256()
    h.update(f"{arr.shape}:{arr.dtype}:".encode("ascii"))
    h.update(arr.tobytes())
    return h.hexdigest()


_INTEROP_CONFIGURED = False


def configure_runtime(
    device: str = "cuda",
    cpu_threads: int = DEFAULT_CPU_THREADS,
    max_vram_gib: float = MAX_VRAM_GIB,
) -> torch.device:
    """Apply strict CPU thread caps and configure PyTorch/OpenCV for RTX 5060."""
    global _INTEROP_CONFIGURED
    apply_env_guardrails(cpu_threads=cpu_threads)

    cv2.setNumThreads(cpu_threads)
    torch.set_num_threads(cpu_threads)
    if not _INTEROP_CONFIGURED:
        try:
            torch.set_num_interop_threads(1)
        except RuntimeError:
            pass
        _INTEROP_CONFIGURED = True

    if device == "cuda" and torch.cuda.is_available():
        dev = torch.device("cuda:0")
        # Cap PyTorch CUDA caching allocator fraction to stay within VRAM budget
        try:
            total_bytes = torch.cuda.get_device_properties(dev).total_memory
            total_gib = total_bytes / (1024**3)
            frac = min(0.90, max(0.30, max_vram_gib / max(total_gib, 1.0)))
            torch.cuda.set_per_process_memory_fraction(frac, device=dev)
        except Exception:
            pass
        torch.backends.cudnn.benchmark = False
        return dev

    return torch.device("cpu")


def clear_cuda_cache() -> None:
    """Release cached GPU memory and run Python garbage collection."""
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.synchronize()
        torch.cuda.empty_cache()


def get_vram_stats_mb() -> Dict[str, float]:
    """Return current and peak PyTorch CUDA VRAM statistics in MiB."""
    if not torch.cuda.is_available():
        return {"allocated_mb": 0.0, "reserved_mb": 0.0, "peak_allocated_mb": 0.0, "peak_reserved_mb": 0.0}
    return {
        "allocated_mb": round(torch.cuda.memory_allocated() / (1024**2), 2),
        "reserved_mb": round(torch.cuda.memory_reserved() / (1024**2), 2),
        "peak_allocated_mb": round(torch.cuda.max_memory_allocated() / (1024**2), 2),
        "peak_reserved_mb": round(torch.cuda.max_memory_reserved() / (1024**2), 2),
    }


def reset_peak_vram() -> None:
    """Reset PyTorch CUDA peak memory tracking counters."""
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()


class EvidenceTier(str, Enum):
    """Evidence strength tier aligned with Phase 1 project standards."""

    L1 = "L1"  # High-certainty objective technical anomaly
    L2 = "L2"  # Moderate-to-high suspicion requiring original data verification
    L3 = "L3"  # Weak triage signal only


class AnomalyCategory(str, Enum):
    """Bik (mBio 2016) + modern forensic anomaly categories."""

    CAT_I_EXACT = "Cat_I_Exact_Duplication"
    CAT_II_TRANSFORMED = "Cat_II_Transformed_Overlap"
    CAT_II_CHANNEL_REUSE = "Cat_II_Single_Channel_Reuse"
    CAT_II_FACS_REUSE = "Cat_II_FACS_PointCloud_Reuse"
    CAT_III_SPLICE = "Cat_III_Splice_Discontinuity"
    CAT_III_COPY_MOVE = "Cat_III_Intra_Panel_Copy_Move"
    CAT_III_ELA_NOISE = "Cat_III_ELA_Noise_Inconsistency"


@dataclass
class PanelRecord:
    """Metadata record for an extracted image or compound-figure sub-panel."""

    panel_id: str
    paper_id: str
    source_file: str
    image_path: str
    page: int  # 1-indexed for PDF, 0 for standalone image
    bbox: Tuple[float, float, float, float]  # (x0, y0, x1, y1) in PDF pts or parent px
    width: int
    height: int
    sha256: str
    is_subpanel: bool = False
    parent_panel_id: Optional[str] = None
    pdf_xref: Optional[int] = None
    extra: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ForensicFinding:
    """Structured forensic finding emitted by the image GPU pipeline."""

    finding_id: str
    tier: str  # "L1" | "L2" | "L3"
    category: str
    summary: str
    panel_a_id: str
    panel_b_id: Optional[str] = None
    channel: str = "rgb"
    orientation: Optional[str] = None
    metrics: Dict[str, Any] = field(default_factory=dict)
    boxes_a: List[List[int]] = field(default_factory=list)  # [[x0, y0, x1, y1], ...]
    boxes_b: List[List[int]] = field(default_factory=list)
    evidence_image_path: Optional[str] = None
    extra: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
