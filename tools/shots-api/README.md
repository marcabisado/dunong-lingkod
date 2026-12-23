# Shot List Maker team server (Cloudflare Worker + Durable Objects)

`worker.js` holds shared events for `/shots/`: the team link, the view-only link and live updates. It fits the Workers Free plan. Without it, Shot List Maker still works on one phone; only "Gumawa ng team link" fails, with a message.

## Set it up once (Cloudflare dashboard, about 5 minutes)

Do this right after the pull request with this folder is merged to `main`. It cannot be pasted into the dashboard editor like `songs-api`, because it is made of several files; Cloudflare reads it from GitHub instead, and updates it by itself after every later merge.

1. Log in to dash.cloudflare.com with the account that has dunong.org.
2. Open **Workers & Pages** › **Create** › import a repository. Connect GitHub if it asks, and pick `marcabisado/dunong-lingkod`.
3. Fill in:
   - Project name: `shots-api` (must be exactly this)
   - Production branch: `main`
   - Build command: leave empty
   - Deploy command: `npx wrangler deploy`
   - Root directory: `tools/shots-api`
   - Turn off builds for other branches, if it is offered.
4. Deploy. The two Durable Objects and the address `shots-api.dunong.org` are made by `wrangler.toml`; there is no database to create.
5. Check it: https://shots-api.dunong.org/ should show `{"ok":true,"app":"Dunong Shot List Maker"}`. A new address can take a few minutes.
6. Optional: in the worker's Settings › Build › Build watch paths, include only `tools/shots-api/*`, `shots/model.js` and `shots/templates.js`, so other changes to the site do not redeploy it.

Or from a computer: `cd tools/shots-api && npx wrangler deploy`.

## How it keeps data

- Each event is its own Durable Object (`ShotEvent`) with its own small database, found only by the event's random 22-character id. There is no table of events, so nothing can list them.
- One row per event: the event with its shots, a change number (`rev`), and SHA-256 of the two keys. The keys themselves are only in the links. The view-only key is worked out one way from the team key, so viewers cannot get the team key.
- Keys travel in a header, never in the address. A wrong key and an unknown event give the same answer.
- The rules (limits, https:// links only, what each change does) are in `/shots/model.js`, which the page and this server both use. **If you change `model.js`, keep old changes working:** phones may still have the older page open.
- Changes are safe to send twice, so ticks made without signal never make duplicates. The first tick on a shot keeps its name.
- Clean-up: each event sets its own alarm and deletes itself after 12 months without anyone opening or changing it.
- Limits: 60 new events per internet address a day (`NEW_PER_DAY` variable changes it; many phones on mobile data share one address), 300 shots per event, 100 phones connected per event. `ShotRate` keeps only a daily scramble of the address, for about a day.

## Free plan

100,000 Worker requests a day for the whole Cloudflare account, shared with Awitan. Opening an event is 1 or 2 requests and each tick is 1. Phones keep one sleeping connection open instead of asking again and again.

## Test

`python3 tools/tests/shots_team_e2e.py` from the repo root runs this worker on your computer with several phones in a browser. `KEEP_MS` shortens the 12 months for that test only; do not set it on the live worker.
