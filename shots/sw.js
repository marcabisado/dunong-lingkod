/* Shot List Maker offline support (Dunong Agapay). Made by Dunong.
   When index.html, app.js, store.js, model.js or templates.js changes: bump VERSION here AND the ?v= in index.html (same value). */
const VERSION='2026-12-24a';
const CORE='shots-core-'+VERSION,RT='shots-saved-v1',V='?v='+VERSION;
const FILES=['/shots/','/shots/templates.js'+V,'/shots/model.js'+V,'/shots/store.js'+V,'/shots/app.js'+V,'/assets/agapay-lang.js','/favicon.ico?v=dl','/favicon.svg?v=dl'];
const CDN=['fonts.googleapis.com','fonts.gstatic.com'];
/* all or nothing, so an offline page never mixes old and new files */
self.addEventListener('install',e=>{e.waitUntil(caches.open(CORE).then(c=>Promise.all(FILES.map(u=>c.add(new Request(u,{cache:'reload'}))))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('shots-core-')&&k!==CORE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const timeout=(p,ms)=>new Promise((ok,no)=>{const t=setTimeout(()=>no(new Error('slow')),ms);p.then(r=>{clearTimeout(t);ok(r)},e=>{clearTimeout(t);no(e)})});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  /* fonts: saved copy first */
  if(u.origin!==location.origin){
    if(!CDN.includes(u.hostname))return;
    e.respondWith(caches.match(r.url).then(m=>m||fetch(r).then(res=>{if(res.ok||res.type==='opaque'){const cp=res.clone();caches.open(RT).then(c=>c.put(r.url,cp))}return res})));return}
  /* the page: from the internet when it answers within 4 seconds, else the saved copy */
  if(r.mode==='navigate'){
    if(u.pathname!=='/shots/'&&u.pathname!=='/shots/index.html')return;
    e.respondWith(timeout(fetch(r),4000).then(res=>res.ok?res:Promise.reject(new Error('bad'))).catch(()=>caches.match('/shots/').then(m=>m||fetch(r))));return}
  /* its files: saved copy first (a new ?v= is a new file) */
  if(FILES.includes(u.pathname+u.search))e.respondWith(caches.match(u.pathname+u.search).then(m=>m||fetch(r)));
});
