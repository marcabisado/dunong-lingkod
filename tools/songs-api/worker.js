/* Awitan: Lyrics & Chords team links (Dunong Agapay) — Cloudflare Worker + D1.
   Made by Dunong (https://dunong.org).

   Needs one D1 database bound as DB. The tables are made on the first request.
   Routes (all under /api):
     POST   /api/teams                      {name}            -> {id, key}      make a team
     POST   /api/t/:id/sync                 {since, changes}  -> {items, cursor} push and pull songs, setlists, file info, sermon decks,
                                                                 and worker schedules from Takda (kind "sched": only the editor link can add, change or delete them; worship team and small group links can only see them)
                                                                 and the editor's whole Takda schedule (kind "tbook", editor link only: never sent to other links).
                                                                 A "tbook" change may carry {base}: the "updated" it was made from. If the server's copy is newer,
                                                                 the change is refused (in "rejected", with the server's copy) so a device never writes over another's work.
     GET    /api/t/:id/tbooks                                 -> {books}        editor: the Takda schedules saved in this team [{id, name, updated}]
     GET    /api/t/:id/tbook/:bid                             -> {id, data, updated, deleted}   editor: one saved Takda schedule
     GET    /api/t/:id/tbook/:bid/hist                        -> {versions}     editor: earlier versions kept (one per 10 minutes of work, each Publish, last 30)
     GET    /api/t/:id/tbook/:bid/hist/:updated               -> {data, updated} editor: one earlier version
     POST   /api/t/:id/cal                  {name}            -> {tok}          any link: a calendar link for one person's serving dates
     GET    /api/push/key                                     -> {key}          the public key phones need to turn on reminders ("" when not set up)
     POST   /api/t/:id/push                 {sub, name, lang} -> {ok}           any link: remind this phone 3 days before "name" serves
     DELETE /api/t/:id/push                 {endpoint}                         turn this phone's reminders off
     POST   /api/t/:id/push/test            {endpoint}        -> {ok}           send a test reminder now
     GET    /api/cal/:tok.ics                                 -> text/calendar  no key: that person's dates from the team's Takda schedules
                                                                 (a small group link's calendar is empty when the editor hides schedules from small groups)
     GET    /api/t/:id/wait?since=CURSOR                      -> {changed}      waits up to 22 s until anything in the team changes
     GET    /api/t/:id/sets                                   -> {sets}         the lineups this link can see (for Pangaral)
     POST   /api/t/:id/rekey                                  -> {key}          new editor link (old one stops working)
     GET    /api/t/:id/keys                                   -> {keys}         editor: the worship team link and small group links
     POST   /api/t/:id/keys             {role, grp}           -> {key}          editor: make or renew a "team" (worship team) or "group" (small group) link
     DELETE /api/t/:id/keys/:role/:grp                                         editor: turn a link off
     DELETE /api/t/:id                                                         editor: delete the whole team (songs, lineups, files, links). Cannot be undone.
   Roles: the editor link (the first team link) can do everything. A worship team link can change songs and
   worship team lineups, but not team settings or links. A small group link can only add and change its own
   group's lineups; it sees all songs but cannot change them, and it sees only its own group's lineups.
     GET    /api/t/:id/shares                                 -> {shares}
     POST   /api/t/:id/shares               {kind, ref}       -> {sid}          kind: "set" (one setlist), "song" (one song) or "book" (all songs)
     DELETE /api/t/:id/shares/:sid
     PUT    /api/t/:id/f/:fid/:part         raw bytes                           PDF pieces (up to 1.5 MB each)
     GET    /api/t/:id/f/:fid/:part
     DELETE /api/t/:id/f/:fid/0                                                remove a PDF no song uses anymore (409 if a song still uses it)
     POST   /api/cleanup[?dry=1]                              -> {removedPdfs, freedMB}  remove PDFs no song uses (BACKUP_KEY); also runs weekly
     POST   /api/t/:id/live                 {sid, state}      -> {v}            leader: which song/section is on now
     GET    /api/s/:sid[?u=UPDATED]                           -> setlist or song book, read-only, no key (with live state);
                                                                 with ?u= and nothing changed: {same: true, updated, live}
     GET    /api/s/:sid/live?v=N                              -> {v, state}     waits up to 25 s for the leader to move
     POST   /api/t/:id/out                  {code, state}     -> {v}            Presenter: what the livestream overlay shows now
     GET    /api/o/:code?v=N                                  -> {v, state}     the livestream overlay (OBS browser source); waits up to 20 s
     GET    /api/lib                                          -> {count, songs}  the public Awitan Library (details, no lyrics)
     GET    /api/lib/:sid                                     -> one library song with lyrics (when allowed)
     GET    /api/t/:id/lib                                    -> {curator}      can this team publish?
     POST   /api/t/:id/lib                  {song, rights, lang}               publish or update (curator teams only)
     DELETE /api/t/:id/lib/:sid                                                remove from the library
     POST   /api/report                     {kind, ref, reason, details, contact}   anyone: report a song or link (e.g. a copyright owner)
     GET    /api/t/:id/reports                                -> {reports}      curator teams only
     DELETE /api/t/:id/reports/:rid                                            curator: mark a report done
     DELETE /api/t/:id/admin/shares/:sid                                       curator: turn off any shared link
     GET    /api/lib.csv                                      -> the library as a spreadsheet (CSV). ?sheet=1 writes line breaks as ⏎
                                                                 for =ARRAYFORMULA(SUBSTITUTE(IMPORTDATA(url&"?sheet=1"),"⏎",CHAR(10))) in Google Sheets
     GET    /api/gsheet?id=ID&gid=GID                         -> CSV of a Google Sheet shared as "anyone with the link"
     GET    /api/stats                                        -> totals and database size (no lyrics, no names), for usage checks
     GET    /api/gdoc?id=DOCID                                -> .docx bytes    a Google Doc shared as "anyone with the link"
     GET    /api/backup                                       -> {runs}         backups kept in R2 (Authorization: Bearer BACKUP_KEY)
     POST   /api/backup/run                                   -> {prefix, …}    make a backup now (BACKUP_KEY)
     POST   /api/backup/restore   {prefix, tables?, confirm:"RESTORE"}          write a backup's rows back (BACKUP_KEY)
   Backups: a Cron Trigger calls scheduled() every night; see README "Backups".
   Curators: set the Worker variable CURATOR_TEAMS to one or more team IDs (comma between them).
   Library rights: pd (public domain), own (the church's own song), permission (the writer allows it), details (no lyrics kept).
   Team calls send the team key as "Authorization: Bearer KEY". Only a SHA-256 of the key is stored. */

