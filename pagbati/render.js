/* Pagbati drawing engine: backgrounds, layers (photo, text, icon, shape), and the Simple mode templates.
   Made by Dunong · https://dunong.org · Free to use and copy; keep the visible "Made by Dunong" credit. */
window.PBR=(function(){
'use strict';
/* ---------- colour helpers ---------- */
function hex2rgb(h){h=String(h||'#000').replace('#','');if(h.length===3)h=h.split('').map(c=>c+c).join('');return[parseInt(h.slice(0,2),16)||0,parseInt(h.slice(2,4),16)||0,parseInt(h.slice(4,6),16)||0]}
function lum(h){const[r,g,b]=hex2rgb(h);return(.2126*r+.7152*g+.0722*b)/255}
function alpha(h,a){const[r,g,b]=hex2rgb(h);return'rgba('+r+','+g+','+b+','+a+')'}
function mixHex(a,b,k){const A=hex2rgb(a),B=hex2rgb(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')}
const inkOn=c=>lum(c)>.6?'#1d1a16':'#ffffff';
let rnd;function seed(s){let x=s|0||1;rnd=()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return((x>>>0)%10000)/10000}}

/* ---------- backgrounds ---------- */
const PATS=['solid','grad','mesh','chrome','rays','dots','confetti','stars','bokeh','hearts','polka','stripes','checker','gridpaper','groovy','neon','blobs','floral','elegant','paper','sunset'];
function star4(x,cx,cy,r){x.beginPath();x.moveTo(cx,cy-r);x.quadraticCurveTo(cx+r*.12,cy-r*.12,cx+r,cy);x.quadraticCurveTo(cx+r*.12,cy+r*.12,cx,cy+r);x.quadraticCurveTo(cx-r*.12,cy+r*.12,cx-r,cy);x.quadraticCurveTo(cx-r*.12,cy-r*.12,cx,cy-r);x.fill()}
function drawBG(x,W,H,bg,bim){
  bg=bg||{k:'solid',c1:'#ffffff'};const k=bg.k||'solid',c1=bg.c1||'#ffffff',c2=bg.c2||c1,c3=bg.c3||c2;seed(97);const m=Math.min(W,H);
  x.save();x.fillStyle=c1;x.fillRect(0,0,W,H);
  if(k==='grad'){const a=(bg.ang==null?135:bg.ang)*Math.PI/180,dx=Math.cos(a)*W/2,dy=Math.sin(a)*H/2;const g=x.createLinearGradient(W/2-dx,H/2-dy,W/2+dx,H/2+dy);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g;x.fillRect(0,0,W,H)}
  else if(k==='mesh'){[[.15,.1,c2,.75],[.9,.2,c3,.7],[.2,.95,c3,.6],[.85,.9,c2,.7],[.5,.5,'#ffffff',.35]].forEach(([fx,fy,c,a])=>{const g=x.createRadialGradient(fx*W,fy*H,0,fx*W,fy*H,m*.75);g.addColorStop(0,alpha(c,a));g.addColorStop(1,alpha(c,0));x.fillStyle=g;x.fillRect(0,0,W,H)})}
  else if(k==='chrome'){const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,c1);g.addColorStop(.5,c2);g.addColorStop(1,c3);x.fillStyle=g;x.fillRect(0,0,W,H);
    const s=x.createLinearGradient(0,H*.3,W,H*.55);s.addColorStop(0,'rgba(255,255,255,0)');s.addColorStop(.5,'rgba(255,255,255,.45)');s.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=s;x.fillRect(0,0,W,H);
    x.fillStyle='#ffffff';for(let i=0;i<26;i++){x.globalAlpha=.5+rnd()*.5;star4(x,rnd()*W,rnd()*H,m*(.006+rnd()*.018))}x.globalAlpha=1}
  else if(k==='sunset'){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,c1);g.addColorStop(.6,c2);g.addColorStop(1,c3);x.fillStyle=g;x.fillRect(0,0,W,H);const r=x.createRadialGradient(W/2,H*.62,0,W/2,H*.62,m*.5);r.addColorStop(0,'rgba(255,255,255,.55)');r.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=r;x.fillRect(0,0,W,H)}
  else if(k==='rays'){x.translate(W/2,H*.42);for(let i=0;i<24;i++){if(!(i%2))continue;x.fillStyle=alpha(c2,.16);x.beginPath();x.moveTo(0,0);x.arc(0,0,m*1.8,i*Math.PI/12,(i+1)*Math.PI/12);x.fill()}x.setTransform(1,0,0,1,0,0)}
  else if(k==='dots'){x.fillStyle=alpha(c2,.3);const s=m*.07;for(let yy=s/2;yy<H+s;yy+=s)for(let xx=((yy/s)|0)%2?s:s/2;xx<W+s;xx+=s){x.beginPath();x.arc(xx,yy,m*.008,0,7);x.fill()}}
  else if(k==='polka'){x.fillStyle=alpha(c2,.22);const s=m*.16;for(let yy=s/2;yy<H+s;yy+=s)for(let xx=((yy/s)|0)%2?s:s/2;xx<W+s;xx+=s){x.beginPath();x.arc(xx,yy,m*.045,0,7);x.fill()}}
  else if(k==='confetti'){const cols=[c2,c3,'#ffffff',mixHex(c2,'#ffffff',.5)];for(let i=0;i<110;i++){x.save();x.translate(rnd()*W,rnd()*H);x.rotate(rnd()*6.3);x.fillStyle=cols[(rnd()*4)|0];x.globalAlpha=.55+rnd()*.4;const w=m*(.01+rnd()*.016);x.fillRect(-w,-w*.4,w*2,w*.8);x.restore()}}
  else if(k==='stars'){x.fillStyle=c2;for(let i=0;i<70;i++){x.globalAlpha=.35+rnd()*.6;star4(x,rnd()*W,rnd()*H,m*(.006+rnd()*.016))}x.globalAlpha=1}
  else if(k==='bokeh'){for(let i=0;i<30;i++){const cx=rnd()*W,cy=rnd()*H,r=m*(.04+rnd()*.14);const g=x.createRadialGradient(cx,cy,0,cx,cy,r);g.addColorStop(0,alpha(c2,.5));g.addColorStop(1,alpha(c2,0));x.fillStyle=g;x.fillRect(cx-r,cy-r,r*2,r*2)}}
  else if(k==='hearts'){x.fillStyle=alpha(c2,.3);for(let i=0;i<34;i++){const cx=rnd()*W,cy=rnd()*H,r=m*(.012+rnd()*.03);x.save();x.translate(cx,cy);x.rotate((rnd()-.5)*.8);x.scale(r/12,r/12);x.translate(-12,-12);x.fill(ICON.heart.p());x.restore()}}
  else if(k==='stripes'){x.translate(W/2,H/2);x.rotate(-Math.PI/5);x.fillStyle=alpha(c2,.16);const s=m*.11;for(let i=-24;i<24;i++)x.fillRect(i*s*2,-m*2,s,m*4);x.setTransform(1,0,0,1,0,0)}
  else if(k==='checker'){const s=m/8;x.fillStyle=alpha(c2,.9);for(let yy=0;yy<H/s+1;yy++)for(let xx=0;xx<W/s+1;xx++)if((xx+yy)%2)x.fillRect(xx*s,yy*s,s,s)}
  else if(k==='gridpaper'){x.strokeStyle=alpha(c3,.12);x.lineWidth=Math.max(1,m*.0016);const s=m*.045;x.beginPath();for(let xx=s;xx<W;xx+=s){x.moveTo(xx,0);x.lineTo(xx,H)}for(let yy=s;yy<H;yy+=s){x.moveTo(0,yy);x.lineTo(W,yy)}x.stroke();grain(x,W,H,.06)}
  else if(k==='groovy'){const cx=W/2,cy=bg.cy!=null?bg.cy*H:H*.42;const cols=[c2,c3,mixHex(c2,c1,.45),mixHex(c3,c1,.4)];for(let i=7;i>=0;i--){x.fillStyle=i===0?c1:cols[i%4];x.beginPath();x.arc(cx,cy,m*(.26+i*.075),0,7);x.fill()}}
  else if(k==='neon'){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,c1);g.addColorStop(1,mixHex(c1,c2,.25));x.fillStyle=g;x.fillRect(0,0,W,H);
    x.strokeStyle=alpha(c2,.35);x.lineWidth=Math.max(1,m*.002);const hy=H*.68;x.beginPath();for(let i=-12;i<=12;i++){x.moveTo(W/2+i*m*.02,hy);x.lineTo(W/2+i*m*.25,H)}for(let j=0;j<9;j++){const yy=hy+(H-hy)*Math.pow(j/8,1.8);x.moveTo(0,yy);x.lineTo(W,yy)}x.stroke();
    x.fillStyle='#ffffff';for(let i=0;i<40;i++){x.globalAlpha=.2+rnd()*.5;x.beginPath();x.arc(rnd()*W,rnd()*hy,m*.002*(1+rnd()*2),0,7);x.fill()}x.globalAlpha=1}
  else if(k==='blobs'){[[.1,.12,.22,c2],[.92,.08,.18,c3],[.95,.75,.25,c2],[.05,.85,.2,c3]].forEach(([fx,fy,r,c])=>{x.fillStyle=alpha(c,.55);x.save();x.translate(fx*W,fy*H);x.scale(m*r/50,m*r/50);x.fill(new Path2D(BLOB));x.restore()});
    x.fillStyle=alpha(c2,.35);const s=m*.12;for(let yy=s/2;yy<H+s;yy+=s)for(let xx=((yy/s)|0)%2?s:s/2;xx<W+s;xx+=s){x.beginPath();x.arc(xx,yy,m*.008,0,7);x.fill()}}
  else if(k==='floral'){x.fillStyle=alpha(c2,.32);x.strokeStyle=alpha(c2,.5);x.lineWidth=m*.004;const leaf=(cx,cy,r,a)=>{x.save();x.translate(cx,cy);x.rotate(a);x.beginPath();x.moveTo(0,0);x.bezierCurveTo(r*.5,-r*.55,r*1.2,-r*.35,r*1.5,0);x.bezierCurveTo(r*1.2,r*.35,r*.5,r*.55,0,0);x.fill();x.restore()};
    const branch=(cx,cy,a,n)=>{for(let i=0;i<n;i++){leaf(cx+Math.cos(a)*i*m*.075,cy+Math.sin(a)*i*m*.075,m*.07,a-.9);leaf(cx+Math.cos(a)*(i+.5)*m*.075,cy+Math.sin(a)*(i+.5)*m*.075,m*.07,a+.9)}};
    branch(-m*.02,H*.12,.45,5);branch(W+m*.02,H*.9,Math.PI+.45,5);branch(W*.98,-m*.02,2.2,4);branch(W*.02,H*1.02,-1,4)}
  else if(k==='elegant'){if(bg.c2){const p=m*.04;x.strokeStyle=c2;x.lineWidth=m*.005;x.strokeRect(p,p,W-2*p,H-2*p);x.lineWidth=m*.0018;x.strokeRect(p*1.45,p*1.45,W-2.9*p,H-2.9*p);
    x.fillStyle=c2;[[p*1.45,p*1.45],[W-p*1.45,p*1.45],[p*1.45,H-p*1.45],[W-p*1.45,H-p*1.45]].forEach(([cx,cy])=>{x.save();x.translate(cx,cy);x.rotate(Math.PI/4);x.fillRect(-m*.008,-m*.008,m*.016,m*.016);x.restore()})}}
  else if(k==='paper'){x.fillStyle=c1;x.fillRect(0,0,W,H);grain(x,W,H,.08)}
  else if(window.PBX)PBX.bg(x,W,H,bg,c1,c2,c3);
  if(bg.img&&bim){const im=bim;const s=Math.max(W/im.width,H/im.height);x.save();if(bg.ia!=null)x.globalAlpha=bg.ia;const fl=[bg.blur?'blur('+Math.round(m*bg.blur*.03)+'px)':'',bg.iflt&&FILTERS[bg.iflt]||''].join(' ').trim();if(fl)x.filter=fl;x.drawImage(im,(W-im.width*s)/2,(H-im.height*s)/2,im.width*s,im.height*s);x.restore();if(bg.dim){x.fillStyle='rgba(0,0,0,'+bg.dim+')';x.fillRect(0,0,W,H)}}
  x.restore();
}
let grainC=null;function grain(x,W,H,a){if(!grainC){grainC=document.createElement('canvas');grainC.width=grainC.height=160;const g=grainC.getContext('2d');const d=g.createImageData(160,160);seed(7);for(let i=0;i<d.data.length;i+=4){const v=rnd()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)}
  x.save();x.globalAlpha=a;x.globalCompositeOperation='overlay';const p=x.createPattern(grainC,'repeat');x.fillStyle=p;const sc=Math.max(1,Math.min(W,H)/700);x.scale(sc,sc);x.fillRect(0,0,W/sc,H/sc);x.restore()}
function drawFX(x,W,H,fx){if(!fx)return;const m=Math.min(W,H);if(window.PBX)PBX.fxPre(x,W,H,fx);
  if(fx.leak===1||fx.leak===true){const g=x.createRadialGradient(W*.95,H*.05,0,W*.95,H*.05,m*.9);g.addColorStop(0,'rgba(255,150,60,.55)');g.addColorStop(.5,'rgba(255,80,120,.18)');g.addColorStop(1,'rgba(255,80,120,0)');x.save();x.globalCompositeOperation='screen';x.fillStyle=g;x.fillRect(0,0,W,H);x.restore()}
  if(fx.vig){const g=x.createRadialGradient(W/2,H/2,m*.35,W/2,H/2,Math.hypot(W,H)*.6);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,'+(.55*fx.vig)+')');x.fillStyle=g;x.fillRect(0,0,W,H)}
  if(fx.grain)grain(x,W,H,.35*fx.grain);if(window.PBX)PBX.fxPost(x,W,H,fx)}

