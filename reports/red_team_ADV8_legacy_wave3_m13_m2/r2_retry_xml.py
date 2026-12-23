#!/usr/bin/env python3
"""Stdlib-only retry for missing M13/M2 PMC XMLs."""
import json
import os
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

BASE = os.path.expanduser("~/adv8_work")
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"}

class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_tbl = 0
        self.in_cell = False
        self.tables = []
        self.cur_tbl = []
        self.cur_row = []
        self.cur_cell = []
    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.in_tbl += 1
            if self.in_tbl == 1:
                self.cur_tbl = []
        elif tag == "tr" and self.in_tbl == 1:
            self.cur_row = []
        elif tag in ("td", "th") and self.in_tbl == 1:
            self.in_cell = True
            self.cur_cell = []
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.in_cell:
            txt = re.sub(r"\s+", " ", "".join(self.cur_cell)).strip()
            self.cur_row.append(txt)
            self.in_cell = False
        elif tag == "tr" and self.in_tbl == 1:
            if any(self.cur_row):
                self.cur_tbl.append(self.cur_row)
        elif tag == "table" and self.in_tbl > 0:
            if self.in_tbl == 1 and self.cur_tbl:
                self.tables.append(self.cur_tbl)
            self.in_tbl -= 1
    def handle_data(self, data):
        if self.in_cell:
            self.cur_cell.append(data)

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()

lines = []
for name, dname in [("m13", "m13_xml"), ("m2", "m2_xml")]:
    ext = json.load(open(f"{BASE}/{name}_extracted.json"))
    miss = [x for x in ext if x["xml_source"] == "failed"]
    print(f"[{name}] missing: {[x['pmcid'] for x in miss]}")
    for it in miss:
        pmcid = it["pmcid"]
        p = f"{BASE}/{dname}/{pmcid}.xml"
        got = None
        src = None
        for url in [
            f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
            f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/",
            f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid.replace('PMC','')}&retmode=xml",
        ]:
            try:
                b = fetch(url)
                if len(b) > 5000 and (b"<table" in b.lower() or b"<table-wrap" in b.lower()):
                    got = b
                    src = url.split("/")[2]
                    break
            except Exception as e:
                print(f"  fail {pmcid} {url.split('/')[2]}: {e}")
            time.sleep(0.4)
        lines.append("=" * 90)
        lines.append(f"{name.upper()} RETRY | {pmcid} | PMID={it['pmid']} | DOI={it['doi']} | {it['journal']} ({it['pub_year']}) | src={src}")
        lines.append(f"CLAIM: {it.get('summary_zh_or_en') or it.get('summary_en')}")
        if it.get("table_label"):
            lines.append(f"TABLE={it['table_label']} | ROW={it.get('row_label')} | obs={it.get('observed')} exp={it.get('expected')} diff={it.get('diff')}")
        if got:
            open(p, "wb").write(got)
            print(f"  RECOVERED {pmcid} ({len(got)} bytes) from {src}")
            if b"<table-wrap" in got:
                try:
                    root = ET.fromstring(got)
                    for tw in root.findall(".//table-wrap")[:6]:
                        lbl = re.sub(r"\s+", " ", "".join((tw.find("label").itertext() if tw.find("label") is not None else []))).strip()
                        cap = re.sub(r"\s+", " ", "".join((tw.find("caption").itertext() if tw.find("caption") is not None else []))).strip()[:250]
                        tbl = tw.find(".//table")
                        if tbl is None:
                            continue
                        lines.append(f"--- {lbl} | {cap}")
                        for r_i, tr in enumerate(tbl.findall(".//tr")[:30]):
                            row = [re.sub(r"\s+", " ", "".join(c.itertext())).strip() for c in tr if c.tag in ("td", "th")]
                            if any(row):
                                lines.append(f"  R{r_i:02d}: " + " | ".join(c[:40] for c in row[:13]))
                except Exception as e:
                    lines.append(f"  XML parse err: {e}")
            else:
                tp = TableParser()
                tp.feed(got.decode("utf-8", errors="ignore"))
                for t_i, tbl in enumerate(tp.tables[:8]):
                    if len(tbl) < 2:
                        continue
                    lines.append(f"--- HTML_T{t_i+1} ({len(tbl)} rows)")
                    for r_i, row in enumerate(tbl[:30]):
                        lines.append(f"  R{r_i:02d}: " + " | ".join(c[:40] for c in row[:13]))
        else:
            lines.append("  [STILL FAILED - NO TABLE FOUND]")

out_p = f"{BASE}/retry_missing_digest.txt"
with open(out_p, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print(f"Wrote {out_p} ({os.path.getsize(out_p)} bytes)")
