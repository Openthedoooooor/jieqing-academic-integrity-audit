import os, re, json, zipfile
import xml.etree.ElementTree as ET

def strip_ns(tag):
    i = tag.rfind('}')
    return tag[i+1:] if i >= 0 else tag

scan = json.load(open(os.path.expanduser('~/rt_work/rt23/r2_ooxml_shared_scan.json'), encoding='utf-8'))
zf_re = re.compile(r'0\s*公式|<f>\s*=\s*0|zero[- ]formula|f\s*=\s*0|0\s*个公式|无公式|纯数值', re.I)

# Pick papers that either:
# (a) claim zero-formula AND have any shared_child_empty > 0, OR
# (b) have priority_mech AND shared_child_empty > 0
candidates = []
for p in scan['paper_reports']:
    is_zf = bool(zf_re.search(p.get('evidence_brief', '')))
    is_pri = bool(p.get('is_priority_mech'))
    if p['f_shared_child_empty'] > 0 and (is_zf or is_pri):
        candidates.append((p, is_zf, is_pri))

print(f'Exact ElementTree verifying {len(candidates)} candidate papers (zf_claim or priority_mech with shared_child_empty>0)...', flush=True)

fig_re = re.compile(r'(?:ext(?:ended)?\.?\s*data\s*fig(?:ure)?\.?\s*|fig(?:ure)?\.?\s*|ed\s*fig\.?\s*|supp(?:lementary)?\.?\s*fig(?:ure)?\.?\s*)(\d+)\s*([a-z])?', re.I)
cell_re = re.compile(r'([A-Z]+)(\d+)')

def norm_fig_tokens(s):
    toks = set()
    for m in fig_re.finditer(s or ''):
        num, let = m.group(1), (m.group(2) or '').lower()
        is_ed = bool(re.search(r'ext|ed', m.group(0), re.I))
        if let:
            toks.add(('ed' if is_ed else 'f') + num + let)
        toks.add(('ed' if is_ed else 'f') + num)
    return toks

def exact_check_sheet(zf, wf):
    info = zf.getinfo(wf)
    if info.file_size > 25_000_000:
        return None
    total_f = f_txt = f_emp = f_sm = f_sc = f_arr = f_oe = 0
    masters = {}  # si -> (cell, ref, formula)
    child_refs = []
    # Also detect column-level shared formulas!
    col_shared = {}  # col -> count
    col_txt = {}
    col_num_no_f = {}
    with zf.open(wf) as fh:
        cur_c = ''
        cur_t = ''
        cur_has_f = False
        for ev, el in ET.iterparse(fh, events=('start', 'end')):
            tag = strip_ns(el.tag)
            if ev == 'start' and tag == 'c':
                cur_c = el.attrib.get('r', '')
                cur_t = el.attrib.get('t', '')
                cur_has_f = False
            elif ev == 'end' and tag == 'f':
                cur_has_f = True
                total_f += 1
                ft = el.attrib.get('t', '')
                si = el.attrib.get('si', '')
                ref_attr = el.attrib.get('ref', '')
                txt = (el.text or '').strip()
                m = cell_re.match(cur_c)
                col = m.group(1) if m else ''
                if txt:
                    f_txt += 1
                    if col: col_txt[col] = col_txt.get(col, 0) + 1
                    if ft == 'shared':
                        f_sm += 1
                        masters[si] = {'cell': cur_c, 'ref': ref_attr, 'formula': txt[:100]}
                else:
                    f_emp += 1
                    if ft == 'shared':
                        f_sc += 1
                        if col: col_shared[col] = col_shared.get(col, 0) + 1
                        if len(child_refs) < 10:
                            child_refs.append(f'{cur_c}(si={si})')
                    elif ft in ('array', 'dataTable'):
                        f_arr += 1
                    else:
                        f_oe += 1
                el.clear()
            elif ev == 'end' and tag == 'c':
                if not cur_has_f and cur_t in ('', 'n'):
                    m = cell_re.match(cur_c)
                    if m:
                        col = m.group(1)
                        col_num_no_f[col] = col_num_no_f.get(col, 0) + 1
                el.clear()
    # Non-summary check: does any master formula look like a row/col calculation (not just AVERAGE/STDEV/T.TEST)?
    benign_summary_only = True
    masters_list = list(masters.values())
    for ms in masters_list:
        fm = ms['formula'].upper()
        if not re.match(r'^=?(?:AVERAGE|MEAN|STDEV|VAR|SEM|MEDIAN|MIN|MAX|COUNT|SUM|_XLFN\.STDEV|_XLFN\.T\.TEST|TTEST|T\.TEST|SQRT\(VAR|SQRT\(STDEV)', fm):
            benign_summary_only = False
            break
    return {
        'total_f': total_f, 'f_with_text': f_txt, 'f_empty_text': f_emp,
        'shared_master': f_sm, 'shared_child_empty': f_sc,
        'array_or_dt': f_arr, 'other_empty': f_oe,
        'masters': masters_list[:8],
        'child_refs_sample': child_refs[:8],
        'col_shared_top': sorted(col_shared.items(), key=lambda x: -x[1])[:6],
        'benign_summary_only': benign_summary_only,
        'is_data_col_shared': not benign_summary_only and f_sc >= 3,
    }

