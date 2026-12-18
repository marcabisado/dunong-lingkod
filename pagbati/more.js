/* Pagbati Creative extras: icon and sticker libraries, more shapes, backgrounds, effects, fonts and text styles.
   Everything is drawn by this code on the canvas (no outside images), so downloads stay clean.
   Icon data: pagbati/lib (built by tools/pagbati_assets.py). Sources and licenses: pagbati/lib/LICENSES.md */
window.PBX=(function(){'use strict';
const R=window.PBR,LIB=window.PBLIB||{packs:[],labels:{},fonts:[]};
const{alpha,mixHex,hex2rgb,lum}=R;
const BASE=((document.currentScript&&document.currentScript.src)||location.href).replace(/[?#].*$/,'').replace(/[^/]*$/,'');
let sd=1;const seed=s=>{sd=(s|0)||1};const rnd=()=>{sd^=sd<<13;sd^=sd>>>17;sd^=sd<<5;return((sd>>>0)%100000)/100000};
const PI=Math.PI,TAU=PI*2;
const api={onAsset:null};
let pingT=0;function ping(){if(pingT)return;pingT=setTimeout(()=>{pingT=0;api.onAsset&&api.onAsset()},30)}
const hx=c=>/^#[0-9a-f]{6}$/i.test(c||'')?c:(/^#[0-9a-f]{3}$/i.test(c||'')?'#'+c.slice(1).split('').map(v=>v+v).join(''):'#000000');

/* ---------- library files, loaded only when a category is opened ---------- */
const files=new Map();
function getJSON(path){if(!files.has(path))files.set(path,fetch(BASE+'lib/'+path).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()}).catch(e=>{files.delete(path);throw e}));return files.get(path)}
const loadCat=(p,c)=>getJSON(p+'/'+c+'.json');
const loadSearch=p=>getJSON(p+'/_search.json');

/* ---------- icons and stickers ---------- */
const P2=new Map();const path=d=>{let p=P2.get(d);if(!p){p=new Path2D(d);if(P2.size>4000)P2.clear();P2.set(d,p)}return p};
function paintParts(x,lb,col,lw){const parts=lb.d||[];
  if(lb.k==='col'){parts.forEach(p=>{x.save();if(p[3]!=null)x.globalAlpha*=p[3];x.fillStyle=col||p[0];x.fill(path(p[1]),p[2]?'evenodd':'nonzero');x.restore()});return}
  x.fillStyle=col;x.strokeStyle=col;x.lineCap='round';x.lineJoin='round';
  parts.forEach(p=>{if(p[0]===0){x.lineWidth=(p[2]||(lb.vb>100?16:2))*(lw||1);x.stroke(path(p[1]))}else x.fill(path(p[1]),p[0]===2?'evenodd':'nonzero')})}
const OFF=new Map();
function icon(x,L){const lb=L.lib;if(!lb||!lb.d)return;const vb=lb.vb||24,w=L.w,h=L.h,col=L.col||'#1d1a16';
  if(L.fl)x.scale(-1,1);
  if(!L.iol&&!L.ish){x.save();if(L.glow){x.shadowColor=L.glow;x.shadowBlur=Math.min(w,h)*.12}x.scale(w/vb,h/vb);x.translate(-vb/2,-vb/2);paintParts(x,lb,lb.k==='col'?null:col,L.lw);x.restore();return}
  /* outline and shadow: draw once into a small canvas, then outline that shape */
  const t=x.getTransform();const sc=Math.max(.2,Math.hypot(t.a,t.b));const pw=Math.max(8,Math.min(1400,Math.round(w*sc))),ph=Math.max(8,Math.min(1400,Math.round(h*sc)));
  const ow=L.iol?Math.max(1,Math.round(Math.min(pw,ph)*L.iol)):0,pad=ow+2;
  const key=[L.id,lb.n,pw,ph,col,L.lw||1,ow,L.ioc||''].join('|');let oc=OFF.get(key);
  if(!oc){oc=document.createElement('canvas');oc.width=pw+pad*2;oc.height=ph+pad*2;const o=oc.getContext('2d');
    const one=document.createElement('canvas');one.width=pw;one.height=ph;const g=one.getContext('2d');g.scale(pw/vb,ph/vb);paintParts(g,lb,lb.k==='col'?null:col,L.lw);
    if(ow){const sil=document.createElement('canvas');sil.width=pw;sil.height=ph;const s=sil.getContext('2d');s.drawImage(one,0,0);s.globalCompositeOperation='source-in';s.fillStyle=L.ioc||'#ffffff';s.fillRect(0,0,pw,ph);
      const n=Math.max(16,Math.min(48,ow*3));for(let i=0;i<n;i++){const a=i/n*TAU;o.drawImage(sil,pad+Math.cos(a)*ow,pad+Math.sin(a)*ow)}
      for(let r=ow-1;r>0;r-=Math.max(1,ow/3))for(let i=0;i<12;i++){const a=i/12*TAU;o.drawImage(sil,pad+Math.cos(a)*r,pad+Math.sin(a)*r)}}
    o.drawImage(one,pad,pad);if(OFF.size>80)OFF.clear();OFF.set(key,oc)}
  x.save();x.scale(1/sc,1/sc);
  if(L.ish){x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=Math.min(pw,ph)*.08;x.shadowOffsetY=Math.min(pw,ph)*.04}
  else if(L.glow){x.shadowColor=L.glow;x.shadowBlur=Math.min(pw,ph)*.12}
  x.drawImage(oc,-oc.width/2,-oc.height/2);x.restore()}
function iconSVG(lb,size){const vb=lb.vb||24;let s='<svg viewBox="0 0 '+vb+' '+vb+'" width="'+(size||28)+'" height="'+(size||28)+'" aria-hidden="true">';
  (lb.d||[]).forEach(p=>{if(lb.k==='col')s+='<path fill="'+p[0]+'"'+(p[2]?' fill-rule="evenodd"':'')+(p[3]!=null?' opacity="'+p[3]+'"':'')+' d="'+p[1]+'"/>';
    else if(p[0]===0)s+='<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="'+(p[2]||(vb>100?16:2))+'" d="'+p[1]+'"/>';
    else s+='<path fill="currentColor"'+(p[0]===2?' fill-rule="evenodd"':'')+' d="'+p[1]+'"/>'});return s+'</svg>'}

/* ---------- fonts: the bundled ones load only when used ---------- */
const FMAP={};(LIB.fonts||[]).forEach(f=>{FMAP[f[0]]={cat:f[1],w:f[2]}});
const fdone=new Set(),fwait=new Map();
function font(f){if(!f||fdone.has(f))return null;if(fwait.has(f))return fwait.get(f);const e=FMAP[f];if(!e||e.w==='g'||typeof FontFace==='undefined'){fdone.add(f);return null}
  const id=f.toLowerCase().replace(/ /g,'-');
  const p=Promise.all(e.w.map(w=>{const ff=new FontFace(f,'url('+BASE+'fonts/'+id+'-'+w+'.woff2) format("woff2")',{weight:String(w),display:'swap'});document.fonts.add(ff);return ff.load()}))
    .then(()=>{fdone.add(f);fwait.delete(f);ping()},()=>{fdone.add(f);fwait.delete(f)});
  fwait.set(f,p);return p}
const fontWeights=f=>{const e=FMAP[f];return e&&e.w!=='g'?e.w:[400,700]};
function ready(state){const fs=new Set();try{(JSON.stringify(state||{}).match(/"font":"[^"]+"/g)||[]).forEach(m=>fs.add(m.slice(8,-1)))}catch(e){}
  return Promise.all(Array.from(fs).map(font).filter(Boolean)).then(()=>document.fonts&&document.fonts.ready).catch(()=>{})}

/* ---------- shapes ---------- */
function poly(pts){const p=new Path2D();pts.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));p.closePath();return p}
function starP(n,r1,r2,w,h,rot){const pts=[];for(let i=0;i<n*2;i++){const r=i%2?r2:r1,a=(rot==null?-PI/2:rot)+i*PI/n;pts.push([Math.cos(a)*r*w/2,Math.sin(a)*r*h/2])}return poly(pts)}
function ngon(n,w,h,rot){const pts=[];for(let i=0;i<n;i++){const a=(rot==null?-PI/2:rot)+i*TAU/n;pts.push([Math.cos(a)*w/2,Math.sin(a)*h/2])}return poly(pts)}
function ell(p,cx,cy,rx,ry){p.moveTo(cx+rx,cy);p.ellipse(cx,cy,rx,ry,0,0,TAU)}
function rr(p,x0,y0,w,h,r){r=Math.min(r,w/2,h/2);p.moveTo(x0+r,y0);p.arcTo(x0+w,y0,x0+w,y0+h,r);p.arcTo(x0+w,y0+h,x0,y0+h,r);p.arcTo(x0,y0+h,x0,y0,r);p.arcTo(x0,y0,x0+w,y0,r);p.closePath()}
function scallopRing(p,cx,cy,rx,ry,n,b){for(let i=0;i<=n;i++){const a=i/n*TAU,a2=(i+.5)/n*TAU;const px=cx+Math.cos(a)*rx,py=cy+Math.sin(a)*ry;if(!i)p.moveTo(px,py);else{const qa=(i-.5)/n*TAU,qx=cx+Math.cos(qa)*rx*(1+b*2),qy=cy+Math.sin(qa)*ry*(1+b*2);p.quadraticCurveTo(qx,qy,px,py)}}p.closePath()}
function cloudP(w,h){const p=new Path2D();const c=[[-.28,.12,.22],[-.05,-.08,.3],[.24,.06,.24],[.38,.2,.13],[-.42,.24,.1]];c.forEach(([cx,cy,r])=>ell(p,cx*w,cy*h,r*w,r*h*1.25));rr(p,-.42*w,.1*h,.84*w,.28*h,.14*h);return p}
const SHP={
 /* basic */
 tri:(w,h)=>poly([[0,-h/2],[w/2,h/2],[-w/2,h/2]]),rtri:(w,h)=>poly([[-w/2,-h/2],[w/2,h/2],[-w/2,h/2]]),diamond:(w,h)=>poly([[0,-h/2],[w/2,0],[0,h/2],[-w/2,0]]),
 pent:(w,h)=>ngon(5,w,h),oct:(w,h)=>ngon(8,w,h,PI/8),star5:(w,h)=>starP(5,1,.42,w,h),star6:(w,h)=>starP(6,1,.55,w,h),sparkle:(w,h)=>{const p=new Path2D();p.moveTo(0,-h/2);[[1,0],[0,1],[-1,0],[0,-1]].forEach(([a,b],i)=>{const pv=[[0,-1],[1,0],[0,1],[-1,0]][i];p.quadraticCurveTo((pv[0]+a)*w*.06,(pv[1]+b)*h*.06,a*w/2,b*h/2)});p.closePath();return p},
 plus:(w,h)=>{const a=w*.17,b=h*.17;return poly([[-a,-h/2],[a,-h/2],[a,-b],[w/2,-b],[w/2,b],[a,b],[a,h/2],[-a,h/2],[-a,b],[-w/2,b],[-w/2,-b],[-a,-b]])},
 ring:(w,h)=>{const p=new Path2D();ell(p,0,0,w/2,h/2);ell(p,0,0,w*.3,h*.3);p._ev=1;return p},half:(w,h)=>{const p=new Path2D();p.moveTo(-w/2,h/2);p.ellipse(0,h/2,w/2,h,0,PI,0);p.closePath();return p},
 pill:(w,h)=>{const p=new Path2D();rr(p,-w/2,-h/2,w,h,Math.min(w,h)/2);return p},para:(w,h)=>poly([[-w/2+w*.2,-h/2],[w/2,-h/2],[w/2-w*.2,h/2],[-w/2,h/2]]),trap:(w,h)=>poly([[-w*.3,-h/2],[w*.3,-h/2],[w/2,h/2],[-w/2,h/2]]),
 arrow:(w,h)=>poly([[-w/2,-h*.18],[w*.12,-h*.18],[w*.12,-h/2],[w/2,0],[w*.12,h/2],[w*.12,h*.18],[-w/2,h*.18]]),chev:(w,h)=>poly([[-w/2,-h/2],[w*.1,-h/2],[w/2,0],[w*.1,h/2],[-w/2,h/2],[-w*.1,0]]),
 moon:(w,h)=>{const q=new Path2D();const a=Math.atan2(.846,.5333),b=Math.atan2(.846,.0833);q.arc(0,0,1,-a,a,true);q.arc(.45,0,.85,b,-b,false);q.closePath();const p=new Path2D();p.addPath(q,new DOMMatrix().scale(w/2,h/2));return p},
 drop:(w,h)=>{const p=new Path2D();const r=Math.min(w/2,h*.36),cy=h/2-r;p.moveTo(0,-h/2);p.bezierCurveTo(r*.25,-h*.25,r,cy-r*.5,r,cy);p.arc(0,cy,r,0,PI);p.bezierCurveTo(-r,cy-r*.5,-r*.25,-h*.25,0,-h/2);p.closePath();return p},
 cloud:cloudP,flower:(w,h)=>{const p=new Path2D();for(let i=0;i<6;i++){const a=i*PI/3;ell(p,Math.cos(a)*w*.25,Math.sin(a)*h*.25,w*.22,h*.22)}ell(p,0,0,w*.22,h*.22);return p},
 squircle:(w,h)=>{const p=new Path2D();const n=48;for(let i=0;i<=n;i++){const a=i/n*TAU,c=Math.cos(a),s=Math.sin(a);const px=Math.sign(c)*Math.pow(Math.abs(c),.5)*w/2,py=Math.sign(s)*Math.pow(Math.abs(s),.5)*h/2;i?p.lineTo(px,py):p.moveTo(px,py)}p.closePath();return p},
 /* badges and labels */
 seal:(w,h)=>starP(24,1,.88,w,h),scallop:(w,h)=>{const p=new Path2D();scallopRing(p,0,0,w*.44,h*.44,16,.14);return p},
 rosette:(w,h)=>{const p=starP(18,.62,.54,w,h*.8,-PI/2);const q=new Path2D();q.addPath(p,new DOMMatrix().translate(0,-h*.1));q.addPath(poly([[-w*.22,h*.1],[-w*.02,h*.1],[-w*.08,h/2],[-w*.17,h*.38],[-w*.3,h*.44]]));q.addPath(poly([[w*.22,h*.1],[w*.02,h*.1],[w*.08,h/2],[w*.17,h*.38],[w*.3,h*.44]]));return q},
 tag:(w,h)=>{const p=poly([[-w/2+h*.38,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2+h*.38,h/2],[-w/2,0]]);ell(p,-w/2+h*.38,0,h*.09,h*.09);p._ev=1;return p},
 ticket:(w,h)=>{const p=new Path2D();const r=h*.16;p.moveTo(-w/2,-h/2);p.lineTo(w/2,-h/2);p.lineTo(w/2,-r);p.arc(w/2,0,r,-PI/2,PI/2,true);p.lineTo(w/2,h/2);p.lineTo(-w/2,h/2);p.lineTo(-w/2,r);p.arc(-w/2,0,r,PI/2,-PI/2,true);p.closePath();return p},
 ribbon:(w,h)=>{const p=new Path2D();const e=w*.14,f=h*.3;p.addPath(poly([[-w/2,-h*.2],[-w/2+e*1.4,-h*.2],[-w/2+e*1.4,h/2],[-w/2,h/2],[-w/2+e*.6,h*.15]]));p.addPath(poly([[w/2,-h*.2],[w/2-e*1.4,-h*.2],[w/2-e*1.4,h/2],[w/2,h/2],[w/2-e*.6,h*.15]]));
   p.addPath(poly([[-w/2+e,-h/2],[w/2-e,-h/2],[w/2-e,h/2-f],[-w/2+e,h/2-f]]));return p},
 stamp:(w,h)=>{const p=new Path2D();const n=Math.max(6,Math.round(w/(Math.min(w,h)*.09))),m=Math.max(4,Math.round(h/(Math.min(w,h)*.09)));const r=Math.min(w/n,h/m)*.28;p.moveTo(-w/2,-h/2);
   for(let i=0;i<n;i++){const cx=-w/2+(i+.5)*w/n;p.lineTo(cx-r,-h/2);p.arc(cx,-h/2,r,PI,0,true)}p.lineTo(w/2,-h/2);for(let i=0;i<m;i++){const cy=-h/2+(i+.5)*h/m;p.lineTo(w/2,cy-r);p.arc(w/2,cy,r,-PI/2,PI/2,true)}p.lineTo(w/2,h/2);
   for(let i=n-1;i>=0;i--){const cx=-w/2+(i+.5)*w/n;p.lineTo(cx+r,h/2);p.arc(cx,h/2,r,0,PI,true)}p.lineTo(-w/2,h/2);for(let i=m-1;i>=0;i--){const cy=-h/2+(i+.5)*h/m;p.lineTo(-w/2,cy+r);p.arc(-w/2,cy,r,PI/2,-PI/2,true)}p.closePath();return p},
 shield:(w,h)=>{const p=new Path2D();p.moveTo(0,-h/2);p.quadraticCurveTo(w*.25,-h*.38,w/2,-h*.4);p.lineTo(w/2,-h*.05);p.bezierCurveTo(w/2,h*.25,w*.2,h*.4,0,h/2);p.bezierCurveTo(-w*.2,h*.4,-w/2,h*.25,-w/2,-h*.05);p.lineTo(-w/2,-h*.4);p.quadraticCurveTo(-w*.25,-h*.38,0,-h/2);p.closePath();return p},
 pennant:(w,h)=>poly([[-w/2,-h/2],[w/2,0],[-w/2,h/2]]),flag:(w,h)=>poly([[-w/2,-h/2],[w/2,-h/2],[w/2-w*.12,0],[w/2,h/2],[-w/2,h/2]]),
 label:(w,h)=>{const p=new Path2D();rr(p,-w/2,-h/2,w,h,h*.5);return p},circle2:(w,h)=>{const p=new Path2D();ell(p,0,0,w/2,h/2);ell(p,0,0,w*.42,h*.42);ell(p,0,0,w*.4,h*.4);p._ev=1;return p},
 /* speech bubbles */
 bub:(w,h)=>{const p=new Path2D();const r=Math.min(w,h)*.18,bh=h*.78;rr(p,-w/2,-h/2,w,bh,r);const q=new Path2D();q.addPath(p);q.addPath(poly([[-w*.22,-h/2+bh-2],[-w*.02,-h/2+bh-2],[-w*.3,h/2]]));return q},
 bubO:(w,h)=>{const p=new Path2D();ell(p,0,-h*.08,w/2,h*.4);p.addPath(poly([[-w*.18,h*.22],[w*.02,h*.28],[-w*.32,h/2]]));return p},
 think:(w,h)=>{const p=new Path2D();const c=[[-.25,-.12,.2],[0,-.24,.24],[.25,-.12,.2],[.15,.08,.2],[-.15,.08,.2]];c.forEach(([cx,cy,r])=>ell(p,cx*w,cy*h,r*w,r*h));ell(p,0,-.08*h,.3*w,.22*h);ell(p,-.28*w,.32*h,.06*w,.06*h);ell(p,-.38*w,.44*h,.035*w,.035*h);return p},
 shout:(w,h)=>{const pts=[];const n=12;for(let i=0;i<n*2;i++){const r=i%2?.72:1,a=-PI/2+i*PI/n;pts.push([Math.cos(a)*r*w/2,Math.sin(a)*r*h/2*.86-h*.05])}pts.splice(13,0,[-w*.18,h/2]);return poly(pts)},
 /* frames (drawn as lines) */
 fRect:{ln:1,f:(w,h,s)=>{const p=new Path2D();p.rect(-w/2+s/2,-h/2+s/2,w-s,h-s);return p}},fRound:{ln:1,f:(w,h,s)=>{const p=new Path2D();rr(p,-w/2+s/2,-h/2+s/2,w-s,h-s,Math.min(w,h)*.12);return p}},
 fCircle:{ln:1,f:(w,h,s)=>{const p=new Path2D();ell(p,0,0,w/2-s/2,h/2-s/2);return p}},fArch:{ln:1,f:(w,h,s)=>{const p=new Path2D();const a=w/2-s/2,b=h/2-s/2;p.moveTo(-a,b);p.lineTo(-a,-b+a);p.ellipse(0,-b+a,a,Math.min(a,b),0,PI,0);p.lineTo(a,b);p.closePath();return p}},
 fDouble:{ln:1,f:(w,h,s)=>{const p=new Path2D();p.rect(-w/2+s/2,-h/2+s/2,w-s,h-s);const g=s*2.6;p.rect(-w/2+g,-h/2+g,w-g*2,h-g*2);return p}},
 fDash:{ln:1,dash:[2.4,1.6],f:(w,h,s)=>{const p=new Path2D();rr(p,-w/2+s/2,-h/2+s/2,w-s,h-s,Math.min(w,h)*.06);return p}},fDots:{ln:1,dash:[.01,2.2],f:(w,h,s)=>{const p=new Path2D();rr(p,-w/2+s/2,-h/2+s/2,w-s,h-s,Math.min(w,h)*.06);return p}},
 fCorner:{ln:1,f:(w,h,s)=>{const p=new Path2D();const c=Math.min(w,h)*.22,a=w/2-s/2,b=h/2-s/2;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([i,j])=>{p.moveTo(i*a,j*(b-c));p.lineTo(i*a,j*b);p.lineTo(i*(a-c),j*b)});return p}},
 fDeco:{ln:1,f:(w,h,s)=>{const p=new Path2D();const c=Math.min(w,h)*.12,a=w/2-s/2,b=h/2-s/2;p.moveTo(-a+c,-b);p.lineTo(a-c,-b);p.lineTo(a,-b+c);p.lineTo(a,b-c);p.lineTo(a-c,b);p.lineTo(-a+c,b);p.lineTo(-a,b-c);p.lineTo(-a,-b+c);p.closePath();
   const g=s*3;p.moveTo(-a+c+g,-b+g);p.lineTo(a-c-g,-b+g);p.lineTo(a-g,-b+c+g);p.lineTo(a-g,b-c-g);p.lineTo(a-c-g,b-g);p.lineTo(-a+c+g,b-g);p.lineTo(-a+g,b-c-g);p.lineTo(-a+g,-b+c+g);p.closePath();return p}},
 fScallop:{ln:1,f:(w,h,s)=>{const p=new Path2D();const n=Math.max(6,Math.round(w/(Math.min(w,h)*.1))),m=Math.max(4,Math.round(h/(Math.min(w,h)*.1)));const a=w/2-s,b=h/2-s,r1=a*2/n/2,r2=b*2/m/2;
   p.moveTo(-a,-b);for(let i=0;i<n;i++)p.arc(-a+r1+i*r1*2,-b,r1,PI,0);for(let i=0;i<m;i++)p.arc(a,-b+r2+i*r2*2,r2,-PI/2,PI/2);for(let i=0;i<n;i++)p.arc(a-r1-i*r1*2,b,r1,0,PI);for(let i=0;i<m;i++)p.arc(-a,b-r2-i*r2*2,r2,PI/2,PI*1.5);return p}},
 fPola:{f:(w,h)=>{const p=new Path2D();p.rect(-w/2,-h/2,w,h);const b=Math.min(w,h)*.06;p.rect(-w/2+b,-h/2+b,w-b*2,h-b-Math.min(w,h)*.22);p._ev=1;return p}},
 fFilm:{f:(w,h)=>{const p=new Path2D();p.rect(-w/2,-h/2,w,h);const b=h*.16;p.rect(-w/2+w*.03,-h/2+b,w*.94,h-b*2);const n=Math.max(6,Math.round(w/(b*1.1)));for(let i=0;i<n;i++){const cx=-w/2+(i+.5)*w/n;rr(p,cx-b*.22,-h/2+b*.3,b*.44,b*.4,b*.08);rr(p,cx-b*.22,h/2-b*.7,b*.44,b*.4,b*.08)}p._ev=1;return p}},
 /* lines and dividers */
 dash:{ln:1,dash:[3,2],f:(w,h)=>{const p=new Path2D();p.moveTo(-w/2,0);p.lineTo(w/2,0);return p}},dots:{ln:1,dash:[.01,2.2],f:(w,h)=>{const p=new Path2D();p.moveTo(-w/2,0);p.lineTo(w/2,0);return p}},
 dline:{ln:1,f:(w,h,s)=>{const p=new Path2D();p.moveTo(-w/2,-s*1.3);p.lineTo(w/2,-s*1.3);p.moveTo(-w/2,s*1.3);p.lineTo(w/2,s*1.3);return p}},
 zig:{ln:1,f:(w,h)=>{const p=new Path2D();const n=Math.max(4,Math.round(w/(h*1.2)));p.moveTo(-w/2,0);for(let i=0;i<n;i++)p.lineTo(-w/2+(i+.5)*w/n,(i%2?1:-1)*h*.35),p.lineTo(-w/2+(i+1)*w/n,0);return p}},
 squig:{ln:1,f:(w,h)=>{const p=new Path2D();const n=Math.max(3,Math.round(w/(h*1.5)));p.moveTo(-w/2,0);for(let i=0;i<n;i++){const a=-w/2+i*w/n;p.bezierCurveTo(a+w/n*.3,-h*.42,a+w/n*.7,h*.42,a+w/n,0)}return p}},
 loops:{ln:1,f:(w,h)=>{const p=new Path2D();const n=Math.max(3,Math.round(w/(h*1.2)));const st=w/n;p.moveTo(-w/2,h*.1);for(let i=0;i<n;i++){const a=-w/2+i*st;p.bezierCurveTo(a+st*.9,h*.25,a+st*1.05,-h*.42,a+st*.55,-h*.4);p.bezierCurveTo(a+st*.15,-h*.38,a+st*.3,h*.2,a+st,h*.1)}return p}},
 divD:{ln:1,f:(w,h,s)=>{const p=new Path2D();const d=h*.32;p.moveTo(-w/2,0);p.lineTo(-d*1.8,0);p.moveTo(d*1.8,0);p.lineTo(w/2,0);p.moveTo(0,-d);p.lineTo(d,0);p.lineTo(0,d);p.lineTo(-d,0);p.closePath();return p},fill:1},
 divH:{ln:1,f:(w,h)=>{const p=new Path2D();const d=h*.4;p.moveTo(-w/2,0);p.lineTo(-d*1.6,0);p.moveTo(d*1.6,0);p.lineTo(w/2,0);p.moveTo(0,d*.9);p.bezierCurveTo(-d*1.6,-d*.1,-d*.6,-d*1.2,0,-d*.35);p.bezierCurveTo(d*.6,-d*1.2,d*1.6,-d*.1,0,d*.9);return p},fill:1},
 divF:{ln:1,f:(w,h)=>{const p=new Path2D();const d=h*.45;p.moveTo(-w/2,0);p.bezierCurveTo(-w*.3,0,-w*.18,-d,-w*.08,-d*.4);p.bezierCurveTo(-w*.03,0,-w*.06,d*.6,-w*.12,d*.3);p.moveTo(w/2,0);p.bezierCurveTo(w*.3,0,w*.18,-d,w*.08,-d*.4);p.bezierCurveTo(w*.03,0,w*.06,d*.6,w*.12,d*.3);ell(p,0,0,d*.22,d*.22);return p}},
 divS:{ln:1,f:(w,h)=>{const p=new Path2D();const d=h*.45;p.moveTo(-w/2,0);p.lineTo(-d*1.6,0);p.moveTo(d*1.6,0);p.lineTo(w/2,0);p.addPath(starP(5,1,.42,d*2,d*2));return p},fill:1},
 arrowL:{ln:1,f:(w,h)=>{const p=new Path2D();const d=h*.4;p.moveTo(-w/2,0);p.quadraticCurveTo(0,-h*.35,w/2-d*.2,0);p.moveTo(w/2-d*1.3,-d*.7);p.lineTo(w/2,0);p.lineTo(w/2-d*1.4,d*.5);return p}},
 /* decor (filled clusters) */
 balloon:{multi:1},gift:{multi:1},curl:{multi:1},cake:{multi:1},dotspray:{multi:1},confetti:{multi:1},sparks:{multi:1},bunting:{multi:1},lights:{multi:1},parol:{multi:1},laurel:{multi:1},rays:{multi:1},dotgrid:{multi:1},halftone:{multi:1},swash:{multi:1},hearts:{multi:1},balloons:{multi:1},
};
const SHAPE_CATS=[['basic',['round','rect','circle','squircle','pill','tri','rtri','diamond','pent','hex','oct','star','star5','star6','sparkle','burst','heart','plus','ring','half','arch','para','trap','arrow','chev','moon','drop','cloud','flower','blob']],
 ['badge',['seal','scallop','rosette','circle2','tag','ticket','label','ribbon','banner','stamp','shield','pennant','flag','note','tape','barcode']],
 ['bubble',['bub','bubO','think','shout']],
 ['frame',['fRect','fRound','fCircle','fArch','fDouble','fDash','fDots','fCorner','fDeco','fScallop','fPola','fFilm']],
 ['line',['line','dline','dash','dots','wave','squig','zig','loops','divD','divH','divS','divF','arrowL']],
 ['decor',['balloon','gift','curl','cake','dotspray','confetti','sparks','hearts','balloons','bunting','lights','parol','laurel','rays','dotgrid','halftone','swash','scrim']]];
const OLD_FILL={rect:1,round:1,circle:1,arch:1,heart:1,blob:1,star:1,hex:1};
function palette(c,c2){return[c,c2||mixHex(c,'#ffffff',.5),mixHex(c,'#000000',.25),mixHex(c2||c,'#ffffff',.25)]}
function decor(x,k,w,h,L){const c=hx(L.fill),c2=L.fill2?hx(L.fill2):null,P=palette(c,c2);seed(31+k.length);const m=Math.min(w,h);
  if(k==='confetti'){const cols=c2?[c,c2,mixHex(c,'#fff',.4),mixHex(c2,'#fff',.4)]:['#ff5d8f','#ffd23f','#3bceac','#5e60ce',c];for(let i=0;i<46;i++){x.save();const a=rnd()*TAU,r=Math.sqrt(rnd());x.translate(Math.cos(a)*r*w/2,Math.sin(a)*r*h/2);x.rotate(rnd()*TAU);x.fillStyle=cols[i%cols.length];const s=m*(.03+rnd()*.035);
      if(i%3===0){x.beginPath();x.arc(0,0,s*.45,0,TAU);x.fill()}else if(i%3===1)x.fillRect(-s,-s*.3,s*2,s*.6);else{x.beginPath();x.moveTo(-s*.7,0);x.quadraticCurveTo(0,-s,s*.7,0);x.lineWidth=s*.35;x.strokeStyle=x.fillStyle;x.stroke()}x.restore()}}
  else if(k==='balloon'){/* one shiny balloon on a curly string */const rx=w*.46,ry=h*.36,cy=-h/2+ry;const g=x.createRadialGradient(-rx*.35,cy-ry*.4,m*.02,0,cy,ry*1.15);g.addColorStop(0,mixHex(c,'#ffffff',.65));g.addColorStop(.45,c);g.addColorStop(1,mixHex(c,'#000000',.35));
    x.strokeStyle=c2||mixHex(c,'#000',.3);x.lineWidth=Math.max(1,m*.012);x.beginPath();x.moveTo(0,cy+ry*1.08);x.bezierCurveTo(w*.18,cy+ry+h*.12,-w*.18,cy+ry+h*.2,w*.04,h/2);x.stroke();
    x.fillStyle=mixHex(c,'#000',.15);x.beginPath();x.moveTo(0,cy+ry*.96);x.lineTo(-rx*.13,cy+ry*1.12);x.lineTo(rx*.13,cy+ry*1.12);x.closePath();x.fill();
    x.fillStyle=g;x.beginPath();x.moveTo(0,cy+ry);x.bezierCurveTo(rx*.7,cy+ry,rx*1.05,cy+ry*.2,rx,cy-ry*.2);x.bezierCurveTo(rx*.95,cy-ry*.85,rx*.5,cy-ry,0,cy-ry);x.bezierCurveTo(-rx*.5,cy-ry,-rx*.95,cy-ry*.85,-rx,cy-ry*.2);x.bezierCurveTo(-rx*1.05,cy+ry*.2,-rx*.7,cy+ry,0,cy+ry);x.fill();
    x.fillStyle='rgba(255,255,255,.55)';x.beginPath();x.ellipse(-rx*.42,cy-ry*.38,rx*.13,ry*.24,-.45,0,TAU);x.fill()}
  else if(k==='gift'){/* a wrapped gift with a bow */const bw=w*.86,bh=h*.52,by=h/2-bh,lh=h*.13,rb=w*.13,dk=mixHex(c,'#000',.22),rc=c2||'#ffd23f';
    x.fillStyle=c;x.fillRect(-bw/2,by,bw,bh);x.fillStyle=dk;x.fillRect(-bw/2,by,bw,bh*.12);x.fillStyle=mixHex(c,'#ffffff',.12);x.fillRect(-w/2,by-lh,w,lh);
    x.fillStyle=rc;x.fillRect(-rb/2,by-lh,rb,bh+lh);x.fillRect(-w/2,by-lh*.62,w,lh*.36);
    const loop=(sg)=>{x.beginPath();x.moveTo(0,by-lh);x.bezierCurveTo(sg*w*.42,by-lh-h*.34,sg*w*.5,by-lh-h*.02,0,by-lh);x.fill()};x.fillStyle=rc;loop(-1);loop(1);x.fillStyle=mixHex(rc,'#000',.2);x.beginPath();x.ellipse(0,by-lh,w*.07,h*.045,0,0,TAU);x.fill()}
  else if(k==='curl'){/* a curled party streamer that twists as it falls */const turns=3.2,n=90,amp=w*.32,base=Math.max(2,w*.16);const pts=[];for(let i=0;i<=n;i++){const t=i/n,a=t*turns*TAU;pts.push([Math.sin(a)*amp*(1-t*.25),-h/2+t*h,Math.cos(a)])}
    for(let i=0;i<n;i++){const[p0,p1]=[pts[i],pts[i+1]];const th=base*(.25+.75*Math.abs(p0[2]))/2;x.fillStyle=p0[2]>0?c:(c2||mixHex(c,'#000',.28));x.beginPath();x.moveTo(p0[0]-th*.35,p0[1]-th);x.lineTo(p1[0]-th*.35,p1[1]-th);x.lineTo(p1[0]+th*.35,p1[1]+th);x.lineTo(p0[0]+th*.35,p0[1]+th);x.closePath();x.fill()}}
  else if(k==='cake'){/* a hand-drawn line cake with a candle */const lw=Math.max(1.5,m*.022);x.strokeStyle=c;x.lineWidth=lw;x.lineCap='round';x.lineJoin='round';
    const t1w=w*.84,t1h=h*.26,t1y=h/2-h*.06-t1h,t2w=w*.58,t2h=h*.22,t2y=t1y-t2h;
    x.beginPath();x.ellipse(0,h/2-h*.05,w*.48,h*.045,0,0,TAU);x.stroke();
    x.beginPath();x.rect(-t1w/2,t1y,t1w,t1h);x.stroke();x.beginPath();x.rect(-t2w/2,t2y,t2w,t2h);x.stroke();
    const drip=(cw,y)=>{x.beginPath();x.moveTo(-cw/2,y);const k2=6;for(let i=0;i<k2;i++){const a=-cw/2+i*cw/k2;x.quadraticCurveTo(a+cw/k2*.25,y+h*(i%2?.05:.09),a+cw/k2*.5,y+h*.02);x.quadraticCurveTo(a+cw/k2*.75,y+h*.06,a+cw/k2,y)}x.stroke()};drip(t1w,t1y+t1h*.18);drip(t2w,t2y+t2h*.2);
    for(let i=0;i<5;i++){x.beginPath();x.arc(-t1w*.36+i*t1w*.18,t1y+t1h*.68,lw*.9,0,TAU);x.stroke()}
    const cw=w*.07,chh=h*.2,cy=t2y-chh;x.beginPath();x.rect(-cw/2,cy,cw,chh);x.stroke();x.beginPath();x.moveTo(-cw/2,cy+chh*.3);x.lineTo(cw/2,cy+chh*.1);x.moveTo(-cw/2,cy+chh*.7);x.lineTo(cw/2,cy+chh*.5);x.stroke();
    if(c2){x.fillStyle=c2;x.beginPath();x.moveTo(0,cy-h*.02);x.bezierCurveTo(w*.06,cy-h*.06,w*.02,cy-h*.12,0,-h/2);x.bezierCurveTo(-w*.02,cy-h*.12,-w*.06,cy-h*.06,0,cy-h*.02);x.fill()}
    x.beginPath();x.moveTo(0,cy-h*.02);x.bezierCurveTo(w*.06,cy-h*.06,w*.02,cy-h*.12,0,-h/2);x.bezierCurveTo(-w*.02,cy-h*.12,-w*.06,cy-h*.06,0,cy-h*.02);x.stroke()}
  else if(k==='dotspray'){/* a spray of round dots in many sizes */seed(41);for(let i=0;i<70;i++){const a=rnd()*TAU,r=Math.pow(rnd(),.7);const px=Math.cos(a)*r*w/2,py=Math.sin(a)*r*h/2;x.fillStyle=c2&&i%3===0?c2:c;x.globalAlpha=.55+rnd()*.45;x.beginPath();x.arc(px,py,m*(.006+rnd()*rnd()*.03),0,TAU);x.fill()}x.globalAlpha=1}
  else if(k==='sparks'){[[0,0,.42],[-.32,-.28,.18],[.34,-.3,.14],[.3,.32,.2],[-.28,.3,.12]].forEach(([fx,fy,r],i)=>{x.fillStyle=i%2&&c2?c2:c;x.save();x.translate(fx*w,fy*h);x.fill(SHP.sparkle(m*r*2,m*r*2.4));x.restore()})}
  else if(k==='hearts'){[[0,0,.38],[-.3,-.25,.2],[.32,-.28,.16],[.3,.3,.22],[-.3,.3,.14]].forEach(([fx,fy,r],i)=>{x.save();x.translate(fx*w,fy*h);x.rotate((rnd()-.5)*.6);x.fillStyle=P[i%P.length];const s=m*r*2;x.scale(s/24,s/24);x.translate(-12,-12);x.fill(R.ICON.heart.p());x.restore()})}
  else if(k==='balloons'){[[-.22,-.1,.2],[.2,-.16,.22],[0,.02,.24]].forEach(([fx,fy,r],i)=>{const cx=fx*w,cy=fy*h-h*.1,rx=w*r*.8,ry=h*r;x.strokeStyle=mixHex(c,'#000',.35);x.lineWidth=m*.008;x.beginPath();x.moveTo(cx,cy+ry);x.quadraticCurveTo(cx+rx*.3,cy+ry+h*.2,0,h/2);x.stroke();
      x.fillStyle=P[i];x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,TAU);x.fill();x.beginPath();x.moveTo(cx,cy+ry*.95);x.lineTo(cx-rx*.15,cy+ry*1.12);x.lineTo(cx+rx*.15,cy+ry*1.12);x.fill();x.fillStyle='rgba(255,255,255,.45)';x.beginPath();x.ellipse(cx-rx*.35,cy-ry*.35,rx*.18,ry*.28,-.5,0,TAU);x.fill()})}
  else if(k==='bunting'){const n=Math.max(4,Math.round(w/(h*.9)));x.strokeStyle=mixHex(c,'#000',.4);x.lineWidth=Math.max(1,h*.035);x.beginPath();x.moveTo(-w/2,-h*.42);x.quadraticCurveTo(0,-h*.12,w/2,-h*.42);x.stroke();
    for(let i=0;i<n;i++){const t0=(i+.1)/n,t1=(i+.9)/n;const q=t=>{const X=-w/2+t*w,Y=-h*.42+(1-Math.pow(2*t-1,2))*h*.15;return[X,Y]};const a=q(t0),b=q(t1),mx=(a[0]+b[0])/2;x.fillStyle=[c,c2||'#ffffff',mixHex(c,'#000',.2),c2?mixHex(c2,'#fff',.4):'#ffd23f'][i%4];x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.lineTo(mx,Math.max(a[1],b[1])+h*.62);x.closePath();x.fill()}}
  else if(k==='lights'){const n=Math.max(5,Math.round(w/(h*.7)));x.strokeStyle='#2b3a2f';x.lineWidth=Math.max(1,h*.03);x.beginPath();x.moveTo(-w/2,-h*.38);for(let i=0;i<n;i++){const a=-w/2+i*w/n;x.quadraticCurveTo(a+w/n/2,-h*.1,a+w/n,-h*.38)}x.stroke();
    const cols=c2?[c,c2]:['#ff4d4d','#ffd23f','#3bceac','#4d8bff','#ff7ad9'];for(let i=0;i<n;i++){const cx=-w/2+(i+.5)*w/n,cy=-h*.2;x.save();x.translate(cx,cy);x.rotate((i%2?-.25:.25));x.shadowColor=cols[i%cols.length];x.shadowBlur=h*.25;x.fillStyle=cols[i%cols.length];x.beginPath();x.ellipse(0,h*.18,h*.12,h*.2,0,0,TAU);x.fill();x.shadowBlur=0;x.fillStyle='#2b3a2f';x.fillRect(-h*.07,-h*.05,h*.14,h*.08);x.restore()}}
  else if(k==='parol'){x.save();x.fillStyle=c;x.fill(starP(5,.62,.28,w,h,-PI/2));x.lineWidth=m*.02;x.strokeStyle=c2||'#ffd23f';x.stroke(starP(5,.62,.28,w,h,-PI/2));x.fillStyle=c2||'#ffd23f';x.beginPath();x.arc(0,0,m*.09,0,TAU);x.fill();
    x.strokeStyle=c;x.lineWidth=m*.018;for(let i=0;i<5;i++){const a=PI/2+(i-2)*.16;x.beginPath();x.moveTo(Math.cos(a)*m*.2,h*.2);x.quadraticCurveTo(Math.cos(a)*m*.25,h*.35,Math.cos(a)*m*.32,h*.48);x.stroke()}x.restore()}
  else if(k==='laurel'){x.fillStyle=c;const leaf=(cx,cy,r,a)=>{x.save();x.translate(cx,cy);x.rotate(a);x.beginPath();x.moveTo(0,0);x.quadraticCurveTo(r*.5,-r*.35,r,0);x.quadraticCurveTo(r*.5,r*.35,0,0);x.fill();x.restore()};
    for(const sgn of[-1,1])for(let i=0;i<9;i++){const a=PI/2+sgn*(.35+i*.27);const cx=Math.cos(a)*w*.38,cy=Math.sin(a)*h*.38;leaf(cx,cy,m*.16,a+sgn*(PI/2)+(sgn>0?0:PI)+sgn*.5)}
    x.strokeStyle=c;x.lineWidth=m*.015;x.beginPath();x.ellipse(0,0,w*.38,h*.38,0,PI/2+.3,PI/2+2.75);x.stroke();x.beginPath();x.ellipse(0,0,w*.38,h*.38,0,PI/2-2.75,PI/2-.3);x.stroke()}
  else if(k==='rays'){x.fillStyle=c;const n=16;for(let i=0;i<n;i++){const a=i/n*TAU;x.beginPath();x.moveTo(Math.cos(a-.05)*m*.14,Math.sin(a-.05)*m*.14);x.lineTo(Math.cos(a)*w/2,Math.sin(a)*h/2);x.lineTo(Math.cos(a+.05)*m*.14,Math.sin(a+.05)*m*.14);x.fill()}}
  else if(k==='dotgrid'){x.fillStyle=c;const n=7;for(let i=0;i<n;i++)for(let j=0;j<n;j++){x.beginPath();x.arc(-w/2+(i+.5)*w/n,-h/2+(j+.5)*h/n,m/n*.18,0,TAU);x.fill()}}
  else if(k==='halftone'){x.fillStyle=c;const n=12;for(let i=0;i<n;i++)for(let j=0;j<n;j++){const px=-w/2+(i+.5)*w/n,py=-h/2+(j+.5)*h/n;const d=Math.hypot(px/(w/2),py/(h/2));if(d>1)continue;x.beginPath();x.arc(px,py,m/n*.48*(1-d*.85),0,TAU);x.fill()}}
  else if(k==='swash'){x.fillStyle=c;x.beginPath();x.moveTo(-w/2,h*.05);x.bezierCurveTo(-w*.3,-h*.4,w*.2,-h*.45,w/2,-h*.2);x.bezierCurveTo(w*.42,-h*.05,w*.45,h*.05,w*.38,h*.12);x.bezierCurveTo(w*.1,-h*.12,-w*.2,0,-w*.44,h*.35);x.bezierCurveTo(-w*.5,h*.3,-w*.52,h*.15,-w/2,h*.05);x.fill();
    seed(9);for(let i=0;i<14;i++){x.globalAlpha=.6;x.beginPath();x.arc(-w/2+rnd()*w,(rnd()-.5)*h*.6,m*.01*(1+rnd()*2),0,TAU);x.fill()}x.globalAlpha=1}}
