# -*- coding: utf-8 -*-
"""Generate crisp publication-grade visual proof plate for 2025 Sci Transl Med (adr4458) Fig. 5E."""
import os
import openpyxl
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = r"d:\coding\论文审查\reports\special_BH8_wave1_flagships\evidence"
os.makedirs(OUT_DIR, exist_ok=True)

p1 = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s1.xlsx"
wb = openpyxl.load_workbook(p1, data_only=True)
ws = wb["Fig5"]

ecar_t, ctrl_f, smp_m, ecar_mf = [], [], [], []
ecar_d_ctrl, ecar_d_mp, ecar_d_succ, ecar_d_smp = [], [], [], []
for r in range(3, 18):
    ecar_t.append(ws.cell(r, 3).value)
    c1, c2, c3 = ws.cell(r, 4).value, ws.cell(r, 5).value, ws.cell(r, 6).value
    m1, m2, m3 = ws.cell(r, 7).value, ws.cell(r, 8).value, ws.cell(r, 9).value
    s1, s2, s3 = ws.cell(r, 10).value, ws.cell(r, 11).value, ws.cell(r, 12).value
    p1v, p2v, p3v = ws.cell(r, 13).value, ws.cell(r, 14).value, ws.cell(r, 15).value
    ctrl_f.append(c3)
    smp_m.append(p1v)
    ecar_mf.append(p1v - c3)
    ecar_d_ctrl.append(c3 - 0.5*(c1+c2))
    ecar_d_mp.append(m3 - 0.5*(m1+m2))
    ecar_d_succ.append(s3 - 0.5*(s1+s2))
    ecar_d_smp.append(p3v - 0.5*(p1v+p2v))

ocr_t, ocr_d_ctrl, ocr_d_mp, ocr_d_succ, ocr_d_smp = [], [], [], [], []
for r in range(20, 35):
    ocr_t.append(ws.cell(r, 3).value)
    c1, c2, c3 = ws.cell(r, 4).value, ws.cell(r, 5).value, ws.cell(r, 6).value
    m1, m2, m3 = ws.cell(r, 7).value, ws.cell(r, 8).value, ws.cell(r, 9).value
    s1, s2, s3 = ws.cell(r, 10).value, ws.cell(r, 11).value, ws.cell(r, 12).value
    p1v, p2v, p3v = ws.cell(r, 13).value, ws.cell(r, 14).value, ws.cell(r, 15).value
    ocr_d_ctrl.append(c3 - 0.5*(c1+c2))
    ocr_d_mp.append(m3 - 0.5*(m1+m2))
    ocr_d_succ.append(s3 - 0.5*(s1+s2))
    ocr_d_smp.append(p3v - 0.5*(p1v+p2v))
wb.close()

fig, axes = plt.subplots(2, 2, figsize=(13, 8.5), dpi=160)
fig.suptitle("L1 Smoking Gun: 2025 Sci. Transl. Med. (10.1126/scitranslmed.adr4458) — Fig. 5E Source Data\n"
             "adr4458_data_file_s1.xlsx :: Sheet 'Fig5' (xml/sheet9.xml, formulas=0, creator='Shuya Lu')",
             fontsize=12.5, fontweight="bold", color="#991b1b")

# Panel A: ECAR Ctrl rep3 vs SMP rep1
ax = axes[0, 0]
ax.plot(ecar_t, ctrl_f, "o-", color="#1d4ed8", label="Ctrl rep 3 (Col F = mean(D,E))", linewidth=2)
ax.plot(ecar_t, smp_m, "s--", color="#dc2626", label="SMP rep 1 (Col M = F + 10.00000)", linewidth=2)
ax.set_title("A. ECAR: SMP Rep 1 is Literally Ctrl Rep 3 + 10.00000 (15/15 pts)", fontweight="bold", fontsize=10.5)
ax.set_xlabel("Time (min)")
ax.set_ylabel("ECAR (mpH/min)")
ax.legend(fontsize=8.5)
ax.grid(alpha=0.25)

