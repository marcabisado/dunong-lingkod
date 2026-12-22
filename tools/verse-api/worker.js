/* Memory Verse Maker: verse lookup for licensed Bibles (Dunong Agapay) — Cloudflare Worker.
   Made by Dunong (https://dunong.org).

   Keeps the API.Bible key out of the public page. Needs one secret: API_BIBLE_KEY.
   Routes:
     GET /                          -> {ok, app, versions}   which of NKJV, NIV, NLT this key can read
     GET /v?ver=nkjv&ref=JHN.3.16   -> {text, reference, copyright, fumsToken}
         ref is one verse (JHN.3.16) or a range inside one chapter (1CO.13.4-1CO.13.7), 10 verses at most.
   Only pages on agapay.dunong.org may call it. Verse text is not stored here.
   Optional text variables BIBLE_NKJV, BIBLE_NIV, BIBLE_NLT: an API.Bible Bible ID to use instead of the one found by name. */
const API = 'https://rest.api.bible/v1';
const ORIGINS = ['https://agapay.dunong.org'];
const WANT = {
  nkjv: { abbr: ['NKJV'], name: /new king james/i },
  niv: { abbr: ['NIV', 'NIV11', 'NIV2011'], name: /^(holy bible,? )?new international version(?!.*(uk|anglici[sz]ed|reader))/i },
  nlt: { abbr: ['NLT'], name: /new living translation/i },
};
const MAX_VERSES = 10;
let ids = null, idsAt = 0;

function cors(req) {
  const o = req.headers.get('Origin') || '';
  return { 'Access-Control-Allow-Origin': ORIGINS.includes(o) ? o : ORIGINS[0], 'Access-Control-Allow-Methods': 'GET,OPTIONS', 'Access-Control-Max-Age': '86400', 'Vary': 'Origin' };
}
function json(req, body, status = 200, extra = {}) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...cors(req), ...extra } });
}
/* The list of Bible IDs is kept for a week (in this worker and in Cloudflare's cache), so finding them does not spend the monthly API.Bible calls. */
const IDS_KEY = 'https://verse-api.dunong.org/__ids';
async function bibleIds(env) {
  if (ids && Date.now() - idsAt < 6 * 3600e3) return ids;
  const edge = typeof caches !== 'undefined' && caches.default;
  if (edge) { try { const hit = await edge.match(IDS_KEY); if (hit) { ids = await hit.json(); idsAt = Date.now(); return ids; } } catch (e) {} }
  const out = {};
  for (const k of Object.keys(WANT)) { const v = env['BIBLE_' + k.toUpperCase()]; if (v) out[k] = v; }
  if (Object.keys(out).length < Object.keys(WANT).length) {
    const r = await fetch(API + '/bibles', { headers: { 'api-key': env.API_BIBLE_KEY } });
    if (!r.ok) throw new Error('bibles ' + r.status);
    const list = ((await r.json()).data || []).filter(b => !b.language || b.language.id === 'eng');
    for (const [k, w] of Object.entries(WANT)) {
      if (out[k]) continue;
      const up = s => String(s || '').toUpperCase().trim();
      const hit = list.find(b => w.abbr.includes(up(b.abbreviation)) || w.abbr.includes(up(b.abbreviationLocal))) || list.find(b => w.name.test(b.name || '') || w.name.test(b.nameLocal || ''));
      if (hit) out[k] = hit.id;
    }
  }
  ids = out; idsAt = Date.now();
  if (edge && Object.keys(out).length) { try { await edge.put(IDS_KEY, new Response(JSON.stringify(out), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'max-age=604800' } })); } catch (e) {} }
  return out;
}
function clean(t) {
  return String(t || '').replace(/\[\d+\]/g, ' ').replace(/[\u00b6]/g, ' ').replace(/\s+/g, ' ').trim();
}
export default {
  async fetch(req, env) {
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(req) });
    if (req.method !== 'GET') return json(req, { error: 'method' }, 405);
    const u = new URL(req.url);
    if (!env.API_BIBLE_KEY) return json(req, { ok: false, error: 'no-key' }, 503);
    try {
      if (u.pathname === '/') return json(req, { ok: true, app: 'Dunong Memory Verse', versions: Object.keys(await bibleIds(env)) });
      if (u.pathname !== '/v') return json(req, { error: 'not-found' }, 404);
      const o = req.headers.get('Origin');
      if (o && !ORIGINS.includes(o)) return json(req, { error: 'origin' }, 403);
      const ver = (u.searchParams.get('ver') || '').toLowerCase(), ref = u.searchParams.get('ref') || '';
      const m = ref.match(/^([1-3A-Z][A-Z]{2})\.(\d{1,3})\.(\d{1,3})(?:-([1-3A-Z][A-Z]{2})\.(\d{1,3})\.(\d{1,3}))?$/);
      if (!WANT[ver] || !m) return json(req, { error: 'bad-request' }, 400);
      if (m[4] && (m[4] !== m[1] || m[5] !== m[2] || +m[6] < +m[3] || +m[6] - +m[3] >= MAX_VERSES)) return json(req, { error: 'range' }, 400);
      const id = (await bibleIds(env))[ver];
      if (!id) return json(req, { error: 'version-not-licensed' }, 404);
      const q = 'content-type=text&include-notes=false&include-titles=false&include-chapter-numbers=false&include-verse-numbers=false&include-verse-spans=false';
      const r = await fetch(`${API}/bibles/${id}/passages/${ref}?${q}`, { headers: { 'api-key': env.API_BIBLE_KEY } });
      if (r.status === 404) return json(req, { error: 'no-verse' }, 404);
      if (!r.ok) return json(req, { error: 'upstream', status: r.status }, 502);
      const j = await r.json(), d = j.data || {};
      return json(req, { text: clean(d.content), reference: d.reference || '', copyright: clean(d.copyright), fumsToken: (j.meta && j.meta.fumsToken) || '' });
    } catch (e) { return json(req, { error: 'server', detail: String(e && e.message || e) }, 502); }
  }
};
