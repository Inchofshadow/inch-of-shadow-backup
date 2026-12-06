# 🎸 Studio · Thomann straps marketplace (2026-12-02)

## State
- Data: `music-tools/thomann-straps/straps.json` (read 2026-12-02 from thomann.de/de, EUR)
- Page: `music-tools/thomann-straps/index.html`, private artifact https://claude.ai/artifact/Wkek7GpwUjJFhyDZknrR6Q
- Photos: `images/<id>.jpg` (Thomann full-size, max 1400 px) packed by `pack.py` into `grid/` (300 px sheets) + `zoom/` (30 photos per JSON); an artifact version holds max 511 files
- Tap a photo = zoom view (tap again 2.5x, arrows/swipe for next). V ticks live in the page db, collection `ticks`, doc id = Thomann article number, body {v, brand, name, price_eur, url, at}; read with ArtifactData list
- Scripts: `scrape.py` (category pages: Leder, Nylon, XXL, Vegan, sonstige; 20 s between pages) → `finish.py` (drops mandolin/ukulele/banjo, adds material_group) → `photos.py` → `pack.py`

## Facts
- robots.txt allows category pages with `?ls=&pg=`; `?filter=` and `/intl/` are disallowed. AGB has no scraping clause.
- Thomann sent a 429 after ~12 quick requests; 20 s/page ran clean.
- Thomann has no electric-only strap category: straps are shared electric/acoustic.
- Product data sits in the page JSON (`articleListsSettings.articles`); rating is out of 10 (we store /2).

## Ticket updates (for ⚙️ System)
- None. A refresh or price tracking would be a new ticket and needs Amir's yes first.

## Outcome (2026-12-02/03)
- Amir picked the Harley Benton Pyramid 1 Rivet Leather Strap (Thomann 508902, EUR 39) for the Fender Am Pro Jazzmaster RW OW. He says "done" (he handles the order himself).
- Return: 30-day money-back, free inside Germany, original packaging, no signs of use.
- Open, only if he asks: strap locks.
