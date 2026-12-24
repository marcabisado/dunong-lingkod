"""Shot List Maker team links: two or more phones on one event, against the real worker running on this computer.

Run from the repo root:  python3 tools/tests/shots_team_e2e.py [folder for screenshots]
Run one at a time (runs share wrangler's temp folder). Needs Playwright with Chromium, and wrangler (npx wrangler, or its path in WRANGLER)."""
import functools, http.server, json, os, re, shutil, signal, socket, subprocess, sys, tempfile, threading, time, urllib.error, urllib.request
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
R = []
def ok(name, cond, info=''):
    R.append(bool(cond)); print(('PASS ' if cond else 'FAIL ') + name + (f' :: {info}' if info != '' and not cond else ''), flush=True)
def port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://localhost:{srv.server_address[1]}/shots/'
P = port(); API = f'http://127.0.0.1:{P}'; tmp = tempfile.mkdtemp()
cmd = ([os.environ['WRANGLER']] if os.environ.get('WRANGLER') else ['npx', 'wrangler']) + ['dev', '--port', str(P), '--ip', '127.0.0.1', '--inspector-port', str(port()), '--persist-to', tmp, '--var', 'NEW_PER_DAY:12']
def start(*more):
    w = subprocess.Popen(cmd + list(more), cwd=os.path.join(ROOT, 'tools', 'shots-api'), stdout=open(os.path.join(tmp, 'log'), 'a'), stderr=subprocess.STDOUT, start_new_session=True, env={**os.environ, 'WRANGLER_SEND_METRICS': 'false', 'CI': '1'})
    for _ in range(120):
        try: urllib.request.urlopen(API, timeout=1); return w
        except Exception: time.sleep(.25)
    print(open(os.path.join(tmp, 'log')).read()[-2000:]); sys.exit('worker did not start')
def stop(w): os.killpg(w.pid, signal.SIGTERM); w.wait()
def http_(m, path, key='', body=None, **h):
    q = urllib.request.Request(API + path, method=m, data=json.dumps(body).encode() if body is not None else None, headers={**({'authorization': 'Bearer ' + key} if key else {}), 'content-type': 'application/json', **h})
    try: r = urllib.request.urlopen(q, timeout=10); return r.status, json.loads(r.read() or '{}')
    except urllib.error.HTTPError as e: return e.code, json.loads(e.read() or '{}')

