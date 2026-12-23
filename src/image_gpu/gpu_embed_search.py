"""GPU-accelerated DINOv2 embedding extraction, channel-split IF indexing, and cosine retrieval."""

from __future__ import annotations

import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from .runtime_config import (
    PanelRecord,
    apply_env_guardrails,
    clear_cuda_cache,
    configure_runtime,
    load_rgb_image,
)

apply_env_guardrails()

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import timm  # noqa: E402
import torch  # noqa: E402
import torch.nn.functional as F  # noqa: E402

DIHEDRAL_NAMES: Tuple[str, ...] = (
    "orig",
    "rot90",
    "rot180",
    "rot270",
    "hflip",
    "vflip",
    "transpose",
    "anti_transpose",
)

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


def apply_dihedral_np(img: np.ndarray, name: str) -> np.ndarray:
    """Apply one of the 8 D4 dihedral symmetries to an HxW or HxWxC numpy image."""
    if name == "orig":
        return img
    if name == "rot90":
        return np.ascontiguousarray(np.rot90(img, k=1))
    if name == "rot180":
        return np.ascontiguousarray(np.rot90(img, k=2))
    if name == "rot270":
        return np.ascontiguousarray(np.rot90(img, k=3))
    if name == "hflip":
        return np.ascontiguousarray(np.fliplr(img))
    if name == "vflip":
        return np.ascontiguousarray(np.flipud(img))
    if name == "transpose":
        return np.ascontiguousarray(np.transpose(img, (1, 0, 2) if img.ndim == 3 else (1, 0)))
    if name == "anti_transpose":
        return np.ascontiguousarray(np.rot90(np.flipud(img), k=1))
    raise ValueError(f"Unknown dihedral orientation: {name}")


def _robust_normalize_channel(ch: np.ndarray) -> np.ndarray:
    """Percentile-stretch a single-channel 2D uint8 array to uint8 [0, 255]."""
    arr = ch.astype(np.float32)
    lo = float(np.percentile(arr, 0.5))
    hi = float(np.percentile(arr, 99.5))
    if hi - lo < 1e-3:
        return ch.copy()
    stretched = np.clip((arr - lo) / (hi - lo) * 255.0, 0.0, 255.0)
    return stretched.astype(np.uint8)


def is_channel_informative(ch: np.ndarray) -> bool:
    """Reject empty/flat channels (e.g., blank Red/Green channel in DAPI+Magenta images)."""
    std = float(np.std(ch))
    if std < 7.0:
        return False
    p1, p99 = np.percentile(ch, [1.0, 99.0])
    if float(p99 - p1) < 25.0:
        return False
    med = float(np.median(ch))
    active_frac = float(np.mean(np.abs(ch.astype(np.float32) - med) > 15.0))
    return active_frac >= 0.010


