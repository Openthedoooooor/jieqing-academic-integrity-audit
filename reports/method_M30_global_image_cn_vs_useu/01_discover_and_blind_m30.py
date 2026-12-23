#!/usr/bin/env python3
"""Wave M30 Stage 1: Exact Journal-Matched Random Sampling (2023-2026 PMC OA AWS S3)
+ Strict Zero-Pre-Subtraction + Strict Blind Assignment (M30-001..M30-120).

Seed: 20261227
Target: 60 Mainland China + 60 US/EU+UK/CH = 120 papers across:
  - Cell Death & Disease: 25 CN + 25 US/EU
  - J Exp Clin Cancer Res: 15 CN + 15 US/EU
  - Oncogene: 10 CN + 10 US/EU
  - Molecular Cancer: 10 CN + 10 US/EU

ONLY excludes multi-region CN+US/EU co-corresponding papers (and non-original research articles).
STRICTLY ZERO PRE-SUBTRACTION of master or audit.science before sampling!
"""

import json
import os
import random
import re
import shutil
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import fitz  # PyMuPDF
from PIL import Image

SEED = 20261227
MAX_WORKERS = 6

BASE = Path.home() / "audit_M30_global_image_cn_vs_useu"
PAPERS_STAGE = BASE / "papers_stage"
PAPERS_BLIND = BASE / "papers_blind"
XML_STAGE = BASE / "xml_stage"
for d in (BASE, PAPERS_STAGE, PAPERS_BLIND, XML_STAGE):
    d.mkdir(parents=True, exist_ok=True)

S3_BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com"
S3_NS = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
UA = {"User-Agent": "M30-Image-Benchmark/1.0 (mailto:audit@research.org)"}

JOURNAL_QUOTAS = [
    ("Cell Death & Disease", "Cell Death Dis", 25),
    ("J Exp Clin Cancer Res", "J Exp Clin Cancer Res", 15),
    ("Oncogene", "Oncogene", 10),
    ("Molecular Cancer", "Mol Cancer", 10),
]

NON_RESEARCH_TYPES = {
    "review", "systematic review", "meta-analysis", "editorial", "letter",
    "comment", "commentary", "erratum", "published erratum", "correction",
    "corrigendum", "retraction", "retracted publication", "retraction notice",
    "expression of concern", "news", "meeting", "guideline", "practice guideline",
    "perspective", "opinion", "book review", "obituary", "bibliography",
    "clinical trial protocol", "protocol",
}
BAD_TITLE_RE = re.compile(
    r"\b(retracted|retraction|correction|corrigendum|erratum|author correction|"
    r"publisher correction|expression of concern|editorial|letter to the editor|"
    r"reply to|comment on|response to|meeting report|in memoriam|obituary|"
    r"research highlight|perspective|viewpoint|research briefing|news & views)\b",
    re.I,
)

