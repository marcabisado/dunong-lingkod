"""Awitan push reminders, in the browser. Run: TEST_VAPID_PUBLIC=… TEST_VAPID_PRIVATE=… node tools/tests/server.mjs, then python3 tools/tests/push_ui.py
The phone's push service is stood in by server.mjs (/__push/…); the service worker's push handler gets a real push through Chrome DevTools."""
import json, urllib.request, urllib.error, datetime
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'; FAILS = []; ERRS = []
def ok(n, c, i=''):
    print(('PASS ' if c else 'FAIL ') + n + ('' if c else ' :: ' + str(i)))
    if not c: FAILS.append(n)
def api(path, body=None, key=None):
    h = {'Content-Type': 'application/json'}
    if key: h['Authorization'] = 'Bearer ' + key
    return json.load(urllib.request.urlopen(urllib.request.Request(B + path, data=json.dumps(body).encode() if body is not None else None, headers=h)))
get = lambda p: urllib.request.urlopen(B + p).read()
today = datetime.date.today(); D1 = today + datetime.timedelta(days=10); D2 = today + datetime.timedelta(days=17)
cron = lambda d: get('/__cron?t=%d' % int(datetime.datetime(d.year, d.month, d.day, 1, 0, tzinfo=datetime.timezone.utc).timestamp() * 1000 - 3 * 864e5))
team = api('/api/teams', {'name': 'BZ Church'}); tkey = api('/api/t/%s/keys' % team['id'], {'role': 'team'}, team['key'])['key']
api('/api/t/%s/sync' % team['id'], {'since': 0, 'changes': [{'kind': 'sched', 'id': 'bk1', 'updated': 1, 'data': {'id': 'bk1', 'name': 'Worship team', 'scheds': [{'name': 'Church', 'cols': ['Worship leader', 'Keyboard'],
  'rows': [{'d': str(D1), 't': '9:00 AM', 'l': '', 'x': 0, 'c': [['Sis. Joy Reyes'], ['Bro. Ben']]}, {'d': str(D2), 't': '9:00 AM', 'l': '', 'x': 0, 'c': [['Bro. Ben'], ['Sis. Ana']]}]}]}}]}, team['key'])