function shape(x,L){const k=L.k,w=L.w,h=L.h,def=SHP[k];if(!def&&!OLD_FILL[k])return false;
  if(def&&def.multi){decor(x,k,w,h,L);return true}
  const s=L.sw||Math.max(1,Math.min(w,h)*.04);
  const fillSt=()=>{if(L.fill2&&L.fill&&L.fill!=='none'){const a=(L.gang==null?90:L.gang)*PI/180,dx=Math.cos(a)*w/2,dy=Math.sin(a)*h/2;const g=x.createLinearGradient(-dx,-dy,dx,dy);g.addColorStop(0,L.fill);g.addColorStop(1,L.fill2);return g}return L.fill||'#000000'};
  if(L.ssh){x.shadowColor='rgba(0,0,0,.32)';x.shadowBlur=Math.min(w,h)*.08;x.shadowOffsetY=Math.min(w,h)*.035}
  if(def&&def.ln){const p=def.f(w,h,s);x.strokeStyle=fillSt();x.lineWidth=s;x.lineCap='round';x.lineJoin='round';if(def.dash)x.setLineDash(def.dash.map(v=>v*s));x.stroke(p);x.setLineDash([]);if(def.fill){x.fillStyle=fillSt();x.fill(p)}return true}
  let p,ev=false;
  if(def){p=typeof def==='function'?def(w,h,L):def.f(w,h,s);ev=!!p._ev}else{x.beginPath();p=R.framePath(x,k,w,h,L.r)}
  if(L.fill!=='none'){x.fillStyle=fillSt();if(p)x.fill(p,ev?'evenodd':'nonzero');else x.fill()}
  x.shadowColor='transparent';
  if(L.stroke&&L.sw){x.strokeStyle=L.stroke;x.lineWidth=L.sw;x.lineJoin='round';if(p)x.stroke(p);else{x.beginPath();R.framePath(x,k,w,h,L.r);x.stroke()}}
  return true}

