"""Checks (run: node tools/tests/server.mjs, then python3 tools/tests/install_e2e.py): Pangaral joins a team from a pasted link, and Awitan shows the Messenger / Facebook notice."""
import json,urllib.request,re
from playwright.sync_api import sync_playwright
B='http://localhost:8800'
req=urllib.request.Request(B+'/api/teams',data=json.dumps({'name':'Born in Zion'}).encode(),headers={'Content-Type':'application/json'},method='POST')
T=json.loads(urllib.request.urlopen(req).read());link=f"https://agapay.dunong.org/songs/#join={T['id']}.{T['key']}"
res=[]
def chk(n,ok,d=''):res.append(ok);print(('PASS ' if ok else 'FAIL ')+n,'' if ok else d)
with sync_playwright() as p:
    b=p.chromium.launch()
    def route(c):
        def h(r):
            try:r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.marc-abisado.workers.dev',B)))
            except Exception:
                try:r.abort()
                except Exception:pass
        c.route('https://songs-api.marc-abisado.workers.dev/**',h)
    c=b.new_context();route(c);pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(B+'/sermon-slides/');pg.wait_for_timeout(1200)
    pg.click('#awBtn');pg.wait_for_timeout(400)
    chk('Pangaral: paste box shows when no team',pg.locator('#awJoinBox').is_visible())
    pg.fill('#awJl','hello');pg.click('#awJb');pg.wait_for_timeout(300)
    chk('Pangaral: bad link message','not a team link' in pg.locator('#awMsg').inner_text(),pg.locator('#awMsg').inner_text())
    pg.fill('#awJl',link);pg.click('#awJb');pg.wait_for_timeout(1500)
    chk('Pangaral: joined with pasted link',pg.locator('#awTeamBox').is_visible() and not pg.locator('#awJoinBox').is_visible(),pg.locator('#awMsg').inner_text())
    chk('Pangaral: no script errors',not errs,errs)
    # Awitan inside Messenger
    c2=b.new_context(user_agent='Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36 [FB_IAB/Orca-Android;FBAV/450.0]',permissions=['clipboard-read','clipboard-write']);route(c2);q=c2.new_page();e2=[];q.on('pageerror',lambda e:e2.append(str(e)))
    q.goto(B+f"/songs/#join={T['id']}.{T['key']}");q.wait_for_timeout(2500)
    n=q.locator('.iabnote')
    chk('Awitan in Messenger: team-link notice',n.count()==1 and 'team link opened inside Messenger' in n.inner_text(),n.inner_text() if n.count() else 'none')
    n.locator('[data-k=copy]').click();q.wait_for_timeout(300)
    clip=q.evaluate('navigator.clipboard.readText()')
    chk('Awitan in Messenger: copies the full team link','#join='+T['id'] in clip,clip)
    n.locator('[data-k=x]').click();chk('Awitan in Messenger: notice closes',q.locator('.iabnote').count()==0)
    c3=b.new_context();route(c3);r=c3.new_page();r.goto(B+'/songs/');r.wait_for_timeout(1500)
    chk('Awitan in Chrome: no notice',r.locator('.iabnote').count()==0)
    chk('Awitan: no script errors',not e2,e2)
    b.close()
print('ALL PASS' if all(res) else 'SOME FAILED')