STUB = """
(()=>{const eps={};let sub=null;
  Object.defineProperty(window,'Notification',{value:{permission:'default',requestPermission:async()=>'granted'},configurable:true});
  const pm={getSubscription:async()=>sub,subscribe:async()=>{const k=await crypto.subtle.generateKey({name:'ECDH',namedCurve:'P-256'},true,['deriveBits']);
    const raw=new Uint8Array(await crypto.subtle.exportKey('raw',k.publicKey)),b=u=>btoa(String.fromCharCode(...u)).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'');
    const ep='http://localhost:8800/__push/ui',keys={p256dh:b(raw),auth:b(crypto.getRandomValues(new Uint8Array(16)))};
    sub={endpoint:ep,toJSON:()=>({endpoint:ep,keys}),unsubscribe:async()=>{sub=null;window.__unsub=1;return true}};window.__subs=(window.__subs||0)+1;return sub}};
  if(!('PushManager' in window))window.PushManager=function(){};
  Object.defineProperty(navigator,'serviceWorker',{value:{ready:Promise.resolve({pushManager:pm}),register:async()=>({}),getRegistrations:async()=>[]},configurable:true});
})();"""
def ctx(br, key, role, ua=None, stub=True):
    c = br.new_context(viewport={'width': 390, 'height': 844}, user_agent=ua) if ua else br.new_context(viewport={'width': 390, 'height': 844})
    c.route('https://songs-api.dunong.org/**', lambda r: r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.dunong.org', B))))
    ws = {'id': 'w1', 'name': 'BZ Church', 'team': {'id': team['id'], 'key': key, 'role': role}}
    c.add_init_script("try{localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'full',myName:'Tester',nameAsked:1,welcome:false}));localStorage.setItem('songs-seeded','1');if(!localStorage.getItem('songs-wslist')){localStorage.setItem('songs-wslist'," + json.dumps(json.dumps([{'id': 'local', 'name': ''}, ws])) + ");localStorage.setItem('songs-wscur','w1')}}catch(e){}" + (STUB if stub else ''))
    return c
def pg(c, tag):
    p = c.new_page(); p.on('pageerror', lambda e: ERRS.append(tag + ' ' + str(e))); return p
with sync_playwright() as p:
    br = p.chromium.launch()
    A = pg(ctx(br, tkey, 'team'), 'A'); A.goto(B + '/songs/#/sets'); A.wait_for_selector('#crewme', timeout=20000)
    A.select_option('#crewme', 'Sis. Joy Reyes'); A.wait_for_selector('[data-act=crewpush]')
    ok('My schedule has Remind me 3 days before', 'Remind me 3 days before' in A.locator('[data-act=crewpush]').inner_text())
    A.click('[data-act=crewpush]'); A.wait_for_selector('#dlg [data-a=on]'); ok('Dialog explains what the reminder says', 'role, the service and the time' in A.locator('#dlg').inner_text())
    A.click('#dlg [data-a=on]'); A.wait_for_function("document.querySelector('[data-act=crewpush]')&&/Reminders on/.test(document.querySelector('[data-act=crewpush]').textContent)", timeout=10000)
    ok('Turned on: button says Reminders on', True)
    get('/__pushes'); A.click('[data-act=crewpush]'); A.click('#dlg [data-a=test]'); A.wait_for_timeout(1500)
    ok('Send a test reaches the phone', any(x['path'] == '/__push/ui' for x in json.loads(get('/__pushes'))))
    A.keyboard.press('Escape')
    cron(D1); ps = json.loads(get('/__pushes')); ok('Morning run 3 days before reminds this phone', any(x['path'] == '/__push/ui' for x in ps), ps)
    A.select_option('#crewme', 'Bro. Ben'); A.wait_for_timeout(1200)
    cron(D2); ps = json.loads(get('/__pushes')); ok('Picking another name moves the reminders to that name', any(x['path'] == '/__push/ui' for x in ps), ps)
    A.click('[data-act=crewpush]'); A.click('#dlg [data-a=off]'); A.wait_for_timeout(1200)
    try: api('/api/t/%s/push/test' % team['id'], {'endpoint': B + '/__push/ui'}, tkey); ok('Turned off on the server', False)
    except urllib.error.HTTPError as e: ok('Turned off on the server', e.code == 404)
    ok('...and the browser subscription is removed', A.evaluate('window.__unsub') == 1)
    # iPhone in Safari (not on the Home Screen)
    I = pg(ctx(br, tkey, 'team', ua='Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1'), 'I')
    I.goto(B + '/songs/#/sets'); I.wait_for_selector('#crewme', timeout=20000); I.select_option('#crewme', 'Sis. Joy Reyes'); I.click('[data-act=crewpush]'); I.wait_for_selector('#dlg ol')
    ok('iPhone in Safari: explains Add to Home Screen first', 'Add to Home Screen' in I.locator('#dlg').inner_text())
    # the real service worker shows the notification and opens the lineups when tapped
    br2 = p.chromium.launch(channel='chromium')  # the full Chromium: the headless shell has no notifications
    c2 = br2.new_context(); c2.grant_permissions(['notifications'], origin=B); W = c2.new_page();     W.goto(B + '/songs/'); W.evaluate("navigator.serviceWorker.register('/songs/sw.js',{scope:'/songs/'})"); W.wait_for_function("navigator.serviceWorker.ready.then(()=>true)", timeout=20000)
    cdp = c2.new_cdp_session(W); regs = []
    cdp.on('ServiceWorker.workerRegistrationUpdated', lambda e: regs.extend(e['registrations'])); cdp.send('ServiceWorker.enable'); W.wait_for_timeout(800)
    rid = [r for r in regs if r['scopeURL'].endswith('/songs/')][0]['registrationId']
    cdp.send('ServiceWorker.deliverPushMessage', {'origin': B, 'registrationId': rid, 'data': json.dumps({'title': 'Serving in 3 days · Sun, Dec 20', 'body': 'Worship leader · Church · 9:00 AM', 'url': '/songs/#/sets', 'tag': 'serve-x'})})
    W.wait_for_timeout(1500); n = W.evaluate("navigator.serviceWorker.ready.then(r=>r.getNotifications()).then(ns=>ns.map(x=>[x.title,x.body,x.data&&x.data.url]))")
    ok('Service worker shows the reminder', n and n[0][0].startswith('Serving in 3 days') and 'Worship leader' in n[0][1] and n[0][2] == '/songs/#/sets', n)
    ok('No page errors', not ERRS, ERRS)
    br2.close(); br.close()
print('\nFAILED:', FAILS)
