/* Takda: read roles (headings) and names out of a Word file, a PDF or a picture.
   Made by Dunong (https://dunong.org). Free to use and copy; keep the "Made by Dunong" credit.
   Everything is read on the device. Nothing is uploaded.
   A source becomes "rows": each row is a list of cells {x0,x1,text}; a row may carry head:true (a heading paragraph).
   extract(rows) returns [{role, names[]}]. */
(function (root) {
  const MONTH = '(?:january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec|enero|pebrero|marso|abril|mayo|hunyo|hulyo|agosto|setyembre|oktubre|nobyembre|disyembre|dis)';
  const MONTHONLY = '(?:january|february|march|july|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec|enero|pebrero|marso|hunyo|hulyo|agosto|setyembre|oktubre|nobyembre|disyembre)';
  const DAY = '(?:sunday|monday|tuesday|wednesday|thursday|friday|saturday|sun|mon|tue|tues|wed|thu|thur|thurs|fri|sat|linggo|lunes|martes|miyerkules|huwebes|biyernes|sabado)';
  const DATEY = new RegExp('\\b' + MONTH + '\\.?\\s*\\d|\\d\\s*' + MONTH + '\\b|^' + MONTHONLY + '\\.?$|^' + DAY + '\\.?$|\\b' + DAY + '\\.?,?\\s+(?:' + MONTH + '\\b|\\d)|\\d{1,2}[\\/\\-.]\\d{1,2}|\\d{1,2}:\\d{2}|\\b(?:19|20)\\d{2}\\b|^\\d+(?:st|nd|rd|th)?$|\\d(?:st|nd|rd|th)\\b|\\b\\d{1,2}\\s*(?:am|pm)\\b', 'i');
  const PERSON = /^(bro|sis|ptr|ptra|ps|pastor|pastora|rev|dr|ate|kuya|elder|deacon|dcn|mr|mrs|ms)\.?\s+\S/i;
  const SKIPH = /^(date|dates|petsa|day|araw|week|wk|time|oras|event|events|activity|theme|topic|title|sermon|message|text|scripture|verse|remarks?|notes?|no\.?|#|month|buwan|schedule|venue|place|lugar|service)s?$/i;
  const ROLE = /speaker|preach|pastor|worship|leader|emcee|\bmc\b|host|singer|vocal|back.?up|choir|keyboard|keys|piano|organ|guitar|bass|drum|beat ?box|cajon|usher|greeter|welcome|media|sound|audio|projector|slides|prayer|offering|tithes|reader|teacher|sunday school|kids|children|youth|tech|camera|live ?stream|musician|instrument|opening|closing|exhort|announce|tagapag|mang-?aawit|manunugtog|tagapanguna|lider/i;
  const EVENT = /party|anniversary|outing|retreat|\bcamp\b|fellowship|conference|seminar|no service|walang service|christmas|pasko|easter|holy week|holiday|celebration|concert|baptism|bautismo|thanksgiving|new year|bagong taon|vbs|crusade|mission trip|general assembly|prayer meeting|communion/i;
  const NOTNAME = /^(tba|tbd|n\/?a|none|wala|vacant|open|-+|—+|x+|\?+|same|ditto|all|lahat|everyone|team|none yet)$/i;
  const clean = s => String(s || '').replace(/[​﻿]/g, '').replace(/\s+/g, ' ').trim();
  const norm = s => clean(s).toLowerCase();
  const words = s => clean(s).split(' ').filter(Boolean).length;
  function tidy(s) {
    s = clean(s).replace(/^[\s•·▪■□○●◦*\-–—>]+/, '').replace(/^\(?\d{1,2}[.)]\s+/, '').replace(/[\s:;,\-–—|]+$/, '').trim();
    if (s.length > 2 && s === s.toUpperCase() && /[A-Z]/.test(s)) s = s.toLowerCase().replace(/(^|[\s.\-(/])([a-zñ])/g, (m, a, b) => a + b.toUpperCase());
    return s;
  }
  function isName(s) {
    if (s.length < 2 || s.length > 40 || !/[A-Za-zÑñ]/.test(s)) return false;
    if (DATEY.test(s) || SKIPH.test(s) || NOTNAME.test(s) || EVENT.test(s)) return false;
    if (words(s) > 5 || (s.match(/\d/g) || []).length > 2) return false;
    return true;
  }
  function splitNames(text) {
    return String(text || '').split(/\n|,|;|\/|&|\+|\s+and\s+|\s+at\s+|\s{3,}|\t/i).map(tidy).filter(isName);
  }
  function roleName(s) {
    s = tidy(String(s || '').replace(/\(.*?\)/g, ' ').replace(/[:：]\s*$/, ''));
    if (!s) return '';
    return s.charAt(0).toUpperCase() + s.slice(1);
  }
  const headish = s => { s = clean(s).replace(/[:：]$/, ''); return s && words(s) <= 4 && s.length <= 32 && !PERSON.test(s) && (ROLE.test(s) || SKIPH.test(s)); };
  const skipCol = h => { h = clean(h).replace(/[:：]$/, ''); return !h || SKIPH.test(h) || DATEY.test(h) || /^(date|petsa|time|oras)\b/i.test(h); };

  function add(out, role, names) {
    role = roleName(role); if (!role || !names.length) return;
    const k = norm(role).replace(/s$/, '');
    let g = out.find(o => norm(o.role).replace(/s$/, '') === k);
    if (!g) { g = { role, names: [] }; out.push(g); }
    names.forEach(n => { if (!g.names.some(x => norm(x) === norm(n))) g.names.push(n); });
  }

  /* tables: a heading row, names under each heading */
  function grid(rows, out, loose) {
    let head = null, bounds = null, found = 0;
    const setHead = r => {
      head = r.cells.slice().sort((a, b) => a.x0 - b.x0);
      bounds = head.map((c, i) => i < head.length - 1 ? (c.x1 + head[i + 1].x0) / 2 : Infinity);
    };
    const colOf = c => { const m = (c.x0 + c.x1) / 2; for (let i = 0; i < bounds.length; i++) if (m < bounds[i]) return i; return bounds.length - 1; };
    for (const r of rows) {
      const cells = r.cells.filter(c => clean(c.text));
      if (!cells.length) continue;
      const keys = cells.filter(c => headish(c.text)).length;
      if (cells.length >= 2 && (keys >= 2 || (!head && keys >= 1) || r.first || (loose && !head && !cells.some(c => DATEY.test(clean(c.text)))))) { setHead({ cells }); continue; }
      if (!head) { if (cells.length >= 2 && !r.table) { /* no keyword heading yet: wait */ } continue; }
      for (const c of cells) {
        if (r.table && c.x1 - c.x0 > 110) continue; /* a merged cell: an event, not names */
        const lo = colOf({ x0: c.x0, x1: c.x0 }), hi = colOf({ x0: c.x1, x1: c.x1 });
        if (!r.table && hi - lo >= 2 && cells.length <= 2) continue; /* text across columns: an event */
        const i = colOf(c), h = head[i]; if (!h || skipCol(h.text)) continue;
        const names = splitNames(c.text); if (names.length) { add(out, h.text, names); found++; }
      }
    }
    return found;
  }

  /* lists: a heading line, then names under it; or "Speaker: Ana, Ben" */
  function lists(rows, out) {
    let cur = null;
    for (const r of rows) {
      for (const c of r.cells) {
        for (const raw of String(c.text || '').split('\n')) {
          const line = clean(raw); if (!line) continue;
          const m = line.match(/^([^:：]{2,32})[:：]\s*(.*)$/);
          if (m && !DATEY.test(m[1]) && words(m[1]) <= 4) {
            if (SKIPH.test(clean(m[1]))) { cur = null; continue; }
            cur = m[1]; if (m[2]) add(out, cur, splitNames(m[2])); continue;
          }
          const t = tidy(line);
          if ((r.head && words(t) <= 4 && !DATEY.test(t)) || (words(t) <= 3 && ROLE.test(t) && !PERSON.test(t) && t.length <= 28)) { cur = SKIPH.test(t) ? null : t; continue; }
          if (cur) add(out, cur, splitNames(line));
        }
      }
    }
  }

  function extract(rows) {
    const out = [];
    const n = grid(rows, out);
    const doc = rows.some(r => r.table || r.head);
    if (!n) lists(rows, out); else if (doc) lists(rows.filter(r => !r.table), out);
    if (!out.some(o => o.names.length)) grid(rows, out, true);
    return out.filter(o => o.names.length);
  }

  /* words with positions (PDF text or a read picture) -> rows of cells. item: {str,x,y,w,h} with y = top */
  function rowsFromItems(items) {
    const its = [];
    for (const it of items) {
      const s = String(it.str || ''); if (!s.trim()) continue;
      if (/^[|_\-—=~.\[\]]+$/.test(s.trim()) && s.trim().length !== 1 || /^[|\[\]]$/.test(s.trim())) { its.push({ bar: true, x: it.x, y: it.y, w: it.w, h: it.h, str: '' }); continue; }
      its.push({ str: s.replace(/[|]/g, ' ').trim(), x: it.x, y: it.y, w: it.w, h: Math.max(4, it.h) });
    }
    its.sort((a, b) => (a.y + a.h / 2) - (b.y + b.h / 2));
    const lines = [];
    for (const it of its) {
      const mid = it.y + it.h / 2; const L = lines[lines.length - 1];
      if (L && Math.abs(mid - L.mid) < 0.6 * Math.max(L.h, it.h)) { L.items.push(it); L.mid = (L.mid * (L.items.length - 1) + mid) / L.items.length; L.h = Math.max(L.h, it.h); }
      else lines.push({ mid, h: it.h, items: [it] });
    }
    return lines.map(L => {
      L.items.sort((a, b) => a.x - b.x); const cells = []; let c = null;
      for (const it of L.items) {
        if (it.bar) { c = null; continue; }
        if (c && it.x - c.x1 < 1.1 * L.h) { c.text += (it.x - c.x1 > 0.12 * it.h ? ' ' : '') + it.str; c.x1 = it.x + it.w; }
        else { c = { x0: it.x, x1: it.x + it.w, h: it.h, text: it.str }; cells.push(c); }
      }
      return { cells };
    }).filter(r => r.cells.length);
  }

  /* Word: tables become rows of cells, other paragraphs become one-cell rows */
  function rowsFromDocx(xml) {
    const W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main';
    const rows = [];
    const ptext = p => { let s = ''; const walk = n => { for (const c of n.childNodes) { if (c.nodeType !== 1) continue; const ln = c.localName; if (ln === 't') s += c.textContent; else if (ln === 'tab') s += '\t'; else if (ln === 'br' || ln === 'cr') s += '\n'; else if (ln !== 'pPr' && ln !== 'rPr') walk(c); } }; walk(p); return s; };
    const isHead = p => {
      const st = p.getElementsByTagNameNS(W, 'pStyle')[0]; const v = st ? (st.getAttributeNS(W, 'val') || st.getAttribute('w:val') || '') : '';
      if (/heading|title/i.test(v)) return true;
      const runs = [...p.getElementsByTagNameNS(W, 'r')].filter(r => r.textContent.trim());
      return runs.length > 0 && runs.every(r => { const b = r.getElementsByTagNameNS(W, 'b')[0]; return b && (b.getAttributeNS(W, 'val') || b.getAttribute('w:val')) !== '0' && (b.getAttributeNS(W, 'val') || b.getAttribute('w:val')) !== 'false'; });
    };
    const body = xml.getElementsByTagNameNS(W, 'body')[0]; if (!body) return rows;
    const kids = n => [...n.childNodes].filter(c => c.nodeType === 1);
    const doTable = t => {
      let first = true;
      for (const tr of kids(t).filter(c => c.localName === 'tr')) {
        let col = 0; const cells = [];
        for (const tc of kids(tr).filter(c => c.localName === 'tc')) {
          const gs = tc.getElementsByTagNameNS(W, 'gridSpan')[0]; const span = gs ? +(gs.getAttributeNS(W, 'val') || gs.getAttribute('w:val') || 1) : 1;
          const text = [...tc.getElementsByTagNameNS(W, 'p')].map(ptext).join('\n');
          cells.push({ x0: col * 100 + 1, x1: (col + span) * 100 - 1, text }); col += span;
        }
        const filled = cells.filter(c => clean(c.text));
        rows.push({ cells, table: true, first: first && filled.length >= 2 }); if (filled.length >= 2) first = false;
      }
    };
    const walk = n => { for (const c of kids(n)) { if (c.localName === 'tbl') doTable(c); else if (c.localName === 'p') { const t = ptext(c); if (t.trim()) rows.push({ cells: [{ x0: 0, x1: 1, text: t }], head: isHead(c) }); } else if (c.localName === 'sdt' || c.localName === 'sdtContent') walk(c); } };
    walk(body);
    return rows;
  }

  function rowsFromText(text) {
    return String(text || '').split(/\r?\n/).map(l => {
      const parts = l.includes('\t') ? l.split('\t') : [l];
      return { cells: parts.map((t, i) => ({ x0: i * 100 + 1, x1: i * 100 + 99, text: t })), table: parts.length > 1 };
    });
  }
  function rowsFromCsv(text) {
    const rows = []; let row = [], cur = '', q = false; text = String(text || '');
    for (let i = 0; i < text.length; i++) { const ch = text[i];
      if (q) { if (ch === '"') { if (text[i + 1] === '"') { cur += '"'; i++; } else q = false; } else cur += ch; }
      else if (ch === '"') q = true; else if (ch === ',') { row.push(cur); cur = ''; } else if (ch === '\n') { row.push(cur); rows.push(row); row = []; cur = ''; } else if (ch !== '\r') cur += ch; }
    row.push(cur); rows.push(row);
    return rows.map(r => ({ cells: r.map((t, i) => ({ x0: i * 100 + 1, x1: i * 100 + 99, text: t })), table: true }));
  }

  const api = { extract, rowsFromItems, rowsFromDocx, rowsFromText, rowsFromCsv, splitNames, isName };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.TakdaImport = api;
})(typeof window !== 'undefined' ? window : globalThis);
