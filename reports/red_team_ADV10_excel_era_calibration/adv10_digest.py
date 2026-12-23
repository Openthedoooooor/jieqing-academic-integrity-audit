import json, sys

d = json.load(open(r'd:\coding\论文审查\reports\red_team_ADV10_excel_era_calibration\adv10_forensics_r1.json', encoding='utf-8'))
prefix = sys.argv[1] if len(sys.argv) > 1 else ''
for k in sorted(d.keys()):
    if prefix and not k.startswith(prefix):
        continue
    p = d[k]
    print(f"=== {k} | {p['doi']} | {p['cr_journal'][:28]} ({p['cr_year']}) | PMID:{p['manifest_pmid']}->{p['resolved_pmid']} | {p['biblio_status']} (cr={p['cr_status']},pm={p['pm_status']},html={p['html_notice']}) | files={p['excel_file_count']} f={p['workbook_total_formulas']} ===")
    if p['pm_errata']:
        print("  ERRATA:", p['pm_errata'])
    print(f"  MECH: {p['excel_mechanisms']} | STREAM: {p['source_streams']}")
    print(f"  CLAIM: {p['evidence_brief'][:400]}")
    for sc in p['scans']:
        fn = sc['file'][:24]
        for x in sc['exact_dups'][:2]:
            print(f"  DUP[{fn}]: ({x['s1']}:{x['h1'][:22]} r{x['r1']}) == ({x['s2']}:{x['h2'][:22]} r{x['r2']}) n={x['n']} dp={x['max_dp']} ctrl={x['ctrl_flag']} norm={x['norm_flag']} q={x['qval_flag']} {x['sample']}")
        for x in sc['fixed_deltas'][:2]:
            print(f"  DLT[{fn}]: ({x['s1']}:{x['h1'][:22]} r{x['r1']}) -> ({x['s2']}:{x['h2'][:22]} r{x['r2']}) delta={x['delta']} match={x['match']}")
        for x in sc['affine_ratios'][:1]:
            print(f"  RAT[{fn}]: ({x['s1']}:{x['h1'][:22]}) -> ({x['s2']}:{x['h2'][:22]}) ratio={x['ratio']} match={x['match']} int={x['small_int_trap']} norm={x['norm_flag']}")
