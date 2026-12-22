/* Awitan: Lyrics & Chords offline support (Dunong Agapay).
   Bump VERSION when anything in FILES changes, so phones get the new files.
   Also change the ?v= on the three script tags in index.html to the same value. */
const VERSION='2026-12-23sc2';
const CORE='songs-core-'+VERSION,OCR='songs-ocr-v1';
const FILES=['/songs/icon.svg','/songs/icon-192.png','/songs/icon-512.png','/songs/awitan-icon-192.png','/songs/awitan-icon-512.png','/songs/apple-touch-icon.png','/songs/','/songs/live/','/songs/core.js','/songs/app.js','/songs/hymns.json','/songs/diagrams.js','/assets/install-card.js','/songs/manifest.webmanifest',
 '/sermon-slides/fonts/fonts.css','/sermon-slides/fonts/outfit-latin-400-normal.woff2','/sermon-slides/fonts/outfit-latin-500-normal.woff2','/sermon-slides/fonts/outfit-latin-600-normal.woff2','/sermon-slides/fonts/outfit-latin-700-normal.woff2',
 '/sermon-slides/fonts/outfit-latin-ext-400-normal.woff2','/sermon-slides/fonts/outfit-latin-ext-600-normal.woff2','/sermon-slides/fonts/outfit-latin-ext-700-normal.woff2',
 '/sermon-slides/fonts/lora-latin-400-normal.woff2','/sermon-slides/fonts/lora-latin-700-normal.woff2',
 '/sermon-slides/lib/pdf.min.js','/sermon-slides/lib/pdf.worker.min.js','/sermon-slides/lib/jszip.min.js','/register/qrcode.js',
 '/favicon.svg','/favicon.ico','/icon-192.png','/icon-512.png','/apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CORE).then(c=>c.addAll(FILES.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('songs-core-')&&k!==CORE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const timeout=(p,ms)=>new Promise((ok,no)=>{const t=setTimeout(()=>no(new Error('slow')),ms);p.then(r=>{clearTimeout(t);ok(r)},e=>{clearTimeout(t);no(e)})});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);if(u.origin!==location.origin)return;
  /* the install settings and icons: always the newest from the internet, the saved copy only when offline */
  if(u.pathname.endsWith('.webmanifest')||/icon-\d+\.png$/.test(u.pathname)){e.respondWith(fetch(r,{cache:'no-cache'}).then(res=>{if(res.ok){const cp=res.clone();caches.open(CORE).then(c=>c.put(u.pathname,cp))}return res}).catch(()=>caches.match(u.pathname,{ignoreSearch:true})));return}
  /* the picture reader: saved the first time it is used */
  if(u.pathname.startsWith('/songs/ocr/')){e.respondWith(caches.open(OCR).then(c=>c.match(u.pathname).then(m=>m||fetch(r).then(res=>{if(res.ok)c.put(u.pathname,res.clone());return res}))));return}
  /* pages and the app's own scripts: newest from the internet when it answers quickly, else the saved copy */
  const page=r.mode==='navigate'&&u.pathname.startsWith('/songs');
  if(page||u.pathname==='/songs/app.js'||u.pathname==='/songs/core.js'||u.pathname==='/songs/diagrams.js'){
    const key=page?(u.pathname.startsWith('/songs/live')?'/songs/live/':'/songs/'):u.pathname;
    /* no-cache: ask the server every time (cheap: it answers "not changed"), so the page and its scripts never come from different versions */
    /* a page that came through a redirect (or a saved copy of one) makes the browser show "This site can't be reached" (ERR_FAILED),
       for example when a link from Facebook arrives through l.facebook.com, so such answers are copied into a plain answer first */
    const plain=res=>res&&res.redirected?res.blob().then(bd=>new Response(bd,{status:res.status,statusText:res.statusText,headers:res.headers})):Promise.resolve(res);
    e.respondWith(timeout(fetch(u.origin+u.pathname+u.search,{cache:'no-cache',credentials:'same-origin'}),4000).then(plain).then(res=>{if(res.ok){const cp=res.clone();caches.open(CORE).then(c=>c.put(key,cp))}return res})
      .catch(()=>caches.match(key,{ignoreSearch:true}).then(plain).then(m=>m||fetch(r)))
      .catch(()=>fetch(r)));return}
  e.respondWith(caches.match(u.pathname,{ignoreSearch:true}).then(m=>m||fetch(r)));
});
