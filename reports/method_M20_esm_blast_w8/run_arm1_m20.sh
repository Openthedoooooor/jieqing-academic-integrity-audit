#!/usr/bin/env bash
set -euo pipefail
cd ~/audit_M20_esm_blast_w8
echo "[$(date -u +%H:%M:%S)] Step 1: topup JECCR + BJC/CGT"
python3 02b_topup_jeccr_bjc.py > topup_m20.log 2>&1
echo "[$(date -u +%H:%M:%S)] Step 2: 03_extract_oligos.py (PMC XML + ESM docx/xlsx)"
python3 03_extract_oligos.py > extract_m20.log 2>&1
echo "[$(date -u +%H:%M:%S)] Step 3: 03b_extract_supp_pdf.py"
python3 03b_extract_supp_pdf.py > extract_pdf_m20.log 2>&1
echo "[$(date -u +%H:%M:%S)] Step 4: 03c_pdftotext_layout.py"
python3 03c_pdftotext_layout.py > extract_pdf_layout_m20.log 2>&1
echo "[$(date -u +%H:%M:%S)] Step 5: 04_blast_and_verify.py (6 threads)"
python3 04_blast_and_verify.py > blast_m20.log 2>&1
echo "[$(date -u +%H:%M:%S)] ALL ARM 1 STEPS DONE"
