import sys;sys.path.insert(0,'/tmp');from dev_common import *
INIT="try{if(location.pathname.startsWith('/songs')&&!localStorage.getItem('songs-prefs'))localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'full'}))}catch(e){}"
def until(fn,to=40):
    t0=time.time()
    while time.time()-t0<to:
        try:
            if fn():return time.time()-t0
        except Exception:pass
        time.sleep(0.05)
    return None
with sync_playwright() as pw:
    br=pw.chromium.launch()
    t=api('/api/teams',body={'name':'Lag'});now=int(time.time()*1000)
    body="Verse 1:\nAmazing grace how sweet the sound\nThat saved a wretch like me\n\nChorus:\nMy chains are gone\n"
    api(f"/api/t/{t['id']}/sync",t['key'],{'since':0,'changes':[{'kind':'song','id':'a','data':{'id':'a','title':'Amazing Grace','key':'G','body':body},'updated':now},{'kind':'song','id':'b','data':{'id':'b','title':'Second Song','key':'C','body':'Verse:\nline'},'updated':now},{'kind':'set','id':'s','data':{'id':'s','name':'Sunday','date':time.strftime('%Y-%m-%d'),'items':[{'song':'a'}]},'updated':now}]})
    link=B+f"/songs/#join={t['id']}.{t['key']}"
    def awitan(dn):
        c=ctx(br,dn);c.add_init_script(INIT);p=c.new_page();p.goto(link);p.wait_for_timeout(3500)
        if p.locator('#dlg [data-a=yes],#dlg [data-a=ok]').count():p.locator('#dlg [data-a=yes],#dlg [data-a=ok]').first.click();p.wait_for_timeout(1500)
        return c,p
    cA,A=awitan('phone');cB,Bp=awitan('phone')
    cP=ctx(br,'laptop');P=cP.new_page();P.goto(B+f"/presenter/#join={t['id']}.{t['key']}");P.wait_for_timeout(4000)
    if P.locator('#hOk:visible').count():P.click('#hOk')
    with cP.expect_page() as pi:P.click('#openTV')
    TV=pi.value;TV.wait_for_timeout(1000);P.bring_to_front()
    P.locator('#lineup li').first.click();P.wait_for_timeout(300);P.locator('#pv .sl').first.click();P.wait_for_timeout(800)
    Bp.goto(B+'/songs/#/set/s');Bp.wait_for_timeout(1500)
    # 1. lyric fix in Awitan A -> TV, and -> other phone
    A.goto(B+'/songs/#/edit/a');A.wait_for_timeout(700);v=A.locator('#ef textarea[name=body]').input_value()
    A.fill('#ef textarea[name=body]',v.replace('sweet','SWEET'));A.locator('#ef button[type=submit]').last.click();t0=time.time()
    d=until(lambda:'SWEET' in TV.locator('body').inner_text());print('Awitan fixes a word -> church TV: %s'%('%.1f s'%d if d else 'not within 40 s'))
    # 2. lineup change in Awitan A -> Presenter list and other Awitan phone
    A.goto(B+'/songs/#/set/s');A.wait_for_timeout(700);A.click('[data-act=add]');A.wait_for_timeout(300);A.locator('#pl li',has_text='Second Song').locator('input').check();A.click('#dlg [data-a=ok]');t0=time.time()
    d1=until(lambda:'Second Song' in P.locator('#lineup').inner_text());d2=until(lambda:'Second Song' in Bp.locator('body').inner_text(),75)
    print('Awitan adds a song to the lineup -> Presenter: %s'%('%.1f s'%d1 if d1 else 'not within 40 s'));print('  ... -> another phone with Awitan open: %s (counted from when the Presenter had it)'%('%.1f s'%(d2) if d2 is not None else 'not within 75 s'))
    # 3. Presenter quick fix -> Awitan phone B
    Bp.goto(B+'/songs/#/song/a');Bp.wait_for_timeout(1200)
    P.locator('#lineup li').first.click();P.wait_for_timeout(300);P.click('#editCuts');P.wait_for_timeout(400);ta=P.locator('.cutpart textarea').first;ta.fill(ta.input_value().replace('wretch','WRETCH'));ta.blur();t0=time.time()
    d=until(lambda:'WRETCH' in Bp.locator('body').inner_text(),75);print('Presenter quick fix -> Awitan phone: %s'%('%.1f s'%d if d else 'not within 75 s'));P.click('#cutDone')
    # 4. slide change on Presenter -> member phone following (lineup link)
    P.click('#phonesBtn');P.wait_for_timeout(2500);url=[x.input_value() for x in P.locator('#dlgIn input').all() if '/songs/live/' in x.input_value()][0].replace('https://agapay.dunong.org',B);P.click('#phOk')
    cM=ctx(br,'phone');M=cM.new_page();M.goto(url);M.wait_for_timeout(3500)
    P.locator('#lineup li').first.click();P.wait_for_timeout(300);P.locator('#pv .sl').first.click();P.wait_for_timeout(3000)
    cur=lambda:M.evaluate("(()=>{const e=document.querySelector('.sec.cur');return e?e.innerText.slice(0,30):''})()")
    c0=cur();P.locator('#pv .sl').nth(1).click();d=until(lambda:cur()!=c0 and cur()!='',30);print('Presenter next slide -> member phone highlight: %s'%('%.1f s'%d if d else 'not within 30 s (%r)'%c0))
    # 5. load times
    for nm,u in (('Awitan',link),('Presenter',B+f"/presenter/#join={t['id']}.{t['key']}"),('Pangaral',B+'/sermon-slides/'),('Lineup link',url)):
        c=ctx(br,'phone');c.add_init_script(INIT);p=c.new_page();t0=time.time();p.goto(u,wait_until='load');a=time.time()-t0
        sel={'Awitan':'main','Presenter':'#lineup li','Pangaral':'#findBtn','Lineup link':'.sec'}[nm];dd=until(lambda:p.locator(sel).count()>0 and p.locator(sel).first.is_visible(),20)
        print('%s first open (no saved copy), local server: page %.1f s, usable %.1f s'%(nm,a,a+(dd or 0)));c.close()
    br.close()
