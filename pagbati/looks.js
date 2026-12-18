/* Pagbati: more Simple mode looks, and the look categories.
   Original designs, built only from Pagbati's own shapes, backgrounds, icons and free fonts.
   Made by Dunong · https://dunong.org · Free to use and copy; keep the visible "Made by Dunong" credit. */
(function(R){
'use strict';
const{T,P,I,S,geo,foot,EMO}=R.K;const mix=R.mixHex,alpha=R.alpha;

/* ---------- look categories (a look can sit in more than one) ---------- */
const CATS=[
 {id:'fun',i:'🎉',tl:'Masaya at makulay',en:'Fun and colorful'},
 {id:'social',i:'📱',tl:'Pang-IG at TikTok',en:'Social and trendy'},
 {id:'cut',i:'✂️',tl:'Cutout ng litrato',en:'Photo cutout'},
 {id:'cute',i:'🧸',tl:'Cute',en:'Cute'},
 {id:'clean',i:'🌿',tl:'Simple at malinis',en:'Clean and simple'},
 {id:'elegant',i:'✨',tl:'Elegante',en:'Elegant'},
 {id:'faith',i:'🙏',tl:'May verse',en:'Faith and verse'},
 {id:'holiday',i:'🎄',tl:'Pasko at holiday',en:'Christmas and holidays'},
 {id:'solemn',i:'🕊️',tl:'Pakikiramay at pag-alala',en:'Comfort and memory'}];
const OLD={pop:'fun social',story:'social',y2k:'social fun',mag:'social',scrap:'fun cute',clean:'clean elegant solemn',bold:'social fun',neon:'social',
 retro:'fun',dump:'social',kawaii:'cute fun',elegant:'elegant faith solemn',verse:'faith clean solemn',popc:'cut fun',wave:'cut fun',stack:'cut fun',sticker:'cut fun social'};

/* ---------- a shared layout: photo above the words (on wide cards, photo left and words right) ---------- */
function A(W,H,D,c,o){const g=geo(W,H),{u,pk}=g,wd=g.o==='wd',st=g.o==='st';const k=o.panel?.9:1;
  const tx=wd?.68*W:W/2,tw=wd?(o.panel?.46:.52)*W:(o.panel?.76:.86)*W;const ps=o.ps||1;
  let pw,ph;if(o.shape==='circle'||o.sqph){pw=ph=pk(u*.44,u*.64,u*.58)*ps*k}else{pw=pk(.44*W,.64*W,.31*W)*ps*k;ph=pk(.44*H,.4*H,.74*H)*ps*k}
  const Y=v=>wd?v*H:(.5+(v-.5)*k)*H;
  const L=[];if(o.panel)L.push(S(Object.assign({id:'panel',k:'round',x:W/2,y:H/2,w:pk(.86*W,.88*W,.92*W),h:pk(.86*H,.9*H,.84*H),r:.06,fill:o.panel,ssh:1},o.panelX||{})));
  L.push(P(Object.assign({id:'ph1',img:'p1',shape:o.shape||'round',r:.08,x:wd?(o.panel?.27:.25)*W:W/2,y:wd?.5*H:Y(pk(.385,.36,.5)),w:pw,h:ph,mc1:mix(c[0],c[1],.25),mc2:c[1]},o.photo||{})));
  L.push(T(Object.assign({id:'lab',text:'{label}',x:tx,y:wd?.17*H:Y(pk(.085,.085,.5)),w:tw,h:u*(o.labH||.09),fs:u*(o.labFs||.065),font:o.labF||'Outfit',fw:o.labFw||400,col:o.labCol||c[1],lh:1},o.labX||{})));
  L.push(T(Object.assign({id:'name',text:'{name}',x:tx,y:wd?.37*H:Y(pk(.7,.65,.5)),w:tw,h:pk(u*.12,u*.16,u*.2),fs:u*(o.nameFs||.095),font:o.nameF||'Outfit',fw:o.nameFw||700,col:o.nameCol||c[2],lh:1.02},o.nameX||{})));
  L.push(T(Object.assign({id:'short',text:'{short}',x:tx,y:wd?.555*H:Y(pk(.805,.735,.5)),w:tw*.94,h:pk(u*.09,u*.12,u*.14),fs:u*(o.bodyFs||.031),font:o.bodyF||'Outfit',fw:o.bodyFw||500,col:o.bodyCol||c[2],lh:1.32},o.shortX||{})));
  if((st||wd)&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:tx,y:wd?.705*H:Y(.815),w:tw*.94,h:wd?u*.13:u*.13,fs:u*.029,font:o.verseF||'Lora',it:o.verseIt==null?1:o.verseIt,fw:o.verseFw||400,col:o.bodyCol||c[2],op:.85,lh:1.35}));
  return L.concat(foot(W,H,D,g,Object.assign({y:wd?.85*H:Y(pk(.915,.905,.5)),x:tx,w:tw,col:o.fromCol||c[1],orgCol:o.bodyCol||c[2],fromFont:o.fromF||'Caveat',fromFs:o.fromFs||.042},o.footX||{})).map(l=>l.id==='from'&&o.fromX?Object.assign(l,o.fromX):l))}
