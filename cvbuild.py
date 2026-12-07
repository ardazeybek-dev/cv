"""Measure CV pages (print emulation) and optionally build PDFs.
usage: python cvbuild.py <cv_dir> [--pdf <out_dir>]"""
import sys, pathlib, re
from playwright.sync_api import sync_playwright

def to_path(arg):
    """Accept relative paths and Git Bash style /c/... paths."""
    m = re.match(r"^/([a-zA-Z])(/.*)?$", arg)
    if m:
        arg = f"{m.group(1)}:{m.group(2) or '/'}"
    return pathlib.Path(arg).resolve()

if len(sys.argv) < 2:
    sys.exit(__doc__)
cv = to_path(sys.argv[1])
out = to_path(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[2] == "--pdf" else None
bad = []
files = {"TR": ("index-tr.html", "Seyid-Arda-Zeybek-CV-TR.pdf"), "EN": ("index.html", "Seyid-Arda-Zeybek-CV-EN.pdf")}
BUDGET = (297 - 16) * 96 / 25.4  # @page 8mm top/bottom

JS = """() => {
  const page = document.querySelector('.cv-page').getBoundingClientRect();
  const br = document.querySelector('.page-break').getBoundingClientRect();
  return {p1: br.top - page.top, p2: page.bottom - br.top};
}"""

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 688, "height": 1000})
    for lang, (html, pdf) in files.items():
        pg.goto((cv / html).as_uri(), wait_until="domcontentloaded")
        pg.emulate_media(media="print")
        pg.wait_for_load_state("domcontentloaded"); pg.wait_for_function("document.fonts.check('700 12px Inter') && document.fonts.check('12px Inter')", timeout=20000)
        pg.evaluate("document.fonts.ready")
        m = pg.evaluate(JS)
        line = f"{lang}: page1={m['p1']:.0f}px page2={m['p2']:.0f}px budget~{BUDGET:.0f} (real ~1056)"
        if out:
            dst = out / pdf
            pg.pdf(path=str(dst), prefer_css_page_size=True, print_background=True)
            from pypdf import PdfReader
            r = PdfReader(str(dst))
            line += f" | PDF pages={len(r.pages)}"
            if len(r.pages) != 2:
                bad.append(lang)
        print(line)
    b.close()
if bad:
    sys.exit(f"ERROR: {', '.join(bad)} PDF is not 2 pages")
