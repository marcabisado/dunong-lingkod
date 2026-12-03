# Dunong Lingkod

Free tools for churches and ministries, live at https://lingkod.dunong.org

## Certificate Maker

All certificate pages are generated from one template:

- `tools/template.html` holds the app.
- `tools/build.py` holds each certificate type (wording, verses, colors, page text).

After changing either file, run `python3 tools/build.py` from this folder. It rewrites every page under `certificate/` and `sitemap.xml`.
