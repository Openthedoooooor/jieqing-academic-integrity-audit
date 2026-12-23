import os, zipfile, subprocess
raw = os.path.expanduser("~/adv16_non_nature_excel_pdfvec/raw")
for d in sorted(os.listdir(raw)):
    if d.startswith(("26_", "27_", "30_")):
        p = os.path.join(raw, d)
        for fn in sorted(os.listdir(p)):
            if fn.lower().endswith(".zip"):
                sub = os.path.join(p, "x_" + fn[:-4])
                os.makedirs(sub, exist_ok=True)
                try:
                    with zipfile.ZipFile(os.path.join(p, fn)) as z:
                        for m in z.namelist():
                            if m.lower().endswith((".xlsx", ".xls")) and "__MACOSX" not in m:
                                dest = os.path.join(sub, os.path.basename(m))
                                if not os.path.exists(dest):
                                    open(dest, "wb").write(z.read(m))
                except Exception as e:
                    print("ERR", fn, e, flush=True)
        n = sum(1 for r, _, fs in os.walk(p) for f in fs if f.lower().endswith((".xlsx", ".xls")))
        print(d, "xlsx_total=", n, flush=True)

subprocess.run(["python3", os.path.expanduser("~/adv16_non_nature_excel_pdfvec/adv16_r1_deep_audit.py")], check=True)