/* corner spots next to the photo, for icons and shapes: [x,y] by card shape */
function spots(W,H,g){const{pk}=g;return[[pk(.13*W,.09*W,.05*W),pk(.2*H,.14*H,.13*H)],[pk(.87*W,.91*W,.95*W),pk(.2*H,.14*H,.13*H)],[pk(.12*W,.09*W,.05*W),pk(.58*H,.6*H,.87*H)],[pk(.88*W,.91*W,.95*W),pk(.58*H,.6*H,.87*H)]]}
const dec=(W,H,g,list)=>{const sp=spots(W,H,g);return list.map((d,i)=>{if(!d)return null;const[px,py]=sp[i];const s=g.u*(d.s||.09);const base={id:'d'+(i+1),x:px,y:py,w:s,h:s,rot:d.rot||0};
  return d.ic?I(Object.assign(base,{ic:d.ic,col:d.col,sw:d.sw,glow:d.glow})):d.emo?I(Object.assign(base,{emo:d.emo})):S(Object.assign(base,{k:d.k,fill:d.fill,fill2:d.fill2,sw:d.sw,op:d.op},d.h?{h:g.u*d.h}:{}))}).filter(Boolean)};
const emoOr=(D,i,d)=>{const e=EMO(D)[i];return e?Object.assign({},d,{emo:e,ic:null,k:null,s:.1}):d};

const NEW=[
/* ---------- Christmas and holidays ---------- */
{id:'parol',tl:'Paskong Parol',en:'Parol Christmas',cats:'holiday',fit:'xmas newyr churchan thanks',
 pals:[['#0f1d3d','#ffc94a','#fff7e6','#e2453c'],['#0d3b2e','#ffd166','#fffaf0','#e63946'],['#3a0d1f','#ffd166','#fff4ec','#4cc9f0'],['#1b1035','#ffb703','#fff6ff','#ff5d8f']],
 build(W,H,D,c){const g=geo(W,H);
  const L=A(W,H,D,c,{shape:'circle',photo:{bw:g.u*.012,bc:c[1],glow:alpha(c[1],.8),mc1:mix(c[0],c[1],.3),mc2:c[0]},labF:'Mountains of Christmas',labFw:700,labFs:.085,labCol:c[1],labX:{glow:alpha(c[1],.6)},
   nameF:'Cinzel',nameFs:.08,nameCol:c[2],bodyCol:c[2],fromCol:c[1],verseF:'Lora'});
  return{bg:{k:'stars',c1:c[0],c2:c[1]},fx:{vig:.4},layers:dec(W,H,g,[{k:'parol',s:.15,fill:c[1],fill2:c[3]},{k:'parol',s:.12,fill:c[3],fill2:c[1],rot:8},{ic:'sparkle',col:c[1],glow:c[1],s:.06},emoOr(D,0,{ic:'starline',col:c[2],sw:1.5,s:.07})]).concat(L)}}},
{id:'noche',tl:'Noche Buena',en:'Cozy Christmas',cats:'holiday elegant',fit:'xmas newyr',
 pals:[['#0e2a20','#d9b45a','#f6eedc','#9b2226'],['#1d1530','#e3c16f','#f4efe6','#3a7d44'],['#2b0f12','#e0b866','#fbf1e4','#2d6a4f'],['#f3ead8','#a8832e','#20342a','#9b2226']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'arch',photo:{ring:u*.004,rc:c[1],bw:u*.01,bc:c[1],mc1:mix(c[0],c[1],.25),mc2:c[0]},labF:'Great Vibes',labFs:.09,labH:.11,labCol:c[1],
   nameF:'Playfair Display',nameFs:.085,nameCol:c[2],bodyF:'Lora',bodyCol:c[2],fromF:'Great Vibes',fromFs:.05,fromCol:c[1],fromX:{fw:400}});
  return{bg:{k:'xlights',c1:c[0],c2:c[1],c3:c[3]},fx:{vig:.55,grain:.25},layers:dec(W,H,g,[null,null,{k:'laurel',s:.12,fill:c[1]},{k:'gift',s:.1,fill:c[3],fill2:c[1]}]).concat(L)}}},
{id:'plaid',tl:'Pink Plaid',en:'Pink Plaid',cats:'holiday fun cute',fit:'xmas valentine bday mom',
 pals:[['#ffd6e0','#e63962','#2d6a4f','#ffffff'],['#f6e7d7','#b23a48','#1b4332','#ffffff'],['#e3f1ff','#3a6ff7','#e63946','#ffffff'],['#fff1c9','#e07a1f','#5b3a1e','#ffffff']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{panel:c[3],shape:'round',photo:{r:.12,mc1:c[0],mc2:c[1]},labF:'Lobster',labFs:.075,labCol:c[1],nameF:'Grandstander',nameFw:700,nameFs:.085,nameCol:c[2],
   bodyCol:mix(c[2],'#000000',.2),fromCol:c[1]});
  return{bg:{k:'plaid',c1:c[0],c2:c[1],c3:c[2]},layers:L.concat(dec(W,H,g,[emoOr(D,0,{k:'gift',s:.11,fill:c[1],fill2:c[2],rot:-8}),{ic:'heart',col:c[1],s:.06,rot:10},null,null]))}}},
{id:'snowg',tl:'Snow Globe',en:'Snow Globe',cats:'holiday cute',fit:'xmas newyr',
 pals:[['#5b8fd6','#ffffff','#0f2545','#e63946'],['#2f7d6d','#ffffff','#0b2a24','#ffd166'],['#7b6fd6','#ffffff','#1e1745','#ff8fab'],['#c94f6d','#ffffff','#3a0d1f','#ffd166']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';
  const L=A(W,H,D,c,{shape:'circle',ps:.95,photo:{bw:u*.022,bc:alpha('#ffffff',.85),ring:u*.006,rc:alpha('#ffffff',.5),mc1:mix(c[0],'#ffffff',.4),mc2:c[0]},labF:'Berkshire Swash',labFs:.075,labCol:c[1],labX:{tsh:{c:alpha(c[2],.45),x:.03,y:.04}},
   nameF:'Fraunces',nameFs:.085,nameCol:c[1],bodyCol:c[1],fromCol:c[1],footX:{orgCol:c[1]}});
  const p=L.find(l=>l.id==='ph1');L.splice(L.indexOf(p),0,S({id:'base',k:'trap',x:p.x,y:p.y+p.h*.5+u*.018,w:p.w*.62,h:u*.07,fill:c[3],fill2:mix(c[3],'#000000',.35),gang:0,rot:180}));
  return{bg:{k:'snow',c1:c[0]},fx:{vig:.3},layers:dec(W,H,g,[{ic:'star',col:'#ffffff',s:.06},emoOr(D,0,{ic:'sparkle',col:'#ffffff',s:.07}),null,null]).concat(L)}}},
{id:'fwork',tl:'Fireworks',en:'Fireworks',cats:'holiday social',fit:'newyr congrats grad board promo churchan',
 pals:[['#0b0d26','#ffcf4a','#ff4fa3','#ffffff'],['#06121f','#7df9ff','#ffd23f','#ffffff'],['#1a0b26','#ff7a3d','#c77dff','#ffffff'],['#0d1f12','#ffd166','#06d6a0','#ffffff']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const tx=wd?.66*W:W/2,tw=wd?.6*W:.92*W;const d=pk(u*.3,u*.56,u*.56);
  const L=[P({id:'ph1',img:'p1',shape:'circle',x:wd?.25*W:W/2,y:pk(.535*H,.52*H,.5*H),w:d,h:d,bw:u*.01,bc:c[1],glow:c[2],mc1:mix(c[0],c[2],.3),mc2:c[0]}),
   T({id:'lab',text:'{lab1}\n{lab2}',x:tx,y:pk(.2*H,.17*H,.24*H),w:tw,h:pk(u*.3,u*.32,u*.34),fs:u*.15,font:'Bebas Neue',col:c[1],glow:alpha(c[1],.7),lh:.92,ls:.02}),
   T({id:'name',text:'{name}',x:tx,y:pk(.74*H,.75*H,.5*H),w:tw,h:pk(u*.1,u*.14,u*.16),fs:u*.075,font:'Righteous',col:c[3],glow:c[2]}),
   T({id:'short',text:'{short}',x:tx,y:pk(.865*H,.81*H,.66*H),w:tw*.9,h:pk(u*.06,u*.09,u*.13),fs:u*.03,font:'Outfit',fw:500,col:c[3],op:.9,lh:1.3})];
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.865*H,w:.82*W,h:u*.11,fs:u*.028,font:'Lora',it:1,col:c[3],op:.8,lh:1.35}));
  return{bg:{k:'fireworks',c1:c[0],c2:c[1],c3:c[2]},layers:L.concat(foot(W,H,D,g,{y:pk(.92*H,.925*H,.84*H),x:tx,w:tw,col:c[1],orgCol:c[3],fromFont:'Righteous',fromFs:.03}).map(l=>l.id==='from'?Object.assign(l,{fw:400,text:'{fromby}'}):l))}}},

