import json
d = json.load(open(r"d:\coding\论文审查\reports\red_team_ADV16_non_nature_excel_and_pdfvec\adv16_deep_audit.json", encoding="utf-8"))
for p in d:
    if p["n_xlsx_found"] == 0: continue
    print(f"\n=== [{p['idx']:2d}] {p['doi']} | pmid={p['api_pmid']} | status={p['live_status']} | xlsx={p['n_xlsx_found']} ===")
    for w in p["workbooks"][:5]:
        print(f"  WB: {w['file']} (sz={w['size']}, wb_total_f={w['workbook_total_formulas']}, creator={w['creator']!r}, mod={w['lastModifiedBy']!r})")
        if w["sheets_with_formulas"]:
            print(f"    sheets_with_f: {dict(list(w['sheets_with_formulas'].items())[:5])}")
        if w["formula_samples"]:
            print(f"    f_samples: {dict(list(w['formula_samples'].items())[:2])}")
        if w["comments"]:
            print(f"    comments: {w['comments'][:3]}")
        if w["exact_col_dups"]:
            print(f"    EXACT_COL_DUP({len(w['exact_col_dups'])}): {w['exact_col_dups'][0]}")
        if w["offset_col_pairs"]:
            print(f"    OFFSET({len(w['offset_col_pairs'])}): {w['offset_col_pairs'][0]}")
        if w["ratio_col_pairs"]:
            print(f"    RATIO({len(w['ratio_col_pairs'])}): {w['ratio_col_pairs'][0]}")
        if w["midpoints"]:
            print(f"    MIDPOINT({len(w['midpoints'])}): {w['midpoints'][0]}")
        if w["dup_rows"]:
            print(f"    DUP_ROW({len(w['dup_rows'])}): {w['dup_rows'][0]}")