/* ---------- backgrounds (drawn over the first color) ---------- */
function tile(W,H,s,fn,stag){for(let j=-1;j*s<H+s;j++)for(let i=-1;i*s<W+s;i++)fn(i*s+(stag&&j%2?s/2:0),j*s,i,j)}
const BGF={
 radial:(x,W,H,b,c1,c2)=>{const g=x.createRadialGradient(W/2,H*.42,0,W/2,H*.42,Math.hypot(W,H)*.6);g.addColorStop(0,c2);g.addColorStop(1,c1);x.fillStyle=g;x.fillRect(0,0,W,H)},
 conic:(x,W,H,b,c1,c2,c3)=>{if(x.createConicGradient){const g=x.createConicGradient((b.ang||0)*PI/180,W/2,H/2);g.addColorStop(0,c1);g.addColorStop(.33,c2);g.addColorStop(.66,c3);g.addColorStop(1,c1);x.fillStyle=g;x.fillRect(0,0,W,H)}else BGF.radial(x,W,H,b,c1,c2)},
 split:(x,W,H,b,c1,c2)=>{x.fillStyle=c2;x.beginPath();x.moveTo(W,0);x.lineTo(W,H);x.lineTo(0,H);x.closePath();x.fill()},
 bands:(x,W,H,b,c1,c2,c3)=>{x.fillStyle=c2;x.fillRect(0,H*.6,W,H*.4);x.fillStyle=c3;x.fillRect(0,H*.82,W,H*.18)},
 aurora:(x,W,H,b,c1,c2,c3)=>{const m=Math.min(W,H);x.save();x.globalCompositeOperation='screen';[[.2,.25,c2],[.75,.35,c3],[.45,.7,mixHex(c2,c3,.5)]].forEach(([fx,fy,c])=>{const g=x.createRadialGradient(fx*W,fy*H,0,fx*W,fy*H,m*.8);g.addColorStop(0,alpha(c,.85));g.addColorStop(1,alpha(c,0));x.fillStyle=g;x.fillRect(0,0,W,H)});x.restore()},
 glowc:(x,W,H,b,c1,c2)=>{const m=Math.min(W,H);const g=x.createRadialGradient(W/2,H/2,0,W/2,H/2,m*.7);g.addColorStop(0,alpha(c2,.9));g.addColorStop(1,alpha(c2,0));x.fillStyle=g;x.fillRect(0,0,W,H)},
 /* patterns */
 gingham:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.08*s;x.fillStyle=alpha(c2,.35);for(let i=0;i*s<W;i+=2)x.fillRect(i*s,0,s,H);for(let j=0;j*s<H;j+=2)x.fillRect(0,j*s,W,s)},
 plaid:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.16*s;x.fillStyle=alpha(c2,.3);for(let i=0;i*s<W+s;i++){x.fillRect(i*s,0,s*.35,H);x.fillRect(0,i*s,W,s*.35)}x.fillStyle=alpha(c3,.35);for(let i=0;i*s<W+s;i++){x.fillRect(i*s+s*.55,0,s*.06,H);x.fillRect(0,i*s+s*.55,W,s*.06)}},
 chevron:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.09*s;x.strokeStyle=alpha(c2,.45);x.lineWidth=s*.32;x.lineJoin='miter';for(let j=0;j*s<H+s;j++){x.beginPath();for(let i=0;i*s<W+s*2;i++)x[i?'lineTo':'moveTo'](i*s,j*s*1.1+(i%2?s*.5:0));x.stroke()}},
 scales:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.1*s;x.strokeStyle=alpha(c2,.5);x.lineWidth=Math.max(1,m*.004);tile(W,H*2,s,(px,py)=>{x.beginPath();x.arc(px,py*.55,s/2,0,PI);x.stroke()},1)},
 tris:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.1*s;seed(4);tile(W,H,s,(px,py,i,j)=>{x.fillStyle=alpha(rnd()>.5?c2:c3,.15+rnd()*.3);x.beginPath();if((i+j)%2){x.moveTo(px,py);x.lineTo(px+s,py);x.lineTo(px+s/2,py+s)}else{x.moveTo(px+s/2,py);x.lineTo(px+s,py+s);x.lineTo(px,py+s)}x.fill()})},
 argyle:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.16*s;tile(W,H,s,(px,py,i,j)=>{x.fillStyle=alpha((i+j)%2?c2:c3,.28);x.beginPath();x.moveTo(px+s/2,py);x.lineTo(px+s,py+s/2);x.lineTo(px+s/2,py+s);x.lineTo(px,py+s/2);x.fill()});x.strokeStyle=alpha(c3,.4);x.lineWidth=Math.max(1,m*.002);x.setLineDash([m*.01,m*.01]);x.beginPath();for(let i=-H;i<W+H;i+=s){x.moveTo(i,0);x.lineTo(i+H,H);x.moveTo(i,H);x.lineTo(i+H,0)}x.stroke();x.setLineDash([])},
 plusp:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.08*s;x.fillStyle=alpha(c2,.45);tile(W,H,s,(px,py)=>{x.fillRect(px-s*.13,py-s*.035,s*.26,s*.07);x.fillRect(px-s*.035,py-s*.13,s*.07,s*.26)},1)},
 hexgrid:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.07*s;x.strokeStyle=alpha(c2,.45);x.lineWidth=Math.max(1,m*.003);const hh=s*Math.sqrt(3);for(let j=-1;j*hh/2<H+hh;j++)for(let i=-1;i*s*3<W+s*3;i++){const cx=i*s*3+(j%2?s*1.5:0),cy=j*hh/2;x.beginPath();for(let k=0;k<6;k++){const a=k*PI/3;x.lineTo(cx+Math.cos(a)*s,cy+Math.sin(a)*s)}x.closePath();x.stroke()}},
 terrazzo:(x,W,H,b,c1,c2,c3,m,s)=>{seed(12);const cols=[c2,c3,mixHex(c2,c1,.4),mixHex(c3,'#ffffff',.3)];const n=Math.round(W*H/(m*m)*140/(s*s));for(let i=0;i<n;i++){x.save();x.translate(rnd()*W,rnd()*H);x.rotate(rnd()*TAU);x.fillStyle=cols[i%4];const r=m*(.006+rnd()*.022)*s;x.beginPath();for(let k=0;k<5;k++){const a=k/5*TAU,rr2=r*(.6+rnd()*.6);x.lineTo(Math.cos(a)*rr2,Math.sin(a)*rr2)}x.fill();x.restore()}},
 wavyl:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.06*s;x.strokeStyle=alpha(c2,.45);x.lineWidth=Math.max(1,m*.006);for(let y=0;y<H+s;y+=s){x.beginPath();for(let px=0;px<=W+s;px+=s/4)x.lineTo(px,y+Math.sin(px/s*PI)*s*.22);x.stroke()}},
 memphis:(x,W,H,b,c1,c2,c3,m,s)=>{seed(21);const n=Math.round(30/(s*s)*W*H/(m*m));for(let i=0;i<n;i++){const px=rnd()*W,py=rnd()*H,r=m*(.02+rnd()*.03)*s,t=i%5;x.save();x.translate(px,py);x.rotate(rnd()*TAU);x.fillStyle=x.strokeStyle=[c2,c3,mixHex(c2,c3,.5)][i%3];x.lineWidth=m*.006;
   if(t===0){x.beginPath();x.arc(0,0,r*.6,0,TAU);x.fill()}else if(t===1){x.beginPath();x.moveTo(-r,0);for(let k=0;k<4;k++)x.lineTo(-r+(k+.5)*r/2,k%2?r*.3:-r*.3),x.lineTo(-r+(k+1)*r/2,0);x.stroke()}else if(t===2){x.beginPath();x.moveTo(0,-r*.6);x.lineTo(r*.6,r*.5);x.lineTo(-r*.6,r*.5);x.closePath();x.stroke()}else if(t===3){x.fillRect(-r*.6,-r*.12,r*1.2,r*.24)}else{x.beginPath();x.arc(0,0,r*.6,0,PI);x.stroke()}x.restore()}},
 /* party */
 balloonsbg:(x,W,H,b,c1,c2,c3,m,s)=>{seed(8);const cols=[c2,c3,mixHex(c2,'#ffffff',.4),mixHex(c3,'#ffffff',.35)];for(let i=0;i<14;i++){const cx=rnd()*W,cy=rnd()*H*.9,r=m*(.05+rnd()*.05)*s;x.strokeStyle=alpha(c3,.4);x.lineWidth=Math.max(1,m*.002);x.beginPath();x.moveTo(cx,cy+r*1.2);x.quadraticCurveTo(cx+r*.4,cy+r*2.2,cx-r*.1,cy+r*3.4);x.stroke();
   x.fillStyle=cols[i%4];x.beginPath();x.ellipse(cx,cy,r,r*1.2,0,0,TAU);x.fill();x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.ellipse(cx-r*.35,cy-r*.45,r*.18,r*.3,-.5,0,TAU);x.fill()}},
 streamers:(x,W,H,b,c1,c2,c3,m,s)=>{seed(15);x.lineCap='round';for(let i=0;i<12;i++){x.strokeStyle=alpha([c2,c3][i%2],.75);x.lineWidth=m*.012*s;x.beginPath();let px=rnd()*W,py=-m*.05;x.moveTo(px,py);for(let k=0;k<8;k++){px+=(rnd()-.5)*m*.25;py+=H/7;x.quadraticCurveTo(px+(k%2?1:-1)*m*.12,py-H/14,px,py)}x.stroke()}},
 sprinkles:(x,W,H,b,c1,c2,c3,m,s)=>{seed(16);const cols=['#ff5d8f','#ffd23f','#3bceac','#5e60ce','#ff9f1c',c2];x.lineCap='round';x.lineWidth=m*.009*s;const n=Math.round(240*W*H/(m*m)/(s*s));for(let i=0;i<n;i++){const px=rnd()*W,py=rnd()*H,a=rnd()*TAU,l=m*.018*s;x.strokeStyle=cols[i%cols.length];x.beginPath();x.moveTo(px,py);x.lineTo(px+Math.cos(a)*l,py+Math.sin(a)*l);x.stroke()}},
 disco:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.05*s;seed(3);tile(W,H,s,(px,py)=>{const v=rnd();x.fillStyle=v>.85?'rgba(255,255,255,.75)':alpha(v>.5?c2:c3,.15+v*.35);x.fillRect(px+1,py+1,s-2,s-2)});const g=x.createRadialGradient(W*.3,H*.25,0,W*.3,H*.25,m*.6);g.addColorStop(0,'rgba(255,255,255,.5)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,W,H)},
 fireworks:(x,W,H,b,c1,c2,c3,m,s)=>{seed(23);const cols=[c2,c3,'#ffd23f','#ffffff'];for(let f=0;f<6;f++){const cx=W*(.12+rnd()*.76),cy=H*(.1+rnd()*.6),r=m*(.1+rnd()*.12)*s,col=cols[f%4];x.strokeStyle=col;x.fillStyle=col;x.lineWidth=Math.max(1,m*.004);x.lineCap='round';const n=18;for(let i=0;i<n;i++){const a=i/n*TAU;x.globalAlpha=.85;x.beginPath();x.moveTo(cx+Math.cos(a)*r*.25,cy+Math.sin(a)*r*.25);x.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r);x.stroke();x.beginPath();x.arc(cx+Math.cos(a)*r*1.12,cy+Math.sin(a)*r*1.12,m*.004,0,TAU);x.fill()}}x.globalAlpha=1},
 /* holidays and seasons */
 banderitas:(x,W,H,b,c1,c2,c3,m,s)=>{const cols=['#e63946','#ffd23f','#2a9d8f','#457b9d','#f4a261','#ffffff'];[[.06,.05],[.2,.12]].forEach(([y0,sag],r)=>{const n=Math.round(10/s);x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=Math.max(1,m*.002);x.beginPath();x.moveTo(0,H*y0);x.quadraticCurveTo(W/2,H*(y0+sag),W,H*y0);x.stroke();
   for(let i=0;i<n;i++){const t0=(i+.08)/n,t1=(i+.92)/n;const q=t=>[t*W,H*y0+(1-Math.pow(2*t-1,2))*H*sag*.5];const a=q(t0),bb=q(t1);x.fillStyle=cols[(i+r*2)%cols.length];x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(bb[0],bb[1]);x.lineTo((a[0]+bb[0])/2,(a[1]+bb[1])/2+m*.09*s);x.closePath();x.fill()}})},
 snow:(x,W,H,b,c1,c2,c3,m,s)=>{seed(30);x.fillStyle='#ffffff';const n=Math.round(140*W*H/(m*m));for(let i=0;i<n;i++){x.globalAlpha=.4+rnd()*.6;x.beginPath();x.arc(rnd()*W,rnd()*H,m*(.003+rnd()*.008)*s,0,TAU);x.fill()}x.globalAlpha=1;x.fillStyle=alpha('#ffffff',.85);x.beginPath();x.moveTo(0,H);for(let px=0;px<=W;px+=W/8)x.quadraticCurveTo(px+W/16,H*.93,px+W/8,H*.955);x.lineTo(W,H);x.fill()},
 xlights:(x,W,H,b,c1,c2,c3,m,s)=>{const cols=['#ff4d4d','#ffd23f','#3bceac','#4d8bff','#ff7ad9'];[.08,.9].forEach((y0,r)=>{x.strokeStyle='#22301f';x.lineWidth=Math.max(1,m*.003);x.beginPath();const n=Math.round(9/s);for(let i=0;i<=n;i++){const px=i*W/n,py=H*y0+(i%2?m*.04:0);i?x.quadraticCurveTo(px-W/n/2,py+m*.03,px,py):x.moveTo(px,py)}x.stroke();
   for(let i=0;i<n;i++){const px=(i+.5)*W/n,py=H*y0+m*.045;const col=cols[(i+r)%5];x.save();x.shadowColor=col;x.shadowBlur=m*.04;x.fillStyle=col;x.beginPath();x.ellipse(px,py,m*.012*s,m*.02*s,0,0,TAU);x.fill();x.restore()}})},
 candy:(x,W,H,b,c1,c2,c3,m,s)=>{x.save();x.translate(W/2,H/2);x.rotate(-PI/4);const st=m*.07*s;x.fillStyle=alpha(c2,.85);for(let i=-30;i<30;i++)x.fillRect(i*st*2,-m*2,st,m*4);x.fillStyle=alpha(c3,.6);for(let i=-30;i<30;i++)x.fillRect(i*st*2+st*1.2,-m*2,st*.25,m*4);x.restore()},
 parolbg:(x,W,H,b,c1,c2,c3,m,s)=>{seed(40);for(let i=0;i<9;i++){const cx=rnd()*W,cy=rnd()*H*.75,r=m*(.05+rnd()*.06)*s;x.save();x.translate(cx,cy);x.shadowColor=c2;x.shadowBlur=r*.8;x.fillStyle=i%2?c2:c3;x.fill(starP(5,1,.45,r*2,r*2));x.shadowBlur=0;x.fillStyle='rgba(255,255,255,.7)';x.beginPath();x.arc(0,0,r*.18,0,TAU);x.fill();x.strokeStyle=alpha(c2,.6);x.lineWidth=r*.06;for(let k=-1;k<=1;k++){x.beginPath();x.moveTo(k*r*.2,r*.5);x.quadraticCurveTo(k*r*.3,r*1.1,k*r*.45,r*1.6);x.stroke()}x.restore()}},
 leaves:(x,W,H,b,c1,c2,c3,m,s)=>{seed(44);const cols=[c2,c3,mixHex(c2,c3,.5)];for(let i=0;i<26;i++){x.save();x.translate(rnd()*W,rnd()*H);x.rotate(rnd()*TAU);x.fillStyle=alpha(cols[i%3],.6+rnd()*.3);const r=m*(.03+rnd()*.035)*s;x.beginPath();x.moveTo(-r,0);x.quadraticCurveTo(0,-r*.7,r,0);x.quadraticCurveTo(0,r*.7,-r,0);x.fill();x.strokeStyle='rgba(0,0,0,.15)';x.lineWidth=r*.06;x.beginPath();x.moveTo(-r,0);x.lineTo(r,0);x.stroke();x.restore()}},
 petals:(x,W,H,b,c1,c2,c3,m,s)=>{seed(46);for(let i=0;i<40;i++){x.save();x.translate(rnd()*W,rnd()*H);x.rotate(rnd()*TAU);x.fillStyle=alpha(i%2?c2:c3,.55+rnd()*.35);const r=m*(.012+rnd()*.016)*s;x.beginPath();x.moveTo(0,-r);x.bezierCurveTo(r,-r*.6,r*.8,r,0,r*.7);x.bezierCurveTo(-r*.8,r,-r,-r*.6,0,-r);x.fill();x.restore()}},
 /* faith and elegant */
 glory:(x,W,H,b,c1,c2,c3,m)=>{const cx=W/2,cy=-H*.12;x.save();x.globalCompositeOperation='lighter';for(let i=0;i<14;i++){const a=PI/2+(i-6.5)*.11;const g=x.createLinearGradient(cx,cy,cx+Math.cos(a)*H*1.3,cy+Math.sin(a)*H*1.3);g.addColorStop(0,alpha(c2,.38));g.addColorStop(1,alpha(c2,0));x.fillStyle=g;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a-.035)*H*1.4,cy+Math.sin(a-.035)*H*1.4);x.lineTo(cx+Math.cos(a+.035)*H*1.4,cy+Math.sin(a+.035)*H*1.4);x.fill()}x.restore();const r=x.createRadialGradient(cx,0,0,cx,0,m*.6);r.addColorStop(0,alpha('#ffffff',.6));r.addColorStop(1,alpha('#ffffff',0));x.fillStyle=r;x.fillRect(0,0,W,H)},
 crosses:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.12*s;x.fillStyle=alpha(c2,.22);tile(W,H,s,(px,py)=>{x.fillRect(px-s*.03,py-s*.16,s*.06,s*.32);x.fillRect(px-s*.11,py-s*.08,s*.22,s*.06)},1)},
 stained:(x,W,H,b,c1,c2,c3,m,s)=>{seed(50);const cols=[c2,c3,mixHex(c2,'#ffffff',.35),mixHex(c3,'#ffffff',.35),mixHex(c2,c3,.5)];const n=7;const cw=W/n,chh=H/Math.round(n*H/W);const pts=[];for(let j=0;j<=Math.round(n*H/W);j++){pts.push([]);for(let i=0;i<=n;i++)pts[j].push([i*cw+(i&&i<n?(rnd()-.5)*cw*.6:0),j*chh+(j&&j<Math.round(n*H/W)?(rnd()-.5)*chh*.6:0)])}
   x.lineWidth=m*.008;x.strokeStyle=alpha('#1d1a16',.55);for(let j=0;j<pts.length-1;j++)for(let i=0;i<n;i++){const a=pts[j][i],bb=pts[j][i+1],c=pts[j+1][i+1],d=pts[j+1][i];const tri=(p,q,r,col)=>{x.fillStyle=alpha(col,.55);x.beginPath();x.moveTo(p[0],p[1]);x.lineTo(q[0],q[1]);x.lineTo(r[0],r[1]);x.closePath();x.fill();x.stroke()};tri(a,bb,c,cols[(i+j)%5]);tri(a,c,d,cols[(i+j+2)%5])}},
 damask:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.14*s;x.strokeStyle=alpha(c2,.35);x.fillStyle=alpha(c2,.35);x.lineWidth=Math.max(1,m*.003);tile(W,H,s,(px,py)=>{x.beginPath();x.moveTo(px,py-s*.42);x.quadraticCurveTo(px+s*.32,py,px,py+s*.42);x.quadraticCurveTo(px-s*.32,py,px,py-s*.42);x.stroke();x.beginPath();x.arc(px,py,s*.05,0,TAU);x.fill();x.beginPath();x.arc(px+s/2,py,s*.025,0,TAU);x.fill()},1)},
 /* abstract */
 layers:(x,W,H,b,c1,c2,c3,m)=>{const cols=[mixHex(c1,c2,.35),mixHex(c1,c2,.7),c2,mixHex(c2,c3,.5),c3];cols.forEach((c,i)=>{const y0=H*(.45+i*.11);x.fillStyle=c;x.beginPath();x.moveTo(0,H);x.lineTo(0,y0);for(let k=0;k<=4;k++)x.quadraticCurveTo(W*(k-.5)/4,y0+(k%2?-1:1)*m*.05*(i%2?1:-1),W*k/4,y0);x.lineTo(W,H);x.fill()})},
 peaks:(x,W,H,b,c1,c2,c3)=>{seed(60);const cols=[mixHex(c1,c2,.45),c2,mixHex(c2,c3,.5),c3];cols.forEach((c,i)=>{x.fillStyle=c;x.beginPath();x.moveTo(0,H);let px=0;x.lineTo(0,H*(.55+i*.1));while(px<W){px+=W*(.08+rnd()*.14);x.lineTo(px,H*(.4+i*.12+rnd()*.12))}x.lineTo(W,H);x.fill()})},
 lowpoly:(x,W,H,b,c1,c2,c3,m,s)=>{seed(61);const n=Math.round(6/s)+2,rows=Math.round(n*H/W);const P=[];for(let j=0;j<=rows;j++){P.push([]);for(let i=0;i<=n;i++)P[j].push([i*W/n+(i&&i<n?(rnd()-.5)*W/n*.7:0),j*H/rows+(j&&j<rows?(rnd()-.5)*H/rows*.7:0)])}
   const col=(px,py)=>{const t=(px/W+py/H)/2;return t<.5?mixHex(c1,c2,t*2):mixHex(c2,c3,(t-.5)*2)};const tri=(p,q,r)=>{const cx=(p[0]+q[0]+r[0])/3,cy=(p[1]+q[1]+r[1])/3;x.fillStyle=mixHex(col(cx,cy),rnd()>.5?'#ffffff':'#000000',rnd()*.12);x.strokeStyle=x.fillStyle;x.lineWidth=1;x.beginPath();x.moveTo(p[0],p[1]);x.lineTo(q[0],q[1]);x.lineTo(r[0],r[1]);x.closePath();x.fill();x.stroke()};
   for(let j=0;j<rows;j++)for(let i=0;i<n;i++){tri(P[j][i],P[j][i+1],P[j+1][i+1]);tri(P[j][i],P[j+1][i+1],P[j+1][i])}},
 halftonebg:(x,W,H,b,c1,c2,c3,m,s)=>{s=m*.04*s;x.fillStyle=alpha(c2,.7);tile(W,H,s,(px,py)=>{const t=Math.max(0,1-Math.hypot(px-W,py-H)/(Math.hypot(W,H)*.85));if(t<=0)return;x.beginPath();x.arc(px,py,s*.48*t,0,TAU);x.fill()},1)},
 circles:(x,W,H,b,c1,c2,c3,m)=>{const cx=W*.85,cy=H*.15;for(let i=12;i>0;i--){x.strokeStyle=alpha(i%2?c2:c3,.4);x.lineWidth=m*.025;x.beginPath();x.arc(cx,cy,m*.09*i,0,TAU);x.stroke()}},
 arcs:(x,W,H,b,c1,c2,c3,m)=>{const cols=[c2,c3,mixHex(c2,'#ffffff',.4),mixHex(c3,c1,.4)];for(let i=0;i<4;i++){x.strokeStyle=cols[i];x.lineWidth=m*.07;x.beginPath();x.arc(0,H,m*(.35+i*.085),-PI/2,0);x.stroke()}for(let i=0;i<4;i++){x.strokeStyle=cols[3-i];x.lineWidth=m*.07;x.beginPath();x.arc(W,0,m*(.3+i*.085),PI/2,PI);x.stroke()}},
 topo:(x,W,H,b,c1,c2,c3,m,s)=>{x.strokeStyle=alpha(c2,.5);x.lineWidth=Math.max(1,m*.003);[[.3,.35],[.75,.7]].forEach(([fx,fy],k)=>{for(let i=1;i<14;i++){x.beginPath();const r=m*.05*i*s;for(let a=0;a<=TAU+.01;a+=.12){const rr2=r*(1+.12*Math.sin(a*3+i*.4+k)+.06*Math.sin(a*5-i));x.lineTo(W*fx+Math.cos(a)*rr2,H*fy+Math.sin(a)*rr2*.8)}x.stroke()}})},
 liquid:(x,W,H,b,c1,c2,c3)=>{x.fillStyle=c2;x.beginPath();x.moveTo(0,0);x.lineTo(W*.7,0);x.bezierCurveTo(W*.5,H*.2,W*.9,H*.35,W*.45,H*.45);x.bezierCurveTo(W*.1,H*.55,W*.3,H*.25,0,H*.32);x.fill();x.fillStyle=c3;x.beginPath();x.moveTo(W,H);x.lineTo(W*.25,H);x.bezierCurveTo(W*.45,H*.82,W*.15,H*.7,W*.55,H*.62);x.bezierCurveTo(W*.95,H*.55,W*.7,H*.8,W,H*.72);x.fill()},
 /* soft and nature */
 watercolor:(x,W,H,b,c1,c2,c3,m)=>{seed(70);for(let i=0;i<16;i++){const cx=rnd()*W,cy=rnd()*H,r=m*(.12+rnd()*.22);const c=[c2,c3,mixHex(c2,c3,.5)][i%3];x.fillStyle=alpha(c,.12);for(let k=0;k<4;k++){x.beginPath();for(let a=0;a<=TAU;a+=.35){const rr2=r*(.75+rnd()*.35)*(1-k*.12);x.lineTo(cx+Math.cos(a)*rr2,cy+Math.sin(a)*rr2)}x.fill()}}},
 clouds:(x,W,H,b,c1,c2,c3,m)=>{const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,c1);g.addColorStop(1,mixHex(c1,'#ffffff',.6));x.fillStyle=g;x.fillRect(0,0,W,H);seed(72);x.fillStyle='rgba(255,255,255,.9)';for(let i=0;i<7;i++){x.save();x.translate(rnd()*W,H*(.1+rnd()*.8));x.fill(cloudP(m*(.25+rnd()*.25),m*(.14+rnd()*.1)));x.restore()}},
 sky:(x,W,H,b,c1,c2,c3,m)=>{const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,c1);g.addColorStop(.7,c2);g.addColorStop(1,c3);x.fillStyle=g;x.fillRect(0,0,W,H);const r=x.createRadialGradient(W*.75,H*.25,0,W*.75,H*.25,m*.25);r.addColorStop(0,'rgba(255,255,235,1)');r.addColorStop(.35,'rgba(255,250,210,.9)');r.addColorStop(1,'rgba(255,250,210,0)');x.fillStyle=r;x.fillRect(0,0,W,H)},
 sea:(x,W,H,b,c1,c2,c3,m)=>{for(let i=0;i<5;i++){const y0=H*(.55+i*.09);x.fillStyle=mixHex(c2,c3,i/4);x.beginPath();x.moveTo(0,H);x.lineTo(0,y0);for(let px=0;px<=W;px+=W/40)x.lineTo(px,y0+Math.sin(px/W*TAU*3+i)*m*.012);x.lineTo(W,H);x.fill()}},
 hills:(x,W,H,b,c1,c2,c3)=>{[[.62,c2,1],[.72,mixHex(c2,c3,.5),-1],[.82,c3,1]].forEach(([y0,c,d])=>{x.fillStyle=c;x.beginPath();x.moveTo(0,H);x.lineTo(0,H*y0);x.bezierCurveTo(W*.3,H*(y0-.12*d),W*.6,H*(y0+.1*d),W,H*(y0-.04));x.lineTo(W,H);x.fill()})},
};
const BG_CATS=[['plain',['solid','grad','radial','conic','mesh','aurora','glowc','sunset','chrome','split','bands']],
 ['pattern',['dots','polka','stripes','checker','gingham','plaid','chevron','scales','tris','argyle','plusp','hexgrid','wavyl','terrazzo','memphis','gridpaper']],
 ['party',['confetti','sprinkles','balloonsbg','streamers','stars','bokeh','fireworks','disco','rays','groovy','neon']],
 ['season',['banderitas','xlights','parolbg','snow','candy','hearts','petals','leaves']],
 ['faith',['glory','elegant','floral','crosses','damask','stained']],
 ['abstract',['blobs','layers','peaks','liquid','arcs','circles','topo','lowpoly','halftonebg']],
 ['soft',['paper','watercolor','clouds','sky','sea','hills']]];