/* ---------- fun, party and cute ---------- */
{id:'fiesta',tl:'Fiesta Banderitas',en:'Fiesta Banderitas',cats:'fun holiday',fit:'bday churchan welcome thanks congrats debut',
 pals:[['#fff4dc','#e63946','#1d3557','#ffd23f'],['#eaf7f1','#2a9d8f','#264653','#f4a261'],['#fff0f3','#d6336c','#3d1a2b','#ffd23f'],['#f1f0ff','#4361ee','#14213d','#ffb703']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;
  const L=A(W,H,D,c,{shape:'snap',ps:1.02,photo:{rot:-3,tape:alpha(c[3],.75),mc1:mix(c[0],c[1],.3),mc2:c[1]},labF:'Bungee',labFs:.06,labCol:c[1],labX:{tsh:{c:c[3],x:.05,y:.05},y:pk(.215*H,.17*H,.24*H)},
   nameF:'Lilita One',nameFs:.095,nameCol:c[2],bodyCol:c[2],fromCol:c[1]});
  const p=L.find(l=>l.id==='ph1');if(g.o!=='wd'){p.y+=pk(.04*H,.04*H,0);p.h*=pk(.9,.95,1)}
  return{bg:{k:'paper',c1:c[0]},layers:[S({id:'flags',k:'bunting',x:W/2,y:pk(.075*H,.05*H,.085*H),w:W*1.04,h:g.u*.15,fill:c[1],fill2:c[3]})].concat(L,dec(W,H,g,[null,null,emoOr(D,0,{k:'confetti',s:.16,fill:c[1],fill2:c[3]}),{k:'sparks',s:.12,fill:c[1]}]))}}},
{id:'balloon',tl:'Balloon Party',en:'Balloon Party',cats:'fun cute',fit:'bday debut baby welcome teacher',
 pals:[['#fff3f7','#ff7eb6','#7a2e5a','#8ecae6'],['#f2fbff','#5ab0ff','#1d3a6b','#ffd166'],['#fffbea','#ffb703','#7a4b12','#ff7eb6'],['#f4fff6','#52c97c','#1f5135','#c77dff']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'circle',photo:{bw:u*.018,bc:'#ffffff',sh:1,mc1:c[1],mc2:c[3]},labF:'Titan One',labFs:.075,labCol:c[1],labX:{st:.16,sc:'#ffffff'},
   nameF:'Chewy',nameFs:.1,nameCol:c[2],nameX:{st:.1,sc:'#ffffff'},bodyF:'Fredoka',bodyCol:c[2],fromF:'Chewy',fromFs:.038,fromCol:c[1],fromX:{fw:400}});
  return{bg:{k:'balloonsbg',c1:c[0],c2:c[1],c3:c[3]},layers:dec(W,H,g,[{k:'balloon',s:.15,h:.22,fill:c[1]},{k:'balloon',s:.13,h:.2,fill:c[3]},null,emoOr(D,0,null)]).concat(L)}}},
{id:'sprink',tl:'Sprinkles',en:'Sprinkles',cats:'cute fun',fit:'bday baby teacher thanks',
 pals:[['#fff6ec','#ff6f91','#5a2a3c','#ffc2d1'],['#f3fbff','#4cc9f0','#1b3b5a','#bde0fe'],['#fbf7ff','#b5179e','#3c0d3a','#e0c3fc'],['#f7fff2','#80b918','#2b4214','#d9ed92']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{panel:alpha(c[0],.93),panelX:{ssh:0,sw:u*.006,stroke:c[3]},shape:'round',photo:{r:.5,bw:u*.016,bc:c[3],mc1:c[3],mc2:c[1]},labF:'Cherry Bomb One',labFs:.07,labCol:c[1],
   nameF:'Sour Gummy',nameFw:700,nameFs:.1,nameCol:c[2],bodyF:'Fredoka',bodyCol:c[2],fromF:'Sour Gummy',fromFs:.036,fromCol:c[1]});
  return{bg:{k:'sprinkles',c1:c[0],c2:c[1]},layers:L.concat(dec(W,H,g,[null,emoOr(D,0,{k:'cake',s:.13,fill:c[1],fill2:c[3]}),{ic:'heart',col:c[1],s:.06,rot:-12},null]))}}},
{id:'doodle',tl:'Doodle',en:'Doodle Fun',cats:'cute fun',fit:'teacher thanks welcome bday encour baby',
 pals:[['#fffdf6','#ff5d5d','#22223b','#4ea8de'],['#f7fbff','#3a86ff','#1d1d2b','#ffbe0b'],['#fff8fb','#e5397b','#2b1d2b','#38b000'],['#fdfaf2','#ff8800','#2b2216','#7b2cbf']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'blob',photo:{bw:u*.012,bc:c[2],mc1:mix(c[0],c[3],.4),mc2:c[3]},labF:'Gloria Hallelujah',labFs:.06,labCol:c[1],labX:{rot:-3},
   nameF:'Kalam',nameFw:700,nameFs:.1,nameCol:c[2],bodyF:'Patrick Hand',bodyFs:.036,bodyFw:400,bodyCol:c[2],fromF:'Gloria Hallelujah',fromFs:.032,fromCol:c[1],fromX:{fw:400}});
  const nm=L.find(l=>l.id==='name');L.push(I({id:'ul',ic:'underline',x:nm.x,y:nm.y+nm.h*.42,w:Math.min(nm.w*.5,u*.4),h:u*.05,col:c[3],sw:2}));
  return{bg:{k:'dots',c1:c[0],c2:c[3]},layers:L.concat(dec(W,H,g,[{ic:'starline',col:c[3],sw:1.6,s:.08,rot:-10},{ic:'heartline',col:c[1],sw:1.8,s:.09,rot:12},{ic:'swirl',col:c[1],sw:1.6,s:.08},emoOr(D,0,{ic:'sunline',col:c[3],sw:1.6,s:.09})]))}}},

