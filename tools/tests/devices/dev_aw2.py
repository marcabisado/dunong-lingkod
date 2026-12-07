import sys;sys.path.insert(0,'/tmp');from dev_common import *
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for dn in ('phone','tablet'):
        st=json.load(open(f'/tmp/dv/aw_{dn}.json'))
        c=ctx(br,dn);c.add_init_script("try{if(!localStorage.getItem('songs-prefs'))localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'full'}))}catch(e){}")
        L=c.new_page();errs=[];L.on('pageerror',lambda e:errs.append(str(e)[:200]))
        L.goto(st['tlink']);L.wait_for_timeout(3500)
        if L.locator('#dlg [data-a=yes],#dlg [data-a=ok]').count():L.locator('#dlg [data-a=yes],#dlg [data-a=ok]').first.click();L.wait_for_timeout(1500)
        ck(dn,'Join a team with the team link',L.evaluate("(localStorage.getItem('songs-wslist')||'').includes('team')"),L.evaluate("localStorage.getItem('songs-wslist')"))
        L.goto(B+'/songs/#/set/'+st['sid']);L.wait_for_timeout(2500)
        def inview(sel):
            return L.evaluate("""(sel)=>[...document.querySelectorAll(sel)].filter(e=>{const r=e.getBoundingClientRect();return r.width>2&&getComputedStyle(e).visibility!=='hidden'}).map(e=>{const r=e.getBoundingClientRect();return [e.textContent.trim().slice(0,22),Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)]}).filter(x=>x[1]<-2||x[2]>innerWidth+2||x[4]>innerHeight+2||x[3]<-2)""",sel)
        # lineup ⋯ menu
        m=L.locator('details.menu:visible > summary').last;m.click();L.wait_for_timeout(400);L.screenshot(path=f'/tmp/dv/aw_{dn}_menu1.png')
        vis=L.locator('button:visible',has_text='Duplicate').count()
        ck(dn,'Lineup ⋯ menu opens with its items inside the screen',vis>0 and not inview('details[open] .mnu button, details[open] .mnu a'),(vis,inview('details[open] .mnu button, details[open] .mnu a')))
        L.evaluate("document.querySelectorAll('details[open]').forEach(d=>d.open=false)");L.wait_for_timeout(300)
        # header ⋯ menu → TL
        L.locator('details.menu:visible > summary').first.click();L.wait_for_timeout(400);L.screenshot(path=f'/tmp/dv/aw_{dn}_menu2.png')
        tl=L.locator('[data-lang=tl]:visible, details[open] .mnu :text("Tagalog")')
        ck(dn,'Header ⋯ menu shows the language buttons',tl.count()>0)
        if tl.count():tl.first.click();L.wait_for_timeout(500);ck(dn,'Tagalog from the menu',L.evaluate("localStorage.getItem('agapay-lang')")=='tl');L.evaluate("localStorage.setItem('agapay-lang','en');localStorage.setItem('songs-lang','en')")
        # start worship
        L.goto(B+'/songs/#/set/'+st['sid']);L.wait_for_timeout(1200)
        L.locator('[data-act=play],button:has-text("Start worship"),button:has-text("Simulan")').first.click();L.wait_for_timeout(600);L.screenshot(path=f'/tmp/dv/aw_{dn}_sw.png')
        b=L.locator('#dlg button:visible')
        ck(dn,'Start worship asks Singers or Musicians',b.count()>=2,[x.inner_text() for x in b.all()])
        b.first.click();L.wait_for_timeout(900);L.screenshot(path=f'/tmp/dv/aw_{dn}_sw2.png')
        ck(dn,'Worship view shows the song','sweet' in L.locator('body').inner_text())
        ck(dn,'Worship view: no sideways scroll',L.evaluate('document.documentElement.scrollWidth<=innerWidth+2'))
        ck(dn,'no script errors',not errs,errs);c.close()
    br.close()
