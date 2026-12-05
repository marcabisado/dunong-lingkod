/* Lyrics & Chords team links (Dunong Agapay) — Cloudflare Worker + D1.
   Made by Dunong (https://dunong.org).

   Needs one D1 database bound as DB. The tables are made on the first request.
   Routes (all under /api):
     POST   /api/teams                      {name}            -> {id, key}      make a team
     POST   /api/t/:id/sync                 {since, changes}  -> {items, cursor} push and pull songs, setlists, file info
     POST   /api/t/:id/rekey                                  -> {key}          new team link (old one stops working)
     GET    /api/t/:id/shares                                 -> {shares}
     POST   /api/t/:id/shares               {kind, ref}       -> {sid}          kind: "set" (one setlist) or "book" (all songs)
     DELETE /api/t/:id/shares/:sid
     PUT    /api/t/:id/f/:fid/:part         raw bytes                           PDF pieces (up to 1.5 MB each)
     GET    /api/t/:id/f/:fid/:part
     GET    /api/s/:sid                                       -> setlist or song book, read-only, no key
   Team calls send the team key as "Authorization: Bearer KEY". Only a SHA-256 of the key is stored. */

const ORIGINS = ['https://agapay.dunong.org', 'https://lingkod.dunong.org'];
const MAX_ITEM = 200000, MAX_CHANGES = 300, MAX_PART = 1600000, MAX_PARTS = 4, TEAMS_PER_IP_DAY = 20;

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS teams (id TEXT PRIMARY KEY, name TEXT, keyhash TEXT NOT NULL, created INTEGER)`,
  `CREATE TABLE IF NOT EXISTS items (team TEXT NOT NULL, kind TEXT NOT NULL, id TEXT NOT NULL, data TEXT, updated INTEGER NOT NULL, deleted INTEGER DEFAULT 0, seq INTEGER NOT NULL, PRIMARY KEY (team, kind, id))`,
  `CREATE INDEX IF NOT EXISTS items_seq ON items (team, seq)`,
  `CREATE TABLE IF NOT EXISTS shares (sid TEXT PRIMARY KEY, team TEXT NOT NULL, kind TEXT NOT NULL, ref TEXT, created INTEGER)`,
  `CREATE INDEX IF NOT EXISTS shares_team ON shares (team)`,
  `CREATE TABLE IF NOT EXISTS files (team TEXT NOT NULL, fid TEXT NOT NULL, part INTEGER NOT NULL, data BLOB, PRIMARY KEY (team, fid, part))`,
  `CREATE TABLE IF NOT EXISTS rate (ip TEXT NOT NULL, day TEXT NOT NULL, n INTEGER, PRIMARY KEY (ip, day))`
];
let ready = false;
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

async function auth(req, db, id) {
  const h = req.headers.get('Authorization') || '';
  const key = h.startsWith('Bearer ') ? h.slice(7).trim() : '';
  if (!key || !/^[A-Za-z0-9]{6,32}$/.test(id)) return null;
  const row = await db.prepare('SELECT id, name, keyhash FROM teams WHERE id = ?').bind(id).first();
  if (!row || row.keyhash !== await sha(key)) return null;
  return row;
}

export default {
  async fetch(req, env) {
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(req) });
    const url = new URL(req.url);
    const p = url.pathname.replace(/\/+$/, '').split('/').filter(Boolean);
    if (p[0] !== 'api') return json(req, { ok: true, app: 'Dunong Lyrics & Chords' });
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

      /* public, read-only setlist or song book */
      if (p[1] === 's' && p.length === 3 && req.method === 'GET') {
        const sh = await db.prepare('SELECT team, kind, ref FROM shares WHERE sid = ?').bind(p[2]).first();
        if (!sh) return fail(req, 'not found', 404);
        const team = await db.prepare('SELECT name FROM teams WHERE id = ?').bind(sh.team).first();
        const pick = s => ({ id: s.id, title: s.title || '', artist: s.artist || '', key: s.key || '', capo: s.capo || 0, body: s.body || '' });
        const cache = { 'Cache-Control': 'public, max-age=15' };
        if (sh.kind === 'set') {
          const set = await db.prepare("SELECT data, updated FROM items WHERE team = ? AND kind = 'set' AND id = ? AND deleted = 0").bind(sh.team, sh.ref).first();
          if (!set) return fail(req, 'not found', 404);
          const sd = JSON.parse(set.data);
          const ids = [...new Set((sd.items || []).map(i => i.song))].slice(0, 100);
          const songs = {};
          if (ids.length) {
            const q = `SELECT id, data, updated FROM items WHERE team = ? AND kind = 'song' AND deleted = 0 AND id IN (${ids.map(() => '?').join(',')})`;
            const rs = await db.prepare(q).bind(sh.team, ...ids).all();
            let up = set.updated;
            for (const r of rs.results) { songs[r.id] = pick(JSON.parse(r.data)); up = Math.max(up, r.updated); }
            set.updated = up;
          }
          const list = (sd.items || []).filter(i => songs[i.song]).map(i => ({ ...songs[i.song], setKey: i.key || '', note: i.note || '' }));
          return json(req, { kind: 'set', team: team ? team.name : '', name: sd.name || '', date: sd.date || '', songs: list, updated: set.updated }, 200, cache);
        }
        const rs = await db.prepare("SELECT data, updated FROM items WHERE team = ? AND kind = 'song' AND deleted = 0").bind(sh.team).all();
        let up = 0; const list = rs.results.map(r => { up = Math.max(up, r.updated); return pick(JSON.parse(r.data)); })
          .sort((a, b) => a.title.localeCompare(b.title));
        return json(req, { kind: 'book', team: team ? team.name : '', name: team ? team.name : '', songs: list, updated: up }, 200, cache);
      }

      /* team routes */
      if (p[1] === 't' && p[2]) {
        const team = await auth(req, db, p[2]);
        if (!team) return fail(req, 'This team link is not valid anymore.', 401);
        const id = team.id;

        if (p[3] === 'sync' && req.method === 'POST') {
          const body = await req.json().catch(() => null);
          if (!body) return fail(req, 'bad request');
          const ch = Array.isArray(body.changes) ? body.changes : [];
          if (ch.length > MAX_CHANGES) return fail(req, 'too many changes at once');
          const now = Date.now() * 1000; const st = [];
          ch.forEach((c, i) => {
            if (!['song', 'set', 'file', 'team'].includes(c.kind) || typeof c.id !== 'string' || c.id.length > 40) return;
            const data = c.deleted ? null : JSON.stringify(c.data || {});
            if (data && data.length > MAX_ITEM) return;
            st.push(db.prepare(`INSERT INTO items (team, kind, id, data, updated, deleted, seq) VALUES (?, ?, ?, ?, ?, ?, ?)
              ON CONFLICT(team, kind, id) DO UPDATE SET data = excluded.data, updated = excluded.updated, deleted = excluded.deleted, seq = excluded.seq
              WHERE excluded.updated >= items.updated`).bind(id, c.kind, c.id, data, Math.floor(+c.updated || 0), c.deleted ? 1 : 0, now + i));
          });
          if (ch.some(c => c.kind === 'team' && c.data && c.data.name)) {
            const n = ch.find(c => c.kind === 'team').data.name;
            st.push(db.prepare('UPDATE teams SET name = ? WHERE id = ?').bind(String(n).slice(0, 80), id));
          }
          if (st.length) await db.batch(st);
          /* pull with 15 s of overlap so a write that finished late is never missed */
          const since = Math.max(0, (+body.since || 0) - 15e6);
          const rs = await db.prepare('SELECT kind, id, data, updated, deleted, seq FROM items WHERE team = ? AND seq > ? ORDER BY seq LIMIT 2000').bind(id, since).all();
          const items = rs.results.map(r => ({ kind: r.kind, id: r.id, data: r.data ? JSON.parse(r.data) : null, updated: r.updated, deleted: !!r.deleted, seq: r.seq }));
          const cursor = items.length ? items[items.length - 1].seq : Math.max(+body.since || 0, 0);
          return json(req, { items, cursor, more: items.length === 2000, name: team.name });
        }

        if (p[3] === 'rekey' && req.method === 'POST') {
          const key = rid(22);
          await db.prepare('UPDATE teams SET keyhash = ? WHERE id = ?').bind(await sha(key), id).run();
          return json(req, { key });
        }

        if (p[3] === 'shares') {
          if (req.method === 'GET' && p.length === 4) {
            const rs = await db.prepare('SELECT sid, kind, ref, created FROM shares WHERE team = ? ORDER BY created').bind(id).all();
            return json(req, { shares: rs.results });
          }
          if (req.method === 'POST' && p.length === 4) {
            const b = await req.json().catch(() => ({}));
            const kind = b.kind === 'book' ? 'book' : 'set', ref = kind === 'set' ? String(b.ref || '').slice(0, 40) : '';
            const ex = await db.prepare('SELECT sid FROM shares WHERE team = ? AND kind = ? AND ref = ?').bind(id, kind, ref).first();
            if (ex) return json(req, { sid: ex.sid });
            const sid = rid(9);
            await db.prepare('INSERT INTO shares (sid, team, kind, ref, created) VALUES (?, ?, ?, ?, ?)').bind(sid, id, kind, ref, Date.now()).run();
            return json(req, { sid });
          }
          if (req.method === 'DELETE' && p[4]) {
            await db.prepare('DELETE FROM shares WHERE team = ? AND sid = ?').bind(id, p[4]).run();
            return json(req, { ok: true });
          }
        }

        if (p[3] === 'f' && p[4] && p[5] != null) {
          const fid = p[4], part = parseInt(p[5], 10);
          if (!/^[A-Za-z0-9_-]{4,40}$/.test(fid) || !(part >= 0 && part < MAX_PARTS)) return fail(req, 'bad file');
          if (req.method === 'PUT') {
            const buf = await req.arrayBuffer();
            if (buf.byteLength > MAX_PART) return fail(req, 'file piece too big', 413);
            await db.prepare('INSERT INTO files (team, fid, part, data) VALUES (?, ?, ?, ?) ON CONFLICT(team, fid, part) DO UPDATE SET data = excluded.data').bind(id, fid, part, new Uint8Array(buf)).run();
            return json(req, { ok: true });
          }
          if (req.method === 'GET') {
            const r = await db.prepare('SELECT data FROM files WHERE team = ? AND fid = ? AND part = ?').bind(id, fid, part).first();
            if (!r) return fail(req, 'not found', 404);
            const bytes = r.data instanceof ArrayBuffer ? new Uint8Array(r.data) : new Uint8Array(r.data);
            return new Response(bytes, { headers: { 'Content-Type': 'application/octet-stream', 'Cache-Control': 'private, max-age=31536000, immutable', ...cors(req) } });
          }
          if (req.method === 'DELETE') {
            await db.prepare('DELETE FROM files WHERE team = ? AND fid = ?').bind(id, fid).run();
            return json(req, { ok: true });
          }
        }
      }
      return fail(req, 'not found', 404);
    } catch (e) {
      return fail(req, 'Server error: ' + (e && e.message || e), 500);
    }
  }
};