/* ---------- social and trendy ---------- */
{id:'memph',tl:'Memphis 90s',en:'Memphis 90s',cats:'social fun',fit:'bday grad promo congrats welcome board',
 pals:[['#fff7e8','#ff4f79','#1b1b3a','#2ec4b6'],['#f4f1ff','#6c47ff','#151530','#ffcc00'],['#effbf7','#00a884','#102a24','#ff6b6b'],['#fff1f6','#ff7a00','#2a1530','#3a86ff']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'round',photo:{r:.04,or:{dx:.035,dy:.035,w:.012,c:c[2],s:1},bw:u*.01,bc:c[2],mc1:c[3],mc2:c[1]},labF:'Bungee',labFs:.05,labCol:'#ffffff',labX:{bgc:c[1],bgr:.15,rot:-2},
   nameF:'Dela Gothic One',nameFw:400,nameFs:.085,nameCol:c[2],nameX:{up:1},bodyF:'Space Grotesk',bodyCol:c[2],fromF:'Space Grotesk',fromFs:.03,fromCol:c[1]});
  return{bg:{k:'memphis',c1:c[0],c2:c[1],c3:c[3]},layers:dec(W,H,g,[{k:'zig',s:.14,h:.04,fill:c[3],sw:u*.008},null,null,emoOr(D,0,{k:'star5',s:.08,fill:c[1],rot:14})]).concat(L)}}},
{id:'disco',tl:'Disco Night',en:'Disco Night',cats:'social fun',fit:'bday debut newyr wedding',
 pals:[['#14052b','#ff3fa4','#f6f0ff','#9d7bff'],['#04121f','#22d3ee','#effcff','#a3e635'],['#1d0a05','#ffb703','#fff6e6','#fb5607'],['#0d0d0d','#e0e0e0','#ffffff','#ff4d6d']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{panel:alpha(c[0],.8),panelX:{ssh:0,sw:u*.005,stroke:c[1]},shape:'circle',photo:{bw:u*.008,bc:c[1],glow:c[1],ring:u*.004,rc:c[3],mc1:mix(c[0],c[3],.35),mc2:c[0]},labF:'Monoton',labFs:.072,labH:.1,labCol:mix(c[1],'#ffffff',.3),labX:{glow:c[1]},
   nameF:'Audiowide',nameFs:.075,nameCol:c[2],nameX:{glow:c[3],up:1},bodyCol:c[2],fromF:'Audiowide',fromFs:.03,fromCol:mix(c[3],'#ffffff',.35),fromX:{fw:400}});
  return{bg:{k:'disco',c1:c[0],c2:c[1],c3:c[3]},fx:{vig:.45},layers:dec(W,H,g,[{ic:'sparkle',col:'#ffffff',glow:'#ffffff',s:.08},{ic:'star',col:c[1],glow:c[1],s:.05},emoOr(D,0,null),{ic:'sparkle',col:c[3],glow:c[3],s:.06}]).concat(L)}}},
{id:'golden',tl:'Golden Hour',en:'Golden Hour',cats:'social clean',fit:'grad debut valentine anniv promo farewell',
 pals:[['#ffd7a8','#ff8a5b','#7a3e6b','#3a1f3d'],['#ffe3c2','#f28482','#84a59d','#2d2a32'],['#ffe9b8','#f4a259','#5b8e7d','#1f2d2a'],['#f9d5e5','#ee6c9a','#6b4fa0','#2b1e3d']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'arch',photo:{bw:u*.008,bc:'#ffffff',sh:1,mc1:c[0],mc2:c[1]},labF:'Instrument Serif',labFs:.07,labCol:'#ffffff',labX:{it:1,sh:1},
   nameF:'Syne',nameFs:.085,nameCol:'#ffffff',nameX:{sh:1},bodyCol:'#ffffff',bodyFw:600,fromF:'Instrument Serif',fromFs:.04,fromCol:'#ffffff',fromX:{it:1,fw:400,sh:1},footX:{orgCol:'#ffffff'}});
  L.forEach(l=>{if(l.id==='short'||l.id==='verse')l.sh=1});
  return{bg:{k:'sunset',c1:c[0],c2:c[1],c3:c[2]},fx:{grain:.35,leak:1},layers:L.concat(dec(W,H,g,[null,{ic:'sunline',col:'#ffffff',sw:1.4,s:.08},null,emoOr(D,0,null)]))}}},
{id:'ticket',tl:'Event Ticket',en:'Event Ticket',cats:'social',fit:'debut wedding grad bday churchan welcome',
 pals:[['#ff5a5f','#fff8ef','#1d1a16','#ffd23f'],['#264653','#fdf6e3','#1d1a16','#e9c46a'],['#7b2cbf','#fbf7ff','#1d1530','#ffbe0b'],['#111111','#f6f2e9','#111111','#e63946']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd',st=g.o==='st';
  const tw0=pk(.9*W,.86*W,.9*W),th0=pk(.62*H,.8*H,.66*H),ty=pk(.55*H,.5*H,.52*H);
  const L=[T({id:'lab',text:'{label}',x:W/2,y:pk(.1*H,.06*H,.1*H),w:.9*W,h:u*.09,fs:u*.06,font:'Bebas Neue',col:c[3],ls:.06}),
   S({id:'tk',k:'ticket',x:W/2,y:ty,w:tw0,h:th0,fill:c[1],ssh:1})];
  let ph,tx,tw,ny,sy;
  if(st){ph={x:W/2,y:ty-th0*.25,w:tw0*.84,h:th0*.4};tx=W/2;tw=tw0*.7;ny=ty+th0*.14;sy=ty+th0*.24}
  else{ph={x:W/2-tw0*.27,y:ty,w:tw0*.38,h:th0*.78};tx=W/2+tw0*.17;tw=tw0*.5;ny=ty-th0*.08;sy=ty+th0*.14}
  L.push(P(Object.assign({id:'ph1',img:'p1',shape:'round',r:.04,mc1:mix(c[0],c[1],.4),mc2:c[0]},ph)),
   S({id:'cut',k:'dash',x:st?W/2:W/2-tw0*.03,y:st?ty-th0*.015:ty,w:st?tw0*.84:th0*.78,h:u*.02,fill:alpha(c[2],.35),sw:u*.006,rot:st?0:90}),
   T({id:'adm',text:'ADMIT ONE \u2605 {issue}',x:tx,y:st?ty+th0*.07:ty-th0*.3,w:tw,h:u*.04,fs:u*.022,font:'Space Grotesk',fw:700,col:c[0],ls:.12,up:1}),
   T({id:'name',text:'{name}',x:tx,y:ny,w:tw,h:pk(u*.14,u*.14,u*.18),fs:u*.11,font:'Bebas Neue',col:c[2],lh:.95}),
   T({id:'short',text:'{short}',x:tx,y:sy,w:tw,h:pk(u*.1,u*.11,u*.14),fs:u*.03,font:'Outfit',fw:500,col:c[2],lh:1.3}),
   S({id:'bar',k:'barcode',x:tx,y:st?ty+th0*.42:ty+th0*.32,w:Math.min(tw*.7,u*.3),h:u*.05,fill:c[2]}));
  if(st&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:ty+th0*.32,w:tw,h:u*.1,fs:u*.026,font:'Lora',it:1,col:c[2],op:.8,lh:1.3}));
  return{bg:{k:'halftonebg',c1:c[0],c2:mix(c[0],'#000000',.25)},layers:L.concat(foot(W,H,D,g,{y:pk(.935*H,.95*H,.94*H),col:c[1],orgCol:c[1],fromFont:'Space Grotesk',fromFs:.03}).map(l=>l.id==='from'?Object.assign(l,{text:'{fromby}'}):l))}}},
{id:'film',tl:'Film Strip',en:'Film Strip',cats:'social',fit:'anniv bday farewell mom dad valentine',
 pals:[['#141414','#f2f2f2','#ffcf5c','#141414'],['#2b1d14','#f6efe4','#e9a65f','#2b1d14'],['#101826','#eef3fb','#8ec5ff','#101826'],['#3a0f1d','#fbecef','#ff8fab','#3a0f1d']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';
  const fw=pk(.92*W,.98*W,.6*W),fh=pk(.5*H,.42*H,.7*H),fy=pk(.4*H,.34*H,.5*H),fx=wd?.32*W:W/2;const b=fh*.16;
  const L=[S({id:'strip',k:'fFilm',x:fx,y:fy,w:fw,h:fh,fill:'#000000',rot:wd?-2:-2}),P({id:'ph1',img:'p1',shape:'rect',x:fx,y:fy,w:fw*.92,h:fh-b*2.2,rot:-2,mc1:mix(c[0],c[2],.4),mc2:c[0]})];
  const tx=wd?.8*W:W/2,tw=wd?.36*W:.88*W;
  L.push(T({id:'lab',text:'{label}',x:tx,y:pk(.09*H,.09*H,.22*H),w:tw,h:u*.1,fs:u*.075,font:'Yellowtail',col:c[2]}),
   T({id:'name',text:'{name}',x:tx,y:pk(.73*H,.64*H,.44*H),w:tw,h:pk(u*.12,u*.16,u*.22),fs:u*.1,font:'Oswald',fw:700,up:1,col:c[1],lh:1}),
   T({id:'short',text:'{short}',x:tx,y:pk(.83*H,.725*H,.64*H),w:tw*.94,h:pk(u*.09,u*.12,u*.16),fs:u*.031,font:'Outfit',fw:400,col:c[1],op:.9,lh:1.35}));
  if(g.o==='st'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:W/2,y:.81*H,w:.84*W,h:u*.13,fs:u*.029,font:'Lora',it:1,col:c[1],op:.8,lh:1.35}));
  return{bg:{k:'solid',c1:c[0]},fx:{grain:.5,vig:.35},layers:L.concat(foot(W,H,D,g,{y:pk(.92*H,.9*H,.84*H),x:tx,w:tw,col:c[2],orgCol:c[1],fromFont:'Yellowtail',fromFs:.042}).map(l=>l.id==='from'?Object.assign(l,{fw:400}):l))}}},