def extract_channel_views(
    img_rgb: np.ndarray,
    include_channel_splits: bool = True,
) -> Dict[str, np.ndarray]:
    """Return dict mapping channel name -> HxWx3 uint8 RGB view for DINOv2.

    Always includes ``rgb`` (or ``gray`` for grayscale inputs). For chromatic images
    (e.g., RGB immunofluorescence), also extracts normalized informative ``ch_R``,
    ``ch_G``, ``ch_B``, and ``gray`` views.
    """
    views: Dict[str, np.ndarray] = {"rgb": img_rgb}
    if not include_channel_splits:
        return views

    r = img_rgb[:, :, 0]
    g = img_rgb[:, :, 1]
    b = img_rgb[:, :, 2]

    diff_rg = float(np.mean(np.abs(r.astype(np.int16) - g.astype(np.int16))))
    diff_gb = float(np.mean(np.abs(g.astype(np.int16) - b.astype(np.int16))))
    is_color = (diff_rg >= 4.0) or (diff_gb >= 4.0)

    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)
    gray_norm = _robust_normalize_channel(gray)
    views["gray"] = np.repeat(gray_norm[:, :, None], 3, axis=2)

    if is_color:
        # On dark-background fluorescence images, reject channels whose only bright pixels are
        # neutral white panel letters ("A", "E") or white scale bars (where R≈G≈B, chroma < 24)!
        is_dark_fl = float(np.median(gray)) <= 55.0
        chroma = None
        if is_dark_fl:
            ri, gi, bi = r.astype(np.int16), g.astype(np.int16), b.astype(np.int16)
            chroma = np.maximum(np.maximum(ri, gi), bi) - np.minimum(np.minimum(ri, gi), bi)

        active_chs: Dict[str, np.ndarray] = {}
        for cname, ch, others_min in (
            ("ch_R", r, np.minimum(g, b)),
            ("ch_G", g, np.minimum(r, b)),
            ("ch_B", b, np.minimum(r, g)),
        ):
            if not is_channel_informative(ch):
                continue
            if is_dark_fl and chroma is not None:
                # Require genuine colored fluorescence pixels in this channel, not just white text or noise specks!
                contrib = (chroma >= 24) & ((ch.astype(np.int16) - others_min.astype(np.int16)) >= 20) & (ch >= 35)
                if int(contrib.sum()) < max(160, int(0.006 * ch.size)):
                    continue
            active_chs[cname] = ch

        # Split R/G/B channels when channels are independent (e.g., immunofluorescence with
        # separate fluorophores or dark/empty channels), skipping redundant splits when R≈G≈B
        # are >0.82 correlated brightfield luminance copies.
        independent = len(active_chs) in (1, 2)
        if not independent and len(active_chs) == 3:
            keys = list(active_chs.keys())
            min_corr = 1.0
            for idx_i in range(len(keys)):
                for idx_j in range(idx_i + 1, len(keys)):
                    a_s = active_chs[keys[idx_i]][::4, ::4].astype(np.float32).ravel()
                    b_s = active_chs[keys[idx_j]][::4, ::4].astype(np.float32).ravel()
                    a_c, b_c = a_s - a_s.mean(), b_s - b_s.mean()
                    den = float(np.sqrt(np.sum(a_c * a_c) * np.sum(b_c * b_c)))
                    corr = float(np.sum(a_c * b_c) / den) if den > 1e-6 else 1.0
                    min_corr = min(min_corr, abs(corr))
            independent = min_corr < 0.82

        if independent:
            for cname, ch in active_chs.items():
                ch_norm = _robust_normalize_channel(ch)
                views[cname] = np.repeat(ch_norm[:, :, None], 3, axis=2)
    return views


@dataclass
class RetrievalCandidate:
    """Candidate duplicate/overlap pair surfaced by GPU DINOv2 retrieval."""

    panel_a_id: str
    panel_b_id: str
    channel_a: str
    channel_b: str
    cosine_sim: float
    best_dihedral_hint: str
    exact_sha256_match: bool = False