/* ---------- icons (24 × 24, filled unless s:1) ---------- */
function polyStar(n,r1,r2){let d='';for(let i=0;i<n*2;i++){const r=i%2?r2:r1,a=-Math.PI/2+i*Math.PI/n;d+=(i?'L':'M')+(12+Math.cos(a)*r).toFixed(2)+' '+(12+Math.sin(a)*r).toFixed(2)}return d+'Z'}
function flower(){let d='';for(let i=0;i<6;i++){const a=i*Math.PI/3,cx=12+Math.cos(a)*5.5,cy=12+Math.sin(a)*5.5;d+='M'+(cx+4).toFixed(2)+' '+cy.toFixed(2)+'a4 4 0 1 0-8 0a4 4 0 1 0 8 0'}return d+'M15 12a3 3 0 1 0-6 0a3 3 0 1 0 6 0'}
function sun(){let d='M17 12a5 5 0 1 0-10 0a5 5 0 1 0 10 0';for(let i=0;i<8;i++){const a=i*Math.PI/4,c=Math.cos(a),s=Math.sin(a),px=-s,py=c;d+='M'+(12+c*7.5+px*1.2).toFixed(2)+' '+(12+s*7.5+py*1.2).toFixed(2)+'L'+(12+c*11).toFixed(2)+' '+(12+s*11).toFixed(2)+'L'+(12+c*7.5-px*1.2).toFixed(2)+' '+(12+s*7.5-py*1.2).toFixed(2)+'Z'}return d}
const BLOB='M27 -38C38 -31 47 -20 49 -6C51 9 45 24 33 35C21 46 4 52 -12 49C-28 46 -42 34 -47 18C-52 2 -48 -16 -37 -29C-26 -42 -9 -48 6 -48C15 -48 20 -43 27 -38Z';
const IC={
 heart:'M12 21.3s-7.6-4.6-9.7-9.4C.8 8.4 3 4.4 6.7 4.4c2.1 0 3.6 1.2 5.3 3.1 1.7-1.9 3.2-3.1 5.3-3.1 3.7 0 5.9 4 4.4 7.5-2.1 4.8-9.7 9.4-9.7 9.4z',
 star:polyStar(5,11,4.6),sparkle:'M12 0C12.8 7 17 11.2 24 12 17 12.8 12.8 17 12 24 11.2 17 7 12.8 0 12 7 11.2 11.2 7 12 0Z',
 burst:polyStar(14,11.5,8.5),cross:'M10 1.5h4v6h6v4h-6V22.5h-4V11.5H4v-4h6z',crown:'M2 18 4 6.5l5 5.5 3-8 3 8 5-5.5L22 18zM3 19.5h18V22H3z',
 music:'M9 3v11.3A3.5 3.5 0 1 0 11 17.5V8h7v6.3A3.5 3.5 0 1 0 20 17.5V3z',sun:sun(),moon:'M15 2a10 10 0 1 0 7 17A8 8 0 0 1 15 2z',
 cloud:'M7 19.5a5 5 0 0 1-.6-10A7 7 0 0 1 19.6 10a4.8 4.8 0 0 1-1.1 9.5z',flower:flower(),leaf:'M4 21C3 9 10 3 21 3c0 11-6 18-17 18z',
 balloon:'M12 1.5c4 0 7 3.2 7 7.5 0 4.6-3.6 8.5-7 8.5S5 13.6 5 9c0-4.3 3-7.5 7-7.5zM10.6 17.4h2.8l-.6 1.6h-1.6zM11.6 19h.8v4h-.8z',
 gift:'M3 8.5h18v4H3zM4 13.5h16V22H4zM12 8C9 8 6.5 7.2 7 4.8 7.5 2.4 10.5 3.4 12 8c1.5-4.6 4.5-5.6 5-3.2.5 2.4-2 3.2-5 3.2z',
 ring:'M12 7.5a7.2 7.2 0 1 0 .01 0zM12 10a4.7 4.7 0 1 1-.01 0zM8.6 1.5h6.8L17.2 4 12 7 6.8 4z',diamond:'M6 3h12l4 6-10 12.5L2 9z',
 bolt:'M13.5 1 4 14h7l-1.5 9L19 10h-7z',drop:'M12 1.5s7.5 8.3 7.5 13.5a7.5 7.5 0 0 1-15 0C4.5 9.8 12 1.5 12 1.5z',
 flame:'M12 1.5c1.2 4.2 6.5 6.3 6.5 12.5a6.5 6.5 0 0 1-13 0c0-3.2 2-5.2 3.2-6.2 0 2.1 1 3.2 2.1 3.2 0-4.2-1.1-6.3 1.2-9.5z',
 bubble:'M4 3.5h16a2 2 0 0 1 2 2V16a2 2 0 0 1-2 2h-9.5L5 22.5V18H4a2 2 0 0 1-2-2V5.5a2 2 0 0 1 2-2z',check:'M9 16.6 4.6 12.2l-1.8 1.8L9 20.2 21.2 8l-1.8-1.8z',
 smile:'M12 1.5a10.5 10.5 0 1 0 .01 0zM8.6 7.6a1.6 1.6 0 1 0 .01 0zM15.4 7.6a1.6 1.6 0 1 0 .01 0zM6.8 13.2h10.4a5.2 5.2 0 0 1-10.4 0z',
 church:'M11 .5h2v3h2.6v2H13v2.6l7 5V23h-6v-5a2 2 0 0 0-4 0v5H4V13.1l7-5V5.5H8.4v-2H11z',book:'M2.5 4.5h7a2.5 2.5 0 0 1 2.5 2.5v14a2.3 2.3 0 0 0-2.3-2H2.5zM21.5 4.5h-7A2.5 2.5 0 0 0 12 7v14a2.3 2.3 0 0 1 2.3-2h7.2z',
 cake:'M4 12h16v9H4zM2.5 21h19v1.5h-19zM7 7.5h2V11H7zM11 7.5h2V11h-2zM15 7.5h2V11h-2zM8 3.5c.9 1 .9 2.2 0 2.8-.9-.6-.9-1.8 0-2.8zM12 3.5c.9 1 .9 2.2 0 2.8-.9-.6-.9-1.8 0-2.8zM16 3.5c.9 1 .9 2.2 0 2.8-.9-.6-.9-1.8 0-2.8z',
 cap:'M12 3 1 8l11 5 9-4.1V15h2V8zM5 11.4V15c0 2 3.1 4 7 4s7-2 7-4v-3.6l-7 3.2z',camera:'M4 6.5h3l2-3h6l2 3h3a2 2 0 0 1 2 2V18a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8.5a2 2 0 0 1 2-2zM12 8.3a4.4 4.4 0 1 0 .01 0z',
 dove:'M2 13c3-.5 5.5-2.5 7-5.5 1-2 2.6-3.5 5-3.5 1.8 0 3 1 3.6 2.2L22 7l-3.6 1.6c.2 3.8-2 7.6-6.4 9.4-2.6 1-5.7 1-8.2.2 2-1 3.4-2.2 4.2-3.6C6 15.1 3.8 14.5 2 13z',
 hands:'M11 22V9.8L8.6 3.6c-.4-1 .9-1.7 1.6-.8L13 7v15zM13 22V9.8l2.4-6.2c.4-1-.9-1.7-1.6-.8L11 7v15zM6 22l2.5-8L11 12v10zM18 22l-2.5-8L13 12v10z',
 candle:'M9 9h6v13H9zM12 1.5c1.5 2 2.2 3.2 2.2 4.4A2.2 2.2 0 0 1 12 8a2.2 2.2 0 0 1-2.2-2.1c0-1.2.7-2.4 2.2-4.4z',
 /* doodles (stroked) */
 heartline:{s:1,d:'M12 20.5s-7.3-4.4-9.2-8.9C1.4 8.3 3.4 4.8 6.8 4.8c2 0 3.4 1.1 5.2 3 1.8-1.9 3.2-3 5.2-3 3.4 0 5.4 3.5 4 6.8-1.9 4.5-9.2 8.9-9.2 8.9z'},
 starline:{s:1,d:polyStar(5,10.5,4.4)},sparkline:{s:1,d:'M12 2v6M12 16v6M2 12h6M16 12h6M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3'},
 swirl:{s:1,d:'M3 19c3-9 10-13 15-9 2.4 2 1.2 5.6-1.8 5.2-3-.4-3.2-4.6.2-6.8C19 6.5 21 5 22 4M22 4l-4.2.3M22 4l-.6 4.2'},
 underline:{s:1,d:'M2 15c4-3 8-3 10 0s7 2 10-1'},circline:{s:1,d:'M12 4c6 0 10 3 10 7.5S17 19.5 11 19.5 2 16.5 2 12 6 4 13 4.5c3 .2 5 1.3 6.5 2.5'},
 arrowline:{s:1,d:'M3 12h17M14 6l6 6-6 6'},musicline:{s:1,d:'M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z'},
 sunline:{s:1,d:'M12 7a5 5 0 1 0 .01 0M12 1v3M12 20v3M1 12h3M20 12h3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1'},
 waveline:{s:1,d:'M1 12c2.5-4 5-4 7.3 0s4.9 4 7.4 0 5-4 7.3 0'},crossline:{s:1,d:'M12 2v20M5 8h14'}
};
const ICON={};Object.keys(IC).forEach(k=>{const v=IC[k];const d=typeof v==='string'?v:v.d;let p=null;ICON[k]={s:typeof v==='object'&&v.s?1:0,d,p:()=>p||(p=new Path2D(d))}});
const EVENODD={ring:1,smile:1,camera:1};
const ICON_GROUPS={faith:['cross','church','book','dove','hands','candle','crown','sun','crossline'],party:['star','sparkle','burst','balloon','gift','cake','cap','music','camera','diamond','bolt','check'],
  love:['heart','ring','flower','leaf','drop','flame','moon','cloud','smile','bubble'],doodle:['heartline','starline','sparkline','swirl','underline','circline','arrowline','musicline','sunline','waveline']};
const EMOJI={party:'🎉🎂🎈🎁🥳🎊🧁🍰🪅🎆✨🌟⭐💫🏆🥇🎓📜💼👑',love:'💖💕💗💞💝❤️🧡💛💚💙💜🤍🫶🥰😍💐🌹🌷💍',faith:'🙏✝️⛪🕊️📖🕯️😇🙌🌈☀️🌅🌿🍃',cute:'🧸🐣🐻🐰🦋🌸🌼🍓🍭🍩🐥🦄🍀🐶🐱',vibes:'😎🔥💯👏🤩🥹😂💪🫡✌️📸🎶🎤🎸🎹🍕🍜☕🧋'};

/* ---------- shapes for photo frames and decorations ---------- */
function framePath(x,shape,w,h,r){const hw=w/2,hh=h/2,m=Math.min(w,h);x.beginPath();
  if(shape==='circle')x.ellipse(0,0,hw,hh,0,0,Math.PI*2);
  else if(shape==='round')x.roundRect(-hw,-hh,w,h,m*(r==null?.08:r));
  else if(shape==='arch'){x.moveTo(-hw,hh);x.lineTo(-hw,-hh+hw);x.ellipse(0,-hh+hw,hw,Math.min(hw,hh),0,Math.PI,0);x.lineTo(hw,hh);x.closePath()}
  else if(shape==='heart'){const s=[w/24,h/22.5];const P=(px,py)=>[-hw+px*s[0],-hh+(py-1.2)*s[1]];
    let a=P(12,21.3);x.moveTo(a[0],a[1]);const B=(c1,c2,e)=>{const p1=P(...c1),p2=P(...c2),p3=P(...e);x.bezierCurveTo(p1[0],p1[1],p2[0],p2[1],p3[0],p3[1])};
    B([12,21.3],[4.4,16.7],[2.3,11.9]);B([.8,8.4],[3,4.4],[6.7,4.4]);B([8.8,4.4],[10.3,5.6],[12,7.5]);B([13.7,5.6],[15.2,4.4],[17.3,4.4]);B([21,4.4],[23.2,8.4],[21.7,11.9]);B([19.6,16.7],[12,21.3],[12,21.3]);x.closePath()}
  else if(shape==='blob'){const p=new Path2D();const M=new DOMMatrix().scale(w/100,h/100);p.addPath(new Path2D(BLOB),M);return p}
  else if(shape==='star'){const n=8;for(let i=0;i<n*2;i++){const rr=i%2?.82:1,a=-Math.PI/2+i*Math.PI/n;const px=Math.cos(a)*hw*rr,py=Math.sin(a)*hh*rr;i?x.lineTo(px,py):x.moveTo(px,py)}x.closePath()}
  else if(shape==='hex'){for(let i=0;i<6;i++){const a=i*Math.PI/3;const px=Math.cos(a)*hw,py=Math.sin(a)*hh;i?x.lineTo(px,py):x.moveTo(px,py)}x.closePath()}
  else x.rect(-hw,-hh,w,h);
  return null}
/* cutout photos: the person pops out above the top of a circle, arch or rounded frame */
const POPX=.42;
const cutOf=(IMG,k)=>!!(IMG&&IMG._meta&&IMG._meta[k]&&IMG._meta[k].cut);
function popPath(shape,w,h,ext,r){const p=new Path2D(),hw=w/2,hh=h/2,m=Math.min(w,h);
  if(shape==='circle')p.ellipse(0,0,hw,hh,0,0,Math.PI*2);
  else if(shape==='arch'){p.moveTo(-hw,hh);p.lineTo(-hw,-hh+hw);p.ellipse(0,-hh+hw,hw,Math.min(hw,hh),0,Math.PI,0);p.lineTo(hw,hh);p.closePath()}
  else if(shape==='round')p.roundRect(-hw,-hh,w,h,m*(r==null?.08:r));
  else p.rect(-hw,-hh,w,h);
  p.rect(-hw,-hh-ext,w,hh+ext);return p}