# Region regexes (applied strictly to corresponding-author affiliations / emails)
HK_TW_MO_RE = re.compile(
    r"\b(hong\s*kong|taiwan|taipei|kaohsiung|taichung|tainan|hsinchu|macau|macao|"
    r"cuhk|hku|hkust|ntu\.edu\.tw|sinica\.edu\.tw)\b|\.hk\b|\.tw\b|\.mo\b",
    re.I,
)
CN_MAINLAND_RE = re.compile(
    r"\b(china|p\.?\s*r\.?\s*china|prc|people['’]?s republic of china|"
    r"beijing|shanghai|guangzhou|shenzhen|wuhan|nanjing|hangzhou|chengdu|"
    r"xi['’]?an|xian|tianjin|chongqing|changsha|hefei|harbin|jinan|qingdao|"
    r"suzhou|xiamen|fuzhou|zhengzhou|shenyang|dalian|changchun|kunming|"
    r"nanning|lanzhou|taiyuan|nanchang|shijiazhuang|wuxi|ningbo|wenzhou|"
    r"guangdong|zhejiang|jiangsu|shandong|sichuan|hubei|hunan|henan|hebei|"
    r"fujian|anhui|liaoning|jilin|heilongjiang|shanxi|shaanxi|yunnan|guizhou|"
    r"guangxi|gansu|jiangxi|xinjiang|hainan|qinghai|ningxia|inner mongolia|"
    r"peking university|tsinghua university|fudan university|zhejiang university|"
    r"shanghai jiao tong|sun yat-sen|huazhong university|wuhan university|"
    r"nanjing university|sichuan university|xi'an jiaotong|central south university|"
    r"tongji medical|southern medical university|chinese academy of sciences|"
    r"chinese academy of medical sciences|peking union medical college)\b|"
    r"@[a-z0-9.-]+\.cn\b",
    re.I,
)
US_EU_RE = re.compile(
    r"\b(united states|u\.s\.a\.?|usa|california|massachusetts|new york|texas|"
    r"maryland|pennsylvania|illinois|florida|michigan|north carolina|ohio|"
    r"washington|georgia|virginia|new jersey|connecticut|minnesota|colorado|"
    r"missouri|wisconsin|tennessee|indiana|oregon|arizona|utah|iowa|kansas|"
    r"kentucky|alabama|louisiana|nebraska|boston|bethesda|houston|new haven|"
    r"philadelphia|chicago|baltimore|san francisco|los angeles|stanford|harvard|"
    r"mit\b|yale|princeton|columbia university|cornell|johns hopkins|mayo clinic|"
    r"md anderson|memorial sloan kettering|dana[- ]farber|nih\b|nci\b|"
    r"united kingdom|\buk\b|u\.k\.|england|scotland|wales|northern ireland|"
    r"london|oxford|cambridge|edinburgh|manchester|glasgow|birmingham|bristol|"
    r"liverpool|sheffield|leeds|imperial college|ucl\b|king's college|crick|"
    r"switzerland|zurich|zürich|basel|geneva|lausanne|bern|eth\b|epfl|"
    r"germany|berlin|munich|münchen|heidelberg|frankfurt|hamburg|cologne|köln|"
    r"bonn|freiburg|tübingen|tuebingen|göttingen|goettingen|dresden|leipzig|"
    r"stuttgart|mainz|würzburg|erlangen|dkfz|max planck|charité|charite|"
    r"france|paris|lyon|marseille|toulouse|bordeaux|lille|strasbourg|nice|"
    r"montpellier|inserm|cnrs|gustave roussy|curie|"
    r"italy|milan|milano|rome|roma|turin|torino|bologna|florence|firenze|"
    r"naples|napoli|padua|padova|genoa|pisa|verona|bressanone|"
    r"spain|madrid|barcelona|valencia|seville|sevilla|bilbao|granada|zaragoza|"
    r"netherlands|the netherlands|amsterdam|rotterdam|utrecht|leiden|groningen|"
    r"nijmegen|eindhoven|maastricht|delft|"
    r"belgium|brussels|bruxelles|leuven|ghent|gent|antwerp|liege|liège|"
    r"sweden|stockholm|gothenburg|uppsala|lund|malmö|karolinska|"
    r"denmark|copenhagen|aarhus|odense|"
    r"finland|helsinki|turku|tampere|oulu|"
    r"austria|vienna|wien|graz|innsbruck|salzburg|"
    r"ireland|dublin|cork|galway|"
    r"portugal|lisbon|lisboa|porto|coimbra|"
    r"poland|warsaw|krakow|kraków|wroclaw|gdansk|poznan|"
    r"czech republic|czechia|prague|brno|"
    r"hungary|budapest|szeged|debrecen|"
    r"greece|athens|thessaloniki|"
    r"romania|bucharest|cluj|"
    r"norway|oslo|bergen|trondheim)\b|"
    r"@[a-z0-9.-]+\.(?:edu|gov|ac\.uk|nhs\.uk|de|fr|it|es|nl|be|se|dk|fi|at|ch|ie|pt|pl|cz|hu|gr|ro|no)\b",
    re.I,
)
OTHER_INTL_RE = re.compile(
    r"\b(japan|tokyo|osaka|kyoto|nagoya|fukuoka|sapporo|sendai|riken|"
    r"south korea|republic of korea|korea|seoul|busan|daegu|kaist|snu\b|"
    r"canada|toronto|montreal|vancouver|calgary|ottawa|mcgill|edmonton|quebec|"
    r"australia|sydney|melbourne|brisbane|perth|adelaide|canberra|monash|"
    r"new zealand|auckland|otago|"
    r"singapore|nus\b|ntu\.edu\.sg|"
    r"india|mumbai|delhi|bangalore|bengaluru|hyderabad|chennai|kolkata|pune|"
    r"israel|tel aviv|jerusalem|weizmann|technion|haifa|"
    r"brazil|brasil|sao paulo|rio de janeiro|"
    r"russia|moscow|st\. petersburg|turkey|türkiye|istanbul|ankara|"
    r"iran|tehran|egypt|cairo|saudi arabia|riyadh|mexico|argentina|chile|"
    r"thailand|bangkok|vietnam|malaysia|indonesia|philippines|pakistan)\b|"
    r"@[a-z0-9.-]+\.(?:jp|kr|ca|au|nz|sg|in|il|br|ru|tr|ir|eg|sa|mx|ar|cl|th|vn|my|id|ph|pk)\b",
    re.I,
)


