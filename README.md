# Dunong Lingkod

Free tools for churches and ministries, live at https://lingkod.dunong.org

## Certificate Maker

All certificate pages are generated from one template:

- `tools/template.html` holds the app.
- `tools/build.py` holds each certificate type (wording, verses, colors, page text).

After changing either file, run `python3 tools/build.py` from this folder. It rewrites every page under `certificate/` and `sitemap.xml`.

## Dunong sites strip

The "Bahagi ng Dunong" block just before `</body>` (between `<!-- dunong-family -->` comments) links Balitang Panalo, Dunong Basa and Dunong Lingkod. The same block is on all three sites; change it in all three repos together. Here it lives in `tools/template.html` (and `index.html`), so rerun `python3 tools/build.py` after editing.
