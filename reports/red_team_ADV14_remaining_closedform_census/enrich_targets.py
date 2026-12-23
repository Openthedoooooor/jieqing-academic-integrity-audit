import csv
import json
import os
from collections import Counter

REPORTS = r'd:\coding\论文审查\reports'
OUT_DIR = r'd:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census'
TARGETS_PATH = os.path.join(OUT_DIR, 'adv14_targets_input.json')

with open(TARGETS_PATH, 'r', encoding='utf-8') as f:
    targets = json.load(f)

def norm_doi(d): return (d or '').strip().lower()
def norm_pmc(p): return (p or '').strip().upper()

# Index verified_new_hits.csv by (stream_dir, doi/pmcid)
by_doi = {}
by_pmc = {}
for t in targets:
    ss = t['source_streams'].split(';')[0].strip()
    if ss not in by_doi:
        p = os.path.join(REPORTS, ss, 'verified_new_hits.csv')
        by_doi[ss] = {}
        by_pmc[ss] = {}
        if os.path.exists(p):
            with open(p, 'r', encoding='utf-8-sig') as f:
                for r in csv.DictReader(f):
                    d = norm_doi(r.get('doi', ''))
                    pmc = norm_pmc(r.get('pmcid', ''))
                    if d:
                        by_doi[ss].setdefault(d, []).append(r)
                    if pmc:
                        by_pmc[ss].setdefault(pmc, []).append(r)

matched = 0
all_checks = Counter()
for t in targets:
    ss = t['source_streams'].split(';')[0].strip()
    d = norm_doi(t['doi'])
    pmc = norm_pmc(t['pmcid'])
    hits = by_doi.get(ss, {}).get(d) or by_pmc.get(ss, {}).get(pmc) or []
    t['orig_hits'] = hits
    if hits:
        matched += 1
        # Collect unique check names
        for h in hits:
            chk = h.get('check') or h.get('check_type') or h.get('modules') or h.get('mechanism') or h.get('tier') or ''
            all_checks[f"{t['stream_bucket']}:{chk}"] += 1

print(f'Matched {matched}/{len(targets)} targets with original verified_new_hits.csv rows!')
print('\n=== Check types by bucket ===')
for k, v in all_checks.most_common(40):
    print(f'  {v:3d}  {k}')

print('\n=== Sample enriched record per bucket ===')
seen_b = set()
for t in targets:
    b = t['stream_bucket']
    if b in seen_b:
        continue
    seen_b.add(b)
    print(f"\n[{b}] {t['doi']} | {t['pmcid']} | {t['source_streams']}")
    if t['orig_hits']:
        h = t['orig_hits'][0]
        print('  keys:', list(h.keys()))
        for k in ['table_label', 'check', 'check_type', 'modules', 'evidence', 'tier', 'verdict', 'detail', 'reason', 'finding', 'summary']:
            if k in h and h[k]:
                print(f'  {k}: {str(h[k])[:240]}')
    else:
        print(f"  NO HIT MATCH. master evidence_brief: {t['evidence_brief'][:200]}")

out_path = os.path.join(OUT_DIR, 'adv14_targets_enriched.json')
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(targets, f, ensure_ascii=False, indent=2)
print(f'\nSaved {out_path}')
