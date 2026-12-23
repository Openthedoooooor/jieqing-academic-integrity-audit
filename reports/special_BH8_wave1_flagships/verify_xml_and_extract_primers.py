# -*- coding: utf-8 -*-
import os, glob, re, json, zipfile
import pymupdf

BASE_DIR = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave1_browser"
OUT_DIR = r"d:\coding\论文审查\reports\special_BH8_wave1_flagships"

# 1. Verify raw XML of adr4458 Fig5
p1 = os.path.join(BASE_DIR, "unpacked", "scitranslmed.adr4458_data_files_s1_to_s3", "adr4458_data_file_s1.xlsx")
with zipfile.ZipFile(p1, "r") as zf:
    snames = sorted(n for n in zf.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
    print("=== adr4458_data_file_s1.xlsx XML formula check ===")
    for sn in snames:
        txt = zf.read(sn).decode("utf-8", errors="ignore")
        fc = len(re.findall(r"<f[\s>/]", txt))
        has_fig5e = "27.48013" in txt
        if fc > 0 or has_fig5e:
            print(f"  {sn}: formulas={fc}, has_27.48013={has_fig5e}")
        if has_fig5e:
            for m in re.finditer(r'<c r="([FM](?:3|4|5|6|7|10|13|17))"[^>]*>(.*?)</c>', txt):
                print(f"    RAW {m.group(1)}: {m.group(2)}")

# 2. Extract primer/oligo/shRNA/siRNA/sgRNA sequences from ALL PDFs
pdfs = sorted(glob.glob(os.path.join(BASE_DIR, "*.pdf")))
all_primers = []
dna_re = re.compile(r"\b([ACGTU]{17,60})\b")
for pdf_path in pdfs:
    fname = os.path.basename(pdf_path)
    if "mdar" in fname.lower():
        continue
    doc = pymupdf.open(pdf_path)
    found_in_pdf = 0
    for pi in range(len(doc)):
        text = doc[pi].get_text("text")
        if any(k in text.lower() for k in ("primer", "shrna", "sirna", "sgrna", "sequence", "5'-", "5′-", "oligo", "qpcr", "rt-pcr", "pcr")):
            # clean hyphen/spaces inside potential broken lines? Keep strict regex first
            for line in text.splitlines():
                ls = line.strip()
                # strip 5'- and -3' markers and spaces
                cand_txt = re.sub(r"[53]['′]\s*-?\s*", " ", ls)
                cand_txt = re.sub(r"\s*-\s*[35]['′]", " ", cand_txt)
                for m in dna_re.finditer(cand_txt.upper()):
                    seq = m.group(1)
                    # filter homopolymers / non-primer garbage
                    if len(set(seq)) >= 3 and len(seq) >= 18:
                        all_primers.append({
                            "pdf": fname,
                            "page": pi + 1,
                            "seq": seq,
                            "context": ls[:140]
                        })
                        found_in_pdf += 1
    doc.close()
    print(f"PDF {fname}: extracted {found_in_pdf} candidate oligo/primer strings")

# Deduplicate by (pdf, seq)
seen = set()
dedup = []
for p in all_primers:
    k = (p["pdf"], p["seq"])
    if k not in seen:
        seen.add(k)
        dedup.append(p)

out_primers = os.path.join(OUT_DIR, "bh8_extracted_primers.json")
with open(out_primers, "w", encoding="utf-8") as fp:
    json.dump(dedup, fp, indent=2, ensure_ascii=False)
print(f"Total unique (pdf, seq) oligos extracted: {len(dedup)} -> {out_primers}")
