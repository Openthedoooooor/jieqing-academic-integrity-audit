import csv, os, json, collections

MASTER_PATH = r'D:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv'
OUT_DIR = r'D:\coding\论文审查\reports\red_team_ADV6_all_visual_images'
os.makedirs(OUT_DIR, exist_ok=True)

with open(MASTER_PATH, 'r', encoding='utf-8-sig', newline='') as f:
    reader = csv.DictReader(f)
    headers = reader.fieldnames
    rows = list(reader)

print('HEADERS:', headers)
print('TOTAL ROWS:', len(rows))

mod_cols = [c for c in headers if 'mod' in c.lower() or 'cat' in c.lower() or 'type' in c.lower() or 'fam' in c.lower()]
print('MOD COLS:', mod_cols)
for mc in mod_cols:
    cnt = collections.Counter(r.get(mc, '') for r in rows)
    print(f'--- {mc} (top 25) ---')
    for k, v in cnt.most_common(25):
        print(f'  {v:4d}  {k}')

vis = []
for i, r in enumerate(rows):
    blob = ' '.join(str(r.get(mc, '')) for mc in mod_cols).lower()
    if any(w in blob for w in ['visual', 'image', 'cv / gpu', 'img_dup', 'blot']):
        vis.append(r)

print(f'\nMATCHED VISUAL/IMAGE ROWS: {len(vis)}')
with open(os.path.join(OUT_DIR, 'extracted_visual_rows.json'), 'w', encoding='utf-8') as f:
    json.dump(vis, f, ensure_ascii=False, indent=2)

for idx, r in enumerate(vis, 1):
    doi = r.get('doi', '')
    pmid = r.get('pmid', '')
    yr = r.get('year', '') or r.get('pub_year', '')
    j = r.get('journal', '')
    mod = ' | '.join(str(r.get(mc, '')) for mc in mod_cols if r.get(mc, ''))
    src = str(r.get('source_files', '') or r.get('sources', '') or r.get('source_file', '') or r.get('report_dir', '') or '')[:100]
    print(f'{idx:2d}. {doi:32s} | PMID:{pmid:10s} | {yr:4s} | {j[:30]:30s} | {mod[:45]:45s} | {src}')
