/* Certificate Maker offline support (Dunong Agapay).
   Bump VERSION when anything in FILES changes, so phones and laptops get the new files. */
const VERSION='2026-12-18a';
const CORE='cert-core-'+VERSION,RT='cert-saved-v1';
const JSPDF='https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js';
const FILES=['/certificate/','/certificate/manifest.webmanifest','/assets/import.js','/assets/agapay-lang.js','/favicon.ico','/favicon.svg','/icon-192.png','/icon-512.png','/apple-touch-icon.png',JSPDF];
const CDN=['fonts.googleapis.com','fonts.gstatic.com','cdnjs.cloudflare.com','cdn.jsdelivr.net'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CORE).then(c=>Promise.all(FILES.map(u=>c.add(new Request(u,{cache:'reload'})).catch(()=>0)))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('cert-core-')&&k!==CORE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const timeout=(p,ms)=>new Promise((ok,no)=>{const t=setTimeout(()=>no(new Error('slow')),ms);p.then(r=>{clearTimeout(t);ok(r)},e=>{clearTimeout(t);no(e)})});
const keep=(key,res)=>{if(res&&(res.ok||res.type==='opaque')){const cp=res.clone();caches.open(RT).then(c=>c.put(key,cp))}return res};
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  /* fonts and the PDF tool from other sites: saved copy first */
  if(u.origin!==location.origin){
    if(!CDN.includes(u.hostname))return;
    e.respondWith(caches.match(r.url).then(m=>m||fetch(r).then(res=>keep(r.url,res))));return}
  /* the maker pages: newest from the internet when it answers quickly, else the saved copy */
  if(r.mode==='navigate'){
    if(!u.pathname.startsWith('/certificate/'))return;
    e.respondWith(timeout(fetch(r),4000).then(res=>keep(u.pathname,res))
      .catch(()=>caches.match(u.pathname,{ignoreSearch:true}).then(m=>m||caches.match('/certificate/',{ignoreSearch:true})).then(m=>m||fetch(r))));return}
  /* scripts and icons from this site: saved copy right away, refreshed in the background */
  if(u.pathname.startsWith('/assets/')||u.pathname.startsWith('/certificate/')||/^\/(favicon|icon-|apple-touch)/.test(u.pathname)){
    e.respondWith(caches.match(u.pathname,{ignoreSearch:true}).then(m=>{const net=fetch(r).then(res=>keep(u.pathname,res)).catch(()=>m);return m||net}));return}
});
