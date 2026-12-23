import json, re, sys
from collections import Counter

path = sys.argv[1]
out_path = sys.argv[2]
d = json.load(open(path, encoding='utf-8'))
reps = d['paper_reports']

zf_re = re.compile(r'0\s*公式|<f>\s*=\s*0|zero[- ]formula|f\s*=\s*0|0\s*个公式|无公式|纯数值', re.I)
fig_re = re.compile(r'(?:ext(?:ended)?\.?\s*data\s*fig(?:ure)?\.?\s*|fig(?:ure)?\.?\s*|ed\s*fig\.?\s*|supp(?:lementary)?\.?\s*fig(?:ure)?\.?\s*)(\d+)\s*([a-z])?', re.I)

def norm_fig_tokens(s):
    toks = set()
    for m in fig_re.finditer(s or ''):
        num, let = m.group(1), (m.group(2) or '').lower()
        is_ed = bool(re.search(r'ext|ed', m.group(0), re.I))
        if let:
            toks.add(('ed' if is_ed else 'f') + num + let)
        toks.add(('ed' if is_ed else 'f') + num)
    return toks

stats = Counter()
same_sheet_hits = []
zero_formula_shared_hits = []
priority_shared_hits = []
cluster_hits = Counter()
cluster_tot = Counter()

for p in reps:
    eb = p.get('evidence_brief', '')
    mech = p.get('excel_mechanisms', '')
    is_zf = bool(zf_re.search(eb))
    is_pri = bool(p.get('is_priority_mech'))
    has_sc = p['f_shared_child_empty'] > 0
    has_sc5 = p['f_shared_child_empty'] >= 5
    has_oe = p['f_other_empty'] > 0
    has_any_f = p['total_f_elements'] > 0
    has_txt_f = p['f_with_text'] > 0

    for cl in [c.strip() for c in (p.get('clusters') or '').split(';') if c.strip()]:
        cluster_tot[cl] += 1
        if has_sc:
            cluster_hits[cl] += 1

    stats['total_matched'] += 1
    if has_any_f: stats['has_any_f'] += 1
    if has_sc: stats['has_shared_child_empty'] += 1
    if has_sc5: stats['has_shared_child_empty_ge5'] += 1
    if has_oe: stats['has_other_empty'] += 1
    if is_zf:
        stats['claim_zero_formula'] += 1
        if has_any_f: stats['zf_claim_but_has_any_f'] += 1
        if has_sc: stats['zf_claim_but_has_shared_empty'] += 1
        if has_any_f and not has_txt_f: stats['zf_claim_f_gt0_txt_eq0'] += 1
    if is_pri:
        stats['priority_mech'] += 1
        if has_any_f: stats['pri_has_any_f'] += 1
        if has_sc: stats['pri_has_shared_empty'] += 1
        if has_sc5: stats['pri_has_shared_empty_ge5'] += 1

    eb_toks = norm_fig_tokens(eb)
    matched_sheets = []
    for wb in p.get('flagged_wbs', []):
        for sh in wb.get('sheets_with_shared_empty', []):
            sn = sh['sheet']
            sh_toks = norm_fig_tokens(sn)
            wb_toks = norm_fig_tokens(wb['file'])
            overlap = eb_toks & (sh_toks | wb_toks)
            if overlap:
                matched_sheets.append({
                    'file': wb['file'],
                    'sheet': sn,
                    'overlap': sorted(overlap),
                    'total_f': sh['total_f'],
                    'f_with_text': sh['f_with_text'],
                    'shared_master': sh['shared_master'],
                    'shared_child_empty': sh['shared_child_empty'],
                    'masters_sample': sh['masters_sample'],
                })

    if matched_sheets:
        stats['shared_empty_in_flagged_fig_sheet'] += 1
        if is_zf: stats['zf_AND_shared_empty_in_flagged_fig_sheet'] += 1
        if is_pri: stats['pri_AND_shared_empty_in_flagged_fig_sheet'] += 1
        same_sheet_hits.append({
            'doi': p['doi'], 'pmcid': p['pmcid'], 'pmid': p['pmid'],
            'journal': p['journal'], 'pub_year': p['pub_year'],
            'clusters': p['clusters'], 'excel_mechanisms': mech,
            'is_zf_claim': is_zf, 'is_priority_mech': is_pri,
            'total_f': p['total_f_elements'], 'f_with_text': p['f_with_text'],
            'shared_child_empty': p['f_shared_child_empty'],
            'evidence_brief': eb,
            'matched_sheets': matched_sheets[:3],
        })

    if is_zf and has_sc:
        zero_formula_shared_hits.append({
            'doi': p['doi'], 'pmcid': p['pmcid'], 'clusters': p['clusters'],
            'excel_mechanisms': mech, 'total_f': p['total_f_elements'],
            'f_with_text': p['f_with_text'], 'shared_child_empty': p['f_shared_child_empty'],
            'in_flagged_fig_sheet': bool(matched_sheets),
            'evidence_brief': eb[:220],
            'top_sheet': (p['flagged_wbs'][0]['sheets_with_shared_empty'][0] if p.get('flagged_wbs') and p['flagged_wbs'][0].get('sheets_with_shared_empty') else None),
        })

    if is_pri and has_sc:
        priority_shared_hits.append({
            'doi': p['doi'], 'pmcid': p['pmcid'], 'clusters': p['clusters'],
            'excel_mechanisms': mech, 'total_f': p['total_f_elements'],
            'f_with_text': p['f_with_text'], 'shared_child_empty': p['f_shared_child_empty'],
            'in_flagged_fig_sheet': bool(matched_sheets),
            'evidence_brief': eb[:220],
        })

print('=== ' + d.get('host', '?') + ' CROSS-TAB STATS ===')
for k, v in sorted(stats.items()):
    print(f'  {k}: {v}')

print('\n=== TOP CLUSTERS WITH SHARED-FORMULA EMPTY CHILD CELLS ===')
for cl, cnt in cluster_hits.most_common(25):
    print(f'  {cl}: {cnt}/{cluster_tot[cl]} papers')

zf_same = [x for x in same_sheet_hits if x['is_zf_claim']]
print(f'\n=== ZERO-FORMULA CLAIM + SHARED EMPTY IN FLAGGED FIG SHEET: {len(zf_same)} ===')
for x in zf_same[:25]:
    ms = x['matched_sheets'][0]
    print(f"  {x['doi']} ({x['clusters']}) | {ms['file']} :: {ms['sheet']} | sc_empty={ms['shared_child_empty']} sm={ms['shared_master']} | masters={ms['masters_sample'][:2]}")

compact = {
    'host': d.get('host', '?'),
    'stats': dict(stats),
    'cluster_shared_hits': [{'cluster': cl, 'shared_hits': cnt, 'total_matched': cluster_tot[cl]} for cl, cnt in cluster_hits.most_common(40)],
    'same_sheet_hits': sorted(same_sheet_hits, key=lambda x: (not x['is_zf_claim'], not x['is_priority_mech'], -x['shared_child_empty'])),
    'zero_formula_shared_hits': sorted(zero_formula_shared_hits, key=lambda x: (not x['in_flagged_fig_sheet'], -x['shared_child_empty'])),
    'priority_shared_hits_count': len(priority_shared_hits),
}
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(compact, f, ensure_ascii=False, indent=1)
print(f'\nWrote {out_path}')
