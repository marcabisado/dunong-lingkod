"""Takda -> Awitan: the lineup shows who is serving. Run: node tools/tests/server.mjs, then python3 tools/tests/takda_awitan.py
Uses the real worker.js (server.mjs on :8800)."""
import json, urllib.request, urllib.error
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'; FAILS = []; ERRS = []
def ok(name, cond, info=''):
    print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(info)) if not cond else ''))
    if not cond: FAILS.append(name)
def api(path, body=None, key=None, method=None):
    h = {'Content-Type': 'application/json'}
    if key: h['Authorization'] = 'Bearer ' + key
    rq = urllib.request.Request(B + path, data=json.dumps(body).encode() if body is not None else None, headers=h, method=method or ('POST' if body is not None else 'GET'))
    return json.load(urllib.request.urlopen(rq))
def ctx(br, ws=None):
    c = br.new_context(viewport={'width': 1280, 'height': 900})
    def h(r):
        try: r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.dunong.org', B)))
        except Exception:
            try: r.abort()
            except Exception: pass
    c.route('https://songs-api.dunong.org/**', h)
    init = "try{if(!localStorage.getItem('songs-prefs'))localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'full',myName:'Tester',nameAsked:1,welcome:false}));localStorage.setItem('songs-seeded','1');"
    if ws: init += "if(!localStorage.getItem('songs-wslist')){localStorage.setItem('songs-wslist'," + json.dumps(json.dumps([{'id': 'local', 'name': ''}, ws])) + ");localStorage.setItem('songs-wscur','" + ws['id'] + "')}"
    c.add_init_script(init + "}catch(e){}")
    return c
def page(c, tag):
    p = c.new_page(); p.on('pageerror', lambda e: ERRS.append(tag + ' ' + str(e))); p.on('dialog', lambda d: d.accept()); return p
def crew(pg):
    return pg.locator('#crew').inner_text() if pg.locator('#crew').count() else ''
def lineup(pg, date):
    pg.goto(B + '/songs/#/sets'); pg.wait_for_function("typeof D==='object'&&D&&D.sets"); pg.wait_for_timeout(300)
    pg.evaluate("(d)=>{const id=uid();D.sets[id]={id,name:'',date:d,items:[],grp:ROLE()==='group'?MYGRP():'',updated:now()};touch('set',id);go('#/set/'+id)}", date); pg.wait_for_selector('#sd'); pg.wait_for_timeout(400)

