# Awitan: Lyrics & Chords team server (Cloudflare Worker + D1)

`worker.js` keeps team song libraries and the read-only setlist links for `/songs/`. It runs free on Cloudflare (Workers free plan and D1 free plan). The app still works without it: songs stay on each device, and setlist links hold the songs inside the link.

## Set it up once (Cloudflare dashboard, about 10 minutes)

1. Log in to dash.cloudflare.com with the account that has dunong.org.
2. **Make the database.** Storage & Databases › D1 SQL Database › Create. Name it `dunong-songs`. Leave the rest as is. The tables are made by the worker the first time it runs, so there is nothing to type in the console.
3. **Make the worker.** Compute (Workers) › Workers & Pages › Create › Start with Hello World. Name it `songs-api` and Deploy.
4. **Paste the code.** Open the worker › Edit code. Delete everything, paste all of `worker.js`, and Deploy.
5. **Connect the database.** Worker › Bindings › Add binding › D1 database. Variable name `DB` (capital letters), database `dunong-songs`. Save (it redeploys).
6. **Give it the address.** Worker › Settings › Domains & Routes › Add › Custom domain › `songs-api.dunong.org`. Cloudflare adds the DNS record by itself because dunong.org is in the same account.
7. **Make yourself the library curator.** In Awitan, open your team's Team & sharing page and copy the Team ID. In the worker: Settings › Variables and Secrets › Add › Type: Text, Name `CURATOR_TEAMS`, Value: your Team ID (for more than one team, put a comma between IDs). Deploy. Only songs from these teams can be published to the public Awitan Library.
8. **Check it.** Open https://songs-api.dunong.org/ in a browser. It should show `{"ok":true,"app":"Dunong Awitan"}`.

**Current address (December 2026): `https://songs-api.marc-abisado.workers.dev`** (the worker is in a Cloudflare account that does not hold the dunong.org zone, so the custom domain could not be added yet). To move to `songs-api.dunong.org`, set the worker up in the account that has dunong.org, add the custom domain, then replace the address in the files below and in the Google Sheet template's formula.

That address is set in `songs/index.html` (`window.SONGS_API`) and used by `songs/live/index.html` through `core.js`'s default. If you use a different address (for example the `songs-api.<name>.workers.dev` one), change `window.SONGS_API` in `songs/index.html` and the `API` default in `songs/live/index.html` and `songs/app.js`.

## Updating the code later

**December 6, 2026 (evening): sermon slides.** Paste the new `worker.js` once so Pangaral can send a sermon deck to a team lineup (new item kind `deck` and the route `GET /api/t/:id/sets`). Until then, Pangaral says the team server needs an update, and "Open in Presenter on this computer" still works.

The worker code changed on December 6, 2026 (leading, Google Docs import, song order). If you set it up before then, paste the new `worker.js` once. The new `live` table is made by itself.

Open the worker › Edit code, paste the new `worker.js`, Deploy. Data stays in D1.

## Or with Wrangler (command line)

```
npx wrangler d1 create dunong-songs
# put the printed database_id in wrangler.toml:
# name = "songs-api"
# main = "worker.js"
# compatibility_date = "2025-06-01"
# [[d1_databases]]
# binding = "DB"
# database_name = "dunong-songs"
# database_id = "…"
npx wrangler deploy
```

## How it keeps data

- `teams`: id, name, SHA-256 of the team key (the key itself is only in the team link, after `#join=`, and is never sent in a page address).
- `items`: every song, setlist and PDF record per team, last change wins by the editor's clock. Deleted items stay as small markers so other devices learn about the delete.
- `shares`: read-only links. `set` = one setlist (`/songs/live/#SID`), `book` = all songs.
- `files`: PDFs in pieces of up to 1.5 MB (6 MB per PDF at most). Bigger PDFs stay on the device that added them.
- `rate`: at most 20 new teams per internet address per day.
- `live`: the song and section the leader is on, per setlist link. Followers wait for a change for up to about 25 seconds per request, checking every 2 seconds, and only while the leader is leading.
- `lib`: the public Awitan Library. Each song has a rights value: `pd` (public domain), `own` (the church's own song), `permission` (the writer allows it) or `details`. For `details`, the worker throws away the lyrics and notes and keeps only title, artist, key, tempo, tags and CCLI number. Anyone can read the library at `/api/lib`; only `CURATOR_TEAMS` can publish.
- `/api/stats` gives totals only (teams, active teams in the last 7 days, songs, lineups, library songs, shared links, PDF size, open reports) and the database size in MB, cached for 10 minutes. A weekly scheduled check reads it.
- `reports`: "Report a problem" messages (reason, details, optional contact, internet address), at most 30 per address a day. Curator teams read them on the Team page and can turn off any shared link.
- `/api/lib.csv` gives the library as a spreadsheet (CSV); with `?sheet=1`, line breaks inside cells are written as ⏎ for the Google Sheet template's formula. `/api/gsheet` fetches a Google Sheet shared as "anyone with the link" as CSV so the app can import it. Nothing is stored.
- `/api/gdoc` fetches a Google Doc that is shared as "anyone with the link" (as .docx, up to 8 MB) so the app can import it. Nothing is stored.

Free plan limits (checked December 2026): D1 allows 500 MB per database (5 GB per account), 5 million row reads and 100,000 row writes a day; since September 2026 queries simply fail for the rest of the day (until 8 AM Manila time) once a daily limit is reached. Workers allow 100,000 requests a day. Song text is small (a few thousand songs fit in a few MB); PDFs are what fill the 500 MB, so if many teams attach PDFs, watch the database size or move PDFs to R2 later. Each device checks for changes once a minute while the app is open and on screen, and the setlist link checks once a minute while open, so this covers many churches. Check the D1 and Workers usage pages in the dashboard now and then.

## Roles: editor, worship team and small group links (December 2026)

The first team link is the **editor link** (hash in `teams.keyhash`). The editor can make two more kinds of link in Awitan › Team › Team links; they live in the `keys` table (made automatically):

- **Worship team link** (`role = 'team'`): can push songs, files and lineups whose `grp` is empty. Cannot rename the team, rekey or manage links.
- **Small group link** (`role = 'group'`, `grp` = the group id): can push only lineups with that `grp`; sync only returns its own group's lineups (songs are all returned, read-only). It can share and lead only its own lineups, and cannot upload files.

Groups are synced items of kind `grp` (`{id, name}`), editor only. Changes a link may not make are refused per item and returned in `rejected` with the server copy, so the device puts it back.
To turn this on, paste the new `worker.js` into the worker and Deploy; nothing else to set.

## Deleting a team (December 2026)

`DELETE /api/t/:id` with the editor link removes the team and everything it owns (items, files, shares and their live state, keys, presenter outputs). Awitan asks twice and makes the editor type DELETE. Paste the new `worker.js` and Deploy to turn it on. "Empty the library" needs no server change: it moves songs to Recently deleted like single deletes.
