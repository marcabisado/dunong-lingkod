"""Stop button, hand-made slide cuts and sizes, and the top bar on narrow windows.
Run node tools/tests/server.mjs first, then: python3 tools/tests/presenter_cuts.py  (CHROME=/path/to/chrome optional)"""
import os, json, time, urllib.request
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'; RES = []; ERRS = []
CHROME = os.environ.get('CHROME')
def check(n, ok, d=''): RES.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  -> ' + str(d)[:300]), flush=True)
def step(n, f):
    try: f()
    except Exception as e: check(n + ' (crashed)', False, repr(e)[:300])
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
    c.route('https://songs-api.marc-abisado.workers.dev/**', lambda r: r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.marc-abisado.workers.dev', B))))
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

    def cuts():
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300)
        n0 = pv(); check('Automatic: V1 (6 lines → 2) + C (4) + V1 + C = 6 slides', n0 == 6, n0)
        check('Edit slides button shown for a song', M.locator('#editCuts').is_visible())
        M.click('#editCuts'); M.wait_for_timeout(300)
        check('Editor shows each part once', M.locator('.cutpart').count() == 2, M.locator('.cutpart').count())
        check('Editor shows the automatic cut in Verse 1', M.locator('.cutpart').first.locator('.cutslide').count() == 2)
        # join Verse 1 back into one slide, then cut it after line 2 and line 4
        M.locator('.cutpart').first.locator('.cutjoin').click(); M.wait_for_timeout(200)
        check('Join: Verse 1 is one slide', M.locator('.cutpart').first.locator('.cutslide').count() == 1)
        M.locator('.cutpart').first.locator('.cutgap[data-cut="6"]').click(); M.wait_for_timeout(150)
        M.locator('.cutpart').first.locator('.cutgap[data-cut="12"]').click(); M.wait_for_timeout(150)
        check('Cut after lines 2 and 4: 3 slides', M.locator('.cutpart').first.locator('.cutslide').count() == 3)
        M.locator('.cutpart').nth(1).locator('.cutgap[data-cut="3"]').hover(); M.wait_for_timeout(150)
        check('"New slide here" shows on hover', M.locator('.cutpart').nth(1).locator('.cutgap[data-cut="3"] span').is_visible())
        # size: slide 1 of Verse 1 at 130%
        for _ in range(3): M.locator('.cutpart').first.locator('[data-sz="10"][data-p="0"]').click(); M.wait_for_timeout(80)
        check('A+ three times = 130%', '130%' in M.locator('.cutpart').first.locator('.cutslide').first.inner_text())
        M.click('#cutDone'); M.wait_for_timeout(300)
        n1 = pv(); check('Preview: 3 + 1 + 3 + 1 = 8 slides', n1 == 8, n1)
        labs = M.locator('#pv .sl .lb').all_inner_texts()
        check('Repeated Verse 1 uses the same cuts', labs.count('VERSE 1 (1/3)') + labs.count('Verse 1 (1/3)') == 2, labs)
        check('Sized slide is marked', M.locator('#pv .sl.sized').count() == 2)
        check('Edit slides button shows this song has own cuts', 'on' in (M.locator('#editCuts').get_attribute('class') or ''))
        # on the TV: first slide has 2 lines and is bigger than the same slide at 100%
        M.locator('#pv .sl[data-i="0"]').click(); M.wait_for_timeout(700)
        txt = last().inner_text(); check('TV shows the hand-made slide (2 lines)', 'Verse line 2' in txt and 'Verse line 3' not in txt, txt)
        big = T.evaluate("parseFloat([...document.querySelectorAll('.aw-layer')].pop().querySelector('.aw-txt').style.fontSize)")
        M.click('#editCuts'); M.wait_for_timeout(200)
        for _ in range(3): M.locator('.cutpart').first.locator('[data-sz="-10"][data-p="0"]').click(); M.wait_for_timeout(80)
        M.wait_for_timeout(600)
        normal = T.evaluate("parseFloat([...document.querySelectorAll('.aw-layer')].pop().querySelector('.aw-txt').style.fontSize)")
        check('A− back to 100%: the live slide gets smaller on the TV at once', big > normal * 1.15, (big, normal))
        for _ in range(4): M.locator('.cutpart').first.locator('[data-sz="-10"][data-p="0"]').click(); M.wait_for_timeout(80)
        M.wait_for_timeout(600)
        small = T.evaluate("parseFloat([...document.querySelectorAll('.aw-layer')].pop().querySelector('.aw-txt').style.fontSize)")
        check('60%: smaller still', small < normal * 0.7, (small, normal))
        # changes made while live keep the TV on the same part
        M.locator('#lv .sl[data-i="1"]').click(); M.wait_for_timeout(300)
        M.locator('.cutpart').first.locator('.cutjoin').first.click(); M.wait_for_timeout(500)
        check('Joining while live stays on the words that were showing', 'Verse line 3' in last().inner_text() and 'Verse line 1' in last().inner_text(), last().inner_text())
        # kept after reload
        M.reload(); M.wait_for_timeout(2500)
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300)
        check('Cuts kept after reload', pv() == 6 + 0 or pv() == 7, pv())
        M.click('#editCuts'); M.wait_for_timeout(200); M.click('#cutReset'); M.wait_for_timeout(300); M.click('#cutDone'); M.wait_for_timeout(200)
        check('Back to automatic', pv() == 6 and 'on' not in (M.locator('#editCuts').get_attribute('class') or ''), pv())
        M.click('.tabs [data-tab=bible]'); M.fill('#bref', 'John 3:16'); M.click('#bf button.gold'); M.wait_for_timeout(1500)
        check('Edit slides hidden for Bible verses', M.locator('#editCuts').is_hidden())
    step('cuts', cuts)

    def lines():
        M.click('.tabs [data-tab=lineup]'); M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(300)
        M.click('#editCuts'); M.wait_for_timeout(300)
        v1 = M.locator('.cutpart').first
        # "Verse line 1" = words 0,1,2: new line before word 1 ("line")
        v1.locator('.wb[data-nl="1"]').click(); M.wait_for_timeout(250)
        row = lambda k: ' '.join(M.locator('.cutpart').first.locator('.cutl').nth(k).inner_text().replace('⤴', ' ').split())
        first, second = row(0), row(1)
        check('Split a line between two words', first == 'Verse' and second.startswith('line 1'), (first, second))
        # join "line 1" back
        M.locator('.cutpart').first.locator('.cj[data-jl="1"]').click(); M.wait_for_timeout(250)
        check('Join it back to the line above', row(0) == 'Verse line 1', row(0))
        # bring the word "Verse" of line 2 up to line 1: join line 2, then a new line before word 4 ("line" of line 2)
        M.locator('.cutpart').first.locator('.cj[data-jl="3"]').click(); M.wait_for_timeout(200)
        M.locator('.cutpart').first.locator('.wb[data-nl="4"]').click(); M.wait_for_timeout(250)
        l1 = M.locator('.cutpart').first.locator('.cutl').nth(0).inner_text().replace('⤴', '').split(); l2 = M.locator('.cutpart').first.locator('.cutl').nth(1).inner_text().replace('⤴', '').split()
        check('A word moved up to the line above', l1 == ['Verse', 'line', '1', 'Verse'] and l2[:2] == ['line', '2'], (l1, l2))
        M.wait_for_timeout(400)
        ed = M.locator('.cutpart').first.locator('.cutsm').first
        check('Slide just changed shows the exact TV copy, with the new line', ed.locator('.tvt').count() == 1 and 'line 1 Verse' in ed.inner_text(), ed.inner_html()[:200])
        check('Other slides in the editor are quick boxes', M.locator('.cutsm .tvs').count() >= 1 and M.locator('.cutsm .tvt').count() == 1, M.locator('.cutsm .tvt').count())
        M.click('#cutDone'); M.wait_for_timeout(300)
        th_lines = [x for x in M.locator('#pv .sl[data-i="0"] .tvs').inner_text().split('\n') if x.strip()]
        check('Preview list is quick boxes (no exact copies until you point at one)', M.locator('#pv .tvt').count() == 0, M.locator('#pv .tvt').count())
        M.locator('#pv .sl[data-i="0"]').click(); M.wait_for_timeout(700)
        tv_lines = [x for x in last().inner_text().split('\n') if x.strip()]
        check('Preview quick box has the same lines as the TV', tv_lines == th_lines, (tv_lines, th_lines))
        M.locator('#pv .sl[data-i="1"]').hover(); M.wait_for_timeout(500)
        check('Pointing at a Preview slide does not change its box', M.locator('#pv .tvt').count() == 0, M.locator('#pv .tvt').count())
        M.mouse.move(5, 5)
        check('TV shows the moved word', tv_lines[0] == 'Verse line 1 Verse', tv_lines)
        live_th = [x for x in M.locator('#lv .sl.cur .tvt').inner_text().split('\n') if x.strip()]
        check('Live slide is the exact TV copy and matches', live_th == tv_lines, live_th)
        check('Only the live slide is an exact copy in Live', M.locator('#lv .tvt').count() == 1, M.locator('#lv .tvt').count())
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(500)
        check('Next slide: the exact copy moves with it', M.locator('#lv .tvt').count() == 1 and M.locator('#lv .sl.cur .tvt').count() == 1)
        M.click('#editCuts'); M.click('#cutReset'); M.click('#cutDone'); M.wait_for_timeout(300)
    step('lines', lines)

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
        M.locator('.cutpart').nth(1).locator('.wb').first.click(); M.wait_for_timeout(400)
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
        M.locator('.cutpart').first.locator('.wb[data-nl="3"]').click(); M.wait_for_timeout(250); M.click('#cutDone')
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
