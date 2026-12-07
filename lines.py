import sys, pathlib, re
sys.stdout.reconfigure(encoding="utf-8")
from playwright.sync_api import sync_playwright
def to_path(arg):
    """Accept relative paths and Git Bash style /c/... paths."""
    m = re.match(r"^/([a-zA-Z])(/.*)?$", arg)
    if m:
        arg = f"{m.group(1)}:{m.group(2) or '/'}"
    return pathlib.Path(arg).resolve()
if len(sys.argv) < 2:
    sys.exit("usage: python lines.py <cv.html>")
JS = r"""() => { const out=[]; const pb=document.querySelector('.page-break');
 const items=[...document.querySelectorAll('li, dd, .item-title, .summary-text')];
 for (const e of items){ const r=document.createRange(); r.selectNodeContents(e); const rects=[...r.getClientRects()];
  const tops=[...new Set(rects.map(x=>Math.round(x.top)))]; const lastTop=Math.max(...tops);
  const lastRight=Math.max(...rects.filter(x=>Math.round(x.top)===lastTop).map(x=>x.right)); const box=e.getBoundingClientRect();
  const p2 = (pb.compareDocumentPosition(e) & 4) || pb.contains(e) ? 'P2' : 'P1';
  out.push(`${p2} ${tops.length}L last=${Math.round(100*(lastRight-box.left)/box.width)}% | ${e.textContent.trim().replace(/\s+/g,' ').slice(0,55)}`);} return out.join('\n'); }"""
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome"); pg=b.new_page(viewport={"width":688,"height":1000})
    pg.goto(to_path(sys.argv[1]).as_uri()); pg.emulate_media(media="print"); pg.wait_for_load_state("domcontentloaded"); pg.wait_for_function("document.fonts.check('700 12px Inter') && document.fonts.check('12px Inter')", timeout=20000); pg.evaluate("document.fonts.ready")
    print(pg.evaluate(JS)); b.close()
