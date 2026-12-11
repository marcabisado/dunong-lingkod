"""Several Team libraries on one device: no data crosses between teams in Awitan, Takda, Awitan Presenter and Pangaral;
following another team's songs; who may do what with each link; and names with HTML in them are shown as text.
Run node tools/tests/server.mjs first, then: python3 tools/tests/multi_team.py"""
import sys, os, json, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'howto_shots'))
from demo import make_team, api, ctx, B
from playwright.sync_api import sync_playwright
RES = {}; ERR = []
def ok(n, c, info=''):
    RES[n] = bool(c); print(('PASS ' if c else 'FAIL ') + n + ('' if c else '  ' + str(info)[:300]), flush=True)
def raw(path, key=None, body=None, method=None):
    h = {'Content-Type': 'application/json'}
    if key: h['Authorization'] = 'Bearer ' + key
    rq = urllib.request.Request(B + path, data=json.dumps(body).encode() if body is not None else None, headers=h, method=method or ('POST' if body is not None else 'GET'))
    try:
        with urllib.request.urlopen(rq) as r: return r.status, json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, {}
XSS = '<img src=x onerror="window.__xss=1">'
PREFS = "try{localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'full',myName:'Ptr. A',nameAsked:1,welcome:false}));localStorage.setItem('songs-seeded','1')}catch(e){}"

A, _ = make_team('Main Church'); Bt, _ = make_team('Outreach ' + XSS)
tkA = api(f"/api/t/{A['id']}/keys", A['key'], {'role': 'team'})['key']
gkA = api(f"/api/t/{A['id']}/keys", A['key'], {'role': 'group', 'grp': 'youth'})['key']

# ---------------- what each link may do (server) ----------------
ok('Wrong key is refused', raw(f"/api/t/{A['id']}/sync", 'x' * 22, {'changes': [], 'cursor': 0})[0] == 401)
ok('Team A key does not open Team B', raw(f"/api/t/{Bt['id']}/sync", A['key'], {'changes': [], 'cursor': 0})[0] == 401)
ok('Worship team link cannot make links', raw(f"/api/t/{A['id']}/keys", tkA, {'role': 'team'})[0] == 403)
ok('Worship team link cannot list Takda schedules', raw(f"/api/t/{A['id']}/tbooks", tkA)[0] == 403)
ok('Small group link cannot list Takda schedules', raw(f"/api/t/{A['id']}/tbooks", gkA)[0] == 403)
st, j = raw(f"/api/t/{A['id']}/sync", gkA, {'changes': [{'kind': 'song', 'id': 'gx', 'data': {'id': 'gx', 'title': 'x'}}], 'cursor': 0})
ok('Small group link cannot change songs', st == 200 and any(r.get('id') == 'gx' for r in j.get('rejected', [])), j.get('rejected'))
st, j = raw(f"/api/t/{A['id']}/sync", gkA, {'changes': [{'kind': 'set', 'id': 'gs', 'data': {'id': 'gs', 'name': 'Main service', 'grp': ''}}], 'cursor': 0})
ok('Small group link cannot write a main lineup', any(r.get('id') == 'gs' for r in j.get('rejected', [])), j.get('rejected'))

