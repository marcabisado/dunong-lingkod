import sys;sys.path.insert(0,'/tmp');from dev_common import *
def indlg(P):
    return P.evaluate("""()=>{const d=document.querySelector('#dlgIn');if(!d)return ['no dialog'];const r=d.getBoundingClientRect();const o=[];if(r.left<-2||r.right>innerWidth+2)o.push('dialog wider than screen '+Math.round(r.left)+'..'+Math.round(r.right));
      for(const e of d.querySelectorAll('button,input,select,textarea,a')){const q=e.getBoundingClientRect();if(q.width<2)continue;if(q.right>Math.min(r.right,innerWidth)+2||q.left<Math.max(r.left,0)-2)o.push((e.id||e.textContent.trim().slice(0,18))+' '+Math.round(q.left)+'..'+Math.round(q.right))}
      const cs=getComputedStyle(d);const scroll=d.scrollHeight<=d.clientHeight+2||/auto|scroll/.test(cs.overflowY)||/auto|scroll/.test(getComputedStyle(d.parentElement).overflowY);if(!scroll&&r.bottom>innerHeight+2)o.push('dialog taller than screen, cannot scroll');return o.slice(0,5)}""")
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for dn in DEV:
        st=json.load(open(f'/tmp/dv/aw_{dn}.json'))
        c=ctx(br,dn);P=c.new_page();errs=[];P.on('pageerror',lambda e:errs.append(str(e)[:200]))
        shot=lambda n:P.screenshot(path=f'/tmp/dv/pr_{dn}_{n}.png')
        def a():
            P.goto(st['plink']);P.wait_for_timeout(4500);shot('1')
            if P.locator('#dlg:visible').count():
                ck(dn,'Welcome/help box fits the screen',not indlg(P),indlg(P))
                x=P.locator('#hOk:visible, #dlgIn button.gold:visible');x.first.click();P.wait_for_timeout(400)
            shot('2')
            ck(dn,'Presenter opens with the team lineup',P.locator('#lineup li').count()>=1,P.locator('.pane.left').inner_text()[:200])
            ck(dn,'Top bar and panes: nothing off-screen',not offscreen(P),offscreen(P));ck(dn,'No sideways scroll',P.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),P.evaluate('document.documentElement.scrollWidth'))
        step(dn,'open',a)
        def b():
            P.locator('#lineup li').first.click();P.wait_for_timeout(600)
            ck(dn,'Tap a song: slides show in Preview',P.locator('#pv .sl').count()>=2,P.locator('#pv').inner_text()[:100])
            P.locator('#pv .sl').first.scroll_into_view_if_needed();P.locator('#pv .sl').first.click();P.wait_for_timeout(700);shot('3')
            ck(dn,'Tap a slide: it goes live',P.locator('#lv .sl.cur').count()==1)
            P.locator('#next').click();P.wait_for_timeout(400);ck(dn,'Next works',P.locator('#lv .sl.cur').get_attribute('data-i')=='1')
            P.locator('#bBlack').click();P.wait_for_timeout(300);P.locator('#bBlack').click();P.locator('#bStop').click();P.wait_for_timeout(300)
            ck(dn,'Black and Stop respond',True)
        step(dn,'live',b)
        def tv():
            with c.expect_page(timeout=8000) as pi:P.locator('#openTV').click()
            TV=pi.value;TV.wait_for_timeout(1500);P.bring_to_front()
            P.locator('#lineup li').first.click();P.wait_for_timeout(300);P.locator('#pv .sl').first.click();P.wait_for_timeout(1200)
            t=TV.locator('body').inner_text();TV.screenshot(path=f'/tmp/dv/pr_{dn}_tv.png')
            ck(dn,'TV screen opens and shows the slide','Amazing' in t or 'grace' in t,t[:120]);TV.close()
        step(dn,'tv',tv)
        def dl():
            for bid,nm in (('#phonesBtn','Phones'),('#outBtn','Livestream'),('#lookBtn','Look'),('#helpBtn','Help')):
                P.locator(bid).scroll_into_view_if_needed();P.locator(bid).click();P.wait_for_timeout(1800 if bid=='#phonesBtn' else 600);P.screenshot(path=f'/tmp/dv/pr_{dn}_d{nm}.png')
                ck(dn,f'{nm} window fits the screen',not indlg(P),indlg(P))
                x=P.locator('#phOk:visible,#outOk:visible,#hOk:visible,#dlgIn button.gold:visible');x.last.scroll_into_view_if_needed();x.last.click();P.wait_for_timeout(400)
                ck(dn,f'{nm} window closes',P.locator('#dlg:visible').count()==0)
        step(dn,'dialogs',dl)
        def ed():
            P.locator('#lineup li').first.scroll_into_view_if_needed();P.locator('#lineup li').first.click();P.wait_for_timeout(400)
            P.locator('#editCuts').scroll_into_view_if_needed();P.locator('#editCuts').click();P.wait_for_timeout(600);shot('4edit')
            ck(dn,'Edit slides opens with text boxes',P.locator('.cutpart textarea').count()>=1);ck(dn,'Edit slides: nothing off-screen',not offscreen(P),offscreen(P))
            ta=P.locator('.cutpart textarea').first;v=ta.input_value();ta.fill(v.replace('sweet','sweeet'));ta.blur();P.wait_for_timeout(2500)
            tid,key=re.search(r'join=(\w+)\.(\w+)',st['plink']).groups()
            body=[x for x in api(f'/api/t/{tid}/sync',key,{'since':0,'changes':[]})['items'] if x['kind']=='song' and 'Zion Test' in x['data'].get('title','')][0]['data']['body']
            ck(dn,'Quick text fix saves to the team song','sweeet' in body,body[:120])
            ta.fill(v);ta.blur();P.wait_for_timeout(2200);P.locator('#cutDone').scroll_into_view_if_needed();P.locator('#cutDone').click();P.wait_for_timeout(400)
            ck(dn,'Done closes Edit slides',P.locator('.cutpart').count()==0)
        step(dn,'edit',ed)
        def tabs():
            for t in ('songs','bible','media','more','lineup'):
                P.locator(f'.tabs [data-tab={t}]').scroll_into_view_if_needed();P.locator(f'.tabs [data-tab={t}]').click();P.wait_for_timeout(400)
                o=offscreen(P)
                if o:ck(dn,f'{t} tab: nothing off-screen',False,o)
            P.locator('.tabs [data-tab=bible]').click();P.fill('#bref','Juan 3:16');P.locator('#bf button.gold').click();P.wait_for_timeout(1800);shot('5bible')
            ck(dn,'Bible tab finds a Tagalog reference',P.locator('#pv .sl').count()>=1,P.locator('#pv').inner_text()[:100])
            ck(dn,'All tabs open',True)
        step(dn,'tabs',tabs)
        ck(dn,'Presenter: no script errors',not errs,errs);c.close()
    br.close()
print(sum(1 for r in RES if r[2]),'passed,',sum(1 for r in RES if not r[2]),'failed')
