import json, os

P = r'D:\coding\论文审查\reports\red_team_ADV6_all_visual_images\r1_api_verification.json'
with open(P, 'r', encoding='utf-8') as f:
    data = json.load(f)

print('=== ALL 10 NON-CLEAN (CORRECTION / EOC) NOTICES ===')
for r in data:
    if r['biblio_status'] != 'CLEAN':
        print(f"\n#{r['idx']:02d} | {r['doi']} | PMID:{r['resolved_pmid']} | STATUS: {r['biblio_status']}")
        print(f"  title: {r['cr_title'] or r['pm_title']}")
        for n in r['notices']:
            print(f"  NOTICE: {n}")
        for na in r['notice_abstracts']:
            print(f"  ABSTRACT ({na['type']} PMID {na['pmid']}): {na['text'][:600]}")

print('\n\n=== KEY CAPTION CHECKS (SHARED CONTROL / LABEL / SERIAL SECTION) ===')
target_idxs = {1, 2, 7, 8, 9, 10, 12, 17, 25, 26, 33, 35, 36, 37}
for r in data:
    if r['idx'] in target_idxs:
        print(f"\n#{r['idx']:02d} | {r['doi']} | PMID:{r['resolved_pmid']} | figs={r['fig_count']}")
        for c in r['captions']:
            lab = c.get('label', '')
            cap = c.get('caption', '')
            # Keep compact relevant snippets
            print(f"  [{lab}] {cap[:420]}")
