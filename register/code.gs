/**
 * @OnlyCurrentDoc
 * Registration Form · Made by Dunong · https://lingkod.dunong.org/register/
 * Paste all of this in Extensions > Apps Script of your Google Sheet,
 * then Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone).
 * Each event gets its own tab. Answers go straight into this sheet only.
 * The Class column is for the workers: type each person's class or group there.
 */
var VERSION = 2;

function doGet(e) {
  var p = (e && e.parameter) || {};
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var out = { ok: true, app: 'dunong-register', v: VERSION, sheet: ss.getName() };
  if (p.event) {
    var sh = ss.getSheetByName(tabName_(p.event));
    out.count = sh ? Math.max(0, sh.getLastRow() - 1) : 0;
  }
  return json_(out);
}

function doPost(e) {
  var data;
  try { data = JSON.parse(e.postData.contents); } catch (err) { return json_({ ok: false, error: 'bad-data' }); }
  var fields = Array.isArray(data.fields) ? data.fields.slice(0, 40) : [];
  if (!fields.length) return json_({ ok: false, error: 'empty' });
  var id = String(data.id || '').replace(/[^\w-]/g, '').slice(0, 64);
  var cache = CacheService.getScriptCache();
  if (id) {
    var seen = cache.get('r_' + id);
    if (seen) return json_({ ok: true, no: Number(seen), again: true });
  }
  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var name = tabName_(data.event);
    var sh = ss.getSheetByName(name);
    if (!sh) {
      sh = ss.insertSheet(name);
      sh.getRange(1, 1, 1, 3).setValues([['No.', 'Date and time', 'Class']]).setFontWeight('bold');
      sh.setFrozenRows(1);
    }
    var width = Math.max(sh.getLastColumn(), 2);
    var headers = sh.getRange(1, 1, 1, width).getValues()[0].map(String);
    if (headers.indexOf('Class') < 0) {
      // tabs made by version 1: put Class right after Date and time
      sh.insertColumnAfter(2);
      sh.getRange(1, 3).setValue('Class').setFontWeight('bold');
      headers.splice(2, 0, 'Class');
    }
    var row = headers.map(function () { return ''; });
    fields.forEach(function (f) {
      var label = safe_(clean_(f && f.label, 100) || 'Answer');
      var i = headers.indexOf(label);
      if (i < 0) {
        headers.push(label); row.push('');
        i = headers.length - 1;
        sh.getRange(1, i + 1).setValue(label).setFontWeight('bold');
      }
      row[i] = safe_(clean_(f && f.value, 1000));
    });
    var no = sh.getLastRow();
    row[0] = no;
    row[1] = new Date();
    sh.appendRow(row);
    if (id) cache.put('r_' + id, String(no), 21600);
    return json_({ ok: true, no: no });
  } finally {
    lock.releaseLock();
  }
}

function tabName_(s) {
  return clean_(s, 90).replace(/[\[\]\*\?:\/\\]/g, ' ').replace(/\s+/g, ' ').trim() || 'Registrations';
}
function clean_(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').trim().slice(0, max);
}
// Keeps answers as plain text: no formulas, and leading zeros in phone numbers stay.
function safe_(v) {
  return /^[=+\-@]/.test(v) || /^0\d/.test(v) ? "'" + v : v;
}
function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
