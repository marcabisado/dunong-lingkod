"""Shot List Maker (/shots/) on phone-size screens: every screen, saving, escaping, limits, offline, tick size.

Run from the repo root:  python3 tools/tests/shots_e2e.py [folder for screenshots]
Starts its own server. Needs Playwright with Chromium."""
import functools, http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
R = []
def ok(name, cond, info=''):
    R.append(bool(cond)); print(('PASS ' if cond else 'FAIL ') + name + (f' :: {info}' if info != '' and not cond else ''))

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://localhost:{srv.server_address[1]}/shots/'
XSS = '<img src=x onerror="window.HACK=1">"\'&'

idx, sw = (open(os.path.join(ROOT, 'shots', f), encoding='utf-8').read() for f in ('index.html', 'sw.js'))
ver = re.search(r"VERSION='([^']+)'", sw).group(1)
ok('sw.js and index.html have the same version', re.findall(r'/shots/\w+\.js\?v=([^"]+)"', idx) == [ver] * 4)
words = ''.join(open(os.path.join(ROOT, 'shots', f), encoding='utf-8').read() for f in ('app.js', 'index.html', 'templates.js', 'store.js'))
ok('no "mga" before an English plural', set(re.findall(r'\bmga ([A-Za-z-]+s)\b', words, re.I)) <= {'speakers'}, re.findall(r'\bmga [A-Za-z-]+s\b', words, re.I))  # "speakers" = the rule's own example