class DINOv2GPUExtractor:
    """Shared RTX 5060 FP16 DINOv2 extractor for global retrieval and dense patch analysis."""

    def __init__(
        self,
        model_name: str = "vit_base_patch14_dinov2.lvd142m",
        device: str = "cuda",
        img_size: int = 280,
        batch_size: int = 16,
        use_fp16: bool = True,
    ) -> None:
        self.device = configure_runtime(device=device)
        self.model_name = model_name
        self.img_size = int(img_size)
        self.batch_size = max(1, int(batch_size))
        self.use_fp16 = bool(use_fp16 and self.device.type == "cuda")

        # dynamic_img_size=True allows 280x280 for fast global retrieval and 448/518 for dense copy-move
        self.model = timm.create_model(
            model_name,
            pretrained=True,
            num_classes=0,
            dynamic_img_size=True,
        )
        self.model.eval().to(self.device)
        self.patch_size = int(self.model.patch_embed.patch_size[0])
        self.num_prefix_tokens = int(getattr(self.model, "num_prefix_tokens", 1))
        self.embed_dim = int(getattr(self.model, "num_features", 768))

        self._mean = torch.tensor(IMAGENET_MEAN, device=self.device, dtype=torch.float32).view(1, 3, 1, 1)
        self._std = torch.tensor(IMAGENET_STD, device=self.device, dtype=torch.float32).view(1, 3, 1, 1)

    def _preprocess_batch(self, imgs_rgb: Sequence[np.ndarray], target_size: int) -> torch.Tensor:
        """Resize RGB uint8 numpy images to (B, 3, target_size, target_size) normalized tensor."""
        # Ensure target_size is a multiple of patch_size
        size = max(self.patch_size * 4, (int(target_size) // self.patch_size) * self.patch_size)
        resized = [
            cv2.resize(img, (size, size), interpolation=cv2.INTER_AREA if min(img.shape[:2]) > size else cv2.INTER_LINEAR)
            for img in imgs_rgb
        ]
        arr = np.stack(resized, axis=0)  # (B, H, W, 3) uint8
        tensor = torch.from_numpy(arr).to(self.device, non_blocking=False).permute(0, 3, 1, 2).float() / 255.0
        return (tensor - self._mean) / self._std

    @torch.inference_mode()
    def embed_images(
        self,
        imgs_rgb: Sequence[np.ndarray],
        target_size: Optional[int] = None,
    ) -> np.ndarray:
        """Compute L2-normalized global (CLS + GeM/mean-patch) embeddings in FP16 on GPU."""
        if not imgs_rgb:
            return np.zeros((0, self.embed_dim * 2), dtype=np.float32)

        sz = target_size or self.img_size
        chunks: List[np.ndarray] = []
        for start in range(0, len(imgs_rgb), self.batch_size):
            batch_imgs = imgs_rgb[start : start + self.batch_size]
            x = self._preprocess_batch(batch_imgs, target_size=sz)
            with torch.amp.autocast("cuda", dtype=torch.float16, enabled=self.use_fp16):
                feats = self.model.forward_features(x)
                cls_tok = F.normalize(feats[:, 0, :].float(), p=2, dim=-1)
                patch_toks = feats[:, self.num_prefix_tokens :, :].float()
                mean_patch = F.normalize(patch_toks.mean(dim=1), p=2, dim=-1)
                # Weighted concatenation balances global semantics and local partial-FOV textures
                combined = torch.cat([cls_tok * 0.65, mean_patch * 0.76], dim=-1)
                combined = F.normalize(combined, p=2, dim=-1)
            chunks.append(combined.cpu().numpy().astype(np.float32))
            del x, feats, cls_tok, patch_toks, mean_patch, combined

        return np.concatenate(chunks, axis=0)

    @torch.inference_mode()
    def extract_dense_patches(
        self,
        img_rgb: np.ndarray,
        target_size: int = 448,
    ) -> Tuple[torch.Tensor, int, int]:
        """Extract L2-normalized dense patch tokens on GPU: returns ``(patches [N, D], Hp, Wp)``."""
        sz = max(self.patch_size * 8, (int(target_size) // self.patch_size) * self.patch_size)
        x = self._preprocess_batch([img_rgb], target_size=sz)
        with torch.amp.autocast("cuda", dtype=torch.float16, enabled=self.use_fp16):
            feats = self.model.forward_features(x)
            patch_toks = feats[0, self.num_prefix_tokens :, :].float()
            patch_toks = F.normalize(patch_toks, p=2, dim=-1)
        hp = sz // self.patch_size
        wp = sz // self.patch_size
        del x, feats
        return patch_toks, hp, wp


class PanelVectorIndex:
    """GPU cosine similarity index supporting intra-paper and cross-paper author-cohort search."""

    def __init__(self) -> None:
        self.panel_ids: List[str] = []
        self.paper_ids: List[str] = []
        self.channels: List[str] = []
        self.sha256s: List[str] = []
        self.embeddings_orig: Optional[np.ndarray] = None  # (M, D) float16
        self.embeddings_d4: Optional[np.ndarray] = None  # (M, 8, D) float16 (optional)

    def __len__(self) -> int:
        return len(self.panel_ids)

    def build_from_panels(
        self,
        panels: Sequence[PanelRecord],
        extractor: DINOv2GPUExtractor,
        include_channel_splits: bool = True,
        compute_d4_views: bool = True,
    ) -> Dict[str, float]:
        """Extract embeddings for all panels (RGB + active R/G/B/Gray + optional D4 views)."""
        t0 = time.perf_counter()
        orig_imgs: List[np.ndarray] = []
        entry_meta: List[Tuple[str, str, str, str]] = []

        for rec in panels:
            img_rgb = load_rgb_image(rec.image_path)
            views = extract_channel_views(img_rgb, include_channel_splits=include_channel_splits)
            for cname, view_img in views.items():
                orig_imgs.append(view_img)
                entry_meta.append((rec.panel_id, rec.paper_id, cname, rec.sha256))

        if not orig_imgs:
            self.panel_ids, self.paper_ids, self.channels, self.sha256s = [], [], [], []
            self.embeddings_orig = np.zeros((0, extractor.embed_dim * 2), dtype=np.float16)
            self.embeddings_d4 = None
            return {"num_panels": 0, "num_views": 0, "elapsed_sec": 0.0}

        emb_orig = extractor.embed_images(orig_imgs).astype(np.float16)
        self.panel_ids = [m[0] for m in entry_meta]
        self.paper_ids = [m[1] for m in entry_meta]
        self.channels = [m[2] for m in entry_meta]
        self.sha256s = [m[3] for m in entry_meta]
        self.embeddings_orig = emb_orig

        if compute_d4_views:
            m = len(orig_imgs)
            d = emb_orig.shape[1]
            emb_d4 = np.empty((m, len(DIHEDRAL_NAMES), d), dtype=np.float16)
            emb_d4[:, 0, :] = emb_orig
            for o_idx, oname in enumerate(DIHEDRAL_NAMES[1:], start=1):
                rot_imgs = [apply_dihedral_np(im, oname) for im in orig_imgs]
                emb_d4[:, o_idx, :] = extractor.embed_images(rot_imgs).astype(np.float16)
            self.embeddings_d4 = emb_d4
        else:
            self.embeddings_d4 = None

        clear_cuda_cache()
        elapsed = time.perf_counter() - t0
        return {
            "num_panels": len(panels),
            "num_views": len(orig_imgs),
            "elapsed_sec": round(elapsed, 4),
            "ms_per_panel": round((elapsed * 1000.0) / max(len(panels), 1), 2),
        }

    def save(self, index_dir: str | Path) -> None:
        """Persist vector index + metadata for cross-paper author-cohort reuse."""
        p = Path(index_dir)
        p.mkdir(parents=True, exist_ok=True)
        meta = {
            "panel_ids": self.panel_ids,
            "paper_ids": self.paper_ids,
            "channels": self.channels,
            "sha256s": self.sha256s,
        }
        (p / "index_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        if self.embeddings_orig is not None:
            np.save(str(p / "embeddings_orig.npy"), self.embeddings_orig)
        if self.embeddings_d4 is not None:
            np.save(str(p / "embeddings_d4.npy"), self.embeddings_d4)

    @classmethod
    def load(cls, index_dir: str | Path) -> "PanelVectorIndex":
        p = Path(index_dir)
        meta = json.loads((p / "index_meta.json").read_text(encoding="utf-8"))
        idx = cls()
        idx.panel_ids = list(meta["panel_ids"])
        idx.paper_ids = list(meta["paper_ids"])
        idx.channels = list(meta["channels"])
        idx.sha256s = list(meta["sha256s"])
        orig_p = p / "embeddings_orig.npy"
        if orig_p.exists():
            idx.embeddings_orig = np.load(str(orig_p))
        d4_p = p / "embeddings_d4.npy"
        if d4_p.exists():
            idx.embeddings_d4 = np.load(str(d4_p))
        return idx

    @staticmethod
    def _channels_compatible(ch_a: str, ch_b: str, allow_cross_single_channel: bool) -> bool:
        if ch_a == ch_b:
            return True
        single_set = {"ch_R", "ch_G", "ch_B"}
        if allow_cross_single_channel and (ch_a in single_set) and (ch_b in single_set):
            return True
        # Allow single-channel immunofluorescence vs grayscale panel
        if (ch_a in single_set and ch_b == "gray") or (ch_b in single_set and ch_a == "gray"):
            return True
        return False

    @torch.inference_mode()
    def search_pairs(
        self,
        gallery: Optional["PanelVectorIndex"] = None,
        device: Optional[torch.device] = None,
        rgb_threshold: float = 0.62,
        channel_threshold: float = 0.72,
        top_k: int = 12,
        cross_paper_only: bool = False,
        allow_cross_single_channel: bool = True,
        chunk_size: int = 512,
    ) -> List[RetrievalCandidate]:
        """GPU cosine similarity retrieval across intra-paper or query-vs-cohort gallery."""
        if self.embeddings_orig is None or len(self) == 0:
            return []

        is_self = gallery is None
        gal = self if is_self else gallery
        if gal.embeddings_orig is None or len(gal) == 0:
            return []

        dev = device or (torch.device("cuda:0") if torch.cuda.is_available() else torch.device("cpu"))
        q_orig = torch.from_numpy(self.embeddings_orig.astype(np.float32)).to(dev)
        g_orig = torch.from_numpy(gal.embeddings_orig.astype(np.float32)).to(dev)
        q_d4 = (
            torch.from_numpy(self.embeddings_d4.astype(np.float32)).to(dev)
            if self.embeddings_d4 is not None
            else None
        )

        # Track best score per (ordered_pair, channel_pair)
        best_map: Dict[Tuple[str, str, str, str], RetrievalCandidate] = {}

        # 1) Guaranteed exact SHA-256 hits (only on rgb channel to avoid duplicating across views)
        gal_sha_map: Dict[str, List[int]] = {}
        for j, (ch, sha) in enumerate(zip(gal.channels, gal.sha256s)):
            if ch == "rgb":
                gal_sha_map.setdefault(sha, []).append(j)

        for i, (pa, pap_a, ch_a, sha_a) in enumerate(
            zip(self.panel_ids, self.paper_ids, self.channels, self.sha256s)
        ):
            if ch_a != "rgb":
                continue
            for j in gal_sha_map.get(sha_a, []):
                pb = gal.panel_ids[j]
                if pa == pb:
                    continue
                if cross_paper_only and pap_a == gal.paper_ids[j]:
                    continue
                key = (min(pa, pb), max(pa, pb), "rgb", "rgb") if is_self else (pa, pb, "rgb", "rgb")
                best_map[key] = RetrievalCandidate(
                    panel_a_id=key[0],
                    panel_b_id=key[1],
                    channel_a="rgb",
                    channel_b="rgb",
                    cosine_sim=1.0,
                    best_dihedral_hint="orig",
                    exact_sha256_match=True,
                )

        # 2) Chunked GPU cosine similarity over D4 views (or orig only)
        nq = len(self)
        ng = len(gal)
        for q_start in range(0, nq, chunk_size):
            q_end = min(nq, q_start + chunk_size)
            if q_d4 is not None:
                # (C, 8, D) x (D, ng) -> (C, 8, ng) -> max over 8 orientations
                sub_d4 = q_d4[q_start:q_end]  # (C, 8, D)
                sim_all = torch.einsum("cod,gd->cog", sub_d4, g_orig)
                sim_max, arg_ori = sim_all.max(dim=1)  # (C, ng)
                del sim_all
            else:
                sim_max = torch.matmul(q_orig[q_start:q_end], g_orig.T)
                arg_ori = torch.zeros_like(sim_max, dtype=torch.long)

            k_eff = min(top_k + 4, ng)
            vals, idxs = torch.topk(sim_max, k=k_eff, dim=1)
            vals_np = vals.cpu().numpy()
            idxs_np = idxs.cpu().numpy()
            arg_ori_np = arg_ori.gather(1, idxs).cpu().numpy()
            del sim_max, arg_ori, vals, idxs

            for local_i in range(q_end - q_start):
                i = q_start + local_i
                pa = self.panel_ids[i]
                pap_a = self.paper_ids[i]
                ch_a = self.channels[i]

                for rank in range(k_eff):
                    score = float(vals_np[local_i, rank])
                    j = int(idxs_np[local_i, rank])
                    pb = gal.panel_ids[j]
                    if pa == pb:
                        continue
                    if cross_paper_only and pap_a == gal.paper_ids[j]:
                        continue
                    ch_b = gal.channels[j]
                    if not self._channels_compatible(ch_a, ch_b, allow_cross_single_channel):
                        continue

                    thresh = rgb_threshold if (ch_a == "rgb" and ch_b == "rgb") else channel_threshold
                    if score < thresh:
                        continue

                    ori_name = DIHEDRAL_NAMES[int(arg_ori_np[local_i, rank])]
                    if is_self and pa > pb:
                        pair_a, pair_b = pb, pa
                        ca, cb = ch_b, ch_a
                    else:
                        pair_a, pair_b = pa, pb
                        ca, cb = ch_a, ch_b

                    key = (pair_a, pair_b, ca, cb)
                    prev = best_map.get(key)
                    if prev is None or (not prev.exact_sha256_match and score > prev.cosine_sim):
                        best_map[key] = RetrievalCandidate(
                            panel_a_id=pair_a,
                            panel_b_id=pair_b,
                            channel_a=ca,
                            channel_b=cb,
                            cosine_sim=round(score, 5),
                            best_dihedral_hint=ori_name,
                            exact_sha256_match=False,
                        )

        del q_orig, g_orig
        if q_d4 is not None:
            del q_d4
        clear_cuda_cache()

        results = sorted(
            best_map.values(),
            key=lambda c: (1 if c.exact_sha256_match else 0, c.cosine_sim),
            reverse=True,
        )
        return results
