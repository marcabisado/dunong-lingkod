/* Awitan chord diagrams: guitar, ukulele and piano (Dunong Agapay). Made by Dunong (https://dunong.org).
   Needs core.js (window.Chords). Draws SVG; no images. */
(function(G){
'use strict';
const C=G.Chords;
const N={C:0,'C#':1,Db:1,D:2,'D#':3,Eb:3,E:4,F:5,'F#':6,Gb:6,G:7,'G#':8,Ab:8,A:9,'A#':10,Bb:10,B:11,Cb:11,'B#':0,Fb:4,'E#':5};

/* quality → intervals (semitones from the root) */
function intervals(q){
  q=String(q||'').replace(/^min(?!or)/,'m').replace(/^mi(?!n)/,'m').replace(/Δ/,'maj7').replace(/^M(?=7|9|$)/,'maj');
  const T={'':[0,4,7],'m':[0,3,7],'5':[0,7],'7':[0,4,7,10],'m7':[0,3,7,10],'maj7':[0,4,7,11],'mmaj7':[0,3,7,11],'m(maj7)':[0,3,7,11],
    '6':[0,4,7,9],'m6':[0,3,7,9],'9':[0,4,7,10,2],'m9':[0,3,7,10,2],'maj9':[0,4,7,11,2],'add9':[0,4,7,2],'add2':[0,4,7,2],'madd9':[0,3,7,2],'2':[0,2,7],
    'sus':[0,5,7],'sus4':[0,5,7],'sus2':[0,2,7],'7sus4':[0,5,7,10],'7sus':[0,5,7,10],'7sus2':[0,2,7,10],'dim':[0,3,6],'°':[0,3,6],'dim7':[0,3,6,9],'°7':[0,3,6,9],
    'm7b5':[0,3,6,10],'ø':[0,3,6,10],'ø7':[0,3,6,10],'aug':[0,4,8],'+':[0,4,8],'aug7':[0,4,8,10],'7#5':[0,4,8,10],'7b9':[0,4,7,10,1],'11':[0,7,10,2,5],'13':[0,4,7,10,9],'6/9':[0,4,7,9,2],'69':[0,4,7,9,2],'sus2sus4':[0,2,5,7],'4':[0,5,7]};
  if(T[q])return T[q];
  /* fall back to the triad: minor if it starts with m (not maj), with a 7 if it has one */
  const minor=/^m(?!aj)/.test(q),base=minor?[0,3,7]:[0,4,7];
  if(/maj7/.test(q))return [...base,11];if(/7/.test(q))return [...base,10];if(/sus4|sus$/.test(q))return [0,5,7];if(/sus2/.test(q))return [0,2,7];
  return base;
}
function info(name){const p=C.parseChord(name);if(!p)return null;const r=N[p.root];if(r==null)return null;return {root:r,q:p.q,bass:p.bass?N[p.bass]:null,iv:intervals(p.q),name}}

/* ---------- guitar ---------- */
const OPEN={/* low E → high e, -1 = do not play */
 'C':[-1,3,2,0,1,0],'D':[-1,-1,0,2,3,2],'E':[0,2,2,1,0,0],'G':[3,2,0,0,0,3],'A':[-1,0,2,2,2,0],
 'Am':[-1,0,2,2,1,0],'Em':[0,2,2,0,0,0],'Dm':[-1,-1,0,2,3,1],
 'C7':[-1,3,2,3,1,0],'D7':[-1,-1,0,2,1,2],'E7':[0,2,0,1,0,0],'G7':[3,2,0,0,0,1],'A7':[-1,0,2,0,2,0],'B7':[-1,2,1,2,0,2],
 'Am7':[-1,0,2,0,1,0],'Em7':[0,2,0,0,0,0],'Dm7':[-1,-1,0,2,1,1],
 'Cmaj7':[-1,3,2,0,0,0],'Fmaj7':[-1,-1,3,2,1,0],'Gmaj7':[3,2,0,0,0,2],'Dmaj7':[-1,-1,0,2,2,2],'Amaj7':[-1,0,2,1,2,0],'Emaj7':[0,2,1,1,0,0],
 'Dsus4':[-1,-1,0,2,3,3],'Dsus2':[-1,-1,0,2,3,0],'Asus4':[-1,0,2,2,3,0],'Asus2':[-1,0,2,2,0,0],'Esus4':[0,2,2,2,0,0],'Csus4':[-1,3,3,0,1,1],'Gsus4':[3,3,0,0,1,3],'Gsus2':[3,0,0,2,3,3],
 'Cadd9':[-1,3,2,0,3,0],'Gadd9':[3,0,0,2,0,3],'Dadd9':[-1,-1,0,2,3,0],'Aadd9':[-1,0,2,4,2,0],'Eadd9':[0,2,2,1,0,2],
 'A2':[-1,0,2,2,0,0],'D2':[-1,-1,0,2,3,0],'E2':[0,2,4,4,0,0],'G2':[3,0,0,2,3,3],'C2':[-1,3,0,0,3,3],
 'C6':[-1,3,2,2,1,0],'D6':[-1,-1,0,2,0,2],'G6':[3,2,0,0,0,0],'A6':[-1,0,2,2,2,2],'E6':[0,2,2,1,2,0],
 'Fmaj7#11':[-1,-1,3,2,1,0],'Em9':[0,2,0,0,0,2],
 'G/B':[-1,2,0,0,0,3],'D/F#':[2,-1,0,2,3,2],'C/G':[3,3,2,0,1,0],'C/E':[0,3,2,0,1,0],'C/B':[-1,2,2,0,1,0],'Am/G':[3,0,2,2,1,0],'F/C':[-1,3,3,2,1,1],'F/A':[-1,0,3,2,1,1],
 'A/C#':[-1,4,2,2,2,0],'E/G#':[4,2,2,1,0,0],'D/A':[-1,0,0,2,3,2],'G/D':[-1,-1,0,0,0,3],'Em/D':[-1,-1,0,0,0,0],'D/C':[-1,3,0,2,3,2],'G/F#':[2,2,0,0,0,3],'Am/C':[-1,3,2,2,1,0],
 'Bm7':[-1,2,0,2,0,2],'F#m7':[2,-1,2,2,2,-1],'B':[-1,2,4,4,4,2],'Bm':[-1,2,4,4,3,2],'F':[1,3,3,2,1,1],'Fm':[1,3,3,1,1,1]};
/* movable barre shapes, relative to the barre fret */
const ESH={'':[0,2,2,1,0,0],'m':[0,2,2,0,0,0],'7':[0,2,0,1,0,0],'m7':[0,2,0,0,0,0],'maj7':[0,2,1,1,0,0],'sus4':[0,2,2,2,0,0],'7sus4':[0,2,0,2,0,0],'6':[0,2,2,1,2,0],'m6':[0,2,2,0,2,0],'aug':[0,3,2,1,1,0],'9':[0,2,0,1,0,2],'add9':[0,2,2,1,0,2],'5':[0,2,2,-1,-1,-1]};
const ASH={'':[-1,0,2,2,2,0],'m':[-1,0,2,2,1,0],'7':[-1,0,2,0,2,0],'m7':[-1,0,2,0,1,0],'maj7':[-1,0,2,1,2,0],'sus4':[-1,0,2,2,3,0],'sus2':[-1,0,2,2,0,0],'7sus4':[-1,0,2,0,3,0],'6':[-1,0,2,2,2,2],'m6':[-1,0,2,2,1,2],'add9':[-1,0,2,4,2,0],'9':[-1,0,2,4,2,3],'dim':[-1,0,1,2,1,-1],'dim7':[-1,0,1,2,1,2],'m7b5':[-1,0,1,0,1,-1],'aug':[-1,0,3,2,2,1],'5':[-1,0,2,2,-1,-1],'maj9':[-1,0,2,1,0,0],'m9':[-1,0,2,0,1,2]};
const QALIAS={'min':'m','mi':'m','M7':'maj7','Δ':'maj7','Δ7':'maj7','ma7':'maj7','sus':'sus4','2':'sus2','add2':'add9','°':'dim','°7':'dim7','ø':'m7b5','ø7':'m7b5','m7-5':'m7b5','+':'aug','7sus':'7sus4','dim':'dim'};
const nn=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'];
function guitar(name){
  const p=C.parseChord(name);if(!p)return null;
  const rootN=N[p.root];const qn=QALIAS[p.q]!=null?QALIAS[p.q]:p.q;
  const keys=[nn[rootN]+p.q+(p.bass?'/'+nn[N[p.bass]]:''),nn[rootN]+qn+(p.bass?'/'+nn[N[p.bass]]:''),p.root+p.q+(p.bass?'/'+p.bass:'')];
  for(const k of keys)if(OPEN[k])return {frets:OPEN[k],bassNote:null};
  let bassNote=p.bass?nn[N[p.bass]]:null;
  const plain=[nn[rootN]+p.q,nn[rootN]+qn];for(const k of plain)if(OPEN[k])return {frets:OPEN[k],bassNote};
  const e=(rootN-4+12)%12,a=(rootN-9+12)%12;
  const opts=[];
  if(ESH[qn])opts.push({b:e,sh:ESH[qn]});if(ASH[qn])opts.push({b:a,sh:ASH[qn]});
  if(!opts.length){const iv=intervals(p.q);const minor=iv.includes(3);const sev=iv.includes(10)?'7':iv.includes(11)?'maj7':'';const f=(minor?'m':'')+sev;
    if(ESH[f])opts.push({b:e,sh:ESH[f]});if(ASH[f])opts.push({b:a,sh:ASH[f]});}
  if(!opts.length)return null;
  /* prefer the lower position; frets 0 (open) are fine only for the real open shapes */
  opts.sort((x,y)=>x.b-y.b);
  const o=opts[0],b=o.b;
  return {frets:o.sh.map(f=>f<0?-1:f+b),bassNote,barre:b};
}
function guitarSVG(name,opt){
  const g=guitar(name);if(!g)return '';
  const fr=g.frets,played=fr.filter(f=>f>0);
  const min=played.length?Math.min(...played):1,max=played.length?Math.max(...played):1;
  const start=max<=4?1:min;const rows=Math.max(4,max-start+1);
  const W=82,H=32+rows*16+16,x0=14,dx=11,y0=30,dy=16;
  let s=`<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${C.esc(name)} guitar">`;
  s+=`<text x="${W/2}" y="11" text-anchor="middle" class="dn">${C.esc(name)}</text>`;
  if(start===1)s+=`<rect x="${x0-1}" y="${y0-3}" width="${dx*5+2}" height="3" class="nut"/>`;
  else s+=`<text x="${x0-4}" y="${y0+dy*0.7}" text-anchor="end" class="df">${start}</text>`;
  for(let i=0;i<=rows;i++)s+=`<line x1="${x0}" x2="${x0+dx*5}" y1="${y0+i*dy}" y2="${y0+i*dy}" class="gl"/>`;
  for(let i=0;i<6;i++)s+=`<line x1="${x0+i*dx}" x2="${x0+i*dx}" y1="${y0}" y2="${y0+rows*dy}" class="gl"/>`;
  /* barre: same lowest fret on several strings from the low side */
  if(g.barre&&g.barre>0){const bf=g.barre;const idx=fr.map((f,i)=>f===bf?i:-1).filter(i=>i>=0);if(idx.length>=3){const a=idx[0],z=idx[idx.length-1];const y=y0+(bf-start+0.5)*dy;s+=`<rect x="${x0+a*dx-4}" y="${y-4.5}" width="${(z-a)*dx+8}" height="9" rx="4.5" class="dot"/>`}}
  fr.forEach((f,i)=>{const x=x0+i*dx;
    if(f<0)s+=`<text x="${x}" y="${y0-6}" text-anchor="middle" class="dx">×</text>`;
    else if(f===0)s+=`<circle cx="${x}" cy="${y0-8}" r="2.8" class="op"/>`;
    else s+=`<circle cx="${x}" cy="${y0+(f-start+0.5)*dy}" r="4.3" class="dot"/>`});
  if(g.bassNote)s+=`<text x="${W/2}" y="${H-3}" text-anchor="middle" class="df">bass ${g.bassNote}</text>`;
  return s+'</svg>';
}

/* ---------- ukulele (G C E A), found by search with a few fixed favorites ---------- */
const UOPEN={'C':[0,0,0,3],'G':[0,2,3,2],'Am':[2,0,0,0],'F':[2,0,1,0],'D':[2,2,2,0],'Em':[0,4,3,2],'A':[2,1,0,0],'E':[4,4,4,2],'Dm':[2,2,1,0],'Bb':[3,2,1,1],
 'G7':[0,2,1,2],'C7':[0,0,0,1],'A7':[0,1,0,0],'D7':[2,2,2,3],'E7':[1,2,0,2],'Bm':[4,2,2,2],'B':[4,3,2,2],'Gm':[0,2,3,1],'Cm':[0,3,3,3],'Fm':[1,0,1,3],
 'Am7':[0,0,0,0],'Em7':[0,2,0,2],'Dm7':[2,2,1,3],'Cmaj7':[0,0,0,2],'Fmaj7':[2,4,1,3],'Gmaj7':[0,2,2,2],'Dsus4':[0,2,3,0],'Asus4':[2,2,0,0],'Csus4':[0,0,1,3],'Gsus4':[0,2,3,3],
 'Dsus2':[2,2,0,0],'Asus2':[2,4,5,2],'F#m':[2,1,2,0],'C#m':[1,1,0,4],'Eb':[0,3,3,1],'Ab':[5,3,4,3],'Db':[1,1,1,4]};
const UST=[7,0,4,9];
function uke(name){
  const p=C.parseChord(name);if(!p)return null;const r=N[p.root];
  const k=nn[r]+p.q;if(UOPEN[k])return UOPEN[k];if(UOPEN[p.root+p.q])return UOPEN[p.root+p.q];
  let iv=intervals(p.q);const need=new Set(iv.map(i=>(r+i)%12));
  if(need.size>4){need.delete((r+7)%12)}/* drop the 5th */
  const tones=[...need];let best=null,bs=1e9;
  for(let a=0;a<=7;a++)for(let b=0;b<=7;b++)for(let c=0;c<=7;c++)for(let d=0;d<=7;d++){
    const f=[a,b,c,d];const notes=f.map((x,i)=>(UST[i]+x)%12);
    if(!notes.every(n=>need.has(n)))continue;if(!tones.every(t=>notes.includes(t)))continue;
    const pl=f.filter(x=>x>0);const span=pl.length?Math.max(...pl)-Math.min(...pl):0;if(span>3)continue;
    const sc=Math.max(0,...f)*2+span*3+pl.length;
    if(sc<bs){bs=sc;best=f}
  }
  return best;
}
function ukeSVG(name){
  const fr=uke(name);if(!fr)return '';
  const pl=fr.filter(f=>f>0);const max=pl.length?Math.max(...pl):1,min=pl.length?Math.min(...pl):1;
  const start=max<=4?1:min,rows=4;
  const W=62,H=32+rows*16+6,x0=12,dx=12,y0=30,dy=16;
  let s=`<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${C.esc(name)} ukulele"><text x="${W/2}" y="11" text-anchor="middle" class="dn">${C.esc(name)}</text>`;
  if(start===1)s+=`<rect x="${x0-1}" y="${y0-3}" width="${dx*3+2}" height="3" class="nut"/>`;else s+=`<text x="${x0-4}" y="${y0+dy*0.7}" text-anchor="end" class="df">${start}</text>`;
  for(let i=0;i<=rows;i++)s+=`<line x1="${x0}" x2="${x0+dx*3}" y1="${y0+i*dy}" y2="${y0+i*dy}" class="gl"/>`;
  for(let i=0;i<4;i++)s+=`<line x1="${x0+i*dx}" x2="${x0+i*dx}" y1="${y0}" y2="${y0+rows*dy}" class="gl"/>`;
  fr.forEach((f,i)=>{const x=x0+i*dx;if(f===0)s+=`<circle cx="${x}" cy="${y0-8}" r="2.8" class="op"/>`;else s+=`<circle cx="${x}" cy="${y0+(f-start+0.5)*dy}" r="4.5" class="dot"/>`});
  return s+'</svg>';
}

/* ---------- piano ---------- */
function pianoSVG(name){
  const ci=info(name);if(!ci)return '';
  /* lay the chord out from its root upward, inside two octaves */
  const set=new Set([ci.root]);let prev=ci.root;
  for(const i of ci.iv.slice(1)){let t=ci.root+i;while(t<=prev)t+=12;if(t>23)t-=12;set.add(t);prev=t}
  const WK=[0,2,4,5,7,9,11],BK=[1,3,6,8,10],ww=9,wh=40,bw=6,bh=25,W=14*ww+2;
  const slash=ci.bass!=null&&ci.bass!==ci.root,H=wh+16+(slash?10:0);
  let s=`<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${C.esc(name)} piano"><text x="${W/2}" y="11" text-anchor="middle" class="dn">${C.esc(name)}</text>`;
  let x=1;const pos={};
  for(let o=0;o<2;o++)for(const w of WK){const n=o*12+w;pos[n]=x;s+=`<rect x="${x}" y="15" width="${ww}" height="${wh}" class="${set.has(n)?(n%12===ci.root?'pkr':'pk'):'pw'}"/>`;x+=ww}
  for(let o=0;o<2;o++)for(const b of BK){const n=o*12+b;s+=`<rect x="${pos[n-1]+ww-bw/2}" y="15" width="${bw}" height="${bh}" class="${set.has(n)?(n%12===ci.root?'pkr':'pk'):'pb'}"/>`}
  if(slash)s+=`<text x="${W/2}" y="${H-1}" text-anchor="middle" class="df">bass ${nn[ci.bass]}</text>`;
  return s+'</svg>';
}
function svg(name,inst){return inst==='uke'?ukeSVG(name):inst==='piano'?pianoSVG(name):guitarSVG(name)}
G.ChordDiagrams={svg,guitar,uke,intervals};
})(window);
