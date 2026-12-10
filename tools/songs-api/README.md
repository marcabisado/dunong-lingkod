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

**Address: `https://songs-api.dunong.org`** (custom domain added December 8, 2026, once dunong.org was in the same Cloudflare account). The worker's own address, `https://songs-api.marc-abisado.workers.dev`, still answers and stays on as a fallback for devices that cached the apps before the switch; the apps now use the dunong.org address.

That address is set in `songs/index.html` (`window.SONGS_API`) and used by `songs/live/index.html` through `core.js`'s default. If you use a different address (for example the `songs-api.<name>.workers.dev` one), change `window.SONGS_API` in `songs/index.html` and the `API` default in `songs/live/index.html` and `songs/app.js`.

## Updating the code later

**December 6, 2026 (evening): sermon slides.** Paste the new `worker.js` once so Pangaral can send a sermon deck to a team lineup (new item kind `deck` and the route `GET /api/t/:id/sets`). Until then, Pangaral says the team server needs an update, and "Open in Presenter on this computer" still works.

The worker code changed on December 6, 2026 (leading, Google Docs import, song order). If you set it up before then, paste the new `worker.js` once. The new `live` table is made by itself.

Open the worker › Edit code, paste the new `worker.js`, Deploy. Data stays in D1.

**December 10, 2026: schedules from Takda.** The worker now keeps a new kind of item, `sched` (who serves on each date, sent from Takda at /scheduler/), so each Awitan lineup can show who is serving. Paste the new `worker.js` once and Deploy; no new table or setting. Until then Takda says "The team server needs its update first" and nothing is sent. Only the editor link can send, change or delete schedules; worship team and small group links can only see them in their lineups (worker version `2026-12-10b`). From `2026-12-11` the editor's whole Takda schedule is also kept (kind `tbook`, editor link only, refused when made from an older copy), so it can be opened and changed on any device with the editor link. From `2026-12-12`: earlier versions of each Takda schedule (table `hist`, last 30), calendar links (table `cals`, `GET /api/cal/:tok.ics`), and schedules the editor hides from small groups (`nogrp`).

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
- `fileseen`: when each PDF was first uploaded (for the clean-up below).

### PDF clean-up (Dec 2026)

PDFs are what fill the 500 MB, so PDFs that no song uses anymore are removed from the server. Songs, their lyrics and chords, and lineups are never changed: only the PDF file goes.

