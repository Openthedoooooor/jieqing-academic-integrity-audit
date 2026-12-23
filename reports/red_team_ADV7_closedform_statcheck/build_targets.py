import csv, json, os
from collections import defaultdict, Counter

out_dir = r'd:\coding\论文审查\reports\red_team_ADV7_closedform_statcheck'
os.makedirs(out_dir, exist_ok=True)
master_p = r'd:\coding\论文审查\reports\grand_synthesis\impact_grader_S_to_D\all_l1_impact_graded_summary.csv'

with open(master_p, encoding='utf-8-sig') as f:
    master = list(csv.DictReader(f))

sc_rows = [r for r in master if 'statcheck' in r['l1_modalities'].lower()]
cf_rows = [r for r in master if 'closed-form' in r['l1_modalities'].lower()]

target_dois = set(r['doi'].lower().strip() for r in sc_rows + cf_rows)
pmid_to_doi = {r['pmid'].strip(): r['doi'].lower().strip() for r in sc_rows + cf_rows if r['pmid'].strip()}

hits = defaultdict(list)
rep_root = r'd:\coding\论文审查\reports'
for d in os.listdir(rep_root):
    dp = os.path.join(rep_root, d)
    if not os.path.isdir(dp):
        continue
    if d.startswith('grand_synthesis') or d.startswith('red_team_ADV'):
        continue
    for fn in os.listdir(dp):
        fp = os.path.join(dp, fn)
        if not os.path.isfile(fp) or os.path.getsize(fp) > 5_000_000:
            continue
        ext = os.path.splitext(fn)[1].lower()
        if ext == '.csv':
            try:
                with open(fp, encoding='utf-8-sig', errors='ignore') as f:
                    rd = csv.DictReader(f)
                    if not rd.fieldnames:
                        continue
                    doi_c = next((c for c in rd.fieldnames if 'doi' in c.lower()), None)
                    pmid_c = next((c for c in rd.fieldnames if 'pmid' in c.lower()), None)
                    if not doi_c and not pmid_c:
                        continue
                    for row in rd:
                        dv = (row.get(doi_c, '') if doi_c else '').lower().strip()
                        pv = (row.get(pmid_c, '') if pmid_c else '').strip()
                        md = dv if dv in target_dois else pmid_to_doi.get(pv)
                        if md:
                            hits[md].append({
                                'dir': d,
                                'file': fn,
                                'row': {k: str(v)[:800] for k, v in row.items() if v is not None and str(v).strip() != ''}
                            })
            except Exception:
                pass

m34_dois = {doi for doi, lst in hits.items() if any(h['dir'].startswith('method_M34') for h in lst)}

# Sort CF by harm_impact_score desc, excluding M34
cf_non_m34 = [r for r in cf_rows if r['doi'].lower().strip() not in m34_dois]
cf_non_m34.sort(key=lambda x: (-float(x.get('harm_impact_score') or 0), int(x.get('pub_year') or 9999)))
top40_cf = cf_non_m34[:40]

sc_rows.sort(key=lambda x: (-float(x.get('harm_impact_score') or 0), int(x.get('pub_year') or 9999)))

out = []
for group, rows in [('STATCHECK', sc_rows), ('CLOSED_FORM_TOP40', top40_cf)]:
    for i, r in enumerate(rows, 1):
        doi = r['doi'].lower().strip()
        src_recs = hits.get(doi, [])
        out.append({
            'group': group,
            'rank_in_group': i,
            'doi': r['doi'],
            'pmid': r['pmid'],
            'pub_year': r['pub_year'],
            'journal': r['journal'],
            'journal_band': r['journal_band'],
            'l1_modalities': r['l1_modalities'],
            'citations': r['citations'],
            'impact_tier': r['impact_tier'],
            'harm_impact_score': r['harm_impact_score'],
            'is_retracted_live_master': r['is_retracted_live'],
            'has_erratum_live_master': r['has_erratum_live'],
            'source_records': src_recs[:6],
        })

out_p = os.path.join(out_dir, 'adv7_targets_input.json')
with open(out_p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print(f'Wrote {len(out)} targets (SC={len(sc_rows)}, CF_TOP40={len(top40_cf)}, M34_excluded={len(m34_dois)})')
print('--- STATCHECK (ALL 14) ---')
for x in out:
    if x['group'] == 'STATCHECK':
        dirs = sorted(set(s['dir'] for s in x['source_records']))
        print(f"  SC#{x['rank_in_group']:02d} {x['doi']} ({x['pmid']}) {x['journal'][:28]} {x['pub_year']} score={x['harm_impact_score']} dirs={dirs}")

print('--- CLOSED_FORM_TOP40 ---')
c = Counter()
for x in out:
    if x['group'] == 'CLOSED_FORM_TOP40':
        dirs = sorted(set(s['dir'] for s in x['source_records']))
        for dd in dirs:
            c[dd] += 1
        print(f"  CF#{x['rank_in_group']:02d} {x['doi']} ({x['pmid']}) {x['journal'][:28]} {x['pub_year']} score={x['harm_impact_score']} tier={x['impact_tier']} dirs={dirs}")
print('DIR COUNTS IN TOP40:', c.most_common(20))