team = api('/api/teams', {'name': 'BZ Church'})
tkey = api('/api/t/%s/keys' % team['id'], {'role': 'team'}, team['key'])['key']
gkey = api('/api/t/%s/keys' % team['id'], {'role': 'group', 'grp': 'youth1'}, team['key'])['key']
with sync_playwright() as p:
    br = p.chromium.launch()
    # ---- pastor: editor link on this device
    cA = ctx(br, {'id': 'wA', 'name': 'BZ Church', 'team': {'id': team['id'], 'key': team['key'], 'role': 'admin'}})
    T = page(cA, 'Takda'); T.goto(B + '/scheduler/'); T.wait_for_timeout(500); T.click('#smp2'); T.wait_for_timeout(300)
    T.fill('#bkName', 'BZ Worship Team'); T.locator('#bkName').blur()
    T.click('[data-v=more]'); ok('More options has Show in Awitan', T.locator('[data-go=awitan]').count() == 1); T.click('[data-go=awitan]')
    ok('Team on this device is offered', 'BZ Church' in T.locator('#awT').inner_text())
    T.select_option('#awT', team['id'])
    T.wait_for_function("document.getElementById('awSt')&&/Saved in the Team/.test(document.getElementById('awSt').textContent)", timeout=15000)
    ok('Status says saved in the Team', 'Saved in the Team' in T.locator('#awSt').inner_text())
    D = T.evaluate("Takda.data"); s0 = D['scheds'][0]; r0 = [r for r in s0['rows'] if not r.get('text')][0]; ev = [r for r in s0['rows'] if r.get('text')][0]
    want = {c['name']: [e['n'] for e in (r0['cells'].get(c['id']) or []) if e and e.get('n')] for c in s0['cols']}
    # ---- pastor's Awitan
    A = page(cA, 'AwitanA'); lineup(A, r0['date']); A.wait_for_function("!!document.getElementById('crew')", timeout=20000); txt = crew(A)
    ok('Lineup shows Who is serving', 'Who is serving' in txt, txt[:80])
    ok('Every role and name of that date is shown', all(role in txt and all(n in txt for n in names) for role, names in want.items() if names), (want, txt))
    ok('Both services of that date are shown', 'Church' in txt and 'Activity' in txt, txt)
    A.fill('#sd', ev['date']); A.locator('#sd').dispatch_event('change'); A.wait_for_timeout(400); ok('An event date shows the event', ev['label'] in crew(A), crew(A))
    A.fill('#sd', '2031-01-05'); A.locator('#sd').dispatch_event('change'); A.wait_for_timeout(400); ok('A date not in Takda says no one is scheduled', 'no one scheduled' in crew(A), crew(A))
    A.fill('#sd', r0['date']); A.locator('#sd').dispatch_event('change'); A.fill('#sn', 'Sunday Service'); A.wait_for_timeout(1500)
    A.evaluate("navigator.clipboard&&(navigator.clipboard.writeText=async s=>{window.__c=s})"); 
    ok('Copy who is serving button', A.locator('[data-act=crewtext]').count() == 1)
    # ---- worship team member, another device
    cB = ctx(br, {'id': 'wB', 'name': 'BZ Church', 'team': {'id': team['id'], 'key': tkey, 'role': 'team'}})
    Bp = page(cB, 'AwitanB'); Bp.goto(B + '/songs/#/sets'); Bp.wait_for_timeout(2500)
    sid = Bp.evaluate("Object.values(D.sets).filter(s=>!s.deleted&&s.name==='Sunday Service').map(s=>s.id)[0]||''")
    ok('Member device got the lineup', bool(sid)); Bp.goto(B + '/songs/#/set/' + sid); Bp.wait_for_timeout(800); tb = crew(Bp)
    ok('Member sees who is serving', all(all(n in tb for n in names) for names in want.values()), tb)
    # ---- change in Takda reaches the member
    T.click('[data-v=sched]'); T.locator('.cell').first.click(); T.fill('#otherN', 'Ptr. Edwin Test'); T.click('#otherB'); T.wait_for_timeout(4500)
    Bp.evaluate("sync()"); Bp.wait_for_function("document.getElementById('crew')&&document.getElementById('crew').textContent.includes('Ptr. Edwin Test')", timeout=30000)
    ok('A change in Takda shows in the member lineup', 'Ptr. Edwin Test' in crew(Bp))
    # ---- "This is me": a member picks their name once and sees their own dates
    Bp.goto(B + '/songs/#/sets'); Bp.wait_for_selector('#crewme', timeout=15000)
    ok('Lineups page asks which name is mine', 'Pick your name' in Bp.locator('.mine').inner_text())
    myname = 'Ptr. Edwin Test'  # put in the first box of the first date above
    Bp.select_option('#crewme', myname); Bp.wait_for_selector('details.mine .minel li', timeout=5000)
    mt = Bp.locator('details.mine').inner_text()
    ok('My schedule lists my coming dates and roles', myname in mt and s0['cols'][0]['name'] in mt, mt[:300])
    ok('My schedule links to the lineup of that date', Bp.locator('details.mine a[href="#/set/%s"]' % sid).count() == 1)
    Bp.goto(B + '/songs/#/set/' + sid); Bp.wait_for_selector('#crew mark.me', timeout=8000)
    ok('My name is highlighted in the lineup', Bp.locator('#crew mark.me').first.inner_text() == myname)
    ok('Lineup says what I do', 'You:' in Bp.locator('#crew summary').inner_text(), Bp.locator('#crew summary').inner_text())
    ok('Same name is used in Takda My schedules', Bp.evaluate("localStorage.getItem('freesched-me')") == myname)
    Bp.goto(B + '/songs/#/sets'); Bp.wait_for_selector('#crewme'); Bp.select_option('#crewme', '-'); Bp.wait_for_timeout(300)
    ok('"I am not on the schedule" hides it', Bp.locator('.mine').count() == 0)
    # ---- small group link sees nothing
    cG = ctx(br, {'id': 'wG', 'name': 'BZ Church', 'team': {'id': team['id'], 'key': gkey, 'role': 'group', 'grp': 'youth1'}})
    G = page(cG, 'AwitanG'); lineup(G, r0['date']); G.wait_for_timeout(2500)
    ok('Small group link sees who is serving (view only)', 'Ptr. Edwin Test' in crew(G), crew(G))
    TG = page(cG, 'TakdaG'); TG.goto(B + '/scheduler/'); TG.wait_for_timeout(400); TG.click('[data-v=more]'); TG.click('[data-go=awitan]')
    ok('Small group link is not offered in Takda', TG.locator('#awT').count() == 0)
    # ---- worship team link may send too
    TB = page(cB, 'TakdaB'); TB.goto(B + '/scheduler/'); TB.wait_for_timeout(400)
    TB.click('[data-v=more]'); TB.click('[data-go=awitan]'); ok('Worship team link is not offered in Takda (view only)', TB.locator('#awT').count() == 0 and 'only see' in TB.locator('#app').inner_text())
    for k, nm in ((tkey, 'worship team'), (gkey, 'small group')):
        r = api('/api/t/%s/sync' % team['id'], {'since': 0, 'changes': [{'kind': 'sched', 'id': 'hack1', 'data': {'name': 'x', 'scheds': []}, 'updated': 9999999999999}]}, k)
        ok('Server refuses a schedule from the %s link' % nm, any(x['kind'] == 'sched' for x in r.get('rejected', [])) and not any(i['kind'] == 'sched' and i['id'] == 'hack1' for i in r['items']), r.get('rejected'))
    sid_s = T.evaluate('Takda.data.set.awitan.id')
    r = api('/api/t/%s/sync' % team['id'], {'since': 0, 'changes': [{'kind': 'sched', 'id': sid_s, 'deleted': True, 'data': None, 'updated': 9999999999999}]}, tkey)
    ok('Server refuses a delete from the worship team link', any(x['kind'] == 'sched' for x in r.get('rejected', [])) and any(i['kind'] == 'sched' and i['id'] == sid_s and not i['deleted'] for i in r['items']))
    # ---- editors' link straight to Takda; members do not get it
    A.reload(); A.wait_for_selector('#crew', timeout=20000)
    ok('Editor sees Edit in Takda in the lineup', A.locator('#crew a[href*="/scheduler/#team="]').count() == 1)
    ok('Worship team member gets no edit link', Bp.locator('#crew a[href*="/scheduler/#team="]').count() == 0)
    # ---- the whole schedule is kept in the Team, for editors only
    bid = T.evaluate('Takda.data.set.awitan.id')
    r = api('/api/t/%s/sync' % team['id'], {'since': 0, 'changes': []}, tkey)
    ok('Whole schedule (days off, partners) never goes to a worship team link', not any(i['kind'] == 'tbook' for i in r['items']))
    try: api('/api/t/%s/tbooks' % team['id'], key=tkey); ok('Worship team link cannot list saved schedules', False)
    except urllib.error.HTTPError as e: ok('Worship team link cannot list saved schedules', e.code == 403)
    try: api('/api/t/%s/tbook/%s' % (team['id'], bid), key=gkey); ok('Small group link cannot open a saved schedule', False)
    except urllib.error.HTTPError as e: ok('Small group link cannot open a saved schedule', e.code == 403)
    j = api('/api/t/%s/tbook/%s' % (team['id'], bid), key=team['key'])
    ok('Editor can read the saved schedule', j['data']['name'] == 'BZ Worship Team' and len(j['data']['d']['scheds']) == 2, j.get('data', {}).get('name'))
    r = api('/api/t/%s/sync' % team['id'], {'since': 0, 'changes': [{'kind': 'tbook', 'id': bid, 'base': 1, 'data': {'name': 'old copy', 'd': {}}, 'updated': 9999999999999}]}, team['key'])
    ok('Server refuses a save made from an older copy', any(x['kind'] == 'tbook' and x['data']['name'] == 'BZ Worship Team' for x in r.get('rejected', [])), r.get('rejected'))
    # ---- second editor device (e.g. a laptop): open from Team, keep working, changes flow both ways
    cE = ctx(br, {'id': 'wE', 'name': 'BZ Church', 'team': {'id': team['id'], 'key': team['key'], 'role': 'admin'}})
    E = page(cE, 'TakdaE'); E.goto(B + '/scheduler/'); E.wait_for_timeout(500)
    ok('Open from Team button', E.locator('#bkCl').count() == 1); E.click('#bkCl'); E.wait_for_selector('#cl [data-cl]', timeout=10000)
    ok('Team schedules listed', 'BZ Worship Team' in E.locator('#cl').inner_text()); E.locator('#cl [data-cl]').first.click(); E.wait_for_timeout(800)
    ok('Opened on the second device, same schedule', E.evaluate('Takda.data.set.awitan&&Takda.data.set.awitan.id') == bid and E.evaluate('Takda.data.scheds.length') == 2 and E.locator('#bkName').input_value() == 'BZ Worship Team')
    E.evaluate("Takda.data.set.title='Born in Zion'"); E.evaluate("Takda.data.scheds[0].name='Main Church'"); E.click('[data-v=sched]'); E.click('[data-v=more]'); E.wait_for_timeout(300)
    E.evaluate("document.getElementById('bkName').dispatchEvent(new Event('change'))"); E.wait_for_timeout(200)
    E.click('[data-go=awitan]'); E.click('#awGo'); E.wait_for_function("/Saved in the Team/.test(document.getElementById('awSt').textContent)", timeout=15000)
    T.click('[data-v=sched]'); T.wait_for_function("Takda.data.scheds[0].name==='Main Church'", timeout=30000)
    ok('Change from the other device shows up by itself', T.evaluate('Takda.data.set.title') == 'Born in Zion')
    # ---- both devices changed: nothing is lost
    cA.set_offline(True); T.evaluate("Takda.data.set.title='Title from phone';Takda.render()"); T.click('[data-v=more]'); T.wait_for_timeout(3000)
    E.evaluate("Takda.data.set.title='Title from laptop'"); E.click('[data-v=sched]'); E.click('[data-v=more]'); E.click('[data-go=awitan]'); E.click('#awGo'); E.wait_for_timeout(1500)
    cA.set_offline(False); T.evaluate("window.dispatchEvent(new Event('online'))"); T.wait_for_selector('#awTeam', timeout=20000)
    ok('Both devices changed: Takda asks which to keep', 'two devices' in T.locator('#dlg').inner_text())
    T.click('#awTeam'); T.wait_for_timeout(800)
    ok('Use the Team copy: laptop change is here', T.evaluate('Takda.data.set.title') == 'Title from laptop')
    keep = T.evaluate("(()=>{const b=JSON.parse(localStorage.getItem('takda-books'));return b.map(x=>x.name)})()")
    ok('...and the phone change is kept as a separate copy', any('(this device)' in n for n in keep), keep)
    # ---- Edit in Takda from Awitan on a device that does not have it yet
    cF = ctx(br, {'id': 'wF', 'name': 'BZ Church', 'team': {'id': team['id'], 'key': team['key'], 'role': 'admin'}})
    F = page(cF, 'TakdaF'); F.goto(B + '/scheduler/#team=%s&b=%s' % (team['id'], bid)); F.wait_for_function("Takda.data.set.awitan&&Takda.data.set.awitan.id==='%s'" % bid, timeout=15000)
    ok('Edit in Takda link opens the Team schedule on a new device', F.evaluate('Takda.data.set.title') == 'Title from laptop')
    # ---- turn off
    T.click('[data-v=more]'); T.click('[data-go=awitan]'); T.wait_for_timeout(2500); T.select_option('#awT', ''); T.wait_for_timeout(1500); A.evaluate("sync()"); A.wait_for_function("Object.values(D.scheds).filter(x=>!x.deleted).length===0", timeout=20000); ok('Editor turning it off removes it from Awitan', True)
    E.evaluate('1'); E.wait_for_function('!Takda.data.set.awitan', timeout=30000); ok('Other editor device is told it left the Team, keeps its copy', E.evaluate('Takda.data.scheds.length') == 2)
    # ---- delete the separate schedule removes it
    # ---- no team: Awitan "On this device" reads Takda directly
    cL = ctx(br); TL = page(cL, 'TakdaL'); TL.goto(B + '/scheduler/'); TL.wait_for_timeout(400); TL.click('#smp2'); TL.wait_for_timeout(300)
    TL.click('[data-v=more]'); TL.click('[data-go=awitan]'); ok('No Team: Takda explains and links to Awitan', TL.locator('a[href="/songs/#/team"]').count() == 1)
    dl = TL.evaluate("Takda.data.scheds[0].rows.filter(r=>!r.text)[1].date"); nm = TL.evaluate("(()=>{const s=Takda.data.scheds[0],r=s.rows.filter(r=>!r.text)[1];return r.cells[s.cols[0].id][0].n})()")
    AL = page(cL, 'AwitanL'); lineup(AL, dl); ok('On this device: lineup shows who is serving without a Team', nm in crew(AL), crew(AL))
    AL.click('.lang [data-lang=tl]') if AL.locator('.lang [data-lang=tl]').count() else None; AL.wait_for_timeout(300); ok('Tagalog label', 'Sino ang maglilingkod' in crew(AL) or AL.locator('.lang [data-lang=tl]').count() == 0, crew(AL)[:60])
    A.screenshot(path='/tmp/awitan_crew.png')
    ok('No page errors', not ERRS, ERRS)
    br.close()
print('\nFAILED:', FAILS)