/* draw a cut-out photo with a solid outline that follows the person; kept in a small cache so dragging stays smooth */
const CUT=new Map();const IMID=new WeakMap();let imN=0;
function cutDraw(x,im,c,ow,oc){const t=x.getTransform();let k=Math.max(.1,Math.hypot(t.a,t.b));const mx=Math.max(c.dw,c.dh)*k;if(mx>1500)k*=1500/mx;k=Math.pow(2,Math.round(Math.log2(k)*6)/6);
  const pw=Math.max(4,Math.round(c.dw*k)),ph=Math.max(4,Math.round(c.dh*k)),o=ow>0?Math.max(1,Math.round(ow*k)):0,pad=o+2;
  if(!IMID.has(im))IMID.set(im,++imN);const key=[IMID.get(im),pw,ph,o,oc||''].join('|');let sp=CUT.get(key);
  if(!sp){sp=document.createElement('canvas');sp.width=pw+pad*2;sp.height=ph+pad*2;const g=sp.getContext('2d');
    if(o){const sil=document.createElement('canvas');sil.width=pw;sil.height=ph;const s=sil.getContext('2d');s.drawImage(im,0,0,pw,ph);s.globalCompositeOperation='source-in';s.fillStyle=oc||'#ffffff';s.fillRect(0,0,pw,ph);
      const n=Math.max(16,Math.min(48,o*2));for(let i=0;i<n;i++){const a=i/n*Math.PI*2;g.drawImage(sil,pad+Math.cos(a)*o,pad+Math.sin(a)*o)}
      for(let r=o*.66;r>=1;r-=Math.max(1,o/3))for(let i=0;i<12;i++){const a=i/12*Math.PI*2+.26;g.drawImage(sil,pad+Math.cos(a)*r,pad+Math.sin(a)*r)}}
    g.drawImage(im,pad,pad,pw,ph);if(CUT.size>16)CUT.clear();CUT.set(key,sp)}
  x.drawImage(sp,-c.cx*c.dw-pad/k,-c.cy*c.dh-pad/k,sp.width/k,sp.height/k)}
function clipFrame(x,shape,w,h,r){const p=framePath(x,shape,w,h,r);if(p)x.clip(p);else x.clip()}
function fillFrame(x,shape,w,h,r){const p=framePath(x,shape,w,h,r);if(p)x.fill(p);else x.fill()}
function strokeFrame(x,shape,w,h,r){const p=framePath(x,shape,w,h,r);if(p)x.stroke(p);else x.stroke()}

/* ---------- photo cover with crop {z,cx,cy} (cx,cy = image point at the frame centre, 0..1) ---------- */
function cropFor(im,w,h,c,meta){c=c||{};let z=c.z,cx=c.cx,cy=c.cy;
  if(z==null){z=1;if(meta&&meta.face){const f=meta.face;const s0=Math.max(w/im.width,h/im.height);const faceH=f.h*im.height*s0;const want=h*(meta.full?.3:.48);z=Math.max(1,Math.min(2.6,want/faceH));z=Math.min(z,Math.max(1,w*.82/(f.w*im.width*s0)));cx=f.x+f.w/2;cy=f.y+f.h*(meta.full?.75:.6)}
    else{cx=.5;cy=im.height>im.width*1.1?.4:.5}}
  if(cx==null)cx=.5;if(cy==null)cy=.5;
  const s=Math.max(w/im.width,h/im.height)*z;const dw=im.width*s,dh=im.height*s;
  const hx=w/2/dw,hy=h/2/dh;cx=Math.max(hx,Math.min(1-hx,cx));cy=Math.max(hy,Math.min(1-hy,cy));
  return{z,cx,cy,s,dw,dh}}
const FILTERS={none:'',bw:'grayscale(1) contrast(1.08)',warm:'sepia(.28) saturate(1.25) brightness(1.03)',cool:'saturate(1.1) hue-rotate(-12deg) brightness(1.02)',fade:'contrast(.88) brightness(1.08) saturate(.8)',vivid:'saturate(1.45) contrast(1.08)',vintage:'sepia(.5) contrast(.95) brightness(1.05) saturate(.9)'};

/* ---------- text layout ---------- */
function fontStr(L,fs){return(L.it?'italic ':'')+(L.fw||400)+' '+fs+'px "'+(L.font||'Outfit')+'",system-ui,sans-serif'}
function wrapLines(x,text,maxW){const out=[];String(text||'').split(/\n/).forEach(par=>{const ws=par.split(/\s+/).filter(Boolean);if(!ws.length){out.push('');return}let line='';ws.forEach(wd=>{const t=line?line+' '+wd:wd;if(x.measureText(t).width<=maxW||!line)line=t;else{out.push(line);line=wd}});out.push(line)});
  /* break words longer than the box */
  return out}
function setLS(x,v){try{x.letterSpacing=(v||0)+'px'}catch(e){}}
function layoutText(x,L,str){const txt=L.up?String(str).toLocaleUpperCase():String(str);const lh=L.lh||1.15;const pad=L.bgc&&L.bgm!=='line'?L.fs*.35:0;
  let fs=L.fs;const minFs=Math.max(6,L.fs*.3);let lines,width;
  for(let i=0;i<40;i++){x.font=fontStr(L,fs);setLS(x,(L.ls||0)*fs);const inner=Math.max(10,L.w-pad*2-(L.bgm==='line'?fs*.6:0));lines=wrapLines(x,txt,inner);width=Math.max(...lines.map(l=>x.measureText(l).width),0);
    const hh=lines.length*fs*lh+pad*2;const tooWide=width>inner*1.001;if((hh<=L.h&&!tooWide)||fs<=minFs)break;fs=Math.max(minFs,fs*.93)}
  return{lines,fs,lh,pad,txt}}
function drawText(x,L,str){if(!String(str).trim())return;if(window.PBX)PBX.font(L.font);const T=layoutText(x,L,str);const{lines,fs,lh,pad}=T;x.font=fontStr(L,fs);setLS(x,(L.ls||0)*fs);x.textBaseline='middle';
  const al=L.al||'center';x.textAlign=al;const tot=lines.length*fs*lh;let y0=-tot/2+fs*lh/2;const ax=al==='left'?-L.w/2+pad:al==='right'?L.w/2-pad:0;
  if(L.bgc&&L.bgm!=='line'){const ww=Math.max(...lines.map(l=>x.measureText(l).width))+pad*2;const bx=al==='left'?-L.w/2:al==='right'?L.w/2-ww:-ww/2;x.fillStyle=L.bgc;x.beginPath();x.roundRect(bx,-tot/2-pad,ww,tot+pad*2,(L.bgr==null?.5:L.bgr)*fs*1.2);x.fill()}
  if(L.bgc&&L.bgm==='line'){x.fillStyle=L.bgc;lines.forEach((l,i)=>{if(!l)return;const ww=x.measureText(l).width+fs*.6;const y=y0+i*fs*lh;const bx=al==='left'?ax-fs*.3:al==='right'?ax-ww+fs*.3:-ww/2;x.beginPath();x.roundRect(bx,y-fs*lh/2-1,ww,fs*lh+2,fs*.22);x.fill()})}
  if(window.PBX&&(L.te||L.gf||(L.curve&&Math.abs(L.curve)>.02))){PBX.lines(x,L,lines,ax,y0,fs,lh);setLS(x,0);return}
  const glow=L.glow;const ts=L.tsh;
  lines.forEach((l,i)=>{const y=y0+i*fs*lh;
    if(ts){x.save();x.fillStyle=ts.c;x.fillText(l,ax+ts.x*fs,y+ts.y*fs);x.restore()}
    if(L.st){x.save();x.lineJoin='round';x.lineWidth=L.st*fs;x.strokeStyle=L.sc||'#000';x.strokeText(l,ax,y);x.restore()}
    x.save();if(glow){x.shadowColor=glow;x.shadowBlur=fs*.45}else if(L.sh){x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=fs*.18;x.shadowOffsetY=fs*.05}
    x.fillStyle=L.col||'#000';x.fillText(l,ax,y);if(glow){x.shadowBlur=fs*.15;x.fillText(l,ax,y)}x.restore()});
  setLS(x,0)}

/* ---------- token text ---------- */
function resolve(s,D){return String(s||'').replace(/\{(\w+)\}/g,(m,k)=>D[k]!=null?D[k]:'').replace(/[ \t]+\n/g,'\n').trim()}