const BG_PAL=[['#ffffff','#e3c786','#8a6516'],['#fff4e6','#ff9f68','#e4572e'],['#fde2e4','#f5a3b8','#c9184a'],['#e8f6ef','#7fc8a9','#1b6b51'],['#e6f0ff','#7aa7ff','#1f3c88'],['#f3e8ff','#c49bff','#5b2a86'],
 ['#fff8d6','#ffd23f','#ef8a17'],['#14213d','#fca311','#e5e5e5'],['#0b0b12','#ff2bd6','#00e5ff'],['#1d3c2b','#d4af37','#f4ecd8'],['#7a0f1f','#f2d16b','#fff6e0'],['#222222','#9a9a9a','#f1f1f1'],
 ['#ffe5ec','#b8f2e6','#ffd6a5'],['#cdeffd','#ffffff','#8ec5ff'],['#2b2d42','#ef233c','#edf2f4'],['#264653','#2a9d8f','#e9c46a']];
function bg(x,W,H,b,c1,c2,c3){const f=BGF[b.k];if(!f)return false;const m=Math.min(W,H);x.save();f(x,W,H,b,hx(c1),hx(c2),hx(c3),m,b.sc||1);x.restore();return true}

/* ---------- effects over the whole card ---------- */
function colorFx(x,W,H,k,amt,tc){let im;try{im=x.getImageData(0,0,W,H)}catch(e){return}const d=im.data,a=amt==null?1:amt;const T=tc?hex2rgb(tc):null;
  const D1=[29,43,83],D2=[255,170,120];
  for(let i=0;i<d.length;i+=4){const r=d[i],g=d[i+1],b=d[i+2],y=.299*r+.587*g+.114*b;let R2=r,G2=g,B2=b;
    if(k==='bw'){R2=G2=B2=y}else if(k==='noir'){const v=Math.max(0,Math.min(255,(y-128)*1.45+128));R2=G2=B2=v}
    else if(k==='sepia'){R2=y*1.07+20;G2=y*.9+10;B2=y*.7}else if(k==='warm'){R2=r*1.08+12;G2=g*1.02+4;B2=b*.86}else if(k==='cool'){R2=r*.9;G2=g*1.0+4;B2=b*1.1+14}
    else if(k==='fade'){R2=r*.82+38;G2=g*.82+36;B2=b*.82+42}else if(k==='vivid'){R2=y+(r-y)*1.5;G2=y+(g-y)*1.5;B2=y+(b-y)*1.5}
    else if(k==='vintage'){R2=(y*1.07+20)*.5+r*.5+10;G2=(y*.9+10)*.5+g*.5+8;B2=(y*.7)*.5+b*.5+18}else if(k==='dreamy'){R2=r*.85+50;G2=g*.82+36;B2=b*.85+46}
    else if(k==='golden'){R2=r*1.1+20;G2=g*1.04+10;B2=b*.8}else if(k==='duo'){const t=y/255;R2=D1[0]+(D2[0]-D1[0])*t;G2=D1[1]+(D2[1]-D1[1])*t;B2=D1[2]+(D2[2]-D1[2])*t}
    else if(k==='tint'&&T){const t=y/255;R2=T[0]*.55*(1-t)+(T[0]*.45+255*.55)*t;G2=T[1]*.55*(1-t)+(T[1]*.45+255*.55)*t;B2=T[2]*.55*(1-t)+(T[2]*.45+255*.55)*t}
    d[i]=r+(R2-r)*a;d[i+1]=g+(G2-g)*a;d[i+2]=b+(B2-b)*a}
  x.putImageData(im,0,0)}
