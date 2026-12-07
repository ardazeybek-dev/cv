# CV

`index.html` (EN) ve `index-tr.html` (TR) → A4 PDF, tam 2 sayfa. 1. sayfa: Özet + Deneyim (Qalentis); 2. sayfa: Projeler, Yetkinlikler, Eğitim.

## Derleme

Gerekenler: Python, Google Chrome, `pip install playwright pypdf`.

```bash
cd projeler/cv
python cvbuild.py .                  # yalnız ölç (önce TR)
python cvbuild.py . --pdf .          # PDF üret; 2 sayfa değilse hata verir (exit 1)
python lines.py index-tr.html        # madde başına satır sayısı ve son satır doluluğu
```

## Tuzaklar

- Sayfa taşması → gerçek eşik ~1056 px (hesaplanan 1062 değil), TR daha uzun → önce TR'yi ölç, PDF sayfa sayısına güven.
- Taşmayı kapatmanın en ucuz yolu → `lines.py`'de son satırı %25'in altında kalan maddeyi birkaç kelime kısaltmak (madde silmeden bir satır kazanılır).
- Derleme asılı kalıyor → `networkidle` font CDN'ini bekliyor → `domcontentloaded` + `document.fonts.check` kullan (betikler öyle).
- Değişken font veya latin/latin-ext alt kümeleri PDF metninde Türkçe kelimeleri böler → statik, alt kümesiz Inter kullan.
- Inter'in `calt` alternatifleri PDF metninde çöp karaktere dönüşür → `font-feature-settings: "calt" 0` kalmalı; kıvrık kesme (`&rsquo;`) da PDF metninde `ʼ` (U+02BC) olur → düz `'` yaz.