/* ---------- layers ---------- */
function initials(n){const w=String(n||'').replace(/\b(at|and|&|ng|ni)\b/gi,' ').split(/\s+/).filter(Boolean);if(!w.length)return'♥';return(w[0][0]+(w.length>1?w[w.length-1][0]:'')).toUpperCase()}
function drawLayer(x,L,D,IMG,opt){if(L.hidden)return;x.save();x.translate(L.x,L.y);if(L.rot)x.rotate(L.rot*Math.PI/180);x.globalAlpha=L.op==null?1:L.op;
  const w=L.w,h=L.h;
  if(L.type==='photo'){const im=IMG[L.img];const ph=L.shape==='polaroid'||L.shape==='snap';
    if(!im&&L.img==='logo'){x.restore();return}
    if(!im&&L.opt&&!opt.preview){x.restore();return}
    let iw=w,ih=h,oy=0,shape=L.shape||'rect';
    const cut=!!im&&L.img!=='logo'&&cutOf(IMG,L.img),free=shape==='cut',pop=cut&&!!L.pop&&!ph&&!free,ext=pop?h*POPX:0,ow=cut&&L.ol?L.ol*Math.min(w,h):0;
    if(free)shape='rect';
    if(ph){const b=Math.min(w,h)*.06;iw=w-b*2;ih=L.shape==='polaroid'?h-b-Math.min(w,h)*.2:h-b*2;oy=L.shape==='polaroid'?-(h-ih)/2+b:0;
      x.save();x.shadowColor='rgba(0,0,0,.28)';x.shadowBlur=Math.min(w,h)*.05;x.shadowOffsetY=Math.min(w,h)*.015;x.fillStyle=L.pc||'#ffffff';x.fillRect(-w/2,-h/2,w,h);x.restore();shape='rect'}
    else if(free&&cut){}
    else if(L.sh||L.glow){x.save();x.shadowColor=L.glow||'rgba(0,0,0,.35)';x.shadowBlur=Math.min(w,h)*(L.glow?.12:.06);x.shadowOffsetY=L.glow?0:Math.min(w,h)*.02;x.fillStyle=L.bw?L.bc:(im?(cut?(L.bk||L.mc1||'#ffffff'):'#000'):'#888');fillFrame(x,shape,w+(L.bw||0)*2,h+(L.bw||0)*2,L.r);x.restore()}
    if(L.bw&&!ph&&!(free&&cut)){x.save();x.fillStyle=L.bc||'#fff';fillFrame(x,shape,w+L.bw*2,h+L.bw*2,L.r);x.restore()}
    const ring=()=>{if(L.bw&&L.ring){x.save();x.translate(0,oy);x.lineWidth=L.ring;x.strokeStyle=L.rc||L.bc;strokeFrame(x,shape,iw+L.bw*2+L.ring*2.2,ih+L.bw*2+L.ring*2.2,L.r);x.restore()}
      if(L.or&&!(free&&cut)){const o=L.or,m=Math.min(w,h);x.save();x.translate((o.dx||0)*m,(o.dy||0)*m+oy);x.lineWidth=Math.max(1,(o.w||.012)*m);x.strokeStyle=o.c||'#ffffff';const k=o.s||1.08;strokeFrame(x,shape,iw*k,ih*k,L.r);x.restore()}};
    if(pop)ring();
    x.save();x.translate(0,oy);
    if(pop)x.clip(popPath(shape,iw,ih,ext,L.r));
    else if(free&&cut){x.beginPath();x.rect(-iw/2-ow,-ih/2-ow,iw+ow*2,ih+ow*2);x.clip()}
    else clipFrame(x,shape,iw,ih,L.r);
    if(im){if(L.img==='logo'&&L.fit==='contain'){const s=Math.min(iw/im.width,ih/im.height);x.drawImage(im,-im.width*s/2,-im.height*s/2,im.width*s,im.height*s)}
      else{if(cut&&!free){x.fillStyle=L.bk||L.mc1||'#ffffff';fillFrame(x,shape,iw,ih,L.r)}
        const c=cropFor(im,iw,ih+ext,L.crop,Object.assign({full:iw*ih>D._W*D._H*.5},IMG._meta&&IMG._meta[L.img]));
        x.save();if(ext)x.translate(0,-ext/2);if(L.flt&&FILTERS[L.flt])x.filter=FILTERS[L.flt];if(L.fl){x.scale(-1,1)}
        if(cut&&free&&L.sh){x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=Math.min(w,h)*.05;x.shadowOffsetY=Math.min(w,h)*.02}
        if(cut&&(ow||(free&&L.sh)))cutDraw(x,im,c,ow,L.oc||'#ffffff');else x.drawImage(im,-c.cx*c.dw,-c.cy*c.dh,c.dw,c.dh);
        x.restore();x.filter='none';
        /* this design wants the person cut out: say how, on the screen only */
        if(opt.preview&&opt.cutHint&&!cut&&(L.pop||free)){const bs=Math.max(18,Math.min(iw,ih)*.12);let fz=bs*.46;const lab=opt.cutHint;x.font='600 '+fz+'px Outfit,sans-serif';x.textAlign='center';x.textBaseline='middle';const sq=free||shape==='rect'||shape==='round';const cy=sq?ih/2-bs*.9:ih*.26;let tw=x.measureText(lab).width;const mxw=iw*(sq?.92:.78)-bs*.8;if(tw>mxw){fz*=mxw/tw;tw=mxw;x.font='600 '+fz+'px Outfit,sans-serif'}const bw=tw+bs*.8;x.fillStyle='rgba(0,0,0,.6)';x.beginPath();x.roundRect(-bw/2,cy-bs*.55,bw,bs*1.1,bs*.55);x.fill();x.fillStyle='#fff';x.fillText(lab,0,cy)}}}
    else{/* empty frame: a monogram so the card still looks finished */const g=x.createLinearGradient(-iw/2,-ih/2,iw/2,ih/2);g.addColorStop(0,L.mc1||'#e9dcc0');g.addColorStop(1,L.mc2||'#c9b07a');x.fillStyle=g;x.fillRect(-iw/2,-ih/2,iw,ih);
      x.fillStyle=inkOn(L.mc1||'#e9dcc0');x.globalAlpha*=.85;x.textAlign='center';x.textBaseline='middle';const fs=Math.min(iw,ih)*.34;x.font='700 '+fs+'px "Playfair Display",serif';x.fillText(initials(D.name),0,fs*.04);
      if(opt.preview){x.globalAlpha=1;const bs=Math.max(18,Math.min(iw,ih)*.14);let fz=bs*.5;const lab=opt.addPhoto||'+ Photo';x.font='600 '+fz+'px Outfit,sans-serif';let tw=x.measureText(lab).width;const mx=iw*.9-bs*.8;if(tw>mx){fz*=mx/tw;tw=mx;x.font='600 '+fz+'px Outfit,sans-serif'}const bw=tw+bs*.8;x.fillStyle='rgba(0,0,0,.55)';x.beginPath();x.roundRect(-bw/2,ih/2-bs*1.45,bw,bs*1.1,bs*.55);x.fill();x.fillStyle='#fff';x.fillText(lab,0,ih/2-bs*.9)}}
    x.restore();
    if(!pop)ring();
    if(L.tape){x.save();x.translate(0,-h/2);x.rotate((L.tapeRot||3)*Math.PI/180);x.fillStyle=L.tape;const tw=w*.36,th=Math.min(w,h)*.09;x.fillRect(-tw/2,-th/2,tw,th);x.restore()}}
  else if(L.type==='text'){drawText(x,L,resolve(L.text,D))}
  else if(L.type==='icon'){if(L.lib&&window.PBX)PBX.icon(x,L);else if(L.emo){const fs=Math.min(w,h)*.92;x.font=fs+'px "Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillStyle='#000';x.scale(w/Math.min(w,h),h/Math.min(w,h));x.fillText(L.emo,0,fs*.06)}
    else{const ic=ICON[L.ic];if(ic){x.scale(w/24,h/24);x.translate(-12,-12);if(L.glow){x.shadowColor=L.glow;x.shadowBlur=6}if(ic.s){x.lineWidth=L.sw||1.8;x.lineCap='round';x.lineJoin='round';x.strokeStyle=L.col||'#000';x.stroke(ic.p())}else{x.fillStyle=L.col||'#000';x.fill(ic.p(),EVENODD[L.ic]?'evenodd':'nonzero')}}}}
  else if(L.type==='shape'){const k=L.k;x.fillStyle=L.fill||'#000';x.strokeStyle=L.stroke||L.fill||'#000';x.lineWidth=L.sw||Math.min(w,h)*.04;
    if(window.PBX&&PBX.shape(x,L)){}
    else if(k==='rect'||k==='round'||k==='circle'||k==='arch'||k==='heart'||k==='blob'||k==='star'||k==='hex'){if(L.fill!=='none')fillFrame(x,k,w,h,L.r);if(L.stroke&&L.sw)strokeFrame(x,k,w,h,L.r)}
    else if(k==='line'){x.fillRect(-w/2,-h/2,w,h)}
    else if(k==='burst'){x.scale(w/24,h/24);x.translate(-12,-12);x.fill(ICON.burst.p())}
    else if(k==='tape'){const z=h*.25,n=Math.max(3,Math.round(h/ (h*.25)));x.beginPath();x.moveTo(-w/2,-h/2);x.lineTo(w/2,-h/2);for(let i=0;i<n;i++){x.lineTo(w/2-(i%2?0:z*.6),-h/2+(i+1)*h/n)}x.lineTo(-w/2,h/2);for(let i=0;i<n;i++){x.lineTo(-w/2+(i%2?0:z*.6),h/2-(i+1)*h/n)}x.closePath();x.fill()}
    else if(k==='scrim'){const g=x.createLinearGradient(0,-h/2,0,h/2);const c=L.fill||'#000';const a0=L.a0==null?0:L.a0,a1=L.a1==null?.8:L.a1;g.addColorStop(0,alpha(c,a0));g.addColorStop(1,alpha(c,a1));x.fillStyle=g;x.fillRect(-w/2,-h/2,w,h)}
    else if(k==='banner'){const n=h*.45;x.beginPath();x.moveTo(-w/2,-h/2);x.lineTo(w/2,-h/2);x.lineTo(w/2-n,0);x.lineTo(w/2,h/2);x.lineTo(-w/2,h/2);x.lineTo(-w/2+n,0);x.closePath();x.fill()}
    else if(k==='barcode'){seed(5);let px=-w/2;while(px<w/2){const bw=w*(.008+rnd()*.025);if(rnd()>.35)x.fillRect(px,-h/2,Math.min(bw,w/2-px),h);px+=bw+w*.01}}
    else if(k==='note'){x.save();x.shadowColor='rgba(0,0,0,.2)';x.shadowBlur=Math.min(w,h)*.06;x.shadowOffsetY=Math.min(w,h)*.02;x.fillRect(-w/2,-h/2,w,h);x.restore();x.fillStyle='rgba(0,0,0,.06)';x.fillRect(-w/2,-h/2,w,h*.12)}
    else if(k==='wave'){x.beginPath();x.moveTo(-w/2,0);const n=4;for(let i=0;i<n;i++){const a=-w/2+i*w/n;x.quadraticCurveTo(a+w/n/4,-h/2,a+w/n/2,0);x.quadraticCurveTo(a+w/n*3/4,h/2,a+w/n,0)}x.lineCap='round';x.lineWidth=L.sw||h*.25;x.stroke()}
  }
  x.restore()}

/* the whole card */
function renderDoc(x,doc,W,H,D,IMG,opt){opt=opt||{};D=Object.assign({},D,{_W:W,_H:H});
  drawBG(x,W,H,doc.bg,doc.bg&&doc.bg.img?IMG[doc.bg.img]:null);
  (doc.layers||[]).forEach(L=>{try{drawLayer(x,L,D,IMG,opt)}catch(e){console.warn(e)}});
  drawFX(x,W,H,doc.fx);
  if(D.credit!==false){const m=Math.min(W,H);const fs=Math.round(m*.017);x.save();x.font='500 '+fs+'px Outfit,system-ui,sans-serif';x.textAlign='center';x.textBaseline='bottom';
    let dark=false;try{const d=x.getImageData(Math.round(W/2-m*.1),Math.round(H-fs*1.6),Math.round(m*.2),Math.max(1,Math.round(fs))).data;let s=0,n=0;for(let i=0;i<d.length;i+=16){s+=(.2126*d[i]+.7152*d[i+1]+.0722*d[i+2])/255;n++}dark=s/n>.58}catch(e){}
    x.fillStyle=dark?'rgba(30,24,12,.6)':'rgba(255,255,255,.78)';x.shadowColor=dark?'transparent':'rgba(0,0,0,.35)';x.shadowBlur=fs*.3;x.fillText('Made with Pagbati \u00b7 dunong.org',W/2,H-fs*.45);x.restore()}}

/* ---------- Simple mode templates ---------- */
/* Each build(W,H,D,pal) returns {bg,fx,layers}. Layers carry stable ids so the user's moves and crops stay when they type. */
const T=o=>Object.assign({type:'text',rot:0,al:'center',fw:400,lh:1.12},o);
const P=o=>Object.assign({type:'photo',rot:0,shape:'rect'},o);
const I=o=>Object.assign({type:'icon',rot:0},o);
const S=o=>Object.assign({type:'shape',rot:0},o);
function geo(W,H){const u=Math.min(W,H),o=W>H*1.2?'wd':H>W*1.3?'st':'sq';return{u,o,pk:(a,b,c)=>o==='sq'?a:o==='st'?b:c}}
/* signature + church line + logo, stacked from the bottom */
function foot(W,H,D,g,o){const L=[];const{u}=g;let y=o.y;const col=o.col,cx=o.x==null?W/2:o.x,w=o.w||W*.8,al=o.al||'center';
  if(D.hasFrom)L.push(T({id:'from',text:'{from}',x:cx,y:y,w:w,h:u*.06,fs:u*(o.fromFs||.046),font:o.fromFont||'Caveat',fw:700,col:o.fromCol||col,al}));
  if(D.hasOrg)L.push(T({id:'org',text:'{org}',x:cx,y:y+(D.hasFrom?u*.047:0),w:w,h:u*.034,fs:u*.022,font:'Outfit',fw:600,col:o.orgCol||col,op:.85,al}));
  if(D.hasLogo){const s=u*.1;L.push(P({id:'logo',img:'logo',fit:'contain',shape:'rect',x:W-s*.5-u*.03,y:H-s*.5-u*.03,w:s,h:s}))}
  return L}
const EMO=D=>Array.isArray(D.emoji)?D.emoji.slice():Array.from(D.emoji||'').filter(c=>/\p{Extended_Pictographic}/u.test(c));

const TPL=[
{id:'pop',tl:'Polaroid Pop',en:'Polaroid Pop',pals:[['#ffd6e8','#c9b6ff','#ff4f8b'],['#d7f9e9','#fff3b0','#16a085'],['#cde7ff','#ffe1cc','#3a6ff7'],['#ffe9a8','#ffc4d6','#ff7a00']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const ink='#1d1a2b';const em=EMO(D);
  const ph=pk({x:.5*W,y:.385*H,w:.44*W,h:.5*H},{x:.5*W,y:.37*H,w:.74*W,h:.46*H},{x:.3*W,y:.5*H,w:.31*W,h:.76*H});
  const tx=pk(.5*W,.5*W,.67*W),tw=pk(.86*W,.86*W,.56*W);
  const L=[P(Object.assign({id:'ph1',img:'p1',shape:'polaroid',rot:-4,tape:alpha(c[2],.55),mc1:c[0],mc2:c[1]},ph)),
   T({id:'lab',text:'{label}',x:tx,y:pk(.085*H,.085*H,.2*H),w:tw,h:u*.08,fs:u*.042,font:'Space Grotesk',fw:700,up:1,ls:.06,col:'#ffffff',bgc:c[2],rot:-2}),
   T({id:'name',text:'{name}',x:tx,y:pk(.73*H,.69*H,.41*H),w:tw,h:pk(u*.12,u*.16,u*.2),fs:u*.11,font:'Caveat',fw:700,col:ink}),
   T({id:'short',text:'{short}',x:tx,y:pk(.835*H,.765*H,.58*H),w:tw*.95,h:pk(u*.085,u*.12,u*.16),fs:u*.032,font:'Outfit',fw:500,col:ink,lh:1.3}),
   I({id:'d1',ic:'sparkle',x:pk(.15*W,.14*W,.07*W),y:pk(.22*H,.2*H,.18*H),w:u*.09,h:u*.09,col:c[2]}),I({id:'d2',ic:'sparkle',x:pk(.86*W,.88*W,.5*W),y:pk(.3*H,.53*H,.12*H),w:u*.055,h:u*.055,col:'#ffffff'}),
   I({id:'d3',ic:'heartline',x:pk(.12*W,.12*W,.93*W),y:pk(.66*H,.6*H,.85*H),w:u*.08,h:u*.08,col:c[2],rot:-12,sw:2})];
  if(em[0])L.push(I({id:'e1',emo:em[0],x:pk(.83*W,.84*W,.47*W),y:pk(.62*H,.12*H,.82*H),w:u*.11,h:u*.11,rot:12}));
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.85*H,w:.82*W,h:u*.14,fs:u*.03,font:'Lora',it:1,col:ink,op:.8,lh:1.35}));
  if(g.o==='wd'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:tx,y:.72*H,w:tw*.95,h:u*.12,fs:u*.028,font:'Lora',it:1,col:ink,op:.8,lh:1.35}));
  return{bg:{k:'mesh',c1:mixHex(c[0],'#ffffff',.3),c2:c[0],c3:c[1]},fx:{grain:.35},layers:L.concat(foot(W,H,D,g,{y:pk(.92*H,.92*H,.86*H),x:tx,w:tw,col:c[2],orgCol:ink}))}}},
{id:'story',tl:'IG Story',en:'IG Story',pals:[['#ff3d77','#ffffff','#111111'],['#7b61ff','#ffffff','#111111'],['#00b894','#ffffff','#111111'],['#ffb703','#111111','#ffffff']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const em=EMO(D);const wd=g.o==='wd';
  const L=[P({id:'ph1',img:'p1',x:W/2,y:H/2,w:W,h:H,mc1:c[0],mc2:mixHex(c[0],'#000000',.4)}),S({id:'scrim',k:'scrim',x:W/2,y:H*.75,w:W,h:H*.5,fill:'#000000',a1:.55}),
   T({id:'lab',text:'{label}',x:wd?.27*W:W/2,y:pk(.12*H,.14*H,.16*H),w:wd?.46*W:.84*W,h:u*.09,fs:u*.05,font:'Space Grotesk',fw:700,col:c[2]==='#ffffff'?'#111':c[2],bgc:c[1],rot:-3}),
   T({id:'name',text:'{name}',x:wd?.3*W:W/2,y:pk(.73*H,.72*H,.62*H),w:wd?.52*W:.88*W,h:pk(u*.2,u*.24,u*.28),fs:u*.085,font:'Outfit',fw:800,col:c[1]==='#111111'?'#ffffff':'#ffffff',bgc:c[0],bgm:'line',lh:1.25,al:wd?'left':'center'}),
   T({id:'short',text:'{short}',x:wd?.3*W:W/2,y:pk(.86*H,.83*H,.8*H),w:wd?.52*W:.86*W,h:pk(u*.1,u*.16,u*.14),fs:u*.032,font:'Outfit',fw:600,col:'#111111',bgc:'#ffffff',bgm:'line',lh:1.35,al:wd?'left':'center'})];
  if(em[0])L.push(I({id:'e1',emo:em[0],x:pk(.85*W,.82*W,.9*W),y:pk(.12*H,.1*H,.18*H),w:u*.14,h:u*.14,rot:14}));
  if(em[1])L.push(I({id:'e2',emo:em[1],x:pk(.13*W,.16*W,.88*W),y:pk(.56*H,.58*H,.8*H),w:u*.11,h:u*.11,rot:-12}));
  L.push(...foot(W,H,D,g,{y:pk(.93*H,.91*H,.9*H),x:wd?.3*W:W/2,w:wd?.52*W:.8*W,al:wd?'left':'center',col:'#ffffff'}).map(l=>Object.assign(l,{sh:1})));
  return{bg:{k:'solid',c1:'#222222'},layers:L}}},
{id:'y2k',tl:'Y2K Glow',en:'Y2K Glow',pals:[['#c7b8ff','#9ee6ff','#ff8fd8'],['#ffb3e6','#b8f2ff','#7b61ff'],['#b6ffcb','#d8b4ff','#00a2ff'],['#ffd1a8','#ff9ed8','#6b5bff']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const deep=mixHex(c[2],'#1a0b3d',.45);const wd=g.o==='wd';const em=EMO(D);
  const d=pk(u*.46,u*.66,u*.6);const tx=wd?.66*W:W/2,tw=wd?.6*W:.9*W;
  const L=[P({id:'ph1',img:'p1',shape:'circle',x:wd?.25*W:W/2,y:pk(.41*H,.4*H,.52*H),w:d,h:d,bw:u*.016,bc:'#ffffff',glow:alpha(c[2],.9),mc1:c[1],mc2:c[2]}),
   T({id:'lab',text:'{label}',x:tx,y:pk(.1*H,.1*H,.2*H),w:tw,h:u*.13,fs:u*.085,font:'Shrikhand',col:'#ffffff',st:.16,sc:deep,lh:1}),
   T({id:'name',text:'{name}',x:tx,y:pk(.72*H,.7*H,.44*H),w:tw,h:pk(u*.12,u*.17,u*.2),fs:u*.1,font:'Fredoka',fw:700,col:'#ffffff',st:.14,sc:deep}),
   T({id:'short',text:'{short}',x:tx,y:pk(.815*H,.78*H,.62*H),w:tw*.9,h:pk(u*.09,u*.12,u*.14),fs:u*.032,font:'Outfit',fw:600,col:deep,lh:1.3}),
   I({id:'d1',ic:'sparkle',x:pk(.18*W,.16*W,.08*W),y:pk(.24*H,.24*H,.14*H),w:u*.1,h:u*.1,col:'#ffffff',glow:'#ffffff'}),I({id:'d2',ic:'sparkle',x:pk(.82*W,.86*W,.42*W),y:pk(.58*H,.52*H,.82*H),w:u*.07,h:u*.07,col:'#ffffff'}),
   I({id:'d3',ic:'star',x:pk(.84*W,.84*W,.94*W),y:pk(.22*H,.27*H,.12*H),w:u*.06,h:u*.06,col:c[2]})];
  if(em[0])L.push(I({id:'e1',emo:em[0],x:pk(.17*W,.15*W,.9*W),y:pk(.6*H,.55*H,.78*H),w:u*.1,h:u*.1,rot:-10}));
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.855*H,w:.82*W,h:u*.13,fs:u*.03,font:'Lora',it:1,col:deep,lh:1.35}));
  return{bg:{k:'chrome',c1:c[0],c2:c[1],c3:c[2]},layers:L.concat(foot(W,H,D,g,{y:pk(.91*H,.925*H,.84*H),x:tx,w:tw,col:deep,fromFont:'Space Grotesk',fromFs:.032}))}}},
{id:'mag',tl:'Magazine Cover',en:'Magazine Cover',pals:[['#ff2e4d','#ffffff','#111111'],['#ffd60a','#ffffff','#111111'],['#00e0c6','#ffffff','#111111'],['#ffffff','#ffd60a','#111111']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';
  const L=[P({id:'ph1',img:'p1',x:W/2,y:H/2,w:W,h:H,mc1:'#3a3a3a',mc2:'#111111'}),S({id:'scrimT',k:'scrim',x:W/2,y:H*.12,w:W,h:H*.24,fill:'#000000',a0:.45,a1:0}),S({id:'scrim',k:'scrim',x:W/2,y:H*.78,w:W,h:H*.44,fill:'#000000',a1:.75}),
   T({id:'lab',text:'{label}',x:wd?.36*W:W/2,y:pk(.1*H,.08*H,.14*H),w:wd?.66*W:.94*W,h:pk(u*.17,u*.15,u*.2),fs:u*.2,font:'Anton',col:c[0],up:1,lh:.95,al:wd?'left':'center'}),
   T({id:'sub',text:'{sub}',x:wd?.21*W:.27*W,y:pk(.3*H,.22*H,.36*H),w:pk(.42*W,.5*W,.36*W),h:u*.12,fs:u*.034,font:'Space Grotesk',fw:700,col:'#ffffff',up:1,al:'left',bgc:alpha(c[0]==='#ffffff'?'#111111':c[0],.0)}),
   T({id:'name',text:'{name}',x:wd?.36*W:W/2,y:pk(.77*H,.8*H,.74*H),w:wd?.66*W:.92*W,h:pk(u*.16,u*.2,u*.24),fs:u*.16,font:'Anton',col:'#ffffff',up:1,lh:.95,al:wd?'left':'center'}),
   T({id:'short',text:'{short}',x:wd?.36*W:W/2,y:pk(.87*H,.885*H,.88*H),w:wd?.66*W:.86*W,h:pk(u*.09,u*.11,u*.09),fs:u*.03,font:'Outfit',fw:500,col:'#ffffff',lh:1.3,al:wd?'left':'center'}),
   T({id:'issue',text:'{issue}',x:pk(.82*W,.8*W,.9*W),y:pk(.27*H,.2*H,.32*H),w:u*.3,h:u*.05,fs:u*.022,font:'Space Grotesk',fw:700,col:'#ffffff',up:1,ls:.12,al:'right'}),
   S({id:'bar',k:'barcode',x:pk(.1*W,.12*W,.82*W),y:pk(.95*H,.96*H,.93*H),w:u*.12,h:u*.05,fill:'#ffffff',op:.9})];
  return{bg:{k:'solid',c1:'#111111'},fx:{vig:.5},layers:L.concat(foot(W,H,D,g,{y:pk(.955*H,.95*H,.955*H),x:wd?.36*W:W/2,w:wd?.66*W:.6*W,al:wd?'left':'center',col:'#ffffff',fromFont:'Space Grotesk',fromFs:.026}).map(l=>Object.assign(l,l.id==='from'?{text:'{fromby}'}:{})))}}},
{id:'scrap',tl:'Scrapbook',en:'Scrapbook',pals:[['#f3e9d7','#e76f51','#264653'],['#efe6dd','#7d9d9c','#3d405b'],['#fbf1e6','#d4a373','#5a3e2b'],['#f4ede4','#e5989b','#6d6875']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const two=D.n>=2;const wd=g.o==='wd';
  const p1=pk({x:.36*W,y:.37*H,w:.44*W,h:.46*H},{x:.38*W,y:.3*H,w:.62*W,h:.32*H},{x:.2*W,y:.48*H,w:.3*W,h:.62*H});
  const p2=pk({x:.7*W,y:.45*H,w:.36*W,h:.36*H},{x:.66*W,y:.53*H,w:.56*W,h:.27*H},{x:.47*W,y:.55*H,w:.25*W,h:.52*H});
  const L=[P(Object.assign({id:'ph1',img:'p1',shape:'snap',rot:-6,tape:alpha(c[1],.6),mc1:mixHex(c[0],c[1],.3),mc2:c[1]},p1))];
  if(two)L.push(P(Object.assign({id:'ph2',img:'p2',shape:'snap',rot:5,tape:alpha(c[2],.4),tapeRot:-4,mc1:mixHex(c[0],c[2],.2),mc2:c[2]},p2)));
  else{L.push(S(Object.assign({id:'note',k:'note',fill:mixHex(c[1],'#ffffff',.65),rot:4},p2,{h:Math.min(p2.w,p2.h)*.95,w:Math.min(p2.w,p2.h)*.95})));
    const nn=Math.min(p2.w,p2.h)*.95;L.push(T({id:'short',text:'{short}',x:p2.x,y:p2.y,w:nn*.8,h:nn*.8,fs:u*.045,font:'Caveat',fw:600,col:c[2],rot:4,lh:1.15}))}
  const tx=wd?.8*W:W/2,tw=wd?.36*W:.88*W;
  L.push(T({id:'lab',text:'{label}',x:wd?tx:W/2,y:pk(.085*H,.07*H,.18*H),w:wd?tw:.9*W,h:u*.11,fs:u*.07,font:'Permanent Marker',col:c[1],rot:-2}),
   T({id:'name',text:'{name}',x:tx,y:pk(.72*H,.72*H,.42*H),w:tw,h:pk(u*.12,u*.16,u*.22),fs:u*.11,font:'Caveat',fw:700,col:c[2]}));
  if(two)L.push(T({id:'short',text:'{short}',x:tx,y:pk(.815*H,.79*H,.6*H),w:tw*pk(.8,.95,.95),h:pk(u*.1,u*.12,u*.18),fs:u*.045,font:'Caveat',fw:500,col:c[2],lh:1.15}));
  L.push(I({id:'d1',ic:'heartline',x:pk(.08*W,.12*W,.06*W),y:pk(.64*H,.66*H,.12*H),w:u*.09,h:u*.09,col:c[1],sw:2,rot:-10}),I({id:'d2',ic:'starline',x:pk(.9*W,.9*W,.64*W),y:pk(.15*H,.1*H,.14*H),w:u*.08,h:u*.08,col:c[2],sw:1.6,rot:12}),
   I({id:'d3',ic:'swirl',x:pk(.9*W,.88*W,.94*W),y:pk(.7*H,.66*H,.8*H),w:u*.1,h:u*.1,col:c[1],sw:1.6}));
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.868*H,w:.84*W,h:u*.13,fs:u*.042,font:'Caveat',fw:500,col:c[2],op:.85,lh:1.2}));
  return{bg:{k:'gridpaper',c1:c[0],c3:c[2]},layers:L.concat(foot(W,H,D,g,{y:pk(.91*H,.93*H,.82*H),x:tx,w:tw,col:c[1],orgCol:c[2]}))}}},
{id:'clean',tl:'Clean Aesthetic',en:'Clean Aesthetic',pals:[['#f5efe6','#a47e5b','#3b3028'],['#eef0eb','#7a8b6f','#2f3a2a'],['#f6eef0','#b07d8a','#3d2a30'],['#eef2f6','#6d85a3','#24303f']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const tx=wd?.66*W:W/2,tw=wd?.56*W:.84*W;
  const L=[P({id:'ph1',img:'p1',shape:'arch',x:wd?.28*W:W/2,y:pk(.36*H,.38*H,.5*H),w:pk(.38*W,.66*W,.3*W),h:pk(.46*H,.46*H,.8*H),mc1:mixHex(c[0],c[1],.25),mc2:c[1]}),
   T({id:'lab',text:'{label}',x:tx,y:pk(.065*H,.08*H,.2*H),w:tw,h:u*.06,fs:u*.028,font:'Outfit',fw:500,col:c[1],up:1,ls:.3}),
   T({id:'name',text:'{name}',x:tx,y:pk(.665*H,.69*H,.38*H),w:tw,h:pk(u*.12,u*.17,u*.22),fs:u*.11,font:'Instrument Serif',it:1,col:c[2],lh:1}),
   S({id:'rule',k:'line',x:tx,y:pk(.74*H,.745*H,.5*H),w:u*.1,h:Math.max(2,u*.003),fill:c[1]}),
   T({id:'msg',text:D.hasVerse?'\u201c{verse}\u201d':'{short}',x:tx,y:pk(.8*H,.8*H,.6*H),w:tw*.92,h:pk(u*.1,u*.12,u*.14),fs:u*.028,font:'Lora',it:D.hasVerse?1:0,fw:500,col:c[2],op:.85,lh:1.35})];
  if(D.hasVerse)L.push(T({id:'ref',text:'{ref}',x:tx,y:pk(.865*H,.86*H,.69*H),w:tw,h:u*.04,fs:u*.02,font:'Outfit',fw:600,col:c[1],up:1,ls:.2}));
  if(g.o==='st'&&!D.hasVerse)L.push(T({id:'body',text:'{body}',x:W/2,y:.86*H,w:.8*W,h:u*.12,fs:u*.028,font:'Outfit',col:c[2],op:.8,lh:1.4}));
  return{bg:{k:'paper',c1:c[0]},layers:L.concat(foot(W,H,D,g,{y:pk(.91*H,.92*H,.8*H),x:tx,w:tw,col:c[1],fromFont:'Instrument Serif',fromFs:.036,orgCol:c[2]}).map(l=>l.id==='from'?Object.assign(l,{it:1,fw:400}):l))}}},
{id:'bold',tl:'Bold Type',en:'Bold Type',pals:[['#ff5a1f','#fff1e6','#1a1a1a'],['#2541b2','#f5f5f5','#ffd23f'],['#0f7b5f','#f4f1de','#ffd6a5'],['#ffd23f','#111111','#ff4d6d']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const em=EMO(D);const wd=g.o==='wd';const d=pk(u*.3,u*.36,u*.36);
  const L=[T({id:'lab',text:'{label}',x:wd?.33*W:.36*W,y:pk(.1*H,.08*H,.14*H),w:wd?.58*W:.6*W,h:u*.07,fs:u*.04,font:'Space Grotesk',fw:700,col:c[2],up:1,ls:.1,al:'left'}),
   T({id:'name',text:'{name}',x:wd?.33*W:W/2,y:pk(.52*H,.48*H,.5*H),w:wd?.6*W:.9*W,h:pk(.46*H,.38*H,.56*H),fs:u*.24,font:'Archivo Black',col:c[1],up:1,lh:.92,al:wd?'left':'center'}),
   P({id:'ph1',img:'p1',shape:'circle',x:pk(.8*W,.76*W,.8*W),y:pk(.22*H,.2*H,.5*H),w:d,h:d,bw:u*.012,bc:c[1],rot:0,mc1:c[2],mc2:mixHex(c[2],c[0],.5)}),
   S({id:'burst',k:'burst',x:pk(.17*W,.2*W,.62*W),y:pk(.24*H,.22*H,.2*H),w:u*.2,h:u*.2,fill:c[2],rot:-8}),
   T({id:'short',text:'{short}',x:wd?.33*W:W/2,y:pk(.85*H,.78*H,.84*H),w:wd?.6*W:.84*W,h:pk(u*.09,u*.13,u*.12),fs:u*.032,font:'Outfit',fw:600,col:c[1],lh:1.3,al:wd?'left':'center'})];
  L.push(em[0]?I({id:'e1',emo:em[0],x:L[3].x,y:L[3].y,w:u*.1,h:u*.1,rot:-8}):I({id:'e1',ic:'heart',x:L[3].x,y:L[3].y,w:u*.08,h:u*.08,col:c[0]}));
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.86*H,w:.82*W,h:u*.13,fs:u*.03,font:'Lora',it:1,col:c[1],op:.9,lh:1.35}));
  return{bg:{k:'solid',c1:c[0]},fx:{grain:.45},layers:L.concat(foot(W,H,D,g,{y:pk(.935*H,.925*H,.92*H),x:wd?.33*W:W/2,w:wd?.6*W:.8*W,al:wd?'left':'center',col:c[2],orgCol:c[1],fromFont:'Space Grotesk',fromFs:.03}))}}},
{id:'neon',tl:'Neon Night',en:'Neon Night',pals:[['#0b0a1f','#ff2bd6','#25f4ee'],['#07141c','#39ff14','#00e5ff'],['#140b1f','#ffd400','#ff3d81'],['#0a0f24','#9d7bff','#ff9f1c']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const d=pk(u*.46,u*.62,u*.6);const tx=wd?.66*W:W/2,tw=wd?.6*W:.9*W;
  const L=[P({id:'ph1',img:'p1',shape:'circle',x:wd?.26*W:W/2,y:pk(.43*H,.4*H,.5*H),w:d,h:d,bw:u*.008,bc:c[1],glow:c[1],ring:u*.004,rc:c[2],mc1:mixHex(c[0],c[1],.3),mc2:c[0]}),
   T({id:'lab',text:'{label}',x:tx,y:pk(.11*H,.1*H,.2*H),w:tw,h:u*.12,fs:u*.085,font:'Pacifico',col:mixHex(c[1],'#ffffff',.35),glow:c[1],rot:-4}),
   T({id:'name',text:'{name}',x:tx,y:pk(.765*H,.7*H,.42*H),w:tw,h:pk(u*.12,u*.16,u*.2),fs:u*.085,font:'Montserrat',fw:800,col:'#ffffff',glow:c[2],up:1}),
   T({id:'short',text:'{short}',x:tx,y:pk(.855*H,.78*H,.6*H),w:tw*.9,h:pk(u*.08,u*.12,u*.14),fs:u*.03,font:'Outfit',fw:500,col:'#e9e6ff',lh:1.35}),
   I({id:'d1',ic:'starline',x:pk(.14*W,.14*W,.06*W),y:pk(.3*H,.28*H,.14*H),w:u*.08,h:u*.08,col:c[2],glow:c[2],sw:1.5}),I({id:'d2',ic:'sparkline',x:pk(.86*W,.86*W,.46*W),y:pk(.56*H,.52*H,.84*H),w:u*.08,h:u*.08,col:c[1],glow:c[1],sw:1.5})];
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.855*H,w:.82*W,h:u*.13,fs:u*.03,font:'Lora',it:1,col:'#d9d4ff',lh:1.35}));
  return{bg:{k:'neon',c1:c[0],c2:c[1]},layers:L.concat(foot(W,H,D,g,{y:pk(.935*H,.925*H,.84*H),x:tx,w:tw,col:c[2],fromFont:'Pacifico',fromFs:.036,orgCol:'#ffffff'}).map(l=>l.id==='from'?Object.assign(l,{fw:400,glow:c[2]}):l))}}},
{id:'retro',tl:'Retro 70s',en:'Retro 70s',pals:[['#f4e3c1','#e76f2e','#7a3b1d'],['#f6e7c8','#d9a400','#2f6b4f'],['#f3ddd2','#e05a7a','#4a2c5e'],['#efe3c8','#3d8aa8','#9c3d1a']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const d=pk(u*.4,u*.56,u*.5);const tx=wd?.68*W:W/2,tw=wd?.56*W:.9*W;const py=pk(.36,.37,.5);
  const L=[...(g.o==='sq'?[S({id:'panel',k:'round',x:tx,y:.85*H,w:tw*.96,h:.24*H,fill:c[0],r:.22})]:wd?[S({id:'panel',k:'round',x:tx,y:.53*H,w:tw*1.06,h:.86*H,fill:c[0],r:.12})]:[]),
   ...(wd?[]:[S({id:'labbg',k:'round',x:tx,y:pk(.075*H,.075*H,.2*H),w:tw*.94,h:u*.12,fill:c[0],r:.5})]),
   P({id:'ph1',img:'p1',shape:'circle',x:wd?.27*W:W/2,y:py*H,w:d,h:d,bw:u*.018,bc:c[0],mc1:c[1],mc2:c[2]}),
   T({id:'lab',text:'{label}',x:tx,y:pk(.075*H,.075*H,.2*H),w:tw,h:u*.11,fs:u*.075,font:'Shrikhand',col:c[2],tsh:{c:c[1],x:.05,y:.05},lh:1}),
   S({id:'band',k:'round',x:tx,y:pk(.68*H,.71*H,.42*H),w:tw,h:pk(u*.13,u*.15,u*.18),fill:c[2],r:.5}),
   T({id:'name',text:'{name}',x:tx,y:pk(.68*H,.71*H,.42*H),w:tw*.9,h:pk(u*.11,u*.13,u*.16),fs:u*.085,font:'Shrikhand',col:c[0]}),
   T({id:'short',text:'{short}',x:tx,y:pk(.795*H,.795*H,.6*H),w:tw*.92,h:pk(u*.085,u*.11,u*.14),fs:u*.03,font:'Outfit',fw:600,col:c[2],lh:1.3})];
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.865*H,w:.82*W,h:u*.12,fs:u*.03,font:'Lora',it:1,col:c[2],op:.85,lh:1.35}));
  return{bg:{k:'groovy',c1:c[0],c2:c[1],c3:c[2],cy:wd?.5:py},layers:L.concat(foot(W,H,D,g,{y:pk(.89*H,.93*H,.84*H),x:tx,w:tw,col:c[1],fromFont:'Shrikhand',fromFs:.032,orgCol:c[2]}).map(l=>l.id==='from'?Object.assign(l,{fw:400}):l))}}},
{id:'dump',tl:'Photo Dump',en:'Photo Dump',pals:[['#fafafa','#111111','#ff5c8a'],['#111111','#fafafa','#c6ff00'],['#f2efe9','#2b2b2b','#ff7a59'],['#e9f1ff','#1b2a4a','#5b8cff']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const r=.06;const gp=u*.018;const n=D.n;const em=EMO(D);
  let A,B,C;if(g.o==='wd'){A={x:.27*W,y:.5*H,w:.46*W,h:.84*H};B={x:.61*W,y:.29*H,w:.19*W,h:.42*H-gp/2};C={x:.61*W,y:.71*H,w:.19*W,h:.42*H-gp/2}}
  else if(g.o==='st'){A={x:.5*W,y:.36*H,w:.88*W,h:.4*H};B={x:.5*W-.22*W-gp/2,y:.68*H,w:.44*W-gp/2,h:.22*H};C={x:.5*W+.22*W+gp/2,y:.68*H,w:.44*W-gp/2,h:.22*H}}
  else{A={x:.36*W,y:.45*H,w:.6*W,h:.6*H};B={x:.835*W,y:.3*H-gp/4,w:.29*W,h:.3*H-gp/2};C={x:.835*W,y:.6*H+gp/4,w:.29*W,h:.3*H-gp/2}}
  const L=[P(Object.assign({id:'ph1',img:'p1',shape:'round',r:r,mc1:mixHex(c[2],c[0],.3),mc2:c[2]},A))];
  if(n>=2)L.push(P(Object.assign({id:'ph2',img:'p2',shape:'round',r:r*1.6},B)));else{L.push(S(Object.assign({id:'t1',k:'round',fill:c[2],r:r*1.6},B)));L.push(em[0]?I({id:'e1',emo:em[0],x:B.x,y:B.y,w:Math.min(B.w,B.h)*.55,h:Math.min(B.w,B.h)*.55}):I({id:'e1',ic:'heart',x:B.x,y:B.y,w:Math.min(B.w,B.h)*.45,h:Math.min(B.w,B.h)*.45,col:inkOn(c[2])}))}
  if(n>=3)L.push(P(Object.assign({id:'ph3',img:'p3',shape:'round',r:r*1.6},C)));else{L.push(S(Object.assign({id:'t2',k:'round',fill:c[1],r:r*1.6},C)));L.push(T({id:'tile',text:'{short}',x:C.x,y:C.y,w:C.w*.82,h:C.h*.82,fs:u*.032,font:'Outfit',fw:600,col:c[0],lh:1.25}))}
  const wd=g.o==='wd';
  L.push(T({id:'lab',text:'{labelLow} \u2728',x:wd?.855*W:.5*W,y:pk(.075*H,.08*H,.14*H),w:wd?.25*W:.88*W,h:u*.07,fs:u*.04,font:'Space Grotesk',fw:700,col:c[1],al:wd?'center':'left'}),
   T({id:'name',text:'{name}',x:wd?.855*W:.5*W,y:pk(.83*H,.85*H,.42*H),w:wd?.25*W:.88*W,h:pk(u*.09,u*.11,u*.2),fs:u*.07,font:'Archivo Black',col:c[1],up:1,al:wd?'center':'left',lh:1}));
  if(n>=3)L.push(T({id:'short',text:'{short}',x:wd?.855*W:.5*W,y:pk(.9*H,.905*H,.6*H),w:wd?.25*W:.88*W,h:pk(u*.06,u*.08,u*.3),fs:u*.03,font:'Outfit',fw:500,col:c[1],al:wd?'center':'left',lh:1.3}));
  return{bg:{k:'solid',c1:c[0]},layers:L.concat(foot(W,H,D,g,{y:pk(.955*H,.95*H,.74*H),x:wd?.855*W:.5*W,w:wd?.25*W:.88*W,al:wd?'center':'left',col:c[2],orgCol:c[1],fromFont:'Space Grotesk',fromFs:.028}).map(l=>l.id==='from'?Object.assign(l,{text:'{fromby}'}):l))}}},
{id:'kawaii',tl:'Cute',en:'Cute',pals:[['#fff4f8','#ffb3c7','#7a4b8f'],['#f2fff6','#a8e6cf','#3d7a5f'],['#f4f7ff','#b5c8ff','#4b5ea8'],['#fffbea','#ffd56b','#a0522d']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const em=EMO(D);const wd=g.o==='wd';const d=pk(u*.52,u*.7,u*.62);const tx=wd?.66*W:W/2,tw=wd?.6*W:.9*W;
  const L=[P({id:'ph1',img:'p1',shape:'blob',x:wd?.27*W:W/2,y:pk(.43*H,.4*H,.5*H),w:d,h:d,bw:u*.02,bc:'#ffffff',sh:1,mc1:c[1],mc2:mixHex(c[1],c[2],.3)}),
   T({id:'lab',text:'{label}',x:tx,y:pk(.095*H,.09*H,.2*H),w:tw,h:u*.1,fs:u*.07,font:'Fredoka',fw:700,col:c[2]}),
   T({id:'name',text:'{name}',x:tx,y:pk(.78*H,.71*H,.42*H),w:tw,h:pk(u*.13,u*.16,u*.2),fs:u*.1,font:'Fredoka',fw:700,col:'#ffffff',st:.2,sc:c[2]}),
   T({id:'short',text:'{short}',x:tx,y:pk(.87*H,.79*H,.6*H),w:tw*.9,h:pk(u*.08,u*.12,u*.14),fs:u*.033,font:'Fredoka',fw:500,col:c[2],lh:1.3})];
  (em.length?em:['🌸','⭐']).slice(0,3).forEach((e,i)=>L.push(I({id:'e'+(i+1),emo:e,x:[pk(.16*W,.14*W,.07*W),pk(.84*W,.86*W,.47*W),pk(.84*W,.82*W,.92*W)][i],y:[pk(.24*H,.22*H,.2*H),pk(.26*H,.24*H,.84*H),pk(.62*H,.55*H,.84*H)][i],w:u*.1,h:u*.1,rot:[-12,10,-6][i]})));
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.86*H,w:.82*W,h:u*.13,fs:u*.031,font:'Fredoka',fw:500,col:c[2],op:.85,lh:1.35}));
  return{bg:{k:'blobs',c1:c[0],c2:c[1],c3:mixHex(c[1],'#ffffff',.4)},layers:L.concat(foot(W,H,D,g,{y:pk(.94*H,.93*H,.84*H),x:tx,w:tw,col:c[2],fromFont:'Fredoka',fromFs:.032}))}}},
{id:'elegant',tl:'Gold Classic',en:'Gold Classic',pals:[['#0f2e26','#d4af37','#f4ecd8'],['#13233f','#d8b45a','#f3eee2'],['#4a1626','#e0b866','#f7ece6'],['#fbf6ea','#b8902f','#2b2414']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const d=pk(u*.32,u*.46,u*.46);const tx=wd?.62*W:W/2,tw=wd?.56*W:.8*W;const v=D.hasVerse;
  const L=[P({id:'ph1',img:'p1',shape:'circle',x:wd?.25*W:W/2,y:pk(.28*H,.24*H,.5*H),w:d,h:d,bw:u*.008,bc:c[1],ring:u*.003,rc:c[1],mc1:mixHex(c[0],c[1],.2),mc2:c[0]}),
   T({id:'lab',text:'{label}',x:tx,y:pk(.515*H,.43*H,.2*H),w:tw,h:u*.12,fs:u*.085,font:'Great Vibes',col:c[1],lh:1}),
   T({id:'name',text:'{name}',x:tx,y:pk(.615*H,.51*H,.33*H),w:tw,h:pk(u*.1,u*.14,u*.14),fs:u*.065,font:'Cinzel',fw:700,col:c[2],lh:1.05}),
   S({id:'rule',k:'line',x:tx,y:pk(.675*H,.565*H,.41*H),w:u*.14,h:Math.max(2,u*.0025),fill:c[1]}),
   T({id:'body',text:'{body}',x:tx,y:pk(v?.735*H:.75*H,.63*H,.5*H),w:tw,h:pk(v?u*.09:u*.14,u*.18,u*.15),fs:u*.03,font:'Lora',fw:500,col:c[2],lh:1.4})];
  if(v)L.push(T({id:'verse',text:'\u201c{verse}\u201d',x:tx,y:pk(.825*H,.765*H,.65*H),w:tw*.92,h:pk(u*.08,u*.14,u*.1),fs:u*.025,font:'Lora',it:1,col:c[2],op:.82,lh:1.35}),
    T({id:'ref',text:'{ref}',x:tx,y:pk(.873*H,.835*H,.72*H),w:tw,h:u*.035,fs:u*.019,font:'Outfit',fw:600,col:c[1],up:1,ls:.18}));
  return{bg:{k:'elegant',c1:c[0],c2:c[1]},layers:L.concat(foot(W,H,D,g,{y:pk(.92*H,.9*H,.82*H),x:tx,w:tw,col:c[1],fromFont:'Great Vibes',fromFs:.048,orgCol:c[2]}).map(l=>l.id==='from'?Object.assign(l,{fw:400}):l))}}},
{id:'verse',tl:'Verse Focus',en:'Verse Focus',pals:[['#ebe4d6','#6b4f3a','#2b2414'],['#dfe7ef','#3e5c76','#1d2733'],['#e9e4ef','#6c4f7d','#271d2e'],['#1d1f24','#c8b27d','#f3efe6']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const d=pk(u*.17,u*.24,u*.2);
  const L=[P({id:'ph1',img:'p1',shape:'circle',opt:1,x:wd?.12*W:W/2,y:pk(.13*H,.13*H,.2*H),w:d,h:d,bw:u*.006,bc:c[1],mc1:mixHex(c[0],c[1],.3),mc2:c[1]}),
   T({id:'lab',text:'{label}',x:W/2,y:pk(.27*H,.24*H,.14*H),w:.84*W,h:u*.05,fs:u*.026,font:'Outfit',fw:600,col:c[1],up:1,ls:.25}),
   T({id:'name',text:'{name}',x:W/2,y:pk(.34*H,.3*H,.24*H),w:.84*W,h:u*.09,fs:u*.065,font:'DM Serif Display',col:c[2],lh:1}),
   T({id:'verse',text:D.hasVerse?'\u201c{verse}\u201d':'{body}',x:W/2,y:pk(.56*H,.51*H,.52*H),w:pk(.8*W,.82*W,.7*W),h:pk(.28*H,.28*H,.34*H),fs:u*.06,font:'DM Serif Display',col:c[2],lh:1.22}),
   T({id:'ref',text:'{ref}',x:W/2,y:pk(.735*H,.68*H,.74*H),w:.8*W,h:u*.04,fs:u*.024,font:'Outfit',fw:600,col:c[1],up:1,ls:.18}),
   T({id:'short',text:D.hasVerse?'{short}':'',x:W/2,y:pk(.82*H,.77*H,.83*H),w:.78*W,h:pk(u*.08,u*.14,u*.08),fs:u*.03,font:'Outfit',col:c[2],op:.85,lh:1.35})];
  return{bg:{k:'paper',c1:c[0]},fx:{vig:.25},layers:L.concat(foot(W,H,D,g,{y:pk(.92*H,.9*H,.92*H),col:c[1],orgCol:c[2]}))}}},