function scatter(W,H,n,edge){const out=[];let tries=0;while(out.length<n&&tries<n*8){tries++;const px=rnd()*W,py=rnd()*H;if(edge){const dx=(px-W/2)/(W/2),dy=(py-H/2)/(H/2);const d=Math.max(Math.abs(dx),Math.abs(dy));if(d<.62&&rnd()>.15)continue}out.push([px,py])}return out}
function overlay(x,W,H,k,amt,oc){const m=Math.min(W,H),a=amt==null?1:amt;seed(77+k.length);x.save();
  const cols=oc?[oc,mixHex(oc,'#ffffff',.45),mixHex(oc,'#000000',.2)]:null;
  if(k==='confetti'){const c=cols||['#ff5d8f','#ffd23f','#3bceac','#5e60ce','#ff9f1c'];scatter(W,H,Math.round(90*a),1).forEach(([px,py],i)=>{x.save();x.translate(px,py);x.rotate(rnd()*TAU);x.fillStyle=c[i%c.length];x.globalAlpha=.75+rnd()*.25;const s=m*(.008+rnd()*.012);if(i%3)x.fillRect(-s,-s*.4,s*2,s*.8);else{x.beginPath();x.arc(0,0,s*.6,0,TAU);x.fill()}x.restore()})}
  else if(k==='sparkle'){const c=cols||['#ffffff','#fff3b0','#ffe066'];scatter(W,H,Math.round(34*a),1).forEach(([px,py],i)=>{x.save();x.translate(px,py);x.fillStyle=c[i%c.length];x.shadowColor=c[0];x.shadowBlur=m*.015;const r=m*(.008+rnd()*.022);x.fill(SHP.sparkle(r*2,r*2.4));x.restore()})}
  else if(k==='snow'){x.fillStyle=oc||'#ffffff';scatter(W,H,Math.round(160*a),0).forEach(([px,py])=>{x.globalAlpha=.45+rnd()*.55;x.beginPath();x.arc(px,py,m*(.002+rnd()*.006),0,TAU);x.fill()})}
  else if(k==='hearts'){const c=cols||['#ff4d6d','#ff8fab','#ffb3c6'];scatter(W,H,Math.round(26*a),1).forEach(([px,py],i)=>{x.save();x.translate(px,py);x.rotate((rnd()-.5)*.8);x.globalAlpha=.7+rnd()*.3;x.fillStyle=c[i%c.length];const s=m*(.02+rnd()*.03)/24;x.scale(s,s);x.translate(-12,-12);x.fill(R.ICON.heart.p());x.restore()})}
  else if(k==='stars'){const c=cols||['#ffd23f','#ffffff','#ffe9a3'];scatter(W,H,Math.round(30*a),1).forEach(([px,py],i)=>{x.save();x.translate(px,py);x.rotate(rnd());x.fillStyle=c[i%c.length];x.globalAlpha=.75+rnd()*.25;const r=m*(.008+rnd()*.016);x.fill(starP(5,1,.45,r*2,r*2));x.restore()})}
  else if(k==='petals'){const c=cols||['#ffc2d1','#ffb3c6','#ffe5ec'];scatter(W,H,Math.round(40*a),1).forEach(([px,py],i)=>{x.save();x.translate(px,py);x.rotate(rnd()*TAU);x.fillStyle=c[i%c.length];x.globalAlpha=.8;const r=m*(.008+rnd()*.012);x.beginPath();x.moveTo(0,-r);x.bezierCurveTo(r,-r*.6,r*.8,r,0,r*.7);x.bezierCurveTo(-r*.8,r,-r,-r*.6,0,-r);x.fill();x.restore()})}
  else if(k==='bubbles'){x.strokeStyle=oc||'rgba(255,255,255,.8)';x.lineWidth=Math.max(1,m*.002);scatter(W,H,Math.round(26*a),1).forEach(([px,py])=>{const r=m*(.01+rnd()*.035);x.globalAlpha=.6;x.beginPath();x.arc(px,py,r,0,TAU);x.stroke();x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.arc(px-r*.35,py-r*.35,r*.22,0,TAU);x.fill()})}
  else if(k==='glitter'){const c=cols||['#ffe066','#ffffff','#ffd6a5'];scatter(W,H,Math.round(260*a),1).forEach(([px,py],i)=>{x.fillStyle=c[i%c.length];x.globalAlpha=.5+rnd()*.5;const s=m*(.002+rnd()*.004);x.fillRect(px,py,s,s)})}
  else if(k==='fireworks'){const c=cols||['#ffd23f','#ff5d8f','#4dd0ff'];x.lineCap='round';for(let f=0;f<Math.max(1,Math.round(3*a));f++){const cx=W*(.15+rnd()*.7),cy=H*(.08+rnd()*.25),r=m*(.08+rnd()*.07);x.strokeStyle=c[f%c.length];x.lineWidth=Math.max(1,m*.0035);for(let i=0;i<16;i++){const an=i/16*TAU;x.beginPath();x.moveTo(cx+Math.cos(an)*r*.3,cy+Math.sin(an)*r*.3);x.lineTo(cx+Math.cos(an)*r,cy+Math.sin(an)*r);x.stroke()}}}
  else if(k==='streamers'){const c=cols||['#ff5d8f','#ffd23f','#3bceac','#5e60ce'];x.lineCap='round';for(let i=0;i<Math.round(7*a);i++){x.strokeStyle=c[i%c.length];x.lineWidth=m*.008;x.beginPath();const top=i%2===0;let px=rnd()*W,py=top?-m*.02:H+m*.02;x.moveTo(px,py);for(let s=0;s<4;s++){px+=(rnd()-.5)*m*.15;py+=(top?1:-1)*m*.07;x.quadraticCurveTo(px+(s%2?1:-1)*m*.05,py-(top?1:-1)*m*.035,px,py)}x.stroke()}}
  x.restore()}
