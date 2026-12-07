import glob,json
from playwright.sync_api import sync_playwright
B='http://localhost:8800'
DEV={'laptop':dict(viewport={'width':1366,'height':768}),
     'tablet':dict(viewport={'width':820,'height':1180},has_touch=True,is_mobile=True,device_scale_factor=2,user_agent='Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'),
     'phone':dict(viewport={'width':360,'height':740},has_touch=True,is_mobile=True,device_scale_factor=3,user_agent='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36')}
pages=['/','/songs/','/presenter/','/sermon-slides/','/songs/live/','/songs/terms/','/sermon-slides/copyright/','/raffle/','/id/','/register/','/templates/','/privacy/','/bible-illustrations/','/bible-illustrations/genesis/','/guides/']
pages+=sorted('/'+p[:-10] for p in glob.glob('certificate*/index.html')+glob.glob('*-certificate/index.html'))[:3]
pages+=sorted('/'+p[:-10] for p in glob.glob('guides/**/index.html',recursive=True) if p!='guides/index.html')
pages=list(dict.fromkeys(pages))
JS="""()=>{const W=document.documentElement.clientWidth;const bad=[];
 for(const e of document.querySelectorAll('body *')){if(e.closest('[hidden]'))continue;const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden'||cs.position==='fixed')continue;
  const r=e.getBoundingClientRect();if(r.width<2||r.height<2)continue;
  if(r.right>W+3||r.left<-3){let p=e.parentElement,clip=false;while(p&&p!==document.body){const o=getComputedStyle(p);if(/auto|scroll|hidden|clip/.test(o.overflowX)){clip=true;break}p=p.parentElement}
   if(!clip)bad.push(e.tagName+(e.id?'#'+e.id:'')+'.'+String(e.className).slice(0,30)+' r='+Math.round(r.right))}}
 return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,4)}}"""
out=[]
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for dn,d in DEV.items():
        c=br.new_context(**d)
        c.route('https://songs-api.marc-abisado.workers.dev/**',lambda r:r.fulfill(response=r.fetch(url=r.request.url.replace('https://songs-api.marc-abisado.workers.dev',B))))
        c.route('**/*',lambda r:r.abort() if ('googletagmanager' in r.request.url or 'cloudflareinsights' in r.request.url or 'fonts.g' in r.request.url) else r.fallback())
        for lang in ('en','tl'):
            for u in pages:
                if lang=='tl' and u.startswith('/guides/') and u!='/guides/':continue
                pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
                try:
                    pg.goto(B+u,wait_until='domcontentloaded');pg.evaluate(f"localStorage.setItem('agapay-lang','{lang}')");pg.reload(wait_until='domcontentloaded');pg.wait_for_timeout(900)
                    r=pg.evaluate(JS)
                    if errs or r['sw']>r['W']+3 or r['bad']:out.append((dn,lang,u,errs,r))
                except Exception as e:out.append((dn,lang,u,'CRASH '+str(e)[:120],{}))
                pg.close()
        c.close()
    br.close()
for o in out:print(o)
print(len(pages),'pages;',len(out),'problems')
