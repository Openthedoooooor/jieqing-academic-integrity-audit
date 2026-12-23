import json
import math
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
from vector_excel.pdf_vector_spectra import (
    extract_vectors_from_pdf,
    _resample_and_extract_residual,
    _compare_curve_pair,
    _detect_flat_zero_noise_segments,
    _detect_scatter_overlap,
)

BASE = Path("/home/auditor/10T3/paper_audit/benchmarks_real/case4_vector_spectra")
PDFS = [
    ("RET_PMC10507034", BASE / "retracted/PMC10507034/PMC10507034.pdf"),
    ("CLEAN_PMC12868849", BASE / "clean_controls/PMC12868849/PMC12868849.pdf"),
    ("CLEAN_PMC12855986", BASE / "clean_controls/PMC12855986/PMC12855986.pdf"),
]


def residual_diagnostics(curve):
    n = len(curve.x)
    n_g = max(80, min(800, n))
    xg = np.linspace(curve.x[0], curve.x[-1], n_g)
    y_u, base, res, trim = _resample_and_extract_residual(curve, xg)
    r = res[trim:-trim]
    if len(r) < 10:
        return {}
    std_r = float(np.std(r))
    rel_noise = std_r / max(curve.y_span, 1e-6)
    # Power spectral entropy of residual (white/physical noise has flat broad spectrum -> high entropy;
    # smooth curve / periodic tick / ringing has energy concentrated in few bins -> low entropy!)
    fft_mag = np.abs(np.fft.rfft(r - np.mean(r))) ** 2
    fft_mag = fft_mag[1:]  # drop DC
    tot = float(np.sum(fft_mag))
    if tot > 1e-20:
        p = fft_mag / tot
        p_nz = p[p > 0]
        spec_ent = float(-np.sum(p_nz * np.log2(p_nz)) / math.log2(max(2, len(fft_mag))))
    else:
        spec_ent = 0.0
    # Lag-1 autocorrelation of residual (true high-freq physical noise has low |ac1|; smooth spline / ringing has high |ac1|!)
    ac1 = float(np.corrcoef(r[:-1], r[1:])[0, 1]) if len(r) > 3 and std_r > 1e-12 else 1.0
    # Fraction of vertices with nonzero curvature (second diff)
    d2 = np.abs(np.diff(curve.y, 2))
    nz_d2 = float(np.mean(d2 > 1e-4 * max(curve.y_span, 1.0))) if len(d2) > 0 else 0.0
    # Fraction of residual points whose |r| > 0.25 * std_r (spread out vs isolated spikes/ringing)
    mad_r = float(np.median(np.abs(r - np.median(r)))) * 1.4826
    kurt_proxy = std_r / max(mad_r, 1e-12)  # Gaussian ~ 1.0; isolated spike/ringing >> 3.0!
    return {
        "n_vert": n,
        "x_span": round(curve.x_span, 1),
        "y_span": round(curve.y_span, 1),
        "rel_noise": round(rel_noise, 6),
        "spec_ent": round(spec_ent, 3),
        "ac1": round(ac1, 3),
        "kurt_proxy": round(kurt_proxy, 2),
        "nz_d2": round(nz_d2, 3),
        "bbox": [round(v, 1) for v in curve.bbox],
    }


for label, pdf_p in PDFS:
    curves, scatters, meta = extract_vectors_from_pdf(pdf_p)
    print(f"\n==================== {label} ====================")
    print(f"Total curves={len(curves)}, scatter_groups={len(scatters)}")
    # Print diagnostics of matched curve pairs from existing audit JSON
    j_name = "retracted_PMC10507034" if "10507034" in label else ("clean_PMC12868849" if "12868849" in label else "clean_PMC12855986")
    aj = Path(f"/home/auditor/10T3/paper_audit/benchmarks_real/repro_outputs/case4_vector_spectra/{j_name}/{j_name}_audit.json")
    cmap = {c.curve_id: c for c in curves}
    smap = {g.group_id: g for g in scatters}
    if aj.exists():
        d = json.load(open(aj))
        spec_f = [f for f in d["findings"] if f["category"] in ("vector_shared_noise_fingerprint", "vector_inverted_noise_duplicate", "vector_mirrored_noise_duplicate")]
        flat_f = [f for f in d["findings"] if f["category"] == "vector_flat_zero_noise_segment"]
        scat_f = [f for f in d["findings"] if f["category"] == "vector_scatter_point_cloud_overlap"]
        print(f"Existing hits: spec={len(spec_f)}, flat={len(flat_f)}, scatter={len(scat_f)}")
        print("--- Sample 8 spectral hits ---")
        for f in spec_f[:8]:
            ca = cmap.get(f["location"]["curve_a"]["curve_id"])
            cb = cmap.get(f["location"]["curve_b"]["curve_id"])
            da = residual_diagnostics(ca) if ca else {}
            db = residual_diagnostics(cb) if cb else {}
            print(f"  {f['tier']} {f['category']} r={f['metrics']['pearson_r']:.4f} N={f['metrics']['segment_n_points']} zcr={f['metrics']['zero_crossing_rate_min']} lag={f['metrics']['lag_points']}")
            print(f"    A({ca.curve_id if ca else '?'} p{ca.page_num if ca else '?'} {ca.color_hex if ca else ''}): {da}")
            print(f"    B({cb.curve_id if cb else '?'} p{cb.page_num if cb else '?'} {cb.color_hex if cb else ''}): {db}")
        print("--- Sample 4 flat hits ---")
        for f in flat_f[:4]:
            ca = cmap.get(f["location"]["curve_id"])
            da = residual_diagnostics(ca) if ca else {}
            print(f"  {f['tier']} FLAT {f['location']['curve_id']} metrics={f['metrics']} | diag={da}")
        print("--- Sample 6 scatter hits ---")
        for f in scat_f[:6]:
            ga = smap.get(f["location"]["group_a"]["group_id"])
            gb = smap.get(f["location"]["group_b"]["group_id"])
            if ga and gb:
                ux_a, uy_a = len(np.unique(np.round(ga.points[:, 0], 1))), len(np.unique(np.round(ga.points[:, 1], 1)))
                ux_b, uy_b = len(np.unique(np.round(gb.points[:, 0], 1))), len(np.unique(np.round(gb.points[:, 1], 1)))
                print(f"  {f['tier']} SCAT {ga.group_id}(p{ga.page_num},pan={ga.panel_id},{ga.shape_class},{ga.color_key},n={len(ga.points)},ux={ux_a},uy={uy_a}) vs "
                      f"{gb.group_id}(p{gb.page_num},pan={gb.panel_id},{gb.shape_class},{gb.color_key},n={len(gb.points)},ux={ux_b},uy={uy_b}) | "
                      f"dx={f['metrics']['dx_pt']},dy={f['metrics']['dy_pt']},m={f['metrics']['matched_count']}/{min(len(ga.points),len(gb.points))}")
