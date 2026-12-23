import json
from collections import Counter

data = json.load(open(r'd:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census\adv14_targets_enriched.json', encoding='utf-8'))
rules = Counter()
lines = []
for i, t in enumerate(data, 1):
    h = t['orig_hits'][0] if t['orig_hits'] else {}
    rule = h.get('primary_rule') or h.get('check_type') or h.get('subtypes') or h.get('detector') or h.get('all_rules') or ''
    all_r = h.get('all_rules') or ''
    ev = (h.get('summary_en') or h.get('summary_zh_or_en') or h.get('evidence') or '').replace('\n', ' ')
    ss = t['source_streams'].split(';')[0].strip()
    rules[f"{t['stream_bucket']} | {rule}"] += 1
    lines.append(f"{i:2d}. [{t['stream_bucket']:5s}] {t['doi']:34s} {t['pmcid']:12s} | {ss} | rule={rule} | all={all_r}")
    lines.append(f"    TITLE: {t['title'][:130]}")
    lines.append(f"    CLAIM: {ev[:360]}")

with open(r'd:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census\targets_digest.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print('=== Rule counts ===')
for k, v in rules.most_common():
    print(f'  {v:3d}  {k}')
print('\nWrote targets_digest.txt (168 lines)')
