"""Takda: a schedule printed to PDF opens back exactly (roles, names, dates, times, events, title), several designs and
two churches/activities. Also a hand-made table PDF (like Word or Google Sheets). Run: python3 -m http.server 8811 (repo root), then this."""
import json, os, tempfile
from playwright.sync_api import sync_playwright
B = 'http://localhost:8811'; FAILS = []; ERRS = []
def ok(n, c, i=''):
    print(('PASS ' if c else 'FAIL ') + n + ('' if c else ' :: ' + str(i)[:500]))
    if not c: FAILS.append(n)
SNAP = """(()=>{const out=[];for(const s of Takda.data.scheds){for(const r of [...s.rows].sort((a,b)=>a.date<b.date?-1:1)){
  if(r.text){out.push([s.name,r.date,r.time||'','T:'+r.label]);continue}
  out.push([s.name,r.date,r.time||'',s.cols.map(c=>c.name+'='+(r.cells[c.id]||[]).filter(e=>e&&e.n).map(e=>e.n).join('+')).join('|')])}}return out})()"""
TMP = tempfile.mkdtemp()
with sync_playwright() as p:
    br = p.chromium.launch(); c = br.new_context(viewport={'width': 1280, 'height': 900}); P = c.new_page()
    P.on('pageerror', lambda e: ERRS.append(str(e))); P.on('dialog', lambda d: d.accept())
    P.goto(B + '/scheduler/'); P.wait_for_timeout(500); P.click('#smp2'); P.wait_for_timeout(400)
    # make it like a real one: a title, a text event, a second church, two names in one box
    P.evaluate("""(()=>{const D=Takda.data;D.set.title='Born in Zion Community Church - Main';const s=D.scheds[0];const rs=s.rows.filter(r=>!r.text);
      rs[2].text=true;rs[2].label='💕 Project L.O.V.E. (Let\\'s Open Venues for Everyone) 💕';rs[2].time='5:00 PM';
      const c=s.cols[s.cols.length-1];c.n=2;rs[0].cells[c.id]=[{n:'Elaine B.',h:'h'},{n:'Ellaine J.',h:'h'}];Takda.save&&Takda.save()})()""")
    P.evaluate("localStorage.setItem(Takda.key||'freesched-v1',JSON.stringify(Takda.data))") if P.evaluate("!!Takda.key") else None
    P.reload(); P.wait_for_timeout(500)
    P.click('[data-v=share]'); P.fill('#tt', 'Born in Zion Community Church - Main'); P.locator('#tt').dispatch_event('change'); P.wait_for_timeout(200)
    before = P.evaluate(SNAP); title = P.evaluate('Takda.data.set.title'); bname = P.evaluate("document.getElementById('bkName').value")
    for design, keep in [(0, True), (0, False), (2, False), (5, False)]:
        P.click('[data-v=share]'); P.wait_for_timeout(300)
        tpl = P.locator('[data-tpl]')
        if tpl.count() > design: tpl.nth(design).click(); P.wait_for_timeout(200)
        if P.locator('#rg').count(): P.select_option('#rg', 'rAll')
        P.evaluate("window.print=()=>{}"); P.click('#pr')
        P.wait_for_timeout(600)
        has = P.locator('#printArea .tkd').count() == 1
        if keep: ok('Print carries the hidden copy', has and P.evaluate("getComputedStyle(document.querySelector('#printArea .tkd')).color") == 'rgba(0, 0, 0, 0)')
        else: P.evaluate("document.querySelectorAll('#printArea .tkd').forEach(e=>e.remove())")  # like an older PDF: read from the table itself
        P.emulate_media(media='print')
        f = os.path.join(TMP, 'Sunday schedule %d %d.pdf' % (design, keep)); P.pdf(path=f, landscape=True, print_background=True); P.emulate_media(media='screen')
        cq = br.new_context(viewport={'width': 1280, 'height': 900}); Q = cq.new_page(); Q.on('pageerror', lambda e: ERRS.append(str(e))); Q.on('dialog', lambda d: d.accept())
        Q.goto(B + '/scheduler/'); Q.wait_for_timeout(300)
        Q.set_input_files('#bkFile', f); Q.wait_for_function("document.querySelector('.toast')&&/Opened|No schedule|could not/.test(document.querySelector('.toast').textContent)", timeout=30000)
        after = Q.evaluate(SNAP)
        ok('Design %d (%s): PDF opens with every date, time, role and name exactly' % (design, 'copy' if keep else 'table'), after == before, [x for x in after if x not in before][:3] or [x for x in before if x not in after][:3])
        ok('Design %d (%s): church title kept' % (design, 'copy' if keep else 'table'), (Q.evaluate('Takda.data.set.title') == title) if keep else (''.join(filter(str.isalnum, Q.evaluate('Takda.data.set.title'))) == ''.join(filter(str.isalnum, title))), Q.evaluate('Takda.data.set.title'))
        ok('Design %d (%s): schedule name kept' % (design, 'copy' if keep else 'table'), Q.evaluate("document.getElementById('bkName').value").startswith(bname), Q.evaluate("document.getElementById('bkName').value"))
        if not keep: ok('Design %d (%s): names are kept as they are (pinned)' % (design, 'copy' if keep else 'table'), Q.evaluate("Takda.data.scheds.every(s=>s.rows.every(r=>Object.values(r.cells).every(a=>a.every(e=>!e||!e.n||e.h==='h'))))"))
        sh = Q.evaluate(SNAP); Q.click('[data-v=sched]')
        if Q.locator('button', has_text='Shuffle').count(): Q.locator('button', has_text='Shuffle').first.click(); Q.wait_for_timeout(400)
        aft = Q.evaluate(SNAP)
        same = all(all(x in b[3].split('|')[k] for k, x in enumerate(a[3].split('|')) if '=' in x and x.split('=')[1] and a[3][:2] != 'T:') if not a[3].startswith('T:') else a == b for a, b in zip(sh, aft))
        if not keep: ok('Design %d (%s): Shuffle does not change names from the PDF' % (design, 'copy' if keep else 'table'), same and len(sh) == len(aft), [(a, b) for a, b in zip(sh, aft) if a != b][:2])
        cq.close()
    # a hand-made table, like Word or Google Sheets
    H = c.new_page(); H.set_content("""<html><body style="font-family:Arial;font-size:12px"><p>BZ Outreach</p><h2>Youth Service</h2><table border=1 cellpadding=6 style="border-collapse:collapse">
      <tr><th>Date</th><th>Worship Leader</th><th>Keyboard</th><th>Bass</th></tr>
      <tr><td>Sat, Jan 9, 2027<br>4:00 PM</td><td>Mae</td><td>Josh</td><td>Paolo<br>Rica</td></tr>
      <tr><td>Sat, Jan 16, 2027<br>4:00 PM</td><td>Paolo</td><td></td><td>Mae</td></tr>
      <tr><td>Sat, Jan 23, 2027<br>4:00 PM</td><td colspan=3>Youth Camp</td></tr>
      <tr><td>Sat, Jan 30, 2027<br>4:00 PM</td><td>Rica</td><td>Josh</td><td>Ben</td></tr></table></body></html>""")
    hf = os.path.join(TMP, 'Youth.pdf'); H.pdf(path=hf); H.close()
    cq = br.new_context(viewport={'width': 1280, 'height': 900}); Q = cq.new_page(); Q.on('dialog', lambda d: d.accept()); Q.goto(B + '/scheduler/'); Q.wait_for_timeout(300)
    Q.set_input_files('#bkFile', hf); Q.wait_for_function("document.querySelector('.toast')&&/Opened|No schedule|could not/.test(document.querySelector('.toast').textContent)", timeout=30000)
    got = Q.evaluate(SNAP)
    want = [['Youth Service', '2027-01-09', '4:00 PM', 'Worship Leader=Mae|Keyboard=Josh|Bass=Paolo+Rica'], ['Youth Service', '2027-01-16', '4:00 PM', 'Worship Leader=Paolo|Keyboard=|Bass=Mae'],
            ['Youth Service', '2027-01-23', '4:00 PM', 'T:Youth Camp'], ['Youth Service', '2027-01-30', '4:00 PM', 'Worship Leader=Rica|Keyboard=Josh|Bass=Ben']]
    ok('Word/Sheets-style table PDF opens exactly', got == want, got)
    ok('...with its name line', Q.evaluate("document.getElementById('bkName').value") == 'BZ Outreach', Q.evaluate("document.getElementById('bkName').value"))
    # from 1. Names › Get names from a file: offered as a whole schedule
    Q.click('[data-v=people]'); n0 = Q.evaluate("JSON.parse(localStorage.getItem('takda-books')).length")
    Q.set_input_files('#imF', hf); Q.wait_for_timeout(2500)
    ok('Names › file: a schedule PDF is offered as a whole schedule', Q.evaluate("JSON.parse(localStorage.getItem('takda-books')).length") == n0 + 1)
    ok('No page errors', not ERRS, ERRS)
    br.close()
print('\nFAILED:', FAILS)
