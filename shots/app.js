/* Shot List Maker · screens. Made by Dunong (https://dunong.org).
   Routes: #/  #/new  #/new/TYPE  #/e/ID (checklist)  #/e/ID/edit  #/e/ID/record  #/e/ID/dup
           #/e/ID/share  #/t/ID/KEY (team link)  #/v/ID/KEY (view-only link)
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
    link: 'Dapat nagsisimula ang link sa https://', full: 'Hanggang ' + M.shots + ' shots lang ang bawat event.',
    net: 'Hindi maabot ang server. Tingnan ang internet mo at subukan ulit.', rate: 'Marami nang event ang na-share mula sa internet na ito ngayong araw. Subukan ulit bukas.',
    gone: 'Hindi na gumagana ang link na ito. Baka kulang ang nakopya, o nabura na ang event.', view: 'Pang-tingin lang ang link mo. Hingin sa leader ang team link.', big: 'Masyado nang malaki ang event na ito.', taken: 'Hindi ma-share ang event na ito. Gamitin ang Duplicate at iyon ang i-share.'
  };
  const errText = e => ERR[e && e.code] || 'May mali. Subukan ulit.';
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const niceDate = d => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(d || ''); return m && MONTHS[m[2] - 1] ? MONTHS[m[2] - 1] + ' ' + (+m[3]) + ', ' + m[1] : '' };
  const today = () => { const d = new Date(), p = n => String(n).padStart(2, '0'); return d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()) };
  const INAPP = /FBAN|FBAV|FB_IAB|FBIOS|Messenger|Instagram|Line\/|MicroMessenger|TikTok|musical_ly|Bytedance/i.test(navigator.userAgent || '');

  let ev = null, screen = 'home', drawn = 0;
  let homeIds = [], stale = false;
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

  const canEdit = () => !ev.shared || ev.shared.role === 'team';
  const me = () => S.me() || '';
  /* only what the person really changed, so two people can work on one shot */
  const changed = (old, now) => Object.fromEntries(Object.entries(now).filter(([k, v]) => JSON.stringify(typeof v === 'string' ? v.trim() : v) !== JSON.stringify(old[k])));
  function net() {
    if (ev.gone) return '<span class="off">Nabura na ito sa server. Kopya na lang ng phone na ito ang nakikita mo.</span>';
    if (!ev.shared) return ''; const w = ev.shared.waiting;
    return w ? `<span class="off">⏳ ${w} pagbabago ang naka-save dito at ipapadala kapag may signal.</span>`
      : S.isLive(ev.id) ? '<span class="on">● Live: nakikita agad ng lahat ang bawat tick</span>' : '<span class="off">○ Kumokonekta… Puwede ka pa ring mag-tick.</span>';
  }
  function top(tab) {
    const t = (k, h, n) => `<a href="#/e/${ev.id}${h}"${tab === k ? ' aria-current="page"' : ''}>${n}</a>`;
    const sub = [niceDate(ev.date), ev.church, ev.venue].filter(Boolean).map(esc).join(' · ');
    return `<div class="evtop"><a class="back" href="#/">‹ Mga event ko</a><h1>${T.type(ev.type).icon} ${esc(ev.name)}</h1>${sub ? `<p>${sub}</p>` : ''}<p id="net" aria-live="off">${net()}</p></div>
      <nav class="tabs" aria-label="Event">${canEdit() ? t('edit', '/edit', 'I-edit') : ''}${t('check', '', 'Checklist')}${t('record', '/record', 'Record')}${canEdit() ? t('share', '/share', 'I-share') : ''}</nav>${canEdit() ? '' : '<p class="viewer">👁 Pang-tingin lang ang link na ito.</p>'}`;
  }

  /* ---------- screens ---------- */
  async function home() {
    const list = await S.list(); homeIds = list.filter(e => e.shared).slice(0, 8).map(e => e.id);
    return `<div class="pad"><a class="btn pri big" href="#/new">＋ Gumawa ng event</a>
      <h2>Mga event ko</h2>` + (list.length ? `<ul class="evs">${list.map(e => {
        const m = musts(e); return `<li><a href="#/e/${e.id}"><span class="em" aria-hidden="true">${T.type(e.type).icon}</span><span class="grow"><b>${esc(e.name)}</b><small>${[niceDate(e.date), e.church].filter(Boolean).map(esc).join(' · ') || esc(T.type(e.type).name)}${e.shared ? ' · 👥 Shared' : ''}</small>
          <span class="bar" aria-hidden="true"><i style="width:${m.all ? m.done / m.all * 100 : 0}%"></i></span><small>${m.done} sa ${m.all} must-have ang kuha na</small></span><span aria-hidden="true">›</span></a></li>`
      }).join('')}</ul>` : '<p class="empty">Wala ka pang event dito. Pumili ng uri ng event at may handa nang listahan ng shots.</p>')
      + `<p class="note">📌 Ang event na hindi pa naka-share ay nasa phone at browser na ito lang. Mawawala ito kapag nag-clear ka ng browser data. Kapag naka-share na, buksan lang ulit ang team link.</p></div>`;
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
      ${ev.shared ? '' : `<a class="btn pri big" href="#/e/${ev.id}/share">Handa na: i-share sa team</a>`}
      <a class="btn big${ev.shared ? ' pri' : ''}" href="#/e/${ev.id}">${ev.shared ? 'Handa na: buksan ang checklist' : 'Mag-isa lang ako: buksan ang checklist'}</a>
      <button type="button" class="btn danger" data-act="delev">Burahin ang event</button></div>`;
  }

  function progress() {
    const m = musts(ev), left = m.all - m.done, pct = m.all ? m.done / m.all * 100 : 0;
    return `<p><b>${!m.all ? 'Walang must-have sa listahan' : left ? left + ' must-have ang kulang pa' : 'Kumpleto ang must-have! 🎉'}</b><span>${m.done}/${m.all}</span></p>
      <div class="bar" role="progressbar" aria-label="Must-have shots na kuha na" aria-valuemin="0" aria-valuemax="${m.all}" aria-valuenow="${m.done}"><i style="width:${pct}%"></i></div>`;
  }
  const passes = s => (!filt.left || s.status === 'pending') && (!filt.who || (filt.who === '-' ? !s.assignee : s.assignee === filt.who.slice(1))) && (!filt.tag || s.tags.includes(filt.tag));
  const tickRow = s => `<li class="${s.status}" data-row="${s.id}"><button type="button" class="tick" role="checkbox" aria-checked="${s.status === 'done'}"${canEdit() ? ` data-act="tick" data-id="${s.id}"` : ' aria-disabled="true"'}><span class="boxw"><span class="box" aria-hidden="true"></span><span class="by">${s.status === 'done' ? esc(s.capturedBy) : s.status === 'missed' ? 'Hindi nakuha' : ''}</span></span><span class="grow"><b>${esc(s.title)}</b>${s.tip ? `<span class="tip">${esc(s.tip)}</span>` : ''}
      <span class="meta">${must(s)}${fmt(s)}${s.assignee ? `<span class="tag who">👤 ${esc(s.assignee)}</span>` : ''}${s.link || s.note ? '<span class="tag">📎</span>' : ''}</span></span></button>
      ${canEdit() ? `<button type="button" class="more" data-act="info" data-id="${s.id}" aria-label="Link, note at iba pa: ${esc(s.title)}">⋯</button>` : ''}</li>`;
  function check() {
    const who = people(); if (filt.who.length > 1 && !who.includes(filt.who.slice(1))) filt.who = '';
    const l = groups(ev.shots.filter(passes)), left = ev.shots.filter(s => s.status === 'pending').length;
    return top('check') + `<div class="prog" id="prog">${progress()}</div>
      <div class="filters"><button type="button" data-act="left" aria-pressed="${filt.left}">Kulang pa <span id="leftN">${left}</span></button>
        ${who.length ? `<select data-f="who" aria-label="Kanino naka-assign"><option value="">Lahat ng tao</option><option value="-"${filt.who === '-' ? ' selected' : ''}>Walang naka-assign</option>${who.map(w => `<option value="=${esc(w)}"${filt.who === '=' + w ? ' selected' : ''}>${esc(w)}</option>`).join('')}</select>` : ''}
        <select data-f="tag" aria-label="Para saan gagamitin"><option value="">Lahat ng gamit</option>${opts(T.TAGS, filt.tag)}</select></div>
      <div class="pad">${canEdit() && ev.shared ? `<p class="mename">${me() ? 'Ikaw si <b>' + esc(me()) + '</b>.' : 'Wala ka pang pangalan sa ticks mo.'} <button type="button" data-act="name">${me() ? 'Palitan' : 'Ilagay'}</button></p>` : ''}
      ${ev.kidsOk ? '' : kidsNote(true)}
      ${l.map(([g, x]) => `<section class="seg"><h2>${esc(g)}</h2><ul class="ticks">${x.map(tickRow).join('')}</ul></section>`).join('') || `<p class="empty">${ev.shots.length ? (filt.left && !left ? 'Kuha na ang lahat. Salamat sa paglilingkod!' : 'Walang shot sa filter na ito.') : 'Walang shots. Magdagdag sa I-edit.'}</p>`}
      <a class="btn big" href="#/e/${ev.id}/record">Tapos na ang event: tingnan ang Record</a></div>`;
  }

  function record() {
    const c = k => ev.shots.filter(s => s.status === k).length, left = c('pending');
    const l = groups(ev.shots.filter(s => !recTag || s.tags.includes(recTag)));
    const row = s => `<li class="${s.status}"><div class="grow"><b>${esc(s.title)}</b><span class="meta"><span class="tag st-${s.status}">${s.status === 'done' ? '✓' : s.status === 'missed' ? '✕' : '○'} ${STATUS[s.status]}</span>${must(s)}${fmt(s)}</span>
      ${s.capturedBy ? `<p>Kinunan ni ${esc(s.capturedBy)}</p>` : s.assignee ? `<p>Naka-assign kay ${esc(s.assignee)}</p>` : ''}${s.link ? `<p>${link(s.link)}</p>` : ''}${s.note ? `<p class="nt">${esc(s.note)}</p>` : ''}</div>
      ${canEdit() ? `<button type="button" class="more" data-act="info" data-id="${s.id}" aria-label="Lagyan ng link o note: ${esc(s.title)}">⋯</button>` : ''}</li>`;
    return top('record') + `<div class="pad">${kidsNote(false)}
      ${canEdit() ? `<form id="albumf" class="album" novalidate><label class="f" for="fAlbum">Link ng album o Drive folder</label><div class="inrow"><input id="fAlbum" type="url" inputmode="url" maxlength="${M.link}" placeholder="https://" value="${esc(ev.album)}" autocomplete="off"><button class="btn" type="submit">I-save</button></div><p class="err" id="albumErr" role="alert"></p></form>` : ''}
      ${ev.album ? `<p class="albumlink">📁 ${link(ev.album)}</p>` : ''}
      <ul class="sum"><li><b>${c('done')}</b> Kuha na</li><li><b>${left}</b> Kulang pa</li><li><b>${c('missed')}</b> Hindi nakuha</li></ul>
      ${left && canEdit() ? `<button type="button" class="btn noprint" data-act="close">Tapos na: gawing “Hindi nakuha” ang ${left} kulang pa</button>` : ''}
      <label class="f noprint">Ipakita ang shots para sa<select data-f="rec"><option value="">Lahat ng gamit</option>${opts(T.TAGS, recTag)}</select></label>
      ${recTag ? `<p class="onlyprint">Mga shot para sa: ${esc(T.TAGS[recTag])}</p>` : ''}
      ${l.map(([g, x]) => `<section class="seg"><h2>${esc(g)}</h2><ul class="recs">${x.map(row).join('')}</ul></section>`).join('') || '<p class="empty">Walang shot sa filter na ito.</p>'}
      <div class="acts noprint"><button type="button" class="btn pri" data-act="print">I-print o i-save bilang PDF</button><a class="btn" href="#/e/${ev.id}/dup">Duplicate para sa susunod na taon</a></div>
      ${ev.shared ? '<p class="note noprint">Kusang nabubura sa server ang event kapag 12 buwan nang walang nagbukas o nagbago nito. Mag-save ng PDF para may kopya kayo.</p>' : ''}
      ${canEdit() ? '' : '<button type="button" class="btn danger noprint" data-act="delev">Alisin sa phone na ito</button>'}
      <p class="onlyprint">Ginawa sa Shot List Maker · agapay.dunong.org/shots · Made by Dunong</p></div>`;
  }

  const longDate = () => niceDate(ev.date) ? ' (' + niceDate(ev.date) + ')' : '';
  let links = null;
  const teamMsg = () => `📸 Shot list natin para sa ${ev.name}${longDate()}\n\nBuksan ang link, ilagay ang first name mo, at i-tick ang bawat shot na nakuha mo na. Makikita agad ng buong team:\n${links.team}\n\nPaki-pin ang message na ito. Ito lang ang daan papunta sa listahan.`;
  async function share() {
    const l = await S.links(ev.id); if (!l) return top('share') + `<div class="pad"><h2>I-share sa media team</h2>
      <p>Gagawa kami ng isang link. Kahit sinong may link ay makakakita at makaka-tick sa sarili niyang phone. Walang sign-up para sa kanila.</p>
      <p class="note"><b>Ano ang ise-save sa server ng Dunong:</b> detalye ng event, listahan ng shots, first names, notes at links. Walang photos o videos. Kusang nabubura ang event kapag 12 buwan nang walang nagbukas o nagbago nito. <a href="/privacy/">Privacy</a></p>
      <form id="sharef" novalidate><label class="f">Ano ang pangalan mo? (first name)<input id="sName" maxlength="${M.person}" value="${esc(me())}" autocomplete="given-name"></label>
      <p class="err" id="shareErr" role="alert"></p><button class="btn pri big" type="submit">Gumawa ng team link</button></form></div>`;
    const abs = h => location.origin + location.pathname + h; links = { team: abs(l.team), view: abs(l.view) };
    return top('share') + `<div class="pad"><h2>Team link: puwedeng mag-tick at mag-edit</h2>
      <p>I-paste ito sa group chat ng media team.</p><p class="linkbox">${esc(links.team)}</p>
      <div class="acts"><button type="button" class="btn pri" data-act="copymsg">Kopyahin ang message para sa group chat</button><button type="button" class="btn" data-act="copyteam">Link lang</button>${navigator.share ? '<button type="button" class="btn" data-act="sendmsg">I-send…</button>' : ''}</div>
      <pre class="msgbox">${esc(teamMsg())}</pre>
      <p class="warn">⚠️ <b>Itago ang team link.</b> Ito lang ang susi sa event, at walang account na makakabawi nito. I-pin ang message sa group chat. Huwag itong i-post sa public, dahil makakapag-edit ang sinumang may hawak nito.</p>
      <h2>View-only link: pang-tingin lang</h2><p>Para sa pastor at sa gumagawa ng posters. Walang mababago ang may hawak nito.</p><p class="linkbox">${esc(links.view)}</p>
      <div class="acts"><button type="button" class="btn" data-act="copyview">Kopyahin ang view-only link</button></div>
      <a class="btn pri big" href="#/e/${ev.id}">Buksan ang checklist</a></div>`;
  }
  async function copy(t, said) {
    try { await navigator.clipboard.writeText(t) } catch (e) {
      const x = document.createElement('textarea'); x.value = t; x.style.cssText = 'position:fixed;opacity:0'; document.body.append(x); x.select(); const ok = document.execCommand('copy'); x.remove();
      if (!ok) return toast('Hindi makopya. Diinan nang matagal ang link para makopya.');
    }
    toast(said);
  }

  /* ---------- router ---------- */
  async function route(keep) {
    const my = ++drawn, p = location.hash.replace(/^#\/?/, '').split('/'), y = scrollY;
    let html, scr;
    if (p[0] === 'e' && p[1]) {
      const old = ev && ev.id, e = await S.get(p[1]); if (my !== drawn) return;
      ev = e; if (!e || old !== e.id) { filt = { left: false, who: '', tag: '' }; recTag = '' }
      if (!e) { scr = 'none'; html = '<div class="pad"><h1>Wala rito ang event na ito</h1><p>Kung naka-share ang event, buksan ang team link na nasa group chat ninyo. Kung hindi, nasa phone at browser lang ito kung saan ginawa. Kung ginawa ito sa loob ng Messenger o Facebook, doon ito buksan.</p><a class="btn pri" href="#/">Mga event ko</a></div>' }
      else if (p[2] === 'edit' && canEdit()) { scr = 'edit'; html = edit() }
      else if (p[2] === 'share' && canEdit()) { scr = 'share'; html = await share() }
      else if (p[2] === 'record') { scr = 'record'; html = record() }
      else if (p[2] === 'dup') { scr = 'new'; html = await form(e.type, e) }
      else { scr = 'check'; html = check() }
    } else if (p[0] === 't' || p[0] === 'v') {
      ev = null; if (keep !== true) { document.documentElement.dataset.s = 'join'; app.innerHTML = '<div class="pad"><h1>Binubuksan ang shot list…</h1></div>' }
      try {
        const e = await S.join(p[1], p[2]); if (my !== drawn) return;
        history.replaceState(null, '', '#/e/' + e.id);      /* the key does not stay in the address bar */
        await route(); if (e.shared.role === 'team' && S.me() === null) nameDialog(); return;
      } catch (e) {
        if (my !== drawn) return; scr = 'join'; html = `<div class="pad"><h1>Hindi mabuksan</h1><p>${esc(errText(e))}</p><button type="button" class="btn pri" data-act="retry">Subukan ulit</button> <a class="btn" href="#/">Mga event ko</a></div>`;
      }
    } else if (p[0] === 'new') { scr = 'new'; ev = null; html = await form(T.TYPES.some(t => t.id === p[1]) ? p[1] : '') }
    else { scr = 'home'; ev = null; html = await home() }
    if (my !== drawn) return;
    if (keep !== true && dlg.open) dlg.close();
    stale = false; S.live(ev && ev.shared && scr !== 'new' ? ev.id : '');
    screen = scr; document.documentElement.dataset.s = scr; app.innerHTML = html;
    document.title = (ev ? ev.name + ' · ' : '') + 'Shot List Maker | Dunong Agapay';
    if (ev && ev.shared) $('net') && ($('net').innerHTML = net());
    if (keep === true) scrollTo(0, y); else scrollTo(0, 0);
    if (scr === 'home' && keep !== true && homeIds.length) S.refresh(homeIds);
  }
  const redraw = () => route(true);

  /* Something changed on another phone. On the checklist only the changed rows are redrawn, so nothing jumps under the thumb.
     While someone is typing or a dialog is open, wait until they finish. */
  async function refresh(id) {
    if (screen === 'home') { if (!ev) redraw(); return }
    if (!ev || (id && id !== ev.id) || screen === 'new' || screen === 'join') return;
    const n = await S.get(ev.id), f = document.activeElement; if (!ev || screen === 'new') return;
    if (dlg.open || (app.contains(f) && /^(INPUT|TEXTAREA|SELECT)$/.test(f.tagName))) { stale = true; if (n && $('net')) { const o = ev; ev = n; $('net').innerHTML = net(); ev = o } return }
    const shape = e => e && JSON.stringify([e.name, e.date, e.church, e.venue, e.type, e.kidsOk, e.gone, e.shared && e.shared.role, e.segments, e.shots.map(s => [s.id, s.segment, s.assignee])]);
    if (!n || shape(n) !== shape(ev)) return redraw();
    const old = ev; ev = n; $('net').innerHTML = net();
    if (screen === 'check') { n.shots.forEach((s, i) => { if (JSON.stringify(s) !== JSON.stringify(old.shots[i])) row(s) }); counts() }
    else if (JSON.stringify([n.album, n.shots]) !== JSON.stringify([old.album, old.shots])) redraw();
  }
  const catchUp = () => { if (stale) setTimeout(() => { if (stale) refresh('') }, 50) };
  dlg.addEventListener('close', catchUp); app.addEventListener('focusout', catchUp);
  function row(s) {
    const li = app.querySelector(`[data-row="${s.id}"]`); if (!li) return;
    const box = document.createElement('ul'); box.innerHTML = tickRow(s); const fresh = box.firstElementChild, had = li.contains(document.activeElement);
    li.className = fresh.className; li.innerHTML = fresh.innerHTML; if (had) li.querySelector('.tick').focus({ preventScroll: true });
  }
  const counts = () => { $('prog').innerHTML = progress(); $('leftN').textContent = ev.shots.filter(x => x.status === 'pending').length };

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
      if (isNew) await S.addShot(id, patch); else await S.updateShots(id, [[s.id, changed(s, patch)]]);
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
      async () => { const p = changed(s, { status: chosen('st'), capturedBy: val('dBy'), link: val('dLink'), note: val('dNote') });
        if (p.status === 'done' && !('capturedBy' in p) && !s.capturedBy && me()) p.capturedBy = me(); await S.updateShots(id, [[s.id, p]]); toast('Na-save.') });
  }

  function detailsDialog() {
    const id = ev.id, old = ev, f = (i, l, v, x) => `<label class="f">${l}<input id="${i}" value="${esc(v)}" ${x || `maxlength="${M.name}"`} autocomplete="off"></label>`;
    open('<h2>Detalye ng event</h2>' + f('dN', 'Pangalan ng event', ev.name) + f('dD', 'Petsa', ev.date, 'type="date"') + f('dC', 'Church o organization', ev.church) + f('dV', 'Venue', ev.venue) + foot,
      () => S.updateEvent(id, changed(old, { name: val('dN'), date: val('dD'), church: val('dC'), venue: val('dV') })));
  }

  function nameDialog() {
    open(`<h2>Ano ang pangalan mo?</h2><p>First name lang. Lalabas ito sa bawat shot na iti-tick mo.</p><label class="f">First name<input id="dMe" maxlength="${M.person}" value="${esc(me())}" autocomplete="given-name"></label>
      <p class="err" role="alert"></p><div class="acts"><button class="btn pri" type="submit">OK</button><button class="btn" type="button" data-act="cancel">Mamaya na</button></div>`, async () => S.me(val('dMe')));
    $('dMe').focus();
  }

  function deleteDialog() {
    const id = ev.id, sh = ev.shared, team = sh && sh.role === 'team';
    open(`<h2>${sh ? 'Alisin o burahin' : 'Burahin'} ang “${esc(ev.name)}”?</h2>
      <p>${sh ? 'Kapag inalis sa phone na ito, nandoon pa rin ito para sa iba. Mabubuksan mo ulit gamit ang link.' + (sh.waiting ? ' <b>May ' + sh.waiting + ' pagbabago na hindi pa naipapadala at mawawala.</b>' : '') : 'Mawawala ang buong listahan at record. Hindi na ito maibabalik.'}</p>
      ${team ? '<label class="chk"><input type="checkbox" id="dAll"><span>Burahin para sa <b>buong team</b>. Titigil ang dalawang link at hindi na ito maibabalik.</span></label>' : ''}<p class="err" role="alert"></p>
      <div class="acts"><button class="btn danger" type="submit">${sh ? 'Ituloy' : 'Oo, burahin'}</button><button class="btn pri" type="button" data-act="cancel">Huwag</button></div>`,
      async () => { await S.remove(id, !!(team && $('dAll').checked)); ev = null; location.hash = '#/'; toast('Naalis ang event.') });
  }

  /* ---------- taps ---------- */
  /* One tick changes only its own row, so the list never jumps under the thumb, even with the "Kulang pa" filter on. */
  async function tick(id) {
    const s = ev.shots.find(x => x.id === id); if (!s) return;
    const e = await run(() => s.status === 'done' ? S.updateShots(ev.id, [[id, { status: 'pending', capturedBy: '' }]]) : S.tick(ev.id, id, me()));
    if (!e || !ev || ev.id !== e.id) return; ev = e; const n = ev.shots.find(x => x.id === id); if (!n) return redraw();
    row(n); counts(); $('net').innerHTML = net();
    if (n.status === 'done' && navigator.vibrate) navigator.vibrate(20);
  }
  const acts = {
    tick: b => tick(b.dataset.id),
    info: b => infoDialog(ev.shots.find(s => s.id === b.dataset.id)),
    edit: b => shotDialog(ev.shots.find(s => s.id === b.dataset.id)),
    add: b => ev.shots.length >= M.shots ? toast(ERR.full) : shotDialog(null, b.dataset.seg),
    up: b => move(b, -1), down: b => move(b, 1),
    details: detailsDialog, delev: deleteDialog, name: nameDialog, retry: () => route(),
    copymsg: () => copy(teamMsg(), 'Na-copy na. I-paste sa group chat.'), copyteam: () => copy(links.team, 'Na-copy na ang team link.'), copyview: () => copy(links.view, 'Na-copy na ang view-only link.'),
    sendmsg: () => navigator.share({ text: teamMsg() }).catch(() => 0),
    cancel: () => dlg.close(),
    left: () => { filt.left = !filt.left; redraw() },
    kidsok: () => run(async () => { await S.kidsOk(ev.id); redraw() }),
    print: () => { if (INAPP) toast('Hindi gumagana ang print sa loob ng Facebook o Messenger. Gamitin ang Chrome o Safari.'); else print() },
    close: () => run(async () => {
      const id = ev.id, l = ev.shots.filter(s => s.status === 'pending').map(s => s.id); await S.miss(id, l); redraw();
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
    } else if (f.id === 'sharef') {
      const b = f.querySelector('button'); b.disabled = true; b.textContent = 'Sandali lang…'; $('shareErr').textContent = '';
      try { S.me(val('sName')); await S.share(ev.id); document.activeElement.blur(); await route() }
      catch (x) { if (!x.code) console.error(x); b.disabled = false; b.textContent = 'Gumawa ng team link'; $('shareErr').textContent = errText(x) }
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
    $('iabCopy').onclick = async () => { const l = ev && await S.links(ev.id); copy(location.origin + location.pathname + (l ? l.team || l.view : ''), 'Na-copy na ang link. I-paste sa Chrome o Safari.') };
  }
  addEventListener('hashchange', () => route());
  S.watch(refresh);
  route();
  if ('serviceWorker' in navigator && location.protocol === 'https:' || location.hostname === 'localhost') navigator.serviceWorker && navigator.serviceWorker.register('/shots/sw.js', { scope: '/shots/' }).catch(() => 0);
})();