verified = []
summary_counts = {
    'candidates_checked': len(candidates),
    'exact_confirmed_any_shared_empty': 0,
    'exact_confirmed_data_col_shared_ge3': 0,
    'exact_confirmed_flagged_fig_sheet_shared': 0,
    'exact_confirmed_flagged_fig_sheet_DATA_COL_shared': 0,
    'zf_claim_exact_flagged_fig_sheet_DATA_COL_shared': 0,
    'zf_claim_exact_flagged_fig_sheet_SUMMARY_ONLY_shared': 0,
    'pri_exact_flagged_fig_sheet_DATA_COL_shared': 0,
}

for p, is_zf, is_pri in candidates:
    eb = p.get('evidence_brief', '')
    eb_toks = norm_fig_tokens(eb)
    p_sc = 0
    p_data_col = False
    p_fig_hits = []
    p_any_sheets = []
    for wb in p.get('flagged_wbs', []):
        wb_path = os.path.expanduser(wb['path'])
        if not os.path.exists(wb_path):
            continue
        wb_toks = norm_fig_tokens(wb['file'])
        try:
            with zipfile.ZipFile(wb_path, 'r') as zf:
                for sh_info in wb.get('sheets_with_shared_empty', []):
                    wf = sh_info['file']
                    if wf not in zf.namelist():
                        continue
                    ex = exact_check_sheet(zf, wf)
                    if not ex or ex['shared_child_empty'] == 0:
                        continue
                    p_sc += ex['shared_child_empty']
                    if ex['is_data_col_shared']:
                        p_data_col = True
                    sh_toks = norm_fig_tokens(sh_info['sheet'])
                    overlap = sorted(eb_toks & (sh_toks | wb_toks))
                    rec = {
                        'file': wb['file'],
                        'sheet': sh_info['sheet'],
                        'fig_overlap': overlap,
                        **ex,
                    }
                    p_any_sheets.append(rec)
                    if overlap:
                        p_fig_hits.append(rec)
        except Exception:
            continue
    if p_sc > 0:
        summary_counts['exact_confirmed_any_shared_empty'] += 1
    if p_data_col:
        summary_counts['exact_confirmed_data_col_shared_ge3'] += 1
    if p_fig_hits:
        summary_counts['exact_confirmed_flagged_fig_sheet_shared'] += 1
        any_dc = any(x['is_data_col_shared'] for x in p_fig_hits)
        if any_dc:
            summary_counts['exact_confirmed_flagged_fig_sheet_DATA_COL_shared'] += 1
            if is_zf: summary_counts['zf_claim_exact_flagged_fig_sheet_DATA_COL_shared'] += 1
            if is_pri: summary_counts['pri_exact_flagged_fig_sheet_DATA_COL_shared'] += 1
        else:
            if is_zf: summary_counts['zf_claim_exact_flagged_fig_sheet_SUMMARY_ONLY_shared'] += 1
    verified.append({
        'doi': p['doi'], 'pmcid': p['pmcid'], 'pmid': p['pmid'],
        'journal': p['journal'], 'pub_year': p['pub_year'],
        'clusters': p['clusters'], 'excel_mechanisms': p['excel_mechanisms'],
        'is_zf_claim': is_zf, 'is_priority_mech': is_pri,
        'exact_shared_child_empty_total': p_sc,
        'has_data_col_shared': p_data_col,
        'flagged_fig_sheet_hits': p_fig_hits[:3],
        'top_other_sheets': (p_any_sheets[:2] if not p_fig_hits else []),
        'evidence_brief': eb,
    })

out = {'summary': summary_counts, 'verified_papers': sorted(verified, key=lambda x: (not bool(x['flagged_fig_sheet_hits']), not x['has_data_col_shared'], not x['is_zf_claim'], -x['exact_shared_child_empty_total']))}
with open(os.path.expanduser('~/rt_work/rt23/r2_exact_verified_shared.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('=== EXACT ELEMENTTREE SUMMARY ===')
for k, v in summary_counts.items():
    print(f'  {k}: {v}')
print('\n=== TOP EXACT DATA-COL SHARED-FORMULA HITS IN FLAGGED FIG SHEET ===')
for v in [x for x in out['verified_papers'] if x['flagged_fig_sheet_hits'] and any(s['is_data_col_shared'] for s in x['flagged_fig_sheet_hits'])][:25]:
    sh = [s for s in v['flagged_fig_sheet_hits'] if s['is_data_col_shared']][0]
    m_strs = [f"{m['cell']}({m['ref']}):{m['formula']}" for m in sh['masters'][:2]]
    print(f"  {v['doi']} | zf={v['is_zf_claim']} pri={v['is_priority_mech']} | {v['clusters']} | {sh['file']} :: {sh['sheet']} | sc={sh['shared_child_empty']} sm={sh['shared_master']} cols={sh['col_shared_top'][:3]} | {m_strs}")
