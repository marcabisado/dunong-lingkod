/* Shot List Maker: team server (Cloudflare Worker + Durable Objects). Made by Dunong (https://dunong.org).

   Every event is its own Durable Object with its own small database, found only by the event's random id.
   There is no list of events anywhere, so nothing here can list them.

   The key goes in the header  Authorization: Bearer KEY  (never in the address, so it is not in any log).
   A wrong key and an event that does not exist get the same answer: 404 {error:'gone'}.

     POST   /api/e/:id        {event}      -> {rev}                 share an event; the key sent becomes the team key
     GET    /api/e/:id?rev=N               -> {role, rev, event?}   event only when it changed since N
     POST   /api/e/:id/ops    {rev, ops}   -> {rev, now, event?}    team only; ops: see /shots/model.js
     DELETE /api/e/:id                     -> {ok}                  team only, for everyone
     GET    /api/e/:id/ws?rev=N            WebSocket, protocols: shots, KEY
              server sends {role, rev, event?} once, then {rev, now, ops} for every change, {gone:true} when deleted
              client sends "ping" (answered with "pong" without waking the event)

   Kept: the event, its shots, first names and links, SHA-256 of the two keys. No photos, no accounts.
   An event nobody opened or changed for 12 months deletes itself. */
import { DurableObject } from 'cloudflare:workers';
import M from '../../shots/model.js';

const YEAR = 365 * 864e5, DAY = 864e5;
const LIMIT = { newPerDay: 60, ops: 400, body: 1.5e6, sockets: 100, perMinute: 600 };
const ORIGINS = /^(https:\/\/agapay\.dunong\.org|http:\/\/(localhost|127\.0\.0\.1)(:\d+)?)$/;

const reply = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8' } });
const GONE = () => reply({ error: 'gone' }, 404);
const okKey = k => typeof k === 'string' && /^[A-Za-z0-9]{22,64}$/.test(k);

export default {
  async fetch(req, env) {
    const origin = req.headers.get('origin') || '', allowed = ORIGINS.test(origin);
    const out = r => {
      r = new Response(r.body, r); r.headers.set('cache-control', 'no-store'); r.headers.set('x-content-type-options', 'nosniff'); r.headers.set('vary', 'origin');
      if (allowed) r.headers.set('access-control-allow-origin', origin);
      return r;
    };
    if (req.method === 'OPTIONS') {
      const r = new Response(null, { status: 204, headers: { 'access-control-allow-methods': 'GET, POST, DELETE', 'access-control-allow-headers': 'authorization, content-type', 'access-control-max-age': '86400' } });
      return out(r);
    }
    try {
      const p = new URL(req.url).pathname.split('/').filter(Boolean);
      if (!p.length) return out(reply({ ok: true, app: 'Dunong Shot List Maker' }));
      if (p[0] !== 'api' || p[1] !== 'e' || !p[2] || p.length > 4) return out(reply({ error: 'path' }, 404));
      const id = p[2], act = p[3] || '';
      if (!/^[A-Za-z0-9]{22,40}$/.test(id)) return out(GONE());
      if (origin && !allowed) return out(reply({ error: 'origin' }, 403));
      if (req.method === 'POST' && +(req.headers.get('content-length') || 0) > LIMIT.body) return out(reply({ error: 'big' }, 413));

      if (act === 'ws') {
        if (req.headers.get('upgrade') !== 'websocket') return out(reply({ error: 'upgrade' }, 426));
        return env.EVENTS.get(env.EVENTS.idFromName(id)).fetch(req);
      }
      if (!['', 'ops'].includes(act)) return out(reply({ error: 'path' }, 404));
      if (req.method === 'POST' && !act) {
        /* new event: limited per internet address. The address itself is not kept, only a daily scramble of it. */
        const ip = (req.headers.get('cf-connecting-ip') || 'local').split(':').slice(0, 4).join(':'), day = new Date().toISOString().slice(0, 10);
        const name = await M.sha('rate:' + day + ':' + ip);
        if (!await env.RATE.get(env.RATE.idFromName(name)).hit(+env.NEW_PER_DAY || LIMIT.newPerDay)) return out(reply({ error: 'rate' }, 429));
      }
      return out(await env.EVENTS.get(env.EVENTS.idFromName(id)).fetch(req));
    } catch (e) { console.error(e && e.stack || e); return out(reply({ error: 'server' }, 500)) }
  }
};

export class ShotRate extends DurableObject {
  async hit(max) {
    const n = (await this.ctx.storage.get('n') || 0) + 1; if (n > max) return false;
    await this.ctx.storage.put('n', n); if (n === 1) await this.ctx.storage.setAlarm(Date.now() + 1.2 * DAY);
    return true;
  }
  async alarm() { await this.ctx.storage.deleteAll() }
}

