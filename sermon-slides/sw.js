/* Sermon Verse Slides offline support (Dunong Agapay).
   Bump VERSION when anything in CORE changes, so phones and laptops get the new files. */
const VERSION='2026-12-05a';
const CORE='ss-core-'+VERSION,BIB='ss-bibles-v1';
const FILES=["/sermon-slides/", "/sermon-slides/manifest.webmanifest", "/sermon-slides/fonts/fonts.css", "/sermon-slides/fonts/outfit-latin-ext-400-normal.woff2", "/sermon-slides/fonts/outfit-latin-400-normal.woff2", "/sermon-slides/fonts/outfit-latin-ext-500-normal.woff2", "/sermon-slides/fonts/outfit-latin-500-normal.woff2", "/sermon-slides/fonts/outfit-latin-ext-600-normal.woff2", "/sermon-slides/fonts/outfit-latin-600-normal.woff2", "/sermon-slides/fonts/outfit-latin-ext-700-normal.woff2", "/sermon-slides/fonts/outfit-latin-700-normal.woff2", "/sermon-slides/fonts/lora-latin-ext-400-normal.woff2", "/sermon-slides/fonts/lora-latin-400-normal.woff2", "/sermon-slides/fonts/lora-latin-ext-600-normal.woff2", "/sermon-slides/fonts/lora-latin-600-normal.woff2", "/sermon-slides/fonts/lora-latin-ext-700-normal.woff2", "/sermon-slides/fonts/lora-latin-700-normal.woff2", "/sermon-slides/fonts/lora-latin-ext-400-italic.woff2", "/sermon-slides/fonts/lora-latin-400-italic.woff2", "/sermon-slides/fonts/lora-latin-ext-500-italic.woff2", "/sermon-slides/fonts/lora-latin-500-italic.woff2", "/sermon-slides/fonts/montserrat-latin-ext-500-normal.woff2", "/sermon-slides/fonts/montserrat-latin-500-normal.woff2", "/sermon-slides/fonts/montserrat-latin-ext-600-normal.woff2", "/sermon-slides/fonts/montserrat-latin-600-normal.woff2", "/sermon-slides/fonts/montserrat-latin-ext-700-normal.woff2", "/sermon-slides/fonts/montserrat-latin-700-normal.woff2", "/sermon-slides/fonts/montserrat-latin-ext-800-normal.woff2", "/sermon-slides/fonts/montserrat-latin-800-normal.woff2", "/sermon-slides/lib/jszip.min.js", "/sermon-slides/lib/pdf.min.js", "/sermon-slides/lib/pdf.worker.min.js", "/sermon-slides/lib/pptxgen.bundle.js", "/sermon-slides/lib/jspdf.umd.min.js", "/favicon.svg", "/favicon.ico", "/icon-192.png", "/icon-512.png", "/apple-touch-icon.png"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CORE).then(c=>c.addAll(FILES.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('ss-core-')&&k!==CORE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const timeout=(p,ms)=>new Promise((ok,no)=>{const t=setTimeout(()=>no(new Error('slow')),ms);p.then(r=>{clearTimeout(t);ok(r)},e=>{clearTimeout(t);no(e)})});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);if(u.origin!==location.origin)return;
  /* Bibles: from the device when saved, otherwise download and save */
  if(u.pathname.startsWith('/sermon-slides/bibles/')){
    e.respondWith(caches.open(BIB).then(c=>c.match(u.pathname).then(m=>m||fetch(r).then(res=>{if(res.ok)c.put(u.pathname,res.clone());return res}))));return}
  /* the page itself: newest from the internet when it answers quickly, else the saved copy */
  if(r.mode==='navigate'&&u.pathname.startsWith('/sermon-slides')){
    e.respondWith(timeout(fetch(r),4000).then(res=>{if(res.ok){const cp=res.clone();caches.open(CORE).then(c=>c.put('/sermon-slides/',cp))}return res})
      .catch(()=>caches.match('/sermon-slides/',{ignoreSearch:true}).then(m=>m||fetch(r))));return}
  /* tools, fonts and icons: saved copy first */
  e.respondWith(caches.match(u.pathname,{ignoreSearch:true}).then(m=>m||fetch(r)));
});
