#!/usr/bin/env bash
set -e
cd ~/audit_M19_global_blast_rct
# Wait for initial 02_extract_oligos_m19.py (PID 110956) to finish
while kill -0 110956 2>/dev/null; do
  sleep 10
done
echo "=== INITIAL EXTRACT DONE $(date -u) ==="
echo "=== START 02b TOPUP EXTRACT $(date -u) ==="
/opt/miniconda3/bin/python3 -u 02b_topup_extract.py
echo "=== START 03 BLIND BLAST (EXACT N=600) $(date -u) ==="
/opt/miniconda3/bin/python3 -u 03_blast_blind_m19.py
echo "=== START 04 ICLAC V14 (EXACT N=600) $(date -u) ==="
/opt/miniconda3/bin/python3 -u 04_iclac_v14_m19.py
echo "=== M19 FINAL PIPELINE COMPLETE $(date -u) ==="
