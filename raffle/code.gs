/**
 * @OnlyCurrentDoc
 * Raffle QR Sign-up · Made by Dunong · https://agapay.dunong.org/raffle/
 * Paste all of this in Extensions > Apps Script of your Google Sheet,
 * then Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone).
 * Each raffle gets its own tab. Names go straight into this sheet only.
 * The same name can join a raffle only once (capital letters, accents, dots and extra spaces are ignored).
 */
var VERSION = 1;

function doGet(e) {
  var p = (e && e.parameter) || {};
  try {
    if (p.a === 'join') return json_(join_(p));
    if (p.a === 'list') return json_(list_(p));
    if (p.a === 'state') return json_(state_(p));
    var out = { ok: true, app: 'dunong-raffle', v: VERSION, sheet: SpreadsheetApp.getActiveSpreadsheet().getName() };
    if (p.ev) out.open = isOpen_(p.ev);
    return json_(out);
  } catch (err) {
    return json_({ ok: false, error: String((err && err.message) || err) });
  }
}

function doPost(e) {
  var p = {};
  try { p = JSON.parse(e.postData.contents); } catch (err) {}
  return doGet({ parameter: p });
}

/* One person joins. Refuses a name that is already in this raffle. */
function join_(p) {
  var ev = ev_(p.ev);
  var name = clean_(p.name, 80).replace(/\s+/g, ' ');
  var grp = clean_(p.grp, 20).replace(/[^\w-]/g, '');
  var dev = clean_(p.dev, 40).replace(/[^\w-]/g, '');
  if (!ev) return { ok: false, error: 'no-event' };
  if (norm_(name).length < 2) return { ok: false, error: 'no-name' };
  if (!isOpen_(ev)) return { ok: false, error: 'closed' };
  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var sh = tab_(ev, true), n = sh.getLastRow() - 1, key = norm_(name), fromPhone = 0;
    if (n > 0) {
      var rows = sh.getRange(2, 1, n, 5).getValues();
      for (var i = 0; i < rows.length; i++) {
        if (norm_(rows[i][2]) === key) return { ok: true, dup: true, no: rows[i][0], name: String(rows[i][2]), grp: String(rows[i][3]) };
        if (dev && String(rows[i][4]) === dev) fromPhone++;
      }
    }
    if (dev && fromPhone >= 10) return { ok: false, error: 'too-many' };
    var no = n + 1;
    sh.appendRow([no, new Date(), safe_(name), grp, dev]);
    return { ok: true, no: no, name: name, grp: grp };
  } finally {
    lock.releaseLock();
  }
}

/* The raffle page reads new names. Only the device that started the list (its key) can read it. */
function list_(p) {
  if (!auth_(p)) return { ok: false, error: 'key' };
  var sh = tab_(ev_(p.ev), false), after = Number(p.after) || 0, out = [], total = 0;
  if (sh) {
    total = Math.max(0, sh.getLastRow() - 1);
    if (total > 0) sh.getRange(2, 1, total, 4).getValues().forEach(function (r) {
      if (Number(r[0]) > after) out.push([Number(r[0]), String(r[2]), String(r[3])]);
    });
  }
  return { ok: true, rows: out, total: total, open: isOpen_(p.ev) };
}

/* Open or close the sign-up. */
function state_(p) {
  if (!auth_(p)) return { ok: false, error: 'key' };
  var ev = ev_(p.ev), pr = PropertiesService.getScriptProperties();
  if (String(p.open) === '0') pr.setProperty('closed_' + ev, '1'); else pr.deleteProperty('closed_' + ev);
  return { ok: true, open: isOpen_(ev) };
}

function auth_(p) {
  var ev = ev_(p.ev), k = clean_(p.k, 64);
  if (!ev || k.length < 12) return false;
  var pr = PropertiesService.getScriptProperties(), cur = pr.getProperty('key_' + ev);
  if (!cur) { pr.setProperty('key_' + ev, k); return true; }
  return cur === k;
}
function isOpen_(ev) { return PropertiesService.getScriptProperties().getProperty('closed_' + ev_(ev)) !== '1'; }
function tab_(ev, make) {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), name = ('Raffle ' + ev).slice(0, 90), sh = ss.getSheetByName(name);
  if (!sh && make) {
    sh = ss.insertSheet(name);
    sh.getRange(1, 1, 1, 5).setValues([['No.', 'Date and time', 'Name', 'Group', 'Phone']]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}
function ev_(s) { return clean_(s, 60).replace(/[^\w-]/g, ''); }
function norm_(s) {
  return String(s == null ? '' : s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}
function clean_(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u001f]/g, '').trim().slice(0, max);
}
// Keeps names as plain text: no formulas.
function safe_(v) { return /^[=+\-@]/.test(v) ? "'" + v : v; }
function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