- **In the app, right away:** when someone removes or replaces a song's PDF, or taps **Empty Recently deleted**, Awitan asks the server to remove that PDF after the next sync. The server refuses (409) if a song that is not deleted still uses it.
- **Every week on the server:** the Cron Trigger run on Sunday 19:00 UTC (Monday 3 AM Manila) removes every PDF that is not used by a song that is not deleted, a song in Recently deleted (under 30 days and not emptied), or a song in a lineup that is not deleted. PDFs uploaded less than 7 days ago are always kept, so a new song has time to sync. The phones are told the PDF record is gone; a phone that already has a copy keeps it.
- **Needs the Cron Trigger** `0 19 * * *` from "Backups" step 4. The clean-up runs even if no R2 bucket is set up. Set the variable `CLEAN_DAILY` to `1` to run it every night instead.
- **Run it now or preview it:** `POST /api/cleanup?dry=1` (only counts) or `POST /api/cleanup` with `Authorization: Bearer BACKUP_KEY`. The answer gives `removedPdfs` and `freedMB`.
- `rate`: at most 20 new teams per internet address per day.
- `live`: the song and section the leader is on, per setlist link. Followers wait for a change for up to about 25 seconds per request, checking every 2 seconds, and only while the leader is leading.
- `lib`: the public Awitan Library. Each song has a rights value: `pd` (public domain), `own` (the church's own song), `permission` (the writer allows it) or `details`. For `details`, the worker throws away the lyrics and notes and keeps only title, artist, key, tempo, tags and CCLI number. Anyone can read the library at `/api/lib`; only `CURATOR_TEAMS` can publish.
- `/api/stats` gives totals only (teams, active teams in the last 7 days, songs, lineups, library songs, shared links, PDF size, open reports) and the database size in MB, cached for 10 minutes. A weekly scheduled check reads it.
- `reports`: "Report a problem" messages (reason, details, optional contact, internet address), at most 30 per address a day. Curator teams read them on the Team page and can turn off any shared link.
- `/api/lib.csv` gives the library as a spreadsheet (CSV); with `?sheet=1`, line breaks inside cells are written as ⏎ for the Google Sheet template's formula. `/api/gsheet` fetches a Google Sheet shared as "anyone with the link" as CSV so the app can import it. Nothing is stored.
- `/api/gdoc` fetches a Google Doc that is shared as "anyone with the link" (as .docx, up to 8 MB) so the app can import it. Nothing is stored.

Free plan limits (checked December 2026): D1 allows 500 MB per database (5 GB per account), 5 million row reads and 100,000 row writes a day; since September 2026 queries simply fail for the rest of the day (until 8 AM Manila time) once a daily limit is reached. Workers allow 100,000 requests a day. Song text is small (a few thousand songs fit in a few MB); PDFs are what fill the 500 MB, so if many teams attach PDFs, watch the database size or move PDFs to R2 later. Each device checks for changes once a minute while the app is open and on screen, and the setlist link checks once a minute while open, so this covers many churches. Check the D1 and Workers usage pages in the dashboard now and then.

## Backups (December 2026)

Every church's songs and lineups live only in this D1 database, so the worker now copies it to R2 every night. Setup, in the dashboard, about 5 minutes:

1. **Make the bucket.** Storage & Databases › R2 Object Storage › Create bucket. Name it `dunong-songs-backup`. (R2 needs a payment method on the account even though the free allowance of 10 GB covers this many times over.)
2. **Connect it.** Worker `songs-api` › Bindings › Add binding › R2 bucket. Variable name `BACKUP` (capital letters), bucket `dunong-songs-backup`. Save.
3. **Set a key** so only you can list, run or restore backups. Worker › Settings › Variables and Secrets › Add › Type: **Secret**, Name `BACKUP_KEY`, Value: a long random string (keep it in the church files). Deploy.
4. **Schedule it.** Worker › Settings › Triggers › Cron Triggers › Add › `0 19 * * *` (that is 3:00 AM Manila time, every day). Save.
5. **Paste the new `worker.js`** (Edit code › paste › Deploy) if you have not already.
6. **Check it.** From a terminal: `curl -X POST -H "Authorization: Bearer YOUR_KEY" https://songs-api.dunong.org/api/backup/run` — it answers with the tables and row counts. `curl -H "Authorization: Bearer YOUR_KEY" https://songs-api.dunong.org/api/backup` lists the backups kept.

What it keeps: one folder per run, `backups/YYYY-MM-DD/HHMM/` (UTC), with one file per table (`teams`, `keys`, `items`, `shares`, `lib`, `outs`, `reports`; one JSON row per line) and a `done.json` with the counts. PDF pieces (`files`) are skipped unless the variable `BACKUP_FILES` is `1`, because they are the bulk of the database and can be re-uploaded from the phones. The last 35 runs are kept (`BACKUP_KEEP` changes that). Nothing in a backup is sent anywhere else; the bucket is private.

**Restoring.** This writes rows back with "insert or replace": rows made after the backup stay, nothing is deleted, so it is safe to restore one table or the whole set.

```
curl -X POST -H "Authorization: Bearer YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"prefix":"backups/2026-12-07/1900","tables":["items"],"confirm":"RESTORE"}' \
  https://songs-api.dunong.org/api/backup/restore
```

Leave out `tables` to restore every text table. For a single church, restore `items` and then ask the team to open Awitan once; the devices keep the newer of each song by its "updated" time.

**Plan limits.** On the Workers free plan a run has 10 ms of CPU time. A few thousand songs fit; when the whole database passes roughly 20 MB, the run stops at the limit (the night's folder is then incomplete and `done.json` is missing, so it shows up as such in the list). The fix is the Workers Paid plan ($5 a month), which also removes the 100,000 requests a day cap; with several churches on Sunday mornings that is the plan to be on anyway. Backups count as D1 row reads (a full read of the database each night), which is small next to the 5 million a day allowance.

## Roles: editor, worship team and small group links (December 2026)

The first team link is the **editor link** (hash in `teams.keyhash`). The editor can make two more kinds of link in Awitan › Team › Team links; they live in the `keys` table (made automatically):

- **Worship team link** (`role = 'team'`): can push songs, files and lineups whose `grp` is empty. Cannot rename the team, rekey or manage links.
- **Small group link** (`role = 'group'`, `grp` = the group id): can push only lineups with that `grp`; sync only returns its own group's lineups (songs are all returned, read-only). It can share and lead only its own lineups, and cannot upload files.

Groups are synced items of kind `grp` (`{id, name}`), editor only. Changes a link may not make are refused per item and returned in `rejected` with the server copy, so the device puts it back.
To turn this on, paste the new `worker.js` into the worker and Deploy; nothing else to set.

## Push reminders: 3 days before a person serves (December 2026)

In Awitan › Lineups › My schedule, a person taps **Remind me 3 days before**. Every morning the worker checks the published Takda schedules of each team and sends a notification to every phone whose chosen name serves 3 days later (role, service, time). Works in Chrome on Android, and on iPhone/iPad (iOS 16.4+) only when Awitan is added to the Home Screen.

Set up once:
1. **Keys.** Worker › Settings › Variables and Secrets › Add, type **Secret**: `VAPID_PUBLIC` and `VAPID_PRIVATE` (a P-256 key pair in base64url: 65-byte public point, 32-byte private value). Make a pair with `node -e "const k=require('crypto').generateKeyPairSync('ec',{namedCurve:'P-256'}).privateKey.export({format:'jwk'});console.log(Buffer.concat([Buffer.from([4]),Buffer.from(k.x,'base64url'),Buffer.from(k.y,'base64url')]).toString('base64url'),k.d)"`. Optional: `VAPID_SUBJECT` = `mailto:you@example.org`. **Never change the keys afterwards**: every phone would have to turn reminders on again.
2. **Morning run.** Worker › Settings › Triggers › Cron Triggers › Add `0 0 * * *` (8:00 AM Manila). Keep `0 19 * * *` for backups. A run between 6 AM and 9 PM Manila sends reminders; the 3 AM run does the backup and clean-up.
3. Deploy worker.js `2026-12-13` or later.

Tables: `subs` (one row per phone and team: name, role, the browser's push address and keys) and `sent` (so a reminder never goes out twice; kept 10 days). A phone that turned notifications off is removed the first time a reminder fails with 404/410. A small group phone gets nothing from a schedule hidden from small groups. Tests: start `tools/tests/server.mjs` with `TEST_VAPID_PUBLIC`/`TEST_VAPID_PRIVATE`, then `node tools/tests/push_reminders.mjs` (decrypts each message as a phone would and checks the VAPID signature) and `python3 tools/tests/push_ui.py`.

## Deleting a team (December 2026)

`DELETE /api/t/:id` with the editor link removes the team and everything it owns (items, files, shares and their live state, keys, presenter outputs). Awitan asks twice and makes the editor type DELETE. Paste the new `worker.js` and Deploy to turn it on. "Empty the library" needs no server change: it moves songs to Recently deleted like single deletes.

## Which worker.js is deployed

Opening https://songs-api.dunong.org/ shows `version`, the `WORKER_VERSION` at the top of the helpers in worker.js.
Change it with every new worker.js, so a glance at that address tells whether the new code is live.
