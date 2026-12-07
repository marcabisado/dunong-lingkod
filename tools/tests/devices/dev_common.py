import json,time,re,urllib.request
from playwright.sync_api import sync_playwright
B='http://localhost:8800'
DEV={'laptop':dict(viewport={'width':1366,'height':768}),
     'tablet':dict(viewport={'width':820,'height':1180},has_touch=True,is_mobile=True,device_scale_factor=1,user_agent='Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'),
     'phone':dict(viewport={'width':360,'height':740},has_touch=True,is_mobile=True,device_scale_factor=1,user_agent='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36')}
def api(path,key=None,body=None):
    r=urllib.request.Request(B+path,method='POST',data=json.dumps(body).encode(),headers={'Content-Type':'application/json',**({'Authorization':'Bearer '+key} if key else {})});return json.loads(urllib.request.urlopen(r).read())
def ctx(br,dn,**kw):
    c=br.new_context(**DEV[dn],**kw);c.set_default_timeout(6000)
    def h(r):
        try:r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.marc-abisado.workers.dev',B)))
        except Exception:
            try:r.abort()
            except Exception:pass
    c.route('https://songs-api.marc-abisado.workers.dev/**',h)
    c.route(re.compile('googletagmanager|cloudflareinsights'),lambda r:r.abort())
    return c
RES=[]
def ck(dn,n,ok,d=''):
    RES.append((dn,n,bool(ok)));print(('PASS ' if ok else 'FAIL ')+dn+': '+n+('' if ok else '  -> '+str(d)[-300:]),flush=True)
def step(dn,n,fn):
    try:fn()
    except Exception as e:ck(dn,n+' (crashed)',False,str(e)[:400])
def offscreen(pg,sel='button,a.btn,input,select,textarea'):
    return pg.evaluate("""(sel)=>{const W=innerWidth,o=[];for(const e of document.querySelectorAll(sel)){const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden'||e.closest('[hidden]'))continue;const r=e.getBoundingClientRect();if(r.width<2)continue;
      let p=e.parentElement,clip=false;while(p&&p!==document.body){if(/auto|scroll/.test(getComputedStyle(p).overflowX)){clip=true;break}p=p.parentElement}
      if(!clip&&(r.right>W+2||r.left<-2))o.push((e.id||e.textContent.trim().slice(0,20)||e.name)+' '+Math.round(r.left)+'..'+Math.round(r.right))}return o.slice(0,6)}""",sel)
