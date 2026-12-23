import json, os, re

OUT_DIR = r'D:\coding\论文审查\reports\red_team_ADV6_all_visual_images'
with open(os.path.join(OUT_DIR, 'visual_39_with_proofs.json'), 'r', encoding='utf-8') as f:
    records = json.load(f)

print('=== PROOF IMAGE PATHS FOR ALL 39 PAPERS ===')
for r in records:
    print(f"\n#{r['idx']:02d} | {r['doi']} | PMID:{r['pmid']} | PMC:{r['pmcid']} | {r['pub_year']} | {r['journal']}")
    print(f"  clusters: {r['clusters']}")
    print(f"  streams: {r['source_streams'][:140]}")
    print(f"  brief: {r['evidence_brief'][:220]}")
    for p in r['matched_imgs']:
        sz = os.path.getsize(p) if os.path.exists(p) else -1
        print(f"  IMG ({sz//1024} KB): {p}")
