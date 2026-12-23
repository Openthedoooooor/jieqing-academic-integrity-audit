import urllib.request, re

H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}

def check(name, url):
    print(f"=== {name}: {url} ===")
    try:
        req = urllib.request.Request(url, headers=H)
        with urllib.request.urlopen(req, timeout=20) as r:
            d = r.read()
            print(f"  HTTP {r.status} len={len(d)} head={d[:12]!r} final={r.geturl()[:90]}")
            if d[:1] == b"<" and len(d) < 500000:
                txt = d.decode("utf-8", errors="ignore")
                hits = sorted(set(re.findall(r'https?://[^"\'\s>]+\.(?:xlsx|xls|zip)', txt, re.I)))
                print("  xlsx/zip links:", hits[:6])
                s_hits = sorted(set(re.findall(r'href="([^"]*supplementary[^"]*)"', txt, re.I)))
                print("  supp hrefs:", s_hits[:6])
    except Exception as e:
        print(f"  ERR: {e}")

check("PLOS_article", "https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3002961")
check("PLOS_direct1", "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.3002961.s010")
check("PLOS_direct2", "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=info:doi/10.1371/journal.pbio.3002961.s010")
check("JCI_article", "https://www.jci.org/articles/view/188246")
check("JCI_sd", "https://www.jci.org/articles/view/188246/sd/1")
check("EMBO_2023", "https://www.embopress.org/doi/10.15252/emmm.202317601")
check("PMC_OA_list", "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC11790156")
check("EPMC_core_188246", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12352892/fullTextXML")
