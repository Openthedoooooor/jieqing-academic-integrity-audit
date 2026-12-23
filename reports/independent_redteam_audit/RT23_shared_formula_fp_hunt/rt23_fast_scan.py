import os, re, json, glob, zipfile, time, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict

HOST_LABEL = sys.argv[1] if len(sys.argv) > 1 else 'R2'
TARGETS_PATH = os.path.expanduser('~/rt_work/rt23/excel_l1_targets.json')
OUT_PATH = os.path.expanduser(f'~/rt_work/rt23/{HOST_LABEL.lower()}_ooxml_shared_scan.json')
THREADS = 6

targets = json.load(open(TARGETS_PATH, encoding='utf-8'))
by_pmc, by_pmid, by_doi_tok = {}, {}, {}
for idx, t in enumerate(targets):
    pmc = (t.get('pmcid') or '').upper().strip()
    if pmc.startswith('PMC') and len(pmc) >= 6:
        by_pmc[pmc] = idx
    pmid = str(t.get('pmid') or '').strip()
    if pmid.isdigit() and len(pmid) >= 6:
        by_pmid[pmid] = idx
    doi = (t.get('doi') or '').lower().strip()
    if doi:
        slug = re.sub(r'[^a-z0-9]+', '_', doi).strip('_')
        if len(slug) >= 8:
            by_doi_tok[slug] = idx
        suffix = doi.split('/')[-1] if '/' in doi else ''
        if len(suffix) >= 6 and re.search(r'[a-z]', suffix) and re.search(r'\d', suffix):
            by_doi_tok[suffix] = idx

roots = sorted(glob.glob(os.path.expanduser('~/audit_*')) + glob.glob(os.path.expanduser('~/adv*')))
p_audit = os.path.expanduser('~/10T3/paper_audit')
if os.path.isdir(p_audit):
    roots.append(p_audit)

xlsx_files = []
seen_real = set()
for r in roots:
    for root, dirs, files in os.walk(r):
        dirs[:] = [d for d in dirs if d not in ('__pycache__', '.git', 'venv', 'node_modules')]
        for fn in files:
            fl = fn.lower()
            if not fl.endswith('.xlsx') and not fl.endswith('.xlsm'):
                continue
            fp = os.path.join(root, fn)
            try:
                rp = os.path.realpath(fp)
                if rp in seen_real:
                    continue
                sz = os.path.getsize(rp)
                if sz < 1024 or sz > 60_000_000:
                    continue
                seen_real.add(rp)
                xlsx_files.append((rp, fp, sz))
            except OSError:
                continue

pmc_re = re.compile(r'PMC\d{6,9}', re.I)
pmid_re = re.compile(r'(?<!\d)(\d{7,8})(?!\d)')
target_files = defaultdict(list)
for rp, fp, sz in xlsx_files:
    low = fp.lower()
    found_idx = set()
    for m in pmc_re.findall(fp):
        mu = m.upper()
        if mu in by_pmc:
            found_idx.add((by_pmc[mu], 'pmcid:' + mu))
    if not found_idx:
        for m in pmid_re.findall(os.path.basename(fp) + '/' + os.path.basename(os.path.dirname(fp))):
            if m in by_pmid:
                found_idx.add((by_pmid[m], 'pmid:' + m))
    if not found_idx:
        norm = re.sub(r'[^a-z0-9]+', '_', low)
        for tok, idx in by_doi_tok.items():
            if len(tok) >= 10 and tok in norm:
                found_idx.add((idx, 'doi:' + tok))
                break
    for idx, mk in found_idx:
        target_files[idx].append((rp, sz, mk))

to_scan = {}
for idx, flist in target_files.items():
    for rp, sz, mk in flist:
        if rp not in to_scan:
            to_scan[rp] = sz

print(f'{HOST_LABEL} fast scan: {len(xlsx_files)} indexed | {len(target_files)}/{len(targets)} papers matched | {len(to_scan)} unique xlsx', flush=True)

