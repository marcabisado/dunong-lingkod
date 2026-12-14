/* Awitan Presenter: what the TV and stage screens show (Dunong Agapay). Made by Dunong (https://dunong.org).
   Shared by the operator page (its small live preview) and /presenter/screen/ (the TV and stage windows).
   drawScreen(root, S) draws the TV, drawStage(root, S) the singers' screen. No dependencies. */
(function(G){
'use strict';
const FONTS={outfit:"Outfit,system-ui,sans-serif",montserrat:"Montserrat,Outfit,sans-serif",source:"'Source Sans 3',Outfit,sans-serif",nunito:"Nunito,Outfit,sans-serif",
  oswald:"Oswald,Outfit,sans-serif",lora:"Lora,Georgia,serif",merri:"Merriweather,Georgia,serif",playfair:"'Playfair Display',Georgia,serif"};
const BGS={
  night:'linear-gradient(160deg,#0b1626 0%,#16304f 55%,#0b1626 100%)',
  black:'#000',
  dawn:'linear-gradient(165deg,#1d1030 0%,#5b2a4a 55%,#c26a4a 100%)',
  gold:'radial-gradient(120% 90% at 50% 0%,#5a4216 0%,#241a08 60%,#100b03 100%)',
  forest:'linear-gradient(160deg,#071a14 0%,#12402f 60%,#0a2a1f 100%)',
  ocean:'linear-gradient(170deg,#03182a 0%,#0b4a6a 60%,#04263a 100%)',
  plum:'linear-gradient(160deg,#170c24 0%,#3b1f5c 60%,#170c24 100%)',
  slate:'linear-gradient(160deg,#1c2026 0%,#373e48 100%)',
  white:'#ffffff',
  green:'#00b140'
};
const DEF_THEME={font:'outfit',size:100,color:'#ffffff',shadow:true,outline:false,upper:false,bold:true,align:'center',pos:'middle',dim:25,label:false,trans:'fade',speed:'normal',bg:{type:'preset',v:'night'}};

/* pictures and videos kept on this computer (IndexedDB awitan-presenter › media) */
let dbp=null;
function db(){return dbp||(dbp=new Promise((ok,no)=>{const r=indexedDB.open('awitan-presenter',1);r.onupgradeneeded=()=>{const d=r.result;if(!d.objectStoreNames.contains('data'))d.createObjectStore('data');if(!d.objectStoreNames.contains('media'))d.createObjectStore('media')};r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)}))}
function idbGet(st,k){return db().then(d=>new Promise((ok,no)=>{const q=d.transaction(st).objectStore(st).get(k);q.onsuccess=()=>ok(q.result);q.onerror=()=>no(q.error)}))}
function idbPut(st,k,v){return db().then(d=>new Promise((ok,no)=>{const t=d.transaction(st,'readwrite');t.objectStore(st).put(v,k);t.oncomplete=()=>ok();t.onerror=()=>no(t.error)}))}
function idbDel(st,k){return db().then(d=>new Promise((ok,no)=>{const t=d.transaction(st,'readwrite');t.objectStore(st).delete(k);t.oncomplete=()=>ok();t.onerror=()=>no(t.error)}))}
const URLS={};
async function mediaURL(id){if(!id)return '';if(id.startsWith('data:'))return id;/* a team picture travels with the lineup as a data URL */if(URLS[id])return URLS[id];const b=await idbGet('media',id).catch(()=>null);if(!b)return '';return URLS[id]=URL.createObjectURL(b)}

function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
const CSS=`
.aw-scr{position:absolute;inset:0;overflow:hidden;background:#000;color:#fff;font-family:Outfit,system-ui,sans-serif;cursor:default}
.aw-bg,.aw-dim,.aw-layer,.aw-black,.aw-notice{position:absolute;inset:0}
.aw-bg{background:#000 center/cover no-repeat}.aw-bg video,.aw-bg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.aw-dim{background:#000;pointer-events:none}
.aw-layer{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:5.5% 6%}
.aw-layer.anim{transition:opacity var(--td,380ms) ease,transform var(--td,380ms) ease}
.aw-layer.out{opacity:0}
.aw-box{width:100%;max-height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.aw-scr[data-align=left] .aw-box{align-items:flex-start;text-align:left}
.aw-scr[data-pos=bottom] .aw-layer{justify-content:flex-end;padding-bottom:4%}
.aw-scr[data-pos=bottom] .aw-box{background:rgba(0,0,0,.55);border-radius:.6em;padding:.4em .9em}
.aw-scr[data-pos=top] .aw-layer{justify-content:flex-start}
.aw-txt{line-height:1.22;letter-spacing:.005em;text-wrap:balance;overflow-wrap:break-word}
.aw-txt .l{display:block}
.aw-lbl{font-size:.42em;opacity:.7;letter-spacing:.12em;text-transform:uppercase;margin-bottom:.5em;font-weight:600}
.aw-foot{position:absolute;left:6%;right:6%;bottom:3.2%;font-size:min(2.3vw,4.1vh);opacity:.78;text-align:center;font-weight:500;line-height:1.3}
.aw-scr[data-pos=bottom] .aw-foot{display:none}
.aw-scr.stream{background:transparent}.aw-scr.stream .aw-bg,.aw-scr.stream .aw-dim,.aw-scr.stream .aw-black{display:none}
.aw-scr.stream .aw-layer{padding-top:var(--off,5%);padding-bottom:var(--off,5%)}
.aw-scr.stream[data-pos=top] .aw-layer{justify-content:flex-start}.aw-scr.stream[data-pos=bottom] .aw-layer{justify-content:flex-end}
.aw-scr.stream .aw-box{background:rgba(0,0,0,var(--bo,.6));border-radius:.6em;padding:.4em .9em}
.aw-scr.stream[data-band=box] .aw-box{width:auto;max-width:100%}
.aw-scr.stream[data-band=full] .aw-layer{padding-left:0;padding-right:0}.aw-scr.stream[data-band=full] .aw-box{border-radius:0;padding:.45em 6%}
.aw-scr.stream[data-band=none] .aw-box{background:none}
.aw-scr.stream .aw-foot{display:none}
.aw-ref{font-size:.55em;opacity:.85;margin-top:.7em;font-weight:600;letter-spacing:.02em}
.aw-vn{font-size:.55em;vertical-align:.55em;opacity:.75;margin-right:.15em;font-weight:600}
.aw-title{font-weight:700;line-height:1.1;margin-bottom:.35em}
.aw-hd{font-size:.42em;font-weight:600;opacity:.75;margin-bottom:.7em;text-transform:none;letter-spacing:.02em}
.aw-alt{font-size:.62em;opacity:.8;margin-top:.6em;font-weight:500}
.aw-sub{opacity:.8;font-size:.5em;font-weight:500}
.aw-img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#000}
.aw-deck{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#000}.aw-deck canvas{display:block}
.aw-img.cover{object-fit:cover}
.aw-cd{font-variant-numeric:tabular-nums;font-weight:700;line-height:1}
.aw-cdl{font-size:.22em;font-weight:500;opacity:.85;margin-bottom:.5em;line-height:1.2}
.aw-logo{max-width:46%;max-height:46%;object-fit:contain}
.aw-name{font-weight:700;font-size:min(6vw,10vh);line-height:1.15}
.aw-qr{display:flex;align-items:center;justify-content:center;gap:5%;width:100%;text-align:left}.aw-qr img{background:#fff;border-radius:3%;padding:1.2%;box-sizing:content-box;flex:none}
.aw-qrt{display:flex;flex-direction:column;gap:.25em;line-height:1.15;max-width:48%}.aw-qrt b{font-weight:700}.aw-qrt span{font-size:.62em;opacity:.9;font-weight:500}.aw-qrt small{font-size:.42em;opacity:.8;font-weight:500;word-break:break-all;margin-top:.4em}
.aw-black{background:#000;opacity:0;pointer-events:none;transition:opacity .4s ease}
.aw-black.on{opacity:1}
.aw-notice{top:auto;height:auto;bottom:0;background:rgba(0,0,0,.78);color:#fff;font-weight:600;font-size:min(3.2vw,5.4vh);padding:.35em 0;white-space:nowrap;overflow:hidden;display:none;z-index:3}
.aw-notice.on{display:block}
.aw-notice span{display:inline-block;padding-left:100%;animation:awtick var(--d,20s) linear infinite}
@keyframes awtick{to{transform:translateX(-100%)}}
`;
function ensureCSS(doc){if(doc.getElementById('aw-scr-css'))return;const s=doc.createElement('style');s.id='aw-scr-css';s.textContent=CSS;doc.head.appendChild(s)}

/* biggest font size that fits the box */
function fit(el,box,maxPx,minPx){
  let lo=minPx||14,hi=maxPx;el.style.fontSize=hi+'px';
  if(el.scrollHeight<=box.clientHeight&&el.scrollWidth<=box.clientWidth+1)return hi;
  for(let n=0;n<9;n++){const m=(lo+hi)/2;el.style.fontSize=m+'px';(el.scrollHeight<=box.clientHeight&&el.scrollWidth<=box.clientWidth+1)?lo=m:hi=m}
  el.style.fontSize=lo+'px';return lo;
}
function textStyle(t){
  const sh=t.shadow?'0 0.04em 0.12em rgba(0,0,0,.85),0 0 0.5em rgba(0,0,0,.45)':'none';
  const ol=t.outline?`-webkit-text-stroke:0.035em ${t.color==='#000000'||t.color==='#000'?'#fff':'#000'};paint-order:stroke fill;`:'';
  return `color:${t.color};font-family:${FONTS[t.font]||FONTS.outfit};font-weight:${t.bold?700:500};text-shadow:${sh};${ol}${t.upper?'text-transform:uppercase;':''}`;
}
function fmtCD(ms){ms=Math.max(0,ms);const s=Math.ceil(ms/1000),h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(x).padStart(2,'0')}

/* sermon decks from Pangaral, drawn by the same code that drew them there (/sermon-slides/render.js) */
const DKIMG={};let DKS=null,DKB=null,DKW={};
const DKR=G.SSDraw?G.SSDraw({S:()=>DKS,bg:()=>DKB,t:k=>DKW[k]||''}):null;
function deckBg(src){if(!src)return null;let e=DKIMG[src];if(!e){e=DKIMG[src]={img:new Image(),ok:false,cbs:[]};e.img.onload=()=>{e.ok=true;e.cbs.splice(0).forEach(f=>f())};e.img.src=src}return e}
/* sermon slides with pictures: draw again once a picture has loaded */
const DK_CV=new Set();
try{addEventListener('ss-img',()=>{DK_CV.forEach(cv=>{if(!cv.isConnected){DK_CV.delete(cv);return}const a=cv._dk;if(a)drawDeck(cv,a[0],a[1],a[2])})})}catch(e){}
function drawDeck(cv,sl,W,H){
  if(!DKR||!cv||!sl||!sl.s)return;
  if(sl.s.type==='im'){cv._dk=[sl,W,H];DK_CV.add(cv)}
  const look=sl.look||{};const bw=look.ratio==='4:3'?1440:1920,bh=1080,sc=Math.min(W/bw,H/bh);
  cv.width=Math.max(1,Math.round(bw*sc));cv.height=Math.max(1,Math.round(bh*sc));
  const e=deckBg(sl.bg);
  const paint=()=>{DKS={...look};DKB=e&&e.ok?e.img:null;DKW=sl.words||{};try{DKR.drawSlide(cv.getContext('2d'),JSON.parse(JSON.stringify(sl.s)),sc)}catch(er){}};
  paint();if(e&&!e.ok)e.cbs.push(paint);
  const F=DKR.FONTS[look.font]||DKR.FONTS.serif,doc=cv.ownerDocument;
  if(doc.fonts){const want=[F.w+' 40px "'+F.f+'"',F.h+' 40px "'+F.f+'"',F.s+' 40px "'+F.f+'"','500 40px "Outfit"','400 40px "Outfit"'];
    if(!want.every(f=>{try{return doc.fonts.check(f)}catch(er){return true}}))Promise.all(want.map(f=>doc.fonts.load(f).catch(()=>{}))).then(paint)}
}
function deckText(s){if(!s)return '';if(s.type==='l')return (s.rows||[]).map(r=>r.t).join(' · ');if(s.type==='tb')return (s.rows||[]).map(r=>r.join(' ')).join(' · ');if(s.type==='im')return s.cap||'';if(s.type==='v')return (s.vs||[]).map(u=>u.t).join(' ');if(s.type==='p'||s.type==='h')return s.text||'';if(s.type==='t')return [s.title,s.spk].filter(Boolean).join(' · ');if(s.type==='c')return (s.lines||[]).join(' ');return ''}
function deckLabel(s,lang){const tl=lang==='tl';if(!s)return '';if(s.type==='l')return 'List';if(s.type==='tb')return 'Table';if(s.type==='im')return tl?'Larawan':'Picture';if(s.type==='v')return s.ref||'';if(s.type==='h')return 'Header';if(s.type==='p')return 'Main point';if(s.type==='t')return tl?'Pamagat':'Title';if(s.type==='c')return 'Copyright';return ''}

/* the TV. S = {mode, slide, theme, notice, logo, name, dir, vol, seq}. opt.mute: the operator's small copy (no sound) */
const SPEED={quick:200,normal:380,slow:750};
function trans(t){if(t.trans)return {k:t.trans,ms:SPEED[t.speed]||SPEED.normal};return {k:t.fade===false?'cut':'fade',ms:SPEED.normal}}
const media=k=>k==='image'||k==='video'||k==='deck';/* full-screen pictures: black behind, no darkening */
const keepKey=k=>k==='image'||k==='video';/* redrawn only when the picture or video itself changes */
function drawScreen(root,S,opt){
  opt=opt||{};
  const doc=root.ownerDocument;ensureCSS(doc);
  let sc=root.querySelector(':scope>.aw-scr');
  if(!sc){sc=doc.createElement('div');sc.className='aw-scr';sc.innerHTML='<div class="aw-bg"></div><div class="aw-dim"></div><div class="aw-black"></div><div class="aw-notice"><span></span></div>';root.appendChild(sc);sc._k={}}
  const t={...DEF_THEME,...(S.theme||{})};const K=sc._k;const W=sc.clientWidth||1920,H=sc.clientHeight||1080;
  sc.dataset.align=t.align;sc.dataset.pos=t.pos;sc.classList.toggle('stream',!!opt.stream);if(opt.stream){sc.dataset.band=t.band||'box';sc.style.setProperty('--bo',Math.max(0,Math.min(100,t.bandOp==null?60:+t.bandOp))/100);sc.style.setProperty('--off',Math.max(0,Math.min(30,t.offset==null?5:+t.offset))+'%')}
  const tr=trans(t);sc.style.setProperty('--td',tr.ms+'ms');
  /* background: only touched when it changes, so a video keeps playing */
  const slide=S.slide||{kind:'blank'};
  const bg=media(slide.kind)?{type:'preset',v:'black'}:(t.bg||DEF_THEME.bg);
  const bgKey=JSON.stringify(bg);
  if(K.bg!==bgKey){K.bg=bgKey;const b=sc.querySelector('.aw-bg');b.innerHTML='';b.style.background='';
    if(bg.type==='preset')b.style.background=BGS[bg.v]||BGS.night;
    else if(bg.type==='color')b.style.background=bg.v||'#000';
    else if(bg.type==='media'){b.style.background='#000';mediaURL(bg.id).then(u=>{if(K.bg!==bgKey||!u)return;
      if(bg.video){const v=doc.createElement('video');v.src=u;v.muted=true;v.loop=true;v.autoplay=true;v.playsInline=true;b.appendChild(v);v.play().catch(()=>{})}
      else{const i=doc.createElement('img');i.src=u;i.alt='';b.appendChild(i)}})}}
  const plainBg=bg.type==='preset'&&['black','white','green'].includes(bg.v)||bg.type==='color';
  sc.querySelector('.aw-dim').style.opacity=plainBg||media(slide.kind)?0:(t.dim||0)/100;
  /* black screen: a cover over everything, so a video or countdown underneath keeps going */
  sc.querySelector('.aw-black').classList.toggle('on',S.mode==='black');
  const mode=S.mode==='black'?(K.mode||'show'):S.mode;K.mode=mode;
  /* volume changes reach a playing video without starting it again */
  const cv=currentVideo(root);if(cv&&!opt.mute&&S.vol!=null){cv.volume=Math.max(0,Math.min(1,S.vol));}
  /* notice ticker */
  const nt=sc.querySelector('.aw-notice');const nOn=!!(S.notice&&S.notice.on&&S.notice.text);
  nt.classList.toggle('on',nOn&&S.mode!=='black');
  if(nOn&&K.notice!==S.notice.text){K.notice=S.notice.text;const sp=nt.querySelector('span');sp.textContent=S.notice.text;sp.style.setProperty('--d',Math.max(12,S.notice.text.length*0.28)+'s')}
  /* content */
  const ck=JSON.stringify(keepKey(slide.kind)&&mode==='show'?[mode,slide.kind,slide.media,slide.cover,W,H]:[mode,slide,t.font,t.size,t.color,t.shadow,t.outline,t.upper,t.bold,t.align,t.pos,t.label,S.logo,S.name,W,H]);
  if(K.content===ck)return;K.content=ck;
  if(K.cdTimer){clearInterval(K.cdTimer);K.cdTimer=null}
  const lay=doc.createElement('div');lay.className='aw-layer';
  const style=textStyle(t);
  const base=Math.min(W*0.075,H*0.12)*(t.size||100)/100*(t.pos==='bottom'||opt.stream?0.55:1);
  let h='',fitIt=true,foot='';
  /* the logo screen shows even when nothing else is on the TV yet (before the service) */
  if(mode==='logo'){fitIt=false;h=`<div class="aw-box" style="${style}">${S.logo?'<img class="aw-logo" alt="">':''}${S.name?`<div class="aw-name">${esc(S.name)}</div>`:''}</div>`}
  else if(mode==='clear'||slide.kind==='blank'){h='';fitIt=false}
  else if(slide.kind==='lyrics'){
    h=`<div class="aw-box"><div class="aw-txt" style="${style}">${t.label&&slide.label?`<div class="aw-lbl">${esc(slide.label)}</div>`:''}${(slide.lines||[]).map(l=>`<span class="l">${esc(l)}</span>`).join('')}</div></div>`;
    foot=slide.foot||'';
  }
  else if(slide.kind==='bible'){
    h=`<div class="aw-box"><div class="aw-txt" style="${style};text-wrap:pretty">${slide.head?`<div class="aw-hd">${esc(slide.head)}</div>`:''}${(slide.verses||[]).map(v=>`${v.n?`<span class="aw-vn">${esc(v.n)}</span>`:''}${esc(v.t)}`).join(' ')}${slide.alt?`<div class="aw-alt">${esc(slide.alt)}</div>`:''}<div class="aw-ref">${esc(slide.ref||'')}</div></div></div>`;
  }
  else if(slide.kind==='text'){
    h=`<div class="aw-box"><div class="aw-txt" style="${style}">${slide.head?`<div class="aw-hd">${esc(slide.head)}</div>`:''}${slide.title?`<div class="aw-title">${esc(slide.title)}</div>`:''}${(slide.lines||[]).length?`<div class="aw-sub" style="font-size:${slide.title?'.6em':'1em'}">${slide.lines.map(l=>`<span class="l">${esc(l)||'&nbsp;'}</span>`).join('')}</div>`:''}</div></div>`;
  }
  else if(slide.kind==='countdown'){fitIt=false;
    h=`<div class="aw-box"><div style="${style};font-size:${Math.min(W*0.2,H*0.32)}px;text-align:center">${slide.label?`<div class="aw-cdl">${esc(slide.label)}</div>`:''}<div class="aw-cd">${fmtCD(slide.to-Date.now())}</div></div></div>`;
  }
  else if(slide.kind==='image'){fitIt=false;h=`<img class="aw-img${slide.cover?' cover':''}" alt="">`}
  else if(slide.kind==='deck'){fitIt=false;h='<div class="aw-deck"><canvas></canvas></div>'}
  else if(slide.kind==='qr'){fitIt=false;const q=Math.min(H*0.56,W*0.36);
    h=`<div class="aw-qr" style="${style}"><img src="${esc(slide.svg)}" alt="" style="width:${q}px;height:${q}px"><div class="aw-qrt" style="font-size:${Math.min(W*0.045,H*0.075)}px"><b>${esc(slide.title||'')}</b><span>${esc(slide.sub||'')}</span><small>${esc(slide.url||'')}</small></div></div>`}
  else if(slide.kind==='video'){fitIt=false;h='<video class="aw-img aw-vid" playsinline preload="auto"></video>'}
  lay.innerHTML=h+(foot?`<div class="aw-foot" style="${style};font-weight:500;text-transform:none">${esc(foot)}</div>`:'');
  const old=[...sc.querySelectorAll('.aw-layer')];
  /* the old slide's video stops when it is replaced */
  old.forEach(o=>{const v=o.querySelector('video');if(v){try{v.pause()}catch(e){}}});
  sc.insertBefore(lay,sc.querySelector('.aw-black'));
  if(fitIt){const tx=lay.querySelector('.aw-txt');if(tx){
    const bw=W*0.88,bh=t.pos==='bottom'||opt.stream?H*0.3:H-W*0.11-(foot?H*0.075:0);
    /* measure a copy in a box the size of the space the text may use */
    const holder=doc.createElement('div');holder.style.cssText=`position:absolute;left:0;top:0;visibility:hidden;overflow:hidden;width:${bw}px;height:${bh}px`;
    const probe=tx.cloneNode(true);probe.style.width='fit-content';probe.style.maxWidth=bw+'px';holder.appendChild(probe);sc.appendChild(holder);
    const max=base*(slide.kind==='bible'?0.82:slide.small?0.32:1)*(slide.size?slide.size/100:1);let fs;
    /* songs: one lyric line = one row on the screen, so "2 lines per slide" really shows 2 lines.
       A line wraps only when keeping it whole would make the words too small to read from the back
       (under about 1/24 of the screen height, or under half the normal size) */
    if(slide.kind==='lyrics'){probe.style.whiteSpace='nowrap';const f1=fit(probe,holder,max,12);let wrap=false,f2=0;
      /* a line already as wide as the screen: when the slide was made bigger (A+), or the words would be too small,
         let the lines wrap (evenly) so the text keeps growing until it fills the screen */
      if(!slide.rows&&f1<max*0.98){probe.style.whiteSpace='normal';probe.style.textWrap='balance';f2=fit(probe,holder,max,12);
        wrap=((slide.size||100)>100||f1<Math.min(max*0.5,H*0.042))&&f2>f1*1.02}
      if(wrap){fs=f2;tx.style.whiteSpace='normal';tx.style.textWrap='balance'}else{fs=f1;tx.style.whiteSpace='nowrap'}}
    else fs=fit(probe,holder,max,12);
    holder.remove();tx.style.fontSize=fs+'px';if(foot)lay.style.paddingBottom=(H*0.075+W*0.02)+'px'}}
  if(mode==='logo'&&S.logo){const im=lay.querySelector('.aw-logo');if(im)mediaURL(S.logo).then(u=>{if(u)im.src=u;else im.remove()})}
  if(mode==='show'&&slide.kind==='image'){const im=lay.querySelector('.aw-img');mediaURL(slide.media).then(u=>{if(u)im.src=u})}
  if(mode==='show'&&slide.kind==='video'){const v=lay.querySelector('video');v.loop=!!slide.loop;v.muted=!!opt.mute;if(!opt.mute&&S.vol!=null)v.volume=Math.max(0,Math.min(1,S.vol));
    mediaURL(slide.media).then(u=>{if(!u||!v.isConnected)return;v.src=u;
      if(slide.paused)return;
      const p=v.play();if(p&&p.catch)p.catch(e=>{
        /* the browser blocks sound until someone clicks in this window: play without sound and say so */
        if(e&&e.name==='NotAllowedError'&&!v.muted){v.muted=true;v._blocked=true;v.play().catch(()=>{})}})})}
  if(slide.kind==='deck'){const cv=lay.querySelector('.aw-deck canvas');if(cv)drawDeck(cv,slide,W,H)}
  if(slide.kind==='countdown'&&mode==='show'){const el=lay.querySelector('.aw-cd');K.cdTimer=setInterval(()=>{if(!el.isConnected){clearInterval(K.cdTimer);return}el.textContent=fmtCD(slide.to-Date.now())},250)}
  /* fade, cut or slide in from the side (from the left when going back) */
  const drop=o=>o.remove();
  if(tr.k==='cut'||!old.length){old.forEach(drop);return}
  if(tr.k==='slide'){const d=S.dir<0?-1:1;lay.style.transform=`translateX(${d*100}%)`;lay.getBoundingClientRect();
    requestAnimationFrame(()=>{lay.classList.add('anim');lay.style.transform='translateX(0)';old.forEach(o=>{o.classList.add('anim');o.style.transform=`translateX(${-d*100}%)`;setTimeout(()=>drop(o),tr.ms+60)})});return}
  lay.classList.add('out');lay.getBoundingClientRect();
  requestAnimationFrame(()=>{lay.classList.add('anim');lay.classList.remove('out');old.forEach(o=>{o.classList.add('anim','out');setTimeout(()=>drop(o),tr.ms+60)})});
}
/* the video on the TV now, if any */
function currentVideo(root){const sc=root.querySelector(':scope>.aw-scr');if(!sc)return null;const ls=sc.querySelectorAll('.aw-layer');const l=ls[ls.length-1];return l?l.querySelector('video'):null}

/* the singers' and band's screen: chords, next part, clock, message */
const STAGE_CSS=`
.aw-stage{position:absolute;inset:0;background:#000;color:#eee;font-family:Outfit,system-ui,sans-serif;display:grid;grid-template-rows:auto auto 1fr auto;overflow:hidden}
.aw-st-top{display:flex;gap:2vw;align-items:baseline;padding:1.2vh 2vw;background:#151515;font-size:min(2.4vw,4vh);white-space:nowrap}
.aw-st-top b{color:#fff}.aw-st-top .k{color:#f0a35e;font-weight:700}.aw-st-top .sp{flex:1}.aw-st-top .clk{font-variant-numeric:tabular-nums;font-weight:700;color:#fff}
.aw-st-main{padding:2vh 3vw;overflow:hidden;position:relative}
.aw-st-lbl{color:#e3c786;font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:.5em;margin-bottom:.3em}
.aw-st-cur{font-family:ui-monospace,'Courier New',monospace;white-space:pre;line-height:1.15}
.aw-st-cur .c{color:#f0a35e;font-weight:700}.aw-st-cur .l{color:#fff;font-weight:600}
.aw-st-plain{white-space:normal;font-family:Outfit,system-ui,sans-serif;color:#fff;font-weight:600;line-height:1.25}
.aw-st-next{border-top:2px solid #333;padding:1.2vh 3vw 1.6vh;color:#9a9a9a;font-size:min(2.6vw,4.4vh);max-height:24vh;overflow:hidden}
.aw-st-next b{color:#e3c786;font-size:.7em;letter-spacing:.08em;text-transform:uppercase;margin-right:.6em}
.aw-st-msg{margin:1.2vh 3vw 0;background:#c0262d;color:#fff;font-weight:800;text-align:center;border-radius:12px;padding:.25em .5em;font-size:min(4.4vw,7vh);z-index:2;animation:awblink 1.2s ease-in-out 3}
@keyframes awblink{50%{opacity:.45}}
.aw-st-img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.aw-st-black{position:absolute;right:2vw;bottom:1vh;color:#c0262d;font-weight:800;font-size:min(2vw,3.2vh)}
`;
function drawStage(root,S){
  const doc=root.ownerDocument;
  if(!doc.getElementById('aw-st-css')){const s=doc.createElement('style');s.id='aw-st-css';s.textContent=STAGE_CSS;doc.head.appendChild(s)}
  let st=root.querySelector(':scope>.aw-stage');
  if(!st){st=doc.createElement('div');st.className='aw-stage';st.innerHTML='<div class="aw-st-top"></div><div class="aw-st-msgr"></div><div class="aw-st-main"></div><div class="aw-st-next"></div>';root.appendChild(st);
    const clk=()=>{const c=st.querySelector('.clk');if(c)c.textContent=new Date().toLocaleTimeString([],{hour:'numeric',minute:'2-digit'})};setInterval(clk,5000);st._clk=clk}
  const g=S.stage||{};const sl=S.slide||{};
  st.querySelector('.aw-st-top').innerHTML=`<b>${esc(g.title||'')}</b>${g.key?`<span class="k">${esc(g.key)}</span>`:''}${g.pos?`<span>${esc(g.pos)}</span>`:''}<span class="sp"></span><span class="clk"></span>`;st._clk();
  const main=st.querySelector('.aw-st-main');
  const mr=st.querySelector('.aw-st-msgr');if(mr._m!==g.msg){mr._m=g.msg;mr.innerHTML=g.msg?`<div class="aw-st-msg">${esc(g.msg)}</div>`:''}
  let h='';
  if(S.mode==='black')h+='<div class="aw-st-black">● BLACK</div>';else if(S.mode==='clear')h+='<div class="aw-st-black">● TEXT HIDDEN</div>';
  let body='';
  if(g.cur&&g.cur.length)body=`<div class="aw-st-cur">${g.label?`<div class="aw-st-lbl">${esc(g.label)}</div>`:''}${g.cur.map(x=>(x.c?`<span class="c">${esc(x.c)}</span>\n`:'')+(x.l!=null?`<span class="l">${esc(x.l)}</span>\n`:'')).join('')}</div>`;
  else if(sl.kind==='bible')body=`<div class="aw-st-plain">${(sl.verses||[]).map(v=>`<sup>${esc(v.n)}</sup> ${esc(v.t)}`).join(' ')}<div style="color:#e3c786;font-size:.6em;margin-top:.4em">${esc(sl.ref||'')}</div></div>`;
  else if(sl.kind==='lyrics'||sl.kind==='text')body=`<div class="aw-st-plain">${sl.title?`<b>${esc(sl.title)}</b><br>`:''}${(sl.lines||[]).map(esc).join('<br>')}</div>`;
  else if(sl.kind==='qr')body=`<div class="aw-st-plain">📱 ${esc(sl.title||'')}<br><span style="font-size:.6em;color:#aaa">${esc(sl.url||'')}</span></div>`;
  else if(sl.kind==='countdown')body=`<div class="aw-st-plain">${esc(sl.label||'')} <span class="aw-cd">${fmtCD(sl.to-Date.now())}</span></div>`;
  else if(sl.kind==='image')body='<img class="aw-st-img" alt="">';
  else if(sl.kind==='video')body=`<div class="aw-st-plain">▶ ${esc(sl.label||'Video')}</div>`;
  else if(sl.kind==='deck'&&sl.s){const d=sl.s;body=`<div class="aw-st-plain">${d.head?`<div style="color:#9a9a9a;font-size:.55em">${esc(d.head)}</div>`:''}${d.type==='v'?`<div style="color:#e3c786;font-size:.6em;margin-bottom:.3em">${esc(d.ref||'')}</div>`:''}${esc(deckText(d))}</div>`}
  main.innerHTML=h+'<div class="aw-st-fit">'+body+'</div>';
  const f=main.querySelector('.aw-st-fit');const inner=f.firstElementChild;
  if(inner&&inner.classList.contains('aw-st-img')){f.style.cssText='position:absolute;inset:2vh 3vw';mediaURL(sl.media).then(u=>{if(u)inner.src=u});
    const nx0=st.querySelector('.aw-st-next');nx0.innerHTML=g.next?`<b>${esc(g.nextLabel||'Next')}</b>${esc(g.next)}`:'';nx0.style.display=g.next?'':'none';return}
  if(inner){f.style.cssText='position:absolute;inset:2vh 3vw;overflow:hidden';inner.style.width='fit-content';inner.style.maxWidth='100%';
    if(inner.classList.contains('aw-st-plain'))inner.style.maxWidth='100%';
    const H=main.clientHeight||600;fit(inner,f,H*0.2,12)}
  const nx=st.querySelector('.aw-st-next');
  nx.innerHTML=g.next?`<b>${esc(g.nextLabel||'Next')}</b>${esc(g.next)}`:'';nx.style.display=g.next?'':'none';
}
G.AwScreen={drawScreen,drawStage,drawDeck,deckText,deckLabel,currentVideo,FONTS,BGS,DEF_THEME,idbGet,idbPut,idbDel,mediaURL,esc};
})(typeof window!=='undefined'?window:globalThis);