with sync_playwright() as pw:
    br = pw.chromium.launch()
    c = ctx(br, 'en', mobile=False, w=1280, h=860); c.add_init_script(PREFS)
    def page(tag):
        p = c.new_page(); p.on('pageerror', lambda e: ERR.append(tag + ': ' + str(e))); p.on('dialog', lambda d: d.accept()); return p
    aw = page('Awitan')
    aw.goto(B + f"/songs/#join={A['id']}.{A['key']}"); aw.wait_for_timeout(2500)
    aw.goto(B + f"/songs/#join={Bt['id']}.{Bt['key']}"); aw.wait_for_timeout(2500)
    opts = aw.evaluate("[...document.querySelectorAll('#ws option')].map(o=>o.value)")
    ok('Awitan lists both teams and this device', f"t-{A['id']}" in opts and f"t-{Bt['id']}" in opts and 'local' in opts, opts)
    def use(tid):
        aw.select_option('#ws', 't-' + tid); aw.wait_for_timeout(1800)
    def add(sid, title, setname, date):
        aw.evaluate("([id,t,sn,d])=>{D.songs[id]={id,title:t,artist:'',key:'G',capo:0,body:'[G]Line one',created:now(),updated:now()};touch('song',id);"
                    "const s='s-'+id;D.sets[s]={id:s,name:sn,date:d,items:[{song:id}],updated:now()};touch('set',s);sync()}", [sid, title, setname, date])
        aw.wait_for_timeout(2500)
    use(A['id']); add('onlyA', 'Only In Main ' + XSS, 'Main lineup ' + XSS, '2026-12-20')
    use(Bt['id']); add('onlyB', 'Only In Outreach', 'Outreach lineup', '2026-12-20')
    has = lambda t: aw.evaluate("t=>Object.values(D.songs).some(s=>!s.deleted&&s.title.startsWith(t))", t)
    ok('Outreach does not get Main songs', not has('Only In Main') and has('Only In Outreach'))
    use(A['id']); ok('Main keeps its songs after switching', has('Only In Main') and not has('Only In Outreach'))
    aw.goto(B + '/songs/#/songs'); aw.wait_for_timeout(800); aw.goto(B + '/songs/#/sets'); aw.wait_for_timeout(800)
    ok('Song and lineup names with HTML show as text (Awitan)', aw.evaluate('!window.__xss') and 'Main lineup <img' in aw.inner_text('main'))
    sA = raw(f"/api/t/{A['id']}/sync", A['key'], {'changes': [], 'cursor': 0})[1]; sB = raw(f"/api/t/{Bt['id']}/sync", Bt['key'], {'changes': [], 'cursor': 0})[1]
    idsA = {i['id'] for i in sA['items']}; idsB = {i['id'] for i in sB['items']}
    ok('Server: each team holds only its own songs', 'onlyA' in idsA and 'onlyB' not in idsA and 'onlyB' in idsB and 'onlyA' not in idsB)

    # ---------------- Takda: one schedule per team ----------------
    tk = page('Takda'); tk.goto(B + '/scheduler/'); tk.wait_for_timeout(900); tk.click('#smp2'); tk.wait_for_timeout(400)
    tk.fill('#bkName', 'Main schedule'); tk.locator('#bkName').blur()
    tk.click('[data-v=more]'); tk.click('[data-go=awitan]'); tk.wait_for_timeout(400)
    tops = tk.evaluate("[...document.querySelectorAll('#awT option')].map(o=>o.value)")
    ok('Takda lists both teams (editor links)', A['id'] in tops and Bt['id'] in tops, tops)
    tk.select_option('#awT', A['id'])
    for _ in range(40):
        if '✅' in (tk.locator('#awSt').inner_text() if tk.locator('#awSt').count() else ''): break
        tk.wait_for_timeout(500)
    tk.click('[data-v=sched]'); tk.wait_for_timeout(300)
    tk.click('#bkNew'); tk.fill('#bkN', 'Outreach schedule'); tk.fill('#bkR', 'Usher'); tk.click('#bkGo'); tk.wait_for_timeout(300)
    tk.fill('#ev', 'Usher One\nUsher Two\nUsher Three'); tk.locator('#ev').blur(); tk.wait_for_timeout(100)
    for nm in ['Usher One', 'Usher Two', 'Usher Three']: tk.locator('.card[data-l] [data-k=pick]').first.select_option(nm); tk.wait_for_timeout(80)
    tk.click('#mk'); tk.wait_for_timeout(300)
    dB = tk.evaluate("(()=>{const s=Takda.data.scheds[0];return s.rows.filter(r=>!r.text).map(r=>r.date)})()")
    tk.click('[data-v=more]'); tk.click('[data-go=awitan]'); tk.wait_for_timeout(400); tk.select_option('#awT', Bt['id'])
    for _ in range(40):
        if '✅' in (tk.locator('#awSt').inner_text() if tk.locator('#awSt').count() else ''): break
        tk.wait_for_timeout(500)
    ok('Second schedule saved in the other team', '✅' in tk.locator('#awSt').inner_text())
    books = lambda t: [b['name'] for b in raw(f"/api/t/{t['id']}/tbooks", t['key'])[1].get('books', [])]
    ok('Server: each team has only its own schedule', books(A) == ['Main schedule'] and books(Bt) == ['Outreach schedule'], (books(A), books(Bt)))
    # a lineup on a date that is on both schedules
    d0 = dB[0]  # a Sunday that is on both schedules (the sample schedule has every Sunday)
    def crew(tid, sid):
        use(tid); aw.evaluate("([s,d])=>{D.sets[s].date=d;touch('set',s);go('#/set/'+s)}", [sid, d0]); aw.wait_for_timeout(1500)
        return aw.inner_text('#crew') if aw.locator('#crew').count() else ''
    cA = crew(A['id'], 's-onlyA'); cB = crew(Bt['id'], 's-onlyB')
    ok('Main lineup shows only Main names', 'Speaker' in cA and 'Usher' not in cA, cA[:200])
    ok('Outreach lineup shows only Outreach names', 'Usher' in cB and all(n not in cB for n in ['Bro. Mark', 'Speaker']), cB[:200])

    # ---------------- Presenter and Pangaral on the same computer ----------------
    pr = page('Presenter'); pr.goto(B + '/presenter/'); pr.wait_for_timeout(2500)
    srcs = pr.evaluate("[...document.querySelectorAll('#src option')].map(o=>o.value+'|'+o.text)")
    ok('Presenter lists both teams', any(A['id'] in s for s in srcs) and any(Bt['id'] in s for s in srcs), srcs)
    ok('Team name with HTML shows as text (Presenter)', pr.evaluate('!window.__xss'))
    def plineups(tid):
        v = [s.split('|')[0] for s in srcs if tid in s][0]; pr.select_option('#src', v); pr.wait_for_timeout(3000)
        return pr.inner_text('body')
    tA = plineups(A['id']); tB = plineups(Bt['id'])
    ok('Presenter: Main shows Main lineup only', 'Main lineup' in tA and 'Outreach lineup' not in tA)
    ok('Presenter: Outreach shows Outreach lineup only', 'Outreach lineup' in tB and 'Main lineup' not in tB)
    pg = page('Pangaral'); pg.goto(B + '/sermon-slides/'); pg.wait_for_timeout(1500)
    pg.evaluate('typeof awUI==="function"&&awUI()'); pg.wait_for_timeout(500)
    pteams = pg.evaluate("[...document.querySelectorAll('#awTeam option')].map(o=>o.value)")
    ok('Pangaral lists both teams', A['id'] in pteams and Bt['id'] in pteams, pteams)
    ok('Team name with HTML shows as text (Pangaral)', pg.evaluate('!window.__xss'))

    # ---------------- Outreach follows Main's songs ----------------
    use(Bt['id']); aw.goto(B + '/songs/#/team'); aw.wait_for_timeout(1200)
    if aw.locator('#fsel').count():
        aw.select_option('#fsel', f"t-{A['id']}"); aw.click('[data-f=start]'); aw.wait_for_timeout(4000)
        aw.evaluate("followSync&&followSync(true)"); aw.wait_for_timeout(4000)
        fl = aw.evaluate("Object.values(D.songs).filter(s=>s.fid&&!s.deleted).map(s=>s.title)")
        ok('Outreach gets Main songs by following', any('Only In Main' in t for t in fl), fl[:5])
        use(A['id']); aw.evaluate("D.songs.onlyA.body='[G]Line one fixed';touch('song','onlyA');sync()"); aw.wait_for_timeout(2500)
        use(Bt['id']); aw.evaluate("followSync(true)"); aw.wait_for_timeout(4000)
        ok('A fix in Main reaches the follower', aw.evaluate("Object.values(D.songs).some(s=>s.fid==='onlyA'&&/fixed/.test(s.body))"))
        fid = aw.evaluate("Object.values(D.songs).find(s=>s.fid==='onlyA').id")
        aw.evaluate("id=>{ensureOwn(id).then(y=>{if(y){D.songs[id].body='[G]Outreach own words';touch('song',id);sync()}})}", fid); aw.wait_for_timeout(500)
        ok('Changing a followed song asks first', aw.locator('#dlg [data-a=yes]').count() == 1)
        aw.click('#dlg [data-a=yes]'); aw.wait_for_timeout(3000)
        sA = raw(f"/api/t/{A['id']}/sync", A['key'], {'changes': [], 'cursor': 0})[1]
        ok('Changing a followed song never writes back to Main', any(i['id'] == 'onlyA' and 'fixed' in i['data']['body'] for i in sA['items']))
        ok('The changed song becomes our own copy', aw.evaluate("id=>!!D.songs[id].own", fid))
    else:
        ok('Follow card shown to the editor of both teams', False)
    br.close()
ok('No page errors', not ERR, ERR[:3])
print('PASSED', sum(RES.values()), 'of', len(RES))
