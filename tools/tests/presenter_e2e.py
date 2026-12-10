"""End-to-end check (run: node tools/tests/server.mjs, then python3 tools/tests/presenter_e2e.py) of Awitan Presenter and Awitan together, against the real worker.js (server.mjs on :8800)."""
import time, json, re, sys, urllib.request, traceback
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'
RES = []; ERRS = []
def check(name, ok, detail=''):
    RES.append((bool(ok), name, detail)); print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + str(detail)[:300]), flush=True)
def step(name, f):
    try: f()
    except Exception as e: check(name + ' (crashed)', False, repr(e)[:400]); traceback.print_exc()
def get(url): return urllib.request.urlopen(url).read().decode()
def api(path, key=None, method='GET', body=None):
    r = urllib.request.Request(B + path, method=method, data=json.dumps(body).encode() if body is not None else None, headers={'Content-Type': 'application/json', **({'Authorization': 'Bearer ' + key} if key else {})})
    return json.loads(urllib.request.urlopen(r).read())
def wait_for(f, t=12, iv=0.25):
    end = time.time() + t
    while time.time() < end:
        try:
            v = f()
            if v: return v
        except Exception: pass
        time.sleep(iv)
    return None
TODAY = time.strftime('%Y-%m-%d')
import os, tempfile
POSTER = os.path.join(tempfile.gettempdir(), 'awitan-test-poster.png')
CHROME = os.environ.get('CHROME')  # optional path to Chrome

def route(ctx):
    def h(r):
        u = r.request.url.replace('https://songs-api.dunong.org', B)
        try:
            resp = r.fetch(url=u)
            r.fulfill(response=resp)
        except Exception:
            try: r.abort()
            except Exception: pass
    ctx.route('https://songs-api.dunong.org/**', h)
def watch(pg, tag):
    pg.on('pageerror', lambda e: ERRS.append(f'{tag} PAGEERROR {e}'))
    pg.on('console', lambda m: ERRS.append(f'{tag} console.{m.type}: {m.text}') if m.type == 'error' and 'Failed to load resource' not in m.text and 'net::' not in m.text else None)
    return pg

SONGS = [
 ('Amazing Grace', 'John Newton', 'G', 'V1 V2 C', """Verse 1:
G             G7       C
Amazing grace how sweet the sound
G                     D
That saved a wretch like me
G               G7      C
I once was lost but now am found
G           D       G
Was blind but now I see

Verse 2:
G
'Twas grace that taught my heart to fear
D
And grace my fears relieved

Chorus:
C                              G
My chains are gone I've been set free
D                          G
My God my Savior has ransomed me
"""),
 ('Dakilang Pag-ibig', 'Born in Zion', 'D', '', """Verse:
D                  G
Dakilang pag-ibig sa akin ay ibinigay
A                 D
Ikaw ang aking buhay

Chorus:
G             A
Salamat Panginoon
G           A      D
Salamat sa Iyo
"""),
 ('Long Song', 'Test', 'C', '', """Verse 1:
Line one of the long verse
Line two of the long verse
Line three of the long verse
Line four of the long verse
Line five of the long verse
Line six of the long verse

Chorus:
Chorus line one
Chorus line two
"""),
]

