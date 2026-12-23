/* Shot List Maker · screens. Made by Dunong (https://dunong.org).
   Routes: #/  #/new  #/new/TYPE  #/e/ID (checklist)  #/e/ID/edit  #/e/ID/record  #/e/ID/dup
   Data goes through window.ShotStore only. All text from people goes through esc(). */
(function () {
  'use strict';
  const S = window.ShotStore, T = window.ShotTemplates, M = S.MAX;
  const $ = id => document.getElementById(id), app = $('app'), dlg = $('dlg');
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const STATUS = { pending: 'Kulang pa', done: 'Kuha na', missed: 'Hindi nakuha' };
  const ERR = {
    storage: 'Hindi na-save. Puno o naka-off ang storage ng browser na ito. Isara ang private o incognito mode at subukan ulit.',
    missing: 'Wala na ang event o shot na ito sa phone na ito.', title: 'Ilagay kung ano ang kukunan.', name: 'Ilagay ang pangalan ng event.',
    link: 'Dapat nagsisimula ang link sa https://', full: 'Hanggang ' + M.shots + ' shots lang ang bawat event.'
  };
  const errText = e => ERR[e && e.code] || 'May mali. Subukan ulit.';
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const niceDate = d => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(d || ''); return m && MONTHS[m[2] - 1] ? MONTHS[m[2] - 1] + ' ' + (+m[3]) + ', ' + m[1] : '' };
  const today = () => { const d = new Date(), p = n => String(n).padStart(2, '0'); return d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()) };
  const INAPP = /FBAN|FBAV|FB_IAB|FBIOS|Messenger|Instagram|Line\/|MicroMessenger|TikTok|musical_ly|Bytedance/i.test(navigator.userAgent || '');

  let ev = null, screen = 'home', drawn = 0;
  let filt = { left: false, who: '', tag: '' }, recTag = '';

  /* ---------- small helpers ---------- */
  let toastT;
  function toast(text, undo) {
    const t = $('toast'); clearTimeout(toastT);
    t.innerHTML = '<span>' + esc(text) + '</span>' + (undo ? '<button type="button">I-undo</button>' : ''); t.hidden = false;
    if (undo) t.querySelector('button').onclick = () => { t.hidden = true; run(undo) };
    toastT = setTimeout(() => { t.hidden = true }, undo ? 7000 : 4000);
  }
  /* run a change and say so if it could not be saved */
  async function run(fn) { try { return await fn() } catch (e) { if (!e.code) console.error(e); toast(errText(e)); return null } }
  const go = h => { if (location.hash === h) route(); else location.hash = h };
  const musts = e => { const m = e.shots.filter(s => s.priority === 'must'); return { all: m.length, done: m.filter(s => s.status === 'done').length, missed: m.filter(s => s.status === 'missed').length } };
  const groups = shots => ev.segments.map(g => [g, shots.filter(s => s.segment === g)]).filter(g => g[1].length);
  const opts = (map, cur) => Object.entries(map).map(([k, v]) => `<option value="${esc(k)}"${k === cur ? ' selected' : ''}>${esc(v)}</option>`).join('');
  const link = u => u ? `<a class="url" href="${esc(u)}" target="_blank" rel="noopener noreferrer nofollow">${esc(u)}</a>` : '';
  const fmt = s => `<span class="tag">${T.FORMATS[s.format].icon} ${esc(T.FORMATS[s.format].name)}</span>`;
  const must = s => s.priority === 'must' ? '<span class="tag must">★ Must-have</span>' : '';
  const kidsNote = ok => T.type(ev.type).kids ? `<div class="kids"><p><b>May mga bata sa event na ito.</b> ${esc(T.KIDS)}</p>${ok ? '<button type="button" data-act="kidsok">OK, nabasa ko</button>' : ''}</div>` : '';
  const people = () => [...new Set(ev.shots.map(s => s.assignee).filter(Boolean))].sort((a, b) => a.localeCompare(b));

  function top(tab) {
    const t = (k, h, n) => `<a href="#/e/${ev.id}${h}"${tab === k ? ' aria-current="page"' : ''}>${n}</a>`;
    const sub = [niceDate(ev.date), ev.church, ev.venue].filter(Boolean).map(esc).join(' · ');
    return `<div class="evtop"><a class="back" href="#/">‹ Mga event ko</a><h1>${T.type(ev.type).icon} ${esc(ev.name)}</h1>${sub ? `<p>${sub}</p>` : ''}</div>
      <nav class="tabs" aria-label="Event">${t('edit', '/edit', 'I-edit')}${t('check', '', 'Checklist')}${t('record', '/record', 'Record')}</nav>`;
  }

  /* ---------- screens ---------- */
  async function home() {
    const list = await S.list();
    return `<div class="pad"><a class="btn pri big" href="#/new">＋ Gumawa ng event</a>
      <h2>Mga event ko</h2>` + (list.length ? `<ul class="evs">${list.map(e => {
        const m = musts(e); return `<li><a href="#/e/${e.id}"><span class="em" aria-hidden="true">${T.type(e.type).icon}</span><span class="grow"><b>${esc(e.name)}</b><small>${[niceDate(e.date), e.church].filter(Boolean).map(esc).join(' · ') || esc(T.type(e.type).name)}</small>
          <span class="bar" aria-hidden="true"><i style="width:${m.all ? m.done / m.all * 100 : 0}%"></i></span><small>${m.done} sa ${m.all} must-have ang kuha na</small></span><span aria-hidden="true">›</span></a></li>`
      }).join('')}</ul>` : '<p class="empty">Wala ka pang event dito. Pumili ng uri ng event at may handa nang listahan ng shots.</p>')
      + `<p class="note">📌 Sa phone at browser na ito lang naka-save ang mga event mo. Mawawala ang mga ito kapag nag-clear ka ng browser data, kaya mag-save ng PDF mula sa Record.</p></div>`;
  }

  async function form(type, src) {
    const last = src || (await S.list())[0] || {};
    const f = (id, label, val, extra) => `<label class="f">${label}<input id="${id}" value="${esc(val || '')}" ${extra || ''} autocomplete="off"></label>`;
    return `<div class="pad"><a class="back" href="${src ? '#/e/' + src.id + '/record' : '#/'}">‹ Bumalik</a>
      <h1>${src ? 'Duplicate para sa susunod na taon' : 'Gumawa ng event'}</h1>
      ${src ? `<p>Kokopyahin ang ${src.shots.length} shots ng “${esc(src.name)}”. Walang tick, link o note ang bagong listahan.</p>` : ''}
      <form id="newf" data-src="${src ? src.id : ''}" novalidate>
      ${src ? '' : `<fieldset><legend>Anong event?</legend><div class="types">${T.TYPES.map(t => `<label><input type="radio" name="type" value="${t.id}"${t.id === type ? ' checked' : ''}><span><i aria-hidden="true">${t.icon}</i>${esc(t.name)}</span></label>`).join('')}</div><p class="err" id="typeErr" role="alert"></p></fieldset>`}
      ${f('fName', 'Pangalan ng event', src && src.name, `maxlength="${M.name}" placeholder="Hal. ${esc(T.type(type || 'anniversary').ex)}"`)}<p class="err" id="nameErr" role="alert"></p>
      ${f('fDate', 'Petsa', src ? '' : today(), 'type="date"')}
      ${f('fChurch', 'Church o organization (optional)', last.church, `maxlength="${M.name}"`)}
      ${f('fVenue', 'Venue (optional)', src && src.venue, `maxlength="${M.name}"`)}
      <button class="btn pri big" type="submit">${src ? 'Gawin ang kopya' : 'Gawin ang shot list'}</button></form></div>`;
  }

  function edit() {
    const n = ev.shots.length;
    const row = (s, i, a) => `<li><button type="button" class="rowmain" data-act="edit" data-id="${s.id}"><b>${esc(s.title)}</b><span class="meta">${must(s)}${fmt(s)}${s.assignee ? `<span class="tag who">👤 ${esc(s.assignee)}</span>` : ''}</span></button>
      <span class="mv"><button type="button" data-act="up" data-id="${s.id}" aria-label="Itaas: ${esc(s.title)}"${i ? '' : ' disabled'}>▲</button><button type="button" data-act="down" data-id="${s.id}" aria-label="Ibaba: ${esc(s.title)}"${i < a.length - 1 ? '' : ' disabled'}>▼</button></span></li>`;
    return top('edit') + `<div class="pad">${kidsNote(false)}
      <p>I-tap ang shot para palitan, i-assign o burahin. <b>${n} shots</b>, ${musts(ev).all} ang must-have.</p>
      <div class="acts"><button type="button" class="btn" data-act="details">I-edit ang detalye ng event</button><button type="button" class="btn" data-act="add">＋ Magdagdag ng shot</button></div>
      ${groups(ev.shots).map(([g, l]) => `<section class="seg"><h2>${esc(g)} <small>${l.length}</small></h2><ul class="edl">${l.map(row).join('')}</ul><button type="button" class="addin" data-act="add" data-seg="${esc(g)}">＋ Magdagdag dito</button></section>`).join('') || '<p class="empty">Walang shots. Magdagdag ng una.</p>'}
      <a class="btn pri big" href="#/e/${ev.id}">Handa na: buksan ang checklist</a>
      <button type="button" class="btn danger" data-act="delev">Burahin ang event</button></div>`;
  }

  function progress() {
    const m = musts(ev), left = m.all - m.done, pct = m.all ? m.done / m.all * 100 : 0;
    return `<p><b>${!m.all ? 'Walang must-have sa listahan' : left ? left + ' must-have ang kulang pa' : 'Kumpleto ang must-have! 🎉'}</b><span>${m.done}/${m.all}</span></p>
      <div class="bar" role="progressbar" aria-label="Must-have shots na kuha na" aria-valuemin="0" aria-valuemax="${m.all}" aria-valuenow="${m.done}"><i style="width:${pct}%"></i></div>`;
  }
  const passes = s => (!filt.left || s.status === 'pending') && (!filt.who || (filt.who === '-' ? !s.assignee : s.assignee === filt.who.slice(1))) && (!filt.tag || s.tags.includes(filt.tag));
  const tickRow = s => `<li class="${s.status}" data-row="${s.id}"><button type="button" class="tick" role="checkbox" aria-checked="${s.status === 'done'}" data-act="tick" data-id="${s.id}"><span class="box" aria-hidden="true"></span><span class="grow"><b>${esc(s.title)}</b>${s.tip ? `<span class="tip">${esc(s.tip)}</span>` : ''}
      <span class="meta">${s.status === 'missed' ? '<span class="tag miss">Hindi nakuha</span>' : ''}${must(s)}${fmt(s)}${s.assignee ? `<span class="tag who">👤 ${esc(s.assignee)}</span>` : ''}${s.link || s.note ? '<span class="tag">📎</span>' : ''}</span></span></button>
      <button type="button" class="more" data-act="info" data-id="${s.id}" aria-label="Link, note at iba pa: ${esc(s.title)}">⋯</button></li>`;
  function check() {
    const who = people(); if (filt.who.length > 1 && !who.includes(filt.who.slice(1))) filt.who = '';
    const l = groups(ev.shots.filter(passes)), left = ev.shots.filter(s => s.status === 'pending').length;
    return top('check') + `<div class="prog" id="prog">${progress()}</div>
      <div class="filters"><button type="button" data-act="left" aria-pressed="${filt.left}">Kulang pa <span id="leftN">${left}</span></button>
        ${who.length ? `<select data-f="who" aria-label="Kanino naka-assign"><option value="">Lahat ng tao</option><option value="-"${filt.who === '-' ? ' selected' : ''}>Walang naka-assign</option>${who.map(w => `<option value="=${esc(w)}"${filt.who === '=' + w ? ' selected' : ''}>${esc(w)}</option>`).join('')}</select>` : ''}
        <select data-f="tag" aria-label="Para saan gagamitin"><option value="">Lahat ng gamit</option>${opts(T.TAGS, filt.tag)}</select></div>
      <div class="pad">${ev.kidsOk ? '' : kidsNote(true)}
      ${l.map(([g, x]) => `<section class="seg"><h2>${esc(g)}</h2><ul class="ticks">${x.map(tickRow).join('')}</ul></section>`).join('') || `<p class="empty">${ev.shots.length ? (filt.left && !left ? 'Kuha na ang lahat. Salamat sa paglilingkod!' : 'Walang shot sa filter na ito.') : 'Walang shots. Magdagdag sa I-edit.'}</p>`}
      <a class="btn big" href="#/e/${ev.id}/record">Tapos na ang event: tingnan ang Record</a></div>`;
  }

  function record() {
    const c = k => ev.shots.filter(s => s.status === k).length, left = c('pending');
    const l = groups(ev.shots.filter(s => !recTag || s.tags.includes(recTag)));
    const row = s => `<li class="${s.status}"><div class="grow"><b>${esc(s.title)}</b><span class="meta"><span class="tag st-${s.status}">${s.status === 'done' ? '✓' : s.status === 'missed' ? '✕' : '○'} ${STATUS[s.status]}</span>${must(s)}${fmt(s)}</span>
      ${s.capturedBy ? `<p>Kinunan ni ${esc(s.capturedBy)}</p>` : s.assignee ? `<p>Naka-assign kay ${esc(s.assignee)}</p>` : ''}${s.link ? `<p>${link(s.link)}</p>` : ''}${s.note ? `<p class="nt">${esc(s.note)}</p>` : ''}</div>
      <button type="button" class="more" data-act="info" data-id="${s.id}" aria-label="Lagyan ng link o note: ${esc(s.title)}">⋯</button></li>`;
    return top('record') + `<div class="pad">${kidsNote(false)}
      <form id="albumf" class="album" novalidate><label class="f" for="fAlbum">Link ng album o Drive folder</label><div class="inrow"><input id="fAlbum" type="url" inputmode="url" maxlength="${M.link}" placeholder="https://" value="${esc(ev.album)}" autocomplete="off"><button class="btn" type="submit">I-save</button></div><p class="err" id="albumErr" role="alert"></p></form>
      ${ev.album ? `<p class="albumlink">📁 ${link(ev.album)}</p>` : ''}
      <ul class="sum"><li><b>${c('done')}</b> Kuha na</li><li><b>${left}</b> Kulang pa</li><li><b>${c('missed')}</b> Hindi nakuha</li></ul>
      ${left ? `<button type="button" class="btn noprint" data-act="close">Tapos na: gawing “Hindi nakuha” ang ${left} kulang pa</button>` : ''}
      <label class="f noprint">Ipakita ang shots para sa<select data-f="rec"><option value="">Lahat ng gamit</option>${opts(T.TAGS, recTag)}</select></label>
      ${recTag ? `<p class="onlyprint">Mga shot para sa: ${esc(T.TAGS[recTag])}</p>` : ''}
      ${l.map(([g, x]) => `<section class="seg"><h2>${esc(g)}</h2><ul class="recs">${x.map(row).join('')}</ul></section>`).join('') || '<p class="empty">Walang shot sa filter na ito.</p>'}
      <div class="acts noprint"><button type="button" class="btn pri" data-act="print">I-print o i-save bilang PDF</button><a class="btn" href="#/e/${ev.id}/dup">Duplicate para sa susunod na taon</a></div>
      <p class="onlyprint">Ginawa sa Shot List Maker · agapay.dunong.org/shots · Made by Dunong</p></div>`;
  }

  /* ---------- router ---------- */
  async function route(keep) {
    const my = ++drawn, p = location.hash.replace(/^#\/?/, '').split('/'), y = scrollY;
    let html, scr;
    if (p[0] === 'e' && p[1]) {
      const old = ev && ev.id, e = await S.get(p[1]); if (my !== drawn) return;
      ev = e; if (!e || old !== e.id) { filt = { left: false, who: '', tag: '' }; recTag = '' }
      if (!e) { scr = 'none'; html = '<div class="pad"><h1>Wala rito ang event na ito</h1><p>Naka-save lang ang event sa phone at browser kung saan ito ginawa. Kung ginawa mo ito sa loob ng Messenger o Facebook, doon mo rin ito buksan.</p><a class="btn pri" href="#/">Mga event ko</a></div>' }
      else if (p[2] === 'edit') { scr = 'edit'; html = edit() }
      else if (p[2] === 'record') { scr = 'record'; html = record() }
      else if (p[2] === 'dup') { scr = 'new'; html = await form(e.type, e) }
      else { scr = 'check'; html = check() }
    } else if (p[0] === 'new') { scr = 'new'; ev = null; html = await form(T.TYPES.some(t => t.id === p[1]) ? p[1] : '') }
    else { scr = 'home'; ev = null; html = await home() }
    if (my !== drawn) return;
    if (keep !== true && dlg.open) dlg.close();
    screen = scr; document.documentElement.dataset.s = scr; app.innerHTML = html;
    document.title = (ev ? ev.name + ' · ' : '') + 'Shot List Maker | Dunong Agapay';
    if (keep === true) scrollTo(0, y); else scrollTo(0, 0);
  }
  const redraw = () => route(true);

  /* ---------- dialogs ---------- */
  function open(html, onsave) {
    dlg.innerHTML = `<form novalidate>${html}</form>`; if (!dlg.open) dlg.showModal(); dlg.scrollTop = 0;
    dlg.querySelector('form').onsubmit = async e => {
      e.preventDefault();
      try { await onsave(); dlg.close(); redraw() }
      catch (x) { const er = dlg.querySelector('.err'); er.textContent = errText(x); er.scrollIntoView({ block: 'center' }) }
    };
  }
  const val = id => $(id).value;
  const radio = (name, map, cur) => `<div class="seg3" role="radiogroup">${Object.entries(map).map(([k, v]) => `<label><input type="radio" name="${name}" value="${k}"${k === cur ? ' checked' : ''}><span>${esc(v)}</span></label>`).join('')}</div>`;
  const chosen = name => dlg.querySelector(`[name=${name}]:checked`).value;
  const foot = '<p class="err" role="alert"></p><div class="acts"><button class="btn pri" type="submit">I-save</button><button class="btn" type="button" data-act="cancel">Kanselahin</button></div>';

  function shotDialog(s, seg) {
    const isNew = !s, id = ev.id; s = s || { title: '', tip: '', segment: seg || ev.segments[0] || 'Program', format: 'p', priority: 'must', tags: [], assignee: '' };
    const segs = ev.segments.length ? ev.segments : ['Program'];
    open(`<h2>${isNew ? 'Magdagdag ng shot' : 'I-edit ang shot'}</h2>
      <label class="f">Ano ang kukunan?<textarea id="dTitle" rows="2" maxlength="${M.title}">${esc(s.title)}</textarea></label>
      <label class="f">Tip (optional)<textarea id="dTip" rows="2" maxlength="${M.tip}">${esc(s.tip)}</textarea></label>
      <p class="f">Gaano kahalaga?</p>${radio('pri', { must: '★ Must-have', nice: 'Nice-to-have' }, s.priority)}
      <label class="f">Format<select id="dFmt">${opts(Object.fromEntries(Object.entries(T.FORMATS).map(([k, v]) => [k, v.icon + ' ' + v.name])), s.format)}</select></label>
      <label class="f">Bahagi ng event<select id="dSeg">${segs.map((g, i) => `<option value="${i}"${g === s.segment ? ' selected' : ''}>${esc(g)}</option>`).join('')}<option value="new">＋ Bagong bahagi…</option></select></label>
      <label class="f" id="dSegW" hidden>Pangalan ng bagong bahagi<input id="dSegN" maxlength="${M.segment}"></label>
      <label class="f">Naka-assign kay (first name, optional)<input id="dWho" maxlength="${M.person}" value="${esc(s.assignee)}" autocomplete="off"></label>
      ${people().length ? `<div class="names">${people().map(n => `<button type="button" data-name="${esc(n)}">${esc(n)}</button>`).join('')}</div>` : ''}
      <fieldset><legend>Para saan gagamitin?</legend><div class="checks">${Object.entries(T.TAGS).map(([k, v]) => `<label><input type="checkbox" name="tag" value="${k}"${s.tags.includes(k) ? ' checked' : ''}><span>${esc(v)}</span></label>`).join('')}</div></fieldset>
      ${foot}${isNew ? '' : '<button type="button" class="btn danger" id="dDel">Burahin ang shot</button>'}`, async () => {
      const g = val('dSeg') === 'new' ? val('dSegN').trim() || s.segment : segs[+val('dSeg')];
      const patch = { title: val('dTitle'), tip: val('dTip'), priority: chosen('pri'), format: val('dFmt'), segment: g, assignee: val('dWho'), tags: [...dlg.querySelectorAll('[name=tag]:checked')].map(x => x.value) };
      if (isNew) await S.addShot(id, patch); else await S.updateShots(id, [[s.id, patch]]);
      toast(isNew ? 'Naidagdag ang shot.' : 'Na-save.');
    });
    $('dSeg').onchange = () => { const n = val('dSeg') === 'new'; $('dSegW').hidden = !n; if (n) $('dSegN').focus() };
    dlg.querySelectorAll('[data-name]').forEach(b => { b.onclick = () => { $('dWho').value = b.dataset.name } });
    if (!isNew) $('dDel').onclick = () => run(async () => {
      await S.removeShot(id, s.id); dlg.close(); redraw();
      toast('Nabura ang shot.', async () => { await S.addShot(id, s); redraw() });
    });
    if (isNew) $('dTitle').focus();
  }

  function infoDialog(s) {
    const id = ev.id;
    open(`<h2>${esc(s.title)}</h2>${s.tip ? `<p class="tip">${esc(s.tip)}</p>` : ''}
      <p class="f">Status</p>${radio('st', STATUS, s.status)}
      <label class="f">Sino ang kumuha? (first name)<input id="dBy" maxlength="${M.person}" value="${esc(s.capturedBy)}" autocomplete="off"></label>
      <label class="f">Link ng file (Drive, Facebook album)<input id="dLink" type="url" inputmode="url" maxlength="${M.link}" placeholder="https://" value="${esc(s.link)}" autocomplete="off"></label>
      <label class="f">Note<textarea id="dNote" rows="3" maxlength="${M.note}">${esc(s.note)}</textarea></label>${foot}`,
      async () => { await S.updateShots(id, [[s.id, { status: chosen('st'), capturedBy: val('dBy'), link: val('dLink'), note: val('dNote') }]]); toast('Na-save.') });
  }

  function detailsDialog() {
    const id = ev.id, f = (i, l, v, x) => `<label class="f">${l}<input id="${i}" value="${esc(v)}" ${x || `maxlength="${M.name}"`} autocomplete="off"></label>`;
    open('<h2>Detalye ng event</h2>' + f('dN', 'Pangalan ng event', ev.name) + f('dD', 'Petsa', ev.date, 'type="date"') + f('dC', 'Church o organization', ev.church) + f('dV', 'Venue', ev.venue) + foot,
      () => S.updateEvent(id, { name: val('dN'), date: val('dD'), church: val('dC'), venue: val('dV') }));
  }

  function deleteDialog() {
    const id = ev.id;
    open(`<h2>Burahin ang “${esc(ev.name)}”?</h2><p>Mawawala ang buong listahan at record. Hindi na ito maibabalik.</p><p class="err" role="alert"></p>
      <div class="acts"><button class="btn danger" type="submit">Oo, burahin</button><button class="btn pri" type="button" data-act="cancel">Huwag</button></div>`,
      async () => { await S.remove(id); location.hash = '#/'; toast('Nabura ang event.') });
  }

  /* ---------- taps ---------- */
  /* One tick changes only its own row, so the list never jumps under the thumb, even with the "Kulang pa" filter on. */
  async function tick(id) {
    const s = ev.shots.find(x => x.id === id); if (!s) return;
    const e = await run(() => S.updateShots(ev.id, [[id, { status: s.status === 'done' ? 'pending' : 'done' }]]));
    if (!e) return; if (!ev || ev.id !== e.id) return; ev = e;
    const li = app.querySelector(`[data-row="${id}"]`), n = ev.shots.find(x => x.id === id); if (!li || !n) return;
    const box = document.createElement('ul'); box.innerHTML = tickRow(n); const fresh = box.firstElementChild;
    const had = li.contains(document.activeElement); li.className = fresh.className; li.innerHTML = fresh.innerHTML; if (had) li.querySelector('.tick').focus({ preventScroll: true });
    $('prog').innerHTML = progress(); $('leftN').textContent = ev.shots.filter(x => x.status === 'pending').length;
    if (n.status === 'done' && navigator.vibrate) navigator.vibrate(20);
  }
  const acts = {
    tick: b => tick(b.dataset.id),
    info: b => infoDialog(ev.shots.find(s => s.id === b.dataset.id)),
    edit: b => shotDialog(ev.shots.find(s => s.id === b.dataset.id)),
    add: b => ev.shots.length >= M.shots ? toast(ERR.full) : shotDialog(null, b.dataset.seg),
    up: b => move(b, -1), down: b => move(b, 1),
    details: detailsDialog, delev: deleteDialog,
    cancel: () => dlg.close(),
    left: () => { filt.left = !filt.left; redraw() },
    kidsok: () => run(async () => { await S.updateEvent(ev.id, { kidsOk: true }); redraw() }),
    print: () => { if (INAPP) toast('Hindi gumagana ang print sa loob ng Facebook o Messenger. Gamitin ang Chrome o Safari.'); else print() },
    close: () => run(async () => {
      const id = ev.id, l = ev.shots.filter(s => s.status === 'pending').map(s => s.id); await S.updateShots(id, l.map(x => [x, { status: 'missed' }])); redraw();
      toast(l.length + ' shots ang minarkahang Hindi nakuha.', async () => { await S.updateShots(id, l.map(x => [x, { status: 'pending' }])); redraw() });
    })
  };
  async function move(b, dir) {
    const id = b.dataset.id, act = b.dataset.act; await run(() => S.moveShot(ev.id, id, dir)); await redraw();
    const n = app.querySelector(`[data-act="${act}"][data-id="${id}"]`); if (n && !n.disabled) n.focus({ preventScroll: true });
  }
  document.addEventListener('click', e => { const b = e.target.closest('[data-act]'); if (b && acts[b.dataset.act]) acts[b.dataset.act](b) });
  app.addEventListener('change', e => {
    const t = e.target, k = t.dataset.f;
    if (k === 'rec') recTag = t.value; else if (k) filt[k] = t.value;
    if (k) return redraw();
    if (t.name === 'type') { $('fName').placeholder = 'Hal. ' + T.type(t.value).ex; $('typeErr').textContent = '' }
  });
  app.addEventListener('submit', async e => {
    e.preventDefault(); const f = e.target;
    if (f.id === 'albumf') {
      try { await S.updateEvent(ev.id, { album: val('fAlbum') }); await redraw(); toast('Na-save ang link.') } catch (x) { $('albumErr').textContent = errText(x) }
    } else if (f.id === 'newf') {
      const src = f.dataset.src, t = f.querySelector('[name=type]:checked');
      if (!src && !t) { $('typeErr').textContent = 'Pumili muna ng uri ng event.'; f.scrollIntoView(); return }
      if (!val('fName').trim()) { $('nameErr').textContent = ERR.name; $('fName').focus(); return }
      const btn = f.querySelector('[type=submit]'), info = { name: val('fName'), date: val('fDate'), church: val('fChurch'), venue: val('fVenue') };
      if (t) info.type = t.value; btn.disabled = true;
      const n = await run(() => src ? S.duplicate(src, info) : S.create(info)); btn.disabled = false;
      if (n) { if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => 0); go('#/e/' + n.id + '/edit') }
    }
  });

  if (INAPP) {
    $('iab').hidden = false;
    $('iabCopy').onclick = async () => { const u = location.href.split('#')[0]; try { await navigator.clipboard.writeText(u); toast('Na-copy na ang link. I-paste sa Chrome o Safari.') } catch (e) { toast(u) } };
  }
  addEventListener('hashchange', () => route());
  S.watch(id => { if (!dlg.open && screen !== 'new' && (!ev || !id || id === ev.id)) redraw() });
  route();
  if ('serviceWorker' in navigator && location.protocol === 'https:' || location.hostname === 'localhost') navigator.serviceWorker && navigator.serviceWorker.register('/shots/sw.js', { scope: '/shots/' }).catch(() => 0);
})();
