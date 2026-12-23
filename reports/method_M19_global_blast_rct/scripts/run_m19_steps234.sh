#!/usr/bin/env bash
set -e
cd ~/audit_M19_global_blast_rct
echo "=== START STEP 2 EXTRACT $(date -u) ==="
/opt/miniconda3/bin/python3 -u 02_extract_oligos_m19.py
echo "=== START STEP 3 BLIND BLAST $(date -u) ==="
/opt/miniconda3/bin/python3 -u 03_blast_blind_m19.py
echo "=== START STEP 4 ICLAC V14 $(date -u) ==="
/opt/miniconda3/bin/python3 -u 04_iclac_v14_m19.py
echo "=== ALL STEPS 2-4 DONE $(date -u) ==="
