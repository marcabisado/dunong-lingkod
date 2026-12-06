/* Sermon Verse Slides: how a slide is drawn (Dunong Agapay). Made by Dunong (https://dunong.org).
   Shared by Sermon Verse Slides and Awitan Presenter, so a sermon deck looks the same on both.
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
return {THEMES,DARK_T,LIGHT_T,FONTS,PFONT,BW,BH,LH,col,paintBg,tokens,lay,fitBody,drawLines,fitText,drawSlide,fitPoint,headLay,fitTitle,HEAD_TOP};
};
})(typeof window!=='undefined'?window:globalThis);
