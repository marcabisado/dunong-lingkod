"""Announcements in the team library, and announcements, countdowns and pictures in the lineup; deleting them.
Run node tools/tests/server.mjs first, then: python3 tools/tests/presenter_ann.py  (CHROME=/path/to/chrome optional)"""
import os, json, time, urllib.request, zlib, struct, tempfile
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'; RES = []; ERRS = []; ANN_ID = ''; CD_IDS = []
CHROME = os.environ.get('CHROME')
def check(n, ok, d=''): RES.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  -> ' + str(d)[-700:]), flush=True)
def step(n, f):
    try: f()
    except Exception as e: check(n + ' (crashed)', False, str(e)[-700:])
def api(path, key=None, body=None):
    r = urllib.request.Request(B + path, method='POST', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', **({'Authorization': 'Bearer ' + key} if key else {})})
    return json.loads(urllib.request.urlopen(r).read())
def png(w, h, rgb):
    raw = b''.join(b'\x00' + bytes(rgb) * w for _ in range(h))
    def ch(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    return b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw)) + ch(b'IEND', b'')
POSTER = os.path.join(tempfile.mkdtemp(), 'Poster.png'); open(POSTER, 'wb').write(png(1920, 1080, (200, 40, 60)))
t = api('/api/teams', body={'name': 'Ann test'}); now = int(time.time() * 1000); today = time.strftime('%Y-%m-%d')
api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [
    {'kind': 'song', 'id': 's1', 'data': {'id': 's1', 'title': 'First Song', 'key': 'C', 'body': 'Verse:\nFirst song words'}, 'updated': now},
    {'kind': 'deck', 'id': 'dk1', 'data': {'id': 'dk1', 'title': 'Sermon Deck', 'spk': 'Ptr', 'slides': [{'type': 'h', 'text': 'Point one'}]}, 'updated': now},
    {'kind': 'set', 'id': 'set1', 'data': {'id': 'set1', 'name': 'Sunday', 'date': today, 'items': [{'song': 's1'}, {'deck': 'dk1', 'title': 'Sermon Deck', 'n': 1}]}, 'updated': now},
    {'kind': 'set', 'id': 'set2', 'data': {'id': 'set2', 'name': 'Wednesday Prayer', 'date': '2099-01-07', 'items': [{'song': 's1'}]}, 'updated': now}]
    + [{'kind': 'deck', 'id': 'gone1', 'data': {'id': 'gone1', 'title': 'Deleted Long Ago', 'slides': [{'type': 'h', 'text': 'x' * 5000}]}, 'updated': now - 5000, 'deleted': True}]
    + [{'kind': 'deck', 'id': f'old{i}', 'data': {'id': f'old{i}', 'title': f'Old Sermon {i}', 'spk': 'Ptr', 'slides': [{'type': 'h', 'text': 'x'}]}, 'updated': now - 86400000 * (i + 1)} for i in range(10)]})