function light(x,W,H,k,amt){const m=Math.min(W,H),a=amt==null?1:amt;x.save();x.globalCompositeOperation='screen';
  if(k==='leak2'){const g=x.createRadialGradient(0,H*.55,0,0,H*.55,m*.9);g.addColorStop(0,'rgba(255,60,140,'+(.6*a)+')');g.addColorStop(.6,'rgba(255,120,80,'+(.2*a)+')');g.addColorStop(1,'rgba(255,120,80,0)');x.fillStyle=g;x.fillRect(0,0,W,H)}
  else if(k==='leak3'){const o=document.createElement('canvas');o.width=Math.max(1,Math.round(W));o.height=Math.max(1,Math.round(H*.45));const q=o.getContext('2d');const g=q.createLinearGradient(0,0,o.width,0);['rgba(255,80,80,','rgba(255,200,60,','rgba(80,220,140,','rgba(80,160,255,','rgba(200,90,255,'].forEach((c,i)=>g.addColorStop(i/4,c+(.45*a)+')'));q.fillStyle=g;q.fillRect(0,0,o.width,o.height);q.globalCompositeOperation='destination-out';const v=q.createLinearGradient(0,0,0,o.height);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,1)');q.fillStyle=v;q.fillRect(0,0,o.width,o.height);x.drawImage(o,0,0,W,H*.45)}
  else if(k==='leak4'){const g=x.createRadialGradient(W*.5,H*1.05,0,W*.5,H*1.05,m*.9);g.addColorStop(0,'rgba(255,200,80,'+(.6*a)+')');g.addColorStop(1,'rgba(255,140,40,0)');x.fillStyle=g;x.fillRect(0,0,W,H)}
  else if(k==='rays'){const cx=-m*.05,cy=-m*.05;for(let i=0;i<9;i++){const an=.25+i*.13;const g=x.createLinearGradient(cx,cy,cx+Math.cos(an)*m*1.5,cy+Math.sin(an)*m*1.5);g.addColorStop(0,'rgba(255,250,220,'+(.4*a)+')');g.addColorStop(1,'rgba(255,250,220,0)');x.fillStyle=g;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.cos(an-.03)*m*2,cy+Math.sin(an-.03)*m*2);x.lineTo(cx+Math.cos(an+.03)*m*2,cy+Math.sin(an+.03)*m*2);x.fill()}}
  else if(k==='bokeh'){seed(90);for(let i=0;i<22;i++){const px=rnd()*W,py=rnd()*H,r=m*(.03+rnd()*.07);const g=x.createRadialGradient(px,py,0,px,py,r);const c=['255,230,180','255,190,220','200,230,255'][i%3];g.addColorStop(0,'rgba('+c+','+(.45*a)+')');g.addColorStop(.7,'rgba('+c+','+(.25*a)+')');g.addColorStop(1,'rgba('+c+',0)');x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,TAU);x.fill()}}
  else if(k==='glow'){const g=x.createRadialGradient(W/2,H/2,0,W/2,H/2,m*.7);g.addColorStop(0,'rgba(255,255,255,'+(.45*a)+')');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,W,H)}
  else if(k==='flare'){const sx=W*.82,sy=H*.14;const g=x.createRadialGradient(sx,sy,0,sx,sy,m*.35);g.addColorStop(0,'rgba(255,255,240,'+(.9*a)+')');g.addColorStop(.2,'rgba(255,220,160,'+(.35*a)+')');g.addColorStop(1,'rgba(255,200,140,0)');x.fillStyle=g;x.fillRect(0,0,W,H);
    [[.35,.04,'255,200,120'],[.55,.025,'160,220,255'],[.75,.06,'255,170,210'],[.95,.03,'200,255,200']].forEach(([t,r,c])=>{const px=sx+(W/2-sx)*t*2,py=sy+(H/2-sy)*t*2;const gg=x.createRadialGradient(px,py,0,px,py,m*r);gg.addColorStop(0,'rgba('+c+','+(.35*a)+')');gg.addColorStop(1,'rgba('+c+',0)');x.fillStyle=gg;x.beginPath();x.arc(px,py,m*r,0,TAU);x.fill()})}
  else if(k==='sunrise'){const g=x.createLinearGradient(0,H,0,H*.4);g.addColorStop(0,'rgba(255,150,60,'+(.55*a)+')');g.addColorStop(1,'rgba(255,150,60,0)');x.fillStyle=g;x.fillRect(0,0,W,H)}
  x.restore()}