RE_F_SELF = re.compile(rb'<(?:\w+:)?f(?:\s+([^>]*?))?/>')
RE_F_PAIR = re.compile(rb'<(?:\w+:)?f(?:\s+([^>]*?))?>(.*?)</(?:\w+:)?f>', re.S)
RE_ATTR_T = re.compile(rb'\bt=["\x27]([^"\x27]+)["\x27]')
RE_SHEET_TAG = re.compile(r'<(?:\w+:)?sheet\b[^>]*>')
RE_NAME_ATTR = re.compile(r'\bname="([^"]*)"')
RE_RID_ATTR = re.compile(r'\br:id="([^"]*)"')
RE_REL_TAG = re.compile(r'<(?:\w+:)?Relationship\b[^>]*>')
RE_ID_ATTR = re.compile(r'\bId="([^"]*)"')
RE_TGT_ATTR = re.compile(r'\bTarget="([^"]*)"')


def scan_one(path):
    res = {
        'path': path, 'error': None,
        'total_f_elements': 0, 'f_with_text': 0, 'f_empty_text': 0,
        'f_shared_master': 0, 'f_shared_child_empty': 0, 'f_array_or_dt': 0, 'f_other_empty': 0,
        'sheets_with_shared_empty': [],
        'skipped_huge_sheets': 0,
    }
    try:
        with zipfile.ZipFile(path, 'r') as zf:
            names = zf.namelist()
            sheet_names = {}
            if 'xl/workbook.xml' in names and 'xl/_rels/workbook.xml.rels' in names:
                try:
                    wb_s = zf.read('xl/workbook.xml').decode('utf-8', 'ignore')
                    rel_s = zf.read('xl/_rels/workbook.xml.rels').decode('utf-8', 'ignore')
                    rid_to_tgt = {}
                    for m in RE_REL_TAG.findall(rel_s):
                        im = RE_ID_ATTR.search(m)
                        tm = RE_TGT_ATTR.search(m)
                        if im and tm:
                            tgt = tm.group(1).lstrip('/')
                            if not tgt.startswith('xl/'):
                                tgt = 'xl/' + tgt
                            rid_to_tgt[im.group(1)] = tgt
                    for m in RE_SHEET_TAG.findall(wb_s):
                        nm = RE_NAME_ATTR.search(m)
                        rm = RE_RID_ATTR.search(m)
                        if nm and rm and rm.group(1) in rid_to_tgt:
                            sheet_names[rid_to_tgt[rm.group(1)]] = nm.group(1)
                except Exception:
                    pass
            ws_files = sorted([n for n in names if n.startswith('xl/worksheets/sheet') and n.endswith('.xml')])
            for wf in ws_files:
                info = zf.getinfo(wf)
                if info.file_size > 25_000_000:
                    res['skipped_huge_sheets'] += 1
                    continue
                data = zf.read(wf)
                if b'<f' not in data and b':f' not in data:
                    continue
                sh_tot = sh_txt = sh_emp = sh_sm = sh_sc = sh_arr = sh_oe = 0
                masters_sample = []
                for attrs in RE_F_SELF.findall(data):
                    sh_tot += 1
                    sh_emp += 1
                    tm = RE_ATTR_T.search(attrs) if attrs else None
                    ft = tm.group(1).decode('ascii', 'ignore') if tm else ''
                    if ft == 'shared':
                        sh_sc += 1
                    elif ft in ('array', 'dataTable'):
                        sh_arr += 1
                    else:
                        sh_oe += 1
                for attrs, body in RE_F_PAIR.findall(data):
                    sh_tot += 1
                    tm = RE_ATTR_T.search(attrs) if attrs else None
                    ft = tm.group(1).decode('ascii', 'ignore') if tm else ''
                    btxt = body.strip()
                    if btxt:
                        sh_txt += 1
                        if ft == 'shared':
                            sh_sm += 1
                            if len(masters_sample) < 4:
                                masters_sample.append(btxt.decode('utf-8', 'ignore')[:80])
                    else:
                        sh_emp += 1
                        if ft == 'shared':
                            sh_sc += 1
                        elif ft in ('array', 'dataTable'):
                            sh_arr += 1
                        else:
                            sh_oe += 1
                res['total_f_elements'] += sh_tot
                res['f_with_text'] += sh_txt
                res['f_empty_text'] += sh_emp
                res['f_shared_master'] += sh_sm
                res['f_shared_child_empty'] += sh_sc
                res['f_array_or_dt'] += sh_arr
                res['f_other_empty'] += sh_oe
                if sh_sc > 0:
                    sname = sheet_names.get(wf, os.path.basename(wf))
                    res['sheets_with_shared_empty'].append({
                        'sheet': sname, 'file': wf, 'total_f': sh_tot, 'f_with_text': sh_txt,
                        'f_empty_text': sh_emp, 'shared_master': sh_sm, 'shared_child_empty': sh_sc,
                        'masters_sample': masters_sample,
                    })
    except Exception as e:
        res['error'] = str(e)[:120]
    return res