/* ---- bold party styles with the person cut out of the photo (original designs) ---- */
{id:'popc',tl:'Pop-out na Bilog',en:'Pop-out Circle',cut:1,pals:[['#5b2bd6','#22095f','#ffc21a','#ffffff'],['#1e6bff','#082a78','#ffc21a','#ffffff'],['#e8337d','#6d0b3e','#ffd23f','#ffffff'],['#139a68','#053b28','#f7c948','#ffffff'],['#2a2a2a','#050505','#e2b65c','#ffffff']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd',st=g.o==='st';const gold=c[2],ink=c[3],deep=mixHex(c[1],'#000000',.2);
  const d=pk(u*.44,u*.7,u*.62),px=pk(.56*W,.5*W,.27*W),py=pk(.4*H,.36*H,.56*H);const tx=wd?.67*W:W/2,tw=wd?.6*W:.92*W;
  const L=[S({id:'bunt1',k:'bunting',x:pk(.2*W,.22*W,.14*W),y:pk(.06*H,.035*H,.07*H),w:pk(.48*W,.55*W,.3*W),h:pk(.15*H,.08*H,.16*H),fill:'#ff4d6d',fill2:'#3bceac',rot:-6}),
   S({id:'bunt2',k:'bunting',x:pk(.86*W,.84*W,.88*W),y:pk(.05*H,.03*H,.06*H),w:pk(.36*W,.42*W,.26*W),h:pk(.13*H,.07*H,.14*H),fill:gold,fill2:'#ff8fab',rot:8}),
   S({id:'curl1',k:'curl',x:pk(.3*W,.14*W,.5*W),y:pk(.2*H,.24*H,.22*H),w:u*.07,h:u*.3,fill:'#ff4d6d',fill2:'#b3123d',rot:-14}),
   S({id:'curl2',k:'curl',x:pk(.8*W,.88*W,.08*W),y:pk(.24*H,.26*H,.4*H),w:u*.07,h:u*.32,fill:gold,fill2:mixHex(gold,'#000000',.3),rot:18}),
   S({id:'conf',k:'confetti',x:pk(.82*W,.82*W,.94*W),y:pk(.68*H,.6*H,.22*H),w:u*.32,h:u*.22,fill:gold,fill2:'#ffffff',op:.85}),
   P({id:'ph1',img:'p1',shape:'circle',pop:1,x:px,y:py,w:d,h:d,bk:gold,or:{c:'#ffffff',w:.007,s:1.07,dx:-.035,dy:.03},mc1:gold,mc2:mixHex(gold,'#ff6b00',.35)}),
   S({id:'bal1',k:'balloon',x:pk(.11*W,.1*W,.07*W),y:pk(.74*H,.72*H,.74*H),w:u*.2,h:u*.38,fill:gold,rot:-6}),
   S({id:'bal2',k:'balloon',x:pk(.92*W,.9*W,.96*W),y:pk(.5*H,.56*H,.5*H),w:u*.16,h:u*.3,fill:gold,rot:8}),
   S({id:'bal3',k:'balloon',x:pk(.2*W,.2*W,.5*W),y:pk(.92*H,.9*H,.92*H),w:u*.16,h:u*.3,fill:mixHex(c[0],'#ffffff',.15),op:.75,rot:-4}),
   S({id:'bal4',k:'balloon',x:pk(.84*W,.82*W,.96*W),y:pk(.95*H,.93*H,.9*H),w:u*.15,h:u*.28,fill:mixHex(c[0],'#ffffff',.15),op:.65,rot:6}),
   T({id:'sub',text:'{sub}',x:pk(.19*W,.22*W,.62*W),y:pk(.42*H,.1*H,.13*H),w:pk(.27*W,.4*W,.32*W),h:pk(u*.18,u*.1,u*.08),fs:u*.05,font:'Oswald',fw:700,up:1,col:ink,lh:1.05,al:pk('left','left','center')}),
   T({id:'lab1',text:'{lab1}',x:tx,y:pk(.655*H,.64*H,.33*H),w:tw*.7,h:pk(u*.13,u*.15,u*.15),fs:u*.12,font:'Sacramento',col:ink,rot:-4,lh:1}),
   T({id:'lab',text:'{lab2}',x:tx,y:pk(.765*H,.715*H,.49*H),w:tw,h:pk(u*.17,u*.2,u*.2),fs:u*.17,font:'Oswald',fw:700,up:1,col:gold,lh:.95,sh:1}),
   T({id:'name',text:'{name}',x:tx,y:pk(.865*H,.79*H,.63*H),w:tw*.9,h:pk(u*.07,u*.09,u*.09),fs:u*.055,font:'Oswald',fw:400,up:1,ls:.06,col:ink})];
  if(st||wd)L.push(T({id:'short',text:'{short}',x:tx,y:pk(.9*H,.85*H,.75*H),w:tw*.82,h:pk(u*.08,u*.12,u*.12),fs:u*.034,font:'Outfit',fw:500,col:ink,op:.9,lh:1.35}));
  return{bg:{k:'grad',ang:90,c1:c[0],c2:c[1]},fx:{vig:.25},layers:L.concat(foot(W,H,D,g,{y:pk(.935*H,.915*H,.85*H),x:tx,w:tw*.8,col:gold,orgCol:ink,fromFont:'Sacramento',fromFs:.06}).map(l=>l.id==='from'?Object.assign(l,{fw:400}):l))}}},
{id:'wave',tl:'Party Wave',en:'Party Wave',cut:1,pals:[['#1552d6','#ffc21a','#0b2a6f','#f4f7ff'],['#7b2ff7','#ffcf3a','#2c0b66','#f8f4ff'],['#e63946','#ffd166','#5c0b14','#fff6f3'],['#0a9396','#ffc21a','#033a3c','#f1fbfa']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const main=c[0],gold=c[1],dark=c[2],paper=c[3];
  const d=pk(u*.48,u*.66,u*.6),px=pk(.33*W,.5*W,.26*W),py=pk(.66*H,.6*H,.58*H);const tx=pk(.5*W,.5*W,.67*W),tw=pk(.9*W,.9*W,.58*W);
  const L=[S({id:'sw1',k:'circle',x:pk(.86*W,.8*W,.95*W),y:pk(1.08*H,1.02*H,1.15*H),w:pk(1.7*u,1.7*u,2.1*u),h:pk(1.25*u,1.4*u,1.5*u),fill:main,rot:-14}),
   S({id:'sw2',k:'circle',x:pk(.86*W,.8*W,.95*W),y:pk(1.08*H,1.02*H,1.15*H),w:pk(1.84*u,1.84*u,2.24*u),h:pk(1.38*u,1.53*u,1.63*u),fill:'none',stroke:main,sw:u*.006,op:.45,rot:-14}),
   S({id:'conf1',k:'confetti',x:pk(.15*W,.15*W,.1*W),y:pk(.14*H,.1*H,.2*H),w:u*.3,h:u*.22,fill:main,fill2:gold}),
   S({id:'conf2',k:'confetti',x:pk(.88*W,.85*W,.36*W),y:pk(.3*H,.22*H,.12*H),w:u*.26,h:u*.2,fill:gold,fill2:'#ff4d6d'}),
   S({id:'bunt',k:'bunting',x:pk(.84*W,.8*W,.9*W),y:pk(.05*H,.03*H,.06*H),w:pk(.36*W,.44*W,.24*W),h:pk(.11*H,.06*H,.13*H),fill:'#ff4d6d',fill2:gold,rot:6}),
   S({id:'gift1',k:'gift',x:pk(.08*W,.1*W,.06*W),y:pk(.46*H,.44*H,.84*H),w:u*.14,h:u*.17,fill:'#ff4d6d',fill2:gold,rot:-8}),
   S({id:'gift2',k:'gift',x:pk(.16*W,.2*W,.13*W),y:pk(.5*H,.47*H,.88*H),w:u*.11,h:u*.13,fill:main,fill2:'#ffffff',rot:6}),
   S({id:'bal1',k:'balloon',x:pk(.83*W,.84*W,.46*W),y:pk(.44*H,.37*H,.8*H),w:u*.15,h:u*.28,fill:main,rot:-6}),
   S({id:'bal2',k:'balloon',x:pk(.93*W,.93*W,.52*W),y:pk(.4*H,.34*H,.74*H),w:u*.13,h:u*.25,fill:gold,rot:8}),
   P({id:'ph1',img:'p1',shape:'circle',pop:1,x:px,y:py,w:d,h:d,bk:dark,bw:u*.008,bc:'#ffffff',mc1:dark,mc2:main}),
   T({id:'lab1',text:'{lab1}',x:tx,y:pk(.075*H,.065*H,.14*H),w:tw*.6,h:pk(u*.11,u*.12,u*.13),fs:u*.1,font:'Sacramento',col:mixHex(gold,'#000000',.12),sh:1,rot:-3,lh:1}),
   T({id:'lab',text:'{lab2}',x:tx,y:pk(.165*H,.135*H,.27*H),w:tw,h:pk(u*.15,u*.17,u*.18),fs:u*.15,font:'Oswald',fw:700,up:1,col:main,lh:.95}),
   T({id:'name',text:'{name}',x:tx,y:pk(.255*H,.2*H,.39*H),w:tw*.85,h:pk(u*.06,u*.08,u*.08),fs:u*.05,font:'Oswald',fw:400,up:1,ls:.06,col:dark}),
   T({id:'sub',text:'{sub}',x:pk(.76*W,.5*W,.71*W),y:pk(.66*H,.27*H,.5*H),w:pk(.34*W,.6*W,.34*W),h:pk(u*.13,u*.06,u*.07),fs:u*.036,font:'Oswald',fw:700,up:1,col:dark,bgc:gold,bgr:.5,lh:1.1}),
   T({id:'short',text:'{short}',x:pk(.74*W,.5*W,.75*W),y:pk(.82*H,.84*H,.72*H),w:pk(.42*W,.8*W,.4*W),h:pk(u*.14,u*.12,u*.16),fs:u*.034,font:'Outfit',fw:600,col:'#ffffff',lh:1.3})];
  return{bg:{k:'solid',c1:paper},layers:L.concat(foot(W,H,D,g,{y:pk(.93*H,.92*H,.88*H),x:pk(.74*W,.5*W,.72*W),w:pk(.42*W,.8*W,.46*W),col:'#ffffff',orgCol:'#ffffff'}))}}},
{id:'stack',tl:'Happy Stack',en:'Happy Stack',cut:1,pals:[['#f7f6ee','#b6f36a','#5fd35a','#3a3a32'],['#fff4f7','#ffb3d0','#ff5d8f','#3a2a33'],['#f2f8ff','#a8d8ff','#3a9bff','#1f2d3d'],['#fff8ef','#ffd08a','#ff8c2a','#3b2a1a']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd',st=g.o==='st';const ink=c[3];
  const sx=pk(.32*W,.4*W,.25*W),sw=pk(.64*W,.8*W,.5*W);
  const L=[S({id:'dots1',k:'dotspray',x:pk(.5*W,.5*W,.45*W),y:pk(.12*H,.1*H,.14*H),w:pk(.8*W,.8*W,.7*W),h:pk(.16*H,.1*H,.2*H),fill:c[2],fill2:c[1]}),
   S({id:'dots2',k:'dotspray',x:pk(.86*W,.85*W,.9*W),y:pk(.3*H,.38*H,.3*H),w:u*.26,h:u*.3,fill:c[2]}),
   S({id:'cake',k:'cake',x:pk(.56*W,.55*W,.55*W),y:pk(.62*H,.6*H,.56*H),w:pk(u*.44,u*.6,u*.5),h:pk(u*.62,u*.8,u*.72),fill:ink,fill2:c[1],op:.75}),
   T({id:'stk',text:'{lab1}\n{lab1}\n{lab1}',x:sx,y:pk(.39*H,.33*H,.36*H),w:sw,h:pk(.39*H,.25*H,.42*H),fs:u*.17,font:'Archivo Black',up:1,col:c[1],st:.06,sc:ink,tsh:{c:ink,x:.045,y:.045},lh:.88,al:'left'}),
   P({id:'ph1',img:'p1',shape:'cut',x:pk(.73*W,.62*W,.75*W),y:pk(.68*H,.83*H,.64*H),w:pk(u*.56,u*.7,u*.6),h:pk(u*.68,u*.72,u*.75),ol:.035,oc:c[1],sh:1,mc1:c[1],mc2:c[2]}),
   T({id:'lab',text:'{lab1}\n{lab2}',x:pk(.28*W,.4*W,.24*W),y:pk(.72*H,.56*H,.74*H),w:pk(.56*W,.8*W,.48*W),h:pk(.28*H,.17*H,.32*H),fs:u*.17,font:'Archivo Black',up:1,col:c[2],st:.06,sc:ink,tsh:{c:ink,x:.045,y:.045},lh:.88,al:'left'}),
   T({id:'name',text:'{name}',x:pk(.76*W,.5*W,.75*W),y:pk(.095*H,.07*H,.12*H),w:pk(.46*W,.86*W,.44*W),h:pk(u*.11,u*.1,u*.12),fs:u*.1,font:'League Spartan',fw:700,up:1,col:ink,lh:1}),
   T({id:'sub',text:'{sub}',x:pk(.76*W,.5*W,.75*W),y:pk(.175*H,.12*H,.22*H),w:pk(.46*W,.86*W,.44*W),h:u*.05,fs:u*.032,font:'League Spartan',fw:700,up:1,ls:.08,col:c[2]==='#5fd35a'?ink:c[2]})];
  return{bg:{k:'solid',c1:c[0],img:'p1',ia:.12,iflt:'bw'},layers:L.concat(foot(W,H,D,g,{y:pk(.06*H,.05*H,.07*H),x:pk(.2*W,.5*W,.16*W),w:pk(.36*W,.8*W,.28*W),al:pk('left','center','left'),col:ink}).map(l=>l.id==='from'?Object.assign(l,{y:pk(.255*H,.165*H,.3*H),x:pk(.76*W,.5*W,.75*W),w:pk(.46*W,.86*W,.44*W),al:'center'}):l))}}},
{id:'sticker',tl:'Sticker Ako',en:'Sticker Me',cut:1,pals:[['#ffd23f','#ff9f1c','#e63946','#1d1a16'],['#8be9ff','#c8f7ff','#3a5bff','#10204a'],['#ff9ebb','#ffd1de','#c9184a','#3a0d1f'],['#b9fbc0','#e6ffe9','#2d6a4f','#0f2a1e']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const ink=c[3];const tx=wd?.68*W:W/2,tw=wd?.56*W:.9*W;
  const L=[S({id:'ht',k:'halftone',x:pk(.86*W,.85*W,.1*W),y:pk(.14*H,.1*H,.82*H),w:u*.42,h:u*.42,fill:c[2],op:.35}),
   S({id:'sp',k:'sparks',x:pk(.14*W,.15*W,.44*W),y:pk(.3*H,.3*H,.2*H),w:u*.18,h:u*.18,fill:'#ffffff'}),
   S({id:'conf',k:'confetti',x:pk(.84*W,.84*W,.4*W),y:pk(.62*H,.56*H,.78*H),w:u*.28,h:u*.22,fill:c[2],fill2:'#ffffff'}),
   T({id:'lab',text:'{label}',x:tx,y:pk(.11*H,.1*H,.24*H),w:tw,h:pk(u*.16,u*.2,u*.24),fs:u*.11,font:'Luckiest Guy',up:1,col:c[2],st:.16,sc:'#ffffff',tsh:{c:ink,x:.05,y:.06},rot:-4,lh:.95}),
   P({id:'ph1',img:'p1',shape:'cut',x:wd?.27*W:W/2,y:pk(.55*H,.52*H,.56*H),w:pk(u*.6,u*.82,u*.62),h:pk(u*.58,u*.86,u*.74),ol:.03,oc:'#ffffff',sh:1,mc1:c[1],mc2:c[0]}),
   T({id:'name',text:'{name}',x:tx,y:pk(.85*H,.82*H,.52*H),w:tw,h:pk(u*.12,u*.14,u*.18),fs:u*.1,font:'Luckiest Guy',col:'#ffffff',st:.14,sc:ink,tsh:{c:c[2],x:.05,y:.06},rot:-2,lh:1}),
   T({id:'sub',text:'{sub}',x:tx,y:pk(.925*H,.875*H,.65*H),w:tw*.7,h:u*.065,fs:u*.034,font:'Outfit',fw:800,up:1,ls:.08,col:ink,bgc:'#ffffff',bgr:.5})];
  if(g.o!=='sq')L.push(T({id:'short',text:'{short}',x:tx,y:pk(.9*H,.92*H,.76*H),w:tw*.85,h:pk(u*.08,u*.08,u*.12),fs:u*.032,font:'Outfit',fw:600,col:ink,lh:1.3}));
  return{bg:{k:'rays',c1:c[0],c2:c[1],c3:c[2]},layers:L.concat(foot(W,H,D,g,{y:pk(.965*H,.955*H,.88*H),x:tx,w:tw*.7,col:ink}))}}},
];
/* which templates suit which occasion, best first */
const ORDER={bday:'pop story y2k mag dump bold kawaii neon retro scrap clean elegant verse',anniv:'clean elegant scrap pop story mag retro dump verse y2k kawaii neon bold',
  board:'mag bold story y2k pop elegant neon dump retro clean scrap kawaii verse',grad:'mag story bold y2k pop dump neon elegant retro clean scrap kawaii verse',
  baby:'kawaii clean pop scrap story verse elegant y2k dump retro bold mag neon',bapt:'clean verse elegant kawaii pop scrap story y2k dump retro bold mag neon',
  promo:'mag bold story pop clean elegant y2k dump neon retro scrap kawaii verse',welcome:'pop story clean bold kawaii y2k dump scrap retro elegant verse mag neon',
  well:'clean verse kawaii pop scrap elegant story y2k retro dump bold mag neon',symp:'verse elegant clean',thanks:'pop clean story scrap bold elegant verse kawaii y2k dump retro mag neon',
  congrats:'mag pop story bold y2k dump neon retro elegant clean scrap kawaii verse'};