function texture(x,W,H,k,amt){const m=Math.min(W,H),a=amt==null?1:amt;x.save();
  if(k==='dust'){seed(95);for(let i=0;i<Math.round(160*a);i++){x.fillStyle=rnd()>.5?'rgba(255,255,255,.55)':'rgba(0,0,0,.35)';const px=rnd()*W,py=rnd()*H;if(i%9===0){x.strokeStyle=x.fillStyle;x.lineWidth=Math.max(1,m*.001);x.beginPath();x.moveTo(px,py);x.quadraticCurveTo(px+m*.01,py+m*.02,px+m*.005,py+m*.04);x.stroke()}else{x.beginPath();x.arc(px,py,m*.0015*(1+rnd()*2),0,TAU);x.fill()}}}
  else if(k==='halftone'){x.globalCompositeOperation='multiply';x.fillStyle='rgba(0,0,0,'+(.13*a)+')';const s=m*.012;tile(W,H,s,(px,py)=>{x.beginPath();x.arc(px,py,s*.32,0,TAU);x.fill()},1)}
  else if(k==='scan'){x.fillStyle='rgba(0,0,0,'+(.12*a)+')';const s=Math.max(2,m*.005);for(let y=0;y<H;y+=s*2)x.fillRect(0,y,W,s)}
  else if(k==='paper'){seed(97);x.globalCompositeOperation='multiply';for(let i=0;i<Math.round(900*a);i++){x.strokeStyle='rgba(120,95,60,'+(.05+rnd()*.06)+')';x.lineWidth=Math.max(1,m*.0008);const px=rnd()*W,py=rnd()*H,an=rnd()*TAU,l=m*(.005+rnd()*.015);x.beginPath();x.moveTo(px,py);x.lineTo(px+Math.cos(an)*l,py+Math.sin(an)*l);x.stroke()}x.fillStyle='rgba(245,235,215,'+(.25*a)+')';x.fillRect(0,0,W,H)}
  else if(k==='canvas'){x.globalCompositeOperation='multiply';x.strokeStyle='rgba(0,0,0,'+(.05*a)+')';x.lineWidth=Math.max(1,m*.0015);const s=Math.max(3,m*.006);x.beginPath();for(let i=0;i<W;i+=s){x.moveTo(i,0);x.lineTo(i,H)}for(let j=0;j<H;j+=s){x.moveTo(0,j);x.lineTo(W,j)}x.stroke()}
  else if(k==='crumple'){seed(99);x.globalCompositeOperation='soft-light';for(let i=0;i<40;i++){const px=rnd()*W,py=rnd()*H,r=m*(.08+rnd()*.15);const g=x.createRadialGradient(px,py,0,px,py,r);const v=rnd()>.5;g.addColorStop(0,v?'rgba(255,255,255,'+(.5*a)+')':'rgba(0,0,0,'+(.35*a)+')');g.addColorStop(1,'rgba(128,128,128,0)');x.fillStyle=g;x.fillRect(px-r,py-r,r*2,r*2)}}
  x.restore()}
