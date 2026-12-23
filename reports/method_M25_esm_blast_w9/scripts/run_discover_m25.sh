#!/usr/bin/env bash
set -euo pipefail
cd ~/audit_M25_esm_blast_w9

for f in 03_extract_oligos.py 03b_extract_supp_pdf.py 03c_pdftotext_layout.py 04_blast_and_verify.py; do
    sed -e 's/audit_M20_esm_blast_w8/audit_M25_esm_blast_w9/g' \
        -e 's/_m20/_m25/g' \
        -e 's/M20 /M25 /g' \
        -e 's/max_workers=8/max_workers=6/g' \
        -e 's/num_threads.*8/num_threads", "6"/g' \
        ~/audit_M20_esm_blast_w8/"$f" > "$f"
done

echo "=== Adapted script params ==="
grep -nE "num_threads|max_workers|BLAST_DB|BASE =|MANIFEST_PATH" 03_extract_oligos.py 03b_extract_supp_pdf.py 03c_pdftotext_layout.py 04_blast_and_verify.py || true

echo "=== [$(date -u +%H:%M:%S)] Starting Arm 1 Discovery ==="
python3 02_discover_and_fetch_m25.py > discover_m25.log 2>&1
tail -n 15 discover_m25.log

echo "=== [$(date -u +%H:%M:%S)] Starting Arm 2 Yan Wang Discovery ==="
python3 arm2_discover_yanwang.py > arm2_discover.log 2>&1
tail -n 15 arm2_discover.log

echo "=== [$(date -u +%H:%M:%S)] DISCOVERY COMPLETE ==="
