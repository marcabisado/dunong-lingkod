# Dunong Bible proxy

A small Cloudflare Worker that lets Sermon Verse Slides show NKJV, NASB and
Magandang Balita Biblia (MBB) from API.Bible without putting the API key in the
website code.

## Setup (once)

1. **API.Bible**: sign up at https://api.bible (free Starter plan, non-commercial).
   Create an app and pick the 3 licensed Bibles: NKJV, NASB and Magandang Balita
   Biblia. Copy the app's **API key**.
2. **Cloudflare**: sign up at https://dash.cloudflare.com (free).
   Workers & Pages › Create › Create Worker › name it `dunong-bible` › Deploy ›
   Edit code › replace everything with `worker.js` from this folder › Deploy.
3. In the Worker: Settings › Variables and Secrets › Add › type **Secret**,
   name `API_BIBLE_KEY`, value = the API key › Deploy.
4. Open `https://dunong-bible.<your-subdomain>.workers.dev/versions`. It should list
   the versions the key can use. `/available` lists every Bible the key can reach
   (names and IDs) if one is missing.
5. Put that address in `BIBLE_API` near the top of the script in
   `sermon-slides/index.html` (no slash at the end).

## Notes

What the page does to follow the API.Bible Terms and Conditions:
- **No copies (section 12):** slides with NKJV, NASB or MBB can be shown (Present, TV screen)
  but the PowerPoint and PDF downloads are turned off for them, and their text can't be
  copied from the list in step 2.
- **Copyright (section 7):** each slide shows the version's abbreviation from API.Bible's
  metadata, the last slide shows the copyright line and credits API.Bible, and the page links
  to `/sermon-slides/copyright/` (name, notice and publisher's website for each version).
- **FUMS (sections 3 and 14):** views are reported with API.Bible's script.
- **Recency and removal (sections 10, 11):** browsers drop stored text after 29 days, and drop
  a version's text as soon as the proxy stops listing it.
- **Key security (section 12):** the key stays in the Worker; passages are only served to
  Dunong pages. `/versions` and `/available` (no Scripture) also open directly for setup.
- **NKJV (section 9.10):** free only while the app is non-commercial and under 5,000
  monthly users; above that it needs a commercial NKJV license or must be removed.
- Keep the app's details (non-commercial, number of users) current in the API.Bible
  dashboard (section 17).


- Only pages on `https://agapay.dunong.org` and `https://slides.dunong.org` may use it
  (change `ALLOWED_ORIGINS` to add more).
- Passages are cached for 7 days at Cloudflare and up to 29 days in each browser
  (API.Bible asks that cached text be refreshed at least every 30 days), which keeps
  use well under the Starter plan's 5,000 calls a month.
- The page reports views with API.Bible's FUMS script, as API.Bible requires for web apps,
  and shows each version's copyright line (from API.Bible) on the last slide.
- The Starter plan is for non-commercial use only: no ads, fees or upsells. If ads are
  ever added to Agapay, move the slide maker to its own ad-free address first.
- If API.Bible picks the wrong edition (for example MBB with Deuterocanon), set a
  variable `BIBLES` to JSON like `{"mbb":"<bibleId from /available>"}`.