def items(kind=None):
    return {(x['kind'], x['id']): x for x in api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items'] if kind is None or x['kind'] == kind}
set_items = lambda: items()[('set', 'set1')]['data']['items']

with sync_playwright() as pw:
    br = pw.chromium.launch(**({'executable_path': CHROME} if CHROME else {}))
    def ctx():
        c = br.new_context(viewport={'width': 1440, 'height': 900})
        def relay(r):
            try: r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.dunong.org', B), timeout=40000))
            except Exception:
                try: r.abort()
                except Exception: pass
        c.route('https://songs-api.dunong.org/**', relay); return c
    c = ctx(); M = c.new_page(); M.on('pageerror', lambda e: ERRS.append('OP ' + str(e)))
    M.goto(B + f"/presenter/#join={t['id']}.{t['key']}"); M.wait_for_timeout(2500)
    if M.locator('#hOk').count(): M.click('#hOk')
    with M.expect_popup() as p: M.click('#openTV')
    T = p.value; T.on('pageerror', lambda e: ERRS.append('TV ' + str(e))); T.set_viewport_size({'width': 1280, 'height': 720}); T.wait_for_timeout(700); T.click('#go')
    last = lambda: T.locator('.aw-layer').last
    rows = lambda P=M: [x.strip() for x in P.locator('#lineup li .t b').all_inner_texts()]

    def ann():
        check('Sermon slides deleted before this update: their slides are cleared from the server', items('deck')[('deck', 'gone1')]['data'] is None, str(items('deck')[('deck', 'gone1')]['data'])[:80])
        M.click('.tabs [data-tab=more]'); M.wait_for_timeout(300)
        check('More: says announcements are kept for the team', 'team library' in M.locator('#left').inner_text() or 'team library' in M.inner_text('body'))
        M.fill('#annT', 'Fellowship Lunch'); M.fill('#annB', 'After the service\nat the hall\n\nBring a friend'); M.click('#annF button.gold'); M.wait_for_timeout(1500)
        d = [x for x in items('deck').values() if (x['data'] or {}).get('type') == 'ann']
        global ANN_ID; ANN_ID = d[0]['id'] if d else ''
        check('Saved to the team library as an announcement', len(d) == 1 and d[0]['data']['title'] == 'Fellowship Lunch', d)
        check('...with one slide per paragraph (phones follow by number)', len(d[0]['data']['slides']) == 2 and d[0]['data']['slides'][0]['lines'] == ['After the service', 'at the hall'], d[0]['data']['slides'])
        check('Preview shows its 2 slides', M.locator('#pv .sl').count() == 2, M.locator('#pv .sl').count())
        check('Listed under Announcements', 'Fellowship Lunch' in M.locator('#annL').inner_text())
    step('announcement', ann)

    def second_laptop():
        c2 = ctx(); N = c2.new_page(); N.on('pageerror', lambda e: ERRS.append('N ' + str(e)))
        N.goto(B + f"/presenter/#join={t['id']}.{t['key']}"); N.wait_for_timeout(3000)
        if N.locator('#hOk').count(): N.click('#hOk')
        N.click('.tabs [data-tab=more]'); N.wait_for_timeout(300)
        check('Another Presenter laptop of the team has the announcement', N.locator('#annL').count() == 1 and 'Fellowship Lunch' in N.locator('#annL').inner_text())
        c2.close()
    step('second laptop', second_laptop)

    def to_lineup():
        M.locator('#annL li').first.locator('[data-add]').click(); M.wait_for_timeout(300)
        check('＋ Lineup asks which lineup (today first)', M.locator('#dlgIn li[data-set]').count() == 2 and 'Sunday' in M.locator('#dlgIn li[data-set]').first.inner_text(), M.locator('#dlgIn').inner_text())
        M.locator('#dlgIn li[data-set="set1"]').click(); M.wait_for_timeout(1500)
        it = set_items()
        check('＋ Lineup: the announcement is in the team lineup', any(x.get('deck') and x.get('t') == 'ann' for x in it), it)
        M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
        check('Lineup row shows 📢 and the title', any(r.startswith('📢') and 'Fellowship Lunch' in r for r in rows()), rows())
        # countdown
        M.click('.tabs [data-tab=more]'); M.wait_for_timeout(200); M.fill('#cdM', '3'); M.fill('#cdL', 'We start in'); M.click('#cdLn'); M.wait_for_timeout(300); M.locator('#dlgIn li[data-set="set1"]').click(); M.wait_for_timeout(1500)
        cd = [x for x in items('deck').values() if (x['data'] or {}).get('type') == 'cd']
        global CD_IDS; CD_IDS = [x['id'] for x in cd]
        check('＋ Put in the lineup: countdown saved with its minutes and words', len(cd) == 1 and cd[0]['data']['min'] == 3 and cd[0]['data']['label'] == 'We start in', cd)
        # picture
        M.click('.tabs [data-tab=media]'); M.wait_for_timeout(200); M.set_input_files('#mIn', POSTER); M.wait_for_timeout(2500)
        M.locator('#mlist li').first.locator('[data-add]').click(); M.wait_for_timeout(300); M.locator('#dlgIn li[data-set="set1"]').click(); M.wait_for_timeout(2500)
        pic = [x for x in items('deck').values() if (x['data'] or {}).get('type') == 'pic']
        check('＋ Lineup on a picture: shared with the team, made small', len(pic) == 1 and pic[0]['data']['img'].startswith('data:image/jpeg') and len(pic[0]['data']['img']) <= 170000, [len((x['data'] or {}).get('img', '')) for x in pic])
        M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
        r = rows(); check('Lineup: song, sermon, announcement, countdown, picture', r[0] == 'First Song' and r[1].startswith('📖') and r[2].startswith('📢') and r[3].startswith('⏱') and r[4].startswith('🖼'), r)
    step('to lineup', to_lineup)

    def sermons():
        M.click('.tabs [data-tab=more]'); M.wait_for_timeout(300)
        check('All the team\'s sermon slides are listed (not only 8)', M.locator('#dkl li[data-deck]').count() == 11, M.locator('#dkl li[data-deck]').count())
        check('...newest first, with how many lineups use it', 'Sermon Deck' in M.locator('#dkl li').first.inner_text() and 'in 1 lineup' in M.locator('#dkl li').first.inner_text(), M.locator('#dkl li').first.inner_text())
        M.fill('#dq', 'old sermon 7'); M.wait_for_timeout(200)
        check('Search finds one sermon', M.locator('#dkl li[data-deck]').count() == 1 and 'Old Sermon 7' in M.locator('#dkl').inner_text())
        M.locator('#dkl li[data-deck="old7"] [data-add]').click(); M.wait_for_timeout(300)
        M.locator('#dlgIn li[data-set="set2"]').click(); M.wait_for_timeout(1500)
        s2 = items()[('set', 'set2')]['data']['items']
        check('＋ Lineup on a sermon: added to the chosen lineup (not the open one)', any(x.get('deck') == 'old7' for x in s2) and not any(x.get('deck') == 'old7' for x in set_items()), s2)
        M.locator('#dkl li[data-deck="old7"] [data-add]').click(); M.wait_for_timeout(300); M.locator('#dlgIn li[data-set="set2"]').click(); M.wait_for_timeout(500)
        check('Adding it again to the same lineup: says it is already there', sum(1 for x in items()[('set', 'set2')]['data']['items'] if x.get('deck') == 'old7') == 1)
        M.fill('#dq', ''); M.wait_for_timeout(100)
        # slides made in Pangaral on this computer only: go to the team when added
        M.evaluate("localStorage.setItem('ss-decks', JSON.stringify({loc1: {id: 'loc1', title: 'Local Sermon', spk: 'Me', slides: [{type: 'h', text: 'Hi'}], updated: Date.now()}}))")
        M.click('.tabs [data-tab=lineup]'); M.click('.tabs [data-tab=more]'); M.wait_for_timeout(300)
        M.locator('#dkl li[data-deck="loc1"] [data-add]').click(); M.wait_for_timeout(300); M.locator('#dlgIn li[data-set="set1"]').click(); M.wait_for_timeout(1500)
        check('Slides only on this computer go to the team and the lineup', ('deck', 'loc1') in items('deck') and any(x.get('deck') == 'loc1' for x in set_items()))
        # move a sermon row to another lineup
        M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
        k = [i for i, r in enumerate(rows()) if 'Sermon Deck' in r][0]
        M.locator(f'#lineup li[data-i="{k}"]').click(); M.wait_for_timeout(200); M.locator(f'#lineup li[data-i="{k}"] [data-mv]').click(); M.wait_for_timeout(300)
        check('⇄ asks which lineup, without the one it is in', M.locator('#dlgIn li[data-set]').count() == 1 and M.locator('#dlgIn li[data-set="set2"]').count() == 1)
        M.locator('#dlgIn li[data-set="set2"]').click(); M.wait_for_timeout(1500)
        s2 = items()[('set', 'set2')]['data']['items']
        check('Moved: out of this lineup, into the other', not any(x.get('deck') == 'dk1' for x in set_items()) and any(x.get('deck') == 'dk1' for x in s2), (set_items(), s2))
        M.locator('#toast button').last.click(); M.wait_for_timeout(1500)
        check('Undo puts it back', any(x.get('deck') == 'dk1' for x in set_items()) and not any(x.get('deck') == 'dk1' for x in items()[('set', 'set2')]['data']['items']))
        check('Songs have no ⇄ (only slides, announcements, countdown, pictures)', M.locator('#lineup li[data-i="0"] [data-mv]').count() == 0)
    step('sermons', sermons)

    def present():
        M.locator('#lineup li[data-i="2"] [data-go]').click(); M.wait_for_timeout(800)
        check('Announcement goes live: title and words on the TV', 'Fellowship Lunch' in last().inner_text() and 'After the service' in last().inner_text(), last().inner_text())
        M.keyboard.press('ArrowRight'); M.wait_for_timeout(600)
        check('Next: the second announcement slide', 'Bring a friend' in last().inner_text(), last().inner_text())
        M.click('#nextItem'); M.wait_for_timeout(900)
        txt = last().inner_text(); check('Next item: the countdown runs on the TV', 'We start in' in txt and ('3:00' in txt or '2:5' in txt), txt)
        M.click('#nextItem'); M.wait_for_timeout(1200)
        src = T.locator('.aw-layer').last.locator('img').get_attribute('src') or ''
        check('Next item: the picture fills the TV', src.startswith('data:image/jpeg'), src[:40])
        # the same picture on another laptop that never had the file
        c2 = ctx(); N = c2.new_page(); N.on('pageerror', lambda e: ERRS.append('N2 ' + str(e)))
        N.goto(B + f"/presenter/#join={t['id']}.{t['key']}"); N.wait_for_timeout(3000)
        if N.locator('#hOk').count(): N.click('#hOk')
        check('Other laptop: the same lineup rows', rows(N) == rows(), (rows(N), rows()))
        N.locator('#lineup li[data-i="4"]').click(); N.wait_for_timeout(800)
        check('Other laptop: the picture is there without copying the file', N.locator('#pv .sl img').count() >= 1 and (N.locator('#pv .sl img').first.get_attribute('src') or '').startswith('data:'))
        c2.close()
    step('present', present)

    def awitan():
        c3 = ctx(); A = c3.new_page(); ae = []; A.on('pageerror', lambda e: ae.append(str(e)))
        A.goto(B + f"/songs/#join={t['id']}.{t['key']}"); A.wait_for_timeout(3000)
        A.goto(B + '/songs/#/set/set1'); A.wait_for_timeout(1500)
        txt = A.inner_text('body')
        check('Awitan lineup shows the announcement, countdown and picture rows', '📢 Fellowship Lunch' in txt and '⏱' in txt and '🖼' in txt, txt[:600])
        check('Awitan: no script errors', not ae, ae)
        c3.close()
    step('awitan', awitan)

    def deleting():
        M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(200)
        n0 = len(rows()); M.locator('#lineup li[data-i="3"]').click(); M.wait_for_timeout(200)
        M.locator('#lineup li[data-i="3"] [data-rm]').click(); M.wait_for_timeout(4000)
        cd = [x for x in items('deck').values() if x['id'] in CD_IDS]
        check('Removing the countdown row: gone from the lineup and the team', len(rows()) == n0 - 1 and all(x['deleted'] for x in cd), (rows(), [x['deleted'] for x in cd]))
        M.click('.tabs [data-tab=more]'); M.wait_for_timeout(300)
        M.locator('#annL li').first.locator('[data-del]').click(); M.wait_for_timeout(300)
        check('Delete asks first, and says it leaves the lineups too', 'lineup' in M.locator('#dlgIn').inner_text(), M.locator('#dlgIn').inner_text())
        M.click('#dYes'); M.wait_for_timeout(1500)
        a = [items('deck')[('deck', ANN_ID)]]
        check('Announcement deleted for the team', all(x['deleted'] for x in a) and len(a) >= 1, a)
        check('Deleted announcement: nothing of it is kept on the server', all(x['data'] is None for x in a))
        check('...and its row left the lineup', not any(x.get('t') == 'ann' for x in set_items()), set_items())
        check('...and it is gone from the list', M.locator('#annL').count() == 0)
        # sermon slides
        M.locator('li[data-deck="dk1"] [data-del]').click(); M.wait_for_timeout(300); M.click('#dYes'); M.wait_for_timeout(1500)
        check('Sermon slides can be deleted: gone from More, the team and the lineup', M.locator('li[data-deck="dk1"]').count() == 0 and items('deck')[('deck', 'dk1')]['deleted'] and not any(x.get('deck') == 'dk1' for x in set_items()))
        # media file still deletable, picture in the lineup stays
        M.click('.tabs [data-tab=media]'); M.wait_for_timeout(200); M.locator('#mlist li').first.locator('[data-del]').click(); M.wait_for_timeout(200); M.click('#dYes'); M.wait_for_timeout(600)
        check('Media: the picture file can be deleted', M.locator('#mlist li').count() == 0)
        M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
        check('...the lineup keeps its own copy of the picture', any(r.startswith('🖼') for r in rows()), rows())
        check('Deleted sermon slides: their slides are gone from the server too', items('deck')[('deck', 'dk1')]['data'] is None)
        n = M.evaluate("(async()=>{const db=await new Promise(ok=>{const r=indexedDB.open('awitan-presenter');r.onsuccess=()=>ok(r.result)});const all=await new Promise(ok=>{const q=db.transaction('data').objectStore('data').getAll();q.onsuccess=()=>ok(q.result)});let big=0;for(const x of all)for(const d of Object.values(x.decks||{}))if(d&&d.deleted&&(d.slides||d.img))big++;return big})()")
        check('...and from this laptop', n == 0, n)
    step('delete', deleting)
    print('ERRS', ERRS)
    print('==== %d passed, %d failed ====' % (sum(RES), len(RES) - sum(RES)))
    br.close()
