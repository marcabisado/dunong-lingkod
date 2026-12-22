/* Awitan Presenter offline support (Dunong Agapay).
   Bump VERSION when anything in FILES changes. Pages and scripts are fetched fresh when the internet answers within 4 seconds. */
const VERSION='2026-12-22ic';
const CORE='presenter-core-'+VERSION,BIB='ss-bibles-v1';
const FILES=['/presenter/icon.svg','/presenter/icon-192.png','/presenter/icon-512.png','/presenter/awitan-presenter-icon-192.png','/presenter/awitan-presenter-icon-512.png','/presenter/apple-touch-icon.png','/presenter/','/presenter/screen/','/presenter/app.js','/presenter/screen.js','/assets/install-card.js','/songs/core.js','/sermon-slides/render.js','/presenter/manifest.webmanifest','/sermon-slides/lib/pdf.min.js','/sermon-slides/lib/pdf.worker.min.js',
 '/sermon-slides/fonts/fonts.css','/sermon-slides/fonts/outfit-latin-400-normal.woff2','/sermon-slides/fonts/outfit-latin-500-normal.woff2','/sermon-slides/fonts/outfit-latin-600-normal.woff2','/sermon-slides/fonts/outfit-latin-700-normal.woff2',
 '/favicon.svg','/favicon.ico','/icon-192.png','/icon-512.png','/apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CORE).then(c=>c.addAll(FILES.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('presenter-core-')&&k!==CORE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const timeout=(p,ms)=>new Promise((ok,no)=>{const t=setTimeout(()=>no(new Error('slow')),ms);p.then(r=>{clearTimeout(t);ok(r)},e=>{clearTimeout(t);no(e)})});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);if(u.origin!==location.origin)return;
  /* the install settings and icons: always the newest from the internet, the saved copy only when offline */
  if(u.pathname.endsWith('.webmanifest')||/icon-\d+\.png$/.test(u.pathname)){e.respondWith(fetch(r,{cache:'no-cache'}).then(res=>{if(res.ok){const cp=res.clone();caches.open(CORE).then(c=>c.put(u.pathname,cp))}return res}).catch(()=>caches.match(u.pathname,{ignoreSearch:true})));return}
  /* Bibles: kept once used (same cache as Pangaral) */
  if(u.pathname.startsWith('/sermon-slides/bibles/')){e.respondWith(caches.open(BIB).then(c=>c.match(u.pathname).then(m=>m||fetch(r).then(res=>{if(res.ok)c.put(u.pathname,res.clone());return res}))));return}
  /* scripts with a version in their address (?v=…) never change: use the saved copy at once, so the Presenter opens fast even on a slow connection */
  if(u.search&&/[?&]v=/.test(u.search)&&['/presenter/app.js','/presenter/screen.js','/songs/core.js','/sermon-slides/render.js'].includes(u.pathname)){
    const key=u.pathname+u.search;
    e.respondWith(caches.open(CORE).then(c=>c.match(key).then(m=>m||fetch(u.href,{cache:'no-cache',credentials:'same-origin'}).then(res=>{if(res.ok){c.put(key,res.clone());c.put(u.pathname,res.clone())}return res}).catch(()=>c.match(u.pathname)))));return}
  const page=r.mode==='navigate'&&u.pathname.startsWith('/presenter');
  if(page||['/presenter/app.js','/presenter/screen.js','/songs/core.js','/sermon-slides/render.js'].includes(u.pathname)){
    const key=page?(u.pathname.startsWith('/presenter/screen')?'/presenter/screen/':'/presenter/'):u.pathname;
    e.respondWith(timeout(fetch(u.href,{cache:'no-cache',credentials:'same-origin'}),4000).then(res=>{if(res.ok){const cp=res.clone();caches.open(CORE).then(c=>c.put(key,cp))}return res})
      .catch(()=>caches.match(key,{ignoreSearch:true}).then(m=>m||fetch(r))));return}
  /* the other letters of sermon slides: kept the first time they are used, so they also show offline */
  if(u.pathname.startsWith('/sermon-slides/fonts/')){e.respondWith(caches.match(u.pathname,{ignoreSearch:true}).then(m=>m||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(CORE).then(c=>c.put(u.pathname,cp))}return res})));return}
  e.respondWith(caches.match(u.pathname,{ignoreSearch:true}).then(m=>m||fetch(r)));
});