def http_get(url, timeout=16, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:
            if i == retries - 1:
                return None
            time.sleep(0.5 * (2 ** i))
    return None


def epmc_fetch_journal(journal_query, max_results=1200):
    results = []
    seen = set()
    cursor = "*"
    q = f'OPEN_ACCESS:y AND IN_PMC:y AND PUB_YEAR:[2023 TO 2026] AND JOURNAL:"{journal_query}"'
    while len(results) < max_results:
        params = urllib.parse.urlencode({
            "query": q,
            "resultType": "core",
            "pageSize": 200,
            "cursorMark": cursor,
            "format": "json",
        })
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{params}"
        raw = http_get(url, timeout=25, retries=3)
        if not raw:
            break
        data = json.loads(raw.decode("utf-8", errors="ignore"))
        recs = data.get("resultList", {}).get("result", [])
        if not recs:
            break
        for r in recs:
            pmcid = (r.get("pmcid") or "").strip().upper()
            if not pmcid.startswith("PMC") or pmcid in seen:
                continue
            seen.add(pmcid)
            title = (r.get("title") or "").strip()
            if BAD_TITLE_RE.search(title):
                continue
            ptypes = [str(p).strip().lower() for p in (r.get("pubTypeList", {}).get("pubType") or [])]
            if any(p in NON_RESEARCH_TYPES for p in ptypes):
                continue
            if "review" in ptypes or "editorial" in ptypes:
                continue
            # Light prefilter using author affiliation string to reduce wasted S3 hits
            aff_str = (r.get("affiliation") or "")
            auths = r.get("authorList", {}).get("author", []) or []
            if not aff_str and auths:
                aff_str = " | ".join(
                    a.get("authorAffiliationDetailsList", {}).get("authorAffiliation", [{}])[0].get("affiliation", "")
                    for a in auths[-2:]
                    if isinstance(a, dict)
                )
            results.append({
                "pmcid": pmcid,
                "pmid": str(r.get("pmid") or "").strip(),
                "doi": (r.get("doi") or "").strip().lower(),
                "pub_year": str(r.get("pubYear") or "").strip(),
                "journal": journal_query,
                "title": title,
                "epmc_aff_hint": aff_str[:600],
            })
        next_cursor = data.get("nextCursorMark")
        if not next_cursor or next_cursor == cursor:
            break
        cursor = next_cursor
    return results


def quick_hint_region(aff_hint):
    if not aff_hint:
        return "UNKNOWN"
    has_cn = bool(CN_MAINLAND_RE.search(aff_hint))
    has_hktw = bool(HK_TW_MO_RE.search(aff_hint))
    has_useu = bool(US_EU_RE.search(aff_hint))
    has_other = bool(OTHER_INTL_RE.search(aff_hint))
    if has_cn and not has_useu and not has_hktw and not has_other:
        return "CN_HINT"
    if has_useu and not has_cn and not has_hktw and not has_other:
        return "USEU_HINT"
    return "OTHER"


def s3_list_pmcid(pmcid):
    u = f"{S3_BUCKET}/?list-type=2&prefix={pmcid}."
    raw = http_get(u, timeout=14, retries=2)
    if not raw:
        return []
    try:
        root = ET.fromstring(raw)
        items = []
        for c in root.findall("s3:Contents", S3_NS):
            k = c.find("s3:Key", S3_NS).text
            sz = int(c.find("s3:Size", S3_NS).text)
            items.append((k, sz))
        if not items:
            return []
        by_ver = defaultdict(list)
        for k, sz in items:
            m = re.match(rf"^{pmcid}\.(\d+)/", k)
            ver = int(m.group(1)) if m else 1
            by_ver[ver].append((k, sz))
        best_v = max(by_ver.keys())
        return by_ver[best_v]
    except Exception:
        return []


def dedup_s3_image_keys(items):
    imgs = []
    seen = set()
    for k, sz in sorted(items, key=lambda x: -x[1]):
        kl = k.lower()
        if not kl.endswith((".jpg", ".jpeg", ".png")):
            continue
        if sz < 15000:
            continue
        fn = Path(k).name
        if re.search(r"(_thumb|_small|_icon|logo|badge|graphical|ga\.|toc)", fn.lower()):
            continue
        stem = re.sub(r"([._-]v\d+|_thumb|_small)$", "", Path(fn).stem.lower())
        if stem in seen:
            continue
        seen.add(stem)
        imgs.append((k, sz))
    imgs.sort(key=lambda x: Path(x[0]).name)
    return imgs


def classify_jats_region(xml_bytes):
    """Returns (region, method, corresp_texts, captions_dict, is_research_ok)."""
    try:
        root = ET.fromstring(xml_bytes)
    except Exception:
        return "EXCLUDE_XML_ERR", "xml_err", [], {}, False

    art_type = (root.attrib.get("article-type") or "").lower()
    if art_type and art_type not in ("research-article", "article", "brief-report", "short-communication", "report"):
        return f"EXCLUDE_TYPE_{art_type}", "art_type", [], {}, False

    # Map aff id -> text
    aff_map = {}
    all_affs = []
    for aff in root.findall(".//aff"):
        aid = aff.attrib.get("id", "")
        txt = " ".join("".join(aff.itertext()).split())
        if aid:
            aff_map[aid] = txt
        if txt:
            all_affs.append(txt)

    # Identify corresponding authors' affiliations
    corresp_texts = []
    corresp_aff_ids = set()
    authors = root.findall(".//contrib[@contrib-type='author']")
    method = "corresp_tag"
    for a in authors:
        is_c = (a.attrib.get("corresp") == "yes") or (a.find("xref[@ref-type='corresp']") is not None)
        if is_c:
            for xr in a.findall("xref[@ref-type='aff']"):
                rid = xr.attrib.get("rid", "")
                for r in rid.split():
                    if r in aff_map:
                        corresp_aff_ids.add(r)
            for af in a.findall(".//aff"):
                corresp_texts.append(" ".join("".join(af.itertext()).split()))
    for cid in sorted(corresp_aff_ids):
        corresp_texts.append(aff_map[cid])

    # Also inspect <corresp> tags directly (for emails/institutions)
    corresp_els = [" ".join("".join(el.itertext()).split()) for el in root.findall(".//corresp")]
    corresp_texts.extend(corresp_els)

    if not corresp_texts and authors:
        method = "last_author_fallback"
        last_a = authors[-1]
        for xr in last_a.findall("xref[@ref-type='aff']"):
            for r in xr.attrib.get("rid", "").split():
                if r in aff_map:
                    corresp_texts.append(aff_map[r])
        for af in last_a.findall(".//aff"):
            corresp_texts.append(" ".join("".join(af.itertext()).split()))

    if not corresp_texts:
        return "EXCLUDE_NO_CORRESP_AFF", "none", [], {}, False

    blob = " | ".join(corresp_texts)
    has_cn = bool(CN_MAINLAND_RE.search(blob))
    has_hktw = bool(HK_TW_MO_RE.search(blob))
    has_useu = bool(US_EU_RE.search(blob))
    has_other = bool(OTHER_INTL_RE.search(blob))

    if has_cn and has_useu:
        region = "EXCLUDE_MULTI_CN_USEU"
    elif has_hktw:
        region = "EXCLUDE_HK_TW_MO"
    elif has_cn and not has_useu and not has_other:
        region = "Mainland China"
    elif has_useu and not has_cn and not has_other:
        region = "US/EU"
    else:
        region = "EXCLUDE_OTHER_OR_MIXED"

    caps = {}
    for fig in root.findall(".//fig"):
        fid = fig.attrib.get("id", "")
        lbl = "".join(fig.find("label").itertext()).strip() if fig.find("label") is not None else fid
        cap_el = fig.find("caption")
        cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
        for gr in fig.findall(".//graphic"):
            for k, v in gr.attrib.items():
                if k.endswith("href") and v:
                    caps[Path(v).stem.lower()] = {
                        "fig_id": fid or lbl,
                        "fig_label": lbl,
                        "caption": cap[:900],
                    }

    return region, method, corresp_texts, caps, True


def check_and_harvest_candidate(cand, need_region=None):
    pmcid = cand["pmcid"]
    s3_items = s3_list_pmcid(pmcid)
    if not s3_items:
        return None, "no_s3"
    img_keys = dedup_s3_image_keys(s3_items)
    pdf_keys = [k for k, sz in s3_items if k.lower().endswith(".pdf") and sz > 50000]
    if len(img_keys) < 3 and not pdf_keys:
        return None, "few_figs_no_pdf"

    xml_keys = [k for k, _ in s3_items if k.lower().endswith(".xml")]
    xml_bytes = None
    if xml_keys:
        xml_bytes = http_get(f"{S3_BUCKET}/{xml_keys[0]}", timeout=18, retries=2)
    if not xml_bytes:
        xml_bytes = http_get(
            f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
            timeout=18, retries=2
        )
    if not xml_bytes or len(xml_bytes) < 1500:
        return None, "no_xml"

    region, method, corresp_texts, caps, research_ok = classify_jats_region(xml_bytes)
    if not research_ok or region not in ("Mainland China", "US/EU"):
        return None, region
    if need_region and region != need_region:
        return None, f"wrong_region_{region}"

    # Download high-res figures from S3 (preferred)
    pdir = PAPERS_STAGE / pmcid
    pdir.mkdir(parents=True, exist_ok=True)
    xml_path = XML_STAGE / f"{pmcid}.xml"
    xml_path.write_bytes(xml_bytes)

    figs = []
    if len(img_keys) >= 3:
        for idx, (k, sz) in enumerate(img_keys[:18]):
            fname = Path(k).name
            out_p = pdir / fname
            if not out_p.exists() or out_p.stat().st_size < 5000:
                data = http_get(f"{S3_BUCKET}/{k}", timeout=20, retries=2)
                if data and len(data) >= 5000:
                    out_p.write_bytes(data)
            if not out_p.exists():
                continue
            try:
                with Image.open(out_p) as im:
                    w, h = im.size
                if w < 180 or h < 180:
                    out_p.unlink(missing_ok=True)
                    continue
                stem = re.sub(r"([._-]v\d+|_thumb|_small)$", "", Path(fname).stem.lower())
                cinfo = caps.get(stem, {})
                figs.append({
                    "filename": fname,
                    "width": w,
                    "height": h,
                    "bytes": out_p.stat().st_size,
                    "fig_id": cinfo.get("fig_id", f"IMG_{idx+1}"),
                    "fig_label": cinfo.get("fig_label", f"Fig {idx+1}"),
                    "caption": cinfo.get("caption", ""),
                    "source": "s3_graphic",
                })
            except Exception:
                out_p.unlink(missing_ok=True)

    # Fallback: extract embedded images from S3 native PDF
    if len(figs) < 3 and pdf_keys:
        pdf_bytes = http_get(f"{S3_BUCKET}/{pdf_keys[0]}", timeout=30, retries=2)
        if pdf_bytes and len(pdf_bytes) > 50000:
            try:
                doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                seen_xref = set()
                for pno in range(len(doc)):
                    page = doc[pno]
                    for idx, info in enumerate(page.get_images(full=True)):
                        xref = info[0]
                        if xref in seen_xref:
                            continue
                        seen_xref.add(xref)
                        w, h = info[2], info[3]
                        if w < 300 or h < 220:
                            continue
                        pi = doc.extract_image(xref)
                        if not pi or len(pi.get("image", b"")) < 20000:
                            continue
                        ext = pi.get("ext", "png").lower()
                        if ext not in ("png", "jpg", "jpeg"):
                            ext = "png"
                        fname = f"pdf_p{pno+1:02d}_x{xref}.{ext}"
                        out_p = pdir / fname
                        out_p.write_bytes(pi["image"])
                        figs.append({
                            "filename": fname,
                            "width": w,
                            "height": h,
                            "bytes": len(pi["image"]),
                            "fig_id": f"PDF_P{pno+1:02d}_{idx+1}",
                            "fig_label": f"PDF p.{pno+1} img {idx+1}",
                            "caption": f"Embedded image from PDF page {pno+1} ({w}x{h}px)",
                            "source": "s3_pdf_embed",
                        })
                doc.close()
            except Exception:
                pass

    if len(figs) < 3:
        shutil.rmtree(pdir, ignore_errors=True)
        return None, "downloaded_lt3_figs"

    rec = {
        "pmcid": pmcid,
        "pmid": cand["pmid"],
        "doi": cand["doi"],
        "pub_year": cand["pub_year"],
        "journal_label": cand["journal_label"],
        "journal_query": cand["journal"],
        "title": cand["title"],
        "region": region,
        "corresp_method": method,
        "corresp_affs": corresp_texts[:4],
        "has_s3_pdf": bool(pdf_keys),
        "s3_pdf_key": pdf_keys[0] if pdf_keys else "",
        "n_figs": len(figs),
        "figs": figs,
    }
    return rec, "OK"


def main():
    t0 = time.time()
    rng = random.Random(SEED)
    all_selected = []
    stats = {"seed": SEED, "journals": {}}

    for jlabel, jquery, quota in JOURNAL_QUOTAS:
        print(f"\n=== [{jlabel}] Fetching PMC OA 2023-2026 candidates (target {quota} CN + {quota} US/EU) ===", flush=True)
        cands = epmc_fetch_journal(jquery, max_results=1400)
        for c in cands:
            c["journal_label"] = jlabel
            c["hint"] = quick_hint_region(c.get("epmc_aff_hint", ""))
        rng.shuffle(cands)
        cn_pool = [c for c in cands if c["hint"] == "CN_HINT"] + [c for c in cands if c["hint"] in ("UNKNOWN", "OTHER")]
        useu_pool = [c for c in cands if c["hint"] == "USEU_HINT"] + [c for c in cands if c["hint"] in ("UNKNOWN", "OTHER")]
        # Dedup while preserving hint-first order
        def _uniq(lst):
            out, s = [], set()
            for x in lst:
                if x["pmcid"] not in s:
                    s.add(x["pmcid"])
                    out.append(x)
            return out
        cn_pool = _uniq(cn_pool)
        useu_pool = _uniq(useu_pool)
        print(f"  Candidates={len(cands)} | hint_CN={sum(c['hint']=='CN_HINT' for c in cands)} | hint_USEU={sum(c['hint']=='USEU_HINT' for c in cands)}", flush=True)

        picked_cn, picked_useu = [], []
        reasons = Counter()
        seen_pmcid = set()

        def fill_arm(pool, target_region, target_n):
            picked = []
            idx = 0
            while len(picked) < target_n and idx < len(pool):
                batch = []
                while len(batch) < 12 and idx < len(pool):
                    cand = pool[idx]
                    idx += 1
                    if cand["pmcid"] in seen_pmcid:
                        continue
                    seen_pmcid.add(cand["pmcid"])
                    batch.append(cand)
                if not batch:
                    break
                with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
                    futs = [ex.submit(check_and_harvest_candidate, c, target_region) for c in batch]
                    for fut in as_completed(futs):
                        rec, rsn = fut.result()
                        reasons[f"{target_region}:{rsn}"] += 1
                        if rec and len(picked) < target_n:
                            picked.append(rec)
                        elif rec:
                            # overflow: discard staged dir cleanly
                            shutil.rmtree(PAPERS_STAGE / rec["pmcid"], ignore_errors=True)
                print(f"    [{jlabel} | {target_region}] {len(picked)}/{target_n} (scanned {idx}/{len(pool)})", flush=True)
            return picked

        picked_cn = fill_arm(cn_pool, "Mainland China", quota)
        picked_useu = fill_arm(useu_pool, "US/EU", quota)
        matched_n = min(len(picked_cn), len(picked_useu))
        if len(picked_cn) > matched_n:
            for extra in picked_cn[matched_n:]:
                shutil.rmtree(PAPERS_STAGE / extra["pmcid"], ignore_errors=True)
            picked_cn = picked_cn[:matched_n]
        if len(picked_useu) > matched_n:
            for extra in picked_useu[matched_n:]:
                shutil.rmtree(PAPERS_STAGE / extra["pmcid"], ignore_errors=True)
            picked_useu = picked_useu[:matched_n]

        all_selected.extend(picked_cn)
        all_selected.extend(picked_useu)
        stats["journals"][jlabel] = {
            "target_per_arm": quota,
            "epmc_candidates": len(cands),
            "picked_cn": len(picked_cn),
            "picked_useu": len(picked_useu),
            "reasons": dict(reasons),
        }

    # Strict blinding: shuffle all selected papers with fixed seed -> opaque M30-001..M30-NNN
    rng.shuffle(all_selected)
    region_key = {}
    blind_manifest = []
    if PAPERS_BLIND.exists():
        shutil.rmtree(PAPERS_BLIND)
    PAPERS_BLIND.mkdir(parents=True, exist_ok=True)

    for i, rec in enumerate(all_selected, 1):
        bid = f"M30-{i:03d}"
        src = PAPERS_STAGE / rec["pmcid"]
        dst = PAPERS_BLIND / bid
        if src.exists():
            shutil.move(str(src), str(dst))
        # Build blind figure entries (NO region, NO title, NO journal, NO authors, NO PMCID)
        b_figs = []
        for f in rec["figs"]:
            b_figs.append({
                "filename": f["filename"],
                "image_path": str(dst / f["filename"]),
                "width": f["width"],
                "height": f["height"],
                "bytes": f["bytes"],
                "fig_id": f["fig_id"],
                "fig_label": f["fig_label"],
                "caption": f["caption"],
            })
        blind_manifest.append({
            "blind_id": bid,
            "n_figs": len(b_figs),
            "figs": b_figs,
        })
        region_key[bid] = {
            "blind_id": bid,
            "pmcid": rec["pmcid"],
            "pmid": rec["pmid"],
            "doi": rec["doi"],
            "pub_year": rec["pub_year"],
            "journal_label": rec["journal_label"],
            "title": rec["title"],
            "region": rec["region"],
            "corresp_method": rec["corresp_method"],
            "corresp_affs": rec["corresp_affs"],
            "has_s3_pdf": rec["has_s3_pdf"],
            "s3_pdf_key": rec["s3_pdf_key"],
            "n_figs": rec["n_figs"],
        }

    # Save key and blind manifest separately
    (BASE / "manifest_region_key.json").write_text(json.dumps(region_key, indent=2, ensure_ascii=False), encoding="utf-8")
    (BASE / "blind_manifest.json").write_text(json.dumps(blind_manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    stats["total_papers"] = len(blind_manifest)
    stats["total_cn"] = sum(1 for v in region_key.values() if v["region"] == "Mainland China")
    stats["total_useu"] = sum(1 for v in region_key.values() if v["region"] == "US/EU")
    stats["total_figs"] = sum(x["n_figs"] for x in blind_manifest)
    stats["elapsed_sec"] = round(time.time() - t0, 1)
    (BASE / "sampling_stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")

    print("\n=== M30 DISCOVERY & BLINDING COMPLETE ===")
    print(json.dumps({
        "total_papers": stats["total_papers"],
        "total_cn": stats["total_cn"],
        "total_useu": stats["total_useu"],
        "total_figs": stats["total_figs"],
        "elapsed_sec": stats["elapsed_sec"],
        "per_journal": {j: (d["picked_cn"], d["picked_useu"]) for j, d in stats["journals"].items()},
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()
