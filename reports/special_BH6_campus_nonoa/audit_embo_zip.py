import zipfile, importlib.util, json, os, pymupdf

spec = importlib.util.spec_from_file_location("fs", r"d:\coding\论文审查\reports\special_BH6_campus_nonoa\02_forensic_suite_bh6.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)
ep, ed = fs.load_exclusions()
print("33274785 excluded?", "33274785" in ep, "10.15252/embj.2020106123" in ed)

zp = r"d:\coding\论文审查\data\bohuang_campus_downloads\33274785_10.15252_embj.2020106123\44318_2020_BFEMBJ2020106123_MOESM6_ESM.zip"
embo_res = []
with zipfile.ZipFile(zp) as zf:
    names = [n for n in zf.namelist() if "__MACOSX" not in n]
    print(f"ZIP contents ({len(names)} files):")
    for n in names:
        print("  ", n)
    for nm in names:
        if nm.lower().endswith((".xlsx", ".xlsm")):
            r = fs.analyze_xlsx_bytes(zf.read(nm), nm)
            embo_res.append(r)
            flags = []
            if r.get("const_ratio_hits"): flags.append(f"CONST_RATIO({len(r['const_ratio_hits'])})")
            if r.get("const_offset_hits"): flags.append(f"CONST_OFFSET({len(r['const_offset_hits'])})")
            if r.get("kb_walks"): flags.append(f"KB_WALK({len(r['kb_walks'])})")
            if r.get("tail_locks"): flags.append(f"TAIL_LOCK({len(r['tail_locks'])})")
            if r.get("autofill_ap"): flags.append(f"AUTOFILL_AP({len(r['autofill_ap'])})")
            if r.get("cloned_blocks"): flags.append(f"CLONED_BLK({len(r['cloned_blocks'])})")
            mt, mh = r.get("midpoint_total", 0), r.get("midpoint_hits", 0)
            if mt >= 5 and mh >= 3: flags.append(f"MIDPOINT({mh}/{mt})")
            print(f"  >> {nm} | f={r['formula_count']} | creator={r['meta'].get('creator')} | mid={mh}/{mt} | flags={flags}")
        elif nm.lower().endswith(".zip"):
            print("  [nested zip]", nm)

with open(r"d:\coding\论文审查\reports\special_BH6_campus_nonoa\embo_zip_results.json", "w", encoding="utf-8") as f:
    json.dump(embo_res, f, indent=2, ensure_ascii=False)

print("\n=== JCI170753_supp.pdf text search ===")
doc = pymupdf.open(r"d:\coding\论文审查\data\bohuang_campus_downloads\38099490_10.1172_jci170753\JCI170753_supp.pdf")
for i, page in enumerate(doc):
    t = page.get_text("text")
    for kw in ["Supplemental Figure 7", "Supplemental Figure 5", "Figure S7", "S7L", "S7M", "PyMT"]:
        if kw.lower() in t.lower():
            idx = t.lower().find(kw.lower())
            print(f"--- Page {i+1} [{kw}] ---")
            print(t[max(0, idx - 30) : idx + 600])
            break
doc.close()
