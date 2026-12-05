/* Dunong Agapay sheet import · Made by Dunong · https://agapay.dunong.org
   Reads an Excel/CSV file or a pasted table (from Google Sheets or Excel) and finds the
   Name and Class columns, so a registration sheet goes straight into the ID Maker,
   Raffle Draw Maker and Certificate Maker. Free to use and copy; keep the "Made by Dunong" credit. */
window.DunongImport = (function () {
  'use strict';
  var NAME = /^(full\s*name|complete\s*name|name|names|pangalan|buong\s*pangalan|child'?s\s*(full\s*)?name|participant|attendee|student)$/i;
  var FIRST = /^(first\s*name|given\s*name|unang\s*pangalan)$/i;
  var LAST = /^(last\s*name|surname|family\s*name|apelyido)$/i;
  var CLASS = /^(class|klase|level|grade|grade\s*level|group|grupo|age\s*group|section)$/i;
  var XLSX_URL = 'https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js';

  function norm(v) { return String(v == null ? '' : v).replace(/\s+/g, ' ').trim(); }

  function parseCSV(t) {
    t = String(t).replace(/^﻿/, '');
    var first = t.split('\n')[0], out = [], row = [], f = '', q = false;
    var d = first.indexOf('\t') >= 0 ? '\t' : (first.indexOf(';') >= 0 && first.indexOf(',') < 0 ? ';' : ',');
    for (var i = 0; i < t.length; i++) {
      var ch = t[i];
      if (q) { if (ch === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += ch; }
      else if (ch === '"') q = true;
      else if (ch === d) { row.push(f); f = ''; }
      else if (ch === '\n' || ch === '\r') { if (ch === '\r' && t[i + 1] === '\n') i++; row.push(f); out.push(row); row = []; f = ''; }
      else f += ch;
    }
    row.push(f); out.push(row);
    return out;
  }

  function loadXLSX() {
    if (window.XLSX) return Promise.resolve();
    return new Promise(function (ok, no) {
      var s = document.createElement('script'); s.src = XLSX_URL; s.onload = ok; s.onerror = no; document.head.appendChild(s);
    });
  }

  /* rows -> { header: bool, people: [{name, cls}], hasClass, classes } */
  function analyze(rows) {
    rows = (rows || []).map(function (r) { return (r || []).map(norm); }).filter(function (r) { return r.some(Boolean); });
    var h = -1, i;
    for (i = 0; i < Math.min(10, rows.length); i++) {
      if (rows[i].some(function (c) { return NAME.test(c) || FIRST.test(c); })) { h = i; break; }
    }
    if (h < 0) return { header: false, rows: rows, people: [], hasClass: false, classes: [] };
    var H = rows[h];
    var ni = H.findIndex(function (c) { return NAME.test(c); });
    var fi = H.findIndex(function (c) { return FIRST.test(c); });
    var li = H.findIndex(function (c) { return LAST.test(c); });
    var ci = H.findIndex(function (c) { return CLASS.test(c); });
    var people = rows.slice(h + 1).map(function (r) {
      var name = ni >= 0 ? r[ni] : [r[fi], li >= 0 ? r[li] : ''].filter(Boolean).join(' ');
      return { name: norm(name), cls: ci >= 0 ? norm(r[ci]) : '' };
    }).filter(function (p) { return p.name; });
    var classes = [];
    people.forEach(function (p) { if (p.cls && classes.indexOf(p.cls) < 0) classes.push(p.cls); });
    return { header: true, rows: rows, people: people, hasClass: classes.length > 0, classes: classes };
  }

  /* a pasted table with a header row (copied from Google Sheets or Excel); null if it is not one */
  function fromPaste(text) {
    if (!text || text.indexOf('\t') < 0) return null;
    var a = analyze(text.split(/\r?\n/).map(function (l) { return l.split('\t'); }));
    return a.header && a.people.length ? a : null;
  }

  var TX = {
    en: { pick: 'Which tab do you want?', names: function (n) { return n + (n === 1 ? ' name' : ' names'); }, cancel: 'Cancel' },
    tl: { pick: 'Aling tab ang gusto mo?', names: function (n) { return n + ' na pangalan'; }, cancel: 'Kanselahin' }
  };
  function lang() { return /^(tl|fil)/i.test(document.documentElement.lang || '') ? 'tl' : 'en'; }

  /* when the file has several tabs (one per event), let the person pick one */
  function pick(list) {
    if (list.length === 1) return Promise.resolve(list[0]);
    var L = TX[lang()];
    return new Promise(function (done) {
      var bg = document.createElement('div');
      bg.setAttribute('role', 'dialog'); bg.setAttribute('aria-modal', 'true');
      bg.style.cssText = 'position:fixed;inset:0;z-index:9999;background:rgba(20,16,8,.55);display:grid;place-items:center;padding:16px;font:16px/1.4 Outfit,system-ui,sans-serif';
      var box = document.createElement('div');
      box.style.cssText = 'background:#fffcf4;color:#2b2414;border-radius:16px;padding:20px;max-width:420px;width:100%;box-shadow:0 20px 50px rgba(0,0,0,.35)';
      var h = document.createElement('p'); h.textContent = L.pick; h.style.cssText = 'margin:0 0 12px;font-weight:700;font-size:18px';
      box.appendChild(h);
      function close(v) { bg.remove(); done(v); }
      list.forEach(function (it) {
        var b = document.createElement('button'); b.type = 'button';
        b.style.cssText = 'display:flex;justify-content:space-between;gap:12px;width:100%;margin:0 0 8px;padding:12px 14px;min-height:48px;border:1px solid #e3c786;border-radius:10px;background:#fff;color:#2b2414;font:inherit;cursor:pointer;text-align:left';
        var a = document.createElement('b'); a.textContent = it.name;
        var c = document.createElement('span'); c.textContent = L.names(it.data.people.length); c.style.color = '#6f6450';
        b.appendChild(a); b.appendChild(c); b.onclick = function () { close(it); };
        box.appendChild(b);
      });
      var x = document.createElement('button'); x.type = 'button'; x.textContent = L.cancel;
      x.style.cssText = 'margin-top:4px;padding:10px 14px;min-height:44px;border:0;background:none;color:#8a6516;font:inherit;font-weight:600;cursor:pointer';
      x.onclick = function () { close(null); };
      box.appendChild(x); bg.appendChild(box);
      bg.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(null); });
      bg.addEventListener('click', function (e) { if (e.target === bg) close(null); });
      document.body.appendChild(bg); box.querySelector('button').focus();
    });
  }

  /* file -> { name, data: analyze(...) } or null if cancelled. Throws if it cannot be read. */
  function fromFile(f) {
    var p;
    if (/\.(xlsx|xls|ods)$/i.test(f.name)) {
      p = loadXLSX().then(function () { return f.arrayBuffer(); }).then(function (buf) {
        var wb = window.XLSX.read(buf);
        return wb.SheetNames.map(function (n) {
          return { name: n, rows: window.XLSX.utils.sheet_to_json(wb.Sheets[n], { header: 1, defval: '', raw: false }) };
        });
      });
    } else {
      p = f.text().then(function (t) { return [{ name: f.name.replace(/\.\w+$/, ''), rows: parseCSV(t) }]; });
    }
    return p.then(function (sheets) {
      var list = sheets.map(function (s) { return { name: s.name, data: analyze(s.rows) }; });
      var good = list.filter(function (s) { return s.data.header && s.data.people.length; });
      if (good.length) return pick(good);
      var any = list.filter(function (s) { return s.data.rows.length; });
      return any.length ? any[0] : { name: f.name, data: { header: false, rows: [], people: [], hasClass: false, classes: [] } };
    });
  }

  /* "Name | Class" lines, the format the ID Maker and Certificate Maker already use */
  function toLines(data, withClass) {
    return data.people.map(function (p) { return withClass !== false && p.cls ? p.name + ' | ' + p.cls : p.name; }).join('\n');
  }

  return { analyze: analyze, fromPaste: fromPaste, fromFile: fromFile, parseCSV: parseCSV, toLines: toLines, loadXLSX: loadXLSX };
})();
