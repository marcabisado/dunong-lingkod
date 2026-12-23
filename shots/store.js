/* Shot List Maker · data. Made by Dunong (https://dunong.org).
   The ONLY file that reads or saves events. Every call returns a Promise and changes one event through a small
   patch, so Phase 2 can put a shared database behind the same calls without touching the screens in app.js.

   Event { v, id, type, name, date:'YYYY-MM-DD'|'', venue, church, album, segments[], kidsOk, createdAt, lastActivityAt, shots[] }
   Shot  { id, segment, title, tip, format:p|h|v, priority:must|nice, tags[], assignee,
           status:pending|done|missed, capturedBy, capturedAt, link, note, pos, updatedAt }
   localStorage: shots-index = [event ids], shots-e-<id> = one event. Phase 2 adds the team and view tokens. */
(function () {
  'use strict';
  const T = window.ShotTemplates, INDEX = 'shots-index', KEY = id => 'shots-e-' + id;
  const MAX = { shots: 300, title: 200, note: 500, tip: 300, name: 120, person: 40, segment: 60, link: 1000 };
  const fail = code => { const e = new Error(code); e.code = code; return e };

  function uid(n) {
    const A = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz0123456789', L = 256 - 256 % A.length; let r = '';
    while (r.length < n) for (const b of crypto.getRandomValues(new Uint8Array(n))) if (b < L && r.length < n) r += A[b % A.length];
    return r;
  }
  const txt = (v, max) => Array.from(String(v == null ? '' : v).trim()).slice(0, max).join('');
  /* links: https:// only; '' = no link, null = not allowed */
  function cleanLink(v) {
    v = String(v == null ? '' : v).trim(); if (!v) return '';
    if (v.length > MAX.link || !/^https:\/\/[^\s]+$/i.test(v)) return null;
    try { const u = new URL(v); return u.protocol === 'https:' && u.hostname.includes('.') ? v : null } catch (e) { return null }
  }
  const pick = (v, ok, d) => ok.includes(v) ? v : d;
  const num = v => Number.isFinite(v) ? v : 0;

  /* Everything passes through these two, both when saving and when reading back. */
  function cleanShot(s) {
    s = s && typeof s === 'object' ? s : {};
    return {
      id: /^\w{1,40}$/.test(s.id) ? s.id : uid(12), segment: txt(s.segment, MAX.segment) || 'Program', title: txt(s.title, MAX.title), tip: txt(s.tip, MAX.tip),
      format: pick(s.format, Object.keys(T.FORMATS), 'p'), priority: pick(s.priority, ['must', 'nice'], 'nice'),
      tags: Object.keys(T.TAGS).filter(k => Array.isArray(s.tags) && s.tags.includes(k)), assignee: txt(s.assignee, MAX.person),
      status: pick(s.status, ['pending', 'done', 'missed'], 'pending'), capturedBy: txt(s.capturedBy, MAX.person), capturedAt: num(s.capturedAt),
      link: cleanLink(s.link) || '', note: txt(s.note, MAX.note), pos: num(s.pos), updatedAt: num(s.updatedAt)
    };
  }
  function cleanEvent(e) {
    const shots = (Array.isArray(e.shots) ? e.shots : []).slice(0, MAX.shots).map(cleanShot).sort((a, b) => a.pos - b.pos);
    const segments = [...new Set((Array.isArray(e.segments) ? e.segments : []).map(x => txt(x, MAX.segment)).filter(Boolean).concat(shots.map(s => s.segment)))];
    return {
      v: 1, id: e.id, type: T.type(e.type).id, name: txt(e.name, MAX.name), date: /^\d{4}-\d\d-\d\d$/.test(e.date) ? e.date : '', venue: txt(e.venue, MAX.name), church: txt(e.church, MAX.name),
      album: cleanLink(e.album) || '', segments, kidsOk: !!e.kidsOk, createdAt: num(e.createdAt), lastActivityAt: num(e.lastActivityAt), shots
    };
  }

  const read = k => { try { return JSON.parse(localStorage.getItem(k)) } catch (e) { return null } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)) } catch (e) { throw fail('storage') } };
  const ids = () => { const a = read(INDEX); return Array.isArray(a) ? a.filter(x => /^\w{1,40}$/.test(x)) : [] };
  const load = id => { if (!/^\w{1,40}$/.test(id)) return null; const e = read(KEY(id)); return e && typeof e === 'object' && e.id === id ? cleanEvent(e) : null };

  /* read the newest copy, change it, save it (safe when two tabs are open) */
  async function change(id, fn) {
    const ev = load(id); if (!ev) throw fail('missing');
    const now = Date.now(); fn(ev, now); ev.lastActivityAt = now;
    const out = cleanEvent(ev); write(KEY(id), out); return out;
  }
  function patchShot(ev, sid, patch, now) {
    const s = ev.shots.find(x => x.id === sid); if (!s) throw fail('missing');
    if ('title' in patch && !txt(patch.title, 1)) throw fail('title');
    if ('link' in patch && cleanLink(patch.link) === null) throw fail('link');
    if ('status' in patch && patch.status !== s.status) s.capturedAt = patch.status === 'done' ? now : 0;
    Object.assign(s, patch, { id: s.id, updatedAt: now });
  }
  async function save(info, shots, segments) {
    if (!txt(info.name, 1)) throw fail('name');
    const now = Date.now(), id = uid(22);
    const ev = cleanEvent({ id, type: info.type, name: info.name, date: info.date, venue: info.venue, church: info.church, segments, createdAt: now, lastActivityAt: now,
      shots: shots.map((s, i) => Object.assign({}, s, { id: uid(12), pos: i + 1, updatedAt: now })) });
    write(KEY(id), ev);
    try { write(INDEX, [id].concat(ids())) } catch (e) { localStorage.removeItem(KEY(id)); throw e }
    return ev;
  }

  window.ShotStore = {
    MAX, cleanLink,
    /* events on this phone, newest activity first */
    async list() { return ids().map(load).filter(Boolean).sort((a, b) => b.lastActivityAt - a.lastActivityAt) },
    async get(id) { return load(id) },
    /* info: { type, name, date, church, venue } */
    async create(info) { return save(info, T.shots(info.type), T.segments(info.type)) },
    /* same list, fresh ticks: status, names of who captured, links and notes start empty */
    async duplicate(id, info) {
      const o = load(id); if (!o) throw fail('missing');
      return save(Object.assign({ type: o.type }, info), o.shots.map(s => Object.assign({}, s, { status: 'pending', capturedBy: '', capturedAt: 0, link: '', note: '' })), o.segments);
    },
    async updateEvent(id, patch) {
      if ('name' in patch && !txt(patch.name, 1)) throw fail('name');
      if ('album' in patch && cleanLink(patch.album) === null) throw fail('link');
      return change(id, ev => ['type', 'name', 'date', 'venue', 'church', 'album', 'kidsOk'].forEach(k => { if (k in patch) ev[k] = patch[k] }));
    },
    async addShot(id, shot) {
      if (!txt(shot.title, 1)) throw fail('title');
      return change(id, (ev, now) => {
        if (ev.shots.length >= MAX.shots) throw fail('full');
        ev.shots.push(Object.assign({}, shot, { id: shot.id || uid(12), pos: 'pos' in shot ? shot.pos : Math.max(0, ...ev.shots.map(s => s.pos)) + 1, updatedAt: now }));
      });
    },
    /* patches: [[shotId, patch], …] saved together */
    async updateShots(id, patches) { return change(id, (ev, now) => patches.forEach(([sid, p]) => patchShot(ev, sid, p, now))) },
    async removeShot(id, sid) { return change(id, ev => { ev.shots = ev.shots.filter(s => s.id !== sid) }) },
    /* dir -1 or 1, inside the shot's own segment */
    async moveShot(id, sid, dir) {
      return change(id, (ev, now) => {
        const s = ev.shots.find(x => x.id === sid); if (!s) throw fail('missing');
        const g = ev.shots.filter(x => x.segment === s.segment), o = g[g.indexOf(s) + dir]; if (!o) return;
        ev.shots.forEach((x, i) => { x.pos = i + 1 }); const p = s.pos; s.pos = o.pos; o.pos = p; s.updatedAt = o.updatedAt = now;
      });
    },
    async remove(id) { write(INDEX, ids().filter(x => x !== id)); localStorage.removeItem(KEY(id)) },
    /* fn(eventId) when another tab changes something; Phase 2: when another phone does */
    watch(fn) { addEventListener('storage', e => { if (e.key === INDEX) fn(''); else if (e.key && e.key.startsWith('shots-e-')) fn(e.key.slice(8)) }) }
  };
})();