with sync_playwright() as pw:
    br = pw.chromium.launch(**({'executable_path': CHROME} if CHROME else {}), args=['--autoplay-policy=no-user-gesture-required'])
    # ---------- the song leader: Awitan ----------
    cL = br.new_context(viewport={'width': 1280, 'height': 860}); route(cL)
    cL.add_init_script("""try{if(location.pathname.startsWith('/songs')&&!localStorage.getItem('songs-prefs'))localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'full',myName:'Tester',nameAsked:1}))}catch(e){}""")
    L = watch(cL.new_page(), 'AWITAN')
    L.goto(B + '/songs/#/team'); L.wait_for_timeout(1200)
    TEAM = {}
    def make_team():
        L.fill('#mk input[name=n]', 'Zion Worship Team')
        c = L.locator('#mk input[name=c]')
        if c.is_checked(): c.uncheck()
        L.click('#mk button.btn')
        L.wait_for_timeout(500)
        if L.locator('#dlg [data-a=yes]').count(): L.locator('#dlg [data-a=yes]').click()  # "make a new team?" confirm
        team_link = lambda: L.evaluate("([...document.querySelectorAll('.linkbox input')].map(i=>i.value).find(v=>v.includes('/songs/#join='))||'')")
        ok = wait_for(lambda: 'join=' in team_link())
        check('Awitan: team created', ok)
        L.wait_for_timeout(600)
        if L.locator('#dlg[open] [data-a=no]').count(): L.locator('#dlg [data-a=no]').click(); L.wait_for_timeout(300)  # 'save your editor link' reminder
        link = team_link()
        m = re.search(r'join=(\w+)\.(\w+)', link); TEAM['id'], TEAM['key'] = m.group(1), m.group(2)
        pl = L.locator('#presLink input')
        wait_for(lambda: '/presenter/#join=' in pl.input_value())
        check('Awitan Team page: Presenter link shown', '/presenter/#join=' in pl.input_value(), pl.input_value())
        TEAM['plink'] = pl.input_value()
        pk = re.search(r'join=(\w+)\.(\w+)', TEAM['plink'])
        role = api(f"/api/t/{TEAM['id']}/sync", pk.group(2), 'POST', {'since': 0, 'changes': []}).get('role') if pk else None
        check('Presenter link from the editor carries the worship team key, not the editor key', pk and pk.group(1) == TEAM['id'] and pk.group(2) != TEAM['key'] and role == 'team', (TEAM['plink'], role))
    step('make team', make_team)

    IDS = {}
    def add_song(t, a, k, flow, body):
        L.goto(B + '/songs/#/edit/new'); L.wait_for_timeout(500)
        L.fill('#ef input[name=title]', t); L.fill('#ef input[name=artist]', a)
        L.select_option('#ef select[name=key]', k)
        if flow: L.fill('#ef input[name=flow]', flow)
        L.fill('#ef textarea[name=body]', body)
        L.locator('#ef button[type=submit]').last.click(); L.wait_for_timeout(600)
        m = re.search(r'#/song/(\w+)', L.url); IDS[t] = m.group(1) if m else None
    def add_songs():
        for s in SONGS: add_song(*s)
        check('Awitan: 3 songs saved', all(IDS.values()), IDS)
    step('add songs', add_songs)

    def make_lineup():
        L.goto(B + '/songs/#/sets'); L.wait_for_timeout(400)
        L.click('[data-act=new]'); L.wait_for_timeout(400)
        TEAM['set'] = re.search(r'#/set/(\w+)', L.url).group(1)
        L.fill('#sn', 'Sunday Service'); L.fill('#sd', TODAY); L.locator('#sd').dispatch_event('change')
        L.click('[data-act=add]'); L.wait_for_timeout(300)
        for t in ['Amazing Grace', 'Dakilang Pag-ibig', 'Long Song']:
            L.locator('#pl li', has_text=t).locator('input').check()
        L.click('#dlg [data-a=ok]'); L.wait_for_timeout(300)
        L.select_option('select[data-act=ik][data-i="0"]', 'A'); L.wait_for_timeout(2500)
        check('Awitan: lineup with 3 songs', L.locator('#setl li').count() == 3)
        st = api(f"/api/t/{TEAM['id']}/sync", TEAM['key'], 'POST', {'since': 0, 'changes': []})
        sets = [i for i in st['items'] if i['kind'] == 'set']
        check('Server has the lineup (Awitan synced it)', sets and len(sets[0]['data']['items']) == 3 and sets[0]['data']['items'][0]['key'] == 'A', sets[:1])
    step('make lineup', make_lineup)

    # ---------- the media laptop: Presenter, joined with the Presenter link ----------
    cM = br.new_context(viewport={'width': 1440, 'height': 900}); route(cM)
    M = watch(cM.new_page(), 'PRESENTER')
    def join():
        M.goto(TEAM['plink'].replace('https://agapay.dunong.org', B)); M.wait_for_timeout(2500)
        check('Presenter: help shows on first visit', M.locator('#hOk').count() == 1)
        M.click('#hOk')
        check('Presenter: joined team from link', M.locator('#src').input_value() == TEAM['id'], M.locator('#src').input_value())
        check('Presenter: team name shown', 'Zion Worship Team' in M.locator('#src option:checked').inner_text(), M.locator('#src option:checked').inner_text())
        check('Presenter: link removed from the address bar', 'join=' not in M.url, M.url)
        check('Presenter: today\'s lineup picked', M.locator('#setSel').input_value() == TEAM['set'])
        names = M.locator('#lineup li .t b').all_inner_texts()
        check('Presenter: lineup order', names == ['Amazing Grace', 'Dakilang Pag-ibig', 'Long Song'], names)
        check('Presenter: lineup key A shown for item 1', M.locator('#lineup li[data-i="0"] .k').inner_text() == 'A')
        check('Presenter: sync status OK', 'err' not in (M.locator('#sync').get_attribute('class') or ''), M.locator('#sync').get_attribute('class'))
    step('join', join)

    def slides():
        M.click('#lineup li[data-i="2"]'); M.wait_for_timeout(300)
        n = M.locator('#pv .sl').count()
        check('Long Song: 6-line verse split in 2 slides + chorus = 3', n == 3, n)
        labs = M.locator('#pv .sl .lb').all_inner_texts()
        check('Split slide labels', labs[:2] == ['VERSE 1 (1/2)', 'VERSE 1 (2/2)'] or labs[:2] == ['Verse 1 (1/2)', 'Verse 1 (2/2)'], labs)
        M.click('#lineup li[data-i="0"]'); M.wait_for_timeout(300)
        n = M.locator('#pv .sl').count()
        check('Amazing Grace in its order V1 V2 C = 3 slides', n == 3, n)
        check('Preview title shows key A', 'Key A' in M.locator('#pvTitle').inner_text(), M.locator('#pvTitle').inner_text())
        check('First slide has song info', 'Amazing Grace · John Newton' in M.locator('#pv .sl[data-i="0"]').inner_text())
    step('slides', slides)

    S = {}
    def screens():
        with M.expect_popup() as p: M.click('#openTV')
        S['tv'] = tv = watch(p.value, 'TV'); tv.set_viewport_size({'width': 1280, 'height': 720}); tv.wait_for_timeout(800)
        check('TV window: full-screen prompt', tv.locator('#go').is_visible())
        tv.click('#go'); tv.wait_for_timeout(200)
        with M.expect_popup() as p: M.click('#openStage')
        S['st'] = st = watch(p.value, 'STAGE'); st.set_viewport_size({'width': 1280, 'height': 720}); st.wait_for_timeout(600); st.click('#go')
        M.click('#pv .sl[data-i="0"]'); M.wait_for_timeout(700)
        tvt = tv.locator('.aw-layer').last.inner_text()
        check('TV shows verse 1', 'Amazing grace how sweet the sound' in tvt, tvt)
        check('TV shows song info footer', 'Amazing Grace · John Newton' in tvt, tvt)
        check('Mirror shows ON TV', M.locator('#mstat').inner_text() in ('ON TV', 'NASA TV'), M.locator('#mstat').inner_text())
        stt = st.locator('.aw-stage').inner_text()
        check('Stage: chords transposed G→A', re.search(r'\bA\s+A7\s+D\b', stt) is not None, stt[:200])
        check('Stage: title, key and position', 'Amazing Grace' in stt and '1/3' in stt, stt[:120])
        check('Stage: next part shown', 'VERSE 2' in stt.upper(), stt[-160:])
    step('screens', screens)

    def livestream():
        M.click('#outBtn'); M.wait_for_timeout(500)
        url = M.locator('#outUrl').input_value()
        check('Livestream: browser source link made', '/presenter/screen/?out=' in url, url)
        check('Livestream: sending is on', M.locator('#outOn').is_checked())
        cO = br.new_context(viewport={'width': 1920, 'height': 1080}); route(cO); O = watch(cO.new_page(), 'OBS')
        O.goto(url); M.click('#dlgIn #outOk'); M.click('#pv .sl[data-i="1"]')
        ok = wait_for(lambda: 'mortal' in O.locator('body').inner_text().lower() or 'twas grace' in O.locator('body').inner_text().lower(), 15)
        check('Livestream (OBS link): shows the slide on the TV', ok, O.locator('body').inner_text()[:160])
        info = O.evaluate("""()=>{const s=document.querySelector('.aw-scr');return [getComputedStyle(document.body).backgroundColor,s&&s.className,s&&s.dataset.pos,getComputedStyle(s).backgroundColor]}""")
        check('Livestream (OBS link): see-through and low on the screen', info[0] in ('rgba(0, 0, 0, 0)', 'transparent') and 'stream' in info[1] and info[2] == 'bottom' and info[3] in ('rgba(0, 0, 0, 0)', 'transparent'), info)
        check('Livestream (OBS link): no song footer, no click prompt', 'John Newton' not in O.locator('body').inner_text() and not O.locator('#go').is_visible(), O.locator('body').inner_text()[:200])
        M.click('#bBlack'); ok = wait_for(lambda: O.locator('.aw-layer').last.inner_text().strip() == '', 12)
        check('Livestream (OBS link): blank TV clears the words', ok, O.locator('.aw-layer').last.inner_text()[:80])
        M.click('#bBlack'); ok = wait_for(lambda: O.locator('.aw-layer').last.inner_text().strip() != '', 12)
        check('Livestream (OBS link): words come back', ok)
        M.click('#outBtn'); M.wait_for_timeout(300)
        check('Livestream look: preview shows words', M.locator('#outPv .aw-txt').count() >= 1)
        M.select_option('#dlgIn select[data-o=rows]', '1'); M.select_option('#dlgIn select[data-o=pos]', 'top'); M.select_option('#dlgIn select[data-o=band]', 'full')
        js = "()=>{const s=document.querySelector('.aw-scr');const L=[...document.querySelectorAll('.aw-layer')].pop();return [s.dataset.pos,s.dataset.band,L.querySelectorAll('.aw-txt .l').length,L.innerText]}"
        ok = wait_for(lambda: O.evaluate(js)[:3] == ['top', 'full', 1], 12)
        check('Livestream look: one line, at the top, full band', ok, O.evaluate(js))
        tvp = S['tv'].evaluate("document.querySelector('.aw-scr').dataset.pos")
        check('Livestream look: the church TV keeps its own look', tvp != 'top', tvp)
        M.select_option('#dlgIn select[data-o=rows]', 'slide'); M.select_option('#dlgIn select[data-o=pos]', 'bottom'); M.select_option('#dlgIn select[data-o=band]', 'box')
        with M.expect_popup() as p: M.click('#outWin')
        W = watch(p.value, 'STREAMWIN'); W.wait_for_timeout(900)
        bg = W.evaluate("getComputedStyle(document.body).backgroundColor")
        wt = W.locator('.aw-layer').last.inner_text()
        check('Livestream window: green for chroma key, same words', bg == 'rgb(0, 177, 64)' and wt.strip() != '' and 'John Newton' not in wt, (bg, wt[:80]))
        M.click('#dlgIn #outOk'); W.close(); cO.close(); M.click('#pv .sl[data-i="0"]'); M.wait_for_timeout(700)
    step('livestream', livestream)

    def live_edit():
        tv = S['tv']
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(300)  # on Verse 2
        # the song leader fixes a word in verse 2 while it is on the TV
        L.goto(B + f"/songs/#/edit/{IDS['Amazing Grace']}"); L.wait_for_timeout(500)
        body = L.locator('#ef textarea[name=body]').input_value()
        check('Awitan editor shows chords above lyrics', 'G             G7       C' in body or re.search(r'^G\s+G7\s+C', body, re.M), body[:120])
        L.fill('#ef textarea[name=body]', body.replace("'Twas grace that taught my heart to fear", "'Twas grace that taught my heart to trust"))
        t0 = time.time(); L.locator('#ef button[type=submit]').last.click()
        got = wait_for(lambda: 'heart to trust' in tv.locator('.aw-layer').last.inner_text(), 15)
        check(f'Live edit reached the TV ({time.time()-t0:.1f}s)', got and time.time() - t0 < 10)
        check('TV stayed on Verse 2', M.locator('#lv .sl.cur .lb').inner_text().upper().startswith('VERSE 2'), M.locator('#lv .sl.cur').inner_text())
        check('Toast says updated from Awitan', 'Amazing Grace' in M.locator('#toast').inner_text(), M.locator('#toast').inner_text())
    step('live edit', live_edit)

    def lineup_changes():
        L.goto(B + f"/songs/#/set/{TEAM['set']}"); L.wait_for_timeout(500)
        L.click('[data-act=up][data-i="2"]'); t0 = time.time()
        ok = wait_for(lambda: M.locator('#lineup li .t b').all_inner_texts() == ['Amazing Grace', 'Long Song', 'Dakilang Pag-ibig'], 15)
        check(f'Reorder reached the Presenter ({time.time()-t0:.1f}s)', ok, M.locator('#lineup li .t b').all_inner_texts())
        check('Live song still marked in the lineup', M.locator('#lineup li.on .t b').inner_text() == 'Amazing Grace')
        M.click('#nextItem'); M.wait_for_timeout(500)
        check('Next song follows the new order', 'Long Song' in M.locator('#lvTitle').inner_text(), M.locator('#lvTitle').inner_text())
        # key change in Awitan
        L.select_option('select[data-act=ik][data-i="1"]', 'D')
        ok = wait_for(lambda: M.locator('#lineup li[data-i="1"] .k').inner_text() == 'D', 15)
        check('Key change reached the Presenter', ok)
        stt = wait_for(lambda: 'D' == S['st'].locator('.aw-st-top .k').inner_text() and S['st'].locator('.aw-st-top .k').inner_text(), 6)
        check('Stage key follows the live song key change', stt, S['st'].locator('.aw-st-top').inner_text())
        # remove a song from the lineup
        L.click('[data-act=rm][data-i="2"]')
        ok = wait_for(lambda: M.locator('#lineup li').count() == 2, 15)
        check('Removed song leaves the Presenter lineup', ok, M.locator('#lineup li .t b').all_inner_texts())
        # add it back
        L.click('[data-act=add]'); L.wait_for_timeout(300); L.locator('#pl li', has_text='Dakilang').locator('input').check(); L.click('#dlg [data-a=ok]')
        ok = wait_for(lambda: M.locator('#lineup li').count() == 3, 15)
        check('Added song reaches the Presenter', ok)
    step('lineup changes', lineup_changes)

    def new_lineup():
        L.goto(B + '/songs/#/sets'); L.wait_for_timeout(300); L.click('[data-act=new]'); L.wait_for_timeout(300)
        L.fill('#sn', 'Youth Night'); L.wait_for_timeout(300)
        ok = wait_for(lambda: any('Youth Night' in o for o in M.locator('#setSel option').all_inner_texts()), 15)
        check('New lineup appears in the Presenter list', ok, M.locator('#setSel option').all_inner_texts())
        check('Presenter stays on today\'s lineup', M.locator('#setSel').input_value() == TEAM['set'])
    step('new lineup', new_lineup)

    def edit_lineup():
        names = lambda: M.locator('#lineup li .t b').all_inner_texts()
        def aw():  # what Awitan shows after it opens (it checks the server when opened, and once a minute while open)
            L.goto(B + f"/songs/#/set/{TEAM['set']}"); L.reload(); L.wait_for_timeout(1500)
            return L.locator('#setl li .t').all_inner_texts()
        def server_order():
            st = api(f"/api/t/{TEAM['id']}/sync", TEAM['key'], 'POST', {'since': 0, 'changes': []})
            sets = {i['id']: i for i in st['items'] if i['kind'] == 'set'}
            titles = {i['id']: i['data'].get('title') for i in st['items'] if i['kind'] == 'song' and not i['deleted']}
            return [titles.get(x.get('song')) for x in sets[TEAM['set']]['data']['items'] if titles.get(x.get('song'))]
        start = names()
        M.locator('#lineup li[data-i="1"]').click(); M.wait_for_timeout(150); M.locator('#lineup [data-up="1"]').click(); M.wait_for_timeout(300)
        check('↑ moves a song up in the Presenter', names()[0] == start[1] and names()[1] == start[0], (start, names()))
        ok = wait_for(lambda: server_order() == names(), 6, 0.3)
        check('Reorder from the Presenter saved on the team server', ok, (server_order(), names()))
        ok = wait_for(lambda: [x.split('\n')[0] for x in aw()] == names(), 12, 1)
        check('Reorder from the Presenter shows in Awitan', ok, (aw(), names()))
        src = M.locator('#lineup li[data-i="0"]'); dst = M.locator('#lineup li[data-i="2"]')
        b = dst.bounding_box(); src.drag_to(dst, target_position={'x': 20, 'y': b['height'] - 4}); M.wait_for_timeout(400)
        check('Drag a song to the bottom', names()[2] == start[1], names())
        M.locator('#lineup li[data-i="2"]').focus(); M.keyboard.press('Alt+ArrowUp'); M.wait_for_timeout(300)
        check('Alt+↑ moves the focused row up', names()[1] == start[1], names())
        before = names()
        M.locator('#lineup li[data-i="0"]').click(); M.wait_for_timeout(150); M.locator('#lineup [data-rm="0"]').click(); M.wait_for_timeout(300)
        check('✕ removes from the lineup', len(names()) == len(before) - 1)
        M.click('#tAct'); M.wait_for_timeout(300)
        check('Undo puts it back in place', names() == before, (before, names()))
        M.click('.tabs [data-tab=songs]'); M.fill('#q', 'Dakilang'); M.wait_for_timeout(200)
        M.locator('#songl li').first.locator('[data-add]').click(); M.wait_for_timeout(300)
        M.fill('#q', ''); M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(200)
        check('Songs tab ＋ Lineup adds the song at the end', names()[-1] == 'Dakilang Pag-ibig' and len(names()) == len(before) + 1, names())
        ok = wait_for(lambda: server_order() == names(), 6, 0.3)
        check('Added song saved on the team server', ok, (server_order(), names()))
        ok = wait_for(lambda: [x.split('\n')[0] for x in aw()] == names(), 12, 1)
        check('Added song shows in Awitan', ok, (aw(), names()))
        # put the lineup back the way the later steps expect
        M.locator('#lineup li').last.click(); M.wait_for_timeout(150); M.locator(f'#lineup [data-rm="{len(names())-1}"]').click(); M.wait_for_timeout(300)
        while names() != start:
            cur = names(); i = cur.index(start[0]) if cur[0] != start[0] else cur.index(start[1])
            M.locator(f'#lineup li[data-i="{i}"]').click(); M.wait_for_timeout(150); M.locator(f'#lineup [data-up="{i}"]').click(); M.wait_for_timeout(250)
        wait_for(lambda: server_order() == start, 6, 0.3); aw()
        L.goto(B + '/songs/#/songs'); L.wait_for_timeout(300)
    step('edit lineup', edit_lineup)

    def small_group():
        now = int(time.time() * 1000)
        api(f"/api/t/{TEAM['id']}/sync", TEAM['key'], 'POST', {'since': 0, 'changes': [
            {'kind': 'grp', 'id': 'g1', 'data': {'id': 'g1', 'name': 'Cell Group Biyernes', 'updated': now}, 'updated': now},
            {'kind': 'set', 'id': 'gset1', 'data': {'id': 'gset1', 'name': 'Friday worship', 'date': TODAY, 'grp': 'g1', 'items': [{'song': IDS['Long Song'], 'key': '', 'note': ''}], 'updated': now + 5}, 'updated': now + 5}]})
        ok = wait_for(lambda: M.locator('#setSel optgroup[label="Cell Group Biyernes"] option').count() == 1, 15)
        check('Small group lineup listed under its group', ok, M.locator('#setSel').inner_html()[:300])
        check('Church TV stays on the worship team lineup', M.locator('#setSel').input_value() == TEAM['set'])
        cZ = br.new_context(); route(cZ); Z = watch(cZ.new_page(), 'PRESENTER-FRESH')
        Z.goto(B + f"/presenter/#join={TEAM['id']}.{TEAM['key']}"); Z.wait_for_timeout(2500)
        check('Fresh Presenter picks the worship team lineup, not the small group one', Z.locator('#setSel').input_value() == TEAM['set'], Z.locator('#setSel').input_value())
        cZ.close()
    step('small group', small_group)

    def follow():
        M.click('#lineup li[data-i="0"] [data-go]'); M.wait_for_timeout(300)
        M.click('#phonesBtn'); M.wait_for_selector('#phOk'); M.click('#phOk'); M.wait_for_timeout(1500)  # opening Phones turns following on
        sh = api(f"/api/t/{TEAM['id']}/shares", TEAM['key'])['shares']
        sid = [x['sid'] for x in sh if x['ref'] == TEAM['set']]
        check('Phones follow made the lineup link', sid, sh)
        cP = br.new_context(viewport={'width': 390, 'height': 800}); route(cP)
        P = watch(cP.new_page(), 'PHONE'); S['P'] = P
        P.goto(B + '/songs/live/#' + sid[0]); P.wait_for_timeout(2500)
        M.click('#lv .sl[data-i="2"]')  # chorus of Amazing Grace
        ok = wait_for(lambda: 'My chains are gone' in P.locator('.sec.cur').inner_text(), 30, 0.5)
        check('Phone highlights the part on the TV (chorus)', ok, P.locator('.sec.cur').count() and P.locator('.sec.cur').inner_text()[:80])
        M.click('#nextItem')
        ok = wait_for(lambda: 'Long Song' in P.locator('.sec.cur').evaluate("e=>e.closest('article').querySelector('h2').textContent"), 30, 0.5)
        check('Phone follows to the next song', ok)
        M.keyboard.press('2')
        ok = wait_for(lambda: P.locator('.sec.cur').inner_text().startswith('Verse 1') or 'Line five' in P.locator('.sec.cur').inner_text(), 3, 0.3)
        check('Second part of a split verse does not move the phone highlight (same part)', ok)
        M.click('#phonesBtn'); M.wait_for_selector('#phFol'); M.uncheck('#phFol'); M.click('#phOk'); M.wait_for_timeout(800)
        lv = json.loads(get(B + '/__log'))
        offs = [x for x in lv if x.get('b') and '"on":false' in x['b']]
        check('Turning Phones follow off tells phones', offs, lv[-3:])
    step('phones follow', follow)

    def phones_button():
        M.click('#phonesBtn'); ok = wait_for(lambda: M.locator('#phUrl').count() == 1, 8)
        check('📱 Phones: shows the lineup link', ok)
        url = M.locator('#phUrl').input_value()
        sh = api(f"/api/t/{TEAM['id']}/shares", TEAM['key'])['shares']; sid = [x['sid'] for x in sh if x['ref'] == TEAM['set']]
        check('Same link as Awitan\'s Send to group', url.endswith('/songs/live/#' + sid[0]) and len(sid) == 1, (url, sid))
        check('QR code shown', M.locator('#dlgIn .qrw svg').count() == 1)
        check('Phones follow turned on (button lit)', M.locator('#phFol').is_checked() and M.locator('#phonesBtn').get_attribute('aria-pressed') == 'true')
        M.click('#phTV'); M.wait_for_timeout(700)
        tvq = S['tv'].locator('.aw-layer').last
        check('QR code on the TV with words', tvq.locator('.aw-qr img').count() == 1 and 'Scan' in tvq.inner_text(), tvq.inner_text())
        cQ = br.new_context(viewport={'width': 390, 'height': 800}); route(cQ); Q = watch(cQ.new_page(), 'PHONE2')
        Q.goto(url); Q.wait_for_timeout(2500)
        check('The link opens the lineup on a phone', 'Amazing Grace' in Q.locator('body').inner_text())
        cQ.close()
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(300)
        M.click('#phonesBtn'); M.wait_for_selector('#phFol'); M.uncheck('#phFol'); M.click('#phOk'); M.wait_for_timeout(500)
    step('phones button', phones_button)

    def bible():
        M.click('.tabs [data-tab=bible]')
        cases = [('John 3:16-18', 'kjv', 'For God so loved the world', 'John 3:16'), ('Juan 3:16', 'abtag', 'Sapagka', 'Juan 3:16'),
                 ('1 Cor 13:4-7', 'bsb', 'Love is patient', '1 Corinthians 13:4'), ('Psalm 23', 'kjv', 'is my shepherd', 'Psalm 23:1'),
                 ('Awit 23:1', 'abtag', 'Panginoon', 'Awit 23:1'), ('John 3:36-4:2', 'kjv', '', 'John 3:36–4:2'), ('Unang Corinto 13:4', 'abtag', '', '1 Corinto 13:4')]
        for ref, ver, text, title in cases:
            M.fill('#bref', ref); M.select_option('#bver', ver); M.click('#bf button.gold'); M.wait_for_timeout(1800)
            pv = M.locator('#pv').inner_text(); tt = M.locator('#pvTitle').inner_text()
            check(f'Bible {ref} ({ver})', (text in pv) and tt.startswith(title), (tt, pv[:100], M.locator('#bmsg').inner_text()))
        M.fill('#bref', 'Hezekiah 3:16'); M.click('#bf button.gold'); M.wait_for_timeout(500)
        check('Bad reference message', 'could not read' in M.locator('#bmsg').inner_text().lower() or 'hindi ko' in M.locator('#bmsg').inner_text().lower(), M.locator('#bmsg').inner_text())
        check('Recent verses list', M.locator('#brec li').count() >= 5, M.locator('#brec li').count())
        M.locator('#brec li').first.locator('[data-go]').click(); M.wait_for_timeout(1500)
        check('Recent verse goes live', S['tv'].locator('.aw-ref').count() > 0)
        M.select_option('#bvps', '1'); M.fill('#bref', 'John 3:16-18'); M.select_option('#bver', 'kjv'); M.click('#bf button.gold'); M.wait_for_timeout(1500)
        check('1 verse per slide = 3 slides', M.locator('#pv .sl').count() == 3, M.locator('#pv .sl').count())
        M.select_option('#bvps', '0'); M.click('#bf button.gold'); M.wait_for_timeout(800)
        M.click('#pv .sl[data-i="0"]'); M.wait_for_timeout(600)
        check('Bible on TV with reference', 'John 3:16' in S['tv'].locator('.aw-layer').last.inner_text())
    step('bible', bible)

    def songs_tab():
        M.click('.tabs [data-tab=songs]')
        check('Songs tab lists 3', M.locator('#songl li').count() == 3, M.locator('#songl li').count())
        M.fill('#q', 'salamat'); M.wait_for_timeout(200)
        check('Search finds by lyrics', M.locator('#songl li .t b').all_inner_texts() == ['Dakilang Pag-ibig'], M.locator('#songl li .t b').all_inner_texts())
        M.locator('#songl li').first.locator('[data-go]').click(); M.wait_for_timeout(500)
        check('Song from Songs tab goes live', 'Dakilang' in M.locator('#lvTitle').inner_text())
        check('Not-in-lineup song: no Next song button', M.locator('#nextItem').is_hidden())
        M.fill('#q', 'zzzz'); M.wait_for_timeout(200)
        check('Search with no match shows empty note', M.locator('#songl .empty').count() == 1)
        M.fill('#q', '')
    step('songs tab', songs_tab)

    def more_tab():
        tv = S['tv']
        M.click('.tabs [data-tab=more]')
        M.fill('#annT', 'Fellowship Lunch'); M.fill('#annB', 'After the service\n\nBring a friend!'); M.click('#annF button.gold'); M.wait_for_timeout(300)
        check('Announcement makes 2 slides', M.locator('#pv .sl').count() == 2, M.locator('#pv .sl').count())
        M.click('#pv .sl[data-i="1"]'); M.wait_for_timeout(600)
        check('Announcement slide 2 on TV with title', 'Fellowship Lunch' in tv.locator('.aw-layer').last.inner_text() and 'Bring a friend' in tv.locator('.aw-layer').last.inner_text(), tv.locator('.aw-layer').last.inner_text())
        M.locator('[data-edit]').first.click(); M.fill('#annT', 'Fellowship Dinner'); M.click('#annF button.gold'); M.wait_for_timeout(300)
        check('Announcement edited (no duplicate)', M.locator('li[data-x]').count() == 1 and 'Dinner' in M.locator('li[data-x]').inner_text())
        # countdown by minutes
        M.fill('#cdM', '2'); M.fill('#cdL', 'Starting soon'); M.click('#cdGo'); M.wait_for_timeout(1300)
        t = tv.locator('.aw-cd').inner_text()
        check('Countdown 2 min on TV', t in ('2:00', '1:59', '1:58'), t)
        # countdown until a time 10 minutes from now
        tm = time.strftime('%H:%M', time.localtime(time.time() + 600))
        M.fill('#cdU', tm); M.click('#cdGo'); M.wait_for_timeout(1300)
        t = tv.locator('.aw-cd').inner_text()
        check('Countdown until a time', t.startswith('9:') or t.startswith('10:'), (tm, t))
        M.fill('#cdU', '')
        # notice
        M.fill('#ntx', 'Please silence your phones'); M.click('#ntGo'); M.wait_for_timeout(400)
        check('Notice on TV', tv.locator('.aw-notice.on').count() == 1 and 'silence' in tv.locator('.aw-notice').inner_text())
        M.click('#ntGo'); M.wait_for_timeout(400)
        check('Notice stops', tv.locator('.aw-notice.on').count() == 0)
        # picture (Media tab)
        from PIL import Image
        if not os.path.exists(POSTER): Image.new('RGB', (800, 450), (200, 60, 60)).save(POSTER)
        M.click('.tabs [data-tab=media]'); M.set_input_files('#mIn', POSTER); M.wait_for_timeout(1200)
        check('Picture added in Media', M.locator('#mlist li').count() == 1)
        M.locator('#mlist li [data-go]').first.click(); M.wait_for_timeout(900)
        check('Picture on TV', (tv.locator('.aw-layer').last.locator('img').get_attribute('src') or '').startswith('blob:'))
        M.locator('#mlist li [data-del]').first.click(); M.click('#dYes'); M.wait_for_timeout(300)
        check('Picture removed', M.locator('#mlist li').count() == 0)
        M.click('.tabs [data-tab=more]')
        # blank
        M.locator('li[data-blank] [data-go]').click(); M.wait_for_timeout(600)
        check('Blank slide: no text on TV', tv.locator('.aw-layer').last.inner_text().strip() == '')
    step('more tab', more_tab)

    def controls():
        tv = S['tv']
        M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(200)
        M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(400)
        M.locator('body').click(position={'x': 700, 'y': 600})
        for k, cls, name in [('b', '.aw-black.on', 'B black'), ('h', None, 'H hide text'), ('l', None, 'L logo')]:
            M.keyboard.press(k); M.wait_for_timeout(500)
            if k == 'b': check(name, tv.locator('.aw-black.on').count() == 1 and M.locator('#bBlack').get_attribute('aria-pressed') == 'true')
            if k == 'h': check(name, tv.locator('.aw-black.on').count() == 0 and tv.locator('.aw-layer').last.inner_text().strip() == '' and M.locator('#bClear').get_attribute('aria-pressed') == 'true', tv.locator('.aw-layer').last.inner_text())
            if k == 'l': check(name, M.locator('#bLogo').get_attribute('aria-pressed') == 'true')
        M.keyboard.press('Escape'); M.wait_for_timeout(500)
        check('Esc back to lyrics', 'Amazing grace' in tv.locator('.aw-layer').last.inner_text() and M.locator('#bLogo').get_attribute('aria-pressed') == 'false', tv.locator('.aw-layer').last.inner_text())
        M.keyboard.press('b'); M.wait_for_timeout(200); M.keyboard.press('b'); M.wait_for_timeout(500)
        check('B again shows lyrics', tv.locator('.aw-black.on').count() == 0)
        M.keyboard.press('c'); M.wait_for_timeout(400)
        check('C goes to chorus', 'My chains' in tv.locator('.aw-layer').last.inner_text())
        M.keyboard.press('1'); M.wait_for_timeout(400)
        check('1 goes to first part', 'Amazing grace' in tv.locator('.aw-layer').last.inner_text())
        M.keyboard.press('End'); M.wait_for_timeout(300); check('End = last slide', M.locator('#lv .sl.cur').get_attribute('data-i') == '2')
        M.keyboard.press('Home'); M.wait_for_timeout(300); check('Home = first slide', M.locator('#lv .sl.cur').get_attribute('data-i') == '0')
        M.keyboard.press('ArrowLeft'); M.wait_for_timeout(300)
        check('Back at first song: stays (no song before)', 'Amazing Grace' in M.locator('#lvTitle').inner_text())
        M.keyboard.press('End'); M.keyboard.press('PageDown'); M.wait_for_timeout(400)
        check('Next after last slide goes to next song', 'Long Song' in M.locator('#lvTitle').inner_text(), M.locator('#lvTitle').inner_text())
        M.keyboard.press('PageUp'); M.wait_for_timeout(400)
        check('Back from first slide goes to previous song last slide', 'Amazing Grace' in M.locator('#lvTitle').inner_text() and M.locator('#lv .sl.cur').get_attribute('data-i') == '2', (M.locator('#lvTitle').inner_text(), M.locator('#lv .sl.cur').get_attribute('data-i')))
        tv.keyboard.press('Home'); M.wait_for_timeout(400)
        check('Keys pressed in the TV window work', M.locator('#lv .sl.cur').get_attribute('data-i') == '0')
        tv.keyboard.press(' '); M.wait_for_timeout(400)
        check('Space in TV window = next', M.locator('#lv .sl.cur').get_attribute('data-i') == '1')
        M.click('#prev'); M.wait_for_timeout(300); check('Back button', M.locator('#lv .sl.cur').get_attribute('data-i') == '0')
        M.click('#next'); M.wait_for_timeout(300); check('Next button', M.locator('#lv .sl.cur').get_attribute('data-i') == '1')
        M.fill('#stageMsg', 'Repeat chorus'); M.press('#stageMsg', 'Enter'); M.wait_for_timeout(400)
        check('Stage message', 'Repeat chorus' in S['st'].locator('.aw-st-msgr').inner_text())
        M.fill('#stageMsg', 'b'); M.wait_for_timeout(300)
        check('Typing B in a text box does not black the TV', tv.locator('.aw-black.on').count() == 0)
        M.click('#stageClr'); M.wait_for_timeout(300)
        check('Stage message cleared', S['st'].locator('.aw-st-msgr').inner_text().strip() == '')
    step('controls', controls)

    def look():
        tv = S['tv']
        M.locator('#lineup li[data-i="1"] [data-go]').click(); M.wait_for_timeout(400)  # Long Song verse part 1
        M.click('#lookBtn'); M.wait_for_timeout(400)
        M.select_option('#dlgIn [data-k=font]', 'lora'); M.wait_for_timeout(400)
        ff = tv.locator('.aw-txt').last.evaluate('e=>getComputedStyle(e).fontFamily')
        check('Font change reaches TV', 'Lora' in ff, ff)
        M.locator('#dlgIn [data-k=upper]').check(); M.wait_for_timeout(400)
        check('ALL CAPS on TV', tv.locator('.aw-txt').last.evaluate('e=>getComputedStyle(e).textTransform') == 'uppercase')
        M.locator('#dlgIn [data-k=label]').check(); M.wait_for_timeout(400)
        check('Part name on TV', tv.locator('.aw-lbl').count() >= 1)
        M.select_option('#lpp', '2'); M.wait_for_timeout(400)
        n = M.locator('#lv .sl').count()
        check('2 lines per slide re-splits the live song', n == 4, n)
        M.select_option('#lpp', '0'); M.wait_for_timeout(400)
        check('Whole part per slide', M.locator('#lv .sl').count() == 2, M.locator('#lv .sl').count())
        M.select_option('#lpp', '4'); M.wait_for_timeout(300)
        M.click('#dlgIn [data-bg=preset][data-v=dawn]'); M.wait_for_timeout(500)
        bg = tv.locator('.aw-bg').evaluate('e=>e.style.background')
        check('Background preset reaches TV', 'linear-gradient' in bg and '91' in bg or 'rgb(29, 16, 48)' in bg, bg)
        M.set_input_files('#bgIn', POSTER); M.wait_for_timeout(900)
        check('Uploaded background picture on TV', tv.locator('.aw-bg img').count() == 1)
        M.click('#dlgIn [data-bg=preset][data-v=night]'); M.wait_for_timeout(300)
        M.set_input_files('#logoIn', POSTER); M.wait_for_timeout(500)
        M.fill('#cname', 'Born in Zion Church'); M.locator('#cname').dispatch_event('change'); M.wait_for_timeout(300)
        M.locator('#dlgIn [data-k=upper]').uncheck(); M.locator('#dlgIn [data-k=label]').uncheck(); M.select_option('#dlgIn [data-k=font]', 'outfit')
        M.click('#lookOk'); M.wait_for_timeout(300)
        M.keyboard.press('l'); M.wait_for_timeout(800)
        check('Logo screen shows logo and church name', tv.locator('.aw-logo').count() == 1 and 'Born in Zion Church' in tv.locator('.aw-layer').last.inner_text())
        M.keyboard.press('Escape'); M.wait_for_timeout(300)
    step('look', look)

    def theme_lang_persist():
        M.click('#themeBtn'); check('Theme: light', M.evaluate('document.documentElement.dataset.theme') == 'light')
        M.click('.lang [data-lang=tl]'); M.wait_for_timeout(300)
        check('Tagalog labels', M.locator('#openTV').inner_text().strip().endswith('Buksan ang TV screen'), M.locator('#openTV').inner_text())
        M.reload(); M.wait_for_timeout(2500)
        check('After reload: no help dialog', M.locator('#hOk').count() == 0)
        check('After reload: theme kept', M.evaluate('document.documentElement.dataset.theme') == 'light')
        check('After reload: Tagalog kept', 'Buksan' in M.locator('#openTV').inner_text())
        check('After reload: team kept', M.locator('#src').input_value() == TEAM['id'])
        M.click('.tabs [data-tab=more]')
        check('After reload: announcement kept', M.locator('li[data-x]').count() == 1)
        M.click('.lang [data-lang=en]'); M.click('#themeBtn'); M.click('#themeBtn')
        check('Theme back to auto', M.evaluate('document.documentElement.dataset.theme') is None)
        # TV window keeps working after the operator page reloads
        M.click('.tabs [data-tab=lineup]'); M.locator('#lineup li[data-i="0"] [data-go]').click(); M.wait_for_timeout(700)
        check('TV still connected after operator reload', 'Amazing grace' in S['tv'].locator('.aw-layer').last.inner_text())
        S['tv'].reload(); S['tv'].wait_for_timeout(1200)
        check('TV window reload gets the current slide back', 'Amazing grace' in S['tv'].locator('.aw-layer').last.inner_text())
    step('theme/lang/persist', theme_lang_persist)

    def offline():
        get(B + '/__offline?v=1')
        ok = wait_for(lambda: 'err' in M.locator('#sync').get_attribute('class') or 'off' in M.locator('#sync').get_attribute('class'), 35)
        check('Offline: Presenter shows it cannot reach the server', ok, M.locator('#sync').get_attribute('class'))
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(400)
        check('Offline: slides still work', M.locator('#lv .sl.cur').get_attribute('data-i') == '1')
        L.goto(B + f"/songs/#/edit/{IDS['Dakilang Pag-ibig']}"); L.wait_for_timeout(500)
        body = L.locator('#ef textarea[name=body]').input_value()
        L.fill('#ef textarea[name=body]', body.replace('Salamat sa Iyo', 'Salamat sa Iyo, Hesus')); L.locator('#ef button[type=submit]').last.click(); L.wait_for_timeout(1500)
        get(B + '/__offline?v=0'); t0 = time.time()
        M.click('#lineup li[data-i="2"]')
        ok = wait_for(lambda: 'Hesus' in M.locator('#pv').inner_text(), 60, 0.5)
        check(f'Back online: change made offline arrives ({time.time()-t0:.0f}s)', ok)
        check('Sync status OK again', wait_for(lambda: 'err' not in M.locator('#sync').get_attribute('class'), 10))
    step('offline', offline); get(B + '/__offline?v=0')

    def delete_live():
        M.locator('#lineup li[data-i="2"] [data-go]').click(); M.wait_for_timeout(400)
        L.goto(B + f"/songs/#/song/{IDS['Dakilang Pag-ibig']}"); L.wait_for_timeout(500)
        L.locator('#v details.menu summary').first.click(); L.wait_for_timeout(200)
        L.locator('#v details.menu [data-act=del]').first.click(); L.wait_for_timeout(400)
        L.locator('#dlg [data-a=yes]').click(); L.wait_for_timeout(300)
        ok = wait_for(lambda: M.locator('#lineup li').count() == 2, 15)
        check('Deleted song leaves the Presenter lineup', ok, M.locator('#lineup li .t b').all_inner_texts())
        check('TV keeps showing the deleted song (no sudden change)', 'Dakilang' in S['tv'].locator('.aw-layer').last.inner_text() or 'Salamat' in S['tv'].locator('.aw-layer').last.inner_text(), S['tv'].locator('.aw-layer').last.inner_text())
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(300)
    step('delete live', delete_live)

    def same_laptop():
        # Awitan's TV button on the song leader's laptop opens the Presenter on the same team and lineup
        L.goto(B + f"/songs/#/set/{TEAM['set']}"); L.wait_for_timeout(500)
        with L.expect_popup() as p: L.click('[data-act=tv]')
        Q = watch(p.value, 'PRESENTER2'); Q.wait_for_timeout(2500)
        if Q.locator('#hOk').count(): Q.click('#hOk')
        check('TV button: team picked', Q.locator('#src').input_value() == TEAM['id'], Q.locator('#src').input_value())
        check('TV button: lineup picked', Q.locator('#setSel').input_value() == TEAM['set'])
        # Awitan's own library on this laptop (no team)
        L.evaluate("localStorage.setItem('songs-wscur','local')"); L.goto(B + '/songs/#/sets'); L.reload(); L.wait_for_timeout(1500)
        sets = L.locator('a[href^="#/set/"]').all()
        sid = re.search(r'#/set/(\w+)', sets[0].get_attribute('href')).group(1) if sets else None
        L.goto(B + f'/songs/#/set/{sid}'); L.wait_for_timeout(600)
        L.click('[data-act=tv]')  # the same Presenter tab is reused (window name awitan-presenter)
        Q2 = Q; Q2.wait_for_timeout(3000)
        check('TV button from a library without team: uses this laptop', Q2.locator('#src').input_value() == 'local', Q2.locator('#src').input_value())
        n = Q2.locator('#lineup li').count(); check('Local lineup shows', n >= 1, n)
        first = Q2.locator('#lineup li .t b').first.inner_text()
        # edit that song in Awitan (local) and see it in the Presenter within seconds
        L.goto(B + f'/songs/#/sets'); L.goto(B + f'/songs/#/set/{sid}'); L.wait_for_timeout(400)
        L.goto(B + '/songs/#/songs'); L.wait_for_timeout(500)
        href = L.locator('a[href^="#/song/"]', has_text=first).first.get_attribute('href'); song = re.search(r'#/song/(\w+)', href).group(1)
        L.goto(B + f'/songs/#/edit/{song}'); L.wait_for_timeout(500)
        L.fill('#ef input[name=title]', first + ' (edited)'); L.locator('#ef button[type=submit]').last.click()
        ok = wait_for(lambda: Q2.locator('#lineup li .t b').first.inner_text() == first + ' (edited)', 10)
        check('Local library edit reaches the Presenter', ok, Q2.locator('#lineup li .t b').first.inner_text())
        Q.close()
    step('same laptop', same_laptop)

    def bad_link():
        cX = br.new_context(); route(cX); X = watch(cX.new_page(), 'PRESENTER-BAD')
        X.goto(B + f"/presenter/#join={TEAM['id']}.WRONGKEY123"); X.wait_for_timeout(2500)
        if X.locator('#hOk').count(): X.click('#hOk')
        t = X.locator('#sync').get_attribute('title') or ''
        check('Wrong team key: says the link does not work', 'does not work' in t or 'Hindi na gumagana' in t, t)
        X.click('#lineup' if X.locator('#lineup').count() else 'body')
        check('Wrong team key: shows no lineup', X.locator('#lineup li').count() == 0)
        cX.close()
    step('bad link', bad_link)

    def add_team_dialog():
        cY = br.new_context(); route(cY); Y = watch(cY.new_page(), 'PRESENTER-ADD')
        Y.goto(B + '/presenter/'); Y.wait_for_timeout(1500)
        if Y.locator('#hOk').count(): Y.click('#hOk')
        check('Fresh laptop: starts on "This laptop"', Y.locator('#src').input_value() == 'local')
        Y.select_option('#src', '+'); Y.wait_for_timeout(300)
        Y.fill('#jl', 'https://agapay.dunong.org/songs/#join=' + TEAM['id'] + '.' + TEAM['key']); Y.click('#jf button'); Y.wait_for_timeout(2500)
        check('Add team with the Awitan team link', Y.locator('#src').input_value() == TEAM['id'] and Y.locator('#lineup li').count() >= 2, (Y.locator('#src').input_value(), Y.locator('#lineup li').count()))
        cY.close()
    step('add team dialog', add_team_dialog)

    # console errors everywhere
    real = [e for e in ERRS if 'favicon' not in e]
    check('No script errors in any window', not real, real[:8])
    print('\n==== %d passed, %d failed ====' % (sum(1 for r in RES if r[0]), sum(1 for r in RES if not r[0])))
    br.close()
