import json, os, re, glob

OUT_DIR = r'D:\coding\论文审查\reports\red_team_ADV6_all_visual_images'
REPORTS_ROOT = r'D:\coding\论文审查\reports'

with open(os.path.join(OUT_DIR, 'extracted_visual_rows.json'), 'r', encoding='utf-8') as f:
    vis = json.load(f)

# Index all image files under reports/ once
img_files = []
for root, dirs, files in os.walk(REPORTS_ROOT):
    for fn in files:
        fl = fn.lower()
        if fl.endswith(('.jpg', '.jpeg', '.png')) and 'red_team_adv6' not in root.lower():
            img_files.append(os.path.join(root, fn))

print(f'Indexed {len(img_files)} image files under reports/')

def tokens_for(r):
    toks = set()
    doi = (r.get('doi') or '').strip().lower()
    pmid = (r.get('pmid') or '').strip()
    pmcid = (r.get('pmcid') or '').strip().lower()
    if doi:
        suffix = doi.split('/')[-1]
        toks.add(suffix)
        toks.add(doi.replace('/', '_'))
        toks.add(doi.replace('/', '-'))
        toks.add(suffix.replace('.', '_'))
    if pmid:
        toks.add(pmid)
    if pmcid:
        toks.add(pmcid)
    return {t for t in toks if len(t) >= 5}

records = []
for idx, r in enumerate(vis, 1):
    toks = tokens_for(r)
    matched_imgs = []
    for p in img_files:
        pl = p.lower()
        if any(t in pl for t in toks):
            matched_imgs.append(p)
    # Deduplicate/sort by size desc then path
    matched_imgs = sorted(set(matched_imgs))
    rec = {
        'idx': idx,
        'doi': r.get('doi', ''),
        'pmid': r.get('pmid', ''),
        'pmcid': r.get('pmcid', ''),
        'pub_year': r.get('pub_year', ''),
        'journal': r.get('journal', ''),
        'l1_modalities': r.get('l1_modalities', ''),
        'all_modalities': r.get('all_modalities', ''),
        'source_streams': r.get('source_streams', ''),
        'clusters': r.get('clusters', ''),
        'institution': r.get('institution', ''),
        'pi_or_corresponding': r.get('pi_or_corresponding', ''),
        'title': r.get('title', ''),
        'evidence_brief': r.get('evidence_brief', ''),
        'matched_imgs': matched_imgs,
    }
    records.append(rec)
    print(f'{idx:2d}. {rec["doi"]:30s} | PMID:{rec["pmid"]:9s} | PMC:{rec["pmcid"]:11s} | imgs={len(matched_imgs):2d} | {rec["evidence_brief"][:90]}')

with open(os.path.join(OUT_DIR, 'visual_39_with_proofs.json'), 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

# Check how many have 0 matched images
missing = [rec for rec in records if not rec['matched_imgs']]
print(f'\nMISSING PROOFS: {len(missing)}')
for m in missing:
    print(f'  MISSING #{m["idx"]}: {m["doi"]} | {m["pmid"]} | {m["pmcid"]} | streams={m["source_streams"]}')
