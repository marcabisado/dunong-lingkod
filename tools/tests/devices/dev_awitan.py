import sys;sys.path.insert(0,'/tmp');from dev_common import *
TODAY=time.strftime('%Y-%m-%d')
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for dn in DEV:
        c=ctx(br,dn,permissions=['clipboard-read','clipboard-write']);L=c.new_page();errs=[];L.on('pageerror',lambda e:errs.append(str(e)[:200]))
        shot=lambda n:L.screenshot(path=f'/tmp/dv/aw_{dn}_{n}.png')
        st={}
        def first():
            L.goto(B+'/songs/');L.wait_for_timeout(1500);shot('1first')
            ck(dn,'Awitan opens',L.locator('body').inner_text().strip()!='' )
            st['first']=L.locator('body').inner_text()[:300]
        step(dn,'first run',first)
        def setup():
            n=0
            while L.locator('.wz').count() and L.locator('.wz').first.is_visible() and n<10:
                n+=1;ck(dn,f'Setup step {n}: nothing off-screen',not offscreen(L),offscreen(L));L.screenshot(path=f'/tmp/dv/aw_{dn}_wz{n}.png')
                for w in ('next','later','finish'):
                    b=L.locator(f'.wz [data-w={w}]:visible')
                    if b.count():b.first.click();break
                L.wait_for_timeout(500)
            ck(dn,'First-time setup can be finished',not(L.locator('.wz').count() and L.locator('.wz').first.is_visible()),n)
            shot('2aftersetup')
        step(dn,'setup',setup)
        def team():
            L.goto(B+'/songs/#/team');L.wait_for_timeout(1000);L.fill('#mk input[name=n]','Zion '+dn)
            cb=L.locator('#mk input[name=c]')
            if cb.count():cb.check()
            L.click('#mk button.btn');L.wait_for_timeout(500)
            if L.locator('#dlg [data-a=yes]').count():L.locator('#dlg [data-a=yes]').click()
            L.wait_for_timeout(2500);shot('3team')
            ok=L.locator('.linkbox input').count()>0 and 'join=' in L.locator('.linkbox input').first.input_value()
            ck(dn,'Make a team, team links shown',ok);ck(dn,'Team page: nothing off-screen',not offscreen(L),offscreen(L))
            st['plink']=L.locator('input[value*="/presenter/#join="]').first.input_value().replace('https://agapay.dunong.org',B) if ok else ''
            st['tlink']=L.locator('.linkbox input').first.input_value().replace('https://agapay.dunong.org',B) if ok else ''
        step(dn,'team',team)
        def song():
            L.goto(B+'/songs/#/songs');L.wait_for_timeout(600);shot('4songs')
            L.goto(B+'/songs/#/edit/new');L.wait_for_timeout(600)
            L.fill('#ef input[name=title]','Zion Test Song');L.fill('#ef textarea[name=body]','[Verse 1]\nG        C       G\nAmazing grace how sweet the sound\n         D\nThat saved a wretch like me\n\n[Chorus]\nG\nMy chains are gone I have been set free')
            shot('5edit');ck(dn,'Song editor: nothing off-screen',not offscreen(L),offscreen(L))
            L.locator('#ef button[type=submit]').last.click();L.wait_for_timeout(900);shot('6song')
            ck(dn,'Save a song, chords shown','Amazing grace' in L.locator('body').inner_text() and L.locator('.ch,.chord,.c').count()>0,L.locator('body').inner_text()[:200])
            ck(dn,'Song page: nothing off-screen',not offscreen(L),offscreen(L))
            ck(dn,'Song page: no sideways scroll',L.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),L.evaluate('document.documentElement.scrollWidth'))
        step(dn,'song',song)
        def lineup():
            L.goto(B+'/songs/#/sets');L.wait_for_timeout(500);L.click('[data-act=new]');L.wait_for_timeout(500)
            st['sid']=re.search(r'#/set/(\w+)',L.url).group(1);L.fill('#sn','Sunday');L.fill('#sd',TODAY);L.locator('#sd').dispatch_event('change')
            L.click('[data-act=add]');L.wait_for_timeout(400);shot('7pick');L.locator('#pl li',has_text='Zion Test Song').locator('input').check();L.click('#dlg [data-a=ok]');L.wait_for_timeout(1500);shot('8lineup')
            ck(dn,'Make a lineup with a song',L.locator('#setl li').count()==1)
            ck(dn,'Lineup page: nothing off-screen',not offscreen(L),offscreen(L))
        step(dn,'lineup',lineup)
        def play():
            L.locator('#setl li a.t').first.click();L.wait_for_timeout(900);shot('9play')
            ck(dn,'Open the song from the lineup','Amazing grace' in L.locator('body').inner_text())
            ck(dn,'Play view: nothing off-screen',not offscreen(L),offscreen(L))
            st['playtxt']=[b.inner_text().strip()[:18] for b in L.locator('button:visible').all()][:30]
        step(dn,'play',play)
        def share():
            L.goto(B+'/songs/#/set/'+st['sid']);L.wait_for_timeout(700)
            v=[x.input_value() for x in L.locator('input[readonly]').all() if '/songs/live/' in x.input_value()]
            st['live']=v[0].replace('https://agapay.dunong.org',B) if v else ''
            if not v:
                L.locator('.sharerow [data-act=link],.sharerow [data-act=share],[data-act=link]').first.click();L.wait_for_timeout(1500);shot('10share')
                v=[x.input_value() for x in L.locator('input').all() if '/songs/live/' in x.input_value()];st['live']=v[0].replace('https://agapay.dunong.org',B) if v else ''
                if not v:
                    try:st['live']=L.evaluate('navigator.clipboard.readText()').replace('https://agapay.dunong.org',B)
                    except Exception:pass
            ck(dn,'Lineup link made','/songs/live/' in st.get('live',''),st.get('live'))
        step(dn,'share',share)
        def live():
            V=c.new_page();V.on('pageerror',lambda e:errs.append('LIVE '+str(e)[:200]));V.goto(st['live']);V.wait_for_timeout(2500);V.screenshot(path=f'/tmp/dv/aw_{dn}_11live.png')
            ck(dn,'Lineup link shows the lyrics','Amazing grace' in V.locator('body').inner_text(),V.locator('body').inner_text()[:200])
            ck(dn,'Lineup link: no sideways scroll',V.evaluate('document.documentElement.scrollWidth<=innerWidth+2'));ck(dn,'Lineup link: nothing off-screen',not offscreen(V),offscreen(V));V.close()
        step(dn,'live',live)
        def lang():
            L.goto(B+'/songs/#/songs');L.wait_for_timeout(500)
            b=L.locator('[data-lang=tl],#langTl,button:has-text("TL")').first;b.click();L.wait_for_timeout(500);shot('12tl')
            ck(dn,'Tagalog toggle',L.evaluate("localStorage.getItem('agapay-lang')")=='tl');ck(dn,'Tagalog: nothing off-screen',not offscreen(L),offscreen(L))
        step(dn,'lang',lang)
        ck(dn,'Awitan: no script errors',not errs,errs)
        json.dump(st,open(f'/tmp/dv/aw_{dn}.json','w'));c.close()
    br.close()
print(sum(1 for r in RES if r[2]),'passed,',sum(1 for r in RES if not r[2]),'failed')
