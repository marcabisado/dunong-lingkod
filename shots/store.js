/* Shot List Maker · data on this phone, and the link to the team server. Made by Dunong (https://dunong.org).
   The ONLY file that reads or saves events or talks to the server (tools/shots-api/). Rules are in model.js.

   localStorage:
     shots-index    [event ids]
     shots-e-<id>   the event. For a shared event: the last copy the server confirmed.
     shots-r-<id>   only for shared events: { role:'team'|'view', key, rev, q:[[n, op], …], fresh }
                    q = changes made here that the server has not confirmed yet (no signal). What people see is copy + q.
                    { draft:key } = sharing did not finish; { gone:true } = deleted for everyone, now an ordinary event here.
     shots-me       first name used for ticks
     shots-kids     event ids where the photo-permission reminder was closed */
(function () {
  'use strict';
  const T = window.ShotTemplates, M = window.ShotModel, API = (window.SHOTS_API || 'https://shots-api.dunong.org').replace(/\/$/, '');
  const INDEX = 'shots-index', KEY = id => 'shots-e-' + id, REM = id => 'shots-r-' + id;
  const fail = code => { const e = new Error(code); e.code = code; return e };
  const read = k => { try { return JSON.parse(localStorage.getItem(k)) } catch (e) { return null } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)) } catch (e) { throw fail('storage') } };
  const drop = k => { try { localStorage.removeItem(k) } catch (e) { } };
  const list = k => { const a = read(k); return Array.isArray(a) ? a.filter(M.okId) : [] };
  const addIndex = id => write(INDEX, [id].concat(list(INDEX).filter(x => x !== id)));

  const base = id => { if (!M.okId(id)) return null; const e = read(KEY(id)); return e && typeof e === 'object' && e.id === id ? M.cleanEvent(e) : null };
  /* the server link of an event, or null when it is only on this phone */
  function remote(id) { const r = read(REM(id)); return r && typeof r === 'object' && r.role && typeof r.key === 'string' ? Object.assign({ rev: 0 }, r, { q: Array.isArray(r.q) ? r.q : [] }) : null }
  function load(id) {
    let ev = base(id); if (!ev) return null; const r = remote(id), raw = r || read(REM(id));
    if (r && r.q.length) ev = M.apply(ev, r.q.map(x => x[1]), Date.now()).ev;
    ev.kidsOk = list('shots-kids').includes(id);
    ev.shared = r ? { role: r.role, waiting: r.q.length } : null; ev.gone = !!(raw && raw.gone);
    return ev;
  }
  const watchers = []; const emit = id => watchers.forEach(f => f(id));

  /* every change goes through here: save on the phone first, then send */
  async function change(id, ops) {
    const b = base(id), r = remote(id); if (!b) throw fail('missing'); if (r && r.role !== 'team') throw fail('view');
    let cur = load(id); const now = Date.now();
    for (const op of ops) { const c = M.check(cur, op); if (c) throw fail(c); cur = M.apply(cur, [op], now).ev }
    if (r) { r.q.push(...ops.map(op => [M.uid(8), op])); write(REM(id), r); flush(id) }
    else write(KEY(id), M.apply(b, ops, now).ev);
    return load(id);
  }
  async function save(info, shots, segments) {
    if (!M.txt(info.name, 1)) throw fail('name');
    const now = Date.now(), id = M.uid(22);
    write(KEY(id), M.cleanEvent({ id, type: info.type, name: info.name, date: info.date, venue: info.venue, church: info.church, segments, createdAt: now, lastActivityAt: now,
      shots: shots.map((s, i) => Object.assign({}, s, { id: M.uid(12), pos: i + 1, updatedAt: now })) }));
    try { addIndex(id) } catch (e) { drop(KEY(id)); throw e }
    return load(id);
  }

  /* ---------- server ---------- */
  async function call(method, path, key, body) {
    const c = new AbortController(), t = setTimeout(() => c.abort(), 15000); let r, j;
    try {
      r = await fetch(API + '/api/e/' + path, { method, signal: c.signal, cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer',
        headers: Object.assign({ authorization: 'Bearer ' + key }, body ? { 'content-type': 'application/json' } : {}), body: body ? JSON.stringify(body) : undefined });
      j = await r.json();
    } catch (e) { throw fail('net') } finally { clearTimeout(t) }
    if (r.ok) return j;
    throw fail(['gone', 'rate', 'view', 'big', 'taken', 'bad'].includes(j && j.error) ? j.error : 'net');
  }
  /* Take the server's answer: a whole event, or the ops that lead from our copy to the next one. sent = q entries it confirmed. */
  function take(id, m, sent) {
    const r = remote(id), b = base(id); if (!r || !b) return true;
    let ok = true;
    if (m.rev > r.rev || (m.event && m.rev === r.rev)) {
      if (m.event) { write(KEY(id), M.cleanEvent(Object.assign({}, m.event, { id }))); r.rev = m.rev }
      else if (m.ops && m.rev === r.rev + 1) { write(KEY(id), M.apply(b, m.ops, m.now).ev); r.rev = m.rev }
      else ok = false;                       /* missed something: ask for the whole event */
    }
    if (m.role) r.role = m.role;
    if (sent) { const s = new Set(sent); r.q = r.q.filter(x => !s.has(x[0])); delete r.fresh }
    write(REM(id), r); return ok;
  }
  /* Deleted for everyone (or 12 months unused): keep what this phone has as an ordinary event. */
  function gone(id) { const ev = load(id); if (ev && ev.shared) { write(KEY(id), M.cleanEvent(ev)); write(REM(id), { gone: true }) } if (live.id === id) close(); emit(id) }

  const busy = {}; let retryT;
  async function flush(id) {
    if (busy[id]) return busy[id];
    return busy[id] = (async () => {
      for (;;) {
        const r = remote(id); if (!r || r.role !== 'team' || !(r.q.length || r.fresh)) return true;
        try {
          if (r.fresh) { const m = await call('POST', id, r.key, { event: base(id) }); take(id, m, []); emit(id); continue }
          const part = r.q.slice(0, 100), m = await call('POST', id + '/ops', r.key, { rev: r.rev, ops: part.map(x => x[1]) });
          if (!m.event) m.ops = part.map(x => x[1]);
          if (!take(id, m, part.map(x => x[0]))) await pull(id);
          emit(id);
        } catch (e) {
          if (e.code === 'gone') { gone(id); return false }
          if (e.code === 'view') { r.role = 'view'; r.q = []; write(REM(id), r); emit(id); return false }
          if (e.code === 'bad' || e.code === 'big') { const n = remote(id); if (!n) return false; n.q = n.q.slice(100); n.rev = 0; write(REM(id), n); await pull(id).catch(() => 0); emit(id); return false }  /* never sendable: drop it instead of blocking the rest */
          clearTimeout(retryT); retryT = setTimeout(flushAll, 15000); emit(id); return false;
        }
      }
    })().finally(() => { delete busy[id] });
  }
  const flushAll = () => list(INDEX).forEach(id => { const r = remote(id); if (r && (r.q.length || r.fresh)) flush(id) });
  async function pull(id) {
    const r = remote(id); if (!r || r.fresh) return;
    try { const m = await call('GET', id + '?rev=' + r.rev, r.key), was = r.rev + r.role; take(id, m); const n = remote(id); if (n && n.rev + n.role !== was) emit(id) }
    catch (e) { if (e.code === 'gone') gone(id); else throw e }
  }

  /* ---------- live link for the event on screen ---------- */
  const live = { id: '', ws: null, on: false, wait: 1000, t: 0, beat: 0, pong: 0 };
  const setOn = v => { if (live.on !== v) { live.on = v; emit(live.id) } };
  function close() { clearTimeout(live.t); clearInterval(live.beat); const w = live.ws; live.id = ''; live.ws = null; live.on = false; if (w) { w.onclose = w.onmessage = null; w.close() } }
  function again() {
    clearInterval(live.beat); clearTimeout(live.t); if (live.ws) { live.ws.onclose = live.ws.onmessage = null; live.ws.close(); live.ws = null }
    if (!live.id) return; setOn(false); const id = live.id;
    if (document.hidden) return;             /* visibilitychange connects again */
    live.t = setTimeout(() => { pull(id).catch(() => 0); connect() }, live.wait * (0.7 + Math.random() * 0.6)); live.wait = Math.min(live.wait * 2, 30000);
  }
  function connect() {
    const id = live.id, r = id && remote(id); if (!r || live.ws) return;
    if (r.fresh) { live.t = setTimeout(connect, 2000); return }
    let w; try { w = live.ws = new WebSocket(API.replace(/^http/, 'ws') + '/api/e/' + id + '/ws?rev=' + r.rev, ['shots', r.key]) } catch (e) { return again() }
    live.pong = Date.now();
    w.onmessage = e => {
      live.pong = Date.now(); if (e.data === 'pong') return;
      let m; try { m = JSON.parse(e.data) } catch (x) { return } if (m.gone) return gone(id);
      live.wait = 1000; const was = live.on; live.on = true;
      try { if (!take(id, m)) pull(id).catch(() => 0) } catch (x) { }
      if (!was) flush(id); emit(id);
    };
    w.onclose = again;
    live.beat = setInterval(() => { if (Date.now() - live.pong > 45000) again(); else if (w.readyState === 1) w.send('ping') }, 20000);
  }
  document.addEventListener('visibilitychange', () => { if (!document.hidden) { flushAll(); if (live.id) { live.wait = 1000; if (live.ws && live.ws.readyState === 1 && Date.now() - live.pong < 25000) live.ws.send('ping'); else { again(); clearTimeout(live.t); pull(live.id).catch(() => 0); connect() } } } });
  addEventListener('online', () => { flushAll(); if (live.id) { live.wait = 300; again() } });
  addEventListener('offline', () => { if (live.id) again() });
  addEventListener('storage', e => { const k = e.key || ''; if (k === INDEX) emit(''); else if (/^shots-[er]-/.test(k)) emit(k.slice(8)) });

  window.ShotStore = {
    MAX: M.MAX, cleanLink: M.cleanLink,
    async list() { return list(INDEX).map(load).filter(Boolean).sort((a, b) => b.lastActivityAt - a.lastActivityAt) },
    async get(id) { return load(id) },
    /* info: { type, name, date, church, venue } */
    async create(info) { return save(info, T.shots(info.type), T.segments(info.type)) },
    /* same list, fresh ticks, only on this phone until shared */
    async duplicate(id, info) {
      const o = load(id); if (!o) throw fail('missing');
      return save(Object.assign({ type: o.type }, info), o.shots.map(s => Object.assign({}, s, { status: 'pending', capturedBy: '', capturedAt: 0, link: '', note: '' })), o.segments);
    },
    async updateEvent(id, patch) { return change(id, [{ t: 'ev', p: patch }]) },
    async kidsOk(id) { write('shots-kids', [id].concat(list('shots-kids')).slice(0, 200)) },
    async addShot(id, shot) {
      const ev = load(id); if (!ev) throw fail('missing');
      return change(id, [{ t: 'add', s: Object.assign({}, shot, { id: shot.id || M.uid(12), pos: 'pos' in shot ? shot.pos : Math.max(0, ...ev.shots.map(s => s.pos)) + 1 }) }]);
    },
    async tick(id, sid, by) { return change(id, [{ t: 'tick', id: sid, by: M.txt(by, M.MAX.person), at: Date.now() }]) },
    /* the shots nobody captured: pending becomes missed */
    async miss(id, sids) { return change(id, sids.map(s => ({ t: 'miss', id: s }))) },
    /* patches: [[shotId, patch], …]. Send only what really changed, so two people can edit the same shot. */
    async updateShots(id, patches) { return change(id, patches.map(([sid, p]) => ({ t: 'set', id: sid, p }))) },
    async removeShot(id, sid) { return change(id, [{ t: 'del', id: sid }]) },
    /* dir -1 or 1, inside the shot's own segment: gives it a place between two others */
    async moveShot(id, sid, dir) {
      const ev = load(id), a = ev ? ev.shots : [], s = a.find(x => x.id === sid); if (!s) throw fail('missing');
      const g = a.filter(x => x.segment === s.segment), o = g[g.indexOf(s) + dir]; if (!o) return ev;
      const next = a.filter(x => x !== s)[a.filter(x => x !== s).indexOf(o) + dir], pos = next ? (o.pos + next.pos) / 2 : o.pos + dir;
      if (pos !== o.pos && !(next && pos === next.pos)) return change(id, [{ t: 'set', id: sid, p: { pos } }]);
      const l = a.filter(x => x !== s); l.splice(l.indexOf(o) + (dir > 0 ? 1 : 0), 0, s);   /* no room left between them: number everything again */
      return change(id, l.map((x, i) => ({ t: 'set', id: x.id, p: { pos: i + 1 } })));
    },
    /* everyone = delete it on the server too (team link only) */
    async remove(id, everyone) {
      const r = remote(id);
      if (everyone && r) { try { await call('DELETE', id, r.key) } catch (e) { if (e.code !== 'gone') throw e } }
      if (live.id === id) close(); write(INDEX, list(INDEX).filter(x => x !== id)); drop(KEY(id)); drop(REM(id));
    },

    /* put an event of this phone on the server; safe to try again when the signal drops halfway */
    async share(id) {
      if (!base(id)) throw fail('missing'); if (remote(id)) return load(id);
      const old = read(REM(id)) || {}, key = okDraft(old.draft) ? old.draft : M.uid(32), b = base(id);
      write(REM(id), { draft: key }); const m = await call('POST', id, key, { event: b });
      /* anything changed here while sending is kept: compare with what was sent */
      const nowB = base(id); write(REM(id), { role: 'team', key, rev: m.rev, q: [] }); write(KEY(id), m.event ? M.cleanEvent(Object.assign({}, m.event, { id })) : b);
      if (JSON.stringify(nowB) !== JSON.stringify(b)) await change(id, diff(b, nowB));
      emit(id); return load(id);
    },
    /* open a team or view-only link */
    async join(id, key) {
      if (!M.okId(id) || !okDraft(key)) throw fail('gone');
      const r = remote(id); if (r && (r.key === key || r.role === 'team')) { const same = r.key === key; if (same || await M.viewKey(r.key) === key) { addIndex(id); return load(id) } }
      const m = await call('GET', id + '?rev=0', key); if (r && r.role === 'team' && m.role !== 'team') return load(id);
      write(KEY(id), M.cleanEvent(Object.assign({}, m.event, { id }))); write(REM(id), { role: m.role, key, rev: m.rev, q: [] }); addIndex(id); return load(id);
    },
    /* { team, view }: the paths after /shots/ ; people with the view-only link get only that one */
    async links(id) {
      const r = remote(id); if (!r) return null;
      return r.role === 'team' ? { team: '#/t/' + id + '/' + r.key, view: '#/v/' + id + '/' + await M.viewKey(r.key) } : { view: '#/v/' + id + '/' + r.key };
    },
    /* keep this event live while it is on screen; '' = none */
    live(id) { if (live.id === id) return; close(); if (id && remote(id)) { live.id = id; live.wait = 1000; flush(id); connect() } },
    isLive: id => live.id === id && live.on,
    async refresh(ids) { flushAll(); await Promise.all(ids.map(id => pull(id).catch(() => 0))) },
    me: v => { if (v === undefined) return read('shots-me'); write('shots-me', M.txt(v, M.MAX.person)) },
    /* fn(eventId) when something changed: another phone, another tab, or the connection */
    watch(fn) { watchers.push(fn) }
  };
  function okDraft(k) { return typeof k === 'string' && /^[A-Za-z0-9]{22,64}$/.test(k) }
  function diff(a, b) {
    const ops = [{ t: 'ev', p: { type: b.type, name: b.name, date: b.date, venue: b.venue, church: b.church, album: b.album } }];
    a.shots.forEach(s => { if (!b.shots.some(x => x.id === s.id)) ops.push({ t: 'del', id: s.id }) });
    b.shots.forEach(s => { const o = a.shots.find(x => x.id === s.id); if (!o) ops.push({ t: 'add', s }); else if (JSON.stringify(o) !== JSON.stringify(s)) ops.push({ t: 'set', id: s.id, p: s }) });
    return ops;
  }
  flushAll();
})();
