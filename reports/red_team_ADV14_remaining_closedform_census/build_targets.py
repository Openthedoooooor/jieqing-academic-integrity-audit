import csv
import json
import os
from collections import Counter

def norm_doi(d):
    return (d or '').strip().lower()

MASTER = r'd:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv'
ADV7 = r'd:\coding\论文审查\reports\red_team_ADV7_closedform_statcheck\adv7_verdicts.csv'
M34 = r'd:\coding\论文审查\reports\method_M34_m33_manual_tier2_adjudication\adjudication_log_all_66.csv'
ADV12 = r'd:\coding\论文审查\reports\red_team_ADV12_m13_full127_purge\m13_all127_adjudicated.csv'
ADV13 = r'd:\coding\论文审查\reports\red_team_ADV13_m2_full102_purge\remaining_65_targets.json'
OUT_DIR = r'd:\coding\论文审查\reports\red_team_ADV14_remaining_closedform_census'
os.makedirs(OUT_DIR, exist_ok=True)

adv7_dois = {norm_doi(r.get('doi', '')) for r in csv.DictReader(open(ADV7, encoding='utf-8-sig'))}
m34_dois = {norm_doi(r.get('doi', '')) for r in csv.DictReader(open(M34, encoding='utf-8-sig'))}
adv12_dois = {norm_doi(r.get('doi', '')) for r in csv.DictReader(open(ADV12, encoding='utf-8-sig'))}
adv13_dois = {norm_doi(x.get('doi', '') if isinstance(x, dict) else x) for x in json.load(open(ADV13, encoding='utf-8'))}

rows = list(csv.DictReader(open(MASTER, encoding='utf-8-sig')))

print('=== M8 rows in master ===')
m8_rows = [r for r in rows if 'm8' in r.get('source_streams', '').lower() or 'collision' in r.get('source_streams', '').lower()]
for r in m8_rows:
    d = norm_doi(r['doi'])
    flags = [name for name, s in [('ADV7', adv7_dois), ('M34', m34_dois), ('ADV12', adv12_dois), ('ADV13', adv13_dois)] if d in s]
    print(f"  {r['doi']} | {r['pmcid']} | mod={r['l1_modalities']} | flags={flags}")
    print(f"    brief={r['evidence_brief'][:180]}")

targets = []
seen = set()

# 1. All remaining Closed-Form rows
for r in rows:
    d = norm_doi(r.get('doi', ''))
    ss = r.get('source_streams', '')
    mod = r.get('l1_modalities', '')
    is_cf = 'closed-form' in mod.lower()
    is_m8 = 'm8' in ss.lower() or 'collision' in ss.lower()
    if not (is_cf or is_m8):
        continue
    if 'method_M13_regression_closure' in ss or d in adv12_dois:
        continue
    if 'method_M2_aimed_f1_youden_audit' in ss or d in adv13_dois:
        continue
    if d in adv7_dois:
        continue
    if d in m34_dois:
        continue
    if d in seen:
        continue
    seen.add(d)
    # Classify stream bucket
    if 'method_M9_' in ss:
        bucket = 'M9'
    elif 'method_M1_' in ss:
        bucket = 'M1'
    elif 'method_M8_' in ss:
        bucket = 'M8'
    elif 'method_M29_' in ss:
        bucket = 'M29'
    elif 'method_M18_' in ss:
        bucket = 'M18'
    elif 'method_M6_' in ss:
        bucket = 'M6'
    else:
        bucket = 'other'
    targets.append({
        'paper_uid': r.get('paper_uid', ''),
        'doi': r.get('doi', '').strip(),
        'pmcid': r.get('pmcid', '').strip(),
        'pmid': r.get('pmid', '').strip(),
        'pub_year': r.get('pub_year', '').strip(),
        'journal': r.get('journal', '').strip(),
        'l1_modalities': mod,
        'source_streams': ss,
        'stream_bucket': bucket,
        'institution': r.get('institution', ''),
        'title': r.get('title', ''),
        'evidence_brief': r.get('evidence_brief', ''),
    })

print(f'\n=== Total ADV-14 targets: {len(targets)} ===')
print('By bucket:', Counter(t['stream_bucket'] for t in targets))
print('By source_streams:', Counter(t['source_streams'] for t in targets))

# Also check if there are any M8 CSV files in reports/method_M8_crosspaper_stat_collision
m8_dir = r'd:\coding\论文审查\reports\method_M8_crosspaper_stat_collision'
if os.path.exists(m8_dir):
    print('\n=== M8 dir files ===', sorted(os.listdir(m8_dir)))

out_path = os.path.join(OUT_DIR, 'adv14_targets_input.json')
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(targets, f, ensure_ascii=False, indent=2)
print(f'Saved {len(targets)} targets to {out_path}')