# Panel B: M - F difference
ax = axes[0, 1]
ax.axhline(10.0, color="#dc2626", linestyle="--", linewidth=1.5, label="Exact +10.00000")
ax.plot(ecar_t, ecar_mf, "D-", color="#7f1d1d", markersize=6, label="Observed (Col M - Col F)")
ax.set_ylim(9.99990, 10.00010)
ax.set_title("B. Exact Shift Residual: Col M - Col F (max |err| <= 0.00004)", fontweight="bold", fontsize=10.5)
ax.set_xlabel("Time (min)")
ax.set_ylabel("Col M - Col F")
ax.legend(fontsize=8.5)
ax.grid(alpha=0.25)

# Panel C: ECAR midpoint residuals
ax = axes[1, 0]
ax.axhline(0.0, color="#334155", linestyle="--", linewidth=1)
ax.plot(ecar_t, ecar_d_ctrl, "o-", color="#1d4ed8", label="Ctrl (15/15 exact 0.00000)")
ax.plot(ecar_t, ecar_d_mp, "^-", color="#059669", label="MP (15/15 exact 0.00000)")
ax.plot(ecar_t, ecar_d_succ, "v-", color="#d97706", label="Succ (15/15 exact 0.00000)")
ax.plot(ecar_t, ecar_d_smp, "s--", color="#dc2626", alpha=0.8, label="SMP (real/non-midpoint)")
ax.set_title("C. ECAR Midpoint Residual: rep3 - (rep1 + rep2) / 2", fontweight="bold", fontsize=10.5)
ax.set_xlabel("Time (min)")
ax.set_ylabel("Residual d")
ax.legend(fontsize=8)
ax.grid(alpha=0.25)

# Panel D: OCR midpoint residuals showing exact +1, +2, -2, -3, -2 perturbations
ax = axes[1, 1]
ax.axhline(0.0, color="#334155", linestyle="--", linewidth=1)
ax.plot(ocr_t, ocr_d_ctrl, "o-", color="#1d4ed8", label="Ctrl (15/15 exact 0.00000)")
ax.plot(ocr_t, ocr_d_mp, "^-", color="#059669", label="MP (14/15 exact 0; R20 = +1.00000)")
ax.plot(ocr_t, ocr_d_succ, "v-", color="#d97706", label="Succ (15/15 exact 0.00000)")
ax.plot(ocr_t, ocr_d_smp, "s-", color="#dc2626", label="SMP (11/15 exact 0; R31-34 = +2,-2,-3,-2)")
for t_val, y_val, txt in [
    (ocr_t[0], ocr_d_mp[0], "+1.00000"),
    (ocr_t[11], ocr_d_smp[11], "+2"),
    (ocr_t[12], ocr_d_smp[12], "-2"),
    (ocr_t[13], ocr_d_smp[13], "-3"),
    (ocr_t[14], ocr_d_smp[14], "-2"),
]:
    ax.annotate(txt, (t_val, y_val), textcoords="offset points", xytext=(0, 7 if y_val > 0 else -13),
                ha="center", fontsize=8.5, fontweight="bold", color="#991b1b")
ax.set_ylim(-3.8, 3.0)
ax.set_title("D. OCR Midpoint Residual: Exact Integer Perturbations (+1,+2,-2,-3,-2)", fontweight="bold", fontsize=10.5)
ax.set_xlabel("Time (min)")
ax.set_ylabel("Residual d")
ax.legend(fontsize=8, loc="lower left")
ax.grid(alpha=0.25)

plt.tight_layout(rect=[0, 0, 1, 0.92])
out_jpg = os.path.join(OUT_DIR, "adr4458_Fig5E_proof.jpg")
fig.savefig(out_jpg, format="jpeg", pil_kwargs={"quality": 92})
plt.close(fig)
print("Saved proof plate:", out_jpg, "bytes=", os.path.getsize(out_jpg))
