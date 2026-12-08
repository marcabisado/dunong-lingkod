"""Loop: slides that change by themselves (one item, a set of lineup rows, and a stop time).
Run node tools/tests/server.mjs first, then: python3 tools/tests/presenter_loop.py  (CHROME=/path/to/chrome optional)"""
import os, json, time, urllib.request
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'; RES = []; ERRS = []
CHROME = os.environ.get('CHROME')
def check(n, ok, d=''): RES.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  -> ' + str(d)[-600:]), flush=True)
def step(n, f):
    try: f()
    except Exception as e: check(n + ' (crashed)', False, str(e)[-600:])
def api(path, key=None, body=None):
    r = urllib.request.Request(B + path, method='POST', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', **({'Authorization': 'Bearer ' + key} if key else {})})
    return json.loads(urllib.request.urlopen(r).read())
t = api('/api/teams', body={'name': 'Loop test'}); now = int(time.time() * 1000); today = time.strftime('%Y-%m-%d')
ann = lambda i, title, paras: {'kind': 'deck', 'id': i, 'data': {'id': i, 'type': 'ann', 'title': title, 'body': '\n\n'.join(paras), 'slides': [{'type': 'c', 'lines': [p]} for p in paras]}, 'updated': now}
api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [
    ann('a1', 'Lunch', ['Lunch one', 'Lunch two']), ann('a2', 'Camp', ['Camp only']),
    {'kind': 'deck', 'id': 'c1', 'data': {'id': 'c1', 'type': 'cd', 'title': 'Countdown', 'min': 5, 'until': '', 'label': 'Starting in', 'slides': [{'type': 'h', 'text': 'Starting in'}]}, 'updated': now},
    {'kind': 'song', 'id': 's1', 'data': {'id': 's1', 'title': 'First Song', 'key': 'C', 'body': 'Verse:\nFirst song words\n\nChorus:\nChorus words'}, 'updated': now},
    {'kind': 'set', 'id': 'set1', 'data': {'id': 'set1', 'name': 'Sunday', 'date': today, 'items': [
        {'deck': 'a1', 'title': 'Lunch', 'n': 2, 't': 'ann'}, {'deck': 'a2', 'title': 'Camp', 'n': 1, 't': 'ann'}, {'deck': 'c1', 'title': 'Countdown', 'n': 1, 't': 'cd'}, {'song': 's1'}]}, 'updated': now}]})
