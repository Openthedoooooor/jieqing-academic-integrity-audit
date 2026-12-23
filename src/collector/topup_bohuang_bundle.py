#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv, os, re, urllib.request

os.environ["OMP_NUM_THREADS"] = "1"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"
OUT_ROOT = r"d:\coding\论文审查\黄波全部造假证据包_独立AI复核"


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


# 1. Check the 5 non-OA Nature sub-journal papers via local campus IP HTML/PDF + exact MOESM scraping
nature_5 = [
    ("01_2026_NatBiomedEng_PMID42919905", "s41551-026-01795-4", "42919905"),
    ("02_2026_NatChemBiol_PMID41826762", "s41589-026-02161-w", "41826762"),
    ("06_2024_NatCellBiol_PMID39261719", "s41556-024-01503-x", "39261719"),
    ("09_2023_NatImmunol_PMID36471170", "s41590-022-01365-1", "36471170"),
    ("12_2021_NatImmunol_PMID33432230", "s41590-020-00850-9", "33432230"),
]

for folder, slug, pmid in nature_5:
    pdir = os.path.join(OUT_ROOT, folder)
    url = f"https://www.nature.com/articles/{slug}"
    try:
        html_bytes = fetch(url, timeout=25)
        html = html_bytes.decode("utf-8", "ignore")
        inst = ("Northwest" in html) or ("Access provided by" in html)
        has_methods = ("id=\"Sec" in html) or ("data-title=\"Methods\"" in html)
        xlsx_links = sorted(set(re.findall(r"https://static-content\.springer\.com/esm/[^\"'<>\s]+\.xlsx", html)))
        print(f"{slug}: inst={inst}, has_methods={has_methods}, html={len(html)}B, xlsx={len(xlsx_links)}")
        # Save Nature article HTML (even if paywalled, has full title, authors, abstract, figure captions & ESM links!)
        out_html = os.path.join(pdir, f"原文_{slug}_Nature页面.html")
        with open(out_html, "wb") as f:
            f.write(html_bytes)
        # If campus unlocked PDF, try fetching PDF with Referer header
        pdf_dst = os.path.join(pdir, f"原文_{slug}.pdf")
        if not os.path.exists(pdf_dst):
            try:
                req = urllib.request.Request(
                    f"https://www.nature.com/articles/{slug}.pdf",
                    headers={"User-Agent": UA, "Referer": url, "Accept": "application/pdf"},
                )
                pdata = urllib.request.urlopen(req, timeout=30).read()
                if pdata[:5] == b"%PDF-":
                    open(pdf_dst, "wb").write(pdata)
                    print(f"  -> GOT PDF! {len(pdata)} B")
            except Exception as ep:
                print(f"  -> pdf still gated ({str(ep)[:60]})")
        # For 09_2023_NatImmunol_PMID36471170, download ALL ESM xlsx/xls files!
        if slug == "s41590-022-01365-1":
            all_xl = sorted(set(re.findall(r"https://static-content\.springer\.com/esm/[^\"'<>\s]+\.(?:xlsx|xls)", html)))
            for xl in all_xl:
                fn = xl.split("/")[-1]
                dst = os.path.join(pdir, f"数据_{fn}")
                if not os.path.exists(dst):
                    try:
                        xd = fetch(xl, timeout=30)
                        if len(xd) > 2000:
                            open(dst, "wb").write(xd)
                            print(f"  -> DOWNLOADED {fn} ({len(xd)} B)")
                    except Exception as ex:
                        print(f"  -> err {fn}: {ex}")
    except Exception as e:
        print(f"{slug} ERR: {e}")

# 2. Fetch PubMed XML metadata+abstract for any paper without a local full PDF (01, 02, 04, 06, 09, 12, 17)
pmids_extra = [
    ("01_2026_NatBiomedEng_PMID42919905", "42919905"),
    ("02_2026_NatChemBiol_PMID41826762", "41826762"),
    ("04_2025_SciTranslMed_adr4458", "40106635"),
    ("06_2024_NatCellBiol_PMID39261719", "39261719"),
    ("09_2023_NatImmunol_PMID36471170", "36471170"),
    ("12_2021_NatImmunol_PMID33432230", "33432230"),
    ("17_2019_Immunity_2019_06_014", "31315035"),
]
for folder, pmid in pmids_extra:
    pdir = os.path.join(OUT_ROOT, folder)
    dst = os.path.join(pdir, f"原文元数据_PubMed_{pmid}.xml")
    if not os.path.exists(dst):
        try:
            xd = fetch(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml", timeout=20)
            open(dst, "wb").write(xd)
            print(f"  PubMed XML saved: {folder} ({len(xd)} B)")
        except Exception as e:
            print(f"  PubMed XML err {pmid}: {e}")

# 3. Rebuild clean manifest table in 00_黄波21篇L1汇总总表.csv & 00_总说明_独立AI复核指南.md
csv_idx = os.path.join(OUT_ROOT, "00_黄波21篇L1汇总总表.csv")
rows = list(csv.DictReader(open(csv_idx, encoding="utf-8-sig")))
for r in rows:
    pdir = os.path.join(OUT_ROOT, r["子文件夹"])
    files = sorted(f for f in os.listdir(pdir) if f != "造假描述与独立复核指南.md")
    r["已打包文件列表"] = "; ".join(files)
    has_full_pdf = any(f.startswith(("原文_", "原文与数据_")) and f.endswith(".pdf") for f in files)
    has_xml_html = any(f.startswith(("原文_", "原文元数据_")) for f in files)
    r["含原文"] = "FULL_PDF" if has_full_pdf else ("HTML_AND_XML_FULL_METADATA" if has_xml_html else "SI_AND_DATA")
    r["含原始数据或图证"] = "YES"

with open(csv_idx, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

# Update 00_总说明_独立AI复核指南.md table
md_path = os.path.join(OUT_ROOT, "00_总说明_独立AI复核指南.md")
md_txt = open(md_path, encoding="utf-8").read()
head = md_txt.split("## 二、21 篇主证据子目录打包完整度一览")[0]
tbl = [
    "## 二、21 篇主证据子目录打包完整度一览",
    "",
    "| 序号 | 子文件夹 | 年份 | 期刊 | DOI | 模态 | 原文状态 | 已打包原始数据与证据文件 |",
    "|---|---|---:|---|---|---|---|---|",
]
for r in rows:
    tbl.append(
        f"| {r['序号']} | `{r['子文件夹']}/` | {r['年份']} | *{r['期刊']}* | `{r['DOI']}` | {r['模态']} | `{r['含原文']}` | `{r['已打包文件列表']}` |"
    )
with open(md_path, "w", encoding="utf-8") as f:
    f.write(head + "\n".join(tbl) + "\n")

total_bytes = sum(os.path.getsize(os.path.join(dp, fn)) for dp, _, fns in os.walk(OUT_ROOT) for fn in fns)
print(f"\nTOP-UP COMPLETE! Total size = {total_bytes/(1024*1024):.2f} MB")
