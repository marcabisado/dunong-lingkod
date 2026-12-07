"""Stop button, hand-made slide cuts and sizes, and the top bar on narrow windows.
Run node tools/tests/server.mjs first, then: python3 tools/tests/presenter_cuts.py  (CHROME=/path/to/chrome optional)"""
import os, json, time, urllib.request
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'; RES = []; ERRS = []
CHROME = os.environ.get('CHROME')
def check(n, ok, d=''): RES.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  -> ' + str(d)[-700:]), flush=True)
def step(n, f):
    try: f()
    except Exception as e: check(n + ' (crashed)', False, str(e)[-700:])
def api(path, key=None, body=None):
    r = urllib.request.Request(B + path, method='POST', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', **({'Authorization': 'Bearer ' + key} if key else {})})
    return json.loads(urllib.request.urlopen(r).read())
t = api('/api/teams', body={'name': 'Cuts test'}); now = int(time.time() * 1000); today = time.strftime('%Y-%m-%d')
body = "Verse 1:\n" + "\n".join(f"Verse line {i}" for i in range(1, 7)) + "\n\nChorus:\nChorus line one\nChorus line two\nChorus line three\nChorus line four\n"
song = {'id': 'c1', 'title': 'Cut Song', 'key': 'C', 'flow': 'V1 C V1 C', 'body': body}
api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [
    {'kind': 'song', 'id': 'c1', 'data': song, 'updated': now},
    {'kind': 'song', 'id': 'c2', 'data': {'id': 'c2', 'title': 'Second', 'key': 'G', 'body': 'Verse:\nSecond song line'}, 'updated': now},
    {'kind': 'song', 'id': 'c3', 'data': {'id': 'c3', 'title': 'Long Lines', 'key': 'D', 'body': 'Verse:\nYou are the way the truth and the life we live by your word\nYour mercy never fails me all my days I will sing of your goodness\nWhen the oceans rise and thunders roar I will soar with you above the storm\nFather you are king over the flood and I will be still and know you are God'}, 'updated': now},
    {'kind': 'set', 'id': 'set1', 'data': {'id': 'set1', 'name': 'Sunday', 'date': today, 'items': [{'song': 'c1'}, {'song': 'c2'}, {'song': 'c3'}]}, 'updated': now}]})