function frame(x,W,H,k,c,wd){const m=Math.min(W,H),b=m*(wd||.035),col=c||'#ffffff';x.save();
  const ring=(inner)=>{x.fillStyle=col;x.beginPath();x.rect(0,0,W,H);inner();x.fill('evenodd')};
  if(k==='line'){x.strokeStyle=col;x.lineWidth=b*.18;x.strokeRect(b,b,W-b*2,H-b*2)}
  else if(k==='double'){x.strokeStyle=col;x.lineWidth=b*.2;x.strokeRect(b,b,W-b*2,H-b*2);x.lineWidth=b*.08;x.strokeRect(b*1.45,b*1.45,W-b*2.9,H-b*2.9)}
  else if(k==='border'){ring(()=>x.rect(b,b,W-b*2,H-b*2))}
  else if(k==='polaroid'){ring(()=>x.rect(b,b,W-b*2,H-b*4.2))}
  else if(k==='round'){ring(()=>{x.roundRect?x.roundRect(b,b,W-b*2,H-b*2,m*.06):x.rect(b,b,W-b*2,H-b*2)})}
  else if(k==='film'){x.fillStyle='#111111';x.fillRect(0,0,W,b*1.6);x.fillRect(0,H-b*1.6,W,b*1.6);x.fillStyle='#f4f1ea';const s=b*.9;for(let px=s*.5;px<W;px+=s*1.6){x.fillRect(px,b*.45,s*.7,b*.6);x.fillRect(px,H-b*1.05,s*.7,b*.6)}}
  else if(k==='dashed'){x.strokeStyle=col;x.lineWidth=b*.14;x.setLineDash([b*.5,b*.35]);x.strokeRect(b*.9,b*.9,W-b*1.8,H-b*1.8);x.setLineDash([])}
  else if(k==='corners'){x.strokeStyle=col;x.lineWidth=b*.22;x.lineCap='square';const c2=m*.12;[[b,b,1,1],[W-b,b,-1,1],[W-b,H-b,-1,-1],[b,H-b,1,-1]].forEach(([px,py,sx,sy])=>{x.beginPath();x.moveTo(px,py+sy*c2);x.lineTo(px,py);x.lineTo(px+sx*c2,py);x.stroke()})}
  else if(k==='scallop'){x.fillStyle=col;x.beginPath();x.rect(0,0,W,H);const a=b,bb=b,c=W-b,d=H-b,r=b*.7;const n=Math.max(2,Math.round((c-a)/(2*r))),rx=(c-a)/n/2,mm=Math.max(2,Math.round((d-bb)/(2*r))),ry=(d-bb)/mm/2;x.moveTo(a,bb);
    for(let i=0;i<n;i++)x.arc(a+rx*(2*i+1),bb,rx,PI,TAU,false);for(let j=0;j<mm;j++)x.arc(c,bb+ry*(2*j+1),ry,-PI/2,PI/2,false);for(let i=0;i<n;i++)x.arc(c-rx*(2*i+1),d,rx,0,PI,false);for(let j=0;j<mm;j++)x.arc(a,d-ry*(2*j+1),ry,PI/2,PI*1.5,false);x.closePath();x.fill('evenodd')}
  else if(k==='stamp'){x.fillStyle=col;x.beginPath();x.rect(0,0,W,H);x.rect(b,b,W-b*2,H-b*2);x.fill('evenodd');x.fillStyle='rgba(0,0,0,.22)';const r=b*.45,s=r*2.6;for(let px=s/2;px<W;px+=s){x.beginPath();x.arc(px,0,r,0,TAU);x.arc(px,H,r,0,TAU);x.fill()}for(let py=s/2;py<H;py+=s){x.beginPath();x.arc(0,py,r,0,TAU);x.arc(W,py,r,0,TAU);x.fill()}}
  else if(k==='gold'){const g=x.createLinearGradient(0,0,W,H);['#8a6516','#f6e27a','#b8892b','#fff3b0','#8a6516'].forEach((c,i)=>g.addColorStop(i/4,c));x.strokeStyle=g;x.lineWidth=b*.35;x.strokeRect(b*.8,b*.8,W-b*1.6,H-b*1.6);x.lineWidth=b*.1;x.strokeRect(b*1.45,b*1.45,W-b*2.9,H-b*2.9)}
  x.restore()}
function wvig(x,W,H,a){const m=Math.min(W,H);const g=x.createRadialGradient(W/2,H/2,m*.35,W/2,H/2,Math.hypot(W,H)*.6);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(255,255,255,'+(.9*a)+')');x.fillStyle=g;x.fillRect(0,0,W,H)}
function fxPre(x,W,H,fx){if(!fx)return;if(fx.col)colorFx(x,W,H,fx.col,fx.ca,fx.tc)}
function fxPost(x,W,H,fx){if(!fx)return;
  if(fx.light)light(x,W,H,fx.light,fx.la);if(fx.leak&&fx.leak!==1&&fx.leak!==true)light(x,W,H,'leak'+fx.leak,fx.la);
  if(fx.tex)texture(x,W,H,fx.tex,fx.ta);if(fx.wvig)wvig(x,W,H,fx.wvig);
  if(fx.ov)overlay(x,W,H,fx.ov,fx.oa,fx.oc);if(fx.frame)frame(x,W,H,fx.frame,fx.fc,fx.fw)}
const FX_CATS=[['color','col',['bw','noir','sepia','vintage','warm','golden','cool','fade','dreamy','vivid','duo','tint']],
 ['light','light',['leak:1','leak:2','leak:3','leak:4','rays','bokeh','glow','flare','sunrise']],
 ['over','ov',['confetti','sparkle','glitter','stars','hearts','petals','snow','bubbles','fireworks','streamers']],
 ['texture','tex',['dust','paper','halftone','scan','canvas','crumple']],
 ['frame','frame',['border','line','double','round','polaroid','film','dashed','corners','scallop','stamp','gold']]];

/* ---------- text styles ---------- */
const TE=['shadow','lift','hard','long','extrude','outline','double','sticker','hollow','splice','stack','retro','echo','glitch','neon','glow','emboss'];
function teDefaults(k,col){const dark=lum(hx(col))<.5;return{
  shadow:['#000000'],lift:['#000000'],hard:[dark?'#f7c948':'#1d1a16'],long:[mixHex(hx(col),'#000000',.55)],extrude:[mixHex(hx(col),'#000000',.45)],outline:[dark?'#ffffff':'#1d1a16'],
  double:dark?['#ffffff','#1d1a16']:['#1d1a16','#ffd23f'],sticker:[dark?'#ffffff':'#1d1a16'],hollow:[],splice:[dark?'#f7c948':'#ff5d8f'],stack:['#ff5d8f','#3bceac'],retro:['#1d1a16','#f7c948'],echo:[],glitch:['#00e5ff','#ff2bd6'],
  neon:[dark?'#ff2bd6':'#00e5ff'],glow:[dark?'#ffffff':'#ffd23f'],emboss:[]}[k]||[]}
function curveItems(x,L,lines,y0,fs,lh){const c=Math.max(-1,Math.min(1,L.curve||0)),ls=(L.ls||0)*fs,out=[];
  try{x.letterSpacing='0px'}catch(e){}
  lines.forEach((l,i)=>{const y=y0+i*fs*lh;const ch=Array.from(l);const ws=ch.map(t=>x.measureText(t).width+ls);const T=ws.reduce((a,b)=>a+b,0)-ls;if(!T)return;const Rr=T/(Math.abs(c)*PI);const sg=(Rr-Rr*Math.cos(Math.abs(c)*PI/2))/2*(c>0?-1:1);let s=-T/2;
    ch.forEach((t,j)=>{const mid=s+(ws[j]-ls)/2;s+=ws[j];const f=mid/Rr;if(c>0)out.push([t,Rr*Math.sin(f),sg+y+Rr-Rr*Math.cos(f),f]);else out.push([t,Rr*Math.sin(f),sg+y-Rr+Rr*Math.cos(f),-f])})});
  return out}
function lines(x,L,lines_,ax,y0,fs,lh){
  const te=L.te||{},k=te.k,a=te.a==null?1:te.a,col=L.col||'#000000',dc=teDefaults(k,col),c=te.c||dc[0]||col,c2=te.c2||dc[1]||c;
  let items;if(L.curve&&Math.abs(L.curve)>.02){x.textAlign='center';items=curveItems(x,L,lines_,y0,fs,lh)}else items=lines_.map((l,i)=>[l,ax,y0+i*fs*lh,0]);
  const G=(fn,dx,dy)=>{dx=dx||0;dy=dy||0;items.forEach(([t,px,py,rot])=>{if(!t)return;if(rot){x.save();x.translate(px+dx,py+dy);x.rotate(rot);fn(t,0,0);x.restore()}else fn(t,px+dx,py+dy)})};
  const F=(st,dx,dy)=>{x.fillStyle=st;G((t,px,py)=>x.fillText(t,px,py),dx,dy)};
  const S=(st,lw,dx,dy)=>{x.lineJoin='round';x.miterLimit=2;x.lineWidth=lw;x.strokeStyle=st;G((t,px,py)=>x.strokeText(t,px,py),dx,dy)};
  let main=col;if(L.gf&&L.gf.a){const an=(L.gf.ang==null?90:L.gf.ang)*PI/180,dx=Math.cos(an)*L.w/2,dy=Math.sin(an)*Math.min(L.h,items.length?fs*lh*Math.max(1,lines_.length):L.h)/2;const g=x.createLinearGradient(-dx,-dy,dx,dy);g.addColorStop(0,L.gf.a);g.addColorStop(1,L.gf.b||col);main=g}
  const glow=L.glow,ts=L.tsh;
  if(ts)F(ts.c,ts.x*fs,ts.y*fs);
  const u=fs*a;
  /* under the letters */
  if(k==='hard')F(c,u*.07,u*.07);
  else if(k==='long'){const n=Math.max(6,Math.round(26*a));for(let i=n;i>0;i--)F(c,i*fs*.016,i*fs*.016)}
  else if(k==='extrude'){const n=Math.max(3,Math.round(fs*.12*a/Math.max(1,fs*.012)));x.save();x.shadowColor='rgba(0,0,0,.3)';x.shadowBlur=fs*.15;x.shadowOffsetY=fs*.08;F(c,n*fs*.012,n*fs*.012);x.restore();for(let i=n;i>0;i--)F(c,i*fs*.012,i*fs*.012)}
  else if(k==='outline')S(c,u*.18);
  else if(k==='double'){S(c2,u*.42);S(c,u*.2)}
  else if(k==='sticker'){x.save();x.shadowColor='rgba(0,0,0,.3)';x.shadowBlur=fs*.12;x.shadowOffsetY=fs*.05;S(c,u*.34);x.restore()}
  else if(k==='splice')F(c,u*.08,u*.08);
  else if(k==='stack'){F(c2,u*.14,u*.14);F(c,u*.07,u*.07)}
  else if(k==='retro'){F(c2,u*.1,u*.1);S(c,fs*.05,u*.1,u*.1);S(c,fs*.05)}
  else if(k==='echo'){const base=x.globalAlpha;[[3,.18],[2,.32],[1,.5]].forEach(([i,op])=>{x.globalAlpha=base*op;F(main,0,i*u*.07)});x.globalAlpha=base}
  else if(k==='glitch'){F(c,-u*.04,0);F(c2,u*.04,0)}
  else if(k==='emboss'){F('rgba(255,255,255,.75)',0,-u*.03);F('rgba(0,0,0,.4)',0,u*.03)}
  if(L.st)S(L.sc||'#000000',L.st*fs);
  /* the letters */
  if(k==='hollow'||k==='splice'){S(main,Math.max(1,u*.05))}
  else if(k==='neon'){x.save();x.shadowColor=c;x.shadowBlur=fs*.6*a;S(c,fs*.07);F(mixHex(hx(c),'#ffffff',.78));x.shadowBlur=fs*.22*a;F(mixHex(hx(c),'#ffffff',.78));x.restore()}
  else{x.save();
    if(k==='shadow'){x.shadowColor=alpha(hx(c),.5);x.shadowBlur=fs*.16*a;x.shadowOffsetY=fs*.06*a;x.shadowOffsetX=fs*.02*a}
    else if(k==='lift'){x.shadowColor=alpha(hx(c),.32);x.shadowBlur=fs*.4*a;x.shadowOffsetY=fs*.16*a}
    else if(k==='glow'){x.shadowColor=c;x.shadowBlur=fs*.5*a}
    else if(glow){x.shadowColor=glow;x.shadowBlur=fs*.45}else if(L.sh){x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=fs*.18;x.shadowOffsetY=fs*.05}
    F(main);if(k==='glow'){x.shadowBlur=fs*.2*a;F(main)}else if(glow&&!k){x.shadowBlur=fs*.15;F(main)}x.restore()}}

return Object.assign(api,{BASE,LIB,loadCat,loadSearch,icon,iconSVG,font,fontWeights,ready,FMAP,shape,SHP,SHAPE_CATS,bg,BGF,BG_CATS,BG_PAL,fxPre,fxPost,FX_CATS,TE,teDefaults,lines});
})();
