#!/usr/bin/env bash
set -euo pipefail
cd ~/audit_M25_esm_blast_w9

echo "[$(date -u +%H:%M:%S)] Step 1: 02b_topup_m25.py"
python3 02b_topup_m25.py > topup_m25.log 2>&1
tail -n 15 topup_m25.log

echo "[$(date -u +%H:%M:%S)] Step 2: 03_extract_oligos.py (PMC XML + ESM docx/xlsx, 6 workers)"
python3 03_extract_oligos.py > extract_m25.log 2>&1
tail -n 12 extract_m25.log

echo "[$(date -u +%H:%M:%S)] Step 3: 03b_extract_supp_pdf.py (6 workers)"
python3 03b_extract_supp_pdf.py > extract_pdf_m25.log 2>&1
tail -n 10 extract_pdf_m25.log

echo "[$(date -u +%H:%M:%S)] Step 4: 03c_pdftotext_layout.py"
python3 03c_pdftotext_layout.py > extract_pdf_layout_m25.log 2>&1
tail -n 10 extract_pdf_layout_m25.log

echo "[$(date -u +%H:%M:%S)] Step 5: 04_blast_and_verify.py (6 threads)"
python3 04_blast_and_verify.py > blast_m25.log 2>&1
tail -n 15 blast_m25.log

echo "[$(date -u +%H:%M:%S)] ALL ARM 1 M25 STEPS DONE"