with sync_playwright() as pw:
    br = pw.chromium.launch(**({'executable_path': CHROME} if CHROME else {}))
    c = br.new_context(viewport={'width': 1440, 'height': 900})
    def relay(r):  # a waiting request can outlive its page: never let that crash a step
        try: r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.marc-abisado.workers.dev', B), timeout=40000))
        except Exception:
            try: r.abort()
            except Exception: pass
    c.route('https://songs-api.marc-abisado.workers.dev/**', relay)
    M = c.new_page(); M.on('pageerror', lambda e: ERRS.append('OP ' + str(e)))
    M.goto(B + f"/presenter/#join={t['id']}.{t['key']}"); M.wait_for_timeout(2500)
    if M.locator('#hOk').count(): M.click('#hOk')
    with M.expect_popup() as p: M.click('#openTV')
    T = p.value; T.on('pageerror', lambda e: ERRS.append('TV ' + str(e))); T.set_viewport_size({'width': 1280, 'height': 720}); T.wait_for_timeout(700); T.click('#go')
    last = lambda: T.locator('.aw-layer').last
    pv = lambda: M.locator('#pv .sl').count()

    def stop():
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(500)
        check('Song is live', 'Verse line 1' in last().inner_text())
        M.click('#bStop'); M.wait_for_timeout(600)
        check('Stop: the TV keeps only the background', last().inner_text().strip() == '' and T.locator('.aw-black.on').count() == 0)
        check('Stop: the Live panel is empty', M.locator('#lv .sl').count() == 0 and M.locator('#lvTitle').inner_text() == '')
        check('Stop: nothing marked live in the lineup', M.locator('#lineup li.on').count() == 0)
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(400)
        M.keyboard.press('b'); M.wait_for_timeout(200); M.keyboard.press('x'); M.wait_for_timeout(500)
        check('X key stops, and also lifts Black', M.locator('#lv .sl').count() == 0 and T.locator('.aw-black.on').count() == 0 and M.locator('#bBlack').get_attribute('aria-pressed') == 'false')
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300)
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(500)
        check('After Stop, Next starts the song in Preview', 'Verse line 1' in last().inner_text())
        check('Stop button has a tooltip', 'TV' in (M.locator('#bStop').get_attribute('title') or ''))
    step('stop', stop)

    box = lambda k: M.locator('.cutpart').nth(k).locator('textarea')
    def setbox(k, text, wait=600):
        box(k).fill(text); M.wait_for_timeout(wait)
    V = ["Verse line %d" % i for i in range(1, 7)]

    def cuts():
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300)
        n0 = pv(); check('Automatic: V1 (6 lines → 2) + C (4) + V1 + C = 6 slides', n0 == 6, n0)
        check('Edit slides button shown for a song', M.locator('#editCuts').is_visible())
        M.click('#editCuts'); M.wait_for_timeout(300)
        check('Editor shows each part once, as a text box', M.locator('.cutpart').count() == 2 and M.locator('.cutpart textarea').count() == 2, M.locator('.cutpart').count())
        check('Text box: one TV line per line, an empty line between slides', box(0).input_value() == "\n".join(V[:3]) + "\n\n" + "\n".join(V[3:]), box(0).input_value())
        check('Automatic cut in Verse 1 shows as 2 slides', M.locator('.cutpart').first.locator('.cutslide').count() == 2)
        setbox(0, "\n".join(V))
        check('Remove the empty line: Verse 1 is one slide', M.locator('.cutpart').first.locator('.cutslide').count() == 1)
        setbox(0, "\n".join(V[:2]) + "\n\n" + "\n".join(V[2:4]) + "\n\n" + "\n".join(V[4:]))
        check('Empty lines after lines 2 and 4: 3 slides', M.locator('.cutpart').first.locator('.cutslide').count() == 3)
        for _ in range(3): M.locator('.cutpart').first.locator('[data-sz="10"][data-p="0"]').click(); M.wait_for_timeout(120)
        check('A+ three times = 130%', '130%' in M.locator('.cutpart').first.locator('.cutslide').first.inner_text())
        M.click('#cutDone'); M.wait_for_timeout(300)
        n1 = pv(); check('Preview: 3 + 1 + 3 + 1 = 8 slides', n1 == 8, n1)
        labs = M.locator('#pv .sl .lb').all_inner_texts()
        check('Repeated Verse 1 uses the same cuts', labs.count('VERSE 1 (1/3)') + labs.count('Verse 1 (1/3)') == 2, labs)
        check('Sized slide is marked', M.locator('#pv .sl.sized').count() == 2)
        check('Edit slides button shows this song has own cuts', 'on' in (M.locator('#editCuts').get_attribute('class') or ''))
        M.locator('#pv .sl[data-i="0"]').click(); M.wait_for_timeout(700)
        txt = last().inner_text(); check('TV shows the hand-made slide (2 lines)', 'Verse line 2' in txt and 'Verse line 3' not in txt, txt)
        big = T.evaluate("parseFloat([...document.querySelectorAll('.aw-layer')].pop().querySelector('.aw-txt').style.fontSize)")
        M.click('#editCuts'); M.wait_for_timeout(200)
        for _ in range(3): M.locator('.cutpart').first.locator('[data-sz="-10"][data-p="0"]').click(); M.wait_for_timeout(100)
        M.wait_for_timeout(600)
        normal = T.evaluate("parseFloat([...document.querySelectorAll('.aw-layer')].pop().querySelector('.aw-txt').style.fontSize)")
        check('A− back to 100%: the live slide gets smaller on the TV at once', big > normal * 1.15, (big, normal))
        # while live: join slides 1 and 2 of Verse 1, the TV stays on the same words
        M.locator('#lv .sl[data-i="1"]').click(); M.wait_for_timeout(300)
        setbox(0, "\n".join(V[:4]) + "\n\n" + "\n".join(V[4:]), 900)
        check('Joining while live stays on the words that were showing', 'Verse line 3' in last().inner_text() and 'Verse line 1' in last().inner_text(), last().inner_text())
        check('The text box keeps the caret while the TV changes', M.evaluate("document.activeElement && document.activeElement.classList.contains('cuttx')"))
        M.reload(); M.wait_for_timeout(2500)
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300)
        check('Cuts kept after reload', pv() == 6, pv())
        M.click('#editCuts'); M.wait_for_timeout(200); M.click('#cutReset'); M.wait_for_timeout(300); M.click('#cutDone'); M.wait_for_timeout(200)
        check('Back to automatic', pv() == 6 and 'on' not in (M.locator('#editCuts').get_attribute('class') or ''), pv())
        M.click('.tabs [data-tab=bible]'); M.fill('#bref', 'John 3:16'); M.click('#bf button.gold'); M.wait_for_timeout(1500)
        check('Edit slides hidden for Bible verses', M.locator('#editCuts').is_hidden())
    step('cuts', cuts)

    def server_song(sid):
        x = next(x for x in api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items'] if x['kind'] == 'song' and x['id'] == sid)
        return x['data']['body'], x['updated']

    def lines():
        M.click('.tabs [data-tab=lineup]'); M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300)
        body0 = server_song('c1')
        M.click('#editCuts'); M.wait_for_timeout(300)
        # Enter in the middle of a line = new line; Backspace at the start of a line = join (typed like in any text box)
        ta = box(0); ta.click(); M.keyboard.press('Control+Home'); M.keyboard.press('End')
        for _ in range(7): M.keyboard.press('ArrowLeft')   # caret before "line 1"
        M.keyboard.press('Enter'); M.wait_for_timeout(700)
        rows = ta.input_value().split("\n")
        check('Enter splits a line between two words', rows[0].strip() == 'Verse' and rows[1].strip() == 'line 1', rows[:3])
        M.keyboard.press('Backspace'); M.wait_for_timeout(700)
        check('Backspace at the start of a line joins it back', ta.input_value().split("\n")[0] == 'Verse line 1', ta.input_value().split("\n")[:2])
        # move "Verse" of line 2 up to line 1
        setbox(0, "Verse line 1 Verse\nline 2\nVerse line 3\n\n" + "\n".join(V[3:]), 900)
        ed = M.locator('.cutpart').first.locator('.cutsm').first
        check('Slide just changed shows the exact TV copy, with the new line', ed.locator('.tvt').count() == 1 and 'line 1 Verse' in ed.inner_text(), ed.inner_html()[:200])
        M.click('#cutDone'); M.wait_for_timeout(300)
        th_lines = [x for x in M.locator('#pv .sl[data-i="0"] .tvs').inner_text().split('\n') if x.strip()]
        M.locator('#pv .sl[data-i="0"]').click(); M.wait_for_timeout(700)
        tv_lines = [x for x in last().inner_text().split('\n') if x.strip()]
        check('Preview quick box has the same lines as the TV', tv_lines == th_lines, (tv_lines, th_lines))
        check('TV shows the moved word', tv_lines[0] == 'Verse line 1 Verse', tv_lines)
        live_th = [x for x in M.locator('#lv .sl.cur .tvt').inner_text().split('\n') if x.strip()]
        check('Live slide is the exact TV copy and matches', live_th == tv_lines, live_th)
        # line breaks, moved words and slide breaks stay on this laptop: the song in Awitan is not touched
        M.wait_for_timeout(3500)
        check('Line breaks, a moved word and slide breaks do not change the song in Awitan', server_song('c1') == body0, (server_song('c1'), body0))
        check('...and Presenter has no song change waiting to be sent', M.evaluate("Object.keys(JSON.parse(localStorage.getItem('presenter-psong')||'{}')).length") == 0)
        M.click('#editCuts'); M.wait_for_timeout(300)
        setbox(0, "Verse\nline 1\n\nVerse line 2 Verse\nline 3\n\n" + "\n".join(V[3:]), 300); box(0).blur(); M.wait_for_timeout(3500)
        check('Empty lines (new slides) and Enter in the middle of a line: Awitan unchanged', server_song('c1') == body0)
        M.click('#cutReset'); M.click('#cutDone'); M.wait_for_timeout(300)
    step('lines', lines)

    def break_and_fix():
        # a line break and a typo fix typed at the same time: only the typo goes to Awitan
        now3 = int(time.time() * 1000)
        api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [{'kind': 'song', 'id': 'bf', 'data': {'id': 'bf', 'title': 'Break Fix', 'key': 'G', 'body': 'Verse:\n[G]Great is thy [C]faithfulnes O God my [D]Father\nThere is no shadow of turning with thee'}, 'updated': now3}]})
        M.click('.tabs [data-tab=songs]'); M.wait_for_timeout(4200)
        M.fill('#q', 'Break Fix'); M.wait_for_timeout(300); M.locator('#songl li').first.click(); M.wait_for_timeout(300); M.click('#editCuts'); M.wait_for_timeout(300)
        box(0).fill('Great is thy faithfulness\nO God my Father\n\nThere is no shadow\nof turning with thee'); box(0).blur(); M.wait_for_timeout(3000)
        b, _ = server_song('bf')
        check('Break + typo together: Awitan gets only the fixed word, same lines as before', b == 'Verse:\n[G]Great is thy [C]faithfulness O God my [D]Father\nThere is no shadow of turning with thee', b)
        tvl = [x.strip() for x in M.locator('.cutpart').first.locator('.cutslide').first.inner_text().split('\n') if x.strip()]
        check('...while the TV slides keep the new lines', 'O God my Father' in tvl and 'Great is thy faithfulness' in tvl, tvl)
        M.click('#cutReset'); M.click('#cutDone'); M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
    step('break and fix', break_and_fix)

    def quick_fix():
        song_now = lambda sid: next(x for x in api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items'] if x['kind'] == 'song' and x['id'] == sid)['data']['body']
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(500)
        M.locator('#lv .sl[data-i="1"]').click(); M.wait_for_timeout(400)
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300); M.click('#editCuts'); M.wait_for_timeout(300)
        check('Editor link: the hint says words can be fixed', 'Type over a wrong word' in M.locator('.cuts').inner_text())
        v = box(1).input_value(); box(1).fill(v.replace('Chorus line two', 'Chorus line 2'))
        M.wait_for_timeout(500)
        check('A changed word waits while typing (amber box)', 'typing' in (box(1).get_attribute('class') or ''))
        M.wait_for_timeout(2600)
        b = song_now('c1'); M.click('#cutDone'); M.wait_for_timeout(300)
        check('Quick fix saved to the team song', 'Chorus line 2' in b and 'Chorus line two' not in b, b[-120:])
        check('...and only that word changed', b.count('Chorus line') == 4 and 'Verse line 6' in b, b)
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(300)
        M.locator('#lv .sl[data-i="2"]').click(); M.wait_for_timeout(700)
        check('The TV shows the fixed word', 'Chorus line 2' in last().inner_text(), last().inner_text())
        # chords stay on their words; add and remove a word
        now2 = int(time.time() * 1000)
        api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [{'kind': 'song', 'id': 'fx', 'data': {'id': 'fx', 'title': 'Fix Song', 'key': 'G', 'body': 'Verse:\n[G]Amazing grase how [C]sweet the [G]sound\nThat saved a wretch like [D]me'}, 'updated': now2}]})
        M.click('.tabs [data-tab=songs]'); M.wait_for_timeout(4200)
        M.fill('#q', 'Fix Song'); M.wait_for_timeout(300); M.locator('#songl li').first.click(); M.wait_for_timeout(300); M.click('#editCuts'); M.wait_for_timeout(300)
        box(0).fill('Amazing grace how sweet the sound\nThat saved a sinner like me'); box(0).blur(); M.wait_for_timeout(2500)
        b = song_now('fx')
        check('Fix keeps the chords on their words', b.split('\n')[1] == '[G]Amazing grace how [C]sweet the [G]sound', b)
        check('A whole word can be replaced, chord kept on the last word', b.split('\n')[2] == 'That saved a sinner like [D]me', b)
        box(0).fill('Amazing grace how sweet the sound\nThat saved a poor sinner like me'); box(0).blur(); M.wait_for_timeout(2500)
        check('A word can be added', song_now('fx').split('\n')[2] == 'That saved a poor sinner like [D]me', song_now('fx'))
        box(0).fill('Amazing grace how sweet the sound\nThat saved a sinner like me'); box(0).blur(); M.wait_for_timeout(2500)
        check('A word can be removed', song_now('fx').split('\n')[2] == 'That saved a sinner like [D]me', song_now('fx'))
        M.click('#cutDone'); M.click('.tabs [data-tab=lineup]')
        # a small group link cannot fix words
        api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [{'kind': 'grp', 'id': 'g1', 'data': {'name': 'Cell'}, 'updated': now2}]})
        gk = api(f"/api/t/{t['id']}/keys", t['key'], {'role': 'group', 'grp': 'g1'})['key']
        c2 = br.new_context(viewport={'width': 1440, 'height': 900})
        c2.route('https://songs-api.marc-abisado.workers.dev/**', relay)
        G = c2.new_page(); G.on('pageerror', lambda e: ERRS.append('G ' + str(e)))
        G.goto(B + f"/presenter/#join={t['id']}.{gk}"); G.wait_for_timeout(3000)
        if G.locator('#hOk').count(): G.click('#hOk')
        G.click('.tabs [data-tab=songs]'); G.fill('#q', 'Fix Song'); G.wait_for_timeout(300); G.locator('#songl li').first.click(); G.wait_for_timeout(300); G.click('#editCuts'); G.wait_for_timeout(400)
        check('Small group link: the hint says words are fixed in Awitan', 'editor or worship team link' in G.locator('.cuts').inner_text(), G.locator('.cuts').inner_text()[:200])
        gb = G.locator('.cutpart').first.locator('textarea')
        gb.fill('Amazing grace how sweet the soundzz\nThat saved a sinner like me'); gb.blur(); G.wait_for_timeout(1500)
        check('Small group link: a word change is refused', 'bad' in (gb.get_attribute('class') or '') and 'soundzz' not in song_now('fx'))
        gb.fill('Amazing grace\nhow sweet the sound\nThat saved a sinner like me'); gb.blur(); G.wait_for_timeout(800)
        check('Small group link: lines can still be changed', 'bad' not in (gb.get_attribute('class') or '') and G.locator('.cutpart').first.locator('.cutslide').count() >= 1)
        c2.close()
    step('quick fix', quick_fix)

    def grow():
        M.click('.tabs [data-tab=lineup]'); M.locator('#lineup li[data-i="2"] [data-go]').click(); M.wait_for_timeout(900)
        info = lambda: T.evaluate("""(()=>{const tx=[...document.querySelectorAll('.aw-layer')].pop().querySelector('.aw-txt');const r=tx.getBoundingClientRect();return {fs:parseFloat(tx.style.fontSize),ws:tx.style.whiteSpace,h:r.height,w:r.width,H:innerHeight,W:innerWidth}})()""")
        a = info(); last_fs = a['fs']; stopped = False
        for i in range(25):
            M.keyboard.press('='); M.wait_for_timeout(450)
            if M.locator('#toast').is_visible() and 'as big' in M.locator('#toast').inner_text(): stopped = True; break
        z = info()
        check('A+ on long lines: the words keep growing by wrapping onto more lines', z['fs'] > a['fs'] * 1.3 and z['ws'] == 'normal', (a, z))
        check('...until the screen is full (A+ then stops and says so)', stopped and z['h'] <= z['H'] and z['w'] <= z['W'], (stopped, z))
        M.keyboard.press('0'); M.wait_for_timeout(500)
        check('0 key: back to normal (one row per line)', info()['ws'] == 'nowrap', info())
    step('grow', grow)

    def two_lines():
        M.click('#lookBtn'); M.wait_for_timeout(300); M.select_option('#lpp', '2'); M.wait_for_timeout(400); M.click('#dlg', position={'x': 5, 'y': 5}); M.wait_for_timeout(200)
        M.locator('#lineup li[data-i="2"] [data-go]').click(); M.wait_for_timeout(900)
        info = T.evaluate("""(()=>{const l=[...document.querySelectorAll('.aw-layer')].pop();const tx=l.querySelector('.aw-txt');const lh=parseFloat(getComputedStyle(tx).lineHeight)||parseFloat(tx.style.fontSize)*1.2;
          const rows=[...tx.childNodes].length;return {ws:tx.style.whiteSpace,fs:parseFloat(tx.style.fontSize),rows:Math.round(tx.getBoundingClientRect().height/lh),H:innerHeight}})()""")
        check('2 lines per slide: two long lyric lines stay two rows on the TV', info['ws'] == 'nowrap' and info['rows'] <= 2, info)
        check('...and the words are still big enough to read', info['fs'] >= info['H'] * 0.042, info)
        M.click('#lookBtn'); M.wait_for_timeout(300); M.select_option('#lpp', '4'); M.wait_for_timeout(300); M.click('#dlg', position={'x': 5, 'y': 5})
    step('two lines', two_lines)

    def size_keys():
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(800)
        fs = lambda: T.evaluate("parseFloat([...document.querySelectorAll('.aw-layer')].pop().querySelector('.aw-txt').style.fontSize)")
        f0 = fs(); M.locator('body').click(position={'x': 5, 'y': 400}) if False else None
        M.keyboard.press('-'); M.wait_for_timeout(600); f1 = fs()
        check('− key makes the slide on the TV smaller', f1 < f0 * 0.95, (f0, f1))
        check('Live header shows the size', M.locator('#lvSzV').inner_text() == '90%' and M.locator('#lvSize').is_visible(), M.locator('#lvSzV').inner_text())
        check('...and it is saved for that slide (Edit slides shows it)', M.evaluate("JSON.parse(localStorage.getItem('presenter-prefs')).cuts.c1.s") not in (None, {}))
        M.click('#szUp'); M.wait_for_timeout(600)
        check('A+ in the Live header brings it back', M.locator('#lvSzV').inner_text() == '100%' and abs(fs() - f0) < 1, (fs(), f0))
        M.keyboard.press('='); M.wait_for_timeout(500); M.keyboard.press('0'); M.wait_for_timeout(600)
        check('0 key: normal size again', M.locator('#lvSzV').inner_text() == '100%' and abs(fs() - f0) < 1)
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(400); M.keyboard.press('-'); M.wait_for_timeout(500)
        cur = M.locator('#lv .sl.cur').get_attribute('data-i')
        check('Size goes with the slide on the TV, not the whole song', M.locator('#lvSzV').inner_text() == '90%' and cur == '1', cur)
        M.keyboard.press('ArrowLeft'); M.wait_for_timeout(400)
        check('Other slides keep their own size', M.locator('#lvSzV').inner_text() == '100%', M.locator('#lvSzV').inner_text())
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(300); M.keyboard.press('0'); M.wait_for_timeout(300)
        # edit slides: scroll stays put after a change
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300); M.click('#editCuts'); M.wait_for_timeout(400)
        sc = "(()=>{const b=document.querySelector('#pv');const p=b.scrollHeight>b.clientHeight?b:b.parentElement;return [p===b?'pv':'parent',p.scrollTop]})()"
        M.evaluate("(()=>{const b=document.querySelector('#pv');const p=b.scrollHeight>b.clientHeight?b:b.parentElement;p.scrollTop=300})()")
        before = M.evaluate(sc)
        v = box(1).input_value(); box(1).fill(v.replace('\n', ' ', 1)); M.wait_for_timeout(700)
        after = M.evaluate(sc)
        check('Edit slides: the page does not jump after a change', abs(after[1] - before[1]) < 40, (before, after))
        M.click('#cutReset'); M.wait_for_timeout(200); M.click('#cutDone'); M.wait_for_timeout(200)
    step('size keys', size_keys)

    def stage_chords():
        now2 = int(time.time() * 1000)
        api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [{'kind': 'song', 'id': 'ch1', 'data': {'id': 'ch1', 'title': 'Chord Song', 'key': 'G', 'body': 'Verse:\n[G]Amazing grace how [C]sweet the [G]sound\nThat [G]saved a wretch like [D]me'}, 'updated': now2}]})
        M.wait_for_timeout(4000)
        M.click('.tabs [data-tab=songs]'); M.fill('#q', 'Chord Song'); M.wait_for_timeout(200); M.locator('#songl li').first.click(); M.wait_for_timeout(300)
        M.click('#editCuts'); M.wait_for_timeout(200)
        # "Amazing grace how sweet the sound": new line before "sweet" (word 3)
        box(0).fill('Amazing grace how\nsweet the sound\nThat saved a wretch like me'); M.wait_for_timeout(700); M.click('#cutDone')
        with M.expect_popup() as p2: M.click('#openStage')
        st = p2.value; st.set_viewport_size({'width': 1200, 'height': 700}); st.wait_for_timeout(500)
        M.locator('#pv .sl[data-i="0"]').click(); M.wait_for_timeout(700)
        txt = st.locator('.aw-st-cur').inner_text()
        lines_ = txt.split('\n')
        i = next(k for k, x in enumerate(lines_) if x.startswith('sweet'))
        check('Stage: chord C stays on "sweet" after the split', lines_[i - 1].startswith('C') and lines_[i].startswith('sweet the sound'), lines_)
        check('Stage: chord G stays on "Amazing"', any(x.startswith('Amazing grace how') for x in lines_) and lines_[lines_.index('Amazing grace how') - 1].startswith('G'), lines_)
        st.close()
        M.click('#editCuts'); M.click('#cutReset'); M.click('#cutDone')
        M.click('.tabs [data-tab=lineup]')
    step('stage chords', stage_chords)

    def topbar():
        fit = lambda: M.evaluate("document.querySelector('.top').dataset.fit")
        wide = fit(); M.set_viewport_size({'width': 1000, 'height': 800}); M.wait_for_timeout(500)
        narrow = fit(); M.set_viewport_size({'width': 1440, 'height': 800}); M.wait_for_timeout(500)
        check('Top bar: shrinks on a narrow window and comes back the same', int(narrow) > int(wide) and fit() == wide, (wide, narrow, fit()))
        check('Icon-only buttons keep a tooltip', M.locator('#lookBtn').get_attribute('title') in ('Look', 'Itsura'))
        h = M.evaluate("[document.querySelector('.top').offsetHeight, document.querySelector('.app').getBoundingClientRect().top]")
        check('Panes start right under the bar', abs(h[0] - h[1]) <= 1, h)
    step('top bar', topbar)
    print('ERRS', ERRS)
    print('==== %d passed, %d failed ====' % (sum(RES), len(RES) - sum(RES)))
    br.close()
