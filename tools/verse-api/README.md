# Memory Verse Maker: verse lookup server (Cloudflare Worker)

`worker.js` lets the Memory Verse Maker (`/memory-verse/`) fill in a verse from the licensed Bibles on the owner's API.Bible account (NKJV, NIV, NLT). It keeps the API.Bible key out of the public page. The Memory Verse Maker works without it: the seven built-in Bibles and "Other (paste)" need no server, and the three licensed versions only show in the list once this worker answers.

## Set it up once (Cloudflare dashboard, about 10 minutes)

1. Log in to dash.cloudflare.com with the account that has dunong.org.
2. **Make the worker.** Compute (Workers) › Workers & Pages › Create › Start with Hello World. Name it `verse-api` and Deploy.
3. **Paste the code.** Open the worker › Edit code. Delete everything, paste all of `worker.js`, and Deploy.
4. **Give it the key.** Worker › Settings › Variables and Secrets › Add › Type: **Secret**, Name `API_BIBLE_KEY`, Value: the API key from the API.Bible dashboard (app "Memory Verse Generator"). Deploy. Never put the key in this repo or in a page.
5. **Give it the address.** Worker › Settings › Domains & Routes › Add › Custom domain › `verse-api.dunong.org`.
6. **Check it.** Open https://verse-api.dunong.org/ in a browser. It should show `{"ok":true,"app":"Dunong Memory Verse","versions":["nkjv","niv","nlt"]}`. A version missing from the list means the key cannot read it, or the worker could not find it by name: add a Text variable `BIBLE_NKJV` (or `BIBLE_NIV`, `BIBLE_NLT`) with that Bible's ID from the API.Bible dashboard.

That address is set in `memory-verse/index.html` (`VERSE_API`).

## Rules that come with the API.Bible licence

- The free Starter plan is non-commercial: no ads, fees or upsells on the Memory Verse Maker page. It allows 5,000 calls a month; each verse lookup is one call.
- API.Bible requires its FUMS tracker on web apps. The page loads `https://pkg.api.bible/fumsV3.min.js` and reports each lookup's `fumsToken` with `fums("trackView", token)`.
- The copyright line API.Bible returns for the version is shown under the images.
- The worker only answers pages on agapay.dunong.org, one verse or up to 10 verses of one chapter at a time, and stores no verse text.
