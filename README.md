# CV — Seyid Arda Zeybek

Full stack developer working on LLM systems (TypeScript, Node.js, React, PostgreSQL, Python).

- **English PDF:** [Seyid-Arda-Zeybek-CV-EN.pdf](Seyid-Arda-Zeybek-CV-EN.pdf)
- **Turkish PDF:** [Seyid-Arda-Zeybek-CV-TR.pdf](Seyid-Arda-Zeybek-CV-TR.pdf)

The CV is written as HTML (`index.html` in English, `index-tr.html` in Turkish) and rendered to an A4 PDF that is always exactly 2 pages.

## Build

Requirements: Python, Google Chrome, `pip install playwright pypdf`.

```bash
python cvbuild.py .            # measure page heights only (Turkish first)
python cvbuild.py . --pdf .    # write the PDFs; exits 1 if a PDF is not 2 pages
python lines.py index-tr.html  # line count per bullet and how full each last line is
```

## Folder layout

```
index.html        English CV
index-tr.html     Turkish CV
cvbuild.py        HTML -> PDF build with a 2-page check
lines.py          bullet line-fill report
*.pdf             generated CVs
```

## Pitfalls

- Page overflow → the real limit is about 1056 px, not the computed 1062, and Turkish runs longer → measure Turkish first and trust the PDF page count.
- Cheapest way to win back a line → shorten a bullet whose last line is under 25% full (see `lines.py`).
- Build hangs → `networkidle` waits on the font CDN → use `domcontentloaded` plus `document.fonts.check` (the scripts already do).
- Turkish words split in PDF text → use static, non-subset Inter instead of the variable font.
- Garbage characters in PDF text → keep `font-feature-settings: "calt" 0` and write a straight `'` instead of `&rsquo;`.
