import importlib
for pkg in ["openpyxl", "numpy", "scipy", "fitz", "PIL", "xlrd", "requests", "bs4", "lxml"]:
    try:
        m = importlib.import_module(pkg)
        print(f"{pkg}: OK ({getattr(m, '__version__', '?')})")
    except Exception as e:
        print(f"{pkg}: MISSING ({e})")