const CUTS=['popc','stack','wave','sticker'];
function orderFor(occ){const sy=occ==='symp'||occ==='sympathy';let s=(ORDER[occ]||(window.PB&&PB.ORDERX&&PB.ORDERX[occ])||ORDER.bday).split(' ').filter(id=>CUTS.indexOf(id)<0);
  if(occ==='bday')s=CUTS.concat(s);else if(!sy)s.splice(Math.min(3,s.length),0,...CUTS);
  /* newer looks: the ones made for this occasion are mixed in near the top, the rest go last */
  const extra=TPL.filter(t=>s.indexOf(t.id)<0&&CUTS.indexOf(t.id)<0),fits=t=>(t.fit||'').split(' ').indexOf(occ)>=0;
  const fit=extra.filter(fits).map(t=>t.id),rest=extra.filter(t=>!fits(t)&&!t.only).map(t=>t.id);
  const out=[];let i=0,j=0;while(i<s.length||j<fit.length){if(i<s.length)out.push(s[i++]);if(j<fit.length)out.push(fit[j++])}
  return(sy?out:out.concat(rest)).map(id=>TPL.find(t=>t.id===id)).filter(Boolean)}
function build(id,W,H,D,pal){const t=TPL.find(t=>t.id===id)||TPL[0];const c=pal||t.pals[0];const doc=t.build(W,H,D,c);
  /* a small line under the name (date, years, title) for templates that have no place for it */
  if(D.sub&&!doc.layers.some(l=>l.type==='text'&&/\{sub\}/.test(l.text))){const N=doc.layers.find(l=>l.id==='name');if(N){const u=Math.min(W,H);N.h*=.86;N.y-=u*.022;
    const sl=T({id:'sub',text:'{sub}',x:N.x,y:N.y+N.h/2+u*.018,w:N.w,h:u*.04,fs:u*.026,font:'Space Grotesk',fw:700,up:1,ls:.1,al:N.al,col:N.st?N.sc:N.col,glow:N.glow||null,rot:N.rot||0,op:.9});
    if(N.bgc&&N.bgm==='line')Object.assign(sl,{bgc:N.bgc,bgm:'line'});doc.layers.splice(doc.layers.indexOf(N)+1,0,sl)}}
  /* keep the words above the signature from running into it: shrink their box (the text shrinks to fit) or lift them */
  const u=Math.min(W,H);const F=doc.layers.filter(l=>l.id==='from'||l.id==='org');
  if(F.length){const top=Math.min(...F.map(l=>l.y-l.h/2)),fy=Math.min(...F.map(l=>l.y)),lf=Math.min(...F.map(l=>l.x-l.w/2)),rt=Math.max(...F.map(l=>l.x+l.w/2)),nb=top-u*.004;
    doc.layers.forEach(l=>{if(l.type!=='text'||F.indexOf(l)>=0||Math.abs(l.rot||0)>8)return;const t0=l.y-l.h/2,b0=l.y+l.h/2;if(l.y>=fy||b0<=nb||l.x+l.w/2<lf||l.x-l.w/2>rt)return;
      const nh=nb-t0;if(nh>=l.h*.55){l.h=nh;l.y=t0+nh/2}else l.y-=b0-nb})}
  /* leave the bottom strip free for the small credit line: press the lower words together if they reach it */
  const lim=H-u*(D.credit===false?.02:.042);const lowT=doc.layers.filter(l=>l.type==='text'&&l.y>H*.45&&Math.abs(l.rot||0)<=8&&!l.hidden);
  if(lowT.length){const bot=Math.max(...lowT.map(l=>l.y+l.h/2));if(bot>lim){const tp=Math.min(...lowT.map(l=>l.y-l.h/2));const k=(lim-tp)/(bot-tp);
    if(k>.5)lowT.forEach(l=>{const t0=tp+(l.y-l.h/2-tp)*k;l.h*=k;if(l.fs&&l.h<l.fs*1.15)l.fs=l.h/1.15;l.y=t0+l.h/2})}}
  return doc}
const FONTS=['Outfit','Poppins','Montserrat','Space Grotesk','Syne','Archivo Black','Anton','Bebas Neue','Playfair Display','DM Serif Display','Instrument Serif','Lora','Cinzel','Caveat','Permanent Marker','Dancing Script','Great Vibes','Pacifico','Shrikhand','Fredoka','Baloo 2','Bangers'];
return{K:{T,P,I,S,geo,foot,EMO},POPX,cutOf,TPL,ORDER,orderFor,build,renderDoc,drawBG,drawFX,drawLayer,layoutText,resolve,ICON,ICON_GROUPS,EMOJI,PATS,FONTS,FILTERS,cropFor,lum,alpha,mixHex,inkOn,hex2rgb,framePath,initials};
})();