t0 = time.time()
file_results = {}
done = 0
with ThreadPoolExecutor(max_workers=THREADS) as ex:
    futs = {ex.submit(scan_one, p): p for p in to_scan}
    for fut in as_completed(futs):
        r = fut.result()
        file_results[r['path']] = r
        done += 1
        if done % 1000 == 0:
            print(f'  {HOST_LABEL} scanned {done}/{len(to_scan)} files in {time.time()-t0:.1f}s', flush=True)
print(f'{HOST_LABEL} DONE scanning {done} files in {time.time()-t0:.1f}s', flush=True)

paper_reports = []
n_any_shared = n_shared_ge5 = n_zero_text_nonzero_f = n_err = 0
for idx, flist in sorted(target_files.items()):
    t = targets[idx]
    tot_f = f_txt = f_emp = f_sm = f_sc = f_arr = f_oe = 0
    flagged_wbs = []
    for rp, sz, mk in flist:
        fr = file_results.get(rp)
        if not fr:
            continue
        if fr.get('error'):
            n_err += 1
            continue
        tot_f += fr['total_f_elements']
        f_txt += fr['f_with_text']
        f_emp += fr['f_empty_text']
        f_sm += fr['f_shared_master']
        f_sc += fr['f_shared_child_empty']
        f_arr += fr['f_array_or_dt']
        f_oe += fr['f_other_empty']
        if fr['f_shared_child_empty'] > 0 or fr['f_other_empty'] > 0:
            flagged_wbs.append({
                'file': os.path.basename(rp),
                'path': rp.replace(os.path.expanduser('~'), '~'),
                'match_kind': mk,
                'total_f': fr['total_f_elements'],
                'f_with_text': fr['f_with_text'],
                'f_shared_master': fr['f_shared_master'],
                'f_shared_child_empty': fr['f_shared_child_empty'],
                'f_other_empty': fr['f_other_empty'],
                'sheets_with_shared_empty': fr['sheets_with_shared_empty'][:8],
            })
    if f_sc > 0:
        n_any_shared += 1
    if f_sc >= 5:
        n_shared_ge5 += 1
    if tot_f > 0 and f_txt == 0:
        n_zero_text_nonzero_f += 1
    paper_reports.append({
        'doi': t['doi'], 'pmcid': t['pmcid'], 'pmid': t['pmid'],
        'journal': t['journal'], 'pub_year': t['pub_year'],
        'clusters': t['clusters'], 'excel_mechanisms': t['excel_mechanisms'],
        'is_priority_mech': t['is_priority_mech'], 'evidence_brief': t['evidence_brief'],
        'n_matched_wbs': len(flist), 'total_f_elements': tot_f, 'f_with_text': f_txt,
        'f_empty_text': f_emp, 'f_shared_master': f_sm, 'f_shared_child_empty': f_sc,
        'f_array_or_dt': f_arr, 'f_other_empty': f_oe, 'flagged_wbs': flagged_wbs[:10],
    })

out = {
    'host': HOST_LABEL, 'total_targets': len(targets), 'matched_targets': len(target_files),
    'total_xlsx_indexed': len(xlsx_files), 'total_xlsx_scanned': len(to_scan),
    'wb_errors': n_err,
    'papers_with_any_shared_child_empty': n_any_shared,
    'papers_with_shared_child_empty_ge5': n_shared_ge5,
    'papers_with_total_f_gt0_and_f_text_eq0': n_zero_text_nonzero_f,
    'paper_reports': paper_reports,
}
with open(OUT_PATH, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f'SUMMARY {HOST_LABEL}: matched={len(target_files)}/{len(targets)} | any_shared_child_empty={n_any_shared} | ge5={n_shared_ge5} | f_gt0_txt_eq0={n_zero_text_nonzero_f} | errs={n_err}')
