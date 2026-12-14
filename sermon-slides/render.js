/* Pangaral: how a slide is drawn (Dunong Agapay). Made by Dunong (https://dunong.org).
   Shared by Pangaral and Awitan Presenter, so a sermon deck looks the same on both.
   SSDraw(env) gives the drawing functions; env.S() is the slide settings (theme, font, align, ratio, nums, size),
   env.bg() an Image for a background picture or null, env.t(key) the words 'scrip', 'empty' and 'emptySub'. */
(function(G){
'use strict';
G.SSDraw=function(env){
const S=new Proxy({},{get:(o,k)=>(env.S()||{})[k],set:(o,k,v)=>{(env.S()||{})[k]=v;return true}});
const BG=()=>env.bg?env.bg():null;
const THEMES={
  night:{bg:'#0d1b2e',bg2:'#1c3a5e',ink:'#ffffff',acc:'#e3c786',soft:'#b9c6d8',sw:'#e3c786'},
  black:{bg:'#000000',ink:'#ffffff',acc:'#f2d98d',soft:'#a6a6a6',sw:'#ffffff'},
  maroon:{bg:'#3a0d1c',bg2:'#62203a',ink:'#ffffff',acc:'#f2d98d',soft:'#dcbcc7',sw:'#f2d98d'},
  green:{bg:'#0c3328',bg2:'#1a5844',ink:'#ffffff',acc:'#f2d98d',soft:'#b7d6c8',sw:'#f2d98d'},
  gold:{bg:'#e3c786',bg2:'#f1dfb2',ink:'#2b2414',acc:'#7a3d0f',soft:'#5f4e2b',sw:'#2b2414'},
  light:{bg:'#fbf7ec',ink:'#1f1a10',acc:'#8a6516',soft:'#776b55',sw:'#8a6516'},
  royal:{bg:'#24133d',bg2:'#4b2b7a',ink:'#ffffff',acc:'#f2d98d',soft:'#cdbfe3',sw:'#f2d98d'},
  ocean:{bg:'#05293d',bg2:'#0f5e7f',ink:'#ffffff',acc:'#8fe0e6',soft:'#b4d5e2',sw:'#8fe0e6'},
  sunrise:{bg:'#4a1606',bg2:'#b4521c',ink:'#ffffff',acc:'#ffe2a3',soft:'#f4cdb3',sw:'#ffe2a3'},
  slate:{bg:'#1c2026',bg2:'#3a414c',ink:'#ffffff',acc:'#9fd3ff',soft:'#b9c2cc',sw:'#9fd3ff'},
  sky:{bg:'#e7f1fa',bg2:'#ffffff',ink:'#0f2a44',acc:'#1d5f99',soft:'#4d6278',sw:'#1d5f99'},
  mint:{bg:'#e3f3ea',bg2:'#ffffff',ink:'#10362a',acc:'#1d7a50',soft:'#4b6b5d',sw:'#1d7a50'},
  blush:{bg:'#fae8ec',bg2:'#ffffff',ink:'#3d1420',acc:'#a3294a',soft:'#7a5560',sw:'#a3294a'},
  lavender:{bg:'#ece6f8',bg2:'#ffffff',ink:'#2a1a4a',acc:'#6b3fb0',soft:'#625577',sw:'#6b3fb0'},
  peach:{bg:'#fde9d6',bg2:'#fffaf4',ink:'#3d220d',acc:'#b04e0b',soft:'#7a5a40',sw:'#b04e0b'},
  stone:{bg:'#ecebe7',bg2:'#ffffff',ink:'#1f2328',acc:'#3c5a7a',soft:'#5c6168',sw:'#3c5a7a'}};
/* dark backgrounds with light words, and light backgrounds with dark words */
const DARK_T=['night','black','maroon','green','royal','ocean','sunrise','slate'],LIGHT_T=['light','gold','sky','mint','blush','lavender','peach','stone'];
const FONTS={serif:{f:'Lora',w:600,h:700,s:'italic 500'},sans:{f:'Outfit',w:500,h:700,s:'400'},bold:{f:'Montserrat',w:700,h:800,s:'500'},
  merri:{f:'Merriweather',w:400,h:700,s:'italic 400'},source:{f:'Source Sans 3',w:600,h:700,s:'italic 400'},nunito:{f:'Nunito',w:600,h:800,s:'500'},
  playfair:{f:'Playfair Display',w:500,h:700,s:'italic 400'},oswald:{f:'Oswald',w:400,h:600,s:'300'}};
const PFONT={serif:'Georgia',sans:'Calibri',bold:'Arial',merri:'Georgia',source:'Calibri',nunito:'Calibri',playfair:'Georgia',oswald:'Arial Narrow'};
const BW=()=>S.ratio==='4:3'?1440:1920,BH=1080,LH=1.3;
function col(){const th=THEMES[S.theme]||THEMES.night;return BG()?{bg:'#000',ink:'#ffffff',acc:'#f2d98d',soft:'#e2e2e2'}:th}
function paintBg(x,W,H){
  const c=col();
  if(BG()){x.fillStyle='#000';x.fillRect(0,0,W,H);const r=Math.max(W/BG().width,H/BG().height);const w=BG().width*r,h=BG().height*r;x.drawImage(BG(),(W-w)/2,(H-h)/2,w,h);x.fillStyle='rgba(0,0,0,.56)';x.fillRect(0,0,W,H);return}
  if(c.bg2){const g=x.createRadialGradient(W/2,H*0.42,H*0.05,W/2,H*0.5,W*0.75);g.addColorStop(0,c.bg2);g.addColorStop(1,c.bg);x.fillStyle=g}else x.fillStyle=c.bg;
  x.fillRect(0,0,W,H);
}
function tokens(units,useNums,key){
  const out=[];
  units.forEach((u,i)=>{const s=(u[key]||'').trim();if(!s)return;const w=s.split(/\s+/);
    if(useNums&&!u.nonum&&!(u.part>0)){out.push({t:String(u.v),num:true,glue:true})}
    w.forEach(x=>out.push({t:x}))});
  return out;
}
function lay(x,toks,size,maxW,font){
  const F=FONTS[S.font]||FONTS.serif;
  const main=font+' '+size+'px "'+F.f+'"',small=F.h+' '+Math.round(size*0.55)+'px "'+F.f+'"';
  x.font=main;const sp=x.measureText(' ').width;
  const units=[];let pend=null;
  toks.forEach(k=>{x.font=k.num?small:main;const w=x.measureText(k.t).width+(k.num?size*0.12:0);
    if(pend){pend.parts.push(k);pend.w+=w;pend=null;return}
    const u={parts:[k],w};units.push(u);if(k.glue)pend=u});
  const lines=[];let cur=null,widest=0;
  units.forEach(u=>{if(cur&&cur.w+sp+u.w>maxW){lines.push(cur);cur=null}if(!cur)cur={u:[u],w:u.w};else{cur.u.push(u);cur.w+=sp+u.w}});
  if(cur)lines.push(cur);
  lines.forEach(l=>widest=Math.max(widest,l.w));
  return{lines,size,sp,main,small,h:lines.length*size*LH,widest};
}
function fitBody(x,s,boxW,boxH){
  const F=FONTS[S.font]||FONTS.serif;
  const t1=tokens(s.vs,S.nums&&!s.vs[0].all,'t'),t2=s.ver2?tokens(s.vs,S.nums&&!s.vs[0].all,'t2'):[];
  const ok=sz=>{const a=lay(x,t1,sz,boxW,F.w);let b=null,h=a.h;if(t2.length){b=lay(x,t2,Math.round(sz*0.68),boxW,F.s);h+=sz*0.7+b.h}return{a,b,h,fit:h<=boxH&&a.widest<=boxW&&(!b||b.widest<=boxW)}};
  let lo=22,hi=S.size==='big'?120:S.size==='more'?84:104,best=ok(lo);
  while(lo<=hi){const m=(lo+hi)>>1;const r=ok(m);if(r.fit){best=r;lo=m+1}else hi=m-1}
  return best;
}
function drawLines(x,L,top,left,boxW,color,numColor){
  L.lines.forEach((l,i)=>{
    const base=top+i*L.size*LH+L.size*(LH-1)/2+L.size*0.82;
    let px=S.align==='left'?left:left+(boxW-l.w)/2;
    l.u.forEach((u,j)=>{if(j)px+=L.sp;u.parts.forEach(k=>{
      if(k.num){x.font=L.small;x.fillStyle=numColor;x.fillText(k.t,px,base-L.size*0.36);px+=x.measureText(k.t).width+L.size*0.12}
      else{x.font=L.main;x.fillStyle=color;x.fillText(k.t,px,base);px+=x.measureText(k.t).width}})});
  });
}
/* pictures: loaded once; a 'ss-img' event tells the page to draw again when one is ready */
const IMG=G.__ssImgs||(G.__ssImgs=new Map());
function pic(src){if(!src)return null;let e=IMG.get(src);
  if(!e){e=new Image();e.onload=()=>{try{G.dispatchEvent&&G.dispatchEvent(new Event('ss-img'))}catch(_){}};e.src=src;IMG.set(src,e)}
  return e.complete&&e.naturalWidth?e:null}
function picsReady(list){return Promise.all((list||[]).filter(s=>s&&s.src).map(s=>new Promise(r=>{if(pic(s.src))return r();const im=IMG.get(s.src);im.addEventListener('load',r,{once:true});im.addEventListener('error',r,{once:true});setTimeout(r,8000)})))}
function drawPic(x,s,left,top,w,h,c){
  const capH=s.cap?64:0,ih=h-capH;const im=pic(s.src);
  const iw0=(im&&im.naturalWidth)||s.w||16,ih0=(im&&im.naturalHeight)||s.h||9;const r=Math.min(w/iw0,ih/ih0);const dw=iw0*r,dh=ih0*r;const dx=left+(w-dw)/2,dy=top+(ih-dh)/2;
  if(im)x.drawImage(im,dx,dy,dw,dh);
  else{x.globalAlpha=.5;x.strokeStyle=c.soft;x.lineWidth=3;x.setLineDash([14,10]);x.strokeRect(dx,dy,dw,dh);x.setLineDash([]);x.globalAlpha=1;
    x.fillStyle=c.soft;x.textAlign='center';x.font='500 40px "Outfit"';x.fillText(env.t('pic')||'Picture',left+w/2,dy+dh/2+14);x.textAlign='left'}
  if(s.cap){const F=FONTS[S.font]||FONTS.serif;const sz=fitText(x,s.cap,F.s,F.f,w,40,24);x.font=F.s+' '+sz+'px "'+F.f+'"';x.fillStyle=c.soft;x.textAlign='center';x.fillText(s.cap,left+w/2,dy+dh+48);x.textAlign='left'}
}
/* a list: the bullet or number in the accent colour, sub-points indented; s.show = how many points are showing so far */
function listLay(x,s,w,h,F){
  const mx=S.size==='big'?96:S.size==='more'?66:84;let best=null;
  for(let sz=mx;sz>=24;sz-=2){x.font=F.h+' '+sz+'px "'+F.f+'"';
    const rows=s.rows.map(r=>{const ind=r.lv*sz*1.25,mw=r.mk==='•'?sz*0.85:x.measureText(r.mk).width+sz*0.4;const L=lay(x,r.t.split(/\s+/).filter(Boolean).map(v=>({t:v})),sz,w-ind-mw,r.lv?F.s.replace('italic ',''):F.w);return{r,ind,mw,L}});
    const gap=sz*0.42,tot=rows.reduce((a,o)=>a+o.L.h,0)+gap*(rows.length-1),wid=Math.max(...rows.map(o=>o.ind+o.mw+o.L.widest));
    best={rows,gap,tot,wid,sz};if(tot<=h&&rows.every(o=>o.L.widest<=w-o.ind-o.mw))break}
  return best}
function drawList(x,s,left,top,w,h,c,F){
  const B=listLay(x,s,w,h,F);if(!B)return;
  const lx=S.align==='left'?left:left+Math.max(0,(w-B.wid)/2);let y=top+Math.max(0,(h-B.tot)/2);
  const sv=S.align;S.align='left';
  B.rows.forEach((o,i)=>{if(i<(s.show===undefined?B.rows.length:s.show)){
      const sz=o.L.size,base=y+sz*(LH-1)/2+sz*0.82;
      if(o.r.mk==='•'){x.fillStyle=c.acc;x.beginPath();x.arc(lx+o.ind+sz*0.28,base-sz*0.3,sz*(o.r.lv?0.1:0.13),0,Math.PI*2);x.fill()}
      else{x.font=F.h+' '+sz+'px "'+F.f+'"';x.fillStyle=c.acc;x.fillText(o.r.mk,lx+o.ind,base)}
      drawLines(x,o.L,y,lx+o.ind+o.mw,w,o.r.lv?c.soft:c.ink,c.acc)}
    y+=o.L.h+B.gap});
  S.align=sv;
}
/* a table: the first row is the header; columns share the width by how much they hold */
function tableLay(x,s,w,h,F){
  const nc=Math.max(...s.rows.map(r=>r.length));let best=null;
  for(let sz=S.size==='big'?84:S.size==='more'?60:72;sz>=14;sz-=2){const cp=sz*0.5;
    const nat=[];for(let j=0;j<nc;j++){let m=sz*2;s.rows.forEach((r,i)=>{x.font=(i?F.w:F.h)+' '+sz+'px "'+F.f+'"';m=Math.max(m,x.measureText(r[j]||'').width+cp*2)});nat.push(m)}
    let cw;const sum=nat.reduce((a,b)=>a+b,0);
    if(sum<=w)cw=nat;else{const fair=w/nc;const given=nat.map(n=>Math.min(n,fair));const left=w-given.reduce((a,b)=>a+b,0);const want=nat.map((n,j)=>n-given[j]);const ws=want.reduce((a,b)=>a+b,0)||1;cw=given.map((g,j)=>g+left*want[j]/ws)}
    const rows=s.rows.map((r,i)=>{const cells=cw.map((cwj,j)=>lay(x,(r[j]||'').split(/\s+/).filter(Boolean).map(v=>({t:v})),sz,cwj-cp*2,i?F.w:F.h));return{cells,h:Math.max(sz*LH,...cells.map(L=>L.h))+cp*1.2}});
    const tot=rows.reduce((a,o)=>a+o.h,0);best={sz,cp,cw,rows,tot,tw:cw.reduce((a,b)=>a+b,0)};
    if(tot<=h&&rows.every(o=>o.cells.every((L,j)=>L.widest<=cw[j]-cp*2+1)))break}
  return best}
function drawTable(x,s,left,top,w,h,c,F){
  const T=tableLay(x,s,w,h,F);if(!T)return;
  const tx=left+(w-T.tw)/2;let y=top+Math.max(0,(h-T.tot)/2);const sv=S.align;S.align='left';
  T.rows.forEach((o,i)=>{
    if(i===0){x.fillStyle=c.acc;x.globalAlpha=.22;x.fillRect(tx,y,T.tw,o.h);x.globalAlpha=1}
    else if(i%2===0){x.fillStyle=c.ink;x.globalAlpha=.05;x.fillRect(tx,y,T.tw,o.h);x.globalAlpha=1}
    let cx=tx;o.cells.forEach((L,j)=>{drawLines(x,L,y+T.cp*0.6,cx+T.cp,T.cw[j]-T.cp*2,i?c.ink:c.ink,c.acc);cx+=T.cw[j]});
    x.fillStyle=c.soft;x.globalAlpha=.4;x.fillRect(tx,y+o.h-1.5,T.tw,i===0?4:2);x.globalAlpha=1;
    y+=o.h});
  let cx=tx;x.fillStyle=c.soft;x.globalAlpha=.3;T.cw.slice(0,-1).forEach(cwj=>{cx+=cwj;x.fillRect(cx-1,top+Math.max(0,(h-T.tot)/2),2,T.tot)});x.globalAlpha=1;
  S.align=sv;
}
/* the letter size a list or table slide would get; the page uses it to decide how many points or rows go on one slide */
function blockSize(x,s){const W=BW(),pad=W*0.075,boxW=W-pad*2,F=FONTS[S.font]||FONTS.serif;
  const hb=s.head?HEAD_TOP+headLay(x,s.head,boxW).h:0,aT=s.head?hb+50:80,aH=BH-aT-70;
  const B=s.type==='l'?listLay(x,s,boxW,aH,F):tableLay(x,s,boxW,aH,F);if(!B)return 0;
  const fits=B.tot<=aH+1;return fits?B.sz:Math.min(B.sz,13)}
function fitText(x,str,font,fam,maxW,maxSize,minSize){let sz=maxSize;for(;sz>minSize;sz-=2){x.font=font+' '+sz+'px "'+fam+'"';if(x.measureText(str).width<=maxW)break}return sz}
function drawSlide(x,s,scale){
  const W=BW(),H=BH;x.save();x.setTransform(scale,0,0,scale,0,0);x.textBaseline='alphabetic';x.textAlign='left';
  paintBg(x,W,H);const c=col(),F=FONTS[S.font]||FONTS.serif;
  const pad=W*0.075,boxW=W-pad*2;
  if(!s){x.fillStyle=c.soft;x.textAlign='center';x.font='600 54px "Outfit"';x.fillText(env.t('empty'),W/2,H/2-10);x.font='400 36px "Outfit"';x.fillText(env.t('emptySub'),W/2,H/2+50);x.restore();return}
  if(s.type==='t'){
    x.textAlign='center';
    const T=lay(x,s.title.split(/\s+/).filter(Boolean).map(w=>({t:w})),Math.min(118,Math.max(48,fitTitle(x,s.title,boxW))),boxW,F.h);
    const subH=(s.spk?70:0)+(s.date?60:0);const top=(H-T.h-subH-(T.lines.length?40:0))/2;
    x.textAlign='left';const sv=S.align;S.align='center';drawLines(x,T,top,pad,boxW,c.ink,c.acc);S.align=sv;x.textAlign='center';
    let y=top+T.h+(T.lines.length?40:0);
    x.fillStyle=c.acc;x.fillRect(W/2-60,y-14,120,5);
    if(s.spk){x.font='500 50px "Outfit"';x.fillStyle=c.ink;x.fillText(s.spk,W/2,y+60);y+=70}
    if(s.date){x.font='400 40px "Outfit"';x.fillStyle=c.soft;x.fillText(s.date,W/2,y+60)}
    x.restore();return}
  if(s.type==='c'){
    const Ls=s.lines.map(l=>lay(x,l.split(/\s+/).map(w=>({t:w})),32,boxW*0.86,'400'));
    let y=(H-(90+Ls.reduce((a,L)=>a+L.h+26,0)))/2;
    x.textAlign='center';x.fillStyle=c.acc;x.font=F.h+' 48px "'+F.f+'"';x.fillText(env.t('scrip'),W/2,y+50);y+=90;
    Ls.forEach(L=>{x.textAlign='left';const sv=S.align;S.align='center';drawLines(x,L,y,pad+boxW*0.07,boxW*0.86,c.soft,c.soft);S.align=sv;y+=L.h+26});
    x.restore();return}
  /* lecture mode: the current header stays on top, smaller */
  let off=0,hb=0;
  if(s.head){const HL=headLay(x,s.head,boxW);drawLines(x,HL,HEAD_TOP,pad,boxW,c.ink,c.acc);hb=HEAD_TOP+HL.h;
    x.fillStyle=c.acc;x.globalAlpha=.4;x.fillRect(pad,hb+16,boxW,3);x.globalAlpha=1;off=hb+40-70}
  /* pictures, lists and tables, under the header when there is one */
  if(s.type==='im'||s.type==='l'||s.type==='tb'){
    const aT=s.head?hb+50:80,aH=H-aT-(s.type==='im'?50:70);
    if(s.type==='im')drawPic(x,s,pad,aT,boxW,aH,c);else if(s.type==='l')drawList(x,s,pad,aT,boxW,aH,c,F);else drawTable(x,s,pad,aT,boxW,aH,c,F);
    x.restore();return}
  if(s.type==='h'||s.type==='p'){
    const big=s.type==='h',areaT=s.head?hb+56:0,areaH=s.head?H-areaT-70:H;
    const L=fitPoint(x,s.text,boxW*0.92,s.head?areaH-40:BH-380,big?150:128),top=areaT+(areaH-L.h)/2+(s.head?0:14),left=S.align==='left';
    if(!s.head){x.fillStyle=c.acc;x.fillRect(left?pad+boxW*0.04:W/2-(big?90:70),top-56,big?180:140,big?9:7)}
    drawLines(x,L,top,pad+boxW*0.04,boxW*0.92,s.head?c.ink:c.ink,c.acc);
    x.restore();return}
  /* verse slide */
  const refSz=fitText(x,s.ref,F.h,F.f,boxW,s.head?50:58,30);
  x.font=F.h+' '+refSz+'px "'+F.f+'"';x.fillStyle=c.acc;x.textAlign=S.align==='left'?'left':'center';
  x.fillText(s.ref,S.align==='left'?pad:W/2,112+off);
  x.fillStyle=c.acc;x.globalAlpha=.55;x.fillRect(S.align==='left'?pad:W/2-48,138+off,96,4);x.globalAlpha=1;
  x.font='500 28px "Outfit"';x.fillStyle=c.soft;x.textAlign='center';x.fillText(s.label,W/2,H-46);
  x.textAlign='left';
  const top=186+off,bot=H-104,boxH=bot-top;
  const R=fitBody(x,s,boxW,boxH);s.fs=R.a.size;s.fs2=R.b?R.b.size:0;
  let y=top+(boxH-R.h)/2;
  drawLines(x,R.a,y,pad,boxW,c.ink,c.acc);
  if(R.b){y+=R.a.h+R.a.size*0.35;x.fillStyle=c.acc;x.globalAlpha=.35;x.fillRect(S.align==='left'?pad:W/2-36,y-2,72,3);x.globalAlpha=1;y+=R.a.size*0.35;drawLines(x,R.b,y,pad,boxW,c.soft,c.soft)}
  x.restore();
}
function fitPoint(x,s,w,maxH,maxSz){const F=FONTS[S.font]||FONTS.serif;const tk=s.split(/\s+/).filter(Boolean).map(v=>({t:v}));let L;maxH=maxH||BH-380;for(let sz=maxSz||128;sz>=30;sz-=4){L=lay(x,tk,sz,w,F.h);if(L.h<=maxH&&L.widest<=w)return L}return L}
const HEAD_TOP=40;
function headLay(x,s,w){const F=FONTS[S.font]||FONTS.serif;const tk=s.split(/\s+/).filter(Boolean).map(v=>({t:v}));let L;for(let sz=66;sz>=32;sz-=2){L=lay(x,tk,sz,w,F.h);if(L.lines.length<=2&&L.widest<=w)return L}return L}
function fitTitle(x,s,boxW){const F=FONTS[S.font]||FONTS.serif;for(let sz=118;sz>48;sz-=4){const L=lay(x,s.split(/\s+/).map(w=>({t:w})),sz,boxW,F.h);if(L.lines.length<=3&&L.widest<=boxW)return sz}return 48}
return {THEMES,DARK_T,LIGHT_T,FONTS,PFONT,BW,BH,LH,col,paintBg,tokens,lay,fitBody,drawLines,fitText,drawSlide,fitPoint,headLay,fitTitle,HEAD_TOP,pic,picsReady,listLay,tableLay,blockSize};
};
})(typeof window!=='undefined'?window:globalThis);
