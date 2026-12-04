# Dunong Lingkod

Free tools for churches and ministries, live at https://lingkod.dunong.org

## Certificate Maker

All certificate pages are generated from one template:

- `tools/template.html` holds the app.
- `tools/build.py` holds each certificate type (wording, verses, colors, page text).

After changing either file, run `python3 tools/build.py` from this folder. It rewrites every page under `certificate/` and `sitemap.xml`.

## Raffle Draw

`raffle/index.html` is one hand-written page (no build step for its content). It holds the app, its SEO text and the Dunong sites strip. `tools/build.py` only fills its footer and analytics markers and lists it in `sitemap.xml`, so still run the build after changing site settings.

TV screen: the "TV screen" button opens the same page with `#tv` in a second window. The two windows talk through a BroadcastChannel (`raffle-draw-sync`): the control window picks each winner and sends it, the TV window only shows it and plays the sounds.

## Guides

`guides/` holds hand-written Taglish guide pages (`church-christmas-raffle/`, `certificate-wording/`) and an index. Edit the HTML directly. `tools/build.py` fills their footer and analytics markers and lists them in `sitemap.xml`. The footer on every page links to `/guides/`.

## Dunong sites strip

The "Bahagi ng Dunong" block just before `</body>` (between `<!-- dunong-family -->` comments) links Balitang Panalo, Dunong Basa and Dunong Lingkod. The same block is on all three sites; change it in all three repos together. Here it lives in `tools/template.html`, `index.html` and `raffle/index.html`, so rerun `python3 tools/build.py` after editing.

## Site settings

At the top of `tools/build.py`:
- `FEEDBACK_URL`: link for "Send feedback" (empty hides it)
- `ANALYTICS_TOKEN`: Cloudflare Web Analytics token (empty adds no analytics)

Run `python3 tools/build.py` after changing them. The privacy page is built from `tools/parts/privacy.html`.

## License

Free to use, copy, host and embed, as long as the visible "Made by Dunong" credit stays and the tools are not sold. See `LICENSE`.

## Tab icon

`icon-full.svg` is the source (gold #e3c786 square, dark-brown open-palm hand outline with palm lines); `favicon.svg` is the simpler tab version (thicker lines, no palm lines). `favicon.ico`, `apple-touch-icon.png` (180), `icon-192.png` and `icon-512.png` are made from it. The `<link rel="icon">` tags are in `tools/template.html`, `tools/parts/privacy.html` and each hand-written page; add them to any new page.