/* ---------- clean, elegant and faith ---------- */
{id:'minim',tl:'Minimal Line',en:'Minimal Line',cats:'clean',fit:'promo board farewell pastor thanks symp grad',solemn:1,
 pals:[['#f7f5f0','#1d1a16','#8c7b6b'],['#ffffff','#111827','#2563eb'],['#f3f6f2','#1f2a1c','#6b8f5e'],['#191919','#f5f5f5','#c9a96e']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const x0=pk(.1*W,.1*W,.07*W),tw=pk(.8*W,.8*W,.5*W);const tx=x0+tw/2;const d=pk(u*.34,u*.55,u*.5);const up=D.n?0:pk(.12*H,.14*H,0);
  const L=[P({id:'ph1',img:'p1',shape:'rect',opt:1,x:wd?.78*W:pk(.75*W,.7*W,.75*W),y:pk(.27*H,.22*H,.5*H),w:wd?d*.85:d*.85,h:d,mc1:mix(c[0],c[2],.3),mc2:c[2]}),
   T({id:'lab',text:'{labelLow}.',x:tx,y:pk(.56*H,.44*H,.3*H)-up,w:tw,h:pk(u*.2,u*.22,u*.24),fs:u*.1,font:'DM Sans',fw:700,col:c[1],al:'left',lh:1,ls:-.02}),
   S({id:'rule',k:'line',x:x0+u*.06,y:pk(.665*H,.53*H,.45*H)-up,w:u*.12,h:Math.max(2,u*.004),fill:c[2]}),
   T({id:'name',text:'{name}',x:tx,y:pk(.73*H,.58*H,.53*H)-up,w:tw,h:pk(u*.07,u*.08,u*.09),fs:u*.05,font:'DM Sans',fw:700,col:c[2],al:'left'}),
   T({id:'short',text:'{short}',x:tx,y:pk(.815*H,.655*H,.65*H)-up,w:tw,h:pk(u*.1,u*.1,u*.14),fs:u*.029,font:'DM Sans',fw:400,col:c[1],op:.85,al:'left',lh:1.4})];
  if(g.o!=='sq'&&D.hasVerse)L.push(T({id:'verse',text:'\u201c{verse}\u201d \u2014 {ref}',x:tx,y:pk(0,.77*H,.79*H)-up,w:tw,h:u*.12,fs:u*.026,font:'DM Sans',it:1,col:c[1],op:.7,lh:1.4,al:'left'}));
  return{bg:{k:'solid',c1:c[0]},layers:L.concat(foot(W,H,D,g,{y:pk(.91*H,.9*H,.88*H),x:tx,w:tw,al:'left',col:c[1],orgCol:c[2],fromFont:'DM Sans',fromFs:.028}).map(l=>l.id==='from'?Object.assign(l,{text:'{fromby}'}):l))}}},
{id:'botan',tl:'Botanical',en:'Botanical',cats:'elegant clean solemn',fit:'wedding anniv mom bapt teacher symp well encour',solemn:1,
 pals:[['#f6f1e7','#7d9a6a','#2f3a29','#c9b48a'],['#f4efe9','#b07d62','#3b2a20','#8a9a5b'],['#eef2ee','#5e8c7a','#1f3330','#d4a5a5'],['#f7f0f3','#9b6a8a','#3a2433','#8aa37b']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'arch',photo:{bw:u*.008,bc:'#ffffff',ring:u*.0025,rc:c[1],mc1:mix(c[0],c[1],.3),mc2:c[1]},labF:'Parisienne',labFs:.08,labH:.1,labCol:c[1],
   nameF:'Cormorant Garamond',nameFw:700,nameFs:.09,nameCol:c[2],bodyF:'Cormorant Garamond',bodyFs:.036,bodyFw:400,bodyCol:c[2],fromF:'Parisienne',fromFs:.046,fromCol:c[1],fromX:{fw:400},verseF:'Cormorant Garamond'});
  return{bg:{k:'leaves',c1:c[0],c2:c[1],c3:c[3]},layers:L.concat(dec(W,H,g,[null,null,{k:'laurel',s:.1,fill:c[1]},emoOr(D,0,null)]))}}},
{id:'water',tl:'Soft Watercolor',en:'Soft Watercolor',cats:'clean elegant solemn',fit:'mom baby bapt well wedding symp encour anniv',solemn:1,
 pals:[['#fbf8f4','#e8a0b4','#4a3a46','#a3c4e0'],['#f7fbfb','#8fc1c8','#2e4a50','#f2c4a0'],['#fdfaf3','#e9c46a','#4b3b22','#a8d5ba'],['#f8f6fc','#b8a1e3','#3a3050','#f3b6c8']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'circle',photo:{bw:u*.012,bc:'#ffffff',sh:1,mc1:c[1],mc2:c[3]},labF:'Allura',labFs:.09,labH:.11,labCol:mix(c[1],c[2],.35),
   nameF:'Libre Baskerville',nameFw:700,nameFs:.07,nameCol:c[2],bodyF:'Lora',bodyCol:c[2],fromF:'Allura',fromFs:.05,fromCol:mix(c[1],c[2],.35),fromX:{fw:400}});
  return{bg:{k:'watercolor',c1:c[0],c2:c[1],c3:c[3]},layers:L.concat(dec(W,H,g,[emoOr(D,0,null),{ic:'leaf',col:alpha(c[3],.9),s:.07,rot:20},null,null]))}}},
{id:'frame',tl:'Classic Frame',en:'Classic Frame',cats:'elegant',fit:'anniv wedding pastor churchan teacher debut mom dad',
 pals:[['#13233f','#d8b45a','#f3eee2'],['#0f2e26','#d4af37','#f4ecd8'],['#4a1626','#e0b866','#f7ece6'],['#fbf6ea','#a8832e','#2b2414']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;
  const L=A(W,H,D,c,{shape:'circle',ps:.92,photo:{bw:u*.006,bc:c[1],ring:u*.003,rc:c[1],mc1:mix(c[0],c[1],.2),mc2:c[0]},labF:'Pinyon Script',labFs:.085,labH:.11,labCol:c[1],
   nameF:'Cinzel Decorative',nameFw:700,nameFs:.065,nameCol:c[2],bodyF:'EB Garamond',bodyFs:.034,bodyFw:400,bodyCol:c[2],fromF:'Pinyon Script',fromFs:.046,fromCol:c[1],fromX:{fw:400},verseF:'EB Garamond'});
  const p=L.find(l=>l.id==='ph1');p.w=p.h*.8;
  L.forEach(l=>{if(g.o!=='wd'&&l.id==='lab')l.y+=u*.04});
  return{bg:{k:'damask',c1:c[0],c2:mix(c[0],c[1],.25)},fx:{vig:.35},layers:[S({id:'fr',k:'fDeco',x:W/2,y:H/2,w:W-u*.07,h:H-u*.07,fill:c[1],sw:u*.005})].concat(L)}}},
{id:'stained',tl:'Stained Glass',en:'Stained Glass',cats:'faith elegant',fit:'easter bapt pastor churchan xmas welcome',
 pals:[['#2b2d42','#e63946','#1d3557','#f1faee','#ffb703'],['#1b263b','#2a9d8f','#6a4c93','#fdfcf7','#e9c46a'],['#2d1e2f','#c1121f','#003049','#fdf0d5','#fcbf49'],['#1f2a1c','#7b2cbf','#2a9d8f','#fffbf2','#ffd166']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{panel:c[3],panelX:{fill:alpha(c[3],.94),r:.08},shape:'arch',photo:{bw:u*.008,bc:c[4],mc1:c[1],mc2:c[2]},labF:'Marcellus',labFs:.06,labCol:c[2],labX:{up:1,ls:.08},
   nameF:'Cinzel',nameFw:700,nameFs:.075,nameCol:c[0],bodyF:'EB Garamond',bodyFs:.035,bodyFw:400,bodyCol:c[0],fromF:'EB Garamond',fromFs:.036,fromCol:c[1],fromX:{it:1,fw:400},verseF:'EB Garamond'});
  return{bg:{k:'stained',c1:c[0],c2:c[1],c3:c[2]},layers:L.concat(dec(W,H,g,[{ic:'crossline',col:c[4],sw:1.6,s:.06},null,null,null]).map(l=>Object.assign(l,{x:l.x+(g.o==='wd'?u*.02:u*.03),y:l.y+u*.02})))}}},
{id:'glory',tl:'Liwanag',en:'Glory Light',cats:'faith solemn',fit:'easter encour pastor bapt well symp churchan xmas',solemn:1,
 pals:[['#14213d','#ffd166','#fdf6e3'],['#2d1b4e','#f7c873','#f8f3ff'],['#0b3d3a','#f9e79f','#f1faee'],['#f4ead5','#c58b2b','#2a2115']],
 build(W,H,D,c){const g=geo(W,H),{u,pk}=g;const wd=g.o==='wd';const d=pk(u*.16,u*.24,u*.22);const cw=wd?.5*W:.84*W;
  const L=[I({id:'cross',ic:'cross',x:W/2,y:pk(.1*H,.1*H,.1*H),w:u*.07,h:u*.07,col:c[1],glow:c[1]}),
   T({id:'verse',text:D.hasVerse?'\u201c{verse}\u201d':'{body}',x:W/2,y:pk(.29*H,.34*H,.3*H),w:pk(.82*W,.84*W,.72*W),h:pk(.28*H,.3*H,.3*H),fs:u*.058,font:'Prata',col:c[2],lh:1.25}),
   T({id:'ref',text:'{ref}',x:W/2,y:pk(.445*H,.515*H,.485*H),w:.8*W,h:u*.045,fs:u*.026,font:'Outfit',fw:600,col:c[1],up:1,ls:.2}),
   P({id:'ph1',img:'p1',shape:'circle',opt:1,x:wd?.17*W:W/2,y:pk(.575*H,.62*H,.77*H),w:d,h:d,bw:u*.006,bc:c[1],glow:alpha(c[1],.6),mc1:mix(c[0],c[1],.3),mc2:c[0]}),
   T({id:'lab',text:'{label}',x:W/2,y:pk(.69*H,.7*H,.625*H),w:cw,h:u*.05,fs:u*.028,font:'Outfit',fw:600,col:c[1],up:1,ls:.2}),
   T({id:'name',text:'{name}',x:W/2,y:pk(.78*H,.76*H,.72*H),w:cw,h:u*.08,fs:u*.06,font:'Prata',col:c[2],lh:1}),
   T({id:'short',text:D.hasVerse?'{short}':'',x:W/2,y:pk(.95*H,.82*H,.95*H),w:.8*W,h:pk(0,u*.1,0),fs:u*.03,font:'Outfit',col:c[2],op:.85,lh:1.35})];
  if(g.o!=='st'){L.pop()}
  return{bg:{k:'glory',c1:c[0],c2:c[1]},fx:{vig:.35},layers:L.concat(foot(W,H,D,g,{y:pk(.895*H,.9*H,.865*H),w:cw,col:c[1],orgCol:c[2],fromFont:'Prata',fromFs:.03}).map(l=>l.id==='from'?Object.assign(l,{fw:400,text:'{fromby}'}):l))}}},