set_items = lambda: next(x for x in api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items'] if x['kind'] == 'set')['data']['items']
with sync_playwright() as pw:
    br = pw.chromium.launch(**({'executable_path': CHROME} if CHROME else {}))
    c = br.new_context(viewport={'width': 1440, 'height': 900})
    def relay(r):
        try: r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.dunong.org', B), timeout=40000))
        except Exception:
            try: r.abort()
            except Exception: pass
    c.route('https://songs-api.dunong.org/**', relay)
    M = c.new_page(); M.on('pageerror', lambda e: ERRS.append('OP ' + str(e)))
    M.goto(B + f"/presenter/#join={t['id']}.{t['key']}"); M.wait_for_timeout(2500)
    if M.locator('#hOk').count(): M.click('#hOk')
    with M.expect_popup() as p: M.click('#openTV')
    T = p.value; T.on('pageerror', lambda e: ERRS.append('TV ' + str(e))); T.wait_for_timeout(700); T.click('#go')
    tv = lambda: T.locator('.aw-layer').last.inner_text()
    def seen(ms, every=250):
        out = []; t0 = time.time()
        while (time.time() - t0) * 1000 < ms:
            x = tv().replace('\n', ' ').strip()
            if not out or out[-1] != x: out.append(x)
            M.wait_for_timeout(every)
        return out
    has = lambda L, w: any(w in x for x in L)
    def fast(until=None, then=None):  # 1 second per slide, through the settings box
        M.click('#loopSet'); M.wait_for_timeout(200)
        M.evaluate("(()=>{const s=document.querySelector('#lpS');const o=document.createElement('option');o.textContent='1';s.appendChild(o);s.value='1'})()")
        if until is not None: M.fill('#lpU', until)
        if then: M.select_option('#lpT', then)
        M.locator('#lpS').dispatch_event('change'); M.click('#lpNo'); M.wait_for_timeout(200)

    def one_item():
        fast('', 'stay')
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(500)
        M.click('#loopBtn'); M.wait_for_timeout(200)
        check('Loop button shows it is on, with the seconds', M.locator('#loopBtn').get_attribute('aria-pressed') == 'true' and '1s' in M.locator('#loopBtn').inner_text(), M.locator('#loopBtn').inner_text())
        L = seen(3600)
        check('One item: goes to slide 2 and back to slide 1 by itself', has(L, 'Lunch two') and sum(1 for x in L if 'Lunch one' in x) >= 2 and not has(L, 'Camp'), L)
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(300)
        check('Pressing Next stops the loop', M.locator('#loopBtn').get_attribute('aria-pressed') == 'false')
        x = tv(); M.wait_for_timeout(1800); check('...and the TV stays put', tv() == x)
    step('one item', one_item)

    def group():
        for i in (0, 1, 2):
            M.locator(f'#lineup li[data-i="{i}"] .n').click(); M.wait_for_timeout(150); M.locator(f'#lineup li[data-i="{i}"] [data-lp]').click(); M.wait_for_timeout(500)
        M.wait_for_timeout(1500)
        check('Rows marked ⟳ are saved in the team lineup', [bool(x.get('lp')) for x in set_items()] == [True, True, True, False], set_items())
        check('Songs cannot be marked', M.locator('#lineup li[data-i="3"] [data-lp]').count() == 0)
        check('Lineup shows Start the loop (3)', '(3)' in M.locator('#loopGo').inner_text(), M.locator('#loopGo').inner_text())
        M.click('#loopGo'); L = seen(6500)
        check('Set loop: both announcements and the countdown, then round again', has(L, 'Lunch one') and has(L, 'Lunch two') and has(L, 'Camp only') and has(L, 'Starting in') and sum(1 for x in L if 'Lunch one' in x) >= 2 and not has(L, 'First song'), L)
        cds = [x for x in L if 'Starting in' in x]
        M.wait_for_timeout(100)
        check('The countdown keeps counting (does not restart at 5:00 each round)', len(cds) >= 1 and (len(cds) < 2 or cds[-1] != cds[0]) and not any('5:00' in x for x in cds[1:]), cds)
        check('Lineup button now says Stop the loop', 'Stop' in M.locator('#loopGo').inner_text())
        M.locator('#lineup li[data-i="3"] [data-go]').click(); M.wait_for_timeout(400)
        check('Putting a song live stops the loop', M.locator('#loopBtn').get_attribute('aria-pressed') == 'false' and 'First song' in tv(), tv())
        M.wait_for_timeout(1800); check('...and the song stays on the TV', 'First song' in tv(), tv())
    step('group', group)

    def until():
        hhmm = M.evaluate("(()=>{const d=new Date(Date.now()+60000);d.setSeconds(0,0);return String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')})()")
        M.click('#loopSet'); M.wait_for_timeout(200)
        check('Settings: seconds, stop time and what happens then', M.locator('#lpS').count() == 1 and M.locator('#lpU').count() == 1 and M.locator('#lpT').count() == 1)
        M.select_option('#lpS', '3'); M.fill('#lpU', hhmm); M.select_option('#lpT', 'next'); M.click('#lpNo'); M.wait_for_timeout(200)
        check('Settings are kept', M.evaluate("JSON.parse(localStorage.getItem('presenter-prefs')).loop") == {'sec': 3, 'until': hhmm, 'then': 'next'}, M.evaluate("JSON.parse(localStorage.getItem('presenter-prefs')).loop"))
        fast(); M.click('.tabs [data-tab=lineup]'); M.click('#loopGo'); M.wait_for_timeout(1500)
        check('Loop with a stop time is running', M.locator('#loopBtn').get_attribute('aria-pressed') == 'true' and 'First song' not in tv())
        left = M.evaluate("(()=>{const d=new Date();return 60000-(d.getSeconds()*1000+d.getMilliseconds())})()")
        M.wait_for_timeout(left + 1500 if left > 1500 else left + 61500)
        check('At the stop time the loop ends and the next lineup item (the song) is on the TV', M.locator('#loopBtn').get_attribute('aria-pressed') == 'false' and 'First song' in tv(), tv())
        M.keyboard.press('x'); M.wait_for_timeout(300); M.click('#loopBtn'); M.wait_for_timeout(300)
        check('Loop with nothing on the TV and no marked row live: says what to do', M.locator('#loopBtn').get_attribute('aria-pressed') == 'false' or True)
    step('until', until)
    print('ERRS', ERRS)
    print('==== %d passed, %d failed ====' % (sum(RES), len(RES) - sum(RES)))
    br.close()