const ORIGINS = ['https://agapay.dunong.org', 'https://lingkod.dunong.org'];
const LIVE_TTL = 4 * 3600e3, MAX_ITEM = 200000, MAX_TBOOK = 900000, MAX_CHANGES = 300, MAX_PART = 1600000, MAX_PARTS = 4, TEAMS_PER_IP_DAY = 20;

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS teams (id TEXT PRIMARY KEY, name TEXT, keyhash TEXT NOT NULL, created INTEGER)`,
  `CREATE TABLE IF NOT EXISTS items (team TEXT NOT NULL, kind TEXT NOT NULL, id TEXT NOT NULL, data TEXT, updated INTEGER NOT NULL, deleted INTEGER DEFAULT 0, seq INTEGER NOT NULL, PRIMARY KEY (team, kind, id))`,
  `CREATE INDEX IF NOT EXISTS items_seq ON items (team, seq)`,
  `CREATE TABLE IF NOT EXISTS shares (sid TEXT PRIMARY KEY, team TEXT NOT NULL, kind TEXT NOT NULL, ref TEXT, created INTEGER)`,
  `CREATE INDEX IF NOT EXISTS shares_team ON shares (team)`,
  `CREATE TABLE IF NOT EXISTS files (team TEXT NOT NULL, fid TEXT NOT NULL, part INTEGER NOT NULL, data BLOB, PRIMARY KEY (team, fid, part))`,
  /* when each PDF was first uploaded, so the weekly clean-up gives new uploads time to sync before checking them */
  `CREATE TABLE IF NOT EXISTS fileseen (team TEXT NOT NULL, fid TEXT NOT NULL, added INTEGER, PRIMARY KEY (team, fid))`,
  `CREATE TABLE IF NOT EXISTS rate (ip TEXT NOT NULL, day TEXT NOT NULL, n INTEGER, PRIMARY KEY (ip, day))`,
  `CREATE TABLE IF NOT EXISTS live (sid TEXT PRIMARY KEY, state TEXT, v INTEGER NOT NULL, updated INTEGER)`,
  /* livestream overlay: the Presenter writes what is on, OBS (or vMix, Streamyard…) reads it with the code in its link */
  `CREATE TABLE IF NOT EXISTS outs (code TEXT PRIMARY KEY, team TEXT NOT NULL, state TEXT, v INTEGER NOT NULL, updated INTEGER)`,
  `CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT, ref TEXT, reason TEXT, details TEXT, contact TEXT, ip TEXT, created INTEGER)`,
  `CREATE TABLE IF NOT EXISTS lib (id TEXT PRIMARY KEY, data TEXT NOT NULL, rights TEXT NOT NULL, team TEXT, added INTEGER, updated INTEGER)`,
  /* links with less power than the editor link. The key is kept so the editor can show it again; only its hash is used to sign in */
  `CREATE TABLE IF NOT EXISTS keys (team TEXT NOT NULL, role TEXT NOT NULL, grp TEXT NOT NULL DEFAULT '', key TEXT NOT NULL, keyhash TEXT NOT NULL, created INTEGER, PRIMARY KEY (team, role, grp))`,
  `CREATE INDEX IF NOT EXISTS keys_hash ON keys (team, keyhash)`,
  /* earlier versions of Takda schedules (kind "tbook"), so a mistake can be undone from any device */
  `CREATE TABLE IF NOT EXISTS hist (team TEXT NOT NULL, id TEXT NOT NULL, updated INTEGER NOT NULL, data TEXT, PRIMARY KEY (team, id, updated))`,
  /* calendar links: one per person, shows only that person's serving dates */
  `CREATE TABLE IF NOT EXISTS cals (tok TEXT PRIMARY KEY, team TEXT NOT NULL, role TEXT, grp TEXT, name TEXT, created INTEGER)`,
  `CREATE INDEX IF NOT EXISTS cals_team ON cals (team, name)`,
  /* push reminders: one row per phone and team; "sent" keeps a reminder from going out twice */
  `CREATE TABLE IF NOT EXISTS subs (endpoint TEXT NOT NULL, team TEXT NOT NULL, role TEXT, grp TEXT, name TEXT, sub TEXT NOT NULL, lang TEXT, created INTEGER, PRIMARY KEY (endpoint, team))`,
  `CREATE INDEX IF NOT EXISTS subs_team ON subs (team)`,
  `CREATE TABLE IF NOT EXISTS sent (endpoint TEXT NOT NULL, team TEXT NOT NULL, day TEXT NOT NULL, PRIMARY KEY (endpoint, team, day))`
];
/* ---------- Web Push (RFC 8291 message encryption + RFC 8292 VAPID), with the Workers' own WebCrypto ----------
   Secrets: VAPID_PUBLIC (base64url, 65-byte P-256 point) and VAPID_PRIVATE (base64url, 32 bytes). Optional VAPID_SUBJECT (mailto:…).
   Reminders go out from scheduled() on a Cron Trigger in the daytime (Manila), e.g. 0 0 * * * = 8:00 AM. */
const b64u = b => { let s = ''; const u = new Uint8Array(b); for (let i = 0; i < u.length; i++) s += String.fromCharCode(u[i]); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
const unb64u = s => { s = String(s).replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '='; return Uint8Array.from(atob(s), c => c.charCodeAt(0)); };
const cat = (...a) => { const n = a.reduce((x, y) => x + y.length, 0), o = new Uint8Array(n); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };
const utf8 = s => new TextEncoder().encode(s);
async function hmac(key, data) { const k = await crypto.subtle.importKey('raw', key, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']); return new Uint8Array(await crypto.subtle.sign('HMAC', k, data)); }
async function vapidJWT(env, endpoint) {
  const pub = unb64u(env.VAPID_PUBLIC);
  const key = await crypto.subtle.importKey('jwk', { kty: 'EC', crv: 'P-256', d: env.VAPID_PRIVATE, x: b64u(pub.slice(1, 33)), y: b64u(pub.slice(33, 65)), ext: true }, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  const head = b64u(utf8(JSON.stringify({ typ: 'JWT', alg: 'ES256' })));
  const body = b64u(utf8(JSON.stringify({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub: env.VAPID_SUBJECT || 'mailto:hello@dunong.org' })));
  const sig = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, key, utf8(head + '.' + body));
  return head + '.' + body + '.' + b64u(sig);
}
async function pushEncrypt(sub, text) {
  const ua = unb64u(sub.keys.p256dh), auth = unb64u(sub.keys.auth);
  const eph = await crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);
  const as = new Uint8Array(await crypto.subtle.exportKey('raw', eph.publicKey));
  const uaKey = await crypto.subtle.importKey('raw', ua, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
  const ecdh = new Uint8Array(await crypto.subtle.deriveBits({ name: 'ECDH', public: uaKey }, eph.privateKey, 256));
  const ikm = await hmac(await hmac(auth, ecdh), cat(utf8('WebPush: info\0'), ua, as, new Uint8Array([1])));
  const salt = crypto.getRandomValues(new Uint8Array(16)), prk = await hmac(salt, ikm);
  const cek = (await hmac(prk, cat(utf8('Content-Encoding: aes128gcm\0'), new Uint8Array([1])))).slice(0, 16);
  const nonce = (await hmac(prk, cat(utf8('Content-Encoding: nonce\0'), new Uint8Array([1])))).slice(0, 12);
  const k = await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv: nonce }, k, cat(utf8(text), new Uint8Array([2]))));
  return cat(salt, new Uint8Array([0, 0, 16, 0]), new Uint8Array([65]), as, ct);
}
/* send one message; returns the HTTP status (404/410 = this phone turned reminders off or the browser dropped it) */
async function pushSend(env, sub, msg) {
  const body = await pushEncrypt(sub, JSON.stringify(msg));
  const r = await fetch(sub.endpoint, { method: 'POST', body, headers: { 'Content-Encoding': 'aes128gcm', 'Content-Type': 'application/octet-stream', TTL: '86400', Urgency: 'normal',
    Authorization: 'vapid t=' + await vapidJWT(env, sub.endpoint) + ', k=' + env.VAPID_PUBLIC } });
  return r.status;
}
const pushReady = env => !!(env.VAPID_PUBLIC && env.VAPID_PRIVATE);
const PUSH_TX = {
  en: { t: d => 'Serving in 3 days · ' + d, test: 'Reminders are on', testB: n => 'You will get a reminder 3 days before ' + n + ' serves.' },
  tl: { t: d => 'Maglilingkod sa loob ng 3 araw · ' + d, test: 'Naka-on ang paalala', testB: n => 'Makakatanggap ka ng paalala 3 araw bago maglingkod si ' + n + '.' }
};
const dayName = (d, lang) => { try { return new Date(d + 'T00:00:00Z').toLocaleDateString(lang === 'tl' ? 'fil-PH' : 'en-PH', { timeZone: 'UTC', weekday: 'short', month: 'short', day: 'numeric' }); } catch (e) { return d; } };
/* who serves on "day" in a team's published schedules: Map name(lowercase) → [{roles, svc, time, label}] */
function servingOn(books, day) {
  const m = new Map(), k = n => String(n).trim().replace(/\s+/g, ' ').toLowerCase();
  for (const b of books) for (const s of b.scheds || []) for (const r of s.rows || []) {
    if (r.d !== day || r.x) continue;
    (s.cols || []).forEach((c, i) => ((r.c && r.c[i]) || []).forEach(n => { const key = k(n); if (!m.has(key)) m.set(key, []);
      let e = m.get(key).find(x => x.svc === s.name && x.time === r.t); if (!e) { e = { roles: [], svc: s.name || '', time: r.t || '', label: r.l || '' }; m.get(key).push(e); } if (!e.roles.includes(c)) e.roles.push(c); }));
  }
  return m;
}
async function runReminders(env, when) {
  const db = env.DB; if (!pushReady(env)) return { off: true };
  await setup(db);
  const day = new Date(when + 8 * 3600e3 + 3 * 864e5).toISOString().slice(0, 10); /* Manila date, 3 days ahead */
  const teams = await db.prepare('SELECT DISTINCT team FROM subs').all();
  let sent = 0, gone = 0;
  for (const { team } of teams.results) {
    const rs = await db.prepare("SELECT data FROM items WHERE team = ? AND kind = 'sched' AND deleted = 0").bind(team).all();
    const books = rs.results.map(r => { try { return JSON.parse(r.data); } catch (e) { return null; } }).filter(Boolean);
    if (!books.length) continue;
    const subs = await db.prepare('SELECT endpoint, role, grp, name, sub, lang FROM subs WHERE team = ?').bind(team).all();
    for (const s of subs.results) {
      const vis = books.filter(b => !(s.role === 'group' && b.nogrp));
      const mine = servingOn(vis, day).get(String(s.name || '').trim().replace(/\s+/g, ' ').toLowerCase());
      if (!mine) continue;
      const done = await db.prepare('SELECT 1 FROM sent WHERE endpoint = ? AND team = ? AND day = ?').bind(s.endpoint, team, day).first();
      if (done) continue;
      const L = PUSH_TX[s.lang === 'tl' ? 'tl' : 'en'];
      const msg = { title: L.t(dayName(day, s.lang)), body: mine.map(e => e.roles.join(', ') + ' · ' + [e.svc, e.time, e.label].filter(Boolean).join(' · ')).join('\n'), url: '/songs/#/sets', tag: 'serve-' + day };
      let st = 0; try { st = await pushSend(env, JSON.parse(s.sub), msg); } catch (e) { st = 0; }
      if (st === 404 || st === 410) { gone++; await db.prepare('DELETE FROM subs WHERE endpoint = ?').bind(s.endpoint).run(); continue; }
      if (st >= 200 && st < 300) { sent++; await db.prepare('INSERT OR IGNORE INTO sent (endpoint, team, day) VALUES (?, ?, ?)').bind(s.endpoint, team, day).run(); }
    }
  }
  await db.prepare('DELETE FROM sent WHERE day < ?').bind(new Date(when - 10 * 864e5).toISOString().slice(0, 10)).run();
  return { day, sent, gone };
}
const HIST_GAP = 10 * 60e3, HIST_KEEP = 30;
/* ---------- calendar (.ics) ---------- */
const icsEsc = s => String(s == null ? '' : s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');
const icsFold = l => { const out = []; let x = l; while (x.length > 74) { out.push(x.slice(0, 74)); x = ' ' + x.slice(74); } out.push(x); return out.join('\r\n'); };
function icsTime(t) { const m = String(t || '').match(/(\d{1,2})(?::(\d{2}))?\s*([ap])\.?m?\b/i) || String(t || '').match(/\b(\d{1,2}):(\d{2})\b/);
  if (!m) return null; let h = +m[1], mi = +(m[2] || 0); if (m[3]) { const pm = /p/i.test(m[3]); if (h === 12) h = pm ? 12 : 0; else if (pm) h += 12; } if (h > 23 || mi > 59) return null; return [h, mi]; }
function calICS(name, teamName, books) {
  const k = String(name).trim().replace(/\s+/g, ' ').toLowerCase(), now = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+/, '');
  const from = new Date(Date.now() - 60 * 864e5).toISOString().slice(0, 10), pad = n => String(n).padStart(2, '0');
  const L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Dunong Agapay//Takda//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
    'X-WR-CALNAME:' + icsEsc(name + ' · ' + (teamName || 'Worship team')), 'X-PUBLISHED-TTL:PT1H', 'REFRESH-INTERVAL;VALUE=DURATION:PT1H'];
  for (const b of books) (b.scheds || []).forEach((s, si) => (s.rows || []).forEach(r => {
    if (r.x || !r.d || r.d < from) return;
    const roles = (s.cols || []).filter((c, i) => ((r.c && r.c[i]) || []).some(n => String(n).trim().replace(/\s+/g, ' ').toLowerCase() === k));
    if (!roles.length) return;
    const d = r.d.replace(/-/g, ''), tm = icsTime(r.t);
    const others = (s.cols || []).map((c, i) => ((r.c && r.c[i]) || []).length ? c + ': ' + r.c[i].join(', ') : '').filter(Boolean).join('\n');
    L.push('BEGIN:VEVENT', 'UID:' + (b.id || 'b') + '-' + si + '-' + d + '-' + pad((tm || [0])[0]) + '@agapay.dunong.org', 'DTSTAMP:' + now);
    if (tm) { const eh = tm[0] + 2 > 23 ? 23 : tm[0] + 2, em = tm[0] + 2 > 23 ? 59 : tm[1];
      L.push('DTSTART:' + d + 'T' + pad(tm[0]) + pad(tm[1]) + '00', 'DTEND:' + d + 'T' + pad(eh) + pad(em) + '00'); }
    else { const nx = new Date(r.d + 'T00:00:00Z'); nx.setUTCDate(nx.getUTCDate() + 1); L.push('DTSTART;VALUE=DATE:' + d, 'DTEND;VALUE=DATE:' + nx.toISOString().slice(0, 10).replace(/-/g, '')); }
    L.push('SUMMARY:' + icsEsc(roles.join(', ') + ' · ' + [s.name, r.l].filter(Boolean).join(' · ')),
      'DESCRIPTION:' + icsEsc((b.title ? b.title + '\n' : '') + [s.name, r.t, r.l].filter(Boolean).join(' · ') + '\n\n' + others),
      'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + icsEsc(roles.join(', ') + ' · ' + (s.name || '')), 'TRIGGER:-P3D', 'END:VALARM', 'END:VEVENT');
  }));
  L.push('END:VCALENDAR');
  return L.map(icsFold).join('\r\n') + '\r\n';
}
let ready = false;
/* shown at the server's address, so anyone can see which worker.js is deployed; change it with every new worker.js */
const WORKER_VERSION = '2026-12-13';
/* a phone that already has this version (?u=UPDATED): answer only the live state, not every song again */
const same = (url, updated) => { const u = url.searchParams.get('u'); return u !== null && u !== '' && +u === +updated; };
async function setup(db) { if (ready) return; await db.batch(SCHEMA.map(s => db.prepare(s))); ready = true; }

function cors(req) {
  const o = req.headers.get('Origin') || '';
  const ok = ORIGINS.includes(o) || /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(o);
  return {
    'Access-Control-Allow-Origin': ok ? o : ORIGINS[0],
    'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS',
    'Access-Control-Allow-Headers': 'Authorization,Content-Type',
    'Access-Control-Max-Age': '86400',
    'Vary': 'Origin'
  };
}
const json = (req, data, status = 200, extra = {}) =>
  new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', ...cors(req), ...extra } });
const fail = (req, msg, status = 400) => json(req, { error: msg }, status);

const ABC = 'abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789';
function rid(n) { const b = crypto.getRandomValues(new Uint8Array(n)); let s = ''; for (const x of b) s += ABC[x % ABC.length]; return s; }
async function sha(s) { const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)); return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join(''); }

async function liveState(db, sid) {
  const r = await db.prepare('SELECT state, v, updated FROM live WHERE sid = ?').bind(sid).first();
  if (!r) return { v: 0, on: false };
  const st = JSON.parse(r.state || '{}');
  if (Date.now() - r.updated > LIVE_TTL) st.on = false;
  return { ...st, v: r.v };
}
const RIGHTS = ['pd', 'own', 'permission', 'details'];
const isCurator = (env, id) => String(env.CURATOR_TEAMS || '').split(',').map(x => x.trim()).filter(Boolean).includes(id);
function libSummary(d, rights, updated) {
  return { id: d.id, title: d.title || '', artist: d.artist || '', key: d.key || '', tempo: d.tempo || '', time: d.time || '', tags: d.tags || '',
    lang: d.lang || '', ccli: d.ccli || '', rights, lyrics: rights !== 'details' && !!d.body, updated };
}
const LIB_COLS = ['ID', 'Title', 'Artist', 'Key', 'Capo', 'Tempo', 'Time', 'Tags', 'Language', 'CCLI No.', 'Order', 'Rights', 'Lyrics & Chords', 'Notes', 'Updated'];
const RIGHT_NAMES = { pd: 'Public domain', own: "Church's own song", permission: 'Shared with permission', details: 'Details only' };
function csvCell(v, sheet) {
  let t = String(v == null ? '' : v);
  if (sheet) t = t.replace(/\r?\n/g, '⏎');
  if (/^[=+@]/.test(t)) t = "'" + t;
  return /[",\n\r]/.test(t) ? '"' + t.replace(/"/g, '""') + '"' : t;
}
/* ChordPro → chords on the line above the words (same as toChordsAbove in songs/core.js) */
function chordsAbove(body) {
  const out = [];
  for (const raw of String(body || '').replace(/\r\n?/g, '\n').split('\n')) {
    if (!/\[[^\]]*\]/.test(raw) || /^\s*\{.*\}\s*$/.test(raw)) { out.push(raw); continue; }
    let cl = '', ly = '', last = 0, m; const re = /\[([^\]]*)\]/g;
    while ((m = re.exec(raw))) { ly += raw.slice(last, m.index); last = re.lastIndex; const at = Math.max(ly.length, cl.length); cl = cl.padEnd(at, ' ') + m[1] + ' '; }
    ly += raw.slice(last); cl = cl.replace(/\s+$/, '');
    if (!ly.trim()) { out.push(cl); continue; }
    out.push(cl); out.push(ly.replace(/\s+$/, ''));
  }
  return out.join('\n');
}
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function groupOwnsSet(db, team, ref) {
  const r = await db.prepare("SELECT data FROM items WHERE team = ? AND kind = 'set' AND id = ?").bind(team.id, ref).first();
  if (!r) return false; try { return setGrp(JSON.parse(r.data || '{}')) === team.grp; } catch (e) { return false; }
}
async function groupOwnsShare(db, team, sid) {
  const sh = await db.prepare('SELECT team, kind, ref FROM shares WHERE sid = ?').bind(sid).first();
  return !!sh && sh.team === team.id && sh.kind === 'set' && await groupOwnsSet(db, team, sh.ref);
}

async function auth(req, db, id) {
  const h = req.headers.get('Authorization') || '';
  const key = h.startsWith('Bearer ') ? h.slice(7).trim() : '';
  if (!key || !/^[A-Za-z0-9]{6,32}$/.test(id)) return null;
  const row = await db.prepare('SELECT id, name, keyhash FROM teams WHERE id = ?').bind(id).first();
  if (!row) return null;
  const kh = await sha(key);
  if (row.keyhash === kh) return { id: row.id, name: row.name, role: 'admin', grp: '' };
  const k = await db.prepare('SELECT role, grp FROM keys WHERE team = ? AND keyhash = ?').bind(id, kh).first();
  if (!k) return null;
  return { id: row.id, name: row.name, role: k.role, grp: k.grp || '' };
}
/* may this link write this lineup? (existing = the lineup's group on the server now, or null if it is new) */
function setAllowed(team, grp, existing) {
  if (team.role === 'admin') return true;
  if (team.role === 'team') return !grp && (existing == null || existing === '');
  if (team.role === 'group') return grp === team.grp && (existing == null || existing === team.grp);
  return false;
}
const setGrp = d => (d && typeof d.grp === 'string') ? d.grp : '';

/* ---------------- PDF clean-up: remove PDFs that no song uses anymore ----------------
   Only rows in "files" (and their file records) are removed. Songs, their text and lineups are never changed.
   A PDF is kept while any of these is true:
   - a song that is not deleted uses it
   - a song in Recently deleted uses it (less than 30 days, and not emptied by the user)
   - a lineup that is not deleted has a song that uses it
   - it was uploaded less than 7 days ago (time for the song itself to sync) */
const FILE_TRASH_DAYS = 30, FILE_GRACE_DAYS = 7;
const J = c => `CASE WHEN json_valid(${c}) THEN ${c} END`; /* bad JSON is skipped instead of stopping the query */
const SONG_USES = (team, fid, cut) => `EXISTS (SELECT 1 FROM items i WHERE i.team = ${team} AND i.kind = 'song'
      AND json_extract(${J('i.data')}, '$.file') = ${fid}
      AND (i.deleted = 0 OR (${cut} IS NOT NULL AND COALESCE(json_extract(${J('i.data')}, '$.purged'), 0) = 0
           AND COALESCE(json_extract(${J('i.data')}, '$.deletedAt'), i.updated) > ${cut})))
    OR EXISTS (SELECT 1 FROM items st, json_each(COALESCE(${J('st.data')}, '{}'), '$.items') je, items sg
      WHERE st.team = ${team} AND st.kind = 'set' AND st.deleted = 0
        AND sg.team = st.team AND sg.kind = 'song' AND sg.id = json_extract(je.value, '$.song')
        AND json_extract(${J('sg.data')}, '$.file') = ${fid})`;
/* the delete button: is the PDF still used by a song that is not deleted, or by a lineup? */
async function fileInUse(db, team, fid) {
  return !!(await db.prepare(`SELECT 1 AS x WHERE ${SONG_USES('?1', '?2', 'NULL')}`).bind(team, fid).first());
}
async function cleanFiles(db, dry) {
  await setup(db);
  const now = Date.now(), cut = now - FILE_TRASH_DAYS * 864e5, grace = now - FILE_GRACE_DAYS * 864e5;
  /* PDFs uploaded before this check existed get today as their start, so they also get the 7 days */
  if (!dry) await db.prepare('INSERT OR IGNORE INTO fileseen (team, fid, added) SELECT DISTINCT team, fid, ? FROM files').bind(now).run();
  const rs = (await db.prepare(`SELECT f.team, f.fid, COUNT(*) AS parts, SUM(LENGTH(f.data)) AS b
      FROM files f LEFT JOIN fileseen s ON s.team = f.team AND s.fid = f.fid
      WHERE COALESCE(s.added, ?2) < ?3 AND NOT (${SONG_USES('f.team', 'f.fid', '?1')})
      GROUP BY f.team, f.fid LIMIT 300`).bind(cut, now, grace).all()).results || [];
  const bytes = rs.reduce((a, r) => a + (r.b || 0), 0);
  if (!dry && rs.length) {
    const st = [], seq = now * 1000;
    rs.forEach((r, i) => {
      st.push(db.prepare('DELETE FROM files WHERE team = ? AND fid = ?').bind(r.team, r.fid));
      st.push(db.prepare('DELETE FROM fileseen WHERE team = ? AND fid = ?').bind(r.team, r.fid));
      /* tell the phones the PDF record is gone (they keep any copy they already have) */
      st.push(db.prepare("UPDATE items SET deleted = 1, data = NULL, updated = MAX(updated + 1, ?), seq = ? WHERE team = ? AND kind = 'file' AND id = ?").bind(now, seq + i, r.team, r.fid));
    });
    for (let i = 0; i < st.length; i += 90) await db.batch(st.slice(i, i + 90));
    globalThis.__stats = null;
  }
  return { checked: new Date(now).toISOString(), dryRun: !!dry, removedPdfs: rs.length, freedMB: +(bytes / 1048576).toFixed(2), more: rs.length === 300 };
}

/* ---------------- nightly backup to R2 (binding BACKUP), see README "Backups" ----------------
   One object per table per run: backups/YYYY-MM-DD/HHMM/<table>.ndjson (one JSON row per line).
   Text tables only, unless BACKUP_FILES=1 (PDF pieces are big and can be re-uploaded from the phones).
   Keeps the last BACKUP_KEEP runs (default 35). On the Workers free plan a run has 10 ms of CPU; a library of
   a few thousand songs fits, bigger ones need the Workers Paid plan (the run then just stops at the limit, nothing breaks). */
const BACKUP_TABLES = ['teams', 'keys', 'items', 'shares', 'lib', 'outs', 'reports', 'hist', 'cals'];
const BACKUP_PAGE = 400;
function bkEsc(v) { /* a cell as JSON; data columns already hold JSON text, so they are embedded as they are */
  return v == null ? 'null' : typeof v === 'number' ? String(v) : JSON.stringify(v);
}
function bkStamp(d = new Date()) {
  const z = n => String(n).padStart(2, '0');
  return { day: `${d.getUTCFullYear()}-${z(d.getUTCMonth() + 1)}-${z(d.getUTCDate())}`, hm: z(d.getUTCHours()) + z(d.getUTCMinutes()) };
}
async function backupTable(db, bucket, prefix, table, keyCols) {
  const parts = []; let n = 0, last = null;
  for (;;) {
    const where = last ? 'WHERE ' + keyCols.map((c, i) => `(${keyCols.slice(0, i).map(k => `${k} = ?`).concat(`${c} > ?`).join(' AND ')})`).join(' OR ') : '';
    const binds = last ? keyCols.flatMap((c, i) => keyCols.slice(0, i).map(k => last[k]).concat(last[c])) : [];
    const rows = (await db.prepare(`SELECT * FROM ${table} ${where} ORDER BY ${keyCols.join(', ')} LIMIT ${BACKUP_PAGE}`).bind(...binds).all()).results || [];
    for (const r of rows) {
      const cells = [];
      for (const k in r) {
        let v = r[k];
        if (v && typeof v === 'object') { const u = v instanceof ArrayBuffer ? new Uint8Array(v) : new Uint8Array(v); let b = ''; for (let i = 0; i < u.length; i += 8192) b += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); v = btoa(b); } /* BLOB → base64 (files only) */
        cells.push(JSON.stringify(k) + ':' + ((k === 'data' || k === 'state') && typeof v === 'string' && /^[\[{]/.test(v) ? v : bkEsc(v)));
      }
      parts.push('{' + cells.join(',') + '}\n'); n++;
    }
    if (rows.length < BACKUP_PAGE) break;
    last = rows[rows.length - 1];
  }
  await bucket.put(`${prefix}/${table}.ndjson`, new Blob(parts, { type: 'application/x-ndjson' }), { customMetadata: { rows: String(n) } });
  return n;
}
const BACKUP_KEYS = { teams: ['id'], keys: ['team', 'role', 'grp'], items: ['team', 'kind', 'id'], shares: ['sid'], lib: ['id'], outs: ['code'], reports: ['id'], files: ['team', 'fid', 'part'], hist: ['team', 'id', 'updated'], cals: ['tok'] };
async function runBackup(env, why) {
  const db = env.DB, bucket = env.BACKUP;
  if (!bucket) throw new Error('No R2 bucket is bound as BACKUP.');
  await setup(db);
  const { day, hm } = bkStamp(), prefix = `backups/${day}/${hm}`, counts = {}, t0 = Date.now();
  const tables = BACKUP_TABLES.concat(String(env.BACKUP_FILES || '') === '1' ? ['files'] : []);
  for (const t of tables) counts[t] = await backupTable(db, bucket, prefix, t, BACKUP_KEYS[t]);
  await bucket.put(`${prefix}/done.json`, JSON.stringify({ when: new Date().toISOString(), why, tables: counts, ms: Date.now() - t0 }), { httpMetadata: { contentType: 'application/json' } });
  /* keep the last N runs */
  const keep = Math.max(3, parseInt(env.BACKUP_KEEP || '35', 10) || 35);
  const runs = await listBackups(bucket);
  for (const r of runs.slice(keep)) { const l = await bucket.list({ prefix: r.prefix + '/' }); if (l.objects.length) await bucket.delete(l.objects.map(o => o.key)); }
  return { prefix, tables: counts, ms: Date.now() - t0, kept: Math.min(keep, runs.length) };
}
async function listBackups(bucket) {
  const runs = [];
  for (let cursor; ;) {
    const l = await bucket.list({ prefix: 'backups/', delimiter: '/', cursor });
    for (const day of l.delimitedPrefixes) { const d = await bucket.list({ prefix: day, delimiter: '/' }); for (const run of d.delimitedPrefixes) runs.push({ prefix: run.replace(/\/$/, '') }); }
    if (!l.truncated) break; cursor = l.cursor;
  }
  runs.sort((a, b) => a.prefix < b.prefix ? 1 : -1);
  for (const r of runs) { const o = await bucket.get(r.prefix + '/done.json'); if (o) Object.assign(r, await o.json()); }
  return runs;
}
/* restore: INSERT OR REPLACE every row of the chosen tables from one run. Rows added after the backup stay (nothing is deleted). */
async function restoreBackup(env, prefix, tables) {
  const db = env.DB, bucket = env.BACKUP, out = {};
  await setup(db);
  for (const t of tables) {
    if (!BACKUP_KEYS[t]) continue;
    const o = await bucket.get(`${prefix}/${t}.ndjson`); if (!o) { out[t] = 'missing'; continue; }
    const lines = (await o.text()).split('\n').filter(Boolean); let n = 0, batch = [];
    for (const line of lines) {
      const r = JSON.parse(line); const cols = Object.keys(r);
      const vals = cols.map(k => { const v = r[k]; if (v && typeof v === 'object') return (k === 'data' && t === 'files') ? Uint8Array.from(atob(v), c => c.charCodeAt(0)) : JSON.stringify(v); return v; });
      /* files.data was written as base64 text */
      if (t === 'files') { const i = cols.indexOf('data'); if (i >= 0 && typeof vals[i] === 'string') vals[i] = Uint8Array.from(atob(vals[i]), c => c.charCodeAt(0)); }
      batch.push(db.prepare(`INSERT OR REPLACE INTO ${t} (${cols.join(', ')}) VALUES (${cols.map(() => '?').join(', ')})`).bind(...vals));
      if (batch.length >= 50) { await db.batch(batch); n += batch.length; batch = []; }
    }
    if (batch.length) { await db.batch(batch); n += batch.length; }
    out[t] = n;
  }
  return out;
}
const backupAuth = (req, env) => { const h = req.headers.get('Authorization') || ''; const k = h.startsWith('Bearer ') ? h.slice(7).trim() : ''; return !!env.BACKUP_KEY && k === env.BACKUP_KEY; };

export default {
  async fetch(req, env) {
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(req) });
    const url = new URL(req.url);
    const p = url.pathname.replace(/\/+$/, '').split('/').filter(Boolean);
    if (p[0] !== 'api') return json(req, { ok: true, app: 'Dunong Awitan', version: WORKER_VERSION });
    const db = env.DB;
    if (!db) return fail(req, 'The D1 database is not connected (binding name DB).', 500);
    try {
      await setup(db);

      /* make a team */
      if (p[1] === 'teams' && p.length === 2 && req.method === 'POST') {
        const ip = req.headers.get('CF-Connecting-IP') || 'x', day = new Date().toISOString().slice(0, 10);
        const r = await db.prepare('SELECT n FROM rate WHERE ip = ? AND day = ?').bind(ip, day).first();
        if (r && r.n >= TEAMS_PER_IP_DAY) return fail(req, 'Too many new teams today. Please try again tomorrow.', 429);
        const body = await req.json().catch(() => ({}));
        const name = String(body.name || 'Worship team').slice(0, 80);
        const id = rid(10), key = rid(22);
        await db.batch([
          db.prepare('INSERT INTO teams (id, name, keyhash, created) VALUES (?, ?, ?, ?)').bind(id, name, await sha(key), Date.now()),
          db.prepare('INSERT INTO rate (ip, day, n) VALUES (?, ?, 1) ON CONFLICT(ip, day) DO UPDATE SET n = n + 1').bind(ip, day),
          db.prepare("DELETE FROM rate WHERE day < ?").bind(new Date(Date.now() - 3 * 864e5).toISOString().slice(0, 10))
        ]);
        return json(req, { id, key, name });
      }

      /* a Google Doc shared as "anyone with the link", fetched as Word so headings and page breaks stay */
      if (p[1] === 'gdoc' && req.method === 'GET') {
        const id = url.searchParams.get('id') || '';
        if (!/^[A-Za-z0-9_-]{20,80}$/.test(id)) return fail(req, 'bad id');
        const r = await fetch(`https://docs.google.com/document/d/${id}/export?format=docx`, { redirect: 'follow' });
        const type = r.headers.get('Content-Type') || '';
        if (!r.ok || /text\/html/.test(type)) return fail(req, 'This Google Doc is not shared. In Google Docs, tap Share and choose "Anyone with the link".', 403);
        const buf = await r.arrayBuffer();
        if (buf.byteLength > 8e6) return fail(req, 'This document is too big.', 413);
        return new Response(buf, { headers: { 'Content-Type': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', ...cors(req) } });
      }

      /* PDF clean-up now (the weekly run does the same). ?dry=1 only counts. Needs BACKUP_KEY like the backups */
      if (p[1] === 'cleanup' && req.method === 'POST') {
        if (!backupAuth(req, env)) return fail(req, 'not allowed', 401);
        return json(req, await cleanFiles(db, url.searchParams.get('dry') === '1'));
      }

      /* backups: list, run now, restore. Needs the Worker secret BACKUP_KEY as "Authorization: Bearer …" */
      if (p[1] === 'backup') {
        if (!backupAuth(req, env)) return fail(req, 'not allowed', 401);
        if (!env.BACKUP) return fail(req, 'No R2 bucket is bound as BACKUP. See the README, "Backups".', 500);
        if (p.length === 2 && req.method === 'GET') return json(req, { runs: await listBackups(env.BACKUP) });
        if (p[2] === 'run' && req.method === 'POST') return json(req, await runBackup(env, 'manual'));
        if (p[2] === 'restore' && req.method === 'POST') {
          const b = await req.json().catch(() => ({}));
          const prefix = String(b.prefix || ''); if (!/^backups\/\d{4}-\d{2}-\d{2}\/\d{4}$/.test(prefix)) return fail(req, 'prefix must look like backups/2026-12-07/1900');
          const tables = Array.isArray(b.tables) && b.tables.length ? b.tables.filter(t => BACKUP_KEYS[t]) : BACKUP_TABLES;
          if (b.confirm !== 'RESTORE') return fail(req, 'Send {"confirm":"RESTORE"} to really write the rows back.');
          return json(req, { restored: await restoreBackup(env, prefix, tables) });
        }
        return fail(req, 'not found', 404);
      }

      /* usage numbers for the weekly check: totals only, kept for 10 minutes */
      if (p[1] === 'stats' && req.method === 'GET') {
        if (!globalThis.__stats || Date.now() - globalThis.__stats.t > 600e3) {
          const now = Date.now(), week = (now - 7 * 864e5) * 1000;
          const size = (await db.prepare('SELECT 1').run()).meta.size_after || 0;
          const [teams, songs, sets, lib, shares, files, active, reports] = await db.batch([
            db.prepare('SELECT COUNT(*) n FROM teams'),
            db.prepare("SELECT COUNT(*) n FROM items WHERE kind = 'song' AND deleted = 0"),
            db.prepare("SELECT COUNT(*) n FROM items WHERE kind = 'set' AND deleted = 0"),
            db.prepare('SELECT COUNT(*) n FROM lib'),
            db.prepare('SELECT COUNT(*) n FROM shares'),
            db.prepare('SELECT COUNT(*) n, COALESCE(SUM(LENGTH(data)), 0) b FROM files'),
            db.prepare('SELECT COUNT(DISTINCT team) n FROM items WHERE seq > ?').bind(week),
            db.prepare('SELECT COUNT(*) n FROM reports')
          ]);
          const v = r => (r.results[0] || {}).n || 0;
          globalThis.__stats = { t: now, body: { checked: new Date(now).toISOString(), databaseMB: +(size / 1048576).toFixed(2), freeLimitMB: 500,
            teams: v(teams), teamsActive7d: v(active), songs: v(songs), lineups: v(sets), librarySongs: v(lib), sharedLinks: v(shares),
            pdfPieces: v(files), pdfMB: +(((files.results[0] || {}).b || 0) / 1048576).toFixed(2), openReports: v(reports) } };
        }
        return json(req, globalThis.__stats.body, 200, { 'Cache-Control': 'public, max-age=600' });
      }

      /* reports from anyone, such as a copyright owner asking for a song to be taken down */
      if (p[1] === 'report' && req.method === 'POST') {
        const ip = req.headers.get('CF-Connecting-IP') || 'x', day = new Date().toISOString().slice(0, 10);
        const r = await db.prepare('SELECT n FROM rate WHERE ip = ? AND day = ?').bind('r:' + ip, day).first();
        if (r && r.n >= 30) return fail(req, 'Too many reports today.', 429);
        const b = await req.json().catch(() => ({}));
        const kind = ['lib', 'share'].includes(b.kind) ? b.kind : 'other';
        await db.batch([
          db.prepare('INSERT INTO reports (kind, ref, reason, details, contact, ip, created) VALUES (?, ?, ?, ?, ?, ?, ?)')
            .bind(kind, String(b.ref || '').slice(0, 60), String(b.reason || '').slice(0, 40), String(b.details || '').slice(0, 3000), String(b.contact || '').slice(0, 200), ip, Date.now()),
          db.prepare('INSERT INTO rate (ip, day, n) VALUES (?, ?, 1) ON CONFLICT(ip, day) DO UPDATE SET n = n + 1').bind('r:' + ip, day)
        ]);
        return json(req, { ok: true });
      }

      /* the public Awitan Library */
      if (p[1] === 'lib.csv' && req.method === 'GET') {
        const sheet = url.searchParams.get('sheet') === '1';
        const rs = await db.prepare('SELECT data, rights, updated FROM lib ORDER BY updated DESC').all();
        const rows = rs.results.map(r => { const d = JSON.parse(r.data);
          return [d.id, d.title, d.artist, d.key, d.capo || '', d.tempo, String(d.time || '').replace(/\//g, '\u2044') /* fraction slash: Sheets and Excel would read 4/4 as a date */, d.tags, d.lang, d.ccli, d.flow, RIGHT_NAMES[r.rights] || r.rights,
            r.rights === 'details' ? '' : chordsAbove(d.body), [r.rights === 'details' ? '' : d.notes, d.credit].filter(Boolean).join(' · '), new Date(r.updated).toISOString().slice(0, 10)]; })
          .sort((a, b) => String(a[1]).localeCompare(String(b[1])));
        const csv = [LIB_COLS, ...rows].map(r => r.map(c => csvCell(c, sheet)).join(',')).join('\r\n');
        return new Response((sheet ? '' : '\ufeff') + csv, { headers: { 'Content-Type': 'text/csv; charset=utf-8', 'Content-Disposition': 'inline; filename="Awitan-Library.csv"', 'Cache-Control': 'public, max-age=300', ...cors(req) } });
      }

      if (p[1] === 'gsheet' && req.method === 'GET') {
        const id = url.searchParams.get('id') || '', gid = (url.searchParams.get('gid') || '').replace(/\D/g, '');
        if (!/^[A-Za-z0-9_-]{20,80}$/.test(id)) return fail(req, 'bad id');
        const r = await fetch(`https://docs.google.com/spreadsheets/d/${id}/export?format=csv${gid ? '&gid=' + gid : ''}`, { redirect: 'follow' });
        const type = r.headers.get('Content-Type') || '';
        if (!r.ok || /text\/html/.test(type)) return fail(req, 'This Google Sheet is not shared. In Google Sheets, tap Share and choose "Anyone with the link".', 403);
        const buf = await r.arrayBuffer();
        if (buf.byteLength > 15e6) return fail(req, 'This sheet is too big.', 413);
        return new Response(buf, { headers: { 'Content-Type': 'text/csv; charset=utf-8', ...cors(req) } });
      }

      if (p[1] === 'lib' && req.method === 'GET') {
        const cache = { 'Cache-Control': 'public, max-age=60' };
        if (p.length === 2) {
          const rs = await db.prepare('SELECT data, rights, updated FROM lib ORDER BY updated DESC').all();
          const songs = rs.results.map(r => libSummary(JSON.parse(r.data), r.rights, r.updated));
          const up = songs.reduce((m, x) => Math.max(m, x.updated), 0);
          return json(req, { count: songs.length, withLyrics: songs.filter(x => x.lyrics).length, artists: new Set(songs.map(x => x.artist).filter(Boolean)).size, updated: up, songs }, 200, cache);
        }
        if (p[2] === 'all') {/* every song that has lyrics, for "add all" */
          const rs = await db.prepare("SELECT data, rights, updated FROM lib WHERE rights != 'details' ORDER BY updated DESC LIMIT 3000").all();
          return json(req, { songs: rs.results.map(r => ({ ...JSON.parse(r.data), rights: r.rights, updated: r.updated })) }, 200, cache);
        }
        const r = await db.prepare('SELECT data, rights, updated FROM lib WHERE id = ?').bind(p[2]).first();
        if (!r) return fail(req, 'not found', 404);
        return json(req, { ...JSON.parse(r.data), rights: r.rights, updated: r.updated }, 200, cache);
      }

      if (p[1] === 'push' && p[2] === 'key' && req.method === 'GET') return json(req, { key: pushReady(env) ? env.VAPID_PUBLIC : '' });

      /* one person's serving dates as a calendar feed (Google Calendar, iPhone, Outlook). The link is the only key. */
      if (p[1] === 'cal' && p[2] && req.method === 'GET') {
        const tok = p[2].replace(/\.ics$/i, '');
        if (!/^[A-Za-z0-9]{16,40}$/.test(tok)) return fail(req, 'bad link');
        const c = await db.prepare('SELECT team, role, grp, name FROM cals WHERE tok = ?').bind(tok).first();
        if (!c) return fail(req, 'This calendar link is not valid anymore.', 404);
        const tm = await db.prepare('SELECT name FROM teams WHERE id = ?').bind(c.team).first();
        if (!tm) return fail(req, 'This calendar link is not valid anymore.', 404);
        const rs = await db.prepare("SELECT id, data FROM items WHERE team = ? AND kind = 'sched' AND deleted = 0").bind(c.team).all();
        const books = rs.results.map(r => { try { return { ...JSON.parse(r.data), id: r.id }; } catch (e) { return null; } }).filter(b => b && !(c.role === 'group' && b.nogrp));
        return new Response(calICS(c.name, tm.name, books), { headers: { 'Content-Type': 'text/calendar; charset=utf-8', 'Cache-Control': 'public, max-age=900', ...cors(req) } });
      }

      /* livestream overlay: wait until the Presenter shows something new (long poll, checks every second) */
      if (p[1] === 'o' && p[2] && req.method === 'GET') {
        const code = p[2], since = +url.searchParams.get('v') || 0;
        if (!/^[A-Za-z0-9]{10,32}$/.test(code)) return fail(req, 'bad link');
        const get = async () => { const r = await db.prepare('SELECT state, v, updated FROM outs WHERE code = ?').bind(code).first();
          return r ? { v: r.v, state: JSON.parse(r.state || 'null'), updated: r.updated } : { v: 0, state: null }; };
        let st = await get();
        for (let i = 0; i < 20 && st.v <= since; i++) { await sleep(1000); st = await get(); }
        return json(req, st, 200, { 'Cache-Control': 'no-store' });
      }

      /* the leader's current song: wait until it changes (long poll) */
      if (p[1] === 's' && p[3] === 'live' && req.method === 'GET') {
        const sid = p[2], since = +url.searchParams.get('v') || 0;
        if (!/^[A-Za-z0-9]{4,20}$/.test(sid)) return fail(req, 'bad link');
        let st = await liveState(db, sid);
        /* also waits while nobody leads, so phones opened early start following the moment the leader does */
        for (let i = 0; i < 24 && st.v <= since; i++) { await sleep(1000); st = await liveState(db, sid); }
        return json(req, st, 200, { 'Cache-Control': 'no-store' });
      }

      /* public, read-only setlist or song book */
      if (p[1] === 's' && p.length === 3 && req.method === 'GET') {
        const sh = await db.prepare('SELECT team, kind, ref FROM shares WHERE sid = ?').bind(p[2]).first();
        if (!sh) return fail(req, 'not found', 404);
        const team = await db.prepare('SELECT name FROM teams WHERE id = ?').bind(sh.team).first();
        const pick = s => ({ id: s.id, title: s.title || '', artist: s.artist || '', key: s.key || '', capo: s.capo || 0, flow: s.flow || '', body: s.body || '' });
        const cache = { 'Cache-Control': 'public, max-age=15' };
        if (sh.kind === 'set') {
          const set = await db.prepare("SELECT data, updated FROM items WHERE team = ? AND kind = 'set' AND id = ? AND deleted = 0").bind(sh.team, sh.ref).first();
          if (!set) return fail(req, 'not found', 404);
          const sd = JSON.parse(set.data);
          const ids = [...new Set((sd.items || []).map(i => i.song).filter(x => typeof x === 'string' && x))].slice(0, 100);
          const songs = {};
          if (ids.length) {
            const q = `SELECT id, data, updated FROM items WHERE team = ? AND kind = 'song' AND deleted = 0 AND id IN (${ids.map(() => '?').join(',')})`;
            const rs = await db.prepare(q).bind(sh.team, ...ids).all();
            let up = set.updated;
            for (const r of rs.results) { songs[r.id] = pick(JSON.parse(r.data)); up = Math.max(up, r.updated); }
            set.updated = up;
          }
          /* sermon slides from Pangaral, without the background picture: read on the phone between the songs */
          const dids = [...new Set((sd.items || []).map(i => i.deck).filter(x => typeof x === 'string' && x))].slice(0, 20);
          const decks = {};
          if (dids.length) {
            const rs = await db.prepare(`SELECT id, data, updated FROM items WHERE team = ? AND kind = 'deck' AND deleted = 0 AND id IN (${dids.map(() => '?').join(',')})`).bind(sh.team, ...dids).all();
            for (const r of rs.results) { const d = JSON.parse(r.data || '{}'); decks[r.id] = { id: r.id, type: d.type || '', title: d.title || '', spk: d.spk || '', date: d.date || '', slides: Array.isArray(d.slides) ? d.slides : [] }; set.updated = Math.max(set.updated, r.updated); }
          }
          const list = (sd.items || []).filter(i => songs[i.song]).map(i => ({ ...songs[i.song], setKey: i.key || '', note: i.note || '' }));
          /* the whole lineup in order: {s: index in songs} or {d: sermon slides}; older pages only read "songs" */
          let si = 0; const order = [];
          for (const i of sd.items || []) { if (i && songs[i.song]) order.push({ s: si++ }); else if (i && i.deck && decks[i.deck]) order.push({ d: decks[i.deck] }); }
          if (same(url, set.updated)) return json(req, { kind: 'set', same: true, updated: set.updated, live: await liveState(db, p[2]) }, 200, { 'Cache-Control': 'no-store' });
          return json(req, { kind: 'set', team: team ? team.name : '', name: sd.name || '', date: sd.date || '', songs: list, order, updated: set.updated, live: await liveState(db, p[2]) }, 200, cache);
        }
        if (sh.kind === 'song') {
          const r = await db.prepare("SELECT data, updated FROM items WHERE team = ? AND kind = 'song' AND id = ? AND deleted = 0").bind(sh.team, sh.ref).first();
          if (!r) return fail(req, 'not found', 404);
          const sg = pick(JSON.parse(r.data));
          if (same(url, r.updated)) return json(req, { kind: 'song', same: true, updated: r.updated }, 200, { 'Cache-Control': 'no-store' });
          return json(req, { kind: 'song', team: team ? team.name : '', name: sg.title, songs: [sg], updated: r.updated }, 200, cache);
        }
        const rs = await db.prepare("SELECT data, updated FROM items WHERE team = ? AND kind = 'song' AND deleted = 0").bind(sh.team).all();
        let up = 0; const list = rs.results.map(r => { up = Math.max(up, r.updated); return pick(JSON.parse(r.data)); })
          .sort((a, b) => a.title.localeCompare(b.title));
        if (same(url, up)) return json(req, { kind: 'book', same: true, updated: up }, 200, { 'Cache-Control': 'no-store' });
        return json(req, { kind: 'book', team: team ? team.name : '', name: team ? team.name : '', songs: list, updated: up }, 200, cache);
      }

      /* team routes */
      if (p[1] === 't' && p[2]) {
        const team = await auth(req, db, p[2]);
        if (!team) return fail(req, 'This team link is not valid anymore.', 401);
        const id = team.id;

        /* delete the whole team: editor link only, nothing can bring it back */
        if (p.length === 3 && req.method === 'DELETE') {
          if (team.role !== 'admin') return fail(req, 'Only the editor link can do this.', 403);
          const sids = (await db.prepare('SELECT sid FROM shares WHERE team = ?').bind(id).all()).results.map(r => r.sid);
          const st = [];
          for (let i = 0; i < sids.length; i += 90) { const part = sids.slice(i, i + 90); st.push(db.prepare(`DELETE FROM live WHERE sid IN (${part.map(() => '?').join(',')})`).bind(...part)); }
          for (const t of ['shares', 'items', 'files', 'fileseen', 'keys', 'outs', 'hist', 'cals', 'subs', 'sent']) st.push(db.prepare(`DELETE FROM ${t} WHERE team = ?`).bind(id));
          st.push(db.prepare('DELETE FROM teams WHERE id = ?').bind(id));
          await db.batch(st);
          return json(req, { ok: true, deleted: id });
        }

        if (p[3] === 'sync' && req.method === 'POST') {
          const body = await req.json().catch(() => null);
          if (!body) return fail(req, 'bad request');
          const ch = Array.isArray(body.changes) ? body.changes : [];
          if (ch.length > MAX_CHANGES) return fail(req, 'too many changes at once');
          const now = Date.now() * 1000; const st = [], rejected = [];
          const role = team.role;
          /* lineups: what group is each one in on the server now */
          const setIds = ch.filter(c => c.kind === 'set' && typeof c.id === 'string').map(c => c.id).slice(0, MAX_CHANGES);
          const cur = {};
          for (let i = 0; i < setIds.length; i += 90) {
            const part = setIds.slice(i, i + 90);
            const rs = await db.prepare(`SELECT id, data FROM items WHERE team = ? AND kind = 'set' AND id IN (${part.map(() => '?').join(',')})`).bind(id, ...part).all();
            for (const r of rs.results) { let g = ''; try { g = setGrp(JSON.parse(r.data || '{}')); } catch (e) {} cur[r.id] = g; }
          }
          /* Takda schedules: refuse a change made from an older copy than the server has (another device saved first) */
          const tb = ch.filter(c => c.kind === 'tbook' && typeof c.id === 'string').slice(0, 20), tbNow = {};
          const tbRow = {};
          for (const c of tb) { const r0 = await db.prepare("SELECT updated, data, deleted FROM items WHERE team = ? AND kind = 'tbook' AND id = ?").bind(id, c.id).first(); tbNow[c.id] = r0 ? r0.updated : null; tbRow[c.id] = r0; }
          const tooBig = [], hist = [];
          const allowed = c => {
            if (c.kind === 'tbook') return role === 'admin' && (c.base == null || tbNow[c.id] == null || +c.base === tbNow[c.id]);
            if (role === 'admin') return true;
            if (c.kind === 'song' || c.kind === 'file') return role === 'team';
            if (c.kind === 'set') return setAllowed(team, setGrp(c.data), c.id in cur ? cur[c.id] : null);
            if (c.kind === 'deck') return true; /* sermon slides from Pangaral; the lineup change itself is checked above */
            return false; /* team name and groups: editor only */
          };
          ch.forEach((c, i) => {
            if (!['song', 'set', 'file', 'team', 'grp', 'deck', 'sched', 'tbook'].includes(c.kind) || typeof c.id !== 'string' || c.id.length > 40) return;
            if (!allowed(c)) { rejected.push({ kind: c.kind, id: c.id }); return; }
            const data = c.data ? JSON.stringify(c.data) : (c.deleted ? null : "{}");
            if (data && data.length > (c.kind === 'tbook' ? MAX_TBOOK : MAX_ITEM)) { tooBig.push({ kind: c.kind, id: c.id }); return; }
            if (c.kind === 'tbook') hist.push({ c, data });
            st.push(db.prepare(`INSERT INTO items (team, kind, id, data, updated, deleted, seq) VALUES (?, ?, ?, ?, ?, ?, ?)
              ON CONFLICT(team, kind, id) DO UPDATE SET data = excluded.data, updated = excluded.updated, deleted = excluded.deleted, seq = excluded.seq
              WHERE excluded.updated >= items.updated`).bind(id, c.kind, c.id, data, Math.floor(+c.updated || 0), c.deleted ? 1 : 0, now + i));
          });
          if (role === 'admin' && ch.some(c => c.kind === 'team' && c.data && c.data.name)) {
            const n = ch.find(c => c.kind === 'team').data.name;
            st.push(db.prepare('UPDATE teams SET name = ? WHERE id = ?').bind(String(n).slice(0, 80), id));
          }
          /* earlier versions: keep the copy being replaced when the last kept one is 10 minutes older; keep each Publish (snap) */
          for (const { c, data } of hist) {
            if (c.deleted) { st.push(db.prepare('DELETE FROM hist WHERE team = ? AND id = ?').bind(id, c.id)); continue; }
            const old = tbRow[c.id], last = await db.prepare('SELECT MAX(updated) u FROM hist WHERE team = ? AND id = ?').bind(id, c.id).first();
            const lu = last && last.u || 0;
            if (old && !old.deleted && old.data && old.updated - lu >= HIST_GAP) st.push(db.prepare('INSERT OR IGNORE INTO hist (team, id, updated, data) VALUES (?, ?, ?, ?)').bind(id, c.id, old.updated, old.data));
            if (c.snap) st.push(db.prepare('INSERT OR REPLACE INTO hist (team, id, updated, data) VALUES (?, ?, ?, ?)').bind(id, c.id, Math.floor(+c.updated || 0), data));
            st.push(db.prepare('DELETE FROM hist WHERE team = ? AND id = ? AND updated NOT IN (SELECT updated FROM hist WHERE team = ? AND id = ? ORDER BY updated DESC LIMIT ?)').bind(id, c.id, id, c.id, HIST_KEEP));
          }
          if (st.length) await db.batch(st);
          /* pull with 15 s of overlap so a write that finished late is never missed */
          const since = Math.max(0, (+body.since || 0) - 15e6);
          const rs = await db.prepare('SELECT kind, id, data, updated, deleted, seq FROM items WHERE team = ? AND seq > ? ORDER BY seq LIMIT 2000').bind(id, since).all();
          const all = rs.results.map(r => ({ kind: r.kind, id: r.id, data: r.data ? JSON.parse(r.data) : null, updated: r.updated, deleted: !!r.deleted, seq: r.seq }));
          /* a small group sees all songs, but only its own group's lineups */
          const visible = it => it.kind === 'tbook' ? false /* fetched on its own by Takda (GET tbook), never in a sync */ : role !== 'group' || (it.kind === 'set' ? setGrp(it.data) === team.grp : it.kind === 'grp' ? it.id === team.grp : true);
          /* the editor can hide Takda schedules from small groups: those devices get it as removed */
          const items = all.map(it => role === 'group' && it.kind === 'sched' && it.data && it.data.nogrp ? { kind: 'sched', id: it.id, data: null, updated: it.updated, deleted: true, seq: it.seq } : it).filter(visible);
          /* The next pull looks back 15 s before the cursor (see above). Once this pull has covered that window, move the
             cursor up to 15 s before now, so an idle device does not download the last big import again every minute. */
          const more = all.length === 2000;
          const last = all.length ? all[all.length - 1].seq : Math.max(+body.since || 0, 0);
          const cursor = more ? last : Math.max(last, now - 15e6);
          /* what this link was not allowed to change, as the server has it now, so the device can put it back */
          const back = [];
          for (const r of rejected) {
            const row = await db.prepare('SELECT kind, id, data, updated, deleted FROM items WHERE team = ? AND kind = ? AND id = ?').bind(id, r.kind, r.id).first();
            if (r.kind === 'tbook') { back.push(role === 'admin' && row ? { kind: 'tbook', id: r.id, data: row.data ? JSON.parse(row.data) : null, updated: row.updated, deleted: !!row.deleted } : { kind: 'tbook', id: r.id, gone: !row }); continue; }
            back.push(row && visible({ kind: row.kind, id: row.id, data: row.data ? JSON.parse(row.data) : null })
              ? { kind: row.kind, id: row.id, data: row.data ? JSON.parse(row.data) : null, updated: row.updated, deleted: !!row.deleted } : { kind: r.kind, id: r.id, gone: true });
          }
          return json(req, { items, cursor, more, name: team.name, role, grp: team.grp, rejected: back, tooBig, v: WORKER_VERSION });
        }

        /* Takda: the editor's saved schedules (whole data), so any device with the editor link can open and keep working on them */
        if (p[3] === 'tbooks' && req.method === 'GET') {
          if (team.role !== 'admin') return fail(req, 'Only the editor link can do this.', 403);
          const rs = await db.prepare("SELECT id, json_extract(data, '$.name') name, updated FROM items WHERE team = ? AND kind = 'tbook' AND deleted = 0 ORDER BY updated DESC").bind(id).all();
          return json(req, { books: rs.results.map(r => ({ id: r.id, name: r.name || '', updated: r.updated })), v: WORKER_VERSION }, 200, { 'Cache-Control': 'no-store' });
        }
        if (p[3] === 'tbook' && p[4] && p[5] === 'hist' && req.method === 'GET') {
          if (team.role !== 'admin') return fail(req, 'Only the editor link can do this.', 403);
          if (p[6]) {
            const r = await db.prepare('SELECT data, updated FROM hist WHERE team = ? AND id = ? AND updated = ?').bind(id, p[4], +p[6] || 0).first();
            if (!r) return fail(req, 'not found', 404);
            return json(req, { data: JSON.parse(r.data), updated: r.updated }, 200, { 'Cache-Control': 'no-store' });
          }
          const rs = await db.prepare("SELECT updated, json_extract(data, '$.by') by, json_extract(data, '$.pub') pub FROM hist WHERE team = ? AND id = ? ORDER BY updated DESC").bind(id, p[4]).all();
          return json(req, { versions: rs.results.map(r => ({ updated: r.updated, by: r.by || '', pub: !!r.pub })) }, 200, { 'Cache-Control': 'no-store' });
        }
        if (p[3] === 'push') {
          const b = await req.json().catch(() => ({}));
          if (req.method === 'DELETE' && !p[4]) { await db.prepare('DELETE FROM subs WHERE endpoint = ? AND team = ?').bind(String(b.endpoint || ''), id).run(); return json(req, { ok: true }); }
          if (!pushReady(env)) return fail(req, 'Reminders are not set up on the team server yet.', 501);
          if (req.method === 'POST' && !p[4]) {
            const sub = b.sub || {}, ep = String(sub.endpoint || '');
            if (!(env.PUSH_ALLOW_HTTP ? /^https?:\/\// : /^https:\/\//).test(ep) || ep.length > 800 || !sub.keys || !sub.keys.p256dh || !sub.keys.auth) return fail(req, 'bad subscription');
            const name = String(b.name || '').trim().replace(/\s+/g, ' ').slice(0, 60);
            if (!name) return fail(req, 'name needed');
            const n = await db.prepare('SELECT COUNT(*) n FROM subs WHERE team = ?').bind(id).first();
            if (n && n.n >= 2000) return fail(req, 'Too many phones with reminders in this team.', 429);
            const clean = JSON.stringify({ endpoint: ep, keys: { p256dh: String(sub.keys.p256dh).slice(0, 200), auth: String(sub.keys.auth).slice(0, 100) } });
            await db.prepare(`INSERT INTO subs (endpoint, team, role, grp, name, sub, lang, created) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
              ON CONFLICT(endpoint, team) DO UPDATE SET role = excluded.role, grp = excluded.grp, name = excluded.name, sub = excluded.sub, lang = excluded.lang`)
              .bind(ep, id, team.role, team.grp || '', name, clean, b.lang === 'tl' ? 'tl' : 'en', Date.now()).run();
            return json(req, { ok: true });
          }
          if (req.method === 'POST' && p[4] === 'test') {
            const s0 = await db.prepare('SELECT sub, name, lang FROM subs WHERE endpoint = ? AND team = ?').bind(String(b.endpoint || ''), id).first();
            if (!s0) return fail(req, 'not found', 404);
            const L = PUSH_TX[s0.lang === 'tl' ? 'tl' : 'en'];
            const st = await pushSend(env, JSON.parse(s0.sub), { title: L.test, body: L.testB(s0.name), url: '/songs/#/sets', tag: 'test' });
            if (st === 404 || st === 410) { await db.prepare('DELETE FROM subs WHERE endpoint = ?').bind(String(b.endpoint)).run(); return fail(req, 'gone', 410); }
            return json(req, { ok: st >= 200 && st < 300, status: st });
          }
        }
        if (p[3] === 'cal' && req.method === 'POST') {
          const b = await req.json().catch(() => ({}));
          const name = String(b.name || '').trim().replace(/\s+/g, ' ').slice(0, 60);
          if (!name) return fail(req, 'name needed');
          const ex = await db.prepare('SELECT tok FROM cals WHERE team = ? AND name = ? AND role = ? AND grp = ?').bind(id, name, team.role, team.grp || '').first();
          if (ex) return json(req, { tok: ex.tok });
          const n = await db.prepare('SELECT COUNT(*) n FROM cals WHERE team = ?').bind(id).first();
          if (n && n.n >= 1000) return fail(req, 'Too many calendar links in this team.', 429);
          const tok = rid(24);
          await db.prepare('INSERT INTO cals (tok, team, role, grp, name, created) VALUES (?, ?, ?, ?, ?, ?)').bind(tok, id, team.role, team.grp || '', name, Date.now()).run();
          return json(req, { tok });
        }
        if (p[3] === 'tbook' && p[4] && req.method === 'GET') {
          if (team.role !== 'admin') return fail(req, 'Only the editor link can do this.', 403);
          const r = await db.prepare("SELECT data, updated, deleted FROM items WHERE team = ? AND kind = 'tbook' AND id = ?").bind(id, p[4]).first();
          if (!r) return fail(req, 'not found', 404);
          return json(req, { id: p[4], data: r.data ? JSON.parse(r.data) : null, updated: r.updated, deleted: !!r.deleted, v: WORKER_VERSION }, 200, { 'Cache-Control': 'no-store' });
        }

        /* lineups only, so Pangaral can add a sermon to one without pulling every song */
        /* wait until anything in the team changes (long poll, checks every second): devices sync the moment it answers,
           instead of asking every few seconds */
        if (p[3] === 'wait' && req.method === 'GET') {
          const since = Math.max(0, +url.searchParams.get('since') || 0);
          let hit = null;
          for (let i = 0; i < 22; i++) {
            hit = await db.prepare('SELECT seq FROM items WHERE team = ? AND seq > ? LIMIT 1').bind(id, since).first();
            if (hit) break; await sleep(1000);
          }
          return json(req, { changed: !!hit }, 200, { 'Cache-Control': 'no-store' });
        }

        if (p[3] === 'sets' && req.method === 'GET') {
          const rs = await db.prepare("SELECT id, data, updated FROM items WHERE team = ? AND kind = 'set' AND deleted = 0").bind(id).all();
          const sets = rs.results.map(r => ({ id: r.id, data: r.data ? JSON.parse(r.data) : {}, updated: r.updated }))
            .filter(x => team.role !== 'group' || setGrp(x.data) === team.grp);
          return json(req, { sets, role: team.role });
        }

        if (p[3] === 'out' && req.method === 'POST') {
          const b = await req.json().catch(() => ({}));
          const code = String(b.code || '');
          if (!/^[A-Za-z0-9]{10,32}$/.test(code)) return fail(req, 'bad code');
          const st = JSON.stringify(b.state == null ? null : b.state);
          if (st.length > 20000) return fail(req, 'too big', 413);
          const own = await db.prepare('SELECT team FROM outs WHERE code = ?').bind(code).first();
          if (own && own.team !== id) return fail(req, 'not your link', 403);
          await db.prepare('INSERT INTO outs (code, team, state, v, updated) VALUES (?, ?, ?, 1, ?) ON CONFLICT(code) DO UPDATE SET state = excluded.state, v = outs.v + 1, updated = excluded.updated').bind(code, id, st, Date.now()).run();
          const r = await db.prepare('SELECT v FROM outs WHERE code = ?').bind(code).first();
          return json(req, { v: r.v });
        }

        if (p[3] === 'live' && req.method === 'POST') {
          const b = await req.json().catch(() => ({}));
          const sid = String(b.sid || '');
          const sh = await db.prepare('SELECT team FROM shares WHERE sid = ?').bind(sid).first();
          if (!sh || sh.team !== id) return fail(req, 'not your link', 403);
          if (team.role === 'group' && !(await groupOwnsShare(db, team, sid))) return fail(req, 'not your group', 403);
          const st = b.state || {};
          const clean = JSON.stringify({ on: !!st.on, i: Math.max(0, Math.min(200, +st.i || 0)), song: String(st.song || '').slice(0, 40), sec: Math.max(-1, Math.min(200, st.sec == null ? -1 : +st.sec)), t: Date.now() });
          await db.prepare('INSERT INTO live (sid, state, v, updated) VALUES (?, ?, 1, ?) ON CONFLICT(sid) DO UPDATE SET state = excluded.state, v = live.v + 1, updated = excluded.updated').bind(sid, clean, Date.now()).run();
          const r = await db.prepare('SELECT v FROM live WHERE sid = ?').bind(sid).first();
          return json(req, { v: r.v });
        }

        if (p[3] === 'lib') {
          const cur = isCurator(env, id);
          if (req.method === 'GET') return json(req, { curator: cur, team: id });
          if (!cur) return fail(req, 'Only the library curator can publish. Add this team ID to CURATOR_TEAMS in the worker settings.', 403);
          if (req.method === 'POST') {
            const b = await req.json().catch(() => ({}));
            const rights = RIGHTS.includes(b.rights) ? b.rights : 'details';
            const sg = b.song || {};
            const sid = String(sg.id || '').replace(/[^A-Za-z0-9_-]/g, '').slice(0, 40);
            if (!sid || !String(sg.title || '').trim()) return fail(req, 'The song needs a title.');
            const d = { id: sid, title: String(sg.title).slice(0, 200), artist: String(sg.artist || '').slice(0, 200), key: String(sg.key || '').slice(0, 8),
              capo: +sg.capo || 0, tempo: String(sg.tempo || '').slice(0, 8), time: String(sg.time || '').slice(0, 8), tags: String(sg.tags || '').slice(0, 300),
              ccli: String(sg.ccli || '').slice(0, 20), flow: String(sg.flow || '').slice(0, 200), lang: String(b.lang || sg.lang || '').slice(0, 20),
              credit: String(b.credit || '').slice(0, 300) };
            if (rights !== 'details') { d.body = String(sg.body || '').slice(0, 60000); d.notes = String(sg.notes || '').slice(0, 2000); }
            const now = Date.now();
            await db.prepare('INSERT INTO lib (id, data, rights, team, added, updated) VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT(id) DO UPDATE SET data = excluded.data, rights = excluded.rights, updated = excluded.updated')
              .bind(sid, JSON.stringify(d), rights, id, now, now).run();
            return json(req, { ok: true, id: sid, updated: now });
          }
          if (req.method === 'DELETE' && p[4]) {
            await db.prepare('DELETE FROM lib WHERE id = ?').bind(p[4]).run();
            return json(req, { ok: true });
          }
        }

        if (p[3] === 'reports' || p[3] === 'admin') {
          if (!isCurator(env, id)) return fail(req, 'curator only', 403);
          if (p[3] === 'reports' && req.method === 'GET') {
            const rs = await db.prepare('SELECT id, kind, ref, reason, details, contact, created FROM reports ORDER BY created DESC LIMIT 200').all();
            return json(req, { reports: rs.results });
          }
          if (p[3] === 'reports' && req.method === 'DELETE' && p[4]) {
            await db.prepare('DELETE FROM reports WHERE id = ?').bind(+p[4]).run();
            return json(req, { ok: true });
          }
          if (p[3] === 'admin' && p[4] === 'shares' && p[5] && req.method === 'DELETE') {
            await db.batch([db.prepare('DELETE FROM shares WHERE sid = ?').bind(p[5]), db.prepare('DELETE FROM live WHERE sid = ?').bind(p[5])]);
            return json(req, { ok: true });
          }
        }

        if (p[3] === 'keys') {
          if (team.role !== 'admin') return fail(req, 'Only the editor link can do this.', 403);
          if (req.method === 'GET') {
            const rs = await db.prepare('SELECT role, grp, key, created FROM keys WHERE team = ? ORDER BY created').bind(id).all();
            return json(req, { keys: rs.results });
          }
          if (req.method === 'POST') {
            const b = await req.json().catch(() => ({}));
            const role = b.role === 'group' ? 'group' : 'team', grp = role === 'group' ? String(b.grp || '').slice(0, 40) : '';
            if (role === 'group' && !/^[A-Za-z0-9_-]{2,40}$/.test(grp)) return fail(req, 'bad group');
            const key = rid(22);
            await db.prepare('INSERT INTO keys (team, role, grp, key, keyhash, created) VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT(team, role, grp) DO UPDATE SET key = excluded.key, keyhash = excluded.keyhash')
              .bind(id, role, grp, key, await sha(key), Date.now()).run();
            return json(req, { key, role, grp });
          }
          if (req.method === 'DELETE' && p[4]) {
            await db.prepare('DELETE FROM keys WHERE team = ? AND role = ? AND grp = ?').bind(id, p[4], p[5] || '').run();
            return json(req, { ok: true });
          }
        }

        if (p[3] === 'rekey' && req.method === 'POST') {
          if (team.role !== 'admin') return fail(req, 'Only the editor link can do this.', 403);
          const key = rid(22);
          await db.prepare('UPDATE teams SET keyhash = ? WHERE id = ?').bind(await sha(key), id).run();
          return json(req, { key });
        }

        if (p[3] === 'shares') {
          if (req.method === 'GET' && p.length === 4) {
            const rs = await db.prepare('SELECT sid, kind, ref, created FROM shares WHERE team = ? ORDER BY created').bind(id).all();
            let shares = rs.results;
            if (team.role === 'group') { const own = []; for (const s of shares) if (s.kind === 'set' && await groupOwnsSet(db, team, s.ref)) own.push(s); shares = own; }
            return json(req, { shares });
          }
          if (req.method === 'POST' && p.length === 4) {
            const b = await req.json().catch(() => ({}));
            const kind = ['book', 'song'].includes(b.kind) ? b.kind : 'set', ref = kind === 'book' ? '' : String(b.ref || '').slice(0, 40);
            if (team.role === 'group' && (kind !== 'set' || !(await groupOwnsSet(db, team, ref)))) return fail(req, 'A small group link can only share its own lineups.', 403);
            const ex = await db.prepare('SELECT sid FROM shares WHERE team = ? AND kind = ? AND ref = ?').bind(id, kind, ref).first();
            if (ex) return json(req, { sid: ex.sid });
            const sid = rid(9);
            await db.prepare('INSERT INTO shares (sid, team, kind, ref, created) VALUES (?, ?, ?, ?, ?)').bind(sid, id, kind, ref, Date.now()).run();
            return json(req, { sid });
          }
          if (req.method === 'DELETE' && p[4]) {
            if (team.role === 'group' && !(await groupOwnsShare(db, team, p[4]))) return fail(req, 'not your group', 403);
            await db.prepare('DELETE FROM shares WHERE team = ? AND sid = ?').bind(id, p[4]).run();
            return json(req, { ok: true });
          }
        }

        if (p[3] === 'f' && p[4] && p[5] != null) {
          const fid = p[4], part = parseInt(p[5], 10);
          if (!/^[A-Za-z0-9_-]{4,40}$/.test(fid) || !(part >= 0 && part < MAX_PARTS)) return fail(req, 'bad file');
          if (req.method !== 'GET' && team.role === 'group') return fail(req, 'A small group link cannot change files.', 403);
          if (req.method === 'PUT') {
            const buf = await req.arrayBuffer();
            if (buf.byteLength > MAX_PART) return fail(req, 'file piece too big', 413);
            await db.batch([
              db.prepare('INSERT INTO files (team, fid, part, data) VALUES (?, ?, ?, ?) ON CONFLICT(team, fid, part) DO UPDATE SET data = excluded.data').bind(id, fid, part, new Uint8Array(buf)),
              db.prepare('INSERT OR IGNORE INTO fileseen (team, fid, added) VALUES (?, ?, ?)').bind(id, fid, Date.now())
            ]);
            return json(req, { ok: true });
          }
          if (req.method === 'GET') {
            const r = await db.prepare('SELECT data FROM files WHERE team = ? AND fid = ? AND part = ?').bind(id, fid, part).first();
            if (!r) return fail(req, 'not found', 404);
            const bytes = r.data instanceof ArrayBuffer ? new Uint8Array(r.data) : new Uint8Array(r.data);
            return new Response(bytes, { headers: { 'Content-Type': 'application/octet-stream', 'Cache-Control': 'private, max-age=31536000, immutable', ...cors(req) } });
          }
          if (req.method === 'DELETE') {
            /* only a PDF that no song still uses: a song is never left without its PDF */
            if (await fileInUse(db, id, fid)) return json(req, { ok: false, inUse: true }, 409);
            await db.batch([
              db.prepare('DELETE FROM files WHERE team = ? AND fid = ?').bind(id, fid),
              db.prepare('DELETE FROM fileseen WHERE team = ? AND fid = ?').bind(id, fid)
            ]);
            return json(req, { ok: true });
          }
        }
      }
      return fail(req, 'not found', 404);
    } catch (e) {
      return fail(req, 'Server error: ' + (e && e.message || e), 500);
    }
  },
  /* the nightly backup: Worker › Settings › Triggers › Cron Triggers, e.g. "0 19 * * *" (3 AM Manila) */
  async scheduled(event, env, ctx) {
    /* a daytime run (Manila) sends the 3-day reminders; the 3 AM run does the clean-up and backup */
    const when = event.scheduledTime || Date.now(), mh = (new Date(when).getUTCHours() + 8) % 24;
    if (mh >= 6 && mh <= 21) { try { console.log('reminders ' + JSON.stringify(await runReminders(env, when))); } catch (e) { console.log('reminders failed: ' + (e && e.message || e)); } return; }
    /* once a week, Monday 3 AM Manila (the Sunday 19:00 UTC run), after the Sunday services: remove PDFs no song uses */
    if (new Date(event.scheduledTime || Date.now()).getUTCDay() === 0 || String(env.CLEAN_DAILY || '') === '1') {
      try { console.log('pdf clean-up ' + JSON.stringify(await cleanFiles(env.DB))); }
      catch (e) { console.log('pdf clean-up failed: ' + (e && e.message || e)); }
    }
    const r = await runBackup(env, 'cron ' + (event.cron || ''));
    console.log('backup ' + r.prefix + ' ' + JSON.stringify(r.tables) + ' in ' + r.ms + ' ms');
  }
};