/* ---------- comfort and memory ---------- */
{id:'dove',tl:'Payapang Alaala',en:'Peaceful Memory',cats:'solemn faith',fit:'symp farewell',only:1,solemn:1,
 pals:[['#e9eef3','#7a8ea6','#2b3542'],['#f1eee9','#9a8c7a','#3a342c'],['#eef1ec','#7f957a','#2c3529'],['#252a33','#b9c3d1','#eef1f5']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'arch',ps:.92,photo:{bw:u*.006,bc:'#ffffff',ring:u*.002,rc:c[1],flt:null,mc1:mix(c[0],c[1],.3),mc2:c[1]},labF:'Cormorant Garamond',labFw:700,labFs:.04,labH:.06,labCol:c[1],labX:{up:1,ls:.2},
   nameF:'Cormorant Garamond',nameFw:700,nameFs:.09,nameCol:c[2],bodyF:'Cormorant Garamond',bodyFs:.036,bodyFw:400,bodyCol:c[2],fromF:'Cormorant Garamond',fromFs:.034,fromCol:c[1],fromX:{it:1,fw:400},verseF:'Cormorant Garamond'});
  return{bg:{k:'clouds',c1:c[0]},layers:L.concat(dec(W,H,g,[null,{ic:'dove',col:c[1],s:.08},null,null]))}}},
{id:'candle',tl:'Liwanag ng Kandila',en:'Candlelight',cats:'solemn faith',fit:'symp',only:1,solemn:1,
 pals:[['#14110f','#f4b860','#f6efe6'],['#101522','#e9c46a','#eef2f7'],['#1b1410','#e8a87c','#fbf3ea'],['#121a14','#e6cc7a','#f1f5ee']],
 build(W,H,D,c){const g=geo(W,H),{u}=g;
  const L=A(W,H,D,c,{shape:'circle',ps:.85,photo:{bw:u*.005,bc:c[1],glow:alpha(c[1],.55),mc1:mix(c[0],c[1],.25),mc2:c[0]},labF:'Marcellus',labFs:.04,labH:.06,labCol:c[1],labX:{up:1,ls:.2},
   nameF:'Playfair Display',nameFs:.085,nameCol:c[2],bodyF:'Lora',bodyCol:c[2],fromF:'Lora',fromFs:.03,fromCol:c[1],fromX:{it:1,fw:500},verseF:'Lora'});
  return{bg:{k:'glowc',c1:c[0],c2:mix(c[0],c[1],.35)},fx:{vig:.5},layers:L.concat(dec(W,H,g,[null,null,{ic:'candle',col:c[1],glow:c[1],s:.09},null]))}}},
];

/* add the new looks, and tag every look with its categories */
NEW.forEach(t=>{t.cats=t.cats.split(' ');R.TPL.push(t)});
R.TPL.forEach(t=>{if(!t.cats)t.cats=(OLD[t.id]||'fun').split(' ');if(t.cats.indexOf('solemn')>=0)t.solemn=1});
R.CATS=CATS;
})(window.PBR);
