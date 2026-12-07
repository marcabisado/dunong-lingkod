import sys;sys.path.insert(0,'/tmp');from dev_common import *
def until(fn,to=30):
    t0=time.time()
    while time.time()-t0<to:
        try:
            if fn():return time.time()-t0
        except Exception:pass
        time.sleep(0.03)
    return None
with sync_playwright() as pw:
    br=pw.chromium.launch()
    t=api('/api/teams',body={'name':'Lag'});now=int(time.time()*1000)
    body="Verse 1:\nAmazing grace\n\nChorus:\nMy chains are gone\n\nVerse 2:\nTwas grace\n\nBridge:\nWhen we've been there\n"
    api(f"/api/t/{t['id']}/sync",t['key'],{'since':0,'changes':[{'kind':'song','id':'a','data':{'id':'a','title':'Amazing Grace','key':'G','body':body},'updated':now},{'kind':'set','id':'s','data':{'id':'s','name':'Sunday','date':time.strftime('%Y-%m-%d'),'items':[{'song':'a'}]},'updated':now}]})
    cP=ctx(br,'laptop');P=cP.new_page();P.goto(B+f"/presenter/#join={t['id']}.{t['key']}");P.wait_for_timeout(4000)
    if P.locator('#hOk:visible').count():P.click('#hOk')
    P.click('#phonesBtn');P.wait_for_timeout(2500);url=[x.input_value() for x in P.locator('#dlgIn input').all() if '/songs/live/' in x.input_value()][0].replace('https://agapay.dunong.org',B);P.click('#phOk')
    cM=ctx(br,'phone');M=cM.new_page();M.goto(url);M.wait_for_timeout(3000)
    P.locator('#lineup li').first.click();P.wait_for_timeout(300);P.locator('#pv .sl').first.click();P.wait_for_timeout(4000)
    cur=lambda:M.evaluate("(()=>{const e=document.querySelector('.sec.cur');return e?e.innerText.slice(0,30):''})()")
    ds=[]
    for i in (1,2,3,2,1,0,3):
        c0=cur();P.locator('#pv .sl').nth(i).click();d=until(lambda:cur()!=c0 and cur()!='');ds.append(d);P.wait_for_timeout(2500)
    print('TV slide -> member phone:',' '.join('%.1f'%x if x else 'X' for x in ds))
    br.close()