w = start()
try:
  with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    def phone(**k):
        c = b.new_context(**{**dict(viewport={'width': 360, 'height': 740}, is_mobile=True, has_touch=True), **k})
        c.route(re.compile(r'^https://'), lambda r: r.abort()); c.add_init_script(f"window.SHOTS_API='{API}'")
        pg = c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); return c, pg
    def snap(pg, n):
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, n + '.png'))
    def until(pg, js, ms=5000, arg=None):
        t = time.time()
        try: pg.wait_for_function(js, arg=arg, timeout=ms, polling=20); return time.time() - t
        except Exception: return None
    LIVE = "document.querySelector('#net .on')"
    # evaluate in page: number of done rows on screen / in the server copy
    done = lambda n: f"document.querySelectorAll('.ticks li.done').length==={n}"

    # ---- the leader makes and shares an event
    ca, A = phone(); A.goto(URL + '#/new/vbs'); A.fill('#fName', 'VBS 2027'); A.fill('#fDate', '2027-04-12'); A.tap('#newf [type=submit]'); A.wait_for_selector('.edl')
    A.tap('text=Handa na: i-share sa team'); A.wait_for_selector('#sharef'); snap(A, 't1-share')
    stop(w); A.fill('#sName', 'Ana'); A.tap('#sharef button'); A.wait_for_function("document.querySelector('#shareErr').textContent", timeout=20000)
    ok('share without a server: clear message, event stays on the phone', 'server' in A.locator('#shareErr').inner_text() and A.evaluate("ShotStore.list().then(l=>l[0].shared===null&&l[0].shots.length===23)"))
    w = start(); A.tap('#sharef button'); A.wait_for_selector('.linkbox'); snap(A, 't2-links')
    team, view = A.locator('.linkbox').nth(0).inner_text(), A.locator('.linkbox').nth(1).inner_text()
    m = re.search(r'#/t/(\w+)/(\w+)$', team); ID, KEY = m.groups(); VKEY = re.search(r'#/v/\w+/(\w+)$', view).group(1)
    ok('keys: at least 22 characters, view key is not the team key', len(KEY) >= 22 and len(VKEY) >= 22 and KEY != VKEY and ID in view)
    msg = A.locator('.msgbox').inner_text(); ok('group chat message has the team link only', team in msg and VKEY not in msg and 'VBS 2027' in msg)
    A.goto(URL + '#/e/' + ID); ok('leader sees Live', until(A, LIVE) is not None)

    # ---- second phone
    cb, B = phone(); B.goto(team); B.wait_for_selector('#dMe'); snap(B, 't3-name')
    ok('team link: asks the first name once, key leaves the address bar', KEY not in B.url and B.url.endswith('#/e/' + ID))
    B.fill('#dMe', 'Ben'); B.tap('dialog [type=submit]'); ok('second phone is live', until(B, LIVE) is not None)
    B.goto(team); B.wait_for_selector('.ticks'); B.wait_for_timeout(200); ok('name is not asked again', B.locator('dialog[open]').count() == 0)
    until(B, LIVE)
    A.locator('.tick').nth(0).tap(); t = until(B, done(1)); ok('a tick on one phone shows on the other', t is not None and t < 2, t); print(f'     took {t:.2f} s' if t else '')
    ok('with the name of who took it', 'Ana' in B.locator('.ticks li').nth(0).inner_text())
    B.locator('.tick').nth(1).tap(); ok('and the other way', until(A, done(2)) is not None and 'Ben' in A.locator('.ticks li').nth(1).inner_text()); snap(A, 't4-live')
    B.locator('.tick').nth(0).tap(); ok('un-tick syncs', until(A, done(1)) is not None)

    # ---- a tick from someone else must not move the rows under your thumb
    H = "[...document.querySelectorAll('.ticks li')].map(e=>Math.round(e.getBoundingClientRect().height)).join()"
    h = B.evaluate(H); A.locator('.tick').nth(2).tap(); until(B, done(2)); h2 = B.evaluate(H); ok('rows keep their height when ticked', h == h2, [h, h2]); A.locator('.tick').nth(2).tap(); until(B, done(1))

    # ---- two people, one shot
    A.locator('.more').nth(3).tap(); A.wait_for_selector('#dNote'); B.locator('.more').nth(3).tap(); B.wait_for_selector('#dLink')
    A.fill('#dNote', 'note ni Ana'); B.fill('#dLink', 'https://fb.com/ben'); A.tap('dialog [type=submit]'); B.wait_for_timeout(400); B.tap('dialog [type=submit]'); B.wait_for_timeout(500)
    s = http_('GET', f'/api/e/{ID}', KEY)[1]['event']['shots'][3]; ok('two people edit one shot: both changes kept', s['note'] == 'note ni Ana' and s['link'] == 'https://fb.com/ben', s)
    A.wait_for_timeout(300)

    # ---- airplane mode
    before = http_('GET', f'/api/e/{ID}', KEY)[1]
    cb.set_offline(True); B.locator('.tick').nth(4).tap(); B.locator('.tick').nth(5).tap(); B.wait_for_timeout(300)
    ok('no signal: ticks show and are counted as waiting', B.evaluate(done(3)) and re.search(r'2 pagbabago', B.locator('#net').inner_text()), B.locator('#net').inner_text()); snap(B, 't5-offline')
    A.locator('.tick').nth(4).tap(); A.locator('.tick').nth(6).tap(); A.wait_for_timeout(500)
    B.reload(); ok('no signal: still there after closing and opening the page', until(B, done(3)) is not None)
    # adding a shot without signal
    B.goto(URL + '#/e/' + ID + '/edit'); B.locator('.addin').first.tap(); B.fill('#dTitle', 'Dagdag na walang signal'); B.tap('dialog [type=submit]'); B.wait_for_timeout(200); B.goto(URL + '#/e/' + ID); B.wait_for_selector('.ticks')
    cb.set_offline(False); t = until(A, done(4), 20000); ok('signal is back: ticks arrive by themselves', t is not None); print(f'     took {t:.2f} s' if t else '')
    ok('and the other phone\'s ticks come down', until(B, done(4), 8000) is not None); B.wait_for_timeout(500)
    a = http_('GET', f'/api/e/{ID}', KEY)[1]['event']['shots']
    ok('no duplicates: one added shot, first tick keeps its name', len(a) == 24 and sum(x['title'] == 'Dagdag na walang signal' for x in a) == 1 and a[4]['capturedBy'] == 'Ana', [len(a), a[4]['capturedBy']])
    ok('nothing left waiting', B.evaluate("ShotStore.list().then(l=>l[0].shared.waiting)") == 0)
    same = lambda: A.evaluate("ShotStore.list().then(l=>JSON.stringify(l[0].shots))") == B.evaluate("ShotStore.list().then(l=>JSON.stringify(l[0].shots))")
    A.wait_for_timeout(300); ok('both phones hold exactly the same list', same())

    # ---- answer lost on the way back: the same change is sent again
    lost = {'n': 0}
    def lose(r):
        if lost['n'] == 0 and r.request.method == 'POST': lost['n'] = 1; r.fetch(); r.abort()
        else: r.continue_()
    cb.route(API + '/api/e/*/ops', lose); n = len(a)
    B.goto(URL + '#/e/' + ID + '/edit'); B.locator('.addin').first.tap(); B.fill('#dTitle', 'Isang beses lang'); B.tap('dialog [type=submit]'); B.wait_for_timeout(500); B.evaluate("dispatchEvent(new Event('online'))"); B.wait_for_timeout(1500)
    a = http_('GET', f'/api/e/{ID}', KEY)[1]['event']['shots']; ok('answer lost and sent again: still only one', lost['n'] == 1 and len(a) == n + 1 and B.evaluate("ShotStore.list().then(l=>l[0].shared.waiting)") == 0, len(a)); cb.unroute(API + '/api/e/*/ops')
    B.goto(URL + '#/e/' + ID); until(B, LIVE)

    # ---- many ticks from both at once
    for i in range(8, 20): (A if i % 2 else B).locator('.tick').nth(i).tap()
    A.wait_for_timeout(1500); srv_ = http_('GET', f'/api/e/{ID}', KEY)[1]['event']['shots']
    ok('12 fast ticks from two phones: none lost', sum(x['status'] == 'done' for x in srv_) == 16, [i for i, x in enumerate(srv_) if x['status'] == 'done'])
    ok('and phones and server are the same', same() and json.loads(A.evaluate("ShotStore.list().then(l=>JSON.stringify(l[0].shots))")) == srv_)

    # ---- typing is not disturbed
    A.goto(URL + '#/e/' + ID + '/record'); A.wait_for_selector('#fAlbum'); until(A, LIVE); A.fill('#fAlbum', 'https://drive.google.com/ha'); B.locator('.tick').nth(21).tap(); A.wait_for_timeout(700)
    ok('a change from another phone does not erase what you are typing', A.locator('#fAlbum').input_value() == 'https://drive.google.com/ha'); A.fill('#fAlbum', 'https://drive.google.com/x'); A.tap('#albumf button'); A.wait_for_timeout(500)

    # ---- view-only
    cv, V = phone(); V.goto(view); V.wait_for_selector('.ticks'); ok('view-only link opens and is live', until(V, LIVE) is not None); snap(V, 't6-view')
    ok('view-only: no edit, no share, no ⋯, no name question', V.locator('.tabs a').count() == 2 and V.locator('.more').count() == 0 and V.locator('dialog[open]').count() == 0)
    n = V.locator('.ticks li.done').count(); V.locator('.tick').nth(0).tap(force=True); V.wait_for_timeout(300); ok('view-only: tapping changes nothing', V.locator('.ticks li.done').count() == n)
    A.goto(URL + '#/e/' + ID); A.wait_for_selector('.ticks'); A.locator('.tick').nth(0).tap(); ok('view-only: sees new ticks', until(V, done(n + 1)) is not None)
    for h in ('/edit', '/share'):
        V.goto(URL + '#/e/' + ID + h); V.wait_for_timeout(300); ok('view-only: ' + h + ' does not open', V.locator('.edl, .linkbox, #sharef').count() == 0)
    V.goto(URL + '#/e/' + ID + '/record'); V.wait_for_timeout(300); ok('view-only: record has the album link, no form', V.locator('.albumlink a').count() == 1 and V.locator('#albumf').count() == 0)
    ok('view-only phone never holds the team key', KEY not in V.evaluate("JSON.stringify(localStorage)"))
    V.goto(team); V.wait_for_timeout(500); ok('opening the team link later gives editing', V.locator('.tabs a').count() == 4); cv.close()

    # ---- calling the server directly
    op = {'rev': 0, 'ops': [{'t': 'ev', 'p': {'name': 'HACK'}}]}; rev = http_('GET', f'/api/e/{ID}', KEY)[1]['rev']
    ok('direct: view key can read', http_('GET', f'/api/e/{ID}', VKEY)[1]['role'] == 'view')
    ok('direct: view key cannot change or delete', http_('POST', f'/api/e/{ID}/ops', VKEY, op)[0] == 403 and http_('DELETE', f'/api/e/{ID}', VKEY)[0] == 403)
    bad = [http_(m_, f'/api/e/{i}{x}', k, bd) for i, k in ((ID, KEY[:-1]), (ID, KEY[:-1] + ('a' if KEY[-1] != 'a' else 'b')), (ID, ''), (ID, 'x' * 32), (ID[:-1] + ('Z' if ID[-1] != 'Z' else 'Y'), KEY), ('A' * 22, KEY)) for m_, x, bd in (('GET', '', None), ('POST', '/ops', op), ('DELETE', '', None))]
    ok('direct: wrong, short or missing key, or unknown event: always the same empty answer', all(x == (404, {'error': 'gone'}) for x in bad), bad)
    ok('direct: nobody else can take over the id', http_('POST', f'/api/e/{ID}', 'y' * 32, {'event': {'name': 'x'}})[0] == 409)
    ok('direct: no address lists events', all(http_('GET', x, KEY)[0] == 404 for x in ('/api', '/api/e', '/api/e/', '/api/events')))
    ok('nothing changed', http_('GET', f'/api/e/{ID}', KEY)[1]['rev'] == rev)
    ok('direct: other websites are refused', http_('GET', f'/api/e/{ID}', KEY, origin='https://evil.example')[0] == 403)
    junk = [{'t': 'set', 'id': a[0]['id'], 'p': {'link': 'javascript:alert(1)'}}, {'t': 'ev', 'p': {'album': 'http://x.y'}}, {'t': 'set', 'id': a[0]['id'], 'p': {'id': 'zz', '__proto__': {'x': 1}, 'note': 'n' * 9000, 'title': 't' * 900, 'status': '<b>'}}, {'t': '?'}, None, 5, {'t': 'add', 's': {'id': '"><b>', 'title': 'x'}}, {'t': 'add'}]
    c, r = http_('POST', f'/api/e/{ID}/ops', KEY, {'rev': 0, 'ops': junk}); s = r['event']['shots'][0]
    ok('direct: bad links, bad ids and long text are refused or cut', c == 200 and s['link'] == '' and r['event']['album'] == 'https://drive.google.com/x' and len(s['note']) == 500 and len(s['title']) == 200 and s['status'] == 'pending' and s['id'] == a[0]['id'] and len(r['event']['shots']) == len(a), [c, r.get('error')])
    c, r = http_('POST', f'/api/e/{ID}/ops', KEY, {'rev': 0, 'ops': [{'t': 'add', 's': {'id': f'n{i}', 'title': 'x'}} for i in range(400)]}); ok('direct: never more than 300 shots', len(r['event']['shots']) == 300)
    ok('direct: broken requests get an error, not a crash', http_('POST', f'/api/e/{ID}/ops', KEY, [1])[0] == 400 and http_('POST', f'/api/e/{ID}/ops', KEY, {'ops': 'x'})[0] == 400 and http_('PUT', f'/api/e/{ID}', KEY, {})[0] in (403, 405))
    B.wait_for_timeout(800); ok('both phones follow a big change', B.locator('.ticks li').count() == 300 and same())

    # ---- server restarts in the middle
    stop(w); A.locator('.tick').nth(0).tap(); A.wait_for_timeout(300); w = start(); t = until(B, "document.querySelector('.ticks li').classList.contains('done')", 45000)
    ok('server restart: data is kept and phones connect again', t is not None); print(f'     took {t:.1f} s' if t else '')

    # ---- delete for everyone
    A.goto(URL + '#/e/' + ID + '/edit'); A.tap('[data-act=delev]'); A.wait_for_selector('#dAll'); snap(A, 't7-delete'); A.check('#dAll'); A.tap('dialog [type=submit]'); A.wait_for_selector('.evs, .empty')
    ok('delete for the team: links stop working', http_('GET', f'/api/e/{ID}', KEY)[0] == 404 and http_('GET', f'/api/e/{ID}', VKEY)[0] == 404)
    ok('other phones are told and keep their own copy', until(B, "/Nabura na ito sa server/.test(document.querySelector('#net').textContent)") is not None and B.locator('.ticks li').count() == 300)
    B.locator('.tick').nth(1).tap(); B.wait_for_timeout(200); ok('and can still use that copy', B.evaluate("ShotStore.list().then(l=>l[0].shared===null)"))
    cc, C = phone(); C.goto(team); C.wait_for_selector('[data-act=retry]'); ok('old link: clear message', 'Hindi na gumagana' in C.locator('#app').inner_text())

    # ---- 12-month clean-up, with 12 months shortened to 4 seconds
    stop(w); w = start('--var', 'KEEP_MS:4000'); x, y, k = 'x' * 22, 'z' * 22, 'k' * 32
    for i in (x, y): http_('POST', f'/api/e/{i}', k, {'event': {'name': 'luma'}})
    for _ in range(3): time.sleep(2); used = http_('GET', f'/api/e/{y}', k)[0]
    ok('clean-up: an unused event is deleted, one that is still opened is kept', http_('GET', f'/api/e/{x}', k)[0] == 404 and used == 200)
    time.sleep(6); ok('clean-up: and deleted once nobody opens it', http_('GET', f'/api/e/{y}', k)[0] == 404); stop(w); w = start()

    # ---- limit on new events
    codes = [http_('POST', '/api/e/' + f'{i:02d}' + 'q' * 22, 'k' * 32, {'event': {'name': 'x'}})[0] for i in range(14)]
    ok('limit on new events per address', codes[0] == 200 and codes[-1] == 429 and codes.count(200) <= 9, codes)
    C.goto(URL + '#/new/blank'); C.fill('#fName', 'Sobra na'); C.tap('#newf [type=submit]'); C.wait_for_selector('.edl'); C.tap('text=Handa na: i-share'); C.wait_for_selector('#sharef'); C.tap('#sharef button'); C.wait_for_function("document.querySelector('#shareErr').textContent")
    ok('and the page explains it', 'bukas' in C.locator('#shareErr').inner_text())
    ok('no page errors', not errs, errs[:3]); b.close()
finally:
    try: stop(w)
    except Exception: pass
    srv.shutdown(); shutil.rmtree(tmp, ignore_errors=True); shutil.rmtree(os.path.join(ROOT, 'tools', 'shots-api', '.wrangler'), ignore_errors=True)
print(f'{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
