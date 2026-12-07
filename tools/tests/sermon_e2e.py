"""End-to-end check of sermon slides across the Awitan Team (run: node tools/tests/server.mjs, then python3 tools/tests/sermon_e2e.py):
Pangaral -> lineup, Awitan reading view and Messenger text, replacing from a second device, Presenter looks, phones following."""
import re,time,json,urllib.request
from playwright.sync_api import sync_playwright
B='http://localhost:8800';ERR=[];RES=[]
def ck(n,ok,d=''):RES.append(ok);print(('PASS ' if ok else 'FAIL ')+n+('' if ok else '  -> '+str(d)[:300]),flush=True)
def route(ctx):
    def h(r):
        try:r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.dunong.org',B)))
        except Exception:
            try:r.abort()
            except Exception:pass
    ctx.route('https://songs-api.dunong.org/**',h)
def w(p,t):
    p.on('pageerror',lambda e:ERR.append(f'{t} PAGEERROR {e}'))
    p.on('console',lambda m:ERR.append(f'{t} {m.text}') if m.type=='error' and 'Failed to load' not in m.text else None);return p
def api(path,key,body=None):
    r=urllib.request.Request(B+path,method='POST' if body is not None else 'GET',data=json.dumps(body).encode() if body is not None else None,headers={'Content-Type':'application/json','Authorization':'Bearer '+key})
    return json.loads(urllib.request.urlopen(r).read())
def waitf(f,t=15):
    e=time.time()+t
    while time.time()<e:
        try:
            v=f()
            if v:return v
        except Exception:pass
        time.sleep(.4)
