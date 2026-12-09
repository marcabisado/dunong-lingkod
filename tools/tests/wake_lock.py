"""Start worship and the lineup link keep the phone screen on (Screen Wake Lock), checked with a stand-in lock.
Run node tools/tests/server.mjs first, then: python3 tools/tests/wake_lock.py"""
import sys; import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','howto_shots'))
from demo import *
from playwright.sync_api import sync_playwright
t,songs=make_team()
sid=api(f"/api/t/{t['id']}/shares",t['key'],{'kind':'set','ref':'set1'})['sid']
STUB="""window.__wl={req:0,rel:0,held:false};Object.defineProperty(navigator,'wakeLock',{value:{request:async(type)=>{__wl.req++;__wl.held=true;const l=new EventTarget();__wl.last=l;l.released=false;l.release=async()=>{if(!l.released){l.released=true;__wl.rel++;__wl.held=false;l.dispatchEvent(new Event('release'))}};return l}}});"""
R=[]
def ok(n,c,i=''): R.append(c);print(('PASS ' if c else 'FAIL ')+n+('' if c else '  '+str(i)))
with sync_playwright() as pw:
    br=pw.chromium.launch(); c=ctx(br,'en'); c.add_init_script(STUB); p=c.new_page(); errs=[]; p.on('pageerror',lambda e:errs.append(str(e)))
    p.goto(B+f"/songs/#join={t['id']}.{t['key']}"); p.wait_for_timeout(3500)
    wl=lambda P=p:P.evaluate('window.__wl')
    ok('Songs list: screen lock not asked', wl()['req']==0, wl())
    p.evaluate("location.hash='#/set/set1'"); p.wait_for_timeout(800); p.click('main [data-act=play]'); p.wait_for_timeout(600); p.locator('dialog[open] button').nth(1).click(); p.wait_for_timeout(1200)
    ok('Start worship: screen kept on', wl()['held'] and wl()['req']==1, wl())
    p.click('[data-act=nums]'); p.wait_for_timeout(500)
    ok('Tapping tools does not ask again while held', wl()['req']==1, wl())
    p.evaluate("location.hash='#/set/set1'"); p.wait_for_timeout(900)
    ok('Leaving Start worship: screen lock let go', not wl()['held'] and wl()['rel']==1, wl())
    p.go_back(); p.wait_for_timeout(1000)
    ok('Back into Start worship: kept on again', wl()['held'], (p.evaluate('location.hash'), wl()))
    # the browser drops the lock when hidden; it is asked again when visible
    n0=wl()['req']; p.evaluate("__wl.last.release()"); p.wait_for_timeout(200)
    ok('Phone hid Awitan: lock dropped', not wl()['held'], wl())
    p.evaluate("document.dispatchEvent(new Event('visibilitychange'))"); p.wait_for_timeout(400)
    ok('Awitan back on screen: screen kept on again', wl()['held'] and wl()['req']==n0+1, wl())
    ok('No page errors (Awitan)', not errs, errs)
    q=c.new_page(); q.goto(B+f"/songs/live/#{sid}"); q.wait_for_timeout(3000)
    ok('Lineup link on a member phone: screen kept on', wl(q)['held'] and wl(q)['req']>=1, wl(q))
    br.close()
print('PASSED',sum(R),'of',len(R))
