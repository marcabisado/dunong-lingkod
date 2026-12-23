/* Shot List Maker · rules for an event and its shots. Made by Dunong (https://dunong.org).
   Used by BOTH the page (store.js) and the server (tools/shots-api/worker.js), so a change means the same on every phone.
   No storage and no network here.

   Event { v, id, type, name, date:'YYYY-MM-DD'|'', venue, church, album, segments[], createdAt, lastActivityAt, shots[] }
   Shot  { id, segment, title, tip, format:p|h|v, priority:must|nice, tags[], assignee,
           status:pending|done|missed, capturedBy, capturedAt, link, note, pos, updatedAt }
   Changes are small "ops". Sending the same op twice does no harm (needed for ticks made without signal):
     {t:'ev',p}  {t:'add',s}  {t:'set',id,p}  {t:'del',id}
     {t:'tick',id,by,at}  first tick wins: if someone already has the shot, nothing changes
     {t:'miss',id}        only if the shot is still pending */
(function (root) {
  'use strict';
  const T = typeof module !== 'undefined' && module.exports ? require('./templates.js') : root.ShotTemplates;
  const MAX = { shots: 300, title: 200, note: 500, tip: 300, name: 120, person: 40, segment: 60, link: 1000 };
  const ID = /^[A-Za-z0-9_]{1,40}$/, EVKEYS = ['type', 'name', 'date', 'venue', 'church', 'album'];
  const SHOTKEYS = ['segment', 'title', 'tip', 'format', 'priority', 'tags', 'assignee', 'status', 'capturedBy', 'capturedAt', 'link', 'note', 'pos'];

  function uid(n) {
    const A = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz0123456789', L = 256 - 256 % A.length; let r = '';
    while (r.length < n) for (const b of crypto.getRandomValues(new Uint8Array(n))) if (b < L && r.length < n) r += A[b % A.length];
    return r;
  }
  const sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map(b => b.toString(16).padStart(2, '0')).join('');
  /* The view-only key comes from the team key, one way: the team can always show the view link, viewers can never work out the team key. */
  const viewKey = async team => (await sha('shots-view:' + team)).slice(0, 40);

  const txt = (v, max) => Array.from(String(v == null ? '' : v).trim()).slice(0, max).join('');
  /* links: https:// only; '' = no link, null = not allowed */
  function cleanLink(v) {
    v = String(v == null ? '' : v).trim(); if (!v) return '';
    if (v.length > MAX.link || !/^https:\/\/[^\s]+$/i.test(v)) return null;
    try { const u = new URL(v); return u.protocol === 'https:' && u.hostname.includes('.') ? v : null } catch (e) { return null }
  }
  const pick = (v, ok, d) => ok.includes(v) ? v : d;
  const num = v => Number.isFinite(v) ? v : 0;
  const okId = id => typeof id === 'string' && ID.test(id);
  const obj = o => o && typeof o === 'object' && !Array.isArray(o) ? o : {};

  /* Everything passes through these two, when saving, reading back and receiving. */
  function cleanShot(s) {
    s = obj(s);
    return {
      id: okId(s.id) ? s.id : uid(12), segment: txt(s.segment, MAX.segment) || 'Program', title: txt(s.title, MAX.title), tip: txt(s.tip, MAX.tip),
      format: pick(s.format, Object.keys(T.FORMATS), 'p'), priority: pick(s.priority, ['must', 'nice'], 'nice'),
      tags: Object.keys(T.TAGS).filter(k => Array.isArray(s.tags) && s.tags.includes(k)), assignee: txt(s.assignee, MAX.person),
      status: pick(s.status, ['pending', 'done', 'missed'], 'pending'), capturedBy: txt(s.capturedBy, MAX.person), capturedAt: num(s.capturedAt),
      link: cleanLink(s.link) || '', note: txt(s.note, MAX.note), pos: num(s.pos), updatedAt: num(s.updatedAt)
    };
  }
  const order = (a, b) => a.pos - b.pos || (a.id < b.id ? -1 : 1);
  function cleanEvent(e) {
    e = obj(e);
    const shots = (Array.isArray(e.shots) ? e.shots : []).slice(0, MAX.shots).map(cleanShot).sort(order);
    const segments = [...new Set((Array.isArray(e.segments) ? e.segments : []).slice(0, MAX.shots).map(x => txt(x, MAX.segment)).filter(Boolean).concat(shots.map(s => s.segment)))].slice(-MAX.shots);
    return {
      v: 1, id: e.id, type: T.type(e.type).id, name: txt(e.name, MAX.name), date: /^\d{4}-\d\d-\d\d$/.test(e.date) ? e.date : '', venue: txt(e.venue, MAX.name), church: txt(e.church, MAX.name),
      album: cleanLink(e.album) || '', segments, createdAt: num(e.createdAt), lastActivityAt: num(e.lastActivityAt), shots
    };
  }

  /* '' when the op is fine for this event, else the reason */
  function check(ev, op) {
    op = obj(op); const p = obj(op.p), has = () => ev.shots.some(s => s.id === op.id);
    if (op.t === 'ev') return 'name' in p && !txt(p.name, 1) ? 'name' : 'album' in p && cleanLink(p.album) === null ? 'link' : '';
    if (op.t === 'add') return !okId(obj(op.s).id) || !txt(op.s.title, 1) ? 'title' : ev.shots.length >= MAX.shots && !ev.shots.some(s => s.id === op.s.id) ? 'full' : '';
    if (op.t === 'set') return !has() ? 'missing' : 'title' in p && !txt(p.title, 1) ? 'title' : 'link' in p && cleanLink(p.link) === null ? 'link' : '';
    if (op.t === 'tick' || op.t === 'miss') return has() ? '' : 'missing';
    return op.t === 'del' ? '' : 'bad';
  }
  /* Returns { ev, skipped }: a new event with the ops applied; ops that are not allowed are skipped. */
  function apply(ev, ops, now) {
    ev = Object.assign({}, ev, { shots: ev.shots.map(s => Object.assign({}, s)) }); let skipped = 0;
    for (const op of ops) {
      if (check(ev, op)) { skipped++; continue }
      const s = ev.shots.find(x => x.id === op.id), p = obj(op.p);
      if (op.t === 'ev') EVKEYS.forEach(k => { if (k in p) ev[k] = p[k] });
      else if (op.t === 'add') { if (!ev.shots.some(x => x.id === op.s.id)) ev.shots.push(cleanShot(Object.assign({}, op.s, { updatedAt: now }))) }
      else if (op.t === 'del') ev.shots = ev.shots.filter(x => x.id !== op.id);
      else if (op.t === 'tick') { if (s.status !== 'done') Object.assign(s, { status: 'done', capturedBy: op.by || '', capturedAt: op.at > 0 && op.at < now ? op.at : now, updatedAt: now }) }
      else if (op.t === 'miss') { if (s.status === 'pending') Object.assign(s, { status: 'missed', updatedAt: now }) }
      else {
        if ('status' in p && p.status !== s.status) s.capturedAt = p.status === 'done' ? now : 0;
        SHOTKEYS.forEach(k => { if (k in p) s[k] = p[k] }); s.updatedAt = now;
        ev.shots[ev.shots.indexOf(s)] = cleanShot(s);
      }
    }
    if (ops.length > skipped) ev.lastActivityAt = now;
    return { ev: cleanEvent(ev), skipped };
  }

  const api = { MAX, uid, sha, viewKey, txt, okId, cleanLink, cleanShot, cleanEvent, check, apply };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.ShotModel = api;
})(typeof window !== 'undefined' ? window : this);