TODAY=time.strftime('%Y-%m-%d')
INIT="""try{if(location.pathname.startsWith('/songs')&&!localStorage.getItem('songs-prefs'))localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'full',myName:'Tester',nameAsked:1}))}catch(e){}"""
with sync_playwright() as pw:
    br=pw.chromium.launch()
    c=br.new_context(viewport={'width':1280,'height':860});route(c);c.add_init_script(INIT)
    L=w(c.new_page(),'AW');L.goto(B+'/songs/#/team');L.wait_for_timeout(1200)
    L.fill('#mk input[name=n]','Zion');cb=L.locator('#mk input[name=c]')
    if cb.is_checked():cb.uncheck()
    L.click('#mk button.btn');L.wait_for_timeout(500);L.locator('#dlg [data-a=yes]').click();L.wait_for_timeout(3000)
    if L.locator('#dlg[open] [data-a=no]').count():L.locator('#dlg [data-a=no]').click();L.wait_for_timeout(300)  # 'save your editor link' reminder
    wsl=L.evaluate("localStorage.getItem('songs-wslist')");team=[x for x in json.loads(wsl) if x.get('team')][0]['team'];tid,key=team['id'],team['key']
    plink=L.locator('input[value*="/presenter/#join="]').input_value().replace('https://agapay.dunong.org',B)
    L.goto(B+'/songs/#/edit/new');L.wait_for_timeout(500);L.fill('#ef input[name=title]','Amazing Grace');L.fill('#ef textarea[name=body]','[Verse 1]\nG        C\nAmazing grace how sweet the sound');L.locator('#ef button[type=submit]').last.click();L.wait_for_timeout(600)
    L.goto(B+'/songs/#/sets');L.wait_for_timeout(400);L.click('[data-act=new]');L.wait_for_timeout(400)
    sid=re.search(r'#/set/(\w+)',L.url).group(1);L.fill('#sn','Sunday');L.fill('#sd',TODAY);L.locator('#sd').dispatch_event('change')
    L.click('[data-act=add]');L.wait_for_timeout(300);L.locator('#pl li',has_text='Amazing Grace').locator('input').check();L.click('#dlg [data-a=ok]');L.wait_for_timeout(3000)
    # pastor laptop: sermon slides
    S=w(c.new_page(),'SS');S.goto(B+'/sermon-slides/');S.wait_for_timeout(1500)
    S.fill('#text','Today we read John 3:16 and Romans 8:28. **God loves you.**');S.click('#findBtn');S.wait_for_timeout(4000)
    S.click('#awBtn');S.wait_for_timeout(2500)
    ck('first send: no replace question',S.locator('#awRep').is_hidden())
    S.click('#awSend');S.wait_for_timeout(2500);ck('sent',"Sent" in S.locator('#awMsg').inner_text(),S.locator('#awMsg').inner_text())
    # Awitan: deck readable on phone view
    L.goto(B+'/songs/#/set/'+sid);L.reload();L.wait_for_timeout(4000)
    ck('Awitan lineup has deck',L.locator('#setl li.deck').count()==1,L.locator('#setl li').all_inner_texts())
    L.locator('#setl li.deck a.t').click();L.wait_for_timeout(800)
    ck('Awitan deck reading view',L.locator('#song.deck .sheet .sec').count()==3 and 'For God so loved' in L.locator('#song').inner_text(),L.locator('#song').inner_text()[:300])
    L.screenshot(path='/home/claude/t/aw_deck.png')
    ck('nav back to song',L.locator('.pnav a',has_text='Amazing Grace').count()==1)
    # messenger text
    c.grant_permissions(['clipboard-read','clipboard-write'])
    L.goto(B+'/songs/#/set/'+sid);L.wait_for_timeout(800);L.locator('.sharerow [data-act=text]').click();L.wait_for_timeout(500)
    tx=L.evaluate('navigator.clipboard.readText()');ck('Messenger text has sermon',('SERMON' in tx and 'For God so loved' in tx),tx[:400])
    # second device (phone of the pastor): joined same team, makes the sermon again
    c2=br.new_context(viewport={'width':420,'height':860});route(c2)
    c2.add_init_script("try{localStorage.setItem('songs-wslist',%s)}catch(e){}"%json.dumps(wsl))
    S2=w(c2.new_page(),'SS2');S2.goto(B+'/sermon-slides/');S2.wait_for_timeout(1500)
    S2.fill('#text','Today we read John 3:16 and Romans 8:28 and Psalm 23:1. **God loves you.**');S2.click('#findBtn');S2.wait_for_timeout(4000)
    S2.click('#awBtn');S2.wait_for_timeout(2500)
    ck('second device: replace question shown',S2.locator('#awRep').is_visible(),S2.locator('#awp').inner_text())
    S2.screenshot(path='/home/claude/t/replace.png',full_page=False)
    S2.locator('#awRep').scroll_into_view_if_needed();S2.locator('#awp').screenshot(path='/home/claude/t/replace.png')
    S2.click('#awSend');S2.wait_for_timeout(2500)
    st=[x for x in api('/api/t/%s/sets'%tid,key)['sets'] if x['id']==sid][0]['data']
    decks=[i for i in st['items'] if i.get('deck')]
    ck('still one sermon in lineup, now 4 slides',len(decks)==1 and decks[0]['n']==4,decks)
    ck('replace box gone after send',S2.locator('#awRep').is_hidden())
    # first device sends again: updates same slides, no question
    S.reload();S.wait_for_timeout(1500);S.click('#awBtn');S.wait_for_timeout(2500)
    ck('first device: no question (same slides)',S.locator('#awRep').is_hidden())
    # new sermon on first device: clear -> question appears
    S.click('#clearBtn');S.fill('#text','Next week: Genesis 1:1. **In the beginning.**');S.click('#findBtn');S.wait_for_timeout(3500)
    S.click('#awBtn');S.wait_for_timeout(300);
    if S.locator('#awp').is_hidden():S.click('#awBtn')
    S.wait_for_timeout(2500);ck('new sermon asks (not silently overwriting)',S.locator('#awRep').is_visible())
    # presenter + phones follow
    sidshare=api('/api/t/%s/shares'%tid,key,{'kind':'set','ref':sid})['sid']
    c3=br.new_context(viewport={'width':1400,'height':900});route(c3)
    P=w(c3.new_page(),'PR');P.goto(plink);P.wait_for_timeout(5000);P.keyboard.press('Escape')
    ck('presenter lineup has deck',P.locator('#lineup li.deck').count()==1)
    with c3.expect_page() as pi:P.locator('button',has_text='Open TV screen').first.click(force=True)
    TV=w(pi.value,'TV');TV.wait_for_timeout(1200)
    P.locator('#lineup li').first.click(force=True);P.wait_for_timeout(300);P.locator('#phonesBtn').click(force=True);P.wait_for_timeout(2500);P.locator('#phOk').click(force=True);P.wait_for_timeout(500)  # 📱 Phones turns on Phones follow
    P.locator('#lineup li.deck').click(force=True);P.wait_for_timeout(1000);P.locator('#pv .sl').nth(1).click(force=True);P.wait_for_timeout(2000)
    ck('TV: own look canvas',TV.locator('.aw-deck canvas').count()==1)
    ph=br.new_context(viewport={'width':400,'height':800});route(ph)
    PH=w(ph.new_page(),'PHONE');PH.goto(B+'/songs/live/#'+sidshare);PH.wait_for_timeout(4000)
    ck('phone link page shows sermon',PH.locator('article.deck .sec').count()==4,PH.locator('#m').inner_text()[:200])
    cur=waitf(lambda:PH.locator('article.deck .sec.cur').count()==1 and PH.evaluate("[...document.querySelectorAll('article.deck .sec')].findIndex(x=>x.classList.contains('cur'))"),20)
    ck('phone follows to the sermon slide on TV (index 1)',cur==1,cur)
    PH.screenshot(path='/home/claude/t/phone.png')
    # Awitan member phone following
    c4=br.new_context(viewport={'width':400,'height':800});route(c4);c4.add_init_script(INIT)
    c4.add_init_script("try{localStorage.setItem('songs-wslist',%s);localStorage.setItem('songs-wscur',%s)}catch(e){}"%(json.dumps(wsl),json.dumps([x for x in json.loads(wsl) if x.get('team')][0]['id'])))
    M=w(c4.new_page(),'MEM');M.goto(B+'/songs/#/sets');M.wait_for_timeout(1500)
    curws=M.evaluate("localStorage.getItem('songs-wscur')");print('wscur',curws)
    M.wait_for_timeout(3000);M.goto(B+'/songs/#/play/'+sid+'/0');M.wait_for_timeout(1500)
    fb=M.locator('[data-act=follow]')
    if fb.count():fb.first.click();
    got=waitf(lambda:M.locator('#song.deck .sec.cur').count()==1,20)
    ck('Awitan member phone follows into the sermon',got,M.url)
    # presenter look: same look as songs
    P.locator('button',has_text='Look').first.click(force=True);P.wait_for_timeout(600)
    P.select_option('#dlook','match');P.wait_for_timeout(1200)
    ck('TV: Presenter look text (no canvas)',TV.locator('.aw-deck canvas').count()==0 and 'Romans' in TV.locator('.aw-scr').inner_text(),TV.locator('.aw-scr').inner_text()[:200])
    TV.screenshot(path='/home/claude/t/tv_match.png')
    P.select_option('#dlook','own');P.wait_for_timeout(600)
    P.select_option('select[data-k=pos]','bottom');P.wait_for_timeout(1200)
    ck('livestream bottom: sermon uses Presenter look',TV.locator('.aw-deck canvas').count()==0 and TV.locator('.aw-scr').get_attribute('data-pos')=='bottom')
    TV.screenshot(path='/home/claude/t/tv_bottom.png')
    P.select_option('select[data-k=pos]','middle');P.wait_for_timeout(1000)
    ck('back to own look',TV.locator('.aw-deck canvas').count()==1)
    print('ERRORS',ERR[:10]);print('ALL PASS' if all(RES) else 'SOME FAILED')
    br.close()
