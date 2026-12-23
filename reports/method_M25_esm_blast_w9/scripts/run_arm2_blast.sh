#!/usr/bin/env bash
set -euo pipefail
ROOT=~/audit_M25_esm_blast_w9
BDIR=$ROOT/arm2_yanwang/blast
mkdir -p "$BDIR/esm" "$BDIR/esm_pdf" "$BDIR/results"
cd "$BDIR"

for f in 03_extract_oligos.py 03b_extract_supp_pdf.py 03c_pdftotext_layout.py 04_blast_and_verify.py; do
    sed -e 's|Path.home() / "audit_M25_esm_blast_w9"|Path.home() / "audit_M25_esm_blast_w9" / "arm2_yanwang" / "blast"|g' \
        -e 's/manifest_m25.json/manifest_yanwang.json/g' \
        -e 's/_m25/_yw/g' \
        "$ROOT/$f" > "$f"
done

cp "$ROOT/arm2_yanwang/manifest_yanwang.json" "$BDIR/manifest_yanwang.json"

echo "[$(date -u +%H:%M:%S)] Arm 2 BLAST Step 1: 03_extract_oligos.py (6 workers)"
python3 03_extract_oligos.py > extract_yw.log 2>&1
tail -n 10 extract_yw.log

echo "[$(date -u +%H:%M:%S)] Arm 2 BLAST Step 2: 03b_extract_supp_pdf.py (6 workers)"
python3 03b_extract_supp_pdf.py > extract_pdf_yw.log 2>&1
tail -n 8 extract_pdf_yw.log

echo "[$(date -u +%H:%M:%S)] Arm 2 BLAST Step 3: 03c_pdftotext_layout.py"
python3 03c_pdftotext_layout.py > extract_pdf_layout_yw.log 2>&1
tail -n 8 extract_pdf_layout_yw.log

echo "[$(date -u +%H:%M:%S)] Arm 2 BLAST Step 4: 04_blast_and_verify.py (6 threads)"
python3 04_blast_and_verify.py > blast_yw.log 2>&1
tail -n 12 blast_yw.log

echo "[$(date -u +%H:%M:%S)] ARM 2 YAN WANG BLAST DONE"