with sync_playwright() as p:
    b = p.chromium.launch()
    def ctx(**k):
        c = b.new_context(**{**dict(viewport={'width': 360, 'height': 740}, is_mobile=True, has_touch=True), **k})
        # other sites (fonts, Dunong bar pictures) are not part of this test
        c.route(re.compile(r'^https://'), lambda r: r.abort()); return c
    c = ctx(); pg = c.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    E = pg.evaluate
    ev = lambda: E("ShotStore.list().then(l=>l[0])")
    wait = lambda: pg.wait_for_timeout(150)
    def snap(n):
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, n + '.png'))
    wide = []
    def fits(n):
        w = E("Math.max(document.documentElement.scrollWidth, ...[...document.querySelectorAll('#app *, dialog[open] *')].map(e=>e.getBoundingClientRect().right))")
        if w > 361: wide.append((n, w))

    pg.goto(URL); wait(); snap('1-home'); fits('home')
    ok('home: button, empty list, credit', pg.locator('text=Gumawa ng event').first.is_visible() and pg.locator('.empty').is_visible() and pg.locator('.made').is_visible())

    # every template can be created
    for t in E("ShotTemplates.TYPES.map(t=>t.id)"):
        pg.goto(URL + '#/new/' + t); wait(); pg.fill('#fName', 'T ' + t); pg.tap('#newf [type=submit]'); wait()
        e = ev(); ok(f'template {t}: created in full, reminder only for children\'s events',
            len(e['shots']) == E("t=>ShotTemplates.shots(t).length", t) and all(s['title'] and s['tip'] for s in e['shots'])
            and pg.locator('.kids').count() == (t in ('vbs', 'dedication', 'outreach')))
    E("localStorage.clear()")

    # create by hand
    pg.goto(URL); pg.reload(); wait(); pg.tap('text=Gumawa ng event'); wait(); snap('2-new'); fits('new')
    pg.tap('#newf [type=submit]'); ok('create: type is required', pg.locator('#typeErr').inner_text() != '')
    pg.tap('.types label:has-text("VBS")'); pg.tap('#newf [type=submit]'); ok('create: name is required', pg.locator('#nameErr').inner_text() != '')
    pg.fill('#fName', XSS); pg.fill('#fChurch', XSS); pg.fill('#fDate', '2027-04-12'); pg.tap('#newf [type=submit]'); wait(); snap('3-edit'); fits('edit')
    ok('create opens the edit list', '/edit' in pg.url and pg.locator('.edl li').count() == 23)
    ok('IDs are long random strings', re.search(r'#/e/(\w{22})/edit', pg.url))

    # edit
    pg.tap('[data-act=add] >> nth=0'); wait(); pg.tap('dialog [type=submit]'); ok('add: title is required', pg.locator('dialog .err').inner_text() != '')
    pg.fill('#dTitle', XSS); pg.fill('#dTip', XSS); pg.fill('#dWho', XSS); pg.select_option('#dSeg', 'new'); pg.fill('#dSegN', XSS); pg.tap('.checks label >> nth=3'); snap('4-shot'); fits('shot dialog')
    pg.tap('dialog [type=submit]'); wait(); s = ev()['shots'][-1]
    ok('add: saved with its own segment, tag, assignee', s['title'] == XSS and s['segment'] == XSS and s['tags'] == ['tarp'] and s['assignee'].startswith('<img')); fits('edit with long words')
    pg.locator('.rowmain').first.tap(); wait(); pg.fill('#dTitle', 'Bagong pangalan'); pg.fill('#dWho', 'Ana'); pg.tap('dialog label:has-text("Nice-to-have")'); pg.tap('dialog [type=submit]'); wait()
    s = ev()['shots'][0]; ok('edit: rename, assign, priority', (s['title'], s['assignee'], s['priority']) == ('Bagong pangalan', 'Ana', 'nice'))
    a = [x['id'] for x in ev()['shots']]; pg.locator('[data-act=down]').first.tap(); wait(); z = [x['id'] for x in ev()['shots']]
    ok('reorder: moves one place', z[:2] == a[1::-1] and z[2:] == a[2:])
    pg.locator('[data-act=up]:not([disabled])').first.tap(); wait(); ok('reorder: back again', [x['id'] for x in ev()['shots']] == a)
    pg.locator('.rowmain').nth(1).tap(); wait(); pg.tap('#dDel'); wait(); n = len(ev()['shots']); pg.tap('#toast button'); wait()
    ok('delete and undo keep the order', n == 23 and [x['id'] for x in ev()['shots']] == a, n)

    # checklist
    pg.tap('.tabs a:has-text("Checklist")'); wait(); snap('5-check'); fits('checklist')
    sz = E("[...document.querySelectorAll('.tick')].map(e=>{const r=e.getBoundingClientRect();return [r.width,r.height]})")
    ok('tick targets at least 72px high and 250px wide', min(h for w, h in sz) >= 72 and min(w for w, h in sz) >= 250, sz[:3])
    small = E("[...document.querySelectorAll('#app button,#app select,.tabs a')].filter(e=>e.getBoundingClientRect().height<44||e.getBoundingClientRect().width<44).length")
    ok('every control is at least 44px', small == 0, small)
    pg.tap('[data-act=kidsok]'); wait(); ok('reminder can be closed', pg.locator('.kids').count() == 0)
    must = pg.locator('.ticks li:has(.must) .tick'); before = pg.locator('.prog').inner_text()
    must.nth(0).tap(); must.nth(1).tap(); wait()
    ok('ticks saved and counted', sum(x['status'] == 'done' for x in ev()['shots']) == 2 and pg.locator('.prog').inner_text() != before and pg.locator('[role=progressbar]').get_attribute('aria-valuenow') == '2')
    must.nth(1).tap(); wait(); ok('tap again removes the tick', sum(x['status'] == 'done' for x in ev()['shots']) == 1)
    pg.tap('[data-act=left]'); wait(); r = pg.locator('.ticks li').count(); pg.locator('.tick').nth(0).tap(); wait()
    ok('Kulang pa: hides done, and the row stays in place when ticked', r == len(ev()['shots']) - 1 and pg.locator('.ticks li').count() == r)
    pg.tap('[data-act=left]'); wait(); pg.select_option('[data-f=who]', '=Ana'); wait(); ok('filter by person', pg.locator('.ticks li').count() == 1)
    pg.select_option('[data-f=who]', '=' + ev()['shots'][-1]['assignee']); wait(); ok('filter by a person with symbols in the name', pg.locator('.ticks li').count() == 1)
    pg.select_option('[data-f=who]', ''); wait(); pg.select_option('[data-f=tag]', 'tarp'); wait()
    ok('filter by use', pg.locator('.ticks li').count() == sum('tarp' in x['tags'] for x in ev()['shots']) > 0); pg.select_option('[data-f=tag]', ''); wait()
    E("scrollTo(0,1500)"); wait(); ok('progress bar stays on screen', abs(E("document.querySelector('.prog').getBoundingClientRect().top")) < 1); snap('6-scrolled')
    pg.reload(); wait(); ok('ticks are still there after reload', pg.locator('.ticks li.done').count() == 2)

    # record
    pg.tap('.tabs a:has-text("Record")'); wait()
    for bad in ('http://x.com/a', 'javascript:alert(1)', 'drive.google.com/x', 'https://', 'https://a b.com'):
        pg.fill('#fAlbum', bad); pg.tap('#albumf button'); wait(); ok('album link refused: ' + bad, ev()['album'] == '' and pg.locator('#albumErr').inner_text() != '')
    good = 'https://drive.google.com/drive/folders/abc?usp=sharing&x="><b>'
    pg.fill('#fAlbum', good); pg.tap('#albumf button'); wait(); L = pg.locator('.albumlink a')
    ok('album link: plain text, new tab', L.inner_text() == good and L.get_attribute('target') == '_blank' and 'noopener' in L.get_attribute('rel'))
    pg.locator('.more').first.tap(); wait(); pg.fill('#dLink', 'javascript:alert(1)'); pg.tap('dialog [type=submit]'); wait()
    ok('shot link: https:// only', pg.locator('dialog .err').inner_text() != '' and ev()['shots'][0]['link'] == '')
    pg.fill('#dLink', 'https://fb.com/p/1'); pg.fill('#dBy', XSS); pg.fill('#dNote', XSS); snap('7-info'); fits('info dialog'); pg.tap('dialog [type=submit]'); wait()
    ok('shot link, note and name saved', ev()['shots'][0]['link'] == 'https://fb.com/p/1' and ev()['shots'][0]['note'] == XSS)
    pg.tap('[data-act=close]'); wait(); m = sum(x['status'] == 'missed' for x in ev()['shots']); ok('close event: the rest become Hindi nakuha', m > 0 and not any(x['status'] == 'pending' for x in ev()['shots']))
    snap('8-record'); fits('record'); pg.tap('#toast button'); wait(); ok('and undo', not any(x['status'] == 'missed' for x in ev()['shots']))
    pg.select_option('[data-f=rec]', 'tarp'); wait(); ok('record filter by use', pg.locator('.recs li').count() == sum('tarp' in x['tags'] for x in ev()['shots'])); pg.select_option('[data-f=rec]', ''); wait()
    pg.emulate_media(media='print'); ok('print: list without buttons', pg.locator('.recs li').first.is_visible() and not any(pg.locator(q).first.is_visible() for q in ('.more', '.tabs', '.acts', '.album', '.credit')))
    pdf = pg.pdf(path=os.path.join(SHOTS, 'record.pdf') if SHOTS else None); ok('PDF is made', len(pdf) > 5000); pg.emulate_media(media='screen')

    # duplicate, home, delete
    old = ev(); pg.tap('text=Duplicate para sa susunod na taon'); wait(); pg.fill('#fDate', '2028-04-10'); pg.tap('#newf [type=submit]'); wait(); d = ev()
    ok('duplicate: same list, fresh ticks', d['id'] != old['id'] and [s['title'] for s in d['shots']] == [s['title'] for s in old['shots']] and all(s['status'] == 'pending' and not s['link'] and not s['note'] and not s['capturedBy'] for s in d['shots']) and d['album'] == '')
    ok('duplicate: the old event did not change', E("id=>ShotStore.get(id)", old['id'])['shots'] == old['shots'])
    pg.goto(URL + '#/'); wait(); ok('Mga event ko lists both', pg.locator('.evs li').count() == 2); snap('9-home2'); fits('home with events')
    pg.goto(URL + '#/e/' + d['id'] + '/edit'); wait(); pg.tap('[data-act=delev]'); wait(); pg.tap('dialog [type=submit]'); wait(); pg.goto(URL + '#/'); wait()
    ok('delete event', pg.locator('.evs li').count() == 1)
    pg.goto(URL + '#/e/walangganito'); wait(); ok('unknown event: clear message', 'Wala rito' in pg.locator('#app').inner_text())

    # limits and damaged data
    q = E("""async()=>{const id=(await ShotStore.list())[0].id,L='x'.repeat(900);let e=await ShotStore.addShot(id,{title:L,note:L});const s=e.shots[e.shots.length-1];
      let code='';try{for(let i=0;i<400;i++)await ShotStore.addShot(id,{title:'n'+i})}catch(x){code=x.code}e=await ShotStore.get(id);return [s.title.length,s.note.length,e.shots.length,code]}""")
    ok('limits: 200 title, 500 note, 300 shots', q == [200, 500, 300, 'full'], q)
    pg.goto(URL + '#/e/' + old['id']); pg.reload(); wait(); t = E("""async()=>{const b=document.querySelector('.tick'),t=performance.now();b.click();while(!document.querySelector('.ticks li').classList.contains('done')&&performance.now()-t<3000)await new Promise(r=>setTimeout(r,1));return performance.now()-t}""")
    ok('300 shots: a tick shows in under 100 ms', t < 100, t)
    E("""id=>{const k='shots-e-'+id,e=JSON.parse(localStorage[k]);e.album='javascript:alert(1)';e.shots[0].link='javascript:1';e.shots[0].status='"><b>';e.shots[0].id='"><b>';localStorage[k]=JSON.stringify(e);localStorage['shots-e-bad']='{oops';localStorage['shots-index']=JSON.stringify([id,'bad'])}""", old['id'])
    pg.goto(URL + '#/e/' + old['id'] + '/record'); pg.reload(); wait(); ok('damaged data is cleaned when read', pg.locator('.recs li').count() == 300 and E("document.querySelectorAll('a[href^=\"javascript\" i]').length") == 0)
    E("void(Storage.prototype.setItem=()=>{throw new Error('full')})"); pg.goto(URL + '#/e/' + old['id']); wait(); n = pg.locator('.ticks li.done').count(); pg.locator('.tick').nth(1).tap(); wait()
    ok('storage full: says so, and shows no false tick', 'Hindi na-save' in pg.locator('#toast').inner_text() and pg.locator('.ticks li.done').count() == n)

    ok('typed HTML never ran', E("window.HACK") is None and pg.locator('#app img').count() == 0)
    ok('nothing wider than a 360px screen', not wide, wide)
    ok('no page errors', not errs, errs)

    # two tabs
    c.close(); c = ctx(); pg = c.new_page(); pg.goto(URL + '#/new/blank'); pg.wait_for_timeout(200); pg.fill('#fName', 'Dalawang tab'); pg.tap('#newf [type=submit]'); pg.wait_for_timeout(200)
    i = re.search(r'#/e/(\w+)', pg.url).group(1); two = c.new_page()
    for x in (pg, two): x.goto(URL + '#/e/' + i); x.wait_for_timeout(200)
    pg.locator('.tick').nth(0).tap(); two.wait_for_timeout(200); two.locator('.tick').nth(1).tap(); pg.wait_for_timeout(300)
    ok('two tabs: both ticks kept and shown', pg.locator('li.done').count() == 2 and two.locator('li.done').count() == 2)
    # offline
    two.close(); pg.evaluate("navigator.serviceWorker.ready.then(()=>1)"); pg.reload(); pg.wait_for_timeout(300); c.set_offline(True); pg.reload(); pg.wait_for_timeout(400)
    pg.locator('.tick').nth(2).tap(); pg.wait_for_timeout(200); pg.reload(); pg.wait_for_timeout(400)
    ok('airplane mode: page opens and ticks are kept', pg.locator('li.done').count() == 3); c.close()

    # dark mode and contrast, Messenger notice
    for sch in ('dark', 'light'):
        c = ctx(color_scheme=sch); pg = c.new_page(); pg.goto(URL + '#/new/vbs'); pg.wait_for_timeout(200); pg.fill('#fName', 'VBS 2027: Bayani ng Pananampalataya'); pg.fill('#fChurch', 'Grace Bible Church'); pg.tap('#newf [type=submit]'); pg.wait_for_timeout(200)
        pg.tap('.tabs a:has-text("Checklist")'); pg.wait_for_timeout(200); pg.locator('.tick').nth(1).tap(); pg.wait_for_timeout(400)
        low = pg.evaluate("""()=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m.length>3&&m[3]===0?null:m.slice(0,3)},L=c=>{const a=c.map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4});return .2126*a[0]+.7152*a[1]+.0722*a[2]};
          const bg=e=>{for(;e;e=e.parentElement){const c=P(getComputedStyle(e).backgroundColor);if(c)return c}return [255,255,255]};const out=[];
          for(const e of document.querySelectorAll('#app *')){if(![...e.childNodes].some(n=>n.nodeType===3&&n.data.trim()))continue;const a=L(P(getComputedStyle(e).color)),b=L(bg(e)),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(r<4.5)out.push([e.className||e.tagName,r.toFixed(2)])}return out.slice(0,5)}""")
        ok(f'{sch}: all checklist text has at least 4.5:1 contrast', not low, low)
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, f'10-{sch}.png'))
        c.close()
    c = ctx(user_agent='Mozilla/5.0 (Linux; Android 11) Chrome/120 Mobile [FBAN/Messenger;]'); pg = c.new_page(); pg.goto(URL); pg.wait_for_timeout(200)
    ok('inside Messenger: open-in-browser notice', pg.locator('#iab').is_visible()); c.close()

    # home page card, both languages
    c = ctx(); pg = c.new_page(); pg.goto(URL.replace('/shots/', '/')); pg.wait_for_timeout(300); card = pg.locator('a.tool[href="/shots/"]')
    tl = card.inner_text(); pg.locator('[data-ag-lang=en]').first.tap(); en = card.inner_text(); ok('home page card in Tagalog and English', 'Buksan ang Shot List Maker' in tl and 'Open the Shot List Maker' in en)
    card.scroll_into_view_if_needed(); 
    if SHOTS: card.screenshot(path=os.path.join(SHOTS, '11-card.png'))
    card.tap(); pg.wait_for_timeout(300); ok('card opens the tool', pg.url.split('#')[0].endswith('/shots/'))
    b.close()
srv.shutdown()
print(f'{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