export class ShotEvent extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env); this.keep = +env.KEEP_MS || YEAR; this.minute = 0; this.count = 0;
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('ping', 'pong'));
  }
  /* d = { ev, rev, team, view, seen } in one row, so one change is one row written */
  load() { return this.ctx.storage.get('d') }
  save(d) { return this.ctx.storage.put('d', d) }
  role(d, hash) { return !d ? '' : hash === d.team ? 'team' : hash === d.view ? 'view' : '' }

  async fetch(req) {
    const u = new URL(req.url), p = u.pathname.split('/').filter(Boolean), act = p[3] || '', now = Date.now(), ws = act === 'ws';
    const m = Math.floor(now / 6e4); if (m !== this.minute) { this.minute = m; this.count = 0 }
    if (++this.count > LIMIT.perMinute) return reply({ error: 'busy' }, 429);
    const key = ws ? (req.headers.get('sec-websocket-protocol') || '').split(',').map(s => s.trim())[1] : (req.headers.get('authorization') || '').replace(/^Bearer /, '');
    if (!okKey(key)) return GONE();
    const hash = await M.sha(key); let body = null;
    if (req.method === 'POST') {
      const raw = await req.text(); if (raw.length > LIMIT.body) return reply({ error: 'big' }, 413);
      try { body = JSON.parse(raw) } catch (e) { body = null } if (!body || typeof body !== 'object') return reply({ error: 'bad' }, 400);
    }
    const viewHash = req.method === 'POST' && !act ? await M.sha(await M.viewKey(key)) : '';
    /* From here to save() there is no waiting except on this event's own storage, so changes from two phones never overlap. */
    const d = await this.load(), role = this.role(d, hash), rev = +(u.searchParams.get('rev') || 0), full = r => d.rev !== r ? { event: d.ev } : {};

    if (req.method === 'POST' && !act) {
      if (d) return role === 'team' ? reply({ rev: d.rev, event: d.ev }) : reply({ error: 'taken' }, 409);   /* same phone trying again: fine */
      const ev = M.cleanEvent(Object.assign({}, body.event, { id: p[2] })); if (!ev.name) return reply({ error: 'bad' }, 400);
      ev.shots = ev.shots.filter(s => s.title); ev.lastActivityAt = now;
      await this.save({ ev, rev: 1, team: hash, view: viewHash, seen: now }); await this.ctx.storage.setAlarm(now + this.keep);
      return reply({ rev: 1 });
    }
    if (!role) return GONE();
    if (now - d.seen > this.keep / 52) { d.seen = now; await this.save(d) }   /* opening it counts as activity; written once a week at most */

    if (ws) {
      if (this.ctx.getWebSockets().length >= LIMIT.sockets) return reply({ error: 'busy' }, 429);
      const [client, server] = Object.values(new WebSocketPair());
      this.ctx.acceptWebSocket(server); server.send(JSON.stringify(Object.assign({ role, rev: d.rev }, full(rev))));
      return new Response(null, { status: 101, webSocket: client, headers: { 'sec-websocket-protocol': 'shots' } });
    }
    if (req.method === 'GET' && !act) return reply(Object.assign({ role, rev: d.rev }, full(rev)));
    if (role !== 'team') return reply({ error: 'view' }, 403);
    if (req.method === 'POST' && act === 'ops') {
      if (!Array.isArray(body.ops) || body.ops.length > LIMIT.ops) return reply({ error: 'bad' }, 400);
      const before = d.rev, r = M.apply(d.ev, body.ops, now), ok = body.ops.length > r.skipped;
      if (ok) {
        if (JSON.stringify(r.ev).length > 6e5) return reply({ error: 'big' }, 413);   /* one row holds 2 MB; letters can take up to 3 bytes */
        d.ev = r.ev; d.rev++; d.seen = now; await this.save(d);
        this.tell(r.skipped ? { rev: d.rev, event: d.ev } : { rev: d.rev, now, ops: body.ops });
      }
      return reply(Object.assign({ rev: d.rev, now }, r.skipped || body.rev !== before ? { event: d.ev } : {}));
    }
    if (req.method === 'DELETE' && !act) { await this.erase(); return reply({ ok: true }) }
    return reply({ error: 'method' }, 405);
  }
  tell(msg) { msg = JSON.stringify(msg); for (const w of this.ctx.getWebSockets()) try { w.send(msg) } catch (e) { } }
  async erase() {
    await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll();
    this.tell({ gone: true }); for (const w of this.ctx.getWebSockets()) try { w.close(1000, 'gone') } catch (e) { }
  }
  async alarm() {
    const d = await this.load(); if (!d) return;
    const due = Math.max(d.seen, d.ev.lastActivityAt) + this.keep; if (due > Date.now()) await this.ctx.storage.setAlarm(due); else await this.erase();
  }
  webSocketMessage() { }
  webSocketClose(w) { try { w.close() } catch (e) { } }
  webSocketError() { }
}
