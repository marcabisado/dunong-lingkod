import sys;sys.path.insert(0,'/tmp');from dev_common import *
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for dn in DEV:
        st=json.load(open(f'/tmp/dv/aw_{dn}.json'))
        c=ctx(br,dn,accept_downloads=True);S=c.new_page();errs=[];S.on('pageerror',lambda e:errs.append(str(e)[:200]))
        shot=lambda n:S.screenshot(path=f'/tmp/dv/pg_{dn}_{n}.png')
        def a():
            S.goto(B+'/sermon-slides/');S.wait_for_timeout(1500);shot('1')
            ck(dn,'Pangaral opens: nothing off-screen',not offscreen(S),offscreen(S));ck(dn,'Pangaral: no sideways scroll',S.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),S.evaluate('document.documentElement.scrollWidth'))
            S.fill('#text','Our text today is John 3:16 and Juan 3:17. **God loves the world.** Then Mga Gawa 2:38 and Romans 8:28.');S.locator('#findBtn').click();S.wait_for_timeout(4000);shot('2')
            n=S.locator('#list li, .vlist li, [data-ref]').count();txt=S.locator('body').inner_text()
            ck(dn,'Finds English and Tagalog verses and the main point',all(k in txt for k in ['John 3:16','3:17','2:38','Romans 8:28']) and 'God loves the world' in txt,txt[:300])
            ck(dn,'After finding: nothing off-screen',not offscreen(S),offscreen(S));ck(dn,'After finding: no sideways scroll',S.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),S.evaluate('document.documentElement.scrollWidth'))
        step(dn,'find',a)
        def b():
            S.locator('#present').scroll_into_view_if_needed();S.locator('#present').click();S.wait_for_timeout(1500);shot('3')
            ck(dn,'Present shows a slide',S.locator('#stage').is_visible() and S.locator('#stage canvas').count()>0,S.locator('#stage').inner_html()[:150])
            r=S.evaluate("(()=>{const c=document.querySelector('#stage canvas').getBoundingClientRect();return [c.width,c.height,innerWidth,innerHeight]})()")
            ck(dn,'Slide fits the screen',r[0]<=r[2]+2 and r[1]<=r[3]+2 and r[0]>r[2]*0.6,r)
            if DEV[dn].get('has_touch'):
                S.touchscreen.tap(r[2]*0.8,r[3]*0.5);S.wait_for_timeout(500)
            else:S.keyboard.press('ArrowRight');S.wait_for_timeout(500)
            shot('4');S.keyboard.press('Escape');S.wait_for_timeout(500)
            if S.locator('#stage').is_visible():
                x=S.locator('#stage button:visible');ck(dn,'Present has a way to close on touch',x.count()>0,S.locator('#stage').inner_text()[:100])
                if x.count():x.first.click();S.wait_for_timeout(400)
        step(dn,'present',b)
        def d():
            S.evaluate("document.querySelector('#stage')&&(document.querySelector('#stage').hidden||0)")
            for bid,ext in (('#pptx','.pptx'),('#pdf','.pdf')):
                with S.expect_download(timeout=30000) as dl:S.locator(bid).click()
                f=dl.value;p=f.path();import os
                ck(dn,f'Download {ext}',f.suggested_filename.endswith(ext) and os.path.getsize(p)>5000,(f.suggested_filename,os.path.getsize(p)))
        step(dn,'download',d)
        def e():
            S.locator('#awBtn').scroll_into_view_if_needed();S.locator('#awBtn').click();S.wait_for_timeout(800)
            S.fill('#awJl',st['tlink'].replace(B,'https://agapay.dunong.org'));S.locator('#awJb').click();S.wait_for_timeout(2500);shot('5')
            ck(dn,'Join the team by pasting the link',S.locator('#awTeamBox').is_visible(),S.locator('#awMsg').inner_text())
            ck(dn,'Send panel: nothing off-screen',not offscreen(S),offscreen(S))
            S.locator('#awSend').click();S.wait_for_timeout(3000);shot('6')
            tid,key=re.search(r'join=(\w+)\.(\w+)',st['tlink']).groups()
            r=urllib.request.Request(B+f'/api/t/{tid}/sets',headers={'Authorization':'Bearer '+key});sets=json.loads(urllib.request.urlopen(r).read())['sets']
            ck(dn,'Sermon slides sent into the lineup',any(i.get('deck') for s in sets for i in s['data'].get('items',[])),S.locator('#awMsg').inner_text())
        step(dn,'send',e)
        ck(dn,'Pangaral: no script errors',not errs,errs);c.close()
    br.close()
print(sum(1 for r in RES if r[2]),'passed,',sum(1 for r in RES if not r[2]),'failed')
